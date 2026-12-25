"""Read the parts of a playfield from a vector wiring drawing of a service manual.

Stern's manuals of the Whitestar and early S.A.M. years draw the underside of the board twice in section 5, on
the "General Illumination Circuit" page and on the "Playfield Terminal Strips, Fuses & Misc." page. Which page holds it,
where on the page and which way up is seed data, because it differs from game to game. Both are
line drawings in the PDF, not scans: every socket, switch, coil and hole is a path, and the numbers S, L, Q and
GI are text. The centre of a path is exact to a fraction of a point, so nothing is read by eye.

What a drawing says still needs something that can contradict it, and a second page of the same manual is not that. The
location maps, the parts views and the wiring pages of one manual are prints of one drawing in different scale and colour,
so they agree by construction. ``other_art`` therefore takes any two drawings as one art. Only a comparison of outlines
recorded in the seed can show otherwise; no name or label does. ``settled`` tells which of the register's ``positions``
have a check that could have failed, on a page of other art or against a table object; the rest are only observed, except
the parts that the seed names under ``one_drawing`` with the reason and that pass the conditions of the rule for them.

This module adds the checks a manual's drawings need. ``refuse_repeated_controls`` refuses two controls on one part.
``confirm`` compares the reads of any register page with the table objects they should be, and the table's coordinate stays.
``raised`` compares a raised part with the photographs of ``tools/photo_cameras.py``. ``observe`` measures a part that lies
beyond the controls, and ``panel`` one on an upright back panel; what they return is observed and never validated.

A drawing is one page of a playfield register (``tools/playfield_register.py``), which fits it and judges its
positions; ``derive`` turns the PDF page into that page's ``reads``. A register page of this kind has a
``drawing`` block beside its ``image``, whose digest is the PDF's and whose points are PDF points::

	"drawing": {
		"page": 128, "view": "from below, front edge at the top", "area": [x0, y0, x1, y1],
		"symbols": {"bayonet": {"colour": [0.18, 0.19, 0.57], "radius": [3.3, 3.9]}},
		"labels": [{"pattern": "L[0-9]+", "symbols": ["bayonet"]}],
		"settled": {"L39": {"symbol": [175.4, 465.8], "reason": "..."}},
		"unlabelled": [{"symbol": [98.0, 700.1], "reason": "..."}],
		"parts": {"slot-57": {"stroke": [0.14, 0.12, 0.13], "box": [x0, y0, x1, y1]},
			"flipper-shaft": {"circle": [156.7, 165.5], "radius": [1.6, 1.8]}}
	}

A symbol is a stroked circle of a given colour and radius. A label belongs to the symbol beside it only when no
other reading is possible: ``pair`` takes a label's symbol when it is the only one in reach or clearly the
nearest, and when no other label is nearer to that symbol. It then removes the pair and looks again. What is
left is ambiguous and raises, and so does a symbol without a label. ``settled`` and ``unlabelled`` name such
cases one by one with the reason. A ``part`` is the centre of all paths of one stroke colour, one fill colour or both
that lie inside a box, for a slot, an opening or a coil, or the centre of a circle. ``derive`` writes the reads and
``verify`` compares a seed with its PDF, its controls included: each must be the centre of a drawn circle or the end of a
drawn line.

The register page's ``read`` names are the labels; the second and later uses of one label (``GI``) get a number
in reading order, ``GI-2``.
"""

from __future__ import annotations

import math
import re
import statistics
from pathlib import Path
from typing import Any, Iterable

import playfield_register as register

Point = tuple[float, float]
Box = tuple[float, float, float, float]

# A label stands within this many points of its symbol's outline.
REACH = 20.0
# The nearest symbol is the label's own only if the next one is this many times as far away.
AHEAD = 1.4
# Outlines of one part that still differ by this much after the best shift are not one drawing. Between prints of the one
# drawing in The Sopranos' manual the median is 0.0004 to 0.0028, and between an outline and its mirror image 0.003 to 0.031.
DIFFERENT = 0.004
MIN_OUTLINES = 3
MIN_OUTLINE_POINTS = 24
# Two strokes belong to one circle when their centres and radii agree within this many points.
SAME = 0.3
# A stored read may differ from a fresh one by this many points.
TOLERANCE = 0.05
# What the text of a placement and the report have to say when one drawing alone validates it.
ONE_DRAWING = "it rests on one drawing alone"
# What a read has to be for that. A printed number, a label, a box or the end of a leader is none of these.
DRAWN = ("outline", "centre")
# Colours are compared with this tolerance per channel.
SHADE = 0.02


def box_distance(box: Box, point: Point) -> float:
	"""How far ``point`` lies from a box; 0 inside it."""
	return math.hypot(max(box[0] - point[0], 0.0, point[0] - box[2]), max(box[1] - point[1], 0.0, point[1] - box[3]))


def same_colour(a: Iterable[float], b: Iterable[float]) -> bool:
	a, b = tuple(a), tuple(b)
	return len(a) == len(b) and all(abs(x - y) <= SHADE for x, y in zip(a, b))


def pair(labels: list[dict[str, Any]], symbols: list[dict[str, Any]], settled: dict[str, Point] | None = None) -> tuple[dict[str, int], list[int]]:
	"""Give every label its symbol: ``({label name: symbol index}, [indexes of symbols without a label])``.

	A label is ``{"name", "box", "symbols"}``, where ``symbols`` lists the kinds it may name; a symbol is
	``{"kind", "point", "radius"}``. Raises when a label has no symbol in reach or more than one possible one.
	"""
	settled = settled or {}
	unknown = set(settled) - {label["name"] for label in labels}
	if unknown:
		raise ValueError(f"settled labels that the drawing does not print: {sorted(unknown)}")
	free = set(range(len(symbols)))
	result: dict[str, int] = {}
	gap = lambda label, index: max(0.0, box_distance(label["box"], symbols[index]["point"]) - symbols[index]["radius"])
	fits = lambda label, index: symbols[index]["kind"] in label["symbols"]
	for label in labels:
		if label["name"] not in settled:
			continue
		point = settled[label["name"]]
		index = min(free, key=lambda i: math.dist(symbols[i]["point"], point), default=None)
		if index is None or math.dist(symbols[index]["point"], point) > SAME or not fits(label, index):
			raise ValueError(f"{label['name']}: no free symbol of its kind at the settled point {tuple(point)}")
		result[label["name"]] = index
		free.discard(index)
	open_labels = [label for label in labels if label["name"] not in result]
	while open_labels:
		found = None
		for label in open_labels:
			near = sorted((gap(label, i), i) for i in free if fits(label, i) and gap(label, i) <= REACH)
			if not near:
				raise ValueError(f"{label['name']}: no free symbol of its kind within {REACH:g} points")
			# Half a point keeps two symbols that both touch one label, or two labels that touch one symbol, from looking clearly apart.
			if len(near) > 1 and near[1][0] < AHEAD * near[0][0] + 0.5:
				continue
			gap_own, index = near[0]
			if any(gap(other, index) < gap_own * AHEAD + 0.5 for other in open_labels if other is not label and fits(other, index)):
				continue
			found = (label, index)
			break
		if found is None:
			raise ValueError(f"ambiguous labels: {sorted(label['name'] for label in open_labels)}")
		result[found[0]["name"]] = found[1]
		free.discard(found[1])
		open_labels.remove(found[0])
	return result, sorted(free)


def _bezier(points: tuple[Point, ...], t: float) -> Point:
	a, b, c, d = points
	u = 1 - t
	return tuple(u ** 3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t ** 3 * d[i] for i in (0, 1))  # type: ignore[return-value]


def _circle(a: Point, b: Point, c: Point) -> tuple[float, float, float] | None:
	"""The circle through three points as ``(x, y, radius)``; None when they lie on a line."""
	d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
	if abs(d) < 1e-6:
		return None
	sa, sb, sc = (p[0] ** 2 + p[1] ** 2 for p in (a, b, c))
	x = (sa * (b[1] - c[1]) + sb * (c[1] - a[1]) + sc * (a[1] - b[1])) / d
	y = (sa * (c[0] - b[0]) + sb * (a[0] - c[0]) + sc * (b[0] - a[0])) / d
	return x, y, math.hypot(x - a[0], y - a[1])


def circles(curves: Iterable[tuple[tuple[float, ...], tuple[Point, ...]]]) -> list[dict[str, Any]]:
	"""Join stroked Bezier arcs, given as ``(colour, four points)``, into circles with the angle they cover."""
	found: list[dict[str, Any]] = []
	seen = set()
	for colour, points in curves:
		start, middle, end = _bezier(points, 0), _bezier(points, 0.5), _bezier(points, 1)
		circle = _circle(start, middle, end)
		if circle is None or not 0.4 <= circle[2] <= 120:
			continue
		x, y, radius = circle
		quarter = _bezier(points, 0.25)
		if abs(math.hypot(quarter[0] - x, quarter[1] - y) - radius) > 0.05 * radius + 0.02:
			continue
		# The drawings stroke many paths twice; the second stroke must not count as more of the circle.
		ends = sorted(tuple(round(value, 1) for value in point) for point in (start, end))
		key = (colour, *ends, round(radius, 1))
		if key in seen:
			continue
		seen.add(key)
		half = abs((math.atan2(middle[1] - y, middle[0] - x) - math.atan2(start[1] - y, start[0] - x) + math.pi) % (2 * math.pi) - math.pi)
		sweep = math.degrees(2 * half)
		for other in found:
			if other["colour"] == colour and abs(other["radius"] - radius) <= SAME + 0.03 * radius and math.dist(other["point"], (x, y)) <= SAME + 0.03 * radius:
				total = other["sweep"] + sweep
				other["point"] = tuple((other["point"][i] * other["sweep"] + (x, y)[i] * sweep) / total for i in (0, 1))
				other["radius"] = (other["radius"] * other["sweep"] + radius * sweep) / total
				other["sweep"] = total
				break
		else:
			found.append({"colour": colour, "point": (x, y), "radius": radius, "sweep": sweep})
	return found


def symbols_of(drawing: dict[str, Any], found: list[dict[str, Any]]) -> list[dict[str, Any]]:
	"""The circles of ``found`` that are one of the drawing's symbols, one entry per place."""
	result: list[dict[str, Any]] = []
	for kind, spec in drawing["symbols"].items():
		low, high = spec["radius"]
		for circle in found:
			if not (same_colour(circle["colour"], spec["colour"]) and low <= circle["radius"] <= high and circle["sweep"] >= spec.get("sweep", 180)):
				continue
			if box_distance(tuple(drawing["area"]), circle["point"]) or any(math.dist(circle["point"], other["point"]) < 1 for other in result):
				continue
			result.append({"kind": kind, "point": circle["point"], "radius": spec.get("outline", circle["radius"])})
	return result


def labels_of(drawing: dict[str, Any], words: list[tuple[str, Box]]) -> list[dict[str, Any]]:
	"""The words inside the drawing that one of its patterns matches, in reading order, repeated ones numbered."""
	kept: list[tuple[str, Box, list[str]]] = []
	for text, box in sorted(words, key=lambda word: (round(word[1][1], 1), word[1][0])):
		centre = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
		kinds = [entry["symbols"] for entry in drawing["labels"] if re.fullmatch(entry["pattern"], text)]
		if not kinds or box_distance(tuple(drawing["area"]), centre):
			continue
		# A label printed twice at one place, for its white outline, is one label.
		if any(text == other and math.dist(box[:2], placed[:2]) < 1.5 for other, placed, _ in kept):
			continue
		kept.append((text, box, kinds[0]))
	counts: dict[str, int] = {}
	result = []
	for text, box, kinds in kept:
		counts[text] = counts.get(text, 0) + 1
		result.append({"name": text if counts[text] == 1 else f"{text}-{counts[text]}", "box": box, "symbols": kinds})
	return result


def part_centre(name: str, part: dict[str, Any], paths: list[dict[str, Any]], found: list[dict[str, Any]]) -> Point:
	"""The centre of the part's circle, or of the bounding box of every path of its colours that lies wholly inside its box."""
	if "circle" in part:
		low, high = part["radius"]
		near = [circle["point"] for circle in found if low <= circle["radius"] <= high and math.dist(circle["point"], part["circle"]) <= SAME]
		if not near:
			raise ValueError(f"{name}: no circle of its radius lies at {tuple(part['circle'])}")
		return min(near, key=lambda point: math.dist(point, part["circle"]))
	x0, y0, x1, y1 = part["box"]
	wanted = {key: part[key] for key in ("stroke", "fill") if key in part}
	if not wanted:
		raise ValueError(f"{name}: a part needs a stroke or a fill colour")
	matches = lambda path: all(path[key] is not None and same_colour(path[key], colour) for key, colour in wanted.items())
	inside = [path["box"] for path in paths if matches(path) and path["box"][0] >= x0 and path["box"][1] >= y0 and path["box"][2] <= x1 and path["box"][3] <= y1]
	if not inside:
		raise ValueError(f"{name}: no path of its colours lies inside its box")
	return ((min(box[0] for box in inside) + max(box[2] for box in inside)) / 2, (min(box[1] for box in inside) + max(box[3] for box in inside)) / 2)


def read_pdf(pdf: Path, number: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[tuple[str, Box]]]:
	"""The circles, the paths and the words of one page. Needs PyMuPDF."""
	import pymupdf

	with pymupdf.open(pdf) as document:
		page = document[number - 1]
		curves, paths = [], []
		for item in page.get_drawings():
			stroke, fill = (tuple(round(value, 2) for value in item[key]) if item[key] else None for key in ("color", "fill"))
			colour = stroke or fill or ()
			box = item["rect"]
			ends = [(point.x, point.y) for step in item["items"] if step[0] in "lc" for point in (step[1], step[-1])]
			paths.append({"stroke": stroke, "fill": fill, "box": (box.x0, box.y0, box.x1, box.y1), "ends": ends})
			curves += [(colour, tuple((point.x, point.y) for point in step[1:5])) for step in item["items"] if step[0] == "c"]
		return circles(curves), paths, [(word[4], tuple(word[:4])) for word in page.get_text("words")]


def derive(drawing: dict[str, Any], found: list[dict[str, Any]], paths: list[dict[str, Any]], words: list[tuple[str, Box]]) -> dict[str, dict[str, Any]]:
	"""The register page's ``reads``: a point for every label and every part. Raises on any ambiguity."""
	symbols = symbols_of(drawing, found)
	labels = labels_of(drawing, words)
	for name, item in {**drawing.get("settled", {}), **{f"unlabelled {i}": item for i, item in enumerate(drawing.get("unlabelled", []))}}.items():
		if not item.get("reason"):
			raise ValueError(f"{name}: needs a reason")
	pairs, free = pair(labels, symbols, {name: tuple(item["symbol"]) for name, item in drawing.get("settled", {}).items()})
	explained = [tuple(item["symbol"]) for item in drawing.get("unlabelled", [])]
	for index in free:
		if not any(math.dist(symbols[index]["point"], point) <= SAME for point in explained):
			raise ValueError(f"the {symbols[index]['kind']} at {tuple(round(value, 1) for value in symbols[index]['point'])} has no label")
	for point in explained:
		if not any(math.dist(symbols[index]["point"], point) <= SAME for index in free):
			raise ValueError(f"no unlabelled symbol lies at {point}")
	reads = {name: {"pixel": [round(value, 2) for value in symbols[index]["point"]], "symbol": symbols[index]["kind"]} for name, index in pairs.items()}
	for name, part in drawing.get("parts", {}).items():
		if name in reads:
			raise ValueError(f"{name}: a part and a label share a name")
		reads[name] = {"pixel": [round(value, 2) for value in part_centre(name, part, paths, found)], "symbol": "part"}
	return dict(sorted(reads.items()))


def verify(page: dict[str, Any], pdf: Path) -> None:
	"""Raise unless the reads and the controls of a register page are those of its PDF."""
	found, paths, words = read_pdf(pdf, page["drawing"]["page"])
	fresh = derive(page["drawing"], found, paths, words)
	if set(fresh) != set(page["reads"]):
		raise ValueError(f"the drawing's reads differ: {sorted(set(fresh) ^ set(page['reads']))}")
	for name, read in fresh.items():
		stored = page["reads"][name]
		if read["symbol"] != stored["symbol"] or math.dist(read["pixel"], stored["pixel"]) > TOLERANCE:
			raise ValueError(f"{name}: the drawing has it at {read['pixel']} as {read['symbol']}, the seed at {stored['pixel']} as {stored['symbol']}")
	marks = [circle["point"] for circle in found] + [end for path in paths for end in path["ends"]]
	for control in page["controls"]:
		if min(math.dist(control["pixel"], mark) for mark in marks) > TOLERANCE:
			raise ValueError(f"the drawing has no circle and no line's end at the control {control['pixel']}")


def _to_segment(point: Point, a: Point, b: Point) -> Point:
	"""The nearest point of the segment ``a``-``b``."""
	along, across = b[0] - a[0], b[1] - a[1]
	length = along * along + across * across
	share = 0.0 if not length else min(1.0, max(0.0, ((point[0] - a[0]) * along + (point[1] - a[1]) * across) / length))
	return a[0] + share * along, a[1] + share * across


def outline_difference(first: list[Point], second: list[Point]) -> float:
	"""The median distance of the closed outline ``first`` from the closed outline ``second`` after the shift that brings them closest."""
	edges = list(zip(second, second[1:] + second[:1]))
	shift = (0.0, 0.0)
	for _ in range(30):
		moved = [(x + shift[0], y + shift[1]) for x, y in first]
		nearest = [min((_to_segment(point, a, b) for a, b in edges), key=lambda place: math.dist(place, point)) for point in moved]
		shift = tuple(shift[axis] + statistics.fmean(place[axis] - point[axis] for place, point in zip(nearest, moved)) for axis in (0, 1))
	moved = [(x + shift[0], y + shift[1]) for x, y in first]
	return statistics.median(min(math.dist(point, _to_segment(point, a, b)) for a, b in edges) for point in moved)


def other_art(seed: dict[str, Any], objects: dict[str, Point], first: str, second: str) -> bool:
	"""Whether two register pages are independent, so that one can contradict the other.

	A page is a drawing unless it is the table's own picture (``frame``) or a ``photograph``. A drawing is independent of
	either, but two drawings are one art unless ``seed["compared"]`` holds
	``{"pages": [first, second], "parts": {name: {first: outline, second: outline}}}``: the outlines of at least
	``MIN_OUTLINES`` parts as each page draws them, in the page's pixels. Each has to lie within the seed's limit of its
	counterpart, so that both are the same part, and to differ from it by more than ``DIFFERENT`` in shape. A recorded
	comparison that does not show that raises.
	"""
	pages = [seed["pages"][key] for key in (first, second)]
	for key, page in zip((first, second), pages):
		if page.get("photograph") and ("pdf_page" in page or "drawing" in page):
			raise ValueError(f"{key}: a page of a manual is no photograph")
	if pages[0]["image"]["sha256"] == pages[1]["image"]["sha256"]:
		return False
	if any(page.get("photograph") or page.get("frame") == "table" for page in pages):
		return True
	recorded = [item for item in seed.get("compared", []) if set(item["pages"]) == {first, second}]
	if not recorded:
		return False
	transforms = {key: register.homography(register._pairs(seed, key, objects)) for key in (first, second)}
	parts = [(name, part) for item in recorded for name, part in item["parts"].items()]
	if len({name for name, _ in parts}) < MIN_OUTLINES:
		raise ValueError(f"{first} and {second}: a comparison needs the outlines of {MIN_OUTLINES} parts")
	for name, part in parts:
		if min(len(set(map(tuple, part[key]))) for key in (first, second)) < MIN_OUTLINE_POINTS:
			raise ValueError(f"{name}: an outline needs {MIN_OUTLINE_POINTS} points")
		outlines = [[register.project(transforms[key], tuple(pixel)) for pixel in part[key]] for key in (first, second)]
		centres = [tuple(statistics.fmean(point[axis] for point in outline) for axis in (0, 1)) for outline in outlines]
		if math.dist(*centres) > seed["limit"]:
			raise ValueError(f"{name}: its outlines on {first} and {second} lie {math.dist(*centres):.4f} apart, so they are not the same part")
		# One print may colour only a piece of the part, so the outline that lies wholly on the other one counts.
		difference = min(outline_difference(*outlines), outline_difference(*reversed(outlines)))
		if difference <= DIFFERENT:
			raise ValueError(f"{name}: its outlines on {first} and {second} differ by {difference:.4f}, so they are one drawing")
	return True


def settled(seed: dict[str, Any], objects: dict[str, Point], figures: dict[str, dict[str, Any]]) -> dict[str, bool]:
	"""Which of ``figures``, the positions ``playfield_register.evaluate`` measured, have a check that could have failed.

	The check is a table object, or a page of other art whose controls enclose the part, and the measuring page's controls
	enclose it too. The other checks still have to agree, which finds a swapped number, but they validate nothing.
	"""
	result = {}
	for name, item in figures.items():
		inside = seed["pages"][item["page"]].get("frame") == "table" or locate(seed, objects, item["page"], item["read"])[1]
		result[name] = inside and any("object" in check or check["enclosed"] and other_art(seed, objects, item["page"], check["page"]) for check in item["checks"])
	return result


def one_drawing(seed: dict[str, Any], objects: dict[str, Point], figures: dict[str, Any], table: dict[str, list[str]]) -> dict[str, str]:
	"""The positions that one factory drawing alone validates, each with its reason.

	``seed["one_drawing"]`` names them one by one: ``{name: {"part": what the drawing draws there, "read": "outline" or "centre",
	"reason": why nothing else shows it}}``. ``figures`` is what ``playfield_register.evaluate`` returned, and ``table`` gives for
	every named position the table objects that stand for the part itself, projections left out. A position is refused when

	- the entry does not say what the drawing draws, how it was read, or why nothing else shows the part;
	- its page is not a drawing, or the page's controls miss each other by more than the seed's limit when left out;
	- the page's controls do not enclose the part;
	- something else shows it: a check that ``settled`` accepts, or a table object, which either confirms or contradicts it.

	The device's note and the spatial report must say so too; ``refuse_silent`` checks a set of such texts.

	Whoever reviews the seed has to look at four things that no code can see: that the read really is the part's outline or
	centre on the page, that ``table`` leaves out no object of the part, that every photograph is marked as one, and that no hole
	of the bare board or photograph outside the seed shows the part elsewhere.
	"""
	result = {}
	named = seed.get("one_drawing", {})
	checked = settled(seed, objects, {name: figures["positions"][name] for name in named if name in figures["positions"]})
	for name, item in named.items():
		if name not in checked:
			raise ValueError(f"{name}: it is not a measured position")
		if not item.get("part") or not item.get("reason"):
			raise ValueError(f"{name}: it needs the part that the drawing draws and the reason why nothing else shows it")
		if item.get("read") not in DRAWN:
			raise ValueError(f"{name}: the read has to be the part's {' or '.join(DRAWN)}, not {item.get('read')!r}")
		figure = figures["positions"][name]
		page = seed["pages"][figure["page"]]
		if "pdf_page" not in page or page.get("photograph") or page.get("frame") == "table":
			raise ValueError(f"{name}: {figure['page']} is no factory drawing")
		if figures["pages"][figure["page"]]["leave_one_out_max"] > seed["limit"]:
			raise ValueError(f"{name}: the controls of {figure['page']} miss each other by more than {seed['limit']}")
		if not locate(seed, objects, figure["page"], figure["read"])[1]:
			raise ValueError(f"{name}: the controls of {figure['page']} do not enclose it")
		if table[name]:
			key = max(table[name], key=lambda other: math.dist((figure["x"], figure["y"]), objects[other]))
			offset = math.dist((figure["x"], figure["y"]), objects[key])
			raise ValueError(f"{name}: the table shows it too, as {key} {offset:.4f} away" + (", and contradicts the drawing" if offset > seed["limit"] else ""))
		if checked[name]:
			raise ValueError(f"{name}: an independent check settles it, so it does not rest on one drawing")
		result[name] = item["reason"]
	return result


def refuse_silent(names: Iterable[str], texts: dict[str, str]) -> None:
	"""Raise unless the text of every one of ``names`` says that the place rests on one drawing alone."""
	silent = sorted(name for name in names if ONE_DRAWING not in texts.get(name, ""))
	if silent:
		raise ValueError(f"no text says that one drawing alone holds {', '.join(silent)}")


def refuse_repeated_controls(seed: dict[str, Any]) -> None:
	"""Refuse a page on which two controls name one part: at most one of the two pixels can be that part."""
	for key, page in seed["pages"].items():
		named = [(control["object"],) if "object" in control else (control["page"], control["read"]) for control in page.get("controls", [])]
		repeated = sorted({" of ".join(reversed(name)) for name in named if named.count(name) > 1})
		if repeated:
			raise ValueError(f"{key}: more than one control names {', '.join(repeated)}")


def locate(seed: dict[str, Any], objects: dict[str, Point], key: str, read: str) -> tuple[Point, bool]:
	"""The frame point of one read and whether its page's controls enclose it, with the controls at that part held out."""
	pairs = {key: register._pairs(seed, key, objects)} if seed["pages"][key].get("frame") != "table" else {}
	(rough,), _ = register._locate(seed, pairs, key, [read], (9.0, 9.0))
	(point,), enclosed = register._locate(seed, pairs, key, [read], rough)
	return point, enclosed


def confirm(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""Check table objects against the reads of register pages; the placement keeps the object's coordinate.

	``seed["confirmed"]`` maps a name to its ``object`` and one or more ``reads`` of the part. Every read must lie within
	the seed's limit of the object, inside its page's controls with those at the part itself left out, and nearer to this
	object than to any other confirmed one. A page in the table's own frame proves nothing here and is refused: the
	table's author placed the objects over that picture.
	"""
	result = {}
	items = seed["confirmed"]
	for name, item in items.items():
		target = objects[item["object"]]
		entry: dict[str, Any] = {"object": item["object"], "x": target[0], "y": target[1], "checks": []}
		if not item["reads"]:
			raise ValueError(f"{name}: no read confirms it")
		for check in item["reads"]:
			if seed["pages"][check["page"]].get("frame") == "table":
				raise ValueError(f"{name}: {check['page']} is the table's own picture")
			point, enclosed = locate(seed, objects, check["page"], check["read"])
			offset = math.dist(point, target)
			if offset > seed["limit"]:
				raise ValueError(f"{name}: {check['read']} on {check['page']} lies {offset:.4f} from {item['object']}")
			if not enclosed:
				raise ValueError(f"{name}: the controls of {check['page']} do not enclose {check['read']}")
			for other in items.values():
				if objects[other["object"]] != target and math.dist(point, objects[other["object"]]) < offset:
					raise ValueError(f"{name}: {check['read']} on {check['page']} lies nearer to {other['object']}")
			entry["checks"].append({"page": check["page"], "read": check["read"], "offset": round(offset, 4)})
		result[name] = entry
	return result


def observe(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that lie beyond the controls of the pages that show them; nothing here validates a place.

	``seed["observed"]`` maps a name to the ``page`` and ``read`` that supply the coordinate and to the reads that ``also`` show the
	part. Those have to agree within the seed's limit. For each page the result says how far the part lies beyond its controls.
	"""
	result = {}
	for name, item in seed["observed"].items():
		reads = [item, *item["also"]]
		if not item["also"]:
			raise ValueError(f"{name}: no second read shows it")
		points = [locate(seed, objects, read["page"], read["read"])[0] for read in reads]
		offsets = [math.dist(points[0], point) for point in points[1:]]
		if max(offsets) > seed["limit"]:
			raise ValueError(f"{name}: the reads place it {max(offsets):.4f} apart")
		reach = {}
		for read, point in zip(reads, points):
			if seed["pages"][read["page"]].get("frame") != "table":
				controls = [target for _, target in register._pairs(seed, read["page"], objects) if math.dist(target, point) >= register.HOLD_OUT]
				reach[read["page"]] = round(register.beyond(point, register.hull(controls)), 4)
		if not any(reach.values()):
			raise ValueError(f"{name}: every page encloses it, so the register can measure it")
		result[name] = {
			"x": round(points[0][0], 3), "y": round(points[0][1], 3), "page": item["page"], "read": item["read"], "beyond_hull": reach,
			"also": [{"page": read["page"], "read": read["read"], "offset": round(offset, 4)} for read, offset in zip(item["also"], offsets)],
		}
	return result


def drawn_points(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Point]:
	"""What the photographs of each ``raised`` part have to show, as ``{"drawn:<name>": point}`` for ``photo_cameras``."""
	return {f"drawn:{name}": locate(seed, objects, item["page"], item.get("by", item["read"]))[0] for name, item in seed["raised"].items()}


def raised(seed: dict[str, Any], objects: dict[str, Point], located: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""Measure raised parts on a drawing and check them against the places ``photo_cameras`` found.

	``seed["raised"]`` maps a name to its ``page`` and ``read``. ``by`` names another read of the same assembly on that page when
	the photographs show only that point of it. ``located`` holds the parts of a camera seed evaluated with
	``drawn_points`` among its objects, where the part of the same name is a check of ``drawn:<name>``. The page's controls
	must enclose the part, and the photographs must put the compared point within the limit and nearer to this part than to
	any other. The photographs only contradict or confirm; the coordinate is the drawing's.
	"""
	result = {}
	places = drawn_points(seed, objects)
	for name, item in seed["raised"].items():
		if "pdf_page" not in seed["pages"][item["page"]]:
			raise ValueError(f"{name}: it needs its read on a drawing")
		if name not in located or located[name].get("object") != f"drawn:{name}":
			raise ValueError(f"{name}: no part of the photographs checks it")
		point, enclosed = locate(seed, objects, item["page"], item["read"])
		if not enclosed or ("by" in item and not locate(seed, objects, item["page"], item["by"])[1]):
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		seen = (located[name]["x"], located[name]["y"])
		offsets = {other: math.dist(seen, place) for other, place in places.items()}
		if offsets[f"drawn:{name}"] > seed["limit"] or min(offsets, key=offsets.__getitem__) != f"drawn:{name}":
			raise ValueError(f"{name}: the photographs place it {offsets[f'drawn:{name}']:.4f} away, nearest to {min(offsets, key=offsets.__getitem__)}")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"], "offset": round(offsets[f"drawn:{name}"], 4), "photos": located[name]["photos"]}
	return result


def panel(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an upright back panel, seen from above on one drawing and face on or from behind on another.

	``seed["panel"]`` names the ``page`` with the view from above, the ``row`` of the panel's front edge on it, the ``edges`` of
	the panel along that row, and the ``elevation``, a drawing page of its own that ``verify`` checks against its PDF. The
	elevation's two ``controls`` are the same two edges, the player's left one first, so that a view from behind lists them right
	to left. Each part has its x on the page and names its read on the elevation. The two must put it at the same fraction of
	the panel's width within ``limit``. A part takes the x of its place along the panel and the y of the panel's plane, and the
	page's fit has to pass the register's hold-out for the distance by which that plane lies beyond the controls.

	The places are observed: the panel lies beyond the controls, and both views come from the manual.
	"""
	item = seed["panel"]
	page, height = item["page"], item["row"]
	pairs = register._pairs(seed, page, objects)
	transform = register.homography(pairs)
	(left, right), (first, last) = item["edges"], (control["pixel"][0] for control in item["elevation"]["controls"])
	reads = item["elevation"]["reads"]
	result = {}
	fractions = {}
	for name, part in item["parts"].items():
		above, behind = (part["x"] - left) / (right - left), (reads[part["elevation"]]["pixel"][0] - first) / (last - first)
		if not 0 < above < 1 or abs(above - behind) > item["limit"]:
			raise ValueError(f"{name}: the drawings put it at {above:.4f} and {behind:.4f} of the panel's width")
		x, y = register.project(transform, (part["x"], height))
		fractions[name] = (above, behind)
		result[name] = {"x": round(x, 3), "y": round(y, 3), "apart": round(abs(above - behind), 4), **register._hold_out(name, page, pairs, (x, y), seed["limit"])}
	for name, (above, _) in fractions.items():
		for other, (place, behind) in fractions.items():
			# Parts closer than the limit stand above each other; taking one for the other moves neither by more than that.
			if abs(place - above) > item["limit"] and abs(above - behind) < abs(place - behind):
				raise ValueError(f"{name} lies nearer to {other} on the elevation than {other} does")
	return result

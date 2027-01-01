"""Measure playfield positions on a flat scan and on photographs registered to it by homographies.

A register seed (``tools/seeds/<manufacturer>/<machine>-photo-register.json``) records, for each
image, its SHA-256 and pixel size and every point an independent reader measured on it. A page is one
of two kinds:

- ``"frame": "table"``: a flat scan of the bare playfield that the retained table uses as its own
  playfield picture, so a pixel divided by the image size is a table coordinate. Nothing is fitted, and
  nothing on the page is extrapolated. Without a table, a flat scan of the whole bare board defines the
  frame itself.
- a photograph with ``controls``: crisp parts (a drilled hole, a lane slot, a corner of the artwork),
  each with the coordinate of the same part's table object or of the same part's read on a scan page. A
  flat playfield seen from any angle maps to the frame by a homography, which is fitted by least squares.

``positions`` names, for each measured part, the read that places it and its ``checks``: a read of the
same part on another image, a table object, or, for a socket seen only by its barrel, that barrel shifted
by the mean barrel-to-part offset of the sockets named in ``like``. Every check must land within the
seed's limit. A photograph's fit leaves out, for each position, every control within ``HOLD_OUT`` of it,
so no check can rest on a calibration point at the part it confirms, whatever that point is called.

A point outside the convex hull of its page's remaining controls is extrapolated. Each position reports
whether it is ``enclosed``: measured on a scan or inside the hull, and confirmed by at least one
photograph inside its hull. A table object never encloses a position, because its author may have placed
it over the same scan.

A position may name two photographs in ``extrapolation``. It is then accepted outside their controls, but only
when both show different boards (each page names its ``board``), their points agree within ``AGREEMENT``, and
each fit predicts controls held out over at least ``REACH`` times the point's distance beyond the hull within
the seed's limit. A photograph whose controls enclose the point counts with distance 0, but only one of the
two may, and its leave-one-out error must stay within the limit. Anything less raises, so a position that
fails must drop the claim and stay unconfirmed.

``open_holes`` is an optional census of the drilled holes a reader found on the bare wood. Each entry
names the position that fills the hole, which must lie within the limit of it, or the ``part`` that
does, so an unexplained hole cannot be passed over.
"""

from __future__ import annotations

import functools
import math
import re
from operator import mul
from typing import Any

FORMAT = "pinmame-playfield-register"
MIN_CONTROLS = 6
# Controls nearer than this to a position belong to the same part and take no share in measuring or checking it.
HOLD_OUT = 0.02
# Terms of a claim that rests on extrapolation; see ``_extrapolation``.
AGREEMENT = 0.02
REACH = 2.0
MIN_HELD_OUT = 2

Point = tuple[float, float]
Matrix = list[list[float]]


def _solve(matrix: Matrix, values: list[float]) -> list[float]:
	size = len(values)
	rows = [list(row) + [value] for row, value in zip(matrix, values)]
	for col in range(size):
		pivot = max(range(col, size), key=lambda row: abs(rows[row][col]))
		rows[col], rows[pivot] = rows[pivot], rows[col]
		if abs(rows[col][col]) < 1e-12:
			raise ValueError("degenerate playfield register: the controls do not fix a homography")
		for row in range(size):
			if row != col:
				factor = rows[row][col] / rows[col][col]
				rows[row] = [a - factor * b for a, b in zip(rows[row], rows[col])]
	return [rows[i][size] / rows[i][i] for i in range(size)]


def _normalizer(points: list[Point]) -> tuple[float, float, float]:
	cx = sum(p[0] for p in points) / len(points)
	cy = sum(p[1] for p in points) / len(points)
	return cx, cy, math.sqrt(2) * len(points) / sum(math.hypot(p[0] - cx, p[1] - cy) for p in points)


def homography(pairs: list[tuple[Point, Point]]) -> dict[str, Any]:
	"""Least-squares homography from (pixel, playfield) pairs, solved on centred and scaled points."""
	source, target, h = _homography(tuple((px, py, qx, qy) for (px, py), (qx, qy) in pairs))
	return {"source": source, "target": target, "h": list(h)}


@functools.lru_cache(maxsize=8192)
def _homography(pairs: tuple[tuple[float, float, float, float], ...]) -> tuple[tuple[float, float, float], tuple[float, float, float], list[float]]:
	"""``homography``, kept for the same pairs: a record is often built from one register many times over."""
	source, target = _normalizer([pair[:2] for pair in pairs]), _normalizer([pair[2:] for pair in pairs])
	rows: Matrix = []
	values: list[float] = []
	for px, py, qx, qy in pairs:
		x, y = (px - source[0]) * source[2], (py - source[1]) * source[2]
		u, v = (qx - target[0]) * target[2], (qy - target[1]) * target[2]
		rows += [[x, y, 1.0, 0.0, 0.0, 0.0, -u * x, -u * y], [0.0, 0.0, 0.0, x, y, 1.0, -v * x, -v * y]]
		values += [u, v]
	columns = list(zip(*rows))
	normal = [[0.0] * 8 for _ in range(8)]
	for i in range(8):
		for j in range(i, 8):
			normal[i][j] = normal[j][i] = sum(map(mul, columns[i], columns[j]))
	return source, target, _solve(normal, [sum(map(mul, column, values)) for column in columns])


def project(transform: dict[str, Any], pixel: Point) -> Point:
	(sx, sy, ss), (tx, ty, ts), h = transform["source"], transform["target"], transform["h"]
	x, y = (pixel[0] - sx) * ss, (pixel[1] - sy) * ss
	w = h[6] * x + h[7] * y + 1.0
	return (h[0] * x + h[1] * y + h[2]) / w / ts + tx, (h[3] * x + h[4] * y + h[5]) / w / ts + ty


def distance(p: Point, q: Point) -> float:
	return math.hypot(p[0] - q[0], p[1] - q[1])


def hull(points: list[Point]) -> list[Point]:
	return list(_hull(tuple(points)))


@functools.lru_cache(maxsize=8192)
def _hull(points: tuple[Point, ...]) -> list[Point]:
	ordered = sorted(set(points))

	def chain(items: list[Point]) -> list[Point]:
		out: list[Point] = []
		for c in items:
			while len(out) > 1 and (out[-1][0] - out[-2][0]) * (c[1] - out[-2][1]) <= (out[-1][1] - out[-2][1]) * (c[0] - out[-2][0]):
				out.pop()
			out.append(c)
		return out[:-1]

	return chain(ordered) + chain(ordered[::-1])


def inside(point: Point, corners: list[Point]) -> bool:
	return all((b[0] - a[0]) * (point[1] - a[1]) >= (b[1] - a[1]) * (point[0] - a[0]) for a, b in zip(corners, corners[1:] + corners[:1]))


def _nearest(point: Point, corners: list[Point]) -> Point:
	"""The point of the hull's outline nearest to ``point``."""
	best = corners[0]
	for a, b in zip(corners, corners[1:] + corners[:1]):
		dx, dy = b[0] - a[0], b[1] - a[1]
		length = dx * dx + dy * dy
		t = min(1.0, max(0.0, ((point[0] - a[0]) * dx + (point[1] - a[1]) * dy) / length)) if length else 0.0
		best = min(best, (a[0] + t * dx, a[1] + t * dy), key=lambda p: distance(p, point))
	return best


def beyond(point: Point, corners: list[Point]) -> float:
	"""How far ``point`` lies outside the hull; 0 inside it."""
	return 0.0 if inside(point, corners) else distance(point, _nearest(point, corners))


def _left_out(pairs: list[tuple[Point, Point]]) -> list[float]:
	"""How far the fit of the other controls puts each control from its place."""
	return [distance(project(homography(pairs[:i] + pairs[i + 1:]), pixel), target) for i, (pixel, target) in enumerate(pairs)]


def _hold_out(name: str, key: str, pairs: list[tuple[Point, Point]], point: Point, limit: float) -> dict[str, Any]:
	"""Fit ``pairs`` without its outermost controls towards ``point`` and require them to be predicted within ``limit``.

	A photograph whose controls enclose ``point`` has no distance to prove; each of its controls must be predicted by the others instead.
	"""
	corners = hull([target for _, target in pairs])
	reach = beyond(point, corners)
	if not reach:
		worst = max(_left_out(pairs))
		if worst > limit:
			raise ValueError(f"{name}: {key} encloses it but misses a control left out of its fit by {worst:.4f}, more than {limit}")
		return {"beyond_hull": 0.0, "leave_one_out_max": round(worst, 4)}
	edge = _nearest(point, corners)
	toward = lambda pair: (pair[1][0] - edge[0]) * (point[0] - edge[0]) + (pair[1][1] - edge[1]) * (point[1] - edge[1])
	ordered = sorted(pairs, key=toward, reverse=True)
	for count in range(MIN_HELD_OUT, len(ordered) - MIN_CONTROLS + 1):
		held, kept = ordered[:count], ordered[count:]
		span = max(beyond(target, hull([q for _, q in kept])) for _, target in held)
		if span >= REACH * reach:
			transform = homography(kept)
			worst = max(distance(project(transform, pixel), target) for pixel, target in held)
			if worst > limit:
				raise ValueError(f"{name}: {key} misses a held-out control by {worst:.4f}, more than {limit}")
			return {"beyond_hull": round(reach, 4), "held_out": count, "hold_out_distance": round(span, 4), "worst_held_out_error": round(worst, 4)}
	raise ValueError(f"{name}: {key} has no controls to hold out over {REACH:g} times the {reach:.4f} beyond its hull")


def _extrapolation(seed: dict[str, Any], pairs: dict[str, list[tuple[Point, Point]]], name: str, here: Point, recorded: Point) -> dict[str, Any]:
	"""The figures of a position accepted outside the controls of two photographs; raises unless every term holds."""
	item = seed["positions"][name]
	keys = item["extrapolation"]
	if len(keys) != 2 or keys[0] == keys[1]:
		raise ValueError(f"{name}: extrapolation needs two photographs, not {keys}")
	pages = [seed["pages"][key] for key in keys]
	if any(page.get("frame") == "table" for page in pages):
		raise ValueError(f"{name}: extrapolation needs photographs with their own fits, not a scan page")
	if not all(page.get("board") for page in pages) or pages[0]["board"] == pages[1]["board"] or pages[0]["image"]["sha256"] == pages[1]["image"]["sha256"]:
		raise ValueError(f"{name}: extrapolation needs photographs of two named, different boards")
	points, figures = [], {}
	for key in keys:
		reads = [entry["read"] for entry in (item, *item["checks"]) if entry.get("page") == key and "like" not in entry]
		if len(reads) != 1:
			raise ValueError(f"{name}: extrapolation needs one direct read of it on {key}")
		(point,), _ = _locate(seed, pairs, key, reads, here)
		points.append(point)
		kept = [pair for pair in pairs[key] if distance(pair[1], here) >= HOLD_OUT]
		corners = hull([target for _, target in kept])
		# The farthest of the points that the claim covers sets the distance to prove.
		figures[key] = _hold_out(name, key, kept, max((point, here, recorded), key=lambda p: beyond(p, corners)), seed["limit"])
	if not any("held_out" in item for item in figures.values()):
		raise ValueError(f"{name}: both photographs enclose it, so it is not extrapolated")
	apart = distance(*points)
	if apart > min(AGREEMENT, seed["limit"]):
		raise ValueError(f"{name}: {keys[0]} and {keys[1]} place it {apart:.4f} apart")
	return {"pages": figures, "disagreement": round(apart, 4)}


def extrapolation_figures(data: dict[str, Any]) -> str:
	"""The figures of ``_extrapolation`` in words, for a note or a report."""
	return "; ".join(
		f"{key}: {v['beyond_hull']} beyond its controls, {v['held_out']} controls held out over {v['hold_out_distance']}, worst error {v['worst_held_out_error']}" if "held_out" in v else f"{key}: 0 beyond its controls, largest leave-one-out error {v['leave_one_out_max']}"
		for key, v in data["pages"].items())


def _pairs(seed: dict[str, Any], key: str, objects: dict[str, Point]) -> list[tuple[Point, Point]]:
	pairs = []
	for control in seed["pages"][key]["controls"]:
		if "object" in control:
			target = objects[control["object"]]
		else:
			scan = seed["pages"][control["page"]]
			if scan.get("frame") != "table":
				raise ValueError(f"{key}: a control may only be tied to a scan page, not to {control['page']}")
			target = _on_scan(scan, control["read"])
		pairs.append((tuple(control["pixel"]), target))
	return pairs


def _on_scan(page: dict[str, Any], read: str) -> Point:
	(x, y), (width, height) = page["reads"][read]["pixel"], (page["image"]["width"], page["image"]["height"])
	return x / width, y / height


def _locate(seed: dict[str, Any], pairs: dict[str, list[tuple[Point, Point]]], key: str, reads: list[str], away_from: Point) -> tuple[list[Point], bool]:
	"""The frame points of ``reads`` on page ``key``, and whether the first is enclosed, with controls at ``away_from`` held out."""
	page = seed["pages"][key]
	if page.get("frame") == "table":
		return [_on_scan(page, read) for read in reads], True
	kept = [pair for pair in pairs[key] if distance(pair[1], away_from) >= HOLD_OUT]
	if len(kept) < MIN_CONTROLS:
		raise ValueError(f"{key}: a playfield register needs at least {MIN_CONTROLS} controls")
	transform = homography(kept)
	pixels = [tuple(page["reads"][read]["pixel"]) for read in reads]
	return [project(transform, pixel) for pixel in pixels], inside(pixels[0], hull([pixel for pixel, _ in kept]))


def evaluate(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Fit every page and measure every position; ``objects`` holds the table objects' normalized points.

	Returns ``{"pages": ..., "positions": ...}``. Raises when a page has too few controls or a position
	has no check on another page, one that leads back to the measurement, or one beyond the seed's limit.
	"""
	if seed.get("format") != FORMAT:
		raise ValueError("not a playfield register seed")
	limit = seed["limit"]
	result: dict[str, Any] = {"limit": limit, "pages": {}, "positions": {}}
	pairs: dict[str, list[tuple[Point, Point]]] = {}
	for key, page in seed["pages"].items():
		# One spelling per digest, so that two pages of one image are recognized as such.
		if not re.fullmatch(r"[0-9a-f]{64}", page["image"]["sha256"]):
			raise ValueError(f"{key}: the image digest is not a lower-case SHA-256")
		if page.get("frame") == "table":
			result["pages"][key] = {"controls": 0}
			continue
		pairs[key] = _pairs(seed, key, objects)
		if len(pairs[key]) < MIN_CONTROLS:
			raise ValueError(f"{key}: a playfield register needs at least {MIN_CONTROLS} controls")
		transform = homography(pairs[key])
		residuals = [distance(project(transform, pixel), target) for pixel, target in pairs[key]]
		result["pages"][key] = {"controls": len(pairs[key]), "residual_max": round(max(residuals), 4), "leave_one_out_max": round(max(_left_out(pairs[key])), 4)}
	placed: dict[str, Point] = {}
	measured_inside: dict[str, bool] = {}
	for name, item in seed["positions"].items():
		(rough,), _ = _locate(seed, pairs, item["page"], [item["read"]], (9.0, 9.0))
		(placed[name],), measured_inside[name] = _locate(seed, pairs, item["page"], [item["read"]], rough)
	for name, item in seed["positions"].items():
		here = placed[name]
		checks = []
		for check in item["checks"]:
			if "object" in check:
				checks.append({"object": check["object"], "offset": round(distance(here, objects[check["object"]]), 4)})
				continue
			like = list(check.get("like", {}).items())
			reads = seed["pages"][check["page"]]["reads"]
			if seed["pages"][check["page"]]["image"]["sha256"] == seed["pages"][item["page"]]["image"]["sha256"]:
				raise ValueError(f"{name}: its check {check} is not independent of the measurement")
			(seen, *others), enclosed = _locate(seed, pairs, check["page"], [check["read"], *(read for _, read in like)], here)
			for (other, read), point in zip(like, others):
				if distance(placed[other], here) < HOLD_OUT or distance(point, seen) < HOLD_OUT or reads[read]["pixel"] == reads[check["read"]]["pixel"]:
					raise ValueError(f"{name}: its check {check} is not independent of the measurement")
			if like:
				seen = tuple(seen[axis] - sum(point[axis] - placed[other][axis] for (other, _), point in zip(like, others)) / len(like) for axis in (0, 1))
			checks.append({"page": check["page"], "offset": round(distance(here, seen), 4), "enclosed": enclosed})
		offsets = [check["offset"] for check in checks]
		if not any("page" in check for check in checks) or max(offsets) > limit:
			raise ValueError(f"{name}: its checks {offsets} do not confirm the measurement within {limit}")
		result["positions"][name] = {
			"x": round(here[0], 3), "y": round(here[1], 3), "page": item["page"], "read": item["read"], "checks": checks,
			"enclosed": measured_inside[name] and any(check.get("enclosed", False) for check in checks),
		}
		if "extrapolation" in item:
			result["positions"][name]["extrapolation"] = _extrapolation(seed, pairs, name, here, objects.get(name, here))
	if "open_holes" in seed:
		result["open_holes"] = []
		for hole in seed["open_holes"]:
			page = seed["pages"][hole["page"]]
			seen = (hole["pixel"][0] / page["image"]["width"], hole["pixel"][1] / page["image"]["height"]) if page.get("frame") == "table" else project(homography(pairs[hole["page"]]), tuple(hole["pixel"]))
			entry = {"page": hole["page"], "x": round(seen[0], 3), "y": round(seen[1], 3)}
			if "position" in hole:
				offset = distance(seen, placed[hole["position"]])
				if offset > limit:
					raise ValueError(f"{hole['position']}: the open hole at {hole['pixel']} on {hole['page']} lies {offset:.4f} from it")
				entry.update(position=hole["position"], offset=round(offset, 4))
			else:
				entry["part"] = hole["part"]
			result["open_holes"].append(entry)
	return result

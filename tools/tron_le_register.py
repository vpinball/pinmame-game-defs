"""Measure the TRON: Legacy Limited Edition's parts on the machine's own drawings and photographs.

The frame is the playfield of the retained Limited Edition table. The bare board of the Pro, which both
editions share but for a few parts, is carried into that frame by the inserts and slots that the table and
the board have in common. Every part then needs a check on the Limited Edition itself: the same part on one
of its location drawings, the number the drawing prints for it, or the part on a photograph of the underside
of a Limited Edition. A table object that agrees with the measurement keeps its coordinate; one that does
not is replaced by the measurement.

The location drawings of the two editions are the same artwork with other numbers, so a part that is found
on both needs no controls around it: with each part left out in turn, the outermost ones included, the fits
still find it within .02. A read of the photograph or of a printed number must lie among the controls.

The light tubes on the ramps come from the outlines of the table's lights, not from the lights' centres, which
stand beside the tubes. A ramp's measured switches must lie between its two tubes. Nothing but the table gives the
tubes' places, so they are only observed. So are the parts of the back panel, which rest on its drawing: photographs give
that drawing its scale but do not confirm its parts. ``OBSERVED`` lists them with the reflectors of the slingshots, where
the table contradicts the drawing. ``ONE_DRAWING`` lists the validated parts that only the manual's drawing shows.
"""

from __future__ import annotations

import hashlib
import math
import os
import sys
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
for import_root in (TOOLS.parent / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import playfield_register as register  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402

GAME = "trn_174h"
REGISTER = Path("tools/seeds/stern/tron-legacy-limited-edition-2011-register.json")
REGISTER_SHA = "e130defd0217edfc5aff9a08294ebd8069411f880bd63c3af48f78016661509d"
RETAINED = "by-machine/stern.tron-legacy-limited-edition.2011"
RETAINED_SHA = "8f141a30616ba7352fb99320f24e72991803b8a261f6bbaade8f3ca1cb176f7c"
MANUAL = "manual.tron-legacy-pro-le.2011"
TABLE = "vpx-table.tron-legacy-le-v11"
BOARD = "scan.tron-legacy-pro.bare-playfield"
UNDERSIDE = "photo.tron-legacy-limited-edition.underside"
# The photographs that give the sheet's edges on the back panel; the same two show the reflectors.
PANEL_PHOTOGRAPHS = ["photo.tron-legacy-limited-edition.gallery-second-machine-high", "photo.tron-legacy-limited-edition.gallery-second-machine-low"]
REFLECTOR_PHOTOGRAPHS = PANEL_PHOTOGRAPHS

Point = register.Point

PLAYFIELD_GI = [f"gi-{n:02d}" for n in range(1, 26)]
REFLECTORS = ["reflector-left", "reflector-right"]
STANDUPS = [f"standup-{n}" for n in range(1, 5)]
PANEL_GI = [f"panel-{n}" for n in range(1, 7)]
OBSERVED = {*PANEL_GI, "panel-dome-left", "panel-dome-right", "recognizer-motor", *REFLECTORS}
ONE_DRAWING = {"arch-left", "arch-right"}
# Pro lamp whose insert holds the Limited Edition lamp. The Limited Edition's own inserts 51 to 53 have no Pro lamp.
LAMP_INSERTS = {
	1: 14, 2: 15, 3: 16, 4: 17, 5: 18, 6: 19, 7: 20, 8: 8, 9: 9, 10: 43, 11: 42, 12: 41, 13: 40, 14: 59, 15: 66, 16: 64, 17: 21, 18: 22, 19: 23, 20: 24,
	21: 25, 22: 26, 23: 7, 24: 6, 25: 5, 26: 3, 27: 4, 28: 27, 29: 10, 30: 11, 31: 12, 32: 13, 33: 37, 34: 38, 35: 34, 36: 32, 37: 31, 38: 30, 39: 29, 40: 28,
	42: 39, 43: 33, 45: 35, 49: 57, 50: 58, 54: 44, 55: 50, 56: 52, 57: 53, 58: 51, 59: 49, 60: 48, 61: 45, 62: 63, 63: 55, 64: 56,
}
# The general illumination socket that each of the table's authoring lights stands for, and so the placement that keeps its number.
# The table has no light for gi-20 and the panel's six, so those take numbers of lights that stand for no socket.
GI_LIGHTS = {
	"gi-01": 23, "gi-02": 24, "gi-03": 20, "gi-04": 19, "gi-05": 17, "gi-06": 18, "gi-07": 21, "gi-08": 22, "gi-09": 26, "gi-10": 14, "gi-11": 13, "gi-12": 12, "gi-13": 11,
	"gi-14": 2, "gi-15": 1, "gi-16": 3, "gi-17": 25, "gi-18": 27, "gi-19": 28, "gi-20": 31, "gi-21": 66, "gi-22": 67, "gi-23": 6, "gi-24": 5, "gi-25": 7,
	"reflector-left": 4, "reflector-right": 8,
	"panel-1": 15, "panel-2": 32, "panel-3": 9, "panel-4": 10, "panel-5": 30, "panel-6": 16,
}

# position -> (name on the Pro's board or drawings, table object, printed numbers that name it)
PARTS: dict[str, tuple[str, str | None, tuple[tuple[str, str], ...]]] = {
	"target-1": ("standup-4", "Primitive.sw1p", ()), "target-2": ("standup-3", "Primitive.sw2p", ()),
	"target-3": ("standup-2", "Primitive.sw3p", ()), "target-4": ("standup-1", "Primitive.sw4p", ()),
	"target-7": ("target-7", "Primitive.sw7p", ()), "target-8": ("target-8", "Primitive.sw8p", ()), "target-13": ("target-13", "Primitive.sw13p", ()), "target-48": ("target-48", "Primitive.sw48p", ()),
	"scoop": ("eject-opening", "Kicker.sw11", (("page-058", "18"),)),
	"arcade-bulb": ("eject-opening", "Light.Flasher7", (("page-058", "18"),)),
	**{f"slot-{n}": (f"slot-{n}", f"Trigger.sw{n}", ()) for n in (12, 14, 24, 25, 28, 29, 39, 43, 46)},
	"trough-4": ("trough-4", None, ()), "trough-3": ("trough-3", None, ()), "trough-2": ("trough-2", None, ()),
	"up-kicker": ("up-kicker", "Kicker.BallRelease", (("page-058", "1"),)), "lane-slot": ("lane-slot", "Trigger.ShooterLane", ()),
	"sling-left-rear": ("sling-left-rear", None, ()), "sling-left-front": ("sling-left-front", None, ()),
	"sling-right-rear": ("sling-right-rear", None, ()), "sling-right-front": ("sling-right-front", None, ()),
	"bumper-left": ("bumper-left", "Bumper.Bumper2b", ()), "bumper-right": ("bumper-right", "Bumper.Bumper1b", ()), "bumper-bottom": ("bumper-bottom", "Bumper.Bumper3b", ()),
	**{f"ramp-{n}": (f"ramp-{n}", f"Trigger.sw{n}", (("page-056", str(n)),)) for n in (34, 35, 37, 38)},
	"spinner-36": ("spinner-36", "Spinner.sw36", ()), "spinner-44": ("spinner-44", "Spinner.sw44", ()),
	"disc-opto": ("disc-opto", None, (("page-056", "41"),)),
	"bank-1": ("bank-1", None, ()), "bank-2": ("bank-2", None, ()), "bank-3": ("bank-3", None, ()), "bank-assembly": ("bank-assembly", None, ()),
	"pivot-left": ("pivot-left", "Flipper.LeftFlipper", ()), "pivot-right": ("pivot-right", "Flipper.RightFlipper", ()), "pivot-upper": ("pivot-upper", "Flipper.LeftFlipper1", ()),
	"launch": ("launch", None, (("page-058", "2"),)), "eject-coil": ("eject-coil", None, (("page-058", "4"),)), "disc": ("disc", "Primitive.Disc1", ()),
	"relay-bank": ("relay-bank", None, (("page-058", "6"),)), "relay-direction": ("relay-direction", None, (("page-058", "22"),)), "relay-motor": ("relay-motor", None, (("page-058", "30"),)),
	"post": ("post", "Wall.UpPost", ()), "sling-coil-left": ("sling-coil-left", None, ()), "sling-coil-right": ("sling-coil-right", None, ()),
	"zen-opening": ("zen-opening", "Light.F117", (("page-058", "17"),)),
	"dome-right-rear": ("dome-19", "Light.Flasher2", (("page-058", "19 rear"),)), "dome-right-front": ("dome-23", "Light.Flasher1", (("page-058", "19 front"),)),
	"dome-left-rear": ("dome-25", "Light.Flasher5", (("page-058", "25 rear"),)), "dome-left-front": ("dome-22", "Light.Flasher6", (("page-058", "25 front"),)),
	"arch-left": ("arch-left", None, (("page-058", "20"),)), "arch-right": ("arch-right", None, (("page-058", "21"),)),
	"ring-26": ("ring-26", "Light.F126", (("page-058", "26"),)), "ring-27": ("ring-27", "Light.F127", (("page-058", "27"),)),
	"wedge-31-1": ("wedge-31-1", None, (("page-058", "31"),)), "wedge-31-2": ("wedge-31-2", None, (("page-058", "31"),)),
	"wedge-32-1": ("wedge-32-1", None, (("page-058", "32"),)), "wedge-32-2": ("wedge-32-2", None, (("page-058", "32"),)),
	**{name: (name, None if name == "gi-20" else f"Light.GI_{number}", ()) for name, number in GI_LIGHTS.items() if not name.startswith("panel-")},
	**{f"lamp-{n}": (f"lamp-{pro}", f"Light.l{n}", ()) for n, pro in LAMP_INSERTS.items()},
}
# ramp -> the table's lights on its tubes, the corners where the outline of the long one ends, and the ramp's switches
RAMP_TUBES = {
	"left": ("Rampenlicht2", ((120, 404), (517, 245)), ("ramp-35", "ramp-37")),
	"right": ("Rampenlicht1", ((892, 270), (778, 263)), ("ramp-38", "ramp-34")),
}
TABLE_EXTRACTION = "stern/tron-legacy-limited-edition-2011/vpxtool-extract-v11"
TABLE_SIZE = (952.0, 2115.0)
# One point for every so many table units along the long outline.
TUBE_STEP = 120.0
# Parts that neither a drawing nor the inner area of the photograph confirms, with the reason the record still places them.
HIDDEN_BY_DOME = "A raised dome hides this socket on the location drawings. The photograph shows it here, just outside the parts that calibrate it, and the table has a bulb here."
UNCHECKED = {
	"gi-01": HIDDEN_BY_DOME, "gi-13": HIDDEN_BY_DOME,
	"lane-slot": "The slit of switch 23 is on the board scan and in the table; the drawings show only the launcher's plate in front of it.",
	"gi-08": "A raised dome hides this socket on the Limited Edition's drawings, as on the Pro's. The manual's parts drawing (PDF page 41) shows it and the wiring diagram (PDF page 94) needs it for its printed total of 25 #44 bulbs; neither page names an edition. The table has a bulb .038 away.",
	"gi-21": "The drawings hide this socket under the FLYNN'S plastic. The board has its hole, the table has the bulb there and the wiring diagram (PDF page 94) needs it for its printed total of 25 #44 bulbs.",
}
WITHOUT_TABLE = {"gi-08"}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if sha(root / REGISTER) != REGISTER_SHA:
		raise RuntimeError(f"register seed changed: {REGISTER}")
	return load_json(root / REGISTER)


class Fit:
	"""A homography whose controls near the measured part are left out, so that no part confirms itself."""

	def __init__(self, pairs: list[tuple[Point, Point]]) -> None:
		self.pairs = pairs

	def __call__(self, pixel: Point, away_from: Point) -> tuple[Point, bool]:
		kept = [pair for pair in self.pairs if register.distance(pair[1], away_from) >= register.HOLD_OUT]
		if len(kept) < register.MIN_CONTROLS:
			raise ValueError("too few controls")
		return register.project(register.homography(kept), pixel), register.inside(pixel, register.hull([p for p, _ in kept]))

	def errors(self) -> list[float]:
		return sorted(register.distance(self(pixel, target)[0], target) for pixel, target in self.pairs)


def _keep(seed: dict[str, Any], name: str) -> float:
	return seed["limits"]["keep_insert" if name.startswith(("lamp-", "gi-")) else "keep_part"]


def _panel_shares(corners: dict[str, list[float]], pixels: list[list[float]]) -> list[float]:
	"""How far along the drawn panel each pixel lies, 0 at its left end and 1 at its right end, in the drawing's oblique view."""
	(ox, oy), (lx, ly), (sx, sy) = corners["top_left"], corners["bottom_left"], corners["top_right"]
	ax, ay, bx, by = lx - ox, ly - oy, sx - ox, sy - oy
	return [((px - ox) * by - (py - oy) * bx) / (ax * by - ay * bx) for px, py in pixels]


def back_panel(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Shares of the panel's width, from the holes in the exploded view; the assembled front view must agree."""
	panel, front = seed["back_panel"], seed["back_panel"]["front_view"]

	def shares(view: dict[str, Any], pixels: list[list[float]]) -> list[float]:
		corners = {"top_left": view["corners"]["top_left"], "bottom_left": view["corners"]["bottom_left"], "top_right": view["corners"]["top_right"]}
		# The helper measures along the side from its first to its second corner.
		return _panel_shares({"top_left": corners["top_left"], "bottom_left": corners["top_right"], "top_right": corners["bottom_left"]}, pixels)

	holes = shares(panel, [*panel["sockets"], *panel["domes"]])
	# The assembled view shows the front, also standing on its head, so its left end is the player's right.
	seen = [1 - share for share in shares(front, front["sockets"])][::-1]
	limit = seed["limits"]["keep_insert"]
	out = {}
	for index, (name, share) in enumerate(zip([*PANEL_GI, "panel-dome-left", "panel-dome-right"], holes, strict=True)):
		checks = []
		if index < 6:
			offset = round(abs(share - seen[index]), 4)
			if offset > limit:
				raise ValueError(f"{name}: the two views of the back panel disagree by {offset}")
			checks.append({"back_panel": "front view", "offset": offset})
		out[name] = {"share": share, "checks": checks}
	slot, arm = shares(panel, panel["arm_slot"]), 1 - shares(front, [front["arm"]])[0]
	if not min(slot) <= arm <= max(slot):
		raise ValueError("the Recognizer's arm does not leave the panel through its slot")
	out["recognizer-motor"] = {"share": sum(slot) / 4, "checks": [{"back_panel": "arm in the front view", "offset": round(abs(arm - sum(slot) / 4), 4)}]}
	return out


def single_drawing(out: dict[str, dict[str, Any]], drawn_on_the_pro: list[str]) -> list[str]:
	"""The validated parts that only the manual's drawing shows: no table object, board, photograph or hole gives their place."""
	twins = {name: part[0] for name, part in PARTS.items()}
	return sorted(name for name, twin in twins.items() if twin in drawn_on_the_pro and out[name]["status"] == "validated"
		and not out[name]["basis"].startswith("table object") and not any("photograph" in check or "photographs" in check for check in out[name]["checks"]))


def _along(line: list[Point]) -> tuple[list[float], Callable[[float], Point]]:
	lengths = [0.0]
	for a, b in zip(line, line[1:]):
		lengths.append(lengths[-1] + math.dist(a, b))

	def at(length: float) -> Point:
		index = min(max(sum(1 for known in lengths if known <= length) - 1, 0), len(line) - 2)
		part = (length - lengths[index]) / ((lengths[index + 1] - lengths[index]) or 1.0)
		return line[index][0] + part * (line[index + 1][0] - line[index][0]), line[index][1] + part * (line[index + 1][1] - line[index][1])

	return lengths, at


def read_tubes(extraction: Path) -> dict[str, dict[str, Any]]:
	"""Points on each ramp's tubes: the middle of every short light, and the centre line of the long one at even steps."""
	out = {}
	for ramp, (prefix, (start, end), _) in RAMP_TUBES.items():
		lights = {}
		for path in sorted((extraction / "gameitems").glob(f"Light.{prefix}*.json"), key=lambda path: (len(path.name), path.name)):
			data = load_json(path)
			lights[path.name.split(".")[1]] = [(point["x"], point["y"]) for point in data.get("Light", data)["drag_points"]]
		outline = lights.pop(prefix)
		index = next(i for i, point in enumerate(outline) if math.dist(point, start) < 1.5)
		outline = outline[index:] + outline[:index]
		turn = next(i for i, point in enumerate(outline) if math.dist(point, end) < 1.5)
		edge, opposite = outline[: turn + 1], outline[turn + 1 :]
		(lengths, at), (other, across) = _along(edge), _along(opposite)
		facing = [across(other[-1] * i / 2000) for i in range(2001)]
		steps = round(lengths[-1] / TUBE_STEP)
		line = []
		for step in range(steps):
			here = at(lengths[-1] * (step + .5) / steps)
			there = min(facing, key=lambda point: math.dist(point, here))
			line.append(((here[0] + there[0]) / 2, (here[1] + there[1]) / 2))
		middle = {name: (sum(x for x, _ in points) / len(points), sum(y for _, y in points) / len(points)) for name, points in lights.items()}

		def share(point: Point) -> list[float]:
			return [round(point[0] / TABLE_SIZE[0], 3), round(point[1] / TABLE_SIZE[1], 3)]

		out[ramp] = {"short_lights": {name: share(point) for name, point in middle.items()}, "long_light": [share(point) for point in line]}
	return out


def _between(lines: list[list[Point]], here: Point) -> float:
	"""How far the part is from the middle between the ramp's two tubes, each given as points in order along it."""
	points = []
	for line, whole in enumerate(lines):
		length = 0.0
		for before, point in zip([whole[0], *whole], whole):
			length += register.distance(before, point)
			points.append((line, length, point))
	line, length, nearest = min(points, key=lambda item: register.distance(item[2], here))
	# A point that lies as far away along the tube as it does directly is farther along the same tube, not on the other one.
	beyond = [p for a, b, p in points if (a != line or abs(b - length) > 1.5 * register.distance(p, nearest)) and (p[0] - here[0]) * (nearest[0] - here[0]) + (p[1] - here[1]) * (nearest[1] - here[1]) < 0]
	other = min(beyond, key=lambda point: register.distance(point, here))
	return register.distance(((nearest[0] + other[0]) / 2, (nearest[1] + other[1]) / 2), here)


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and sources; raises when a part has no check."""
	import curate_tron_le_spatial as table_curator
	import curate_tron_pro_spatial as pro
	import tron_le_photographs as photographs

	seed, pro_seed = read_seed(root), pro.read_seed(root)
	known = pro.positions(root)["positions"]
	geometry = table_curator.CandidateGeometry(root / table_curator.SPATIAL_EVIDENCE_PATH.relative_to(table_curator.ROOT))
	board, limits = pro_seed["pages"]["board"], seed["limits"]

	def table(reference: str) -> Point:
		kind, name = reference.split(".", 1)
		return geometry.point(name, kind)

	common = [(register._on_scan(board, read), table(f"Light.{light}")) for light, read in pro_seed["ramp_table_controls"].items()]
	common += [(register._on_scan(board, read), table(f"Trigger.{part}")) for part, read in pro_seed["ramp_table_parts"].items()]
	bridge = Fit(common)

	def carry(point: Point) -> Point:
		return bridge(point, register.project(whole, point))[0]

	whole = register.homography(common)
	carried = {name: carry((item["x"], item["y"])) for name, item in known.items()}
	pages = {}
	for key, page in seed["pages"].items():
		reads = {name: tuple(item["pixel"]) for name, item in page["matches"].items() if item["score"] >= seed["match_score"]}
		pages[key] = (Fit([(pixel, carried[name]) for name, pixel in reads.items() if name in carried and name not in STANDUPS]), reads, page)
	photograph = seed["photograph"]
	photo = Fit([(tuple(pixel), carried[name]) for name, pixel in photograph["controls"].items()])
	on_photo = {name: tuple(pixel) for name, pixel in {**photograph["controls"], **photograph["parts"]}.items()}

	def checks(name: str, twin: str | None, numbers: tuple[tuple[str, str], ...], here: Point) -> list[dict[str, Any]]:
		found = []

		def add(fit: Fit, pixel: Point, limit: float, label: dict[str, Any], same_artwork: bool = False) -> None:
			there, enclosed = fit(pixel, here)
			offset = round(register.distance(there, here), 4)
			if offset > limit:
				raise ValueError(f"{name}: {label} puts it {offset} away")
			found.append({**label, "offset": offset, **({} if same_artwork else {"enclosed": enclosed})})

		drawn = {"bank-assembly": "bank-fixings"}.get(twin, twin)
		for key, (fit, reads, page) in pages.items():
			if twin in STANDUPS:
				# The drawings show a target's symbol in front of its place in the opening, all four by the same amount.
				if set(STANDUPS) <= set(reads):
					row = {one: fit(reads[one], here)[0] for one in STANDUPS}
					shift = [sum(row[one][axis] - carried[one][axis] for one in STANDUPS if one != twin) / 3 for axis in (0, 1)]
					offset = round(register.distance((row[twin][0] - shift[0], row[twin][1] - shift[1]), here), 4)
					if offset > limits["check"]:
						raise ValueError(f"{name}: {key} draws it {offset} out of the row")
					found.append({"page": key, "in_the_row_of_four": True, "offset": offset})
			elif drawn in reads:
				add(fit, reads[drawn], limits["check"], {"page": key}, True)
		if (seen := twin or f"own-{name}") in on_photo:
			add(photo, on_photo[seen], limits["check"], {"photograph": "underside"})
		if name.startswith("lamp-") and (number := name.removeprefix("lamp-")) in seed["pages"]["page-060"]["numbers"]:
			numbers = (*numbers, ("page-060", number))
		for key, number in numbers:
			limit = limits["check" if name.startswith("lamp-") else "number"]
			add(pages[key][0], tuple(pages[key][2]["numbers"][number]), limit, {"page": key, "number": number})
		return found

	out: dict[str, dict[str, Any]] = {}

	def place(name: str, twin: str | None, reference: str | None, numbers: tuple[tuple[str, str], ...], measured: Point | None = None) -> None:
		here = measured or carried[twin]
		found = checks(name, twin, numbers, here)
		firm = any(check.get("enclosed", True) for check in found)
		if not firm and name in UNCHECKED and name not in WITHOUT_TABLE and register.distance(table(reference), here) > limits["check"]:
			raise ValueError(f"{name}: neither the drawings nor the table confirm it")
		if not firm and name not in UNCHECKED and not name.startswith("trough-"):
			raise ValueError(f"{name}: nothing on the Limited Edition itself confirms it")
		item: dict[str, Any] = {"checks": found, **({} if firm or name not in UNCHECKED else {"without_enclosed_check": UNCHECKED[name]})}
		sources = [MANUAL] if any("page" in check for check in found) else []
		if any("photograph" in check for check in found):
			sources.append(UNDERSIDE)
		offset = round(register.distance(table(reference), here), 4) if reference else None
		if reference and offset <= _keep(seed, name):
			point, item["basis"], sources = table(reference), f"table object {reference}", [TABLE, *sources]
			found.append({"pro_board": twin, "offset": offset})
		else:
			point, item["basis"] = (round(here[0], 3), round(here[1], 3)), "the Pro's board, carried over by the shared inserts and slots"
			if reference:
				item["rejected_table_object"] = {"object": reference, "offset": offset}
		if twin:
			sources += [source for source in known[twin]["sources"] if source in (BOARD, MANUAL) and source not in sources]
		out[name] = {"x": point[0], "y": point[1], **item, "sources": sources}

	for name, (twin, reference, numbers) in PARTS.items():
		place(name, twin, reference, numbers)
	for number in (51, 52, 53):
		name, light = f"lamp-{number}", table(f"Light.l{number}")
		found = checks(name, None, (), light)
		if not {"page", "photograph"} <= {key for check in found for key in check}:
			raise ValueError(f"{name}: the drawing and the photograph must both show the insert")
		out[name] = {"x": light[0], "y": light[1], "checks": found, "basis": f"table object Light.l{number}", "sources": [TABLE, MANUAL, UNDERSIDE]}
	for number, bumper in ((46, "bumper-left"), (47, "bumper-right"), (48, "bumper-bottom")):
		light, here = f"Light.l{number}", carried[bumper]
		page = pages["page-060"]
		ring, _ = page[0](tuple(seed["pages"]["page-060"]["rings"][str(number)]), here)
		if register.distance(ring, here) > limits["check"]:
			raise ValueError(f"lamp-{number}: the drawing prints it at another bumper")
		light_agrees = register.distance(table(light), here) <= limits["check"]
		if light_agrees != (number == 47):
			raise ValueError(f"lamp-{number}: the table's three bumper lights stand elsewhere than recorded")
		own = {"x": table(light)[0], "y": table(light)[1], "basis": f"table object {light}"} if light_agrees else {"rejected_table_object": {"object": light, "offset": round(register.distance(table(light), here), 4)}}
		out[f"lamp-{number}"] = {**out[bumper], **own, "checks": [*out[bumper]["checks"], {"page": "page-060", "number": str(number), "offset": round(register.distance(ring, here), 4)}]}
	flasher = tuple(sum(table(light)[axis] for light in ("Light.f129", "Light.l54")) / 2 for axis in (0, 1))
	insert = out["lamp-54"]
	offset = round(register.distance(flasher, (insert["x"], insert["y"])), 4)
	if offset > limits["check"]:
		raise ValueError("flasher 29 does not light the RECOGNIZER insert in the table")
	out["recognizer-flasher"] = {**insert, "basis": "projected onto the insert that the bulb shares with lamp 54", "checks": [*insert["checks"], {"table": "Light.f129", "offset": offset}]}

	panel = back_panel(seed)
	along = photographs.panel(root, {name: item["share"] for name, item in panel.items()})
	for name, item in panel.items():
		here = carry((along[name], 0.0))
		out[name] = {"x": round(here[0], 3), "y": round(here[1], 3), "basis": "back panel drawing at the scale of two photographs, projected onto the rear edge of the board", "checks": item["checks"], "sources": [MANUAL, BOARD, *PANEL_PHOTOGRAPHS]}
		reference = {"panel-dome-left": "Light.Flasher4a", "panel-dome-right": "Light.Flasher3a"}.get(name)
		if reference:
			out[name]["rejected_table_object"] = {"object": reference, "offset": round(register.distance(table(reference), here), 4)}
	tested = photographs.measure(root)
	for name in REFLECTORS:
		item = out[name]
		item["checks"].append({"photographs": "two of one Limited Edition", **photographs.spread(tested["reflectors"][name], (item["x"], item["y"]), carry)})
		item["sources"] += REFLECTOR_PHOTOGRAPHS
	for name, item in out.items():
		item["status"] = "observed" if name in OBSERVED else "validated"
	if single_drawing(out, pro.single_drawing(known)["measured_inside_the_controls"]) != sorted(ONE_DRAWING):
		raise ValueError("the parts that rest on one drawing alone differ from the recorded ones")

	# The two housings at the disc's front corners: which of the two lenses is red and which is blue.
	lenses = {}
	for side, (first, second) in {"left": ("wedge-31-1", "wedge-31-2"), "right": ("wedge-32-1", "wedge-32-2")}.items():
		red, blue = (photo(on_photo[f"disc-{side}-{colour}"], carried[first])[0] for colour in ("red", "blue"))
		seen = red[0] - blue[0], red[1] - blue[1]
		drawn = tuple(carried[second][axis] - carried[first][axis] for axis in (0, 1))
		if seen[0] * drawn[0] + seen[1] * drawn[1] <= 0:
			raise ValueError(f"{side} disc housing: the red lens is not the front one")
		lenses[side] = {"red_minus_blue_on_the_photograph": [round(v, 3) for v in seen], "front_minus_rear_on_the_drawing": [round(v, 3) for v in drawn]}
	between = {}
	for ramp, (_, _, switches) in RAMP_TUBES.items():
		tubes = [[tuple(point) for point in line] for line in (seed["ramp_tubes"][ramp]["short_lights"].values(), seed["ramp_tubes"][ramp]["long_light"])]
		for name in switches:
			between[name] = round(_between(tubes, (out[name]["x"], out[name]["y"])), 4)
			if between[name] > limits["check"]:
				raise ValueError(f"{name} does not lie between the tubes of the {ramp} ramp")
	engines = {side: [round(v, 3) for v in photo(on_photo[f"light-engine-{side}"], (9.0, 9.0))[0]] for side in ("left", "right")}
	return {"positions": out, "disc_lenses": lenses, "light_engines": engines, "ramp_switches_off_the_middle_of_the_tubes": between,
		"fits": {"pro board to table": _fit_report(bridge), **{key: _fit_report(fit) for key, (fit, _, _) in pages.items()}, "underside photograph": _fit_report(photo)}}


def _fit_report(fit: Fit) -> dict[str, Any]:
	errors = fit.errors()
	return {"controls": len(errors), "left_out_median": round(errors[len(errors) // 2], 4), "left_out_max": round(errors[-1], 4)}


def configured_root(name: str) -> Path | None:
	return Path(os.environ[name]) if os.environ.get(name) else None


def verify_external(root: Path, configured_root: Callable[[str], Path | None] = configured_root) -> None:
	"""Recompute the digests of the retained pages, photographs and reads that the configured roots hold."""
	import tron_le_photographs as photographs

	photographs.verify_external(root, configured_root)
	seed = read_seed(root)
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		if check_manifest(manuals / RETAINED, GAME) != RETAINED_SHA:
			raise RuntimeError("retained pages and photographs changed")
		for image in (*(page["image"] for page in seed["pages"].values()), seed["photograph"]["image"], seed["back_panel"]["image"]):
			if sha(manuals / image["path"]) != image["sha256"]:
				raise RuntimeError(f"register picture changed: {image['path']}")
	if (tables := configured_root("PINMAME_VPX_SOURCES_ROOT")) is not None and read_tubes(tables / TABLE_EXTRACTION) != seed["ramp_tubes"]:
		raise RuntimeError("the table's ramp lights changed")
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		reads = seed["retained_reads"]
		if check_manifest(review / reads["directory"], GAME) != reads["manifest_sha256"]:
			raise RuntimeError("retained reads changed")

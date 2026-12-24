"""The Avengers Limited Edition (2012) placements, measured on the manual's own drawings and on photographs.

No table of the Limited Edition with its own geometry is known, and the one at hand draws the Pro, so no
table coordinate is used. The frame is the manual's drawing of every hole of the board, squared by the
four corners of the board. The other drawings and the photographs are fitted to it through holes that both
show; each position is measured on one picture and checked on another.
"""
from __future__ import annotations

import hashlib
import math
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from avatar_spatial import UNITS_PER_INCH, similarity, trough_row
from build_external_evidence_manifest import check_manifest
import playfield_register as register
from pinmame_game_defs.jsonio import load_json

REGISTER = Path("tools/seeds/stern/avengers-limited-edition-2012-photo-register.json")
REGISTER_SHA = "0726a5bfd090059bce2c803a01b0b0bf06196f095dc6ffdf15458c3918a6d923"
RETAINED_GAME = "avengers-limited-edition-2012"
MANUAL_PATH = Path("by-machine/stern.avengers-limited-edition.2012/official-stern-avengers-le-manual/Avengers-LE-Manual-compressed.pdf")
MANUAL_SHA = "4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62"
WIDTH, HEIGHT = 952, 2115
BALL_INCH = 1.0625

MANUAL = "manual.avengers-limited-edition"
GALLERY = "photos.avengers-le.pinside-gallery"
FORUM = "photos.avengers-le.pinside-forum"
PAGE_SOURCES = {"flyer": GALLERY, "lit": GALLERY, "middle": FORUM, "close": FORUM}
GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid", "gi": "pinmame.output.gi"}

CABINET_SWITCHES = {-7, -6, -5, -3, -2, -1, 0, 15, 16, 65, 66, 67, 68, 69, 82, 84}
INTERNAL_OUTPUTS = {17: "internal.gi-relay", 23: "internal.bridge-relay", 55: "internal.gi-relay", 58: "internal.gi-relay"}
CABINET_OUTPUTS = {8: "cabinet.shaker", 24: "cabinet.coin-meter"}
CABINET_LAMPS = (55, 56)
CABINET_ROLES = {
	-7: "cabinet.tilt", -6: "cabinet.slam-tilt", -5: "cabinet.ticket-notch", -3: "service.back", -2: "service.down", -1: "service.up", 0: "service.enter",
	15: "cabinet.tournament-start", 16: "cabinet.start", 65: "cabinet.coin.left", 66: "cabinet.coin.middle", 67: "cabinet.coin.right", 68: "cabinet.coin.aux",
	69: "cabinet.coin.fifth", 82: "cabinet.flipper.right-button", 84: "cabinet.flipper.left-button",
}
COLOURS = {"red": 14, "green": 15, "blue": 11}
PANEL_PARTS = 6
# From the left, by the item numbers of the panel's parts list.
PANEL_COLOURS = ("blue", "purple", "green", "red", "clear", "yellow")
# Switches 1 to 4 run from the front of the THOR bank to its rear, 52 to 55 from left to right.
BANKS = {"thor-bank": (4, 3, 2, 1), "hulk-bank": (52, 53, 54, 55)}


def plan() -> dict[tuple[str, int], list[tuple[str, str]]]:
	"""Every placed device: its group and address, and for each placement a suffix and its position name."""
	switches: dict[int, list[str]] = {n: [f"target-{n}"] for n in (1, 2, 3, 4, 7, 13, 14, 34, 35, 36, 52, 53, 54, 55, 63)}
	switches.update({n: [f"lane-{n}"] for n in (10, 11, 12, 24, 25, 28, 29, 33, 47, 58)})
	switches.update({n: [f"trough-{n}"] for n in range(17, 24)})
	switches.update({
		8: ["bridge"], 9: ["bridge"], 26: ["sling-switch-left-rear", "sling-switch-left-front"], 27: ["sling-switch-right-rear", "sling-switch-right-front"],
		30: ["lamp-63"], 31: ["lamp-64"], 32: ["lamp-62"], 41: ["hulk-figure"], 42: ["hulk-figure"], 43: ["ramp-exit-left"], 44: ["spinner"],
		45: ["tesseract-disc"], 46: ["tesseract-disc"], 48: ["ramp-exit-right"], 49: ["lock-49"], 50: ["lock-50"], 51: ["lock-51"], 57: ["hulk-plate"], 62: ["eject-hole"],
		81: ["flipper-shaft-right"], 83: ["flipper-shaft-left"], 86: ["lane-86"],
	})
	coils = {
		1: ["trough-lift"], 2: ["lane-slot-mouth"], 3: ["hulk-figure"], 4: ["hulk-figure"], 5: ["eject-hole"], 6: ["thor-bank"], 7: ["gate-7"], 9: ["lamp-63"], 10: ["lamp-64"], 11: ["lamp-62"],
		12: ["lock-post"], 13: ["sling-arm-left"], 14: ["sling-arm-right"], 15: ["flipper-shaft-left"], 16: ["flipper-shaft-right"], 18: ["red-dome"], 19: ["flasher-19"],
		21: ["spot-right-mouth"], 22: ["bridge"], 25: ["flasher-25"], **{26 + n: [f"panel-dome-{n}"] for n in range(1, PANEL_PARTS + 1)},
		51: ["hulk-bank"], 52: ["diverter-right"], 53: ["diverter-left"], 54: ["hulk-magnet"], 56: ["hulk-figure"], 57: ["gate-57"],
	}
	out: dict[tuple[str, int], list[tuple[str, str]]] = {}
	for group, items in (("switch", switches), ("solenoid", coils)):
		for address, names in items.items():
			out[group, address] = [("" if len(names) == 1 else str(i), name) for i, name in enumerate(names, 1)]
	out["solenoid", 20] = [("left-emitter", "sling-dome-left"), ("right-emitter", "sling-dome-right")]
	for n in range(1, 81):
		if n in range(45, 48):
			out["lamp", n] = [("", f"lock-lamp-{48 - n}")]
		elif n in range(57, 62):
			out["lamp", n] = [("", "tesseract-disc")]
		elif n not in (13, 69, 70, 71, 79, *CABINET_LAMPS):
			out["lamp", n] = [("", f"lamp-{n}")]
	out["gi", 0] = [(f"{colour}-{n}", f"gi-{colour}-{n}") for colour, count in COLOURS.items() for n in range(1, count + 1)] + [(f"back-panel-{n}", f"panel-led-{n}") for n in range(1, PANEL_PARTS + 1)] + [(f"bottom-arch-{side}", f"arch-window-{side}") for side in ("left", "right")]
	return out


# Shown by a drawing or a photograph, but by no second picture that agrees on the part or on its place.
ANCHORS = {
	"ramp-exit-left": ("top-view", "ramp-exit-left"), "diverter-right": ("top-view", "diverter-right"), "diverter-left": ("top-view", "diverter-left"), "gate-57": ("top-view", "gate-57"),
	"lock-post": ("bottom-view", "down-post"), "spot-right-mouth": ("top-view", "spot-right-mouth"),
	"lock-lamp-1": ("middle", "lock-lamp-1"), "lock-lamp-2": ("middle", "lock-lamp-2"), "lock-lamp-3": ("middle", "lock-lamp-3"),
	"sling-dome-left": ("top-view", "sling-dome-left"), "sling-dome-right": ("top-view", "sling-dome-right"), "red-dome": ("top-view", "red-dome"),
	"arch-window-left": ("flyer", "arch-window-left"), "arch-window-right": ("flyer", "arch-window-right"),
}
HULK_ROTATION = "Hulk's two end-of-turn optos sit on the wheel below the figure; the placement is the opening he stands in, not the two beams."
DISC_OPTOS = "The two optos read the wheel below the disc; the placement is the disc's centre, not the two beams."
BRIDGE_ENDS = "The two end switches are inside the bridge's assembly; the placement is the assembly's opening in the board, not the contact."
DISC_LAMPS = "Five LEDs stand in a ring below the turning disc. No source says which address drives which of them, so all five carry the centre of the disc."
# A fitted device that no source ties to one place. It gets no placement.
UNPLACED = {("solenoid", 26): "The lamp has no placement. The coil map prints its circle at the left front of the Tesseract, half on the disc, where the plan of the holes and the bottom view have no opening for a flash lamp. Three lamps are possible: one of the two reflectors beside the left pop bumper, the red dome on the left upper ramp, or a socket at the opening that no drawing labels."}
# Devices whose placement stays observed, with the reason that goes into the device's note.
OBSERVED = {
	("switch", 8): BRIDGE_ENDS, ("switch", 9): BRIDGE_ENDS, ("switch", 41): HULK_ROTATION, ("switch", 42): HULK_ROTATION, ("switch", 45): DISC_OPTOS, ("switch", 46): DISC_OPTOS,
	("switch", 43): "The sensor is an opto pair on the left upper ramp; the placement is the end of the ramp on the factory's top view, not the beam.",
	("switch", 48): "The placement is the point between the two posts of the plastic over the opto pair on the factory's top view of the right upper ramp, not the beam.",
	("solenoid", 12): "The placement is the slot in the board beside the lock on the factory's bottom view. The drawing does not name the part that reaches through it.",
	("solenoid", 18): "The placement is the point of the board below the red dome on the left upper ramp, the only flash lamp at the left side. The coil chart gives this output a #89 bulb and output 26 a #906, while the dome's parts list names a #906.",
	("solenoid", 20): "The two blue domes stand on the plastics of the slingshots. The placements are the points of the board below them on the factory's top view. The photograph from above shows both domes about half an inch further out.",
	("solenoid", 21): "Two lamps in reflectors stand on turning brackets beside the left pop bumper, where the coil map prints this output. The placement is the mouth of the right one on the factory's top view, the nearer to the label. The coil chart lists one bulb and no source says which of the two it is.",
	("solenoid", 52): "The placement is the coil's bracket on the factory's top view of the right upper ramp.", ("solenoid", 53): "The placement is the coil's bracket on the factory's top view of the left upper ramp.",
	("solenoid", 57): "The placement is the gate's bracket on the factory's top view.",
	**{("lamp", n): "The lamp stands in a row on the plastic over the lock. The placement is where a photograph from above shows it against the board, not the point below the lamp." for n in (45, 46, 47)},
	**{("lamp", n): DISC_LAMPS for n in range(57, 62)},
}
PROJECTED = {
	("switch", 26): "The two leaf switches stand behind the slingshot's rubber; each has its own placement.", ("switch", 27): "The two leaf switches stand behind the slingshot's rubber; each has its own placement.",
	("switch", 81): "Placed at the flipper's shaft, whose crank opens the contact below the board.", ("switch", 83): "Placed at the flipper's shaft, whose crank opens the contact below the board.",
	("switch", 86): "Placed at the middle of the slot at the front end of the shooter lane.",
	("solenoid", 1): "Placed at the ball it lifts at the exit end of the trough; the coil stands below it.", ("solenoid", 2): "Placed at the front end of the shooter lane, where the plunger meets the ball; the coil is in front of that point.",
	("solenoid", 3): "Placed at the opening Hulk stands in; the coil turns him from below.", ("solenoid", 4): "Placed at the opening Hulk stands in; the coil turns him from below.", ("solenoid", 56): "Placed at the opening Hulk stands in; the coil stands upright in the figure above it.",
	("solenoid", 6): "Placed at the middle of the bank's opening; one coil resets all four targets from below.", ("solenoid", 51): "Placed at the middle of the bank's opening; one coil resets all four targets from below.",
	("solenoid", 13): "Placed at the opening its arm comes through.", ("solenoid", 14): "Placed at the opening its arm comes through.",
	("solenoid", 15): "Placed at the flipper's shaft.", ("solenoid", 16): "Placed at the flipper's shaft.",
	("solenoid", 22): "Placed at the bridge's opening in the board; the motor hangs beside it below the board, near (0.753, 0.129).",
	**{("solenoid", 26 + n): f"The dome is {PANEL_COLOURS[n - 1]}. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it." for n in range(1, PANEL_PARTS + 1)},
	("gi", 0): "Forty LEDs stand below lettered holes of the board: 14 red, 15 green and 11 blue, switched by the three relays on outputs 58, 55 and 17. The six LEDs of the back panel are on the upright panel at the rear edge; their placements are the points of the edge below them. The two placements of the bottom arch are where a photograph from above shows its lit windows against the board; they stay observed.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if not (root / REGISTER).is_file() or sha(root / REGISTER) != REGISTER_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {REGISTER}")
	return framed(load_json(root / REGISTER))


def framed(seed: dict[str, Any]) -> dict[str, Any]:
	"""The seed with its plan page squared: the four corners of the board become the corners of the picture."""
	page = seed["pages"]["plan"]
	fit = register.homography([(tuple(pixel), corner) for pixel, corner in zip(page["corners"], ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)))])
	reads = {name: {"pixel": [value * size for value, size in zip(register.project(fit, tuple(pixel)), (WIDTH, HEIGHT))]} for name, pixel in page["reads"].items()}
	pages = {key: {**item, "reads": {name: {"pixel": pixel} for name, pixel in item["reads"].items()}} for key, item in seed["pages"].items()}
	pages["plan"] = {**page, "frame": "table", "image": {**page["image"], "width": WIDTH, "height": HEIGHT}, "reads": reads}
	return {**seed, "pages": pages}


def _project(seed: dict[str, Any], page: str, pixel: list[float]) -> register.Point:
	return register.project(register.homography(register._pairs(seed, page, {})), tuple(pixel))


def _read(seed: dict[str, Any], page: str, name: str) -> register.Point:
	if seed["pages"][page].get("frame"):
		return register._on_scan(seed["pages"][page], name)
	return _project(seed, page, seed["pages"][page]["reads"][name]["pixel"])


def board_edges(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Where each drawing's own edges of the board fall, two points on each: they must lie on the edges of the plan."""
	out = {}
	for page, sides in seed["board_edges"].items():
		points, offsets = [], []
		for side, pixels in sides.items():
			axis, line = {"left": (0, 0.0), "right": (0, 1.0), "rear": (1, 0.0), "front": (1, 1.0)}[side]
			for pixel in pixels:
				points.append(_project(seed, page, pixel))
				offsets.append(abs(points[-1][axis] - line))
		if max(offsets) > seed["drawing_limit"]:
			raise ValueError(f"an edge of the board on {page} lies {max(offsets):.4f} from the plan's")
		out[page] = {"points": points, "largest_offset": round(max(offsets), 4)}
	return out


def bank(seed: dict[str, Any], name: str, addresses: tuple[int, ...]) -> dict[str, dict[str, Any]]:
	"""The four targets of a drop bank, evenly spaced along its opening, whose two ends two drawings give."""
	ends = [_read(seed, "plan", f"{name}-{end}") for end in ("first", "last")]
	apart = max(register.distance(point, _read(seed, "lamp-map", f"{name}-{end}")) for point, end in zip(ends, ("first", "last")))
	if apart > seed["drawing_limit"]:
		raise ValueError(f"the opening of {name} lies {apart:.4f} away on the lamp map")
	out = {}
	for i, n in enumerate(addresses):
		x, y = (ends[0][axis] + (2 * i + 1) / 8 * (ends[1][axis] - ends[0][axis]) for axis in (0, 1))
		if name == "thor-bank":
			page, part, offset = "bottom-view", "the target's mechanism, along the bank", abs(y - _read(seed, "bottom-view", f"thor-body-{n}")[1])
		else:
			page, part, offset = "close", "the letter on the target's face", register.distance((x, y), _read(seed, "close", f"letter-{n}"))
		if offset > (seed["drawing_limit"] if page == "bottom-view" else seed["limit"]):
			raise ValueError(f"target {n} lies {offset:.4f} from {part}")
		out[f"target-{n}"] = {"x": round(x, 3), "y": round(y, 3), "basis": "its quarter of the bank's opening on the plan of the holes", "pages": ["plan", "lamp-map", page],
			"checks": [{"page": "lamp-map", "part": "the ends of the opening", "offset": round(apart, 4)}, {"page": page, "part": part, "offset": round(offset, 4)}]}
	return out


def trough(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The trough's seven sensing points and the lift's axis, from its side view laid along the trough's opening.

	The page draws the four-ball trough: micro switches 19 to 21 are fitted, and the holes for 17 and 18 are
	there at the same spacing. The two opto boards take the same three screws, which lay one on the other.
	"""
	data = seed["trough"]
	reads, other = data["reads"], data["same_drawing"]
	pixels = reads["ball-right"][0] - reads["ball-left"][0]
	pitch = (reads["sw21"][0] - reads["sw19"][0]) / 2
	holes = {name: sum(point[0] for point in reads[f"holes-{name}"]) / 2 for name in ("first", "17", "18")}
	if any(abs(b - a - pitch) > 0.05 * pixels for a, b in ((holes["first"], holes["17"]), (holes["17"], holes["18"]), (reads["sw19"][0], reads["sw20"][0]))):
		raise ValueError("the trough's holes and switches are not evenly spaced")
	names = {"sw18": "sw19", "sw19": "sw20", "sw20": "sw21", "light-21": "light-22", "light-22": "light-23"}
	row, axis = trough_row({**reads, **{old: reads[new] for old, new in names.items()}}, pixels)
	along = {17: reads["sw19"][0] - 2 * pitch, 18: reads["sw19"][0] - pitch, **{n + 1: point[0] for n, point in row.items()}}
	if any(not 0.8 <= (along[n + 1] - along[n]) / pixels <= 1.1 for n in range(17, 21)) or not 1.0 <= (along[22] - along[21]) / pixels <= 1.5 or not 0 < along[23] - along[22] < 0.5 * pixels or abs(along[22] - axis) > 0.15 * pixels:
		raise ValueError("the trough's switches are out of order")
	move, _ = similarity([(tuple(other[name]), tuple(reads[name])) for name in other])
	second = max(register.distance(move(tuple(other[name])), tuple(reads[name])) for name in other) / pixels
	if second > 0.1:
		raise ValueError("the trough's side view differs from the same drawing in the other manual")
	corner = {name: _read(seed, "plan", f"trough-{name}") for name in ("rear-left", "rear-right", "front-left", "front-right")}
	left, right = (tuple((corner[f"rear-{side}"][i] + corner[f"front-{side}"][i]) / 2 for i in (0, 1)) for side in ("left", "right"))
	x0, x1 = reads["plate-left"][0], reads["plate-right"][0]
	ball = pixels / (x1 - x0) * math.hypot((right[0] - left[0]) * WIDTH, (right[1] - left[1]) * HEIGHT) / UNITS_PER_INCH
	if abs(ball / BALL_INCH - 1) > 0.05:
		raise ValueError(f"the side view's ball measures {ball:.2f} in on the trough's opening")
	out = {}
	for name, pixel in {**{f"trough-{n}": x for n, x in along.items()}, "trough-lift": axis}.items():
		share = (pixel - x0) / (x1 - x0)
		what = "the axis of the lift's coil" if name == "trough-lift" else "the place of the micro switch's actuator" if name <= "trough-21" else "the beam's light source, carried to the receiver board by their common screws,"
		out[name] = {"x": round(left[0] + share * (right[0] - left[0]), 3), "y": round(left[1] + share * (right[1] - left[1]), 3), "basis": f"{what} on the trough's side view, laid along the trough's opening on the plan of the holes", "pages": ["trough-drawing", "plan"],
			"checks": [{"part": "the drawing's ball against a pinball, in inches", "offset_inch": round(abs(ball - BALL_INCH), 3)}, {"part": "the same drawing in the Avatar manual, in balls", "largest_offset": round(second, 3)}]}
	for name, against in (("trough-22", axis), ("trough-lift", along[22])):
		out[name]["checks"].append({"part": "beam of switch 22 and axis of the lift's coil, in balls", "offset": round(abs(along[22] - against if name == "trough-22" else axis - against) / pixels, 3)})
	return out


def back_panel(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The domes and LEDs of the upright panel at the rear edge: across from the top view, checked against the panel's own drawing."""
	panel, out = seed["back_panel"], {}
	for kind in ("domes", "leds"):
		across, shares = [_project(seed, panel["page"], pixel)[0] for pixel in panel[kind]["top-view"]], panel[kind]["share"]
		mean_x, mean_s = sum(across) / len(across), sum(shares) / len(shares)
		slope = sum((x - mean_x) * (s - mean_s) for x, s in zip(across, shares, strict=True)) / sum((s - mean_s) ** 2 for s in shares)
		for n, (x, share) in enumerate(zip(across, shares), 1):
			offset = abs(mean_x + slope * (share - mean_s) - x)
			if len(across) != PANEL_PARTS or offset > seed["drawing_limit"]:
				raise ValueError(f"{kind} {n} of the back panel lies {offset:.4f} from its place in the panel's drawing")
			out[f"panel-{kind[:-1]}-{n}"] = {"x": round(x, 3), "y": 0.0, "basis": "across: the part on the factory's top view; the panel stands at the rear edge", "pages": [panel["page"], "panel-drawing"], "checks": [{"page": "panel-drawing", "part": "its place in the row of six", "offset": round(offset, 4)}]}
	return out


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and pages."""
	return located(read_seed(root))


def confirmed(seed: dict[str, Any], measured: dict[str, Any], edges: dict[str, dict[str, Any]], repeats: Callable[[str, str, str], bool]) -> dict[str, dict[str, Any]]:
	"""The registered positions, each inside the controls and edges of a picture that confirms it.

	``repeats`` tells whether the read ``read`` on ``page`` is the outline of position ``name`` itself. Such a
	drawing must agree within the closer limit; a label, a mechanism or a photograph only shows the part near it.
	"""
	def reaches(page: str, point: register.Point) -> bool:
		"""Whether the controls away from ``point`` and the edges of the board that agree with the plan enclose it on ``page``."""
		if seed["pages"][page].get("frame"):
			return True
		corners = [target for _, target in register._pairs(seed, page, {}) if register.distance(target, point) >= register.HOLD_OUT]
		return register.inside(point, register.hull(corners + edges.get(page, {}).get("points", [])))

	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		for check, asked in zip(item["checks"], seed["positions"][name]["checks"]):
			if repeats(name, check["page"], asked["read"]) and check["offset"] > seed["drawing_limit"]:
				raise ValueError(f"{name}: {check['page']} draws it {check['offset']} away")
		here = (item["x"], item["y"])
		if not item["enclosed"] and not (reaches(item["page"], here) and any(reaches(check["page"], here) for check in item["checks"])):
			raise ValueError(f"{name}: no picture that confirms it encloses it")
		out[name] = {"x": item["x"], "y": item["y"], "basis": "measured in the register", "checks": item["checks"], "pages": [item["page"], *(check["page"] for check in item["checks"])]}
	return out


def located(seed: dict[str, Any]) -> dict[str, Any]:
	measured, edges = register.evaluate(seed, {}), board_edges(seed)
	out = confirmed(seed, measured, edges, lambda name, page, read: page not in PAGE_SOURCES and read == seed["positions"][name]["read"])
	for name, addresses in BANKS.items():
		out.update(bank(seed, name, addresses))
	out.update(trough(seed))
	out.update(back_panel(seed))
	ends = [out[f"lane-slot-{end}"] for end in ("end", "mouth")]
	out["lane-86"] = {"x": round((ends[0]["x"] + ends[1]["x"]) / 2, 3), "y": round((ends[0]["y"] + ends[1]["y"]) / 2, 3), "basis": "middle of the slot between its two ends", "checks": [check for end in ends for check in end["checks"]], "pages": list(dict.fromkeys(page for end in ends for page in end["pages"]))}
	posts = [_read(seed, "top-view", f"ramp-post-right-{n}") for n in (1, 2)]
	out["ramp-exit-right"] = {"x": round((posts[0][0] + posts[1][0]) / 2, 3), "y": round((posts[0][1] + posts[1][1]) / 2, 3), "basis": "between the two posts of the plastic over the opto pair", "checks": [], "pages": ["top-view"], "settled": False}
	for name, (page, read) in ANCHORS.items():
		x, y = _read(seed, page, read)
		out[name] = {"x": round(x, 3), "y": round(y, 3), "basis": "drawn there" if page not in PAGE_SOURCES else "seen there against the board", "checks": [], "pages": [page], "settled": False}
	return {"register": measured, "board_edges": {page: item["largest_offset"] for page, item in edges.items()}, "positions": {name: {**item, "pages": list(dict.fromkeys(item["pages"]))} for name, item in out.items()}}


def devices_by_key(definition: dict[str, Any]) -> dict[tuple[str, int], dict[str, Any]]:
	inverse = {v: k for k, v in GROUPS.items()}
	return {(inverse[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in inverse}


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	known, devices, out = positions(root)["positions"], devices_by_key(definition), []
	for (group, address), items in sorted(plan().items()):
		device = devices[group, address]
		role = "sensor" if group == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for suffix, name in items:
			position = known[name]
			settled = position.get("settled", True) and (group, address) not in OBSERVED
			# The single placements and the slingshot domes keep the names they were published under.
			placement = f"{device['id']}.placement" if not suffix else f"device.slingshot-flasher.{suffix}" if (group, address) == ("solenoid", 20) else f"{device['id']}.{role}.{suffix}"
			out.append({"group": group, "address": address, "device_id": device["id"], "placement_id": placement, "position": name, "role": role, "x": position["x"], "y": position["y"], "basis": position["basis"],
				"status": "validated" if settled else "observed", "source_refs": list(dict.fromkeys(PAGE_SOURCES.get(page, MANUAL) for page in position["pages"]))})
	return out


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


def _not_applicable(device: dict[str, Any], reason: str, role: str) -> None:
	device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": {"status": "validated", "source_refs": [MANUAL]}}
	roles = device.setdefault("roles", [])
	if role not in roles:
		roles.append(role)


def apply_spatial(definition: dict[str, Any], root: Path) -> None:
	"""Give every device its placements or the reason it has none."""
	devices = devices_by_key(definition)
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition, root):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for key, items in placed.items():
		device = devices[key]
		if device["availability"] == "unused":
			raise RuntimeError(f"{device['id']} is not fitted")
		device["spatial"] = {"status": "observed" if any(r["status"] == "observed" for r in items) else "validated", "placements": [
			{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in items]}
		if key[0] != "switch" or len(items) > 1:
			device.setdefault("physical", {})["quantity"] = len(items)
		for text in (PROJECTED.get(key), OBSERVED.get(key)):
			if text:
				_note(device, text)
	for kind in ("inputs", "outputs"):
		for device in definition[kind]:
			address = device["binding"]["device"]
			if "spatial" in device:
				continue
			if key := next((key for key, item in devices.items() if item is device and key in UNPLACED), None):
				_note(device, UNPLACED[key])
				continue
			if device["kind"] == "dip_switch":
				_not_applicable(device, "dip_switch", "cabinet.dip-switch")
			elif device["availability"] == "unused":
				_not_applicable(device, "unused", "unused")
			elif device["kind"] == "virtual":
				_not_applicable(device, "virtual", "virtual")
			elif kind == "inputs" and address in CABINET_SWITCHES:
				_not_applicable(device, "cabinet_or_service", CABINET_ROLES[address])
			elif device["kind"] == "lamp" and address in CABINET_LAMPS:
				_not_applicable(device, "cabinet_or_service", "cabinet.start-or-tournament")
			elif kind == "outputs" and device["kind"] != "lamp" and address in INTERNAL_OUTPUTS:
				_not_applicable(device, "internal_nonvisual", INTERNAL_OUTPUTS[address])
			elif kind == "outputs" and device["kind"] != "lamp" and address in CABINET_OUTPUTS:
				_not_applicable(device, "cabinet_or_service", CABINET_OUTPUTS[address])
			else:
				raise RuntimeError(f"{device['id']} has no placement and no reason to have none")


OPEN_POINTS = [
	"The flash lamps of outputs 18, 21 and 26. Output 26, the Tesseract flasher, has no placement: the coil map's circle for it lies where the board has no opening. The lamps left for the three outputs are the red dome on the left upper ramp and the two reflectors beside the left pop bumper, at (0.715, 0.245) and (0.648, 0.236); the round opening at (0.796, 0.336) that no drawing labels may hold a fourth. The coil chart gives output 18 a #89 bulb and outputs 21 and 26 a #906 each, and the parts list of the red dome names a #906. Resolution path: the single coil test of a Limited Edition at outputs 18, 21 and 26, noting which lamp lights, or the wires at the sockets (violet-red is output 18, violet-green 21, black-red 26).",
	"The two domes of output 20 over the slingshots. The factory's top view and the photograph from above disagree by about half an inch, outward on both sides. Resolution path: a photograph from straight above that shows both domes with the outlane and return-lane slots, or the two plastics measured on their posts.",
	"The lock's three lamps, 45 to 47, stand on a plastic above the right ramp. One photograph shows them against the board, another from the front does not meet it. Resolution path: a second photograph from above, taken from another side, that shows the three lamps, or the plastic measured on its own.",
	"The Tesseract's five LEDs, lamps 57 to 61, and its two optos, switches 45 and 46. The LEDs stand in a ring below the disc, and neither the lamp map nor the matrix says which address is which. Resolution path: the single lamp test of a Limited Edition at lamps 57 to 61 with the disc off, noting each LED's place, and a picture of the disc's opto board from below.",
	"The two optos of Hulk's wheel, switches 41 and 42, and the two end switches of the bridge, 8 and 9. The manual draws the assemblies without naming the sensors' places. Resolution path: photographs of the two assemblies below the board, or the switch test while each sensor is covered by hand.",
	"The sensors at the ends of the two upper ramps, switches 43 and 48, and the two ramp gates, outputs 52 and 53. The ramps' assembly drawings show the parts without dimensions, and no photograph shows them inside its controls. Resolution path: a photograph from above of the two upper ramps' rear ends with the plastics off.",
	"The right orbit gate, output 57, and the lock's post, output 12. One drawing shows each, and nothing else confirms which part it is. Resolution path: a photograph of the rear right corner from above for the gate, and one of the board's underside at the lock for the post.",
	"The two bulbs of the bottom arch, in the general illumination. A photograph from above shows their windows beyond its controls and above the board. Resolution path: a photograph of the arch taken off, or of the board's front end with the corners of the board in view.",
]
NOTES = [
	"The only table at hand that calls itself this game, `Avengers (Stern 2012)-WIP HD neo Hulk rascalV2.vpx`, runs `avs_170` and draws the Pro. No coordinate comes from it.",
	"The switch map gives the right orbit switch the Pro's number, 61. It draws it at the right orbit, where the plan of the holes has the slot measured here for switch 58.",
	"The letters on the HULK targets' faces lie beyond the controls of the photograph that shows them. They check the order and the spacing of the four targets; the lamp map, which draws the same opening inside its controls, checks the place.",
	"The switch map and the coil map carry an older layout than the plan of the holes at the two drop banks. Neither is used for the targets.",
	"The coloured LEDs are numbered here from the rear to the front within each colour. The manual numbers none of them.",
	"The trough's side view draws the four-ball trough with its own switch numbers. The Limited Edition fits two more micro switches in the holes the drawing shows empty, and its matrix numbers the row 17 to 22 and the jam beam 23.",
]
REJECTED = [{"path": "stern/avengers-limited-edition-2012/Avengers (Stern 2012)-WIP HD neo Hulk rascalV2.vpx", "sha256": "1972c6bc5c032f8a2eeac30cb89c88479bc38d9f77e33bbc0893ae48795018a6", "rom": "avs_170", "disposition": "rejected_edition_mismatch", "reason": "The table draws the Pro; it cannot supply coordinates of the Limited Edition."}]


def spatial_audit(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	known, placed = positions(root), rows(definition, root)
	used = {r["position"] for r in placed}
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": definition["machine"]["id"], "decision": "partial", "unresolved": OPEN_POINTS,
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the board's own outline on the manual's plan of the holes; three decimals",
		"seeds": {REGISTER.as_posix(): REGISTER_SHA}, "manual_sha256": MANUAL_SHA, "read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
		"register": {"limit": seed["limit"], "drawing_limit": seed["drawing_limit"], "board_edges": known["board_edges"], "pages": {key: {"image": page["image"]["path"], "sha256": page["image"]["sha256"], "shows": page["locator"], **known["register"]["pages"][key]} for key, page in seed["pages"].items()}},
		"positions": {name: item for name, item in sorted(known["positions"].items()) if name in used},
		"counts": {"devices": dict(sorted(Counter(group for group, _ in plan()).items())), "placements": len(placed), "observed": sum(r["status"] == "observed" for r in placed)},
		"placements": placed, "unplaced": {f"{group} {address}": text for (group, address), text in UNPLACED.items()}, "projections": {f"{group} {address}": text for (group, address), text in PROJECTED.items()}, "notes": NOTES, "rejected_candidates": REJECTED,
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs") for d in definition[kind] if d.get("spatial", {}).get("status") == "not_applicable"},
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts, reg = data["counts"], data["register"]
	lines = ["# The Avengers Limited Edition (Stern 2012) spatial audit", "", f"Every device fitted on the playfield has a position except the Tesseract flasher, output 26. {counts['observed']} of the {counts['placements']} placements are only observed.", "", "## Unresolved placements", "", *(f"- {text}" for text in data["unresolved"]), "", "## Counts", "",
		f"{counts['devices']['switch']} switches, {counts['devices']['lamp']} lamps, {counts['devices']['solenoid']} solenoid outputs and the general illumination have {counts['placements']} placements.", "", "## Method", "",
		"The frame is the manual's drawing of every hole of the board (PDF page 117), squared by the four corners of the board. The other drawings and the photographs are fitted to it through holes that both show. "
		f"A position is measured on one picture and checked on another. Generation fails when another drawing of the same outline lies more than {reg['drawing_limit']} away, or a label, a mechanism or a photograph more than {reg['limit']}. A hole that helps to fit a picture takes no part in the fit that checks it.", "",
		data["read_by"]["method"], "", data["read_by"]["verification"], "",
		"| Picture | Shows | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	for key, page in reg["pages"].items():
		lines.append(f"| `{key}` | {page['shows']} | {page.get('controls') or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	edges = ", ".join(f"`{page}` {offset}" for page, offset in reg["board_edges"].items())
	lines += ["", f"No validated position is extrapolated: each lies inside the controls and the edges of the board on the picture that confirms it. Largest distance of a drawing's edge of the board from the plan's: {edges}.", "", "## Placements", "", "| Device | x | y | Status | Position | Basis |", "| --- | ---: | ---: | --- | --- | --- |"]
	for row in data["placements"]:
		lines.append(f"| `{row['device_id']}` | {row['x']} | {row['y']} | {row['status']} | `{row['position']}` | {row['basis']} |")
	lines += ["", "## Projections", "", *(f"- {key}: {text}" for key, text in data["projections"].items()), "", "## Notes", "", *(f"- {note}" for note in data["notes"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	raw = load_json(root / REGISTER)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for image in [*(page["image"] for page in raw["pages"].values()), raw["trough"]["image"], raw["back_panel"]["image"]]:
			if sha(review / image["path"]) != image["sha256"]:
				raise RuntimeError(f"register picture changed: {image['path']}")
		if check_manifest(review / raw["retained_artifacts"]["directory"], RETAINED_GAME) != raw["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError("retained photo reads changed")
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None and sha(manuals / MANUAL_PATH) != MANUAL_SHA:
		raise RuntimeError("retained manual changed")

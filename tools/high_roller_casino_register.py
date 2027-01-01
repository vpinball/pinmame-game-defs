"""Placements of Stern High Roller Casino (2001) measured on a board scan, on the manual's drawings and on photographs.

``high-roller-casino-2001-register.json`` holds the pages of a playfield register (``playfield_register.py``): a scan of a bare
production board, a photograph of a second, stripped board, the undersides of two machines, and the manual's drawings of the
underside, the bare board and the parts above it. The ``-spatial.json`` seed beside it holds the objects of the retained table they are
compared with. ``-cameras.json`` holds the photographs that show the switches on the ramps from several sides (``photo_cameras.py``).
``-aimed-lamps.json`` holds those of the lamps above the playfield (``aimed_lamps.py``).

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on one page and finds it on another.
``confirmed`` keeps the coordinate of a table object that a drawing puts at the same place. ``along`` places the parts of a side view
between two points that the whole playfield shows too, and ``insets`` carries a part from an assembly's own view to a drawing of the
whole playfield. ``drawn`` are the posts that one drawing alone shows. ``raised`` and the rest of the cameras' parts stand on the ramps.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
import os
from pathlib import Path
from typing import Any

import aimed_lamps
import photo_camera_stability
import photo_cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/high-roller-casino-2001-spatial.json"
REGISTER_SEED = "tools/seeds/stern/high-roller-casino-2001-register.json"
CAMERA_SEED = "tools/seeds/stern/high-roller-casino-2001-cameras.json"
AIMED_SEED = "tools/seeds/stern/high-roller-casino-2001-aimed-lamps.json"
DRIVER = "hirolcas"

MANUAL_SOURCE = "manual.stern.high-roller-casino.2001"
TABLE_SOURCE = "vpx-table.high-roller-casino-1-1"
BOARD_SOURCE = "photos.high-roller-casino.boards"
CAMERA_SOURCE = "photos.high-roller-casino.ramps"
REGISTER_SOURCE = "register.high-roller-casino.2027-01-01"

PAGES = {
	"board": "the scan of the bare board", "second": "the photograph of a second, stripped board", "under": "the drawing of the underside (PDF 109)",
	"bare": "the drawing of the bare board (PDF 70)", "map": "the location map (PDF 69)", "coils": "the coil map (PDF 33)",
	"rear": "a photograph of the underside (ad 151370)", "front": "a photograph of the underside of another machine (ad 211242)",
}
PAGE_SOURCES = {"board": TABLE_SOURCE, "second": BOARD_SOURCE, "rear": BOARD_SOURCE, "front": BOARD_SOURCE}
ONE_DRAWING = wiring.ONE_DRAWING
# An assembly's view has to fit the drawing of the whole playfield this closely, in parts of the playfield.
INSET_FIT = 0.005
# A back-panel part's place along the panel has to agree with its second source this closely (docs/SPATIAL.md, "Back-panel parts").
ALONG_PANEL = 0.02

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
KICKER = "The place is the rear end of the trough, where the up-kicker stands under the ball."
CONTACTS = "The two contacts are the holes behind the slingshot's rubber, the rear one first."
SLING = "The place is the slot of the kicker arm."
INSERT = "The place is the middle of its insert."
SLOT = "The place is the slot of the switch's wire in the lane."
TARGET_SLOT = "The place is the target's cut-out in the board."
EOS = "The place is the contact pair on the flipper assembly below the board."
SHOOTER = "The place is the slot of the switch's arm at the ball's rest in the shooter lane."
WHEEL = "The place is the wheel's shaft. The four optos stand around the coupling on that shaft, below the board."
HOUSING = "The opto sits in the housing of the slot machine, on the middle line of the ball's way."
POST = "The place is the hole of the post."
UK_POST = "The place is the opening for the post in the assembly below the board. The board of a machine for the USA has no hole there."
STEPPER = "The place is the shaft of the motor, which hangs below the board. The four outputs drive the windings of this one motor."
DOME = "The place is the middle of the dome, above the playfield."

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	**{("switch", address): ("sensor", [("", f"slot-{address}")], TARGET_SLOT) for address in (9, 10, 28, 29, 30, 31)},
	**{("switch", address): ("sensor", [("", f"trough-{address}")], TROUGH) for address in (11, 12, 13)},
	**{("switch", address): ("sensor", [("", "trough-up-kicker")], KICKER) for address in (14, 15)},
	("switch", 16): ("sensor", [("", "shooter-lane")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"drop-{address}")], "The place is the target's face in the bank.") for address in range(17, 21)},
	**{("switch", address): ("sensor", [("", f"target-{address}")], "The place is the target.") for address in (21, 22, 23)},
	("switch", 24): ("sensor", [("", "spinner")], "The place is the middle of the spinner's plate."),
	**{("switch", address): ("sensor", [("", f"lock-{address}")], "The place is the ball that rests on this switch of the wire ramp.") for address in (25, 26, 27)},
	("switch", 32): ("sensor", [("", "opto-32")], "The place is halfway between the openings of the transmitter and the receiver."),
	("switch", 33): ("sensor", [("", "slot-opto-rear")], f"{HOUSING} It stands above opto 34."),
	("switch", 34): ("sensor", [("", "slot-opto-rear")], f"{HOUSING} It stands behind the bash plate, below opto 33."),
	("switch", 35): ("sensor", [("", "slot-opto-front")], HOUSING),
	("switch", 36): ("sensor", [("", "gate-36")], "The place is the middle of the gate's bar across the left branch of the middle ramp."),
	("switch", 37): ("sensor", [("", "switch-37")], "The place is the tip of the switch's lever, at the rear edge. The table's trigger stands 0.1 to the left of it, farther down the ramp."),
	("switch", 38): ("sensor", [("", "home-right")], "The place is the switch on the right wall of the motor's bracket."),
	("switch", 39): ("sensor", [("", "gate-39")], "The place is the middle of the gate's bar. The table's trigger stands 0.13 farther along the same lane."),
	("switch", 40): ("sensor", [("", "gate-40")], "The place is the outer end of the gate's bar, where the switch sits. The table's trigger stands 0.1 farther down the ramp."),
	**{("switch", address): ("sensor", [("", "wheel")], WHEEL) for address in range(41, 45)},
	**{("switch", address): ("sensor", [("", f"slot-{address}")], SLOT) for address in (45, 46, 57, 58, 60, 61)},
	("switch", 47): ("sensor", [(".1", "tl-upper"), (".2", "tl-lower")], CONTACTS),
	("switch", 48): ("sensor", [(".1", "tr-upper"), (".2", "tr-lower")], CONTACTS),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 52): ("sensor", [("", "home-left")], "The place is the switch on the left wall of the motor's bracket."),
	("switch", 53): ("sensor", [("", "switch-53")], "The place is the tip of the switch's lever, under the rim of the wheel."),
	("switch", 59): ("sensor", [(".1", "bl-upper"), (".2", "bl-lower")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "br-upper"), (".2", "br-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], KICKER),
	("solenoid", 2): ("effect", [("", "shooter-lane")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "coil-3")], "The place is the coil in front of the bank, below the board."),
	("solenoid", 5): ("effect", [("", "coil-5")], "The place is the coil at the rear right corner of the slot machine, which pulls the handle."),
	("solenoid", 7): ("effect", [("", "wheel")], "The motor turns the wheel directly, so the place is the wheel's shaft."),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 13): ("effect", [("", "magnet")], "The place is the magnet's core in the board."),
	("solenoid", 14): ("effect", [("", "centre-diverter")], "The place is the hole of the diverter's shaft."),
	("solenoid", 17): ("effect", [("", "bl-kicker")], SLING),
	("solenoid", 18): ("effect", [("", "br-kicker")], SLING),
	("solenoid", 19): ("effect", [("", "tl-kicker")], SLING),
	("solenoid", 20): ("effect", [("", "tr-kicker")], SLING),
	("solenoid", 22): ("effect", [("", "pops-post")], POST),
	("solenoid", 23): ("effect", [("", "lock-post")], POST),
	("solenoid", 25): ("effect", [("", "coil-25")], "The place is the coil on the left ramp, under the diverter's cover."),
	**{("solenoid", address): ("effect", [("", "stepper")], STEPPER) for address in range(26, 30)},
	("solenoid", 31): ("emitter", [(".1", "pops-right"), (".2", "pops-left")], "The places are the middles of the two windows in the board above the bulbs, the rear one first."),
	("solenoid", 33): ("effect", [("", "post-left")], UK_POST),
	("solenoid", 34): ("effect", [("", "post-centre")], UK_POST),
	("solenoid", 35): ("effect", [("", "post-right")], UK_POST),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(1, 13), *range(16, 47), *range(49, 55), 57, 58)},
	("lamp", 13): ("emitter", [("", "bumper-left")], BUMPER),
	("lamp", 14): ("emitter", [("", "bumper-right")], BUMPER),
	("lamp", 15): ("emitter", [("", "bumper-bottom")], BUMPER),
}
# The lamps above the playfield, whose places come from the seed of the aimed lamps.
AIMED = {("solenoid", 8): DOME, ("solenoid", 21): DOME, ("solenoid", 30): DOME, ("solenoid", 32): DOME, **{("lamp", address): "" for address in (47, 48, 55, 56, 59, 60, 77, 78, 79, 80)}}
AIMED_EMITTERS = range(35, 40)
DISPLAY = "slot-display"
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}
# What the two ends of each side view's line are.
LINES = {
	"trough": "the front to the rear end of the trough's opening on the scan of the bare board",
	"ramp-left": "the left end of the ramp's hinge to the left wall of the bracket beside the motor's shaft, both on the drawing of the underside (PDF 109)",
	"ramp-right": "the right end of the ramp's hinge to the right wall of the bracket beside the motor's shaft, both on the drawing of the underside (PDF 109)",
	"housing": "the middle of the ramp's hinge on the drawing of the underside (PDF 109) to the middle of the housing's two front holes in the scan of the bare board",
	"handle": "the right end of the ramp's hinge on the drawing of the underside (PDF 109) to the housing's rear right corner on the coil map (PDF 33)",
}
COUNT = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def _mean(points: list[tuple[float, float]]) -> tuple[float, float]:
	return tuple(sum(point[axis] for point in points) / len(points) for axis in (0, 1))


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the line between two of its points that the whole playfield shows too.

	Each end is a page and one or more reads on it, whose middle counts. ``again`` names the same end on another page, which has to lie
	within the seed's limit. A ``witness`` is a part of the same view that another page shows within the limit of its place on the line.
	``studs`` maps a hole of the board to another hole and to both places in the view: the step between the two has to lead from the
	one to the other within ``INSET_FIT``. ``table`` names the table's object for a part, which has to stand there too.
	"""
	result = {}
	where = lambda page, *reads: _mean([wiring.locate(seed, objects, page, read)[0] for read in reads])
	for assembly, item in seed["along"].items():
		ends = [where(*end) for end in item["ends"]]
		first, last = item["side_ends"]
		again = {name: round(math.dist(where(item["ends"][0][0], name), where(*other)), 4) for name, other in item["again"].items()}
		if any(offset > seed["limit"] for offset in again.values()):
			raise ValueError(f"{assembly}: another page ends it elsewhere: {again}")
		step = [(b - a) / (last - first) for a, b in zip(*ends)]
		at = lambda side: tuple(a + (side - first) * d for a, d in zip(ends[0], step))
		figure: dict[str, Any] = {"again": again, "witnesses": {}, "studs": {}, "places": {}}
		for name, side in item["parts"].items():
			share = (side - first) / (last - first)
			if not 0 < share < 1:
				raise ValueError(f"{name}: it lies beyond the assembly")
			point = at(side)
			figure["places"][name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
		for name, witness in item["witnesses"].items():
			shown, enclosed = wiring.locate(seed, objects, witness["page"], witness["read"])
			figure["witnesses"][name] = {"page": witness["page"], "offset": round(math.dist(at(witness["side"]), shown), 4)}
			if not enclosed or figure["witnesses"][name]["offset"] > seed["limit"]:
				raise ValueError(f"{name}: {witness['page']} shows it elsewhere")
		for name, witness in item.get("table", {}).items():
			figure.setdefault("table", {})[name] = {"object": witness, "offset": round(math.dist(at(item["parts"][name]), objects[witness]), 4)}
			if figure["table"][name]["offset"] > seed["limit"]:
				raise ValueError(f"{name}: the table's {witness} stands elsewhere")
		for hole, (other, start, stop) in item.get("studs", {}).items():
			from_hole = where("board", other)
			expected = tuple(a + (stop - start) * d for a, d in zip(from_hole, step))
			figure["studs"][hole] = round(math.dist(expected, where("board", hole)), 4)
			if figure["studs"][hole] > INSET_FIT:
				raise ValueError(f"{hole}: the side view puts the hole elsewhere")
		result[assembly] = figure
	return result


def insets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Carry a part from an assembly's own view to a page that shows the whole playfield with the same assembly.

	A similarity through three or more shared points does it; ``mirrored`` is for a view from the other side. Both are pages of one
	manual, so they count as one drawing. ``seen`` names a photograph that has to show the part within the seed's limit, and
	``table`` the table's object for it, which has to stand there too. ``hangs`` names a photograph whose offset is only stated, because
	the part hangs far below the board.
	"""
	result = {}
	for name, item in seed["insets"].items():
		view = (lambda pixel: complex(pixel[0], -pixel[1])) if item["mirrored"] else (lambda pixel: complex(*pixel))
		pairs = [(view(corner["pixel"]), complex(*corner["on_page"])) for corner in item["corners"]]
		if len(pairs) < 3:
			raise ValueError(f"{name}: a similarity needs three shared points to be checked")
		middle = sum(a for a, _ in pairs) / len(pairs), sum(b for _, b in pairs) / len(pairs)
		turn = sum((b - middle[1]) * (a - middle[0]).conjugate() for a, b in pairs) / sum(abs(a - middle[0]) ** 2 for a, _ in pairs)
		carry = lambda value: middle[1] + turn * (value - middle[0])
		controls = register._pairs(seed, item["page"], objects)
		matrix = register.homography(controls)
		on_board = lambda value: register.project(matrix, (value.real, value.imag))
		off = max(math.dist(on_board(carry(a)), on_board(b)) for a, b in pairs)
		point = on_board(carry(view(item["part"])))
		if off > INSET_FIT or not register.inside(point, register.hull([target for _, target in controls])):
			raise ValueError(f"{name}: the view does not fit the page ({off:.4f}), or the controls do not enclose the part")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "view_off": round(off, 4)}
		if "table" in item:
			result[name]["table"] = {"object": item["table"], "offset": round(math.dist(point, objects[item["table"]]), 4)}
			if result[name]["table"]["offset"] > seed["limit"]:
				raise ValueError(f"{name}: the table's {item['table']} stands elsewhere")
		if "hangs" in item:
			result[name]["hangs"] = {"page": item["hangs"]["page"], "offset": round(math.dist(point, wiring.locate(seed, objects, item["hangs"]["page"], item["hangs"]["read"])[0]), 4)}
		if "seen" in item:
			shown, enclosed = wiring.locate(seed, objects, item["seen"]["page"], item["seen"]["read"])
			result[name]["seen"] = {"page": item["seen"]["page"], "offset": round(math.dist(point, shown), 4)}
			if not enclosed or result[name]["seen"]["offset"] > seed["limit"]:
				raise ValueError(f"{name}: {item['seen']['page']} shows it elsewhere")
		if "seen" in item and not seed["pages"][item["seen"]["page"]].get("photograph"):
			raise ValueError(f"{name}: only a photograph can check the manual")
	return result


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that one drawing alone shows; the page's controls have to enclose each."""
	result = {}
	for name, item in seed["drawn"].items():
		if "pdf_page" not in seed["pages"][item["page"]]:
			raise ValueError(f"{name}: it belongs to the measured positions")
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"]}
	return result


@functools.lru_cache(maxsize=4)
def _seen(text: str, drawing: str) -> str:
	views = json.loads(text)
	places = {name: tuple(point) for name, point in {**views["artwork"], **json.loads(drawing)}.items()}
	seen = photo_cameras.evaluate(views, places)
	return json.dumps({"photos": seen["photos"], "parts": seen["parts"], "lenses": photo_camera_stability.lens_ranges(views, places), "moves": photo_camera_stability.measure(views, places, views["parts"], lens_range="controls")})


def photographed(seed: dict[str, Any], views: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The switches on the ramps, on photographs of several machines, with every lens that the controls allow and both readers' reads.

	``raised`` parts keep the drawing's coordinate. The gate at ``photographs`` keeps the photographs' because the drawing's controls
	don't enclose it, and ``panel`` stands at the rear edge; the drawing confirms both.
	"""
	drawing = {**{name: objects[name] for name in ("H sw36", "H RF1")}, **wiring.drawn_points(seed, objects)}
	for name, read in seed["photographs"].items():
		drawing[f"drawn:{name}"] = wiring.locate(seed, objects, "map", read)[0]
	figures = json.loads(_seen(json.dumps(views), json.dumps(drawing)))
	for name, part in views["parts"].items():
		moved = figures["moves"][name]["mixed_along" if part.get("panel") else "mixed"]
		if moved > views["limit"]:
			raise ValueError(f"{name}: another lens or the other reader moves it by {moved}")
	figures["seen"] = {name: {"x": objects[item["object"]][0], "y": objects[item["object"]][1], "object": item["object"], "page": item["page"], "offset": round(math.dist(objects[item["object"]], wiring.locate(seed, objects, item["page"], item["read"])[0]), 4)} for name, item in seed["seen"].items()}
	if any(item["offset"] > seed["limit"] for item in figures["seen"].values()):
		raise ValueError("the drawing shows the wheel elsewhere")
	figures["raised"] = wiring.raised(seed, objects, figures["parts"])
	panel = {}
	for name, item in seed["panel_parts"].items():
		body, tip = (wiring.locate(seed, objects, item["page"], item[key])[0] for key in ("by", "read"))
		offset = abs(body[0] - figures["parts"][name]["x"])
		if offset > min(ALONG_PANEL, seed["limit"]):
			raise ValueError(f"{name}: the photographs put it {offset:.4f} away along the panel")
		panel[name] = {"x": round(tip[0], 3), "y": 0.0, "drawn_body": round(body[0], 3), "seen_body": figures["parts"][name]["x"], "offset": round(offset, 4)}
	figures["panel"] = panel
	return figures


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	views = load_json(root / CAMERA_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	between = {name: {"x": round(sum(pages["positions"][end]["x"] for end in ends) / 2, 4), "y": round(sum(pages["positions"][end]["y"] for end in ends) / 2, 4), "between": ends} for name, ends in seed["midpoints"].items()}
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "midpoints": between, "along": along(seed, objects),
		"insets": insets(seed, objects), "drawn": drawn(seed, objects), "photographed": photographed(seed, views, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		positions[name] = {"x": item["x"], "y": item["y"], "status": "validated", "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	used = lambda pages: [PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in pages]
	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		checks = "; ".join(f"{check['object'].split(' ', 1)[1]} of the table stands {check['offset']:.3f} away" if "object" in check else f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [*used([item["page"], *(check["page"] for check in item["checks"] if "page" in check)]), *(TABLE_SOURCE for check in item["checks"] if "object" in check)], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		sources, text = [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"{item['object'].split(' ', 1)[1]} of the table; {checks}"
		if name in figures["photographed"]["parts"]:
			text += f"; photographs of three machines put it {figures['photographed']['parts'][name]['offset']:.3f} away"
			sources.append(CAMERA_SOURCE)
		add(name, item, sources, text)
	for name, item in figures["midpoints"].items():
		ends = [figures["positions"][end] for end in item["between"]]
		add(name, item, [ref for end in item["between"] for ref in positions[end]["sources"] if ref != REGISTER_SOURCE], f"between ({ends[0]['x']}, {ends[0]['y']}) and ({ends[1]['x']}, {ends[1]['y']}), both measured on {PAGES['board']}, on {PAGES['second']} and on {PAGES['under']}")
	for assembly, figure in figures["along"].items():
		page = seed["along"][assembly]["pdf_page"]
		for name, item in figure["places"].items():
			text = f"{item['share']:.2f} of the way from {LINES[assembly]}, as the side view (PDF {page}) draws it"
			if figure["again"]:
				text += f"; {PAGES['second']} ends the opening {' and '.join(f'{offset:.3f}' for offset in figure['again'].values())} from there"
			if figure["studs"]:
				text += f"; along the same line the side view finds the housing's two rear holes in the board within {max(figure['studs'].values()):.3f}"
			for other, check in figure["witnesses"].items():
				subject = "it" if other == name else {"trough-up-kicker": "the up-kicker"}.get(other, f"the {other}")
				text += f"; {PAGES[check['page']]} puts {subject} {check['offset']:.3f} away"
			extra = [TABLE_SOURCE] if name in figure.get("table", {}) else []
			if extra:
				text += f"; the middle of the table's display stands {figure['table'][name]['offset']:.3f} away"
			add(name, item, [MANUAL_SOURCE, *extra, *used([end[0] for end in seed["along"][assembly]["ends"]]), *([BOARD_SOURCE] if figure["again"] else []), *used(check["page"] for check in figure["witnesses"].values())], text)
	for name, item in figures["insets"].items():
		page = seed["insets"][name]["pdf_page"]
		text = f"carried from the assembly's own view (PDF {page}) to {PAGES[item['page']]}, which it fits within {item['view_off']:.3f}"
		sources = [MANUAL_SOURCE]
		if "seen" in item:
			text += f"; {PAGES[item['seen']['page']]} puts it {item['seen']['offset']:.3f} away"
			sources.append(BOARD_SOURCE)
		if "table" in item:
			text += f"; {item['table']['object'].split(' ', 1)[1]} of the table stands {item['table']['offset']:.3f} away"
			sources.append(TABLE_SOURCE)
		if "hangs" in item:
			text += f"; {PAGES[item['hangs']['page']]} shows it {item['hangs']['offset']:.3f} away, because the bank hangs deep below the board towards the camera: its bottom plate looks a quarter wider there than the drawing makes it"
		if len(sources) == 1:
			text += f"; {ONE_DRAWING}"
		add(name, item, sources, text)
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	seen = figures["photographed"]
	machines = lambda name: len({key.split("-")[1] for key in views["parts"][name]["reads"]})
	for name, item in seen["raised"].items():
		what = "the front right corner of the switch's body" if "by" in seed["raised"][name] else "it"
		add(name, item, [MANUAL_SOURCE, CAMERA_SOURCE], f"measured on {PAGES[item['page']]}; photographs of {COUNT[machines(name)]} machines, solved together, put {what} {item['offset']:.3f} away, {seen['parts'][name]['height']} units above the playfield")
	for name in seed["photographs"]:
		item = seen["parts"][name]
		add(name, item, [CAMERA_SOURCE, MANUAL_SOURCE], f"located on photographs of {COUNT[machines(name)]} machines, solved together, {item['height']} units above the playfield; {PAGES['map']} puts it {item['offset']:.3f} away, a little outside its controls")
	for name, item in seen["seen"].items():
		part = seen["parts"][name]
		add(name, {"x": round(item["x"], 4), "y": round(item["y"], 4)}, [TABLE_SOURCE, CAMERA_SOURCE, MANUAL_SOURCE], f"{item['object'].split(' ', 1)[1]} of the table; photographs of {COUNT[machines(name)]} machines, solved together, put the foot of the wheel's post {part['offset']:.3f} away; {PAGES[item['page']]} puts the shaft {item['offset']:.3f} away, a little outside its controls")
	for name, item in seen["panel"].items():
		add(name, item, [MANUAL_SOURCE, CAMERA_SOURCE], f"its x measured on {PAGES['map']}, its y the rear edge, {seen['parts'][name]['height']} units above the playfield; that map puts the switch's body at x {item['drawn_body']:.3f} and photographs of {COUNT[machines(name)]} machines, solved together, at x {item['seen_body']:.3f}, {item['offset']:.3f} away along the edge")
	ends = {end for item in figures["midpoints"].values() for end in item["between"]}
	emitters = gi_emitters(figures["positions"])
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(emitters) | ends | {DISPLAY}
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions, "aimed_lamps": aimed_lamps.measure(AIMED_SEED, root)}


def gi_emitters(positions: dict[str, dict[str, Any]]) -> list[str]:
	"""The sockets of the general illumination, from the rear to the front of the board."""
	return sorted((name for name in positions if name.startswith("gi-")), key=lambda name: (positions[name]["y"], positions[name]["x"]))


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position["status"], "source_refs": list(position["sources"])}}


def _spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	return {"status": "validated", "placements": placements}


def _add_refs(device: dict[str, Any], refs: list[str]) -> None:
	device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + refs))


def apply(definition: dict[str, Any], measured: dict[str, Any], root: Path = ROOT) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN``, the G.I. relay and the lamps above the board."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text'].rstrip('.')}." for index, (_, name) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"].get("notes", ""), what, *texts) if part)
		_add_refs(device, [ref for _, name in places for ref in positions[name]["sources"]])
	relay = devices["pinmame.output.gi", 0]
	emitters = gi_emitters(measured["figures"]["positions"])
	seed = load_json(root / AIMED_SEED)
	found = aimed_lamps.places(AIMED_SEED, root)
	above = lambda identifier: placement(identifier, "emitter", {**{key: found[identifier][key] for key in ("x", "y", "status")}, "sources": [seed["source"]["id"]]})
	ramps = [f"gi.relay.emitter.{number}" for number in AIMED_EMITTERS]
	lamps = {(category, address): devices[GROUPS[category], address] for category, address in AIMED}
	if {*ramps, *(f"{lamp['id']}.emitter" for lamp in lamps.values())} != set(found):
		raise ValueError("the seed of the lamps above the board names other lamps")
	relay["spatial"] = _spatial([*(placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in enumerate(emitters, start=1)), *map(above, ramps)])
	largest = max(check["offset"] for name in emitters for check in measured["figures"]["positions"][name]["checks"])
	relay["physical"]["notes"] += (
		f" Placements: emitters 1 to {len(emitters)} are the sockets below the playfield, numbered from the rear to the front. Each is a round hole of the bare board in which {PAGES['under']} draws a socket; "
		f"the other pages put them up to {largest:.3f} away. " + " ".join(f"Emitter {identifier.rsplit('.', 1)[1]}: {found[identifier]['text']}" for identifier in ramps)
	)
	_add_refs(relay, [*(ref for name in emitters for ref in positions[name]["sources"]), seed["source"]["id"]])
	display = definition["displays"][1]
	# The core and the manual say what the display is, the side view and the board where the slot machine holds it.
	refs = list(dict.fromkeys(display["provenance"]["source_refs"] + positions[DISPLAY]["sources"]))
	display["spatial"] = _spatial([placement(f"{display['id']}.display", "display", {**positions[DISPLAY], "sources": refs})])
	display["provenance"]["source_refs"] = refs
	for key, lamp in lamps.items():
		identifier = f"{lamp['id']}.emitter"
		lamp["spatial"] = {"status": found[identifier]["status"], "placements": [above(identifier)]}
		lamp["physical"]["notes"] = " ".join(part for part in (lamp["physical"].get("notes", ""), AIMED[key], found[identifier]["text"]) if part)
		_add_refs(lamp, [seed["source"]["id"]])


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	views = load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "midpoints", "drawn")},
		**{kind: {name: {"locator": seed[kind][name]["locator"], "image": seed[kind][name]["image"], **figure} for name, figure in figures[kind].items()} for kind in ("along", "insets")},
		"gi_emitters": {str(number): name for number, name in enumerate(gi_emitters(figures["positions"]), start=1)},
		"cameras": {
			"seed": {"path": CAMERA_SEED, "sha256": sha256(root / CAMERA_SEED)}, "limit": views["limit"], "pixel_limit": views["pixel_limit"], "read_by": views["read_by"],
			"photos": {key: {"locator": views["photos"][key]["locator"], "image": views["photos"][key]["image"], **value} for key, value in figures["photographed"]["photos"].items()},
			**{key: figures["photographed"][key] for key in ("parts", "raised", "panel", "lenses", "moves")},
			"method": "Every photograph is solved again with every lens that its own controls allow. mixed takes every mixture of the two readers' reads and decides; worst moves all reads at once in the worst directions and is only stated.",
		},
		"aimed_lamps": {"seed": {"path": AIMED_SEED, "sha256": sha256(root / AIMED_SEED)}, **measured["aimed_lamps"]},
	}


def _pictures(root: Path) -> dict[str, dict[str, Any]]:
	"""Every picture that a seed here names."""
	seed, views, aimed = (load_json(root / path) for path in (REGISTER_SEED, CAMERA_SEED, AIMED_SEED))
	return {name: item["image"] for group in (seed["pages"], seed["along"], seed["insets"], views["photos"], aimed["photos"]) for name, item in group.items()}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the table against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	retained = load_json(root / REGISTER_SEED)["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	tables = {name: {"root": "vpx-sources", **table} for name, table in load_json(root / SPATIAL_SEED)["tables"].items()}
	for key, image in {**_pictures(root), **tables}.items():
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: file absent or changed: {image['path']}")


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	directory = seed["retained_artifacts"]["directory"]
	listed = lambda items: "; ".join(f"{item['locator'].rstrip('.')}, {item['image']['path'].rsplit('/', 1)[1]} SHA-256 {item['image']['sha256']}" for item in items)
	photo = {"kind": "human_review", "license": "NOASSERTION", "attribution": "The sellers who posted the photographs on Pinside", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2027-01-01T00:00:00Z"}
	kept = f"Retained under external:pinmame-review-artifacts/{directory}, whose sources.json gives the page of each"
	return [
		{
			"id": BOARD_SOURCE, **photo, "uri": "https://pinside.com/pinball/market/classifieds/archive/159265",
			"locator": f"Photographs of a stripped board and of the undersides of two other machines from market ads on Pinside. {kept}: {listed(page for page in seed['pages'].values() if page.get('photograph'))}.",
		},
		{
			"id": CAMERA_SOURCE, **photo, "uri": "https://pinside.com/pinball/market/classifieds/archive/151370",
			"locator": f"Photographs of the ramps of eight machines from market ads on Pinside. {kept}: {listed(views['photos'].values())}.",
		},
		aimed_lamps.source(AIMED_SEED, root),
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2027-01-01 register of the playfield: a scan of a bare board, a photograph of a stripped board and of two undersides, the manual's drawings on PDF 33, 69, 70 and 109 and its assembly views on PDF 81 to 83, 86, 94 and 98, compared with the objects of the table in {SPATIAL_SEED}. The cameras of the photographs of the ramps are in {CAMERA_SEED} (SHA-256 {sha256(root / CAMERA_SEED)}). {seed['read_by']['method']}"},
	]

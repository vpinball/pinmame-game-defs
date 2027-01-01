"""Placements of Sega The Lost World: Jurassic Park (1997) measured on the bare board's picture, on photographs and on the manual's drawings.

``the-lost-world-jurassic-park-1997-register.json`` holds the pages of a playfield register (``playfield_register.py``): the
playfield picture of the retained table, which shows the bare board with its routed holes, a photograph of a playfield with most
parts off, a photograph of an underside, and five drawings of the manual. The ``-spatial.json`` seed beside it holds the objects of the
retained table they are compared with. ``-cameras.json`` holds the photographs for the gate and the spinners that hang above the
board, and ``-camera-stability.json`` the recorded figures of that measurement.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on one page and finds it on others.
``confirmed`` keeps the coordinate of a table object that a drawing or a photograph puts at the same place. ``along`` places the parts
of the trough's side view on the line of its flange, ``insets`` carries a part from an assembly's own view to the drawing of the
underside, and ``drawn`` holds the four parts of the snagger that the manual's drawings alone show.
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/sega/the-lost-world-jurassic-park-1997-spatial.json"
REGISTER_SEED = "tools/seeds/sega/the-lost-world-jurassic-park-1997-register.json"
CAMERA_SEED = "tools/seeds/sega/the-lost-world-jurassic-park-1997-cameras.json"
STABILITY_SEED = "tools/seeds/sega/the-lost-world-jurassic-park-1997-camera-stability.json"
DRIVER = "jplstw22"

MANUAL_SOURCE = "manual.sega.the-lost-world-jurassic-park.1997"
TABLE_SOURCE = "vpx-table.the-lost-world"
BOARD_SOURCE = "photos.the-lost-world.boards"
REGISTER_SOURCE = "register.the-lost-world.2027-01-01"

PAGES = {
	"board": "the table's picture of the bare board", "top": "the photograph of a stripped playfield", "under": "the photograph of an underside",
	"sockets": "the drawing of the underside (PDF 83)", "switch-map": "the switch location map (PDF 36)", "coil-map": "the coil location map (PDF 38)",
	"flash-map": "the flash lamp location map (PDF 37)", "lamp-map": "the lamp location map (PDF 42)",
}
PAGE_SOURCES = {"board": TABLE_SOURCE, "top": BOARD_SOURCE, "under": BOARD_SOURCE}
ONE_DRAWING = wiring.ONE_DRAWING
# An assembly's view has to fit the drawing of the whole playfield this closely, in parts of the playfield.
INSET_FIT = 0.008
# The diameter of a ball in table units, and how far the spacing that the trough's side view gives may miss it.
BALL = 50.0
# The size of the playfield in table units with round holes round; the table itself is 2000 long, which squeezes its picture.
CAMERA_BOUNDS = (952.0, 2110.0)
BALL_FIT = 1.5
# The left end of the trough's flange lies this far beyond the controls of the underside photograph at most, in parts of the playfield.
# The parts on the flange all lie between the controls.
FLANGE_REACH = 0.07

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
KICKER = "The place is the axis of the up-kicker at the right end of the trough, where the opto sees the ball."
CONTACTS = "The two contacts are the holes behind the slingshot's rubber, the rear one first."
SLING = "The place is the slot of the kicker arm."
INSERT = "The place is the middle of its insert."
SOCKET = "The place is the bulb's socket under its insert."
SLOT = "The place is the slot of the switch's wire in the lane."
EOS = "The place is the contact pair on the flipper assembly below the board."
SHOOTER = "The place is the switch's slot at the ball's rest in the shooter lane."
TARGET = "The place is the target's face."
STANDUP = "The place is the target's opening in the board."
RAMP_GATE = "The place is the wire gate on the ramp, above the playfield."
SPINNER = "The place is the middle of the strap that carries the spinner over the lane."
SCOOP = "The place is the scoop's opening in the board."
EGG = "The egg stands on the scoop, so the place is the scoop's opening in the board."
DROP = "The place is the drop target's slot; both of its coils hang below it."
MAGNET = "The place is the magnet's core in the board."
OPTO = "The place is the opto's board on the motor assembly below the playfield."

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 9): ("sensor", [("", "target-9")], STANDUP),
	**{("switch", 11 + number): ("sensor", [("", f"trough-{number}")], TROUGH) for number in (1, 2, 3)},
	("switch", 15): ("sensor", [("", "trough-opto")], KICKER),
	("switch", 16): ("sensor", [("", "shooter-lane")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"slot-{address}")], SLOT) for address in (17, 18, 19, 47, 48, 57, 58, 60, 61)},
	**{("switch", address): ("sensor", [("", f"gate-{address}")], RAMP_GATE) for address in (21, 22, 23, 24)},
	("switch", 29): ("sensor", [("", "drop-target")], "The place is the drop target's slot in the board."),
	**{("switch", address): ("sensor", [("", f"target-{address}")], TARGET) for address in (30, 31, 32, 38, 39, 40)},
	**{("switch", address): ("sensor", [("", f"target-{address}")], STANDUP) for address in range(41, 46)},
	**{("switch", address): ("sensor", [("", f"spinner-{address}")], SPINNER) for address in (33, 34)},
	("switch", 35): ("sensor", [("", "snagger-home")], OPTO),
	("switch", 36): ("sensor", [("", "snagger-down")], OPTO),
	("switch", 37): ("sensor", [("", "gate-37")], "The place is the middle of the strap that carries the wire gate over the inner loop."),
	("switch", 46): ("sensor", [("", "scoop")], SCOOP),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 59): ("sensor", [(".1", "left-sling-rear"), (".2", "left-sling-front")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-rear"), (".2", "right-sling-front")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-opto")], KICKER),
	("solenoid", 2): ("effect", [("", "shooter-lane")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "drop-target")], DROP),
	("solenoid", 4): ("effect", [("", "scoop")], f"{SCOOP} The coil kicks the ball out of it from below."),
	("solenoid", 5): ("effect", [("", "orbit-magnet")], MAGNET),
	("solenoid", 7): ("effect", [("", "playfield-magnet")], "The magnet hangs on the snagger's arm. The place is the playfield magnet, where the lowered arm takes the ball."),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 12): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 13): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 14): ("effect", [("", "playfield-magnet")], MAGNET),
	("solenoid", 17): ("emitter", [("", "egg")], f"{EGG} The bulb is inside the egg."),
	("solenoid", 18): ("effect", [("", "snagger-motor")], "The place is the motor's gearbox below the playfield, beside the axle of the arm."),
	("solenoid", 19): ("effect", [("", "snagger-relay")], "The place is the relay board below the playfield."),
	("solenoid", 20): ("effect", [("", "drop-target")], DROP),
	("solenoid", 21): ("effect", [("", "egg")], f"{EGG} The coil opens the egg from below."),
	("solenoid", 22): ("emitter", [(".1", "flash-22-rear"), (".2", "flash-22-front")], "The places are the two bulbs under the insert in the left ramp's entry, the rear one first."),
	("solenoid", 23): ("emitter", [(".1", "flash-23-rear-right"), (".2", "flash-23-left"), (".3", "flash-23-front")], "The places are the three round inserts among the turbo bumpers, from the rear to the front."),
	("solenoid", 25): ("emitter", [("", "flash-25")], "The place is the bulb under the rear part of the large San Diego insert."),
	("solenoid", 26): ("emitter", [("", "flash-26")], "The place is the bulb at the right side of the board, under the plastic."),
	("solenoid", 27): ("emitter", [(".1", "flash-27-rear"), (".2", "flash-27-front")], "The places are the two clear domes at the right side, the rear one first; the front one stands over a hole of the board."),
	("solenoid", 28): ("emitter", [("", "flash-28")], "The place is the bulb in the right rear corner."),
	("solenoid", 29): ("emitter", [("", "flash-29")], "The place is the bulb in the left rear corner."),
	("solenoid", 30): ("emitter", [(".1", "flash-30-rear"), (".2", "flash-30-front")], "The places are the two clear domes at the left side, the rear one first; the front one stands over a hole of the board."),
	("solenoid", 31): ("emitter", [("", "flash-31")], "The place is the bulb's hole at the left side of the board, under the plastic."),
	("solenoid", 32): ("emitter", [(".1", "flash-32-rear"), (".2", "flash-32-front")], "The places are the two bulbs under the insert in the right ramp's entry, the rear one first."),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(1, 6), *range(8, 41), 42, 43, 44, 45, 46, 47, 54)},
	**{("lamp", address): ("emitter", [("", f"l{address}")], f"{SOCKET} Lamps 6 and 7 light the large San Diego insert together with flash lamp 25.") for address in (6, 7)},
	("lamp", 49): ("emitter", [("", "bumper-left")], BUMPER),
	("lamp", 50): ("emitter", [("", "bumper-bottom")], BUMPER),
	("lamp", 51): ("emitter", [("", "bumper-right")], BUMPER),
}
# Places of the retained table that lie beyond the limit of the measured ones, and the position each belongs to.
TABLE_MISSES = {"F102": "flash-26", "F107": "flash-31", "L103": "flash-27-front", "Light6": "l6", "Light7": "l7", "Spinner5": "gate-37"}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of the trough's side view on the middle line of its flange.

	The side view gives how far a part stands between the ends of the flange, which a photograph of the underside shows; the balls roll
	along its middle. Three checks can fail: the drawing of the underside has to put the flange's ends, and the switch location map the
	three rollers, within the seed's limit of there, and the rollers of two neighbouring switches have to stand one ball apart.
	"""
	width, height = CAMERA_BOUNDS
	size = lambda point: (point[0] * width, point[1] * height)
	result = {}
	for assembly, item in seed["along"].items():
		flange = [wiring.locate(seed, objects, item["flange"]["page"], read) for read in item["flange"]["ends"]]
		offsets = {page: [round(math.dist(place, wiring.locate(seed, objects, page, read)[0]), 4) for (place, _), read in zip(flange, reads)] for page, reads in item["flange"]["drawn"].items()}
		corners = register.hull([target for _, target in register._pairs(seed, item["flange"]["page"], objects)])
		beyond = [round(register.beyond(point, corners), 4) for point, _ in flange]
		if max(beyond) > FLANGE_REACH:
			raise ValueError(f"{assembly}: its flange lies {max(beyond)} beyond the controls")
		first, last = item["side_ends"]
		share = {name: (pixel - first) / (last - first) for name, pixel in item["parts"].items()}
		(start, _), (end, _) = flange
		rollers = [share[name] * math.dist(size(start), size(end)) for name in item["rollers"]]
		spacing = [b - a for a, b in zip(rollers, rollers[1:])]
		mean = sum(spacing) / len(spacing)
		if abs(mean - BALL) > BALL_FIT:
			raise ValueError(f"{assembly}: its rollers stand {mean:.1f} apart, not one ball")
		places = {}
		for name, part in share.items():
			point = tuple(a + part * (b - a) for a, b in zip(start, end))
			if not register.inside(point, corners):
				raise ValueError(f"{name}: it lies beyond the controls")
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(part, 3)}
			if name in item["drawn"]:
				places[name]["drawn"] = round(math.dist(point, wiring.locate(seed, objects, "switch-map", item["drawn"][name])[0]), 4)
		if max([*(offset for group in offsets.values() for offset in group), *(place.get("drawn", 0.0) for place in places.values())]) > seed["limit"]:
			raise ValueError(f"{assembly}: the drawings show it elsewhere: {offsets}, {places}")
		result[assembly] = {"offsets": offsets, "flange_beyond_controls": beyond, "roller_spacing": round(mean, 1), "places": places}
	return result


def insets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Carry a part from an assembly's own view to a page that shows the whole playfield with the same assembly.

	A similarity through three or more shared points does it; ``mirrored`` is for a view from the other side. Both are pages of one
	manual, so they count as one drawing. Something else has to put the part within the seed's limit of there: ``seen`` names a
	photograph, ``object`` an object of the table.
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
		if "seen" in item:
			if not seed["pages"][item["seen"]["page"]].get("photograph"):
				raise ValueError(f"{name}: only a photograph can check the manual")
			shown, enclosed = wiring.locate(seed, objects, item["seen"]["page"], item["seen"]["read"])
			result[name]["seen"] = {"page": item["seen"]["page"], "offset": round(math.dist(point, shown), 4)}
			if not enclosed:
				raise ValueError(f"{name}: the controls of {item['seen']['page']} do not enclose it")
		else:
			result[name]["seen"] = {"object": item["object"], "offset": round(math.dist(point, objects[item["object"]]), 4)}
		if result[name]["seen"]["offset"] > seed["limit"]:
			raise ValueError(f"{name}: {result[name]['seen']} shows it elsewhere")
	return result


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]], pages: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that rest on one drawing alone, under the rule that ``wiring_drawing.one_drawing`` checks."""
	result = {}
	for name, item in seed["drawn"].items():
		point, _ = wiring.locate(seed, objects, item["page"], item["read"])
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"], "checks": []}
	reasons = wiring.one_drawing(seed, objects, {"pages": pages, "positions": result}, {name: [] for name in seed["one_drawing"]})
	if set(reasons) != set(result):
		raise ValueError("a part drawn once lacks its reason")
	return {name: {**item, "part": seed["one_drawing"][name]["part"], "reason": reasons[name]} for name, item in result.items()}


def cameras(root: Path = ROOT) -> dict[str, Any]:
	"""Compute the stability seed: where the raised parts stand, and how far they move with every lens the controls allow and both readers."""
	seed = load_json(root / CAMERA_SEED)
	objects = {key: tuple(value) for key, value in seed["frame_points"].items()}
	return {
		"camera_seed_sha256": sha256(root / CAMERA_SEED), "located": photo_cameras.evaluate(seed, objects),
		"stability": photo_camera_stability.measure(seed, objects, list(seed["parts"]), lens_range="controls"),
		"lenses": photo_camera_stability.describe_ranges(photo_camera_stability.lens_ranges(seed, objects)),
	}


def check_cameras(root: Path = ROOT) -> None:
	if cameras(root) != load_json(root / STABILITY_SEED):
		raise ValueError("the camera seed gives other figures than the recorded ones")


def raised(root: Path, register_seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The gate and the spinners above the board, each with a drawing of the manual or an object of the table as its second source."""
	seed, figures = load_json(root / CAMERA_SEED), load_json(root / STABILITY_SEED)
	if figures["camera_seed_sha256"] != sha256(root / CAMERA_SEED):
		raise ValueError("the recorded camera figures belong to another camera seed")
	if set(seed["parts"]) != set(register_seed["raised"]):
		raise ValueError("a raised part lacks its second source")
	result = {}
	for name, check in register_seed["raised"].items():
		place, moves = figures["located"]["parts"][name], figures["stability"][name]
		photographs = sorted({key for reads in seed["parts"][name]["ends"] for key in reads})
		shown, enclosed = (objects[check["object"]], True) if "object" in check else wiring.locate(register_seed, objects, check["page"], check["read"])
		offset = round(math.dist((place["x"], place["y"]), shown), 4)
		if not enclosed or max(moves["mixed"], moves["worst"], offset) > seed["limit"]:
			raise ValueError(f"{name}: it moves {moves['worst']} with the lens and the reads, or {check} shows it {offset} away")
		machines = {seed["photos"][key]["machine"] for key in photographs}
		result[name] = {"x": place["x"], "y": place["y"], "machines": len(machines), "height": place["height"], "photographs": photographs, "mixed": moves["mixed"], "worst": moves["worst"], "check": {key: value for key, value in check.items() if key in ("page", "object")} | {"offset": offset}}
	return result


def table_misses(seed: dict[str, Any], objects: dict[str, tuple[float, float]], positions: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""How far the objects of ``TABLE_MISSES`` lie from the measured places; one within the limit would be a check and not a miss."""
	result = {name: {"position": position, "offset": round(math.dist(objects[name], (positions[position]["x"], positions[position]["y"])), 3)} for name, position in TABLE_MISSES.items()}
	if near := [name for name, item in result.items() if item["offset"] <= seed["limit"]]:
		raise ValueError(f"these objects confirm their places: {near}")
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "along": along(seed, objects),
		"insets": insets(seed, objects), "drawn": drawn(seed, objects, pages["pages"]), "raised": raised(root, seed, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		positions[name] = {"x": item["x"], "y": item["y"], "status": "validated", "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	used = lambda pages: [PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in pages]
	shows = lambda check: f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" if "page" in check else f"the table's {check['object']} lies {check['offset']:.3f} away"
	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		add(name, item, [*used([item["page"], *(check["page"] for check in item["checks"] if "page" in check)]), *(TABLE_SOURCE for check in item["checks"] if "object" in check)], f"measured on {PAGES[item['page']]}; {'; '.join(map(shows, item['checks']))}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"{item['object']} of the table; {checks}")
	trough = figures["along"]["trough"]
	ends = " and ".join(f"{value:.3f}" for value in trough["offsets"]["sockets"])
	for name, item in trough["places"].items():
		text = f"at {item['share']:.2f} of the way between the ends of the trough's flange, as the assembly's side view (PDF 86) draws it. The flange was measured on {PAGES['under']}, its left end {trough['flange_beyond_controls'][0]:.3f} beyond the controls; {PAGES['sockets']} puts its ends {ends} away. So scaled, neighbouring rollers stand {trough['roller_spacing']} table units apart, one ball ({BALL:.0f})"
		if "drawn" in item:
			text += f"; {PAGES['switch-map']} draws this switch {item['drawn']:.3f} away"
		add(name, item, [MANUAL_SOURCE, BOARD_SOURCE], text)
	for name, item in figures["insets"].items():
		page, seen = seed["insets"][name]["pdf_page"], item["seen"]
		shown = f"{PAGES[seen['page']]} puts it {seen['offset']:.3f} away" if "page" in seen else f"the table's {seen['object']} lies {seen['offset']:.3f} away"
		add(name, item, [MANUAL_SOURCE, BOARD_SOURCE if "page" in seen else TABLE_SOURCE], f"carried from the assembly's own view (PDF {page}) to {PAGES[item['page']]}, which it fits within {item['view_off']:.3f}; {shown}")
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}, which draws {item['part']}; {ONE_DRAWING}. {item['reason']}")
	for name, item in figures["raised"].items():
		text = f"where the lines of sight of {len(item['photographs'])} photographs of {'one machine' if item['machines'] == 1 else f"{item['machines']} machines"} meet, {item['height']:.0f} table units above the board; every mixture of two readers' points and of the lenses that the controls allow stays within {item['mixed']:.3f}, all errors at once in the worst directions within {item['worst']:.3f}; {shows(item['check'])}"
		add(name, item, [BOARD_SOURCE, MANUAL_SOURCE if "page" in item["check"] else TABLE_SOURCE], text)
	figures["table_misses"] = table_misses(seed, objects, positions)
	for item_name, item in figures["table_misses"].items():
		positions[item["position"]]["text"] += f". The table's own {item_name} lies {item['offset']:.3f} away, beyond the limit, and was not used"
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(gi_emitters(positions))
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions}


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
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text'].rstrip('.')}." for index, (_, name) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"].get("notes", ""), what, *texts) if part)
		_add_refs(device, [ref for _, name in places for ref in positions[name]["sources"]])
	relay = devices["pinmame.output.gi", 0]
	emitters = gi_emitters(positions)
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in enumerate(emitters, start=1)])
	largest = max(check["offset"] for name in emitters for check in measured["figures"]["positions"][name]["checks"])
	relay["physical"]["notes"] += (
		f" Placements: the {len(emitters)} sockets on the playfield, numbered from the rear to the front. Each is a hole of the board in which {PAGES['sockets']} draws a socket; "
		f"that drawing and, where it shows them, {PAGES['top']} put them up to {largest:.3f} away. No source says which socket is on which circuit, and one relay switches them all."
	)
	_add_refs(relay, [ref for name in emitters for ref in positions[name]["sources"]])


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "limit_reason": seed["limit_reason"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "drawn", "raised", "table_misses")},
		**{kind: {name: {"locator": seed[kind][name]["locator"], "image": seed[kind][name]["image"], **figure} for name, figure in figures[kind].items()} for kind in ("along", "insets")},
		"gi_emitters": {str(number): name for number, name in enumerate(gi_emitters(measured["positions"]), start=1)},
		"cameras": {"seed": CAMERA_SEED, "seed_sha256": sha256(root / CAMERA_SEED), "figures": STABILITY_SEED, "figures_sha256": sha256(root / STABILITY_SEED), "lenses": load_json(root / STABILITY_SEED)["lenses"]},
	}


def _pictures(root: Path) -> dict[str, dict[str, Any]]:
	"""Every picture that a seed here names."""
	seed, camera = (load_json(root / path) for path in (REGISTER_SEED, CAMERA_SEED))
	return {name: item["image"] for group in (seed["pages"], seed["along"], seed["insets"], camera["photos"]) for name, item in group.items()}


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
	seed, camera = (load_json(root / path) for path in (REGISTER_SEED, CAMERA_SEED))
	directory = seed["retained_artifacts"]["directory"]
	pictures = [*(page for page in seed["pages"].values() if page.get("photograph")), *camera["photos"].values()]
	photos = "; ".join(f"{page['locator'].rstrip('.')}, {page['image']['path'].rsplit('/', 1)[1]} SHA-256 {page['image']['sha256']}" for page in pictures)
	return [
		{
			"id": BOARD_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2027-01-01T00:00:00Z",
			"uri": "https://pinside.com/pinball/machine/lost-world-jurassic-park",
			"locator": f"Photographs of playfields from Pinside's market ads and its club topic of the game. Retained under external:pinmame-review-artifacts/{directory}, whose sources.json gives the page of each: {photos}.",
		},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2027-01-01 register of the playfield: the table's picture of the bare board, photographs of a stripped playfield and of an underside, the drawings on PDF 36, 37, 38, 42 and 83 and the assembly views on PDF 86, 87 and 88, compared with the objects of the table in {SPATIAL_SEED}; {CAMERA_SEED} holds the photographs for the gate and the spinners above the board. {seed['read_by']['method']}"},
	]

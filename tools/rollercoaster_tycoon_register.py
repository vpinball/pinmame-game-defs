"""Placements of Stern RollerCoaster Tycoon (2002) measured on a bare board, on the manual's drawings and on photographs.

``rollercoaster-tycoon-2002-register.json`` holds the pages of a playfield register (``playfield_register.py``): a scan of the bare
production board, a photograph of the underside of an unused board, the drill drawing, the G.I. wiring drawing, the location drawing
and the drawing of the parts below the board. The ``-spatial.json`` seed beside it holds the objects of the two retained tables they
are compared with. ``-cameras.json`` holds photographs of five machines (``photo_cameras.py``) for the lamps on the back panel and
the small display, and ``-aimed-lamps.json`` the photographs for the three reflectors above the playfield (``aimed_lamps.py``).

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on the board and finds it on a
drawing or on the other board. ``confirmed`` keeps the coordinate of a table object that a drawing puts at the same place, and
``insets`` does so through an assembly's own view from above. ``along`` places the parts of an assembly's side view between two ends
that the board shows. ``drawn`` holds the parts that one drawing of the manual alone shows.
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
SPATIAL_SEED = "tools/seeds/stern/rollercoaster-tycoon-2002-spatial.json"
REGISTER_SEED = "tools/seeds/stern/rollercoaster-tycoon-2002-register.json"
CAMERA_SEED = "tools/seeds/stern/rollercoaster-tycoon-2002-cameras.json"
REFLECTOR_SEED = "tools/seeds/stern/rollercoaster-tycoon-2002-aimed-lamps.json"
DRIVER = "rctycn"

MANUAL_SOURCE = "manual.stern.rollercoaster-tycoon.2002"
TABLE_SOURCES = {"JP": "vpx-table.rollercoaster-tycoon-jpsalas-1-0-3", "VPW": "vpx-table.rollercoaster-tycoon-vpw-1-0"}
TABLES = {"JP": "JPSalas's table", "VPW": "the VPW table"}
BOARD_SOURCE = "photos.rollercoaster-tycoon.bare-playfield"
CAMERA_SOURCE = "photos.rollercoaster-tycoon.machines"
REGISTER_SOURCE = "register.rollercoaster-tycoon.2027-01-01"

PAGES = {
	"board": "the scan of the bare board", "underside": "the photograph of an unused board's underside", "drill": "the drill drawing (PDF 125)",
	"wiring": "the G.I. wiring drawing (PDF 123)", "map": "the location drawing (PDF 31 and 33)", "below": "the drawing of the parts below the board (PDF 84)",
}
PAGE_SOURCES = {"board": TABLE_SOURCES["JP"], "underside": BOARD_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
HOLE = "The place is the up-kicker, on which the ball stands."
CONTACTS = "The two contacts are the square holes behind the slingshot's rubber, the upper one first."
SLING = "The place is the slot of the kicker arm."
INSERT = "The place is the middle of its insert."
SHOOTER = "The place is the switch at the rear end of the ball's rest in the shooter lane."
SLOT = "The place is the slot of the switch's wire in the lane."
GATE = "The place is the middle of the gate across its lane."
BANK = "The place is the middle of the bank's opening in the board."
SWEEPER = "The place is the target's opening in the board."
SCOOP = "The place is the scoop's opening in the board."
ROCKET = "The place is the up-kicker's opening in the board."
DIVERTER = "The place is the diverter's flap."
FLASH = "The place is the flasher's own socket."
DOME = "The place is the dome."
PANEL = "The lamp stands on the back panel, so y is 0."
UK_POST = "It is fitted for the United Kingdom only, and neither the scanned nor the photographed board has a hole for it. No fitted post is on a photograph."
LOCKUP = "The place is the switch beside the lockup lane, over which the ball stands."

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-up-kicker")], HOLE),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], f"{HOLE} Its beam runs above that of switch 14."),
	("switch", 16): ("sensor", [("", "shooter-lane")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"target-{address}")], "") for address in (17, 18, 19, 22, 28, 29, 40, 44, 45, 46)},
	("switch", 20): ("sensor", [("", "wheel-opto")], "The place is the opto at the edge of the wheel's opening, through which the toothed disc under the wheel runs."),
	**{("switch", address): ("sensor", [("", f"slot-{address}")], SLOT) for address in (21, 25, 26, 27, 37, 57, 58, 60, 61)},
	**{("switch", address): ("sensor", [("", f"gate-{address}")], GATE) for address in (23, 24, 33, 34, 35)},
	**{("switch", address): ("sensor", [("", f"drop-{address}")], "") for address in (30, 31, 32)},
	("switch", 36): ("sensor", [("", "ghost-latch-switch")], "The place is the microswitch on the latching gate's bracket, whose roller the gate moves. The tables' triggers stand where the gate crosses the lane, up to 0.07 away."),
	("switch", 38): ("sensor", [("", "sweeper-beam")], "The place is halfway between the openings of the transmitter and the receiver, on either side of the lane behind the sweeper target."),
	("switch", 39): ("sensor", [("", "sweeper")], SWEEPER),
	("switch", 42): ("sensor", [("", "lockup-42")], LOCKUP),
	("switch", 43): ("sensor", [("", "lockup-43")], LOCKUP),
	("switch", 47): ("sensor", [("", "scoop-switch")], "The place is the switch in the scoop below the board."),
	("switch", 48): ("sensor", [("", "tunnel-switch")], "The place is the switch in the tunnel below the board."),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 52): ("sensor", [("", "rocket-vuk")], ROCKET),
	("switch", 59): ("sensor", [(".1", "left-sling-upper"), (".2", "left-sling-lower")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-upper"), (".2", "right-sling-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-eos")], "The place is the contact pair on the flipper assembly below the board."),
	("switch", 83): ("sensor", [("", "left-eos")], "The place is the contact pair on the flipper assembly below the board."),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], HOLE),
	("solenoid", 2): ("effect", [("", "shooter-lane")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "lockup-release")], "The place is the gate that holds the locked balls."),
	("solenoid", 4): ("effect", [("", "sweeper")], SWEEPER),
	("solenoid", 5): ("effect", [("", "sweeper")], SWEEPER),
	("solenoid", 6): ("effect", [("", "drop-bank")], BANK),
	("solenoid", 7): ("effect", [("", "rocket-vuk")], ROCKET),
	("solenoid", 8): ("effect", [("", "scoop")], SCOOP),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 12): ("effect", [("", "drop-bank")], BANK),
	("solenoid", 13): ("effect", [("", "upper-left-flipper")], FLIPPER),
	("solenoid", 14): ("effect", [("", "upper-right-flipper")], FLIPPER),
	("solenoid", 17): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 18): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 19): ("effect", [("", "ghost-latch-coil")], "The place is the mini coil on the latching gate's bracket, which lets the gate drop."),
	("solenoid", 20): ("effect", [("", "up-post")], "The place is the hole of the post."),
	("solenoid", 21): ("emitter", [("", "dome-21")], DOME),
	("solenoid", 22): ("emitter", [("", "dome-22")], DOME),
	("solenoid", 23): ("emitter", [("", "flash-23")], FLASH),
	("solenoid", 25): ("effect", [("", "left-diverter")], DIVERTER),
	("solenoid", 26): ("effect", [("", "right-diverter")], DIVERTER),
	("solenoid", 27): ("emitter", [("", "flash-27")], f"{FLASH} It stands under the insert of lamp 79."),
	("solenoid", 28): ("effect", [("", "dummy-coil")], "The place is the coil below the board that shakes the troll."),
	("solenoid", 29): ("emitter", [("", "dome-29")], DOME),
	("solenoid", 30): ("emitter", [("", "dome-30")], DOME),
	("solenoid", 31): ("emitter", [("", "dome-31")], DOME),
	("solenoid", 32): ("emitter", [("", "flash-32")], FLASH),
	("solenoid", 33): ("effect", [("", "aux-1")], UK_POST),
	("solenoid", 34): ("effect", [("", "aux-2")], UK_POST),
	("solenoid", 35): ("effect", [("", "aux-3")], UK_POST),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(1, 48), *range(49, 57), *range(60, 64), 70, 71, 72, 79)},
	("lamp", 48): ("emitter", [("", "lamp-48")], "The place is the lamp on the ramp sign."),
	("lamp", 57): ("emitter", [("", "bumper-left")], BUMPER),
	("lamp", 58): ("emitter", [("", "bumper-right")], BUMPER),
	("lamp", 59): ("emitter", [("", "bumper-bottom")], BUMPER),
	**{("lamp", address): ("emitter", [("", f"panel-{address - (64 if address < 70 else 67)}")], PANEL) for address in (*range(65, 70), *range(73, 78))},
	("lamp", 78): ("emitter", [(".1", "lamp-78-rear"), (".2", "lamp-78-front")], "The two bulbs stand in the opening under the troll's head, the rear one first. The first place is its socket, the second the glass of the bulb, which lies flat."),
}
# Emitter number -> position. In ``gi-v1`` the letter is the circuit that the wiring drawing prints on the socket. Emitters 8, 9 and 26 are the reflectors.
GI = {
	**{number: f"gi-b{number}" for number in range(1, 8)}, **{number + 9: f"gi-y{number}" for number in range(1, 7)},
	**{number + 15: f"gi-g{number}" for number in range(1, 4)}, **{number + 18: f"gi-v{number}" for number in range(1, 8)},
}
REFLECTORS = {8: "reflector-left", 9: "reflector-ramp", 26: "reflector-sign"}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}
DISPLAY = "display"


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def _table(name: str) -> tuple[str, str]:
	"""The source and the words for an object of one of the two tables."""
	table, item = name.split(" ", 1)
	return TABLE_SOURCES[table], f"{item} of {TABLES[table]}"


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that one drawing alone shows; the page's controls have to enclose each."""
	result = {}
	for name, item in seed["drawn"].items():
		if seed["pages"][item["page"]].get("photograph") or seed["pages"][item["page"]].get("frame") == "table":
			raise ValueError(f"{name}: it belongs to the measured positions")
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"]}
		if "object" in item:
			result[name].update(object=item["object"], offset=round(math.dist(point, objects[item["object"]]), 4))
			if result[name]["offset"] > seed["limit"]:
				raise ValueError(f"{name}: the table's {item['object']} stands elsewhere")
	return result


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the line between two cut-outs of the bare board that it also shows.

	The side view gives how far along that line a part stands. The cut-outs named in ``slot`` have to lie within the seed's limit of the
	ones on the drill drawing, a part in ``check`` within the limit of its place on that page, and a table's object in ``objects`` within the limit of its point. The object's coordinate is kept then.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		page = item["page"]
		ends = [wiring.locate(seed, objects, page, read)[0] for read in item["ends"]]
		first, last = item["side_ends"]
		slot = {}
		for board_read, drawn_read in item["slot"].items():
			slot[board_read] = round(math.dist(wiring.locate(seed, objects, page, board_read)[0], wiring.locate(seed, objects, item["slot_page"], drawn_read)[0]), 4)
			if slot[board_read] > seed["limit"]:
				raise ValueError(f"{board_read}: the slot ends {slot[board_read]} from the drawn one")
		places = {}
		for name, pixel in item["parts"].items():
			share = (pixel - first) / (last - first)
			point = tuple(a + share * (b - a) for a, b in zip(*ends))
			if not 0 < share < 1:
				raise ValueError(f"{name}: it lies beyond the assembly")
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
			if name in item.get("objects", {}):
				x, y = objects[item["objects"][name]]
				places[name].update(x=x, y=y, object=item["objects"][name], offset=round(math.dist(point, (x, y)), 4))
				if places[name]["offset"] > seed["limit"]:
					raise ValueError(f"{name}: the table's {item['objects'][name]} stands elsewhere")
			if name in item.get("check", {}):
				shown, enclosed = wiring.locate(seed, objects, item["check"][name]["page"], item["check"][name]["read"])
				places[name]["check"] = {"page": item["check"][name]["page"], "offset": round(math.dist(point, shown), 4)}
				if not enclosed or math.dist(point, shown) > seed["limit"]:
					raise ValueError(f"{name}: {item['check'][name]['page']} shows it elsewhere")
		result[assembly] = {"page": page, "slot": slot, "places": places}
	return result


def circuits(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""Check that each circuit letter of the G.I. wiring drawing stands at the socket hole that is named for it."""
	names = list(GI.values())
	holes = {name: wiring.locate(seed, objects, "drill", name)[0] for name in names}
	result = {}
	for name in names:
		note = seed["pages"]["wiring"]["reads"][name]["note"]
		if note != f"circuit letter {name[3].upper()}":
			raise ValueError(f"{name}: the letter reads {note!r}")
		letter = wiring.locate(seed, objects, "wiring", name)[0]
		if min(names, key=lambda other: math.dist(letter, holes[other])) != name:
			raise ValueError(f"{name}: its letter stands at another hole")
		result[name] = round(math.dist(letter, holes[name]), 4)
	return result


def midpoints(seed: dict[str, Any], positions: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""The middle between two measured positions."""
	return {name: {"x": round(sum(positions[end]["x"] for end in ends) / 2, 4), "y": round(sum(positions[end]["y"] for end in ends) / 2, 4), "between": ends} for name, ends in seed["midpoints"].items()}


def insets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Find a diverter's flap through the assembly's own view from above.

	The location drawing shows the cover of the ramp, but not the flap under it. The assembly's view shows both. A similarity carries the
	corners of the cover from one drawing to the other, so the two drawings count as one. The table's object has to lie within the limit
	of the middle of the flap.
	"""
	result = {}
	for name, item in seed["insets"].items():
		pairs = [(complex(*corner["pixel"]), complex(*corner["on_page"])) for corner in item["corners"]]
		middle = sum(a for a, _ in pairs) / len(pairs), sum(b for _, b in pairs) / len(pairs)
		turn = sum((b - middle[1]) * (a - middle[0]).conjugate() for a, b in pairs) / sum(abs(a - middle[0]) ** 2 for a, _ in pairs)
		carry = lambda value: middle[1] + turn * (value - middle[0])
		size = max(abs(b - c) for _, b in pairs for _, c in pairs)
		off = max(abs(carry(a) - b) for a, b in pairs) / size
		flap = carry(sum(complex(*end) for end in item["flap"]) / len(item["flap"]))
		matrix = register.homography(register._pairs(seed, item["page"], objects))
		point = register.project(matrix, (flap.real, flap.imag))
		offset = math.dist(point, objects[item["object"]])
		if off > 0.02 or offset > seed["limit"] or not register.inside(point, register.hull([target for _, target in register._pairs(seed, item["page"], objects)])):
			raise ValueError(f"{name}: the outline is {off:.3f} of its size off, and the flap {offset:.4f} from the table's")
		result[name] = {"object": item["object"], "x": objects[item["object"]][0], "y": objects[item["object"]][1], "drawn_at": [round(value, 3) for value in point], "page": item["page"], "outline_off": round(off, 4), "offset": round(offset, 4)}
	return result


def reflectors(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Distance between the location drawing's place of a reflector and the table's."""
	result = {}
	for name, item in seed["reflectors"].items():
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		result[name] = {"object": item["object"], "page": item["page"], "offset": round(math.dist(point, objects[item["object"]]), 4)}
		if not enclosed or result[name]["offset"] > seed["limit"]:
			raise ValueError(f"{name}: the drawing shows the reflector elsewhere")
	return result


@functools.lru_cache(maxsize=4)
def _seen(text: str) -> str:
	views = json.loads(text)
	places = {name: tuple(point) for name, point in views["artwork"].items()}
	seen = photo_cameras.evaluate(views, places)
	moves = photo_camera_stability.measure(views, places, views["parts"], lens_range="controls")
	return json.dumps({"photos": seen["photos"], "parts": seen["parts"], "lenses": photo_camera_stability.lens_ranges(views, places), "moves": moves})


def photographed(views: dict[str, Any]) -> dict[str, Any]:
	"""The back panel's lamps and the small display on photographs, each on two machines, with every lens that the controls allow."""
	figures = json.loads(_seen(json.dumps(views)))
	for name, part in views["parts"].items():
		move, panel = figures["moves"][name], part.get("panel")
		largest = [move["mixed_along" if panel and "mixed_along" in move else "mixed"]]
		largest += [move[key] for key in (("apart_mixed_along",) if panel and "apart_mixed_along" in move else ("apart_mixed",)) if key in move]
		if max(largest) > views["limit"]:
			raise ValueError(f"{name}: another lens or other reads move it by {max(largest)}")
	own = {name for name, part in views["parts"].items() if "agrees_with" not in part}
	again = {part["agrees_with"] for part in views["parts"].values() if "agrees_with" in part}
	if own != again:
		raise ValueError(f"no second machine shows {sorted(own - again)}")
	return figures


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	views = load_json(root / CAMERA_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "drawn": drawn(seed, objects), "midpoints": midpoints(seed, pages["positions"]),
		"along": along(seed, objects), "insets": insets(seed, objects), "reflectors": reflectors(seed, objects), "circuits": circuits(seed, objects), "photographed": photographed(views),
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
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, used([item["page"], *(check["page"] for check in item["checks"])]), f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		source, words = _table(item["object"])
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [source, *used(check["page"] for check in item["checks"])], f"{words}; {checks}")
	for name, item in figures["drawn"].items():
		if "object" in item:
			source, words = _table(item["object"])
			add(name, item, [MANUAL_SOURCE, source], f"measured on {PAGES[item['page']]}; {words} stands {item['offset']:.3f} away")
		else:
			add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	for name, item in figures["midpoints"].items():
		add(name, item, [ref for end in item["between"] for ref in positions[end]["sources"] if ref != REGISTER_SOURCE], f"between ({', '.join(str(figures['positions'][item['between'][0]][axis]) for axis in 'xy')}) and ({', '.join(str(figures['positions'][item['between'][1]][axis]) for axis in 'xy')}), both measured on {PAGES['board']} and on {PAGES['drill']}")
	for assembly, page in (("trough", 97), ("bank", 108)):
		ends = " and ".join(f"{offset:.3f}" for offset in figures["along"][assembly]["slot"].values())
		for name, item in figures["along"][assembly]["places"].items():
			way = f"{item['share']:.2f} of the way along the {assembly}'s opening on {PAGES['board']}, as the assembly's own view (PDF {page}) draws it; the drill drawing's opening ends {ends} from that one"
			if "object" in item:
				source, words = _table(item["object"])
				shown = f"; {PAGES[item['check']['page']]} puts this target {item['check']['offset']:.3f} from the way's point" if "check" in item else ""
				add(name, item, [source, MANUAL_SOURCE, PAGE_SOURCES["board"]], f"{words}, {item['offset']:.3f} from the point {way}{shown}")
			else:
				add(name, item, [MANUAL_SOURCE, PAGE_SOURCES["board"]], way)
	for name, item in figures["insets"].items():
		source, words = _table(item["object"])
		add(name, item, [source, MANUAL_SOURCE], f"{words}; the assembly's view from above (PDF {seed['insets'][name]['pdf_page']}), laid on {PAGES[item['page']]} by the outline of the ramp's cover, puts the flap {item['offset']:.3f} away")
	parts = figures["photographed"]["parts"]
	for name, part in views["parts"].items():
		if "agrees_with" in part:
			continue
		other = next(key for key, twin in views["parts"].items() if twin.get("agrees_with") == name)
		place = parts[name]
		where = DISPLAY if name == DISPLAY else f"panel-{name.rsplit(' ', 1)[1]}"
		add(where, place, [CAMERA_SOURCE], f"located on photographs of one machine; photographs of a second machine ({other.rsplit(' ', 1)[1]}) put it {math.dist((place['x'], place['y']), (parts[other]['x'], parts[other]['y'])):.3f} away, at ({parts[other]['x']:.3f}, {parts[other]['y']:.3f})")
	ends = {end for item in figures["midpoints"].values() for end in item["between"]}
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values()) | ends | {DISPLAY}
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	if len(set(GI.values())) != len(GI):
		raise ValueError("two G.I. emitters share a position")
	return {"figures": figures, "positions": positions, "reflectors": aimed_lamps.measure(REFLECTOR_SEED, root)}


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position["status"], "source_refs": list(position["sources"])}}


def _spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	return {"status": "validated", "placements": placements}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN``, the G.I. relay and the small display."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text'].rstrip('.')}." for index, (_, name) in enumerate(places, start=1)]
		physical = device["physical"]
		physical["notes"] = " ".join(part for part in (physical.get("notes", ""), what, *texts) if part)
		refs = [ref for _, name in places for ref in positions[name]["sources"]]
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + refs))
	relay = devices["pinmame.output.gi", 0]
	objects = table_objects(load_json(ROOT / SPATIAL_SEED))
	emitters = {number: positions[name] for number, name in GI.items()}
	for number, name in REFLECTORS.items():
		item = measured["figures"]["reflectors"][name]
		x, y = measured["reflectors"]["lamps"][name.removeprefix("reflector-")]["place"]
		emitters[number] = {"x": x, "y": y, "status": "validated", "sources": [_table(item["object"])[0], MANUAL_SOURCE, REGISTER_SOURCE] if (x, y) == objects[item["object"]] else [MANUAL_SOURCE]}
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", emitters[number]) for number in sorted(emitters)])
	drawing = ", ".join(f"{measured['figures']['reflectors'][name]['offset']:.3f} (emitter {number})" for number, name in REFLECTORS.items())
	relay["physical"]["notes"] = " ".join([
		relay["physical"]["notes"],
		"Placements: the 26 bulbs on the playfield. The wiring drawing prints a circuit letter on each socket: emitters 1-9 are on circuit B, 10-15 on circuit Y, 16-18 on circuit G and 19-26 on circuit V. "
		"Emitters 1-7, 10-25 stand in holes that the bare board and the drill drawing show at the same places. Emitters 8, 9 and 26 are the bulbs in the three reflectors above the playfield; "
		f"the location drawing shows them {drawing} from the lights of the VPW table.",
	])
	aimed_lamps.apply(relay, REFLECTOR_SEED)
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for item in relay["spatial"]["placements"] for ref in item["provenance"]["source_refs"]]))
	display = definition["displays"][1]
	# The core and the manual say what the display is and that it sits on the sign, the photographs where the sign stands.
	refs = list(dict.fromkeys(display["provenance"]["source_refs"] + positions[DISPLAY]["sources"]))
	display["spatial"] = _spatial([placement(f"{display['id']}.display", "display", {**positions[DISPLAY], "sources": refs})])
	display["provenance"]["source_refs"] = refs


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	entry = lambda path: {"path": path, "sha256": sha256(root / path)}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "drawn", "midpoints", "reflectors", "circuits")},
		**{kind: {name: {"locator": seed[kind][name]["locator"], "image": seed[kind][name]["image"], **figure} for name, figure in figures[kind].items()} for kind in ("along", "insets")},
		"cameras": {
			"seed": entry(CAMERA_SEED), "limit": views["limit"], "pixel_limit": views["pixel_limit"], "read_by": views["read_by"],
			"photos": {key: {"locator": views["photos"][key]["locator"], "image": views["photos"][key]["image"], **value} for key, value in figures["photographed"]["photos"].items()},
			**{key: figures["photographed"][key] for key in ("parts", "lenses", "moves")},
			"method": "Every photograph is solved again with every lens that its own controls allow. mixed takes every mixture of the two readers' reads and decides; worst moves all reads at once in the worst directions and is only stated.",
		},
		"aimed_lamps": {"seed": entry(REFLECTOR_SEED), **measured["reflectors"]},
	}


def _pictures(root: Path) -> dict[str, dict[str, Any]]:
	"""Every picture that a seed here names."""
	seed, views, aimed = (load_json(root / path) for path in (REGISTER_SEED, CAMERA_SEED, REFLECTOR_SEED))
	return {name: item["image"] for group in (seed["pages"], seed["along"], seed["insets"], views["photos"], aimed["photos"]) for name, item in group.items()}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the tables against the retained files whose root is configured."""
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
	photo = lambda image: f"{image['path'].rsplit('/', 1)[1]} SHA-256 {image['sha256']}"
	common = {"kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2027-01-01T00:00:00Z"}
	retained = f"Retained under external:pinmame-review-artifacts/{directory}, whose sources.json gives the page of each: "
	return [
		{"id": BOARD_SOURCE, **common, "uri": "https://pinside.com/pinball/market/classifieds/archive/213025", "locator": f"Photograph of the underside of an unused bare playfield with every hole, slot and insert, market ad 213025. {retained}{photo(seed['pages']['underside']['image'])}."},
		{"id": CAMERA_SOURCE, **common, "uri": "https://pinside.com/pinball/forum/topic/roller-coaster-tycoon-owners-club-all-are-welcome", "locator": f"Photographs of machines in the owners' topic (posts 6924720, 8605183 and 8686297) and in market ads 198563, 214886, 216872 and 222963 (https://pinside.com/pinball/market/classifieds/archive/<number>), for the lamps on the back panel and the small display. {retained}" + "; ".join(photo(item["image"]) for item in views["photos"].values()) + "."},
		aimed_lamps.source(REFLECTOR_SEED, root),
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2027-01-01 register of the playfield: a scan of the bare board, the underside of an unused board, the drill drawing on PDF 125, the G.I. wiring drawing on PDF 123, the location drawing on PDF 31 and 33 and the drawing of the parts below the board on PDF 84, compared with the objects of both tables in {SPATIAL_SEED}. {seed['read_by']['method']}"},
	]

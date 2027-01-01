"""Placements of Sega Independence Day (1996) measured on the table's redraw of the board, on photographs and on the manual's drawings.

``independence-day-1996-register.json`` holds the pages of a playfield register (``playfield_register.py``): the playfield picture of the
retained table, which shows every routed hole, photographs of both faces of one used playfield without its parts, the undersides of two
complete machines, the fronts of two machines without their aprons, and five drawings of the manual. The ``-spatial.json`` seed beside
it holds the objects of the retained table they are compared with. ``-cameras.json`` holds four photographs that look into the alien
head, for the lamp behind its eyes, and ``-camera-stability.json`` the recorded figures of that measurement.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on one page and finds it on others.
``confirmed`` keeps the coordinate of a table object that a drawing or a photograph puts at the same place. ``along`` places the parts
of the trough's side view between the two ends of its slot, ``insets`` carries a part from an assembly's own view to a drawing of the
whole playfield, and ``drawn`` holds the two parts that one drawing alone shows.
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
SPATIAL_SEED = "tools/seeds/sega/independence-day-1996-spatial.json"
REGISTER_SEED = "tools/seeds/sega/independence-day-1996-register.json"
CAMERA_SEED = "tools/seeds/sega/independence-day-1996-cameras.json"
STABILITY_SEED = "tools/seeds/sega/independence-day-1996-camera-stability.json"
DRIVER = "id4"

MANUAL_SOURCE = "manual.sega.independence-day.1996"
TABLE_SOURCE = "vpx-table.independence-day-2-0"
BOARD_SOURCE = "photos.independence-day.boards"
REGISTER_SOURCE = "register.independence-day.2027-01-01"

PAGES = {
	"board": "the table's redraw of the board", "top": "the photograph of a bare used playfield", "bare-under": "the photograph of the bare playfield's underside",
	"under-a": "a photograph of the underside (ad 204175)", "under-b": "a photograph of another machine's underside (ad for-sale-independence-day-23)",
	"front-a": "a photograph of a machine without its apron (post 7052249)", "front-b": "a photograph of another machine without its apron (post 7067334)",
	"under": "the drawing of the underside (PDF 98)", "map": "the switch location map (PDF 7)", "flash-map": "the flash lamp location map (PDF 36)",
	"parts-below": "the drawing of the major assemblies (PDF 86)", "ramps": "the drawing of the ramps and troughs below the playfield (PDF 87)",
}
PAGE_SOURCES = {"board": TABLE_SOURCE, **{page: BOARD_SOURCE for page in ("top", "bare-under", "under-a", "under-b", "front-a", "front-b")}}
ONE_DRAWING = wiring.ONE_DRAWING
# The two halves of the alien head in the table; the lamp behind the eyes stands between them.
HEAD_HALVES = ("LeftHeadPrim", "RightHeadPrim")
# An assembly's view has to fit the drawing of the whole playfield this closely, in parts of the playfield.
INSET_FIT = 0.005

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
KICKER = "The place is the opto at the end of the trough, over which the up-kicker lifts the ball."
CONTACTS = "The two contacts are the holes behind the slingshot's rubber, the rear one first."
SLING = "The place is the slot of the kicker arm."
INSERT = "The place is the middle of its insert."
SLOT = "The place is the slot of the switch's wire in the lane."
GATE = "The place is the wire gate across the ramp, which moves the switch."
EOS = "The place is the contact pair on the flipper assembly below the board."
SHOOTER = "The place is the switch's slot at the ball's rest in the shooter lane."
TARGET = "The place is the target's face."
VUK = "The place is the up-kicker's opening in the board."
HEAD = "The place is the alien head's opening in the board."
BLADE = "The place is the blade of the switch below the board."
CONTROL_GATE = "The place is the coil bracket under the top arch; the gate that it opens hangs in the arch above it, 0.02 to the front."
HOLE = "The place is the hole of the lamp in the board."
DOME = "The dome stands on the plastic ramp, above the playfield."
SHIP = "The lamp on the back panel, under the alien ship, is placed at the tip of its bulb; the table models no lamp there."
EYE = "The bulb lies on its side under the alien's eye in the artwork, one of three that light one insert; the place is the glass."

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	**{("switch", 10 + number): ("sensor", [("", f"trough-{number}")], TROUGH) for number in range(1, 5)},
	("switch", 15): ("sensor", [("", "trough-opto")], KICKER),
	("switch", 16): ("sensor", [("", "shooter-lane")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"slot-{address}")], SLOT) for address in (9, 30, 31, 32, 37, 38, 39, 40, 57, 58, 60, 61)},
	**{("switch", address): ("sensor", [("", f"gate-{address}")], GATE) for address in range(18, 24)},
	**{("switch", address): ("sensor", [("", f"target-{address}")], TARGET) for address in (24, 25, 27, 28, 29, 33, 34, 35, 36, 47, 48)},
	**{("switch", address): ("sensor", [("", f"switch-{address}")], BLADE) for address in (41, 43, 45, 46)},
	("switch", 42): ("sensor", [("", "head-opto")], "The place is halfway between the openings of the transmitter and the receiver, on either side of the alien head's front."),
	("switch", 44): ("sensor", [("", "super-vuk")], VUK),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 52): ("sensor", [("", "switch-52")], "The place is the microswitch on the alien motor base, deep below the board."),
	("switch", 59): ("sensor", [(".1", "left-sling-rear"), (".2", "left-sling-front")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-rear"), (".2", "right-sling-front")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-opto")], KICKER),
	("solenoid", 2): ("effect", [("", "shooter-lane")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "super-vuk")], VUK),
	("solenoid", 6): ("emitter", [(".1", "flash-6-rear"), (".2", "flash-6-front")], f"{HOLE} The rear one comes first."),
	("solenoid", 7): ("emitter", [(".1", "flash-7-front"), (".2", "dome-7")], "The first place is the hole of the lamp in the board at the left side, the second the dome on the right ramp's exit end, above the playfield."),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 12): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 13): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 14): ("effect", [("", "upper-flipper")], FLIPPER),
	("solenoid", 17): ("effect", [("", "lock-ball-coil")], "The place is the coil above the trough, under the apron."),
	("solenoid", 19): ("effect", [("", "left-gate")], CONTROL_GATE),
	("solenoid", 20): ("effect", [("", "right-gate")], CONTROL_GATE),
	("solenoid", 23): ("emitter", [("", "flash-23")], HOLE),
	("solenoid", 25): ("emitter", [("", "flash-25")], HOLE),
	("solenoid", 26): ("emitter", [("", "dome-26")], DOME),
	("solenoid", 27): ("emitter", [("", "flash-27")], HOLE),
	("solenoid", 28): ("emitter", [(".1", "flash-28"), (".2", "flash-28-ship")], f"The first place is the hole of the lamp behind the turbo bumpers, the second the lamp under the ship. {SHIP}"),
	("solenoid", 29): ("emitter", [(".1", "flash-29-rear"), (".2", "flash-29-front"), (".3", "flash-29-ship")], f"The first two places are the lamps among the turbo bumpers, a hole and an insert, the third is the lamp under the ship. {SHIP}"),
	("solenoid", 30): ("emitter", [("", "flash-30")], INSERT),
	("solenoid", 31): ("emitter", [("", "dome-31")], DOME),
	("solenoid", 32): ("emitter", [("", "flash-32")], "The place is the middle of its window in the artwork; the drawing of the underside puts the socket of the bulb, which lies on its side, 0.03 to the front left of it."),
	("solenoid", 34): ("effect", [("", "head")], f"{HEAD} The servo motor and its two shafts stand in it."),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(1, 40), *range(41, 49), 52, 53, 54, 58, 62, 65)},
	**{("lamp", address): ("emitter", [("", f"l{address}")], EYE) for address in (55, 56, 59, 60, 61)},
	("lamp", 63): ("emitter", [("", "l63")], f"{EYE} The drawing of the underside draws it 0.03 to the right of there; both machines have it beside lamp 56."),
	("lamp", 49): ("emitter", [("", "bumper-left")], BUMPER),
	("lamp", 50): ("emitter", [("", "bumper-bottom")], BUMPER),
	("lamp", 51): ("emitter", [("", "bumper-right")], BUMPER),
	("lamp", 57): ("emitter", [("", "eyes")], "The place is the bulb between the two halves of the alien head, above the playfield."),
}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the line between its two ends on photographs of the board.

	The side view gives how far along that line a part stands. Each end has to lie within the seed's limit of the same end on the
	underside drawing, and every part within the limit of its place on the page that ``check`` names.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		located, offsets = [], []
		for end in item["ends"]:
			point, enclosed = wiring.locate(seed, objects, end["page"], end["read"])
			offsets.append(round(math.dist(point, wiring.locate(seed, objects, item["drawn_page"], end["drawn"])[0]), 4))
			if not enclosed or offsets[-1] > seed["limit"]:
				raise ValueError(f"{assembly}: its end {end['read']} lies {offsets[-1]} from the drawn one or outside the controls")
			located.append(point)
		first, last = item["side_ends"]
		places = {}
		for name, pixel in item["parts"].items():
			share = (pixel - first) / (last - first)
			if not 0 < share < 1:
				raise ValueError(f"{name}: it lies beyond the assembly")
			point = tuple(a + share * (b - a) for a, b in zip(*located))
			check = item["check"][name]
			shown, enclosed = wiring.locate(seed, objects, check["page"], check["read"])
			offset = round(math.dist(point, shown), 4)
			if not enclosed or offset > seed["limit"]:
				raise ValueError(f"{name}: {check['page']} shows it elsewhere ({offset})")
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3), "check": {"page": check["page"], "offset": offset}}
		result[assembly] = {"ends": [{"page": end["page"], "read": end["read"], "drawn_offset": offset} for end, offset in zip(item["ends"], offsets)], "places": places}
	return result


def insets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Carry a part from an assembly's own view to a page that shows the whole playfield with the same assembly.

	A similarity through three or more shared points does it; ``mirrored`` is for a view from the other side. Both are pages of one
	manual, so they count as one drawing. ``seen`` names a photograph that has to show the part within the seed's limit, ``agrees``
	another page of the manual, and ``hangs`` a photograph whose offset is only stated, because the part hangs far below the board.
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
		for kind in ("seen", "agrees", "hangs"):
			if kind in item:
				shown, enclosed = wiring.locate(seed, objects, item[kind]["page"], item[kind]["read"])
				result[name][kind] = {"page": item[kind]["page"], "offset": round(math.dist(point, shown), 4)}
				if kind != "hangs" and (not enclosed or result[name][kind]["offset"] > seed["limit"]):
					raise ValueError(f"{name}: {item[kind]['page']} shows it elsewhere")
		if "seen" in item and not seed["pages"][item["seen"]["page"]].get("photograph"):
			raise ValueError(f"{name}: only a photograph can check the manual")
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
	"""Compute the stability seed: where the lamp in the head stands, and how far it moves with every lens the controls allow and both readers."""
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


def raised(root: Path, objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The lamp in the alien head, with the middle between the table's two head halves as its second source."""
	seed, figures = load_json(root / CAMERA_SEED), load_json(root / STABILITY_SEED)
	if figures["camera_seed_sha256"] != sha256(root / CAMERA_SEED):
		raise ValueError("the recorded camera figures belong to another camera seed")
	result = {}
	for name, part in seed["parts"].items():
		place, moves = figures["located"]["parts"][name], figures["stability"][name]
		middle = tuple(sum(objects[half][axis] for half in HEAD_HALVES) / 2 for axis in (0, 1))
		offset = round(math.dist((place["x"], place["y"]), middle), 4)
		if moves["mixed"] > seed["limit"] or offset > seed["limit"]:
			raise ValueError(f"{name}: it moves {moves['mixed']} with the lens and the reads, or the head stands {offset} away")
		result[name] = {"x": place["x"], "y": place["y"], "height": place["height"], "photographs": sorted(part["reads"]), "mixed": moves["mixed"], "worst": moves["worst"], "head_offset": offset}
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	between = {name: {"x": round(sum(pages["positions"][end]["x"] for end in ends) / 2, 4), "y": round(sum(pages["positions"][end]["y"] for end in ends) / 2, 4), "between": ends} for name, ends in seed["midpoints"].items()}
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "midpoints": between, "along": along(seed, objects),
		"insets": insets(seed, objects), "drawn": drawn(seed, objects, pages["pages"]), "raised": raised(root, objects),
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
	for name, item in figures["midpoints"].items():
		ends = [figures["positions"][end] for end in item["between"]]
		add(name, item, [ref for end in item["between"] for ref in positions[end]["sources"] if ref != REGISTER_SOURCE], f"between ({ends[0]['x']}, {ends[0]['y']}) and ({ends[1]['x']}, {ends[1]['y']}), both measured on {PAGES['board']} and on {PAGES['top']}")
	trough = figures["along"]["trough"]
	slot = " and ".join(f"{end['drawn_offset']:.3f}" for end in trough["ends"])
	for name, item in trough["places"].items():
		add(name, item, [MANUAL_SOURCE, BOARD_SOURCE], f"{item['share']:.2f} of the way from the left end of the trough's slot, measured on {PAGES['bare-under']}, to the wall at the trough's right end, measured on {PAGES['under-a']}, as the assembly's side view (PDF 69) draws it; {PAGES['under']} puts these ends {slot} away, and {PAGES['map']} the part {item['check']['offset']:.3f} away")
	for name, item in figures["insets"].items():
		page = seed["insets"][name]["pdf_page"]
		text = f"carried from the assembly's own view (PDF {page}) to {PAGES[item['page']]}, which it fits within {item['view_off']:.3f}"
		sources = [MANUAL_SOURCE]
		if "agrees" in item:
			text += f"; the half-circle at the end of that map's arrow lies {item['agrees']['offset']:.3f} away"
		if "seen" in item:
			text += f"; {PAGES[item['seen']['page']]} puts it {item['seen']['offset']:.3f} away"
			sources.append(BOARD_SOURCE)
		else:
			text += f"; {ONE_DRAWING}"
		if "hangs" in item:
			text += f". {PAGES[item['hangs']['page']].capitalize()} shows it {item['hangs']['offset']:.3f} away, farther to the rear, as it must for a part that hangs far below the board; that proves nothing more exact"
			sources.append(BOARD_SOURCE)
		add(name, item, sources, text)
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}, which draws {item['part']}; {ONE_DRAWING}. {item['reason']}")
	for name, item in figures["raised"].items():
		text = f"where the lines of sight of {len(item['photographs'])} photographs of one machine meet, {item['height']:.0f} table units above the board; every mixture of two readers' points and of the lenses that the controls allow stays within {item['mixed']:.3f}, all errors at once in the worst directions within {item['worst']:.3f}; the middle between the table's two head halves lies {item['head_offset']:.3f} away"
		add(name, item, [BOARD_SOURCE, TABLE_SOURCE], text)
	ends = {end for item in figures["midpoints"].values() for end in item["between"]}
	emitters = gi_emitters(figures["positions"])
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(emitters) | ends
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
	"""Put the measured placements and a sentence on each into the devices of ``PLAN``, the G.I. relay."""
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
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in enumerate(emitters, start=1)])
	largest = max(check["offset"] for name in emitters for check in measured["figures"]["positions"][name]["checks"])
	relay["physical"]["notes"] += (
		f" Placements: the {len(emitters)} sockets on the playfield, numbered from the rear to the front. Each is a hole of the board in which {PAGES['under']} draws a socket, "
		f"except the four at the two three-target banks, which stand in the banks' openings; the other pages put them up to {largest:.3f} away. No source says which socket is on which of the three circuits, and one relay switches them all."
	)
	_add_refs(relay, [ref for name in emitters for ref in positions[name]["sources"]])


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "midpoints", "drawn", "raised")},
		**{kind: {name: {"locator": seed[kind][name]["locator"], "image": seed[kind][name]["image"], **figure} for name, figure in figures[kind].items()} for kind in ("along", "insets")},
		"gi_emitters": {str(number): name for number, name in enumerate(gi_emitters(figures["positions"]), start=1)},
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
			"uri": "https://pinside.com/pinball/machine/independence-day",
			"locator": f"Photographs of playfields from Pinside's market ads and the game's club topic. Retained under external:pinmame-review-artifacts/{directory}, whose sources.json gives the page of each: {photos}.",
		},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2027-01-01 register of the playfield: the table's redraw of the board, photographs of both faces of a bare playfield, of two undersides and of two fronts, the drawings on PDF 7, 36, 86, 87 and 98 and the assembly views on PDF 69, 70, 71, 76 and 81, compared with the objects of the table in {SPATIAL_SEED}; {CAMERA_SEED} holds the four photographs for the lamp in the alien head. {seed['read_by']['method']}"},
	]

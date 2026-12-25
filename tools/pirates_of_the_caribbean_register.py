"""Placements of Stern Pirates of the Caribbean (2006) measured on the board, the manual's drawings and photographs.

The retained table has no G.I. sockets of its own, puts all five trough switches on one kicker, and draws the ship, its motor, its limit
switches and its relay as one object. ``pirates-of-the-caribbean-2006-register.json`` holds the pages of a playfield register
(``playfield_register.py``): the table's picture of the drilled playfield, the manual's drawings of the playfield from above and from
below, and a photograph of the underside of one offered machine. ``pirates-of-the-caribbean-2006-cameras.json`` holds photographs of
four machines (``photo_cameras.py``) for the parts on the back panel and above the board.

``PLAN`` names the measured position of every device placed here. Each position comes from a check that can fail:
``positions`` measures a part on one page and finds it again on a page of other art; ``confirmed`` keeps the coordinate of a table
object that a drawing puts at the same place; ``panel`` compares the drawing's places along the back panel with the photographs;
``raised`` compares the places that photographs of two machines give, each with its own cameras, for the part that holds a lamp, and
``lamps`` goes from there to the lamp and adds the lamp's own play to the camera's uncertainty; and ``trough`` puts the balls into the
slot of the board and compares them with the drawing of the underside and with the side view of the trough. ``SHARED`` gives a coil the
validated place of the switch whose ball it moves.

``stability`` tries every lens a photograph's controls allow and both readers' reads, and refuses a part whose ``mixed`` figure, which
takes every mixture of the two sets of reads, goes beyond the limit. ``worst``, which moves all reads at once by the difference between
the readers, is stricter; the report gives both and names the parts that pass only the first.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
import os
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = "tools/seeds/stern/pirates-of-the-caribbean-2006-register.json"
CAMERA_SEED = "tools/seeds/stern/pirates-of-the-caribbean-2006-cameras.json"
MANIFEST_KEY = "potc_600af"
MANUAL = "manual.stern.pirates-of-the-caribbean.2006"
TABLE = "vpx-table.potc-stern-2006"
REGISTER_SOURCE = "register.potc.2026-12-25"
PHOTO_SOURCE = "photos.potc.2026-12-25"

PAGES = {
	"board": "the table's picture of the drilled playfield", "plan": "the playfield drawing of the switch location page (PDF 7)", "wiring": "the drawing of the underside on the G.I. page (PDF 123)",
	"underside": "the terminal strip page's drawing of the underside (PDF 126)", "underside-photo": "a photograph of the underside of one offered machine",
}
PAGE_SOURCE = {"board": TABLE, "underside-photo": PHOTO_SOURCE}

BUMPER = (
	"The manual names the three pop bumpers LEFT, RIGHT and BOTTOM on its switch chart (30, 31, 32), on its coil chart (9, 10, 11) and on its pop bumper page (PDF 95), and the ROM's switch and coil tests name them the "
	"same way. The coil location drawing puts 9 at the left, 10 at the right and 11 at the bumper nearest the player. The retained script pulses 30 from its Bumper1, which stands at the bottom, 31 from Bumper2 at the "
	"left and 32 from Bumper3 at the right; that is a defect of the table, so the places follow the factory naming."
)
BUMPER_SWITCH = BUMPER + " The place is the bumper's centre; the switch is the stack switch 180-5015-04 on its bracket below the board, which the skirt works."
SLING = "The slingshot has two blade switches (PDF 94, \"{side} SW. {number} (QTY. 2)\"). The first place is the front one, the second the rear one, each at its slot in the playfield."
EOS = "The end-of-stroke contact sits on the flipper assembly below the board; the place is the flipper's shaft."
TROUGH = "The place is the centre of the ball that rests at this switch. The lowest ball lies against the end of the trough's slot in the board, and the others follow one ball diameter apart."
VUK = "The place is the ball at the up-kicker, which both opto pairs of the trough's lower end watch, 22 above 21, and which coil Q1 lifts."
FRAME = "The place is the middle of the ship's motor frame, taken between the holes of its screws. The frame hangs below the playfield under the ship and carries the gear motor and both limit switches (PDF 104-105); no single point on it is claimed for this part."
SHIP = "The coil sits in the hull and works the sails (PDF 106), so the place is the ship itself, the middle of its outline."
PANEL = "The socket is on the back panel behind the playfield, so the place is its position along the panel at the rear edge."
DOME = "The place is the bulb's hole in the playfield."
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 18): ("sensor", [("", "trough-4")], TROUGH),
	("switch", 19): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 20): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 21): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 22): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 26): ("sensor", [("", "left-sling-front"), (".2", "left-sling-rear")], SLING.format(side="LEFT", number=26)),
	("switch", 27): ("sensor", [("", "right-sling-front"), (".2", "right-sling-rear")], SLING.format(side="RIGHT", number=27)),
	("switch", 30): ("sensor", [("", "bumper-left")], BUMPER_SWITCH),
	("switch", 31): ("sensor", [("", "bumper-right")], BUMPER_SWITCH),
	("switch", 32): ("sensor", [("", "bumper-bottom")], BUMPER_SWITCH),
	("switch", 62): ("sensor", [("", "ship-frame")], FRAME),
	("switch", 63): ("sensor", [("", "ship-frame")], FRAME),
	("switch", 81): ("sensor", [("", "right-flipper")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], VUK),
	("solenoid", 4): ("effect", [("", "chest-lid")], "The place is the lid's rear edge, where it is hinged; the coil pulls it from below through a link (PDF 100-101)."),
	("solenoid", 5): ("effect", [("", "ship")], SHIP),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 15): ("effect", [("", "left-flipper")], "The place is the flipper's shaft."),
	("solenoid", 16): ("effect", [("", "right-flipper")], "The place is the flipper's shaft."),
	("solenoid", 21): ("effect", [("", "ship-frame")], FRAME),
	("solenoid", 22): ("emitter", [(".1", "flash-22-playfield"), (".2", "flash-22-panel")], "Placement 1 is the bulb under the playfield, placement 2 the one on the back panel."),
	("solenoid", 25): ("effect", [("", "left-slingshot")], "The place is the slot the coil's arm strikes through."),
	("solenoid", 26): ("effect", [("", "right-slingshot")], "The place is the slot the coil's arm strikes through."),
	("solenoid", 27): ("effect", [("", "ship-relay")], "The place is the relay board below the playfield, which acts on nothing but the ship motor's supply."),
	("solenoid", 28): ("effect", [("", "ship")], SHIP),
	("solenoid", 30): ("emitter", [(".1", "flash-30-left"), (".2", "flash-30-right"), (".3", "flash-30-panel")], "Placements 1 and 2 are the bulbs under the playfield, placement 3 the one on the back panel."),
	("solenoid", 31): ("emitter", [("", "flash-31")], DOME),
	("solenoid", 32): ("emitter", [("", "flash-32")], DOME),
	("lamp", 27): ("emitter", [(".1", "bumper-left"), (".2", "bumper-right"), (".3", "bumper-bottom")], "One LED module 112-5024-08 in the cap of each pop bumper, left, right and bottom (PDF 95)."),
	**{("lamp", lamp): ("emitter", [("", f"lamp-{lamp}")], PANEL) for lamp in (*range(33, 40), 78, 79, 80)},
}
# Coil -> the switch whose validated place it takes, and why.
SHARED: dict[int, tuple[int, str]] = {
	2: (23, "The autoplunger strikes the ball that rests on shooter-lane switch 23, so the place is that switch."),
	18: (56, "The place is the eject hole the coil clears."),
}
# Emitter number -> position, by the G.I. circuits of PDF 123: circuit 1 holds 1-13, circuit 2 holds 14-26, circuit 3 holds 27-39 and circuit 4 holds 40-55.
GI = dict(enumerate([
	*(f"socket-b{n}" for n in range(1, 12)), "spot-ship-left", "spot-ship-right",
	*(f"socket-y{n}" for n in range(1, 13)), "spot-chest",
	*(f"panel-gi-{n}" for n in range(1, 11)), "hood-left", "hood-right", "ramp-screw",
	*(f"socket-v{n}" for n in range(1, 17)),
], start=1))
GI_CIRCUITS = {1: (1, 13), 2: (14, 26), 3: (27, 39), 4: (40, 55)}
# Lamps that can be turned on their brackets and whose direction no second reader could confirm: their places stay observed.
AIMED = ("spot-ship-left", "spot-ship-right")
# The test of the cameras' uncertainty that a raised lamp has to pass to be validated: "worst", the stricter one, or "mixed".
DECIDING_MEASURE = "worst"
RAISED = ("hood-left", "hood-right", "ramp-screw", "spot-chest", "spot-ship-left", "spot-ship-right")
HOLDERS = {
	"hood-left": "the front screw of the left blue hood", "hood-right": "the front screw of the right blue hood", "ramp-screw": "the rear screw of the narrow island at the ramp's right",
	**{name: "the plate at the reflector's neck" for name in ("spot-chest", "spot-ship-left", "spot-ship-right")},
}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Put the resting balls into the slot of the board above the trough, and compare them with two of the manual's drawings.

	The lowest ball rests against the slot's end over the up-kicker. The drawing of the underside has to put the box around the up-kicker there,
	and the side view has to put the rollers of the other three switches where the next three balls lie, one diameter apart.
	"""
	item, (width, height) = seed["trough"], seed["bounds"]
	(ax, ay), (bx, by) = (wiring.locate(seed, objects, item["slot_page"], name)[0] for name in item["ends"])
	reach, diameter = math.hypot((bx - ax) * width, (by - ay) * height), 2 * item["ball_radius"]
	step = ((ax - bx) * diameter / reach, (ay - by) * diameter / reach)

	def ball(count: float) -> tuple[float, float]:
		return bx + step[0] * (count + 0.5), by + step[1] * (count + 0.5)

	box, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
	offset = math.dist(ball(0), box)
	if not enclosed or offset > item["limit"]:
		raise ValueError(f"trough-up-kicker: the drawing puts the box around it {offset:.4f} away")
	found = {"trough-up-kicker": {"x": round(ball(0)[0], 3), "y": round(ball(0)[1], 3), "offset": round(offset, 4)}}
	view = item["side_view"]
	rollers = [view["rollers"][name] for name in ("trough-2", "trough-3", "trough-4")]
	spacing = math.dist(rollers[0], rollers[2]) / 2
	for index, name in enumerate(("trough-2", "trough-3", "trough-4"), start=1):
		distance = math.dist(view["up_kicker"], view["rollers"][name]) / spacing
		offset = math.dist(ball(index), ball(distance))
		if offset > item["limit"] or not ax < ball(index)[0] < bx:
			raise ValueError(f"{name}: the side view puts its roller {offset:.4f} from the resting ball")
		found[name] = {"x": round(ball(index)[0], 3), "y": round(ball(index)[1], 3), "balls_from_the_up_kicker": round(distance, 2), "offset": round(offset, 4)}
	return found


def panel(seed: dict[str, Any], objects: dict[str, tuple[float, float]], parts: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Compare the drawing's place of each part along the back panel with the photographs', and their order."""
	item, found = seed["panel"], {}
	for name, read in item["parts"].items():
		(x, _), _ = wiring.locate(seed, objects, item["page"], read)
		seen = parts[name]
		difference = abs(x - seen["x"])
		if difference > min(item["limit"], seed["limit"]):
			raise ValueError(f"{name}: the photographs put it {difference:.4f} further along the panel")
		found[name] = {"x": round(x, 3), "y": 0.0, "page": item["page"], "photographs_x": seen["x"], "photographs_y": seen["located_y"], "difference": round(difference, 4)}
	for row in ([f"panel-gi-{n}" for n in range(1, 11)], [f"lamp-{n}" for n in range(33, 40)], [f"lamp-{n}" for n in range(78, 81)], ["flash-22-panel", "flash-30-panel"]):
		for axis in ("x", "photographs_x"):
			if [found[name][axis] for name in row] != sorted(found[name][axis] for name in row):
				raise ValueError(f"{row[0]}: the drawing and the photographs order the panel's parts differently")
	return found


@functools.lru_cache(maxsize=2)
def _stability(text: str) -> str:
	views, sight = json.loads(text)
	for photo in views["photos"].values():
		# Every photograph gets its own lens here: that two pictures of one machine share one is not proven.
		photo.pop("camera", None)
	return json.dumps([photo_camera_stability.evaluate(views, sight, lens_range="controls"), photo_camera_stability.lens_ranges(views, sight)])


def stability(seed: dict[str, Any], views: dict[str, Any], sight: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""How far every part moves with the lens and the reads; along the panel for a part that stands on it."""
	found, _ = json.loads(_stability(json.dumps([views, sight], sort_keys=True)))
	result = {}
	for name, item in found.items():
		along = "worst_along" in item
		limit = seed["panel"]["limit"] if along else views["limit"]
		if item["mixed_along" if along else "mixed"] > limit or item.get("apart_mixed", 0.0) > limit:
			raise ValueError(f"{name}: another lens or other reads move it by {item}")
		result[name] = {**item, "limit": limit}
	return result


def strict_failures(stability_figures: dict[str, dict[str, Any]]) -> list[str]:
	"""The parts that keep their places only on ``mixed``: the stricter ``worst`` goes beyond the limit."""
	return sorted(name for name, item in stability_figures.items() if max(item["worst_along" if "worst_along" in item else "worst"] + item.get("lamp_allowance", 0.0), item.get("apart_worst", 0.0)) > item["limit"])


def held(figures: dict[str, Any]) -> dict[str, str]:
	"""The raised lamps whose places stay observed, each with the reason."""
	loose = {name.removesuffix("-2") for name in strict_failures(figures["stability"])} if DECIDING_MEASURE == "worst" else set()
	reasons = {name: "the lamp can be turned on its bracket, and no second reader could make out which way its reflector points" for name in AIMED}
	return {**reasons, **{name: "the place passes only the less strict of the two tests of the cameras' uncertainty" for name in RAISED if name in loose}}


def held_figures(figures: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""What decides each held lamp: the holder's place on both machines, and both tests with the lamp's play counted in."""
	parts, found = figures["photographs"], {}
	for name, reason in held(figures).items():
		own, other = figures["stability"][name], figures["stability"][f"{name}-2"]
		found[name] = {
			"reason": reason, "holder": HOLDERS[name], "limit": own["limit"],
			"holder_places": [{"photographs": parts[key]["photos"], "x": parts[key]["x"], "y": parts[key]["y"]} for key in (name, f"{name}-2")], "holders_apart": parts[f"{name}-2"]["offset"],
			"stricter": {"one_machine": round(own["worst"] + own["lamp_allowance"], 4), "between_machines": other["apart_worst"]},
			"less_strict": {"one_machine": round(own["mixed"] + own["lamp_allowance"], 4), "between_machines": other["apart_mixed"]},
		}
	return found


def lamps(seed: dict[str, Any], stability_figures: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""The way from the measured holder of each raised lamp to the lamp, in playfield units.

	The camera's own uncertainty and the lamp's play around that place have to stay within the limit together. The hoods' light holes have to
	stand where the drawing puts the lamps.
	"""
	item, found = seed["lamp_offsets"], {}
	width, length = item["playfield_inches"]
	fractions = {name: [(front - light) / (front - rear) for front, light, rear in reads] for name, reads in item["hood_holes"].items() if name != "what"}
	every = [value for values in fractions.values() for value in values]
	if max(every) - min(every) > 0.03:
		raise ValueError(f"the bare ramp and the drawing put the hoods' lamps at different places: {fractions}")
	middle = item["hood_length"] * sum(every) / len(every)
	if set(item["parts"]) != set(RAISED):
		raise ValueError("a raised lamp has no offset from its holder")
	for name, part in item["parts"].items():
		if name.startswith("hood") and abs(-part["shift"][1] - middle) > 0.05:
			raise ValueError(f"{name}: the hole is {middle:.2f} inches from the front screw")
		allowance = math.hypot(part["allowance"][0] / width, part["allowance"][1] / length)
		figures = stability_figures[name]
		if figures["mixed"] + allowance > figures["limit"]:
			raise ValueError(f"{name}: the lamp can stand {figures['mixed'] + allowance:.4f} from its place")
		figures["lamp_allowance"] = round(allowance, 4)
		found[name] = {"dx": round(part["shift"][0] / width, 4), "dy": round(part["shift"][1] / length, 4), "allowance": round(allowance, 4), "basis": part["basis"]}
	return found


def lenses(views: dict[str, Any], sight: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The focal lengths each photograph's own controls allow, in lengths of its long side."""
	return json.loads(_stability(json.dumps([views, sight], sort_keys=True)))[1]


def measure(objects: dict[str, tuple[float, float]], root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails.

	``objects`` are the places of the retained table's objects under the placement IDs of the devices they stand for.
	"""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	if not all(settled.values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked)}")
	sight = {**objects, **{name: tuple(point) for name, point in views["artwork"].items()}}
	seen = cameras.evaluate(views, sight)
	parts = seen["parts"]
	figures = {
		"pages": pages["pages"], "cameras": seen["photos"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "photographs": parts,
		"stability": stability(seed, views, sight), "lenses": lenses(views, sight), "panel": panel(seed, objects, parts), "trough": trough(seed, objects),
	}
	figures["lamp_offsets"] = lamps(seed, figures["stability"])
	kept_back = held(figures)
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([PAGE_SOURCE.get(page, MANUAL) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"x": round(item["x"], 6), "y": round(item["y"], 6), "sources": sources, "text": text}

	def checked(item: dict[str, Any]) -> str:
		return "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])

	for name, item in figures["positions"].items():
		if not item["enclosed"] and seed["pages"][item["page"]].get("frame") != "table":
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		add(name, item, [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checked(item)}")
	for name, item in figures["confirmed"].items():
		add(name, item, [check["page"] for check in item["checks"]], f"the centre of the retained table's object; {checked(item)}", TABLE)
	for name in RAISED:
		item, twin = parts[name], parts[f"{name}-2"]
		lamp = figures["lamp_offsets"][name]
		text = (f"{HOLDERS[name]} is where the sight lines of {item['photos']} photographs of one machine meet, at x {item['x']:.3f}, y {item['y']:.3f}; {twin['photos']} photographs of a second machine put it {twin['offset']:.3f} away. "
		        f"From there to the lamp, x {lamp['dx']:+.3f}, y {lamp['dy']:+.3f}, give or take {lamp['allowance']:.3f}: {lamp['basis']}")
		if name in kept_back:
			text += f". The place stays observed: {kept_back[name]}"
		add(name, {"x": item["x"] + lamp["dx"], "y": item["y"] + lamp["dy"]}, [], text, MANUAL, PHOTO_SOURCE)
	for name, item in figures["panel"].items():
		add(name, item, [item["page"]], f"measured along the back panel on {PAGES[item['page']]} (x {item['x']:.3f}); photographs of one machine put it at x {item['photographs_x']:.3f}, {item['difference']:.3f} away", PHOTO_SOURCE)
	for name, item in figures["trough"].items():
		if name == "trough-up-kicker":
			text = f"one ball radius before the lower end of the trough's slot in the table's picture of the drilled playfield; {PAGES['wiring']} puts the middle of the box around it {item['offset']:.3f} away"
		else:
			text = (f"{int(name[-1]) - 1} ball diameter{'s' if name != 'trough-2' else ''} behind the up-kicker's ball along the slot in the table's picture of the drilled playfield; the manual's side view of the trough (PDF 91) "
			        f"puts the switch's roller {item['offset']:.3f} from there, so the distance rests on the ball's size and on that view")
		add(name, item, ["wiring"], text, TABLE)
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	for name in kept_back:
		positions[name]["status"] = "observed"
	return {"figures": figures, "positions": positions}


def placement(name: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": name, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position.get("status", "validated"), "source_refs": list(position["sources"])}}


def _describe(device: dict[str, Any], sources: list[str], *texts: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join(part for part in (physical.get("notes", ""), *texts) if part)
	device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + sources))


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and ``SHARED`` and into the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		device["spatial"] = {"status": "validated", "placements": [placement(f"{device['id']}.{role}{suffix}", role, positions[place]) for suffix, place in places]}
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[place]['text']}." for index, (_, place) in enumerate(places, start=1)]
		_describe(device, [ref for _, place in places for ref in positions[place]["sources"]], what, *texts)
	relay = devices["pinmame.output.gi", 0]
	if relay.get("spatial"):
		raise ValueError("gi.0: it is already placed")
	relay["spatial"] = {"status": "observed" if held(measured["figures"]) else "validated", "placements": [placement(f"gi.0.emitter.{number}", "emitter", positions[name]) for number, name in GI.items()]}
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))
	_describe(relay, [], *(f"Emitter {number}: {positions[name]['text']}." for number, name in GI.items() if name in RAISED))


def share(definition: dict[str, Any]) -> None:
	"""Give each coil of ``SHARED`` the place of its switch, once the callout check has validated that place."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	for address, (switch, what) in SHARED.items():
		device, other = devices[GROUPS["solenoid"], address], devices[GROUPS["switch"], switch]
		found = other["spatial"]["placements"]
		if device.get("spatial") or len(found) != 1 or found[0]["provenance"]["status"] != "validated":
			raise ValueError(f"{device['id']}: switch {switch} has no single validated place to share")
		sources = found[0]["provenance"]["source_refs"]
		device["spatial"] = {"status": "validated", "placements": [placement(f"{device['id']}.effect", "effect", {"x": found[0]["x"], "y": found[0]["y"], "sources": sources})]}
		_describe(device, sources, what)


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "camera_read_by": views["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		"stability_method": (f"Every photograph is solved again with every lens its own controls allow, with and without distortion: out to where their residual is {photo_camera_stability.RESIDUAL_GROWTH:g} times its best. worst moves "
		                     "all reads of a part by the distance between the two readers at once, mixed takes every mixture of the two sets of reads, _along counts only the direction along the back panel, and apart_ compares the two "
		                     "machines' places. lamp_allowance is the play of a raised lamp around its place, which counts on top of worst and mixed. lenses gives the ends of that range in lengths of the picture's long side. A raised lamp counts as validated only on worst, the stricter figure. mixed stays within the limit for all parts; "
		                     f"worst goes beyond it for {', '.join(strict_failures(figures['stability'])) or 'none'}."),
		"held_lamps": held_figures(figures),
		**{key: figures[key] for key in ("cameras", "positions", "confirmed", "photographs", "stability", "lenses", "lamp_offsets", "panel", "trough")},
		"lamp_offset_artifacts": seed["lamp_offsets"]["retained_artifacts"],
		"emitters": {str(number): name for number, name in GI.items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the photographs against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	if "review-artifacts" in roots:
		for retained in (seed["retained_artifacts"], seed["lamp_offsets"]["retained_artifacts"]):
			if check_manifest(roots["review-artifacts"] / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
				raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], "trough": seed["trough"]["side_view"], **load_json(root / CAMERA_SEED)["photos"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")

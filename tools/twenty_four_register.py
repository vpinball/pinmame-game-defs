"""Placements of Stern 24 (2009), measured on a bare board, the manual's drawings and photographs, or taken from the table.

``twenty-four-2009-spatial.json`` holds the retained table's object centres. ``twenty-four-2009-register.json`` holds the pages of
a playfield register (``playfield_register.py``): the table's picture of the playfield, which is a photograph of a drilled bare
board, the manual's three drawings of the playfield, and the underside of one machine.

``positions`` measures a hole, slot or shaft on the bare board and finds it again on a drawing or a photograph; ``confirmed`` keeps
the coordinate of a table object that a drawing puts at the same place. ``PLAN`` gives those places to their devices, and ``SHARED``
gives a coil the place of the switch it works on. Everything else, listed in ``OBSERVED``, has one weak source only and stays
``observed``: parts above the playfield, on the back panel or in the trough, and the slingshots' lamp sockets.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
from typing import Any

import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from twenty_four_devices import CORE, MANUAL, SCRIPT, STEPPERS, TABLE, provenance

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/twenty-four-2009-spatial.json"
REGISTER_SEED = "tools/seeds/stern/twenty-four-2009-register.json"
MANIFEST_KEY = "twenty4_150"
PHOTO_SOURCE = "photos.stern-24.2026-12-25"
REGISTER_SOURCE = "register.stern-24.2026-12-25"

PAGES = {"board": "the table's picture of a bare drilled board", "underside": "the manual's drawing of the underside (PDF page 7)", "rubbers": "the manual's rubber parts drawing (PDF page 13)", "top": "the manual's drawing of the top (PDF page 6)", "machine-1": "a photograph of one machine's underside"}
PAGE_SOURCE = {"board": TABLE, "machine-1": PHOTO_SOURCE}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}

LANE = "The place is the lane's slot that the switch's wire comes up through."
TARGET = "The place is the target."
DROP = "The place is the target's slot; the slotted opto sits below it."
BUMPER = "The place is the bumper's centre."
SLING = "The first place is the front switch, the second the rear one, each at its cut-out in the playfield."
EOS = "The contact sits on the flipper's base below the playfield; the place is a projection onto the flipper's shaft."
FLIPPER = "The place is the flipper's shaft."
INSERT = "The place is the insert this lamp lights from below."
INSERT_LAMPS = tuple(n for n in range(3, 81) if n not in (9, 60, 61, 62))
# (category, public address) -> (role, positions, what they are). The first placement keeps the plain role as its suffix.
PLAN: dict[tuple[str, int], tuple[str, tuple[str, ...], str]] = {
	**{("switch", n): ("sensor", (f"stand-{n}",), TARGET) for n in (1, 2)},
	("switch", 3): ("sensor", ("eject",), "The place is the eject hole."),
	("switch", 4): ("sensor", ("target-4",), TARGET), ("switch", 62): ("sensor", ("target-62",), TARGET),
	**{("switch", n): ("sensor", (f"target-{n}",), TARGET) for n in (5, 6, 7, 8, 9, 33, 34, 39, 40, 41)},
	("switch", 10): ("sensor", ("spinner-10",), "The place is the middle of the spinner's plate."),
	("switch", 11): ("sensor", ("bank-left",), DROP), ("switch", 13): ("sensor", ("bank-right",), DROP),
	**{("switch", n): ("sensor", (f"lane-{n}",), LANE) for n in (23, 24, 25, 28, 29, 46, 55, 56, 57)},
	**{("switch", n): ("sensor", (f"sling-{n}-front", f"sling-{n}-rear"), SLING) for n in (26, 27)},
	**{("switch", n): ("sensor", (f"bumper-{n}",), BUMPER) for n in (30, 31, 32)},
	**{("switch", n): ("sensor", (f"drop-{n}",), DROP) for n in (60, 61)},
	("switch", 81): ("sensor", ("flipper-right",), EOS), ("switch", 83): ("sensor", ("flipper-left",), EOS),
	**{("solenoid", coil): ("effect", (f"bumper-{switch}",), BUMPER) for coil, switch in ((9, 30), (10, 31), (11, 32))},
	("solenoid", 13): ("effect", ("house-bank",), "The coil sits below the bank; the place is the middle of the two targets it raises."),
	("solenoid", 15): ("effect", ("flipper-left",), FLIPPER), ("solenoid", 16): ("effect", ("flipper-right",), FLIPPER),
	("solenoid", 17): ("effect", ("kicker-17",), "The place is the cut-out the kicker arm strikes through."), ("solenoid", 18): ("effect", ("kicker-18",), "The place is the cut-out the kicker arm strikes through."),
	("solenoid", 22): ("effect", ("post-22",), "The place is the hole the post rises from."), ("solenoid", 29): ("effect", ("post-29",), "The place is the hole the post rises from."),
	**{("lamp", n): ("emitter", (f"lamp-{n}",), INSERT) for n in INSERT_LAMPS},
	**{("lamp", lamp): ("emitter", (f"bumper-{switch}",), "The lamp sits in the bumper's cap; the place is the bumper's centre.") for lamp, switch in ((60, 30), (61, 31), (62, 32))},
}
# Coil -> the switch whose place it takes, and why.
SHARED: dict[int, tuple[int, str]] = {
	2: (23, "The autoplunger strikes the ball that rests on shooter-lane switch 23, so the place is that switch."),
	3: (3, "The place is the eject hole the coil clears."),
	4: (60, "The place is the drop target the coil raises."),
	5: (61, "The place is the drop target the coil raises."),
}
MEASURED = "measured"
TABLE_ONLY = "Only the retained table places it."
PANEL = "Only the manual's drawing of the back panel (PDF page 52) places it along the panel."
# Places with one weak source: (category, address) -> (role, [(x, y) or the name of a measured position], sources, what is known).
SUITCASE = "The motor stands behind the back panel's edge above the playfield; the place is the centre of the lid of the retained table's suitcase, which the motor turns."
LOCK = TABLE_ONLY + " The three switches lie one behind the other in the suitcase's ball guide, above the playfield."
TROUGH = "The place is where a ball rests in the trough, one ball diameter from the next along the trough's slot in the bare board, counted from the slot's upper end. No drawing or photograph that encloses the trough shows the switches."
KICKER = "The place is where a ball rests on the up-kicker, one ball radius from the upper end of the trough's slot in the bare board. The manual's drawing of the underside puts the up-kicker's opening {offset:.3f} away, but it lies outside that drawing's controls."
OBSERVED: dict[tuple[str, int], tuple[str, list[Any], tuple[str, ...], str]] = {
	("switch", 14): ("sensor", ["Gate.sw14"], (TABLE, SCRIPT), TABLE_ONLY + " The gate hangs on the left ramp."),
	("switch", 18): ("sensor", ["trough-4"], (TABLE, MANUAL), TROUGH), ("switch", 19): ("sensor", ["trough-3"], (TABLE, MANUAL), TROUGH), ("switch", 20): ("sensor", ["trough-2"], (TABLE, MANUAL), TROUGH),
	("switch", 21): ("sensor", ["trough-1"], (TABLE, MANUAL), KICKER), ("switch", 22): ("sensor", ["trough-1"], (TABLE, MANUAL), KICKER + " The jam beam crosses the ball on top of that one."),
	("switch", 43): ("sensor", ["Trigger.sw45"], (TABLE, SCRIPT), LOCK), ("switch", 44): ("sensor", ["Trigger.sw44"], (TABLE, SCRIPT), LOCK), ("switch", 45): ("sensor", ["Trigger.sw43"], (TABLE, SCRIPT), LOCK),
	("switch", 48): ("sensor", ["suitcase"], (TABLE, MANUAL), SUITCASE),
	("switch", 54): ("sensor", ["Gate.sw54"], (TABLE, SCRIPT), TABLE_ONLY + " The wire gate hangs above the right orbit."),
	("switch", 58): ("sensor", ["Gate.sw58"], (TABLE, SCRIPT), TABLE_ONLY + " The wire gate hangs at the right ramp's entrance."),
	("solenoid", 1): ("effect", ["trough-1"], (TABLE, MANUAL), KICKER),
	("solenoid", 6): ("effect", ["Gate.GateL"], (TABLE, SCRIPT), TABLE_ONLY + " The gate hangs on the back panel."), ("solenoid", 7): ("effect", ["Gate.GateR"], (TABLE, SCRIPT), TABLE_ONLY + " The gate hangs on the back panel."),
	("solenoid", 12): ("effect", ["safe-house"], (TABLE, SCRIPT), "The place is the centre of the retained table's Safe House model."),
	("solenoid", 14): ("effect", ["sniper-house"], (TABLE, SCRIPT), "The place is the centre of the retained table's Sniper House model."),
	("solenoid", 19): ("emitter", ["Light.f119"], (TABLE, SCRIPT, MANUAL), "One place for the three lamps, the retained table's light at the Safe House; the lamps sit on the house's two sides and in its flasher assembly (PDF page 36)."),
	("solenoid", 20): ("emitter", [MEASURED, (0.839, 0.0)], (MANUAL,), "The second place is the flash lamp's socket in the back panel. " + PANEL),
	**{("solenoid", n): ("effect", ["suitcase"], (TABLE, MANUAL), SUITCASE) for n in STEPPERS},
	("solenoid", 26): ("emitter", ["slot-rear", "slot-front", MEASURED], (MANUAL, PHOTO_SOURCE), "The first two places are the sockets in the slot between the bumpers. The manual's drawing shows three sockets there and four machines have two, so the drawing alone does not settle them; the third is the socket to the left of the bumpers."),
	("solenoid", 27): ("emitter", ["Light.f127"], (TABLE, SCRIPT), TABLE_ONLY + " The lamp sits under a red cover on the right lane's ball guide."),
	("solenoid", 28): ("effect", ["lock-post"], (TABLE, SCRIPT), "The place is the front end of the retained table's suitcase lock."),
	("solenoid", 31): ("emitter", ["Light.f131", "Light.f131a"], (TABLE, SCRIPT), TABLE_ONLY + " The lamps sit under the amber covers on the slingshots' plastics; the first place is the right one."),
	("solenoid", 32): ("emitter", ["Light.f132", MEASURED, MEASURED], (TABLE, SCRIPT), "The first place is the red cover on the left ramp, which only the retained table places; the other two are sockets in the playfield, the rear one first."),
}
# The measured lamps among the flash lamps' places, in placement order.
FLASH_POSITIONS = {20: ("flash-q20", None), 26: (None, None, "flash-q26-left"), 32: (None, "flash-q32-rear", "flash-q32-front")}
# Emitter number of the G.I. output -> measured position. The numbers a socket was first given stay with it.
GI_MEASURED = {
	1: "gi-lane-r2", 2: "gi-lane-r1", 6: "gi-lane-l1", 8: "gi-lane-l2", 9: "gi-17", 10: "gi-15", 11: "gi-14", 12: "gi-1", 13: "gi-2", 14: "gi-12", 15: "gi-11", 16: "gi-9", 17: "gi-18", 18: "gi-20",
	19: "gi-5", 20: "gi-6", 21: "gi-7", 22: "gi-8", 23: "gi-3", 24: "gi-4", 25: "gi-10", 26: "gi-13", 27: "gi-16", 28: "gi-19",
}
GI_OBSERVED: dict[int, tuple[Any, tuple[str, ...]]] = {
	3: ("Light.GI_5", (TABLE,)), 4: ("Light.GI_7", (TABLE,)), 5: ("Light.GI_9", (TABLE,)), 7: ("Light.GI_13", (TABLE,)),
	**{29 + index: ((x, 0.0), (MANUAL,)) for index, x in enumerate((0.056, 0.155, 0.254, 0.352, 0.452, 0.55, 0.649))},
	36: ("reflector-left", (MANUAL,)), 37: ("reflector-sling-left", (MANUAL,)), 38: ("reflector-sling-right", (MANUAL,)),
}
GI_TEXT = ("Placements 1, 2, 6 and 8 to 28 are sockets in the playfield, measured on the bare board. Placements 3, 4, 5 and 7 are the lamps below the slingshots' plastics, which only the retained table places. "
           "Placements 29 to 35 are the seven lamps of the back panel from left to right, which only the manual's drawing of the panel (PDF page 52) places along the panel. Placements 36 to 38 are the three reflector lamps 545-5409-01 that the manual's drawing of the top (PDF page 6) shows; "
           "its parts list has four, and the fourth has no place here. That the reflector lamps are general illumination follows from the ROM's lists, which name no other lamp for them.")
CABINET_COILS = {8, 24}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(spatial: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (entry[0], entry[1]) for name, entry in {**spatial["objects"], **spatial["points"]}.items()}


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Where the four balls rest: along the trough's slot in the bare board, from its upper end down."""
	item = seed["trough"]
	(ax, ay), (bx, by) = (wiring.locate(seed, objects, item["page"], name)[0] for name in item["ends"])
	width, height = seed["bounds"]
	length = math.hypot((bx - ax) * width, (by - ay) * height)
	places = {}
	for number in range(1, 5):
		back = item["ball_radius"] * (2 * number - 1) / length
		places[f"trough-{number}"] = {"x": round(bx - (bx - ax) * back, 3), "y": round(by - (by - ay) * back, 3)}
	drawn, enclosed = wiring.locate(seed, objects, *item["up_kicker"])
	places["trough-1"].update(drawing_offset=round(math.dist(drawn, (places["trough-1"]["x"], places["trough-1"]["y"])), 4), drawing_encloses=enclosed)
	return places


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}, "drawn": ...}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	found = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, found["positions"])
	if not all(settled.values()) or not all(item["enclosed"] for item in found["positions"].values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked or not found['positions'][name]['enclosed'])}")
	figures = {"pages": found["pages"], "positions": found["positions"], "confirmed": wiring.confirm(seed, objects), "trough": trough(seed, objects)}
	positions: dict[str, dict[str, Any]] = {}

	def checked(item: dict[str, Any]) -> str:
		return "; ".join(f"{PAGES[check['page']] if 'page' in check else 'the retained table' + chr(39) + 's ' + check['object']} puts it {check['offset']:.3f} away" for check in item["checks"])

	for name, item in figures["positions"].items():
		sources = [PAGE_SOURCE.get(page, MANUAL) for page in (item["page"], *(check["page"] for check in item["checks"] if "page" in check))]
		positions[name] = {"x": item["x"], "y": item["y"], "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": f"measured on {PAGES[item['page']]}; {checked(item)}"}
	for name, item in figures["confirmed"].items():
		positions[name] = {"x": item["x"], "y": item["y"], "sources": [TABLE, MANUAL, REGISTER_SOURCE], "text": f"the centre of the retained table's {item['object']}; {checked(item)}"}
	left, right = positions["bank-left"], positions["bank-right"]
	positions["house-bank"] = {"x": round((left["x"] + right["x"]) / 2, 6), "y": round((left["y"] + right["y"]) / 2, 6), "sources": left["sources"], "text": "the middle of the measured places of targets 11 and 13"}
	drawn = {}
	for name, (page, read) in seed["drawn"].items():
		point, enclosed = wiring.locate(seed, objects, page, read)
		drawn[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": page, "enclosed": enclosed}
	figures["drawn"] = drawn
	weak = {**{name: {"x": point[0], "y": point[1]} for name, point in objects.items()}, **figures["trough"], **drawn}
	return {"figures": figures, "positions": positions, "weak": weak}


def placement(identifier: str, role: str, point: dict[str, Any], sources: tuple[str, ...] | list[str], status: str = "validated") -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": point["x"], "y": point["y"], "provenance": provenance(*sources, status=status)}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def _describe(device: dict[str, Any], sources: list[str], *sentences: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join(text.strip() for text in [physical.get("notes", ""), *sentences] if text.strip())
	device["provenance"]["source_refs"] = list(dict.fromkeys([*device["provenance"]["source_refs"], *sources]))


def _spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	return {"status": "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed", "placements": placements}


def _suffix(role: str, index: int, numbered: bool) -> str:
	return f"{role}.{index}" if numbered or index > 1 else role


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Give every device its places, or mark that it has none on the playfield."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions, weak = measured["positions"], measured["weak"]
	for (category, address), (role, names, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{_suffix(role, index, False)}", role, positions[name], positions[name]["sources"]) for index, name in enumerate(names, start=1)])
		_describe(device, [ref for name in names for ref in positions[name]["sources"]], what, *(f"{'Placement' if len(names) == 1 else f'Placement {index}'}: {positions[name]['text']}." for index, name in enumerate(names, start=1)))
	for address, (switch, what) in SHARED.items():
		device, found = devices[GROUPS["solenoid"], address], devices[GROUPS["switch"], switch]["spatial"]["placements"][0]
		device["spatial"] = _spatial([placement(f"{device['id']}.effect", "effect", found, found["provenance"]["source_refs"])])
		_describe(device, found["provenance"]["source_refs"], what)
	for (category, address), (role, places, sources, what) in OBSERVED.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		items, texts, refs = [], [], list(sources)
		for index, place in enumerate(places, start=1):
			# Published ids: the slingshot flash lamps are numbered from 1, the first place of every other device is not.
			identifier = f"{device['id']}.{_suffix(role, index, address == 31 and category == 'solenoid')}"
			if place == MEASURED:
				name = FLASH_POSITIONS[address][index - 1]
				items.append(placement(identifier, role, positions[name], positions[name]["sources"]))
				texts.append(f"Placement {index}: {positions[name]['text']}.")
				refs += positions[name]["sources"]
			else:
				point = {"x": place[0], "y": place[1]} if isinstance(place, tuple) else weak[place]
				items.append(placement(identifier, role, point, sources, "observed"))
		device["spatial"] = _spatial(items)
		_describe(device, refs, what.format(offset=measured["figures"]["trough"]["trough-1"]["drawing_offset"]) if "{offset" in what else what, *texts)
	relay = devices["pinmame.output.gi", 0]
	lamps = [placement(f"{relay['id']}.emitter.{number}", "emitter", positions[name], positions[name]["sources"]) for number, name in GI_MEASURED.items()]
	lamps += [placement(f"{relay['id']}.emitter.{number}", "emitter", {"x": place[0], "y": place[1]} if isinstance(place, tuple) else weak[place], sources, "observed") for number, (place, sources) in GI_OBSERVED.items()]
	relay["spatial"] = _spatial(sorted(lamps, key=lambda item: int(item["id"].rsplit(".", 1)[1])))
	relay["physical"]["quantity"] = len(lamps)
	_describe(relay, [ref for name in GI_MEASURED.values() for ref in positions[name]["sources"]], GI_TEXT)
	for device in definition["inputs"]:
		if device.get("spatial"):
			continue
		reason = "dip_switch" if device["kind"] == "dip_switch" else "unused" if device["availability"] == "unused" else "cabinet_or_service"
		device["spatial"] = not_applicable(reason, *device["provenance"]["source_refs"][:1])
	for device in definition["outputs"]:
		if device.get("spatial"):
			continue
		if device["binding"]["group"] == "pinmame.output.solenoid" and device["kind"] != "virtual" and device["binding"]["device"] not in CABINET_COILS:
			raise ValueError(f"{device['id']}: it has no place")
		reason = "virtual" if device["kind"] == "virtual" else "unused" if device["availability"] == "unused" else "cabinet_or_service"
		device["spatial"] = not_applicable(reason, *device["provenance"]["source_refs"][:1])
	for display in definition["displays"]:
		display["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and of every check."""
	seed, spatial = load_json(root / REGISTER_SEED), load_json(root / SPATIAL_SEED)
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "spatial_seed": SPATIAL_SEED, "spatial_seed_sha256": sha256(root / SPATIAL_SEED), "table_manifest": spatial["table_manifest"],
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **measured["figures"]["pages"][key]} for key, page in seed["pages"].items()},
		"positions": measured["figures"]["positions"], "confirmed": measured["figures"]["confirmed"], "trough": measured["figures"]["trough"], "drawn": measured["figures"]["drawn"],
		"general_illumination": {str(number): name for number, name in GI_MEASURED.items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages, the retained photographs and the table's coordinates against the retained files."""
	base = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not base:
		return
	artifacts = Path(base).expanduser().resolve()
	seed, spatial = load_json(root / REGISTER_SEED), load_json(root / SPATIAL_SEED)
	for retained in (seed["retained_artifacts"], spatial["table_manifest"]):
		if check_manifest(artifacts / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in seed["pages"].items():
		path = artifacts / page["image"]["path"]
		if not path.is_file() or sha256(path) != page["image"]["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {page['image']['path']}")
	tables = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if tables:
		from pinmame_game_defs.spatial import extract_spatial_candidates

		source = Path(tables).expanduser().resolve() / spatial["table"]
		found = extract_spatial_candidates(artifacts / spatial["table_manifest"]["directory"], source)
		centres = {f"{item['type']}.{item['name']}": [item["x"], item["y"]] for item in found["objects"]}
		if found["source"]["vpx_sha256"] != spatial["table_sha256"] or any(centres.get(name) != point[:2] for name, point in spatial["objects"].items()):
			raise RuntimeError("the retained table's objects are not where the committed seed puts them")

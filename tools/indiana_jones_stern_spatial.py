"""Spatial placements for the Stern Indiana Jones (2008) definition.

Table coordinates are the normalized stored centres of the retained table's objects
(``tools/seeds/stern/indiana-jones-2008-spatial.json``, produced by
``pinmame_game_defs.spatial.extract_spatial_candidates`` from the exact retained table). Parts the
table does not model, or models away from where the manual draws them, are measured on the manual's
own location drawings: ``tools/seeds/stern/indiana-jones-2008-callouts.json`` holds each part's
pixel and the controls of its page's fit (``drawing_callouts.measured``). Every placement starts
``observed``; the curator promotes the table placements whose own callout agrees.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import drawing_callouts
from indiana_jones_stern_devices import CORE, MANUAL, SCRIPT, TABLE, provenance

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools/seeds/stern/indiana-jones-2008-spatial.json"
CALLOUT_PATH = ROOT / "tools/seeds/stern/indiana-jones-2008-callouts.json"
CALLOUTS = "review.indiana-jones-stern-drawing-callouts-2026-12-23"

TROUGH = "Kicker.BallRelease"
SWITCH_OBJECTS: dict[int, str] = {
	**{n: f"Wall.sw{n}" for n in (1, 2, 3, 4, 5, 7, 8, 9, 10, 35, 36, 37, 41, 42, 43, 44, 46, 47, 55, 56, 57, 59)},
	**{n: f"Trigger.sw{n}" for n in (13, 23, 24, 25, 28, 29, 38, 39, 40, 45, 54, 58, 61, 62)},
	6: "Spinner.sw6", 14: "Spinner.sw14", 11: "Kicker.sw11", 12: "Kicker.TOD",
	21: TROUGH, 22: TROUGH,
	26: "Wall.LeftSlingShot", 27: "Wall.RightSlingShot",
	30: "Bumper.Bumper1b", 31: "Bumper.Bumper2b", 32: "Bumper.Bumper3b", 33: "Bumper.Bumper4b",
	50: "Wall.ArkPlatform", 51: "Wall.ArkPlatform", 52: "Wall.templebase", 53: "Wall.templebase",
	63: "Light.Flasher37", 64: "Light.Flasher37",
}
COIL_OBJECTS: dict[int, str] = {
	1: TROUGH, 2: "Trigger.sw23", 3: "Trigger.ArkMag", 4: "Kicker.sw11", 5: "Wall.RampGateWall", 6: "Wall.templebase", 7: "Flipper.diverter",
	9: "Bumper.Bumper1b", 10: "Bumper.Bumper2b", 11: "Bumper.Bumper3b", 12: "Bumper.Bumper4b", 13: "Wall.sw46", 14: "Wall.sw47",
	15: "Flipper.LeftFlipper", 16: "Flipper.RightFlipper", 17: "Wall.LeftSlingShot", 18: "Wall.RightSlingShot",
	26: "Kicker.sw45kick", 27: "Wall.ArkPlatform", 30: "Light.Flasher37",
}
# Switches and flash lamps measured on the manual's drawings, with the number of placements each gets.
MEASURED_SWITCHES = (17, 18, 19, 20, 48, 49, 60)
MEASURED_FLASHERS = {19: 1, 20: 1, 23: 1, 29: 2, 31: 3, 32: 1}
# G.I. placements: sockets per circuit on the wiring page, reflectors above the playfield, back-panel sockets.
GI_SOCKETS = {1: 14, 2: 14, 4: 16}
GI_REFLECTORS = 4
GI_BACK_PANEL = tuple(f"Light.Backlight{n}" for n in range(1, 11))
# flasher -> one light per printed bulb the table models
FLASHER_OBJECTS: dict[int, tuple[str, ...]] = {
	21: ("Light.Flasher21a", "Light.Flasher21b"), 22: ("Light.Flasher22",), 25: ("Light.Flasher25a", "Light.Flasher25b"),
	28: ("Light.Flasher28n",),
	54: ("Light.Flasher36a", "Light.Flasher36b"), 55: ("Light.Flasher37",), 56: ("Light.Flasher38",),
}
LAMP_OBJECTS: dict[int, str] = {
	**{n: f"Light.l{n}" for n in (*range(7, 17), *range(19, 40), 41, 42, 43, *range(45, 57), *range(64, 74), 77, 79, 80)},
	60: "Bumper.Bumper1b", 61: "Bumper.Bumper2b", 62: "Bumper.Bumper3b", 63: "Bumper.Bumper4b",
}
CABINET_SWITCHES = {15, 16}


def load_seed() -> dict[str, Any]:
	return json.loads(SEED_PATH.read_text(encoding="utf-8"))


def load_callouts() -> dict[str, Any]:
	return json.loads(CALLOUT_PATH.read_text(encoding="utf-8"))


def _inside_hull(point: tuple[float, float], points: list[tuple[float, float]]) -> bool:
	"""Whether ``point`` lies in the convex hull of ``points``."""
	cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])  # noqa: E731
	ordered = sorted(points)
	hull: list[tuple[float, float]] = []
	for sequence in (ordered, ordered[::-1]):
		chain: list[tuple[float, float]] = []
		for item in sequence:
			while len(chain) >= 2 and cross(chain[-2], chain[-1], item) <= 0:
				chain.pop()
			chain.append(item)
		hull.extend(chain[:-1])
	return all(cross(hull[i], hull[(i + 1) % len(hull)], point) >= 0 for i in range(len(hull)))


def extrapolated(callouts: dict[str, Any], identifier: str) -> bool:
	"""Whether a measured part lies outside the controls its page's fit rests on."""
	item = callouts["measurements"][identifier]
	return not _inside_hull(tuple(item["pixel"]), [tuple(control["pixel"]) for control in callouts["pages"][item["page"]]["controls"]])


def measured(callouts: dict[str, Any], identifier: str, role: str) -> dict[str, Any]:
	x, y = drawing_callouts.measured(callouts, identifier)
	return placement(identifier, role, x, y, MANUAL, CALLOUTS)


def measured_note(callouts: dict[str, Any], identifiers: list[str]) -> str:
	"""One sentence naming the drawing the placements were read on and any that lie beyond its controls."""
	pages = {callouts["measurements"][identifier]["page"] for identifier in identifiers}
	(page,) = pages
	locator = callouts["pages"][page]["locator"].split(": ")[0].removeprefix("Stern Indiana Jones service manual, ")
	text = f"Spatial: measured on the manual's drawing ({locator}) through a fit on that drawing's own mechanism controls, not taken from the table."
	beyond = [identifier for identifier in identifiers if extrapolated(callouts, identifier)]
	if beyond:
		text += (" It lies" if len(identifiers) == 1 else " " + ", ".join(beyond) + " lie") + " beyond the outermost controls, so the position is extrapolated."
	return text


def gi_spatial(seed: dict[str, Any], callouts: dict[str, Any]) -> dict[str, Any]:
	"""One placement per general-illumination bulb the manual draws on the playfield and its back panel."""
	placements = []
	for circuit, count in GI_SOCKETS.items():
		for index in range(1, count + 1):
			identifier = f"placement.gi-0.circuit-{circuit}-{index:02d}"
			name = callouts["gi_table_objects"].get(identifier)
			placements.append(placement(identifier, "emitter", *seed["objects"][name][:2], TABLE, MANUAL) if name else measured(callouts, identifier, "emitter"))
	placements.extend(measured(callouts, f"placement.gi-0.reflector-{index}", "emitter") for index in range(1, GI_REFLECTORS + 1))
	placements.extend(placement(f"placement.gi-0.back-panel-{index:02d}", "emitter", *seed["objects"][name][:2], TABLE, MANUAL) for index, name in enumerate(GI_BACK_PANEL, start=1))
	return {"status": "observed", "placements": placements}


def placement(identifier: str, role: str, x: float, y: float, *refs: str) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, status="observed")}


def located(prefix: str, role: str, seed: dict[str, Any], names: tuple[str, ...], *refs: str) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, start=1):
		x, y = seed["objects"][name][:2]
		suffix = f".{role}" if len(names) == 1 else f".{role}-{index}"
		placements.append(placement(prefix + suffix, role, x, y, *refs))
	return {"status": "observed", "placements": placements}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def referenced_objects() -> list[str]:
	names: set[str] = set(SWITCH_OBJECTS.values()) | set(COIL_OBJECTS.values()) | set(LAMP_OBJECTS.values())
	for spec in FLASHER_OBJECTS.values():
		names.update(spec)
	names.update(GI_BACK_PANEL)
	names.update(load_callouts()["gi_table_objects"].values())
	# other objects the knowledge note and audit cite
	names.update({"Plunger.Plunger", "Kicker.Drain", "Flipper.diverter", "Light.BumperL1", "Light.BumperL2", "Light.BumperL3", "Light.BumperL4", "Light.Flasher19", "Light.Flasher28", "Light.Flasher28b", "Light.Flasher29", "Light.Flasher31", "Light.Flasher31a", "Light.Flasher32", "Trigger.sw48", "Trigger.sw49", "Trigger.TriggerSW60", "Light.Flasher25c", "Light.Flasher38a", "Light.Flasher38b", "Light.l73b1", "Light.l80b"})
	return sorted(names)


def build_seed(register_path: Path, manifest_sha256: str) -> dict[str, Any]:
	"""Distil the extractor's register into the committed seed (needs the working-root extraction)."""
	register = json.loads(register_path.read_text(encoding="utf-8"))
	by_name = {f"{item['type']}.{item['name']}": item for item in register["objects"]}
	objects = {}
	for name in referenced_objects():
		item = by_name[name]
		objects[name] = [item["x"], item["y"], item["type"], item.get("source_path", f"gameitems/{item['type']}.{item['name']}.json")]
	return {
		"table_sha256": register["source"]["vpx_sha256"], "table_manifest_sha256": manifest_sha256, "bounds": register["bounds"],
		"normalization": {"helper": "pinmame_game_defs.spatial.extract_spatial_candidates", "x": "(raw_x - left) / (right - left)", "y": "(raw_y - top) / (bottom - top)", "vpxtool": register["source"]["vpxtool_version"]},
		"objects": dict(sorted(objects.items())),
	}


TROUGH_NOTE = "Spatial: projected onto the table's BallRelease kicker; the table models the trough below the playfield as a ball stack with no object per switch, so this is the trough's exit, not the switch itself."
MOTOR_NOTE = "Spatial: projected onto the table object of the assembly this switch belongs to; the position switch itself sits below the playfield and has no table object."
SWORDSMAN_NOTE = "Spatial: projected onto the table's Flasher37 light, which sits on the Swordsman (the manual's Swordsman LED flasher, row #37); the Swordsman motor assembly has no named table object."
PROJECTION = "Spatial: projected onto the table's {} object at the {}; the contact itself is not modelled."
SWITCH_NOTES: dict[int, str] = {
	**{n: TROUGH_NOTE for n in (21, 22)},
	**{n: "The drawing shows four microswitches in the trough; DR.5 numbers them 17, 18, 19 and 20 from left to right." for n in (17, 18, 19, 20)},
	6: PROJECTION.format("Spinner.sw6", "spinner"), 14: PROJECTION.format("Spinner.sw14", "spinner"), 11: PROJECTION.format("Kicker.sw11", "grail scoop hole"), 45: PROJECTION.format("Trigger.sw45", "map eject hole"),
	**{n: PROJECTION.format(name, "slingshot") + " One point stands for the assembly's two blade switches." for n, name in ((26, "Wall.LeftSlingShot"), (27, "Wall.RightSlingShot"), (46, "Wall.sw46"), (47, "Wall.sw47"))},
	**{n: PROJECTION.format(f"Bumper.Bumper{n - 29}b", "pop bumper") for n in (30, 31, 32, 33)},
	39: PROJECTION.format("Trigger.sw39", "beam's crossing point"), 40: PROJECTION.format("Trigger.sw40", "beam's crossing point"), 61: PROJECTION.format("Trigger.sw61", "captive-ball position"), 62: PROJECTION.format("Trigger.sw62", "captive-ball position"),
	12: "Spatial: the table's TOD kicker at the Temple of Doom entry, the object whose hit pulses this switch.",
	50: MOTOR_NOTE + " (the Ark platform)", 51: MOTOR_NOTE + " (the Ark platform)", 52: MOTOR_NOTE + " (the temple base)", 53: MOTOR_NOTE + " (the temple base)",
	59: "Spatial: the table's sw59 wall; the script pulses switch 59 from its TempleWall2 hit instead.",
	48: "The point is the centre of the wire gate across the ramp. The table's sw48 trigger lies 0.12 further down the ramp.",
	49: "The point is the centre of the wire gate across the launch ramp. The table's sw49 trigger lies 0.16 further up the lane.",
	60: "The point is the centre of the wire gate across the ramp. The table's TriggerSW60, from which the script pulses this switch, lies 0.08 further along the ramp.",
	63: SWORDSMAN_NOTE, 64: SWORDSMAN_NOTE,
}
COIL_NOTES: dict[int, str] = {
	1: TROUGH_NOTE,
	2: "Spatial: shares the shooter-lane trigger point; the table's autoplunger has no object of its own.",
	3: "Spatial: the table's ArkMag trigger, the magnet's capture zone.",
	5: "Spatial: the table's RampGateWall, the wall the script raises for the ball stop.",
	6: "Spatial: the table's templebase wall, the temple the motor moves; the relay assembly is not modelled.",
	7: "Spatial: projected onto the pivot of the table's diverter flipper, which the script rotates; the coil body is not modelled.",
	26: "Spatial: the table's sw45kick kicker that the script kicks.",
	27: "Spatial: the table's ArkPlatform wall, the Ark the motor moves; the motor body is not modelled.",
	30: SWORDSMAN_NOTE,
}
COIL_GENERIC = "Spatial anchor: the mechanism object the coil drives, not a winding or coil-body centre."
SPRITE = "Spatial: projected onto the table's {} light; the table draws no bulb there."
FLASHER_NOTES: dict[int, str] = {
	19: "The table's Flasher19 light sits 0.08 from the drawn socket.",
	20: "The table has no object for this flash lamp (its SolCallback calls SetLamp 120, whose writes are commented out, so nothing lights).",
	21: "Spatial: projected onto the table's Flasher21a and Flasher21b lights; the table draws no bulbs there. DR.9 draws one above the playfield at each lower slingshot, within 0.03 of these points.",
	22: SPRITE.format("Flasher22") + " DR.9 draws it on the right pop bumper, 0.01 from this point.",
	23: "The table shows nothing for this solenoid: its SolCallback calls SetLamp 123, whose writes are commented out. Hanflasher 123 follows the state of Flasher21b, which the slingshot flasher Q21 sets.",
	25: "Spatial: the table's Flasher25a and Flasher25b lights, which draw their bulbs, one per ramp flash lamp (the manual prints both with an orange colour tag). DR.9 draws them within 0.04 of these points.",
	28: SPRITE.format("Flasher28n") + " The script switches it together with Flasher28b, 0.007 from it, on the back panel; the table's Flasher28 light, 0.05 nearer the player, has zero intensity. The manual fits this flash lamp to the left end of the back panel, behind a yellow cover (PDF page 106).",
	29: "DR.9 draws two flash lamps for this drive, below the playfield in front of the Ark, in both of its views. The table models one light, Flasher29, behind them.",
	31: "DR.9 draws all three flash lamps between the pop bumpers. The table models two lights there.",
	32: "The table's Flasher32 light sits 0.11 from the drawn socket.",
	54: "Spatial: the table's Flasher36a and Flasher36b lights, one per Ark LED board. DR.9 draws them within 0.04 of these points.",
	55: SPRITE.format("Flasher37") + " It sits on the Swordsman. DR.9 prints its number 0.07 from this point, to the left of the Swordsman.",
	56: SPRITE.format("Flasher38") + " It sits at the skull. DR.9 prints its number 0.06 from this point, on the right ramp.",
}
INSERT_NOTE = "Spatial: projected onto the insert light the script binds to this lamp; the table draws no bulb below the playfield, so this is the insert's position, not a measured socket."
SPOT_NOTE = "Spatial: projected onto the {} light; the table draws no bulb there."
GI_NOTE = (
	"Spatial: the manual's G.I. wiring page (PDF page 113) marks every playfield socket with its circuit. Each of the 44 marks below the playfield has one placement, named after its circuit: "
	"the nearest unused table light that draws a bulb within 0.03 of it, or the mark's own position measured on that page where the table draws none. "
	"Two of those lights, GLLampe19 (circuit-1-12) and GLLampe16 (circuit-2-08), are not in the light collection the script switches as G.I., so the drawing check leaves them observed. "
	"Four #555 bulbs sit above the playfield in light reflectors, behind the top pop bumper (circuit 2), by the ramp above the five JONES targets (circuit 4), and on the left (circuit 2) and right (circuit 4) slingshot plastics; they are measured on DR.9's partial top view. "
	"The ten back-panel bulbs of circuit 3 are projected onto the table's Backlight1-10 lights, which draw no bulb. The two coin-door bulbs are in the cabinet and have no placement. The table switches all its G.I. lights together, so the circuits come from the manual alone."
)
LAMP_NOTES: dict[int, str] = {
	**{n: "Spatial: the centre of the table's pop bumper this LED lights; the table does not bind lamps 60-63 (it lights its BumperL lights from bumper hits instead)." for n in (60, 61, 62, 63)},
	73: SPOT_NOTE.format("table's l73") + " The amber bulb sits on the plate under the Holy Grail cup (PDF page 107), not below an insert. The script does not drive l73: it fades the table's L81P3 primitive from lamp 73, 0.001 from this point.",
	80: SPOT_NOTE.format("table's l80") + " The bulb sits inside the Holy Grail cup above the playfield (PDF page 107), not below an insert.",
}


def _append(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = (physical.get("notes", "") + " " + text).strip()


def attach(definition: dict[str, Any], seed: dict[str, Any]) -> None:
	"""Add spatial records to the definition's devices in place."""
	callouts = load_callouts()
	refs = (TABLE, MANUAL)
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if group == "pinmame.input.dip":
			device["spatial"] = not_applicable("dip_switch", MANUAL)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL)
		elif 1 <= address <= 64 and address in SWITCH_OBJECTS:
			device["spatial"] = located(f"placement.switch-{address}", "sensor", seed, (SWITCH_OBJECTS[address],), *refs, SCRIPT)
			if address in SWITCH_NOTES:
				_append(device, SWITCH_NOTES[address])
		elif address in MEASURED_SWITCHES and group == "pinmame.input.switch":
			identifier = f"placement.switch-{address}.sensor"
			device["spatial"] = {"status": "observed", "placements": [measured(callouts, identifier, "sensor")]}
			_append(device, measured_note(callouts, [identifier]) + " " + SWITCH_NOTES[address])
		elif address in CABINET_SWITCHES:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif address in (83, 81):
			device["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		else:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for device in definition["outputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if device["kind"] == "virtual":
			device["spatial"] = not_applicable("virtual" if device["availability"] == "used" else "unused", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL)
		elif group == "physical.output.ticket":
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.solenoid":
			if address in COIL_OBJECTS:
				device["spatial"] = located(f"placement.coil-{address}", "effect", seed, (COIL_OBJECTS[address],), *refs, SCRIPT)
				_append(device, COIL_NOTES.get(address, COIL_GENERIC))
			elif address in FLASHER_OBJECTS:
				device["spatial"] = located(f"placement.flasher-{address}", "emitter", seed, FLASHER_OBJECTS[address], *refs, SCRIPT)
				_append(device, FLASHER_NOTES[address])
			elif address in MEASURED_FLASHERS:
				count = MEASURED_FLASHERS[address]
				identifiers = [f"placement.flasher-{address}.emitter" + ("" if count == 1 else f"-{index}") for index in range(1, count + 1)]
				device["spatial"] = {"status": "observed", "placements": [measured(callouts, identifier, "emitter") for identifier in identifiers]}
				_append(device, measured_note(callouts, identifiers) + " " + FLASHER_NOTES[address])
			elif address in (8, 24):
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.lamp":
			if address in LAMP_OBJECTS:
				device["spatial"] = located(f"placement.lamp-{address}", "emitter", seed, (LAMP_OBJECTS[address],), *refs, SCRIPT)
				_append(device, LAMP_NOTES.get(address, INSERT_NOTE))
			elif address in (1, 2):
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.gi":
			device["spatial"] = gi_spatial(seed, callouts)
			_append(device, GI_NOTE)
	for display in definition["displays"]:
		display["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)


if __name__ == "__main__":
	import argparse
	import sys

	sys.path.insert(0, str(Path(__file__).resolve().parent))
	import build_external_evidence_manifest as manifest
	from pinmame_game_defs.jsonio import canonical_bytes

	parser = argparse.ArgumentParser(description="Write the committed spatial seed from the retained table extraction.")
	parser.add_argument("--vpx-root", required=True, type=Path, help="working-root vpx-sources/stern/indiana-jones-2008")
	parser.add_argument("--write", action="store_true", required=True)
	arguments = parser.parse_args()
	digest = manifest.check_manifest(arguments.vpx_root, "indiana-jones-2008")
	seed = build_seed(arguments.vpx_root / "analysis/spatial-candidates.json", digest)
	SEED_PATH.write_bytes(canonical_bytes(seed))
	print(f"wrote {SEED_PATH.relative_to(ROOT)} with {len(seed['objects'])} objects, extraction manifest {digest}")

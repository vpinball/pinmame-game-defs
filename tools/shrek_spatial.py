"""Spatial placements for the Stern Shrek (2008) definition.

Coordinates are the normalized stored centres of the retained table's objects
(``tools/seeds/stern/shrek-2008-spatial.json``, produced by
``pinmame_game_defs.spatial.extract_spatial_candidates`` from the exact retained table). A device
takes the object the factory naming puts it at, not the object the table's script binds where the
two disagree (the table pulses its rear pop bumper's switch as the front bumper's and the reverse);
each such choice is stated on the device. Every placement stays ``observed`` until the
factory-drawing callout check agrees with it. The table models no bulb under its inserts, its
ball saver post or its mini-playfield letters, so those lamps are disclosed projections onto the
light or primitive the script binds and are never checked against the lamp drawing.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import shrek_devices as dev
from shrek_devices import CORE, MANUAL, SCRIPT, TABLE, provenance

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools/seeds/stern/shrek-2008-spatial.json"

# switch -> table object
SWITCH_OBJECTS: dict[int, str] = {
	1: "Wall.CPC", 2: "Wall.CPC", 3: "HitTarget.sw3", 4: "HitTarget.sw4", 5: "HitTarget.sw5", 6: "Trigger.sw6", 7: "Trigger.sw7", 8: "HitTarget.sw8", 9: "Wall.sw9", 10: "HitTarget.sw10",
	13: "Kicker.sw13", 23: "Trigger.sw23", 24: "Trigger.sw24", 25: "Trigger.sw25", 26: "Wall.LeftSlingShot", 27: "Wall.RightSlingShot", 28: "Trigger.sw28", 29: "Trigger.sw29",
	30: "Bumper.Bumper1", 31: "Bumper.Bumper2", 32: "Bumper.Bumper3", 33: "Gate.LeftGate", 35: "Wall.CastleGuardsw", 39: "Spinner.sw39", 40: "Trigger.sw40",
	41: "HitTarget.sw41", 42: "HitTarget.sw42", 43: "HitTarget.sw43", 44: "Wall.sw47", 45: "Wall.sw46", 46: "Wall.sw45", 47: "Wall.sw44", 48: "Trigger.sw48", 49: "Wall.sw49",
	50: "HitTarget.sw50", 51: "HitTarget.sw51", 52: "Trigger.sw52", 53: "Trigger.sw53", 54: "Trigger.sw54", 55: "Kicker.sw55", 57: "Trigger.sw57", 64: "Kicker.sw64",
}
# coil -> object name, or a tuple of names whose mean is the anchor
COIL_OBJECTS: dict[int, Any] = {
	1: "Kicker.BallRelease", 2: "Trigger.sw23", 3: ("Wall.sw44", "Wall.sw45", "Wall.sw46", "Wall.sw47"), 4: "Wall.CPC", 5: "Kicker.sw64", 6: "Wall.sw9", 7: "Wall.LeftSlingShot", 8: "Wall.RightSlingShot",
	9: "Bumper.Bumper3", 10: "Bumper.Bumper2", 11: "Bumper.Bumper1", 12: "Wall.CPC", 13: "Kicker.sw13", 14: "Flipper.LeftFlipperSmall", 15: "Flipper.LeftFlipper", 16: "Flipper.RightFlipper",
	17: "Flipper.MiniPF_LeftFlipper", 18: "Flipper.MiniPF_RightFlipper", 19: "Wall.CastleGuardsw", 20: "Primitive.DonkeyP", 21: "Kicker.sw55",
}
# flasher -> the modelled dome (Q23, Q32) or the light the script fades for it (Q29-Q31, projections)
FLASHER_OBJECTS: dict[int, str] = {23: "Primitive.f23p", 29: "Light.F29", 30: "Light.F30", 31: "Light.F31", 32: "Primitive.f32p"}
# the light inside each dome, whose distance from the dome centre the tests bound
DOME_LIGHTS: dict[int, str] = {23: "Light.F23b", 32: "Light.F32b"}
# the back-panel domes the table models for the unplaced Q25-Q27, cited in the report
BACK_PANEL_DOMES: dict[int, str] = {25: "Primitive.f25P", 26: "Primitive.f26P", 27: "Primitive.f27P"}
BACK_PANEL_BULB_COVERS = tuple(f"Primitive.bulbcover{n}" for n in range(1, 11))
# lamp -> light name(s); lamp 61 drives one LED module in each of the top and bottom bumper caps
LAMP_OBJECTS: dict[int, tuple[str, ...]] = {
	**{n: (f"Light.l{n}",) for n in range(3, 59)}, 61: ("Light.l61", "Light.l61a"),
	**{n: (f"Light.l{n}",) for n in (62, 63, 64, 65, 66, 67, 68, 70)}, 69: ("Primitive.CenterPost",),
}
# lamps placed on the insert light the script binds: the table models no bulb or socket below them
INSERT_LAMPS = frozenset({*range(3, 59), 62, 63, 64, 65, 66, 67})
# placements that are projections rather than a modelled bulb, dome or socket
PROJECTED_LAMPS = INSERT_LAMPS | {68, 69, 70}
PROJECTED_FLASHERS = frozenset({29, 30, 31})
# switches placed on the part the ball strikes or rests on, not on the contact: the ball saver post's two microswitches, each
# slingshot's pair of blade switches, the drop targets' optos, the scoop and eject switches beside their kickers, the pop bumpers'
# blade switches, the exit gate's and the spinner's microswitches, the castle guard's latch-gate switch, the Magic Mirror's
# microswitch and the mini trough's opto pair; only rollover triggers and stand-up targets remain exact switch objects
PROJECTED_SWITCHES = frozenset({1, 2, 9, 13, 26, 27, 30, 31, 32, 33, 35, 39, 44, 45, 46, 47, 49, 52, 53, 54, 55, 64})
# mini-playfield name LEDs: public lamp -> the table's LED object lying on the same printed letter
LED_OBJECTS: dict[int, str] = {
	84: "Light.LED18", 83: "Light.LED19", 82: "Light.LED20", 81: "Light.LED21", 97: "Light.LED22",
	98: "Light.LED6", 99: "Light.LED7", 100: "Light.LED8",
	125: "Light.LED1", 124: "Light.LED2", 123: "Light.LED3", 122: "Light.LED4", 121: "Light.LED5",
	114: "Light.LED9", 89: "Light.LED10", 90: "Light.LED11", 91: "Light.LED12", 92: "Light.LED13",
	108: "Light.LED14", 107: "Light.LED15", 106: "Light.LED16", 105: "Light.LED17",
}
CABINET_SWITCHES = {15, 16}
CABINET_COILS = {24}


def load_seed() -> dict[str, Any]:
	return json.loads(SEED_PATH.read_text(encoding="utf-8"))


def point(seed: dict[str, Any], spec: Any) -> tuple[float, float]:
	if isinstance(spec, tuple):
		xs, ys = zip(*(point(seed, name) for name in spec))
		return round(sum(xs) / len(xs), 6), round(sum(ys) / len(ys), 6)
	x, y = seed["objects"][spec][:2]
	return x, y


def placement(identifier: str, role: str, x: float, y: float, *refs: str) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, status="observed")}


def located(identifier: str, role: str, seed: dict[str, Any], spec: Any, *refs: str) -> dict[str, Any]:
	x, y = point(seed, spec)
	return {"status": "observed", "placements": [placement(identifier, role, x, y, *refs)]}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def referenced_objects() -> list[str]:
	names: set[str] = set(SWITCH_OBJECTS.values()) | set(FLASHER_OBJECTS.values()) | set(LED_OBJECTS.values())
	for spec in LAMP_OBJECTS.values():
		names.update(spec)
	for spec in COIL_OBJECTS.values():
		names.update(spec if isinstance(spec, tuple) else (spec,))
	# drawing-fit controls and the other objects the notes and the report name
	names.update({"Bumper.Bumper1", "Bumper.Bumper2", "Bumper.Bumper3", "Flipper.LeftFlipper", "Flipper.RightFlipper", "Flipper.LeftFlipperSmall", "Plunger.Plunger", "Kicker.Drain",
	              "Light.F23", "Light.F23a", "Light.F23b", "Light.F32", "Light.F32a", "Light.F32b", "Flasher.F25", "Flasher.F26", "Flasher.F27", "Flasher.F28", "Flasher.F28a",
	              "Primitive.CastleGuardP", "Primitive.MirrorP"})
	names.update(BACK_PANEL_DOMES.values())
	names.update(BACK_PANEL_BULB_COVERS)
	return sorted(names)


def check_register(register: dict[str, Any]) -> dict[str, Any]:
	"""Build the seed body from a table register, without its manifest digest.

	Refuses a register that lacks an object the seed references, a referenced row without numeric
	coordinates, or missing source and bounds fields; ``write_seed`` calls it before anything is sealed or written.
	"""
	names = {f"{item['type']}.{item['name']}" for item in register["objects"]}
	missing = sorted(set(referenced_objects()) - names)
	if missing:
		raise KeyError(f"the table register lacks {', '.join(missing)}")
	seed = seed_from_register(register, "")
	numbers = [value for row in seed["objects"].values() for value in row[:2]] + [seed["bounds"][side] for side in ("left", "top", "right", "bottom")]
	if not all(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) for value in numbers):
		raise ValueError("the table register has a non-numeric coordinate or bound")
	if not all(isinstance(value, str) and value for value in (seed["table_sha256"], seed["normalization"]["vpxtool"])):
		raise ValueError("the table register lacks its table digest or vpxtool version")
	return seed


def write_seed(vpx_root: Path) -> str:
	"""Write the committed seed from the retained extraction under ``vpx_root``; never reseals that extraction.

	The extraction must match its manifest, and the manifest must be the one the committed seed pins:
	changed evidence belongs in a successor directory. Only a first write, with no committed seed and no
	manifest yet, seals the directory.
	"""
	import build_external_evidence_manifest as manifest
	from pinmame_game_defs.jsonio import canonical_bytes

	pinned = json.loads(SEED_PATH.read_text(encoding="utf-8"))["table_manifest_sha256"] if SEED_PATH.is_file() else None
	register = json.loads((vpx_root / "analysis/spatial-candidates.json").read_text(encoding="utf-8"))
	seed = check_register(register)
	if pinned is None and not (vpx_root / manifest.MANIFEST_FILENAME).exists():
		digest = manifest.write_manifest(vpx_root, "shrek-2008")
	else:
		try:
			digest = manifest.check_manifest(vpx_root, "shrek-2008")
		except ValueError as error:
			raise RuntimeError(f"the retained extraction under {vpx_root} does not match its manifest: {error}") from error
		if pinned is not None and digest != pinned:
			raise RuntimeError(f"the extraction manifest {digest} is not the {pinned} the committed seed pins; put changed evidence in a successor directory")
	seed["table_manifest_sha256"] = digest
	SEED_PATH.write_bytes(canonical_bytes(seed))
	return digest


def build_seed(register_path: Path, manifest_sha256: str) -> dict[str, Any]:
	"""Distil the extractor's register into the committed seed (needs the working-root extraction)."""
	return seed_from_register(json.loads(register_path.read_text(encoding="utf-8")), manifest_sha256)


def seed_from_register(register: dict[str, Any], manifest_sha256: str) -> dict[str, Any]:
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


BUMPER_NOTE = "Spatial: placed on the pop bumper the factory names for this device. The bumper page labels the bumper switches \"TOP RIGHT BOT.\" over \"SW. 30 SW. 31 SW. 32\", the ROM's switch and coil tests name 30 and Q11 TOP, 31 and Q10 RIGHT, 32 and Q9 BOTTOM, and the switch location drawing numbers the rear bumper 30. The retained table pulses switch 32 from its rear Bumper1 and switch 30 from its front Bumper3, the reverse, so the placement follows the factory naming and not the script (a table defect)."
MINI_NOTE = "Spatial: the table lays the Donkey mini-playfield over the upper right of the main playfield; the manual draws it as a separate inset. The placement is the table object's stored position in the main playfield space."
POST_NOTE = ("Spatial: projection. The centre of the table's ball saver post wall CPC, which switches 1 and 2 share; the up and down "
             "microswitches are separate contacts on the post assembly below the playfield (PDF page 97) that the table does not model.")
BUMPER_SWITCH_NOTE = ("Spatial: projection. " + BUMPER_NOTE + " The switch itself is the stack (blade) switch on its bracket below the bumper "
                      "(PDF page 95, items 16-17), worked by the skirt through its spoon actuator; the table does not model it, so the placement is the bumper, not the contact.")
BANK_OPTO = (" The switch is one of the four slotted optos on the bank's opto PCB 520-5252-04 below the playfield (PDF pages 102-103, item 6 "
             "\"PCB, Slotted OPTO X4\"), which the table does not model, so the placement is the target, not the opto.")
SLING_NOTE = ("Spatial: projection. The centre of the table's {wall} wall; the slingshot's two blade switches, one on each side of the "
              "rubber (PDF page 96, \"{side} SW. {n} (Qty. 2)\"), are not modelled, so the placement is the mechanism, not either contact.")
SWITCH_NOTES: dict[int, str] = {
	1: POST_NOTE,
	2: POST_NOTE,
	26: SLING_NOTE.format(wall="LeftSlingShot", side="LEFT", n=26), 27: SLING_NOTE.format(wall="RightSlingShot", side="RIGHT", n=27),
	13: ("Spatial: projection. The centre of the table's sw13 kicker, the Swamp scoop's hole; switch 13 is the Happ scoop switch (item 7, 180-5183-00) "
	     "mounted on the scoop weldment beside the up-kicker (PDF page 98, \"SW. 13\"), which the table does not model."),
	30: BUMPER_SWITCH_NOTE, 31: BUMPER_SWITCH_NOTE, 32: BUMPER_SWITCH_NOTE,
	64: ("Spatial: projection. The centre of the table's sw64 kicker, the Merlin eject hole; switch 64 is the simulated-roller microswitch (item 7, "
	     "180-5209-00) mounted on the eject housing beside the up-kicker (PDF page 99, \"SW. 64\"), which the table does not model."),
	9: ("Spatial: projection. The centre of the table's sw9 wall, the face of the Pinocchio drop target; the switch is the slotted opto PCB 520-5252-01 "
	    "on the 1-bank drop target assembly below the playfield, which the target interrupts (PDF pages 100-101, item 6, \"SW. 9\"), and the table does not model it."),
	33: ("Spatial: projection. The table's LeftGate object at the left ramp's exit gate, the only table object bound to this switch; switch 33 is the "
	     "exit-gate microswitch (item 5, 180-5087-00) that the gate's wire form works, mounted beside the gate (PDF page 106), which the table does not model."),
	39: ("Spatial: projection. The table's sw39 spinner, whose spin handler pulses this switch; switch 39 is the 1-1/4 in. blade-actuator microswitch "
	     "(180-5010-04) mounted on the spinner bracket beside the spinner target (parts row B-39), which the table does not model, so the placement is the spinner's axis."),
	35: ("Spatial: projection. The centre of the table's CastleGuardsw wall, the latch gate flap on the left ramp; switch 35 is the roller-actuator microswitch "
	     "(180-5119-02) on the latch gate housing beside the trip coil (PDF pages 106-107, \"SW. 35\"), which the table does not model."),
	44: "Spatial: projection. The front (bottom) wall of the table's 4-bank, which the table names sw47 and its script binds to public 44 (BABY 4 (BOT)); the bank's assembly drawing prints \"SW. 47, 46, 45, 44\" from top to bottom." + BANK_OPTO,
	45: "Spatial: projection. The third wall from the rear of the table's 4-bank, which the table names sw46 and its script binds to public 45." + BANK_OPTO,
	46: "Spatial: projection. The second wall from the rear of the table's 4-bank, which the table names sw45 and its script binds to public 46." + BANK_OPTO,
	47: "Spatial: projection. The rear (top) wall of the table's 4-bank, which the table names sw44 and its script binds to public 47 (BABY 1 (TOP))." + BANK_OPTO,
	49: ("Spatial: projection. The centre of the table's sw49 wall, the Magic Mirror's hit face; the switch is the Omron SS-01-FT microswitch (item 9) on the "
	     "mirror's can-mount bracket (PDF page 110, \"SW. 49\"), which the table does not model."),
	50: MINI_NOTE, 51: MINI_NOTE,
	52: ("Spatial: projection. The table's invisible sw52 trigger on the mini-playfield's right orbit, where the ball crosses the beam; switch 52 is one of the two "
	     "mini OPTO transceiver pairs on mounting plates 535-9918-00 that the mini-pinball overview draws (PDF page 115, \"Mini OPTO Trans. (Qty. 4)\"), which the table does not model, "
	     "so the placement is the beam's crossing, not either transceiver. " + MINI_NOTE),
	53: ("Spatial: projection. The table's invisible sw53 trigger on the mini-playfield's left orbit, where the ball crosses the beam; switch 53 is one of the two "
	     "mini OPTO transceiver pairs on mounting plates 535-9918-00 that the mini-pinball overview draws (PDF page 115, \"Mini OPTO Trans. (Qty. 4)\"), which the table does not model, "
	     "so the placement is the beam's crossing, not either transceiver. " + MINI_NOTE),
	54: ("Spatial: projection. The table's invisible sw54 trigger on the mini-playfield's plastic ramp, where the ball crosses the beam; switch 54 is the mini OPTO "
	     "transceiver pair secured to that ramp (PDF page 118, item 2, 500-6775-01, \"SW. 54\" at both transceivers), which the table does not model, "
	     "so the placement is the beam's crossing, not either transceiver. " + MINI_NOTE),
	55: ("Spatial: projection. The table's sw55 kicker, where it holds and launches the mini-pinball; switch 55 is the pair of mini OPTO transceivers on the "
	     "shooter ramp's OPTO bracket whose beam crosses the resting mini-pinball (PDF page 117), which the table does not model. " + MINI_NOTE),
}
COIL_NOTES: dict[int, str] = {
	1: "Spatial anchor: the table's ball-release kicker at the trough exit; the trough itself lies under the apron and is not modelled.",
	2: "Spatial: shares the shooter-lane trigger point; the table's autoplunger has no object of its own.",
	3: "Spatial: the mean of the four Baby drop-target walls; the reset coil body is not modelled.",
	4: "Spatial: projected onto the ball saver post wall CPC, not the coil body.",
	12: "Spatial: projected onto the ball saver post wall CPC, not the coil body.",
	9: BUMPER_NOTE, 10: BUMPER_NOTE, 11: BUMPER_NOTE,
	14: "Spatial: the table's LeftFlipperSmall pivot; the upper-left flipper is driven by this coil.",
	19: "Spatial: the table's CastleGuardsw wall on the left ramp, the gate this trip coil serves; the coil body is not modelled.",
	20: "Spatial: the stored position of the table's Donkey figure primitive, not the stepper motor.",
	17: MINI_NOTE, 18: MINI_NOTE, 21: MINI_NOTE,
}
COIL_GENERIC = "Spatial anchor: the mechanism object the coil drives, not a winding or coil-body centre."
INSERT_NOTE = ("Spatial: projection. DR.7 draws this lamp as a black box (a lamp below the playfield) at the insert it lights; the table models no bulb or socket under "
               "the playfield, so the placement is the stored centre of the insert light the script binds to this lamp, which is textured with the playfield art and "
               "draws no bulb mesh: the insert's position in the table, not a measured socket. A projection is not checked against the drawing.")
LAMP_NOTES: dict[int, str] = {
	61: "Spatial: one placement per LED module: the table lights l61 in the top bumper and l61a in the bottom bumper from lamp 61, matching the two modules the bumper page lists; both are bulb lights that draw their bulb mesh. DR.7 draws a single white box 61 (a lamp above the playfield), so the drawing cannot check the two modules separately and both stay observed.",
	68: ("Spatial: projection. DR.7 draws this lamp as a white box on its mini-playfield inset; the table models no bulb or socket under the mini-playfield's insert, so the placement is the stored centre "
	     "of the insert light l68 the script binds to this lamp, which is textured with the mini-playfield art and draws no bulb mesh: the insert's position, not a measured socket. " + MINI_NOTE),
	69: ("Spatial: projection. DR.7 draws this lamp as a black box (below the playfield) at the ball saver post, which it lights from inside; the table models no bulb, so the placement is the "
	     "stored position of the CenterPost primitive whose images the script fades from lamp 69 (its mesh is centred on that position and neither rotated nor translated): the post's position, not a measured socket."),
	70: ("Spatial: projection. The table's l70 light, which the script binds to lamp 70 (DR.7's white box 70, the Donkey spot light above the playfield); it draws no bulb mesh and the table models no "
	     "lamp housing for it, so the point is where the table lights from, not a measured socket."),
}
LED_NOTE = ("Spatial: projection. The LED sits on the mini-playfield lamp PCB under the mini-playfield art; the table models no LED, so the placement is the table's LED object lying on this printed "
            "letter of the art, which the script binds to this lamp: the letter's position, not a measured LED. The table lays the mini-playfield over the upper right of the main playfield.")
DOME_NOTE = ("Spatial: the centre of the table's {dome} dome primitive, the {where} flash lamp's yellow dome (its flap2 mesh is centred on the stored position and neither rotated nor translated). "
             "The script fades {lights} from this flash: {inner}, the small light inside the dome, lies within five units of its centre, and the two larger lights are glow helpers in front of and behind it.")
PROJECTED_FLASHER_NOTE = ("Spatial: projection. The table's {light} light, which the script fades from this flash, at {where}; the table models no dome or socket for this flash, "
                          "so the point is where the table lights it, not a measured socket. The DR.9 coil and flash-lamp page is not fitted.")
FLASHER_NOTES: dict[int, str] = {
	23: DOME_NOTE.format(dome="f23p", where="lower-left", lights="F23, F23a and F23b", inner="F23b"),
	29: PROJECTED_FLASHER_NOTE.format(light="F29", where="the Fiona figure"),
	30: PROJECTED_FLASHER_NOTE.format(light="F30", where="the right orbit"),
	31: PROJECTED_FLASHER_NOTE.format(light="F31", where="the pop bumpers"),
	32: DOME_NOTE.format(dome="f32p", where="lower-right", lights="F32, F32a and F32b", inner="F32b"),
}
BACK_PANEL_NOTE = ("Spatial: no placement. The retained table draws this flash with the Flasher glow sprite {sprite} and models its dome as the primitive {dome} ({colour}) on the upright back panel. "
                   "The back-panel assembly drawing (PDF page 113) puts the Q25 green, Q26 yellow and Q27 clear covers in that order from left to right as the player sees them, as the table's domes stand, "
                   "but the dome has not been reconciled with that elevation drawing, and the DR.9 coil and flash-lamp page is not fitted, so its position stays unresolved.")
UNPLACED_FLASHER_NOTES: dict[int, str] = {
	25: BACK_PANEL_NOTE.format(sprite="F25", dome="f25P", colour="green"),
	26: BACK_PANEL_NOTE.format(sprite="F26", dome="f26P", colour="yellow"),
	27: BACK_PANEL_NOTE.format(sprite="F27", dome="f27P", colour="clear"),
	28: "Spatial: no placement. The retained table draws this flash only as the Flasher glow sprites F28 and F28a at the Magic Mirror, which mark no bulb, and the DR.9 coil and flash-lamp page is not fitted.",
}


def _append(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = (physical.get("notes", "") + " " + text).strip()


def attach(definition: dict[str, Any], seed: dict[str, Any]) -> dict[str, int]:
	"""Add spatial records to the definition's devices in place; returns counts for the report."""
	counts = {"located": 0, "not_applicable": 0}
	refs = (TABLE, MANUAL)
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if group == "pinmame.input.dip":
			device["spatial"] = not_applicable("dip_switch", MANUAL)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL)
		elif 1 <= address <= 64 and address in SWITCH_OBJECTS:
			device["spatial"] = located(f"placement.switch-{address}.sensor", "sensor", seed, SWITCH_OBJECTS[address], *refs, SCRIPT)
			if address in SWITCH_NOTES:
				_append(device, SWITCH_NOTES[address])
		elif 1 <= address <= 64:
			if address in CABINET_SWITCHES:
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif address in (83, 81):
			device["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		else:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for device in definition["outputs"]:
		address = device["binding"]["device"]
		group = device["binding"]["group"]
		if device["kind"] == "virtual":
			device["spatial"] = not_applicable("virtual", CORE)
		elif device["availability"] == "unused":
			device["spatial"] = not_applicable("unused", MANUAL if group == "pinmame.output.lamp" else CORE)
		elif group == "physical.output.ticket":
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif group == "pinmame.output.solenoid":
			if address in COIL_OBJECTS:
				device["spatial"] = located(f"placement.coil-{address}.effect", "effect", seed, COIL_OBJECTS[address], *refs, SCRIPT)
				_append(device, COIL_NOTES.get(address, COIL_GENERIC))
			elif address in FLASHER_OBJECTS:
				device["spatial"] = located(f"placement.flasher-{address}.emitter", "emitter", seed, FLASHER_OBJECTS[address], *refs, SCRIPT)
				_append(device, FLASHER_NOTES[address])
			elif address in CABINET_COILS:
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			elif device["kind"] == "flasher":
				_append(device, UNPLACED_FLASHER_NOTES[address])
		elif group == "pinmame.output.lamp":
			if address in LAMP_OBJECTS:
				names = LAMP_OBJECTS[address]
				suffixes = [""] if len(names) == 1 else [f"-{name.split('.')[1].lower()}" for name in names]
				placements = []
				for name, suffix in zip(names, suffixes):
					x, y = point(seed, name)
					placements.append(placement(f"placement.lamp-{address}{suffix}.emitter", "emitter", x, y, *refs, SCRIPT))
				device["spatial"] = {"status": "observed", "placements": placements}
				_append(device, INSERT_NOTE if address in INSERT_LAMPS else LAMP_NOTES[address])
			elif address in LED_OBJECTS:
				device["spatial"] = located(f"placement.lamp-{address}.emitter", "emitter", seed, LED_OBJECTS[address], *refs, SCRIPT)
				_append(device, LED_NOTE)
			elif address in (1, 2):
				device["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	for display in definition["displays"]:
		# the 128x32 DMD sits in the backbox (backbox parts list), and PinMAME publishes it as the game's display
		display["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)
	for device in definition["inputs"] + definition["outputs"] + definition["displays"]:
		spatial = device.get("spatial")
		if spatial:
			counts["located" if "placements" in spatial else "not_applicable"] += 1
	return counts


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Write the committed spatial seed from the retained table extraction.")
	parser.add_argument("--vpx-root", required=True, type=Path, help="working-root vpx-sources/stern/shrek-2008")
	parser.add_argument("--write", action="store_true", required=True)
	arguments = parser.parse_args()
	digest = write_seed(arguments.vpx_root)
	print(f"wrote {SEED_PATH.relative_to(ROOT)} with {len(json.loads(SEED_PATH.read_text(encoding='utf-8'))['objects'])} objects, extraction manifest {digest}")

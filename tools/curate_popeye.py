"""Reproduce the Popeye Saves the Earth (Bally 1994) definition from reviewed evidence.

The tables, excerpts, photo register and runtime extract are repository inputs. The external roots are
optional for --check and --regenerate and mandatory for --verify-evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any

import popeye_data as data
import popeye_spatial as spatial
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = spatial.GAME.definition
AUTHOR_READY = Path("machines/author-ready/bally/popeye-saves-the-earth-1994.json")
SEED = Path("tools/seeds/bally/popeye-saves-the-earth-1994.json")
KNOWLEDGE = Path("knowledge/bally/popeye-saves-the-earth-1994.md")
REPORT = Path("reports/spatial/bally/popeye-saves-the-earth-1994.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/bally/popeye-saves-the-earth-lx5-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.popeye-saves-the-earth"
PROFILE = "controller-profile.pinmame-wpc-dcs"
MANUAL, PARTS, TABLE, PHOTOS, ROTISSERIE, IPDB_PHOTO, BLANK = spatial.MANUAL, spatial.PARTS, spatial.TABLE, spatial.PHOTOS, spatial.ROTISSERIE, spatial.IPDB_PHOTO, spatial.BLANK
SCRIPT = "vpx-script.popeye-saves-the-earth.jpj-mfuegemann-team-pp-1.1"
RUN = "runtime.popeye-saves-the-earth.lx5-service-and-gameplay"
MANUAL_FILE, PARTS_FILE = "Bally_1994_Popeye_Saves_the_Earth_Manual.pdf", "Bally_1994_Popeye_Saves_the_Earth_Parts_List.txt"
MANUAL_SHA256 = "68b15c5771b873b8f949ec7b7782351db0544212ecda27e53b11f832f1265a53"
MANUAL_ACQUIRED = "2027-01-01T20:00:14.563169+00:00"
PARTS_SHA256 = "6b46ad6e396808e19f22458968d3bccd9a2bfcba722d1c9688daf11f03d4a86a"
PARTS_ACQUIRED = "2027-01-01T20:00:58.996654+00:00"
TABLE_ACQUIRED = "2027-01-01T22:45:42Z"
TABLE_CREDIT = "JPJ and Team PP, after the VP9 table by mfuegemann, with flipper primitives by Zany, as the script names them"
GI_PAGE, GI_CROP = 134, (0.11, 0.48, 0.53, 0.885)
GI_DERIVATION = f"{MANUAL_FILE} page 134, crop box 0.11,0.48,0.53,0.885, scanned page rendered at its native resolution (embedded image xref 665, 1706px across 8.53in), rendered at 200 dpi, grayscale, 718x876 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "01dc3c90e1f48fe26be9c754ae0e541f37e8c288c4ee79048e5a2300cf6ddcc8",
	"general-illumination.webp": "66ffc8571cd018c3efae90757e8a81b9e420f5cf3b0d995d4ab85fc9ae4c38ec",
	"lamp-matrix.md": "dc4d738b3e3dff8ca543917da2bc33b48f836faa174433fb75e350864a3113f0",
	"operation-and-mechanisms.md": "6f7f59b8ee37556d1d5b7af011ae1e222c4d48aae7529da1ce0eae47e5532dff",
	"owner-photographs.md": "15180737b3c85c88c484c5926c23b3c03e3148d84a74f8ada7009ec4f2e81633",
	"pinmame-contract.md": "a90b053956bae5636c6a290ba7ad722d21d74f4c38dae00dad4d00db108777a8",
	"script-contract.md": "7bbc24606238427e480474c592e45996b33abca14b20a9110722434ed1a49f9d",
	"solenoid-table.md": "b2d51fce512c927ef4100d5746f7ce0a348752376829c04a9864ece3855a6d89",
	"spatial-method.md": "f85d0893d50225702d26b738c923aadb7dab7de0a6b1fee71e05ef9babdedbe1",
	"switch-locations.md": "d2412a34c9cf3d62b476519bf233deee0b6eecd08c2d1e35e6184d80ffd39e0c",
	"switch-matrix.md": "136092cbab227cf5d2ab135701bd97aa2ccfc84d7f09a40d9fc7adda2b2cb6ac",
}
CPU_BOARD = "WPC CPU Board A-12742-50022"
DRIVER_BOARD = "WPC Power Driver Board A-12697-3"
FLIPPER_BOARD = "Fliptronic II Board A-15472-1"

CABINET_SWITCHES = {12: "cabinet.buy-in", 13: "cabinet.start", 14: "cabinet.tilt", 21: "cabinet.slam-tilt", 22: "cabinet.coin-door", 23: "cabinet.launch", 24: None}
LOCATIONS = {12: "cabinet front, right", 13: "cabinet front, left", 14: "cabinet interior", 21: "coin door interior", 22: "coin door frame", 23: "cabinet front, right", 24: "coin door interface board"}
# The light barriers that PinMAME inverts: public 1 is a broken beam.
BARRIERS = (*range(31, 38), 46, 47, 48, *range(51, 58), 81, 82, 83)
BARRIER_NOTE = "The clear beam keeps the matrix contact closed. PinMAME inverts the address: public 1 is a broken beam."
LANE_NOTE = "One of the three rear lanes O-Y-L."
POP_NOTE = "One of the three standup targets P-O-P on the left side, 71 at the rear and 73 in front. All three light a spinach can."
EYE_NOTE = "One of the three standup targets E-Y-E on the right side below the wheel's ramp, 26 at the rear and 28 in front. All three light a spinach can."
CODE_NOTE = "One of the three light barriers on the wheel's encoder board. A code disc below the wheel breaks them in eight patterns, one for each hole."
ANIMAL_NOTE = "At the gate of one of the five pens on the animal ramp. From the rear: 68 rhino, 67 panda, 66 leopard, 65 eagle, 64 dolphin."
TROUGH_NOTE = "A ball in the trough breaks the beam. Six balls lie on 51, next to the exit, to 56 at the left end."
SWITCH_NOTES = {
	11: LANE_NOTE, 15: LANE_NOTE, 42: LANE_NOTE,
	12: "The button for a further ball at the end of the game.",
	14: "The third closure ends the ball.",
	16: "The ROM fires solenoid 9 from it.", 17: "The ROM fires solenoid 10 from it.", 18: "The ROM fires solenoid 11 from it. This bumper stands in front of the other two, behind Bluto's head.",
	22: "Closed (public 1) in normal play. With the door open the service buttons work.",
	23: "The ROM fires solenoid 3 from it. The machine has no plunger.",
	24: "A contact that is always closed, for the switch test. Hold it at 1.",
	25: "At the rear of the left loop.",
	**dict.fromkeys((26, 27, 28), EYE_NOTE), **dict.fromkeys((71, 72, 73), POP_NOTE),
	31: "A ball in the left popper. The ROM fires solenoid 2 from it.", 32: "A ball in the right popper. The ROM fires solenoid 1 from it.",
	33: "In the right loop.", 34: "Where the centre ramp begins to climb, at the left.", 35: "At the ramp's far end on the right, before the wire ramp to the right flipper lane.",
	36: "A ball at the foot of the escalator. The ROM fires solenoid 8 from it.",
	37: "The ball falls out of the wheel through it. The ROM stops the motor and reads 46, 47 and 48 for the award.",
	38: "The right one of the two targets SEA and HAG.", 58: "The left one of the two targets SEA and HAG.",
	41: "Two standup targets on the upper playfield, wired to one address.",
	43: "The third ball in the lock closes it.", 44: "The second ball in the lock closes it.", 45: "The first ball in the lock closes it.",
	46: CODE_NOTE, 47: CODE_NOTE, 48: CODE_NOTE,
	**dict.fromkeys(range(51, 57), TROUGH_NOTE),
	57: "Above the trough's exit. A ball breaks it on the way to the shooter lane, or when it sticks there.",
	61: "One of the two targets at Bluto's cheeks. Both light the lock.", 62: "One of the two targets at Bluto's cheeks. Both light the lock.",
	63: "At the upper end of the escalator, where the ball enters the upper playfield.",
	64: ANIMAL_NOTE, 65: ANIMAL_NOTE, 67: ANIMAL_NOTE, 68: ANIMAL_NOTE,
	66: f"{ANIMAL_NOTE} The manual and the prototype ROM call it Animal Tiger; the later ROMs and the lamp say leopard.",
	76: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 12 from it.",
	77: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 13 from it.",
	81: "In the hole at the right of the upper playfield. The ball falls through it onto the wire ramp to the wheel, and the ROM starts the motor 17.",
	82: "Behind the wall of the upper centre ramp, between the left and the middle doorway. By the drawing a ball from the middle or the right doorway passes it on the way to 88.",
	83: "Behind the wall of the upper centre ramp, between the middle and the right doorway. By the drawing only a ball from the right doorway passes it.",
	84: "In the ramp from the upper playfield's left shot down to the animal ramp.",
	86: "A ball in the shooter lane.",
	87: "A ball that solenoid 16 let out of the lock lies on it. The ROM fires solenoid 6 from it.",
	88: "At the left rear of the upper playfield, where the balls from the three doorways come out.",
}
SOLENOID_NOTES = {
	1: "Throws the ball out of the right popper, a hole at the right rear corner. The ROM fires it from 32. The assembly page prints AE-24-900.",
	2: "Throws the ball out of the left popper onto the animal ramp. The ROM fires it from 31.",
	3: "Shoots the ball from the shooter lane up the wire ramp into the wheel. The ROM fires it from the launch button.",
	4: "Moves the five kickers of the animal ramp together. The ROM fires it with the left flipper button while a ball is on that ramp: after solenoid 2, or after 84.",
	5: "Lifts the ball at 51 out of the trough into the shooter lane.",
	6: "Kicks the ball at 87 out of Bluto's mouth. The ROM fires it from 87.",
	7: "The solenoid table has it in the backbox. The board list sends its wire to the playfield.",
	8: "Shoots the ball up the escalator to the upper playfield. The ROM fires it from 36.",
	9: "The ROM fires it from 16.", 10: "The ROM fires it from 17.", 11: "The ROM fires it from 18.",
	12: "The ROM fires it from 76.", 13: "The ROM fires it from 77.",
	14: "Opens the one-way gate at the left rear, so that a ball from the right loop runs all the way round. On from 33 until 25.",
	15: "Opens the one-way gate at the right rear, so that a ball from the left loop runs all the way round. On from 25 until 33.",
	16: "Lets the balls of the lock out one at a time.",
	17: "Turns the skill wheel through the Motor EMI Board A-15542. On from the serve, and from 81, until 37. The manual feeds it from Red-White; the ROM's test names Violet-Green instead.",
	18: "Two bulbs on the playfields: a #906 below the left cover of the upper playfield and a #89 under the arrow before the left popper.",
	19: "One playfield bulb (#89) under the arrow of the right loop and one (#906) in the backbox.",
	20: "Two bulbs on the playfields: a #906 below the right cover of the upper playfield and a #89 under the Fight Bluto arrow.",
	21: "One playfield bulb (#89) under the arrow of the left loop and one (#906) in the backbox.",
	22: "Two #906 bulbs at the animal ramp, under the red dome at the left rear and the blue dome at the left edge, and one in the backbox.",
	23: "The #906 bulb under the red dome beside the skill wheel and one in the backbox. The location drawing prints 26 at this dome and leaves 23 out; the parts list gives the dome a #906 bulb, which is 23.",
	24: "The #906 bulb under the blue dome on the back panel and one in the backbox.",
	26: "One playfield bulb (#89) under the arrow of the centre ramp and one (#906) in the backbox. The location drawing prints 26 at the wheel's dome instead, which is 23.",
	27: "Two playfield bulbs, a #89 under the Lockjaw arrow and one in Bluto's nose, and one (#906) in the backbox. The parts list gives the nose a #906 in the bracket A-17817.",
	28: "The #906 bulb under the yellow dome beside the right loop and one in the backbox.",
}
TABLE_PIN_NOTE = " The solenoid table prints {pin} for the backbox; the wiring page and the board list agree on the pins given here."
FLIPPER_PIN_NOTE = "The supply pin is that of the two circuit drawings. The solenoid table and the board list name other pins of the same connector for the same wire."
LAMP_NOTES = {
	27: "The manual and the prototype ROM write Katsup.",
	48: "The manual and the prototype ROM call it Rescue Olive.",
	56: "The ROM calls it RAMP JACKPOT.",
	63: "The matrix exchanges the names of 63 and 64. The lamp list, the drawing and the ROM agree on this one.",
	64: "The matrix exchanges the names of 63 and 64. The lamp list, the drawing and the ROM agree on this one.",
	**{n: "In one of the three doorways of the upper centre ramp." for n in (76, 77, 78)},
}
ANIMAL_LAMPS = (62, 67, 68, 73, 75)
BAYONET = {*range(43, 49), 51, 52, *range(56, 59), 61, *range(63, 67), 76, 77, 78, 81, 82, 85}
LAMP_LOCATIONS = {71: "backbox", 72: "backbox", 74: "backbox", 86: "in the buy-in button", 87: "in the launch button", 88: "in the start button"}
COUNT_NOTE = "The parts list counts 29 sockets of this kind and two on a cable for the main playfield, both strings together. Photographs of undersides show 26, 15 on the left and 11 on the right; five are not placed. The jet bumpers have three #555 bulbs of their own, which are not placed either."
GI_NOTES = {
	0: f"{COUNT_NOTE} No feed wire could be followed, so the sockets are divided between the two strings at the middle of the playfield.",
	1: f"{COUNT_NOTE} No feed wire could be followed, so the sockets are divided between the two strings at the middle of the playfield.",
	4: "The parts list gives the upper playfield eight sockets A-11905, of which the lamps 76 to 78 take three, and four A-17826: nine for this string. They stand below white covers. The string also goes to the coin door.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower().replace("'", "")).strip("-")


def device(identifier: str, label: str, kind: str, channel: str, address: int, availability: str, refs: tuple[str, ...], *, printed: str | None = None, **extra: Any) -> dict[str, Any]:
	names = [{"namespace": f"pinmame.{channel}", "value": value} for value in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
	if printed is not None:
		names.append({"namespace": "manual.address", "value": printed})
	group = f"pinmame.{'input' if channel in ('switch', 'dip') else 'output'}.{channel}"
	return {"id": identifier, "label": label, "kind": kind, "availability": availability, "binding": {"group": group, "device": address}, "provenance": prov(*refs), "aliases": names, **extra}


def _matrix_wiring(address: int) -> dict[str, Any]:
	column, row = divmod(address, 10)
	(drive_wire, drive_pin, drive_chip), (return_wire, return_pin, return_chip) = data.SWITCH_COLUMNS[column], data.SWITCH_ROWS[row]
	if address in CABINET_SWITCHES:
		drive_pin, return_pin = data.SWITCH_CABINET_COLUMNS[column], data.SWITCH_CABINET_ROWS[row]
	return {"board": CPU_BOARD, "drive_wire": drive_wire, "drive_connection": drive_pin, "driver_transistor": drive_chip, "return_wire": return_wire, "return_connection": return_pin, "return_component": return_chip}


def build_inputs() -> list[dict[str, Any]]:
	items = []
	for n, (label, wire, pin) in data.DEDICATED.items():
		coin = n <= 4
		items.append(device(f"switch.{slug(label)}", label, "switch", "switch", n, "used", (MANUAL, PROFILE), printed=f"D{n}", normally_closed=False, roles=["cabinet.coin" if coin else "cabinet.service"],
			physical={"switch_type": "microswitch" if coin else "button", "location": "coin door"}, spatial=na("cabinet_or_service", MANUAL, PROFILE), wiring={"board": CPU_BOARD, "drive_wire": wire, "drive_connection": pin}))
	for address, (label, kind, part) in data.SWITCHES.items():
		where = f"Switch matrix column {address // 10}, row {address % 10}."
		note = " ".join(filter(None, (where, SWITCH_NOTES.get(address), BARRIER_NOTE if address in BARRIERS else None)))
		physical: dict[str, Any] = {"switch_type": kind, "part_number": part, "notes": note}
		extra: dict[str, Any] = {"physical": physical, "wiring": _matrix_wiring(address), "normally_closed": address in BARRIERS or address == 24}
		refs = [MANUAL, CORE, RUN]
		if address in CABINET_SWITCHES:
			physical["location"] = LOCATIONS[address]
			extra["spatial"] = na("constant" if address == 24 else "cabinet_or_service", MANUAL)
			if CABINET_SWITCHES[address]:
				extra["roles"] = [CABINET_SWITCHES[address]]
		else:
			refs.append(SCRIPT)
			physical["quantity"] = 2 if address in (41, 76, 77) else 1
		if address in (22, 24, *range(51, 57)):
			extra["initial_active"] = True
		if address == 24:
			extra["constant_active"] = True
		items.append(device(f"switch.{slug(label)}", label, "constant" if address == 24 else "switch", "switch", address, "used", tuple(refs), printed=str(address), **extra))
	for n, (printed, label, kind, part, wire, pin) in data.FLIPPER_COLUMN.items():
		level, side = ("upper" if n > 114 else "lower"), ("right" if n in (111, 112, 115, 116) else "left")
		button, coils = kind == "opto", {"lower right": "45 and 46", "lower left": "47 and 48", "upper right": "33 and 34", "upper left": "35 and 36"}[f"{level} {side}"]
		if button:
			note = f"Public 1 is the pressed button, and the contact that the board sees rests open. The ROM drives {coils} from it"
			note += " only while a ball is on the upper playfield." if level == "upper" else "."
			note += " It is the second light barrier on the same cabinet button." if level == "upper" else " It also fires 4 while a ball is on the animal ramp." if side == "left" else ""
			note += f" The switch matrix prints {'Blue-Violet' if n == 112 else 'Black-Yellow'} for the wire; four wiring pages agree on the one given here." if side == "right" else ""
		else:
			note = f"PinMAME closes it by itself from the coils {coils}."
		items.append(device(f"switch.generic-{n}", label, "switch", "switch", n, "used", (MANUAL, CORE, PROFILE, RUN), printed=printed, normally_closed=False,
			roles=[f"flipper.{level}.{side}.button" if button else f"internal.flipper.{level}.{side}.eos"], spatial=na("cabinet_or_service" if button else "internal_nonvisual", MANUAL),
			physical={"switch_type": kind, "part_number": part, "location": "cabinet side" if button else "flipper assembly", "notes": note}, wiring={"board": FLIPPER_BOARD, "drive_wire": wire, "drive_connection": pin}))
	for n in range(1, 9):
		items.append(device(f"switch.dip-{n}", f"CPU Board DIP {n}", "dip_switch", "dip", n, "used", (MANUAL, PROFILE), spatial=na("dip_switch", MANUAL, PROFILE), physical={"switch_type": "dip", "location": CPU_BOARD}))
	return items


def _solenoids() -> list[dict[str, Any]]:
	items = []
	for n, (label, kind, wire, pins, transistor, part, assembly, (supply_wire, supply_pin, volts)) in data.SOLENOIDS.items():
		physical: dict[str, Any] = {"part_number": part, "quantity": sum(data.FLASHER_BULBS.get(n, (1, 0))), "notes": SOLENOID_NOTES[n]}
		if assembly:
			physical["assembly_part_number"] = assembly
		if n in data.TABLE_PINS:
			physical["notes"] += TABLE_PIN_NOTE.format(pin=data.TABLE_PINS[n])
		extra: dict[str, Any] = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "control_wire": wire, "control_connection": pins, "driver_transistor": transistor,
			"power_wire": supply_wire, "power_connection": supply_pin, "nominal_voltage_v": volts, "voltage_type": "dc"}}
		refs = [MANUAL, CORE, RUN] + ([SCRIPT] if n not in range(9, 14) else []) + ([PARTS] if n in (23, 26, 27) else []) + ([PHOTOS] if kind == "flasher" else [])
		if n == 7:
			extra["spatial"], extra["roles"], physical["location"] = na("cabinet_or_service", MANUAL), ["cabinet.knocker"], "backbox"
		items.append(device(f"solenoid.{slug(label)}", label, kind, "solenoid", n, "used", tuple(refs), printed=f"{n:02}", **extra))
	items.append(device("solenoid.unused-25", "Unused Solenoid 25", "flasher", "solenoid", 25, "unused", (MANUAL, CORE, RUN), printed="25", spatial=na("unused", MANUAL), wiring={"board": DRIVER_BOARD, "control_wire": "Blue-Brown", "driver_transistor": "Q26"},
		physical={"notes": "The solenoid table and the wiring page print Not Used, without a pin. The ROM's tests skip it, and no run moved it."}))
	for n in (29, 30):
		items.append(device(f"solenoid.state-{n}", f"WPC State Channel {n}", "virtual", "solenoid", n, "used", (CORE, PROFILE), roles=["internal.wpc-state"], spatial=na("virtual", CORE, PROFILE),
			physical={"notes": f"PinMAME mirrors bit {n - 24} of WPC_GILAMPS here, an output at connector J111. Nothing on this machine uses it."}))
	items.append(device("solenoid.state-31", "Game-On State", "virtual", "solenoid", 31, "used", (CORE, PROFILE, RUN), roles=["internal.wpc-state"], spatial=na("virtual", CORE, PROFILE),
		physical={"notes": "Bit 7 of WPC_GILAMPS. On while a game runs, off in attract mode and after a tilt. The board of this generation drives the flippers itself, so no relay hangs on it."}))
	items.append(device("solenoid.state-32", "Unused WPC State Output 32", "virtual", "solenoid", 32, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": "Always zero on this generation."}, spatial=na("virtual", CORE, PROFILE)))
	for n, (label, role, wire, pin, transistor, part, assembly, supply_wire, supply_pin) in data.FLIPPER_COILS.items():
		power = n % 2 == 1
		upper = " The ROM moves the upper flippers only while a ball is on the upper playfield." if n < 37 else ""
		items.append(device(f"solenoid.{slug(label)}", label, "coil", "solenoid", n, "used", (MANUAL, CORE, PROFILE, RUN, SCRIPT), roles=[] if power else [role],
			physical={"part_number": part, "assembly_part_number": assembly, "quantity": 1, "notes": f"The {'strong' if power else 'holding'} winding of the coil.{upper} {FLIPPER_PIN_NOTE}"},
			wiring={"board": FLIPPER_BOARD, "control_wire": wire, "control_connection": pin, "driver_transistor": transistor, "power_wire": supply_wire, "power_connection": supply_pin, "nominal_voltage_v": 50, "voltage_type": "dc"}))
	for n in range(37, 45):
		items.append(device(f"solenoid.unused-{n}", f"Unused WPC Output {n}", "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], spatial=na("virtual", CORE, PROFILE),
			physical={"notes": "This generation has no board with these outputs, and PinMAME returns zero."}))
	for n, label, note in ((49, "Unused Simulator Shooter Channel 49", "PinMAME's simulator uses it for the plunger."), (50, "Unused Reserved WPC Output 50", "A gap before PinMAME's custom outputs, of which this game has none.")):
		items.append(device(f"solenoid.unused-{n}", label, "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	return sorted(items, key=lambda item: item["binding"]["device"])


def _lamps() -> list[dict[str, Any]]:
	items = []
	for address, label in data.LAMPS.items():
		column, row = divmod(address, 10)
		(drive_wire, drive_pin, column_driver), (return_wire, return_pin, row_driver) = data.LAMP_COLUMNS[column], data.LAMP_ROWS[row]
		drive_pin, return_pin = data.LAMP_PINS.get(address, (drive_pin, return_pin))
		note = "At one of the five pens on the animal ramp." if address in ANIMAL_LAMPS else LAMP_NOTES.get(address)
		physical: dict[str, Any] = {"quantity": 1, "part_number": "24-6549 (#44)" if address in BAYONET else "24-8768 (#555)", "notes": " ".join(filter(None, (f"Lamp matrix column {column}, row {row}.", note)))}
		extra: dict[str, Any] = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin,
			"driver_transistor": f"{column_driver} / {row_driver}", "nominal_voltage_v": 18, "voltage_type": "dc"}}
		if address in data.BOARDS:
			physical["assembly_part_number"] = data.BOARDS[address]
		refs = [MANUAL, CORE, RUN]
		if address in LAMP_LOCATIONS:
			button = address > 80
			physical["location"], extra["spatial"] = LAMP_LOCATIONS[address], na("cabinet_or_service", MANUAL)
			extra["roles"] = [f"cabinet.{'button-lamp' if button else 'insert-panel'}"]
			if button:
				physical["part_number"] = data.SWITCHES[{86: 12, 87: 23, 88: 13}[address]][2]
		else:
			refs.append(SCRIPT)
		items.append(device(f"lamp.{slug(label)}", label, "lamp", "lamp", address, "used", tuple(refs), printed=str(address), **extra))
	return items


def _strings() -> list[dict[str, Any]]:
	items = []
	for n, (label, feed, feed_pins, back, back_pins, triac, fuse, bulb) in data.STRINGS.items():
		physical: dict[str, Any] = {"part_number": bulb}
		note = f"Fuse {fuse}. The solenoid table exchanges the connectors J120 and J121; the board list, the circuit drawing and the ROM agree on the pins given here."
		extra: dict[str, Any] = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "drive_wire": feed, "drive_connection": feed_pins, "return_wire": back, "return_connection": back_pins, "driver_transistor": triac, "nominal_voltage_v": 6.3, "voltage_type": "ac"}}
		refs = [MANUAL, CORE, RUN]
		if n == 1:
			note += " The board list prints White-Violet at J120-8; the solenoid table and the ROM say White-Orange."
		if n in GI_NOTES:
			refs += [PARTS, PHOTOS]
			note += " " + GI_NOTES[n]
			physical["location"] = "upper playfield and coin door" if n == spatial.UPPER_STRING else "playfield"
			physical["quantity"] = 9 if n == spatial.UPPER_STRING else len(spatial.ILLUMINATION[n])
			if n == spatial.UPPER_STRING:
				note += f" {spatial.UPPER_REASON}. {spatial.RESOLUTION}."
		else:
			physical["location"] = "backbox"
			note += " The manual gives no count of its bulbs."
			extra["roles"], extra["spatial"] = ["cabinet.insert-panel"], na("cabinet_or_service", MANUAL)
		physical["notes"] = note
		items.append(device(f"gi.{slug(label)}", label, "gi", "gi", n, "used", tuple(refs), printed=f"0{n + 1}", **extra))
	return items


def build_outputs() -> list[dict[str, Any]]:
	return _solenoids() + _lamps() + _strings()


def build_displays() -> list[dict[str, Any]]:
	return [{"id": "display.dmd", "label": "128x32 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE, RUN)}]


MECHANISMS: tuple[tuple[str, str, str, str, tuple[int, ...], tuple[int, ...], str], ...] = (
	("trough", "Six-Ball Trough", "kicker", "A-16765", (5,), (51, 52, 53, 54, 55, 56, 57, 86),
		"Six balls lie below the apron in front of six light barriers, 51 next to the exit to 56 at the left end, where a drained ball falls in. Solenoid 5 lifts the ball at 51 past 57 into the shooter lane, 86. At power-on 51 to 56 are 1 and 57 is 0."),
	("ball-shooter", "Ball Shooter", "kicker", "A-14525", (3,), (86, 23),
		"A coil instead of a plunger. The launch button 23 fires it, and the ball runs up a wire ramp into the skill wheel."),
	("skill-wheel", "Skill Wheel", "rotary", "A-17623", (17,), (46, 47, 48, 37),
		"A plate with eight round holes that motor 17 turns in a transparent ring at the right. Balls come from the shooter lane and from the upper playfield's exit. A ball falls into one of the holes and rides round until it drops through the opening below and breaks 37. "
		"A code disc on the same shaft runs through the light barriers 46, 47 and 48 of the encoder board A-17069, with one code for each hole. The ROM reads the code when 37 breaks, gives its award and stops the motor. "
		"The codes 46-47-48 in public levels, in the order of the wheel's label clockwise from above: 000 10 Million, 010 Lite Lock, 001 Spinach Can, 011 Oyl, 100 Spot Animal, 110 2 Million, 101 Spot Item, 111 100,000. PinMAME does not turn the wheel; a recreation writes the three levels while 17 is on."),
	("lock", "Lock in Bluto's Mouth", "other", "A-17505", (16, 6), (45, 44, 43, 87),
		"A three-ball lock below the playfield, entered through Bluto's mouth. The balls close 45, then 44, then 43. With the third one the ROM starts the multiball: solenoid 16 lets one ball at a time roll to 87, and solenoid 6 kicks it out of the mouth. After the first and the second ball the ROM serves another one with 5."),
	("left-popper", "Left Popper", "kicker", "A-17180", (2,), (31,),
		"A hole at the left rear. Solenoid 2 throws the ball up onto the animal ramp."),
	("animal-ramp", "Animal Ramp with Five Kickers", "other", "A-17560", (4,), (114, 84, 68, 67, 66, 65, 64),
		"A blue ramp along the left edge. The ball comes from the left popper or, past 84, from the upper playfield and rolls to the front along five pens. Solenoid 4 pushes one bracket with five fingers, and the finger behind the ball knocks it sideways through the gate of the pen beside it: 68 rhino, 67 panda, 66 leopard, 65 eagle, 64 dolphin from the rear to the front. "
		"The player aims with the left flipper button. The ROM fires 4 from 114 only while it expects a ball on the ramp. A ball that is not kicked leaves at the front end, above the left flipper lane. The ROM calls the coil Animal Diverter."),
	("right-popper", "Right Popper", "kicker", "A-17258", (1,), (32,),
		"A hole at the right rear. Solenoid 1 throws the ball out onto a wire ramp."),
	("escalator", "Escalator", "kicker", "A-17774", (8,), (36, 63),
		"A steep blue ramp at the right. The ball rolls to 36 at its foot, solenoid 8 shoots it up, and it enters the upper playfield over 63."),
	("loop-gates", "Two Loop Gates", "gate", "A-17797-1 / A-17797-2", (14, 15), (25, 33),
		"One-way gates at the two ends of the rear arch. After 33 the ROM opens the left one, 14, until the ball reaches 25; after 25 it opens the right one, 15, until the ball reaches 33. So a loop shot runs all the way round in both directions."),
	("centre-ramp", "Centre Ramp", "other", "", (), (34, 35),
		"The entrance stands left of the middle. The ramp climbs past 34, runs round the rear of the playfield to 35 at the right and ends in a wire ramp to the right flipper lane. It has no coil."),
	("upper-playfield", "Upper Playfield", "other", "", (), (63, 41, 82, 83, 88, 84, 81),
		"A small playfield above the rear lanes and two of the jet bumpers, with a window in the middle and two flippers of its own. The escalator brings the ball over 63. A short ramp in the middle leads through three doorways, where the ball hunts for Swee'Pea; behind the wall it passes 83 and 82, depending on the doorway, and comes back over 88. "
		"The left shot goes over 84 down to the animal ramp, and 41 is a bank of two targets beside it. The right shot falls through 81 onto the wire ramp to the wheel. Between the flippers is a hole to the main playfield, without a switch."),
	("jet-bumpers", "Three Jet Bumpers", "other", "B-9414-3", (9, 10, 11), (16, 17, 18),
		"Two side by side below the upper playfield and the third in front of them, under Bluto's head. The skirt closes the leaf switch, and the ROM answers with the coil that pulls the ring down."),
	("slingshots", "Left and Right Slingshots", "other", "A-17811", (12, 13), (76, 77),
		"Each rubber has two leaf switches behind it, wired to one address. The ROM answers 76 with solenoid 12 and 77 with solenoid 13."),
	("flippers", "Four Flippers", "other", "", (45, 46, 47, 48, 33, 34, 35, 36), (112, 114, 116, 118, 111, 113, 115, 117),
		"Two flippers on the main playfield and two small ones on the upper one. Each cabinet button has two light barriers, one for the lower and one for the upper flipper. The ROM switches the strong and the holding winding of each coil. The lower flippers work throughout the game, the upper ones only from the escalator, 36, until the ball has left through 81 and the wheel's exit 37."),
)


def build_mechanisms(by_address: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [by_address["solenoid", n] for n in coils], "sensors": [by_address["switch", n] for n in switches], "behavior": behavior,
			"provenance": prov(MANUAL, CORE, RUN, PHOTOS, SCRIPT)}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


PULSES = {"left-jet": (16, 9), "right-jet": (17, 10), "center-jet": (18, 11), "left-slingshot": (76, 12), "right-slingshot": (77, 13), "right-popper": (32, 1), "left-popper": (31, 2), "escalator": (36, 8), "launch": (23, 3), "lock-kicker": (87, 6)}


def build_relationships(by_address: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	return [{"id": f"rel.{key}", "kind": "pulse", "source": by_address["switch", switch], "destination": by_address["solenoid", coil], "provenance": prov(RUN, MANUAL)} for key, (switch, coil) in PULSES.items()]


def excerpt(root: Path, filename: str, locator: str, **extra: Any) -> dict[str, Any]:
	path = EXCERPTS / filename
	return {"id": filename.removesuffix(".md"), "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, from native renders and the pinned source", "reviewed": True, **extra}


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	table = spatial.GAME.table
	folder = f"external:pinmame-vpx-sources/{table.folder.as_posix()}"
	credit = {"license": "NOASSERTION", "attribution": TABLE_CREDIT}
	review = f"external:pinmame-review-artifacts/{spatial.REVIEW.as_posix()}"
	kept = "NOASSERTION; retained for local research, not redistributed"
	image = EXCERPTS / "general-illumination.webp"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames pop_lx5 and its five clones", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/sims/wpc/prelim/pop.c; src/wpc/core.c core_updateSw and core_getSol; src/wpc/wpc.c WPC_GILAMPS", "license": "NOASSERTION",
			"rights": "src/wpc/sims/wpc/prelim/pop.c, core.c and wpc.c keep the terms that the PinMAME repository gives them.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, inversion mask, flipper contacts and drivers")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/wpc-dcs.json", "revision": "repository", "locator": "WPC-DCS address ranges, state outputs, dedicated switches and flipper column", "license": "MIT", "attribution": "Project contributors"},
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1851/{MANUAL_FILE}", "source_id": "ipdb:1851", "original_filename": MANUAL_FILE, "sha256": MANUAL_SHA256, "acquired_at": MANUAL_ACQUIRED,
			"locator": f"IPDB 1851 https://www.ipdb.org/machine.cgi?id=1851; Popeye Saves the Earth operations manual 16-50022-101; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION",
			"attribution": "Midway Manufacturing Company (Bally); scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed",
			"excerpts": [excerpt(root, "switch-matrix.md", "PDF 112, 122, 128 to 132, 136 and 139: switch matrix, flipper switches and wiring"), excerpt(root, "switch-locations.md", "PDF 106 and 107: switch list and drawing"),
				excerpt(root, "lamp-matrix.md", "PDF 104, 105, 114 and 135: lamp matrix, bulbs and wiring"),
				excerpt(root, "solenoid-table.md", "PDF 108, 109, 115 to 117, 129, 130 and 132 to 135: solenoid table, flipper circuits, wiring and locations"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 10 to 24, 36 to 38 and 83 to 103: rules, tests and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 134 (printed 3-24), 109, 115, 120 and 139: general-illumination circuits", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)]},
		{"id": PARTS, "kind": "manual", "uri": f"https://www.ipdb.org/files/1851/{PARTS_FILE}", "source_id": "ipdb:1851", "original_filename": PARTS_FILE, "sha256": PARTS_SHA256, "acquired_at": PARTS_ACQUIRED,
			"locator": f"The factory's parts list as text; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION", "attribution": "Midway Manufacturing Company (Bally); hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; not redistributed"},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,1207,2300; the frame of the photo register and the source of its further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table, its two playfield pictures and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 1873 lines: solenoid callbacks 70-135, ball stacks 245-284, illumination 452-471, wheel 750-798, switch handlers 930-1079. Not played for this record; its bindings agree with the manual and the ROM runs", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the script binds")]},
		{"id": "vpx-extraction.popeye-saves-the-earth.jpj-mfuegemann-team-pp-1.1", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": f"pop_lx5 switch, solenoid, flasher, flipper, illumination, lamp, wheel and lockup tests and games by direct switch writes, and the service tests of pop_lx4, pop_la4 and pop_pa3; the raw runs are retained at {review}/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/popeye-saves-the-earth", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T20:22:16Z",
			"locator": f"112 photographs of Popeye Saves the Earth machines from Pinside advertisements and topics, retained at {review}/photographs; index.json gives each picture's topic, time and digest, and this record's digest is the folder's manifest",
			"license": "NOASSERTION", "rights": kept, "attribution": "The owners and sellers of the advertisements and topics named in index.json", "excerpts": [excerpt(root, "owner-photographs.md", "What the photographs show")]},
		{"id": ROTISSERIE, "kind": "human_review", "uri": "https://www.elkhartpinball.com/PopeyeSavesTheEarth1.htm", "sha256": spatial.ROTISSERIE_MANIFEST, "acquired_at": "2027-01-01T23:01:42Z",
			"locator": f"154 photographs of two rebuilds, retained at {review}/rotisserie; index.json gives each picture's page, time and digest, and this record's digest is the folder's manifest", "license": "NOASSERTION", "rights": kept, "attribution": "Elkhart Pinball"},
		{"id": IPDB_PHOTO, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1851", "source_id": "ipdb:1851", "sha256": spatial.IPDB_MANIFEST, "acquired_at": "2027-01-01T20:01:36Z",
			"locator": f"15 pictures of IPDB 1851, retained at {review}/ipdb; this record's digest is the folder's manifest", "license": "NOASSERTION", "rights": kept, "attribution": "Contributors of the Internet Pinball Machine Database"},
		{"id": BLANK, "kind": "human_review", "uri": f"{review}/blank-playfield/playfield-scan-reduced.jpg", "sha256": spatial.BLANK_MANIFEST, "acquired_at": "2027-01-01",
			"locator": "Flat scan of a blank playfield 36-50022-SP without parts, at one sixth of its size; source.json names the original, 13863 x 27101 pixels, by its digest, and this record's digest is the folder's manifest", "license": "NOASSERTION", "rights": kept, "attribution": "Contributor of a community playfield scan; not named in the file"},
	]


def build_drivers() -> list[dict[str, Any]]:
	shared = "All six share PinMAME's game data."
	rows = [("pop_lx5", "LX-5", "1994", "Production firmware and the last of the line. The service and game runs use it."), ("pop_dx5", "DX-5 LED Ghost Fix", "1994", "LX-5 with a changed lamp routine that keeps LED bulbs from glowing faintly."),
		("pop_lx4", "LX-4", "1994", "Production firmware. Its service tests name and wire every address as LX-5 does."), ("pop_la4", "LA-4", "1994", "Production firmware. Its service tests name and wire every address as LX-5 does."),
		("pop_pa3", "PA-3 Prototype", "1993", "Prototype firmware with its own first sound ROM. Its service tests differ from LX-5 in three names only: switch 66 ANIMAL TIGER, lamp 27 ITEM KATSUP and lamp 48 RESCUE OLIVE."),
		("pop_pa4", "PA-4 Prototype LED Ghost Fix", "1993", "Prototype firmware with its own first sound ROM and the changed lamp routine.")]
	return [{"id": name, "description": f"Popeye Saves the Earth ({version})", "year": year, "manufacturer": "Bally", "flags": 0, **({} if name == "pop_lx5" else {"clone_of": "pop_lx5"}), "physical_compatibility": "identical", "variant_notes": f"{note} {shared}"} for name, version, year, note in rows]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization")
	inputs, outputs = build_inputs(), build_outputs()
	by_address = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d["id"] for d in inputs + outputs}
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Popeye Saves the Earth", "manufacturer": "Bally", "year": 1994, "model_number": "50022", "ipdb_id": 1851, "opdb_id": "GR0lW-MJPVV", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.wpc-dcs", "hardware_generation": "0x10", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {**dict.fromkeys(dimensions, "validated"), "spatial_placement": "observed"}},
		"drivers": build_drivers(), "inputs": inputs, "outputs": outputs, "displays": build_displays(), "mechanisms": build_mechanisms(by_address), "relationships": build_relationships(by_address),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Popeye Saves the Earth validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Popeye Saves the Earth (Bally, 1994)

Bally model 50022, February 1994, built by Midway, WPC-DCS with a dot matrix display, IPDB 1851. A wide machine with six balls, four flippers and a
small upper playfield, for four players. PinMAME has six firmware versions: LX-5, LX-4, LA-4, the prototypes PA-3 and PA-4 and an LED version of LX-5.
All run on the same machine.

**Coverage: partial.** Every address is named and wired, and every mechanism is described. One thing is missing: the places of the nine illumination
sockets of the upper playfield, public string 4. They stand below white covers. The factory drawings leave them out, the retained table only has
lights for their glow, and the photographs show them hidden or hanging loose from a stripped board. A photograph of the upper playfield with the
covers A-17648 and A-17649 taken off, or of the covers from below, would settle it.

## Polarity

PinMAME inverts the 20 light barriers 31 to 37, 46 to 48, 51 to 57 and 81 to 83. Public 1 is a ball in the beam. All other switches are 1 when closed.
At power-on 22 (coin door closed), 24 (always closed) and the six balls in the trough, 51 to 56, are 1.

## The skill wheel

A plate with eight holes at the right, turned by motor 17. The ball comes from the launch button or from the upper playfield's exit, 81, rides in a
hole and drops out past 37. The ROM then reads the code and stops the motor. PinMAME does not turn the wheel. The recreation has to write 46, 47 and
48 while 17 is on.

| 46 | 47 | 48 | Award, clockwise on the label |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 10 Million |
| 0 | 1 | 0 | Lite Lock |
| 0 | 0 | 1 | Spinach Can |
| 0 | 1 | 1 | Oyl |
| 1 | 0 | 0 | Spot Animal |
| 1 | 1 | 0 | 2 Million |
| 1 | 0 | 1 | Spot Item |
| 1 | 1 | 1 | 100,000 |

The eight codes and their awards are from eight games with each code set by hand. The manual says to push the right flipper button to release the ball
into the wheel. No output answered that button in the runs, apart from the flipper itself.

## How the ball moves

- **Trough and launch.** Solenoid 5 serves the ball, and with it 17 and 31 go on. The launch button 23 fires 3. There is no plunger.
- **Loops.** 25 stands at the left end, 33 at the right. The ROM opens the gate on the far side, 15 after 25 and 14 after 33, until the ball has
  passed it.
- **Centre ramp.** Up past 34 at the left, round the rear, past 35 at the right and down a wire ramp to the right flipper lane, 78.
- **Left popper and animals.** Solenoid 2 throws the ball at 31 onto the animal ramp. While it rolls down, the left flipper button, 114, also fires 4,
  and the kicker beside the ball knocks it into a pen: 68 rhino, 67 panda, 66 leopard, 65 eagle, 64 dolphin, from the rear. A loop then rescues the
  animal.
- **Right popper.** Solenoid 1 throws out the ball at 32.
- **Lock.** The cheek targets 61 and 62 light Bluto's mouth. Three balls close 45, 44 and 43 in this order. Then 16 lets them out one by one to 87,
  and 6 kicks each out.
- **Escalator.** Solenoid 8 shoots the ball at 36 up to the upper playfield, over 63.
- **Upper playfield.** The left shot runs over 84 to the animal ramp, where 4 works as above. The right shot falls through 81 to the wheel. The middle
  ramp leads through three doorways and back over 88. The hole between the flippers drops the ball to the main playfield.
- After a long time without a switch the ROM searches the ball with 1, 2, 4, 6, 8 to 13 and 16.

## Flippers

Write the buttons to 112 and 114, and to 116 and 118 for the upper pair. On the machine each cabinet button breaks two light barriers, so write both
addresses of a side together. The ROM drives 45 to 48 throughout the game, but 33 to 36 only while a ball is on the upper playfield. In attract mode
and after a tilt none moves. PinMAME makes the end-of-stroke contacts 111, 113, 115 and 117 itself.

## Rules a recreation meets

- **O-Y-L**, the three rear lanes, advances the bonus multiplier and lights the right popper for Fight Bluto, of which there are four.
- **SEA and HAG**, 58 and 38, light the ramp for an item. Four items start a four-ball multiball.
- **P-O-P and E-Y-E** light the spinach cans.
- **Jackpot.** In the lock's multiball the centre ramp scores it and flashes 27.
- **Save Olive** is the six-ball multiball after the five main features.
- The third closure of the plumb bob tilts.
- PDF 24 of the manual speaks of six active and three captive balls. Nothing else in the manual, the ROM or the photographs shows a captive ball.

## Lamps and flashers

- The lamp matrix exchanges 63 and 64. 63 is the arrow before the left popper, which the ROM calls INSTANT MULTI, and 64 the can below it.
- The location drawing prints 26 at the red dome beside the wheel. That dome is 23. Flasher 26 lights the arrow of the centre ramp.
- 18, 19, 20, 21, 26 and 27 each light an arrow together with its lamp. 18 and 20 also have a bulb below the covers of the upper playfield, 27 one in
  Bluto's nose.
- 19, 21 to 24 and 26 to 28 also have a bulb in the backbox.
- The prototype names in the manual, Animal Tiger for switch 66, Katsup and Rescue Olive, are those of the PA-3 ROM.

## General illumination

Five strings: 0 left and 1 right on the main playfield, 2 and 3 in the backbox, 4 on the upper playfield and in the coin door. The solenoid table
exchanges the connectors: the playfield strings are on J120, the backbox on J121. Undersides of several machines show 26 sockets on the main
playfield. Which hangs on which string is taken from the names left and right; the sockets near the middle are marked as observed. The parts list
counts five sockets more, and three bulbs in the jet bumpers, whose places are not recorded.

## The retained table

Version 1.1 by JPJ and Team PP binds the addresses as the manual and the ROM have them. It differs in three things: the wheel's code is 0 until a ball
leaves it, only illumination string 0 is bound, and nine target routines from another game remain in the script without an object.

## Positions

The spatial report lists them. Inserts, slots and holes were read on two pictures each, the table's playfield and a flat scan of a blank one. Parts
above or below the playfield have the table's place or the factory drawing's; where only one of the two gives it, or the two disagree, the placement
is marked as observed.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Popeye Saves the Earth excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Popeye Saves the Earth reviewed excerpt drifted: {name}")


def refuse_promoted(root: Path) -> None:
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"Popeye Saves the Earth has an author-ready record that this partial must not replace: {AUTHOR_READY}")


def check(root: Path = ROOT) -> None:
	refuse_promoted(root)
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Popeye Saves the Earth deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	refuse_promoted(root)
	for path, payload in products(root).items():
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import popeye_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	pdf = manuals / "by-machine" / MACHINE_ID / MANUAL_FILE
	if sha256(pdf) != MANUAL_SHA256:
		raise RuntimeError("Popeye Saves the Earth retained manual drifted")
	if sha256(pdf.with_name(PARTS_FILE)) != PARTS_SHA256:
		raise RuntimeError("Popeye Saves the Earth retained parts list drifted")
	record = next((item for item in load_json(manuals / "manifest.json")["documents"] if item["id"] == MANUAL), {})
	if (record.get("sha256"), record.get("acquired_at")) != (MANUAL_SHA256, MANUAL_ACQUIRED):
		raise RuntimeError("Popeye Saves the Earth manual is not in the manual cache's manifest, or its record drifted")
	with TemporaryDirectory() as temporary:
		rendered = render(pdf, GI_PAGE, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, rotate=0, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Popeye Saves the Earth general-illumination crop drifted from the manual's pixels")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Popeye Saves the Earth compact runtime evidence drifted from the raw runs")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--verify-evidence", action="store_true")
	args = parser.parse_args()
	(check if args.check else verify_evidence if args.verify_evidence else generate)()


if __name__ == "__main__":
	main()

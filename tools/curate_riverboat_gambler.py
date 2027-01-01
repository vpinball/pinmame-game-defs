"""Reproduce the Riverboat Gambler (Williams 1990) definition from reviewed evidence.

The tables, excerpts, photo register, cameras and runtime extract are repository inputs. The external roots are
optional for --check and --regenerate and mandatory for --verify-evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Any

import riverboat_gambler_data as data
import riverboat_gambler_spatial as spatial
from pinmame_flipper_column import (
	VPM_CORE_SHA256, VPM_LIBRARY_SOURCE, VPM_LIBRARY_URI, VPM_S11_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes,
)
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/author-ready/williams/riverboat-gambler-1990.json")
PARTIAL = Path("machines/partial/williams/riverboat-gambler-1990.json")
SEED = Path("tools/seeds/williams/riverboat-gambler-1990.json")
KNOWLEDGE = Path("knowledge/williams/riverboat-gambler-1990.md")
REPORT = Path("reports/spatial/williams/riverboat-gambler-1990.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/williams/riverboat-gambler-l3-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.riverboat-gambler"
PROFILE = "controller-profile.pinmame-system-11"
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
AMENDMENT = "amendment.williams.riverboat-gambler.1990"
SCRIPT = "vpx-script.riverboat-gambler.build-01"
CORPUS_SCRIPT = "vpx-script.f49bc5cdf79b2ffd"
RUN = "runtime.riverboat-gambler.l3-service-and-gameplay"
# Retained document -> digest, acquisition time.
DOCUMENTS = {
	"Williams_1990_Riverboat_Gambler_Operations_Manual_August_1990.pdf": ("ebc3df31bf28d6e641c52bef5d8574279ac94def40ff2cc7e7d51b141e541bed", "2027-01-01T15:26:22Z"),
	"Williams_1990_Riverboat_Gambler_Amendment_Operator_Handbook.pdf": ("0eda24b49a696d8e0ae06f9c513f9475bde0116c24ee4170ded0c4ead3d7f812", "2027-01-01T15:26:18Z"),
}
MANUAL_FILE, AMENDMENT_FILE = DOCUMENTS
TABLE_ACQUIRED = "2027-01-01T16:24:56Z"
TABLE_CREDIT = "TheSupremacyCabinet, Bigus, Goldchicco and 32assassin, after a table by JP Salas"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CORPUS_SHA256 = "f49bc5cdf79b2ffdbe7c83e2220c1f3bae25d26217b79e3eb32b2b7193957b08"
GI_CROP = (0.13, 0.655, 0.93, 0.91)
GI_DERIVATION = f"{MANUAL_FILE} page 125, crop box 0.13,0.655,0.93,0.91, scanned page rendered at its native resolution (embedded image xref 619, 2416px across 8.26in), rendered at 146 dpi, capped to 950px wide, grayscale, 951x407 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "19f126404697867cd43ef100d7306ba46b13632a20798046afcf425dddec2eb1",
	"general-illumination.webp": "8d8da08845f38670baf41e5cd64453682bc0171c28b5676d1863fe0ba58e4f73",
	"lamp-matrix.md": "ac6d6c9de4941e8bfbf39734c9f528f4986a5bfdd80626db2e8efb33aa846127",
	"location-lists.md": "9c1dcc3d67ba7706c2ce0bc80497c341d6904af1f5cc5ed22903aaf1c2719b2e",
	"operation-and-mechanisms.md": "56cf8a39e7bd97b7b2454f59483a6b67598d285c6329aecc248dd4a73abfc240",
	"operator-handbook-amendment.md": "98a7684b9cff4495ec7299a0114979eb9c6f8394859e5039006f096f12e62336",
	"photographs.md": "b37ad9726e178f8ffa3868e7ca248330e95c4e940a25402edd387a22a2100d2c",
	"pinmame-contract.md": "ec7403ede6c3c73a5044e9c55c1ffa5b025da74874c856b260c29467fcd5a7cf",
	"script-contract.md": "808b017e608665f908681fcfb0fd2172b8e4ca77b5d5b055977fd8fd59aef64a",
	"script-library.md": "50fbaa4855af491f74e80f28bbbcd803f2dc38ccee0168d1f69833f0de2f4505",
	"solenoid-table.md": "e4f56cb24a62c136082bd01318eb2cae6cba21c6bc8426282dea45bc3cd9a8af",
	"spatial-method.md": "ad3111e2af959408cb45132b4d78b8326ffcf99ec5dd0b73cfea4ff0e76707ef",
	"switch-matrix.md": "0ed4a2933b6d5ec8117cce6776aec7ea940fef9964db9171ec9d15cfdde2e85d",
}

CABINET_ROLES = {1: "cabinet.tilt", 3: "cabinet.start-button", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "cabinet.service", **dict.fromkeys(range(60, 64), "cabinet.front-button")}
FLIPPER_BUTTONS = {57: ("right", 82), 58: ("left", 84)}
OPTOS = (*range(49, 57), 59)
SWITCH_NOTES = {
	1: "The third closure of the plumb bob ends the ball.",
	2: "A second contact of the select relay, solenoid 12, on the Aux Power Driver Board: closed while 12 is energized. PinMAME writes it from 12 on every update, so a recreation reads it and never drives it.",
	5: "The switch list prints Not Used for the center chute. The matrix, the cabinet wiring and the ROM's switch test name it.",
	7: "It ends the game.",
	9: "The ball waits here for the plunger.",
	10: "The drained ball rests here until solenoid 1 kicks it into the trough.",
	13: "The first place of the trough, beside the feeder of solenoid 2; then 12 and 11.",
	14: "At the gate over the entrance of the right ramp. The ramp leads round behind the jet bumpers to the left side and over 17.",
	15: "At the rear left, behind the raised left ramp. A ball shot below that ramp closes it and runs round the rear to 39.",
	16: "On the left ramp, past its hinge. Only a ball on the lowered ramp gets here; it goes on to the locker, 44.",
	17: "Where the ball from the right ramp comes down on the left side, before it reaches the left flipper.",
	20: "On the second lane, where the ball comes back from the end of the skill shot lane. It makes the skill shot.",
	22: "Lit by lamp 15 it lowers the left ramp.",
	24: "On the right return ramp, after the diverter. Its closure ends the pulse of solenoid 13, except in multiball.",
	25: "The first of three on the skill shot lane; the plunged ball runs over 25, 26 and 27.",
	39: "At the rear right, where the ball leaves the rear of the multi ramp for the diverter.",
	40: "At the front end of the rail between the card lane and the left ramp.",
	42: "At the rear left corner. A plunged ball that is too fast for the skill shot gets here.",
	43: "At the end of the lane with the three cards.",
	44: "The ball that comes off the left ramp rests here, in front of the ball kicker of solenoid 6.",
	45: "On the ramp lifter. Closed while the left ramp is down, open while it is up. With 45 closed at power-on the ROM pulses 5 until it opens.",
	48: "The ball rests here against the diverter until solenoid 13 opens it. Its opening does not end the pulse of 13; 24 does.",
	59: "The opto of the motor control board behind the wheel. The matrix contact is closed while the beam is clear and open while the skirt of the wheel's hub interrupts it. The ROM finds the wheel's position from it once per turn of 200 steps.",
	60: "On the front molding, the first of four from the left. It bets on red.",
	61: "On the front molding, the second from the left, white. It passes.",
	62: "On the front molding, the third from the left. It bets on green.",
	63: "On the front molding, the fourth from the left. It bets on black.",
	64: "Three leaf switches behind rubbers share the address. The ROM pulses nothing after it.",
}
SOLENOID_NOTES = {
	1: "Kicks the drained ball from the outhole into the trough.",
	2: "Lifts one ball from the trough into the shooter lane.",
	3: "Raises the targets 49-52. The ROM pulses it after the fourth one is down.",
	4: "Raises the targets 53-56. The ROM pulses it after the fourth one is down.",
	5: "Pulls the lift crank and raises the left ramp; the crank lock holds it up without current. 45 opens.",
	6: "Throws the locked ball on 44 back to the rear, so that it leaves over the left ramp's upper part.",
	7: "In the backbox.",
	8: "Pulls the crank lock away, so that the left ramp falls. 45 closes. When 45 stays open the ROM repeats it together with a short pulse of 5.",
	9: "A dome at the right of the back panel. It is red in the photographs; the parts list names a green one.",
	10: "Reversed: energized means dark. A relay on a board below the rear end of the playfield switches its thirty-three sockets, and a second one on the insert panel the lighting of the backglass. The Locations Diagram labels the playfield board Sol 11, but solenoid 11 drives flashers in both lists and in the ROM's test. The coin door's bulbs pass no relay.",
	11: "On the insert panel at two corners of the wheel. The solenoid table prints TR + LR and one playfield bulb; the drawing and the parts list have the upper left and the lower right one.",
	12: "Chooses which load the drivers of 1-8 pulse: released the A load, energized the C load, which PinMAME publishes at 25-32. It is a relay on the Aux Power Driver Board in the backbox and has no visible part. Switch 2 reports it.",
	13: "Turns the diverter above the right lane aside, so that the ball on 48 rolls on to the right return ramp. A pulse of two seconds, which a closure of 24 ends early except in multiball.",
	14: "One of two lines to the motor control board, which makes the two polarities of a winding from it. The sequence of 14 and 15 turns the wheel, 200 steps to a turn.",
	15: "One of two lines to the motor control board, which makes the two polarities of a winding from it. The sequence of 14 and 15 turns the wheel, 200 steps to a turn.",
	16: "On the insert panel at the other two corners of the wheel.",
	17: "The ROM pulses it after 29.",
	18: "The ROM pulses it after 28.",
	19: "The ROM pulses it after 30.",
	20: "The ROM pulses it after 32.",
	21: "The ROM pulses it after 31.",
	32: "A dome at the left of the back panel, blue.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def device(identifier: str, label: str, kind: str, channel: str, address: int, availability: str, refs: tuple[str, ...], *, printed: tuple[str, ...] = (), **extra: Any) -> dict[str, Any]:
	values = [str(address)]
	if address > 0:
		values += [f"{address:02}", f"{address:03}"]
	names = [{"namespace": f"pinmame.{channel}", "value": value} for value in dict.fromkeys(values)]
	names += [{"namespace": "manual.address", "value": value} for value in printed]
	group = f"pinmame.{'input' if channel == 'switch' else 'output'}.{channel}"
	return {"id": identifier, "label": label, "kind": kind, "availability": availability, "binding": {"group": group, "device": address}, "provenance": prov(*refs), "aliases": names, **extra}


def build_inputs() -> list[dict[str, Any]]:
	items = []
	for n, label in ((-7, "Advance"), (-6, "Auto-Up / Manual-Down"), (-5, "CPU Diagnostic"), (-4, "Sound Diagnostic")):
		unread = n == -4
		physical = {"switch_type": "button", "location": "audio board" if unread else "coin door or CPU board"}
		if unread:
			physical["notes"] = "PinMAME hands it to sound board 0 only, which a System 11C game does not have, so neither the ROM nor the emulated audio board reads it."
		items.append(device(f"switch.diagnostic-{abs(n)}", label, "switch", "switch", n, "unused" if unread else "used", (CORE, PROFILE) if unread else (MANUAL, CORE, PROFILE), normally_closed=False, roles=["cabinet.service"],
			physical=physical, spatial=na("unused", CORE) if unread else na("cabinet_or_service", MANUAL, CORE)))
	for n, (label, part) in data.SWITCHES.items():
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, transistor = data.SWITCH_COLUMNS[column]
		return_wire, return_pin = data.SWITCH_ROWS[row]
		notes, physical = [f"Switch matrix column {column + 1}, row {row + 1}."], {}
		extra: dict[str, Any] = {"wiring": {"board": "System 11C CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": transistor}}
		if n in data.UNUSED_SWITCHES:
			notes.append("The matrix and the switch list print Not Used, and the ROM's switch test names it NOT USED.")
			items.append(device(f"switch.matrix-{n}", f"Not Used (Matrix Position {n})", "switch", "switch", n, "unused", (MANUAL, CORE, RUN), printed=(str(n),), physical={"notes": " ".join(notes)}, spatial=na("unused", MANUAL, RUN), **extra))
			continue
		if part:
			physical["part_number"] = part
		physical["switch_type"] = ("other" if n == 2 else "button" if n in (3, 8, 57, 58, *range(60, 64)) else "tilt" if n in (1, 7) else "opto" if n in OPTOS else "microswitch" if part and part.startswith(("5647-", "27-")) else "leaf" if part else "unknown")
		if n in (28, 32):
			physical["quantity"] = 2
			notes.append("Two leaf switches of the slingshot on one address.")
		if n == 64:
			physical["quantity"] = 3
		refs = [MANUAL, CORE, RUN]
		if n not in (1, 2, 3, 4, 5, 6, 7, 8, 9, *FLIPPER_BUTTONS):
			refs += [SCRIPT, CORPUS_SCRIPT]
		if n in CABINET_ROLES:
			extra.update(roles=[CABINET_ROLES[n]], spatial=na("cabinet_or_service", MANUAL))
		elif n == 2:
			extra.update(roles=["internal.ac-relay-feedback"], spatial=na("internal_nonvisual", MANUAL, CORE))
		elif n == 59:
			physical["location"] = "insert panel"
			extra.update(roles=["cabinet.roulette-wheel"], spatial=na("cabinet_or_service", MANUAL))
		elif n in FLIPPER_BUTTONS:
			side, button = FLIPPER_BUTTONS[n]
			extra.update(roles=["cabinet.flipper-button"], spatial=na("cabinet_or_service", MANUAL, CORE))
			notes.append(f"The lane-change contact on the {side} cabinet button. PinMAME copies cabinet button {button} here on every update, so drive {button}, not {n}.")
		if 49 <= n <= 56:
			notes.append("An opto on the bank's board C-12499 sees the target. Its output closes the matrix contact when the target is down.")
		if n in SWITCH_NOTES:
			notes.append(SWITCH_NOTES[n])
		physical["notes"] = " ".join(notes)
		items.append(device(f"switch.matrix-{n}", label, "switch", "switch", n, "used", tuple(refs), printed=(str(n),), physical=physical, normally_closed=False, **extra))
	button = "The retained script passes the key to S11.VBS, which writes {0}. The button's contact is open at rest."
	items += flipper_column_inputs(flip_swno=(58, 57), flip_swno_text="FLIP_SWNO(58,57)", core_refs=(CORE, PROFILE), button_refs=(SCRIPT, VPM_LIBRARY_SOURCE, MANUAL, RUN),
		button_notes={"right": button.format(82), "left": button.format(84)}, unused_notes=vpm_staged_flipper_notes(), unused_note_refs=(VPM_LIBRARY_SOURCE,), button_normally_closed=False)
	items.append({"id": "switch.country-jumper", "label": "Country Jumper (USA/Germany)", "kind": "dip_switch", "availability": "used", "binding": {"group": "pinmame.input.dip", "device": 0},
		"aliases": [{"namespace": "pinmame.dip", "value": "0"}], "physical": {"switch_type": "dip", "location": "CPU board", "notes": "A single jumper that PinMAME reads as DIP bank 0. It is not a bank of eight operator switches."},
		"spatial": na("dip_switch", CORE, PROFILE), "provenance": prov(CORE, PROFILE)})
	return items


def _solenoids() -> list[dict[str, Any]]:
	items = []
	for n, printed, label, kind, wire, cpu, plug, transistor, part in data.SOLENOIDS:
		notes, physical, extra = [], {"part_number": part, "quantity": 1}, {}
		wiring = {"board": "System 11C CPU board", "control_connection": cpu, "drive_wire": wire, "driver_transistor": transistor, "power_connection": plug}
		pair = n if n <= 8 else n - 24 if n >= 25 else None
		if pair is not None:
			wiring["control_wire"] = data.CPU_WIRES[pair - 1]
			if n >= 25:
				wiring["control_connection"] = f"{cpu} (C side, through the A/C select relay)"
			other = pair + 24 if n <= 8 else pair
			notes.append(f"Shares driver {transistor} with {other}: with the select relay 12 released the driver works {pair}, with it energized {pair + 24}.")
		if n in data.FLASH_BULBS:
			playfield, panel = data.FLASH_BULBS[n]
			physical["quantity"] = playfield + panel
			if playfield and panel:
				notes.append("One bulb stands in the board, the other one on the insert panel behind the backglass; the second has no placement.")
		if n == 10:
			physical["quantity"] = len(spatial.SOCKETS)
			physical["assembly_part_number"] = "C-11998-1"
		if n in (9, 10, 11):
			notes.append("The manual's solenoid diagram on PDF 123 gives other 2J4 pins than its table.")
		if n == 14:
			notes.append("The solenoid table prints 5J2-4 for both 13 and 14; the diagram has 5J2-3 here.")
		if n in SOLENOID_NOTES:
			notes.append(SOLENOID_NOTES[n])
		physical["notes"] = " ".join(notes)
		refs = [MANUAL, CORE, RUN]
		if n not in (11, 12, 16, *range(17, 22)):
			refs += [SCRIPT, CORPUS_SCRIPT]
		if n in (10, *data.FLASH_BULBS):
			refs.append(PHOTOS)
		if n == 7:
			extra.update(roles=["cabinet.knocker"], spatial=na("cabinet_or_service", MANUAL))
		elif n in (11, 14, 15, 16):
			physical["location"] = "insert panel"
			extra.update(roles=["cabinet.roulette-wheel"], spatial=na("cabinet_or_service", MANUAL))
		elif n == 12:
			extra.update(roles=["internal.ac-select"], spatial=na("internal_nonvisual", MANUAL, CORE))
		elif n == 10:
			extra["roles"] = ["gi.playfield"]
		items.append(device(f"solenoid.{n}", label, kind, "solenoid", n, "used", tuple(refs), printed=(printed,), physical=physical, wiring=wiring, **extra))
	fitted = {row[0] for row in data.SOLENOIDS}
	for n in range(1, 65):
		if n in fitted:
			continue
		if n == 22:
			items.append(device("solenoid.22", "Not Used (Special Solenoid 6)", "coil", "solenoid", n, "unused", (MANUAL, CORE, RUN), printed=("22",), spatial=na("unused", MANUAL, RUN),
				physical={"notes": "The solenoid table, the solenoid list and the diagram print Not Used for driver Q79. The ROM's coil test pulses the driver and names it NOT USED."},
				wiring={"board": "System 11C CPU board", "control_connection": "1P19-9", "drive_wire": "Blu-Blk", "driver_transistor": "Q79", "power_connection": "5J7-1"}))
			continue
		if n == 23:
			label, role, used, note = "Flipper and Special-Solenoid Enable", "internal.game-on-enable", True, "PinMAME's game-on state from PIA0 CB2. It gates the special solenoids 17-22 and the synthetic flipper outputs. It has no solenoid number and no load of its own."
		elif 45 <= n <= 48:
			side, button = ("Right", 82) if n <= 46 else ("Left", 84)
			label, role, used = f"Synthetic {side} Flipper {'Power' if n % 2 else 'Hold'} State", "internal.synthetic-flipper", True
			note = f"PinMAME makes it from cabinet button {button} while 23 is on. The flipper coil (FL11630, 50 V) hangs on the button's own circuit and has no CPU driver."
		else:
			label, role, used = f"Unused Solenoid Address {n}", "internal.unused-platform-slot", False
			note = "A gap in PinMAME's numbering between the enable state and the loads of the select relay." if n == 24 else "PinMAME has no source for this address on this game."
		refs = (CORE, PROFILE, RUN) if used else (CORE, PROFILE)
		items.append(device(f"solenoid.{n}", label, "virtual", "solenoid", n, "used" if used else "unused", refs, roles=[role], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	return sorted(items, key=lambda item: item["binding"]["device"])


LAMP_NOTES = {
	4: "Two bulbs: below an insert in front of the left ramp, and behind the window on the back panel.",
	9: "The ROM calls it 7 OF DIMONDS.",
	10: "The ROM calls it 7 OF HEARTS.",
	11: "The ROM calls it 7 OF CLUBS.",
	12: "The manual prints 20 Hit Lamp; the ROM calls it 21 HIT LAMP, and it stands in front of the 21 target.",
	15: "Lit, it offers to lower the left ramp at 22.",
	24: "Two bulbs on lamp board C-13878. The lamp list prints #44, #555; both photographed machines have two #555 sockets on the board and no #44.",
	40: "Two bulbs: a #555 on the small lamp board B-12224 and a #44 in a socket on a bracket.",
	46: "Two sockets below one insert.",
	47: "Two sockets below one insert.",
}


def _lamps() -> list[dict[str, Any]]:
	items = []
	for n, label in enumerate(data.LAMPS, 1):
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, column_transistor = data.LAMP_COLUMNS[column]
		return_wire, return_pin, row_transistor = data.LAMP_ROWS[row]
		notes, refs = [f"Lamp matrix column {column + 1}, row {row + 1}."], [MANUAL, CORE, RUN]
		extra: dict[str, Any] = {"wiring": {"board": "System 11C CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": f"column {column_transistor}, row {row_transistor}"}}
		if n in data.UNUSED_LAMPS:
			notes.append("The matrix and the lamp list print Not Used, and the ROM's lamp test names it NOT USED.")
			items.append(device(f"lamp.matrix-{n}", f"Not Used (Matrix Position {n})", "lamp", "lamp", n, "unused", tuple(refs), printed=(str(n),), physical={"notes": " ".join(notes)}, spatial=na("unused", MANUAL, RUN), **extra))
			continue
		bulb, quantity = data.BULBS.get(n, ("#555", 1))
		physical: dict[str, Any] = {"part_number": bulb, "quantity": quantity}
		refs += [SCRIPT, CORPUS_SCRIPT]
		if n in data.INSERT_PANEL_LAMPS:
			physical["location"] = "insert panel"
			notes.append("On the insert panel behind the backglass.")
			extra.update(roles=["cabinet.backglass-indicator"], spatial=na("cabinet_or_service", MANUAL))
		if n in (29, 30, 31):
			notes.append("Two bulbs: in the cap of the jet bumper, and behind the oval window with its number on the back panel.")
		if quantity == 2:
			refs.append(PHOTOS)
		if n in LAMP_NOTES:
			notes.append(LAMP_NOTES[n])
		physical["notes"] = " ".join(notes)
		items.append(device(f"lamp.matrix-{n}", label, "lamp", "lamp", n, "used", tuple(refs), printed=(str(n),), physical=physical, **extra))
	return items


def build_displays() -> list[dict[str, Any]]:
	rows = (("jackpot", "Jackpot Display, Seven Digits (Insert Panel, High Byte of the Segment Word)", 21, 7), ("chips", "Chips Display, Four Digits (Insert Panel, High Byte of the Segment Word)", 32, 4),
		("upper", "Upper Sixteen-Character Alphanumeric Display (Speaker Panel)", 0, 16), ("lower", "Lower Sixteen-Digit Display (Speaker Panel, Low Byte of the Segment Word)", 20, 16))
	return [{"id": f"display.{key}", "label": label, "kind": "segment", "controller_index": n, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", CORE, MANUAL, PHOTOS), "provenance": prov(CORE, MANUAL, PHOTOS, RUN)} for n, (key, label, start, width) in enumerate(rows)]


MECHANISMS = (
	("trough", "Outhole, Three-Ball Trough and Shooter Lane Feeder", "kicker", "C-9638", (1, 2), (9, 10, 11, 12, 13),
		"Three balls; the game also runs with two. A drained ball closes 10. Solenoid 1 kicks it into the trough, where the balls rest on 13, 12 and 11 from the right to the left. Solenoid 2 lifts the ball on 13 into the shooter lane, where it closes 9. The plunger is a manual one."),
	("lift-ramp", "Left Ramp with Lifter", "other", "B-11304-3", (5, 8), (45, 16, 15),
		"The entrance of the left ramp is a flap on a hinge. Coil 5 pulls a crank that raises it, and a lock holds the crank without current. Coil 8 pulls the lock away and the ramp falls by its weight. 45 is closed while the ramp is down and open while it is up. "
		"Raised, the ramp leaves the lane below it open: the ball closes 15 at the rear left, runs round the rear past 39 and comes to the diverter. Lowered, it takes the ball up over 16 and down to the locker, 44. "
		"At power-on with 45 closed the ROM pulses 5 about once a second until 45 opens. The ramp comes down after shots through the lane below it, or after 22 while lamp 15 is lit. The ROM pulses 8 once; while 45 stays open it tries again every two seconds with 5 for 0.28 s and 8 for 0.26 s, 8 starting 0.14 s after 5. After a ball is locked it raises the ramp again."),
	("locker", "Ball Locker (Slot Machine)", "kicker", "B-13959", (6,), (16, 44),
		"A ball over the lowered left ramp passes 16 and comes to rest on 44, in front of a plunger. The ROM plays the slot machine, shows BALL LOCKED, raises the ramp with 5 and feeds the next ball with 2. To start multiball it kicks the ball out with 6 and pulses the diverter. The plunger throws it back to the rear, over the upper part of the left ramp."),
	("diverter", "Roulette Lane Diverter", "diverter", "B-13915", (13,), (39, 48, 24),
		"A plastic arm on a shaft above the right lane holds the ball on 48. It gets there by the skill shot, or from the loop below the raised left ramp past 15 and 39. While the ball rests the player bets at roulette. About four seconds after the bet the ROM energizes 13, the arm turns aside and the ball rolls down the right return ramp past 24 to the right flipper. 13 is a pulse of two seconds, which a closure of 24 ends at once; 48 has no part in it. After the pass button the pulse comes within half a second, without any button about eight seconds after the ball arrived. "
		"In multiball the ROM gives the pulse as 39 closes, before the ball arrives, and 24 does not end it."),
	("roulette-wheel", "Roulette Wheel", "motorized", "A-14093-1", (14, 15), (59, 60, 61, 62, 63),
		"A wheel behind the backglass with red, black and green fields and a fixed pointer at its top. A stepper motor turns it directly, 200 steps to a turn. 14 and 15 are the two inputs of the motor control board D-12045; their sequence makes the steps and the direction. "
		"The skirt of the wheel's hub passes an opto: 59 is closed while the beam is clear. The ROM counts the steps from that edge and so knows the field at the pointer. When the edge does not come it lets the wheel run on, and the count in the wheel test goes up to 256. "
		"The display asks PICK A COLOR. The player has five seconds for the buttons on the front molding: red 60, pass 61, green 62, black 63. While the wheel spins the ROM energizes 10, which darkens the general illumination, and flashes 11 and 16. PinMAME does not model the wheel; a recreation has to follow 14 and 15 and write 59."),
	("left-drop-targets", "Left Drop Target Bank (F-I-V-E)", "drop_target_bank", "C-13450", (3,), (49, 50, 51, 52),
		"Four targets; F, 49, is the front one. Each hit flashes 27. When all four are down the ROM pulses 3, which raises them, and deals a card of the royal flush."),
	("right-drop-targets", "Right Drop Target Bank (C-A-R-D)", "drop_target_bank", "C-13450", (4,), (53, 54, 55, 56),
		"Four targets; C, 53, is the left one. Each hit flashes 28. When all four are down the ROM pulses 4, which raises them, and deals a card of the royal flush."),
	("skill-shot", "Plunger Skill Shot Lane", "other", "B-13849", (), (25, 26, 27, 20, 42),
		"On the right side of the rear the plunged ball runs up a sloping lane to the left over 25, 26 and 27. With the right speed it turns at the lane's end and comes back on the lane beside it over 20, which makes the skill shot, and rolls to the diverter, 48. Too fast, it passes on to 42 at the rear left corner."),
	("right-ramp", "Right Ramp", "other", "R-13848", (), (14, 17),
		"The ball pushes the gate at the entrance, 14, runs round behind the jet bumpers and over a pair of wires to the left side, closes 17 and comes down on the left return ramp to the left flipper. It holds a dealt card."),
	("blackjack-lane", "Blackjack Lane (21 or Bust)", "other", "", (), (43, 40),
		"A lane at the left with three cards, each a seven, and the target 43 at its end. Beside its entrance stands the narrow Bust Card target, 40."),
	("chips-targets", "C-H-I-P-S Standup Targets", "other", "", (), (33, 34, 35, 36, 37), "Five targets in a row at the right, C at the rear. Each hit flashes 29."),
	("slingshots", "Left and Right Slingshots", "other", "B-12265", (18, 20), (28, 32), "The ROM pulses 18 after 28 and 20 after 32, also in PinMAME, and flashes 25 or 26 with them."),
	("jet-bumpers", "Three Jet Bumpers", "other", "B-9414-3", (17, 19, 21), (29, 30, 31),
		"Top, bottom and right. The ROM pulses 17 after 29, 19 after 30 and 21 after 31, also in PinMAME, and flashes 30, 28 or 31 together with 32."),
	("rebounds", "Three Rebound Switches", "other", "B-12715", (), (64,), "Leaf switches behind the rubbers left of the jet bumpers, behind them and at their right. They score and work no coil."),
	("flippers", "Two Flippers", "other", "C-13174", (45, 46, 47, 48), (82, 84, 57, 58),
		"Each cabinet button closes the coil circuit of its flipper; the end-of-stroke switch on the flipper cuts the strong winding. PinMAME's synthetic outputs 45-48 follow the buttons while 23 is on. A second contact on each button, 57 and 58, tells the ROM that it is pressed and moves the lit lanes."),
)


def build_mechanisms() -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [f"solenoid.{n}" for n in coils],
			"sensors": [f"switch.flipper-column-{n}" if n > 64 else f"switch.matrix-{n}" for n in switches], "behavior": behavior, "provenance": prov(MANUAL, SCRIPT, CORPUS_SCRIPT, CORE, RUN)}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


def build_relationships() -> list[dict[str, Any]]:
	return [*flipper_column_relationships(flip_swno=(58, 57), matrix_ids={57: "switch.matrix-57", 58: "switch.matrix-58"}, refs=(CORE, PROFILE)),
		{"id": "relationship.ac-relay-switch-2", "kind": "direct", "source": "solenoid.12", "destination": "switch.matrix-2", "provenance": prov(MANUAL, CORE)}]


def excerpt(root: Path, filename: str, locator: str, **extra: Any) -> dict[str, Any]:
	path = EXCERPTS / filename
	return {"id": filename.removesuffix(".md"), "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, from native renders and the pinned source", "reviewed": True, **extra}


def document(identifier: str, kind: str, filename: str, locator: str, excerpts: list[dict[str, Any]], **extra: Any) -> dict[str, Any]:
	digest, acquired = DOCUMENTS[filename]
	return {"id": identifier, "kind": kind, "original_filename": filename, "sha256": digest, "acquired_at": acquired, "locator": f"{locator}; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION", "excerpts": excerpts, **extra}


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	table = spatial.GAME.table
	folder = f"external:pinmame-vpx-sources/{table.folder.as_posix()}"
	credit = {"license": "NOASSERTION", "attribution": TABLE_CREDIT}
	williams = {"attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed", "source_id": "ipdb:1966"}
	image = EXCERPTS / "general-illumination.webp"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames rvrbt_l3, rvrbt_p7", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/s11games.c 1588-1613; s11.c updsol, SWITCH_UPDATE(s11), setSSSol and the rvrbt_ output types; core.h segment types; core.c flipper synthesis", "license": "NOASSERTION",
			"rights": "src/wpc/s11games.c and s11.c carry BSD-3-Clause markers; src/wpc/core.c and core.h are unmarked and keep the old MAME terms.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, displays, select relay and driver table")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository", "locator": "System 11 address ranges, diagnostic inputs, country jumper and flipper column", "license": "MIT", "attribution": "Project contributors"},
		document(MANUAL, "manual", MANUAL_FILE, "IPDB 1966 https://www.ipdb.org/machine.cgi?id=1966; Riverboat Gambler operations manual, August 1990, 134 PDF pages",
			[excerpt(root, "switch-matrix.md", "PDF 90 (printed 75) and 134: switch matrix"), excerpt(root, "lamp-matrix.md", "PDF 92 (printed 77) and 134: lamp matrix"),
				excerpt(root, "solenoid-table.md", "PDF 2: solenoid table and ROM table; PDF 122, 123 (printed 97): solenoid diagrams"), excerpt(root, "location-lists.md", "PDF 88, 89, 91, 59 and 68 (printed 73, 74, 76, 44, 53): solenoid, switch and lamp lists with their drawings, boards"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 6-15, 21-22, 50, 53-54, 72, 75-82 and 99: rules, operation, diagnostics and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 124, 125 (printed 98): power wiring and the Backbox Interconnect Board", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)],
			uri=f"https://www.ipdb.org/files/1966/{MANUAL_FILE}", **williams),
		document(AMENDMENT, "manual", AMENDMENT_FILE, "Amendment 16-9168 to the operator handbook; adjustments only", [excerpt(root, "operator-handbook-amendment.md", "All pages: corrected adjustments")], uri=f"https://www.ipdb.org/files/1966/{AMENDMENT_FILE}", **williams),
		{"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "sha256": VPM_S11_SHA256, "locator": f"S11.VBS key constants and handlers; core.vbs SHA256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt(root, "script-library.md", "S11.VBS lower flipper input and callback constants")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,1000,2000, from https://vpuniverse.com/files/file/31637-riverboat-gambler-williams-1990-nfozzy-fleep-sound/; its extent is the frame of the photo register, seven of its triggers keep their places and its other objects are further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 3768 lines: trough, locker, diverter and wheel 169-204, solenoid callbacks 219-240, front buttons 279-349, switch handlers 365-469, ramp 470-515. Not played for this record; its bindings agree with the manual and the ROM runs", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the two scripts bind")]},
		{"id": CORPUS_SCRIPT, "kind": "vpx_script", "uri": "https://github.com/sverrewl/vpxtable_scripts", "revision": CORPUS_REVISION, "sha256": CORPUS_SHA256, "locator": "vpxtable-scripts: Riverboat Gambler (Williams 1990) 1.0.vbs: callbacks 24-54, mechanisms 101-170, switch handlers 187-283, ramp 297-325", "license": "NOASSERTION",
			"attribution": "Authors credited in Riverboat Gambler (Williams 1990) 1.0.vbs and repository contributors", "known_working": True},
		{"id": "vpx-extraction.riverboat-gambler.build-01", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": "rvrbt_l3 coil, lamp, switch and wheel tests, a game and a run of the diverter by direct switch writes; the raw runs are retained at external:pinmame-review-artifacts/riverboat-gambler-1990/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1966", "sha256": spatial.GAME.picture_folders[0][2], "acquired_at": "2027-01-01T18:58:42Z",
			"locator": f"Photographs of machines, boards and undersides from the machine's IPDB page, Pinside and the VPForums download section. Retained at external:pinmame-review-artifacts/{spatial.GAME.picture_folders[0][1].as_posix()}; index.json gives each picture's page, author, address, time and digest, and this record's digest is the folder's manifest. The pixel reads are in the seeds named in the spatial report",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained for local research, not redistributed", "attribution": "The contributors named in index.json", "excerpts": [excerpt(root, "photographs.md", "What the photographs show")]},
	]


DRIVERS = {
	"l3": ("Riverboat Gambler (L-3)", "identical", "Williams production firmware, U26 and U27 L-3, sound U4 L-2. The service and game runs use it."),
	"p7": ("Riverboat Gambler (PA-7 Prototype)", "compatible", "Prototype firmware with its own U26 and U27. It shares PinMAME's game data, displays and switch numbers with L-3. Its sound ROM U4, L-1, came from another source and may not be the one that belongs to it."),
}


def build_drivers() -> list[dict[str, Any]]:
	return [{"id": f"rvrbt_{key}", "description": title, "year": "1990", "manufacturer": "Williams", "flags": 0, "physical_compatibility": fit, "variant_notes": note, **({} if key == "l3" else {"clone_of": "rvrbt_l3"})}
		for key, (title, fit, note) in DRIVERS.items()]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization", "spatial_placement")
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Riverboat Gambler", "manufacturer": "Williams", "year": 1990, "model_number": "50007", "ipdb_id": 1966, "opdb_id": "G4E0z-MDvl7", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x400", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": dict.fromkeys(dimensions, "validated")},
		"drivers": build_drivers(), "inputs": build_inputs(), "outputs": [*_solenoids(), *_lamps()], "displays": build_displays(), "mechanisms": build_mechanisms(), "relationships": build_relationships(),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Riverboat Gambler validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Riverboat Gambler (Williams, 1990)

Williams model 50007, System 11C, 1990, IPDB 1966, 3,200 machines. Three balls, four players. A casino: the ball plays roulette, poker, twenty-one
and a slot machine, and a real wheel turns in the backbox.

## The left ramp decides where the ball goes

The entrance of the left ramp is a flap that coil 5 raises and coil 8 lets fall. **45 is closed while the ramp is down.**

- **Raised**, the normal state. The shot goes below the ramp, past 15 at the rear left, round the rear past 39 and to the diverter at the right.
- **Lowered.** The shot goes up over 16 and down to the locker at the left, 44.

At power-on with 45 closed the ROM pulses 5 about once a second until 45 opens, so a recreation has to start with the ramp up or move it on
the first pulse. Shots through the lane below the ramp bring it down, and so does the right return lane, 22, while its lamp 15 is lit. The ROM pulses 8 once.
While 45 stays open it tries again every two seconds: 5 for 0.28 s, and 8 for 0.26 s from 0.14 s later, which takes the load off the lock. A recreation that
closes 45 after the first pulse of 8 never sees this.

## The roulette table

1. A plunged ball runs along the skill shot lane over 25, 26 and 27, turns at its end and comes back over 20. That is the skill shot. Too fast, it passes
   42 instead. The loop below the raised left ramp leads to the same place.
2. The ball comes to rest on 48, against the arm of the diverter.
3. The display asks PICK A COLOR. The four buttons on the front molding are red 60, pass 61, green 62 and black 63, from the left. The player has five seconds.
4. Already as the ball passes 39 the ROM darkens the general illumination with 10. It turns the wheel with 14 and 15 and flashes 11 and 16.
5. About four seconds after the bet the ROM energizes 13. The arm turns aside and the ball rolls down the right return ramp past 24 to the right flipper.
   13 is a pulse of two seconds, which a closure of 24 ends at once. The opening of 48 does not end it.

After the pass button the pulse comes within half a second. Without any button it comes about eight seconds after the ball arrived.

In multiball there is no bet: the ROM gives the pulse as 39 closes, before the ball arrives, and 24 does not end it.

Red or black pays 200 chips, green 800. A wrong color costs 100 chips and adds 100,000 to the jackpot.

## The wheel

PinMAME does not model it. 14 and 15 are the two inputs of the motor control board. Each makes both polarities of one motor winding, so the two lines give the
four states of a stepper motor, 200 steps to a turn. The home opto writes 59: closed while the beam is clear, open while the skirt of the wheel's hub stands
in it. The ROM counts the steps from the edge and takes the color from the count. So a recreation has to

- turn its wheel by the sequence of 14 and 15, in the direction the sequence has,
- write 59 from the wheel's angle, and
- print the fields so that they match the ROM's count. The retained table closes 59 on one half of the turn, from step 188 to 87.

Without an edge the wheel runs on, and the wheel test, 08, counts up to 256.

## The locker and multiball

A ball over the lowered ramp closes 16 and rests on 44. The ROM plays the slot machine on the lower display, shows BALL LOCKED, raises the ramp and feeds another
ball. Later the ROM kicks the locked ball out with 6 and pulses the diverter. The plunger throws the ball to the rear, back over the upper part of the left
ramp. In multiball each loop through 15 is a Winning Streak and raises the win meter.

## The other games

- **Five Card Poker.** A full bank of drop targets, F-I-V-E or C-A-R-D, deals a flashing card of the royal flush, lamps 41-45. The right ramp, 14 and 17, holds it, and with
  all five it collects 100 or 200 chips, lamps 47 and 46.
- **21 or Bust.** Three sevens on the lane at the left, lamps 9, 10 and 11, then the target 43. The bust card, 40, lights after the second seven.
- **CHIPS.** Five standup targets for 10, 20 or 50 chips or a gold star. Three stars are a Second Chance, an extra ball.
- **Win meter.** Seven lamps at the right of the backglass, 57 at the bottom. Each game won raises it. At the top the player risks half the chips for the jackpot at roulette.
- **C-A-S-I-N-O.** All six games make 2,000,000.

## Ball paths and coils

- **Trough.** 10 is the outhole. The balls rest on 13, 12 and 11 from the right to the left; 13 is beside the feeder of solenoid 2. The plunger is manual.
- **Right ramp.** 14, round behind the jet bumpers, over a pair of wires to the left side, 17, the left return ramp, left flipper.
- **Jet bumpers and slingshots.** The ROM itself pulses 17, 19, 21, 18 and 20 after their switches, also in PinMAME, and adds the flashers.
- **Rebound, 64.** Three leaf switches on one address. No coil.
- **Flippers.** PinMAME overwrites 57 and 58 from the cabinet buttons, so drive 82 (right) and 84 (left).
- **Switch 2** reports the select relay. PinMAME writes it from solenoid 12.

## Solenoids 1-8 and 25-32

One set of drivers with two loads each. The select relay 12 chooses, and PinMAME already publishes the second load at 25-32. A consumer that uses 25-32 needs nothing from 12.

## Displays

Four displays and four display rows in PinMAME, but two of the rows share their digits with a third one. A segment word of digits 21-27 and 32-35 has the lower display in
its low byte and the jackpot or the chips display in its high byte. LibPinMAME separates them.

| Index | Display | Place |
| --- | --- | --- |
| 0 | jackpot, 7 digits | backglass, upper right |
| 1 | chips, 4 digits | backglass, above the wheel |
| 2 | upper, 16 characters | speaker panel |
| 3 | lower, 16 digits | speaker panel, below the slot machine's windows |

## Lighting

Solenoid 10 is reversed: energized means dark. It switches two relays, one below the playfield for its thirty-three sockets and one on the insert panel. The coin door is always lit.

25 to 31 each light one bulb in the board and one behind the backglass. 9 and 32 are domes on the back panel, 11 and 16 stand at the corners of the wheel. The back panel also has a window
for lamp 4, Play Roulette, and three ovals with the numbers 3, 2, 1 from the left, which light together with the caps of the jet bumpers: 30, 31 and 29.

Lamp 24 has two bulbs on a lamp board. The manual lists a #44 and a #555; both photographed machines have two #555.

## Differences between machines

- One photographed machine has the front buttons in the order red, green, white, black. The manual and the others have red, pass (white), green, black.
- The right dome of the back panel is red in the photographs and green in the parts list.

## Firmware

L-3 is the production firmware. PA-7 is a prototype; no source describes a prototype machine with other parts.

## The retained table

It was not played for this record. Its script agrees with the manual and the ROM. It moves the ramp's switch without the ramp's travel, binds no wheel flashers and
writes no tilt. Seven rollovers under the ramps keep its coordinates, each confirmed by the manual's drawing.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Riverboat Gambler excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Riverboat Gambler reviewed excerpt drifted: {name}")


def refuse_partial(root: Path) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Riverboat Gambler also has a partial record: {PARTIAL}")


def check(root: Path = ROOT) -> None:
	refuse_partial(root)
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Riverboat Gambler deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	refuse_partial(root)
	for path, payload in products(root).items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import riverboat_gambler_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	cached = {item.get("relative_path"): item for item in load_json(manuals / "manifest.json")["documents"]}
	for filename, pinned in DOCUMENTS.items():
		relative = f"by-machine/{MACHINE_ID}/{filename}"
		if sha256(manuals / relative) != pinned[0]:
			raise RuntimeError(f"Riverboat Gambler retained document drifted: {filename}")
		if tuple(cached.get(relative, {}).get(key) for key in ("sha256", "acquired_at")) != pinned:
			raise RuntimeError(f"not in the manual cache's manifest, or its record drifted: {filename}")
	with TemporaryDirectory() as temporary:
		rendered = render(manuals / "by-machine" / MACHINE_ID / MANUAL_FILE, 125, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Riverboat Gambler general-illumination crop drifted from the manual's pixels")
	if sha256(review / "vpm-script-libs/s11.vbs") != VPM_S11_SHA256 or sha256(review / "vpm-script-libs/core.vbs") != VPM_CORE_SHA256:
		raise RuntimeError("Riverboat Gambler retained script library drifted")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Riverboat Gambler compact runtime evidence drifted from the raw runs")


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

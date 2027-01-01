"""Curator for Data East Laser War (1987): one table of facts per address, rendered into the definition, the note and the reports."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.registry import rebuild_catalog
from pinmame_flipper_column import (
	VPM_CORE_SHA256,
	VPM_DE_LIBRARY_SOURCE,
	VPM_DE_LIBRARY_URI,
	VPM_DE_SHA256,
	flipper_column_inputs,
	flipper_column_relationships,
	vpm_staged_flipper_notes,
)
import aimed_lamps
import data_east_switched_coils
import laser_war_spatial as spatial


ROOT = Path(__file__).resolve().parents[1]
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
MACHINE_ID = "data-east.laser-war.1987"
MACHINE_PATH = Path("machines/author-ready/data-east/laser-war-1987.json")
PARTIAL_PATH = Path("machines/partial/data-east/laser-war-1987.json")
SEED_PATH = Path("tools/seeds/data-east/laser-war-1987.json")
SPATIAL_JSON_PATH = Path("reports/spatial/data-east/laser-war-1987.json")
SPATIAL_MD_PATH = Path("reports/spatial/data-east/laser-war-1987.md")
KNOWLEDGE_PATH = Path("knowledge/data-east/laser-war-1987.md")
RUNTIME_PATH = Path("evidence/runtime/data-east/laser-war-service-walk.json")
SWITCH_RUNTIME_PATH = Path("evidence/runtime/data-east/laser-war-lwar_a83-switch-test-names-2026-10-31.json")
READINGS_PATH = Path("tools/seeds/data-east/laser-war-1987-service-readings.json")
MANIFEST_PATH = Path("tools/seeds/data-east/laser-war-1987-extraction-manifest.json")
EXCERPT_DIR = Path("evidence/excerpts") / MACHINE_ID
DRIVERS = ("lwar_a83", "lwar_a81", "lwar_e90")

CATALOG = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE = f"pinmame.core.{PINMAME_REVISION[:12]}"
MANUAL = spatial.MANUAL
WIRING = "manual.data-east.laser-war.1987.wiring-pages"
TABLE = spatial.TABLE
SCRIPT = "vpx-script.laser-war-vr-2-0"
EXTRACTION = "vpx-extraction.laser-war-vr-2-0"
CHART = "tech-chart.pinballrebel.data-east-laser-war"
RUNTIME = "runtime.laser-war.service-walk"
SWITCH_RUNTIME = "runtime.laser-war.lwar-a83.switch-test-names"
ROM = "rom.laser-war.pia-control-registers"
PHOTOS = spatial.PHOTOS

MANUAL_FILE = "Data_East_1987_Laser_War_English_Instruction_Manual_with_paginated_schematics_better_resolution_right_half_missing_for_pages_25_34.pdf"
MANUAL_SHA256 = "f6c6a09a6c9be42d8851790a5b40060fef7a4dbd6e452e1aa89af4765783a3db"
WIRING_FILE = "Laser_War_manual.pdf"
WIRING_SHA256 = "7a7e00154eeecd9dae416d26fcb0eac8648d27c17c2c6a1d7fd1fb9a1867f162"
CHART_SHA256 = "30a1def10178a2cf7e753046ed44f07d01075a6333791669e4fe0c4e165ddfe7"
MANIFEST_SHA256 = "a4a2c13176cc604fc88bc20b277e2cffb65a2d5abb8c787e4449d01c8ccfc03d"
ROM_SCAN_SHA256 = "cd3f75afa672e1ce6f0b042e9e3788fdb5c9ff50c1cee0c431e1da2009f047d4"
# (left, right), in the order of the driver's FLIP4746 = FLIP_SWNO(47,46).
FLIP_SWNO = (47, 46)

SWITCH_DRIVES = ("GRN-BRN", "GRN-RED", "GRN-ORN", "GRN-YEL", "GRN-BLK", "GRN-BLU", "GRN-VIO", "GRN-GRY")
SWITCH_RETURNS = ("WHT-BRN", "WHT-RED", "WHT-ORN", "WHT-YEL", "WHT-GRN", "WHT-BLU", "WHT-VIO", "WHT-GRY")
LAMP_DRIVES = ("YEL-BRN", "YEL-RED", "YEL-ORN", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY")
LAMP_RETURNS = ("RED-BRN", "RED-BLK", "RED-ORN", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY")
LAMP_DRIVE_PINS = (1, 2, 3, 4, 6, 7, 8, 9)
LAMP_RETURN_PINS = (1, 2, 3, 5, 6, 7, 8, 9)

# The names of the manual's Switch I.D. Chart.
SWITCH_CHART = (
	"Plumb Tilt", "Ball Roll Tilt", "Start Button", "Right Coin", "Center Coin", "Left Coin", "Slam Tilt", "Not Used",
	"Playfield Tilt", "Ball Trough 3", "Ball Trough 2", "Ball Trough 1", "Outhole", "Sling Shot Right", "Sling Shot Left", "Not Used",
	"Laser Kick", "Left Flipper Return Lane", "Right Flipper Return Lane", "Right Outlane", "10 Point Rubber Right (2 Switches)", "Red Target (Left)", "Red Target (Center)", "Red Target (Right)",
	"Red Eject", "Star Red", "Red Spinner", "Not Used", "Ramp", "Yellow Target (Left)", "Yellow Target Spot (Center)", "Yellow Target (Right)",
	"Yellow Eject", "Yellow Star", "Blue Target (Left)", "Blue Target (Center)", "Blue Target (Right)", "Blue Eject", "Star Blue", '"W"',
	'"A"', '"R"', "Pop Bumper Red", "Pop Bumper Yellow", "Pop Bumper Blue", "Right E.O.S.", "Left E.O.S.", "Star Red (Upper Right)",
	"Star Yellow (Upper Right)", "Star Blue (Upper Right)", "Yellow Spinner", "Shooter Lane", *("Not Used",) * 12,
)
# The labels of the definition where they differ from the chart.
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 4: "Right Coin Switch", 5: "Center Coin Switch", 6: "Left Coin Switch", 14: "Right Slingshot", 15: "Left Slingshot", 26: "Red Star", 31: "Yellow Target (Center)", 39: "Blue Star",
	40: "W Lane", 41: "A Lane", 42: "R Lane", 43: "Red Pop Bumper", 44: "Yellow Pop Bumper", 45: "Blue Pop Bumper", 46: "Right Flipper Button (FLIP4746 copy)", 47: "Left Flipper Button (FLIP4746 copy)",
	48: "Red Star (Upper Right)", 49: "Yellow Star (Upper Right)", 50: "Blue Star (Upper Right)",
}
UNUSED_SWITCHES = {8, 16, 28, *range(53, 65)}
CABINET_SWITCHES = range(1, 8)
LANE, EJECT, TARGET, BUMPER, SLING = "180-5003-00", "180-5006-00", "500-5035-0", "180-5015-01", "180-5014-00"
SWITCH_PARTS = {
	9: "180-5021-00", 10: "180-5009-00", 11: "180-5009-00", 12: "180-5010-00", 13: "180-5011-00", 14: SLING, 15: SLING, 17: LANE, 18: LANE, 19: LANE, 20: LANE, 21: "500-5033-00",
	22: TARGET + "2", 23: TARGET + "2", 24: TARGET + "2", 25: EJECT, 26: LANE, 27: "180-5004-00", 29: "180-5002-00", 30: TARGET + "6", 31: TARGET + "6", 32: TARGET + "6", 33: EJECT, 34: LANE,
	35: TARGET + "5", 36: TARGET + "5", 37: TARGET + "5", 38: EJECT, 39: LANE, 40: LANE, 41: LANE, 42: LANE, 43: BUMPER, 44: BUMPER, 45: BUMPER, 46: "180-5018-00", 47: "180-5018-00",
	48: LANE, 49: LANE, 50: LANE, 51: "180-5004-00", 52: "180-5019-00",
}
SWITCH_ROLES = {
	1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 9: "internal.playfield-tilt",
	10: "trough.position-3", 11: "trough.position-2", 12: "trough.position-1", 46: "flipper.lower.right.button", 47: "flipper.lower.left.button",
}
SWITCH_NOTES = {
	5: "The chart and the cabinet page call it the center coin switch. The program's name stays as printed.",
	8: "The cabinet wiring page draws a contact here and calls it HIGH SCORE RESET; the chart prints Not Used and the program UNUSED. No key of PinMAME reaches it.",
	9: "A tilt contact on the playfield. No page shows where it stands.",
	16: "The program has a name for a second kickback contact here, which the chart, the part list and the location drawing do not have.",
	17: "The wiring page calls it KICK BACK. In the retained game the program answers it with output 15 at once while lamp 47 is lit, and not at all while that lamp is dark.",
	21: "Two switches in parallel, one behind each of two rubbers at the right edge.",
	29: "A wire through a slot in the falling end of the ramp works it.",
	31: "The wiring page calls it YELLOW TARGET (CENTER).",
	40: "The program calls the lane by its colour.", 41: "The program calls the lane by its colour.", 42: "The program calls the lane by its colour.",
}

# The names of the manual's Lamp I.D. Chart.
LAMP_CHART = (
	"Ball in Play", "Match", "Blast Again", '"W"', '"A"', '"R"', "Ramp Multiplier", "Return to Base",
	"Cannon Red", "Cannon Yellow", "Cannon Blue", "Ramp Green Shield", "Ramp Orange Arrow", "Ramp Amber Arrow", "Ramp Clear Arrow", "Red Target (Left)",
	"Red Target (Center)", "Red Target (Right)", "Hot Dog Red", "Lock Eject Red", "Red Eject Arrow Clear", "Red Eject Arrow Amber", "Red Eject Arrow Orange", "Yellow Target (Left)",
	"Yellow Target (Center)", "Yellow Target (Right)", "Hot Dog Yellow", "Eject Lock Yellow", "Yellow Eject Arrow Clear", "Yellow Eject Arrow Amber", "Yellow Eject Arrow Orange", "Blue Target (Left)",
	"Blue Target (Center)", "Blue Target (Right)", "Hot Dog Blue", "Eject Blue", "Blue Eject Arrow Clear", "Blue Eject Arrow Amber", "Blue Eject Arrow Orange", "Left Outlane",
	"Flipper Return Lanes (Left & Right)", "Bonus Holds", "2X", "3X", "4X", "5X", "Laser Kick", "Right Outlane",
	"Ion Cannon (Tip)", "Bonus 1K Red", "Bonus 2K Red", "Bonus 4K Red", "Bonus 8K Red", "Bonus 16K Red", "Bonus 1K Yellow", "Bonus 2K Yellow",
	"Bonus 4K Yellow", "Bonus 8K Yellow", "Bonus 16K Yellow", "Bonus 1K Blue", "Bonus 2K Blue", "Bonus 4K Blue", "Bonus 8K Blue", "Bonus 16K Blue",
)
LAMP_LABELS = {1: "Match", 2: "Ball in Play", 4: "W Lane", 5: "A Lane", 6: "R Lane", 20: "Lock Red Eject", 28: "Lock Yellow Eject", 36: "Lock Blue Eject"}
_SWAPPED = "The manual's chart and list print Ball in Play at 1 and Match at 2. The Lamp Tests of all three programs name them the other way round, and the retained game agrees: while a ball is in play lamp 2 is lit and lamp 1 dark, and after the last ball lamp 1 flashes with the match digits."
_COVER = "The bulb stands below the cannon's cover with the two bulbs of flash output 5. No source gives the place of the single bulb, so all of them take the cover's."
LAMP_NOTES = {
	1: _SWAPPED, 2: _SWAPPED, 9: _COVER, 10: _COVER, 11: _COVER,
	4: "The insert is in the lane of switch 40.", 5: "The insert is in the lane of switch 41.", 6: "The insert is in the lane of switch 42.",
	7: "The front bulb of flash output 25 stands below the same insert.", 12: "The front bulb of flash output 26 stands below the same insert.",
	8: "The insert is the large one in the middle of the board, on which RETURN TO BASE is printed; the four bulbs of flash output 1 stand below it too. The retained script has no callback for this lamp: it uses its `l8` lights for the cannon.",
	26: "A community chart prints `Red Target (Right)` here, a slip: the manual, the wiring page and the program agree on the yellow target.",
	41: "Two bulbs on one circuit, one in each return lane. The program names only the right one.",
	47: "While it is lit, the program answers switch 17 with the kickback.",
	49: "The lamp sits in the tip of the barrel, as the chart says and a photograph shows. The program calls it CANNON BASE. The retained script has no callback for it.",
}

# address -> (chart number, chart name, drive wire, transistor, connector pin of the CPU board, device type on the chart)
DRIVES = {
	1: ("1L", "EXPLOSION", "VIO-BRN", "Q46", "CN11-1", "#89 BULBS"), 2: ("2L", "RED HOT DOG", "VIO-RED", "Q45", "CN11-3", "#89 BULBS"), 3: ("3L", "YELLOW HOT DOG", "VIO-ORN", "Q44", "CN11-4", "#89 BULBS"),
	4: ("4L", "BLUE HOT DOG", "VIO-YEL", "Q43", "CN11-5", "#89 BULBS"), 5: ("5L", "ION CANNON", "VIO-GRN", "Q42", "CN11-6", "#89 BULBS"), 6: ("6L", "MARS YELLOW", "VIO-BLU", "Q41", "CN11-7", "COIL: 23-800"),
	7: ("7L", "MARS RED", "VIO-BLK", "Q40", "CN11-8", "#89 BULBS"), 8: ("8L", "MARS BLUE", "VIO-GRY", "Q39", "CN11-9", "#89 BULBS"),
	9: ("9", "BALL TROUGH EJECT", "BLK-BRN", "Q30", "CN12-1", "COIL: 23-840"), 10: ("10", "L/R POWER RELAY", "BRN-RED", "Q29", "CN12-2", "RELAY: 24 VDC"), 11: ("11", "G.I. RELAY", "BRN-ORN", "Q28", "CN12-4", "RELAY: 24 VDC"),
	12: ("12", "RED EJECT", "BRN-YEL", "Q27", "CN12-5", "COIL: 27-1500"), 13: ("13", "YELLOW EJECT", "BRN-GRN", "Q26", "CN12-6", "COIL: 27-1500"), 14: ("14", "BLUE EJECT", "BRN-BLU", "Q25", "CN12-7", "COIL: 27-1500"),
	15: ("15", "LASER KICK RELAY", "BRN-VIO", "Q24", "CN12-8", "RELAY: 24 VDC"), 16: ("16", "OUTHOLE", "BRN-GRY", "Q23", "CN12-9", "COIL: 23-840"),
	25: ("1R", "RAMP MULTIPLIER", "BLK-BRN", "Q46", "CN11-1", "#89 BULBS"), 26: ("2R", "GREEN SHIELD", "BLK-RED", "Q45", "CN11-3", "#89 BULBS"), 27: ("3R", "WARRIORS (Back Glass)", "BLK-ORN", "Q44", "CN11-4", "#89 BULBS"),
	28: ("4R", "LASER WIRE (Back Glass)", "BLK-YEL", "Q43", "CN11-5", "#89 BULBS"), 29: ("5R", "KNOCKER", "BLK-GRN", "Q42", "CN11-6", "COIL: 23-800"),
	30: ("6R", "NOT USED", "BLK-BLU", "Q41", "CN11-7", None), 31: ("7R", "NOT USED", "BLK-VIO", "Q40", "CN11-8", None), 32: ("8R", "NOT USED", "BLK-GRY", "Q39", "CN11-9", None),
}
# public address -> (label, transistor, coil wire, output pin, trigger wire, trigger pin, number on the wiring page, switch)
SPECIAL = {
	17: ("Red Pop Bumper", "Q11", "BLU-BRN", "CN19-7", "ORN-BRN", "CN18-5", "L17", 43), 18: ("Yellow Pop Bumper", "Q9", "BLU-RED", "CN19-4", "ORN-RED", "CN18-3", "L18", 44),
	19: ("Blue Pop Bumper", "Q8", "BLU-ORN", "CN19-3", "ORN-BLK", "CN18-2", "L19", 45), 20: ("Left Slingshot", "Q10", "BLU-YEL", "CN19-6", "ORN-YEL", "CN18-4", "L20", 15),
	21: ("Right Slingshot", "Q12", "BLU-GRN", "CN19-8", "ORN-GRN", "CN18-8", "L21", 14), 22: ("Unfitted Switched-Coil Driver", "Q13", None, "CN19-9", None, "CN18-9", None, None),
}
SOLENOID_LABELS = {
	1: "Explosion Flash", 2: "Red Hot Dog Flash", 3: "Yellow Hot Dog Flash", 4: "Blue Hot Dog Flash", 5: "Ion Cannon Flash", 6: "Mars Yellow Flash", 7: "Mars Red Flash", 8: "Mars Blue Flash",
	9: "Ball Trough Eject", 10: "L/R Power Relay", 11: "General Illumination Relay", 12: "Red Eject", 13: "Yellow Eject", 14: "Blue Eject", 15: "Laser Kick (Relay)", 16: "Outhole Kicker",
	**{n: row[0] for n, row in SPECIAL.items()}, 24: "Unused Solenoid 24", 25: "Ramp Multiplier Flash", 26: "Green Shield Flash", 27: "Warriors Flash (Back Glass)", 28: "Laser Wire Flash (Back Glass)", 29: "Knocker",
	30: "Unfitted Branch 6R", 31: "Unfitted Branch 7R", 32: "Unfitted Branch 8R", **{n: f"Inert Solenoid Address {n}" for n in range(33, 45)},
	45: "Synthetic Right Flipper Power", 46: "Synthetic Right Flipper Hold", 47: "Synthetic Left Flipper Power", 48: "Synthetic Left Flipper Hold", 49: "Simulation Ball Shooter", 50: "Reserved Solenoid 50",
}
FLASHES = {1: 4, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 25: 2, 26: 2, 27: None, 28: None}
_SPLIT = "One bulb stands below the insert on the board and one behind a clear lens on the back panel."
SOLENOID_NOTES = {
	1: "Four bulbs, wired as two pairs, below the large insert in the middle of the board.",
	5: "The wiring page calls it ION FLASH. Its two bulbs stand below the cannon's cover with lamps 9 to 11.",
	6: "It drives two flash lamps, below the two yellow domes: the wiring page draws the same circuit as for Mars Red and Mars Blue, the location drawing has two callouts, and photographs show two domes. The chart's device type is a misprint.",
	7: "Its bulbs are below the two red domes.", 8: "One bulb is below the blue dome at the right edge, the other behind the right lens on the back panel.",
	9: "It lifts the ball at the end of the trough into the shooter lane.",
	10: "It switches the +32 V of the eight shared drives between the L and the R circuits. sxx.muxSol is 10, so PinMAME publishes the drives at 25 to 32 while this output is on and at 1 to 8 while it is off.",
	11: "The relay's contacts are closed at rest: while this output is on, all general illumination is dark. The 29 placements are the sockets on the playfield; the same relay also switches the back box, the speaker panel and the coin door.",
	15: "The relay's contact grounds the kickback coil, a 23-900 on +50 V. The program decides when to fire: it does so when switch 17 closes while lamp 47 is lit.",
	25: _SPLIT, 26: _SPLIT, 27: "In the back box, behind the warriors.", 28: "In the back box, behind the title; the program calls it LASER WAR.",
	29: "It is in the back box. The German program calls it MITTE.",
}


def provenance(*refs: str) -> dict[str, object]:
	return {"status": "validated", "source_refs": list(refs)}


def not_applicable(reason: str, *refs: str) -> dict[str, object]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(name: str, locator: str) -> dict[str, object]:
	path = EXCERPT_DIR / f"{name}.md"
	return {"id": f"excerpt.laser-war.{name}", "path": path.as_posix(), "sha256": sha256_file(ROOT / path), "method": "manual", "reviewed": True, "locator": locator, "transcribed_by": "curator 2027-01-01"}


def program_name(test: str, number: int) -> str:
	return json.loads((ROOT / READINGS_PATH).read_bytes())["english"][test][str(number)]


def switch_input(number: int) -> dict[str, object]:
	column, row = divmod(number - 1, 8)
	unused, flipper = number in UNUSED_SWITCHES, number in FLIP_SWNO
	notes = f"Chart column {column + 1}, row {row + 1}, `{SWITCH_CHART[number - 1]}`."
	if flipper:
		side, button, line = ("left", 84, "427 and 480") if number == 47 else ("right", 82, "433 and 485")
		notes += (
			f" PinMAME publishes the {side} cabinet button here: FLIP4746 makes core_updateSw copy public {button} into this address on every update. A consumer drives {button}, not this address; the writes of the retained script (lines {line}) are overwritten. "
			f"On the machine the contact is the {side} flipper's second end-of-stroke switch, drawn open, and the program prints {side.upper()} EOS while the {side} flipper key is held. PinMAME does not model that contact."
		)
	elif number >= 53:
		notes += f" The Switch Test prints `{program_name('switch_test', number)}`: its table of names has ended and the names of the lamps follow it."
	else:
		notes += f" The Switch Test prints `{program_name('switch_test', number)}`."
	if number in SWITCH_NOTES:
		notes += " " + SWITCH_NOTES[number]
	if number in (10, 11, 12):
		notes += " From the outhole to the shooter lane the switches stand in the order 10, 11, 12."
	if number in (14, 15):
		notes += f" Two leaf switches behind the rubber. Contacts of their own trigger the coil at {next(public for public, entry in SPECIAL.items() if entry[7] == number)}."
	if number in (43, 44, 45):
		notes += f" A second contact triggers the coil at {next(public for public, entry in SPECIAL.items() if entry[7] == number)}."
	if not unused:
		notes += " The contact is open at rest."
	physical: dict[str, object] = {"notes": notes}
	if number in SWITCH_PARTS:
		physical["part_number"] = SWITCH_PARTS[number]
	if not unused:
		physical["quantity"] = 2 if number in (14, 15, 21) else 1
		physical["location"] = "cabinet" if number in CABINET_SWITCHES else "flipper assembly; PinMAME delivers the cabinet button" if flipper else "playfield"
	refs = [MANUAL, WIRING, RUNTIME, CORE] + ([SWITCH_RUNTIME] if number == 17 else []) + ([] if unused else [SCRIPT])
	result: dict[str, object] = {
		"id": f"switch.matrix-{number}", "label": f"Unused Switch {number}" if unused else SWITCH_LABELS.get(number, SWITCH_CHART[number - 1]), "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": [{"namespace": "pinmame.switch", "value": str(number)}, {"namespace": "manual.address", "value": str(number)}], "availability": "unused" if unused else "used", "normally_closed": False,
		"physical": physical, "wiring": {"board": "CPU board 520-5003-00", "drive_wire": SWITCH_DRIVES[column], "return_wire": SWITCH_RETURNS[row]}, "provenance": provenance(*refs),
	}
	if number in (10, 11, 12):
		result["initial_active"] = True
	if number in SWITCH_ROLES:
		result["roles"] = [SWITCH_ROLES[number]]
	if unused:
		result["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
	elif number in CABINET_SWITCHES or flipper:
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, WIRING, CORE)
	elif number == 9:
		result["spatial"] = not_applicable("internal_nonvisual", MANUAL, RUNTIME)
	return result


def service_inputs() -> list[dict[str, object]]:
	rows = (
		(-7, "Black Button / Step", "service.advance", False, "A push-button, open at rest. Public 1 is the pressed button. It steps through the audits and the tests."),
		(-6, "Green Button / Forward-Reverse", "service.updown", True,
			"A push-button that stays up or down: up is Forward, down is Reverse. The cabinet page prints (CLOSED) below FOR and (OPENED) below REV. PinMAME publishes the closed contact, Forward, as 0 and the open one, Reverse, as 1. "
			"The CPU board and the interrupt routine turn a closed contact into the flag that public 0 sets, and in the retained runs STEP enters the diagnostics only after one press has set the input to 1, which the manual gives for Reverse. DE_COMPORTS declares a toggle: each press of its key changes the level."),
	)
	result: list[dict[str, object]] = [{
		"id": f"switch.diagnostic{device}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": device}, "aliases": [{"namespace": "pinmame.switch", "value": str(device)}],
		"availability": "used", "roles": [role], "normally_closed": closed, "physical": {"quantity": 1, "location": "coin door", "notes": note},
		"spatial": not_applicable("cabinet_or_service", WIRING, CORE), "provenance": provenance(CORE, MANUAL, WIRING, ROM, RUNTIME),
	} for device, label, role, closed, note in rows]
	result.append({
		"id": "dip.jumper-w7", "label": "CPU Jumper J8 (PinMAME: Jumper W7)", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": [{"namespace": "pinmame.dip", "value": "0"}], "availability": "used",
		"physical": {"quantity": 1, "location": "CPU board in the back box", "notes": "One jumper. PinMAME publishes it under the Williams name W7, as bit 7 of port A of the PIA at $2800; on the Data East board that line's jumper is J8. The jumper table in the RoboCop manual lists J8 as installed for this game. A fitted J8 reads 0, which is PinMAME's default: leave it at 0."},
		"spatial": not_applicable("dip_switch", CORE, WIRING), "provenance": provenance(CORE, WIRING),
	})
	return result


def lamp_output(number: int) -> dict[str, object]:
	column, row = divmod(number - 1, 8)
	notes = f"Chart `{LAMP_CHART[number - 1]}`. The Lamp Test prints `{program_name('lamp_test', number)}`."
	if number in LAMP_NOTES:
		notes += " " + LAMP_NOTES[number]
	backbox = number in (1, 2)
	result: dict[str, object] = {
		"id": f"lamp.matrix-{number}", "label": LAMP_LABELS.get(number, LAMP_CHART[number - 1]), "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number},
		"aliases": [{"namespace": "pinmame.lamp", "value": str(number)}, {"namespace": "manual.address", "value": str(number)}], "availability": "used",
		"physical": {"quantity": 2 if number == 41 else 1, "location": "back box" if backbox else "playfield", "notes": notes},
		"wiring": {"board": "CPU board 520-5003-00", "drive_wire": LAMP_DRIVES[column], "drive_connection": f"CN7-{LAMP_DRIVE_PINS[column]}", "return_wire": LAMP_RETURNS[row], "return_connection": f"CN6-{LAMP_RETURN_PINS[row]}"},
		"provenance": provenance(MANUAL, WIRING, RUNTIME, *(() if number in (1, 2, 8, 49) else (SCRIPT,))),
	}
	if backbox:
		result["roles"] = ["cabinet.backbox-lamp"]
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, RUNTIME)
	return result


def driven_output(number: int) -> dict[str, object]:
	"""An output with a drive of its own in the chart: 1 to 16 and 25 to 32."""
	printed, name, wire, transistor, pin, device = DRIVES[number]
	fitted, flash = number < 30, number in FLASHES
	notes = f"Chart `{printed} {name}`" + (f", `{device}`." if device else ".")
	if fitted:
		notes += f" The Coil Test prints `{program_name('coil_test', number)}`."
	else:
		notes += f" No load is fitted: the chart prints NOT USED and the wiring page draws no branch. PinMAME still publishes the bit of {transistor} here while output 10 is on, so this address can come on when output {number - 24} overlaps the relay. Ignore it."
	if number in SOLENOID_NOTES:
		notes += " " + SOLENOID_NOTES[number]
	if flash and number < 27:
		notes += f" {FLASHES[number]} No. 89 bulbs."
	physical: dict[str, object] = {"notes": notes}
	if fitted:
		physical["location"] = "back box" if number in (10, 27, 28, 29) else "playfield and back panel" if number in (8, 25, 26) else "playfield"
	if flash:
		if FLASHES[number]:
			physical["quantity"] = FLASHES[number]
		else:
			physical["notes"] = notes + " The chart prints `#89 BULBS`; no page gives their number."
	elif number == 11:
		physical.update(quantity=29, location="playfield, back box and coin door")
	elif fitted:
		physical["quantity"] = 1
		if device.startswith("COIL: "):
			physical["part_number"] = device.removeprefix("COIL: ")
	wiring: dict[str, object] = {"board": "CPU board 520-5003-00", "driver_transistor": transistor, "drive_wire": wire}
	if pin:
		wiring["drive_connection"] = pin
	if fitted:
		wiring.update(power_wire="RED" if 9 <= number <= 16 else "BRN" if number <= 8 else "ORN", nominal_voltage_v=32, voltage_type="dc")
	kind = "flasher" if flash else "gi" if number == 11 else "relay" if number in (10, 15) else "coil" if fitted else "virtual"
	result: dict[str, object] = {"kind": kind, "availability": "used" if fitted else "unused", "physical": physical, "wiring": wiring, "provenance": provenance(MANUAL, WIRING, CORE, *((RUNTIME,) if fitted or number == 31 else ()), *((SCRIPT,) if fitted and number != 10 else ()))}
	if not fitted:
		result["spatial"] = not_applicable("virtual", MANUAL, WIRING, CORE)
	elif number == 10:
		result["spatial"] = not_applicable("internal_nonvisual", MANUAL, CORE)
	elif number in (27, 28, 29):
		result["roles"] = ["cabinet.knocker" if number == 29 else "cabinet.backbox-flasher"]
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, WIRING)
	return result


def switched_output(number: int) -> dict[str, object]:
	"""The six coils that a contact of their own fires: 17 to 22."""
	_, transistor, wire, output, trigger_wire, trigger, printed, switch = SPECIAL[number]
	notes = (
		f"{transistor}, output {output}, trigger {trigger}. {data_east_switched_coils.pairing_note(number, 'coil-chart', 'rom-pia-control-registers')} "
	)
	result: dict[str, object] = {"provenance": provenance(CORE, WIRING, ROM, *((CHART, RUNTIME) if switch else (CHART,)))}
	if switch:
		notes += f"The wiring page calls the coil {printed}. On the machine a contact beside switch {switch} ({trigger_wire}) fires it while Game On enables the circuit, so a recreation fires it from switch {switch}. The retained script does so too and binds no callback here."
		result.update(kind="coil", availability="used", physical={"part_number": "23-800", "quantity": 1, "location": "playfield", "notes": notes},
			wiring={"board": "CPU board 520-5003-00", "driver_transistor": transistor, "drive_wire": wire, "drive_connection": output, "control_wire": trigger_wire, "control_connection": trigger, "power_wire": "RED", "nominal_voltage_v": 32, "voltage_type": "dc"})
	else:
		result.update(kind="virtual", availability="unused", physical={"notes": notes + "No load is fitted: the wiring page draws five coils, and a community chart prints Not Used for this transistor."},
			wiring={"board": "CPU board 520-5003-00", "driver_transistor": transistor, "drive_connection": output}, spatial=not_applicable("virtual", WIRING, CORE))
	return result


def internal_output(number: int) -> dict[str, object]:
	"""The addresses without a drive: 23, 24 and 33 to 50."""
	if number == 23:
		return {"kind": "control_signal", "availability": "used", "physical": {"notes": "It enables the flippers and the six switched coils. The program sets it through CB2 of the PIA at $2100 (excerpt rom-pia-control-registers). It is on while a game runs."},
			"spatial": not_applicable("internal_nonvisual", CORE), "provenance": provenance(CORE, ROM, RUNTIME)}
	if 45 <= number <= 48:
		side, button = ("right", 82) if number < 47 else ("left", 84)
		note = (f"PinMAME makes this state itself: core_updateSw sets it while public {button}, the {side} cabinet button, is closed and output 23 is on. No drive of the CPU board belongs to it. "
			f"The {side} flipper is one tapped coil that the cabinet button grounds. 45 and 47 stand for the lifting winding, 46 and 48 for the holding one. The retained script moves the flipper from it.")
		return {"kind": "virtual", "availability": "used", "physical": {"notes": note}, "spatial": not_applicable("virtual", CORE), "provenance": provenance(CORE, WIRING, SCRIPT)}
	note = {24: "Nothing drives this address.", 49: "PinMAME's simulator uses it for a ball shooter. The machine has a plunger.", 50: "Reserved."}.get(number, "The platform has this address, but this driver does not fill it.")
	return {"kind": "virtual", "availability": "unused", "physical": {"notes": note}, "spatial": not_applicable("virtual", CORE), "provenance": provenance(CORE)}


def solenoid_output(number: int) -> dict[str, object]:
	build = driven_output if number in DRIVES else switched_output if number in SPECIAL else internal_output
	printed = DRIVES[number][0] if number in DRIVES else SPECIAL[number][6] if number in SPECIAL else None
	return {
		"id": "coil.game-on" if number == 23 else f"coil.driver-{number}", "label": "Game On (Flipper and Switched-Coil Enable)" if number == 23 else SOLENOID_LABELS[number], "binding": {"group": "pinmame.output.solenoid", "device": number},
		"aliases": [{"namespace": "pinmame.solenoid", "value": str(number)}, *([{"namespace": "manual.address", "value": printed}] if printed else [])], **build(number),
	}


def displays() -> list[dict[str, object]]:
	rows = (("Player 1 alphanumeric display", 1, 7), ("Player 2 alphanumeric display", 9, 7), ("Player 3 numeric display", 21, 7), ("Player 4 numeric display", 29, 7),
		("Credit/Match digit 1", 20, 1), ("Credit/Match digit 2", 28, 1), ("Ball-in-play digit 1", 0, 1), ("Ball-in-play digit 2", 8, 1))
	return [{"id": f"display.segment-{index}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width,
		"spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "provenance": provenance(CORE, MANUAL, RUNTIME)} for index, (label, start, width) in enumerate(rows)]


def mechanism(name: str, label: str, kind: str, actuators: tuple[int, ...], sensors: tuple[int, ...], behavior: str, *refs: str, **more: object) -> dict[str, object]:
	return {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": [f"coil.driver-{n}" for n in actuators], "sensors": [f"switch.matrix-{n}" for n in sensors], "behavior": behavior, **more, "provenance": provenance(*(refs or (MANUAL, WIRING, SCRIPT, RUNTIME)))}


def mechanisms() -> list[dict[str, object]]:
	switched = (MANUAL, WIRING, CORE, ROM, SCRIPT)
	result = [
		mechanism("ball-trough", "Three-ball trough", "other", (9,), (10, 11, 12), "Three balls rest on switches 10, 11 and 12, in this order from the outhole to the shooter lane. Output 9 lifts the ball on 12 into the shooter lane, and the others roll on.", MANUAL, WIRING, SCRIPT, RUNTIME, PHOTOS,
			positions=[{"id": f"trough.position-{position}", "label": label, "sensors": [f"switch.matrix-{number}"]} for position, label, number in ((3, "Rear trough position", 10), (2, "Middle trough position", 11), (1, "Front/eject position", 12))]),
		mechanism("outhole", "Outhole feeder", "kicker", (16,), (13,), "A drained ball rests on switch 13. Output 16 kicks it into the trough; in the retained game the program fires it as soon as 13 closes."),
	]
	paths = {"red": ("The ball comes through the left lane, the red spinner and star 26.", 12, 25), "yellow": ("The ball comes through the lane right of the ramp, the yellow spinner and star 34, and below the ramp.", 13, 33), "blue": ("It is at the right edge behind star 39.", 14, 38)}
	for colour, (path, coil, switch) in paths.items():
		result.append(mechanism(f"{colour}-eject", f"{colour.capitalize()} eject saucer", "kicker", (coil,), (switch,), f"A hole that holds one ball on switch {switch}. Output {coil} throws it out. {path} In the retained game the program fires all three ejects together at the start of the game and at the end of each ball.", MANUAL, WIRING, SCRIPT, RUNTIME, PHOTOS))
	result.append(mechanism("kickback", "Left outlane kickback", "kicker", (15,), (17,), "Output 15 is a relay whose contact grounds the kickback coil at the foot of the left outlane. While lamp 47 is lit, the program answers switch 17 with output 15 at once and the coil throws the ball back up the lane. While 47 is dark, the ball drains. Adjustment 45 lights it at the start of each ball.", MANUAL, WIRING, CHART, SCRIPT, RUNTIME))
	for name, label, coil in (("left-slingshot", "Left slingshot", 20), ("right-slingshot", "Right slingshot", 21), ("red-pop-bumper", "Red pop bumper", 17), ("yellow-pop-bumper", "Yellow pop bumper", 18), ("blue-pop-bumper", "Blue pop bumper", 19)):
		switch = SPECIAL[coil][7]
		result.append(mechanism(name, label, "kicker", (coil,), (switch,), f"A contact beside switch {switch} fires the coil without the program while Game On (23) is on. Public {coil} never shows it, so a recreation fires it from switch {switch}.", *switched))
	for side, outputs, switch, button in (("left", (47, 48), 47, 84), ("right", (45, 46), 46, 82)):
		result.append(mechanism(f"{side}-flipper", f"{side.capitalize()} flipper", "other", outputs, (switch,), f"One coil with a tap, 23-620/30-2600, on +50 V. The {side} cabinet button grounds it while the program enables the flippers. A contact at the flipper bridges the holding winding until the flipper is up. PinMAME makes {outputs[0]} and {outputs[1]} and switch {switch} from the button, public {button}.", CORE, WIRING, CHART, SCRIPT, assembly_part_number="515-5038-00"))
	result += [
		mechanism("red-spinner", "Red spinner", "rotary", (), (27,), "A spinning target across the left lane. As it turns, its wire works switch 27 below the board.", MANUAL, SCRIPT, PHOTOS, assembly_part_number="515-5004-10"),
		mechanism("yellow-spinner", "Yellow spinner", "rotary", (), (51,), "A spinning target across the lane right of the ramp. As it turns, its wire works switch 51 below the board.", MANUAL, SCRIPT, PHOTOS, assembly_part_number="515-5004-10"),
		mechanism("ramp", "Ramp around the cannon", "other", (), (29,), "The ramp rises from the middle of the board and turns around the cannon; on its falling end the ball closes switch 29. A wire ramp then takes it across the board to the right edge and lets it go behind the right slingshot. Nothing on the ramp moves.", MANUAL, SCRIPT, PHOTOS, assembly_part_number="515-5028-00"),
		mechanism("manual-plunger", "Plunger and shooter lane", "other", (), (52,), "A ball in the shooter lane rests on switch 52. The player's plunger sends it up a wire ramp along the right edge, through the back panel and out above the W lane. There is no shooter coil.", MANUAL, SCRIPT, PHOTOS),
	]
	return result


def sources() -> list[dict[str, object]]:
	manual = {"kind": "manual", "license": "NOASSERTION", "attribution": "Data East Pinball; scan hosted by the Internet Pinball Database", "rights": "NOASSERTION", "acquired_at": "2027-01-01T12:19:26Z"}
	generated = {"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external."}
	script_lines = "SolCallback 1-9, 11-16 and 25-29 (lines 501-526); trough, outhole and ejects (lines 533-579 and 914-1029); switch handlers (lines 769-812); lamp callbacks from line 4523, none for 8 and 49"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "license": "BSD-3-Clause", "locator": "src/wpc/driver.c lines 465-467; src/wpc/degames.c lines 131, 138 and 145: lwar_a83 is the root, lwar_e90 and lwar_a81 are clones"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "license": "BSD-3-Clause",
			"locator": "src/wpc/degames.c lines 77-80, 86, 91-95 and 124: INITGAMES11(lwar, GEN_DE, de_dispAlpha1, FLIP4746, SNDBRD_DE1S, 0, 0), the display layout and muxSol 10; src/wpc/s11.c lines 537-556 setSSSol with the Data East order, line 372 the jumper, lines 618-623 and 714-749 the PIA lines; src/wpc/s11.h lines 30-42 DE_COMPORTS; src/wpc/core.c core_updateSw from line 1793"},
		{"id": MANUAL, **manual, "uri": f"https://www.ipdb.org/files/1415/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE,
			"locator": f"IPDB machine 1415; retained at external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb. 42 pages, 12,035,989 bytes; a PDF page is the printed page plus 2. Charts on PDF pages 19-24, parts on 37-38, adjustments on 8-15, tests on 16-24.",
			"excerpts": [excerpt("switch-matrix", "PDF pages 19-20, and the switch wiring of the second scan"), excerpt("lamp-matrix", "PDF pages 21-22, and the lamp wiring of the second scan"), excerpt("coil-chart", "PDF pages 23-24, and the coil wiring and CPU sheet 3 of the second scan"), excerpt("playfield-parts", "PDF pages 37-38")]},
		{"id": WIRING, **manual, "uri": f"https://www.ipdb.org/files/1415/{WIRING_FILE}", "sha256": WIRING_SHA256, "original_filename": WIRING_FILE,
			"locator": f"IPDB machine 1415, a second scan of the manual with complete wiring pages; retained at external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb. 51 pages, 7,361,211 bytes. Cabinet wiring on PDF page 24, back box 26-27, coils 28-29, switches 33-34, lamps 35-36, CPU board 37-43, power supply 46.",
			"excerpts": [excerpt("cabinet-and-power", "PDF pages 24-27, 35-38 and 46")]},
		{"id": CHART, "kind": "service_diagnostic", "uri": f"external:pinmame-manuals/by-machine/{MACHINE_ID}/pinballrebel/Data_East_Laser_War_Tech_Chart.pdf", "sha256": CHART_SHA256, "original_filename": "Data_East_Laser_War_Tech_Chart.pdf", "acquired_at": "2026-08-09T18:53:30Z",
			"license": "Redistribution status not supplied", "rights": "NOASSERTION", "attribution": "Inkochnito technical chart, hosted by PinballRebel", "locator": "A community chart of 2021, page 1. Used only for the coil types that the manual does not give.", "excerpts": [excerpt("community-chart-coil-types", "Page 1, coil and flipper tables")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/data-east/laser-war-1987/{spatial.GAME.table.filename}", "sha256": spatial.GAME.table.sha256, "revision": "2.0", "known_working": True, "source_id": "retained-known-working-laser-war-2.0",
			"original_filename": spatial.GAME.table.filename, "license": "Community table; redistribution terms not supplied", "attribution": "UnclePaulie, based on Herwey with credited contributors", "locator": "vpxtool git:0561bb4; playfield bounds (0,0)-(964,2162)"},
		{"id": SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/data-east/laser-war-1987/vpxtool-extract/script.vbs", "sha256": spatial.GAME.table.script_sha256, "revision": "table version 2.0", "license": "Community script; redistribution terms not supplied", "attribution": "UnclePaulie, Herwey and credited contributors", "locator": script_lines},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "original_filename": "de.vbs", "sha256": VPM_DE_SHA256, "acquired_at": "2026-09-25T23:32:01Z", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers",
			"locator": f"The library that the retained table loads (script.vbs line 298), retained with core.vbs (SHA-256 {VPM_CORE_SHA256}). It defines swLRFlip = 82 and swLLFlip = 84 and sets them from the flipper keys.", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62-79 and 94-111; core.vbs lines 2061-2062 and 2090; script.vbs lines 298, 313, 416-461 and 464-494")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": MANIFEST_PATH.as_posix(), "sha256": MANIFEST_SHA256, "revision": "vpxtool git:0561bb4", "locator": "2927 files; canonical manifest SHA-256 9642a642737c4513b1a26d311a5c298e0f7c511e83f7bdfad7d70f0e211c10c1, the SHA-256 of the UTF-8 JSON object without manifest_sha256, with sorted keys, compact separators and ensure_ascii=False"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": RUNTIME_PATH.as_posix(), "sha256": sha256_file(ROOT / RUNTIME_PATH), "revision": PINMAME_REVISION, **generated, "locator": "Four runs, each from a new state directory: the Switch, Lamp and Coil Tests of lwar_a83, lwar_a81 and lwar_e90 (tools/harness-scenarios/data-east/lwar-service-walk.json), and a three-ball game on lwar_a83 (lwar-gameplay.json). Built by tools/build_laser_war_runtime_evidence.py."},
		{"id": SWITCH_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{SWITCH_RUNTIME_PATH.as_posix()}", "sha256": sha256_file(ROOT / SWITCH_RUNTIME_PATH), "revision": PINMAME_REVISION, **generated, "locator": "Two runs of lwar_a83's Switch Test with every address held for 3 s after a reference closure (tools/harness-scenarios/data-east/lwar-a83-switch-test-names.json). Public 17 prints LEFT KICKBCK."},
		{"id": ROM, "kind": "rom_static_analysis", "uri": f"local:review-artifacts/{MACHINE_ID}/rom-scan-20270101/pia-control-registers.txt", "sha256": ROM_SCAN_SHA256, "license": "NOASSERTION", "attribution": "Data East game code; ROM bytes remain external", "locator": "Every instruction of the three CPU programs that names a PIA control register or its copy in RAM", "excerpts": [excerpt("rom-pia-control-registers", "Who writes the PIA control registers, and how the service buttons are read")]},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/laser-war-club", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T12:25:43Z", "license": "NOASSERTION", "rights": "NOASSERTION; retained for local research, not redistributed", "attribution": "Owners and sellers on Pinside, and IPDB",
			"locator": f"99 photographs, retained at external:pinmame-review-artifacts/{MACHINE_ID}/photos-20270101; sources.json gives the page, the address and the digest of each, and this record's digest is the folder's manifest", "excerpts": [excerpt("owner-photographs", "What the photographs show")]},
		aimed_lamps.source(spatial.CANNON),
	]


def build_machine() -> dict[str, object]:
	button_notes = {side: (
		f"The retained script's {side} flipper key reaches it through DE.VBS (excerpt vpm-script-library-flippers), and while it is held the Switch Test prints {side.upper()} EOS at {number}. "
		f"On the machine the {side} cabinet button, drawn open on the cabinet page, grounds the flipper coil.") for side, number in (("left", 47), ("right", 46))}
	inputs = [*service_inputs(), *(switch_input(number) for number in range(1, 65)), *flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP4746 = FLIP_SWNO(47,46)", core_refs=(CORE,), button_refs=(SCRIPT, VPM_DE_LIBRARY_SOURCE, WIRING, RUNTIME), button_notes=button_notes, button_normally_closed=False,
		unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,))]
	driver = {"year": "1987", "manufacturer": "Data East", "flags": 0}
	same = "It has the same hardware block, display layout and sound ROMs as lwar_a83, and its service tests name the same device at every address."
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement")
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Laser War", "manufacturer": "Data East", "year": 1987, "kind": "physical_pinball", "ipdb_id": 1415, "opdb_id": "G5one-MQY5V", "playfield": {"width": 964.0, "height": 2162.0, "units": "vpx", "provenance": provenance(TABLE)}},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in dimensions}},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True},
		"drivers": [
			{"id": "lwar_a83", "description": "Laser War (8.3)", **driver, "physical_compatibility": "identical", "variant_notes": "The root. Program ROM lwar8-3.c5, SHA1 54db2342bdd15b16fee906dc65f183a957fd0012. The retained table runs it."},
			{"id": "lwar_a81", "clone_of": "lwar_a83", "description": "Laser War (8.1)", **driver, "physical_compatibility": "compatible", "variant_notes": f"An earlier program, ROM c100_g8.256, SHA1 edab4b7fab4a016e653a546110a4bc8c563e7cb7. {same}"},
			{"id": "lwar_e90", "clone_of": "lwar_a83", "description": "Laser War (9.0 Europe)", **driver, "physical_compatibility": "compatible", "variant_notes": f"The European program, ROM lwar9-0.e5, SHA1 10dade79ded71625770ec7e21ea50b7aa64023d0. It prints German. {same}"},
		],
		"inputs": inputs, "outputs": [*(solenoid_output(number) for number in range(1, 51)), *(lamp_output(number) for number in range(1, 65))], "displays": displays(), "mechanisms": mechanisms(),
		"relationships": [
			*({"id": f"relationship.lr-relay-{number}", "kind": "relay_gated", "source": "coil.driver-10", "destination": f"coil.driver-{number}", "provenance": provenance(CORE, MANUAL, WIRING, RUNTIME)} for number in range(25, 30)),
			*flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={number: f"switch.matrix-{number}" for number in FLIP_SWNO}, refs=(CORE,)),
		],
		"sources": sources(), "knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


KNOWLEDGE = """# Data East Laser War (1987)

Machine definition: `{definition}`

## Identity

Laser War was Data East's first pinball machine: May 1987, 2,569 units (IPDB 1415). PinMAME has three programs for it, `lwar_a83` (the root), `lwar_a81` and the European `lwar_e90`, which prints German. They share the hardware block, the display layout and the sound ROMs, and their service tests name the same device at every address.

`INITGAMES11(lwar, GEN_DE, de_dispAlpha1, FLIP4746, SNDBRD_DE1S, 0, 0)` sets generation `0x1000` and relay output 10. The display board has two rows of seven letters, two rows of seven digits and four single digits for credits and ball in play. PinMAME publishes them as eight displays.

## What a recreation drives and reads

- **Flippers:** drive 82 (right) and 84 (left), never 46 and 47. PinMAME copies the buttons into 46 and 47 on every update and makes 45/46 and 47/48 from them.
- **Pop bumpers and slingshots:** fire them from their own switches. Public 17 to 22 always read 0 (see below).
- **Relay 10** moves the eight shared drives from 1-8 to 25-32. PinMAME has already applied it. 30, 31 and 32 have no load but can come on for a moment when output 6, 7 or 8 overlaps the relay: ignore them.
- **General illumination:** output 11 turns it **off** while it is on.
- **Kickback:** output 15 fires it. The program decides, from switch 17 and lamp 47.
- **Trough:** start with 10, 11 and 12 closed.
- **Service:** the Forward/Reverse button (-6) stays up or down. Forward is a closed contact and reads 0; Reverse reads 1. The diagnostics need 1. Step (-7) is 1 while pressed.

## The switched coils

| Public | Coil | Transistor | Fires from switch | Number on the wiring page |
| ---: | --- | --- | ---: | --- |
| 17 | Red pop bumper | Q11 | 43 | L17 |
| 18 | Yellow pop bumper | Q9 | 44 | L18 |
| 19 | Blue pop bumper | Q8 | 45 | L19 |
| 20 | Left slingshot | Q10 | 15 | L20 |
| 21 | Right slingshot | Q12 | 14 | L21 |
| 22 | not fitted | Q13 | | |

Transistor, switch and printed number are this game's. The public number is a convention of this project (docs/PLATFORMS.md). On the CPU board only the trigger contact and the enable line reach a coil's gate, so the wiring gives the coils no public address. This record uses the order of Data East's later REV.B board, whose PIA lines do reach the gates. The wiring page counts the five coils in the same order, L17 to L21. A community chart counts by transistor instead, Q8 to Q13 as 17 to 22. An earlier version of this record used the order of the comments in `s11.c`, which fits no Data East board.

PinMAME would publish the six PIA lines here. All three programs set these lines high at start-up and never let one fall, so nothing ever appears at 17 to 22.

## Playfield

- **Lanes and saucers.** Left lane: red spinner (27), star 26, red eject (25, output 12). Lane right of the ramp: yellow spinner (51), star 34, then below the ramp the yellow eject (33, output 13). Right edge: star 39, then the blue eject (38, output 14).
- **Ramp.** It rises from the middle of the board and turns around the cannon. Switch 29 is on its falling end. A wire ramp takes the ball across the board to the right edge and lets it go behind the right slingshot.
- **Plunger.** A second wire ramp takes the ball up the right edge, through the back panel and out above the W lane.
- **Targets.** Three banks of three fixed targets: red 22-24, yellow 30-32, blue 35-37. Each target has a lamp, and each bank a hot dog insert with a lamp and two flash bulbs.
- **Left outlane.** Switch 17 and the kickback.
- Nothing on the playfield is driven by a motor or a magnet, and there are no drop targets and no diverter.

The cannon is a fixed toy. Lamps 9, 10 and 11 and flash output 5 shine through its cover, and lamp 49 is the tip of the barrel. The round cover carries the barrel and turns with it by hand, so the barrel points a different way on every machine: on those photographed its tip lies up to 0.1 of the board apart.

@CANNON@

The large insert in the middle carries lamp 8, RETURN TO BASE, and the four bulbs of the explosion flash.

## Flash lamps

| Output | Bulbs |
| ---: | --- |
| 1 | four below the large insert |
| 2, 3, 4 | two below the red, yellow and blue hot dog |
| 5 | two below the cannon's cover |
| 6 | the two yellow domes |
| 7 | the two red domes |
| 8 | the blue dome, and the right lens on the back panel |
| 25 | the Ramp Multiplier insert, and the middle lens |
| 26 | the Green Shield insert, and the left lens |
| 27, 28 | the back glass |

## Where the sources differ

- Lamps 1 and 2: the manual has them the wrong way round. 1 is Match, 2 is Ball in Play. The programs say so, and a retained game shows it.
- Output 6, Mars Yellow: the manual's chart prints a coil type. It is two flash lamps.
- Lamp 49: the program calls it CANNON BASE, the chart Ion Cannon (Tip). It is the tip.
- Switch 8: the cabinet page draws a high score reset button, the chart prints Not Used and the program UNUSED.
- Switches 46 and 47: the manual prints the flippers' end-of-stroke contacts. PinMAME delivers the cabinet buttons there.
- CN10 and CN14: the wiring pages number some pins differently. Wires and functions agree.

## Rules that a table author meets

- The program serves a ball with output 9 and takes a drained one with 16 as soon as switch 13 closes.
- It fires all three ejects together at the start of a game and at the end of each ball.
- Adjustment 45 lights the kickback at the start of each ball; the factory setting is on.
- Adjustment 20 lets an eject light one target of its colour (on). 21, 22, 23 and 38 keep the lit W-A-R lanes (on), the special (off), the targets (on) and the arrows (on) from ball to ball.

## The retained table

Its script has no callback for lamps 8 and 49; its `l8` lights belong to the cannon flash. It writes 46 and 47 itself, without effect, since PinMAME overwrites them. It fires the bumpers and slingshots from their switches and the kickback from output 15.

## Placements

All placements are `validated`. Those on the board come from photographs of four bare boards and two undersides; those above the board and on the back panel from photographs of assembled machines through cameras. The spatial report has the measure of each. Some lamps share a place because their bulbs stand below one insert or one cover, and their notes say so.
""".replace("@CANNON@", "\n\n".join(place["text"] for place in aimed_lamps.places(spatial.CANNON).values()))


def json_text(value: object) -> str:
	return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def desired_files() -> dict[Path, str]:
	machine = build_machine()
	report = spatial.report(machine, ROOT)
	return {MACHINE_PATH: json_text(machine), SEED_PATH: json_text(machine), SPATIAL_JSON_PATH: json_text(report), SPATIAL_MD_PATH: spatial.report_markdown(report), KNOWLEDGE_PATH: KNOWLEDGE.format(definition=MACHINE_PATH.as_posix())}


def same_text(path: Path, expected: str) -> bool:
	return path.is_file() and path.read_text(encoding="utf-8").replace("\r\n", "\n") == expected


def generate() -> None:
	if (ROOT / PARTIAL_PATH).exists():
		raise RuntimeError(f"{PARTIAL_PATH.as_posix()} still exists")
	if sha256_file(ROOT / MANIFEST_PATH) != MANIFEST_SHA256:
		raise RuntimeError(f"{MANIFEST_PATH.as_posix()} does not match its pinned digest")
	for path, text in desired_files().items():
		write_text(ROOT / path, text)
	rebuild_catalog(ROOT)
	write_coverage_report(ROOT)


def check() -> None:
	files = desired_files()
	drift = [path.as_posix() for path, text in files.items() if not same_text(ROOT / path, text)]
	if sha256_file(ROOT / MANIFEST_PATH) != MANIFEST_SHA256:
		drift.append(MANIFEST_PATH.as_posix())
	if (ROOT / PARTIAL_PATH).exists():
		drift.append(PARTIAL_PATH.as_posix())
	catalog = load_json(ROOT / "catalog/pinmame.json")
	rows = [row for row in catalog["machines"] if row["id"] == MACHINE_ID]
	drivers = {row["id"]: row for row in catalog["drivers"]}
	if len(rows) != 1 or rows[0].get("definition") != MACHINE_PATH.as_posix() or rows[0].get("definition_sha256") != content_sha256(json.loads(files[MACHINE_PATH])) or any(drivers[name].get("machine_id") != MACHINE_ID for name in DRIVERS):
		drift.append("catalog/pinmame.json")
	coverage, queue = build_coverage_report(ROOT), build_curation_queue(ROOT)
	generated = {"reports/coverage.json": json_text(coverage), "reports/coverage.md": render_coverage_markdown(coverage), "reports/curation-queue.json": json_text(queue), "reports/curation-queue.md": render_curation_queue_markdown(queue)}
	drift += [path for path, text in generated.items() if not same_text(ROOT / path, text)]
	if drift:
		raise SystemExit("drift: " + ", ".join(sorted(drift)))


def main() -> int:
	parser = argparse.ArgumentParser(description="Generate the reviewed Data East Laser War record")
	parser.add_argument("--check", action="store_true", help="report drift instead of writing")
	check() if parser.parse_args().check else generate()
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

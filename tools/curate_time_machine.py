"""Curator for Data East Time Machine (1988): one table of facts per address, rendered into the definition, the note and the reports."""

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
import time_machine_spatial as spatial


ROOT = Path(__file__).resolve().parents[1]
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
MACHINE_ID = "data-east.time-machine.1988"
MACHINE_PATH = Path("machines/author-ready/data-east/time-machine-1988.json")
PARTIAL_PATH = Path("machines/partial/data-east/time-machine-1988.json")
SEED_PATH = Path("tools/seeds/data-east/time-machine-1988.json")
SPATIAL_JSON_PATH = Path("reports/spatial/data-east/time-machine-1988.json")
SPATIAL_MD_PATH = Path("reports/spatial/data-east/time-machine-1988.md")
KNOWLEDGE_PATH = Path("knowledge/data-east/time-machine-1988.md")
RUNTIME_PATH = Path("evidence/runtime/data-east/time-machine-service-walk.json")
READINGS_PATH = Path("tools/seeds/data-east/time-machine-1988-service-readings.json")
MANIFEST_PATH = Path("tools/seeds/data-east/time-machine-1988-extraction-manifest.json")
EXCERPT_DIR = Path("evidence/excerpts") / MACHINE_ID
DRIVERS = ("tmac_a24", "tmac_a18", "tmac_g18")

CATALOG = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE = f"pinmame.core.{PINMAME_REVISION[:12]}"
MANUAL = spatial.MANUAL
TABLE = spatial.TABLE
SCRIPT = "vpx-script.time-machine-2.4.1"
EXTRACTION = "vpx-extraction.time-machine-2.4.1"
RUNTIME = "runtime.time-machine.service-walk"
ROM = "rom.time-machine.pia-control-registers"
CPU_RUNS = "rom.time-machine.cpu-runs"
PHOTOS = spatial.PHOTOS

MANUAL_FILE = "Data_East_1988_Time_Machine_English_Manual_with_paginated_schematics_board_diagrams_are_in_color.pdf"
MANUAL_SHA256 = "93b6594b6d69972ba1a4d8812aab9f08f81c5b9bffc905de80f74f860be1a710"
MANIFEST_SHA256 = "96ae681549e9284ccec0eddb0181decb07b0388651fcf9bfb22bd299dfb5a8b6"
ROM_SCAN_SHA256 = "bf84414f93aa46f12c21a6bdae6c0746411943594f9100e190c49e736fa204a2"
CPU_RUNS_SHA256 = "7507ed107db3d36cd788378641116938d6b6cfb514075e7281c384f926b7fa52"
# (left, right), in the order of the driver's FLIP1516 = FLIP_SWNO(15,16).
FLIP_SWNO = (15, 16)
CPU_BOARD = "CPU board 520-5003-02"

SWITCH_DRIVES = ("GRN-BRN", "GRN-RED", "GRN-ORN", "GRN-YEL", "GRN-BLK", "GRN-BLU", "GRN-VIO", "GRN-GRY")
SWITCH_RETURNS = ("WHT-BRN", "WHT-RED", "WHT-ORN", "WHT-YEL", "WHT-GRN", "WHT-BLU", "WHT-VIO", "WHT-GRY")
LAMP_DRIVES = ("YEL-BRN", "YEL-RED", "YEL-ORN", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY")
LAMP_RETURNS = ("RED-BRN", "RED-BLK", "RED-ORN", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY")
LAMP_DRIVE_PINS = (1, 2, 3, 4, 6, 7, 8, 9)
LAMP_RETURN_PINS = (1, 2, 3, 5, 6, 7, 8, 9)

# The names of the manual's switch chart.
SWITCH_CHART = (
	"Plumb Tilt", "Not Used", "Credit Button", "Right Coin", "Center Coin", "Left Coin", "Slam Tilt", "Not Used",
	"Not Used", "Outhole", "Trough #1", "Trough #2", "Trough #3", "Shooter Lane", "Left EOS", "Right EOS",
	"Left Outlane", "Left Return", "Right Outlane", "Right Return", "Left Slingshot", "Right Slingshot", "Not Used", "Not Used",
	"1 Lane", "2 Lane", "3 Lane", "Left Ramp", "Center Ramp", "Right Ramp", "Left Rollover", "Right Rollover",
	"Left Bank1", "Left Bank2", "Left Bank3", "Wireform1", "Wireform2", "Wireform3", "Not Used", "Not Used",
	"Center Bank1", "Center Bank2", "Center Bank3", "Wireform4", "Super VUK", "Left Pop Bumper", "Center Pop Bumper", "Right Pop Bumper",
	"Right Bank1", "Right Bank2", "Right Bank3", *("Not Used",) * 13,
)
# The labels of the definition where they differ from the chart.
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 4: "Right Coin Switch", 5: "Center Coin Switch", 6: "Left Coin Switch", 15: "Left Flipper Button (FLIP1516 copy)", 16: "Right Flipper Button (FLIP1516 copy)", 18: "Left Return Lane", 20: "Right Return Lane",
	25: "Left Top Lane", 26: "Center Top Lane", 27: "Right Top Lane", 31: "Left Star Rollover", 32: "Right Star Rollover",
	33: "Left Bank Triangle Target", 34: "Left Bank Circle Target", 35: "Left Bank Square Target", 36: "Lock Ball #1", 37: "Lock Ball #2", 38: "Lock Ball #3",
	41: "Center Bank Triangle Target", 42: "Center Bank Circle Target", 43: "Center Bank Square Target", 44: "Wire Ramp Under the Playfield", 45: "Super Vertical Up Kicker",
	49: "Right Bank Triangle Target", 50: "Right Bank Circle Target", 51: "Right Bank Square Target",
}
UNUSED_SWITCHES = {2, 8, 9, 23, 24, 39, 40, *range(52, 65)}
CABINET_SWITCHES = range(1, 8)
COIN, LANE, TOP, RAMP, LOCK, POP, SLING = "180-5024-00", "180-5003-00", "500-5142-00", "180-5002-00", "180-5028-00", "180-5036-00", "180-5023-00 / 180-5035-00"
TRIANGLE, CIRCLE, SQUARE = "515-5161-02", "515-5124-06", "515-5162-05"
SWITCH_PARTS = {
	1: "500-5023-00", 3: "500-5097-00", 4: COIN, 5: COIN, 6: COIN, 7: "180-5022-00", 10: "180-5011-00", 11: "180-5009-00", 12: "180-5009-00", 13: "180-5010-00", 14: "500-5143-00", 15: "180-5026-00 / 180-5018-00", 16: "180-5026-00 / 180-5018-00",
	17: "500-5144-00", 18: LANE, 19: TOP, 20: LANE, 21: SLING, 22: SLING, 25: TOP, 26: TOP, 27: TOP, 28: RAMP, 29: RAMP, 30: RAMP, 31: LANE, 32: LANE, 33: TRIANGLE, 34: CIRCLE, 35: SQUARE, 36: LOCK, 37: LOCK, 38: LOCK,
	41: TRIANGLE, 42: CIRCLE, 43: SQUARE, 44: "180-5030-00", 45: "180-5041-00", 46: POP, 47: POP, 48: POP, 49: TRIANGLE, 50: CIRCLE, 51: SQUARE,
}
SWITCH_ROLES = {
	1: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 11: "trough.position-3", 12: "trough.position-2", 13: "trough.position-1",
	15: "flipper.lower.left.button", 16: "flipper.lower.right.button",
}
_BANK = "The list calls it the {} of the {} bank. Its face is a {}."
SWITCH_NOTES = {
	2: "The set-up text says that `this game is not equipped with a ball roll tilt`, and the cabinet wiring has no wire on this return. PinMAME's shared Data East ports have a Ball Tilt key here; it does nothing on this machine.",
	8: "The cabinet page has no wire on this return either.",
	14: "The part number is that of the assembly with its wire.", 17: "While lamp 37 is lit, the program answers this switch with output 16, the kickback.",
	28: "It stands above the board, where the ball leaves the left ramp.", 29: "It stands above the board, where the ball leaves the centre ramp.", 30: "It stands above the board, where the ball leaves the right ramp.",
	33: _BANK.format("bottom one", "left", "red triangle"), 34: _BANK.format("center one", "left", "yellow circle"), 35: _BANK.format("top one", "left", "blue square"),
	36: "The front position of the lock: the first ball comes to rest here.", 37: "The middle position of the lock.", 38: "The rear position of the lock.",
	41: _BANK.format("left one", "center", "red triangle"), 42: _BANK.format("middle one", "center", "yellow circle"), 43: _BANK.format("right one", "center", "blue square"),
	44: "The list calls it `Ramp Sw. Under Plyfld`. The ball crosses it on the wire ramp below the board, after the centre ramp and before switch 45.", 45: "The switch stands beside the cup of the kicker and closes while a ball lies in the cup.",
	49: _BANK.format("top one", "right", "red triangle"), 50: _BANK.format("center one", "right", "yellow circle"), 51: _BANK.format("bottom one", "right", "blue square"),
}

# The names of the manual's lamp list; the chart's are in the excerpt.
LAMP_LIST = (
	'"S"tarwarp', 's"T"arwarp', 'st"A"rwarp', 'sta"R"warp', 'star"W"arp', 'starw"A"rp', 'starwa"R"p', 'starwar"P"',
	"Center Square", "Center Circle", "Center Triangle", "Left Ramp 1970", "Left Ramp 1960", "Left Ramp 1950", "5X", "4X",
	"Special", "3 Ball Jackpot", "Left Ramp E=MC²", "Left Mini Jackpot", "Center Mini Jackpot", "Right Mini Jackpot", "3X", "2X",
	"2X All Scores Cntr Plyfld", "Extra Ball Back Panel", "Bonus Hold Back Panel", "100K Back Panel", "50K Back Panel", "25K Back Panel", "Targets Light Special", "2X All Scores",
	"Left Triangle", "Left Circle", "Left Square", "Left Extra Ball", "Laser Kick", "Left Return", "Extra Ball Center Playfield", "Bonus Hold Center Plyfld",
	"Right Square", "Right Circle", "Right Triangle", "Right Hotdog", "Right Return", "Right Extra Ball", "Left Hotdog", "Starwarp Center Playfield",
	"Lane1", "Lane2", "Lane3", "Left Pop Bumper", "Center Pop Bumper", "Right Pop Bumper", "1980", "1970",
	"Top Right Arrow", "Right Ramp E=MC²", "Right Ramp 1950", "Right Ramp 1960", "Right Ramp 1970", "Engine", "1960", "1950",
)
LAMP_LABELS = {**{n: f"Insert Board {LAMP_LIST[n - 1]}" for n in range(1, 9)}, 25: "All Scores Double Back Panel", 32: "2X All Scores Center Playfield", 37: "Laser Kick Lit", 40: "Bonus Hold Center Playfield", 49: "Left Top Lane", 50: "Center Top Lane", 51: "Right Top Lane", 62: "Insert Board Engine"}
INSERT_BOARD = {*range(1, 9), 62}
BACK_PANEL = range(25, 31)
_PANEL = "The program lights the lamps 25 to 30 in turn, and completing the top lanes gives the value that is lit"
LAMP_NOTES = {
	**{n: "A lamp of the back panel." for n in BACK_PANEL},
	25: f"A lamp of the back panel, behind the words ALL SCORES DOUBLE. The list prints `Cntr Plyfld` after this number, which is where the other lamp of the pair, 32, stands: the location drawing has 32 on the board and no callout for 25, and photographs show the legend. {_PANEL}; with 25 that is lamp 32.",
	26: f"A lamp of the back panel. {_PANEL}; with 26 that is lamp 39.", 27: f"A lamp of the back panel. {_PANEL}; with 27 that is lamp 40.",
	32: "The one on the board; 25 is its counterpart on the back panel.", 37: "While it is lit, the program answers switch 17 with the kickback.",
	48: "The large insert has two bulbs on this circuit and one flash lamp each of outputs 5 and 6.", 62: "The chart calls it `Insert`. It is behind the back glass.",
	**{lamp: f"A flash lamp of output {output} stands below the same insert." for output, lamps in spatial.PAIRS.items() for lamp in lamps},
	44: "It stands between the two flash lamps of output 9.", 47: "It stands between the two flash lamps of output 8.",
}

# address -> (printed side and circuit, name, wire to the device, transistor, pin of the CPU board, wire from the CPU board, device type, supply wire, volts)
DRIVES = {
	1: ("SIDE L 01", "KLACKER", "VIO-BRN", "Q46", "CN11-1", "GRY-BRN", "29-900", "BRN", 32), 2: ("SIDE L 02", "CHIME-1", "VIO-RED", "Q45", "CN11-3", "GRY-RED", "27-1400", "BRN", 32),
	3: ("SIDE L 03", "CHIME-2", "VIO-ORN", "Q44", "CN11-4", "GRY-ORN", "27-1400", "BRN", 32), 4: ("SIDE L 04", "CHIME 3", "VIO-YEL", "Q43", "CN11-5", "GRY-YEL", "27-1400", "BRN", 32),
	5: ("SIDE L 05", "FLASH NO.1", "VIO-GRN", "Q42", "CN11-6", "GRY-GRN", "NO.906 (4)", "BRN", 32), 6: ("SIDE L 06", "FLASH NO.2", "VIO-BLU", "Q41", "CN11-7", "GRY-BLU", "NO.906 (4)", "BRN", 32),
	7: ("SIDE L 07", "FLASH NO.3", "VIO-BLK", "Q40", "CN11-8", "GRY-VIO", "NO.906 (4)", "BRN", 32), 8: ("SIDE L 08", "FLASH NO.4", "VIO-GRY", "Q39", "CN11-9", "GRY-BLK", "NO.906 (2), NO.89 (2)", "BRN", 32),
	9: ("09", "FLASH NO.5", "BRN-BLK", "Q30", "CN12-1", "BRN-BLK", "NO.906 (2), NO.89 (2)", "RED", 32), 10: ("10", "LEFT/RIGHT COIL RELAY", "BLK-RED", "Q29", "CN12-2", "BLK-RED", "K1", "RED-WHT", 32),
	11: ("11", "GENERAL ILLUM. RELAY", "BRN-ORN", "Q28", "CN12-4", "BRN-ORN", "K1", "RED", 32), 12: ("12", "FLASH NO.6", "BRN-YEL", "Q27", "CN12-5", "BRN-YEL", "NO.906 (2), NO.89 (2)", "RED", 32),
	13: ("13", "FLASH NO.7", "BRN-GRN", "Q26", "CN12-6", "BRN-GRN", "NO.906 (2), NO.89 (2)", "RED", 32), 14: ("14", "FLASH NO.8", "BRN-BLU", "Q25", "CN12-7", "BRN-BLU", "NO.906 (2), NO.89 (2)", "RED", 32),
	15: ("15", "FLASH NO.9", "BRN-VIO", "Q24", "CN12-8", "BRN-VIO", "NO.906 (2), NO.89 (2)", "RED", 32), 16: ("16", "LASER KICK", "BRN-GRY", "Q23", "CN12-9", "WHT-GRY", "23-800", "VIO-YEL", 50),
	25: ("SIDE R 01", "OUTHOLE", "BLK-BRN", "Q46", "CN11-1", "GRY-BRN", "23-840", "ORN", 32), 26: ("SIDE R 02", "TROUGH", "BLK-RED", "Q45", "CN11-3", "GRY-RED", "23-840", "ORN", 32),
	27: ("SIDE R 03", "SUPER VERTICAL UP KICKER", "BLK-ORN", "Q44", "CN11-4", "GRY-ORN", "23-800", "YEL-VIO", 50), 28: ("SIDE R 04", "BALL LOCK", "BLK-YEL", "Q43", "CN11-5", "GRY-YEL", "24-900", "ORN", 32),
}
# The right bank of circuits 5 to 8: address -> (transistor, pin of the CPU board, wire from the CPU board, pin of J2 on the power board)
EMPTY_BRANCHES = {29: ("Q42", "CN11-6", "GRY-GRN", 5), 30: ("Q41", "CN11-7", "GRY-BLU", 4), 31: ("Q40", "CN11-8", "GRY-VIO", 2), 32: ("Q39", "CN11-9", "GRY-BLK", 1)}
# public address -> (label, transistor, coil wire, output pin, trigger wire, trigger pin, printed number, switch)
SPECIAL = {
	17: ("Left Pop Bumper", "Q11", "BLU-BRN", "CN19-7", "ORN-BRN", "CN18-5", "SP4", 46), 18: ("Center Pop Bumper", "Q9", "BLU-RED", "CN19-4", "ORN-RED", "CN18-3", "SP2", 47),
	19: ("Right Pop Bumper", "Q8", "BLU-ORN", "CN19-3", "ORN-BLK", "CN18-2", "SP1", 48), 20: ("Left Slingshot", "Q10", "BLU-YEL", "CN19-6", "ORN-YEL", "CN18-4", "SP3", 21),
	21: ("Right Slingshot", "Q12", "BLU-GRN", "CN19-8", "ORN-GRN", "CN18-8", "SP5", 22), 22: ("Unfitted Switched-Coil Driver", "Q13", None, "CN19-9", None, "CN18-9", "SP6", None),
}
# public address -> the PIA line that PinMAME publishes there (s11.c, ssSolNo for Data East) and its control register
SPECIAL_LINES = {17: ("PIA 4 CA2", "$3001"), 18: ("PIA 3 CB2", "$2C03"), 19: ("PIA 4 CB2", "$3003"), 20: ("PIA 1 CA2", "$2401"), 21: ("PIA 1 CB2", "$2403"), 22: ("PIA 3 CA2", "$2C01")}
SOLENOID_LABELS = {
	1: "Klacker", 2: "Chime 1", 3: "Chime 2", 4: "Chime 3", 5: "Flash 1 (Center Ramp and Starwarp Insert)", 6: "Flash 2 (Center Ramp and Starwarp Insert)", 7: "Flash 3 (Center Ramp)", 8: "Flash 4 (Left Hot Dog and Red and Green Domes)", 9: "Flash 5 (Right Hot Dog and Yellow and Blue Domes)",
	10: "Left/Right Coil Relay", 11: "General Illumination Relay", 12: "Flash 6", 13: "Flash 7", 14: "Flash 8", 15: "Flash 9", 16: "Laser Kick", **{n: row[0] for n, row in SPECIAL.items()}, 24: "Unused Solenoid 24",
	25: "Outhole Kicker", 26: "Trough Eject", 27: "Super Vertical Up Kicker", 28: "Ball Lock Release", 29: "Unconnected Branch 5R", 30: "Unconnected Branch 6R", 31: "Unconnected Branch 7R", 32: "Unconnected Branch 8R",
	**{n: f"Inert Solenoid Address {n}" for n in range(33, 45)}, 45: "Synthetic Right Flipper Power", 46: "Synthetic Right Flipper Hold", 47: "Synthetic Left Flipper Power", 48: "Synthetic Left Flipper Hold", 49: "Simulation Ball Shooter", 50: "Reserved Solenoid 50",
}
FLASHES = {*range(5, 10), *range(12, 16)}
_RAMP_LAMPS = "Its lamps are in the row of ten below the floor of the centre ramp, on which 7, 6 and 5 alternate from the rear."
_INSERT_LAMPS = "Two lamps are on the playfield, one below each of the inserts {} and {}; the other two are on the insert board behind the back glass, and the two placements are those on the playfield."
SOLENOID_NOTES = {
	1: "A solenoid that knocks against the wall of the cabinet, mounted on the chimes' bracket. With adjustment 59 it also sounds at power-up when a switch or a coil is suspect. The table of its assembly (515-5164-00) prints a coil 24-9000.",
	2: "It strikes the first of the three chime bars of the assembly 500-5123-00 in the bottom of the cabinet, whose table prints a solenoid 29-2000. With adjustment 47 OFF the speakers play the chimes instead.", 3: "It strikes the second chime bar.", 4: "It strikes the third chime bar.",
	5: f"{_RAMP_LAMPS} Three are there and one is below the large STARWARP insert.", 6: f"{_RAMP_LAMPS} Three are there and one is below the large STARWARP insert.", 7: f"{_RAMP_LAMPS} All four are there.",
	8: "Two lamps are below the left hot dog insert, one is below the red dome in the rear left corner and one below the green dome at the left edge.", 9: "Two lamps are below the right hot dog insert, one is below the yellow dome in the rear right corner and one below the blue dome at the right edge.",
	10: "It switches the +32 V of the shared drives between the left and the right circuits, and its second pole puts +50 V on the Super VUK. sxx.muxSol is 10, so PinMAME publishes the drives at 25 to 32 while this output is on and at 1 to 8 while it is off.",
	11: "The relay is RY1 on the power supply board. Its contacts are closed at rest: while this output is on, all general illumination is dark. The 31 placements are the sockets on the playfield; the same relay also switches the back box, the speaker panel and the coin door.",
	**{output: _INSERT_LAMPS.format(*(LAMP_LIST[lamp - 1] for lamp in lamps)) for output, lamps in spatial.PAIRS.items()},
	16: "The drive reaches the coil through transistor Q4 of the power board (J8-3 to J8-4). The program decides when to fire: it does so when switch 17 closes while lamp 37 is lit.",
	25: "It kicks the ball on switch 10 into the trough.", 26: "It throws the ball on switch 13 into the shooter lane.",
	27: "The drive reaches the coil through transistor Q5 of the power board (J8-1 to J8-2). The program fires it while a ball lies on switch 45, and also when it looks for a ball.", 28: "One coil and one cam hold the row of balls on 36, 37 and 38 and let them go.",
}


def provenance(*refs: str) -> dict[str, object]:
	return {"status": "validated", "source_refs": list(refs)}


def not_applicable(reason: str, *refs: str) -> dict[str, object]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(name: str, locator: str) -> dict[str, object]:
	path = EXCERPT_DIR / f"{name}.md"
	return {"id": f"excerpt.time-machine.{name}", "path": path.as_posix(), "sha256": sha256_file(ROOT / path), "method": "manual", "reviewed": True, "locator": locator, "transcribed_by": "curator 2027-01-01"}


def program_name(test: str, number: int) -> str:
	return json.loads((ROOT / READINGS_PATH).read_bytes())["english"][test][str(number)]


def switch_input(number: int) -> dict[str, object]:
	column, row = divmod(number - 1, 8)
	unused, flipper = number in UNUSED_SWITCHES, number in FLIP_SWNO
	notes = f"Chart column {column + 1}, row {row + 1}, `{SWITCH_CHART[number - 1]}`."
	if flipper:
		side, button, lines = ("left", 84, "942 and 952") if number == 15 else ("right", 82, "963 and 973")
		notes += (
			f" PinMAME publishes the {side} cabinet button here: FLIP1516 makes core_updateSw copy public {button} into this address on every update. A consumer drives {button}, not this address; the writes of the retained script (lines {lines}) are overwritten. "
			f"On the machine the list puts two contacts on it, the {side} flipper's `Instant Info.` switch and its end-of-stroke switch, and the program prints {side.upper()} EOS while the {side} flipper key is held. PinMAME does not model the second one."
		)
	elif name := program_name("switch_test", number):
		notes += f" The Switch Test prints `{name}`."
	else:
		notes += " The Switch Test shows the number without a name."
	if number in SWITCH_NOTES:
		notes += " " + SWITCH_NOTES[number]
	if number in (11, 12, 13):
		notes += " From the outhole to the shooter lane the switches stand in the order 11, 12, 13."
	if number in (21, 22):
		notes += f" Two leaf switches behind the rubber. Trigger contacts of their own fire the coil at {next(public for public, entry in SPECIAL.items() if entry[7] == number)}."
	if number in (46, 47, 48):
		notes += f" A contact of its own fires the coil at {next(public for public, entry in SPECIAL.items() if entry[7] == number)}."
	if not unused:
		notes += " The contact is open at rest."
	physical: dict[str, object] = {"notes": notes}
	if number in SWITCH_PARTS:
		physical["part_number"] = SWITCH_PARTS[number]
	if not unused:
		physical["quantity"] = 2 if number in (21, 22) else 1
		physical["location"] = "cabinet" if number in CABINET_SWITCHES else "flipper assembly; PinMAME delivers the cabinet button" if flipper else "below the playfield" if number in (44, 45) else "playfield"
	result: dict[str, object] = {
		"id": f"switch.matrix-{number}", "label": f"Unused Switch {number}" if unused else SWITCH_LABELS.get(number, SWITCH_CHART[number - 1]), "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": [{"namespace": "pinmame.switch", "value": str(number)}, {"namespace": "manual.address", "value": str(number)}], "availability": "unused" if unused else "used", "normally_closed": False,
		"physical": physical, "wiring": {"board": CPU_BOARD, "drive_wire": SWITCH_DRIVES[column], "return_wire": SWITCH_RETURNS[row]}, "provenance": provenance(MANUAL, RUNTIME, CORE, *(() if unused else (SCRIPT,))),
	}
	if number in (11, 12, 13):
		result["initial_active"] = True
	if number in SWITCH_ROLES:
		result["roles"] = [SWITCH_ROLES[number]]
	if unused:
		result["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
	elif number in CABINET_SWITCHES or flipper:
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, CORE)
	return result


def service_inputs() -> list[dict[str, object]]:
	rows = (
		(-7, "Black Button / Step", "service.advance", False, "A push-button, open at rest. Public 1 is the pressed button. It steps through the audits, the adjustments and the tests."),
		(-6, "Green Button / Forward-Reverse", "service.updown", True,
			"A push-button that stays up or down: up is Forward, down is Reverse. The cabinet page prints (CLOSED) below FOR and (OPENED) below REV. PinMAME publishes the closed contact, Forward, as 0 and the open one, Reverse, as 1. "
			"The interrupt routine reads the flag of the PIA line that the closed contact sets, and in the retained runs STEP enters the diagnostics only after one press has set the input to 1, which the manual gives for Reverse. DE_COMPORTS declares a toggle: each press of its key changes the level."),
	)
	result: list[dict[str, object]] = [{
		"id": f"switch.diagnostic{device}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": device}, "aliases": [{"namespace": "pinmame.switch", "value": str(device)}],
		"availability": "used", "roles": [role], "normally_closed": closed, "physical": {"quantity": 1, "location": "coin door", "notes": note},
		"spatial": not_applicable("cabinet_or_service", MANUAL, CORE), "provenance": provenance(CORE, MANUAL, ROM, RUNTIME),
	} for device, label, role, closed, note in rows]
	result.append({
		"id": "dip.jumper-w7", "label": "CPU Jumper J8 (PinMAME: Jumper W7)", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": [{"namespace": "pinmame.dip", "value": "0"}], "availability": "used",
		"physical": {"quantity": 1, "location": "CPU board in the back box", "notes": "One jumper. PinMAME publishes it under the Williams name W7, as bit 7 of port A of the PIA at $2800; on the Data East board that line's jumper is J8. The manual's jumper table (PDF page 3) lists J8 as installed for this game. A fitted J8 reads 0, which is PinMAME's default: leave it at 0."},
		"spatial": not_applicable("dip_switch", CORE, MANUAL), "provenance": provenance(CORE, MANUAL),
	})
	return result


def lamp_output(number: int) -> dict[str, object]:
	column, row = divmod(number - 1, 8)
	notes = f"List `{LAMP_LIST[number - 1]}`. The Lamp Test prints `{program_name('lamp_test', number)}`."
	backbox = number in INSERT_BOARD
	if backbox:
		notes += " The list marks it as a lamp of the insert board."
	if number in LAMP_NOTES:
		notes += " " + LAMP_NOTES[number]
	result: dict[str, object] = {
		"id": f"lamp.matrix-{number}", "label": LAMP_LABELS.get(number, LAMP_LIST[number - 1]), "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number},
		"aliases": [{"namespace": "pinmame.lamp", "value": str(number)}, {"namespace": "manual.address", "value": str(number)}], "availability": "used",
		"physical": {"quantity": 2 if number == 48 else 1, "location": "insert board in the back box" if backbox else "back panel of the playfield" if number in BACK_PANEL else "playfield", "notes": notes},
		"wiring": {"board": CPU_BOARD, "drive_wire": LAMP_DRIVES[column], "drive_connection": f"CN7-{LAMP_DRIVE_PINS[column]}", "return_wire": LAMP_RETURNS[row], "return_connection": f"CN6-{LAMP_RETURN_PINS[row]}"},
		"provenance": provenance(MANUAL, RUNTIME, *((PHOTOS,) if number in BACK_PANEL or number == 48 else ()), SCRIPT),
	}
	if backbox:
		result["roles"] = ["cabinet.backbox-lamp"]
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, RUNTIME)
	return result


def driven_output(number: int) -> dict[str, object]:
	"""An output with a device on a drive of the CPU board: 1 to 16 and 25 to 28."""
	_, name, wire, transistor, pin, board_wire, device, power, volts = DRIVES[number]
	flash = number in FLASHES
	notes = f"Coil wiring `{name}`, `{device}`. The Coil Test prints `{program_name('coil_test', number)}`. From the CPU board the drive leaves on {board_wire}. {SOLENOID_NOTES[number]}"
	in_cabinet = number <= 4
	physical: dict[str, object] = {"notes": notes, "quantity": 4 if flash else 31 if number == 11 else 1}
	physical["location"] = ("cabinet" if in_cabinet else "back box" if number == 10 else "playfield, back box and coin door" if number == 11 else "playfield and insert board" if number in spatial.PAIRS else "below the playfield" if number == 27 else "playfield")
	if not flash and number not in (10, 11):
		physical["part_number"] = device
	wiring = {"board": CPU_BOARD, "driver_transistor": transistor, "drive_wire": wire, "drive_connection": pin, "power_wire": power, "nominal_voltage_v": volts, "voltage_type": "dc"}
	result: dict[str, object] = {"kind": "flasher" if flash else "gi" if number == 11 else "relay" if number == 10 else "coil", "availability": "used", "physical": physical, "wiring": wiring,
		"provenance": provenance(MANUAL, CORE, RUNTIME, *((PHOTOS,) if in_cabinet else ()), *(() if number == 10 else (SCRIPT,)))}
	if in_cabinet:
		result["roles"] = ["cabinet.knocker" if number == 1 else "cabinet.chime"]
		result["spatial"] = not_applicable("cabinet_or_service", MANUAL, PHOTOS)
	elif number == 10:
		result["spatial"] = not_applicable("internal_nonvisual", MANUAL, CORE)
	return result


def empty_branch(number: int) -> dict[str, object]:
	transistor, pin, board_wire, output = EMPTY_BRANCHES[number]
	notes = (
		f"The right bank of circuit {number - 24}. The power board has its diode, but nothing is connected: the schematic (PDF page 38) and the back box wiring (37) mark J2-{output} `N.C.`, the coil wiring (33) draws no such branch, and the Coil Test has no name for it. "
		f"PinMAME still publishes the bit of {transistor} here while output 10 is on, so this address can come on when output {number - 24} overlaps the relay. It never did in the retained runs. Ignore it."
	)
	return {"kind": "virtual", "availability": "unused", "physical": {"notes": notes}, "wiring": {"board": CPU_BOARD, "driver_transistor": transistor, "drive_wire": board_wire, "drive_connection": pin},
		"spatial": not_applicable("virtual", MANUAL, CORE), "provenance": provenance(MANUAL, CORE, RUNTIME)}


def switched_output(number: int) -> dict[str, object]:
	"""The six coils that a contact of their own fires: 17 to 22."""
	_, transistor, wire, output, trigger_wire, trigger, printed, switch = SPECIAL[number]
	notes = (
		f"Printed `{printed}`. {transistor}, output {output}, trigger {trigger}. "
		f"The pairing of {transistor} with public {number} is a convention of this project, taken from Data East's later REV.B CPU board. On this game's CPU board only the trigger and the enable line reach a gate, no PIA line does, so its wiring gives the coil no public address. "
		f"**This address always reads 0.** PinMAME publishes {SPECIAL_LINES[number][0]} here (excerpt rom-cpu-runs); the program sets that line high at start-up through {SPECIAL_LINES[number][1]} and never lets it fall, and INITGAMES11 names no switch for it. "
	)
	result: dict[str, object] = {"provenance": provenance(CORE, MANUAL, ROM, CPU_RUNS, RUNTIME)}
	if switch:
		if number in (18, 19):
			notes += "The table on PDF page 32 and the wiring on page 39 agree on this bumper; only the location drawing on page 32 has SP1 and SP2 the other way round. "
		notes += f"On the machine a contact beside switch {switch} ({trigger_wire}) fires the coil while Game On enables the circuit, so a recreation fires it from switch {switch}. The retained script does so too and binds no callback here."
		result.update(kind="coil", availability="used", physical={"part_number": "23-800", "quantity": 1, "location": "playfield", "notes": notes},
			wiring={"board": CPU_BOARD, "driver_transistor": transistor, "drive_wire": wire, "drive_connection": output, "control_wire": trigger_wire, "control_connection": trigger, "power_wire": "RED", "nominal_voltage_v": 32, "voltage_type": "dc"})
	else:
		result.update(kind="virtual", availability="unused", physical={"notes": notes + "No load is fitted: the coil table prints NOT USED."},
			wiring={"board": CPU_BOARD, "driver_transistor": transistor, "drive_connection": output}, spatial=not_applicable("virtual", MANUAL, CORE))
	return result


def internal_output(number: int) -> dict[str, object]:
	"""The addresses without a drive: 23, 24 and 33 to 50."""
	if number == 23:
		return {"kind": "control_signal", "availability": "used", "physical": {"notes": "It enables the flippers and the six switched coils. The program sets it through CB2 of the PIA at $2100 (excerpt rom-pia-control-registers). It is on while a game runs."},
			"spatial": not_applicable("internal_nonvisual", CORE), "provenance": provenance(CORE, ROM, RUNTIME)}
	if 45 <= number <= 48:
		side, button = ("right", 82) if number < 47 else ("left", 84)
		note = (f"PinMAME makes this state itself: core_updateSw sets it while public {button}, the {side} cabinet button, is closed and output 23 is on. No drive of the CPU board belongs to it. "
			f"The {side} flipper is one coil with two windings, 22-750/30-2600, that the cabinet button grounds. 45 and 47 stand for the lifting winding, 46 and 48 for the holding one. The retained script moves the flipper from it.")
		return {"kind": "virtual", "availability": "used", "physical": {"notes": note}, "spatial": not_applicable("virtual", CORE), "provenance": provenance(CORE, MANUAL, SCRIPT)}
	note = {24: "Nothing drives this address.", 49: "PinMAME's simulator uses it for a ball shooter. The machine has a plunger.", 50: "Reserved."}.get(number, "The platform has this address, but this driver does not fill it.")
	return {"kind": "virtual", "availability": "unused", "physical": {"notes": note}, "spatial": not_applicable("virtual", CORE), "provenance": provenance(CORE)}


def solenoid_output(number: int) -> dict[str, object]:
	build = driven_output if number in DRIVES else empty_branch if number in EMPTY_BRANCHES else switched_output if number in SPECIAL else internal_output
	printed = DRIVES[number][0] if number in DRIVES else SPECIAL[number][6] if number in SPECIAL else None
	return {
		"id": "coil.game-on" if number == 23 else f"coil.driver-{number}", "label": "Game On (Flipper and Switched-Coil Enable)" if number == 23 else SOLENOID_LABELS[number], "binding": {"group": "pinmame.output.solenoid", "device": number},
		"aliases": [{"namespace": "pinmame.solenoid", "value": str(number)}, *([{"namespace": "manual.address", "value": printed}] if printed else [])], **build(number),
	}


def displays() -> list[dict[str, object]]:
	rows = (("Player 1 alphanumeric display", 1), ("Player 2 alphanumeric display", 9), ("Player 3 numeric display", 21), ("Player 4 numeric display", 29))
	return [{"id": f"display.segment-{index}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": 7,
		"spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "provenance": provenance(CORE, MANUAL)} for index, (label, start) in enumerate(rows)]


def mechanism(name: str, label: str, kind: str, part: str | None, actuators: tuple[int, ...], sensors: tuple[int, ...], behavior: str, *refs: str, positions: tuple[tuple[str, str, int], ...] = ()) -> dict[str, object]:
	result = {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": [f"coil.driver-{n}" for n in actuators], "sensors": [f"switch.matrix-{n}" for n in sensors], "behavior": behavior, "provenance": provenance(*(refs or (MANUAL, SCRIPT, RUNTIME)))}
	if part:
		result["assembly_part_number"] = part
	if positions:
		result["positions"] = [{"id": key, "label": text, "sensors": [f"switch.matrix-{number}"]} for key, text, number in positions]
	return result


def mechanisms() -> list[dict[str, object]]:
	result = [
		mechanism("outhole", "Outhole feeder", "kicker", "500-5082-00", (25,), (10,), "A drained ball rests on switch 10. Output 25 kicks it into the trough; in the retained game the program fires it as soon as 10 closes."),
		mechanism("ball-trough", "Three-ball trough and eject", "other", "500-5012-00", (26,), (11, 12, 13), "Three balls rest on switches 11, 12 and 13, in this order from the outhole to the shooter lane. Output 26 throws the ball on 13 into the shooter lane, and the others roll on.", MANUAL, SCRIPT, RUNTIME, PHOTOS,
			positions=(("trough.position-1", "Front eject position", 13), ("trough.position-2", "Middle position", 12), ("trough.position-3", "Rear position", 11))),
		mechanism("super-vuk", "Super Vertical Up Kicker", "kicker", "500-5116-00", (27,), (44, 45), "A ball from the centre ramp (29) drops onto a wire ramp below the board, crosses switch 44 and comes to rest in the cup on switch 45. Output 27 throws the cup up, and the ball comes out through the board onto the ball run at the right edge.", MANUAL, SCRIPT, RUNTIME, PHOTOS,
			positions=(("super-vuk.entry", "Wire ramp below the playfield", 44), ("super-vuk.cup", "Cup of the kicker", 45))),
		mechanism("visible-lock", "Three-ball lock", "other", "500-5104-00", (28,), (36, 37, 38), "The left and the right ramp both lead to the wire ramp along the left edge. Balls come to rest there one behind the other: the first on 36, the next on 37, the third on 38. One cam holds the row. While the lock is open to the player, the program keeps the ball and serves the next one; otherwise, and when the third ball is in, output 28 pulls the cam and the balls roll down the wire ramp.", MANUAL, SCRIPT, RUNTIME, PHOTOS,
			positions=(("lock.position-1", "Lock Ball #1, the front one", 36), ("lock.position-2", "Lock Ball #2, the middle one", 37), ("lock.position-3", "Lock Ball #3, the rear one", 38))),
		mechanism("laser-kick", "Laser Kick, the kickback of the left outlane", "kicker", "500-5080-00", (16,), (17,), "While lamp 37 is lit, the program answers switch 17 with output 16 at once, and the coil at the foot of the lane throws the ball back up. While 37 is dark, the ball drains. Completing a flashing left or right ramp lights it again."),
	]
	for side, part, outputs, switch, button in (("left", "500-5031-12", (47, 48), 15, 84), ("right", "500-5031-11", (45, 46), 16, 82)):
		result.append(mechanism(f"{side}-flipper", f"Lower-{side} flipper", "other", part, outputs, (switch,), f"One coil with two windings, 22-750/30-2600, on +50 V. The {side} cabinet button grounds it while the program enables the flippers. A contact at the flipper bridges the holding winding until the flipper is up. PinMAME makes {outputs[0]} and {outputs[1]} and switch {switch} from the button, public {button}.", CORE, MANUAL, SCRIPT))
	for name, label, part, coil in (("left-slingshot", "Left slingshot", "500-5029-01", 20), ("right-slingshot", "Right slingshot", "500-5029-01", 21), ("left-pop", "Left pop bumper", "500-5034-07", 17), ("center-pop", "Center pop bumper", "500-5034-07", 18), ("right-pop", "Right pop bumper", "500-5034-07", 19)):
		switch = SPECIAL[coil][7]
		result.append(mechanism(name, label, "other", part, (coil,), (switch,), f"A contact beside switch {switch} fires the coil without the program while Game On (23) is on. Public {coil} never shows it, so a recreation fires it from switch {switch}.", MANUAL, CORE, ROM, SCRIPT))
	for name, switches, order in (("left", (33, 34, 35), "from front to rear"), ("center", (41, 42, 43), "from left to right"), ("right", (49, 50, 51), "from rear to front")):
		result.append(mechanism(f"{name}-standups", f"{name.capitalize()} three-bank fixed standups", "other", "515-5144-00", (), switches, f"Three fixed targets, {order}: a red triangle ({switches[0]}), a yellow circle ({switches[1]}) and a blue square ({switches[2]}). They do not drop and have no reset coil.", MANUAL, SCRIPT, PHOTOS))
	result += [
		mechanism("manual-shooter", "Plunger and shooter lane", "other", None, (), (14,), "A ball in the shooter lane rests on switch 14. The player's plunger sends it up the lane. There is no shooter coil.", MANUAL, SCRIPT, RUNTIME),
		mechanism("fixed-ramps", "Fixed ramps and wire ramps", "other", None, (), (28, 29, 30, 31, 32, 44), "Three ramps: the left (28) and the right one (30) lead to the wire ramp with the lock at the left edge, the centre one (29) leads below the board to switch 44 and the Super VUK. The star rollovers 31 and 32 are on the board. Nothing on the ramps moves: there is no diverter, motor or magnet.", MANUAL, SCRIPT, PHOTOS),
	]
	return result


def sources() -> list[dict[str, object]]:
	generated = {"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external."}
	retained = f"external:pinmame-review-artifacts/{MACHINE_ID}"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "license": "BSD-3-Clause", "locator": "src/wpc/driver.c lines 475-477; src/wpc/degames.c lines 216, 224 and 232: tmac_a24 is the root, tmac_a18 and tmac_g18 are clones"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "license": "BSD-3-Clause",
			"locator": "src/wpc/degames.c lines 77-80, 88, 97-100 and 208: INITGAMES11(tmac, GEN_DE, de_dispAlpha2, FLIP1516, SNDBRD_DE1S, 0, 0), the display layout and muxSol 10; src/wpc/s11.c lines 537-556 setSSSol with the Data East order, line 372 the jumper, lines 618-623 and 714-749 the PIA lines; src/wpc/s11.h lines 30-42 DE_COMPORTS; src/wpc/core.c core_updateSw from line 1793"},
		{"id": MANUAL, "kind": "manual", "license": "NOASSERTION", "attribution": "Data East Pinball; scan hosted by the Internet Pinball Database", "rights": "NOASSERTION", "acquired_at": "2027-01-01T12:20:32Z", "uri": f"https://www.ipdb.org/files/2565/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE,
			"locator": f"IPDB machine 2565; retained at external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb. 64 pages, 10,090,571 bytes; a PDF page is the printed page plus 6. Rules on PDF pages 9-10, adjustments 15-22, charts 28-32, wiring 33-41, boards 42-52, parts 53-64.",
			"excerpts": [excerpt("switch-matrix", "PDF pages 28, 29 and 40"), excerpt("lamp-matrix", "PDF pages 30, 31 and 41"), excerpt("coil-and-flipper", "PDF pages 32, 33, 37-39, 45, 59 and 62"), excerpt("cabinet-and-power", "PDF pages 3, 8, 11, 25, 35, 37 and 47"), excerpt("playfield-parts", "PDF pages 53, 60-64"), excerpt("rules-and-adjustments", "PDF pages 9, 10, 16, 21 and 22")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/data-east/time-machine-1988/{spatial.GAME.table.filename}", "sha256": spatial.GAME.table.sha256, "revision": "2.4.1", "known_working": True, "source_id": "retained-time-machine-2.4.1",
			"original_filename": spatial.GAME.table.filename, "license": "Community table; redistribution terms not supplied", "attribution": "JPSalas, JPJ, Chucky, Arngrim, Team PP, Sixtoe, RobbyKingPin and credited contributors", "locator": "vpxtool git:0561bb4; playfield bounds (0,0)-(1000,1910)"},
		{"id": SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/data-east/time-machine-1988/vpxtool-extract/script.vbs", "sha256": spatial.GAME.table.script_sha256, "revision": "table version 2.4.1", "license": "Community script; redistribution terms not supplied", "attribution": "JPSalas, JPJ, Chucky, Arngrim, Team PP, Sixtoe, RobbyKingPin and credited contributors",
			"locator": "SolCallback 1-9, 11-16 and 25-28 (lines 798-822), trough and outhole (830-874), wire ramp and VUK (887-896), lock (469-472 and 1019-1029), flippers (942-973), general illumination (1047), slingshots and bumpers (1127-1163), other switches (1168-1202); vpmMapLights for the lamps"},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "original_filename": "de.vbs", "sha256": VPM_DE_SHA256, "acquired_at": "2026-09-25T23:32:01Z", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers",
			"locator": f"The library that the retained table loads (script.vbs line 302), retained with core.vbs (SHA-256 {VPM_CORE_SHA256}). It defines swLRFlip = 82 and swLLFlip = 84 and sets them from the flipper keys.", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs, core.vbs and the flipper subs of script.vbs")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": MANIFEST_PATH.as_posix(), "sha256": MANIFEST_SHA256, "revision": "vpxtool git:0561bb4", "locator": "3049 files; canonical manifest SHA-256 91bb4c4b3be5b24ea9b77493e46d83810dd549ca10186ae47da4a1f8f9eaa185, the SHA-256 of the UTF-8 JSON object without manifest_sha256, with sorted keys, compact separators and ensure_ascii=False"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": RUNTIME_PATH.as_posix(), "sha256": sha256_file(ROOT / RUNTIME_PATH), "revision": PINMAME_REVISION, **generated, "locator": "Five runs, each from a new state directory: the Switch, Lamp and Coil Tests of tmac_a24, tmac_a18 and tmac_g18 (tools/harness-scenarios/data-east/tmac-service-walk.json), a game on tmac_a24 with the lock, multiball, the kickback and the Super VUK (tmac-gameplay.json), and the top lanes against the lamps of the back panel (tmac-top-lanes.json). Built by tools/build_time_machine_runtime_evidence.py."},
		{"id": ROM, "kind": "rom_static_analysis", "uri": f"local:review-artifacts/{MACHINE_ID}/rom-scan-20270101/pia-control-registers.txt", "sha256": ROM_SCAN_SHA256, "license": "NOASSERTION", "attribution": "Data East game code; ROM bytes remain external", "locator": "Every instruction of the three CPU programs that names a PIA control register or its copy in RAM", "excerpts": [excerpt("rom-pia-control-registers", "Who writes the PIA control registers, and how the service buttons are read")]},
		{"id": CPU_RUNS, "kind": "rom_static_analysis", "uri": f"local:review-artifacts/{MACHINE_ID}/cpu-runs-20270101/special-lines.txt", "sha256": CPU_RUNS_SHA256, "license": "NOASSERTION", "attribution": "Data East game code; ROM bytes remain external", "locator": "Every store of the three CPU programs to the control registers behind public 17 to 22, in a run of 373 emulated seconds each", "excerpts": [excerpt("rom-cpu-runs", "Which PIA line belongs to which public address, and what the programs write to it")]},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/back-in-time-time-machine-club", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T15:01:08Z", "license": "NOASSERTION", "rights": "NOASSERTION; retained for local research, not redistributed", "attribution": "Owners and sellers on Pinside, and IPDB",
			"locator": f"91 photographs, retained at {retained}/photos-20270101; sources.json gives the page, the address and the digest of each, and this record's digest is the folder's manifest", "excerpts": [excerpt("owner-photographs", "What the photographs show")]},
	]


def build_machine() -> dict[str, object]:
	button_notes = {side: (
		f"The retained script's {side} flipper key reaches it through DE.VBS (excerpt vpm-script-library-flippers), and while it is held the Switch Test prints {side.upper()} EOS at {number}. "
		f"On the machine the {side} cabinet button, drawn open on the cabinet page, grounds the flipper coil.") for side, number in (("left", 15), ("right", 16))}
	inputs = [*service_inputs(), *(switch_input(number) for number in range(1, 65)), *flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)", core_refs=(CORE,), button_refs=(SCRIPT, VPM_DE_LIBRARY_SOURCE, MANUAL, RUNTIME), button_notes=button_notes, button_normally_closed=False,
		unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,))]
	driver = {"year": "1988", "manufacturer": "Data East", "flags": 0}
	same = "It has the same hardware block, display layout and sound ROMs as tmac_a24, and its service tests name the same device at every address."
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement")
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Time Machine", "manufacturer": "Data East", "year": 1988, "kind": "physical_pinball", "ipdb_id": 2565, "opdb_id": "GR99Y-MJ9Zy", "playfield": {"width": 1000.0, "height": 1910.0, "units": "vpx", "provenance": provenance(TABLE)}},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in dimensions}},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True},
		"drivers": [
			{"id": "tmac_a24", "description": "Time Machine (2.4)", **driver, "physical_compatibility": "identical", "variant_notes": "The root and the latest program. ROMs tmach2-4.b5, SHA1 3fabfbb2166273bf5bfab06d92fff094d3331d1a, and tmach2-4.c5, SHA1 08436b68f37323f50c1fec86aba303a1690af653. The retained table runs it."},
			{"id": "tmac_a18", "clone_of": "tmac_a24", "description": "Time Machine (1.8)", **driver, "physical_compatibility": "compatible", "variant_notes": f"An earlier program, ROMs tmach1-8.b5, SHA1 67fe261888ddaa088abe2f8a331eaa5ac34be92e, and tmach1-8.c5, SHA1 bf2b9a69d516d38e6f87c5886e0ba768c2dc28ab. {same}"},
			{"id": "tmac_g18", "clone_of": "tmac_a24", "description": "Time Machine (1.8 German)", **driver, "physical_compatibility": "compatible", "variant_notes": f"The German program, ROM tmachg18.b5, SHA1 dacdfc77956b1b5fb9bebca59fdb705aefa1b5b2, with the c5 ROM of tmac_a18. Its service tests print German. {same}"},
		],
		"inputs": inputs, "outputs": [*(solenoid_output(number) for number in range(1, 51)), *(lamp_output(number) for number in range(1, 65))], "displays": displays(), "mechanisms": mechanisms(),
		"relationships": [
			*({"id": f"relationship.lr-relay-{number}", "kind": "relay_gated", "source": "coil.driver-10", "destination": f"coil.driver-{number}", "provenance": provenance(CORE, MANUAL, RUNTIME)} for number in range(25, 29)),
			*flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={number: f"switch.matrix-{number}" for number in FLIP_SWNO}, refs=(CORE,)),
		],
		"sources": sources(), "knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


KNOWLEDGE = """# Data East Time Machine (1988)

Machine definition: `{definition}`

## Identity

Time Machine is a Data East game of December 1988, 2,896 units, model 500-5504-01 (IPDB 2565). PinMAME has three programs for it: `tmac_a24` (the root, version 2.4), `tmac_a18` and the German `tmac_g18`. They share the hardware block, the display layout and the sound ROMs, and their service tests name the same device at every address.

`INITGAMES11(tmac, GEN_DE, de_dispAlpha2, FLIP1516, SNDBRD_DE1S, 0, 0)` sets generation `0x1000` and relay output 10. The display board has two rows of seven letters and two rows of seven digits.

## What a recreation drives and reads

- **Flippers:** drive 82 (right) and 84 (left), never 15 and 16. PinMAME copies the buttons into 15 and 16 on every update and makes 45/46 and 47/48 from them.
- **Pop bumpers and slingshots:** fire them from their own switches. Public 17 to 22 always read 0 (see below).
- **Relay 10** moves the eight shared drives from 1-8 to 25-32. PinMAME has already applied it. Nothing is connected to 29, 30, 31 and 32, but they can come on for a moment when output 5, 6, 7 or 8 overlaps the relay: ignore them.
- **General illumination:** output 11 turns it **off** while it is on.
- **Kickback:** output 16 fires it. The program decides, from switch 17 and lamp 37.
- **Klacker and chimes:** outputs 1 to 4 are a knocking solenoid and three real chime bars in the cabinet. Sound them from the outputs. With adjustment 47 OFF the speakers play the chimes.
- **Trough:** start with 11, 12 and 13 closed.
- **Service:** the Forward/Reverse button (-6) stays up or down. Forward is a closed contact and reads 0; Reverse reads 1. The diagnostics need 1. Step (-7) is 1 while pressed.

## The switched coils

| Public | Coil | Transistor | Fires from switch | Printed |
| ---: | --- | --- | ---: | --- |
| 17 | Left pop bumper | Q11 | 46 | SP4 |
| 18 | Center pop bumper | Q9 | 47 | SP2 |
| 19 | Right pop bumper | Q8 | 48 | SP1 |
| 20 | Left slingshot | Q10 | 21 | SP3 |
| 21 | Right slingshot | Q12 | 22 | SP5 |
| 22 | not fitted | Q13 | | SP6 |

Transistor, switch and printed number are this game's. The public number is a convention of this project. On this CPU board only the trigger contact and the enable line reach a coil's gate, so the wiring gives the coils no public address. Data East's later REV.B CPU board, as in The Simpsons and Back to the Future, leads six PIA lines to the same six transistors, and PinMAME then publishes Q11, Q9, Q8, Q10, Q12 and Q13 at 17 to 22. This record uses that order.\n\nHere all three programs set the six lines high at start-up and never let one fall, so nothing ever appears at 17 to 22.

## Playfield and ball paths

- **Top lanes:** 25, 26 and 27 from left to right, with lamps 49, 50 and 51. The plunger sends the ball there.
- **Pop bumpers:** left (46, red cap), centre (47, yellow), right (48, blue). Lamps 52, 53 and 54 are below their caps.
- **Left and right ramp:** switches 28 and 30. Both lead to one wire ramp along the left edge, which holds the lock.
- **Lock:** balls come to rest on 36, then 37, then 38, one behind the other. One coil (28) pulls one cam and lets the whole row go.
- **Centre ramp:** switch 29. The ball drops below the board onto a wire ramp, crosses 44 and lies in the cup of the Super Vertical Up Kicker on 45. Output 27 throws it up, and it comes out at the right edge.
- **Targets:** three banks of three fixed targets, each with a triangle (33, 41, 49), a circle (34, 42, 50) and a square (35, 43, 51). Nothing drops.
- **Star rollovers:** 31 and 32.
- **Left outlane:** switch 17 and the kickback.
- There is no diverter, motor or magnet.

## Flash lamps

| Output | Lamps |
| ---: | --- |
| 5, 6, 7 | the ten lamps in a row below the centre ramp, from the rear 7, 6, 5, 7, 6, 5, 7, 6, 5, 7; 5 and 6 have their fourth lamp below the large STARWARP insert |
| 8 | two below the left hot dog insert; the red dome in the rear left corner; the green dome at the left edge |
| 9 | two below the right hot dog insert; the yellow dome in the rear right corner; the blue dome at the right edge |
| 12 | below the inserts 1960 and Extra Ball (lamps 63 and 39), and two behind the back glass |
| 13 | below 1950 and Bonus Hold (64 and 40), and two behind the back glass |
| 14 | below 1970 and 2X All Scores (56 and 32), and two behind the back glass |
| 15 | below 1980 and Targets Light Special (55 and 31), and two behind the back glass |

## The back panel

Six legends stand in a row above the rear edge: 25K (lamp 30), 50K (29), 100K (28), BONUS HOLD (27), EXTRA BALL (26) and ALL SCORES DOUBLE (25). The program lights them in turn. Completing the top lanes gives the one that is lit; for the last three it lights the matching insert on the board, 40, 39 and 32.

## Where the sources differ

- SP1 and SP2: the coil table and the wiring page give SP1 to the right and SP2 to the centre pop bumper. Only the location drawing has them the other way round.
- Lamp 25: the list prints `2X All Scores Cntr Plyfld`, but the lamp is on the back panel. The one on the board is 32.
- Switch 2: PinMAME's shared ports have a ball roll tilt here. The manual says that the game has none.
- Switches 15 and 16: the manual prints the flippers' end-of-stroke and Instant Info contacts. PinMAME delivers the cabinet buttons there.
- The coils of the klacker and the chimes: the wiring page prints 29-900 and 27-1400, the tables of their assemblies 24-9000 and 29-2000.
- CN10 and CN14: the wiring pages number some pins differently. Wires and functions agree.

## Rules that a table author meets

- The program serves a ball with output 26 and takes a drained one with 25 as soon as switch 10 closes.
- Three triangles light 1970 on both ramps (lamps 12 and 61), three circles 1960 (13 and 60), three squares 1950 (14 and 59). The left or right ramp then takes the player back. In the retained game the program kept a ball in the lock after each of these shots and served the next one; the third opened the lock and began multiball, with the klacker and the chimes sounding.
- The centre ramp three times in a row scores the Mini Jackpot (lamps 20, 21 and 22). STARWARP, spelt with the top lanes and the ramps, starts a timed million shot there. In multiball it scores the jackpot.
- The pop bumpers raise an energy value. A return lane and then the opposite ramp collect it (lamps 19 and 58).
- The lit top lane moves with the right flipper.
- The program also fires output 27 when it looks for a ball.

## The retained table

Its script writes 15 and 16 itself, without effect, since PinMAME overwrites them. It fires the bumpers and slingshots from their switches. Its triggers for the lock stand about 0.05 to the right of the switches, where the ball is, and its trigger for switch 44 is not where the wire ramp has the switch. The light with index 65 is a helper of the table; PinMAME has no such lamp.

## Placements

All placements are `validated`. Those on the board come from photographs of bare boards and undersides; those above and below the board and on the back panel from photographs of assembled machines through cameras. The spatial report has the measure of each. Flash lamps and matrix lamps that stand below one insert share its place.
"""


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
	parser = argparse.ArgumentParser(description="Generate the reviewed Data East Time Machine record")
	parser.add_argument("--check", action="store_true", help="report drift instead of writing")
	check() if parser.parse_args().check else generate()
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

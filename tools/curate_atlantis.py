#!/usr/bin/env python3
"""Deterministic curator for Bally Atlantis (1989).

Regenerates the Atlantis definition, its knowledge note and its spatial blocker report from the
tables below and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected.

    python tools/curate_atlantis.py            # write the artifacts
    python tools/curate_atlantis.py --check    # refuse drift, write nothing

Authority follows the runbook: the game #2006 manual for construction, wiring and location, the
ROM's own coil, lamp and switch tests (pinned LibPinMAME harness, summarised in
``evidence/runtime/by6803/atlantis-1989-harness.json``) for the printed-to-public pairing, the
known-working v2.0 script for runtime bindings and pinned PinMAME for topology. Coordinates come from
the retained v2.0 table's objects (``tools/seeds/bally/atlantis-1989-spatial.json``), checked against
the manual's three location drawings, whose pixel positions are frozen in
``tools/seeds/bally/atlantis-1989-drawing.json``. A part the table does not model stays on the drawing.
Photographs of two undersides, fitted to the bare playfield scan in
``tools/seeds/bally/atlantis-1989-photo-register.json``, validate the placements whose part they show.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

sys.path.insert(0, str(ROOT / "tools"))

import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

MACHINE_ID = "bally.atlantis.1989"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "atlantis-1989.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "atlantis-1989.json"
KNOWLEDGE_SEED = ROOT / "tools" / "seeds" / "bally" / "atlantis-1989-knowledge.md"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "atlantis-1989.md"
DRAWING_SEED = ROOT / "tools" / "seeds" / "bally" / "atlantis-1989-drawing.json"
REGISTER_SEED = ROOT / "tools" / "seeds" / "bally" / "atlantis-1989-photo-register.json"
TABLE_SEED = ROOT / "tools" / "seeds" / "bally" / "atlantis-1989-spatial.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "atlantis-1989.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "atlantis-1989.md"
RUNTIME_SUMMARY = "evidence/runtime/by6803/atlantis-1989-harness.json"
EXCERPT_DIR = "evidence/excerpts/bally.atlantis.1989"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"
CORPUS_PATH = "Atlantis (Bally 1989) w VR Room v2.0/Atlantis (Bally 1989) w VR Room v2.0.vbs"
CORPUS_URI = f"https://github.com/jsm174/vpx-standalone-scripts/blob/{CORPUS_REVISION}/{quote(CORPUS_PATH, safe='/')}"
SCRIPT_SHA256 = "566edd01d8fccba8f94b6bee9a27c9e7a12b44b89deae31faa9c3ef469283a33"
TABLE_FILE = "Atlantis (Bally 1989) w VR Room v2.0.vpx"
MANUAL_FILE = "Bally_1989_Atlantis_Manual.pdf"
MANUAL_SHA256 = "5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2"
PHOTO_SHA256 = {
	"image-4.jpg": "696a144e315eb525d7ff8e4f38a8fd4f056955135d3c19d3014130a4b64b2fb6",
	"image-13.jpg": "affbecc6f558e36a410ae412aca4f4e2868b2a9b89e88b1e2a843d0f4a98e08d",
	"image-26.jpg": "840a28857c1dcf9210957e4ab80fd36e448cee1e325a968c567cfa563613a7b0",
	"image-27.jpg": "171cbeca6fbf8aeea6fe603d4ba0b943dc61da3b139880166696eff3b8c1df34",
}
PHOTOS_INDEX_SHA256 = "b0742ac38addcdc98a59cbb33d5d6e0e0424398b767682fd114cb3ec642edd62"
PHOTOS_MANIFEST_SHA256 = "94abb7f01fb7bb36d5a731213773217fb6a9dd85866f18897d76b21b286607e8"
SCAN_FILE = "AtlantisPF075DPIFull.tif"
SCAN_SHA256 = "eac4466c4984a570caa287c97d3bce01dfb1adaf4fef936b0ad3b800a53a2135"
IPDB_SHA256 = "83d110f2994ce0a8739e548580864b24c794198d25f9559e23fd5eded7c80aa4"

CORE = "pinmame.core.46e1a01a0f73"
IPDB = "ipdb.106"
BACKGLASS_PHOTO, PANEL_PHOTO, UPPER_PHOTO, INSERT_PHOTO = "ipdb.106.image-4", "ipdb.106.image-13", "ipdb.106.image-26", "ipdb.106.image-27"
MANUAL = "manual.bally.atlantis.1989"
SCRIPT = "vpx-script.566edd01d8fccba8"
TABLE = "vpx-table.50567f5b924e8e5c"
SCAN = "playfield-scan.31-1002-2006"
UNDERSIDES = "photographs.atlantis.owners"
RUNTIME = "runtime.atlantis.harness"

# ---------------------------------------------------------------------------------------------
# Switch matrix, sheet 6-30. Public = 8 * (column - 1) + row.
STROBES = {1: ("WHT/RED", "CJ4-15"), 2: ("WHT/BLU", "CJ4-14"), 3: ("WHT/YEL", "CJ4-13"), 4: ("WHT/GRN", "CJ4-12"), 5: ("WHT/BRN", "CJ4-11"), 6: ("WHT/VIO", "CJ4-1")}
RETURNS = {1: ("RED", "CJ4-10"), 2: ("BLU", "CJ4-9"), 3: ("YEL", "CJ4-8"), 4: ("GRN", "CJ4-7"), 5: ("WHT", "CJ4-6"), 6: ("BRN", "CJ4-4"), 7: ("ORG", "CJ4-3"), 8: ("BLK", "CJ4-2")}
# The cabinet contacts share the matrix lines but reach the board on their own connector, CJ3:
# wires from the cabinet wiring sheet 6-25 and the board legend 6-3, pins from the logic diagram 6-9.
CABINET_STROBES = {1: ("RED/ORN", "CJ3-15"), 2: ("RED/GRN", "CJ3-14")}
CABINET_RETURNS = {1: ("RED/WHT", "CJ3-10"), 2: ("BRN/WHT", "CJ3-9"), 3: ("BLU", "CJ3-8"), 5: ("GRY/ORN", "CJ3-6"), 6: ("YEL", "CJ3-5"), 7: ("BLU/ORN", "CJ3-4")}

STANDUP_LEFT = ("assembly_part_number", "B-12612")
STANDUP_RIGHT = ("assembly_part_number", "B-12611")
ROLLOVER = ("part_number", "A-12245")
# public -> (label, switch type, part field and number, cabinet?, note)
SWITCHES = {
	1: ("Drop target #1 (left)", "unknown", ("part_number", "A-12644"), False, None),
	2: ("Drop target #2", "unknown", ("part_number", "A-12644"), False, None),
	3: ("Drop target #3", "unknown", ("part_number", "A-12644"), False, None),
	4: ("Drop target #4 (right)", "unknown", ("part_number", "A-12644"), False, None),
	5: ("Cabinet left (left flipper button)", "button", ("part_number", "B-9989"), True, "PinMAME rewrites this position from its flipper column on every update, so a consumer writes 84; a value written straight to 5 did not last in the harness. The ROM also uses the button to change lanes, step test menus and pick initials. The known-working v2.0 script clears 5 instead of 7 when the right button is released, a defect of that table that the flipper column hides."),
	6: ("Credit button", "button", ("part_number", "B-8536"), True, None),
	7: ("Cabinet right (right flipper button)", "button", ("part_number", "B-9989"), True, "PinMAME rewrites this position from its flipper column on every update, so a consumer writes 82."),
	8: ("Outhole", "unknown", ("part_number", "A-10417"), False, "While it is held closed the ROM keeps firing the outhole kicker (14)."),
	9: ("Coin chute, right #3", "microswitch", ("assembly_part_number", "09-17002B-1"), True, None),
	10: ("Coin chute, left #1", "microswitch", ("assembly_part_number", "09-17002B-1"), True, None),
	11: ("Coin chute, middle #2", "microswitch", ("assembly_part_number", "09-17002B-1"), True, "Fitted on European coin doors only: the cabinet wiring diagram labels it Mid. Coin Chute (Europe). The ROM reads and names it on any door."),
	12: ("Top lane A", "unknown", ROLLOVER, False, None),
	13: ("Top lane B", "unknown", ROLLOVER, False, None),
	14: ("Slam tilt", "tilt", ("assembly_part_number", "09-17002-B"), True, None),
	15: ("Tilt", "tilt", ("part_number", "B-8306"), True, "The plumb bob in the cabinet. The switch location drawing prints 15 beside the lower left of the playfield, where the plumb bob hangs below it. Two closures warn the player and the third tilts."),
	16: ("Shooter lane", "unknown", ("part_number", "A-11619-1"), False, "The first closure after a serve enables the flipper relay (19)."),
	17: ("Left bumper", "leaf", ("part_number", "A967-00074-0100"), False, None),
	18: ("Middle bumper", "leaf", ("part_number", "A967-00074-0100"), False, None),
	19: ("Right bumper", "leaf", ("part_number", "A967-00074-0100"), False, None),
	20: ("Left slingshot", "leaf", ("assembly_part_number", "A-4834-H"), False, "The parts list names two contacts on the assembly, the switch and a kicker-count switch (B08734-1), and the location drawing runs a leader to each."),
	21: ("Right slingshot", "leaf", ("assembly_part_number", "A-4834-H"), False, "The parts list names two contacts on the assembly, the switch and a kicker-count switch (B08734-1), and the location drawing runs a leader to each."),
	22: ("Plug-post sensor", "microswitch", ("part_number", "5647-12073-06"), False, "The roller microswitch of the drain plug assembly C-12605. Closed while the drain plug is down. The ROM steers the toggling plug by it: started with 22 open, it pulses output 9 at power-up to bring the plug down, and gave up after three tries when nothing answered. The known-working script writes 1 when its post is down."),
	23: ("Left outlane", "unknown", ROLLOVER, False, None),
	24: ("Right outlane", "unknown", ROLLOVER, False, None),
	25: ("Left target, orange (1)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 1; target switch SW-1A-170-15."),
	26: ("Left target, white (2)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 2; target switch SW-1A-170-5."),
	27: ("Left target, yellow (3)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 3; target switch SW-1A-170-6."),
	28: ("Right target, orange (1)", "leaf", STANDUP_RIGHT, False, "Bullseye target of diver sequence 1; target switch SW-1A-170-15."),
	29: ("Right target, white (2)", "leaf", STANDUP_RIGHT, False, "Bullseye target of diver sequence 2; target switch SW-1A-170-5."),
	30: ("Right target, yellow (3)", "leaf", STANDUP_RIGHT, False, "Bullseye target of diver sequence 3; target switch SW-1A-170-6."),
	31: ("Rebounders", "leaf", ("part_number", "A-4834-K"), False, "Three rebound switches share the address."),
	32: ("Turnaround loop", "unknown", ROLLOVER, False, "The loop shot: raises the drain plug, spots a sequence while its arrow is lit and scores the jackpot in multiball. The switch sits on the wire loop at the left, above the jackpot insert: the table's trigger is there, photograph image-26.jpg shows a microswitch on the loop, and the playfield has no rollover slot anywhere else on this path. The location drawing instead prints 32 beside a slot in the rear left arc, where the playfield scan shows unbroken wood."),
	33: ("Middle target, orange (1)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 1."),
	34: ("Middle target, white (2)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 2."),
	35: ("Middle target, yellow (3)", "leaf", STANDUP_LEFT, False, "Bullseye target of diver sequence 3."),
	36: ("Spinner", "unknown", ("part_number", "A-12010"), False, None),
	37: ("Ramp sensor", "unknown", ("part_number", "SW-1A-180"), False, "Closed while the lock ramp is down. The known-working script writes 1 with its ramp down and 0 with it up. The placement is the drawn ramp plate, not the contact; the drawing prints 37 just below the plate without a leader."),
	38: ("Return lanes", "unknown", ROLLOVER, False, "Two rollovers, one in each return lane, share the address."),
	39: ("Saucer (bonus multiplier)", "unknown", ("part_number", "A-9381-R"), False, "While it stays closed the ROM fires the saucer kicker (11)."),
	40: ("Popper dish", "leaf", ("part_number", "A-11657"), False, None),
	42: ("Submarine ramp, lower", "unknown", ("part_number", "A-12556"), False, "SUB BALL LOWER on the matrix. The ball crosses it on its way up the lowered ramp, and the ROM then raises the ramp (3). The location drawing's leader ends over the saucer lane, where the drawing leaves out the clear ramp, and photographs image-26.jpg and image-27.jpg show switches on that ramp; the placement is the table's trigger on it."),
	43: ("Submarine ramp, upper", "unknown", ("part_number", "A-12556"), False, "SUB BALL UPPER on the matrix. The ball crosses it after 42 and the display announces the rescued diver. The location drawing's leader ends over the saucer lane, where the drawing leaves out the clear ramp, and photographs image-26.jpg and image-27.jpg show switches on that ramp; the placement is the table's trigger on it."),
	44: ("Ball in submarine", "unknown", ("part_number", "A-12736"), False, "The front ball of the submarine platform. Each submarine eject (18) waits for it. The placement is where the table holds that ball; the drawing prints 44 inside the submarine's outline."),
	45: ("Hold bonus lane", "unknown", ("part_number", "A-12445"), False, "Two rollover lanes, upper right and upper left, share the address, and each has its own hold bonus lamp (30 and 47). Each collects hold bonus while it is lit. The location drawing prints 45 at the right slot only but draws the left one too, and the playfield scan has both. The known-working script closes 45 from either."),
	46: ("Left trough #1", "unknown", ("part_number", "B-8925"), False, None),
	47: ("Middle trough #2", "unknown", ("part_number", "B-8925"), False, None),
	48: ("Right trough #3", "unknown", ("part_number", "A-11680"), False, "The position in front of the ball eject coil (12)."),
}
SWITCH_QUANTITIES = {20: 2, 21: 2, 31: 3, 38: 2, 45: 2}

# public -> (label, manual coil number, transistor, pin, wire, part field and number, kind, cabinet?, note)
SOLENOIDS = {
	1: ("Popper kicker", "07", "Q11", "CJ6-1", "YEL/RED", "A365-00067-0029", "coil", False, "Kicks the ball from the popper into the wire ramp, assembly D-11335-3. The ROM waits a moment after 40 closes and retries while it stays closed."),
	2: ("Drop target reset", "03", "Q12", "CJ6-2", "YEL/BLU", "A365-00067-0019", "coil", False, "One coil for the whole bank. The placement is the middle of the four targets, not a measured coil position."),
	3: ("Ramp lift", "08", "Q13", "CJ6-3", "YEL/GRN", "A365-00067-0006", "coil", False, "Raises the lock ramp, mechanism B-12576. It fires as the ball crosses switch 42."),
	4: ("Left bumper", "02", "Q14", "CJ6-4", "YEL/WHT", "A365-00067-0006", "coil", False, None),
	5: ("Middle bumper", "05", "Q16", "CJ8-7", "BLU/ORG", "A365-00067-0006", "coil", False, None),
	6: ("Right bumper", "04", "Q15", "CJ8-6", "BLU/WHT", "A365-00067-0006", "coil", False, None),
	7: ("Left slingshot", "06", "Q17", "CJ6-5", "YEL/BRN", "A365-00067-0029", "coil", False, None),
	8: ("Right slingshot", "01", "Q18", "CJ9-1", "WHT/RED", "A365-00067-0029", "coil", False, None),
	9: ("Drain plug", "15", "Q19", "CJ9-2", "WHT/BLU", "A365-00067-0006", "coil", False, "A latching post between the flippers, assembly C-12605: each pulse moves it to the other position, up or down, and 22 reports the down position. The coil table prints A365-00067-0006, the assembly's own parts list A365-00067-0007."),
	10: ("Ramp down", "16", "Q20", "CJ9-3", "WHT/YEL", "SM-28-900-DC", "coil", False, "Releases the raised lock ramp, part of mechanism B-12576. It fires when a target sequence qualifies a lock."),
	11: ("Saucer kicker", "17", "Q21", "CJ9-4", "WHT/GRN", "A365-00067-0006", "coil", False, None),
	12: ("Ball eject", "09", "Q22", "CJ9-6", "WHT/BRN", "A365-00067-0006", "coil", False, "Serves a ball from the right trough position to the shooter lane, assembly C-9638. Underside photographs show the coil, with its white and brown wire, at the right edge of the board, at the end of the arm that it pulls. The placement is the mean of two of them. It hangs well below the board, so the photographs shift it. The location drawing's leader ends on the mechanism farther forward (0.886, 0.893)."),
	14: ("Outhole kicker", "10", "Q39", "CJ9-8", "WHT/BLK", "A365-00067-0006", "coil", False, "Moves a drained ball into the trough, assembly B-12669. The coil table prints A365-00067-0006, the assembly's own parts list A365-00067-0007."),
	15: ("Knocker", "11", "Q40", "CJ9-11", "WHT/GRY", "A365-00067-0006", "coil", True, "The coil table states that the knocker is in the backbox."),
	18: ("Submarine eject", "12", "Q10", "CJ6-7", "YEL/VIO", "A365-00067-0006", "coil", False, "A continuous output that the ROM pulses. It kicks the front ball out of the submarine, one per pulse, sub eject assembly B-12647. The ROM names it MARINE EJECT."),
}

# Public address -> (ROM coil test number, transistor, connector pin). The test numbers the coils
# 1-16 in its own order, unlike the manual's coil table, and shows CJ6-8 for the relay on Q7.
COIL_TEST = {
	**{address: (address, *SOLENOIDS[address][2:4]) for address in range(1, 13)},
	14: (13, *SOLENOIDS[14][2:4]), 15: (14, *SOLENOIDS[15][2:4]), 18: (15, *SOLENOIDS[18][2:4]), 19: (16, "Q7", "CJ6-8"),
}

# Printed lamp number -> (public, table label, connector pin, SCR, wire, location, structured label).
# Location: insert (playfield insert), flash (playfield 48 VAC bright lamp), panel (rear back
# panel), bb (backbox), relay. Pins and SCRs are the ROM lamp test's, which the lamp table repeats
# except for 32 and 77; wires are the table's except where sheets 6-3 and 6-28 both correct it.
LAMPS = {
	1: (1, "BACKBOX RELAY", "CJ10-1", "Q23", "RED/BLU", "relay", "Backbox lights relay"),
	2: (17, "RELAY RED GIS", "CJ10-7", "Q70", "BLU/GRN", "relay", "Red G.I. relay"),
	3: (33, "RELAY, WHITE GIS", "CJ10-16", "Q55", "YEL/BLK", "relay", "White G.I. relay"),
	4: (2, 'TOP LANE "A"', "CJ10-2", "Q24", "RED/YEL", "insert", "Top lane A"),
	5: (18, 'TOP LANE "B"', "CJ10-8", "Q41", "BLU/WHT", "insert", "Top lane B"),
	6: (34, "JACKPOT ARROW", "CJ10-17", "Q56", "GRN/RED", "insert", "Jackpot arrow"),
	7: (3, "MILLION ARROW", "CJ10-3", "Q25", "RED/GRN", "insert", "Million arrow"),
	8: (19, "SPSA", "CJ10-9", "Q42", "BLU/BRN", "insert", "Same player shoots again"),
	9: (35, "BONUS 2K", "CJ10-18", "Q57", "GRN/YEL", "insert", "Bonus 2K"),
	10: (4, "BONUS 4K", "CJ10-4", "Q26", "RED/WHT", "insert", "Bonus 4K"),
	11: (20, "BONUS 6K", "CJ10-11", "Q43", "YEL/RED", "insert", "Bonus 6K"),
	12: (36, "BONUS 8K", "CJ10-19", "Q58", "GRN/WHT", "insert", "Bonus 8K"),
	13: (5, "BONUS 10K", "CJ10-5", "Q27", "RED/BLK", "insert", "Bonus 10K"),
	14: (21, "BONUS 20K", "CJ10-12", "Q44", "YEL/BLU", "insert", "Bonus 20K"),
	15: (37, "BONUS 30K", "CJ10-14", "Q59", "YEL/ORG", "insert", "Bonus 30K"),
	16: (6, "BONUS 40K", "CJ10-6", "Q28", "BLU/RED", "insert", "Bonus 40K"),
	17: (22, "BONUS 50K", "CJ10-10", "Q45", "BLU/BLK", "insert", "Bonus 50K"),
	18: (38, "HOLD BONUS", "CJ10-13", "Q60", "YEL/BRN", "insert", "Bonus held"),
	19: (7, "SAUCER 2X", "CJ11-8", "Q29", "BRN/GRN", "insert", "Saucer 2X"),
	20: (23, "SAUCER 3X", "CJ11-16", "Q46", "ORG/BLK", "insert", "Saucer 3X"),
	21: (39, "SAUCER 5X", "CJ11-6", "Q61", "BRN/BLU", "insert", "Saucer 5X"),
	22: (8, "XPLIER 2X", "CJ11-12", "Q30", "ORG/BLU", "insert", "Bonus multiplier 2X"),
	23: (24, "XPLIER 3X", "CJ11-11", "Q47", "ORG/RED", "insert", "Bonus multiplier 3X"),
	24: (40, "XPLIER 5X", "CJ11-4", "Q62", "BRN/RED", "insert", "Bonus multiplier 5X"),
	25: (9, "POPPER 50K", "CJ11-13", "Q31", "ORG/YEL", "insert", "Popper 50K"),
	26: (25, "POPPER 75K", "CJ11-10", "Q48", "BRN/BLK", "insert", "Popper 75K"),
	27: (41, "POPPER 100K", "CJ11-3", "Q63", "WHT/GRY", "insert", "Popper 100K"),
	28: (10, "POPPER 125K", "CJ11-14", "Q32", "ORG/GRN", "insert", "Popper 125K"),
	29: (26, "POPPER 150K", "CJ11-9", "Q49", "BRN/ORG", "insert", "Popper 150K"),
	30: (42, "POPPER XBALL", "CJ11-2", "Q64", "WHT/BLK", "insert", "Popper extra ball"),
	31: (11, "OUTLANE LEFT", "CJ11-15", "Q33", "ORG/WHT", "insert", "Left outlane special"),
	32: (27, "OUTLANE, RIGHT", "CJ11-7", "Q50", "BRN/YEL", "insert", "Right outlane special"),
	33: (43, "BRIGHT, L TARGETS", "CJ11-1", "Q65", "GRN/BLK", "flash", "Left targets flasher"),
	34: (12, "BRIGHT, DT TIMER", "CJ13-1", "Q34", "BLK/RED", "flash", "Drop target timer flasher"),
	35: (28, "BBOX BRIGHT #6", "CJ13-8", "Q51", "GRY/YEL", "bb", "Backbox flasher #6"),
	36: (44, "BBOX BRIGHT #1", "CJ13-6", "Q66", "BLK/ORG", "bb", "Backbox flasher #1"),
	37: (13, "BRIGHT, L HOLD BONUS", "CJ13-2", "Q35", "BLK/YEL", "flash", "Left hold bonus flasher"),
	38: (29, "BBOX BRIGHT #3", "CJ13-13", "Q52", "GRY/ORG", "bb", "Backbox flasher #3"),
	39: (45, "BRIGHT POPPER", "CJ13-5", "Q67", "BLK/BRN", "panel", "Popper flasher (back panel, middle red dome)"),
	40: (14, "BBOX BRIGHT #5", "CJ13-3", "Q36", "BLK/GRN", "bb", "Backbox flasher #5"),
	41: (30, "R. HOLD BONUS", "CJ13-12", "Q53", "GRY/BRN", "insert", "Right hold bonus"),
	42: (46, "RETURN LANES", "CJ13-10", "Q68", "GRY/GRN", "insert", "Return lanes"),
	43: (15, "SPINNER 1000", "CJ13-4", "Q37", "BLK/WHT", "insert", "Spinner 1000"),
	44: (31, "SPOT SEQC. ARROW", "CJ13-11", "Q54", "GRY/WHT", "insert", "Spot sequence arrow"),
	45: (47, "HOLD BONUS", "CJ13-7", "Q69", "GRY/RED", "insert", "Left hold bonus"),
	46: (49, "BACKBOX RELAY", "CJ10-1", "Q23", "RED/BLU", "relay", "Backbox lights relay"),
	47: (65, "RELAY RED GIS", "CJ10-7", "Q70", "BLU/GRN", "relay", "Red G.I. relay"),
	48: (81, "RELAY, WHITE GIS", "CJ10-16", "Q55", "YEL/BLK", "relay", "White G.I. relay"),
	49: (50, "", "CJ10-2", "Q24", "RED/YEL", "unfitted", ""),
	50: (66, "DT RESET TIMER", "CJ10-8", "Q41", "BLU/WHT", "insert", "Drop target reset timer"),
	51: (82, "LOCK ARROW ORANGE", "CJ10-17", "Q56", "GRN/RED", "insert", "Lock arrow, orange (1)"),
	52: (51, "LOCK ARROW WHITE", "CJ10-3", "Q25", "RED/GRN", "insert", "Lock arrow, white (2)"),
	53: (67, "LOCK ARROW, YELLOW", "CJ10-9", "Q42", "BLU/BRN", "insert", "Lock arrow, yellow (3)"),
	54: (83, "L TARGET ORANGE", "CJ10-18", "Q57", "GRN/YEL", "insert", "Left target, orange (1)"),
	55: (52, "L TARGET, WHITE", "CJ10-4", "Q26", "RED/WHT", "insert", "Left target, white (2)"),
	56: (68, "L TARGET, YELLOW", "CJ10-11", "Q43", "YEL/RED", "insert", "Left target, yellow (3)"),
	57: (84, "R. TARGET, ORANGE", "CJ10-19", "Q58", "GRN/WHT", "insert", "Right target, orange (1)"),
	58: (53, "R. TARGET, WHITE", "CJ10-5", "Q27", "RED/BLK", "insert", "Right target, white (2)"),
	59: (69, "R. TARGET, YELLOW", "CJ10-12", "Q44", "YEL/BLU", "insert", "Right target, yellow (3)"),
	60: (85, "NEXT A/B LIGHTS X-BALL", "CJ10-14", "Q59", "YEL/ORG", "panel", "Making A and B lights extra ball (back panel)"),
	61: (54, "", "CJ10-6", "Q28", "BLU/RED", "unfitted", ""),
	62: (70, "TARGET, MID. ORANGE", "CJ10-10", "Q45", "BLU/BLK", "insert", "Middle target, orange (1)"),
	63: (86, "TARGET, MID. WHITE", "CJ10-13", "Q60", "YEL/BRN", "insert", "Middle target, white (2)"),
	64: (55, "TARGET, MID. YELLOW", "CJ11-8", "Q29", "BRN/GRN", "insert", "Middle target, yellow (3)"),
	65: (71, "DT VALUE LIGHTS LANE", "CJ11-16", "Q46", "ORG/BLK", "insert", "Drop targets light the return lanes"),
	66: (87, "DT VALUE LIGHTS XPLIER", "CJ11-6", "Q61", "BRN/BLU", "insert", "Drop targets light the multiplier"),
	67: (56, "DT VALUE LIGHTS HOLD BON", "CJ11-12", "Q30", "ORG/BLU", "insert", "Drop targets light hold bonus"),
	68: (72, "DT VAUE LIGHTS X-BALL", "CJ11-11", "Q47", "ORG/RED", "insert", "Drop targets light extra ball"),
	69: (88, "DT VALUE LIGHTS MILLION", "CJ11-4", "Q62", "BRN/RED", "insert", "Drop targets light million"),
	70: (57, "JACKPOT, .5 MILLION", "CJ11-13", "Q31", "ORG/YEL", "bb", "Jackpot 0.5 million"),
	71: (73, "JACKPOT, 1 MILLION", "CJ11-10", "Q48", "BRN/BLK", "bb", "Jackpot 1 million"),
	72: (89, "JACKPOT 1.5 MILLION", "CJ11-3", "Q63", "WHT/GRY", "bb", "Jackpot 1.5 million"),
	73: (58, "JACKPOT, 2. MILLION", "CJ11-14", "Q32", "ORG/GRN", "bb", "Jackpot 2 million"),
	74: (74, "JACKPOT 2.5 MILLION", "CJ11-9", "Q49", "BRN/ORG", "bb", "Jackpot 2.5 million"),
	75: (90, "JACKPOT 3 MILLION", "CJ11-2", "Q64", "WHT/BLK", "bb", "Jackpot 3 million"),
	76: (59, "JACKPOT, 3.5 MILLION", "CJ11-15", "Q33", "ORG/WHT", "bb", "Jackpot 3.5 million"),
	77: (75, "JACKPOT 4 MILLION", "CJ11-7", "Q50", "BRN/YEL", "bb", "Jackpot 4 million"),
	78: (91, "BRIGHT, R. HOLD BONUS", "CJ11-1", "Q65", "GRN/BLK", "flash", "Right hold bonus flasher"),
	79: (60, "BRIGHT JACKPOT", "CJ13-1", "Q34", "BLK/RED", "flash", "Jackpot flasher"),
	80: (76, "BRIGHT, R. TARGETS", "CJ13-8", "Q51", "GRY/YEL", "flash", "Right targets flasher"),
	81: (92, "BRIGHT SAUCER", "CJ13-6", "Q66", "BLK/ORG", "flash", "Saucer flasher"),
	82: (61, "BBOX BRIGHT #2", "CJ13-2", "Q35", "BLK/YEL", "bb", "Backbox flasher #2"),
	83: (77, "BRIGHT, LANE A", "CJ13-13", "Q52", "GRY/ORG", "panel", "Lane A flasher (back panel, left clear dome)"),
	84: (93, "BBOX BRIGHT #4", "CJ13-5", "Q67", "BLK/BRN", "bb", "Backbox flasher #4"),
	85: (62, "BRIGHT, LANE B", "CJ13-3", "Q36", "BLK/GRN", "panel", "Lane B flasher (back panel, right clear dome)"),
	86: (78, "DRAIN PLUG", "CJ13-12", "Q53", "GRY/BRN", "insert", "Drain plug"),
	87: (94, "", "CJ13-10", "Q68", "GRY/GRN", "unfitted", ""),
	88: (63, "", "CJ13-4", "Q37", "BLK/WHT", "unfitted", ""),
	89: (79, "", "CJ13-11", "Q54", "GRY/WHT", "unfitted", ""),
	90: (95, "", "CJ13-7", "Q69", "GRY/RED", "unfitted", ""),
}
# Printed numbers with a 48 VAC bright lamp (phase C or D, through the bright light fuse board):
# number -> (fuse, fuse board J2 pin).
BRIGHT = {
	33: ("F1", 1), 78: ("F2", 2), 34: ("F3", 3), 79: ("F4", 4), 35: ("F5", 6), 80: ("F6", 17), 36: ("F7", 16), 81: ("F8", 15),
	37: ("F9", 14), 82: ("F10", 13), 38: ("F11", 12), 83: ("F12", 11), 39: ("F13", 7), 84: ("F14", 8), 40: ("F15", 9), 85: ("F16", 10),
}
LAMP_NOTES = {
	6: "Lights the turnaround loop shot in multiball.",
	13: "The lamp table prints RED/WHT, the colour of CJ10-4; the control board drawing (RED/BLK) and wire 18 on the lamp wiring sheet agree on the structured colour.",
	58: "The lamp table prints RED/WHT, the colour of CJ10-4; the control board drawing (RED/BLK) and wire 18 on the lamp wiring sheet agree on the structured colour.",
	28: "The lamp table prints ORG/BLK, the colour of CJ11-16; the control board drawing (ORN/GRN) and wire 74 on the lamp wiring sheet agree on the structured colour.",
	73: "The lamp table prints ORG/BLK, the colour of CJ11-16; the control board drawing (ORN/GRN) and wire 74 on the lamp wiring sheet agree on the structured colour. Backglass jackpot ladder.",
	32: "The lamp table prints CJ11-3 here, a repeat of 27 and 72. The ROM's lamp test names J11-07 and Q50, and the control board drawing gives 32 and 77 their own BRN/YEL pin. The lamp wiring sheet draws CJ11-7 (wire 63) N/U and leaves this lamp out.",
	77: "The lamp table prints CJ11-3 here, a repeat of 27 and 72. The ROM's lamp test names J11-07 and Q50, and the control board drawing gives 32 and 77 their own BRN/YEL pin. The lamp wiring sheet draws CJ11-7 (wire 63) N/U and leaves this lamp out. Backglass jackpot ladder.",
	33: "The dome behind the left targets. The location drawing prints 33 and 79 beside each other there, without a symbol of their own.",
	79: "The known-working table flashes the jackpot insert with this output, and the placement is that insert. Two underside photographs show a large bulb in it, in front of the small socket of lamp 34. The location drawing instead prints 79 beside 33 behind the left targets, without a symbol of its own, and no photograph shows a second flash lamp there. The bulb's own place is not measured exactly.",
	34: "The location drawing prints 50 and 34 in one rectangular insert. Underside photographs show the small socket of 50 at its rear end, so this flash lamp lies in front of it; the placement is the insert, not the measured bulb.",
	50: "The location drawing prints 50 and 34 in one rectangular insert. Underside photographs show this lamp's small socket, with its blue and white wire, at the rear end.",
	37: "The location drawing prints no 37. The fuse board drawing calls this circuit TOP LEFT BRIGHT, and the table's bulb for it stands over a round hole at the playfield's top left.",
	39: "The rear back panel's middle dome, red on photograph image-13.jpg. The panel stands at the playfield's rear edge, so y is 0.",
	83: "The rear back panel's left dome, clear on photograph image-13.jpg. The panel stands at the playfield's rear edge, so y is 0.",
	85: "The rear back panel's right dome, clear on photograph image-13.jpg. The panel stands at the playfield's rear edge, so y is 0.",
	60: "Behind the back panel's MAKING A&B WHEN LIT LITES EXTRA BALL sign. The panel stands at the playfield's rear edge; the placement is the middle of the table's lit WHEN LIT window, not a measured socket.",
	42: "One lamp in each return lane, with the arrows printed 43 on the location drawing; 43 is the spinner lamp, printed again beside the spinner, so the lower 43 is a misprint for 42.",
	44: "The drawn arrow marks the start of the left loop.",
	78: "The number is printed over a round lens and an oval opening of the upper right plastic; the bulb stands over the round hole below that lens.",
	54: "Two pages of the scan (5-20 and 6-31) carry a handwritten swap of 54 and 56. The clean table and the ROM give 54 orange and 56 yellow.",
	56: "Two pages of the scan (5-20 and 6-31) carry a handwritten swap of 54 and 56. The clean table and the ROM give 54 orange and 56 yellow.",
	62: "The location drawing shows the three middle-target inserts but prints no numbers in them; photograph image-27.jpg shows 1, 2 and 3 from the rear forward.",
	63: "The location drawing shows the three middle-target inserts but prints no numbers in them; photograph image-27.jpg shows 1, 2 and 3 from the rear forward.",
	64: "The location drawing shows the three middle-target inserts but prints no numbers in them; photograph image-27.jpg shows 1, 2 and 3 from the rear forward.",
	81: "The known-working script also lights its submarine with this output.",
	**{n: "Backglass jackpot ladder." for n in (70, 71, 72, 74, 75, 76)},
}
RELAY_NOTES = {
	1: "Drives the relay board on the backbox insert panel, which switches the panel lights. An energised relay cuts them: the ROM's lamp test lights the backbox by dropping 1 and 49 to 0 and holds both at 1 to keep it dark. 49 is the other half of the same AC wave on the same relay.",
	2: "Drives the relay board under the playfield that switches the red-sleeved G.I. bulbs. An energised relay lights them: the ROM's lamp test shows RED LIGHTS with 17 and 65 at 1 and holds both at 0 otherwise, and the known-working script agrees. 65 is the other half of the same AC wave on the same relay. The placements are the table's 21 red bulbs, each over a routed cutout of the playfield. In five cutouts at the right the table has the red and the white bulb the wrong way round: photographs of four undersides show the red wire and the red sleeve at the front socket, so placements 16 to 20 stand there. The manual gives no bulb count, so 21 is not a confirmed quantity.",
	3: "Drives the relay board under the playfield that switches the remaining playfield G.I. bulbs. An energised relay cuts them: the ROM's lamp test lights the white G.I. by dropping 33 and 81 to 0 and holds both at 1 to keep it dark, and the known-working script agrees. At rest the output is 0 and the white G.I. is on; in play the ROM also flashes it, for example during a completed target sequence. 81 is the other half of the same AC wave on the same relay. The placements are the table's 25 white bulbs, each over a routed cutout of the playfield; 20 to 24 stand at the rear sockets of five cutouts at the right, where photographs show the yellow wire and the table has the red bulb. The manual gives no bulb count, so 25 is not a confirmed quantity. The bumper caps stay lit in photographs of either state, so their bulbs are apparently on neither relay. The table's four extra bulbs under the inlanes are its author's option, over solid wood, and are left out.",
}

# Display index -> (label, segment start, width), dispBy104 in by6803games.c. Two 14-character modules
# stand side by side; the backglass shows them through four windows in one row.
DISPLAYS = [
	("Left module, characters 1-7 (first window)", 9, 7), ("Left module, characters 8-14 (second window)", 2, 7),
	("Right module, characters 1-7 (third window)", 28, 7), ("Right module, character 8 (fourth window)", 35, 1),
	("Right module, characters 9-14 (fourth window)", 22, 6),
]

# How far each kind of drawn mark can be trusted, by its provenance status.
MARK_STATUS = {
	"symbol": "observed", "slot": "observed", "insert": "observed", "leader_end": "observed", "unnumbered_insert": "observed",
	"number_on_part": "candidate", "number_in_insert": "candidate", "number_in_channel": "candidate", "mechanism": "candidate", "moving_part": "candidate",
}
MARK_MEANING = {
	"symbol": "centre of the drawn part",
	"slot": "centre of the drawn rollover slot",
	"insert": "centre of the drawn, numbered insert; projects the bulb onto its insert",
	"unnumbered_insert": "centre of a drawn insert without a printed number, identified by the numbers on photograph image-27.jpg",
	"leader_end": "end of the callout's leader or arrow on the part",
	"number_on_part": "number printed on or beside the part, without a leader",
	"number_in_insert": "number printed inside an insert shared by two bulbs",
	"number_in_channel": "number printed along the trough channel at that ball position",
	"mechanism": "projection onto the drawn mechanism the device belongs to",
	"moving_part": "projection onto the moving part the device drives or senses, the drain post (assembly drawing, PDF page 88) or the flipper pivot (PDF page 78); the coil or switch itself sits beside it under the playfield",
}


def provenance(*refs: str, status: str = "candidate") -> dict:
	return {"source_refs": list(dict.fromkeys(refs)), "status": status}


def not_applicable(reason: str, *refs: str, status: str = "validated") -> dict:
	return {"provenance": provenance(*refs, status=status), "reason": reason, "status": "not_applicable"}


def legacy(address: int) -> list[str]:
	return list(dict.fromkeys([str(address), "%02d" % address, "%03d" % address]))


def device(group: str, address: int, label: str, kind: str, availability: str, prov: dict) -> dict:
	namespace, binding_group = {
		"switch": ("pinmame.switch", "pinmame.input.switch"),
		"solenoid": ("pinmame.solenoid", "pinmame.output.solenoid"),
		"lamp": ("pinmame.lamp", "pinmame.output.lamp"),
	}[group]
	return {
		"aliases": [{"namespace": namespace, "value": str(address)}],
		"availability": availability,
		"binding": {"device": address, "group": binding_group},
		"id": f"{group}.{address}" if address >= 0 else f"{group}.minus-{-address}",
		"kind": kind,
		"label": label,
		"provenance": prov,
	}


def normalize(frame: dict, x: float, y: float) -> tuple[float, float]:
	"""Position inside the drawn board outline, whose four edges are straight but not quite parallel."""
	(tlx, tly), (trx, try_) = frame["top_left"], frame["top_right"]
	(blx, bly), (brx, bry) = frame["bottom_left"], frame["bottom_right"]
	left = tlx + (blx - tlx) * (y - tly) / (bly - tly)
	right = trx + (brx - trx) * (y - try_) / (bry - try_)
	top = tly + (try_ - tly) * (x - tlx) / (trx - tlx)
	bottom = bly + (bry - bly) * (x - blx) / (brx - blx)
	return (x - left) / (right - left), (y - top) / (bottom - top)


# A drawn mark that identifies its part exactly, so that it can check a table object. A number printed
# without a leader, a projection or an insert shared by two bulbs cannot.
CHECKING_MARKS = ("symbol", "slot", "insert", "unnumbered_insert", "leader_end")
CHECK_LIMIT = 0.03
# The one device whose drawn mark lies elsewhere on the real playfield; its note says why.
DRAWN_ELSEWHERE = {"switch.32"}


def is_insert_light(entry: str | list[str]) -> bool:
	"""A table light without a bulb: it shows which insert or post is lit, not where the socket is."""
	return isinstance(entry, str) and entry.startswith("Light.l")


# What else shows a table placement that the drawing cannot check.
TABLE_CORROBORATION = {
	"lamp.13": (SCAN,), "lamp.17": (SCAN, RUNTIME), "lamp.33": (SCAN, RUNTIME), "lamp.43": (MANUAL,), "lamp.91": (MANUAL, SCAN),
	"lamp.12": (MANUAL,), "lamp.60": (UNDERSIDES,), "lamp.66": (MANUAL,), "lamp.45": (PANEL_PHOTO, UPPER_PHOTO), "lamp.62": (PANEL_PHOTO, UPPER_PHOTO), "lamp.77": (PANEL_PHOTO, UPPER_PHOTO), "lamp.85": (PANEL_PHOTO, UPPER_PHOTO),
	"switch.22": (MANUAL,), "switch.31": (MANUAL,), "switch.32": (SCAN, UPPER_PHOTO), "switch.42": (MANUAL, UPPER_PHOTO, INSERT_PHOTO), "switch.43": (MANUAL, UPPER_PHOTO, INSERT_PHOTO),
	"switch.44": (MANUAL,), "switch.45": (SCAN, MANUAL), "switch.46": (MANUAL, SCAN), "switch.47": (MANUAL, SCAN), "switch.48": (MANUAL, SCAN),
	"solenoid.2": (MANUAL,), "solenoid.46": (MANUAL,), "solenoid.48": (MANUAL,),
}


# G.I. placements of lamps 17 and 33 whose table bulbs change places: the photographs show the red socket at the front.
EXCHANGED_GI = {16: 20, 17: 21, 18: 22, 19: 23, 20: 24}


def exchanged_bindings(bindings: dict[str, list]) -> dict[str, list]:
	"""The table's bindings with the red and white bulbs of ``EXCHANGED_GI`` swapped."""
	result = {device_id: list(entries) for device_id, entries in bindings.items()}
	for red, white in EXCHANGED_GI.items():
		result["lamp.17"][red - 1], result["lamp.33"][white - 1] = result["lamp.33"][white - 1], result["lamp.17"][red - 1]
	return result


# A coil that both fitted undersides show away from the end of its leader on the location drawing: the mean of the two
# readings. It hangs below the board, so the photographs shift it and it is not validated.
PHOTO_POINTS = {"solenoid.12": (0.946, 0.831)}


class Placer:
	def __init__(self, seed: dict, table: dict, register: dict) -> None:
		self.seed = seed
		self.table = {**table, "bindings": exchanged_bindings(table["bindings"])}
		self.register = register
		self.confirmed: set[str] = set()
		self.points: dict[str, tuple[float, float]] = {}
		self.used: set[str] = set()
		self.used_table: set[str] = set()
		self.marks: dict[str, list[str]] = {}
		self.checks: list[dict] = []

	def table_point(self, entry: str | list[str]) -> tuple[float, float]:
		items = [self.table["objects"][name] for name in (entry if isinstance(entry, list) else [entry])]
		points = [item.get("clamped", [item["x"], item["y"]]) for item in items]
		return tuple(round(sum(point[axis] for point in points) / len(points), 6) for axis in (0, 1))

	def drawn_point(self, device_id: str, point: dict) -> tuple[float, float]:
		x, y = normalize(self.seed["pages"][point["page"]]["frame"], point["x"], point["y"])
		if not (0 <= x <= 1 and 0 <= y <= 1):
			raise ValueError(f"{device_id}: measured point lies outside the drawn board")
		return round(x, 3), round(y, 3)

	def spatial(self, device_id: str, drawn: list[dict], role: str) -> dict | None:
		entries = self.table["bindings"].get(device_id)
		if entries is None and not drawn:
			return None
		placements = []
		if entries is None:
			for point in drawn:
				if device_id in PHOTO_POINTS:
					placements.append((PHOTO_POINTS[device_id], provenance(UNDERSIDES, SCAN, MANUAL, status="observed")))
					continue
				self.marks.setdefault(point["mark"], []).append(device_id)
				placements.append((self.drawn_point(device_id, point), provenance(MANUAL, status=MARK_STATUS[point["mark"]])))
		else:
			self.used_table.add(device_id)
			for index, entry in enumerate(entries):
				xy = self.table_point(entry)
				mark = drawn[index]["mark"] if index < len(drawn) else None
				if mark in CHECKING_MARKS and device_id not in DRAWN_ELSEWHERE:
					found = self.drawn_point(device_id, drawn[index])
					offset = round(((found[0] - xy[0]) ** 2 + (found[1] - xy[1]) ** 2) ** 0.5, 4)
					if offset > CHECK_LIMIT:
						raise ValueError(f"{device_id}: the drawing puts placement {index + 1} {offset} away from the table")
					self.checks.append({"placement": f"placement.{device_id}.{index + 1}", "drawn": list(found), "offset": offset})
					prov = provenance(TABLE, MANUAL, *((INSERT_PHOTO,) if mark == "unnumbered_insert" else ()), status="observed" if is_insert_light(entry) else "validated")
				else:
					prov = provenance(TABLE, *TABLE_CORROBORATION[device_id], status="candidate" if isinstance(entry, list) else "observed")
				placements.append((xy, prov))
		for index, (xy, prov) in enumerate(placements, 1):
			name = f"placement.{device_id}.{index}"
			self.points[name] = xy
			if name in self.register["positions"]:
				self.confirmed.add(name)
				placements[index - 1] = (xy, provenance(*prov["source_refs"], SCAN, UNDERSIDES, status="validated"))
		statuses = {prov["status"] for _, prov in placements}
		return {
			"placements": [{"id": f"placement.{device_id}.{index}", "provenance": prov, "role": role, "space": "playfield", "x": x, "y": y} for index, ((x, y), prov) in enumerate(placements, 1)],
			"status": statuses.pop() if len(statuses) == 1 else "observed",
		}

	def measure(self) -> dict:
		"""The register's measurements, checked against the coordinates used; raises unless every one is confirmed."""
		if self.confirmed != set(self.register["positions"]):
			raise ValueError(f"photo register and definition disagree: {sorted(self.confirmed ^ set(self.register['positions']))}")
		measured = playfield_register.evaluate(self.register, self.points)
		loose = [name for name, item in measured["positions"].items() if not item["enclosed"] or {"object": name} not in self.register["positions"][name]["checks"]]
		if loose:
			raise ValueError(f"photo register: not enclosed or not checked against the placement: {loose}")
		return measured

	def device(self, device_id: str, role: str) -> dict | None:
		points = self.seed["devices"].get(device_id, [])
		if points:
			self.used.add(device_id)
		return self.spatial(device_id, points, role)

	def lamp(self, device_id: str, printed: int) -> dict | None:
		points = self.seed["printed_lamps"].get(str(printed), [])
		if points:
			self.used.add(f"printed {printed}")
		return self.spatial(device_id, points, "emitter")


def build_inputs(placer: Placer) -> list[dict]:
	inputs = []
	d = device("switch", -7, "Self test", "switch", "used", provenance(CORE, MANUAL, RUNTIME, status="validated"))
	d["normally_closed"] = False
	d["physical"] = {"switch_type": "button", "notes": "Coin-door TEST button. It opens the ROM's test menu, which the flipper buttons and the credit button then drive."}
	d["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)
	inputs.append(d)
	d = device("switch", -6, "Sound diagnostic", "virtual", "unused", provenance(CORE, status="validated"))
	d["physical"] = {"notes": "PinMAME passes this position to the sound board's diagnostic handler, and the System 11C board interface Atlantis uses has none, so it reaches nothing."}
	d["spatial"] = not_applicable("no_physical_device", CORE)
	inputs.append(d)
	for address in range(1, 49):
		column, row = (address - 1) // 8 + 1, (address - 1) % 8 + 1
		if address == 41:
			d = device("switch", 41, "Blank matrix position 41", "virtual", "unused", provenance(MANUAL, RUNTIME, CORE, status="validated"))
			d["physical"] = {"notes": "The matrix cell is blank and the switch parts list prints 41 Not Used."}
			d["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
			inputs.append(d)
			continue
		label, switch_type, part, cabinet, note = SWITCHES[address]
		refs = (MANUAL, RUNTIME, CORE) + ((SCRIPT,) if address in (5, 22, 37, 45) else ())
		d = device("switch", address, label, "switch", "used", provenance(*refs, status="validated"))
		d["aliases"] += [{"namespace": "vpe-legacy.switch", "value": value} for value in legacy(address)]
		d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % address})
		d["normally_closed"] = False
		(drive_wire, drive_pin), (return_wire, return_pin) = (CABINET_STROBES[column], CABINET_RETURNS[row]) if cabinet else (STROBES[column], RETURNS[row])
		d["wiring"] = {
			"board": "A084-91786 control board switch matrix",
			"drive_wire": drive_wire, "drive_connection": drive_pin,
			"return_wire": return_wire, "return_connection": return_pin,
		}
		physical = {"switch_type": switch_type, part[0]: part[1]}
		if address in SWITCH_QUANTITIES:
			physical["quantity"] = SWITCH_QUANTITIES[address]
		if note:
			physical["notes"] = note
		d["physical"] = physical
		if cabinet:
			d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		else:
			d["spatial"] = placer.device(d["id"], "sensor")
		inputs.append(d)
	for address in (81, 83, 85, 86, 87, 88):
		d = device("switch", address, f"Unused flipper column bit {address}", "virtual", "unused", provenance(CORE, RUNTIME, status="validated"))
		d["physical"] = {"notes": "PinMAME publishes its whole synthetic flipper column at 81-88. Atlantis declares only the two lower button positions (82 and 84), and the ROM's switch test shows nothing for the others."}
		d["spatial"] = not_applicable("unused", CORE)
		inputs.append(d)
	for address, side, matrix, pair in ((82, "Right", 7, "45/46"), (84, "Left", 5, "47/48")):
		d = device("switch", address, f"{side} flipper button", "switch", "used", provenance(CORE, RUNTIME, SCRIPT, status="validated"))
		d["normally_closed"] = False
		d["physical"] = {"switch_type": "button", "notes": f"PinMAME's synthetic flipper column. PinMAME copies it into matrix switch {matrix}, so this is the address to write; with the flipper relay (19) on, holding it fires {pair}."}
		d["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)
		inputs.append(d)
	return inputs


def build_outputs(placer: Placer) -> list[dict]:
	outputs = []
	for address in [*range(1, 16), 17, 18, 19, 20, 45, 46, 47, 48]:
		if address in SOLENOIDS:
			label, number, transistor, pin, wire, part, kind, cabinet, note = SOLENOIDS[address]
			d = device("solenoid", address, label, kind, "used", provenance(MANUAL, RUNTIME, SCRIPT, status="validated"))
			d["aliases"] += [{"namespace": "vpe-legacy.coil", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % COIL_TEST[address][0]})
			d["aliases"].append({"namespace": "manual.coil-number", "value": number})
			d["physical"] = {"part_number": part}
			if note:
				d["physical"]["notes"] = note
			d["wiring"] = {"board": "A084-91786 control board", "driver_transistor": transistor, "drive_wire": wire, "drive_connection": pin,
				"power_wire": "BRN", "power_connection": "PJ1-7", "nominal_voltage_v": 43, "voltage_type": "dc"}
			if cabinet:
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			else:
				d["spatial"] = placer.device(d["id"], "effect")
		elif address == 13:
			d = device("solenoid", 13, "Reserved for German (coin pulse)", "virtual", "unused", provenance(MANUAL, RUNTIME, CORE, status="validated"))
			d["aliases"].append({"namespace": "manual.coil-number", "value": "18"})
			d["physical"] = {"notes": "Coil table number 18, RESERVED FOR GERMAN: Q38 on CJ9-7 with a wire colour (WHT/ORG) but no part number. The control board drawing prints CJ9-7 N/C, and the ROM's coil test skips it. The ROM pulses it once for every coin, which explains the state PinMAME publishes. The driver has no load on this machine, so the address is unused."}
			d["spatial"] = not_applicable("no_physical_device", MANUAL, RUNTIME)
		elif address == 17:
			d = device("solenoid", 17, "Sixth switch strobe", "control_signal", "used", provenance(CORE, MANUAL, RUNTIME, status="validated"))
			d["physical"] = {"notes": "Q9 is the coil table's unused continuous solenoid 19 on CJ9-9. Its note says that with jumper JW9 the driver strobes switch column 6 at CJ4-1 instead, which this game's matrix uses. PinMAME publishes the strobe here, so it reads asserted while the ROM scans; ignore it."}
			d["spatial"] = not_applicable("internal_nonvisual", CORE, MANUAL)
		elif address == 19:
			d = device("solenoid", 19, "Flipper enabling relay", "relay", "used", provenance(MANUAL, RUNTIME, CORE, status="validated"))
			d["aliases"].append({"namespace": "manual.self-test", "value": "16"})
			d["aliases"].append({"namespace": "manual.coil-number", "value": "14"})
			d["wiring"] = {"board": "A084-91786 control board", "driver_transistor": "Q7"}
			d["physical"] = {"part_number": "114E-00001-0011", "notes": "Relay K1 on the control board in the backbox. It gives the flipper coils their ground. It comes on when the served ball reaches the shooter lane and drops at the tilt."}
			d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		elif address == 20:
			d = device("solenoid", 20, "Unused continuous output (Q8)", "virtual", "unused", provenance(MANUAL, RUNTIME, CORE, status="validated"))
			d["physical"] = {"notes": "Coil table number 13, NOT USED: Q8 on CJ9-10, wire BLU/GRN, no part. The coil wiring sheet labels the line SUB MOTOR, a submarine motor this game does not fit, and the coil page notes that the submarine motor relay switches no coils. The ROM's coil test skips it."}
			d["spatial"] = not_applicable("no_physical_device", MANUAL, RUNTIME)
		elif address in (45, 47):
			side = "Right" if address == 45 else "Left"
			d = device("solenoid", address, f"{side} flipper duplicate", "virtual", "used", provenance(CORE, RUNTIME, status="validated"))
			d["physical"] = {"notes": f"PinMAME raises {address} together with {address + 1} from the enabled button; it carries no separate winding."}
			d["spatial"] = not_applicable("virtual", CORE)
		else:
			side = "Right" if address == 46 else "Left"
			d = device("solenoid", address, f"{side} flipper", "coil", "used", provenance(CORE, RUNTIME, MANUAL, SCRIPT, status="validated"))
			d["physical"] = {"part_number": "FL-11630", "notes": "Synthetic flipper output: PinMAME derives it from the button while the flipper relay (19) is on. " + (
				"The coil table and the coil wiring sheet put its cabinet switch on CJ6-9; the control board drawing lists the right flipper on CJ6-8." if side == "Right"
				else "The coil table and the coil wiring sheet put its cabinet switch on CJ6-8; the control board drawing lists the left flipper on CJ6-9.")}
			d["wiring"] = {"power_wire": "GRN", "power_connection": "FJ3-1/15J3-1" if side == "Right" else "FJ3-2/15J3-2", "return_wire": "BLU/VIO" if side == "Right" else "BLU/GRY",
				"return_connection": "CBJ7-3" if side == "Right" else "CBJ7-4", "nominal_voltage_v": 50, "voltage_type": "dc"}
			d["spatial"] = placer.device(d["id"], "effect")
		outputs.append(d)
	by_public = {row[0]: printed for printed, row in LAMPS.items()}
	for address in sorted(by_public):
		outputs.append(build_lamp(address, by_public[address], placer))
	return outputs


def build_lamp(address: int, printed: int, placer: Placer) -> dict:
	_, table_label, pin, scr, wire, location, label = LAMPS[printed]
	phase = ("C" if printed <= 45 else "D") if printed in BRIGHT else ("A" if printed <= 45 else "B")
	wiring = {"board": "A084-91786 control board", "driver_transistor": scr, "drive_wire": wire, "drive_connection": pin}
	if location == "unfitted":
		d = device("lamp", address, f"Unfitted lamp {printed} (phase B of {pin})", "virtual", "unused", provenance(MANUAL, RUNTIME, status="validated"))
		d["physical"] = {"notes": f"The phase B half of {pin}. The lamp table prints the pin and number {printed} without a name, the lamp wiring sheet draws the branch N/U, and the ROM's lamp test skips it."}
		d["spatial"] = not_applicable("no_physical_device", MANUAL, RUNTIME)
		return d
	photo = {"panel": (PANEL_PHOTO,)}.get(location, (INSERT_PHOTO,) if printed in (62, 63, 64) else ())
	prov = provenance(MANUAL, RUNTIME, SCRIPT, *photo, status="validated")
	alias = {"namespace": "manual.self-test", "value": "%02d" % printed}
	if location == "relay":
		first = printed if printed <= 3 else printed - 45
		if printed > 3:
			d = device("lamp", address, f"{label}, second half-wave", "relay", "used", prov)
			d["physical"] = {"notes": f"The phase B drive of the relay on {LAMPS[first][0]}: same SCR, pin and relay board, not a second load. The manual numbers it {printed}."}
			d["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		else:
			kind = "relay" if printed == 1 else "gi"
			d = device("lamp", address, label, kind, "used", prov)
			d["physical"] = {"notes": RELAY_NOTES[printed]}
			d["spatial"] = not_applicable("cabinet_or_service", MANUAL) if printed == 1 else placer.lamp(d["id"], printed)
		d["aliases"].append(alias)
		d["wiring"] = wiring
		return d
	d = device("lamp", address, label, "flasher" if printed in BRIGHT else "lamp", "used", prov)
	d["aliases"].append(alias)
	notes = [LAMP_NOTES[printed]] if printed in LAMP_NOTES else []
	if printed in BRIGHT:
		fuse, fuse_pin = BRIGHT[printed]
		notes.append(f"48 VAC bright lamp on phase {phase}, through fuse {fuse} and pin J2-{fuse_pin} of the bright light fuse board.")
		wiring.update({"nominal_voltage_v": 48, "voltage_type": "ac"})
	if printed == 42:
		d["physical"] = {"quantity": 2}
	if notes:
		d.setdefault("physical", {})["notes"] = " ".join(notes)
	d["wiring"] = wiring
	if location == "bb":
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	else:
		d["spatial"] = placer.lamp(d["id"], printed)
	return d


def excerpt(name: str, locator: str, *, derivation: str | None = None, method: str = "manual", transcribed_by: str = "curator, checked against the rendered page") -> dict:
	path = f"{EXCERPT_DIR}/{name}.md"
	image = f"{EXCERPT_DIR}/{name}.webp"
	result = {
		"id": f"excerpt.atlantis.{name}", "locator": locator, "method": method, "path": path, "reviewed": True,
		"sha256": file_sha256(ROOT / path), "transcribed_by": transcribed_by,
	}
	if derivation:
		result.update({"image": image, "image_sha256": file_sha256(ROOT / image), "image_derivation": derivation})
	return result


def crop_derivation(page: int, box: str, xref: int, size: str) -> str:
	return (f"{MANUAL_FILE} page {page}, crop box {box}, scanned page rendered at its native resolution "
		f"(embedded image xref {xref}, 5072px across 16.91in), rendered at 300 dpi, grayscale, {size} WebP quality 60")


PHOTOS = [
	(BACKGLASS_PHOTO, "image-4.jpg", "Backglass, lit: the four display windows in one row under the art"),
	(PANEL_PHOTO, "image-13.jpg", "Upper playfield and rear back panel: the three domes and the extra ball sign"),
	(UPPER_PHOTO, "image-26.jpg", "Upper playfield from above: the back panel, the wire loop's microswitch at the left and the clear ramp beside the submarine"),
	(INSERT_PHOTO, "image-27.jpg", "Upper playfield from the front: the numbers 1, 2 and 3 on the inserts before the middle targets"),
]


def photo_source(source_id: str, name: str, locator: str) -> dict:
	return {"id": source_id, "kind": "human_review", "uri": f"https://www.ipdb.org/images/106/{name}", "source_id": "106", "original_filename": name,
		"sha256": PHOTO_SHA256[name], "acquired_at": "2026-12-23T07:36:00Z", "locator": locator,
		"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors"}


def build_sources(table: dict) -> list[dict]:
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
		 "locator": "src/wpc/by6803games.c:19-24 (dispBy104) and 375-397 (Atlantis); src/wpc/by6803.c (switch, solenoid and lamp publication); src/wpc/wmssnd.c:686 (s11csIntf)",
		 "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		 "excerpts": [excerpt("pinmame-source", "by6803games.c display layout and Atlantis block, and the sound board interface")]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=106", "source_id": "106",
		 "sha256": IPDB_SHA256, "acquired_at": "2026-12-23T07:36:00Z",
		 "locator": "Retained machine page machine-106.html: identity, model 2006, production and notable features",
		 "license": "NOASSERTION", "attribution": "Internet Pinball Database",
		 "excerpts": [excerpt("ipdb-identity", "Identity fields, and what the cited photographs show")]},
		*(photo_source(*row) for row in PHOTOS),
		{"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/106/" + MANUAL_FILE, "source_id": "106",
		 "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "acquired_at": "2026-12-23T07:36:00Z",
		 "locator": "Game #2006 operations and parts manual, March 1989: PDF pages 12 (relay boards), 17-20 (rules), 43 (display modules), 78 (flippers), 86-90 (assemblies), 95 (coil page notes), 96 (switch parts), 99 (backbox boards), 105 (control board logic), 121 (cabinet wiring, coil table and location drawing), 122 (coil wiring), 123 (lamp tables and location drawing), 124 (lamp wiring) and 126 (switch matrix and location drawing)",
		 "license": "NOASSERTION", "attribution": "Midway Manufacturing Company; Internet Pinball Database",
		 "excerpts": [
			excerpt("coil-table", "PDF page 121 (printed 6-25): coil table and notes; PDF page 122 (6-26): coil wiring; PDF page 95 (5-23): coil page notes"),
			excerpt("lamp-tables", "PDF page 123 (printed 6-27): phase A and C and phase B and D lamp tables"),
			excerpt("lamp-wiring", "PDF page 124 (printed 6-28): feature lights and bright lights wiring"),
			excerpt("switch-matrix", "PDF page 126 (printed 6-30): switch matrix"),
			excerpt("switch-parts", "PDF page 96 (printed 5-24): playfield switches parts list"),
			excerpt("control-board-connectors", "PDF page 99 (printed 6-3): control board connector legends; PDF page 105 (printed 6-9): switch strobe and return pins"),
			excerpt("assemblies", "PDF pages 78 (printed 5-6) and 86-90 (5-14 to 5-18): mechanism assemblies"),
			excerpt("rules-and-relays", "PDF pages 12, 17-20 and 43 (printed 1-4, 1-9 to 1-12 and 3-7): relay boards, rules and display modules"),
			excerpt("cabinet-wiring", "PDF page 121 (printed 6-25): cabinet wiring diagram"),
			excerpt("switch-locations", "PDF page 126 (printed 6-30): switch location drawing", derivation=crop_derivation(126, "0.0789,0.0672,0.3391,0.873", 663, "1320x2640")),
			excerpt("lamp-locations", "PDF page 123 (printed 6-27): lamp location drawing", derivation=crop_derivation(123, "0.7295,0.1129,0.9819,0.8852", 648, "1281x2531")),
			excerpt("coil-locations", "PDF page 121 (printed 6-25): coil location drawing", derivation=crop_derivation(121, "0.4338,0.2625,0.6289,0.8181", 637, "990x1822")),
		 ]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": CORPUS_URI, "revision": CORPUS_REVISION, "sha256": SCRIPT_SHA256, "known_working": True,
		 "locator": "vpx-standalone-scripts: " + CORPUS_PATH + "; trough 397-399 and 617-663, keys 521-578, solenoid callbacks 594-606, switch handlers 778-1379, Lampz bindings from 5073",
		 "license": "NOASSERTION", "attribution": "Authors credited in the script and repository contributors",
		 "excerpts": [excerpt("runtime-bindings", "v2.0 solenoid, switch, G.I. and flasher bindings")]},
		{"id": TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/atlantis-1989/source/" + TABLE_FILE, "original_filename": TABLE_FILE,
		 "sha256": table["table_sha256"], "known_working": True, "acquired_at": "2026-12-23T12:00:00Z",
		 "locator": f"Version 2.0, copied from the local table library; vpxtool git:v0.33.3 extraction, canonical manifest {table['extraction_manifest_sha256']}. Playfield bounds 0,0 to {table['bounds']['right']:g},{table['bounds']['bottom']:g}. The objects used are frozen in tools/seeds/bally/atlantis-1989-spatial.json.",
		 "license": "NOASSERTION", "attribution": "Herweh and UnclePaulie",
		 "excerpts": [excerpt("vpx-table", "Object positions and the script lines that bind them", method="mixed",
		                     transcribed_by="tools/atlantis_spatial_seed.py from the vpxtool extraction; curator for the script notes, read in the embedded script")]},
		{"id": SCAN, "kind": "human_review", "uri": "external:pinmame-vpx-sources/bally/atlantis-1989/library/" + SCAN_FILE, "original_filename": SCAN_FILE,
		 "sha256": SCAN_SHA256, "acquired_at": "2026-12-23T12:00:00Z",
		 "locator": "Flat scan of a bare production playfield, printed part 31-1002-2006, from the local table resource library; read for the holes routed through the wood",
		 "license": "NOASSERTION", "attribution": "Unknown; the file carries no credit",
		 "excerpts": [excerpt("playfield-scan", "Routed holes at the G.I. bulbs, flashers, rollovers and trough", transcribed_by="curator, read on crops of the scan at each coordinate")]},
		{"id": UNDERSIDES, "kind": "human_review", "uri": "external:pinmame-review-artifacts/atlantis-1989/photos/index.json",
		 "sha256": PHOTOS_INDEX_SHA256, "acquired_at": "2026-12-24T18:00:00Z",
		 "locator": f"Nine photographs of six machines from Pinside sales advertisements, retained with manifest {PHOTOS_MANIFEST_SHA256}: four undersides and five lit playfields",
		 "license": "NOASSERTION", "attribution": "The owners who posted them on Pinside",
		 "excerpts": [excerpt("photos-undersides", "Sockets, wire colours and bulbs on the undersides; the lit strings from above", transcribed_by="separate reading passes on gridded tiles; curator for the comparison")]},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION,
		 "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-23T09:00:00Z",
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the ROM's coil, single-lamp and switch tests paired with the names, transistors and connector pins it displays, for both drivers, and scripted games covering the playfield, multiball, the popper, the drain plug and the tilt. Raw runs and scenario hashes are listed in the summary.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


def build_mechanisms() -> list[dict]:
	proven = lambda *refs: provenance(*refs, status="observed")  # noqa: E731
	return [
		{"id": "mechanism.trough", "label": "Outhole and three-ball trough", "kind": "kicker", "actuators": ["solenoid.14", "solenoid.12"], "sensors": ["switch.8", "switch.46", "switch.47", "switch.48"],
		 "behavior": "Three balls rest on 46, 47 and 48 at power-up. The ball eject (12) serves the one on 48 to the shooter lane and the others roll down. A drained ball lands on 8 and the outhole kicker (14) moves it into the trough, repeating while 8 stays closed.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.drain-plug", "label": "Drain plug between the flippers", "kind": "other", "actuators": ["solenoid.9"], "sensors": ["switch.22"],
		 "behavior": "A latching post. Each pulse of 9 moves it to its other position; 22 is closed while it is down. The ROM raises it for the popper, the loop shot, a completed drop-target bank and the multiball launch, and in the popper run it pulsed again 1.0 second later because 22 had not opened, then lowered the plug 4.3 seconds after that second pulse. After the multiball launch no lowering pulse came in the 13 seconds recorded. A recreation must toggle the post on every pulse and report 22, or the ROM keeps retrying.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.lock-ramp", "label": "Lock ramp into the submarine", "kind": "other", "actuators": ["solenoid.3", "solenoid.10"], "sensors": ["switch.37", "switch.42", "switch.43"],
		 "behavior": "The ramp rests raised. When a target sequence qualifies a lock, 10 releases it and 37 closes. A ball going up crosses 42, on which the ROM fires 3 to raise the ramp behind it, then 43, and drops into the submarine.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.submarine", "label": "Submarine lock", "kind": "kicker", "actuators": ["solenoid.18"], "sensors": ["switch.44"],
		 "behavior": "Holds up to three balls on a raised platform, with 44 under the front one. After the third lock the ROM ejects them one at a time with 18, waiting for 44 to open and close between pulses. The balls stay until multiball starts.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.popper", "label": "Popper and wire ramp", "kind": "kicker", "actuators": ["solenoid.1"], "sensors": ["switch.40"],
		 "behavior": "A ball in the popper hole closes 40. The ROM scores the lit value, fires 1 to lift the ball into the wire ramp that returns it to the right return lane, and raises the drain plug.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.saucer", "label": "Bonus multiplier saucer", "kind": "kicker", "actuators": ["solenoid.11"], "sensors": ["switch.39"],
		 "behavior": "A ball in the saucer closes 39, collects the lit multiplier or million award, and is kicked out by 11.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.drop-targets", "label": "Four-bank drop targets", "kind": "drop_target_bank", "actuators": ["solenoid.2"], "sensors": ["switch.1", "switch.2", "switch.3", "switch.4"],
		 "behavior": "The first hit starts a timer; 2 resets the whole bank when it is completed or the timer runs out. In the harness the fourth target fired 2 and raised the drain plug.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.flippers", "label": "Flippers", "kind": "other", "actuators": ["solenoid.19", "solenoid.46", "solenoid.48"], "sensors": ["switch.82", "switch.84"],
		 "behavior": "Two flippers. The relay on 19 enables them and drops at the tilt, after which a held button fires nothing.",
		 "provenance": proven(MANUAL, SCRIPT, RUNTIME)},
	]


def build_definition(seed: dict, table: dict, register: dict) -> tuple[dict, Placer]:
	placer = Placer(seed, table, register)
	inputs, outputs = build_inputs(placer), build_outputs(placer)
	for device in inputs + outputs:
		if device.get("spatial", True) is None:
			del device["spatial"]
	expected = set(seed["devices"]) | {f"printed {number}" for number in seed["printed_lamps"]}
	if placer.used != expected:
		raise ValueError(f"drawing seed and definition disagree: {sorted(expected ^ placer.used)}")
	if placer.used_table != set(table["bindings"]):
		raise ValueError(f"table seed and definition disagree: {sorted(set(table['bindings']) ^ placer.used_table)}")
	placer.measured = placer.measure()
	displays = [{
		"controller_index": index, "id": f"display.{index + 1}", "kind": "segment", "label": label,
		"physical_location": "cabinet_or_service", "provenance": provenance(CORE, RUNTIME, MANUAL, BACKGLASS_PHOTO, status="validated"),
		"segment_start": start, "spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "width": width,
	} for index, (label, start, width) in enumerate(DISPLAYS)]
	drivers = [
		{"id": "atlantis", "description": "Atlantis (rev. 3)", "year": "1989", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical"},
		{"id": "atlantist", "clone_of": "atlantis", "description": "Atlantis (rev. 3 Tournament MOD v3931)", "year": "2026", "manufacturer": "Bally / slochar", "flags": 0,
		 "physical_compatibility": "identical",
		 "variant_notes": "slochar's tournament rules in two replacement CPU ROMs, with the original sound ROMs. It runs on the unmodified machine. Its coil test, and its switch test for 25-48, show the same names and addresses as rev. 3."},
	]
	definition = {
		"conflicts": [],
		"controller": {"inversion_applied_by_emulator": True, "platform": "pinmame.by6803"},
		"coverage": {
			"dimensions": {
				"address_enumeration": "validated", "catalog_identity": "validated", "display_inventory": "validated", "mechanisms": "observed",
				"physical_wiring": "validated", "recreation_knowledge": "observed", "semantic_naming": "validated",
				"spatial_placement": "observed", "variant_coverage": "validated",
			},
			"missing": ["spatial_placement"],
			"status": "partial",
		},
		"displays": displays,
		"drivers": drivers,
		"format": "pinmame-machine-definition",
		"inputs": inputs,
		"knowledge": {"path": "knowledge/bally/atlantis-1989.md", "status": "partial"},
		"machine": {
			"id": MACHINE_ID, "ipdb_id": 106, "kind": "physical_pinball", "manufacturer": "Bally", "model_number": "2006",
			"name": "Atlantis", "opdb_id": "GrNlV-MDydr", "year": 1989,
		},
		"mechanisms": build_mechanisms(),
		"outputs": outputs,
		"relationships": [
			{"id": "relationship.relay-gates-right-flipper", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.46", "provenance": provenance(MANUAL, RUNTIME, status="observed")},
			{"id": "relationship.relay-gates-left-flipper", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.48", "provenance": provenance(MANUAL, RUNTIME, status="observed")},
		],
		"schema_version": 2,
		"sources": build_sources(table),
	}
	return definition, placer


def render_json(document: dict) -> bytes:
	return (json.dumps(document, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def control_residuals(seed: dict) -> dict:
	"""Largest difference between the drawings' normalized positions of the parts all three draw."""
	pages = seed["pages"]
	result = {}
	for name in next(iter(pages.values()))["controls"]:
		points = [normalize(page["frame"], *page["controls"][name]) for page in pages.values()]
		result[name] = [round(max(p[axis] for p in points) - min(p[axis] for p in points), 4) for axis in (0, 1)]
	return result


def build_report(definition: dict, definition_bytes: bytes, seed: dict, table: dict, placer: Placer) -> dict:
	statuses: dict[str, int] = {}
	reasons: dict[str, int] = {}
	order = lambda i: (i.split(".")[0], int(i.split(".")[1]))  # noqa: E731
	unvalidated: dict[str, list[str]] = {}
	origin = lambda i: "from the table" if i in table["bindings"] else "from the photographs" if i in PHOTO_POINTS else "from the drawing"  # noqa: E731
	for d in definition["inputs"] + definition["outputs"]:
		spatial = d.get("spatial")
		if spatial is None:
			unvalidated.setdefault("no position", []).append(d["id"])
		elif spatial["status"] == "not_applicable":
			reasons[spatial["reason"]] = reasons.get(spatial["reason"], 0) + 1
		else:
			for placement in spatial["placements"]:
				status = placement["provenance"]["status"]
				statuses[status] = statuses.get(status, 0) + 1
				if status != "validated" and d["id"] not in unvalidated.setdefault(origin(d["id"]), []):
					unvalidated[origin(d["id"])].append(d["id"])
	open_devices = {i for ids in unvalidated.values() for i in ids}
	disclosures = [
		{"class": f"{mark}: {MARK_MEANING[mark]} ({MARK_STATUS[mark]})", "devices": sorted(set(placer.marks[mark]), key=order)}
		for mark in MARK_MEANING if mark in placer.marks
	] + [
		{"class": "table light under an insert, with no socket read on two photographs", "devices": sorted((i for i, names in placer.table["bindings"].items() if i.startswith("lamp.") and i != "lamp.78" and all(is_insert_light(n) for n in names) and i in open_devices), key=order)},
		{"class": "insert or slot whose socket, contact or coil two underside photographs show within the register's limit; the coordinate stays the table's or the drawing's", "devices": sorted({i.removeprefix("placement.").rpartition(".")[0] for i in placer.confirmed}, key=order)},
		{"class": "coil seen on two underside photographs, well below the board, so shifted by the camera's angle", "devices": sorted(PHOTO_POINTS)},
		{"class": "back-panel lamp just behind the playfield's rear edge, y clamped to 0 where the object lies outside", "devices": ["lamp.45", "lamp.62", "lamp.77"]},
		{"class": "middle of the lit back-panel sign, not a measured socket", "devices": ["lamp.85"]},
		{"class": "table light at the drain post it lights, not a measured socket", "devices": ["lamp.78"]},
		{"class": "drain post: the coil sits below it on the same axis, the switch beside it", "devices": ["solenoid.9", "switch.22"]},
		{"class": "flipper pivot; the coil sits beside it", "devices": ["solenoid.46", "solenoid.48"]},
		{"class": "middle of the four drop targets", "devices": ["solenoid.2"]},
	]
	for item in disclosures:
		item["devices"] = [i for i in item["devices"] if i not in unvalidated.get("no position", [])]
	return {
		"control_residuals": control_residuals(seed),
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"missing": definition["coverage"]["missing"], "status": definition["coverage"]["status"]},
		"definition_sha256": hashlib.sha256(definition_bytes).hexdigest(),
		"drawing_check": {
			"limit": CHECK_LIMIT, "compared": len(placer.checks), "largest_offset": max(c["offset"] for c in placer.checks),
			"median_offset": sorted(c["offset"] for c in placer.checks)[len(placer.checks) // 2], "placements": placer.checks,
		},
		"photo_register": placer.measured,
		"drawings": {name: {key: page[key] for key in ("pdf_page", "printed_page", "image_size", "image_sha256", "crop", "frame")} for name, page in seed["pages"].items()},
		"format": "pinmame-spatial-blockers",
		"machine_id": MACHINE_ID,
		"not_applicable_counts": dict(sorted(reasons.items())),
		"placement_status_counts": dict(sorted(statuses.items())),
		"projection_disclosures": [item for item in disclosures if item["devices"]],
		"promotion_decision": "Not promotable. " + ("Some devices have no position, and not every other position is confirmed." if "no position" in unvalidated else "Every device has a position, but not every position is confirmed.") + " Photographs of two undersides confirm most insert sockets, the slingshot coils and three of their contacts, and thirteen G.I. sockets; colours on four undersides correct five pairs of red and white bulbs. The remaining G.I. bulbs lie under the wiring harness, a bracket or the drop-target plate in every photograph found, or their wires cannot be followed. The bumper caps stay lit in photographs of either string, so it apparently has bulbs on a circuit that no source names, and the slingshot bulbs' string is unsettled. The coils and switches that hang well below the board need a fit that knows their depth. An underside photographed with the harness lifted and the drop-target bank removed, or an owner's continuity check of the G.I. sockets against the two relay boards, would settle the G.I. circuits.",
		"source_hashes": {
			"drawing_seed_sha256": file_sha256(DRAWING_SEED), "extraction_manifest_sha256": table["extraction_manifest_sha256"], "manual_sha256": MANUAL_SHA256,
			"photographs_manifest_sha256": PHOTOS_MANIFEST_SHA256, "photo_register_seed_sha256": file_sha256(REGISTER_SEED), "playfield_scan_sha256": SCAN_SHA256, "table_seed_sha256": file_sha256(TABLE_SEED), "vpx_table_sha256": table["table_sha256"],
		},
		"transformation": f"Table objects: {table['transformation']}. " "Each location drawing is read in the pixels of the page's own embedded scan. The four corners of the outer board outline make the frame (the lower corners extend the side edges to the bottom edge, which the drawing notches). x is the distance from the left edge over the width at the point's height, y the distance from the top edge over the height at the point's x, rounded to three places.",
		"unvalidated_devices": {key: sorted(ids, key=order) for key, ids in sorted(unvalidated.items())},
		"version": 1,
	}


def render_report_md(report: dict) -> bytes:
	check = report["drawing_check"]
	lines = [
		"# Atlantis spatial blockers", "",
		f"Machine `{MACHINE_ID}`, coverage `{report['coverage']['status']}`, missing {', '.join('`' + m + '`' for m in report['coverage']['missing'])}.", "",
		f"Coordinates come from the retained v2.0 table (SHA-256 `{report['source_hashes']['vpx_table_sha256']}`), whose objects are frozen in `tools/seeds/bally/atlantis-1989-spatial.json` (SHA-256 `{report['source_hashes']['table_seed_sha256']}`) and listed in `{EXCERPT_DIR}/vpx-table.md`. Parts it does not model come from the manual's location drawings.", "",
		f"The drawings also check the table. They were measured before the table was available. The manual is SHA-256 `{report['source_hashes']['manual_sha256']}`; the measured pixels are frozen in `tools/seeds/bally/atlantis-1989-drawing.json` (SHA-256 `{report['source_hashes']['drawing_seed_sha256']}`) and the crops are in `{EXCERPT_DIR}/` (`switch-locations`, `lamp-locations`, `coil-locations`).", "",
		"## Transformation", "", report["transformation"], "",
		"| Drawing | PDF page | Scan size | Top left | Top right | Bottom left | Bottom right |", "|---|---|---|---|---|---|---|",
	]
	for name, page in report["drawings"].items():
		corners = " | ".join(f"{page['frame'][k][0]}, {page['frame'][k][1]}" for k in ("top_left", "top_right", "bottom_left", "bottom_right"))
		lines.append(f"| {name} | {page['pdf_page']} ({page['printed_page']}) | {page['image_size'][0]} x {page['image_size'][1]} | {corners} |")
	lines += ["", "The three drawings are separate tracings of one playfield. Parts that all three show agree this closely after normalization:", "", "| Part | Largest x difference | Largest y difference |", "|---|---|---|"]
	lines += [f"| {name} | {x} | {y} |" for name, (x, y) in report["control_residuals"].items()]
	lines += [
		"", "## Photographs", "",
		f"Photographs of two undersides are fitted to the bare playfield scan over holes, slot ends and board corners that both show. The reads, taken without the table's coordinates, are in `tools/seeds/bally/atlantis-1989-photo-register.json` (SHA-256 `{report['source_hashes']['photo_register_seed_sha256']}`); the photographs are described in `{EXCERPT_DIR}/photos-undersides.md`. A placement is `validated` when both photographs and its coordinate agree within {report['photo_register']['limit']} and the controls surround it. The coordinate itself stays the table's or the drawing's.", "",
		"| Page | Controls | Largest residual | Largest leave-one-out error |", "|---|---|---|---|",
		*(f"| {name} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for name, page in report["photo_register"]["pages"].items() if page["controls"]), "",
		"| Placement | Photograph x | Photograph y | Offsets: second photograph, coordinate used |", "|---|---|---|---|",
		*(f"| {name.removeprefix('placement.')} | {item['x']} | {item['y']} | {', '.join(str(check['offset']) for check in item['checks'])} |" for name, item in report["photo_register"]["positions"].items()),
		"", "## Drawing check", "",
		f"A table placement is `validated` when the drawing marks the same part, by a symbol, slot, insert or leader, within {check['limit']} normalized. An insert or post light is the exception: the drawing confirms which insert or post is lit, not where the socket is, so it stays `observed` unless the photographs confirm it. The drawn position is taken through the board outline alone, so no table coordinate enters it. {check['compared']} placements were compared; all agree, with a median offset of {check['median_offset']} and a largest of {check['largest_offset']}. Switch 32 is left out: the drawing's slot for it is not on the production playfield, as its device note explains.", "",
		"A number without a leader, or an insert shared by two bulbs, checks nothing.", "",
		"Placements: " + ", ".join(f"{v} {k}" for k, v in report["placement_status_counts"].items()) + ". Not applicable: " + ", ".join(f"{k} {v}" for k, v in report["not_applicable_counts"].items()) + ".",
		"", "## Projections and drawing marks", "",
	]
	lines += [f"- {item['class']}: {', '.join('`' + d + '`' for d in item['devices'])}" for item in report["projection_disclosures"]]
	lines += ["", "## Placements not validated", ""]
	lines += [f"- {key[0].upper()}{key[1:]}: {', '.join('`' + d + '`' for d in ids)}" for key, ids in report["unvalidated_devices"].items()]
	lines += ["", "## Decision", "", report["promotion_decision"], ""]
	return "\n".join(lines).encode("utf-8")


def artifacts() -> dict[Path, bytes]:
	seed = json.loads(DRAWING_SEED.read_text(encoding="utf-8"))
	if seed["manual_sha256"] != MANUAL_SHA256:
		raise ValueError("drawing seed belongs to a different manual")
	table = json.loads(TABLE_SEED.read_text(encoding="utf-8"))
	register = json.loads(REGISTER_SEED.read_text(encoding="utf-8"))
	definition, placer = build_definition(seed, table, register)
	definition_bytes = render_json(definition)
	report = build_report(definition, definition_bytes, seed, table, placer)
	return {PARTIAL_PATH: definition_bytes, KNOWLEDGE_PATH: KNOWLEDGE_SEED.read_bytes(), REPORT_JSON: render_json(report), REPORT_MD: render_report_md(report)}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true", help="refuse drift and write nothing")
	args = parser.parse_args()
	if AUTHOR_READY_PATH.exists():
		raise SystemExit("Refusing to run: an author-ready Atlantis definition exists")
	outputs = artifacts()
	if args.check:
		drift = [path for path, data in outputs.items() if not path.is_file() or path.read_bytes() != data]
		if drift:
			raise SystemExit("Atlantis artifact drift: " + ", ".join(p.relative_to(ROOT).as_posix() for p in drift))
		print("Atlantis artifacts are current")
		return 0
	for path, data in outputs.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

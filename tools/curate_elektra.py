#!/usr/bin/env python3
"""Deterministic curator for Bally Elektra (1981).

Regenerates the Elektra definition, its knowledge note and its spatial report from the tables below
and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected.

    python tools/curate_elektra.py            # write the artifacts
    python tools/curate_elektra.py --check    # refuse drift, write nothing

Authority follows the runbook: the game #1248 manual and its schematic sheets for construction and
wiring, the ROM's own solenoid and switch tests (pinned LibPinMAME harness, summarised in
``evidence/runtime/by35/elektra-1981-harness.json``) for the printed-to-public pairing, the
known-working v2.0.7 script for runtime bindings, pinned PinMAME for topology, and photographs of the
boards of several machines for positions. The positions stand in the spatial seed; every one is checked
here against the photo register, the cameras of the raised and lower parts, the manual's Figure V and
the lights that the v2.0.7 table binds to the lamp numbers. ``tests/test_elektra.py`` rechecks the
runtime summaries and the pictures against the retained evidence when it is present.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import bally_board_register  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

MACHINE_ID = "bally.elektra.1981"
GAME = "elektra-1981"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "elektra-1981.json"
KNOWLEDGE_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-knowledge.md"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "elektra-1981.md"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-spatial.json"
REGISTER_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-photo-register.json"
CAMERA_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-cameras.json"
PHOTO_SOURCES = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-sources.json"
AUX_SCAN_SEED = "tools/seeds/bally/elektra-1981-auxiliary-lamp-scan.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "elektra-1981.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "elektra-1981.md"
RUNTIME_SUMMARY = "evidence/runtime/by35/elektra-1981-harness.json"
TILT_SUMMARY = "evidence/runtime/by35/elektra-1981-lower-tilt.json"
EXCERPT_DIR = "evidence/excerpts/bally.elektra.1981"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"
CORPUS_PATH = "Elektra (Bally 1981) w VR Room v2.0.7/Elektra (Bally 1981) w VR Room v2.0.7.vbs"
CORPUS_URI = f"https://github.com/jsm174/vpx-standalone-scripts/blob/{CORPUS_REVISION}/{quote(CORPUS_PATH, safe='/')}"
MANUAL_FILE = "Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf"
TABLE_FILE = "Elektra (Bally 1981) w VR Room v2.0.7.vpx"
TABLE_SHA256 = "afb592403488be0dd5ba6bfdd14f382885d86ed19180d54f704343c64a4a0677"
TABLE_MANIFEST = "2da28d71c5ca6a859cb5e786df49bb0cfc868f5090d6dd1a62725b2dd90723f9"
EXTRACTION_FILES = 2568
EXTRACTION_BYTES = 152438183
OLD_TABLE_SCRIPT_SHA256 = "6e8f5abfd48ccfc09c5d546dec65dc4774f7e6759f97c03ec0d4fbc66a0d7647"
MANUAL_SHA256 = "ae0fea456560acc9147b6f056aa82a13a76b6ab4f752f03c32ef318adc34fd5a"
PHOTO_MANIFEST = "63a4213d63a1f585f5af61e0ca7a174b206506f2456f151ac292164bda5f5f1a"
READS_MANIFEST = "f24b5e0f084aed2ca744c61f50080ecfc7bcb69227afb134e2080d283a318272"
SECOND_READS_MANIFEST = "53efea2b7864c87407b82b4495910f97ffa8e44af2a13ab567cb1e9f93679a4d"

CORE = "pinmame.core.46e1a01a0f73"
IPDB = "ipdb.778"
MANUAL = "manual.bally.elektra.1981"
SCRIPT = "vpx-script.d418424c6fd27be3"
TABLE_SCRIPT = "vpx-script.elektra.2020"
TABLE = "vpx-table.elektra.2-0-7"
RUNTIME = "runtime.elektra.harness"
TILT_RUNTIME = "runtime.elektra.lower-tilt"
PROFILE = "controller-profile.pinmame-by35"
AUX_SCAN = "rom-static.elektra.auxiliary-lamp-loop"

# Photographs that settle a device's fitment or construction, beside those that place it.
SWITCH_PHOTOS = {**{n: ("photo.elektra.underside-d",) for n in (21, 22, 23, 29, 30)}, 31: ("photo.elektra.underside-d", "photo.elektra.lamps-lit-o-1"), 1: ("photo.elektra.outhole-underside-b", "photo.elektra.outhole-underside-n"), 2: ("photo.elektra.outhole-underside-b", "photo.elektra.outhole-underside-n", "photo.elektra.front-end-l")}
SOLENOID_PHOTOS = {7: ("photo.elektra.front-end-l", "photo.elektra.outhole-underside-b")}
LAMP_PHOTOS = {**{n: ("photo.elektra.underside-d",) for n in (68, 69, 84, 85, 100, 101)}, 59: ("photo.elektra.front-end-l-credit-lamp", "photo.elektra.front-end-l")}
A9_PHOTOS = ("photo.elektra.aux-lamp-driver-a9-1", "photo.elektra.aux-lamp-driver-a9-2")
A15_PHOTOS = ("photo.elektra.solenoid-expander-a15-with-load-bulb", "photo.elektra.solenoid-expander-a15-d")

# ---------------------------------------------------------------------------------------------
# Switch matrix. Public = 8 * column + row + 1 (columns ST0-ST5, rows I0-I7).
# The playfield sheet (W-1192-33) wires ST0-ST4 on A4J2-1..5 and ST5 on A4J4-8, returns I0-I7 on
# A4J2-8..15; the cabinet sheet (W-1186-16) carries ST0/ST1 on A4J3-2/3 and I0-I7 on A4J3-9..16.
PF_STROBES = {0: ("51", "A4J2-1"), 1: ("70", "A4J2-2"), 2: ("93", "A4J2-3"), 3: ("53", "A4J2-4"), 4: ("31", "A4J2-5"), 5: ("72", "A4J4-8")}
PF_RETURNS = {0: ("54", "A4J2-8"), 1: ("63", "A4J2-9"), 2: ("57", "A4J2-10"), 3: ("78", "A4J2-11"), 4: ("60", "A4J2-12"), 5: ("56", "A4J2-13"), 6: ("65", "A4J2-14"), 7: ("52", "A4J2-15")}
CAB_STROBES = {0: ("13", "A4J3-2"), 1: ("14", "A4J3-3")}
CAB_RETURNS = {0: ("15", "A4J3-9"), 1: ("65", "A4J3-10"), 2: ("20", "A4J3-11"), 3: ("21", "A4J3-12"), 4: ("23", "A4J3-13"), 5: ("25", "A4J3-14"), 6: ("27", "A4J3-15"), 7: ("30", "A4J3-16")}

CABINET_WIRED = {5, 6, 9, 10, 11, 15, 16}
SWITCH_ROLES = {1: "internal.trough", 5: "flipper.lower.left.button", 6: "cabinet.credit-button", **{n: "cabinet.coin-door" for n in (9, 10, 11)}, 15: "cabinet.tilt", 16: "cabinet.slam-tilt"}

# Figure V and both tables have the lower level's right side the other way round.
RIGHT_TARGETS = ("Figure V prints 29 at the front and 31 at the rear there, and both tables follow it. On two real machines the return "
	"wire at the front target is brown with white bands (65), which is the return of 31, as the arrow inserts, printed 4 at the rear to 6 at the front, ask for.")

# public -> (manual label, quantity, contacts on the playfield, note)
SWITCHES = {
	1: ("Outhole", None, 1, "The long leaf switch below the board whose white button stands at the low end of the ball trough, the slanted cut-out in the bare front wood. The placement is that end of the trough."),
	2: ("Left and right of outhole", 2, 2, "Two leaf switches on this one address, left and right of the outhole. Placement 1 is the left one, screwed on top of the bare front wood and worked by a wire that pivots in the metal ball rail; it is the middle between its two screw holes. Placement 2 is the wire bow that stands in the cut-out of the ball trough and works the second switch, which is under the board. The known-working script reports the ball that waits at its BallRelease kicker on 2."),
	3: ("Right saucer", None, 1, None),
	4: ("Top saucer", None, 1, None),
	5: ("Left flipper button", None, 0, "A separate contact on the left flipper button, wired from ST0 (A4J3-2) to I4 (A4J3-13) as LEFT FLIPPER BUTTON SWITCH on the cabinet sheet; it is not the flipper power contact. The rules use it to rotate the flashing left blue target. PinMAME does not copy the synthetic flipper column into the matrix, so a consumer must assert 5 together with 84; the known-working script does."),
	6: ("Credit button", None, 0, "Cabinet sheet CREDIT RESET, ST0 to I5 through CR4."),
	7: ("2X bonus target (lower level)", None, 1, None),
	8: ("Saucer (lower level)", None, 1, "The lower level's own ball rests here between lower-level plays; both scripts start with 8 closed."),
	9: ("Coin III (right)", None, 0, None),
	10: ("Coin I (left)", None, 0, None),
	11: ("Coin II (middle)", None, 0, None),
	12: ("Shooter lane rollover", None, 1, None),
	13: ("Right outlane", None, 1, None),
	14: ("Left outlane", None, 1, None),
	15: ("Tilt", 3, 1, "The manual prints TILT (3) and names three normally open tilts on page 5: a panel tilt on the bottom of the playfield panel, a plumb bob on the left side of the cabinet near the front door, and a ball tilt above the plumb bob. The placement is the panel tilt, the foot of its bracket under the front right of the playfield; the other two stand in the cabinet and have no position on the playfield. The playfield sheet draws the panel contact at ST1/I6, from A4J2-2 (wire 70) to A4J2-14 (wire 65); the structured wiring gives the cabinet pair; the cabinet sheet feeds TILT PLUMB BOB and TILT ROLL CAGE together from ST1 through CR10, with C1 .05 across the pair. Figure V draws one 15 callout in its cabinet group and a second at the lower right below the playfield."),
	16: ("Slam", 2, 0, "The cabinet sheet draws two SLAM contacts on ST1/I7, through CR12 and CR11."),
	17: ("Flippers E.O.S. (lower level)", 2, 2, "A matrix input, unlike the main flippers' N.C. E.O.S. contacts, which the playfield sheet draws across one winding of each main coil. The playfield sheet draws one matrix cell, and Figure V draws a 17 callout at each lower-level flipper. The two contacts are placed at the shafts of the lower-level flippers, left and right, whose mechanisms work them."),
	18: ("1st inline drop target", None, 1, None),
	19: ("2nd inline drop target", None, 1, None),
	20: ("Inline back target", None, 1, "The captive-ball target behind the two in-line drop targets."),
	21: ("#1 top target & lower level #1 target", 2, 2, "One contact on the raised rear board (placement 1) and one on the lower level (2) share the address."),
	22: ("#2 top target & lower level #2 target", 2, 2, "One contact on the raised rear board (placement 1) and one on the lower level (2) share the address."),
	23: ("#3 top target & lower level #3 target", 2, 2, "One contact on the raised rear board (placement 1) and one on the lower level (2) share the address."),
	24: ("Special rollover button", None, 1, None),
	25: ("Right spinner & lower level right R.O. button", 2, 2, "The right spinner (placement 1) and the lower level's right rollover button (2) share the address."),
	26: ("Left spinner & lower level left R.O. button", 2, 2, "The left spinner (placement 1) and the lower level's left rollover button (2) share the address. Spinner assembly ASE-2250-101 (panel parts list). The known-working v2.0.7 script pulses 25 from its left spinner as well as from its right one, a defect of that table; the switch table, Figure V and the older 2020 script put the left spinner on 26."),
	27: ("Top right 3 R.O. buttons", 3, 3, None),
	28: ("Top left 3 R.O. buttons", 3, 3, None),
	29: ("Middle #1 target (L) & lower level #4 target", 2, 2, "One middle target of the main playfield (placement 1) and one lower-level target (2) share the address. The lower one is the rear target of the right side. " + RIGHT_TARGETS),
	30: ("Middle #2 target & lower level #5 target", 2, 2, "One middle target of the main playfield (placement 1) and one lower-level target (2) share the address."),
	31: ("Middle #3 target (R) & lower level #6 target", 2, 2, "One middle target of the main playfield (placement 1) and one lower-level target (2) share the address. The lower one is the front target of the right side. " + RIGHT_TARGETS),
	32: ("10 point rebound", 2, 2, "Two rebound contacts on one address, behind rubbers of the raised rear board. Each placement is the hole that its switch works through. The older 2020 table's SW32_Slingshot sub pulses switch 23 instead of 32, a defect of that table; the known-working script pulses 32 from both rubbers."),
	33: ("Left side #1 target (bottom)", None, 1, None),
	34: ("Left side #2 target", None, 1, None),
	35: ("Left side #3 target", None, 1, None),
	36: ("Left side #4 target", None, 1, None),
	37: ("Left side #5 target (top)", None, 1, None),
	38: ("Top shooter lane R.O. button", 2, 2, None),
	39: ("Right slingshot", 2, 2, "Two leaf switches behind the rubber, on either side of the kicker arm; each placement is the slot of one."),
	40: ("Left slingshot", 2, 2, "Two leaf switches behind the rubber, on either side of the kicker arm; each placement is the slot of one."),
}

# Panel parts list (PDF page 14): part or assembly number per switch whose parts it settles.
SWITCH_PARTS = {
	**{n: ("part_number", "ASE-2911-83") for n in (33, 34, 35, 36, 37)},
	7: ("part_number", "ASE-2911-85"),
	20: ("part_number", "ASE-2911-87"),
	18: ("assembly_part_number", "ASE-2993-20"),
	19: ("assembly_part_number", "ASE-2993-20"),
	3: ("assembly_part_number", "ASE-428-49"),
	4: ("assembly_part_number", "ASE-428-41"),
	8: ("assembly_part_number", "ASE-1566-27"),
}
# Shared addresses whose contacts are different parts: stated in the note, not as one part number.
SWITCH_PART_NOTES = {
	**{n: "On the panel parts list the top-panel target is a green target switch (ASE-2911-85) and the lower-level one an amber target switch (ASE-2911-86)." for n in (21, 22, 23)},
	**{n: "On the panel parts list the middle target is a red target switch (ASE-2911-82) and the lower-level one an amber target switch (ASE-2911-86)." for n in (29, 30, 31)},
	25: "Spinner assembly ASE-2250-101 (panel parts list).",
	**{n: "The five left targets stand in one long slot and divide it evenly. The placement is this target's share of the slot, whose ends are measured on bare boards; Figure V draws the target within .016 of it." for n in (33, 34, 35, 36, 37)},
}
SWITCH_PART_NOTES[22] += " The upper placement is the target that Figure V draws, within .012 of the middle of the long slot that the three upper targets share, which photographs of three bare boards give."
SWITCH_PART_NOTES[37] += " The photographs of assembled playfields agree, but with other lenses and reads they put this target up to .025 away, so the placement does not rest on them."

DIPS = {
	6: "Inline drop target advance of top 4-5-6 arrows",
	7: "Center red targets advance left blue target lights",
	8: "Left blue target light advance (1-3-5 or 1-2-3-4-5)",
	14: "Elektra units needed for the lower level (6 or 10)",
	15: "Lower outhole kicker while Elektra time remains (with S24)",
	16: "Game end when Elektra time expires",
	21: "50 or 60 Hz",
	22: "Middle red target light memory",
	23: "Special rollover button light memory",
	24: "Elektra time and special memory (with S15)",
	25: "Maximum credits bit 1",
	26: "Maximum credits bit 2",
	27: "Credit display",
	28: "Match feature",
	29: "Replays per game",
	30: "Game-over attract voice",
	31: "Balls per game bit 1",
	32: "Balls per game bit 2",
}

# What the manual's page 12 says each game option does, ON then OFF; the coin and credit tables stay in the excerpt.
DIP_NOTES = {
	6: "ON: after the 1-2-3 top targets are made, hitting the in-line target lights the 4, 5 or 6 arrows. OFF: it does not.",
	7: "ON: making the three middle red targets three times lights one or two left targets. OFF: it lights none.",
	8: "ON: the first flashing blue target lights the next two. OFF: the next one only.",
	14: "ON: 6 Elektra units start the lower level on the next drain. OFF: 10 units.",
	15: "ON: the lower outhole kicker serves the ball until all Elektra time has run out. OFF: it does not kick again; S24 decides what happens to the time left.",
	16: "ON: when Elektra time runs out, play goes on until the ball drains. OFF: play stops.",
	21: "ON: 60 Hz. OFF: 50 Hz.",
	22: "ON: a lit middle red target comes on again for the next ball. OFF: it does not.",
	23: "ON: the flashing special button comes on again for the next ball. OFF: it does not.",
	24: "With S15 OFF, ON keeps the Elektra time that is left for the next ball and OFF drops it.",
	27: "ON: credits are displayed. OFF: they are not.",
	28: "ON: match feature. OFF: none.",
	29: "ON: all replays earned are collected. OFF: one replay per player and game.",
	30: "ON: the voice says \"Prepare For The Gamma Dimension\" at game over. OFF: no voice.",
	31: "With S32: 3 balls OFF/OFF, 5 balls S31 ON, 4 balls S32 ON, 2 balls both ON.",
	32: "With S31: 3 balls OFF/OFF, 5 balls S31 ON, 4 balls S32 ON, 2 balls both ON.",
}

# public -> (label, printed test number, part, kind, wiring, role of a cabinet part, note)
SOLENOIDS = {
	6: ("Knocker", "01", "AR-26-1200", "coil", {"drive_wire": "85", "drive_connection": "A3J2-5", "power_wire": "40", "power_connection": "A2J2-4"}, "cabinet.knocker", "Cabinet sheet KNOCKER, +43 VDC wire 40 from A2J2-4."),
	10: ("Top saucer", "02", "AO-27-1300", "coil", {"drive_wire": "78", "drive_connection": "A3J5-11"}, None, "Placed at the hole of the saucer that it empties."),
	11: ("Right saucer", "03", "AO-27-1300", "coil", {"drive_wire": "71", "drive_connection": "A3J5-9"}, None, "Placed at the hole of the saucer that it empties."),
	8: ("Left slingshot", "04", "AO-26-1200", "coil", {"drive_wire": "85", "drive_connection": "A3J5-10"}, None, "The placement is the kicker arm's place, the middle between the slots of the two slingshot switches. The playfield sheet takes wire 85 to the top of this coil, not its bottom, unlike every other coil in the group."),
	9: ("Right slingshot", "05", "AO-26-1200", "coil", {"drive_wire": "80", "drive_connection": "A3J5-12"}, None, "The placement is the kicker arm's place, the middle between the slots of the two slingshot switches."),
	12: ("Inline drop target reset", "06", "NO-26-1900", "coil", {"drive_wire": "74", "drive_connection": "A3J5-15"}, None, "One reset coil for both in-line targets; the placement is the middle between the openings of the two targets, not a measured coil position."),
	7: ("Outhole kicker", "07", "AO-27-1300", "coil", {"drive_wire": "95", "drive_connection": "A3J1-5"}, None, "The coil lies on top of the bare front wood under the apron, to the right of the ball trough, and swings a white plastic arm that meets the ball at the low end of the trough, which is the placement. Figure V draws solenoid 07 at the lower right of the outhole area. The parts list gives one part number for the upper and lower playfield outhole kickers."),
	13: ("Lower level saucer", "08", "AO-27-1300", "coil", {"drive_wire": "67", "drive_connection": "A3J5-13"}, None, "Placed at the hole of the saucer that it empties. Fires once when the lower level starts and serves the lower ball (one pulse in both lower-level harness runs)."),
	17: ("Right outlane gate", "09", "GA-34-4000", "coil", {"drive_wire": "81", "drive_connection": "A3J5-7"}, None, "Opens when the middle red targets are made (gameplay: switch 31 fired 17). The placement is the hole of the gate's shaft in the wood of the right ball return; the known-working table turns its OutGate about the same point."),
	18: ("Coin lockout door", "10", "FO-36-7000", "coil", {"drive_wire": "36", "drive_connection": "A3J2-8", "power_wire": "40", "power_connection": "A2J2-4"}, "cabinet.coin-door", "Cabinet sheet COIN LOCK OUT coil L1 with CR1. The known-working v2.0.7 table binds output 18 to its backglass lights (SolBGGI); that is a visual proxy of the table, not this machine's wiring."),
	19: ("K1 relay (flipper enable)", "11", None, "relay", {"driver_transistor": "Q15", "control_connection": "A3J4-8", "power_connection": "A3J3-5", "nominal_voltage_v": 43, "voltage_type": "dc"}, "cabinet.relay", "K1 FLIPPER ENABLE RLY on the solenoid driver A3 (W-1183-37c): PB6, FLIPPER DISABLE CONT. 1 on A3J4-8, drives it through U4 and Q15 from the 43 VDC line on A3J3-5. Its LEFT and RIGHT FLIPPER SW. contacts join the cabinet flipper buttons (A3J2-2, A3J2-1) to the flipper coil lines (A3J1-8, A3J1-9). The 2020 table binds it to vpmNudge.SolGameOn."),
}
UNUSED_SOLENOIDS = (1, 2, 3, 4, 5, 14, 15)
# Panel parts list (PDF page 14): the assembly each coil belongs to.
# A3 solenoid driver W-1183-37c (PDF page 49): the transistor behind each fitted coil. Decoder output
# n (public n + 1) and continuous lines PB4 (public 17) and PB5 (public 18).
A3_DRIVERS = {6: "Q3", 7: "Q4", 8: "Q8", 9: "Q13", 10: "Q14", 11: "Q9", 12: "Q10", 13: "Q12", 17: "Q17", 18: "Q19"}
SOLENOID_ASSEMBLIES = {10: "ASE-428-41", 11: "ASE-428-49", 13: "ASE-1566-27", 8: "ASE-2593-9", 9: "ASE-2593-9"}

# Main lamp driver A5: public -> (connector pin, wire, printed label, location)
# location: pf (playfield, top panel or lower panel), bb (backbox).
A5_LAMPS = {
	1: ("A5J1-18", "58", "1K BONUS", "pf"), 2: ("A5J1-19", "60", "5K BONUS", "pf"), 3: ("A5J1-17", "57", "9K BONUS", "pf"),
	4: ("A5J1-23", "12", "#1 TOP TARGET", "pf"), 5: ("A5J1-14", "67", "#4 TOP TARGET ARROW", "pf"),
	6: ("A5J1-15", "13", "#1 BLUE TARGET (BOTTOM)", "pf"), 7: ("A5J1-16", "15", "#1 MIDDLE LEFT TARGET", "pf"),
	8: ("A5J1-28", "78", "RIGHT SPINNER ARROW", "pf"), 9: ("A5J1-24", "50", "A ELEKTRA (BACK BOX)", "bb"),
	10: ("A5J1-25", "75", "2X BONUS", "pf"), 11: ("A5J2-21", "47", "SHOOT AGAIN", "bb"),
	12: ("A5J1-27", "53", "RIGHT OUTLANE SPECIAL", "pf"), 13: ("A5J2-22", "62", "BALL IN PLAY", "bb"),
	14: ("A5J2-16", "34", "#1 TOP R.O. BUTTON (LEFT LANE)", "pf"), 15: ("A5J2-14", "12", "#5 TOP R.O. BUTTON", "pf"),
	17: ("A5J1-1", "41", "2K BONUS", "pf"), 18: ("A5J1-9", "43", "6K BONUS", "pf"), 19: ("A5J1-8", "51", "10K BONUS", "pf"),
	20: ("A5J1-3", "45", "#2 TOP TARGET", "pf"), 21: ("A5J1-2", "52", "#5 TOP TARGET ARROW", "pf"),
	22: ("A5J1-10", "23", "#2 BLUE TARGET", "pf"), 23: ("A5J1-7", "34", "#2 MIDDLE CENTER TARGET", "pf"),
	24: ("A5J1-6", "25", "LEFT SPINNER ARROW", "pf"), 25: ("A5J1-5", "48", "B ELEKTRA (BACK BOX)", "bb"),
	26: ("A5J1-11", "65", "3X BONUS", "pf"), 27: ("A5J2-8", "70", "MATCH", "bb"),
	28: ("A5J1-12", "61", "LEFT OUTLANE SPECIAL", "pf"), 29: ("A5J2-23", "97", "HIGH SCORE TO DATE", "bb"),
	30: ("A5J2-20", "98", "#2 TOP R.O. BUTTON", "pf"), 31: ("A5J2-15", "23", "#6 TOP R.O. BUTTON", "pf"),
	33: ("A5J3-26", "52", "3K BONUS", "pf"), 34: ("A5J3-25", "36", "7K BONUS", "pf"), 35: ("A5J3-19", "67", "20K BONUS", "pf"),
	36: ("A5J3-17", "13", "#3 TOP TARGET", "pf"), 37: ("A5J3-16", "25", "#6 TOP TARGET ARROW", "pf"),
	38: ("A5J3-23", "98", "#3 BLUE TARGET", "pf"), 39: ("A5J3-27", "40", "#3 MIDDLE RIGHT TARGET", "pf"),
	40: ("A5J1-13", "30", "RIGHT SAUCER ARROW", "pf"), 41: ("A5J3-21", "30", "C ELEKTRA (BACK BOX)", "bb"),
	42: ("A5J3-20", "78", "5X BONUS", "pf"), 43: ("A5J3-22", "23", "SAME PLAYER SHOOT AGAIN", "pf"),
	44: ("A5J3-24", "72", "LEFT OUTLANE 10 UNITS", "pf"), 45: ("A5J2-11", "95", "GAME OVER", "bb"),
	46: ("A5J2-6", "85", "#3 TOP R.O. BUTTON", "pf"),
	49: ("A5J3-1", "10", "4K BONUS", "pf"), 50: ("A5J3-12", "21", "8K BONUS", "pf"), 51: ("A5J3-15", "53", "BONUS SPECIAL", "pf"),
	52: ("A5J3-11", "20", "10 ELEKTRA UNITS", "pf"), 53: ("A5J3-9", "15", "SPECIAL R.O. BUTTON", "pf"),
	54: ("A5J3-3", "81", "#4 BLUE TARGET", "pf"), 55: ("A5J3-4", "14", "#5 BLUE TARGET", "pf"),
	56: ("A5J3-2", "95", "TOP SAUCER ARROW", "pf"), 57: ("A5J3-10", "91", "D ELEKTRA (BACK BOX)", "bb"),
	59: ("A5J3-13", "35", "CREDIT INDICATOR", "pf"), 60: ("A5J3-14", "84", "COLLECT BONUS GATE ARROW", "pf"),
	61: ("A5J2-10", "35", "TILT", "bb"), 62: ("A5J2-7", "96", "#4 TOP R.O. BUTTON", "pf"),
}
# A5 lamp driver schematic W-1182-37 (PDF page 47): the SCR each decoder output drives. Q17 is
# printed "Q17xx"; the starred MCR 106-1 SCRs are named in the excerpt.
A5_SCRS = dict(zip(
	[n for base in (1, 17, 33, 49) for n in range(base, base + 15)],
	"Q14 Q12 Q13 Q8 Q9 Q10 Q11 Q4 Q1 Q2 Q3 Q7 Q16 Q5 Q6 "
	"Q29 Q27 Q28 Q35 Q34 Q22 Q26 Q25 Q24 Q17 Q23 Q21 Q15 Q18 Q19 "
	"Q36 Q38 Q44 Q49 Q48 Q37 Q32 Q20 Q42 Q41 Q40 Q39 Q33 Q30 Q31 "
	"Q57 Q50 Q51 Q54 Q55 Q60 Q59 Q58 Q56 Q46 Q52 Q53 Q47 Q43 Q45".split(),
))
# Second connector rows the same SCR line reaches through a junction dot; all are printed N/U.
A5_BRANCHES = {12: "A5J2-13", 27: "A5J1-4", 28: "A5J2-12", 43: "A5J2-9", 44: "A5J2-4", 59: "A5J2-5", 60: "A5J2-3"}
# Auxiliary lamp driver A9 (AS-2518-52): public -> (pin, SCR, wire, printed label, location)
A9_LAMPS = {
	65: ("A9J2-7", "Q1", "10", "5K ELEKTRA BONUS", "pf"), 66: ("A9J2-4", "Q2", "15", "25K ELEKTRA BONUS", "pf"),
	67: ("A9J2-8", "Q3", "51", "45K ELEKTRA BONUS", "pf"), 68: ("A9J2-10", "Q4", "80", "#1 LEFT TARGET ARROW (LOWER PANEL)", "pf"),
	69: ("A9J2-9", "Q5", "54", "#4 RIGHT TARGET ARROW (LOWER PANEL)", "pf"), 70: ("A9J2-6", "Q6", "45", "RIGHT R.O. BUTTON ARROW (LOWER PANEL)", "pf"),
	71: ("A9J2-5", "Q7", "60", "#4 CLOUD (BACK BOX)", "bb"),
	81: ("A9J2-14", "Q8", "12", "10K ELEKTRA BONUS", "pf"), 82: ("A9J2-11", "Q9", "18", "30K ELEKTRA BONUS", "pf"),
	83: ("A9J2-15", "Q10", "52", "50K ELEKTRA BONUS", "pf"), 84: ("A9J2-18", "Q11", "57", "#2 LEFT TARGET ARROW (LOWER PANEL)", "pf"),
	85: ("A9J2-17", "Q12", "43", "#5 RIGHT TARGET ARROW (LOWER PANEL)", "pf"), 86: ("A9J2-13", "Q13", "40", "LEFT R.O. BUTTON ARROW (LOWER PANEL)", "pf"),
	87: ("A9J2-12", "Q14", "62", "#3 CLOUD (BACK BOX)", "bb"),
	97: ("A9J3-8", "Q15", "13", "15K ELEKTRA BONUS", "pf"), 98: ("A9J3-3", "Q16", "20", "35K ELEKTRA BONUS", "pf"),
	99: ("A9J3-9", "Q17", "53", "100K ELEKTRA BONUS", "pf"), 100: ("A9J3-11", "Q18", "70", "#3 LEFT TARGET ARROW (LOWER PANEL)", "pf"),
	101: ("A9J3-10", "Q19", "25", "#6 RIGHT TARGET ARROW (LOWER PANEL)", "pf"),
	103: ("A9J3-4", "Q21", "95", "#2 CLOUD (BACK BOX)", "bb"),
	113: ("A9J3-15", "Q22", "14", "20K ELEKTRA BONUS", "pf"), 114: ("A9J3-12", "Q23", "21", "40K ELEKTRA BONUS", "pf"),
	115: ("A9J3-16", "Q24", "56", "2X ELEKTRA BONUS", "pf"),
	119: ("A9J3-13", "Q28", "96", "#1 CLOUD (BACK BOX)", "bb"),
}
A9_BOARD = "A9 auxiliary lamp driver AS-2518-52"
# Outputs with an SCR and a pin but no lamp: public -> (board, pin, wire as printed, SCR, note)
UNFITTED_LAMPS = {
	47: ("A5 lamp driver AS-2518-23", "A5J2-2", "20", "Q31", "No lamp is fitted: the A5 sheet, the playfield sheet and the backbox sheet's A5 J2 block all print the pin N/U. The backbox insert plug and the insert lamp list carry a wire 20 from the pin without a lamp name; that sheet's Note 2 says that wire colors are shown for all connector pins and that some may not be used in all games. The ROM writes the address only with its whole group of lamps, in sweeps."),
	58: ("A5 lamp driver AS-2518-23", "A5J3-18", "56", "Q46", "No lamp is fitted: the A5 sheet, the playfield sheet and the backbox sheet all print the pin N/U. The ROM writes the address only with its whole group of lamps, in sweeps."),
	116: (A9_BOARD, "A9J3-18", "72", "Q25", "No lamp is fitted. The lamp sheet and the auxiliary driver sheet print the pin N/U, and in photographs of a machine whose driver was replaced no wire comes out of that place of the original plug. The ROM writes the lower left target arrows as a group of four outputs, of which this is the fourth, so PinMAME reports it with lower-level target progress."),
}
CLOUD_AND_RUNUP = {9, 25, 41, 57, 71, 87, 103, 119}
LAMP_NOTES = {
	9: "Backbox Elektra run-up insert (two bulbs on the insert drawing, wire 50). Both scripts light the shooter-lane rollover stars (pstar38a in v2.0.7, L9 at SW38A in the 2020 table) with this lamp; that is a playfield proxy, not the lamp's location.",
	25: "Backbox Elektra run-up insert (two bulbs, wire 48). Both scripts light the second shooter-lane rollover star with this lamp; that is a playfield proxy.",
	41: "Backbox Elektra run-up insert (two bulbs, wire 30).",
	57: "Backbox Elektra run-up insert (two bulbs, wire 91).",
	11: "A5J2-21 on the backbox insert sheet. The A5 sheet draws SCR Q3 to both A5J2-21 (SHOOT AGAIN) and A5J1-26, which it and the playfield sheet print N/U (wire 91 on the playfield sheet).",
	14: "Top panel rollover button.",
	43: "Playfield shoot-again insert; the 2020 script comments it as lit on both the playfield and the backglass, and no backbox row names it.",
	51: "The SPECIAL WHEN LIT insert below the bonus numbers. Neither script binds it to a table object.",
	53: "Under the star of the special rollover button. Both scripts also light the SPECIAL WHEN LIT insert below the bonus numbers with it; that insert is lamp 51.",
	59: "A bulb on a bracket at the left end of the bare front wood, under the apron, whose two wires (35 and the lamp bus) come up through the hole beside it. The placement is that hole.",
	**{n: f"Under the {place} right arrow of the lower level, whose insert prints {number}. Both tables bind their light at the {other} arrow to this lamp; on a real machine the wire of this lamp ({wire}) ends at the {place} socket." for n, place, number, other, wire in ((69, "rear", 4, "front", "54, white and green"), (101, "front", 6, "rear", "25, dark with white bands"))},
	62: "The playfield sheet, the backbox A5 J2 block and the panel plug print wire 96 at A5J2-7; the backbox insert lamp list prints 91. The structured wire follows the three agreeing readings.",
}

DISPLAYS = [
	("Player 1", 1, 7), ("Player 2", 9, 7), ("Player 3", 17, 7), ("Player 4", 25, 7),
	("Credits", 35, 2), ("Match and ball in play", 38, 2), ("Elektra units feature display", 44, 2),
]


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def provenance(*refs: str, status: str = "validated") -> dict:
	return {"source_refs": list(dict.fromkeys(refs)), "status": status}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"provenance": provenance(*refs), "reason": reason, "status": "not_applicable"}


def legacy(address: int) -> list[str]:
	return list(dict.fromkeys([str(address), "%02d" % address, "%03d" % address]))


def device(group: str, address: int, label: str, kind: str, availability: str, prov: dict) -> dict:
	namespace, binding_group, prefix = {
		"switch": ("pinmame.switch", "pinmame.input.switch", "switch"),
		"dip": ("pinmame.dip", "pinmame.input.dip", "dip"),
		"solenoid": ("pinmame.solenoid", "pinmame.output.solenoid", "solenoid"),
		"lamp": ("pinmame.lamp", "pinmame.output.lamp", "lamp"),
	}[group]
	identifier = f"{prefix}.{address}" if address >= 0 else f"{prefix}.minus-{-address}"
	return {
		"aliases": [{"namespace": namespace, "value": str(address)}],
		"availability": availability,
		"binding": {"device": address, "group": binding_group},
		"id": identifier,
		"kind": kind,
		"label": label,
		"provenance": prov,
	}


def photo_source(image: dict) -> str:
	"""The source record of a retained picture: a photograph, or a playfield picture of the table."""
	return TABLE if image["root"] == "vpx-sources" else PHOTOS[image["sha256"]]


PHOTOS = {source["sha256"]: source["id"] for source in load(PHOTO_SOURCES)["sources"]}


# How far below and above its board a camera-placed part may come out, in table units.
STANDING = (-6, 90)
# How far Figure V may draw a target from its share of the measured slot.
SLOT_LIMIT = 0.02


class Places:
	"""Every position of the spatial seed, with the pictures and pages that support it."""

	def __init__(self, seed: dict) -> None:
		self.seed = seed
		self.register, self.cameras = load(REGISTER_SEED), load(CAMERA_SEED)
		positions = {name: tuple(point) for name, point in seed["positions"].items()}
		self.marks, _ = bally_board_register.landmarks(self.register, positions)
		self.measured = playfield_register.evaluate(self.register, {**positions, **self.marks})["positions"]
		self.raised = photo_cameras.evaluate(self.cameras, positions)
		photo_cameras.check_placements(self.cameras, self.raised, positions)
		self.stability = check_stability(self.cameras, positions)
		self.slots = check_target_slots(seed, self.marks, positions)
		check_figure_v(seed["figure_v"], positions)
		check_table_lights(seed)
		check_wire_colors(seed)
		self.refs: dict[str, list[str]] = {}
		for name, item in self.measured.items():
			if not item["enclosed"] and "extrapolation" not in item:
				raise ValueError(f"{name}: no photograph's controls enclose it")
			pages = [item["page"], *(check["page"] for check in item["checks"] if "page" in check)]
			self.refs.setdefault(name, []).extend(photo_source(self.register["pages"][page]["image"]) for page in pages)
		for row in seed["target_slots"].values():
			pages = dict.fromkeys(page for end in row["ends"] for page in (self.register["landmarks"][end]["page"], *(check["page"] for check in self.register["landmarks"][end]["checks"])))
			for name in row["targets"]:
				self.refs.setdefault(name, []).extend(photo_source(self.register["pages"][page]["image"]) for page in pages)
		evidence = [part for part in self.cameras["parts"].values() if "no_evidence" not in part]
		for part in evidence:
			for name in {part.get("placement"), part.get("object")} - {None}:
				self.refs.setdefault(name, []).extend(photo_source(self.cameras["photos"][photo]["image"]) for photo in part["reads"])
		# A position that Figure V gives is supported by the photographs that agree with it as well.
		for name in (*seed["figure_v"]["positions"], *(name for row in seed["target_slots"].values() for name in row["figure_v"])):
			self.refs.setdefault(name, []).insert(0, MANUAL)
		for name, parts in seed["midpoints"].items():
			middle = tuple(round(sum(positions[part][axis] for part in parts) / len(parts), 3) for axis in (0, 1))
			if positions[name] != middle:
				raise ValueError(f"{name}: not the middle of {parts}")
			self.refs[name] = [ref for part in parts for ref in self.refs[part]]
		if set(positions) != set(self.refs):
			raise ValueError(f"positions without a check: {sorted(set(positions) ^ set(self.refs))}")
		photographed = {*self.measured, *seed["midpoints"], *(name for row in seed["target_slots"].values() for name in row["targets"]), *(name for part in evidence for name in (part.get("placement"), part.get("object")))}
		if set(positions) - photographed:
			raise ValueError(f"positions that no photograph shows: {sorted(set(positions) - photographed)}")
		self.used: set[str] = set()

	def spatial(self, device_id: str, role: str, count: int) -> dict:
		names = [f"placement.{device_id}.{index}" for index in range(1, count + 1)]
		self.used.update(names)
		return {"placements": [
			{"id": name, "provenance": provenance(*self.refs[name]), "role": role, "space": "playfield", "x": self.seed["positions"][name][0], "y": self.seed["positions"][name][1]}
			for name in names
		], "status": "validated"}

	def extrapolation_note(self, device_id: str, count: int) -> str:
		"""The figures that docs/SPATIAL.md asks for wherever the controls do not surround a part."""
		names = [f"placement.{device_id}.{index}" for index in range(1, count + 1)]
		claims = {name.rpartition(".")[2]: self.measured[name]["extrapolation"] for name in names if "extrapolation" in self.measured.get(name, {})}
		if not claims:
			return ""
		if len(claims) > 3:
			return f"Placements {', '.join(claims)} lie outside the controls and are extrapolated from photographs of two boards that agree within {max(claim['disagreement'] for claim in claims.values())}; the spatial report gives the figures."
		return "Outside the controls, extrapolated from photographs of two boards: " + "; ".join(
			f"placement {number} ({claim['disagreement']} apart; {playfield_register.extrapolation_figures(claim)})" for number, claim in claims.items()) + "."


def check_stability(cameras: dict, positions: dict) -> dict[str, dict[str, float]]:
	"""No camera-placed part may owe its place or its board to the choice of a lens or to the error of its reads.

	The parts that do are named in the seed, with ``no_evidence``; nothing may rest on them, and no others may be named.
	"""
	result = photo_camera_stability.evaluate(cameras, positions)
	for name, item in result.items():
		board = cameras["levels"]["lower"] if name.startswith("target-lower") else cameras["levels"]["upper"] if name.startswith("target-top") else 0
		if (item["worst"] > cameras["limit"]) != ("no_evidence" in cameras["parts"][name]):
			raise ValueError(f"{name}: other lenses and reads put it up to {item['worst']} from its place")
		if item["lowest"] < board + STANDING[0] or item["highest"] > board + STANDING[1]:
			raise ValueError(f"{name}: other lenses and reads take it off its board, from {item['lowest']} to {item['highest']}")
	return result


def check_target_slots(seed: dict, marks: dict, positions: dict) -> dict[str, dict[str, float]]:
	"""A row of targets stands in one long slot and divides it evenly; the slot's ends are measured on bare boards.

	The slot of the left row gives its positions, and Figure V, which draws those targets, has to agree with it. The
	slot of the upper row has to agree with the positions that Figure V gives.
	"""
	result = {}
	for row in seed["target_slots"].values():
		first, last = (marks[name] for name in row["ends"])
		for index, name in enumerate(row["targets"]):
			share = (2 * index + 1) / (2 * len(row["targets"]))
			place = tuple(a + (b - a) * share for a, b in zip(first, last))
			if row["gives_positions"] and positions[name] != tuple(round(value, 3) for value in place):
				raise ValueError(f"{name}: not at its share of the slot")
			drawn = figure_point(seed["figure_v"], row["figure_v"][name]) if row["gives_positions"] else positions[name]
			result[name] = {"figure_v_offset": round(math.dist(drawn, place), 4), "x": round(place[0], 3), "y": round(place[1], 3)}
			if result[name]["figure_v_offset"] > SLOT_LIMIT:
				raise ValueError(f"{name}: Figure V and the slot put it {result[name]['figure_v_offset']} apart")
	return result


def figure_point(figure: dict, symbol: str) -> tuple[float, float]:
	x, y = figure["symbols"][symbol]
	return tuple(a * x + b * y + c for a, b, c in figure["affine"])


def check_figure_v(figure: dict, positions: dict) -> dict[str, float]:
	"""Figure V's frame has to put its controls on the measured openings, and its positions are the drawn ones, rounded."""
	errors = {symbol: math.dist(figure_point(figure, symbol), positions[name]) for symbol, name in figure["controls"].items()}
	if set(figure["controls"].values()) & set(figure["positions"]) or len(errors) < 12 or max(errors.values()) > figure["limit"]:
		raise ValueError("Figure V does not fit the measured openings")
	for name, symbol in figure["positions"].items():
		if tuple(round(value, 3) for value in figure_point(figure, symbol)) != positions[name]:
			raise ValueError(f"{name}: not where Figure V draws {symbol}")
		printed = re.match(r"t(\d+)", symbol)
		if printed and (printed[1] != name.split(".")[2]) != (figure["misnumbered"].get(name) == symbol):
			raise ValueError(f"{name}: Figure V prints {printed[1]} there")
	return errors


def check_wire_colors(seed: dict) -> None:
	"""The wires seen at the lower level's sockets and targets have to be those of the lamps and switches recorded there."""
	first, *others = (photograph["reads"] for photograph in seed["wire_colors"]["photographs"])
	for name, read in [item for reads in (first, *others) for item in reads.items()]:
		kind, address = name.split(".")[1], int(name.split(".")[2])
		wire = A9_LAMPS[address][2] if kind == "lamp" else PF_RETURNS[(address - 1) % 8][0]
		if read["wire"] != wire:
			raise ValueError(f"{name}: wire {read['wire']} is seen at its place, and the sheets give it {wire}")
	wanted = {*(f"placement.lamp.{n}.1" for n in (68, 69, 84, 85, 100, 101)), *(f"placement.switch.{n}.2" for n in (21, 22, 23, 29, 30, 31))}
	if set(first) != wanted or any(read["feature"] != first[name]["feature"] for reads in others for name, read in reads.items()):
		raise ValueError("the wire colours of the lower level are not read, or not at the same parts")
	second = seed["wire_colors"]["second_reading"]
	if sorted(second["agrees"] + second["could_not_read"]) != sorted(wanted):
		raise ValueError("the second reading does not account for every wire")
	# The feature of a read says whether the part is the front, middle or rear one of its row.
	for side in ("left arrow", "right arrow", "left target", "right target"):
		row = {place: next(seed["positions"][name][1] for name, read in first.items() if read["feature"].endswith(f"{place} {side}")) for place in ("front", "middle", "rear")}
		if not row["front"] > row["middle"] > row["rear"]:
			raise ValueError(f"the wires seen at the {side}s belong to a row in another order")


def check_table_lights(seed: dict) -> dict[str, float]:
	"""The lights that the table's script binds to each lamp number have to lie nearest the socket of that lamp.

	The table draws its raised board and the parts on it higher and with one offset; the seed names it. It also
	exchanges the lamps of two lower arrows, which the seed names as well.
	"""
	lamps = {name.split(".")[2]: point for name, point in seed["positions"].items() if ".lamp." in name and name.split(".")[2] not in ("63", "118")}
	offsets = {}
	exchanged = seed["table_lights_exchanged"]
	for number, light in seed["table_lights"].items():
		number = exchanged.get(number, number)
		nearest = min(lamps, key=lambda other: math.dist(light, lamps[other]))
		offsets[number] = math.dist(light, lamps[number])
		if nearest != number or offsets[number] > 0.02:
			raise ValueError(f"lamp {number}: the table's light lies nearest lamp {nearest}, {offsets[number]:.4f} from its own")
	if set(lamps) - set(seed["table_lights"]) != {"51"}:
		raise ValueError("lamps without a light of the table: " + ", ".join(sorted(set(lamps) - set(seed["table_lights"]))))
	return offsets


def build_inputs(places: Places) -> list[dict]:
	inputs = []
	for address in (-7, -6, -5):
		label = {-7: "Self test", -6: "CPU diagnostic", -5: "Sound diagnostic"}[address]
		refs = (CORE, MANUAL)
		d = device("switch", address, label, "switch", "used", provenance(*refs))
		d["normally_closed"] = False
		d["physical"] = {"switch_type": "button", "location": {-7: "Coin door", -6: "MPU A4, backbox", -5: "Squawk & Talk board A14, backbox"}[address]}
		if address == -5:
			d["physical"]["part_number"] = "E-658-1"
		d["roles"] = ["service.self-test" if address == -7 else "service.diagnostic"]
		d["physical"]["notes"] = {
			-7: "Cabinet TEST SW. between A4J3-1 (wire 10) and TEST SW. RETURN A3J2-7 (wire 31). PinMAME feeds -7 to PIA0 CA1 inverted; consumers write the button's pressed state.",
			-6: "MPU S33 pushbutton. Pinned by35.c drives the 6800 NMI line from -6; the manual names S33 on the MPU (printed page 8) as the quick way to clear a high-score level.",
			-5: "Squawk & Talk diagnostic: the sound board's SW1 TEST SW, a normally open P.C.B. switch (E-658-1, Squawk & Talk parts list, PDF page 35) that grounds the sound MPU's NMI input on schematic W-1250-2b (PDF page 56). Pinned by35.c passes -5 to sndbrd_0_diag, which by35snd.c implements for this sound board (snt_diag).",
		}[address]
		d["spatial"] = not_applicable("cabinet_or_service", *refs)
		inputs.append(d)
	for address in range(1, 49):
		column, row = divmod(address - 1, 8)
		if address <= 40:
			label, quantity, count, note = SWITCHES[address]
			refs = (MANUAL, RUNTIME, CORE) + ((SCRIPT, TABLE_SCRIPT) if address in (5, 26, 32) else ()) + SWITCH_PHOTOS.get(address, ())
			d = device("switch", address, label, "switch", "used", provenance(*refs))
			d["aliases"] += [{"namespace": "vpe-legacy.switch", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % address})
			d["normally_closed"] = False
			strobes, returns = (CAB_STROBES, CAB_RETURNS) if address in CABINET_WIRED else (PF_STROBES, PF_RETURNS)
			d["wiring"] = {
				"board": "A4 MPU switch matrix",
				"drive_wire": strobes[column][0], "drive_connection": strobes[column][1],
				"return_wire": returns[row][0], "return_connection": returns[row][1],
			}
			physical = {"switch_type": "button" if address in (5, 6) else "tilt" if address in (15, 16) else "microswitch" if address in (9, 10, 11) else "leaf"}
			if quantity:
				physical["quantity"] = quantity
			if address in SWITCH_PARTS:
				field, number = SWITCH_PARTS[address]
				physical[field] = number
			note = " ".join(text for text in (note, SWITCH_PART_NOTES.get(address), places.extrapolation_note(d["id"], count)) if text)
			if note:
				physical["notes"] = note
			d["physical"] = physical
			if address in SWITCH_ROLES:
				d["roles"] = [SWITCH_ROLES[address]]
			d["spatial"] = places.spatial(d["id"], "sensor", count) if count else not_applicable("cabinet_or_service", MANUAL)
		else:
			d = device("switch", address, f"Sixth-column position {address}", "switch", "unused", provenance(CORE, MANUAL, RUNTIME))
			d["physical"] = {"notes": "Column ST5 (wire 72, A4J4-8) is the PB7 line that also strobes the Elektra feature display. The playfield sheet's matrix grid draws a switch symbol in each ST5 cell but names none, and no sheet wires a contact there; the ROM's switch test shows nothing for 41-48."}
			d["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
		inputs.append(d)
	for address in (81, 83, 85, 86, 87, 88):
		d = device("switch", address, f"Unused flipper column bit {address}", "switch", "unused", provenance(CORE))
		d["physical"] = {"notes": "PinMAME publishes its whole synthetic flipper column at 81-88. Elektra's FLIP_SW(FLIP_L) declares only the lower left and right button positions (84, 82), and the ROM reads its six-column matrix, so nothing reads this position."}
		d["spatial"] = not_applicable("unused", CORE)
		inputs.append(d)
	for address, side in ((82, "Right"), (84, "Left")):
		d = device("switch", address, f"{side} flipper button", "switch", "used", provenance(CORE, RUNTIME, MANUAL, SCRIPT))
		d["normally_closed"] = False
		d["physical"] = {"switch_type": "button", "notes": f"PinMAME's synthetic flipper column. The {side.lower()} cabinet button's power contact ({'A3J2-1, wire 10' if side == 'Right' else 'A3J2-2, wire 20'}, to A2J2-2 wire 70) switches the flipper coils directly; holding {address} fires {'45/46' if side == 'Right' else '47/48'}."}
		if address == 84:
			d["physical"]["notes"] += " Assert matrix switch 5 together with it."
		d["roles"] = [f"flipper.lower.{side.lower()}.button"]
		d["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)
		inputs.append(d)
	for address in range(1, 33):
		label = DIPS.get(address)
		if label is None:
			chute, first = (1, 1) if address <= 5 else (3, 9) if 9 <= address <= 13 else (2, 17) if 17 <= address <= 20 else (None, None)
			label = f"Coin chute {chute} credits bit {address - first + 1}"
		d = device("dip", address, label, "dip_switch", "used", provenance(MANUAL, CORE))
		d["aliases"].append({"namespace": "manual.address", "value": f"S{address}"})
		d["physical"] = {"switch_type": "dip", "location": "MPU A4, backbox"}
		if address in DIP_NOTES:
			d["physical"]["notes"] = DIP_NOTES[address]
		d["spatial"] = not_applicable("dip_switch", MANUAL)
		inputs.append(d)
	return inputs


def build_outputs(places: Places) -> list[dict]:
	outputs = []
	for address in list(range(1, 16)) + list(range(17, 21)) + [45, 46, 47, 48]:
		if address in SOLENOIDS:
			label, test, part, kind, wiring, cabinet, note = SOLENOIDS[address]
			d = device("solenoid", address, label, kind, "used", provenance(MANUAL, RUNTIME, SCRIPT, *SOLENOID_PHOTOS.get(address, ())))
			d["aliases"] += [{"namespace": "vpe-legacy.coil", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": test})
			physical = {}
			if part:
				physical["part_number"] = part
			if address in SOLENOID_ASSEMBLIES:
				physical["assembly_part_number"] = SOLENOID_ASSEMBLIES[address]
			note = " ".join(text for text in (note, "" if cabinet else places.extrapolation_note(d["id"], 1)) if text)
			if note:
				physical["notes"] = note
			d["physical"] = physical
			if address in A3_DRIVERS:
				wiring = {**wiring, "driver_transistor": A3_DRIVERS[address]}
			d["wiring"] = {"board": "A3 solenoid driver", **wiring}
			if cabinet:
				d["roles"] = [cabinet]
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			else:
				d["spatial"] = places.spatial(d["id"], "effect", 1)
		elif address in UNUSED_SOLENOIDS:
			d = device("solenoid", address, f"Unfitted momentary output {address}", "coil", "unused", provenance(MANUAL, RUNTIME, CORE))
			d["physical"] = {"notes": "The manual's solenoid table and the parts list name eleven coils, all on other addresses, and the ROM's solenoid test, gameplay and lower-level runs never publish this address. The playfield sheet draws five unnamed coils on A3J2-10, A3J1-2 and A3J1-3 whose common supply line is drawn unconnected; they are not in the parts list."}
			d["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
		elif address == 20:
			d = device("solenoid", address, "PB7: sixth switch strobe and Elektra feature display strobe", "control_signal", "used", provenance(CORE, RUNTIME, MANUAL))
			d["physical"] = {"notes": "Continuous output bit 7 of PIA1 port B. Pinned by35.c selects switch column 6 from it and, with Elektra's display flag 0x80, strobes the two-digit Elektra units display on its rising edge. PinMAME publishes the continuous nibble inverted and accumulated over its solenoid update, so public 20 does not follow the individual strobes (in the lower-level run it stays high from 8.3 s while display 6 keeps changing); read display 6 for the units. The playfield sheet wires ST5 (wire 72) to A4J4-8 and the backbox sheet takes the same pin to the 6A1 feature display. It toggles continuously and drives no coil."}
			d["roles"] = ["internal.switch-strobe"]
			d["spatial"] = not_applicable("internal_nonvisual", CORE, MANUAL)
		else:
			side = "Right" if address in (45, 46) else "Left"
			if address in (45, 47):
				d = device("solenoid", address, f"{side} flipper duplicate", "virtual", "used", provenance(CORE, RUNTIME))
				d["physical"] = {"notes": f"PinMAME raises {address} together with {address + 1} from the enabled button; it carries no separate winding."}
				d["spatial"] = not_applicable("virtual", CORE)
			else:
				d = device("solenoid", address, f"{side} flippers", "coil", "used", provenance(CORE, RUNTIME, MANUAL, SCRIPT))
				pin, wire = ("A3J1-9", "70") if side == "Right" else ("A3J1-8", "40")
				d["physical"] = {
					"part_number": "AQ-25-500/34-4500",
					"quantity": 3,
					"notes": f"Synthetic flipper output for all three {side.lower()} flippers: main (placement 1), top (2; {side.upper()} FLIPPER N.O. contact feeds TOP {side.upper()} FLIPPER) and lower level (3). The SOLENOID EXPANDER RELAY (driven by lamp output 102) moves the +43 V supply from the main and top pair to the lower-level pair; the K1 relay (19) enables them all. Each main flipper has an N.C. E.O.S. contact across one winding, so opening it at end of stroke leaves both windings in series; the other flippers' contacts are unlabelled. Each placement is the bushing of the flipper's shaft. "
						+ places.extrapolation_note(d["id"], 3),
				}
				d["wiring"] = {"board": "Playfield flipper circuit", "return_wire": wire, "return_connection": pin, "power_wire": "60", "power_connection": "A2J1-7", "nominal_voltage_v": 43, "voltage_type": "dc"}
				d["spatial"] = places.spatial(d["id"], "effect", 3)
		outputs.append(d)

	for address in [n for n in range(1, 128) if n % 16 != 0]:
		outputs.append(build_lamp(address, places))
	return outputs + general_illumination()


def general_illumination() -> list[dict]:
	"""The two strings that no controller output switches. The playfield's own bulbs hang on lamp outputs 63 and 118."""
	result = []
	for number, identity, label, location, notes, quantity, role, (power, power_wire, back, back_wire) in (
		(2, "gi.back-box", "Back Box General Illumination", "Back box insert A1", "The back box sheet draws one lamp symbol for \"GEN ILL. LAMPS ( )\" and leaves the count blank. ", None, "cabinet.backglass", ("A2J4-8, A2J4-9", "10 and 70", "A2J4-1, A2J4-4", "50 and 40")),
		(4, "gi.coin-door", "Coin Door General Illumination", "Coin door", "The cabinet sheet draws three lamps on the GEN. ILL. BUS. ", 3, "cabinet.coin-door", ("A2J2-6", "38", "A2J2-3", "41")),
	):
		result.append({
			"aliases": [], "availability": "used", "binding": {"device": number, "group": "physical.output.gi"}, "id": identity, "kind": "gi", "label": label,
			"physical": {"location": location, "notes": notes + "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address.", **({"quantity": quantity} if quantity else {})},
			"provenance": provenance(MANUAL, PROFILE), "roles": [role], "spatial": not_applicable("cabinet_or_service", MANUAL),
			"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "nominal_voltage_v": 5.9, "voltage_type": "ac", "power_connection": power, "power_wire": power_wire, "return_connection": back, "return_wire": back_wire},
		})
	return result


def build_lamp(address: int, places: Places) -> dict:
	selector = (address - 1) % 16
	if address > 64 and selector >= 8:
		d = device("lamp", address, f"Unused Mirror of Lamp {address - 8}", "lamp", "unused", provenance(MANUAL, CORE, AUX_SCAN))
		d["physical"] = {"notes": f"No output of its own. The auxiliary board latches three selector bits, so selector {selector} would drive the output of selector {selector - 8}, public lamp {address - 8}. PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. No Elektra program does: the only loop that writes lamp data to this board counts the selectors from 0 to 7, in both ROM sets, and the display interrupt latches 15, which selects nothing."}
		d["spatial"] = not_applicable("unused", MANUAL, CORE)
		return d
	if address in (72, 88, 104, 120):
		d = device("lamp", address, f"Auxiliary decoder output 7, column {(address - 65) // 16 + 1}", "lamp", "unused", provenance(MANUAL, CORE, RUNTIME))
		d["physical"] = {"notes": "Selector 7 of an A9 MC14028B: the sheet prints output 7 (pin 4) of each decoder as N/U and fits no SCR. The ROM drives it with the lower level; PinMAME publishes that state, but nothing is attached."}
		d["spatial"] = not_applicable("unused", MANUAL)
		return d
	if address in UNFITTED_LAMPS:
		board, pin, wire, scr, note = UNFITTED_LAMPS[address]
		d = device("lamp", address, f"Lamp output {address} (printed N/U)", "lamp", "unused", provenance(MANUAL, RUNTIME, *(A9_PHOTOS if address == 116 else ())))
		d["wiring"] = {"board": board, "driver_transistor": scr, "drive_connection": pin, **({"drive_wire": wire} if wire else {})}
		d["physical"] = {"notes": note}
		d["spatial"] = not_applicable("unused", MANUAL)
		return d
	if address == 117:
		d = device("lamp", address, "TILT (BACKBOX)", "lamp", "used", provenance(MANUAL, RUNTIME, TILT_RUNTIME))
		d["wiring"] = {"board": A9_BOARD, "driver_transistor": "Q26", "drive_wire": "38", "drive_connection": "A9J3-17"}
		d["physical"] = {"notes": "A second tilt lamp in the backbox, beside main lamp 61: the lamp sheet names A9J3-17 (wire 38, SCR Q26) TILT (BACKBOX), and the auxiliary driver sheet takes wire 38 TO INSERT with the four clouds. A tilt of the main game lights 61 and not 117. A tilt while the lower ball is in play lights 117 and not 61, within 0.1 s in both runs, until that ball is back in its saucer. The ROM writes the lower target arrows as a group of four outputs per side, of which 117 is the fourth on the right, so it also lights 117 when all three left or two right targets have been made in some orders; the bulb then lights without a tilt."}
		d["roles"] = ["cabinet.backglass"]
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		return d
	if address in (63, 118):
		top = address == 63
		d = device("lamp", address, "Main playfield and raised board G.I. (1A17 G.I. flasher driver, TOP PANEL)" if top else "Lower level G.I. (2A17 G.I. flasher driver, LOWER PANEL)", "gi", "used",
			provenance(MANUAL, RUNTIME, SCRIPT))
		d["wiring"] = {"board": "A5 lamp driver AS-2518-23", "driver_transistor": "Q45", "drive_wire": "60", "drive_connection": "A5J2-1"} if top else {"board": A9_BOARD, "driver_transistor": "Q27", "drive_wire": "27", "drive_connection": "A9J3-14"}
		count = 39 if top else 14
		d["physical"] = {"assembly_part_number": "AS-2518-68", "quantity": count, "notes": (
			f"The SCR output drives pin 3 of the {'top' if top else 'lower'} panel's G.I. flasher driver {'1A17' if top else '2A17'}, which gates a triac on the power module. The triac switches the return (wires 40 and 50, A2J1-6 and A2J1-3) of the 5.9 VAC general illumination, whose other side is wires 10 and 70 (A2J1-4, A2J1-1). "
			"A #44 bulb on the pin 3 line loads the SCR (G.I. FLASHER LITE, schematic W-1253 b); it stands by the driver under the playfield and lights nothing the player sees. "
			+ ("The playfield sheet has two G.I. loads, TOP PANEL and LOWER PANEL, and no string that is always on, so every general illumination bulb of the main playfield (placements 1-24) and of the raised rear board (25-39) hangs on this output. On from attract mode through play (starting a game blinks it off and on again) and off for the whole lower level. The known-working script drives its GIUpdates from it."
				if top else "The 14 placements are the general illumination sockets of the lower level's own board. On for the lower level only. The known-working script lights the lower right rollover star with it; that is a proxy.")
			+ " The count is that of the sockets that belong to no lamp circuit on photographs of three boards. " + places.extrapolation_note(d["id"], count)).strip()}
		d["spatial"] = places.spatial(d["id"], "emitter", count)
		return d
	if address == 102:
		d = device("lamp", address, "Solenoid expander relay (lower-level flippers)", "relay", "used", provenance(MANUAL, RUNTIME, SCRIPT, *A15_PHOTOS))
		d["wiring"] = {"board": A9_BOARD, "driver_transistor": "Q20", "drive_wire": "82", "drive_connection": "A9J3-7"}
		d["physical"] = {"part_number": "E-146-795", "assembly_part_number": "AS-2518-66", "location": "Solenoid expander A15, under the playfield", "notes": "The relay is K1 (E-146-795, 48 V) on the A15 solenoid expander assembly AS-2518-66, switched through its MOC 3011 optocoupler U1. A9J3-7 runs, as wire 82, to the solenoid expander A15 (SCR ANODE LAMP DRIVER, J1-2 on the playfield sheet; the lamp sheet prints TO SOL. EXPANDOR J1-9). Energised, the SOLENOID EXPANDER RELAY moves the +43 V flipper supply from the main and top flippers to the lower-level pair. A #44 bulb on line 82 loads the SCR (A15 schematic W-1251 b, between the switched illumination bus on A15 J1-1 and J1-2); photographs show it in a socket beside the board under the playfield, where it lights nothing the player sees. The self-test push button for the lower flippers shorts 82 to ground. On for the whole lower level. Both scripts choose the flippers from switch 8 instead, and the known-working script lights the lower left rollover star with this output."}
		d["roles"] = ["internal.solenoid-expander-gate"]
		d["spatial"] = not_applicable("internal_nonvisual", MANUAL)
		return d
	if address in A5_LAMPS:
		pin, wire, printed, location = A5_LAMPS[address]
		board, scr = "A5 lamp driver AS-2518-23", A5_SCRS[address]
	else:
		pin, scr, wire, printed, location = A9_LAMPS[address]
		board = A9_BOARD
	d = device("lamp", address, printed, "lamp", "used", provenance(MANUAL, RUNTIME, SCRIPT, *LAMP_PHOTOS.get(address, ())))
	d["wiring"] = {"board": board, "driver_transistor": scr, "drive_wire": wire, "drive_connection": pin}
	physical = {}
	if address in CLOUD_AND_RUNUP:
		physical["quantity"] = 2
	note = LAMP_NOTES.get(address)
	if address in (71, 87, 103, 119):
		note = "Backbox cloud insert; the run-up insert drawing gives it two bulbs."
	branch = A5_BRANCHES.get(address)
	note = " ".join(text for text in (note, f"The A5 sheet also draws this SCR's line to {branch}, which every sheet prints N/U." if branch else "", places.extrapolation_note(d["id"], 1)) if text)
	if note:
		physical["notes"] = note
	if physical:
		d["physical"] = physical
	if location == "bb":
		d["roles"] = ["cabinet.backglass"]
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	else:
		d["spatial"] = places.spatial(d["id"], "emitter", 1)
	return d


def excerpt(name: str, locator: str, *, reviewed: bool, method: str = "mixed") -> dict:
	path = f"{EXCERPT_DIR}/{name}.md"
	return {
		"id": f"excerpt.elektra.{name}",
		"locator": locator,
		"method": method,
		"path": path,
		"reviewed": reviewed,
		"sha256": file_sha256(ROOT / path),
		"transcribed_by": "curator, checked against the rendered page" if reviewed else "curator, unreviewed transcription",
	}


def build_sources() -> list[dict]:
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
		 "locator": "src/wpc/by35games.c:23-27, 36-38, 1382-1406; src/wpc/by35.c:243, 339-341, 357-359, 477-484",
		 "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		 "excerpts": [excerpt("pinmame-source", "by35games.c Elektra block, INITGAME2 and dispBy7; by35.c column 6, extra display and continuous bank", reviewed=True, method="manual")]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=778", "source_id": "778",
		 "sha256": "cadd3e38c1edb84b167200efd84cef52e0b331d772dca20a76b64effccfca7c8", "acquired_at": "2026-12-04T13:04:57Z",
		 "locator": "Retained machine page machine-778.html: identity, model 1248, production and notable features",
		 "license": "NOASSERTION", "attribution": "Internet Pinball Database",
		 "excerpts": [excerpt("ipdb-identity", "Identity fields and notable features", reviewed=True, method="manual")]},
		{"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/778/" + MANUAL_FILE, "source_id": "778",
		 "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE,
		 "acquired_at": "2026-12-04T13:05:00Z",
		 "locator": "Game #1248 installation and operation manual with schematics: PDF pages 5 (tilt switches), 8-12 (rules and adjustments), 14 (panel parts), 22 (solenoid and switch tables), 23 (Figure V switch and solenoid locations), 25 (parts list), 36-40 (boards), 43 (W-1186-16 cabinet), 44 (W-1192-33 playfield), 35 (Squawk & Talk parts), 45 (W-1255-3 lamp harness), 46 (W-1187-33 backbox), 47 (W-1182-37 A5 lamp driver), 48 (W-1207-12 auxiliary lamp driver), 49 (W-1183-37c solenoid driver), 50 (W-1253 b G.I. flasher), 52 (W-1251 b solenoid expander) and 56 (W-1250-2b Squawk & Talk)",
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing; Internet Pinball Database",
		 "excerpts": [
			excerpt("manual-page-22", "PDF page 22 (printed page 17): solenoid and switch identification tables", reviewed=True),
			excerpt("manual-page-23-figure-v", "PDF page 23 (printed page 18): Figure V switch and solenoid callouts", reviewed=True, method="manual"),
			excerpt("manual-page-5-tilts", "PDF page 5 (printed page 1): the three tilt switches", reviewed=True, method="manual"),
			excerpt("manual-page-14-parts", "PDF page 14 (printed page 9): rubber and panel parts", reviewed=True, method="manual"),
			excerpt("flipper-relays-p49-p52", "PDF pages 49 and 52: A3 coil drivers and flipper enable relay K1 (W-1183-37c) and A15 solenoid expander (W-1251 b)", reviewed=True, method="manual"),
			excerpt("gi-flasher-p50", "PDF page 50: W-1253 b G.I. flasher schematic, assembly AS-2518-68", reviewed=True, method="manual"),
			excerpt("sound-test-switch-p35-p56", "PDF pages 35 and 56: Squawk & Talk parts list and schematic W-1250-2b, test switch SW1", reviewed=True, method="manual"),
			excerpt("a5-lamp-driver-p47", "PDF page 47: W-1182-37 A5 lamp driver schematic, decoder outputs, SCRs and connector blocks", reviewed=True, method="manual"),
			excerpt("manual-pages-10-12", "PDF pages 10-12 (printed pages 5-7): option switches", reviewed=True),
			excerpt("manual-rules", "PDF pages 8-9 (printed pages 4 and 4A): feature operation and scoring", reviewed=True),
			excerpt("manual-parts", "PDF page 25 (printed page 20): parts list", reviewed=True),
			excerpt("manual-boards", "PDF pages 36, 37 and 40: auxiliary lamp driver and board parts lists", reviewed=False),
			excerpt("cabinet-wiring-p43", "PDF page 43: W-1186-16 cabinet wiring", reviewed=True),
			excerpt("playfield-wiring-p44", "PDF page 44: W-1192-33 playfield wiring, matrix, coils, flippers, G.I. drivers, A15 and lamp lists", reviewed=True),
			excerpt("playfield-wiring-p45", "PDF page 45: W-1255-3 auxiliary lamp harness", reviewed=True),
			excerpt("backbox-wiring-p46", "PDF page 46: W-1187-33 backbox wiring", reviewed=True),
			excerpt("aux-lamp-driver-p48", "PDF page 48: W-1207-12 auxiliary lamp driver A9 and feature display 6A1", reviewed=True),
		 ]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": CORPUS_URI, "revision": CORPUS_REVISION,
		 "sha256": "d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627", "known_working": True,
		 "locator": "vpx-standalone-scripts: " + CORPUS_PATH + "; solenoid callbacks 148-158, ball and trough set-up 244-253 and 487-512, flipper selection 397-450 and 586-608, Lampz bindings 3630-3864",
		 "license": "NOASSERTION", "attribution": "Authors credited in the script and repository contributors",
		 "excerpts": [excerpt("runtime-bindings", "v2.0.7 solenoid, switch, flipper and lamp bindings", reviewed=True, method="manual")]},
		{"id": TABLE_SCRIPT, "kind": "vpx_script", "uri": "external:vpx-sources/bally/elektra-1981/local-2020/Elektra (Bally 1981).vbs",
		 "sha256": OLD_TABLE_SCRIPT_SHA256, "acquired_at": "2026-12-04T13:03:51Z",
		 "locator": "The older 2020 table's embedded script (identical to its sidecar): SolCallback 18-38, switch subs 125-220, Lights() 250-304. That table gives no position.",
		 "license": "NOASSERTION", "attribution": "32assassin and VPX contributors",
		 "excerpts": [excerpt("runtime-bindings", "Older 2020 script bindings and its switch 32 defect", reviewed=True, method="manual")]},
		{"id": TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/elektra-1981/vpu-2.0.7/" + TABLE_FILE,
		 "sha256": TABLE_SHA256, "acquired_at": "2026-12-24T20:34:00Z",
		 "locator": (f"https://vpuniverse.com/files/file/14426-elektra-bally-1981-w-vr-room/, version 2.0.7, the table of the known-working script. vpxtool git:v0.33.3 extraction: {EXTRACTION_FILES} files, {EXTRACTION_BYTES} bytes; "
			f"canonical manifest of the folder with the table and its extraction {TABLE_MANIFEST}; playfield bounds left=0 top=0 right=952 bottom=1974. Its pictures Playfield.webp, Upper Playfield.webp and Lower Playfield.webp are board scans "
			"whose openings the photo register measures, and its lights confirm which insert belongs to which lamp number."),
		 "license": "NOASSERTION", "attribution": "UnclePaulie; the authors credited in the script"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION,
		 "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-04T13:35:02Z",
		 "locator": "Pinned LibPinMAME harness runs of elektra from empty NVRAM with PinMAME's default option switches: the ROM's solenoid test paired with its displayed numbers, its switch test over all 48 matrix positions, a scripted game, a lower-level game and a lower-level target-order and tilt game. Raw runs and scenario hashes are listed in the summary.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": TILT_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{TILT_SUMMARY}", "revision": PINMAME_REVISION,
		 "sha256": file_sha256(ROOT / TILT_SUMMARY), "acquired_at": "2026-12-24T20:39:38Z",
		 "locator": "Two runs of elektra from empty NVRAM with PinMAME's default option switches that tilt the machine while the lower ball is in play: which tilt lamp lights, and when it goes off. acquired_at is when the second run ended",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": AUX_SCAN, "kind": "rom_static_analysis", "uri": f"internal:{AUX_SCAN_SEED}", "revision": PINMAME_REVISION,
		 "sha256": file_sha256(ROOT / AUX_SCAN_SEED), "acquired_at": "2026-12-24T22:16:19Z",
		 "locator": "tools/by35_auxiliary_lamp_scan.py over the program ROMs of elektra and elektraa: the only loop that writes lamp data to the auxiliary board counts its selectors from 0 to 7. acquired_at is when the result was generated",
		 "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": "f17369b57ca2683db4d6ad2e0ee228ef8e156325", "acquired_at": "2026-12-24T13:39:06Z",
		 "locator": "Controller profile pinmame.by35 as last changed at the revision given: the public ranges, and the profile-local identities 1-4 for general illumination, which no controller output drives",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		*load(PHOTO_SOURCES)["sources"],
	]


def build_definition(places: Places) -> dict:
	inputs, outputs = build_inputs(places), build_outputs(places)
	if places.used != set(places.seed["positions"]):
		raise ValueError(f"positions of the seed that no device uses: {sorted(set(places.seed['positions']) - places.used)}")
	displays = []
	for index, (label, start, width) in enumerate(DISPLAYS):
		displays.append({
			"controller_index": index, "id": f"display.{index + 1}", "kind": "segment", "label": label,
			"physical_location": "cabinet_or_service", "provenance": provenance(CORE, MANUAL, RUNTIME),
			"segment_start": start, "spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "width": width,
		})
	mechanisms = [
		{"id": "mechanism.outhole", "label": "Outhole and two-ball trough", "kind": "kicker", "actuators": ["solenoid.7"], "sensors": ["switch.1", "switch.2"],
		 "behavior": "The ball trough is a slanted cut-out in the bare front wood under the apron. A drained ball rolls down a metal rail to its low end and rests on switch 1, whose white button stands there. Switch 2 is two leaf switches on one address, left and right of the outhole: the left one is worked by a wire at the ball rail, the right one by a wire bow that stands in the trough. The main game uses two balls (multiball), and the known-working script starts with 1 and 2 closed, one ball on 1 and one on 2. A recreation should close 2 whenever a second ball waits beside the one on 1. Output 7 swings a plastic arm that throws the ball at the low end into the shooter lane, on a credit and after each drain.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.top-saucer", "label": "Top saucer (lock)", "kind": "kicker", "actuators": ["solenoid.10"], "sensors": ["switch.4"],
		 "behavior": "Locks a ball when lit; making 4-5-6 lights the top saucer arrow. Locking a second ball in the other saucer releases both. In the harness the ball's arrival fired 10.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT)},
		{"id": "mechanism.right-saucer", "label": "Right saucer (lock)", "kind": "kicker", "actuators": ["solenoid.11"], "sensors": ["switch.3"],
		 "behavior": "Holds a ball captured after the left blue target cycle; making the center targets or repeating the cycle releases it. Top and right saucer captures together award an extra ball with self-test position 16 at 03 or 02 (at 02, 25,000 instead when same player shoots again is already lit) and 25,000 at 01.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT)},
		{"id": "mechanism.inline-drop-targets", "label": "In-line drop targets and captive-ball back target", "kind": "drop_target_bank", "actuators": ["solenoid.12"], "sensors": ["switch.18", "switch.19", "switch.20"],
		 "behavior": "Two in-line drop targets (18 front, 19 behind it) guard a captive ball and its back target 20. The first target lights 2X, the second 3X, the captive-ball target 5X. One coil (12) resets both drops.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.right-outlane-gate", "label": "Right outlane gate", "kind": "gate", "actuators": ["solenoid.17"], "sensors": [],
		 "behavior": "Making the middle three red targets the first time opens the gate (output 17), returning an outlane ball to play; the known-working script rotates its OutGate while 17 is on.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME)},
		{"id": "mechanism.flippers", "label": "Six flippers and the solenoid expander relay", "kind": "other",
		 "actuators": ["solenoid.19", "lamp.102", "solenoid.46", "solenoid.48"], "sensors": ["switch.5", "switch.17", "switch.82", "switch.84"],
		 "behavior": "K1 (19) enables the flippers. Each cabinet button powers its main flipper and, through an N.O. contact on that flipper, the top-level flipper on the same side. During the lower level, aux output 102 energises the solenoid expander relay, which moves the +43 V supply to the two lower-level flippers; the main and top flippers are then dead. The relay selects a pair inside what 46 and 48 stand for, so it is not recorded as gating them. Switch 17 is the lower flippers' E.O.S. input, and switch 5 a separate contact on the left button.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT)},
		{"id": "mechanism.lower-level", "label": "Lower level (mini playfield)", "kind": "other",
		 "actuators": ["solenoid.13", "lamp.118"], "sensors": ["switch.7", "switch.8", "switch.17", "switch.21", "switch.22", "switch.23", "switch.25", "switch.26", "switch.29", "switch.30", "switch.31"],
		 "behavior": "A fourth ball lives in the lower saucer (8). With enough Elektra units (10 at the default S14 OFF, 6 with S14 ON) a drain starts the lower level: top G.I. (63) goes off, lower G.I. (118) and the expander relay (102, part of the flipper mechanism) come on, and 13 serves the lower ball. The lower targets share addresses 21-23 and 29-31 with upper targets, the lower rollovers share 25/26 with the spinners, and 7 is the 2X target. With the option switches PinMAME defaults to (S14, S15, S16 and S24 OFF), the lower ball's return to 8 ends it: 7, 12 and 18 fire, 63 returns and 102 and 115-120 go off. Page 12 documents other settings: with S15 ON the lower outhole kicker serves the ball again until all Elektra time has run out, S15 OFF with S24 ON carries any remaining time to the next ball, and S16 ON keeps play going after time runs out until the ball drains.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT, IPDB)},
	]
	relationships = [
		{"id": "relationship.k1-gates-right-flippers", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.46", "provenance": provenance(MANUAL, SCRIPT)},
		{"id": "relationship.k1-gates-left-flippers", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.48", "provenance": provenance(MANUAL, SCRIPT)},
	]
	drivers = [
		{"id": "elektra", "description": "Elektra", "year": "1981", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "Production set of the machine: U2 857-04, U6 720-53 and the Squawk & Talk ROMs 857-01 to 857-03."},
		{"id": "elektraa", "clone_of": "elektra", "description": "Elektra (Free Play)", "year": "2004", "manufacturer": "Bally / Oliver", "flags": 0,
		 "physical_compatibility": "identical",
		 "variant_notes": "Oliver's free-play replacement for the U6 MPU ROM (7536fn.u6, rev. 1) with the same U2 game ROM and sound ROMs; it runs on the unmodified machine and changes no address."},
	]
	return {
		"conflicts": [],
		"controller": {"inversion_applied_by_emulator": True, "platform": "pinmame.by35"},
		"coverage": {
			"dimensions": {key: "validated" for key in (
				"address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming",
				"spatial_placement", "variant_coverage")},
			"missing": [],
			"status": "author_ready",
		},
		"displays": displays,
		"drivers": drivers,
		"format": "pinmame-machine-definition",
		"inputs": inputs,
		"knowledge": {"path": "knowledge/bally/elektra-1981.md", "status": "complete"},
		"machine": {
			"id": MACHINE_ID, "ipdb_id": 778, "kind": "physical_pinball", "manufacturer": "Bally", "model_number": "1248",
			"name": "Elektra", "opdb_id": "GRVld-MDE3l", "year": 1981,
			"playfield": {"height": places.seed["bounds"]["bottom"], "provenance": provenance(TABLE), "units": "vpx", "width": places.seed["bounds"]["right"]},
		},
		"mechanisms": mechanisms,
		"outputs": outputs,
		"relationships": relationships,
		"schema_version": 2,
		"sources": build_sources(),
	}


def render_json(document: dict) -> bytes:
	return (json.dumps(document, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def build_report(definition: dict, definition_bytes: bytes, places: Places) -> dict:
	placement_statuses: dict[str, int] = {}
	reasons: dict[str, int] = {}
	unplaced = []
	for d in definition["inputs"] + definition["outputs"] + definition["displays"]:
		spatial = d["spatial"]
		if spatial["status"] == "not_applicable":
			reasons[spatial["reason"]] = reasons.get(spatial["reason"], 0) + 1
			continue
		for placement in spatial["placements"]:
			status = placement["provenance"]["status"]
			placement_statuses[status] = placement_statuses.get(status, 0) + 1
			if status != "validated":
				unplaced.append(placement["id"])
	if unplaced:
		raise ValueError(f"positions without validation: {unplaced}")
	figure, lights = places.seed["figure_v"], places.seed["table_lights"]
	figure_errors = check_figure_v(figure, {name: tuple(point) for name, point in places.seed["positions"].items()})
	light_offsets = check_table_lights(places.seed)
	return {
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": definition["coverage"],
		"definition_sha256": hashlib.sha256(definition_bytes).hexdigest(),
		"figure_v": {
			"controls": len(figure["controls"]), "largest_control_error": round(max(figure_errors.values()), 4), "limit": figure["limit"], "page": figure["page"],
			"positions": sorted(figure["positions"]),
		},
		"format": "pinmame-spatial-audit",
		"machine_id": MACHINE_ID,
		"not_applicable_counts": dict(sorted(reasons.items())),
		"photo_register": bally_board_register.report(definition, places.register),
		"placement_status_counts": dict(sorted(placement_statuses.items())),
		"projection_disclosures": [
			{"class": "one reset coil placed at the middle between the openings of its two in-line drop targets", "devices": ["solenoid.12"]},
			{"class": "slingshot coils placed at the middle between the slots of the slingshot's two switches, where the kicker arm works", "devices": ["solenoid.8", "solenoid.9"]},
			{"class": "saucer coils placed at the holes of their saucers", "devices": ["solenoid.10", "solenoid.11", "solenoid.13"]},
			{"class": "outhole kicker placed at the low end of the ball trough, where its arm meets the ball", "devices": ["solenoid.7"]},
			{"class": "right outlane gate placed at the hole of the gate's shaft", "devices": ["solenoid.17"]},
			{"class": "flipper outputs placed at the shafts of their flippers; the end-of-stroke contacts of the lower pair at the same shafts", "devices": ["solenoid.46", "solenoid.48", "switch.17"]},
			{"class": "shared addresses: one placement per physical contact", "devices": [f"switch.{n}" for n in (2, 17, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 38, 39, 40)]},
			{"class": "the credit indicator placed at the wire hole beside its bracket", "devices": ["lamp.59"]},
		],
		"promotion_decision": "Promoted: photographs of real boards confirm or give every placement, and no used playfield device is unplaced.",
		"raised_parts": places.raised,
		"raised_parts_stability": {"focal_change": photo_camera_stability.FOCAL_CHANGE, "limit": places.cameras["limit"], "no_evidence": {name: part["no_evidence"] for name, part in places.cameras["parts"].items() if "no_evidence" in part}, "parts": places.stability},
		"source_hashes": {
			"camera_seed_sha256": file_sha256(CAMERA_SEED),
			"manual_sha256": MANUAL_SHA256,
			"photo_manifest_sha256": PHOTO_MANIFEST,
			"photo_reads_manifest_sha256": READS_MANIFEST,
			"photo_second_reads_manifest_sha256": SECOND_READS_MANIFEST,
			"photo_register_seed_sha256": file_sha256(REGISTER_SEED),
			"photographs": {source["id"]: source["sha256"] for source in definition["sources"] if source["id"].startswith("photo.")},
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED),
			"vpx_folder_manifest_sha256": TABLE_MANIFEST,
			"vpx_table_sha256": TABLE_SHA256,
		},
		"table_lights": {"exchanged": sorted(map(int, places.seed["table_lights_exchanged"])), "lamps": len(lights), "largest_offset": round(max(light_offsets.values()), 4), "raised_board_shift": places.seed["table_light_shift"], "without_a_light": ["lamp.51"]},
		"target_slots": {"ends": {name: list(places.marks[name]) for row in places.seed["target_slots"].values() for name in row["ends"]}, "targets": places.slots},
		"transformation": "The table's playfield picture covers its bounds of 952 by 1974 units edge to edge, so a hole's pixel over the picture's size is its normalized place. Measured positions are rounded to three decimals.",
		"unplaced_physical_devices": [],
		"version": 1,
		"wire_colors": places.seed["wire_colors"],
	}


def render_report_md(report: dict) -> bytes:
	figure, lights, raised, hashes = report["figure_v"], report["table_lights"], report["raised_parts"], report["source_hashes"]
	stable = report["raised_parts_stability"]
	slots = report["target_slots"]
	lines = [
		"# Elektra (Bally 1981) spatial audit",
		"",
		"Coverage: **author ready**. " + report["promotion_decision"],
		"",
		f"The machine definition is `{report['definition_sha256']}`, the spatial seed `{hashes['spatial_seed_sha256']}`, the retained table 2.0.7 `{hashes['vpx_table_sha256']}` and the manual `{hashes['manual_sha256']}`. "
		f"The folders of the photographs, of their readings and of the table have the manifests `{hashes['photo_manifest_sha256']}`, `{hashes['photo_reads_manifest_sha256']}` and `{hashes['vpx_folder_manifest_sha256']}`.",
		"",
		report["transformation"],
		"",
		"Placements: " + ", ".join(f"{v} {k}" for k, v in report["placement_status_counts"].items()) + ". Not applicable: " + ", ".join(f"{k} {v}" for k, v in report["not_applicable_counts"].items()) + ".",
		"",
		"Elektra has three boards. The main one lies in the frame of the playfield picture. The raised rear board and the lower level stand 69 units above and 79 units below it and were photographed out of the machine. "
		"The manual's Figure V, which draws all three in place, puts them into the main board's frame.",
		"",
		"## Figure V, the frame of the raised and lower boards",
		"",
		f"The drawing ({figure['page']}) is fitted on {figure['controls']} symbols whose openings the photographs of the main board measure; the fit puts each within {figure['largest_control_error']} of its opening, with a limit of {figure['limit']}. "
		f"It gives {len(figure['positions'])} positions, nearly all on the raised rear board and on the lower level: " + ", ".join(f"`{name.removeprefix('placement.')}`" for name in figure["positions"]) + ". "
		"Each is confirmed by photographs of its board or, with its height, by the cameras below; the photographs of one board also fix the boards' other holes and sockets against these positions.",
		"",
		*bally_board_register.report_lines(report["photo_register"], REGISTER_SEED.relative_to(ROOT).as_posix(), "They confirm {confirmed} of the positions that Figure V gives and measure {measured} more."),
		"The page under-e owes its largest leave-one-out error to the step in the board's left edge, which lies far beyond the other controls once it is left out; no other control of that page misses by more than the limit.",
		"",
		"## Parts that stand above a board, and the boards in place",
		"",
		f"`{CAMERA_SEED.relative_to(ROOT).as_posix()}` solves the cameras of four photographs of assembled playfields from inserts, stars, slots and socket holes on all three levels. They show the raised and the lower board where they belong in the machine, "
		f"so they also test the frame that Figure V gives. A fifth photograph, of a main board out of its machine, shows the five left targets. With a limit of {raised['limit']}:",
		"",
		"| Part | Place | Height | From the recorded position | Read error (px) | Worst case | Worst mixture | Heights |",
		"|---|---|---|---|---|---|---|---|",
		*(f"| {name} | {item['x']}, {item['y']} | {item['height']} | {item.get('offset', 'gives the position')} | {test['read_error_pixels']} | {test['worst']} | {test['mixed']} | {test['lowest']} to {test['highest']} |" for name, item, test in ((name, item, stable["parts"][name]) for name, item in sorted(raised["parts"].items()))),
		"",
		f"The last four columns test how much a place owes to the lens and to the reads. Every camera is solved again with a focal length {stable['focal_change']:.0%} shorter and longer than its best one, each with and without distortion, and every part is located with all combinations of these cameras. "
		"Every part was read twice on every photograph, the second time without knowledge of the first reads. The read error is the largest distance between the two reads of the part on one photograph, and at least one pixel. "
		"The worst case is the largest distance from the recorded position with all reads of the part moved by that error at once, in the worst directions. The worst mixture is the largest one over every mixture of the two sets of reads, and the heights are those of the mixtures. "
		f"No part comes out more than {-STANDING[0]} units below or {STANDING[1]} above its own board.",
		"",
		"These parts fail the worst case, so no position rests on their cameras:",
		"",
		*(f"- {name}, up to {stable['parts'][name]['worst']} away: {reason}" for name, reason in stable["no_evidence"].items()),
		"- The flipper shafts, which are therefore not in the table. The upper left one, which two photographs show, came out up to .091 away with reads moved by two pixels, and the heights of all five changed by 45 to 120 units with the lens alone. Each shaft is placed on photographs of two bare boards.",
		"",
		"## Targets that share a slot",
		"",
		f"The five left targets stand in one long slot of the main board, and the three upper targets in one of the raised board. Bare boards show both slots. Their ends, measured on at least two boards each, are {', '.join(f'`{name}` ({x}, {y})' for name, (x, y) in slots['ends'].items())}. "
		"The targets of a row are alike and Figure V draws them at even distances, so each stands in the middle of its share of the slot:",
		"",
		"| Target | Its share of the slot | From Figure V's drawing |",
		"|---|---|---|",
		*(f"| `{name.removeprefix('placement.')}` | {item['x']}, {item['y']} | {item['figure_v_offset']} |" for name, item in slots["targets"].items()),
		"",
		"The slot gives the positions of the left targets. Figure V draws all five about .015 further right, outside its own controls, while the cameras put them within .006 of the slot's shares. The upper targets keep the positions that Figure V gives. "
		"On the photographs used, separate readings of an end are at most 3 pixels apart. Both readings had a small, dark photograph of a third main board (playfield-c) without enlargement and put the left slot's front end there about 20 pixels too far to the rear, .026 of the board; those reads are not used. "
		"Enlarged and brightened, that photograph shows both ends within two pixels of where the register expects them. That look knew the expected place, so it is no measurement either.",
		"",
		"## Which lamp is under which insert",
		"",
		f"The insert texts and the names on the manual's lamp sheets settle most lamps. As a check, all but two of the {lights['lamps']} lights that the known-working table binds to a playfield lamp number lie nearest that lamp's socket, at most {lights['largest_offset']} away; "
		f"the lights of lamps {' and '.join(map(str, lights['exchanged']))} lie at each other's sockets (next section). "
		f"The table draws the parts on the raised board with one offset of ({lights['raised_board_shift']['x']}, {lights['raised_board_shift']['y']}), which the check removes. Lamp 51 has no light in the table; its insert prints SPECIAL WHEN LIT and is the only bonus insert left over.",
		"",
		"Lamps 9 and 25 (A and B ELEKTRA) are backbox lamps. Both scripts light the shooter-lane rollover stars with them, and the known-working script lights the lower-level stars with 102 and 118. Those are proxies and give no position.",
		"",
		"The stars of the six rollover buttons on the raised board bear no numbers. The lamp sheet puts #1 (lamp 14) in the left lane, whose three buttons are switch 28. In every retained playing run the ROM moves one lit star around the closed ring #1 to #6 and back to #1, in either direction, "
		"and in the short animation that it plays after power-up and when a game starts it runs one light over #4, #5, #6 and another over #1, #2, #3, one step later, as two units of three. Two units of three with #1 in the left lane are the left lane for #1 to #3 and the right lane for #4 to #6, and a ring without jumps needs #3 beside #4 and #6 beside #1 at the ends of the lanes. "
		"That leaves one choice, whether #1 is at the front or at the rear of the left lane. Both scripts have it at the front, and the project takes runtime bindings from the known-working script; no photograph retained here shows the wires of these sockets well enough to read them.",
		"",
		"## The right side of the lower level",
		"",
		"The arrow inserts of the lower level print 1, 2, 3 from front to rear on the left and 4, 5, 6 from rear to front on the right. Figure V numbers the right targets 29, 30, 31 from front to rear instead, and both tables bind the right targets and arrows that way, which puts #4 and #6 at each other's places. "
		"Photographs of two real machines settle it. The wires at the sockets and at the targets are those that the manual's sheets give to the numbers printed on the inserts, and on the left side, where nothing is in doubt, they agree too:",
		"",
		"| Photograph | Place | Wire seen | Code | Recorded there | Confidence |",
		"|---|---|---|---|---|---|",
		*(f"| {photograph['photo'].removeprefix('photo.elektra.')} | {read['feature']} | {read['seen']} | {read['wire']} | `{name.removeprefix('placement.')}` | {read['confidence']} |" for photograph in report["wire_colors"]["photographs"] for name, read in photograph["reads"].items()),
		"",
		"A second reading of the same enlargements, made without the recorded wires, found the same colours at all six arrows and at the middle and front right targets, except that it left open whether the tracer at the middle right arrow is cream or yellow. It could not read the returns of the other four targets, so those rest on one reading; "
		"the front right target alone, with 65 and not 60, already excludes the order of Figure V.",
		"",
		"The definition therefore has switch 29 and lamp 69 at the rear and switch 31 and lamp 101 at the front. The ROM lights 69, 85 and 101 for 29, 30 and 31. A table that exchanges both pairs therefore still lights the arrow beside the target that was hit, and only the printed numbers give the error away.",
		"",
		"## General illumination",
		"",
		"No sheet counts the bulbs. The 39 placements of lamp output 63 and the 14 of 118 are the sockets that belong to no lamp circuit: 24 on the main board, 15 on the raised rear board and 14 on the lower one. The register finds each on photographs of at least two boards.",
		"",
		"## Projections",
		"",
	]
	for item in report["projection_disclosures"]:
		lines.append(f"- {item['class']}: {', '.join('`' + d + '`' for d in item['devices'])}")
	lines += [
		"",
		"Retained evidence: `manuals/by-machine/bally.elektra.1981/` for the manual and the photographs in `pinside/`; `vpx-sources/bally/elektra-1981/vpu-2.0.7/` for the table and its extraction; "
		f"`review-artifacts/elektra-1981/photo-reads/` for the complete readings of the photographs with the readers' instructions, and `photo-reads-second/` beside it, with the manifest `{hashes['photo_second_reads_manifest_sha256']}`, for the second readings.",
		"",
	]
	return "\n".join(lines).encode("utf-8")


def artifacts() -> dict[Path, bytes]:
	places = Places(load(SPATIAL_SEED))
	definition = build_definition(places)
	definition_bytes = render_json(definition)
	report = build_report(definition, definition_bytes, places)
	return {
		AUTHOR_READY_PATH: definition_bytes,
		KNOWLEDGE_PATH: KNOWLEDGE_SEED.read_bytes(),
		REPORT_JSON: render_json(report),
		REPORT_MD: render_report_md(report),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true", help="refuse drift and write nothing")
	args = parser.parse_args()
	outputs = artifacts()
	if args.check:
		drift = [path for path, data in outputs.items() if not path.is_file() or path.read_bytes() != data]
		if drift:
			raise SystemExit("Elektra artifact drift: " + ", ".join(p.relative_to(ROOT).as_posix() for p in drift))
		print("Elektra artifacts are current")
		return 0
	for path, data in outputs.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

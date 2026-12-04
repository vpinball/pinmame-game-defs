#!/usr/bin/env python3
"""Deterministic curator for Bally Elektra (1981).

Regenerates the Elektra definition, its knowledge note and its spatial blocker report from the
tables below and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected.

    python tools/curate_elektra.py            # write the artifacts
    python tools/curate_elektra.py --check    # refuse drift, write nothing
    python tools/curate_elektra.py --seed <extraction>   # rebuild the spatial seed from the retained table

Authority follows the runbook: the game #1248 manual and its schematic sheets for construction and
wiring, the ROM's own solenoid and switch tests (pinned LibPinMAME harness, summarised in
``evidence/runtime/by35/elektra-1981-harness.json``) for the printed-to-public pairing, the
known-working v2.0.7 script for runtime bindings, pinned PinMAME for topology, and the retained
2020 table for positions. ``tests/test_elektra.py`` rechecks the seed and the runtime summary
against the retained evidence when it is present.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402
from pinmame_game_defs.spatial import _round_point  # noqa: E402

MACHINE_ID = "bally.elektra.1981"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "elektra-1981.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "elektra-1981.json"
KNOWLEDGE_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-knowledge.md"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "elektra-1981.md"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "bally" / "elektra-1981-spatial.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "elektra-1981.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "elektra-1981.md"
RUNTIME_SUMMARY = "evidence/runtime/by35/elektra-1981-harness.json"
EXCERPT_DIR = "evidence/excerpts/bally.elektra.1981"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"
CORPUS_PATH = "Elektra (Bally 1981) w VR Room v2.0.7/Elektra (Bally 1981) w VR Room v2.0.7.vbs"
CORPUS_URI = f"https://github.com/jsm174/vpx-standalone-scripts/blob/{CORPUS_REVISION}/{quote(CORPUS_PATH, safe='/')}"
MANUAL_FILE = "Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf"
TABLE_SHA256 = "e9aa906861dc732eefed539aa659bdfa7188c0c34b60d4e4def8fd1b1b9c1987"
TABLE_SCRIPT_SHA256 = "6e8f5abfd48ccfc09c5d546dec65dc4774f7e6759f97c03ec0d4fbc66a0d7647"
DIRECTB2S_SHA256 = "b620b1cef6de6ce50c4466c1ae25ca67f6bd26b1040478fe69d8c7cb6c55674e"
EXTRACTION_FILES = 867
EXTRACTION_BYTES = 40515267

CORE = "pinmame.core.46e1a01a0f73"
IPDB = "ipdb.778"
MANUAL = "manual.bally.elektra.1981"
SCRIPT = "vpx-script.d418424c6fd27be3"
TABLE_SCRIPT = "vpx-script.elektra.2020"
TABLE = "vpx-table.elektra.2020"
RUNTIME = "runtime.elektra.harness"

# ---------------------------------------------------------------------------------------------
# Switch matrix. Public = 8 * column + row + 1 (columns ST0-ST5, rows I0-I7).
# The playfield sheet (W-1192-33) wires ST0-ST4 on A4J2-1..5 and ST5 on A4J4-8, returns I0-I7 on
# A4J2-8..15; the cabinet sheet (W-1186-16) carries ST0/ST1 on A4J3-2/3 and I0-I7 on A4J3-9..16.
PF_STROBES = {0: ("51", "A4J2-1"), 1: ("70", "A4J2-2"), 2: ("93", "A4J2-3"), 3: ("53", "A4J2-4"), 4: ("31", "A4J2-5"), 5: ("72", "A4J4-8")}
PF_RETURNS = {0: ("54", "A4J2-8"), 1: ("63", "A4J2-9"), 2: ("57", "A4J2-10"), 3: ("78", "A4J2-11"), 4: ("60", "A4J2-12"), 5: ("56", "A4J2-13"), 6: ("65", "A4J2-14"), 7: ("52", "A4J2-15")}
CAB_STROBES = {0: ("13", "A4J3-2"), 1: ("14", "A4J3-3")}
CAB_RETURNS = {0: ("15", "A4J3-9"), 1: ("65", "A4J3-10"), 2: ("20", "A4J3-11"), 3: ("21", "A4J3-12"), 4: ("23", "A4J3-13"), 5: ("25", "A4J3-14"), 6: ("27", "A4J3-15"), 7: ("30", "A4J3-16")}

# public -> (manual label, quantity, VPX objects, cabinet?, note)
SWITCHES = {
	1: ("Outhole", None, ["Kicker.Drain"], False, None),
	2: ("Left and right of outhole", 2, [], False, "The manual names two contacts beside the outhole on this one address. Neither retained table models them as playfield objects (the known-working script maps the trough position it calls BallRelease to 2), so they are unplaced."),
	3: ("Right saucer", None, ["Kicker.SW03"], False, None),
	4: ("Top saucer", None, ["Kicker.SW04"], False, None),
	5: ("Left flipper button", None, [], True, "A separate contact on the left flipper button, wired from ST0 (A4J3-2) to I4 (A4J3-13) as LEFT FLIPPER BUTTON SWITCH on the cabinet sheet; it is not the flipper power contact. The rules use it to rotate the flashing left blue target. PinMAME does not copy the synthetic flipper column into the matrix, so a consumer must assert 5 together with 84; the known-working script does."),
	6: ("Credit button", None, [], True, "Cabinet sheet CREDIT RESET, ST0 to I5 through CR4."),
	7: ("2X bonus target (lower level)", None, ["HitTarget.SW07"], False, None),
	8: ("Saucer (lower level)", None, ["Kicker.SW08"], False, "The lower level's own ball rests here between lower-level plays; both scripts start with 8 closed."),
	9: ("Coin III (right)", None, [], True, None),
	10: ("Coin I (left)", None, [], True, None),
	11: ("Coin II (middle)", None, [], True, None),
	12: ("Shooter lane rollover", None, ["Trigger.SW12"], False, None),
	13: ("Right outlane", None, ["Trigger.SW13"], False, None),
	14: ("Left outlane", None, ["Trigger.SW14"], False, None),
	15: ("Tilt", 3, [], True, "The manual prints TILT (3) and names three normally open tilts on page 5: a panel tilt on the bottom of the playfield panel, a plumb bob on the left side of the cabinet near the front door, and a ball tilt above the plumb bob. The playfield sheet draws the panel contact at ST1/I6, from A4J2-2 (wire 70) to A4J2-14 (wire 65); the structured wiring gives the cabinet pair; the cabinet sheet feeds TILT PLUMB BOB and TILT ROLL CAGE together from ST1 through CR10, with C1 .05 across the pair. Figure V draws one 15 callout in its cabinet group and a second at the lower right below the playfield. No table models the panel tilt, so the address is unplaced."),
	16: ("Slam", 2, [], True, "The cabinet sheet draws two SLAM contacts on ST1/I7, through CR12 and CR11."),
	17: ("Flippers E.O.S. (lower level)", 2, ["Flipper.LeftFlipperLower", "Flipper.RightFlipperLower"], False, "A matrix input, unlike the main flippers' N.C. E.O.S. contacts, which the playfield sheet draws across one winding of each main coil. The playfield sheet draws one matrix cell, and Figure V draws a 17 callout at each lower-level flipper. The placements project the two contacts to the lower-level flipper centres."),
	18: ("1st inline drop target", None, ["HitTarget.SW18"], False, None),
	19: ("2nd inline drop target", None, ["HitTarget.SW19"], False, None),
	20: ("Inline back target", None, ["HitTarget.SW20"], False, "The captive-ball target behind the two in-line drop targets."),
	21: ("#1 top target & lower level #1 target", 2, ["HitTarget.SW21U", "HitTarget.SW21L"], False, "One contact on the top panel and one on the lower level share the address."),
	22: ("#2 top target & lower level #2 target", 2, ["HitTarget.SW22U", "HitTarget.SW22L"], False, "One contact on the top panel and one on the lower level share the address."),
	23: ("#3 top target & lower level #3 target", 2, ["HitTarget.SW23U", "HitTarget.SW23L"], False, "One contact on the top panel and one on the lower level share the address."),
	24: ("Special rollover button", None, ["Trigger.SW24"], False, None),
	25: ("Right spinner & lower level right R.O. button", 2, ["Spinner.Spinner2", "Trigger.SW25L"], False, "The right spinner and the lower level's right rollover button share the address."),
	26: ("Left spinner & lower level left R.O. button", 2, ["Spinner.Spinner1", "Trigger.SW26L"], False, "The left spinner and the lower level's left rollover button share the address. Spinner assembly ASE-2250-101 (panel parts list). The known-working v2.0.7 script pulses 25 from its left spinner as well as from its right one, a defect of that table; the switch table, Figure V and the retained 2020 script put the left spinner on 26."),
	27: ("Top right 3 R.O. buttons", 3, ["Trigger.SW27A", "Trigger.SW27B", "Trigger.SW27C"], False, None),
	28: ("Top left 3 R.O. buttons", 3, ["Trigger.SW28A", "Trigger.SW28B", "Trigger.SW28C"], False, None),
	29: ("Middle #1 target (L) & lower level #4 target", 2, ["HitTarget.SW29", "HitTarget.SW29L"], False, "One middle-level target and one lower-level target share the address."),
	30: ("Middle #2 target & lower level #5 target", 2, ["HitTarget.SW30", "HitTarget.SW30L"], False, "One middle-level target and one lower-level target share the address."),
	31: ("Middle #3 target (R) & lower level #6 target", 2, ["HitTarget.SW31", "HitTarget.SW31L"], False, "One middle-level target and one lower-level target share the address."),
	32: ("10 point rebound", 2, ["Wall.SW32/edge-1", "Wall.SW32/edge-2"], False, "Two rebound contacts on one address. The retained 2020 table models them as one wall with two slingshot edges and its SW32_Slingshot sub pulses switch 23 instead of 32, a defect of that table; the known-working script pulses 32 from both rubbers. Each placement is the midpoint of one of the wall's two slingshot-flagged edges, one per rebound."),
	33: ("Left side #1 target (bottom)", None, ["HitTarget.sw33"], False, None),
	34: ("Left side #2 target", None, ["HitTarget.sw34"], False, None),
	35: ("Left side #3 target", None, ["HitTarget.sw35"], False, None),
	36: ("Left side #4 target", None, ["HitTarget.sw36"], False, None),
	37: ("Left side #5 target (top)", None, ["HitTarget.sw37"], False, None),
	38: ("Top shooter lane R.O. button", 2, ["Trigger.SW38A", "Trigger.SW38B"], False, None),
	39: ("Right slingshot", None, ["Wall.RightSlingShot"], False, None),
	40: ("Left slingshot", None, ["Wall.LeftSlingShot"], False, None),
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
}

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

# public -> (label, printed test number, part, kind, wiring, VPX objects, cabinet?, note)
SOLENOIDS = {
	6: ("Knocker", "01", "AR-26-1200", "coil", {"drive_wire": "85", "drive_connection": "A3J2-5", "power_wire": "40", "power_connection": "A2J2-4"}, [], True, "Cabinet sheet KNOCKER, +43 VDC wire 40 from A2J2-4."),
	10: ("Top saucer", "02", "AO-27-1300", "coil", {"drive_wire": "78", "drive_connection": "A3J5-11"}, ["Kicker.SW04"], False, None),
	11: ("Right saucer", "03", "AO-27-1300", "coil", {"drive_wire": "71", "drive_connection": "A3J5-9"}, ["Kicker.SW03"], False, None),
	8: ("Left slingshot", "04", "AO-26-1200", "coil", {"drive_wire": "85", "drive_connection": "A3J5-10"}, ["Wall.LeftSlingShot"], False, "The playfield sheet takes wire 85 to the top of this coil, not its bottom, unlike every other coil in the group."),
	9: ("Right slingshot", "05", "AO-26-1200", "coil", {"drive_wire": "80", "drive_connection": "A3J5-12"}, ["Wall.RightSlingShot"], False, None),
	12: ("Inline drop target reset", "06", "NO-26-1900", "coil", {"drive_wire": "74", "drive_connection": "A3J5-15"}, ["HitTarget.SW18", "HitTarget.SW19"], False, "One reset coil for both in-line targets; the placement is the midpoint of the two targets, not a measured coil position."),
	7: ("Outhole kicker", "07", "AO-27-1300", "coil", {"drive_wire": "95", "drive_connection": "A3J1-5"}, ["Kicker.BallRelease"], False, "Figure V draws solenoid 07 at the lower right of the outhole area, beside the shooter lane, and both retained scripts fire output 7 from their BallRelease kicker there; the placement is the 2020 table's BallRelease. The parts list gives one part number for the upper and lower playfield outhole kickers."),
	13: ("Lower level saucer", "08", "AO-27-1300", "coil", {"drive_wire": "67", "drive_connection": "A3J5-13"}, ["Kicker.SW08"], False, "Fires once when the lower level starts and serves the lower ball (one pulse in both lower-level harness runs)."),
	17: ("Right outlane gate", "09", "GA-34-4000", "coil", {"drive_wire": "81", "drive_connection": "A3J5-7"}, ["Flipper.OutGate"], False, "Opens when the middle red targets are made (gameplay: switch 31 fired 17). The placement is the retained table's invisible OutGate flipper."),
	18: ("Coin lockout door", "10", "FO-36-7000", "coil", {"drive_wire": "36", "drive_connection": "A3J2-8", "power_wire": "40", "power_connection": "A2J2-4"}, [], True, "Cabinet sheet COIN LOCK OUT coil L1 with CR1. The known-working v2.0.7 table binds output 18 to its backglass lights (SolBGGI); that is a visual proxy of the table, not this machine's wiring."),
	19: ("K1 relay (flipper enable)", "11", None, "relay", {"driver_transistor": "Q15", "control_connection": "A3J4-8", "power_connection": "A3J3-5", "nominal_voltage_v": 43, "voltage_type": "dc"}, [], True, "K1 FLIPPER ENABLE RLY on the solenoid driver A3 (W-1183-37c): PB6, FLIPPER DISABLE CONT. 1 on A3J4-8, drives it through U4 and Q15 from the 43 VDC line on A3J3-5. Its LEFT and RIGHT FLIPPER SW. contacts join the cabinet flipper buttons (A3J2-2, A3J2-1) to the flipper coil lines (A3J1-8, A3J1-9). The 2020 table binds it to vpmNudge.SolGameOn."),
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
# Retained 2020 table light per playfield lamp (bound by name in its Lights() table).
LAMP_OBJECTS = {n: [f"Light.L{n}"] for n in (
	1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 26, 28, 30, 31,
	33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 46, 49, 50, 52, 53, 54, 55, 56, 59, 60, 62,
	65, 66, 67, 68, 69, 70, 81, 82, 83, 84, 85, 86, 97, 98, 99, 100, 101, 113, 114, 115)}
LAMP_OBJECTS[53].append("Light.L53a")
# Of those lights only these show a bulb mesh, so only they place a lamp. The rest are insert
# overlays (or, for L59, a bulb light with no bulb drawn): they mark the insert, not the socket, and
# are listed in the spatial report for reference only.
BULB_LAMPS = (7, 23, 39)
CLOUD_AND_RUNUP = {9, 25, 41, 57, 71, 87, 103, 119}
LAMP_NOTES = {
	9: "Backbox Elektra run-up insert (two bulbs on the insert drawing, wire 50). Both scripts light the shooter-lane rollover stars (pstar38a in v2.0.7, L9 at SW38A in the 2020 table) with this lamp; that is a playfield proxy, not the lamp's location.",
	25: "Backbox Elektra run-up insert (two bulbs, wire 48). Both scripts light the second shooter-lane rollover star with this lamp; that is a playfield proxy.",
	41: "Backbox Elektra run-up insert (two bulbs, wire 30).",
	57: "Backbox Elektra run-up insert (two bulbs, wire 91).",
	11: "A5J2-21 on the backbox insert sheet. The A5 sheet draws SCR Q3 to both A5J2-21 (SHOOT AGAIN) and A5J1-26, which it and the playfield sheet print N/U (wire 91 on the playfield sheet).",
	14: "Top panel rollover button.",
	43: "Playfield shoot-again insert; the 2020 script comments it as lit on both the playfield and the backglass, and no backbox row names it.",
	51: "Named on the playfield sheet, but neither retained script binds it to a table object, so it is unplaced.",
	53: "The retained 2020 script binds two lights to this lamp, L53 at the special rollover button and L53a near the apron; no sheet names a second socket. Both are insert overlays, so the lamp is unplaced.",
	62: "The playfield sheet, the backbox A5 J2 block and the panel plug print wire 96 at A5J2-7; the backbox insert lamp list prints 91. The structured wire follows the three agreeing readings.",
}

DISPLAYS = [
	("Player 1", 1, 7), ("Player 2", 9, 7), ("Player 3", 17, 7), ("Player 4", 25, 7),
	("Credits", 35, 2), ("Match and ball in play", 38, 2), ("Elektra units feature display", 44, 2),
]


def provenance(*refs: str, status: str = "candidate") -> dict:
	return {"source_refs": list(dict.fromkeys(refs)), "status": status}


def not_applicable(reason: str, *refs: str, status: str = "validated") -> dict:
	return {"provenance": provenance(*refs, status=status), "reason": reason, "status": "not_applicable"}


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


class Placer:
	def __init__(self, seed: dict) -> None:
		self.seed = seed
		self.bounds = seed["bounds"]
		self.used: set[str] = set()

	def point(self, names: list[str]) -> tuple[float, float]:
		xs, ys = [], []
		for name in names:
			x, y = self.seed["objects"][name]
			xs.append(x)
			ys.append(y)
			self.used.add(name)
		x = sum(xs) / len(xs)
		y = sum(ys) / len(ys)
		nx = (x - self.bounds["left"]) / (self.bounds["right"] - self.bounds["left"])
		ny = (y - self.bounds["top"]) / (self.bounds["bottom"] - self.bounds["top"])
		if not (0 <= nx <= 1 and 0 <= ny <= 1):
			raise ValueError(f"object outside the playfield: {names}")
		return _round_point(nx), _round_point(ny)

	def spatial(self, device_id: str, groups: list[list[str]], role: str) -> dict:
		placements = []
		for index, names in enumerate(groups, 1):
			x, y = self.point(names)
			placements.append({
				"id": f"placement.{device_id}.{index}",
				"provenance": provenance(TABLE, TABLE_SCRIPT, MANUAL, status="observed"),
				"role": role,
				"space": "playfield",
				"x": x,
				"y": y,
			})
		return {"placements": placements, "status": "observed"}


def build_inputs(placer: Placer) -> list[dict]:
	inputs = []
	for address in (-7, -6, -5):
		label = {-7: "Self test", -6: "CPU diagnostic", -5: "Sound diagnostic"}[address]
		refs = (CORE, MANUAL)
		d = device("switch", address, label, "switch", "used", provenance(*refs, status="validated" if address == -7 else "observed"))
		d["normally_closed"] = False
		d["physical"] = {"switch_type": "button", "part_number": "E-658-1"} if address == -5 else {}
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
			label, quantity, objects, cabinet, note = SWITCHES[address]
			refs = (MANUAL, RUNTIME, CORE) + ((SCRIPT, TABLE_SCRIPT) if address in (5, 26, 32) else ())
			d = device("switch", address, label, "switch", "used", provenance(*refs, status="validated"))
			d["aliases"] += [{"namespace": "vpe-legacy.switch", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % address})
			d["normally_closed"] = False
			strobes, returns = (CAB_STROBES, CAB_RETURNS) if cabinet and column in CAB_STROBES else (PF_STROBES, PF_RETURNS)
			d["wiring"] = {
				"board": "A4 MPU switch matrix",
				"drive_wire": strobes[column][0], "drive_connection": strobes[column][1],
				"return_wire": returns[row][0], "return_connection": returns[row][1],
			}
			physical = {"switch_type": "button" if address in (5, 6) else "tilt" if address in (15, 16) else "leaf" if address in (9, 10, 11) else "unknown"}
			if address in (9, 10, 11):
				physical["switch_type"] = "microswitch"
			if quantity:
				physical["quantity"] = quantity
			if address in SWITCH_PARTS:
				field, number = SWITCH_PARTS[address]
				physical[field] = number
			note = " ".join(text for text in (note, SWITCH_PART_NOTES.get(address)) if text)
			if note:
				physical["notes"] = note
			d["physical"] = physical
			# Switch 15's panel tilt sits under the playfield and has no position, so it stays unplaced.
			if cabinet and address != 15:
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			elif objects:
				d["spatial"] = placer.spatial(d["id"], [[name] for name in objects], "sensor")
				if address == 17:
					d["spatial"]["placements"][0]["provenance"]["status"] = "candidate"
					d["spatial"]["placements"][1]["provenance"]["status"] = "candidate"
		else:
			d = device("switch", address, f"Sixth-column position {address}", "virtual", "unused", provenance(CORE, MANUAL, RUNTIME, status="validated"))
			d["physical"] = {"notes": "Column ST5 (wire 72, A4J4-8) is the PB7 line that also strobes the Elektra feature display. The playfield sheet's matrix grid draws a switch symbol in each ST5 cell but names none, and no sheet wires a contact there; the ROM's switch test shows nothing for 41-48."}
			d["spatial"] = not_applicable("unused", MANUAL, RUNTIME)
		inputs.append(d)
	for address in (81, 83, 85, 86, 87, 88):
		d = device("switch", address, f"Unused flipper column bit {address}", "virtual", "unused", provenance(CORE, status="validated"))
		d["physical"] = {"notes": "PinMAME publishes its whole synthetic flipper column at 81-88. Elektra's FLIP_SW(FLIP_L) declares only the lower left and right button positions (84, 82), and the ROM reads its six-column matrix, so nothing reads this position."}
		d["spatial"] = not_applicable("unused", CORE)
		inputs.append(d)
	for address, side in ((82, "Right"), (84, "Left")):
		d = device("switch", address, f"{side} flipper button", "switch", "used", provenance(CORE, RUNTIME, MANUAL, SCRIPT, status="validated"))
		d["normally_closed"] = False
		d["physical"] = {"switch_type": "button", "notes": f"PinMAME's synthetic flipper column. The {side.lower()} cabinet button's power contact ({'A3J2-1, wire 10' if side == 'Right' else 'A3J2-2, wire 20'}, to A2J2-2 wire 70) switches the flipper coils directly; holding {address} fires {'45/46' if side == 'Right' else '47/48'}."}
		if address == 84:
			d["physical"]["notes"] += " Assert matrix switch 5 together with it."
		d["spatial"] = not_applicable("cabinet_or_service", CORE, MANUAL)
		inputs.append(d)
	for address in range(1, 33):
		label = DIPS.get(address)
		if label is None:
			chute, first = (1, 1) if address <= 5 else (3, 9) if 9 <= address <= 13 else (2, 17) if 17 <= address <= 20 else (None, None)
			label = f"Coin chute {chute} credits bit {address - first + 1}"
		d = device("dip", address, label, "dip_switch", "used", provenance(MANUAL, CORE, status="observed"))
		d["aliases"].append({"namespace": "manual.address", "value": f"S{address}"})
		d["physical"] = {"switch_type": "dip"}
		d["spatial"] = not_applicable("dip_switch", MANUAL)
		inputs.append(d)
	return inputs


def build_outputs(placer: Placer) -> list[dict]:
	outputs = []
	for address in list(range(1, 16)) + list(range(17, 21)) + [45, 46, 47, 48]:
		if address in SOLENOIDS:
			label, test, part, kind, wiring, objects, cabinet, note = SOLENOIDS[address]
			d = device("solenoid", address, label, kind, "used", provenance(MANUAL, RUNTIME, SCRIPT, status="validated"))
			d["aliases"] += [{"namespace": "vpe-legacy.coil", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": test})
			physical = {}
			if part:
				physical["part_number"] = part
			if address in SOLENOID_ASSEMBLIES:
				physical["assembly_part_number"] = SOLENOID_ASSEMBLIES[address]
			if note:
				physical["notes"] = note
			if physical:
				d["physical"] = physical
			if address in A3_DRIVERS:
				wiring = {**wiring, "driver_transistor": A3_DRIVERS[address]}
			if wiring:
				d["wiring"] = {"board": "A3 solenoid driver", **wiring}
			if cabinet:
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			else:
				groups = [objects] if address == 12 else [[name] for name in objects]
				d["spatial"] = placer.spatial(d["id"], groups, "effect")
		elif address in UNUSED_SOLENOIDS:
			d = device("solenoid", address, f"Unfitted momentary output {address}", "virtual", "unused", provenance(MANUAL, RUNTIME, CORE, status="validated"))
			d["physical"] = {"notes": "The manual's solenoid table and the parts list name eleven coils, all on other addresses, and the ROM's solenoid test, gameplay and lower-level runs never publish this address. The playfield sheet draws five unnamed coils on A3J2-10, A3J1-2 and A3J1-3 whose common supply line is drawn unconnected; they are not in the parts list."}
			d["spatial"] = not_applicable("no_physical_device", MANUAL, RUNTIME)
		elif address == 20:
			d = device("solenoid", address, "PB7: sixth switch strobe and Elektra feature display strobe", "control_signal", "used", provenance(CORE, RUNTIME, MANUAL, status="validated"))
			d["physical"] = {"notes": "Continuous output bit 7 of PIA1 port B. Pinned by35.c selects switch column 6 from it and, with Elektra's display flag 0x80, strobes the two-digit Elektra units display on its rising edge. PinMAME publishes the continuous nibble inverted and accumulated over its solenoid update, so public 20 does not follow the individual strobes (in the lower-level run it stays high from 8.3 s while display 6 keeps changing); read display 6 for the units. The playfield sheet wires ST5 (wire 72) to A4J4-8 and the backbox sheet takes the same pin to the 6A1 feature display. It toggles continuously and drives no coil."}
			d["spatial"] = not_applicable("internal_nonvisual", CORE, MANUAL)
		else:
			side = "Right" if address in (45, 46) else "Left"
			if address in (45, 47):
				d = device("solenoid", address, f"{side} flipper duplicate", "virtual", "used", provenance(CORE, RUNTIME, status="validated"))
				d["physical"] = {"notes": f"PinMAME raises {address} together with {address + 1} from the enabled button; it carries no separate winding."}
				d["spatial"] = not_applicable("virtual", CORE)
			else:
				d = device("solenoid", address, f"{side} flippers", "coil", "used", provenance(CORE, RUNTIME, MANUAL, SCRIPT, status="validated"))
				pin, wire = ("A3J1-9", "70") if side == "Right" else ("A3J1-8", "40")
				d["physical"] = {
					"part_number": "AQ-25-500/34-4500",
					"quantity": 3,
					"notes": f"Synthetic flipper output for all three {side.lower()} flippers: main, top ({side.upper()} FLIPPER N.O. contact feeds TOP {side.upper()} FLIPPER) and lower level. The SOLENOID EXPANDER RELAY (driven by lamp output 102) moves the +43 V supply from the main and top pair to the lower-level pair; the K1 relay (19) enables them all. Each main flipper has an N.C. E.O.S. contact across one winding, so opening it at end of stroke leaves both windings in series; the other flippers' contacts are unlabelled.",
				}
				d["wiring"] = {"board": "Playfield flipper circuit", "return_wire": wire, "return_connection": pin, "power_wire": "60", "power_connection": "A2J1-7", "nominal_voltage_v": 43, "voltage_type": "dc"}
				names = [f"Flipper.{side}Flipper", f"Flipper.{side}FlipperUpper", f"Flipper.{side}FlipperLower"]
				d["spatial"] = placer.spatial(d["id"], [[name] for name in names], "effect")
		outputs.append(d)

	for address in [n for n in range(1, 128) if n % 16 != 0]:
		outputs.append(build_lamp(address, placer))
	return outputs


def build_lamp(address: int, placer: Placer) -> dict:
	selector = (address - 1) % 16
	if address > 64 and selector >= 8:
		d = device("lamp", address, f"Auxiliary selector {address} (emulator alias unresolved)", "virtual", "unknown", provenance(MANUAL, CORE, RUNTIME, status="candidate"))
		d["physical"] = {"notes": f"Pinned by35.c keeps a four-bit auxiliary lamp selector and skips only selector 15, so PinMAME publishes selector {selector} of this column at {address}. The A9 board has no AD3 input, so on the machine that selector drives the same output as selector {selector - 8} (public {address - 8}). The harness never saw {address} driven; whether the ROM writes it, and what a consumer should do with it, is unresolved."}
		d["spatial"] = not_applicable("no_physical_device", MANUAL, CORE, status="candidate")
		return d
	if address in A5_LAMPS:
		pin, wire, printed, location = A5_LAMPS[address]
		wiring = {"board": "A5 lamp driver AS-2518-23", "driver_transistor": A5_SCRS[address], "drive_wire": wire, "drive_connection": pin}
	elif address in A9_LAMPS:
		pin, scr, wire, printed, location = A9_LAMPS[address]
		wiring = {"board": "A9 auxiliary lamp driver AS-2518-52", "driver_transistor": scr, "drive_wire": wire, "drive_connection": pin}
	else:
		pin = wire = printed = location = None
		wiring = None
	refs = (MANUAL, RUNTIME, SCRIPT)
	if address in (72, 88, 104, 120):
		d = device("lamp", address, f"Auxiliary decoder output 7, column {(address - 65) // 16 + 1}", "virtual", "unused", provenance(MANUAL, CORE, RUNTIME, status="validated"))
		d["physical"] = {"notes": "Selector 7 of an A9 MC14028B: the sheet prints output 7 (pin 4) of each decoder as N/U and fits no SCR. The ROM drives it with the lower level; PinMAME publishes that state, but nothing is attached."}
		d["spatial"] = not_applicable("unused", MANUAL)
		return d
	if address in (47, 58, 116):
		pin, wire, scr = {47: ("A5J2-2", "20", "Q31"), 58: ("A5J3-18", "56", "Q46"), 116: ("A9J3-18", "72", "Q25")}[address]
		d = device("lamp", address, f"Lamp output {address} (printed N/U)", "lamp", "unknown", provenance(MANUAL, RUNTIME, status="candidate"))
		w = {"board": "A9 auxiliary lamp driver AS-2518-52" if address == 116 else "A5 lamp driver AS-2518-23", "drive_wire": wire, "drive_connection": pin}
		w["driver_transistor"] = scr
		d["wiring"] = w
		d["physical"] = {"notes": {
			47: "The A5 sheet drives A5J2-2 from SCR Q31 and prints the pin N/U. The playfield sheet prints A5J2-2 with wire 20 and N/U. On the backbox sheet the A5 J2 block prints the pin N/U without a wire, while its insert-plug table A and the A1 insert lamp list both carry wire 20 from A5J2-2 without a lamp name. The ROM drives the address in play, so whether a bulb is fitted, and where, is unsettled.",
			58: "The A5 sheet drives A5J3-18 from SCR Q46 and prints it N/U. The playfield sheet prints A5J3-18 (wire 56) N/U and the backbox sheet N/U without a wire. The ROM drives the address in play, so whether a bulb is fitted is unsettled.",
			116: "The lamp sheet prints A9J3-18 N/U with wire 72. The aux driver sheet gives it SCR Q25 and prints the pin N/U, and its A9 J3 harness table prints N/U where the lamp sheet has wire 72. The ROM lights it with lower-level target progress (with 84 on the second left target), so whether a bulb is fitted is unsettled.",
		}[address]}
		return d
	if address == 117:
		d = device("lamp", address, "TILT (BACKBOX) per the lamp sheet", "lamp", "used", provenance(MANUAL, RUNTIME, status="observed"))
		d["wiring"] = {"board": "A9 auxiliary lamp driver AS-2518-52", "driver_transistor": "Q26", "drive_wire": "38", "drive_connection": "A9J3-17"}
		d["physical"] = {"notes": "The lamp sheet names A9J3-17 (wire 38, SCR Q26) TILT (BACKBOX). In the harness the ROM never lights it on a tilt (the tilt lights main lamp 61); it comes on with lower-level target progress, after the third left target in one run and with 85 after the second right target in another. What the backbox bulb shows is unresolved."}
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL, status="candidate")
		return d
	if address == 63:
		d = device("lamp", address, "Top panel G.I. (1A17 G.I. flasher driver)", "gi", "used", provenance(MANUAL, RUNTIME, SCRIPT, status="observed"))
		d["wiring"] = {"board": "A5 lamp driver AS-2518-23", "driver_transistor": "Q45", "drive_wire": "60", "drive_connection": "A5J2-1"}
		d["physical"] = {"assembly_part_number": "AS-2518-68", "notes": "The SCR output drives pin 3 of the top panel's G.I. flasher driver 1A17, whose triac (mounted on the power module, gate on pin 4) switches the 5.9 VAC general illumination of the top panel; a G.I. FLASHER LITE bulb sits on the pin 3 line. The G.I. flasher schematic W-1253 b (PDF page 50, assembly AS-2518-68) draws that bulb as a #44 between J1-2 (switched illumination bus) and J1-3 (the lamp-driver SCR line), and its triac on the power module AS-2518-54; the G.I. string bulbs themselves are not counted on any sheet. On from attract mode through play (starting a game blinks it off and on again) and off for the whole lower level. The known-working script drives its GIUpdates from it."}
		return d
	if address == 118:
		d = device("lamp", address, "Lower panel G.I. (2A17 G.I. flasher driver)", "gi", "used", provenance(MANUAL, RUNTIME, SCRIPT, status="observed"))
		d["wiring"] = {"board": "A9 auxiliary lamp driver AS-2518-52", "driver_transistor": "Q27", "drive_wire": "27", "drive_connection": "A9J3-14"}
		d["physical"] = {"assembly_part_number": "AS-2518-68", "notes": "The SCR output drives pin 3 of the lower panel's G.I. flasher driver 2A17, whose triac switches the lower level's 5.9 VAC general illumination; a G.I. FLASHER LITE bulb sits on the pin 3 line. The G.I. flasher schematic W-1253 b (PDF page 50, assembly AS-2518-68) draws that bulb as a #44 between J1-2 (switched illumination bus) and J1-3 (the lamp-driver SCR line), and its triac on the power module AS-2518-54; the G.I. string bulbs themselves are not counted on any sheet. On for the lower level only. The known-working script lights the lower right rollover star with it, and the 2020 table places L118 there; both are proxies, so it is unplaced."}
		return d
	if address == 102:
		d = device("lamp", address, "Solenoid expander relay (lower-level flippers)", "relay", "used", provenance(MANUAL, RUNTIME, SCRIPT, status="observed"))
		d["wiring"] = {"board": "A9 auxiliary lamp driver AS-2518-52", "driver_transistor": "Q20", "drive_wire": "82", "drive_connection": "A9J3-7"}
		d["physical"] = {"part_number": "E-146-795", "assembly_part_number": "AS-2518-66", "notes": "The relay is K1 (E-146-795, 48 V) on the A15 solenoid expander assembly AS-2518-66, switched through its MOC 3011 optocoupler U1. A9J3-7 runs, as wire 82, to the solenoid expander A15 (SCR ANODE LAMP DRIVER, J1-2 on the playfield sheet; the lamp sheet prints TO SOL. EXPANDOR J1-9). Energised, the SOLENOID EXPANDER RELAY moves the +43 V flipper supply from the main and top flippers to the lower-level pair. A bulb is drawn on line 82 (unlabelled on the playfield sheet; the A15 schematic W-1251 b draws a #44 between the switched illumination bus on A15 J1-1 and the lamp-driver SCR line on J1-2); no table models it, so it is unplaced. The self-test push button for the lower flippers shorts 82 to ground. On for the whole lower level. Both scripts choose the flippers from switch 8 instead, and the known-working script lights the lower left rollover star with this output."}
		return d
	d = device("lamp", address, printed, "lamp", "used", provenance(*refs, status="observed"))
	d["wiring"] = wiring
	physical = {}
	if address in CLOUD_AND_RUNUP:
		physical["quantity"] = 2
	note = LAMP_NOTES.get(address)
	if address in (71, 87, 103, 119):
		note = "Backbox cloud insert; the run-up insert drawing gives it two bulbs."
	branch = A5_BRANCHES.get(address)
	if branch:
		note = " ".join(text for text in (note, f"The A5 sheet also draws this SCR's line to {branch}, which every sheet prints N/U.") if text)
	if note:
		physical["notes"] = note
	if physical:
		d["physical"] = physical
	if location == "bb":
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	elif address in BULB_LAMPS:
		d["spatial"] = placer.spatial(d["id"], [LAMP_OBJECTS[address]], "emitter")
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


def build_sources(seed: dict) -> list[dict]:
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
		 "sha256": "ae0fea456560acc9147b6f056aa82a13a76b6ab4f752f03c32ef318adc34fd5a", "original_filename": MANUAL_FILE,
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
			excerpt("manual-pages-10-12", "PDF pages 10-12 (printed pages 5-7): option switches", reviewed=False),
			excerpt("manual-rules", "PDF pages 8-9 (printed pages 4 and 4A): feature operation and scoring", reviewed=False),
			excerpt("manual-parts", "PDF page 25 (printed page 20): parts list", reviewed=False),
			excerpt("manual-boards", "PDF pages 36, 37 and 40: auxiliary lamp driver and board parts lists", reviewed=False),
			excerpt("cabinet-wiring-p43", "PDF page 43: W-1186-16 cabinet wiring", reviewed=False),
			excerpt("playfield-wiring-p44", "PDF page 44: W-1192-33 playfield wiring, matrix, coils, flippers, G.I. drivers, A15 and lamp lists", reviewed=False),
			excerpt("playfield-wiring-p45", "PDF page 45: W-1255-3 auxiliary lamp harness", reviewed=False),
			excerpt("backbox-wiring-p46", "PDF page 46: W-1187-33 backbox wiring", reviewed=False),
			excerpt("aux-lamp-driver-p48", "PDF page 48: W-1207-12 auxiliary lamp driver A9 and feature display 6A1", reviewed=False),
		 ]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": CORPUS_URI, "revision": CORPUS_REVISION,
		 "sha256": "d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627", "known_working": True,
		 "locator": "vpx-standalone-scripts: " + CORPUS_PATH + "; solenoid callbacks 148-158, ball and trough set-up 244-253 and 487-512, flipper selection 397-450 and 586-608, Lampz bindings 3630-3864",
		 "license": "NOASSERTION", "attribution": "Authors credited in the script and repository contributors",
		 "excerpts": [excerpt("runtime-bindings", "v2.0.7 solenoid, switch, flipper and lamp bindings", reviewed=True, method="manual")]},
		{"id": TABLE_SCRIPT, "kind": "vpx_script", "uri": "external:vpx-sources/bally/elektra-1981/local-2020/Elektra (Bally 1981).vbs",
		 "sha256": TABLE_SCRIPT_SHA256, "acquired_at": "2026-12-04T13:03:51Z",
		 "locator": "The retained 2020 table's embedded script (identical to its sidecar): SolCallback 18-38, switch subs 125-220, Lights() 250-304",
		 "license": "NOASSERTION", "attribution": "32assassin and VPX contributors",
		 "excerpts": [excerpt("runtime-bindings", "Retained 2020 script bindings and its switch 32 defect", reviewed=True, method="manual")]},
		{"id": TABLE, "kind": "vpx_table", "uri": "external:vpx-sources/bally/elektra-1981/local-2020/Elektra (Bally 1981).vpx",
		 "sha256": TABLE_SHA256, "acquired_at": "2026-12-04T13:03:49Z",
		 "locator": (f"Retained from the local table archive with its backglass Elektra (Bally 1981).directb2s (SHA-256 {DIRECTB2S_SHA256}). "
			f"vpxtool extraction, canonical manifest {seed['extraction_manifest_sha256']} ({EXTRACTION_FILES} files, {EXTRACTION_BYTES} bytes); "
			f"playfield bounds left={seed['bounds']['left']:g} top={seed['bounds']['top']:g} right={seed['bounds']['right']:g} bottom={seed['bounds']['bottom']:g}. "
			"Object centres frozen in tools/seeds/bally/elektra-1981-spatial.json."),
		 "license": "NOASSERTION", "attribution": "32assassin and VPX contributors"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION,
		 "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-04T13:35:02Z",
		 "locator": "Pinned LibPinMAME harness runs of elektra from empty NVRAM with PinMAME's default option switches: the ROM's solenoid test paired with its displayed numbers, its switch test over all 48 matrix positions, a scripted game, a lower-level game and a lower-level target-order and tilt game. Raw runs and scenario hashes are listed in the summary.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


def build_definition(seed: dict) -> dict:
	placer = Placer(seed)
	inputs = build_inputs(placer)
	outputs = build_outputs(placer)
	displays = []
	for index, (label, start, width) in enumerate(DISPLAYS):
		displays.append({
			"controller_index": index, "id": f"display.{index + 1}", "kind": "segment", "label": label,
			"physical_location": "cabinet_or_service", "provenance": provenance(CORE, MANUAL, RUNTIME, status="validated"),
			"segment_start": start, "spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "width": width,
		})
	mechanisms = [
		{"id": "mechanism.outhole", "label": "Outhole and two-ball trough", "kind": "kicker", "actuators": ["solenoid.7"], "sensors": ["switch.1", "switch.2"],
		 "behavior": "A drained ball rests in the outhole on switch 1. Switch 2 is two contacts, left and right of the outhole (Figure V), on one address; the known-working script starts with one ball on 1 and one at its BallRelease kicker position, which it reports on 2. No source says which contact that ball closes or whether a ball ever holds both. Output 7, drawn at the lower right beside the shooter lane in Figure V, kicks a ball into the shooter lane on a credit and after each drain. The main game uses two balls (multiball); the known-working script starts with 1 and 2 closed.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME, status="observed")},
		{"id": "mechanism.top-saucer", "label": "Top saucer (lock)", "kind": "kicker", "actuators": ["solenoid.10"], "sensors": ["switch.4"],
		 "behavior": "Locks a ball when lit; making 4-5-6 lights the top saucer arrow. Locking a second ball in the other saucer releases both. In the harness the ball's arrival fired 10.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT, status="observed")},
		{"id": "mechanism.right-saucer", "label": "Right saucer (lock)", "kind": "kicker", "actuators": ["solenoid.11"], "sensors": ["switch.3"],
		 "behavior": "Holds a ball captured after the left blue target cycle; making the center targets or repeating the cycle releases it. Top and right saucer captures together award an extra ball with self-test position 16 at 03 or 02 (at 02, 25,000 instead when same player shoots again is already lit) and 25,000 at 01.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT, status="observed")},
		{"id": "mechanism.inline-drop-targets", "label": "In-line drop targets and captive-ball back target", "kind": "drop_target_bank", "actuators": ["solenoid.12"], "sensors": ["switch.18", "switch.19", "switch.20"],
		 "behavior": "Two in-line drop targets (18 front, 19 behind it) guard a captive ball and its back target 20. The first target lights 2X, the second 3X, the captive-ball target 5X. One coil (12) resets both drops.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME, status="observed")},
		{"id": "mechanism.right-outlane-gate", "label": "Right outlane gate", "kind": "gate", "actuators": ["solenoid.17"], "sensors": [],
		 "behavior": "Making the middle three red targets the first time opens the gate (output 17), returning an outlane ball to play; the known-working script rotates its OutGate while 17 is on.",
		 "provenance": provenance(MANUAL, SCRIPT, RUNTIME, status="observed")},
		{"id": "mechanism.flippers", "label": "Six flippers and the solenoid expander relay", "kind": "other",
		 "actuators": ["solenoid.19", "lamp.102", "solenoid.46", "solenoid.48"], "sensors": ["switch.5", "switch.17", "switch.82", "switch.84"],
		 "behavior": "K1 (19) enables the flippers. Each cabinet button powers its main flipper and, through an N.O. contact on that flipper, the top-level flipper on the same side. During the lower level, aux output 102 energises the solenoid expander relay, which moves the +43 V supply to the two lower-level flippers; the main and top flippers are then dead. The relay selects a pair inside what 46 and 48 stand for, so it is not recorded as gating them. Switch 17 is the lower flippers' E.O.S. input, and switch 5 a separate contact on the left button.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT, status="observed")},
		{"id": "mechanism.lower-level", "label": "Lower level (mini playfield)", "kind": "other",
		 "actuators": ["solenoid.13", "lamp.118"], "sensors": ["switch.7", "switch.8", "switch.17", "switch.21", "switch.22", "switch.23", "switch.25", "switch.26", "switch.29", "switch.30", "switch.31"],
		 "behavior": "A fourth ball lives in the lower saucer (8). With enough Elektra units (10 at the default S14 OFF, 6 with S14 ON) a drain starts the lower level: top G.I. (63) goes off, lower G.I. (118) and the expander relay (102, part of the flipper mechanism) come on, and 13 serves the lower ball. The lower targets share addresses 21-23 and 29-31 with upper targets, the lower rollovers share 25/26 with the spinners, and 7 is the 2X target. With the option switches PinMAME defaults to (S14, S15, S16 and S24 OFF), the lower ball's return to 8 ends it: 7, 12 and 18 fire, 63 returns and 102 and 115-120 go off. Page 12 documents other settings: with S15 ON the lower outhole kicker serves the ball again until all Elektra time has run out, S15 OFF with S24 ON carries any remaining time to the next ball, and S16 ON keeps play going after time runs out until the ball drains.",
		 "provenance": provenance(MANUAL, RUNTIME, SCRIPT, IPDB, status="observed")},
	]
	relationships = [
		{"id": "relationship.k1-gates-right-flippers", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.46", "provenance": provenance(MANUAL, SCRIPT, status="observed")},
		{"id": "relationship.k1-gates-left-flippers", "kind": "relay_gated", "source": "solenoid.19", "destination": "solenoid.48", "provenance": provenance(MANUAL, SCRIPT, status="observed")},
	]
	drivers = [
		{"id": "elektra", "description": "Elektra", "year": "1981", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical"},
		{"id": "elektraa", "clone_of": "elektra", "description": "Elektra (Free Play)", "year": "2004", "manufacturer": "Bally / Oliver", "flags": 0,
		 "physical_compatibility": "identical",
		 "variant_notes": "Oliver's free-play replacement for the U6 MPU ROM (7536fn.u6, rev. 1) with the same U2 game ROM and sound ROMs; it runs on the unmodified machine and changes no address."},
	]
	return {
		"conflicts": [],
		"controller": {"inversion_applied_by_emulator": True, "platform": "pinmame.by35"},
		"coverage": {
			"dimensions": {
				"address_enumeration": "validated", "catalog_identity": "validated", "display_inventory": "validated", "mechanisms": "observed",
				"physical_wiring": "candidate", "recreation_knowledge": "observed", "semantic_naming": "observed",
				"spatial_placement": "observed", "variant_coverage": "observed",
			},
			"missing": ["output_semantics", "spatial_placement"],
			"status": "partial",
		},
		"displays": displays,
		"drivers": drivers,
		"format": "pinmame-machine-definition",
		"inputs": inputs,
		"knowledge": {"path": "knowledge/bally/elektra-1981.md", "status": "partial"},
		"machine": {
			"id": MACHINE_ID, "ipdb_id": 778, "kind": "physical_pinball", "manufacturer": "Bally", "model_number": "1248",
			"name": "Elektra", "opdb_id": "GRVld-MDE3l", "year": 1981,
			"playfield": {"height": seed["bounds"]["bottom"] - seed["bounds"]["top"], "units": "vpx", "width": seed["bounds"]["right"] - seed["bounds"]["left"],
				"provenance": provenance(TABLE, status="observed")},
		},
		"mechanisms": mechanisms,
		"outputs": outputs,
		"relationships": relationships,
		"schema_version": 2,
		"sources": build_sources(seed),
	}, placer


def render_json(document: dict) -> bytes:
	return (json.dumps(document, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def build_report(definition: dict, definition_bytes: bytes, seed: dict, overlays: list[dict]) -> dict:
	placement_statuses: dict[str, int] = {}
	reasons: dict[str, int] = {}
	unplaced = []
	for d in definition["inputs"] + definition["outputs"]:
		spatial = d.get("spatial")
		if spatial is None:
			if d["availability"] in ("used", "unknown"):
				unplaced.append(d["id"])
			continue
		if spatial["status"] == "not_applicable":
			reasons[spatial["reason"]] = reasons.get(spatial["reason"], 0) + 1
		else:
			for placement in spatial["placements"]:
				status = placement["provenance"]["status"]
				placement_statuses[status] = placement_statuses.get(status, 0) + 1
	return {
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"missing": definition["coverage"]["missing"], "status": definition["coverage"]["status"]},
		"definition_sha256": __import__("hashlib").sha256(definition_bytes).hexdigest(),
		"format": "pinmame-spatial-blockers",
		"machine_id": MACHINE_ID,
		"not_applicable_counts": dict(sorted(reasons.items())),
		"placement_status_counts": dict(sorted(placement_statuses.items())),
		"projection_disclosures": [
			{"class": "one reset coil projected to the midpoint of the two in-line drop targets SW18 and SW19", "devices": ["solenoid.12"]},
			{"class": "outhole kicker projected to the table's BallRelease kicker, where Figure V draws solenoid 07", "devices": ["solenoid.7"]},
			{"class": "right outlane gate coil projected to the table's invisible OutGate flipper", "devices": ["solenoid.17"]},
			{"class": "lower-level flipper E.O.S. input projected to both lower-level flipper centres (candidate)", "devices": ["switch.17"]},
			{"class": "two rebound contacts placed at the midpoints of the retained wall's two slingshot-flagged edges", "devices": ["switch.32"]},
			{"class": "shared addresses: one placement per physical contact on the upper and lower levels", "devices": ["switch.21", "switch.22", "switch.23", "switch.25", "switch.26", "switch.29", "switch.30", "switch.31"]},
			{"class": "middle-target lamps placed at the table's lights that show a bulb mesh (L7, L23, L39); no factory lamp drawing was checked against them",
			 "devices": [f"lamp.{n}" for n in BULB_LAMPS]},
		],
		"insert_overlays": overlays,
		"promotion_decision": "Not promotable: every placement is an observed object of the retained 2020 table, which is not the known-working table, and no factory drawing has been fitted to it (Figure V on PDF page 23 is the drawing a callout check would use); every playfield lamp except 7, 23 and 39 is unplaced, because the table draws only insert overlays for them; the G.I. controls 63 and 118, the expander relay's bulb on 102, the outhole contacts of switch 2 and the panel tilt on switch 15 are unplaced; and outputs 47, 58 and 116 have unsettled fitment.",
		"source_hashes": {
			"extraction_manifest_sha256": seed["extraction_manifest_sha256"],
			"manual_sha256": "ae0fea456560acc9147b6f056aa82a13a76b6ab4f752f03c32ef318adc34fd5a",
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED),
			"vpx_table_sha256": TABLE_SHA256,
		},
		"transformation": f"x = (raw_x - {seed['bounds']['left']:g}) / {seed['bounds']['right'] - seed['bounds']['left']:g}, y = (raw_y - {seed['bounds']['top']:g}) / {seed['bounds']['bottom'] - seed['bounds']['top']:g}, rounded to six places. Kicker, Trigger, Light, Spinner and Flipper objects use their stored centre, HitTarget objects their stored position, Wall objects the mean of their drag points, and a Wall name suffixed /edge-n the midpoint of that wall's n-th slingshot-flagged edge.",
		"unplaced_physical_devices": unplaced,
		"version": 1,
	}


def render_report_md(report: dict) -> bytes:
	lines = [
		"# Elektra spatial blockers",
		"",
		f"Machine `{MACHINE_ID}`, coverage `{report['coverage']['status']}`, missing {', '.join('`' + m + '`' for m in report['coverage']['missing'])}.",
		"",
		f"The retained table is `vpx-sources/bally/elektra-1981/local-2020/Elektra (Bally 1981).vpx`, SHA-256 `{report['source_hashes']['vpx_table_sha256']}`; its vpxtool extraction has canonical manifest `{report['source_hashes']['extraction_manifest_sha256']}` ({EXTRACTION_FILES} files, {EXTRACTION_BYTES} bytes). Object centres are frozen in `tools/seeds/bally/elektra-1981-spatial.json` (SHA-256 `{report['source_hashes']['spatial_seed_sha256']}`).",
		"",
		"## Transformation",
		"",
		report["transformation"],
		"",
		"Placements: " + ", ".join(f"{v} {k}" for k, v in report["placement_status_counts"].items()) + ". Not applicable: " + ", ".join(f"{k} {v}" for k, v in report["not_applicable_counts"].items()) + ".",
		"",
		"## Projections",
		"",
	]
	for item in report["projection_disclosures"]:
		lines.append(f"- {item['class']}: {', '.join('`' + d + '`' for d in item['devices'])}")
	lines += [
		"",
		"Lamps 9 and 25 (A and B ELEKTRA) are backbox run-up lamps; both scripts light the shooter-lane rollover stars with them, so the table's L9 and L25 are proxies and are not placed. The same holds for 102 and 118, which the known-working script shows on the lower-level rollover stars.",
		"",
		"## Unplaced physical devices",
		"",
	]
	lines += [f"- `{d}`" for d in report["unplaced_physical_devices"]]
	lines += [
		"",
		f"## Insert overlays, not published as placements ({len(report['insert_overlays'])})",
		"",
		"The 2020 script binds these lamps to Light objects that draw the insert on the playfield image without a bulb (L59 is a bulb light with no bulb drawn). They mark the insert, not the socket below it, so the lamps stay unplaced. A table that models the insert bulbs, or a factory lamp drawing measured against table controls, would place them.",
		"",
		"| Lamp | Object | Image | Bulb light | Normalized x, y |",
		"|---|---|---|---|---|",
	]
	lines += [f"| {o['device']} | `{o['object']}` | {o['image'] or '(none)'} | {'yes' if o['is_bulb_light'] else 'no'} | {o['x']}, {o['y']} |" for o in report["insert_overlays"]]
	lines += ["", "## Decision", "", report["promotion_decision"], ""]
	return "\n".join(lines).encode("utf-8")


def seed_from_extraction(extraction: Path) -> dict:
	"""Read every object the definition places from a vpxtool extraction of the retained table."""
	gamedata = json.loads((extraction / "gamedata.json").read_text(encoding="utf-8"))
	manifest = check_manifest(extraction, "elektra")
	names = sorted({n for spec in SWITCHES.values() for n in spec[2]}
		| {n for spec in SOLENOIDS.values() for n in spec[5]}
		| {n for objects in LAMP_OBJECTS.values() for n in objects}
		| {f"Flipper.{s}Flipper{p}" for s in ("Left", "Right") for p in ("", "Upper", "Lower")})
	objects = {}
	lights = {}
	for name in names:
		base, _, edge = name.partition("/edge-")
		item = json.loads((extraction / "gameitems" / f"{base}.json").read_text(encoding="utf-8"))
		kind, body = next(iter(item.items()))
		if edge:
			# Midpoint of the wall's n-th slingshot-flagged edge (the flag sits on the edge's first point).
			points = body["drag_points"]
			starts = [i for i, p in enumerate(points) if p["is_slingshot"]]
			a = points[starts[int(edge) - 1]]
			b = points[(starts[int(edge) - 1] + 1) % len(points)]
			point = [(a["x"] + b["x"]) / 2, (a["y"] + b["y"]) / 2]
		elif kind == "HitTarget":
			point = [body["position"]["x"], body["position"]["y"]]
		elif kind == "Wall":
			points = body["drag_points"]
			point = [sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points)]
		else:
			point = [body["center"]["x"], body["center"]["y"]]
		if body.get("name") != base.split(".", 1)[1]:
			raise ValueError(f"object name mismatch in {name}")
		objects[name] = point
		if kind == "Light":
			lights[name] = {"image": body.get("image", ""), "is_bulb_light": bool(body.get("is_bulb_light")), "show_bulb_mesh": bool(body.get("show_bulb_mesh"))}
	return {
		"bounds": {k: gamedata[k] for k in ("left", "top", "right", "bottom")},
		"extraction_manifest_sha256": manifest,
		"lights": lights,
		"objects": objects,
		"vpx_table_sha256": TABLE_SHA256,
	}


def artifacts() -> dict[Path, bytes]:
	seed = json.loads(SPATIAL_SEED.read_text(encoding="utf-8"))
	if seed["vpx_table_sha256"] != TABLE_SHA256:
		raise ValueError("spatial seed belongs to a different table")
	definition, placer = build_definition(seed)
	overlays = []
	for address in sorted(LAMP_OBJECTS):
		for name in LAMP_OBJECTS[address]:
			flags = seed["lights"][name]
			if flags["show_bulb_mesh"] != (address in BULB_LAMPS):
				raise ValueError(f"{name}: bulb mesh flag disagrees with BULB_LAMPS")
			if address in BULB_LAMPS:
				continue
			x, y = placer.point([name])
			overlays.append({"device": f"lamp.{address}", "image": flags["image"], "is_bulb_light": flags["is_bulb_light"], "object": name, "x": x, "y": y})
	unused = set(seed["objects"]) - placer.used
	if unused:
		raise ValueError(f"spatial seed carries objects the definition does not place: {sorted(unused)}")
	definition_bytes = render_json(definition)
	report = build_report(definition, definition_bytes, seed, overlays)
	return {
		PARTIAL_PATH: definition_bytes,
		KNOWLEDGE_PATH: KNOWLEDGE_SEED.read_bytes(),
		REPORT_JSON: render_json(report),
		REPORT_MD: render_report_md(report),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true", help="refuse drift and write nothing")
	parser.add_argument("--seed", type=Path, help="rebuild the spatial seed from this vpxtool extraction")
	args = parser.parse_args()
	if AUTHOR_READY_PATH.exists():
		raise SystemExit("Refusing to run: an author-ready Elektra definition exists")
	if args.seed:
		data = render_json(seed_from_extraction(args.seed))
		if args.check:
			if SPATIAL_SEED.read_bytes() != data:
				raise SystemExit("Elektra spatial seed drift")
			print("Elektra spatial seed is current")
			return 0
		SPATIAL_SEED.write_bytes(data)
		return 0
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

"""Deterministic, deliberately partial Jungle Lord (Williams, 1981) curation.

Authority: the instruction booklet, parts supplement and schematic diagrams for physical construction
and wiring; the pinned PinMAME source for transport; the retained harness runs for observed ROM
behavior; the known-working scripts for runtime bindings. Placements come from a photo register and
the retained 1.05 table. The record stays partial because the photographs pair
the lamp numbers of the mini-field row with their sockets only in part, and two sideways bulbs and the
buzzer are not settled by a photograph.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes, check_manifest, write_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
import jungle_lord_runtime_evidence as runtime_evidence  # noqa: E402
import jungle_lord_spatial as spatial  # noqa: E402
import jungle_lord_variant_runs as variant_runs  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.jungle-lord.1981"
GAME = "jngld_l2"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
REVISION_COMMITTED = "2026-10-25T20:16:49Z"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_REVISION_COMMITTED = "2026-07-07T06:37:05Z"
DEFINITION = Path("machines/partial/williams/jungle-lord-1981.json")
SEED = Path("tools/seeds/williams/jungle-lord-1981.json")
KNOWLEDGE = Path("knowledge/williams/jungle-lord-1981.md")
KNOWLEDGE_SEED = Path("tools/seeds/williams/jungle-lord-1981-knowledge.md")
REPORT = Path("reports/spatial/williams/jungle-lord-1981.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = runtime_evidence.OUTPUT
RULES_RUNTIME = runtime_evidence.RULES_OUTPUT
PINNED = {
	RUNTIME: "b08d205b9556180cfe45b27139637a4798610eaf10aa07983ba4cc3da85140cd",
	runtime_evidence.READINGS: "35252cc696cf8a561a9f235fd78157e23ba61c9deb7ca196848c7fbad7b522b9",
	runtime_evidence.STEPS: "3170545d983e30073f5bff7c917c0813617729609de8f34695a90c3c2f570a4e",
	RULES_RUNTIME: "f9389b8799bd332fc440a74a9331c80d5ffb59b96e7a41aa1a21758b133a687d",
	runtime_evidence.RULES_READINGS: "727afca5a513e1e639b0fc66101f443181922555815293bb528aae43f8987fb0",
	runtime_evidence.RULES_STEPS: "d9d242232a56e53d2006f9b025788901a10099fa92c131e341216ad14407f732",
	variant_runs.OUTPUT: "6ae9c489e26b752cf74277c590d42799a6d5265ea873486b4e8fd22d1e7164dc",
}

MANUAL = spatial.MANUAL
PARTS = spatial.PARTS
WIRING = "manual.jungle-lord-schematics"
IPDB = "ipdb.jungle-lord"
OPDB = "opdb.jungle-lord"
PHOTOS = spatial.PHOTOS
OWNER_PHOTOS = spatial.OWNER_PHOTOS
IPDB_IMAGES = spatial.IPDB_IMAGES
SOURCE = "pinmame.jungle-lord"
CORE = "pinmame.system-7-current"
ROM = "rom.jungle-lord-l2"
SCRIPT = "vpx.jungle-lord-vr-room-2-01"
TABLE = spatial.TABLE
EMBEDDED = spatial.EMBEDDED
RUN = "runtime.jungle-lord"
RULES_RUN = "runtime.jungle-lord-rules"
VARIANT_RUN = "runtime.jungle-lord-variants"
NEW_TRICKS = "home-rom.jungle-lord-new-tricks"
NEW_TRICKS_TOPIC = "home-rom.jungle-lord-new-tricks-topic"

MANUAL_FOLDER = Path("by-machine") / MACHINE_ID
REVIEW_FOLDER = Path(MACHINE_ID)
DOCUMENTS = {
	MANUAL: {"filename": "Williams_1981_Jungle_Lord_Operators_Handbook.pdf", "sha256": "8c28be4b722f4e3382a2e71685dbcd3e448ce05343b95608261b2c03722fd3ed", "size": 1415844, "pages": 15, "revision": "16P-503-103", "title": "Williams Jungle Lord Instruction Booklet, April 1981"},
	PARTS: {"filename": "Williams_1981_Jungle_Lord_Parts_Supplement_March_1981.pdf", "sha256": "7196b84ff28140f472524d07800d2a423862858cf392375902982a0e30475be4", "size": 14292822, "pages": 23, "revision": "16P-503-110", "title": "Williams Jungle Lord Parts Supplement, March 1981"},
	WIRING: {"filename": "Williams_1981_Jungle_Lord_Schematic_Diagrams_paginated_some_with_red_lining.pdf", "sha256": "1581a6355b5832e1f26eab6ce141f8f4257e1aef3bee1ddca851203210b8b3bc", "size": 7526307, "pages": 28, "revision": "16P-503-101", "title": "Williams Jungle Lord Schematic Diagrams, an owner's copy with handwritten changes, bound with the Summary of Features 16P-503-102"},
}
DOCUMENTS_ACQUIRED = "2026-12-23T23:27:39Z"
IPDB_PAGE = ("ipdb-1338.html", "13fb30de8c0a7804155e61263d0886f905c42ad708fb29e775a5dcdfc6f696a2", 39805)
OPDB_SHA = "690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93"
PINSIDE_MANIFEST_SHA = "2767772d06c1507187925b92baaef63b652a695260a7983e28915c8870c1b174"
IPDB_IMAGES_MANIFEST_SHA = "3dbd0673a5a173d67aa8897085a062ace5a526edf342c272b52ae858e8dd14e2"
PHOTOS_ACQUIRED = "2026-12-23T23:57:50Z"
NEW_TRICKS_MANIFEST_SHA = "8564a1e6212680e1d5b0ac98204554fa5e219d4cdcb072f7fdd11afdca7a873e"
NEW_TRICKS_FILES = {
	NEW_TRICKS: ("new-tricks/JLnt_L3beta.pdf", "406c5956ffb10ceabc0d620593a7f86541da51b274cebd1c760214c559d5da37"),
	NEW_TRICKS_TOPIC: ("new-tricks/topic-posts.txt", "81d704b95eeacd00230d9eb49f4816282c01ac17f6798cf3df9dc0ff6f9035e9"),
}
SOURCE_FILES = {
	"LICENSE": "21cde7ac6cffe0fa9e3a66beb89e0db1b78caa7bb8b8041d1b483f36460e026e",
	"src/wpc/core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"src/wpc/core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0",
	"src/wpc/s7.h": "00849d86671f0cfc3e2ce3bed12a2e2023c5df0dc81ee50123433514d70379ae",
	"src/wpc/wmssnd.c": "5d9d431416150e22fddf850b59e377d7f923fa7bda067e830729891670eff82f",
	"src/wpc/s7games.c": "cc9cf65dc56416331b537f4595b8f6ce6415e018d2bcf502a74d3b974377e6d7",
	"src/wpc/s7.c": "908c575b40483e47fe0296943b69f74506c10081d3fea8ee361611ef7f6a9f85",
}
SCRIPT_FILE = ("Jungle Lord (Williams 1981) w VR Room v2.01.vbs", "1ff5588730dac03ef57f7f88ec0c721d9ae5ee01f7ee5b4f8cc72f10ca72918a")
ROM_SHA = runtime_evidence.ROM_SHA
ROM_MEMBERS = {
	"738ecef807de9fee6fd1e832b35511c11173914c", "fb0b7f247673dae0744d4188e1a03749a2237165", "bcf017b01236f755cee419e398bbd8955ae3576a", "01f8593a926df69fb8ae79260f11c5f6b868cd51",
	"521d4cdfb0ed8178b3594cedceae93b772a951a4", "f9151bdfdefd5c178ca7eb5122f62b700d64f41a", "c05f48bb07085683de469603880eafd28dffd9f5", "5b3e743eac382d571fd049f92ea9955342b9ffa0",
}

# name: (digest, locator, sources that carry it)
EXCERPTS = {
	"bookkeeping-and-adjustments.md": ("1d5c1ee97ab08744d317adcef3fc208313e2361446a6a854657c6e1035672daa", "PDF pages 3-5: audit totals, adjustment procedure and Table 2", [MANUAL]),
	"boards.md": ("ec868da0ab5d4f698b8b85a49197b545638febedd391caaae9956a2e11fdad3e", "PDF page 8, CPU Board Assembly Drawing; PDF page 16, Sound Board Assembly Drawing and its note 5", [WIRING]),
	"diagnostics.md": ("43c818a18f4c93cc1ae8e5b8f4a01c25d1e8f8572efba991684e8f5e1f092162", "PDF pages 7, 8, 10, 11 and 12: the display, sound, lamp, solenoid and switch tests", [MANUAL]),
	"factory-bulletins.md": ("650742dd2de3838f20f7d2c6aa840918395f74b493f73f6303b387951c95e778", "Summary of Features 16P-503-102, PDF pages 3-4 of the schematic scan; Williams Tech Talk, April 1981, gallery photograph de8b7f10efa8.jpg", [WIRING, PHOTOS]),
	"identity.md": ("946690a3162686d3adf797b03b261aba0d314e416ceb96a4600020e58ad5362a", "IPDB 1338 fields, OPDB machine G5nkY-MDv88, pinned s7games.c lines 134-230, retained documents", [IPDB, OPDB, SOURCE]),
	"lamp-matrix.md": ("0bb9d86324bee01d08afcc3a3aa5972d6ee99d0752ad90261dfded4d9e1f5063", "PDF page 9, Figure 1 Lamp Matrix: all 64 cells and column/row headers", [MANUAL]),
	"lamp-wiring.md": ("edf6355b642fc9fc34dfed50c568d61bc8cef29b8b4c668e4c32ed052987c0d5", "PDF page 26, lamp wiring sheet: matrix connections, two-bulb cells and general illumination", [WIRING]),
	"new-tricks.md": ("c80da3fc93d0382b138f49d8529f8560959b6bce3356ca226a94560fb15bb8dc", "Posts 1, 32 and 35 of the announcement topic; pages 1-3 of the L33 manual", [NEW_TRICKS, NEW_TRICKS_TOPIC]),
	"operation-and-features.md": ("203d012f868c580ac4d3e632e9be1bd213794bf786563817b11fc39b653673e5", "PDF pages 1-2: board requirements, game operation and features", [MANUAL]),
	"parts-supplement.md": ("e47bb2239d2a6350e482509e0a034f9090e8354deaa97f97bb49eeca990673e0", "PDF pages 14-19: playfield parts photographs and list, underside, rubbers, drop-target assemblies", [PARTS]),
	"photographs.md": ("fd26e38a914323d8e065757f7f6ea826e09515167df2bbd4cfd39f833793e90a", "The photographs named in the text", [PHOTOS, IPDB_IMAGES, OWNER_PHOTOS]),
	"power-and-cabinet-wiring.md": ("67a7dab836cbccbb81397e9ccef527eb92a6607a798e5bd46931d00c7e8086ab", "PDF page 15 power wiring, PDF page 25 cabinet wiring, PDF page 20 insert board", [WIRING]),
	"script-bindings.md": ("9b78ccf9574356d7abab89445a8f991dbb9e98bc137b934139b404b06fe68375", "Retained 1.05 embedded script and pinned 2.01 corpus script: solenoid callbacks, switch handlers, lamp mapping", [SCRIPT, EMBEDDED]),
	"solenoid-table.md": ("65c381c47f36bc781dcefbcdd9847a67bcb838c24aa3bcb52be1d3ef150b9b3e", "PDF page 11, Table 4: every row and note; PDF page 10, Figure 2 callouts", [MANUAL]),
	"solenoid-wiring.md": ("b43c75dc2a585badd6085ad393b5f70146d2d5efa9ae02b3b3758001c97b29a4", "PDF page 27, solenoid wiring sheet; PDF page 12, driver board logic sheet 2, for Q8", [WIRING]),
	"spatial-method.md": ("b67ec9295d0254cf8a4e653462dfb5619893c3bf5b6e1f5b4addf546353270ae", "Retained 1.05 table identity, extraction, bounds and placement rules", [TABLE]),
	"switch-matrix.md": ("dc1a6d069375705cd131048fc84238fa001618a4d055bb103ebef672a6804376", "PDF page 13, Figure 5 Switch Matrix: all 64 cells and headers; PDF page 12, Figure 3 chart and callouts", [MANUAL]),
	"switch-wiring.md": ("f7847b72f02dfda9e696c56d3e5ddc4ddc21a835ad1004bbc3f4126a9ff6b782", "PDF page 28, switch wiring sheet", [WIRING]),
}
UNREVIEWED = {"identity.md", "new-tricks.md", "script-bindings.md", "spatial-method.md"}

SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 2: "Ball Roll Tilt", 3: "Credit Button", 4: "Right Coin Switch", 5: "Center Coin Switch", 6: "Left Coin Switch", 7: "Slam Tilt", 8: "High Score Reset",
	9: "Right Ball Ramp", 10: "Left Ball Ramp", 12: "Left Kicker", 13: "L Rollover", 14: "O Rollover", 15: "R Rollover", 16: "D Rollover",
	17: "1 Target", 18: "2 Target", 19: "3 Target", 20: "4 Rollover", 21: "5 Rollover", 22: "Left Drain Lane", 23: "Right Drain Lane", 24: "Turnaround Lower Rollover",
	25: "Right 3-Bank Lower Drop Target", 26: "Right 3-Bank Center Drop Target", 27: "Right 3-Bank Upper Drop Target", 28: "Right Kicker",
	29: "Left 3-Bank Lower Drop Target", 30: "Left 3-Bank Center Drop Target", 31: "Left 3-Bank Upper Drop Target", 32: "Turnaround Upper Rollover",
	33: "5-Bank Drop Target 1 (Left)", 34: "5-Bank Drop Target 2", 35: "5-Bank Drop Target 3", 36: "5-Bank Drop Target 4", 37: "5-Bank Drop Target 5 (Right)",
	38: "Upper Eject Hole", 39: "Lower Eject Hole", 40: "Upper Kicker", 41: "Playfield Tilt", 42: "Outhole", 43: "Ballshooter Trough", 44: "Playfield Entry",
	45: "Upper Left Standup", 46: "Left Standup", 47: "Right Standup", 49: "Right Magnet Button", 50: "Left Magnet Button",
}
CABINET_ROLES = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "service.high-score-reset", 49: "cabinet.magna-save.right", 50: "cabinet.magna-save.left"}
SWITCH_TYPES = {1: "tilt", 2: "tilt", 3: "button", 7: "tilt", 8: "button", 9: "microswitch", 10: "microswitch", 12: "leaf", 28: "leaf", 40: "leaf", 41: "tilt", 49: "button", 50: "button"}
SLING_NOTE = "A leaf switch stands near each end of the rubber, and the kicker coil has a second pair of contacts there, drawn in parallel, that fires it directly. Scores 10. PinMAME fires solenoid {} from this switch, so a table must not fire it again."
SWITCH_NOTES = {
	1: "The first two closures only pulse solenoid 3, which blinks the general illumination. The third tilts the ball (adjustment 29, default 03).",
	2: "The first closure tilts the ball.",
	3: "Starts a game or adds a player. A game starts only while two balls rest on the ball ramp or shooter switches.",
	4: "The ROM counts it in audit function 03, right chute.", 5: "The ROM counts it in audit function 02, center chute.", 6: "The ROM counts it in audit function 01, left chute.",
	7: "On the coin door. In game over the run clears the display and nothing else; the booklet says it returns a game to game over.",
	8: "On the coin door.",
	9: "Exit end of the ball ramp under the apron. The first ball rests here and coil 2 throws it to the shooter lane. When it leaves, the ball on 10 rolls on to it.",
	10: "Second ball position on the ball ramp.",
	12: SLING_NOTE.format(17), 28: SLING_NOTE.format(18), 40: "Upper right slingshot. " + SLING_NOTE.format(19),
	13: "Mini-field lane, crossed by the mini-ball. Scores 5,000 and lights L.", 14: "Mini-field lane, crossed by the mini-ball. Scores 5,000 and lights O.",
	15: "Mini-field lane, crossed by the mini-ball. Scores 5,000 and lights R.", 16: "Mini-field lane, crossed by the mini-ball. Scores 5,000 and lights D.",
	17: "Standup target on the upper playfield, 1,000.", 18: "Standup target, 1,000.", 19: "Standup target, 1,000.",
	20: "Left flipper return lane, 1,000. Lights Extra Kick 44 and, for a time, Loop Spots X Value 31, or Loop Spots Letter 30 once 10X is made.", 21: "Right flipper return lane, 1,000. Lights Loop Spots X Value 31 for a time, or Loop Spots Letter 30 once 10X is made.",
	22: "Outside lane, 5,000. With Drain Shield lamp 22 lit the ball is served again.", 23: "Outside lane, 5,000. With Drain Shield lamp 23 lit the ball is served again.",
	24: "Lower end of the turnaround. Made first it scores 1,000. Made after 32 it scores 16,000, or 1,000 while it advances the bonus multiplier or, with lamp 30 flashing, lights a drain shield.",
	32: "Upper end of the turnaround. Made after 24 it lights a drain shield.",
	38: "The ball rests here until coil 8 kicks it out.", 39: "The ball rests here until coil 7 kicks it out.",
	41: "Below the playfield at the front left. Two warnings, then a tilt, as for the plumb bob.",
	42: "Closed while a drained ball rests in the outhole.", 43: "Closed while a ball waits in the shooter lane.",
	44: "On the gate where the plunged ball enters the upper playfield. Scores 10.",
	45: "Standup contact, 10.", 46: "Standup contact, 10.", 47: "Standup contact, 10.",
	49: "Red button on the right cabinet side, forward of the flipper button. Holding it energizes the right magnet while right magnet lamps are lit.",
	50: "Red button on the left cabinet side, forward of the flipper button. Holding it energizes the left magnet while left magnet lamps are lit.",
}
SWITCH_NOTES.update({n: "Drop target, closed while down. Scores 1,000 and adds a Magna-Save unit on its side." for n in (25, 26, 27, 29, 30, 31)})
SWITCH_NOTES.update({n: f"Drop target, closed while down. Coil {n - 24} raises it alone and coil 14 drops the whole bank. Scores 10,000, doubling to 160,000 in Double-Trouble." for n in range(33, 38)})
POLARITY = "Normally open: the switch sheet and the cabinet sheet draw it as an open contact, s7.c reads the columns without inversion, and Test 03 reports each held public 1 as a closure."

LAMP_LABELS = [
	"Same Player Shoots Again (Backbox)", "Ball in Play", "Tilt", "Game Over", "Match", "High Score to Date", "Multi-Ball Timer", "Right Magnet Lamp 1 (Bottom)",
	"Right Magnet Lamp 2", "Right Magnet Lamp 3", "Right Magnet Lamp 4", "Right Magnet Lamp 5 (Top)", "L", "O", "R", "D",
	"1 Target", "2 Target", "3 Target", "4 Rollover", "5 Rollover", "Left Drain Shield", "Right Drain Shield", "Mini-Field Illumination 24",
	"Right 3-Bank", "2X Scoring", "Keep Shooting (Playfield)", "Mini-Field Special", "Left 3-Bank", "Loop Spots Letter", "Loop Spots X Value", "Mini-Field Illumination 32",
	"5-Bank Arrow 1 (Left)", "5-Bank Arrow 2", "5-Bank Arrow 3", "5-Bank Arrow 4", "5-Bank Arrow 5 (Right)", "Mini-Field Illumination 38", "Left Magnet Lamp 1 (Bottom)", "Left Magnet Lamp 2",
	"Left Magnet Lamp 3", "Left Magnet Lamp 4", "Left Magnet Lamp 5 (Top)", "Extra Kick When Lit", "Lock Lamps", "Double-Trouble", "Mini-Field Illumination 47", "Mini-Field Illumination 48",
	*(f"Bonus {n}" for n in range(1, 11)), "Bonus 20", "Bonus 30", "Bonus Multiplier 2X", "Bonus Multiplier 3X", "Bonus Multiplier 5X", "Bonus Multiplier 10X",
]
MINI_FIELD = sorted(spatial.MINI_FIELD)
UPPER_LAMPS = {13, 14, 15, 16, 17, 24, 28, *range(32, 39), 45, 46, 47, 48}
LAMP_NOTES = {
	1: "Two bulbs on the insert board.",
	7: "Blinks from the start of Multi-Ball, also while the count in the ball-in-play display waits or stands still.",
	26: "Lit by completing 1-2-3-4-5. Every score is doubled for the rest of the ball.",
	27: "On the lower playfield above the 10 Bonus lamp. Flashes while a ball lost through a lit drain shield is returned.",
	28: "Lit during Multi-Ball: completing L-O-R-D again then awards the special.",
	30: "The amber arrow in front of the turnaround. With the 10X multiplier made, rollover 4 or 5 flashes it for a time; the turnaround from the right then lights a drain shield, the left one first.",
	31: "Flashes after rollover 4 or 5. The turnaround from the right then advances the bonus multiplier.",
	44: "Lit by rollover 4. The next visit to the lower eject hole kicks the mini-ball twice.",
	45: "Two bulbs, one below each lock arrow. Flashes when L-O-R-D is complete: the next eject hole locks the ball and starts Multi-Ball.",
	46: "Lit in Double-Trouble once its first, untimed target has been hit. It goes dark when a ball in an eject hole has the mini-ball kicked and comes back when a lane switch closes.",
}
for _n in range(8, 13):
	LAMP_NOTES[_n] = "Magna-Save time on the right: each right 3-bank target adds one lamp, and holding button 49 uses them up."
for _n in range(39, 44):
	LAMP_NOTES[_n] = "Magna-Save time on the left: each left 3-bank target adds one lamp, and holding button 50 uses them up."
for _n in range(13, 17):
	LAMP_NOTES[_n] = f"Letter in the mini-field. Lit by rollover {_n} or spotted by a completed 3-bank, within the limits of adjustments 32 and 35."
for _n in range(17, 22):
	LAMP_NOTES[_n] = f"Lit by switch {_n}."
for _n in (22, 23):
	LAMP_NOTES[_n] = "Lit by the turnaround from the left, or from the right with the 10X multiplier. A ball lost through this lane is served again."
for _n in (25, 29):
	LAMP_NOTES[_n] = "Flashes from the first target of this bank. Completing the bank before it goes out awards 5 bonus advances and spots a letter. Adjustment 32 at 00 stops the spotting during Multi-Ball, and 35 at 01 for the last letter."
for _n in range(33, 38):
	LAMP_NOTES[_n] = f"Arrow of 5-bank target {_n - 32}. Lit while the target belongs to the current pass, including after it has been hit."
for _n in range(49, 61):
	LAMP_NOTES[_n] = "Bonus in thousands; 10, 20 and 30 add to 1-9 up to 39,000."
for _n in range(61, 65):
	LAMP_NOTES[_n] = "Bonus multiplier."
for _n in MINI_FIELD:
	LAMP_NOTES[_n] = (("Two of the" if _n == 24 else "One of the") + " six bulbs in the row that lights the mini-field. In every retained run the factory L-1 and L-2 ROMs switch 24, 32, 38, 47 and 48 as one group. "
		+ {24: "A photograph of the underside shows yellow with an orange tinge near the first socket from the left, which is taken as one of its bulbs. The placement assumes the second socket for the other; it may be the third.",
			32: "The placement assumes the third socket from the left. No photograph shows its wires there, and it may be the second.",
			38: "In the clearest photograph of the underside YEL-GRN and RED-BLU hang at the fourth socket from the left, where it is placed.",
			47: "In the clearest photograph of the underside RED-VIO hangs at the fifth socket from the left, where it is placed.",
			48: "In the clearest photograph of the underside YEL-BLU hangs at the sixth socket from the left, where it is placed; 47 has the same column wire, and RED-VIO hangs at the fifth."}[_n] + " The cable hides most solder joints, so the pairing is a candidate. "
		"The home ROM `jngld_nt` uses some of the five as separate signals.")

# label, kind, wire, connections, transistor, part number, printed name
SOLENOIDS = {
	1: ("Ball Release", "coil", "GRY-BRN", "2P11-4, 8P3-1, 8P6-17", "Q15", "SA-23-850-DC"),
	2: ("Ball Ramp Thrower", "coil", "GRY-RED", "2P11-5, 8P3-2, 8P6-18", "Q17", "SG-23-850-DC"),
	3: ("General Illumination (Special Relay)", "gi", "GRY-ORN", "2P11-7, 3P7-1", "Q19", "5580-09555-00"),
	4: ("Left Drop Target 3-Bank Reset", "coil", "GRY-YEL", "2P11-8, 8P3-4, 8P6-20", "Q21", "SA3-23-850-DC"),
	5: ("Right Drop Target 3-Bank Reset", "coil", "GRY-GRN", "2P11-9, 8P3-5, 8P6-21", "Q23", "SA3-23-850-DC"),
	6: ("Buzzer", "coil", "GRY-BLU", "2P11-3, 8P3-6, 8P6-22", "Q25", "A-8597"),
	7: ("Lower Eject Hole Kicker", "coil", "GRY-VIO", "2P11-2, 8P3-7", "Q27", "SG-23-850-DC"),
	8: ("Upper Eject Hole Kicker", "coil", "GRY-BLK", "2P11-1, 8P3-8", "Q29", "SG-23-850-DC"),
	9: ("5-Bank Drop Target 1 (Left) Reset", "coil", "BRN-BLK", "2P9-9, 8P3-9", "Q31", "SA5-24-750-DC"),
	10: ("5-Bank Drop Target 2 Reset", "coil", "BRN-RED", "2P9-7, 8P3-10", "Q33", "SA5-24-750-DC"),
	11: ("5-Bank Drop Target 3 Reset", "coil", "BRN-ORN", "2P9-1, 8P3-11", "Q35", "SA5-24-750-DC"),
	12: ("5-Bank Drop Target 4 Reset", "coil", "BRN-YEL", "2P9-2, 8P3-12", "Q37", "SA5-24-750-DC"),
	13: ("5-Bank Drop Target 5 (Right) Reset", "coil", "BRN-GRN", "2P9-3, 8P3-13", "Q39", "SA5-24-750-DC"),
	14: ("5-Bank Drop Targets Release", "coil", "BRN-BLU", "2P9-4, 8P3-14", "Q41", "SA6-24-750-DC"),
	15: ("Bell", "coil", "BRN-VIO", "2P9-5, 7P1-17", "Q43", "SM-29-1000-DC"),
	16: ("Coin Lockout", "coil", "BRN-GRY", "2P9-6, 7P1-18, 7P2-4", "Q45", "SM-35-4000-DC"),
	17: ("Left Kicker", "coil", "BLU-BRN", "2P12-7, 8P3-17, 8P6-11", "Q2", "SG-23-850-DC"),
	18: ("Right Kicker", "coil", "BLU-RED", "2P12-4, 8P3-18, 8P6-12", "Q4", "SG-23-850-DC"),
	19: ("Upper Kicker", "coil", "BLU-ORN", "2P12-3, 8P3-19", "Q6", "SG-23-850-DC"),
	20: ("Mini-Ball Kicker", "coil", "BLU-YEL", "2P12-6, 8P3-20", "Q8", "SG-23-850-DC"),
	21: ("Left Magnet Relay", "relay", "BLU-GRN", "2P12-8, 8P3-21, 8P6-15", "Q10", "A-8592"),
	22: ("Right Magnet Relay", "relay", "BLU-BLK", "2P12-9, 8P3-22, 8P6-16", "Q12", "A-8592"),
}
SPECIAL_SWITCHES = {17: 12, 18: 28, 19: 40}
SPECIAL_WIRING = {17: "ORN-BRN, 2P13-5, 8P3-24, 8P6-5", 18: "ORN-RED, 2P13-3, 8P3-25, 8P6-6", 19: "ORN-BLK, 2P13-2, 8P3-26"}
SOLENOID_NOTES = {
	1: "Kicks a drained ball from the outhole onto the ball ramp.",
	2: "Throws the ball at the exit of the ball ramp into the shooter lane. The second ball then rolls on from switch 10 to 9.",
	3: ("Relay K1 on the power supply board. Its contact is closed at rest and carries all four illumination strings: upper playfield, lower playfield, backbox and coin door. "
		"Value 1 on this public address commands darkness and 0 commands light. In ordinary play the ROM holds 3 on while a ball in an eject hole has the mini-ball kicked. It does not do so during Multi-Ball. It also holds 3 on for about ten seconds at the start of Multi-Ball, until the second ball is served, blinks it when the special is won, blinks it on a tilt warning, holds it on from a tilt to the next serve, and holds it on while a ball is returned through a drain shield. "
		"The placements are the 29 playfield bulbs that photographs show, 14 on the lower and 15 on the upper board. No factory source prints a count, so the quantity of the whole circuit stays open. The backbox bulbs and three coin-door bulbs hang on the same relay and have no playfield position. "
		"The power sheet labels K1's driver `SOL.11 (Q35)` BRN-ORN; Table 4, the ROM and the corpus script all put it on 3."),
	4: "Raises the three left targets together.", 5: "Raises the three right targets together.",
	6: "Sounds below the playfield. Pulsed twice when the mini-ball repeats a lit letter, held for two seconds when the Multi-Ball count runs out, and used by other game events. Adjustment 38 can silence it; the runs used the factory setting. The parts supplement prints 5101-09126-00.",
	7: "Kicks the ball out of the lower eject hole.", 8: "Kicks the ball out of the upper eject hole.",
	14: "Works one lever that drops all five targets. The solenoid sheet letters this coil 8L15. The ROM pulses it at a game start, at every new ball in the runs, even when the wanted target is still up, before the wanted targets rise again, and in Double-Trouble to take back a target that was not hit in time.",
	15: "Rings in the cabinet, at the start of Multi-Ball and when a special is won. It has its own interrupter contact.",
	16: "On while coins are accepted. It goes off when the credits pass the maximum, 30 by default.",
	20: "Kicks the captive mini-ball up the mini-field; it then rolls down one of the four L-O-R-D lanes. The solenoid sheet draws it on 2J12-5; the driver board logic sheet confirms 2J12-6 for Q8.",
	21: "Its contact switches ground to the left magnet, fuse 8F2. The parts supplement prints 5580-09613-00 for the relay and 20-9297 for the magnet; the booklet prints 20-8991 for the magnet.",
	22: "Its contact switches ground to the right magnet, fuse 8F1. The parts supplement prints 5580-09613-00 for the relay and 20-9297 for the magnet; the booklet prints 20-8991 for the magnet.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def provenance(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def base(identifier: str, label: str, kind: str, group: str, address: int, *refs: str, availability: str = "used") -> dict[str, Any]:
	namespace = group.replace(".input", "").replace(".output", "")
	values = [str(address)]
	if group == "pinmame.input.switch" and address > 0:
		values = list(dict.fromkeys([str(address), f"{address:02d}", f"{address:03d}"]))
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"aliases": [{"namespace": namespace, "value": value} for value in values], "provenance": provenance(*refs)}


def switch_id(address: int) -> str:
	return f"switch.{slug(SWITCH_LABELS[address])}" if address in SWITCH_LABELS else f"switch.unused-{address}"


def lamp_id(address: int) -> str:
	return f"lamp.{slug(LAMP_LABELS[address - 1])}" if address <= 64 else f"lamp.unused-{address}"


def solenoid_id(address: int) -> str:
	if address == 25:
		return "relay.game-on-flipper-relay"
	if address in SOLENOIDS:
		label, kind, *_ = SOLENOIDS[address]
		return "gi.special-relay" if address == 3 else f"{kind}.{slug(label)}"
	if 45 <= address <= 48:
		return f"virtual.{'right' if address <= 46 else 'left'}-flipper-{'power' if address % 2 else 'hold'}"
	return f"virtual.unused-solenoid-{address}"


def matrix_wiring(address: int, lamp: bool = False) -> dict[str, str]:
	col, row = divmod(address - 1, 8)
	if lamp:
		columns, column_pins = ["BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY"], [8, 9, 6, 7, 3, 5, 1, 2]
		row_wires, row_pins = ["BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"], [1, 2, 3, 4, 5, 6, 9, 8]
		drive, back, drive_color, back_color = "2J5", "2J7", "YEL", "RED"
	else:
		columns, column_pins = ["BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY"], [9, 8, 7, 6, 5, 3, 2, 1]
		row_wires, row_pins = ["BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"], [9, 8, 7, 6, 5, 4, 3, 1]
		drive, back, drive_color, back_color = "2J2", "2J3", "GRN", "WHT"
	return {"board": "Williams System 7 driver board", "drive_wire": f"{drive_color}-{columns[col]}", "drive_connection": f"{drive}-{column_pins[col]}",
		"return_wire": f"{back_color}-{row_wires[row]}", "return_connection": f"{back}-{row_pins[row]}"}


def inputs() -> list[dict[str, Any]]:
	devices = []
	services = {
		-7: ("switch.advance", "Advance", "button", "coin door", "service.advance", "7SW75. Steps the audits, adjustments and diagnostic tests."),
		-6: ("switch.auto-up-manual-down", "Auto-Up / Manual-Down", "other", "coin door", "service.auto-manual", "Toggle switch 7SW74. PinMAME reads 1 for Auto-Up."),
		-5: ("switch.cpu-diagnostic", "CPU Diagnostic", "button", "CPU board in the backbox", "service.cpu-diagnostic", "SW1, `DIAGNOSTIC START`. s7.c asserts the CPU NMI while this input is 1."),
		-4: ("switch.sound-diagnostic", "Sound Diagnostic", "button", "sound board in the backbox", "service.sound-diagnostic", "SW1 on the sound board. Starts the sound board's self-test through s67s_diag."),
		-3: ("switch.master-command-enter", "Master Command Enter", "button", "CPU board in the backbox", "service.master-command-enter",
			"SW2, `ENTER`, in the part of the CPU board that its drawing marks NOT USED. s7_dips_r returns the two CPU-board DIP banks only while it is held. The booklet makes every adjustment with Advance and Auto-Up/Manual-Down."),
	}
	for address, (identifier, label, switch_type, location, role, notes) in services.items():
		optional = address == -3
		d = base(identifier, label, "switch", "pinmame.input.switch", address, CORE, WIRING, *([MANUAL, RUN] if address in {-7, -6} else []), availability="optional" if optional else "used")
		d.update(normally_closed=False, roles=[role], spatial=na("cabinet_or_service", CORE, WIRING), physical={"location": location, "switch_type": switch_type, "notes": notes})
		devices.append(d)
	for address in range(1, 65):
		used = address in SWITCH_LABELS
		label = SWITCH_LABELS[address] if used else f"Not Used matrix switch {address}"
		d = base(switch_id(address), label, "switch", "pinmame.input.switch", address, MANUAL, WIRING, CORE, RUN, availability="used" if used else "unused")
		d["wiring"] = matrix_wiring(address)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		if not used:
			d["spatial"] = na("unused", MANUAL)
			d["physical"] = {"notes": "The Switch Matrix prints Not Used. " + ("Test 03 still shows its number when held, because the ROM scans up to switch 50; that does not prove a contact is fitted." if address <= 50 else "Test 03 shows nothing for it.")}
			devices.append(d)
			continue
		cabinet = address in CABINET_ROLES
		d["normally_closed"] = False
		d["physical"] = {"location": "cabinet" if cabinet else "playfield", "notes": f"{SWITCH_NOTES[address]} {POLARITY}"}
		if address in SWITCH_TYPES:
			d["physical"]["switch_type"] = SWITCH_TYPES[address]
		if address in {12, 28, 40}:
			d["physical"]["quantity"] = 2
			d["provenance"]["source_refs"].append(PHOTOS)
		if address in {9, 10}:
			d["provenance"]["source_refs"].append(PARTS)
		if cabinet:
			d.update(roles=[CABINET_ROLES[address]], spatial=na("cabinet_or_service", MANUAL, WIRING))
		devices.append(d)
	for address in range(81, 89):
		used = address in {82, 84}
		side = "right" if address == 82 else "left"
		d = base(f"switch.{side}-flipper-button" if used else f"virtual.flipper-column-{address}", f"{side.title()} Flipper Button" if used else f"Unused flipper-column position {address}",
			"virtual", "pinmame.input.switch", address, CORE, SOURCE, *([RUN, MANUAL, WIRING] if used else []), availability="used" if used else "unused")
		if used:
			d["roles"] = [f"flipper.{side}.button"]
		d.update(spatial=na("virtual", CORE), physical={"notes": (
			f"PinMAME's cabinet {side} flipper button. On the machine button {'7SW72' if side == 'right' else '7SW73'} has two contacts, one for each {side} flipper coil ({'ORN-VIO, 2P12-1, 7P1-7' if side == 'right' else 'ORN-GRY, 2P12-2, 7P1-9'}). "
			f"FLIP_SWNO(0,0) copies it into no matrix switch, so the ROM never reads it. PinMAME fabricates outputs {'45/46' if side == 'right' else '47/48'} from it while game-on 25 is set."
			if used else "Generic flipper-column bit that Jungle Lord does not use (FLIP_SWNO(0,0)).")})
		devices.append(d)
	for address in (1, 2):
		d = base(f"dip.sound-board-ds1-position-{address}", f"Sound Board DS1 Position {address}", "dip_switch", "pinmame.input.dip", address, CORE, WIRING)
		d.update(spatial=na("dip_switch", CORE, WIRING), physical={"location": "backbox sound board", "switch_type": "dip", "notes": (
			f"Position {address} of the sound board's two-position switch DS1. The drawing's note reads `{'SELECTS SOUNDS/NOTES' if address == 1 else 'SELECTS SPEECH/NO SPEECH (W9/W4)'}`. PinMAME folds it into the sound command. The booklet gives no setting.")})
		devices.append(d)
	for address in range(9, 25):
		bank, switch, name = (f"F{address - 8}", "DS2", "FUNCTION") if address <= 16 else (f"D{address - 16}", "DS1", "MASTER COMMAND DATA")
		d = base(f"dip.cpu-board-{bank.lower()}", f"CPU Board {name.title()} {bank}", "dip_switch", "pinmame.input.dip", address, CORE, WIRING, availability="optional")
		d.update(spatial=na("dip_switch", CORE, WIRING), physical={"location": "backbox CPU board", "switch_type": "dip", "notes": (
			f"Switch {switch}, `{name}`, in the part of the CPU board that its drawing marks NOT USED. PinMAME returns it only while Enter (-3) is held. The booklet makes every adjustment with Advance and Auto-Up/Manual-Down.")})
		devices.append(d)
	return devices


def outputs() -> list[dict[str, Any]]:
	devices = []
	for address in range(1, 97):
		used = address <= 64
		label = LAMP_LABELS[address - 1] if used else f"Not Used lamp {address}"
		d = base(lamp_id(address), label, "lamp", "pinmame.output.lamp", address, *((MANUAL, WIRING, CORE, RUN) if used else (SOURCE, CORE)), availability="used" if used else "unused")
		if not used:
			d["spatial"] = na("unused", SOURCE, CORE)
			d["physical"] = {"notes": "Beyond the 8x8 lamp matrix. The game declares no extra lamp columns, so PinMAME publishes nothing here."}
			devices.append(d)
			continue
		d["wiring"] = matrix_wiring(address, True)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		d["physical"] = {"location": "backbox" if address <= 7 else "upper playfield" if address in UPPER_LAMPS else "lower playfield",
			"quantity": 2 if address in {1, 24, 45} else 1, "notes": LAMP_NOTES.get(address, "Game-status lamp on the insert board.")}
		if address <= 7:
			d.update(roles=["cabinet.backglass"], spatial=na("cabinet_or_service", WIRING))
		if address in MINI_FIELD:
			d["provenance"]["source_refs"] += [PHOTOS, OWNER_PHOTOS, VARIANT_RUN, NEW_TRICKS_TOPIC]
		if address in {22, 23, 25, 29, 30, 45, 46, *range(13, 17), *range(33, 38)}:
			d["provenance"]["source_refs"].append(RULES_RUN)
		devices.append(d)
	for address in [*range(1, 26), *range(45, 49), *range(51, 61)]:
		if address in SOLENOIDS:
			label, kind, wire, connection, transistor, part = SOLENOIDS[address]
			d = base(solenoid_id(address), label, kind, "pinmame.output.solenoid", address, MANUAL, WIRING, SOURCE, RUN, SCRIPT)
			d["wiring"] = {"board": "Williams System 7 driver board", "drive_wire": wire, "drive_connection": connection, "driver_transistor": transistor}
			d["physical"] = {"part_number": part, "location": "backbox power supply board" if address == 3 else "cabinet" if address in {15, 16} else "playfield"}
			if 9 <= address <= 13:
				notes = f"Raises 5-bank target {address - 8} (switch {address + 24}) only."
			elif address in SPECIAL_SWITCHES:
				notes = (f"Special solenoid. On the machine its own switch pair at the rubber fires it ({SPECIAL_WIRING[address]}) while game-on 25 is set. "
					f"In PinMAME scoring switch {SPECIAL_SWITCHES[address]} supplies it."
					+ (f" The solenoid sheet draws the switch return at 8P6-{address - 7} instead." if address < 19 else ""))
			else:
				notes = SOLENOID_NOTES[address]
			if address in {4, 5, 6, *range(9, 15), 21, 22}:
				d["provenance"]["source_refs"].append(PARTS)
			if address in {*range(4, 15), 20}:
				d["provenance"]["source_refs"].append(RULES_RUN)
			if address == 3:
				d["roles"] = ["gi.playfield"]
				d["provenance"]["source_refs"] += [PHOTOS, IPDB_IMAGES, TABLE]
			elif address in {15, 16}:
				d.update(roles=["cabinet.bell" if address == 15 else "cabinet.coin-lockout"], spatial=na("cabinet_or_service", WIRING))
			d["physical"]["notes"] = f"{notes} Test 02 step {address:02d} operates it."
		elif address == 25:
			d = base(solenoid_id(address), "Game On / Flipper Relay", "relay", "pinmame.output.solenoid", address, CORE, MANUAL, RUN)
			d.update(roles=["cabinet.flipper-enable-relay"], spatial=na("internal_nonvisual", CORE, MANUAL), physical={"location": "driver board in backbox", "notes": (
				"PinMAME publishes the game-on line here (S7_GAMEONSOL). It enables the flippers and solenoids 17-22. A tilt or a ball lost through a lit drain shield drops it until the next serve. Test 02 step 25 operates it.")})
		elif 45 <= address <= 48:
			right = address <= 46
			side = "right" if right else "left"
			d = base(solenoid_id(address), f"Synthetic {side} flipper {'power' if address % 2 else 'hold'} state", "virtual", "pinmame.output.solenoid", address, CORE, SOURCE, RUN, MANUAL)
			coils = "lower BLU-VIO, 7P1-8, 8P3-34, 8P6-3; upper BLK-YEL, 7P1-31, 8P3-33" if right else "lower BLU-GRY, 7P1-10, 8P3-32, 8P6-4; upper BLK-BLU, 7P1-30, 8P3-31"
			d.update(spatial=na("virtual", CORE), physical={"notes": (
				f"Fabricated by PinMAME from button {82 if right else 84} while game-on 25 is set; {'45 and 46' if right else '47 and 48'} assert together and model no winding or end-of-stroke switch. "
				f"The machine has two {side} flippers on this button, each with its own coil SFL-19-400/30-750-DC: {coils}. The upper coil is fed from the tap of the lower coil, so it gets power only when the lower flipper's end-of-stroke contact has opened. The solenoid sheet draws the lower coil at 8P6-{13 if right else 12} instead, and the cabinet sheet draws the two leads at 8P3-{'3 and 15' if right else '4 and 9'}.")})
			d["provenance"]["source_refs"].append(WIRING)
		else:
			unfitted = address in {23, 24}
			d = base(solenoid_id(address), f"Unfitted solenoid slot {address}" if unfitted else f"Unavailable solenoid {address}", "virtual", "pinmame.output.solenoid",
				address, *((MANUAL, CORE, RUN) if unfitted else (SOURCE, CORE)), availability="unused")
			d["spatial"] = na("unused", *((MANUAL, CORE) if unfitted else (SOURCE, CORE)))
			d["physical"] = {"notes": "Table 4 ends at 22: the driver board has six special-solenoid circuits, 17-22. PinMAME publishes the slot and Test 02 sweeps it." if unfitted
				else "Custom solenoids 51-60 need a game callback. Jungle Lord declares none, so PinMAME publishes nothing here."}
		devices.append(d)
	return devices


def mechanisms() -> list[dict[str, Any]]:
	s, c = switch_id, solenoid_id
	play = (MANUAL, RUN, RULES_RUN, SCRIPT, EMBEDDED)
	specs = [
		("ball-ramp", "Outhole, ball ramp and serve", "kicker", [c(1), c(2)], [s(42), s(9), s(10), s(43)],
			"Two balls. A drained ball rests in the outhole on switch 42 and coil 1 kicks it onto the ball ramp. The first ball rolls to the exit on switch 9, the second stops behind it on 10. "
			"Coil 2 throws the ball on 9 into the shooter lane, where it closes 43 until it is plunged; the ball on 10 then rolls to 9. A game starts only while both balls rest on these switches, at most one of them on 43.", (*play, PARTS, PHOTOS)),
		("five-bank", "Upper playfield 5-bank", "drop_target_bank", [c(n) for n in range(9, 15)], [s(n) for n in range(33, 38)],
			"Five in-line drop targets, 1 to 5 from left to right, each closed while down. Coils 9-13 each raise one target; coil 14 works one lever that drops all five. "
			"A game starts with 14 and then one raised target, number 3 in the runs. Completing a pass raises two targets, then three, four and five. The sequence carries over from ball to ball: before the next ball is served, 14 drops the bank and the targets of the pass that are still wanted rise again. "
			"After the fifth pass Double-Trouble raises one random target that stays up until it is hit, and then random targets one at a time, each dropped by 14 if it is not hit in time. A ball in an eject hole stops that time. "
			"A ball lost in Double-Trouble leaves the bank down until the next ball closes switch 44; then an untimed target rises again, and hitting it brings the next one.", (*play, PARTS)),
		("left-three-bank", "Left 3-bank", "drop_target_bank", [c(4)], [s(n) for n in (29, 30, 31)],
			"Three drop targets, closed while down. Coil 4 raises all three. It fires when the bank is complete, when its lamp 29 goes out first, and before the serve of a new ball, of a ball returned by a drain shield and of the second Multi-Ball ball, and when the Multi-Ball count runs out. A ball that drains and is returned during Multi-Ball does not raise it.", (*play, PARTS)),
		("right-three-bank", "Right 3-bank", "drop_target_bank", [c(5)], [s(n) for n in (25, 26, 27)],
			"Three drop targets, closed while down. Coil 5 raises all three. It fires when the bank is complete, when its lamp 25 goes out first, before the same serves as coil 4 and when the Multi-Ball count runs out.", (*play, PARTS)),
		("lower-eject-hole", "Lower eject hole", "kicker", [c(7)], [s(39)],
			"In ordinary play and during Multi-Ball the ball rests on switch 39 while the mini-ball plays, then coil 7 kicks it out. With Lock lamp 45 flashing the mini-ball is not kicked: Multi-Ball starts, coil 2 serves the second ball, and the held one waits while that ball rests on switch 43: 60 s in the longest run, past the end of the Multi-Ball count. Coil 7 fires within a second after switch 44 closes. While the count still runs it also fires without 44, about seven and a half seconds after the ball leaves 43. The count does not wait for the plunge either: with the second ball left on 43 it starts by itself about nine and a half seconds after the ball arrives there. Later in Multi-Ball the count stands still while the mini-ball plays for a ball in either hole. When the count runs out, coils 4 and 5 raise the 3-banks and the buzzer sounds.", play),
		("upper-eject-hole", "Upper eject hole", "kicker", [c(8)], [s(38)],
			"Works like the lower eject hole, with switch 38 and coil 8, including the lock while lamp 45 flashes. The hold past the end of the count was tried on the lower hole only. Extra Kick 44 does not apply here: the mini-ball gets one kick, and a second only when it misses every lane.", play),
		("mini-field", "Mini-field with captive mini-ball", "toy", [c(20)], [s(n) for n in range(13, 17)],
			"A small ball that never leaves the mini-field rests in front of its kicker. In ordinary play and during Multi-Ball a ball in either eject hole makes coil 20 kick it once, or twice in the lower hole with Extra Kick 44 lit; a ball that is locked with lamp 45 flashing does not. It then rolls down one of the lanes L, O, R and D (13-16) back to the kicker, and the held ball is released. When no lane switch closes, the ROM kicks it once more after about four seconds and releases the held ball about four seconds after that, without a letter.", (*play, WIRING, PHOTOS)),
		("left-magnet", "Left Magna-Save magnet", "other", [c(21)], [s(50)],
			"Electromagnet below the playfield above the left outside lane. While left magnet lamps are lit, holding button 50 closes relay 21 and the magnet holds the ball; the lamps go out one by one as the time is used.", (*play, WIRING, PARTS)),
		("right-magnet", "Right Magna-Save magnet", "other", [c(22)], [s(49)],
			"Electromagnet below the playfield above the right outside lane, worked by button 49 and relay 22 in the same way.", (*play, WIRING, PARTS)),
		("turnaround", "Ball turnaround", "other", [], [s(24), s(32)],
			"A U-shaped lane at the left with a rollover at each end, B-8448. The ROM tells the direction by the order of the switches: 24 then 32 is the left entry, 32 then 24 the right entry.", (*play, PARTS)),
	]
	for address, sensor in SPECIAL_SWITCHES.items():
		label = {17: "Left slingshot", 18: "Right slingshot", 19: "Upper right slingshot"}[address]
		specs.append((slug(label), label, "kicker", [c(address)], [s(sensor)],
			f"One kicker arm behind the rubber with a leaf switch near each end. On the machine the special-solenoid contacts there fire the coil directly while game-on 25 is set, and matrix switch {sensor} scores. "
			f"PinMAME derives output {address} from switch {sensor}. A tilt drops 25 and stops it.", (MANUAL, WIRING, SOURCE, CORE, RUN, PHOTOS)))
	for side, button, pair in (("right", 82, (45, 46)), ("left", 84, (47, 48))):
		specs.append((f"{side}-flippers", f"{side.title()} flippers (lower and upper)", "other", [c(n) for n in pair], [f"switch.{side}-flipper-button"],
			f"Two {side} flippers on one cabinet button, one at the front of the lower playfield and one on the upper playfield, each with its own coil SFL-19-400/30-750-DC. "
			f"A consumer drives button {button}; PinMAME fabricates {pair[0]}/{pair[1]} together while game-on 25 is set. The upper coil is fed from the tap of the lower coil, which the lower flipper's end-of-stroke contact shorts to the button's ground at rest. On the machine the upper flipper therefore starts when the lower one nears the end of its stroke.", (MANUAL, WIRING, SOURCE, CORE, RUN, EMBEDDED)))
	return [{"id": f"mech.{key}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*refs)}
		for key, label, kind, actuators, sensors, behavior, refs in specs]


def relationships() -> list[dict[str, Any]]:
	items = [{"id": f"relationship.special-{sensor}-{address}", "kind": "direct", "source": switch_id(sensor), "destination": solenoid_id(address), "provenance": provenance(CORE, SOURCE, MANUAL, RUN)}
		for address, sensor in SPECIAL_SWITCHES.items()]
	for address in [*range(17, 23), *range(45, 49)]:
		items.append({"id": f"relationship.game-on-gates-{slug(solenoid_id(address).split('.', 1)[1])}", "kind": "relay_gated", "source": solenoid_id(25), "destination": solenoid_id(address), "provenance": provenance(CORE, SOURCE, MANUAL)})
	return items


def displays() -> list[dict[str, Any]]:
	layouts = [("player-1", "Player 1 score", 2, 1, 7), ("player-2", "Player 2 score", 3, 9, 7), ("player-3", "Player 3 score", 0, 21, 7), ("player-4", "Player 4 score", 1, 29, 7),
		("ball-tens", "Ball in Play / Match tens", 4, 0, 1), ("ball-units", "Ball in Play / Match units", 5, 8, 1), ("credit-tens", "Credits tens", 6, 20, 1), ("credit-units", "Credits units", 7, 28, 1)]
	return [{"id": f"display.{key}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", MANUAL, SOURCE), "provenance": provenance(SOURCE, MANUAL, RUN)} for key, label, index, start, width in layouts]


def drivers() -> list[dict[str, Any]]:
	rows = [
		(GAME, "Jungle Lord (L-2)", "1981", "Williams", "identical", "Factory L-2 set. Its game identification reads 2503 2; the booklet prints 2503 1."),
		("jngld_l1", "Jungle Lord (L-1)", "1981", "Williams", "identical", "Factory L-1 set; only IC14 and IC26 differ. In the retained runs it fires the same coils in the same order as L-2 in the switch test, a game and Multi-Ball. The solenoid test and the turnaround run use the same coils; the turnaround run has one serve attempt fewer. The mini-field lamps work as one group."),
		("jngld_nt", "Jungle Lord (New Tricks)", "2013", "A.M. Thurnherr", "identical", "Home ROM for the unchanged machine; only IC14 and IC26 differ. It keeps every switch and coil address and adds skill and combo shots. It uses some mini-field lamps as signals. In the runs 47 lights at the game start, 48 joins when switch 44 closes, and both go out about two seconds later. 48 also lights after a turnaround from the right, and 38 alone lights with the mini-ball during Multi-Ball. Its author suggests replacing the row with a strip on the one lamp that still flashes."),
		("jngld_ntl2b", "Jungle Lord (New Tricks L-2beta)", "2021", "idealjoker", "identical", "Later version of the New Tricks home ROM, revision 23; only IC14 and IC26 differ. Not available and not run: its use of the mini-field lamps is unverified."),
		("jngld_ntl2", "Jungle Lord (New Tricks L-2)", "2022", "idealjoker", "identical", "Later version of the New Tricks home ROM; only IC14 and IC26 differ. PinMAME's source says it fixes a couple of light problems and the EPROM checksums. Not available and not run: its use of the mini-field lamps is unverified."),
		("jngld_ntl3", "Jungle Lord (New Tricks L-3beta)", "2022", "idealjoker", "identical", "Last version of the New Tricks home ROM; only IC14 and IC26 differ. Its manual adds a 500K jackpot for locking the second ball while the mini-ball runs, which also ends the Multi-Ball timer, keeps L-O-R-D progress between Multi-Balls, and lets adjustment 32 select further extra balls. It drops the extra kick, the buzzer tune and adjustments 35 and 36, shortens the Multi-Ball bell, and uses the Extra Kick lamp for an extra ball. Not available and not run: its use of the mini-field lamps is unverified."),
	]
	return [{"id": i, "description": d, "manufacturer": m, "year": y, "flags": 0, "physical_compatibility": c, "variant_notes": n} for i, d, y, m, c, n in rows]


def excerpts(source: str) -> list[dict[str, Any]]:
	return [{"id": f"excerpt.{slug(name.removesuffix('.md'))}", "locator": locator, "path": f"evidence/excerpts/{MACHINE_ID}/{name}", "sha256": digest, "method": "manual",
		"transcribed_by": "curator; source text and data files read directly" if name in UNREVIEWED else "curator; page images and photographs read visually", "reviewed": name not in UNREVIEWED}
		for name, (digest, locator, sources_) in EXCERPTS.items() if source in sources_]


def sources(root: Path) -> list[dict[str, Any]]:
	records = []
	for identifier, d in DOCUMENTS.items():
		records.append({"id": identifier, "kind": "manual", "uri": f"https://www.ipdb.org/files/1338/{d['filename']}", "sha256": d["sha256"], "revision": d["revision"], "source_id": "ipdb:1338",
			"original_filename": d["filename"], "acquired_at": DOCUMENTS_ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION; retained for local research; original copyright retained; full document not redistributed",
			"attribution": "Williams Electronics, Inc.; scan hosted by the Internet Pinball Database",
			"locator": f"{d['title']}. Retained unchanged at external:pinmame-manuals/{(MANUAL_FOLDER / d['filename']).as_posix()}; {d['pages']} PDF pages, {d['size']} bytes.", "excerpts": excerpts(identifier)})
	photo = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally for curation and not redistributed"}
	core = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors", "revision": REVISION, "acquired_at": REVISION_COMMITTED}
	records += [
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1338", "sha256": IPDB_PAGE[1], "source_id": "ipdb:1338", "acquired_at": DOCUMENTS_ACQUIRED,
			"locator": f"IPDB machine 1338 page, retained at external:pinmame-manuals/{(MANUAL_FOLDER / IPDB_PAGE[0]).as_posix()}, {IPDB_PAGE[2]} bytes: Jungle Lord, Williams, February 1981, model 503, System 7, 6,000 units.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "excerpts": excerpts(IPDB)},
		{"id": OPDB, "kind": "human_review", "uri": "https://mp-data.sfo3.cdn.digitaloceanspaces.com/latest-opdb.json", "sha256": OPDB_SHA, "acquired_at": "2026-08-14T17:53:43Z",
			"locator": "Retained external:pinmame-review-artifacts/opdb-import/latest-opdb.json; machine G5nkY-MDv88, Jungle Lord, Williams, IPDB 1338, manufactureDate 1981-02-01.",
			"license": "NOASSERTION", "attribution": "Open Pinball Database contributors", "excerpts": excerpts(OPDB)},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/jungle-lord/gallery", "sha256": PINSIDE_MANIFEST_SHA, "acquired_at": PHOTOS_ACQUIRED,
			"locator": f"51 owner photographs retained at external:pinmame-review-artifacts/{(REVIEW_FOLDER / 'pinside-gallery').as_posix()}; this record's digest is that folder's manifest and acquired_at the time the manifest was written. The pixel reads and fits are in {spatial.REGISTER.as_posix()}.",
			**photo, "attribution": "Pinside gallery contributors", "excerpts": excerpts(PHOTOS)},
		{"id": OWNER_PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/jungle-lord/market", "sha256": spatial.OWNER_PHOTOS_SHA, "acquired_at": "2026-12-24T19:10:50Z",
			"locator": f"12 owner photographs from Pinside listings 68663, 69574, 72010, 85781, 127452, 157728, 167481, 180675 and 180687 and forum post 282022, with the pixel reads made on them, retained at external:pinmame-review-artifacts/{(REVIEW_FOLDER / 'owner-photographs').as_posix()}; index.json gives each picture's page, address, time and digest, and this record's digest is the folder's manifest.",
			**photo, "attribution": "Pinside members who posted them", "excerpts": excerpts(OWNER_PHOTOS)},
		{"id": IPDB_IMAGES, "kind": "human_review", "uri": "https://www.ipdb.org/showpic.pl?id=1338", "sha256": IPDB_IMAGES_MANIFEST_SHA, "acquired_at": PHOTOS_ACQUIRED, "source_id": "ipdb:1338",
			"locator": f"37 IPDB images retained at external:pinmame-review-artifacts/{(REVIEW_FOLDER / 'ipdb-images').as_posix()}; this record's digest is that folder's manifest. image-25.jpg (lit machine) and image-26.jpg (whole playfield) are pages of {spatial.REGISTER.as_posix()}.",
			**photo, "attribution": "Internet Pinball Database contributors", "excerpts": excerpts(IPDB_IMAGES)},
		{"id": NEW_TRICKS, "kind": "human_review", "uri": "https://o.pinside.com/5/11/96/511966c6ebd9266a79aeeb9f7833919316916fe4.pdf", "sha256": NEW_TRICKS_FILES[NEW_TRICKS][1], "original_filename": "JLnt_L3beta.pdf", "acquired_at": "2026-12-24T00:29:59Z",
			"locator": f"Manual of the New Tricks home ROM, revision 2513 L33, 3 pages; retained at external:pinmame-review-artifacts/{(REVIEW_FOLDER / NEW_TRICKS_FILES[NEW_TRICKS][0]).as_posix()}.", **photo, "attribution": "idealjoker", "excerpts": excerpts(NEW_TRICKS)},
		{"id": NEW_TRICKS_TOPIC, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/announce-jungle-lord-new-tricks-home-rom", "sha256": NEW_TRICKS_FILES[NEW_TRICKS_TOPIC][1], "acquired_at": "2026-12-24T00:29:59Z",
			"locator": f"Posts 1, 32, 35 and 42 by the ROM's author, copied word for word to external:pinmame-review-artifacts/{(REVIEW_FOLDER / NEW_TRICKS_FILES[NEW_TRICKS_TOPIC][0]).as_posix()}, because the page refuses plain downloads.", **photo, "attribution": "idealjoker; Pinside forum", "excerpts": excerpts(NEW_TRICKS_TOPIC)},
		{"id": SOURCE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7games.c", "sha256": SOURCE_FILES["src/wpc/s7games.c"],
			"locator": "Lines 134-230: INITGAMEFULL(jngld,s7_dispS7,0,0,13982, 12,28,40,0,0,0), the six ROM sets and their comments; s7_dispS7.", **core, "excerpts": excerpts(SOURCE)},
		{"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7.c", "sha256": SOURCE_FILES["src/wpc/s7.c"],
			"locator": "s7_vblank, setSSSol (solenoids 17-24 need the game-on line), switch-column read, s7_dips_r, MACHINE_DRIVER_START(s7); core.c core_updateSw, core.h FLIP_SWNO, s7.h S7_COMPORTS and S7_GAMEONSOL, wmssnd.c s67s_cmd_w and s67s_diag.", **core},
	]
	for filename in ("src/wpc/core.c", "src/wpc/core.h", "src/wpc/s7.h", "src/wpc/wmssnd.c"):
		records.append({"id": "pinmame.dependency." + slug(filename), "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/{filename}",
			"sha256": SOURCE_FILES[filename], "revision": REVISION, "acquired_at": REVISION_COMMITTED, "locator": "Source read-path, flipper and sound dependency cited by pinmame.system-7-current. LICENSE SHA-256 " + SOURCE_FILES["LICENSE"],
			"license": "BSD-3-Clause" if filename.endswith("s7.h") else "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"rights": "Pinned repository LICENSE distinguishes explicitly marked BSD files from inherited old-MAME files; no blanket BSD assertion for unmarked core/sound dependencies."})
	name, digest = SCRIPT_FILE
	records += [
		{"id": ROM, "kind": "rom_static_analysis", "uri": f"external:pinmame-roms/{GAME}.zip", "sha256": ROM_SHA, "revision": "L-2",
			"locator": "Authorized jngld_l2 archive. Its members match the pinned s7games.c SHA-1 values; the ROM was run, not disassembled. ROM bytes are not committed.", "license": "NOASSERTION", "attribution": "Williams Electronics, Inc."},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/{quote(name, safe='/')}", "revision": SCRIPT_REVISION, "sha256": digest, "acquired_at": SCRIPT_REVISION_COMMITTED,
			"locator": f"{name} in the pinned known-working script corpus, 4586 lines; cGameName jngld_l2. Runtime authority for the solenoid callbacks, the special relay's sense, the ball ramp, the mini-ball and the lamp mapping.",
			"license": "NOASSERTION", "attribution": "The authors credited in the script", "known_working": True, "excerpts": excerpts(SCRIPT)},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{(spatial.TABLE_FOLDER / spatial.TABLE_FILE).as_posix()}", "original_filename": spatial.TABLE_FILE, "sha256": spatial.TABLE_SHA, "acquired_at": spatial.TABLE_ACQUIRED,
			"locator": (f"Community table 1.05 by Tony The Wrench, {spatial.TABLE_SIZE} bytes. vpxtool git:v0.33.3 extraction: {spatial.EXTRACTION_FILES} files, {spatial.EXTRACTION_BYTES} bytes, manifest SHA-256 {spatial.EXTRACTION_SHA}. "
				"Bounds 0, 0, 1000, 2000. Its two playfield pictures are the frame of the photo register; its objects supply coordinates that the register confirms."),
			"license": "NOASSERTION", "rights": "NOASSERTION; redistribution rights not granted", "attribution": "Tony The Wrench; plastics and playfield by Francisco666; earlier work by JPSalas, Kristian and 32assassin", "excerpts": excerpts(TABLE)},
		{"id": EMBEDDED, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{spatial.EXTRACTION.as_posix()}/script.vbs", "original_filename": "script.vbs", "sha256": spatial.SCRIPT_SHA, "acquired_at": spatial.TABLE_ACQUIRED,
			"locator": "The retained 1.05 table's embedded script, 579 lines; names every placed switch, coil and lamp object.", "license": "NOASSERTION", "attribution": "Tony The Wrench and the authors credited in the script", "known_working": True, "excerpts": excerpts(EMBEDDED)},
		{"id": RUN, "kind": "runtime_scenario", "uri": "repo:" + RUNTIME.as_posix(), "sha256": PINNED[RUNTIME], "revision": REVISION, "acquired_at": "2026-12-23T23:46:10Z", "license": "NOASSERTION", "attribution": "pinmame-game-defs curator; acquired_at is the last trace's file time",
			"locator": (f"Compact evidence derived by tools/jungle_lord_runtime_evidence.py from nine retained jngld_l2 runs on the 46e1a01a LibPinMAME build. Raw traces under external:pinmame-review-artifacts/{runtime_evidence.HARNESS.as_posix()}, manifest SHA-256 {runtime_evidence.HARNESS_MANIFEST_SHA}. "
				+ load_json(root / RUNTIME)["recreation_notes"][0]["text"])},
		{"id": RULES_RUN, "kind": "runtime_scenario", "uri": "repo:" + RULES_RUNTIME.as_posix(), "sha256": PINNED[RULES_RUNTIME], "revision": REVISION, "acquired_at": "2026-12-24T02:16:46Z", "license": "NOASSERTION", "attribution": "pinmame-game-defs curator; acquired_at is the last trace's file time",
			"locator": (f"Compact evidence derived by tools/jungle_lord_runtime_evidence.py from ten later jngld_l2 runs on the same build. Raw traces under external:pinmame-review-artifacts/{runtime_evidence.RULES_HARNESS.as_posix()}, manifest SHA-256 {runtime_evidence.RULES_MANIFEST_SHA}. The run dt2 was made in a folder of its own and then moved here, so the paths inside it name harness-rules-tries/6. "
				+ load_json(root / RULES_RUNTIME)["recreation_notes"][0]["text"])},
		{"id": VARIANT_RUN, "kind": "runtime_scenario", "uri": "repo:" + variant_runs.OUTPUT.as_posix(), "sha256": PINNED[variant_runs.OUTPUT], "revision": REVISION, "acquired_at": "2026-12-24T00:28:14Z", "license": "NOASSERTION", "attribution": "pinmame-game-defs curator; acquired_at is the last trace's file time",
			"locator": (f"Comparison derived by tools/jungle_lord_variant_runs.py from the solenoid test, switch test, gameplay, Multi-Ball and turnaround scenarios run on jngld_l1 and jngld_nt. Raw traces under external:pinmame-review-artifacts/{variant_runs.VARIANTS.as_posix()}, manifest SHA-256 {variant_runs.VARIANTS_MANIFEST_SHA}. "
				"In these runs the five mini-field lamp numbers never differ for more than a sampling stagger on L-1 and L-2, and do on the 2013 home ROM.")},
	]
	return records


def build(root: Path = ROOT) -> dict[str, Any]:
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Jungle Lord", "manufacturer": "Williams", "year": 1981, "model_number": "503", "kind": "physical_pinball", "ipdb_id": 1338, "opdb_id": "G5nkY-MDv88"},
		"controller": {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True},
		"drivers": drivers(), "inputs": inputs(), "outputs": outputs(), "displays": displays(), "mechanisms": mechanisms(), "relationships": relationships(),
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {
			"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
			"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "candidate"}},
		"conflicts": [], "sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "partial"}}
	return spatial.apply(definition, root)


def verify_files(root: Path = ROOT) -> None:
	spatial.read_seeds(root)
	folder = root / "evidence/excerpts" / MACHINE_ID
	if {p.name for p in folder.iterdir()} != set(EXCERPTS):
		raise RuntimeError("excerpt folder and excerpt list differ")
	for path, digest in [*((folder / name, item[0]) for name, item in EXCERPTS.items()), *((root / p, d) for p, d in PINNED.items())]:
		if not path.is_file() or sha(path) != digest:
			raise RuntimeError(f"evidence absent or changed: {path}")
	for run in [r for path in (RUNTIME, RULES_RUNTIME) for r in load_json(root / path)["runtime"]["raw_runs"]]:
		path = root / run["scenario_path"]
		if not path.is_file() or sha(path) != run["scenario_sha256"]:
			raise RuntimeError(f"scenario absent or changed: {path}")


def expected_artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	verify_files(root)
	definition = build(root)
	data = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: (root / KNOWLEDGE_SEED).read_bytes(),
		REPORT: canonical_bytes(data), REPORT_MD: spatial.report_markdown(data).encode("utf-8")}


def guard_destination(root: Path) -> None:
	tail = DEFINITION.relative_to("machines/partial")
	for directory in ("author-ready", "stubs"):
		if (root / "machines" / directory / tail).exists():
			raise RuntimeError(f"refusing stale or author-ready destination: {directory}")
	path = root / DEFINITION
	if path.exists() and load_json(path)["coverage"]["status"] == "author_ready":
		raise RuntimeError("refusing to overwrite an existing author-ready artifact")


def regenerate(root: Path = ROOT) -> None:
	guard_destination(root)
	verify_external(root)
	for relative, content in expected_artifacts(root).items():
		path = root / relative
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(content)


def check(root: Path = ROOT) -> None:
	guard_destination(root)
	for relative, content in expected_artifacts(root).items():
		path = root / relative
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"curator drift: {relative}")


def configured_root(variable: str) -> Path | None:
	value = os.environ.get(variable)
	if value is None:
		return None
	path = Path(value)
	if not value.strip() or not path.is_dir():
		raise RuntimeError(f"configured evidence root unavailable: {variable}={value!r}")
	return path


def manifest_targets() -> list[tuple[str, Path, str, str]]:
	review = "PINMAME_REVIEW_ARTIFACTS_ROOT"
	return [("PINMAME_VPX_SOURCES_ROOT", spatial.EXTRACTION, GAME, spatial.EXTRACTION_SHA),
		(review, runtime_evidence.HARNESS, GAME, runtime_evidence.HARNESS_MANIFEST_SHA),
		(review, runtime_evidence.RULES_HARNESS, GAME, runtime_evidence.RULES_MANIFEST_SHA),
		(review, variant_runs.VARIANTS, variant_runs.VARIANTS_GAME, variant_runs.VARIANTS_MANIFEST_SHA),
		(review, REVIEW_FOLDER / "pinside-gallery", GAME, PINSIDE_MANIFEST_SHA), (review, REVIEW_FOLDER / "owner-photographs", GAME, spatial.OWNER_PHOTOS_SHA), (review, REVIEW_FOLDER / "ipdb-images", GAME, IPDB_IMAGES_MANIFEST_SHA),
		(review, REVIEW_FOLDER / "new-tricks", "jngld_nt", NEW_TRICKS_MANIFEST_SHA)]


def write_manifests() -> None:
	directories = []
	for variable, relative, game, pinned in manifest_targets():
		root = configured_root(variable)
		if root is None:
			raise RuntimeError(f"{variable} must be set to write its manifest")
		digest = hashlib.sha256(manifest_bytes(build_manifest(root / relative, game)) + b"\n").hexdigest()
		if digest != pinned:
			raise RuntimeError(f"manifest of {relative} would be {digest}, not the pinned {pinned}; nothing was written")
		directories.append((root / relative, game))
	for directory, game in directories:
		write_manifest(directory, game)


def verify_external(root: Path = ROOT) -> None:
	verify_files(root)
	manuals = configured_root("PINMAME_MANUALS_ROOT")
	if manuals is not None:
		for name, digest, size in [*((d["filename"], d["sha256"], d["size"]) for d in DOCUMENTS.values()), IPDB_PAGE]:
			path = manuals / MANUAL_FOLDER / name
			if not path.is_file() or path.stat().st_size != size or sha(path) != digest:
				raise RuntimeError(f"retained document absent or changed: {path}")
	review = configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if review is not None:
		for variable, relative, game, pinned in manifest_targets():
			if variable == "PINMAME_REVIEW_ARTIFACTS_ROOT":
				try:
					digest = check_manifest(review / relative, game)
				except ValueError as exc:
					raise RuntimeError(f"retained directory manifest absent or changed: {exc}") from exc
				if digest != pinned:
					raise RuntimeError(f"retained directory manifest absent or changed: {relative}")
		for name, digest in NEW_TRICKS_FILES.values():
			if sha(review / REVIEW_FOLDER / name) != digest:
				raise RuntimeError(f"retained home ROM document changed: {name}")
		runtime_evidence.check(review, root)
		variant_runs.check(review, root)
		snapshot = review / "opdb-import/latest-opdb.json"
		if not snapshot.is_file() or sha(snapshot) != OPDB_SHA:
			raise RuntimeError("retained OPDB snapshot absent or changed")
	checkout = configured_root("PINMAME_SOURCE_ROOT")
	if checkout is not None:
		for name, digest in SOURCE_FILES.items():
			if not (checkout / name).is_file() or sha(checkout / name) != digest:
				raise RuntimeError(f"pinned source absent or changed: {name}")
	scripts = configured_root("PINMAME_VPX_SCRIPTS_ROOT")
	if scripts is not None and sha(scripts / SCRIPT_FILE[0]) != SCRIPT_FILE[1]:
		raise RuntimeError("pinned script changed")
	roms = configured_root("PINMAME_ROM_LIBRARY_ROOT")
	if roms is not None:
		archive = roms / f"{GAME}.zip"
		if not archive.is_file() or sha(archive) != ROM_SHA:
			raise RuntimeError("authorized ROM archive absent or changed")
		with ZipFile(archive) as z:
			members = {hashlib.sha1(z.read(m)).hexdigest() for m in z.infolist()}
		if not ROM_MEMBERS <= members:
			raise RuntimeError("ROM members differ from the pinned s7games.c declarations")
	spatial.verify_external(root, configured_root)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--write-manifests", action="store_true", help="rewrite the retained folders' manifests and require the pinned digests")
	args = parser.parse_args()
	if args.check:
		check()
		verify_external()
		print("Jungle Lord definition, seed, knowledge, excerpts, runtime evidence and spatial report match.")
	elif args.write_manifests:
		write_manifests()
		print("Jungle Lord evidence manifests rewritten and match their pins.")
	else:
		regenerate()
		print("Regenerated Jungle Lord partial artifacts.")


if __name__ == "__main__":
	main()

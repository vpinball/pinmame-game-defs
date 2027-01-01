"""Deterministic, fail-closed curation of Gottlieb Genie (1979, System 1 with the multi-mode sound board).

Wiring comes from the transcribed technical chart, which is checked against the three sheets of Genie's own
manual and the factory's drawings of the common boards, runtime behaviour from the pinned harness runs, and geometry
from photographs of several playfields. Every placement is measured on one picture and has to agree with another.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from typing import Any

import playfield_register
from curate_count_down import DISPLAYS as COUNT_DOWN_DISPLAYS, OPTIONS, PRINTED_DIP, chart_table, not_applicable, provenance, require, sha256
from curate_joker_poker import DRAWN_OUTPUTS, aliases
from curate_sinbad import CABINET_SWITCHES as SYSTEM_1_CABINET_SWITCHES
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.genie.1979"
SLUG = "gottlieb/genie-1979"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
STATUS = "author_ready"
DEFINITION_PATH = Path(f"machines/author-ready/{SLUG}.json")
PARTIAL_PATH = Path(f"machines/partial/{SLUG}.json")
SEEDS = Path("tools/seeds")
SEED_PATH = SEEDS / f"{SLUG}.json"
KNOWLEDGE_SEED_PATH = SEEDS / f"{SLUG}.md"
OBJECTS_PATH = SEEDS / f"{SLUG}-objects.json"
REGISTER_PATH = SEEDS / f"{SLUG}-photo-register.json"
BELOW_PATH = SEEDS / f"{SLUG}-photo-register-below.json"
RUNS_PATH = SEEDS / f"{SLUG}-runs.json"
KNOWLEDGE_PATH = Path(f"knowledge/{SLUG}.md")
REPORT_PATH = Path(f"reports/spatial/{SLUG}.json")
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
RUNTIME_PATH = Path("evidence/runtime/gts1/genie-1979.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CHART_EXCERPT = EXCERPTS / "technical-chart.md"
FACTORY_EXCERPT = EXCERPTS / "factory-drawings.md"
MANUAL_EXCERPT = EXCERPTS / "manual.md"

VPX_RELATIVE = Path("gottlieb/genie-1979")
TABLE_FILE = "Genie (1979).vpx"
WIDTH, HEIGHT = 1116.0, 2186.0
TABLE_SHA256 = "4c3490711cc2b4c8417a232f531ea4a64ceedefef950f428c104ffb709576e4a"
SCRIPT_SHA256 = "1827b90b725c7806ea5f17c3de19ec007c74fe0150f7473c236c89a0ea72b417"
PICTURE_SHA256 = "3d9b617b22d472cec9807d2e7470fcabc3583b88cf4caa881f44a3f321dcc01d"
MANIFEST_SHA256 = "6f761d4c8b858fee3fb07d2e02e2eef2866809deda1abb32d73d514250d77577"
CANDIDATES_SHA256 = "82999b72e9f0621194c56b98702fd4cb49a7bb952fb0cd17e6f7e7fa62d416a8"
EXTRACTED_FILES, EXTRACTED_BYTES = 840, 35719990
# The unreviewed record this one replaces.
PARTIAL_SHA256 = "d0f86ea74026b414f0d75e893c6acc7f2599208c08c1bc9797523f89cc28649b"
LIBRARY_SHA256 = "554da222cdff8080854c9bf59ad891fd8f44f2a3013deba4f6f0d62058ca3d78"
KEYS_LIBRARY_SHA256 = "563f599c5d5adf22ac0f9ba8cf2ffe90491fe868b72233f7e7b4960b81e8f4c1"
CORE_LIBRARY_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
CORPUS_FILE, CORPUS_SCRIPT_SHA256 = "Genie (Gottlieb 1979).vbs", "1c98f981839139ca60b99971c5c10a7def9d3ef7dfe59665d30116d38a6c8ea5"
CHART_FILE = "Gottlieb_Genie_Tech_Chart.pdf"
CHART_SHA256 = "f624c480f9760e8da740e7bf8bc58dbeac3105103dfef0f85202da47ac05fac9"
# The factory manual as page images, and the manifest that names their digests.
MANUAL_FOLDER, MANUAL_PAGES_SHA256 = "scribd-223468180", "a7123eb3308682d4b1ca83cf63befca663bf7f3d16c98715e0666b8714ebf883"
# Retained pages and photographs under review-artifacts/<machine>/.
RETAINED = {
	"photos/ipdb-997-page.json": "053ee1d4a5fa27adea074dafee648590b4c0c234a6e263d79c53de969ab5e32b",
	"web/pinrepair-sys1.html": "d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a",
	"web/driver2.gif": "9965ab4534c969bd0e9ca3b1508fc22961b65223424147d975a6f2efbe76345e",
	"web/pinrepair-cpu3.gif": "b588e3cf8ba9694d35397dc48a6a1fdfb805fccbb9e97c117807ff3886f402ac",
	"web/pinrepair-cpu4.gif": "26328afccc4fd9cd86f1f718701e5d60982f75afd249c15506b1769cbba58a68",
	"web/bottom1.gif": "76d21b21fff25a02616ef426809625e627265d6b18675ca4ac06d821e9e06cb6",
	"web/bottom2.gif": "23d85cd042fd9f06d4d1e3cb2739e8220c734c542f329236b9830128dbd07b96",
	"web/pinrepair-genie1.gif": "bb31fe16addee8f35549b7c877c1ce9463b74acc3285652bc1def59d69723386",
	"web/pinrepair-sound2.gif": "48f542ef1fbc29abd9345bcd7f8d91e8c63e6af1fe1dc160d98a5f43382ccd6e",
	"photos/ipdb-image-4.jpg": "57edf1ba29fc9c895a0c4a675287532afabb88b3d63b60230d3879b32546bbfb",
	"photos/ipdb-image-32.jpg": "ae1e12d34813047411f740a54923d8758ef37b514069842438ad2f33ab3b9166",
	"photos/ipdb-image-33.jpg": "275dd233a74185aa8d39ee04b221d40aca435b036589d4add0b97da4707ca456",
	"photos/ipdb-image-37.jpg": "82bf8a925b07a2101fd383f79387fb449c18abfce725ed059bd886b121860447",
	"photos/ipdb-image-38.jpg": "3f3b71cee2ecac3e280350d79980fa708ef1e005ca825c4aa8f4624913db503b",
	"photos/ipdb-image-41.jpg": "32890b2513e79ef6939bc5cde72f58bf37aba8e6e7e7981a8ac3bd1a12fbddd0",
	"photos/ipdb-image-42.png": "35415f55328c31471e343ad221778d09a5dda2bf42a3809b782fcf67b41b0cec",
	"pinside/pinside_forum_7756324_09de4689c333.png": "f2fa13e824a9f0bc53f223379032f459d4d0ae9d48af1a14788d0b42af504a2e",
	"pinside/pinside_forum_7756324_39fc21db6b5a.png": "74ee60881b0f63e2ab79c91f836a8f939ec9a50b7e20ee876671d7b6e7367d4f",
	"pinside/pinside_forum_1673283_e2e642a9b6ae.jpg": "1f47a16aad03a56f34eb8468ab6aab736dbad54979dab8410c9a64d1aa0855e0",
	"pinside/pinside_forum_2217013_1a59f1289ce9.jpg": "fd8440776aaa1a775cae32bf5b2db1b2d1a01b8d21320f1b80f883be96b0ac26",
	"pinside/pinside_forum_2217013_457d501eb285.jpg": "bb7369c175c2c270109ea6c6acdb045510a241befc0fe33b1e3bfd7875ea2977",
	"pinside/pinside_forum_1672817_0d4a6e8f2f76.jpg": "8d9090a9eee431ec2447c68c7f6a98d72f783603ce6a8e89a6232fe9280db1e6",
	"pinside/pinside_forum_1672817_86152bb7cf75.jpg": "f51775e69bd62e7d34a48e6ad0267665290d7c9c7e082546f8df6b303a0a692f",
	"pinside/pinside_forum_2283596_5c8832e82b29.jpg": "e786a097ff9675ba192d2e5f1c2dc2b929874c13707fc0aa42dd86e85a319dc3",
	"pinside/pinside_forum_4888973_982eff011056.jpg": "546bb4806f157544c1d30b7e8644d8aca2da704be39179a78fba361c38278046",
	"pinside/pinside_forum_5318586_de3c2d04d0a6.jpg": "0f427f37e598d1ca1e4431e8b74438d4c1236813bf666e5b744e78690be11dde",
	"pinside/pinside_forum_7318610_e09dab53f2b5.jpg": "e4af20eb2f6800bb3d7f1377ffcb3f5b55c712cb29e6230929e6dc6a4f21dc85",
	"pinside/pinside_forum_7782656_138df04a0008.jpg": "3427dc813dc6e79ed3764cdbee4ddbb65019bb7dc6eb4ff7cb6151f30193881c",
}
# The manifest of each folder that holds them.
RETAINED_MANIFESTS = {
	"photos": "cd36a647b657d8d1e6319a8082823c9fe752f412df947e33f24f57a8ffd04639",
	"pinside": "77f15602e9e91419880a26ba9c290c4c459efc992eef37c0f30cc4f5aa5212bf",
	"web": "385681070983eb32b605fba2a9738ef8921bb521cbcade86484bd5b6fc8f651c",
}

CORE, COMMON, GAME, SOUND_CORE = "pinmame.core.gts1", "pinmame.core.common", "pinmame.game.genie", "pinmame.core.gts80s"
CATALOG, PROFILE = "pinmame.catalog.4ec52ff0ac13", "controller-profile.pinmame-gts1"
CHART, GUIDE, MANUAL = "technical-chart.genie", "repair-guide.system-1", "manual.genie"
SWITCH_SHEET, COIL_SHEET, LAMP_SHEET = "schematic.genie-switch-matrix", "schematic.genie-playboard-solenoids", "schematic.genie-playboard-illumination"
SWITCH_BOARD, INPUT_BOARD, DRIVER_BOARD = "schematic.gottlieb-control-board-switches", "schematic.gottlieb-control-board-inputs", "schematic.gottlieb-master-driver"
BOTTOM_BOARD, LIGHT_BOX, SOUND_BOARD = "schematic.system-1-bottom-board", "schematic.system-1-light-box", "schematic.system-1-multi-mode-sound-board"
CORPUS, SCRIPT, TABLE = "vpx-script.genie-corpus", "vpx-script.genie", "vpx-table.genie"
LIBRARY, CORE_LIBRARY = "vpm-library.gts1", "vpm-library.core"
RUNTIME = "runtime.genie.service-tests-and-gameplay"
IPDB, CARD, SECOND_CARD = "ipdb.997", "photo.genie.card-5-balls", "photo.genie.card-3-balls"
GLASS, LIT_GLASS, LIT_FRONT, GLASS_REVERSE = "photo.genie.backglass", "photo.genie.lit-backglass", "photo.genie.lit-front", "photo.genie.backglass-reverse"
ABOVE, SECOND, BACK = "photo.genie.bare-playfield", "photo.genie.second-bare-playfield", "photo.genie.bare-playfield-back"
WIRED, COMPLETE = "photo.genie.underside", "photo.genie.complete-underside"
TARGET_FACES, LIT, STAR_LAMPS = "photo.genie.seven-targets", "photo.genie.lit-playfield", "photo.genie.star-button-lamps"
BUMPER_BELOW, FLIPPER_UNIT, OUTHOLE_GUIDES = "photo.genie.pop-bumper-below", "photo.genie.flipper-and-kicking-rubber", "photo.genie.outhole-guides"
PAGES = {"picture": TABLE, "above": ABOVE, "second": SECOND, "back": BACK, "wired": WIRED, "complete": COMPLETE}
SWITCH, DIP, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.input.dip", "pinmame.output.solenoid", "pinmame.output.lamp"
CONTACT, ILLUMINATION, DIRECT, LEGEND = "physical.input.direct", "physical.output.gi", "physical.output.direct", "physical.output.direct-lamp"
NAMESPACES = {SWITCH: "switch", DIP: "dip", SOLENOID: "solenoid", LAMP: "lamp"}

# How far the table's own object may stand from the same part as measured. Targets are placed at their holes and flippers at their
# shafts, which the table sets off a little.
TABLE_LIMIT, PIVOT_LIMIT = 0.01, 0.035
# How far a drop target may stand from the line between the ends of its slot.
SLOT_LIMIT = 0.015
# How far a part may stand from its symbol in the factory's location drawing, which is not to scale everywhere.
DRAWING_LIMIT = 0.02

BANKS: dict[str, dict[str, Any]] = {
	"seven-target": {"switches": (30, 70, 31, 71, 60, 74, 61), "ends": ("seven-target bank opening, left end", "seven-target bank opening, right end")},
	"four-target": {"switches": (20, 21, 23, 24), "ends": ("four-target bank opening, left end", "four-target bank opening, right end")},
}
_YELLOW = "of the four yellow targets in the middle, counted from the left. 2,000 points, and either the next multiplier, if lamp 6 is lit, or 1,000 bonus."
_RED = "2,000 points and 1,000 bonus."
_WHITE = "2,000 points and 1,000 bonus, or 5,000 points and 3,000 bonus while lamp 12 is lit."
# address: (id, label, table object, note)
TARGETS: dict[int, tuple[str, str, str, str]] = {
	20: ("switch.yellow-drop-1", "Yellow Drop Target 1", "sw20", "First " + _YELLOW),
	21: ("switch.yellow-drop-2", "Yellow Drop Target 2", "sw21", "Second " + _YELLOW),
	23: ("switch.yellow-drop-3", "Yellow Drop Target 3", "sw23", "Third " + _YELLOW),
	24: ("switch.yellow-drop-4", "Yellow Drop Target 4", "sw24", "Fourth " + _YELLOW),
	30: ("switch.red-drop-1", "Red Drop Target 1", "sw30", "First of the seven targets from the left, red. " + _RED),
	31: ("switch.red-drop-3", "Red Drop Target 3", "sw31", "Third of the seven targets from the left, red. " + _RED),
	60: ("switch.red-drop-5", "Red Drop Target 5", "sw60", "Fifth of the seven targets from the left, red. " + _RED),
	61: ("switch.red-drop-7", "Red Drop Target 7", "sw61", "Seventh of the seven targets from the left, red. " + _RED),
	70: ("switch.white-drop-2", "White Drop Target 2", "sw70", "Second of the seven targets from the left, white. " + _WHITE),
	71: ("switch.white-drop-4", "White Drop Target 4", "sw71", "Fourth of the seven targets from the left, white. " + _WHITE),
	74: ("switch.white-drop-6", "White Drop Target 6", "sw74", "Sixth of the seven targets from the left, white. " + _WHITE + " The chart prints \"#5 White\"; the factory's switch sheet has \"#6 White\"."),
}
PASSIVE = [*(f"10-point contact hole {index}" for index in range(1, 8)), "seven-target bank, left notch", "seven-target bank, right notch", "four-target bank notch"]


def _lane(letter: str, lamps: str) -> str:
	return f"Wire rollovers in the {letter} lane at the top (1) and in the {letter} lane at the left side (2). 5,000 points and 1,000 bonus while lit (lamps {lamps}), which puts both lamps out; unlit 2,000 points with three balls a game or 500 with five, and 1,000 bonus."


_STANDUP = " Placed at the hole of the target in the playfield; the target's face stands at the front of it."
# address: (id, label, places, notes)
PLAYFIELD_SWITCHES: dict[int, tuple[str, str, list[str], str]] = {
	10: ("switch.a-rollovers", "A Rollovers (Two in Parallel)", ["lane 10A", "lane 10B"], _lane("A", "9 and 16")),
	11: ("switch.b-rollovers", "B Rollovers (Two in Parallel)", ["lane 11A", "lane 11B"], _lane("B", "10 and 15")),
	13: ("switch.c-rollovers", "C Rollovers (Two in Parallel)", ["lane 13A", "lane 13B"], _lane("C", "8 and 13")),
	14: ("switch.d-rollovers", "D Rollovers (Two in Parallel)", ["lane 14A", "lane 14B"], _lane("D", "7 and 14") + " The chart prints \"C\" here as well as at 13; the factory's switch sheet and the playfield have D."),
	33: ("switch.spinning-target", "Spinning Target", ["spinning target hole"], "One closure per turn, 100 points. While lamp 5 is lit each turn adds 1,000 bonus too. A stem goes from the target's axle down through a round hole at its right end to the leaf switch below. Placed at that hole; the target itself hangs left of it, above the middle of the lane. The factory's sheet gives the switch wire 866, the chart 366."),
	40: ("switch.special-target", "Special Target", ["lower right target hole"], "Round standup target at the right side, the front one of two. 500 points and 1,000 bonus, and the special while lamp 17 is lit." + _STANDUP),
	41: ("switch.kickout-hole", "Kickout Hole", ["kickout hole"], "Closed while the ball lies in the hole at the upper right. 10,000 points with three balls a game, 5,000 with five. While lamp 18 is lit the hole also counts out the bonus times the multiplier, and the bonus starts again at 1,000. Then solenoid 6 kicks the ball out. During a tilt the hole scores nothing but still kicks."),
	43: ("switch.bottom-pop-bumper", "Bottom Pop Bumper Scoring Contact", ["bottom bumper"], "2,000 points, whatever the number of balls. Turns lamp 6 over, like the other two bumpers. The bumper's coil is fired by another contact, not by the CPU."),
	44: ("switch.left-extra-ball-target", "Left Extra Ball Target", ["left target hole"], "Round standup target at the upper left. 500 points and 1,000 bonus. With lamp 11 lit it lights all eight A-B-C-D lamps again and gives an extra ball, unless this ball has given one already." + _STANDUP),
	50: ("switch.ten-point-contacts", "10-Point Contacts (Ten in Parallel)", PASSIVE, "Ten leaf contacts behind rubber, 10 points each. Seven stand in round holes of their own (1 to 7), two in the notches behind the seven targets (8, 9) and one in the notch behind the four targets (10). None of them fires anything; the kicking rubber has contacts of its own."),
	51: ("switch.right-extra-ball-target", "Right Extra Ball Target", ["upper right target hole"], "Round standup target at the right side, the rear one of two. 500 points and 1,000 bonus, and the extra ball while lamp 36 is lit." + _STANDUP),
	53: ("switch.top-buttons-and-bumpers", "Top Rollover Buttons and Top Pop Bumpers (Five in Parallel)", ["star button 1", "star button 2", "star button 3", "top left bumper", "top right bumper"], "Three star-shaped buttons one behind the other at the upper left, the rear one first (1 to 3), and the scoring contacts of the top left (4) and the top right (5) pop bumper. 2,000 points with three balls a game, 200 with five. Each hit turns lamp 6 over. The bumpers' coils are fired by other contacts, not by the CPU."),
	54: ("switch.3000-point-rollovers", "3,000-Point Rollovers (Two in Parallel)", ["lane 54A", "lane 54B"], "Wire rollovers in a lane at the left side (1) and in one at the right side (2). 3,000 points and no bonus."),
	63: ("switch.500-point-rollovers-center-target", "500-Point Rollovers and Center Target (Four in Parallel)", ["lane 63A", "lane 63B", "lane 63C", "centre target opening"], "Wire rollovers at the upper right (1), at the upper left (2) and in a lane at the right side (3), and the round standup target in the middle (4). 500 points and 1,000 bonus. The target is placed at its opening in the playfield."),
	64: ("switch.bottom-rollover-buttons", "Bottom Rollover Buttons (Two in Parallel)", ["star button 4", "star button 5"], "Star-shaped buttons at the left (1) and at the right (2) near the front. 500 points and 1,000 bonus, and they light the spinning target (lamp 5). The instruction cards give the rollover buttons 2,000 or 200 points; that holds for the three at the upper left only."),
	66: ("switch.outhole", "Outhole", ["outhole opening, left arm"], "Closed while the ball waits in the outhole. Not part of the matrix: the switch connects CPU connector A1J7 pin 1 to A1J7 pin 8, the ground line. It ends the ball in play. Placed at the left arm of the outhole opening, where the kicker's arm reaches the ball; the switch hangs below."),
	73: ("switch.outside-rollovers", "Outside Rollovers (Two in Parallel)", ["lane 73A", "lane 73B"], "Wire rollovers in the outermost lanes at the left (1) and at the right (2), marked 10,000 on the playfield. 10,000 points and no bonus. The chart and the factory's switch sheet print three. The manual's location drawing lists and shows two, and each of three photographed boards has two slots so marked."),
}
CABINET_SWITCHES: dict[int, tuple[str, str, str, str, str]] = {address: SYSTEM_1_CABINET_SWITCHES[address] for address in (0, 1, 2, 3, 76)} | {
	56: (*SYSTEM_1_CABINET_SWITCHES[56][:4], "Push button #25 on the CPU board. It sets the bookkeeping figure on display to zero, and the next press of the play/test button enters the zero, as the manual says. It is also the first step when a replay score is set anew. In a run a short press at step 0 changed nothing; longer presses and the other steps were not tried. No effect during play."),
	4: ("switch.tilt", "Tilt", "cabinet.tilt", "tilt panel in the cabinet, and under the playfield", "Two normally open contacts in parallel: the tilt panel in the cabinet, and a weighted contact under the playfield, where the placement is. The factory's switch sheet brings strobe 4 to them through a contact of the Q relay, so the line is dead between games. Option S12 decides whether a tilt loses the ball or the game."),
	82: ("switch.right-flipper-button", "Right Flipper Button", "cabinet.flipper.right.button", "cabinet right side", "Works the three right flippers directly, through connector A6J5 pin 5. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 45 and 46 from it while solenoid 17 is on."),
	84: ("switch.left-flipper-button", "Left Flipper Button", "cabinet.flipper.left.button", "cabinet left side", "Works the two left flippers directly, through connector A6J5 pin 4. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 47 and 48 from it while solenoid 17 is on."),
}
# Unwired cells at which the shared ROM code reacts nevertheless.
REACTING_CELLS = (12, 15, 22, 25, 32, 34, 35, 42, 52, 62, 72)

_LANES = " The two lamps of a letter go together: either lane of that letter puts both out. All eight are lit at the start of a ball and again when the left extra ball target is hit with lamp 11 lit."
LAMPS: dict[int, tuple[str, str, str]] = {
	4: ("lamp.shoot-again", "Same Player Shoots Again", "Lit from the award of an extra ball until the first score of that ball. The factory's illumination sheet feeds it straight from connector A6J4 pin 6, ahead of the T relay's contact, so a tilt does not cut it, unlike all the other playfield lamps. The sheet takes its output line on to connector A6J5 pin 7 as well. The manual's light box sheet draws a Shoot Again light there, a #455 bulb; no photograph of the backglass shows a legend for it."),
	5: ("lamp.spinning-target", "Spinning Target Adds Bonus When Lit", "Insert ADD BONUS in front of the spinning target. Lit by either of the two front rollover buttons. Put out by a 10-point contact, a pop bumper or top button, a 500-point rollover, the special target, either extra ball target and, as tried, the A rollover. It stays lit when the target turns, at the 3,000-point and the outside rollovers and at the front buttons."),
	6: ("lamp.advance-multiplier", "Advance Multiplier When Lit", "Insert WHEN LIT at the four yellow targets. Every hit of a pop bumper or a top rollover button turns it over. While it is lit, the next yellow target raises the multiplier instead of the bonus and puts it out. It no longer comes on at 5X."),
	7: ("lamp.left-d-rollover", "Left D Rollover When Lit", "Green insert of the D lane at the left side; the chart prints Bottom \"D\" Rollover." + _LANES),
	8: ("lamp.left-c-rollover", "Left C Rollover When Lit", "Green insert of the C lane at the left side; the chart prints Bottom \"C\" Rollover." + _LANES),
	9: ("lamp.left-a-rollover", "Left A Rollover When Lit", "Green insert of the A lane at the left side; the chart prints Bottom \"A\" Rollover." + _LANES),
	10: ("lamp.left-b-rollover", "Left B Rollover When Lit", "Green insert of the B lane at the left side; the chart prints Bottom \"B\" Rollover." + _LANES),
	11: ("lamp.left-extra-ball", "Left Extra Ball When Lit", "Lit when the last of A, B, C and D has been made. Goes out when the left extra ball target is hit or the ball is over."),
	12: ("lamp.white-targets-5000", "White Targets 5,000 and 3 Bonus When Lit", "Insert whose three arrows point at the white targets. Lit when either the red or the white set of the seven-target bank is complete, until the ball is over."),
	13: ("lamp.top-c-rollover", "Top C Rollover When Lit", "Green insert of the top C lane." + _LANES),
	14: ("lamp.top-d-rollover", "Top D Rollover When Lit", "Green insert of the top D lane." + _LANES),
	15: ("lamp.top-b-rollover", "Top B Rollover When Lit", "Green insert of the top B lane." + _LANES),
	16: ("lamp.top-a-rollover", "Top A Rollover When Lit", "Green insert of the top A lane." + _LANES),
	17: ("lamp.special", "Special When Lit", "Insert before the special target. Lit when the four red targets have been dropped. Goes out when the special has been collected or the ball is over, and during a tilt; there is one special a ball."),
	18: ("lamp.score-bonus", "Score Bonus When Lit", "Insert at the kickout hole. Comes on when the bonus reaches 20,000, together with lamp 33. The hole then counts out the bonus and puts it out."),
	19: ("lamp.bonus-5x", "5X Bonus", "The highest multiplier. Shows the multiplier until the ball is over."),
	20: ("lamp.bonus-4x", "4X Bonus", "Fourth step of the multiplier."),
	21: ("lamp.bonus-2x", "2X Bonus", "Second step of the multiplier. Lamp 21 is 2X and lamp 20 is 4X; the numbers do not follow the steps."),
	22: ("lamp.bonus-3x", "3X Bonus", "Third step of the multiplier."),
}
for _step in range(1, 11):
	LAMPS[22 + _step] = (f"lamp.bonus-{_step}000", f"{_step},000 Bonus", "Insert of the bonus column." + (" Every ball starts with this one lit." if _step == 1 else "") + (" Stays on with one of 23 to 31 up to 19,000." if _step == 10 else " One of 23 to 31 shows the thousands; 32 (10,000) or 33 (20,000) is added to it."))
LAMPS[33] = ("lamp.bonus-20000", "20,000 Bonus", "Insert beside the 10,000 one. With one of 23 to 31 it shows a bonus up to 29,000, the most there is. Reaching it also lights lamp 18.")
LAMPS[36] = ("lamp.right-extra-ball", "Right Extra Ball When Lit", "Insert before the right extra ball target. Lit when the three white targets have been dropped, unless this ball has given its extra ball already. Goes out when collected or when the ball is over.")
# Lamp outputs without a load that the ROM uses in play.
FLAG_LAMPS: dict[int, tuple[str, str, str]] = {
	37: ("signal.multiplier-1x", "Multiplier 1X Flag", "On while the multiplier is 1X; lamps 21, 22, 20 and 19 take over from 2X."),
	**{37 + index: (f"signal.red-target-count-{index}", f"Red Target Count Flag {index}", "One of four outputs, one of which comes on with each red target that drops, in the order of the drops. They go out when the bank is raised.") for index in range(1, 5)},
	**{41 + index: (f"signal.white-target-count-{index}", f"White Target Count Flag {index}", "One of three outputs, one of which comes on with each white target that drops, in the order of the drops. They go out when the bank is raised.") for index in range(1, 4)},
}

_SERVED = " Also fires whenever a ball is served."
# address: (id, label, places, notes)
SOLENOIDS: dict[int, tuple[str, str, list[str], str]] = {
	1: ("coil.outhole", "Outhole Kicker", ["outhole opening, left arm"], "Kicks the ball from the outhole into the shooter lane at the right, at the start of a game and after each ball that is followed by another. Pulsed again and again until the outhole switch opens. Placed at the left arm of the opening, where its arm meets the ball; the coil itself hangs on a bracket in front of the playfield."),
	2: ("coil.knocker", "Knocker", [], "Sounds for a replay and three times for a slam. In the lower cabinet."),
	3: ("signal.sound-10", "Sound Command 10 Points", [], "First of the three score lines of the multi-mode sound board."),
	4: ("signal.sound-100", "Sound Command 100 Points", [], "Second of the three score lines of the multi-mode sound board."),
	5: ("signal.sound-1000", "Sound Command 1,000 Points", [], "Third of the three score lines of the multi-mode sound board."),
	6: ("coil.kickout-hole", "Kickout Hole", ["kickout hole"], "Kicks the ball out of the hole at the upper right, toward the front. The ROM fires it after the hole has scored, during a tilt too, and also once whenever a ball comes home and whenever one is served, with the hole empty. Placed at the hole; coil and arm are below."),
	7: ("coil.yellow-bank-reset", "Four-Target Bank Reset (Yellow)", ["four-target bank opening, right end"], "Raises the four yellow targets when the last of them has dropped." + _SERVED + " Placed at the right end of the bank's slot, beside which the coil hangs; a plate lifts all four. Shares its fuse with solenoid 8."),
	8: ("coil.red-white-bank-reset", "Seven-Target Bank Reset (Red and White)", ["seven-target bank opening, left end", "seven-target bank opening, right end"], "Raises all seven targets when either the four red or the three white ones are down." + _SERVED + " Two coils in parallel on one output, one at each end of the plate. Placed at the ends of the bank's slot, beside which they hang. Shares its fuse with solenoid 7."),
}
RELAYS: dict[int, tuple[str, str, str]] = {
	1: ("relay.game-over-q", "Game Over Relay (Q)", "Under the rear of the playfield. Comes on when the outhole switch opens for the first ball, or soon after the start if the outhole is empty, and stays on to the end of the game. Also on in bookkeeping, and with T for some 0.25 s at power-up. Its contacts feed the flippers, the bumpers and the kicking rubber, connect the tilt contacts, and light Ball in Play instead of Game Over and the match legend. The sound board reads this output too."),
	2: ("relay.tilt-t", "Tilt Relay (T)", "Under the rear of the playfield. Pulls in on a tilt. If the tilt costs the ball (S12 on), it lets go when that ball has been kicked out of the outhole, just before the banks are raised. If it costs the game (S12 off), it drops together with the Q relay after a few hundredths of a second. Its contacts cut the supply of the flippers, the bumpers and the kicking rubber, of the controlled playfield lamps except Same Player Shoots Again (4), and of the playfield's general illumination, and light the Tilt legend. The outhole kicker, the kickout hole, the two bank resets, the knocker and both relays stay powered. The sound board reads this output too."),
}
DISPLAYS = [("ball" if index == 4 else slug, *rest) for index, (slug, *rest) in enumerate(COUNT_DOWN_DISPLAYS)]
# PinMAME number: (id, label, shafts from front to rear, the pair's other number)
FLIPPERS = {
	46: ("coil.right-flippers", "Right Flippers", ["lower right flipper shaft", "right middle flipper shaft", "upper right flipper shaft"], 45),
	48: ("coil.left-flippers", "Left Flippers", ["lower left flipper shaft", "upper left flipper shaft"], 47),
}
# The lamps of the general illumination that do not stand in a round hole of their own.
OTHER_LIGHTS = {
	**{f"star-button-{index}": (f"star button {index}", (STAR_LAMPS, LIT)) for index in range(1, 6)},
	"special-target": ("lower right target hole", (WIRED, COMPLETE)), "right-extra-ball-target": ("upper right target hole", (WIRED, COMPLETE)),
	"kickout-hole": ("kickout hole", (LAMP_SHEET, LIT)),
	"bottom-pop-bumper": ("bottom bumper", (LAMP_SHEET, LIT)), "top-left-pop-bumper": ("top left bumper", (LAMP_SHEET, LIT)), "top-right-pop-bumper": ("top right bumper", (LAMP_SHEET, LIT)),
}
ROUND_LIGHTS = 25
# The table object that stands for a measured part, compared with it so that no number can change places.
TABLE_OBJECTS = {
	**{f"insert L{address}": "L4p" if address == 4 else f"L{address}" for address in LAMPS},
	**{name: "SW" + name.removeprefix("lane ") for entry in PLAYFIELD_SWITCHES.values() for name in entry[2] if name.startswith("lane ")},
	"star button 1": "SW53a", "star button 2": "SW53b", "star button 3": "SW53c", "star button 4": "SW64A", "star button 5": "SW64B",
	"bottom bumper": "Bumper1", "top right bumper": "Bumper2", "top left bumper": "Bumper3", "kickout hole": "TopHole", "centre target opening": "sw63",
}
OFFSET_OBJECTS = {
	"left target hole": "sw44", "upper right target hole": "sw51", "lower right target hole": "sw40", "spinning target hole": "SW33",
	"lower left flipper shaft": "LeftFlipper", "upper left flipper shaft": "LeftFlipper1", "lower right flipper shaft": "RightFlipper", "right middle flipper shaft": "RightFlipper1", "upper right flipper shaft": "RightFlipper2",
}
GAME_OPTIONS = OPTIONS | {
	9: ("Balls per Game", "On: 3 balls. Off: 5 balls. With 5 balls an unlit A-B-C-D rollover scores 500 instead of 2,000, the top pop bumpers and buttons 200 instead of 2,000, the kickout hole 5,000 instead of 10,000 and a completed red or white set 5,000 instead of 10,000."),
	11: ("Award Mode", "On: the special gives a replay. Off: it gives an extra ball."),
	20: ("Scoring Sounds", "On: the ROM sends the score commands to the sound board."),
}
COLOURS = dict(enumerate(("Blk", "Brn", "Red", "Orn", "Yel", "Grn", "Blu", "Pur", "Slt", "Wht")))


def wire(code: str) -> str:
	"""A wire by the factory's three-digit number, with its colours."""
	require(bool(re.fullmatch(r"\d{2,3}", code)), f"no wire number: {code}")
	digits = code.zfill(3)
	return f"{'-'.join(COLOURS[int(digit)] for digit in digits)} ({digits})"


def dead_id(group: str, address: int) -> str:
	return f"{NAMESPACES[group]}.unused-{str(address).replace('-', 'minus-')}"


def device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, printed: str | None = None, **physical: Any) -> dict[str, Any]:
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(group, address, printed),
		"availability": availability, "physical": {**physical, "notes": notes}, "provenance": provenance(*refs)}


def along(point: Any, first: Any, last: Any) -> tuple[float, float]:
	"""Where a point falls between two others, 0 to 1, and its distance from the line."""
	dx, dy = last[0] - first[0], last[1] - first[1]
	square = dx * dx + dy * dy
	return ((point[0] - first[0]) * dx + (point[1] - first[1]) * dy) / square, abs((point[0] - first[0]) * dy - (point[1] - first[1]) * dx) / square ** 0.5


class Geometry:
	"""Everything measured once per build."""

	def __init__(self, root: Path) -> None:
		self.objects = {name: tuple(point) for name, point in load_json(root / OBJECTS_PATH)["objects"].items()}
		self.register = playfield_register.evaluate(load_json(root / REGISTER_PATH), {})
		upper = {name: (row["x"], row["y"]) for name, row in self.register["positions"].items()}
		self.below = playfield_register.evaluate(load_json(root / BELOW_PATH), upper)
		self.rows = {**self.register["positions"], **self.below["positions"]}
		for name, row in self.rows.items():
			require(row["enclosed"] or "extrapolation" in row, f"{name} lies outside the controls of its photographs")
		self.table: dict[str, float] = {}
		for names, limit in ((TABLE_OBJECTS, TABLE_LIMIT), (OFFSET_OBJECTS, PIVOT_LIMIT)):
			for name, item in names.items():
				offset = playfield_register.distance((self.rows[name]["x"], self.rows[name]["y"]), self.objects[item])
				require(offset <= limit, f"{name}: the table's {item} stands {offset:.4f} away")
				self.table[name] = round(offset, 4)
		for bank, entry in BANKS.items():
			first, last = ((self.rows[name]["x"], self.rows[name]["y"]) for name in entry["ends"])
			places = [along(self.objects[TARGETS[address][2]], first, last) for address in entry["switches"]]
			require([place for place, _ in places] == sorted(place for place, _ in places) and all(0 < place < 1 for place, _ in places), f"the {bank} bank is not in order inside its slot")
			for address, (_, offset) in zip(entry["switches"], places):
				require(offset <= SLOT_LIMIT, f"{TARGETS[address][1]}: {offset:.4f} from its slot")
				self.table[TARGETS[address][2]] = round(offset, 4)
		inserts = {int(name.removeprefix("insert L")) for name in self.rows if name.startswith("insert L")}
		require(inserts == set(LAMPS), f"inserts without an output or outputs without an insert: {sorted(inserts ^ set(LAMPS))}")
		require({name for name in self.rows if name.startswith("light hole ")} == {f"light hole {index}" for index in range(1, ROUND_LIGHTS + 1)}, "round holes of the general illumination")

	def point(self, name: str) -> tuple[list[float], list[str]]:
		"""The published position of a part and the pictures it rests on."""
		if name in self.rows:
			row = self.rows[name]
			return [row["x"], row["y"]], [PAGES[row["page"]], *(PAGES[check["page"]] for check in row["checks"])]
		# A drop target: the table's object, held by the ends of its slot.
		bank = next(entry for entry in BANKS.values() if name in {TARGETS[address][2] for address in entry["switches"]})
		return list(self.objects[name]), [TABLE, *self.point(bank["ends"][0])[1]]


def located(identifier: str, role: str, names: list[str], geometry: Geometry, *more: str) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, 1):
		(x, y), refs = geometry.point(name)
		placements.append({"id": f"{identifier}.{role}" + (f"-{index}" if len(names) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, *more)})
	return {"status": "validated", "placements": placements}


def lights() -> dict[str, tuple[str, tuple[str, ...]]]:
	"""The playfield's general illumination: placement suffix -> the measured part and the sources for a lamp there."""
	return {f"hole-{index}": (f"light hole {index}", (WIRED, COMPLETE)) for index in range(1, ROUND_LIGHTS + 1)} | OTHER_LIGHTS


def tables(root: Path, heading: str, excerpt: Path) -> list[list[dict[str, str]]]:
	"""Each table of one section of a transcription, as a dictionary per row."""
	section = (root / excerpt).read_text(encoding="utf-8").split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
	found = []
	for block in re.findall(r"(?:^\|.*\n)+", section, re.M):
		rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in block.splitlines()]
		found.append([dict(zip(rows[0], row, strict=True)) for row in rows[2:]])
	return found


def number(text: str) -> str:
	"""The wire number in "Brn-Blk-Blk (100)"."""
	return re.search(r"\((\d{3})\)", text).group(1)


def switch_wiring(root: Path) -> dict[int, dict[str, Any]]:
	"""The chart's matrix, which has to agree with Genie's own switch sheet and the drawing of the control board."""
	returns, strobes, printed = tables(root, "Switch Matrix", CHART_EXCERPT)
	lines = {row["Return header"].lower(): (row["Connector"], number(row["Wire"])) for row in returns} | {row["Strobe header"].lower(): (row["Connector(s)"], number(row["Wire"])) for row in strobes}
	cells = {int(row["Printed switch"][3:]): row for row in printed}
	require(len(lines) == 13 and len(cells) == 40, "switch matrix lines")
	board = {("strobe " if row["Line"][0] == "S" else "return ") + row["Line"][1:]: {f"A1{connector}-{row[connector]}" for connector in ("J6", "J7") if row[connector] != "-"} for row in chart_table(root, "Control board, switch matrix", FACTORY_EXCERPT)}
	own_lines, own_cells = tables(root, "Genie switch matrix, C-19273", FACTORY_EXCERPT)
	require({row["Line"] for row in own_lines} == set(lines), "lines of Genie's switch sheet")
	for row in own_lines:
		pins, colour = lines[row["Line"]]
		chart_pins, own_pins = (set(re.findall(r"A1J\d-\d+", text)) for text in (pins, row["Pin"]))
		# The chart leaves the second pin of strobe 4 blank.
		require(board[row["Line"]] - ({"A1J6-7"} if row["Line"] == "strobe 4" else set()) == chart_pins, f"{row['Line']} differs from the control board drawing")
		# The sheet draws return 0 at A1J6-6, which is strobe 3.
		require(own_pins == ({"A1J7-12", "A1J6-6"} if row["Line"] == "return 0" else chart_pins) and row["Wire"] == colour, f"{row['Line']} differs from Genie's switch sheet")
	own = {10 * int(row["Return"]) + int(row["Strobe"]): row for row in own_cells}
	fitted = {address for address, row in cells.items() if row["Description"] != "Not Used"}
	require(fitted == set(own) | {4} == set(TARGETS) | set(PLAYFIELD_SWITCHES) - {66} | {0, 1, 2, 3, 4}, "fitted switches")
	differing = {address for address, row in own.items() if row["Cell wire"] != number(cells[address]["Cell wire"])}
	require(differing == {33}, f"switch wires that differ between the chart and Genie's sheet: {sorted(differing)}")
	result: dict[int, dict[str, Any]] = {}
	for address, row in cells.items():
		strobe, line = lines[f"strobe {address % 10}"], lines[f"return {address // 10}"]
		# The coin door and the cabinet front hang on A1J6, the playfield on A1J7.
		connector = "A1J6" if address < 4 else "A1J7"
		drive, back = (re.search(connector + r"-\d+", pins).group() for pins in (strobe[0], line[0]))
		if address == 4:
			back = "A1J6-3 and A1J7-12"
		result[address] = {"printed": own.get(address, {}).get("Printed description") or row["Description"], "own": own.get(address, {}).get("Cell wire"),
			"wiring": {"board": "A1 CPU board", "drive_connection": drive, "drive_wire": wire(strobe[1]), "return_connection": back, "return_wire": wire(line[1])}}
	return result


def output_wiring(root: Path) -> dict[str, dict[str, Any]]:
	"""Driver wiring by printed code, L01-L36 and Sol. 1-8, from the chart.

	It has to agree with the factory's drawing of the driver board and with Genie's own sheets for the coils and the lamps.
	"""
	rows = {row["code"].replace("Solenoid", "Sol."): row for row in chart_table(root, "Lamps and solenoids", CHART_EXCERPT) if row["code"] != "[blank]"}
	drawn = chart_table(root, "Master driver board", FACTORY_EXCERPT)
	require(len(drawn) == 44 == len(rows), f"master driver drawing: {len(drawn)} outputs")
	for output in drawn:
		code = DRAWN_OUTPUTS.get(output["Output"], f"L{output['Output'][1:]:>02}").replace("Solenoid", "Sol.")
		transistor = output["Transistor"] if " - " in output["Transistor"] else f"Q{int(output['Transistor'][1:]):02}"
		require((rows[code]["transistor"], rows[code]["transistor type"], rows[code]["connector"]) == (transistor, output["Type"], output["Pin"]), f"{code} differs from the driver board drawing")
	pins = {f"A3{row['connector']}": code for code, row in rows.items()}
	(own_lamps,), (own_coils,) = tables(root, "Genie playboard illumination, C-19272", FACTORY_EXCERPT), tables(root, "Genie playboard solenoids, C-19271", FACTORY_EXCERPT)
	named = {row["Lamp"]: row for row in own_lamps if row["Lamp"] != "[blank]"}
	require({f"L{address}" for address in LAMPS} == set(named), "lamps of Genie's illumination sheet")
	for lamp, row in named.items():
		code = f"L{int(lamp[1:]):02}"
		require(pins[row["Pin"]] == code and row["Wire"] == rows[code]["wire code"], f"{code} differs from Genie's illumination sheet")
	require({pins[row["Pin"]] for row in own_lamps if row["Lamp"] == "[blank]"} == {"L34", "L35"}, "unused lamp outputs of Genie's sheet")
	coils = {row["[blank]"]: row for row in chart_table(root, "Solenoids", CHART_EXCERPT) if row["[blank]"] != "[blank]"}
	require(set(coils) == {"L01", "L02", *(f"Sol. {index}" for index in range(1, 9))}, "controlled coils of the chart")
	controlled = {pins[row["Driven from"]]: row for row in own_coils if row["Driven from"] in pins}
	require(set(controlled) == {"L01", "L02", "Sol. 1", "Sol. 6", "Sol. 7", "Sol. 8"}, "controlled coils of Genie's sheet")
	for code, row in controlled.items():
		require(row["Wire"] == rows[code]["wire code"] and row["Supply"].startswith("277") and row["Coil number"] == coils[code]["Coil Type"].removesuffix(" (2)"), f"{code} differs from Genie's solenoid sheet")
	result: dict[str, dict[str, Any]] = {}
	for code, row in rows.items():
		coil = coils.get(code)
		require(wire(row["wire code"]) == f"{row['wire color']} ({row['wire code']})", f"{code}: wire number and colours disagree")
		wiring = {"board": "A3 driver board", "driver_transistor": f"{row['transistor']} ({row['transistor type']})", "control_connection": f"A3{row['connector']}", "control_wire": wire(row["wire code"])}
		part = None
		if coil:
			require((coil["Connector"], number(coil["Coil Wire Color"]), coil["Driver Transistor"], coil["Transistor Type"]) == (f"A3{row['connector']}", row["wire code"], row["transistor"], row["transistor type"]), f"{code}: the chart's tables disagree")
			if coil["Coil Type"] != "Sound Board":
				wiring["power_connection"], wiring["power_wire"] = "A6J5-9" if code in controlled else "bottom board", wire("277") + (", behind the fuse " + wire("188") if code in ("Sol. 7", "Sol. 8") else "")
				part = coil["Coil Type"].removesuffix(" (2)")
		result[code] = {"printed": row["description"], "wiring": wiring, "part": part}
	return result


def build_inputs(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
	chart = switch_wiring(root)
	inputs = []

	def finish(entry: dict[str, Any], spatial: dict[str, Any]) -> None:
		address = entry["binding"]["device"]
		if address in chart:
			entry["wiring"] = chart[address]["wiring"]
			if chart[address]["own"]:
				entry["physical"]["notes"] += f" Factory sheet: {chart[address]['printed']}, the switch's own wire {wire(chart[address]['own'])}."
		entry["spatial"] = spatial
		inputs.append(entry)

	for address in [*range(-8, 0), *(10 * line + strobe for line in range(8) for strobe in range(8)), *range(81, 89)]:
		printed = f"SW.{address:02}" if address in chart else None
		if address in TARGETS:
			identifier, label, name, notes = TARGETS[address]
			entry = device(identifier, label, "switch", SWITCH, address, "used", (CHART, SWITCH_SHEET, RUNTIME, SCRIPT, CORPUS, CORE, *((TARGET_FACES,) if address >= 30 else ())), notes + " Closes when the target drops and stays closed until the reset coil has raised it.", printed)
			if address in (61, 74):
				entry["physical"]["notes"] += " In the retained table the hit handlers of 61 and 74 are swapped; this record follows the factory's sheet and the order of the table's own target array."
			entry["normally_closed"] = False
			finish(entry, located(identifier, "sensor", [name], geometry))
		elif address in PLAYFIELD_SWITCHES:
			identifier, label, names, notes = PLAYFIELD_SWITCHES[address]
			more = {33: (WIRED,), 41: (WIRED, COMPLETE), 43: (BUMPER_BELOW, GUIDE), 50: (WIRED,), 53: (BUMPER_BELOW, GUIDE)}.get(address, ())
			refs = (CORE, INPUT_BOARD, SWITCH_SHEET, GUIDE, RUNTIME, SCRIPT, CORPUS, OUTHOLE_GUIDES) if address == 66 else (CHART, SWITCH_SHEET, RUNTIME, SCRIPT, CORPUS, CORE, *more, *((CARD,) if address == 64 else ()))
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **({"quantity": len(names)} if len(names) > 1 else {}))
			entry["normally_closed"] = False
			if address == 66:
				entry["wiring"] = {"board": "A1 CPU board", "drive_connection": "A1J7-1", "drive_wire": wire("833"), "return_connection": "A1J7-8", "return_wire": "54, the ground line"}
			finish(entry, located(identifier, "sensor", names, geometry, *((OUTHOLE_GUIDES,) if address == 66 else ())))
		elif address in CABINET_SWITCHES:
			identifier, label, role, location, notes = CABINET_SWITCHES[address]
			refs = {4: (CHART, SWITCH_SHEET, CORE, SWITCH_BOARD, LIBRARY, GUIDE, RUNTIME, WIRED, COMPLETE), 56: (MANUAL, CORE, GAME, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME), 76: (MANUAL, CORE, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME),
				82: (CORE, COMMON, LIBRARY, CHART, COIL_SHEET, SCRIPT, RUNTIME), 84: (CORE, COMMON, LIBRARY, CHART, COIL_SHEET, SCRIPT, RUNTIME)}.get(address, (CHART, SWITCH_SHEET, CORE, LIBRARY, GUIDE, RUNTIME))
			physical: dict[str, Any] = {"location": location, "switch_type": "tilt" if address in (4, 76) else "button" if address in (0, 3, 56, 82, 84) else "other"}
			if address in (4, 76):
				physical["quantity"] = 2
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **physical)
			entry["normally_closed"] = address == 76
			entry["roles"] = [role]
			if address == 76:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J6-2", "return_component": "direct input, held to ground"}
			finish(entry, located(identifier, "sensor", ["weighted tilt switch"], geometry) if address == 4 else not_applicable("cabinet_or_service", *refs))
		elif address == -1:
			refs = (CORE, SOUND_CORE, SOUND_BOARD)
			entry = device("switch.sound-board-test", "Sound Board Test Button", "switch", SWITCH, address, "used", refs, "Push button S3 TEST on the multi-mode sound board. PinMAME passes this address to the sound board as its diagnostic line, which interrupts the board's processor (NMI). The board then plays all its tunes and its sounds or tones in turn. The game ROM does not see it. Not tried in a run.", location="sound board, lower cabinet", switch_type="button")
			entry["normally_closed"] = False
			entry["roles"] = ["service.sound-test"]
			finish(entry, not_applicable("cabinet_or_service", *refs))
		else:
			if address in chart:
				label, notes, refs = f"Unfitted Matrix Position {address:02}", "The chart prints \"Not Used\" and the factory's switch sheet draws the position without a switch.", (CHART, SWITCH_SHEET, CORE, RUNTIME)
			elif address >= 0 and address % 10 == 5:
				label, notes, refs = f"Unfitted Strobe 5 Position {address:02}", "The CPU reads strobe 5, but the factory drawing of the CPU board marks it Not Used, and neither the chart nor Genie's switch sheet has such a row.", (SWITCH_BOARD, SWITCH_SHEET, GUIDE, CHART, CORE, RUNTIME)
			elif address == 46:
				label, notes, refs = "Unfitted Direct Input 46", "The driver reads this position with the outhole, slam and bookkeeping-reset inputs. It is input IN-9 of the CPU board's U3, which the factory drawing leaves unconnected.", (INPUT_BOARD, CORE, RUNTIME)
			elif address >= 81:
				label, notes, refs = f"Unused Flipper-Column Position {address}", "Position of PinMAME's flipper column that System 1 does not use. The VPinMAME library names 81 and 83 for tables that press the upper flippers separately; this machine has one button per side.", (COMMON, CORE, LIBRARY)
			elif address < 0:
				label, notes, refs = f"Unread Emulator Column Position {address}", "The System 1 driver never reads this position for the CPU.", (CORE, PROFILE)
			else:
				label, notes, refs = f"Unread Matrix Position {address:02}", "The CPU scans strobes 0-5 only, so the ROM cannot read this position.", (CORE, PROFILE)
			if address in REACTING_CELLS:
				notes += " The shared ROM code still reacts to a closure written here; a recreation must leave it open."
			kind = "switch" if address in chart else "virtual"
			finish(device(dead_id(SWITCH, address), label, kind, SWITCH, address, "unused", refs, notes, printed), not_applicable("unused" if kind == "switch" else "virtual", *refs))
	for address in range(1, 33):
		refs: tuple[str, ...] = (CORE, INPUT_BOARD, GUIDE, RUNTIME)
		used, location, identifier = True, "CPU board", f"dip.cpu-{address}"
		printed = f"S{PRINTED_DIP[address]}" if address <= 24 else None
		option = PRINTED_DIP.get(address, 0)
		if address > 24:
			location, identifier, refs = "sound board", f"dip.sound-{address}", (MANUAL, CORE, SOUND_CORE, SOUND_BOARD, SCRIPT, CORPUS)
			used = address in (29, 32)
			label, meaning = {
				29: ("Sound Board S2 Attract Mode Tune", "Value 1: a tune plays every six minutes while no game runs. Value 0: none. The value is the level at PB4 of the sound board, which PinMAME passes on as it stands. The switch on the board closes that line to ground, so the manual has it the other way round: S2 off plays the tune, S2 on does not."),
				32: ("Sound Board S1 Sound or Tones", "Value 1: the scoring switches make sounds. Value 0: plain tones. The value is the level at PB7 of the sound board, which PinMAME passes on as it stands. The switch on the board closes that line to ground, so the manual has it the other way round: S1 off is sounds, S1 on is tones. The option dialogs of both tables name the two values in reverse."),
			}.get(address, (f"Unfitted Option Address {address}", "Lies in the bank PinMAME uses for the two switches of the sound board, but the driver masks it out and no switch belongs to it."))
			printed = {29: "S2", 32: "S1"}.get(address)
		elif option <= 8:
			chute, weight = (1, 1 << (option - 1)) if option < 5 else (2, 1 << (option - 5))
			label, meaning = f"S{option} Coin Chute {chute} Price, Value {weight}", f"The four switches of chute {chute} add up to a price setting 0-15; the knowledge note lists the credits per coin for each." + (" Without effect while S19 is on." if chute == 2 else "")
		elif option in GAME_OPTIONS:
			label, meaning = f"S{option} {GAME_OPTIONS[option][0]}", GAME_OPTIONS[option][1]
			if option == 9:
				refs += (CARD, SECOND_CARD)
		else:
			label, meaning, refs, used = f"S{option} Unassigned Option Switch", "Fitted on the CPU board but without a function in System 1 games. Turning it changed nothing in a game.", (CORE, GUIDE, RUNTIME), False
		entry = device(identifier, label, "dip_switch", DIP, address, "used" if used else "unused", refs, meaning, printed, location=location, switch_type="dip")
		entry["spatial"] = not_applicable("dip_switch", *refs)
		inputs.append(entry)
	return inputs + hard_wired_contacts(geometry)


def hard_wired_contacts(geometry: Geometry) -> list[dict[str, Any]]:
	"""The contacts that switch the bumpers, the kicking rubber and the flipper windings without the CPU."""
	own = " A 24 V contact in the coil's own circuit. The CPU does not read it and PinMAME has no address for it; the binding is this record's own."
	bumper = "Closes when the ball presses the bumper's skirt and fires the coil, if the T and Q relays supply it. Another stack of contacts at the same bumper, on switch {}, is worked by the moving coil and scores. Placed at the bumper's axis, beside which both stacks sit."
	top = "Normally open. Closed by the {0} flipper when it moves, it feeds the coil of the top {1} flipper, which the button does not reach directly. Placed at the shaft of the {0} flipper{2}."
	stroke = "One at each of the {} flippers. Normally closed: it bridges the 40 ohm winding, so the coil pulls with the 2.8 ohm winding alone. The crank opens it at the end of the stroke, which puts both windings in series to hold. Nothing reports it; a recreation needs it only as a description. Placed at the flippers' shafts, the front one first."
	left, right = FLIPPERS[48][2], FLIPPERS[46][2]
	contacts = (
		("switch.kicking-rubber", "Kicking Rubber Firing Contacts (Two in Parallel)", "Two leaf contacts behind the kicking rubber at the lower left, one at each side of its arm. Either fires the coil, if the T and Q relays supply it. It does not score: no contact of the kicking rubber lies in the switch matrix.", ["kicking rubber contact hole, rear", "kicking rubber contact hole, front"], False),
		("switch.top-left-pop-bumper-firing", "Top Left Pop Bumper Firing Contact", bumper.format(53), ["top left bumper"], False),
		("switch.top-right-pop-bumper-firing", "Top Right Pop Bumper Firing Contact", bumper.format(53), ["top right bumper"], False),
		("switch.bottom-pop-bumper-firing", "Bottom Pop Bumper Firing Contact", bumper.format(43), ["bottom bumper"], False),
		("switch.top-left-flipper-feed", "Top Left Flipper Contact on the Bottom Left Flipper", top.format("bottom left", "left", ""), left[:1], False),
		("switch.top-right-flipper-feed", "Top Right Flipper Contact on the Bottom Right Flipper", top.format("bottom right", "right", ", the front one of the two that the factory calls bottom right: the unit there has the second stack of contacts"), right[:1], False),
		("switch.left-flippers-end-of-stroke", "Left Flippers End-of-Stroke Contacts", stroke.format("two left"), left, True),
		("switch.right-flippers-end-of-stroke", "Right Flippers End-of-Stroke Contacts", stroke.format("three right"), right, True),
	)
	inputs = []
	for index, (identifier, label, notes, names, closed) in enumerate(contacts, 1):
		refs = (COIL_SHEET, GUIDE, *((BUMPER_BELOW,) if 2 <= index <= 4 else (WIRED, COMPLETE)), *((FLIPPER_UNIT,) if index > 4 else ()))
		entry = device(identifier, label, "switch", CONTACT, index, "used", refs, notes + own, switch_type="leaf", quantity=len(names))
		entry["normally_closed"] = closed
		entry["spatial"] = located(identifier, "sensor", names, geometry)
		inputs.append(entry)
	return inputs


def build_outputs(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
	chart = output_wiring(root)
	outputs = []

	def add(entry: dict[str, Any], code: str | None, spatial: dict[str, Any]) -> None:
		if code:
			entry["wiring"] = chart[code]["wiring"]
			if chart[code]["part"]:
				entry["physical"]["part_number"] = chart[code]["part"]
		entry["spatial"] = spatial
		outputs.append(entry)

	for address in range(1, 49):
		if address in SOLENOIDS:
			identifier, label, names, notes = SOLENOIDS[address]
			code = f"Sol. {address}"
			if address in (3, 4, 5):
				refs = (CHART, DRIVER_BOARD, SOUND_BOARD, RUNTIME, CORE, GUIDE)
				entry = device(identifier, label, "control_signal", SOLENOID, address, "used", refs, notes + " The chart and the driver board drawing call it a chime, which older System 1 games have here. Genie has no chimes: the board turns the three lines, together with the game over and the tilt line, into sounds. The ROM pulses it when this digit of a score moves, and in its tunes.", code, location="sound board, lower cabinet")
				entry["roles"] = ["internal.sound-command"]
				add(entry, code, not_applicable("internal_nonvisual", CHART, SOUND_BOARD))
				continue
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORPUS, CORE, GUIDE, *((COIL_SHEET,) if names else ()), *((WIRED, COMPLETE) if address in (6, 7, 8) else ()), *((OUTHOLE_GUIDES,) if address == 1 else ()))
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, notes, code, **({"quantity": len(names)} if names else {}))
			if names:
				spatial = located(identifier, "effect", names, geometry, *((OUTHOLE_GUIDES,) if address == 1 else (WIRED, COMPLETE)))
			else:
				entry["physical"]["location"] = "lower cabinet"
				entry["roles"] = ["cabinet.knocker"]
				spatial = not_applicable("cabinet_or_service", GUIDE, CHART)
			add(entry, code, spatial)
		elif address == 17:
			refs = (CORE, RUNTIME, SCRIPT)
			add(device("signal.game-on", "Game On", "virtual", SOLENOID, address, "used", refs, "Computed by PinMAME: on while lamp 1 (Q relay) is on and lamp 2 (T relay) is off, that is during a game without a tilt, and also in bookkeeping. It enables the flipper states at 45-48. There is no driver or load behind it."), None, not_applicable("virtual", *refs))
		elif address in FLIPPERS:
			identifier, label, shafts, twin = FLIPPERS[address]
			refs = (CHART, COIL_SHEET, GUIDE, SCRIPT, CORPUS, CORE_LIBRARY, COMMON, CORE, RUNTIME, WIRED, COMPLETE)
			if address == 46:
				button, text = "right button (82)", "Three coils. The button feeds the two that the factory calls bottom right, in parallel: the front one (1) and the one behind it at the right side (2). The top right flipper (3), which stands left of the middle, gets its power through a contact on the front one."
			else:
				button, text = "left button (84)", "Two coils. The button feeds the bottom left flipper (1); the top left one (2) gets its power through a contact on the bottom one."
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, text + f" Each coil has a 2.8 ohm winding to pull and a 40 ohm winding to hold. No transistor drives them: the {button} closes the circuit, whose power comes through the contacts of the T and Q relays, so the flippers are dead between games and after a tilt. "
				f"PinMAME raises {twin} and {address} together while the button is held and solenoid 17 is on, and the table's script moves all flippers of the side from {address}. Neither number reports one winding. Placed at the shafts.", part_number="A-17875", quantity=len(shafts))
			entry["wiring"] = {"board": "Uncontrolled, bottom board harness", "control_connection": "A6J5-5" if address == 46 else "A6J5-4", "control_wire": wire("355" if address == 46 else "344"), "power_connection": "A6J5-2 and A6J5-3, to the buttons", "power_wire": wire("322")}
			add(entry, None, located(identifier, "effect", shafts, geometry, WIRED, COMPLETE))
		elif address in (45, 47):
			identifier, label, _, _ = FLIPPERS[address + 1]
			refs = (COMMON, CORE, CORE_LIBRARY, RUNTIME)
			add(device(f"signal.{'right' if address == 45 else 'left'}-flippers-{address}", f"{label}, Second Output", "virtual", SOLENOID, address, "used", refs,
				f"PinMAME raises it together with {address + 1} ({identifier}) from the cabinet button. It is a copy, not a winding or one of the coils."), None, not_applicable("virtual", *refs))
		else:
			if address <= 12:
				refs, notes = (DRIVER_BOARD, GUIDE, CORE, RUNTIME), "The CPU can write this bit and the ROM's solenoid test pulses it, but the driver board has only eight solenoid drivers."
			else:
				refs, notes = (CORE, COMMON, PROFILE), "The System 1 driver never sets this address."
			add(device(dead_id(SOLENOID, address), f"Unfitted Solenoid Address {address}", "virtual", SOLENOID, address, "unused", refs, notes), None, not_applicable("virtual", *refs))
	for address in range(1, 65):
		code = f"L{address:02}"
		if address in RELAYS:
			identifier, label, notes = RELAYS[address]
			entry = device(identifier, label, "relay", LAMP, address, "used", (CHART, DRIVER_BOARD, GUIDE, COIL_SHEET, SWITCH_SHEET, LAMP_SHEET, BOTTOM_BOARD, LIGHT_BOX, SOUND_BOARD, RUNTIME, CORE, WIRED), notes, code)
			entry["roles"] = ["internal.relay"]
			add(entry, code, not_applicable("internal_nonvisual", GUIDE, CHART))
		elif address == 3:
			refs = (CHART, DRIVER_BOARD, LAMP_SHEET, LIGHT_BOX, BOTTOM_BOARD, RUNTIME, GUIDE, LIT_GLASS)
			entry = device("lamp.high-game-to-date", "High Game to Date", "lamp", LAMP, address, "used", refs, "Backglass legend at the right side, lit while the displays show the high score between games. Its 6 V DC does not pass the T relay, so a tilt does not darken it. The table has no light for it.", code, location="backbox")
			entry["roles"] = ["cabinet.backglass"]
			add(entry, code, not_applicable("cabinet_or_service", CHART, LIT_GLASS))
		elif address in LAMPS:
			identifier, label, notes = LAMPS[address]
			refs = (CHART, DRIVER_BOARD, LAMP_SHEET, RUNTIME, SCRIPT, CORPUS, *((GLASS, LIT_GLASS, LIT_FRONT, GLASS_REVERSE) if address == 4 else ()))
			add(device(identifier, label, "lamp", LAMP, address, "used", refs, notes, code), code, located(identifier, "emitter", [f"insert L{address}"], geometry))
		elif address in FLAG_LAMPS:
			identifier, label, notes = FLAG_LAMPS[address]
			refs = (RUNTIME, DRIVER_BOARD, CORE)
			add(device(identifier, label, "virtual", LAMP, address, "used", refs, notes + " The driver board ends at lamp 36, so nothing lights. The ROM keeps the count here for itself."), None, not_applicable("virtual", *refs))
		else:
			if address <= 36:
				require(chart[code]["printed"] == "Not Used", f"{code}: the chart names a load")
				refs, notes = (CHART, LAMP_SHEET, DRIVER_BOARD, RUNTIME), "The chart and the factory's illumination sheet print \"Not Used\", and each of the 31 playfield inserts belongs to another output. The ROM raises the address in its lamp test only."
			else:
				refs, notes = (CORE, PROFILE), "Tail of the emulator's lamp matrix; the System 1 driver never sets it."
			kind = "lamp" if address <= 36 else "virtual"
			add(device(dead_id(LAMP, address), f"Unfitted Lamp Address {address}", kind, LAMP, address, "unused", refs, notes, code if address <= 36 else None), code if address <= 36 else None, not_applicable("unused" if kind == "lamp" else "virtual", *refs))
	return outputs + hard_wired(root, geometry) + general_illumination(geometry)


def hard_wired(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
	"""The coils and backglass legends that no CPU output drives."""
	own = " No driver and no PinMAME address belong to it; the binding is this record's own."
	supply = " Dead between games and after a tilt: its supply passes the contacts of the T and Q relays. A recreation fires it itself while solenoid 17 is on."
	(drawn,) = tables(root, "Genie playboard solenoids, C-19271", FACTORY_EXCERPT)
	coils = (
		("coil.kicking-rubber", "Kicking Rubber", "KICKING RUBBER", "kicking rubber arm slot", "The one kicking rubber of the game, at the lower left. Two contacts behind it fire the coil. Placed at the slot through which the arm comes up; the coil hangs beside it at x {}, y {}.".format(*geometry.point("kicking rubber coil")[0]), (FLIPPER_UNIT, WIRED, COMPLETE)),
		("coil.top-left-pop-bumper", "Top Left Pop Bumper", "TOP LEFT POP BUMPER", "top left bumper", "The bumper's skirt closes a contact that fires the coil. Placed at the bumper, on whose axis it sits.", (BUMPER_BELOW,)),
		("coil.top-right-pop-bumper", "Top Right Pop Bumper", "TOP RIGHT POP BUMPER", "top right bumper", "The bumper's skirt closes a contact that fires the coil. Placed at the bumper, on whose axis it sits.", (BUMPER_BELOW,)),
		("coil.bottom-pop-bumper", "Bottom Pop Bumper", "BOTTOM POP BUMPER", "bottom bumper", "The bumper's skirt closes a contact that fires the coil, which is a weaker type than that of the two top bumpers. Placed at the bumper, on whose axis it sits.", (BUMPER_BELOW,)),
	)
	outputs = []
	for index, (identifier, label, printed, place, notes, more) in enumerate(coils, 1):
		(row,) = (row for row in drawn if row["Coil"] == printed)
		require(row["Supply"] == "322", f"{printed}: supply {row['Supply']}")
		entry = device(identifier, label, "coil", DIRECT, index, "used", (CHART, COIL_SHEET, GUIDE, *more), notes + supply + own, part_number=row["Coil number"], quantity=1)
		entry["wiring"] = {"board": "Uncontrolled, playfield harness", "power_wire": wire("322")}
		entry["spatial"] = located(identifier, "effect", [place], geometry, *more)
		outputs.append(entry)
	lockout = device("coil.coin-lockout", "Coin Lockout", "coil", DIRECT, 5, "used", (CHART, BOTTOM_BOARD), "Wired straight to ground, so it is powered whenever the machine is on, a tilt included." + own, part_number="A-16890", quantity=1, location="coin door")
	lockout["roles"] = ["cabinet.coin-door"]
	lockout["wiring"] = {"board": "Uncontrolled, bottom board harness", "power_connection": "A6J1-11", "power_wire": wire("277"), "return_component": "ground"}
	lockout["spatial"] = not_applicable("cabinet_or_service", CHART, BOTTOM_BOARD)
	outputs.append(lockout)
	flashing = " The light box sheet in the game's manual gives it a #455 bulb, which blinks by itself."
	legends = (
		("lamp.ball-in-play-legend", "Ball in Play Legend", "A6J4-8, A6J3-15", "255", "Red field with an arrow to the small window. Lit during a game, while the Q relay is on (lamp output 1).", (LIT_GLASS,)),
		("lamp.game-over-legend", "Game Over Legend", "A6J5-6, A6J3-1", "366", "In the upper right part of the glass. Lit between games, while the Q relay is off (lamp output 1). The match legend hangs on the same wire." + flashing, (LIT_FRONT, GLASS_REVERSE)),
		("lamp.match-legend", "Match Legend", "A6J5-6, A6J3-1", "366", "The glass reads NUMBER TO MATCH, in a red field with an arrow to the small window. Lit between games, while the Q relay is off (lamp output 1), together with the game over legend on the same wire.", (LIT_GLASS,)),
		("lamp.tilt-legend", "Tilt Legend", "A6J5-8, A6J3-10", "822", "In the upper left part of the glass. Lit while the T relay is on (lamp output 2).", (GLASS_REVERSE,)),
	)
	for index, (identifier, label, connection, code, notes, more) in enumerate(legends, 1):
		refs = (CHART, LAMP_SHEET, LIGHT_BOX, GLASS, *more, GUIDE)
		entry = device(identifier, label, "lamp", LEGEND, index, "used", refs, notes + own, location="backbox")
		entry["wiring"] = {"board": "Bottom board transformer, through a contact of the " + ("T" if index == 4 else "Q") + " relay", "power_connection": connection, "power_wire": wire(code), "return_connection": "A6J3-13", "return_wire": wire("000"), "nominal_voltage_v": 6.3, "voltage_type": "ac"}
		entry["roles"] = ["cabinet.backglass"]
		entry["spatial"] = not_applicable("cabinet_or_service", CHART, GLASS)
		outputs.append(entry)
	return outputs


def general_illumination(geometry: Geometry) -> list[dict[str, Any]]:
	"""The three lighting circuits without a controller address."""
	own = " It has no driver and no PinMAME address; the binding is this record's own."

	def circuit(index: int, identifier: str, label: str, refs: tuple[str, ...], notes: str, wiring: dict[str, str], spatial: dict[str, Any], **physical: Any) -> dict[str, Any]:
		return {"id": identifier, "label": label, "kind": "gi", "binding": {"group": ILLUMINATION, "device": index}, "aliases": [], "availability": "used",
			"physical": {**physical, "notes": notes + own}, "wiring": {"board": "Bottom board transformer, uncontrolled", **wiring, "nominal_voltage_v": 6.3, "voltage_type": "ac"},
			"provenance": provenance(*refs), "spatial": spatial}

	sockets = lights()
	placements = []
	for suffix, (name, more) in sockets.items():
		(x, y), refs = geometry.point(name)
		placements.append({"id": f"gi.playfield.{suffix}", "role": "emitter", "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, *more)})
	playfield = circuit(1, "gi.playfield", "Playfield General Illumination", (CHART, GUIDE, LAMP_SHEET, BOTTOM_BOARD, ABOVE, SECOND, BACK, WIRED, COMPLETE, LIT, STAR_LAMPS),
		f"On whenever the machine is on, except during a tilt: its current passes a contact of the T relay, so it is dark while lamp output 2 is on. The {len(placements)} lamps are counted on photographs: {ROUND_LIGHTS} in round holes of the board, one under each of the five star buttons, one behind the special and one behind the right extra ball target, one in the kickout hole and one in each bumper's cap. "
		"Each star button's lamp sits on a bracket that points into its opening; it is placed at the button, where the light shows. The factory's illumination sheet prints three pop bumper lights, a kickout hole light and \"playboard illumination lights (36)\". The same number of 36 is found here with the bumpers and the hole included. Whether the sheet means that, or four more that no photograph shows, is not known; no socket can be seen at the left extra ball target and at the center target.",
		{"power_connection": "A6J5-1", "power_wire": wire("233") + ", behind the T relay " + wire("288"), "return_connection": "A6J4-7", "return_wire": wire("000")},
		{"status": "validated", "placements": placements}, location="playfield", quantity=len(placements))
	backbox = circuit(2, "gi.backbox", "Backbox General Illumination (Name and Scene Lights)", (CHART, GUIDE, BOTTOM_BOARD, LIGHT_BOX, LIT_GLASS),
		"The lamps that light the name and the scene on the backglass. On whenever the machine is on, a tilt included: no relay contact lies in the circuit. No photograph of Genie's own lamp panel has been found, so their number is not stated.",
		{"power_connection": "A6J3-12", "power_wire": wire("222"), "return_connection": "A6J3-13", "return_wire": wire("000")}, not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="backbox")
	coins = circuit(3, "gi.coin-chutes", "Coin Chute Lights", (CHART, BOTTOM_BOARD, LIGHT_BOX),
		"Two lamps behind the coin chutes. They hang on the fuse of the playfield circuit but branch off on the bottom board, before the T relay, so a tilt leaves them on.",
		{"power_connection": "A6J1-7", "power_wire": wire("233"), "return_connection": "A6J1-14", "return_wire": wire("000")}, not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="coin door", quantity=2)
	backbox["roles"], coins["roles"] = ["cabinet.backglass"], ["cabinet.coin-door"]
	return [playfield, backbox, coins]


def build_mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> dict[str, Any]:
		return {"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(SCRIPT, CORPUS, RUNTIME, *refs)}

	def targets(name: str) -> list[str]:
		return [TARGETS[address][0] for address in BANKS[name]["switches"]]

	rest = " At rest all targets stand. A struck target drops, closes its switch and stays down. The coil also fires whenever a ball is served. The ROM has no other sign that the reset worked than the switches opening."
	return [
		mechanism("seven-target-bank", "Seven-Target Bank (Red and White)", "drop_target_bank", [SOLENOIDS[8][0]], targets("seven-target"),
			"Seven targets in line at the upper left: red, white, red, white, red, white, red from the left. They are two sets in one bank. When the four red ones are down, or the three white ones, the set scores 10,000 points with three balls a game or 5,000 with five, and solenoid 8 raises all seven, so that targets of the other set which were down count for nothing any more. Two coils, one at each end, work on one plate and one output. " + rest, CHART, COIL_SHEET, CARD, SECOND_CARD, TARGET_FACES, WIRED, COMPLETE),
		mechanism("four-target-bank", "Four-Target Bank (Yellow)", "drop_target_bank", [SOLENOIDS[7][0]], targets("four-target"),
			"Four yellow targets in line in the middle. When the last has dropped they score 5,000 points, with three and with five balls a game, and solenoid 7 raises them. One coil at the right end." + rest, CHART, COIL_SHEET, CARD, WIRED, COMPLETE),
		mechanism("spinning-target", "Spinning Target", "other", [], ["switch.spinning-target"], "A flat target on a horizontal axle across the middle, rearward of the four yellow targets. A ball passes through and spins it; each turn closes the switch once. No coil belongs to it.", CHART, SWITCH_SHEET, WIRED),
		mechanism("kickout-hole", "Kickout Hole", "kicker", ["coil.kickout-hole"], ["switch.kickout-hole"], "At the upper right. The ball falls in and closes the switch; the ROM scores the hole, counts out the bonus too if lamp 18 is lit, and then fires the coil: about 1.5 s after the ball fell in, or when the bonus has been counted. During a tilt it scores nothing and kicks the ball out all the same. The ROM also fires the coil, with the hole empty, when a ball comes home and when one is served.", CHART, COIL_SHEET, CARD, WIRED),
		mechanism("outhole", "Outhole and Shooter Lane", "kicker", ["coil.outhole"], ["switch.outhole"],
			"One ball and no trough. The ball rests in the outhole behind the apron and closes the switch; at the end of a ball the ROM counts out the bonus and then, if another ball is due, fires the kicker, which throws the ball right into the shooter lane. The coil is pulsed until the switch opens. The player shoots the ball with a manual plunger; no switch watches the lane. With the ball home, the new ball is set up when the outhole switch opens: that is when solenoids 8, 7 and 6 fire in this order and the lamps start afresh. If the outhole is already empty when a game is started, the ROM fires the kicker once and sets up ball 1 without waiting for the switch. A ball that comes home before anything has scored is served again and does not count.", CHART, COIL_SHEET, GUIDE, OUTHOLE_GUIDES),
		mechanism("pop-bumpers", "Three Pop Bumpers", "other", ["coil.top-left-pop-bumper", "coil.top-right-pop-bumper", "coil.bottom-pop-bumper"], ["switch.top-left-pop-bumper-firing", "switch.top-right-pop-bumper-firing", "switch.bottom-pop-bumper-firing", "switch.top-buttons-and-bumpers", "switch.bottom-pop-bumper"],
			"Two side by side at the top and one at the left side. The skirt closes a contact that fires the bumper's coil directly, powered through the contacts of the T and Q relays, so all three are dead between games and after a tilt. A second contact, closed by the moving coil, tells the ROM to score: switch 53 for the two top ones, 43 for the bottom one. No PinMAME output reports the coils: a recreation fires a bumper itself while solenoid 17 is on.", CHART, COIL_SHEET, GUIDE, BUMPER_BELOW),
		mechanism("kicking-rubber", "Kicking Rubber", "kicker", ["coil.kicking-rubber"], ["switch.kicking-rubber"], "One rubber at the lower left, with a contact at each side of the kicker's arm. Either contact fires the coil directly, powered like the bumpers. It has no scoring contact. The retained table models two slingshots and lets both score 10 points; the machine has neither the second one nor that score.", CHART, COIL_SHEET, FLIPPER_UNIT, WIRED, IPDB),
		mechanism("left-flippers", "Left Flippers (Bottom and Top)", "other", [FLIPPERS[48][0]], ["switch.left-flipper-button", "switch.top-left-flipper-feed", "switch.left-flippers-end-of-stroke"],
			"Two flippers, one at the front and one at the upper left. The left button powers the bottom one; a contact on that one powers the top one, which therefore follows a moment later. Each has an A-17875 coil, live only while the Q relay is on and the T relay is off.", CHART, COIL_SHEET, GUIDE, COMMON),
		mechanism("right-flippers", "Right Flippers (Two Bottom and Top)", "other", [FLIPPERS[46][0]], ["switch.right-flipper-button", "switch.top-right-flipper-feed", "switch.right-flippers-end-of-stroke"],
			"Three flippers: one at the front, one behind it at the right side, and one at the top, left of the middle, opposite the top left flipper. The right button powers the first two; a contact on the front one powers the top one, which therefore follows a moment later. Each has an A-17875 coil, live only while the Q relay is on and the T relay is off.", CHART, COIL_SHEET, GUIDE, COMMON),
		mechanism("game-and-tilt-relays", "Game Over (Q) and Tilt (T) Relays", "other", ["relay.game-over-q", "relay.tilt-t"], ["switch.tilt", "switch.slam-tilt"],
			"Q pulls in when the outhole switch opens for the first ball, or soon after the start if the outhole is empty, and stays in to the end of the game. It gives the flippers, the bumpers and the kicking rubber their power and switches the backglass legends. A tilt pulls T in. T's contacts cut those coils, the controlled playfield lamps except Same Player Shoots Again and the playfield's general illumination, and nothing scores. With option S12 on the outhole kicker keeps its supply: the ROM pulses it while the tilted ball lies in the outhole, and lets T go when the outhole switch opens, just before it raises the banks. "
			"With S12 off the game ends at once: T and Q both drop within a few hundredths of a second, and the ball that then reaches the outhole is not kicked. Opening a slam contact ends the game too, with three knocks; Q drops about 1.3 seconds later. The ROM goes on publishing most of the lamps it wants lit during a tilt, so a recreation must darken the playfield lamps itself while lamp 2 is on.", GUIDE, CHART, COIL_SHEET, LAMP_SHEET, SWITCH_SHEET, BOTTOM_BOARD, LIGHT_BOX),
	]


def build_sources(root: Path) -> list[dict[str, Any]]:
	def excerpt(name: str, locator: str) -> dict[str, Any]:
		path = EXCERPTS / f"{name}.md"
		return {"id": name, "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, 2027-01-01", "reviewed": True}

	runs = load_json(root / RUNS_PATH)
	core = f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/"
	external = f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}"
	artifacts = f"external:pinmame-review-artifacts/{MACHINE_ID}"
	unlicensed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed"}

	def photo(identifier: str, name: str, kind: str, uri: str, locator: str, attribution: str, acquired: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": kind, "uri": uri, "sha256": RETAINED[name], "locator": f"{locator} Retained as {artifacts}/{name}.",
			"original_filename": name.rsplit("/", 1)[-1].removeprefix("pinrepair-").removeprefix("ipdb-"), **unlicensed, "attribution": attribution, "acquired_at": acquired, "excerpts": list(excerpts)}

	def ipdb(identifier: str, picture: int, image: str, title: str, photographer: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, f"photos/ipdb-image-{image}", "human_review", f"https://www.ipdb.org/images/997/image-{image}", f"IPDB machine 997 (https://www.ipdb.org/machine.cgi?id=997), picture {picture}: {title}", f"{photographer}, hosted by the Internet Pinball Database", "2027-01-01T11:42:16Z", *excerpts)

	def forum(identifier: str, name: str, page: str, member: str, clock: str, title: str, section: str, kind: str = "human_review", attribution: str = "") -> dict[str, Any]:
		post = name.split("_")[0]
		return photo(identifier, f"pinside/pinside_forum_{name}", kind, f"https://pinside.com/pinball/forum/topic/{page}#post-{post}", f"Pinside forum post {post}: {title}", attribution + f"Pinside member {member}", f"2027-01-01T{clock}Z", excerpt("factory-drawings" if kind == "manual" else "playfield-photos", section))

	def drawing(identifier: str, name: str, locator: str, section: str, acquired: str = "2026-12-23T17:04:00Z") -> dict[str, Any]:
		return photo(identifier, f"web/{name}", "manual", f"http://www.pinrepair.com/sys1/{name.removeprefix('pinrepair-')}", locator, "D. Gottlieb & Co., reproduced by PinRepair", acquired, excerpt("factory-drawings", section))

	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	old_mame = {"license": "PinMAME old MAME license: the file carries no BSD-3-Clause marker (pinned LICENSE)", "attribution": "PinMAME contributors"}
	library = {"license": "NOASSERTION", "attribution": "VPinMAME script-library contributors"}
	authors = "Author not named in the table file"
	club, restoration = "genie-owners-club", "my-first-restoration-begins"
	quoted = CORPUS_FILE.replace(" ", "%20").replace("(", "%28").replace(")", "%29")
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": core + "gts1.c", "revision": REVISION, "sha256": "371af3b41e0ece017b4b0734c43565e0d9ffa70d1af42acb43583353e0e0c7ee",
			"locator": "GTS1_sw2m, port_w, snd_w, lamp_w, GTS1_vblank, SWITCH_UPDATE and the GTS1S80 machine", **old_mame},
		{"id": COMMON, "kind": "pinmame_core", "uri": core + "core.c", "revision": REVISION, "sha256": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
			"locator": "core_updateSw, core_getSol, core_getSw and core_getDip", **old_mame},
		{"id": SOUND_CORE, "kind": "pinmame_core", "uri": core + "gts80s.c", "revision": REVISION, "sha256": "a82ae6a67d9b05f6f9e92505a304f43e517a308b22d3998f617fd6d0473dfa63",
			"locator": "gts80s_diag and gts80s_data_w, which passes all eight bits to a System 1 sound board", **old_mame},
		{"id": GAME, "kind": "pinmame_core", "uri": core + "gts1games.c", "revision": REVISION, "sha256": "1693527852b4d66e6a83d91f9b37d99b25d209c2196634d2c7920905bb1dc7c0",
			"locator": "sys1_disp; INIT_S1S(genie, sys1_disp); 435.cpu, 435.snd and 6530sys1.bin; the game entry on gl_mGTS1S", **old_mame},
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "locator": "PinmameGetGames", **bsd},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts1.json", "revision": "repository", "locator": "Address rules and notes of the System 1 profile", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": CHART, "kind": "manual", "uri": f"http://www.pinballrebel.com/pinball/cards/Tech_Charts/{CHART_FILE}", "sha256": CHART_SHA256, "revision": "undated",
			"locator": f"One page: fuse list, switch matrix, lamps and solenoids. An enthusiast's chart redrawn from the factory documents, not a factory print. The curator script checks it against three sheets of Genie's own manual and the factory drawings of the common boards. Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/{CHART_FILE}.",
			"original_filename": CHART_FILE, **unlicensed, "attribution": "Inkochnito (www.inkochnito.nl), hosted by Pinball Rebel", "acquired_at": "2027-01-01T11:41:55Z",
			"excerpts": [excerpt("technical-chart", "The whole page")]},
		{"id": MANUAL, "kind": "manual", "uri": "https://www.scribd.com/document/223468180/Gottlieb-Genie-Pinball-Instruction-Manual", "sha256": MANUAL_PAGES_SHA256, "revision": "undated",
			"locator": f"The factory instruction manual as 22 page images, whose digests are in the manifest this digest names. Retained under external:pinmame-manuals/by-machine/{MACHINE_ID}/{MANUAL_FOLDER}.", "original_filename": "pages.manifest.json", **unlicensed,
			"attribution": "D. Gottlieb & Co., uploaded to Scribd by Tatooinesky", "acquired_at": "2027-01-01T14:43:46Z", "excerpts": [excerpt("manual", "Printed pages 1 to 12 and the list of the schematics on pages 15 to 19")]},
		forum(SWITCH_SHEET, "7756324_09de4689c333.png", club + "/page/5", "Quench", "11:53:33", "sheet C-19273 of the Genie manual, SWITCH MATRIX, page 17.", "Section \"Genie switch matrix, C-19273\"", "manual", "D. Gottlieb & Co., posted by "),
		forum(COIL_SHEET, "7756324_39fc21db6b5a.png", club + "/page/5", "Quench", "11:53:31", "sheet C-19271 of the Genie manual, PLAYBOARD SOLENOIDS, page 18.", "Section \"Genie playboard solenoids, C-19271\"", "manual", "D. Gottlieb & Co., posted by "),
		drawing(LAMP_SHEET, "pinrepair-genie1.gif", "Sheet C-19272 of the Genie manual, PLAYBOARD ILLUMINATION: controlled lamps, relay contacts and general illumination.", "Section \"Genie playboard illumination, C-19272\"", "2027-01-01T12:35:02Z"),
		{"id": GUIDE, "kind": "human_review", "uri": "http://www.pinrepair.com/sys1/", "sha256": RETAINED["web/pinrepair-sys1.html"], "locator": f"Gottlieb System 1 repair guide. Retained as {artifacts}/web/pinrepair-sys1.html.",
			"license": "NOASSERTION", "attribution": "PinRepair (Clay Harrell)", "acquired_at": "2026-12-23T14:20:00Z", "excerpts": [excerpt("pinrepair-system-1", "Boards, relays, slam and tilt switches, option switches, bookkeeping, sound and coils")]},
		drawing(DRIVER_BOARD, "driver2.gif", "Schematic diagram PB00-X111 issue 2 of the master driver board: transistor, type and pin of all 44 outputs.", "Section \"Master driver board\""),
		drawing(SWITCH_BOARD, "pinrepair-cpu3.gif", "Schematic diagram PB00-X101 issue 1 of the control board, page 2: strobes, returns and their pins.", "Section \"Control board, switch matrix\""),
		drawing(INPUT_BOARD, "pinrepair-cpu4.gif", "The same drawing, page 3: direct inputs, lamp data strobes and option switches.", "Section \"Control board, direct inputs and option switches\""),
		drawing(BOTTOM_BOARD, "bottom1.gif", "Bottom board schematic C-19393, common to System 1: the 6 V DC and 25 V DC supplies and where they go.", "Section \"Bottom board and light box\", C-19393"),
		drawing(LIGHT_BOX, "bottom2.gif", "Bottom board and light box schematic C-19410, common to System 1: the backglass legends, their feeds and their bulbs.", "Section \"Bottom board and light box\", C-19410"),
		drawing(SOUND_BOARD, "pinrepair-sound2.gif", "Multi-mode sound board schematic C-19389: inputs, two option switches and the test button.", "Section \"Multi-mode sound board, C-19389\"", "2027-01-01T12:35:07Z"),
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{external}/extracted/script.vbs", "sha256": SCRIPT_SHA256, "revision": "retained table", "known_working": False,
			"locator": "Switch, solenoid and lamp bindings, the drop-target banks and the option dialog. The retained table itself has not been played for this record", "license": "NOASSERTION", "attribution": authors, "acquired_at": "2027-01-01T11:30:00Z",
			"excerpts": [excerpt("vpx-runtime", "Bindings of the retained script")]},
		{"id": CORPUS, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/{quoted}", "revision": CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256, "known_working": True,
			"locator": f"The script of another table of the game, in the pinned corpus of known-working scripts. Retained as {external}/corpus/{CORPUS_FILE}.", "license": "NOASSERTION", "attribution": "bord, rothbauerw; vpxtable_scripts contributors", "excerpts": [excerpt("corpus-script", "Bindings of the script")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{external}/{TABLE_FILE.replace(' ', '%20')}", "sha256": TABLE_SHA256, "revision": "retained table",
			"locator": f"Bounds left=0 top=0 right=1116 bottom=2186; coordinates are x/1116 and y/2186. Its playfield picture (extracted/images/playfied.png) is a squared-up picture of a real board and is read in the same coordinates. Extracted with vpxtool git:v0.33.3: {EXTRACTED_FILES} files, {EXTRACTED_BYTES} bytes, manifest SHA-256 {MANIFEST_SHA256}.",
			"original_filename": TABLE_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": authors, "acquired_at": "2027-01-01T11:30:00Z"},
		{"id": LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/gts1.vbs", "sha256": LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "Switch and solenoid constants, key handlers", **library, "excerpts": [excerpt("gts1-library", "Constants and flipper keys")]},
		{"id": CORE_LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/core.vbs", "sha256": CORE_LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "cvpmDropTarget, cvpmBallStack and the flipper callback numbers the table relies on", **library,
			"excerpts": [excerpt("core-library", "Ball stack, drop targets, game-on switch and flipper callbacks")]},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATH.as_posix()}", "sha256": sha256(root / RUNTIME_PATH), "revision": REVISION,
			"locator": f"{len(runs['runs'])} harness runs of genie, listed with their digests in {RUNS_PATH.as_posix()} beside that of the folder's manifest.json, and retained under external:runtime-evidence/{MACHINE_ID}: switch, lamp and solenoid tests, scoring, lanes, banks, multiplier, bonus, award rules, option switches and coin settings. {runs['rom_note']}",
			"license": "MIT", "attribution": "Generated locally from pinned PinMAME and an authorized ROM; ROM files are not redistributed"},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=997", "sha256": RETAINED["photos/ipdb-997-page.json"], "source_id": "ipdb:997",
			"locator": f"D. Gottlieb & Company, model 435, October 1979, System 1, 4 players, 6,800 units; widebody; design Ed Krynski, art Gordon Morison; 5 flippers, 3 pop bumpers, 1 slingshot, 5 star rollovers, 4 standup targets, drop targets in banks of 7 and 4, 1 spinning target, 1 kick-out hole. IPDB lists the factory manual but withholds it for copyright. Retained as {artifacts}/photos/ipdb-997-page.json.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "acquired_at": "2027-01-01T11:42:16Z"},
		ipdb(CARD, 71689, "41.jpg", "factory instruction card B-19348-2 for five balls.", "Jean-Pierre Renault", excerpt("instruction-card", "Section \"Card B-19348-2, five balls\"")),
		ipdb(SECOND_CARD, 52472, "32.jpg", "factory instruction card B-19347-2 for three balls.", "Mark Steinman", excerpt("instruction-card", "Section \"Card B-19347-2, three balls\"")),
		ipdb(GLASS, 60976, "37.jpg", "backglass from the front.", "Jean-Pierre Renault", excerpt("backbox-photos", "Display windows and legends")),
		ipdb(LIT_GLASS, 71686, "38.jpg", "the backglass with the machine on and no game running.", "Jean-Pierre Renault", excerpt("backbox-photos", "Display windows and legends")),
		ipdb(LIT_FRONT, 76780, "42.png", "front view with the lamps on, GAME OVER lit.", "Carlos Guizzo", excerpt("backbox-photos", "Display windows and legends")),
		ipdb(GLASS_REVERSE, 17002, "4.jpg", "reverse of the backglass, with the legends that need a lamp.", "Contributor not named", excerpt("backbox-photos", "Display windows and legends")),
		ipdb(SECOND, 54266, "33.jpg", "blank playfield.", "Jean-Pierre Renault", excerpt("playfield-photos", "Section \"Two bare playfields from above\"")),
		forum(ABOVE, "1673283_e2e642a9b6ae.jpg", restoration, "taimaster2005", "11:57:01", "a stripped original board from above.", "Section \"Two bare playfields from above\""),
		forum(BACK, "2217013_1a59f1289ce9.jpg", club, "iwantansi", "11:52:21", "the back of a bare board.", "Section \"The back of a bare board\""),
		forum(WIRED, "2217013_457d501eb285.jpg", club, "iwantansi", "11:52:18", "an underside with its harness, without the front flippers and the outhole unit.", "Section \"Two undersides\""),
		forum(COMPLETE, "1672817_0d4a6e8f2f76.jpg", restoration, "JPloof", "11:56:49", "the underside of a complete game.", "Section \"Two undersides\""),
		forum(TARGET_FACES, "1672817_86152bb7cf75.jpg", restoration, "JPloof", "11:56:55", "the seven targets from the front.", "Section \"Single parts\""),
		forum(LIT, "4888973_982eff011056.jpg", club + "/page/2", "Underspin", "11:52:40", "a complete playfield with its lamps on.", "Section \"Lamps on\""),
		forum(STAR_LAMPS, "5318586_de3c2d04d0a6.jpg", club + "/page/3", "cp1610", "11:52:46", "an underside with the lamps of three star buttons on.", "Section \"Lamps on\""),
		forum(BUMPER_BELOW, "7782656_138df04a0008.jpg", club + "/page/6", "Magadovski", "11:53:35", "a pop bumper from below.", "Section \"Single parts\""),
		forum(FLIPPER_UNIT, "7318610_e09dab53f2b5.jpg", club + "/page/5", "Sundog", "11:53:29", "a front flipper's unit and the coil of the kicking rubber.", "Section \"Single parts\""),
		forum(OUTHOLE_GUIDES, "2283596_5c8832e82b29.jpg", club, "iwantansi", "12:10:42", "the front of the playfield without the apron, with the guides of the outhole.", "Section \"Single parts\""),
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	return assemble(root, Geometry(root))


def assemble(root: Path, geometry: Geometry) -> dict[str, Any]:
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Genie", "manufacturer": "Gottlieb", "year": 1979, "kind": "physical_pinball", "model_number": "435", "ipdb_id": 997, "opdb_id": "GRBKZ-ML8Oe",
			"playfield": {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": provenance(TABLE)}},
		"controller": {"platform": "pinmame.gts1", "hardware_generation": "0x100000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": STATUS, "missing": [], "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
		"drivers": [{"id": "genie", "clone_of": "gts1s", "description": "Genie", "year": "1979", "manufacturer": "Gottlieb", "flags": 0, "physical_compatibility": "identical",
			"variant_notes": "Game PROM 435.cpu on the System 1 board with the multi-mode sound board (435.snd). gts1s is the shared system set and not a game. L'Hexagone (hexagone) uses the same game PROM in another machine with its own sound board and has a record of its own."}],
		"inputs": build_inputs(root, geometry), "outputs": build_outputs(root, geometry),
		"displays": [{"id": f"display.{slug}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", GAME, GLASS), "provenance": provenance(GAME, RUNTIME, GLASS)} for index, (slug, label, start, width) in enumerate(DISPLAYS)],
		"mechanisms": build_mechanisms(), "relationships": [], "sources": build_sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}


def compare_with_drawing(root: Path, geometry: Geometry) -> dict[str, float]:
	"""How far each part stands from its symbol in the manual's location drawing, which guards against exchanged numbers."""
	(rows,) = tables(root, "Location drawing (printed page 5)", MANUAL_EXCERPT)
	pixels = {row["Part"]: (float(row["x"]), float(row["y"])) for row in rows}
	parts = {name: tuple(geometry.point(name)[0]) for name in pixels}
	require({f"insert L{address}" for address in LAMPS} <= set(parts) and {name for _, _, name, _ in TARGETS.values()} <= set(parts), "location drawing: a lamp or a drop target is missing")
	transform = playfield_register.homography([(pixels[name], parts[name]) for name in parts])
	offsets = {}
	for name, pixel in pixels.items():
		place = playfield_register.project(transform, pixel)
		distances = {other: playfield_register.distance(place, point) for other, point in parts.items()}
		require(distances[name] <= DRAWING_LIMIT and min(distances, key=distances.__getitem__) == name, f"{name} does not stand where the factory's location drawing has it")
		offsets[name] = round(distances[name], 4)
	return offsets


def build_spatial_report(definition: dict[str, Any], geometry: Geometry, root: Path = ROOT) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	placed = [entry for entry in devices if entry["spatial"]["status"] == "validated"]
	names = {f"{identifier}.sensor": name for identifier, _, name, _ in TARGETS.values()}
	rows = {}
	for entry in placed:
		for placement in entry["spatial"]["placements"]:
			point = [placement["x"], placement["y"]]
			part = names.get(placement["id"]) or next(name for name, row in geometry.rows.items() if [row["x"], row["y"]] == point and PAGES[row["page"]] == placement["provenance"]["source_refs"][0])
			rows[placement["id"]] = {"part": part, "point": point}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": WIDTH, "bottom": HEIGHT}, "x": "x/1116; 0=left, 1=right", "y": "y/2186; 0=rear/backglass, 1=apron/player"},
		"extraction": {"fail_closed": True, "source_ref": TABLE, "file_count": EXTRACTED_FILES, "total_bytes": EXTRACTED_BYTES, "manifest_sha256": MANIFEST_SHA256, "manifest_uri": f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}/extracted/manifest.json"},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "spatial_candidates_sha256": CANDIDATES_SHA256, "technical_chart_sha256": CHART_SHA256, "playfield_picture_sha256": PICTURE_SHA256,
			"objects_seed_sha256": sha256(root / OBJECTS_PATH), "register_seed_sha256": sha256(root / REGISTER_PATH), "below_register_seed_sha256": sha256(root / BELOW_PATH)},
		"placed_device_count": len(placed), "placement_count": len(rows), "not_applicable_device_count": len(devices) - len(placed),
		"limits": {"photographs": geometry.register["limit"], "photographs_from_below": geometry.below["limit"], "table_object": TABLE_LIMIT, "table_object_of_a_target_or_flipper": PIVOT_LIMIT, "drop_target_slot": SLOT_LIMIT, "location_drawing": DRAWING_LIMIT},
		"photographs": {"register": geometry.register["pages"], "below": geometry.below["pages"]},
		"placements": rows,
		"positions": {name: {**row, **({"table_object": geometry.table[name]} if name in geometry.table else {})} for name, row in geometry.rows.items()},
		"drop_targets": {name: {"point": list(geometry.objects[name]), "offset_from_slot": geometry.table[name]} for _, _, name, _ in TARGETS.values()},
		"location_drawing": compare_with_drawing(root, geometry),
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used playfield device has a placement that was measured on a picture of a real playfield and agrees with at least one other, or, for the drop targets, stands in order inside a slot measured so. Every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	hashes, limits, positions = report["source_hashes"], report["limits"], report["positions"]
	shown = {"picture": "table's picture", "above": "first board", "second": "second board", "back": "back", "wired": "first underside", "complete": "second underside"}

	def checks(row: dict[str, Any]) -> str:
		return ", ".join(f"{shown[check['page']]} {check['offset']}{'' if check['enclosed'] else ' *'}" for check in row["checks"])

	def pages(rows: dict[str, Any]) -> str:
		return "; ".join(f"{shown[key]} {row['controls']} controls, residual at most {row['residual_max']}, each predicted by the others within {row['leave_one_out_max']}" for key, row in rows.items() if row["controls"])

	lines = ["# Genie (Gottlieb, 1979) spatial audit", "",
		f"Retained VPX SHA-256 `{hashes['table_sha256']}`; script `{hashes['embedded_script_sha256']}`; {report['extraction']['file_count']}-file extraction manifest `{report['extraction']['manifest_sha256']}`.", "",
		"Bounds: `left=0 top=0 right=1116 bottom=2186`. Coordinates are x/1116 and y/2186.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Method", "",
		"The table stretches a picture of a real board over its whole playfield, so that inserts, slots and star buttons read in it have table coordinates directly. Photographs of two other bare boards from above and of the back of another one are fitted to those readings ([tool](../../../tools/playfield_register.py), [seed](../../../tools/seeds/gottlieb/genie-1979-photo-register.json)). "
		f"The fits: {pages(report['photographs']['register'])}. Holes that the table's picture shows badly or covers, among them all round holes, contact holes, flipper shafts, bumper openings and slot ends, are measured on a bare board instead. Each position has to agree with at least one more board within {limits['photographs']}.", "",
		f"Two parts hang below: the weighted tilt switch and the coil of the kicking rubber. They are measured on two photographs of undersides, fitted to the positions above ([seed](../../../tools/seeds/gottlieb/genie-1979-photo-register-below.json)): {pages(report['photographs']['below'])}.", "",
		"A second reader, who did not know the first readings, read all light and contact holes and the flipper shafts again on both boards from above: 77 reads, mean difference 0.0007, largest 0.0022.", "",
		f"The table's own objects are compared as well, so that no number can change places: a rollover, insert, button, bumper or the kickout hole has to stand within {limits['table_object']} of the part, a standup target's or the spinning target's object and a flipper's pivot within {limits['table_object_of_a_target_or_flipper']}. Those last stand off on purpose: the record places the hole or the shaft.", "",
		f"The eleven drop targets stand at the table's objects. They have to lie in order between the measured ends of their slot and within {limits['drop_target_slot']} of its line.", "",
		"## Positions", "",
		"`*` marks a check whose photograph has no controls all round the part. A position for which that is so everywhere is an extrapolation; its figures follow below.", "",
		"| Part | x | y | Measured on | Checked on | Table object |", "| --- | ---: | ---: | --- | --- | ---: |",
		*(f"| {name} | {row['x']} | {row['y']} | {shown[row['page']]} | {checks(row)} | {row.get('table_object', '')} |" for name, row in positions.items()), "",
		"## Extrapolated positions", "",
		"These lie at the edge of the board, a little outside the controls of every photograph. For each, the controls nearest to it were left out and had to be predicted from the rest across a distance at least as large.", ""]
	lines += [f"- {name}: {playfield_register.extrapolation_figures(row['extrapolation'])}." for name, row in positions.items() if "extrapolation" in row]
	drawing = report["location_drawing"]
	lines += ["", "## Comparison with the factory's location drawing", "",
		f"Printed page 5 of the manual draws the playfield with numbered lamps and switches. The drawing is a sketch and no source of a coordinate, but it shows which number belongs where. {len(drawing)} symbols read on it, fitted to the placements, "
		f"each stand within {limits['location_drawing']} of the part with that number and nearer to it than to any other of them. The largest differences:", ""]
	lines += [f"- {name}: {offset}" for name, offset in sorted(drawing.items(), key=lambda item: (-item[1], item[0]))[:5]]
	lines += ["", "## Drop targets", "", "| Table object | x | y | Distance from the slot's line |", "| --- | ---: | ---: | ---: |"]
	lines += [f"| {name} | {row['point'][0]} | {row['point'][1]} | {row['offset_from_slot']} |" for name, row in report["drop_targets"].items()]
	lines += ["", "## Placements", "", "A coil is placed where it acts or beside which part it hangs; its note says which.", "", "| Placement | Part | x | y |", "| --- | --- | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['part']} | {row['point'][0]} | {row['point'][1]} |" for identifier, row in report["placements"].items()]
	return "\n".join([*lines, "", "## Decision", "", report["promotion_decision"], ""])


def check_external_evidence() -> None:
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.spatial import extract_spatial_candidates

	def verify(path: Path, expected: str) -> None:
		require(path.is_file() and sha256(path) == expected, f"missing or changed external evidence: {path}")

	if text := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		root = Path(text) / VPX_RELATIVE
		for path, expected in ((TABLE_FILE, TABLE_SHA256), ("extracted/script.vbs", SCRIPT_SHA256), ("extracted/images/playfied.png", PICTURE_SHA256), ("spatial-candidates.json", CANDIDATES_SHA256), (f"corpus/{CORPUS_FILE}", CORPUS_SCRIPT_SHA256),
			("libraries/gts1.vbs", LIBRARY_SHA256), ("libraries/core.vbs", CORE_LIBRARY_SHA256), ("libraries/VPMKeys.vbs", KEYS_LIBRARY_SHA256)):
			verify(root / path, expected)
		require(check_manifest(root / "extracted", "genie") == MANIFEST_SHA256, "retained extraction manifest drift")
		points = extract_spatial_candidates(root / "extracted", root / TABLE_FILE, "vpxtool git:v0.33.3")
		actual = {item["name"]: [item["x"], item["y"]] for item in points["objects"]}
		for name, point in load_json(ROOT / OBJECTS_PATH)["objects"].items():
			require(actual.get(name) == point, f"object coordinate drift: {name}: {actual.get(name)} != {point}")
	if text := os.environ.get("PINMAME_MANUALS_ROOT"):
		folder = Path(text) / "by-machine" / MACHINE_ID
		verify(folder / CHART_FILE, CHART_SHA256)
		verify(folder / MANUAL_FOLDER / "pages.manifest.json", MANUAL_PAGES_SHA256)
		for page in load_json(folder / MANUAL_FOLDER / "pages.manifest.json")["pages"]:
			verify(folder / MANUAL_FOLDER / page["path"], page["sha256"])
	if text := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		for name, expected in RETAINED.items():
			verify(Path(text) / MACHINE_ID / name, expected)
		for folder, expected in RETAINED_MANIFESTS.items():
			require((Path(text) / MACHINE_ID / folder).is_dir(), f"missing external evidence: {folder}")
			require(check_manifest(Path(text) / MACHINE_ID / folder, "genie") == expected, f"retained {folder} manifest drift")


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	geometry = Geometry(root)
	definition = assemble(root, geometry)
	report = build_spatial_report(definition, geometry, root)
	return {DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), REPORT_PATH: canonical_bytes(report),
		REPORT_MARKDOWN_PATH: render_report(report).encode("utf-8"), KNOWLEDGE_PATH: (root / KNOWLEDGE_SEED_PATH).read_bytes()}


def check(root: Path = ROOT) -> None:
	require(not (root / PARTIAL_PATH).exists(), "a stale partial Genie record exists beside the author-ready one")
	for path, expected in artifacts(root).items():
		require((root / path).is_file() and (root / path).read_bytes() == expected, f"curated artifact drift: {path.as_posix()}")
	check_external_evidence()


def regenerate(root: Path = ROOT) -> None:
	"""Write a missing record. A changed one, or a partial other than the one replaced here, is someone's work and stays."""
	payloads = artifacts(root)
	definition, partial = root / DEFINITION_PATH, root / PARTIAL_PATH
	require(not definition.exists() or definition.read_bytes() == payloads[DEFINITION_PATH], "refusing to overwrite a changed author-ready definition")
	require(not partial.exists() or sha256(partial) == PARTIAL_SHA256, "refusing to remove a changed partial definition")
	check_external_evidence()
	for path, payload in payloads.items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(payload)
	partial.unlink(missing_ok=True)


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true")
	group.add_argument("--regenerate", action="store_true")
	arguments = parser.parse_args()
	if arguments.regenerate:
		regenerate()
	else:
		check()
	print("Genie curation is deterministic")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

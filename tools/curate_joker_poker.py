"""Deterministic, fail-closed curation of Gottlieb Joker Poker (1978, System 1).

Wiring comes from the transcribed technical chart, checked against the factory's switch matrix and driver
board drawings, runtime behaviour from the pinned harness runs, and geometry from the retained table. Every
placement has to agree with a photograph of a real playfield before it is written.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from typing import Any

import joker_poker_runtime_evidence as runtime
import photo_fit
from curate_count_down import DISPLAYS as COUNT_DOWN_DISPLAYS, OPTIONS, PRINTED_DIP, chart_table, not_applicable, provenance, require, sha256
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.joker-poker.1978"
SLUG = "gottlieb/joker-poker-1978"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
STATUS = "author_ready"
DEFINITION_PATH = Path(f"machines/author-ready/{SLUG}.json")
PARTIAL_PATH = Path(f"machines/partial/{SLUG}.json")
SEEDS = Path("tools/seeds")
SEED_PATH = SEEDS / f"{SLUG}.json"
KNOWLEDGE_SEED_PATH = SEEDS / f"{SLUG}.md"
OBJECTS_PATH = SEEDS / f"{SLUG}-objects.json"
PHOTOS_PATH = SEEDS / f"{SLUG}-photos.json"
RUNS_PATH = SEEDS / f"{SLUG}-runs.json"
KNOWLEDGE_PATH = Path(f"knowledge/{SLUG}.md")
REPORT_PATH = Path(f"reports/spatial/{SLUG}.json")
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
RUNTIME_PATH = Path("evidence/runtime/gts1/joker-poker-1978.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CHART_EXCERPT = EXCERPTS / "technical-chart.md"
FACTORY_EXCERPT = EXCERPTS / "factory-drawings.md"

VPX_RELATIVE = Path("gottlieb/joker-poker-1978")
TABLE_FILE = "Joker Poker (Gottlieb 1978) 1.1.vpx"
TABLE_SHA256 = "dfab53a93623a396010f83c3d062014189cc185083bd5f9296f1a184ee2ed518"
SCRIPT_SHA256 = "07c82d5f27b3c49961676cd8ef6840caf5a0720ecdafe6b3910994a40bed02b1"
MANIFEST_SHA256 = "debf1ef824468121b6b5d323ed5a6bf2ff545cf3a81eac13314e9aae14926539"
CANDIDATES_SHA256 = "19d1c0b3d815e5dba29722d8fb166fdaa3e3949b5b8c4c5dbecd8e15e82cd128"
EXTRACTED_FILES, EXTRACTED_BYTES = 1031, 67599557
# The unreviewed record this one replaces.
PARTIAL_SHA256 = "f81bb44f6133703711393851c4db9d92669185fba32f9b21fa8b12b7ee00a2aa"
LIBRARY_SHA256 = "554da222cdff8080854c9bf59ad891fd8f44f2a3013deba4f6f0d62058ca3d78"
KEYS_LIBRARY_SHA256 = "563f599c5d5adf22ac0f9ba8cf2ffe90491fe868b72233f7e7b4960b81e8f4c1"
CORPUS_SCRIPT_SHA256 = "a4bf078fa9428dc00909a03271b6db9d05abc6ba9cd780e494ac0f22fb146fb9"
CORE_LIBRARY_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
CHART_FILE = "Gottlieb_Joker_Poker_Tech_Chart.pdf"
CHART_SHA256 = "7a5391c0dc0e373da1fc6252750a76aad7fe0490f1f25f7b879da9503f2601b0"
# Retained pages and photographs under review-artifacts/<machine>/.
RETAINED = {
	"ipdb-1306-page.json": "93bf0059b510324568816df3a9f1b03f0d8053aa3412408a7a037808350dda02",
	"web/pinrepair-sys1.html": "d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a",
	"web/s1jokpokersw1.jpg": "7c57b6ccf3c2076669e654aeaeec79222591da606259663466516ffe221c41f1",
	"web/driver2.gif": "9965ab4534c969bd0e9ca3b1508fc22961b65223424147d975a6f2efbe76345e",
	"web/pinrepair-cpu3.gif": "b588e3cf8ba9694d35397dc48a6a1fdfb805fccbb9e97c117807ff3886f402ac",
	"web/pinrepair-cpu4.gif": "26328afccc4fd9cd86f1f718701e5d60982f75afd249c15506b1769cbba58a68",
	"web/pinrepair-s1coils2.gif": "029a5dd89d7790c95857d1cbb502c5d4a05958062834156570c413dec032f523",
	"web/pinrepair-s1lamps.gif": "edb96d8322cac69c4f48dfaad5574fcb4e12bbd0764cd2dec3f74e8a107737fe",
	"web/bottom1.gif": "76d21b21fff25a02616ef426809625e627265d6b18675ca4ac06d821e9e06cb6",
	"web/bottom2.gif": "23d85cd042fd9f06d4d1e3cb2739e8220c734c542f329236b9830128dbd07b96",
	"photos/ipdb-1306-image-22.jpg": "55e1253b1ed987c2906355a135174862e43b7f06b0cb3c3574ce3545e8f2e6e6",
	"photos/ipdb-1306-image-27.jpg": "2cd2a090aa53a05d2303de44ef4dfc9daf14d490ab8629ea52c85ef57601435d",
	"photos/ipdb-1306-image-28.jpg": "fd2746a2e3bdde6be1c470104ce0682445dc1f473a72ecac606bf92dbdf52c05",
	"photos/ipdb-1306-image-33.jpg": "8b31861eeec1522745ad6efcf0e5868c72ce584e89fa40efd95f8f742602c755",
	"photos/ipdb-1306-12958-inside-backbox.jpg": "c7e0f7c76f0881883bb98899ebb43908c622b56b52a354cb5a86e1f540f99d62",
	"photos/ipdb-1306-12959-backglass.jpg": "41edd4c8e93c96df071194faa3d4136a5409c53d258efefb93e94144401b7670",
	"photos/ipdb-1306-32830-illuminated-playfield.jpg": "2454e148c09fce41cf227252cd9d002526d781a961e7df3238ffa7a0b76d26bc",
	"photos/ipdb-1306-32832-under-playfield.jpg": "cb95ba8fad5df2180c4276860b95c98fb42f267e23f98f0d0f6eea224dee52d6",
	"photos/pinside-shopout-3.jpg": "33203a699ba443bcc65b155219f9b5d2873e9d468a4256bce55426745c8b01fe",
	"photos/pinside-shopout-4.jpg": "984ba0b946e92cdb6e50e4b60952431b7b73aa006d1f607da4021f755a77a895",
}

CORE, COMMON, GAME = "pinmame.core.gts1", "pinmame.core.common", "pinmame.game.jokrpokr"
CATALOG, PROFILE = "pinmame.catalog.4ec52ff0ac13", "controller-profile.pinmame-gts1"
CHART, GUIDE, MATRIX = "technical-chart.joker-poker", "repair-guide.system-1", "schematic.joker-poker-switch-matrix"
SWITCH_BOARD, INPUT_BOARD, DRIVER_BOARD = "schematic.gottlieb-control-board-switches", "schematic.gottlieb-control-board-inputs", "schematic.gottlieb-master-driver"
COIL_FEED, LAMP_FEED = "schematic.system-1-uncontrolled-coils", "schematic.system-1-controlled-lamps"
BOTTOM_BOARD, LIGHT_BOX = "schematic.system-1-bottom-board", "schematic.system-1-light-box"
CORPUS = "vpx-script.joker-poker-corpus"
SCRIPT, TABLE, LIBRARY, CORE_LIBRARY = "vpx-script.joker-poker-1-1", "vpx-table.joker-poker-1-1", "vpm-library.gts1", "vpm-library.core"
RUNTIME = "runtime.joker-poker.service-tests-and-gameplay"
IPDB, CARD, GLASS, LIT_GLASS, BACKBOX = "ipdb.1306", "photo.joker-poker.instruction-card", "photo.joker-poker.backglass", "photo.joker-poker.lit-backglass", "photo.joker-poker.inside-backbox"
ABOVE, BACK, BELOW = "photo.joker-poker.bare-playfield-front", "photo.joker-poker.bare-playfield-back", "photo.joker-poker.under-playfield"
LIT = "photo.joker-poker.lit-playfield"
ACES_SWITCHES, ACES_COIL = "photo.joker-poker.aces-switches", "photo.joker-poker.aces-reset-coil"
VIEWS = {"above": ABOVE, "back": BACK, "below": BELOW}
SWITCH, DIP, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.input.dip", "pinmame.output.solenoid", "pinmame.output.lamp"
CONTACT, ILLUMINATION, DIRECT, LEGEND = "physical.input.direct", "physical.output.gi", "physical.output.direct", "physical.output.direct-lamp"
NAMESPACES = {SWITCH: "switch", DIP: "dip", SOLENOID: "solenoid", LAMP: "lamp"}

# A table object further than this from where a photograph shows its part is not accepted.
LIMITS = {"above": 0.015, "back": 0.015, "below": 0.03}
# The table marks the rubber a ball touches; the leaf switch stands behind the bank, in a notch of its slot.
NOTCH_LIMIT = 0.035
# Addresses that were published as "unresolved" and carry nothing. An ID never changes, so they keep it.
OLD_IDS = {SWITCH: {5, 14, 15, 24, 25, 34, 35, 45, 46, 55, *range(60, 66), *range(70, 76)}, SOLENOID: {9, 10, 11, 12}, LAMP: {5, 6, 7, *range(34, 45)}}
NOTCHES = {"sw40i": "aces", "sw40e": "jacks", "sw40d": "queens", "sw40b": "kings"}

BANKS: dict[str, dict[str, Any]] = {
	"ten-jacks": {"label": "Ten and Jacks", "switches": (21, 22, 23), "slots": {"ten": (21,), "jacks": (22, 23)}, "reset": "coil.ten-jacks-reset"},
	"queens": {"label": "Queens", "switches": (31, 32, 33), "slots": {"queens": (31, 32, 33)}, "reset": "coil.queens-reset"},
	"kings": {"label": "Kings", "switches": (41, 42, 43, 44), "slots": {"kings": (41, 42, 43, 44)}, "reset": "coil.kings-reset"},
	"aces": {"label": "Aces and Joker", "switches": (50, 51, 52, 53, 54), "slots": {"aces": (50, 51, 52, 53, 54)}, "reset": "coil.aces-reset"},
}
# address: (id, label, card on the playfield, place in the bank)
TARGETS: dict[int, tuple[str, str, str, str]] = {
	21: ("switch.ten-drop", "Ten Drop Target", "ten of hearts", "alone at the left side"),
	22: ("switch.jack-drop-1", "Jack Drop Target 1", "jack of spades", "left of two"),
	23: ("switch.jack-drop-2", "Jack Drop Target 2", "jack of hearts", "right of two"),
	31: ("switch.queen-drop-1", "Queen Drop Target 1", "queen of diamonds", "first of three from the left"),
	32: ("switch.queen-drop-2", "Queen Drop Target 2", "queen of spades", "second of three from the left"),
	33: ("switch.queen-drop-3", "Queen Drop Target 3", "queen of hearts", "third of three from the left"),
	41: ("switch.king-drop-1", "King Drop Target 1", "king of spades", "first of four from the rear"),
	42: ("switch.king-drop-2", "King Drop Target 2", "king of diamonds", "second of four from the rear"),
	43: ("switch.king-drop-3", "King Drop Target 3", "king of clubs", "third of four from the rear"),
	44: ("switch.king-drop-4", "King Drop Target 4", "king of hearts", "fourth of four from the rear"),
	50: ("switch.ace-drop-1", "Ace Drop Target 1", "ace of diamonds", "first of five from the left"),
	51: ("switch.ace-drop-2", "Ace Drop Target 2", "ace of spades", "second of five from the left"),
	52: ("switch.joker-drop", "Joker Drop Target", "joker", "in the middle of the aces"),
	53: ("switch.ace-drop-3", "Ace Drop Target 3", "ace of clubs", "fourth of five from the left"),
	54: ("switch.ace-drop-4", "Ace Drop Target 4", "ace of hearts", "fifth of five from the left"),
}
RANK_LAMP = {21: 12, 22: 11, 23: 11, **{address: 9 for address in (31, 32, 33)}, **{address: 10 for address in (41, 42, 43, 44)}, **{address: 8 for address in range(50, 55)}}

# address: (id, label, table objects, notes)
PLAYFIELD_SWITCHES: dict[int, tuple[str, str, list[str], str]] = {
	10: ("switch.pop-bumpers", "Pop Bumper Scoring Contacts (Two in Parallel)", ["left bumper contacts", "right bumper contacts"], "One scoring contact in each bumper, on one address. 1,000 points with three balls a game, 100 with five. The bumpers' coils are fired by their own switches and not by the CPU. Each contact sits in one stack with the firing contact, under the bumper and some 0.05 towards the rear from its axis. Both are placed at their stacks, seen from below."),
	11: ("switch.a-rollovers", "A Rollovers (Two in Parallel)", ["sw11", "sw11b"], "Wire rollovers in the left top lane and the left outer bottom lane. 5,000 points while lit, then 500. The first ball through either puts out lamps 23 and 27."),
	12: ("switch.b-rollovers", "B Rollovers (Three in Parallel)", ["sw12", "sw12b", "sw12d"], "Wire rollovers in the middle top lane and in the inner bottom lanes on the left and on the right. 5,000 points while lit, then 500. The first ball through any of them puts out lamps 21, 25 and 26."),
	13: ("switch.c-rollovers", "C Rollovers (Two in Parallel)", ["sw13", "sw13b"], "Wire rollovers in the right top lane and the right outer bottom lane. 5,000 points while lit, then 500. The first ball through either puts out lamps 22 and 24."),
	20: ("switch.extra-ball-target", "Extra Ball Standup Target", ["sw20"], "Round standup target at the upper right. 500 points, and the extra ball while lamp 20 is lit."),
	30: ("switch.special-rollover", "Special Rollover", ["sw30"], "Wire rollover in the single lane at the right. 500 points, and the special while lamp 19 is lit."),
	40: ("switch.ten-point-contacts", "10-Point Contacts (Eleven in Parallel)", ["sw40a", "sw40b", "sw40c", "sw40d", "sw40e", "sw40f", "sw40g", "sw40h", "sw40i", "sw40j", "LeftSlingShot"],
		"Eleven leaf contacts on one address, 10 points each. Ten are passive, behind rubber: one in the right triangle (1), one behind each of the banks of kings (2), queens (4), jacks (5) and aces (9), one beside the extra ball target (3), three at the left side (6, 7, 8) and one at the special lane (10). The eleventh is closed by the arm of the kicking rubber in the left triangle, which fires on its own."),
	66: ("switch.outhole", "Outhole", ["outhole switch"], "Closed while the ball waits in the outhole. Placed at the switch, which hangs under the playfield; the ball presses its arm. The factory drawing has it as the OUTHOLE SW INPUT. Not part of the matrix: the ball grounds CPU connector A1J7 pin 1, so the chart does not list it. It ends the ball in play."),
}
CABINET_SWITCHES: dict[int, tuple[str, str, str, str, str]] = {
	0: ("switch.test", "Test Button", "service.test", "inside the coin door", "Steps through bookkeeping 0-10, display tests 11 and 12 and the lamp, solenoid and switch test 13."),
	1: ("switch.coin-1", "Coin Chute 1", "cabinet.coin.1", "coin door", "Left chute, priced by option switches S1-S4."),
	2: ("switch.coin-2", "Coin Chute 2", "cabinet.coin.2", "coin door", "Right chute, priced by S5-S8, or like chute 1 while S19 is on."),
	3: ("switch.start", "Replay (Start) Button", "cabinet.start", "cabinet front", "Starts a game and, until the first score, adds players 2-4, one credit each. Pressed after a score, with a credit left, it ends the game and starts a new one."),
	4: ("switch.tilt", "Tilt", "cabinet.tilt", "cabinet and under the playfield", "Two normally open contacts in parallel, each with its own diode: the factory sheet's TILT PANEL SW, the pendulum in the cabinet, between A1J6-7 and A1J6-3 with a Purple-White wire, and its PLAYBOARD TILT SW, a weighted contact under the lower playfield behind the left lower flipper, between A1J7-6 and A1J7-12 with a Yellow-Black wire. The placement belongs to the second. Option S12 decides whether a tilt loses the ball or the game."),
	56: ("switch.audits-reset", "Bookkeeping Reset Button", "service.audit-reset", "CPU board", "Push button on the CPU board, RESET SW25 in the factory drawing. The guide says it clears the figure shown during bookkeeping. A press of 0.3 seconds at step 0 changed nothing; longer presses and the other steps were not tried. No effect during play."),
	76: ("switch.slam-tilt", "Slam Switches (Coin Door and Ball-Roll Tilt)", "cabinet.slam-tilt", "coin door, and the ball-roll tilt cage inside the cabinet", "Two normally closed contacts in one circuit from CPU connector A1J6 pin 2 to ground. The factory drawing has it as the SLAM SW INPUT. PinMAME complements this input: public 0 is the resting, closed circuit and public 1 means that one of the contacts has opened. That ends the game. Not part of the matrix and not on the chart."),
	82: ("switch.right-flipper-button", "Right Flipper Button", "cabinet.flipper.right.button", "cabinet right side", "Works the lower right and the upper flipper directly, through connector A6J5 pin 5. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 45 and 46 from it while solenoid 17 is on."),
	84: ("switch.left-flipper-button", "Left Flipper Button", "cabinet.flipper.left.button", "cabinet left side", "Works the left flipper directly, through connector A6J5 pin 4. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 47 and 48 from it while solenoid 17 is on."),
}
# Unwired cells at which the shared ROM code reacts nevertheless.
REACTING_CELLS = (15, 24, 25, 34, 35, 62, 63, 64, 72, 73, 74)

_BONUS = "White insert beside the {cards} in the middle of the playfield. Lit when {done} in this ball, or from the start of a ball that spots {rank} ({balls}). While it is lit {targets} 5,000 points{each}, and {rank} {add} {points} to the bonus."
LAMPS: dict[int, tuple[str, str, str]] = {
	4: ("lamp.shoot-again", "Same Player Shoots Again", "Lit from the award of an extra ball until the first score of that ball. Two bulbs: the placed playfield one, and one behind the SHOOT AGAIN legend of the backglass. The factory drawing of the light box has the legend on its own line of the lamp harness with a direct 6 V DC feed and a #455 bulb, which flashes by itself; whether this game left the factory with one is not known. The T relay cuts the playfield bulb only, so the legend follows this output during a tilt too. That both bulbs hang on this output is inferred: the chart and the driver board leave no other for the legend. The table lights the insert alone."),
	8: ("lamp.aces-bonus", "Aces Bonus", _BONUS.format(cards="aces and the joker", done="all five of them have been dropped", rank="the aces", balls="the third of three, the fifth of five", targets="their targets score", each=" each", add="add", points="5,000")),
	9: ("lamp.queens-bonus", "Queens Bonus", _BONUS.format(cards="queens", done="all three have been dropped", rank="the queens", balls="the second of three, the third of five", targets="their targets score", each=" each", add="add", points="3,000")),
	10: ("lamp.kings-bonus", "Kings Bonus", _BONUS.format(cards="kings", done="all four have been dropped", rank="the kings", balls="the fourth of five, none of three", targets="their targets score", each=" each", add="add", points="4,000")),
	11: ("lamp.jacks-bonus", "Jacks Bonus", _BONUS.format(cards="jacks", done="both have been dropped", rank="the jacks", balls="the second of five, none of three", targets="their targets score", each=" each", add="add", points="2,000")),
	12: ("lamp.tens-bonus", "Tens Bonus", _BONUS.format(cards="ten", done="it has been dropped", rank="the ten", balls="the first", targets="its target scores", each="", add="adds", points="1,000")),
	18: ("lamp.bonus-1000", "1,000 Bonus Arrow", "Yellow arrow of the row of the ten. Dark during play."),
	16: ("lamp.bonus-2000", "2,000 Bonus Arrow", "Yellow arrow of the row of the jacks. Dark during play."),
	15: ("lamp.bonus-3000", "3,000 Bonus Arrow", "Yellow arrow of the row of the queens. Dark during play."),
	13: ("lamp.bonus-4000", "4,000 Bonus Arrow", "Yellow arrow of the row of the kings. Dark during play."),
	14: ("lamp.bonus-5000", "5,000 Bonus Arrow", "Yellow arrow of the row of the aces. Dark during play."),
	19: ("lamp.special", "Special When Lit", "Red insert over the special lane. Goes out when the special has been collected or the ball is over."),
	20: ("lamp.extra-ball", "Extra Ball When Lit", "Insert that points at the extra ball target. Goes out when the extra ball has been collected or the ball is over."),
	21: ("lamp.top-b", "Top B Lane 5,000 When Lit", "Lit at the start of a ball until a ball has passed any of the B lanes."),
	22: ("lamp.top-c", "Top C Lane 5,000 When Lit", "Lit at the start of a ball until a ball has passed either C lane."),
	23: ("lamp.top-a", "Top A Lane 5,000 When Lit", "Lit at the start of a ball until a ball has passed either A lane."),
	24: ("lamp.bottom-c", "Bottom C Lane 5,000 When Lit", "The right outer lane. Goes with lamp 22."),
	25: ("lamp.left-bottom-b", "Left Bottom B Lane 5,000 When Lit", "The left inner lane. Goes with lamps 21 and 26."),
	26: ("lamp.right-bottom-b", "Right Bottom B Lane 5,000 When Lit", "The right inner lane. Goes with lamps 21 and 25."),
	27: ("lamp.bottom-a", "Bottom A Lane 5,000 When Lit", "The left outer lane. Goes with lamp 23."),
	28: ("lamp.bonus-5x", "5X Bonus When Lit", "Lit when the rank that this ball spots has itself been completed. The bonus is then counted out five times."),
}
for _address in (13, 14, 15, 16, 18):
	LAMPS[_address] = (*LAMPS[_address][:2], LAMPS[_address][2] + " It flashes while the ROM counts out the bonus in the outhole.")

# Flags the ROM raises beside the lamp of the spotted rank; the driver board has transistors there, but nothing is connected.
SPOT_FLAGS = {29: ("aces", 8), 30: ("kings", 10), 31: ("queens", 9), 32: ("jacks", 11), 33: ("ten", 12)}

# address: (id, label, notes)
SOLENOIDS: dict[int, tuple[str, str, str]] = {
	1: ("coil.outhole", "Outhole Kicker", "Kicks the ball from the outhole into the shooter lane, at the start of a game and after each ball that is followed by another. Power through a 1/2 A slow-blow fuse on the playfield."),
	2: ("coil.knocker", "Knocker", "Sounds for a replay. In the lower cabinet."),
	3: ("coil.chime-10", "10-Point Chime", "One of three chimes in the lower cabinet."),
	4: ("coil.chime-100", "100-Point Chime", "One of three chimes in the lower cabinet."),
	5: ("coil.chime-1000", "1,000-Point Chime", "One of three chimes in the lower cabinet."),
	6: (BANKS["ten-jacks"]["reset"], "Ten and Jacks Drop Target Reset", "Raises the ten and the two jacks together, although they stand apart: one coil under a plate that carries all three. Power through a 1 A slow-blow fuse on the playfield."),
	7: (BANKS["queens"]["reset"], "Queens Drop Target Reset", "Raises the three queens at once. Power through a 1 A slow-blow fuse on the playfield."),
	8: (BANKS["aces"]["reset"], "Aces and Joker Drop Target Reset", "Raises the four aces and the joker at once. Power through a 2 A slow-blow fuse on the playfield."),
}
RESET_NOTE = " It fires when the group has been completed and at the start of every ball. Placed at the coil, which hangs under the playfield beside the targets and lifts them through a plate; each target has a position of its own."
# Coils that no table object stands for, placed where the photograph from below shows them
COILS_FROM_BELOW = {"coil.outhole": "outhole coil", BANKS["ten-jacks"]["reset"]: "ten and jacks reset coil", BANKS["queens"]["reset"]: "queens reset coil", BANKS["kings"]["reset"]: "kings reset coil", BANKS["aces"]["reset"]: "aces reset coil", "coil.kicking-rubber": "kicking rubber coil"}
KICKING_CONTACTS = {"switch.kicking-rubber-firing-rear": "firing switch, rear", "switch.kicking-rubber-firing-front": "firing switch, front"}
SOLENOID_BANK = {6: "ten-jacks", 7: "queens", 8: "aces"}
RELAYS: dict[int, tuple[str, str, str]] = {
	1: ("relay.game-over-q", "Game Over Relay (Q)", "Under the rear of the playfield. Comes on when the outhole switch opens for the first ball, or about a second after the start if the outhole is empty, and stays on to the end of the game; at a later serve it can drop out for some 0.02 s. Also on in bookkeeping, and with T for some 0.27 s at power-up. Its contact feeds the flippers, the bumpers, the kicking rubber and the reset coil of the kings, lights the ball-in-play legend and puts out the match and game-over legends."),
	2: ("relay.tilt-t", "Tilt Relay (T)", "Under the rear of the playfield. Pulls in on a tilt. If the tilt costs the ball (S12 on), it lets go when that ball has been kicked out of the outhole, just before the banks are raised. If it costs the game (S12 off), it drops together with the Q relay after a few hundredths of a second. Its contacts cut the supply of the flippers, the bumpers, the kicking rubber and the reset coil of the kings, of all controlled playfield lamps and of the playfield's general illumination, and light the Tilt legend. The outhole kicker, the other three banks, the knocker, the chimes and both relays stay powered. So do the backglass legends High Game to Date (3) and Shoot Again (4), which the factory drawing of the light box feeds with 6 V DC straight from the bottom board; the repair guide's \"all CPU-controlled lamps\" is too broad there."),
}
KINGS_RESET = 17
DISPLAYS = [("ball" if index == 4 else slug, *rest) for index, (slug, *rest) in enumerate(COUNT_DOWN_DISPLAYS)]
BUMPER_LAMPS = {"bumper, left": "Bumper1", "bumper, right": "Bumper2"}
# PinMAME number: (id, label, table objects, the pair's other number)
FLIPPERS = {
	46: ("signal.right-flipper-46", "Right Flippers", ["RightFlipper", "RightFlipper1"], 45),
	48: ("signal.left-flipper-48", "Left Flipper", ["LeftFlipper"], 47),
}
GAME_OPTIONS = OPTIONS | {
	9: ("Balls per Game", "On: 3 balls. Off: 5 balls. With 5 balls the pop bumpers score 100 instead of 1,000, each ball spots another rank, and the special needs the kings as well."),
	11: ("Award Mode", "On: the special gives a replay. Off: it gives an extra ball."),
	20: ("Scoring Chimes", "On: the chimes sound when scoring."),
}
COLORS = {"BL": "Blue", "BLK": "Black", "BL[K]": "Black", "BR": "Brown", "GR": "Green", "MAR": "Maroon", "OR": "Orange", "PUR": "Purple", "RED": "Red", "SL": "Slate", "WH": "White", "YEL": "Yellow"}
DRAWN_OUTPUTS = {"KNOCKER": "Solenoid 2", "TENS CHIME": "Solenoid 3", "HUNDREDS CHIME": "Solenoid 4", "THOUSANDS CHIME": "Solenoid 5", "OUTHOLE": "Solenoid 1",
	"SOLENOID #6": "Solenoid 6", "SOLENOID #7": "Solenoid 7", "SOLENOID #8": "Solenoid 8"}


def aliases(group: str, address: int, printed: str | None = None) -> list[dict[str, str]]:
	if group not in NAMESPACES:
		return []
	name = NAMESPACES[group]
	values = [str(address), f"{address:02}", f"{address:03}"] if group == SWITCH and 0 <= address < 10 else [str(address)]
	return [{"namespace": f"pinmame.{name}", "value": value} for value in values] + ([{"namespace": "manual.address", "value": printed}] if printed else [])


def dead_id(group: str, address: int) -> str:
	name = NAMESPACES[group]
	return f"{name}.{'unresolved' if address in OLD_IDS.get(group, ()) else 'unused'}-{str(address).replace('-', 'minus-')}"


def device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, printed: str | None = None, **physical: Any) -> dict[str, Any]:
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(group, address, printed),
		"availability": availability, "physical": {**physical, "notes": notes}, "provenance": provenance(*refs)}


def photo_pairs(root: Path = ROOT, exclude: tuple[str, ...] = ()) -> dict[str, dict[str, tuple[Any, Any]]]:
	"""Per photograph, every part that holds its fit: name -> (pixel, table coordinates).

	The photograph from above is tied to the table's parts and to the picture the table stretches over its playfield. What
	that fit gives for the board's outline, its front step and the front openings then holds the other two photographs out to their edges.
	"""
	objects, photos = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH)
	pairs = {view: {name: (pixel, tuple(objects[name])) for name, pixel in photos[view]["controls"].items() if name not in exclude} for view in VIEWS}
	artwork = photos["above"]["artwork"]
	pairs["above"] |= {f"artwork {index}": (point["photograph"], tuple(value / size for value, size in zip(point["picture"], artwork["pixels"]))) for index, point in enumerate(artwork["points"], 1)}
	above = photo_fit.fit(pairs["above"].values())
	for view, part in (("back", "outline"), ("below", "outline"), ("below", "front_openings"), ("below", "front_step")):
		require(set(photos[view][part]) == set(photos["above"][part]), f"{view}: {part}")
		pairs[view] |= {f"front step, {name}" if part == "front_step" else name: (pixel, photo_fit.apply(above, photos["above"][part][name])) for name, pixel in photos[view][part].items()}
	return pairs


def fitted_photos(root: Path = ROOT, exclude: tuple[str, ...] = ()) -> dict[str, Any]:
	return {view: photo_fit.fit(pairs.values()) for view, pairs in photo_pairs(root, exclude).items()}


def photo_measurements(root: Path = ROOT) -> dict[str, dict[str, float]]:
	"""Distance of every table object from the same part in the three photographs.

	A part that helps to hold a photograph is measured by a fit without it. A drop target is measured from the slot of its bank.
	"""
	objects = {name: tuple(point) for name, point in load_json(root / OBJECTS_PATH)["objects"].items()}
	photos, fitted = load_json(root / PHOTOS_PATH), fitted_photos(root)
	result: dict[str, dict[str, float]] = {}

	def record(view: str, name: str, value: float, limit: float) -> None:
		require(value <= limit, f"{name}: {value:.4f} from the {view} photograph")
		result.setdefault(name, {})[view] = round(value, 4)

	for view in VIEWS:
		for name, pixel in photos[view]["controls"].items():
			record(view, name, photo_fit.distance(photo_fit.apply(fitted_photos(root, (name,))[view], pixel), objects[name]), LIMITS[view])
	above = photos["above"]
	single = {"sw20": above["extra_ball_target_hole"], "LeftSlingShot": above["kicking_rubber"]["arm slot"]}
	for name, pixel in single.items():
		record("above", name, photo_fit.distance(photo_fit.apply(fitted["above"], pixel), objects[name]), LIMITS["above"])
	for bank in BANKS.values():
		for slot, addresses in bank["slots"].items():
			first, last = (photo_fit.apply(fitted["above"], pixel) for pixel in above["drop_target_slot_ends"][slot])
			along = [photo_fit.position_on_segment(objects[f"sw{address}"], first, last) for address in addresses]
			require(all(0 < position < 1 for position, _ in along), f"{slot} targets outside their slot")
			require([position for position, _ in along] == sorted(position for position, _ in along), f"{slot} targets out of order")
			for address, (_, offset) in zip(addresses, along):
				record("above", f"sw{address}", offset, LIMITS["above"])
	for name, pixel in photos["below"]["lamp_sockets"].items():
		record("below", name, photo_fit.distance(photo_fit.apply(fitted["below"], pixel), objects[name]), LIMITS["below"])
	passive_contacts(root)
	control_residuals(root)
	inserts = {int(name[1:]) for name in above["controls"] if re.fullmatch(r"l\d+", name)}
	require(inserts == set(LAMPS), f"inserts without an output or outputs without an insert: {sorted(inserts ^ set(LAMPS))}")
	return result


def rounded(point: Any) -> list[float]:
	"""A measured position as it is published. The checks measure their distances from this point."""
	return [round(value, 3) for value in point]


def passive_contacts(root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The ten contacts behind rubber: four in the notches of the banks' slots, six in holes of their own.

	The table marks the rubber in front of a contact. The underside shows the contact itself, where nothing hides it.
	"""
	objects, photos, fitted, above = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH), fitted_photos(root), photo_pairs(root)["above"]
	notches, holes = photos["above"]["scoring_contact_notches"], photos["above"]["scoring_contact_holes"]
	require(not set(notches) & set(holes), "a contact in a notch and in a hole")
	require(set(notches) == set(NOTCHES) and set(holes) | set(notches) == set(PLAYFIELD_SWITCHES[40][2]) - {"LeftSlingShot"}, "contacts without a notch or a hole")
	result = {}
	for name, pixel in (notches | holes).items():
		point = rounded(photo_fit.apply(fitted["above"], pixel))
		rubber, enclosed = photo_fit.distance(point, objects[name]), all(photo_fit.inside(place, control_outline(above)) for place in (point, objects[name]))
		require(enclosed, f"{name}: the contact or its rubber lies beyond the points that hold the photograph from above")
		require(rubber <= (NOTCH_LIMIT if name in notches else LIMITS["above"]), f"{name}: the contact is not behind the rubber the table marks")
		result[name] = {"point": point, "table_rubber": round(rubber, 4)}
		if name in photos["below"]["scoring_contacts"]:
			other = photo_fit.distance(point, photo_fit.apply(fitted["below"], photos["below"]["scoring_contacts"][name]))
			require(other <= LIMITS["below"], f"{name}: the photographs disagree on the contact")
			result[name]["below"] = round(other, 4)
	return result


def control_residuals(root: Path = ROOT) -> dict[str, dict[str, dict[str, Any]]]:
	"""Where the other controls put each control that is not a table object, and whether they enclose it."""
	photos, result = load_json(root / PHOTOS_PATH), {}
	for view, pairs in photo_pairs(root).items():
		result[view] = {}
		for name, (pixel, known) in pairs.items():
			if name in photos[view]["controls"]:
				continue
			others = {other: pair for other, pair in pairs.items() if other != name}
			value, enclosed = photo_check(others, pixel, known)
			require(value <= LIMITS[view], f"{name}: {value:.4f} from where the other controls of the {view} photograph put it")
			result[view][name] = {"distance": round(value, 4), "enclosed": enclosed}
	return result


def photo_check(pairs: dict[str, tuple[Any, Any]], pixel: Any, known: Any) -> tuple[float, bool]:
	"""Distance of a reading from the known point, and whether the points that hold the photograph enclose both."""
	reading, outline = photo_fit.apply(photo_fit.fit(pairs.values()), pixel), control_outline(pairs)
	return photo_fit.distance(reading, known), photo_fit.inside(reading, outline) and photo_fit.inside(known, outline)


def control_outline(pairs: dict[str, tuple[Any, Any]]) -> list[Any]:
	return photo_fit.convex_hull([point for _, point in pairs.values()])


def check_placements_enclosed(devices: list[dict[str, Any]], root: Path) -> None:
	"""No placement may lie beyond the controls of the photograph it was measured in or checked against."""
	pairs = photo_pairs(root)
	above, below = control_outline(pairs["above"]), control_outline(pairs["below"])
	for entry in devices:
		for placement in entry["spatial"].get("placements", []):
			require(photo_fit.inside((placement["x"], placement["y"]), below if placement["provenance"]["source_refs"][0] == BELOW else above), f"{placement['id']} lies outside the checked part of the photograph")


def lamp_openings(root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The opening in the wood behind each insert, over which the lamp's socket stands.

	Measured on the back of the bare board. No lamp or insert takes part in the fits, so the insert from above and the
	table's insert only check the result. A socket seen from below is measured by the other parts of that photograph.
	"""
	objects, photos = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH)
	names = [f"l{address}" for address in LAMPS]
	pairs = photo_pairs(root, tuple(names))
	back, above = (photo_fit.fit(pairs[view].values()) for view in ("back", "above"))
	outlines = {view: control_outline(pairs[view]) for view in ("back", "above")}
	sockets = photos["below"]["lamp_sockets"] | {name: pixel for name, pixel in photos["below"]["controls"].items() if name in names}
	result = {}
	for name in names:
		point, insert = rounded(photo_fit.apply(back, photos["back"]["controls"][name])), photo_fit.apply(above, photos["above"]["controls"][name])
		require(photo_fit.inside(point, outlines["back"]) and photo_fit.inside(insert, outlines["above"]), f"{name}: the opening lies outside the controls")
		checks = {"insert_from_above": photo_fit.distance(point, insert), "table_insert": photo_fit.distance(point, objects[name])}
		if name in sockets:
			others = fitted_photos(root, (name,))["below"]
			checks["socket_from_below"] = photo_fit.distance(point, photo_fit.apply(others, sockets[name]))
		for check, value in checks.items():
			require(value <= LIMITS["below" if check == "socket_from_below" else "back"], f"{name}: {check} is {value:.4f} away")
		result[name] = {"point": point, **{check: round(value, 4) for check, value in checks.items()}}
	return result


def kicking_rubber_contacts(root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The two leaf switches that fire the kicking rubber, measured in their holes and checked from below."""
	photos, fitted = load_json(root / PHOTOS_PATH), fitted_photos(root)
	result = {}
	for name in KICKING_CONTACTS.values():
		point = rounded(photo_fit.apply(fitted["above"], photos["above"]["kicking_rubber"][name]))
		other = photo_fit.distance(point, photo_fit.apply(fitted["below"], photos["below"]["kicking_rubber_switches"][name]))
		require(other <= LIMITS["below"], f"{name}: the photographs disagree on the contact")
		result[name] = {"point": point, "below": round(other, 4)}
	return result


def under_playfield_parts(root: Path = ROOT) -> dict[str, list[float]]:
	"""Approximate positions of the parts that are only visible from below."""
	fitted = fitted_photos(root)["below"]
	return {name: rounded(photo_fit.apply(fitted, pixel)) for name, pixel in sorted(load_json(root / PHOTOS_PATH)["below"]["parts"].items())}


def illumination(root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The playfield's general illumination: the holes its lamps stand in, and one lamp in each bumper.

	A hole is measured from above; the same hole on the back and the socket seen from below check it.
	"""
	objects, photos, fitted = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH), fitted_photos(root)
	above, back, below = photos["above"]["general_illumination_holes"], photos["back"]["general_illumination_holes"], photos["below"]["general_illumination_sockets"]
	require(set(above) == set(back) == set(below), "general illumination holes")
	result: dict[str, dict[str, Any]] = {}
	for name, pixel in above.items():
		point = rounded(photo_fit.apply(fitted["above"], pixel))
		checks = {"back": photo_fit.distance(point, photo_fit.apply(fitted["back"], back[name])), "below": photo_fit.distance(point, photo_fit.apply(fitted["below"], below[name]))}
		for view, value in checks.items():
			require(value <= LIMITS[view], f"general illumination, {name}: {value:.4f} from the {view} photograph")
		result[name] = {"point": point, **{view: round(value, 4) for view, value in checks.items()}}
	return result | {name: {"point": objects[item], "table_object": item} for name, item in BUMPER_LAMPS.items()}


def coarse_checks(root: Path = ROOT) -> dict[str, list[str]]:
	"""Per photograph, the parts whose check reaches beyond the other points that hold it.

	Every check is repeated with the fit and the reference point that gave its distance; passive_contacts looks after its own
	from above. The photograph from above has to
	enclose all of them, so that no placement rests on an extrapolation alone.
	"""
	objects, seed = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH)
	above, below = seed["above"], seed["below"]
	lamps, lighting = lamp_openings(root), {name: row["point"] for name, row in illumination(root).items() if "table_object" not in row}
	openings, contacts = {name: row["point"] for name, row in lamps.items()}, {name: row["point"] for name, row in passive_contacts(root).items()}
	firing = {name: row["point"] for name, row in kicking_rubber_contacts(root).items()}
	single = {"sw20": above["extra_ball_target_hole"], "LeftSlingShot": above["kicking_rubber"]["arm slot"]}
	checks = {
		"above": [(above["controls"], objects | openings), (single, objects), (above["general_illumination_holes"], lighting), ({name: above["kicking_rubber"][name] for name in firing}, firing)],
		"back": [(seed["back"]["controls"], objects | openings), (seed["back"]["general_illumination_holes"], lighting)],
		"below": [(below["controls"] | below["lamp_sockets"], objects | openings), (below["scoring_contacts"], contacts), (below["general_illumination_sockets"], lighting), (below["kicking_rubber_switches"], firing)],
	}
	coarse: dict[str, list[str]] = {}
	for view, groups in checks.items():
		coarse[view] = []
		for pixels, known in groups:
			for name, pixel in pixels.items():
				# On the bare board no lamp takes part in the check of another.
				exclude = tuple(lamps) if name in lamps and view != "below" else (name,)
				if not photo_check(photo_pairs(root, exclude)[view], pixel, known[name])[1]:
					coarse[view].append(name)
		coarse[view].sort()
	require(not coarse["above"], f"beyond the points that hold the photograph from above: {coarse['above']}")
	return coarse


def illumination_id(name: str) -> str:
	return "gi.playfield." + re.sub(r"[ ,]+", "-", name)


def located(identifier: str, role: str, names: list[str], root: Path, measured: dict[str, dict[str, float]]) -> dict[str, Any]:
	objects, contacts, parts = load_json(root / OBJECTS_PATH)["objects"], passive_contacts(root), under_playfield_parts(root)
	openings = lamp_openings(root) if any(re.fullmatch(r"l\d+", name) for name in names) else {}
	placements = []
	for index, name in enumerate(names, 1):
		if name in contacts:
			(x, y), refs = contacts[name]["point"], [ABOVE, TABLE, *([BELOW] if "below" in contacts[name] else [])]
		elif name in parts:
			(x, y), refs = parts[name], [BELOW]
		elif name in openings:
			(x, y), refs = openings[name]["point"], [BACK, ABOVE, TABLE, *([BELOW] if "socket_from_below" in openings[name] else [])]
		else:
			views = measured.get(name)
			require(bool(views), f"{name} is not checked against a photograph")
			(x, y), refs = objects[name], [TABLE, *(reference for view, reference in VIEWS.items() if view in views)]
		placements.append({"id": f"{identifier}.{role}" + (f"-{index}" if len(names) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs)})
	return {"status": "validated", "placements": placements}


def published_placement(name: str) -> str:
	"""The matrix contacts were published under the names of the table's objects, and their placements keep those IDs."""
	return {"left bumper contacts": "bumper1", "right bumper contacts": "bumper2"}.get(name, name.lower())


def anchored(spatial: dict[str, Any], *refs: str) -> dict[str, Any]:
	"""A placement at a neighbouring part, with the sources that tie the device to that part."""
	for placement in spatial["placements"]:
		placement["provenance"] = provenance(*dict.fromkeys([*placement["provenance"]["source_refs"], *refs]))
	return spatial


def coil_from_below(identifier: str, root: Path) -> dict[str, Any]:
	x, y = under_playfield_parts(root)[COILS_FROM_BELOW[identifier]]
	return {"status": "validated", "placements": [{"id": f"{identifier}.effect", "role": "effect", "space": "playfield", "x": x, "y": y, "provenance": provenance(BELOW)}]}


def color_words(text: str) -> str:
	return "-".join(COLORS[word] for word in re.split(r"[ &-]+", text))


def switch_wiring(root: Path) -> dict[int, dict[str, Any]]:
	"""The chart's matrix, every cell and header of which has to agree with the factory's sheet."""
	rows = chart_table(root, "Switch Matrix", CHART_EXCERPT)
	strobe_at = next(index for index, row in enumerate(rows) if row["Return header"] == "Strobe header")
	cell_at = next(index for index, row in enumerate(rows) if row["Return header"] == "Printed switch")
	headers = {row["Return header"].lower(): (row["Connector"], row["Wire"]) for row in [*rows[:strobe_at], *rows[strobe_at + 2:cell_at]]}
	cells = {int(row["Return header"][3:]): (row["Connector"], row["Wire"]) for row in rows[cell_at + 2:]}
	sheet = chart_table(root, "Joker Poker switch matrix", FACTORY_EXCERPT)
	split = next(index for index, row in enumerate(sheet) if row["Line"] == "Switch")
	lines = {row["Line"]: row for row in sheet[:split]}
	drawn = [(int(row["Line"]), row["J7"], row["J6"]) for row in sheet[split + 2:]]
	require(set(headers) == set(lines) | {"return 7"} and len(cells) == 40, "switch matrix lines")
	for name, row in lines.items():
		pins = set(re.findall(r"A1J\d-\d+", headers[name][0]))
		# The chart leaves the second pin of strobe 4 blank.
		require(pins == {row["J7"], row["J6"]} - ({"-", "A1J6-7"} if name == "strobe 4" else {"-"}) and headers[name][1] == color_words(row["Wire"]), f"{name} differs from the factory sheet")
	board = {("strobe " if row["Line"][0] == "S" else "return ") + row["Line"][1:]: {f"A1{connector}-{row[connector]}" for connector in ("J6", "J7") if row[connector] != "-"} for row in chart_table(root, "Control board, switch matrix", FACTORY_EXCERPT)}
	for name, (pins, _) in headers.items():
		require(board[name] - ({"A1J6-7"} if name == "strobe 4" else set()) == set(re.findall(r"A1J\d-\d+", pins)), f"{name} differs from the control board drawing")

	def words(text: str) -> str:
		text = text.upper().replace("PLAY/TEST SW.", "TEST BUTTON").replace("TILT PANEL SW.", "TILT")
		return re.sub(r"\s+", " ", re.sub(r"SWITCHES|SW'S|SW\.", "", text)).strip()

	fitted = [entry for entry in drawn if entry[1] != "PLAYBOARD TILT SW."]
	require(len(drawn) == len(fitted) + 1 and {address for address, *_ in fitted} == {address for address, (label, _) in cells.items() if label != "Not Used"}, "fitted switches")
	for address, label, wire in fitted:
		require((words(cells[address][0]), cells[address][1]) == (words(label), color_words(wire)), f"switch {address:02} differs from the factory sheet")

	result: dict[int, dict[str, Any]] = {}
	for address, (label, own) in cells.items():
		strobe, line = headers[f"strobe {address % 10}"], headers[f"return {address // 10}"]
		# The coin door and the cabinet front hang on A1J6, the playfield on A1J7.
		connector = "A1J6" if address < 4 else "A1J7"
		drive, back = (re.search(connector + r"-\d+", pins).group() for pins in (strobe[0], line[0]))
		if address == 4:
			drive, back = "A1J6-7 and A1J7-6", "A1J6-3 and A1J7-12"
		result[address] = {"printed": label, "own": own, "wiring": {"board": "A1 CPU board", "drive_connection": drive, "drive_wire": strobe[1], "return_connection": back, "return_wire": line[1]}}
	return result


def check_chart_against_factory(root: Path) -> None:
	"""The chart is a redrawing: it has to agree with the driver board drawing and its two output tables with each other."""
	rows = {row["code"]: row for row in chart_table(root, "Lamps and solenoids", CHART_EXCERPT) if row["code"] != "[blank]"}
	drawn = chart_table(root, "Master driver board", FACTORY_EXCERPT)
	require(len(drawn) == 44 == len(rows), f"master driver drawing: {len(drawn)} outputs")
	for output in drawn:
		code = DRAWN_OUTPUTS.get(output["Output"]) or f"L{int(output['Output'][1:]):02}"
		transistor = output["Transistor"] if " - " in output["Transistor"] else f"Q{int(output['Transistor'][1:]):02}"
		row = rows[code]
		require((row["transistor"], row["transistor type"], row["connector"]) == (transistor, output["Type"], output["Pin"]), f"{code} differs from the driver board drawing")
	coils = [row for row in chart_table(root, "Solenoids", CHART_EXCERPT) if row["[blank]"] != "[blank]"]
	require(len(coils) == 11, "controlled coils of the chart")
	for coil in coils:
		row = rows[coil["[blank]"].replace("Sol.", "Solenoid")]
		require((coil["Connector"], coil["Coil Wire Color"], coil["Driver Transistor"].removesuffix(" - UPT")) == (f"A3{row['connector']}", row["wire color"], row["transistor"]), f"{row['code']}: the chart's tables disagree")


def output_wiring(root: Path) -> dict[str, dict[str, Any]]:
	"""Driver wiring by printed code, L01-L36 and Sol. 1-8, joined with the solenoid table."""
	check_chart_against_factory(root)
	coils = {row["[blank]"]: row for row in chart_table(root, "Solenoids", CHART_EXCERPT)}
	result: dict[str, dict[str, Any]] = {}
	for row in chart_table(root, "Lamps and solenoids", CHART_EXCERPT):
		if row["code"] == "[blank]":
			continue
		code = row["code"].replace("Solenoid", "Sol.")
		wiring = {"board": "A3 driver board", "driver_transistor": f"{row['transistor']} ({row['transistor type']})", "control_connection": f"A3{row['connector']}", "control_wire": row["wire color"]}
		coil = coils.get(code)
		if coil:
			wiring["power_wire"] = coil["Power Wire"]
		result[code] = {"printed": row["description"], "wiring": wiring, "part": coil["Coil Type"] if coil else None}
	return result


def build_inputs(root: Path, measured: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
	chart = switch_wiring(root)
	inputs = []

	def finish(entry: dict[str, Any], spatial: dict[str, Any]) -> None:
		address = entry["binding"]["device"]
		if address in chart:
			entry["wiring"] = chart[address]["wiring"]
			if chart[address]["own"] != "[blank]" and address != 4:
				entry["physical"]["notes"] += f" Chart: \"{chart[address]['printed']}\", the switch's own wire {chart[address]['own']}."
		entry["spatial"] = spatial
		inputs.append(entry)

	for address in [*range(-8, 0), *(10 * line + strobe for line in range(8) for strobe in range(8)), *range(81, 89)]:
		printed = f"SW.{address:02}" if address in chart else None
		if address in TARGETS:
			identifier, label, card, place = TARGETS[address]
			refs = (CHART, MATRIX, RUNTIME, SCRIPT, CORPUS, CORE, ABOVE, *((ACES_SWITCHES,) if address >= 50 else ()))
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, f"The {card}, {place}. Closes when the target drops and stays closed until the reset coil has raised it. 500 points, or 5,000 while lamp {RANK_LAMP[address]} is lit.", printed)
			entry["normally_closed"] = False
			spatial = located(identifier, "sensor", [f"sw{address}"], root, measured)
			spatial["placements"][0]["id"] = published_placement(f"sw{address}")
			finish(entry, spatial)
		elif address in PLAYFIELD_SWITCHES:
			identifier, label, objects, notes = PLAYFIELD_SWITCHES[address]
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME, SCRIPT, CORPUS, BELOW) if address == 66 else (CHART, MATRIX, RUNTIME, SCRIPT, CORPUS, CORE, ABOVE, *((BELOW, GUIDE) if address in (10, 40) else ()))
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **({"quantity": len(objects)} if len(objects) > 1 else {}))
			entry["normally_closed"] = False
			if address == 66:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J7-1", "return_component": "direct input, closed to ground"}
			spatial = located(identifier, "sensor", objects, root, measured)
			if address == 40:
				anchored({"placements": spatial["placements"][-1:]}, GUIDE, BELOW)
			if address != 66:
				for name, placement in zip(objects, spatial["placements"]):
					placement["id"] = published_placement(name)
			finish(entry, spatial)
		elif address in CABINET_SWITCHES:
			identifier, label, role, location, notes = CABINET_SWITCHES[address]
			refs = {4: (MATRIX, CHART, CORE, SWITCH_BOARD, LIBRARY, GUIDE, RUNTIME, BELOW), 56: (CORE, GAME, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME), 76: (CORE, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME),
				82: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME), 84: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME)}.get(address, (CHART, MATRIX, CORE, LIBRARY, GUIDE, RUNTIME))
			physical: dict[str, Any] = {"location": location, "switch_type": "tilt" if address in (4, 76) else "button" if address in (0, 3, 56, 82, 84) else "other"}
			if address in (4, 76):
				physical["quantity"] = 2
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **physical)
			entry["normally_closed"] = address == 76
			entry["roles"] = [role]
			if address == 76:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J6-2", "return_component": "direct input, held to ground"}
			if address == 4:
				x, y = under_playfield_parts(root)["weighted tilt switch, contacts"]
				finish(entry, {"status": "validated", "placements": [{"id": f"{identifier}.sensor", "role": "sensor", "space": "playfield", "x": x, "y": y, "provenance": provenance(BELOW, TABLE)}]})
			else:
				finish(entry, not_applicable("cabinet_or_service", *refs))
		else:
			if address in chart:
				drawn = (MATRIX,) if address < 70 else ()
				label, notes, refs = f"Unfitted Matrix Position {address:02}", "The chart prints \"Not Used\"" + (", and the factory sheet draws the place without a type or a name." if drawn else "."), (CHART, *drawn, CORE, RUNTIME)
			elif address >= 0 and address % 10 == 5:
				label, notes, refs = f"Unfitted Strobe 5 Position {address:02}", "The CPU reads strobe 5, but the factory drawing of the CPU board marks it Not Used, and neither the game's matrix sheet nor the chart has such a row.", (SWITCH_BOARD, MATRIX, GUIDE, CHART, CORE)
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
				refs = (*refs, RUNTIME)
			kind = "switch" if address in chart else "virtual"
			finish(device(dead_id(SWITCH, address), label, kind, SWITCH, address, "unused", refs, notes, printed), not_applicable("unused" if kind == "switch" else "virtual", *refs))
	for address in range(1, 25):
		number = PRINTED_DIP[address]
		if number <= 8:
			chute, weight = (1, 1 << (number - 1)) if number < 5 else (2, 1 << (number - 5))
			label, meaning = f"S{number} Coin Chute {chute} Price, Value {weight}", f"The four switches of chute {chute} add up to a price setting 0-15; the knowledge note lists the credits per coin for each." + (" Without effect while S19 is on." if chute == 2 else "")
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME)
		elif number in GAME_OPTIONS:
			label, meaning = f"S{number} {GAME_OPTIONS[number][0]}", GAME_OPTIONS[number][1]
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME)
		else:
			label, meaning, refs = f"S{number} Unassigned Option Switch", "Fitted on the CPU board but without a function in System 1 games.", (CORE, GUIDE)
		entry = device(f"dip.cpu-{address}", label, "dip_switch", DIP, address, "used" if number in GAME_OPTIONS or number <= 8 else "unused", refs, meaning, f"S{number}", location="CPU board", switch_type="dip")
		entry["spatial"] = not_applicable("dip_switch", *refs)
		inputs.append(entry)
	inputs.extend(hard_wired_contacts(root, measured))
	return inputs


def hard_wired_contacts(root: Path, measured: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
	"""The contacts that switch the bumpers, the kicking rubber and the flipper windings without the CPU."""
	own = " A 24 V contact in the coil's own circuit. The CPU does not read it and PinMAME has no address for it; the binding is this record's own."
	bumper = "Closes when the ball presses the bumper's skirt and fires the coil, if the T and Q relays supply it. Another contact in the same stack, on switch 10, is closed by the moving coil and scores."
	stack = " Placed at the stack, seen from below, some 0.05 towards the rear from the bumper's axis."
	kicking = "Closes when the ball presses the rubber beside the arm and fires the coil, if the T and Q relays supply it. The arm then closes a scoring contact on switch 40. Either of the two contacts fires the coil."
	stroke = "Normally closed: it bridges the 40 ohm winding, so the coil pulls with the 2.8 ohm winding alone. The crank opens it at the end of the stroke, which puts both windings in series to hold. Nothing reports it; a recreation needs it only as a description. Placed at the contact, seen from below."
	contacts = (
		("switch.pop-bumper-left-firing", "Left Pop Bumper Firing Contact", bumper + stack, ["left bumper contacts"]),
		("switch.pop-bumper-right-firing", "Right Pop Bumper Firing Contact", bumper + stack, ["right bumper contacts"]),
		("switch.kicking-rubber-firing-rear", "Kicking Rubber Firing Contact, Rear", kicking, []),
		("switch.kicking-rubber-firing-front", "Kicking Rubber Firing Contact, Front", kicking, []),
		("switch.left-flipper-end-of-stroke", "Left Flipper End-of-Stroke Contact", stroke, ["left flipper end-of-stroke contact"]),
		("switch.right-flippers-end-of-stroke", "Right Flippers End-of-Stroke Contacts", "One at each of the two flippers. " + stroke, ["lower right flipper end-of-stroke contact", "upper right flipper end-of-stroke contact"]),
	)
	inputs = []
	for number, (identifier, label, notes, objects) in enumerate(contacts, 1):
		flipper = number > 4
		refs = (GUIDE, BELOW) if flipper else (GUIDE, COIL_FEED, BELOW, *((ABOVE,) if number > 2 else ()))
		entry = device(identifier, label, "switch", CONTACT, number, "used", refs, notes + own, switch_type="leaf", quantity=max(1, len(objects)))
		entry["normally_closed"] = flipper
		if objects:
			entry["spatial"] = located(identifier, "sensor", objects, root, measured)
		else:
			x, y = kicking_rubber_contacts(root)[KICKING_CONTACTS[identifier]]["point"]
			entry["spatial"] = {"status": "validated", "placements": [{"id": f"{identifier}.sensor", "role": "sensor", "space": "playfield", "x": x, "y": y, "provenance": provenance(ABOVE, BELOW)}]}
		inputs.append(entry)
	return inputs


def build_outputs(root: Path, measured: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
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
			identifier, label, notes = SOLENOIDS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORPUS, CORE, GUIDE) + ((BELOW,) if address in (1, 6, 7, 8) else ()) + ((ACES_COIL,) if address == 8 else ())
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, notes + (RESET_NOTE if address in SOLENOID_BANK else ""), f"Sol. {address}")
			if address in SOLENOID_BANK:
				spatial = coil_from_below(identifier, root)
			elif address == 1:
				spatial = coil_from_below(identifier, root)
			else:
				entry["physical"]["location"] = "lower cabinet"
				entry["roles"] = ["cabinet.knocker" if address == 2 else "cabinet.sound"]
				spatial = not_applicable("cabinet_or_service", GUIDE, CHART)
			add(entry, f"Sol. {address}", spatial)
		elif address == 17:
			refs = (CORE, RUNTIME, SCRIPT)
			add(device("signal.game-on", "Game On", "virtual", SOLENOID, address, "used", refs, "Computed by PinMAME: on while lamp 1 (Q relay) is on and lamp 2 (T relay) is off, that is during a game without a tilt, and also in bookkeeping. PinMAME updates it with every change of the two lamps, so it repeats their drop-outs at a serve; the short pulse of both relays at power-up does not raise it. It enables the flipper states at 45-48. There is no driver or load behind it."), None, not_applicable("virtual", *refs))
		elif address in FLIPPERS:
			identifier, label, pivots, twin = FLIPPERS[address]
			refs = (CHART, COIL_FEED, GUIDE, SCRIPT, CORPUS, CORE_LIBRARY, COMMON, CORE, RUNTIME, TABLE)
			button = "right button (82)" if address == 46 else "left button (84)"
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, ("Two coils, one for the lower right and one for the short upper flipper, on the same button line. " if len(pivots) > 1 else "")
				+ f"Each coil has a 2.8 ohm winding to pull and a 40 ohm winding to hold. No transistor drives it: the {button} closes the circuit, whose power comes through the contacts of the T and Q relays, so the flipper is dead between games and after a tilt. PinMAME raises {twin} and {address} together while the button is held and solenoid 17 is on, and the table's script moves the flipper from {address}. Neither number reports one winding. Placed at the pivot it turns; the coil sits beside it.", part_number="A-17875", quantity=len(pivots))
			entry["wiring"] = {"board": "Uncontrolled, bottom board harness", "control_connection": "A6J5-5" if address == 46 else "A6J5-4", "control_wire": "Pur-Blk" if address == 46 else "Grn-Blk", "power_wire": "Brn-Blk"}
			add(entry, None, anchored(located(identifier, "effect", pivots, root, measured), SCRIPT, GUIDE, BELOW))
		elif address in (45, 47):
			identifier, label, _, _ = FLIPPERS[address + 1]
			refs = (COMMON, CORE, CORE_LIBRARY, RUNTIME)
			add(device(f"signal.{'right' if address == 45 else 'left'}-flipper-{address}", f"{label}, Second Output", "virtual", SOLENOID, address, "used", refs,
				f"PinMAME raises it together with {address + 1} ({identifier}) from the cabinet button. It is a copy, not a second coil or a winding of its own."), None, not_applicable("virtual", *refs))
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
			entry = device(identifier, label, "relay", LAMP, address, "used", (CHART, DRIVER_BOARD, GUIDE, COIL_FEED, LAMP_FEED, BOTTOM_BOARD, LIGHT_BOX, RUNTIME, CORE, BELOW), notes, code)
			entry["roles"] = ["internal.relay"]
			add(entry, code, not_applicable("internal_nonvisual", GUIDE, CHART))
		elif address == KINGS_RESET:
			refs = (CHART, DRIVER_BOARD, COIL_FEED, GUIDE, RUNTIME, CORE, SCRIPT, CORPUS, BELOW)
			add(device(BANKS["kings"]["reset"], "Kings Drop Target Reset", "coil", LAMP, address, "used", refs, "Raises the four kings at once. Driven from a lamp output: the lamp transistor is the pre-driver of a 2N5875 power transistor under the playfield. The chart prints the pre-driver as MPS-U45 in one table and MPS-A13 in the other; the factory's driver board drawing has MPS-A13. Its power, through a 2 A slow-blow fuse on the playfield, comes on the brown-black wire of the flippers and bumpers, so the coil can only pull while the Q relay is on and the T relay is off, which is when solenoid 17 is on. The ROM fires it only then. The other three resets are not on that wire." + RESET_NOTE, code), code, coil_from_below(BANKS["kings"]["reset"], root))
			outputs[-1]["wiring"] = {**outputs[-1]["wiring"], "driver_transistor": f"Q{address} pre-driver (MPS-A13), 2N5875 under the playfield"}
		elif address == 3:
			refs = (CHART, DRIVER_BOARD, LIGHT_BOX, BOTTOM_BOARD, RUNTIME, GUIDE)
			entry = device("lamp.high-game-to-date", "High Game to Date", "lamp", LAMP, address, "used", refs, "Backglass legend, lit while the displays show the high score between games. Its 6 V DC does not pass the T relay, so a tilt does not darken it. The legend cannot be made out in the available photographs of the glass, and the table has no light for it.", code, location="backbox")
			entry["roles"] = ["cabinet.backglass"]
			add(entry, code, not_applicable("cabinet_or_service", CHART, RUNTIME))
		elif address in LAMPS:
			identifier, label, notes = LAMPS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORPUS, ABOVE, BACK) + ((LIT_GLASS, GUIDE, LIGHT_BOX, BOTTOM_BOARD) if address == 4 else ())
			add(device(identifier, label, "lamp", LAMP, address, "used", refs, notes, code, **({"quantity": 2} if address == 4 else {})), code, located(identifier, "emitter", [f"l{address}"], root, measured))
		elif address in SPOT_FLAGS:
			require(chart[code]["printed"] == "Not Used", f"{code}: the chart names a load")
			rank, lamp = SPOT_FLAGS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, ABOVE)
			add(device(f"lamp.unresolved-{address}", f"Spotted Rank Flag: {rank.title()}", "virtual", LAMP, address, "used", refs,
				f"On for the whole of a ball that spots the {rank}, together with lamp {lamp}; unlike that lamp it does not come on when the rank is merely completed. The driver board has transistor {chart[code]['wiring']['driver_transistor'].split(' ')[0]} here, but the chart prints \"Not Used\", and the playfield has no insert left, so nothing lights. The ID dates from the time when the function was open and stays, because tables bind to it.", code), None, not_applicable("virtual", *refs))
		else:
			if address <= 36:
				require(chart[code]["printed"] == "Not Used", f"{code}: the chart names a load")
				refs, notes = (CHART, DRIVER_BOARD, ABOVE, RUNTIME), "The chart prints \"Not Used\", and each of the 21 playfield inserts belongs to another output. The ROM raises the address in its lamp test."
				if address in runtime.CELL_62_LAMPS:
					notes += f" In play it does so only if the host closes switch {runtime.LAMP_CELL}, a position the machine does not fit: the ROM then lights most of its lamps at once. The machine has no switch there that could do so."
			elif address <= 44:
				refs, notes = (INPUT_BOARD, DRIVER_BOARD, CORE, RUNTIME), "The CPU can write this bit and the lamp test raises it, but the factory drawing marks its strobe Not Used and the driver board stops at 36 lamps."
			else:
				refs, notes = (CORE, PROFILE), "Tail of the emulator's lamp matrix; the System 1 driver never sets it."
			kind = "lamp" if address <= 36 else "virtual"
			add(device(dead_id(LAMP, address), f"Unfitted Lamp Address {address}", kind, LAMP, address, "unused", refs, notes, code if address <= 36 else None), code if address <= 36 else None, not_applicable("unused" if kind == "lamp" else "virtual", *refs))
	outputs.extend(hard_wired(root, measured))
	outputs.extend(general_illumination(root))
	return outputs


def hard_wired(root: Path, measured: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
	"""The coils and backglass legends that no CPU output drives."""
	own = " No driver and no PinMAME address belong to it; the binding is this record's own."
	switched = " Dead between games and after a tilt: its supply passes the contacts of the T and Q relays. A recreation fires it itself while solenoid 17 is on."
	bumper = "The bumper's skirt closes a contact that fires the coil. Placed at the bumper, around whose axis it sits."
	coils = (
		("coil.pop-bumper-left", "Left Pop Bumper", "A-1496", bumper, (CHART, GUIDE, COIL_FEED, TABLE, ABOVE, BACK, BELOW)),
		("coil.pop-bumper-right", "Right Pop Bumper", "A-1496", bumper, (CHART, GUIDE, COIL_FEED, TABLE, ABOVE, BACK, BELOW)),
		("coil.kicking-rubber", "Kicking Rubber", "A-5194", "Two leaf switches behind the rubber fire it. Placed at the coil, which hangs under the playfield beside the left triangle.", (CHART, GUIDE, COIL_FEED, BELOW)),
		("coil.coin-lockout", "Coin Lockout", "A-16890", "Wired straight to ground, so it is powered whenever the machine is on, a tilt included.", (CHART, BOTTOM_BOARD)),
	)
	outputs = []
	for number, (identifier, label, part, notes, refs) in enumerate(coils, 1):
		lockout = identifier == "coil.coin-lockout"
		entry = device(identifier, label, "coil", DIRECT, number, "used", refs, notes + ("" if lockout else switched) + own, part_number=part, quantity=1, **({"location": "coin door"} if lockout else {}))
		if lockout:
			entry["roles"] = ["cabinet.coin-door"]
			entry["wiring"] = {"board": "Uncontrolled, bottom board harness", "power_connection": "A6J1-11", "power_wire": "Red", "return_component": "ground"}
			entry["spatial"] = not_applicable("cabinet_or_service", CHART, BOTTOM_BOARD)
		else:
			entry["wiring"] = {"board": "Uncontrolled, playfield harness", "power_wire": "Brn-Blk"}
			entry["spatial"] = coil_from_below(identifier, root) if identifier in COILS_FROM_BELOW else anchored(located(identifier, "effect", [f"Bumper{number}"], root, measured), GUIDE, BELOW)
		outputs.append(entry)
	legends = (
		("lamp.ball-in-play-legend", "Ball in Play Legend", "A6J3-15", "Pur-Red", "red-green-green", "Lit during a game, while the Q relay is on (lamp output 1)."),
		("lamp.game-over-legend", "Game Over Legend", "A6J3-1", "Yel-Blk", "orange-blue-blue", "Lit between games, while the Q relay is off (lamp output 1). The common factory drawing of the light box gives it a #455 bulb, which blinks by itself; whether this game left the factory with one is not known. The match legend hangs on the same wire."),
		("lamp.match-legend", "Match Legend", "A6J3-1", "Yel-Blk", "orange-blue-blue", "The glass reads NUMBER TO MATCH. Lit between games, while the Q relay is off (lamp output 1), together with the game over legend on the same wire."),
		("lamp.tilt-legend", "Tilt Legend", "A6J3-10", "Wht-Brn-Blk", "slate-red-red", "Lit while the T relay is on (lamp output 2). The legend cannot be made out in the available photographs of the glass."),
	)
	for number, (identifier, label, connection, wire, drawn, notes) in enumerate(legends, 1):
		refs = (CHART, LIGHT_BOX, GUIDE) + ((LIT_GLASS,) if number < 4 else ())
		entry = device(identifier, label, "lamp", LEGEND, number, "used", refs, notes + f" The wire colour is the chart's; the common factory drawing of the light box, which gives the pin, has {drawn}." + own, location="backbox")
		entry["roles"] = ["cabinet.backglass"]
		entry["wiring"] = {"board": "Bottom board transformer, through a contact of the " + ("T" if number == 4 else "Q") + " relay", "power_connection": connection, "power_wire": wire, "return_connection": "A6J3-13", "return_wire": "Black", "nominal_voltage_v": 6.3, "voltage_type": "ac"}
		entry["spatial"] = not_applicable("cabinet_or_service", CHART, LIGHT_BOX)
		outputs.append(entry)
	return outputs


def general_illumination(root: Path) -> list[dict[str, Any]]:
	"""The three lighting circuits without a controller address."""
	sockets = illumination(root)
	own = " It has no driver and no PinMAME address; the binding is this record's own."

	def circuit(number: int, identifier: str, label: str, refs: tuple[str, ...], notes: str, wiring: dict[str, str], spatial: dict[str, Any], **physical: Any) -> dict[str, Any]:
		return {"id": identifier, "label": label, "kind": "gi", "binding": {"group": ILLUMINATION, "device": number}, "aliases": [], "availability": "used",
			"physical": {**physical, "notes": notes + own}, "wiring": {"board": "Bottom board transformer, uncontrolled", **wiring, "nominal_voltage_v": 6.3, "voltage_type": "ac"},
			"provenance": provenance(*refs), "spatial": spatial}

	def placement(name: str, row: dict[str, Any]) -> dict[str, Any]:
		refs = (TABLE, ABOVE, LIT) if "table_object" in row else (ABOVE, BACK, BELOW)
		return {"id": illumination_id(name), "role": "emitter", "space": "playfield", "x": row["point"][0], "y": row["point"][1], "provenance": provenance(*refs)}

	playfield = circuit(1, "gi.playfield", "Playfield General Illumination", (CHART, GUIDE, BOTTOM_BOARD, ABOVE, BACK, BELOW, LIT, TABLE),
		f"On whenever the machine is on, except during a tilt: its current passes a contact of the T relay, so it is dark while lamp output 2 is on. The {len(sockets)} sockets are counted on photographs. {len(sockets) - len(BUMPER_LAMPS)} stand in round holes of the board, and the underside of a complete game shows a socket behind each; the other round holes of that size hold leaf switches. "
		"The two bumpers have a lamp each: a lit playfield shows both caps glowing, no controlled lamp belongs to them, and a sleeved wire pair of its own leaves each bumper. Bulbs #44 or #47. The wires below are the factory's common bottom board drawing C-19393; the chart prints the same circuit's fused wire as Brn-Red.",
		{"power_connection": "A6P5-1", "power_wire": "Red-Orn-Orn", "return_connection": "A6P4-7", "return_wire": "Black"},
		{"status": "validated", "placements": [placement(name, row) for name, row in sockets.items()]}, location="playfield", quantity=len(sockets))
	backbox = circuit(2, "gi.backbox", "Backbox General Illumination (Name and Scene Lights)", (CHART, GUIDE, BOTTOM_BOARD, LIGHT_BOX),
		"The lamps that light the name and the scene on the backglass. On whenever the machine is on, a tilt included: no relay contact lies in the circuit. The factory drawing of the light box prints no number of lamps. The legends Ball in Play, Game Over, Match and Tilt share its return but are switched by the Q and T relays.",
		{"power_connection": "A6J3-12", "power_wire": "Red", "return_connection": "A6J3-13", "return_wire": "Black"}, not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="backbox")
	coins = circuit(3, "gi.coin-chutes", "Coin Chute Lights", (CHART, BOTTOM_BOARD, LIGHT_BOX),
		"Two lamps behind the coin chutes. They hang on the fuse of the playfield circuit but branch off on the bottom board, before the T relay, so a tilt leaves them on.",
		{"power_connection": "A6J1-7", "power_wire": "Red-Orn-Orn", "return_connection": "A6J1-14", "return_wire": "Black"}, not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="coin door", quantity=2)
	backbox["roles"], coins["roles"] = ["cabinet.backglass"], ["cabinet.coin-door"]
	return [playfield, backbox, coins]


def build_mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> dict[str, Any]:
		return {"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(SCRIPT, CORPUS, RUNTIME, *refs)}

	common = " At rest all targets stand. A struck target drops, closes its switch and stays down. The reset also fires at the start of every ball. The ROM cannot drop a target and has no other sign that the reset worked than the switches opening."
	done = " When the last one is down the ROM adds 5,000 points, lights the rank's bonus lamp and fires the reset coil."
	return [
		mechanism("ten-jacks", "Ten and Jacks, One Reset Group", "drop_target_bank", [BANKS["ten-jacks"]["reset"]], [TARGETS[address][0] for address in BANKS["ten-jacks"]["switches"]],
			"The ten stands alone at the left side, the two jacks left of the centre. One long plate under the playfield carries all three, and one coil raises them together. The ten lights its bonus lamp by itself, the two jacks light theirs. When all three are down, in any order, the ROM adds 5,000 points and fires the coil." + common, CHART, CARD, ABOVE, BELOW),
		mechanism("queens", "Queens, Three-Target Bank", "drop_target_bank", [BANKS["queens"]["reset"]], [TARGETS[address][0] for address in BANKS["queens"]["switches"]], "Three targets in line, right of the centre, numbered from the left." + done + common, CHART, CARD, ABOVE, BELOW),
		mechanism("kings", "Kings, Four-Target Bank", "drop_target_bank", [BANKS["kings"]["reset"]], [TARGETS[address][0] for address in BANKS["kings"]["switches"]], "Four targets in line along the right side, numbered from the rear." + done + " The coil hangs on lamp output 17 and shares the supply of the flippers and bumpers through the contacts of the Q and T relays." + common, CHART, COIL_FEED, CARD, ABOVE, BELOW, GUIDE),
		mechanism("aces-joker", "Aces and Joker, Five-Target Bank", "drop_target_bank", [BANKS["aces"]["reset"]], [TARGETS[address][0] for address in BANKS["aces"]["switches"]], "Five targets in line at the upper left, the joker in the middle, numbered from the left." + done + " The bank also lights the extra ball, and the special with three balls a game." + common, CHART, CARD, ABOVE, BELOW, ACES_SWITCHES),
		mechanism("outhole", "Outhole and Shooter Lane", "kicker", ["coil.outhole"], ["switch.outhole"],
			"One ball and no trough. The ball rests in the outhole behind the apron and closes the switch; at the end of a ball the ROM counts out the bonus and then, if another ball is due, fires the kicker, which throws the ball right into the shooter lane. The player shoots it with a manual plunger; no switch watches the lane. With the ball home, the new ball is set up when the outhole switch opens: that is when the banks are raised and the lamps start afresh. If the outhole is already empty when a game is started, the ROM fires the kicker once and sets up ball 1 without waiting for the switch. A ball that comes home before anything has scored is served again and does not count.", CHART, GUIDE, BELOW),
		mechanism("pop-bumpers", "Two Pop Bumpers", "other", ["coil.pop-bumper-left", "coil.pop-bumper-right"], ["switch.pop-bumper-left-firing", "switch.pop-bumper-right-firing", "switch.pop-bumpers"],
			"One at the upper left, one at the upper right. The skirt closes a contact that fires the bumper's A-1496 coil directly, powered through the contacts of the T and Q relays, so both are dead between games and after a tilt. A second contact, closed by the moving coil, tells the ROM to score. No PinMAME output reports the coils: a recreation fires a bumper itself while solenoid 17 is on.", CHART, GUIDE, COIL_FEED),
		mechanism("kicking-rubber", "Kicking Rubber in the Left Triangle", "other", ["coil.kicking-rubber"], ["switch.kicking-rubber-firing-rear", "switch.kicking-rubber-firing-front", "switch.ten-point-contacts"],
			"The only slingshot. Two leaf switches behind the rubber, on both sides of the arm, fire its A-5194 coil directly; the moving mechanism closes one of the eleven 10-point contacts. Powered like the bumpers. No PinMAME output reports it: a recreation fires it itself while solenoid 17 is on and pulses switch 40. The triangle on the right has rubber with a contact, but no coil.", CHART, GUIDE, COIL_FEED, ABOVE, BELOW),
		mechanism("left-flipper", "Left Flipper", "other", [FLIPPERS[48][0]], ["switch.left-flipper-button", "switch.left-flipper-end-of-stroke"],
			"One lower flipper with a two-winding A-17875 coil, fed directly by the left button and live only while the Q relay is on and the T relay is off.", CHART, GUIDE, COMMON),
		mechanism("right-flippers", "Right Flippers (Lower and Upper)", "other", [FLIPPERS[46][0]], ["switch.right-flipper-button", "switch.right-flippers-end-of-stroke"],
			"The lower right flipper and a short upper one in the middle of the upper playfield, moved together by the right button. Each has its own A-17875 coil; the supply is that of the left flipper.", CHART, GUIDE, COMMON),
		mechanism("game-and-tilt-relays", "Game Over (Q) and Tilt (T) Relays", "other", ["relay.game-over-q", "relay.tilt-t"], ["switch.tilt", "switch.slam-tilt"],
			"Q pulls in when the outhole switch opens for the first ball, or about a second after the start if the outhole is empty, and stays in to the end of the game, apart from drop-outs of some 0.02 s at a later serve. It gives the flippers, the bumpers, the kicking rubber and the reset coil of the kings their power and switches the backglass legends. A tilt pulls T in. T's contacts cut the flippers, the bumpers, the kicking rubber, the reset coil of the kings, the controlled playfield lamps and the playfield's general illumination, and nothing scores. With option S12 on the outhole kicker keeps its supply: the ROM pulses it while the tilted ball lies in the outhole, and lets T go when the outhole switch opens, just before it raises the banks. With S12 off the game ends at once: T and Q both drop within a few hundredths of a second, and the ball that then reaches the outhole is not kicked. Opening a slam contact ends the game too, with match and high-score awards as usual; Q drops about a second and a half later. The ROM goes on publishing the lamps it wants lit during a tilt, so a recreation must darken all playfield lamps itself while lamp 2 is on, but not the High Game to Date and Shoot Again legends of the backglass, which have a direct feed.", GUIDE, CHART, COIL_FEED, LAMP_FEED, BOTTOM_BOARD, LIGHT_BOX),
	]


def build_sources(root: Path) -> list[dict[str, Any]]:
	def excerpt(name: str, locator: str) -> dict[str, Any]:
		path = EXCERPTS / f"{name}.md"
		return {"id": name, "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, 2026-12-23", "reviewed": True}

	runs = load_json(root / RUNS_PATH)
	core = f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/"
	external = f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}"
	artifacts = f"external:pinmame-review-artifacts/{MACHINE_ID}"

	def photo(identifier: str, name: str, uri: str, locator: str, attribution: str, acquired: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": "human_review", "uri": uri, "sha256": RETAINED[f"photos/{name}"], "locator": f"{locator} Retained as {artifacts}/photos/{name}.",
			"original_filename": uri.rsplit("/", 1)[-1] if uri.endswith(".jpg") else name, "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": attribution, "acquired_at": acquired, **({"excerpts": list(excerpts)} if excerpts else {})}

	def ipdb(identifier: str, picture: int, image: int, name: str, title: str, photographer: str, acquired: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, name, f"https://www.ipdb.org/images/1306/image-{image}.jpg", f"IPDB machine 1306 (https://www.ipdb.org/machine.cgi?id=1306), picture {picture}, {title}", f"{photographer}, hosted by the Internet Pinball Database", acquired, *excerpts)

	def drawing(identifier: str, name: str, locator: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		original = name.removeprefix("pinrepair-")
		return {"id": identifier, "kind": "manual", "uri": f"http://www.pinrepair.com/sys1/{original}", "sha256": RETAINED[f"web/{name}"], "locator": f"{locator} Retained as {artifacts}/web/{name}.",
			"original_filename": original, "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "D. Gottlieb & Co., reproduced by PinRepair", "acquired_at": "2026-12-23T17:04:00Z", **({"excerpts": list(excerpts)} if excerpts else {})}

	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	old_mame = {"license": "PinMAME old MAME license: the file carries no BSD-3-Clause marker (pinned LICENSE)", "attribution": "PinMAME contributors"}
	pinside = "https://pinside.com/pinball/machine/joker-poker/gallery?image_category=shopout"
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": core + "gts1.c", "revision": REVISION, "sha256": "371af3b41e0ece017b4b0734c43565e0d9ffa70d1af42acb43583353e0e0c7ee",
			"locator": "GTS1_sw2m, port_w, lamp_w, GTS1_vblank, SWITCH_UPDATE and the GTS1C machine", **old_mame},
		{"id": COMMON, "kind": "pinmame_core", "uri": core + "core.c", "revision": REVISION, "sha256": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
			"locator": "core_updateSw, core_getSol, core_getSw and core_getDip", **old_mame},
		{"id": GAME, "kind": "pinmame_core", "uri": core + "gts1games.c", "revision": REVISION, "sha256": "1693527852b4d66e6a83d91f9b37d99b25d209c2196634d2c7920905bb1dc7c0",
			"locator": "sys1_disp; INIT_S1(jokrpokr, sys1_disp); 417.cpu; CORE_CLONEDEFNV(jokrpokr, gts1, \"Joker Poker\", 1978, \"Gottlieb\", gl_mGTS1C, GAME_USES_CHIMES)", **old_mame},
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "locator": "PinmameGetGames", **bsd},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts1.json", "revision": "repository", "locator": "Address rules and notes of the System 1 profile", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": CHART, "kind": "manual", "uri": f"http://www.pinballrebel.com/pinball/cards/Tech_Charts/{CHART_FILE}", "sha256": CHART_SHA256, "revision": "undated",
			"locator": f"One page: fuse list, switch matrix, lamps and solenoids. An enthusiast's chart redrawn from the factory documents, not a factory print. IPDB lists the factory manual but withholds it for copyright; the curator script checks every switch, wire and pin of the chart against the manual's switch matrix sheet and every driver against the driver board drawing, both of which the repair guide reproduces. Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/{CHART_FILE}.",
			"original_filename": CHART_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Inkochnito (www.inkochnito.nl), hosted by Pinball Rebel", "acquired_at": "2026-10-21T20:55:12.959281Z",
			"excerpts": [excerpt("technical-chart", "The whole page")]},
		drawing(MATRIX, "s1jokpokersw1.jpg", "Sheet \"SWITCH MATRIX\" of the Joker Poker manual, photographed: every fitted switch with its strobe, return, pins, wires and diode.", excerpt("factory-drawings", "Section \"Joker Poker switch matrix\"")),
		{"id": GUIDE, "kind": "human_review", "uri": "http://www.pinrepair.com/sys1/", "sha256": RETAINED["web/pinrepair-sys1.html"], "locator": f"Gottlieb System 1 repair guide. Retained as {artifacts}/web/pinrepair-sys1.html.",
			"license": "NOASSERTION", "attribution": "PinRepair (Clay Harrell)", "acquired_at": "2026-12-23T14:20:00Z", "excerpts": [excerpt("pinrepair-system-1", "Boards, relays, slam and tilt switches, option switches, bookkeeping and coils")]},
		drawing(DRIVER_BOARD, "driver2.gif", "Schematic diagram PB00-X111 issue 2 of the master driver board: transistor, type and pin of all 44 outputs.", excerpt("factory-drawings", "Section \"Master driver board\"")),
		drawing(SWITCH_BOARD, "pinrepair-cpu3.gif", "Schematic diagram PB00-X101 issue 1 of the control board, page 2: strobes, returns and their pins.", excerpt("factory-drawings", "Section \"Control board, switch matrix\"")),
		drawing(INPUT_BOARD, "pinrepair-cpu4.gif", "The same drawing, page 3: direct inputs, lamp data strobes and option switches.", excerpt("factory-drawings", "The section on page 3 of the control board drawing")),
		drawing(COIL_FEED, "pinrepair-s1coils2.gif", "Bumper, kicking rubber and flipper circuit with the T and Q contacts, common to System 1.", excerpt("factory-drawings", "Section \"Relay contacts\", s1coils2.gif")),
		drawing(LAMP_FEED, "pinrepair-s1lamps.gif", "Controlled-lamp circuit with the T contact, common to System 1.", excerpt("factory-drawings", "Section \"Relay contacts\", s1lamps.gif")),
		drawing(BOTTOM_BOARD, "bottom1.gif", "Bottom board schematic C-19393, common to System 1: the 6 V DC and 25 V DC supplies and where they go.", excerpt("factory-drawings", "Section \"Bottom board and light box\", C-19393")),
		drawing(LIGHT_BOX, "bottom2.gif", "Bottom board and light box schematic C-19410, common to System 1: the backglass legends, their feeds and their bulbs.", excerpt("factory-drawings", "Section \"Bottom board and light box\", C-19410")),
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{external}/extracted/script.vbs", "sha256": SCRIPT_SHA256, "revision": "1.1", "known_working": False,
			"locator": "Switch, solenoid and lamp bindings and the drop-target banks. The retained table itself has not been played for this record", "license": "NOASSERTION", "attribution": "Goldchicco, 32assassin, BorgDogs", "acquired_at": "2026-10-21T20:55:40.579381Z",
			"excerpts": [excerpt("vpx-runtime", "Bindings of the retained script")]},
		{"id": CORPUS, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/Joker%20Poker%20%28Gottlieb%201978%29%201.1.vbs", "revision": CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256, "known_working": True,
			"locator": f"The same script in the pinned corpus of known-working scripts. Apart from white space it differs from the retained one in the apostrophes of a comment and in one flipper-physics line; all switch, solenoid and lamp bindings are the same. Retained as {external}/corpus/script.vbs.", "license": "NOASSERTION", "attribution": "Goldchicco, 32assassin, BorgDogs; vpxtable_scripts contributors",
			"excerpts": [excerpt("corpus-script", "Bindings, with the lines of the pinned file")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{external}/{TABLE_FILE.replace(' ', '%20')}", "sha256": TABLE_SHA256, "revision": "1.1",
			"locator": f"Bounds left=0 top=0 right=952 bottom=1927; coordinates are x/952 and y/1927. Extracted with vpxtool git:v0.33.3: {EXTRACTED_FILES} files, {EXTRACTED_BYTES} bytes, manifest SHA-256 {MANIFEST_SHA256}.",
			"original_filename": TABLE_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "Goldchicco, 32assassin, BorgDogs", "acquired_at": "2026-10-21T20:55:39.918939Z"},
		{"id": LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/gts1.vbs", "sha256": LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "Switch and solenoid constants, key handlers", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt("gts1-library", "Constants and flipper keys")]},
		{"id": CORE_LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/core.vbs", "sha256": CORE_LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "cvpmDropTarget, cvpmBallStack and the flipper callback numbers the table relies on", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt("core-library", "Ball stack, drop targets, game-on switch and flipper callbacks")]},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATH.as_posix()}", "sha256": sha256(root / RUNTIME_PATH), "revision": REVISION,
			"locator": f"{len(runs['runs'])} harness runs of jokrpokr, listed with their digests in {RUNS_PATH.as_posix()} beside that of the folder's manifest.json, and retained under external:runtime-evidence/{MACHINE_ID}: switch, lamp and solenoid tests, scoring, spotted ranks, award rules, option switches and coin settings. {runs['rom_note']}",
			"license": "MIT", "attribution": "Generated locally from pinned PinMAME and an authorized ROM; ROM files are not redistributed"},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1306", "sha256": RETAINED["ipdb-1306-page.json"], "source_id": "ipdb:1306",
			"locator": f"D. Gottlieb & Company, model 417 SS, June 1978, System 1, 4 players, 9,280 units; design Ed Krynski, art Gordon Morison; 3 flippers, 2 pop bumpers, 1 slingshot, drop targets in banks of 3, 3, 4 and 5, 1 standup target; \"The '10' and 'J' drop targets are reset by the same coil\"; 3 chimes and a knocker. PinMAME's source comment dates it 08/1978, which IPDB corrected from Gottlieb documents. Retained as {artifacts}/ipdb-1306-page.json.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "acquired_at": "2026-10-21T20:55:33.888Z"},
		ipdb(CARD, 32831, 22, "ipdb-1306-image-22.jpg", "factory instruction card B-18450 and the replay card on the apron.", "Jim Palson", "2026-12-23T17:09:15Z", excerpt("instruction-card", "Both cards")),
		ipdb(GLASS, 12959, 12, "ipdb-1306-12959-backglass.jpg", "backglass with the five display windows.", "Bill Dempski", "2026-10-21T21:12:44.364Z", excerpt("backbox-photos", "Display windows, legends and boards")),
		ipdb(LIT_GLASS, 48617, 33, "ipdb-1306-image-33.jpg", "the lit backglass with its legends.", "Jean-Pierre Renault", "2026-12-23T17:08:53Z"),
		ipdb(BACKBOX, 12958, 11, "ipdb-1306-12958-inside-backbox.jpg", "the boards in the backbox.", "Bill Dempski", "2026-10-21T20:58:19.117Z"),
		ipdb(ABOVE, 47848, 27, "ipdb-1306-image-27.jpg", "an unused bare playfield from above.", "Mark Clayton", "2026-12-23T17:19:03Z", excerpt("playfield-photos", "Legends, cards, holes and parts in the photographs from above and below")),
		ipdb(BACK, 47849, 28, "ipdb-1306-image-28.jpg", "the back of the same playfield.", "Mark Clayton", "2026-12-23T17:08:54Z"),
		ipdb(LIT, 32830, 18, "ipdb-1306-32830-illuminated-playfield.jpg", "a complete playfield with its lamps on.", "Jim Palson", "2026-10-21T20:58:16.898Z"),
		ipdb(BELOW, 32832, 19, "ipdb-1306-32832-under-playfield.jpg", "underside of a complete game.", "Jim Palson", "2026-10-21T20:58:17Z", excerpt("playfield-photos", "Section \"From below\"")),
		photo(ACES_SWITCHES, "pinside-shopout-3.jpg", pinside, "Pinside gallery image 1995090: the five switches of the aces' bank from below, with the colours of their leads.", "Pinside gallery contributor", "2026-10-21T21:02:23Z"),
		photo(ACES_COIL, "pinside-shopout-4.jpg", pinside, "Pinside gallery image 1995089: the reset coil of the aces' bank, marked A-17891.", "Pinside gallery contributor", "2026-10-21T21:02:23Z"),
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	measured = photo_measurements(root)
	inputs, outputs = build_inputs(root, measured), build_outputs(root, measured)
	check_placements_enclosed(inputs + outputs, root)
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Joker Poker", "manufacturer": "Gottlieb", "year": 1978, "kind": "physical_pinball", "model_number": "417 SS", "ipdb_id": 1306, "opdb_id": "GR9o1-MQjj8",
			"playfield": {"width": 952.0, "height": 1927.0, "units": "vpx", "provenance": provenance(TABLE)}},
		"controller": {"platform": "pinmame.gts1", "hardware_generation": "0x100000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": STATUS, "missing": [], "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
		"drivers": [{"id": "jokrpokr", "clone_of": "gts1", "description": "Joker Poker", "year": "1978", "manufacturer": "Gottlieb", "flags": 0, "physical_compatibility": "identical",
			"variant_notes": "The only Joker Poker driver: game PROM 417.cpu on the System 1 board with chimes. gts1 is the shared system set and not a game. The electromechanical game of the same name is another machine."}],
		"inputs": inputs, "outputs": outputs,
		"displays": [{"id": f"display.{slug}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", GAME, GLASS), "provenance": provenance(GAME, RUNTIME, GLASS)} for index, (slug, label, start, width) in enumerate(DISPLAYS)],
		"mechanisms": build_mechanisms(), "relationships": [], "sources": build_sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}


def build_spatial_report(definition: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	measured, passive = photo_measurements(root), passive_contacts(root)
	objects, photos = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH)
	devices = definition["inputs"] + definition["outputs"]
	openings = {f"{LAMPS[int(name[1:])][0]}.emitter": row for name, row in lamp_openings(root).items()}
	placed = [entry for entry in devices if entry["spatial"]["status"] == "validated"]
	lighting = {illumination_id(name): row for name, row in illumination(root).items()}
	placements = {placement["id"]: placement for entry in placed for placement in entry["spatial"]["placements"]}
	names = {tuple(point): name for name, point in objects.items()}
	used = {identifier: names[(placement["x"], placement["y"])] for identifier, placement in placements.items() if identifier not in openings and identifier not in lighting and (placement["x"], placement["y"]) in names}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 1927.0}, "x": "x/952; 0=left, 1=right", "y": "y/1927; 0=rear/backglass, 1=apron/player"},
		"extraction": {"fail_closed": True, "source_ref": TABLE, "file_count": EXTRACTED_FILES, "total_bytes": EXTRACTED_BYTES, "manifest_sha256": MANIFEST_SHA256, "manifest_uri": f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}/extracted/manifest.json"},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "spatial_candidates_sha256": CANDIDATES_SHA256, "technical_chart_sha256": CHART_SHA256,
			"objects_seed_sha256": sha256(root / OBJECTS_PATH), "photos_seed_sha256": sha256(root / PHOTOS_PATH), **{f"photo_{view}_sha256": photos[view]["sha256"] for view in VIEWS}},
		"placed_device_count": len(placed), "placement_count": len(placements), "not_applicable_device_count": len(devices) - len(placed),
		"photo_check": {"limits": LIMITS, "placements": {identifier: {"table_object": name, **measured[name]} for identifier, name in sorted(used.items())}},
		"table_projections": {f"coil.pop-bumper-{side}.effect": "the axis of the bumper, where the coil pulls the ring down" for side in ("left", "right")}
			| {published_placement("LeftSlingShot"): "the slot of the kicking rubber's arm, which closes the contact below it; the photograph from below shows the arm's mechanism there, but not which of its blades is the scoring contact"}
			| {placement: f"the pivot, which the coil turns; {coil}" for placement, coil in (("signal.left-flipper-48.effect", "the coil itself sits beside it (left flipper coil, under Parts seen from below)"), ("signal.right-flipper-46.effect-1", "the coil itself sits beside it (lower right flipper coil, under Parts seen from below)"), ("signal.right-flipper-46.effect-2", "the coil itself is hidden behind the plate of the aces' reset"))},
		"lamp_openings": openings,
		"photograph_placements": {published_placement(name): f"the leaf switch in {f'the notch behind the {NOTCHES[name]}' if name in NOTCHES else 'its hole'}, measured from above; the table marks the rubber in front of it ({name}), {row['table_rubber']} away" + (f", and the underside shows the switch {row['below']} from here" if "below" in row else "") for name, row in sorted(passive.items())}
			| {f"{identifier}.effect": f"the {part}, measured from below" for identifier, part in COILS_FROM_BELOW.items()}
			| {f"{identifier}.sensor": f"the {name} of the kicking rubber, measured from above in its hole; the underside shows it {kicking_rubber_contacts(root)[name]['below']} from here" for identifier, name in KICKING_CONTACTS.items()}
			| {"switch.outhole.sensor": "the switch of the outhole, measured from below", **{f"switch.pop-bumper-{side}-firing.sensor": f"the contact stack of the {side} bumper, measured from below" for side in ("left", "right")}, **{published_placement(f"{side} bumper contacts"): f"the contact stack of the {side} bumper, which also holds the firing contact" for side in ("left", "right")},
				"switch.left-flipper-end-of-stroke.sensor": "the contact beside the left flipper, measured from below", "switch.right-flippers-end-of-stroke.sensor-1": "the contact beside the lower right flipper, measured from below", "switch.right-flippers-end-of-stroke.sensor-2": "the contact beside the upper right flipper, measured from below"}
			| {"switch.tilt.sensor": "the contacts of the weighted tilt switch, measured from below; the pendulum tilt on the same address hangs in the cabinet"},
		"published_placement_ids": {placement["id"]: entry["id"] for entry in placed for placement in entry["spatial"]["placements"] if not placement["id"].startswith(entry["id"])},
		"under_playfield_parts": under_playfield_parts(root),
		"photograph_controls": {"count": {view: len(pairs) for view, pairs in photo_pairs(root).items()}, "other_than_table_objects": control_residuals(root)},
		"coarse_checks": coarse_checks(root),
		"general_illumination": lighting,
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used playfield device has a placement that agrees with a photograph of a real playfield, or was measured in one, and every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	hashes, limits = report["source_hashes"], report["photo_check"]["limits"]

	def shown(identifier: str) -> str:
		owner = report["published_placement_ids"].get(identifier)
		return f"`{identifier}` of `{owner}`" if owner else f"`{identifier}`"

	lines = ["# Joker Poker (Gottlieb, 1978) spatial audit", "",
		f"Retained VPX SHA-256 `{hashes['table_sha256']}`; script `{hashes['embedded_script_sha256']}`; {report['extraction']['file_count']}-file extraction manifest `{report['extraction']['manifest_sha256']}`.", "",
		"Bounds: `left=0 top=0 right=952 bottom=1927`. Coordinates are x/952 and y/1927, rounded to six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Photograph check", "",
		"No factory location drawing is available, so the positions taken from the table are checked against three photographs of real playfields: an unused bare board from above, the back of the same board, and the underside of a complete game. "
		"Each photograph is fitted with a plane homography ([tool](../../../tools/photo_fit.py)) through parts read in it ([seed](../../../tools/seeds/gottlieb/joker-poker-1978-photos.json)). "
		f"The distances below are normalized; the build stops above {limits['above']} from above, {limits['back']} on the back and {limits['below']} from below. A part that helps to hold a photograph is measured by a fit without it. A drop target is measured from the line of its slot, inside which the targets must also lie in order. "
		"An empty cell means that the part was not read there.", "",
		"| Placement | Table object | From above | On the back | From below |", "| --- | --- | ---: | ---: | ---: |"]
	lines += [f"| {shown(identifier)} | `{row['table_object']}` | {row.get('above', '')} | {row.get('back', '')} | {row.get('below', '')} |" for identifier, row in report["photo_check"]["placements"].items()]
	lines += ["", "## Lamp sockets", "",
		"The table's lights are inserts without a bulb and mark no socket. Each lamp is therefore placed at the opening drilled through the wood behind its insert, where its socket stands, measured on the back of the bare board. No lamp or insert takes part in that fit. It rests on bumpers, flippers, outhole and lane switches and on the board's own outline, which encloses every opening (see Controls). "
		"The insert seen from above, the table's insert and the socket itself in the photograph from below check the result. The sockets seen from below come out as much as 0.01 farther from the middle of that picture, because they stand above the wood. "
		"The 5X lamp is the one whose socket cannot be seen: the mechanism of the ten and jacks covers it. Its opening is as clear as the others.", "",
		"| Placement | x | y | Insert from above | Table's insert | Socket from below |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['point'][0]} | {row['point'][1]} | {row['insert_from_above']} | {row['table_insert']} | {row.get('socket_from_below', 'hidden')} |" for identifier, row in sorted(report["lamp_openings"].items())]
	lines += ["", "## Projections", "", "These devices are placed at a neighbouring part, named with each.", ""] + [f"- {shown(identifier)}: {text}." for identifier, text in report["table_projections"].items()]
	lines += ["", "## Placements taken from a photograph", ""] + [f"- {shown(identifier)}: {text}." for identifier, text in report["photograph_placements"].items()]
	controls = report["photograph_controls"]
	lines += ["", "## Controls", "",
		f"The photograph from above is held by {controls['count']['above']} points: the table objects in the first table, and nail holes and routed corners that can also be seen in the picture the table stretches over its whole playfield (`Playfield.png`). They reach from the rear edge to the notches in front and to both sides. "
		"That fit gives the coordinates of the board's rear corners and front notches, which hold the other two photographs out to their edges, and of the two openings and the step in front, which help to hold the one from below. There a clip covers each rear corner, so that reading is coarser than the others. The build stops if a placement or a lamp opening lies outside the points that hold the photograph it was measured in.",
		"", "Some checks reach beyond the other points that hold the photograph, and are only a coarse confirmation there. " + " ".join(f"{title}: " + ", ".join(f"`{name}`" for name in report["coarse_checks"][view]) + "." for view, title in (("back", "On the back"), ("below", "From below")) if report["coarse_checks"][view]) + " The photograph from above encloses every one of them.", "",
		"The table lists the largest distances between a point that is not a table object and where all the others put it. For a point on the edge that is an extrapolation, since nothing beyond it holds the photograph.", "", "| Photograph | Point | Distance | Enclosed by the others |", "| --- | --- | ---: | --- |"]
	others = controls["other_than_table_objects"]
	lines += [f"| {view} | {name} | {row['distance']} | {'yes' if row['enclosed'] else 'no'} |" for view, rows in others.items() for name, row in sorted(rows.items(), key=lambda item: (-item[1]["distance"], item[0]))[:4]]
	lines += ["", "Points on the edge, which the others do not enclose: " + "; ".join(f"{view}: " + ", ".join(f"`{name}`" for name, row in rows.items() if not row["enclosed"]) for view, rows in others.items()) + "."]
	lines += ["", "## Parts seen from below", "", "Approximate positions of parts that no table object stands for, measured in the photograph of the underside.", "", "| Part | x | y |", "| --- | ---: | ---: |"]
	lines += [f"| {name} | {x} | {y} |" for name, (x, y) in report["under_playfield_parts"].items()]
	lines += ["", "## General illumination", "", "Without a controller address. The holes are measured from above; the same hole on the back and the socket seen from below check them. The two bumper lamps are placed at the table's bumpers.", "", "| Placement | x | y | On the back | From below |", "| --- | ---: | ---: | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['point'][0]} | {row['point'][1]} | {row.get('back', row.get('table_object'))} | {row.get('below', '')} |" for identifier, row in report["general_illumination"].items()]
	return "\n".join([*lines, "", "## Decision", "", report["promotion_decision"], ""])


def check_external_evidence() -> None:
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.spatial import extract_spatial_candidates

	def verify(path: Path, expected: str) -> None:
		require(path.is_file() and sha256(path) == expected, f"missing or changed external evidence: {path}")

	if text := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		root, artwork = Path(text) / VPX_RELATIVE, load_json(ROOT / PHOTOS_PATH)["above"]["artwork"]
		for path, expected in ((TABLE_FILE, TABLE_SHA256), ("extracted/script.vbs", SCRIPT_SHA256), ("spatial-candidates.json", CANDIDATES_SHA256), ("corpus/script.vbs", CORPUS_SCRIPT_SHA256), (artwork["picture"], artwork["sha256"]), ("libraries/gts1.vbs", LIBRARY_SHA256), ("libraries/core.vbs", CORE_LIBRARY_SHA256), ("libraries/VPMKeys.vbs", KEYS_LIBRARY_SHA256)):
			verify(root / path, expected)
		require(check_manifest(root / "extracted", "jokrpokr") == MANIFEST_SHA256, "retained extraction manifest drift")
		points = extract_spatial_candidates(root / "extracted", root / TABLE_FILE, "vpxtool git:v0.33.3")
		actual = {item["name"]: [item["x"], item["y"]] for item in points["objects"]}
		for name, point in load_json(ROOT / OBJECTS_PATH)["objects"].items():
			require(actual.get(name) == point, f"object coordinate drift: {name}: {actual.get(name)} != {point}")
	if text := os.environ.get("PINMAME_MANUALS_ROOT"):
		verify(Path(text) / "by-machine" / MACHINE_ID / CHART_FILE, CHART_SHA256)
	if text := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		for name, expected in RETAINED.items():
			verify(Path(text) / MACHINE_ID / name, expected)


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	definition = build(root)
	report = build_spatial_report(definition, root)
	return {DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), REPORT_PATH: canonical_bytes(report),
		REPORT_MARKDOWN_PATH: render_report(report).encode("utf-8"), KNOWLEDGE_PATH: (root / KNOWLEDGE_SEED_PATH).read_bytes()}


def check(root: Path = ROOT) -> None:
	require(not (root / PARTIAL_PATH).exists(), "a stale partial Joker Poker record exists beside the author-ready one")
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
	print("Joker Poker curation is deterministic")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

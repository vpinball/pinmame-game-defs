"""Deterministic, fail-closed curation of Gottlieb Sinbad (1978, System 1).

Wiring comes from the transcribed technical chart, whose pins and drivers are checked against the factory's
drawings of the common boards, runtime behaviour from the pinned harness runs, and geometry from the retained table and
the photograph of a real playfield it carries. Every placement has to agree with a photograph of another playfield
before it is written.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from typing import Any

import photo_fit
from curate_count_down import DISPLAYS as COUNT_DOWN_DISPLAYS, OPTIONS, PRINTED_DIP, chart_table, not_applicable, provenance, require, sha256
from curate_joker_poker import DRAWN_OUTPUTS, aliases, anchored, control_outline, rounded
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.sinbad.1978"
SLUG = "gottlieb/sinbad-1978"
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
RUNTIME_PATH = Path("evidence/runtime/gts1/sinbad-1978.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CHART_EXCERPT = EXCERPTS / "technical-chart.md"
FACTORY_EXCERPT = EXCERPTS / "factory-drawings.md"

VPX_RELATIVE = Path("gottlieb/sinbad-1978")
TABLE_FILE = "Sinbad (Gottlieb 1978).vpx"
WIDTH, HEIGHT = 952.0, 1974.0
TABLE_SHA256 = "92c8a862987a058da567a6dc0a9ab79a3288a62f0bb40df1c1604ee51f8587e6"
SCRIPT_SHA256 = "141485632ab55afb2f52cc369602edeb7f206261974d9ca6b01dd69e423bb7df"
MANIFEST_SHA256 = "0eee8dbba8547931b08f7c129ad49e3e153871af1f40f4b9b5f11977f97b1cf7"
CANDIDATES_SHA256 = "26696aaca70a412fea633d1d9888066b5b7fd299b86027739934a09adcc3a0f0"
EXTRACTED_FILES, EXTRACTED_BYTES = 1060, 82252867
# The unreviewed record this one replaces.
PARTIAL_SHA256 = "b561656a8607f1f07cc51dfb4e8a49e503127d8310cff52d15966461652558bf"
LIBRARY_SHA256 = "554da222cdff8080854c9bf59ad891fd8f44f2a3013deba4f6f0d62058ca3d78"
KEYS_LIBRARY_SHA256 = "563f599c5d5adf22ac0f9ba8cf2ffe90491fe868b72233f7e7b4960b81e8f4c1"
CORE_LIBRARY_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
CORPUS_FILE, CORPUS_SCRIPT_SHA256 = "Sinbad_1.0.0.vbs", "520bf08fdcdf154db3d25ea8b7efb9429a80e51c45a389faad081bf491cc3f9e"
SECOND_CORPUS_FILE, SECOND_CORPUS_SCRIPT_SHA256 = "Sinbad (Gottlieb 1978) Designone Mod.vbs", "7fdee81a82c9800676495c22a15f89e1ea72a847e5c71023fddbcdc502df0572"
CHART_FILE = "Gottlieb_Sinbad_Tech_Chart.pdf"
CHART_SHA256 = "de74aaecc5f360cedd19cd80f0fddb6571b235ddcb1766a21b763b6660e19d10"
# Retained pages and photographs under review-artifacts/<machine>/.
RETAINED = {
	"ipdb-2159-page.json": "4854127cb2bad5d3822dd7d5824c85922812fd6c0ef392f117b83e1cb2b01ef3",
	"web/pinrepair-sys1.html": "d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a",
	"web/driver2.gif": "9965ab4534c969bd0e9ca3b1508fc22961b65223424147d975a6f2efbe76345e",
	"web/pinrepair-cpu3.gif": "b588e3cf8ba9694d35397dc48a6a1fdfb805fccbb9e97c117807ff3886f402ac",
	"web/pinrepair-cpu4.gif": "26328afccc4fd9cd86f1f718701e5d60982f75afd249c15506b1769cbba58a68",
	"web/pinrepair-s1coils2.gif": "029a5dd89d7790c95857d1cbb502c5d4a05958062834156570c413dec032f523",
	"web/pinrepair-s1lamps.gif": "edb96d8322cac69c4f48dfaad5574fcb4e12bbd0764cd2dec3f74e8a107737fe",
	"web/bottom1.gif": "76d21b21fff25a02616ef426809625e627265d6b18675ca4ac06d821e9e06cb6",
	"web/bottom2.gif": "23d85cd042fd9f06d4d1e3cb2739e8220c734c542f329236b9830128dbd07b96",
	"photos/ipdb-image-5.jpg": "020322dabab2e16a6fd7f04b7793f473ab37cbb3a03ca2cc36177ebdbe729a1e",
	"photos/ipdb-image-8.jpg": "268faaead691c337cab0618f8a5893131c8503c590340b464d9dfc19a71d256b",
	"photos/ipdb-image-10.jpg": "98405eeab61cb8fa4f18d69dea439c9b2a54171fed2d9f593eadbe5a68e737f7",
	"photos/ipdb-image-20.jpg": "3cd950028437df81d5e99eee27910e2792d8c4d4b7a59509ad4ae98ebec50a5e",
	"photos/ipdb-image-23.jpg": "68a2e2e4b26b22a86453429c16a755324e3c33336fece79c574a1d50754c4efc",
	"photos/ipdb-image-24.jpg": "905aa046480c911e81154acc41a3c37dab5bd1e28dc20232cf5abbb4b108b317",
	"photos/ipdb-image-27.jpg": "5e437c79023d763a1a5c5c775828e64f5b4de0cbceaae858a068aa43dc7bee91",
	"photos/ipdb-image-28.jpg": "254764ce652ae9cee8ad26df061996713c18f53ea9b9b6e9f61898b5756f024f",
	"photos/ipdb-image-29.jpg": "cfadd838fd7ff762e22609962a927ef44f0efafc0dd44070b2fc67c809d4aa4a",
	"pinside/t2-pinside_forum_3914387_6b879c1c3497.jpg": "b3e3f680ec3e99ca9171c818b95d65ea4c88011dde846af36c7b1c13e85acffd",
	"pinside/t2-pinside_forum_3924745_bcfc9ec22654.jpg": "ae9863874b71007f4ef181fc2e42b5d1e8b3bba0321d5632bb3c6790f9c34998",
	"pinside/t2-pinside_forum_3934717_f2f596eb651d.jpg": "a6b29b187c0776366fb8ac27235246d63e78bc6ef66461e36f24768680e5ce3d",
	"pinside/t2-pinside_forum_3981787_fd088384adbf.jpg": "691fbe6827f388b272fbc2713af2baa0131cfee0d7bc6bc7e13c8a0d4c096a89",
	"pinside/g-pinside_archive_403_7c61b798e253.jpg": "3bb9622409d2567c514933500a0b5540b97298c8fe1fbfea64a2a5fd69c03e50",
	"pinside/g-pinside_archive_403_8294090050d8.jpg": "e1218151a634e80886cc0a74270f27c62b476811d6218708dafc618048f59d23",
	"pinside/g-pinside_archive_403_a196255532e6.jpg": "626fc8fd235034e7ccbd2441eb309d8d8f7efbfe0beed74d2799cab668f32cf3",
	"pinside/g-pinside_archive_403_a7bbfa902c85.jpg": "17d336a19e2a8d538739dd892df8b5ced28177dd6704583e2623dc2ce09dee1c",
	"pinside/g-pinside_archive_403_c6cd539493b9.jpg": "a8815d79011304270614e1bfe79cdd91fc8969c9534eaa9cdabc064a1b5e8ccc",
}

CORE, COMMON, GAME = "pinmame.core.gts1", "pinmame.core.common", "pinmame.game.sinbad"
CATALOG, PROFILE = "pinmame.catalog.4ec52ff0ac13", "controller-profile.pinmame-gts1"
CHART, GUIDE = "technical-chart.sinbad", "repair-guide.system-1"
SWITCH_BOARD, INPUT_BOARD, DRIVER_BOARD = "schematic.gottlieb-control-board-switches", "schematic.gottlieb-control-board-inputs", "schematic.gottlieb-master-driver"
COIL_FEED, LAMP_FEED = "schematic.system-1-uncontrolled-coils", "schematic.system-1-controlled-lamps"
BOTTOM_BOARD, LIGHT_BOX = "schematic.system-1-bottom-board", "schematic.system-1-light-box"
CORPUS, SECOND_CORPUS = "vpx-script.sinbad-corpus", "vpx-script.sinbad-designone-mod"
SCRIPT, TABLE, LIBRARY, CORE_LIBRARY = "vpx-script.sinbad-ws-1-0", "vpx-table.sinbad-ws-1-0", "vpm-library.gts1", "vpm-library.core"
RUNTIME = "runtime.sinbad.service-tests-and-gameplay"
IPDB, CARD, SECOND_CARD = "ipdb.2159", "photo.sinbad.instruction-card", "photo.sinbad.lit-playfield"
GLASS, GLASS_REVERSE, LAMP_PANEL = "photo.sinbad.backglass", "photo.sinbad.backglass-reverse", "photo.sinbad.lamp-panel"
LIT_PANEL, SECOND_LIT_PANEL = "photo.sinbad.lit-lamp-panel", "photo.sinbad.lit-lamp-panel-2"
ABOVE, RESTORED, BACK, BELOW = "photo.sinbad.bare-playfield", "photo.sinbad.second-bare-playfield", "photo.sinbad.bare-playfield-back", "photo.sinbad.under-playfield"
TARGET_PLATE, STAR_LAMPS, OUTHOLE_UNIT = "photo.sinbad.target-plate", "photo.sinbad.star-button-lamps", "photo.sinbad.outhole-unit"
LEFT_TARGET, RIGHT_TARGET, RED_BANK = "photo.sinbad.lit-left-side", "photo.sinbad.lit-upper-right", "photo.sinbad.lit-middle"
WEIGHTED_TILT = "photo.sinbad.weighted-tilt"
VIEWS = {"above": ABOVE, "restored": RESTORED, "back": BACK, "below": BELOW}
SWITCH, DIP, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.input.dip", "pinmame.output.solenoid", "pinmame.output.lamp"
CONTACT, ILLUMINATION, DIRECT, LEGEND = "physical.input.direct", "physical.output.gi", "physical.output.direct", "physical.output.direct-lamp"
NAMESPACES = {SWITCH: "switch", DIP: "dip", SOLENOID: "solenoid", LAMP: "lamp"}

# A point further than this from where a photograph shows it is not accepted.
LIMITS = {"above": 0.015, "restored": 0.015, "back": 0.015, "below": 0.03}
# How far a table object may stand from the same part in the playfield picture.
TABLE_LIMIT = 0.006
# The lamp of a star button hangs on a bracket at the side of its opening. It is placed at its socket, which may be this far from the button.
STAR_SOCKET_LIMIT = 0.035
# The table marks the rubber a ball touches; the leaf switch stands behind it, in a hole or in a notch of a bank's slot.
RUBBER_LIMIT = 0.035
# The parts of the playfield picture that serve as reference points, by their group in the photograph seed.
REFERENCE_GROUPS = ("objects", "general_illumination_holes", "contact_holes", "fixings")

# The one insert whose drilled opening holds the photograph from below. Its lamp is checked without it.
OPENINGS = {"L5": "insert opening, red lane"}

BANKS: dict[str, dict[str, Any]] = {
	"white": {"switches": (20,), "slot": "white"},
	"yellow": {"switches": (21, 24), "slot": "yellow"},
	"purple": {"switches": (30, 31, 34), "slot": "purple"},
	"red": {"switches": (50, 51, 60, 61), "slot": "red"},
}
_SMALL = "3,000 points with three balls a game, 500 with five."
# address: (id, label, table object, note)
TARGETS: dict[int, tuple[str, str, str, str]] = {
	20: ("switch.white-drop", "White Drop Target", "TW1", "The single white target, left of the centre. " + _SMALL),
	21: ("switch.yellow-drop-1", "Yellow Drop Target 1", "TY1", "Left of the two yellow targets in the middle. " + _SMALL),
	24: ("switch.yellow-drop-2", "Yellow Drop Target 2", "TY2", "Right of the two yellow targets in the middle. " + _SMALL),
	30: ("switch.purple-drop-1", "Purple Drop Target 1", "TP1", "First of the three purple targets from the left. " + _SMALL),
	31: ("switch.purple-drop-2", "Purple Drop Target 2", "TP2", "Second of the three purple targets from the left. " + _SMALL),
	34: ("switch.purple-drop-3", "Purple Drop Target 3", "TP3", "Third of the three purple targets from the left. " + _SMALL),
	50: ("switch.red-drop-1", "Red Drop Target 1", "TR1", "First of the four red targets from the front, which is also the left end. 3,000 points."),
	51: ("switch.red-drop-2", "Red Drop Target 2", "TR2", "Second of the four red targets from the front. 3,000 points."),
	60: ("switch.red-drop-3", "Red Drop Target 3", "TR3", "Third of the four red targets from the front. 3,000 points."),
	61: ("switch.red-drop-4", "Red Drop Target 4", "TR4", "Fourth of the four red targets from the front, at the rear end. 3,000 points."),
}
PASSIVE = [f"SW54{letter}" for letter in "abcdefgh"]
# address: (id, label, places, notes)
PLAYFIELD_SWITCHES: dict[int, tuple[str, str, list[str], str]] = {
	10: ("switch.swinging-target", "Swinging Target", ["swinging target contact"], "The target spins on a horizontal axle, a sword on each side of its plate, and each closure scores. 100 points with three balls a game, 10 with five, and one advance. A stem goes from the axle down through a round hole at its right end to the long blade of a leaf switch below. Placed at that hole; the blade stack hangs further to the rear, and the plate itself hangs left of the hole."),
	14: ("switch.pop-bumpers", "Pop Bumper Scoring Contacts (Two in Parallel)", ["left bumper contacts", "right bumper contacts"], "One scoring contact in each bumper, on one address. 100 points. The bumpers' coils are fired by their own switches and not by the CPU. With five balls a game each hit also moves the lit pair of yellow rollovers and, while the special is available, turns its lamp off or on. Each contact sits in one stack with the firing contact under the bumper, towards the rear from its axis. Both are placed at their stacks, seen from below."),
	40: ("switch.left-yellow-rollovers", "Top and Left Yellow Rollovers (Two in Parallel)", ["SW40", "SW40b"], "Wire rollovers in the third top lane and in the lane at the lower left. 500 points, or 5,000 while lamps 7 and 8 are lit."),
	41: ("switch.white-rollover-targets", "White Rollover and White Standup Targets (Three in Parallel)", ["SW41", "TargetSW41a", "TargetSW41c"], "The wire rollover in the right top lane and the two round standup targets, at the upper right and at the left side. 100 points, or 1,000 while lamps 9, 10 and 11 are lit. The chart prints White Rollover and White Targets (2)."),
	44: ("switch.right-yellow-rollovers", "Right Yellow Rollovers (Two in Parallel)", ["SW44", "SW44b"], "Wire rollovers in the two lanes at the right side, one behind the other. 500 points, or 5,000 while lamps 33 and 34 are lit."),
	54: ("switch.ten-point-contacts", "10-Point Contacts (Eight in Parallel)", PASSIVE, "Eight leaf contacts behind rubber, all passive, 10 points each: at the lower left side (1), beside the white target (2), behind the red bank (3), at the upper right (4), in a hole to the rear of the yellow bank (5) and in the notch behind it (6), and in the same two places at the purple bank (7, 8). The numbers in brackets are those of the placements. None of them fires anything; the game has no slingshot."),
	66: ("switch.outhole", "Outhole", ["outhole switch"], "Closed while the ball waits in the outhole. Placed at the switch, which hangs under the playfield; the ball presses its arm. The factory drawing has it as the OUTHOLE SW INPUT. Not part of the matrix: the ball grounds CPU connector A1J7 pin 1, so the chart does not list it. It ends the ball in play."),
	70: ("switch.red-rollover", "Red Rollover", ["SW70"], "Wire rollover in the left top lane. 5,000 points, and the special as well while lamp 5 is lit. In the Norwegian version (sinbadn) the lit rollover scores 50,000 points in all instead, every time; run with three balls a game only."),
	71: ("switch.purple-rollover", "Purple Rollover", ["SW71"], "Wire rollover in the second top lane. 1,000 points, and the extra ball as well while lamp 6 is lit. In the Norwegian version (sinbadn) the lit rollover scores 50,000 points in all instead, every time; run with three balls a game only."),
	74: ("switch.star-rollovers", "Star Rollover Buttons (Four in Parallel)", ["SW74a", "SW74b", "SW74c", "SW74d"], "Four star-shaped buttons one behind the other along the left side; the first placement is the one nearest to the player. 100 points with three balls a game, 10 with five, and one advance. The lamp under each button belongs to the general illumination, although the playfield says WHEN LIT."),
}
CABINET_SWITCHES: dict[int, tuple[str, str, str, str, str]] = {
	0: ("switch.test", "Test Button", "service.test", "inside the coin door", "Steps through bookkeeping 0-10, display tests 11 and 12 and the lamp, solenoid and switch test 13."),
	1: ("switch.coin-1", "Coin Chute 1", "cabinet.coin.1", "coin door", "Left chute, priced by option switches S1-S4."),
	2: ("switch.coin-2", "Coin Chute 2", "cabinet.coin.2", "coin door", "Right chute, priced by S5-S8, or like chute 1 while S19 is on."),
	3: ("switch.start", "Replay (Start) Button", "cabinet.start", "cabinet front", "Starts a game and, until the first score, adds players 2-4, one credit each. Pressed after a score, with a credit left, it ends the game and starts a new one."),
	4: ("switch.tilt", "Tilt", "cabinet.tilt", "cabinet and under the playfield", "Two normally open contacts in parallel: the pendulum in the cabinet, on connector A1J6, and a weighted contact under the middle of the playfield, on A1J7. The chart has one line \"Tilt\"; the guide describes both contacts, and the weighted one can be seen under the playfield, where the placement is. The chart prints A1J7-6 alone for strobe 4; the factory drawing of the CPU board brings the line out at A1J6-7 too. Option S12 decides whether a tilt loses the ball or the game."),
	56: ("switch.audits-reset", "Bookkeeping Reset Button", "service.audit-reset", "CPU board", "Push button on the CPU board, RESET SW25 in the factory drawing. The guide says it clears the figure shown during bookkeeping. A short press at step 0 changed nothing; longer presses and the other steps were not tried. No effect during play."),
	76: ("switch.slam-tilt", "Slam Switches (Coin Door and Ball-Roll Tilt)", "cabinet.slam-tilt", "coin door, and the ball-roll tilt cage inside the cabinet", "Two normally closed contacts in one circuit from CPU connector A1J6 pin 2 to ground. The factory drawing has it as the SLAM SW INPUT. PinMAME complements this input: public 0 is the resting, closed circuit and public 1 means that one of the contacts has opened. That ends the game. Not part of the matrix and not on the chart."),
	82: ("switch.right-flipper-button", "Right Flipper Button", "cabinet.flipper.right.button", "cabinet right side", "Works both right flippers directly, through connector A6J5 pin 5. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 45 and 46 from it while solenoid 17 is on."),
	84: ("switch.left-flipper-button", "Left Flipper Button", "cabinet.flipper.left.button", "cabinet left side", "Works both left flippers directly, through connector A6J5 pin 4. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 47 and 48 from it while solenoid 17 is on."),
}
# Unwired cells at which the shared ROM code reacts nevertheless.
REACTING_CELLS = (11, 12, 13, 22, 23, 25, 32, 33, 35, 42, 43, 52, 53, 62, 63, 73)

_YELLOW = " With three balls a game all four yellow lamps light together when both yellow targets are down. With five only one pair lights, 33 and 34 first, and every pop bumper hit changes to the other pair. Stays lit when collected, until the ball is over."
_WHITE = " Lamps 9, 10 and 11 light together when the white target is down. Stays lit when collected, until the ball is over."
LAMPS: dict[int, tuple[str, str, str]] = {
	4: ("lamp.shoot-again", "Same Player Shoots Again", "Lit from the award of an extra ball until the first score of that ball. Two bulbs: the placed playfield one, and one behind the SHOOT AGAIN legend of the backglass. The factory drawing of the light box has the legend on its own line of the lamp harness with a direct 6 V DC feed and a #455 bulb, which flashes by itself; whether this game left the factory with one is not known. The T relay cuts the playfield bulb only, so the legend follows this output during a tilt too. That both bulbs hang on this output is inferred: the chart and the driver board leave no other for the legend. The table lights the insert alone."),
	5: ("lamp.red-rollover-special", "Red Rollover Special When Lit", "Red insert of the left top lane. Lit when the four red targets are down. With five balls a game every pop bumper hit then turns it off or on again, as long as the special has not been collected. Goes out when the special has been collected or the ball is over; in the Norwegian version (sinbadn), run with three balls a game only, it stays lit when collected."),
	6: ("lamp.purple-rollover-extra-ball", "Purple Rollover Extra Ball When Lit", "Purple insert of the second top lane. Lit when the three purple targets are down. Goes out when the extra ball has been collected or the ball is over; in the Norwegian version (sinbadn), run with three balls a game only, it stays lit when collected."),
	7: ("lamp.top-yellow-rollover", "Top Yellow Rollover 5,000 When Lit", "Yellow insert of the third top lane. Goes with lamp 8." + _YELLOW),
	8: ("lamp.left-yellow-rollover", "Lower Left Yellow Rollover 5,000 When Lit", "Yellow insert of the lane at the lower left. Goes with lamp 7." + _YELLOW),
	9: ("lamp.white-rollover", "White Rollover 1,000 When Lit", "White insert of the right top lane." + _WHITE),
	10: ("lamp.upper-white-target", "Upper Right White Target 1,000 When Lit", "White insert before the standup target at the upper right, although the chart prints Top White Rollover." + _WHITE),
	11: ("lamp.left-white-target", "Left White Target 1,000 When Lit", "White insert beside the standup target at the left side. The chart prints Bottom White Target." + _WHITE),
	14: ("lamp.advance-1", "Advance Loop 1", "First of the five green inserts on the loop of arrows in front of the swinging target. Lit at the start of a ball. One of the five is lit; each advance lights the next."),
	15: ("lamp.advance-2", "Advance Loop 2", "Second green insert of the loop."),
	16: ("lamp.advance-3", "Advance Loop 3", "Third green insert of the loop."),
	17: ("lamp.advance-4", "Advance Loop 4", "Fourth green insert of the loop."),
	18: ("lamp.advance-5-add-bonus", "Advance Loop 5, Add Bonus", "Fifth green insert, inside the loop. The next advance adds 1,000 to the bonus, scores 1,000 points and starts the loop again with lamp 14."),
	19: ("lamp.bonus-5x", "5X Bonus", "Lit when all ten drop targets have been dropped, which also counts out the bonus at once, five times. With three balls a game it stays lit for the rest of the ball; with five it goes out again."),
	20: ("lamp.bonus-3x", "3X Bonus", "Lit when the white and the yellow targets are down, until the purple ones are down too. Lamp 20 is 3X and lamp 21 is 4X, not the other way round."),
	21: ("lamp.bonus-4x", "4X Bonus", "Lit when the white, the yellow and the purple targets are down, until the red ones are down too."),
	22: ("lamp.bonus-2x", "2X Bonus", "Lit when the white target is down, until the yellow ones are down too."),
}
for _step in range(1, 11):
	LAMPS[22 + _step] = (f"lamp.bonus-{_step}000", f"{_step},000 Bonus", "White insert of the bonus column. One lamp shows a bonus up to 10,000; above that lamp 32 (10,000) stays on and a second one adds 1,000 to 5,000.")
LAMPS[23] = (*LAMPS[23][:2], LAMPS[23][2] + " Every ball starts with this one lit.")
LAMPS[33] = ("lamp.right-middle-yellow-rollover", "Right Middle Yellow Rollover 5,000 When Lit", "Yellow insert of the rear one of the two lanes at the right side. Goes with lamp 34." + _YELLOW)
LAMPS[34] = ("lamp.right-lower-yellow-rollover", "Right Lower Yellow Rollover 5,000 When Lit", "Yellow insert of the front one of the two lanes at the right side. Goes with lamp 33." + _YELLOW)

_SERVED = " The three reset coils always fire together, solenoids 6, 7 and 8 in this order within a second, each once or twice: when the last of the ten targets has dropped and whenever a ball is served. Completing one colour raises nothing. Placed at the coil, which hangs under the playfield beside the targets and lifts them through a plate; each target has a position of its own."
# address: (id, label, notes)
SOLENOIDS: dict[int, tuple[str, str, str]] = {
	1: ("coil.outhole", "Outhole Kicker", "Kicks the ball from the outhole into the shooter lane, at the start of a game and after each ball that is followed by another. Pulsed again and again until the outhole switch opens. Power through a 1/2 A slow-blow fuse on the playfield. The chart gives the coil as A-16570; one photographed machine has an A-5195 there."),
	2: ("coil.knocker", "Knocker", "Sounds for a replay and three times for a slam. In the lower cabinet."),
	3: ("coil.chime-10", "10-Point Chime", "One of three chimes in the lower cabinet."),
	4: ("coil.chime-100", "100-Point Chime", "One of three chimes in the lower cabinet."),
	5: ("coil.chime-1000", "1,000-Point Chime", "One of three chimes in the lower cabinet."),
	6: ("coil.white-yellow-reset", "White and Yellow Drop Target Reset", "Raises the white target and the two yellow ones together, although they stand apart. The coil hangs at the left end of the long plate that carries the white, yellow and purple targets, and turns a shaft of its own. Power through a 1 A slow-blow fuse on the playfield." + _SERVED),
	7: ("coil.purple-reset", "Purple Drop Target Reset", "Raises the three purple targets. The coil hangs at the right end of the long plate that also carries the white and yellow targets, and turns a shaft of its own. Power through a 1 A slow-blow fuse on the playfield." + _SERVED),
	8: ("coil.red-reset", "Red Drop Target Reset", "Raises the four red targets. Power through a 2 A slow-blow fuse on the playfield." + _SERVED),
}
# Coils that no table object stands for, placed where the photograph from below shows them
COILS_FROM_BELOW = {"coil.outhole": "outhole coil", "coil.white-yellow-reset": "white and yellow bank reset coil", "coil.purple-reset": "purple bank reset coil", "coil.red-reset": "red bank reset coil"}
RELAYS: dict[int, tuple[str, str, str]] = {
	1: ("relay.game-over-q", "Game Over Relay (Q)", "Under the rear of the playfield. Comes on when the outhole switch opens for the first ball, or soon after the start if the outhole is empty, and stays on to the end of the game; at a later serve it can drop out for some 0.02 s. Also on in bookkeeping, and with T for some 0.25 s at power-up. Its contact feeds the flippers and the bumpers and puts out the game over and match legends."),
	2: ("relay.tilt-t", "Tilt Relay (T)", "Under the rear of the playfield. Pulls in on a tilt. If the tilt costs the ball (S12 on), it lets go when that ball has been kicked out of the outhole, just before the banks are raised. If it costs the game (S12 off), it drops together with the Q relay after a few hundredths of a second. Its contacts cut the supply of the flippers and the bumpers, of all controlled playfield lamps and of the playfield's general illumination, and light the Tilt legend. The outhole kicker, the three reset coils, the knocker, the chimes and both relays stay powered. So do the backglass legends High Game to Date (3) and Shoot Again (4), which the factory drawing of the light box feeds with 6 V DC straight from the bottom board; the repair guide's \"all CPU-controlled lamps\" is too broad there."),
}
FULL_BONUS_FLAG = 13
DISPLAYS = [("ball" if index == 4 else slug, *rest) for index, (slug, *rest) in enumerate(COUNT_DOWN_DISPLAYS)]
BUMPER_LAMPS = {"bumper, left": "Bumper1", "bumper, right": "Bumper2"}
# The lamp in the round hole of each standup target, and the table's light there
STANDUP_LAMPS = {"standup target, upper right": ("TargetSW41a", "GIPL34", RIGHT_TARGET), "standup target, left": ("TargetSW41c", "GIPL17", LEFT_TARGET)}
STAR_BUTTONS = {f"star rollover {index}": f"SW74{letter}" for index, letter in enumerate("dcba", 1)}
# The same button in the order of the switch, from the player to the rear.
STAR_ORDER = {f"star rollover {index}": f"star rollover {5 - index}" for index in range(1, 5)}
# PinMAME number: (id, label, table objects at the pivots, the pair's other number)
FLIPPERS = {
	46: ("coil.right-flippers", "Right Flippers", ["RightFlipper", "Flipper1"], 45),
	48: ("coil.left-flippers", "Left Flippers", ["LeftFlipper", "Flipper2"], 47),
}
GAME_OPTIONS = OPTIONS | {
	9: ("Balls per Game", "On: 3 balls. Off: 5 balls. With 5 balls the white, yellow and purple targets score 500 instead of 3,000, the swinging target and the star buttons 10 instead of 100, only one pair of yellow rollovers is lit at a time, the pop bumpers move that pair and, once the red targets are down and until the special is collected, turn its lamp off and on, and the 5X lamp goes out after the bonus has been counted."),
	11: ("Award Mode", "On: the special gives a replay. Off: it gives an extra ball. Without effect in the Norwegian version, where the lit special and extra ball score 50,000 points (run with three balls a game only)."),
	20: ("Scoring Chimes", "On: the chimes sound when scoring."),
}


def dead_id(group: str, address: int) -> str:
	return f"{NAMESPACES[group]}.unused-{str(address).replace('-', 'minus-')}"


def device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, printed: str | None = None, **physical: Any) -> dict[str, Any]:
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(group, address, printed),
		"availability": availability, "physical": {**physical, "notes": notes}, "provenance": provenance(*refs)}


def reference(root: Path = ROOT) -> dict[str, tuple[float, float]]:
	"""Table coordinates of every part read in the picture the table stretches over its whole playfield."""
	board = load_json(root / PHOTOS_PATH)["board"]
	width, height = board["pixels"]
	return {name: (x / width, y / height) for group in REFERENCE_GROUPS for name, (x, y) in board[group].items()}


def is_lamp(name: str) -> bool:
	return bool(re.fullmatch(r"L\d+", name))


def photo_pairs(root: Path = ROOT, exclude: tuple[str, ...] = ()) -> dict[str, dict[str, tuple[Any, Any]]]:
	"""Per photograph, every part that holds its fit: name -> (pixel, table coordinates).

	Holes, slots, fixings, printed corners and the marks of the rollovers, bumpers and flippers hold a photograph, and from below the
	sockets in the round holes of the general illumination and the opening of one insert. No lamp in an insert and no star button
	socket does. The playfield
	picture ends at the ball lane; the opening in front of the lane gets its coordinates from the second bare board and holds the
	other two photographs out to that corner.
	"""
	known, photos = reference(root), load_json(root / PHOTOS_PATH)
	pairs = {view: {name: (pixel, known[name]) for group in REFERENCE_GROUPS for name, pixel in photos[view].get(group, {}).items() if name not in exclude and not is_lamp(name)} for view in VIEWS}
	pairs["below"] |= {name: (pixel, known[name]) for name, pixel in photos["below"]["general_illumination_sockets"].items() if name not in exclude}
	restored, opening = photo_fit.fit(pairs["restored"].values()), photos["restored"]["lane_opening"]
	for view in ("back", "below"):
		require(set(photos[view]["lane_opening"]) == set(opening), f"{view}: lane opening")
		pairs[view] |= {f"lane opening, {corner}": (pixel, photo_fit.apply(restored, opening[corner])) for corner, pixel in photos[view]["lane_opening"].items() if f"lane opening, {corner}" not in exclude}
	return pairs


def beyond(point: Any, outline: list[Any]) -> float:
	"""How far a point lies outside an outline, 0 inside it."""
	if photo_fit.inside(point, outline):
		return 0.0
	along = [photo_fit.position_on_segment(point, first, last) for first, last in zip(outline, [*outline[1:], outline[0]])]
	return min([offset for position, offset in along if 0 <= position <= 1] + [photo_fit.distance(point, corner) for corner in outline])


def outside(pixel: Any, rows: dict[str, tuple[Any, Any]]) -> float:
	"""How far a reading lies outside the points that hold its photograph, in the pixels of that photograph."""
	return beyond(pixel, photo_fit.convex_hull([place for place, _ in rows.values()]))


def photo_checks(root: Path = ROOT) -> dict[str, dict[str, dict[str, Any]]]:
	"""Distance of every part from where each photograph shows it, by a fit in which the part itself takes no share.

	Beyond is how far the part lies outside the other points that hold the photograph, 0 if they surround it there and in
	the picture itself.
	"""
	known, photos = reference(root), load_json(root / PHOTOS_PATH)
	known |= {name: known[button] for name, button in STAR_BUTTONS.items()}
	everything = photo_pairs(root)
	readings = {view: {name: pixel for group in REFERENCE_GROUPS for name, pixel in photos[view].get(group, {}).items()} for view in VIEWS}
	for group in ("general_illumination_sockets", "star_button_sockets", "lamp_sockets", "contacts"):
		readings["below"] |= photos["below"][group]
	result: dict[str, dict[str, dict[str, Any]]] = {}
	for view, pixels in readings.items():
		require(set(pixels) <= set(known), f"{view}: read there but not in the playfield picture: {sorted(set(pixels) - set(known))}")
		pairs = everything[view]
		for name, pixel in pixels.items():
			others = photo_pairs(root, (name, OPENINGS.get(name, "")))[view] if name in pairs or name in OPENINGS else pairs
			reading, outline = photo_fit.apply(photo_fit.fit(others.values()), pixel), control_outline(others)
			value = photo_fit.distance(reading, known[name])
			margin = max(beyond(reading, outline), beyond(known[name], outline), outside(pixel, others) / max(photos[view]["pixels"]))
			require(value <= (STAR_SOCKET_LIMIT if name in STAR_BUTTONS else LIMITS[view]), f"{name}: {value:.4f} from the photograph {view}")
			result.setdefault(name, {})[view] = {"distance": round(value, 4), "beyond": round(margin, 4) or (0.0001 if margin else 0.0)}
	return result


def check_table_objects(root: Path = ROOT) -> dict[str, float]:
	"""Distance of the table's own objects from the same part in the playfield picture."""
	objects, known, board = load_json(root / OBJECTS_PATH)["objects"], reference(root), load_json(root / PHOTOS_PATH)["board"]
	result = {}
	for name, point in objects.items():
		if name not in board["objects"] and name not in PASSIVE:
			continue
		if name in PASSIVE:
			value, limit = photo_fit.distance(point, contact_point(name, root)), RUBBER_LIMIT
		else:
			value, limit = photo_fit.distance(point, known[name]), TABLE_LIMIT
		if name in board["standup_hole_rim_radius"]:
			# The target stands in the front part of its hole, before the lamp.
			(width, height), (x, y) = board["pixels"], board["objects"][name]
			require(photo_fit.distance((point[0] * width, point[1] * height), (x, y)) <= board["standup_hole_rim_radius"][name], f"{name}: the target stands outside its hole")
		else:
			require(value <= limit, f"{name}: {value:.4f} from the playfield picture")
		result[name] = round(value, 4)
	for lamp, (target, light, _) in STANDUP_LAMPS.items():
		value = photo_fit.distance(objects[light], known[target])
		require(value <= TABLE_LIMIT, f"{lamp}: {value:.4f} from the hole")
		result[light] = round(value, 4)
	for name, bank in BANKS.items():
		first, last = ([value / size for value, size in zip(pixel, board["pixels"])] for pixel in board["drop_target_slot_ends"][bank["slot"]])
		along = [photo_fit.position_on_segment(objects[TARGETS[address][2]], first, last) for address in bank["switches"]]
		require(all(0 < position < 1 for position, _ in along) and [position for position, _ in along] == sorted(position for position, _ in along), f"{name} targets are not in order inside their slot")
		for address, (_, offset) in zip(bank["switches"], along):
			require(offset <= LIMITS["above"], f"{name} target {address}: {offset:.4f} from its slot")
			result[TARGETS[address][2]] = round(offset, 4)
	return result


def contact_point(name: str, root: Path) -> tuple[float, float]:
	"""Where a 10-point contact stands: in a round hole of its own or in the notch of a bank's slot."""
	board = load_json(root / PHOTOS_PATH)["board"]
	pixel = (board["contact_holes"] | board["contact_notches"])[name]
	return tuple(value / size for value, size in zip(pixel, board["pixels"]))


def under_playfield_parts(root: Path = ROOT, group: str = "parts") -> dict[str, list[float]]:
	"""Approximate positions of the parts that are only visible from below."""
	pairs = photo_pairs(root)["below"]
	fitted = photo_fit.fit(pairs.values())
	return {name: rounded(photo_fit.apply(fitted, pixel)) for name, pixel in sorted(load_json(root / PHOTOS_PATH)["below"][group].items())}


def nearest(checks: dict[str, dict[str, Any]]) -> float:
	"""How far a part lies outside the points of the photograph that surrounds it best."""
	return min(row["beyond"] for row in checks.values())


class Geometry:
	"""Everything measured once per build."""

	def __init__(self, root: Path) -> None:
		self.objects = load_json(root / OBJECTS_PATH)["objects"]
		self.known, self.checks = reference(root), photo_checks(root)
		self.holes = sorted(load_json(root / PHOTOS_PATH)["board"]["general_illumination_holes"])
		self.table, self.parts = check_table_objects(root), under_playfield_parts(root)
		self.contacts = {name: contact_point(name, root) for name in PASSIVE}
		self.star_sockets = under_playfield_parts(root, "star_button_sockets")
		pairs = photo_pairs(root)
		self.outlines = {view: control_outline(rows) for view, rows in pairs.items()}
		self.counts = {view: len(rows) for view, rows in pairs.items()}
		readings = load_json(root / PHOTOS_PATH)["below"]
		# Parts measured from below that the points of the photograph do not surround.
		self.unheld = {name for group in ("parts", "star_button_sockets") for name, pixel in readings[group].items() if outside(pixel, pairs["below"])}
		inserts = {int(name[1:]) for name in self.known if is_lamp(name)}
		require(inserts == set(LAMPS), f"inserts without an output or outputs without an insert: {sorted(inserts ^ set(LAMPS))}")
		for address in LAMPS:
			views = self.checks[f"L{address}"]
			require({"back", "below"} & set(views), f"L{address}: neither the opening nor the socket has been seen")

	def views(self, name: str) -> list[str]:
		return [VIEWS[view] for view in VIEWS if view in self.checks.get(name, {})]

	def point(self, name: str) -> tuple[list[float], list[str]]:
		"""The published position of a part and the sources it rests on."""
		if name in self.parts:
			require(name not in self.unheld and not beyond(self.parts[name], self.outlines["below"]), f"{name} lies beyond the points that hold the photograph from below")
			return self.parts[name], [BELOW]
		if name in self.contacts or name == "swinging target contact" or is_lamp(name):
			point, refs = rounded(self.contacts.get(name) or self.known[name]), [TABLE, *self.views(name)]
		else:
			point, refs = self.objects[name], [TABLE, *self.views(name)]
		if self.views(name):
			require(not nearest(self.checks[name]), f"{name}: no photograph has points all round it")
		else:
			# Drop targets and the contacts in the notches of their slots are read in the playfield picture alone. Two photographs
			# confirm that picture all round them.
			require(all(photo_fit.inside(point, self.outlines[view]) for view in ("above", "restored")), f"{name} lies outside the checked part of the playfield picture")
			refs += [ABOVE, RESTORED]
		return point, refs


def located(identifier: str, role: str, names: list[str], geometry: Geometry) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, 1):
		(x, y), refs = geometry.point(name)
		placements.append({"id": f"{identifier}.{role}" + (f"-{index}" if len(names) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs)})
	return {"status": "validated", "placements": placements}


def illumination(geometry: Geometry) -> dict[str, dict[str, Any]]:
	"""The playfield's general illumination: round holes, the star buttons, the holes of the standup targets, the bumper caps."""
	result: dict[str, dict[str, Any]] = {}
	for name in geometry.holes:
		views = geometry.checks[name]
		require(name == "red bank" or "below" in views, f"general illumination, {name}: no socket seen from below")
		require(not nearest(views), f"general illumination, {name}: no photograph has points all round it")
		result[name] = {"point": rounded(geometry.known[name]), "place": "round hole", "sources": [TABLE, *geometry.views(name), *((RED_BANK,) if name == "red bank" else ())], "checks": views}
	for name in STAR_BUTTONS:
		require(name not in geometry.unheld and not beyond(geometry.star_sockets[name], geometry.outlines["below"]), f"general illumination, {name} lies beyond the points that hold the photograph from below")
		result[name] = {"point": geometry.star_sockets[name], "place": "star button socket", "sources": [BELOW, STAR_LAMPS], "checks": geometry.checks[name]}
	for name, (target, light, picture) in STANDUP_LAMPS.items():
		result[name] = {"point": geometry.objects[light], "place": "hole of the standup target", "sources": [TABLE, *geometry.views(target), picture], "checks": geometry.checks[target]}
	for name, bumper in BUMPER_LAMPS.items():
		result[name] = {"point": geometry.objects[bumper], "place": "bumper cap", "sources": [TABLE, *geometry.views(bumper), RED_BANK], "checks": geometry.checks[bumper]}
	return result


def illumination_id(name: str) -> str:
	return "gi.playfield." + re.sub(r"[ ,]+", "-", STAR_ORDER.get(name, name))


def switch_wiring(root: Path) -> dict[int, dict[str, Any]]:
	"""The chart's matrix, whose strobes and returns have to agree with the factory drawing of the CPU board."""
	rows = chart_table(root, "Switch Matrix", CHART_EXCERPT)
	strobe_at = next(index for index, row in enumerate(rows) if row["Return header"] == "Strobe header")
	cell_at = next(index for index, row in enumerate(rows) if row["Return header"] == "Printed switch")
	headers = {row["Return header"].lower(): (row["Connector"], row["Wire"]) for row in [*rows[:strobe_at], *rows[strobe_at + 2:cell_at]]}
	cells = {int(row["Return header"][3:]): (row["Connector"], row["Wire"]) for row in rows[cell_at + 2:]}
	require(len(headers) == 13 and len(cells) == 40, "switch matrix lines")
	board = {("strobe " if row["Line"][0] == "S" else "return ") + row["Line"][1:]: {f"A1{connector}-{row[connector]}" for connector in ("J6", "J7") if row[connector] != "-"} for row in chart_table(root, "Control board, switch matrix", FACTORY_EXCERPT)}
	for name, (pins, _) in headers.items():
		# The chart leaves the second pin of strobe 4 blank.
		require(board[name] - ({"A1J6-7"} if name == "strobe 4" else set()) == set(re.findall(r"A1J\d-\d+", pins)), f"{name} differs from the control board drawing")
	fitted = {address for address, (label, _) in cells.items() if label != "Not Used"}
	require(fitted == set(TARGETS) | set(PLAYFIELD_SWITCHES) - {66} | {0, 1, 2, 3, 4}, "fitted switches")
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


def output_wiring(root: Path) -> dict[str, dict[str, Any]]:
	"""Driver wiring by printed code, L01-L36 and Sol. 1-8.

	The chart is a redrawing: it has to agree with the factory's driver board drawing and its two output tables with each other.
	"""
	table = chart_table(root, "Lamps and solenoids", CHART_EXCERPT)
	rows = {row["code"].replace("Solenoid", "Sol."): row for row in table if row["code"] != "[blank]"}
	drawn = chart_table(root, "Master driver board", FACTORY_EXCERPT)
	require(len(drawn) == 44 == len(rows), f"master driver drawing: {len(drawn)} outputs")
	for output in drawn:
		code = DRAWN_OUTPUTS.get(output["Output"], f"L{output['Output'][1:]:>02}").replace("Solenoid", "Sol.")
		transistor = output["Transistor"] if " - " in output["Transistor"] else f"Q{int(output['Transistor'][1:]):02}"
		require((rows[code]["transistor"], rows[code]["transistor type"], rows[code]["connector"]) == (transistor, output["Type"], output["Pin"]), f"{code} differs from the driver board drawing")
	coils = {row["[blank]"]: row for row in chart_table(root, "Solenoids", CHART_EXCERPT) if row["[blank]"] != "[blank]"}
	require(set(coils) == {"L01", "L02", *(f"Sol. {number}" for number in range(1, 9))}, "controlled coils of the chart")
	result: dict[str, dict[str, Any]] = {}
	for code, row in rows.items():
		coil = coils.get(code)
		wiring = {"board": "A3 driver board", "driver_transistor": f"{row['transistor']} ({row['transistor type']})", "control_connection": f"A3{row['connector']}", "control_wire": row["wire color"]}
		if coil:
			require((coil["Connector"], coil["Coil Wire Color"], coil["Driver Transistor"], coil["Transistor Type"]) == (f"A3{row['connector']}", row["wire color"], row["transistor"], row["transistor type"]), f"{code}: the chart's tables disagree")
			wiring["power_wire"] = coil["Power Wire"]
		result[code] = {"printed": row["description"], "wiring": wiring, "part": coil["Coil Type"] if coil else None}
	return result


def build_inputs(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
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
			identifier, label, name, notes = TARGETS[address]
			entry = device(identifier, label, "switch", SWITCH, address, "used", (CHART, SWITCH_BOARD, RUNTIME, SCRIPT, CORPUS, CORE, CARD), notes + " Adds 1,000 to the bonus. Closes when the target drops and stays closed until the reset coil has raised it.", printed)
			entry["normally_closed"] = False
			finish(entry, located(identifier, "sensor", [name], geometry))
		elif address in PLAYFIELD_SWITCHES:
			identifier, label, names, notes = PLAYFIELD_SWITCHES[address]
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME, SCRIPT, CORPUS, BELOW) if address == 66 else (CHART, SWITCH_BOARD, RUNTIME, SCRIPT, CORPUS, CORE, ABOVE, *((BELOW,) if address in (10, 14, 54, 74) else ()), *((GUIDE,) if address == 14 else ()), *((IPDB,) if address == 10 else ()))
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **({"quantity": len(names)} if len(names) > 1 else {}))
			entry["normally_closed"] = False
			if address == 66:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J7-1", "return_component": "direct input, closed to ground"}
			finish(entry, located(identifier, "sensor", names, geometry))
		elif address in CABINET_SWITCHES:
			identifier, label, role, location, notes = CABINET_SWITCHES[address]
			refs = {4: (CHART, CORE, SWITCH_BOARD, LIBRARY, GUIDE, RUNTIME, BELOW, WEIGHTED_TILT), 56: (CORE, GAME, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME), 76: (CORE, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME),
				82: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME), 84: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME)}.get(address, (CHART, SWITCH_BOARD, CORE, LIBRARY, GUIDE, RUNTIME))
			physical: dict[str, Any] = {"location": location, "switch_type": "tilt" if address in (4, 76) else "button" if address in (0, 3, 56, 82, 84) else "other"}
			if address in (4, 76):
				physical["quantity"] = 2
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **physical)
			entry["normally_closed"] = address == 76
			entry["roles"] = [role]
			if address == 76:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J6-2", "return_component": "direct input, held to ground"}
			finish(entry, located(identifier, "sensor", ["weighted tilt switch, contacts"], geometry) if address == 4 else not_applicable("cabinet_or_service", *refs))
		else:
			if address in chart:
				label, notes, refs = f"Unfitted Matrix Position {address:02}", "The chart prints \"Not Used\".", (CHART, CORE, RUNTIME)
			elif address >= 0 and address % 10 == 5:
				label, notes, refs = f"Unfitted Strobe 5 Position {address:02}", "The CPU reads strobe 5, but the factory drawing of the CPU board marks it Not Used, and the chart has no such row.", (SWITCH_BOARD, GUIDE, CHART, CORE)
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
			if address == 13:
				notes += " One of the two pinned table scripts pulses it for the right bumper; that is a mistake of that table, since both bumpers are on 14."
				refs = (*refs, SECOND_CORPUS)
			kind = "switch" if address in chart else "virtual"
			finish(device(dead_id(SWITCH, address), label, kind, SWITCH, address, "unused", refs, notes, printed), not_applicable("unused" if kind == "switch" else "virtual", *refs))
	for address in range(1, 25):
		number = PRINTED_DIP[address]
		refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME)
		if number <= 8:
			chute, weight = (1, 1 << (number - 1)) if number < 5 else (2, 1 << (number - 5))
			label, meaning = f"S{number} Coin Chute {chute} Price, Value {weight}", f"The four switches of chute {chute} add up to a price setting 0-15; the knowledge note lists the credits per coin for each." + (" Without effect while S19 is on." if chute == 2 else "")
		elif number in GAME_OPTIONS:
			label, meaning = f"S{number} {GAME_OPTIONS[number][0]}", GAME_OPTIONS[number][1]
			if number == 11:
				refs += (CARD, SECOND_CARD)
		else:
			label, meaning, refs = f"S{number} Unassigned Option Switch", "Fitted on the CPU board but without a function in System 1 games.", (CORE, GUIDE)
		entry = device(f"dip.cpu-{address}", label, "dip_switch", DIP, address, "used" if number in GAME_OPTIONS or number <= 8 else "unused", refs, meaning, f"S{number}", location="CPU board", switch_type="dip")
		entry["spatial"] = not_applicable("dip_switch", *refs)
		inputs.append(entry)
	return inputs + hard_wired_contacts(geometry)


def hard_wired_contacts(geometry: Geometry) -> list[dict[str, Any]]:
	"""The contacts that switch the bumpers and the flipper windings without the CPU."""
	own = " A 24 V contact in the coil's own circuit. The CPU does not read it and PinMAME has no address for it; the binding is this record's own."
	bumper = "Closes when the ball presses the bumper's skirt and fires the coil, if the T and Q relays supply it. Another contact in the same stack, on switch 14, is closed by the moving coil and scores. Placed at the stack, seen from below, some 0.04 towards the rear from the bumper's axis."
	stroke = "One at each of the two flippers. Normally closed: it bridges the 40 ohm winding, so the coil pulls with the 2.8 ohm winding alone. The crank opens it at the end of the stroke, which puts both windings in series to hold. Nothing reports it; a recreation needs it only as a description. Placed at the contacts, seen from below, the lower flipper first."
	contacts = (
		("switch.pop-bumper-left-firing", "Left Pop Bumper Firing Contact", bumper, ["left bumper contacts"]),
		("switch.pop-bumper-right-firing", "Right Pop Bumper Firing Contact", bumper, ["right bumper contacts"]),
		*((f"switch.{side}-flippers-end-of-stroke", f"{side.title()} Flippers End-of-Stroke Contacts", stroke, [f"{place} {side} flipper end-of-stroke contact" for place in ("lower", "upper")]) for side in ("left", "right")),
	)
	inputs = []
	for number, (identifier, label, notes, names) in enumerate(contacts, 1):
		flipper = number > 2
		entry = device(identifier, label, "switch", CONTACT, number, "used", (GUIDE, BELOW) if flipper else (GUIDE, COIL_FEED, BELOW), notes + own, switch_type="leaf", quantity=len(names))
		entry["normally_closed"] = flipper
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
			identifier, label, notes = SOLENOIDS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORPUS, CORE, GUIDE, *((BELOW,) if address in (1, 6, 7, 8) else ()), *((TARGET_PLATE, IPDB) if address in (6, 7) else ()), *((OUTHOLE_UNIT,) if address == 1 else ()))
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, notes, f"Sol. {address}")
			if identifier in COILS_FROM_BELOW:
				spatial = located(identifier, "effect", [COILS_FROM_BELOW[identifier]], geometry)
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
			refs = (CHART, COIL_FEED, GUIDE, SCRIPT, CORPUS, CORE_LIBRARY, COMMON, CORE, RUNTIME, TABLE, BELOW)
			lower, upper = ("x {}, y {}".format(*geometry.point(name)[0]) for name in pivots)
			side, button = ("right", "right button (82)") if address == 46 else ("left", "left button (84)")
			entry = device(identifier, label, "coil", SOLENOID, address, "used", refs, f"Two coils, one for the lower and one for the upper {side} flipper, on the same button line. Each has a 2.8 ohm winding to pull and a 40 ohm winding to hold. No transistor drives them: the {button} closes the circuit, whose power comes through the contacts of the T and Q relays, so the flippers are dead between games and after a tilt. "
				f"PinMAME raises {twin} and {address} together while the button is held and solenoid 17 is on, and the table's script moves both flippers from {address}. Neither number reports one winding. Placed at the coils, which hang under the playfield beside the flippers, the lower one first. The pivot of the lower flipper is at {lower}, that of the upper one at {upper}.", part_number="A-17875", quantity=len(pivots))
			entry["wiring"] = {"board": "Uncontrolled, bottom board harness", "control_connection": "A6J5-5" if address == 46 else "A6J5-4", "control_wire": "Pur-Blk" if address == 46 else "Grn-Blk", "power_wire": "Brn-Blk"}
			add(entry, None, located(identifier, "effect", [f"{place} {side} flipper coil" for place in ("lower", "upper")], geometry))
		elif address in (45, 47):
			identifier, label, _, _ = FLIPPERS[address + 1]
			refs = (COMMON, CORE, CORE_LIBRARY, RUNTIME)
			add(device(f"signal.{'right' if address == 45 else 'left'}-flippers-{address}", f"{label}, Second Output", "virtual", SOLENOID, address, "used", refs,
				f"PinMAME raises it together with {address + 1} ({identifier}) from the cabinet button. It is a copy, not a winding or one of the two coils."), None, not_applicable("virtual", *refs))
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
		elif address == 3:
			refs = (CHART, DRIVER_BOARD, LIGHT_BOX, BOTTOM_BOARD, RUNTIME, GUIDE, GLASS_REVERSE, LAMP_PANEL, SECOND_LIT_PANEL)
			entry = device("lamp.high-game-to-date", "High Game to Date", "lamp", LAMP, address, "used", refs, "Backglass legend, lit while the displays show the high score between games. Its 6 V DC does not pass the T relay, so a tilt does not darken it. The legend cannot be read from the front while its lamp is off. The table has no light for it.", code, location="backbox")
			entry["roles"] = ["cabinet.backglass"]
			add(entry, code, not_applicable("cabinet_or_service", CHART, LAMP_PANEL))
		elif address in LAMPS:
			identifier, label, notes = LAMPS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORPUS, ABOVE, *geometry.views(f"L{address}"), *((GLASS_REVERSE, LAMP_PANEL, GUIDE, LIGHT_BOX, BOTTOM_BOARD) if address == 4 else ()))
			add(device(identifier, label, "lamp", LAMP, address, "used", refs, notes, code, **({"quantity": 2} if address == 4 else {})), code, located(identifier, "emitter", [f"L{address}"], geometry))
		elif address == FULL_BONUS_FLAG:
			require(chart[code]["printed"] == "Not Used", f"{code}: the chart names a load")
			refs = (CHART, DRIVER_BOARD, RUNTIME, ABOVE)
			add(device("signal.bonus-over-10000", "Bonus Above 10,000 Flag", "virtual", LAMP, address, "used", refs, "On while the bonus is above 10,000, together with lamp 32 and one of 23 to 27. The driver board has transistor Q13 here, but the chart prints \"Not Used\", and the playfield has no insert left, so nothing lights.", code), None, not_applicable("virtual", *refs))
		else:
			if address <= 36:
				require(chart[code]["printed"] == "Not Used", f"{code}: the chart names a load")
				refs, notes = (CHART, DRIVER_BOARD, ABOVE, RUNTIME), "The chart prints \"Not Used\", and each of the 29 playfield inserts belongs to another output. The ROM raises the address in its lamp test. In play it does so only if the host closes switch 62, a position the machine does not fit: the ROM then lights most of its lamps at once."
			elif address <= 44:
				refs, notes = (INPUT_BOARD, DRIVER_BOARD, CORE, RUNTIME), "The CPU can write this bit and the lamp test raises it, but the factory drawing marks its strobe Not Used and the driver board stops at 36 lamps."
			else:
				refs, notes = (CORE, PROFILE), "Tail of the emulator's lamp matrix; the System 1 driver never sets it."
			kind = "lamp" if address <= 36 else "virtual"
			add(device(dead_id(LAMP, address), f"Unfitted Lamp Address {address}", kind, LAMP, address, "unused", refs, notes, code if address <= 36 else None), code if address <= 36 else None, not_applicable("unused" if kind == "lamp" else "virtual", *refs))
	return outputs + hard_wired(geometry) + general_illumination(geometry)


def hard_wired(geometry: Geometry) -> list[dict[str, Any]]:
	"""The coils and backglass legends that no CPU output drives."""
	own = " No driver and no PinMAME address belong to it; the binding is this record's own."
	bumper = "The bumper's skirt closes a contact that fires the coil. Placed at the bumper, around whose axis it sits. Dead between games and after a tilt: its supply passes the contacts of the T and Q relays. A recreation fires it itself while solenoid 17 is on."
	outputs = []
	for number, side in enumerate(("left", "right"), 1):
		identifier = f"coil.pop-bumper-{side}"
		entry = device(identifier, f"{side.title()} Pop Bumper", "coil", DIRECT, number, "used", (CHART, GUIDE, COIL_FEED, TABLE, ABOVE, BELOW), bumper + own, part_number="A-1496", quantity=1)
		entry["wiring"] = {"board": "Uncontrolled, playfield harness", "power_wire": "Brn-Blk"}
		entry["spatial"] = anchored(located(identifier, "effect", [f"Bumper{number}"], geometry), GUIDE, BELOW)
		outputs.append(entry)
	lockout = device("coil.coin-lockout", "Coin Lockout", "coil", DIRECT, 3, "used", (CHART, BOTTOM_BOARD), "Wired straight to ground, so it is powered whenever the machine is on, a tilt included." + own, part_number="A-16890", quantity=1, location="coin door")
	lockout["roles"] = ["cabinet.coin-door"]
	lockout["wiring"] = {"board": "Uncontrolled, bottom board harness", "power_connection": "A6J1-11", "power_wire": "Red", "return_component": "ground"}
	lockout["spatial"] = not_applicable("cabinet_or_service", CHART, BOTTOM_BOARD)
	outputs.append(lockout)
	flashing = " The common factory drawing of the light box gives it a #455 bulb, which blinks by itself; whether this game left the factory with one is not known."
	legends = (
		("lamp.ball-in-play-legend", "Ball in Play Legend", "A6J3-15", "Pur-Red", "red-green-green", "Not fitted. The chart lists a lamp for it and the common factory drawing of the light box has one, lit by the Q relay during a game. On this glass the words are printed on a yellow arrow under the small window, the reverse is covered there with the opaque coat, and neither of two photographed lamp panels has a lamp behind it."),
		("lamp.game-over-legend", "Game Over Legend", "A6J3-1", "Yel-Blk", "orange-blue-blue", "Lit between games, while the Q relay is off (lamp output 1). The match legend hangs on the same wire." + flashing),
		("lamp.match-legend", "Match Legend", "A6J3-1", "Yel-Blk", "orange-blue-blue", "The glass reads NUMBER TO MATCH, with an arrow to the small window. Lit between games, while the Q relay is off (lamp output 1), together with the game over legend on the same wire."),
		("lamp.tilt-legend", "Tilt Legend", "A6J3-10", "Wht-Brn-Blk", "slate-red-red", "Lit while the T relay is on (lamp output 2)."),
	)
	for number, (identifier, label, connection, wire, drawn, notes) in enumerate(legends, 1):
		fitted = number > 1
		refs = (CHART, LIGHT_BOX, GLASS, GLASS_REVERSE, LAMP_PANEL, LIT_PANEL, *((GUIDE,) if fitted else ()))
		entry = device(identifier, label, "lamp", LEGEND, number, "used" if fitted else "unused", refs, notes + f" The wire colour is the chart's; the common factory drawing of the light box, which gives the pin, has {drawn}." + own, location="backbox")
		entry["wiring"] = {"board": "Bottom board transformer, through a contact of the " + ("T" if number == 4 else "Q") + " relay", "power_connection": connection, "power_wire": wire, "return_connection": "A6J3-13", "return_wire": "Black", "nominal_voltage_v": 6.3, "voltage_type": "ac"}
		if fitted:
			entry["roles"] = ["cabinet.backglass"]
		entry["spatial"] = not_applicable("cabinet_or_service" if fitted else "unused", CHART, LAMP_PANEL)
		outputs.append(entry)
	return outputs


def general_illumination(geometry: Geometry) -> list[dict[str, Any]]:
	"""The three lighting circuits without a controller address."""
	sockets = illumination(geometry)
	own = " It has no driver and no PinMAME address; the binding is this record's own."

	def circuit(number: int, identifier: str, label: str, refs: tuple[str, ...], notes: str, wiring: dict[str, str], spatial: dict[str, Any], **physical: Any) -> dict[str, Any]:
		return {"id": identifier, "label": label, "kind": "gi", "binding": {"group": ILLUMINATION, "device": number}, "aliases": [], "availability": "used",
			"physical": {**physical, "notes": notes + own}, "wiring": {"board": "Bottom board transformer, uncontrolled", **wiring, "nominal_voltage_v": 6.3, "voltage_type": "ac"},
			"provenance": provenance(*refs), "spatial": spatial}

	holes = sum(row["place"] == "round hole" for row in sockets.values())
	playfield = circuit(1, "gi.playfield", "Playfield General Illumination", (CHART, GUIDE, BOTTOM_BOARD, ABOVE, RESTORED, BACK, BELOW, STAR_LAMPS, LEFT_TARGET, RIGHT_TARGET, RED_BANK, TABLE),
		f"On whenever the machine is on, except during a tilt: its current passes a contact of the T relay, so it is dark while lamp output 2 is on. The {len(sockets)} sockets are counted on photographs. {holes} stand in round holes of the board; the underside of a complete game shows a socket behind each but the one beside the red bank, which wires hide and whose light a lit playfield shows from above. "
		"Four stand under the star rollover buttons, each on a bracket at the side of its opening; they are placed at the socket, and the light shows at the button, where switch 74 is placed. There is one in the round hole of each standup target, behind the target. The two bumpers have a lamp each: lit playfields show both caps glowing, and no controlled lamp belongs to them. Bulbs #44 or #47. The wires below are the factory's common bottom board drawing C-19393; the chart prints the same circuit's fused wire as Brn-Red.",
		{"power_connection": "A6P5-1", "power_wire": "Red-Orn-Orn", "return_connection": "A6P4-7", "return_wire": "Black"},
		{"status": "validated", "placements": [{"id": illumination_id(name), "role": "emitter", "space": "playfield", "x": row["point"][0], "y": row["point"][1], "provenance": provenance(*row["sources"])} for name, row in sockets.items()]}, location="playfield", quantity=len(sockets))
	backbox = circuit(2, "gi.backbox", "Backbox General Illumination (Name and Scene Lights)", (CHART, GUIDE, BOTTOM_BOARD, LIGHT_BOX, LAMP_PANEL, LIT_PANEL),
		"Twenty lamps that light the name and the scene on the backglass, counted on the photographed lamp panels of two machines. On whenever the machine is on, a tilt included: no relay contact lies in the circuit. The legends Game Over, Match and Tilt share its return but are switched by the Q and T relays.",
		{"power_connection": "A6J3-12", "power_wire": "Red", "return_connection": "A6J3-13", "return_wire": "Black"}, not_applicable("cabinet_or_service", CHART, LAMP_PANEL), location="backbox", quantity=20)
	coins = circuit(3, "gi.coin-chutes", "Coin Chute Lights", (CHART, BOTTOM_BOARD, LIGHT_BOX),
		"Two lamps behind the coin chutes. They hang on the fuse of the playfield circuit but branch off on the bottom board, before the T relay, so a tilt leaves them on.",
		{"power_connection": "A6J1-7", "power_wire": "Red-Orn-Orn", "return_connection": "A6J1-14", "return_wire": "Black"}, not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="coin door", quantity=2)
	backbox["roles"], coins["roles"] = ["cabinet.backglass"], ["cabinet.coin-door"]
	return [playfield, backbox, coins]


def build_mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> dict[str, Any]:
		return {"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(SCRIPT, CORPUS, RUNTIME, *refs)}

	def targets(*names: str) -> list[str]:
		return [TARGETS[address][0] for name in names for address in BANKS[name]["switches"]]

	bank = " At rest all targets stand. A struck target drops, closes its switch and stays down. The coil fires together with the other two resets, when the last of the ten targets has dropped and whenever a ball is served; a completed colour stays down until then. The ROM cannot drop a target and has no other sign that the reset worked than the switches opening."
	supply = " Each has an A-17875 coil of its own, fed directly by the button and live only while the Q relay is on and the T relay is off."
	return [
		mechanism("white-yellow-targets", "White and Yellow Targets, One Reset Group", "drop_target_bank", [SOLENOIDS[6][0]], targets("white", "yellow"), "The white target stands alone left of the centre, the two yellow ones side by side in the middle. One long plate under the playfield carries them and the three purple ones, but it has two shafts: the coil at its left end lifts the white and yellow targets, the one at its right end the purple ones." + bank, CHART, CARD, IPDB, TARGET_PLATE, BELOW),
		mechanism("purple-targets", "Purple Targets, Three-Target Bank", "drop_target_bank", [SOLENOIDS[7][0]], targets("purple"), "Three targets in line, right of the centre, numbered from the left. They share the long plate with the white and yellow targets, but have a shaft and a coil of their own." + bank, CHART, CARD, IPDB, TARGET_PLATE, BELOW),
		mechanism("red-targets", "Red Targets, Four-Target Bank", "drop_target_bank", [SOLENOIDS[8][0]], targets("red"), "Four targets in a slanting line at the upper left, numbered from the front." + bank, CHART, CARD, BELOW),
		mechanism("swinging-target", "Swinging Target", "other", [], ["switch.swinging-target"], "A flat target on a horizontal axle in the middle of the playfield. A ball spins it, and every closure of its switch scores and adds an advance. The two sides of the plate carry a sword at different angles, so that the spinning target seems to show crossed swords. No coil belongs to it.", CHART, CARD, IPDB, BELOW),
		mechanism("outhole", "Outhole and Shooter Lane", "kicker", ["coil.outhole"], ["switch.outhole"],
			"One ball and no trough. The ball rests in the outhole behind the apron and closes the switch; at the end of a ball the ROM counts out the bonus and then, if another ball is due, fires the kicker, which throws the ball right into the shooter lane. The coil is pulsed about four times a second until the switch opens. The player shoots the ball with a manual plunger; no switch watches the lane. With the ball home, the new ball is set up when the outhole switch opens: that is when the banks are raised and the lamps start afresh. If the outhole is already empty when a game is started, the ROM fires the kicker once and sets up ball 1 without waiting for the switch. A ball that comes home before anything has scored is served again and does not count.", CHART, GUIDE, BELOW),
		mechanism("pop-bumpers", "Two Pop Bumpers", "other", ["coil.pop-bumper-left", "coil.pop-bumper-right"], ["switch.pop-bumper-left-firing", "switch.pop-bumper-right-firing", "switch.pop-bumpers"],
			"Side by side at the upper middle and right. The skirt closes a contact that fires the bumper's A-1496 coil directly, powered through the contacts of the T and Q relays, so both are dead between games and after a tilt. A second contact, closed by the moving coil, tells the ROM to score. No PinMAME output reports the coils: a recreation fires a bumper itself while solenoid 17 is on.", CHART, GUIDE, COIL_FEED, BELOW),
		mechanism("left-flippers", "Left Flippers (Lower and Upper)", "other", [FLIPPERS[48][0]], ["switch.left-flipper-button", "switch.left-flippers-end-of-stroke"],
			"Two flippers one behind the other at the left, moved together by the left button." + supply, CHART, GUIDE, COMMON),
		mechanism("right-flippers", "Right Flippers (Lower and Upper)", "other", [FLIPPERS[46][0]], ["switch.right-flipper-button", "switch.right-flippers-end-of-stroke"],
			"Two flippers one behind the other at the right, moved together by the right button." + supply, CHART, GUIDE, COMMON),
		mechanism("game-and-tilt-relays", "Game Over (Q) and Tilt (T) Relays", "other", ["relay.game-over-q", "relay.tilt-t"], ["switch.tilt", "switch.slam-tilt"],
			"Q pulls in when the outhole switch opens for the first ball, or soon after the start if the outhole is empty, and stays in to the end of the game, apart from drop-outs of some 0.02 s at a later serve. It gives the flippers and the bumpers their power and switches the backglass legends. A tilt pulls T in. T's contacts cut the flippers, the bumpers, the controlled playfield lamps and the playfield's general illumination, and nothing scores. With option S12 on the outhole kicker keeps its supply: the ROM pulses it while the tilted ball lies in the outhole, and lets T go when the outhole switch opens, just before it raises the banks. "
			"With S12 off the game ends at once: T and Q both drop within a few hundredths of a second, and the ball that then reaches the outhole is not kicked. Opening a slam contact ends the game too, with three knocks; Q drops about 1.4 seconds later. The ROM goes on publishing the lamps it wants lit during a tilt, so a recreation must darken all playfield lamps itself while lamp 2 is on, but not the High Game to Date and Shoot Again legends of the backglass, which have a direct feed.", GUIDE, CHART, COIL_FEED, LAMP_FEED, BOTTOM_BOARD, LIGHT_BOX),
	]


def build_sources(root: Path) -> list[dict[str, Any]]:
	def excerpt(name: str, locator: str) -> dict[str, Any]:
		path = EXCERPTS / f"{name}.md"
		return {"id": name, "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, 2026-12-24", "reviewed": True}

	runs = load_json(root / RUNS_PATH)
	core = f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/"
	external = f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}"
	artifacts = f"external:pinmame-review-artifacts/{MACHINE_ID}"
	unlicensed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed"}

	def photo(identifier: str, name: str, uri: str, locator: str, attribution: str, acquired: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": "human_review", "uri": uri, "sha256": RETAINED[name], "locator": f"{locator} Retained as {artifacts}/{name}.",
			"original_filename": name.rsplit("/", 1)[-1].removeprefix("ipdb-").removeprefix("t2-").removeprefix("g-"), **unlicensed, "attribution": attribution, "acquired_at": acquired, **({"excerpts": list(excerpts)} if excerpts else {})}

	def ipdb(identifier: str, picture: int, image: int, title: str, photographer: str, second: int, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, f"photos/ipdb-image-{image}.jpg", f"https://www.ipdb.org/images/2159/image-{image}.jpg", f"IPDB machine 2159 (https://www.ipdb.org/machine.cgi?id=2159), picture {picture}: {title}", f"{photographer}, hosted by the Internet Pinball Database", f"2026-12-23T23:{second // 100}:{second % 100:02}Z", *excerpts)

	def restoration(identifier: str, name: str, post: int, title: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, f"pinside/t2-pinside_forum_{post}_{name}.jpg", "https://pinside.com/pinball/forum/topic/sinbad-restoration/gallery/page/2", f"Pinside topic \"Sinbad Playfield Restoration\", picture of post {post}: {title}", "Pinside forum contributor", "2026-12-23T23:38:36Z", *excerpts)

	def gallery(identifier: str, name: str, title: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, f"pinside/g-pinside_archive_403_{name}.jpg", "https://pinside.com/pinball/machine/sinbad/gallery", f"Pinside machine gallery, image {name}: {title}", "Pinside gallery contributor", "2026-12-23T23:38:36Z", *excerpts)

	def drawing(identifier: str, name: str, locator: str, section: str) -> dict[str, Any]:
		original = name.removeprefix("pinrepair-")
		return {"id": identifier, "kind": "manual", "uri": f"http://www.pinrepair.com/sys1/{original}", "sha256": RETAINED[f"web/{name}"], "locator": f"{locator} Retained as {artifacts}/web/{name}.",
			"original_filename": original, **unlicensed, "attribution": "D. Gottlieb & Co., reproduced by PinRepair", "acquired_at": "2026-12-23T17:04:00Z", "excerpts": [excerpt("factory-drawings", section)]}

	def corpus(identifier: str, name: str, digest: str, locator: str, attribution: str) -> dict[str, Any]:
		quoted = name.replace(" ", "%20").replace("(", "%28").replace(")", "%29")
		return {"id": identifier, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/{quoted}", "revision": CORPUS_REVISION, "sha256": digest, "known_working": True,
			"locator": f"{locator} Retained as {external}/corpus/{name}.", "license": "NOASSERTION", "attribution": attribution, "excerpts": [excerpt("corpus-script", f"Section `{name}`")]}

	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	old_mame = {"license": "PinMAME old MAME license: the file carries no BSD-3-Clause marker (pinned LICENSE)", "attribution": "PinMAME contributors"}
	library = {"license": "NOASSERTION", "attribution": "VPinMAME script-library contributors"}
	authors = "kruge99, pinuck"
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": core + "gts1.c", "revision": REVISION, "sha256": "371af3b41e0ece017b4b0734c43565e0d9ffa70d1af42acb43583353e0e0c7ee",
			"locator": "GTS1_sw2m, port_w, lamp_w, GTS1_vblank, SWITCH_UPDATE and the GTS1C machine", **old_mame},
		{"id": COMMON, "kind": "pinmame_core", "uri": core + "core.c", "revision": REVISION, "sha256": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
			"locator": "core_updateSw, core_getSol, core_getSw and core_getDip", **old_mame},
		{"id": GAME, "kind": "pinmame_core", "uri": core + "gts1games.c", "revision": REVISION, "sha256": "1693527852b4d66e6a83d91f9b37d99b25d209c2196634d2c7920905bb1dc7c0",
			"locator": "sys1_disp; INIT_S1 of sinbad and sinbadn, both with sys1_disp; 412.cpu and 412no1.cpu; the two game entries on gl_mGTS1C with GAME_USES_CHIMES", **old_mame},
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "locator": "PinmameGetGames", **bsd},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts1.json", "revision": "repository", "locator": "Address rules and notes of the System 1 profile", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": CHART, "kind": "manual", "uri": f"http://www.pinballrebel.com/pinball/cards/Tech_Charts/{CHART_FILE}", "sha256": CHART_SHA256, "revision": "undated",
			"locator": f"One page: fuse list, switch matrix, lamps and solenoids. An enthusiast's chart redrawn from the factory documents, not a factory print. IPDB lists the factory manual but withholds it for copyright; the curator script checks every strobe, return and driver pin of the chart against the factory drawings of the common boards. Which load hangs on which line rests on the chart, the ROM runs and the table. Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/{CHART_FILE}.",
			"original_filename": CHART_FILE, **unlicensed, "attribution": "Inkochnito (www.inkochnito.nl), hosted by Pinball Rebel", "acquired_at": "2026-12-23T23:26:50Z",
			"excerpts": [excerpt("technical-chart", "The whole page")]},
		{"id": GUIDE, "kind": "human_review", "uri": "http://www.pinrepair.com/sys1/", "sha256": RETAINED["web/pinrepair-sys1.html"], "locator": f"Gottlieb System 1 repair guide. Retained as {artifacts}/web/pinrepair-sys1.html.",
			"license": "NOASSERTION", "attribution": "PinRepair (Clay Harrell)", "acquired_at": "2026-12-23T14:20:00Z", "excerpts": [excerpt("pinrepair-system-1", "Boards, relays, slam and tilt switches, option switches, bookkeeping and coils")]},
		drawing(DRIVER_BOARD, "driver2.gif", "Schematic diagram PB00-X111 issue 2 of the master driver board: transistor, type and pin of all 44 outputs.", "Section \"Master driver board\""),
		drawing(SWITCH_BOARD, "pinrepair-cpu3.gif", "Schematic diagram PB00-X101 issue 1 of the control board, page 2: strobes, returns and their pins.", "Section \"Control board, switch matrix\""),
		drawing(INPUT_BOARD, "pinrepair-cpu4.gif", "The same drawing, page 3: direct inputs, lamp data strobes and option switches.", "The section on page 3 of the control board drawing"),
		drawing(COIL_FEED, "pinrepair-s1coils2.gif", "Bumper, kicking rubber and flipper circuit with the T and Q contacts, common to System 1. This game has no kicking rubber.", "Section \"Relay contacts\", s1coils2.gif"),
		drawing(LAMP_FEED, "pinrepair-s1lamps.gif", "Controlled-lamp circuit with the T contact, common to System 1.", "Section \"Relay contacts\", s1lamps.gif"),
		drawing(BOTTOM_BOARD, "bottom1.gif", "Bottom board schematic C-19393, common to System 1: the 6 V DC and 25 V DC supplies and where they go.", "Section \"Bottom board and light box\", C-19393"),
		drawing(LIGHT_BOX, "bottom2.gif", "Bottom board and light box schematic C-19410, common to System 1: the backglass legends, their feeds and their bulbs.", "Section \"Bottom board and light box\", C-19410"),
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{external}/extracted/script.vbs", "sha256": SCRIPT_SHA256, "revision": "1.0", "known_working": False,
			"locator": "Switch, solenoid and lamp bindings and the drop-target banks. The retained table itself has not been played for this record", "license": "NOASSERTION", "attribution": authors, "acquired_at": "2026-12-23T23:25:49Z",
			"excerpts": [excerpt("vpx-runtime", "Bindings of the retained script")]},
		corpus(CORPUS, CORPUS_FILE, CORPUS_SCRIPT_SHA256, "A changed version of the retained table's script in the pinned corpus of known-working scripts. All switch, solenoid and lamp bindings are the same.", authors + "; vpxtable_scripts contributors"),
		corpus(SECOND_CORPUS, SECOND_CORPUS_FILE, SECOND_CORPUS_SCRIPT_SHA256, "The script of another version of the table in the same corpus. It pulses switch 13 for the right bumper, which is wrong, and has more rubbers on switch 54; everything else agrees.", authors + "; vpxtable_scripts contributors"),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{external}/{TABLE_FILE.replace(' ', '%20')}", "sha256": TABLE_SHA256, "revision": "1.0",
			"locator": f"Bounds left=0 top=0 right=952 bottom=1974; coordinates are x/952 and y/1974. Its playfield picture (extracted/images/sinbad playfield.png) is a squared-up photograph of a real bare board and is read in the same coordinates. Extracted with vpxtool git:v0.33.3: {EXTRACTED_FILES} files, {EXTRACTED_BYTES} bytes, manifest SHA-256 {MANIFEST_SHA256}.",
			"original_filename": TABLE_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": authors, "acquired_at": "2026-12-23T23:25:49Z"},
		{"id": LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/gts1.vbs", "sha256": LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "Switch and solenoid constants, key handlers", **library, "excerpts": [excerpt("gts1-library", "Constants and flipper keys")]},
		{"id": CORE_LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/core.vbs", "sha256": CORE_LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "cvpmDropTarget, cvpmBallStack and the flipper callback numbers the table relies on", **library,
			"excerpts": [excerpt("core-library", "Ball stack, drop targets, game-on switch and flipper callbacks")]},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATH.as_posix()}", "sha256": sha256(root / RUNTIME_PATH), "revision": REVISION,
			"locator": f"{len(runs['runs'])} harness runs of sinbad and sinbadn, listed with their digests in {RUNS_PATH.as_posix()} beside that of the folder's manifest.json, and retained under external:runtime-evidence/{MACHINE_ID}: switch, lamp and solenoid tests, scoring, the order of the banks, award rules, option switches and coin settings. {runs['rom_note']}",
			"license": "MIT", "attribution": "Generated locally from pinned PinMAME and an authorized ROM; ROM files are not redistributed"},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2159", "sha256": RETAINED["ipdb-2159-page.json"], "source_id": "ipdb:2159",
			"locator": f"D. Gottlieb & Company, model 412, February 1978, System 1, 4 players, 12,000 units; design Ed Krynski, art Gordon Morison; 4 flippers, 2 pop bumpers, 4 star rollovers, 2 standup targets, drop targets in banks of 3, 3 and 4, 1 spinning target; \"The white target and yellow targets are reset by one coil and the purple targets are reset by a separate coil.\" Retained as {artifacts}/ipdb-2159-page.json.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "acquired_at": "2026-12-23T23:54:38Z"},
		ipdb(CARD, 26303, 10, "factory instruction card B-18311-1 for five balls.", "John Gray", 2807, excerpt("instruction-card", "Section \"Card B-18311-1, replays\"")),
		ipdb(SECOND_CARD, 8944, 5, "a complete playfield with its lamps on, and the card B-18312-1 on the apron.", "Vic Camp", 2754, excerpt("instruction-card", "Section \"Card B-18312-1, extra balls\"")),
		ipdb(LEFT_TARGET, 35223, 20, "the left side of a complete playfield with its lamps on, with the bulb behind the standup target.", "Lindsey Rupertus", 2820, excerpt("playfield-photos", "Section \"Lamps on\"")),
		ipdb(RIGHT_TARGET, 35226, 23, "the upper right of the same playfield, with the bulb behind the standup target.", "Lindsey Rupertus", 2823, excerpt("playfield-photos", "Section \"Lamps on\"")),
		ipdb(RED_BANK, 35227, 24, "the middle of the same playfield, with the light beside the red bank and both bumper caps lit.", "Lindsey Rupertus", 2825, excerpt("playfield-photos", "Section \"Lamps on\"")),
		ipdb(GLASS, 48344, 27, "backglass from the front.", "Jean-Pierre Renault", 2829, excerpt("backbox-photos", "Display windows, legends and lamps")),
		ipdb(GLASS_REVERSE, 48345, 28, "reverse of the backglass, with the legends that need a lamp.", "Jean-Pierre Renault", 2831, excerpt("backbox-photos", "Display windows, legends and lamps")),
		ipdb(LAMP_PANEL, 48346, 29, "the lamp panel behind the glass.", "Jean-Pierre Renault", 2832, excerpt("backbox-photos", "Display windows, legends and lamps")),
		gallery(LIT_PANEL, "c6cd539493b9", "the lamp panel of another machine with its lamps on, the game over and match lamps among them.", excerpt("backbox-photos", "Display windows, legends and lamps")),
		gallery(SECOND_LIT_PANEL, "a196255532e6", "the reverse of the same machine's glass and the edge of its lamp panel, with the high game lamp lit too.", excerpt("backbox-photos", "Display windows, legends and lamps")),
		restoration(ABOVE, "6b879c1c3497", 3914387, "the bare original board in its cabinet.", excerpt("playfield-photos", "Section \"Two bare playfields from above\"")),
		restoration(RESTORED, "fd088384adbf", 3981787, "the board that replaced it, bare.", excerpt("playfield-photos", "Section \"Two bare playfields from above\"")),
		restoration(BACK, "bcfc9ec22654", 3924745, "the back of the original board, its lamp openings lined with blue tape.", excerpt("playfield-photos", "Section \"The back of the original board\"")),
		restoration(TARGET_PLATE, "f2f596eb651d", 3934717, "the plate of the white, yellow and purple targets with its two shafts and coils.", excerpt("playfield-photos", "Section \"The long bank taken out\"")),
		ipdb(BELOW, 31391, 8, "underside of a complete game.", "Jim Palson", 2803, excerpt("playfield-photos", "Section \"From below\"")),
		gallery(STAR_LAMPS, "8294090050d8", "the rear of an underside with the lamps on, among them those of the star buttons.", excerpt("playfield-photos", "Section \"From below\"")),
		gallery(WEIGHTED_TILT, "a7bbfa902c85", "the middle of the same underside, with the weighted tilt switch.", excerpt("playfield-photos", "Section \"From below\"")),
		gallery(OUTHOLE_UNIT, "7c61b798e253", "the front of the same underside, with the outhole kicker.", excerpt("playfield-photos", "Section \"The outhole coil\"")),
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	return assemble(root, Geometry(root))


def assemble(root: Path, geometry: Geometry) -> dict[str, Any]:
	drivers = (
		("sinbad", "gts1", "Sinbad", "Game PROM 412.cpu on the System 1 board with chimes. gts1 is the shared system set and not a game. The electromechanical Sinbad for four players and Eye Of The Tiger for two are other machines."),
		("sinbadn", "sinbad", "Sinbad (Norway)", "Game PROM 412no1.cpu on the same boards; its switch, lamp and solenoid tests and its scoring are the same. It gives no replays and no extra balls on the playfield: the lit special and the lit extra ball score 50,000 points each time the rollover is passed, and their lamps stay on until the ball is over. S11 has no effect on that. These awards were run with three balls a game only."),
	)
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Sinbad", "manufacturer": "Gottlieb", "year": 1978, "kind": "physical_pinball", "model_number": "412 SS", "ipdb_id": 2159, "opdb_id": "G4xqN-MD1Rj",
			"playfield": {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": provenance(TABLE)}},
		"controller": {"platform": "pinmame.gts1", "hardware_generation": "0x100000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": STATUS, "missing": [], "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
		"drivers": [{"id": identifier, "clone_of": parent, "description": description, "year": "1978", "manufacturer": "Gottlieb", "flags": 0, "physical_compatibility": "identical", "variant_notes": notes} for identifier, parent, description, notes in drivers],
		"inputs": build_inputs(root, geometry), "outputs": build_outputs(root, geometry),
		"displays": [{"id": f"display.{slug}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", GAME, GLASS), "provenance": provenance(GAME, RUNTIME, GLASS)} for index, (slug, label, start, width) in enumerate(DISPLAYS)],
		"mechanisms": build_mechanisms(), "relationships": [], "sources": build_sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}


def build_spatial_report(definition: dict[str, Any], geometry: Geometry, root: Path = ROOT) -> dict[str, Any]:
	photos, devices = load_json(root / PHOTOS_PATH), definition["inputs"] + definition["outputs"]
	placed = [entry for entry in devices if entry["spatial"]["status"] == "validated"]
	placements = {placement["id"]: placement for entry in placed for placement in entry["spatial"]["placements"]}

	def rows(entries: dict[str, str]) -> dict[str, dict[str, Any]]:
		"""placement id -> the part it stands for, its distance in each photograph and how far the table object is off."""
		result = {}
		for identifier, name in entries.items():
			placement = placements[identifier]
			result[identifier] = {"part": name, "point": [placement["x"], placement["y"]], "photographs": geometry.checks.get(name, {}), **({"table_object": geometry.table[name]} if name in geometry.table else {})}
		return result

	def named(identifier: str, names: list[str]) -> dict[str, str]:
		return {f"{identifier}" + (f"-{index}" if len(names) > 1 else ""): name for index, name in enumerate(names, 1)}

	switches: dict[str, str] = {f"{identifier}.sensor": name for identifier, _, name, _ in TARGETS.values()}
	for identifier, _, names, _ in PLAYFIELD_SWITCHES.values():
		switches |= {key: name for key, name in named(f"{identifier}.sensor", names).items() if name not in geometry.parts}
	pivots = {name: {"part": "pivot", "point": geometry.point(name)[0], "photographs": geometry.checks[name], "table_object": geometry.table[name]} for _, _, names, _ in FLIPPERS.values() for name in names}
	bumpers = {f"coil.pop-bumper-{side}.effect": f"Bumper{number}" for number, side in enumerate(("left", "right"), 1)}
	lamps = {f"{identifier}.emitter": f"L{address}" for address, (identifier, *_) in LAMPS.items()}
	lighting = {illumination_id(name): {"place": row["place"], "point": row["point"], "photographs": row["checks"]} for name, row in illumination(geometry).items()}
	below = {identifier: next(name for name, point in geometry.parts.items() if point == [placement["x"], placement["y"]]) for identifier, placement in placements.items() if placement["provenance"]["source_refs"] == [BELOW]}
	covered = {**switches, **bumpers, **lamps, **lighting, **below}
	require(set(covered) == set(placements), f"placements without a check: {sorted(set(covered) ^ set(placements))}")
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": WIDTH, "bottom": HEIGHT}, "x": "x/952; 0=left, 1=right", "y": "y/1974; 0=rear/backglass, 1=apron/player"},
		"extraction": {"fail_closed": True, "source_ref": TABLE, "file_count": EXTRACTED_FILES, "total_bytes": EXTRACTED_BYTES, "manifest_sha256": MANIFEST_SHA256, "manifest_uri": f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}/extracted/manifest.json"},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "spatial_candidates_sha256": CANDIDATES_SHA256, "technical_chart_sha256": CHART_SHA256,
			"objects_seed_sha256": sha256(root / OBJECTS_PATH), "photos_seed_sha256": sha256(root / PHOTOS_PATH), "playfield_picture_sha256": photos["board"]["sha256"], **{f"photo_{view}_sha256": photos[view]["sha256"] for view in VIEWS}},
		"placed_device_count": len(placed), "placement_count": len(placements), "not_applicable_device_count": len(devices) - len(placed),
		"limits": LIMITS | {"table_object": TABLE_LIMIT, "rubber_of_a_contact": RUBBER_LIMIT, "star_socket": STAR_SOCKET_LIMIT},
		"photograph_controls": geometry.counts,
		"switches": rows(switches), "coils_at_table_objects": rows(bumpers), "flipper_pivots": pivots, "lamps": rows(lamps), "general_illumination": lighting,
		"seen_from_below": {identifier: {"part": name, "point": geometry.parts[name]} for identifier, name in sorted(below.items())},
		"under_playfield_parts": geometry.parts,
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used playfield device has a placement that agrees with a photograph of a real playfield, or was measured in one, and every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	hashes, limits, controls = report["source_hashes"], report["limits"], report["photograph_controls"]

	def cells(row: dict[str, Any]) -> str:
		shown = [f"{found['distance']}{' *' if found['beyond'] else ''}" if (found := row["photographs"].get(view)) else "" for view in VIEWS]
		return " | ".join(shown)

	def table(title: str, text: str, entries: dict[str, dict[str, Any]], object_heading: str = "Table object") -> list[str]:
		return ["", f"## {title}", "", text, "", f"| Placement | Part | x | y | {object_heading} | From above | Second board | On the back | From below |", "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
			*(f"| `{identifier}` | {row.get('part', row.get('place'))} | {row['point'][0]} | {row['point'][1]} | {row.get('table_object', '')} | {cells(row)} |" for identifier, row in entries.items())]

	lines = ["# Sinbad (Gottlieb, 1978) spatial audit", "",
		f"Retained VPX SHA-256 `{hashes['table_sha256']}`; script `{hashes['embedded_script_sha256']}`; {report['extraction']['file_count']}-file extraction manifest `{report['extraction']['manifest_sha256']}`.", "",
		"Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Method", "",
		"No factory location drawing is available. The table stretches a squared-up photograph of a real bare board, marked SINBAD 412SS, over its whole playfield. Every hole, insert, slot and opening read in that picture therefore has table coordinates directly, and the table's own objects are compared with it. "
		"Four photographs of other playfields test the picture and the objects: a bare board in its cabinet from above, a second bare board from above, the back of the first one, and the underside of a complete game. Each is fitted with a plane homography ([tool](../../../tools/photo_fit.py)) through parts read in it ([seed](../../../tools/seeds/gottlieb/sinbad-1978-photos.json)).", "",
		f"The tables below give, for each photograph, how far a part is from where that photograph shows it. The part itself takes no share in the fit. Holes, slots, screw and nail holes, two printed corners and the marks of the rollovers, bumpers and flippers hold the fits, and from below also the lamp sockets in the round holes of the general illumination. The drilled opening of one insert, that of the red rollover, holds the photograph from below too; its own lamp is checked without it. No lamp in an insert and no star button socket holds a fit. The build stops above {limits['above']} from above and on the back and {limits['below']} from below. A `*` marks a part that the other points of the photograph do not surround, in the photograph itself or in table coordinates, so that its value is an extrapolation there. Every placement with values has at least one without it. The drop targets and the three contacts in the notches of their slots have no value at all: they were measured against the playfield picture alone, as the text below the table's heading says. An empty cell means that the part cannot be seen or was not read. "
		f"The column *Table object* is the distance of the table's own object from the part in the playfield picture, at most {limits['table_object']} apart from the exceptions named in the text.", "",
		f"The photographs are held by {controls['above']} points (from above), {controls['restored']} (second board), {controls['back']} (back) and {controls['below']} (from below). They reach from the nails along the rear edge to the screw holes at the apron (both boards from above) or the bolts of the front hinges (from below). On the back and from below the opening of the ball lane holds the front corner as well. The picture of the table does not show that opening clearly, so its corners come from the photograph of the second board."]
	lines += table("Switches", "Rollovers and targets are placed at the table's objects, the 10-point contacts and the stem of the swinging target at their holes and notches in the playfield picture. The table marks the rubber in front of a 10-point contact, "
		f"so that its object may be as much as {limits['rubber_of_a_contact']} away. A drop target's value is its distance from the line of its slot, inside which the targets also have to lie in order. The slots and the three notches in them were read in the playfield picture alone; the points of both photographs from above surround all of them. "
		"The two standup targets stand in the front part of a large round hole, with a lamp behind them. The photographs give the centre of the hole and the table the target, so the values in the table's column are larger there; the target has to lie inside the rim of its hole.", report["switches"])
	lines += table("Coils at table objects", "A bumper coil sits around the bumper's axis.", report["coils_at_table_objects"])
	lines += table("Flipper pivots", "Not placements: the flipper coils are placed where they hang, in the last section. Their notes name these pivots.", report["flipper_pivots"])
	lines += table("Lamps", "The table's lights are inserts without a bulb. Each lamp is placed at the centre of its insert in the playfield picture, and the opening drilled behind the insert (on the back) or the socket itself (from below) has to be there too. The sockets stand above the wood, so they come out farther from the middle of the picture from below.", report["lamps"])
	lines += table("General illumination", f"Without a controller address. Lamps in round holes are placed at the centre of the hole in the playfield picture, and the value from below is that of the socket. The lamp of a star button is placed at its socket, measured from below, because it hangs on a bracket at the side of the opening; its value is the distance from the socket to the middle of the button, at most {limits['star_socket']}. For the lamps of the standup targets and the bumpers the values are those of the hole and of the bumper; the bulbs themselves are seen in photographs of lit playfields.", report["general_illumination"], "")
	lines += ["", "## Measured from below", "", "These parts can be seen in the photograph of the underside only. The points of that photograph surround all of them, both in the photograph itself and in table coordinates.", "", "| Placement | Part | x | y |", "| --- | --- | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['part']} | {row['point'][0]} | {row['point'][1]} |" for identifier, row in report["seen_from_below"].items()]
	placed = {row["part"] for row in report["seen_from_below"].values()}
	lines += ["", "Other parts read there, which no placement uses. The two relays lie behind the points that hold the photograph, so their positions are coarse.", "", "| Part | x | y |", "| --- | ---: | ---: |"]
	lines += [f"| {name} | {x} | {y} |" for name, (x, y) in report["under_playfield_parts"].items() if name not in placed]
	return "\n".join([*lines, "", "## Decision", "", report["promotion_decision"], ""])


def check_external_evidence() -> None:
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.spatial import extract_spatial_candidates

	def verify(path: Path, expected: str) -> None:
		require(path.is_file() and sha256(path) == expected, f"missing or changed external evidence: {path}")

	if text := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		root, board = Path(text) / VPX_RELATIVE, load_json(ROOT / PHOTOS_PATH)["board"]
		for path, expected in ((TABLE_FILE, TABLE_SHA256), ("extracted/script.vbs", SCRIPT_SHA256), ("spatial-candidates.json", CANDIDATES_SHA256), (f"corpus/{CORPUS_FILE}", CORPUS_SCRIPT_SHA256), (f"corpus/{SECOND_CORPUS_FILE}", SECOND_CORPUS_SCRIPT_SHA256),
			(board["picture"], board["sha256"]), ("libraries/gts1.vbs", LIBRARY_SHA256), ("libraries/core.vbs", CORE_LIBRARY_SHA256), ("libraries/VPMKeys.vbs", KEYS_LIBRARY_SHA256)):
			verify(root / path, expected)
		require(check_manifest(root / "extracted", "sinbad") == MANIFEST_SHA256, "retained extraction manifest drift")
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
	geometry = Geometry(root)
	definition = assemble(root, geometry)
	report = build_spatial_report(definition, geometry, root)
	return {DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), REPORT_PATH: canonical_bytes(report),
		REPORT_MARKDOWN_PATH: render_report(report).encode("utf-8"), KNOWLEDGE_PATH: (root / KNOWLEDGE_SEED_PATH).read_bytes()}


def check(root: Path = ROOT) -> None:
	require(not (root / PARTIAL_PATH).exists(), "a stale partial Sinbad record exists beside the author-ready one")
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
	print("Sinbad curation is deterministic")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Deterministic, fail-closed curation of Gottlieb Count-Down (1979, System 1).

Wiring comes from the transcribed technical chart, checked against the factory drawings, runtime behaviour from the pinned harness runs,
and geometry from the retained table and photographs of real playfields. A part of the table has to agree
with a photograph before it is written; a part under the board is placed where a photograph shows it.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import struct
import re
from pathlib import Path
from typing import Any

import photo_fit
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.count-down.1979"
SLUG = "gottlieb/count-down-1979"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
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
RUNTIME_PATH = Path("evidence/runtime/gts1/count-down-1979.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
EXTENDED_EXCERPTS = {"factory-drawings", "pinrepair-system-1", "playfield-photos", "backbox-photos"}
CHART_EXCERPT = EXCERPTS / "technical-chart.md"
FACTORY_EXCERPT = EXCERPTS / "factory-drawings.md"
GUIDE_EXCERPT = EXCERPTS / "pinrepair-system-1.md"

VPX_RELATIVE = Path("gottlieb/count-down-1979")
TABLES = {
	"archive-2020": {"file": "Count-Down (Gottlieb 1979).vpx", "sha256": "fdd77369c9b3a2c3bee940860d587717930c5496cd259b06e8494c67c4da39ac",
		"script": "7502b66aadae5c4609c3fb582f5aa25ccb34cd87c42819daa2f55bc08511cb52", "manifest": "77c5838dfac2307242f64ca288c0713597bbec0211d5827acd72e6dc203e7407",
		"candidates": "abc9396a01e1adaec16d5406c461b7093308984da187d1cdb136f2e26bf6aa7c", "files": 498, "bytes": 15815176},
	"vpw-1.0.0": {"file": "Count-Down (Gottlieb 1978) VPW v1.0.0.vpx", "sha256": "911a8869170a1519e69fe453dd1fa9ec13110727316f10c6f3200a623977fb05",
		"script": "039bd641c4e130633fc49c1b27ef54fb5955ad86e9f6e1b7f05e0d5f576e7392", "manifest": "6bb33465dfd12f8d3667d9a2a64f1d9568744454ded6e006aa3529be86cf7b5f",
		"candidates": "556f165f67aacaa679ea2834b5844b97cd50b7a12d5657e3cde811f5a9e2eb14", "files": 2179, "bytes": 279561074},
}
# The unreviewed record this one replaces.
PARTIAL_SHA256 = "afba3e253fb1f96832e9e313ecc0d160af0d5bc725cad16ae37e55711e508148"
LIBRARY_SHA256 = "554da222cdff8080854c9bf59ad891fd8f44f2a3013deba4f6f0d62058ca3d78"
CORE_LIBRARY_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
CHART_FILE = "Gottlieb_Count-Down_Tech_Chart.pdf"
CHART_SHA256 = "5171fb70a5774004296c9ff07edcfd59838cc49972ad314316094ac97c8e1f95"
# Retained pages and photographs under review-artifacts/<machine>/.
RETAINED = {
	"web/pinrepair-sys1.html": "d0ac75c13c9ffefe23e2a8e5bcaaef5acbda126d600d57d2bf47cb596bf6181a",
	"web/pinrepair-s15875_1.jpg": "794ef615630d5add94b3dc2357e7df34f15b4c0963cee9bbbc89fbbcabd77be6",
	"web/pinrepair-driver2.gif": "9965ab4534c969bd0e9ca3b1508fc22961b65223424147d975a6f2efbe76345e",
	"web/pinrepair-cpu3.gif": "b588e3cf8ba9694d35397dc48a6a1fdfb805fccbb9e97c117807ff3886f402ac",
	"web/pinrepair-cpu4.gif": "26328afccc4fd9cd86f1f718701e5d60982f75afd249c15506b1769cbba58a68",
	"web/pinrepair-s1coils2.gif": "029a5dd89d7790c95857d1cbb502c5d4a05958062834156570c413dec032f523",
	"web/pinrepair-s1lamps.gif": "edb96d8322cac69c4f48dfaad5574fcb4e12bbd0764cd2dec3f74e8a107737fe",
	"web/pinrepair-bottom1.gif": "76d21b21fff25a02616ef426809625e627265d6b18675ca4ac06d821e9e06cb6",
	"web/pinrepair-bottom2.gif": "23d85cd042fd9f06d4d1e3cb2739e8220c734c542f329236b9830128dbd07b96",
	"web/ipdb-573.html": "b04a0e1f5f4c70905bfd8a910cee2923eaf1dbd41b6b2554f09eea75cf1415ea",
	"photos/image-23.jpg": "1b3adbefe8e654344ea6aaf18c71f879db692b0232c71461bb1ed49c2b9b5623",
	"photos/image-35.jpg": "686a4486bc156f09b1800895134450bd4044ed4764d6b0922a10e6e9a0b06558",
	"photos/image-43.png": "eddcd82dc06d21d2ba609993c37378be43258cd7726d57d022dc9c7c43a02606",
	"photos/image-45.png": "465b565a8771899d88552a06628f65bb8b14538cb82496ae8a40a428b5fdba54",
	"photos/image-46.png": "d49c4bcdf82cc082920a10087da622ef00beea224682ee16224103bbe51684ad",
	"photos/pinside-349467/018_pinside_forum_7950019_19_f85d4f60eda3.jpeg": "d5f7f6a3f319ec7d3d7525c30fb3933548a6a2c6c0bd1d280c5b2d6226137938",
	"photos/pinside-349467/022_pinside_forum_7950019_17_12dd79f7e0e5.jpeg": "0a5809ca07bdf52117b5e881966ad9a48f23dc5000f6f36c32e18826eaf701e0",
	"photos/pinside-349467/187_pinside_forum_8402409_1_ad1293bbd917.jpeg": "5eb19a5b357dc31d314e10dfbd9bc641473fa7a6d1d7420ae9cc53b2a08ca97c",
	"photos/pinside-349467/188_pinside_forum_8402409_2_32b223e0aceb.jpeg": "f2dcc8afb7f98f34a171c45f6289195a37868c9500b8dc107588c8f2e391507a",
	"photos/pinside-349467/023_pinside_forum_7963407_e0e1888e267e.jpeg": "ba598c706dbe37ab60caaf4dc94d03ef454b73855b2f8cc2aef5bbbe2aca39d0",
	"photos/pinside-349467/169_pinside_forum_8336799_24_a45a7efa0113.jpeg": "6154eb58e90751698a0658da6db8feeb24856cad948d37daea26efbb8c5e5afe",
	"photos/pinside-349467/099_pinside_forum_8140345_10_e35b15c772ae.jpeg": "9b8feaaab10234f077a9be1fc67455d60e81d8a1a5bcf0007e21938e0ab31aa0",
}

CORE, COMMON, GAME = "pinmame.core.gts1", "pinmame.core.common", "pinmame.game.countdwn"
CATALOG, PROFILE, LEGACY = "pinmame.catalog.4ec52ff0ac13", "controller-profile.pinmame-gts1", "legacy.game.count-down"
CHART, GUIDE = "technical-chart.count-down", "repair-guide.system-1"
SWITCH_BOARD, INPUT_BOARD = "schematic.gottlieb-control-board-switches", "schematic.gottlieb-control-board-inputs"
COILS, DRIVER_BOARD, COIL_FEED, LAMP_FEED = "schematic.count-down-playfield-coils", "schematic.gottlieb-master-driver", "schematic.system-1-uncontrolled-coils", "schematic.system-1-controlled-lamps"
BOTTOM_BOARD, LIGHT_BOX = "schematic.system-1-bottom-board", "schematic.system-1-light-box"
SCRIPT, VPW, TABLE, LIBRARY, CORE_LIBRARY = "vpx-script.count-down-jpsalas", "vpx-script.count-down-vpw", "vpx-table.count-down-jpsalas", "vpm-library.gts1", "vpm-library.core"
RUNTIME = "runtime.count-down.service-tests-and-gameplay"
IPDB, CARD, GLASS = "ipdb.573", "photo.count-down.instruction-card", "photo.count-down.backglass-reverse"
ABOVE, BELOW, SAMPLE = "photo.count-down.stripped-playfield", "photo.count-down.under-playfield", "photo.count-down.sample-playfield"
RESTORATION = "photo.count-down.under-playfield-restoration"
BACKBOX = "photo.count-down.open-backbox"
BOARD, LIT, LIT_REAR = "photo.count-down.bare-board", "photo.count-down.lit-machine", "photo.count-down.lit-playfield-rear"
FUSE_CARD = "photo.count-down.open-cabinet"
VIEWS = {"above": ABOVE, "board": BOARD, "below": BELOW}
# The photographs that are fitted. The seed with the readings has to name the same files.
VIEW_FILES = {
	"above": "photos/pinside-349467/099_pinside_forum_8140345_10_e35b15c772ae.jpeg",
	"board": "photos/pinside-349467/018_pinside_forum_7950019_19_f85d4f60eda3.jpeg",
	"below": "photos/image-45.png",
}
SWITCH, DIP, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.input.dip", "pinmame.output.solenoid", "pinmame.output.lamp"
CONTACT, ILLUMINATION, DIRECT, LEGEND = "physical.input.direct", "physical.output.gi", "physical.output.direct", "physical.output.direct-lamp"
NAMESPACES = {SWITCH: "switch", DIP: "dip", SOLENOID: "coil", LAMP: "lamp"}

# The picture that the retained table stretches over its playfield, under the VPX sources: path, digest and size.
ARTWORK = ("gottlieb/count-down-1979/archive-2020/extracted/images/pf.png", "f0b43314332ed2679b37259a369d4ac88fe8a70daed1651938758479183f5bd6", [1974, 4096])
# The lamps in holes, and those whose sockets the photograph from below shows. The bank plates hide the others.
LAMP_HOLES = [f"gi{number}" for number in range(1, 17)]
SEEN_SOCKETS = {name for name in LAMP_HOLES if name not in ("gi12", "gi13", "gi14", "gi15")}

STAR_LAMPS = {"li11": "sw50", "li12": "sw40"}

# A table object further than this from where a photograph shows its part is not accepted.
LIMITS = {"above": 0.015, "board": 0.015, "below": 0.03}
# Parts under the board, placed where the photograph from below shows them.
FROM_BELOW = {
	"switch.pop-bumper": ("bumper contact stack",), "switch.pop-bumper-firing": ("bumper contact stack",),
	"switch.left-flippers-end-of-stroke": ("lower left flipper end-of-stroke contact", "upper left flipper end-of-stroke contact"),
	"switch.right-flippers-end-of-stroke": ("lower right flipper end-of-stroke contact", "upper right flipper end-of-stroke contact"),
	"switch.outhole": ("outhole switch",), "switch.tilt": ("weighted tilt switch",), "device.outhole-kicker": ("outhole coil",), "device.hole-kicker": ("hole coil",),
	**{f"device.{color}-drop-target-reset": (f"{color} bank reset coil",) for color in ("red", "green", "yellow", "blue")},
}
FROM_BELOW |= {f"virtual.{side}-flippers-hold-synthetic": (f"lower {side} flipper coil", f"upper {side} flipper coil") for side in ("left", "right")}
# The lower flipper of each side first.
FLIPPER_PIVOTS = {"right": ["RightFlipper2", "RightFlipper1"], "left": ["LeftFlipper2", "LeftFlipper1"]}
# The playfield's general illumination beyond the sixteen lamps in holes of their own.
BUMPER_LAMP, HOLE_LAMP = "gi17", "hole lamp socket"
OUTHOLE_CORNERS = ("front left", "left", "rear", "right", "front right", "inner")
WIRE_COLORS = ("Blk", "Brn", "Red", "Orn", "Yel", "Grn", "Blu", "Pur", "Slt", "Wht")

BANKS = {
	"red": {"switches": (20, 21, 23, 24), "order": "front to rear along the left side", "reset": "device.red-drop-target-reset"},
	"green": {"switches": (30, 31, 33, 34), "order": "left to right across the upper left", "reset": "device.green-drop-target-reset"},
	"yellow": {"switches": (60, 61, 63, 64), "order": "left to right across the upper right", "reset": "device.yellow-drop-target-reset"},
	"blue": {"switches": (70, 71, 73, 74), "order": "rear to front along the right side", "reset": "device.blue-drop-target-reset"},
}
RED_TARGETS = {f"sw{address}" for address in BANKS["red"]["switches"]}
TARGETS = {address: (color, index + 1) for color, bank in BANKS.items() for index, address in enumerate(bank["switches"])}

# address: (id, label, table objects, notes)
PLAYFIELD_SWITCHES: dict[int, tuple[str, str, list[str], str]] = {
	10: ("switch.red-lane-rollover", "Red Lane Rollover (Left Outer)", ["sw10"], "Wire rollover in the leftmost of the four bottom lanes, under the red insert. 1,000 points, 5,000 while lamp 5 is lit."),
	11: ("switch.green-lane-rollover", "Green Lane Rollover (Left Inner)", ["sw11"], "Wire rollover in the second bottom lane from the left, under the green insert. 1,000 points, 5,000 while lamp 6 is lit."),
	13: ("switch.yellow-lane-rollover", "Yellow Lane Rollover (Right Inner)", ["sw13"], "Wire rollover in the third bottom lane from the left, under the yellow insert. 1,000 points, 5,000 while lamp 36 is lit."),
	14: ("switch.blue-lane-rollover", "Blue Lane Rollover (Right Outer)", ["sw14"], "Wire rollover in the rightmost bottom lane, under the blue insert. 1,000 points, 5,000 while lamp 35 is lit."),
	40: ("switch.left-star-rollover", "Left Star Rollover Button", ["sw40"], "Star button below the pop bumper, left of centre. 100 points, 1,000 while lamp 12 is lit."),
	41: ("switch.count-down-hole", "Count-Down Hole", ["sw41"], "Closed while the ball sits in the kick-out hole at the top centre. 500 points, 5,000 while lamp 13 is lit; with lamp 15 lit the hole also collects the bonus."),
	43: ("switch.extra-ball-lane-rollover", "Extra Ball Lane Rollover (Upper Left)", ["sw43"], "Upper left side lane. 500 points and one bonus step; awards the extra ball while lamp 16 is lit."),
	44: ("switch.special-lane-rollover", "Special Lane Rollover (Upper Right)", ["sw44"], "Upper right side lane. 500 points and one bonus step; awards the special while lamp 14 is lit."),
	50: ("switch.right-star-rollover", "Right Star Rollover Button", ["sw50"], "Star button below the pop bumper, right of centre. 100 points, 1,000 while lamp 11 is lit."),
	51: ("switch.pop-bumper", "Pop Bumper", ["Bumper1"], "The scoring contact in the pop bumper's stack, 1,000 points. The coil is fired by the other contact and not by the CPU."),
	53: ("switch.ten-point-contacts", "10-Point Contacts (Ten in Parallel)", [f"sw53{letter}" for letter in "abcdefghij"], "Ten leaf contacts behind rubber, all on this one address: four at the outer ends of the top banks (a, b, e, f), one beside each upper side lane (c, d), one behind each side bank (g, h) and one in each triangle above the lower flippers (i, j). 10 points; every hit swaps the lit star button and turns the hole's 5,000 on or off. None of them kicks the ball. Each is placed at its opening in the board, just behind the rubber the table marks."),
	66: ("switch.outhole", "Outhole", ["Drain"], "Closed while the ball waits in the outhole. The factory drawing has it as the OUTHOLE SW INPUT. Not part of the matrix: the ball grounds CPU connector A1J7 pin 1, so the chart does not list it. It ends the ball in play. Placed at the leaf switch, seen from below; the ball lies just in front of it."),
}
CABINET_SWITCHES: dict[int, tuple[str, str, str, str, str]] = {
	0: ("switch.test-button", "Test Button", "service.test", "inside the coin door", "Steps through bookkeeping 0-10, display tests 11 and 12 and the lamp, solenoid and switch test 13."),
	1: ("switch.coin-chute-1", "Coin Chute 1", "cabinet.coin.1", "coin door", "Left chute, priced by option switches S1-S4."),
	2: ("switch.coin-chute-2", "Coin Chute 2", "cabinet.coin.2", "coin door", "Right chute, priced by S5-S8, or like chute 1 while S19 is on."),
	3: ("switch.replay-button", "Replay (Start) Button", "cabinet.start", "cabinet front", "Starts a game and adds players 2-4 during the first ball, one credit each."),
	4: ("switch.tilt", "Tilt", "cabinet.tilt", "cabinet and under the playfield", "Normally open contacts in parallel: the pendulum tilt in the cabinet and a weighted tilt under the lower playfield beside the left lower flipper, to which the placement belongs. Option S12 decides whether a tilt loses the ball or the game. The CPU board has strobe 4 on A1J6-7 beside the coin-door strobes and on A1J7-6; the chart lists only A1J7-6. The common factory drawing of the cabinet has its tilt switch on A6J1-6, wire 155, against return 0, but not where that wire comes from."),
	56: ("switch.audit-reset-button", "Bookkeeping Reset Button", "service.audit-reset", "CPU board", "Push button on the CPU board, RESET SW25 in the factory drawing. The guide says it clears the figure shown during bookkeeping. Held for three seconds at step 0 it did, but the old figure was back when the test was entered again; a short press did nothing. The other steps were not tried."),
	76: ("switch.slam", "Slam Switches (Coin Door and Ball-Roll Tilt)", "cabinet.slam-tilt", "coin door, and the ball-roll tilt cage inside the cabinet", "Two normally closed contacts in one circuit from CPU connector A1J6 pin 2 to ground. The factory drawing has it as the SLAM SW INPUT. PinMAME complements this input: public 0 is the resting, closed circuit and public 1 means that one of the contacts has opened. That ends the game. Not part of the matrix and not on the chart."),
	82: ("switch.right-flipper-button", "Right Flipper Button", "cabinet.flipper.right.button", "cabinet right side", "Works both right flippers directly, through connector A6J5 pin 5. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 45 and 46 from it while solenoid 17 is on."),
	84: ("switch.left-flipper-button", "Left Flipper Button", "cabinet.flipper.left.button", "cabinet left side", "Works both left flippers directly, through connector A6J5 pin 4. The ROM cannot read it. PinMAME takes the button at this address and publishes solenoids 47 and 48 from it while solenoid 17 is on."),
}
# Each lamp's label and what the ROM lights it for; the table's light is li<address>.
LAMPS: dict[int, tuple[str, str, str]] = {
	4: ("lamp.same-player-shoots-again", "Same Player Shoots Again", "Lit while an extra ball is due. Two bulbs: the placed playfield insert, and one in its own cup behind the SHOOT AGAIN legend of the backglass. The common factory drawing of the light box has the SHOOT AGAIN lamp on A6J3-3, wire 433, which is the wire the chart gives this output. The backglass bulb does not pass the T relay, so a tilt darkens only the insert."),
	5: ("lamp.red-lane-5000", "Red Lane 5,000 When Lit", "Lit once the red bank has been completed."),
	6: ("lamp.green-lane-5000", "Green Lane 5,000 When Lit", "Lit once the green bank has been completed."),
	7: ("lamp.blue-targets-5000", "Blue Targets 5,000 When Lit", "The round blue insert beside the blue bank. Lit once that bank has been completed. The chart calls it \"Blue Rollover\", the name it also gives lamp 35, which is the lane."),
	8: ("lamp.yellow-targets-5000", "Yellow Targets 5,000 When Lit", "The round yellow insert below the yellow bank. Lit once that bank has been completed. The chart calls it \"Yellow Rollover\", the name it also gives lamp 36, which is the lane."),
	9: ("lamp.red-targets-5000", "Red Targets 5,000 When Lit", "The round red insert beside the red bank. Lit once that bank has been completed."),
	10: ("lamp.green-targets-5000", "Green Targets 5,000 When Lit", "The round green insert below the green bank. Lit once that bank has been completed."),
	11: ("lamp.right-star-rollover", "Right Star Rollover 1,000 When Lit", "Under the right star button. Lit at the start of a ball; every 10-point contact swaps it with lamp 12."),
	12: ("lamp.left-star-rollover", "Left Star Rollover 1,000 When Lit", "Under the left star button. Every 10-point contact swaps it with lamps 11 and 13."),
	13: ("lamp.hole-5000", "Hole 5,000 When Lit", "The insert right of the hole. Goes on and off with lamp 11."),
	14: ("lamp.special", "Special When Lit", "The insert of the upper right side lane."),
	15: ("lamp.count-down-bonus", "Count-Down Bonus When Lit", "The insert left of the hole. Lit when the bonus stands at 20,000."),
	16: ("lamp.extra-ball", "Extra Ball When Lit", "The insert of the upper left side lane."),
	19: ("lamp.bonus-5x", "Bonus Multiplier 5X", "Blue insert, fourth from the left in the multiplier row."),
	20: ("lamp.bonus-4x", "Bonus Multiplier 4X", "Red insert, third from the left in the multiplier row."),
	21: ("lamp.bonus-2x", "Bonus Multiplier 2X", "Green insert, first from the left in the multiplier row."),
	22: ("lamp.bonus-3x", "Bonus Multiplier 3X", "Yellow insert, second from the left in the multiplier row."),
	35: ("lamp.blue-lane-5000", "Blue Lane 5,000 When Lit", "Lit once the blue bank has been completed."),
	36: ("lamp.yellow-lane-5000", "Yellow Lane 5,000 When Lit", "Lit once the yellow bank has been completed."),
}
for _step in range(1, 11):
	LAMPS[22 + _step] = (f"lamp.bonus-{_step}000", f"Bonus {_step},000", "One lamp of the bonus ladder. A bonus of 11,000 to 19,000 lights the 10,000 lamp together with the lamp of the remainder.")
LAMPS[33] = ("lamp.bonus-20000", "Bonus 20,000", "Top of the bonus ladder, lit alone. The bonus goes no higher, and lamp 15 comes on with it.")

SOLENOIDS: dict[int, tuple[str, str, str, str, str]] = {
	1: ("device.outhole-kicker", "Outhole Kicker", "coil", "Sol. 1", "Kicks the ball from the outhole into the shooter lane, at the start of a game and after each ball that is followed by another. After the last ball it stays quiet until the next game starts. Placed at the coil, seen from below, which stands to the right of the outhole."),
	2: ("device.knocker", "Knocker", "coil", "Sol. 2", "Sounds for a replay. In the lower cabinet."),
	3: ("device.10-point-tone", "10-Point Tone", "control_signal", "Sol. 3", "Line to the 3-tone sound board in the lower cabinet. Chimes in the earliest System 1 games, where the chart's name comes from."),
	4: ("device.100-point-tone", "100-Point Tone", "control_signal", "Sol. 4", "Line to the 3-tone sound board in the lower cabinet."),
	5: ("device.1000-point-tone", "1,000-Point Tone", "control_signal", "Sol. 5", "Line to the 3-tone sound board in the lower cabinet."),
	6: ("device.hole-kicker", "Hole Kicker", "coil", "Sol. 6", "Kicks the ball out of the top centre hole after its score has been counted. Placed at the coil, seen from below, just behind the hole."),
	7: (BANKS["green"]["reset"], "Green Drop Target Bank Reset", "coil", "Sol. 7", ""),
	8: (BANKS["red"]["reset"], "Red Drop Target Bank Reset", "coil", "Sol. 8", ""),
}
# Lamp drivers that carry a relay or pre-drive a reset coil.
LAMP_DRIVEN: dict[int, tuple[str, str, str, str]] = {
	1: ("relay.game-over-q", "Game Over Relay (Q)", "relay", "Under the rear of the playfield. On for the whole game and in bookkeeping: its contact feeds the flippers, the pop bumper and the four bank resets, lights the ball-in-play legend and puts out the match and game-over legends."),
	2: ("relay.tilt-t", "Tilt Relay (T)", "relay", "Under the rear of the playfield. Pulls in on a tilt. If the tilt costs the ball (S12 on), it lets go when that ball has been kicked out of the outhole, just before the banks are raised. If it costs the game (S12 off), it drops together with the Q relay after a few hundredths of a second. Its contacts cut the supply of the flippers, the bumper and the four bank resets, of the controlled lamps on the playfield and of its general illumination, and light the Tilt legend. The lamps of the light box keep theirs. The outhole and hole kickers and both relays stay powered."),
	17: (BANKS["yellow"]["reset"], "Yellow Drop Target Bank Reset", "coil", ""),
	18: (BANKS["blue"]["reset"], "Blue Drop Target Bank Reset", "coil", ""),
}
PRINTED_DIP = {address: address if address > 8 else (5 - address if address < 5 else 13 - address) for address in range(1, 25)}
OPTIONS: dict[int, tuple[str, str]] = {
	9: ("Balls per Game", "On: 3 balls. Off: 5 balls. With 3 balls a completed bank also scores 5,000, and the extra-ball and special lanes light after one and two completed banks instead of two and three."), 10: ("Match Feature", "On: a match number is drawn after the game."),
	11: ("Award Mode", "On: the special gives a replay. Off: it gives an extra ball."), 12: ("Tilt Penalty", "On: a tilt loses the ball. Off: it ends the game."),
	13: ("Credits Displayed", "On: the credits are shown."), 14: ("Game Start Tune", "On: a tune plays when a game starts."),
	17: ("Credit Limit, First Switch", "With S18: both off 5, only S18 on 8, only S17 on 10, both on 15 credits."), 18: ("Credit Limit, Second Switch", "With S17: both off 5, only S18 on 8, only S17 on 10, both on 15 credits."),
	19: ("Coin Chutes Alike", "On: chute 2 is priced by S1-S4 like chute 1. Off: by S5-S8."), 20: ("Scoring Tones", "On: tones sound when scoring."),
	21: ("High Game to Date Displayed", "On: the high score is shown between games, with lamp 3. Off, the award of S22 was not given either."), 22: ("High Game to Date Award", "On: three credits for beating the high score, as long as S21 is on too."),
	23: ("Coin Tune", "On: a tune plays for each coin."),
}
DISPLAYS = [
	("player-1", "Player 1 Score", 12, 6), ("player-2", "Player 2 Score", 18, 6), ("player-3", "Player 3 Score", 0, 6), ("player-4", "Player 4 Score", 6, 6),
	("ball-in-play", "Ball in Play and Match Number", 40, 2), ("credits", "Credits", 32, 2),
]
# The factory drawings name the loads by function; the chart uses these codes.
DRAWN_OUTPUTS = {"KNOCKER": "Solenoid 2", "TENS CHIME": "Solenoid 3", "HUNDREDS CHIME": "Solenoid 4", "THOUSANDS CHIME": "Solenoid 5", "OUTHOLE": "Solenoid 1",
	"SOLENOID #6": "Solenoid 6", "SOLENOID #7": "Solenoid 7", "SOLENOID #8": "Solenoid 8"}
DRAWN_LOADS = {"HOLE": ("Sol. 6", "HOLE COIL"), "OUTHOLE": ("Sol. 1", "OUTHOLE COIL"), "GAME OVER RELAY (Q)": ("L01", "GAME OVER RELAY COIL (Q)"), "TILT RELAY (T)": ("L02", "TILT RELAY COIL (T)"),
	"RED TARGET BANK RESET": ("Sol. 8", "TARGET BANK RESET COILS"), "GREEN TARGET BANK RESET": ("Sol. 7", "TARGET BANK RESET COILS"), "BLUE TARGET BANK RESET": ("L18", "TARGET BANK RESET COILS"), "YELLOW TARGET BANK RESET": ("L17", "TARGET BANK RESET COILS")}

LEGACY_ADDRESSES = {
	SWITCH: {4, 10, 11, 13, 14, 40, 41, 43, 44, 50, 51, 53, 66} | set(TARGETS),
	LAMP: set(range(1, 34)) | {35, 36}, SOLENOID: set(range(1, 9)) | {17}, DIP: set(),
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
	if not condition:
		raise RuntimeError(message)


def provenance(*refs: str) -> dict[str, Any]:
	return {"status": "validated", "source_refs": list(dict.fromkeys(refs))}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def chart_table(root: Path, heading: str, excerpt: Path = CHART_EXCERPT) -> list[dict[str, str]]:
	"""The tables of one section of a transcription, as a dictionary per row keyed by the first header."""
	section = (root / excerpt).read_text(encoding="utf-8").split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
	rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in section.splitlines() if line.startswith("|")]
	return [dict(zip(rows[0], row)) for row in rows[2:]]


def aliases(group: str, address: int, printed: str | None = None) -> list[dict[str, str]]:
	if group not in NAMESPACES:
		return []
	name = NAMESPACES[group]
	result = [{"namespace": f"pinmame.{name}", "value": str(address)}]
	if address in LEGACY_ADDRESSES[group]:
		result += [{"namespace": f"vpe-legacy.{name}", "value": value} for value in ([str(address), f"{address:02}", f"{address:03}"] if address < 10 else [str(address), f"{address:03}"])]
	if printed:
		result.append({"namespace": "manual.address", "value": printed})
	return result


def device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, printed: str | None = None, **physical: Any) -> dict[str, Any]:
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(group, address, printed),
		"availability": availability, "physical": {**physical, "notes": notes}, "provenance": provenance(*refs)}


def crossing(first: Any, second: Any) -> tuple[float, float]:
	"""Where two straight lines meet, each given by two points."""
	(ax, ay), (bx, by) = first
	(cx, cy), (dx, dy) = second
	cross = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
	along = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / cross
	return ax + along * (bx - ax), ay + along * (by - ay)


def board_outline(seed: dict[str, Any]) -> dict[str, Any]:
	"""The corners of the board that a photograph shows, and the rear ones where its straight edges meet."""
	edges = seed["edges"]
	return seed["outline"] | {f"rear {side} corner": crossing(edges[side], edges["rear"]) for side in ("left", "right")}


def photo_pairs(root: Path = ROOT) -> dict[str, dict[str, tuple[Any, Any]]]:
	"""Per photograph, every part that holds its fit: name -> (pixel, table coordinates).

	Parts of the table and points of the picture it stretches over the playfield hold all three. The bare board, which is
	seen whole, then gives the outline that holds the photograph from below out to its edges.
	"""
	objects, photos = load_json(root / OBJECTS_PATH)["objects"], load_json(root / PHOTOS_PATH)
	artwork, pairs = photos["artwork"], {}
	for view in VIEWS:
		seed = photos[view]
		parts = seed["controls"] | (seed["insert_centres"] if view == "below" else {})
		pairs[view] = {name: (pixel, tuple(objects[name])) for name, pixel in parts.items()}
		pairs[view] |= {name: (pixel, tuple(value / size for value, size in zip(artwork["points"][name], artwork["pixels"]))) for name, pixel in seed["artwork_points"].items()}
	board = photo_fit.fit(pairs["board"].values())
	known, seen = board_outline(photos["board"]), board_outline(photos["below"])
	require(set(known) == set(seen), "outline of the board")
	pairs["below"] |= {name: (pixel, photo_fit.apply(board, known[name])) for name, pixel in seen.items()}
	return pairs


def control_outline(pairs: dict[str, tuple[Any, Any]]) -> list[Any]:
	return photo_fit.convex_hull([known for _, known in pairs.values()])


def rounded(point: Any) -> list[float]:
	"""A measured position as it is published. The checks measure their distances from this point."""
	return [round(value, 3) for value in point]


class Measurements:
	"""Everything the photographs say about the placements, measured once per build.

	A point that holds a photograph is always checked by the others. A part of the table has to lie inside them, so that
	no check of a part rests on an extrapolation.
	"""

	def __init__(self, root: Path = ROOT) -> None:
		self.objects = {name: tuple(point) for name, point in load_json(root / OBJECTS_PATH)["objects"].items()}
		self.photos, self.pairs = load_json(root / PHOTOS_PATH), photo_pairs(root)
		self.check_files()
		self.fitted = {view: photo_fit.fit(pairs.values()) for view, pairs in self.pairs.items()}
		self.outlines = {view: control_outline(pairs) for view, pairs in self.pairs.items()}
		self.table: dict[str, dict[str, float]] = {}
		self.controls = {view: {name: self.compare(view, name, *pair) for name, pair in pairs.items() if name not in self.objects} for view, pairs in self.pairs.items()}
		self.check_table()
		self.contacts = self.measure_contacts()
		hubs = self.photos["below"]["flipper_hubs"]
		self.hub_offsets = {name: [round(value - pivot, 4) for value, pivot in zip(photo_fit.apply(self.fitted["below"], pixel), self.objects[name])] for name, pixel in sorted(hubs.items())}
		self.parts = {name: self.enclosed("below", name, pixel) for name, pixel in sorted(self.photos["below"]["parts"].items())}
		self.check_neighbours()

	def check_files(self) -> None:
		"""The readings belong to the retained files that the sources name."""
		for view, name in VIEW_FILES.items():
			require((self.photos[view]["path"], self.photos[view]["sha256"]) == (f"{MACHINE_ID}/{name}", RETAINED[name]), f"the {view} readings name another photograph")
		require((self.photos["artwork"]["path"], self.photos["artwork"]["sha256"], self.photos["artwork"]["pixels"]) == ARTWORK, "the readings name another playfield picture")
		require(set(self.photos["below"]["general_illumination_sockets"]) == SEEN_SOCKETS, "general illumination sockets seen from below")

	def compare(self, view: str, name: str, pixel: Any, known: Any) -> float:
		"""Distance of a reading from the known point, by a fit in which the part takes no share."""
		fitted, outline = self.fitted[view], self.outlines[view]
		if name in self.pairs[view]:
			others = {other: pair for other, pair in self.pairs[view].items() if other != name}
			fitted, outline = photo_fit.fit(others.values()), control_outline(others)
		reading = photo_fit.apply(fitted, pixel)
		value = photo_fit.distance(reading, known)
		require(value <= LIMITS[view], f"{name}: {value:.4f} from the {view} photograph")
		require(name not in self.objects or photo_fit.inside(reading, outline) and photo_fit.inside(known, outline), f"{name} lies beyond the points that hold the {view} photograph")
		return round(value, 4)

	def enclosed(self, view: str, name: str, pixel: Any) -> list[float]:
		point = rounded(photo_fit.apply(self.fitted[view], pixel))
		require(photo_fit.inside(point, self.outlines[view]), f"{name} lies outside the checked part of the {view} photograph")
		return point

	def check_table(self) -> None:
		"""Every table object that carries a placement, against each photograph that shows its part."""
		groups = {"above": ("controls", "insert_centres", "general_illumination_holes"), "board": ("controls",), "below": ("controls", "insert_centres", "flipper_hubs", "general_illumination_sockets")}
		for view, names in groups.items():
			for group in names:
				for name, pixel in self.photos[view][group].items():
					self.table.setdefault(name, {})[view] = self.compare(view, name, pixel, self.objects[name])
		fitted, outline = self.fitted["above"], self.outlines["above"]
		for color, ends in self.photos["above"]["drop_target_slot_ends"].items():
			first, last = (photo_fit.apply(fitted, pixel) for pixel in ends)
			names = [f"sw{address}" for address in BANKS[color]["switches"]]
			along = [photo_fit.position_on_segment(self.objects[name], first, last) for name in names]
			require(all(photo_fit.inside(point, outline) for point in (first, last)), f"{color} slot outside the checked part of the photograph")
			require(all(0 < position < 1 for position, _ in along), f"{color} targets outside their slot")
			require([position for position, _ in along] == sorted(position for position, _ in along), f"{color} targets out of order")
			for name, (_, offset) in zip(names, along):
				require(offset <= LIMITS["above"], f"{name}: {offset:.4f} from its slot in the above photograph")
				self.table[name] = {"above": round(offset, 4)}
		# No insert is left over, so there is none for output 34.
		inserts = {int(name[2:]) for name in self.photos["above"]["insert_centres"].keys() | STAR_LAMPS.keys()}
		require(inserts == set(LAMPS), f"inserts without an output or outputs without an insert: {sorted(inserts ^ set(LAMPS))}")
		# The star buttons cover their lamps, so each lamp is checked through its button.
		for lamp, button in STAR_LAMPS.items():
			require(photo_fit.distance(self.objects[lamp], self.objects[button]) <= LIMITS["above"], f"{lamp} is not under {button}")
			self.table[lamp] = dict(self.table[button])

	def measure_contacts(self) -> dict[str, dict[str, Any]]:
		"""The ten contacts behind rubber, at their openings in the board; the table marks the rubber in front of them."""
		above, board, below = self.photos["above"]["scoring_contact_openings"], self.photos["board"]["scoring_contact_openings"], self.photos["below"]["scoring_contacts"]
		require(set(above) == set(board) == set(PLAYFIELD_SWITCHES[53][2]), "contacts without an opening")
		result = {}
		for name, pixel in above.items():
			point = self.enclosed("above", name, pixel)
			result[name] = {"point": point, "table_rubber": photo_fit.distance(point, self.objects[name]), "board": photo_fit.distance(point, photo_fit.apply(self.fitted["board"], board[name]))}
			if name in below:
				result[name]["below"] = photo_fit.distance(point, photo_fit.apply(self.fitted["below"], below[name]))
			for check, value in result[name].items():
				if check != "point":
					require(value <= LIMITS.get(check, LIMITS["above"]), f"{name}: {check} is {value:.4f} away")
					result[name][check] = round(value, 4)
		return result

	def check_neighbours(self) -> None:
		"""The outhole's corners bound the ball's resting place; the bumper's lamp stands on its axis."""
		opening = self.outhole()
		require(photo_fit.inside(self.objects["Drain"], opening), "Drain lies outside the outhole")
		self.drain = round(photo_fit.distance(self.parts["outhole switch"], self.objects["Drain"]), 4)
		require(self.drain <= LIMITS["below"], "the outhole switch is not at the ball's resting place")
		require(photo_fit.distance(self.objects[BUMPER_LAMP], self.objects["Bumper1"]) <= LIMITS["above"], "the bumper's lamp is not on its axis")

	def outhole(self) -> list[tuple[float, float]]:
		return [photo_fit.apply(self.fitted["above"], self.photos["above"]["artwork_points"][f"outhole, {name}"]) for name in OUTHOLE_CORNERS]


def check_placements_enclosed(devices: list[dict[str, Any]], measured: Measurements) -> None:
	"""No placement may lie beyond the points that hold the photograph it rests on."""
	for entry in devices:
		for placement in entry["spatial"].get("placements", []):
			view = "below" if placement["provenance"]["source_refs"][0] == BELOW else "above"
			require(photo_fit.inside((placement["x"], placement["y"]), measured.outlines[view]), f"{placement['id']} lies outside the checked part of the photograph")


def placed(identifier: str, role: str, points: list[tuple[Any, tuple[str, ...]]]) -> dict[str, Any]:
	return {"status": "validated", "placements": [{"id": f"{identifier}.{role}" + (f"-{index}" if len(points) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs)}
		for index, ((x, y), refs) in enumerate(points, 1)]}


def located(identifier: str, role: str, names: list[str], measured: Measurements) -> dict[str, Any]:
	points = []
	for name in names:
		if name in measured.contacts:
			row = measured.contacts[name]
			points.append((row["point"], (ABOVE, BOARD, TABLE, *([BELOW] if "below" in row else []))))
			continue
		views = measured.table.get(name)
		require(bool(views), f"{name} is not checked against a photograph")
		points.append((measured.objects[name], (TABLE, *(ref for view, ref in VIEWS.items() if view in views), *((BELOW, RESTORATION) if name in RED_TARGETS else ()))))
	return placed(identifier, role, points)


def from_below(identifier: str, role: str, measured: Measurements) -> dict[str, Any]:
	return placed(identifier, role, [(measured.parts[name], (BELOW,)) for name in FROM_BELOW[identifier]])


def reset_notes(color: str) -> str:
	return (f"Raises all four {color} targets at once. It fires when the bank has been completed and at the start of every ball. "
		"Its power wire, 322, is the pop bumper's and the flipper buttons', which passes the contacts of the T and Q relays, so the coil can only pull while solenoid 17 is on. In the harness runs the ROM never fired it at another time. "
		"Placed at the coil, seen from below, which hangs under the playfield beside the bank.")


def check_chart_against_factory(root: Path) -> None:
	"""The chart is a redrawing: every column it shares with a factory drawing or the guide's pinout has to agree."""
	rows = {row["Code"]: row for row in chart_table(root, "Lamps and solenoids") if row["Code"] != "[blank]"}
	drawn = chart_table(root, "Master driver board", FACTORY_EXCERPT)
	require(len(drawn) == 44, f"master driver drawing: {len(drawn)} outputs")
	for output in drawn:
		code = DRAWN_OUTPUTS.get(output["Output"]) or f"L{int(output['Output'][1:]):02}"
		row = rows[code]
		transistor = output["Transistor"] if " - " in output["Transistor"] else f"Q{int(output['Transistor'][1:]):02}"
		require((row["Transistor"], row["Transistor type"], row["Connector"]) == (transistor, output["Type"], output["Pin"]), f"{code} differs from the driver board drawing")
	coils = {row["Code"]: row for row in chart_table(root, "Solenoids")}
	table = chart_table(root, "Count-Down playfield coils", FACTORY_EXCERPT)
	split = next(index for index, row in enumerate(table) if row["Driver pin"] == "Part no.")
	parts = {row["Wire"]: row["Driver pin"] for row in table[split + 2:]}
	require(split == len(DRAWN_LOADS), f"playfield coil drawing: {split} loads")
	for load in table[:split]:
		code, part = DRAWN_LOADS[load["Load"].split(",")[0]]
		row = coils[code]
		require(row["Connector"] == load["Driver pin"] and f"({load['Wire']})" in row["Coil wire color"] and row["Coil type"] == parts[part], f"{code} differs from the playfield coil drawing")
	# The record takes pin and wire from the output table, so that table has to agree as well.
	for row in rows.values():
		digits = "".join(str(WIRE_COLORS.index(name)) for name in row["Wire color"].split("-"))
		require(row["Wire code"] == digits, f"{row['Code']}: wire {row['Wire color']} is not {row['Wire code']}")
	for load in table[:split]:
		row = rows[DRAWN_LOADS[load["Load"].split(",")[0]][0].replace("Sol.", "Solenoid")]
		require((f"A3{row['Connector']}", row["Wire code"]) == (load["Driver pin"], load["Wire"]), f"{row['Code']}: output table differs from the playfield coil drawing")
	require(parts["POP BUMPER COIL"] == "A-1496" and parts["FLIPPER COILS"] == "A-17875", "bumper or flipper coil part")


def check_switch_pinout(root: Path, headers: dict[str, tuple[str, str]]) -> None:
	names = {"blk": "Blk", "brn": "Brn", "red": "Red", "org": "Orn", "yel": "Yel", "grn": "Grn", "blu": "Blu"}
	lines = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in (root / GUIDE_EXCERPT).read_text(encoding="utf-8").splitlines() if re.match(r"\s*\| (strobe|return) ", line)]
	require({cells[0] for cells in lines} == set(headers), "switch pinout lines")
	drawn = {("strobe " if row["Line"][0] == "S" else "return ") + row["Line"][1:]: {f"A1{connector}-{row[connector]}" for connector in ("J6", "J7") if row[connector] != "-"} for row in chart_table(root, "Control board, switch matrix", FACTORY_EXCERPT)}
	# The chart leaves out the second pin the board has for strobe 4.
	for name, coin_door, playfield, wire in lines:
		pins, printed = headers[name]
		expected = {f"A1J7-{playfield}"} | ({f"A1J6-{coin_door}"} if coin_door != "-" else set())
		require(set(re.findall(r"A1J\d-\d+", pins)) == expected == drawn[name] - ({"A1J6-7"} if name == "strobe 4" else set()) and printed.startswith("-".join(names[part] for part in wire.split("/")) + " ("), f"{name} differs from the guide's pinout")


def switch_wiring(root: Path) -> dict[int, dict[str, str]]:
	# The section holds the return table followed by the strobe table.
	headers = chart_table(root, "Switch matrix headers")
	split = next(index for index, row in enumerate(headers) if row["Return"] == "Strobe")
	returns = {int(row["Return"]): row for row in headers[:split]}
	strobes = {int(row["Return"]): (row["Connector"], row["Wire"]) for row in headers[split + 2:]}
	check_switch_pinout(root, {f"return {line}": (row["Connector"], row["Wire"]) for line, row in returns.items()} | {f"strobe {line}": pins for line, pins in strobes.items()})

	def branch(pins: str, line: int, strobe: int) -> str:
		"""A1J6 goes to the coin door and the cabinet front, A1J7 to the playfield."""
		if (line, strobe) == (0, 4):
			return " or ".join(sorted({*re.findall(r"A1J\d-\d+", pins), *(["A1J6-7"] if "A1J7-6" in pins else [])}))
		return re.search(r"A1J6-\d+" if line == 0 else r"A1J7-\d+", pins).group()

	result = {}
	for row in chart_table(root, "Switch matrix cells"):
		strobe, line = int(row["Strobe"]), int(row["Return"])
		pins, wire = strobes[strobe]
		result[10 * line + strobe] = {"printed": row["Description"], "own": row["Wire"], "wiring": {
			"board": "A1 CPU board", "drive_connection": branch(pins, line, strobe), "drive_wire": wire,
			"return_connection": branch(returns[line]["Connector"], line, strobe), "return_wire": returns[line]["Wire"]}}
	return result


def build_inputs(root: Path, measured: Measurements) -> list[dict[str, Any]]:
	chart = switch_wiring(root)
	inputs = []

	def finish(entry: dict[str, Any], spatial: dict[str, Any]) -> None:
		address = entry["binding"]["device"]
		if address in chart:
			entry["wiring"] = chart[address]["wiring"]
			if chart[address]["own"] != "[blank]":
				entry["physical"]["notes"] += f" Chart: \"{chart[address]['printed']}\", the switch's own wire {chart[address]['own'].replace(' [no code printed]', '')}."
		entry["spatial"] = spatial
		inputs.append(entry)

	for address in [*range(-8, 0), *(10 * line + strobe for line in range(8) for strobe in range(8)), *range(81, 89)]:
		printed = f"SW.{address:02}" if address in chart else None
		if address in TARGETS:
			color, number = TARGETS[address]
			identifier = f"switch.{color}-drop-target-{number}"
			entry = device(identifier, f"{color.title()} Drop Target #{number}", "switch", SWITCH, address, "used", (CHART, GUIDE, RUNTIME, SCRIPT, CORE, ABOVE, BELOW, *((RESTORATION,) if color == "red" else ())),
				f"Target {number} of four, counted {BANKS[color]['order']}. Closes when the target drops and stays closed until the bank is raised. 500 points, or 5,000 once the bank has been completed in this ball."
				+ (" VPW's table has the red bank the other way round. The wires settle it: only #4's has red in it, and in two photographs the rearmost switch is the one with a red-striped lead besides the return." if color == "red" else ""), printed)
			entry["normally_closed"] = False
			finish(entry, located(identifier, "sensor", [f"sw{address}"], measured))
		elif address in PLAYFIELD_SWITCHES:
			identifier, label, objects, notes = PLAYFIELD_SWITCHES[address]
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME, SCRIPT, VPW, BELOW) if address == 66 else (CHART, GUIDE, RUNTIME, SCRIPT, CORE, ABOVE)
			refs += (BOARD,) if address == 53 else (BELOW,) if address == 51 else ()
			physical = {"quantity": len(objects)} if len(objects) > 1 else {}
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **physical)
			entry["normally_closed"] = False
			if address == 66:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J7-1", "return_component": "direct input, closed to ground"}
			finish(entry, from_below(identifier, "sensor", measured) if identifier in FROM_BELOW else located(identifier, "sensor", objects, measured))
		elif address in CABINET_SWITCHES:
			identifier, label, role, location, notes = CABINET_SWITCHES[address]
			refs = {4: (CHART, CORE, SWITCH_BOARD, LIGHT_BOX, LIBRARY, GUIDE, RUNTIME, BELOW), 56: (CORE, GAME, INPUT_BOARD, LIBRARY, GUIDE, RUNTIME), 76: (CORE, INPUT_BOARD, LIGHT_BOX, LIBRARY, GUIDE, RUNTIME), 82: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME), 84: (CORE, COMMON, LIBRARY, CHART, SCRIPT, RUNTIME)}.get(address, (CHART, CORE, LIBRARY, GUIDE, RUNTIME))
			physical = {"location": location, "switch_type": "tilt" if address in (4, 76) else "button" if address in (0, 3, 56, 82, 84) else "other"}
			if address in (4, 76):
				physical["quantity"] = 2
			entry = device(identifier, label, "switch", SWITCH, address, "used", refs, notes, printed, **physical)
			entry["normally_closed"] = address == 76
			entry["roles"] = [role]
			if address == 76:
				entry["wiring"] = {"board": "A1 CPU board", "return_connection": "A1J6-2", "return_component": "direct input, held to ground"}
			if address == 4:
				finish(entry, from_below(identifier, "sensor", measured))
			else:
				finish(entry, not_applicable("cabinet_or_service", *refs))
		else:
			if address in chart:
				label, notes, refs = f"Unfitted Matrix Position {address:02}", "The chart prints \"Not Used\".", (CHART, CORE, RUNTIME)
			elif address >= 0 and address % 10 == 5:
				label, notes, refs = f"Unfitted Strobe 5 Position {address:02}", "The CPU reads strobe 5, but the factory drawing of the CPU board marks it Not Used and the chart has no such row.", (SWITCH_BOARD, GUIDE, CHART, CORE)
			elif address == 46:
				label, notes, refs = "Unfitted Direct Input 46", "The driver reads this position with the outhole, slam and bookkeeping-reset inputs. It is input IN-9 of the CPU board's U3, which the factory drawing leaves unconnected.", (INPUT_BOARD, CORE, RUNTIME)
			elif address >= 81:
				label, notes, refs = f"Unused Flipper-Column Position {address}", "Position of PinMAME's flipper column that System 1 does not use. The VPinMAME library names 81 and 83 for tables that press the upper flippers separately; this machine has one button per side.", (COMMON, CORE, LIBRARY)
			elif address < 0:
				label, notes, refs = f"Unread Emulator Column Position {address}", "The System 1 driver never reads this position for the CPU.", (CORE, PROFILE)
			else:
				label, notes, refs = f"Unread Matrix Position {address:02}", "The CPU scans strobes 0-5 only, so the ROM cannot read this position.", (CORE, PROFILE)
			if address in (12, 15, 22, 42, 54, 62, 72):
				notes += " The shared ROM code still reacts to a closure written here; a recreation must leave it open."
			kind = "switch" if address in chart else "virtual"
			entry = device(f"switch.unused-{str(address).replace('-', 'minus-')}", label, kind, SWITCH, address, "unused", refs, notes, printed)
			finish(entry, not_applicable("unused" if kind == "switch" else "virtual", *refs))
	for address in range(1, 25):
		number = PRINTED_DIP[address]
		if number <= 8:
			chute, weight = (1, 1 << (number - 1)) if number < 5 else (2, 1 << (number - 5))
			label, meaning = f"S{number} Coin Chute {chute} Price, Value {weight}", f"The four switches of chute {chute} add up to a price setting 0-15; the knowledge note lists the credits per coin for each." + (" Without effect while S19 is on." if chute == 2 else "")
			refs = (CORE, INPUT_BOARD, GUIDE, RUNTIME)
		elif number in OPTIONS:
			label, meaning = f"S{number} {OPTIONS[number][0]}", OPTIONS[number][1]
			refs = (CORE, INPUT_BOARD, GUIDE, SCRIPT, RUNTIME)
		else:
			label, meaning, refs = f"S{number} Unassigned Option Switch", "Fitted on the CPU board but without a function in System 1 games.", (CORE, GUIDE)
		entry = device(f"dip.s{number}", label, "dip_switch", DIP, address, "used" if number in OPTIONS or number <= 8 else "unused", refs, meaning, f"S{number}", location="CPU board", switch_type="dip")
		entry["spatial"] = not_applicable("dip_switch", *refs)
		inputs.append(entry)
	return inputs + hard_wired_contacts(measured)


def hard_wired_contacts(measured: Measurements) -> list[dict[str, Any]]:
	"""The contacts that fire the bumper and switch the flipper windings without the CPU."""
	own = " A 24 V contact in the coil's own circuit. The CPU does not read it and PinMAME has no address for it; the binding is this record's own."
	stroke = ("One at each of the two flippers. Normally closed: it bridges the 40 ohm winding, so the coil pulls with the 2.8 ohm winding alone. The crank opens it at the end of the stroke, "
		"which puts both windings in series to hold. Nothing reports it; a recreation needs it only as a description. Placed at the contacts, seen from below.")
	inputs = []
	for number, (identifier, label, notes) in enumerate((
		("switch.pop-bumper-firing", "Pop Bumper Firing Contact", "Closes when the ball presses the bumper's skirt and fires the coil, if the T and Q relays supply it. The other contact in the same stack is closed by the moving coil and scores, on switch 51. Placed at the stack, seen from below, behind the bumper's axis."),
		("switch.left-flippers-end-of-stroke", "Left Flippers End-of-Stroke Contacts", stroke),
		("switch.right-flippers-end-of-stroke", "Right Flippers End-of-Stroke Contacts", stroke),
	), 1):
		entry = device(identifier, label, "switch", CONTACT, number, "used", (GUIDE, *((COIL_FEED,) if number == 1 else ()), BELOW), notes + own, switch_type="leaf", quantity=len(FROM_BELOW[identifier]))
		entry["normally_closed"] = number > 1
		entry["spatial"] = from_below(identifier, "sensor", measured)
		inputs.append(entry)
	return inputs


def output_wiring(root: Path) -> dict[str, dict[str, Any]]:
	"""Driver wiring by printed code, L01-L36 and Sol. 1-8, joined with the solenoid table."""
	check_chart_against_factory(root)
	coils = {row["Code"]: row for row in chart_table(root, "Solenoids") if row["Code"] != "[blank]"}
	result: dict[str, dict[str, Any]] = {}
	for row in chart_table(root, "Lamps and solenoids"):
		if row["Code"] == "[blank]":
			continue
		code = row["Code"].replace("Solenoid", "Sol.")
		wiring = {"board": "A3 driver board", "driver_transistor": f"{row['Transistor']} ({row['Transistor type']})", "control_connection": f"A3{row['Connector']}", "control_wire": f"{row['Wire color']} ({row['Wire code']})"}
		coil = coils.get(code)
		if coil:
			# The output table is the one checked against the factory drawing.
			require(coil["Driver transistor"].removesuffix(" - UPT") == row["Transistor"], f"{code}: the chart's tables name different transistors")
			power = coil["Power wire"] if coil["Power wire"] != "[as above]" else "Orn-Red-Red (322)"
			if power != "[blank]":
				wiring["power_wire"] = power.replace(" [one cell for three rows]", "")
		result[code] = {"printed": row["Description"], "wiring": wiring, "part": coil["Coil type"] if coil and coil["Coil type"].startswith("A-") else None}
	return result


def build_outputs(root: Path, measured: Measurements) -> list[dict[str, Any]]:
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
			identifier, label, kind, code, notes = SOLENOIDS[address]
			color = {7: "green", 8: "red"}.get(address)
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, CORE, GUIDE) + ((COILS,) if address in (1, 6, 7, 8) else ())
			if color:
				notes = reset_notes(color) + " Power through a 2 A slow-blow fuse on the playfield."
				refs += (BELOW, COIL_FEED, BOTTOM_BOARD)
			elif address in (1, 6):
				refs += (BELOW,)
			entry = device(identifier, label, kind, SOLENOID, address, "used", refs, notes, code)
			if address in (2, 3, 4, 5):
				entry["physical"]["location"] = "lower cabinet"
				entry["roles"] = ["cabinet.knocker" if address == 2 else "cabinet.sound"]
				spatial = not_applicable("cabinet_or_service", GUIDE, CHART)
			else:
				spatial = from_below(identifier, "effect", measured)
			add(entry, code, spatial)
		elif address == 17:
			refs = (CORE, RUNTIME, SCRIPT)
			add(device("signal.game-on", "Game On", "virtual", SOLENOID, address, "used", refs, "Computed by PinMAME: on while lamp 1 (Q relay) is on and lamp 2 (T relay) is off. It enables the flipper states at 45-48. There is no driver or load behind it."), None, not_applicable("virtual", *refs))
		elif address >= 45:
			side, button = ("right", 82) if address < 47 else ("left", 84)
			refs = (COMMON, CORE, CORE_LIBRARY, SCRIPT, RUNTIME)
			if address % 2:
				add(device(f"virtual.{side}-flippers-power-synthetic", f"{side.title()} Flippers, Second Output", "virtual", SOLENOID, address, "used", refs,
					f"PinMAME raises it together with {address + 1}, the output of the {side} flippers, from the cabinet button. It is a copy, not a second coil or a winding of its own."), None, not_applicable("virtual", *refs))
				continue
			identifier, connection, wire = f"virtual.{side}-flippers-hold-synthetic", *(("A6J5-5", "Orn-Grn-Grn (355)") if side == "right" else ("A6J5-4", "Orn-Yel-Yel (344)"))
			refs = (CHART, COILS, COIL_FEED, BOTTOM_BOARD, *((LIGHT_BOX,) if side == "left" else ()), GUIDE, *refs, TABLE, ABOVE, BELOW)
			pivots = [measured.objects[name] for name in FLIPPER_PIVOTS[side]]
			entry = device(identifier, f"{side.title()} Flippers (Lower and Upper)", "coil", SOLENOID, address, "used", (*refs, VPW),
				f"Two coils, one for the lower and one for the short upper flipper, on the same button line. Each has a 2.8 ohm winding to pull and a 40 ohm winding to hold. No transistor drives them: the {side} button ({button}) closes the circuit, whose power comes through the contacts of the T and Q relays, so the flippers are dead between games and after a tilt. "
				f"PinMAME raises {address - 1} and {address} together while the button is held and solenoid 17 is on, and JPSalas's table moves both flippers from {address}. VPW's moves the lower one from it and gives the upper one a callback of its own, run through the script library's FastFlips. Neither number reports one winding. Placed at the coils, which hang under the playfield beside the flippers, the lower one first. The pivot of the lower flipper is at x {pivots[0][0]}, y {pivots[0][1]}, that of the upper one at x {pivots[1][0]}, y {pivots[1][1]}. The ID dates from the time when the output was taken for a synthetic one and stays, because tables bind to it.",
				part_number="A-17875", quantity=2)
			entry["wiring"] = {"board": "Uncontrolled, bottom board harness", "power_connection": connection, "power_wire": wire}
			add(entry, None, from_below(identifier, "effect", measured))
		else:
			if address <= 12:
				refs, notes = (DRIVER_BOARD, GUIDE, CORE, RUNTIME), "The CPU can write this bit and the ROM's solenoid test pulses it, but the driver board has only eight solenoid drivers."
			else:
				refs, notes = (CORE, COMMON, PROFILE), "The System 1 driver never sets this address."
			add(device(f"solenoid.unused-{address}", f"Unfitted Solenoid Address {address}", "virtual", SOLENOID, address, "unused", refs, notes), None, not_applicable("virtual", *refs))
	for address in range(1, 65):
		code = f"L{address:02}"
		if address in LAMP_DRIVEN:
			identifier, label, kind, notes = LAMP_DRIVEN[address]
			color = {17: "yellow", 18: "blue"}.get(address)
			refs = (CHART, COILS, DRIVER_BOARD, GUIDE, RUNTIME, CORE, SCRIPT, BELOW) + ((COIL_FEED, LAMP_FEED, BOTTOM_BOARD, LIGHT_BOX) if address <= 2 else (COIL_FEED, BOTTOM_BOARD))
			if color:
				notes = reset_notes(color) + " Driven from a lamp output: the lamp transistor is the pre-driver of a 2N5875 power transistor under the rear of the playfield. The chart prints the pre-driver as MPS-U45 in one table and MPS-A13 in the other; the factory's driver board drawing has MPS-A13. Power through a 2 A slow-blow fuse on the playfield."
			entry = device(identifier, label, kind, LAMP, address, "used", refs, notes, code)
			if color:
				add(entry, code, from_below(identifier, "effect", measured))
				outputs[-1]["wiring"] = {**outputs[-1]["wiring"], "driver_transistor": f"Q{address} pre-driver (MPS-A13), 2N5875 under the playfield"}
			else:
				entry["roles"] = ["internal.relay"]
				add(entry, code, not_applicable("internal_nonvisual", GUIDE, CHART))
		elif address == 3:
			refs = (CHART, DRIVER_BOARD, LIGHT_BOX, BOTTOM_BOARD, RUNTIME, SCRIPT, GLASS, LIT)
			entry = device("lamp.high-game-to-date", "High Game to Date", "lamp", LAMP, address, "used", refs, "Backglass legend, lit while the displays show the high score between games. Its 6 V DC does not pass the T relay, so a tilt does not darken it.", code, location="backbox")
			entry["roles"] = ["cabinet.backglass"]
			add(entry, code, not_applicable("cabinet_or_service", GLASS, CHART))
		elif address in LAMPS:
			identifier, label, notes = LAMPS[address]
			refs = (CHART, DRIVER_BOARD, RUNTIME, SCRIPT, ABOVE, SAMPLE) + ((VPW, GLASS, BACKBOX, LIGHT_BOX, BOTTOM_BOARD) if address == 4 else ())
			add(device(identifier, label, "lamp", LAMP, address, "used", refs, notes, code, **({"quantity": 2} if address == 4 else {})), code, located(identifier, "emitter", [f"li{address}"], measured))
		elif address == 37:
			refs = (INPUT_BOARD, DRIVER_BOARD, CORE, RUNTIME)
			add(device("signal.bonus-multiplier-1x", "Bonus Multiplier 1X Flag", "virtual", LAMP, address, "used", refs, "On while the bonus multiplier stands at 1X, from the start of a ball until lamp 21, 22, 20 or 19 shows a higher one. The driver board stops at 36 lamps and the playfield has no 1X insert, so nothing lights."), None, not_applicable("virtual", *refs))
		else:
			if address == 34:
				refs, notes = (CHART, ABOVE, BELOW, GLASS, SCRIPT, RUNTIME), "The chart prints \"Not Used\", with wire Grn-Grn-Grn (555). Nothing is left for it to light: each of the thirty playfield inserts and each lit legend of the backglass belongs to another output. The ROM raises the address only in its lamp test, together with 3-44."
			elif address <= 44:
				refs, notes = (INPUT_BOARD, DRIVER_BOARD, CORE, RUNTIME), "The CPU can write this bit and the lamp test raises it, but the factory drawing marks its strobe Not Used and the driver board stops at 36 lamps."
			else:
				refs, notes = (CORE, PROFILE), "Tail of the emulator's lamp matrix; the System 1 driver never sets it."
			kind = "lamp" if address == 34 else "virtual"
			add(device(f"lamp.unused-{address}", f"Unfitted Lamp Address {address}", kind, LAMP, address, "unused", refs, notes, code if address == 34 else None), code if address == 34 else None, not_applicable("unused" if kind == "lamp" else "virtual", *refs))
	return outputs + hard_wired(root, measured) + general_illumination(root, measured)


def hard_wired(root: Path, measured: Measurements) -> list[dict[str, Any]]:
	"""The coils and backglass legends that no CPU output drives."""
	own = " No driver and no PinMAME address belong to it; the binding is this record's own."
	coils = {row["Solenoid description"]: row for row in chart_table(root, "Solenoids") if row["Solenoid type"] == "Directly"}
	bumper = device("device.pop-bumper", "Pop Bumper Coil", "coil", DIRECT, 1, "used", (CHART, COILS, GUIDE, COIL_FEED, TABLE, ABOVE, BELOW),
		"The bumper's skirt closes a contact that fires the coil. Dead between games and after a tilt: its supply passes the contacts of the T and Q relays. A recreation fires it itself while solenoid 17 is on. Placed at the bumper, around whose axis it sits." + own,
		part_number=coils["Pop Bumper"]["Coil type"], quantity=1)
	bumper["wiring"] = {"board": "Uncontrolled, playfield harness", "power_wire": coils["Pop Bumper"]["Power wire"]}
	bumper["spatial"] = located("device.pop-bumper", "effect", ["Bumper1"], measured)
	lockout = device("device.coin-lockout", "Coin Lockout", "coil", DIRECT, 2, "used", (CHART, LIGHT_BOX, BOTTOM_BOARD, GUIDE), "Wired straight to ground, so it is powered whenever the machine is on, a tilt included." + own,
		part_number=coils["Coin Lockout"]["Coil type"], quantity=1, location="coin door")
	lockout["roles"] = ["cabinet.coin-door"]
	lockout["wiring"] = {"board": "Uncontrolled, bottom board harness", "power_connection": coils["Coin Lockout"]["Connector"], "power_wire": coils["Coin Lockout"]["Power wire"], "return_connection": "A6J1-15", "return_wire": "54", "return_component": "ground"}
	lockout["spatial"] = not_applicable("cabinet_or_service", CHART, LIGHT_BOX)
	outputs = [bumper, lockout]
	wires = {row["Description"]: f"{row['Wire color']} ({row['Wire code']})" for row in chart_table(root, "Lamps and solenoids") if row["Transistor"].endswith(" Relay")}
	cup = " One bulb in a cup of its own behind the glass."
	for number, (identifier, label, connection, printed, notes) in enumerate((
		("lamp.ball-in-play-legend", "Ball in Play Legend", "A6J3-15", "Ball in Play", "Lit during a game, while the Q relay is on (lamp output 1)." + cup),
		("lamp.game-over-legend", "Game Over Legend", "A6J3-1", "Match / Game Over Light", "Lit between games, while the Q relay is off (lamp output 1), together with the match legend on the same wire. The common factory drawing of the light box gives it a #455 bulb, which blinks by itself; whether this game left the factory with one is not known." + cup),
		("lamp.match-legend", "Match Legend", "A6J3-1", "Match / Game Over Light", "The glass reads NUMBER TO MATCH. Lit between games, while the Q relay is off (lamp output 1), together with the game over legend on the same wire." + cup),
		("lamp.tilt-legend", "Tilt Legend", "A6J3-10", "Tilt Light", "Lit while the T relay is on (lamp output 2)." + cup),
	), 1):
		entry = device(identifier, label, "lamp", LEGEND, number, "used", (CHART, LIGHT_BOX, GUIDE, GLASS, BACKBOX, *((LIT,) if number in (2, 3) else ())), notes + own, location="backbox")
		entry["roles"] = ["cabinet.backglass"]
		entry["wiring"] = {"board": f"Bottom board transformer, through a contact of the {'T' if number == 4 else 'Q'} relay", "power_connection": connection, "power_wire": wires[printed],
			"return_connection": "A6J3-13", "return_wire": "Black (000)", "nominal_voltage_v": 6.3, "voltage_type": "ac"}
		entry["spatial"] = not_applicable("cabinet_or_service", CHART, LIGHT_BOX)
		outputs.append(entry)
	return outputs


def general_illumination(root: Path, measured: Measurements) -> list[dict[str, Any]]:
	"""The three lighting circuits without a controller address."""
	own = " It has no driver and no PinMAME address; the binding is this record's own."
	fused = {row["Description"]: row["Wire out"] for row in chart_table(root, "Fuse list")}
	playfield_wire, backbox_wire = fused["G.I. Playfield (via Tilt Relay) & Coin Chute 6VAC"], fused["G.I. Name & Scene Lights 6VAC"]

	def circuit(number: int, identifier: str, label: str, refs: tuple[str, ...], notes: str, wiring: tuple[str, str, str], spatial: dict[str, Any], **physical: Any) -> dict[str, Any]:
		entry = device(identifier, label, "gi", ILLUMINATION, number, "used", refs, notes + own, **physical)
		entry["wiring"] = {"board": "Bottom board transformer, uncontrolled", "power_connection": wiring[0], "power_wire": wiring[1], "return_connection": wiring[2], "return_wire": "Black (000)", "nominal_voltage_v": 6.3, "voltage_type": "ac"}
		entry["spatial"] = spatial
		return entry

	holes = sorted(measured.photos["above"]["general_illumination_holes"], key=lambda name: int(name[2:]))
	require(holes == LAMP_HOLES, "general illumination holes")
	sockets = located("gi.playfield", "emitter", holes, measured)["placements"]
	sockets += placed("gi.playfield", "emitter", [(measured.objects[BUMPER_LAMP], (TABLE, LIT, LIT_REAR))])["placements"] + placed("gi.playfield", "emitter", [(measured.parts[HOLE_LAMP], (BELOW, LIT_REAR))])["placements"]
	for number, placement in enumerate(sockets, 1):
		placement["id"] = f"gi.playfield.emitter-{number}"
	playfield = circuit(1, "gi.playfield", "Playfield General Illumination", (CHART, GUIDE, BOTTOM_BOARD, TABLE, *VIEWS.values(), LIT, LIT_REAR, FUSE_CARD),
		f"On whenever the machine is on, except during a tilt: its current passes a contact of the T relay, so it is dark while lamp output 2 is on. The {len(sockets)} sockets are counted on photographs. Sixteen stand in round holes of the board; twelve of them can be seen from below and the other four are hidden by the green and yellow banks. "
		"One stands in the bumper: a lit machine shows its cap glowing, and no controlled lamp belongs to it. One stands on a bracket behind the count-down hole and lights the hole from inside: it glows in a lit machine while the inserts beside it are dark, and its leads are the twisted pair of the other sockets, not the single wires of the controlled lamps. Bulbs #44 or #47. "
		"The connector pins are those of the common factory drawing C-19393, whose wire for the circuit is the chart's. The sources differ on its fuse: 10 A in the chart and on the drawing, 7½ A on the card in the sample game's cabinet.",
		("A6P5-1", playfield_wire, "A6P4-7"), {"status": "validated", "placements": sockets}, location="playfield", quantity=len(sockets))
	backbox = circuit(2, "gi.backbox", "Backbox General Illumination (Name and Scene Lights)", (CHART, GUIDE, BOTTOM_BOARD, LIGHT_BOX, BACKBOX, LIT, FUSE_CARD),
		"The lamps that light the name and the scene on the backglass: 34 in the one lit machine whose lamp board was photographed, eleven in a row at the top and 23 below. No factory document gives their number. On whenever the machine is on, a tilt included: no relay contact lies in the circuit. The legends Ball in Play, Game Over, Match and Tilt share its return but are switched by the Q and T relays.",
		("A6J3-12", backbox_wire, "A6J3-13"), not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="backbox", quantity=34)
	coins = circuit(3, "gi.coin-chutes", "Coin Chute Lights", (CHART, BOTTOM_BOARD, LIGHT_BOX),
		"Two lamps behind the coin chutes. They hang on the fuse of the playfield circuit but branch off on the bottom board, before the T relay, so a tilt leaves them on.",
		("A6J1-7", playfield_wire, "A6J1-14"), not_applicable("cabinet_or_service", CHART, LIGHT_BOX), location="coin door", quantity=2)
	backbox["roles"], coins["roles"] = ["cabinet.backglass"], ["cabinet.coin-door"]
	return [playfield, backbox, coins]


def build_mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> dict[str, Any]:
		return {"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(SCRIPT, RUNTIME, *refs)}

	value = {"green": "It is the first link of the multiplier chain (2X).", "yellow": "It is the second link of the multiplier chain (3X with green).",
		"red": "It is the third link of the multiplier chain (4X with green and yellow).", "blue": "It is the last link of the multiplier chain (5X with the other three)."}
	result = []
	for color, bank in BANKS.items():
		result.append(mechanism(f"{color}-drop-targets", f"{color.title()} Four-Target Drop Bank", "drop_target_bank", [bank["reset"]], [f"switch.{color}-drop-target-{number}" for number in range(1, 5)],
			f"Four targets in line, numbered {bank['order']}. At rest all four stand. A struck target drops, closes its switch and stays down. When the fourth is down the ROM fires the common reset coil and lights the bank's 5,000 insert and its bottom lane. With three balls a game (S9 on) it also scores 5,000; with five it adds nothing. The reset also fires at the start of every ball. {value[color]} "
			"The ROM cannot drop a target and has no other sign that the reset worked than the four switches opening. The coil shares the pop bumper's supply through the contacts of the T and Q relays, so it can only pull while solenoid 17 is on. In the harness runs the ROM never fired it at another time.", CHART, CARD, COIL_FEED, BELOW))
	result += [
		mechanism("count-down-hole", "Count-Down Kick-Out Hole", "kicker", ["device.hole-kicker"], ["switch.count-down-hole"],
			"The ball drops into the hole at the top centre and holds the switch closed. The ROM scores 500, or 5,000 with lamp 13 lit. With lamp 15 lit it also counts down the 20,000 bonus, times the multiplier, and starts the ladder again at 1,000. Then it fires the kicker, which throws the ball out down the playfield. While the switch stays closed the ROM scores the hole again and pulses the coil again, so the ball has to leave on the first kick.", CHART, CARD, BELOW),
		mechanism("outhole", "Outhole and Shooter Lane", "kicker", ["device.outhole-kicker"], ["switch.outhole"],
			"One ball and no trough. The ball rests in the outhole behind the apron and closes the switch; at the end of a ball the ROM counts the bonus and then, if another ball is due, fires the kicker, which throws the ball right into the shooter lane. After the last ball it leaves the ball there until the next game starts. The player shoots it with a manual plunger; no switch watches the lane. With the ball home, the new ball is set up when the outhole switch opens: that is when the banks are raised and the lamps start afresh. If the outhole is already empty when a game is started, the ROM fires the kicker once and sets up ball 1 without waiting for the switch.", CHART, GUIDE, BELOW),
		mechanism("pop-bumper", "Pop Bumper", "other", ["device.pop-bumper"], ["switch.pop-bumper-firing", "switch.pop-bumper"],
			"One bumper in the upper middle. Its skirt closes a contact that fires the A-1496 coil directly, powered through the contacts of the T and Q relays, so it is dead between games and after a tilt. A second contact tells the ROM, which scores 1,000. No PinMAME output reports the coil: a recreation fires the bumper itself while solenoid 17 is on.", CHART, GUIDE),
		mechanism("left-flippers", "Left Flippers (Lower and Upper)", "other", ["virtual.left-flippers-hold-synthetic"], ["switch.left-flipper-button", "switch.left-flippers-end-of-stroke"],
			"A long lower flipper and a short upper one at the front end of the upper left side lane, moved together by the left button. Two-winding A-17875 coils, fed directly by the button and live only while the Q relay is on and the T relay is off. At the end of the stroke each flipper opens its own contact, which puts the hold winding in series.", CHART, GUIDE, COMMON),
		mechanism("right-flippers", "Right Flippers (Lower and Upper)", "other", ["virtual.right-flippers-hold-synthetic"], ["switch.right-flipper-button", "switch.right-flippers-end-of-stroke"],
			"The mirror image of the left pair, moved together by the right button, with the same coils and contacts.", CHART, GUIDE, COMMON),
		mechanism("game-and-tilt-relays", "Game Over (Q) and Tilt (T) Relays", "other", ["relay.game-over-q", "relay.tilt-t"], ["switch.tilt", "switch.slam"],
			"Q pulls in at the start of a game and stays in to its end: it gives the flippers, the bumper and the bank resets their power and switches the backglass legends. A tilt pulls T in. T's contacts cut the flippers, the bumper, the bank resets, the controlled lamps of the playfield and its general illumination, and nothing scores. With option S12 on the outhole kicker keeps its supply: the ROM pulses it while the tilted ball lies in the outhole, and lets T go when the outhole switch opens, a tenth of a second before it raises the banks. With S12 off the game ends at once: T and Q both drop within a few hundredths of a second, and the ball that then reaches the outhole is not kicked. Opening a slam contact ends the game: the knocker sounds four times and Q drops about a second and a half later. The ROM goes on publishing the lamps it wants lit during a tilt, so a recreation must darken all playfield lamps itself while lamp 2 is on.", GUIDE, CHART, COILS, COIL_FEED, LAMP_FEED, BOTTOM_BOARD, LIGHT_BOX),
	]
	return result


def build_sources(root: Path) -> list[dict[str, Any]]:
	def excerpt(name: str, locator: str) -> dict[str, Any]:
		path = EXCERPTS / f"{name}.md"
		return {"id": name, "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, 2026-12-23" + (" and 2026-12-24" if name in EXTENDED_EXCERPTS else ""), "reviewed": True}

	runs = load_json(root / RUNS_PATH)
	core = f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/"
	main, other = TABLES["archive-2020"], TABLES["vpw-1.0.0"]
	external = f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}"
	artifacts = f"external:pinmame-review-artifacts/{MACHINE_ID}"

	def photo(identifier: str, name: str, uri: str, locator: str, attribution: str, acquired: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": "human_review", "uri": uri, "sha256": RETAINED[f"photos/{name}"], "locator": f"{locator} Retained as {artifacts}/photos/{name}.",
			"original_filename": name.rsplit("/", 1)[-1], "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": attribution, "acquired_at": acquired, **({"excerpts": list(excerpts)} if excerpts else {})}

	def drawing(identifier: str, name: str, locator: str, *excerpts: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": "manual", "uri": f"http://www.pinrepair.com/sys1/{name}", "sha256": RETAINED[f"web/pinrepair-{name}"], "locator": f"{locator} Retained as {artifacts}/web/pinrepair-{name}.",
			"original_filename": name, "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "D. Gottlieb & Co., reproduced by PinRepair", "acquired_at": "2026-12-23T15:45:00Z", **({"excerpts": list(excerpts)} if excerpts else {})}

	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	old_mame = {"license": "PinMAME old MAME license: the file carries no BSD-3-Clause marker (pinned LICENSE)", "attribution": "PinMAME contributors"}
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": core + "gts1.c", "revision": REVISION, "sha256": "371af3b41e0ece017b4b0734c43565e0d9ffa70d1af42acb43583353e0e0c7ee",
			"locator": "GTS1_sw2m, port_w, lamp_w, GTS1_vblank, SWITCH_UPDATE and the GTS1T machine", **old_mame},
		{"id": COMMON, "kind": "pinmame_core", "uri": core + "core.c", "revision": REVISION, "sha256": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
			"locator": "core_updateSw, core_getSol, core_getSw and core_getDip", **old_mame},
		{"id": GAME, "kind": "pinmame_core", "uri": core + "gts1games.c", "revision": REVISION, "sha256": "1693527852b4d66e6a83d91f9b37d99b25d209c2196634d2c7920905bb1dc7c0",
			"locator": "sys1_disp; INIT_S1(countdwn, sys1_disp); 422.cpu; CORE_CLONEDEFNV(countdwn, gts1, \"Count-Down\", 1979, \"Gottlieb\", gl_mGTS1T, 0)", **old_mame},
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "locator": "PinmameGetGames", **bsd},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts1.json", "revision": "repository", "locator": "Address rules and notes of the System 1 profile", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": LEGACY, "kind": "legacy_json", "uri": "https://github.com/vpinball/pinmame-game-defs", "revision": "4ea106d080728648a693af3b4dcabb091eee0a02", "locator": "games/count-down.json; origin of the vpe-legacy aliases", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": CHART, "kind": "manual", "uri": f"http://www.pinballrebel.com/pinball/cards/Tech_Charts/{CHART_FILE}", "sha256": CHART_SHA256, "revision": "2019-10-25",
			"locator": f"One page: fuse list, switch matrix, lamps and solenoids. An enthusiast's chart redrawn from the factory documents, not a factory print. The factory manual and schematic are not publicly available except for the drawings the repair guide reproduces; where those overlap with the chart, every row agrees, and the curator checks it. Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/{CHART_FILE}. The Wayback Machine's capture 20210417005753 has the same bytes.",
			"original_filename": CHART_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Inkochnito (www.inkochnito.nl), hosted by Pinball Rebel", "acquired_at": "2026-12-23T14:16:19Z",
			"excerpts": [excerpt("technical-chart", "The whole page")]},
		{"id": GUIDE, "kind": "human_review", "uri": "http://www.pinrepair.com/sys1/", "sha256": RETAINED["web/pinrepair-sys1.html"], "locator": f"Gottlieb System 1 repair guide. Retained as {artifacts}/web/pinrepair-sys1.html.",
			"license": "NOASSERTION", "attribution": "PinRepair (Clay Harrell)", "acquired_at": "2026-12-23T14:20:00Z", "excerpts": [excerpt("pinrepair-system-1", "Boards, relays, slam and tilt switches, option switches, bookkeeping and coils")]},
		drawing(COILS, "s15875_1.jpg", "Part of Count-Down's playfield schematic: controlled coils, relays and coil part numbers.", excerpt("factory-drawings", "All eight drawings")),
		drawing(DRIVER_BOARD, "driver2.gif", "Schematic diagram PB00-X111 issue 2 of the master driver board: transistor, type and pin of all 44 outputs."),
		drawing(SWITCH_BOARD, "cpu3.gif", "Schematic diagram PB00-X101 issue 1 of the control board, page 2: strobes, returns and their pins."),
		drawing(INPUT_BOARD, "cpu4.gif", "The same drawing, page 3: direct inputs, lamp data strobes and option switches."),
		drawing(COIL_FEED, "s1coils2.gif", "Bumper and flipper circuit with the T and Q contacts, common to System 1."),
		drawing(LAMP_FEED, "s1lamps.gif", "Controlled-lamp circuit with the T contact, common to System 1."),
		drawing(BOTTOM_BOARD, "bottom1.gif", "Bottom board schematic C-19393, common to System 1: 6 V DC, 25 V DC and 6.3 V AC with their fuses and pins.", excerpt("factory-drawings", "Section Bottom board")),
		drawing(LIGHT_BOX, "bottom2.gif", "Bottom board and light box schematic C-19410, common to System 1: backglass legends, name and scene lights, coin chute lights.", excerpt("factory-drawings", "Section Light box and cabinet")),
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{external}/archive-2020/extracted/script.vbs", "sha256": main["script"], "revision": "1.0.0 (2018)", "known_working": True,
			"locator": "Switch, solenoid and lamp bindings, drop-target banks and the option form", "license": "NOASSERTION", "attribution": "JPSalas; option form by Inkochnito", "acquired_at": "2026-12-23T14:16:57Z",
			"excerpts": [excerpt("vpx-runtime", "Bindings of both retained scripts")]},
		{"id": VPW, "kind": "vpx_script", "uri": f"{external}/vpw-1.0.0/extracted/script.vbs", "sha256": other["script"], "revision": "VPW 1.0.0", "known_working": True,
			"locator": "The same bindings in VPW's table, which descends from JPSalas's and is not independent. It places the red targets in the opposite order, which the wires in two photographs rule out.", "license": "NOASSERTION", "attribution": "VPin Workshop, after JPSalas", "acquired_at": "2026-12-23T14:16:57Z"},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{external}/archive-2020/{main['file'].replace(' ', '%20')}", "sha256": main["sha256"], "revision": "1.0.0 (2018)",
			"locator": f"Bounds left=0 top=0 right=952 bottom=1974; coordinates are x/952 and y/1974. Extracted with vpxtool git:v0.33.3: {main['files']} files, {main['bytes']} bytes, manifest SHA-256 {main['manifest']}.",
			"original_filename": main["file"], "license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "JPSalas", "acquired_at": "2026-12-23T14:16:57Z"},
		{"id": LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/gts1.vbs", "sha256": LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "Switch and solenoid constants, key handlers", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt("gts1-library", "Constants and flipper keys")]},
		{"id": CORE_LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/core.vbs", "sha256": CORE_LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "vpmMapLights and the flipper callback numbers both tables rely on", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATH.as_posix()}", "sha256": sha256(root / RUNTIME_PATH), "revision": REVISION,
			"locator": f"{len(runs['runs'])} harness runs of countdwn, listed with their digests in {RUNS_PATH.as_posix()} beside that of the folder's manifest.json, and retained under external:runtime-evidence/{MACHINE_ID}: switch, lamp and solenoid tests, scoring, bank orders, option switches and coin settings. {runs['rom_note']}",
			"license": "MIT", "attribution": "Generated locally from pinned PinMAME and an authorized ROM; ROM files are not redistributed"},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=573", "sha256": RETAINED["web/ipdb-573.html"], "source_id": "ipdb:573",
			"locator": f"D. Gottlieb & Company, model 422, April 1979, System 1, 4 players, 9,900 units; design Ed Krynski, art Gordon Morison; 4 flippers, 1 pop bumper, four 4-bank drop targets, 2 star rollovers, 1 kick-out hole, no slingshots. Retained as {artifacts}/web/ipdb-573.html.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "acquired_at": "2026-12-23T14:14:58Z"},
		photo(CARD, "image-23.jpg", "https://www.ipdb.org/images/573/image-23.jpg", "IPDB picture 27081, factory instruction card B-19150.", "John Gray, hosted by the Internet Pinball Database", "2026-12-23T14:19:57Z", excerpt("instruction-card", "The whole card")),
		photo(GLASS, "image-35.jpg", "https://www.ipdb.org/images/573/image-35.jpg", "IPDB picture 63641, reverse of the backglass.", "Vic Camp, hosted by the Internet Pinball Database", "2026-12-23T14:21:10Z", excerpt("backbox-photos", "Display windows and lit legends")),
		photo(BACKBOX, "pinside-349467/169_pinside_forum_8336799_24_a45a7efa0113.jpeg", "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "Pinside topic 349467, post 8336799: the lamp board of the open backbox, with a bulb in its own cup behind each of the SHOOT AGAIN, TILT, GAME OVER, BALL IN PLAY and NUMBER TO MATCH legends.", "RightNut (Pinside)", "2026-12-23T14:28:02Z", excerpt("backbox-photos", "Bulbs and cups of the lamp board")),
		photo(LIT, "pinside-349467/188_pinside_forum_8402409_2_32b223e0aceb.jpeg", "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "Pinside topic 349467, post 8402409: the restored machine lit between games, with the backglass open.", "RightNut (Pinside)", "2026-12-23T14:28:06Z", excerpt("backbox-photos", "Which lamps are lit between games")),
		photo(LIT_REAR, "pinside-349467/187_pinside_forum_8402409_1_ad1293bbd917.jpeg", "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "The same post: the lit rear of the playfield with the bumper and the hole.", "RightNut (Pinside)", "2026-12-23T14:28:06Z", excerpt("playfield-photos", "Lamps of the general illumination")),
		photo(SAMPLE, "image-43.png", "https://www.ipdb.org/images/573/image-43.png", "IPDB picture 74413, playfield of sample game 01007 with every legend and insert colour.", "Jody Dugan, hosted by the Internet Pinball Database", "2026-12-23T14:20:27Z"),
		photo(BELOW, VIEW_FILES["below"].removeprefix("photos/"), "https://www.ipdb.org/images/573/image-45.png", "IPDB picture 74416, underside of the same playfield.", "Jody Dugan, hosted by the Internet Pinball Database", "2026-12-23T14:20:29Z"),
		photo(FUSE_CARD, "image-46.png", "https://www.ipdb.org/images/573/image-46.png", "IPDB picture 74417, open cabinet of the same game with the fuse card on its bottom board.", "Jody Dugan, hosted by the Internet Pinball Database", "2026-12-23T14:20:31Z", excerpt("playfield-photos", "Section Fuse card")),
		photo(RESTORATION, "pinside-349467/023_pinside_forum_7963407_e0e1888e267e.jpeg", "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "Pinside topic 349467, post 7963407: underside of RightNut's playfield before the restoration; the switch leads of the red bank.", "RightNut (Pinside)", "2026-12-23T14:27:27Z"),
		photo(BOARD, VIEW_FILES["board"].removeprefix("photos/"), "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "Pinside topic 349467, post 7950019: the bare board of the same playfield before its restoration, whole and from above.", "RightNut (Pinside)", "2026-12-23T14:27:26Z"),
		photo(ABOVE, VIEW_FILES["above"].removeprefix("photos/"), "https://pinside.com/pinball/forum/topic/countdown-is-dirty-", "Pinside topic 349467, post 8140345: stripped playfield from above.", "RightNut (Pinside)", "2026-12-23T14:27:46Z", excerpt("playfield-photos", "Legends, insert colours, wire colours and parts in the photographs from above and below")),
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	measured = Measurements(root)
	inputs, outputs = build_inputs(root, measured), build_outputs(root, measured)
	check_placements_enclosed(inputs + outputs, measured)
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Count-Down", "manufacturer": "Gottlieb", "year": 1979, "kind": "physical_pinball", "model_number": "422", "ipdb_id": 573, "opdb_id": "G56zB-MLv9k",
			"playfield": {"width": 952.0, "height": 1974.0, "units": "vpx", "provenance": provenance(TABLE)}},
		"controller": {"platform": "pinmame.gts1", "hardware_generation": "0x100000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": STATUS, "missing": [], "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
		"drivers": [{"id": "countdwn", "clone_of": "gts1", "description": "Count-Down", "year": "1979", "manufacturer": "Gottlieb", "flags": 0, "physical_compatibility": "identical",
			"variant_notes": "The only Count-Down driver: game PROM 422.cpu on the System 1 board with 3-tone sound. gts1 is the shared system set and not a game."}],
		"inputs": inputs, "outputs": outputs,
		"displays": [{"id": f"display.{slug}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", GAME, GLASS, GUIDE), "provenance": provenance(GAME, RUNTIME, GLASS)} for index, (slug, label, start, width) in enumerate(DISPLAYS)],
		"mechanisms": build_mechanisms(), "relationships": [], "sources": build_sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}


def build_spatial_report(definition: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	measured = Measurements(root)
	table = TABLES["archive-2020"]
	devices = definition["inputs"] + definition["outputs"]
	placed_devices = [entry for entry in devices if entry["spatial"]["status"] == "validated"]
	names = {point: name for name, point in measured.objects.items()}
	from_table, from_photograph = {}, {}
	contacts = {f"switch.ten-point-contacts.sensor-{index}": name for index, name in enumerate(PLAYFIELD_SWITCHES[53][2], 1)}
	for entry in placed_devices:
		for index, placement in enumerate(entry["spatial"]["placements"]):
			identifier, point = placement["id"], (placement["x"], placement["y"])
			if identifier in contacts:
				name = contacts[identifier]
				require(measured.contacts[name]["point"] == list(point), f"{identifier} is not at its opening")
				from_photograph[identifier] = {"part": f"opening of {name}", "photograph": "above", **{check: value for check, value in measured.contacts[name].items() if check != "point"}}
			elif placement["provenance"]["source_refs"][0] == BELOW:
				name = HOLE_LAMP if entry["id"] == "gi.playfield" else FROM_BELOW[entry["id"]][index]
				require(measured.parts[name] == list(point), f"{identifier} is not at its part")
				from_photograph[identifier] = {"part": name, "photograph": "below"}
			else:
				from_table[identifier] = {"table_object": names[point], **measured.table.get(names[point], {})}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 1974.0}, "x": "x/952; 0=left, 1=right", "y": "y/1974; 0=rear/backglass, 1=apron/player"},
		"extraction": {"fail_closed": True, "source_ref": TABLE, "file_count": table["files"], "total_bytes": table["bytes"], "manifest_sha256": table["manifest"], "manifest_uri": f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}/archive-2020/extracted/manifest.json"},
		"source_hashes": {"table_sha256": table["sha256"], "embedded_script_sha256": table["script"], "spatial_candidates_sha256": table["candidates"], "technical_chart_sha256": CHART_SHA256,
			"objects_seed_sha256": sha256(root / OBJECTS_PATH), "photos_seed_sha256": sha256(root / PHOTOS_PATH), "table_picture_sha256": ARTWORK[1],
			**{f"photo_{view}_sha256": RETAINED[VIEW_FILES[view]] for view in VIEWS}},
		"placed_device_count": len(placed_devices), "placement_count": len(from_table) + len(from_photograph), "not_applicable_device_count": len(devices) - len(placed_devices),
		"photo_check": {"limits": LIMITS, "placements": dict(sorted(from_table.items()))},
		"photograph_placements": dict(sorted(from_photograph.items())),
		"photograph_controls": measured.controls,
		"flipper_pivots": {name: {"point": list(measured.objects[name]), **measured.table[name], "hub_offset": measured.hub_offsets[name]} for names in FLIPPER_PIVOTS.values() for name in names},
		"bumper_coil_offset": round(photo_fit.distance(measured.parts["bumper coil"], measured.objects["Bumper1"]), 4),
		"table_projections": {f"{LAMPS[int(lamp[2:])][0]}.emitter": f"the lamp stands under the star button of switch {button[2:]}, which hides it in the photographs; the distances are the button's" for lamp, button in STAR_LAMPS.items()}
			| {"device.pop-bumper.effect": "the axis of the bumper, around which the coil sits under the board; the distance is the axis's, and the coil itself was read only at its lower end, which the photograph from below shows shifted",
				"gi.playfield.emitter-17": "the lamp in the pop bumper, at the table's light on the bumper's axis; lit photographs show the cap glowing, but no photograph shows the bulb"},
		"outhole": {"corners": {name: [round(value, 4) for value in point] for name, point in zip(OUTHOLE_CORNERS, measured.outhole())}, "table_ball_position": list(measured.objects["Drain"]), "distance_to_switch": measured.drain},
		"under_playfield_parts": measured.parts,
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used playfield device has a placement that agrees with a photograph of the real playfield, was measured in one, or stands on the axis of a part that does, as the projections say. Every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	hashes, limits = report["source_hashes"], report["photo_check"]["limits"]
	lines = ["# Count-Down (Gottlieb, 1979) spatial audit", "",
		f"Retained VPX SHA-256 `{hashes['table_sha256']}`; script `{hashes['embedded_script_sha256']}`; {report['extraction']['file_count']}-file extraction manifest `{report['extraction']['manifest_sha256']}`.", "",
		"Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974, rounded to six places; positions measured in a photograph are rounded to three.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Method", "",
		"No factory location drawing is available. A part that the ball touches or that the table models is placed at the table's object and checked against photographs. A contact or coil under the board, and each 10-point contact, is placed where a photograph shows it.", "",
		"Three photographs are used ([readings](../../../tools/seeds/gottlieb/count-down-1979-photos.json)), each fitted with a plane homography ([tool](../../../tools/photo_fit.py)):", "",
		"- *above*: RightNut's restored playfield, stripped, from above;",
		"- *board*: the same board bare before the restoration, seen whole;",
		"- *below*: the underside of sample game 01007.", "",
		"All three are held by parts of the table and by points of the picture the table stretches over its playfield: nail holes at the rear, the corners of the print, and the openings at the front. The board's outline, measured on the bare board, holds the photograph from below out to its edges. "
		f"The distances below are normalized; the build stops above {limits['above']} from above and on the bare board and above {limits['below']} from below. A part that holds a fit is checked by a fit without it. An empty cell means that no comparison was made in that photograph, mostly because the part is hidden there.", "",
		"Every placement lies inside the points that hold the photograph it rests on; the build stops otherwise.", "",
		"Parts under the board stand off it, and the camera then sees them shifted away from the point it stood over. The published positions are not corrected for this, because the heights are not known. The flipper hubs, whose pivots are known, are an example: "
		+ "; ".join(f"`{name}` {row['hub_offset'][0]:+}, {row['hub_offset'][1]:+}" for name, row in report["flipper_pivots"].items())
		+ f". They set no upper limit: a part that stands farther off shifts more. The bumper's coil, read on its lower end, appears {report['bumper_coil_offset']} from the bumper's axis, around which it sits.", "",
		"## Placements at the table's objects", "",
		"A drop target is measured from the line of its bank's slot, inside which the four must also lie in order. The photographs also settle which red target is which, on which the two retained tables disagree: see the [readings of the leads](../../../evidence/excerpts/gottlieb.count-down.1979/playfield-photos.md).", "",
		"| Placement | Table object | Above | Board | Below |", "| --- | --- | ---: | ---: | ---: |"]
	lines += [f"| `{identifier}` | `{row['table_object']}` | {row.get('above', '')} | {row.get('board', '')} | {row.get('below', '')} |" for identifier, row in report["photo_check"]["placements"].items()]
	lines += ["", "## Placements measured in a photograph", "", "The 10-point contacts are measured from above and compared with the bare board, with the underside where they can be seen, and with the rubber the table marks in front of them.", "",
		"| Placement | Part | Photograph | Board | Below | Table's rubber |", "| --- | --- | --- | ---: | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['part']} | {row['photograph']} | {row.get('board', '')} | {row.get('below', '')} | {row.get('table_rubber', '')} |" for identifier, row in report["photograph_placements"].items()]
	lines += ["", "## Flipper pivots", "", "Not placements: the flipper coils are placed where they hang. Their notes name these pivots.", "", "| Table object | x | y | Above | Hub, below |", "| --- | ---: | ---: | ---: | ---: |"]
	lines += [f"| `{name}` | {row['point'][0]} | {row['point'][1]} | {row['above']} | {row['below']} |" for name, row in report["flipper_pivots"].items()]
	lines += ["", "## Projections", ""] + [f"- `{identifier}`: {text}." for identifier, text in report["table_projections"].items()]
	outhole = report["outhole"]
	lines += ["", "## Outhole", "", "The switch and the kicker's coil are placed under the board. The ball itself comes to rest in the routed opening, whose corners, from above, are:", "", "| Corner | x | y |", "| --- | ---: | ---: |"]
	lines += [f"| {name} | {x} | {y} |" for name, (x, y) in outhole["corners"].items()]
	x, y = outhole["table_ball_position"]
	lines += ["", f"The retained table keeps its ball at {x}, {y} (`Drain`), inside the opening and {outhole['distance_to_switch']} from the switch."]
	lines += ["", "## Points that hold the photographs", "", "Beside the table's objects. The distance is from where all other points put it.", "", "| Point | Above | Board | Below |", "| --- | ---: | ---: | ---: |"]
	controls = report["photograph_controls"]
	lines += [f"| {name} | {controls['above'].get(name, '')} | {controls['board'].get(name, '')} | {controls['below'].get(name, '')} |" for name in sorted(set().union(*controls.values()))]
	lines += ["", "The outermost of these points are not enclosed by the others, so their own distances are extrapolated. The parts they are there to enclose are not: the build stops if one is.", "", "## Parts seen from below", "", "Every part read in the photograph of the underside, placed or not.", "", "| Part | x | y |", "| --- | ---: | ---: |"]
	lines += [f"| {name} | {x} | {y} |" for name, (x, y) in report["under_playfield_parts"].items()]
	return "\n".join([*lines, "", "## Decision", "", report["promotion_decision"], ""])


def check_external_evidence() -> None:
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.spatial import extract_spatial_candidates

	def verify(path: Path, expected: str) -> None:
		require(path.is_file() and sha256(path) == expected, f"missing or changed external evidence: {path}")

	if text := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		root = Path(text) / VPX_RELATIVE
		for folder, table in TABLES.items():
			verify(root / folder / table["file"], table["sha256"])
			verify(root / folder / "extracted/script.vbs", table["script"])
			verify(root / folder / "spatial-candidates.json", table["candidates"])
			require(check_manifest(root / folder / "extracted", "countdwn") == table["manifest"], f"retained extraction manifest drift: {folder}")
		verify(root / "libraries/gts1.vbs", LIBRARY_SHA256)
		verify(root / "libraries/core.vbs", CORE_LIBRARY_SHA256)
		verify(Path(text) / ARTWORK[0], ARTWORK[1])
		require(list(struct.unpack(">II", (Path(text) / ARTWORK[0]).read_bytes()[16:24])) == ARTWORK[2], "size of the playfield picture")
		main = TABLES["archive-2020"]
		points = extract_spatial_candidates(root / "archive-2020/extracted", root / "archive-2020" / main["file"], "vpxtool git:v0.33.3")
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
	require(not (root / PARTIAL_PATH).exists(), "a stale partial Count-Down record exists beside the author-ready one")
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
	print("Count-Down curation is deterministic")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

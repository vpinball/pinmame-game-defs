"""Deterministic, fail-closed curation of Gottlieb's The Amazing Spider-Man (1980, System 80 with the sound-only board).

Wiring comes from the transcribed factory manual, whose own sheets are checked against each other, runtime behaviour
from the pinned harness runs, and geometry from photographs of several playfields and undersides. Every placement is
measured on one picture and has to agree with another.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from typing import Any

import playfield_register
from curate_count_down import not_applicable, provenance, require, sha256
from curate_genie import number, wire
from curate_joker_poker import aliases
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.the-amazing-spider-man.1980"
SLUG = "gottlieb/the-amazing-spider-man-1980"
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
RUNS_PATH = SEEDS / f"{SLUG}-runs.json"
KNOWLEDGE_PATH = Path(f"knowledge/{SLUG}.md")
REPORT_PATH = Path(f"reports/spatial/{SLUG}.json")
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
RUNTIME_PATH = Path("evidence/runtime/gts80/the-amazing-spider-man-1980.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
SCHEMATICS, CONNECTORS, PLAYBOARD = (EXCERPTS / f"manual-{name}.md" for name in ("schematics", "connectors", "playboard"))

VPX_RELATIVE = Path("gottlieb/the-amazing-spider-man-1980")
EVIDENCE_NAME = "the-amazing-spider-man"
TABLE_FILE = "Amazing Spider-Man (Gottlieb 1980) Sound MOD v1.1.vpx"
TABLE_SHA256 = "a91a0ad625aa3a4c6a8179397967861c0980c7c2e8bb12550394fef59723e134"
SCRIPT_SHA256 = "12d853ec7471f194d12ecbcad1d11419a3c2620b96925cf11289898b9927babb"
PICTURE_SHA256 = "ca0b9cf52c342c27590bb9d7ff70487214c37c49683f0e8d7c80511c81c6da77"
CANDIDATES_SHA256 = "60d0c645789d5a75ce8aecad2fca095926edff5e49137e43048bfa7c914e5859"
MANIFEST_SHA256 = "904736aa9f37834f19681be6d8de6a7412a7f1f56f04b4f69f8bb83d52715d5f"
EXTRACTED_FILES, EXTRACTED_BYTES = 729, 163736461
# The unreviewed record this one replaces.
PARTIAL_SHA256 = "0ef61c927287895d231d1b0baeea29901ac82fd010f337ccf1eb4e38e5cb0685"
LIBRARY_SHA256 = "b5df74099fea0e06bfa1494ab8f04a0e63e282262a1a530e9781864ad490d133"
CORE_LIBRARY_SHA256 = "17f84a29128a1f1ce24651842ee3a0abbf353c08ad5d77b031c3dd106dba33b2"
KEYS_LIBRARY_SHA256 = "0535b5172a5eb173e9c90609162e8b908f7b1ecde5251e458b2004eb7da3b978"
CORPUS_FILE = "Amazing Spider-Man (Gottlieb 1980) gtxjoe-xenonph MOD v1.0.vbs"
CORPUS_SCRIPT_SHA256 = "2914315d42353e8faf335d6a672cc8a83e81bde51df677b3feea98b5ae9601db"
SECOND_CORPUS_FILE = "Amazing Spider-man (Gottlieb 1980).vbs"
SECOND_CORPUS_SCRIPT_SHA256 = "9a20ebe5943da33a8398fa5342a4941285e8e505909186f91bc2287a3d113df9"
MANUAL_FOLDER = "scribd-442605106"
MANUAL_PAGES_SHA256 = "0b07a1577423d02f5051f1c921271f3fabde7040c871ac6311d4043f904d34d7"
WIDTH, HEIGHT = 952.0, 1974.0
# Retained pages and photographs under review-artifacts/<machine>/.
RETAINED = {
	"photos/ipdb-2285-page.json": "4b20b2ac9fc2e01bebaca2fcd3bbafe37eb5b94ef8a61621576e2dabc55bfe8e",
	"photos/ipdb-image-10.jpg": "2dcf7df4e2eb886f2e910b258a93f84d117273af011beaebcb1ea3d63d64b921",
	"photos/ipdb-image-24.jpg": "d240cd68eab36fe312c78a79df11b3456d94f2aa9e77c87b30a1949e9fe278de",
	"photos/ipdb-image-29.jpg": "2ebb776b89bc95c3b67c17af6c7b677806af88b842424d165e378173e8abfd93",
	"photos/ipdb-image-30.jpg": "f3c5b5bb77dd9f69e6d01ba8d0e5377518942d09aab66c66f9e00e232b4929ff",
	"photos/ipdb-image-31.jpg": "d5c3a730ca8e33bd0f294f7e4a2d17cc8cad493547df6c3ee8261e6afb303757",
	"photos/ipdb-image-32.jpg": "01399e5fd0e7f5be853cf777f90121eb8bc8df38fbc33c7bfa85b28aec7fd74d",
	"pinside/123-amazing-spider-man-playfield-restoration-p1.jpg": "c95378a97fb8844cf557ef4ee3136728e6a42ae002b03a3cecf7daf1b171bdc2",
	"pinside/124-amazing-spider-man-playfield-restoration-p1.jpg": "4e402f0ce9664af7f46287dea728e5b5a612591ed0746a9e9b130e63c82d98e2",
	"pinside/227-gtb-spiderman-resto-lets-get-this-game-s-p117.jpg": "3bce2fddc17f206c057da3569527a7ba2179895fabd88cf6d50ada11ce56c060",
	"pinside/258-gtb-spiderman-resto-lets-get-this-game-s-p139.jpg": "b836bda573929740d90f7f6d0d32adc102c6c2c5ec217dfc93bfd1c75b1d737a",
	"pinside/282-gtb-spiderman-resto-lets-get-this-game-s-p161.jpg": "7d0180478e9a98381d62699f56ae6f69b1866b9e5a6219d59b80efa00e7f02d6",
	"pinside/468-amazing-spider-man-inconsistent-switches-p29.jpg": "3f14355320511a998fa48d7ff84b5ad9035480bacec6728d9d7573fd7a597cd3",
}
RETAINED_MANIFESTS = {
	"photos": "341b2411e790fbb5aeb2146c612d286ae30d08b6e18dc2b89b1957f83c608c8e",
	"pinside": "10b6dd645e3476f3fad7499c43f0a74d3f58e4ab11fba2f895fd5ee2502bc4a2",
	"web": "150b6e45ea83d008e2cba0875885a26a5d8ee81d6e997d9c813c4901b80d818f",
}

CORE, COMMON, GAME, SOUND_CORE = "pinmame.source.gts80", "pinmame.source.core", "pinmame.source.spider-man", "pinmame.source.gts80-sound"
CATALOG, PROFILE = "pinmame.catalog.4ec52ff0ac13", "controller-profile.pinmame-gts80"
MANUAL = "manual.spider-man"
CORPUS, SECOND_CORPUS, SCRIPT, TABLE = "vpx-script.spider-man-corpus", "vpx-script.spider-man-second-corpus", "vpx-script.spider-man", "vpx-table.spider-man"
LIBRARY, CORE_LIBRARY = "vpm-library.sys80", "vpm-library.core"
RUNTIME = "runtime.spider-man.service-tests-and-gameplay"
IPDB, CARD, SECOND_CARD = "ipdb.2285", "photo.spider-man.card-replay", "photo.spider-man.card-extra-ball"
GLASS, PANEL, CABINET = "photo.spider-man.backglass", "photo.spider-man.lamp-panel", "photo.spider-man.cabinet-front"
REAR, FRONT, RESTORED, RESTORED_BANKS = "photo.spider-man.bare-board-rear", "photo.spider-man.bare-board-front", "photo.spider-man.second-bare-board", "photo.spider-man.second-board-banks"
UNDERSIDE, SECOND_UNDERSIDE, TILT_RELAY = "photo.spider-man.underside", "photo.spider-man.second-underside", "photo.spider-man.tilt-relay"
PAGES = {"picture": TABLE, "rear": REAR, "front": FRONT, "restored": RESTORED, "restored-2": RESTORED_BANKS, "underside": UNDERSIDE, "underside-2": SECOND_UNDERSIDE}
SWITCH, DIP, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.input.dip", "pinmame.output.solenoid", "pinmame.output.lamp"
GI_CHANNEL, ILLUMINATION = "pinmame.output.gi", "physical.output.gi"

# How far the table's own object may stand from the same part as measured. Standup targets are placed at their openings and contacts at
# their holes, which the table sets off a little.
TABLE_LIMIT, OFFSET_LIMIT = 0.01, 0.025

_BACK = " Closes when the target drops and stays closed until the reset coil has raised it."
_RIGHT = "{} of the five targets of the right bank, counted from the rear. 3,000 points with three balls a game and 500 with five, and 1,000 bonus. With its spot lit (lamp {}) it scores 10,000 points and raises the multiplier instead."
_LEFT = "{} of the three targets of the left bank, counted from the left. 3,000 points with three balls a game and 500 with five, and 1,000 bonus."
_HOLE = "Closed while the ball lies in the {} of the three holes at the upper left. 5,000 points while lamp {} is lit, then 500, and 1,000 bonus. Solenoid {} kicks the ball out, also during a tilt, when nothing scores."
# address: (id, label, places, notes)
PLAYFIELD_SWITCHES: dict[int, tuple[str, str, list[str], str]] = {
	**{10 * index: (f"switch.right-drop-{index + 1}", f"Right Drop Target {index + 1}", [f"right drop target {index + 1}"],
		_RIGHT.format(name, 15 + index) + (" While lamp 26 is lit this target gives the extra ball." if index == 2 else "") + _BACK) for index, name in enumerate(("First", "Second", "Third", "Fourth", "Fifth"))},
	**{10 * index + 1: (f"switch.left-drop-{index + 1}", f"Left Drop Target {index + 1}", [f"left drop target {index + 1}"], _LEFT.format(name) + _BACK) for index, name in enumerate(("First", "Second", "Third"))},
	2: ("switch.hole-1", "Hole 1", ["hole 1"], _HOLE.format("left", 12, 2) + " Shares its solenoid with hole 3."),
	12: ("switch.hole-2", "Hole 2", ["hole 2"], _HOLE.format("middle", 13, 1) + " While lamp 44 is lit it also counts out the bonus times the multiplier, and the bonus starts again at 1,000."),
	22: ("switch.hole-3", "Hole 3", ["hole 3"], _HOLE.format("right", 14, 2) + " Shares its solenoid with hole 1."),
	31: ("switch.a-rollovers", "A Rollovers (Two in Parallel)", ["lane A rear", "lane A side"], "Wire rollovers in the left one of the two lanes at the upper right (1) and in the lane at the right side (2). 5,000 points while lamp 49 is lit, which puts it out; then 500. Bonus only while lamp 25 is lit: 5,000 with three balls a game, 3,000 with five."),
	32: ("switch.ten-point-contacts", "10-Point Contacts (Four in Parallel)", [f"10-point contact {index}" for index in range(1, 5)], "Four leaf contacts behind rubber: in the upper left corner (1), at the upper left side (2), and on each side of the plastic behind the left bank (3, 4). 10 points."),
	41: ("switch.b-rollovers", "B Rollovers (Two in Parallel)", ["lane B rear", "lane B side"], "Wire rollovers in the right one of the two lanes at the upper right (1) and in the lane at the left side (2). 5,000 points while lamp 50 is lit, which puts it out; then 500. Bonus only while lamp 25 is lit: 5,000 with three balls a game, 3,000 with five."),
	42: ("switch.fifty-point-contacts-and-kicking-rubbers", "50-Point Contacts and Kicking Rubbers (Eight in Parallel)", ["50-point contact 1", "50-point contact 2", "50-point contact 3", "50-point contact 4", "left bank contact", "right bank contact", "left kicking rubber arm", "right kicking rubber arm"],
		"50 points. Six leaf contacts behind rubber: left (1) and right (2) at the top, behind the right bank's plastic (3), at the right side (4), and behind the left (5) and the right (6) drop target bank. The other two (7, 8) are at the left and the right kicking rubber and closed by the kicker's arm. They only score; other contacts fire the coils. The list of printed page 6 counts \"50 Point Contacts (6)\" and \"Kicking Rubber (2)\", the switch matrix sheet \"50 POINT CONTACTS (8)\"."),
	50: ("switch.rollover-button", "Rollover Button", ["rollover button"], "Star-shaped button before the two lanes at the upper right. 1,000 points while lamp 51 is lit. That puts lamp 51 out and lights the pop bumpers (lamp 47) for the rest of the game; from then on it scores 100."),
	51: ("switch.right-return-and-left-outside-rollovers", "Right Return and Left Outside Rollovers (Two in Parallel)", ["left outside lane", "right return lane"], "Wire rollovers in the left outside lane (1) and in the right return lane (2). 5,000 points and the next multiplier while lamp 45 is lit, every time; else 500. Always 1,000 bonus."),
	60: ("switch.spinning-target", "Spinning Target", ["spinning target wire hole"], "One closure per turn. 100 points; 1,000 points and 1,000 bonus while lamp 28 is lit. A wire goes from the target's axle through a hole beside the lane down to the leaf switch. Placed at that hole; the target itself hangs to the left of it, over the lane at the left side."),
	61: ("switch.left-return-and-right-outside-rollovers", "Left Return and Right Outside Rollovers (Two in Parallel)", ["left return lane", "right outside lane"], "Wire rollovers in the left return lane (1) and in the right outside lane (2). 5,000 points and the next multiplier while lamp 46 is lit, every time; else 500. Always 1,000 bonus."),
	67: ("switch.outhole", "Outhole", ["outhole kicker slot"], "Closed while the ball waits in the outhole. It ends the ball in play, and its opening tells the ROM that the next ball is out. Placed at the slot of the kicker's arm, beside which the switch hangs."),
	70: ("switch.top-target", "Top Target", ["top target opening"], "Standup target in the middle at the top. 500 points and no bonus. The first hit of a ball lights the multi-bonus (lamp 25), the second the left bank's multiplier (24), the third the special (23); later hits only score. Placed at its opening in the playfield."),
	71: ("switch.side-target", "Side Target", ["side target opening"], "Standup target in the lane at the left side. 500 points, or 5,000 while lamp 23 is lit, which then gives the special; always 1,000 bonus. Placed at its opening in the playfield."),
	72: ("switch.pop-bumpers", "Pop Bumpers (Two in Parallel)", ["left pop bumper", "right pop bumper"], "Scoring contacts of the left (1) and the right (2) bumper. 100 points, 1,000 while they are lit (lamp 47). Each hit moves the lit spots of the right bank on by one target. The bumpers' coils are fired by their own driver boards from other contacts, not by the CPU."),
}
# address: (id, label, role, type, location, notes)
CABINET_SWITCHES: dict[int, tuple[str, str, str, str, str, str]] = {
	7: ("switch.play-test-button", "Play/Test Button", "service.self-test", "button", "front door", "Steps through the bookkeeping totals. The replay button, pressed in step 00, goes on to the self test."),
	17: ("switch.left-coin-switch", "Left Coin Switch", "cabinet.coin-1", "other", "front door", "Credits by the option switches S1 to S4."),
	27: ("switch.right-coin-switch", "Right Coin Switch", "cabinet.coin-2", "other", "front door", "Credits by the option switches S5 to S8, or by S1 to S4 with S14 on."),
	37: ("switch.center-coin-switch", "Center Coin Switch", "cabinet.coin-3", "other", "front door", "Credits by the option switches S9 to S12. S13 on adds nine credits."),
	47: ("switch.replay-button", "Replay Button", "cabinet.start", "button", "front door", "Starts a game and adds players during the first ball. In bookkeeping it resets a total."),
	57: ("switch.tilt", "Tilt", "cabinet.tilt", "tilt", "cabinet, left side near the front door, and under the playfield", "Two normally open contacts in parallel: a plumb bob in the cabinet, and a leaf switch with a free weighted blade under the playfield, where the placement is. Option S29 decides whether a tilt costs the ball or the game."),
}
FLIPPER_BUTTONS = {
	112: ("switch.right-flipper-button", "Right Flipper Button", "cabinet.flipper.right.button", "cabinet right side", "044", "45 and 46"),
	114: ("switch.left-flipper-button", "Left Flipper Button", "cabinet.flipper.left.button", "cabinet left side", "055", "47 and 48"),
}

_KEPT = " It stays as it is from ball to ball."
_SPOT = "Spot before the {} target of the right bank. One of the five spots is lit at the start of a game, and each completed 1-2-3 adds one. Each pop bumper hit moves the lit spots on by one target. A target with its spot lit scores 10,000 points and raises the multiplier." + _KEPT
# address: (id, label, places, notes)
LAMPS: dict[int, tuple[str, str, list[str], str]] = {
	12: ("lamp.hole-1", "Hole 1", ["insert L12"], "Lit until hole 1 has been made. All three hole lamps come on again when the set 1-2-3 is complete, in any order." + _KEPT),
	13: ("lamp.hole-2", "Hole 2", ["insert L13"], "Lit until hole 2 has been made." + _KEPT),
	14: ("lamp.hole-3", "Hole 3", ["insert L14"], "Lit until hole 3 has been made." + _KEPT),
	**{15 + index: (f"lamp.right-drop-{index + 1}-spot", f"Right Drop Target {index + 1} Spot", [f"insert L{15 + index}"], _SPOT.format(name)) for index, name in enumerate(("first", "second", "third", "fourth", "fifth"))},
	20: ("lamp.top-target-multi-bonus", "Top Target Lights Multi-Bonus", ["insert L20"], "First of three inserts before the top target, lit at the start of a ball. Shows what the next hit of the target lights."),
	21: ("lamp.top-target-advance-multiplier", "Top Target Lights Advance Multiplier", ["insert L21"], "Second of the three inserts before the top target."),
	22: ("lamp.top-target-special", "Top Target Lights Special", ["insert L22"], "Third of the three inserts before the top target. The third hit puts it out."),
	23: ("lamp.special", "Special When Lit", ["insert L23"], "For the side target. Lit by the third hit of the top target. Goes out when the special is made or the ball is over."),
	24: ("lamp.advance-multiplier", "Advance Multiplier When Lit", ["insert L24"], "Before the left bank. Lit by the second hit of the top target. Completing the left bank then raises the multiplier."),
	25: ("lamp.multi-bonus", "Multi-Bonus When Lit", ["insert L25 left", "insert L25 rear", "insert L25 right"], "Three inserts on one output: in the lane at the left side (1), before the two lanes at the upper right (2), and in the lane at the right side (3). Lit by the first hit of the top target. The A and B rollovers then add to the bonus. Goes out when the bonus is at its highest or the ball is over."),
	26: ("lamp.right-extra-ball", "Right Extra Ball When Lit", ["insert L26"], "Before the third target of the right bank. Lit while A and B have been made and that target's spot (lamp 17) is lit, unless this ball has given its extra ball."),
	27: ("lamp.left-extra-ball", "Left Extra Ball When Lit", ["insert L27"], "Before the left bank. Lit when the right bank has been completed, unless this ball has given its extra ball. Completing the left bank then gives it. With five balls a game it goes off and on with each pop bumper hit."),
	28: ("lamp.spinning-target", "Spinning Target 1,000 When Lit", ["insert L28"], "Lit when the right bank has been completed, until the ball is over."),
	29: ("lamp.multiplier-2x", "2X Bonus", ["insert L29"], "The multiplier goes up one step at a time and starts at 1X with each ball."),
	30: ("lamp.multiplier-3x", "3X Bonus", ["insert L30"], "Third step of the multiplier."),
	31: ("lamp.multiplier-4x", "4X Bonus", ["insert L31"], "Fourth step of the multiplier."),
	32: ("lamp.multiplier-5x", "5X Bonus", ["insert L32"], "The highest multiplier."),
	**{32 + step: (f"lamp.bonus-{step}000", f"{step},000 Bonus", [f"insert L{32 + step}"], "Insert of the bonus ring." + (" Every ball starts with this one lit." if step == 1 else " One of 33 to 41 shows the thousands; 42 or 43 is added to it.")) for step in range(1, 10)},
	42: ("lamp.bonus-10000", "10,000 Bonus", ["insert L42"], "With one of 33 to 41 it shows a bonus up to 19,000."),
	43: ("lamp.bonus-20000", "20,000 Bonus", ["insert L43"], "With one of 33 to 41 it shows a bonus up to 29,000, the most there is with three balls a game. With five balls the bonus stops at 20,000. Reaching 20,000 also lights lamp 44."),
	44: ("lamp.score-bonus", "Hole 2 Scores Bonus When Lit", ["insert L44"], "Lit by completing 1-2-3 or by a bonus of 20,000. Hole 2 then counts out the bonus times the multiplier and puts it out. If hole 2 is the one that completes the set, it does so at once."),
	45: ("lamp.right-return-and-left-outside-rollovers", "Right Return and Left Outside Rollovers When Lit", ["insert L45 outside", "insert L45 return"], "Two inserts on one output, at the left outside lane (1) and at the right return lane (2). Lit by the first A rollover of a ball until the ball is over."),
	46: ("lamp.left-return-and-right-outside-rollovers", "Left Return and Right Outside Rollovers When Lit", ["insert L46 return", "insert L46 outside"], "Two inserts on one output, at the left return lane (1) and at the right outside lane (2). Lit by the first B rollover of a ball until the ball is over."),
	47: ("lamp.pop-bumpers", "Pop Bumpers 1,000 When Lit", ["left pop bumper", "right pop bumper"], "One lamp in each bumper, left (1) and right (2). Lit by the rollover button. It stays lit on the following balls until the game is over."),
	49: ("lamp.a-rollovers", "A Rollovers When Lit", ["insert L49 rear", "insert L49 side"], "Two inserts on one output, at the lane at the upper right (1) and at the one at the right side (2). Lit at the start of a ball."),
	50: ("lamp.b-rollovers", "B Rollovers When Lit", ["insert L50 rear", "insert L50 side"], "Two inserts on one output, at the lane at the upper right (1) and at the one at the left side (2). Lit at the start of a ball."),
	51: ("lamp.rollover-button", "Rollover Button When Lit", ["rollover button"], "Under the rollover button. Lit until the button is hit for the first time, which lights the pop bumpers instead (lamp 47)."),
}
# address: (id, label, name on the driver schematic, connection, notes)
BACKGLASS_LAMPS = {
	**{4 + index: (f"lamp.player-{index + 1}", f"Player {index + 1} Up", f"L{4 + index} player {index + 1}", f"Lit while player {index + 1} is up.") for index in range(4)},
	10: ("lamp.high-game-to-date", "High Game to Date", "L10 H.G.T.D.", "Lit between games for about a second at a time, whenever the displays show the high game to date. With the option switches S23 and S24 off it never lights. No such legend can be made out on the photograph of the backglass."),
	11: ("lamp.game-over", "Game Over", "L11 GAME OVER", "Flashes about twice a second between games. The legend GAME OVER stands at the left side of the backglass."),
}
_RESET = " Also fires whenever a ball is served. One coil works a plate that lifts all targets of the bank. Placed at the middle target; the coil itself hangs at the {} end of the plate."
# address: (id, label, places, fitted, notes)
SOLENOIDS: dict[int, tuple[str, str, list[str], str]] = {
	1: ("coil.hole-2", "Hole 2 Kicker", ["hole 2"], "Kicks the ball out of the middle hole. Pulsed again about every 0.8 seconds while the hole's switch stays closed."),
	2: ("coil.holes-1-and-3", "Hole 1 and Hole 3 Kickers", ["hole 1", "hole 3"], "Two coils in parallel on one output, for the left (1) and the right (2) hole. Both fire whichever hole has the ball."),
	3: ("coil.left-coin-counter", "Left Coin Chute Counter", [], "Pulsed once for a coin in the left chute, and for the right chute too with S14 on."),
	4: ("coil.right-coin-counter", "Right Coin Chute Counter", [], "Pulsed once for a coin in the right chute while S14 is off. In games for Germany this is the center chute's counter."),
	5: ("coil.left-bank-reset", "Left Drop Target Bank Reset", ["left drop target 2"], "Raises the three targets of the left bank when they are all down, and when the right bank is completed." + _RESET.format("right")),
	6: ("coil.right-bank-reset", "Right Drop Target Bank Reset", ["right drop target 3"], "Raises the five targets of the right bank when they are all down. The ROM fires solenoid 5 just before it." + _RESET.format("rear")),
	7: ("coil.center-coin-counter", "Center Coin Chute Counter", [], "Pulsed once for a coin in the center chute. In games for Germany this is the right chute's counter."),
	8: ("coil.knocker", "Knocker", [], "Sounds for a replay."),
	9: ("coil.outhole", "Outhole Kicker", ["outhole kicker slot"], "Kicks the ball from the outhole into the shooter lane. Pulsed again about every two seconds until the outhole switch opens. Placed at the slot of its arm."),
}
VIRTUAL_SOLENOIDS = {
	10: ("virtual.game-on", "Game On", "Computed by PinMAME: on while lamp 0 (relay Q) is on and lamp 1 (relay T) is off, that is during a game without a tilt. There is no driver or load behind it. Use it to enable the flippers, the pop bumpers and the kicking rubbers."),
	11: ("virtual.tilt-relay-state", "Tilt Relay State", "PinMAME's copy of lamp 1 (relay T)."),
	45: ("virtual.right-flipper-power-synthetic", "Right Flippers (Synthetic, First Output)", "Made by PinMAME from the right flipper button (112) while solenoid 10 is on, together with 46. It stands for both right flippers and not for one coil or winding."),
	46: ("virtual.right-flipper-hold-synthetic", "Right Flippers (Synthetic, Second Output)", "Made by PinMAME from the right flipper button (112) while solenoid 10 is on, together with 45. The table scripts move both right flippers from it."),
	47: ("virtual.left-flipper-power-synthetic", "Left Flippers (Synthetic, First Output)", "Made by PinMAME from the left flipper button (114) while solenoid 10 is on, together with 48. It stands for both left flippers and not for one coil or winding."),
	48: ("virtual.left-flipper-hold-synthetic", "Left Flippers (Synthetic, Second Output)", "Made by PinMAME from the left flipper button (114) while solenoid 10 is on, together with 47. The table scripts move both left flippers from it."),
}
DISPLAYS = [*((f"player-{index + 1}-score", f"Player {index + 1} Score", start, 6) for index, start in enumerate((2, 9, 22, 29))), ("credits-tens", "Credits Tens", 40, 1), ("credits-units", "Credits Units", 41, 1),
	("ball-tens", "Ball in Play and Match Tens", 42, 1), ("ball-units", "Ball in Play and Match Units", 43, 1)]
ROUND_LIGHTS = 21
# The lamps of the playboard illumination: placement suffix -> measured part.
LIGHTS = {**{f"hole-{index}": f"light hole {index}" for index in range(1, ROUND_LIGHTS + 1)}, "top-target": "top target opening", "side-target": "side target opening", **{f"kicker-hole-{index}": f"hole {index}" for index in range(1, 4)}}
FLIPPERS = {"left": ["lower left flipper", "upper left flipper"], "right": ["lower right flipper", "upper right flipper"]}
# The table object that stands for a measured part, compared with it so that no number can change places.
TABLE_OBJECTS = {
	**{name: "l" + {"insert L25 left": "25b", "insert L25 rear": "25c", "insert L45 return": "45b", "insert L46 outside": "46b", "insert L49 side": "49b", "insert L50 side": "50b"}.get(name, name.split()[1][1:]) for entry in LAMPS.values() for name in entry[2] if name.startswith("insert ")},
	"insert L3": "l3", **{entry[2][0]: f"sw{address}" for address, entry in PLAYFIELD_SWITCHES.items() if "-drop-" in entry[0]},
	"lane A rear": "sw31", "lane A side": "sw31a", "lane B rear": "sw41", "lane B side": "sw41a", "left outside lane": "sw51", "right return lane": "sw51a", "left return lane": "sw61", "right outside lane": "sw61a",
	"rollover button": "sw50", "hole 1": "Sw2", "hole 2": "Sw12", "hole 3": "Sw22", "left pop bumper": "Bumper2", "right pop bumper": "Bumper1",
	"lower left flipper": "LeftFlipper", "upper left flipper": "LeftFlipper1", "lower right flipper": "RightFlipper", "upper right flipper": "RightFlipper1",
}
OFFSET_OBJECTS = {"top target opening": "sw70", "side target opening": "sw71", "10-point contact 1": "sw32a", "10-point contact 2": "sw32b", "10-point contact 3": "sw32c", "10-point contact 4": "sw32d",
	"50-point contact 1": "sw42a", "50-point contact 2": "sw42b", "right bank contact": "sw42c", "50-point contact 3": "sw42d", "50-point contact 4": "sw42e"}
# CPU board option switch: (label, meaning)
GAME_OPTIONS = {
	13: ("Center Chute Adds Nine Credits", "On: nine credits are added to the center coin chute's. Off: no effect."),
	14: ("Left and Right Chute Alike", "On: the right chute uses the left one's price and counter. Off: each has its own."),
	15: ("Maximum Credits, First Switch", "With S16: off off 8, off on 10, on off 15, on on 25."),
	16: ("Maximum Credits, Second Switch", "With S15: off off 8, off on 10, on off 15, on on 25."),
	17: ("Balls per Game", "On: 3 balls. Off: 5 balls. With 5 balls a drop target scores 500 instead of 3,000, a multi-bonus rollover adds 3,000 bonus instead of 5,000, the bonus stops at 20,000 instead of 29,000, and the left extra ball lamp goes off and on with the pop bumpers."),
	18: ("Match", "On: a match number at the end of a game, which can give a replay. Off: none."),
	19: ("Replay Limit", "On: one replay per player and game. Off: no limit."),
	20: ("Novelty Mode", "On: the special gives 50,000 points with five knocks, and so does the extra ball give 50,000 points; no awards for a high score, the high game or the match. Overrides S21. Off: normal."),
	21: ("Game Mode", "On: extra ball mode, in which the special gives an extra ball and the high game and the match give nothing. Off: replay mode."),
	22: ("Special Award", "On: the special gives an extra ball. Off: it gives a replay."),
	23: ("High Game to Date, First Switch", "With S24: off off not displayed and no award, off on displayed without award, on off two replays, on on three replays."),
	24: ("High Game to Date, Second Switch", "With S23: off off not displayed and no award, off on displayed without award, on off two replays, on on three replays."),
	25: ("Scoring Sounds", "On: sounds when a player scores. Off: none."),
	26: ("Replay Button Tune", "On: a tune when the replay button is pressed. Off: none."),
	27: ("Coin Switch Tune", "On: a tune for a coin. Off: none."),
	28: ("Credits Displayed", "On: the credits are shown. Off: the credit window stays dark."),
	29: ("Tilt Penalty", "On: a tilt costs the ball in play. Off: it costs the game."),
	30: ("Attract Features", "On: the playfield lamps run between games. Off: they stay dark, and only the high game and the game over lamp work."),
}


def device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, printed: str | None = None, **physical: Any) -> dict[str, Any]:
	names = [{"namespace": "pinmame.gi", "value": str(address)}] if group == GI_CHANNEL else aliases(group, address, printed)
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": names,
		"availability": availability, "physical": {**physical, "notes": notes}, "provenance": provenance(*refs)}


class Geometry:
	"""Everything measured once per build."""

	def __init__(self, root: Path) -> None:
		self.objects = {name: tuple(point) for name, point in load_json(root / OBJECTS_PATH)["objects"].items()}
		self.register = playfield_register.evaluate(load_json(root / REGISTER_PATH), {})
		self.rows = self.register["positions"]
		for name, row in self.rows.items():
			require(row["enclosed"] or "extrapolation" in row, f"{name} lies outside the controls of its photographs")
		self.table: dict[str, float] = {}
		for names, limit in ((TABLE_OBJECTS, TABLE_LIMIT), (OFFSET_OBJECTS, OFFSET_LIMIT)):
			for name, item in names.items():
				offset = playfield_register.distance((self.rows[name]["x"], self.rows[name]["y"]), self.objects[item])
				require(offset <= limit, f"{name}: the table's {item} stands {offset:.4f} away")
				self.table[name] = round(offset, 4)
		inserts = {name for name in self.rows if name.startswith("insert ")}
		named = {"insert L3"} | {name for entry in LAMPS.values() for name in entry[2] if name.startswith("insert ")}
		require(inserts == named, f"inserts without an output or outputs without an insert: {sorted(inserts ^ named)}")
		require({name for name in self.rows if name.startswith("light hole ")} == {f"light hole {index}" for index in range(1, ROUND_LIGHTS + 1)}, "round holes of the playboard illumination")

	def point(self, name: str) -> tuple[list[float], list[str]]:
		"""The published position of a part and the pictures it rests on."""
		row = self.rows[name]
		return [row["x"], row["y"]], [PAGES[row["page"]], *(PAGES[check["page"]] for check in row["checks"])]

	def text(self, *names: str) -> str:
		return ", ".join("x {} y {}".format(*self.point(name)[0]) for name in names)


def located(identifier: str, role: str, names: list[str], geometry: Geometry, *more: str) -> dict[str, Any]:
	placements = []
	for index, name in enumerate(names, 1):
		(x, y), refs = geometry.point(name)
		placements.append({"id": f"{identifier}.{role}" + (f"-{index}" if len(names) > 1 else ""), "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, *more)})
	return {"status": "validated", "placements": placements}


def tables(root: Path, heading: str, excerpt: Path) -> list[list[dict[str, str]]]:
	"""Each table of one section of a transcription, as a dictionary per row."""
	section = (root / excerpt).read_text(encoding="utf-8").split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
	found = []
	for block in re.findall(r"(?:^\|.*\n)+", section + "\n", re.M):
		rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in block.splitlines()]
		found.append([dict(zip(rows[0], row, strict=True)) for row in rows[2:]])
	return found


def connector(root: Path, name: str) -> dict[str, tuple[str, str]]:
	"""Pin -> (wire number, function) of one of the manual's connector lists."""
	(rows,) = tables(root, name, CONNECTORS)
	return {row["Pin"]: tuple(row["Wire and function"].split(" ", 1)) for row in rows if " " in row["Wire and function"]}


def switch_wiring(root: Path) -> dict[int, dict[str, Any]]:
	"""The switch matrix sheet, which has to agree with the connector lists and with the list beside the location drawing."""
	strobes, returns, cells = tables(root, "Switch matrix, C-19823", SCHEMATICS)
	board, door = connector(root, "A1-J6"), connector(root, "A1-J5")
	for rows, kind, first in ((strobes, "STR", 1), (returns, "RTN", 10)):
		for index, row in enumerate(rows):
			name = row["Strobe" if kind == "STR" else "Return"]
			require(name == str(index) and board[row["Pin"].removeprefix("A1J6-")] == (row["Wire"], f"{kind} {index}") and row["Pin"] == f"A1J6-{first + index}", f"{kind} {index}: sheet and connector list disagree")
	listed = {int(row["Number"]) for row in tables(root, "Switches on matrix", PLAYBOARD)[0]}
	sheet = {int(row["Switch"]): row for row in cells}
	fitted = {address for address, row in sheet.items() if row["Name"] != "[blank]"}
	require(listed == fitted == set(PLAYFIELD_SWITCHES) | {57}, f"fitted switches: {sorted(listed ^ fitted)}")
	result: dict[int, dict[str, Any]] = {}
	for address, row in sheet.items():
		strobe, line = strobes[address // 10], returns[address % 10]
		result[address] = {"printed": row["Name"], "own": None if row["Own wire"] == "[blank]" else row["Own wire"],
			"wiring": {"board": "A1 control board", "drive_connection": strobe["Pin"], "drive_wire": wire(strobe["Wire"]), "return_connection": line["Pin"], "return_wire": wire(line["Wire"])}}
	doors = {text: pin for pin, (_, text) in door.items()}
	front = {row["Part"]: row for row in tables(root, "Front door, cabinet and light box, C-19690", SCHEMATICS)[0]}
	for address, part in ((7, "PLAY/TEST SWITCH"), (17, "LEFT COIN SWITCH"), (27, "RIGHT COIN SWITCH"), (37, "CENTER COIN SWITCH"), (47, "REPLAY BUTTON")):
		strobe = address // 10
		require(front[part]["Connection"] == f"strobe {strobe}, return 7" and door[doors[f"STR {strobe}"]][0] == strobes[strobe]["Wire"], f"{part}: strobe {strobe}")
		result[address] = {"printed": part, "own": front[part]["Wires"].split(",")[0], "wiring": {"board": "A1 control board", "drive_connection": f"A1J5-{doors[f'STR {strobe}']}", "drive_wire": wire(strobes[strobe]["Wire"]), "return_connection": f"A1J5-{doors['RTN 7']}", "return_wire": wire(returns[7]["Wire"])}}
	return result


def output_wiring(root: Path) -> dict[str, dict[str, Any]]:
	"""Driver wiring by output, L0-L51 and Sol 1-9.

	The driver board schematic gives transistor and pin. The connector lists, the playboard sheets and the light box sheet have to agree.
	"""
	driver = {row["Load"]: row for row in tables(root, "Driver board, PB03-D111", SCHEMATICS)[0]}
	lists = {f"{name}-{pin}": entry for name in ("J2", "J3", "J4", "J5", "J6") for pin, entry in connector(root, f"A3-{name}").items()}
	lamps = {row["Lamp"]: row for row in tables(root, "Playboard illumination, C-19825", SCHEMATICS)[0]}
	coils, hard_wired = tables(root, "Playboard solenoids, C-19824", SCHEMATICS)[:2]
	require(len(hard_wired) == 4, "coils without a driver")
	named = {int(row["Number"]): row["Lamp function"] for row in tables(root, "CPU controlled lamps", PLAYBOARD)[0]}
	require(set(named) == set(range(52)) - {8, 9, 48}, "listed lamps")

	def transistor(text: str) -> str:
		numbers = [int(part[1:]) for part in text.split("/")]
		kinds = ["2N6043" if item in (53, 59, 60) else "2N3055" if item in (58, 62, 64) else "MPS-A13" if 5 <= item <= 12 or 33 <= item <= 44 else "MPS-U45" for item in numbers]
		return " and ".join(f"Q{item} ({kind})" for item, kind in zip(numbers, kinds))

	result: dict[str, dict[str, Any]] = {}
	for load, row in driver.items():
		code = re.match(r"(L|Sol )\d+", load).group()
		pin = row["Pin"].split(" and ")[0]
		colour, _ = lists.get(pin, (None, None))
		entry: dict[str, Any] = {"printed": load, "pin": f"A3{pin}", "wiring": {"board": "A3 driver board", "driver_transistor": transistor(row["Transistor"]), "control_connection": " and ".join(f"A3{item}" for item in row["Pin"].split(" and "))}}
		if colour:
			entry["wiring"]["control_wire"] = wire(colour)
		result[code] = entry
	require(len(result) == 61, f"driver board: {len(result)} outputs")
	require({f"L{address}" for address in LAMPS} | {"L3", "L48"} == set(lamps), "lamps of the playboard illumination sheet")
	for code, row in lamps.items():
		require(row["Pin"] == result[code]["pin"] and wire(row["Wire"]) == result[code]["wiring"]["control_wire"], f"{code}: sheet, driver board and connector list disagree")
		result[code]["printed"] = row["Name"]
	for row in coils:
		code = f"Sol {row['Solenoid']}" if row["Solenoid"] != "[blank]" else {"GAME OVER RELAY (Q)": "L0", "TILT RELAY (T)": "L1"}[row["Name"]]
		require(row["Driven from"] == result[code]["pin"] and wire(row["Wire"]) == result[code]["wiring"]["control_wire"], f"{code}: sheet, driver board and connector list disagree")
		result[code] |= {"printed": row["Name"], "part": row["Coil"].split(" ")[0]}
		result[code]["wiring"] |= {"power_connection": "A7J5-6", "power_wire": wire("222") + (", behind the fuse " + wire(row["Supply"][:3]) if "fuse" in row["Supply"] else ""), "nominal_voltage_v": 24, "voltage_type": "dc"}
	box = {row["Connection"]: row for row in tables(root, "Front door, cabinet and light box, C-19690", SCHEMATICS)[0]}
	require(box["A3J2-8"]["Part"] == "L10 GAME OVER" and box["A3J2-7"]["Part"] == "L11 HIGH GAME TO DATE" and box["A3J2-8"]["Wires"] == lists["J2-8"][0] and box["A3J2-7"]["Wires"] == lists["J2-7"][0], "crossed lamp numbers of the light box sheet")
	require(box["A3J5-8"]["Wires"] == "222, " + lists["J5-8"][0] and box["A7J2-6"]["Wires"] == "222, " + lists["J5-2"][0], "knocker and coin lockout wires")
	for code, part in (("Sol 8", "A-5195"), ("L2", "A-16890")):
		result[code]["part"] = part
		result[code]["wiring"] |= {"power_connection": "A7J2-5" if code == "L2" else "bottom board", "power_wire": wire("222"), "nominal_voltage_v": 24, "voltage_type": "dc"}
	for code in ("Sol 3", "Sol 4", "Sol 7"):
		result[code]["wiring"] |= {"power_wire": wire("200"), "nominal_voltage_v": 12, "voltage_type": "dc"}
	for code in result:
		if code.startswith("L") and code not in ("L0", "L1", "L2", "L8", "L9"):
			light_box = int(code[1:]) < 12 and code != "L3"
			result[code]["wiring"] |= {"power_connection": "A7J3-9" if light_box else "A7J5-1", "power_wire": wire("255") + ("" if light_box or code == "L3" else ", behind the T relay " + wire("088")), "nominal_voltage_v": 6, "voltage_type": "dc"}
	return result


def build_inputs(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
	sheet = switch_wiring(root)
	inputs = []

	def finish(entry: dict[str, Any], spatial: dict[str, Any]) -> None:
		address = entry["binding"]["device"]
		if address in sheet:
			entry["wiring"] = sheet[address]["wiring"]
			if sheet[address]["own"]:
				entry["physical"]["notes"] += f" The switch's own wire is {wire(sheet[address]['own'])}."
		entry["spatial"] = spatial
		inputs.append(entry)

	for address in [*range(-8, 0), *(10 * strobe + line for strobe in range(8) for line in range(8)), *range(111, 119)]:
		printed = f"{address:02}" if address in sheet else None
		if address in PLAYFIELD_SWITCHES:
			identifier, label, names, notes = PLAYFIELD_SWITCHES[address]
			entry = device(identifier, label, "switch", SWITCH, address, "used", (MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, CORE, *((UNDERSIDE, SECOND_UNDERSIDE) if address in (2, 12, 22, 32, 42, 60, 67, 72) else ())), notes, printed, **({"quantity": len(names)} if len(names) > 1 else {}))
			entry["normally_closed"] = False
			finish(entry, located(identifier, "sensor", names, geometry))
		elif address in CABINET_SWITCHES:
			identifier, label, role, kind, location, notes = CABINET_SWITCHES[address]
			entry = device(identifier, label, "switch", SWITCH, address, "used", (MANUAL, CORE, LIBRARY, RUNTIME, *((UNDERSIDE, SECOND_UNDERSIDE) if address == 57 else ())), notes, printed, location=location, switch_type=kind, quantity=2 if address == 57 else 1)
			entry["normally_closed"], entry["roles"] = False, [role]
			if address == 57:
				entry["physical"]["notes"] += f" The cabinet contact hangs on A1J5-7 and A1J5-1, wire {wire('555')}."
			finish(entry, located(identifier, "sensor", ["weighted tilt switch"], geometry) if address == 57 else not_applicable("cabinet_or_service", MANUAL, CORE))
		elif address in FLIPPER_BUTTONS:
			identifier, label, role, location, code, outputs = FLIPPER_BUTTONS[address]
			entry = device(identifier, label, "switch", SWITCH, address, "used", (MANUAL, CORE, COMMON, LIBRARY, RUNTIME), f"Feeds the two flipper coils of its side directly, wire {wire(code)}. The ROM cannot read it. PinMAME takes the button at this address and raises solenoids {outputs} from it while solenoid 10 is on.", location=location, switch_type="button", quantity=1)
			entry["normally_closed"], entry["roles"] = False, [role]
			finish(entry, not_applicable("cabinet_or_service", MANUAL, CORE))
		elif address == -1:
			entry = device("switch.slam", "Slam Switches", "switch", SWITCH, address, "used", (MANUAL, CORE, LIBRARY, RUNTIME), "Two normally closed contacts in series to ground: the anti-cheat switch on the front door and the ball roll switch in the cabinet. Opening one ends the game for all players. PinMAME publishes 1 when the line is open, so hold -1 at 0 at rest and do not invert it again. The manual says the switch matrix is dead for three seconds afterwards.", location="front door and cabinet", switch_type="tilt", quantity=2)
			entry |= {"normally_closed": True, "initial_active": False, "roles": ["cabinet.slam-tilt"]}
			entry["wiring"] = {"board": "A1 control board", "return_connection": "A1J5-10", "return_wire": wire("700"), "return_component": "direct input, held to ground"}
			finish(entry, not_applicable("cabinet_or_service", MANUAL, CORE))
		elif address == -4:
			entry = device("switch.sound-board-test", "Sound Board Test Button", "switch", SWITCH, address, "used", (MANUAL, CORE, SOUND_CORE), "Push button S3 on the sound board. It plays a short tune if the board's switches S1 and S2 stand opposite. The game ROM does not see it. Not tried in a run.", location="sound board, backbox", switch_type="button", quantity=1)
			entry["normally_closed"], entry["roles"] = False, ["service.sound-test"]
			finish(entry, not_applicable("cabinet_or_service", MANUAL, CORE))
		else:
			if address in sheet:
				identifier, label, kind, refs, notes = f"switch.unused-{address:02}", f"Unfitted Matrix Position {address:02}", "switch", (MANUAL, RUNTIME, CORE), "The switch matrix sheet draws the position without a name or a wire number, and the list beside the location drawing does not have it. The ROM's switch test reports a closure written here."
			elif address == 77:
				identifier, label, kind, refs, notes = "switch.unused-77", "Unfitted Matrix Position 77", "virtual", (MANUAL, RUNTIME, CORE), "No sheet has a switch on strobe 7 and return 7. The ROM leaves its switch test when a closure is written here; a recreation must leave it open."
			elif address > 110:
				identifier, label, kind, refs, notes = f"virtual.switch-{address}", f"Unused Flipper-Column Position {address}", "virtual", (CORE, COMMON, LIBRARY), "Position of PinMAME's flipper column that this machine does not use. The ROM cannot read it." + (" The VPinMAME library names it for tables with separate upper-flipper solenoids; here one button a side works both flippers." if address in (113, 115) else "")
			else:
				identifier, label, kind, refs, notes = f"virtual.switch-minus-{-address}", f"Unused Direct Input {address}", "virtual", (CORE, PROFILE), "PinMAME's System 80 driver reads nothing here for this game."
			finish(device(identifier, label, kind, SWITCH, address, "unused", refs, notes, printed), not_applicable("unused" if kind == "switch" else "virtual", *refs))
	for address in range(1, 43):
		refs, used, location, printed = (MANUAL, CORE, RUNTIME), True, "control board, backbox", f"S{address}"
		identifier = f"dip.cpu-s{address}"
		if address <= 12:
			chute, place = ("Left", "Right", "Center")[(address - 1) // 4], (address - 1) % 4 + 1
			label, meaning = f"{chute} Coin Chute Price, Switch {place} of 4", f"One of the four switches that set the credits per coin of the {chute.lower()} chute; the knowledge note has the table." + (" In games for Germany S5 to S8 set the center and S9 to S12 the right chute." if address > 4 else "")
		elif address in GAME_OPTIONS:
			label, meaning = GAME_OPTIONS[address]
		elif address <= 32:
			label, meaning, used = "Not Used", "Fitted on the control board. The manual prints \"not used\".", False
		elif address <= 40:
			identifier, label, meaning, refs, used, location, printed = f"dip.sound-speech-{address - 32}", f"Sound and Speech Board Switch {address - 32} (Not Fitted)", "Belongs to the sound and speech board of later System 80 games. This game's board does not have it and PinMAME does not read it here.", (CORE, SOUND_CORE, MANUAL), False, "not fitted", None
		else:
			printed, refs, location = f"S{address - 40}", (MANUAL, CORE, SOUND_CORE, SCRIPT), "sound board, backbox"
			identifier = f"dip.sound-board-s{address - 40}"
			label, meaning = ("Sound or Tones", "Off: sounds. On: tones. Read by the sound board itself.") if address == 41 else ("Attract Mode Tune", "Off: no tune between games. On: a tune every six minutes. Read by the sound board itself.")
		entry = device(identifier, f"S{address} {label}" if address <= 32 else f"Sound Board S{address - 40} {label}" if address > 40 else label, "dip_switch", DIP, address, "used" if used else "unused", refs, meaning, printed, location=location, switch_type="dip")
		entry["spatial"] = not_applicable("dip_switch", *refs)
		inputs.append(entry)
	return inputs


def build_outputs(root: Path, geometry: Geometry) -> list[dict[str, Any]]:
	sheet = output_wiring(root)
	outputs = []

	def add(entry: dict[str, Any], code: str | None, spatial: dict[str, Any]) -> None:
		if code:
			entry["wiring"] = sheet[code]["wiring"]
			if part := sheet[code].get("part"):
				entry["physical"]["part_number"] = part
		entry["spatial"] = spatial
		outputs.append(entry)

	for address, (identifier, label, names, notes) in SOLENOIDS.items():
		code = f"Sol {address}"
		if names:
			more = (UNDERSIDE, SECOND_UNDERSIDE)
			entry = device(identifier, label, "coil", SOLENOID, address, "used", (MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, CORE, *more), notes, str(address), quantity=len(names))
			add(entry, code, located(identifier, "effect", names, geometry, *more))
		elif address == 8:
			entry = device(identifier, label, "coil", SOLENOID, address, "used", (MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, CORE), notes, str(address), location="cabinet", quantity=1)
			entry["roles"] = ["cabinet.knocker"]
			add(entry, code, not_applicable("cabinet_or_service", MANUAL))
		else:
			name = re.search(r", (.*)", sheet[code]["printed"]).group(1)
			entry = device(identifier, label, "coil", SOLENOID, address, "optional", (MANUAL, RUNTIME, CORE), notes + f" The counter is optional and left to the operator; the self test does not pulse this output. The driver board schematic calls it {name}.", str(address), location="cabinet", quantity=1)
			entry["roles"] = ["cabinet.coin-door"]
			add(entry, code, not_applicable("cabinet_or_service", MANUAL))
	for address, (identifier, label, notes) in VIRTUAL_SOLENOIDS.items():
		refs = (CORE, COMMON, RUNTIME, LIBRARY, *((SCRIPT, CORPUS, SECOND_CORPUS, CORE_LIBRARY) if address >= 45 else ()))
		add(device(identifier, label, "virtual", SOLENOID, address, "used", refs, notes), None, not_applicable("virtual", *refs))
	for address in range(64):
		code = f"L{address}"
		if address in (0, 1):
			identifier, label, notes = (("relay.game-over-q", "Game Over Relay (Q)", "Pulled in during a game. Its contacts pass the 24 V supply on to the flippers, the pop bumpers and the kicking rubbers, and light Ball in Play instead of the match legend."),
				("relay.tilt-t", "Tilt Relay (T)", "Pulls in on a tilt and pulses at power-up. Its contacts cut the supply of the flippers, the pop bumpers and the kicking rubbers, of all controlled playfield lamps except Shoot Again (3), and of the playboard illumination, and light the Tilt legend. The hole kickers, the bank resets and the outhole keep their supply. PinMAME does not darken the lamps: a recreation must do it while this lamp is on. With S29 on it lets go when the tilted ball reaches the outhole, just before the ball is kicked."))[address]
			entry = device(identifier, label, "relay", LAMP, address, "used", (MANUAL, RUNTIME, CORE, UNDERSIDE, *((TILT_RELAY,) if address else ())), notes, code, location="under the playfield, near the front right corner", quantity=1)
			entry["roles"] = ["internal.relay"]
			add(entry, code, not_applicable("internal_nonvisual", MANUAL, UNDERSIDE))
		elif address == 2:
			entry = device("coil.coin-lockout", "Coin Lockout Coil", "coil", LAMP, address, "used", (MANUAL, RUNTIME, CORE), "On while the game accepts coins. Off at the highest number of credits, and for a few seconds after a slam.", code, location="front door", quantity=1)
			entry["roles"] = ["cabinet.coin-lockout"]
			add(entry, code, not_applicable("cabinet_or_service", MANUAL))
		elif address == 3:
			refs = (MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, CORE, GLASS)
			add(device("lamp.shoot-again", "Shoot Again", "lamp", LAMP, address, "used", refs, "Two lamps on one output: one on the playfield between the front flippers, which is the one placed, and one behind the legend SHOOT AGAIN at the left side of the backglass. Flashes about twice a second from the award of an extra ball until some three seconds after that ball has been served. A tilt does not cut it.", code, quantity=2), code, located("lamp.shoot-again", "emitter", ["insert L3"], geometry))
		elif address in LAMPS:
			identifier, label, names, notes = LAMPS[address]
			add(device(identifier, label, "lamp", LAMP, address, "used", (MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, CORE), notes, code, quantity=len(names)), code, located(identifier, "emitter", names, geometry))
		elif address in BACKGLASS_LAMPS:
			identifier, label, printed, notes = BACKGLASS_LAMPS[address]
			require(sheet[code]["printed"] == printed, f"{code}: {sheet[code]['printed']}")
			if address in (10, 11):
				notes += f" The light box sheet prints L{21 - address} for it; the lamp list, the driver board schematic and the ROM have {address}, and all agree on the pin and the wire."
			entry = device(identifier, label, "lamp", LAMP, address, "used", (MANUAL, RUNTIME, CORE, GLASS), notes, code, location="backbox", quantity=1)
			entry["roles"] = ["cabinet.backglass"]
			add(entry, code, not_applicable("cabinet_or_service", MANUAL))
		elif address in (8, 9, 48):
			require("[blank]" in sheet[code]["printed"] or sheet[code]["printed"] == "NOT USED", f"{code} has a load")
			if address == 48:
				refs, notes = (MANUAL, RUNTIME, CORE), "The playboard illumination sheet prints NOT USED, and the lamp list leaves it out. It is the inverse of lamp 44, so it is on whenever that one is off. The retained table has a light for it on its apron; the machine has none."
			else:
				refs, notes = (MANUAL, RUNTIME, CORE), "The connector list marks the pin as spare and the driver board schematic gives it no name. The ROM raises it in its lamp test only."
			add(device(f"lamp.unused-{address}", f"Unused Lamp Output {address}", "lamp", LAMP, address, "unused", refs, notes, code), code, not_applicable("unused", *refs))
		elif address <= 60:
			refs = (CORE, PROFILE)
			add(device(f"virtual.solenoid-{address - 51}-lamp-mirror", f"Solenoid {address - 51} Mirror (Physical-Output Mode)", "virtual", LAMP, address, "optional", refs, f"PinMAME repeats solenoid {address - 51} here in its physical output mode, for games that hang flashers on a solenoid. This one has none. In the normal mode it stays 0."), None, not_applicable("virtual", *refs))
		else:
			refs = (CORE, PROFILE)
			add(device(f"virtual.unused-lamp-{address}", f"Unused Lamp Address {address}", "virtual", LAMP, address, "unused", refs, "PinMAME never sets this address."), None, not_applicable("virtual", *refs))
	return outputs + general_illumination(geometry)


def general_illumination(geometry: Geometry) -> list[dict[str, Any]]:
	"""The three lighting circuits without a driver."""
	source = {"board": "Bottom board transformer, uncontrolled", "nominal_voltage_v": 6.3, "voltage_type": "ac"}
	placements = []
	for suffix, name in LIGHTS.items():
		(x, y), refs = geometry.point(name)
		placements.append({"id": f"gi.playboard-illumination.{suffix}", "role": "emitter", "space": "playfield", "x": x, "y": y, "provenance": provenance(*refs, UNDERSIDE, MANUAL)})
	require(len(placements) == 26, "the sheet counts 23 lamps and 3 hole lights")
	playfield = device("gi.playboard-illumination", "Playboard Illumination and Hole Lights", "gi", GI_CHANNEL, 0, "used", (MANUAL, CORE, UNDERSIDE, SECOND_UNDERSIDE, REAR, FRONT, RESTORED),
		"On whenever the machine is on, except during a tilt: the current passes a normally closed contact of relay T (lamp 1). PinMAME publishes it as the reverse of lamp 1 in its physical output mode only; in the normal mode this address stays 0, so take the state from lamp 1. "
		f"The sheet counts PLAYBOARD ILLUMINATION (23) and HOLE LIGHT (3). The 23 are {ROUND_LIGHTS} in round holes of the board, one at the opening of the top target and one at that of the side target. The three hole lights stand beside the kickers of the three holes and are placed at the holes, which they light.", location="playfield", quantity=len(placements))
	playfield["wiring"] = {**source, "power_connection": "A7J5-11", "power_wire": wire("066") + ", behind the T relay " + wire("788"), "return_connection": "A7J5-12", "return_wire": wire("000")}
	playfield["spatial"] = {"status": "validated", "placements": placements}
	own = " It has no driver and no PinMAME address; the binding is this record's own."
	backbox = device("gi.light-box", "Name and Scene Lights", "gi", ILLUMINATION, 5, "used", (MANUAL, PANEL), "The lamps that light the backglass. On whenever the machine is on, a tilt included. The sheet gives no number; the photograph of the lamp panel shows some forty." + own, location="backbox")
	backbox["wiring"] = {**source, "power_connection": "A7J3-7", "power_wire": wire("077"), "return_connection": "A7J3-8", "return_wire": wire("000")}
	coins = device("gi.coin-chutes", "Coin Chute Lights", "gi", ILLUMINATION, 6, "used", (MANUAL,), "Three lamps behind the coin chutes. They branch off ahead of relay T, so a tilt leaves them on." + own, location="front door", quantity=3)
	coins["wiring"] = {**source, "power_connection": "A7J2-1", "power_wire": wire("066"), "return_connection": "A7J2-2", "return_wire": wire("000")}
	backbox["roles"], coins["roles"] = ["cabinet.backglass"], ["cabinet.coin-door"]
	for entry in (backbox, coins):
		entry["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	return [playfield, backbox, coins]


def build_mechanisms(geometry: Geometry) -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, **more: Any) -> dict[str, Any]:
		return {"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, **more, "provenance": provenance(MANUAL, RUNTIME, SCRIPT, CORPUS, SECOND_CORPUS, *refs)}

	def bank(identifier: str, label: str, coil: int, sensors: list[str], text: str) -> dict[str, Any]:
		return mechanism(identifier, label, "drop_target_bank", [SOLENOIDS[coil][0]], sensors, text + " At rest all targets stand. A struck target drops, closes its switch and stays down; one coil raises the whole bank. Both resets also fire whenever a ball is served, solenoid 5 first. They keep their supply during a tilt.", CARD, UNDERSIDE, SECOND_UNDERSIDE, assembly_part_number="A-19838",
			positions=[{"id": "position.up", "label": "All targets up", "sensors": []}, {"id": "position.down", "label": "All targets down", "sensors": sensors}])

	power = " Their 24 V supply passes the contacts of relays T and Q, so they are dead between games and after a tilt. No PinMAME output reports them: a recreation fires them itself while solenoid 10 is on."
	return [
		bank("right-bank", "Right Five-Target Bank", 6, [PLAYFIELD_SWITCHES[address][0] for address in (0, 10, 20, 30, 40)], "Five targets in a slanting line at the right. Completing it raises both banks, the left one first, and lights the left extra ball (lamp 27) and the spinning target (28). A left target that was down then counts for nothing any more."),
		bank("left-bank", "Left Three-Target Bank", 5, [PLAYFIELD_SWITCHES[address][0] for address in (1, 11, 21)], "Three targets in line in the middle. Completing it scores 5,000 points, gives the extra ball with lamp 27 lit and the next multiplier with lamp 24 lit, and raises this bank only."),
		mechanism("holes", "Three Kick-Out Holes", "kicker", ["coil.hole-2", "coil.holes-1-and-3"], ["switch.hole-1", "switch.hole-2", "switch.hole-3"], "Side by side at the upper left, each with a kicker coil, a switch and an insert behind it. The ball falls in and closes the switch; the ROM scores the hole, counts out the bonus at hole 2 if lamp 44 is lit, and then fires the coil: solenoid 1 for hole 2, solenoid 2 for holes 1 and 3 together. It repeats the pulse about every 0.8 seconds until the switch opens. During a tilt the hole scores nothing and still kicks.", CARD, UNDERSIDE, SECOND_UNDERSIDE),
		mechanism("outhole", "Outhole and Shooter Lane", "kicker", ["coil.outhole"], ["switch.outhole"], "One ball and no trough. The ball rests in the outhole and closes the switch. The ROM counts out the bonus times the multiplier and then fires the kicker, which throws the ball to the right into the shooter lane, and repeats the pulse about every two seconds until the switch opens. When it opens, both banks are raised and the next ball is in play. The player shoots the ball with a manual plunger; no switch watches the lane. A ball that comes home before anything has scored is served again and does not count. After the last ball the ball stays in the outhole.", UNDERSIDE, SECOND_UNDERSIDE),
		mechanism("spinning-target", "Spinning Target", "other", [], ["switch.spinning-target"], "A flat target on a horizontal axle across the lane at the left side. A ball passes through and spins it; a wire on the axle closes the switch once per turn. No coil belongs to it.", UNDERSIDE, assembly_part_number="A-19841"),
		mechanism("pop-bumpers", "Two Pop Bumpers", "other", [], ["switch.pop-bumpers"], f"Left at {geometry.text('left pop bumper')}, right at {geometry.text('right pop bumper')}. The skirt closes a contact (wire 077 left, 011 right) to a small driver board of the bumper's own, 1A8 or 2A8, which pulses its A-1496 coil behind a 2 A fuse. A second contact on switch 72 tells the ROM to score." + power, UNDERSIDE, CARD),
		mechanism("kicking-rubbers", "Two Kicking Rubbers", "other", [], ["switch.fifty-point-contacts-and-kicking-rubbers"], f"Behind the front flippers, arms at {geometry.text('left kicking rubber arm')} (left) and {geometry.text('right kicking rubber arm')} (right). The left one has two firing contacts in parallel, at {geometry.text('left kicking rubber contact 1')} and {geometry.text('left kicking rubber contact 2')}; the right one has one, at {geometry.text('right kicking rubber contact')}. They close the circuit of an A-1496 coil directly. A further contact at each, worked by the arm, scores 50 points on switch 42." + power, UNDERSIDE, SECOND_UNDERSIDE, assembly_part_number="A-15836 left, A-15838 right"),
		*(mechanism(f"{side}-flippers", f"{side.capitalize()} Flippers (Two)", "other", [], [f"switch.{side}-flipper-button"],
			f"The front flipper turns on a shaft at {geometry.text(names[0])}, the other at {geometry.text(names[1])}, {where}. The {side} button feeds both A-17875 coils at once. A normally closed contact on each flipper bridges the holding winding until the end of the stroke. Their 24 V supply passes the contacts of relays T and Q, so they are dead between games and after a tilt. PinMAME raises solenoids {outputs} from the button while solenoid 10 is on; move both flippers from them.", CORE, COMMON, UNDERSIDE, SECOND_UNDERSIDE)
			for (side, names), where, outputs in zip(FLIPPERS.items(), ("at the left side in front of the side target's lane", "a little behind it at the right"), ("47 and 48", "45 and 46"))),
		mechanism("game-and-tilt-relays", "Game Over (Q) and Tilt (T) Relays", "other", ["relay.game-over-q", "relay.tilt-t"], ["switch.tilt", "switch.slam"], "Q is in during a game. It gives the flippers, the pop bumpers and the kicking rubbers their power and switches the legends Ball in Play and Number to Match. A tilt pulls T in, which cuts those coils, the controlled playfield lamps except Shoot Again and the playboard illumination, and lights the Tilt legend; nothing scores. "
			"With option S29 on the ball has to come home: T lets go when the outhole switch closes, no bonus is counted, and the next ball is served. With S29 off the game is over at once and the ball is not kicked out again until a new game starts. Opening a slam contact ends the game for all players.", CORE, TILT_RELAY),
	]


def build_sources(root: Path) -> list[dict[str, Any]]:
	def excerpt(name: str, locator: str) -> dict[str, Any]:
		path = EXCERPTS / f"{name}.md"
		return {"id": name, "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, 2027-01-01", "reviewed": True}

	runs = load_json(root / RUNS_PATH)
	core = f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/"
	external = f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}"
	artifacts_uri = f"external:pinmame-review-artifacts/{MACHINE_ID}"
	unlicensed = {"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed"}

	def photo(identifier: str, name: str, uri: str, locator: str, attribution: str, acquired: str, section: dict[str, Any]) -> dict[str, Any]:
		return {"id": identifier, "kind": "human_review", "uri": uri, "sha256": RETAINED[name], "locator": f"{locator} Retained as {artifacts_uri}/{name}.",
			"original_filename": name.rsplit("/", 1)[-1], **unlicensed, "attribution": attribution, "acquired_at": acquired, "excerpts": [section]}

	def ipdb(identifier: str, picture: int, image: int, title: str, photographer: str, section: dict[str, Any]) -> dict[str, Any]:
		return photo(identifier, f"photos/ipdb-image-{image}.jpg", f"https://www.ipdb.org/images/2285/image-{image}.jpg", f"IPDB machine 2285 (https://www.ipdb.org/machine.cgi?id=2285), picture {picture}: {title}", f"{photographer}, hosted by the Internet Pinball Database", "2027-01-01T13:08:02Z", section)

	def forum(identifier: str, name: str, page: str, member: str, clock: str, title: str, section: str) -> dict[str, Any]:
		return photo(identifier, f"pinside/{name}.jpg", f"https://pinside.com/pinball/forum/topic/{page}", f"Pinside forum: {title}", f"Pinside member {member}", f"2027-01-01T{clock}Z", excerpt("playfield-photos", section))

	def corpus(identifier: str, name: str, digest: str, heading: str, attribution: str) -> dict[str, Any]:
		quoted = name.replace(" ", "%20").replace("(", "%28").replace(")", "%29")
		return {"id": identifier, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/{quoted}", "revision": CORPUS_REVISION, "sha256": digest, "known_working": True,
			"locator": f"Switch, solenoid and lamp bindings. Retained as {external}/corpus/{name}.", "license": "NOASSERTION", "attribution": attribution, "excerpts": [excerpt("corpus-scripts", heading)]}

	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	old_mame = {"license": "PinMAME old MAME license: the file carries no BSD-3-Clause marker (pinned LICENSE)", "attribution": "PinMAME contributors"}
	library = {"license": "NOASSERTION", "attribution": "VPinMAME script-library contributors"}
	declaration = excerpt("pinmame-controller", "Declaration, addresses and option switches")
	resto, board = "gtb-spiderman-resto-lets-get-this-game-slinging-again/page/", "amazing-spider-man-playfield-restoration"
	above, below = "Section \"Bare boards from above\"", "Section \"Undersides\""
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": core + "gts80.c", "revision": REVISION, "sha256": "9e1669e2ef720aef53e6204a3639196b1fc912c583849e51fb12a3e6efc4dfad", "locator": "GTS80_vblank, riot6532_0a_r, riot6532_2a_w, riot6532_2b_w, SWITCH_UPDATE and the switch number conversions", **old_mame, "excerpts": [declaration]},
		{"id": COMMON, "kind": "pinmame_core", "uri": core + "core.c", "revision": REVISION, "sha256": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00", "locator": "core_updateSw and core_getSol", **old_mame},
		{"id": GAME, "kind": "pinmame_core", "uri": core + "gts80games.c", "revision": REVISION, "sha256": "153659b7e44bd4c8a2d05aeb430be8936f5b3a6c43bc2b8de0de6b85c542e610", "locator": "dispNumeric1, dispNumeric3, INIT_S80, INIT_S80D7 and the entries spidermn and spiderm7", **old_mame, "excerpts": [declaration]},
		{"id": SOUND_CORE, "kind": "pinmame_core", "uri": core + "gts80s.c", "revision": REVISION, "sha256": "a82ae6a67d9b05f6f9e92505a304f43e517a308b22d3998f617fd6d0473dfa63", "locator": "gts80s_init and gts80s_diag", **old_mame},
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "locator": "PinmameGetGames", **bsd},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts80.json", "revision": "repository", "locator": "Address rules and notes of the System 80 profile", "license": "MIT", "attribution": "pinmame-game-defs contributors"},
		{"id": MANUAL, "kind": "manual", "uri": "https://www.scribd.com/document/442605106/Amazing-Spider-Man-The-Gottlieb-1980-Manual-pdf", "sha256": MANUAL_PAGES_SHA256, "revision": "1980",
			"locator": f"The factory instruction manual as 36 page images, whose digests are in the manifest this digest names. Retained under external:pinmame-manuals/by-machine/{MACHINE_ID}/{MANUAL_FOLDER}.", "original_filename": "pages.manifest.json", **unlicensed, "attribution": "D. Gottlieb & Co., uploaded to Scribd by vince durt", "acquired_at": "2027-01-01T13:11:27Z",
			"excerpts": [excerpt("manual-operation", "Printed pages 1 to 5"), excerpt("manual-playboard", "Printed pages 6 and 7"), excerpt("manual-connectors", "Printed pages 8 to 14"), excerpt("manual-schematics", "Printed pages 16, 21 to 25 and 31")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{external}/extracted/script.vbs", "sha256": SCRIPT_SHA256, "revision": "retained table", "known_working": False, "locator": "Switch, solenoid and lamp bindings and the option dialog. The retained table itself has not been played for this record", "license": "NOASSERTION", "attribution": "gtxjoe, Xenonph", "acquired_at": "2027-01-01T13:00:00Z",
			"excerpts": [excerpt("vpx-runtime", "Bindings of the retained script")]},
		corpus(CORPUS, CORPUS_FILE, CORPUS_SCRIPT_SHA256, "First script", "gtxjoe, Xenonph; vpxtable_scripts contributors"),
		corpus(SECOND_CORPUS, SECOND_CORPUS_FILE, SECOND_CORPUS_SCRIPT_SHA256, "Second script", "Authors credited in the script; vpxtable_scripts contributors"),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{external}/{TABLE_FILE.replace(' ', '%20')}", "sha256": TABLE_SHA256, "revision": "retained table",
			"locator": f"Bounds left=0 top=0 right=952 bottom=1974; coordinates are x/952 and y/1974. Its playfield picture (extracted/images/spiderman.png) is a flat scan of a bare board and is read in the same coordinates. Extracted with vpxtool git:v0.33.3: {EXTRACTED_FILES} files, {EXTRACTED_BYTES} bytes, manifest SHA-256 {MANIFEST_SHA256}.",
			"original_filename": TABLE_FILE, "license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "gtxjoe, Xenonph", "acquired_at": "2027-01-01T13:00:00Z", "excerpts": [excerpt("playfield-photos", above)]},
		{"id": LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/sys80.vbs", "sha256": LIBRARY_SHA256, "revision": "VBS 3.61", "locator": "Switch and solenoid constants, key handlers", **library, "excerpts": [excerpt("vpm-libraries", "Section \"sys80.vbs\"")]},
		{"id": CORE_LIBRARY, "kind": "vpx_script", "uri": f"{external}/libraries/core.vbs", "sha256": CORE_LIBRARY_SHA256, "revision": "VBS 3.62", "locator": "cvpmDropTarget, cvpmBallStack and the flipper callback numbers the table relies on", **library, "excerpts": [excerpt("vpm-libraries", "Section \"core.vbs\"")]},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_PATH.as_posix()}", "sha256": sha256(root / RUNTIME_PATH), "revision": REVISION,
			"locator": f"{len(runs['runs'])} harness runs of spidermn and spiderm7, listed with their digests in {RUNS_PATH.as_posix()} beside that of the folder's manifest.json, and retained under external:runtime-evidence/{MACHINE_ID}: self test, scoring rules, tilt, slam, players, option switches and coin settings. {runs['rom_note']}",
			"license": "MIT", "attribution": "Generated locally from pinned PinMAME and an authorized ROM; ROM files are not redistributed"},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2285", "sha256": RETAINED["photos/ipdb-2285-page.json"], "source_id": "ipdb:2285",
			"locator": f"D. Gottlieb & Company, model 653, May 1980, System 80, 4 players, 7,625 units; widebody; design Ed Krynski, art Gordon Morison; 4 flippers, 2 pop bumpers, 2 slingshots, 3 kick-out holes, 2 standup targets, drop targets in banks of 5 and 3, 1 spinning target, 1 star rollover. Retained as {artifacts_uri}/photos/ipdb-2285-page.json.",
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database", "acquired_at": "2027-01-01T13:08:02Z"},
		ipdb(CARD, 26314, 10, "factory instruction card B-19864-1 for three balls, replay play.", "John Gray", excerpt("instruction-cards", "Section \"Card B-19864-1\"")),
		ipdb(SECOND_CARD, 53352, 24, "factory instruction card B-19865-1 for three balls, extra ball play.", "Mark Steinman", excerpt("instruction-cards", "Section \"Card B-19865-1\"")),
		ipdb(GLASS, 58960, 29, "backglass.", "Jean-Pierre Renault", excerpt("backbox-photos", "Display windows and legends")),
		ipdb(PANEL, 58962, 31, "the open backbox with its lamps on.", "Jean-Pierre Renault", excerpt("backbox-photos", "Lamp panel")),
		ipdb(CABINET, 58961, 30, "front of the cabinet.", "Jean-Pierre Renault", excerpt("backbox-photos", "Cabinet")),
		ipdb(UNDERSIDE, 58963, 32, "the underside of the playfield.", "Jean-Pierre Renault", excerpt("playfield-photos", below)),
		forum(REAR, "123-amazing-spider-man-playfield-restoration-p1", board, "dyopp21", "13:20:11", "a stripped board from above, rear part.", above),
		forum(FRONT, "124-amazing-spider-man-playfield-restoration-p1", board, "dyopp21", "13:20:13", "the same board, front part.", above),
		forum(RESTORED, "258-gtb-spiderman-resto-lets-get-this-game-s-p139", resto + "139", "Colsond3", "13:21:08", "a stripped original board from above, with its flippers and banks.", above),
		forum(RESTORED_BANKS, "227-gtb-spiderman-resto-lets-get-this-game-s-p117", resto + "117", "Colsond3", "13:20:37", "the same board in another picture.", above),
		forum(SECOND_UNDERSIDE, "468-amazing-spider-man-inconsistent-switches-p29", "amazing-spider-man-inconsistent-switches/page/29", "durgee7", "13:19:02", "the underside of another game.", below),
		forum(TILT_RELAY, "282-gtb-spiderman-resto-lets-get-this-game-s-p161", resto + "161", "ArchStanton", "13:19:28", "the two relays, one labelled TILT RELAY.", below),
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	return assemble(root, Geometry(root))


def assemble(root: Path, geometry: Geometry) -> dict[str, Any]:
	def driver(identifier: str, parent: str, description: str, year: str, maker: str, compatibility: str, notes: str, **more: Any) -> dict[str, Any]:
		return {"id": identifier, "clone_of": parent, "description": description, "year": year, "manufacturer": maker, "flags": 0, "physical_compatibility": compatibility, "variant_notes": notes, **more}

	wider = [{"target": f"display.{slug}", "segment_start": start, "width": 7, "provenance": provenance(GAME, RUNTIME)} for slug, _, start, width in DISPLAYS if width == 6]
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "The Amazing Spider-Man", "manufacturer": "Gottlieb", "year": 1980, "kind": "physical_pinball", "model_number": "653", "ipdb_id": 2285, "opdb_id": "GrXlr-MOEE2",
			"playfield": {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": provenance(TABLE)}},
		"controller": {"platform": "pinmame.gts80", "hardware_generation": "0x200000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": STATUS, "missing": [], "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
		"drivers": [
			driver("spidermn", "gts80s", "Amazing Spider-Man, The", "1980", "Gottlieb", "identical", "The production game: PROMs 653-1 and 653-2 with the System 80 ROMs U2 and U3, the sound-only board with 653.snd, and four six-digit score displays. gts80s is the shared system set and not a game."),
			driver("spiderm7", "spidermn", "Amazing Spider-Man, The (7-digit conversion)", "2008", "Oliver", "compatible", "Conversion for seven-digit score displays. It keeps the game and sound PROMs and replaces the two system ROMs. In the same runs it gave the same lamps, solenoids and scores as spidermn.", display_overrides=wider),
		],
		"inputs": build_inputs(root, geometry), "outputs": build_outputs(root, geometry),
		"displays": [{"id": f"display.{slug}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", GAME, GLASS), "provenance": provenance(GAME, RUNTIME, GLASS, PANEL)} for index, (slug, label, start, width) in enumerate(DISPLAYS)],
		"mechanisms": build_mechanisms(geometry), "relationships": [], "sources": build_sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"}, "conflicts": [],
	}


def build_spatial_report(definition: dict[str, Any], geometry: Geometry, root: Path = ROOT) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	placed = [entry for entry in devices if entry["spatial"]["status"] == "validated"]
	parts = {(row["x"], row["y"]): name for name, row in geometry.rows.items()}
	require(len(parts) == len(geometry.rows), "two parts share one position")
	rows = {placement["id"]: {"part": parts[placement["x"], placement["y"]], "point": [placement["x"], placement["y"]]} for entry in placed for placement in entry["spatial"]["placements"]}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": WIDTH, "bottom": HEIGHT}, "x": "x/952; 0=left, 1=right", "y": "y/1974; 0=rear/backglass, 1=apron/player"},
		"extraction": {"fail_closed": True, "source_ref": TABLE, "file_count": EXTRACTED_FILES, "total_bytes": EXTRACTED_BYTES, "manifest_sha256": MANIFEST_SHA256, "manifest_uri": f"external:pinmame-vpx-sources/{VPX_RELATIVE.as_posix()}/extracted/manifest.json"},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "spatial_candidates_sha256": CANDIDATES_SHA256, "manual_pages_sha256": MANUAL_PAGES_SHA256, "playfield_picture_sha256": PICTURE_SHA256,
			"objects_seed_sha256": sha256(root / OBJECTS_PATH), "register_seed_sha256": sha256(root / REGISTER_PATH)},
		"placed_device_count": len(placed), "placement_count": len(rows), "not_applicable_device_count": len(devices) - len(placed),
		"limits": {"photographs": geometry.register["limit"], "table_object": TABLE_LIMIT, "table_object_of_a_target_or_contact": OFFSET_LIMIT},
		"photographs": geometry.register["pages"],
		"second_reading": load_json(root / REGISTER_PATH)["read_by"],
		"placements": rows,
		"positions": {name: {**row, **({"table_object": geometry.table[name]} if name in geometry.table else {})} for name, row in geometry.rows.items()},
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used playfield device has a placement that was measured on a picture of a real playfield and agrees with at least one other. Every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	hashes, limits, positions = report["source_hashes"], report["limits"], report["positions"]
	shown = {"picture": "table's picture", "rear": "first board, rear", "front": "first board, front", "restored": "second board", "restored-2": "second board, other picture", "underside": "first underside", "underside-2": "second underside"}

	def checks(row: dict[str, Any]) -> str:
		return ", ".join(f"{shown[check['page']]} {check['offset']}{'' if check['enclosed'] else ' *'}" for check in row["checks"])

	fits = "; ".join(f"{shown[key]} {row['controls']} controls, residual at most {row['residual_max']}, each predicted by the others within {row['leave_one_out_max']}" for key, row in report["photographs"].items() if row["controls"])
	lines = ["# The Amazing Spider-Man (Gottlieb, 1980) spatial audit", "",
		f"Retained VPX SHA-256 `{hashes['table_sha256']}`; script `{hashes['embedded_script_sha256']}`; {report['extraction']['file_count']}-file extraction manifest `{report['extraction']['manifest_sha256']}`.", "",
		"Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Method", "",
		"The factory's location drawing (printed page 6) says which part is where, but is too coarse to measure. The table stretches a flat scan of a bare board over its whole playfield, so that holes, slots and inserts read in it have table coordinates directly. Photographs of two other boards from above and of two complete undersides are fitted to those readings ([tool](../../../tools/playfield_register.py), [seed](../../../tools/seeds/gottlieb/the-amazing-spider-man-1980-photo-register.json)). "
		f"The fits: {fits}. Each position has to agree with at least one more photograph within {limits['photographs']}.", "",
		f"Reading: {report['second_reading']}", "",
		f"The table's own objects are compared as well, so that no number can change places: an insert, rollover, hole, bumper, flipper or drop target has to stand within {limits['table_object']} of the part, the object of a standup target or of a leaf contact within {limits['table_object_of_a_target_or_contact']}. Those stand off on purpose: the record places the opening or the contact's hole.", "",
		"The outhole's and the spinning target's objects are not compared. The table's drain is a wide trigger at the front edge, and its spinner stands in the middle of the lane, while the record places the hole of the wire beside it.", "",
		"## Positions", "",
		"`*` marks a check whose photograph has no controls all round the part. A position for which that is so everywhere is an extrapolation; its figures follow below.", "",
		"| Part | x | y | Measured on | Checked on | Table object |", "| --- | ---: | ---: | --- | --- | ---: |",
		*(f"| {name} | {row['x']} | {row['y']} | {shown[row['page']]} | {checks(row)} | {row.get('table_object', '')} |" for name, row in positions.items()), "",
		"## Extrapolated positions", "",
		"These lie at the edge of the board, a little outside the controls of every photograph. For each, the controls nearest to it were left out and had to be predicted from the rest across a distance at least as large.", ""]
	lines += [f"- {name}: {playfield_register.extrapolation_figures(row['extrapolation'])}." for name, row in positions.items() if "extrapolation" in row]
	lines += ["", "## Placements", "", "A coil is placed where it acts; its note says where it hangs. The firing contacts of the kicking rubbers and the flipper shafts belong to no PinMAME address and are named in the mechanisms.", "", "| Placement | Part | x | y |", "| --- | --- | ---: | ---: |"]
	lines += [f"| `{identifier}` | {row['part']} | {row['point'][0]} | {row['point'][1]} |" for identifier, row in report["placements"].items()]
	return "\n".join([*lines, "", "## Decision", "", report["promotion_decision"], ""])


def check_external_evidence() -> None:
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.spatial import extract_spatial_candidates

	def verify(path: Path, expected: str) -> None:
		require(path.is_file() and sha256(path) == expected, f"missing or changed external evidence: {path}")

	if text := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		root = Path(text) / VPX_RELATIVE
		for path, expected in ((TABLE_FILE, TABLE_SHA256), ("extracted/script.vbs", SCRIPT_SHA256), ("extracted/images/spiderman.png", PICTURE_SHA256), ("spatial-candidates.json", CANDIDATES_SHA256), (f"corpus/{CORPUS_FILE}", CORPUS_SCRIPT_SHA256), (f"corpus/{SECOND_CORPUS_FILE}", SECOND_CORPUS_SCRIPT_SHA256),
			("libraries/sys80.vbs", LIBRARY_SHA256), ("libraries/core.vbs", CORE_LIBRARY_SHA256), ("libraries/VPMKeys.vbs", KEYS_LIBRARY_SHA256)):
			verify(root / path, expected)
		require(check_manifest(root / "extracted", EVIDENCE_NAME) == MANIFEST_SHA256, "retained extraction manifest drift")
		points = extract_spatial_candidates(root / "extracted", root / TABLE_FILE, "vpxtool git:v0.33.3")
		actual = {item["name"]: [item["x"], item["y"]] for item in points["objects"]}
		for name, point in load_json(ROOT / OBJECTS_PATH)["objects"].items():
			require(actual.get(name) == point, f"object coordinate drift: {name}: {actual.get(name)} != {point}")
	if text := os.environ.get("PINMAME_MANUALS_ROOT"):
		folder = Path(text) / "by-machine" / MACHINE_ID / MANUAL_FOLDER
		verify(folder / "pages.manifest.json", MANUAL_PAGES_SHA256)
		for page in load_json(folder / "pages.manifest.json")["pages"]:
			verify(folder / page["path"], page["sha256"])
	if text := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		for name, expected in RETAINED.items():
			verify(Path(text) / MACHINE_ID / name, expected)
		for folder, expected in RETAINED_MANIFESTS.items():
			require((Path(text) / MACHINE_ID / folder).is_dir(), f"missing external evidence: {folder}")
			require(check_manifest(Path(text) / MACHINE_ID / folder, EVIDENCE_NAME) == expected, f"retained {folder} manifest drift")


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	geometry = Geometry(root)
	definition = assemble(root, geometry)
	report = build_spatial_report(definition, geometry, root)
	return {DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), REPORT_PATH: canonical_bytes(report),
		REPORT_MARKDOWN_PATH: render_report(report).encode("utf-8"), KNOWLEDGE_PATH: (root / KNOWLEDGE_SEED_PATH).read_bytes()}


def check(root: Path = ROOT) -> None:
	require(not (root / PARTIAL_PATH).exists(), "a stale partial Spider-Man record exists beside the author-ready one")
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
	print("Spider-Man curation is deterministic")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Deterministic Devil's Dare (Gottlieb, 1982) curation from reviewed, machine-specific facts.

The evidence seed pins every source, retained input, harness run and table object. The photograph
seed pins the pixel readings of three fitted playfield photographs, which validate the lamps and
supply the parts the table does not model. The callout seed pins the factory location-drawing reads
that validate the other table placements. External sources are optional for ordinary validation, but
every configured root is checked fail-closed.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import drawing_callouts  # noqa: E402
import photo_fit  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

MACHINE_ID = "gottlieb.devil-s-dare.1982"
RELATIVE = "gottlieb/devil-s-dare-1982"
PARTIAL = f"machines/partial/{RELATIVE}.json"
READY = f"machines/author-ready/{RELATIVE}.json"
FACTS = f"tools/seeds/{RELATIVE}-evidence.json"
CALLOUT_SEED = f"tools/seeds/{RELATIVE}-callouts.json"
PHOTO_SEED = f"tools/seeds/{RELATIVE}-photos.json"
KNOWLEDGE = f"knowledge/{RELATIVE}.md"
KNOWLEDGE_SEED = f"tools/seeds/{RELATIVE}.md"
REPORT = f"reports/spatial/{RELATIVE}.json"
REPORT_MD = f"reports/spatial/{RELATIVE}.md"
WIDTH, HEIGHT = 1116, 2186
PHOTO, BACKGLASS, STRIPPED = "photo.devil-s-dare-underside", "photo.devil-s-dare-backglass", "photo.devil-s-dare-stripped-board"
VIEWS = ("board", "oblique", "underside")
CHECKS = (*VIEWS, "fitted", "drawing", "neighbours")
# What the photograph seed must hold, so that a lost row stops the build instead of leaving a gap.
# Each placement needs the readings named with it: some show the opening, others the part in it.
CONFIRMED = {
	"coil.top-drop-bank-reset.sw14": "board, oblique", "switch.kicking-rubber.sw52a": "board, oblique",
	"switch.ten-point.sw35b": "board, oblique, fitted", "switch.outhole.drain": "board, fitted",
}
MEASURED = {pid: checks for checks, pids in {
	"board, oblique": ["gi.playboard-illumination.socket-1", "gi.playboard-illumination.socket-3", *(f"gi.playboard-illumination.bumper-{side}" for side in ("left", "top", "right")), "switch.ten-point.sw35a"],
	"board, oblique, fitted": [*(f"gi.playboard-illumination.socket-{n}" for n in (2, *range(4, 25))), "switch.rollunder.sw16", "switch.first-position-trough.photo", "switch.third-position-trough.photo"],
	"board, oblique, fitted, drawing": ["relay.ball-save.lamp-rear", "relay.ball-save.lamp-front", "coil.outhole-kicker.effect"],
	"board, fitted, drawing": ["coil.ball-release.effect"],
	"underside, neighbours": ["switch.tilt.photo"],
}.items() for pid in pids}
# The callout of the factory drawing that belongs to each part; the two lamps of the ball saver are its rear and front wedge.
DRAWN = {
	"relay.ball-save.lamp-rear": ("playboard-switch-lamp", "unlabelled"), "relay.ball-save.lamp-front": ("playboard-switch-lamp", "unlabelled"),
	"coil.outhole-kicker.effect": ("playboard-assemblies", "11"), "coil.ball-release.effect": ("playboard-assemblies", "10"),
}
# The assemblies drawing numbers its parts; these belong to the hole kickers and the bank resets.
ASSEMBLIES = {"coil.hole-kicker.hole": "17", "coil.left-drop-bank-reset.sw20": "16", "coil.right-drop-bank-reset.sw21": "7", "coil.top-ball-kicker.kicker": "18", "coil.top-drop-bank-reset.sw14": "1"}
WEDGES = {"relay.ball-save.lamp-rear": "upper wedge", "relay.ball-save.lamp-front": "lower wedge"}
# The parts around the tilt contact that give its place a second time.
AROUND_TILT = ["lamp.shoot-again.lamp3", "lamp.multiplier-3x.lamp39", "outhole cut-out, rear corner"]
# The retained evidence that must be checked whenever its root is configured.
EXTERNAL = {
	"by-machine/gottlieb.devil-s-dare.1982/scribd-819557202/pages.manifest.json", "gottlieb/devil-s-dare-1982/original/Devil_s Dare (Gottlieb 1982).vpx",
	"gottlieb/devil-s-dare-1982/original/Devil_s Dare (Gottlieb 1982)", "gottlieb.devil-s-dare.1982/ipdb-673-page", "gottlieb.devil-s-dare.1982/ipdb-673-photos",
	"gottlieb.devil-s-dare.1982/playfield-photos", "gottlieb.devil-s-dare.1982/sound-dip-scan/scan-output.json",
}
# Both bare boards must hold every insert, the underside photograph these; then the cut-outs and corners of each photograph.
BELOW = {
	"lamp.extra-ball.lamp43", "lamp.inside-return-rollover.lamp40a", "lamp.inside-return-rollover.lamp40b", "lamp.left-bottom-target-lower.lamp37",
	"lamp.left-bottom-target-upper.lamp36", "lamp.left-outside-return-rollover.lamp41", "lamp.left-top-target-1.lamp44", "lamp.left-top-target-2.lamp45",
	"lamp.left-top-target-3.lamp46", "lamp.left-top-target-4.lamp47", "lamp.multiplier-2x.lamp38", "lamp.multiplier-3x.lamp39",
	"lamp.right-bottom-target-1.lamp4", "lamp.right-bottom-target-2.lamp5", "lamp.right-bottom-target-3.lamp7", "lamp.right-bottom-target-4.lamp6",
	"lamp.right-outside-return-rollover.lamp17", "lamp.right-outside-rollover-special.lamp15", "lamp.shoot-again.lamp3", "lamp.top-kicker-capture.lamp35",
}
CARRIED = {"board": (36, 5), "oblique": (31, 2), "underside": (19, 0)}
# Cables or the bank hide these three from below; a close view of the restored playfield shows the part.
SHOWN = {
	"gi.playboard-illumination.socket-1": "129_80f873308c5d.jpg", "gi.playboard-illumination.socket-3": "129_80f873308c5d.jpg",
	"switch.ten-point.sw35a": "129_6c4d5f9e3eef.jpg",
}
# Largest distances the build accepts, normalized: a control from where the other controls put it, a
# corner of the bare board from the table's bounds, the board's outline between photographs, a table
# object from its hole or slot, one part in two photographs of a bare board, a fitted part or socket
# in the wired underside, a callout of the factory drawing, a measured part from its place in the excerpt,
# and a part from where three known parts around it in the same photograph put it.
LIMITS = {"control": 0.014, "frame": 0.02, "outline": 0.012, "table": 0.015, "oblique": 0.01, "fitted": 0.015, "drawing": drawing_callouts.LIMIT, "place": 0.01, "neighbours": 0.015}
SWITCH, DIP = "pinmame.input.switch", "pinmame.input.dip"
LAMP, SOL, GI = "pinmame.output.lamp", "pinmame.output.solenoid", "pinmame.output.gi"
MANUAL, CORE, SCRIPT, TABLE, RUNTIME, SOUND, IDENTITY, CALLOUTS = (
	"manual.devil-s-dare", "pinmame.devil-s-dare", "vpx.devil-s-dare", "vpx-extraction.devil-s-dare",
	"runtime.devil-s-dare", "rom.devil-s-dare-sound", "identity.devil-s-dare", "review.devil-s-dare-drawing-callouts",
)

# Address | device slug | printed function | part | branch wire ("" = not legible) | table objects.
SWITCH_ROWS = """
0|left-drop-target-1|Left Drop Target #1|B-18094|011|sw0
1|right-drop-target-1|Right Drop Target #1|B-18094|111|sw1
2|left-top-target-1|Left Top Target #1|B-20867|733|sw2
3|right-bottom-target-1|Right Bottom Target #1|B-20867|800|sw3
4|top-drop-target-1|Top Drop Target #1|B-18094|300|sw4
5|top-ball-kicker|Top Ball Kicker (Captive Pit)|B-19754|344|Kicker
6|hole|Hole (Captive Cave)|B-19857|366|Hole
10|left-drop-target-2|Left Drop Target #2|B-18094|022|sw10
11|right-drop-target-2|Right Drop Target #2|B-18094|122|sw11
12|left-top-target-2|Left Top Target #2|B-20867|722|sw12
13|right-bottom-target-2|Right Bottom Target #2|B-20867|811|sw13
14|top-drop-target-2|Top Drop Target #2|B-18095|311|sw14
15|left-spin-target|Left Spin Target|B-19353|100|sw15
16|rollunder|Rollunder|B-21137|288|sw16
20|left-drop-target-3|Left Drop Target #3|B-18095|033|sw20
21|right-drop-target-3|Right Drop Target #3|B-18095|133|sw21
22|left-top-target-3|Left Top Target #3|B-20867|711|sw22
23|right-bottom-target-3|Right Bottom Target #3|B-20867|822|sw23
24|top-drop-target-3|Top Drop Target #3|B-18093|322|sw24
25|right-top-target|Right Top Targets (2)|B-20867|866|sw25,sw25a
26|right-spin-target|Right Spin Target|B-19353|155|sw26
30|left-drop-target-4|Left Drop Target #4|B-18093|044|sw30
31|right-drop-target-4|Right Drop Target #4|B-18093|144|sw31
32|left-top-target-4|Left Top Target #4|B-20867|700|sw32
33|right-bottom-target-4|Right Bottom Target #4|B-20867|833|sw33
34|pop-bumper|Pop Bumpers (3)|B-21359|333|Bumper1,Bumper2,Bumper3
35|ten-point|Ten Point Switches (2)|B-18096 (drop target) and B-18079 (ten point switch)|844|sw35a,sw35b
36|right-outside-rollover|Right Outside Rollover|B-18892|166|sw36
40|left-drop-target-5|Left Drop Target #5|B-18093|077|sw40
41|right-drop-target-5|Right Drop Target #5|B-18093|177|sw41
42|left-outside-rollover|Left Outside Rollover|B-18892|277|sw42
43|left-outside-return-rollover|Left Outside Return Rollover|B-18892|766|sw43
44|left-inside-return-rollover|Left Inside Return Rollover|B-18892|488|sw44
45|left-bottom-target-2|Left Bottom Target #2 (upper)|B-21387|877|sw45
46|left-bottom-target-1|Left Bottom Target #1 (lower)|B-21387||sw46
50|first-position-trough|First Position Trough|B-18892|088|
51|third-position-trough|Third Position Trough|B-18892|066|
52|kicking-rubber|Kicking Rubbers (5)|B-18808||sw52a,sw52b,sw52c,LeftSlingShot,RightSlingShot
53|right-outside-return-rollover|Right Outside Return Rollover|B-18892||sw54
54|right-inside-return-rollover|Right Inside Return Rollover|B-18892|355|sw53
55|outhole|Outhole|B-18892|000|Drain
"""

SWITCH_NOTES = {
	5: "Closed while a ball sits in the Captive Pit. The ROM ejects it with solenoid 2 unless the pit is lit for capture (lamp 35).",
	6: "Closed while a ball sits in the Captive Cave. The ROM ejects it with solenoid 3 unless a capture is lit (lamp 33, 34 or 42).",
	16: "A hanging gate beside the centre plastic, whose wire moves a leaf switch below the board through a hole. The position is that hole; the table's gate hangs about 0.02 from it, to the right and to the rear.",
	25: "Two standup targets in parallel at the top right.",
	34: "Three scoring contacts in parallel. Each bumper also has its own contact to a pop bumper driver board (1A8 left, 2A8 right, 3A8 top), which fires the coil without the CPU.",
	35: "Two scoring contacts in parallel. The switch list names one of them a drop target switch and the other a ten point switch, and the drawing prints both labels without a leader. The first contact stands in the notch behind the middle of the right bank, the second at its own hole right of the right pop bumper. A close view of a restored playfield (129_6c4d5f9e3eef.jpg) shows a blade standing in that notch. The table's wall for the first one is 0.03 further to the right.",
	42: "In the left outlane. The two lamps of this lane light through relay B and have no public address (see the ball save mechanism).",
	45: "The upper of the two targets; the manual numbers it #2.",
	46: "The lower of the two targets; the manual numbers it #1. The branch wire box is filled in (888 or 008).",
	50: "One of the three ball positions under the apron; the middle one has no switch. The position is the middle of the right one of the two slots under the trough, where the drawing prints SW50. The table holds the balls in a script stack.",
	51: "Closed while three balls sit in the trough. The position is the middle of the left one of the two slots under the trough, where the drawing prints SW51. The table holds the balls in a script stack.",
	52: "Five scoring contacts in parallel, one per kicking rubber. Separate contacts on each kicking rubber fire its coil directly from the switched +24 V supply. The branch wire box is blurred (reads as 855).",
	53: "The outer of the two right return lanes, beside the outlane. The retained table numbers this lane 54 and the inner one 53; the drawing, the lamp wiring and the ROM's lane rules agree on the assignment used here. The branch wire box is blurred (777 or 717).",
	54: "The inner of the two right return lanes, beside the kicking rubber. The retained table numbers it 53; see switch 53.",
	55: "Closed while a ball waits in the outhole. The ball rests in the left leg of the L-shaped cut-out under the apron, on the blade of the switch. The table's drain lies there too.",
}

# Address | slug | label | connector pin | wire | table objects.
LAMP_ROWS = """
3|shoot-again|Shoot Again|A3J3-C-bar and A3J2-1|588|Lamp3
4|right-bottom-target-1|Right Bottom Target #1|A3J2-2|500|Lamp4
5|right-bottom-target-2|Right Bottom Target #2|A3J2-3|511|Lamp5
6|right-bottom-target-3|Right Bottom Target #3|A3J2-5|522|Lamp7
7|right-bottom-target-4|Right Bottom Target #4|A3J2-4|533|Lamp6
15|right-outside-rollover-special|Right Outside Rollover (Special)|A3J3-23|133|Lamp15
16|pop-bumper|Pop Bumpers (3)|A3J3-13|144|l16a,l16b,l16c
17|right-outside-return-rollover|Right Outside Return Rollover|A3J3-14|155|Lamp17
18|left-drop-target-1|Left Drop Target #1|A3J3-16|166|Lamp18
19|left-drop-target-2|Left Drop Target #2|A3J3-15|177|Lamp19
20|left-drop-target-3|Left Drop Target #3|A3J3-21|300|Lamp20
21|left-drop-target-4|Left Drop Target #4|A3J3-20|311|Lamp21
22|left-drop-target-5|Left Drop Target #5|A3J3-18|322|Lamp22
23|top-drop-target-1|Top Drop Target #1|A3J3-19|333|Lamp23
24|top-drop-target-2|Top Drop Target #2|A3J3-9|344|Lamp24
25|top-drop-target-3|Top Drop Target #3|A3J3-10|355|Lamp25
26|right-drop-target-1|Right Drop Target #1|A3J3-12|366|Lamp26
27|right-drop-target-2|Right Drop Target #2|A3J3-11|377|Lamp27
28|right-drop-target-3|Right Drop Target #3|A3J3-Y|500|Lamp28
29|right-drop-target-4|Right Drop Target #4|A3J3-X|511|Lamp29
30|right-drop-target-5|Right Drop Target #5|A3J3-V|522|Lamp30
31|left-spin-target|Left Spin Target|A3J3-W|533|Lamp31
32|right-spin-target|Right Spin Target|A3J3-5|544|Lamp32
33|hole-two-ball-multiball|Hole (2 Ball Multi-Ball)|A3J3-6|555|Lamp33
34|hole-capture|Hole (Capture)|A3J3-K|566|Lamp34
35|top-kicker-capture|Top Kicker (Capture)|A3J3-7|577|Lamp35
36|left-bottom-target-upper|Left Bottom Target, Upper|A3J4-1|700|Lamp36
37|left-bottom-target-lower|Left Bottom Target, Lower|A3J4-2|711|Lamp37
38|multiplier-2x|2X Multiplier|A3J4-4|722|Lamp38
39|multiplier-3x|3X Multiplier|A3J4-3|733|Lamp39
40|inside-return-rollover|Inside Return Rollovers (2)|A3J3-4|744|Lamp40a,Lamp40b
41|left-outside-return-rollover|Left Outside Return Rollover|A3J3-3|755|Lamp41
42|rollunder|Rollunder|A3J3-T|766|Lamp42
43|extra-ball|Extra Ball|A3J3-2|777|Lamp43
44|left-top-target-1|Left Top Target #1|A3J3-D|800|Lamp44
45|left-top-target-2|Left Top Target #2|A3J3-F|811|Lamp45
46|left-top-target-3|Left Top Target #3|A3J3-P|822|Lamp46
47|left-top-target-4|Left Top Target #4|A3J3-M|833|Lamp47
"""

LAMP_NOTES = {
	3: "One latch and one driver light two bulbs: this insert between the flippers and the lightbox Shoot Again light (A3J2-1, printed L2 on the driver board). It is the only controlled playfield lamp that stays powered during a tilt.",
	6: "Public 6 is target #3: harness runs light it for switch 23 in both ROMs, and the lamp list prints L6 for #3. Followed by pin, the manual gives the same insert: public 6 drives Q7 and A3J2-5, the playfield sheet calls the lamp on that pin L7, and the location drawing marks the third insert L7. Only the sheet's words for that pin, #4 RIGHT BOTTOM TARGET, disagree, so the wire (522 or 533) stays unsure while the insert does not. The table binds the third insert to lamp 7.",
	7: "Public 7 is target #4: harness runs light it for switch 33 in both ROMs, and the lamp list prints L7 for #4. Followed by pin (Q8, A3J2-4), the playfield sheet calls this lamp L6 and the location drawing marks the fourth insert L6; see lamp 6 for the sheet's wording. The table binds the fourth insert to lamp 6.",
	33: "The playfield sheet prints pin G; the driver board sheet prints pin 6. Lit by switch 53 when lamp 17 is lit. While it is on, a ball in the Captive Cave is held for two-ball play.",
	34: "Flashes when completing the right bank lights the Captive Cave for capture.",
	35: "Lit by completing the left bank once a ball is held in the Captive Cave.",
	41: "Lit by the lower left bottom target, switch 46.",
	17: "Lit by the upper left bottom target, switch 45.",
	42: "Lit by switch 43 when lamp 41 is lit. While it is on, a ball in the Captive Cave is held for two-ball play, although no lamp at the cave shows it until the ball arrives (then lamp 34).",
}

DIP_LABELS = {
	6: "Spare S6", 7: "Spare S7", 8: "Spare S8", 14: "Coin Chutes 1 and 2 Control", 15: "Maximum Credits (S15)", 16: "Maximum Credits (S16)",
	22: "Playfield Special Award", 23: "High Game to Date Awards (S23)", 24: "High Game to Date Awards (S24)", 25: "Balls per Game", 26: "Match",
	27: "Replay Limit", 28: "Novelty", 29: "Game Mode", 30: "Third Coin Chute Credit Control", 31: "Liberal/Conservative S31 (Not Used)", 32: "Liberal/Conservative S32 (Not Used)",
	33: "Sound/Speech Board SB1-1 Self-Test (Not Read)", 34: "Sound/Speech Board SB1-2 (Not Used)", 35: "Sound/Speech Board SB1-3 Attract Speech Interval", 36: "Sound/Speech Board SB1-4 Attract Speech Interval",
	37: "Sound/Speech Board SB1-5 Background Sound", 38: "Sound/Speech Board SB1-6 Speech", 39: "Sound/Speech Board SB1-7 (Not Used)", 40: "Sound/Speech Board SB1-8 (Not Used)",
	41: "Sound-Only Board S1 Sound/Tones", 42: "Sound-Only Board S2 Attract Mode Tunes",
}
DIP_NOTES = {
	14: "ON: same, OFF: separate.", 15: "With S16: OFF OFF 8, OFF ON 10, ON OFF 15, ON ON 25 credits.", 16: "With S15: OFF OFF 8, OFF ON 10, ON OFF 15, ON ON 25 credits.",
	22: "ON: extra ball, OFF: special.", 23: "With S24: OFF OFF and OFF ON none, ON OFF 2 replays, ON ON 3 replays. The table's DIP menu adds that ON at S24 alone shows the high score without an award.",
	24: "With S23: OFF OFF and OFF ON none, ON OFF 2 replays, ON ON 3 replays. The table's DIP menu adds that ON at S24 alone shows the high score without an award.",
	25: "ON: 3 balls, OFF: 5 balls. It also changes the pop bumper values and how often the right bottom targets must be completed.", 26: "ON: match on, OFF: match off.", 27: "ON: 1, OFF: no limit.",
	28: "ON: novelty, OFF: normal.", 29: "ON: extra ball, OFF: replay.", 30: "ON: add 9, OFF: no effect.",
	33: "The manual says it is used in self-test only, but no read of the switch port in this game's sound ROM uses its bit. The self-test starts from the separate test button, public -4.", 35: "With SB1-4: OFF OFF disabled, ON OFF every 10 seconds, OFF ON every 2 minutes, ON ON every 4 minutes.",
	36: "With SB1-3: OFF OFF disabled, ON OFF every 10 seconds, OFF ON every 2 minutes, ON ON every 4 minutes.", 37: "ON: background sound enabled, OFF: disabled.",
	38: "The manual prints NOT USED, but the game's sound ROM reads it: with SB1-6 OFF it drops the seven sound commands 0E, 11, 13, 14, 16, 1E and 1F, as many as the manual lists speech phrases. ON leaves them in. PinMAME's source and the table's DIP menu also call it speech.",
	39: "The sound ROM never masks this bit where it reads the port.",
	41: "Read only by the sound-only build dvlsdre2; the retained manual covers the sound/speech build and does not describe it. The name is PinMAME's source comment.",
	42: "Read only by the sound-only build dvlsdre2; the retained manual covers the sound/speech build and does not describe it. The name is PinMAME's source comment.",
}


def rows(text: str) -> dict[int, list[str]]:
	return {int(parts[0]): parts[1:] for line in text.strip().splitlines() if (parts := line.split("|"))}


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs or (MANUAL, CORE, SCRIPT, RUNTIME)))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*(refs or (MANUAL, CORE)))}


ROLES = {
	"switch.slam": "cabinet.slam-tilt", "switch.sound-test": "service.button", "switch.play-test-button": "service.button", "switch.replay-button": "cabinet.start",
	"switch.left-coin-switch": "cabinet.coin", "switch.right-coin-switch": "cabinet.coin", "switch.center-coin-switch": "cabinet.coin",
	"switch.right-flipper-button": "flipper.lower.right.button", "switch.left-flipper-button": "flipper.lower.left.button",
	"coil.knocker": "cabinet.knocker", "coil.coin-lockout": "cabinet.coin-door",
	"lamp.lightbox-high-game-to-date": "cabinet.backglass", "lamp.lightbox-game-over": "cabinet.backglass",
	"lamp.lightbox-multi-ball-bonus": "cabinet.backglass", "lamp.lightbox-multi-mode-timer": "cabinet.backglass",
}


def device(identifier: str, label: str, kind: str, group: str, address: int, *, availability: str = "used", refs: tuple[str, ...] = ()) -> dict[str, Any]:
	namespace = {SWITCH: "switch", DIP: "dip", LAMP: "lamp", SOL: "solenoid", GI: "gi"}[group]
	aliases = [{"namespace": f"pinmame.{namespace}", "value": str(address)}]
	if group == SWITCH and 0 <= address <= 77:
		aliases += [{"namespace": "vpe-legacy.switch", "value": v} for v in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
	if group == LAMP and (address in (3, 4, 5, 9, 10, 11) or 12 <= address <= 47):
		aliases.append({"namespace": "manual.address", "value": f"L{address}"})
	d = {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases, "availability": availability, "provenance": prov(*refs)}
	return d | {"roles": [ROLES[identifier]]} if identifier in ROLES else d


def located(identifier: str, role: str, names: list[str], facts: dict[str, Any], refs: tuple[str, ...] = (TABLE, SCRIPT, MANUAL)) -> dict[str, Any]:
	"""One observed placement per bound table object; the callout check may validate it later."""
	placements = []
	for name in names:
		point = facts["table_points"][name]
		placements.append({"id": f"{identifier}.{name.lower()}", "role": role, "space": "playfield", "x": round(point["x"] / WIDTH, 6), "y": round(point["y"] / HEIGHT, 6),
			"provenance": prov(*refs, status="observed")})
	return {"status": "observed", "placements": placements}


def input_devices(facts: dict[str, Any]) -> list[dict[str, Any]]:
	result = []
	physical = rows(SWITCH_ROWS)
	cabinet = {
		7: ("play-test-button", "Play/Test Button", "button", "PLAY/TEST SWITCH in the front door, wire 500 on the door side of the A15 diode board."),
		17: ("left-coin-switch", "Left Coin Switch", "other", "Coin switch in the front door, wire 511 on the door side of the A15 diode board."),
		27: ("right-coin-switch", "Right Coin Switch", "other", "Coin switch in the front door, wire 522 on the door side of the A15 diode board."),
		37: ("center-coin-switch", "Center Coin Switch", "other", "Coin switch in the front door, wire 533 on the door side of the A15 diode board."),
		47: ("replay-button", "Replay Button", "button", "Starts a game, wire 544 on the door side of the A15 diode board."),
	}
	for address in [*range(-8, 0), *(10 * s + r for s in range(8) for r in range(8)), *range(111, 119)]:
		matrix = {"board": "A1 control board", "return_connection": f"A1J6-{address % 10 + 10}", "return_wire": f"6{address % 10}{address % 10}",
			"drive_connection": f"A1J6-{address // 10 + 1}", "drive_wire": f"4{address // 10}{address // 10}"} if 0 <= address <= 77 else {}
		if address in physical:
			name, label, part, wire, objects = physical[address]
			identifier = f"switch.{name}"
			names = [n for n in objects.split(",") if n]
			quantity = {35: 2}.get(address, max(1, len(names)))
			note = "Normally open contact with a series 1N270, closed at public 1. "
			if name.split("-target")[0] in ("left-drop", "right-drop", "top-drop"):
				note += "Held closed while the target is down; it opens only when the bank reset raises the target. "
			d = device(identifier, label, "switch", SWITCH, address)
			d.update(normally_closed=False, physical={"location": "under the playfield apron" if address in (50, 51, 55) else "playfield", "part_number": part, "switch_type": "leaf", "quantity": quantity,
				"notes": (note + SWITCH_NOTES.get(address, "")).strip()}, wiring={**matrix, **({"control_wire": wire} if wire else {})})
			if address in (50, 51):
				d["initial_active"] = True
			if names:
				d["spatial"] = located(identifier, "sensor", names, facts)
		elif address in cabinet:
			name, label, kind, note = cabinet[address]
			d = device(f"switch.{name}", label, "switch", SWITCH, address, refs=(MANUAL, CORE, RUNTIME))
			strobe = address // 10
			d.update(normally_closed=False, physical={"location": "cabinet front door", "switch_type": kind, "quantity": 1, "notes": note},
				wiring={"board": "A1 control board", "drive_connection": f"A1J5-{strobe + 2}", "drive_wire": f"4{strobe}{strobe}", "return_connection": "A1J5-1", "return_wire": "677", "control_wire": f"5{strobe}{strobe}"}, spatial=na("cabinet_or_service"))
		elif address == 57:
			d = device("switch.tilt", "Tilt", "switch", SWITCH, address)
			d.update(normally_closed=False, physical={"location": "playfield and cabinet", "part_number": "B-9141", "switch_type": "tilt", "quantity": 3,
				"notes": "Three normally open contacts in parallel: the B-9141 contact on the playfield, and the plumb bob and ball roll tilts in the cabinet (wire 555, A1J5-7). In the harness runs closing it raises lamp 1 (relay T) and solenoid 11 and drops solenoid 10, while lamp 0 stays on. The position is the base of the playfield contact, a leaf switch with a weighted blade below the board between the flippers; the drawing prints SW57 beside it. Only one photograph shows it. Its branch wire box is blurred (755 or 455)."},
				wiring=matrix)
		elif address in (-1, -4, 112, 114):
			name, label = {-1: ("slam", "Slam (Anti-Cheat) Switch"), -4: ("sound-test", "Sound Board Test Button"), 112: ("right-flipper-button", "Right Flipper Button"), 114: ("left-flipper-button", "Left Flipper Button")}[address]
			d = device(f"switch.{name}", label, "switch", SWITCH, address, refs=(MANUAL, CORE) + (() if address < 0 else (RUNTIME,)))
			d.update(normally_closed=address == -1, physical={"location": "cabinet front door" if address == -1 else "backbox sound board" if address == -4 else "cabinet side", "switch_type": "tilt" if address == -1 else "button", "quantity": 1,
				"notes": {
					-1: "Normally closed contact on wire 700 to A1J5-10. PinMAME publishes 1 when it opens (slammed), so hold public -1 at 0 at rest and do not invert it again.",
					-4: "Test button on the sound board itself, published by PinMAME as a direct input.",
					112: "Feeds switched +24 V (388) straight to the right and top flipper coils, wire 044. The CPU never scans it: PinMAME copies this input to synthetic solenoids 45 and 46 while the game is on.",
					114: "The red button. Feeds switched +24 V (388) straight to the left flipper coil, wire 055. The CPU never scans it: PinMAME copies this input to synthetic solenoids 47 and 48 while the game is on. The green ball save button beside it has no public address.",
				}[address]}, spatial=na("cabinet_or_service"))
			if address == -1:
				d["initial_active"] = False
		else:
			d = device(f"virtual.switch-{address if address >= 0 else 'minus-' + str(-address)}", f"Unused Switch Position {address}", "virtual", SWITCH, address, availability="unused", refs=(CORE, MANUAL))
			d.update(physical={"notes": "The matrix sheet draws this branch without a name or wire and the switch list omits it." if address in (56, *range(60, 67), *range(70, 77))
				else "No branch is drawn for this matrix position." if 0 <= address <= 77 else "PinMAME's System 80 driver has no input here for this game."}, spatial=na("virtual"))
		result.append(d)
	for address in range(1, 43):
		label = DIP_LABELS.get(address) or f"{('Left', 'Right', 'Center')[(address - 1) // 8]} Coin Chute Pricing (S{address})"
		availability = "unused" if address in (6, 7, 8, 31, 32, 33, 34, 39, 40) else "optional" if address >= 41 else "used"
		refs = (CORE,) if address >= 41 else (MANUAL, CORE, SCRIPT, SOUND) if address == 38 else (MANUAL, CORE, SOUND) if address in (33, 39) else (MANUAL, CORE)
		d = device(f"dip.option-{address}", label, "dip_switch", DIP, address, availability=availability, refs=refs)
		where = "Control board switch" if address <= 32 else "Sound/speech board bank SB1" if address <= 40 else "Sound-only board switch"
		d.update(physical={"location": "backbox control board" if address <= 32 else "backbox sound board", "switch_type": "dip", "quantity": 1,
			"notes": f"{where}. {DIP_NOTES.get(address, 'Listed as spare or not used.' if availability == 'unused' else 'The five-switch combinations are in the adjustments excerpt.')}"}, spatial=na("dip_switch", MANUAL if address <= 40 else CORE, CORE))
		result.append(d)
	return result


def output_devices(facts: dict[str, Any]) -> list[dict[str, Any]]:
	result = []
	effect = "The position marks where the mechanism acts, not a measured coil centre."
	solenoids = {
		1: ("coil.top-drop-bank-reset", "Top Drop Bank Reset", "A-18102", "MA-183A", "A3J4-7", "266", "Q60", "188", "sw14", "Raises the three-target bank; fuse F10, 1 A slow-blow. " + effect),
		2: ("coil.top-ball-kicker", "Top Ball Kicker (Captive Pit)", "A-5194", "MA-41A", "A3J4-13", "200", "Q57/Q58", "266", "Kicker", "Ejects the ball held on switch 05; fuse F13, 2 A slow-blow. " + effect),
		3: ("coil.hole-kicker", "Hole Kicker (Captive Cave)", "A-5195", "MA-226", "A3J6-3", "655", "Q54", "277", "Hole", "Ejects the ball held on switch 06. The driver output switches playfield transistor Q2 (2N5875), which fires the coil on wire 288; fuse F12, 1 A slow-blow. " + effect),
		5: ("coil.left-drop-bank-reset", "Left Drop Bank Reset", "A-17891", "MA-218", "A3J4-6", "211", "Q61/Q62", "266", "sw20", "Raises the five-target bank; fuse F13, 2 A slow-blow. " + effect),
		6: ("coil.right-drop-bank-reset", "Right Drop Bank Reset", "A-17891", "MA-43", "A3J4-12", "233", "Q63/Q64", "266", "sw21", "Raises the five-target bank the rules call the center or middle bank; fuse F13, 2 A slow-blow. " + effect),
	}
	for address in [*range(1, 12), 45, 46, 47, 48]:
		if address in solenoids:
			identifier, label, part, assembly, pin, wire, transistor, supply, anchor, note = solenoids[address]
			d = device(identifier, label, "coil", SOL, address)
			d.update(physical={"location": "playfield", "part_number": part, "assembly_part_number": assembly, "quantity": 1, "notes": note},
				wiring={"board": "A3 driver board", "drive_connection": pin, "drive_wire": wire, "driver_transistor": transistor, "power_wire": supply, "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=located(identifier, "effect", [anchor], facts))
		elif address == 4:
			d = device("relay.ball-save", "Ball Save Relay B", "relay", SOL, address)
			d.update(physical={"location": "relay under the playfield, its two lamps in the left outlane", "part_number": "A-16890", "assembly_part_number": "MA-165", "quantity": 1,
				"notes": "Latches itself through its own contact and the normally closed ON BALL SAVE switch, so one pulse arms the ball saver. Its supply is the switched +24 V, so a tilt or the end of the game releases it. It does not fire the ball saver coil: the player's green button does. Another contact lights the two red arrows in the left outlane, which have no address of their own; they are the two positions given here. Step 16 of the self-test section lists this relay at A3J6 pin 3, Q54; the playfield sheet and Step 17 give pin 2, Q55."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J6-2", "drive_wire": "644", "driver_transistor": "Q55", "power_wire": "388", "nominal_voltage_v": 24, "voltage_type": "dc"})
		elif address == 8:
			d = device("coil.knocker", "Knocker", "coil", SOL, address)
			d.update(physical={"location": "cabinet fuse panel", "assembly_part_number": "MA-12", "quantity": 1, "notes": "Wire 888 from A3J5-8. The cabinet parts list names the knocker MA-12 on knocker board MA-261. The coil chart lists A-5195 for knockers in general and warns that coils vary by game, so no coil part number is given here."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J5-8", "drive_wire": "888", "driver_transistor": "Q53", "power_wire": "222", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=na("cabinet_or_service"))
		elif address == 9:
			d = device("coil.outhole-kicker", "Outhole Kicker", "coil", SOL, address)
			d.update(physical={"location": "under the playfield apron", "part_number": "A-16570", "assembly_part_number": "C-18638", "quantity": 1,
				"notes": "Ball Return Unit: lifts the drained ball into the trough; fuse F10, 1 A slow-blow. The coil lies on the board over the right leg of the L-shaped cut-out, which is the position given; its arm throws the ball off the outhole switch at the left end of the cut-out."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J4-8", "drive_wire": "244", "driver_transistor": "Q59", "power_wire": "188", "nominal_voltage_v": 24, "voltage_type": "dc"})
		elif address == 7:
			d = device("virtual.solenoid-7", "Unused Solenoid 7", "virtual", SOL, address, availability="unused", refs=(MANUAL, CORE, RUNTIME))
			d.update(physical={"notes": "Driver Q56 (A3J6-1) has no load: the self-test section prints Not Used and the playfield and cabinet sheets draw nothing. The ROM pulses it only in its solenoid test."}, spatial=na("virtual"))
		else:
			name, label = {10: ("game-on-state", "Game On State"), 11: ("tilt-relay-copy", "Tilt Relay Copy"), 45: ("right-flipper-synthetic-power", "Right Flipper Synthetic Power"), 46: ("right-flipper-synthetic-hold", "Right Flipper Synthetic Hold"),
				47: ("left-flipper-synthetic-power", "Left Flipper Synthetic Power"), 48: ("left-flipper-synthetic-hold", "Left Flipper Synthetic Hold")}[address]
			d = device(f"virtual.{name}", label, "virtual", SOL, address, refs=(CORE, RUNTIME))
			d.update(physical={"notes": "PinMAME state, not a coil. " + {10: "It is on while lamp 0 is on and lamp 1 is off.", 11: "It repeats lamp 1."}.get(address,
				f"PinMAME derives it from cabinet button {112 if address < 47 else 114} while solenoid 10 is on. The real flippers are not CPU outputs and have no separate winding drives.")}, spatial=na("virtual", CORE))
		result.append(d)
	lamps = rows(LAMP_ROWS)
	loads = {
		0: ("relay.game-over", "Game Over Relay Q", "relay", "A-16890", "MA-62", "A3J3-A-bar", "288", "Energized during a game. Its contact passes +24 V on to the flippers, pop bumpers, kicking rubbers and relay B, and it switches the lightbox from Match to Ball in Play."),
		1: ("relay.tilt", "Tilt Relay T", "relay", "A-16890", "MA-63", "A3J3-B-bar", "277", "Its normally closed contacts cut the switched +24 V supply, the 6.3 V AC playfield illumination and the +6 V supply of every controlled playfield lamp except L3; another contact lights the Tilt light. The controlled lightbox lamps (3, 10, 11, 13 and 14) run on unswitched +6 V and keep working. PinMAME does not model the playfield cut, so a table must darken those playfield lamps itself."),
		2: ("coil.coin-lockout", "Coin Lockout", "coil", None, None, "A3J5-2", "877", "Lamp state 2 drives the coin lockout coil in the front door, on +24 V DC. It is not the lightbox lamp the driver board sheet prints as L2, which is lamp 3's second bulb."),
	}
	for address in range(64):
		if address in lamps:
			name, label, pin, wire, objects = lamps[address]
			names = objects.split(",")
			identifier = f"lamp.{name}"
			d = device(identifier, label, "lamp", LAMP, address)
			anchor = ("Placed on the three pop bumper centres." if address == 16 else "Placed at the insert, whose place two photographs of bare boards confirm; the bulb sits in the hole behind it. "
				+ ("A reset assembly hides the socket in the underside photo." if address in (18, 19, 25) else "The underside photo shows the socket there."))
			d.update(physical={"location": "playfield", "part_number": "#44", "quantity": len(names), "notes": (LAMP_NOTES.get(address, "") + " " + anchor).strip()},
				wiring={"board": "A3 driver board", "drive_connection": pin, "drive_wire": wire, "driver_transistor": f"Q{address + 1}", "power_wire": "255" if address == 3 else "055", "nominal_voltage_v": 6, "voltage_type": "dc"}, spatial=located(identifier, "emitter", names, facts))
			if address == 3:
				d["physical"]["location"] = "playfield and backbox"
				d["physical"]["quantity"] = 2
		elif address in loads:
			identifier, label, kind, part, assembly, pin, wire, note = loads[address]
			d = device(identifier, label, kind, LAMP, address, refs=(MANUAL, CORE, RUNTIME))
			d.update(physical={"location": "cabinet front door" if address == 2 else "under the playfield", "quantity": 1, "notes": note},
				wiring={"board": "A3 driver board", "drive_connection": pin, "drive_wire": wire, "driver_transistor": f"Q{address + 1}", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=na("cabinet_or_service" if address == 2 else "internal_nonvisual", MANUAL))
			if part:
				d["physical"].update(part_number=part, assembly_part_number=assembly)
		elif address == 12:
			d = device("coil.ball-release", "Ball Release", "coil", LAMP, address)
			d.update(physical={"location": "under the playfield apron", "part_number": "A-16570", "assembly_part_number": "C-20607", "quantity": 1,
				"notes": "Ball Return Gate: lets one ball out of the trough into the shooter lane. The lamp driver switches playfield transistor Q1 (2N5875), which fires the coil on wire 211; fuse F11, 1 A slow-blow. The coil lies on the board over a cut-out beside the shooter lane, which is the position given; its arm works at the end of the trough, 0.09 further up, where the table has its release kicker."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J3-25", "drive_wire": "100", "driver_transistor": "Q13", "power_wire": "255", "nominal_voltage_v": 24, "voltage_type": "dc"})
		elif address == 9:
			d = device("control.sound-16", "Sound 16", "control_signal", LAMP, address, refs=(MANUAL, CORE, RUNTIME))
			d.update(physical={"location": "backbox", "notes": "Fifth bit of the sound command, wired through the lightbox and cabinet to the sound board (A6J1-2). It is not a lamp."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J2-9", "drive_wire": "555", "driver_transistor": "Q10"}, spatial=na("internal_nonvisual", MANUAL))
		elif address in (10, 11, 13, 14):
			name, label, pin, wire, quantity, note = {
				10: ("high-game-to-date", "High Game to Date Light", "A3J2-7", "577", 1, "The driver board sheet prints L11 on this pin; the lightbox sheet and the lamp's behaviour give L10."),
				11: ("game-over", "Game Over Light", "A3J2-8", "566", 1, "The driver board sheet prints L10 on this pin; the lightbox sheet and the lamp's flashing in attract mode give L11."),
				13: ("multi-ball-bonus", "Multi-Ball Bonus Lights (2)", "A3J3-24", "111", 2, "Two backbox bulbs behind the MULTI-BALL BONUS caption above display 9."),
				14: ("multi-mode-timer", "Multi-Mode Timer Lights (2)", "A3J3-22", "122", 2, "Two backbox bulbs behind the MULTI-MODE TIMER caption above display 9."),
			}[address]
			d = device(f"lamp.lightbox-{name}", label, "lamp", LAMP, address, refs=(MANUAL, CORE, RUNTIME))
			d.update(physical={"location": "backbox", "quantity": quantity, "notes": note}, wiring={"board": "A3 driver board", "drive_connection": pin, "drive_wire": wire, "driver_transistor": f"Q{address + 1}", "power_wire": "255", "nominal_voltage_v": 6, "voltage_type": "dc"}, spatial=na("cabinet_or_service"))
		else:
			complement, mirror = 48 <= address <= 51, 52 <= address <= 60
			note = (f"Inverted copy of lamp {address - 4}'s latch, on driver Q{address + 1} and A3J3-{'EHRN'[address - 48]}. No load is wired to it in this game." if complement
				else f"Repeats solenoid {address - 51}, and only in PinMAME's physical output mode; otherwise it stays 0. There is no second device." if mirror
				else "Driver Q9 (A3J2-10) has no load on this game's sheets. The ROM lights it only in its lamp test." if address == 8 else "PinMAME reserves this position and always publishes 0.")
			d = device(f"virtual.lamp-{address}", f"{'Inverted Latch Copy' if complement else 'Solenoid Mirror' if mirror else 'Unused Lamp Position'} {address}", "virtual", LAMP, address, availability="used" if complement else "optional" if mirror else "unused", refs=(CORE, MANUAL) + ((RUNTIME,) if address < 52 else ()))
			d.update(physical={"notes": note}, spatial=na("virtual"))
		result.append(d)
	d = device("gi.playboard-illumination", "Playboard Illumination via Tilt Relay", "gi", GI, 0, refs=(MANUAL, CORE))
	d.update(physical={"location": "playfield", "part_number": "#44", "notes": "The 6.3 V AC playfield illumination (wire 066) runs through a normally closed contact of relay T, so it is lit at all times except during a tilt; it includes one bulb in each pop bumper. PinMAME publishes it as the reverse of lamp 1 in physical output mode only; the binary callback stays 0. The sheet leaves the number of bulbs blank. The bare board has 24 lamp holes without an insert, and the photographs show a socket or a bulb at each; with the three pop bumpers that makes 27.", "quantity": 27},
		wiring={"board": "A12 bottom board", "drive_connection": "A12P8-2", "drive_wire": "066", "return_connection": "A12P8-1", "return_wire": "000", "nominal_voltage_v": 6.3, "voltage_type": "ac"})
	result.append(d)
	return result


def displays() -> list[dict[str, Any]]:
	layout = [(f"player-{i + 1}-score", f"Player {i + 1} Score", start, 7) for i, start in enumerate((2, 9, 22, 29))]
	layout += [("credits-tens", "Credits Tens", 40, 1), ("credits-units", "Credits Units", 41, 1), ("ball-tens", "Ball/Match Tens", 42, 1), ("ball-units", "Ball/Match Units", 43, 1),
		("bonus", "Bonus Display", 50, 6), ("multi-ball-bonus-timer", "Multi-Ball Bonus / Multi-Mode Timer Display", 44, 6)]
	return [{"id": f"display.{name}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service"), "provenance": prov(*((CORE, MANUAL, BACKGLASS, RUNTIME) if index >= 8 else (CORE, MANUAL, RUNTIME)))} for index, (name, label, start, width) in enumerate(layout)]


def mechanisms(definition: dict[str, Any]) -> list[dict[str, Any]]:
	switches = {d["binding"]["device"]: d["id"] for d in definition["inputs"] if d["binding"]["group"] == SWITCH}
	up_down = "Each target latches down when hit and keeps its switch closed while down. One reset coil raises the whole bank, and the switches open only as the targets rise. "
	data = [
		("top-drop-bank", "Top Three-Target Drop Bank", "drop_target_bank", "MA-183A", ["coil.top-drop-bank-reset"], [4, 14, 24], up_down + "Completing it lights lamps 23 to 25 and the inside return lanes (lamp 40), arms the ball saver with solenoid 4 and fires solenoid 1."),
		("left-drop-bank", "Left Five-Target Drop Bank", "drop_target_bank", "MA-218", ["coil.left-drop-bank-reset"], [0, 10, 20, 30, 40], up_down + "Completing it lights lamps 18 to 22, arms the ball saver with solenoid 4 and fires solenoid 5. With a ball held in the Captive Cave it also lights the Captive Pit (lamp 35)."),
		("right-drop-bank", "Right Five-Target Drop Bank", "drop_target_bank", "MA-43", ["coil.right-drop-bank-reset"], [1, 11, 21, 31, 41], up_down + "This is the bank the rules call center or middle. Completing it lights lamps 26 to 30, arms the ball saver with solenoid 4, fires solenoid 6 and lights the Captive Cave for capture (lamp 34 flashes)."),
		("captive-cave", "Captive Cave (Hole)", "kicker", "MA-226", ["coil.hole-kicker"], [6], "The ball holds switch 06 closed. Unlit, the ROM fires solenoid 3 within about a second. With a capture lit it keeps the ball and serves another one from the trough. After a completed right bank (lamp 34) the ball waits for the Captive Pit capture. After a lit outside return lane (lamp 42 left, lamp 33 right) the next switch makes the ROM fire solenoid 3 and starts two-ball play."),
		("captive-pit", "Captive Pit (Top Ball Kicker)", "kicker", "MA-41A", ["coil.top-ball-kicker"], [5], "The ball holds switch 05 closed. It captures only when lamp 35 is lit, which needs a ball already in the Captive Cave and a completed left bank. Otherwise solenoid 2 ejects the ball. With both captures made, the third ball's first switch makes the ROM fire solenoids 2 and 3 together and starts three-ball play."),
		("trough", "Outhole, Three-Ball Trough and Ball Release", "kicker", "C-18638 and C-20607", ["coil.outhole-kicker", "coil.ball-release"], [55, 50, 51], "A drained ball rolls into the corner between the rails under the apron, where it closes switch 55, and solenoid 9 lifts it into the trough. Balls roll to the release end: switch 50 is the first position and switch 51 the third, so 51 is closed only with all three balls home. The Ball Release coil on lamp output 12 lets one ball into the shooter lane, where the player launches it with a manual plunger. In the drain run the ROM fired solenoid 9, reset the three banks and pulsed lamp 12 again."),
		("ball-save", "Left Outlane Ball Saver", "kicker", "B-21001", ["relay.ball-save"], [42], "A player-operated kickback. The ROM pulses solenoid 4, relay B latches itself and lights the two left outlane lamps. While B is on, the green button on the left cabinet side fires the ball saver coil (A-4893) at the bottom of the left outlane, over the rectangular cut-out at (0.046, 0.826), and throws the ball back up. The kick opens the normally closed ON BALL SAVE switch, which releases B, so each arming gives one kick. The ON BALL SAVE switch sits on the front of the same assembly. The coil, its button, that switch and the two lamps have no public address, so a table must build this circuit itself. The retained table lights the lamps after solenoid 4 and clears them when switch 51 closes, but never fires its kicker, so do not copy that part."),
		("pop-bumpers", "Pop Bumpers", "other", "MA-29", [], [34], "Three bumpers, each fired by its own switch and driver board (1A8 left, 2A8 right, 3A8 top) from the switched +24 V supply. The CPU only sees the shared scoring switch 34 and controls the lamps with output 16; a second bulb in each cap belongs to the playfield illumination."),
		("kicking-rubbers", "Kicking Rubbers", "other", "MA-135 and MA-135A", [], [52], "Five kicking rubbers: two above the lower flippers, one at the upper left, one below the right pop bumper and one at the right side. Their own contacts fire the A-1496 coils directly from the switched +24 V supply. The CPU only sees the shared scoring switch 52."),
		("flippers", "Three Flippers", "other", "MA-91, MA-91A and MA-22A", [], [112, 114], "The left button drives the left flipper, the right button drives the right flipper and the smaller top right flipper together. Each coil has a normally closed end-of-stroke contact across its hold winding. The buttons switch the coils directly while relay Q is on and relay T is off."),
		("spinners", "Spin Targets", "rotary", None, [], [15, 26], "Two passive spinners pulse their switches as they turn. The right inside return lane lights the left spinner and the left inside return lane lights the right one, each when lamp 40 is lit."),
	]
	result = []
	for name, label, kind, assembly, actuators, sensors, behavior in data:
		item = {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": actuators, "sensors": [switches[a] for a in sensors], "behavior": behavior, "provenance": prov()}
		if assembly:
			item["assembly_part_number"] = assembly
		if kind == "drop_target_bank":
			item["positions"] = [{"id": "position.up", "label": "All targets up", "sensors": []}, {"id": "position.down", "label": "All targets down", "sensors": item["sensors"]}]
		if name == "trough":
			item["positions"] = [{"id": "position.full", "label": "Three balls in the trough", "sensors": [switches[50], switches[51]]}]
		result.append(item)
	return result


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def source_records(facts: dict[str, Any]) -> list[dict[str, Any]]:
	sources = copy.deepcopy(facts["sources"])
	for source in sources:
		for excerpt in source.get("excerpts", []):
			for key, hash_key in (("path", "sha256"), ("image", "image_sha256")):
				if key in excerpt and (not (ROOT / excerpt[key]).is_file() or digest(ROOT / excerpt[key]) != excerpt[hash_key]):
					raise RuntimeError(f"missing or changed excerpt: {excerpt[key]}")
	if {s["id"]: s for s in sources}[CALLOUTS]["sha256"] != digest(ROOT / CALLOUT_SEED):
		raise RuntimeError("the drawing callout source record does not pin the committed callout seed")
	return sources


def driver_records(facts: dict[str, Any]) -> list[dict[str, Any]]:
	notes = {
		"dvlsdre": ("identical", "Sound/speech build: control ROM 670-1.cpu with sound ROMs 670-s1 and 670-s2 on the MA-216 sound/speech board with a Votrax SC-01. This is the build the retained manual describes."),
		"dvlsdrea": ("identical", "Alternate control ROM 670-2.cpu; same sound/speech ROMs, board and display layout as dvlsdre. It was not run here because the authorized ROM library does not hold it."),
		"dvlsdre2": ("compatible", "Sound-only build: control ROM 670-a.cpu (labelled 670-F2 in PinMAME's source) and sound ROM 670-a-s.snd on the sound-only board, without speech. The harness runs give the same switch, lamp, solenoid and rule responses as dvlsdre. DIPs 41 and 42 belong to its sound board and 33 to 40 have no effect."),
	}
	drivers = copy.deepcopy(facts["drivers"])
	if {d["id"] for d in drivers} != set(notes):
		raise RuntimeError("unexpected driver set")
	for d in drivers:
		d["physical_compatibility"], d["variant_notes"] = notes[d["id"]]
	return drivers


def segment_distance(point: photo_fit.Point, first: photo_fit.Point, last: photo_fit.Point) -> float:
	"""Distance from a point to a slot or an edge given by its two ends."""
	along, _ = photo_fit.position_on_segment(point, first, last)
	along = min(1.0, max(0.0, along))
	return photo_fit.distance(point, [a + along * (b - a) for a, b in zip(first, last)])


class Photographs:
	"""Two photographs of bare boards and one of a wired underside, each fitted to the table and checked before use."""

	def __init__(self, seed: dict[str, Any], table: dict[str, tuple[float, float]], callouts: dict[str, Any]) -> None:
		self.views, self.table = seed["photographs"], table
		if set(self.views) != set(VIEWS):
			raise RuntimeError("the photograph seed does not hold the three fitted photographs")
		self.fits: dict[str, tuple[float, ...]] = {}
		self.hulls: dict[str, list[photo_fit.Point]] = {}
		self.controls: dict[str, dict[str, float]] = {}
		self.read: dict[str, set[photo_fit.Point]] = {}
		for view in VIEWS:
			record = self.views[view]
			pairs = {pid: (tuple(pixel), table[pid]) for pid, pixel in record["inserts"].items()}
			if view != "board":
				# Cut-outs and corners the table does not model are carried over from the bare board.
				for kind in ("cut_outs", "corners"):
					for name, pixel in record[kind].items():
						pairs[name] = (tuple(pixel), photo_fit.apply(self.fits["board"], self.views["board"][kind][name]))
			errors = dict(zip(pairs, photo_fit.leave_one_out(list(pairs.values()))))
			for name, error in errors.items():
				if error > LIMITS["control"]:
					raise RuntimeError(f"{name} does not fit the {view} photograph: {error:.4f}")
			self.controls[view] = errors
			self.fits[view] = photo_fit.fit(pairs.values())
			outline = [photo_fit.apply(self.fits[view], pixel) for points in record.get("edges", {}).values() for pixel in points]
			if view == "board":
				outline += [photo_fit.apply(self.fits[view], pixel) for pixel in record["corners"].values()]
			self.hulls[view] = photo_fit.convex_hull([known for _, known in pairs.values()] + outline)
			self.read[view] = {pixel for pixel, _ in pairs.values()}
		self.frame = self.check_frame()
		self.outline = self.check_outline()
		self.pages = {key: (drawing_callouts.fit([(c["pixel"], c["xy"]) for c in page["controls"]]), page["reads"]) for key, page in callouts["pages"].items()}

	def check_frame(self) -> dict[str, float]:
		"""The corners of the bare board against the table's bounds, which the fit never saw."""
		expected = {"rear left": (0, 0), "rear right": (1, 0), "front left": (0, 1), "front right": (None, 1), "right edge, front end": (1, None)}
		result = {}
		for name, bounds in expected.items():
			point = photo_fit.apply(self.fits["board"], self.views["board"]["corners"][name])
			result[name] = max(abs(value - bound) for value, bound in zip(point, bounds) if bound is not None)
			if result[name] > LIMITS["frame"]:
				raise RuntimeError(f"the board's {name} corner is not at the table's bounds: {result[name]:.4f}")
		return result

	def check_outline(self) -> dict[str, dict[str, float]]:
		"""The board's edges in the other photographs against the same edges of the bare board."""
		result: dict[str, dict[str, float]] = {}
		for view in VIEWS[1:]:
			for side, pixels in self.views[view]["edges"].items():
				edge = [photo_fit.apply(self.fits["board"], pixel) for pixel in self.views["board"]["edges"][side]]
				points = [photo_fit.apply(self.fits[view], pixel) for pixel in pixels]
				found = max(min(segment_distance(point, a, b) for a, b in zip(edge, edge[1:])) for point in points)
				if found > LIMITS["outline"]:
					raise RuntimeError(f"the {view} photograph disagrees on the board's {side} edge: {found:.4f}")
				result.setdefault(view, {})[side] = found
		return result

	def points(self, view: str, reading: Any) -> list[tuple[float, float]]:
		pixels = [reading] if isinstance(reading, list) else next(iter(reading.values()))
		result = [photo_fit.apply(self.fits[view], pixel) for pixel in pixels]
		# A control on the outline itself is checked already.
		if not all(tuple(pixel) in self.read[view] or photo_fit.inside(point, self.hulls[view]) for pixel, point in zip(pixels, result)):
			raise RuntimeError(f"a reading lies outside the checked part of the {view} photograph: {reading}")
		return result

	def position(self, view: str, reading: Any) -> tuple[float, float]:
		found = self.points(view, reading)
		return sum(p[0] for p in found) / len(found), sum(p[1] for p in found) / len(found)

	def from_neighbours(self, reading: dict[str, Any]) -> tuple[float, float]:
		"""Where three parts around a pixel put it, without the fit: their places come from the table and the bare board."""
		record = self.views[reading["photograph"]]
		(ax, ay), (bx, by), (cx, cy) = (record["inserts"].get(name) or record["cut_outs"][name] for name in reading["parts"])
		known = [self.table.get(name) or photo_fit.apply(self.fits["board"], self.views["board"]["cut_outs"][name]) for name in reading["parts"]]
		x, y = reading["pixel"]
		area = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
		second = ((x - ax) * (cy - ay) - (cx - ax) * (y - ay)) / area
		third = ((bx - ax) * (y - ay) - (x - ax) * (by - ay)) / area
		weights = (1 - second - third, second, third)
		if min(weights) < 0:
			raise RuntimeError(f"the parts do not surround the reading: {reading}")
		return sum(w * p[0] for w, p in zip(weights, known)), sum(w * p[1] for w, p in zip(weights, known))

	def distance(self, check: str, reading: Any, point: photo_fit.Point) -> float:
		if check == "drawing":
			transform, reads = self.pages[reading["page"]]
			reads = [read for read in reads if reading.get("note", "") in read.get("note", "")]
			return min(photo_fit.distance(drawing_callouts.apply(transform, read["pixel"]), point) for read in reads if read["label"] == reading["label"])
		if check == "neighbours":
			return photo_fit.distance(self.from_neighbours(reading), point)
		view = "underside" if check == "fitted" else check
		if isinstance(reading, dict) and "segment" in reading:
			return segment_distance(point, *self.points(view, reading))
		return photo_fit.distance(self.position(view, reading), point)


def apply_photographs(definition: dict[str, Any], callouts: dict[str, Any]) -> dict[str, Any]:
	"""Validate the table placements the photographs confirm and add or move the ones they measure."""
	seed = load_json(ROOT / PHOTO_SEED)
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("wrong photograph seed")
	measured_ids = {row["placement"] for row in seed["measured"]}
	if set(seed["confirmed"]) != set(CONFIRMED) or measured_ids != set(MEASURED) or len(seed["measured"]) != len(MEASURED):
		raise RuntimeError(f"the photograph seed does not hold every reading: {sorted((set(seed['confirmed']) ^ set(CONFIRMED)) | (measured_ids ^ set(MEASURED)))}")
	if set(seed["places"]) != set(MEASURED):
		raise RuntimeError("the list of places does not hold every measured placement")
	pinned = {s["id"]: s for s in definition["sources"]}
	devices = {d["id"]: d for d in definition["inputs"] + definition["outputs"]}
	placements = {p["id"]: p for d in devices.values() for p in d.get("spatial", {}).get("placements", [])}
	table = {p["id"]: (p["x"], p["y"]) for d in devices.values() if d["kind"] == "lamp" for p in d["spatial"].get("placements", [])}
	for view, record in seed["photographs"].items():
		missing = set(record["inserts"]) ^ (BELOW if view == "underside" else set(table))
		if missing or (len(record["cut_outs"]), len(record["corners"])) != CARRIED.get(view):
			raise RuntimeError(f"the {view} photograph does not hold every control: {sorted(missing)}")
	for d in devices.values():
		for p in d.get("spatial", {}).get("placements", []):
			if not p["id"].startswith(d["id"] + "."):
				raise RuntimeError(f"{p['id']} does not belong to {d['id']}")
	photographs = Photographs(seed, table, callouts)
	for view, record in photographs.views.items():
		if pinned[record["source"]].get("sha256") != record["sha256"] or f"/{record['path']}." not in pinned[record["source"]]["locator"]:
			raise RuntimeError(f"the source record of the {view} photograph does not pin it")
	source = {view: photographs.views[view]["source"] for view in VIEWS}
	source |= {"fitted": source["underside"], "drawing": CALLOUTS, "neighbours": source["board"]}
	if any("control" in row for row in seed["confirmed"].values()):
		raise RuntimeError("only an insert that holds a fit has a control")
	confirmed = {pid: dict(row) for pid, row in seed["confirmed"].items()}
	for pid in table:
		readings = {view: photographs.views[view]["inserts"][pid] for view in VIEWS if pid in photographs.views[view]["inserts"]}
		confirmed[pid] = {"part": "pop bumper opening" if pid.startswith("lamp.pop-bumper.") else "insert", "readings": readings, "control": pid}
	result: dict[str, Any] = {"confirmed": {}, "measured": {}}
	for pid, row in sorted(confirmed.items()):
		placement = placements[pid]
		if "board" not in row["readings"] or len(row["readings"]) < 2:
			raise RuntimeError(f"{pid} needs the bare board and a second photograph")
		if pid in CONFIRMED and ", ".join(c for c in CHECKS if c in row["readings"]) != CONFIRMED[pid]:
			raise RuntimeError(f"{pid} is not read in {CONFIRMED[pid]}")
		# An insert that holds a fit is compared with the fit the other controls make without it.
		distances = {check: photographs.controls[check][row["control"]] if "control" in row else photographs.distance(check, reading, (placement["x"], placement["y"])) for check, reading in row["readings"].items()}
		if max(distances.values()) > LIMITS["table"]:
			raise RuntimeError(f"the photographs do not confirm {pid}: {distances}")
		placement["provenance"] = prov(*placement["provenance"]["source_refs"], *(source[check] for check in distances))
		result["confirmed"][pid] = {"part": row["part"]} | {check: round(value, 4) for check, value in distances.items()}
	for row in seed["measured"]:
		pid, view = row["placement"], row["photograph"]
		position = photographs.position(view, row["reading"])
		if not {source[check] for check in row["checks"]} - {source[view]}:
			raise RuntimeError(f"{pid} has no second source to compare")
		if {view, *row["checks"]} != set(MEASURED[pid].split(", ")):
			raise RuntimeError(f"{pid} is not read in {MEASURED[pid]}")
		if not pid.startswith(row["device"] + "."):
			raise RuntimeError(f"{pid} does not belong to {row['device']}")
		callout = {"page": DRAWN[pid][0], "label": DRAWN[pid][1]} | ({"note": WEDGES[pid]} if pid in WEDGES else {}) if pid in DRAWN else None
		if row["checks"].get("drawing") != callout:
			raise RuntimeError(f"{pid} is not compared with its own callout")
		if row.get("shown_in") != SHOWN.get(pid) or row.get("shown_in", "") not in pinned[STRIPPED]["locator"]:
			raise RuntimeError(f"{pid} does not name the photograph that shows the part")
		if "neighbours" in row["checks"] and row["checks"]["neighbours"]["pixel"] != row["reading"]:
			raise RuntimeError(f"{pid} is not compared at its own reading")
		if "neighbours" in row["checks"] and row["checks"]["neighbours"]["parts"] != AROUND_TILT:
			raise RuntimeError(f"{pid} is not compared with the three parts around it")
		distances = {check: photographs.distance(check, reading, position) for check, reading in row["checks"].items()}
		if any(value > LIMITS[check] for check, value in distances.items()):
			raise RuntimeError(f"the sources disagree on {pid}: {distances}")
		if photo_fit.distance(position, seed["places"][pid]) > LIMITS["place"]:
			raise RuntimeError(f"{pid} is not at its place")
		refs = [source[view], *(source[check] for check in distances)] + ([STRIPPED, MANUAL] if row["device"] == "gi.playboard-illumination" else [STRIPPED] if pid in SHOWN else [])
		placement = {"id": pid, "role": row["role"], "space": "playfield", "x": round(position[0], 3), "y": round(position[1], 3), "provenance": prov(*refs)}
		spatial = devices[row["device"]].setdefault("spatial", {"status": "observed", "placements": []})
		spatial["placements"] = [placement if p["id"] == pid else p for p in spatial["placements"]] if pid in placements else spatial["placements"] + [placement]
		result["measured"][pid] = {"part": row["part"], "photograph": view} | {check: round(value, 4) for check, value in distances.items()}
	bulbs = {p["id"] for p in devices["gi.playboard-illumination"]["spatial"]["placements"]}
	if bulbs != {pid for pid in MEASURED if pid.startswith("gi.")}:
		raise RuntimeError("the illumination bulbs do not match the lamp hole inventory")
	for d in devices.values():
		if d.get("spatial", {}).get("placements"):
			d["spatial"]["status"] = "validated" if all(p["provenance"]["status"] == "validated" for p in d["spatial"]["placements"]) else "observed"
	return result | {
		"limits": LIMITS, "seed": PHOTO_SEED, "seed_sha256": digest(ROOT / PHOTO_SEED), "photograph_sha256": {view: photographs.views[view]["sha256"] for view in VIEWS},
		"controls": {view: {name: round(value, 4) for name, value in errors.items()} for view, errors in photographs.controls.items()},
		"board_corners": {name: round(value, 4) for name, value in photographs.frame.items()}, "board_edges": {view: {side: round(value, 4) for side, value in sides.items()} for view, sides in photographs.outline.items()},
	}


def build() -> tuple[dict[str, Any], dict[str, Any]]:
	facts, callouts = load_json(ROOT / FACTS), load_json(ROOT / CALLOUT_SEED)
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Devil's Dare", "manufacturer": "Gottlieb", "year": 1982, "kind": "physical_pinball", "model_number": "670", "ipdb_id": 673, "opdb_id": "GrNkY-MDbn2",
			"playfield": {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": prov(TABLE, status="observed")}},
		"controller": {"platform": "pinmame.gts80", "hardware_generation": "0x200000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {"address_enumeration": "validated", "catalog_identity": "validated", "display_inventory": "validated", "mechanisms": "validated", "physical_wiring": "validated",
			"recreation_knowledge": "validated", "runtime_observation": "observed", "semantic_naming": "validated", "spatial_placement": "validated", "variant_coverage": "validated"}},
		"drivers": driver_records(facts), "inputs": input_devices(facts), "outputs": output_devices(facts), "displays": displays(), "mechanisms": [], "relationships": [],
		"sources": source_records(facts), "knowledge": {"path": KNOWLEDGE, "status": "complete"}, "conflicts": [],
	}
	definition["mechanisms"] = mechanisms(definition)
	outputs = {(d["binding"]["group"], d["binding"]["device"]): d["id"] for d in definition["outputs"]}
	for a in range(44, 48):
		definition["relationships"].append({"id": f"relationship.inverted-lamp-{a}-{a + 4}", "kind": "inverted", "source": outputs[LAMP, a], "destination": outputs[LAMP, a + 4], "provenance": prov(CORE)})
	definition["relationships"].append({"id": "relationship.lamp-1-solenoid-11", "kind": "direct", "source": outputs[LAMP, 1], "destination": outputs[SOL, 11], "provenance": prov(CORE, RUNTIME)})
	addresses = {p["id"]: d["binding"]["device"] for d in definition["inputs"] + definition["outputs"] for p in d.get("spatial", {}).get("placements", [])}
	for pid, check in callouts["checks"].items():
		wanted = {ASSEMBLIES[pid]} if pid in ASSEMBLIES else {f"{prefix}{addresses[pid]:0{digits}}" for prefix in ("SW" if pid.startswith("switch.") else "L",) for digits in (1, 2)}
		if check["label"] not in wanted:
			raise RuntimeError(f"{pid} is checked against the callout {check['label']} of another part")
	photo_check = apply_photographs(definition, callouts)
	decisions = drawing_callouts.apply_to_definition(definition, callouts, CALLOUTS)["placements"]
	for d in definition["inputs"] + definition["outputs"]:
		for placement in d.get("spatial", {}).get("placements", []):
			decision = decisions.get(placement["id"], {"agrees": True})
			if not decision["agrees"]:
				# The shared text gives the larger distance only and does not know what settled the position.
				if placement["id"] not in photo_check["confirmed"] or " The factory drawing (" not in d["physical"]["notes"]:
					raise RuntimeError(f"nothing settles {placement['id']}, which the drawing puts elsewhere")
				d["physical"]["notes"] = d["physical"]["notes"].split(" The factory drawing (")[0] + (
					f" The factory drawing ({callouts['pages'][decision['page']]['locator'].split(':')[0]}) draws part {decision['label']} {decision['control_offset']:.3f} normalized from it when the page is fitted on its control points, "
					f"but {decision['callout_offset']:.3f} when it is fitted on its other callouts, beyond the {drawing_callouts.LIMIT} limit, so the drawing alone does not settle the position. The photographs of two bare boards confirm it.")
		for placement in d.get("spatial", {}).get("placements", []):
			# A placement the photographs already settled still cites the callout that agrees with it.
			refs = placement["provenance"]["source_refs"]
			if decisions.get(placement["id"], {}).get("agrees") and CALLOUTS not in refs:
				refs.append(CALLOUTS)
			pid = placement["id"]
			if pid not in photo_check["confirmed"] and pid not in photo_check["measured"] and not decisions.get(pid, {}).get("agrees"):
				raise RuntimeError(f"{pid} has no comparison of its own")
	return definition, photo_check


def callout_check(definition: dict[str, Any]) -> dict[str, Any]:
	seed = load_json(ROOT / CALLOUT_SEED)
	return drawing_callouts.summary(seed, drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition)), CALLOUT_SEED, digest(ROOT / CALLOUT_SEED))


def callout_sentence(check: dict[str, Any]) -> str:
	return (f"A check against the manual's two location drawings validates {check['validated']} of the {check['checked']} table placements it covers. Every callout was read "
		f"independently of the table, each page was fitted on its own control points, and a placement validates only when its callout lands within 0.07 normalized twice: under that control fit, and under a fit of the page's other callouts (`{check['seed']}`).")


def spatial_report(definition: dict[str, Any], photo_check: dict[str, Any]) -> dict[str, Any]:
	facts = load_json(ROOT / FACTS)
	devices = definition["inputs"] + definition["outputs"] + definition["displays"]
	placements = [p for d in devices for p in d.get("spatial", {}).get("placements", [])]
	unplaced = [d["id"] for d in devices if d.get("availability", "used") in ("used", "optional") and "spatial" not in d]
	open_ids = unplaced + [p["id"] for p in placements if p["provenance"]["status"] != "validated"]
	if open_ids:
		raise RuntimeError(f"the spatial audit has open placements: {open_ids}")
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID, "coverage_status": "author_ready",
		"coordinate_convention": "Player view: x runs from 0 at the left to 1 at the right, y from 0 at the rear to 1 at the apron.",
		"normalization": {"left": 0, "top": 0, "right": WIDTH, "bottom": HEIGHT, "formula": "table objects: round(x/1116,6), round(y/2186,6); measured parts: a plane homography from photograph pixels, rounded to 3 places"},
		"sources": facts["external_inputs"], "table_points": facts["table_points"], "drawing_callout_check": callout_check(definition), "photo_check": photo_check,
		"placed_device_count": sum(bool(d.get("spatial", {}).get("placements")) for d in devices), "placement_count": len(placements), "validated_placements": len(placements),
		"projections": {
			"lamps": "Each controlled playfield lamp sits at its insert, as the table's textured overlay places it, or at the bumper centre for lamp 16. Both photographs of a bare board show the insert there, and the underside photograph shows 35 of the sockets behind the inserts.",
			"illumination": "The table's 18 illumination bulbs are not used. The bulbs are placed at the lamp holes of the bare board: 24 small holes, each with a socket or a bulb in another photograph, and the three pop bumper openings.",
			"ball_saver": "The two red arrows of the left outlane have no address of their own. A contact of relay B lights them, so they are placed on the relay.",
			"coils": "Drop bank resets use the middle target of their bank and the two hole kickers use their hole. They mark where the mechanism acts, not a coil centre. The outhole kicker and the ball release are placed at the cut-outs their coils lie over.",
			"contacts": "The two trough switches are placed at the middle of their slots, the rollunder and the right ten point contact at their holes, the left ten point contact at its notch behind the right bank, and the playfield tilt at the base of its leaf switch. Of the retained photographs only the underside one shows the tilt. It is the only weighted blade there, and the factory drawing prints SW57, without a leader, in the same area. Its place is read twice: with the fit of the whole photograph, and from three parts around it alone, the inserts of lamps 3 and 39 and a corner of the outhole cut-out, which the photographs of bare boards place. The outhole switch keeps the table's drain, which lies in the cut-out over the switch blade.",
		},
		"not_socket_evidence": ["GI_1 to GI_18: the table's illumination bulbs, up to 0.04 from the holes, six fewer than there are holes, and one without a hole (GI_8)", "BallSaveA, BallSaveB and xLBallSaver: script-driven lights; the two arrows are placed at their inserts instead", "xL50, xL51 and xL55: trough status lights on the table's apron"],
		"promotion_decision": "Every used playfield device is placed and every placement has a comparison that could have failed. All but the tilt contact, which only the underside photograph shows, were compared with a second source that shows the part, its opening or its callout.",
	}


def render_report(report: dict[str, Any]) -> str:
	check, photos = report["drawing_callout_check"], report["photo_check"]
	limits = photos["limits"]
	lines = ["# Devil's Dare spatial evidence", "", "Coverage: **author-ready**. " + report["promotion_decision"], "", report["coordinate_convention"], "",
		f"{report['placement_count']} placements on {report['placed_device_count']} devices, all validated. The factory location drawings agree with {check['validated']} of the {check['checked']} placements they cover, the photographs confirm "
		f"{len(photos['confirmed'])} table positions, and {len(photos['measured'])} positions are measured in a photograph. Object coordinates and source hashes are in the companion JSON.", "", "## Where the positions sit", ""]
	lines += [f"- **{key.replace('_', ' ').capitalize()}:** {value}" for key, value in report["projections"].items()]
	lines += ["", "## Not used as socket evidence", ""] + [f"- {x}." for x in report["not_socket_evidence"]]
	lines += ["", "## Photographs", "", "`board` is a bare board seen from straight above, `oblique` another bare board, `underside` a complete playfield from below. `fitted` is the part or socket itself in the underside photograph, `drawing` its callout on the factory drawing, and `neighbours` the place that three known parts around it in the same photograph give it.", "",
		"| Photograph | Controls | Largest leave-one-out distance |", "| --- | ---: | ---: |"]
	lines += [f"| {view} | {len(errors)} | {max(errors.values()):.4f} |" for view, errors in photos["controls"].items()]
	lines += ["", f"Distances are normalized. The build stops when a control lies more than {limits['control']} from where the others put it, a corner of the bare board more than {limits['frame']} from the table's bounds, "
		f"an edge of the board more than {limits['outline']} from the same edge of the bare board, a table position more than {limits['table']} from its hole or slot, a hole of one bare board more than {limits['oblique']} from the same hole of the other, "
		f"a fitted part more than {limits['fitted']} from its hole, a part more than {limits['drawing']} from its callout, more than {limits['neighbours']} from where its neighbours put it, a measured part more than {limits['place']} from its place in the excerpt, or when a reading lies outside the outline of the points that check its photograph.", "",
		"| Bare board | Distance from the table's bounds |", "| --- | ---: |"]
	lines += [f"| {name} | {value:.4f} |" for name, value in photos["board_corners"].items()]
	lines += ["", "| Photograph | Edge | Distance from the bare board's |", "| --- | --- | ---: |"] + [f"| {view} | {side} | {value:.4f} |" for view, sides in photos["board_edges"].items() for side, value in sides.items()]
	for title, key in (("Table positions the photographs confirm", "confirmed"), ("Positions measured in a photograph", "measured")):
		extra = key == "measured"
		lines += ["", f"## {title}", "", "| Placement | Part | " + ("Measured in | " if extra else "") + " | ".join(CHECKS) + " |", "| --- | --- | " + ("--- | " if extra else "") + " | ".join("---:" for _ in CHECKS) + " |"]
		lines += [f"| `{pid}` | {row['part']} | " + (f"{row['photograph']} | " if extra else "") + " | ".join(f"{row[c]:.4f}" if c in row else "" for c in CHECKS) + " |" for pid, row in photos[key].items()]
	return "\n".join(lines) + "\n"


def verify_listed_files(manifest: Path) -> None:
	"""Check every file a retained manifest lists, so a missing page or run fails even when the manifest is intact."""
	listed = load_json(manifest)
	for entry in listed.get("pages") or listed["files"]:
		path = manifest.parent / entry["path"]
		if not path.is_file() or digest(path) != entry["sha256"]:
			raise RuntimeError(f"missing or changed file of {manifest.name}: {path}")


def verify_external_inputs() -> None:
	facts = load_json(ROOT / FACTS)
	if {item["relative_path"] for item in facts["external_inputs"]} != EXTERNAL:
		raise RuntimeError("the evidence seed does not name every retained input")
	for run in facts["runtime_runs"]:
		if digest(ROOT / run["scenario_path"]) != run["scenario_sha256"]:
			raise RuntimeError(f"changed scenario: {run['scenario_path']}")
	for item in facts["external_inputs"]:
		root = os.environ.get(item["environment_root"])
		if not root:
			continue
		path = Path(root) / item["relative_path"]
		actual = check_manifest(path, "dvlsdre") if item.get("directory_manifest") else digest(path) if path.is_file() else None
		if actual != item["sha256"]:
			raise RuntimeError(f"missing or changed external evidence: {path}")
		if item.get("listed_files"):
			verify_listed_files(path)
	manuals, reviews = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	drawing_callouts.verify_retained(load_json(ROOT / CALLOUT_SEED), ROOT, Path(manuals) if manuals else None, Path(reviews) if reviews else None)
	if reviews:
		import devil_s_dare_runtime_evidence as evidence
		if canonical_bytes(evidence.derive(Path(reviews).parent / "runtime-evidence")) != evidence.OUTPUT.read_bytes():
			raise RuntimeError("compact runtime evidence drift")
		verify_listed_files(Path(reviews).parent / "runtime-evidence/devil-s-dare-1982/manifest.json")


def artifacts() -> dict[str, bytes]:
	definition, photo_check = build()
	report = spatial_report(definition, photo_check)
	note = (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8")
	if note.count("{CALLOUT_CHECK}") != 1:
		raise RuntimeError("the knowledge note seed needs one callout check placeholder")
	return {READY: canonical_bytes(definition), REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8"),
		KNOWLEDGE: note.replace("{CALLOUT_CHECK}", callout_sentence(report["drawing_callout_check"])).encode("utf-8")}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true")
	parser.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	if args.check == args.regenerate:
		parser.error("choose exactly one of --check and --regenerate")
	if (ROOT / PARTIAL).exists():
		raise RuntimeError("a partial record of the same machine still exists")
	verify_external_inputs()
	for name, data in artifacts().items():
		path = ROOT / name
		if args.check:
			if not path.is_file() or path.read_bytes() != data:
				raise RuntimeError(f"curation drift: {name}")
		else:
			if name == READY and path.is_file() and path.read_bytes() != data:
				raise RuntimeError("refusing to overwrite the author-ready record; remove it first to replace it deliberately")
			path.parent.mkdir(parents=True, exist_ok=True)
			path.write_bytes(data)
	print("Devil's Dare curator check passed" if args.check else READY)


if __name__ == "__main__":
	main()

"""Deterministic Devil's Dare (Gottlieb, 1982) curation from reviewed, machine-specific facts.

The evidence seed pins every source, retained input, harness run and table object. The callout
seed pins the factory location-drawing reads that validate the table placements. External sources
are optional for ordinary validation, but every configured root is checked fail-closed.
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
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

MACHINE_ID = "gottlieb.devil-s-dare.1982"
RELATIVE = "gottlieb/devil-s-dare-1982"
DEFINITION = f"machines/partial/{RELATIVE}.json"
READY = f"machines/author-ready/{RELATIVE}.json"
FACTS = f"tools/seeds/{RELATIVE}-evidence.json"
CALLOUT_SEED = f"tools/seeds/{RELATIVE}-callouts.json"
KNOWLEDGE = f"knowledge/{RELATIVE}.md"
KNOWLEDGE_SEED = f"tools/seeds/{RELATIVE}.md"
REPORT = f"reports/spatial/{RELATIVE}.json"
REPORT_MD = f"reports/spatial/{RELATIVE}.md"
WIDTH, HEIGHT = 1116, 2186
PHOTO, BACKGLASS = "photo.devil-s-dare-underside", "photo.devil-s-dare-backglass"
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
	16: "Placed at the pivot of the table's gate. The drawing's own callout only labels the part, so the position stays observed.",
	25: "Two standup targets in parallel at the top right.",
	34: "Three scoring contacts in parallel. Each bumper also has its own contact to a pop bumper driver board (1A8 left, 2A8 right, 3A8 top), which fires the coil without the CPU.",
	35: "Two scoring contacts in parallel. The switch list names one of them a drop target switch and the other a ten point switch, and the drawing prints both labels without a leader. The positions are the table's two walls bound to 35 and stay observed.",
	42: "In the left outlane. The two lamps of this lane light through relay B and have no public address (see the ball save mechanism).",
	45: "The upper of the two targets; the manual numbers it #2.",
	46: "The lower of the two targets; the manual numbers it #1. The branch wire box is filled in (888 or 008).",
	50: "One of the three ball positions under the apron; the middle one has no switch. The position is the right one of the two trough leaf switches in the underside photo, where the drawing prints SW50. The table holds the balls in a script stack.",
	51: "Closed while three balls sit in the trough. The position is the left one of the two trough leaf switches in the underside photo, where the drawing prints SW51. The table holds the balls in a script stack.",
	52: "Five scoring contacts in parallel, one per kicking rubber. Separate contacts on each kicking rubber fire its coil directly from the switched +24 V supply. The branch wire box is blurred (reads as 855).",
	53: "The outer of the two right return lanes, beside the outlane. The retained table numbers this lane 54 and the inner one 53; the drawing, the lamp wiring and the ROM's lane rules agree on the assignment used here. The branch wire box is blurred (777 or 717).",
	54: "The inner of the two right return lanes, beside the kicking rubber. The retained table numbers it 53; see switch 53.",
	55: "Closed while a ball waits in the outhole. Placed on the table's drain, which stands in for the switch; the drawing labels it at (0.457, 0.884) without marking the contact, so the position stays observed.",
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


def device(identifier: str, label: str, kind: str, group: str, address: int, *, availability: str = "used", refs: tuple[str, ...] = ()) -> dict[str, Any]:
	namespace = {SWITCH: "switch", DIP: "dip", LAMP: "lamp", SOL: "solenoid", GI: "gi"}[group]
	aliases = [{"namespace": f"pinmame.{namespace}", "value": str(address)}]
	if group == SWITCH and 0 <= address <= 77:
		aliases += [{"namespace": "vpe-legacy.switch", "value": v} for v in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
	if group == LAMP and (address in (3, 4, 5, 9, 10, 11) or 12 <= address <= 47):
		aliases.append({"namespace": "manual.address", "value": f"L{address}"})
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases, "availability": availability, "provenance": prov(*refs)}


def located(identifier: str, role: str, names: list[str], facts: dict[str, Any], refs: tuple[str, ...] = (TABLE, SCRIPT, MANUAL)) -> dict[str, Any]:
	"""One observed placement per bound table object; the callout check may validate it later."""
	placements = []
	for name in names:
		point = facts["table_points"][name]
		placements.append({"id": f"{identifier}.{name.lower()}", "role": role, "space": "playfield", "x": round(point["x"] / WIDTH, 6), "y": round(point["y"] / HEIGHT, 6),
			"provenance": prov(*refs, status="observed")})
	return {"status": "observed", "placements": placements}


def drawn(placement_id: str, callouts: dict[str, Any], role: str = "effect", refs: tuple[str, ...] = (MANUAL, CALLOUTS)) -> dict[str, Any]:
	"""A position measured on the assembly drawing or the underside photo because the table has no real part."""
	x, y = drawing_callouts.measured(callouts, placement_id)
	return {"status": "observed", "placements": [{"id": placement_id, "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov(*refs, status="observed")}]}


def input_devices(facts: dict[str, Any], callouts: dict[str, Any]) -> list[dict[str, Any]]:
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
				d["spatial"] = drawn(f"{identifier}.photo", callouts, "sensor", (MANUAL, PHOTO, CALLOUTS))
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
				"notes": "Three normally open contacts in parallel: the B-9141 contact on the playfield, and the plumb bob and ball roll tilts in the cabinet (wire 555, A1J5-7). In the harness runs closing it raises lamp 1 (relay T) and solenoid 11 and drops solenoid 10, while lamp 0 stays on. The position is the playfield contact: the leaf switch with a weighted blade in the underside photo, close to the drawing's SW57 label at (0.451, 0.786). Its branch wire box is blurred (755 or 455)."},
				wiring=matrix, spatial=drawn("switch.tilt.photo", callouts, "sensor", (MANUAL, PHOTO, CALLOUTS)))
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
				else "No branch is drawn for this matrix position." if 0 <= address <= 77 else "PinMAME's System 80 driver has no input here for this game."}, spatial=na("unused"))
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


def output_devices(facts: dict[str, Any], callouts: dict[str, Any]) -> list[dict[str, Any]]:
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
			d.update(physical={"location": "under the playfield", "part_number": "A-16890", "assembly_part_number": "MA-165", "quantity": 1,
				"notes": "Latches itself through its own contact and the normally closed ON BALL SAVE switch, so one pulse arms the ball saver. Its supply is the switched +24 V, so a tilt or the end of the game releases it. It does not fire the ball saver coil: the player's green button does. Step 16 of the self-test section lists this relay at A3J6 pin 3, Q54; the playfield sheet and Step 17 give pin 2, Q55."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J6-2", "drive_wire": "644", "driver_transistor": "Q55", "power_wire": "388", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=na("internal_nonvisual", MANUAL))
		elif address == 8:
			d = device("coil.knocker", "Knocker", "coil", SOL, address)
			d.update(physical={"location": "cabinet fuse panel", "assembly_part_number": "MA-12", "quantity": 1, "notes": "Wire 888 from A3J5-8. The cabinet parts list names the knocker MA-12 on knocker board MA-261. The coil chart lists A-5195 for knockers in general and warns that coils vary by game, so no coil part number is given here."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J5-8", "drive_wire": "888", "driver_transistor": "Q53", "power_wire": "222", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=na("cabinet_or_service"))
		elif address == 9:
			d = device("coil.outhole-kicker", "Outhole Kicker", "coil", SOL, address)
			d.update(physical={"location": "under the playfield apron", "part_number": "A-16570", "assembly_part_number": "C-18638", "quantity": 1,
				"notes": "Ball Return Unit: lifts the drained ball into the trough; fuse F10, 1 A slow-blow. The position is assembly callout 11 of the factory drawing, right of centre under the apron. The table's drain is a stand-in 0.18 further left and is not used."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J4-8", "drive_wire": "244", "driver_transistor": "Q59", "power_wire": "188", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=drawn("coil.outhole-kicker.effect", callouts))
		elif address == 7:
			d = device("virtual.solenoid-7", "Unused Solenoid 7", "virtual", SOL, address, availability="unused", refs=(MANUAL, CORE, RUNTIME))
			d.update(physical={"notes": "Driver Q56 (A3J6-1) has no load: the self-test section prints Not Used and the playfield and cabinet sheets draw nothing. The ROM pulses it only in its solenoid test."}, spatial=na("unused"))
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
			anchor = ("Placed on the three pop bumper centres." if address == 16 else "Placed on the table's overlay of the insert, a projection that stays observed because the table models no bulb. "
				+ ("A reset assembly hides this socket in the underside photo." if address in (18, 19, 25) else "The underside photo shows a socket at the insert."))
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
				"notes": "Ball Return Gate: lets one ball out of the trough into the shooter lane. The lamp driver switches playfield transistor Q1 (2N5875), which fires the coil on wire 211; fuse F11, 1 A slow-blow. The position is assembly callout 10 of the factory drawing at the shooter lane. The table's release kicker is a stand-in 0.09 further up and is not used."},
				wiring={"board": "A3 driver board", "drive_connection": "A3J3-25", "drive_wire": "100", "driver_transistor": "Q13", "power_wire": "255", "nominal_voltage_v": 24, "voltage_type": "dc"}, spatial=drawn("coil.ball-release.effect", callouts))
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
			d.update(physical={"notes": note}, spatial=na("virtual" if complement or mirror else "unused"))
		result.append(d)
	d = device("gi.playboard-illumination", "Playboard Illumination via Tilt Relay", "gi", GI, 0, refs=(MANUAL, CORE))
	d.update(physical={"location": "playfield", "part_number": "#44", "notes": "The 6.3 V AC playfield illumination (wire 066) runs through a normally closed contact of relay T, so it is lit at all times except during a tilt; it includes one bulb in each pop bumper. PinMAME publishes it as the reverse of lamp 1 in physical output mode only; the binary callback stays 0. The sheet leaves the number of bulbs blank, so no socket positions are given."},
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
		("trough", "Outhole, Three-Ball Trough and Ball Release", "kicker", "C-18638 and C-20607", ["coil.outhole-kicker", "coil.ball-release"], [55, 50, 51], "A drained ball closes switch 55 and solenoid 9 lifts it into the trough. Balls roll to the release end: switch 50 is the first position and switch 51 the third, so 51 is closed only with all three balls home. The Ball Release coil on lamp output 12 lets one ball into the shooter lane, where the player launches it with a manual plunger. In the drain run the ROM fired solenoid 9, reset the three banks and pulsed lamp 12 again."),
		("ball-save", "Left Outlane Ball Saver", "kicker", "B-21001", ["relay.ball-save"], [42], "A player-operated kickback. The ROM pulses solenoid 4, relay B latches itself and lights the two left outlane lamps. While B is on, the green button on the left cabinet side fires the ball saver coil (A-4893) at the bottom of the left outlane and throws the ball back up. The kick opens the normally closed ON BALL SAVE switch, which releases B, so each arming gives one kick. The coil, its button, the ON BALL SAVE switch and the two lamps have no public address, so a table must build this circuit itself. The retained table lights the lamps after solenoid 4 and clears them when switch 51 closes, but never fires its kicker, so do not copy that part."),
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


def build() -> dict[str, Any]:
	facts, callouts = load_json(ROOT / FACTS), load_json(ROOT / CALLOUT_SEED)
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Devil's Dare", "manufacturer": "Gottlieb", "year": 1982, "kind": "physical_pinball", "model_number": "670", "ipdb_id": 673, "opdb_id": "GrNkY-MDbn2",
			"playfield": {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": prov(TABLE, status="observed")}},
		"controller": {"platform": "pinmame.gts80", "hardware_generation": "0x200000000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {"address_enumeration": "validated", "catalog_identity": "validated", "display_inventory": "validated", "mechanisms": "validated", "physical_wiring": "validated",
			"recreation_knowledge": "validated", "runtime_observation": "observed", "semantic_naming": "validated", "spatial_placement": "observed", "variant_coverage": "validated"}},
		"drivers": driver_records(facts), "inputs": input_devices(facts, callouts), "outputs": output_devices(facts, callouts), "displays": displays(), "mechanisms": [], "relationships": [],
		"sources": source_records(facts), "knowledge": {"path": KNOWLEDGE, "status": "partial"}, "conflicts": [],
	}
	definition["mechanisms"] = mechanisms(definition)
	outputs = {(d["binding"]["group"], d["binding"]["device"]): d["id"] for d in definition["outputs"]}
	for a in range(44, 48):
		definition["relationships"].append({"id": f"relationship.inverted-lamp-{a}-{a + 4}", "kind": "inverted", "source": outputs[LAMP, a], "destination": outputs[LAMP, a + 4], "provenance": prov(CORE)})
	definition["relationships"].append({"id": "relationship.lamp-1-solenoid-11", "kind": "direct", "source": outputs[LAMP, 1], "destination": outputs[SOL, 11], "provenance": prov(CORE, RUNTIME)})
	drawing_callouts.apply_to_definition(definition, callouts, CALLOUTS)
	return definition


def callout_check(definition: dict[str, Any]) -> dict[str, Any]:
	seed = load_json(ROOT / CALLOUT_SEED)
	return drawing_callouts.summary(seed, drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition)), CALLOUT_SEED, digest(ROOT / CALLOUT_SEED))


def callout_sentence(check: dict[str, Any]) -> str:
	return (f"A check against the manual's two location drawings validates {check['validated']} of the {check['checked']} table placements it covers. Every callout was read "
		f"independently of the table, each page was fitted on its own control points, and a placement validates only when its callout lands within 0.07 normalized twice: under that control fit, and under a fit of the page's other callouts (`{check['seed']}`).")


def spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	facts = load_json(ROOT / FACTS)
	devices = definition["inputs"] + definition["outputs"] + definition["displays"]
	placements = [p for d in devices for p in d.get("spatial", {}).get("placements", [])]
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "coverage_status": "partial",
		"coordinate_convention": "Player view: x runs from 0 at the left to 1 at the right, y from 0 at the rear to 1 at the apron.",
		"normalization": {"left": 0, "top": 0, "right": WIDTH, "bottom": HEIGHT, "formula": "round(x/1116,6), round(y/2186,6)"},
		"sources": facts["external_inputs"], "table_points": facts["table_points"], "drawing_callout_check": callout_check(definition),
		"placement_count": len(placements), "validated_placements": sum(p["provenance"]["status"] == "validated" for p in placements),
		"projections": {
			"lamps": "Each controlled playfield lamp sits on the table's textured overlay of its insert, or on the bumper centre for lamp 16. The table renders no bulb there, so the socket under the insert is a projection and stays observed. The underside photo supports 35 of them (see the photo excerpt).",
			"coils": "Drop bank resets use the middle target of their bank and the two hole kickers use their hole. They mark where the mechanism acts, not a coil centre.",
			"drawing": "The outhole kicker and the ball release have no real part in the table, so their positions are measured on the factory assembly drawing (callouts 11 and 10), accurate to about 0.03.",
			"photo": "Both trough switches and the playfield tilt contact are measured on the retained underside photo, fitted on three pop bumper coils, three flipper pivots and six rollover slots.",
			"outhole": "Switch 55 uses the table's drain as a stand-in and stays observed.",
		},
		"not_socket_evidence": ["GI_1 to GI_18: the table shows 18 illumination bulbs, but the manual leaves the count blank and no source confirms their sockets", "BallSaveA, BallSaveB and xLBallSaver: script-driven lights for lamps without a public address", "xL50, xL51 and xL55: trough status lights on the table's apron"],
		"unplaced": [d["id"] for d in devices if d.get("availability", "used") in ("used", "optional") and "spatial" not in d],
		"blockers": [
			"The controlled lamps are projected onto their inserts. The underside photo shows 35 of the 41 sockets, none more than 0.035 from its insert; the sockets of lamps 18, 19 and 25 are hidden behind reset assemblies and the three of lamp 16 sit inside the pop bumpers. The photo was read by the curator with the insert positions known, so it supports the placements without validating them.",
			"The playfield illumination has no bulb count in the manual. The underside photo shows its bare supply wire and some sockets, but bulbs mounted from above cannot be counted there, so its sockets are unplaced.",
			"The two trough switches and the playfield tilt contact are measured on one underside photo, outside or at the edge of its control points, and no independent source confirms the exact spots.",
			"The top drop bank reset lies 0.005 from its assembly callout under the page's control fit, but the four other callouts on that page sit too close together to confirm it independently, so it stays observed.",
			"The rollunder, the two ten point switches, the upper left kicking rubber contact, the outhole switch, the outhole kicker and the ball release have positions that no independent source confirms.",
		],
		"promotion_decision": "Stay partial. Addresses, wiring, displays, mechanisms and rules are settled; the open requirement is the validated position of every fitted socket and switch.",
	}


def render_report(report: dict[str, Any]) -> str:
	check = report["drawing_callout_check"]
	lines = ["# Devil's Dare spatial evidence", "", "Status: **partial**. " + report["coordinate_convention"], "",
		f"{report['placement_count']} placements: {report['validated_placements']} validated ({check['validated']} of {check['checked']} checked against the factory location drawings), the rest observed. Object coordinates and source hashes are in the companion JSON.", "", "## Projections", ""]
	lines += [f"- **{key.capitalize()}:** {value}" for key, value in report["projections"].items()]
	lines += ["", "## Not used as socket evidence", ""] + [f"- {x}." for x in report["not_socket_evidence"]]
	lines += ["", "## Remaining blockers", ""] + [f"- {x}" for x in report["blockers"]]
	lines += ["", "## Devices without a position", ""] + [f"- `{x}`" for x in report["unplaced"]]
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
	definition = build()
	report = spatial_report(definition)
	note = (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8")
	if note.count("{CALLOUT_CHECK}") != 1:
		raise RuntimeError("the knowledge note seed needs one callout check placeholder")
	return {DEFINITION: canonical_bytes(definition), REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8"),
		KNOWLEDGE: note.replace("{CALLOUT_CHECK}", callout_sentence(report["drawing_callout_check"])).encode("utf-8")}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true")
	parser.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	if args.check == args.regenerate:
		parser.error("choose exactly one of --check and --regenerate")
	if (ROOT / READY).exists():
		raise RuntimeError("author-ready artifact exists; refusing to overwrite it")
	verify_external_inputs()
	for name, data in artifacts().items():
		path = ROOT / name
		if args.check:
			if not path.is_file() or path.read_bytes() != data:
				raise RuntimeError(f"curation drift: {name}")
		else:
			path.parent.mkdir(parents=True, exist_ok=True)
			path.write_bytes(data)
	print("Devil's Dare curator check passed" if args.check else DEFINITION)


if __name__ == "__main__":
	main()

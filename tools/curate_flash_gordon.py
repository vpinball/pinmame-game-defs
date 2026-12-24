#!/usr/bin/env python3
"""Deterministic curator for Bally Flash Gordon (1981).

Regenerates the definition, its knowledge note and its spatial audit report from the tables below and
the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check`` refuses
drift and never writes; ``--regenerate`` writes. Generation never reads the external evidence roots;
``tests/test_flash_gordon.py`` rechecks the seeds against them when they are present.

Five facts here look like tidy-ups and are not:

- the printed solenoid numbers are the ROM's self-test order, not public addresses; the printed switch
  numbers are public addresses;
- public 12 is the lower right side target and 15 the upper one. The playfield sheet prints the two the
  other way round, and the retained table's objects sw12 and sw15 are named after that sheet;
- the retained table's lights L10 and L58, and L15 and L31, stand at each other's inserts;
- public 100 has no lamp. The two rollover buttons at the top left, which the retained table lights from
  it, are on the general illumination;
- the prototype sets flashgdp and flashgp2 belong to another machine record.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402

MACHINE_ID = "bally.flash-gordon.1980"
SLUG = "flash-gordon-1980"
PROTOTYPE_ID = "bally.flash-gordon-prototype.1981"
PROTOTYPE_SLUG = "flash-gordon-prototype-1981"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
PROTOTYPE_PATH = ROOT / "machines" / "partial" / "bally" / f"{PROTOTYPE_SLUG}.json"
PROTOTYPE_KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{PROTOTYPE_SLUG}.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
PHOTO_SEED_PATH = SEEDS / f"{SLUG}-photo-register.json"
EXCERPT_SEED_PATH = SEEDS / f"{SLUG}-excerpts.json"
AUX_SCAN_PATH = SEEDS / f"{SLUG}-auxiliary-lamp-scan.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / f"{SLUG}-knowledge.md"
PROTOTYPE_KNOWLEDGE_SOURCE_PATH = SEEDS / f"{PROTOTYPE_SLUG}-knowledge.md"
RUNTIME_SUMMARY = f"evidence/runtime/by35/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "f17369b57ca2683db4d6ad2e0ee228ef8e156325"
PROFILE_COMMITTED_AT = "2026-12-24T13:39:06Z"
MANUAL_NAME = "Flash Gordon Bally 1981 English Manual.pdf"
MANUAL_ITEM = "arcademanual_Flash_Gordon_Bally_1981_English_Manual"
MANUAL_SHA = "179536aa00448188602ce0ac7e7d5c729b8649f8638358b4b4c9a065c2adb63a"
IPDB_PAGE_SHA = "3e9479e36f3cb4887ef2132dd8651e8b344dabf21263cb4e506cc3afdf3ddde5"
TABLE_SHA = "b2c5ea9eac7e4b7b6cf8f81809482b3d31ee9f1cb23a8242df0e7c2bf2790b0e"
SCRIPT_SHA = "e440f644ee509f392aa2340f652918144728bd8fe6f306eec7b5ed6441d10c2c"
SCAN_TABLE_SHA = "b0ef30034ba83150cd9777bf920d024c88d8a57b4a958d984b0ed73ca3899a1b"
SCAN_SHA = "479762fb4549e6a7d0a22549bf4d081858dc9bb78b2c73b955baab52173b085a"
EXTRACTION_FILE_COUNT = 1447
EXTRACTION_BYTE_COUNT = 168438120

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by35"
S_IPDB = "ipdb.874"
S_MANUAL = "manual.bally.flash-gordon.1980"
S_TABLE = "vpx-table.flash-gordon-2-0"
S_SCRIPT = "vpx-script.flash-gordon-2-0"
S_SCAN = "vpx-table.flash-gordon-1-0"
S_RUNTIME = "runtime.flash-gordon.harness"
S_AUX_SCAN = "rom-static.flash-gordon.auxiliary-lamp-loop"
S_BARE = "photo.flash-gordon.underside-pinside-8475719"
S_SOCKETS_A = "photo.flash-gordon.underside-pinside-8455388"
S_SOCKETS_B = "photo.flash-gordon.underside-pinside-6060267"
S_WIRED_A = "photo.flash-gordon.underside-pinside-8440889"
S_WIRED_B = "photo.flash-gordon.underside-pinside-6037272"
S_TOPSIDE = "photo.flash-gordon.topside-pinside-4529901"
S_LIT_FRONT = "photo.flash-gordon.lit-pinside-8552584"
S_LIT_BUMPERS = "photo.flash-gordon.lit-pinside-8663711"
# Register page -> source of its picture. The frame page is a scan that an older table carries.
PAGE_SOURCES = {
	"playfield-scan": S_SCAN,
	"underside-bare": S_BARE,
	"underside-a-front": S_SOCKETS_A,
	"underside-a-rear": S_SOCKETS_A,
	"underside-a-wired": S_WIRED_A,
	"underside-b-front": S_SOCKETS_B,
	"underside-b-rear": S_SOCKETS_B,
	"underside-b-wired": S_WIRED_B,
	"topside": S_TOPSIDE,
}

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
REGISTER = playfield_register.evaluate(PHOTO_SEED, {name: (item["x"], item["y"]) for name, item in OBJECTS.items()})
OPENING_OBJECTS = {name for opening in PHOTO_SEED["table_checks"]["openings"] for name in opening["objects"]}


def check_table_points(seed: dict = PHOTO_SEED, objects: dict = OBJECTS) -> dict[str, float]:
	"""How far every table object used for a placement lies from the same part on the bare playfield scan.

	Raises when an object is farther than the seed's limit from its part, or when an object that stands in
	a larger opening lies outside that opening.
	"""
	checks = seed["table_checks"]
	page = seed["pages"]["playfield-scan"]
	width, height = page["image"]["width"], page["image"]["height"]
	offsets = {}
	for name, read in checks["objects"].items():
		x, y = page["reads"][read]["pixel"]
		offset = playfield_register.distance((objects[name]["x"], objects[name]["y"]), (x / width, y / height))
		if offset > checks["limit"]:
			raise ValueError(f"{name}: the table object lies {offset:.4f} from {read} on the playfield scan")
		offsets[name] = round(offset, 4)
	for opening in checks["openings"]:
		left, top, right, bottom = opening["pixel_box"]
		for name in opening["objects"]:
			if not (left / width <= objects[name]["x"] <= right / width and top / height <= objects[name]["y"] <= bottom / height):
				raise ValueError(f"{name}: the object lies outside {opening['read']} on the playfield scan")
	return offsets


TABLE_OFFSETS = check_table_points()


def check_measured_inside(seed: dict = PHOTO_SEED, register: dict = REGISTER) -> None:
	"""Refuse a position whose own measurement is an extrapolation.

	A read on the bare playfield scan is in the frame itself. A read on a photograph must lie inside
	the hull of that photograph's controls, without the controls at the measured part.
	"""
	points = {name: (item["x"], item["y"]) for name, item in OBJECTS.items()}
	for name, item in seed["positions"].items():
		page = seed["pages"][item["page"]]
		if page.get("frame") == "table":
			continue
		here = register["positions"][name]["x"], register["positions"][name]["y"]
		corners = []
		for control in page["controls"]:
			if "object" in control:
				target = points[control["object"]]
			else:
				frame = seed["pages"][control["page"]]
				(x, y), size = frame["reads"][control["read"]]["pixel"], frame["image"]
				target = x / size["width"], y / size["height"]
			if playfield_register.distance(target, here) >= playfield_register.HOLD_OUT:
				corners.append(tuple(control["pixel"]))
		if not playfield_register.inside(tuple(page["reads"][item["read"]]["pixel"]), playfield_register.hull(corners)):
			raise ValueError(f"{name}: measured outside the controls of {item['page']}")


check_measured_inside()


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def numbered_aliases(kind: str, number: int) -> list[tuple[str, object]]:
	"""The PinMAME address and the legacy spellings of it, with and without leading zeros."""
	return [(f"pinmame.{kind}", number), *((f"vpe-legacy.{kind}", value) for value in dict.fromkeys((f"{number}", f"{number:02d}", f"{number:03d}")))]


def placement(placement_id: str, role: str, point: tuple[float, float], *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov("validated", *refs)}


def from_table(placement_id: str, role: str, obj: str, *refs: str) -> dict:
	"""A table object that ``check_table_points`` has compared with the bare playfield scan."""
	if obj not in TABLE_OFFSETS and obj not in OPENING_OBJECTS:
		raise ValueError(f"{obj} has no check on the playfield scan")
	return placement(placement_id, role, (OBJECTS[obj]["x"], OBJECTS[obj]["y"]), S_TABLE, S_SCAN, S_MANUAL, *refs)


def bank_centre(placement_id: str, *objects: str) -> dict:
	"""The mean position of a target bank, for the coil that resets it."""
	parts = [from_table(placement_id, "effect", obj) for obj in objects]
	point = tuple(round(sum(part[axis] for part in parts) / len(parts), 6) for axis in ("x", "y"))
	return placement(placement_id, "effect", point, S_TABLE, S_SCAN, S_MANUAL)


def measured(placement_id: str, role: str, key: str, *refs: str) -> dict:
	item = REGISTER["positions"][key]
	pages = [item["page"], *(check["page"] for check in PHOTO_SEED["positions"][key]["checks"] if "page" in check)]
	return placement(placement_id, role, (item["x"], item["y"]), *(PAGE_SOURCES[page] for page in pages), *refs)


def located(*placements: dict) -> dict:
	return {"status": "validated", "placements": list(placements)}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

STROBE_WIRES = ("51", "70", "93", "53", "31")
RETURN_WIRES = ("54", "63", "57", "78", "60", "56", "65", "52")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = {0: "15", 1: "65", 2: "20", 5: "25", 6: "27", 7: "30"}
CAPACITORS = {1, 2, 4, 12, 15, 24, 28, 37, 39, 40}
CABINET = {6: "cabinet.credit-button", 9: "cabinet.coin-door", 10: "cabinet.coin-door", 11: "cabinet.coin-door", 16: "cabinet.slam-tilt"}
QUANTITY = {1: 4, 2: 3, 5: 2, 7: 3, 16: 2, 29: 2, 35: 2, 36: 2}

# public -> (device id without prefix, label, type, printed function)
SWITCHES = {
	1: ("left-and-right-rollover-buttons", "2 Left & Right Rollover Buttons", "button", "2 LEFT & RIGHT R.O. BUTTONS"),
	2: ("shooter-lane-rollover-buttons", "3 Shooter Lane Rollover Buttons", "button", "3 SHOOTER LANE R.O. BUTTONS"),
	3: ("top-single-drop-target", "Top Single Drop Target", "leaf", "TOP SINGLE DROP TARGET"),
	4: ("shooter-lane-rollover", "Shooter Lane Rollover", "leaf", "SHOOTER LANE ROLLOVER"),
	5: ("drop-target-50-point-rebound", "Drop Target 50 Point Rebound", "leaf", "DROP TARGET 50 POINT REB. (2)"),
	6: ("credit-button", "Credit Button", "button", "CREDIT BUTTON"),
	7: ("tilt", "Tilt", "tilt", "TILT (3)"),
	8: ("outhole", "Outhole", "leaf", "OUTHOLE"),
	9: ("coin-chute-3-right", "Coin Chute III (Right)", "leaf", "COIN III (RIGHT)"),
	10: ("coin-chute-1-left", "Coin Chute I (Left)", "leaf", "COIN I (LEFT)"),
	11: ("coin-chute-2-middle", "Coin Chute II (Middle)", "leaf", "COIN II (MIDDLE)"),
	12: ("right-side-lower-target", "Right Side Lower Target", "leaf", "LOWER RIGHT SIDE TARGET"),
	13: ("flipper-feed-lane-right", "Flipper Feed Lane (Right)", "leaf", "FLIP FEED LANE (RIGHT)"),
	14: ("flipper-feed-lane-left", "Flipper Feed Lane (Left)", "leaf", "FLIP FEED LANE (LEFT)"),
	15: ("right-side-upper-target", "Right Side Upper Target", "leaf", "UPPER RIGHT SIDE TARGET"),
	16: ("slam", "Slam Tilt", "leaf", "SLAM (2)"),
	17: ("four-drop-target-a-bottom", '4 Drop Target "A" (Bottom)', "leaf", '4 DROP TARGET "A" (BOTTOM)'),
	18: ("four-drop-target-b", '4 Drop Target "B"', "leaf", '4 DROP TARGET "B"'),
	19: ("four-drop-target-c", '4 Drop Target "C"', "leaf", '4 DROP TARGET "C"'),
	20: ("four-drop-target-d-top", '4 Drop Target "D" (Top)', "leaf", '4 DROP TARGET "D" (TOP)'),
	21: ("three-drop-target-top", "3 Drop Target (Top)", "leaf", "1 DROP TARGET (TOP)"),
	22: ("three-drop-target-middle", "3 Drop Target (Middle)", "leaf", "2 DROP TARGET (MIDDLE)"),
	23: ("three-drop-target-bottom", "3 Drop Target (Bottom)", "leaf", "3 DROP TARGET (BOTTOM)"),
	24: ("top-target", "Top Target", "leaf", "TOP TARGET"),
	25: ("first-in-line-drop-target", "1st In-Line Drop Target", "leaf", "1st INLINE DROP TARGET"),
	26: ("second-in-line-drop-target", "2nd In-Line Drop Target", "leaf", "2nd INLINE DROP TARGET"),
	27: ("third-in-line-drop-target", "3rd In-Line Drop Target", "leaf", "3rd INLINE DROP TARGET"),
	28: ("in-line-back-target", "In-Line Back Target", "leaf", "INLINE BACK TARGET"),
	29: ("ten-point-rebound", "10 Point Rebound", "leaf", "10 POINT REBOUND (2)"),
	30: ("saucer", "Saucer", "leaf", "SAUCER"),
	31: ("right-outlane", "Right Outlane", "leaf", "RIGHT OUTLANE"),
	32: ("left-outlane", "Left Outlane", "leaf", "LEFT OUTLANE"),
	33: ("right-spinner", "Right Spinner", "leaf", "RIGHT SPINNER"),
	34: ("left-spinner", "Left Spinner", "leaf", "LEFT SPINNER"),
	35: ("right-slingshot", "Right Slingshot", "leaf", "RIGHT SLINGSHOT"),
	36: ("left-slingshot", "Left Slingshot", "leaf", "LEFT SLINGSHOT"),
	37: ("top-thumper-bumper", "Top Thumper Bumper", "leaf", "TOP THUMPER BUMPER"),
	39: ("right-thumper-bumper", "Right Thumper Bumper", "leaf", "RIGHT THUMPER BUMPER"),
	40: ("left-thumper-bumper", "Left Thumper Bumper", "leaf", "LEFT THUMPER BUMPER"),
}
# The retained table names its two side targets after the playfield sheet, which has them the wrong way round.
SWITCH_OBJECTS = {
	**{number: (f"sw{number}",) for number in (3, 4, 13, 14, *range(17, 29), 30, 31, 32, 33, 34)},
	1: ("sw1a", "sw1b", "sw1c", "sw1d"), 2: ("sw2a", "sw2b", "sw2c"), 8: ("Drain",), 12: ("sw15",), 15: ("sw12",),
	37: ("Bumper3",), 39: ("Bumper2",), 40: ("Bumper1",),
}
# Address -> placement id suffix -> measured position.
MEASURED_SWITCHES = {
	5: {".1": "switch.5.top-bank", ".2": "switch.5.left-bank"},
	7: {"": "switch.7"},
	29: {".1": "switch.29.upper", ".2": "switch.29.left"},
	35: {"": "switch.35.rear", ".2": "switch.35.front"},
	36: {"": "switch.36.rear", ".2": "switch.36.front"},
}
_SUPER = "It also advances the lower level (super) bonus."
_MINI = "It also advances the upper level (mini) bonus."
SWITCH_NOTES = {
	1: "Four star rollover buttons on one address: two at the top of the right ramp (the first two placements, lamps 47 and 65) and two in the lane at the top left (the last two, lit by the general illumination). They advance the upper level (mini) bonus. The manual says they do so only after the three-target bank has been completed; in the run the ROM counted each closure, also before.",
	2: "Three star rollover buttons in the curved lane at the top right, from front to rear, with lamps 113, 97 and 81. The ROM answers with coil 9, which raises the single drop target.",
	3: f"One drop target at the rear of the upper level, by the end of the curved lane. Hitting it advances the upper level (mini) bonus by two steps and lights the shooter lane for the lower level bonus: the five rollover button lamps 47, 65, 81, 97 and 113 then blink. Coil 12 pulls it down and coil 9 raises it, so a recreation has to close and open this switch with the coils.",
	4: "The rollover in the shooter lane. The ROM answers with coil 12, which pulls the single drop target down; in the run it did not while that target (3) was down already. The manual has the lit lane collect the lower level bonus.",
	5: "Two leaf contacts in parallel: one behind the three-target bank and one behind the left four-target bank, each in a side arm of the bank's slot. A closure scores and drives nothing.",
	6: "On the coin door side of the cabinet wiring (CREDIT RESET). With a credit and the ball in the outhole it starts a game.",
	7: (
		"Three contacts on one address. The cabinet sheet draws the plumb bob and the roll cage (ball tilt) in parallel on wires 58 and 27. "
		"The placement is the third contact, the weighted blade stack screwed under the playfield panel at the front right. In play a closure dropped the flipper relay (19), lit TILT (61) and ended the ball."
	),
	8: "The ball rests here between balls. Close it when the ball drains and open it when the outhole kicker (7) has served it. In the run the ROM counted the drain as the end of the ball only after another playfield switch had closed.",
	12: f"The front one of the two fixed targets on the right side; its insert (10) is orange, the colour of left target A. The playfield sheet prints this address \"RIGHT SIDE UPPER TARGET\". The self-test table and Figure V call it the lower one, and so do the return wires on a machine's underside (wire 78 on the front target, 65 on the rear one) and the lamp that the ROM lights. {_SUPER}",
	13: f"The right return lane, with the yellow insert (26), the colour of left target B. {_SUPER}",
	14: f"The left return lane, with the blue insert (42), the colour of left target C. {_SUPER}",
	15: f"The rear one of the two fixed targets on the right side; its insert (58) is white, the colour of left target D. The playfield sheet prints this address \"RIGHT SIDE LOWER TARGET\", against every other source; see the lower target (12). {_SUPER}",
	16: "The manual counts two slam switches: one on the coin door and one in the cabinet, each with its own diode, on this address.",
	**{number: f"Target {name} of the left four-target bank, front to rear A to D, with the {colour} insert (lamp {lamp}). It stays down until coil 1 raises the whole bank. {_SUPER}" for number, name, colour, lamp in ((17, "A", "orange", 9), (18, "B", "yellow", 25), (19, "C", "blue", 41), (20, "D", "white", 57))},
	**{number: f"The {name} target of the upper level bank, with arrow {arrow} (lamp {lamp}) in front of it. It stays down until coil 2 raises the whole bank. {_MINI}" for number, name, arrow, lamp in ((21, "rear", 1, 8), (22, "middle", 2, 24), (23, "front", 3, 40))},
	24: "The fixed target at the top. It advances the upper level bonus. After the second completed bank it collects that bonus (lamp 62), and after the third it scores the special (63): in the run the knocker (6) fired.",
	25: "The first of the three in-line drop targets, the one at the front. A ball reaches the next one only when this one is down. It stays down until coil 3 raises the bank.",
	26: "The second in-line drop target. It lights 2X (lamp 7). It stays down until coil 3 raises the bank.",
	27: "The third in-line drop target. It lights 3X (lamp 23) and the extra ball at the back target (30). It stays down until coil 3 raises the bank.",
	28: "The fixed target behind the three in-line drop targets. With lamp 30 lit it gives the extra ball: in the run lamps 11 and 43 came on and 30 went out.",
	29: "Two leaf contacts in parallel behind rebound rubbers: one at the left edge of the upper level and one at the left side beside the foot of the left ramp. A closure scores 10 points and drives nothing.",
	30: "The two-way kick-out hole at the front edge of the upper level. Hold the switch closed until coil 4 (down) or 8 (up) fires.",
	31: "The right outlane. It scores the lit special (15). The manual gives it two bonus steps at all times.",
	32: "The left outlane. It scores the lit special (31). The manual gives it two bonus steps at all times.",
	33: "The rollunder spinner at the foot of the right ramp. Lamp 35 lights its value.",
	34: "The rollunder spinner at the foot of the left ramp. Lamp 51 lights its value.",
	35: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 15 on a closure.",
	36: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 14 on a closure.",
	37: "The ROM fires coil 13 on a closure.",
	39: "The ROM fires coil 11 on a closure.",
	40: "The ROM fires coil 10 on a closure.",
}


def matrix_wiring(number: int) -> dict:
	strobe, row = divmod(number - 1, 8)
	if number in CABINET:
		return {
			"board": "MPU A4 (AS-2962-24)", "control_connection": f"A4J3-{strobe + 2}", "control_wire": CABINET_STROBE_WIRES[strobe],
			"return_connection": f"A4J3-{row + 9}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	return {
		"board": "MPU A4 (AS-2962-24)", "control_connection": f"A4J2-{strobe + 1}", "control_wire": STROBE_WIRES[strobe],
		"return_connection": f"A4J2-{row + 8}", "return_wire": RETURN_WIRES[row],
	}


def sid(number: int) -> str:
	return f"switch.{SWITCHES[number][0]}"


def switch_spatial(number: int) -> dict:
	device = sid(number)
	if number in CABINET:
		return not_applicable("cabinet_or_service", S_MANUAL)
	if number in MEASURED_SWITCHES:
		extra = (S_WIRED_A,) if number == 29 else ()
		return located(*(measured(f"{device}.sensor{suffix}", "sensor", key, S_MANUAL, *extra) for suffix, key in MEASURED_SWITCHES[number].items()))
	objects = SWITCH_OBJECTS[number]
	suffixes = [""] if len(objects) == 1 else [f".{index}" for index in range(1, len(objects) + 1)]
	extra = (S_WIRED_A, S_WIRED_B) if number in (12, 15) else ()
	return located(*(from_table(f"{device}.sensor{suffix}", "sensor", obj, *extra) for suffix, obj in zip(suffixes, objects)))


def matrix_switch(number: int) -> dict:
	_, label, switch_type, printed = SWITCHES[number]
	notes = [SWITCH_NOTES[number]] if number in SWITCH_NOTES else ["On the coin door."]
	if number in CAPACITORS:
		notes.append("The playfield sheet draws a .05 MFD capacitor across this contact.")
	notes.append(f'The manual prints "{printed}" for self-test number {number:02d}, and the ROM\'s switch test shows {number} while the host closes this address.')
	physical: dict = {"switch_type": switch_type, "location": "Cabinet or coin door" if number in CABINET else "Playfield", "notes": " ".join(notes)}
	if number in QUANTITY:
		physical["quantity"] = QUANTITY[number]
	refs = [S_MANUAL, S_RUNTIME, S_PROFILE]
	if number in SWITCH_OBJECTS or number in MEASURED_SWITCHES:
		refs.append(S_SCRIPT)
	return {
		"id": sid(number), "label": label, "kind": "switch", **({"roles": [CABINET[number]]} if number in CABINET else {}),
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(*numbered_aliases("switch", number), ("manual.self-test", f"{number:02d}")),
		"normally_closed": False, "availability": "used", "physical": physical, "wiring": matrix_wiring(number),
		"provenance": prov("validated", *refs), "spatial": switch_spatial(number),
	}


def unused_switch(number: int) -> dict:
	notes = (
		"The self-test table prints no description for number 38, and the playfield sheet draws the position without a label. The ROM's switch test still shows 38 when the address is closed."
		if number == 38 else
		"Flash Gordon wires five switch columns: the playfield sheet draws ST0-ST4, the cabinet sheet ST0 and ST1, and the manual's switch table ends at 40. Nothing is behind PinMAME's sixth column on this machine."
	)
	return {
		"id": f"switch.unused-matrix-position-{number}", "label": f"Unused Switch Matrix Position {number}", "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(*numbered_aliases("switch", number), *((("manual.self-test", "38"),) if number == 38 else ())), "availability": "unused",
		"physical": {"notes": notes},
		"provenance": prov("validated", S_MANUAL, S_CORE, S_PROFILE), "spatial": not_applicable("unused", S_MANUAL),
	}


SERVICE_SWITCHES = {
	-7: ("switch.diagnostic-7", "Self Test Switch", "used", "The push button inside the coin door. The cabinet sheet wires it from A4J3-1 (wire 10) to A3J2-7 (wire 31). Presses step the ROM through the lamp, display, solenoid, sound and switch tests and then the bookkeeping positions.", (S_MANUAL, S_CORE, S_RUNTIME)),
	-6: ("switch.diagnostic-6", "MPU Push Button S33 (CPU Diagnostic)", "optional", "The push button S33 on the MPU module A4 in the back box. The manual has it set the bookkeeping register on display to zero (PDF page 7) and the high score level on display to '00' (PDF page 13); the coin chute 3 switch does the same. Pinned by35.c raises the processor's NMI line from this input (BY35_SWCPUDIAG), the line that S33 pulls on the module. No retained run presses it.", (S_CORE, S_MANUAL)),
	-5: ("switch.diagnostic-5", "Sound Diagnostic Line", "optional", "The self-test input of the Squawk & Talk module (BY35_SWSOUNDDIAG in pinned by35.h), not an operator control of the game.", (S_CORE,)),
}


def service_switch(number: int) -> dict:
	device, label, availability, notes, refs = SERVICE_SWITCHES[number]
	return {
		"id": device, "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(("pinmame.switch", number)),
		"roles": ["service.self-test" if number == -7 else "service.diagnostic"], "normally_closed": False, "availability": availability, "physical": {"switch_type": "button" if number == -7 else "other", "notes": notes},
		"provenance": prov("validated", S_PROFILE, *refs), "spatial": not_applicable("cabinet_or_service", S_CORE),
	}


FLIPPER_BUTTONS = {
	82: ("switch.right-flipper-button", "Right Flipper Button", "right", (45, 46), "A3J2-1 (wire 10)"),
	84: ("switch.left-flipper-button", "Left Flipper Button", "left", (47, 48), "A3J2-2 (wire 20)"),
}
FLIPPER_COLUMN = {81: "lower right end of stroke", 83: "lower left end of stroke", 85: "upper right end of stroke", 86: "upper right button", 87: "upper left end of stroke", 88: "upper left button"}


def flipper_column_switch(number: int) -> dict:
	item = {"kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(*numbered_aliases("switch", number))}
	if number in FLIPPER_BUTTONS:
		device, label, side, outputs, pin = FLIPPER_BUTTONS[number]
		return {
			**item, "id": device, "label": label, "normally_closed": False, "availability": "used", "roles": [f"flipper.lower.{side}.button"],
			"physical": {
				"switch_type": "button", "location": "Cabinet side",
				"notes": (
					f"The {side} cabinet button is not in the switch matrix. The cabinet sheet wires it to the solenoid driver at {pin}, and a contact of the flipper enable relay (19) passes it to the coil. "
					f"PinMAME reads it on its flipper column: while the relay is up, holding {number} raised {outputs[0]} and {outputs[1]} in play, and after a tilt it raised nothing. The ROM never sees it."
				),
			},
			"provenance": prov("validated", S_CORE, S_PROFILE, S_MANUAL, S_RUNTIME), "spatial": not_applicable("cabinet_or_service", S_MANUAL),
		}
	extra = " The third flipper has no button of its own: a contact on the right flipper switches it." if number == 86 else ""
	return {
		**item, "id": f"switch.flipper-column-{number}", "label": f"Unused Flipper Column Position ({FLIPPER_COLUMN[number]})", "availability": "unused",
		"physical": {"notes": f"PinMAME's generic flipper column keeps a bit for the {FLIPPER_COLUMN[number]}. This driver declares only FLIP_SW(FLIP_L), so nothing reads or sets it.{extra}"},
		"provenance": prov("validated", S_CORE, S_PROFILE), "spatial": not_applicable("unused", S_CORE),
	}


# ----------------------------------------------------------------------------------------------
# Option switches
# ----------------------------------------------------------------------------------------------

_CHUTE = "Bit {bit} of the five switches that set credits per coin for {chute}; the manual's table lists the settings."
_MEMORY = "ON: {on} OFF: {off}"
# number -> (label, what each position does)
DIPS = {
	**{n: (f"Coin chute 1 (hinge side) credits per coin, bit {n}", _CHUTE.format(bit=n, chute="coin chute 1, on the hinge side (S1-S5)")) for n in range(1, 6)},
	6: ("Saucer 10,000 at the start", "ON: the saucer's 10K light is on at the start of a game. OFF: it is not; the first completed left bank lights it."),
	7: ("Saucer values on the next ball", "ON: a lit saucer value comes on again for the next ball. OFF: it does not."),
	8: ("Saucer 2X and 3X arrows on the next ball", "ON: a lit arrow comes on again for the next ball. OFF: it does not."),
	**{n: (f"Coin chute 3 (right side) credits per coin, bit {n - 8}", _CHUTE.format(bit=n - 8, chute="coin chute 3, on the right side (S9-S13)")) for n in range(9, 14)},
	14: ("Outlane specials on the next ball", "ON: a lit special comes on again for the next ball. OFF: it does not."),
	15: ("Top target special on the next ball", "ON: a lit special comes on again for the next ball. OFF: it does not."),
	16: ("2X to 5X bonus on the next ball", "ON: a lit multiplier comes on again for the next ball. OFF: it does not."),
	**{n: (f"Coin chute 2 (center) credits per coin, bit {n - 16}", f"Bit {n - 16} of S17-S20, which set credits per coin for the center chute. All off gives the same credits as chute 1.") for n in range(17, 21)},
	21: ("Game-over voice", "ON: the voice says \"Emperor Ming Awaits\" while no game is played. OFF: no voice."),
	22: ("Side target and feed lane lights on the next ball", "ON: the lit lights of the two side targets and the two flipper feed lanes come on again for the next ball. OFF: they do not."),
	23: ("Four drop target lights on the next ball", "ON: the lit lights of the left bank come on again for the next ball. OFF: they do not."),
	24: ("Top 1-2-3 arrows on the next ball", "ON: a lit arrow of the upper level bank comes on again for the next ball. OFF: it does not."),
	25: ("Maximum credits, bit 1", "With S26: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	26: ("Maximum credits, bit 2", "With S25: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	27: ("Credit display", "ON: the credits are displayed. OFF: they are not."),
	28: ("Match feature", "ON: a match number is drawn at the end of the game. OFF: no match."),
	29: ("Replays per game", "ON: all replays earned are collected. OFF: one replay per player per game."),
	30: ("In-line extra ball", "ON: one extra ball per ball. OFF: one per game."),
	31: ("Balls per game, bit 1", "With S32: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
	32: ("Balls per game, bit 2", "With S31: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
}


def dip_switch(number: int) -> dict:
	label, notes = DIPS[number]
	return {
		"id": f"dip.option-switch-{number}", "label": label, "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")), "availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
		"provenance": prov("validated", S_MANUAL, S_PROFILE, S_CORE), "spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [matrix_switch(number) for number in SWITCHES]
	items.extend(unused_switch(number) for number in (38, *range(41, 49)))
	items.extend(service_switch(number) for number in SERVICE_SWITCHES)
	items.extend(flipper_column_switch(number) for number in range(81, 89))
	items.sort(key=lambda item: item["binding"]["device"])
	items.extend(dip_switch(number) for number in range(1, 33))
	return items


# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

FLIPPER_FEED = {"power_connection": "A2J1-7", "power_wire": "60, ahead of the 1 A playfield fuse", "nominal_voltage_v": 43, "voltage_type": "dc"}
PLAYFIELD_FEED = {"power_connection": "A2J1-7", "power_wire": "60, then 30 behind the 1 A playfield fuse", "nominal_voltage_v": 43, "voltage_type": "dc"}
CABINET_FEED = {"power_connection": "A2J2-4", "power_wire": "40", "nominal_voltage_v": 43, "voltage_type": "dc"}

# public -> (device id without prefix, label, self-test number, transistor, connection, wire, part, feed, notes)
COILS = {
	1: ("four-drop-target-reset", "4 Drop Target Reset", 6, "Q2", "A3J1-3", "67", "NO-26-1900", PLAYFIELD_FEED, "It raises all four targets of the left bank (17-20). In the run it fired after the fourth target had fallen and at every serve. It is placed at the middle of the bank."),
	2: ("three-drop-target-reset", "3 Drop Target Reset", 7, "Q1", "A3J1-2", "18", "NO-26-1900", PLAYFIELD_FEED, "It raises all three targets of the upper level bank (21-23). In the run it fired after the third target had fallen and at every serve. It is placed at the middle of the bank."),
	3: ("in-line-drop-target-reset", "In-Line Drop Target Reset", 8, "Q5", "A3J2-10", "81", "NO-26-1900", PLAYFIELD_FEED, "It raises all three in-line targets (25-27). In the runs it fired only when a ball was served, so the bank stays down for the rest of the ball. It is placed at the middle of the bank."),
	4: ("saucer-kick-down", "Saucer Kick Down", 3, "Q6", "A3J2-11", "80", "AO-29-2100", PLAYFIELD_FEED, "One of the saucer's two coils. It kicks the ball down to the left side of the left thumper bumper (manual, PDF page 40). The back box sheet prints wire 75 on this pin, the playfield sheet 80."),
	6: ("knocker", "Knocker", 2, "Q3", "A3J2-5", "85", "AR-26-1200", CABINET_FEED, "Screwed to the cabinet, not to the playfield. In the runs it fired for the top target special and for the outlane special, and three times at the end of a game whose score beat the high score to date."),
	7: ("outhole-kicker", "Outhole Kicker", 1, "Q4", "A3J1-5", "95", "AN-26-1200", PLAYFIELD_FEED, "It serves the ball from the outhole to the shooter lane."),
	8: ("saucer-kick-up", "Saucer Kick Up", 4, "Q8", "A3J5-10", "85", "AO-27-1300", PLAYFIELD_FEED, "The saucer's other coil. It kicks the ball up across the upper level towards the single drop target (manual, PDF page 40)."),
	9: ("single-drop-target-reset", "Single Drop Target Reset", 5, "Q13", "A3J5-12", "80", "AO-27-1300", PLAYFIELD_FEED, "It raises the single drop target (3). In the runs it fired when the ball rolled over one of the three shooter lane buttons (2)."),
	10: ("left-thumper-bumper", "Left Thumper Bumper", 9, "Q14", "A3J5-11", "78", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (40)."),
	11: ("right-thumper-bumper", "Right Thumper Bumper", 10, "Q9", "A3J5-9", "71", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (39)."),
	12: ("single-drop-target-pull-down", "Single Drop Target Pull Down", 11, "Q10", "A3J5-15", "74", "CE-31-2000", PLAYFIELD_FEED, "It pulls the single drop target (3) down; it is the only target the ROM can lower. In the runs it fired at every serve, at the end of a ball and, while the target was up, when the ball rolled over the shooter lane rollover (4)."),
	13: ("top-thumper-bumper", "Top Thumper Bumper", 12, "Q12", "A3J5-13", "67", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (37)."),
	14: ("left-slingshot", "Left Slingshot", 13, "Q11", "A3J5-14", "83", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 36. It is placed at the kicker's own slot, the middle one of the three."),
	15: ("right-slingshot", "Right Slingshot", 14, "Q16", "A3J5-8", "18", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 35. It is placed at the kicker's own slot, the middle one of the three."),
	18: ("coin-lockout", "Coin Lockout Door", 15, "Q19", "A3J2-8", "36", "FO-36-7000", CABINET_FEED, "On the coin door. The ROM holds it energized, and in the runs dropped it for a moment when it served a ball and while it counted a bonus."),
	19: ("k1-flipper-enable-relay", "K1 Relay (Flipper Enable)", 16, "Q15", None, None, None, None, "The relay K1 on the solenoid driver module itself, in the back box. Its two contacts pass the flipper buttons to the flipper coils. It is up during play and dropped with a tilt and at game over."),
}
CABINET_COILS = {6: "cabinet.knocker", 18: "cabinet.coin-door", 19: "cabinet.relay"}
COIL_OBJECTS = {4: "sw30", 7: "Drain", 8: "sw30", 9: "sw3", 10: "Bumper1", 11: "Bumper2", 12: "sw3", 13: "Bumper3"}
COIL_BANKS = {1: ("sw17", "sw18", "sw19", "sw20"), 2: ("sw21", "sw22", "sw23"), 3: ("sw25", "sw26", "sw27")}


def did(address: int) -> str:
	return f"device.{COILS[address][0]}"


def coil_output(address: int) -> dict:
	_, label, test, transistor, connection, wire, part, feed, notes = COILS[address]
	device = did(address)
	physical: dict = {"location": "Coin door" if address == 18 else "Cabinet" if address == 6 else "Solenoid driver module A3, back box" if address == 19 else "Playfield", "notes": notes}
	if part:
		physical["part_number"] = part
	wiring = {"board": "Solenoid driver A3 (AS-2518-22)", "driver_transistor": transistor}
	if connection:
		wiring |= {"drive_connection": connection, "drive_wire": wire, **feed}
	if address in COIL_BANKS:
		spatial = located(bank_centre(f"{device}.effect", *COIL_BANKS[address]))
	elif address in (14, 15):
		spatial = located(measured(f"{device}.effect", "effect", f"solenoid.{address}", S_MANUAL))
	elif address in COIL_OBJECTS:
		spatial = located(from_table(f"{device}.effect", "effect", COIL_OBJECTS[address]))
	else:
		spatial = not_applicable("cabinet_or_service", S_MANUAL)
	return {
		"id": device, "label": label, "kind": "relay" if address == 19 else "coil", **({"roles": [CABINET_COILS[address]]} if address in CABINET_COILS else {}),
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(*numbered_aliases("coil", address), ("manual.self-test", f"{test:02d}")), "availability": "used",
		"physical": physical, "wiring": wiring, "provenance": prov("validated", S_MANUAL, S_RUNTIME, S_SCRIPT, S_PROFILE), "spatial": spatial,
	}


# public -> (device id, label, transistor, pins, what the runs show)
SPARE_DRIVERS = {
	5: ("device.unused-solenoid-output-5", "Unused Solenoid Output 5", "Q7", "A3J2-12", "The ROM's solenoid test never fires it and no retained run shows it."),
	17: ("device.unused-continuous-output-17", "Unused Continuous Output 17", "Q17", "A3J5-7", "The ROM's solenoid test never fires it. The retained runs show it only in the moment at power-up when all four continuous outputs come on together."),
	20: ("device.unused-continuous-output-20", "Unused Continuous Output 20", "Q18", "A3J2-15, A3J5-3 and A3J3-9", "The ROM's solenoid test never fires it. The retained runs show it only in the moment at power-up when all four continuous outputs come on together."),
}


def unused_coil(address: int) -> dict:
	device, label, transistor, pins, shown = SPARE_DRIVERS[address]
	return {
		"id": device, "label": label, "kind": "coil", "binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(*numbered_aliases("coil", address)), "availability": "unused",
		"physical": {"notes": f"A spare driver: {transistor} runs to {pins}, printed N/U. {shown}"},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME), "spatial": not_applicable("unused", S_MANUAL),
	}


_PAIR = "PinMAME raises its flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left; neither one reports a winding or the end-of-stroke contact."


def flipper_output(address: int) -> dict:
	side = "right" if address < 47 else "left"
	button = 82 if side == "right" else 84
	base = {"binding": {"group": "pinmame.output.solenoid", "device": address}, "aliases": aliases(*numbered_aliases("coil", address)), "availability": "used"}
	if address in (45, 47):
		return {
			**base, "id": f"device.{side}-flipper-duplicate-state", "label": f"{side.title()} Flipper Duplicate State", "kind": "virtual",
			"physical": {"notes": f"{_PAIR} The retained script binds its lower flippers to 46 and 48 and ignores this one."},
			"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME), "spatial": not_applicable("virtual", S_CORE),
		}
	pin, wire, drive, drive_wire = ("A3J2-1", "10", "A3J1-9", "70") if side == "right" else ("A3J2-2", "20", "A3J1-8", "40")
	places = [measured("device.left-flipper.effect", "effect", "flipper.left", S_SCRIPT)] if side == "left" else [
		measured("device.right-flipper.effect.1", "effect", "flipper.right", S_SCRIPT), measured("device.right-flipper.effect.2", "effect", "flipper.upper-right", S_SCRIPT)]
	extra = "" if side == "left" else (
		" It moves two flippers. The upper right flipper's coil is fed from the lower right one's line through a normally open contact (wire 85) that the right flipper closes, so it follows the right flipper and has no output of its own."
	)
	return {
		**base, "id": f"device.{side}-flipper", "label": "Left Flipper" if side == "left" else "Right Flipper and Upper Right Flipper", "kind": "coil",
		"physical": {
			"location": "Playfield", "part_number": "AQ-25-500/34-4500", "quantity": len(places),
			"notes": (
				f"Not a driver transistor: the {side} cabinet button closes {pin} (wire {wire}) and the flipper enable relay (19) passes it to {drive} (wire {drive_wire}). Each coil has a power and a hold winding, with a normally closed end-of-stroke contact across the hold winding. "
				f"PinMAME publishes {address} while the {side} button ({button}) is held and the relay is up.{extra} {_PAIR}"
			),
		},
		"wiring": {"board": "Flipper circuit switched by relay K1 on A3", "control_connection": pin, "control_wire": wire, "drive_connection": drive, "drive_wire": drive_wire, **FLIPPER_FEED},
		"provenance": prov("validated", S_MANUAL, S_CORE, S_PROFILE, S_SCRIPT, S_RUNTIME), "spatial": located(*places),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (device id without prefix, label, SCR, connector pin, wire, function printed in the connector table)
LAMPS = {
	1: ("1k-mini-bonus", "1K Mini Bonus", "Q14", "J1-18", "58", "1K MINI BONUS"),
	2: ("5k-mini-bonus", "5K Mini Bonus", "Q12", "J1-19", "60", "5K MINI BONUS"),
	3: ("9k-mini-bonus", "9K Mini Bonus", "Q13", "J1-17", "57", "9K MINI BONUS"),
	4: ("1k-super-bonus", "1K Super Bonus", "Q8", "J1-23", "12", "1K MINI BONUS"),
	5: ("5k-super-bonus", "5K Super Bonus", "Q9", "J1-14", "54", "5K SUPER BONUS"),
	6: ("9k-super-bonus", "9K Super Bonus", "Q10", "J1-15", "13", "9K SUPER BONUS"),
	7: ("2x-bonus", "2X Bonus", "Q11", "J1-16", "90", "2X BONUS"),
	8: ("first-drop-target-arrow", "#1 Drop Target Arrow", "Q4", "J1-28", "78", "#1 DROP TAR. ARW."),
	9: ("four-drop-target-a-bottom", '4 Drop Target "A" (Bottom)', "Q1", "J1-24", "50", '4 DROP TAR "A" (bottom)'),
	10: ("right-side-lower-target", "Right Side Lower Target", "Q2", "J1-25", "75", "RT. SIDE LWR TAR."),
	11: ("shoot-again", "Shoot Again", "Q3", "J2-21", "47", "SHOOT AGAIN"),
	12: ("10k-saucer", "10K Saucer", "Q7", "J1-27", "53", "10K SAUCER"),
	13: ("ball-in-play", "Ball in Play", "Q16", "J2-22", "62", "BALL IN PLAY"),
	14: ("top-thumper-bumper", "Top Thumper Bumper", "Q5", "J2-16", "34", "TOP THUM. BUMP."),
	15: ("right-outlane-special", "Right Outlane Special", "Q6", "J2-14", "12", "RT. OUT SPECIAL"),
	17: ("2k-mini-bonus", "2K Mini Bonus", "Q29", "J1-1", "41", "2K MINI BONUS"),
	18: ("6k-mini-bonus", "6K Mini Bonus", "Q27", "J1-9", "43", "6K MINI BONUS"),
	19: ("10k-mini-bonus", "10K Mini Bonus", "Q28", "J1-8", "51", "10K MINI BONUS"),
	20: ("2k-super-bonus", "2K Super Bonus", "Q35", "J1-3", "45", "2K SUPER BONUS"),
	21: ("6k-super-bonus", "6K Super Bonus", "Q34", "J1-2", "52", "6K SUPER BONUS"),
	22: ("10k-super-bonus", "10K Super Bonus", "Q22", "J1-10", "23", "10K SUPER BONUS"),
	23: ("3x-bonus", "3X Bonus", "Q26", "J1-7", "34", "3X BONUS"),
	24: ("second-drop-target-arrow", "#2 Drop Target Arrow", "Q25", "J1-6", "25", "#2 DROP TAR. ARW."),
	25: ("four-drop-target-b", '4 Drop Target "B"', "Q24", "J1-5", "48", '4 DROP TAR. "B"'),
	26: ("flipper-feed-lane-right", "Flipper Feed Lane (Right)", "Q17", "J1-11", "65", "FLIPPER FEED LANE (RT.)"),
	27: ("match", "Match", "Q23", "J2-8", "70", "MATCH"),
	28: ("20k-saucer", "20K Saucer", "Q21", "J1-12", "61", "20K SAUCER"),
	29: ("high-score-to-date", "High Score to Date", "Q15", "J2-23", "97", "HIGH SCORE TO DATE"),
	30: ("in-line-drop-target-extra-ball", "In-Line Drop Target Extra Ball", "Q18", "J2-20", "98", "IN-LINE DROP TAR. X-BALL"),
	31: ("left-outlane-special", "Left Outlane Special", "Q19", "J2-15", "23", "LFT. OUT SPECIAL"),
	33: ("3k-mini-bonus", "3K Mini Bonus", "Q36", "J3-26", "43", "3K MINI BONUS"),
	34: ("7k-mini-bonus", "7K Mini Bonus", "Q38", "J3-25", "36", "7K MINI BONUS"),
	35: ("right-spinner", "Right Spinner", "Q44", "J3-19", "67", "RT. SPINNER"),
	36: ("3k-super-bonus", "3K Super Bonus", "Q49", "J3-17", "13", "3K SUPER BONUS"),
	37: ("7k-super-bonus", "7K Super Bonus", "Q48", "J3-16", "25", "7K SUPER BONUS"),
	38: ("50k-mini-bonus", "50K Mini Bonus", "Q37", "J3-23", "98", "50K MINI BONUS"),
	39: ("4x-bonus", "4X Bonus", "Q32", "J3-27", "40", "4X BONUS"),
	40: ("third-drop-target-arrow", "#3 Drop Target Arrow", "Q20", "J1-13", "96", "#3 DROP TAR. ARW."),
	41: ("four-drop-target-c", '4 Drop Target "C"', "Q42", "J3-21", "30", '4 DROP TAR. "C"'),
	42: ("flipper-feed-lane-left", "Flipper Feed Lane (Left)", "Q41", "J3-20", "64", "FLIPPER FEED LANE (LEFT)"),
	43: ("same-player-shoots-again", "Same Player Shoots Again", "Q40", "J3-22", "23", "SAME PLAYER S.A."),
	44: ("extra-ball-saucer", "Extra Ball Saucer", "Q39", "J3-24", "72", "X-BALL SAUCER"),
	45: ("game-over", "Game Over", "Q33", "J2-11", "95", "GAME OVER"),
	46: ("30k-saucer", "30K Saucer", "Q30", "J2-6", "85", "30K SAUCER"),
	47: ("lower-top-right-rollover-button", "Lower Top Right Rollover Button", "Q31", "J2-2", "20", "LOWER TOP RT. R.O. BUTTON"),
	49: ("4k-mini-bonus", "4K Mini Bonus", "Q57", "J3-1", "10", "4K MINI BONUS"),
	50: ("8k-mini-bonus", "8K Mini Bonus", "Q50", "J3-12", "21", "8K MINI BONUS"),
	51: ("left-spinner", "Left Spinner", "Q51", "J3-15", "53", "LEFT SPINNER"),
	52: ("4k-super-bonus", "4K Super Bonus", "Q54", "J3-11", "20", "4K SUPER BONUS"),
	53: ("8k-super-bonus", "8K Super Bonus", "Q55", "J3-9", "15", "8K SUPER BONUS"),
	54: ("100k-super-bonus", "100K Super Bonus", "Q60", "J3-3", "81", "100K SUPER BONUS"),
	55: ("5x-bonus", "5X Bonus", "Q59", "J3-4", "14", "5X BONUS"),
	56: ("4x-three-drop-target", "4X 3 Drop Target", "Q58", "J3-2", "95", "4X 3 DROP TAR."),
	57: ("four-drop-target-d-top", '4 Drop Target "D" (Top)', "Q56", "J3-10", "91", '4 DROP TAR. "D" (top)'),
	58: ("right-side-upper-target", "Right Side Upper Target", "Q46", "J3-18", "56", "RT. SIDE UP'R TAR."),
	59: ("credit-indicator", "Credit Indicator", "Q52", "J3-13", "35", "CREDIT INDICATOR"),
	60: ("5x-four-drop-target", "5X 4 Drop Target", "Q53", "J3-14", "84", "5X 4 DROP TAR."),
	61: ("tilt", "Tilt", "Q47", "J2-10", "35", "TILT"),
	62: ("top-target-collect-bonus", "Top Target Collect Bonus", "Q43", "J2-7", "91", "TOP TAR. COL. B'NUS"),
	63: ("top-target-special", "Top Target Special", "Q45", "J2-1", "60", "TOP TAR. SPECIAL"),
	65: ("upper-top-right-rollover-button", "Upper Top Right Rollover Button", "Q1", "J2-7", "10", "UPPER TOP RT. R.O. BUTTON"),
	66: ("flash-gordon-letter-group-1", "1 Flash Gordon", "Q2", "J2-4", "15", "1 FLASH GORDON"),
	67: ("flash-gordon-letter-group-4", "4 Flash Gordon", "Q3", "J2-8", "51", "4 FLASH GORDON"),
	68: ("face-of-ming-lower", "Face of Ming (lower pair)", "Q4", "J2-10", "80", "FACE OF MING"),
	69: ("3x-15-second-clock", "3X 15 Second Clock", "Q5", "J2-9", "54", "3X 15 SECOND CLOCK"),
	81: ("top-shooter-alley-rollover-button", "Top Shooter Alley Rollover Button", "Q8", "J2-14", "12", "TOP SHOOTER ALLEY R.O. BUTTON"),
	82: ("flash-gordon-letter-group-2", "2 Flash Gordon", "Q9", "J2-11", "18", "2 FLASH GORDON"),
	83: ("flash-gordon-letter-group-5", "5 Flash Gordon", "Q10", "J2-15", "52", "5 FLASH GORDON"),
	84: ("face-of-ming-upper", "Face of Ming (upper pair)", "Q11", "J2-18", "57", "FACE OF MING"),
	85: ("2x-15-second-clock", "2X 15 Second Clock", "Q12", "J2-17", "43", "2X 15 SECOND CLOCK"),
	97: ("middle-shooter-alley-rollover-button", "Middle Shooter Alley Rollover Button", "Q15", "J3-8", "13", "MIDDLE SHOOTER ALLEY R.O. BUTTON"),
	98: ("flash-gordon-letter-group-3", "3 Flash Gordon", "Q16", "J3-3", "20", "3 FLASH GORDON"),
	99: ("flash-gordon-letter-group-6", "6 Flash Gordon", "Q17", "J3-9", "53", "6 FLASH GORDON"),
	101: ("3x-saucer-arrow", "3X Saucer Arrow", "Q19", "J3-10", "25", "3X SAUCER ARROW"),
	113: ("lower-shooter-alley-rollover-button", "Lower Shooter Alley Rollover Button", "Q22", "J3-15", "14", "LOWER SHOOTER ALLEY R.O. BUTTON"),
	116: ("back-box-strobe", "Back Box Strobe", "Q25", "J3-18", "72", "BACK BOX STROBE"),
	117: ("2x-saucer-arrow", "2X Saucer Arrow", "Q26", "J3-17", "15", "2X SAUCER ARROW"),
}
LETTERS = {66: 1, 82: 2, 98: 3, 67: 4, 83: 5, 99: 6}
BACKBOX_LAMPS = {11, 13, 27, 29, 45, 61, 116, *LETTERS}
MING = {68: ("lamp.68.1", "lamp.68.2"), 84: ("lamp.84.1", "lamp.84.2")}
# The retained table's lights of these two pairs stand at each other's inserts; the top bumper's lamp is the bumper's.
LAMP_OBJECTS = {10: "L58", 58: "L10", 15: "L31", 31: "L15", 14: "Bumper3"}
# A second pin on the same SCR that the sheets print N/U.
NOT_USED_BRANCH = {11: "J1-26", 12: "J2-13", 27: "J1-4", 28: "J2-12", 43: "J2-9", 44: "J2-4", 59: "J2-5", 60: "J2-3"}
MINI_LADDER = (1, 17, 33, 49, 2, 18, 34, 50, 3, 19)
SUPER_LADDER = (4, 20, 36, 52, 5, 21, 37, 53, 6, 22)
_LETTER = "Letter circuit {n} of the six behind FLASH GORDON on the back box insert, two bulbs. The ROM flashed the six circuits during play and in attract mode."
_MING = "Both FACE OF MING circuits came on together when a ball was served. The sheets print the two circuits alike; which sockets belong to which is read from the bare bus wires between the sockets on two undersides and from the wire colours."
_SIDE_SWAP = "On the machine the {side} insert's socket carries wire {wire}, the colour the playfield sheet prints for this pin. The retained table has its lights L15 and L31 at each other's inserts."
_TARGET_SWAP = "The retained table's lights L10 and L58 stand at each other's inserts, because the table follows the playfield sheet's swapped names of the two targets."
_SAUCER = "The three saucer lights stay on together: after three completed left banks all of them were lit in the run. The manual gives the saucer 10K, 30K and 60K in turn, which are the sums of the lit lights 10K, 20K and 30K."
LAMP_NOTES = {
	**{lamp: f"Step {step} of the upper level bonus ladder (mini bonus)." for step, lamp in enumerate(MINI_LADDER, 1)},
	**{lamp: f"Step {step} of the lower level bonus ladder (super bonus)." for step, lamp in enumerate(SUPER_LADDER, 1)},
	4: "Step 1 of the lower level bonus ladder (super bonus). The connector table prints the pin \"1K MINI BONUS\", the same as lamp 1; the lamp driver sheet and the playfield sheet print it 1K SUPER BONUS, and the ROM lights it there.",
	38: "The upper level's 50,000: it lights when the three arrows 8, 24 and 40 are all lit.",
	54: "The lower level's 100,000: it lights when the left bank's four colours are lit and matched at the two side targets and the two feed lanes.",
	7: "The second in-line target lit it in play.", 23: "The third in-line target lit it in play.",
	39: "The manual lights it for the completed upper level bank when 3X is lit (option S16 keeps it).", 55: "The manual lights it for the completed left bank when 4X is lit.",
	56: "The insert by the upper level bank. It blinked in play once 3X was lit; the completed bank then makes 4X.", 60: "The insert by the left bank. The completed bank makes 5X once 4X is lit.",
	**{lamp: f"Arrow {arrow} in front of the upper level bank. It blinks until target {arrow} is hit while it is on, and then stays lit; all three light the 50,000 (38)." for arrow, lamp in ((1, 8), (2, 24), (3, 40))},
	**{lamp: f"The {colour} insert beside left target {name}. It blinks until the target is hit while it is on, and then stays lit." for lamp, name, colour in ((9, "A", "orange"), (25, "B", "yellow"), (41, "C", "blue"), (57, "D", "white"))},
	10: f"The orange insert at the front one of the two side targets. A closure of switch 12 lit it in play. {_TARGET_SWAP}",
	58: f"The white insert at the rear one of the two side targets. A closure of switch 15 lit it in play. {_TARGET_SWAP}",
	26: "The yellow insert in the right return lane. A closure of switch 13 lit it in play.", 42: "The blue insert in the left return lane. A closure of switch 14 lit it in play.",
	11: "The ROM drives it together with the playfield insert (43): both came on with the extra ball.",
	43: "The insert between the flippers. The ROM drives it together with the back box lamp (11): both came on with the extra ball.",
	12: f"The first completed left bank lit it in play. {_SAUCER}", 28: f"The second completed left bank lit it in play. {_SAUCER}", 46: f"The third completed left bank lit it in play. {_SAUCER}",
	44: "The fourth completed left bank lit it in play.",
	15: "The fifth completed left bank lit both outlane specials (15 and 31) in play, and the special put both out. " + _SIDE_SWAP.format(side="right", wire="12 (red and blue)"),
	31: "The fifth completed left bank lit both outlane specials (15 and 31) in play, and the special put both out. " + _SIDE_SWAP.format(side="left", wire="23 (dark blue and yellow)"),
	13: "Lit from the start of a game until game over.", 45: "Lit at game over and in attract mode.", 61: "The tilt lit it in play.",
	27: "It lights with the match number at the end of a game when option S28 is on. S28 was off in the retained runs, which never lit it on its own; its identity is the sheets' own label.",
	29: "It lights with the high score to date in attract mode.",
	14: "The first completed upper level bank lit it in play; the top bumper is then worth 5,000. It is the only one of the three bumper lamps that the ROM switches: the other two are on the general illumination.",
	30: "The third in-line target lit it in play. The back target (28) then gave the extra ball and put it out.",
	35: "The second completed left bank lit it in play.", 51: "The first completed left bank lit it in play.",
	59: "A bulb behind the credit window of the apron, at the front left. It lit when a coin or a special gave a credit.",
	62: "The second completed upper level bank lit it in play. The top target (24) then collected the upper level bonus and put it out.",
	63: "The third completed upper level bank lit it in play. The top target (24) then scored the special and put it out.",
	47: "In the front one of the two rollover buttons (1) at the top of the right ramp.", 65: "In the rear one of the two rollover buttons (1) at the top of the right ramp.",
	81: "In the rear one of the three shooter lane rollover buttons (2).", 97: "In the middle one of the three shooter lane rollover buttons (2).", 113: "In the front one of the three shooter lane rollover buttons (2).",
	**{lamp: _LETTER.format(n=n) for lamp, n in LETTERS.items()},
	68: f"The two sockets behind the front half of Ming's face. {_MING} The retained script lights all four sockets from this address.",
	84: f"The two sockets behind the rear half of Ming's face. {_MING} The retained script lights all four sockets from 68 and leaves this address out.",
	69: "The right one of the two clock inserts. It lit in play when the saucer scored the lit 3X arrow, and went out again when the time was over.", 85: "The left one of the two clock inserts. It runs for the 15 seconds of 2X playfield values.",
	101: "The arrow that points at the saucer for 3X. It lights with the 100,000 of the lower level.", 117: "The arrow that points at the saucer for 2X. It lights with the 50,000 of the upper level.",
	116: "Not a bulb: it fires the strobe module A13 (AS-2518-62), a flash tube in the middle of the back box insert. Pin 7 of the module goes to this output, and it has its own 115 VAC supply. IPDB says the strobe was removed during production, so not every machine has it.",
}
for _lamp in (47, 65, 81, 97, 113):
	LAMP_NOTES[_lamp] += " The five button lamps 47, 65, 81, 97 and 113 blink while the shooter lane is lit for the lower level bonus."
del _lamp


def lid(public: int) -> str:
	return f"lamp.{LAMPS[public][0]}"


def lamp_output(public: int) -> dict:
	_, label, transistor, pin, wire, printed = LAMPS[public]
	auxiliary = public > 64
	board, connection, sheet = ("Auxiliary lamp driver A9 (AS-2518-52)", f"A9{pin}", "auxiliary driver sheet") if auxiliary else ("Lamp driver A5 (AS-2518-23)", f"A5{pin}", "back box sheet")
	device = lid(public)
	backbox = public in BACKBOX_LAMPS
	notes = [LAMP_NOTES[public]]
	physical: dict = {"location": "Back box insert A1" if backbox else "Playfield"}
	refs: tuple[str, ...] = ()
	if backbox:
		spatial = not_applicable("cabinet_or_service", S_MANUAL)
	elif public in MING:
		refs = (S_SOCKETS_A, S_SOCKETS_B)
		spatial = located(*(measured(f"{device}.emitter.{index}", "emitter", key, S_MANUAL) for index, key in enumerate(MING[public], 1)))
	elif public == 59:
		spatial = located(measured(f"{device}.emitter", "emitter", "lamp.59", S_MANUAL))
	else:
		refs = (S_WIRED_A,) if public in (15, 31) else ()
		spatial = located(from_table(f"{device}.emitter", "emitter", LAMP_OBJECTS.get(public, f"L{public}"), *refs))
	if public in MING or public in LETTERS:
		physical["quantity"] = 2
	notes.append(f'SCR {transistor} drives {connection} (wire {wire}), printed "{printed}" on the {sheet}.')
	if public in NOT_USED_BRANCH:
		notes.append(f"The same SCR also reaches A5{NOT_USED_BRANCH[public]}, printed N/U.")
	physical["notes"] = " ".join(notes)
	item = {
		"id": device, "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(*numbered_aliases("lamp", public), ("manual.address", connection)), "availability": "used", "physical": physical,
		"wiring": {"board": board, "driver_transistor": transistor, "drive_connection": connection, "drive_wire": wire, "power_connection": "A2J3-11" if backbox else "A2J1-5", "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME, S_PROFILE, *(() if backbox or public in (84, 59) else (S_SCRIPT,)), *refs), "spatial": spatial,
	}
	if backbox:
		item["roles"] = ["cabinet.backglass"]
	return item


# The auxiliary board takes three of the four selector bits, so selectors 8-14 reach the outputs of 0-6 again. PinMAME keeps the fourth bit.
MIRROR_LAMPS = {number: number - 8 for first in (73, 89, 105, 121) for number in range(first, first + 7)}
_AT_POWER_UP = "The retained runs show it for a moment at power-up and never again."
_SPARE_NOTES = {
	**dict.fromkeys((86, 102, 118), _AT_POWER_UP),
	70: "The ROM pulses it all the time, in every run, because its lamp loop rests on this selector; that is not a lamp.",
	**dict.fromkeys((114, 115), "The ROM pulses it in bursts together with the display and strobe work of its lamp loop; that is not a lamp."),
	**dict.fromkeys((71, 87, 103, 119), "The ROM's lamp loop never strobes this selector, and no retained run shows the address."),
	100: (
		"The retained table lights the two rollover buttons at the top left from it. The machine does not: neither sheet gives the pin a wire, the playfield sheet draws no lamp on it, and the sockets of those two buttons hang on the bare bus wires of the general illumination on two undersides, with the red general illumination wire on them. "
		"The ROM lights the address in its lamp test only, never in play."
	),
}
UNUSED_LAMPS = {
	**{number: (f"SCR {transistor}, A9{pin}", _SPARE_NOTES[number]) for number, transistor, pin in (
		(70, "Q6", "J2-6"), (71, "Q7", "J2-5"), (86, "Q13", "J2-13"), (87, "Q14", "J2-12"), (100, "Q18", "J3-11"), (102, "Q20", "J3-7"), (103, "Q21", "J3-4"), (114, "Q23", "J3-12"), (115, "Q24", "J3-16"), (118, "Q27", "J3-14"), (119, "Q28", "J3-13"),
	)},
	**{number: (f"output 7 of the auxiliary decoder {chip}, which has no SCR and no pin", "The ROM's lamp loop never strobes this selector, and no retained run shows the address.") for number, chip in {72: "U2", 88: "U3", 104: "U4", 120: "U5"}.items()},
}


def unused_lamp(public: int) -> dict:
	where, notes = UNUSED_LAMPS[public]
	refs = (S_MANUAL, S_RUNTIME, S_AUX_SCAN, *((S_WIRED_A, S_SOCKETS_A, S_SOCKETS_B) if public == 100 else ()))
	return {
		"id": f"lamp.unused-auxiliary-output-{public}", "label": f"Unused Auxiliary Lamp Output {public}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(*numbered_aliases("lamp", public), *((("manual.address", where.split(", ")[1]),) if ", A9" in where else ())), "availability": "unused",
		"physical": {"notes": f"No lamp is fitted. It is {where}, printed N/U on the auxiliary driver sheet. {notes}"}, "provenance": prov("validated", *refs), "spatial": not_applicable("unused", S_MANUAL),
	}


def mirror_lamp(public: int) -> dict:
	twin = MIRROR_LAMPS[public]
	return {
		"id": f"lamp.unused-auxiliary-output-{public}", "label": f"Unused Mirror of Lamp {twin}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public}, "aliases": aliases(*numbered_aliases("lamp", public)), "availability": "unused",
		"physical": {"notes": (
			f"No output of its own. The auxiliary lamp driver brings three selector bits to its decoders, so on the board selector {(public - 1) % 16} drives the output of selector {(twin - 1) % 16}, public lamp {twin}. "
			"PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. No Flash Gordon program does: the only loop that writes lamp data to this board counts the selectors from 0 to 5, and all eight ROM sets carry the same two program ROMs at that place."
		)},
		"provenance": prov("validated", S_MANUAL, S_CORE, S_AUX_SCAN), "spatial": not_applicable("unused", S_MANUAL),
	}


# ----------------------------------------------------------------------------------------------
# General illumination
# ----------------------------------------------------------------------------------------------

ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."
GI_BUMPERS = {"left-thumper-bumper": "Bumper1", "right-thumper-bumper": "Bumper2"}


def general_illumination() -> dict:
	keys = sorted(key for key in PHOTO_SEED["positions"] if key.startswith("gi."))
	device = "gi.general-illumination"
	return {
		"id": device, "label": "Playfield General Illumination", "kind": "gi", "binding": {"group": "physical.output.gi", "device": 1}, "aliases": [], "availability": "used",
		"physical": {
			"location": "Playfield", "quantity": len(keys) + len(GI_BUMPERS),
			"notes": (
				f"{ILLUMINATION_NOTE} The playfield sheet prints no count. The {len(keys) + len(GI_BUMPERS)} sockets were counted on the undersides of two machines: every socket there belongs either to a switched lamp or to this list. "
				"Four of them stand in the outer slots of the slingshots beside the leaf contacts, two light the rollover buttons at the top left, one stands behind the top target, and two are the caps of the left and right thumper bumpers. The parts list prints #44 bulbs (E-125-22). The pins are those of the cabinet and power supply sheets; the playfield sheet numbers the same wires of this plug differently (10 on 8, 70 on 5, 40 on 2, 50 on 1)."
			),
		},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-4, A2J1-1", "power_wire": "10 (A2J1-4), 70 (A2J1-1)", "return_connection": "A2J1-6, A2J1-3", "return_wire": "40 (A2J1-6), 50 (A2J1-3)", "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_MANUAL, S_PROFILE, *PAGE_SOURCES.values(), S_LIT_FRONT, S_LIT_BUMPERS),
		"spatial": located(
			*(measured(f"{device}.{key.removeprefix('gi.')}", "emitter", key, *((S_LIT_FRONT,) if key.startswith("gi.sling-") else ())) for key in keys),
			*(from_table(f"{device}.{name}", "emitter", obj, S_LIT_BUMPERS) for name, obj in GI_BUMPERS.items()),
		),
	}


GI_STRINGS = (
	("gi.back-box", "Back Box General Illumination", 2, None, "Back box insert A1", "cabinet.backglass", "A2J4-8, A2J4-9", "10 (A2J4-8), 70 (A2J4-9)", "A2J4-1, A2J4-4", "50 (A2J4-1), 40 (A2J4-4)", "The back box sheet draws one lamp symbol for \"GEN ILL. LAMPS ( )\" and leaves the count blank."),
	("gi.coin-door", "Coin Door General Illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-6", "38", "A2J2-3", "41", "The cabinet sheet draws three lamps on the GEN. ILL. BUS."),
)


def illumination_string(device: str, label: str, number: int, quantity: int | None, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
	return {
		"id": device, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": number}, "aliases": [], "availability": "used", "roles": [role],
		"physical": {"location": location, **({"quantity": quantity} if quantity else {}), "notes": f"{drawn} {ILLUMINATION_NOTE}"},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_MANUAL, S_PROFILE), "spatial": not_applicable("cabinet_or_service", S_MANUAL),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in COILS]
	items.extend(unused_coil(address) for address in SPARE_DRIVERS)
	items.extend(flipper_output(address) for address in (45, 46, 47, 48))
	items.extend(lamp_output(public) for public in LAMPS)
	items.extend(unused_lamp(public) for public in UNUSED_LAMPS)
	items.extend(mirror_lamp(public) for public in MIRROR_LAMPS)
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers
# ----------------------------------------------------------------------------------------------


def mechanism(name: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": f"mech.{name}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *(refs or (S_MANUAL, S_SCRIPT, S_RUNTIME)))}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"four-bank-drop-target", "Left four-target bank", "drop_target_bank", [did(1)], [sid(n) for n in range(17, 21)],
			"Four drop targets on the left side of the lower level, A at the front to D at the rear. Each closes its switch when it falls and stays down; coil 1 raises all four together after the last one has fallen and at every serve. No coil lowers them. "
			"Each completed bank lights the next award: 1st the left spinner (51) and the saucer's 10K (12), 2nd the right spinner (35) and 20K (28), 3rd 30K (46), 4th the saucer's extra ball (44), 5th both outlane specials (15, 31). "
			"Each target has a coloured insert (9, 25, 41, 57); hitting a target while its insert is on keeps it lit, which is one half of the 100,000.", part="NO-26-1900",
		),
		mechanism(
			"three-bank-drop-target", "Upper level three-target bank", "drop_target_bank", [did(2)], [sid(n) for n in (21, 22, 23)],
			"Three drop targets on the left of the upper level, 1 at the rear to 3 at the front, each with an arrow in front of it (8, 24, 40). Coil 2 raises all three together after the last one has fallen and at every serve. No coil lowers them. "
			"The 1st completed bank lights the top bumper for 5,000 (14), the 2nd the top target to collect the upper level bonus (62), the 3rd the top target special (63).", part="NO-26-1900",
		),
		mechanism(
			"in-line-drop-target", "In-line bank and back target", "drop_target_bank", [did(3)], [sid(n) for n in (25, 26, 27, 28)],
			"Three drop targets one behind the other in a lane at the right side, so a ball has to take them in order, with a fixed target (28) behind them. The 2nd lights 2X (7), the 3rd 3X (23) and the extra ball at the back target (30). "
			"Coil 3 raises the three; in the runs it fired only at a serve, so the lane stays open for the rest of the ball.", part="NO-26-1900",
		),
		mechanism(
			"single-drop-target", "Single drop target", "drop_target_bank", [did(9), did(12)], [sid(3)],
			"One drop target at the rear of the upper level with two coils: 9 raises it and 12 pulls it down. The ROM pulls it down at a serve and when the ball passes the shooter lane rollover (4), and raises it when the ball rolls over a shooter lane button (2), so a plunged ball finds it down and it stands again behind the ball. "
			"Hitting it advances the upper level bonus by two steps and lights the shooter lane for the lower level bonus.",
		),
		mechanism(
			"centre-saucer", "Two-way saucer", "kicker", [did(4), did(8)], [sid(30)],
			"A kick-out hole at the front edge of the upper level with two coils. Coil 4 kicks the ball down to the left side of the left thumper bumper, coil 8 kicks it up across the upper level towards the single drop target. In the run three visits were answered by 4, 8 and 4. "
			"It scores the sum of its lit values (12, 28, 46), the extra ball (44) and starts the 2X or 3X clock (85, 69) when its arrow (117, 101) is lit. Keep switch 30 closed until one of the coils fires.",
		),
		mechanism(
			"outhole", "Outhole and shooter feed", "kicker", [did(7)], [sid(8)],
			"A one-ball game without a trough: the ball drains into the outhole and rests on switch 8. Coil 7 serves it to the shooter lane. At the end of the last ball the ROM leaves the ball in the outhole, where the next game expects it.",
		),
		mechanism(
			"thumper-bumpers", "Three thumper bumpers", "other", [did(10), did(11), did(13)], [sid(40), sid(39), sid(37)],
			"One at the rear of the upper level (top) and two on the lower level (left and right). Each skirt switch makes the ROM fire its own coil: 40 fires 10, 39 fires 11 and 37 fires 13. The ROM switches only the top bumper's lamp (14); the other two are lit with the general illumination.", part="AN-26-1200",
		),
		mechanism(
			"slingshots", "Two slingshots", "other", [did(14), did(15)], [sid(36), sid(35)],
			"The pair above the lower flippers, each with two leaf switches behind its rubber: 36 makes the ROM fire the left coil (14) and 35 the right (15). The two outer slots of each slingshot hold a leaf switch and a general illumination socket, the middle one the kicker.", part="AN-26-1200",
		),
		mechanism(
			"flippers", "Three flippers", "other", [did(19), "device.right-flipper", "device.left-flipper"], ["switch.right-flipper-button", "switch.left-flipper-button"],
			"Two lower flippers and an upper right one between the two levels. The buttons switch the coils directly through the relay K1 (19); the CPU does not see them. The upper right flipper is energized through a contact on the lower right one, so it follows it. The ROM raises K1 for play and drops it at a tilt and at game over.",
			part="AQ-25-500/34-4500",
		),
		mechanism(
			"rollover-buttons", "Star rollover buttons and shooter lane", "other", [], [sid(n) for n in (1, 2, 4)],
			"Two star buttons at the top of the right ramp and two at the top left share address 1; three in the curved lane at the top right share address 2. The rollover in the shooter lane (4) lowers the single drop target, the three buttons of address 2 raise it.",
		),
		mechanism(
			"colour-match", "Side targets and flipper feed lanes", "other", [], [sid(n) for n in (12, 15, 13, 14)],
			"The other half of the 100,000: the lower side target is orange like left target A, the right feed lane yellow like B, the left feed lane blue like C and the upper side target white like D. In the run each closure lit its insert (10, 26, 42, 58) and advanced the lower level bonus.",
		),
		mechanism(
			"top-target", "Top target", "other", [], [sid(24)],
			"A fixed target at the rear of the upper level. It advances the upper level bonus, collects it when 62 is lit and scores the special when 63 is lit.",
		),
		mechanism(
			"spinners", "Two rollunder spinners", "other", [], [sid(34), sid(33)],
			"One at the foot of each ramp. The left one is lit by the first completed left bank (51), the right one by the second (35). The runs do not measure their values.",
		),
		mechanism(
			"outlanes", "Outlanes", "other", [], [sid(32), sid(31)],
			"One on each side. The fifth completed left bank lights both specials (31 left, 15 right); in the run a special at one put out both.",
		),
		mechanism(
			"rebound-switches", "Rebound contacts", "other", [], [sid(5), sid(29)],
			"Two 50 point contacts (5) behind the two larger drop target banks and two 10 point contacts (29) behind rebound rubbers, each pair in parallel. They score and drive nothing.",
		),
	]


def relationships() -> list[dict]:
	return [
		{"id": f"rel.{SWITCHES[switch][0]}-energized-by-its-switch", "kind": "direct", "source": sid(switch), "destination": did(coil), "provenance": prov("validated", S_MANUAL, S_RUNTIME)}
		for switch, coil in ((37, 13), (39, 11), (40, 10), (35, 15), (36, 14))
	] + [
		{"id": f"rel.{side}-flipper-relay-gated", "kind": "relay_gated", "source": f"switch.{side}-flipper-button", "destination": f"device.{side}-flipper", "provenance": prov("validated", S_MANUAL, S_RUNTIME)}
		for side in ("left", "right")
	]


def displays() -> list[dict]:
	# segment_start is the start column of pinned by35games.c's dispBy7.
	items = [(f"display.player-{number}-score", f"Player {number} score, seven digits", 8 * (number - 1) + 1, 7) for number in range(1, 5)]
	items += [("display.credits", "Credits, two digits", 35, 2), ("display.ball-in-play", "Ball in play and match, two digits", 38, 2)]
	return [
		{"id": display_id, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width,
		 "provenance": prov("validated", S_CORE, S_MANUAL, S_RUNTIME), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL)}
		for index, (display_id, label, start, width) in enumerate(items)
	]


_SQUAWK = "Squawk & Talk sound board (SNDBRD_BY61), like flashgdn."
_VOCALIZER = "The Vocalizer and Sounds Plus boards (SNDBRD_BY56) instead of Squawk & Talk. IPDB says some early games had them. Only the sound hardware differs: the playfield, its addresses and the displays are the same."
_FREE_PLAY = "The program ROM U6 is the generic free-play ROM 7526fn; the game ROM U2 is that of flashgdn. Pinned driver.c dates it 10/08."


def drivers() -> list[dict]:
	rows = (
		("flashgdn", None, "Flash Gordon", "1981", "Bally", "identical", "The production ROM set and the reference for this definition; every retained run used it. Pinned by35games.c declares GEN_BY35, seven-digit displays (dispBy7), FLIP_SW(FLIP_L), eight extra lamp columns for the auxiliary lamp driver, and the Squawk & Talk sound board (SNDBRD_BY61). Pinned driver.c dates it 02/81."),
		("flashgda", "flashgdn", "Flash Gordon (Free Play)", "2004", "Bally / Oliver", "identical", f"{_SQUAWK} {_FREE_PLAY}"),
		("flashgdf", "flashgdn", "Flash Gordon (French)", "1981", "Bally", "identical", f"French speech. The program ROMs are those of flashgdn. {_SQUAWK}"),
		("flashgfa", "flashgdn", "Flash Gordon (French Free Play)", "2004", "Bally / Oliver", "identical", f"French speech. {_SQUAWK} {_FREE_PLAY}"),
		("flashgdv", "flashgdn", "Flash Gordon (Vocalizer Sound)", "1981", "Bally", "compatible", f"{_VOCALIZER} The program ROMs are those of flashgdn."),
		("flashgva", "flashgdn", "Flash Gordon (Vocalizer Sound Free Play)", "2004", "Bally / Oliver", "compatible", f"{_VOCALIZER} {_FREE_PLAY}"),
		("flashgvf", "flashgdn", "Flash Gordon (French Vocalizer Sound)", "1981", "Bally", "compatible", f"French speech. {_VOCALIZER} The program ROMs are those of flashgdn."),
		("flashgvffp", "flashgdn", "Flash Gordon (French Vocalizer Sound Free Play)", "2004", "Bally / Oliver", "compatible", f"French speech. {_VOCALIZER} {_FREE_PLAY}"),
	)
	return [
		{"id": driver, **({"clone_of": parent} if parent else {}), "description": description, "year": year, "manufacturer": manufacturer, "flags": 0, "physical_compatibility": compatibility, "variant_notes": notes}
		for driver, parent, description, year, manufacturer, compatibility, notes in rows
	]


# ----------------------------------------------------------------------------------------------
# Sources
# ----------------------------------------------------------------------------------------------


def excerpt_entries(source_id: str) -> list[dict]:
	entries = []
	for item in json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))["excerpts"]:
		if item["source"] != source_id:
			continue
		text, image = f"{item.get('file', item['name'])}.md", f"{item.get('image', item['name'])}.webp"
		entry = {
			"id": f"excerpt.flash-gordon.{item['name']}", "locator": item["locator"], "path": f"{EXCERPT_DIR}/{text}", "sha256": file_sha256(ROOT / EXCERPT_DIR / text),
			"method": item.get("method", "manual"), "transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"), "reviewed": True,
		}
		if item.get("image_derivation"):
			entry |= {"image": f"{EXCERPT_DIR}/{image}", "image_sha256": file_sha256(ROOT / EXCERPT_DIR / image), "image_derivation": item["image_derivation"]}
		entries.append(entry)
	return entries


PINSIDE = "https://pinside.com/pinball/forum/topic"
RESTORATION = f"{PINSIDE}/1981-bally-flash-gordon-restoration"
SHOP_OUT = f"{PINSIDE}/flash-gordon-a-shop-out-log"
CUSTOMIZATION = f"{PINSIDE}/bally-flash-gordon-restoration-and-customization"
# source id -> (topic, acquisition time, file, SHA-256, what the photograph shows)
PHOTO_RECORDS = {
	S_BARE: (RESTORATION, "2026-12-24T13:20:05Z", "underside-8475719.jpg", "113a87df9935087552484ffad25b6e3cf98dfd47da82ae10088f553de54ff621", "Photo in post 8475719: the stripped underside of a Flash Gordon playfield, square on, with every hole and slot open."),
	S_SOCKETS_A: (RESTORATION, "2026-12-24T13:20:04Z", "underside-8455388.jpg", "c63d2aaa904d227310e5bd74980805e12a65a638625d34f5870ea7035372d747", "Photo in post 8455388: the same machine's underside with its lamp sockets and their bare bus wires in place and the harness out."),
	S_WIRED_A: (RESTORATION, "2026-12-24T13:20:03Z", "underside-8440889.jpg", "61ee6d32a07ec28a1c4fee0c73a1e7ad2d81150dae4e1a8e99fdc5dd20646ebc", "Photo in post 8440889: the same machine's complete wired underside, with the wire colours."),
	S_SOCKETS_B: (SHOP_OUT, "2026-12-24T13:20:06Z", "underside-6060267.jpg", "a69d2926160f0ce0684e4b006e495302869cc18a9340ace601d3a1d1a0e63ef8", "Photo in post 6060267: another machine's underside with its lamp sockets and their bare bus wires in place and the harness out."),
	S_WIRED_B: (SHOP_OUT, "2026-12-24T13:20:07Z", "underside-6037272.jpg", "96bb7827e397e3ef7192dd065e453e00714fdd22b44a74cb91184553e821e337", "Photo in post 6037272: that machine's complete wired underside."),
	S_TOPSIDE: (CUSTOMIZATION, "2026-12-24T13:20:08Z", "topside-4529901.jpg", "d150032968c305f2f31a6cce14a0fc9a8f31a5c651ec61ca2900444115124647", "Photo in post 4529901: a third machine's playfield from above with its plastics off."),
	S_LIT_FRONT: (RESTORATION, "2026-12-24T13:20:10Z", "lit-8552584.jpg", "8711219e6a9cf74728fd17e6bf4d0f1bbc43d4f2322752bec991e34607d6e58a", "Photo in post 8552584: the first machine's playfield with only the front general illumination string connected. The four slingshot sockets are lit."),
	S_LIT_BUMPERS: (RESTORATION, "2026-12-24T13:20:11Z", "lit-8663711.jpg", "a5597cadb2a7fedd53a434f14c581370978ae444e9256c402543dcbdd1647e38", "Photo in post 8663711: the same playfield assembled and lit by the general illumination. The left and right bumpers are lit, the top one is dark."),
}


def photo_sources() -> list[dict]:
	return [
		{"id": source, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": sha256, "original_filename": name,
		 "locator": f"{shows} Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/pinside/{name}." + (f" The pixel reads and the fit are in tools/seeds/bally/{SLUG}-photo-register.json." if source in PAGE_SOURCES.values() else ""),
		 "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor"}
		for source, (uri, acquired, name, sha256, shows) in PHOTO_RECORDS.items()
	]


def sources() -> list[dict]:
	runtime = json.loads((ROOT / RUNTIME_SUMMARY).read_text(encoding="utf-8"))
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries flashgdn, flashgda, flashgdf, flashgfa, flashgdv, flashgva, flashgvf and flashgvffp; acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 1011-1117 (the eight drivers: INITGAME2 GEN_BY35, dispBy7, FLIP_SW(FLIP_L), 8 extra lamp columns, SNDBRD_BY61 or SNDBRD_BY56, and their program ROMs 834-23_2.732 with 720-52_6.732 or 7526fn.u6); src/wpc/driver.c lines 249-256 (ROM dates) and 257-258 (the two prototype sets, which run on other hardware); "
			 "src/wpc/by35.c and by35.h (lamp strobes, solenoid decoder, continuous outputs, diagnostic inputs -7 to -5, option switch defaults); src/wpc/core.c (core_updateSw: the flipper column and the flipper outputs 45-48). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "BSD-3-Clause for the BY35 driver files; PinMAME old MAME license for the unmarked core.c and driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by35 as last changed at the revision given: public ranges for switches, option switches, solenoids and lamps, and the profile-local identities 1-4 for general illumination, which no controller output drives", "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=874", "acquired_at": "2026-12-24T14:26:55Z", "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb874.html",
		 "locator": "IPDB machine id 874: Flash Gordon, Bally Manufacturing Corporation, manufactured February 1981, model 1215, MPU Bally AS-2518-35, 10,000 units (confirmed); design Claude Fernandez, art Kevin O'Connor. Read from the Internet Archive's capture https://web.archive.org/web/20261013114850id_/https://www.ipdb.org/machine.cgi?id=874",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_MANUAL, "kind": "manual", "uri": f"external:pinmame-manuals/by-machine/{MACHINE_ID}/archive-{MANUAL_ITEM}/{MANUAL_NAME}", "sha256": MANUAL_SHA, "original_filename": MANUAL_NAME, "acquired_at": "2026-08-07T00:16:20Z",
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 f"63-page scan of the Bally game #1215 instructions with schematics, Internet Archive item {MANUAL_ITEM} (https://archive.org/details/{MANUAL_ITEM}). PDF pages 7 and 13: bookkeeping and score levels, both with a use of push button S33; 8-9: features and scoring; 10-13: game adjustments; 22: solenoid and switch self-test tables; "
			 "23: Figure V; 25: parts list; 40: saucer vector drawing; 42-43: power supply W-1233; 44-45: cabinet W-1186-10; 46-47: playfield W-1192-26; 48-49: back box W-1187-26C; 54: back box insert; 55: auxiliary lamp driver W-1207-5C; 60-61: lamp driver W-1182-30; 62-63: solenoid driver W-1183-30."
		 ),
		 "license": "NOASSERTION", "attribution": f"Bally Manufacturing Corporation; scan hosted by the Internet Archive ({MANUAL_ITEM})", "excerpts": excerpt_entries(S_MANUAL)},
		*photo_sources(),
		{"id": S_AUX_SCAN, "kind": "rom_static_analysis", "uri": f"internal:{AUX_SCAN_PATH.relative_to(ROOT).as_posix()}", "revision": PINMAME_REVISION, "sha256": file_sha256(AUX_SCAN_PATH), "acquired_at": "2026-12-24T14:50:00Z",
		 "locator": (
			 "tools/by35_auxiliary_lamp_scan.py over the program ROMs of flashgdn, flashgda, flashgdf, flashgdv, flashgfa and flashgva, whose CRC32 it checks: the lamp interrupt's loop at $5114 strobes the auxiliary board with selectors 0-5 and is the only code that sends it lamp data. "
			 "Every other store to that strobe register belongs to the display strobe or to the start-up checks. flashgvf and flashgvffp were not at hand; pinned by35games.c gives them the same two program ROMs, by CRC32, as flashgdv and flashgva. acquired_at is when the result was generated"
		 ),
		 "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/flash-gordon-1980/extracted-vpxtool/script.vbs", "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": "2026-08-07T19:32:10Z",
		 "locator": "The retained table's embedded script: cGameName flashgdn (line 75), the solenoid callbacks (lines 230-250) and the lamp bindings (lines 2295-2491)", "license": "NOASSERTION", "attribution": "rothbauerw and bord"},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/flash-gordon-1980/source/Flash Gordon (Bally 1981) 2.0.vpx", "sha256": TABLE_SHA, "original_filename": "Flash Gordon (Bally 1981) 2.0.vpx", "known_working": True, "acquired_at": "2026-08-07T19:32:09Z",
		 "locator": (
			 f"Table version 2.0 by rothbauerw and bord, extracted with vpxtool into {EXTRACTION_FILE_COUNT} files and {EXTRACTION_BYTE_COUNT:,} bytes, listed with their digests in the retained extracted-vpxtool.manifest.json, SHA-256 {SEED['extraction_manifest_sha256']}; bounds {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. "
			 f"Every object used is frozen in tools/seeds/bally/{SLUG}-spatial.json."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "rothbauerw and bord"},
		{"id": S_SCAN, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/flash-gordon-1980/scan-table/Flash Gordon (Bally 1981).vpx", "sha256": SCAN_TABLE_SHA, "original_filename": "Flash Gordon (Bally 1981).vpx", "acquired_at": "2026-12-24T14:27:15Z",
		 "locator": f"rothbauerw's older table 1.0 of 2017. Only its picture FGPlayfield.png is used, a flat 2000 x 4096 scan of a bare production playfield with every hole, dimple and slot; it is retained beside the table at SHA-256 {SCAN_SHA} and is the frame of the photo register.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "rothbauerw"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-24T14:55:00Z",
		 "locator": f"{len(runtime['runtime']['raw_runs'])} pinned LibPinMAME runs of flashgdn from empty NVRAM: the solenoid and switch self tests, the flippers and the tilt, the upper level, the lower level, the outlane specials and a game played to its end",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


# ----------------------------------------------------------------------------------------------
# Definition, report, command line
# ----------------------------------------------------------------------------------------------


def build_definition() -> dict:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Flash Gordon", "manufacturer": "Bally", "model_number": "1215", "year": 1981, "kind": "physical_pinball", "ipdb_id": 874, "opdb_id": "G5728-MDbjD",
			"playfield": {"width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx", "provenance": prov("validated", S_TABLE)},
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": dict.fromkeys((
				"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "display_inventory", "spatial_placement",
			), "validated"),
		},
		"controller": {"platform": "pinmame.by35", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": f"knowledge/bally/{SLUG}.md", "status": "complete"},
		"conflicts": [],
	}


def build_prototype() -> dict:
	"""The prototype on the 6801-family board: identity, its two drivers and their source, nothing more yet."""
	rows = (("flashgdp", 1, "68701 hardware prototype"), ("flashgp2", 2, "6801 hardware prototype"))
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {"id": PROTOTYPE_ID, "name": "Flash Gordon (Prototype)", "manufacturer": "Bally", "year": 1981, "kind": "physical_pinball"},
		"coverage": {
			"status": "partial",
			"missing": [
				"identity", "controller_platform", "input_enumeration", "input_semantics", "output_enumeration", "output_semantics", "display_inventory", "mechanism_inventory", "mechanism_behavior", "polarity",
				"variant_differences", "recreation_notes", "provenance", "spatial_placement",
			],
			"dimensions": {
				"catalog_identity": "candidate", "address_enumeration": "unknown", "semantic_naming": "unknown", "physical_wiring": "unknown", "mechanisms": "unknown", "variant_coverage": "candidate", "recreation_knowledge": "unknown", "spatial_placement": "unknown",
			},
		},
		"drivers": [
			{"id": driver, "clone_of": "flashgdn", "description": f"Flash Gordon (Prototype rev. {revision})", "year": "1981", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "unknown",
			 "variant_notes": f"Pinned driver.c calls it the \"{board}\". by68701.c runs it on the by68701_61S machine, not on the AS-2518-35, and marks the dump of the CPU's internal ROM fg6801.bin, which both revisions share, as bad. Not run."}
			for driver, revision, board in rows
		],
		"inputs": [], "outputs": [], "displays": [], "mechanisms": [], "relationships": [],
		"sources": [
			{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
			 "locator": "PinmameGetGames entries flashgdp and flashgp2; acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
			{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
			 "locator": "src/wpc/by68701.c lines 3-30 (the board's description), 332-346 (machine by68701_61S), 385-389 (dispFG) and 430-452 (the two sets); src/wpc/driver.c lines 257-258. acquired_at is the pinned revision's commit time",
			 "license": "BSD-3-Clause for by68701.c; PinMAME old MAME license for the unmarked driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
			{**{key: value for key, value in next(item for item in sources() if item["id"] == S_IPDB).items() if key != "excerpts"},
			 "locator": "IPDB machine id 874, the production game's entry: its documentation list has a \"Prototype ROM\" and its image list photographs of an \"Engineering Prototype\" playfield. Read from the Internet Archive's capture https://web.archive.org/web/20261013114850id_/https://www.ipdb.org/machine.cgi?id=874"},
		],
		"knowledge": {"path": f"knowledge/bally/{PROTOTYPE_SLUG}.md", "status": "partial"},
		"conflicts": [],
	}


PROJECTIONS = [
	{"devices": [did(1), did(2), did(3)], "class": "the reset coil of a target bank at the mean position of the targets it raises; the coil itself hangs below the wood and is not measured"},
	{"devices": [did(9), did(12)], "class": "both coils of the single drop target at the target they move"},
	{"devices": [did(4), did(8), sid(30), did(7), sid(8)], "class": "saucer and outhole: the kickers and the switch share the hole"},
	{"devices": [did(10), did(11), did(13), sid(37), sid(39), sid(40), lid(14), "gi.general-illumination"], "class": "coil, skirt switch and lamp of a thumper bumper at the bumper's centre; the last device only for its placements `.left-thumper-bumper` and `.right-thumper-bumper`"},
	{"devices": [sid(n) for n in (17, 18, 19, 20, 21, 22, 23, 24, 12, 15)], "class": "a target that stands in a larger opening is checked against the opening and not against a mark of its own"},
	{"devices": ["every playfield lamp except 14, 59, 68 and 84"], "class": "a lamp below an insert or a star button at the centre of the insert or button"},
	{"devices": ["gi.general-illumination"], "class": "`.sling-*` are the centres of the rounded outer ends of the slingshot slots, where the sockets stand beside the leaf contacts"},
]
EXCLUDED_OBJECTS = [
	"L100a and L100b, the lights of the two rollover buttons at the top left, are not lamp 100. The two buttons are general illumination positions here.",
	"MING_001 to MING_004, creditlight and the table's flippers are used only as checks of measured positions.",
	"The table's GI lights are not used as positions: the sockets are measured on the scan and on photographs.",
	"The table's walls and primitives for the slingshots, rebounds and switch 5 are not used: the slots and holes of those contacts are measured.",
	"The lights with a letter suffix, the bumper light overlays and the flasher objects are render helpers.",
]


def placed(definition: dict) -> list[dict]:
	return [item for collection in ("inputs", "outputs") for device in definition[collection] for item in device["spatial"].get("placements", [])]


def build_report(definition: dict) -> tuple[dict, str]:
	reasons: dict[str, dict[str, list[str]]] = {"inputs": {}, "outputs": {}}
	for collection, groups in reasons.items():
		for device in definition[collection]:
			if device["spatial"]["status"] == "not_applicable":
				groups.setdefault(device["spatial"]["reason"], []).append(f"{device['binding']['group']}:{device['binding']['device']}")
	counts = {reason: sum(len(groups.get(reason, [])) for groups in reasons.values()) for reason in sorted({*reasons["inputs"], *reasons["outputs"]})}
	placements = placed(definition)
	positions = REGISTER["positions"]
	extrapolated = sorted(key for key, item in positions.items() if not item["enclosed"])
	offsets = lambda item: [check["offset"] for check in item["checks"]]
	largest = max(max(offsets(item)) for item in positions.values())
	table_largest = max(TABLE_OFFSETS.values())
	report = {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "author_ready",
		"coordinate_convention": {"space": "playfield", "x": "x/952.9412; 0=left, 1=right in player view", "y": "y/1976.471; 0=rear/backglass end, 1=apron end in player view", "source_bounds": BOUNDS},
		"coverage": {"status": "author_ready", "missing": []},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"],
		"source_hashes": {
			"vpx_table_sha256": TABLE_SHA, "extraction_manifest_sha256": SEED["extraction_manifest_sha256"], "playfield_scan_sha256": SCAN_SHA, "spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH), "manual_sha256": MANUAL_SHA,
		},
		"extraction": {"file_count": EXTRACTION_FILE_COUNT, "byte_count": EXTRACTION_BYTE_COUNT},
		"placement_count": len(placements),
		"placement_status_counts": {"validated": len(placements)},
		"not_applicable_counts": counts,
		"not_applicable_inputs": reasons["inputs"],
		"not_applicable_outputs": reasons["outputs"],
		"table_points": {
			"rule": "Each table object used for a placement must lie within the limit of the same insert, slot or hole on the bare playfield scan, or generation fails. An object that stands in a larger opening must lie inside it.",
			"limit": PHOTO_SEED["table_checks"]["limit"], "offsets": TABLE_OFFSETS, "openings": PHOTO_SEED["table_checks"]["openings"],
		},
		"photo_register": {
			"rule": (
				"The frame is a flat scan of a bare playfield that an older table of the same author draws edge to edge. Each photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position on another page must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"], "positions": positions, "open_holes": REGISTER["open_holes"],
			"extrapolated_checks": extrapolated,
		},
		"projections": PROJECTIONS,
		"excluded_objects": EXCLUDED_OBJECTS,
		"unresolved": [],
		"promotion_decision": "Author ready: every playfield device has a validated placement, from a table point that the bare playfield scan confirms or from the photo register, and no authoring question is open.",
	}
	illumination = {key: item for key, item in sorted(positions.items()) if key.startswith("gi.")}
	outside = lambda check: " (extrapolated)" if check.get("enclosed") is False else ""
	row = lambda key, item: f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(check['offset']) + outside(check) for check in item['checks'])} |"
	lines = [
		"# Flash Gordon (Bally 1981) spatial audit",
		"",
		f"Coverage: **author_ready**. {report['promotion_decision']}",
		"",
		f"The coordinate frame is the retained table 2.0 by rothbauerw and bord at SHA-256 `{TABLE_SHA}` (extraction of {EXTRACTION_FILE_COUNT} files, {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). "
		f"Its bounds are {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. Table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured coordinates carry three.",
		"",
		f"There are {len(placements)} placements, all validated. Every other device carries a `not_applicable` record ({', '.join(f'{count} {reason}' for reason, count in counts.items())}).",
		"",
		"## Table points checked against the playfield",
		"",
		f"An older table of the same author carries a flat scan of a bare playfield (`FGPlayfield.png`, SHA-256 `{SCAN_SHA}`) with its printed inserts, slots and holes. A reader who had not seen any table data measured them. "
		f"{len(TABLE_OFFSETS)} table objects were then compared with the part they stand for: the largest offset is {table_largest}, against a limit of {PHOTO_SEED['table_checks']['limit']}. "
		f"{len(OPENING_OBJECTS)} more objects stand in larger openings (the two banks, the top target, the side targets and the outhole), and each lies inside its opening.",
		"",
		"In the front half of the playfield the scan lies about 0.008 of the length off the table 2.0, always to the same side. Table points and measured points therefore differ by that much there. It is well inside both limits, and nothing was shifted to hide it.",
		"",
		"The comparison also shows which insert each light of the table stands at: L10 and L58 at each other's inserts beside the right side targets, and L15 and L31 at each other's outlane inserts. The definition uses the position of the insert that carries the lamp's wire and colour.",
		"",
		"## Parts measured on the scan and on photographs",
		"",
		"The table does not show the general illumination sockets, the four sockets behind Ming's face, the slingshot, rebound and panel tilt contacts or the credit lamp reliably. They were measured on the scan and compared with photographs of three machines.",
		"",
		"| Page | Picture | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()),
		"",
		f"Each position is confirmed on another page or by a table object; the largest offset is {largest} against a limit of {PHOTO_SEED['limit']}. "
		f"For {', '.join(f'`{key}`' for key in extrapolated)} the controls do not surround the point on the pages that check it. Each of these points is itself read on the scan, which generation enforces, so only the check is an extrapolation.",
		"",
		"| Position | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(row(key, item) for key, item in sorted(positions.items()) if key not in illumination),
		"",
		"## General illumination",
		"",
		f"The playfield string has {len(illumination) + len(GI_BUMPERS)} sockets: {len(illumination)} measured ones and the caps of the left and right thumper bumpers. The playfield sheet prints no count. "
		f"A reader listed every open hole and slot of the bare playfield, {len(REGISTER['open_holes'])} in all; each has a known use. On the undersides of two machines with their sockets in place every socket belongs to a switched lamp or to this list.",
		"",
		"The four slingshot sockets are not in holes of their own: they stand in the outer ends of the slots that hold the leaf contacts. The sockets on the right are checked on one photograph only. On the other one their raised barrels appear about 0.027 away from the slot, which is more than the limit, so that photograph is not used for them.",
		"",
		"| Socket | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(row(key, item) for key, item in illumination.items()),
		"",
		"## Projections",
		"",
		*(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['class']}." for item in PROJECTIONS),
		"",
		"## Excluded objects",
		"",
		*(f"- {item}" for item in EXCLUDED_OBJECTS),
		"",
	]
	return report, "\n".join(lines)


def inside(path: Path, directory: Path) -> bool:
	return path.resolve().is_relative_to(directory.resolve())


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=None, help="definition path to check or write instead of the canonical one (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	args = parser.parse_args()
	built = build_definition()
	definition = canonical_bytes(built)
	target = args.definition or AUTHOR_READY_PATH
	others = (args.knowledge, args.report_json, args.report_md)
	if args.definition is not None and inside(args.definition, AUTHOR_READY_DIR):
		print("refusing: --definition points into machines/author-ready; use a copy outside it", file=sys.stderr)
		return 2
	if any(inside(path, AUTHOR_READY_DIR) for path in others) or len({target.resolve(), *(path.resolve() for path in others)}) != 4:
		print("refusing: the output paths meet each other or the author-ready tree", file=sys.stderr)
		return 2
	if PARTIAL_PATH.exists():
		print(f"refusing: a partial definition of the machine exists at {PARTIAL_PATH}; remove it by hand", file=sys.stderr)
		return 2
	if args.regenerate and target.exists() and target.read_bytes() != definition:
		print(f"refusing to overwrite a changed author-ready definition: {target}", file=sys.stderr)
		return 2
	report, report_md = build_report(built)
	outputs = ((args.knowledge, KNOWLEDGE_SOURCE_PATH.read_bytes()), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")), (target, definition), (PROTOTYPE_KNOWLEDGE_PATH, PROTOTYPE_KNOWLEDGE_SOURCE_PATH.read_bytes()), (PROTOTYPE_PATH, canonical_bytes(build_prototype())))
	if args.check:
		drifted = [path for path, want in outputs if not path.exists() or path.read_bytes() != want]
		for path in drifted:
			print(f"canonical content mismatch: {path}", file=sys.stderr)
		if drifted:
			return 1
		print("Flash Gordon definition, knowledge note and spatial report and the prototype record match the deterministic curator.")
		return 0
	for path, want in outputs:
		write_bytes(path, want)
		print(f"wrote {path}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

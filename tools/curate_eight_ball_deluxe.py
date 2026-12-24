#!/usr/bin/env python3
"""Deterministic curator for Bally Eight Ball Deluxe (1981).

Regenerates the definition, its knowledge note and its spatial audit report from the tables below and
the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check`` refuses
drift and never writes; ``--regenerate`` writes. Generation never reads the external evidence roots;
``tests/test_eight_ball_deluxe.py`` rechecks the seeds against them when they are present.

Four facts here look like tidy-ups and are not:

- the printed solenoid numbers are the ROM's self-test order, not public addresses; the printed switch
  numbers are public addresses;
- public 9-15 knock single drop targets down. The coils that raise the banks are 8, 10 and 7;
- public 8, 9 and 10 each drive two coils on two supplies, and public lamp 52 is the relay that chooses;
- public lamps 11 and 43 are one message in two places: 43 is the playfield insert, 11 the back box. The
  retained table lights its insert from 11.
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

MACHINE_ID = "bally.eight-ball-deluxe.1981"
SLUG = "eight-ball-deluxe-1981"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
PHOTO_SEED_PATH = SEEDS / f"{SLUG}-photo-register.json"
EXCERPT_SEED_PATH = SEEDS / f"{SLUG}-excerpts.json"
AUX_SCAN_PATH = SEEDS / f"{SLUG}-auxiliary-lamp-scan.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / f"{SLUG}-knowledge.md"
RUNTIME_SUMMARY = f"evidence/runtime/by35/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "f17369b57ca2683db4d6ad2e0ee228ef8e156325"
PROFILE_COMMITTED_AT = "2026-12-24T13:39:06Z"
MANUAL_NAME = "Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf"
MANUAL_SHA = "075aa452d2f8e81292b2fbc80803e9e113df999966d723bea6c6c8c19a7f167a"
IPDB_PAGE_SHA = "e8a161371852b9b5e82c0efceca0ac1ac8dc9e29f7ce62169d8882ca8dca0f8a"
TABLE_SHA = "47b2a634d1b034608458a8f3bed67fbff0b1e42757e1f8a57935f6fb7a3a310d"
SCRIPT_SHA = "d08e2d4c01f382ca90b7208c87f10c83360f5dac76727d024771705cd5ef68ff"
EXTRACTION_FILE_COUNT = 977
EXTRACTION_BYTE_COUNT = 74250817

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by35"
S_IPDB = "ipdb.762"
S_MANUAL = "manual.bally.eight-ball-deluxe.1981"
S_TABLE = "vpx-table.ebd-bord-1-0-1"
S_SCRIPT = "vpx-script.ebd-bord-1-0-1"
S_RUNTIME = "runtime.eight-ball-deluxe.harness"
S_AUX_SCAN = "rom-static.eight-ball-deluxe.auxiliary-lamp-loop"
# Register page -> source of its photograph. The frame page is the retained table's own playfield picture.
PAGE_SOURCES = {
	"table-playfield": S_TABLE,
	"underside-a": "photo.eight-ball-deluxe.underside-pinside-7992839",
	"underside-b": "photo.eight-ball-deluxe.underside-pinside-gallery-5",
	"underside-c-front": "photo.eight-ball-deluxe.underside-pinside-gallery-9",
	"underside-c-rear": "photo.eight-ball-deluxe.underside-pinside-gallery-7",
	"topside-c": "photo.eight-ball-deluxe.topside-pinside-gallery-15",
}
S_UNDERSIDE = PAGE_SOURCES["underside-a"]

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
REGISTER = playfield_register.evaluate(PHOTO_SEED, {name: (item["x"], item["y"]) for name, item in OBJECTS.items()})


def check_table_points(seed: dict = PHOTO_SEED, objects: dict = OBJECTS) -> dict[str, float]:
	"""How far every table object used for a placement lies from the same part on the bare playfield picture.

	Raises when an object is farther than the seed's limit from its part, or when a target of the long
	bank lies outside the opening it stands in.
	"""
	checks = seed["table_checks"]
	page = seed["pages"]["table-playfield"]
	width, height = page["image"]["width"], page["image"]["height"]
	offsets = {}
	for name, read in checks["objects"].items():
		x, y = page["reads"][read]["pixel"]
		offset = playfield_register.distance((objects[name]["x"], objects[name]["y"]), (x / width, y / height))
		if offset > checks["limit"]:
			raise ValueError(f"{name}: the table object lies {offset:.4f} from {read} on the playfield picture")
		offsets[name] = round(offset, 4)
	left, top, right, bottom = checks["opening"]["pixel_box"]
	for name in checks["opening"]["objects"]:
		if not (left / width <= objects[name]["x"] <= right / width and top / height <= objects[name]["y"] <= bottom / height):
			raise ValueError(f"{name}: the target lies outside {checks['opening']['read']} on the playfield picture")
	return offsets


TABLE_OFFSETS = check_table_points()


def check_measured_inside(seed: dict = PHOTO_SEED, register: dict = REGISTER) -> None:
	"""Refuse a position whose own measurement is an extrapolation.

	A read on the bare playfield picture is in the frame itself. A read on a photograph must lie inside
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


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def placement(placement_id: str, role: str, point: tuple[float, float], *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov("validated", *refs)}


def from_table(placement_id: str, role: str, obj: str, *refs: str) -> dict:
	"""A table object that ``check_table_points`` has compared with the bare playfield picture."""
	if obj not in TABLE_OFFSETS and obj not in PHOTO_SEED["table_checks"]["opening"]["objects"]:
		raise ValueError(f"{obj} has no check on the playfield picture")
	return placement(placement_id, role, (OBJECTS[obj]["x"], OBJECTS[obj]["y"]), S_TABLE, S_MANUAL, *refs)


def measured(placement_id: str, role: str, key: str, *refs: str) -> dict:
	item = REGISTER["positions"][key]
	pages = [item["page"], *(check["page"] for check in PHOTO_SEED["positions"][key]["checks"] if "page" in check)]
	return placement(placement_id, role, (item["x"], item["y"]), *(PAGE_SOURCES[page] for page in pages), *refs)


def bank_reset_points(seed: dict = PHOTO_SEED, objects: dict = OBJECTS) -> dict[str, tuple[float, float]]:
	"""The two reset coils under the ends of the seven-target bank, from the first underside photograph.

	The coils hang below the wood, so the photograph sets them a little off. Raises when a coil lies outside
	the photograph's controls, when it does not stand beyond the end target on its side, when the two are not
	centred on the bank's middle target along the bank, or when another photograph disagrees.
	"""
	checks = seed["bank_reset_coils"]
	points = {name: (item["x"], item["y"]) for name, item in objects.items()}

	def locate(page: str, read: str, enclosed: bool) -> tuple[float, float]:
		pairs = playfield_register._pairs(seed, page, points)
		pixel = tuple(seed["pages"][page]["reads"][read]["pixel"])
		if enclosed and not playfield_register.inside(pixel, playfield_register.hull([image for image, _ in pairs])):
			raise ValueError(f"{read}: outside the controls of {page}")
		x, y = playfield_register.project(playfield_register.homography(pairs), pixel)
		return round(x, 3), round(y, 3)

	coils = {end: locate(checks["page"], f"bank-reset-{end}", True) for end in ("rear", "front")}
	first, middle, last = (points[name] for name in checks["targets"])
	length = playfield_register.distance(first, last)
	axis = ((last[0] - first[0]) / length, (last[1] - first[1]) / length)
	along = lambda point: (point[0] - middle[0]) * axis[0] + (point[1] - middle[1]) * axis[1]
	if not (0 < along(first) - along(coils["rear"]) < checks["overhang"] and 0 < along(coils["front"]) - along(last) < checks["overhang"]):
		raise ValueError("a bank reset coil does not stand just beyond its end of the bank")
	if abs(along(coils["rear"]) + along(coils["front"])) / 2 > checks["centre_limit"]:
		raise ValueError("the bank reset coils are not centred on the bank")
	other = locate(checks["second_page"], "bank-reset-front", False)
	if playfield_register.distance(other, coils["front"]) > checks["second_limit"]:
		raise ValueError("the second photograph puts the front reset coil elsewhere")
	return coils


BANK_RESET_POINTS = bank_reset_points()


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
CAPACITORS = {5, 25, 26, 27, 28, 29, 30, 35, 38, 39, 40}
CABINET = {6: "cabinet.credit-button", 9: "cabinet.coin-door", 10: "cabinet.coin-door", 11: "cabinet.coin-door", 16: "cabinet.slam-tilt"}
QUANTITY = {7: 3, 16: 2, 24: 2, 36: 2, 37: 2}
RACK = {17: ("1, 9", 5, 1), 18: ("2, 10", 21, 17), 19: ("3, 11", 37, 33), 20: ("4, 12", 53, 49), 21: ("5, 13", 6, 2), 22: ("6, 14", 22, 18), 23: ("7, 15", 38, 34)}
INLINE = {1: ("2X", 12, "5,000"), 2: ("3X", 28, "10,000"), 3: ("4X", 44, "15,000"), 4: ("5X", 60, "20,000")}

# public -> (label, type, printed function)
SWITCHES = {
	1: ("2X In-Line Drop Target", "leaf", "2X INLINE DROP TARGET"),
	2: ("3X In-Line Drop Target", "leaf", "3X INLINE DROP TARGET"),
	3: ("4X In-Line Drop Target", "leaf", "4X INLINE DROP TARGET"),
	4: ("5X In-Line Drop Target", "leaf", "5X INLINE DROP TARGET"),
	5: ("In-Line Back Target", "leaf", "INLINE BACK TARGET"),
	6: ("Credit Button", "button", "CREDIT BUTTON"),
	7: ("Tilt", "tilt", "TILT (3)"),
	8: ("Outhole", "leaf", "OUTHOLE"),
	9: ("Coin Chute III (Right)", "leaf", "COIN 111 (RIGHT)"),
	10: ("Coin Chute I (Left)", "leaf", "COIN 1 (LEFT)"),
	11: ("Coin Chute II (Middle)", "leaf", "COIN 11 (MIDDLE)"),
	12: ('"A" Rollover Lane', "leaf", '"A" ROLLOVER'),
	13: ('"B" Rollover Lane', "leaf", '"B" ROLLOVER'),
	14: ('"C" Rollover Lane', "leaf", '"C" ROLLOVER'),
	15: ('"D" Rollover Lane', "leaf", '"D" ROLLOVER'),
	16: ("Slam Tilt", "leaf", "SLAM (2)"),
	**{number: (f"{name} Drop Target", "leaf", f"{name} DROP TARGET") for number, (name, _, _) in RACK.items()},
	24: ("30 Point Rebound", "leaf", "30 POINT REBOUND (2)"),
	25: ('"D" Target', "leaf", '"D" TARGET'),
	26: ('"E" Target (First)', "leaf", '"E" FIRST TARGET'),
	27: ('"L" Target', "leaf", '"L" TARGET'),
	28: ('"U" Target', "leaf", '"U" TARGET'),
	29: ('"X" Target', "leaf", '"X" TARGET'),
	30: ('"E" Target (Second)', "leaf", '"E" 2ND TARGET'),
	31: ("Right Outlane", "leaf", "RIGHT OUTLANE"),
	32: ("Left Outlane", "leaf", "LEFT OUTLANE"),
	33: ("Single Drop Target", "leaf", "SINGLE DROP TARGET"),
	34: ("Saucer", "leaf", "SAUCER"),
	35: ("Rollover Button", "leaf", "ROLLOVER BUTTON"),
	36: ("Right Slingshot", "leaf", "RIGHT SLINGSHOT"),
	37: ("Left Slingshot", "leaf", "LEFT SLINGSHOT"),
	38: ("Left Thumper Bumper", "leaf", "LEFT THUMPER BUMPER"),
	39: ("Right Thumper Bumper", "leaf", "RIGHT THUMPER BUMPER"),
	40: ("Bottom Thumper Bumper", "leaf", "BOTTOM THUMPER BUMPER"),
}
SWITCH_OBJECTS = {
	**{number: f"sw{number}" for number in (1, 2, 3, 4, 5, 12, 13, 14, 15, *range(17, 24), *range(25, 36))},
	8: "Drain", 38: "Bumper1", 39: "Bumper2", 40: "Bumper3",
}
# Address -> placement id suffix -> measured position.
MEASURED_SWITCHES = {
	7: {"": "switch.7"},
	24: {".1": "switch.24.1", ".2": "switch.24.2"},
	36: {"": "switch.36.rear", ".2": "switch.36.front"},
	37: {"": "switch.37.rear", ".2": "switch.37.front"},
}
LANES = {12: ("A", 9), 13: ("B", 25), 14: ("C", 41), 15: ("D", 57)}
DELUXE_LAMPS = {25: 68, 26: 84, 27: 100, 28: 116, 29: 69, 30: 85}
SWITCH_NOTES = {
	**{number: f"In-line drop target {number} of 4, front to rear. The {name} target scores {score} and lights {name} (lamp {lamp}), which it did in play when it was held down. The bank comes up only by coil 10 with the expander relay (52) on, so hold the switch until then." for number, (name, lamp, score) in INLINE.items()},
	5: "The fixed bank-shot target at the rear end of the in-line lane, reachable once the four drop targets are down. It scores the lit bank shot value (lamp 98 for 50,000, 114 for special).",
	6: "On the coin door side of the cabinet wiring (CREDIT RESET). With a credit and the ball in the outhole it starts a game.",
	7: (
		"Three contacts on one address. The cabinet sheet draws the plumb bob and the roll cage (ball tilt) in parallel on wires 58 and 27; Figure V prints 07 twice on the drawing, once beside the cabinet's left front and once beside the right front of the panel. "
		"The placement is the third contact, the weighted blade stack screwed under the playfield panel at the front right. In play a closure dropped the flipper relay (19), lit TILT (61) and ended the ball."
	),
	8: "The ball rests here between balls. Close it when the ball drains and open it when the outhole kicker (9 with 52 on) has served it.",
	12: "Rolling over it puts out the A light (9); A with B lets the two arrows (10 and 26) alternate for 25,000.",
	13: "Rolling over it puts out the B light (25); A with B lets the two arrows (10 and 26) alternate for 25,000.",
	14: "The left return lane. Rolling over it puts out the C light (41), and the D light too when option S7 is on.",
	15: "The right return lane. Rolling over it puts out the D light (57), and the C light too when option S7 is on.",
	16: "The manual counts two slam switches: one on the coin door and one in the cabinet, each with its own diode, on this address.",
	**{number: f"Drop target {name} of the seven-target bank. Knocking it down in player 1's game put out target light {target} and lit rack light {rack}; players 2 and 4 shoot the striped balls 9-15 with the same seven targets and their own lights. It stays down until the bank is raised by coil 8 with the expander relay (52) off." for number, (name, target, rack) in RACK.items()},
	24: "Two rebound contacts wired in parallel, both behind the rubbers of the upper right plastic. A closure scores 30 points and drives nothing.",
	**{number: f"A fixed target behind the seven drop targets, so a ball reaches it only over fallen ones. The manual gives it 3,000 points; DELUXE lights once 8-ball has been made, and hitting the six targets then collects its letters (lamp {lamp} here)." for number, lamp in DELUXE_LAMPS.items()},
	31: "Scores the lit outlane special (42).",
	32: "Scores the lit outlane special (58).",
	33: "One drop target in the upper right pocket. With all seven targets of the player's group down it is the 8 ball: the light in front of it (54) flashes, and knocking it down completes 8-ball. It also scores the lit right lane value and advances it (67, 83, 99, 115). It stays down until the ball has left the saucer and rolled over lane A or B, when coil 7 raises it.",
	34: "The kick-out hole behind the single drop target. Hold it closed until coil 8 fires with the expander relay (52) on; the ROM pays the rack and bonus values before it kicks.",
	35: "The star rollover in the left lane. It scores the lit left lane value and advances it (65, 81, 97, 113, 66, 82).",
	36: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 5 on a closure.",
	37: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 4 on a closure.",
	38: "The ROM fires coil 3 on a closure.",
	39: "The ROM fires coil 2 on a closure.",
	40: "The ROM fires coil 1 on a closure.",
}


def matrix_wiring(number: int) -> dict:
	strobe, row = divmod(number - 1, 8)
	if number in CABINET:
		return {
			"board": "MPU A4 (AS-2962-26)", "control_connection": f"A4J3-{strobe + 2}", "control_wire": CABINET_STROBE_WIRES[strobe],
			"return_connection": f"A4J3-{row + 9}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	return {
		"board": "MPU A4 (AS-2962-26)", "control_connection": f"A4J2-{strobe + 1}", "control_wire": STROBE_WIRES[strobe],
		"return_connection": f"A4J2-{row + 8}", "return_wire": RETURN_WIRES[row],
	}


def switch_spatial(number: int) -> dict:
	device = f"switch.matrix-{number}"
	if number in CABINET:
		return not_applicable("cabinet_or_service", S_MANUAL)
	if number in MEASURED_SWITCHES:
		return located(*(measured(f"{device}.sensor{suffix}", "sensor", key, S_MANUAL) for suffix, key in MEASURED_SWITCHES[number].items()))
	return located(from_table(f"{device}.sensor", "sensor", SWITCH_OBJECTS[number]))


def matrix_switch(number: int) -> dict:
	label, switch_type, printed = SWITCHES[number]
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
		"id": f"switch.matrix-{number}", "label": label, "kind": "switch", **({"roles": [CABINET[number]]} if number in CABINET else {}),
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number), ("manual.self-test", f"{number:02d}")),
		"normally_closed": False, "availability": "used", "physical": physical, "wiring": matrix_wiring(number),
		"provenance": prov("validated", *refs), "spatial": switch_spatial(number),
	}


def unused_switch(number: int) -> dict:
	return {
		"id": f"switch.matrix-{number}", "label": f"Unused Switch Matrix Position {number}", "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(("pinmame.switch", number)), "availability": "unused",
		"physical": {"notes": "Eight Ball Deluxe wires five switch columns: the playfield sheet draws ST0-ST4, the cabinet sheet ST0 and ST1, and the manual's switch table ends at 40. Nothing is behind PinMAME's sixth column on this machine."},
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
	item = {"kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(("pinmame.switch", number))}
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
	extra = " The third flipper has no button of its own: a contact on the left flipper switches it." if number == 88 else ""
	return {
		**item, "id": f"switch.flipper-column-{number}", "label": f"Unused Flipper Column Position ({FLIPPER_COLUMN[number]})", "availability": "unused",
		"physical": {"notes": f"PinMAME's generic flipper column keeps a bit for the {FLIPPER_COLUMN[number]}. This driver declares only FLIP_SW(FLIP_L), so nothing reads or sets it.{extra}"},
		"provenance": prov("validated", S_CORE, S_PROFILE), "spatial": not_applicable("unused", S_CORE),
	}


# ----------------------------------------------------------------------------------------------
# Option switches
# ----------------------------------------------------------------------------------------------

_CHUTE = "Bit {bit} of the five switches that set credits per coin for {chute}; the manual's table lists all 32 settings, from 1 credit for 1 coin with all five off."
# number -> (label, what each position does)
DIPS = {
	**{n: (f"Coin chute 1 (hinge side) credits per coin, bit {n}", _CHUTE.format(bit=n, chute="coin chute 1, on the hinge side (S1-S5)")) for n in range(1, 6)},
	6: ("In-line target 50K or special", "ON: the 50K and special lights of the bank shot target alternate. OFF: only one special per ball. With S24 it also sets the order of the DELUXE awards."),
	7: ("C and D lane lights", "ON: rolling over C or D puts both lights out. OFF: only the lane that was made goes out."),
	8: ("Targets dropped by A-B-C-D", "ON: completing A-B-C-D knocks down two of the seven targets. OFF: one, as in the retained run."),
	**{n: (f"Coin chute 3 (right side) credits per coin, bit {n - 8}", _CHUTE.format(bit=n - 8, chute="coin chute 3, on the right side (S9-S13)")) for n in range(9, 14)},
	14: (
		"Left lane step-up sequence",
		"Liberal: no light, 10K, 30K, 50K, extra ball, 70K, special, 70K, and 70K stays on. Conservative: on the first ball no light, 10K, 30K, 50K, extra ball, 70K, and 70K stays on; on the next ball no light, 10K, 30K, 50K, 70K, special, 70K, and 70K stays on. "
		"The manual prints \"SW. 14 OFF\" for both, a misprint: every other option prints ON for its liberal setting, and the recommended settings list SW. 14 ON for both 3-ball and 5-ball replay play.",
	),
	15: ("8-ball special", "ON: completing 8-ball the 2nd and the 3rd time scores a replay each. OFF: only the 3rd time."),
	16: ("Saucer scoring", "ON: the saucer scores the rack and bonus values plus any lit 2X, 3X, 4X or 5X. OFF: the rack and bonus values only."),
	**{n: (f"Coin chute 2 (center) credits per coin, bit {n - 16}", f"Bit {n - 16} of S17-S20, which give their binary value in credits per coin for the center chute (S20 is 8). All off gives the same credits as chute 1.") for n in range(17, 21)},
	21: ("Playfield DELUXE lights on the next ball", "ON: a DELUXE light that is out does not come back on after 8-ball is completed on the next ball. OFF: it comes back."),
	22: ("Back box DELUXE advance", "ON: every completed playfield DELUXE advances the back box DELUXE one letter. OFF: only when the special is lit."),
	23: ("Seven-target reset after DELUXE", "ON: completing 8-ball and DELUXE does not reset the seven targets until the outhole. OFF: it resets them."),
	24: ("DELUXE 50K or special order", "With S6 it sets the order of the DELUXE awards. S24 and S6 ON: special, 50K, special, 50K. S24 OFF, S6 ON: 50K, special, 50K, special. S24 ON, S6 OFF: special, 50K, 50K, 50K. Both OFF: 50K, special, 50K, 50K."),
	25: ("Maximum credits, bit 1", "With S26: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	26: ("Maximum credits, bit 2", "With S25: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	27: ("Credit display", "ON: the credits are displayed. OFF: they are not."),
	28: ("Match feature", "ON: a match number is drawn at the end of the game and the word MATCH (lamp 27) lights. OFF: no match."),
	29: ("Replays per game", "ON: all replays earned are collected. OFF: one replay per player per game."),
	30: ("Game-over voice", "ON: the voice says \"Quit talking and start chalking\" and \"8-Ball Deluxe\" while no game is played. OFF: no voice."),
	31: ("Balls per game, bit 1", "With S32: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
	32: ("Balls per game, bit 2", "With S31: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
}


def dip_switch(number: int) -> dict:
	label, notes = DIPS[number]
	return {
		"id": f"dip.option-switch-{number}", "label": label, "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")), "availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
		"provenance": prov("validated", S_MANUAL, S_PROFILE, S_CORE, *((S_RUNTIME,) if number == 8 else ())), "spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [matrix_switch(number) for number in SWITCHES]
	items.extend(unused_switch(number) for number in range(41, 49))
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
SWITCHED_FEED = {"power_connection": "A15J1-7 (relay at rest), A15J1-5 (relay pulled in)", "power_wire": "91 (relay at rest), 67 (relay pulled in)", "nominal_voltage_v": 43, "voltage_type": "dc"}
_KNOCKS = "It knocks this one drop target down; it does not raise anything. The ROM uses it to restore the targets a player had already made, after the bank was raised for a change of player, and to award a target for A-B-C-D."

# public -> (label, self-test numbers, transistor, connection, wire, part, feed, notes)
COILS = {
	1: ("Bottom Thumper Bumper", (6,), "Q2", "A3J2-4", "74", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (40)."),
	2: ("Right Thumper Bumper", (5,), "Q1", "A3J2-9", "78", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (39)."),
	3: ("Left Thumper Bumper", (4,), "Q5", "A3J2-10", "71", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (38)."),
	4: ("Left Slingshot", (1,), "Q6", "A3J2-11", "91", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 37."),
	5: ("Right Slingshot", (2,), "Q7", "A3J2-12", "81", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 36."),
	6: ("Knocker", (3,), "Q3", "A3J2-5", "85", "AR-26-1200", CABINET_FEED, "Screwed to the cabinet, not to the playfield. In the retained runs it fired once for the lit saucer special and three times at the end of a game whose score beat the high score to date."),
	7: ("Single Drop Target Reset", (7,), "Q4", "A3J1-5", "95", "AO-27-1300", PLAYFIELD_FEED, "It raises the single drop target (33). In play it fired when the ball rolled over lane A after leaving the saucer."),
	8: (
		"Saucer Kicker / 7 Drop Target Reset", (15, 17), "Q8", "A3J5-10", "85", "AT-27-1300 (saucer), NB-26-1900 (drop target reset)", SWITCHED_FEED,
		"One driver, two loads on two supply buses. With the expander relay (public lamp 52) at rest it raises the seven-target bank (self-test 15); with the relay pulled in it kicks the ball out of the saucer (17). "
		"Figure V marks the bank's reset at both ends of the bank, and the parts list counts three drop target reset coils: two here and one on the in-line bank.",
	),
	9: (
		"Outhole Kicker / 1, 9 Drop Target", (8, 18), "Q13", "A3J5-12", "80", "AT-26-1200 (outhole), CV-31-2000 or CJ-31-2000 (drop target)", SWITCHED_FEED,
		"One driver, two loads on two supply buses. With the expander relay (public lamp 52) at rest it knocks down drop target 1, 9 (17) (self-test 08); with the relay pulled in it serves the ball from the outhole (18). " + _KNOCKS,
	),
	10: (
		"4 Drop Target Reset / 2, 10 Drop Target", (9, 16), "Q14", "A3J5-11", "78", "NB-26-1900 (drop target reset), CV-31-2000 or CJ-31-2000 (drop target)", SWITCHED_FEED,
		"One driver, two loads on two supply buses. With the expander relay (public lamp 52) at rest it knocks down drop target 2, 10 (18) (self-test 09); with the relay pulled in it raises the four in-line targets (16). " + _KNOCKS,
	),
	11: ("3, 11 Drop Target", (10,), "Q9", "A3J5-9", "71", "CV-31-2000 or CJ-31-2000", PLAYFIELD_FEED, _KNOCKS),
	12: ("4, 12 Drop Target", (11,), "Q10", "A3J5-15", "74", "CV-31-2000 or CJ-31-2000", PLAYFIELD_FEED, _KNOCKS),
	13: ("5, 13 Drop Target", (12,), "Q12", "A3J5-13", "67", "CV-31-2000 or CJ-31-2000", PLAYFIELD_FEED, _KNOCKS),
	14: ("6, 14 Drop Target", (13,), "Q11", "A3J5-14", "83", "CV-31-2000 or CJ-31-2000", PLAYFIELD_FEED, _KNOCKS),
	15: ("7, 15 Drop Target", (14,), "Q16", "A3J5-8", "18", "CV-31-2000 or CJ-31-2000", PLAYFIELD_FEED, _KNOCKS),
	18: ("Coin Lockout Door", (19,), "Q19", "A3J2-8", "36", "FO-36-7000", CABINET_FEED, "On the coin door. The ROM holds it energized, and in the runs dropped it for a moment when a game started and while it counted the bonus at the saucer or at the end of a ball."),
	19: ("K1 Relay (Flipper Enable)", (20,), "Q15", None, None, None, None, "The relay K1 on the solenoid driver module itself, in the back box. Its two contacts pass the flipper buttons to the flipper coils. It is up during play and dropped with a tilt and at game over."),
}
CABINET_COILS = {6: "cabinet.knocker", 18: "cabinet.coin-door", 19: "cabinet.relay"}
COIL_TARGETS = {11: "sw19", 12: "sw20", 13: "sw21", 14: "sw22", 15: "sw23"}
COIL_OBJECTS = {1: "Bumper3", 2: "Bumper2", 3: "Bumper1", 4: "LeftSlingShot", 5: "RightSlingShot", 7: "sw33", **COIL_TARGETS}
# Dual outputs: the first placement is the load named first in the label.
DUAL_OBJECTS = {8: ("sw34", None), 9: ("Drain", "sw17"), 10: ("sw1", "sw18")}


BANK_RESET_COILS = [
	placement("solenoid.8.effect.2", "effect", BANK_RESET_POINTS["rear"], S_UNDERSIDE, S_MANUAL),
	placement("solenoid.8.effect.3", "effect", BANK_RESET_POINTS["front"], S_UNDERSIDE, PAGE_SOURCES["underside-b"], S_MANUAL),
]


def coil_output(address: int) -> dict:
	label, tests, transistor, connection, wire, part, feed, notes = COILS[address]
	device = f"solenoid.{address}"
	physical: dict = {"location": "Coin door" if address == 18 else "Cabinet" if address == 6 else "Solenoid driver module A3, back box" if address == 19 else "Playfield", "notes": notes}
	if part and " " not in part:
		physical["part_number"] = part
	elif part:
		physical["notes"] += f" Coils: {part}." + (" The parts list counts two CV-31-2000 and five CJ-31-2000 individual drop target coils and does not say which targets have which." if "CV-31" in part else "")
	if address == 8:
		physical["quantity"] = 3
		physical["notes"] += " The first placement is the saucer, the second the bank's rear reset coil and the third its front one; both reset coils fire together."
	if address == 10:
		physical["notes"] += " Its first placement is the front target of the in-line bank, where Figure V marks the reset."
	wiring = {"board": "Solenoid driver A3 (AS-2518-22)", "driver_transistor": transistor}
	if connection:
		wiring |= {"drive_connection": connection, "drive_wire": wire, **feed}
	if address in DUAL_OBJECTS:
		first, second = DUAL_OBJECTS[address]
		loads = BANK_RESET_COILS if address == 8 else [from_table(f"{device}.effect.2", "effect", second, S_SCRIPT)]
		spatial = located(from_table(f"{device}.effect.1", "effect", first, S_SCRIPT), *loads)
	elif address in COIL_OBJECTS:
		spatial = located(from_table(f"{device}.effect", "effect", COIL_OBJECTS[address]))
	else:
		spatial = not_applicable("cabinet_or_service", S_MANUAL)
	return {
		"id": device, "label": label, "kind": "relay" if address == 19 else "coil", **({"roles": [CABINET_COILS[address]]} if address in CABINET_COILS else {}),
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address), *(("manual.self-test", f"{test:02d}") for test in tests)), "availability": "used",
		"physical": physical, "wiring": wiring, "provenance": prov("validated", S_MANUAL, S_RUNTIME, S_SCRIPT, S_PROFILE), "spatial": spatial,
	}


SPARE_DRIVERS = {17: ("Q17", "A3J5-7"), 20: ("Q18", "A3J2-15, A3J5-3 and A3J3-9")}


def unused_coil(address: int) -> dict:
	transistor, pins = SPARE_DRIVERS[address]
	return {
		"id": f"solenoid.{address}", "label": f"Unused Continuous Output {address}", "kind": "coil", "binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)), "availability": "unused",
		"physical": {"notes": f"A spare continuous driver: {transistor} runs to {pins}, printed N/U. The ROM's solenoid test never fires it. The retained runs show it only in the moment at power-up when all four continuous outputs come on together."},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME), "spatial": not_applicable("unused", S_MANUAL),
	}


_PAIR = "PinMAME raises its flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left; neither one reports a winding or the end-of-stroke contact."


def flipper_output(address: int) -> dict:
	side = "right" if address < 47 else "left"
	button = 82 if side == "right" else 84
	base = {"binding": {"group": "pinmame.output.solenoid", "device": address}, "aliases": aliases(("pinmame.coil", address)), "availability": "used"}
	if address in (45, 47):
		return {
			**base, "id": f"solenoid.{address}", "label": f"{side.title()} Flipper Duplicate State", "kind": "virtual",
			"physical": {"notes": f"{_PAIR} The retained script ignores all four and moves its flippers from the key events, gated by the flipper enable relay (19)."},
			"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME), "spatial": not_applicable("virtual", S_CORE),
		}
	pin, wire, drive, drive_wire = ("A3J2-1", "10", "A3J1-9", "70") if side == "right" else ("A3J2-2", "20", "A3J1-8", "40")
	places = [measured("solenoid.46.effect", "effect", "flipper.right", S_SCRIPT)] if side == "right" else [
		measured("solenoid.48.effect.1", "effect", "flipper.left", S_SCRIPT), measured("solenoid.48.effect.2", "effect", "flipper.upper-left", S_SCRIPT)]
	extra = "" if side == "right" else (
		" It moves two flippers. The upper left flipper's coil is fed from the lower left one's line through a normally open contact (wire 85) that the left flipper closes, so it follows the left flipper and has no output of its own."
	)
	return {
		**base, "id": f"solenoid.{address}", "label": "Right Flipper" if side == "right" else "Left Flipper and Upper Left Flipper", "kind": "coil",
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

# public -> (label, SCR, connector pin, wire, function printed on the driver sheet)
LAMPS = {
	1: ("1 Rack", "Q14", "J1-18", "58", "1 RACK"), 2: ("5 Rack", "Q12", "J1-19", "60", "5 RACK"), 3: ("9 Rack", "Q13", "J1-17", "57", "9 RACK"), 4: ("13 Rack", "Q8", "J1-23", "12", "13 RACK"),
	5: ("1 Target", "Q9", "J1-14", "67", "1 TARGET"), 6: ("5 Target", "Q10", "J1-15", "13", "5 TARGET"), 7: ("9 Target", "Q11", "J1-16", "15", "9 TARGET"), 8: ("13 Target", "Q4", "J1-28", "78", "13 TARGET"),
	9: ('"A" Lane', "Q1", "J1-24", "50", '"A" LANE'), 10: ('"A" Lane Arrow, 25,000', "Q2", "J1-25", "75", '"A" LANE ARROW'), 11: ("Shoot Again (back box)", "Q3", "J2-21", "47", "SHOOT AGAIN"),
	12: ("2X Bonus", "Q7", "J1-27", "53", "2X BONUS"), 13: ("Ball in Play", "Q16", "J2-22", "62", "BALL IN PLAY"), 14: ('Back Box DELUXE "D"', "Q5", "J2-16", "34", '"D"'), 15: ('Back Box DELUXE "X"', "Q6", "J2-14", "12", '"X"'),
	17: ("2 Rack", "Q29", "J1-1", "41", "2 RACK"), 18: ("6 Rack", "Q27", "J1-9", "43", "6 RACK"), 19: ("10 Rack", "Q28", "J1-8", "51", "10 RACK"), 20: ("14 Rack", "Q35", "J1-3", "45", "14 RACK"),
	21: ("2 Target", "Q34", "J1-2", "52", "2 TARGET"), 22: ("6 Target", "Q22", "J1-10", "23", "6 TARGET"), 23: ("10 Target", "Q26", "J1-7", "34", "10 TARGET"), 24: ("14 Target", "Q25", "J1-6", "25", "14 TARGET"),
	25: ('"B" Lane', "Q24", "J1-5", "48", '"B" LANE'), 26: ('"B" Lane Arrow, 25,000', "Q17", "J1-11", "65", '"B" LANE ARROW'), 27: ("Match", "Q23", "J2-8", "70", "MATCH"),
	28: ("3X Bonus", "Q21", "J1-12", "61", "3X BONUS"), 29: ("High Score to Date", "Q15", "J2-23", "97", "HIGH SCORE TO DATE"), 30: ('Back Box DELUXE First "E"', "Q18", "J2-20", "98", 'FIRST "E"'), 31: ('Back Box DELUXE Second "E"', "Q19", "J2-15", "23", '2ND "E"'),
	33: ("3 Rack", "Q36", "J3-26", "43", "3 RACK"), 34: ("7 Rack", "Q38", "J3-25", "36", "7 RACK"), 35: ("11 Rack", "Q44", "J3-19", "67", "11 RACK"), 36: ("15 Rack", "Q49", "J3-17", "13", "15 RACK"),
	37: ("3 Target", "Q48", "J3-16", "25", "3 TARGET"), 38: ("7 Target", "Q37", "J3-23", "98", "7 TARGET"), 39: ("11 Target", "Q32", "J3-27", "40", "11 TARGET"), 40: ("15 Target", "Q20", "J1-13", "30", "15 TARGET"),
	41: ('"C" Lane', "Q42", "J3-21", "64", '"C" LANE'), 42: ("Right Outlane Special", "Q41", "J3-20", "78", "RIGHT OUTLANE"), 43: ("Same Player Shoots Again (playfield)", "Q40", "J3-22", "23", "SAME PLAYER SHOOT AGAIN"),
	44: ("4X Bonus", "Q39", "J3-24", "72", "4X BONUS"), 45: ("Game Over", "Q33", "J2-11", "95", "GAME OVER"), 46: ('Back Box DELUXE "L"', "Q30", "J2-6", "85", '"L"'), 47: ("DELUXE 50,000", "Q31", "J2-2", "20", "50K DELUXE"),
	49: ("4 Rack", "Q57", "J3-1", "10", "4 RACK"), 50: ("8 Rack", "Q50", "J3-12", "21", "8 RACK"), 51: ("12 Rack", "Q51", "J3-15", "53", "12 RACK"), 53: ("4 Target", "Q55", "J3-9", "15", "4 TARGET"),
	54: ("8 Ball Saucer", "Q60", "J3-3", "81", "8 SAUCER"), 55: ("12 Target", "Q59", "J3-4", "14", "12 TARGET"), 57: ('"D" Lane', "Q56", "J3-10", "91", '"D" LANE'), 58: ("Left Outlane Special", "Q46", "J3-18", "56", "LEFT OUTLANE"),
	59: ("Credit Indicator", "Q52", "J3-13", "35", "CREDIT INDICATOR"), 60: ("5X Bonus", "Q53", "J3-14", "84", "4X BONUS"), 61: ("Tilt", "Q47", "J2-10", "35", "TILT"), 62: ('Back Box DELUXE "U"', "Q43", "J2-7", "91", '"U"'), 63: ("DELUXE Special", "Q45", "J2-1", "60", "SPECIAL DELUXE"),
	65: ("Left Lane 10,000", "Q1", "J2-7", "10", "10K LEFT LANE"), 66: ("Left Lane 70,000", "Q2", "J2-4", "15", "70K LEFT LANE"), 67: ("Right Lane 20,000", "Q3", "J2-8", "51", "20K SAUCER"), 68: ('DELUXE "D"', "Q4", "J2-10", "80", '"D"'),
	69: ('DELUXE "X"', "Q5", "J2-9", "54", '"X"'), 70: ("Left Thumper Bumper", "Q6", "J2-6", "45", "LEFT THUMPER BUMPER"), 71: ("56,000 Bonus", "Q7", "J2-5", "60", "56K BONUS"),
	81: ("Left Lane 30,000", "Q8", "J2-14", "12", "30K LEFT LANE"), 82: ("Left Lane Special", "Q9", "J2-11", "18", "SPECIAL LEFT LANE"), 83: ("Right Lane 40,000", "Q10", "J2-15", "52", "40K SAUCER"), 84: ('DELUXE First "E"', "Q11", "J2-18", "57", '"E" FIRST'),
	85: ('DELUXE Second "E"', "Q12", "J2-17", "43", '"E" 2ND'), 86: ("Right Thumper Bumper", "Q13", "J2-13", "40", "RIGHT THUMPER BUMPER"), 87: ("112,000 Bonus", "Q14", "J2-12", "62", "112K BONUS"),
	97: ("Left Lane 50,000", "Q15", "J3-8", "13", "50K LEFT LANE"), 98: ("Bank Shot 50,000", "Q16", "J3-3", "20", "50K IN LINE"), 99: ("Right Lane 60,000", "Q17", "J3-9", "53", "60K SAUCER"), 100: ('DELUXE "L"', "Q18", "J3-11", "70", '"L"'),
	101: ("Lane Strobe 1 (front)", "Q19", "J3-10", "25", "#1 LEFT & RIGHT LANE STROBE (BOTTOM)"), 102: ("Bottom Thumper Bumper", "Q20", "J3-7", "82", "BOTTOM THUMPER BUMPER"), 103: ("Special Bonus", "Q21", "J3-4", "95", "SPECIAL BONUS"),
	113: ("Left Lane Extra Ball", "Q22", "J3-15", "14", "X-BALL LEFT LANE"), 114: ("Bank Shot Special", "Q23", "J3-12", "21", "SPECIAL IN LINE"), 115: ("Right Lane Special", "Q24", "J3-16", "56", "SPECIAL SAUCER"), 116: ('DELUXE "U"', "Q25", "J3-18", "72", '"U"'),
	117: ("Lane Strobe 2", "Q26", "J3-17", "83", "#2 LEFT & RIGHT LANE STROBE"), 118: ("Lane Strobe 3", "Q27", "J3-14", "27", "#3 LEFT & RIGHT LANE STROBE"), 119: ("Lane Strobe 4 (rear)", "Q28", "J3-13", "96", "#4 LEFT & RIGHT LANE STROBE (TOP)"),
}
BACKBOX_LAMPS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 61, 62}
STROBES = (101, 117, 118, 119)
BUMPER_LAMPS = {70: "L70", 86: "L86", 102: "L102"}
# A second pin on the same SCR that the lamp driver sheet prints N/U.
NOT_USED_BRANCH = {11: "J1-26", 12: "J2-13", 27: "J1-4", 28: "J2-12", 43: "J2-9", 44: "J2-4", 59: "J2-5", 60: "J2-3"}
_LEFT_LANE = "One of the six left lane values on the ladder beside the rollover button (35), which steps them. In play the button lit 10,000, 30,000, 50,000, extra ball and 70,000 in turn on five visits."
_RIGHT_LANE = "One of the four values of the right lane, scored and stepped by the single drop target (33): in play 20,000, 40,000, 60,000 and special. The driver sheet calls it a saucer light; it lies in the lane that leads to the saucer."
_DELUXE_BACKBOX = "One of the six back box DELUXE letters, which a completed playfield DELUXE advances (option S22) and which pay credits when all six are made (self-test position 22). In the retained games 14, 15, 30, 46 and 62 blinked together during play."
LAMP_NOTES = {
	9: "Lit while lane A (12) is still wanted.", 25: "Lit while lane B (13) is still wanted.", 41: "Lit while the C return lane (14) is still wanted.", 57: "Lit while the D return lane (15) is still wanted.",
	10: "A and B made, the two arrows alternate; a lit one is worth 25,000.", 26: "A and B made, the two arrows alternate; a lit one is worth 25,000.",
	11: "The ROM drives it together with the playfield insert (43): both came on with the extra ball and went out at the first switch of the next ball. In attract mode only 43 flashes. The retained script binds the playfield insert to this address, which is right in play and leaves the insert dark in attract mode.",
	43: "The insert between the flippers. The ROM drives it together with the back box lamp (11): both came on with the extra ball and went out at the first switch of the next ball. In attract mode it flashes with the other inserts while 11 stays dark. The retained script lights this insert from 11 and leaves 43 out.",
	12: "The first in-line target lit it in play.", 28: "The second in-line target lit it in play.", 44: "The third in-line target lit it in play.",
	60: "The fourth in-line target lit it in play. Both sheets print this pin \"4X BONUS\", the same as lamp 44; the insert reads 5X and the ROM lights it for the fourth target, so the print is a slip for 5X.",
	13: "Lit from the start of a game until game over.", 45: "Lit at game over and in attract mode.", 61: "The tilt lit it in play.",
	27: "It lights with the match number at the end of a game when option S28 is on. S28 was off in the retained runs, which never lit it; its identity is the sheets' own label.",
	29: "It lights with the high score to date in attract mode.",
	**{lamp: _DELUXE_BACKBOX for lamp in (14, 15, 30, 31, 46, 62)},
	31: _DELUXE_BACKBOX + " This one stayed dark in those games; the lamp test lit it.",
	47: "The value of a completed playfield DELUXE. The pin is on J2, whose other pins go to the back box, but the playfield sheet draws the lamp on the playfield and prints it \"50X DELUXE\".",
	63: "The value of a completed playfield DELUXE. The pin is on J2, whose other pins go to the back box, but the playfield sheet draws the lamp on the playfield.",
	54: "It flashes once all seven targets of the player's group are down, and goes out when the single drop target (33) completes 8-ball. In the run a ball in the saucer left it flashing.",
	58: "Alternates with 42 once the right lane values are complete.", 42: "Alternates with 58 once the right lane values are complete.",
	59: "A bulb behind the credit window of the apron, at the front left. It lit when a coin gave a credit.",
	71: "The rack's 56,000 bonus.", 87: "The rack's 112,000 bonus.", 103: "The 8-ball special.",
	**{lamp: _LEFT_LANE for lamp in (65, 66, 81, 82, 97, 113)}, **{lamp: _RIGHT_LANE for lamp in (67, 83, 99, 115)},
	98: "The value of the bank shot target (5). The fourth in-line target lit it in play.", 114: "The value of the bank shot target (5). It lit after the 50,000 had been scored.",
	70: "The first completed A-B-C-D set it flashing in play; the bumper is then worth 3,000.", 86: "Flashes after the second A-B-C-D of a ball; the bumper is then worth 3,000.", 102: "Flashes after the third A-B-C-D of a ball; the bumper is then worth 3,000.",
}
for _switch, (_name, _target, _rack) in RACK.items():
	LAMP_NOTES[_target] = f"The light before target {_name} ({_switch}) for the solid balls of players 1 and 3. Knocking the target down put it out and lit rack light {_rack}."
	LAMP_NOTES[_rack] = f"A ball on the pool table. It lights when target {_name} ({_switch}) has been knocked down by player 1 or 3."
for _solid, (_target, _rack) in {17: (7, 3), 18: (23, 19), 19: (39, 35), 20: (55, 51), 21: (8, 4), 22: (24, 20), 23: (40, 36)}.items():
	LAMP_NOTES[_target] = f"The light before target {RACK[_solid][0]} ({_solid}) for the striped balls of players 2 and 4. Knocking the target down puts it out and lights rack light {_rack}."
	LAMP_NOTES[_rack] = f"A ball on the pool table. It lights when target {RACK[_solid][0]} ({_solid}) has been knocked down by player 2 or 4."
LAMP_NOTES[50] = "The 8 ball on the pool table."
for _switch, _lamp in DELUXE_LAMPS.items():
	LAMP_NOTES[_lamp] = f"The light of the {SWITCHES[_switch][0]} ({_switch}) behind the drop targets."
del _switch, _name, _target, _rack, _solid, _lamp


def lamp_output(public: int) -> dict:
	label, transistor, pin, wire, printed = LAMPS[public]
	auxiliary = public > 64
	board, connection = ("Auxiliary lamp driver A9 (AS-2518-52)", f"A9{pin}") if auxiliary else ("Lamp driver A5 (AS-2518-23)", f"A5{pin}")
	device = f"lamp.{public}"
	backbox = public in BACKBOX_LAMPS
	notes = [LAMP_NOTES[public]] if public in LAMP_NOTES else []
	physical: dict = {"location": "Back box insert A1" if backbox else "Playfield"}
	if public in STROBES:
		physical["quantity"] = 2
		notes.append("One output with two bulbs: one beside the left lane and one beside the right lane. The manual says the four pairs strobe after the ball rolls through the left lane or hits the single drop or an in-line target, until the outhole.")
		spatial = located(measured(f"{device}.emitter", "emitter", f"lamp.{public}.left", S_MANUAL), measured(f"{device}.emitter.2", "emitter", f"lamp.{public}.right", S_MANUAL))
	elif backbox:
		spatial = not_applicable("cabinet_or_service", S_MANUAL)
	elif public == 59:
		spatial = located(measured(f"{device}.emitter", "emitter", "lamp.59", S_MANUAL))
	elif public in BUMPER_LAMPS:
		spatial = located(from_table(f"{device}.emitter", "emitter", BUMPER_LAMPS[public], S_SCRIPT))
	else:
		# The retained script lights the shoot-again insert from 11, so its object carries that number.
		spatial = located(from_table(f"{device}.emitter", "emitter", "l11" if public == 43 else f"l{public}", S_UNDERSIDE))
	notes.append(f'SCR {transistor} drives {connection} (wire {wire}), printed "{printed}" on the driver sheet.')
	if public in NOT_USED_BRANCH:
		notes.append(f"The same SCR also reaches A5{NOT_USED_BRANCH[public]}, printed N/U.")
	physical["notes"] = " ".join(notes)
	item = {
		"id": device, "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)), "availability": "used", "physical": physical,
		"wiring": {"board": board, "driver_transistor": transistor, "drive_connection": connection, "drive_wire": wire, "power_connection": "A2J3-11" if backbox else "A2J1-5", "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME, S_PROFILE, *(() if backbox or public == 43 else (S_SCRIPT,))), "spatial": spatial,
	}
	if backbox:
		item["roles"] = ["cabinet.backglass"]
	return item


def expander_relay() -> dict:
	return {
		"id": "lamp.52", "label": "Solenoid Expander Relay", "kind": "relay", "binding": {"group": "pinmame.output.lamp", "device": 52},
		"aliases": aliases(("pinmame.lamp", 52), ("manual.address", "A5J3-11")), "availability": "used",
		"physical": {
			"part_number": "AS-2518-66", "location": "Under the playfield",
			"notes": (
				"A lamp driver output that switches a relay. SCR Q54 (A5J3-11, wire 20) lights the opto-triac of the solenoid expander A15, which pulls in its relay. At rest the relay feeds +43 V to wire 91: the seven-target reset (8) and the knock-down coils of targets 1, 9 (9) and 2, 10 (10). "
				"Pulled in, it feeds wire 67: the saucer (8), the outhole kicker (9) and the in-line target reset (10). The ROM turns 52 on before it fires one of the second group and off after it, so a consumer must read 52 at the moment 8, 9 or 10 comes on. "
				"The sheets draw one #44 bulb, the SOLENOID EXPANDER LITE, across the same driver. It gives the SCR enough load to switch the opto-triac cleanly. Its socket is screwed to the underside at the front left, in front of the expander board and beside the apron's credit lamp (59), with no insert or hole in front of it, so a player never sees it. "
				"The driver and playfield sheets write \"J1-3\" beside A5J3-11. The expander's own circuit puts the SCR on J1-2 and ground on J1-3, and only that can work, so the wiring here follows it. "
				"Photographs of three machines show it there, not at one exact place, and a fourth machine has only the bare wires. Neither the relay nor this bulb therefore has a placement."
			),
		},
		"wiring": {"board": "Lamp driver A5 (AS-2518-23) and solenoid expander A15 (AS-2518-66)", "driver_transistor": "Q54", "drive_connection": "A5J3-11 to A15J1-2", "drive_wire": "20", "power_connection": "A15J1-1", "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", S_MANUAL, S_RUNTIME, S_SCRIPT, *S_EXPANDER_LAMPS), "spatial": not_applicable("internal_nonvisual", S_MANUAL, *S_EXPANDER_LAMPS),
	}


# The auxiliary board takes three of the four selector bits, so selectors 8-14 reach the outputs of 0-6 again. PinMAME keeps the fourth bit.
MIRROR_LAMPS = {number: number - 8 for first in (73, 89, 105, 121) for number in range(first, first + 7)}
UNUSED_LAMPS = {
	56: ("A5J3-2 (SCR Q58, wire 95)", "The driver sheet and the playfield sheet both print this pin N/U. The ROM pulsed it for about a tenth of a second when it rewrote the whole lamp column at a serve, with 49-51, 54, 55, 58 and 60; it never lit it on its own."),
	**{number: (f"output 7 of the auxiliary decoder {chip}", "The auxiliary driver sheet prints it N/U: the output has no SCR and no pin. PinMAME shows it because the ROM parks the decoder on output 7 between lamps.") for number, chip in {72: "U2", 88: "U3", 104: "U4", 120: "U5"}.items()},
}


def unused_lamp(public: int) -> dict:
	where, notes = UNUSED_LAMPS[public]
	return {
		"id": f"lamp.{public}", "label": f"Unused Lamp Output {public}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public}, "aliases": aliases(("pinmame.lamp", public)), "availability": "unused",
		"physical": {"notes": f"No lamp is fitted: it is {where}. {notes}"}, "provenance": prov("validated", S_MANUAL, S_RUNTIME), "spatial": not_applicable("unused", S_MANUAL),
	}


def mirror_lamp(public: int) -> dict:
	twin = MIRROR_LAMPS[public]
	return {
		"id": f"lamp.{public}", "label": f"Unused Mirror of Lamp {twin}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public}, "aliases": aliases(("pinmame.lamp", public)), "availability": "unused",
		"physical": {"notes": (
			f"No output of its own. The auxiliary lamp driver sheet brings three selector bits to the decoders, so on the board selector {(public - 1) % 16} drives the output of selector {(twin - 1) % 16}, public lamp {twin}. "
			f"That holds for every ROM set. PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. The sets eballdlx, eballd14, eballdla and eballdlc never do: their only loop that writes lamp data to this board counts the selectors from 0 to 7. The program ROMs of eballdlb (revision 29) and eballdld could not be read. Revisions 24 and 32 by the author of eballdlb both keep that loop unchanged, and eballdld is described as nothing but a bonus fix, so neither is expected to differ. The address is unused because the machine has nothing of its own on it; should one of the two sets report a lamp here, it is lamp {twin} that lights."
		)},
		"provenance": prov("validated", S_MANUAL, S_CORE, S_AUX_SCAN), "spatial": not_applicable("unused", S_MANUAL),
	}


# ----------------------------------------------------------------------------------------------
# General illumination
# ----------------------------------------------------------------------------------------------

ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination() -> dict:
	keys = sorted(key for key in PHOTO_SEED["positions"] if key.startswith("gi."))
	return {
		"id": "gi.general-illumination", "label": "Playfield General Illumination", "kind": "gi", "binding": {"group": "physical.output.gi", "device": 1}, "aliases": [], "availability": "used",
		"physical": {
			"location": "Playfield", "quantity": len(keys),
			"notes": (
				f"{ILLUMINATION_NOTE} The playfield sheet prints \"GEN. ILLUM. (23)\"; the bare playfield has {len(keys)} drilled holes for it, and a photograph of a wired machine shows a part at each of them. Which one the sheet leaves out is not known. "
				"The parts list prints #44 bulbs (E-125-22); IPDB says this was Bally's first production game with wedge sockets and #555 bulbs. They are the same voltage."
			),
		},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-4, A2J1-1", "power_wire": "10 (A2J1-4), 70 (A2J1-1)", "return_connection": "A2J1-6, A2J1-3", "return_wire": "40 (A2J1-6), 50 (A2J1-3)", "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_MANUAL, S_PROFILE, S_IPDB, *PAGE_SOURCES.values()),
		"spatial": located(*(measured(f"gi.general-illumination.{key.removeprefix('gi.')}", "emitter", key) for key in keys)),
	}


GI_STRINGS = (
	("gi.back-box", "Back Box General Illumination", 2, 30, "Back box insert A1", "cabinet.backglass", "A2J4-8, A2J4-9", "10 (A2J4-8), 70 (A2J4-9)", "A2J4-1, A2J4-4", "50 (A2J4-1), 40 (A2J4-4)", "The back box sheet draws one lamp symbol for \"GEN ILL. LAMPS (30)\"."),
	("gi.coin-door", "Coin Door General Illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-6", "38", "A2J2-3", "41", "The cabinet sheet draws three lamps on the GEN. ILL. BUS."),
)


def illumination_string(device: str, label: str, number: int, quantity: int, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
	return {
		"id": device, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": number}, "aliases": [], "availability": "used", "roles": [role],
		"physical": {"location": location, "quantity": quantity, "notes": f"{drawn} {ILLUMINATION_NOTE}"},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_MANUAL, S_PROFILE), "spatial": not_applicable("cabinet_or_service", S_MANUAL),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in COILS]
	items.extend(unused_coil(address) for address in SPARE_DRIVERS)
	items.extend(flipper_output(address) for address in (45, 46, 47, 48))
	items.extend(lamp_output(public) for public in LAMPS)
	items.append(expander_relay())
	items.extend(unused_lamp(public) for public in UNUSED_LAMPS)
	items.extend(mirror_lamp(public) for public in MIRROR_LAMPS)
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers
# ----------------------------------------------------------------------------------------------


def sid(number: int) -> str:
	return f"switch.matrix-{number}"


def did(address: int) -> str:
	return f"solenoid.{address}"


def mechanism(name: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *(refs or (S_MANUAL, S_SCRIPT, S_RUNTIME)))}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"drop-target-bank-1", "Seven-target rack bank", "drop_target_bank", [did(n) for n in range(11, 16)], [sid(n) for n in range(17, 24)],
			"Seven drop targets on the right side, 1, 9 at the rear to 7, 15 at the front, each with its own switch and its own knock-down coil. Coil 8 raises all seven when the expander relay (lamp 52) is off. "
			"Coils 9 and 10 knock down targets 1, 9 and 2, 10, also only with 52 off; 11-15 knock down the other five. The targets are shared: players 1 and 3 collect balls 1-7 with them, players 2 and 4 balls 9-15. "
			"At a change of player the ROM fired 8 to raise the bank and then the knock-down coils of the targets the next player had already made. Completing A-B-C-D fires the coil of one or two standing targets (option S8). "
			"A recreation must drop a target, and close its switch, when its knock-down coil fires. "
			"Coils 8, 9 and 10 also belong to the saucer, the outhole and the in-line bank; each shared coil is listed as an actuator of that mechanism only.",
		),
		mechanism(
			"drop-target-bank-2", "Four-target in-line bank", "drop_target_bank", [did(10)], [sid(n) for n in range(1, 5)],
			"Four drop targets one behind the other in the lane left of the bumpers, 2X at the front to 5X at the rear, so the ball has to take them in order. Behind them stands the fixed bank shot target (5). "
			"Coil 10 raises all four, but only when the expander relay (lamp 52) is on. With 52 off the same coil address knocks down target 2, 10 of the rack bank. The ROM raised them at the end of the ball.",
		),
		mechanism(
			"drop-target-single", "Single drop target", "drop_target_bank", [did(7)], [sid(33)],
			"One drop target in the right lane in front of the saucer. Hitting it scores the lit lane value and opens the way to the saucer. With all seven targets of the group down it completes 8-ball. Coil 7 raises it, but only once the ball has left the saucer and rolled over lane A or B, so it stays down while the ball is behind it.",
		),
		mechanism(
			"saucer", "8-ball saucer", "kicker", [did(8)], [sid(34)],
			"A kick-out hole behind the single drop target. The ROM counts the rack and bonus values into the score, with the lit multiplier if option S16 is on, and then kicks the ball out with coil 8 while the expander relay (lamp 52) is on. It does not complete 8-ball; the single drop target does. "
			"Keep switch 34 closed until the kick: with the relay off the same coil address raises the seven-target bank instead.",
		),
		mechanism(
			"outhole", "Outhole and shooter feed", "kicker", [did(9)], [sid(8)],
			"A one-ball game without a trough: the ball drains into the outhole and rests on switch 8. Coil 9 serves it to the shooter lane while the expander relay (lamp 52) is on; with the relay off the same coil address knocks down target 1, 9. "
			"At the end of the last ball the ROM leaves the ball in the outhole, where the next game expects it.",
		),
		mechanism(
			"solenoid-expander", "Solenoid expander relay", "other", ["lamp.52"], [],
			"The expander board A15 lets one driver serve two coils. Its relay, switched by lamp output 52, moves the +43 V between two supply wires. At rest it feeds the seven-target reset (8), the 1, 9 knock-down (9) and the 2, 10 knock-down (10); pulled in, the saucer (8), the outhole kicker (9) and the in-line reset (10). "
			"In all runs 52 was already on when the ROM fired one of the second group.",
		),
		mechanism(
			"deluxe-targets", "D-E-L-U-X-E targets", "other", [], [sid(n) for n in (25, 26, 27, 28, 29, 30)],
			"Six fixed targets in a row behind the seven-target bank, D at the rear to the second E at the front, each with a light on the playfield. They are reached over fallen drop targets. DELUXE lights after 8-ball is made; completing it pays the lit award (47 or 63). With option S23 off that last target also raises the seven-target bank at once; with it on the bank stays down until the outhole.",
			S_MANUAL, S_SCRIPT,
		),
		mechanism(
			"bank-shot-target", "Bank shot target", "other", [], [sid(5)],
			"The fixed target at the rear of the in-line lane. It scores 50,000 (98) or a special (114), set by options S6 and S24.", S_MANUAL, S_SCRIPT,
		),
		mechanism(
			"abcd-lanes", "A-B-C-D rollover lanes", "other", [], [sid(n) for n in (12, 13, 14, 15)],
			"A and B are the two top lanes, C the left and D the right return lane. Each puts out its light. The fourth one in the retained game relit all four, knocked down a standing rack target, lit the right lane value (67) and set the left bumper flashing for 3,000 points; the right and then the bottom bumper follow on later completions of the same ball.",
		),
		mechanism(
			"left-lane-button", "Left lane rollover button", "other", [], [sid(35)],
			"A star rollover at the front of the left lane. It scores the lit value of the ladder beside it and lights the next: 500, 10,000, 30,000, 50,000, extra ball, 70,000, special (option S14).",
		),
		mechanism(
			"outlanes", "Outlanes", "other", [], [sid(31), sid(32)],
			"One on each side. Once the right lane values are complete, one of the two special lights (58 left, 42 right) is on, and they alternate.",
		),
		mechanism(
			"thumper-bumpers", "Three thumper bumpers", "other", [did(1), did(2), did(3)], [sid(40), sid(39), sid(38)],
			"Two at the top, left and right, and one below them (bottom). Each skirt switch makes the ROM fire its own coil: 38 fires 3, 39 fires 2 and 40 fires 1.", part="AN-26-1200",
		),
		mechanism(
			"slingshots", "Two slingshots", "other", [did(4), did(5)], [sid(37), sid(36)],
			"The pair above the lower flippers, each with two leaf switches behind its rubber: 37 makes the ROM fire the left coil (4) and 36 the right (5).", part="AN-26-1200",
		),
		mechanism(
			"rebound-switches", "30 point rebounds", "other", [], [sid(24)],
			"Two leaf switches in parallel behind rebound rubbers in the upper right. A closure scores 30 points.", S_MANUAL, S_SCRIPT, S_RUNTIME,
		),
		mechanism(
			"flippers", "Three flippers", "other", [did(19), did(46), did(48)], ["switch.right-flipper-button", "switch.left-flipper-button"],
			"Two lower flippers and an upper left one. The buttons switch the coils directly through the relay K1 (19); the CPU does not see them. The upper left flipper is energized through a contact on the lower left one, so it follows it. The ROM raises K1 for play and drops it at a tilt and at game over.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, S_IPDB, part="AQ-25-500/34-4500",
		),
	]


def relationships() -> list[dict]:
	return [
		{"id": f"relationship.{name}-direct-fire", "kind": "direct", "source": sid(switch), "destination": did(coil), "provenance": prov("validated", S_MANUAL, S_RUNTIME)}
		for name, switch, coil in (
			("left-thumper-bumper", 38, 3), ("right-thumper-bumper", 39, 2), ("bottom-thumper-bumper", 40, 1), ("right-slingshot", 36, 5), ("left-slingshot", 37, 4),
		)
	] + [
		{"id": f"relationship.{side}-flipper-relay-gated", "kind": "relay_gated", "source": f"switch.{side}-flipper-button", "destination": did(coil), "provenance": prov("validated", S_MANUAL, S_RUNTIME)}
		for side, coil in (("left", 48), ("right", 46))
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


_SAME = "PinMAME gives it the same generation, displays, flipper column, sound board and input definition as eballdlx, and it runs on the same machine."
_UNREAD = "Its program ROMs could not be read, so it is inferred, not checked, that its lamp loop leaves the auxiliary selectors 8-14 alone, which light the lamps of selectors 0-6 a second time on public 73-79, 89-95, 105-111 and 121-127."


def drivers() -> list[dict]:
	rows = (
		("eballdlx", None, "Eight Ball Deluxe (rev. 15)", "1981", "Bally", "The production ROM set and the reference for this definition; every retained run used it. Pinned by35games.c declares GEN_BY35, seven-digit displays (dispBy7), FLIP_SW(FLIP_L), eight extra lamp columns for the auxiliary lamp driver, and the Squawk & Talk sound board (SNDBRD_BY61). Pinned driver.c dates the set 02/05 although it lists the game under 1981. A comment there says the 1982 Limited Edition used the same ROMs."),
		("eballd14", "eballdlx", "Eight Ball Deluxe (rev. 14)", "1981", "Bally", f"The earlier revision, dated 04/81 in pinned driver.c, the month IPDB gives for the start of production. {_SAME}"),
		("eballdla", "eballdlx", "Eight Ball Deluxe (Free Play)", "2004", "Bally / Oliver", f"A later free-play set. {_SAME}"),
		("eballdlb", "eballdlx", "Eight Ball Deluxe (modified rules rev. 29)", "2007", "Bally / Oliver", f"A later set with modified rules, not run here. The authorized ROM library holds an older revision 24 under this name, not the pinned one. {_UNREAD} Revisions 24 and 32 (eballdlc) have the loop of the production ROM. {_SAME}"),
		("eballdlc", "eballdlx", "Eight Ball Deluxe (modified rules rev. 32)", "2007", "Bally / Oliver", f"A later set with modified rules, not run here. {_SAME}"),
		("eballdld", "eballdlx", "Eight Ball Deluxe (P2/4 Bonus Bugfix)", "2019", "Bally / idleman", f"A 2019 fix of revision 15; IPDB lists a set that only fixes the bonus defect of players 2 and 4. The authorized ROM library does not hold it. {_UNREAD} {_SAME}"),
	)
	return [
		{"id": driver, **({"clone_of": parent} if parent else {}), "description": description, "year": year, "manufacturer": manufacturer, "flags": 0, "physical_compatibility": "identical", "variant_notes": notes}
		for driver, parent, description, year, manufacturer, notes in rows
	]


# ----------------------------------------------------------------------------------------------
# Sources
# ----------------------------------------------------------------------------------------------


def excerpt_entries(source_id: str) -> list[dict]:
	entries = []
	for item in json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))["excerpts"]:
		if item["source"] != source_id:
			continue
		entry = {
			"id": f"excerpt.eight-ball-deluxe.{item['name']}", "locator": item["locator"], "path": f"{EXCERPT_DIR}/{item['name']}.md", "sha256": file_sha256(ROOT / EXCERPT_DIR / f"{item['name']}.md"),
			"method": item.get("method", "manual"), "transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"), "reviewed": True,
		}
		if item.get("image_derivation"):
			entry |= {"image": f"{EXCERPT_DIR}/{item['name']}.webp", "image_sha256": file_sha256(ROOT / EXCERPT_DIR / f"{item['name']}.webp"), "image_derivation": item["image_derivation"]}
		entries.append(entry)
	return entries


S_EXPANDER_LAMPS = tuple(f"photo.eight-ball-deluxe.expander-lamp-pinside-{post}" for post in (4142616, 4142259, 4143522))
PINSIDE_GALLERY = "https://pinside.com/pinball/machine/eight-ball-deluxe/gallery/archive"
# post -> (SHA-256, what the photograph shows)
EXPANDER_LAMP_PHOTOS = {
	4142616: ("942f704956b082d0b57e2a7556122389a0c0faed1672a9210ac54421fbe8ad63", "the expander board, the expander lamp in its standing socket in front of it and the credit lamp beside that"),
	4142259: ("06340b2533ae62faed0a95a4db2f383823f99f5781ced91669c5ab57c2ccc337", "the expander lamp of another machine"),
	4143522: ("e0e1cdfcceeafc4e7ea28faac4c4aed1c4ed88f0134254eda0ecd4cdd64fe894", "a machine without the socket, with the bare wires only"),
}
# page -> (URI, acquisition time, file, SHA-256, what the photograph shows)
PHOTO_RECORDS = {
	"underside-a": ("https://pinside.com/pinball/forum/topic/playfield-undersides-pics-pics-pics", "2026-12-24T11:48:01Z", "underside-7992839.jpg", "b08e66f8216f00de9b6f60bf14966b4a421cb2066102f481e2b62c5f5cbee747", "Photo in post 7992839: the complete wired underside of an Eight Ball Deluxe playfield, square on."),
	"underside-b": (PINSIDE_GALLERY, "2026-12-24T11:47:25Z", "gallery-05.jpg", "7c607d14612061ca574cd4f19579fb4e9878931383a17a5a4b36a729818d7c98", "Gallery photo of the wired underside of another Eight Ball Deluxe playfield."),
	"underside-c-front": (PINSIDE_GALLERY, "2026-12-24T11:47:29Z", "gallery-09.jpg", "b61950ffc1e4e7765125baa521aa6467f09aca798ad73a8c4153415678059e1d", "Gallery photo of the front part of a third machine's wired underside."),
	"underside-c-rear": (PINSIDE_GALLERY, "2026-12-24T11:47:26Z", "gallery-07.jpg", "9aac9293bf206a4c21338a276da4eb058d49d314456e2b459a2db8083112efa2", "Gallery photo of the rear part of the same underside."),
	"topside-c": (PINSIDE_GALLERY, "2026-12-24T11:47:30Z", "gallery-15.jpg", "95dcd553d5e75f2ec7f17497ffd51f1fb730d48b6a0a3c0cee7c3ea60e67205c", "Gallery photo of the top of that playfield with its plastics off."),
}


def photo_sources() -> list[dict]:
	return [
		{"id": PAGE_SOURCES[page], "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": sha256, "original_filename": name,
		 "locator": f"{shows} Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/pinside/{name}. The pixel reads and the fit are in tools/seeds/bally/{SLUG}-photo-register.json.",
		 "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor"}
		for page, (uri, acquired, name, sha256, shows) in PHOTO_RECORDS.items()
	] + [
		{"id": source, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/ebd-solenoid-expander-lamp-location", "acquired_at": "2026-12-24T13:36:00Z", "sha256": sha256, "original_filename": f"expander-lamp-{post}.jpg",
		 "locator": f"Photo in post {post}: {shows}. Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/pinside/expander-lamp-{post}.jpg.",
		 "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor"}
		for source, (post, (sha256, shows)) in zip(S_EXPANDER_LAMPS, EXPANDER_LAMP_PHOTOS.items())
	]


def sources() -> list[dict]:
	runtime = json.loads((ROOT / RUNTIME_SUMMARY).read_text(encoding="utf-8"))
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries eballdlx, eballd14, eballdla, eballdlb, eballdlc and eballdld; acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": (
			 "src/wpc/by35games.c lines 1122-1181 (the six drivers: INITGAME2 GEN_BY35, dispBy7, FLIP_SW(FLIP_L), 8 extra lamp columns, SNDBRD_BY61); src/wpc/driver.c lines 259-264 (ROM dates) and 305 (the Limited Edition comment); "
			 "src/wpc/by35.c and by35.h (lamp strobes, solenoid decoder, continuous outputs, diagnostic inputs -7 to -5, option switch defaults); src/wpc/core.c (core_updateSw: the flipper column and the flipper outputs 45-48). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "BSD-3-Clause for the BY35 driver files; PinMAME old MAME license for the unmarked core.c and driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by35 as last changed at the revision given: public ranges for switches, option switches, solenoids and lamps, and the profile-local identities 1-4 for general illumination, which no controller output drives", "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=762", "acquired_at": "2026-12-24T12:23:19Z", "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb762.html",
		 "locator": "IPDB machine id 762: Eight Ball Deluxe, Bally Manufacturing Corporation, manufactured April 1981, model 1220, MPU Bally AS-2518-35, 8,250 units (confirmed); design George Christian, art Margaret Hudson.",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_MANUAL, "kind": "manual", "uri": f"external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb-762/{MANUAL_NAME}", "sha256": MANUAL_SHA, "original_filename": MANUAL_NAME, "source_id": S_IPDB, "acquired_at": "2026-12-24T11:45:04Z",
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": (
			 f"54-page scan of the Bally game #1220 instructions with schematics, from https://www.ipdb.org/files/762/{MANUAL_NAME}. PDF pages 7 and 13: bookkeeping and score levels, both with a use of push button S33; 8-9: features and scoring; 10-13: game adjustments; 17: recommended settings; 22: solenoid and switch self-test tables; "
			 "23: Figure V; 25: parts list; 41: cabinet W-1186-9c; 42: playfield W-1192-28c; 43: back box W-1187-28c; 46: solenoid driver W-1183-32c; 48: auxiliary lamp driver W-1207-6c; 49: lamp driver W-1182-32c; 50: solenoid expander W-1251 b."
		 ),
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		*photo_sources(),
		{"id": S_AUX_SCAN, "kind": "rom_static_analysis", "uri": f"internal:{AUX_SCAN_PATH.relative_to(ROOT).as_posix()}", "revision": PINMAME_REVISION, "sha256": file_sha256(AUX_SCAN_PATH), "acquired_at": "2026-12-24T15:10:00Z",
		 "locator": (
			 "tools/by35_auxiliary_lamp_scan.py over the eballdlx, eballd14, eballdla and eballdlc program ROMs, whose CRC32 it checks: the lamp interrupt's loop at $5114 strobes the auxiliary board with selectors 0-7 and is the only code that sends it lamp data. "
			 "Every other store to that strobe register belongs to the display strobe ($58d0, $58d8), made with $0088 at $FF, or to the start-up checks ($59f0-$5b25). The pinned sets eballdlb and eballdld were not at hand; the result also lists revision 24 of the modified rules, which the archive eballdlb.zip holds and which has the same loop at the same address as revision 32 (eballdlc). acquired_at is when the result was generated"
		 ),
		 "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/eight-ball-deluxe-1981/extracted-vpxtool/script.vbs", "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": "2026-08-07T19:00:01Z",
		 "locator": "The retained table's embedded script: cGameName eballdlx, the solenoid callbacks that branch on lamp 52 (lines 77-108) and the lamp bindings (lines 477-679)", "license": "NOASSERTION", "attribution": "bord, based on a script by 32assassin", "excerpts": excerpt_entries(S_SCRIPT)},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/eight-ball-deluxe-1981/source/Eight Ball Deluxe (Bally 1980).vpx", "sha256": TABLE_SHA, "original_filename": "Eight Ball Deluxe (Bally 1980).vpx", "known_working": True, "acquired_at": "2026-08-07T19:00:01Z",
		 "locator": (
			 f"bord's table version 1.0.1, extracted with vpxtool into {EXTRACTION_FILE_COUNT} files and {EXTRACTION_BYTE_COUNT:,} bytes, manifest {SEED['extraction_manifest_sha256']} by the algorithm of tools/build_external_evidence_manifest.py; bounds {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. "
			 f"Every object used is frozen in tools/seeds/bally/{SLUG}-spatial.json; its playfield picture is the frame of the photo register."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "bord"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-24T14:20:00Z",
		 "locator": f"{len(runtime['runtime']['raw_runs'])} pinned LibPinMAME runs of eballdlx from empty NVRAM: the solenoid and switch self tests, the flippers and the tilt, a game to the extra ball, a two-player game and a game played to its end",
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
			"id": MACHINE_ID, "name": "Eight Ball Deluxe", "manufacturer": "Bally", "year": 1981, "kind": "physical_pinball", "ipdb_id": 762, "opdb_id": "G5KXk-MLB9V",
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


PROJECTIONS = [
	{"devices": ["solenoid.8"], "class": f"`solenoid.8.effect.2` and `.effect.3` are the reset coils under the rear and front end of the seven-target bank, read on the first underside photograph inside its controls. The coils hang below the wood, so the positions are good to about {PHOTO_SEED['bank_reset_coils']['second_limit']}. Both stand just beyond the end targets, as Figure V marks them, they are centred on the middle target along the bank, and a second photograph shows the front one within that distance. That second read lies outside the second photograph's controls, so it is only a coarse check"},
	{"devices": ["solenoid.10"], "class": "`solenoid.10.effect.1` is the front target of the in-line bank, where Figure V marks the reset; the coil itself is not placed"},
	{"devices": [f"solenoid.{number}" for number in (7, 9, 10, 11, 12, 13, 14, 15)], "class": "a drop target coil at the target it moves"},
	{"devices": ["solenoid.4", "solenoid.5"], "class": "a slingshot coil at the centre of the table's slingshot wall"},
	{"devices": ["solenoid.1", "solenoid.2", "solenoid.3", "switch.matrix-38", "switch.matrix-39", "switch.matrix-40", "lamp.70", "lamp.86", "lamp.102"], "class": "coil, skirt switch and lamp of a thumper bumper at the bumper's centre"},
	{"devices": ["solenoid.8", "solenoid.9", "switch.matrix-34", "switch.matrix-8"], "class": "saucer and outhole: the kicker and the switch share the hole"},
	{"devices": ["lamp.1-116"], "class": "a lamp below an insert at the centre of its insert; every playfield lamp except the bumper, lane strobe and credit lamps"},
]
EXCLUDED_OBJECTS = [
	"GI_1-GI_25 are not used as positions: the sockets are measured on photographs. GI_12, at the star rollover, stands where no photograph shows a socket.",
	"l59 is not used: the hole for the credit indicator is measured instead.",
	"L101, L117, L118, L119 and their second lights are used only as checks of the measured lane sockets.",
	"l11 is the light of the playfield shoot-again insert, which the driver sheet gives to public 43; the table lights it from 11.",
	"The lights with the suffix b, the G.I. overlay lights and the flasher objects are render helpers.",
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
		"coordinate_convention": {"space": "playfield", "x": "x/952; 0=left, 1=right in player view", "y": "y/1974; 0=rear/backglass end, 1=apron end in player view", "source_bounds": BOUNDS},
		"coverage": {"status": "author_ready", "missing": []},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"],
		"source_hashes": {
			"vpx_table_sha256": TABLE_SHA, "extraction_manifest_sha256": SEED["extraction_manifest_sha256"], "spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH), "manual_sha256": MANUAL_SHA,
		},
		"extraction": {"file_count": EXTRACTION_FILE_COUNT, "byte_count": EXTRACTION_BYTE_COUNT},
		"placement_count": len(placements),
		"placement_status_counts": {"validated": len(placements)},
		"not_applicable_counts": counts,
		"not_applicable_inputs": reasons["inputs"],
		"not_applicable_outputs": reasons["outputs"],
		"table_points": {
			"rule": "Each table object used for a placement must lie within the limit of the same insert, slot or hole on the bare playfield picture, or generation fails. The targets that stand in the long opening on the right must lie inside it.",
			"limit": PHOTO_SEED["table_checks"]["limit"], "offsets": TABLE_OFFSETS, "opening": PHOTO_SEED["table_checks"]["opening"],
		},
		"photo_register": {
			"rule": (
				"The retained table's playfield picture shows the bare playfield in the table's own frame. Each photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position on another page must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"], "positions": positions, "open_holes": REGISTER["open_holes"],
			"extrapolated_checks": extrapolated,
		},
		"projections": PROJECTIONS,
		"excluded_objects": EXCLUDED_OBJECTS,
		"unresolved": [],
		"promotion_decision": "Author ready: every playfield device has a validated placement, from a table point that the bare playfield picture confirms or from the photo register, and no authoring question is open.",
	}
	illumination = {key: item for key, item in sorted(positions.items()) if key.startswith("gi.")}
	outside = lambda check: " (extrapolated)" if check.get("enclosed") is False else ""
	row = lambda key, item: f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(check['offset']) + outside(check) for check in item['checks'])} |"
	lines = [
		"# Eight Ball Deluxe (Bally 1981) spatial audit",
		"",
		f"Coverage: **author_ready**. {report['promotion_decision']}",
		"",
		f"The coordinate frame is bord's retained table at SHA-256 `{TABLE_SHA}` (extraction of {EXTRACTION_FILE_COUNT} files, {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). "
		f"Its bounds are {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. Table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured coordinates carry three.",
		"",
		f"There are {len(placements)} placements, all validated. Every other device carries a `not_applicable` record ({', '.join(f'{count} {reason}' for reason, count in counts.items())}).",
		"",
		"## Table points checked against the playfield",
		"",
		"The table's playfield picture shows the bare playfield with its printed inserts, slots and holes. A reader who had not seen any table data measured them. "
		f"{len(TABLE_OFFSETS)} table objects were then compared with the part they stand for: the largest offset is {table_largest}, against a limit of {PHOTO_SEED['table_checks']['limit']}. "
		f"The {len(PHOTO_SEED['table_checks']['opening']['objects'])} targets of the two rows on the right stand in one long opening, and each table object lies inside it. "
		"The lamp sockets sit below the insert centres: the first underside photograph, fitted through those sockets, puts each of them within "
		f"{REGISTER['pages']['underside-a']['leave_one_out_max']} of its insert when that socket is left out of the fit.",
		"",
		"## Parts measured on photographs",
		"",
		"The table does not show the general illumination sockets, the lane strobe sockets, the slingshot, rebound and panel tilt contacts or the credit lamp reliably. They were measured on photographs of three machines and compared with the drilled holes.",
		"",
		"| Page | Photograph | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()),
		"",
		f"Each position is confirmed on another page; the largest offset is {largest} against a limit of {PHOTO_SEED['limit']}. "
		f"For {', '.join(f'`{key}`' for key in extrapolated)} the controls do not surround the point on the page that checks it. Each of these points is itself read on the bare playfield picture or inside the controls of its photograph, which generation enforces, so only the check is an extrapolation.",
		"",
		"| Position | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(row(key, item) for key, item in sorted(positions.items()) if key not in illumination),
		"",
		"## General illumination",
		"",
		f"The playfield string has {len(illumination)} sockets. The playfield sheet prints \"(23)\". A reader listed every open hole of lamp size in the bare playfield, {len(REGISTER['open_holes'])} in all; every hole that is not a socket has another known use.",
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
	outputs = ((args.knowledge, KNOWLEDGE_SOURCE_PATH.read_bytes()), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")), (target, definition))
	if args.check:
		drifted = [path for path, want in outputs if not path.exists() or path.read_bytes() != want]
		for path in drifted:
			print(f"canonical content mismatch: {path}", file=sys.stderr)
		if drifted:
			return 1
		print("Eight Ball Deluxe definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	for path, want in outputs:
		write_bytes(path, want)
		print(f"wrote {path}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

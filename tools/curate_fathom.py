#!/usr/bin/env python3
"""Deterministic curator for Bally Fathom (1981).

Regenerates the definition, its knowledge note and its spatial audit report from the tables below and
the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check`` refuses
drift and never writes; ``--regenerate`` writes. Generation never reads the external evidence roots;
``tests/test_fathom.py`` rechecks the seeds against them when they are present.

Six facts here look like tidy-ups and are not:

- the printed solenoid numbers are the ROM's self-test order, not public addresses; the printed switch
  numbers are public addresses;
- public lamp 47 is no lamp but the relay that gives five solenoid addresses a second coil;
- public lamp 12 is the right thumper bumper and 28 the bottom one; the retained table swaps them;
- the retained table's lights L40 and L56 stand at each other's inserts;
- the blue and green "captive balls" are balls held in the two saucers;
- the outermost lane on each side is the return lane and the inner one the outlane.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402

MACHINE_ID = "bally.fathom.1981"
SLUG = "fathom-1981"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
SEEDS = ROOT / "tools" / "seeds" / "bally"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
PHOTO_SEED_PATH = SEEDS / f"{SLUG}-photo-register.json"
CAMERA_SEED_PATH = SEEDS / f"{SLUG}-cameras.json"
EXCERPT_SEED_PATH = SEEDS / f"{SLUG}-excerpts.json"
AUX_SCAN_PATH = SEEDS / f"{SLUG}-auxiliary-lamp-scan.json"
OPTION_SEED_PATH = SEEDS / f"{SLUG}-option-switches.json"
KNOWLEDGE_SOURCE_PATH = SEEDS / f"{SLUG}-knowledge.md"
RUNTIME_SUMMARY = f"evidence/runtime/by35/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
PROFILE_REVISION = "f17369b57ca2683db4d6ad2e0ee228ef8e156325"
PROFILE_COMMITTED_AT = "2026-12-24T13:39:06Z"
MANUAL_NAME = "Bally_1981_Fathom_English_Manual.pdf"
MANUAL_SHA = "ce44bcc4470f395ed1498350079bb435e5dbced75daa948471eee33cd93d5e07"
SCHEMATICS_NAME = "Bally_1981_Fathom_Schematics.pdf"
SCHEMATICS_SHA = "badb849dcf110846335967024596d2e3853cfef531eae36a6e88d649aedb47a9"
IPDB_PAGE_SHA = "52fea5afa59b90f4a6aa6ae6e646f5e896456efed4fceb6cc75b4ebee0505baf"
TABLE_SHA = "131f29d16bb2d311450c5409981ad0ee7c4664a065f40fd1a4617fd1a09b01a7"
SCRIPT_SHA = "b28721214317659c5469ae1612f7316acb293ae4fdc405f6df2791859c2429ac"
SCAN_TABLE_SHA = "e44a0368df6aafb77ad76179554019d12eac597aaa077bd234f1d11e23b9690f"
SCAN_SHA = "37c02edc8f0f17c0f8ffb928c55bd1a123b8926df635e4612444f59255fc114c"
EXTRACTION_FILE_COUNT = 1259
EXTRACTION_BYTE_COUNT = 87975187

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by35"
S_IPDB = "ipdb.bally.fathom.1981"
S_MANUAL = "manual.bally.fathom.1981"
S_SHEETS = "manual-schematics.bally.fathom.1981"
S_TABLE = "vpx-table.fathom-bally-1981"
S_SCRIPT = "vpx-script.fathom-bally-1981"
S_SCAN = "vpx-table.fathom-vintage-mod-1-2"
S_RUNTIME = "runtime.fathom.harness"
S_AUX_SCAN = "rom-static.fathom.auxiliary-lamp-loop"
S_OPTIONS = "rom-static.fathom.option-switches"
S_STRIPPED = "photo.fathom.underside-stripped-pinside-6219395"
S_WIRED = "photo.fathom.underside-wired-pinside-6219395"
S_BARE = "photo.fathom.bare-playfield-pinside-4363218"
S_TOPSIDE = "photo.fathom.topside-pinside-6239774"
S_TROUGH = "photo.fathom.trough-pinside-3506110"
S_FRONT_A = "photo.fathom.underside-front-pinside-6227692"
S_FRONT_B = "photo.fathom.underside-front-pinside-6222704"
S_BUMPERS = "photo.fathom.bumper-wiring-pinside-6233512"
S_ASSEMBLED = "photo.fathom.underside-assembled-pinside-6222258"
S_CREDIT = "photo.fathom.credit-lamp-pinside-6246039"
# Register page -> source of its picture. The frame page is a scan that another table carries.
PAGE_SOURCES = {
	"playfield-scan": S_SCAN,
	"underside-stripped": S_STRIPPED,
	"underside-wired": S_WIRED,
	"topside-bare": S_BARE,
	"topside-front": S_TOPSIDE,
	"trough-labelled": S_TROUGH,
}

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
REGISTER = playfield_register.evaluate(PHOTO_SEED, {name: (item["x"], item["y"]) for name, item in OBJECTS.items()})
OPENING_OBJECTS = {name for opening in PHOTO_SEED["table_checks"]["openings"] for name in opening["objects"]}
CAMERA_SEED = json.loads(CAMERA_SEED_PATH.read_text(encoding="utf-8"))
_ground = CAMERA_SEED["ground_points"]
CAMERAS = photo_cameras.evaluate(CAMERA_SEED, {name: (x / _ground["image"]["width"], y / _ground["image"]["height"]) for name, (x, y) in _ground["pixels"].items()})
PANEL_TILT = CAMERAS["parts"]["tilt-weight"]
del _ground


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
	"""Refuse a position whose own measurement is an extrapolation that the seed does not claim as one.

	A read on the bare playfield scan is in the frame itself. A read on a photograph must lie inside
	the hull of that photograph's controls, without the controls at the measured part, or its position
	must pass the register's extrapolation rule on two photographs.
	"""
	points = {name: (item["x"], item["y"]) for name, item in OBJECTS.items()}
	for name, item in seed["positions"].items():
		page = seed["pages"][item["page"]]
		if page.get("frame") == "table" or "extrapolation" in item:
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


def reach_note(*keys: str) -> str:
	"""What a note has to say about a position that lies outside the controls of its photographs."""
	claims = [REGISTER["positions"][key]["extrapolation"] for key in keys]
	return " ".join(
		f"It lies outside the controls of both photographs; they agree within {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})." for claim in claims
	)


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

STROBE_WIRES = ("51", "70", "93", "53", "31", "72")
RETURN_WIRES = ("54", "63", "57", "78", "60", "56", "65", "52")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = {0: "15", 1: "65", 2: "20", 5: "25", 6: "27", 7: "30"}
CAPACITORS = {17, 38, 39, 40}
CABINET = {
	6: "cabinet.start", 7: "cabinet.right-flipper-button-contact", 9: "cabinet.coin.3", 10: "cabinet.coin.1", 11: "cabinet.coin.2", 16: "cabinet.slam-tilt",
}
QUANTITY = {3: 2, 15: 3, 16: 2, 19: 2, 20: 3, 36: 2, 37: 2}
UNUSED_POSITIONS = (8, 41, 45)

# public -> (label, type, printed description)
SWITCHES = {
	1: ("Outhole", "leaf", "OUTHOLE"),
	2: ("#1 Left of Outhole", "leaf", "#1 LEFT OF OUTHOLE"),
	3: ("#2 Left and #1 Right of Outhole", "leaf", "#2 LEFT AND #1 RIGHT OF OUTHOLE"),
	4: ("Top Saucer", "leaf", "TOP SAUCER"),
	5: ("Right Saucer", "leaf", "RIGHT SAUCER"),
	6: ("Credit Button", "button", "CREDIT BUTTON"),
	7: ("Right Flipper Button", "button", "RIGHT FLIPPER BUTTON"),
	9: ("Coin III (Right)", "leaf", "COIN III (RIGHT)"),
	10: ("Coin I (Left)", "leaf", "COIN I (LEFT)"),
	11: ("Coin II (Middle)", "leaf", "COIN II (MIDDLE)"),
	12: ('"C" Lane', "leaf", '"C" LANE'),
	13: ('"B" Lane', "leaf", '"B" LANE'),
	14: ('"A" Lane', "leaf", '"A" LANE'),
	15: ("Tilt", "tilt", "TILT (3)"),
	16: ("Slam Tilt", "tilt", "SLAM (2)"),
	17: ("Right Center Target", "leaf", "RIGHT CENTER TARGET"),
	18: ("Spinner", "leaf", "SPINNER"),
	19: ("10 Point and 6 Drop Target Rebound", "leaf", "10 POINT AND 6 DROP TARGET REBOUND"),
	20: ("3 Left Rollover Buttons", "button", "3 LEFT ROLLOVER BUTTONS"),
	21: ("Right Return Lane", "leaf", "RIGHT RETURN LANE"),
	22: ("Right Outlane", "leaf", "RIGHT OUTLANE"),
	23: ("Left Outlane", "leaf", "LEFT OUTLANE"),
	24: ("Left Return Lane", "leaf", "LEFT RETURN LANE"),
	25: ("Top Saucer Rollover Button", "button", "TOP SAUCER ROLLOVER BUTTON"),
	26: ("Right Saucer Rollover Button", "button", "RIGHT SAUCER ROLLOVER BUTTON"),
	27: ("Left Side Drop Target F (Bottom)", "leaf", "LEFT SIDE DROP TARGET F (BOTTOM)"),
	28: ("Left Side Drop Target E", "leaf", "LEFT SIDE DROP TARGET E"),
	29: ("Left Side Drop Target D", "leaf", "LEFT SIDE DROP TARGET D"),
	30: ("Left Side Drop Target C", "leaf", "LEFT SIDE DROP TARGET C"),
	31: ("Left Side Drop Target B", "leaf", "LEFT SIDE DROP TARGET B"),
	32: ("Left Side Drop Target A (Top)", "leaf", "LEFT SIDE DROP TARGET A (TOP)"),
	33: ("#3 Middle Drop Target", "leaf", "#3 MIDDLE DROP TARGET"),
	34: ("#2 Middle Drop Target", "leaf", "#2 MIDDLE DROP TARGET"),
	35: ("#1 Middle Drop Target", "leaf", "#1 MIDDLE DROP TARGET"),
	36: ("Right Slingshot", "leaf", "RIGHT SLINGSHOT"),
	37: ("Left Slingshot", "leaf", "LEFT SLINGSHOT"),
	38: ("Right Thumper Bumper", "leaf", "RIGHT THUMPER BUMPER"),
	39: ("Bottom Thumper Bumper", "leaf", "BOTTOM THUMPER BUMPER"),
	40: ("Left Thumper Bumper", "leaf", "LEFT THUMPER BUMPER"),
	42: ("3rd Blue Inline Drop Target", "leaf", "3RD BLUE INLINE DROP TARGET"),
	43: ("2nd Blue Inline Drop Target", "leaf", "2ND BLUE INLINE DROP TARGET"),
	44: ("1st Blue Inline Drop Target", "leaf", "1ST BLUE INLINE DROP TARGET"),
	46: ("3rd Green Inline Drop Target", "leaf", "3RD GREEN INLINE DROP TARGET"),
	47: ("2nd Green Inline Drop Target", "leaf", "2ND GREEN INLINE DROP TARGET"),
	48: ("1st Green Inline Drop Target", "leaf", "1ST GREEN INLINE DROP TARGET"),
}
SWITCH_OBJECTS = {
	**{number: (f"sw{number}",) for number in (4, 5, 12, 13, 14, *range(21, 36), 42, 43, 44, 46, 47, 48)},
	20: ("sw20a", "sw20b", "sw20c"), 38: ("Bumper2",), 39: ("Bumper3",), 40: ("Bumper1",),
}
# Address -> placement id suffix -> measured position.
MEASURED_SWITCHES = {
	1: {"": "switch.1"},
	2: {"": "switch.2"},
	3: {"": "switch.3.left", ".2": "switch.3.right"},
	17: {"": "switch.17"},
	18: {"": "switch.18"},
	19: {".1": "switch.19.right", ".2": "switch.19.left"},
	36: {"": "switch.36.rear", ".2": "switch.36.front"},
	37: {"": "switch.37.rear", ".2": "switch.37.front"},
}
_BLUE = "It advances the blue bonus by one step."
_GREEN = "It advances the green bonus by one step."
_IN_LINE = "It stays down until its bank is raised."
SWITCH_NOTES = {
	1: f"The contact under the ball that the outhole kicker (7) sends to the shooter lane. A game starts with all three ball contacts (1, 2, 3) closed. {reach_note('switch.1')}",
	2: f"The contact of the next ball to the left of the outhole. {reach_note('switch.2')}",
	3: (
		"Two leaf contacts in parallel in the ball trough: the leftmost one, under the third ball (first placement), and one just to the right of the outhole (second placement). An owner's labelled photograph shows both. "
		"The second one is only 0.04 of the playfield width away from the outhole contact, less than a ball's diameter; no source says in which situation it closes alone. In the runs opening this address after a serve started the ball and closing it drained the ball. "
		f"{reach_note('switch.3.left', 'switch.3.right')}"
	),
	4: "The saucer at the end of the rear lane, behind the three blue in-line targets. A ball that rests here is one of the two \"captive balls\". When the ball in play is caught here, the ROM raises the blue in-line bank (coil 1), puts the arrow 15 out and serves another ball (7). Hold the switch closed until coil 13 fires with the expander relay (lamp 47) at rest.",
	5: "The saucer at the rear end of the right lane, behind the three green in-line targets. A ball that rests here is one of the two \"captive balls\". When the ball in play is caught here, the ROM raises the green in-line bank (coil 4), puts the arrow 31 out and serves another ball (7). Hold the switch closed until coil 14 fires with the expander relay (lamp 47) at rest.",
	6: "The cabinet sheet calls it CREDIT RESET. With a credit and the balls in the trough it starts a game.",
	7: (
		"A second contact on the right flipper button, wired to the playfield switch matrix. In play a closure moved the lit lane letter (10, 26, 42) one lane on. It does not drive the flipper: that is the button's own contact, public 82. "
		"A recreation has to close 7 and 82 together."
	),
	12: f"The right one of the three top lanes. In play it lit the letter C (10), the right bumper (12) and one green bonus step. {_GREEN}",
	13: "The middle one of the three top lanes. In play it lit the letter B (26) and the bottom bumper (28). It advances the blue and the green bonus by one step.",
	14: f"The left one of the three top lanes. In play it lit the letter A (42) and the left bumper (44). {_BLUE}",
	15: (
		"Three normally open contacts in parallel. The placement is the panel tilt, a weighted blade that hangs under the playfield at the front right; it was located from two photographs of the underside, about "
		f"{-PANEL_TILT['height']} units below the surface. The other two are in the cabinet, on the left side near the front door: the plumb bob, and above it the ball tilt (\"roll cage\" on the cabinet sheet). "
		"In play a closure dropped the flipper relay (19) and, for a moment, the coin lockout (18), lit TILT (61), killed the flippers and knocked all six in-line targets down."
	),
	16: "Two contacts, each with its own diode: one on the coin door and one in the cabinet.",
	17: "The fixed target on the right side, in front of the right bumper. It advances the bonus of the arrow that is lit (36 green, 52 blue), and in the runs it lit the spinner (60). With lamp 62 on it gives the extra ball: 11 and 43 came on.",
	18: "The spinner at the entrance of the left lane. In play a closure also switched the advance arrows between green (36) and blue (52). The placement is the hole at its right end, where the switch sits below the wood; Figure V draws the number there too. The spinner itself hangs across the lane, its middle 0.05 further left.",
	19: "Two leaf contacts in parallel: the 10 point rebound at the rubber in front of the right bumper (first placement) and the rebound behind the six-target bank, in the side arm of the bank's slot (second placement). In play a closure switched the advance arrows between green (36) and blue (52).",
	20: "Three star rollover buttons in the lane at the rear left, from front to rear, lit by the chase lamps 65, 81 and 97. The ROM drives nothing on a closure.",
	21: f"The outermost lane on the right. A ball in it comes back to the right flipper. {_GREEN} Lamp 1 lights its 50,000.",
	22: f"The inner one of the two lanes on the right; the ball is lost. {_BLUE} Lamp 17 lights its special.",
	23: f"The inner one of the two lanes on the left; the ball is lost. {_GREEN} Lamp 33 lights its special.",
	24: f"The outermost lane on the left. A ball in it comes back to the left flipper. {_BLUE} Lamp 49 lights its 50,000.",
	25: "The star button in the rear lane in front of the top saucer. General illumination lights it. The insert shows 50,000. The ROM drives nothing on a closure.",
	26: "The star button in the right lane in front of the right saucer. General illumination lights it. The insert shows 50,000. The ROM drives nothing on a closure.",
	**{number: f"Target {letter} of the six-target bank on the left side, A at the rear to F at the front; it is {colour}. {_BLUE if colour == 'blue' else _GREEN} It stays down until coil 2 raises the whole bank." for number, letter, colour in (
		(27, "F", "blue"), (28, "E", "green"), (29, "D", "blue"), (30, "C", "green"), (31, "B", "blue"), (32, "A", "green"))},
	**{number: f"Target {name} of the three-target bank below the bottom bumper, 1 at the left to 3 at the right. It advances the lit bonus and stays down until coil 3 raises the whole bank." for number, name in ((33, 3), (34, 2), (35, 1))},
	36: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 12 on a closure.",
	37: "Two parallel contacts, one near each end of the slingshot rubber. The ROM fires coil 11 on a closure.",
	38: "The ROM fires coil 10 on a closure.",
	39: "The ROM fires coil 9 on a closure.",
	40: "The ROM fires coil 8 on a closure.",
	42: f"The last target in front of the top saucer. When it falls while a ball is trapped behind it, the ROM frees that ball with coil 13. {_IN_LINE}",
	43: f"The middle blue in-line target. When it falls, 4X comes on (21) and lamp 40 says that the next one frees the ball. {_IN_LINE}",
	44: f"The first blue in-line target, the one at the left. When it falls, 3X comes on (5). {_IN_LINE}",
	46: f"The last target in front of the right saucer. When it falls while a ball is trapped behind it, the ROM frees that ball with coil 14. {_IN_LINE}",
	47: f"The middle green in-line target. When it falls, 4X comes on (25) and lamp 56 says that the next one frees the ball. {_IN_LINE}",
	48: f"The first green in-line target, the one at the front. When it falls, 3X comes on (9). {_IN_LINE}",
}


def matrix_wiring(number: int) -> dict:
	strobe, row = divmod(number - 1, 8)
	board = {"board": "MPU A4 (AS-2962-28)"}
	if number in CABINET and number != 7:
		return {
			**board, "control_connection": f"A4J3-{strobe + 2}", "control_wire": CABINET_STROBE_WIRES[strobe],
			"return_connection": f"A4J3-{row + 9}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	return {
		**board, "control_connection": "A4J4-8" if strobe == 5 else f"A4J2-{strobe + 1}", "control_wire": STROBE_WIRES[strobe],
		"return_connection": f"A4J2-{row + 8}", "return_wire": RETURN_WIRES[row],
	}


def sid(number: int) -> str:
	return f"switch.matrix-{number}"


def switch_spatial(number: int) -> dict:
	device = sid(number)
	if number in CABINET:
		return not_applicable("cabinet_or_service", S_MANUAL, S_SHEETS)
	if number == 15:
		return located(placement(f"{device}.sensor", "sensor", (PANEL_TILT["x"], PANEL_TILT["y"]), S_FRONT_A, S_FRONT_B, S_SCAN, S_MANUAL))
	if number in MEASURED_SWITCHES:
		return located(*(measured(f"{device}.sensor{suffix}", "sensor", key, S_MANUAL) for suffix, key in MEASURED_SWITCHES[number].items()))
	objects = SWITCH_OBJECTS[number]
	suffixes = [""] if len(objects) == 1 else [f".{index}" for index in range(1, len(objects) + 1)]
	return located(*(from_table(f"{device}.sensor{suffix}", "sensor", obj) for suffix, obj in zip(suffixes, objects)))


def matrix_switch(number: int) -> dict:
	label, switch_type, printed = SWITCHES[number]
	notes = [SWITCH_NOTES[number]] if number in SWITCH_NOTES else ["On the coin door."]
	if number in CAPACITORS:
		notes.append("The playfield sheet draws a .05 MFD capacitor across this contact.")
	if number == 15:
		notes.append("The wiring given is that of the panel tilt; the two cabinet contacts hang between A4J3-3 (wire 14) and A4J3-15 (wire 27) with a diode and a .05 MFD capacitor of their own.")
	notes.append(f'The manual prints "{printed}" for self-test number {number:02d}, and the ROM\'s switch test shows {number} while the host closes this address.')
	location = "Playfield and cabinet" if number == 15 else "Cabinet side" if number == 7 else "Cabinet or coin door" if number in CABINET else "Playfield"
	physical: dict = {"switch_type": switch_type, "location": location, "notes": " ".join(notes)}
	if number in QUANTITY:
		physical["quantity"] = QUANTITY[number]
	refs = [S_MANUAL, S_SHEETS, S_RUNTIME, S_PROFILE]
	if number not in CABINET and number != 15:
		refs.append(S_SCRIPT)
	return {
		"id": sid(number), "label": label, "kind": "switch", **({"roles": [CABINET[number]]} if number in CABINET else {}),
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(*numbered_aliases("switch", number), ("manual.self-test", f"{number:02d}")),
		"normally_closed": False, "availability": "used", "physical": physical, "wiring": matrix_wiring(number),
		"provenance": prov("validated", *refs), "spatial": switch_spatial(number),
	}


def unused_switch(number: int) -> dict:
	return {
		"id": sid(number), "label": f"Unused Switch Matrix Position {number}", "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(*numbered_aliases("switch", number), ("manual.self-test", f"{number:02d}")), "availability": "unused",
		"physical": {"notes": f"The self-test table leaves the description of number {number:02d} blank and the wiring sheets name no contact there. The ROM's switch test still shows {number} when the address is closed."},
		"provenance": prov("validated", S_MANUAL, S_SHEETS, S_RUNTIME, S_PROFILE), "spatial": not_applicable("unused", S_MANUAL, S_SHEETS),
	}


SERVICE_SWITCHES = {
	-7: ("switch.self-test", "Self Test Switch", "used", "The push button inside the coin door. The cabinet sheet wires it from A4J3-1 (wire 10) to A3J2-7 (wire 31). Presses step the ROM through the lamp, display, solenoid, sound and switch tests and then the bookkeeping positions. In the runs a press of a quarter of a second registered; one that fell on a coil change of the solenoid test did not.", (S_MANUAL, S_SHEETS, S_CORE, S_RUNTIME)),
	-6: ("switch.cpu-diagnostic", "MPU Push Button S33 (CPU Diagnostic)", "optional", "The push button on the MPU module A4 in the back box. Pinned by35.c raises the processor's NMI line from this input (BY35_SWCPUDIAG). No retained run presses it.", (S_CORE,)),
	-5: ("switch.sound-diagnostic", "Sound Diagnostic Line", "optional", "The self-test input of the Squawk & Talk module (BY35_SWSOUNDDIAG in pinned by35.h), not an operator control of the game.", (S_CORE,)),
}


def service_switch(number: int) -> dict:
	device, label, availability, notes, refs = SERVICE_SWITCHES[number]
	return {
		"id": device, "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(("pinmame.switch", number)),
		"roles": ["service.self-test" if number == -7 else "service.diagnostic"], "normally_closed": False, "availability": availability, "physical": {"switch_type": "button" if number == -7 else "other", "notes": notes},
		"provenance": prov("validated", S_PROFILE, *refs), "spatial": not_applicable("cabinet_or_service", S_CORE),
	}


FLIPPER_BUTTONS = {
	82: ("switch.right-flipper-button", "Right Flipper Button (Flipper Contact)", "right", (45, 46), "A3J2-1 (wire 10)"),
	84: ("switch.left-flipper-button", "Left Flipper Button (Flipper Contact)", "left", (47, 48), "A3J2-2 (wire 20)"),
}
FLIPPER_COLUMN = {81: "lower right end of stroke", 83: "lower left end of stroke", 85: "upper right end of stroke", 86: "upper right button", 87: "upper left end of stroke", 88: "upper left button"}


def flipper_column_switch(number: int) -> dict:
	item = {"kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases(*numbered_aliases("switch", number))}
	if number in FLIPPER_BUTTONS:
		device, label, side, outputs, pin = FLIPPER_BUTTONS[number]
		extra = " The button's second contact is matrix switch 7, which the ROM does see." if side == "right" else " The ROM does not see the left button at all."
		return {
			**item, "id": device, "label": label, "normally_closed": False, "availability": "used", "roles": [f"flipper.lower.{side}.button"],
			"physical": {
				"switch_type": "button", "location": "Cabinet side",
				"notes": (
					f"This contact of the {side} cabinet button is not in the switch matrix. The cabinet sheet wires it to the solenoid driver at {pin}, and a contact of the flipper enable relay (19) passes it to the coil. "
					f"PinMAME reads it on its flipper column: while the relay is up, holding {number} raised {outputs[0]} and {outputs[1]} in play, and after a tilt it raised nothing.{extra}"
				),
			},
			"provenance": prov("validated", S_CORE, S_PROFILE, S_SHEETS, S_RUNTIME), "spatial": not_applicable("cabinet_or_service", S_SHEETS),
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

IDLE_DIPS = (14, 15, 21)
_CHUTE = "One of the five option switches that set the credits per coin of {chute}. The manual gives a table of thirty-one combinations and no meaning for a single switch."
# number -> (label, notes)
DIPS = {
	**{n: (f"Coin chute #1 (hinge side) credits-per-coin selector bit {n}", _CHUTE.format(chute="coin chute 1, on the hinge side (S1-S5)")) for n in range(1, 6)},
	6: ("End of game balls in saucer", "ON: a ball in a saucer stays there at the end of the game. OFF: it is kicked out."),
	7: ("Collect bonus special", "ON: the bonus special scores with either the blue or the green bonus at its maximum. OFF: only with both."),
	8: ("Extra ball lite flashing time", "ON: the extra ball light flashes for 10 seconds. OFF: for 6 seconds."),
	**{n: (f"Coin chute #3 (right side) credits-per-coin selector bit {n - 8}", _CHUTE.format(chute="coin chute 3, on the right side (S9-S13)")) for n in range(9, 14)},
	16: ("A-B-C special lite", "ON: the light alternates, so more than one replay can be collected. OFF: one replay per ball."),
	**{n: (f"Coin chute #2 (center) credits-per-coin selector bit {n - 16}", "One of the four option switches that set the credits per coin of the center chute (S17-S20). All four off gives the settings of chute 1; the other fifteen combinations give 1 to 15 credits for one coin.") for n in range(17, 21)},
	22: ("Blue and green inline drop target carry-over", "ON: an in-line target that was down at the end of a ball is dropped again for the next one. OFF: it is not."),
	23: ("1 to 10 bonus lite recall", "ON: lit 1-10 bonus lights come on again for the next ball. OFF: they do not."),
	24: ("A-B-C lane lite recall", "ON: lit A-B-C lights come on again for the next ball. OFF: they do not. The modified ROM set fathomb never tests this switch."),
	25: ("Maximum credits selector bit 1", "With S26: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	26: ("Maximum credits selector bit 2", "With S25: both OFF 10 credits; S25 ON 15; S26 ON 25; both ON 40."),
	27: ("Credit display", "ON: the credits are displayed. OFF: they are not."),
	28: ("Match feature", "ON: a match number is drawn at the end of the game. OFF: no match."),
	29: ("Number of replays per game", "ON: all replays earned are collected. OFF: one replay per player per game."),
	30: ("Game over attract voice", "ON: while no game is played the voice says \"Help! Surface, Surface, Fathom\" or \"Danger, Sea Nymph Await Fathom\". OFF: no voice."),
	31: ("Balls per game selector bit 1", "With S32: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
	32: ("Balls per game selector bit 2", "With S31: S31 ON alone 5 balls; S32 ON alone 4; both OFF 3; both ON 2."),
}


def dip_switch(number: int) -> dict:
	idle = number in IDLE_DIPS
	if idle:
		label, notes = f"Unused option switch S{number}", (
			f"The manual does not mention S{number}. The program does not use it: the start-up copies the option switches to RAM, and in all three ROM sets no instruction that reads the copy by its address keeps this bit. "
			f"Whole-game runs of the production set with S{number} on and off, and with S14, S15 and S21 changed together, gave the same scores and coils and, apart from the lamps named in the option-switch tool, the same lamps at every step; control runs with S16 and with S24 turned on did not. "
			"The runs, not the static reading, cover a read through an index register."
		)
	else:
		label, notes = DIPS[number]
	if number in (20, 21):
		notes += " PinMAME's default for this input definition is on; all others default to off."
	return {
		"id": f"switch.dip-{number}", "label": label, "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")), "availability": "unused" if idle else "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
		"provenance": prov("validated", *((S_OPTIONS,) if idle or number == 24 else ()), S_MANUAL, S_PROFILE, S_CORE), "spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [matrix_switch(number) for number in SWITCHES]
	items.extend(unused_switch(number) for number in UNUSED_POSITIONS)
	items.extend(service_switch(number) for number in SERVICE_SWITCHES)
	items.extend(flipper_column_switch(number) for number in range(81, 89))
	items.sort(key=lambda item: item["binding"]["device"])
	items.extend(dip_switch(number) for number in range(1, 33))
	return items


# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

EXPANDER = "lamp.solenoid-expander-relay-drive-47"
FLIPPER_FEED = {"power_connection": "A2J1-7", "power_wire": "60, ahead of the 1 A playfield fuse", "nominal_voltage_v": 43, "voltage_type": "dc"}
PLAYFIELD_FEED = {"power_connection": "A2J1-7", "power_wire": "60, then 30 behind the 1 A playfield fuse", "nominal_voltage_v": 43, "voltage_type": "dc"}
EXPANDER_FEED = {"power_connection": "A2J1-7, through relay K1 of the solenoid expander A15", "power_wire": "60, then 30 behind the 1 A playfield fuse, then 91 (relay at rest) or 75 (relay energized)", "nominal_voltage_v": 43, "voltage_type": "dc"}
CABINET_FEED = {"power_connection": "A2J2-4", "power_wire": "40", "nominal_voltage_v": 43, "voltage_type": "dc"}
SHARED_COILS = (1, 2, 3, 13, 14)

# public -> (device id without prefix, label, self-test numbers, transistor, connection, wire, part, feed, notes)
COILS = {
	1: ("3-top-drop-target-reset-1st-green-inline-drop-target", "3 Top Drop Target Reset / 1st Green Inline Drop Target", (9, 14), "Q2", "A3J2-4", "74", None, EXPANDER_FEED, "Relay at rest: it raises the three blue in-line targets (42-44) at the rear. Relay energized: it knocks down the first green in-line target (48)."),
	2: ("6-drop-target-reset-2nd-green-inline-drop-target", "6 Drop Target Reset / 2nd Green Inline Drop Target", (10, 15), "Q1", "A3J2-9", "78", None, EXPANDER_FEED, "Relay at rest: it raises the six targets of the left bank (27-32). Relay energized: it knocks down the second green in-line target (47)."),
	3: ("3-middle-drop-target-reset-3rd-green-inline-drop-target", "3 Middle Drop Target Reset / 3rd Green Inline Drop Target", (11, 16), "Q5", "A3J2-10", "71", None, EXPANDER_FEED, "Relay at rest: it raises the three targets of the middle bank (33-35). Relay energized: it knocks down the third green in-line target (46)."),
	4: ("right-inline-drop-target-reset", "Right Inline Drop Target Reset", (12,), "Q6", "A3J2-11", "91", None, PLAYFIELD_FEED, "It raises the three green in-line targets (46-48). In the runs it fired when a ball came to rest in the right saucer and when a ball was served. It is placed at the middle of the bank."),
	6: ("knocker", "Knocker", (1,), "Q3", "A3J2-5", "85", "AR-26-1200", CABINET_FEED, "Screwed to the cabinet, not to the playfield. In the runs it fired for the A-B-C special, and three times at the end of a game whose score beat the high score to date."),
	7: ("outhole-kicker", "Outhole Kicker", (13,), "Q4", "A3J1-5", "95", "AO-27-1300", PLAYFIELD_FEED, "It sends the ball on the outhole contact (1) to the shooter lane. It is placed at that contact; the coil itself sits further to the right on top of the board, under the apron."),
	8: ("left-thumper-bumper", "Left Thumper Bumper", (4,), "Q8", "A3J5-10", "85", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (40)."),
	9: ("bottom-thumper-bumper", "Bottom Thumper Bumper", (5,), "Q13", "A3J5-12", "80", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (39)."),
	10: ("right-thumper-bumper", "Right Thumper Bumper", (6,), "Q14", "A3J5-11", "78", "AN-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of its skirt switch (38)."),
	11: ("left-slingshot", "Left Slingshot", (7,), "Q9", "A3J5-9", "71", "AO-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 37. It is placed at the kicker's own slot."),
	12: ("right-slingshot", "Right Slingshot", (8,), "Q10", "A3J5-15", "74", "AO-26-1200", PLAYFIELD_FEED, "The ROM fires it on a closure of either contact of switch 36. It is placed at the kicker's own slot."),
	13: ("top-saucer-kicker-1st-blue-inline-drop-target", "Top Saucer Kicker / 1st Blue Inline Drop Target", (2, 17), "Q12", "A3J5-13", "67", None, EXPANDER_FEED, "Relay at rest: it kicks the ball out of the top saucer (4). Relay energized: it knocks down the first blue in-line target (44)."),
	14: ("right-saucer-kicker-2nd-blue-inline-drop-target", "Right Saucer Kicker / 2nd Blue Inline Drop Target", (3, 18), "Q11", "A3J5-14", "83", None, EXPANDER_FEED, "Relay at rest: it kicks the ball out of the right saucer (5). Relay energized: it knocks down the second blue in-line target (43)."),
	15: ("3rd-blue-inline-drop-target", "3rd Blue Inline Drop Target", (19,), "Q16", "A3J5-8", "18", None, PLAYFIELD_FEED, "It knocks down the third blue in-line target (42). It has a driver of its own: the playfield sheet feeds it directly and not through the expander relay, although the ROM raises the relay for it as for the other five."),
	18: ("coin-lockout-door", "Coin Lockout Door", (20,), "Q19", "A3J2-8", "36", "FO-36-7000", CABINET_FEED, "On the coin door. The ROM holds it energized, and in the runs dropped it for a moment at every serve and at a tilt."),
	19: ("k1-relay-flipper-enable", "K1 Relay (Flipper Enable)", (21,), "Q15", None, None, None, None, "The relay K1 on the solenoid driver module itself, in the back box; the solenoid expander has another K1. Its two contacts pass the flipper buttons to the flipper coils. It is up during play and dropped with a tilt and at game over."),
}
CABINET_COILS = {6: "cabinet.knocker", 18: "cabinet.coin-lockout", 19: "internal.flipper-enable"}
INTERNAL_COILS = {19}
_COIL_LIST = "The parts list gives four target reset coils (one NO-26-1900, three NB-26-1900) without saying which bank has which."
_TARGET_LIST = "The parts list gives six in-line target coils (one CV-29-1500, five CJ-29-1500) without saying which target has which."
COIL_PARTS = {
	**dict.fromkeys((1, 2, 3), f"{_COIL_LIST} {_TARGET_LIST}"), 4: _COIL_LIST, 15: _TARGET_LIST,
	**dict.fromkeys((13, 14), f"The saucer coil is AT-27-1300. {_TARGET_LIST}"),
}
SWAPPED_LABELS = (
	"The playfield sheet runs wire 74 (solenoid 1) to A3J2-4 and wire 78 (solenoid 2) to A3J2-9. The solenoid driver and back box sheets print the names of these two pins the other way round. "
	"The playfield sheet is followed: the sheet of the same board in Eight Ball Deluxe has the first two drivers on the same pins. The public address does not depend on it, since the ROM's solenoid test fixes it."
)


def did(address: int) -> str:
	return f"device.{COILS[address][0]}"


def coil_places(address: int) -> list[dict]:
	device = did(address)
	first, second = f"{device}.effect", f"{device}.effect.2"
	return {
		1: lambda: [bank_centre(first, "sw42", "sw43", "sw44"), from_table(second, "effect", "sw48")],
		2: lambda: [bank_centre(first, *(f"sw{number}" for number in range(27, 33))), from_table(second, "effect", "sw47")],
		3: lambda: [bank_centre(first, "sw33", "sw34", "sw35"), from_table(second, "effect", "sw46")],
		4: lambda: [bank_centre(first, "sw46", "sw47", "sw48")],
		7: lambda: [measured(first, "effect", "switch.1", S_MANUAL)],
		8: lambda: [from_table(first, "effect", "Bumper1")],
		9: lambda: [from_table(first, "effect", "Bumper3")],
		10: lambda: [from_table(first, "effect", "Bumper2")],
		11: lambda: [measured(first, "effect", "solenoid.11", S_MANUAL)],
		12: lambda: [measured(first, "effect", "solenoid.12", S_MANUAL)],
		13: lambda: [from_table(first, "effect", "sw4"), from_table(second, "effect", "sw44")],
		14: lambda: [from_table(first, "effect", "sw5"), from_table(second, "effect", "sw43")],
		15: lambda: [from_table(first, "effect", "sw42")],
	}[address]()


def coil_output(address: int) -> dict:
	_, label, tests, transistor, connection, wire, part, feed, notes = COILS[address]
	device = did(address)
	text = [notes]
	if address in SHARED_COILS:
		text.append(f"Two coils hang on this one driver. The relay of the solenoid expander, public lamp 47, chooses which one gets power. The first placement is the {'middle of the bank' if address < 4 else 'saucer'}, the second the in-line target.")
	if address in COIL_PARTS:
		text.append(COIL_PARTS[address])
	if address in (1, 2):
		text.append(SWAPPED_LABELS)
	physical: dict = {"location": "Coin door" if address == 18 else "Cabinet" if address == 6 else "Solenoid driver module A3, back box" if address == 19 else "Playfield", "notes": " ".join(text)}
	if part:
		physical["part_number"] = part
	if address in SHARED_COILS:
		physical["quantity"] = 2
	wiring = {"board": "Solenoid driver A3 (AS-2518-22)", "driver_transistor": transistor}
	if connection:
		wiring |= {"drive_connection": connection, "drive_wire": wire, **feed}
	return {
		"id": device, "label": label, "kind": "relay" if address == 19 else "coil", **({"roles": [CABINET_COILS[address]]} if address in CABINET_COILS else {}),
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(*coil_aliases(address), *(("manual.self-test", f"{test:02d}") for test in tests)), "availability": "used",
		"physical": physical, "wiring": wiring, "provenance": prov("validated", S_MANUAL, S_SHEETS, S_RUNTIME, S_SCRIPT, S_PROFILE),
		"spatial": not_applicable("internal_nonvisual" if address in INTERNAL_COILS else "cabinet_or_service", S_MANUAL, S_SHEETS) if address in CABINET_COILS else located(*coil_places(address)),
	}


def coil_aliases(address: int) -> list[tuple[str, object]]:
	return [("pinmame.solenoid", address), *((namespace, value) for namespace, value in numbered_aliases("coil", address) if namespace != "pinmame.coil")]


# public -> (device id, label, transistor, pins, what the runs show)
SPARE_DRIVERS = {
	5: ("device.unused-momentary-solenoid-5", "Unused Momentary Solenoid 5", "Q7", "A3J2-12", "The ROM's solenoid test never fires it and no retained run shows it."),
	17: ("device.unused-continuous-output-cont-2", "Unused Continuous Output 17", "Q17", "A3J5-7", "The ROM's solenoid test never fires it. The retained runs show it only in the moment at power-up when all four continuous outputs come on together."),
}


def unused_coil(address: int) -> dict:
	device, label, transistor, pins, shown = SPARE_DRIVERS[address]
	return {
		"id": device, "label": label, "kind": "coil", "binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(*coil_aliases(address)), "availability": "unused",
		"physical": {"notes": f"A spare driver: {transistor} runs to {pins}, printed N/U. {shown}"},
		"provenance": prov("validated", S_SHEETS, S_RUNTIME), "spatial": not_applicable("unused", S_SHEETS),
	}


def switch_strobe() -> dict:
	return {
		"id": "device.sixth-switch-column-strobe-st-5", "label": "Sixth Switch-Column Strobe (ST 5)", "kind": "control_signal", "roles": ["internal.switch-strobe"],
		"binding": {"group": "pinmame.output.solenoid", "device": 20}, "aliases": aliases(*coil_aliases(20)), "availability": "used",
		"physical": {
			"location": "MPU module A4, back box",
			"notes": (
				"Not a coil. The MPU has five switch strobes of its own; the sixth column (switches 41-48) is strobed by the PIA line that PinMAME publishes as continuous solenoid 20, and the playfield sheet takes it from A4J4-8 on wire 72. "
				"The transistor of that line on the solenoid driver, Q18, reaches only pins printed N/U. The ROM turns the address on a few seconds after power-up and leaves it on, so a table must not hang anything on it. "
				"PinMAME's bridge to real Bally hardware (src/lisy/lisy35.c) masks the same bit out of the coil data for Fathom."
			),
		},
		"wiring": {"board": "MPU A4 (AS-2962-28)", "drive_connection": "A4J4-8", "drive_wire": "72"},
		"provenance": prov("validated", S_SHEETS, S_CORE, S_RUNTIME), "spatial": not_applicable("internal_nonvisual", S_SHEETS, S_CORE),
	}


_PAIR = "PinMAME raises its flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left; neither one reports a winding or the end-of-stroke contact."
FLIPPER_IDS = {46: "device.lower-right-and-upper-right-flipper-coils", 48: "device.lower-left-flipper-coil"}


def flipper_output(address: int) -> dict:
	side = "right" if address < 47 else "left"
	button = 82 if side == "right" else 84
	base = {"binding": {"group": "pinmame.output.solenoid", "device": address}, "aliases": aliases(*coil_aliases(address)), "availability": "used"}
	if address in (45, 47):
		return {
			**base, "id": f"device.{side}-flipper-duplicate-state", "label": f"{side.title()} Flipper Duplicate State", "kind": "virtual",
			"physical": {"notes": f"{_PAIR} The retained script binds its lower flippers to 46 and 48 and ignores this one."},
			"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME), "spatial": not_applicable("virtual", S_CORE),
		}
	device = FLIPPER_IDS[address]
	pin, wire, drive, drive_wire = ("A3J2-1", "10", "A3J1-9", "70") if side == "right" else ("A3J2-2", "20", "A3J1-8", "40")
	places = [measured(f"{device}.effect", "effect", "flipper.left", S_SCRIPT)] if side == "left" else [
		measured(f"{device}.effect.1", "effect", "flipper.right", S_SCRIPT), measured(f"{device}.effect.2", "effect", "flipper.upper-right", S_SCRIPT)]
	extra = "" if side == "left" else (
		" It moves two flippers. The upper right flipper's coil is fed from the lower right one's line through a normally open contact (wire 85) that the right flipper closes, so it follows the right flipper and has no output of its own."
	)
	return {
		**base, "id": device, "label": "Lower Left Flipper Coil" if side == "left" else "Lower Right and Upper Right Flipper Coils", "kind": "coil", "roles": [f"flipper.lower.{side}"],
		"physical": {
			"location": "Playfield", "part_number": "AQ-25-500/34-4500", "quantity": len(places),
			"notes": (
				f"Not a driver transistor: the {side} cabinet button closes {pin} (wire {wire}) and the flipper enable relay (19) passes it to {drive} (wire {drive_wire}). Each coil has a power and a hold winding, with a normally closed end-of-stroke contact across the hold winding. "
				f"PinMAME publishes {address} while the {side} button ({button}) is held and the relay is up.{extra} The placement{'s are' if len(places) > 1 else ' is'} the hole of the flipper shaft. {_PAIR}"
			),
		},
		"wiring": {"board": "Flipper circuit switched by relay K1 on A3", "control_connection": pin, "control_wire": wire, "drive_connection": drive, "drive_wire": drive_wire, **FLIPPER_FEED},
		"provenance": prov("validated", S_MANUAL, S_SHEETS, S_CORE, S_PROFILE, S_SCRIPT, S_RUNTIME), "spatial": located(*places),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (label, SCR, connector pin, wire, function printed on the back box sheet)
LAMPS = {
	1: ("50K Right Return Lane", "Q14", "J1-18", "58", "50K RIGHT RETURN LANE"),
	2: ("1K Blue Bonus", "Q12", "J1-19", "60", "1K BLUE BONUS"),
	3: ("5K Blue Bonus", "Q13", "J1-17", "57", "5K BLUE BONUS"),
	4: ("9K Blue Bonus", "Q8", "J1-23", "12", "9K BLUE BONUS"),
	5: ("3X Blue Bonus", "Q9", "J1-14", "54", "3X BLUE BONUS"),
	6: ("1K Green Bonus", "Q10", "J1-15", "13", "1K GREEN BONUS"),
	7: ("5K Green Bonus", "Q11", "J1-16", "90", "5K GREEN BONUS"),
	8: ("9K Green Bonus", "Q4", "J1-28", "78", "9K GREEN BONUS"),
	9: ("3X Green Bonus", "Q1", "J1-24", "50", "3X GREEN BONUS"),
	10: ('"C" Lane', "Q2", "J1-25", "75", '"C" LANE'),
	11: ("Shoot Again", "Q3", "J2-21", "47", "SHOOT AGAIN"),
	12: ("Right Thumper Bumper", "Q7", "J1-27", "53", "RIGHT THUMPER BUMPER"),
	13: ("Ball In Play", "Q16", "J2-22", "62", "BALL IN PLAY"),
	14: ("Double Playfield Scores", "Q5", "J2-16", "34", "DOUBLE PLAYFIELD SCORES"),
	15: ("Top Saucer Lane Arrow", "Q6", "J2-14", "12", "TOP SAUCER LANE ARROW"),
	17: ("Right Out Special", "Q29", "J1-1", "41", "RIGHT OUT SPECIAL"),
	18: ("2K Blue Bonus", "Q27", "J1-9", "43", "2K BLUE BONUS"),
	19: ("6K Blue Bonus", "Q28", "J1-8", "51", "6K BLUE BONUS"),
	20: ("10K Blue Bonus", "Q35", "J1-3", "45", "10K BLUE BONUS"),
	21: ("4X Blue Bonus", "Q34", "J1-2", "52", "4X BLUE BONUS"),
	22: ("2K Green Bonus", "Q22", "J1-10", "23", "2K GREEN BONUS"),
	23: ("6K Green Bonus", "Q26", "J1-7", "34", "6K GREEN BONUS"),
	24: ("10K Green Bonus", "Q25", "J1-6", "25", "10K GREEN BONUS"),
	25: ("4X Green Bonus", "Q24", "J1-5", "48", "4X GREEN BONUS"),
	26: ('"B" Lane', "Q17", "J1-11", "65", '"B" LANE'),
	27: ("Match", "Q23", "J2-8", "70", "MATCH"),
	28: ("Bottom Thumper Bumper", "Q21", "J1-12", "61", "BOTTOM THUMPER BUMPER"),
	29: ("High Score To Date", "Q15", "J2-23", "97", "HIGH SCORE TO DATE"),
	30: ("Triple Playfield Scores", "Q18", "J2-20", "98", "TRIPLE PLAYFIELD SCORES"),
	31: ("Right Saucer Arrow", "Q19", "J2-15", "23", "RIGHT SAUCER ARROW"),
	33: ("Left Out Special", "Q36", "J3-26", "43", "LEFT OUT SPECIAL"),
	34: ("3K Blue Bonus", "Q38", "J3-25", "36", "3K BLUE BONUS"),
	35: ("7K Blue Bonus", "Q44", "J3-19", "67", "7K BLUE BONUS"),
	36: ("Advance Green Bonus", "Q49", "J3-17", "13", "ADVANCE GREEN BONUS (2)"),
	37: ("5X Blue Bonus", "Q48", "J3-16", "25", "5X BLUE BONUS"),
	38: ("3K Green Bonus", "Q37", "J3-23", "98", "3K GREEN BONUS"),
	39: ("7K Green Bonus", "Q32", "J3-27", "40", "7K GREEN BONUS"),
	40: ("Release Lagoon Captive Ball", "Q20", "J1-13", "96", "RELEASE LAGOON CAPTIVE BALL"),
	41: ("5X Green Bonus", "Q42", "J3-21", "30", "5X GREEN BONUS"),
	42: ('"A" Lane', "Q41", "J3-20", "64", '"A" LANE'),
	43: ("Same Player Shoot Again", "Q40", "J3-22", "23", "SAME PLAYER SHOOT AGAIN"),
	44: ("Left Thumper Bumper", "Q39", "J3-24", "72", "LEFT THUMPER BUMPER"),
	45: ("Game Over", "Q33", "J2-11", "95", "GAME OVER"),
	46: ("In Sequence", "Q30", "J2-6", "10", "IN SEQUENCE"),
	49: ("50K Left Return Lane", "Q57", "J3-1", "10", "50K LEFT RETURN LANE"),
	50: ("4K Blue Bonus", "Q50", "J3-12", "21", "4K BLUE BONUS"),
	51: ("8K Blue Bonus", "Q51", "J3-15", "53", "8K BLUE BONUS"),
	52: ("Advance Blue Bonus", "Q54", "J3-11", "20", "ADVANCE BLUE BONUS (2)"),
	53: ("55K Blue Bonus", "Q55", "J3-9", "15", "55K BLUE BONUS"),
	54: ("4K Green Bonus", "Q60", "J3-3", "81", "4K GREEN BONUS"),
	55: ("8K Green Bonus", "Q59", "J3-4", "14", "8K GREEN BONUS"),
	56: ("Release Cave Captive Ball", "Q58", "J3-2", "95", "RELEASE CAVE CAPTIVE BALL"),
	57: ("55K Green Bonus", "Q56", "J3-10", "91", "55K GREEN BONUS"),
	58: ("A-B-C Special", "Q46", "J3-18", "56", "A-B-C SPECIAL"),
	59: ("Credit Indicator", "Q52", "J3-13", "35", "CREDIT INDICATOR"),
	60: ("Spinner", "Q53", "J3-14", "84", "SPINNER"),
	61: ("Tilt", "Q47", "J2-10", "35", "TILT"),
	62: ("Extra Ball", "Q43", "J2-7", "91", "EXTRA BALL"),
	63: ("Bonus Special", "Q45", "J2-1", "60", "BONUS SPECIAL"),
	65: ("#1 Scan Rollover Button", "Q1", "J2-7", "10", "#1 SCAN ROLLOVER BUTTON"),
	66: ("#5 Back Scan and 1st Left Lane Scan", "Q2", "J2-4", "15", "#5 BACK SCAN & 1ST LEFT LANE SCAN"),
	81: ("#2 Scan Rollover Button", "Q8", "J2-14", "12", "#2 SCAN ROLLOVER BUTTON"),
	82: ("#6 Back Scan and 2nd Left Lane Scan", "Q9", "J2-11", "18", "#6 BACK SCAN & 2ND LEFT LANE SCAN"),
	97: ("#3 Scan Rollover Button", "Q15", "J3-8", "13", "#3 SCAN ROLLOVER BUTTON"),
	98: ("#7 Back Scan and 3rd Left Lane Scan", "Q16", "J3-3", "20", "#7 BACK SCAN & 3RD LEFT LANE SCAN"),
	113: ("#4 Back Scan", "Q22", "J3-15", "14", "#4 BACK SCAN"),
}
BACKBOX_LAMPS = {11, 13, 27, 29, 45, 61}
MEASURED_LAMPS = {59: ("lamp.59",), 66: ("lamp.66.1", "lamp.66.2"), 82: ("lamp.82.1", "lamp.82.2"), 98: ("lamp.98.1", "lamp.98.2"), 113: ("lamp.113",)}
# The retained table's lights L40 and L56 stand at each other's inserts, its light L11 stands at the playfield insert that is
# lamp 43, and the three bumper lamps are placed at the bumpers themselves.
LAMP_OBJECTS = {12: ("Bumper2",), 28: ("Bumper3",), 36: ("L36", "L36a"), 40: ("L56",), 43: ("L11",), 44: ("Bumper1",), 52: ("L52", "L49a"), 56: ("L40",)}
# Lamps that the retained script binds to something else than the wired lamp, or not at all.
NOT_IN_SCRIPT = {11, 12, 13, 27, 28, 29, 40, 43, 45, 56, 59, 61}
# A second pin on the same SCR that the sheets print N/U.
NOT_USED_BRANCH = {11: "J1-26", 12: "J2-13", 27: "J1-4", 28: "J2-12", 43: "J2-9", 44: "J2-4", 59: "J2-5", 60: "J2-3"}
CHASE = (65, 81, 97, 113, 66, 82, 98)
_LADDER = "Part of the {colour} bonus ladder: 1K to 10K, each step moving the light one insert on, with the 10K light staying on for the steps above it."
_BUMPER_WIRE = (
	"The retained table lights this address at the {other} bumper, against the wiring. A photograph of the three bumpers' wires settles it: the ring at the bumper with the wires of switch 38, the right one, has the white and yellow lamp wire 53, "
	"which is lamp 12, and not the brown and red 61 of lamp 28. In the runs lane letter C lit 12 and B lit 28."
)
LAMP_NOTES = {
	**{lamp: _LADDER.format(colour="blue") for lamp in (2, 18, 34, 50, 3, 19, 35, 51, 4, 20)},
	**{lamp: _LADDER.format(colour="green") for lamp in (6, 22, 38, 54, 7, 23, 39, 55, 8, 24)},
	53: "The top step of the blue bonus. The manual keeps up to 55,000 per colour from ball to ball with option switch S23 on.", 57: "The top step of the green bonus. The manual keeps up to 55,000 per colour from ball to ball with option switch S23 on.",
	5: "The first blue in-line target down lit it in play.", 21: "The second blue in-line target down lit it in play.", 37: "The third blue in-line target down lit it in play.",
	9: "The first green in-line target down lit it in play.", 25: "The second green in-line target down lit it in play.", 41: "The third green in-line target down lit it in play.",
	1: "Above the right return lane. The second completed A-B-C lit it in play.", 49: "Above the left return lane. The first completed A-B-C lit it in play.",
	17: "Above the right outlane. The third completed A-B-C lights one of the two outlane specials.", 33: "Above the left outlane. The third completed A-B-C lit it in play; a ball in the lane then gave an extra ball and put it out. Self-test position 16 sets the award.",
	58: "The fourth completed A-B-C lit it in play. The fifth scored the special: the knocker (6) fired, a credit was added and the light went out.",
	10: "In front of the right one of the three top lanes. The right flipper button's contact (7) moves the lit letters.", 26: "In front of the middle one of the three top lanes. The right flipper button's contact (7) moves the lit letters.", 42: "In front of the left one of the three top lanes. The right flipper button's contact (7) moves the lit letters.",
	11: "In the back box; the insert on the playfield is lamp 43. The two came on together. The retained table puts a light on the playfield at this address, at the place of 43.",
	43: "The insert between the flippers. It came on together with the back box light 11 when an extra ball was scored. The retained table has no light for this address; its light L11 stands at this insert.",
	12: "In the cap of the right bumper. " + _BUMPER_WIRE.format(other="bottom"), 28: "In the cap of the bottom bumper. " + _BUMPER_WIRE.format(other="right"), 44: "In the cap of the left bumper. Lane letter A lit it in play.",
	13: "On during a game.", 27: "The match light beside the match number.", 29: "On while the high score to date is displayed.", 45: "On between games.", 61: "The tilt lit it in play.",
	14: "Blinks in two-ball play, when all playfield scores count double. It started when the first ball was freed.", 30: "Blinks in three-ball play, when all playfield scores count triple. It started when the second ball was freed.",
	15: "The arrow in the left lane that points to the top saucer. On while the top saucer can trap a ball. It went out when a ball rested there and blinked while the next blue target would free that ball (40).",
	31: "The arrow on the right that points to the right saucer. On while the right saucer can trap a ball. It went out when a ball rested there and blinked while the next green target would free that ball (56).",
	36: "Two inserts: beside the right center target (first placement) and in front of the middle target bank (second placement). In play it alternated with 52 with every closure of a bumper, a slingshot, the rebound contacts (19) and the spinner (18); it says which bonus the targets advance.",
	52: "Two inserts: in front of the middle target bank (first placement) and beside the right center target (second placement). In play it alternated with 36 with every closure of a bumper, a slingshot, the rebound contacts (19) and the spinner (18); it says which bonus the targets advance.",
	40: "Lights when two blue in-line targets are down: the third one frees the ball in the top saucer, which the printed name calls the lagoon. The retained table's light for this address stands at the insert of lamp 56 and the other way round; the inserts' own texts and the runs agree with the positions here.",
	56: "Lights when two green in-line targets are down: the third one frees the ball in the right saucer, which the printed name calls the cave. The retained table's light for this address stands at the insert of lamp 40 and the other way round; the inserts' own texts and the runs agree with the positions here.",
	46: "On while the middle bank can still be hit in the order 1, 2, 3. A target out of order put it out until the bank was reset. The playfield sheet prints wire 10 for it, the back box sheet 85.",
	62: "In front of the right center target (17). The middle bank hit in the order 1, 2, 3 made it blink for some seconds (option switch S8); the target then gave the extra ball and put it out.",
	60: "In front of the spinner. The right center target (17) lit it in the runs.",
	63: "The special insert in the middle of the playfield. The manual awards it when the bonus is at its maximum; option switch S7 says whether one colour is enough.",
	59: f"A bulb behind the credit window of the apron, at the front left. It lit when a coin or a special gave a credit. The placement is the hole of its socket. {reach_note('lamp.59')}",
	65: "In the front one of the three star rollover buttons (20) in the left lane.", 81: "In the middle one of the three star rollover buttons (20) in the left lane.", 97: "In the rear one of the three star rollover buttons (20) in the left lane.",
	113: "A socket under the plastic at the rear edge, the leftmost of the four there. The retained table lights another light, one of its lamp 66 group, at this socket.",
	**{lamp: f"Two sockets: the {place} of the four under the plastic at the rear edge (first placement) and the {lane} of the three at the right side of the left lane (second placement). Both are on one wire." for lamp, place, lane in ((66, "second from the left", "front one"), (82, "third from the left", "middle one"), (98, "rightmost", "rear one"))},
}
for _lamp in CHASE:
	LAMP_NOTES[_lamp] += " The seven outputs 65, 81, 97, 113, 66, 82 and 98 light one after the other in this order, up the left lane and along the rear edge, whenever a game is on."
del _lamp


def lid(public: int) -> str:
	return LAMP_IDS[public]


LAMP_IDS = {
	**{public: f"lamp.{slug}-{public}" for public, slug in {
		1: "50k-right-return-lane", 2: "1k-blue-bonus", 3: "5k-blue-bonus", 4: "9k-blue-bonus", 5: "3x-blue-bonus", 6: "1k-green-bonus", 7: "5k-green-bonus", 8: "9k-green-bonus", 9: "3x-green-bonus", 10: "c-lane", 11: "shoot-again",
		12: "right-thumper-bumper", 13: "ball-in-play", 14: "double-playfield-scores", 15: "top-saucer-lane-arrow", 17: "right-out-special", 18: "2k-blue-bonus", 19: "6k-blue-bonus", 20: "10k-blue-bonus", 21: "4x-blue-bonus", 22: "2k-green-bonus",
		23: "6k-green-bonus", 24: "10k-green-bonus", 25: "4x-green-bonus", 26: "b-lane", 27: "match", 28: "bottom-thumper-bumper", 29: "high-score-to-date", 30: "triple-playfield-scores", 31: "right-saucer-arrow", 33: "left-out-special",
		34: "3k-blue-bonus", 35: "7k-blue-bonus", 36: "advance-green-bonus", 37: "5x-blue-bonus", 38: "3k-green-bonus", 39: "7k-green-bonus", 40: "release-lagoon-captive-ball", 41: "5x-green-bonus", 42: "a-lane", 43: "same-player-shoot-again",
		44: "left-thumper-bumper", 45: "game-over", 46: "in-sequence", 49: "50k-left-return-lane", 50: "4k-blue-bonus", 51: "8k-blue-bonus", 52: "advance-blue-bonus", 53: "55k-blue-bonus", 54: "4k-green-bonus", 55: "8k-green-bonus",
		56: "release-cave-captive-ball", 57: "55k-green-bonus", 58: "a-b-c-special", 59: "credit-indicator", 60: "spinner", 61: "tilt", 62: "extra-ball", 63: "bonus-special",
	}.items()},
	**{public: f"lamp.aux-{public}" for public in LAMPS if public > 64},
}


def lamp_places(public: int) -> list[dict]:
	device = lid(public)
	if public in MEASURED_LAMPS:
		keys = MEASURED_LAMPS[public]
		suffixes = [""] if len(keys) == 1 else [f".{index}" for index in range(1, len(keys) + 1)]
		return [measured(f"{device}.emitter{suffix}", "emitter", key, S_SHEETS, *((S_CREDIT,) if public == 59 else ())) for suffix, key in zip(suffixes, keys)]
	objects = LAMP_OBJECTS.get(public, (f"L{public}",))
	suffixes = [""] if len(objects) == 1 else [f".{index}" for index in range(1, len(objects) + 1)]
	return [from_table(f"{device}.emitter{suffix}", "emitter", obj, *((S_BUMPERS,) if public in (12, 28) else ())) for suffix, obj in zip(suffixes, objects)]


def lamp_output(public: int) -> dict:
	label, transistor, pin, wire, printed = LAMPS[public]
	auxiliary = public > 64
	board, connection = ("Auxiliary lamp driver A9 (AS-2518-52)", f"A9{pin}") if auxiliary else ("Lamp driver A5 (AS-2518-23)", f"A5{pin}")
	backbox = public in BACKBOX_LAMPS
	spatial = not_applicable("cabinet_or_service", S_SHEETS) if backbox else located(*lamp_places(public))
	notes = [LAMP_NOTES[public], f'SCR {transistor} drives {connection} (wire {wire}), printed "{printed}" on the {"back box" if backbox else "playfield"} sheet.']
	if public in NOT_USED_BRANCH:
		notes.append(f"The same SCR also reaches A5{NOT_USED_BRANCH[public]}, printed N/U.")
	physical: dict = {"location": "Back box insert A1" if backbox else "Playfield"}
	if not backbox and len(spatial["placements"]) > 1:
		physical["quantity"] = len(spatial["placements"])
	physical["notes"] = " ".join(notes)
	return {
		"id": lid(public), "label": label, "kind": "lamp", **({"roles": ["cabinet.insert-panel"]} if backbox else {}), "binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(*numbered_aliases("lamp", public), ("manual.address", connection)), "availability": "used", "physical": physical,
		"wiring": {"board": board, "driver_transistor": transistor, "drive_connection": connection, "drive_wire": wire, "power_connection": "A2J3-11" if backbox else "A2J1-5", "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", S_SHEETS, S_RUNTIME, S_PROFILE, *(() if public in NOT_IN_SCRIPT else (S_SCRIPT,)), *((S_BUMPERS,) if public in (12, 28) else ())), "spatial": spatial,
	}


def expander_relay() -> dict:
	return {
		"id": EXPANDER, "label": "Solenoid Expander Relay Drive", "kind": "relay", "roles": ["internal.solenoid-expander-gate"], "binding": {"group": "pinmame.output.lamp", "device": 47},
		"aliases": aliases(*numbered_aliases("lamp", 47), ("manual.address", "A5J2-2")), "availability": "used",
		"physical": {
			"location": "Solenoid expander A15, under the playfield", "part_number": "AS-2518-66",
			"notes": (
				"Not a lamp of the game. SCR Q31 of the lamp driver switches the relay K1 of the solenoid expander through an opto coupler (A5J2-2 to A15 J1-2, wire 20). At rest the relay feeds the coils of the top saucer, the right saucer and the 3 top, 6 and 3 middle target resets (wire 91); "
				"energized it feeds the first two blue and all three green in-line target coils (wire 75). Solenoids 1, 2, 3, 13 and 14 therefore do one of two things, depending on this address at the moment they fire. "
				"The ROM raises it about 0.1 s before such a pulse. PinMAME smooths lamps and solenoids, so the two changes do not reach a table in step: in one run solenoid 2 dropped the second green target and reset the six-target bank right after it, and its published state stayed on through both while this address went from on to off. "
				"A table should therefore also look at a change of this address while a shared solenoid is on. The runs show it blinking in attract mode and, at times, still on the first ball. "
				"An ordinary bulb hangs beside the relay on the same SCR as its load (\"SOLENOID EXPANDER LITE\" on the playfield sheet, #44 on the expander sheet); it sits under the playfield next to the board and lights nothing the player sees."
			),
		},
		"wiring": {"board": "Lamp driver A5 (AS-2518-23)", "driver_transistor": "Q31", "drive_connection": "A5J2-2", "drive_wire": "20", "power_connection": "A2J1-5", "power_wire": "20", "nominal_voltage_v": 5.4, "voltage_type": "dc"},
		"provenance": prov("validated", S_SHEETS, S_RUNTIME, S_CORE, S_ASSEMBLED), "spatial": not_applicable("internal_nonvisual", S_SHEETS, S_RUNTIME),
	}


# The auxiliary board takes three of the four selector bits, so selectors 8-14 reach the outputs of 0-6 again. PinMAME keeps the fourth bit.
MIRROR_LAMPS = {number: number - 8 for first in (73, 89, 105, 121) for number in range(first, first + 7)}
# address -> (SCR, pin); output 7 of each decoder has neither.
SPARE_AUXILIARY = {
	67: ("Q3", "J2-8"), 68: ("Q4", "J2-10"), 69: ("Q5", "J2-9"), 70: ("Q6", "J2-6"), 71: ("Q7", "J2-5"),
	83: ("Q10", "J2-15"), 84: ("Q11", "J2-18"), 85: ("Q12", "J2-17"), 86: ("Q13", "J2-13"), 87: ("Q14", "J2-12"),
	99: ("Q17", "J3-9"), 100: ("Q18", "J3-11"), 101: ("Q19", "J3-10"), 102: ("Q20", "J3-7"), 103: ("Q21", "J3-4"),
	114: ("Q23", "J3-12"), 115: ("Q24", "J3-16"), 116: ("Q25", "J3-18"), 117: ("Q26", "J3-17"), 118: ("Q27", "J3-14"), 119: ("Q28", "J3-13"),
}
SPARE_DECODER = {72: "U2", 88: "U3", 104: "U4", 120: "U5"}
UNUSED_AUXILIARY = (*SPARE_AUXILIARY, *SPARE_DECODER)
_NEVER = "The ROM's lamp loop strobes only the selectors 0 to 2, so it never reaches this address, and no retained run shows it."
_RESTING = "The ROM strobes this selector as the last of its three and never writes a lamp to it: PinMAME shows the address on from a few seconds after power-up to the end of every run, without a change. That is not a lamp."


def unused_lamp(public: int) -> dict:
	if public in SPARE_AUXILIARY:
		transistor, pin = SPARE_AUXILIARY[public]
		where, extra = f"SCR {transistor} runs to A9{pin}, which the sheet leaves without a function and the harness lists without a wire.", (("manual.address", f"A9{pin}"),)
	else:
		where, extra = f"It is output 7 of the auxiliary decoder {SPARE_DECODER[public]}, which has no SCR and no pin.", ()
	seen = _RESTING if public in (67, 83, 99, 115) else "The ROM lights the address in its lamp test only, never in play." if public == 114 else _NEVER
	return {
		"id": f"lamp.aux-{public}", "label": f"Unused Auxiliary Lamp Output {public}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(*numbered_aliases("lamp", public), *extra), "availability": "unused",
		"physical": {"notes": f"No lamp is fitted. {where} {seen}"}, "provenance": prov("validated", S_SHEETS, S_RUNTIME, S_AUX_SCAN), "spatial": not_applicable("unused", S_SHEETS),
	}


def mirror_lamp(public: int) -> dict:
	twin = MIRROR_LAMPS[public]
	return {
		"id": f"lamp.unused-auxiliary-output-{public}", "label": f"Unused Mirror of Lamp {twin}", "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": public}, "aliases": aliases(*numbered_aliases("lamp", public)), "availability": "unused",
		"physical": {"notes": (
			f"No output of its own. The auxiliary lamp driver brings three selector bits to its decoders, so on the board selector {(public - 1) % 16} drives the output of selector {(twin - 1) % 16}, public lamp {twin}. "
			"PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. No Fathom program does: in all three ROM sets the only loop that writes lamp data to this board counts the selectors from 0 to 2."
		)},
		"provenance": prov("validated", S_SHEETS, S_CORE, S_AUX_SCAN), "spatial": not_applicable("unused", S_SHEETS),
	}


# ----------------------------------------------------------------------------------------------
# General illumination
# ----------------------------------------------------------------------------------------------

ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def illumination_keys() -> list[str]:
	return sorted(key for key in PHOTO_SEED["positions"] if key.startswith("gi."))


def general_illumination() -> dict:
	keys = illumination_keys()
	device = "gi.general-illumination"
	reaching = [key for key in keys if "extrapolation" in PHOTO_SEED["positions"][key]]
	return {
		"id": device, "label": "Playfield General Illumination", "kind": "gi", "binding": {"group": "physical.output.gi", "device": 1}, "aliases": [], "availability": "used",
		"physical": {
			"location": "Playfield", "quantity": len(keys),
			"notes": (
				f"{ILLUMINATION_NOTE} The playfield sheet prints no count. The {len(keys)} sockets were counted on the underside of a machine: every socket there belongs either to a switched lamp or to this list. "
				"Two of them stand in the front slots of the slingshots beside the leaf contacts, and two light the star buttons in front of the saucers (25, 26). The caps of the thumper bumpers are switched lamps (12, 28, 44). "
				f"The sockets {', '.join(key.removeprefix('gi.') for key in reaching)} are read on the scan itself; for them the controls of the photographs that confirm them do not surround the point. The spatial report has the figures."
			),
		},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-4, A2J1-1", "power_wire": "10 (A2J1-4), 70 (A2J1-1)", "return_connection": "A2J1-6, A2J1-3", "return_wire": "40 (A2J1-6), 50 (A2J1-3)", "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_SHEETS, S_PROFILE, S_SCAN, S_STRIPPED, S_WIRED, S_BARE),
		"spatial": located(*(measured(f"{device}.{key.removeprefix('gi.')}", "emitter", key) for key in keys)),
	}


GI_STRINGS = (
	("gi.back-box", "Back Box General Illumination", 2, None, "Back box insert A1", "cabinet.backglass", "A2J4-8, A2J4-9", "10 (A2J4-8), 70 (A2J4-9)", "A2J4-1, A2J4-4", "50 (A2J4-1), 40 (A2J4-4)", "The back box sheet prints no lamp count."),
	("gi.coin-door", "Coin Door General Illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-6", "38", "A2J2-3", "41", "The cabinet sheet draws three lamps."),
)


def illumination_string(device: str, label: str, number: int, quantity: int | None, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
	return {
		"id": device, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": number}, "aliases": [], "availability": "used", "roles": [role],
		"physical": {"location": location, **({"quantity": quantity} if quantity else {}), "notes": f"{drawn} {ILLUMINATION_NOTE}"},
		"wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac"},
		"provenance": prov("validated", S_SHEETS, S_PROFILE), "spatial": not_applicable("cabinet_or_service", S_SHEETS),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in COILS]
	items.extend(unused_coil(address) for address in SPARE_DRIVERS)
	items.append(switch_strobe())
	items.extend(flipper_output(address) for address in (45, 46, 47, 48))
	items.extend(lamp_output(public) for public in LAMPS)
	items.append(expander_relay())
	items.extend(unused_lamp(public) for public in UNUSED_AUXILIARY)
	items.extend(mirror_lamp(public) for public in MIRROR_LAMPS)
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers
# ----------------------------------------------------------------------------------------------


def mechanism(name: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *(refs or (S_MANUAL, S_SHEETS, S_RUNTIME)))}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"outhole-and-trough", "Outhole and three-ball trough", "kicker", [did(7)], [sid(n) for n in (1, 2, 3)],
			"Three balls rest side by side under the apron: one on the outhole contact (1), the next to its left on 2, the third at the left end on the first contact of 3. Coil 7 kicks the ball on the outhole contact to the shooter lane and the others roll down. "
			"A game starts with all three contacts closed. When a ball is trapped in a saucer the ROM fires coil 7 again for the next ball. A drained ball rolls back to the left end of the queue that is left.",
		),
		mechanism(
			"solenoid-expander", "Solenoid expander relay (A15, AS-2518-66)", "other", [EXPANDER], [],
			"A relay under the playfield that gives five driver outputs a second coil each. At rest 1, 2 and 3 raise the blue in-line bank, the six-target bank and the middle bank, and 13 and 14 kick out the top and the right saucer. "
			"Energized, 1, 2 and 3 knock down the 1st, 2nd and 3rd green in-line target, and 13 and 14 the 1st and 2nd blue one. The ROM raises public lamp 47 about 0.1 s before a pulse that is meant for the second coil. "
			"A table has to look at lamp 47 when one of the five fires, and again when lamp 47 changes while one of them is on. It also has to survive lamp 47 blinking in attract mode, when no solenoid fires.",
			S_SHEETS, S_RUNTIME, S_ASSEMBLED, part="AS-2518-66",
		),
		mechanism(
			"left-six-bank", "Left six-target bank", "drop_target_bank", [did(2)], [sid(n) for n in range(27, 33)],
			"Six drop targets on the left side, A at the rear to F at the front. B, D and F are blue, A, C and E green. Each stays down; coil 2 raises all six after the last one has fallen and at a serve. "
			"All three targets of one colour down make the ROM knock down the next in-line target of that colour, which also raises that colour's bonus multiplier.",
		),
		mechanism(
			"middle-three-bank", "Middle three-target bank", "drop_target_bank", [did(3)], [sid(n) for n in (35, 34, 33)],
			"Three drop targets below the bumpers, 1 at the left to 3 at the right. Coil 3 raises all three after the last one has fallen and at a serve. Taken in the order 1, 2, 3 they light the extra ball (62) at the right center target for a time that option switch S8 sets; the light \"in sequence\" (46) shows that the order still holds.",
		),
		mechanism(
			"blue-inline-bank", "Blue in-line bank", "drop_target_bank", [did(1), did(15)], [sid(n) for n in (44, 43, 42)],
			"Three drop targets one behind the other at the rear edge, in front of the top saucer; the ball comes from the left and meets the 1st first. Coil 1 raises them with the expander relay at rest. Three coils pull them down one at a time: 13 (1st) and 14 (2nd) with the relay energized, and 15 (3rd). "
			"With no ball in the saucer they lie down at the start of a ball, so the lane is open. When a ball rests in the saucer the bank stands up behind it. A blue set of the six-target bank or a hit takes the next one down: 1st 3X, 2nd 4X and the light \"release lagoon captive ball\" (40), 3rd 5X and the ball comes free. Coils 13 and 14 belong to the two saucer mechanisms here.",
		),
		mechanism(
			"green-inline-bank", "Green in-line bank", "drop_target_bank", [did(4)], [sid(n) for n in (48, 47, 46)],
			"Three drop targets one behind the other in the right lane, in front of the right saucer; the ball comes from the front and meets the 1st first. Coil 4 raises them. Three coils pull them down one at a time, all with the expander relay energized: 1 (1st), 2 (2nd) and 3 (3rd). "
			"They behave like the blue ones, with the light \"release cave captive ball\" (56) and the right saucer. Coils 1, 2 and 3 belong to the three other target banks here.",
		),
		mechanism(
			"top-saucer", "Top saucer", "kicker", [did(13)], [sid(4), sid(25)],
			"A kick-out hole at the end of the rear lane, behind the blue in-line bank, with a star button in front of it (25). While its arrow (15) is lit it traps a ball: the bank rises, the arrow goes out and another ball is served. When the last blue target falls, coil 13 kicks the ball out with the expander relay at rest. "
			"Option switch S6 decides whether a ball that is still there at the end of the game stays.",
		),
		mechanism(
			"right-saucer", "Right saucer", "kicker", [did(14)], [sid(5), sid(26)],
			"A kick-out hole at the rear end of the right lane, behind the green in-line bank, with a star button in front of it (26). While its arrow (31) is lit it traps a ball: the bank rises, the arrow goes out and another ball is served. When the last green target falls, coil 14 kicks the ball out with the expander relay at rest. "
			"Option switch S6 decides whether a ball that is still there at the end of the game stays.",
		),
		mechanism(
			"thumper-bumpers", "Three thumper bumpers", "other", [did(8), did(9), did(10)], [sid(40), sid(39), sid(38)],
			"Left, bottom and right, in the upper half. Each skirt switch makes the ROM fire its own coil: 40 fires 8, 39 fires 9 and 38 fires 10. Each cap has its own switched lamp (44, 28, 12), which the lane letters A, B and C light.", part="AN-26-1200",
		),
		mechanism(
			"slingshots", "Two slingshots", "other", [did(11), did(12)], [sid(37), sid(36)],
			"The pair above the lower flippers, each with two leaf contacts behind its rubber: 37 makes the ROM fire the left coil (11) and 36 the right (12). The front slot of each holds a leaf contact and a general illumination socket, the middle one the kicker.", part="AO-26-1200",
		),
		mechanism(
			"flippers", "Three flippers behind the flipper enable relay", "other", [did(19), FLIPPER_IDS[46], FLIPPER_IDS[48]], ["switch.right-flipper-button", "switch.left-flipper-button"],
			"Two lower flippers and an upper right one. The buttons switch the coils directly through the relay K1 (19). The upper right flipper is energized through a contact on the lower right one, so it follows it. The ROM raises K1 for play and drops it at a tilt and at game over. The right button also closes matrix switch 7, which moves the lane letters.",
			S_MANUAL, S_SHEETS, S_CORE, S_RUNTIME, part="AQ-25-500/34-4500",
		),
		mechanism(
			"spinner", "Spinner", "other", [], [sid(18)],
			"A rollunder spinner across the entrance of the left lane. The manual gives it 1,000 a turn, or 5,000 while its light (60) is on; the right center target (17) turns the light on.",
		),
		mechanism(
			"captive-balls", "Lagoon and cave balls", "other", [], [sid(4), sid(5)],
			"The manual's captive balls are not fixed balls on the playfield. They are balls in play that were trapped in the top saucer (lagoon, blue) or the right saucer (cave, green). Freeing one starts two-ball play, in which all playfield scores count double (14); freeing the second makes it three-ball play and triple (30).",
		),
		mechanism(
			"top-lanes", "A-B-C lanes", "other", [], [sid(14), sid(13), sid(12)],
			"Three lanes above the bumpers. The right flipper button moves the lit letters. The 1st completed set lights a return lane for 50,000 (49), the 2nd both (1), the 3rd an outlane special (33 or 17), the 4th the A-B-C special (58), and the 5th scores it.",
		),
		mechanism(
			"outlanes-and-return-lanes", "Outlanes and return lanes", "other", [], [sid(n) for n in (24, 23, 22, 21)],
			"Two lanes on each side. The outermost one is the return lane: it passes below the outlane and brings the ball back to the flipper. The inner one is the outlane.",
		),
		mechanism(
			"left-lane-buttons", "Left lane star buttons", "other", [], [sid(20)],
			"Three star rollover buttons in the lane at the rear left, all on one address. The chase lamps 65, 81 and 97 light them.",
		),
		mechanism(
			"right-center-target", "Right center target", "other", [], [sid(17)],
			"A fixed target on the right side. It lights the spinner, advances the lit bonus and collects the extra ball while 62 is on.",
		),
		mechanism(
			"rebound-switches", "Rebound contacts", "other", [], [sid(19)],
			"Two leaf contacts in parallel, one behind the six-target bank and one at the rubber in front of the right bumper. They switch the lit bonus between green and blue and drive no coil.",
		),
	]


def relationships() -> list[dict]:
	gated = lambda name, source, destination, *refs: {"id": f"relationship.{name}", "kind": "relay_gated", "source": source, "destination": destination, "provenance": prov("validated", S_SHEETS, *refs)}
	return [
		*(gated(f"expander-gates-{COILS[address][0]}", EXPANDER, did(address), S_RUNTIME) for address in SHARED_COILS),
		gated("flipper-enable-gates-right-flippers", did(19), FLIPPER_IDS[46], S_CORE, S_RUNTIME),
		gated("flipper-enable-gates-left-flipper", did(19), FLIPPER_IDS[48], S_CORE, S_RUNTIME),
		*({"id": f"relationship.{COILS[coil][0]}-fired-by-its-switch", "kind": "direct", "source": sid(switch), "destination": did(coil), "provenance": prov("validated", S_MANUAL, S_RUNTIME)}
		  for switch, coil in ((40, 8), (39, 9), (38, 10), (37, 11), (36, 12))),
	]


def displays() -> list[dict]:
	# segment_start is the start column of pinned by35games.c's dispBy7.
	items = [(f"display.player-{number}-score", f"Player {number} score, seven digits", 8 * (number - 1) + 1, 7) for number in range(1, 5)]
	items += [("display.credits", "Credit display, two digits", 35, 2), ("display.match-ball-in-play", "Match / Ball in Play display, two digits", 38, 2)]
	return [
		{"id": display_id, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width,
		 "provenance": prov("validated", S_CORE, S_SHEETS, S_RUNTIME), "spatial": not_applicable("cabinet_or_service", S_CORE, S_SHEETS)}
		for index, (display_id, label, start, width) in enumerate(items)
	]


def drivers() -> list[dict]:
	rows = (
		("fathom", None, "Fathom", "1981", "Bally", "The production ROM set and the reference for this definition; every retained run used it. Pinned by35games.c declares GEN_BY35, seven-digit displays (dispBy7), FLIP_SW(FLIP_L), eight extra lamp columns for the auxiliary lamp driver, and the Squawk & Talk sound board (SNDBRD_BY61B). Pinned driver.c dates it 08/81."),
		("fathoma", "fathom", "Fathom (Free Play)", "2004", "Bally / Oliver", "A free-play revision of 2004: the game ROM U2 is that of fathom with one change of revision and the program ROM U6 is the generic free-play ROM 7536fn. Same declaration as fathom. Not run."),
		("fathomb", "fathom", "Fathom (modified rules rev. 5)", "2004", "Bally / Oliver", "A 2004 revision with changed rules, both program ROMs its own. Same declaration as fathom, so the hardware and its addresses are the same. The rules in this record are those of fathom; the static reading of the program shows one difference, that it never tests option switch S24. Not run."),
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
		text, image = f"{item.get('file', item['name'])}.md", f"{item.get('image', item['name'])}.webp"
		entry = {
			"id": f"excerpt.fathom.{item['name']}", "locator": item["locator"], "path": f"{EXCERPT_DIR}/{text}", "sha256": file_sha256(ROOT / EXCERPT_DIR / text),
			"method": item.get("method", "manual"), "transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"), "reviewed": True,
		}
		if item.get("image_derivation"):
			entry |= {"image": f"{EXCERPT_DIR}/{image}", "image_sha256": file_sha256(ROOT / EXCERPT_DIR / image), "image_derivation": item["image_derivation"]}
		entries.append(entry)
	return entries


PINSIDE = "https://pinside.com/pinball/forum/topic"
SWAP = f"{PINSIDE}/fathom-playfield-swap"
# source id -> (topic, acquisition time, file, SHA-256, what the photograph shows)
PHOTO_RECORDS = {
	S_STRIPPED: (SWAP, "2026-12-24T15:34:07Z", "underside-stripped-6219395.jpg", "4b106dd1d2e57b0c81e117c396167aa2e9a61110cb7ef7aa81b634ad2754cf80", "Photo in post 6219395: the underside of the old playfield of a Fathom, stripped of its harness and mechanisms, most lamp sockets still in."),
	S_WIRED: (SWAP, "2026-12-24T15:34:07Z", "underside-wired-6219395.jpg", "4ea7a0b0676407ba41b6c113908046b6d9f3f0e0ce0a926f08a9e6c0fb2ca3c6", "Photo in post 6219395: the same underside before it was stripped, complete with harness and mechanisms."),
	S_BARE: (f"{PINSIDE}/fathom-original-pf-prepped-for-restoration", "2026-12-24T15:34:07Z", "bare-playfield-4363218.jpg", "98d85c08ff611240543f50a066dfd8760eaa3cd20ddb17cfb096971ba8fe1a19", "Photo in post 4363218: another original playfield, completely stripped, from above."),
	S_TOPSIDE: (SWAP, "2026-12-24T15:34:07Z", "topside-1-6239774.jpg", "88a73a5863b192c3c5b93dace06d7b9131ac2b6743a1d33adbed75b017ea5234", "Photo in post 6239774: the front of the first machine's new playfield from above, trough and lane guides fitted, the apron off."),
	S_TROUGH: (f"{PINSIDE}/fathom-trough-switches-need-pics-top-and-bottom-please", "2026-12-24T16:18:44Z", "trough-labelled-top-3506110.jpg", "21b9827a9cd049d4cf60c8e70f75835657c7458c2bbb50e1a78cc9f32583a2d5", "Photo in post 3506110: the ball trough of a third machine from above, with its owner's labels on the four contacts."),
	S_FRONT_A: (SWAP, "2026-12-24T15:30:31Z", "underside-front-wired-6227692.jpg", "b8b4f74299444b1dc3a0b2d46cc4ae14783dd62ee55970c0bf9ee72ba14f58d0", "Photo in post 6227692: the front of the first machine's underside at an angle, with the panel tilt."),
	S_FRONT_B: (SWAP, "2026-12-24T15:30:30Z", "underside-front-wired-6222704.jpg", "841f8dc8f93ba2c4f7b2731006c792f033d2978fe4c052dd99aa9ed602bf5bca", "Photo in post 6222704: the same part from another angle."),
	S_BUMPERS: (SWAP, "2026-12-24T15:30:37Z", "bumper-wiring-6233512.jpg", "d4997d1f800cc3c224ffed6bd36a9246ae0fdd3e80d02fa9a27985dd4250e09c", "Photo in post 6233512: the three thumper bumpers of the first machine from below, with the colours of their switch and lamp wires."),
	S_ASSEMBLED: (SWAP, "2026-12-24T15:30:28Z", "underside-assembled-6222258.jpg", "651f7742355cafc8bc76aca0218a70e246c879d96a7f6fb4f1fa9b2a105d5c74", "Photo in post 6222258: the assembled underside of the first machine, with the solenoid expander board and the lamp beside it at the front."),
	S_CREDIT: (SWAP, "2026-12-24T15:30:53Z", "credit-lamp-6246039.jpg", "8da8b9e9767588cda36e92d01059c854842b4e2d5752a136241172cd0c294b77", "Photo in post 6246039: the credit lamp under the apron of the first machine."),
}


def photo_sources() -> list[dict]:
	register, cameras = set(PAGE_SOURCES.values()), {S_FRONT_A, S_FRONT_B}
	used = lambda source: (
		f" The pixel reads and the fit are in tools/seeds/bally/{SLUG}-photo-register.json." if source in register
		else f" The pixel reads and the camera are in tools/seeds/bally/{SLUG}-cameras.json." if source in cameras else ""
	)
	return [
		{"id": source, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": sha256, "original_filename": name,
		 "locator": f"{shows} Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/pinside/{name}.{used(source)}",
		 "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor"}
		for source, (uri, acquired, name, sha256, shows) in PHOTO_RECORDS.items()
	]


def sources() -> list[dict]:
	runtime = json.loads((ROOT / RUNTIME_SUMMARY).read_text(encoding="utf-8"))
	pinned = {"uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT}
	manual = lambda name, sha256, acquired: {
		"kind": "manual", "uri": f"external:pinmame-manuals/by-machine/{MACHINE_ID}/ipdb/{name}", "sha256": sha256, "original_filename": name, "acquired_at": acquired,
		"rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed", "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; scan hosted by the Internet Pinball Database",
	}
	local = {"license": "NOASSERTION", "attribution": "Local analysis and runs of the user-authorized ROM corpus; ROM bytes remain external"}
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", **pinned, "locator": "PinmameGetGames entries fathom, fathoma and fathomb; acquired_at is the pinned revision's commit time", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", **pinned,
		 "locator": (
			 "src/wpc/by35games.c lines 1261-1289 (the three drivers: INITGAME2 GEN_BY35, dispBy7, FLIP_SW(FLIP_L), 8 extra lamp columns, SNDBRD_BY61B); src/wpc/driver.c lines 277-279 (ROM dates); "
			 "src/wpc/by35.c and by35.h (lamp strobes, solenoid decoder, continuous outputs and the sixth switch strobe, smoothing of lamps and solenoids, diagnostic inputs -7 to -5, option switch defaults); src/wpc/core.c (core_updateSw: the flipper column and the flipper outputs 45-48); "
			 "src/lisy/lisy35.c (Fathom's sixth strobe on the bit of solenoid 20). acquired_at is the pinned revision's commit time"
		 ),
		 "license": "BSD-3-Clause for the BY35 driver files; PinMAME old MAME license for the unmarked core.c and driver.c (pinned LICENSE)", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PROFILE_REVISION, "acquired_at": PROFILE_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by35 as last changed at the revision given: public ranges for switches, option switches, solenoids and lamps, and the profile-local identities 1-4 for general illumination, which no controller output drives", "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=829", "acquired_at": "2026-12-24T16:44:00Z", "sha256": IPDB_PAGE_SHA, "original_filename": "ipdb829.html",
		 "locator": "IPDB machine id 829: Fathom, Bally Manufacturing Corporation, manufactured August 1981, model 1233, MPU Bally AS-2518-35, 3,500 units (confirmed); design Ward Pemberton, art Greg Freres. Read from the Internet Archive's capture https://web.archive.org/web/20261016072307id_/https://www.ipdb.org/machine.cgi?id=829",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is kept locally for curation", "excerpts": excerpt_entries(S_IPDB)},
		{"id": S_MANUAL, **manual(MANUAL_NAME, MANUAL_SHA, "2026-08-06T23:34:41Z"),
		 "locator": "40-page scan of the Bally game #1233 instructions. PDF page 5: tilt switches; 8-9: features and scoring; 11-13 and 19: self test and option switches; 23: solenoid and switch self-test tables; 24: Figure V; 26: parts list; 37: auxiliary lamp driver parts",
		 "excerpts": excerpt_entries(S_MANUAL)},
		{"id": S_SHEETS, **manual(SCHEMATICS_NAME, SCHEMATICS_SHA, "2026-08-06T23:35:38Z"),
		 "locator": "12-page scan of the game's schematics. PDF page 1: power supply W-1233; 6: auxiliary lamp driver W-1207-9; 7: solenoid driver W-1183-34c; 8: lamp driver W-1182-34c; 9: solenoid expander W-1251b; 10: cabinet W-1186-13; 11: playfield W-1192-30; 12: back box W-1187-30",
		 "excerpts": excerpt_entries(S_SHEETS)},
		*photo_sources(),
		{"id": S_AUX_SCAN, "kind": "rom_static_analysis", "uri": f"internal:{AUX_SCAN_PATH.relative_to(ROOT).as_posix()}", "revision": PINMAME_REVISION, "sha256": file_sha256(AUX_SCAN_PATH), "acquired_at": "2026-12-24T16:44:12Z",
		 "locator": (
			 "tools/by35_auxiliary_lamp_scan.py over the program ROMs of all three sets, whose CRC32 it checks: the lamp interrupt's loop strobes the auxiliary board with selectors 0-2 and is the only code that sends it lamp data. acquired_at is when the result was generated"
		 ), **local},
		{"id": S_OPTIONS, "kind": "rom_static_analysis", "uri": f"internal:{OPTION_SEED_PATH.relative_to(ROOT).as_posix()}", "revision": PINMAME_REVISION, "sha256": file_sha256(OPTION_SEED_PATH), "acquired_at": "2026-12-24T17:04:16Z",
		 "locator": (
			 "tools/fathom_option_switches.py: every instruction of the three ROM sets that reads the RAM copy of option switches S9-S24 by its address, and eight whole-game runs of fathom that differ only in S14, S15, S16, S21 or S24. "
			 "The runs are retained as external:pinmame-review-artifacts/fathom-1981/option-switches. acquired_at is when the result was generated"
		 ), **local},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/fathom-1981/extracted-vpxtool/script.vbs", "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": "2026-08-07T20:27:51Z",
		 "locator": "The retained table's embedded script: cGameName (line 982), the solenoid callbacks (lines 1031-1044), the right flipper key closing switch 7 (lines 1562 and 1574) and the auxiliary lamp bindings (lines 1749-1775)", "license": "NOASSERTION", "attribution": "vogliadicane"},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/fathom-1981/source/Fathom (Bally 1981).vpx", "sha256": TABLE_SHA, "original_filename": "Fathom (Bally 1981).vpx", "known_working": True, "acquired_at": "2026-08-07T20:27:33Z",
		 "locator": (
			 f"\"Fathom vintage\" 1.0 by vogliadicane (vpforums, March 31, 2017), extracted with vpxtool 0.33.3 into {EXTRACTION_FILE_COUNT} files and {EXTRACTION_BYTE_COUNT:,} bytes, whose canonical manifest has SHA-256 {SEED['extraction_manifest_sha256']}; bounds {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. "
			 f"Every object used is frozen in tools/seeds/bally/{SLUG}-spatial.json."
		 ),
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "vogliadicane"},
		{"id": S_SCAN, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/fathom-1981/scan-table/Fathom (Bally 1981) Vintage Mod_v1.2.vpx", "sha256": SCAN_TABLE_SHA, "original_filename": "Fathom (Bally 1981) Vintage Mod_v1.2.vpx", "acquired_at": "2026-12-24T15:34:08Z",
		 "locator": f"A modified version 1.2 of the same table. Only its picture Playfield_clean.png is used, a flat 1930 x 3860 scan of a real bare playfield with its printed inserts, slots and holes; it is retained beside the table at SHA-256 {SCAN_SHA} and is the frame of the photo register.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Community table authors"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-24T16:44:12Z",
		 "locator": f"{len(runtime['runtime']['raw_runs'])} pinned LibPinMAME runs of fathom from empty NVRAM: the solenoid and switch self tests, the flippers and the tilt, the lanes and bumpers, the six-target bank, the middle bank, multiball and a game played to its end",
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
			"id": MACHINE_ID, "name": "Fathom", "manufacturer": "Bally", "model_number": "1233", "year": 1981, "kind": "physical_pinball", "ipdb_id": 829, "opdb_id": "GrPO3-M9Rpx",
			"playfield": {"width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx", "provenance": prov("validated", S_TABLE)},
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": dict.fromkeys((
				"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "display_inventory", "spatial_placement",
			), "validated"),
		},
		"controller": {"platform": "pinmame.by35", "inversion_applied_by_emulator": True, "hardware_generation": "0x0000000400000"},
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
	{"devices": [did(1), did(2), did(3), did(4)], "class": "the reset coil of a target bank at the mean position of the targets it raises; the coil itself hangs below the wood and is not measured"},
	{"devices": [f"{did(n)}.effect.2" for n in SHARED_COILS] + [did(15)], "class": "the coil that knocks down one in-line target at that target"},
	{"devices": [did(13), did(14), sid(4), sid(5)], "class": "saucer: the kicker and the switch share the hole"},
	{"devices": [did(7), sid(1)], "class": "outhole: the kicker at the contact of the ball it serves; the coil sits further right on top of the board"},
	{"devices": [did(8), did(9), did(10), sid(38), sid(39), sid(40), lid(12), lid(28), lid(44)], "class": "coil, skirt switch and lamp of a thumper bumper at the bumper's centre"},
	{"devices": [sid(n) for n in (*range(27, 36), 17)], "class": "a target that stands in a larger opening is checked against the opening and not against a mark of its own"},
	{"devices": ["every playfield lamp except 12, 28, 44, 59, 66, 82, 98 and 113"], "class": "a lamp below an insert or a star button at the centre of the insert or button"},
	{"devices": [sid(15)], "class": "the panel tilt hangs below the wood; two photographs of the underside give its place, and the placement is the point of the playfield above its weight"},
	{"devices": [f"{sid(36)}.sensor.2", f"{sid(37)}.sensor.2"], "class": "the front leaf contact of a slingshot shares its slot with a general illumination socket; both have the centre of the slot"},
]
EXCLUDED_OBJECTS = [
	"The table's switch 18 and switch 19 objects, its slingshot walls and its ball drain and release objects are not used: those contacts are measured.",
	"The table's lights at the rear edge and in the left lane are used only as checks of measured sockets. One of them, Light66e, is lit with lamp 66 but stands at the socket of lamp 113.",
	"L59 is not used: it stands 0.031 away from the socket hole of the credit lamp.",
	"The table's GI lights are not used as positions: the sockets are measured on the scan and on photographs.",
	"The lights with a letter suffix that are not named in a device, the bumper light overlays and the flasher objects are render helpers.",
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
	claimed = {key: item["extrapolation"] for key, item in sorted(positions.items()) if "extrapolation" in item}
	parts = CAMERAS["parts"]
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
			"vpx_table_sha256": TABLE_SHA, "extraction_manifest_sha256": SEED["extraction_manifest_sha256"], "playfield_scan_sha256": SCAN_SHA, "spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH), "camera_seed_sha256": file_sha256(CAMERA_SEED_PATH), "manual_sha256": MANUAL_SHA, "schematics_sha256": SCHEMATICS_SHA,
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
				"The frame is a flat scan of a real bare playfield that a modified version of the same table draws edge to edge. Each photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position on another page must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks. A position whose own measurement lies outside the controls has to name two photographs that agree on it; the entry `extrapolation` has the figures."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"], "positions": positions, "open_holes": REGISTER["open_holes"],
			"extrapolated_checks": extrapolated,
		},
		"cameras": {"rule": "A part below the wood is located from the sight lines of two photographs whose cameras are fitted to parts of the playfield. Inserts that were not used in the fits are located the same way as a check.", "read_by": CAMERA_SEED["read_by"], "placement_offsets": photo_cameras.check_placements(CAMERA_SEED, CAMERAS, {item["id"]: (item["x"], item["y"]) for item in placements}), **CAMERAS},
		"projections": PROJECTIONS,
		"excluded_objects": EXCLUDED_OBJECTS,
		"unresolved": [],
		"promotion_decision": "Author ready: every playfield device has a validated placement, from a table point that the bare playfield scan confirms, from the photo register or from the two cameras, and no authoring question is open.",
	}
	illumination = {key: item for key, item in sorted(positions.items()) if key.startswith("gi.")}
	outside = lambda check: " (extrapolated)" if check.get("enclosed") is False else ""
	row = lambda key, item: f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(check['offset']) + outside(check) for check in item['checks'])} |"
	lines = [
		"# Fathom (Bally 1981) spatial audit",
		"",
		f"Coverage: **author_ready**. {report['promotion_decision']}",
		"",
		f"The coordinate frame is the retained table \"Fathom vintage\" 1.0 by vogliadicane at SHA-256 `{TABLE_SHA}` (extraction of {EXTRACTION_FILE_COUNT} files, {EXTRACTION_BYTE_COUNT:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). "
		f"Its bounds are {BOUNDS['right']:g} x {BOUNDS['bottom']:g}. Table coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places; measured coordinates carry three.",
		"",
		f"There are {len(placements)} placements, all validated. Every other device carries a `not_applicable` record ({', '.join(f'{count} {reason}' for reason, count in counts.items())}).",
		"",
		"## Table points checked against the playfield",
		"",
		f"A modified version 1.2 of the same table carries a flat scan of a real bare playfield (`Playfield_clean.png`, SHA-256 `{SCAN_SHA}`) with its printed inserts, slots and holes. A reader who had not seen any table data measured them. "
		f"{len(TABLE_OFFSETS)} table objects were then compared with the part they stand for: the largest offset is {table_largest}, against a limit of {PHOTO_SEED['table_checks']['limit']}. "
		f"{len(OPENING_OBJECTS)} more objects stand in larger openings (the six-target bank, the middle bank and the right center target), and each lies inside its opening.",
		"",
		"The comparison also shows which insert each light of the table stands at: L40 and L56 stand at each other's inserts, and L11 at the shoot again insert that lamp 43 lights. The definition uses the insert that carries the lamp's wire and text.",
		"",
		"## Parts measured on the scan and on photographs",
		"",
		"The table does not show the general illumination sockets, the sockets at the rear edge and in the left lane, the ball trough contacts, the slingshot and rebound contacts, the spinner contact or the credit lamp reliably. They were measured on the scan and compared with photographs of other boards.",
		"",
		"| Page | Picture | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()),
		"",
		f"Each position is confirmed on another page or by a table object; the largest offset is {largest} against a limit of {PHOTO_SEED['limit']}. "
		f"For {', '.join(f'`{key}`' for key in extrapolated)} the controls do not surround the point on a page that checks it.",
		"",
		"For the following positions no photograph has controls on all sides. They count only because two photographs of different boards, or the scan and two photographs, give the same place:",
		"",
		*(f"- `{key}`: {playfield_register.extrapolation_figures(claim)}; disagreement {claim['disagreement']}." for key, claim in claimed.items()),
		"",
		"| Position | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(row(key, item) for key, item in sorted(positions.items()) if key not in illumination),
		"",
		"## General illumination",
		"",
		f"The playfield string has {len(illumination)} sockets. The playfield sheet prints no count. "
		f"A reader listed every open hole and slot of the bare playfield; the {len(REGISTER['open_holes'])} that are neither a placement nor a control have a known other use. On the underside of a machine with its sockets in place every socket belongs to a switched lamp or to this list.",
		"",
		"| Socket | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*(row(key, item) for key, item in illumination.items()),
		"",
		"## The panel tilt",
		"",
		f"The weight of the panel tilt hangs about {-parts['tilt-weight']['height']} units below the surface of the playfield. Two photographs of the underside with fitted cameras ({CAMERAS['photos']['underside-front-a']['controls']} and {CAMERAS['photos']['underside-front-b']['controls']} controls) place it at {parts['tilt-weight']['x']}, {parts['tilt-weight']['y']}. "
		f"Four inserts that no camera was fitted to were located the same way; the largest offset is {max(part['offset'] for part in parts.values() if 'offset' in part)}.",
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
		print("Fathom definition, knowledge note and spatial report match the deterministic curator.")
		return 0
	for path, want in outputs:
		write_bytes(path, want)
		print(f"wrote {path}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Deterministic curator for Stern Star Gazer (1980).

Regenerates ``machines/author-ready/stern/star-gazer-1980.json`` and its knowledge note from the tables
below, so the artifact reproduces byte for byte and drift is detected. ``--check`` refuses drift
and never writes; ``--regenerate`` writes.

The tables are the curated result of the evidence in the priority the runbook sets out: the
retained ROM's own service and gameplay behaviour for runtime semantics and the public-address
translation, the IPDB manual and schematics for physical construction, wiring and the printed
identification numbers, the retained known-working table for runtime bindings and coordinates,
photographs of owners' playfields for sockets, contacts and factory wires, and the pinned
PinMAME source for emulator topology. Four facts here look like tidy-ups and are
not; each is argued in ``knowledge/stern/star-gazer-1980.md`` and in the device note it affects:

- the printed solenoid numbers are test-display and driver-position numbers, not public addresses;
- public lamps 24 and 25 reach Q25 and Q24, and public 42 and 58 reach Q41 and Q46, two crossed
  pairs against the order of the other fifty-six;
- the retained table draws the bonus star turned by half and has no lamps 31 and 47;
- the matrix drawing prints SCORPIO at 19 and LIBRA at 20, but the factory wired the Libra target
  to switch 19, as the ROM expects.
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

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "stern" / "star-gazer-1980.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "stern" / "star-gazer-1980.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "star-gazer-1980.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "stern" / "star-gazer-1980.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "stern" / "star-gazer-1980.md"
SPATIAL_SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "star-gazer-1980-spatial.json"
EXCERPT_SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "star-gazer-1980-excerpts.json"
KNOWLEDGE_SOURCE_PATH = ROOT / "tools" / "seeds" / "stern" / "star-gazer-1980-knowledge.md"
RUNTIME_SUMMARY = "evidence/runtime/by35/star-gazer-1980-harness.json"
LAMP_PROBE_SUMMARY = "evidence/runtime/by35/star-gazer-1980-lamp-probe.json"
PHOTO_SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "star-gazer-1980-photo-register.json"
# The reviewed pixel reads. Any other seed is refused.
PHOTO_SEED_SHA256 = "f450f176761f14068643a70d258172b597de41f6393439c51a616f5dcf5ae707"
EXCERPT_DIR = "evidence/excerpts/stern.star-gazer.1980"

MACHINE_ID = "stern.star-gazer.1980"
PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"

S_CATALOG = "pinmame.catalog.8371478a7640"
S_CORE = "pinmame.core.8371478a7640"
S_PROFILE = "controller-profile.pinmame-stern-mpu200"
S_IPDB = "ipdb.2346"
S_MANUAL = "manual.stern.star-gazer.1980"
S_SCHEMATIC = "schematic.stern.star-gazer.1980"
S_LIBRARY = "vpinmame-library.stern-vbs"
S_SCRIPT = "vpx-script.star-gazer.v2-0-0"
S_TABLE = "vpx-table.star-gazer.v2-0-0"
S_RUNTIME = "runtime.star-gazer.harness"
S_LAMP_PROBE = "runtime.star-gazer.lamp-probe"
S_HARNESS_FRONT = "photo.star-gazer.harness-maker-front"
S_HARNESS_REAR = "photo.star-gazer.harness-maker-rear"
S_ORIGINAL_REAR = "photo.star-gazer.original-board-rear"
S_ORIGINAL_FRONT = "photo.star-gazer.original-board-front"
S_REBUILD = "photo.star-gazer.rebuild-underside"
S_LAMP_KEY = "photo.star-gazer.harness-maker-lamp-key"
S_LAMP_TEMPLATE = "photo.star-gazer.rebuild-lamp-template"
S_FACTORY_HARNESS = "photo.star-gazer.factory-harness-a"
S_FACTORY_HARNESS_B = "photo.star-gazer.factory-harness-b"
S_FACTORY_TOP = "photo.star-gazer.factory-playfield"
S_LIGHT_PANEL = "photo.star-gazer.light-panel-back"
S_LIGHT_PANEL_FRONT = "photo.star-gazer.light-panel-front"
S_HARNESS_NOTES = "post.star-gazer.harness-maker-notes"
S_CALLOUTS = "drawing-callouts.star-gazer.2026-10-02"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "star-gazer-1980-callouts.json"

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]

sys.path.insert(0, str(ROOT / "tools"))
from star_gazer_spatial_seed import SWITCH_OBJECTS  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

# photo-register page -> source record. The bare-board scan is the table's own playfield picture.
PAGE_SOURCES = {
	"board-scan": S_TABLE, "harness-front-underside": S_HARNESS_FRONT, "harness-rear-underside": S_HARNESS_REAR,
	"original-rear-top": S_ORIGINAL_REAR, "original-front-top": S_ORIGINAL_FRONT, "sockets-underside": S_REBUILD,
}


def load_register(path: Path = PHOTO_SEED_PATH) -> tuple[dict, dict]:
	seed = json.loads(path.read_text(encoding="utf-8"))
	if hashlib.sha256(canonical_bytes(seed)).hexdigest() != PHOTO_SEED_SHA256:
		raise SystemExit("the photo-register reads differ from the reviewed seed")
	register = playfield_register.evaluate(seed, {name: (item["x"], item["y"]) for name, item in OBJECTS.items()})
	weak = [key for key, item in register["positions"].items() if not (item["enclosed"] or "extrapolation" in item)]
	if weak:
		raise SystemExit(f"no controls enclose these positions: {weak}")
	return seed, register


PHOTO_SEED, REGISTER = load_register()


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(refs)}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def at(name: str) -> tuple[float, float]:
	item = OBJECTS[name]
	return item["x"], item["y"]


def register_sources(key: str) -> list[str]:
	pages = [REGISTER["positions"][key]["page"], *(check["page"] for check in PHOTO_SEED["positions"][key]["checks"] if "page" in check)]
	return list(dict.fromkeys(PAGE_SOURCES[page] for page in pages))


def measured(placement_id: str, role: str, key: str, *refs: str, obj: str | None = None) -> dict:
	"""A placement the photo register confirms: the table object it checks, or its own measurement without one."""
	item = REGISTER["positions"][key]
	if obj is None:
		point = (item["x"], item["y"])
	elif {"object": obj} in PHOTO_SEED["positions"][key]["checks"]:
		point = at(obj)
	else:
		raise SystemExit(f"the photo register does not check {obj} at {key}")
	return placement(placement_id, role, point, "validated", *dict.fromkeys((*register_sources(key), *refs)))


def placement(placement_id: str, role: str, point: tuple[float, float], status: str, *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov(status, *refs)}


def located(status: str, *placements: dict) -> dict:
	return {"status": status, "placements": list(placements)}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

STROBES = [("W-R", "A4J2-1"), ("BRN-W", "A4J2-2"), ("W-BLU", "A4J2-3"), ("W-Y", "A4J2-4"), ("Y-R", "A4J2-5")]
RETURNS = [("BRN", "A4J2-8"), ("GREY", "A4J2-9"), ("W-O", "A4J2-10"), ("W-B", "A4J2-11"), ("W-G", "A4J2-12"), ("W-BRN", "A4J2-13"), ("BRN-Y", "A4J2-14"), ("O", "A4J2-15")]
# Switches the matrix drawing prints a capacitor symbol across.
CAPACITOR = {7, 8, 10, 11, 15, 16, 17, 18, 19, 20, 21, 31, 32, 36, 37, 38, 39, 40}

# number -> (label, switch_type, pulse, roles, location, drawn label)
SWITCHES = {
	1: ("Left coin chute", "other", True, ["cabinet.coin-door"], "Coin door, left chute", ""),
	2: ("Center coin chute", "other", True, ["cabinet.coin-door"], "Coin door, center chute", ""),
	3: ("Right coin chute", "other", True, ["cabinet.coin-door"], "Coin door, right chute", ""),
	4: ("Left spinner", "leaf", True, [], "Spinner on the left wall", "(L) SPIN."),
	5: ("Right spinner", "leaf", True, [], "Spinner at the lower end of the right-hand lane", "(R) SPIN."),
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", ""),
	7: ("Tilt (ball-roll and plumb-bob pendulum)", "tilt", False, ["cabinet.tilt"], "Cabinet: ball-roll tilt and plumb-bob pendulum tilt", ""),
	8: ("Slam and vibration tilt", "tilt", False, ["cabinet.slam"], "Tilt board, coin door and playfield vibration switch", "SLAM"),
	9: ("Center spinner", "leaf", True, [], "Spinner at the upper-left lane mouth", "(CNTR.) SPIN."),
	10: ("Gemini stand-up target", "leaf", True, [], "Upper-left arch", 'S.U. "GEMINI"'),
	11: ("Cancer stand-up target", "leaf", True, [], "Upper-left arch", 'S.U. "CANCER"'),
	12: ("Left thumper bumper", "leaf", True, [], "Left thumper bumper skirt", "(L) THUMPER"),
	13: ("Right thumper bumper", "leaf", True, [], "Right thumper bumper skirt", "(R) THUMPER"),
	14: ("Center thumper bumper", "leaf", True, [], "Center thumper bumper skirt", "(CNTR) THUMPER"),
	15: ("Right slingshot", "leaf", True, [], "Right slingshot", "(R) SLINGSHOT"),
	16: ("Left slingshot", "leaf", True, [], "Left slingshot", "(L) SLINGSHOT"),
	17: ("Leo stand-up target", "leaf", True, [], "Upper-left arch", 'S.U. "LEO"'),
	18: ("Virgo stand-up target", "leaf", True, [], "Upper-left arch", 'S.U. "VIRGO"'),
	19: ("Libra stand-up target", "leaf", True, [], "Upper-right arch", 'S.U. "SCORPIO"'),
	20: ("Scorpio stand-up target", "leaf", True, [], "Upper-right arch", 'S.U. "LIBRA"'),
	21: ("Sagittarius stand-up target", "leaf", True, [], "Upper-right arch", 'S.U. "SAGITTARIUS"'),
	22: ("Lower-left drop target, bottom", "leaf", False, [], "Left drop-target bank", "BOT.(L) D.T."),
	23: ("Lower-left drop target, middle", "leaf", False, [], "Left drop-target bank", "MID.(L) D.T."),
	24: ("Lower-left drop target, top", "leaf", False, [], "Left drop-target bank", "TOP (L) D.T."),
	25: ("Upper-left drop target, left", "leaf", False, [], "Upper-left drop-target bank", "(L) CNTR. D.T."),
	26: ("Upper-left drop target, middle", "leaf", False, [], "Upper-left drop-target bank", "(M) CNTR. D.T."),
	27: ("Upper-left drop target, right", "leaf", False, [], "Upper-left drop-target bank", "(R) CNTR D.T."),
	28: ("Right drop target, top", "leaf", False, [], "Right drop-target bank", "TOP (R) D.T."),
	29: ("Right drop target, middle", "leaf", False, [], "Right drop-target bank", "MID.(R) D.T."),
	30: ("Right drop target, bottom", "leaf", False, [], "Right drop-target bank", "BOT.(R) D.T."),
	31: ("Capricorn stand-up target", "leaf", True, [], "Right wall of the upper-right arch", 'S.U. "CAPRICORN"'),
	32: ("Aquarius stand-up target", "leaf", True, [], "Right wall of the upper-right arch", 'S.U. "AQUARIUS"'),
	33: ("Outhole", "leaf", False, [], "Outhole between the flipper bays", "OUT HOLE"),
	34: ("Right outlane", "leaf", True, [], "Right outlane", "(R) OUT LANE"),
	35: ("Left outlane", "leaf", True, [], "Left outlane", "(L) OUT LANE"),
	36: ("Right star roll-over button", "leaf", True, [], "Right inlane, above the flipper", "(R) R.O.B."),
	37: ("Left star roll-over button", "leaf", True, [], "Left inlane, above the flipper", "(L) R.O.B."),
	38: ("Pisces stand-up target", "leaf", True, [], "Right wall of the upper-right arch", 'S.U. "PISCES"'),
	39: ("Aries stand-up target", "leaf", True, [], "Lower right wall", 'S.U. "ARIES"'),
	40: ("Taurus stand-up target", "leaf", True, [], "Lower right wall", 'S.U. "TAURUS"'),
}

# Extra provenance and prose per switch.
SWITCH_NOTES = {
	1: "The manual lists 1 as CHUTE (LEFT). The ROM's switch test displays 1 when public 1 is closed and a coin on it posts a credit.",
	2: "The manual lists 2 as CHUTE (CENTER).",
	3: "The manual lists 3 as CHUTE (RIGHT).",
	4: "The manual calls 4 the left spin target and the left spinner. The ROM scores 200 for a closure.",
	5: "The manual calls 5 the right spin target and the right spinner. The ROM scores 200 for a closure.",
	6: "A credit with a ball in the outhole starts the game: the ROM fires the three drop-bank resets and the outhole kicker and raises the flipper-enable relay.",
	7: "The manual's location list gives two contacts for 7, ROLL-TILT and PENDULUM, and its adjustment text names three normally open tilts (plumb bob, ball roll above it, and a panel tilt under the playfield). Closing public 7 in play makes the ROM drop the flipper-enable relay and kills the flippers and bumpers until the ball is served again.",
	8: "The manual lists 8 as SLAM & VIB. TILTS, with the tilt board and the door and playfield vibration contacts on it, and describes a slam switch on the front door and one on the tilt board.",
	9: "The manual calls 9 SPIN TARGET (CENTER); the playfield drawing puts it at the upper-left lane mouth, level with the upper-left drop-target bank, and the table models a spinner there. The ROM scores 200 for a closure, or the lit value shown by the left upper bank.",
	12: "The manual lists 12 as THUMPER (LEFT) and the playfield drawing numbers the top-left bumper 12. A closure makes the ROM fire public coil 5.",
	13: "The manual lists 13 as THUMPER (RIGHT) and the playfield drawing numbers the top-right bumper 13. A closure makes the ROM fire public coil 11.",
	14: "The manual lists 14 as THUMPER (CENTER) and the playfield drawing numbers the lower centre bumper 14. A closure makes the ROM fire public coil 8.",
	15: "Two leaf contacts in parallel, one behind each end of the slingshot rubber. The manual lists 15 as RIGHT SLINGSHOT. A closure makes the ROM fire public coil 1; the factory location drawing prints 15 at the right slingshot and prints no number at the left one.",
	16: "Two leaf contacts in parallel, one behind each end of the slingshot rubber. The manual lists 16 as LEFT SLINGSHOT. A closure makes the ROM fire public coil 2.",
	19: "The matrix drawing prints this switch S.U. \"SCORPIO\" and the factory location drawing prints 19 to the right of 20; both have the pair the wrong way round. The ROM lights the Libra lamp (public 2) when this switch closes, and on a machine with its factory harness the leftmost target of the upper-right arch, beside the Libra constellation, carries the W-O wire of return A4J2-10, which is this switch. A harness maker who wired a playfield by the printed charts found that the Libra target lit Scorpio and the other way round.",
	20: "The matrix drawing prints this switch S.U. \"LIBRA\" and the factory location drawing prints 20 at the left end of the upper-right arch; both have the pair the wrong way round. The ROM lights the Scorpio lamp (public 18) when this switch closes, and on a machine with its factory harness the second target of the arch, beside the Scorpio constellation, shows plain white wires and no W-O wire. See switch 19.",
	33: "The ROM kicks the outhole (public coil 12) while this switch is closed after a credit starts a game and again after a drain. The retained table models the outhole as a kicker beside the shooter lane that feeds the shooter; the manual's drawing numbers 33 at the outhole between the flipper bays, which is where the table's drain kicker sits.",
	34: "The manual lists 34 as RIGHT OUT LANE; the ROM scores 5,000 for a closure.",
	35: "The manual lists 35 as LEFT OUT LANE; the ROM scores 5,000 for a closure.",
	36: "The manual lists 36 as RIGHT ROLL-OVER BUTTON; the factory drawing draws a star on it. The ROM scored 4,000 for the first closure in the retained run (the manual: 2,000, plus spotting a zodiac target worth 1,000 and advancing the bonus 1,000).",
	37: "The manual lists 37 as LEFT ROLL-OVER BUTTON; the factory drawing draws a star on it. The ROM scored 2,000 for the closure in the retained run.",
}

ZODIAC = {10: "Gemini", 11: "Cancer", 17: "Leo", 18: "Virgo", 19: "Libra", 20: "Scorpio", 21: "Sagittarius", 31: "Capricorn", 32: "Aquarius", 38: "Pisces", 39: "Aries", 40: "Taurus"}
# The public lamp each zodiac closure lights in the retained gameplay run.
ZODIAC_LAMP = {10: 1, 11: 17, 17: 33, 18: 49, 19: 2, 20: 18, 21: 34, 31: 50, 32: 3, 38: 19, 39: 35, 40: 51}


# The slingshots' contacts, rear one first, and the table objects the photo register checks for a switch.
SLINGSHOT_CONTACTS = {15: ("slingshot.right-rear-contact", "slingshot.right-front-contact"), 16: ("slingshot.left-rear-contact", "slingshot.left-front-contact")}
SWITCH_POSITIONS = {
	12: "bumper.left", 13: "bumper.right", 14: "bumper.center", 19: "target-slot.libra", 20: "target-slot.scorpio",
	23: "bank.lower-left", 26: "bank.upper-left", 29: "bank.right", 33: "outhole", 36: "rollover.right", 37: "rollover.left",
}


def switch_sources(number: int) -> list[str]:
	refs = [S_MANUAL, S_SCHEMATIC, S_RUNTIME]
	if number in {1, 2, 3, 6, 7, 8}:
		refs.append(S_LIBRARY)
	if number in SWITCH_OBJECTS or number == 33:
		refs.extend([S_SCRIPT, S_TABLE])
	if number in {7, 8}:
		refs.append(S_CORE)
	if number in {19, 20}:
		refs.extend([S_FACTORY_HARNESS, S_HARNESS_NOTES])
	if number in SLINGSHOT_CONTACTS:
		refs.append(S_REBUILD)
	return refs


def matrix_switch(number: int) -> dict:
	label, switch_type, pulse, roles, location, drawn = SWITCHES[number]
	strobe, row = (number - 1) // 8, (number - 1) % 8
	physical: dict = {"switch_type": switch_type, "location": location}
	if number in SLINGSHOT_CONTACTS:
		physical["quantity"] = 2
	notes = []
	if number in ZODIAC:
		notes.append(f"Matrix drawing label {drawn}. Closing it in play scores 1,000 and lights the {ZODIAC[number]} lamp (public {ZODIAC_LAMP[number]}) in the retained gameplay run.")
	if number in SWITCH_NOTES:
		notes.append(SWITCH_NOTES[number])
	if number in CAPACITOR:
		notes.append("The matrix drawing prints a capacitor symbol across this switch's contact.")
	if number in range(22, 31):
		notes.append("Held closed while the target is down and released when the bank reset raises it.")
	if notes:
		physical["notes"] = " ".join(notes)
	item = {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number), ("manual.address", number)),
		"normally_closed": False,
		"pulse": pulse,
		"availability": "used",
		"physical": physical,
		"wiring": {
			"board": "MPU module A4",
			"control_wire": STROBES[strobe][0],
			"control_connection": STROBES[strobe][1],
			"return_wire": RETURNS[row][0],
			"return_connection": RETURNS[row][1],
		},
		"provenance": prov("validated", *switch_sources(number)),
	}
	if roles:
		item["roles"] = roles
	item["spatial"] = switch_spatial(number, roles)
	return item


def switch_spatial(number: int, roles: list[str]) -> dict:
	if roles:
		return not_applicable("cabinet_or_service", S_MANUAL, S_LIBRARY)
	device_id = f"switch.{slug(SWITCHES[number][0])}"
	if number in SLINGSHOT_CONTACTS:
		return located("validated", *(measured(f"{device_id}.sensor{suffix}", "sensor", key) for suffix, key in zip(("", "-2"), SLINGSHOT_CONTACTS[number])))
	name = SWITCH_OBJECTS[number][1]
	if number in SWITCH_POSITIONS:
		return located("validated", measured(f"{device_id}.sensor", "sensor", SWITCH_POSITIONS[number], S_MANUAL, obj=name))
	# A table placement is an observation until the factory drawing's callout check promotes it.
	return located("observed", placement(f"{device_id}.sensor", "sensor", at(name), "observed", S_TABLE, S_MANUAL))


def service_switch(number: int, label: str, location: str, notes: str) -> dict:
	return {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"normally_closed": False,
		"pulse": False,
		"availability": "used",
		"physical": {"switch_type": "button", "location": location, "notes": notes},
		"roles": ["service.diagnostic"] if number != -7 else ["service.self-test"],
		"provenance": prov("validated", S_LIBRARY, S_CORE, S_MANUAL),
		"spatial": not_applicable("cabinet_or_service", S_LIBRARY, S_CORE),
	}


def flipper_button(number: int, label: str, availability: str, side: str) -> dict:
	item = {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": availability,
		"physical": {"switch_type": "button", "location": "Cabinet side"},
	}
	if availability == "used":
		item["normally_closed"] = False
		item["pulse"] = False
		item["roles"] = [f"flipper.{side}.button"]
		item["physical"]["notes"] = (
			f"Public {number} is the cabinet flipper button. The ROM publishes the lower flipper callback ({46 if side == 'right' else 48}) only while the flipper-enable relay is raised, "
			"and ignores the button in attract mode. The manual's flipper wiring page draws the button wired to the solenoid driver's flipper circuit, not to the switch matrix."
		)
		item["provenance"] = prov("validated", S_LIBRARY, S_CORE, S_RUNTIME, S_MANUAL)
		item["spatial"] = not_applicable("cabinet_or_service", S_LIBRARY, S_CORE)
	else:
		item["physical"]["notes"] = (
			f"Public {number} is the generic upper-{side} flipper button position that PinMAME declares for every flipper board. Star Gazer has no upper flippers, "
			"and closing it in the retained gameplay run changed nothing."
		)
		item["provenance"] = prov("validated", S_CORE, S_LIBRARY, S_RUNTIME)
		item["spatial"] = not_applicable("unused", S_CORE, S_RUNTIME)
	return item


EOS_NOTE = (
	"Hard-wired contact of the {side} flipper's dual-winding assembly: the manual's flipper wiring page draws it across the hold winding, closed at rest, and "
	"opening at the end of the flipper stroke so only the hold winding stays energized. It is not a PinMAME switch address and the ROM never sees it. "
	"A harness maker who wired both contacts as that page draws them had 43 V but dead flippers, and rewired them after a Stern flipper bulletin."
)


def eos_switch(address: int, side: str) -> dict:
	flipper = "LeftFlipper" if side == "left" else "RightFlipper"
	return {
		"id": f"switch.{side}-flipper-end-of-stroke",
		"label": f"{side.title()} flipper end-of-stroke contact",
		"kind": "switch",
		"binding": {"group": "physical.input.direct", "device": address},
		"aliases": aliases(("manual.address", f"{side}-flipper-eos")),
		"normally_closed": True,
		"pulse": False,
		"availability": "used",
		"physical": {"switch_type": "leaf", "location": f"{side.title()} flipper assembly", "notes": EOS_NOTE.format(side=side)},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_PROFILE, S_HARNESS_NOTES),
		"spatial": located("validated", measured(f"switch.{side}-flipper-end-of-stroke.sensor", "sensor", f"flipper.{side}", S_MANUAL, obj=flipper)),
	}


# Option switches: number -> function as the manual's assignment chart prints it.
DIP_FUNCTIONS = {
	1: "Coin chute #1 credit ratio", 2: "Coin chute #1 credit ratio", 3: "Coin chute #1 credit ratio", 4: "Coin chute #1 credit ratio",
	5: "Flashing value lite speed (ON slow, OFF fast)", 6: "High score feature (ON replay, OFF extra ball)",
	7: "Balls per game (ON 5, OFF 3)", 8: "Background sound (ON off, OFF on)",
	9: "Coin chute #2 credit ratio", 10: "Coin chute #2 credit ratio", 11: "Coin chute #2 credit ratio", 12: "Coin chute #2 credit ratio",
	13: "Add-a-ball memory", 14: "Maximum add-a-balls", 15: "High game to date award (with 16)", 16: "High game to date award (with 15)",
	17: "Extra ball lite control", 18: "Maximum credits (with 19)", 19: "Maximum credits (with 18)", 20: "Credit display",
	21: "Match feature", 22: "Special on complete zodiac (with 24)", 23: "Special alternation", 24: "Special on complete zodiac (with 22)",
	25: "Coin chute #3 credit ratio", 26: "Coin chute #3 credit ratio", 27: "Coin chute #3 credit ratio", 28: "Coin chute #3 credit ratio",
	29: "Bottom banks spot next zodiac target", 30: "Extra ball award", 31: "Special award (with 32)", 32: "Special award (with 31)",
}


def dip_switch(number: int) -> dict:
	return {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {
			"switch_type": "dip",
			"location": "MPU module, back box",
			"notes": f"Printed function: {DIP_FUNCTIONS[number]}. The assignment chart and the pages after it are transcribed in the DIP excerpt, including three places where the manual's own pages disagree.",
		},
		"provenance": prov("validated", S_MANUAL, S_CORE),
		"spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [
		service_switch(-7, "Self-test button", "Inside the coin door", "The manual's self-test button: five presses step through the burn-in, lamp, display, solenoid and switch tests, and later presses step through the bookkeeping pages."),
		service_switch(-6, "CPU diagnostic button", "MPU module", "Named swCPUDiag in the retained Stern VPinMAME library; the manual does not describe this input."),
		service_switch(-5, "Sound diagnostic button", "Sound module", "Named swSoundDiag in the retained Stern VPinMAME library; the manual does not describe this input."),
	]
	items.extend(matrix_switch(number) for number in range(1, 41))
	items.extend([
		flipper_button(81, "Upper-right flipper button position", "unused", "right"),
		flipper_button(82, "Lower-right flipper button", "used", "right"),
		flipper_button(83, "Upper-left flipper button position", "unused", "left"),
		flipper_button(84, "Lower-left flipper button", "used", "left"),
	])
	items.extend(dip_switch(number) for number in range(1, 33))
	items.extend([eos_switch(1, "left"), eos_switch(2, "right")])
	return items


# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

# public -> printed test number, label, kind, driver, wire, connection, part, availability, placement, role, notes
COILS = {
	1: (2, "Right slingshot", "coil", "G-BLU", "A3J2-4", "J-26-1200", "used", "RightSlingshot", None,
		"Fired by switch 15. The manual's test list calls its position 2, RIGHT SLING-SHOT."),
	2: (1, "Left slingshot", "coil", "G-O", "A3J2-9", "J-26-1200", "used", "LeftSlingshot", None,
		"Fired by switch 16. The manual's test list calls its position 1, LEFT SLING-SHOT."),
	3: (5, "Upper-left drop bank reset", "coil", "G-Y", "A3J2-10", "B-27-2300", "used", "sw26", None,
		"Resets drop targets 25, 26 and 27 (the retained ROM fires it when that bank is completed and when a credit starts a game). The manual's list calls its position 5, TOP DROP BANK, and the schematic TOP DROP TARGET. It is placed on the bank's middle target because the coil is a hidden assembly behind the bank."),
	4: (6, "Right drop bank reset", "coil", "G-R", "A3J2-11", "B-27-2300", "used", "sw29", None,
		"Resets drop targets 28, 29 and 30. The manual's list calls its position 6, RIGHT DROP BANK. It is placed on the bank's middle target because the coil is a hidden assembly behind the bank."),
	5: (7, "Left thumper bumper", "coil", "R-Y", "A3J2-12", "J-26-1200", "used", "Bumper1", None,
		"Fired by switch 12. The manual's test list calls its position 7, LEFT THUMPER."),
	6: (3, "Knocker", "coil", "B-Y", "A3J2-5", "N-26-1200", "used", None, "cabinet.knocker",
		"The manual's solenoid drawing lists the knocker among the solenoids not on the playfield. The retained ROM never fired it in the gameplay probes; its address follows from the burn-in test order and the table's SolCallback(6)."),
	7: (4, "Left drop bank reset", "coil", "B-BLU", "A3J1-5", "B-27-2300", "used", "sw23", None,
		"Resets drop targets 22, 23 and 24. The manual's list calls its position 4, LEFT DROP TARGET. The playfield sheet draws it on connector A3J1 pin 5, and the solenoid sheet shows pins 5, 2 and 3 of J1 on it. It is placed on the bank's middle target because the coil is a hidden assembly behind the bank."),
	8: (8, "Center thumper bumper", "coil", "B-O", "A3J5-10", "J-26-1200", "used", "Bumper3", None,
		"Fired by switch 14. The manual's test list calls its position 8, MIDDLE THUMPER."),
	9: (13, "Unused momentary output 13", "coil", None, None, None, "unused", None, None, ""),
	10: (14, "Unused momentary output 14", "coil", None, None, None, "unused", None, None, ""),
	11: (9, "Right thumper bumper", "coil", "R-BLU", "A3J5-9", "J-26-1200", "used", "Bumper2", None,
		"Fired by switch 13. The manual's test list calls its position 9, RIGHT THUMPER."),
	12: (10, "Outhole kicker", "coil", "O-W", "A3J5-15", "JX-26-1200", "used", "Drain", "internal.trough",
		"Kicks the ball from the outhole to the shooter lane. The ROM fires it while switch 33 is closed after a credit starts a game and again after a drain."),
	13: (12, "Unused momentary output 12", "coil", None, None, None, "unused", None, None, ""),
	14: (11, "Unused momentary output 11", "coil", None, None, None, "unused", None, None, ""),
	15: (16, "Unused momentary output 16", "coil", None, None, None, "unused", None, None, ""),
	17: (17, "Unused continuous output 17", "relay", None, "J5 pin 7", None, "unused", None, None, ""),
	18: (19, "Coin lockout coil", "coil", "Y-W", "A3J2-8", "C-36-5300", "used", None, "cabinet.coin-door",
		"The ROM holds it energized from power-up (attract mode and game over); the manual says the coin lock-out coil is energized when the game is ready for play."),
	19: (15, "Flipper enable relay", "relay", "Y-W", "A3J3-5", None, "used", None, "cabinet.relay",
		"Raised by the ROM from a credit's game start until game over and dropped by a tilt; the lower flippers do nothing while it is down. The manual's solenoid list prints this position as ENABLE REPLAY, the schematic names the load wired to the position the flipper enable relay, and the schematic draws the relay's supply as 43 VDC through A2J3-8; the printed words disagree and the flipper behaviour is the ROM's."),
	20: (18, "Unused continuous output 18", "relay", None, "A3J2-15", None, "unused", None, None, ""),
}


# Public coil -> photo-register position. A slingshot coil is placed at the slot its arm works through.
COIL_POSITIONS = {
	1: "slingshot.right-arm", 2: "slingshot.left-arm", 3: "bank.upper-left", 4: "bank.right", 5: "bumper.left", 7: "bank.lower-left",
	8: "bumper.center", 11: "bumper.right", 12: "outhole",
}


def coil_output(address: int) -> dict:
	test, label, kind, wire, connection, part, availability, obj, role, notes = COILS[address]
	device_id = f"device.{slug(label)}"
	physical: dict = {"location": label}
	if part:
		physical["part_number"] = part
	text = f"Printed self-test number {test:02d}, which is also the driver transistor position Q{test}; the printed number is a test order and a driver position, not a public address, and the retained ROM pairs it with this public address."
	if availability == "unused":
		text += " The manual's solenoid list prints this position OPEN and the parts list names no coil for it, and the burn-in test fires it as part of its sweep of every driver."
		if address == 20:
			text += " The solenoid sheet labels the Q18 load BALL KICKER (R-W) on connector J2 pin 15, but the manual calls the position OPEN and the parts list has no ball-kicker coil."
		if address == 17:
			text += " The solenoid sheet draws the Q17 load as an unlabeled box on connector J5 pin 7."
	if notes:
		text += " " + notes
	physical["notes"] = text
	wiring = {
		"board": "Solenoid Driver / Voltage Regulator module SDU A3",
		"driver_transistor": f"Q{test}",
		"nominal_voltage_v": 43,
		"voltage_type": "dc",
	}
	if wire:
		wiring["drive_wire"] = wire
	if connection:
		wiring["drive_connection"] = connection
	if availability == "unused":
		sources = (S_MANUAL, S_SCHEMATIC, S_RUNTIME)
	else:
		sources = (S_MANUAL, S_SCHEMATIC, S_RUNTIME, S_SCRIPT) if address in (3, 4, 6, 7, 12, 19) else (S_MANUAL, S_SCHEMATIC, S_RUNTIME)
	item = {
		"id": device_id,
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.solenoid", address), ("manual.self-test", test)),
		"availability": availability,
		"physical": physical,
		"wiring": wiring,
		"provenance": prov("validated", *sources),
	}
	if role:
		item["roles"] = [role]
	if availability == "unused":
		item["spatial"] = not_applicable("unused", S_MANUAL, S_RUNTIME)
	elif obj is None:
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL)
	else:
		anchor = None if address in (1, 2) else obj
		item["spatial"] = located("validated", measured(f"{device_id}.effect", "effect", COIL_POSITIONS[address], S_MANUAL, obj=anchor))
	return item


def flipper_output(address: int, side: str) -> dict:
	flipper = "LeftFlipper" if side == "left" else "RightFlipper"
	wire, connection = ("G", "A3J1-8") if side == "left" else ("O", "A3J1-9")
	button_wire, button_connection = ("BLU", "A3J2-2") if side == "left" else ("R", "A3J2-1")
	return {
		"id": f"device.{side}-flipper",
		"label": f"{side.title()} lower flipper dual-winding coil",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.solenoid", address), ("manual.address", f"{side}-flipper")),
		"availability": "used",
		"physical": {
			"part_number": "J-25-475/34-4500",
			"location": f"{side.title()} flipper assembly",
			"notes": (
				f"The lower flippers are hard-wired dual-winding circuits (a J-25-475/34-4500 assembly each) gated by the flipper enable relay (public 19). PinMAME publishes the generic lower-{side} flipper callback at {address} "
				f"while the {side} button is held with the relay raised, and also sets {address - 1} (PinMAME's sL{'L' if side == 'left' else 'R'}FlipPow bit) in the same press; PinMAME fabricates both bits together for a cabinet-wired flipper, "
				f"only {address} is an addressable output in the controller profile, and which physical winding {address - 1} stands for is not settled by any source here."
			),
		},
		"wiring": {
			"board": "Hard-wired flipper circuit gated by output 19",
			"power_wire": "BLU-W",
			"power_connection": "A2J1-6",
			"drive_wire": wire,
			"drive_connection": connection,
			"control_wire": button_wire,
			"control_connection": button_connection,
			"nominal_voltage_v": 43,
			"voltage_type": "dc",
		},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_SCRIPT, S_CORE, S_RUNTIME),
		"spatial": located("validated", measured(f"device.{side}-flipper.effect", "effect", f"flipper.{side}", S_MANUAL, obj=flipper)),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# Printed chart rows: (description, wire, jack, pin, transistor number, marked MCR106-1)
CHART = [
	("AQUARIUS", "PUR", "J1", 17, 13, False), ("ARIES", "B-R", "J3", 19, 44, False),
	("BONUS 1K", "BLU-W", "J1", 23, 8, True), ("BONUS 2K", "R-G", "J1", 3, 35, True), ("BONUS 3K", "Y-BLU", "J3", 17, 49, True),
	("BONUS 4K", "W-BLU", "J3", 11, 54, True), ("BONUS 5K", "GREY-O", "J1", 14, 9, True), ("BONUS 6K", "PUR-W", "J1", 2, 34, True),
	("BONUS 7K", "R-B", "J3", 16, 48, True), ("BONUS 8K", "O", "J3", 9, 55, True), ("BONUS 9K", "GREY-Y", "J1", 15, 10, True),
	("BONUS 10K", "GREY-BLU", "J1", 10, 22, True), ("BONUS 11K", "W", "J3", 23, 37, True), ("BONUS 12K", "G", "J3", 3, 60, True),
	("BONUS 12,000", "PUR", "J2", 8, 23, True), ("BONUS 24,000", "GREY", "J2", 9, 40, True),
	("CANCER", "BLU-R", "J1", 1, 29, False), ("CAPRICORN", "G-R", "J3", 12, 50, False), ("GAME OVER", "O-G", "J2", 11, 33, True),
	("GEMINI", "BRN-B", "J1", 18, 14, True), ("HIGH SCORE TO DATE", "GREY-O", "J2", 22, 16, True), ("L. BANK", "G", "J2", 16, 5, True),
	("L. B 1", "BLU", "J2", 15, 19, False), ("L. B 3 STAR ROLL", "B", "J2", 2, 31, False), ("L. B 3 STAR ROLL-OVER", "B-G", "J3", 21, 42, True),
	("L OUT L", "BLU-W", "J2", 7, 43, False), ("L. R B 4 STAR ROLL-OVER", "GREY-B", "J3", 10, 56, True), ("L. SPINNER LITE", "B-Y", "J2", 5, 52, False),
	("L. 3 FROM TOP STAR ROLL-OVER", "BLU-O", "J1", 5, 27, False), ("LEO", "B", "J3", 26, 36, False), ("LIBRA", "GREY-G", "J1", 19, 12, False),
	("MATCH", "GREY-Y", "J2", 1, 45, False), ("PISCES", "G-B", "J1", 8, 28, False), ("R. BANK L", "G-O", "J2", 20, 18, False),
	("R. OUT L", "Y", "J2", 6, 30, False), ("R. SPINNER", "W", "J2", 23, 15, True), ("SAGITTARIUS", "R-Y", "J3", 25, 38, False),
	("SCORPIO", "GREY", "J1", 9, 27, False), ("SHOOT AGAIN", "GREY-R", "J1", 26, 3, True), ("SHOOT AGAIN", "GREY-R", "J2", 21, 3, True),
	("SPINNER & BANK 500", "B", "J1", 16, 11, False), ("SPINNER & BANK 1000", "Y-G", "J1", 7, 26, False),
	("SPINNER & BANK 1500", "O-W", "J3", 27, 32, False), ("SPINNER & BANK 2000", "R-W", "J3", 4, 59, False),
	("SPINNER & BANK 2500", "B-W", "J1", 28, 4, False), ("SPINNER & BANK 3000", "BRN-R", "J1", 6, 25, False),
	("SPINNER & BANK 3500", "W-BLU", "J1", 13, 20, False), ("SPINNER & BANK 4000", "Y-BLU", "J3", 2, 58, False),
	("STAR ROLL-OVER BOTTOM", "BRN-BLU", "J1", 24, 1, True), ("TAURUS", "W-B", "J3", 15, 51, False), ("TILT", "GREY-B", "J2", 10, 47, True),
	("VIRGO", "R-G", "J3", 1, 57, False), ("ZODIAC TARGET 1000", "PUR-B", "J1", 25, 2, True), ("ZODIAC TARGET 2000", "B-O", "J1", 11, 17, True),
	("ZODIAC TARGET 3000", "G-B", "J3", 20, 41, True), ("ZODIAC TARGET 4000", "R-BLU", "J3", 18, 46, False),
	("1 X", "GREY-G", "J2", 13, 7, False), ("2 X", "W-Y", "J2", 12, 21, False), ("3 X", "PUR-B", "J2", 4, 39, False), ("4 X", "B-W", "J2", 3, 53, False),
]

# The chart prints Q27 on the "L. 3 FROM TOP" row; the lamp-driver schematic draws J1 pin 5 at Q24.
CHART_TRANSISTOR_CORRECTION = {("L. 3 FROM TOP STAR ROLL-OVER", "J1", 5): 24}

# Public lamp -> transistor. Fifty-six of the sixty follow one decoder order. Two pairs are crossed
# against it: 24 and 25 (the ROM's vari-value sweep puts 3000, chart Q25, at public 24) and 42 and 58
# (the ROM scores 3,000 per target, chart Q41, with public 42 lit and 4,000, chart Q46, with 58).
PUBLIC_LAMP_Q = {
	1: 14, 2: 12, 3: 13, 4: 8, 5: 9, 6: 10, 7: 11, 8: 4, 9: 1, 10: 2, 11: 3, 12: 7, 13: 16, 14: 5, 15: 6,
	17: 29, 18: 27, 19: 28, 20: 35, 21: 34, 22: 22, 23: 26, 24: 25, 25: 24, 26: 17, 27: 23, 28: 21, 29: 15, 30: 18, 31: 19,
	33: 36, 34: 38, 35: 44, 36: 49, 37: 48, 38: 37, 39: 32, 40: 20, 41: 42, 42: 41, 43: 40, 44: 39, 45: 33, 46: 30, 47: 31,
	49: 57, 50: 50, 51: 51, 52: 54, 53: 55, 54: 60, 55: 59, 56: 58, 57: 56, 58: 46, 59: 52, 60: 53, 61: 47, 62: 43, 63: 45,
}

BACKBOX_LAMPS = {13: "High score to date", 45: "Game over", 61: "Tilt", 63: "Match"}
# Lamps 25 and 57 light one insert at each star roll-over: the table light at the right star.
SECOND_BULB = {25: "l250", 57: "l570"}
# The table draws two inserts of the right star as second lights of lamps 9 and 41. They are lamps 31 and 47.
# It also has the bonus star turned by half: its light for n thousand stands where the lamp for n + 6 thousand is.
BONUS_STAR = (4, 20, 36, 52, 5, 21, 37, 53, 6, 22, 38, 54)
LAMP_OBJECTS = {31: "l90", 47: "l410", **{public: f"l{BONUS_STAR[(index + 6) % 12]}" for index, public in enumerate(BONUS_STAR)}}
# Published identifiers stay with their lamp although a better label was found later.
LAMP_IDS = {
	9: "star-roll-over-bottom", 25: "left-3-from-top-star-roll-over", 31: "left-b-1-lamp", 41: "left-b-3-star-roll-over",
	47: "left-b-3-star-roll-lamp", 57: "left-right-b-4-star-roll-over",
}

LAMP_LABELS = {
	1: "Gemini", 2: "Libra", 3: "Aquarius", 4: "Bonus 1K", 5: "Bonus 5K", 6: "Bonus 9K", 7: "Spinner and bank 500", 8: "Spinner and bank 2500",
	9: "Left star lites right spinner, front", 10: "Zodiac target 1000", 11: "Shoot again", 12: "Bonus multiplier 1X", 13: "High score to date", 14: "Left bank lite",
	15: "Unused lamp-driver output Q6", 17: "Cancer", 18: "Scorpio", 19: "Pisces", 20: "Bonus 2K", 21: "Bonus 6K", 22: "Bonus 10K",
	23: "Spinner and bank 1000", 24: "Spinner and bank 3000", 25: "Stars spot zodiac target, front, both sides", 26: "Zodiac target 2000", 27: "Bonus 12,000",
	28: "Bonus multiplier 2X", 29: "Right spinner lite", 30: "Right bank lite", 31: "Right star lites left spinner, front", 33: "Leo", 34: "Sagittarius", 35: "Aries",
	36: "Bonus 3K", 37: "Bonus 7K", 38: "Bonus 11K", 39: "Spinner and bank 1500", 40: "Spinner and bank 3500", 41: "Left star lites right spinner, rear",
	42: "Zodiac target 3000", 43: "Bonus 24,000", 44: "Bonus multiplier 3X", 45: "Game over", 46: "Right outlane lite", 47: "Right star lites left spinner, rear",
	49: "Virgo", 50: "Capricorn", 51: "Taurus", 52: "Bonus 4K", 53: "Bonus 8K", 54: "Bonus 12K", 55: "Spinner and bank 2000", 56: "Spinner and bank 4000",
	57: "Stars spot zodiac target, rear, both sides", 58: "Zodiac target 4000", 59: "Left spinner lite", 60: "Bonus multiplier 4X", 61: "Tilt", 62: "Left outlane lite", 63: "Match",
}
LAMP_WHERE = {
	"sign": "playfield insert beside the {name} constellation art",
	"bonus": "bonus star insert at the centre of the playfield",
	"spinner": "spinner and bank value chart in the red banner left of centre",
	"zodiac": "zodiac target value column at the upper centre, beside the raven art",
	"multiplier": "bonus multiplier column in the lower centre",
	"star": "insert beside {star}",
}


# The page-4 lamp-driver diagram marks MCR106-1 positions with a triangle and the chart marks them with an
# asterisk; they disagree on these two rows (Q14 and Q24, as read on the J1 block). The structured driver type follows the chart where the row is
# unambiguous and is omitted where the corrected row is the only reading.
TRIANGLE_NOTES = {
	1: "The chart marks Q14 with an asterisk (MCR106-1); the page-4 lamp-driver diagram draws no triangle at pin J1-18. The chart's type is recorded.",
	25: "The transistor type is not recorded: the chart row prints no asterisk (2N5060) under its misprinted Q27, while the page-4 diagram draws Q24 with a triangle (MCR106-1) and labels it MCR106-1.",
}

LAMP_SPECIAL_WHERE = {
	14: "insert on the lower-left drop bank marked CENTER TARGET SCORES EXTRA BALL WHEN LIT",
	29: "insert beside the right spinner",
	30: "insert on the right drop bank marked ALL TARGETS DOWN SCORES SPECIAL WHEN LIT",
	46: "right outlane insert",
	59: "insert beside the left spinner",
	62: "left outlane insert",
}


STAR_LAMPS = {
	9: "the left star roll-over button, printed LITE RIGHT SPINNER, front one of two",
	25: "each star roll-over button, printed SPOT ZODIAC TARGET, front one of two",
	31: "the right star roll-over button, printed LITE LEFT SPINNER, front one of two",
	41: "the left star roll-over button, printed LITE RIGHT SPINNER, rear one of two",
	47: "the right star roll-over button, printed LITE LEFT SPINNER, rear one of two",
	57: "each star roll-over button, printed SPOT ZODIAC TARGET, rear one of two",
}


def lamp_kind(public: int) -> str:
	if public in (1, 2, 3, 17, 18, 19, 33, 34, 35, 49, 50, 51):
		return "sign"
	if public in (4, 5, 6, 20, 21, 22, 27, 36, 37, 38, 43, 52, 53, 54):
		return "bonus"
	if public in (7, 8, 23, 24, 39, 40, 55, 56):
		return "spinner"
	if public in (10, 26, 42, 58):
		return "zodiac"
	if public in (12, 28, 44, 60):
		return "multiplier"
	if public in STAR_LAMPS:
		return "star"
	return ""


def chart_rows(public: int) -> list[tuple[str, str, int, int, bool]]:
	q = PUBLIC_LAMP_Q[public]
	rows = []
	for description, wire, jack, pin, printed, mcr in CHART:
		real = CHART_TRANSISTOR_CORRECTION.get((description, jack, pin), printed)
		if real == q:
			rows.append((wire, jack, pin, printed, mcr))
	return rows


SIGN_NAMES = {1: "Gemini", 2: "Libra", 3: "Aquarius", 17: "Cancer", 18: "Scorpio", 19: "Pisces", 33: "Leo", 34: "Sagittarius", 35: "Aries", 49: "Virgo", 50: "Capricorn", 51: "Taurus"}
RUNTIME_LAMPS = set(SIGN_NAMES) | {7, 23, 39, 55, 8, 24, 40, 56, 11, 13, 45, 61, 63, 9, 25, 41, 57, 31, 47}
LAMP_PROBE_LAMPS = {10, 26, 42, 58, 9, 25, 31, 41, 47, 57, 29, 59}
STAR_NOTES = {
	9: "The chart names this row STAR ROLL-OVER BOTTOM: the first insert from the front.",
	25: "The chart names this row L. 3 FROM TOP STAR ROLL-OVER: the third insert from the rear. One pin feeds one bulb at each star.",
	31: "The chart names this row L. B 1: the first insert from the front. The retained table has no lamp 31 and lights this insert with lamp 9.",
	41: "The chart names this row L. B 3 STAR ROLL-OVER: the third insert from the front.",
	47: "The chart names this row L. B 3 STAR ROLL: the third insert from the front. The retained table has no lamp 47 and lights this insert with lamp 41.",
	57: "The chart names this row L. R B 4 STAR ROLL-OVER: the fourth insert from the front, left and right. One pin feeds one bulb at each star.",
}
STAR_RULE = (
	"Four inserts stand beside each star. They chase 57, 41 with 47, 25, 9 with 31 and back, from the rear to the front. A star rolled over while 41 with 47 or 9 with 31 is lit lights the spinner printed on its insert, and the ROM flashes that insert alone: "
	"41 for the left star, 47 or 31 for the right one. While 25 or 57 is lit, the star spots the next zodiac target."
)
BONUS_NOTE = (
	"The twelve bonus lamps run clockwise from 1K at the front of the star to 7K at the rear. The inserts carry no numbers. Two builders wrote the chart's connector pins at them in that order. "
	"On a machine with its factory harness, the wire colours read at the twelve sockets fit that order best: eight base colours match the chart, against three for the next best of the 24 possible arrangements. "
	"The retained table has the star turned by half, with 1K at the rear, so its light for this lamp stands at the opposite insert. One wire matches there."
)

def lamp_output(public: int) -> dict:
	label = LAMP_LABELS[public]
	q = PUBLIC_LAMP_Q[public]
	device_id = f"lamp.{LAMP_IDS.get(public, slug(label))}"
	rows = chart_rows(public)
	aliases_ = aliases(("pinmame.lamp", public), ("manual.address", f"Q{q}"))
	if public == 15:
		return {
			"id": device_id,
			"label": label,
			"kind": "lamp",
			"binding": {"group": "pinmame.output.lamp", "device": public},
			"aliases": aliases_,
			"availability": "unused",
			"physical": {"location": "none", "notes": "The lamp-driver chart prints sixty rows and no row for Q6, the lamp-driver schematic draws J2 pin 14 at Q6 with nothing named, the retained table binds no light to public 15, and the retained ROM drives it only while its lamp test sweeps every output."},
			"wiring": {"board": "Lamp Driver module LDA-100 (parts list B-431)", "driver_transistor": "Q6", "drive_connection": "LDA J2-14"},
			"provenance": prov("validated", S_SCHEMATIC, S_SCRIPT, S_RUNTIME),
			"spatial": not_applicable("unused", S_SCHEMATIC, S_RUNTIME),
		}
	wire, jack, pin, printed, mcr = rows[0]
	connections = [f"LDA {j}-{p}" for _, j, p, _, _ in rows]
	scr = "MCR106-1" if mcr else "2N5060"
	notes = [f"Chart row {', '.join(repr(d) for d, w, j, p, t, m in CHART if (CHART_TRANSISTOR_CORRECTION.get((d, j, p), t)) == q)} on transistor Q{q}{'' if public == 25 else f' ({scr})'}, connector {', '.join(connections)}, wire {wire}."]
	kind = lamp_kind(public)
	physical: dict = {"location": ""}
	if public in BACKBOX_LAMPS:
		physical["location"] = "backglass"
		notes.append("Backglass lamp: the retained table drives a backglass reel from it and no playfield insert, and the manual calls it a feature lite of the back box.")
	elif public == 11:
		physical["location"] = "playfield insert and backglass"
		notes.append("One SCR reaches two connector pins (the chart lists J1-26 and J2-21 on Q3), one bulb each: J2-21 is the playfield insert on both builders' maps, which leaves J1-26 for the backglass. The table also reads this lamp for a backglass Shoot Again reel. Only the playfield bulb carries a placement, so no quantity is stated.")
	else:
		where = LAMP_WHERE[kind] if kind else LAMP_SPECIAL_WHERE[public]
		physical["location"] = where.format(name=SIGN_NAMES.get(public, ""), star=STAR_LAMPS.get(public, ""))
		physical["quantity"] = 2 if public in SECOND_BULB else 1
		if public in STAR_LAMPS:
			notes.append(f"{STAR_NOTES[public]} {STAR_RULE}")
		if public in BONUS_STAR:
			notes.append(BONUS_NOTE)
	if public in (42, 58):
		notes.append(f"With this lamp lit the ROM scores {'3,000' if public == 42 else '4,000'} per zodiac target, which names the chart row. The four value lamps step 10, 26, 42, 58, one each time the zodiac is completed. The pattern of the neighbouring addresses would give public 42 Q46 and public 58 Q41; this pair is crossed like 24 and 25.")
	if public == 24:
		notes.append("The printed chart gives the 3000 row Q25 and connector pin J1-6. The retained ROM sweeps the eight spinner and bank value lamps 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000 as public 7, 23, 39, 55, 8, 24, 40, 56, so public 24 is the 3000 lamp; this makes public 24 reach Q25 and public 25 reach Q24, the opposite pairing to the board order.")
	if public == 25:
		notes.append("The printed chart gives this row Q27, the transistor it also gives SCORPIO; the lamp-driver schematic draws connector pin J1-5 at Q24 and the pin below it, J1-6, at Q25. The row is read as Q24, which the ROM sweep agrees with, since public 25 is not one of the eight value lamps and blinks with the lane arrows.")
	if public in SIGN_NAMES:
		switch_no = [n for n, p in ZODIAC_LAMP.items() if p == public][0]
		notes.append(f"Closing switch {switch_no} in play lights this lamp in the retained gameplay run.")
	if public in TRIANGLE_NOTES:
		notes.append(TRIANGLE_NOTES[public])
	if public == 46:
		notes.append("The chart's second copy on schematic PDF page 4 prints the pin of this row as a bold glyph that reads 5, where the copy on page 2 prints 6; the lamp-driver schematic on page 4 draws pin 6 at Q30, so pin 6 is recorded (a wiring-detail disagreement between two copies of one table).")
	physical["notes"] = " ".join(notes)
	wiring = {
		"board": "Lamp Driver module LDA-100 (parts list B-431)",
		"driver_transistor": f"Q{q}" if public == 25 else f"Q{q} ({scr})",
		"drive_wire": wire,
		"drive_connection": ", ".join(connections),
	}
	sources = [S_SCHEMATIC, S_SCRIPT, S_TABLE]
	if public in RUNTIME_LAMPS:
		sources.append(S_RUNTIME)
	if public in LAMP_PROBE_LAMPS:
		sources.append(S_LAMP_PROBE)
	if public not in BACKBOX_LAMPS:
		sources.append(S_LAMP_KEY)
		sources.append(S_LAMP_TEMPLATE)
	if public in BONUS_STAR:
		sources.append(S_FACTORY_HARNESS)
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases_,
		"availability": "used",
		"physical": physical,
		"wiring": wiring,
	}
	if public in BACKBOX_LAMPS:
		item["roles"] = ["cabinet.backglass"]
		item["provenance"] = prov("validated", S_SCHEMATIC, S_SCRIPT, S_RUNTIME, S_MANUAL)
		item["spatial"] = not_applicable("cabinet_or_service", S_SCRIPT, S_MANUAL)
		return item
	item["provenance"] = prov("validated", *sources)
	keys = (f"lamp.{public}-left", f"lamp.{public}-right") if public in SECOND_BULB else (f"lamp.{public}",)
	objects = (f"l{public}", SECOND_BULB.get(public)) if public in SECOND_BULB else (LAMP_OBJECTS.get(public, f"l{public}"),)
	item["spatial"] = located("validated", *(
		measured(f"{device_id}.emitter-{index}", "emitter", key, S_LAMP_KEY, S_SCHEMATIC, *((S_FACTORY_HARNESS,) if public in BONUS_STAR else ()), obj=obj) for index, (key, obj) in enumerate(zip(keys, objects), start=1)
	))
	return item


# ----------------------------------------------------------------------------------------------
# General illumination
# ----------------------------------------------------------------------------------------------

GI_ALWAYS_ON = "No relay, driver or switch is drawn in the feed and PinMAME publishes no address for it: the string is lit whenever the game has power."
# physical address, id, label, role, location, bus wire and pin, return wire and pin, notes
GI_STRINGS = [
	(2, "gi.back-box-upper", "Upper back-box general illumination", "cabinet.backglass", "Back-box light panel, upper chain", ("R", "A2J3-11"), ("W", "A2J3-2"),
	 "One of two chains on the light panel. A harness maker's note says that red and white feed the upper general illumination. A rebuilt panel has 17 bulbs on this chain, with five separate sockets for the switched caption lamps."),
	(3, "gi.back-box-lower", "Lower back-box general illumination", "cabinet.backglass", "Back-box light panel, lower chain", ("O", "A2J3-10"), ("G", "A2J3-1"),
	 "The other chain on the light panel. A harness maker's note says that orange and green feed the lower general illumination. A rebuilt panel has 17 bulbs on this chain."),
	(4, "gi.coin-door", "Coin-door general illumination", "cabinet.coin-door", "Coin door", ("Y-B", "A2J2-1"), ("G-R", "A2J2-5"),
	 "The transformer sheet prints this feed in its cabinet connector table; no sheet of the set draws the load or gives its number of bulbs."),
]


def general_illumination() -> list[dict]:
	holes = [key for key in REGISTER["positions"] if key.startswith("gi.")]
	targets = [key for key in REGISTER["positions"] if key.startswith("target-slot.")]
	points = [measured(key, "emitter", key, S_SCHEMATIC) for key in sorted(holes)]
	points += [measured(f"gi.{key.removeprefix('target-slot.')}-target", "emitter", key, S_LAMP_KEY, S_REBUILD) for key in sorted(targets)]
	points += [measured(f"gi.{side}-bumper", "emitter", f"bumper.{side}", S_HARNESS_NOTES, obj=obj) for side, obj in (("center", "Bumper3"), ("left", "Bumper1"), ("right", "Bumper2"))]
	points += [measured(f"gi.{side}-star-roll-over", "emitter", f"rollover.{side}", S_LAMP_KEY, S_REBUILD, obj=obj) for side, obj in (("left", "sw37"), ("right", "sw36"))]
	if (len(holes), len(targets), len(points)) != (20, 5, 30):
		raise SystemExit("the playfield illumination census changed")
	lamp = lambda wire, back: {
		"board": "A2 rectifier", "power_wire": wire[0], "power_connection": wire[1], "return_wire": back[0], "return_connection": back[1],
		"nominal_voltage_v": 7.3, "voltage_type": "ac",
	}
	items = [{
		"id": "gi.playfield", "label": "Playfield general illumination", "kind": "gi", "binding": {"group": "physical.output.gi", "device": 1},
		"aliases": aliases(("manual.address", "GEN. ILLUM")), "availability": "used",
		"physical": {
			"quantity": len(points), "location": "Playfield",
			"notes": (
				f"{len(holes)} bulbs stand in drilled holes under the plastics. {len(targets)} sit on brackets behind the Libra, Scorpio, Aquarius, Aries and Taurus stand-up targets and shine through the triangular openings of the targets. "
				"One lights each star roll-over button from below and one is in the body of each thumper bumper. The lamp chart has no row for any of them. "
				f"The transformer sheet gives a 7.3 VAC winding behind F5 (20 A) where the playfield sheet prints 6 VAC. {GI_ALWAYS_ON}"
			),
		},
		"wiring": lamp(("W", "A2J1-8"), ("R", "A2J1-1")),
		"provenance": prov("validated", S_SCHEMATIC, S_LAMP_KEY, S_HARNESS_FRONT, S_HARNESS_REAR, S_REBUILD, S_ORIGINAL_REAR, S_ORIGINAL_FRONT, S_FACTORY_HARNESS, S_FACTORY_HARNESS_B, S_FACTORY_TOP, S_HARNESS_NOTES, S_PROFILE),
		"spatial": located("validated", *points),
	}]
	for address, device_id, label, role, location, bus, back, notes in GI_STRINGS:
		photos = (S_LIGHT_PANEL, S_LIGHT_PANEL_FRONT, S_HARNESS_NOTES) if role == "cabinet.backglass" else ()
		items.append({
			"id": device_id, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": address},
			"aliases": aliases(("manual.address", bus[1])), "availability": "used", "roles": [role],
			"physical": {"location": location, "notes": f"{notes} {GI_ALWAYS_ON}"},
			"wiring": lamp(bus, back),
			"provenance": prov("validated", S_SCHEMATIC, *photos, S_PROFILE),
			"spatial": not_applicable("cabinet_or_service", S_SCHEMATIC),
		})
	return items


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in sorted(COILS)]
	items.extend([flipper_output(46, "right"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in sorted(PUBLIC_LAMP_Q))
	items.extend(general_illumination())
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, sources
# ----------------------------------------------------------------------------------------------

def sid(number: int) -> str:
	return f"switch.{slug(SWITCHES[number][0])}"


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str, part: str | None = None) -> dict:
	item = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov("validated", *refs)}
	if part:
		item["assembly_part_number"] = part
	return item


def mechanisms() -> list[dict]:
	return [
		mechanism(
			"mechanism.outhole", "Outhole and manual shooter feed", "kicker", ["device.outhole-kicker"], [sid(33)],
			"Star Gazer is a one-ball game with no trough: the ball drains into the outhole between the flipper bays, closing switch 33, and the outhole kicker (public 12) kicks it to the shooter lane, where the player launches it with the plunger. "
			"The ROM scores the bonus when switch 33 closes, then kicks the ball; after a credit starts a game it kicks the ball waiting in the outhole at once, and the three drop banks are reset in the same step. "
			"The retained table models the outhole as a drain hole feeding a release kicker beside the shooter lane, kicked at about 57 degrees with force 10.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="JX-26-1200"),
		mechanism(
			"mechanism.lower-left-drop-bank", "Lower-left three-bank drop targets", "drop_target_bank", ["device.left-drop-bank-reset"], [sid(22), sid(23), sid(24)],
			"Three drop targets, bottom to top switches 22, 23 and 24, each held closed while its target is down. One shared reset coil (public 7) raises all three. Completing the bank advances the bonus multiplier (to 10x), and the middle target scores the extra ball when its lite is on. "
			"The retained ROM fires the reset after the bank is completed and at game start.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="B-27-2300"),
		mechanism(
			"mechanism.upper-left-drop-bank", "Upper-left three-bank drop targets", "drop_target_bank", ["device.upper-left-drop-bank-reset"], [sid(25), sid(26), sid(27)],
			"Three drop targets, left to right switches 25, 26 and 27, held closed while down, with one shared reset coil (public 3). Hitting one target stops the flashing value lite at its value and fixes the center spinner's value; hitting all three awards points. The manual calls this bank the left upper bank.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="B-27-2300"),
		mechanism(
			"mechanism.right-drop-bank", "Right three-bank drop targets", "drop_target_bank", ["device.right-drop-bank-reset"], [sid(28), sid(29), sid(30)],
			"Three drop targets, top to bottom switches 28, 29 and 30, held closed while down, with one shared reset coil (public 4). Completing the bank advances the bonus multiplier and, while the red special lite is lit, awards the special.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="B-27-2300"),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other", ["device.left-thumper-bumper", "device.right-thumper-bumper", "device.center-thumper-bumper"], [sid(12), sid(13), sid(14)],
			"Each bumper's skirt switch makes the ROM fire its own coil: switch 12 fires public 5, switch 13 public 11 and switch 14 public 8, each scoring 1,000. The pairing is the ROM's, observed with one closure at a time.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="J-26-1200"),
		mechanism(
			"mechanism.slingshots", "Left and right slingshots", "other", ["device.left-slingshot", "device.right-slingshot"], [sid(16), sid(15)],
			"Switch 16 makes the ROM fire public coil 2 (the left slingshot, printed test number 1) and switch 15 public coil 1 (the right, printed number 2); each scores 10 points. Each switch is a pair of leaf contacts, one behind each end of the rubber, with the arm between them. The reversed-looking numbering is the ROM's own and was confirmed by closing each switch alone.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="J-26-1200"),
		mechanism(
			"mechanism.spinners", "Three spinners", "other", [], [sid(4), sid(5), sid(9)],
			"The left spinner (switch 4), the right spinner (switch 5) and the center spinner (switch 9, at the upper-left lane mouth) each close their switch once per rotation and score 200, or 2,000 when lit; the center spinner scores the value the upper-left bank has locked in.",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.flippers", "Two lower dual-winding flippers", "other", ["device.left-flipper", "device.right-flipper", "device.flipper-enable-relay"],
			["switch.lower-left-flipper-button", "switch.lower-right-flipper-button", "switch.left-flipper-end-of-stroke", "switch.right-flipper-end-of-stroke"],
			"The flipper enable relay (public 19) gates both hard-wired 43 V flipper circuits: it is raised from a credit's game start until game over, dropped by a tilt and raised again when the next ball is served, and the lower buttons (82 right, 84 left) do nothing in attract mode. "
			"Each J-25-475/34-4500 assembly's normally closed end-of-stroke contact opens at the end of the stroke so only the hold winding stays energized.",
			S_MANUAL, S_SCHEMATIC, S_SCRIPT, S_RUNTIME, S_CORE, part="J-25-475/34-4500"),
	]


def relationships() -> list[dict]:
	items = [
		("rel.right-slingshot", "direct", sid(15), "device.right-slingshot", (S_MANUAL, S_RUNTIME)),
		("rel.left-slingshot", "direct", sid(16), "device.left-slingshot", (S_MANUAL, S_RUNTIME)),
		("rel.left-thumper-bumper", "direct", sid(12), "device.left-thumper-bumper", (S_MANUAL, S_RUNTIME)),
		("rel.right-thumper-bumper", "direct", sid(13), "device.right-thumper-bumper", (S_MANUAL, S_RUNTIME)),
		("rel.center-thumper-bumper", "direct", sid(14), "device.center-thumper-bumper", (S_MANUAL, S_RUNTIME)),
		("rel.outhole", "pulse", sid(33), "device.outhole-kicker", (S_MANUAL, S_RUNTIME)),
		("rel.left-flipper", "relay_gated", "switch.lower-left-flipper-button", "device.left-flipper", (S_MANUAL, S_SCHEMATIC, S_RUNTIME)),
		("rel.right-flipper", "relay_gated", "switch.lower-right-flipper-button", "device.right-flipper", (S_MANUAL, S_SCHEMATIC, S_RUNTIME)),
	]
	return [{"id": rid, "kind": kind, "source": source, "destination": destination, "provenance": prov("validated", *refs)} for rid, kind, source, destination, refs in items]


def displays() -> list[dict]:
	refs = (S_CORE, S_MANUAL, S_RUNTIME)
	items = []
	for number, start in enumerate((1, 9, 17, 25), start=1):
		items.append({
			"id": f"display.player-{number}-score", "label": f"Player {number} score, seven digits", "kind": "segment",
			"controller_index": number - 1, "segment_start": start, "width": 7,
			"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
		})
	items.append({
		"id": "display.credits", "label": "Credits, two digits", "kind": "segment", "controller_index": 4, "segment_start": 35, "width": 2,
		"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})
	items.append({
		"id": "display.ball-in-play-match", "label": "Ball in play and match, two digits", "kind": "segment", "controller_index": 5, "segment_start": 38, "width": 2,
		"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})
	return items


def drivers() -> list[dict]:
	return [
		{"id": "stargzr", "description": "Star Gazer", "year": "1980", "manufacturer": "Stern", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The 1980 production ROM set (U1, U2, U5 and U6 from the manual's parts list) and the reference for this definition."},
		{"id": "stargzfp", "clone_of": "stargzr", "description": "Star Gazer (Free Play)", "year": "1980", "manufacturer": "Stern", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "Stern free-play ROMs for the same hardware: the same game data (GEN_STMPU200, seven-digit displays, the left-flipper configuration, ST300 sound) and, in the retained burn-in run, the same sixty lamp and nineteen solenoid addresses in the same test order."},
		{"id": "stargzrb", "clone_of": "stargzr", "description": "Star Gazer (modified rules rev. 9)", "year": "2006", "manufacturer": "Stern / Oliver", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A 2006 modified-rules ROM set (IPDB's Home ROM V9) for the same hardware: PinMAME declares the same game data as the production set and the retained burn-in run published the same sixty lamp and nineteen solenoid addresses in the same test order."},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		path = ROOT / EXCERPT_DIR / f"{item['name']}.md"
		entry = {
			"id": f"excerpt.star-gazer.{item['name']}",
			"locator": item["locator"],
			"path": f"{EXCERPT_DIR}/{item['name']}.md",
			"sha256": file_sha256(path),
			"method": "manual",
			"transcribed_by": "curator, read from the rendered page",
			"reviewed": True,
		}
		image = ROOT / EXCERPT_DIR / f"{item['name']}.webp"
		if item.get("image_derivation"):
			entry["image"] = f"{EXCERPT_DIR}/{item['name']}.webp"
			entry["image_sha256"] = file_sha256(image)
			entry["image_derivation"] = item["image_derivation"]
		entries.append(entry)
	return entries


PINSIDE = "https://pinside.com/pinball/forum/topic/"
PHOTO_ROOT = "external:pinmame-manuals/by-machine/stern.star-gazer.1980/photos/pinside"
HARNESS_TOPIC = "star-gazer-harnesses-back-box-and-play-field"
REBUILD_TOPIC = "my-stargazer-crazy-project"
# source id, file, SHA-256, size, topic page and post, author, fetched, what it shows
PHOTOS = [
	(S_HARNESS_FRONT, "pinside_forum_4372112_9cf4342f3770.jpg", "ec8b743de455f911e51a5f574d5db875f4add47357e108e9c0ce35656678eb5b", "2048x1536", f"{HARNESS_TOPIC}#post-4372112", "Mk1Mod0", "2026-12-24T20:29:08Z",
	 "the front of a playfield from below with every flat and bracket lamp socket fitted and no wires"),
	(S_HARNESS_REAR, "pinside_forum_4372112_c17c496200f5.jpg", "ca14117b860dd9b9a9c9654c116f7ff16a218f085744af69680239b0520a4c40", "2048x1536", f"{HARNESS_TOPIC}#post-4372112", "Mk1Mod0", "2026-12-24T20:29:10Z",
	 "the rear of the same underside"),
	(S_ORIGINAL_REAR, "pinside_forum_336931_92a7ca5aa4e6.jpg", "a1ba1caa97dc0f5f75bbf03eec1f3756c66369906d7bce476b5bf6d20291d131", "1280x960", "stargazer-reborn#post-336931", "mnpinball", "2026-12-24T20:33:37Z",
	 "the rear of an original playfield from above, stripped, with its inserts and its old illumination bulbs still in the holes"),
	(S_ORIGINAL_FRONT, "pinside_forum_336931_c7620b9d1525.jpg", "4b01960f577fb443eeda74f181ca9674fe1a83dc2417c210a3067caff62a4346", "1280x960", "stargazer-reborn#post-336931", "mnpinball", "2026-12-24T20:33:39Z",
	 "the front of the same original playfield from above, stripped"),
	(S_REBUILD, "pinside_forum_2350257_56bb2306b79f.jpg", "7cf88d92431b04f865a0392acbb05ddfc5e0b9ac39fde88428df3a0a2dcfe72b", "1200x1600", f"{REBUILD_TOPIC}/page/3#post-2350257", "Redketchup", "2026-12-24T20:42:31Z",
	 "the complete underside of a rebuilt machine with lamp sockets, switches and their wires, no mechanisms yet"),
	(S_LAMP_KEY, "pinside_forum_4389812_ceec88887ac6.jpg", "a1ee1a6679495137606f72290d3d3867ac5cb187ec945efe191ece949e5d9c62", "768x1311", f"{HARNESS_TOPIC}/page/2#post-4389812", "Mk1Mod0", "2026-12-24T20:29:23Z",
	 "the harness maker's underside with the lamp-driver connector pin printed at every controlled socket and the general illumination wired in red and white"),
	(S_LAMP_TEMPLATE, "pinside_forum_1139067_4aa26c995217.jpg", "984f2e0f83132fb69a923e0b782a051b1352e6a6ffb0a0b9f1232469cbdbc378", "1200x1600", f"{REBUILD_TOPIC}#post-1139067", "Redketchup", "2026-12-24T20:42:28Z",
	 "a mirrored print of the playfield on which another builder wrote the lamp-driver connector pin of every insert"),
	(S_FACTORY_HARNESS, "pinside_forum_3501200_2153a07839af.jpg", "07dcac01e7560b6e71cd7550561b4606bcf867f36d83d5590293d1e6b5b79b9a", "1536x2048", "star-gazer-rising#post-3501200", "Fytr", "2026-12-24T20:29:55Z",
	 "the complete underside of a machine with its factory harness"),
	(S_FACTORY_HARNESS_B, "pinside_forum_4628658_de92b67d3aad.jpg", "6cd0d6d8c804d48e9a949f90706be438290d3816b160ee7bb73887adc166f84e", "2048x1536", "star-gazer-restoration-begins#post-4628658", "PACMAN", "2026-12-24T20:29:53Z",
	 "the underside of another machine with its factory harness"),
	(S_FACTORY_TOP, "pinside_forum_4615594_63637293cb0d.jpg", "1311c19ad44f325763af57a54a675a3de7b8426ee03b6474c89aa9d7c2b5a1e8", "1536x2048", "star-gazer-restoration-begins#post-4615594", "PACMAN", "2026-12-24T20:33:24Z",
	 "the same machine's worn original playfield from above with the plastics off and the slingshot bulbs in place"),
	(S_LIGHT_PANEL, "pinside_forum_1180771_3c121174ef24.jpg", "9c82877b01ec6ee303ea89ce0af636dcdcd1f3b0e0ee3073514aaaad8e21feea", "2048x1536", f"{REBUILD_TOPIC}/page/2#post-1180771", "Redketchup", "2026-12-24T20:42:47Z",
	 "the back of a rebuilt back-box light panel with two stapled illumination chains of 17 sockets each and five separate sockets"),
	(S_LIGHT_PANEL_FRONT, "pinside_forum_2496815_1e99e8636c33.jpg", "4c0f74402b58622fe048c525189be988cac9cae3e62f1b6e70af56dcdca32bbe", "1600x1200", f"{REBUILD_TOPIC}/page/5#post-2496815", "Redketchup", "2026-12-24T20:42:49Z",
	 "the front of the same panel in the back box with 34 bulbs and the five caption lamps"),
]
CAPTURES_SHA256 = "57a4eadbc3dd02abf3e48101f2980a6d719c374e3e4c447fc3c6e0244eff185c"


def photo_sources() -> list[dict]:
	files = {Path(page["path"]).name: page["image"]["sha256"] for page in PHOTO_SEED["pages"].values() if page.get("frame") != "table"}
	by_name = {name: digest for _, name, digest, *_ in PHOTOS}
	if any(by_name.get(name) != digest for name, digest in files.items()):
		raise SystemExit("the photo register and the source records name different files")
	items = [{
		"id": source_id, "kind": "human_review", "uri": f"{PINSIDE}{post}", "sha256": digest, "original_filename": name, "acquired_at": fetched,
		"locator": f"Pinside forum photo of {size}: {shows}. Retained as {PHOTO_ROOT}/{name}.",
		"license": "NOASSERTION", "attribution": f"Pinside user {author}", "rights": "Rights not asserted; retained locally for curation and not redistributed",
		**({"excerpts": excerpt_entries(source_id)} if excerpt_entries(source_id) else {}),
	} for source_id, name, digest, size, post, author, fetched, shows in PHOTOS]
	items.append({
		"id": S_HARNESS_NOTES, "kind": "human_review", "uri": f"{PINSIDE}{HARNESS_TOPIC}", "sha256": CAPTURES_SHA256, "original_filename": "captures.json", "acquired_at": "2026-12-24T20:29:55Z",
		"locator": f"Posts 4327221, 4372112, 4389812, 4393783 and 4444925 of a maker of replacement harnesses who wired a bare Star Gazer playfield and back box and tested both. The text is retained in {PHOTO_ROOT}/captures.json.",
		"license": "NOASSERTION", "attribution": "Pinside user Mk1Mod0", "rights": "Rights not asserted; retained locally for curation and not redistributed", "excerpts": excerpt_entries(S_HARNESS_NOTES),
	})
	return items


def sources() -> list[dict]:
	summary_sha = file_sha256(ROOT / RUNTIME_SUMMARY)
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
		 "locator": "PinmameGetGames entries stargzr, stargzfp (clone of stargzr) and stargzrb (clone of stargzr)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
		 "locator": "src/wpc/stgames.c lines 7-16 (dispst6 and dispst7 layouts) and 887-917 (stargzr, stargzfp and stargzrb: GEN_STMPU200, dispst7, FLIP_SW(FLIP_L), SNDBRD_ST300; ST200_ROMSTART8888 ROM sets); src/wpc/by35.c (pia handlers, by35_lampStrobe, SWITCH_UPDATE cabinet port); src/wpc/by35.h",
		 "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/stern-mpu200.json", "revision": PINMAME_REVISION,
		 "locator": "Controller profile pinmame.stern-mpu200: public ranges for switches, the two direct flipper end-of-stroke identities, option switches, solenoids and lamps",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2346", "acquired_at": "2026-10-01T22:43:41Z",
		 "sha256": "cdb1cb74b36841a16f09c26ed34ae4baaa34b94b20291c71ff3d3ea2aa1a51be",
		 "locator": "IPDB machine id 2346: Star Gazer, Stern Electronics, Incorporated, Chicago, August 1980, model number 127, MPU Stern M-200, four players, 869 units, design by Brian Poklacki, art by Gerry Simkus; notable features line 'Flippers (2), Pop bumpers (3), Slingshots (2), 3-bank drop targets (3), Spinning targets (3), Stand-up targets (12, one for each Zodiac sign)'. The manual's own parts list heads its table 'STAR GAZER #127', matching the model number, and every count matches the enumerated devices. IPDB answers plain HTTP with 403; the retained page is the Internet Archive capture https://web.archive.org/web/20250119091028id_/https://www.ipdb.org/machine.cgi?id=2346 and lists the manual and schematic files this definition cites, a game-ROM zip and a home ROM V9.",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is the page only, kept locally for curation"},
		{"id": S_MANUAL, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/stern.star-gazer.1980/ipdb/Stern_1980_Star_Gazer_Manual.pdf",
		 "sha256": "0cd28e0b807c9674727a1888c90d0c95697939c4db95a98cdace3a6738ccf8f8", "original_filename": "Stern_1980_Star_Gazer_Manual.pdf",
		 "source_id": "ipdb-2346", "acquired_at": "2026-10-01T22:43:41Z", "rights": "Copyright Stern Electronics, Inc.; retained locally for curation and not redistributed",
		 "locator": "23-page scan of the Stern Star Gazer #127 game manual, image-only (no text layer; read from renders). PDF page 5-6: general operation and self test; pages 8-10: feature operation and scoring; page 11: MPU option-switch assignment; pages 12-15: option-switch prose; page 16: parts list; page 18: switch identification; page 19: switch locations; page 20: solenoid identification; page 21: solenoid locations; page 22: MPU-200 jumpers and flipper wiring.",
		 "license": "NOASSERTION", "attribution": "Stern Electronics, Inc.; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		{"id": S_SCHEMATIC, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/stern.star-gazer.1980/ipdb/Stern_1980_Star_Gazer_Schematic_Diagrams_paginated.pdf",
		 "sha256": "d99a94939a23cf00455eb19eb33f0019e62de1db0b6324c0082d0926c330109b", "original_filename": "Stern_1980_Star_Gazer_Schematic_Diagrams_paginated.pdf",
		 "source_id": "ipdb-2346", "acquired_at": "2026-10-01T22:43:41Z", "rights": "Copyright Stern Electronics, Inc.; retained locally for curation and not redistributed",
		 "locator": "Four 2960 x 2000 scans. PDF page 1: transformer schematic 12B-16B-6A; page 2: playfield sheet with the switch matrix, coil block, general illumination lamp and the LDA lamp chart; page 3: solenoid driver / voltage regulator schematic; page 4: lamp driver schematic 2B-4315-127 sheet 1 of 3 with a second copy of the lamp chart.",
		 "license": "NOASSERTION", "attribution": "Stern Electronics, Inc.; hosted by IPDB", "excerpts": excerpt_entries(S_SCHEMATIC)},
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/stern/star-gazer-1980/library/stern.vbs",
		 "sha256": "b835ce5b0c11c6d268f58c92e534c1677e64cb47e103b33179b82c6c337be0e5",
		 "locator": "stern.vbs (header 'Last Updated in VBS v3.61') and core.vbs (SHA-256 a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69), the VPinMAME libraries the table loads: cabinet-switch constants and key handlers.",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/Star%20Gazer%20%28Stern%201980%29%20v2.0.0.vbs",
		 "revision": SCRIPT_REVISION, "sha256": "6227ec5440f373b2413d3c2349fbf58c64a612ee9a287d20e5bac09206a2b829", "known_working": True,
		 "locator": "Star Gazer (Stern 1980) v2.0.0.vbs: cGameName stargzr, SolCallback and flipper callbacks, switch and lamp bindings, backglass lamp reads. The embedded script of the retained table equals this file except for whitespace.",
		 "license": "NOASSERTION", "attribution": "UnclePaulie, VPW contributors and vpxtable_scripts contributors", "excerpts": excerpt_entries(S_SCRIPT)},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/stern/star-gazer-1980/source/Star Gazer (Stern 1980) v2.0.0.vpx",
		 "sha256": "b15a49d6902164ae27b946b2f67d1c5682f92bd382288f2c94e2641045128085", "original_filename": "Star Gazer (Stern 1980) v2.0.0.vpx", "known_working": True,
		 "acquired_at": "2026-10-01T22:46:00Z",
		 "locator": f"vpxtool git:v0.33.3 extraction, canonical manifest 0d5764e06bd013668c6d43ed552125533be59396e2915b812755de4c2bcb43ec; playfield bounds left=0 top=0 right={BOUNDS['right']} bottom={BOUNDS['bottom']}, so normalized coordinates are x/{BOUNDS['right']} and y/{BOUNDS['bottom']}. Lamp positions are the centers of the Light objects whose TimerInterval is the public lamp number; switch positions are the objects the script binds (see the geometry excerpt).",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "UnclePaulie, VPW contributors", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": "internal:tools/seeds/stern/star-gazer-1980-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH),
		 "locator": "2026-10-02 factory location-drawing callout check of the manual's switch drawing (PDF 19, printed 18) and solenoid drawing (PDF 21, printed 20): every callout transcribed independently on gridded tiles of the retained renders, one verifier correction recorded with its reason, per-page control and callout fits; a table placement whose own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads and overlays are retained under review-artifacts with a pinned manifest.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors", "rights": "NOASSERTION"},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": summary_sha,
		 "locator": "Pinned LibPinMAME harness runs of stargzr, stargzfp and stargzrb from empty NVRAM: the burn-in test, the solenoid test paired with its displayed numbers, the switch test over all forty matrix addresses, and gameplay probes of coils, zodiac lamps, flippers and tilt. Raw runs, scenarios and hashes are listed in the summary.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_LAMP_PROBE, "kind": "runtime_scenario", "uri": f"internal:{LAMP_PROBE_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / LAMP_PROBE_SUMMARY),
		 "locator": "Two more pinned LibPinMAME runs of stargzr from empty NVRAM: four rounds of the twelve zodiac targets, whose scores name the lit target-value lamp, and repeated star roll-overs while the inserts beside them chase.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		*photo_sources(),
	]


def name_the_photographs(definition: dict, decisions: dict) -> None:
	"""Say what validates a placement whose callout lands beyond the limit."""
	photographs = {source_id for source_id, *_ in PHOTOS}
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			placements = (device.get("spatial") or {}).get("placements") or []
			for item in placements:
				if decisions["placements"].get(item["id"], {"agrees": True})["agrees"]:
					continue
				target = "this placement" if len(placements) == 1 else f"placement {item['id']}"
				old = f", so {target} stays validated."
				if old not in device["physical"]["notes"] or not photographs & set(item["provenance"]["source_refs"]):
					raise SystemExit(f"{item['id']}: neither the drawing nor a photograph validates it")
				device["physical"]["notes"] = device["physical"]["notes"].replace(old, f"; the drawing therefore does not confirm {target}, which the photographs validate.")


def unvalidated_placements(definition: dict) -> list[str]:
	return sorted(
		item["id"] for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", []) if item["provenance"]["status"] != "validated"
	)


def build_definition() -> dict:
	definition = _build_definition()
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.apply_to_definition(definition, seed, S_CALLOUTS)
	name_the_photographs(definition, decisions)
	unvalidated = unvalidated_placements(definition)
	if unvalidated:
		raise SystemExit(f"neither the photographs nor the factory drawing validate {unvalidated}")
	return definition


def _build_definition() -> dict:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Star Gazer", "manufacturer": "Stern", "year": 1980, "kind": "physical_pinball",
			"ipdb_id": 2346, "opdb_id": "GrZY2-ML0Rb",
			"playfield": {"width": BOUNDS["right"], "height": BOUNDS["bottom"], "units": "vpx", "provenance": prov("validated", S_TABLE)},
		},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
				"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "display_inventory": "validated",
				"spatial_placement": "validated",
			},
		},
		"controller": {"platform": "pinmame.stern-mpu200", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": "knowledge/stern/star-gazer-1980.md", "status": "complete"},
		"conflicts": [],
	}


def build_report(definition: dict) -> tuple[dict, str]:
	"""The machine-specific spatial audit: what is placed, how, and what checks it."""
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition))
	by_status: dict[str, int] = {}
	excluded: dict[str, int] = {}
	unplaced = []
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			spatial = device.get("spatial")
			if spatial is None:
				if device.get("availability") == "used":
					unplaced.append(device["id"])
				continue
			if spatial["status"] == "not_applicable":
				excluded[spatial["reason"]] = excluded.get(spatial["reason"], 0) + 1
				continue
			for item in spatial["placements"]:
				by_status[item["provenance"]["status"]] = by_status.get(item["provenance"]["status"], 0) + 1
	positions = REGISTER["positions"]
	reached = {key: item["extrapolation"] for key, item in positions.items() if "extrapolation" in item}
	largest = max(check["offset"] for item in positions.values() for check in item["checks"])
	beyond = {key: item for key, item in decisions["placements"].items() if not item["agrees"]}
	report = {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": f"A table object is x = raw_x / {BOUNDS['right']}, y = raw_y / {BOUNDS['bottom']} (playfield left=0 top=0), rounded to six places by extract_spatial_candidates; objects frozen in tools/seeds/stern/star-gazer-1980-spatial.json. A position measured on the table's playfield scan or on a photograph is rounded to three places.",
		"source_hashes": {
			"vpx_table_sha256": SEED["table_sha256"],
			"extraction_manifest_sha256": "0d5764e06bd013668c6d43ed552125533be59396e2915b812755de4c2bcb43ec",
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH),
			"callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH),
			"manual_sha256": "0cd28e0b807c9674727a1888c90d0c95697939c4db95a98cdace3a6738ccf8f8",
			"schematic_sha256": "d99a94939a23cf00455eb19eb33f0019e62de1db0b6324c0082d0926c330109b",
		},
		"placement_status_counts": dict(sorted(by_status.items())),
		"not_applicable_counts": dict(sorted(excluded.items())),
		"photo_register": {
			"rule": (
				"The table's playfield picture is a flat scan of a bare board with its inserts, slots and holes cut out, drawn edge to edge, so its pixels are table coordinates. Each photograph is fitted to it with a homography. "
				f"No check may miss by more than {PHOTO_SEED['limit']}, and a fit leaves out every control within {playfield_register.HOLD_OUT} of the position it checks. Controls must surround a position where it is measured and in one photograph that checks it, or two photographs of different boards must agree on it outside their controls."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"],
			"sources": PAGE_SOURCES, "pages": REGISTER["pages"], "positions": positions, "open_holes": REGISTER["open_holes"], "largest_offset": largest,
		},
		"callout_check": {
			"pages": {key: {"locator": seed["pages"][key]["locator"], "image_sha256": seed["pages"][key]["image"]["sha256"]} for key in sorted(seed["pages"])},
			"checked": len(decisions["placements"]),
			"validated": len(decisions["placements"]) - len(beyond),
			"limit": decisions["limit"],
			"beyond_limit": {key: {"control_offset": item["control_offset"], "callout_offset": item["callout_offset"], "decided_by": "the photo register"} for key, item in sorted(beyond.items())},
			"excluded": seed["excluded_checks"],
		},
		"projection_disclosures": [
			{"devices": ["device.upper-left-drop-bank-reset", "device.right-drop-bank-reset", "device.left-drop-bank-reset"], "class": "hidden assembly projected onto the bank's middle drop target (sw26, sw29, sw23)"},
			{"devices": ["device.left-slingshot", "device.right-slingshot"], "class": "hidden coil placed at the slot its arm works through"},
			{"devices": ["switch.left-slingshot", "switch.right-slingshot"], "class": "two parallel contacts on one address, one placement per contact at the hole its blade comes through"},
			{"devices": ["switch.outhole", "device.outhole-kicker"], "class": "placed on the table's Drain kicker, the outhole slot, not on the BallRelease kicker the script binds switch 33 to"},
			{"devices": ["switch.left-flipper-end-of-stroke", "switch.right-flipper-end-of-stroke"], "class": "contact of the flipper assembly, placed at the flipper pivot"},
			{"devices": ["lamp.shoot-again"], "class": "one SCR drives a playfield insert and a backglass lamp; only the playfield bulb is placed"},
			{"devices": ["lamp.left-3-from-top-star-roll-over", "lamp.left-right-b-4-star-roll-over"], "class": "one lamp number lights a bulb at each star roll-over; both are placements"},
			{"devices": ["gi.playfield"], "class": "bulbs in the bumper bodies are placed at the bumper centres, bulbs behind stand-up targets at the target openings they shine through"},
		],
		"unplaced_physical_devices": unplaced,
		"unvalidated_placements": unvalidated_placements(definition),
		"open_conflicts": [],
		"promotion_decision": "Promoted: photographs of three boards or the factory drawings validate every placement, no used playfield device is unplaced and no conflict is open.",
	}
	lines = [
		"# Star Gazer (Stern 1980) spatial audit",
		"",
		f"Coverage: **{definition['coverage']['status']}**.",
		"",
		f"Placements: {', '.join(f'{count} {status}' for status, count in sorted(by_status.items()))}. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records ({', '.join(f'{count} {reason}' for reason, count in sorted(excluded.items()))}).",
		"",
		"## Photographs",
		"",
		f"{report['photo_register']['rule']} [Method and reads](../../../{EXCERPT_DIR}/photo-register.md)",
		"",
		"| Page | Source | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | `{PAGE_SOURCES[key]}` | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()),
		"",
		f"The largest offset of any check is {largest}.",
		"",
		"These positions lie outside the controls of their photographs. Two different boards agree on each:",
		"",
		*(f"- `{key}`: the two photographs differ by {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})." for key, claim in sorted(reached.items())),
		"",
		"## Factory drawings",
		"",
		f"{report['callout_check']['validated']} of {report['callout_check']['checked']} checked placements lie within {decisions['limit']} of their own number on the manual's switch and solenoid drawings. The drawing puts these numbers farther away, and the photographs decide them: "
		+ ", ".join(f"`{key}`" for key in sorted(beyond)) + ".",
		"",
		"## General illumination",
		"",
		"| Playfield bulb | x | y |",
		"| --- | ---: | ---: |",
		*(f"| `{item['id']}` | {item['x']} | {item['y']} |" for device in definition["outputs"] if device["id"] == "gi.playfield" for item in device["spatial"]["placements"]),
		"",
		"Every lamp-sized drilled hole of the scan is used:",
		"",
		*(f"- ({hole['x']}, {hole['y']}): {'`' + hole['position'] + '`' if 'position' in hole else hole['part']}." for hole in REGISTER["open_holes"]),
		"",
		"## Projections",
		"",
		*(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['class']}." for item in report["projection_disclosures"]),
		"",
	]
	return report, chr(10).join(lines)


def build_knowledge() -> str:
	return KNOWLEDGE_SOURCE_PATH.read_text(encoding="utf-8")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=DEFINITION_PATH, help="definition path to check or write (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	args = parser.parse_args()
	built = build_definition()
	definition = canonical_bytes(built)
	note = build_knowledge().encode("utf-8")
	report, report_md = build_report(built)
	report_bytes = canonical_bytes(report)
	report_md_bytes = report_md.encode("utf-8")
	if PARTIAL_PATH.exists():
		print(f"stale partial artifact: {PARTIAL_PATH}", file=sys.stderr)
		return 1
	if args.check:
		drifted = False
		for path, want in ((args.definition, definition), (args.knowledge, note), (args.report_json, report_bytes), (args.report_md, report_md_bytes)):
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Star Gazer definition and knowledge note match the deterministic curator.")
		return 0
	for path, want in ((args.definition, definition), (args.knowledge, note), (args.report_json, report_bytes), (args.report_md, report_md_bytes)):
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(want)
		print(f"wrote {path.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Deterministic curator for Bally Frontier (1980).

Regenerates the Frontier definition, its knowledge note and its spatial report from the tables below
and the pinned seeds, so the artifacts reproduce byte for byte and drift is detected. ``--check``
refuses drift and never writes; ``--regenerate`` writes. ``--write-extraction-manifest`` and
``--verify-extraction`` write or verify the canonical manifest of the retained table extraction
under ``PINMAME_VPX_SOURCES_ROOT``. Generation never reads the external evidence roots;
``tests/test_frontier.py`` rechecks the seeds against them when they are present.

The tables are the curated result of the evidence in the priority the runbook sets out: the
retained ROM's own self tests and gameplay for the public-address translation and runtime
semantics, the IPDB manual and schematics for construction, wiring and the printed identification
numbers, photographs registered to the table's scan of a bare playfield for the lamp sockets, the
slingshot contacts, the outhole, the panel tilt and the general illumination, the known-working table
for runtime bindings and coordinates, and pinned PinMAME for emulator topology. Facts here that look
like tidy-ups and are not:

- the printed solenoid numbers are self-test numbers, not public addresses (the ROM pairs them);
- public lamp 43 is the playfield SAME PLAYER S.A. insert, not the backglass Shoot Again (public 11);
- the wiring sheet's names for the eight A5 J2 playfield lamps are stale; the lamp driver and
  plug-connector sheets and the ROM agree on the names used here;
- the table draws the lights of public lamps 12, 28, 44 and 60 on the opposite side of the machine;
- the lamp under the saucer rollover button belongs to the general illumination, not to the matrix.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402
import build_external_evidence_manifest as evidence_manifest  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

MACHINE_ID = "bally.frontier.1980"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / "frontier-1980.json"
AUTHOR_READY_DIR = ROOT / "machines" / "author-ready"
AUTHOR_READY_PATH = AUTHOR_READY_DIR / "bally" / "frontier-1980.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "frontier-1980.md"
REPORT_JSON_PATH = ROOT / "reports" / "spatial" / "bally" / "frontier-1980.json"
REPORT_MD_PATH = ROOT / "reports" / "spatial" / "bally" / "frontier-1980.md"
SPATIAL_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-spatial.json"
EXCERPT_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-excerpts.json"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-callouts.json"
PHOTO_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-photo-register.json"
OPTION_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-option-switches.json"
KNOWLEDGE_SOURCE_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-knowledge.md"
RUNTIME_SUMMARY = "evidence/runtime/by35/frontier-1980-harness.json"
EXCERPT_DIR = "evidence/excerpts/bally.frontier.1980"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PINMAME_COMMITTED_AT = "2026-10-25T20:16:49Z"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
SCRIPT_COMMITTED_AT = "2026-07-07T06:37:05Z"
SCRIPT_PATH = "Frontier (Bally 1980).vbs"
SCRIPT_SHA = "1016be1239e4fddb0791e77621f9988b4319afb49b3a06b057f939fd0b58484b"
EMBEDDED_SCRIPT_SHA = "bb0e1773227f75632558b8c42431e1b87d92cf5c38255d8df3179a1aa959b769"
MANUAL_SHA = "e45e64c4e5946fe30b7b9edf9deabb581ea283263e6c20adf8643f54148c8b26"
SCHEMATIC_SHA = "4f8e723eba888c5c17b2ebc8694bc47759097d459212949565d8ce9c5f8e2ce8"
IPDB_SHA = "86d78c714b215c35da6dd52cae4450c83ba00b91d705e712327e1b877f2482db"
LIBRARY_SHA = "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c"
CORE_VBS_SHA = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
DIRECTB2S_SHA = "570e36792ab44bb4e9baf1245e5f5be49036ea1595d72802fe83c79aff9cce17"

# Acquisition times: the committer date of a pinned revision, the retention time of a retained file,
# the completion of the last retained harness run.
MANUAL_ACQUIRED_AT = "2026-10-31T09:28:53Z"
SCHEMATIC_ACQUIRED_AT = "2026-10-31T09:28:55Z"
IPDB_ACQUIRED_AT = "2026-10-31T09:29:17Z"
TABLE_ACQUIRED_AT = "2026-10-31T09:33:20Z"
LIBRARY_ACQUIRED_AT = "2026-10-31T10:05:51Z"
RUNTIME_ACQUIRED_AT = "2026-10-31T10:34:14Z"

EXTRACTION_RELATIVE_PATH = Path("bally") / "frontier-1980" / "extracted-vpxtool"
EXTRACTION_FILE_COUNT = 1068
EXTRACTION_TOTAL_BYTES = 68276966
EXTRACTION_MANIFEST_SHA256 = "a463dacd3606d3ecc9920adb64223b9c2b9d2d5a79f76209a7571efbad7950ec"

S_CATALOG = "pinmame.catalog.46e1a01a0f73"
S_CORE = "pinmame.core.46e1a01a0f73"
S_PROFILE = "controller-profile.pinmame-by35"
S_IPDB = "ipdb.959"
S_MANUAL = "manual.bally.frontier.1980"
S_SCHEMATIC = "schematic.bally.frontier.1980"
S_LIBRARY = "vpinmame-library.bally-vbs"
S_SCRIPT = "vpx-script.frontier.2-0"
S_TABLE = "vpx-table.frontier.2-0"
S_RUNTIME = "runtime.frontier.harness"
S_OPTIONS = "rom-static.frontier.option-switches"
S_CALLOUTS = "drawing-callouts.frontier.2026-12-24"

SEED = json.loads(SPATIAL_SEED_PATH.read_text(encoding="utf-8"))
OBJECTS = SEED["objects"]
BOUNDS = SEED["bounds"]
LAMP_LIGHTS = SEED["lamp_lights"]
BULB_MESHES = SEED["bulb_meshes"]
# Every table object a photo-register position may be checked against, normalized.
POINTS = {name: (item["x"], item["y"]) for name, item in OBJECTS.items()} | {
	name: (round(item["raw_x"] / BOUNDS["right"], 6), round(item["raw_y"] / BOUNDS["bottom"], 6)) for name, item in LAMP_LIGHTS.items()
}
PHOTO_SEED = json.loads(PHOTO_SEED_PATH.read_text(encoding="utf-8"))
REGISTER = playfield_register.evaluate(PHOTO_SEED, POINTS)
# the figures of the one position accepted outside the controls of a photograph
TILT_CLAIM = REGISTER["positions"]["panel-tilt"].get("extrapolation")
# table object -> the photo-register position that checks it
CHECKED = {check["object"]: name for name, item in PHOTO_SEED["positions"].items() for check in item["checks"] if "object" in check}
# photo-register page -> source record
PHOTO_SOURCES = {page: f"photo.frontier.{page}" for page in PHOTO_SEED["pages"] if page != "playfield-scan"}
S_LIT = "photo.frontier.lit-lamps"
S_LIT_STAR = "photo.frontier.lit-star"
S_BACK_BOX = "photo.frontier.back-box"
S_ASSEMBLED = "photo.frontier.assembled"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def prov(status: str, *refs: str) -> dict:
	return {"status": status, "source_refs": list(refs)}


def aliases(*pairs: tuple[str, object]) -> list[dict]:
	return [{"namespace": namespace, "value": str(value)} for namespace, value in pairs]


def at(name: str) -> tuple[float, float]:
	item = OBJECTS[name]
	return item["x"], item["y"]


def placement(placement_id: str, role: str, point: tuple[float, float], status: str, *refs: str) -> dict:
	return {"id": placement_id, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": prov(status, *refs)}


def photo_refs(name: str) -> list[str]:
	"""The photographs that measure or check photo-register position ``name``."""
	seeded = PHOTO_SEED["positions"][name]
	pages = [seeded["page"], *(check["page"] for check in seeded["checks"] if "page" in check)]
	return [PHOTO_SOURCES[page] for page in pages if page in PHOTO_SOURCES]


def usable(item: dict) -> bool:
	"""Whether the photo register confirms a position: controls enclose it, or two boards' photographs carry it past them."""
	return item["enclosed"] or "extrapolation" in item


def measured(placement_id: str, role: str, name: str) -> dict:
	"""A placement from the photo register: validated only when the register confirms the position."""
	item = REGISTER["positions"][name]
	return placement(placement_id, role, (item["x"], item["y"]), "validated" if usable(item) else "observed", *photo_refs(name), S_TABLE)


def confirmed(placement_id: str, role: str, obj: str, *refs: str) -> dict:
	"""The point of table object ``obj``, which a photo-register position must check on a photograph that encloses it."""
	if obj not in CHECKED or not REGISTER["positions"][CHECKED[obj]]["enclosed"]:
		raise SystemExit(f"the photo register no longer checks {obj}")
	return placement(placement_id, role, at(obj), "validated", S_TABLE, *refs, *photo_refs(CHECKED[obj]))


GATE_POSTS = ("gate-post.front", "gate-post.rear")
SPINNER_POSTS = ("spinner-post.left", "spinner-post.right")


def between(placement_id: str, role: str, posts: tuple[str, str]) -> dict:
	"""The middle between two measured posts, for a part that hangs between them."""
	ends = [REGISTER["positions"][post] for post in posts]
	point = tuple(round(sum(end[axis] for end in ends) / 2, 3) for axis in ("x", "y"))
	refs = list(dict.fromkeys(ref for post in posts for ref in photo_refs(post)))
	return placement(placement_id, role, point, "validated" if all(end["enclosed"] for end in ends) else "observed", *refs, S_TABLE, S_ASSEMBLED)


def spinner_offset() -> tuple[float, float]:
	"""How far the table's spinner lies from the line between its two measured posts, and from that line's middle."""
	(ax, ay), (bx, by) = [(item["x"], item["y"]) for item in (REGISTER["positions"][post] for post in SPINNER_POSTS)]
	px, py = at("sw27")
	length = playfield_register.distance((ax, ay), (bx, by))
	return abs((bx - ax) * (py - ay) - (by - ay) * (px - ax)) / length, playfield_register.distance(((ax + bx) / 2, (ay + by) / 2), (px, py))


def spinner_placement(placement_id: str) -> dict:
	"""The table's spinner, which must hang between the two posts that carry it."""
	if max(spinner_offset()) > PHOTO_SEED["limit"] or not all(REGISTER["positions"][post]["enclosed"] for post in SPINNER_POSTS):
		raise SystemExit("the photo register no longer puts the spinner between its posts")
	return placement(placement_id, "sensor", at("sw27"), "validated", S_TABLE, S_SCRIPT, *dict.fromkeys(ref for post in SPINNER_POSTS for ref in photo_refs(post)), S_ASSEMBLED)


def located(status: str, *placements: dict) -> dict:
	return {"status": status, "placements": list(placements)}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", *refs)}


def mean_point(*names: str) -> tuple[float, float]:
	xs = [OBJECTS[name]["raw_x"] for name in names]
	ys = [OBJECTS[name]["raw_y"] for name in names]
	return round(sum(xs) / len(xs) / BOUNDS["right"], 6), round(sum(ys) / len(ys) / BOUNDS["bottom"], 6)


LEAF_NOTE = (
	"The manual's assembly adjustments state that all switch assemblies are leaf springs \"adjusted for a 1/16\\\" gap in the open position\", "
	"and the ROM's switch test registers this address when the host closes it on a matrix the CPU reads uninverted, so the contact rests open."
)
I1_WIRE_NOTE = (
	"Its return line is I1, A4J2-9: the plug-connector sheet prints wire 63 there, while the playfield wiring sheet prints 56, the number it also prints on I5; "
	"the record follows the plug-connector sheet, and the disagreement changes no switch."
)

# ----------------------------------------------------------------------------------------------
# Switches
# ----------------------------------------------------------------------------------------------

# number -> (label, switch_type, pulse, roles, location, printed description, table objects)
SWITCHES = {
	1: ("30 point rebound", "leaf", True, [], "Four rebound rubbers: two on the upper-left lane guide, one on the left side below the left target and one on the guide right of the top lanes", "30 POINT REBOUND (4)", ["sw1a1", "sw1a2", "sw1a3", "sw1a4"]),
	2: ("Right outlane", "leaf", True, [], "Right outlane", "RIGHT OUT", ["sw2"]),
	3: ("Right flipper feed lane", "leaf", True, [], "Right return lane feeding the right flipper", "RIGHT FLIPPER FEED", ["sw3"]),
	4: ("Left flipper feed lane", "leaf", True, [], "Left return lane feeding the left flipper", "LEFT FLIPPER FEED", ["sw4"]),
	5: ("Left outlane", "leaf", True, [], "Left outlane", "LEFT OUT", ["sw5"]),
	6: ("Credit button", "button", False, ["cabinet.credit-button"], "Coin door", "CREDIT BUTTON", []),
	7: ("Tilt (panel, plumb bob and ball tilts)", "tilt", False, ["cabinet.tilt"], "Panel tilt under the playfield; plumb bob and ball tilt on the left cabinet side near the door", "TILT (3)", []),
	8: ("Outhole", "leaf", False, ["internal.trough"], "Outhole below the flippers", "OUTHOLE", ["Drain"]),
	9: ("Coin III (right)", "other", True, ["cabinet.coin-door"], "Coin door, right chute (chute #3)", "COIN III (RIGHT)", []),
	10: ("Coin I (left)", "other", True, ["cabinet.coin-door"], "Coin door, left chute (chute #1, hinge side)", "COIN I (LEFT)", []),
	11: ("Coin II (middle)", "other", True, ["cabinet.coin-door"], "Coin door, middle chute (chute #2)", "COIN II (MIDDLE)", []),
	12: ("Saucer", "leaf", False, [], "Saucer at the lower end of the upper-right lane", "SAUCER", ["sw12"]),
	13: ('"A" rollover lane', "leaf", True, [], "Top rollover lanes, left", '"A" ROLLOVER', ["sw13"]),
	14: ('"B" rollover lane', "leaf", True, [], "Top rollover lanes, centre", '"B" ROLLOVER', ["sw14"]),
	15: ('"C" rollover lane', "leaf", True, [], "Top rollover lanes, right", '"C" ROLLOVER', ["sw15"]),
	16: ("Slam (door and cabinet)", "tilt", False, ["cabinet.slam-tilt"], "Front door slam switch and a slam switch on the left side of the cabinet", "SLAM (2)", []),
	21: ("3rd in-line drop target", "leaf", False, [], "In-line drop targets along the left orbit, rearmost", "3RD INLINE DROP TARGET", ["sw21"]),
	22: ("2nd in-line drop target", "leaf", False, [], "In-line drop targets along the left orbit, middle", "2ND INLINE DROP TARGET", ["sw22"]),
	23: ("1st in-line drop target", "leaf", False, [], "In-line drop targets along the left orbit, frontmost", "1ST INLINE DROP TARGET", ["sw23"]),
	24: ("Grizzly target", "leaf", True, [], "Stand-up target at the end of the upper-left orbit, beyond the in-line targets", "GRIZZLY TARGET", ["sw24"]),
	25: ("Saucer rollover button", "leaf", True, [], "Star rollover in the upper-right lane, between the saucer and the gate", "SAUCER ROLLOVER BUTTON", ["sw25"]),
	27: ("Spinner", "leaf", True, [], "Spinner right of centre, below the saucer lane", "SPINNER", ["sw27"]),
	29: ("Left target", "leaf", True, [], "Stand-up target on the left side", "LEFT TARGET", ["sw29"]),
	30: ("Center target", "leaf", True, [], "Stand-up target below the bottom thumper bumper", "CENTER TARGET", ["sw30"]),
	31: ("Right target", "leaf", True, [], "Stand-up target right of centre, beside the spinner", "RIGHT TARGET", ["sw31"]),
	33: ("Bottom side drop target", "leaf", False, [], "Right-side three-bank drop targets, bottom", "BOTTOM SIDE D.T.", ["sw33"]),
	34: ("Middle side drop target", "leaf", False, [], "Right-side three-bank drop targets, middle", "MIDDLE SIDE D.T.", ["sw34"]),
	35: ("Top side drop target", "leaf", False, [], "Right-side three-bank drop targets, top", "TOP SIDE DROP TARGET", ["sw35"]),
	36: ("Right slingshot", "leaf", True, [], "Right slingshot", "RIGHT SLINGSHOT", ["RightSlingShot"]),
	37: ("Left slingshot", "leaf", True, [], "Left slingshot", "LEFT SLINGSHOT", ["LeftSlingShot"]),
	38: ("Bottom thumper bumper", "leaf", True, [], "Thumper bumper in the centre, below the other two", "BOTTOM THUMPER BUMPER", ["sw38"]),
	39: ("Right thumper bumper", "leaf", True, [], "Upper-right thumper bumper", "RIGHT THUMPER BUMPER", ["sw39"]),
	40: ("Left thumper bumper", "leaf", True, [], "Upper-left thumper bumper", "LEFT THUMPER BUMPER", ["sw40"]),
}
QUANTITY = {1: 4, 7: 3, 16: 2, 36: 2, 37: 2}
CABINET = {6, 7, 9, 10, 11, 16}
BLANK = (17, 18, 19, 20, 26, 28, 32)
CAPACITOR = {24, 29, 30, 31, 38, 39, 40}
PLACEMENT_SUFFIX = {1: ("upper-left-rebound-upper", "upper-left-rebound-lower", "left-side-rebound", "top-right-rebound")}
# Wire numbers from the plug-connector sheet: A4J2 (playfield) and A4J3 (cabinet) strobes and returns.
PLAYFIELD_STROBE_WIRES = ("51", "70", "93", "53", "31")
PLAYFIELD_RETURN_WIRES = ("54", "63", "57", "78", "60", "56", "65", "52")
CABINET_STROBE_WIRES = ("13", "14")
CABINET_RETURN_WIRES = ("15", "65", "20", "21", "23", "25", "27", "30")
# Every named cell of the playfield wiring sheet's matrix (W-1192-25c); its cabinet cells are blank.
WIRING_SHEET_NAMES = {
	1: "30 POINT REBOUND (4)", 2: "RIGHT OUT SPECIAL", 3: "RIGHT FLIPPER FEED LANE", 4: "LEFT FLIPPER FEED LANE", 5: "LEFT OUT SPECIAL", 7: "TILT", 8: "OUTHOLE",
	12: "SAUCER", 13: '"A" ROLLOVER LANE', 14: '"B" ROLLOVER LANE', 15: '"C" ROLLOVER LANE',
	21: "3RD. IN LINE DROP TARGET", 22: "2ND IN LINE DROP TARGET", 23: "1ST. IN LINE DROP TARGET", 24: "GRIZZLY TARGET",
	25: "SAUCER ROLLOVER BUTTON", 27: "SPINNER", 29: "LEFT TARGET", 30: "CENTER TARGET", 31: "RIGHT TARGET",
	33: "BOTTOM SIDE DROP TARGET", 34: "MIDDLE SIDE DROP TARGET", 35: "TOP SIDE DROP TARGET", 36: "RIGHT SLINGSHOT", 37: "LEFT SLINGSHOT",
	38: "BOTTOM THUMPER BUMPER", 39: "RIGHT THUMPER BUMPER", 40: "LEFT THUMPER BUMPER",
}

SLINGSHOT_NOTE = (
	"The playfield wiring sheet draws one contact here and no count, but two separate leaf switches are fitted, one at each hole behind the rubber: photographs of a wired underside show a switch stack at both, and photographs of two bare boards the two holes. The placements are the two holes."
)
TILT_NOTE = f"Its position is extrapolated from photographs of two boards that agree within {TILT_CLAIM['disagreement']} ({playfield_register.extrapolation_figures(TILT_CLAIM)}). " if TILT_CLAIM else ""
SWITCH_NOTES = {
	1: "The switch table prints (4): four rebound contacts on one address, each scoring 30. The retained table binds the four rubbers sw1a1-sw1a4 to it, each beside the drilled hole its blade comes through, and Figure V prints 01 at the same four places.",
	2: "The VPinMAME Bally library's generic constant swBallRollTilt also names public 2; it is a Bally-wide default the Frontier table does not use, and the game's own manual and ROM make public 2 the right outlane (the ball tilt is one of the three contacts on public 7). "
	"In play it scored 1,000 with its special unlit. " + I1_WIRE_NOTE,
	3: "In play, with the right feed lane lamp (12) lit, it scored 15,000.",
	4: "In play, with its lamp (28) unlit, it scored 500.",
	5: "In play, with the left outlane special lamp (60) lit, it scored 1,000 and the special: the ROM fired the knocker (6) and lit the credit lamp (59).",
	6: "Pressing it with credits and the ball in the outhole starts a game: the ROM kicks the outhole (7), fires both drop-target resets (8, 9) and the saucer kicker (10) and raises the flipper-enable relay (19). Pressing it again on ball 1 adds a player.",
	7: "The manual's installation page lists three normally open tilt switches on this address: the panel tilt on the bottom of the playfield panel, the plumb bob on the left side of the cabinet near the front door, and the ball tilt above the plumb bob. "
	"The playfield wiring sheet draws the panel tilt as TILT in the playfield matrix (ST0/I6, A4J2-1 and A4J2-14); the other two are cabinet switches on A4J3. The placement is the panel tilt; the other two contacts are in the cabinet. A photograph of a wired underside shows it with its weight on the end of a leaf, and the two screw holes of another owner's removed switch lie at the same place. " + TILT_NOTE + "Closing it in play made the ROM drop the flipper-enable relay (19) and light the TILT lamp (61).",
	8: "The ball drains into the outhole and closes this switch; the ROM scores the bonus and fires the outhole kicker (7) and both drop-target resets (8, 9). Figure V prints 08 beside the outhole and 01 (the kicker) at it. The placement is the centre of the outhole's cut-out in the wood; the table's Drain kicker, which the script uses, lies in front of it.",
	9: "Figure V's legend puts 09 on the door. The manual's adjustment and bookkeeping pages say that pressing the coin chute #3 switch, like button S33 on the MPU, sets a displayed score level or bookkeeping register to zero.",
	10: "Figure V's legend puts 10 on the door. The VPinMAME Bally library calls public 10 swCoin2 and public 11 swCoin1; the game's own manual calls 10 Coin I (left), and its coin options call the left chute #1 (hinge side). A coin here gave a credit in play.",
	11: "Figure V's legend puts 11 on the door.",
	12: "The ROM fires the saucer kicker (10) while the ball rests on this switch, after collecting the Frontier bonus (10,000 in play, with the 10K FRONTIER lamp lit).",
	13: "Each closure lights the next animal of the left Den of Predators column and the left thumper bumper lamp (10); it scored 5,000 in play.",
	14: "Each closure lights the next animal of the centre Den of Predators column and the bottom thumper bumper lamp (26); it scored 5,000 in play.",
	15: "Each closure lights the next animal of the right Den of Predators column and the right thumper bumper lamp (42); it scored 5,000 in play. Completing A-B-C the first time lit the A-B-C extra ball (49) and the right flipper feed lane (12), the second time the shoot-again lamps (11, 43) and the A-B-C special (50).",
	16: "The manual says two slam switches are factory installed, one on the front door and one on the left side of the cabinet, and that operators may add more; Figure V's legend puts 16 on both the cabinet and the door, and the switch table prints (2).",
	21: "The rearmost in-line target; the ball reaches it only once 23 and 22 are down. Knocked down in play it scored 15,000 and lit the Frontier 3X (58) and the grizzly target lamps (54, 56). The script raises 21-23 together from output 8.",
	22: "The middle in-line target. Knocked down in play it scored 10,000 and lit the Frontier 2X (57).",
	23: "The frontmost in-line target. Knocked down in play it scored 5,000, raised the gate output (17) and lit the gate arrow (15) and the spinner value (40). The manual's feature page says the first target scores 1,000, but the playfield prints \"5,000 OPENS GATE & LIGHTS SPINNER\" beside it, so that line of the manual is wrong; no option switch sets the value.",
	24: "Beyond the in-line targets at the end of the left orbit. It scored 30,000 in play and lit the Frontier 4X (52). The manual says hitting it also opens the gate.",
	25: "With the gate open (17 on), rolling over it made the ROM drop 17; with the gate closed it did nothing. The retained script comments it 'Falls'.",
	27: "The placement is the table's spinner, which hangs between the two posts that carry it. It scored 10 a closure until the first in-line target lit the spinner lamp (40), then 1,000.",
	29: "Each hit lights the next animal of the left Den of Predators column; it scored 500 in play. Figure V marks it with an arrow.",
	30: "Each hit lights the next animal of the centre Den of Predators column; it scored 500 in play. Figure V marks it with an arrow.",
	31: "Each hit lights the next animal of the right Den of Predators column; it scored 500 in play. Figure V marks it with an arrow.",
	33: "Each of the three side targets scored 500 in play. The script raises 33-35 together from output 9, which the ROM fires as soon as all three are down.",
	34: "Each of the three side targets scored 500 in play. " + I1_WIRE_NOTE,
	35: "Each of the three side targets scored 500 in play. Knocking it down last completed the bank and made the ROM fire the reset (9).",
	36: "The ROM fires the right slingshot coil (15) for a closure; it scored 30 in play. " + SLINGSHOT_NOTE,
	37: "The ROM fires the left slingshot coil (14) for a closure; it scored 30 in play. " + SLINGSHOT_NOTE,
	38: "The ROM fires the bottom thumper bumper coil (13) for a closure; it scored 100 unlit in play.",
	39: "The ROM fires the right thumper bumper coil (12) for a closure; it scored 100 unlit in play.",
	40: "The ROM fires the left thumper bumper coil (11) for a closure; it scored 100 unlit in play.",
}


def matrix_wiring(number: int) -> dict:
	column, row = (number - 1) // 8, (number - 1) % 8
	if number in CABINET:
		return {
			"board": "MPU module A4", "control_connection": f"A4J3-{2 + column}", "control_wire": CABINET_STROBE_WIRES[column],
			"return_connection": f"A4J3-{9 + row}", "return_wire": CABINET_RETURN_WIRES[row],
		}
	return {
		"board": "MPU module A4", "control_connection": f"A4J2-{1 + column}", "control_wire": PLAYFIELD_STROBE_WIRES[column],
		"return_connection": f"A4J2-{8 + row}", "return_wire": PLAYFIELD_RETURN_WIRES[row],
	}


def switch_sources(number: int) -> list[str]:
	refs = [S_MANUAL, S_SCHEMATIC, S_RUNTIME]
	if SWITCHES[number][6]:
		refs.extend([S_SCRIPT, S_TABLE])
	if number in (2, 6, 7, 9, 10, 11, 16):
		refs.append(S_LIBRARY)
	return refs


def switch_placements(number: int) -> dict:
	label, _, _, roles, _, _, objects = SWITCHES[number]
	base = f"switch.{slug(label)}"
	if number == 7:
		return located("observed", measured(f"{base}.panel", "sensor", "panel-tilt"))
	if number == 8:
		return located("observed", measured(f"{base}.sensor", "sensor", "outhole"))
	if number == 27:
		return located("observed", spinner_placement(f"{base}.sensor"))
	if number in (36, 37):
		side = "right" if number == 36 else "left"
		return located("observed", measured(f"{base}.sensor", "sensor", f"slingshot-switch.{side}-rear"), measured(f"{base}.sensor-front", "sensor", f"slingshot-switch.{side}-front"))
	if not objects:
		return not_applicable("cabinet_or_service", S_MANUAL, S_SCHEMATIC)
	suffixes = PLACEMENT_SUFFIX.get(number, ("sensor",))
	points = [
		confirmed(f"{base}.{suffix}", "sensor", name, S_SCRIPT, S_MANUAL) if name in CHECKED
		else placement(f"{base}.{suffix}", "sensor", at(name), "observed", S_TABLE, S_SCRIPT, S_MANUAL)
		for suffix, name in zip(suffixes, objects)
	]
	return located("observed", *points)


def matrix_switch(number: int) -> dict:
	label, switch_type, pulse, roles, location, printed, objects = SWITCHES[number]
	physical: dict = {"switch_type": switch_type, "location": location}
	notes = [f'Printed switch description "{printed}", self-test display number {number:02d}; the ROM\'s switch test shows {number:02d} when public {number} closes.']
	if number in WIRING_SHEET_NAMES:
		notes.append(f'The playfield wiring sheet names the matrix cell "{WIRING_SHEET_NAMES[number]}".')
	else:
		notes.append("The playfield wiring sheet leaves this matrix cell blank: it is a cabinet switch, which the plug-connector sheet brings out on the MPU's cabinet connector A4J3.")
	if number in SWITCH_NOTES:
		notes.append(SWITCH_NOTES[number])
	if number in QUANTITY:
		notes.append(f"{QUANTITY[number]} physical contacts are wired in parallel on this one address, so the controller cannot tell which closed.")
		physical["quantity"] = QUANTITY[number]
	if number in CAPACITOR:
		notes.append("The playfield wiring sheet draws a .05 MFD capacitor across this switch.")
	notes.append(LEAF_NOTE if switch_type == "leaf" else "The ROM's switch test registers this address when the host closes it on a matrix the CPU reads uninverted, so the contact rests open." + (" The manual calls the tilt switches normally open." if number == 7 else ""))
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
		"wiring": matrix_wiring(number),
		"provenance": prov("validated", *switch_sources(number)),
		"spatial": switch_placements(number),
	}
	if roles:
		item["roles"] = roles
	return item


def unused_switch(number: int) -> dict:
	if number in BLANK:
		note = (
			f"The manual's switch table prints {number:02d} with no description, the playfield wiring sheet names nothing in that matrix cell, Figure V has no {number:02d}, and the retained table binds nothing to it. "
			f"The ROM's switch test still shows {number:02d} when the host closes it, which proves only that the matrix position is readable, not that a switch is fitted."
		)
		refs = (S_MANUAL, S_SCHEMATIC, S_SCRIPT, S_RUNTIME)
	else:
		note = (
			"Frontier wires five switch columns: the manual's switch table stops at 40, the MPU's playfield and cabinet strobe connectors carry ST0-ST4 and ST0-ST1 only, "
			"and the retained table binds nothing above 40. PinMAME's sixth column (41-48) has nothing behind it on this game."
		)
		refs = (S_MANUAL, S_SCHEMATIC, S_CORE)
	return {
		"id": f"switch.unused-{number}",
		"label": f"Unused switch matrix position {number}",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("unused", *refs),
	}


def service_switch(number: int, label: str, location: str, notes: str, role: str) -> dict:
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
		"roles": [role],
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
		output = 46 if side == "right" else 48
		pin, wire, printed = ("A3J2-1", "10", "R. FLIP. SW.") if side == "right" else ("A3J2-2", "20", "L. FLIP SW.")
		item["normally_closed"] = False
		item["pulse"] = False
		item["roles"] = [f"flipper.lower.{side}.button"]
		item["physical"]["notes"] = (
			f"Public {number} is the {side} cabinet flipper button. Frontier's buttons are not in the switch matrix: the plug-connector sheet wires them to the solenoid driver ({pin} \"{printed}\", wire {wire}) "
			f"so each switches its side's flipper coil through the K1 flipper-enable relay. The driver declares FLIP_SW(FLIP_L) without FLIP_SOL, so PinMAME reads this position of its own flipper column "
			f"and raises the {side} flipper output {output} while the button is held and the relay (19) is up; the ROM never reads it. In play, holding {number} raised {output}, and after a tilt it raised nothing."
		)
		item["wiring"] = {"board": "Solenoid driver / voltage regulator A3", "control_connection": pin, "control_wire": wire}
		item["provenance"] = prov("validated", S_CORE, S_LIBRARY, S_SCHEMATIC, S_RUNTIME)
		item["spatial"] = not_applicable("cabinet_or_service", S_CORE, S_SCHEMATIC)
	else:
		eos = "CORE_SWLRFLIPEOSBIT" if side == "right" else "CORE_SWLLFLIPEOSBIT"
		library = "swURFlip" if side == "right" else "swULFlip"
		item["physical"]["notes"] = (
			f"Public {number} is column 11, bit {number - 81} of PinMAME's generic flipper column (core_swSeq2m), which core.h names {eos}: the lower-{side} flipper's end-of-stroke position. "
			"core_updateSw simulates that contact only for a driver declaring FLIP_EOS; Frontier's declares FLIP_SW(FLIP_L) only, so its flipper mask leaves the bit alone and the ROM never reads column 11. "
			f"The VPinMAME Bally library calls the same address {library}, an upper-{side} flipper button, and writes it from the {side} flipper key whenever the table leaves its upper flipper solenoid number non-zero. "
			"core.vbs sets that number by default and zeroes it only through NoUpperLeftFlipper and NoUpperRightFlipper. The known-working script calls both, so it never writes the position; "
			"the retained table's embedded script lacks those calls and defines neither cSingleLFlip nor cSingleRFlip, so its flipper keys can write it as well. Either way nothing on this driver reads it, "
			"and holding it in play changed no output. Frontier has no upper flipper and nothing is fitted behind it."
		)
		item["provenance"] = prov("validated", S_CORE, S_LIBRARY, S_RUNTIME)
		item["spatial"] = not_applicable("unused", S_CORE, S_RUNTIME)
	return item


# Public flipper-column position -> the core.h bit name of the position (public n is column 11, bit n - 81).
FLIPPER_COLUMN_REST = {
	85: ("CORE_SWURFLIPEOSBIT", "upper-right end-of-stroke switch"),
	86: ("CORE_SWURFLIPBUTBIT", "upper-right flipper button"),
	87: ("CORE_SWULFLIPEOSBIT", "upper-left end-of-stroke switch"),
	88: ("CORE_SWULFLIPBUTBIT", "upper-left flipper button"),
}


def flipper_column_unused(number: int) -> dict:
	bit, meaning = FLIPPER_COLUMN_REST[number]
	note = (
		f"Public {number} is a position of PinMAME's generic flipper column, which the BY35 controller profile declares at 81-88: core_swSeq2m makes it column 11, bit {number - 81}, "
		f"which core.h names {bit}, the {meaning}. Frontier has no upper flipper. The driver declares FLIP_SW(FLIP_L) without FLIP_SWNO, FLIP_BUT or FLIP_EOS, so core_updateSw's flipper mask "
		"covers only the lower buttons 82 and 84: no solenoid, no game-matrix switch and no simulated end-of-stroke contact is derived from this bit, and the ROM never reads column 11; the VPinMAME Bally library writes only 81-84 and the table scripts none of the column directly. "
		"Nothing is fitted behind it."
	)
	return {
		"id": f"switch.unused-flipper-column-{number}",
		"label": f"Unused flipper-column position {number}",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases(("pinmame.switch", number)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", S_CORE, S_PROFILE, S_LIBRARY),
		"spatial": not_applicable("unused", S_CORE, S_PROFILE),
	}


CHUTE_1 = "Credits per coin, coin chute #1 (hinge side), bit of S1-S5"
CHUTE_3 = "Credits per coin, coin chute #3 (right side), bit of S9-S13"
CHUTE_2 = "Credits per coin, coin chute #2 (center), bit of S17-S20 (all off = same as chute #1)"
DIP_FUNCTIONS = {
	**{number: CHUTE_1 for number in range(1, 6)},
	6: "A and C rollover lane lites (ON liberal: making A or C puts both lites out; OFF only that lane's)",
	7: "A-B-C extra ball lite (ON liberal: on at the start of the game; OFF after making A-B-C)",
	8: "Special outlane lites (ON liberal: both come on; OFF one comes on, then alternates)",
	**{number: CHUTE_3 for number in range(9, 14)},
	14: "Special outlane lites and side targets (ON liberal: specials come on with the side drop target 4X; OFF with the side drop target special)",
	15: "A-B-C lane lites recall (ON liberal: a lite put out stays out for the next ball; OFF it comes back on)",
	16: "Frontier bonus score (ON liberal: collected in the outhole; OFF not collected there)",
	**{number: CHUTE_2 for number in range(17, 21)},
	23: "Frontier bonus lite (ON liberal: stops at 110,000; OFF at 60,000)",
	24: "Gate recall (ON liberal: an open gate stays open for the next ball; OFF it closes)",
	25: "Maximum credits, with S26 (10, 15, 25 or 40)",
	26: "Maximum credits, with S25",
	27: "Credit display (ON shown)",
	28: "Match feature (ON enabled)",
	30: "Flipper feed lane 15,000 lite (ON liberal: both come on; OFF one comes on, then alternates)",
	31: "Balls per game, with S32 (2, 3, 4 or 5)",
	32: "Balls per game, with S31",
}
UNDOCUMENTED_DIPS = (21, 22, 29)
DIP_DEFAULT_ON = (20, 21)


def dip_switch(number: int) -> dict:
	default = (
		f" PinMAME's BY35 input ports default it {'on' if number in DIP_DEFAULT_ON else 'off'} (src/wpc/by35.h BY35_COMPORTS), and every run of the runtime summary used that default."
	)
	if number in UNDOCUMENTED_DIPS:
		notes = (
			f"The manual's game adjustment pages (PDF 9-12) assign S1-S20, S23-S28 and S30-S32 and never mention S{number}, and no other page of the manual, no sheet and the retained table's option form name it. "
			f"The program does not use it: of the four RAM bytes that hold the option switches, frontier and frontiea never test this bit in any instruction that addresses them directly, while they do test every other switch of S17-S32. "
			f"Whole-game runs of frontier with S{number} on and off gave the same scores, lamps and solenoids at every step, and so did a run with S21, S22 and S29 on together, while control runs with S24 and with S30 changed did differ. "
			f"The runs, not the static reading, cover reads through an index register.{default}"
		)
		return {
			"id": f"dip.option-switch-{number}",
			"label": f"MPU option switch S{number}",
			"kind": "dip_switch",
			"binding": {"group": "pinmame.input.dip", "device": number},
			"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
			"availability": "unused",
			"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
			"provenance": prov("validated", S_OPTIONS, S_MANUAL, S_CORE, S_SCRIPT),
			"spatial": not_applicable("dip_switch", S_MANUAL),
		}
	notes = f"Printed function: {DIP_FUNCTIONS[number]}. The manual's game-adjustment pages assign it; their tables are transcribed in the game-adjustment excerpt.{default}"
	if number in (25, 26):
		notes += " On frontiea, the Bally/Oliver free-play ROM, S25 and S26 both on enable free play instead (its info.txt)."
	if number == 14:
		notes += (
			" The retained table's option form disagrees on the OFF setting: its frame \"Outlane Special lights when\" offers \"3X lights\" (off) and \"4X lights\" (on), where the manual prints SW. 14 ON "
			"\"Special lites come on when side drop target 4X is on.\" and SW. 14 OFF \"Special lites come on when side drop target special is on.\" The ON readings agree. This record follows the manual: "
			"with S14 off, the ROM lit the outlane special (60) together with the drop-target special (62) on the right bank's third completion, not with the 3X drop-target lamp (30) on the first. "
			"The form's OFF label is a defect in the table."
		)
	if number == 30:
		notes += (
			" The retained table's option form calls it \"Feeder Lane Special lights\" (Alternate, Both light); the manual's lite is the 15,000 award, and in play the lit right feed lane scored 15,000, "
			"so the form's word \"Special\" is a wording slip in the table. Its Alternate and Both light settings match the manual's."
		)
	refs = [S_MANUAL, S_CORE]
	if number in (14, 30):
		refs.extend([S_SCRIPT, S_RUNTIME])
	elif number in (25, 26):
		refs.append(S_RUNTIME)
	return {
		"id": f"dip.option-switch-{number}",
		"label": f"MPU option switch S{number}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number},
		"aliases": aliases(("pinmame.dip", number), ("manual.address", f"S{number}")),
		"availability": "used",
		"physical": {"switch_type": "dip", "location": "MPU module A4, back box", "notes": notes},
		"provenance": prov("validated", *refs),
		"spatial": not_applicable("dip_switch", S_MANUAL),
	}


def all_inputs() -> list[dict]:
	items = [
		service_switch(-7, "Self-test button", "Inside the coin door", "The manual's self-test button inside the front door. In the retained runs, three presses reach the solenoid test, a fourth the sound test and a fifth the stuck-switch test, as the manual's self-test page lists them; its bookkeeping page says ten presses reach the first bookkeeping entry.", "service.self-test"),
		service_switch(-6, "CPU diagnostic button", "MPU module", "Named swCPUDiag in the retained VPinMAME Bally library; the manual does not describe this input.", "service.diagnostic"),
		service_switch(-5, "Sound diagnostic button", "Sound module", "Named swSoundDiag in the retained VPinMAME Bally library; the manual does not describe this input.", "service.diagnostic"),
	]
	for number in range(1, 49):
		items.append(matrix_switch(number) if number in SWITCHES else unused_switch(number))
	items.extend([
		flipper_button(81, "Lower-right flipper end-of-stroke position", "unused", "right"),
		flipper_button(82, "Right flipper button", "used", "right"),
		flipper_button(83, "Lower-left flipper end-of-stroke position", "unused", "left"),
		flipper_button(84, "Left flipper button", "used", "left"),
	])
	items.extend(flipper_column_unused(number) for number in sorted(FLIPPER_COLUMN_REST))
	items.extend(dip_switch(number) for number in range(1, 33))
	return items


# ----------------------------------------------------------------------------------------------
# Solenoids
# ----------------------------------------------------------------------------------------------

# public -> (self-test number, label, kind, connection, wire, printed connector name, part, object, roles, notes)
COILS = {
	6: (2, "Knocker", "coil", "A3J2-5", "85", "KNOCKER", "AR-26-1200", None, ["cabinet.knocker"],
		"Figure V's legend puts solenoid 02 in the cabinet, and the drawing prints 02 on the cabinet side right of the shooter lane. The ROM fired it when the left outlane scored its lit special; the known-working script's SolKnocker only plays a sound."),
	7: (1, "Outhole kicker", "coil", "A3J1-5", "95", "OUTHOLE", "AN-26-1200", "outhole", ["internal.trough"],
		"Kicks the ball from the outhole to the shooter lane; the placement is the outhole's cut-out in the wood. The ROM fires it when a credit starts a game and after each drain while switch 8 is closed."),
	8: (5, "In-line drop target reset", "coil", "A3J5-10", "85", "DROP TARGET(IN LINE)", "NO-26-1900", "inline-bank", [],
		"Raises the three in-line targets 21-23 together. The ROM fires it at power-on, at game start and at each drain, not when the bank is completed. It is placed at the bank's centre (the mean of the three target positions) because the coil is a hidden assembly under the bank; Figure V prints 05 below the bank."),
	9: (3, "Right drop target reset", "coil", "A3J5-12", "80", "3 DROP TARGET", "NO-26-1900", "sw34", [],
		"Raises the three right-side targets 33-35 (the manual's 3 DROP TARGET RESET). The ROM fires it at power-on, at game start, at each drain and as soon as all three are down. It is placed on the bank's middle target because the coil is a hidden assembly behind the bank; Figure V prints 03 below the bank."),
	10: (4, "Saucer kicker", "coil", "A3J5-11", "78", "SAUCER", "AO-27-1300", "sw12", [],
		"Fired by the ball resting on switch 12; the ROM also fires it at power-on and at game start. The retained table kicks with sw12.Kick -10, and the manual's eject-saucer drawing shows the kick running up the lane and through the gate."),
	11: (6, "Left thumper bumper", "coil", "A3J5-9", "71", "LEFT THUMPER BUMPER", "AN-26-1200", "sw40", [], "Fired by switch 40."),
	12: (7, "Right thumper bumper", "coil", "A3J5-15", "74", "RIGHT THUMPER BUMPER", "AN-26-1200", "sw39", [], "Fired by switch 39."),
	13: (8, "Bottom thumper bumper", "coil", "A3J5-13", "67", "BOTTOM THUMPER BUMPER", "AN-26-1200", "sw38", [], "Fired by switch 38."),
	14: (9, "Left slingshot", "coil", "A3J5-14", "83", "LEFT SLINGSHOT", "AO-26-1200", "slingshot-coil.left", [], "Fired by switch 37. The placement is the slot its kicker arm comes through."),
	15: (10, "Right slingshot", "coil", "A3J5-8", "18", "RIGHT SLINGSHOT", "AO-26-1200", "slingshot-coil.right", [], "Fired by switch 36. The placement is the slot its kicker arm comes through."),
	17: (11, "Gate", "coil", "A3J5-7", "81", "GATE", "GO-36-6900", "gate-posts", [],
		"A continuous output (PIA1 port B bit 4, published at 17). The ROM holds it on to open the gate at the top of the saucer lane: in play from the first in-line target (the manual says any in-line target or the grizzly target) until the ball rolled over the saucer rollover (25), or until the drain; option S24 keeps it open for the next ball. Adding a player left it on. "
		"The known-working script holds its invisible one-way gate Gate2 open while 17 is on. The placement is the middle between the two posts that carry the gate's housing, measured on bare boards; the table's Gate2 stands 0.05 away, towards the rear left. Figure V prints 11 on the housing with an arrow, and undersides show the coil on a bracket under the wood beside it."),
	18: (12, "Coin lockout door", "coil", "A3J2-8", "36", "COIN LOCKOUT", "FO-36-7000", None, ["cabinet.coin-door"],
		"A continuous output. Figure V's legend puts solenoid 12 on the door. The ROM energizes it shortly after power-on; in the gameplay probe it dropped briefly while the saucer collected its bonus and while the drained ball's bonus was counted, and came back on afterwards."),
	19: (13, "K1 relay (flipper enable)", "relay", None, None, None, None, None, ["cabinet.relay"],
		"A continuous output. Raised by the ROM when a credit starts a game and held until game over; a tilt drops it and the flipper buttons then do nothing. Figure V's legend puts solenoid 13 in the back box, and the drawing prints 13 beside both flippers, whose coils it switches. The page prints KI for K1."),
}
UNUSED_MOMENTARY = (1, 2, 3, 4, 5)
SCRIPT_COILS = (6, 7, 8, 9, 10, 17, 19)
INLINE_BANK_CENTRE = mean_point("sw21", "sw22", "sw23")
# hidden coils that stand for their whole bank: placement -> the bank's targets and the point they are projected onto
PROJECTIONS = {
	"device.in-line-drop-target-reset.effect": (("sw21", "sw22", "sw23"), "the centre of the three in-line targets"),
	"device.right-drop-target-reset.effect": (("sw34",), "the middle one of the three side targets"),
}


def coil_output(address: int) -> dict:
	test, label, kind, connection, wire, printed, part, obj, roles, notes = COILS[address]
	device_id = f"device.{slug(label)}"
	physical: dict = {"location": label}
	if part:
		physical["part_number"] = part
	text = (
		f"Printed self-test number {test:02d}. The printed number is the order in which the ROM's solenoid test fires the coils, not a public address; "
		f"the retained solenoid test fires public {address} while it shows {test:02d}, identically on frontier and frontiea."
	)
	if printed:
		text += f' The plug-connector sheet names connector pin {connection} "{printed}" (wire {wire}), and the playfield wiring sheet runs the same wire to the coil.' if obj else f' The plug-connector sheet names connector pin {connection} "{printed}" (wire {wire}).'
	text += " " + notes
	physical["notes"] = text
	item = {
		"id": device_id,
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address), ("manual.self-test", test)),
		"availability": "used",
		"physical": physical,
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_RUNTIME, *((S_SCRIPT,) if address in SCRIPT_COILS else ())),
	}
	if connection:
		item["wiring"] = {"board": "Solenoid driver / voltage regulator A3", "drive_connection": connection, "drive_wire": wire}
	if roles:
		item["roles"] = roles
	if obj is None:
		item["spatial"] = not_applicable("cabinet_or_service", S_MANUAL)
	else:
		effect = f"{device_id}.effect"
		if obj == "gate-posts":
			spot = between(effect, "effect", GATE_POSTS)
		elif obj in REGISTER["positions"]:
			spot = measured(effect, "effect", obj)
		elif obj in CHECKED and effect not in PROJECTIONS:
			spot = confirmed(effect, "effect", obj, S_MANUAL)
		else:
			spot = placement(effect, "effect", INLINE_BANK_CENTRE if obj == "inline-bank" else at(obj), "observed", S_TABLE, S_MANUAL)
		item["spatial"] = located("observed", spot)
	return item


def unused_coil(address: int) -> dict:
	if address == 20:
		note = (
			"The fourth continuous output. The manual's solenoid table names thirteen loads and none of them is on this address, the plug-connector sheet names no load for it, "
			"and the retained runs show it asserted only in the power-on pulse that briefly drives all four continuous outputs, never during the self tests or a game."
		)
		label = "Unused continuous output 20"
	else:
		note = (
			f"The manual's solenoid table names thirteen loads and the ROM's solenoid test fires thirteen public addresses, none of them {address}; "
			f"the retained runs never assert {address}. The A3 J1, J2 and J5 load connectors name no further coil."
		)
		label = f"Unused solenoid output {address}"
	return {
		"id": f"device.unused-solenoid-{address}",
		"label": label,
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "unused",
		"physical": {"notes": note},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_RUNTIME),
		"spatial": not_applicable("unused", S_MANUAL, S_RUNTIME),
	}


def flipper_output(address: int, side: str) -> dict:
	obj = "LeftFlipper" if side == "left" else "RightFlipper"
	connection, wire, printed = ("A3J1-8", "40", "L. FLIP COIL") if side == "left" else ("A3J1-9", "70", "R. FLIP COIL")
	button = 84 if side == "left" else 82
	notes = (
		f"The {side} flipper coil, AQ-25-500/34-4500 (the parts list counts Flipper (2)). It is not on a driver transistor: the plug-connector sheet runs it to {connection} \"{printed}\" (wire {wire}) "
		f"and the {side} button to the solenoid driver, switched through the K1 flipper-enable relay (19); the playfield wiring sheet draws it as two windings with an end-of-stroke switch. "
		f"PinMAME publishes the generic lower-{side} flipper output {address} while the {side} button ({button}) is held with the relay up, together with its duplicate state {address - 1}, "
		f"which has its own virtual record. The known-working script drives {obj} from {address}."
	)
	return {
		"id": f"device.{side}-flipper",
		"label": f"{side.title()} flipper",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"location": f"{side.title()} flipper assembly", "part_number": "AQ-25-500/34-4500", "notes": notes},
		"wiring": {
			"board": "Hard-wired flipper circuit switched by the K1 relay", "drive_connection": connection, "drive_wire": wire,
			"control_connection": "A3J2-1" if side == "right" else "A3J2-2", "control_wire": "10" if side == "right" else "20",
		},
		"provenance": prov("validated", S_MANUAL, S_SCHEMATIC, S_SCRIPT, S_CORE, S_RUNTIME),
		"spatial": located("observed", confirmed(f"device.{side}-flipper.effect", "effect", obj, S_MANUAL)),
	}


def flipper_state_output(address: int, side: str) -> dict:
	pair = address + 1
	button = 82 if side == "right" else 84
	letter = "R" if side == "right" else "L"
	notes = (
		f"PinMAME's synthetic {side} flipper state beside {pair}, not a second coil and not a measured power winding. Frontier's flipper coils are hard-wired, so the driver declares FLIP_SW(FLIP_L) without FLIP_SOL "
		f"and core_updateSw fabricates the {side} pair {address}/{pair} (CORE_L{letter}FLIPSOLBITS; core.h names {address} sL{letter}FlipPow and {pair} sL{letter}Flip) from the {side} button ({button}) "
		f"while the K1 flipper-enable relay (19) is up: both rise together, stay asserted for the whole closure and fall together, so {address} carries the same state as {pair}. "
		"The BY35 controller profile declares it as meaningful duplicate state. "
		f"In play, holding {button} raised {address} with {pair}"
		+ (", and the tilt, which dropped the relay, dropped 45 with 46." if side == "right" else ".")
		+ " The known-working script binds nothing to it."
	)
	return {
		"id": f"output.{side}-flipper-power-state",
		"label": f"{side.title()} synthetic flipper power state",
		"kind": "virtual",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": aliases(("pinmame.coil", address)),
		"availability": "used",
		"physical": {"notes": notes},
		"provenance": prov("validated", S_CORE, S_PROFILE, S_RUNTIME),
		"spatial": not_applicable("virtual", S_CORE, S_RUNTIME),
	}


# ----------------------------------------------------------------------------------------------
# Lamps
# ----------------------------------------------------------------------------------------------

# public -> (label, connector pin, plug-connector wire, function printed on the lamp driver sheet)
LAMPS = {
	1: ("Snake (left)", "A5J1-18", "58", "SNAKE (LEFT)"),
	2: ("Hawk (left)", "A5J1-19", "60", "HAWK (LEFT)"),
	3: ("Lion (left)", "A5J1-17", "57", "LION(LEFT)"),
	4: ("Wolf (left)", "A5J1-23", "12", "WOLF(LEFT)"),
	5: ("Bear (left)", "A5J1-14", "54", "BEAR(LEFT)"),
	6: ('"A" rollover lane', "A5J1-15", "13", '"A" ROLLOVER LANE'),
	7: ("10K Frontier", "A5J1-16", "90", "10K FRONTIER"),
	8: ("50K Frontier", "A5J1-28", "78", "50K FRONTIER"),
	9: ("Left target arrow", "A5J1-24", "50", "LEFT TARGET ARROW"),
	10: ("Left thumper bumper", "A5J1-25", "75", "LEFT THUMPER BUMPER"),
	11: ("Shoot again", "A5J2-21", "47", "SHOOT AGAIN"),
	12: ("Right flipper feed lane", "A5J1-27", "53", "RIGHT FLIP. FEED LANE"),
	13: ("Ball in play", "A5J2-22", "62", "BALL IN PLAY"),
	14: ("2X drop target", "A5J2-16", "34", "2X DROP TARGET"),
	15: ("Gate arrow", "A5J2-14", "12", "GATE ARROW"),
	17: ("Snake (center)", "A5J1-1", "41", "SNAKE(CENTER)"),
	18: ("Hawk (center)", "A5J1-9", "43", "HAWK(CENTER)"),
	19: ("Lion (center)", "A5J1-8", "51", "LION(CENTER)"),
	20: ("Wolf (center)", "A5J1-3", "45", "WOLF(CENTER)"),
	21: ("Bear (center)", "A5J1-2", "52", "BEAR(CENTER)"),
	22: ('"B" rollover lane', "A5J1-10", "23", '"B" ROLLOVER LANE'),
	23: ("20K Frontier", "A5J1-7", "34", "20K FRONTIER"),
	24: ("60K Frontier", "A5J1-6", "25", "60K FRONTIER"),
	25: ("Center target arrow", "A5J1-5", "48", "CENTER TARGET ARROW"),
	26: ("Bottom thumper bumper", "A5J1-11", "65", "BOTTOM THUMPER BUMPER"),
	27: ("Match", "A5J2-8", "70", "MATCH"),
	28: ("Left flipper feed lane", "A5J1-12", "61", "LEFT FLIP. FEED LANE"),
	29: ("High score to date", "A5J2-23", "97", "HIGH SCORE TO DATE"),
	30: ("3X drop target", "A5J2-20", "35", "3X DROP TARGET"),
	31: ("2X predators", "A5J2-15", "23", "2X PREDATORS"),
	33: ("Snake (right)", "A5J3-26", "43", "SNAKE(RIGHT)"),
	34: ("Hawk (right)", "A5J3-25", "36", "HAWK (RIGHT)"),
	35: ("Lion (right)", "A5J3-19", "67", "LION(RIGHT)"),
	36: ("Wolf (right)", "A5J3-17", "13", "WOLF(RIGHT)"),
	37: ("Bear (right)", "A5J3-16", "25", "BEAR(RIGHT)"),
	38: ('"C" rollover lane', "A5J3-23", "98", '"C" ROLLOVER LANE'),
	39: ("30K Frontier", "A5J3-27", "40", "30K FRONTIER"),
	40: ("Spinner 1000", "A5J1-13", "96", "SPINNER 1000"),
	41: ("Right target arrow", "A5J3-21", "30", "RIGHT TARGET ARROW"),
	42: ("Right thumper bumper", "A5J3-20", "64", "RIGHTTHUMPER BUMPER"),
	43: ("Same player shoots again", "A5J3-22", "23", "SAME PLAYER S. A."),
	44: ("Right out special", "A5J3-24", "72", "RIGHT OUT SPECIAL"),
	45: ("Game over", "A5J2-11", "95", "GAME OVER"),
	46: ("4X drop target", "A5J2-6", "85", "4X DROP TARGET"),
	47: ("3X predators", "A5J2-2", "20", "3X PREDATORS"),
	49: ("A-B-C extra ball", "A5J3-1", "10", "A-B-C EXTRA BALL"),
	50: ("A-B-C special", "A5J3-12", "21", "A-B-C SPECIAL"),
	51: ("45K predators", "A5J3-15", "53", "45K PREDATORS"),
	52: ("4X Frontier", "A5J3-11", "20", "4X FRONTIER"),
	53: ("Predators special", "A5J3-9", "15", "PREDATORS SPECIAL"),
	54: ("4X grizzly target", "A5J3-3", "81", "4X GRIZZLY TARGET"),
	55: ("40K Frontier", "A5J3-4", "14", "40K FRONTIER"),
	56: ("30K grizzly target", "A5J3-2", "95", "30K GRIZZLY TARGET"),
	57: ("2X Frontier", "A5J3-10", "91", "2X FRONTIER"),
	58: ("3X Frontier", "A5J3-18", "56", "3X FRONTIER"),
	59: ("Credit indicator", "A5J3-13", "35", "CREDIT INDICATOR"),
	60: ("Left out special", "A5J3-14", "84", "LEFT OUT SPECIAL"),
	61: ("Tilt", "A5J2-10", "35", "TILT"),
	62: ("Special drop target", "A5J2-7", "91", "SPECIAL DROP TARGET"),
	63: ("4X predators", "A5J2-1", "60", "4X PREDATORS"),
}
BACKBOX_LAMPS = {11, 13, 27, 29, 45, 61}
# The playfield wiring sheet's stale names for the eight A5 J2 playfield lamp pins.
J2_PLAYFIELD = {63: 'CENTER "B"', 47: 'CENTER "O"', 15: 'CENTER "G"', 31: 'CENTER "L"', 14: "10K BONUS", 30: "20K BONUS", 46: "30K BONUS", 62: "40K BONUS"}
# public -> (the table's bumper, where it stands); the cap lamps stand in the bumpers
BUMPER_LAMPS = {10: ("sw40", "left"), 26: ("sw38", "bottom"), 42: ("sw39", "right")}
# public -> (the lamp whose insert the table's light L<public> really lies on, the script's comment)
SWAPPED_SIDE = {12: (28, "LightLeftReturnLane"), 28: (12, "LightRightReturnLane"), 44: (60, "LightLeftLaneSpecial"), 60: (44, "LightRightLaneSpecial")}
ANIMALS = {1: "snake", 2: "hawk", 3: "lion", 4: "wolf", 5: "bear"}
# what the playfield prints on or beside each insert
LAMP_ART = {
	**{public + 16 * column: f"the {animal} of the {name} column of the Den of Predators" for column, name in enumerate(("left", "centre", "right")) for public, animal in ANIMALS.items()},
	6: 'the insert lettered "A" above the left top lane', 22: 'the insert lettered "B" above the centre top lane', 38: 'the insert lettered "C" above the right top lane',
	7: 'the "10,000" insert of the bonus arc', 23: 'the "20,000" insert of the bonus arc', 39: 'the "30,000" insert of the bonus arc', 55: 'the "40,000" insert of the bonus arc',
	8: 'the "50,000" insert of the bonus arc', 24: 'the "60,000" insert of the bonus arc', 53: 'the red "SPECIAL" insert at the right end of the bonus arc',
	57: 'the "2X" insert under "Bonus"', 58: 'the "3X" insert under "Bonus"', 52: 'the "4X" insert under "Bonus"',
	9: "the arrow in front of the left target", 25: "the arrow in front of the centre target", 41: "the arrow in front of the right target",
	15: 'the red arrow under "GATE OPEN"', 40: 'the "1000 WHEN LIT" insert beside the spinner',
	14: 'the "2X" insert beside the right drop targets', 30: 'the "3X" insert beside the right drop targets', 46: 'the "4X" insert beside the right drop targets', 62: 'the red "SPECIAL" insert beside the right drop targets',
	12: "the white insert in the right return lane", 28: "the white insert in the left return lane", 44: "the red insert in the right outlane", 60: "the red insert in the left outlane",
	49: 'the "WHEN LIT" insert on the eagle, "MAKING A-B-C SCORES EXTRA BALL"', 50: 'the "WHEN LIT" insert on the cougar, "MAKING A-B-C SCORES SPECIAL"',
	51: 'the "45,000 WHEN LIT" insert on the Den of Predators banner', 31: 'the "2X" insert under the Den of Predators', 47: 'the "3X" insert under the Den of Predators', 63: 'the "4X" insert under the Den of Predators',
	54: 'the "4X" insert of the grizzly target', 56: 'the "30,000" insert of the grizzly target', 43: 'the "SHOOT AGAIN" insert between the flippers',
}
# underside photograph -> the playfield it shows
MACHINES = {"under-a": "first restored board", "under-d": "first restored board", "under-e": "first restored board", "under-j": "the same owner's old playfield", "under-k": "the same owner's old playfield", "under-c": "another machine"}
RUNTIME_LAMP_NOTES = {
	1: "In play the A lane lit it first in the left column.",
	2: "In play the left target lit it second in the left column.",
	3: "In play the A lane's second round lit it third in the left column.",
	6: "In play the A lane put it out.",
	7: "It was lit at the start of the game, and the first completed row of animals moved the bonus from it to 20K (23).",
	10: "In play the A lane lit it.",
	11: "The ROM lit it together with the playfield SAME PLAYER S.A. (43) when A-B-C was completed the second time.",
	12: "In play, completing A-B-C the first time lit it, and with it lit the right flipper feed lane (switch 3) scored 15,000.",
	14: "It was lit at the start of the game; the first completion of the right bank put it out and lit 30.",
	15: "In play the first in-line target lit it as the gate opened.",
	17: "In play the B lane lit it first in the centre column.",
	18: "In play the centre target lit it second in the centre column.",
	19: "In play the B lane's second round lit it third in the centre column.",
	22: "In play the B lane put it out.",
	23: "In play the first completed row of animals lit it.",
	26: "In play the B lane lit it.",
	30: "In play the first completion of the right bank lit it and the second put it out.",
	31: "In play the first completion of the right bank lit it.",
	33: "In play the C lane lit it first in the right column.",
	34: "In play the right target lit it second in the right column.",
	35: "In play the C lane's second round lit it third in the right column.",
	39: "In play the second completed row of animals lit it.",
	40: "In play the first in-line target lit it, and the spinner then scored 1,000 a closure instead of 10.",
	42: "In play the C lane lit it.",
	43: "The ROM lit it together with the back box SHOOT AGAIN (11) when A-B-C was completed the second time.",
	44: "In play, with the outlane specials lit, the right slingshot moved the lit special here from 60.",
	46: "In play the second completion of the right bank lit it.",
	47: "In play the second completion of the right bank lit it.",
	49: "In play, completing A-B-C the first time lit it and the second time put it out.",
	50: "In play, completing A-B-C the second time lit it.",
	52: "In play the grizzly target lit it.",
	54: "In play the third in-line target lit it and the grizzly target put it out.",
	55: "In play the third completed row of animals lit it.",
	56: "In play the third in-line target lit it.",
	57: "In play the second in-line target lit it and the third put it out.",
	58: "In play the third in-line target lit it and the grizzly target put it out.",
	59: "In play the left outlane's special lit it with the credit it awarded.",
	60: "In play the third completion of the right bank lit it, and with it lit the left outlane (switch 5) awarded the special.",
	61: "A tilt in play lit it.",
	62: "In play the third completion of the right bank lit it.",
	63: "In play the third completion of the right bank lit it.",
}

CAPTION_NOTE = "A photograph of an open back box shows eleven bulbs in the six caption shields, but not which shield is which caption, so this record gives the caption no bulb count."
LAMP_CHAIN = (
	"PinMAME publishes the main lamp board as public = 16 * d + a + 1 (d the lamp-data line PD0-PD3, a the latched decoder address 0-14), and the AS-2518-23 board takes each decoder output "
	"through its own SCR to a fixed connector pin; this record takes that board chain from the Kiss record, which carries the same board and derived it from its own sheets. "
	"The function on each pin is read from Frontier's own A5 lamp driver schematic (W-1182-29c) and plug-connector sheet (W-1187-25c), which agree pin for pin."
)


def playfields_below(name: str) -> int:
	"""On how many playfields' wired undersides the socket of position ``name`` is seen; at least one, or the lamp is unproven."""
	seen = {MACHINES[check["page"]] for check in PHOTO_SEED["positions"][name]["checks"] if check.get("page") in MACHINES}
	if not seen:
		raise SystemExit(f"no photograph shows the socket of {name}")
	return len(seen)


def light_note(public: int) -> str:
	if public in BUMPER_LAMPS:
		return (
			f"Its placement is the centre of the {BUMPER_LAMPS[public][1]} thumper bumper, whose cap it lights: a photograph of a machine in its lamp test shows all three caps lit from inside, and photographs of two bare boards confirm the bumper's centre."
		)
	below = playfields_below(f"lamp.{public}")
	seen = f"the wired underside{'s' if below > 1 else ''} of {('one playfield', 'two playfields', 'three playfields')[below - 1]} show{'' if below > 1 else 's'}"
	if public == 59:
		return (
			f"It is the apron's credit window. It has no insert: its socket stands in a drilled hole of the wood under the apron, which {seen}, and a photograph of a machine in its lamp test shows it burning there. The placement is that hole. "
			f"The retained table's light L59 lies outside the playfield, at raw ({LAMP_LIGHTS['L59']['raw_x']}, {LAMP_LIGHTS['L59']['raw_y']})."
		)
	text = f"Its placement is the centre of {LAMP_ART[public]}, measured on the table's scan of a bare playfield; photographs of two bare boards confirm the insert, and {seen} its lamp socket there."
	if public == 43:
		return text + " The retained table has no light L43 and its binding for 43 is commented out; it binds the back box SHOOT AGAIN (11) to a playfield light L11 instead."
	if public in SWAPPED_SIDE:
		other, comment = SWAPPED_SIDE[public]
		return text + (
			f" The retained table binds Lights({public}) to its light L{public}, which lies on the insert of lamp {other}, on the opposite side, and the script comments the binding {comment}. "
			"That contradicts the factory sheets and the ROM and is a defect in the table that this record does not follow."
		)
	return text + f" The retained table's light L{public} lies on the same insert."


def lamp_output(public: int) -> dict:
	label, connection, wire, printed = LAMPS[public]
	device_id = f"lamp.{slug(label)}"
	notes = [f'Connector pin {connection}, printed "{printed}" on the lamp driver sheet.']
	physical: dict = {}
	if public in BACKBOX_LAMPS:
		physical["location"] = "backglass"
		notes.append("The A5 J2 connector goes to the back box, and the plug-connector sheet's A1 insert lamp column labels this line, so it is a back box lamp with no playfield position. " + CAPTION_NOTE)
		if public == 11:
			notes.append("It is the backglass Shoot Again; the playfield SAME PLAYER S.A. insert is public 43. The retained script binds Lights(11) to a playfield light L11 above the apron, a defect in the table.")
		if public in (13, 27, 29, 45, 61):
			notes.append(f"The retained script leaves Lights({public}) commented out.")
	else:
		physical["location"] = "playfield (apron credit window)" if public == 59 else "playfield"
		if public in J2_PLAYFIELD:
			notes.append(
				"Its pin is on A5 J2, the back box connector, but the function is a playfield lamp: the plug-connector sheet's Table B routes this pin on through the panel-to-back-cab plug to the playfield, "
				f"and the A1 insert column leaves it unlabelled. The playfield wiring sheet W-1192-25c lists the same pin and wire with the stale name {J2_PLAYFIELD[public]}, a feature Frontier does not have; this record follows the lamp driver and plug-connector sheets, which the ROM supports."
			)
		if public == 30:
			notes.append(
				"The sheets disagree on its wire: the plug-connector sheet's A5 J2 block (pin 20, wire 98) and its A1 insert lamp column (wire 98 on A5J2-20) print 98, while the same sheet's Table B (A5J2-20 to plug pin 5, wire 35) "
				"and the separate playfield wiring sheet W-1192-25c (wire 35 on A5J2-20) print 35. The drive wire follows the two tables that agree, 35; the disagreement changes no lamp, and both readings stay in the excerpts."
			)
		if public == 43:
			notes.append("It is the playfield shoot-again insert, distinct from the backglass SHOOT AGAIN on public 11.")
		notes.append(light_note(public))
	if public in RUNTIME_LAMP_NOTES:
		notes.append(RUNTIME_LAMP_NOTES[public])
	notes.append(LAMP_CHAIN)
	physical["notes"] = " ".join(notes)
	wiring = {"board": "Lamp driver A5 (AS-2518-23)", "drive_connection": connection}
	if wire:
		wiring["drive_wire"] = wire
	sources = [S_SCHEMATIC, S_RUNTIME]
	if public not in BACKBOX_LAMPS:
		physical["quantity"] = 1
		sources.extend([S_TABLE] if public in (43, 59) else [S_SCRIPT, S_TABLE])
	item = {
		"id": device_id,
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": public},
		"aliases": aliases(("pinmame.lamp", public), ("manual.address", connection)),
		"availability": "used",
		"physical": physical,
		"wiring": wiring,
	}
	if public in BACKBOX_LAMPS:
		item["roles"] = ["cabinet.backglass"]
		item["provenance"] = prov("validated", S_SCHEMATIC, S_MANUAL, S_RUNTIME)
		item["spatial"] = not_applicable("cabinet_or_service", S_SCHEMATIC, S_MANUAL)
		return item
	item["provenance"] = prov("validated", *sources)
	spot = f"{device_id}.emitter"
	if public in BUMPER_LAMPS:
		place = confirmed(spot, "emitter", BUMPER_LAMPS[public][0], S_MANUAL, S_LIT)
	else:
		place = measured(spot, "emitter", f"lamp.{public}")
		if public == 59:
			place["provenance"]["source_refs"].append(S_LIT)
	item["spatial"] = located("observed", place)
	return item


ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


# What proves that each illumination position holds a socket, and is not only a hole: the photograph, which
# must be one that checks the position, and what stands there on it.
SOCKET_EVIDENCE = {
	"gi.rear-left": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.rear-right": {"under-a": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.rear-left-corner": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.rear-right-corner": {"under-j": "a lamp socket over the hole"},
	"gi.left-guide-rear": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.left-guide-front": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.a-lane-outer": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.a-b-lane-divider": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.b-c-lane-divider": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.c-lane-outer": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.right-guide": {"under-a": "a lamp socket over the hole", "under-d": "a lamp socket over the hole", "under-e": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.in-line-targets": {"under-a": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.saucer-lane": {"under-c": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.left-wall": {"under-a": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.side-targets-rear": {"under-a": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.side-targets-front": {"under-a": "a lamp socket over the hole", "under-j": "a lamp socket over the hole"},
	"gi.left-side-rear": {"under-a": "a lamp socket over the hole"},
	"gi.left-side-front": {"under-a": "a lamp socket over the hole"},
	"gi.right-side": {"under-a": "a lamp socket over the hole"},
	"gi.left-slingshot-rear": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole"},
	"gi.left-slingshot-front": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole"},
	"gi.right-slingshot-rear": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole"},
	"gi.right-slingshot-front": {"under-a": "a lamp socket over the hole", "under-c": "a lamp socket over the hole"},
	"gi.left-target": {"under-j": "a lamp socket standing in the rear end of the slot"},
	"gi.saucer-rollover-button": {"under-a": "a lamp socket on a bracket pointing into the hole", "under-d": "a lamp socket on a bracket pointing into the hole", "under-j": "a lamp socket on a bracket pointing into the hole, with its bulb"},
}


def socket(name: str) -> dict:
	"""The placement of illumination position ``name``: a measured hole counts as a socket only when a photograph that checks it shows one there."""
	seen = SOCKET_EVIDENCE.get(name, {})
	checks = {check.get("page") for check in PHOTO_SEED["positions"][name]["checks"]}
	if not set(seen) <= checks:
		raise SystemExit(f"{name}: its socket evidence names photographs that do not check it: {sorted(set(seen) - checks)}")
	item = measured(f"gi.general-illumination.{name.removeprefix('gi.')}", "emitter", name)
	if not seen:
		item["provenance"]["status"] = "observed"
	return item


def general_illumination() -> dict:
	sockets = [socket(name) for name in sorted(PHOTO_SEED["positions"]) if name.startswith("gi.")]
	return {
		"id": "gi.general-illumination",
		"label": "General illumination",
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": 1},
		"aliases": [],
		"availability": "used",
		"physical": {
			"part_number": "E-125-22", "location": "Playfield", "quantity": len(sockets),
			"notes": (
				f"The playfield's #44 bulbs outside the lamp matrix. {ILLUMINATION_NOTE} The playfield wiring sheet draws one \"GEN. ILLUM.\" lamp symbol for the whole string and prints no count, so the {len(sockets)} bulbs are counted on photographs of wired undersides. "
				f"{len(sockets) - 2} of them stand in drilled holes, and the retained table models a bulb at each of these. The other two have no hole of their own: one stands in the rear end of the left target's slot, and one on a bracket points into the hole of the saucer rollover button, which it lights. "
				"The matrix has no lamp for either place: every one of its circuits has its own insert, bumper or window. The table has an unbound light, L48, on the button and nothing at the left target's slot. The thumper bumper caps have their own lamp circuits, 10, 26 and 42."
			),
		},
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-8, A2J1-5", "power_wire": "10 (A2J1-8), 70 (A2J1-5)",
			"return_connection": "A2J1-2, A2J1-1", "return_wire": "40 (A2J1-2), 50 (A2J1-1)", "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATIC, *PHOTO_SOURCES.values(), S_LIT, S_LIT_STAR, S_TABLE, S_PROFILE),
		"spatial": located("validated" if all(item["provenance"]["status"] == "validated" for item in sockets) else "observed", *sockets),
	}


# The sheet leaves the count of each back box string blank and only one photograph shows bulbs, so neither carries a quantity.
BACKBOX_COUNT = (
	"The A1 insert block of the plug-connector sheet draws each of the two back box strings as one lamp symbol with blank count parentheses, and joins the two feeds and the two returns at junction dots, so the strings are in parallel. "
	"One photograph of an open back box shows fourteen burning bulbs outside the caption shields and seven dark places that may be missing or dead bulbs, so no count is recorded. Both strings are on together whenever the machine is on, and how the bulbs divide between them changes nothing a player sees."
)
GI_STRINGS = (
	("back-box-first", "Back box general illumination, first string", 2, None, "Back box insert A1", "cabinet.backglass", "A2J3-11", "10", "A2J3-2", "50", BACKBOX_COUNT),
	("back-box-second", "Back box general illumination, second string", 3, None, "Back box insert A1", "cabinet.backglass", "A2J3-10", "70", "A2J3-1", "40", BACKBOX_COUNT),
	("coin-door", "Coin door general illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-1", "38", "A2J2-5", "41",
		"The cabinet wiring sheet W-1186-6c, which Bally bound into Frontier's schematics, draws three lamps in parallel between these two pins, on the GEN. ILL. BUS, and Frontier's own plug-connector sheet names the two pins GEN. ILL. BUSS and GEN. ILL. RET."),
)


def illumination_string(name: str, label: str, device: int, quantity: int | None, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
	physical: dict = {"location": location, "notes": f"{drawn} {ILLUMINATION_NOTE}"}
	if quantity:
		physical["quantity"] = quantity
	return {
		"id": f"gi.{name}",
		"label": label,
		"kind": "gi",
		"binding": {"group": "physical.output.gi", "device": device},
		"aliases": [],
		"availability": "used",
		"roles": [role],
		"physical": physical,
		"wiring": {
			"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac",
		},
		"provenance": prov("validated", S_SCHEMATIC, *((S_BACK_BOX,) if role == "cabinet.backglass" else ()), S_PROFILE),
		"spatial": not_applicable("cabinet_or_service", S_SCHEMATIC),
	}


def all_outputs() -> list[dict]:
	items = [coil_output(address) for address in sorted(COILS)]
	items.append(general_illumination())
	items.extend(illumination_string(*row) for row in GI_STRINGS)
	items.extend(unused_coil(address) for address in (*UNUSED_MOMENTARY, 20))
	items.extend([flipper_state_output(45, "right"), flipper_output(46, "right"), flipper_state_output(47, "left"), flipper_output(48, "left")])
	items.extend(lamp_output(public) for public in sorted(LAMPS))
	items.sort(key=lambda item: (item["binding"]["group"], item["binding"]["device"]))
	return items


# ----------------------------------------------------------------------------------------------
# Mechanisms, relationships, displays, drivers, sources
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
			"mechanism.outhole", "Outhole and shooter feed", "kicker", ["device.outhole-kicker"], [sid(8)],
			"Frontier is a one-ball game with no trough: the ball drains into the outhole below the flippers, closing switch 8, and the outhole kicker (public 7) serves it to the shooter alley, where the player launches it with the plunger. "
			"The ROM adds the bonus when the ball enters the outhole and fires both drop-target resets (8, 9) with the kick; a credit with the ball in the outhole starts the game, kicks the ball, fires both resets and the saucer kicker (10) in the same step.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.in-line-drop-targets", "Three in-line drop targets and the grizzly target", "drop_target_bank", ["device.in-line-drop-target-reset"], [sid(23), sid(22), sid(21), sid(24)],
			"Three drop targets standing one behind the other along the left orbit, the 1st (switch 23) at the front to the 3rd (switch 21) at the rear, with the grizzly stand-up target (switch 24) beyond them at the end of the orbit; the ball reaches each only once the ones in front of it are down. "
			"The manual says any of them opens the gate; the first lights the spinner for 1,000, the second the Frontier 2X, the third the Frontier 3X and the grizzly target's values, and the grizzly target the Frontier 4X and 30,000. "
			"Completing the bank does not reset it: the ROM fires the shared reset coil (public 8) at power-on, at game start and at each drain.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="NO-26-1900"),
		mechanism(
			"mechanism.right-side-drop-targets", "Right-side three-bank drop targets", "drop_target_bank", ["device.right-drop-target-reset"], [sid(33), sid(34), sid(35)],
			"Three drop targets on the right side, bottom (switch 33), middle (34) and top (35), each scoring 500. Knocking all three down makes the ROM fire the shared reset coil (public 9) at once and steps the award: the Den of Predators 2X, then 3X, then 4X with the drop-target special lite, then a replay each time (manual). "
			"The outlane specials light with the second completion (option S14 on) or the third (S14 off). The ROM also fires the reset at power-on, at game start and at each drain.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="NO-26-1900"),
		mechanism(
			"mechanism.saucer", "Saucer", "kicker", ["device.saucer-kicker"], [sid(12)],
			"A saucer at the lower end of the upper-right lane. It collects the Frontier bonus (multiplied by any lit Frontier multiplier, per the manual) and the ROM kicks the ball out (public 10) straight up the lane, past the star rollover (25) and through the gate into the arch, as the manual's eject-saucer drawing shows.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="AO-27-1300"),
		mechanism(
			"mechanism.saucer-lane-gate", "Saucer lane gate", "gate", ["device.gate"], [sid(25)],
			"A gate at the top of the upper-right lane, where it meets the arch. The ROM holds its coil (public 17, a continuous output) on to open it: in play from the first in-line target until the ball rolled over the saucer rollover (25), or until the drain. Option S24 keeps an open gate for the next ball. "
			"On the production ROM adding a player leaves it open; the frontieg Gate Fix ROM closes it then. The known-working table models it as an invisible one-way gate held open while 17 is on.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="GO-36-6900"),
		mechanism(
			"mechanism.thumper-bumpers", "Three thumper bumpers", "other",
			["device.left-thumper-bumper", "device.right-thumper-bumper", "device.bottom-thumper-bumper"], [sid(40), sid(39), sid(38)],
			"Two bumpers in the upper middle (left and right) and one below them in the centre. Each skirt switch makes the ROM fire its own coil: 40 fires 11, 39 fires 12 and 38 fires 13. The A, B and C lanes and their targets light the left, bottom and right bumper lamps (10, 26, 42), which the manual says score 1,000.",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="AN-26-1200"),
		mechanism(
			"mechanism.slingshots", "Two slingshots", "other", ["device.left-slingshot", "device.right-slingshot"], [sid(37), sid(36)],
			"The pair above the flippers: switch 37 makes the ROM fire the left slingshot (14) and switch 36 the right (15).",
			S_MANUAL, S_SCRIPT, S_RUNTIME, part="AO-26-1200"),
		mechanism(
			"mechanism.spinner", "Spinner", "other", [], [sid(27)],
			"A spinner right of centre below the saucer lane whose switch closes once per rotation: 10 a closure, or 1,000 once the first in-line target has lit the spinner lamp (40).",
			S_MANUAL, S_SCRIPT, S_RUNTIME),
		mechanism(
			"mechanism.flippers", "Two flippers", "other", ["device.left-flipper", "device.right-flipper", "device.k1-relay-flipper-enable"],
			["switch.left-flipper-button", "switch.right-flipper-button"],
			"Two flippers, each fired by its cabinet button. The K1 relay (public 19) switches the flipper circuits: it is raised from game start to game over and dropped by a tilt.",
			S_MANUAL, S_SCHEMATIC, S_SCRIPT, S_RUNTIME, part="AQ-25-500/34-4500"),
	]


def relationships() -> list[dict]:
	items = [
		("rel.left-slingshot", "direct", sid(37), "device.left-slingshot"),
		("rel.right-slingshot", "direct", sid(36), "device.right-slingshot"),
		("rel.left-thumper-bumper", "direct", sid(40), "device.left-thumper-bumper"),
		("rel.right-thumper-bumper", "direct", sid(39), "device.right-thumper-bumper"),
		("rel.bottom-thumper-bumper", "direct", sid(38), "device.bottom-thumper-bumper"),
		("rel.saucer", "pulse", sid(12), "device.saucer-kicker"),
		("rel.outhole", "pulse", sid(8), "device.outhole-kicker"),
		("rel.left-flipper", "relay_gated", "switch.left-flipper-button", "device.left-flipper"),
		("rel.right-flipper", "relay_gated", "switch.right-flipper-button", "device.right-flipper"),
	]
	return [{"id": rid, "kind": kind, "source": source, "destination": destination, "provenance": prov("validated", S_MANUAL, S_RUNTIME)} for rid, kind, source, destination in items]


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
		"id": "display.ball-in-play-match", "label": "Match and ball in play, two digits", "kind": "segment", "controller_index": 5, "segment_start": 38, "width": 2,
		"provenance": prov("validated", *refs), "spatial": not_applicable("cabinet_or_service", S_CORE, S_MANUAL),
	})
	return items


def drivers() -> list[dict]:
	return [
		{"id": "frontier", "description": "Frontier", "year": "1980", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "The 1980 production ROM set (U1 819-08_1.716, U2 819-07_2.716, U6 720-40_6.732, sound 819-09_4.716) and the reference for this definition: GEN_BY35, seven-digit displays (dispBy7), FLIP_SW(FLIP_L), lampCol 0, sound board SNDBRD_BY51."},
		{"id": "frontiea", "clone_of": "frontier", "description": "Frontier (Free Play)", "year": "2004", "manufacturer": "Bally / Oliver", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A 2004 Bally/Oliver free-play ROM (rev. 1) for the production hardware, replacing U2 and U6 with frnt2732.u2 and 7406fn.u6. Its info.txt enables free play when option switches S25 and S26 are both on, which on the production ROM set the maximum credits to 40. Its retained solenoid test fires the same thirteen outputs in the same order and publishes the same sixty lamps as the production set."},
		{"id": "frontieg", "clone_of": "frontier", "description": "Frontier (Gate Fix)", "year": "2011", "manufacturer": "Bally / Scott", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "A 2011 patch of the production U6 (720-40_6g.732) for the same hardware. PinMAME's source quotes the patch, and applying it to the retained production U6 gives the SHA-1 PinMAME lists; the new code sets the U11 PIA port B bit that PinMAME publishes as output 17, closing the gate when a game starts or a player is added. The authorized ROM library holds no frontieg set, so it was not run."},
	]


def excerpt_entries(source_id: str) -> list[dict]:
	seed = json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))
	entries = []
	for item in seed["excerpts"]:
		if item["source"] != source_id:
			continue
		path = ROOT / EXCERPT_DIR / f"{item['name']}.md"
		entry = {
			"id": f"excerpt.frontier.{item['name']}",
			"locator": item["locator"],
			"path": f"{EXCERPT_DIR}/{item['name']}.md",
			"sha256": file_sha256(path),
			"method": item.get("method", "manual"),
			"transcribed_by": item.get("transcribed_by", "curator, read from the rendered page"),
			"reviewed": True,
		}
		if item.get("image_derivation"):
			image = ROOT / EXCERPT_DIR / f"{item['name']}.webp"
			entry["image"] = f"{EXCERPT_DIR}/{item['name']}.webp"
			entry["image_sha256"] = file_sha256(image)
			entry["image_derivation"] = item["image_derivation"]
		entries.append(entry)
	return entries


PHOTO_FOLDER = "by-machine/bally.frontier.1980"
TOPICS = "https://pinside.com/pinball/forum/topic/"
# topic -> who posted the photographs
CUSTOM, ORIGINAL, LED = (
	("bally-frontier-restoration-and-custom-artwork", "Pinside user Tbgolfen"),
	("bally-frontier-full-restoration-playfield-backglass-and-others", "Pinside user pabloshootagain"),
	("bally-frontier-fully-populated-playfield-with-leds", "Pinside user bigdaddy1"),
)


def pinside(topic: tuple[str, str], post: int, acquired: str, name: str, digest: str | None, size: str, locator: str) -> tuple:
	return f"{TOPICS}{topic[0]}#post-{post}", acquired, f"pinside/{name}.jpg", topic[1], digest, f"Pinside forum photo of {size}: {locator}"


# source record -> (page, download time, file, attribution, digest unless a seed carries it, what it shows)
PHOTO_RECORDS = {
	PHOTO_SOURCES["board-a"]: pinside(CUSTOM, 3132465, "2026-12-24T14:15:48Z", "pinside_forum_3132465_6f8f60152af2", None, "1537x2048", "a new, bare playfield board from above, after its clear coat was sanded, with every cut-out, insert and drilled hole and no parts."),
	PHOTO_SOURCES["board-b"]: pinside(CUSTOM, 3112850, "2026-12-24T14:15:36Z", "pinside_forum_3112850_f38aac41b60b", None, "1537x2048", "the same bare board from its rear."),
	PHOTO_SOURCES["board-c"]: pinside(CUSTOM, 3112850, "2026-12-24T14:15:34Z", "pinside_forum_3112850_cc8b8f54eca1", None, "1537x2048", "the same bare board from its front."),
	PHOTO_SOURCES["board-d"]: pinside(ORIGINAL, 3111724, "2026-12-24T14:55:28Z", "pinside_forum_3111724_9d747d8ffa09", None, "1536x2048", "the bare board of another owner's restoration, from above."),
	PHOTO_SOURCES["under-a"]: pinside(CUSTOM, 3151676, "2026-12-24T14:15:59Z", "pinside_forum_3151676_281f44b1a099", None, "1537x2048", "the first restored board from below, with its lamp sockets and wire harness fitted."),
	PHOTO_SOURCES["under-d"]: pinside(CUSTOM, 3150226, "2026-12-24T14:15:55Z", "pinside_forum_3150226_6012b0de21c2", None, "1537x2048", "the rear of the same underside while its sockets were being fitted."),
	PHOTO_SOURCES["under-e"]: pinside(CUSTOM, 3150226, "2026-12-24T14:15:57Z", "pinside_forum_3150226_7e62bf4f6da4", None, "1537x2048", "the rear right part of the same underside at that stage."),
	PHOTO_SOURCES["under-j"]: pinside(CUSTOM, 3112497, "2026-12-24T14:15:32Z", "pinside_forum_3112497_ac791ec3b1ee", None, "1537x2048", "the rear of the same owner's old playfield from below, wired as it came out of the machine."),
	PHOTO_SOURCES["under-k"]: pinside(CUSTOM, 3112497, "2026-12-24T14:15:29Z", "pinside_forum_3112497_64a97615debe", None, "1537x2048", "the same old playfield from below, whole and partly stripped, its panel tilt taken off."),
	PHOTO_SOURCES["under-c"]: pinside(LED, 5044541, "2026-12-24T14:17:18Z", "pinside_market_78913_5_ee54b9642af7", None, "1050x1400", "the whole wired underside of another machine's playfield, its front at the top."),
	S_LIT: pinside(LED, 5044541, "2026-12-24T14:17:20Z", "pinside_market_78913_6_43ee140b2cf4", "dffe4ab9073fd4018d1563458b6b9fc67b9ca1da19cbb19403670820c92716ec", "1050x1400", "the same machine in the dark with every controlled lamp lit: all inserts, the three thumper bumper caps and the apron's credit window."),
	S_LIT_STAR: pinside(LED, 5044541, "2026-12-24T14:17:12Z", "pinside_market_78913_1_2a3d71d26077", "02fa265381e570b325bfc5e719f0c4bd9fe92c8e286d7b4e84e8dcc92ef6ec55", "1400x1050", "the rear of the same machine with its general illumination on: the saucer rollover button glows while the matrix lamps are off."),
	S_ASSEMBLED: pinside(ORIGINAL, 3111724, "2026-12-24T14:55:31Z", "pinside_forum_3111724_1e289385bf97", "81457fd28d06c6bd3287bc134577091d7954f01eba583522eb401b6af1c3afe6", "1536x2048", "the other owner's playfield from above, lamps off, with the spinner on its bracket between two posts and the gate's housing between two more."),
	S_BACK_BOX: ("https://www.ipdb.org/images/959/image-12.jpg", "2026-12-24T12:41:00Z", "ipdb/image-12.jpg", "Contributor to the Internet Pinball Database", "8f39261df7ef24191fafa5e4877eb4422d3031b1c7de89492cf993f8fb8372ff",
		"IPDB photo of a machine's open back box with its light board lit."),
}


def photo_sources() -> list[dict]:
	register = {PHOTO_SOURCES[page]: PHOTO_SEED["pages"][page]["image"] for page in PHOTO_SOURCES}
	items = []
	for source_id, (uri, acquired, path, attribution, digest, locator) in PHOTO_RECORDS.items():
		if source_id in register:
			if register[source_id]["path"] != f"{PHOTO_FOLDER}/{path}":
				raise SystemExit(f"{source_id}: the source record and the photo register name different files")
			digest = register[source_id]["sha256"]
			locator += " The pixel reads and the fit are in tools/seeds/bally/frontier-1980-photo-register.json."
		items.append({
			"id": source_id, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": digest, "original_filename": path.rsplit("/", 1)[-1],
			"locator": f"{locator} Retained as external:pinmame-manuals/{PHOTO_FOLDER}/{path}.",
			"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution,
		})
	return items


def sources() -> list[dict]:
	return [
		{"id": S_CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "PinmameGetGames entries frontier, frontiea and frontieg (the last two clones of frontier)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "src/wpc/by35games.c lines 23-26 (dispBy7 layout), 32-38 (INITGAME, INITGAME2 with BY35GD_NOSOUNDE) and 906-941 (frontier, frontieg with the quoted rec.games.pinball U6 patch, frontiea: INITGAME2 GEN_BY35, dispBy7, FLIP_SW(FLIP_L), lampCol 0, SNDBRD_BY51, machine by35_mBY35_51S); src/wpc/by35.h BY35_COMPORTS (option-switch defaults: S20 and S21 on); src/wpc/by35.c (memory map with the U11 PIA at 0x0090-0x0093, pia1b_w publishing port B bits 4-7 inverted as solenoids 17-20, by35_lampStrobe, core_updateSw(core_getSol(19))); src/wpc/core.c core_updateSw (flipper column and the synthetic flipper pairs 45/46 and 47/48), the flipMask set-up and core_swSeq2m (public n = matrix index n + 7, so 81-88 are column 11); src/wpc/core.h sLRFlipPow 45, sLRFlip 46, sLLFlipPow 47, sLLFlip 48, CORE_LRFLIPSOLBITS and CORE_LLFLIPSOLBITS, and the flipper-column bits CORE_SWLRFLIPEOSBIT to CORE_SWULFLIPBUTBIT; src/wpc/driver.c line 242",
		 "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": S_PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PINMAME_REVISION, "acquired_at": PINMAME_COMMITTED_AT,
		 "locator": "Controller profile pinmame.by35: public ranges for switches (-7..-5, 1..48, 81..88), option switches 1..32, solenoids 1..15, 17..20 and 45..48, and lamps; momentary address = selector + 1, continuous outputs at 17-20; the synthetic flipper pairs 45/46 and 47/48, whose 45 and 47 publish meaningful duplicate state; the generic flipper column at 81-88",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors"},
		{"id": S_IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=959", "acquired_at": IPDB_ACQUIRED_AT,
		 "sha256": IPDB_SHA, "original_filename": "ipdb959.html",
		 "locator": "IPDB machine id 959: Frontier, Bally Manufacturing Corporation, project date May 19, 1980, manufactured November 1980, model number 1217 (the notes say Bally's documentation shows it without the usual -E), MPU Bally AS-2518-35, 1,850 units, 4 players; notable features 'Flippers (2), Pop bumpers (3), Slingshots (2), Standup targets (4), 3-bank drop targets (1), Spinning target (1), Kick-out hole (1), Star rollover (1), 3-in-line drop targets'; design George Christian, art Greg Freres, Margaret Hudson and Kevin O'Connor. Retained as the Internet Archive capture https://web.archive.org/web/20240204054501id_/https://www.ipdb.org/machine.cgi?id=959.",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database", "rights": "Rights not asserted; the retained copy is the page only, kept locally for curation"},
		{"id": S_MANUAL, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/bally.frontier.1980/Bally_1980_Frontier_Manual.pdf",
		 "sha256": MANUAL_SHA, "original_filename": "Bally_1980_Frontier_Manual.pdf", "source_id": "ipdb.959", "acquired_at": MANUAL_ACQUIRED_AT,
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": "37-page image-only scan of the Bally game #1217 Frontier installation and general game operation instructions (IPDB file Bally_1980_Frontier_Manual.pdf, fetched through https://web.archive.org/web/20180815004948id_/https://www.ipdb.org/files/959/Bally_1980_Frontier_Manual.pdf). PDF pages 4-8: installation, general operation, feature operation and scoring; 6: bookkeeping; 9-12: game adjustments; 17-18: self-diagnostic tests; 21: solenoid and switch identification; 22: Figure V switch and solenoid locations; 23-24: assembly adjustments and parts list; 37: vector drawing for the eject saucer.",
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_MANUAL)},
		{"id": S_SCHEMATIC, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/bally.frontier.1980/Bally_1980_Frontier_Schematic_Diagrams_paginated.pdf",
		 "sha256": SCHEMATIC_SHA, "original_filename": "Bally_1980_Frontier_Schematic_Diagrams_paginated.pdf", "source_id": "ipdb.959", "acquired_at": SCHEMATIC_ACQUIRED_AT,
		 "rights": "Copyright Bally Manufacturing Corporation; retained locally for curation and not redistributed",
		 "locator": "Ten scanned schematic sheets (IPDB file Bally_1980_Frontier_Schematic_Diagrams_paginated.pdf, fetched through https://web.archive.org/web/20180815004959id_/https://www.ipdb.org/files/959/Bally_1980_Frontier_Schematic_Diagrams_paginated.pdf). PDF page 1: cabinet wiring W-1186-6c; page 7: A5 lamp driver schematic W-1182-29c; page 8: plug connectors W-1187-25c marked FRONTIER; page 10: playfield wiring sheet SWITCH MATRIX W-1192-25c (PLAYFIELD A6).",
		 "license": "NOASSERTION", "attribution": "Bally Manufacturing Corporation; hosted by IPDB", "excerpts": excerpt_entries(S_SCHEMATIC)},
		{"id": S_LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/frontier-1980/library/Bally.vbs",
		 "sha256": LIBRARY_SHA, "acquired_at": LIBRARY_ACQUIRED_AT,
		 "locator": f"Bally.vbs (header 'Last Updated in VBS v3.61') and core.vbs (SHA-256 {CORE_VBS_SHA}), the VPinMAME libraries the table loads, copied from the local VPinMAME scripts folder: cabinet-switch constants, flipper key handlers and the flipper solenoid constants.",
		 "license": "NOASSERTION", "attribution": "VPinMAME contributors", "excerpts": excerpt_entries(S_LIBRARY)},
		{"id": S_SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/Frontier%20%28Bally%201980%29.vbs",
		 "revision": SCRIPT_REVISION, "sha256": SCRIPT_SHA, "known_working": True, "acquired_at": SCRIPT_COMMITTED_AT,
		 "locator": f"{SCRIPT_PATH}, bord's v2.0 with Thalamus's 2018 changes: cGameName frontier, SolCallback and flipper callbacks, trough, tilt and drop-target setup, switch handlers, lamp bindings and the option-switch form. The retained table embeds a script (SHA-256 {EMBEDDED_SCRIPT_SHA}) whose controller-facing lines match it apart from whitespace, sound calls, UseSolenoids (True against 2), the missing vpminit me, NoUpperRightFlipper and NoUpperLeftFlipper lines, and the position of the GameName block.",
		 "license": "NOASSERTION", "attribution": "bord, Thalamus and vpxtable_scripts contributors", "excerpts": excerpt_entries(S_SCRIPT)},
		{"id": S_TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/frontier-1980/source/Frontier (Bally 1980).vpx",
		 "sha256": SEED["table_sha256"], "original_filename": "Frontier (Bally 1980).vpx", "known_working": True, "acquired_at": TABLE_ACQUIRED_AT,
		 "locator": f"bord's table (\"Sept 2016\", \"Update to 2.0 March 2017\", saved by VP 10.2), retained with its backglass Frontier (Bally 1980).directb2s (SHA-256 {DIRECTB2S_SHA}). vpxtool git:v0.33.3 extraction, canonical manifest {SEED['extraction_manifest_sha256']} ({EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes); playfield bounds left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}, so normalized coordinates are x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g}. Switch, coil and flipper positions are the objects the script binds, and every lamp light and bulb primitive is listed with its bulb flags (see the geometry excerpt), frozen in tools/seeds/bally/frontier-1980-spatial.json. Its playfield image, Frontier PF.png, is a flat scan of a bare playfield that the table draws edge to edge, and is the frame of the photo register.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "bord, Thalamus and VPX contributors", "excerpts": excerpt_entries(S_TABLE)},
		{"id": S_RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": RUNTIME_ACQUIRED_AT,
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM with PinMAME's default option switches: the solenoid test of frontier and frontiea paired with its displayed numbers, the switch test over all forty matrix addresses, and gameplay, tilt and gate probes of frontier. Raw runs, scenarios, pinned display readings and hashes are listed in the summary; the frontiea ROM archive's info.txt is quoted in the knowledge note.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_OPTIONS, "kind": "rom_static_analysis", "uri": "internal:tools/seeds/bally/frontier-1980-option-switches.json", "revision": PINMAME_REVISION, "sha256": file_sha256(OPTION_SEED_PATH), "acquired_at": "2026-12-24T14:32:39Z",
		 "locator": "tools/frontier_option_switches.py over the frontier and frontiea ROM archives, whose SHA-256 it checks: every instruction that reads the RAM bytes holding option switches S17-S32 by address, with the bits it keeps, and none keeps S21, S22 or S29; and seven LibPinMAME runs of one whole game on frontier with chosen option switches (tools/harness-scenarios/by35/frontier-option-switches.json), compared step by step in scores, lamps and solenoids. acquired_at is when the result was generated.",
		 "license": "NOASSERTION", "attribution": "Local analysis and runs of the user-authorized ROM corpus; ROM bytes remain external"},
		{"id": S_CALLOUTS, "kind": "human_review", "uri": "internal:tools/seeds/bally/frontier-1980-callouts.json", "sha256": file_sha256(CALLOUT_SEED_PATH),
		 "locator": "2026-12-24 factory location-drawing callout check of the manual's Figure V (PDF 22), switch circles and solenoid squares checked as two pages: every number transcribed independently on tiles of the retained page render, per-page control and callout fits; a placement whose own callout lands within 0.07 normalized under both fits agrees with the drawing (tools/drawing_callouts.py). Reads and overlays are retained under review-artifacts with a pinned manifest.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors", "rights": "NOASSERTION"},
		*photo_sources(),
	]


def name_the_photographs(definition: dict, decisions: dict) -> None:
	"""Say what validates a placement whose callout lands beyond the limit."""
	failing = {pid for pid, decision in decisions["placements"].items() if not decision["agrees"]}
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			placements = (device.get("spatial") or {}).get("placements") or []
			for item in placements:
				if item["id"] not in failing or item["provenance"]["status"] != "validated":
					continue
				target = "this placement" if len(placements) == 1 else f"placement {item['id']}"
				old = f", so {target} stays validated."
				if old not in device["physical"]["notes"] or not any(ref in PHOTO_SOURCES.values() for ref in item["provenance"]["source_refs"]):
					raise SystemExit(f"{item['id']}: neither the drawing nor a photograph validates it")
				device["physical"]["notes"] = device["physical"]["notes"].replace(old, f"; the drawing therefore does not confirm {target}, which the photographs validate.")


def decide_projections(definition: dict) -> None:
	"""The two bank resets are disclosed projections of hidden coils, which the callout limit exempts."""
	for device in definition["outputs"]:
		for item in (device.get("spatial") or {}).get("placements") or []:
			if item["id"] in PROJECTIONS:
				targets, place = PROJECTIONS[item["id"]]
				if (item["x"], item["y"]) != mean_point(*targets) or not all(REGISTER["positions"][CHECKED[name]]["enclosed"] for name in targets):
					raise SystemExit(f"{item['id']} no longer stands on its checked targets")
				item["provenance"]["status"] = "validated"
				device["physical"]["notes"] += f" The placement is a documented projection onto {place}, which the photographs confirm."


def build_definition() -> dict:
	definition = _build_definition()
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.apply_to_definition(definition, seed, S_CALLOUTS)
	name_the_photographs(definition, decisions)
	decide_projections(definition)
	unvalidated = unvalidated_placements(definition)
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			spatial = device.get("spatial")
			if spatial and spatial["status"] != "not_applicable":
				spatial["status"] = "validated" if all(p["provenance"]["status"] == "validated" for p in spatial["placements"]) else "observed"
	if unvalidated:
		definition["coverage"]["status"] = "partial"
		definition["coverage"]["missing"] = ["spatial_placement"]
		definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
		definition["knowledge"]["status"] = "partial"
	return definition


def _build_definition() -> dict:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Frontier", "manufacturer": "Bally", "year": 1980, "kind": "physical_pinball",
			"ipdb_id": 959, "opdb_id": "GRwjq-MJwrd",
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
		"controller": {"platform": "pinmame.by35", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": all_inputs(),
		"outputs": all_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": sources(),
		"knowledge": {"path": "knowledge/bally/frontier-1980.md", "status": "complete"},
		"conflicts": [],
	}


def unvalidated_placements(definition: dict) -> list[str]:
	return sorted(
		item["id"]
		for collection in ("inputs", "outputs") for device in definition[collection]
		for item in (device.get("spatial") or {}).get("placements", []) if item["provenance"]["status"] != "validated"
	)


def build_report(definition: dict) -> tuple[dict, str]:
	seed = json.loads(CALLOUT_SEED_PATH.read_text(encoding="utf-8"))
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition))
	by_status: dict[str, int] = {}
	not_applicable_counts: dict[str, int] = {}
	unplaced = []
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			spatial = device.get("spatial")
			if spatial is None:
				if device.get("availability") == "used":
					unplaced.append(device["id"])
				continue
			if spatial["status"] == "not_applicable":
				not_applicable_counts[spatial["reason"]] = not_applicable_counts.get(spatial["reason"], 0) + 1
				continue
			for item in spatial["placements"]:
				by_status[item["provenance"]["status"]] = by_status.get(item["provenance"]["status"], 0) + 1
	unvalidated = unvalidated_placements(definition)
	promoted = definition["coverage"]["status"] == "author_ready"
	illumination = {key: item for key, item in sorted(REGISTER["positions"].items()) if key.startswith("gi.")}
	if set(illumination) != set(SOCKET_EVIDENCE):
		raise SystemExit("every illumination socket needs its evidence")
	offsets = lambda item: [check["offset"] for check in item["checks"]]
	largest = max(max(offsets(item)) for item in REGISTER["positions"].values())
	bulbs = {}
	for name, item in BULB_MESHES.items():
		point = (item["raw_x"] / BOUNDS["right"], item["raw_y"] / BOUNDS["bottom"])
		key = min(illumination, key=lambda key: playfield_register.distance(point, (illumination[key]["x"], illumination[key]["y"])))
		bulbs[key] = max(bulbs.get(key, 0.0), playfield_register.distance(point, (illumination[key]["x"], illumination[key]["y"])))
	unmodelled = sorted(set(illumination) - set(bulbs))
	report = {
		"format": "pinmame-spatial-audit" if promoted else "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": SEED["transformation"] + " Objects are frozen in tools/seeds/bally/frontier-1980-spatial.json.",
		"source_hashes": {
			"vpx_table_sha256": SEED["table_sha256"],
			"extraction_manifest_sha256": SEED["extraction_manifest_sha256"],
			"spatial_seed_sha256": file_sha256(SPATIAL_SEED_PATH),
			"photo_register_seed_sha256": file_sha256(PHOTO_SEED_PATH),
			"callout_seed_sha256": file_sha256(CALLOUT_SEED_PATH),
			"manual_sha256": MANUAL_SHA,
			"schematic_sha256": SCHEMATIC_SHA,
		},
		"placement_status_counts": dict(sorted(by_status.items())),
		"not_applicable_counts": dict(sorted(not_applicable_counts.items())),
		"callout_check": {
			"pages": {key: {"locator": seed["pages"][key]["locator"], "image_sha256": seed["pages"][key]["image"]["sha256"]} for key in sorted(seed["pages"])},
			"checked": len(decisions["placements"]),
			"validated": sum(1 for d in decisions["placements"].values() if d["agrees"]),
			"limit": decisions["limit"],
			"beyond_limit": {
				key: {"control_offset": decision["control_offset"], "callout_offset": decision["callout_offset"], "decided_by": "the photo register"}
				for key, decision in sorted(decisions["placements"].items()) if not decision["agrees"]
			},
			"excluded": seed["excluded_checks"],
		},
		"photo_register": {
			"rule": (
				"The retained table's playfield image is a flat scan of a bare playfield, drawn edge to edge, so its pixels are table coordinates and need no fit. Each photograph is fitted to that frame with a least-squares homography over at least "
				f"{playfield_register.MIN_CONTROLS} controls. Every check of a position must lie within {PHOTO_SEED['limit']} normalized, or generation fails, and a fit leaves out all controls within {playfield_register.HOLD_OUT} of the position it measures or checks. "
				"A position is enclosed when the remaining controls surround it both where it is measured and in at least one photograph that checks it; only enclosed positions validate a placement."
			),
			"limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"],
			"not_used_as_checks": PHOTO_SEED["not_used_as_checks"],
			"positions": {key: item for key, item in REGISTER["positions"].items() if not key.startswith("gi.")},
			"spinner": dict(zip(("distance_from_the_line_between_the_posts", "distance_from_its_middle"), (round(value, 4) for value in spinner_offset()))),
		},
		"general_illumination": {
			"device": "gi.general-illumination", "sockets": illumination, "socket_evidence": SOCKET_EVIDENCE, "open_holes": REGISTER["open_holes"],
			"table_bulb_primitives": {"count": len(BULB_MESHES), "largest_distance_to_a_socket": round(max(bulbs.values()), 4), "sockets_without_one": unmodelled},
		},
		"lamp_validation": (
			"Every playfield lamp but the three bumper cap lamps and the credit window is the centre of the insert whose printed art names the lamp's function, measured on the table's scan of a bare playfield; photographs of two bare boards confirm the insert and photographs of wired undersides its socket. "
			"The animal inserts are told apart by the scan's own pictures. The table's light of the same number lies on the same insert except for 12, 28, 44 and 60, which the table draws on the opposite side, and 43, which it lacks. Lamp 59 is the socket hole under the apron's credit window. Lamps 10, 26 and 42 light the bumper caps and are placed at the bumper centres."
		),
		"projection_disclosures": [
			{"devices": ["device.in-line-drop-target-reset"], "class": "hidden assembly projected onto the mean of the three in-line target positions sw21-sw23"},
			{"devices": ["device.right-drop-target-reset"], "class": "hidden assembly projected onto the right bank's middle target sw34"},
			{"devices": ["switch.30-point-rebound"], "class": "four parallel contacts on one address, one placement per rebound rubber wall"},
			{"devices": ["switch.right-slingshot", "switch.left-slingshot"], "class": "two parallel contacts on one address, one placement per contact at the hole its blade comes through"},
			{"devices": ["switch.tilt-panel-plumb-bob-and-ball-tilts"], "class": "the panel tilt alone, the one of its three contacts that sits under the playfield"},
			{"devices": [f"lamp.{slug(LAMPS[public][0])}" for public in sorted(BUMPER_LAMPS)], "class": "bumper cap lamps, placed at the bumper's centre"},
			{"devices": ["device.gate"], "class": "the middle between the two posts that carry the gate's housing"},
		],
		"unplaced_physical_devices": unplaced,
		"unvalidated_placements": unvalidated,
		"promotion_decision": (
			"Promoted: every placement is validated by the photo register or the factory drawing, apart from the two disclosed bank reset projections, and no used playfield device is unplaced."
			if promoted else
			"Not promotable: neither the factory drawing nor the photo register confirms the placements listed as unvalidated."
		),
	}
	check = report["callout_check"]
	table = lambda keys: [f"| `{key}` | {REGISTER['positions'][key]['x']} | {REGISTER['positions'][key]['y']} | {', '.join(str(value) for value in offsets(REGISTER['positions'][key]))} |" for key in keys]
	holes = REGISTER["open_holes"]
	lines = [
		"# Frontier (Bally 1980) spatial audit",
		"",
		f"Coverage: **{definition['coverage']['status']}**" + (f"; missing {', '.join(f'`{m}`' for m in definition['coverage']['missing'])}." if definition["coverage"]["missing"] else "."),
		"",
		f"The coordinate source is the retained `Frontier (Bally 1980).vpx` (bord v2.0) at SHA-256 `{SEED['table_sha256']}`, extracted with vpxtool git:v0.33.3 "
		f"({EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES:,} bytes, canonical manifest `{SEED['extraction_manifest_sha256']}`). Its bounds are `left=0 top=0 right={BOUNDS['right']:g} bottom={BOUNDS['bottom']:g}`, "
		f"so a coordinate taken from a table object is x/{BOUNDS['right']:g} and y/{BOUNDS['bottom']:g} rounded to six places. One measured on the table's playfield scan or on a photograph is rounded to three.",
		"",
		f"Placements by status: {', '.join(f'{count} {status}' for status, count in sorted(by_status.items()))}. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records "
		f"({', '.join(f'{count} {reason}' for reason, count in sorted(not_applicable_counts.items()))}).",
		"",
		"## Evidence decisions",
		"",
		"- Switch, coil and flipper placements are the objects the script binds, confirmed on photographs of bare boards by the register below, except the outhole and its kicker, the slingshot coils and contacts, the panel tilt and the gate, which are measured there, and the outer two side drop targets, which the factory drawing confirms.",
		f"- They were also compared with the manual's Figure V with `tools/drawing_callouts.py`: {check['validated']} of {check['checked']} checked placements land within {check['limit']} normalized of their own callout under both the control fit and the leave-one-out callout fit. Figure V prints solenoid self-test numbers in squares and switch numbers in circles, so the two are checked as separate pages of one image."
		+ (" The rest miss by more than the limit under one fit or the other, so the drawing does not confirm them (" + "; ".join(f"`{key}`, {max(item['control_offset'], item['callout_offset']):.3f}" for key, item in check["beyond_limit"].items()) + "); the photographs decide those." if check["beyond_limit"] else ""),
		"- Switch 1 has four parallel contacts; each has its own placement on its rubber wall (sw1a1-sw1a4), beside the hole its blade comes through.",
		"- Each slingshot has two leaf switches on one address, placed at the two holes behind the rubber. The panel tilt is placed; the plumb bob and ball tilt on the same address are in the cabinet.",
		f"- The spinner is the table's object, checked against the two posts that carry it: it lies {spinner_offset()[0]:.4f} from the line between them and {spinner_offset()[1]:.4f} from that line's middle.",
		"- The in-line drop-target reset is projected onto the mean of its three targets and the right-bank reset onto its middle target; both coils are hidden assemblies under their banks.",
		"- The gate (17) is placed in the middle between the two posts that carry its housing at the top of the saucer lane, where Figure V prints 11 with an arrow. The table's invisible gate Gate2 stands 0.05 away.",
		"- The thumper bumper lamps 10, 26 and 42 are placed at the bumpers' centres.",
		"- Back box lamps 11, 13, 27, 29, 45 and 61, the knocker, the coin lockout, the K1 relay, all other cabinet and service switches, the option switches, the displays and the synthetic flipper states 45 and 47 (virtual) take controlled `not_applicable` records.",
		"",
		"## Positions measured on photographs",
		"",
		f"The frame is the table's own playfield image, `Frontier PF.png`, a flat scan of a real bare playfield that the table draws edge to edge, apron wood included. Every position read on it must be confirmed on a photograph. {len(PHOTO_SOURCES)} photographs are fitted to it through the inserts, cut-outs and holes they share with it, and independent readers took the pixels without seeing any table or definition data.",
		"",
		"| Page | Photograph | Controls | Largest residual | Largest leave-one-out |",
		"| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in REGISTER["pages"].items()),
		"",
		f"The largest offset between a measured position and any of its checks is {largest}, against a limit of {PHOTO_SEED['limit']} normalized; generation fails beyond it. "
		+ ("Controls enclose every position but the panel tilt, both where it is measured and in a photograph that checks it." if all(usable(item) for item in REGISTER["positions"].values()) else "Controls do not enclose every position, which keeps the record partial."),
		"",
		"### The panel tilt",
		"",
		f"The panel tilt is accepted by the extrapolation rule of `docs/SPATIAL.md`. Photographs of two owners' playfields show the two screws of the switch, or their holes, {TILT_CLAIM['disagreement']} apart ({playfield_register.extrapolation_figures(TILT_CLAIM)}). "
		"The front right corner of the board, the only control in front of the switch, is outside the second photograph. Figure V prints its 07 there a little farther away than the callout limit, so the drawing does not decide it." if TILT_CLAIM else "The panel tilt is not confirmed.",
		"",
		"| Position | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*table(sorted(key for key in REGISTER["positions"] if not key.startswith(("gi.", "lamp.")))),
		"",
		"The lamps' inserts and sockets:",
		"",
		"| Position | x | y | Check offsets |",
		"| --- | ---: | ---: | --- |",
		*table(sorted((key for key in REGISTER["positions"] if key.startswith("lamp.")), key=lambda key: int(key[5:]))),
		"",
		*([f"{len(PHOTO_SEED['not_used_as_checks'])} reads were tried as checks and left out because they miss by more than the limit; each of these positions keeps other checks: "
		   + "; ".join(f"`{item['position']}` on `{item['page']}`, {item['offset']}" for item in PHOTO_SEED["not_used_as_checks"]) + ".", ""] if PHOTO_SEED["not_used_as_checks"] else []),
		"## General illumination",
		"",
		f"The playfield string `gi.general-illumination` has {len(illumination)} bulbs. The back box and coin door strings have their own devices and no playfield position.",
		"",
		"| Socket | x | y | Check offsets | What shows a socket there |",
		"| --- | ---: | ---: | --- | --- |",
		*(f"| `{key}` | {item['x']} | {item['y']} | {', '.join(str(value) for value in offsets(item))} | {'; '.join(f'{what} (`{page}`)' for page, what in SOCKET_EVIDENCE[key].items())} |" for key, item in illumination.items()),
		"",
		f"The table was not used to find these sockets, but it agrees: it models its illumination bulbs as {len(BULB_MESHES)} `BulbFil` and `BulbTop` primitives, and every one lies within {max(bulbs.values()):.4f} of one of {len(bulbs)} sockets. The {len(unmodelled)} it does not model are {' and '.join(f'`{key}`' for key in unmodelled)}, the two that have no hole of their own.",
		"",
		f"The inventory is closed from the wood's side. A reader listed the bare board's {len(holes)} round holes that are not inserts. {sum(1 for hole in holes if hole.get('position', '').startswith('gi.'))} are illumination sockets and "
		f"{sum(1 for hole in holes if not hole.get('position', 'gi.').startswith('gi.'))} are other positions of the register. The rest:",
		"",
		*(f"- {hole['part']}." for hole in holes if "part" in hole),
		"",
		"## Excluded objects",
		"",
		"- `L12`, `L28`, `L44` and `L60`: the table's lights for these lamps lie on the opposite side of the machine to the sheets and the ROM, so each checks the insert it really lies on and not its own lamp's.",
		"- `L11`: a playfield light the script binds to the back box SHOOT AGAIN. `L59` lies outside the playfield. `L48` is a light on the saucer rollover button that the script leaves unbound.",
		"- The `GI_<n>` and `Light8` lights and the bulb primitives: the table's general illumination, compared with the measured sockets above.",
		"- `Drain`, which the script uses for the outhole, lies in front of the outhole's cut-out in the wood, so switch 8 and the outhole kicker take the measured cut-out instead. `BallRelease` is a table helper in the shooter lane.",
		"",
	]
	if unvalidated:
		lines += ["## Unvalidated placements", "", *(f"- `{item}`" for item in unvalidated), ""]
	return report, chr(10).join(lines)


def build_knowledge() -> str:
	return KNOWLEDGE_SOURCE_PATH.read_text(encoding="utf-8")


def configured_vpx_sources_root() -> Path:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		raise SystemExit("PINMAME_VPX_SOURCES_ROOT is required to write or verify the retained Frontier extraction manifest")
	return Path(value).expanduser().resolve()


def verify_extraction(source_root: Path) -> str:
	extraction = source_root / EXTRACTION_RELATIVE_PATH
	digest = evidence_manifest.check_manifest(extraction, "frontier")
	manifest = json.loads((extraction / evidence_manifest.MANIFEST_FILENAME).read_text(encoding="utf-8"))
	identity = (len(manifest["files"]), sum(item["size"] for item in manifest["files"]), digest)
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise SystemExit(f"Frontier retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return digest


def shown(path: Path) -> str:
	return path.resolve().relative_to(ROOT).as_posix() if path.resolve().is_relative_to(ROOT) else str(path)


def inside(path: Path, directory: Path) -> bool:
	try:
		path.resolve().relative_to(directory.resolve())
	except ValueError:
		return False
	return True


def author_ready_refusal(explicit: Path | None, target: Path, definition: bytes, writing: bool) -> str | None:
	"""Why this run must not touch the author-ready tree, or None.

	Checked before anything is written or removed. A build that is not author ready is refused before
	this: demoting a definition is a reviewed change, never a side effect of regeneration. An explicit
	``--definition`` exists for test copies and may never point into ``machines/author-ready/``, and an
	author-ready definition whose bytes differ from the build is never overwritten.
	"""
	if explicit is not None and inside(explicit, AUTHOR_READY_DIR):
		return f"refusing: --definition {shown(explicit)} points into {shown(AUTHOR_READY_DIR)}; use a copy outside the author-ready tree"
	if explicit is not None and explicit.resolve() == PARTIAL_PATH.resolve():
		return f"refusing: --definition {shown(explicit)} is the path of the retired partial definition"
	if writing and target.exists() and target.read_bytes() != definition:
		return f"refusing to overwrite a changed author-ready definition: {shown(target)}"
	return None


def create_definition(path: Path, definition: bytes) -> bool:
	"""Publish a complete definition that does not exist yet, and return False if one does, even if it appeared since it was checked.

	The bytes go to a sibling file first. A hard link then gives them the final name in one step that fails
	when the name is taken, so an interrupted write leaves no definition and an existing one is untouched.
	"""
	if path.exists():
		return False
	path.parent.mkdir(parents=True, exist_ok=True)
	handle, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
	try:
		with os.fdopen(handle, "wb") as stream:
			stream.write(definition)
		os.link(name, path)
	except FileExistsError:
		return False
	finally:
		os.unlink(name)
	return True


def output_refusal(target: Path, others: dict[str, Path]) -> str | None:
	"""Why the note and report paths are unsafe, or None: they may not meet each other, the definition or the author-ready tree."""
	seen = {PARTIAL_PATH.resolve(): "the retired partial definition", AUTHOR_READY_PATH.resolve(): "the author-ready definition", target.resolve(): "the definition"}
	for option, path in others.items():
		if path.resolve() in seen:
			return f"refusing: {option} {shown(path)} is also the path of {seen[path.resolve()]}"
		if inside(path, AUTHOR_READY_DIR):
			return f"refusing: {option} {shown(path)} points into {shown(AUTHOR_READY_DIR)}, which holds definitions only"
		seen[path.resolve()] = option
	return None


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--definition", type=Path, default=None, help="definition path to check or write instead of the one its coverage status names (tests use a copy)")
	parser.add_argument("--knowledge", type=Path, default=KNOWLEDGE_PATH)
	parser.add_argument("--report-json", type=Path, default=REPORT_JSON_PATH)
	parser.add_argument("--report-md", type=Path, default=REPORT_MD_PATH)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="fail on drift; never write")
	mode.add_argument("--regenerate", action="store_true", help="rewrite the artifacts")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		digest = evidence_manifest.write_manifest(configured_vpx_sources_root() / EXTRACTION_RELATIVE_PATH, "frontier")
		print(f"Frontier extraction manifest written: {digest}")
		return 0
	if args.verify_extraction:
		print(f"Frontier retained extraction matches its pinned manifest identity: {verify_extraction(configured_vpx_sources_root())}")
		return 0
	built = build_definition()
	status = built["coverage"]["status"]
	target = args.definition or AUTHOR_READY_PATH
	definition = canonical_bytes(built)
	if status != "author_ready":
		print(f"refusing: this build is {status} ({', '.join(unvalidated_placements(built))}), and the knowledge note describes an author-ready record; demote it through a reviewed change that revises the note", file=sys.stderr)
		return 2
	refusal = author_ready_refusal(args.definition, target, definition, writing=args.regenerate)
	if refusal:
		print(refusal, file=sys.stderr)
		return 2
	if PARTIAL_PATH.exists():
		print(f"refusing: a partial definition of the machine exists at {shown(PARTIAL_PATH)}; this tool never deletes a definition, so remove it by hand", file=sys.stderr)
		return 2
	collision = output_refusal(target, {"--knowledge": args.knowledge, "--report-json": args.report_json, "--report-md": args.report_md})
	if collision:
		print(collision, file=sys.stderr)
		return 2
	note = build_knowledge().encode("utf-8")
	report, report_md = build_report(built)
	outputs = ((args.knowledge, note), (args.report_json, canonical_bytes(report)), (args.report_md, report_md.encode("utf-8")), (target, definition))
	if args.check:
		drifted = False
		for path, want in outputs:
			if not path.exists() or path.read_bytes() != want:
				print(f"canonical content mismatch: {path}", file=sys.stderr)
				drifted = True
		if drifted:
			return 1
		print("Frontier definition, knowledge note and spatial audit match the deterministic curator.")
		return 0
	if create_definition(target, definition):
		print(f"wrote {shown(target)}")
	elif target.read_bytes() != definition:
		print(f"refusing to overwrite an author-ready definition that changed during this run: {shown(target)}", file=sys.stderr)
		return 2
	else:
		print(f"unchanged {shown(target)}")
	for path, want in outputs[:-1]:
		if path.exists() and path.read_bytes() == want:
			print(f"unchanged {shown(path)}")
			continue
		write_bytes(path, want)
		print(f"wrote {shown(path)}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

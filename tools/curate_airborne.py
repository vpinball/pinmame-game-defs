"""Curate Capcom's Airborne (1996).

The record is built from committed inputs only: the manual tables transcribed under ``evidence/excerpts/capcom.airborne.1996``,
the ROM's own test readings in ``tools/seeds/capcom/airborne-1996-service-readings.json``, and the four spatial seeds that
``airborne_spatial`` resolves. Names, part numbers and wiring are parsed from those files, so a transcription and the record
cannot drift apart.

Everything is written only when every placement is settled; ``--check`` refuses any drift.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
for path in (ROOT / "src", TOOLS):
	if str(path) not in sys.path:
		sys.path.insert(0, str(path))

import airborne_spatial as spatial  # noqa: E402
import build_airborne_runtime_evidence as runtime  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402

MACHINE_ID = "capcom.airborne.1996"
DEFINITION_PATH = ROOT / "machines/author-ready/capcom/airborne-1996.json"
PARTIAL_PATH = ROOT / "machines/partial/capcom/airborne-1996.json"
SEED_PATH = ROOT / "tools/seeds/capcom/airborne-1996.json"
KNOWLEDGE_PATH = ROOT / "knowledge/capcom/airborne-1996.md"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/capcom/airborne-1996.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/capcom/airborne-1996.md"
EXCERPT_DIR = ROOT / "evidence/excerpts" / MACHINE_ID

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER = "controller-profile.pinmame-capcom"
IPDB = "ipdb.capcom.airborne.1996"
MANUAL = spatial.MANUAL
PRELIMINARY = "manual.capcom.airborne.1996.preliminary"
SCHEMATICS = "schematic.capcom.airborne.1996"
BULLETINS = "service-bulletins.capcom.airborne.1996"
TABLE = spatial.TABLE
SCRIPT = spatial.SCRIPT
EXTRACTION = "vpx-extraction.airborne-rc4"
LIBRARY = "vpm-script-library.capcom-vbs-3-61"
SERVICE = "service-diagnostic.airborne.abv106"
GAMEPLAY = "runtime.airborne.abv106-games"
CALLOUTS = "drawing-callouts.airborne-1996"
BOARD = spatial.BOARD
MACHINE_PHOTOS = spatial.MACHINE_PHOTOS

MANUAL_SHA256 = "f150a9137d732dff5b52068683a399cd83c9c8d55256a0e1c0ed32daa79c659e"
PRELIMINARY_SHA256 = "bfdb3347fc5b0d716c0086f8ffc86726f78d80bcda5ba6e7c961758da1e669fe"
SCHEMATICS_SHA256 = "fce21e69d75b3cd1aa2bb3d7116866814d6634a6178350193847a1ee6a521166"
IPDB_PAGE_SHA256 = "32ef45f794c2f6569d7b415ed89211470b0fff0c0956dde52a37d2c68e0985d7"
EXTERNAL_MANIFESTS = {
	"ipdb": "cfcd23b30d04ed13d7858800c1172cd8148e1f4f7e06a8f2fa5e5445736de3de",
	"pinside": "de2a31c8d5177876b2b589f1b5cbc27d538d56d7fb9b56eb21675cbb8af42d9f",
	"bulletins": "0de7a7e28103d164046a6f3b0da3f0ad424748774cd0205a0a912a3ab4222898",
}
VPM_CAPCOM_SHA256 = "03323ded224c5e67b0f7703978529889339e1fd7f73ebdd15002a4a6b794a95e"
TABLE_FILE = "01 RC 4 Airborne (Capcom 1996).vpx"
TABLE_SHA256 = "1ee0e0bfaf39c3a7c1d4f26425a64d061e22ff3a497c5c7b4b63946bdc2a466b"
SCRIPT_SHA256 = "60c0649e48503928995c84de00a9cb7023d61cec11466d32d2ec4facd9fc8eab"
EXTRACTION_RELATIVE_PATH = spatial.EXTRACTION
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("capcom/airborne-1996/extracted-vpxtool.manifest.json")
EXTRACTION_MANIFEST_SHA256 = "08a46402afcf7b7c2abb784f8704c4db699b50794fe19ef540c31f776d325059"
EXTRACTION_FILE_COUNT = 1822
EXTRACTION_TOTAL_BYTES = 69507807
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2162"

INPUT, SOLENOID, LAMP = "pinmame.input.switch", "pinmame.output.solenoid", "pinmame.output.lamp"

DRIVERS = {
	"abv106": (
		"identical",
		"Airborne 1.6, the catalog's root driver: INITGAMEFF(abv106, 3, ..., 0x0a7c6), so it alone publishes the ROM's flipper-enable byte as solenoid 51. "
		"The retained table and every harness run used it.",
	),
	"abv105": (
		"identical",
		"Airborne 1.5: plain INITGAME with the same game number 3, so the same switch mask and flippers, and the same second program ROM pair and sound ROMs; "
		"it publishes no solenoid 51. Not run here.",
	),
	"abv106r": (
		"compatible",
		"Airborne Redemption 1.6 (source comment 'Redemption Version 1.6I'): plain INITGAME, game number 4, whose mask and flippers equal game 3's, with a fifth sound "
		"ROM, u31_v11i.bin. It is firmware for the same machine set up to give tickets or tokens: the manual describes one playfield and one set of "
		"parts, a REDEMPTION menu 'not available in all versions of software', and a ticket notch switch at 14. PinMAME publishes no "
		"dispenser output. No solenoid 51. Not run here.",
	),
}

# --- Switches ----------------------------------------------------------------------------------------------------------
# address: (label, construction, roles)
SWITCHES: dict[int, tuple[str, str, list[str]]] = {
	1: ("Coin Chute 1", "other", ["cabinet.coin.1"]), 2: ("Coin Chute 2", "other", ["cabinet.coin.2"]),
	3: ("Coin Chute 3", "other", ["cabinet.coin.3"]), 4: ("Coin Chute 4", "other", ["cabinet.coin.4"]),
	5: ("Left Flipper Button", "button", ["flipper.lower.left.button"]), 6: ("Right Flipper Button", "button", ["flipper.lower.right.button"]),
	7: ("Start Button", "button", ["cabinet.start"]), 8: ("Coin Door Open", "other", ["cabinet.coin-door"]),
	9: ("Coin Door Slam Tilt", "tilt", ["cabinet.slam-tilt"]), 10: ("Tilt Bob", "tilt", ["cabinet.tilt"]),
	11: ("Buy-In Button", "button", ["cabinet.buy-in"]),
	25: ("Left Flipper EOS", "leaf", []), 26: ("Right Flipper EOS", "leaf", []), 27: ("Shooter Lane", "other", []),
	28: ("Outhole", "microswitch", []), 29: ("Ball Trough 1", "opto", []), 30: ("Ball Trough 2", "opto", []), 31: ("Ball Trough 3", "opto", []),
	33: ("Left Slingshot", "other", []), 34: ("Right Slingshot", "other", []), 35: ("Left Inlane", "other", []), 36: ("Left Outlane", "other", []),
	37: ("Right Inlane", "other", []), 38: ("Right Outlane", "other", []), 39: ("Left Outlane Lock", "opto", []),
	41: ("Center Ramp Standup Left", "microswitch", []), 42: ("Center Ramp Standup Center", "microswitch", []), 43: ("Center Ramp Standup Right", "microswitch", []),
	44: ("Left Jet Lane", "opto", []), 45: ("Right Jet Lane", "opto", []), 46: ("Jet Lock Back", "opto", []), 47: ("Jet Lock Front", "opto", []),
	49: ("Right Standup Top", "leaf", []), 50: ("Right Standup Bottom", "leaf", []),
	51: ("Drop Target R", "microswitch", []), 52: ("Drop Target I", "microswitch", []), 53: ("Drop Target A", "microswitch", []),
	54: ("Spinner", "microswitch", []), 55: ("Right Ramp", "microswitch", []), 56: ("Right Saucer Lock", "other", []), 57: ("Left Saucer Lock", "other", []),
	58: ("Drop Target W", "microswitch", []), 59: ("Drop Target O", "microswitch", []), 60: ("Drop Target H", "microswitch", []), 61: ("Drop Target S", "microswitch", []),
	62: ("Left Ramp Standup", "leaf", []), 63: ("Left Ramp Opto", "opto", []), 64: ("Tower Exit", "microswitch", []),
	65: ("Left Standup Top", "leaf", []), 66: ("Left Standup Bottom", "leaf", []), 67: ("Left Ramp Down", "microswitch", []),
	69: ("Top Lane J", "other", []), 70: ("Top Lane E", "other", []), 71: ("Top Lane T", "other", []), 72: ("Under Left Ramp", "opto", []),
	73: ("Left Center Ramp", "opto", []), 74: ("Right Center Ramp", "opto", []), 75: ("High Orbit", "other", []),
	78: ("Right Star Bumper", "leaf", []), 79: ("Left Star Bumper", "leaf", []), 80: ("Center Star Bumper", "leaf", []),
}
# Where a construction page overrules the switch table's own column.
PART_OVERRIDES = {64: "SW00134", 67: "SW00101", 75: None}
OPTOS = {29, 30, 31, 39, 44, 45, 46, 47, 63, 72, 73, 74}
PULSED = {1, 2, 3, 4, 33, 34, 41, 42, 43, 49, 50, 54, 62, 65, 66, 73, 74, 78, 79, 80}
SWITCH_NOTES = {
	1: "", 5: (
		"Under PinMAME a host presses this button through public 84: with keyboard handling off, core_updateSw copies the flipper column's left button bit into this switch every frame, "
		"so a direct write lasts at most one frame. Holding 84 fired 9 with 47 and 48."
	),
	6: (
		"Under PinMAME a host presses this button through public 82: with keyboard handling off, core_updateSw copies the flipper column's right button bit into this switch every frame, "
		"so a direct write lasts at most one frame. Holding 82 fired 10 with 45 and 46."
	),
	7: "With a credit and a full trough it starts the game: solenoids 2, 11 and 16 fire.",
	8: "Closed while the door is open. Capcom.vbs toggles it from the self-test key; the service menu opens with it.",
	9: "In a game it returned the ROM to its attract mode.",
	10: "The third touch tilted the game ('TILT!').",
	11: "The manual calls it the \"CONTINUE\" BUTTON; the ROM and the button's lamp say BUY IN. The retained table writes it from key 2.",
	27: "Closed while the ball rests in front of the plunger.",
	28: "Closed by the ball in the outhole; the ROM answers with solenoid 1.",
	29: "The last position to fill: the third ball back closes it last. In the harness the three balls were served from 31, 30 and 29 in that order.",
	31: "The position next to the trough's exit: its beam clears when solenoid 2 has served the ball.",
	33: "One public switch with two leaf contacts in parallel, one behind each end of the sling's rubber (33a and 33b in the manual).",
	34: "One public switch with two leaf contacts in parallel, one behind each end of the sling's rubber (34a and 34b in the manual).",
	36: "In the left outlane above the lock's door. Every closing fires 7, which opens the door.",
	38: "The outlane that solenoid 12's gate closes.",
	39: "The lock below the left outlane. Solenoid 7 opens the door and 6 kicks the ball back up.",
	44: "The left of the three lanes on top of the jet; it scores as the left loop.",
	45: "The right of the three lanes on top of the jet; it scores as the right loop.",
	46: "Where a second ball waits behind the one at 47; the ROM then starts the two-ball dogfight and fires 30.",
	47: "The ball held by the lock post. Solenoid 30 lets it go.",
	49: "Both right standups qualify the right outlane save: 12 is then held.", 50: "Both right standups qualify the right outlane save: 12 is then held.",
	55: "At the entrance of the right ramp. Passing it arms the injector: the next flipper press fires 29.",
	56: "In the upper right corner, at the end of the lane along the rear.", 57: "The ROM fired 8 every time 57 closed in the runs; the manual makes the saucer a lock after S-H-O-W.",
	58: "Completing S-H-O-W fires 11.", 51: "Completing A-I-R fires 16 and raises the left ramp with 19.",
	63: "At the top of the hinged left ramp. The ROM answers with 17.",
	64: (
		"The micro switch at the short exit beside the control tower. The switch table prints an opto pair for it; the level 3 ramp's parts list has a micro switch on a cable "
		"named SWITCH, TOWER, EXIT, wiring sheet 8 draws a contact, the ROM's test grid shows a contact and PinMAME does not invert it."
	),
	65: "Both left standups qualify the left outlane lock.", 66: "Both left standups qualify the left outlane lock.",
	67: (
		"The micro switch of the production up/down ramp mechanism A-00642, closed while the plunger is down and so while the ramp is down. The switch table prints 67-68 NOT USED and the drawings have no "
		"67, because early machines had a mechanism without it (see the ramp mechanism). The retained table never sets it, and the ROM plays without it."
	),
	72: "Across the lane under the raised left ramp. With the right saucer lock qualified the ROM answers with 31.",
	73: "At the left of the two center ramps; the manual's table calls it a scoop.", 74: "At the right of the two center ramps; the manual's table calls it a scoop.",
	75: (
		"On the upper ramp's way down the left side. The switch table prints an opto pair for it; the ROM's test grid shows a contact, wiring sheet 8 draws one and PinMAME does not invert it, "
		"so a closed contact is what the ROM reads. No parts list names the switch."
	),
}
SWITCH_EVENTS = {
	27: "Trigger sw27", 28: "Drain", 29: "the trough object", 30: "the trough object", 31: "the trough object", 33: "LeftSlingShot, with vpmTimer.PulseSw", 34: "RightSlingShot, with vpmTimer.PulseSw",
	54: "Spinner1", 56: "Kicker2", 57: "Kicker1", 39: "Kicker5", 46: "Trigger6 and Kicker4", 47: "Trigger5 and Kicker3", 63: "Trigger10", 64: "Trigger11", 72: "SW72", 73: "Kicker6", 74: "Kicker7", 75: "HighOrbit",
	78: "Bumper1", 79: "Bumper2", 80: "Bumper3",
}
FLIPPER_COLUMN = {
	81: ("Lower Right Flipper EOS Bit", "CORE_SWLREOSBIT, rewritten every frame by core_updateSw's end-of-stroke model."),
	83: ("Lower Left Flipper EOS Bit", "CORE_SWLLEOSBIT, rewritten every frame by core_updateSw's end-of-stroke model."),
	85: ("Upper Right Flipper EOS Bit", "Airborne declares no upper flipper; nothing acts on it."),
	86: ("Upper Right Flipper Button Bit", "Airborne declares no upper flipper; nothing acts on it."),
	87: ("Upper Left Flipper EOS Bit", "Airborne declares no upper flipper; nothing acts on it."),
	88: ("Upper Left Flipper Button Bit", "Airborne declares no upper flipper; nothing acts on it."),
}

# --- Solenoids ---------------------------------------------------------------------------------------------------------
SOLENOIDS: dict[int, tuple[str, str]] = {
	1: ("Outhole Kicker", "coil"), 2: ("Ball Trough Kicker", "coil"), 3: ("Knocker", "coil"), 4: ("Left Slingshot", "coil"), 5: ("Right Slingshot", "coil"),
	6: ("Left Outlane Lock Kicker", "coil"), 7: ("Left Outlane Lock Door", "coil"), 8: ("Left Saucer Kicker", "coil"), 9: ("Left Flipper", "coil"), 10: ("Right Flipper", "coil"),
	11: ("SHOW Drop Target Reset", "coil"), 12: ("Right Outlane Gate", "coil"), 13: ("Center Star Bumper", "coil"), 14: ("Left Star Bumper", "coil"), 15: ("Right Star Bumper", "coil"),
	16: ("AIR Drop Target Reset", "coil"), 17: ("Tower Diverter", "coil"), 19: ("Left Ramp Lift", "coil"), 20: ("Left Ramp Flasher", "flasher"), 21: ("SHOW Drop Target Flasher", "flasher"),
	22: ("Left Ramp Stunt Flasher", "flasher"), 23: ("Right Standup Flasher", "flasher"), 24: ("Right Ramp Stunt Flasher", "flasher"), 25: ("AIR Drop Target Flasher", "flasher"),
	26: ("Right Rear Flasher", "flasher"), 27: ("Back Panel Flashers", "flasher"), 28: ("Left Standup Flasher", "flasher"), 29: ("Injector", "coil"), 30: ("Jet Lock Release", "coil"),
	31: ("Right Diverter", "coil"), 32: ("Right Saucer Kicker", "coil"),
}
SOLENOID_NOTES = {
	1: "Fires when a ball reaches the outhole (28).", 2: "Serves the ball at 31 into the shooter lane.", 3: "In the backbox; both the drawing and the cabinet convention put disc 3 outside the playfield.",
	4: "Fires on 33.", 5: "Fires on 34.", 6: "Kicks a ball out of the left outlane lock, straight up the outlane.",
	7: "Pulls the lock's door down; a spring holds it up at rest. Fires on 36 and together with 6.", 8: "Kicks the ball out of the left saucer (57).",
	9: "One coil with one driver: power stroke and hold are pulse widths of the same output. PinMAME repeats it at 47 and 48.", 10: "One coil with one driver: power stroke and hold are pulse widths of the same output. PinMAME repeats it at 45 and 46.",
	11: "Raises S, H, O and W. Fires when the bank is complete, at the start of every ball, and again while the switches still read down.",
	12: "Held while the right outlane save is lit. The solenoid table prints NEAR RIGHT SAUCER; the ROM prints NEAR RIGHT SAVE, and the assembly is the OUTLANE GATE DIVERTER.",
	13: "Fires on 80.", 14: "Fires on 79.", 15: "Fires on 78.", 16: "Raises A, I and R. Fires when the bank is complete and at the start of every ball.",
	17: "Swings the fly-by ramp diverter at the rear. Fires on 63.", 19: "Lifts the hinged left ramp and holds it up. The ROM switched it on when A-I-R was complete and off when the ball reached the right saucer lock (56).",
	20: "One lamp under the yellow dome on the left ramp's plastic, one in the backbox (BB 1).", 21: "One lamp under the insert of the SHOW stunt lamp (40), one in the backbox (BB 2).",
	22: (
		"One lamp under the insert of the left ramp stunt lamp (48), one in the backbox (BB 3). The solenoid table also prints TOWER FLASHER under 22 and wiring sheet 7 labels it TWR, but the drawing has one disc 22, "
		"the tower's parts list has no flasher, and photographs of two machines show none in the clear tower."
	),
	23: "One lamp under the insert of the right standup stunt lamp (67), one in the backbox (BB 4).", 24: "One lamp under the insert of the right ramp stunt lamp (73), two in the backbox (BB 5 and 6).",
	25: "One lamp under the insert of the AIR stunt lamp (81), one in the backbox (BB 7).", 26: "One lamp under the yellow dome above the A-I-R bank, one in the backbox (BB 8).",
	27: "Two lamps on the back panel, left and right of the injector; none in the backbox. The solenoid table lists one; the drawing and the back panel's parts list have two.",
	28: "One lamp under the insert of the left standup stunt lamp (94), two in the backbox (BB 9 and 10).",
	29: "Pushes the moving bumper out of the back panel. The ROM fires it on the first flipper press after the plunger shot or the right ramp.",
	30: "Lets the front ball out of the jet lock.", 31: "Swings the ball eject diverter at the upper right, which opens the way into the right saucer lock. Fires on 72 while that lock is qualified.",
	32: "Kicks the ball out of the right saucer lock (56).",
}
SOLENOID_ROLES = {3: ["cabinet.knocker"]}
SOLENOID_CALLBACKS = {
	1: "bsTrough.SolIn", 2: "bsTrough.SolOut", 3: "vpmSolSound", 6: "bsBottomSaucer.SolOut", 7: "SolLockDoor", 8: "bsLeftSaucer.SolOut", 11: "dtSHOW", 12: "BallSaveGate", 16: "dtAIR", 17: "SolLDiverter", 19: "EnableRamp",
	20: "SetLamp 170", 26: "SetLamp 176", 27: "SetLamp 178", 29: "SolBackKicker", 30: "bsVLock.SolExit", 31: "SolRDiverter", 32: "bsRightSaucer.SolOut",
}
PLAYFIELD_BULBS = {27: 2}
VIRTUAL_SOLENOIDS: dict[int, tuple[str, str, list[str], str]] = {
	**{address: (f"Upper {side} Flipper {part} Mirror", "unused", ["internal.unused"], "Airborne declares no upper flipper, so capcom.c clears this mirror; solenoids 11 and 12 drive other devices.")
	   for address, side, part in ((33, "Right", "Power"), (34, "Right", "Hold"), (35, "Left", "Power"), (36, "Left", "Hold"))},
	**{address: (f"Unused Platform Solenoid {address}", "unused", ["internal.unused"], "capcom.c never writes this address.") for address in (*range(37, 45), 49, 50)},
	45: ("Right Flipper Power Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 10, the right flipper."),
	46: ("Right Flipper Hold Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 10, the right flipper. core.vbs's sLRFlipper is 46, so the retained table's SolRFlipper runs from it."),
	47: ("Left Flipper Power Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 9, the left flipper."),
	48: ("Left Flipper Hold Mirror", "used", ["internal.duplicate.mirror"], "A copy of solenoid 9, the left flipper. core.vbs's sLLFlipper is 48, so the retained table's SolLFlipper runs from it."),
	51: ("Game On (Fast Flips)", "used", ["internal.diagnostic"], "Published for abv106 only: the ROM's flipper-enable byte at 0xa7c6 (Capcom.vbs's GameOnSolenoid). abv105 and abv106r publish no 51."),
}

# --- Lamps -------------------------------------------------------------------------------------------------------------
LAMP_LABELS = {
	1: "Coin Door Lamp 1", 2: "Coin Door Lamp 2", 3: "Start Button", 4: "Buy-In Button", 5: "Left Outlane Eject Lock", 7: "Left Inlane Special", 8: "Left G.I. 1", 9: "Night Flying", 10: "Left Saucer G.I.",
	11: "Right Lane G.I.", 12: "Right Slingshot G.I.", 13: "Bonus 2X", 14: "Bonus 3X", 15: "Bonus 5X", 23: "Left Lane G.I.", 24: "Left Slingshot G.I.", 29: "Tower G.I.", 35: "Left G.I. 2 and 3",
	40: "SHOW Drop Target Stunt", 43: "Left Ramp Standup", 46: "Left G.I. 6 and 7", 62: "USA", 65: "Targeting", 67: "Right Standup Stunt", 68: "Right Standup Top", 69: "Right Standup Bottom",
	70: "Right G.I. 1", 71: "Right Inlane Special", 73: "Right Ramp Stunt", 74: "Right Ramp Jet Left", 75: "Right Ramp Jet Right", 76: "Right Ramp Jet Top", 81: "AIR Drop Target Stunt",
	87: "Right G.I. 8 and 9", 89: "Right Star Bumper", 90: "Center Star Bumper", 91: "Left Star Bumper", 94: "Left Standup Stunt", 95: "Left Standup Top", 96: "Left Standup Bottom", 104: "Spinner G.I.",
}
CABINET_LAMPS = {1, 2, 3, 4}
LAMP_ROLES = {1: ["cabinet.coin-door"], 2: ["cabinet.coin-door"], 3: ["cabinet.start-lamp"], 4: ["cabinet.buy-in-lamp"]}
DOUBLE_LAMPS = {11, 12, 23, 24, 29, 35, 46, 87, 104, 109, 110, 115, 116, 121, 122}
LAMP_NOTES = {
	1: "The manual names the pair COIN DOOR 1&2 and 3&4, the ROM COIN 1/3 and COIN 2/4.", 2: "The manual names the pair COIN DOOR 1&2 and 3&4, the ROM COIN 1/3 and COIN 2/4.",
	31: "Under the red dome on top of the control tower: one #44 lamp in the level 3 ramp's parts list.", 29: "Two lamps in the control tower's foot.",
	35: "The manual prints LEFT GI 3, the ROM LEFT GI 2 & 3; the drawing has two discs 35.",
	92: "The retained table lights this position from public 91 as well as its own L91, one address too low.", 93: "The retained table lights this position from public 92, one address too low.",
}


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Airborne retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root() -> Path:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Airborne extraction")
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Airborne retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError(f"Airborne retained extraction manifest does not match the files under {source_root / EXTRACTION_RELATIVE_PATH}")
	identity = (len(actual["files"]), sum(int(item["size"]) for item in actual["files"]), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"Airborne retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH))
	return manifest_path


# --- Parsed inputs -----------------------------------------------------------------------------------------------------
def _rows(stem: str) -> list[list[str]]:
	"""The body rows of every table in an excerpt."""
	rows, body = [], False
	for line in (EXCERPT_DIR / f"{stem}.md").read_text(encoding="utf-8").splitlines():
		if not line.startswith("|"):
			body = False
		elif set(line) <= set("|-: "):
			body = True
		elif body:
			rows.append([cell.strip() for cell in line.strip("|").split("|")])
	return rows


@lru_cache(maxsize=None)
def manual_switches() -> dict[int, list[list[str]]]:
	"""Public switch -> the manual table's rows for it; a printed range is repeated for each number in it."""
	result: dict[int, list[list[str]]] = {}
	for row in _rows("switch-locations"):
		match = re.fullmatch(r"\*?(\d+)[ab]?(?:-\*?(\d+))?", row[0])
		if not match:
			raise RuntimeError(f"unexpected Airborne switch reference {row[0]!r}")
		first, last = match.groups()
		for address in range(int(first), int(last or first) + 1):
			result.setdefault(address, []).append(row)
	return result


@lru_cache(maxsize=None)
def manual_solenoids() -> dict[int, list[list[str]]]:
	result: dict[int, list[list[str]]] = {}
	for row in _rows("solenoid-locations"):
		result.setdefault(int(row[0]), []).append(row)
	return result


@lru_cache(maxsize=None)
def manual_lamps() -> dict[int, dict[str, str]]:
	"""Public lamp -> its row in the playfield lamp table or the backbox lamp list."""
	result: dict[int, dict[str, str]] = {}
	for ref, name, column, line, bulb, part in _rows("lamp-table"):
		number = int(ref)
		result[number if number < 88 else number + 1] = {"ref": ref, "text": name, "bulb": bulb, "part": part, "column": column, "row": line}
	for ref, name, bulb, part, _ in _rows("backbox-lamps"):
		match = re.match(r"(\d)(\d)B - ", name)
		if match:
			address = 64 + (int(match[1]) - 1) * 8 + int(match[2])
			entry = result.setdefault(address, {"ref": ref, "text": name, "bulb": bulb, "part": part})
			if entry["ref"] != ref:
				entry["ref"] += f" and {ref}"
	return result


@lru_cache(maxsize=None)
def rom_readings() -> dict[str, dict[int, str]]:
	seed = runtime.load_seed()
	return {test: {item["public"]: item["reading"] for item in seed[test]} for test in ("switch_test", "solenoid_test", "lamp_test")}


SWITCH_COMMONS = {1: "BLK", 2: "BLK/WHT"}


def switch_wiring(address: int) -> dict[str, Any]:
	match = re.fullmatch(r".+ / (\d+)\) (\S+)", rom_readings()["switch_test"][address])
	if not match or int(match[1]) != address:
		raise RuntimeError(f"unexpected Airborne switch reading for {address}")
	return {"drive_wire": match[2]}


def solenoid_wiring(address: int) -> dict[str, Any]:
	match = re.fullmatch(r"S(\d\d) - .+? / (\S+) (J\S+) / (\S+) PWR (\d+)V", rom_readings()["solenoid_test"][address])
	if not match or int(match[1]) != address:
		raise RuntimeError(f"unexpected Airborne solenoid reading for {address}")
	return {"control_wire": match[2], "control_connection": match[3], "power_wire": match[4], "nominal_voltage_v": int(match[5]), "voltage_type": "dc"}


def lamp_reading(address: int) -> tuple[str, dict[str, Any]]:
	match = re.fullmatch(r"(\d\d[AB]) - (.+?) / COL-SM\d[AB] (\S+) (\S+) / ROW-M\d[AB] (\S+) (\S+)", rom_readings()["lamp_test"][address])
	if not match:
		raise RuntimeError(f"unexpected Airborne lamp reading for {address}")
	return match[2], {"drive_connection": match[3], "drive_wire": match[4], "return_connection": match[5], "return_wire": match[6]}


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


def switch_id(address: int) -> str:
	if address <= 16:
		return f"switch.cabinet-{address}"
	if address <= 80:
		return f"switch.matrix-{address}"
	return f"switch.flipper-column-{address}" if address <= 88 else f"switch.unused-column-10-{address}"


def solenoid_id(address: int) -> str:
	if address in SOLENOIDS:
		return f"device.{slug(SOLENOIDS[address][0])}"
	return f"device.{slug(VIRTUAL_SOLENOIDS[address][0])}" if address in VIRTUAL_SOLENOIDS else f"device.unused-driver-output-{address}"


def lamp_id(address: int) -> str:
	return f"lamp.matrix-{address}" if address <= 128 else f"lamp.diag-{address}" if address <= 130 else f"lamp.unused-{address}"


def device_ids() -> dict[tuple[str, int], str]:
	"""(kind, public address) -> device identifier."""
	return {
		**{("switch", address): switch_id(address) for address in range(1, 97)},
		**{("solenoid", address): solenoid_id(address) for address in range(1, 52)},
		**{("lamp", address): lamp_id(address) for address in range(1, 137)},
	}


@lru_cache(maxsize=1)
def placements() -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	rows, results = spatial.resolve(device_ids())
	weak = sorted(name for name, row in rows.items() if row["status"] != "validated")
	if weak:
		raise RuntimeError(f"Airborne placements without a settled position: {weak}")
	return rows, results


def located(kind: str, address: int) -> tuple[dict[str, Any], str, tuple[str, ...]]:
	"""The spatial record of one device, the sentence that says how it was settled, and its sources."""
	rows = [(name, row) for name, row in placements()[0].items() if row["device"] == (kind, address)]
	items = [
		{"id": name, "role": name.removeprefix(device_ids()[(kind, address)] + ".").split(".")[0], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": provenance(*row["refs"])}
		for name, row in rows
	]
	sentences = list(dict.fromkeys(spatial.sentence(row) for _, row in rows))
	note = f"Placement: {sentences[0]}." if len(sentences) == 1 else "Placements: " + " ".join(f"({index}) {text}." for index, text in enumerate(sentences, start=1))
	return {"status": "validated", "placements": items}, note, tuple(ref for _, row in rows for ref in row["refs"])


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, **extra: Any) -> dict[str, Any]:
	physical = {**extra.pop("physical", {}), "notes": notes}
	namespace = {INPUT: "pinmame.switch", SOLENOID: "pinmame.solenoid", LAMP: "pinmame.lamp"}[group]
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": [{"namespace": namespace, "value": str(address)}],
		"availability": availability, "provenance": provenance(*refs), "physical": physical, **extra,
	}


def _switch_rows(address: int) -> str:
	return " and ".join(f"'{row[0]} {row[1]}'" for row in manual_switches()[address])


def input_devices() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		rom = rom_readings()["switch_test"][address]
		identifier, cabinet = switch_id(address), address <= 16
		rows = manual_switches()[address]
		if address not in SWITCHES:
			notes = f"No switch is fitted: the manual's table prints {_switch_rows(address)}, and the ROM's Switch Test names it '{rom}'."
			refs = (MANUAL, SERVICE)
			if address == 12:
				notes += " Wiring sheet 6 draws a switch SW12 BALL SAVER here, which neither the manual nor the ROM has."
				refs += (SCHEMATICS,)
			if address == 14:
				notes = f"Not fitted to the standard machine: the manual's table prints {_switch_rows(address)} for the notch of an optional ticket dispenser; this ROM's Switch Test names it '{rom}'. No source says whether the notch contact rests open."
			if address == 40:
				notes += " Wiring sheet 8 labels the position LOCK L OPTO 2."
				refs += (SCHEMATICS,)
			if address == 77:
				notes += " Software before version 1.2 read a jumper here that told which left ramp was fitted; the jumper has been removed."
				refs += (BULLETINS,)
			items.append(_device(
				identifier, "Ticket Notch (Not Fitted)" if address == 14 else f"Unused {'Cabinet' if cabinet else 'Matrix'} Position {address}", "switch", INPUT, address, "unused", refs, notes,
				spatial=not_applicable("unused", MANUAL),
			))
			continue
		label, construction, roles = SWITCHES[address]
		refs = (MANUAL, SERVICE, CORE)
		physical: dict[str, Any] = {"switch_type": construction}
		if cabinet:
			physical["location"] = "cabinet"
		opto = address in OPTOS
		if address in PART_OVERRIDES:
			part = PART_OVERRIDES[address]
		else:
			part = rows[0][3] if opto else rows[0][2]
		if part and part != "**":
			physical["part_number"] = part
		if len(rows) > 1:
			physical["quantity"] = len(rows)
		notes = f"Manual switch table: {_switch_rows(address)}"
		if opto:
			notes += f", receiver {rows[0][3]}, transmitter {rows[0][4]}"
		elif address not in PART_OVERRIDES and part != "**":
			notes += ", " + " and ".join(row[2] for row in rows)
		notes += f". ROM Switch Test: '{rom}'."
		if opto:
			notes += " Opto: the receiver conducts while the beam is clear. PinMAME's mask inverts the address, so a public 1 means a blocked beam, which is the state to write while a ball is there."
		if address <= 4:
			notes += " It belongs to the coin mechanism ('not serviced separately'). Capcom.vbs pulses it from the coin key."
			refs += (LIBRARY,)
		if SWITCH_NOTES.get(address):
			notes += " " + SWITCH_NOTES[address]
		if address in (5, 6, 7, 9, 10, 28, 29, 31, 33, 34, 36, 39, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 63, 64, 65, 66, 72, 73, 74, 75, 78, 79, 80):
			refs += (GAMEPLAY,)
		if address in (8,):
			refs += (LIBRARY,)
		if address in (64, 67, 75):
			refs += (SCHEMATICS,)
		if address == 67:
			refs += (BULLETINS,)
		extra: dict[str, Any] = {"wiring": switch_wiring(address), "normally_closed": opto, "pulse": address in PULSED}
		if roles:
			extra["roles"] = roles
		if cabinet:
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		else:
			if address in (25, 26):
				notes += " The retained table sets it with the flipper key. The end-of-stroke contact tells the CPU that the flipper is up; a recreation needs no more than that."
			elif address in SWITCH_EVENTS:
				notes += f" The retained table sets it from {SWITCH_EVENTS[address]}."
			extra["spatial"], sentence, placement_refs = located("switch", address)
			notes += " " + sentence
			refs += placement_refs + ((SCRIPT,) if address != 67 else ())
		items.append(_device(identifier, label, "switch", INPUT, address, "used", refs, notes, physical=physical, **extra))
	for address in range(81, 89):
		if address in (82, 84):
			side, button, coils = ("Right", 6, "10 with 45 and 46") if address == 82 else ("Left", 5, "9 with 47 and 48")
			items.append(_device(
				switch_id(address), f"{side} Flipper Button Host Input", "virtual", INPUT, address, "used", (CORE, GAMEPLAY, LIBRARY),
				f"A host presses the {side.lower()} flipper button here: core_updateSw copies this bit of PinMAME's flipper column into matrix switch {button} (switch.cabinet-{button}) every frame. "
				f"Capcom.vbs writes it from the flipper key; holding it fired solenoid {coils}. No ROM reads the column itself.",
				spatial=not_applicable("virtual", CORE),
			))
			continue
		label, note = FLIPPER_COLUMN[address]
		items.append(_device(
			switch_id(address), label, "virtual", INPUT, address, "unused", (CORE,), f"PinMAME's flipper column. {note} No Capcom circuit is behind it and no ROM reads the column.", spatial=not_applicable("virtual", CORE),
		))
	for address in range(89, 97):
		items.append(_device(
			switch_id(address), f"Unused Platform Switch Column 10 Position {address}", "virtual", INPUT, address, "unused", (CORE,),
			"Internal column 10 exists only because PinMAME reserves 12 columns; no Capcom driver reads or writes it.", spatial=not_applicable("virtual", CORE),
		))
	return items


def solenoid_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 33):
		rom = rom_readings()["solenoid_test"][address]
		rows = manual_solenoids()[address]
		printed = " and ".join(f"'{row[1]}'" + (f", {row[2]}" if row[2].strip("-") else "") for row in rows)
		if address not in SOLENOIDS:
			items.append(_device(
				solenoid_id(address), f"Unused Driver Output {address}", "coil", SOLENOID, address, "unused", (MANUAL, SERVICE),
				f"No load is fitted: the manual's solenoid table prints {printed}, and the ROM's Solenoid Test '{rom}', without a power line.", spatial=not_applicable("unused", MANUAL),
			))
			continue
		label, kind = SOLENOIDS[address]
		physical: dict[str, Any] = {"part_number": rows[0][2]}
		if address in PLAYFIELD_BULBS:
			physical["quantity"] = PLAYFIELD_BULBS[address]
		mirrors = {9: ", with its mirrors 47 and 48", 10: ", with its mirrors 45 and 46"}.get(address, "")
		notes = f"Manual solenoid table: {printed}. ROM Solenoid Test: '{rom}'; it fired exactly this address{mirrors}. {SOLENOID_NOTES[address]}"
		refs: tuple[str, ...] = (MANUAL, SERVICE, CORE)
		if kind == "flasher":
			notes += " PinMAME types 20-28 as #89 bulbs; the playfield's are #906, the backbox's #89."
			if address in (22,):
				refs += (SCHEMATICS, MACHINE_PHOTOS)
		if address in SOLENOID_CALLBACKS:
			notes += f" Retained script: {SOLENOID_CALLBACKS[address]}."
			refs += (SCRIPT,)
		elif address in (9, 10):
			notes += " The retained script runs its flipper from the hold mirror."
			refs += (SCRIPT,)
		else:
			notes += " The retained script binds nothing to it" + ("; its slingshots and bumpers kick on their own." if kind == "coil" else ".")
			refs += (SCRIPT,)
		if kind == "coil" and address != 3:
			refs += (GAMEPLAY,) if address != 32 else ()
		extra: dict[str, Any] = {"wiring": solenoid_wiring(address)}
		if address in SOLENOID_ROLES:
			extra["roles"] = SOLENOID_ROLES[address]
		if address == 3:
			physical["location"] = "backbox"
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		else:
			extra["spatial"], sentence, placement_refs = located("solenoid", address)
			notes += " " + sentence
			refs += placement_refs
		items.append(_device(solenoid_id(address), label, kind, SOLENOID, address, "used", refs, notes, physical=physical, **extra))
	for address in range(33, 52):
		label, availability, roles, note = VIRTUAL_SOLENOIDS[address]
		refs = (CORE,) + ((GAMEPLAY, SERVICE) if 45 <= address <= 48 else ()) + ((SCRIPT, LIBRARY) if address in (46, 48, 51) else ())
		items.append(_device(solenoid_id(address), label, "virtual", SOLENOID, address, availability, refs, note, roles=roles, spatial=not_applicable("virtual", CORE)))
	return items


def lamp_label(address: int) -> str:
	if address in LAMP_LABELS:
		return LAMP_LABELS[address]
	name = lamp_reading(address)[0]
	if name.startswith("BACKBOX"):
		return "Backbox Lamp" + ("s " if "&" in name else " ") + name.removeprefix("BACKBOX ").replace("&", "and")
	return re.sub(r"\bGi\b", "G.I.", name.title())


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 129):
		name, wiring = lamp_reading(address)
		manual = manual_lamps()[address]
		matrix = f"{(address - 1) % 64 // 8 + 1}{(address - 1) % 8 + 1}{'A' if address <= 64 else 'B'}"
		backbox = address == 88 or address >= 105
		physical: dict[str, Any] = {"part_number": manual["part"]}
		if address in DOUBLE_LAMPS:
			physical["quantity"] = 2
		table = "backbox lamp list" if backbox else "lamp table"
		notes = f"Manual {table}: ref {manual['ref']}, '{manual['text']}', #{manual['bulb']}. ROM Lamp Test: '{matrix} - {name}'."
		if address in LAMP_NOTES:
			notes += " " + LAMP_NOTES[address]
		if not backbox and address > 88:
			notes += f" The manual counts past the backbox lamp 38B, so its number {manual['ref']} is public {address}."
		for field, end in (("column", "drive_wire"), ("row", "return_wire")):
			if field in manual and manual[field].replace("/", "-") != wiring[end]:
				notes += f" The manual prints the {field} wire {manual[field]}, the ROM {wiring[end]}; the wiring follows the ROM."
		refs: tuple[str, ...] = (MANUAL, SERVICE)
		extra: dict[str, Any] = {"wiring": wiring}
		if address in CABINET_LAMPS or backbox:
			physical["location"] = "backbox" if backbox else "cabinet"
			extra["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			extra["roles"] = ["cabinet.backbox-lamp"] if backbox else LAMP_ROLES[address]
		else:
			extra["spatial"], sentence, placement_refs = located("lamp", address)
			notes += " " + sentence
			refs += placement_refs + (SCRIPT,)
		items.append(_device(lamp_id(address), lamp_label(address), "lamp", LAMP, address, "used", refs, notes, physical=physical, **extra))
	for address, board in ((129, "CPU"), (130, "Sound")):
		items.append(_device(
			lamp_id(address), f"{board} Board Diagnostic LED", "lamp", LAMP, address, "used", (CORE,), f"The {board.lower() if board == 'Sound' else board} board's diagnostic LED, which PinMAME publishes in the column after the two lamp matrices.",
			physical={"location": "backbox"}, roles=[f"service.{board.lower()}-diagnostic"], spatial=not_applicable("cabinet_or_service", CORE),
		))
	for address in range(131, 137):
		items.append(_device(
			lamp_id(address), f"Unused Diagnostic Column Position {address}", "virtual", LAMP, address, "unused", (CORE,), "The rest of the diagnostic LED column; PinMAME gives it no output type and never writes it.", spatial=not_applicable("virtual", CORE),
		))
	return items


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd", "label": "128x32 dot-matrix display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32,
		"spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "provenance": provenance(CORE, MANUAL, SERVICE),
	}]


def mechanisms() -> list[dict[str, Any]]:
	def mechanism(identifier: str, label: str, kind: str, actuators: list[int], sensors: list[int], behavior: str, *refs: str) -> dict[str, Any]:
		return {
			"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": [solenoid_id(item) for item in actuators],
			"sensors": [switch_id(item) for item in sensors], "behavior": behavior, "provenance": provenance(*refs),
		}

	return [
		mechanism("outhole-and-trough", "Outhole and Ball Trough", "kicker", [1, 2], [28, 29, 30, 31, 27], (
			"A drained ball closes the outhole's micro switch (28) and the outhole coil (1) kicks it into a three-ball trough. Three optos sense the trough, 31 at the exit, then 30 and 29. The trough coil (2) serves "
			"the ball at 31 into the shooter lane (27), where the player plunges it. Start with a credit and a full trough fires 2 together with both drop target resets. The ROM repeats the pulse of 2 about once a second until the ball has left 31."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("left-outlane-lock", "Left Outlane Lock", "kicker", [6, 7], [36, 39], (
			"A lock at the foot of the left outlane. A door crosses the outlane between the rollover (36) and the lock: a spring holds it up and its coil (7) pulls it down. Each time 36 closes the ROM fires 7, so the "
			"ball drops into the lock, where it blocks the opto 39. The ROM then fires 7 for about a second and 6 a third of a second into it: the door opens again and the kicker sends the ball back up the outlane. On the first ball this works as a kickback. "
			"After both left standups (65 and 66) a ball that drains here is held as a locked ball and given back later. The retained table drops its wall LockDoor on 7 and raises it when a ball passes 36 upwards."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("right-outlane-gate", "Right Outlane Gate", "gate", [12], [38], (
			"A swinging gate beside the right outlane. Its coil (12) turns it and a spring turns it back. After both right standups (49 and 50) the ROM holds 12, and a ball in the right outlane is returned to play. The manual keeps the save until it is used or the ball ends; "
			"in the harness 12 stayed on for 66 seconds. From version 1.4 the coil is driven more coolly. The retained table opens Flipper1 on 12 and closes it when the ball has passed Trigger22 or after a time limit."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, BULLETINS),
		mechanism("show-drop-bank", "S-H-O-W Drop Target Bank", "drop_target_bank", [11], [61, 60, 59, 58], (
			"Four drop targets on the left, S (61), H (60), O (59) and W (58), each with a micro switch that is closed while the target is down. One coil (11) raises all four. The ROM fires it when the last target falls, at the start of a ball, and "
			"again if a switch still reads down. The bank qualifies the left saucer; after A-I-R it starts Night Flying."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("air-drop-bank", "A-I-R Drop Target Bank", "drop_target_bank", [16], [53, 52, 51], (
			"Three drop targets on the right, A (53), I (52) and R (51), each with a micro switch that is closed while the target is down. One coil (16) raises all three. When the bank is complete the ROM fires 16, qualifies the right saucer lock and raises the "
			"left ramp with 19."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("left-saucer", "Left Saucer", "kicker", [8], [57], (
			"A saucer on the left holds the ball on 57 until 8 kicks it out. S-H-O-W lights it as a lock; the saucer's own lamp (10) shines into it."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("left-ramp", "Up/Down Left Ramp", "other", [19], [67, 72, 63, 62], (
			"The entrance of the left ramp is a flap hinged at its upper end. On the production mechanism (A-00642) the ramp rests down; coil 19 pulls a plunger up, whose rod lifts the flap, and holds it there, and the micro "
			"switch 67 is closed while the plunger is down. Up, the flap opens the lane beneath it, which leads past the opto 72 along the rear to the right saucer lock; the standup 62 stands beside the ramp. Down, the ball climbs the flap, "
			"passes the opto 63 and goes around the control tower. The manual has the ramp lowered by an orbit shot. The ROM switched 19 on when A-I-R was complete and off as soon as the ball reached the right saucer (56), 5 and 34 seconds later in the two runs. From version 1.4 it raises the ramp at once when 72 reports a ball underneath, also after the "
			"game is over. Early machines have a prototype mechanism (A-00223-04) without a switch, whose ramp rests up; adjustment B2-04 L. RAMP RELAXES DOWN tells the ROM which one is fitted: YES, the default, for the production ramp. The "
			"bulletin warns that the wrong setting can burn the coil out. This record describes the production mechanism. The retained table raises the ramp on 19 and lowers it when lamp 48 lights and no ball is underneath."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, BULLETINS, PRELIMINARY),
		mechanism("tower-diverter", "Fly-By Ramp Diverter", "diverter", [17], [63, 64], (
			"A blade on a vertical shaft where the left ramp, after going around the control tower, meets the back panel. At rest it turns the ball into a short exit, past the tower exit switch (64), onto the wire ramp to the left flipper: the tower buzz. "
			"Coil 17 swings it out of the way, and the ball runs along the rear to the wire ramp on the right side and to the right flipper: the tower flyby. The ROM decides when the ball passes 63. The retained table swings LeftDiverter from 330 to 270 degrees and lets it "
			"return on a timer; a spring returns the real one."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, TABLE),
		mechanism("right-diverter", "Ball Eject Diverter", "diverter", [31], [72, 56], (
			"A blade at the upper right corner, where the lane along the rear ends. At rest it turns the ball down into the playfield. Coil 31 swings it, which opens the way into the right saucer lock (56). With that lock qualified, the ROM fires 31 as soon as the ball "
			"passes under the left ramp (72). The retained table swaps the walls RightDiverter and RightDiverter2 and sets them back when a ball comes through a top lane or the rear lane the other way."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT, TABLE),
		mechanism("right-saucer-lock", "Right Saucer Lock", "kicker", [32], [56], (
			"A saucer in the upper right corner holds the ball on 56 until 32 kicks it out. A-I-R qualifies it as a lock; from it the copilot can be ejected, a choice the player makes with the flipper buttons on the display."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("injector", "Injector", "other", [29], [55, 27, 44, 46, 47, 45], (
			"A moving bumper in the back panel behind the jet. Coil 29 pulls a plunger down, a crank pushes the plate and its two rods forward, and two springs draw it back. It strikes a ball that runs along the rear on the top ramp, and the timing of the stroke sends it into one of the "
			"three jet lanes: left (44), center, which is the jet lock (46 and 47), or right (45). A flipper button fires it, once: the ROM fired 29 on the first press after the plunger shot and after the right ramp (55), not on the second press, not after a top lane, "
			"and not in the dogfight mayhem. Without a hit the ball runs on around the left side over the high orbit switch (75). The retained table pushes the ball with ModifyBall and moves InjectorBar."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("jet-lock", "Jet Lock", "kicker", [30], [46, 47], (
			"The center jet lane holds balls behind a post: the first at the front opto (47), a second behind it at 46. Coil 30 pulls the post down against its spring and lets the front ball roll onto the playfield. With one ball at 47 the ROM serves the next ball; "
			"when a second one rested at 46 it fired 30 two seconds later and started the two-ball dogfight. By the manual only one ball can be stored here, and one left by an earlier game lets a single shot off the plunger start the mayhem."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
		mechanism("center-ramps", "Center Ramps and Spinner", "other", [], [73, 74, 41, 42, 43, 54], (
			"Two small ramps up the middle, each with an opto (73 left, 74 right) and three standups (41 to 43) between and beside them. The spinner (54) hangs in the right orbit. Nothing drives these parts."
		), MANUAL, SERVICE, GAMEPLAY, SCRIPT),
	]


def drivers() -> list[dict[str, Any]]:
	by_id = {record["id"]: record for record in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
	items = []
	for driver_id, (compatibility, notes) in DRIVERS.items():
		record = by_id[driver_id]
		item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if record.get(key) is not None}
		items.append({**item, "physical_compatibility": compatibility, "variant_notes": notes})
	return items


# --- Sources -----------------------------------------------------------------------------------------------------------
OPERATORS_PDF = "Capcom_1996_Airborne_Operators_Manual_no_schematics.pdf"
PRELIMINARY_PDF = "Capcom_1996_Airborne_Manual.pdf"
SCHEMATICS_PDF = "Capcom_1996_Airborne_Schematic_Diagrams_paginated_includes_PB_4_wiring_diagrams.pdf"
EXCERPT_IMAGES = {
	"lamp-locations": f"{PRELIMINARY_PDF} page 63, the page's own image cropped to (280, 260, 920, 1560)",
	"switch-locations": f"{PRELIMINARY_PDF} page 71, the page's own image cropped to (30, 680, 530, 1630)",
	"solenoid-locations": f"{OPERATORS_PDF} page 84, the page's own 816x1088 image cropped to (470, 95, 760, 885), 16 grey levels",
	"back-panel": f"{OPERATORS_PDF} page 124, the page's own 816x1088 image cropped to (110, 200, 520, 560)",
}


def excerpt(stem: str, locator: str, transcribed_by: str = "curator, read from the page's own image", method: str = "manual") -> dict[str, Any]:
	path = EXCERPT_DIR / f"{stem}.md"
	record: dict[str, Any] = {
		"id": f"excerpt.airborne.{stem}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path), "method": method, "transcribed_by": transcribed_by, "reviewed": True,
	}
	if stem in EXCERPT_IMAGES:
		image = EXCERPT_DIR / f"{stem}.webp"
		record.update(image=image.relative_to(ROOT).as_posix(), image_sha256=_file_sha256(image), image_derivation=EXCERPT_IMAGES[stem])
	return record


def source_records() -> list[dict[str, Any]]:
	manuals = f"external:pinmame-manuals/by-machine/{MACHINE_ID}"
	evidence = {"uri": "internal:" + runtime.EVIDENCE_PATH.relative_to(ROOT).as_posix(), "sha256": _file_sha256(runtime.EVIDENCE_PATH), "revision": PINMAME_REVISION}
	harness = (
		f"LibPinMAME pinmame64.dll SHA-256 {runtime.LIBRARY_SHA256} built from vpinball/pinmame {PINMAME_REVISION}; abv106.zip SHA-256 {runtime.ROM_ARCHIVE_SHA256}; a new state directory per run; raw runs and every display frame "
		"under external:pinmame-review-artifacts/airborne-1996/harness-runs"
	)
	bsd = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	capcom = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Capcom Coin-Op, Inc."}
	table = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "robbo43 and DCrosby"}
	pdf = lambda identifier, name, digest, locator, kind="manual", *excerpts: {
		"id": identifier, "kind": kind, "uri": f"{manuals}/ipdb/{name}", "original_filename": name, "sha256": digest, "acquired_at": "2027-01-01T12:50:00Z",
		"locator": f"https://www.ipdb.org/files/3783/{name}. {locator}", **capcom, **({"excerpts": list(excerpts)} if excerpts else {}),
	}
	seed = lambda name: "internal:" + spatial.SEEDS[name].as_posix()
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames driver records abv106 (root), abv105 and abv106r", **bsd},
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "src/wpc/capgames.c (the Airborne drivers, their switch masks and flippers), src/wpc/capcom.c (switch board read, solenoid and flipper-mirror writes, output types, switch numbering) and src/wpc/core.c (the flipper column)",
			**bsd, "excerpts": [excerpt("pinmame-source", "The quoted source lines and what this record derives from them", "curator, quoted from the pinned source checkout")],
		},
		{"id": CONTROLLER, "kind": "human_review", "uri": "internal:controllers/pinmame/capcom.json", "revision": "repository", "locator": "Capcom switch, solenoid and lamp address ranges and the flipper mirrors", **bsd},
		{
			"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3783", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2027-01-01T12:50:00Z",
			"locator": f"IPDB machine 3783, retained as {manuals}/ipdb/ipdb-machine-3783.html; the folder's manifest SHA-256 is {EXTERNAL_MANIFESTS['ipdb']}",
			"license": "NOASSERTION", "attribution": "Internet Pinball Machine Database", "excerpts": [excerpt("identity", "The page's factual fields", "curator, read from the retained page")],
		},
		pdf(
			MANUAL, OPERATORS_PDF, MANUAL_SHA256, "Operators manual, issue date 03/28/96, 154 PDF pages; a PDF page is the printed page plus 4. PDF pages 8-13 rules, 15-16 menus, 71 and 73 lamps, 82 switches, 84 solenoids, 86-134 assemblies", "manual",
			excerpt("switch-locations", "PDF page 82, printed 78: the switch and opto table, with the drawing P4E01"),
			excerpt("solenoid-locations", "PDF page 84, printed 80: the solenoid and flasher table and drawing P4E03"),
			excerpt("lamp-table", "PDF page 71, printed 67: the playfield lamp table"),
			excerpt("backbox-lamps", "PDF page 73, printed 69: the backbox lamp board's list"),
			excerpt("back-panel", "PDF page 124, printed 120: the exploded drawing of the back panel"),
			excerpt("assemblies", "PDF pages 86-134: the parts lists of the playfield assemblies"),
			excerpt("rules", "PDF pages 8-13: the game rules"),
			excerpt("redemption", "PDF pages 15, 16 and 82: the redemption and dispenser options"),
		),
		pdf(PRELIMINARY, PRELIMINARY_PDF, PRELIMINARY_SHA256, "Preliminary operators manual, issue date 2/12/96, 98 PDF pages: the finer scans of the location drawings P4E01 (PDF page 71) and P4E02 (PDF page 63)", "manual", excerpt("lamp-locations", "PDF page 63: the lamp location drawing P4E02")),
		pdf(SCHEMATICS, SCHEMATICS_PDF, SCHEMATICS_SHA256, "Schematic diagrams, 42 PDF pages, with the PB-4 wiring diagrams of 12/11/95, sheets 6-10", "manual", excerpt("wiring", "Wiring sheets 6-10: what they add to the ROM's own wiring texts")),
		{
			"id": BULLETINS, "kind": "service_bulletin", "uri": f"{manuals}/bulletins/manifest.json", "sha256": EXTERNAL_MANIFESTS["bulletins"], "acquired_at": "2027-01-01T00:00:00Z",
			"locator": "Capcom service bulletins from gamearchive.com through the Wayback Machine: RAMPSB5.html, V1DOT4.html and AIRPOW.html; addresses in the folder's sources.json", **capcom,
			"excerpts": [excerpt("bulletins", "The three Airborne bulletins, in part", "curator, quoted from the retained pages")],
		},
		{
			"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/capcom/airborne-1996/source/{TABLE_FILE.replace(' ', '%20').replace('(', '%28').replace(')', '%29')}", "original_filename": TABLE_FILE, "sha256": TABLE_SHA256,
			"locator": f"The contributor's copy of the RC 4 table. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/952 and y/2162. Geometry of named objects, and the playfield picture PF_Dark_4k.png", **table,
		},
		{
			"id": SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/capcom/airborne-1996/extracted-vpxtool/script.vbs", "original_filename": "script.vbs", "sha256": SCRIPT_SHA256, "known_working": True,
			"locator": "The table's script, which runs abv106: solenoid callbacks, switch events, mechanisms and lamp bindings", **table,
			"excerpts": [excerpt("script-and-libraries", "The lines of the script and of Capcom.vbs that this record relies on", "curator, quoted from the retained files")],
		},
		{
			"id": EXTRACTION, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/" + EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix(),
			"locator": f"Manifest of every file under extracted-vpxtool (path, size, SHA-256); manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, extracted with vpxtool 0.33.3",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/big-bang-bar/vpm-script-libs/capcom.vbs", "original_filename": "Capcom.vbs", "sha256": VPM_CAPCOM_SHA256,
			"locator": "The VPinMAME system script the table loads: coin, start, tilt, slam, buy-in and flipper-column constants and GameOnSolenoid. Quoted in the script excerpt",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPinMAME script-library maintainers",
		},
		{
			"id": SERVICE, "kind": "service_diagnostic", **evidence, "locator": f"abv106's own Switch, Solenoid and Lamp Tests, every position read from the display; {harness}",
			"license": "NOASSERTION", "attribution": "Capcom Coin-Op abv106 service menu, run locally with LibPinMAME; ROM bytes remain external",
			"excerpts": [excerpt("service-tests", "The readings of the three tests and the three games, one row per cited frame", "tools/build_airborne_runtime_evidence.py from the curator's frame readings in tools/seeds/capcom/airborne-1996-service-readings.json", "mixed")],
		},
		{
			"id": GAMEPLAY, "kind": "runtime_scenario", **evidence, "locator": f"Three short abv106 games: one ball past every switch, the locks with three balls, and the injector; {harness}",
			"license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME; ROM bytes remain external",
		},
		{
			"id": CALLOUTS, "kind": "human_review", "uri": seed("callouts"), "sha256": _file_sha256(ROOT / spatial.SEEDS["callouts"]), "revision": "2027-01-01",
			"locator": "The numbered discs of the three location drawings and the back panel's exploded drawing, read by independent readers without table data and compared with every placement by tools/drawing_callouts.py; reads under external:pinmame-review-artifacts/airborne-1996/callout-check",
			"license": "NOASSERTION", "attribution": "pinmame-game-defs curation",
		},
		{
			"id": BOARD, "kind": "human_review", "uri": seed("register"), "sha256": _file_sha256(ROOT / spatial.SEEDS["register"]), "revision": "2027-01-01",
			"locator": f"Openings of the bare board on IPDB picture 20 ({manuals}/ipdb/photos/ipdb-3783-image-20.jpg), registered on the table's playfield picture by tools/playfield_register.py; reads under external:pinmame-review-artifacts/airborne-1996/photo-reads",
			"license": "NOASSERTION", "attribution": "Photograph: Dave Slabiak, on IPDB", "excerpts": [excerpt("playfield-photographs", "The pictures used for positions and what was read on each", "curator")],
		},
		{
			"id": MACHINE_PHOTOS, "kind": "human_review", "uri": seed("cameras"), "sha256": _file_sha256(ROOT / spatial.SEEDS["cameras"]), "revision": "2027-01-01",
			"locator": f"Photographs of a production machine in Pinside post 8301139 ({manuals}/pinside/topics, manifest SHA-256 {EXTERNAL_MANIFESTS['pinside']}): the wired underside, read in the register seed, and three views of the assembled playfield, solved by tools/photo_cameras.py. Post 8998100 in the same folder shows a second machine's control tower",
			"license": "NOASSERTION", "attribution": "Photographs: the seller's, on Pinside",
		},
	]


def coverage() -> dict[str, Any]:
	"""Author ready: `placements` refuses any position that is not settled."""
	dimensions = (
		"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "display_inventory", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement",
	)
	return {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in dimensions}}


def build() -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Airborne", "manufacturer": "Capcom", "year": 1996, "kind": "physical_pinball", "ipdb_id": 3783, "opdb_id": "G4EZe-MJ424",
			"playfield": {"width": 952.0, "height": 2162.0, "units": "vpx", "provenance": provenance(TABLE)},
		},
		"coverage": coverage(),
		"controller": {"platform": "pinmame.capcom", "hardware_generation": "0x20000000000000", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": [],
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"},
		"conflicts": [],
	}
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	if len(identifiers) != len(set(identifiers)):
		raise RuntimeError("Airborne device identifiers are not unique")
	return definition


# --- Spatial report ----------------------------------------------------------------------------------------------------
def spatial_summary() -> dict[str, Any]:
	"""The part of the report that shows the measurements behind the placements."""
	_, results = placements()
	seeds = {name: load_json(ROOT / path) for name, path in spatial.SEEDS.items()}
	entry = lambda name: {"seed": spatial.SEEDS[name].as_posix(), "sha256": _file_sha256(ROOT / spatial.SEEDS[name])}
	pages = lambda name, items: {
		key: {**{field: value for field, value in items[key].items() if not field.endswith("_fit")}, "locator": page["locator"], "image_sha256": page["image"]["sha256"]}
		for key, page in (seeds[name].get("pages") or seeds[name]["photos"]).items()
	}
	return {
		"table_objects": entry("objects"),
		"photo_register": {
			**entry("register"), "limit": seeds["register"]["limit"], "read_by": seeds["register"]["read_by"], "pages": pages("register", results["register"]["pages"]),
			"positions": results["register"]["positions"], "underside": results["underside"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": seeds["callouts"]["limit"], "read_by": seeds["callouts"]["read_by"], "pages": pages("callouts", results["callouts"]["pages"]),
			"placements": {
				name: {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")} for name, item in results["callouts"]["placements"].items()
			},
			"excluded": seeds["callouts"]["excluded_checks"], "back_panel": results["panel"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": seeds["cameras"]["limit"], "pixel_limit": seeds["cameras"]["pixel_limit"], "photos": pages("cameras", results["cameras"]["photos"]),
			"parts": results["cameras"]["parts"], "spread": results["spread"]["parts"],
		},
		"retained_folders": {seeds[name]["retained_artifacts"]["directory"]: seeds[name]["retained_artifacts"]["manifest_sha256"] for name in ("callouts", "register")},
	}


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	located_inputs, located_outputs = [], []
	na_inputs: dict[str, list[int]] = {}
	na_outputs: dict[str, list[dict[str, Any]]] = {}
	statuses: dict[str, int] = {}
	for device in definition["inputs"] + definition["outputs"]:
		output = device["binding"]["group"] != INPUT
		address = {"group": device["binding"]["group"], "address": device["binding"]["device"]} if output else device["binding"]["device"]
		record = device["spatial"]
		if record["status"] == "not_applicable":
			(na_outputs if output else na_inputs).setdefault(record["reason"], []).append(address)
			continue
		(located_outputs if output else located_inputs).append(address)
		for item in record["placements"]:
			statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
	groups = {"switch": INPUT, "solenoid": SOLENOID, "lamp": LAMP}
	order = lambda item: (item["group"], item["address"])
	return {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "validated",
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2162.0},
			"x": "x/952; 0=left, 1=right", "y": "y/2162; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256, "source_ref": EXTRACTION},
		"source_hashes": {"embedded_script_sha256": SCRIPT_SHA256, "table_sha256": TABLE_SHA256, "manual_sha256": MANUAL_SHA256, "preliminary_manual_sha256": PRELIMINARY_SHA256},
		"placement_count": sum(statuses.values()),
		"placement_status_counts": dict(sorted(statuses.items())),
		"resolved_input_addresses": sorted(located_inputs),
		"resolved_output_bindings": sorted(located_outputs, key=order),
		"not_applicable_inputs": {reason: sorted(values) for reason, values in sorted(na_inputs.items())},
		"not_applicable_outputs": {reason: sorted(values, key=order) for reason, values in sorted(na_outputs.items())},
		"omitted_outputs": [],
		"projections": [{"group": groups[kind], "address": address, "reason": reason} for (kind, address), reason in sorted(spatial.PROJECTED.items())],
		"excluded_object_classes": [
			"Trigger SW72 and trigger UnderRamp: the opening of the opto pair, measured on the board, is 0.08 away from SW72",
			"Lights without a drawing number, reflections and flares (F_Glow, F_refl), and the second light of a pair where the drawing prints one disc",
			"Ramps, walls and wires that only guide the ball, and triggers that only play sounds or move the diverter walls",
		],
		"unresolved": [],
		"evidence": spatial_summary(),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	evidence = report["evidence"]
	photos, drawings, views = evidence["photo_register"], evidence["drawing_callouts"], evidence["photo_cameras"]
	checked = drawings["placements"]
	disagree = [name for name, item in checked.items() if not item["agrees"]]
	lines = [
		"# Airborne (Capcom, 1996) spatial review",
		"",
		f"Status: {report['status']}. The machine record is `author_ready` at `{DEFINITION_PATH.relative_to(ROOT).as_posix()}`.",
		"",
		f"The coordinates start from the retained known-working table `{TABLE_FILE}`, SHA-256 `{TABLE_SHA256}`, whose embedded script (SHA-256 `{SCRIPT_SHA256}`) binds the objects to addresses. "
		f"Bounds are `{TABLE_BOUNDS}`; a table coordinate is x/952 and y/2162. Every placement is then checked against the machine: the manual's three location drawings, photographs of a bare board, "
		"a wired underside and an assembled playfield, and the exploded drawing of the back panel.",
		"",
		"## Evidence decisions",
		"",
		f"- {sum(item['agrees'] for item in checked.values())} of {len(checked)} numbered discs lie within {drawings['limit']} of their placement under both fits. The one that does not is {', '.join(disagree)}: "
		"the drawing prints its disc beside the ramp, and the photographs place the switch's flap.",
		"- Lamp drawing numbers from 88 on are one below the public lamp: the ROM's position 38B (public 88) is a backbox lamp.",
		"- Measured instead of taken from the table: the four slingshot contacts, the left ramp's slot (S19), the lock door's slot (S7), the jet lock's post hole (S30), the opto under the left ramp (72), "
		"the left saucer's lamp (10) and the shafts of both diverters (S17, S31).",
		"- The stunt flashers S21-S25 and S28 stand under the insert of their stunt lamp, as the drawing shows; the table does not model them, so the insert's light gives the place.",
		"- The backbox lamps of the flasher outputs have no playfield position; the device notes count them.",
		"- Cabinet and backbox devices take controlled `not_applicable` records: cabinet switches, the lamps of the coin door and the buttons, the backbox lamps, the knocker, the diagnostic LEDs and the DMD.",
		"",
		"## Location drawings",
		"",
		"| Drawing | Controls | Largest leave-one-out control error | Discs | Agree |",
		"| --- | --- | --- | --- | --- |",
	]
	for key, page in drawings["pages"].items():
		mine = [item for item in checked.values() if item["page"] == key]
		lines.append(f"| {page['locator']} | {page['controls']} | {page['control_loo_max']} | {len(mine)} | {sum(item['agrees'] for item in mine)} |")
	lines += ["", "Not checked by a disc:", ""]
	lines += [f"- `{name}`: {reason.rstrip('.')}." for name, reason in drawings["excluded"].items()]
	lines += ["", "## Photographs from above and below", "", "| Page | Picture | Controls | Largest leave-one-out error |", "| --- | --- | --- | --- |"]
	lines += [f"| {key} | {page['locator']} | {page['controls']} | {page.get('leave_one_out_max', 'frame')} |" for key, page in photos["pages"].items()]
	lines += ["", f"Two pictures must agree within {photos['limit']}.", "", "| Opening | x | y | Seen again |", "| --- | --- | --- | --- |"]
	lines += [
		f"| {name}: {spatial.MEASURED_PART[name]} | {item['x']} | {item['y']} | " + ", ".join(f"{check['page']} {check['offset']}{'' if check['enclosed'] else ' (outside its controls)'}" for check in item["checks"]) + " |"
		for name, item in photos["positions"].items()
	]
	below = photos["underside"]
	lines += [
		"", f"The opto pair under the left ramp lies just outside the controls; its disc on the switch drawing confirms it. Measured on the underside alone, with the board's two rear corners added as controls "
		f"({below['controls']} controls, largest leave-one-out error {below['leave_one_out_max']}):", "",
	]
	for name, item in below["parts"].items():
		lines.append(f"- {name}: ({item['x']}, {item['y']}), {spatial.MEASURED_PART[name]}" + (f"; {item['object_offset']} from the table's {item['object']}" if "object" in item else "; outside the controls, confirmed by its disc on the lamp drawing") + ".")
	lines += ["", "## Photographs taken at an angle", "", "| View | Picture | Controls | RMS error in pixels |", "| --- | --- | --- | --- |"]
	lines += [f"| {key} | {photo['locator']} | {photo['controls']} | {photo['rms_pixels']} |" for key, photo in views["photos"].items()]
	lines += ["", "| Placement | Recorded | Photographs | Back-panel drawing | Spread, mixed and worst |", "| --- | --- | --- | --- | --- |"]
	for name, row in placements()[0].items():
		if "cameras" not in row:
			continue
		camera = row["cameras"]
		drawn = " and ".join(str(value) for value in camera["drawing"].values()) if "drawing" in camera else "-"
		where = f"x {camera['x']}" if "drawing" in camera else f"({camera['x']}, {camera['y']})"
		recorded = f"x {row['x']}, y {row['y']}" + (f" (the table's y is {row['raw_y']})" if "raw_y" in row else "")
		lines.append(f"| `{name}` | {recorded} | {where}, {camera['offset']} away | {drawn} | {camera['mixed']} and {camera['worst']} |")
	lines += [
		"", f"Parts on the back panel are recorded at y = 0. Photographs and drawing must agree along the panel within {spatial.PANEL_AGREEMENT}, and the mixed spread must stay within {views['limit']}.",
		"", "## Explicit projections", "",
	]
	lines += [f"- {'Switch' if entry['group'] == INPUT else 'Solenoid'} {entry['address']}: {entry['reason']}" for entry in report["projections"]]
	lines += [
		"", "## Counts", "",
		f"- Placements: {report['placement_count']} ({', '.join(f'{key} {value}' for key, value in report['placement_status_counts'].items())})",
		f"- Located input addresses: {len(report['resolved_input_addresses'])}",
		f"- Located output bindings: {len(report['resolved_output_bindings'])}",
	]
	lines += [f"- Inputs with a controlled `{reason}` record: {len(values)}" for reason, values in report["not_applicable_inputs"].items()]
	lines += [f"- Outputs with a controlled `{reason}` record: {len(values)}" for reason, values in report["not_applicable_outputs"].items()]
	lines += [
		"", "## Retained evidence", "",
		f"- Table extraction: {EXTRACTION_FILE_COUNT} files, manifest SHA-256 `{EXTRACTION_MANIFEST_SHA256}`.",
		f"- Operators manual SHA-256 `{MANUAL_SHA256}`, preliminary manual SHA-256 `{PRELIMINARY_SHA256}`; committed excerpts under `evidence/excerpts/{MACHINE_ID}/`.",
		*(f"- `external:pinmame-review-artifacts/{name}/`, manifest SHA-256 `{digest}`." for name, digest in evidence["retained_folders"].items()),
		"",
	]
	return "\n".join(lines)


# --- Knowledge note ----------------------------------------------------------------------------------------------------
KNOWLEDGE_NOTE = """# Airborne (Capcom, 1996)

Airborne is Capcom Coin-Op's air-show pinball of March 1996 (IPDB 3783, model AIR3001, 1,350 built), designed by Claude Fernandez: two flippers, two drop-target banks, a control tower the ball circles, and an
"injector" at the rear that the player fires with a flipper button to knock the ball into one of three jet lanes. This note collects what a table author needs beyond the structured definition
`machines/author-ready/capcom/airborne-1996.json`.

## Identity and drivers

One physical machine, three drivers with the same switch mask, flippers and address map: `abv106` (1.6, the root), `abv105` (1.5) and `abv106r` (redemption 1.6). Only `abv106` publishes solenoid 51, the ROM's
flipper-enable state. All runs for this record used `abv106`; the other two were not run.

`abv106r` is recorded as compatible, not identical. The manual describes one playfield and one set of parts for all software; its REDEMPTION menu is "not available in all versions" and pays out through an optional ticket or token
dispenser. The ticket notch switch is 14. PinMAME publishes no dispenser motor or coil, so a redemption build needs the dispenser modelled outside the emulator.

IPDB gives the project number as PB-2; the machine's own drawings and wiring diagrams print PB-4.

## Controller and addresses

- **Switches.** 1-8 are cabinet inputs on the CPU board, 9-16 the second cabinet group (slam 9, tilt 10, buy-in 11), 17-80 the matrix on the switch board. Write a closed contact or a blocked beam as 1: PinMAME's
  mask already inverts the twelve optos (29-31, 39, 44-47, 63, 72-74). `normally_closed` is true only for them.
- **Flipper buttons.** Press 84 (left) and 82 (right). PinMAME copies them into 5 and 6 every frame, so writing 5 or 6 does not last.
- **Solenoids.** 1-32 are the driver outputs; 18 is not fitted. 45/46 repeat 10, 47/48 repeat 9. 33-44, 49 and 50 never change.
- **Lamps.** 1-64 and 65-128 are two 8x8 matrices. 129 and 130 are the board LEDs.
- **Lamp numbers.** The lamp drawing counts playfield lamps without a gap, but the ROM's position 38B, public 88, is a backbox lamp. So drawing numbers from 88 on are one below the public lamp: disc 88 is public 89. 105-128 are
  backbox lamps too.
- **General illumination is controlled.** Every G.I. lamp sits in the matrix, several of them in pairs, and the ROM blinks them in its light shows. There is no uncontrolled string on the playfield.

The ROM's tests print every name and wire (`evidence/excerpts/capcom.airborne.1996/service-tests.md`), and names here follow it where the manual differs: 9 NIGHT VISION (manual NIGHT FLYING), 7 and 71 LEFT and RIGHT SPECIAL
(manual LEFT and RIGHT INLANE), 40 and 81 as the drop targets' stunt lamps, 74-76 as the three jets at the right ramp. The manual's S12, NEAR RIGHT SAUCER, is the right outlane gate.

## Ball path

1. The trough coil (2) serves the ball from 31 to the shooter lane (27). The ROM repeats the pulse about once a second until 31 clears.
2. The plunger shot climbs to the top ramp, which runs along the back panel. The injector (29) stands there. The first flipper press fires it. Well timed, it knocks the ball into the left (44), centre (46 and 47) or right jet lane (45).
3. A ball the injector misses runs on around the left side, over the high orbit switch (75).
4. The right ramp (55) leads to the same top ramp and arms the injector again.
5. A drained ball closes 28; coil 1 returns it to the trough, which fills from 31 to 29.

## The injector

The ROM fires 29 once per trip: on the first press after the ball leaves the shooter lane, or after 55. Further presses only move the flippers. A press after a top lane switch did nothing, and in the dogfight mayhem neither 55 nor 75 armed it. The manual says the same:
any time the ball goes up the right ramp or off the plunger, not during Air Mayhem. The mechanism is a plate with two rods in the back panel, pushed out by a crank and drawn back by two springs.

## Locks

There are four places that hold a ball.

- **Jet lock (46, 47; coil 30).** A post holds the front ball at 47. The ROM serves the next ball, and when that one rests at 46 it fires 30 and starts the two-ball dogfight. Only one ball can be stored here. The manual adds that a ball left by an earlier game stays,
  and that the next player can then start the mayhem with a single shot.
- **Left saucer (57; coil 8).** Lit as a lock by S-H-O-W. The ROM fired 8 each time the saucer closed in the runs.
- **Right saucer lock (56; coil 32).** Lit by A-I-R. The ball reaches it from under the raised left ramp, along the rear and through the ball eject diverter (31). The display then offers EJECT COPILOT? NO / YES, answered with the flipper buttons.
- **Left outlane lock (36, 39; coils 6 and 7).** Each time 36 closes the ROM opens the door with 7 for about a second. At 39 it fires 7 again and 6 a third of a second later, and the ball goes back up the outlane. This is the first ball's kickback. Both left
  standups make it a lock.

With three balls held at 56, 57 and 47 the harness saw no multiball start, so how the ROM opens the three-ball mayhem was not observed. The manual's rules are in `evidence/excerpts/capcom.airborne.1996/rules.md`.

## The left ramp and its two versions

The ramp's entrance is a hinged flap. On the production machine it rests down: the ball climbs it, passes the opto 63 and circles the tower. Coil 19 lifts it, and the ball can roll beneath it past the opto 72 to the right saucer lock. In the runs the ROM
lifted it when A-I-R was complete and dropped it the moment the ball reached 56.

Early machines have a prototype ramp that rests up. Adjustment B2-04, L. RAMP RELAXES DOWN, must match the ramp: YES (the default) for production, NO for the prototype. With the wrong setting the coil can burn out. In a recreation the wrong setting inverts the ramp,
so leave the default and model the production ramp.

The production mechanism has a micro switch, 67, that is closed while the ramp is down. The manual's switch table and drawings do not have it, and the retained table never sets it. The ROM's Switch Test names it and plays without it.

## Tower and fly-by

After circling the tower the ball meets the fly-by diverter (17). At rest it sends the ball into a short exit, past the tower exit switch (64), to the left flipper: a tower buzz. With 17 on, the ball runs along the rear to the right side: a tower flyby.
The ROM fires 17 when the ball passes 63. The tower's red dome is lamp 31; the two lamps in its foot are lamp 29.

## Parts the sources disagree on

- **64 and 75** are printed as optos in the switch table. Both are contacts: the ROM's test grid, the wiring sheet and PinMAME's mask agree, and the level 3 ramp's parts list has a micro switch for 64.
- **The TOWER FLASHER.** The solenoid table prints it as a second load of S22. The drawing has one disc 22, no parts list has the lamp, and photographs of two machines show none in the clear tower. It is not recorded.
- **S27** lists one lamp in the solenoid table but drives two, left and right of the injector on the back panel.
- **77** was a jumper for the ramp version in software before 1.2. It is unused now.
- **12** is drawn as BALL SAVER on the wiring sheet. Neither the manual nor the ROM has it.

## Flashers

Each flasher output except S27 also drives one or two lamps in the backbox, which the device notes count. S21-S25 and S28 stand under the inserts of the six stunt lamps, next to the #44 lamp of that insert, so such an insert has two independent lights. S20 and S26 have yellow domes on the ramps.

## Retained table

The RC 4 table by robbo43 and DCrosby runs `abv106` and is the source of most coordinates. Its defects, so that nobody copies them:

- Public lamps 92 and 93 are bound one address too low.
- S21-S25 and S28 drive nothing.
- It never sets switch 67.
- Its trigger for 72 stands about 0.08 from the opening on the real board.
- It lowers the left ramp when lamp 48 lights, not when 19 goes off. Following 19 is simpler and matches the ROM.

## Spatial evidence

The manual's drawings print their numbers without leaders, so each disc only confirms a place nearby. The back panel's parts were placed from three photographs of one machine and the exploded drawing. `reports/spatial/capcom/airborne-1996.md` has every check and the documented projections:
the trough under the apron, the outlane lock's opto and the ramp's micro switch.

## Sources

- Capcom operators manual, 03/28/96, and the preliminary manual, 2/12/96, from IPDB; the schematic diagrams with the PB-4 wiring sheets; three service bulletins. Excerpts are under `evidence/excerpts/capcom.airborne.1996/`.
- The ROM's own Switch, Solenoid and Lamp Tests and three short games, run on LibPinMAME (`evidence/runtime/capcom/airborne-service-diagnostics.json`).
- PinMAME `src/wpc/capgames.c`, `capcom.c` and `core.c` at the pinned revision.
- The RC 4 table and its script, with the VPinMAME `Capcom.vbs` it loads.
- IPDB's photograph of a bare board and a Pinside seller's photographs of a production machine (`playfield-photographs.md` in the excerpts).
"""


def artifacts() -> dict[Path, bytes]:
	definition = build()
	report = build_spatial_report(definition)
	return {
		DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), KNOWLEDGE_PATH: KNOWLEDGE_NOTE.encode("utf-8"),
		SPATIAL_REPORT_PATH: canonical_bytes(report), SPATIAL_REPORT_MARKDOWN_PATH: render_spatial_report(report).encode("utf-8"),
	}


def generate() -> Path:
	if PARTIAL_PATH.exists():
		raise RuntimeError(f"refusing to write the author-ready record beside a partial one: {PARTIAL_PATH.relative_to(ROOT).as_posix()}")
	for path, data in artifacts().items():
		write_text(path, data.decode("utf-8"))
	return DEFINITION_PATH


def check() -> None:
	runtime.check_seed_against_evidence()
	runtime.check_service_excerpt()
	for path, data in artifacts().items():
		if not path.is_file() or path.read_bytes() != data:
			raise RuntimeError(f"Airborne artifact drifted from its curator: {path.relative_to(ROOT).as_posix()}")
	if PARTIAL_PATH.exists():
		raise RuntimeError(f"a partial copy of the author-ready record exists: {PARTIAL_PATH.relative_to(ROOT).as_posix()}")
	print("Airborne definition, seed, knowledge note and spatial review match their curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="refuse drift between the curator and every artifact it writes")
	mode.add_argument("--regenerate", action="store_true", help="write the definition, its seed, the knowledge note and the spatial review")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="write the retained extraction's manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="verify the retained extraction against its pinned manifest")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		print(f"Airborne extraction manifest written: {write_extraction_manifest(configured_vpx_sources_root())}")
	elif args.verify_extraction:
		verify_extraction_manifest(configured_vpx_sources_root())
		print("Airborne retained extraction matches its pinned manifest.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate().relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
	main()

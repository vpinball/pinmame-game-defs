"""Curate the physical Stern Monopoly (2001) machine definition.

The builder is side-effect free and deterministic: it embeds every reviewed label, wiring detail and runtime-derived
fact as a literal and reads two committed seeds, the placements (tools/monopoly_2001_spatial_seed.py rebuilds
them from the retained table) and the factory drawing callouts, so regeneration reproduces the canonical artifact
byte for byte without the external evidence roots. ``--check`` refuses drift, and ``--regenerate`` is the only path
that writes the definition, its knowledge note and its spatial report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
	sys.path.insert(0, str(ROOT / "src"))
if str(ROOT / "tools") not in sys.path:
	sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes, write_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
import drawing_callouts  # noqa: E402


MACHINE_ID = "stern.monopoly.2001"
NAME = "Monopoly"
SLUG = "monopoly-2001"
DEFINITION_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
STALE_PARTIAL_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}.md"
SPATIAL_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-spatial.json"
CALLOUT_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-callouts.json"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / f"reports/spatial/stern/{SLUG}.md"
RUNTIME_EVIDENCE_PATH = "evidence/runtime/whitestar/monopoly-2001-service-tests-and-gameplay.json"
RUNTIME_233_PATH = "evidence/runtime/whitestar/monopoly-2001-monop233-flippers.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4505.monopoly"
IDENTITY_OPDB_SOURCE = "opdb.g48w3.monopoly"
MANUAL_SOURCE = "manual.stern.monopoly.2001"
BULLETIN_130_SOURCE = "bulletin.stern.monopoly.130"
BULLETIN_131_SOURCE = "bulletin.stern.monopoly.131"
BULLETIN_135_SOURCE = "bulletin.stern.monopoly.135"
VPX_TABLE_SOURCE = "vpx-table.monopoly-jpsalas-1-2"
VPX_SCRIPT_SOURCE = "vpx-script.monopoly-jpsalas-1-2"
VPX_EXTRACTION_SOURCE = "vpx-extraction.monopoly-jpsalas-1-2"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.monopoly.service-tests-and-gameplay"
RUNTIME_233_SOURCE = "runtime.monopoly.monop233"
ROM_SOURCE = "rom.stern.monopoly.3-20"
ROM_233_SOURCE = "rom.stern.monopoly.2-33"
SCAN_SOURCE = "scan.monopoly.bare-playfield"
UNDERSIDE_PHOTO_SOURCE = "photo.monopoly.underside"
BANK_SIGN_PHOTO_SOURCE = "photo.monopoly.roll-and-collect-sign"
SCOOP_SIGN_PHOTO_SOURCE = "photo.monopoly.chance-sign"
RAILROAD_SIGN_PHOTO_SOURCE = "photo.monopoly.railroad-sign"
OUTLANE_PHOTO_SOURCE = "photo.monopoly.outlane-posts"
OUTLANE_PHOTO = ("image-16.jpg", "7d6c0ebcc3acf8b92ec02619147f1ca2518453b82d26aa06d6c6188d423b0e3c")
CALLOUT_SOURCE = "drawing-callouts.monopoly.2026-12-24"

RUNTIME_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "f94360f576c9e6653b743c28a746b584699204375c908e9a96672929da20cf20"
ROM_233_ARCHIVE_SHA256 = "07cc202fabde68c4c7771a078dda397ee7abd81e1fe3c6796bd761177bf60bf0"
# Retained harness run directory -> SHA-256 of its manifest.json (tools/monopoly_2001_runtime_evidence.py pins the same values).
RUN_MANIFESTS = {
	"monopoly-bank-door-gameplay": "67a440654edd0f11f2e913e16c75f4c41b1a5427d53f9b42dd5343d7c5a40844",
	"monopoly-bank-door-test": "d565f496345336ab912d4e4ce567812dccd7becfe6744387e555dd991e8f4274",
	"monopoly-dedicated-switch-test": "f65b599d13479432a9aaad84390e2bddde718216b1e0a5ed1dd77496b7455dc8",
	"monopoly-electric-company-test": "86e3d19d15cbe6398a7f11d43a9d90bfb905fd04f382d411d87d56cd1fc81698",
	"monopoly-flippers-and-tilt": "bd284bc368381825ad4c5fba6e0fbdf9730e166b9fc0ce7e402c9ac13d86923c",
	"monopoly-lock-kicker": "898d46bd8ede3fccef2d77ce476249716cf1e8c9a1724ad775b1d4d222f8ebde",
	"monopoly-locks-and-multiball": "12161fc4de62b8d85e61520524a42ba7c363943caee9f63a2854de1d36388a7b",
	"monopoly-ramps-and-orbits": "c2ecf89ab5a4416d708ffecaa181e20b1e519a3bd5aa2f34dcf23fedfe39c422",
	"monopoly-shots-gameplay": "91bd7461809f9d4a2753d54b41a6821080d5d0b2d9ddf0ebf2f03c5a276e5629",
	"monopoly-single-coil-test": "9c460d67138e0d3c598719b4422f553fc947f65fcdf3d2a9f276cd78a1985087",
	"monopoly-single-lamp-test": "002f46ab1e9f424990b7aa252bfb231392e406860350df698202ea3bd1a16951",
	"monopoly-stacking-opto": "0bdf25a174ff14c43f0a13e2d3ad840668c260d0c20a723708f0c921ded0db81",
	"monopoly-switch-test": "0b052b040071bf0dd60828916158cbf7c282e404d1410e23c52b6c270de80e34",
	"monopoly-water-works-test": "78c65f99b523d6bbbb1f22e0f3b74f9c42935f59b13f9253ee87945be5bce838",
}
RUN_MANIFESTS_233 = {"monop233-flippers-and-tilt": "cd8cac233dbb46a8ae4b8c54490355358386de3c8842168c0336ad51945ae9ca"}

TABLE_NAME = "Monopoly (Stern 2001).vpx"
TABLE_SHA256 = "f3daad3b47aa22edb8b91c06c56ad889b7e6d6e3cb0aa29a658f5c0343265505"
READABLE_COPY_SHA256 = "b88b37d6a2ac3f490197bc8867921550599d4ac53cfd34aa8099d69184e1a613"
SCRIPT_SHA256 = "07ab03e016d4448313f21820c741b383321fdb8e0c2626bb87a855203c1931c4"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2115.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2115"
EXTRACTION_FILE_COUNT = 945
EXTRACTION_TOTAL_BYTES = 30080115
EXTRACTION_MANIFEST_SHA256 = "56c1cea89dce21438d56bb627227a5480c1b50592f954708343c4cbf135fe8dd"
EXTRACTION_NAME = "derived/monopoly-gate-type"
EXTRACTION_RELATIVE_PATH = Path(f"stern/{SLUG}/{EXTRACTION_NAME}")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path(f"stern/{SLUG}/{EXTRACTION_NAME}.manifest.json")

MANUAL_SHA256 = "cfe48605625a5dc2e16bda6d1dec9b138fa1d78ec891e59c1bdfce64b1079456"
MANUAL_ORIGINAL_NAME = "Stern_2001_Monopoly_Manual.pdf"
MANUAL_URL = f"https://web.archive.org/web/20241202143931id_/https://www.ipdb.org/files/4505/{MANUAL_ORIGINAL_NAME}"
IPDB_CAPTURE_SHA256 = "61564c0df75952f65025f4c0abf2d8ae550fe3a22e12e7b56feb5e7663500236"
SCAN_SHA256 = "1f5925cf46bf64b9bf906f59f0009e3e0aeeca9657a29aa35b549ad09787c195"
SCAN_ORIGINAL_SHA256 = "c2c258bb1778e0cd40446576abbe30a4b5daa073af3637d2c82a117dd85815a8"
VPM_SEGA_SHA256 = "d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
EXCERPT_CREDIT = "curator, read from the rendered page"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"
CPU_BOARD = "Whitestar CPU/Sound board"
IO_BOARD = "Whitestar I/O Power Driver board"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


# --- Drivers -----------------------------------------------------------------------------------------
_SHARED = "monopoly.c gives every driver the same hardware record, so routing, lamp columns, both displays and the boards are identical."
_NO_FAST_FLIP = (
	" se.c enables its fast-flip watch only for a driver whose name begins with monopoly, so this driver never raises public 15; a host "
	"must not wait for that address to enable the flippers."
)


def _language(name: str) -> str:
	return f"CPU 3.20 with the {name} display ROM. {_SHARED}{_NO_FAST_FLIP}"


DRIVER_NOTES = {
	"monopoly": (
		f"CPU 3.20 with the English display ROM, the version the retained table loads. {_SHARED} It is the only driver that publishes the game-on state at public 15. "
		"The pinned source notes that the 3.20 CPU ROM has a broken random generator: the dice always roll the same number, and it can crash."
	),
	"monopolf": _language("French"), "monopolg": _language("German"), "monopoli": _language("Italian"), "monopoll": _language("Spanish"),
	"monopole": f"CPU 3.03 in English. {_SHARED}{_NO_FAST_FLIP}",
	"monop301": f"CPU 3.01 in English. {_SHARED}{_NO_FAST_FLIP}",
	"monop251": f"CPU 2.51 in English. {_SHARED}{_NO_FAST_FLIP}",
	"monoi251": f"CPU 2.51 in Italian. {_SHARED}{_NO_FAST_FLIP}",
	"monop233": f"CPU 2.33 in English. {_SHARED}{_NO_FAST_FLIP} A harness run confirms the same flipper addresses, the same tilt behavior and no public 15.",
}

# source -> (retained file, SHA-256, original address, subject)
_GALLERY = "https://pinside.com/pinball/machine/monopoly/gallery"
PHOTOS = {
	UNDERSIDE_PHOTO_SOURCE: ("pinside-1209463.jpg", "925e61029d1b6d0c6c0ca12d00aa4653c5c552d5353d897cf6deb6d333c3025b", "photograph of the underside at the 3000 WHEN FLASHING insert: a small bayonet socket on yellow and red wires (lamp 50) beside the #89 bulb's socket on orange and violet wires (flasher 20)"),
	BANK_SIGN_PHOTO_SOURCE: ("pinside-7747.jpg", "d614b261e3d61e4c306fce56f51df5484a0fc39eee07188de265653cdd90f1c7", "photograph of the sign by the bank: ROLL & COLLECT with a yellow bulb above EXTRA BALL with a red one"),
	SCOOP_SIGN_PHOTO_SOURCE: ("pinside-7752.jpg", "6591b26702626e88605754ebb4293fb883e0cf13dea3e75fc150ed56997129a9", "photograph of the sign over the Chance scoop: COLLECT CHANCE CARD above COLLECT COMMUNITY CHEST, both with yellow bulbs"),
	RAILROAD_SIGN_PHOTO_SOURCE: ("pinside-7756.jpg", "4b09f95997e5691dcb69d17013917345c0636c7c4c65b3b9f4de87069d0fa6c0", "photograph of the sign at the metal ramp: RELIGHT JACKPOT with a red bulb above ADVANCE TO NEXT RAILROAD with a blue one"),
}


# --- Switch data -------------------------------------------------------------------------------------
# address -> (label, grid text, grid location line, page 34 part cell, switch type, availability, roles, pulse)
MICRO, LEAF, OPTO, BUTTON = "microswitch", "leaf", "opto", "button"
_BANK_OPTO = "Transmitter Bd 520-5218-00 / Receiver Bd. 520-5210-00"
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Post Save Button", "LEFT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "on Coin Door", "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "on Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "on Coin Door", "(Future Use)", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Post Save Button", "RIGHT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", BUTTON, "optional", ("cabinet.post-save.right",), False),
	9: ("Chance Scoop", "CHANCE SCOOP", "on Assembly", "180-5183-00", MICRO, "used", ("ball.position",), False),
	10: ("Railroad Ramp", "RAILROAD RAMP", "Above Playfield", "180-5087-00", MICRO, "used", ("ball.path",), True),
	11: ("4-Ball Trough 1 (Left)", "4-BALL TROUGH #1", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	12: ("4-Ball Trough 2", "4-BALL TROUGH #2", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	13: ("4-Ball Trough 3", "4-BALL TROUGH #3", "on Assembly", "180-5119-02", MICRO, "used", ("ball.position",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", "on Assembly", "BOT TRANS: 515-5073-00, BOT REC: 515-5074-00", OPTO, "used", ("ball.position",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", "on Assembly", "TOP TRANS: 515-5073-00, TOP REC: 515-5074-00", OPTO, "used", ("ball.path",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "Under Playfield", "180-5157-00", MICRO, "used", ("ball.position",), False),
	17: ("Left Top Lane A", "LEFT TOP LANE ( A )", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	18: ("Middle Top Lane B", "MIDDLE TOP LANE ( B )", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	19: ("Right Top Lane C", "RIGHT TOP LANE ( C )", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	20: ("Lockup 1 (Top)", "LOCKUP 1 (TOP)", "Under Playfield", "180-5178-00", MICRO, "used", ("ball.position",), False),
	21: ("Lockup 2 (Middle)", "LOCKUP 2", "Under Playfield", "180-5179-00", MICRO, "used", ("ball.position",), False),
	22: ("Lockup 3 (Bottom)", "LOCKUP 3 (BOTTOM)", "Under Playfield", "180-5180-00", MICRO, "used", ("ball.position",), False),
	25: ("Right Orbit", "RIGHT ORBIT", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	26: ("Electric Company", "ELECTRIC COMPANY", "on Assembly", "180-5186-00", MICRO, "used", ("ball.position",), False),
	27: ("Dice Eject Lane", "DICE EJECT LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	28: ("Left Orbit", "LEFT ORBIT", "Under Playfield", "500-6227-01", MICRO, "used", ("ball.path",), True),
	29: ("Water Works Eject", "WATERWORKS EJECT", "on Assembly", "180-5187-00", MICRO, "used", ("ball.position",), False),
	30: ("Water Works Mini-Flipper Home", "WWORKS MINI FLIPPER", "on Assembly", "180-5119-00", MICRO, "used", ("position.home",), False),
	31: ("Center Ramp", "CENTER RAMP", "on Ramp Asm.", "180-5087-00", MICRO, "used", ("ball.path",), True),
	**{32 + n: (f"Bank Opto {n}{side}", f"BANK OPTO {n}{side.replace('Left', 'L').replace('Right', 'R')}", "on Assembly", _BANK_OPTO, OPTO, "used", ("ball.path",), True) for n, side in ((1, " (Left)"), (2, ""), (3, ""), (4, " (Right)"))},
	38: ("Cop Drop Target", "COP DROP TARGET", "", "180-5158-00", MICRO, "used", (), False),
	39: ("Left Ramp Mid", "LEFT RAMP MID", "on Ramp Asm.", "180-5087-00", MICRO, "used", ("ball.path",), True),
	41: ("Lower Bottom Pop", "LOWER BOTTOM POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	42: ("Lower Right Pop", "LOWER RIGHT POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	43: ("Lower Left Pop", "LOWER LEFT POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	44: ("100K Stand-Up", "100K STANDUP", "Under Playfield", "515-5162-06", LEAF, "used", (), True),
	45: ("Spinner", "SPINNER", "on Assembly", "180-5010-04", MICRO, "used", (), True),
	46: ("Cop Stand-Ups", "COP STANDUP X2", "Under Playfield", "515-5162-06", LEAF, "used", (), True),
	47: ("Free Parking Stand-Up", "FREE PARKING", "Above Playfield", "515-5967-06", LEAF, "used", (), True),
	48: ("Right Ramp", "RIGHT RAMP", "on Ramp Asm.", "180-5087-00", MICRO, "used", ("ball.path",), True),
	49: ("Upper Left Pop", "UPPER LEFT POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	50: ("Upper Right Pop", "UPPER RIGHT POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	51: ("Upper Bottom Pop", "UPPER BOTTOM POP", "on Assembly", "180-5015-03", LEAF, "used", (), True),
	52: ("Dice Eject", "DICE EJECT", "on Assembly", "180-5186-00", MICRO, "used", ("ball.position",), False),
	54: ("Start Button", "START BUTTON", "Cabinet Front", "180-5174-00", BUTTON, "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", "on Coin Door", "180-5022-00", LEAF, "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "Inside Cabinet", "HANGER 535-5319-00, CONTACT 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", "Under Playfield", "500-6227-01", MICRO, "used", ("ball.path",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", "Under Playfield", "500-6227-02", MICRO, "used", ("ball.path",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", "on Assembly", "180-5054-00", LEAF, "used", (), True),
	60: ("Right Outlane", "RIGHT OUTLANE", "Under Playfield", "500-6227-01", MICRO, "used", ("ball.path",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", "Under Playfield", "500-6227-01", MICRO, "used", ("ball.path",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "on Assembly", "180-5054-00", LEAF, "used", (), True),
}
UNUSED_SWITCHES = (23, 24, 32, 37, 40, 53, 63, 64)
MATRIX_DRIVE = [("GRN-BRN", "CN5-P1"), ("GRN-RED", "CN5-P3"), ("GRN-ORG", "CN5-P4"), ("GRN-YEL", "CN5-P5"), ("GRN-BLK", "CN5-P6"), ("GRN-BLU", "CN5-P7"), ("GRN-VIO", "CN5-P8"), ("GRN-GRY", "CN5-P9")]
MATRIX_RETURN = [("WHT-BRN", "CN7-P9", "U400"), ("WHT-RED", "CN7-P8", "U400"), ("WHT-ORG", "CN7-P7", "U400"), ("WHT-YEL", "CN7-P6", "U400"), ("WHT-GRN", "CN7-P5", "U401"), ("WHT-BLU", "CN7-P3", "U401"), ("WHT-VIO", "CN7-P2", "U401"), ("WHT-GRY", "CN7-P1", "U401")]
SWITCH_NOTES = {
	1: "Fitted on UK games only, under the left flipper button, for the Post Save feature. In the runs, with the country set to USA, it did nothing.",
	3: "Wired for a future coin slot; no switch is fitted.",
	7: "Wired for a future coin slot; no switch is fitted.",
	8: "Fitted on UK games only, under the right flipper button, for the Post Save feature. In the runs, with the country set to USA, it did nothing.",
	9: "A ball in the scoop closes it.",
	10: "A gate switch on the wire ramp of the metal ramp.",
	20: "The rear one of three switches on one bracket below the lock lane.",
	21: "The middle one of three switches on one bracket below the lock lane.",
	22: "The front one of three switches on one bracket below the lock lane, where the first locked ball rests against the lock kicker.",
	26: "A ball in the eject hole under the Electric Company sign closes it.",
	29: "A ball in the Water Works hole closes it. No coil belongs to this hole: the rotating mini flipper knocks the ball out.",
	30: (
		"The roller switch rides on the driven wheel of the mini flipper and closes once per turn, at the home position. The ROM's Water Works Test, manual page 26 and "
		"service bulletin 130 call it SW.40, but matrix position 40 is unused: in the test the home box followed public 30 and never public 40. "
		"LibPinMAME overwrites public 30 from its own simulation of the flipper, so a host's writes do not last. In a VPinMAME build that line is compiled out and the table must write 30 itself: 1 at home, 0 elsewhere."
	),
	31: "A gate switch where the centre entrance reaches the left plastic ramp.",
	38: "Closed while the target is down.",
	39: "A gate switch in the left entrance of the left plastic ramp.",
	45: "One pulse per half turn or turn of the spinner; no source prints the count.",
	46: "Two targets side by side, wired in parallel.",
	47: "The target stands on the left plastic ramp's assembly, above the playfield, in the left rear corner.",
	48: "A gate switch at the rear end of the right plastic ramp.",
	49: "The part table on PDF page 34 misprints its row as 4.",
}

# address -> (label, printed name, wire, connector, location, roles, switch type, normally closed, printed input)
DEDICATED = {
	-3: ("Coin Door Memory Protect", "Memory Protect Switch", "BLK-RED", "CN6-P12", "coin door", ("cabinet.memory-protect",), "microswitch", False, None),
	-2: ("Volume / Service Left (Red)", "#6 VOLUME (RED BUTTON) (In Test: LEFT)", "GRY-BLU", "CN6-P8", "coin door", ("service.left",), "button", False, "DS-6"),
	-1: ("Service Credit / Service Right (Green)", "#7 SERV. CRED. (GREEN BUTTON) (In Test: RIGHT)", "GRY-VIO", "CN6-P9", "coin door", ("service.right",), "button", False, "DS-7"),
	0: ("Begin Test / Service Enter (Black)", "#8 BEGIN TEST (BLACK BUTTON) (In Test: ENTER)", "GRY-BLK", "CN6-P10", "coin door", ("service.enter",), "button", False, "DS-8"),
	81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S. (End-of-Stroke)", "GRY-YEL", "CN6-P6", "playfield", ("flipper.lower.right.eos",), "leaf", True, "DS-4"),
	82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", "cabinet", ("flipper.lower.right.button",), "button", False, "DS-3"),
	83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S (End-of-Stroke)", "GRY-RED", "CN6-P3", "playfield", ("flipper.lower.left.eos",), "leaf", True, "DS-2"),
	84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", "cabinet", ("flipper.lower.left.button",), "button", False, "DS-1"),
	88: ("Upper Right Flipper Button", "#5 UPPER FLIPPER BUTTON (Double-Stacked with DS-3)", "GRY-GRN", "CN6-P7", "cabinet", ("flipper.upper.right.button",), "button", False, "DS-5"),
}

SWITCH_SCRIPT = {
	**{n: "cvpmBallStack bsTrough (Initsw 0,13,12,11,14, line 109)" for n in (11, 12, 13, 14)},
	15: "trigger sw15 holds 15 while a ball is on it (lines 475-476)",
	9: "cvpmBallStack bsChance (Initsw 0,9, line 122)", 16: "cvpmImpulseP on sw16 (line 173)",
	10: "gate sw10 pulses 10 (line 552)", 39: "gate sw39 pulses 39 (line 554)", 48: "gate sw48 pulses 48 (line 556)", 31: "gate sw31 pulses 31 (line 558)",
	17: "trigger sw17 holds 17 (lines 499-500)", 18: "trigger sw18 holds 18 (lines 502-503)", 19: "trigger sw19 holds 19 (lines 505-506)",
	20: "kicker Lock3 holds 20 (line 1137)", 21: "kicker Lock2 holds 21 (line 1132)", 22: "kicker Lock1 holds 22 (line 1127)",
	25: "trigger sw25 holds 25 (lines 490-491)", 27: "trigger sw27 holds 27 (lines 493-494)", 28: "trigger sw28 holds 28 (lines 496-497)",
	26: "saucer bsSaucerEC holds 26 (line 133)", 52: "saucer bsSaucerDE holds 52 (line 141)", 29: "saucer bsSaucerWW holds 29 (line 149)",
	30: "set to 1 once at table start (line 183); the moving home position is written to 40 instead (line 379), a table defect",
	**{n: f"trigger sw{n} writes 0 while a ball is on it and 1 otherwise (lines {151 + n} and {443 + 2 * n}-{444 + 2 * n})" for n in (33, 34, 35, 36)},
	38: "target sw38 sets 38 when hit (line 541); DropReset clears it (line 296)",
	41: "bumper sw41 pulses 41 (line 469)", 42: "bumper sw42 pulses 42 (line 470)", 43: "bumper sw43 pulses 43 (line 468)",
	49: "bumper sw49 pulses 49 (line 465)", 50: "bumper sw50 pulses 50 (line 466)", 51: "bumper sw51 pulses 51 (line 467)",
	44: "target sw44 pulses 44 (line 522)", 45: "spinner Spinner1 pulses 45 (line 547)", 46: "one target sw46 pulses 46 (line 532)", 47: "target sw47 pulses 47 (line 527)",
	56: "vpmNudge.TiltSwitch = swTilt (line 102)",
	57: "trigger sw57 holds 57 (lines 478-479)", 58: "trigger sw58 holds 58 (lines 481-482)", 60: "trigger sw60 holds 60 (lines 484-485)", 61: "trigger sw61 holds 61 (lines 487-488)",
	59: "slingshot sw59 pulses 59 (line 427)", 62: "slingshot sw62 pulses 62 (line 445)",
}

# What the ROM did when a run closed the switch.
GAMEPLAY_RESPONSE = {
	5: "each coin pulsed the optional coin meter output (24)",
	9: "a ball resting there was kicked out by 12 about 11 s later, after the ROM had started Board Chase",
	10: "it scored 100,000",
	20: "closed in attract mode while one ball was missing from the trough, it made the ROM fire the lock kicker (8) again and again",
	21: "with 20 and 22 open in attract mode it made the ROM fire the lock kicker (8); as the second locked ball it brought ball 3 into play",
	22: "in attract mode it made the ROM fire the lock kicker (8); with LOCK lit it held the first locked ball and the ROM served ball 2 (1)",
	25: "it raised the top lane post (32) 0.17 s later for about 2 s",
	26: "a ball resting there was kicked out by 26 after about 4.7 s",
	31: "with LOCK dark it scored 50,000 and energized the left ramp diverter (30) for about 5 s; with LOCK lit the diverter stayed at rest",
	**{n: "clearing the beam again made the ROM open the bank (13) within 0.2 to 1.5 s" for n in (33, 34, 35, 36)},
	38: "held closed in Board Chase, it made the ROM fire the reset (7) about three times a second for about 6 s",
	39: "it energized the left ramp diverter (30) for about 5 s",
	41: "it fired the lower bottom bumper (5)", 42: "it fired the lower right bumper (4)", 43: "it fired the lower left bumper (3)",
	48: "it energized the right ramp diverter (31) for about 2 s; with two balls locked it started multiball instead and 31 stayed at rest",
	49: "it fired the upper left bumper (9)", 50: "it fired the upper right bumper (10)", 51: "it fired the upper bottom bumper (11)",
	52: "a ball resting there was kicked out by 28 after about 6.5 s, and the display showed a collected property",
	54: "it served a ball (1)", 56: "the second closure tilted the game: the game-on state and the general illumination went off",
	59: "it fired the left slingshot (17)", 62: "it fired the right slingshot (18)",
}

# --- Solenoid data -----------------------------------------------------------------------------------
# Q number -> (label, printed name, kind, coil or bulb cell, power wire, power connection, voltage, control wire, control connection)
_POP, _SHORT, _BULB = "26-1200 / 090-5044-00T", "23-800 / 090-5001-00T", "#906 Bulb / 165-5004-00"
_HV, _LV, _FLASH = ("YEL-VIO", "J10-P4/5", 50), ("BRN", "J7-P1", 20), ("ORG", "J6-P10", 20)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", _POP, *_HV, "BRN-BLK", "J8-P1"),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "23-700 / 090-5022-00T", *_HV, "BRN-RED", "J8-P3"),
	3: ("Lower Left Pop Bumper", "LOWER LEFT POP", "coil", _POP, *_HV, "BRN-ORG", "J8-P4"),
	4: ("Lower Right Pop Bumper", "LOWER RIGHT POP", "coil", _POP, *_HV, "BRN-YEL", "J8-P5"),
	5: ("Lower Bottom Pop Bumper", "LOWER BOTTOM POP", "coil", _POP, *_HV, "BRN-GRN", "J8-P6"),
	6: ("Bank Door Close", "BANK CLOSE", "coil", "23-1100 / 090-5030-00T", *_HV, "BRN-BLU", "J8-P7"),
	7: ("Cop Drop Target Reset", "DROP TARGET RESET", "coil", "24-940 / 090-5036-00B", *_HV, "BRN-VIO", "J8-P8"),
	8: ("Lock Kicker", "LOCK KICKER", "coil", "23-800 / 090-5001-00B", *_HV, "BRN-GRY", "J8-P9"),
	9: ("Upper Left Pop Bumper", "UPPER LEFT POP", "coil", _POP, *_HV, "BLU-BRN", "J9-P1"),
	10: ("Upper Right Pop Bumper", "UPPER RIGHT POP", "coil", _POP, *_HV, "BLU-RED", "J9-P2"),
	11: ("Upper Bottom Pop Bumper", "UPPER BOTTOM POP", "coil", _POP, *_HV, "BLU-ORG", "J9-P4"),
	12: ("Chance Scoop Kicker", "CHANCE SCOOP", "coil", "23-800 / 090-5001-00B", *_HV, "BLU-YEL", "J9-P5"),
	13: ("Bank Door Open", "BANK OPEN", "coil", "23-1100 / 090-5030-00T", *_HV, "BLU-GRN", "J9-P6"),
	14: ("Upper Right Flipper", "UPPER FLIPPER (50v RED/YEL)", "coil", "23-1500 / 090-5062-00", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "BLU-BLK", "J9-P7"),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8"),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "22-1080 / 090-5032-00T", "RED-YEL / BLU-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9"),
	17: ("Left Slingshot", "LEFT SLINGSHOT", "coil", _SHORT, *_LV, "VIO-BRN", "J7-P2"),
	18: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", _SHORT, *_LV, "VIO-RED", "J7-P3"),
	19: ("Right Ramp Top Flasher", "FLASH RGT RAMP TOP", "flasher", _BULB, *_FLASH, "VIO-ORG", "J7-P4"),
	20: ("Right Ramp Middle Flashers", "FLASH RGT RAMP MID (X2)", "flasher", _BULB, *_FLASH, "VIO-YEL", "J7-P6"),
	21: ("Left Ramp Top Flashers", "FLASH LEFT RAMP TOP (X2)", "flasher", _BULB, *_FLASH, "VIO-GRN", "J7-P7"),
	22: ("Left Ramp Middle Flashers", "FLASH LEFT RAMP MID (X2)", "flasher", _BULB, *_FLASH, "VIO-BLU", "J7-P8"),
	23: ("Left Ramp Bottom Flasher", "FLASH LEFT RAMP BOT", "flasher", _BULB, *_FLASH, "VIO-BLK", "J7-P9"),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "Meter 5v / 091-5000-00", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10"),
	25: ("Water Works Motor", "WATERWORKS MOTOR", "motor", "EX00159A / 041-5083-00", *_LV, "BLK-BRN", "J6-P1"),
	26: ("Electric Company Eject", "ELECTRIC COMPANY", "coil", _SHORT, *_LV, "BLK-RED", "J6-P2"),
	27: ("Water Works Motor Direction Relay", "MOTOR RELAY", "relay", "DC Relay / 520-5066-00", *_LV, "BLK-ORG", "J6-P3"),
	28: ("Dice Eject", "DICE EJECT", "coil", _POP, *_LV, "BLK-YEL", "J6-P4"),
	29: ("Right Ramp Bottom Flasher", "FLASH RGT RAMP BOT", "flasher", _BULB, *_FLASH, "BLK-GRN", "J6-P5"),
	30: ("Left Ramp Diverter", "LEFT RAMP DIVERTER", "coil", "32-1800 / 090-5031-00", *_LV, "BLK-BLU", "J6-P6"),
	31: ("Right Ramp Diverter", "RIGHT RAMP DIVERTER", "coil", "32-1800 / 090-5031-00", *_LV, "BLK-VIO", "J6-P7"),
	32: ("Top Lane Up/Down Post", "TOP LANE UP/DN POST", "coil", _POP, *_LV, "BLK-GRY", "J6-P8"),
}
PUBLIC_BINDING = {15: 48, 16: 46}
FLASHER_QUANTITY = {19: 1, 20: 2, 21: 2, 22: 2, 23: 1, 29: 1}
# public address -> (label, printed name, coil cell, control wire, control connection, expander input)
AUX_OUTPUTS = {
	33: ("Left Outlane Ball Deflector (UK)", "AUX 1: LEFT UP/DOWN POST", _POP, "WHT", "CN2-P5", "J3-P9"),
	34: ("Center Up/Down Post (UK)", "AUX 2: CENTER UP/DOWN POST", "23-1100 / 090-5030-00T", "RED", "CN2-P4", "J3-P10"),
	35: ("Right Outlane Ball Deflector (UK)", "AUX 3: RIGHT UP/DOWN POST", _POP, "ORG", "CN2-P3", "J3-P11"),
}
SOLENOID_SCRIPT = {
	1: "bsTrough.SolOut (line 240)", 2: "Autofire fires the impulse plunger on sw16 (lines 241, 279-283)",
	6: "BankClose turns the door BankFlipper to its start angle (lines 245, 285-290)", 7: "DropReset raises target sw38 and clears switch 38 (lines 246, 292-298)",
	8: "LockKickBack releases all three lock kickers at once (lines 247, 1140-1155)", 12: "bsChance.SolOut (line 251)", 13: "BankOpen turns the door BankFlipper to its end angle (lines 252, 300-305)",
	14: "none; the script moves RightFlipper1 together with the right flipper instead (lines 580, 584), a table defect",
	15: "SolLFlipper on sLLFlipper (line 564)", 16: "SolRFlipper on sLRFlipper (line 563)",
	**{n: f"SetLamp {100 + n} (line {line})" for n, line in ((19, 255), (20, 256), (21, 257), (22, 258), (23, 259), (29, 264))},
	**{n: "callback commented out; the bumper object acts by itself" for n in (3, 4, 5, 9, 10, 11)}, **{n: "callback commented out; the slingshot wall acts by itself" for n in (17, 18)},
	25: "WWMotor runs the timer that steps the flipper by 5 degrees (lines 260, 347-404)", 26: "bsSaucerEC.SolOut (line 261)", 27: "MRelay stores the direction (lines 262, 342-344)",
	28: "bsSaucerDE.SolOut (line 263)", 30: "DivertLeft turns DivLeft (lines 265, 307-313)", 31: "DivertRight turns DivRight (lines 266, 315-321)", 32: "UpDown raises wall UpDnPost (lines 267, 323-329)",
}
SOLENOID_NOTES = {
	1: "Lifts the ball at opto 14 into the shooter lane.",
	2: "An arm that strikes the ball resting in the shooter lane. A manual plunger is fitted too.",
	6: "Moves the door's toggle over its centre to the closed side, where a spring holds it, so a short pulse is enough. The ROM repeats the pulse from time to time in a game.",
	7: "The only coil of the one-target bank: a ball knocks the target down and nothing else drops it.",
	8: "A laser-kick assembly above the playfield at the front end of the lock lane. One stroke throws the locked balls rearward up the lane.",
	12: "Throws the ball out of the Chance scoop.",
	13: "Moves the door's toggle to the open side.",
	14: "Its own transistor and its own cabinet contact (public 88), one winding, no end-of-stroke switch. The assembly drawing (PDF page 87) gives the coil's part number as 090-5062-00T, with a diode at its top. PinMAME publishes it as a plain solenoid, not in the flipper block 45-48.",
	19: "One bulb under the clear dome beside the right plastic ramp, by the dice eject.",
	20: "A #906 bulb under a dome beside the right plastic ramp, by the upper right flipper, and a #89 bulb, 165-5000-89, below the insert 3000 WHEN FLASHING. Lamp 50 lights the same insert from a second socket.",
	21: "A #906 bulb under a dome beside the top lanes and a #89 bulb, 165-5000-89, below the round 5,000 WHEN FLASHING insert between the upper bumpers.",
	22: "A #906 bulb under a dome beside the left plastic ramp and a #89 bulb, 165-5000-89, below the round red insert between the lower bumpers.",
	23: "One bulb under the lens cap at the front end of the left plastic ramp, over the lock lane.",
	24: "Fitted only with the optional coin meter; the ROM pulses it on every coin.",
	25: "Runs the mini flipper through the gearbox and a friction drive while energized; Q27 sets the direction. The motor is marked 20v DC, 85 RPM, CW/CCW. In the Water Works Test the home switch came round about once a second.",
	26: "Ejects the ball from the hole under the Electric Company sign.",
	27: "The bi-directional relay board under the playfield reverses the motor: off is counter-clockwise, on is clockwise, as the ROM's test shows. It moves nothing by itself.",
	28: "Ejects the ball from the dice hole at the rear right.",
	29: "One bulb under the lens cap at the front end of the right plastic ramp, over the shooter lane.",
	30: "At rest the ball runs straight on into the lock lane; energized, the gate sends it to the left return lane.",
	31: "At rest the ball runs straight on into the shooter lane; energized, the gate sends it to the right return lane.",
	32: "A post at the left end of the top arch. Energized it rises; its spring pulls it below the playfield.",
}


def switch_id(address: int) -> str:
	return f"switch.{address}-{slug(SWITCHES[address][0])}" if address in SWITCHES else f"switch.{address}-not-used"


def dedicated_id(address: int) -> str:
	return f"switch.{f'n{-address}' if address < 0 else address}-{slug(DEDICATED[address][0])}"


def q_id(number: int) -> str:
	return f"device.q{number}-{slug(Q_OUTPUTS[number][0])}"


def aux_id(address: int) -> str:
	return f"device.aux{address - 32}-{slug(AUX_OUTPUTS[address][0])}"


def provenance(status: str, *source_refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *source_refs)}


def _spatial_seed() -> dict[str, Any]:
	return load_json(SPATIAL_SEED_PATH)


def _callout_seed() -> dict[str, Any]:
	return load_json(CALLOUT_SEED_PATH)


def _page_name(seed: dict[str, Any], page: str) -> str:
	match = re.search(r"PDF page \d+", seed["pages"][page]["locator"])
	return match.group(0) if match else "the playfield scan"


# Lamps whose own socket a photograph shows.
LAMP_PHOTO = {
	43: RAILROAD_SIGN_PHOTO_SOURCE, 44: RAILROAD_SIGN_PHOTO_SOURCE, 47: SCOOP_SIGN_PHOTO_SOURCE, 49: SCOOP_SIGN_PHOTO_SOURCE, 50: UNDERSIDE_PHOTO_SOURCE,
	63: BANK_SIGN_PHOTO_SOURCE, 64: BANK_SIGN_PHOTO_SOURCE,
}


def located(category: str, address: int, role: str) -> tuple[dict[str, Any], str]:
	"""Spatial record and note for one device. The callout check turns every checked placement into a validated one."""
	seed, placements, parts = _callout_seed(), [], []
	for entry in _spatial_seed()[category][str(address)]:
		excluded = entry["id"] in seed["excluded_checks"]
		check_page = seed["checks"].get(entry["id"], {}).get("page")
		if "measured" in entry:
			x, y = drawing_callouts.measured(seed, entry["id"])
			page = seed["measurements"][entry["id"]]["page"]
			parts.append(f"{entry['measured']}, measured on {_page_name(seed, page)}")
			refs: tuple[str, ...] = (MANUAL_SOURCE, CALLOUT_SOURCE) + ((CORE_SOURCE,) if category == "display" else ())
		else:
			x, y = entry["x"], entry["y"]
			parts.append(f"table {entry['type']} {entry['object']}" + (f" ({entry['projection']})" if entry.get("projection") else ""))
			refs = (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE) + ((MANUAL_SOURCE, CALLOUT_SOURCE) if excluded else ())
		if check_page == "playfield-scan" or category in {"switch", "solenoid"} and address in range(33, 37):
			refs += (SCAN_SOURCE,)
		if category == "lamp" and address in LAMP_PHOTO and not entry["id"].endswith(".board.emitter"):
			refs += (LAMP_PHOTO[address],)
		placements.append({"id": entry["id"], "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance("validated" if excluded else "observed", *refs)})
	note = "" if category == "gi" else " Placement: " + "; ".join(parts) + "."
	return {"status": "validated" if all(p["provenance"]["status"] == "validated" for p in placements) else "observed", "placements": placements}, note


def _device(identifier: str, label: str, kind: str, group: str, address: int, availability: str, refs: tuple[str, ...], notes: str, *, aliases: tuple[tuple[str, str], ...] = (), physical: dict[str, Any] | None = None, **extra: Any) -> dict[str, Any]:
	return {
		"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"provenance": provenance("validated", *refs),
		"aliases": [{"namespace": namespace, "value": value} for namespace, value in aliases],
		"physical": {**(physical or {}), "notes": notes}, **extra,
	}


# --- Inputs ------------------------------------------------------------------------------------------
BANK_OPTOS = (33, 34, 35, 36)


def _matrix_switch(address: int) -> dict[str, Any]:
	column, row = divmod(address - 1, 8)
	drive_wire, drive_connection = MATRIX_DRIVE[column]
	return_wire, return_connection, receiver = MATRIX_RETURN[row]
	common: dict[str, Any] = {
		"aliases": (("pinmame.switch", str(address)), ("manual.address", str(address))),
		"wiring": {
			"board": f"{CPU_BOARD} switch matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire,
			"return_connection": return_connection, "return_component": f"column drive Q{column + 1}; row receiver {receiver}",
		},
	}
	if address in UNUSED_SWITCHES:
		notes = "The switch matrix grid prints this cell NOT USED, the ROM's Switch Test shows it so and the location drawing has no such number."
		if address == 40:
			notes += " Manual page 26, service bulletin 130 and the ROM's Water Works Test give the number 40 to the mini flipper's home switch, which is 30; the test ignored public 40."
		return _device(
			switch_id(address), f"Not Used Matrix Position {address}", "switch", SWITCH_GROUP, address, "unused", (MANUAL_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE), notes,
			normally_closed=False, pulse=False, spatial=not_applicable("unused", MANUAL_SOURCE), **common,
		)
	label, printed, mounting, part, switch_type, availability, roles, pulse = SWITCHES[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type}
	if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part):
		physical["assembly_part_number" if part.startswith(("500-", "515-")) else "part_number"] = part
	notes = f'Matrix column {column + 1}, row {row + 1}. Printed "{printed}"' + (f", {mounting}" if mounting else "") + f", part {part}."
	notes += " In the ROM's Switch Test its closure shows no name, because PinMAME's own simulation writes the address." if address == 30 else " The ROM's Switch Test shows this name and these wires."
	if address in (59, 62):
		physical["quantity"] = 2
		notes += " Two blade switches in parallel."
	if address == 46:
		physical["quantity"] = 2
	if address in (14, 15):
		notes += (
			" One of two beams on the dual opto boards; public 1 is a blocked beam, which the opto board reports as a closed contact, so the input "
			"is normally open. Page 71 prints the boards as 520-5173-00 and 520-5174-00."
		)
	if address == 15:
		notes += " It sees a second ball stacked above the up-kicker position. Held at 1 with a full trough, the ROM kept firing the trough up-kicker (1); at 0 it stayed quiet."
	if address in BANK_OPTOS:
		notes += (
			" One of four beams side by side in front of the bank door, numbered from left to right; the transmitters are above the playfield under the bank's cover, the receivers below it. The manual says of the receiver: \"The normal state of the "
			"Switch Transistor Q1 is ON (N.C.)\". A clear beam is a closed contact and public 1; a ball makes it 0. A table must therefore set 33-36 to 1 at the start."
		)
	if address in SWITCH_NOTES:
		notes += f" {SWITCH_NOTES[address]}"
	if address in SWITCH_SCRIPT:
		notes += f" Table script: {SWITCH_SCRIPT[address]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if address in GAMEPLAY_RESPONSE:
		notes += f" In the harness runs {GAMEPLAY_RESPONSE[address]}."
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)
	if address == 30:
		refs += (BULLETIN_130_SOURCE,)
	extra: dict[str, Any] = {"normally_closed": address in BANK_OPTOS, "pulse": pulse, **common}
	if roles:
		extra["roles"] = list(roles)
	if address in (11, 12, 13, 14, 30, *BANK_OPTOS):
		extra["initial_active"] = True
	if any(role.startswith("cabinet.") for role in roles):
		physical["location"] = "coin door" if "Coin Door" in mounting else "cabinet"
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		extra["spatial"], placement = located("switch", address, "sensor")
		notes += placement
	return _device(switch_id(address), label, "switch", SWITCH_GROUP, address, availability, refs, notes, physical=physical, **extra)


def _dedicated(address: int) -> dict[str, Any]:
	label, printed, wire, connector, location, roles, switch_type, normally_closed, printed_input = DEDICATED[address]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": switch_type, "location": location}
	extra: dict[str, Any] = {"normally_closed": normally_closed, "pulse": False, "roles": list(roles)}
	wiring = {"board": f"{CPU_BOARD} dedicated-switch input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "J16-P11 (I/O power driver board)" if address in (81, 83) else "CN7-P10", "return_component": "U206"}
	aliases = [("pinmame.switch", str(address))] + ([("manual.address", printed_input)] if printed_input else [])
	notes = f'Printed "{printed}".'
	if address == -3:
		wiring = {"board": f"{CPU_BOARD} memory-protect input", "drive_wire": wire, "drive_connection": connector, "return_wire": "BLK", "return_connection": "CN7-P10"}
		notes += " While public -3 is 1 se.c blocks writes to the protected memory; the closed coin door holds it at 1."
		extra["initial_active"] = True
	elif address in (81, 83):
		physical["part_number"] = "180-5149-00"
		side, output = ("right", 46) if address == 81 else ("left", 48)
		notes += (
			f" The physical contact rests closed and opens about 1/16\" when the {side} flipper is energized; if a ball forces the bat back, the CPU "
			f"repeats the 40 ms pulse. Hosts should not drive this address: FLIP_SOL(FLIP_L) makes PinMAME overwrite public {address} from flipper "
			f"output {output}, publishing 1 while the bat is up. The switch grid prints CN6-P1/-P11 as the common ground of the dedicated inputs; the flipper circuit page draws this switch's black wire to J16-P11."
		)
	elif address in (82, 84):
		other = "45 and 46" if address == 82 else "47 and 48"
		notes += f" Public 1 is a pressed button. In the harness runs holding it during a game drove public {other}."
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
		if address == 82:
			notes += " This is the half-way contact of the double-stacked right button; the full press also closes public 88."
	elif address == 88:
		notes += (
			" The full-press contact of the double-stacked right button. Public 88 at 1 fires only the upper right flipper (14), and 82 alone never does. "
			"sega.vbs has no constant for 88 and maps its staged right key to 81, so a table must write 88 itself."
		)
		refs += (RUNTIME_SOURCE, VPM_LIBRARY_SOURCE)
	else:
		notes += " Public 1 is a pressed button. The service-test runs navigated the Portals menu with it."
		refs += (RUNTIME_SOURCE,)
	if address in (81, 83):
		extra["spatial"], placement = located("switch", address, "sensor")
		notes += placement
	else:
		if address in (82, 84, 88):
			notes += " The cabinet wiring page returns the button to CN7-P10; the flipper circuit page draws all flipper switches to J16-P11. Both are ground."
		extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	return _device(dedicated_id(address), label, "switch", SWITCH_GROUP, address, "used", refs, notes, aliases=tuple(aliases), physical=physical, wiring=wiring, **extra)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated(address) for address in (-3, -2, -1, 0)]
	items += [_matrix_switch(address) for address in range(1, 65)]
	items += [_dedicated(address) for address in (81, 82, 83, 84)]
	items += [_device(
		f"switch.{address}-flipper-column-hole", f"Unused Flipper-Column Input {address}", "switch", SWITCH_GROUP, address, "unused", (CORE_SOURCE, CONTROLLER_SOURCE),
		"dedswitch_r reads only public 81-84 and 88 of the flipper column.", aliases=(("pinmame.switch", str(address)),), normally_closed=False, pulse=False,
		spatial=not_applicable("unused", CORE_SOURCE),
	) for address in (85, 86, 87)]
	items.append(_dedicated(88))
	items += [_device(
		f"switch.dip-{number}", f"Country Selector DIP Bit {number}" if number <= 5 else f"Unused DIP Bit {number}", "dip_switch", DIP_GROUP, number,
		"used" if number <= 5 else "unused", (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE),
		"Part of the country code; sega.vbs lists the values, USA being 0x00." if number <= 5 else "Above the country selector's bits; nothing reads it.",
		aliases=(("pinmame.dip", str(number)),), physical={"switch_type": "dip", "location": CPU_BOARD}, spatial=not_applicable("dip_switch", CORE_SOURCE),
	) for number in range(1, 9)]
	return items


# --- Outputs -----------------------------------------------------------------------------------------
def _q_output(number: int) -> dict[str, Any]:
	label, printed, kind, part, power_wire, power_connection, voltage, control_wire, control_connection = Q_OUTPUTS[number]
	address = PUBLIC_BINDING.get(number, number)
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
	physical: dict[str, Any] = {"part_number": "090-5062-00T" if number == 14 else part.split(" / ")[-1]}
	if number in FLASHER_QUANTITY:
		physical["quantity"] = FLASHER_QUANTITY[number]
	notes = f'Coil chart row #{number} "{printed}", {part}. Step {number} of the ROM\'s Single Coil Test shows this name and fires public {address}.'
	if number in SOLENOID_NOTES:
		notes += f" {SOLENOID_NOTES[number]}"
	if number in PUBLIC_BINDING:
		side = "left" if number == 15 else "right"
		notes += (
			f" se.c masks Q{number} off public {number} and publishes it as the lower {side} flipper: public {address} is the coil to bind and "
			f"{address - 1} is its drive state, not a second winding. The CPU applies 40 ms, then 1 ms every 12 ms while the button is held."
		)
	if number in SOLENOID_SCRIPT:
		notes += f" Table script: {SOLENOID_SCRIPT[number]}."
		refs += (VPX_SCRIPT_SOURCE,)
	if number in (25, 27):
		refs += (BULLETIN_130_SOURCE,)
	extra: dict[str, Any] = {}
	if number == 24:
		extra = {"roles": ["cabinet.coin-meter"], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)}
		physical["location"] = "cabinet"
	else:
		extra["spatial"], placement = located("solenoid", address, "emitter" if kind == "flasher" else "effect")
		notes += placement
	return _device(
		q_id(number), label, kind, SOLENOID_GROUP, address, "optional" if number == 24 else "used", refs, notes, physical=physical,
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"Q{number}")),
		wiring={
			"board": IO_BOARD, "driver_transistor": f"Q{number}", "control_wire": control_wire, "control_connection": control_connection, "power_wire": power_wire,
			"power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": "dc",
		}, **extra,
	)


AUX_NOTES = {
	33: "Raises a post at the entrance of the left outlane while energized. It is not the adjustable outlane post, a fixed post with a rubber in the short slot nearby. By the cabinet wiring page the left UK button (1) operates it.",
	34: "Raises a post between the lower flippers while energized. By the cabinet wiring page both UK buttons together operate it. The small drawing on page 88 swaps the names Aux 2 and Aux 3; the coil chart, the expander page and the ROM's coil test agree on this one.",
	35: "Raises a post at the entrance of the right outlane while energized. It is not the adjustable outlane post, a fixed post with a rubber in the short slot nearby. By the cabinet wiring page the right UK button (8) operates it. The small drawing on page 88 swaps the names Aux 2 and Aux 3; the coil chart, the expander page and the ROM's coil test agree on this one.",
}


def _aux_output(address: int) -> dict[str, Any]:
	label, printed, part, control_wire, control_connection, expander_input = AUX_OUTPUTS[address]
	spatial, placement = located("solenoid", address, "effect")
	routing = "" if address == 34 else " by the expander page's schematic, while the coil chart prints the pins of the two outer posts the other way round"
	return _device(
		aux_id(address), label, "coil", SOLENOID_GROUP, address, "optional", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE) + (() if address == 34 else (OUTLANE_PHOTO_SOURCE,)),
		f'Coil chart row "{printed}", {part}, under the heading "Auxilliary (UK ONLY)". Fitted on UK games only, with solenoid expander board 520-5192-00 at I/O board output {expander_input}{routing}. '
		f"se.c latches the expander's three outputs into public 33-35 for every driver, and step {address} of the Single Coil Test fires public {address}. {AUX_NOTES[address]} "
		f"Table script: the callback is commented out (line {235 + address}).{placement} The place rests on the manual's drawing alone.",
		aliases=(("pinmame.solenoid", str(address)), ("manual.address", f"AUX {address - 32}")), physical={"part_number": part.split(" / ")[-1]},
		wiring={
			"board": "Solenoid Expander board 520-5192-00", "driver_transistor": f"Q{address - 32}", "control_wire": control_wire, "control_connection": control_connection,
			"power_wire": "BRN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc",
		}, spatial=spatial,
	)


def _virtual(address: int, name: str, label: str, availability: str, notes: str, *refs: str) -> dict[str, Any]:
	return _device(
		f"virtual.{address}-{name}", label, "virtual", SOLENOID_GROUP, address, availability, (CORE_SOURCE, CONTROLLER_SOURCE, *refs), notes,
		aliases=(("pinmame.solenoid", str(address)),), spatial=not_applicable("virtual", CORE_SOURCE),
	)


def solenoid_outputs() -> list[dict[str, Any]]:
	items = [_q_output(number) for number in Q_OUTPUTS] + [_aux_output(address) for address in AUX_OUTPUTS]
	items.append(_virtual(15, "game-on", "Game-On State (Fast Flip)", "used", (
		"PinMAME's own state, not transistor Q15: se.c sets it while the ROM's flipper-enable byte is non-zero. It rises when a game starts and falls on "
		"tilt. Only driver monopoly publishes it; the run of monop233 never raised it, and the other drivers have no watch address either."
	), VPM_LIBRARY_SOURCE, RUNTIME_SOURCE, RUNTIME_233_SOURCE))
	items.append(_virtual(16, "remapped-flipper-hole", "Unused Remapped-Flipper Address 16", "unused", "se.c moves transistor Q16 to 45/46 and nothing else drives 16."))
	for address, side, number in ((45, "Right", 16), (47, "Left", 15)):
		items.append(_virtual(address, f"{side.lower()}-flipper-drive-state", f"{side} Flipper Drive State", "used", (
			f"The accumulated drive of transistor Q{number}. It rises and falls with public {address + 1}, where the one {side.lower()} flipper coil is bound."
		), RUNTIME_SOURCE))
	for address in (36, *range(37, 45), 49, 50):
		items.append(_virtual(address, "reserved", f"Reserved Address {address}", "unused", (
			"The expander has three outputs, 33-35; nothing drives 36." if address == 36 else "PinMAME's simulated ball shooter; this machine's auto launch is public 2." if address == 49
			else "Nothing in se.c drives this address for these drivers."
		)))
	return sorted(items, key=lambda item: item["binding"]["device"])


# --- Lamp data ---------------------------------------------------------------------------------------
# address -> (label, printed name)
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Left Outlane", "LEFT OUTLANE"), **{n: (f"Bonus {n}X", f"BONUS {n}X") for n in range(2, 7)}, 7: ("Shoot Again", "SHOOT AGAIN"), 8: ("Right Outlane", "RIGHT OUTLANE"),
	9: ("Go", "GO"), 10: ("Mediterranean Avenue", "MEDITER-RANEAN"), 11: ("Community Chest Space", "COMM CHEST"), 12: ("Baltic Avenue", "BALTIC"), 13: ("Reading Railroad", "READING RR"),
	14: ("Oriental Avenue", "ORIENTAL"), 15: ("Vermont Avenue", "VERMONT"), 16: ("Connecticut Avenue", "CONNECTI-CUT"), 17: ("In Jail", "IN JAIL"), 18: ("St. Charles Place", "ST CHARLES"),
	19: ("States Avenue", "STATES"), 20: ("Virginia Avenue", "VIRGINIA"), 21: ("Pennsylvania Railroad", "PENN RR"), 22: ("St. James Place", "ST JAMES"), 23: ("Tennessee Avenue", "TENNESSEE"),
	24: ("New York Avenue", "NEW YORK"), 25: ("Free Parking Space", "FREE PARKING"), 26: ("Kentucky Avenue", "KENTUCKY"), 27: ("Indiana Avenue", "INDIANA"), 28: ("Illinois Avenue", "ILLINOIS"),
	29: ("B. & O. Railroad", "B.O. RR"), 30: ("Atlantic Avenue", "ATLANTIC"), 31: ("Ventnor Avenue", "VENTNOR"), 32: ("Marvin Gardens", "MARVIN GARDENS"), 33: ("Go to Jail", "GO TO JAIL"),
	34: ("Pacific Avenue", "PACIFIC"), 35: ("North Carolina Avenue", "NORTH CAROLINA"), 36: ("Pennsylvania Avenue", "PENNSYL-VANIA"), 37: ("Short Line Railroad", "SHORT LINE RR"),
	38: ("Chance Space", "CHANCE"), 39: ("Park Place", "PARK PLACE"), 40: ("Boardwalk", "BOARDWALK"),
	41: ("Lower Bottom Pop Bumper", "LOWER BOTTOM POP"), 42: ("Lower Left Pop Bumper", "LOWER LEFT POP"), 43: ("Relight Jackpot Sign", "RELIGHT JACKPOT"), 44: ("Advance to Next Railroad Sign", "RAILROAD LIT"),
	45: ("Left Bonus X", "L BONUS X"), 46: ("Lower Right Pop Bumper", "LOWER RIGHT POP"), 47: ("Community Chest Lit", "COMM CHEST LIT"), 48: ("Free Parking Sign", "FREE PARKING"),
	49: ("Chance Lit", "CHANCE LIT"), 50: ("3000 When Flashing", "3000 WHEN FLASHING"), 51: ("Roll", "ROLL"), 52: ("Super Jackpot", "SUPER JACKPOT"),
	53: ("Water Works 1X", "WATERWORKS 1X"), 54: ("Water Works 2X", "WATERWORKS 2X"), 55: ("Water Works 4X", "WATERWORKS 4X"), 56: ("Right Bonus X", "R BONUS X"),
	57: ("Left Top Lane A", "LEFT TOP LANE ( A )"), 58: ("Middle Top Lane B", "MIDDLE TOP LANE ( B )"), 59: ("Right Top Lane C", "RIGHT TOP LANE ( C )"),
	60: ("Upper Left Pop Bumper", "UPPER LEFT POP"), 61: ("Upper Right Pop Bumper", "UPPER RIGHT POP"), 62: ("Upper Bottom Pop Bumper", "UPPER BOTTOM POP"),
	63: ("Roll and Collect Sign", "ROLL AND COLLECT"), 64: ("Extra Ball Sign", "EXTRA BALL"), 65: ("BANK N", "BA ( N ) K"), 66: ("BANK K", "BAN ( K )"), 67: ("Lock", "LOCK"), 68: ("Cop", "COP"),
	69: ("Build", "BUILD"), 70: ("Jackpot", "JACKPOT"), 71: ("BANK B", "( B ) ANK"), 72: ("BANK A", "B ( A ) NK"), 73: ("Move 2", "MOVE 2"), 74: ("Lite Roll", "LITE ROLL"), 75: ("Multiball", "MULTIBALL"),
	76: ("100,000", "100,000"), 77: ("Lite Spinner", "LITE SPINNER"), 78: ("Power Up", "POWER UP"), 79: ("Water Bonus X", "WATER BONUS X"), 80: ("Advance to Go", "ADVANCE TO GO"),
}
DOTS_LAMPS = (41, 42, 43, 44, 46, 47, 48, 49, 60, 61, 62, 63, 64)
_CLEAR, _RED, _BLUE, _YELLOW = "165-5002-00", "165-5054-02", "165-5054-05", "165-5054-06"
LAMP_BULB = {43: _RED, 64: _RED, 44: _BLUE, 48: _YELLOW, 63: _YELLOW}
LAMP_DRIVE = [("YEL-BRN", "J13-P9", "U17"), ("YEL-RED", "J13-P8", "U16"), ("YEL-ORG", "J13-P7", "U15"), ("YEL-BLK", "J13-P6", "U14"), ("YEL-GRN", "J13-P5", "U13"), ("YEL-BLU", "J13-P4", "U12"), ("YEL-VIO", "J13-P3", "U11"), ("YEL-GRY", "J13-P1", "U10")]
LAMP_RETURN = [("RED-BRN", "J12-P1"), ("RED-BLK", "J12-P2"), ("RED-ORG", "J12-P3"), ("RED-YEL", "J12-P4"), ("RED-GRN", "J12-P5"), ("RED-BLU", "J12-P6"), ("RED-VIO", "J12-P8"), ("RED-GRY", "J12-P9"), ("RED-WHT", "J12-P10"), ("RED", "J12-P11")]
LAMP_SCRIPT = {
	**{n: f"NFadeL drives light l{n} (line {632 + n})" for n in range(1, 41)},
	41: "lights l41 and l41a (lines 673-674)", 42: "lights l42 and l42a (lines 675-676)", 43: "flasher sprite l43 (line 677)", 44: "flasher sprite l44 (line 678)", 45: "NFadeL drives light l45 (line 679)",
	46: "lights l46 and l46a (lines 680-681)", 47: "light l47 at the insert and flasher sprite l47a at the sign (lines 682-683)", 48: "flasher sprite l48 (line 684)",
	49: "light l49 at the insert and flasher sprite l49a at the sign (lines 685-686)", **{n: f"NFadeL drives light l{n} (line {637 + n})" for n in range(50, 60)},
	**{60 + n: f"lights l{60 + n} and l{60 + n}a (lines {697 + 2 * n}-{698 + 2 * n})" for n in range(3)}, 63: "flasher sprite l63 (line 703)", 64: "flasher sprite l64 (line 704)",
	**{n: f"NFadeL drives light l{n} (line {640 + n})" for n in range(65, 81)},
}
LAMP_NOTES = {
	**{n: "Bulb in the bumper's body under its cap." for n in (41, 42, 46, 60, 61, 62)},
	43: "Red bulb of the sign at the metal ramp, beside the text RELIGHT JACKPOT W/ LIT; the upper of the two.", 44: "Blue bulb of the sign at the metal ramp, beside the text ADVANCE TO NEXT RAILROAD W/ LIT; the lower of the two.",
	47: "Two bulbs in parallel: a clear one below the COMMUNITY CHEST field in the middle of the board and a yellow one, 165-5054-06, on the lower half of the sign over the Chance scoop, COLLECT COMMUNITY CHEST W/ LIT.",
	48: "Yellow bulb of the Free Parking sign in the left rear corner.",
	49: "Two bulbs in parallel: a clear one below the CHANCE field in the middle of the board and a yellow one, 165-5054-06, on the upper half of the sign over the Chance scoop, COLLECT CHANCE CARD W/ LIT.",
	50: "A small bayonet socket of its own beside the socket of flasher 20; both light the same insert.",
	63: "Yellow bulb on the upper half of the sign at the rear, left of the bank: ROLL & COLLECT.", 64: "Red bulb on the lower half of the same sign, EXTRA BALL.",
}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMPS[address][0])}"


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address in range(1, 81):
		row, column = divmod(address - 1, 8)
		drive_wire, drive_connection, driver = LAMP_DRIVE[column]
		return_wire, return_connection = LAMP_RETURN[row]
		label, printed = LAMPS[address]
		physical: dict[str, Any] = {"part_number": LAMP_BULB.get(address, _CLEAR)}
		if address in (47, 49):
			physical["quantity"] = 2
		notes = f'Matrix row {row + 1}, column {column + 1}. Printed "{printed}", #555 Bulb. The ROM\'s Single Lamp Test shows this name and lights it.'
		if address in DOTS_LAMPS:
			notes += " Its diode is on a terminal strip."
		if address in LAMP_NOTES:
			notes += f" {LAMP_NOTES[address]}"
		spatial, placement = located("lamp", address, "emitter")
		notes += f" Table script: {LAMP_SCRIPT[address]}.{placement}"
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE)
		if address in LAMP_PHOTO:
			refs += (LAMP_PHOTO[address],)
		items.append(_device(
			lamp_id(address), label, "lamp", LAMP_GROUP, address, "used", refs, notes, physical=physical, aliases=(("pinmame.lamp", str(address)), ("manual.address", str(address))),
			wiring={
				"board": f"{IO_BOARD} lamp matrix", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire, "return_connection": return_connection,
				"return_component": f"column driver {driver}; row transistor Q{33 + row}",
			}, spatial=spatial,
		))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	spatial, _ = located("gi", 0, "emitter")
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, VPX_SCRIPT_SOURCE),
		"One relay, driven by transistor Q200, switches 5.7v AC to four fused circuits, so all of them follow public 0 together: B (F24) ten bulbs of the cabinet light board, Y (F25) nine on the right and in "
		"the middle of the playfield, G (F26) five at the lower left and two in the coin door, V (F27) eight on the upper playfield. The 22 lettered playfield sockets of the wiring drawing are placed, "
		"numbered per circuit from the front; the ten cabinet and two coin-door bulbs are not on the playfield. The cabinet and playfield bulbs are #44 (165-5000-44), the coin-door bulbs #555. The page's footnote "
		"allows quantities to change in production, and the cabinet wiring page prints the coin-door supply as 6.3V AC. PinMAME publishes 9 for on and 0 for off; the light went off on tilt. "
		"Table script: GIUpdate switches all its G.I. lights together (lines 917-934).",
		aliases=(("pinmame.gi", "0"),), physical={"location": "playfield, cabinet light board and coin door", "quantity": 34},
		wiring={"board": f"{IO_BOARD} G.I. relay", "driver_transistor": "Q200", "power_wire": "YEL / YEL-WHT", "power_connection": "J14-P1 to P6", "nominal_voltage_v": 5.7, "voltage_type": "ac"},
		spatial=spatial,
	)]


def displays() -> list[dict[str, Any]]:
	spatial, _ = located("display", 1, "display")
	return [
		{
			"id": "display.dmd", "label": "Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE), "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
		},
		{
			"id": "display.electric-company", "label": "Electric Company Sign (three 5x7 dot blocks, 15x7)", "kind": "dmd", "controller_index": 1, "width": 15, "height": 7, "physical_location": "playfield",
			"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, VPX_SCRIPT_SOURCE), "spatial": spatial,
		},
	]


# --- Mechanisms --------------------------------------------------------------------------------------
def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None, positions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		result["assembly_part_number"] = assembly
	if positions:
		result["positions"] = positions
	result["provenance"] = provenance("validated", *refs)
	return result


def mechanisms() -> list[dict[str, Any]]:
	common = (MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	run = common + (RUNTIME_SOURCE,)
	table = (*run, VPX_TABLE_SOURCE)
	s, q, d = switch_id, q_id, dedicated_id
	bumpers = (
		("lower-left", "Lower left", 3, 43, 42), ("lower-right", "Lower right", 4, 42, 46), ("lower-bottom", "Lower bottom", 5, 41, 41),
		("upper-left", "Upper left", 9, 49, 60), ("upper-right", "Upper right", 10, 50, 61), ("upper-bottom", "Upper bottom", 11, 51, 62),
	)
	return [
		_mechanism("trough", "Four-ball trough", "kicker", [q(1)], [s(11), s(12), s(13), s(14), s(15)],
			"Drained balls roll into the trough and rest on roller switches 11, 12 and 13 and in front of opto 14, the up-kicker position. Four balls close 11-14. Q1 lifts the ball at 14 into the "
			"shooter lane and the others roll down one place, so 11 opens first. Opto 15 is above the up-kicker and sees a ball stacked on another; with 15 held at 1 and a full trough the ROM kept repeating Q1.", run, "500-6318-14"),
		_mechanism("shooter", "Ball shooter and auto launch", "kicker", [q(2)], [s(16)],
			"The served ball rests on switch 16. The player pulls the plunger or the ROM fires the arm of Q2. In the retained table the lane ends at a one-way gate at about x 0.94, y 0.52, through which the ball "
			"comes out beside the Water Works hole; that hole is the skill shot. With adjustment 54 \"Timed Plunger\" at its factory setting OFF, the ROM did not launch the second and third ball by itself within 12 s.", table, "500-6092-05"),
		_mechanism("water-works-flipper", "Water Works rotating mini flipper", "motorized", [q(25), q(27)], [s(30), s(29)],
			"A small flipper bat that turns full circles above the playfield beside the Water Works hole. Under the playfield motor Q25 drives a wheel with a 1 inch rubber ring, which turns the wheel on the bat's shaft by friction, "
			"so a blocked bat slips instead of breaking. Relay Q27 sets the direction: off counter-clockwise, on clockwise. The hole has no coil: a ball in it closes 29 and stays until the bat, passing over the hole, knocks it out. "
			"Roller switch 30 closes once per turn at the home position. In the ROM's test one turn took about one second. When a game starts, the ROM runs the motor; during play it runs it often and reverses it from time to time. "
			"The ROM's test, manual page 26 and bulletin 130 call the home switch SW.40; matrix position 40 is unused. PinMAME simulates the bat itself: it speeds up and slows down over four steps, "
			"getMech(0) is its position from 0 to 999 with home at 0, and getMech(1) its speed. LibPinMAME writes 30 from that position; in VPinMAME the table must.",
			(*run, CORE_SOURCE, BULLETIN_130_SOURCE), "500-6486-00", [{"id": "position.home", "label": "Home", "sensors": [s(30)], "description": "Once per turn; the only position with a switch."}]),
		_mechanism("bank-door", "Bank door", "gate", [q(6), q(13)], [s(33), s(34), s(35), s(36)],
			"A vault door at the rear middle, hinged at its left edge, in front of the entrance of the centre ramp. Two coils pull a toggle to either side of its centre: Q6 closes the door, Q13 opens it. "
			"A spring holds the toggle on the side it was put, so both coils are only pulsed and the door keeps its position without power. There is no switch for the door's position. Four opto beams side by side in "
			"front of the door, 33 to 36 from left to right, see a ball that hits the closed door or passes through the open one; they are 1 when clear. The ROM fires Q6 at power-up and at game start and repeats it now and then in play. In the "
			"runs it fired Q13 0.2 to 1.5 s after a beam had cleared. By the instruction card the left ramp closes the door, hits on the closed door spell B-A-N-K (lamps 71, 72, 65, 66), and that starts Cash Grab.", table, "500-6512-00"),
		_mechanism("cop-drop-target", "Cop drop target", "drop_target_bank", [q(7)], [s(38)],
			"One target at the mouth of the dice lane, left of the bank. A ball knocks it down and 38 closes; Q7 raises it. It has no trip coil. In a Board Chase run 38 was held closed and the ROM fired Q7 about three times a second for about 6 s. "
			"A table must start with the target up.", table, "500-6440-21"),
		_mechanism("dice-eject", "Dice lane and eject (Roll & Collect)", "kicker", [q(28)], [s(27), s(52)],
			"The lane left of the bank leads round its rear, over 27, to the eject hole at the rear right. The ball rests there on 52 while the ROM rolls the dice on the display, then Q28 throws it out. In the run that took about 6.5 s. "
			"The sign ROLL & COLLECT (lamp 63) and EXTRA BALL (lamp 64) stands at the lane's rear bend.", table, "500-6511-01"),
		_mechanism("electric-company-eject", "Speed bump ramp and Electric Company eject", "kicker", [q(26)], [s(26)],
			"A low ramp leads over a hump to an eject hole under the Electric Company sign. The ball rests on 26 and Q26 throws it out, in the run after about 4.7 s.", run, "500-6511-00"),
		_mechanism("electric-company-sign", "Electric Company sign", "toy", [], [],
			"A sign on the speed bump ramp with three 5x7 dot blocks side by side, 15 columns by 7 rows, one color, on or off. The ROM draws it through the auxiliary port. PinMAME describes it as display 1, 15x7. "
			"LibPinMAME announced that display but delivered no frame for it in the ROM's own sign test; the frames go to the Controller Plugin API, and as segment data to VPinMAME, where ChangedLEDs numbers 0-14 are the 15 columns from left to right, "
			"each with seven dots in every second bit, the lowest bit being the bottom dot.", (*run, CORE_SOURCE, BULLETIN_131_SOURCE), "515-7202-00"),
		_mechanism("chance-scoop", "Chance scoop", "kicker", [q(12)], [s(9)],
			"A scoop at the left. The ball rests on 9 while the ROM shows a Chance or Community Chest card and Q12 throws it out. In the run that took about 11 s.", run, "500-6491-00"),
		_mechanism("left-plastic-ramp", "Left plastic ramp with diverter", "diverter", [q(30)], [s(39), s(31)],
			"The ramp has two entrances. The left one is beside the upper bumpers, open to the right, and closes gate 39; the centre one starts behind the bank door and closes gate 31. Both join in the left rear corner and run down the left side. "
			"At the front end diverter Q30 chooses: at rest the ball drops into the lock lane (22, 21, 20), energized the gate turns it into the left return lane (58). In the runs 39, and 31 while LOCK was dark, energized Q30 for about 5 s; 31 with LOCK lit (lamp 67) left it at rest. By service bulletin 135 a hard shot through the open bank door can fly up into the bracket of gate 31 and roll back, or stick behind the Free Parking sign. Some games have the optional clear plastic over the ramps that prevents it.", (*table, BULLETIN_135_SOURCE), "515-7221-00"),
		_mechanism("lock-lane", "Lock lane and lock kicker", "kicker", [q(8)], [s(22), s(21), s(20)],
			"The outermost lane at the left side holds up to three balls in a row, the first against the kicker on 22, the next on 21 and 20. The game locks two balls and serves a new one from the trough for each. "
			"The right ramp (48) then starts multiball: in the run the ROM showed MULTIBALL, fired the auto launch Q2 after about 6 s and the lock kicker Q8 about 1.4 s later. One stroke of Q8 throws the locked balls rearward up the lane; in the retained table they pass a one-way gate at "
			"about x 0.10, y 0.45. In attract mode the ROM keeps firing Q8 while a lock switch is closed and a ball is missing from the trough.", table, "500-5862-02"),
		_mechanism("right-plastic-ramp", "Right plastic ramp with diverter", "diverter", [q(31)], [s(48)],
			"The ramp starts at the right of the bank, closes gate 48 at its rear end and runs down the right side. At the front end diverter Q31 chooses: energized the ball goes to the right return lane (61), at rest it drops into the shooter lane. "
			"The ROM energizes Q31 for about 2 s after 48 in ordinary play and leaves it at rest when 48 starts multiball, so that ball is launched again.", table, "515-7220-00"),
		_mechanism("railroad-ramp", "Metal railroad ramp", "other", [], [s(10)],
			"A metal ramp left of the middle that ends in a wire ramp. The ball closes gate 10 on the wire, which bends back to the left and lets the ball down above the left slingshot. No coil. "
			"In multiball it relights the jackpot. The sign RELIGHT JACKPOT (lamp 43) and ADVANCE TO NEXT RAILROAD (lamp 44) stands on it.", (*table, RAILROAD_SIGN_PHOTO_SOURCE), "500-6510-00"),
		_mechanism("top-lane-post", "Orbit, top lanes and up/down post", "diverter", [q(32)], [s(25), s(28), s(17), s(18), s(19)],
			"The outer loop runs up the right side over 25, along the top arch and down the left side over 28, or the other way. The three top lanes A, B and C (17-19) open off the arch at the left. The post stands at the arch's left end, just before the left lane. "
			"Its spring holds it below the playfield; energized by Q32 it stands up, stops a ball that comes from the right and lets it fall into the top lanes, which lead to the upper bumpers. In the run the ROM raised it 0.17 s after 25 for about 2 s. 28 got no such response: Q32 stayed down for more than 2 s, then pulsed for 0.2 s while the ROM was firing many coils.", table, "500-6433-00"),
		_mechanism("left-flipper", "Lower left flipper", "other", [q(15)], [d(84), d(83)],
			"One 22-1080 coil on Q15, public 48. Button 84 makes the CPU apply 50v DC for 40 ms, then 1 ms every 12 ms. The end-of-stroke contact 83 opens at the top of the stroke and closes again if a ball pushes the bat back, which repeats the 40 ms pulse.",
			common + (RUNTIME_SOURCE, CORE_SOURCE), "500-5944-12"),
		_mechanism("right-flipper", "Lower right flipper", "other", [q(16)], [d(82), d(81)],
			"One 22-1080 coil on Q16, public 46, driven like the left one from the half-way contact 82 of the double-stacked right button, with end-of-stroke contact 81.", common + (RUNTIME_SOURCE, CORE_SOURCE), "500-5944-02"),
		_mechanism("upper-right-flipper", "Upper right flipper", "other", [q(14)], [d(88)],
			"A third flipper at the right side with a 23-1500 coil on Q14 (public 14) and without an end-of-stroke switch. Only the full press of the double-stacked right button (88) operates it, so a player can hold the lower right flipper up alone.",
			(MANUAL_SOURCE, RUNTIME_SOURCE), "500-5944-35"),
		_mechanism("left-slingshot", "Left slingshot", "kicker", [q(17)], [s(59)], "Either of two blade switches behind the rubber closes 59 and the ROM fires Q17.", run, "500-5849-00"),
		_mechanism("right-slingshot", "Right slingshot", "kicker", [q(18)], [s(62)], "Either of two blade switches behind the rubber closes 62 and the ROM fires Q18.", run, "500-5849-00"),
		*(_mechanism(f"{suffix}-bumper", f"{name} pop bumper", "kicker", [q(coil)], [s(switch)],
			f"A ball on the skirt closes {switch} and the ROM fires Q{coil}, which pulls the ring down. Lamp {lamp} lights the cap.", run) for suffix, name, coil, switch, lamp in bumpers),
		_mechanism("uk-left-outlane-deflector", "Left outlane ball deflector (UK only)", "diverter", [aux_id(33)], [s(1)],
			"Optional. A post that rises in the left outlane while Aux 1 is energized. By the cabinet wiring page the left Post Save button (1) operates it. The game needs the UK DIP setting and adjustment 48 for it. In the runs, with the country set to USA, the button did nothing.", (MANUAL_SOURCE, RUNTIME_SOURCE), "500-5788-02"),
		_mechanism("uk-right-outlane-deflector", "Right outlane ball deflector (UK only)", "diverter", [aux_id(35)], [s(8)],
			"Optional. The mirror of the left one: button 8 operates Aux 3.", (MANUAL_SOURCE, RUNTIME_SOURCE), "500-5788-02"),
		_mechanism("uk-center-post", "Center up/down post (UK only)", "diverter", [aux_id(34)], [s(1), s(8)],
			"Optional. A post with a red plastic top between the lower flippers. Both Post Save buttons pushed together operate Aux 2. The scanned playfield has no hole for it, so other games lack more than the coil.", (MANUAL_SOURCE, SCAN_SOURCE), "500-6293-00"),
	]


# --- Drivers -----------------------------------------------------------------------------------------
def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {driver["id"]: driver for driver in catalog["drivers"] if driver["id"] in DRIVER_NOTES}
	if set(by_id) != set(DRIVER_NOTES):
		raise RuntimeError(f"{NAME} driver family differs from the catalog: {sorted(set(DRIVER_NOTES) ^ set(by_id))}")
	records = []
	for driver_id in sorted(DRIVER_NOTES):
		source = by_id[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = DRIVER_NOTES[driver_id]
		records.append(record)
	return records


# --- Sources -----------------------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def _derivation(page: int, crop: str, xref: int, dpi: int, cap: int, size: str, quality: int) -> str:
	return (
		f"manual.pdf page {page}, crop box {crop}, scanned page rendered at its native resolution (embedded image xref {xref}, 2550px across 8.50in), "
		f"rendered at {dpi} dpi, capped to {cap}px wide, grayscale, {size} WebP quality {quality}"
	)


IMAGE_DERIVATIONS = {
	"switch-locations": _derivation(34, "0.11,0.03,0.53,0.7", 165, 252, 900, "901x1859", 40),
	"lamp-locations": _derivation(40, "0.08,0.03,0.97,0.92", 195, 172, 1300, "1301x1684", 25),
	"coil-flash-locations": _derivation(36, "0.11,0.02,0.94,0.68", 175, 198, 1400, "1401x1442", 28),
	"gi-wiring": _derivation(110, "0.03,0.03,0.97,0.97", 545, 175, 1400, "1401x1813", 35),
	"playfield-parts-below": _derivation(71, "0.03,0.03,0.97,0.97", 350, 175, 1400, "1401x1813", 25),
	"mechanism-assemblies": _derivation(82, "0.02,0.1,0.98,0.97", 405, 159, 1300, "1301x1525", 25),
	"flipper-circuit": _derivation(113, "0.03,0.03,0.97,0.97", 560, 163, 1300, "1301x1684", 35),
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	path = EXCERPT_ROOT / f"{name}.md"
	record: dict[str, Any] = {"id": f"excerpt.monopoly.{name}", "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": _file_sha256(path)}
	if name in IMAGE_DERIVATIONS:
		image = EXCERPT_ROOT / f"{name}.webp"
		record |= {"image": image.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image), "image_derivation": IMAGE_DERIVATIONS[name]}
	return record | {"method": "manual", "transcribed_by": credit, "reviewed": True}


def _runs(path: str, manifests: dict[str, str]) -> str:
	return ", ".join(f"{raw['name']} (run.json SHA-256 {raw['sha256'][:12]}..., directory manifest {manifests[raw['name']][:12]}...)" for raw in load_json(ROOT / path)["runtime"]["raw_runs"])


# source -> (retained file, SHA-256, Wayback capture, bulletin number, date, subject)
BULLETINS = {
	BULLETIN_130_SOURCE: ("bulletin-130.pdf", "a3a84c10b4411547df8852fd52eae3fd2ec278b564341410d113600eca138b59", "20250902082937", 130, "December 10, 2001", "Tips & Tricks - The Water Works Rotating Flipper"),
	BULLETIN_131_SOURCE: ("bulletin-131.pdf", "e741fa4cfcd3a450e68cfbfe4dede80b086c8550a11754dcd3ad4d700adf6a71", "20250831195407", 131, "January 23, 2002", "Electric Company Sign / Backbox J2 Harness Re-dress"),
	BULLETIN_135_SOURCE: ("bulletin-135.pdf", "926905b260b3f1146ddd5848eb36711c9c4739b74378cbc090478b4623392d9f", "20250901214203", 135, "May 1, 2002", "Optional Monopoly Ramp Butyrate Fix Kit"),
}
BULLETIN_URL = "https://web.archive.org/web/{capture}id_/https://www.ipdb.org/files/4505/Stern_2001_Monopoly_Service_Bulletin_{number}.pdf"


def source_records() -> list[dict[str, Any]]:
	table_uri = f"external:pinmame-vpx-sources/stern/{SLUG}/"
	manuals_uri = f"external:pinmame-manuals/by-machine/{MACHINE_ID}/"
	seed = _callout_seed()
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for monopoly and its nine clones.", "license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/sims/se/prelim/monopoly.c lines 297-450 (ROM sets and drivers), 470-489 (GEN_WS, displays 128x32 and 15x7, FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L), two extra lamp columns, "
				"SE_BOARDID_520_5192_00_J3 | SE_BOARDID_520_5197_00) and 495-551 (the simulated Water Works flipper, which writes switch 30 unless VPINMAME is defined); src/wpc/se.c switch_r (~core_getSwCol), dedswitch_r (81-84 and 88), dip_r, "
				"se_solenoid_w (Q15 and Q16 moved to 47 and 45), the 520-5192-00 latch at 33-35, the fast-flip watch for driver names beginning with monopoly (line 368, public 15), the 520-5197-00 display, the "
				"G.I. relay at gi[0] and the memory-protect gate on -3; src/wpc/core.c core_updateSw, which rewrites end-of-stroke inputs 81 and 83."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch, DIP, solenoid, lamp and GI address rules and notes", "license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": "https://web.archive.org/web/20250607171937id_/https://www.ipdb.org/machine.cgi?id=4505",
			"sha256": IPDB_CAPTURE_SHA256, "acquired_at": "2026-12-23T23:24:00Z",
			"locator": (
				"Wayback Machine capture of IPDB machine 4505: Stern Pinball, September 2001, model 75, Whitestar, 3 flippers, 6 pop bumpers; design by Pat Lawlor, art by John Youssi, dots by Kurt Andersen, "
				f"mechanics by John Krutsch, music and sound by Chris Granner, software by Louis Koziarz and Greg Dunlap. Retained at {manuals_uri}ipdb-4505.html."
			),
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors; archived by the Internet Archive",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": "internal:families/opdb/g48w3.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "families/opdb/g48w3.json"),
			"locator": "Committed OPDB family G48w3, whose one machine is G48w3-Mq1Zk", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": MANUAL_URL, "original_filename": MANUAL_ORIGINAL_NAME, "sha256": MANUAL_SHA256, "acquired_at": "2026-12-23T23:26:00Z",
			"locator": (
				"Stern Monopoly game manual with schematics, 169-page scan of IPDB machine 4505's file, retrieved from the Internet Archive and retained as "
				f"{manuals_uri}manual.pdf. Printed page numbers are 17 lower than PDF pages; PDF pages 9 and 11 are printed DR. 4 and DR. 6."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				_excerpt("switch-matrix", "PDF page 9, printed page DR. 4, switch matrix grid and dedicated switches; part columns from PDF page 34, printed page 17"),
				_excerpt("switch-locations", "PDF page 34, printed page 17, switch location drawing"),
				_excerpt("lamp-matrix", "PDF page 9, printed page DR. 4, lamp matrix grid; PDF page 112, printed page 95, terminal strips and fuses"),
				_excerpt("lamp-locations", "PDF page 40, printed page 23, lamp location drawing"),
				_excerpt("coil-table", "PDF page 11, printed page DR. 6, Coils Detailed Chart Table; PDF page 151, printed page 134, solenoid expander"),
				_excerpt("coil-flash-locations", "PDF page 36, printed page 19, coil and flash lamp location drawings"),
				_excerpt("gi-wiring", "PDF page 110, printed page 93, General Illumination circuit"),
				_excerpt("playfield-parts-below", "PDF page 71, printed page 54, general playfield parts and switches (below)"),
				_excerpt("flipper-circuit", "PDF page 113, printed page 96, 3-flipper circuit wiring diagram"),
				_excerpt("cabinet-wiring", "PDF page 115, printed page 98, cabinet and coin door wiring"),
				_excerpt("mechanism-assemblies", "PDF pages 82-105, printed pages 65-88, assembly drawings and part tables"),
				_excerpt("bulbs-and-sockets", "PDF pages 79-81, printed pages 62-64, bulbs and sockets"),
				_excerpt("monopoly-tests", "PDF page 43, printed page 26, Monopoly Tests; PDF page 147, printed page 130, bank opto boards"),
				_excerpt("game-operation", "PDF page 23, printed page 6, instruction card; PDF pages 51 and 58, printed pages 34 and 41, adjustments"),
			],
		},
		*({
			"id": identifier, "kind": "manual", "uri": BULLETIN_URL.format(capture=capture, number=number), "original_filename": f"Stern_2001_Monopoly_Service_Bulletin_{number}.pdf", "sha256": digest, "acquired_at": "2026-12-23T23:26:00Z",
			"locator": f"Stern Technical Service Bulletin {number} of {date}, {subject}; retained as {manuals_uri}{name}.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Stern Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [_excerpt(f"service-bulletin-{number}", f"Service Bulletin {number}, whole document")],
		} for identifier, (name, digest, capture, number, date, subject) in BULLETINS.items()),
		{
			"id": SCAN_SOURCE, "kind": "human_review", "uri": f"{manuals_uri}photos/playfield-scan-75dpi.png", "original_filename": "Monopoly_600dpi.tif", "sha256": SCAN_SHA256,
			"locator": (
				"Scan of a bare Monopoly playfield from above, 1577x3475 pixels, reduced from the contributor's 12619x27800 pixel, 600 dpi TIFF (SHA-256 "
				f"{SCAN_ORIGINAL_SHA256}). It shows the drilled holes and slots of the playfield, among them the short slots of the two adjustable outlane posts, and no opening for the three UK assemblies."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Scan from the contributor's pinball resource collection",
		},
		*({
			"id": identifier, "kind": "human_review", "uri": _GALLERY, "original_filename": name, "sha256": digest,
			"locator": f"Pinside machine gallery, {subject}; retained as {manuals_uri}photos/{name}, its address in photos/pinside-urls.txt.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Pinside member; hosted by Pinside",
		} for identifier, (name, digest, subject) in PHOTOS.items()),
		{
			"id": OUTLANE_PHOTO_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/images/4505/image-16.jpg", "original_filename": OUTLANE_PHOTO[0], "sha256": OUTLANE_PHOTO[1],
			"locator": f"Photograph of a machine for the American market from the front. A post with a white rubber stands in the short slot of the left outlane. Retained as {manuals_uri}photos/{OUTLANE_PHOTO[0]}.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": "Hosted by the Internet Pinball Database",
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True, "uri": table_uri + quote(TABLE_NAME), "original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": (
				f"Retained VPX recreation, version 1.2 of 2017-05-18. Playfield bounds {TABLE_BOUNDS}; normalized coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}. "
				f"Placement seed tools/seeds/stern/{SLUG}-spatial.json."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "JPSalas (table author)",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True, "uri": table_uri + f"{EXTRACTION_NAME}/script.vbs", "original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": (
				"Embedded script of the retained table: cGameName monopoly, sega.vbs 3.23. Known defects: the Water Works home position is written to 40 instead of 30, the upper right flipper follows the right flipper "
				"instead of callback 14, nothing writes 88, and the three UK posts are commented out."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION; not redistributed", "attribution": "JPSalas (table author)",
			"excerpts": [_excerpt("vpx-script-bindings", f"Controller-binding lines of {EXTRACTION_NAME}/script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}",
			"locator": (
				f"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under {EXTRACTION_NAME}; manifest SHA-256 "
				f"{EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, extracted with vpxtool from a readable copy (SHA-256 {READABLE_COPY_SHA256}). "
				"vpxtool stops at a gate whose type field holds 0; the copy differs from the table only in that field of the stream GameItem434, set to 1, and in six bytes of unused padding behind the stream's end."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs", "original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Sega/Stern Whitestar script library the table loads, retained beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs lines 20-39 (constants), 52-69 (DIP form) and 72-88 (key handler)", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/monopoly.zip", "revision": "3.20", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned monopoly 3.20 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": ROM_233_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/monop233.zip", "revision": "2.33", "sha256": ROM_233_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive with the pinned monop233 2.33 ROM set; identifies the ROM the harness booted. ROM bytes stay external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"{len(RUN_MANIFESTS)} LibPinMAME harness runs of monopoly 3.20 (library SHA-256 {RUNTIME_LIBRARY_SHA256[:12]}...) from empty NVRAM with built-in mechanisms off: "
				f"{_runs(RUNTIME_EVIDENCE_PATH, RUN_MANIFESTS)}. Scenarios are under tools/harness-scenarios/whitestar; tools/monopoly_2001_runtime_evidence.py derives the evidence."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": RUNTIME_233_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_233_PATH}", "revision": PINMAME_REVISION, "sha256": _file_sha256(ROOT / RUNTIME_233_PATH),
			"locator": f"One harness run of monop233 2.33 under the same conditions: {_runs(RUNTIME_233_PATH, RUN_MANIFESTS_233)}.",
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus",
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", "uri": f"internal:tools/seeds/stern/{SLUG}-callouts.json", "sha256": _file_sha256(CALLOUT_SEED_PATH),
			"locator": (
				"Factory drawing check of PDF pages 34, 36, 40, 71, 82, 105 and 110 and the playfield scan: a placement is validated when its own callout lands within 0.07 normalized of it under "
				"both fits (tools/drawing_callouts.py). A placement measured on one drawing is checked on another. The lamp sockets are measured on the two bottom views, PDF pages 71 and 110, whose controls are mechanical parts only, and checked "
				"on the lamp drawing of page 40; 61 of them are drawn on both and agree within 0.011. The trough switches and the end-of-stroke contacts are carried over from the assembly drawings of PDF pages 84 to 86 over shared mounting features "
				f"(tools/monopoly_2001_registrations.py). Reads, overlays and the generator are retained under review-artifacts/{seed['retained_artifacts']['directory']}."
			),
			"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		},
	]


# --- Build ---------------------------------------------------------------------------------------------
def build() -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": NAME, "manufacturer": "Stern", "year": 2001, "kind": "physical_pinball", "model_number": "75", "ipdb_id": 4505, "opdb_id": "G48w3-Mq1Zk",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "author_ready", "missing": [],
			"dimensions": {name: "validated" for name in (
				"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement",
			)},
		},
		"controller": {"platform": "pinmame.whitestar", "inversion_applied_by_emulator": True},
		"drivers": drivers(), "inputs": input_devices(), "outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(), "displays": displays(),
		"mechanisms": mechanisms(), "relationships": [], "sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"}, "conflicts": [],
	}
	devices = definition["inputs"] + definition["outputs"]
	identifiers = [device["id"] for device in devices]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"{NAME} device identifiers are not unique: {duplicates}")
	for mechanism in definition["mechanisms"]:
		unknown = [item for item in mechanism["actuators"] + mechanism["sensors"] if item not in identifiers]
		if unknown:
			raise RuntimeError(f"{NAME} mechanism {mechanism['id']} names unknown devices: {unknown}")
	decisions = drawing_callouts.apply_to_definition(definition, _callout_seed(), CALLOUT_SOURCE)
	disagreeing = sorted(identifier for identifier, decision in decisions["placements"].items() if not decision["agrees"])
	unvalidated = [placement["id"] for device in devices + definition["displays"] for placement in device["spatial"].get("placements", []) if placement["provenance"]["status"] != "validated"]
	if disagreeing or unvalidated:
		raise RuntimeError(f"{NAME} placements without a drawing confirmation: {disagreeing or unvalidated}")
	return definition


# --- Extraction manifest -------------------------------------------------------------------------------
def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"{NAME} retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest", "version": 1,
		"files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)} for path in paths],
	}


def configured_vpx_sources_root() -> Path:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		raise RuntimeError(f"PINMAME_VPX_SOURCES_ROOT is required to verify the retained {NAME} extraction")
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"{NAME} retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError(f"{NAME} retained extraction manifest does not match the files under the extraction")
	files = actual["files"]
	identity = (len(files), sum(int(item["size"]) for item in files), hashlib.sha256(canonical_bytes(actual)).hexdigest())
	if identity != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(f"{NAME} retained extraction identity mismatch: files={identity[0]}, bytes={identity[1]}, manifest_sha256={identity[2]}")
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	manifest = build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)
	if hashlib.sha256(canonical_bytes(manifest)).hexdigest() != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"{NAME} extraction differs from its pinned identity; the retained manifest stays as it is")
	if manifest_path.exists():
		if manifest_path.read_bytes() != canonical_bytes(manifest):
			raise RuntimeError(f"{NAME} retained extraction manifest was changed; it stays as it is: {manifest_path}")
		return manifest_path
	write_json(manifest_path, manifest)
	return manifest_path


# --- Spatial report ------------------------------------------------------------------------------------
def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"] + definition["displays"]
	placed = [device for device in devices if device["spatial"]["status"] == "validated"]
	seed = _callout_seed()
	check_result = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	projections = {
		entry["id"]: entry["projection"]
		for category in ("switch", "solenoid", "lamp", "gi", "display") for entries in _spatial_seed()[category].values() for entry in entries if entry.get("projection")
	}
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right", "y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "readable_copy_sha256": READABLE_COPY_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "manual_sha256": MANUAL_SHA256,
			"spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH), "callout_seed_sha256": _file_sha256(CALLOUT_SEED_PATH),
		},
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES, "manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"manifest_uri": f"external:pinmame-vpx-sources/{EXTRACTION_MANIFEST_RELATIVE_PATH.as_posix()}", "source_ref": VPX_EXTRACTION_SOURCE,
		},
		"drawing_callout_check": drawing_callouts.summary(seed, check_result, f"tools/seeds/stern/{SLUG}-callouts.json", _file_sha256(CALLOUT_SEED_PATH)),
		"placed_device_count": len(placed),
		"placement_count": sum(len(device["spatial"]["placements"]) for device in placed),
		"not_applicable_device_count": len(devices) - len(placed),
		"table_projections": projections,
		"measured_placements": {
			identifier: {"page": seed["pages"][item["page"]]["locator"].split(",")[0].split(":")[0], "normalized": item["normalized"], "checked_on": seed["pages"][seed["checks"][identifier]["page"]]["locator"].split(",")[0].split(":")[0] if identifier in seed["checks"] else None}
			for identifier, item in sorted(seed["measurements"].items())
		},
		"unchecked_placements": dict(sorted(seed["excluded_checks"].items())),
		"unresolved_geometry": [],
		"promotion_decision": "author_ready: every used or optional playfield device and the playfield display have a placement confirmed on a factory drawing or projected onto a confirmed part, and every other device has a controlled not-applicable record.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	check_result = report["drawing_callout_check"]
	lines = [
		f"# {NAME} (Stern, 2001) spatial audit", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Table coordinates are x/{PLAYFIELD_WIDTH:g} and y/{PLAYFIELD_HEIGHT:g}, rounded to at most six places.", "",
		f"{report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a controlled `not_applicable` record.", "",
		"## Drawing callout check", "",
		f"{check_result['rule']} It validates {check_result['validated']} of the {check_result['checked']} placements it checks ([seed](../../../{check_result['seed']})).", "",
		"## Placements projected from another table object", "",
	]
	lines += [f"- `{identifier}`: {text}." for identifier, text in report["table_projections"].items()]
	lines += ["", "## Placements measured on a factory drawing", "", "The table has no object for these parts, or none at the part's own position.", "", "| Placement | Measured on | x, y | Checked on |", "| --- | --- | --- | --- |"]
	lines += [f"| `{identifier}` | {item['page']} | {item['normalized'][0]}, {item['normalized'][1]} | {item['checked_on'] or 'no second callout, see below'} |" for identifier, item in report["measured_placements"].items()]
	lines += ["", "Placements the callout check leaves out:", ""]
	lines += [f"- `{identifier}`: {text}." for identifier, text in report["unchecked_placements"].items()]
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def artifacts() -> tuple[tuple[Path, bytes], ...]:
	if STALE_PARTIAL_PATH.exists():
		raise RuntimeError(f"Stale {NAME} partial definition: {STALE_PARTIAL_PATH}")
	definition = build()
	report = build_spatial_report(definition)
	return (
		(DEFINITION_PATH, canonical_bytes(definition)),
		(SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
		(KNOWLEDGE_PATH, KNOWLEDGE_SEED_PATH.read_bytes()),
	)


def generate() -> Path:
	outputs = artifacts()
	definition = dict(outputs)[DEFINITION_PATH]
	if DEFINITION_PATH.exists() and DEFINITION_PATH.read_bytes() != definition:
		raise RuntimeError(f"Refusing to overwrite a changed author-ready {NAME} definition; remove it first to replace it: {DEFINITION_PATH}")
	errors = validate_machine(json.loads(definition), ROOT)
	if not KNOWLEDGE_PATH.exists():
		# The note the definition cites is one of the outputs, so its absence alone does not make the candidate invalid.
		absent = f"$.knowledge.path: referenced note does not exist: {KNOWLEDGE_PATH.relative_to(ROOT).as_posix()}"
		errors = [error for error in errors if error != absent]
	if errors:
		raise RuntimeError(f"{NAME} candidate definition is not valid: {errors[:5]}")
	for path, content in outputs:
		write_bytes(path, content)
	return DEFINITION_PATH


def check() -> None:
	for path, content in artifacts():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"{NAME} deterministic artifact drift: {path}")
	print(f"{NAME} definition, knowledge note and spatial report match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and its generated artifacts")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, knowledge note and spatial report")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		print(f"{NAME} extraction manifest written: {write_extraction_manifest(configured_vpx_sources_root())}")
	elif args.verify_extraction:
		verify_extraction_manifest(configured_vpx_sources_root())
		print(f"{NAME} retained extraction matches its pinned manifest identity.")
	elif args.check:
		check()
	else:
		print(f"Wrote {generate()}")


if __name__ == "__main__":
	main()

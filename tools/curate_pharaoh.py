"""Deterministic Pharaoh (Williams, 1981) curation.

Authority: the instruction booklet (16P-504-103) and instruction and drawing set (16P-504-101) for
physical construction and wiring; the pinned PinMAME source for transport; the retained pharo_l2
harness runs for observed ROM behavior; the pinned VR Room v2.0.3 script for runtime bindings.
Placements come from the photo register over the playfield pictures of the retained VR Room v2.0.3
table. The record stays partial while ``spatial.UNSETTLED`` names a placement that the register cannot
confirm; any other placement that is not validated stops the build.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_external_evidence_manifest as manifests  # noqa: E402
from build_external_evidence_manifest import check_manifest, write_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
import pharaoh_runtime_evidence as runtime_evidence  # noqa: E402
import pharaoh_spatial as spatial  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.pharaoh.1981"
GAME = "pharo_l2"
BASE = "47f78fea24a3a8750984c1126454708956d3bf55"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_SHA = "f5214217ab18636c2ba7c56bf46957bd96031e920af15fca216df2e55abbaec1"
ROM_MEMBERS = {
	"ic14.716": (2048, "e0c6b776eddc060c42a483de6cc96a1c9f2afcf7"),
	"ic17.532": (4096, "fb0b7f247673dae0744d4188e1a03749a2237165"),
	"ic20.716": (2048, "bcf017b01236f755cee419e398bbd8955ae3576a"),
	"ic26.716": (2048, "98bb3a74548b7d9c5d7b8432369658ed32e8be07"),
	"sound12.716": (2048, "eac54376fe77acf46e485ab561a01220910c1fd6"),
	"speech4.532": (4096, "bf5947d186141504fd182065533d4efbfd27441d"),
	"speech5.532": (4096, "e24ad970ed202165230fab999be42bea0f861fdd"),
	"speech6.532": (4096, "88f6c508f2a7000bbf6c9c26e1029cf9a241d5ca"),
	"speech7.532": (4096, "49c2ad60d82d02f0529329f7cb4b57339d6546c6"),
}
NVRAM_SHA = "f51842c5280760e17cd4271d28cca9bbfbb486169ae84c095a3893364e2e4d1b"
HARNESS = runtime_evidence.HARNESS
HARNESS_MANIFEST_SHA = "b2a044fd86fdee9d384e9446fdc182a99e7aa4aacb4b493a1aeef159638ecc85"
OPDB_SHA = "690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93"
DEFINITION = Path("machines/partial/williams/pharaoh-1981.json")
SEED = Path("tools/seeds/williams/pharaoh-1981.json")
KNOWLEDGE = Path("knowledge/williams/pharaoh-1981.md")
REPORT = Path("reports/spatial/williams/pharaoh-1981.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = runtime_evidence.OUTPUT
RUNTIME_SHA = "0ae8266213ba8f0c95478a94a6278c29369374b0cf31a4a6b0c7c0decc6f13b8"
READINGS = runtime_evidence.READINGS
READINGS_SHA = "7f197365cc377f2a60e71e97782f692fdc9cffa308445fe39fbc9b7a9b0eb9d3"
MANUAL_DIRECTORY = Path("by-machine") / MACHINE_ID
WAYBACK = "https://web.archive.org/web/{stamp}id_/https://www.ipdb.org/files/1778/{name}"
ACQUIRED = "2026-12-16T08:29:19Z"
REVISION_COMMITTED = "2026-10-25T20:16:49Z"
SCRIPT_REVISION_COMMITTED = "2026-07-07T06:37:05Z"
EXTRACTED = "2026-12-16T08:49:10Z"
TABLE_ACQUIRED = "2026-12-16T08:48:28Z"
PHOTOS_ACQUIRED = "2026-12-24T16:30:10+01:00"
MANUAL_RIGHTS = "NOASSERTION; retained for local research; original copyright retained; full document not redistributed"
MANUAL_ATTRIBUTION = "Williams Electronics, Inc.; hosted by the Internet Pinball Database, retrieved from the Internet Archive's Wayback Machine"

MANUAL = "manual.pharaoh-booklet"
DRAWINGS = "manual.pharaoh-drawing-set"
IPDB = "ipdb.pharaoh"
OPDB = "opdb.pharaoh"
SOURCE = "pinmame.pharaoh"
CORE = "pinmame.system-7-current"
SCRIPT = "vpx.pharaoh-vr-room-2-0-3"
TABLE = spatial.TABLE
EMBEDDED = spatial.EMBEDDED
PINSIDE = spatial.PINSIDE
RUN = "runtime.pharaoh"

DOCUMENTS = {
	MANUAL: ("Williams_1981_Pharaoh_Instruction_Booklet.pdf", "d655826ab07e3ab399791da9ab263207e1f36cdd801ec98850fec63d5e0f7147", 504571, 13, "20240731032815", "16P-504-103", "instruction booklet"),
	DRAWINGS: ("Williams_1981_Pharaoh_Manual.pdf", "00c1fff60062627a5d30254a20e6e432505a22a05b0932f13fa3d3b86ecc7a16", 2749490, 42, "20240731050835", "16P-504-101", "instruction and drawing set"),
}
IPDB_PAGE = ("ipdb-1778.html", "562e55e7d01da8e6edae673d35a1adb42edb6912456133573ca3ca742c996296", 35692)
SOURCE_FILES = {
	"LICENSE": "21cde7ac6cffe0fa9e3a66beb89e0db1b78caa7bb8b8041d1b483f36460e026e",
	"src/wpc/core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"src/wpc/core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0",
	"src/wpc/s7.h": "00849d86671f0cfc3e2ce3bed12a2e2023c5df0dc81ee50123433514d70379ae",
	"src/wpc/wmssnd.c": "5d9d431416150e22fddf850b59e377d7f923fa7bda067e830729891670eff82f",
	"src/wpc/s7games.c": "cc9cf65dc56416331b537f4595b8f6ce6415e018d2bcf502a74d3b974377e6d7",
	"src/wpc/s7.c": "908c575b40483e47fe0296943b69f74506c10081d3fea8ee361611ef7f6a9f85",
}
SCRIPT_FILES = {
	SCRIPT: ("Pharaoh (Williams 1981) w VR Room v2.0.3.vbs", "d02dc6005d28c676b6201ec8435f3f3796ba3a5e608cd6df5ca97dcbbe3db2e7"),
}
EXCERPTS = {
	"board-switches.md": "4b690c6a8c69136872b50fed5f30e98f96593a9edbb0c4acfb46d7671d79c675",
	"cabinet-and-power.md": "a697bb5e391995d5ab2a7e47327bce058f64249bf495d70b7a77662f2cb2f751",
	"diagnostics.md": "4f692704a4f7b0e71fbd64da4402178e5bed2f12e5715e256546319681151361",
	"game-operation.md": "f1db87d21174bd02551a5aefeb95bdbab8ffbf742faabc9700051c0dc3d6ca40",
	"identity.md": "5269ea7a5d8d7040c5285a2269bfe292d23250051cdc24bfcb0448af0896c0ba",
	"insert-board.md": "36b75252d0b640d590ae8f041bf77fbba52f45981e3fdee28a460da7c299320d",
	"lamp-matrix.md": "390831f52f0b3ba67e1d888f7ec9f7ceda33a3e224947833fa9117b1d03c54dd",
	"lamp-wiring.md": "9833013503dc3896bbd745ab1df7c6b9569fec2662882bfb4c2934257b774946",
	"script-bindings.md": "914a23c59e25470639f0302b5659ff4dcbe1906a5d4fb93beee7584386de2fcb",
	"solenoid-connections.md": "32a00a6300c2ee424471dc6e9faac8a5694a6794ffac572a1fa8b6ae7c02f589",
	"spatial-method.md": spatial.EXCERPT_SHA,
	"switch-matrix.md": "f3bb798a3f2288d5bc7a414661760b4349b643d016468289aa44a056234d59a1",
}
LOCATORS = {
	"board-switches.md": "Drawing set PDF page 22 / printed 16, sound board BOM switch rows; PDF pages 7-8 / printed 8, CPU board BOM switch rows and assembly view",
	"cabinet-and-power.md": "Drawing set PDF pages 35-36 / printed 23 Cabinet Wiring Diagram, PDF page 20 / printed 15 Power Wiring Diagram (K1, 3P8 GI, fuses), PDF page 2 Foreword",
	"diagnostics.md": "Booklet PDF pages 6-13: Display Digits, Sound, Lamp, Solenoid and Switch tests, Auto-Cycle, CPU and sound board self-tests",
	"game-operation.md": "Booklet PDF pages 1-2 and 5, board requirements, Game Operation and Table 2 Function 29; drawing set PDF page 4 / printed 5/6, Power Turn-On and Game Setup",
	"identity.md": "IPDB 1778 capture fields, OPDB snapshot entries G41vn and G41vn-MD1jB, pinned s7games.c pharo_l2/pharo_l2b blocks, and both document covers",
	"insert-board.md": "Drawing set PDF pages 27-28 / printed 19, Insert Board Wiring Diagram: backbox lamps on 9P1, 9L3 Backbox G.I. Relay on 9P2, and displays",
	"lamp-matrix.md": "Booklet PDF page 7, Figure 1 Lamp Matrix: all 64 cells and column/row headers",
	"lamp-wiring.md": "Drawing set PDF pages 37-38 / printed 24, Playfield Lamp Wiring Diagram: column/row wiring, all 64 location cells, row-major bulb list and general illumination",
	"script-bindings.md": "VR Room v2.0.3 corpus script and retained embedded script: solenoid callbacks, switch handlers, Lampz bindings and magnet/GI handlers",
	"solenoid-connections.md": "Booklet PDF pages 8-9: Figure 2 Solenoid Chart and Table 4 (every row, column and note); drawing set PDF pages 39-40 / printed 25, Playfield Solenoid Wiring Diagram",
	"spatial-method.md": "Retained VR Room v2.0.3 table identity, extraction and playfield pictures, the photo register, the part that marks each device, and the not-applicable devices",
	"switch-matrix.md": "Booklet PDF pages 10-11: Figure 3 Switch Chart and Figure 5 Switch Matrix (all 64 cells and headers); drawing set PDF pages 41-42 / printed 26, Playfield Switch Wiring Diagram",
}
UNREVIEWED = {"identity.md", "script-bindings.md", "spatial-method.md"}

SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 2: "Ball Roll Tilt", 3: "Credit Button", 4: "Right Coin Switch",
	5: "Center Coin Switch", 6: "Left Coin Switch", 7: "Slam Tilt", 8: "High Score Reset",
	9: "Left Magnet Button", 10: "Right Magnet Button",
	13: "Left Inside Rollover", 14: "Right Inside Rollover", 15: "Left ? Lane Rollover", 16: "Right ? Lane Rollover",
	17: "Upper Left 3-Bank Bottom Target", 18: "Upper Left 3-Bank Center Target", 19: "Upper Left 3-Bank Top Target",
	20: "Upper Kicker",
	21: "Upper Center 3-Bank Left Target", 22: "Upper Center 3-Bank Center Target", 23: "Upper Center 3-Bank Right Target",
	24: "Left Kicker",
	25: "Lower Center 3-Bank Bottom Target", 26: "Lower Center 3-Bank Center Target", 27: "Lower Center 3-Bank Top Target",
	28: "Upper Bull's-Eye Target",
	29: "Lower Right 3-Bank Top Target", 30: "Lower Right 3-Bank Center Target", 31: "Lower Right 3-Bank Bottom Target",
	32: "Lower Bull's-Eye Target",
	33: "Slaves Tomb Shooter", 34: "Upper Eject Hole", 35: "Lower Eject Hole", 36: "Outhole",
	38: "Ball Ramp Left Switch", 39: "Ball Ramp Right Switch", 40: "Ballshooter Trough",
	41: "Captive Ball", 42: "Playfield Tilt", 43: "Hidden Tomb Shooter", 44: "Right Kicker",
}
CABINET_SWITCHES = set(range(1, 11))
UPPER_SWITCHES = {17, 18, 19, 20, 21, 22, 23, 28, 33, 34, 41}

# Column-major public lamps 1-64 (matching PinMAME and m-38 location grid).
LAMP_LABELS = [
	# Col 1 (1-8)
	"Same Player Shoots Again (Backbox)", "Ball in Play", "Tilt", "Game Over", "Match", "High Score to Date", "Bonus Ball Timer", "Same Player Shoots Again (Playfield)",
	# Col 2 (9-16)
	"Left Magnet Bottom Arrow", "Left Magnet 2+ Arrow", "Left Magnet 4+ Arrow", "Right Magnet Bottom Arrow", "Right Magnet 2+ Arrow", "Right Magnet 4+ Arrow", "Left ? Lane", "Right ? Lane",
	# Col 3 (17-24)
	"2X Scoring", "Hidden Tomb Collect Bonus", "Lower Center 3-Bank", "Lower Right 3-Bank", "PHARAOH P (Playfield)", "PHARAOH H (Playfield, 2nd letter)", "PHARAOH A (Playfield, 3rd letter)", "PHARAOH R (Playfield)",
	# Col 4 (25-32)
	"PHARAOH A (Playfield, 5th letter)", "PHARAOH O (Playfield)", "PHARAOH H (Playfield, last letter)", "Upper Bull's-Eye Target", "Upper Left 3-Bank Bottom Arrow", "Upper Left 3-Bank Center Arrow", "Upper Left 3-Bank Top Arrow", "Lower Bull's-Eye Target",
	# Col 5 (33-40)
	"Slaves Tomb Extra Ball When Lit", "Upper Eject Hole Arrow", "Lower Eject Hole Arrow", "PHARAOH P (Backbox)", "PHARAOH H (Backbox, 2nd letter)", "PHARAOH A (Backbox, 3rd letter)", "PHARAOH R (Backbox)", "PHARAOH A (Backbox, 5th letter)",
	# Col 6 (41-48)
	"PHARAOH O (Backbox)", "PHARAOH H (Backbox, last letter)", "Extra Ball When Lit Hidden Tomb", "Slaves Tomb General Illumination", "Captive Ball General Illumination", "Upper Center 3-Bank Left Arrow", "Upper Center 3-Bank Center Arrow", "Upper Center 3-Bank Right Arrow",
	# Col 7 (49-56)
	"Bonus 1", "Bonus 2", "Bonus 3", "Bonus 4", "Bonus 5", "Bonus 6", "Bonus 7", "Bonus 8",
	# Col 8 (57-64)
	"Bonus 9", "Bonus 10", "Bonus 20", "Bonus 30", "Bonus 40", "2X Bonus Multiplier", "3X Bonus Multiplier", "5X Bonus Multiplier",
]
BACKBOX_LAMPS = set(range(1, 8)) | set(range(36, 43))
UPPER_LAMPS = {21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 34, 44, 45, 46, 47, 48}

SOLENOIDS = {
	1: ("Ball Release", "coil", "GRY-BRN", "2P11-4, 8P3-1, 8P6-11", "Q15", "SA-23-850-DC"),
	2: ("Ball Ramp Thrower", "coil", "GRY-RED", "2P11-5, 8P3-2, 8P6-12", "Q17", "SG-23-850-DC"),
	3: ("Backbox Gen. Illum. Relay", "relay", "GRY-ORN", "2P11-7, 9P2-2", "Q19", "5580-09613-00"),
	4: ("Upper Playfield Gen. Illum. Relay", "relay", "GRY-YEL", "2P11-8, 8P3-4", "Q21", "5580-09613-00"),
	5: ("Lower Playfield Gen. Illum. Relay", "relay", "GRY-GRN", "2P11-9, 8P3-5, 8P6-13", "Q23", "5580-09613-00"),
	6: ("Slaves Tomb Ball Shooter", "coil", "GRY-BLU", "2P11-3, 8P3-6", "Q25", "SG-23-750-DC"),
	7: ("Hidden Tomb Ball Shooter Relay", "relay", "GRY-VIO", "2P11-2, 8P3-7, 8P6-14", "Q27", "5580-09613-00"),
	9: ("Upper Left Drop Targets Reset", "coil", "BRN-BLK", "2P9-9, 8P3-9", "Q31", "SA3-23-850-DC"),
	10: ("Upper Center Drop Targets Reset", "coil", "BRN-RED", "2P9-7, 8P3-10", "Q33", "SA3-23-850-DC"),
	11: ("Lower Center Drop Targets Reset", "coil", "BRN-ORN", "2P9-1, 8P3-11, 8P6-15", "Q35", "SA3-23-850-DC"),
	12: ("Lower Right Drop Targets Reset", "coil", "BRN-YEL", "2P9-2, 8P3-12, 8P6-16", "Q37", "SA3-23-850-DC"),
	13: ("Upper Eject Hole", "coil", "BRN-GRN", "2P9-3, 8P3-13", "Q39", "SG-23-850-DC"),
	14: ("Lower Eject Hole", "coil", "BRN-BLU", "2P9-4, 8P3-14, 8P6-17", "Q41", "SG-23-850-DC"),
	15: ("Bell", "coil", "BRN-VIO", "2P9-5, 7P1-17", "Q43", "SM-29-1000-DC"),
	16: ("Coin Lockout", "coil", "BRN-GRY", "2P9-6, 7P1-18, 7P2-4", "Q45", "SM-35-4000-DC"),
	17: ("Upper Kicker", "coil", "BLU-BRN", "2P12-7, 8P3-17", "Q2", "SG-23-850-DC"),
	18: ("Left Kicker", "coil", "BLU-RED", "2P12-4, 8P3-18, 8P6-7", "Q4", "SG-23-850-DC"),
	19: ("Right Kicker", "coil", "BLU-ORN", "2P12-3, 8P3-19, 8P6-8", "Q6", "SG-23-850-DC"),
	21: ("Left Magnet Relay", "relay", "BLU-GRN", "2P12-8, 8P3-21, 8P6-9", "Q10", "5580-09613-00"),
	22: ("Right Magnet Relay", "relay", "BLU-BLK", "2P12-9, 8P3-22, 8P6-10", "Q12", "5580-09613-00"),
}
SPECIAL_SWITCHES = {17: 20, 18: 24, 19: 44}
SPECIAL_WIRING = {
	17: ("ORN-BRN", "2P13-5, 8P3-24", "8SW65"),
	18: ("ORN-RED", "2P13-3, 8P3-25, 8P6-5", "8SW66"),
	19: ("ORN-BLK", "2P13-2, 8P3-26, 8P6-6", "8SW67"),
}
CABINET_OR_BACKBOX_SOLENOIDS = {3, 15, 16}
SERVICE_ROLES = {-7: "service.advance", -6: "service.auto-manual", -5: "service.cpu-diagnostic", -4: "service.sound-diagnostic"}
CABINET_ROLES = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "service.high-score-reset",
	9: "cabinet.left-magnet-button", 10: "cabinet.right-magnet-button"}
GI_ROLES = {4: "gi.upper-playfield", 5: "gi.lower-playfield"}
SOLENOID_ROLES = {3: "cabinet.backbox-general-illumination-relay", 15: "cabinet.bell", 16: "cabinet.coin-lockout"}
POLARITY = ("Normally open: the drawing set's switch wiring sheet draws its TYPICAL matrix cell as an open contact in series with a diode, "
	"the cabinet sheet draws 7SW1-7SW10 open, s7.c reads the switch columns without inversion and pharo_l2 declares no inversion mask, "
	"and the Test 03 run shows each held public 1 as a closure.")


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def provenance(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def base(identifier: str, label: str, kind: str, group: str, address: int, *refs: str, availability: str = "used") -> dict[str, Any]:
	namespace = group.replace(".input", "").replace(".output", "")
	values = [str(address)]
	if group == "pinmame.input.switch" and address > 0:
		values = list(dict.fromkeys([str(address), f"{address:02d}", f"{address:03d}"]))
	return {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "availability": availability,
		"aliases": [{"namespace": namespace, "value": value} for value in values], "provenance": provenance(*refs)}


def switch_id(address: int) -> str:
	return f"switch.{slug(SWITCH_LABELS[address])}" if address in SWITCH_LABELS else f"switch.unused-{address}"


def lamp_id(address: int) -> str:
	return f"lamp.{slug(LAMP_LABELS[address - 1])}" if address <= 64 else f"lamp.unused-{address}"


def solenoid_id(address: int) -> str:
	if address == 25:
		return "relay.game-on-flipper-relay"
	if address in SOLENOIDS:
		label, kind, *_ = SOLENOIDS[address]
		return f"{kind}.{slug(label)}"
	if 45 <= address <= 48:
		return f"virtual.{'right' if address <= 46 else 'left'}-flipper-{'power' if address % 2 else 'hold'}"
	return f"virtual.unused-solenoid-{address}"


def matrix_wiring(address: int, lamp: bool = False) -> dict[str, str]:
	col, row = divmod(address - 1, 8)
	if lamp:
		cw = ["BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY"]
		cp = [8, 9, 6, 7, 3, 5, 1, 2]
		rw = ["BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"]
		rp = [1, 2, 3, 4, 5, 6, 9, 8]
		dc, rc, dp, rpfx = "2J5", "2J7", "YEL", "RED"
	else:
		cw = ["BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY"]
		cp = [9, 8, 7, 6, 5, 3, 2, 1]
		rw = ["BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"]
		rp = [9, 8, 7, 6, 5, 4, 3, 1]
		dc, rc, dp, rpfx = "2J2", "2J3", "GRN", "WHT"
	return {"board": "Williams System 7 driver board", "drive_wire": f"{dp}-{cw[col]}", "drive_connection": f"{dc}-{cp[col]}",
		"return_wire": f"{rpfx}-{rw[row]}", "return_connection": f"{rc}-{rp[row]}"}


SWITCH_NOTES = {
	1: "Cabinet sheet 7SW1 PLUMB BOB TILT. Third closure tilts the ball in play (adjustable via Function 29).",
	2: "Cabinet sheet 7SW2 BALL ROLL TILT. First closure tilts the ball in play; gameplay run drops game-on 25 and energizes G.I. relays 3-5.",
	3: "Cabinet sheet 7SW3 CREDIT BUTTON. Starts a game when two balls rest on the ball ramp or shooter trough (at most one in shooter trough).",
	4: "Cabinet sheet 7SW4 RIGHT COIN CHUTE.",
	5: "Cabinet sheet 7SW5 CENTER COIN CHUTE.",
	6: "Cabinet sheet 7SW6 LEFT COIN CHUTE.",
	7: "Cabinet sheet 7SW7 SLAM TILT. Returns game to Game Over.",
	8: "Cabinet sheet 7SW8 HIGH SCORE RESET.",
	9: "Cabinet sheet 7SW9 LEFT MAGNET BUTTON (column 2 row 1, GRN-RED 7P1-20 / WHT-BRN 7P1-21). Holding energizes Left Magnet Relay 21 when left Magna-Save units are lit.",
	10: "Cabinet sheet 7SW10 RIGHT MAGNET BUTTON (column 2 row 2, GRN-RED 7P1-20 / WHT-RED 7P1-22). Holding energizes Right Magnet Relay 22 when right Magna-Save units are lit.",
	13: "Lower playfield left inside rollover (10,000; advances bonus and flashes Bull's-Eye Targets).",
	14: "Lower playfield right inside rollover (10,000; booklet prints `.10,000`, wiring sheet prints `10,000`).",
	15: "Lower playfield left `?` lane rollover (5,000 / Mystery when lit).",
	16: "Lower playfield right `?` lane rollover (5,000 / Mystery when lit).",
	17: "Upper left 3-bank bottom drop target (closed while down; reset by solenoid 9 together with 18-19 and upper center bank 21-23).",
	18: "Upper left 3-bank center drop target (closed while down; reset by solenoid 9).",
	19: "Upper left 3-bank top drop target (closed while down; reset by solenoid 9).",
	20: "Upper playfield slingshot scoring contact (10/110); PinMAME special-switch slot for solenoid 17 (factory special switch 8SW65).",
	21: "Upper center 3-bank left drop target (closed while down; reset by solenoid 10). Figure 5 cell 21 misprints `Center Target`; Figure 3 and sheet 26 print `Left Target`.",
	22: "Upper center 3-bank center drop target (closed while down; reset by solenoid 10).",
	23: "Upper center 3-bank right drop target (closed while down; reset by solenoid 10).",
	24: "Lower left slingshot scoring contact (10); PinMAME special-switch slot for solenoid 18 (factory special switch 8SW66).",
	25: "Lower center 3-bank bottom drop target (closed while down; reset by solenoid 11).",
	26: "Lower center 3-bank center drop target (closed while down; reset by solenoid 11).",
	27: "Lower center 3-bank top drop target (closed while down; reset by solenoid 11).",
	28: "Upper playfield Bull's-Eye standup target (5,000 / 15,000 when lit with 5X bonus multiplier).",
	29: "Lower right 3-bank top drop target (closed while down; reset by solenoid 12).",
	30: "Lower right 3-bank center drop target (closed while down; reset by solenoid 12).",
	31: "Lower right 3-bank bottom drop target (closed while down; reset by solenoid 12).",
	32: "Lower playfield Bull's-Eye standup target (5,000 / 15,000 when lit with 5X bonus multiplier).",
	33: "Upper playfield Slaves Tomb Shooter ball-presence switch (20,000; starts 5X Stop & Score; solenoid 6 ejects ball).",
	34: "Upper playfield eject hole ball-presence switch (7,000; solenoid 13 ejects ball; locks ball for Multi-Ball when lit).",
	35: "Lower playfield eject hole ball-presence switch (7,000; solenoid 14 ejects ball; locks ball for Multi-Ball when lit).",
	36: "Outhole ball-presence switch; closed when a drained ball rests in the outhole; solenoid 1 kicks the ball onto the ball ramp.",
	38: "Ball ramp left switch, closed by the second ball on the ramp. Photographs from below show a switch on the metal plate that closes the ramp's opening; its lever reaches the ball through a slot in the plate.",
	39: "Ball ramp right switch, closed by the first ball, which rests at the shooter end in front of the thrower. Photographs from below show a switch on the board beside the opening that a bent wire reaching into it works.",
	40: "Ballshooter trough rollover; closed while a served ball rests in the shooter lane (at most one ball allowed here at game start).",
	41: "Upper right captive ball rollover/switch (5,000 / 5,000 per lit PHARAOH letter; 3X/5X while flashing).",
	42: "Playfield tilt switch; third closure tilts (Switch Test rectangle example names it). Figure 3's leader for 42 ends on the apron over its hole.",
	43: "Lower left Hidden Tomb Shooter ball-presence switch (20,000; starts 3X Stop & Score; solenoid 7 relay fires shooter 8L30).",
	44: "Lower right slingshot scoring contact (10); PinMAME special-switch slot for solenoid 19 (factory special switch 8SW67). Sheet 26's location grid misprints cell 44 `NOT USED`, contradicting its own list, Figures 3/5, s7games.c and the gameplay run.",
}


def inputs() -> list[dict[str, Any]]:
	devices = []
	services = {
		-7: ("switch.advance", "Advance", "button", "cabinet (coin-door service switch 7SW75)",
			"Cabinet sheet 7SW75 ADVANCE on CPU connector 1J4-3 (GRN, 7P1-5). Steps diagnostic tests and adjustments with Auto-Up/Manual-Down."),
		-6: ("switch.auto-up-manual-down", "Auto-Up / Manual-Down", "other", "cabinet (coin-door service switch 7SW74)",
			"Cabinet sheet 7SW74, positions AUTO-UP and MANUAL-DOWN, on CPU connector 1J4-4 (BLU, 7P1-6). PinMAME reads 1 for Auto-Up."),
		-5: ("switch.cpu-diagnostic", "CPU Diagnostic", "button", "backbox CPU board",
			"CPU board DIAGNOSTIC pushbutton beside IC24; s7.c asserts CPU NMI while this input is 1."),
		-4: ("switch.sound-diagnostic", "Sound Diagnostic", "button", "backbox sound board",
			"Sound board SW1 (MOMENTARY SWITCH SPDT, BOM item 46); starts the booklet's Sound Board Self-Test through s67s_diag."),
	}
	for address, (identifier, label, switch_type, location, notes) in services.items():
		d = base(identifier, label, "switch", "pinmame.input.switch", address, CORE, MANUAL, DRAWINGS)
		d["normally_closed"] = False
		d.update(roles=[SERVICE_ROLES[address]], spatial=na("cabinet_or_service", CORE, DRAWINGS),
			physical={"location": location, "switch_type": switch_type, "notes": notes})
		if address in {-7, -6}:
			d["provenance"] = provenance(CORE, MANUAL, DRAWINGS, RUN)
		devices.append(d)
	enter = base("switch.master-command-enter", "Master Command Enter", "switch", "pinmame.input.switch", -3, CORE, DRAWINGS, availability="unused")
	enter["normally_closed"] = False
	enter.update(roles=["service"], spatial=na("cabinet_or_service", CORE, DRAWINGS), physical={"location": "backbox CPU board", "switch_type": "button", "notes": (
		"CPU board SW2 ENTER momentary pushbutton, drawn directly above SW1 DIAGNOSTIC START inside a boxed block labelled NOT USED on the CPU Board Assembly Drawing (PDF p. 7; BOM item 55). "
		"s7.c's s7_dips_r returns the CPU DIP nibbles only while this input is held; the instruction booklet performs all adjustments via Advance and Auto-Up/Manual-Down only.")})
	devices.append(enter)
	for address in range(1, 65):
		used = address in SWITCH_LABELS
		label = SWITCH_LABELS[address] if used else f"Not Used matrix switch {address}"
		d = base(switch_id(address), label, "switch", "pinmame.input.switch", address, MANUAL, DRAWINGS, CORE, RUN, availability="used" if used else "unused")
		d["wiring"] = matrix_wiring(address)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		if not used:
			d["spatial"] = na("unused", MANUAL, DRAWINGS)
			note = ("Figure 5 and sheet 26 print NOT USED; Test 03 still displays its number when held because the ROM scans up to switch 44, which does not prove fitment."
				if address in {11, 12, 37} else
				"Figure 5 and sheet 26 print NOT USED; columns 7 and 8 end at playfield pins 8J1-6 and 8J1-7 printed NC. Test 03 shows nothing for held 45-64.")
			d["physical"] = {"notes": note}
		else:
			cabinet = address in CABINET_SWITCHES
			d["normally_closed"] = False
			loc = "cabinet" if cabinet else ("upper playfield" if address in UPPER_SWITCHES else "lower playfield")
			d["physical"] = {"location": loc, "notes": (SWITCH_NOTES.get(address, "") + " " + POLARITY).strip()}
			if address in {1, 2, 7, 42}:
				d["physical"]["switch_type"] = "tilt"
			elif address in {3, 9, 10}:
				d["physical"]["switch_type"] = "button"
			if cabinet:
				d.update(roles=[CABINET_ROLES[address]], spatial=na("cabinet_or_service", MANUAL, DRAWINGS))
		devices.append(d)
	for address in range(81, 89):
		used = address in {82, 84}
		side = "right" if address == 82 else "left"
		label = f"{side.title()} Flipper Button" if used else f"Unused flipper-column position {address}"
		d = base(f"switch.{side}-flipper-button" if used else f"virtual.flipper-column-{address}", label, "virtual", "pinmame.input.switch", address,
			CORE, SOURCE, *([RUN, DRAWINGS] if used else []), availability="used" if used else "unused")
		d.update(spatial=na("virtual", CORE), physical={"notes": (
			f"PinMAME's cabinet {side} flipper button. The physical button is dual-contact cabinet switch {'7SW72' if address == 82 else '7SW73'} wired through relay Z1 to both the lower and upper "
			f"{side} flipper coils, not into the switch matrix. pharo_l2 declares FLIP_SWNO(0,0), so PinMAME copies it into no matrix switch (confirmed by Test 03) and fabricates outputs "
			f"{'45/46' if address == 82 else '47/48'} while game-on 25 is set."
			if used else "Generic flipper-column bit unused by pharo_l2 (FLIP_SWNO(0,0)).")})
		devices.append(d)
	for address in [1, 2]:
		d = base(f"dip.sound-dip-{address}", f"Sound Dip {address}", "dip_switch", "pinmame.input.dip", address, CORE, DRAWINGS)
		d.update(spatial=na("dip_switch", CORE, DRAWINGS), physical={"location": "backbox sound board", "switch_type": "dip", "notes": (
			f"Position {address} of sound board DS1 (2-position DIP switch, BOM item 47). PinMAME's s67s_cmd_w folds both bits into the sound command; "
			"default is Sound Dip 1 = 0, Sound Dip 2 = 1. The retained sheets list jumpers only, not a Pharaoh-specific DS1 setting.")})
		devices.append(d)
	for address in range(9, 25):
		bank, position, desig, bank_name = ("F", address - 8, "DS2", "MASTER COMMAND FUNCTION") if address <= 16 else ("D", address - 16, "DS1", "MASTER COMMAND DATA")
		label = f"Master Command {bank}{position}"
		d = base(f"dip.{slug(label)}", label, "dip_switch", "pinmame.input.dip", address, CORE, DRAWINGS, availability="unused")
		d.update(spatial=na("dip_switch", CORE, DRAWINGS), physical={"location": "backbox CPU board", "switch_type": "dip", "notes": (
			f"Position {position} of CPU board {desig} ({bank_name}, 8-position DIP switch, BOM item 24), drawn inside a boxed block labelled NOT USED on the CPU Board Assembly Drawing (PDF p. 7). "
			"s7.c's s7_dips_r returns the inverted F (9-16) and D (17-24) nibbles only while SW2 ENTER (-3) is held; the instruction booklet never uses CPU DIP switches.")})
		devices.append(d)
	return devices


BACKBOX_LAMP_NOTES = {
	1: "Insert board 9P1-8 (RED-BRN, diode 9D1): 9B1 is drawn as two bulbs in parallel, labelled SHOOT AGAIN.",
	2: "Insert board 9P1-9 (RED-BLK, diode 9D2), bulb 9B2 BALL \"IN PLAY\".",
	3: "Insert board 9P1-10 (RED-ORN, diode 9D3), bulb 9B3 TILT.",
	4: "Insert board 9P1-11 (RED-YEL, diode 9D4), bulb 9B4 GAME OVER.",
	5: "Insert board 9P1-12 (RED-GRN, diode 9D5), bulb 9B5 MATCH.",
	6: "Insert board 9P1-13 (RED-BLU, diode 9D6), bulb 9B6 HIGH SCORE.",
	7: "Insert board 9P1-14 (RED-VIO, diode 9D7), bulb 9B7 BONUS BALL TIMER.",
	36: "Insert board 9P1-6 / 9P1-11 (diode 9D36), bulb 9B36 \"P\" (backbox PHARAOH letter).",
	37: "Insert board 9P1-6 / 9P1-12 (diode 9D37), bulb 9B37 \"H\" (backbox PHARAOH letter).",
	38: "Insert board 9P1-6 / 9P1-13 (diode 9D38), bulb 9B38 \"A\" (backbox PHARAOH letter).",
	39: "Insert board 9P1-6 / 9P1-14 (diode 9D39), bulb 9B39 \"R\" (backbox PHARAOH letter).",
	40: "Insert board 9P1-6 / 9P1-15 (diode 9D40), bulb 9B40 \"A\" (backbox PHARAOH letter).",
	41: "Insert board 9P1-7 / 9P1-8 (diode 9D41), bulb 9B41 \"O\" (backbox PHARAOH letter).",
	42: "Insert board 9P1-7 / 9P1-9 (diode 9D42), bulb 9B42 \"H\" (backbox PHARAOH letter).",
}


def outputs() -> list[dict[str, Any]]:
	devices = []
	for address in range(1, 97):
		used = address <= 64
		label = LAMP_LABELS[address - 1] if used else f"Not Used lamp {address}"
		d = base(lamp_id(address), label, "lamp", "pinmame.output.lamp", address, *((MANUAL, DRAWINGS, CORE, RUN) if used else (SOURCE, CORE)), availability="used" if used else "unused")
		if not used:
			d["spatial"] = na("unused", SOURCE, CORE)
			d["physical"] = {"notes": "Auxiliary lamp columns beyond the 8x8 matrix: pharo_l2 leaves the extra lamp-column count at 0, so PinMAME publishes nothing here."}
			devices.append(d)
			continue
		d["wiring"] = matrix_wiring(address, True)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		if address in BACKBOX_LAMPS:
			d.update(roles=["cabinet.backglass"], spatial=na("cabinet_or_service", MANUAL, DRAWINGS))
			d["physical"] = {"location": "backbox insert board", "quantity": 2 if address == 1 else 1, "notes": (
				"Playfield lamp sheet marks this cell BACKBOX and refers to the insert board sheet. " + BACKBOX_LAMP_NOTES[address])}
		else:
			loc = "upper playfield" if address in UPPER_LAMPS else "lower playfield"
			extra = ""
			if address == 20:
				extra = " Figure 1 col 3 row 4 misprints `Lower Center 3-Bank`, duplicating lamp 19; the lamp wiring sheet's bulb list prints `Lower Right 3-Bank`."
			elif address == 35:
				extra = " Figure 1 col 5 row 3 prints `Lower Eject Hold Arrow`; the lamp wiring sheet's bulb list prints `Lower Eject Hole Arrow`."
			elif address == 14:
				extra = " VR Room v2.0.3 script line 3884 mistakenly binds `l14a` to lamp 11 instead of 14 (table defect)."
			elif address == 43:
				extra = (" The sheet's location grid prints UPPER for 43, but its own connection list carries column 6 to the lower playfield on 8P5-8 and no other playfield lamp of that column "
					"is there; two printed boards show the insert, `extra ball`, on the lower board's left lane beside the Hidden Tomb shot.")
			elif address == 45:
				extra = " Two sockets in parallel stand in the two holes of the captive ball's oval: an underside photograph shows both wires of the left socket running to the right socket, which carries the matrix wires and the diode."
			elif address == 44:
				extra = " A photographed underside shows the socket with red and yellow matrix wires in the single hole inside the tomb's loop."
			d["physical"] = {"location": loc, "notes": (
				f"Playfield lamp sheet marks this cell {'UPPER' if address in UPPER_LAMPS | {43} else 'LOWER'} and its TYPICAL inset draws one bulb and diode per cell; "
				f"how many sockets each insert carries is not drawn.{extra}").strip()}
			if address == 45:
				d["physical"]["quantity"] = 2
		devices.append(d)
	for address in [*range(1, 26), *range(45, 49), *range(51, 61)]:
		if address in SOLENOIDS:
			label, kind, wire, connection, transistor, part = SOLENOIDS[address]
			d = base(solenoid_id(address), label, kind, "pinmame.output.solenoid", address, MANUAL, DRAWINGS, SOURCE, RUN)
			d["wiring"] = {"board": "Williams System 7 driver board", "drive_wire": wire, "drive_connection": connection, "driver_transistor": transistor}
			if address in GI_ROLES:
				d.update(kind="gi", roles=[GI_ROLES[address]])
			notes = f"Table 4 wiring and part number as printed; Test 02 pulses public {address} at step {address:02d}."
			loc = "backbox insert board" if address == 3 else ("cabinet" if address in {15, 16} else "playfield")
			d["physical"] = {"part_number": part, "location": loc}
			if address in CABINET_OR_BACKBOX_SOLENOIDS:
				d.update(roles=[SOLENOID_ROLES[address]], spatial=na("cabinet_or_service", MANUAL, DRAWINGS))
			if address == 1:
				notes += " Outhole kicker (8L1): kicks drained ball from outhole switch 36 onto ball ramp (38-39). Gameplay run fires it on switch 36 closure."
			elif address == 2:
				notes += " Ball ramp thrower (8L2): serves ball from ball ramp right switch 39 into ballshooter trough 40. Start fires it."
			elif address == 3:
				notes += " Insert board relay 9L3 (diode 9D67, 9P2-1/2; insert board prints GRY-VIO where Table 4 and solenoid sheet print GRY-ORN). Opens normally-closed contact in 6.3 VAC backbox G.I. bus when energized (extinguishes backbox G.I.); gameplay run energizes it on Slaves Tomb and Tilt."
			elif address == 4:
				notes += " Upper playfield G.I. relay 8L4 (with 8R7 100 ohm 3W, diode 8D132). Energizing extinguishes upper playfield G.I., which the lamp sheet feeds with the yellow and yellow-white wires of 8P8-5 and 8P8-2; gameplay run energizes it on Slaves Tomb and Tilt and flashes it on Upper Eject Hole."
			elif address == 5:
				notes += " Lower playfield G.I. relay 8L5 (with 8R8 100 ohm 3W, diode 8D133). Energizing extinguishes lower playfield G.I., which the lamp sheet feeds with the violet and white wires of 8P8-1 and 8P8-4; gameplay run flashes it on Lower Eject Hole and energizes it on Tilt."
			elif address == 6:
				notes += " Upper playfield Slaves Tomb Ball Shooter (8L6); gameplay run fires it on switch 33 closure."
			elif address == 7:
				notes += " Relay 8L7 (Table 4 prints `5580-0961 3-00` with a space) switching ground to Hidden Tomb Ball Shooter coil 8L30 (SG-23-550-DC, fused by 8F3 8A, diode 8D158); gameplay run fires it on switch 43 closure."
			elif address in {9, 10, 11, 12}:
				banks = {9: "upper left (17-19)", 10: "upper center (21-23)", 11: "lower center (25-27)", 12: "lower right (29-31)"}
				notes += f" Resets {banks[address]} 3-bank drop targets; Start pulses 9-12 and completing the bank(s) fires it in the gameplay run."
				if address == 11:
					notes += " Solenoid wiring sheet labels 8L11 `LOWER LEFT DROP TARGET 3-BANK RESET`; Table 4, Figure 2 and the gameplay run confirm Lower Center (25-27)."
				elif address == 12:
					notes += " Solenoid wiring sheet labels 8L12 `LOWER CENTER DROP TARGET 3-BANK RESET`; Table 4, Figure 2 and the gameplay run confirm Lower Right (29-31)."
			elif address == 13:
				notes += " Upper eject hole kicker (8L13); gameplay run fires it on switch 34 closure."
			elif address == 14:
				notes += " Lower eject hole kicker (8L14); gameplay run fires it on switch 35 closure. Cabinet sheet also shows a 2P9-4 BRN-BLU wire to 7P1-3 printed NC."
			elif address == 15:
				notes += " Cabinet sheet 7L15 BELL (diode 7D15, series contact shunted by 7C1 0.1 uF)."
			elif address == 16:
				notes += " Cabinet sheet 7L16 COIN LOCKOUT (diode 7D10); energized in Game Over and play so coins are accepted, de-energizes at maximum credits."
				d["physical"]["quantity"] = 1
			elif address in SPECIAL_SWITCHES:
				sw_wire, sw_pins, contact = SPECIAL_WIRING[address]
				notes += (f" Special solenoid: direct-drive special switch {contact} is wired {sw_wire} {sw_pins} per Table 4 note 2 (solenoid sheet draws 2P13 pins permuted). "
					f"In PinMAME scoring switch {SPECIAL_SWITCHES[address]} supplies this slot; gameplay run fires {address} on switch {SPECIAL_SWITCHES[address]} closure.")
			elif address in {21, 22}:
				side = "Left" if address == 21 else "Right"
				coil_id, fuse_id, res_id, btn = ("8L28", "8F2", "8R9", 9) if address == 21 else ("8L29", "8F1", "8R10", 10)
				notes += (f" Relay {'8L21' if address == 21 else '8L22'} (with {res_id} 100 ohm 3W) switching ground to {side} Magnet {coil_id} (part 20-9297, fused by {fuse_id} 8A). "
					f"No special switch is wired (8P3-28/29 NC). Gameplay run energizes {address} when magnet button {btn} is held with Magna-Save units earned.")
			d["physical"]["notes"] = notes
		elif address == 25:
			d = base(solenoid_id(address), "Game On / Flipper Relay", "relay", "pinmame.output.solenoid", address, CORE, MANUAL, DRAWINGS, RUN)
			d.update(roles=["cabinet.flipper-enable-relay"], spatial=na("cabinet_or_service", CORE, MANUAL), physical={"location": "driver board in backbox", "notes": (
				"S7_GAMEONSOL: PinMAME publishes the PIA game-on line at 25. Drives driver board flipper relay Z1 (2P12-1 ORN-VIO, 2P12-2 ORN-GRY) and enables special solenoids. "
				"Test 02 step 25 de-energizes it and Ball Roll Tilt drops it. Power board K1 special relay has all coil pins printed N.C.")})
		elif 45 <= address <= 48:
			side = "right" if address <= 46 else "left"
			winding = "power" if address % 2 else "hold"
			d = base(solenoid_id(address), f"Synthetic {side} flipper {winding} state", "virtual", "pinmame.output.solenoid", address, CORE, SOURCE, RUN)
			d.update(spatial=na("virtual", CORE), physical={"notes": (
				f"Fabricated by PinMAME from button {82 if side == 'right' else 84} while game-on 25 is set; pair {'45/46' if side == 'right' else '47/48'} asserts together and models no winding or EOS. "
				f"Physically Pharaoh has TWO {side} flippers (lower and upper, both SFL-19-400/30-750-DC: {'8L25/8L27' if side == 'right' else '8L24/8L26'}), switched by dual-contact cabinet button "
				f"{'7SW72' if side == 'right' else '7SW73'} through relay Z1; the CPU does not drive them.")})
		else:
			unfitted_driver = address in {8, 20}
			special_unfitted = address in {23, 24}
			unfitted = unfitted_driver or special_unfitted
			d = base(solenoid_id(address), f"Unfitted solenoid slot {address}" if unfitted else f"Unavailable solenoid {address}", "virtual", "pinmame.output.solenoid",
				address, *((SOURCE, CORE, MANUAL, DRAWINGS, RUN) if unfitted else (SOURCE, CORE)), availability="unused")
			d["spatial"] = na("virtual", *((CORE, MANUAL, DRAWINGS) if unfitted else (SOURCE, CORE)))
			if unfitted_driver:
				note = f"Table 4 prints Not Used ({'8P3-8 N/C, Q29 unused' if address == 8 else 'Q8 unused, omitted from solenoid sheet'}); Test 02 sweeps 01-24 and pulses {address}, which explains the published state while no load is fitted."
			elif special_unfitted:
				note = f"setSSSol publishes special slots 23 and 24, but Table 4 omits them and the System 7 driver board carries only six special-solenoid drivers (Q2, Q4, Q6, Q8, Q10, Q12 on 2J12, solenoids 17-22); Test 02 sweeps 01-24 and pulses {address}, which explains the published state while no driver or load is fitted."
			else:
				note = "Custom solenoids 51-60 require a game callback; pharo_l2 declares none, so PinMAME publishes nothing here."
			d["physical"] = {"notes": note}
		devices.append(d)
	return devices


def mechanisms() -> list[dict[str, Any]]:
	s, c = switch_id, solenoid_id
	refs = (MANUAL, DRAWINGS, SOURCE, CORE, RUN, SCRIPT)
	specs = [
		("ball-ramp-and-outhole", "Outhole, 2-ball ramp and thrower", "kicker", [c(1), c(2)], [s(n) for n in (36, 38, 39, 40)],
			"Two play balls (plus one captive ball on switch 41) rest on ball ramp switches 38 (left) and 39 (right, at the thrower) or at most one in ballshooter trough 40; "
			"a game starts only then. Start fires ball ramp thrower 2 to serve the ball at 39 into shooter trough 40. A drained ball closes outhole 36 and ball release 1 kicks it onto the ball ramp.", refs),
		("upper-left-drop-target-bank", "Upper Left 3-bank drop targets", "drop_target_bank", [c(9)], [s(n) for n in (17, 18, 19)],
			"Three upper-left drop targets (17 bottom, 18 center, 19 top), closed while down. Reset coil 9 raises the bank. In gameplay, completing both upper 3-banks (17-19 and 21-23) resets both together (9 and 10).", refs),
		("upper-center-drop-target-bank", "Upper Center 3-bank drop targets", "drop_target_bank", [c(10)], [s(n) for n in (21, 22, 23)],
			"Three upper-center drop targets (21 left, 22 center, 23 right), closed while down. Reset coil 10 raises the bank together with upper left bank 9 when both upper banks are completed.", refs),
		("lower-center-drop-target-bank", "Lower Center 3-bank drop targets", "drop_target_bank", [c(11)], [s(n) for n in (25, 26, 27)],
			"Three lower-center drop targets (25 bottom, 26 center, 27 top), closed while down. Reset coil 11 raises the bank on completion, advances left Magna-Save units and contributes to lighting Hidden Tomb Collect Bonus.", refs),
		("lower-right-drop-target-bank", "Lower Right 3-bank drop targets", "drop_target_bank", [c(12)], [s(n) for n in (29, 30, 31)],
			"Three lower-right drop targets (29 top, 30 center, 31 bottom), closed while down. Reset coil 12 raises the bank on completion and advances right Magna-Save units.", refs),
		("slaves-tomb-shooter", "Slaves Tomb Shooter", "kicker", [c(6)], [s(33)],
			"Upper playfield kickout/shooter (switch 33, coil 6). Starts 5X Stop & Score countdown, energizes backbox and upper playfield G.I. relays 3 and 4, and shoots the ball back onto the playfield.", refs),
		("hidden-tomb-shooter", "Hidden Tomb Shooter", "kicker", [c(7)], [s(43)],
			"Lower-left playfield vertical/tomb shooter (switch 43, relay 7 switching ground to coil 8L30 SG-23-550-DC through 8F3 8A). Starts 3X Stop & Score countdown, resets lower banks 11-12 and launches the ball to the upper playfield.", refs),
		("upper-eject-hole", "Upper Eject Hole", "kicker", [c(13)], [s(34)],
			"Upper playfield kick-out hole (switch 34, kicker 13). Locks ball for 2-ball Multi-Ball when lock lamp is lit, stops Stop & Score countdown, and flashes upper playfield G.I. relay 4 before ejecting.", refs),
		("lower-eject-hole", "Lower Eject Hole", "kicker", [c(14)], [s(35)],
			"Lower playfield kick-out hole (switch 35, kicker 14). Locks ball for 2-ball Multi-Ball when lock lamp is lit, stops Stop & Score countdown, and flashes lower playfield G.I. relay 5 before ejecting.", refs),
		("left-magna-save", "Left Magna-Save", "other", [c(21)], [s(9)],
			"Left lower-playfield electromagnet (8L28, part 20-9297, fused by 8F2 8A) switched to ground by Left Magnet Relay 21 (8L21). Holding cabinet Left Magnet Button 9 energizes relay 21 while left Magna-Save timing units remain.", refs),
		("right-magna-save", "Right Magna-Save", "other", [c(22)], [s(10)],
			"Right lower-playfield electromagnet (8L29, part 20-9297, fused by 8F1 8A) switched to ground by Right Magnet Relay 22 (8L22). Holding cabinet Right Magnet Button 10 energizes relay 22 while right Magna-Save timing units remain.", refs),
		("captive-ball", "Captive Ball", "other", [], [s(41)],
			"One captive ball trapped under the upper-right plastic (Drawing Set Power Turn-On item 4); striking it closes switch 41 to score 5,000 per lit PHARAOH letter (3X/5X while flashing).", refs),
	]
	for address, sensor in SPECIAL_SWITCHES.items():
		label = SOLENOIDS[address][0]
		specs.append((slug(label), label, "kicker", [c(address)], [s(sensor)],
			f"{label}: physically fired directly by dedicated special switch {SPECIAL_WIRING[address][2]} while game-on 25 enables the special-solenoid circuit; "
			f"matrix switch {sensor} is the separate scoring contact. In PinMAME, s7.c's special-switch loop derives slot {address} from scoring switch {sensor}.", (MANUAL, DRAWINGS, SOURCE, CORE, RUN)))
	for side, button, pair in [("right", 82, (45, 46)), ("left", 84, (47, 48))]:
		specs.append((f"{side}-flippers", f"{side.title()} flippers (lower and upper)", "other", [c(n) for n in pair], [f"switch.{side}-flipper-button"],
			f"Two {side} flippers (lower and upper, both SFL-19-400/30-750-DC with EOS contacts) switched by dual-contact cabinet button {'7SW72' if side == 'right' else '7SW73'} through relay Z1 while game-on 25 holds it. "
			f"A consumer drives button {button}; PinMAME fabricates {pair[0]}/{pair[1]} together and copies neither into the switch matrix (FLIP_SWNO(0,0)).", (MANUAL, DRAWINGS, SOURCE, CORE, RUN)))
	return [{"id": f"mech.{key}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*refs_)}
		for key, label, kind, actuators, sensors, behavior, refs_ in specs]


def excerpt(name: str) -> dict[str, Any]:
	script = name in {"script-bindings.md", "spatial-method.md", "identity.md"}
	return {"id": f"excerpt.{slug(name.removesuffix('.md'))}", "locator": LOCATORS[name], "path": f"evidence/excerpts/{MACHINE_ID}/{name}", "sha256": EXCERPTS[name],
		"method": "manual", "transcribed_by": "curator; source text and data files read directly" if script else "curator; native page images read visually",
		"reviewed": name not in UNREVIEWED}


def document(identifier: str, names: list[str]) -> dict[str, Any]:
	filename, digest, size, pages, stamp, revision, kind = DOCUMENTS[identifier]
	return {"id": identifier, "kind": "manual", "uri": f"https://www.ipdb.org/files/1778/{filename}", "sha256": digest, "revision": revision, "source_id": "ipdb:1778",
		"original_filename": filename, "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": MANUAL_RIGHTS, "attribution": MANUAL_ATTRIBUTION,
		"locator": (f"Williams {kind} for game 504 from IPDB machine https://www.ipdb.org/machine.cgi?id=1778, downloaded from {WAYBACK.format(stamp=stamp, name=filename)} because IPDB "
			f"is Cloudflare-gated; retained unchanged at external:pinmame-manuals/{(MANUAL_DIRECTORY / filename).as_posix()}; {pages} PDF pages, {size} bytes, rendered pages read visually."),
		"excerpts": [excerpt(n) for n in names]}


def sources(root: Path) -> list[dict[str, Any]]:
	common = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors", "revision": REVISION, "acquired_at": REVISION_COMMITTED}
	table = spatial.GAME.table
	records = [
		document(MANUAL, ["lamp-matrix.md", "switch-matrix.md", "solenoid-connections.md", "game-operation.md", "diagnostics.md"]),
		document(DRAWINGS, ["lamp-wiring.md", "insert-board.md", "cabinet-and-power.md", "board-switches.md", "switch-matrix.md", "solenoid-connections.md", "game-operation.md"]),
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1778", "sha256": IPDB_PAGE[1], "source_id": "ipdb:1778", "acquired_at": ACQUIRED,
			"locator": (f"IPDB machine 1778 page as captured by the Wayback Machine (archived 2025-12-04), retained at external:pinmame-manuals/{(MANUAL_DIRECTORY / IPDB_PAGE[0]).as_posix()}, "
				f"{IPDB_PAGE[2]} bytes: Pharaoh, Williams, May 1981, model 504, System 7, 2,500 units."),
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database; capture by the Internet Archive's Wayback Machine", "excerpts": [excerpt("identity.md")]},
		{"id": OPDB, "kind": "human_review", "uri": "https://mp-data.sfo3.cdn.digitaloceanspaces.com/latest-opdb.json", "sha256": OPDB_SHA, "acquired_at": "2026-08-14T17:53:43Z",
			"locator": "Retained external:pinmame-review-artifacts/opdb-import/latest-opdb.json; group G41vn and machine G41vn-MD1jB, Pharaoh, Williams, IPDB 1778, manufactureDate 1981-05-01.",
			"license": "NOASSERTION", "attribution": "Open Pinball Database contributors", "excerpts": [excerpt("identity.md")]},
		{"id": SOURCE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7games.c", "sha256": SOURCE_FILES["src/wpc/s7games.c"],
			"locator": "INITGAMEFULL(pharo,s7_dispS7,0,0,16571, 20,24,44,0,0,0), S7_ROMSTART8088 pharo_l2 and pharo_l2b, CORE_GAMEDEF/CORE_CLONEDEF; s7_dispS7.", **common},
		{"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7.c", "sha256": SOURCE_FILES["src/wpc/s7.c"],
			"locator": "s7_vblank, setSSSol, switch-column read, s7_dips_r, MACHINE_DRIVER_START(s7); core.c core_updateSw, core.h FLIP_SWNO, s7.h S7_COMPORTS and S7_GAMEONSOL, wmssnd.c s67s_cmd_w and s67s_diag.", **common},
	]
	for filename in ["src/wpc/core.c", "src/wpc/core.h", "src/wpc/s7.h", "src/wpc/wmssnd.c"]:
		records.append({"id": "pinmame.dependency." + slug(filename), "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/{filename}",
			"sha256": SOURCE_FILES[filename], "revision": REVISION, "acquired_at": REVISION_COMMITTED, "locator": "Source read-path, flipper and sound dependency cited by pinmame.system-7-current. LICENSE SHA-256 " + SOURCE_FILES["LICENSE"],
			"license": "BSD-3-Clause" if filename.endswith("s7.h") else "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"rights": "Pinned repository LICENSE distinguishes explicitly marked BSD files from inherited old-MAME files; no blanket BSD assertion for unmarked core/sound dependencies."})
	vr_name, vr_digest = SCRIPT_FILES[SCRIPT]
	records += [
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/{quote(vr_name, safe='/')}", "revision": SCRIPT_REVISION, "sha256": vr_digest,
			"acquired_at": SCRIPT_REVISION_COMMITTED,
			"locator": (f"{vr_name} in the pinned known-working script corpus, 4700 lines, UnclePaulie Hybrid v2.0.3 (originally by 32assassin); cGameName pharo_l2, S7.VBS. "
				"Runtime authority for solenoid callbacks 1-7, 9-15, 21-22, switch handlers, drop-target banks, tombs, eject holes, trough and magnets."),
			"license": "NOASSERTION", "attribution": "UnclePaulie, 32assassin and earlier authors credited in the script", "known_working": True,
			"excerpts": [excerpt("script-bindings.md")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{(table.folder / table.filename).as_posix()}", "original_filename": table.filename, "sha256": table.sha256,
			"acquired_at": TABLE_ACQUIRED,
			"locator": (f"Community table by UnclePaulie (originally by 32assassin; embedded info: September 2022, v2.0; VR Room v2.0.3) from the operator's read-only table collection, {table.size} bytes. "
				f"vpxtool git:v0.33.3 extraction {table.extraction.as_posix()}: {table.file_count} files, {table.byte_count} bytes, manifest SHA-256 "
				f"{table.manifest_sha256} (tools/build_external_evidence_manifest.py). Bounds left 0, top 0, right 952, bottom 1974. Its pictures of the lower and upper playfield are the frames of the "
				"photo register; photographed bare boards confirm them."),
			"license": "NOASSERTION", "attribution": "UnclePaulie, 32assassin; redistribution rights not granted", "rights": "NOASSERTION", "excerpts": [excerpt("spatial-method.md")]},
		{"id": EMBEDDED, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{(table.extraction / 'script.vbs').as_posix()}", "original_filename": "script.vbs", "sha256": table.script_sha256,
			"acquired_at": EXTRACTED,
			"locator": "The retained VR Room v2.0.3 table's embedded script (matches vpx-standalone-scripts .original LF-normalized). Names the switch, coil and lamp objects that the register checks.",
			"license": "NOASSERTION", "attribution": "UnclePaulie and 32assassin", "known_working": True, "excerpts": [excerpt("script-bindings.md"), excerpt("spatial-method.md")]},
		{"id": PINSIDE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/williams-pharaoh-dare-you-enter-to-tomb-of-the-mighty-pharaoh", "sha256": spatial.FOLDERS["threads"][2], "acquired_at": PHOTOS_ACQUIRED,
			"locator": (f"Owners' photographs of bare boards, drilled blanks, wired undersides and playfields with and without their plastics from Pinside forum posts and advertisements, retained at "
				f"external:pinmame-manuals/{spatial.FOLDERS['threads'][1].as_posix()}, manifest SHA-256 {spatial.FOLDERS['threads'][2]}. sources.json in the folder gives every picture's address and "
				"digest. The photo register names the pictures it measures."),
			"license": "NOASSERTION", "attribution": "Pinside members; each post id is in its file name", "rights": "NOASSERTION; retained for local research, not redistributed",
			"excerpts": [excerpt("spatial-method.md")]},
	]
	runtime = load_json(root / RUNTIME)
	records.append({"id": RUN, "kind": "runtime_scenario", "uri": "repo:" + RUNTIME.as_posix(), "sha256": sha(root / RUNTIME), "revision": REVISION,
		"locator": ("Compact evidence derived by tools/pharaoh_runtime_evidence.py from four retained pharo_l2 runs (init, Test 02, Test 03, gameplay) on the 46e1a01a LibPinMAME build; "
			"raw traces under external:pinmame-review-artifacts/" + HARNESS.as_posix() + ", pinned by manifest SHA-256 " + HARNESS_MANIFEST_SHA + ". Every cited display frame is pinned in "
			+ READINGS.as_posix() + ". " + runtime["recreation_notes"][0]["text"]),
		"acquired_at": "2026-12-22T16:48:08Z", "license": "NOASSERTION", "attribution": "pinmame-game-defs curator; acquired_at is final raw trace persistence time"})
	return records


def build(root: Path = ROOT) -> dict[str, Any]:
	displays = []
	layouts = [("player-1", "Player 1 score", 2, 1, 7), ("player-2", "Player 2 score", 3, 9, 7), ("player-3", "Player 3 score", 0, 21, 7), ("player-4", "Player 4 score", 1, 29, 7),
		("ball-tens", "Ball in Play / Match tens", 4, 0, 1), ("ball-units", "Ball in Play / Match units", 5, 8, 1),
		("credit-tens", "Credits tens", 6, 20, 1), ("credit-units", "Credits units", 7, 28, 1)]
	for key, label, index, start, width in layouts:
		displays.append({"id": f"display.{key}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width,
			"physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", DRAWINGS, SOURCE), "provenance": provenance(SOURCE, DRAWINGS, MANUAL, RUN)})
	relationships = [{"id": f"relationship.special-{sensor}-{address}", "kind": "direct", "source": switch_id(sensor), "destination": solenoid_id(address),
		"provenance": provenance(CORE, SOURCE, MANUAL, RUN)} for address, sensor in SPECIAL_SWITCHES.items()]
	for address in range(45, 49):
		relationships.append({"id": f"relationship.game-on-gates-{slug(solenoid_id(address).split('.', 1)[1])}", "kind": "relay_gated",
			"source": solenoid_id(25), "destination": solenoid_id(address), "provenance": provenance(CORE, SOURCE, DRAWINGS)})
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Pharaoh", "manufacturer": "Williams", "year": 1981, "model_number": "504", "kind": "physical_pinball", "ipdb_id": 1778, "opdb_id": "G41vn-MD1jB"},
		"controller": {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True},
		"drivers": [
			{"id": GAME, "description": "Pharaoh (L-2)", "manufacturer": "Williams", "year": "1981", "flags": 0, "physical_compatibility": "identical",
				"variant_notes": "Factory L-2 production ROM set for Williams game 504; all nine ROM members (4 CPU, 1 sound, 4 speech) match pinned s7games.c SHA-1 values."},
			{"id": "pharo_l2b", "description": "Pharaoh (L-2 Tomb Sound Fix MOD)", "manufacturer": "Williams", "year": "2019", "flags": 0, "physical_compatibility": "identical",
				"variant_notes": "Community speech-ROM patch (2019) replacing only speech7.532 with speech7f.532 (SHA-1 fb7d9613eead268af43f4c8066e9f4e5d60cf49f); all four CPU ROMs, sound12.716, the other three speech ROMs, and the s7_mS7S/INITGAMEFULL hardware binding are identical to pharo_l2."},
		],
		"inputs": inputs(), "outputs": outputs(), "displays": displays, "mechanisms": mechanisms(), "relationships": relationships,
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {
			"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
			"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "observed"}},
		"conflicts": [], "sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}}
	return spatial.apply(definition, root)


KNOWLEDGE_TEXT = """# Pharaoh (Williams, 1981)

Coverage is **partial**: only the placement of switch 38 is not confirmed. Addresses, names, wiring, polarity, displays and mechanisms come
from the instruction booklet (`16P-504-103`), the instruction and drawing set (`16P-504-101`), the
pinned PinMAME source, four retained runs of the `pharo_l2` ROM and the pinned VR Room v2.0.3
script. Placements are measured on playfield pictures that photographed bare boards confirm, or on
photographs fitted to them, and each except switch 38 is confirmed on another picture.

## Identity

Williams game 504, IPDB 1778, OPDB `G41vn-MD1jB`, System 7, two-level playfield. IPDB gives May
1981 and 2,500 units (confirmed); OPDB `manufactureDate` is `1981-05-01`. The instruction booklet
is `16P-504-103` (June 1981) and the instruction and drawing set is `16P-504-101` (June 1981).

Two PinMAME drivers belong to this physical machine:

- `pharo_l2` (1981, Williams): factory L-2 ROM set (4 CPU ROMs, `sound12.716`, and 4 speech ROMs
  `speech4.532`-`speech7.532`). Its 9 members in the authorized ROM archive match pinned `s7games.c`.
- `pharo_l2b` (2019, Williams, clone of `pharo_l2`): Tomb Sound Fix MOD. Replaces only
  `speech7.532` with `speech7f.532`; all CPU, sound, and remaining speech ROMs and hardware bindings
  are identical (`physical_compatibility: "identical"`).

## Controller and address dispositions

System 7 (`0x10000`), `s7_dispS7`, `INITGAMEFULL(pharo,s7_dispS7,0,0,16571, 20,24,44,0,0,0)`.
Switches and lamps number `(column - 1) * 8 + row`.

- Service inputs: -7 Advance (`7SW75`) and -6 Auto-Up / Manual-Down (`7SW74`) on CPU `1J4`; -5 CPU
  `SW1` DIAGNOSTIC START pushbutton (NMI); -4 sound board `SW1`. -3 Master Command Enter (`SW2`
  ENTER) is drawn on the CPU Board Assembly Drawing inside a boxed block labelled `NOT USED` and is
  recorded `unused`.
- Matrix switches: 1-10 are cabinet switches (`7SW1`-`7SW8` plus `7SW9` Left Magnet Button and
  `7SW10` Right Magnet Button); 13-36, 38-44 are playfield switches (11 upper, 20 lower); 11-12, 37
  and 45-64 are printed NOT USED, and columns 7-8 end at `8J1-6`/`8J1-7` printed NC.
- Flipper buttons: `pharo_l2` declares `FLIP_SWNO(0,0)`, so PinMAME copies cabinet flipper buttons
  82 (right) and 84 (left) into no matrix switch (confirmed by Test 03) and fabricates 45/46 and
  47/48 while game-on 25 is set. 81, 83 and 85-88 are unused.
- DIP 1-2 are sound board `DS1` (2-position); DIP 9-24 are CPU board `DS2` (Master Command Function)
  and `DS1` (Master Command Data), drawn inside the `NOT USED` block on the CPU Board Assembly
  Drawing and recorded `unused`.
- Every matrix contact is normally open: the switch wiring sheet's TYPICAL cell is an open contact
  with a diode, the cabinet sheet draws `7SW1`-`7SW10` open, `s7.c` reads uninverted with no mask,
  and Test 03 shows each held public 1.
- Lamps 1-64 are all fitted. 1-7 and 36-42 (14 lamps) are backbox insert-board lamps (`9B1`-`9B7`,
  `9B36`-`9B42`; `9B1` Shoot Again has two bulbs in parallel). 8-35 and 43-64 (50 lamps) are
  playfield lamps (18 upper, 32 lower). 65-96 are unused auxiliary columns.
- Solenoids 1-7, 9-19 and 21-22 are fitted as Table 4 prints them. 8, 20, 23 and 24 have no load
  (Test 02 sweeps 01-24). 25 is game-on (flipper relay `Z1` and special enable). 45-48 are synthetic
  flipper states. 51-60 are unavailable.
- General Illumination: Power board `K1` special relay has all coil pins printed N.C., so Pharaoh
  switches its three G.I. zones via dedicated relays: Solenoid 3 (`9L3`, backbox), Solenoid 4
  (`8L4`, upper playfield), and Solenoid 5 (`8L5`, lower playfield). `9L3`'s normally-closed contact
  is drawn on the insert board sheet; `8L4` and `8L5` have no contact drawn in the retained sheets,
  and the VR Room script (`UGI`/`PGI`) and gameplay run show that energizing 3, 4 or 5 turns that
  G.I. zone **off**.
- Coin-door `7SW76` Memory Protect Interlock (`1J4-1`) has no PinMAME input.

Four seven-digit player displays map to controller indices 2, 3, 0 and 1, and credits / ball-in-play
to 6/7 and 4/5.

## Ball path and mechanisms

Two play balls plus one captive ball under the upper-right plastic (switch 41). A game starts only
with both play balls on ball ramp switches 38 and 39 (or at most one in ballshooter trough 40).
Start asserts game-on 25, pulses all four 3-bank drop target resets 9-12, and fires ball ramp
thrower 2 to serve the ball from 39 into shooter trough 40. A drain closes outhole 36 and ball
release 1 kicks the ball onto the ball ramp.

Four 3-bank drop target assemblies: Upper Left (17-19, reset 9), Upper Center (21-23, reset 10),
Lower Center (25-27, reset 11), and Lower Right (29-31, reset 12). In the gameplay run, completing
both upper 3-banks resets both together (9 and 10); each lower bank resets on its own completion
(11 and 12) and earns Magna-Save units for its side.

Two Magna-Save electromagnets (`8L28` left, `8L29` right, part `20-9297`, fused by `8F2`/`8F1` 8A)
are switched to ground by relays 21 (`8L21`) and 22 (`8L22`) when cabinet buttons 9 or 10 are held
with Magna-Save units lit.

Two tomb shooters and two eject holes: Slaves Tomb (33, shooter 6) on the upper playfield starts 5X
Stop & Score and energizes G.I. relays 3 and 4; Hidden Tomb (43, relay 7 switching `8L30`
`SG-23-550-DC` via `8F3` 8A) on the lower left starts 3X Stop & Score and resets lower banks 11-12;
Upper Eject Hole (34, kicker 13) flashes upper G.I. relay 4 and Lower Eject Hole (35, kicker 14)
flashes lower G.I. relay 5. Either eject hole locks a ball for 2-ball Multi-Ball when the lock lamp
is lit.

Three slingshots are special solenoids: Upper Kicker (17, switch 20, special `8SW65`), Left Kicker
(18, switch 24, special `8SW66`), and Right Kicker (19, switch 44, special `8SW67`).

Four flippers (lower and upper on each side, all `SFL-19-400/30-750-DC` with EOS contacts) are
switched by dual-contact cabinet buttons `7SW72` (right) and `7SW73` (left) through relay `Z1`.

## Sources that disagree, and what the record follows

None of these is a conflict: each is a misprint, wiring-sheet label difference, or script defect.

- The Playfield Lamp Wiring Diagram (`16P-504-101` p. 24) prints its `Bulb No.` list in row-major
  order (across Figure 1's rows), while its own location grid, the insert board, and PinMAME use
  column-major `(col - 1) * 8 + row`.
- Figure 1 col 3 row 4 (lamp 20) misprints `Lower Center 3-Bank` (duplicating lamp 19); the lamp
  wiring sheet's bulb list prints `Lower Right 3-Bank`. Figure 1 col 5 row 3 (lamp 35) prints
  `Lower Eject Hold Arrow`; the bulb list prints `Lower Eject Hole Arrow`.
- Figure 5 cell 21 misprints `Upper Center 3-Bank Center Target`; Figure 3 and sheet 26 print
  `Left Target`. Sheet 26's location grid misprints cell 44 `NOT USED`, contradicting its own list,
  Figures 3/5, `s7games.c` (`ss19 = 44`), and the gameplay run.
- Playfield Solenoid Wiring (`16P-504-101` p. 25) labels `8L11` `LOWER LEFT` and `8L12` `LOWER
  CENTER`, whereas Table 4, Figure 2 and the gameplay run confirm `11` Lower Center and `12` Lower
  Right. It also draws `2P13` pins for special switches 17-19 permuted relative to Table 4 Note 2.
- Insert Board Wiring (`16P-504-101` p. 19) prints `9P2-2` (Sol. 3) as `GRY-VIO`; Table 4 and
  Solenoid Wiring print `GRY-ORN`.
- The lamp sheet's location grid prints `UPPER` for lamp 43, but its connection list carries column 6
  to the lower playfield on `8P5-8`, and the insert is on the lower board's left lane.
- VR Room v2.0.3 script line 3884 binds `l14a` to lamp 11 instead of 14 and omits lamps 44 and 45
  from `Lampz.MassAssign` (table defects).

## Runtime evidence

Four runs of the authorized `pharo_l2` ROM on the `46e1a01a` LibPinMAME build, each in a fresh
state directory: initialization from empty CMOS (stopping in Diagnostic Mode `04` / `00` / `2504 2`),
Test 02 (Solenoid Test stepping 01-25), Test 03 (Switch Test showing 01-44 and blank for 45-64 plus
`FLIP_SWNO(0,0)` on 84/82), and a scripted gameplay run exercising start, all three special kickers,
all four 3-bank resets, both Magna-Save relays, both tomb shooters, both eject holes, all three G.I.
relays, outhole release and ball roll tilt. Compact evidence lives in
`evidence/runtime/system-7/pharaoh-1981.json` and pinned display frames in
`tools/seeds/williams/pharaoh-1981-display-readings.json`.

## Placements

The retained VR Room table draws both boards on its own bounds, and photographs of bare boards confirm
those pictures. A photo register fits owners' photographs and the booklet's Figures 2 and 3 to them:
drilled blanks, stripped boards, wired undersides, and machines with and without their plastics. Every
placement except one is confirmed on a second picture; `reports/spatial/williams/pharaoh-1981.md` lists
the figures.

- **Switch 38 is the open point.** It is the left of the two ball ramp switches and is worked by the second
  ball. Two photographs from below show its lever, but outside their controls and 0.0295 apart, so it
  stays `observed` at the table's coordinate. A photograph of the ramp from below, or from above without
  the apron, that also shows controls around it would settle it.
- The front of the lower board is bare wood under the apron. The outhole, the shooter end of the ball ramp,
  the shooter lane's slot, the tilt's hole and three other parts at the edges lie outside the controls of the
  photographs; two different boards agree on each, and the report gives the figures.
- An insert lamp is placed at the insert's opening in the board; its bulb stands in a socket below it. Lamp
  45 has two sockets, one at each end of the oval inside the captive ball's lane.
- Solenoids 4 and 5 are relays. Their placements are the general illumination bulbs that they switch: ten
  sockets on the lower board, and four sockets and three brackets on the upper one. Neither the booklet nor
  the drawing set gives a count, and some bulbs on the right side of the upper board are not placed.
- Relay 7 and relays 21 and 22 are placed at the shooter slot and the magnets that they switch.
  Figure 2's leaders for them end elsewhere, perhaps at the relays themselves.
"""


def verify_files(root: Path = ROOT) -> None:
	spatial.read_seeds(root)
	for name, digest in EXCERPTS.items():
		path = root / "evidence/excerpts" / MACHINE_ID / name
		if not path.is_file() or sha(path) != digest:
			raise RuntimeError(f"excerpt absent or changed: {path}")
	for relative, digest in [(RUNTIME, RUNTIME_SHA), (READINGS, READINGS_SHA)]:
		if not (root / relative).is_file() or sha(root / relative) != digest:
			raise RuntimeError(f"runtime evidence absent or changed: {relative}")
	for run in load_json(root / RUNTIME)["runtime"]["raw_runs"]:
		path = root / run["scenario_path"]
		if not path.is_file() or sha(path) != run["scenario_sha256"]:
			raise RuntimeError(f"scenario absent or changed: {path}")


def expected_artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	verify_files(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: KNOWLEDGE_TEXT.encode("utf-8"),
		REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def guard_destination(root: Path) -> None:
	tail = DEFINITION.relative_to("machines/partial")
	for directory in ["author-ready", "stubs"]:
		path = root / "machines" / directory / tail
		if path.exists():
			raise RuntimeError(f"refusing stale or author-ready destination: {path}")
	path = root / DEFINITION
	if path.exists():
		try:
			status = load_json(path)["coverage"]["status"]
		except (ValueError, KeyError, TypeError) as exc:
			raise RuntimeError(f"curator drift: invalid destination {DEFINITION}") from exc
		if status == "author_ready":
			raise RuntimeError("refusing to overwrite an existing author-ready artifact")


def regenerate(root: Path = ROOT) -> None:
	guard_destination(root)
	verify_external(root)
	for relative, content in expected_artifacts(root).items():
		path = root / relative
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(content)


def check(root: Path = ROOT) -> None:
	guard_destination(root)
	for relative, content in expected_artifacts(root).items():
		path = root / relative
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"curator drift: {relative}")


def configured_root(variable: str) -> Path | None:
	value = os.environ.get(variable)
	if value is None:
		return None
	path = Path(value)
	if not value.strip() or not path.is_dir():
		raise RuntimeError(f"configured evidence root unavailable: {variable}={value!r}")
	return path


def manifest_targets() -> list[tuple[str, Path, str]]:
	"""(root variable, directory under that root, pinned manifest SHA-256) for each retained directory."""
	table, reads = spatial.GAME.table, spatial.read_seeds(ROOT)[1]["retained_artifacts"]
	return [("PINMAME_VPX_SOURCES_ROOT", table.extraction, table.manifest_sha256),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", HARNESS, HARNESS_MANIFEST_SHA),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", Path(reads["directory"]), reads["manifest_sha256"]), *spatial.FOLDERS.values()]


def write_manifests() -> None:
	"""Write the canonical manifest of every retained directory; refuse a result that differs from the pin."""
	for variable, relative, pinned in manifest_targets():
		root = configured_root(variable)
		if root is None:
			raise RuntimeError(f"{variable} must be set to write its manifest")
		digest = hashlib.sha256(manifests.canonical_bytes(manifests.build_manifest(root / relative, GAME)) + b"\n").hexdigest()
		if digest != pinned:
			raise RuntimeError(f"the manifest of {relative} would be {digest}, not the pinned {pinned}; nothing was written")
		write_manifest(root / relative, GAME)


def verify_external(root: Path = ROOT) -> None:
	verify_files(root)
	manuals = configured_root("PINMAME_MANUALS_ROOT")
	if manuals is not None:
		directory = manuals / MANUAL_DIRECTORY
		for filename, digest, size, *_ in [*DOCUMENTS.values(), IPDB_PAGE]:
			path = directory / filename
			if not path.is_file() or path.stat().st_size != size or sha(path) != digest:
				raise RuntimeError(f"retained document absent or changed: {path}")
	review = configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if review is not None:
		try:
			digest = check_manifest(review / HARNESS, GAME)
		except ValueError as exc:
			raise RuntimeError(f"raw harness directory manifest absent or changed: {exc}") from exc
		if digest != HARNESS_MANIFEST_SHA:
			raise RuntimeError("raw harness directory manifest absent or changed")
		runtime_evidence.check(review, root)
		nvram = review / HARNESS / "init-state/nvram/pharo_l2.nv"
		if not nvram.is_file() or sha(nvram) != NVRAM_SHA:
			raise RuntimeError("initialization NVRAM absent or changed")
		snapshot = review / "opdb-import/latest-opdb.json"
		if not snapshot.is_file() or sha(snapshot) != OPDB_SHA:
			raise RuntimeError("retained OPDB snapshot absent or changed")
	checkout = configured_root("PINMAME_SOURCE_ROOT")
	if checkout is not None:
		for name, digest in SOURCE_FILES.items():
			path = checkout / name
			if not path.is_file() or sha(path) != digest:
				raise RuntimeError(f"pinned source absent or changed: {path}")
	scripts = configured_root("PINMAME_VPX_SCRIPTS_ROOT")
	if scripts is not None:
		for name, digest in SCRIPT_FILES.values():
			path = scripts / name
			if not path.is_file() or sha(path) != digest:
				raise RuntimeError(f"pinned script absent or changed: {path}")
	roms = configured_root("PINMAME_ROM_LIBRARY_ROOT")
	if roms is not None:
		archive = roms / f"{GAME}.zip"
		if not archive.is_file() or sha(archive) != ROM_SHA:
			raise RuntimeError("authorized ROM archive absent or changed")
		with ZipFile(archive) as z:
			members = {m.filename: (m.file_size, hashlib.sha1(z.read(m)).hexdigest()) for m in z.infolist()}
		if members != ROM_MEMBERS:
			raise RuntimeError("ROM members differ from the pinned s7games.c declarations")
	spatial.verify_external(root, configured_root)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--write-manifests", action="store_true", help="rewrite the manifests of the retained evidence and require the pinned digests")
	args = parser.parse_args()
	if args.check:
		check()
		verify_external()
		print("Pharaoh definition, seed, knowledge, excerpts, runtime evidence and spatial audit match.")
	elif args.write_manifests:
		write_manifests()
		print("Pharaoh evidence manifests rewritten and match their pins.")
	else:
		regenerate()
		print("Regenerated Pharaoh artifacts.")


if __name__ == "__main__":
	main()

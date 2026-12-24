"""Deterministic Laser Cue (Williams, 1984) curation.

Authority: the instruction manual (16-520-103) for physical construction and wiring, with two sibling
System 7 manuals for board drawings it lacks; the pinned PinMAME source for transport; the retained
lsrcu_l2 harness runs for observed ROM behavior; the known-working scripts for runtime bindings.
Placements come from the photo register over the 3.0.2 table's playfield picture, because the manual
has no location drawing; the build refuses to finish while any of them is not validated.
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

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes, check_manifest, write_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
import laser_cue_runtime_evidence as runtime_evidence  # noqa: E402
import laser_cue_spatial as spatial  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.laser-cue.1984"
GAME = "lsrcu_l2"
BASE = runtime_evidence.BASE
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SCRIPT_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
LIBRARY_SHA = runtime_evidence.LIBRARY_SHA
ROM_SHA = runtime_evidence.ROM_SHA
ROM_MEMBERS = {
	"ic14.716": (2048, "46e95f4016907c21c69472e6ef4a68a9adc3be77"),
	"ic17.532": (4096, "fb0b7f247673dae0744d4188e1a03749a2237165"),
	"ic20.716": (2048, "bcf017b01236f755cee419e398bbd8955ae3576a"),
	"ic26.716": (2048, "5ea454c852303e12cc606c2c1e403b72e0a99f25"),
	"sound12.716": (2048, "5dcdaee437a69c6027c24310f0cd2cae4e89fa05"),
}
NVRAM_SHA = runtime_evidence.INIT_NVRAM_SHA
HARNESS = runtime_evidence.HARNESS
HARNESS_MANIFEST_SHA = runtime_evidence.HARNESS_MANIFEST_SHA
PINSIDE_PHOTOS = Path("laser-cue-1984/pinside-photos")
PINSIDE_PHOTOS_SHA = "9fe027fdb8df408b6698c9364ec50369d4daecd83a360995e747fc9b5e00625f"
IPDB_PHOTOS = Path("laser-cue-1984/ipdb-photos")
IPDB_PHOTOS_SHA = "de7465fe3f21436f82ec0db0971c5668166cb273ba8190f8c49393f38bbe12b2"
OWNER_TOPIC = Path("laser-cue-1984/pinside-laser-cue-project-topic.html")
OWNER_TOPIC_SHA = "7444b3a93b2f05c13b627cb54804adf72b61992f0eb5276fb17385bea3531e42"
FLYER = "flyer.laser-cue"
FLYER_FILE = (IPDB_PHOTOS / "1414f2.jpg", "6ac522f5e2411dbc94428dcaa6849399d52f9b762554bd407ea0e1c6049811b3", "2026-12-23T14:21:58Z")
OPDB_SHA = "690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93"
DEFINITION = Path("machines/author-ready/williams/laser-cue-1984.json")
SEED = Path("tools/seeds/williams/laser-cue-1984.json")
KNOWLEDGE = Path("knowledge/williams/laser-cue-1984.md")
REPORT = Path("reports/spatial/williams/laser-cue-1984.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = runtime_evidence.OUTPUT
RUNTIME_SHA = "972602b6131ea8c3dc1b433787cfd16b87f7e69fc4129380429e5609caef09d7"
READINGS = runtime_evidence.READINGS
READINGS_SHA = "bf8c502a98375e5107bb0bf7e5fb5d7e23250bed657a2622f124b732073e3e53"
MANUAL_DIRECTORY = Path("by-machine") / MACHINE_ID
REVISION_COMMITTED = "2026-10-25T20:16:49Z"
SCRIPT_REVISION_COMMITTED = "2026-07-07T06:37:05Z"
PHOTOS_ACQUIRED = "2026-12-23T14:31:22Z"
BOARDS_ACQUIRED = "2026-12-24T17:13:13Z"
TABLE_ACQUIRED = "2026-12-23T14:16:00Z"
MANUAL_RIGHTS = "NOASSERTION; retained for local research; original copyright retained; full document not redistributed"
MANUAL_ATTRIBUTION = "Williams Electronics, Inc.; scan hosted by the Internet Pinball Database"

MANUAL = "manual.laser-cue"
BOARDS = "manual.firepower-ii"
COILS = "manual.barracora-booklet"
IPDB = "ipdb.laser-cue"
OPDB = "opdb.laser-cue"
PHOTOS = spatial.PHOTOS
OWNER_BOARDS = spatial.BOARDS
OWNER = "owner-report.laser-cue-gi"
SOURCE = "pinmame.laser-cue"
CORE = "pinmame.system-7-current"
ROM = "rom.laser-cue-l2"
SCRIPT = "vpx.laser-cue-vr-room-2-0-0"
TABLE = spatial.TABLE
EMBEDDED = spatial.EMBEDDED
RUN = "runtime.laser-cue"

WAYBACK_NOTE = "Downloaded from the Wayback Machine capture {} because IPDB is Cloudflare-gated."
DOCUMENTS = {
	MANUAL: {"filename": "Williams_1984_Laser_Cue_Manual.pdf", "sha256": "252bd98baebe537a1b3f75b906155748590052c419320a375de30a0201a8cc72", "size": 1033316, "pages": 12,
		"ipdb": 1414, "revision": "16-520-103", "acquired_at": "2026-12-23T14:20:02Z", "directory": MANUAL_DIRECTORY,
		"title": "Williams Laser Cue Instruction Manual, March 16, 1984", "note": WAYBACK_NOTE.format("20250218215922")},
	BOARDS: {"filename": "Williams_1983_Firepower_II_Operators_Handbook.pdf", "sha256": "c601834cd57c8cf01423355304d487f3143d92ef1374187344d264eab7e6e6d8", "size": 6507312, "pages": 56,
		"ipdb": 857, "revision": "16-521-101 July 1983", "acquired_at": "2026-10-29T23:57:07Z", "directory": Path("by-machine/williams.firepower-ii.1983"),
		"title": "Williams Firepower II manual (System 7 game 521)", "note": "Used only for the power supply board relay and the sound board switches, which the Laser Cue manual does not draw."},
	COILS: {"filename": "Williams_1981_Barracora_Operators_Handbook.pdf", "sha256": "ef8950deb1916fc1cb516fd3b8eae53fd6a7b776d805c610160981c3bba3d7fa", "size": 846126, "pages": 15,
		"ipdb": 177, "revision": "16P-510-103", "acquired_at": "2026-10-31T06:54:31Z", "directory": Path("by-machine/williams.barracora.1981"),
		"title": "Williams Barracora instruction booklet (System 7 game 510)", "note": "Used only for the names of the shared drop-target coil parts and the driver-board pin of solenoid 19."},
}
IPDB_PAGE = ("ipdb-1414.html", "f33de25451d485acd4b936d7cdf5c6d2517558df9f2a70e66e75739e68b3979b", 25552, "2026-12-23T14:19:52Z")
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
	SCRIPT: ("Laser Cue (Williams 1984) w VR Room 2.0.0.vbs", "e83efb8aa658aaf067c09640e1e1b15c0da238278bda2344b2dde269af0f8c6f"),
}
EXCERPTS = {
	"barracora-solenoid-rows.md": "455be23d3c694e2f93c77b6fab998e1c8952d7c90a0d4d725df9014104359f15",
	"boards-and-controls.md": "33ca0d74dd067b982cbadca098e5fc6ed4a8e926481a9d88fdc4ace76a7e8576",
	"bookkeeping-and-adjustments.md": "a46f17d37e609a401a3fc4dd509330153111f871ecbf298b7bb8058f2d7051fe",
	"diagnostics.md": "675f08a4ad5ac4e146aabcc88d80bb385f467fadf8080de0489973b4fa395756",
	"flyer.md": "d1a5d30fcc15890f00c774e2e833f4174d4d9f8005b25ff1d61a987bd387461c",
	"game-operation.md": "bfb399f8d695d6f2ac85624f630312b53919792e3eaa4f15271f86742859bfbe",
	"identity.md": "3a0ffa03e5f5412961100e36e529a59f724e290aacf929f004e60102d31f4882",
	"lamp-matrix.md": "5a20022fa82dc1a4ca6ac0a00f971a8813db24c4ae6487c208b6032cc8926aea",
	"owner-report-gi.md": "685e1fdc93cc0dfd55deed09ce1ac329d287efdc0197656d29a1525290ddade0",
	"owner-photographs.md": "a1b2b7921f42473590dc6974793a4e07461803987b1b3e45c6d71d66d0b7bf78",
	"photographs.md": "231760601cb6d150677bd39173f9cbc26476beb793a34bb305cd61f96bd7e19a",
	"rom-solenoid-routines.md": "db987bcf72251dfb8b7ee37cb3f6e546cdec915388d234b792540efb55940612",
	"script-bindings.md": "2056000117de4b791817c5f202cbcf6be9c0fcbd525a2e5d75c5021bb71eb205",
	"shared-boards.md": "c4de20d6e0ba9ab495ced77af33b6b39aec4ad9217d6a7aab4977374fa5456a5",
	"solenoid-table.md": "674576dd05b052113fe23c547f9792601ce26056201a160994356975243adb95",
	"spatial-method.md": spatial.EXCERPT_SHA,
	"switch-matrix.md": "13cfe02b37d5a965dc8423721e3d3d5b6e00547523b025dbbf4fb27a536b9ecc",
}
LOCATORS = {
	"barracora-solenoid-rows.md": "PDF page 11 / printed 11, Table 4 Solenoid Connections: rows 02-06, 09, 10, 18 and 19",
	"boards-and-controls.md": "PDF page 2: ROM Summary, circuit-board requirements and Control Locations",
	"bookkeeping-and-adjustments.md": "PDF pages 4, 6 and 7: Bookkeeping Table and Game-Adjustment Table with notes",
	"diagnostics.md": "PDF pages 8-9: Display, Sound, Lamp, Solenoid and Switch tests, CPU and sound board self-tests",
	"flyer.md": "Back page: every rules paragraph",
	"game-operation.md": "PDF pages 3-4: Game Operation, Power Turn-On and Game Setup",
	"identity.md": "IPDB 1414 capture fields, OPDB snapshot entries GRvJV and GRvJV-MJ4bR, pinned s7games.c lsrcu_l2/lsrcu_l3 blocks, manual cover",
	"lamp-matrix.md": "PDF page 11, Lamp-Matrix Table: all 64 cells and column/row headers",
	"owner-report-gi.md": "Posts 9, 10 and 19-21",
	"owner-photographs.md": "Every retained picture of both folders, and posts 1-7 of the topic laser-cue-need-wiring-help",
	"photographs.md": "IPDB images 3, 15 and 16; gallery photographs 12, 16, 17, 18, 20 and 21",
	"rom-solenoid-routines.md": "Solenoid calls at $D8D0, $D8DA, $E417, $E469, $E4AB, $E4AD, $E4B7, $E58B, $E5AF; handlers $F442 and $EB23",
	"script-bindings.md": "Retained 3.0.2 embedded script and pinned 2.0.0 corpus script: solenoid callbacks, switch handlers, lamp mapping",
	"shared-boards.md": "PDF page 35 / printed 33, Power Wiring Diagram relay K1; PDF page 36 / printed 34, sound board DS1 and SOUND BOARD JUMPERS",
	"solenoid-table.md": "PDF page 10, Solenoid Table: every row, column and note",
	"spatial-method.md": "Retained 3.0.2 table identity, extraction and bounds, the photo register, the part that marks each device, and the not-applicable devices",
	"switch-matrix.md": "PDF page 11, Switch-Matrix Table: all 64 cells and column/row headers",
}
UNREVIEWED = {"identity.md", "owner-report-gi.md", "script-bindings.md", "spatial-method.md"}

SWITCH_LABELS = {
	1: "Plumb-Bob Tilt", 2: "Ball-Roll Tilt", 3: "Credit Button", 4: "Coin Switch 4 (audited as right chute)",
	5: "Coin Switch 5 (audited as center chute)", 6: "Coin Switch 6 (audited as left chute)", 7: "Slam Tilt", 8: "High-Score Reset",
	9: "Outhole", 10: "Flipper Return Rollover", 11: "Left Special Rollover", 12: "Right Special Rollover",
	15: "Right 50-Point Switch", 16: "Upper-Right 50-Point Switch",
	17: "Upper-Left Jet Bumper", 18: "Upper-Right Jet Bumper", 19: "Lower Jet Bumper",
	20: "B-A-L-L Target B", 21: "B-A-L-L Target A", 22: "B-A-L-L Target First L", 23: "B-A-L-L Target Second L",
	24: "Spinner", 25: "C-U-E Target C", 26: "C-U-E Target U", 27: "C-U-E Target E",
	28: "P-O-O-L Rollover P", 29: "P-O-O-L Rollover First O", 30: "P-O-O-L Rollover Second O", 31: "P-O-O-L Rollover L",
	32: "Playfield Tilt",
	33: "Ball Target 1 (Drop Target 1)", 34: "Ball Target 2 (Drop Target 2)", 35: "Ball Target 3 (Drop Target 3)",
	36: "Ball Target 4 (Drop Target 4)", 37: "Ball Target 5 (Drop Target 5)",
	38: "Ball Target 6", 39: "Ball Target 7", 40: "Ball Target 8",
	41: "Left Kicker", 42: "Lower-Right 10-Point Switch", 43: "Lane Change",
}
CABINET_SWITCHES = set(range(1, 9))
DROP_TARGETS = range(33, 38)

LAMP_LABELS = [
	"Game Over", "Match", "Tilt", "High Score to Date", "Ball in Play", "Shoot Again (Backbox)", "Left Special", "Right Special",
	"Bonus Multiplier X2", "Bonus Multiplier X3", "Bonus Multiplier X4", "Bonus Multiplier X5", "Bonus Multiplier X7", "Bonus Multiplier X10", "Bonus Multiplier X15", "Bonus Multiplier X20",
	"1st Rack", "2nd Rack", "3rd Rack", "B-A-L-L B", "B-A-L-L A", "B-A-L-L First L", "B-A-L-L Second L", "Spinner",
	"C-U-E C", "C-U-E U", "C-U-E E", "P-O-O-L P", "P-O-O-L First O", "P-O-O-L Second O", "P-O-O-L L", "Get Extra Ball",
	"Ball 1", "Ball 2", "Ball 3", "Ball 4", "Ball 5", "Ball 6", "Ball 7", "Ball 8",
	"Ball 9", "Ball 10", "Ball 11", "Ball 12", "Ball 13", "Ball 14", "Ball 15", "Shoot Again (Playfield)",
	"6 Ball 10K", "6 Ball 20K", "6 Ball 30K", "6 Ball 50K", "7 Ball 10K", "7 Ball 20K", "7 Ball 30K", "7 Ball 50K",
	"Triangle 10K", "Triangle 20K", "Triangle 30K", "Triangle 50K", "8 Ball 20K", "8 Ball 40K", "8 Ball 60K", "8 Ball 100K",
]
BACKBOX_LAMPS = set(range(1, 7))

# label, kind, wire, connections, transistor, part number
SOLENOIDS = {
	1: ("Outhole", "coil", "GRY-BRN", "2P11-4, 8P3-1", "Q15", "SA-23-850-DC"),
	2: ("Drop Target 1 Reset", "coil", "GRY-RED", "2P11-5, 8P3-2", "Q17", "SA-5-24-750-DC"),
	3: ("Drop Target 2 Reset", "coil", "GRY-ORN", "2P11-7, 8P3-3", "Q19", "SA-5-24-750-DC"),
	4: ("Drop Target 3 Reset", "coil", "GRY-YEL", "2P11-8, 8P3-4", "Q21", "SA-5-24-750-DC"),
	5: ("Drop Target 4 Reset", "coil", "GRY-GRN", "2P11-9, 8P3-5", "Q23", "SA-5-24-750-DC"),
	6: ("Drop Target 5 Reset", "coil", "GRY-BLU", "2P11-3, 8P3-6", "Q25", "SA-5-24-750-DC"),
	7: ("Drop Target Bank Release", "coil", "GRY-VIO", "2P11-2, 8P3-7", "Q27", "SA-6-24-750-DC"),
	11: ("General Illumination Relay", "relay", "BRN-ORN", "2P9-1, 3P7-1", "Q35", "5580-09555"),
	14: ("Bell", "coil", "BRN-BLU", "2P9-4, 8P3-14", "Q41", "SM-29-1000-DC"),
	15: ("Credit Knocker", "coil", "BRN-VIO", "2P9-5, 7P1-17", "Q43", "SA-2-23-850-DC"),
	16: ("Coin Lockout Coil", "coil", "BRN-GRY", "2P9-6, 7P1-18, 7P2-4", "Q45", "904218-696"),
	17: ("Left Kicker", "coil", "BLU-BRN", "2P12-7, 8P3-17", "Q2", "SG1-23-850-DC"),
	18: ("Lower Jet Bumper", "coil", "BLU-RED", "2P12-4, 8P3-18", "Q4", "SG1-23-850-DC"),
	19: ("Upper-Right Jet Bumper", "coil", "BLU-ORN", "2P12-3, 8P3-19", "Q6", "SG1-23-850-DC"),
	20: ("Upper-Left Jet Bumper", "coil", "BLU-YEL", "2P12-6, 8P3-20", "Q8", "SG1-23-850-DC"),
}
SPECIAL_SWITCHES = {17: 41, 18: 19, 19: 18, 20: 17}
SPECIAL_WIRING = {
	17: "ORN-BRN, 2P13-5, 8P3-24",
	18: "ORN-RED, 2P13-3, 8P3-25",
	19: "ORN-BLK, 2P13-2, 8P3-26",
	20: "ORN-YEL, 2P13-4, 8P3-27",
}
SERVICE_ROLES = {-7: "service.advance", -6: "service.auto-manual", -5: "service.cpu-diagnostic", -4: "service.sound-diagnostic"}
CABINET_ROLES = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "service.high-score-reset"}
CABINET_COILS = {14: "cabinet.bell", 15: "cabinet.knocker", 16: "cabinet.coin-lockout"}
POLARITY = ("Normally open: the Switch Test text says the ball-in-play display is blank when all switches are open, s7.c reads the switch columns without inversion, "
	"lsrcu_l2 declares no inversion mask, and the Test 03 run reports each held public 1 as a closure.")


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


SEQUENCE = "Out of sequence it scores 100 and the ROM raises it again."
SWITCH_NOTES = {
	1: "The first two closures pulse solenoid 8 and the third tilts the ball (adjustment 29, default 03).",
	2: "The first closure tilts the ball.",
	3: "Starts a game or adds a player.",
	4: "Printed `LEFT COIN` in the Switch-Matrix Table. The ROM counts a closure here in Bookkeeping function 03, `Coin, right chute`, so it uses the right chute's coin settings. Which physical chute the harness connects is not settled.",
	5: "Bookkeeping function 02, center chute. One closure adds ten credits after the first coin at factory pricing.",
	6: "Printed `RIGHT COIN` in the Switch-Matrix Table. The ROM counts a closure here in Bookkeeping function 01, `Coins, Left chute`, so it uses the left chute's coin settings. Which physical chute the harness connects is not settled.",
	7: "Ends the game and returns to game over.",
	8: "On the back of the coin door.",
	9: "Closed while the drained ball rests in the outhole. Solenoid 1 kicks it to the shooter lane.",
	10: "Inner of the two left lanes. Scores 1,000 and lights a P-O-O-L letter.",
	11: "Left outlane. Scores 10,000, or a special when lamp 7 is lit.",
	12: "Right outlane. Scores 10,000, or a special when lamp 8 is lit.",
	15: "Leaf switch behind the right-side rubber beside ball target 7. Scores 50.",
	16: "Leaf switch behind the upper right-side rubber. Scores 50.",
	17: "Scores 100. PinMAME fires solenoid 20 from it.",
	18: "Scores 100. PinMAME fires solenoid 19 from it. The Solenoid Table calls this bumper `Right Jet Bumper`.",
	19: "Scores 100. PinMAME fires solenoid 18 from it.",
	20: "Standup target, 1,000.", 21: "Standup target, 1,000.", 22: "Standup target, 1,000.", 23: "Standup target, 1,000.",
	24: "Scores 100 per closure, more when lamp 24 is lit.",
	25: "Standup target, 1,000.", 26: "Standup target, 1,000.", 27: "Standup target, 1,000.",
	28: "Top lane rollover, 1,000.", 29: "Top lane rollover, 1,000.", 30: "Top lane rollover, 1,000.", 31: "Top lane rollover, 1,000.",
	32: "A weighted leaf switch below the board near the player's front left corner, beside a sticker reading `TILT SWITCH`. The first two closures pulse solenoid 8 and the third tilts the ball, as for the plumb bob.",
	33: "Closed while the target is down. Hit in sequence, it scores 5,000 and makes ball 1, with ball 9 in the first rack. " + SEQUENCE,
	34: "Closed while the target is down. Hit in sequence, it scores 10,000 and makes ball 2, with ball 10 in the first rack. " + SEQUENCE,
	35: "Closed while the target is down. Hit in sequence, it scores 15,000 and makes ball 3, with ball 11 in the first rack. " + SEQUENCE,
	36: "Closed while the target is down. Hit in sequence, it scores 20,000 and makes ball 4, with ball 12 in the first rack. " + SEQUENCE,
	37: "Closed while the target is down. Hit in sequence, it scores 25,000 and makes ball 5, with ball 13 in the first rack. " + SEQUENCE,
	38: "Standup target. Hit in sequence, it scores 1,000 plus the lit 6 Ball value and makes ball 6, with ball 14 in the first rack.",
	39: "Standup target. Hit in sequence, it scores 1,000 plus the lit 7 Ball value and makes ball 7, with ball 15 in the first rack.",
	40: "Standup target at the left end of the top arch. Hit in sequence, it scores 1,000 plus the lit 8 Ball value and makes ball 8. It collects the extra ball when lamp 32 is lit.",
	41: "Left slingshot scoring contact, 50, placed on the kicker arm. PinMAME fires solenoid 17 from it. Photographs show leaf-switch holes on both sides of the one kicker arm; which leaf feeds this matrix switch and which the direct circuit of solenoid 17 is not documented.",
	42: "Leaf switch behind the lower right rubber. Scores 10.",
}
LEAF_SWITCHES = {15, 16, 41, 42}


def inputs() -> list[dict[str, Any]]:
	devices = []
	services = {
		-7: ("switch.advance", "Advance", "button", "back of the coin door", "Steps the bookkeeping functions, adjustments and diagnostic tests."),
		-6: ("switch.auto-up-manual-down", "Auto-Up / Manual-Down", "other", "back of the coin door", "PinMAME reads 1 for Auto-Up."),
		-5: ("switch.cpu-diagnostic", "CPU Diagnostic", "button", "left edge of the CPU board in the backbox", "Starts the CPU-board self-test; s7.c asserts the CPU NMI while this input is 1."),
		-4: ("switch.sound-diagnostic", "Sound Diagnostic", "button", "top edge of the sound board in the backbox", "Starts the sound-board self-test through s67s_diag."),
	}
	for address, (identifier, label, switch_type, location, notes) in services.items():
		d = base(identifier, label, "switch", "pinmame.input.switch", address, CORE, MANUAL, *([RUN] if address in {-7, -6} else []))
		d["normally_closed"] = False
		d.update(roles=[SERVICE_ROLES[address]], spatial=na("cabinet_or_service", CORE, MANUAL), physical={"location": location, "switch_type": switch_type, "notes": notes})
		devices.append(d)
	enter = base("virtual.master-command-enter", "Master Command Enter", "virtual", "pinmame.input.switch", -3, CORE, availability="optional")
	enter.update(roles=["service"], spatial=na("virtual", CORE), physical={"location": "emulator configuration only", "notes": (
		"s7.c's s7_dips_r returns the two Master Command banks, DIP 9-24, only while this input is held. The Laser Cue manual names no such button: every adjustment uses Advance and Auto-Up/Manual-Down.")})
	devices.append(enter)
	for address in range(1, 65):
		used = address in SWITCH_LABELS
		if address == 43:
			d = base(switch_id(address), SWITCH_LABELS[address], "virtual", "pinmame.input.switch", address, MANUAL, CORE, SOURCE, RUN)
			d["wiring"] = matrix_wiring(address)
			d["aliases"].append({"namespace": "manual.address", "value": str(address)})
			d.update(spatial=na("virtual", CORE, SOURCE), physical={"notes": (
				"Matrix copy of the right flipper button. The Switch-Matrix Table fits LANE CHANGE here and the apron is lettered `Lane Change - Right Flipper`. lsrcu_l2 declares FLIP_SWNO(0,43), "
				"so core_updateSw rewrites this address from button 82 on every update: drive 82, not 43. Each closure moves the lit P-O-O-L letters one lane to the right.")})
			devices.append(d)
			continue
		label = SWITCH_LABELS[address] if used else f"Not Used matrix switch {address}"
		d = base(switch_id(address), label, "switch", "pinmame.input.switch", address, MANUAL, CORE, RUN, availability="used" if used else "unused")
		d["wiring"] = matrix_wiring(address)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		if not used:
			d["spatial"] = na("unused", MANUAL)
			d["physical"] = {"notes": "The Switch-Matrix Table prints NOT USED. " + (
				"Test 03 still shows its number when held because the ROM scans up to switch 43; that does not prove a contact is fitted." if address < 43 else "Test 03 shows nothing for it.")}
		else:
			cabinet = address in CABINET_SWITCHES
			d["normally_closed"] = False
			d["physical"] = {"location": "cabinet" if cabinet else "playfield", "notes": f"{SWITCH_NOTES[address]} {POLARITY}"}
			if 33 <= address <= 40:
				d["provenance"]["source_refs"].append(FLYER)
			if address in {1, 2, 7, 32}:
				d["physical"]["switch_type"] = "tilt"
				if address == 32:
					d["provenance"]["source_refs"].append(OWNER_BOARDS)
			elif address in {3, 8}:
				d["physical"]["switch_type"] = "button"
			elif address in LEAF_SWITCHES:
				d["physical"]["switch_type"] = "leaf"
				d["provenance"]["source_refs"].append(PHOTOS)
			if cabinet:
				d.update(roles=[CABINET_ROLES[address]], spatial=na("cabinet_or_service", MANUAL))
		devices.append(d)
	for address in range(81, 89):
		used = address in {82, 84}
		side = "right" if address == 82 else "left"
		label = f"{side.title()} Flipper Button" if used else f"Unused flipper-column position {address}"
		d = base(f"switch.{side}-flipper-button" if used else f"virtual.flipper-column-{address}", label, "virtual", "pinmame.input.switch", address,
			CORE, SOURCE, *([RUN, MANUAL] if used else []), availability="used" if used else "unused")
		d.update(spatial=na("virtual", CORE), physical={"notes": (
			f"PinMAME's cabinet {side} flipper button. On the machine the button feeds the {side} flipper coils directly ({'ORN-VIO, 2P12-1, 7P1-7' if side == 'right' else 'ORN-GRY, 2P12-2, 7P1-9'}). "
			+ ("lsrcu_l2 declares FLIP_SWNO(0,43), so PinMAME also copies it into matrix switch 43, Lane Change. " if side == "right" else "FLIP_SWNO(0,43) copies it into no matrix switch. ")
			+ f"PinMAME fabricates outputs {'45/46' if side == 'right' else '47/48'} from it while game-on 25 is set."
			if used else "Generic flipper-column bit that lsrcu_l2 does not use (FLIP_SWNO(0,43)).")})
		devices.append(d)
	for address in (1, 2):
		d = base(f"dip.sound-dip-{address}", f"Sound Dip {address}", "dip_switch", "pinmame.input.dip", address, CORE, BOARDS)
		d.update(spatial=na("dip_switch", CORE, BOARDS), physical={"location": "backbox sound board", "switch_type": "dip", "notes": (
			f"Position {address} of sound-board switch DS1, a two-position DIP switch on the System 7 sound board drawing. PinMAME's s67s_cmd_w folds both bits into the sound command. "
			"The Laser Cue manual lists sound-board jumpers only and gives no DS1 setting.")})
		devices.append(d)
	for address in range(9, 25):
		bank = f"F{address - 8}" if address <= 16 else f"D{address - 16}"
		d = base(f"virtual.master-command-{bank.lower()}", f"Master Command {bank}", "virtual", "pinmame.input.dip", address, CORE, availability="optional")
		d.update(spatial=na("virtual", CORE), physical={"location": "emulator configuration only", "notes": (
			"s7.c's s7_dips_r returns this Master Command bit only while Enter (-3) is held. The Laser Cue manual names no CPU-board DIP switch and makes every adjustment through Advance and Auto-Up/Manual-Down.")})
		devices.append(d)
	return devices


def lamp_note(address: int) -> str:
	if address in {7, 8}:
		return "Both specials can light at x10 with adjustment 32 at its default; the gameplay run lit the left one at x10 and collected it with rollover 11." if address == 7 else "Lights the right outlane special. The gameplay run lit the left special only."
	if 9 <= address <= 16:
		return "Each P-O-O-L completion lights the next multiplier. Adjustment 31 sets how many carry over to the next ball; the default keeps up to X5."
	if 17 <= address <= 19:
		return "Printed `1ST RACK`, `2ND RACK` and `3RD RACK`; the insert itself reads 15. Lights when that rack of 15 balls is complete."
	if 20 <= address <= 23:
		return "Beside its B-A-L-L standup target. Completing P-O-O-L also spots one letter."
	if address == 24:
		return "Lit by completing B-A-L-L."
	if 25 <= address <= 27:
		return "In front of the C-U-E standup targets."
	if 28 <= address <= 31:
		return "Above its top lane. The right flipper button moves the lit letters."
	if address == 32:
		return "At the top arch, before ball target 8. Flashes once a rack is complete."
	if 33 <= address <= 47:
		return "Steady once the ball is made; the next ball in sequence flashes. In the first rack balls 1-7 flash together with 9-15."
	if 57 <= address <= 60:
		return "Printed `TRI`. Value scored by completing C-U-E, which then advances to the next value."
	if address == 48:
		return "Comes on after an extra ball is awarded, at the latest when it is served, and flashes with backbox lamp 6 during its countdown."
	return f"Value lamp for ball target {6 if address <= 52 else 7 if address <= 56 else 8}."


SOLENOID_NOTES = {
	1: "Kicks the drained ball from the outhole to the shooter lane.",
	7: ("Drops all five targets at once. Barracora's table names the same coil part `Drop Target Bank Release`, and the retained script's SolDTBank calls DTDrop for 33-37. The ROM pulses 7 before 2-6 at game start, and before raising only the targets still needed at each new ball or awarded ball; "
		"a completed bank is raised with 2-6 alone."),
	11: ("Drives special relay K1 on the power supply board. The Firepower II sheet for the same connector, wire, transistor and relay part draws its contact closed at rest in the common leg of all general-illumination branches, so energizing 11 turns the general illumination off. "
		"In the seven retained runs only Test 02 step 11 drives it. No literal solenoid call to 11 was found in the game ROMs, but calls with a computed number were not all resolved. The placements are playfield lamps: 28 wood holes, at each of which a photograph of a wired machine shows a lamp socket, "
		"and the lamps that light the caps of the three jet bumpers. Every lamp of the matrix has its own insert, so these belong to the general illumination, and K1 feeds all of its branches. "
		"The backbox lamps have no playfield position. No source prints a lamp count."),
	14: "Rings when a ball target is hit in sequence, and not when it is hit out of sequence. It hangs in the cabinet below the playfield, on the same board as the knocker 15: photographs of three machines show it, one with a tag reading `CABINET` on its harness. The manual gives the playfield connector 8P3-14 for its wire.",
	15: "Fires when a special awards a credit.",
	16: "Energized in game over and in play so coins are accepted. It releases when a coin takes the credits above the maximum. It is on at rest, so Test 02 step 16 switches it off. The manual says the part number is a Coinco number.",
}
UNFITTED_NOTES = {
	8: ("The Solenoid Table prints Not Used and no part number. The L-2 ROM still drives it: each tilt warning pulses 8 and the tilting closure holds it on until the next serve, while game-on 25 drops. "
		"That routine explains the published state, and the table lists no load for it. Do not treat it as general illumination, which the table puts on 11."),
	9: "The Solenoid Table prints Not Used and no part number. The ROM pulses it once when the first rack is completed, next to 10, and Test 02 sweeps it.",
	10: "The Solenoid Table prints Not Used and no part number. The ROM pulses it once when the first rack is completed, next to 9, and Test 02 sweeps it.",
	12: "The Solenoid Table prints Not Used and no part number. Only Test 02 pulses it.",
	13: "The Solenoid Table prints Not Used and no part number. Only Test 02 pulses it.",
	21: "The Solenoid Table prints Not Used and no part number (Q10; its 8P3-12 connection repeats row 12's pin). Only Test 02 pulses it.",
	22: "The Solenoid Table prints Not Used and no part number (Q12). Only Test 02 pulses it.",
	23: "The Solenoid Table ends at 22: the driver board has six special-solenoid circuits, 17-22. PinMAME publishes the slot and Test 02 pulses it.",
	24: "The Solenoid Table ends at 22: the driver board has six special-solenoid circuits, 17-22. PinMAME publishes the slot; Test 02 pulses it and the ROM pulses it just before the bank release 7.",
}


def outputs() -> list[dict[str, Any]]:
	devices = []
	for address in range(1, 97):
		used = address <= 64
		label = LAMP_LABELS[address - 1] if used else f"Not Used lamp {address}"
		d = base(lamp_id(address), label, "lamp", "pinmame.output.lamp", address, *((MANUAL, CORE, RUN) if used else (SOURCE, CORE)), availability="used" if used else "unused")
		if not used:
			d["spatial"] = na("unused", SOURCE, CORE)
			d["physical"] = {"notes": "Beyond the 8x8 lamp matrix: lsrcu_l2 declares no extra lamp columns, so PinMAME publishes nothing here."}
			devices.append(d)
			continue
		d["wiring"] = matrix_wiring(address, True)
		d["aliases"].append({"namespace": "manual.address", "value": str(address)})
		if address in BACKBOX_LAMPS:
			d.update(roles=["cabinet.backglass"], spatial=na("cabinet_or_service", MANUAL))
			d["physical"] = {"location": "backbox", "notes": "Printed `SHOOT AGAIN B/B` in the Lamp-Matrix Table. The manual gives no bulb quantity." if address == 6 else
				"Game-status lamp behind the backglass. The manual gives no bulb quantity."}
		else:
			d["physical"] = {"location": "playfield", "notes": f"{lamp_note(address)} The manual gives no bulb quantity."}
		devices.append(d)
	for address in [*range(1, 26), *range(45, 49), *range(51, 61)]:
		if address in SOLENOIDS:
			label, kind, wire, connection, transistor, part = SOLENOIDS[address]
			d = base(solenoid_id(address), label, kind, "pinmame.output.solenoid", address, MANUAL, SOURCE, RUN)
			d["wiring"] = {"board": "Williams System 7 driver board", "drive_wire": wire, "drive_connection": connection, "driver_transistor": transistor}
			location = "relay on the backbox power supply board; lamps on the playfield and in the backbox" if address == 11 else "cabinet" if address in CABINET_COILS else "playfield"
			d["physical"] = {"part_number": part, "location": location}
			notes = f"Printed `{PRINTED_NAMES.get(address, label)}`. "
			if 2 <= address <= 6:
				d["provenance"]["source_refs"] += [SCRIPT, EMBEDDED]
				d["provenance"]["source_refs"].append(COILS)
				notes += (f"Raises drop target {address - 1} (switch {address + 31}) only, including when that target is hit out of sequence. Barracora's table names the same coil part `Drop Target Reset`. The retained script's SolDropTarget{address - 1} calls DTRaise {address + 31}, and the ROM raises 2-6 in turn.")
			elif address in SPECIAL_SWITCHES:
				notes += (f"Special solenoid, fired on the machine by its own special switch ({SPECIAL_WIRING[address]}) while game-on 25 is set. "
					f"In PinMAME scoring switch {SPECIAL_SWITCHES[address]} supplies it.")
				if address == 19:
					notes += " Row 19 prints 2P12-4, the same pin as row 18. The pin recorded here, 2P12-3, is the one Barracora's table prints for solenoid 19 on the same driver Q6."
					d["provenance"]["source_refs"].append(COILS)
			else:
				notes += SOLENOID_NOTES[address]
			if address == 7:
				d["provenance"]["source_refs"] += [SCRIPT, EMBEDDED, COILS]
			elif address == 11:
				d["provenance"]["source_refs"] += [BOARDS, ROM, PHOTOS, OWNER_BOARDS]
				d.update(kind="gi", roles=["gi.playfield-and-backbox"])
			if address == 14:
				d["provenance"]["source_refs"].append(OWNER_BOARDS)
			if address in CABINET_COILS:
				d.update(roles=[CABINET_COILS[address]], spatial=na("cabinet_or_service", OWNER_BOARDS if address == 14 else MANUAL))
			d["physical"]["notes"] = notes + ("" if address == 16 else f" Test 02 step {address:02d} pulses it.")
		elif address == 25:
			d = base(solenoid_id(address), "Game On / Flipper Relay", "relay", "pinmame.output.solenoid", address, CORE, MANUAL, RUN)
			d.update(roles=["cabinet.flipper-enable-relay"], spatial=na("cabinet_or_service", CORE, MANUAL), physical={"location": "driver board in backbox", "notes": (
				"S7_GAMEONSOL: PinMAME publishes the PIA game-on line at 25. It enables the flippers and the special solenoids. The manual says subtest 25 de-energizes the flipper relay; a tilt drops it until the next serve.")})
		elif 45 <= address <= 48:
			side = "right" if address <= 46 else "left"
			d = base(solenoid_id(address), f"Synthetic {side} flipper {'power' if address % 2 else 'hold'} state", "virtual", "pinmame.output.solenoid", address, CORE, SOURCE, RUN)
			d.update(spatial=na("virtual", CORE), physical={"notes": (
				f"Fabricated by PinMAME from button {82 if side == 'right' else 84} while game-on 25 is set; {'45 and 46' if side == 'right' else '47 and 48'} assert together and model no winding or end-of-stroke switch. "
				f"The machine has two {side} flippers, lower and upper, on this button. The Solenoid Table prints one {side.title()} Flipper row for them: {'BLU-VIO, 2P12-1, 7P1-7' if side == 'right' else 'BLU-GRY, 2P12-2, 7P1-9'}, FL24/600-30-2600-50VDC.")})
		else:
			unfitted = address in UNFITTED_NOTES
			d = base(solenoid_id(address), f"Unfitted solenoid slot {address}" if unfitted else f"Unavailable solenoid {address}", "virtual", "pinmame.output.solenoid",
				address, *((MANUAL, CORE, SOURCE, RUN) if unfitted else (SOURCE, CORE)), availability="unused")
			if address == 8:
				d["provenance"]["source_refs"].append(ROM)
			d["spatial"] = na("virtual", *((MANUAL, CORE) if unfitted else (SOURCE, CORE)))
			d["physical"] = {"notes": UNFITTED_NOTES[address] if unfitted else "Custom solenoids 51-60 need a game callback; lsrcu_l2 declares none, so PinMAME publishes nothing here."}
		devices.append(d)
	return devices


PRINTED_NAMES = {2: "Drop Target 1", 3: "Drop Target 2", 4: "Drop Target 3", 5: "Drop Target 4", 6: "Drop Target 5", 7: "Drop Target Bank",
	11: "General Illumination", 19: "Right Jet Bumper", 20: "Upper Left Jet Bumper"}


def mechanisms() -> list[dict[str, Any]]:
	s, c = switch_id, solenoid_id
	specs = [
		("outhole", "Outhole and ball serve", "kicker", [c(1)], [s(9)],
			"One ball. It rests in the outhole on switch 9 and coil 1 kicks it to the shooter lane; there is no trough or shooter-lane switch. A game start and each new ball end with this kick. "
			"While the extra-ball countdown runs, a ball drained without a tilt is served again by coil 1 alone.", (MANUAL, FLYER, RUN, SCRIPT, EMBEDDED)),
		("drop-target-bank", "Five-target drop bank (ball targets 1-5)", "drop_target_bank", [c(n) for n in range(2, 8)], [s(n) for n in DROP_TARGETS],
			"Five in-line drop targets, right to left 1 to 5 in player view, each closed while down. Coils 2-6 each raise one target; coil 7 drops the whole bank. Game start pulses 7 and then 2-6 in order. "
			"When the fifth target falls, 2-6 raise the bank without 7. At a new ball, or when B-A-L-L or P-O-O-L awards a ball, 7 drops the bank and only the targets from the next needed ball onwards are raised: "
			"with ball 9 made, 3-6; with ball 10 made too, 4-6. Adjustment 34 limits how far back the bank resets. "
			"A target hit out of sequence is raised again by its own coil, and the last target made can be raised with it: with ball 4 flashing, a hit on 5 fires 6 and 4 and the player must make ball 3 again.", (MANUAL, FLYER, COILS, RUN, SCRIPT, EMBEDDED, ROM)),
	]
	for address, sensor in SPECIAL_SWITCHES.items():
		label = SOLENOIDS[address][0]
		specs.append((slug(label), label, "kicker", [c(address)], [s(sensor)],
			f"{'One kicker arm behind the left slingshot rubber, with a leaf switch on each side of it (which leaf feeds the matrix and which the direct circuit is not documented)' if address == 17 else 'Jet bumper'}. On the machine its special switch fires the coil directly while game-on 25 is set; "
			f"matrix switch {sensor} is the scoring contact. In PinMAME, s7.c derives output {address} from switch {sensor}. Tilting drops 25 and stops it.",
			(MANUAL, SOURCE, CORE, RUN, *((PHOTOS,) if address == 17 else ()))))
	for side, button, pair, upper in [("right", 82, (45, 46), "above the right lower flipper"), ("left", 84, (47, 48), "at mid playfield below the right end of the drop-target bank")]:
		specs.append((f"{side}-flippers", f"{side.title()} flippers (lower and upper)", "other", [c(n) for n in pair], [f"switch.{side}-flipper-button"],
			f"Two {side} flippers on one cabinet button, a lower one and an upper one {upper}. 50 V coils FL24/600-30-2600-50VDC. A consumer drives button {button}; PinMAME fabricates {pair[0]}/{pair[1]} together while game-on 25 is set."
			+ (" The same button is Lane Change, matrix switch 43." if side == "right" else ""), (MANUAL, IPDB, SOURCE, CORE, RUN, EMBEDDED)))
	return [{"id": f"mech.{key}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*refs)}
		for key, label, kind, actuators, sensors, behavior, refs in specs]


def excerpt(name: str) -> dict[str, Any]:
	direct = name in {"identity.md", "script-bindings.md", "spatial-method.md", "rom-solenoid-routines.md", "owner-report-gi.md"}
	return {"id": f"excerpt.{slug(name.removesuffix('.md'))}", "locator": LOCATORS[name], "path": f"evidence/excerpts/{MACHINE_ID}/{name}", "sha256": EXCERPTS[name],
		"method": "manual", "transcribed_by": "curator; source text and data files read directly" if direct else "curator; native page images and photographs read visually",
		"reviewed": name not in UNREVIEWED}


def document(identifier: str, names: list[str]) -> dict[str, Any]:
	d = DOCUMENTS[identifier]
	return {"id": identifier, "kind": "manual", "uri": f"https://www.ipdb.org/files/{d['ipdb']}/{d['filename']}", "sha256": d["sha256"], "revision": d["revision"], "source_id": f"ipdb:{d['ipdb']}",
		"original_filename": d["filename"], "acquired_at": d["acquired_at"], "license": "NOASSERTION", "rights": MANUAL_RIGHTS, "attribution": MANUAL_ATTRIBUTION,
		"locator": (f"{d['title']}, IPDB machine https://www.ipdb.org/machine.cgi?id={d['ipdb']}; retained unchanged at external:pinmame-manuals/{(d['directory'] / d['filename']).as_posix()}; "
			f"{d['pages']} PDF pages, {d['size']} bytes, rendered pages read visually. {d['note']}"),
		"excerpts": [excerpt(n) for n in names]}


def sources(root: Path) -> list[dict[str, Any]]:
	common = {"license": "BSD-3-Clause", "attribution": "PinMAME contributors", "revision": REVISION, "acquired_at": REVISION_COMMITTED}
	table = spatial.GAME.table
	records = [
		document(MANUAL, ["boards-and-controls.md", "game-operation.md", "bookkeeping-and-adjustments.md", "diagnostics.md", "solenoid-table.md", "lamp-matrix.md", "switch-matrix.md"]),
		document(BOARDS, ["shared-boards.md"]),
		document(COILS, ["barracora-solenoid-rows.md"]),
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1414", "sha256": IPDB_PAGE[1], "source_id": "ipdb:1414", "acquired_at": IPDB_PAGE[3],
			"locator": (f"IPDB machine 1414 page as captured by the Wayback Machine (archived 2024-09-11), retained at external:pinmame-manuals/{(MANUAL_DIRECTORY / IPDB_PAGE[0]).as_posix()}, "
				f"{IPDB_PAGE[2]} bytes: Laser Cue, Williams, February 1984, model 520, System 7, 2,800 units, four flippers."),
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database; capture by the Internet Archive's Wayback Machine", "excerpts": [excerpt("identity.md")]},
		{"id": OPDB, "kind": "human_review", "uri": "https://mp-data.sfo3.cdn.digitaloceanspaces.com/latest-opdb.json", "sha256": OPDB_SHA, "acquired_at": "2026-08-14T17:53:43Z",
			"locator": "Retained external:pinmame-review-artifacts/opdb-import/latest-opdb.json; group GRvJV and machine GRvJV-MJ4bR, Laser Cue, Williams, IPDB 1414, manufactureDate 1984-02-01.",
			"license": "NOASSERTION", "attribution": "Open Pinball Database contributors", "excerpts": [excerpt("identity.md")]},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/laser-cue/gallery", "sha256": PINSIDE_PHOTOS_SHA, "acquired_at": PHOTOS_ACQUIRED,
			"locator": (f"Owner photographs retained at external:pinmame-review-artifacts/{PINSIDE_PHOTOS.as_posix()} (this record's digest is that folder's manifest) and the IPDB machine 1414 images at "
				f"external:pinmame-review-artifacts/{IPDB_PHOTOS.as_posix()} (manifest SHA-256 {IPDB_PHOTOS_SHA}). Read for identity, count, order and side; the photo register measures positions on IPDB images 15 and 16 and gallery pictures 17 and 18."),
			"license": "NOASSERTION", "attribution": "Pinside gallery contributors; IPDB photographers Mark Ford and Jim Chaudrue", "excerpts": [excerpt("photographs.md")]},
		{"id": OWNER_BOARDS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/for-sale-laser-cue-8", "sha256": spatial.FOLDERS["market"][2], "acquired_at": BOARDS_ACQUIRED,
			"locator": ("Owners' photographs from Pinside advertisements and forum posts: one bare board in three pictures, three wired undersides, the target banks and the bell. Retained at external:pinmame-manuals/: "
				+ ", ".join(f"{spatial.FOLDERS[k][1].as_posix()} (manifest SHA-256 {spatial.FOLDERS[k][2]})" for k in ("market", "threads"))
				+ "; this record's digest is the first manifest. sources.json in each folder gives every picture's topic, address and digest. The photo register names the pictures it measures."),
			"license": "NOASSERTION", "attribution": "Pinside members; each advertisement or post number is in its file name", "rights": "NOASSERTION; retained for local research, not redistributed",
			"excerpts": [excerpt("owner-photographs.md"), excerpt("spatial-method.md")]},
		{"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/images/1414/1414f2.jpg", "sha256": FLYER_FILE[1], "source_id": "ipdb:1414", "original_filename": "1414f2.jpg", "acquired_at": FLYER_FILE[2],
			"locator": f"Williams flyer, back page, IPDB image 1414f2.jpg, retained at external:pinmame-review-artifacts/{FLYER_FILE[0].as_posix()}. Factory statement of the ball sequence, the extra-ball time and the C-U-E rule.",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained for local research; original copyright retained; image not redistributed",
			"attribution": "Williams Electronics, Inc.; image hosted by the Internet Pinball Database", "excerpts": [excerpt("flyer.md")]},
		{"id": OWNER, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/laser-cue-project-troubleshooting-williams-system-7", "sha256": OWNER_TOPIC_SHA, "acquired_at": PHOTOS_ACQUIRED,
			"locator": f"Forum topic retained at external:pinmame-review-artifacts/{OWNER_TOPIC.as_posix()}; posts 9, 10 and 19-21. One owner's repair log, used as corroboration only.",
			"license": "NOASSERTION", "attribution": "Pinside forum contributors", "excerpts": [excerpt("owner-report-gi.md")]},
		{"id": SOURCE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7games.c", "sha256": SOURCE_FILES["src/wpc/s7games.c"],
			"locator": "INITGAMEFULL(lsrcu,s7_dispS7,0,43,0, 41,19,18,17,0,0), S7_ROMSTART8088 lsrcu_l2 and lsrcu_l3, CORE_GAMEDEF/CORE_CLONEDEF; s7_dispS7.", **common},
		{"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/src/wpc/s7.c", "sha256": SOURCE_FILES["src/wpc/s7.c"],
			"locator": "s7_vblank, setSSSol, switch-column read, s7_dips_r, MACHINE_DRIVER_START(s7); core.c core_updateSw, core.h FLIP_SWNO, s7.h S7_COMPORTS and S7_GAMEONSOL, wmssnd.c s67s_cmd_w and s67s_diag.", **common},
	]
	for filename in ["src/wpc/core.c", "src/wpc/core.h", "src/wpc/s7.h", "src/wpc/wmssnd.c"]:
		records.append({"id": "pinmame.dependency." + slug(filename), "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REVISION}/{filename}",
			"sha256": SOURCE_FILES[filename], "revision": REVISION, "acquired_at": REVISION_COMMITTED, "locator": "Source read-path, flipper and sound dependency cited by pinmame.system-7-current. LICENSE SHA-256 " + SOURCE_FILES["LICENSE"],
			"license": "BSD-3-Clause" if filename.endswith("s7.h") else "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors",
			"rights": "Pinned repository LICENSE distinguishes explicitly marked BSD files from inherited old-MAME files; no blanket BSD assertion for unmarked core/sound dependencies."})
	name, digest = SCRIPT_FILES[SCRIPT]
	records += [
		{"id": ROM, "kind": "rom_static_analysis", "uri": f"external:pinmame-roms/{GAME}.zip", "sha256": ROM_SHA, "revision": "L-2",
			"locator": "Authorized lsrcu_l2 archive; its five members match the pinned s7games.c SHA-1 values. Static reading of the solenoid calls only. ROM bytes are not committed.",
			"license": "NOASSERTION", "attribution": "Williams Electronics, Inc.", "excerpts": [excerpt("rom-solenoid-routines.md")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_REVISION}/{quote(name, safe='/')}", "revision": SCRIPT_REVISION, "sha256": digest,
			"acquired_at": SCRIPT_REVISION_COMMITTED,
			"locator": (f"{name} in the pinned known-working script corpus, 4230 lines, UnclePaulie v2.0.0; cGameName lsrcu_l2, s7.vbs. "
				"Runtime authority for the outhole, the drop-target raise and bank-release callbacks, the bell, the knocker and the switch handlers."),
			"license": "NOASSERTION", "attribution": "UnclePaulie and earlier authors credited in the script", "known_working": True, "excerpts": [excerpt("script-bindings.md")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{(table.folder / table.filename).as_posix()}", "original_filename": table.filename, "sha256": table.sha256,
			"acquired_at": TABLE_ACQUIRED,
			"locator": (f"Community table v3.0.2 by UnclePaulie from https://vpuniverse.com/files/file/12912-laser-cue-williams-1984/, {table.size} bytes. "
				f"vpxtool git:v0.33.3 extraction {table.extraction.as_posix()}: {table.file_count} files, {table.byte_count} bytes, manifest SHA-256 "
				f"{table.manifest_sha256} (tools/build_external_evidence_manifest.py). Bounds left 0, top 0, right 952.941, bottom 1976.471. Its playfield picture is the frame of the photo register; "
				"photographs of two bare boards confirm it."),
			"license": "NOASSERTION", "attribution": "UnclePaulie, playfield image credited to Redbone; redistribution rights not granted", "rights": "NOASSERTION", "excerpts": [excerpt("spatial-method.md")]},
		{"id": EMBEDDED, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/{(table.extraction / 'script.vbs').as_posix()}", "original_filename": "script.vbs", "sha256": table.script_sha256,
			"acquired_at": TABLE_ACQUIRED,
			"locator": "The retained 3.0.2 table's embedded script, 7197 lines. Names the switch, coil and lamp objects that the photo register checks and binds the G.I. relay callback 11.",
			"license": "NOASSERTION", "attribution": "UnclePaulie and earlier authors credited in the script", "known_working": True, "excerpts": [excerpt("script-bindings.md"), excerpt("spatial-method.md")]},
	]
	runtime = load_json(root / RUNTIME)
	records.append({"id": RUN, "kind": "runtime_scenario", "uri": "repo:" + RUNTIME.as_posix(), "sha256": sha(root / RUNTIME), "revision": REVISION,
		"locator": ("Compact evidence derived by tools/laser_cue_runtime_evidence.py from seven retained lsrcu_l2 runs (initialization, Test 02, Test 03, gameplay, tilts and credits, coin audits, ball order) on the 46e1a01a LibPinMAME build; "
			"raw traces under external:pinmame-review-artifacts/" + HARNESS.as_posix() + ", pinned by manifest SHA-256 " + HARNESS_MANIFEST_SHA + ". Every cited display frame is pinned in "
			+ READINGS.as_posix() + ". " + runtime["recreation_notes"][0]["text"]),
		"acquired_at": "2026-12-23T15:33:24Z", "license": "NOASSERTION", "attribution": "pinmame-game-defs curator; acquired_at is final raw trace persistence time"})
	return records


def build(root: Path = ROOT) -> dict[str, Any]:
	displays = []
	layouts = [("player-1", "Player 1 score", 2, 1, 7), ("player-2", "Player 2 score", 3, 9, 7), ("player-3", "Player 3 score", 0, 21, 7), ("player-4", "Player 4 score", 1, 29, 7),
		("ball-tens", "Ball in Play / Match tens", 4, 0, 1), ("ball-units", "Ball in Play / Match units", 5, 8, 1),
		("credit-tens", "Credits tens", 6, 20, 1), ("credit-units", "Credits units", 7, 28, 1)]
	for key, label, index, start, width in layouts:
		displays.append({"id": f"display.{key}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width,
			"physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", MANUAL, SOURCE), "provenance": provenance(SOURCE, MANUAL, RUN)})
	relationships = [{"id": f"relationship.special-{sensor}-{address}", "kind": "direct", "source": switch_id(sensor), "destination": solenoid_id(address),
		"provenance": provenance(CORE, SOURCE, MANUAL, RUN)} for address, sensor in SPECIAL_SWITCHES.items()]
	for address in [*SPECIAL_SWITCHES, *range(45, 49)]:
		relationships.append({"id": f"relationship.game-on-gates-{slug(solenoid_id(address).split('.', 1)[1])}", "kind": "relay_gated",
			"source": solenoid_id(25), "destination": solenoid_id(address), "provenance": provenance(CORE, SOURCE, MANUAL)})
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Laser Cue", "manufacturer": "Williams", "year": 1984, "model_number": "520", "kind": "physical_pinball", "ipdb_id": 1414, "opdb_id": "GRvJV-MJ4bR"},
		"controller": {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True},
		"drivers": [
			{"id": GAME, "description": "Laser Cue (L-2)", "manufacturer": "Williams", "year": "1983", "flags": 0, "physical_compatibility": "identical",
				"variant_notes": "Factory L-2 ROM set for Williams game 520. The five ROM members (4 CPU, 1 sound) match the pinned s7games.c SHA-1 values."},
			{"id": "lsrcu_l3", "description": "Laser Cue (L-3)", "manufacturer": "Timmo (Neverending bell fix)", "year": "2016", "flags": 0, "physical_compatibility": "identical",
				"variant_notes": "Community bug fix, not a factory release. It replaces only ic14 (ic14-l3.716, SHA-1 ee98108696996d24e0d059b6fd5343aeee77e583); the other CPU ROMs, the sound ROM and the hardware binding are those of lsrcu_l2. Not run here."},
		],
		"inputs": inputs(), "outputs": outputs(), "displays": displays, "mechanisms": mechanisms(), "relationships": relationships,
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {
			"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
			"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "validated"}},
		"conflicts": [], "sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}}
	return spatial.apply(definition, root)


KNOWLEDGE_TEXT = """# Laser Cue (Williams, 1984)

Coverage is **author-ready**. Addresses, names, wiring, polarity, displays and mechanisms come from
the instruction manual, the pinned PinMAME source, seven retained runs of the `lsrcu_l2` ROM and the
known-working scripts. No location drawing of this game is known. The placements are measured on a
playfield picture that photographs of two bare boards confirm, or on photographs fitted to it, and
each is confirmed on another picture.

## Identity

Williams game 520, IPDB 1414, OPDB `GRvJV-MJ4bR`, System 7, four players. IPDB gives February 1984
and 2,800 units. PinMAME dates the ROM 1983. IPDB says the game was first named "World Hockey" and
reports a prototype with playing cards on the inserts instead of billiard balls. The only retained
factory document is the 12-page instruction manual `16-520-103` (March 16, 1984). It has no
schematics and no location drawings.

Two PinMAME drivers belong to this machine:

- `lsrcu_l2`: the factory L-2 set. The manual prints game identification `2520 1`; this ROM shows
  `2520 2`.
- `lsrcu_l3` (2016, "Neverending bell fix"): a community fix that replaces one game ROM. The
  hardware is the same. It has not been run here.

## Controller

`INITGAMEFULL(lsrcu,s7_dispS7,0,43,0, 41,19,18,17,0,0)`. Switches and lamps number
`(column - 1) * 8 + row`, and printed numbers equal public addresses.

- Every matrix contact is normally open and reads 1 when closed.
- Drive flipper button 82 (right) and 84 (left). PinMAME copies 82 into switch 43, Lane Change, and
  overwrites anything written to 43 directly.
- Solenoids 17-20 are special solenoids. PinMAME fires them itself from the scoring switches while
  game-on 25 is set: 17 from 41, 18 from 19, 19 from 18, 20 from 17. A table must not also fire
  them from the switch.
- 45/46 (right) and 47/48 (left) are PinMAME's own flipper states. The CPU does not drive flippers.
- DIP 9-24 and input -3 are generic Master Command inputs of the emulator. The manual makes every
  adjustment with Advance and Auto-Up/Manual-Down.

Player displays 1-4 are controller indices 2, 3, 0 and 1. Ball in play is 4/5 and credits 6/7.

## Drop targets

The bank has one coil per target and one for the whole bank. Coils 2-6 each **raise** one target.
Coil 7 **drops all five**. Barracora's factory table uses the same coil parts and calls them "Drop
Target Reset" and "Drop Target Bank Release"; the retained scripts and the ROM's firing order agree.

- Game start: 7, then 2, 3, 4, 5, 6.
- Fifth target down: 2-6 only. The bank is already down, so the ROM does not pulse 7.
- New ball, or a ball awarded by B-A-L-L or P-O-O-L: 7, then only the targets still needed. With
  ball 9 made it raises 3-6, and with ball 10 made too, 4-6.

Adjustment 34 limits how far back the bank resets at a new ball. The default stops at ball 3 or 11.

## Rules seen in the ROM

- **Ball sequence.** The ball targets must be hit in order, 1 to 8, and then 9 to 15 on targets 1 to
  7. The next ball flashes. In sequence, drop targets 1-5 score 5,000, 10,000, 15,000, 20,000 and
  25,000, and standups 6, 7 and 8 score 1,000 plus their lit value lamp.
- **Double ball.** At the factory setting of adjustment 32, targets 1-7 each make two balls in the
  first rack: 1 and 9, 2 and 10, up to 7 and 15. Target 8 makes only ball 8 and completes the rack.
  In later racks every target makes one ball.
- **Out of sequence.** A drop target hit out of order scores 100, makes no ball and is raised again
  by its own coil. The last ball made can be lost with it. With ball 4 flashing, a hit on target 5
  raises 5 and 3, and ball 3 (and 11) flashes again. The flyer states the same rule. With ball 1
  flashing, a hit on 2 only raises 2.
- **Rack.** All 15 balls complete a rack: the rack lamp (17, then 18, 19) comes on and Get Extra
  Ball 32 flashes. Ball target 8 then awards the extra ball. The backbox Shoot Again lamp 6 comes on
  with the award; the playfield lamp 48 follows, at the latest when the extra ball is served.
- **P-O-O-L.** The top lanes light 28-31. The right flipper button moves the lit letters one lane to
  the right; the left button does nothing. The flipper return lane lights a letter too. Each
  completion lights the next multiplier (9-16) and spots a B-A-L-L letter.
- **B-A-L-L.** Completing it awards the next ball and lights the spinner (24).
- **C-U-E.** Completing it scores the lit triangle value (57-60) and advances that value. The flyer
  adds that the 50,000 value also makes the next ball.
- **Special.** At x10 a special lights. In the run, left outlane 11 collected it: knocker 15 and one
  credit. Unlit, each outlane scores 10,000.
- **Bonus.** Balls made times the multiplier. Up to X5 carries over to the next ball by default.
- **Extra ball.** The ball-in-play display counts down 25 seconds while lamps 6 and 48 flash. A
  ball that drains before zero, without a tilt, is served again by coil 1 alone, without a bank
  reset. A tilt ends the extra ball at once. Adjustment 33 sets 15 to 40 seconds.

## Tilt and general illumination

The first two closures of the plumb bob (1) or the playfield tilt (32) are warnings, and the third
tilts. The ball-roll tilt (2) tilts at once. A tilt drops game-on 25, which stops the flippers,
jets and kicker until the next serve.

General illumination hangs on relay 11, on the power supply board. Its contact is closed at rest,
so the lamps are on by default and energizing 11 turns them off. On the playfield these are 28 lamps in
holes in the wood, most of them under plastics or posts, and the lamps in the caps of the three jet
bumpers. The table models the same 28. In the seven retained runs the L-2
ROM drives 11 **only in the solenoid test**. A static reading of the ROM found no direct call to 11,
but it did not resolve every computed call.

The tilt routine drives solenoid **8** instead: a pulse per warning, then held until the next serve.
The Solenoid Table prints 8 as Not Used and lists no part, so nothing in the factory table makes
the illumination go out on a tilt. A table that dims its lights on 8 adds something the factory
documents do not show. To check this on a real machine, run Test 02 steps 08 and 11 and see which
one turns the illumination off.

## Other outputs

- Bell 14 rings when a ball target is hit in sequence. It is a real bell with its own coil and stands in
  the cabinet, on the same board as the knocker.
- Coin lockout 16 is on whenever coins are accepted. It releases when a coin takes the credits over
  the maximum (30 by default).
- 9 and 10 pulse once when the first rack is completed, and 24 pulses just before 7. None has a
  load.

## Flippers, slingshot and leaf switches

There are four flippers: a lower pair, an upper right one above the lower right flipper, and an
upper left one at mid playfield. Their shafts pass the board at about (0.291, 0.845), (0.619, 0.845),
(0.775, 0.788) and (0.560, 0.382). The cabinet buttons switch both flippers of their side.

There is one slingshot, on the left. It has one kicker arm with a leaf switch on each side, both on
switch 41 in the table. No source shows which leaf feeds the matrix and which fires solenoid 17
directly. The matching rubber on the right has only the 10-point leaf switch 42 and no coil.

## Where the sources disagree

None of these changes how to recreate the machine:

- **Coin switches.** The Switch-Matrix Table prints 4 as Left Coin and 6 as Right Coin. The ROM's
  audits count 6 as the left chute and 4 as the right. The labels name the audited role, because it
  decides which coin settings apply. Which cabinet chute closes which switch is not settled, and a
  recreation does not depend on it.
- **Solenoid 19.** Its row prints driver pin `2P12-4`, the pin of row 18. Barracora's table prints
  2P12-3 for the same transistor and wire, and the record uses that.
- **Solenoid 21.** Its row prints `8P3-12`, the pin of row 12. The slot is unused.
- **Jet bumper names.** Solenoid 19 is "Right Jet Bumper" and its switch 18 is "Upper-Right Jet".
  They are the same bumper.
- **Table script.** The retained table's glow light `l44a` is bound to lamp 41 instead of 44. The
  older 2.0.0 script leaves solenoid 11 unbound because it is never called.

## Runtime evidence

Seven runs of `lsrcu_l2` on the `46e1a01a` LibPinMAME build: first power-up, solenoid test, switch
test, a scripted game, tilts and credits, the coin audits, and ball targets hit out of order. The compact record is
`evidence/runtime/system-7/laser-cue-1984.json`; the display readings it relies on are pinned in
`tools/seeds/williams/laser-cue-1984-display-readings.json`.

## Placements

The frame is the playfield picture of UnclePaulie's 3.0.2 table, which Redbone redrew from a weak image
found online. `reports/spatial/williams/laser-cue-1984.md` lists the pictures measured against it. A
builder should know:

- Each lamp is placed at its insert's opening in the board. The bulb stands in a socket below it.
- The spinner's sensor is placed at the hole through which its crank reaches the long leaf switch below
  the board. The blade hangs to the left of it.
- The leaf switches 15, 16 and 42 are placed at their holes behind the rubbers.
- The kicker's switch 41 and coil 17 are both placed at the slot of the kicker arm.
- The playfield tilt 32 is a weighted leaf switch below the board near the front left corner. It is
  placed at the foot that is screwed to the board. Its long blade points to the rear.
- The C-U-E targets stand in one long slot, and so do the five drop targets.
- The general-illumination positions are those of relay 11's playfield lamps.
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
	tail = DEFINITION.relative_to("machines/author-ready")
	for directory in ["partial", "stubs"]:
		path = root / "machines" / directory / tail
		if path.exists():
			raise RuntimeError(f"a stale {directory} copy of the author-ready record exists: {path}")


def regenerate(root: Path = ROOT) -> None:
	"""Write every artifact. A changed author-ready definition is never overwritten: move it away first."""
	guard_destination(root)
	verify_external(root)
	artifacts = expected_artifacts(root)
	if (root / DEFINITION).exists() and (root / DEFINITION).read_bytes() != artifacts[DEFINITION]:
		raise RuntimeError(f"refusing to overwrite a changed author-ready definition: {DEFINITION}")
	for relative, content in artifacts.items():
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
	table, reads = spatial.GAME.table, spatial.read_seeds(ROOT)[1]["retained_artifacts"]
	return [("PINMAME_VPX_SOURCES_ROOT", table.extraction, table.manifest_sha256), ("PINMAME_REVIEW_ARTIFACTS_ROOT", HARNESS, HARNESS_MANIFEST_SHA),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", Path(reads["directory"]), reads["manifest_sha256"]), *spatial.FOLDERS.values()]


def write_manifests() -> None:
	directories = []
	for variable, relative, pinned in manifest_targets():
		root = configured_root(variable)
		if root is None:
			raise RuntimeError(f"{variable} must be set to write its manifest")
		digest = hashlib.sha256(manifest_bytes(build_manifest(root / relative, GAME)) + b"\n").hexdigest()
		if digest != pinned:
			raise RuntimeError(f"manifest of {relative} would be {digest}, not the pinned {pinned}; nothing was written")
		directories.append(root / relative)
	for directory in directories:
		write_manifest(directory, GAME)


def verify_external(root: Path = ROOT) -> None:
	verify_files(root)
	manuals = configured_root("PINMAME_MANUALS_ROOT")
	if manuals is not None:
		pinned = [(manuals / d["directory"] / d["filename"], d["sha256"], d["size"]) for d in DOCUMENTS.values()]
		for path, digest, size in [*pinned, (manuals / MANUAL_DIRECTORY / IPDB_PAGE[0], IPDB_PAGE[1], IPDB_PAGE[2])]:
			if not path.is_file() or path.stat().st_size != size or sha(path) != digest:
				raise RuntimeError(f"retained document absent or changed: {path}")
	review = configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if review is not None:
		for relative, pinned_digest in [(HARNESS, HARNESS_MANIFEST_SHA), (PINSIDE_PHOTOS, PINSIDE_PHOTOS_SHA), (IPDB_PHOTOS, IPDB_PHOTOS_SHA)]:
			try:
				digest = check_manifest(review / relative, GAME)
			except ValueError as exc:
				raise RuntimeError(f"retained directory manifest absent or changed: {exc}") from exc
			if digest != pinned_digest:
				raise RuntimeError(f"retained directory manifest absent or changed: {relative}")
		topic = review / OWNER_TOPIC
		if not topic.is_file() or sha(topic) != OWNER_TOPIC_SHA:
			raise RuntimeError("retained owner topic absent or changed")
		runtime_evidence.check(review, root)
		nvram = review / HARNESS / "init-state/nvram" / f"{GAME}.nv"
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
		print("Laser Cue definition, seed, knowledge, excerpts, runtime evidence and spatial audit match.")
	elif args.write_manifests:
		write_manifests()
		print("Laser Cue evidence manifests rewritten and match their pins.")
	else:
		regenerate()
		print("Regenerated Laser Cue artifacts.")


if __name__ == "__main__":
	main()

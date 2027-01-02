"""Derive Popeye Saves the Earth LX-5's compact runtime evidence from the retained harness runs.

Three kinds of run: the ROM's own service tests, which name every switch, coil, flasher, lamp and
illumination string on the dot-matrix display; games played by direct switch writes; and the naming
tests of three other ROMs. Every assertion about a run is checked against its raw trace and its saved
frames before the compact file is written. Frames in the large fonts are pinned with their reading.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from hurricane_runtime_evidence import LAMP_ROWS, SWITCH_ROWS, Run, one, require, rows_of, sha, wires
from pinmame_game_defs.jsonio import canonical_bytes, write_json
from wpc_dmd_text import WIDTH, load_glyphs, pixels, read_lines

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence/runtime/bally/popeye-saves-the-earth-lx5-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/wpc-dcs")
HARNESS = "popeye-saves-the-earth-1994/harness"
GAME = "pop_lx5"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
MANIFEST = "dc5c3b37a5f56e0c009a2e242bd9c6b472bb36f57e46a1b74204f911273f631c"
ROMS = {"pop_lx5": "f950611174a0e23b1c7039f1118a87fec1816f22fb986ba61224e1e5c652dc33", "pop_lx4": "35b9c8be5082247a3ebbf53a802f278d8edddebbe1414b9d2459f64e9883f7b2",
	"pop_la4": "f0b503931f69fca1351c20e0142a73e2cf597999cb3d25c4ce6a2b3aa0c47858", "pop_pa3": "42f4030392503c282c2b55cea320e956ffe43a4c800e086c2252a9354be68ee2"}
# Run -> digest of its raw trace, digest of its committed scenario.
RUNS = {
	"switch-edges": ("3e4391e695566ae8c252f809435ce52a288563f74739498a57eccd1ce1f8ae8a", "e7fb52191f5de9ac2418f11ce4345fc1f12066eb3ca8aed6b1667ad0cb43774c"),
	"switch-levels": ("d475ee404c092c25ab67b745ebf48d74ea970e5fd3fba8798687aab458468960", "3d80b505acb8db89929f74039a47f942759c5d81369c8e8e51a642418108bc41"),
	"solenoid-test": ("c7ef7b2155b8d257203309fe1f9d1a828424be4943b136adbf6fd39d2a2c1cfe", "387d52ace5a56d819ebac22427ceb03f7c7c59938af099440a3735cd82185384"),
	"flasher-test": ("da76a1bbebb7107ee5fbaa449bc56ea65a54bbeb58bafc3fcb7a35013f762f20", "a932d34164161a3bc7477dcf080b550eccac17dda05428d881110c212688a05f"),
	"gi-test": ("6a6468a693a1063442bfc06f7ad6d119f024a72502a86e2e846c0a8a1c3b2870", "a369db02a5ed71da0c896c42f0000354e6a0dc05f70d4ca82f235f5c95a2b661"),
	"gi-information": ("a45fbdddd8e2eeb414d27e1791ec7156028810d92dfe767abb123d1ddac38d96", "dbab0ef77e53ac825a202a1ab63284a78434fb5f58cc0160d1c151a4ee4884cc"),
	"single-lamps": ("0d3108f64d3946ec7f9126c6a2457db55751df54a096a855bf300937d627fe0c", "597425ab726689ddb9db26be91ffc3f22152fd09100441cc35fccbdc54fc1a96"),
	"flipper-coil-test": ("cbde79926b5e45bacd539525712f4c76d7d4e2c5970c72151e3b3fcf1c669d50", "b850e898cbd9361fef81397ff894e852ba9dfb4d3821caf50e45e0a4d126e420"),
	"wheel-test": ("0035c17d8e775a1bd8246f69b535ead7b7721098e735625258df51d42fa87552", "dcd036707694d5ebad9d5bd9ffecae7eb4309a164612afe29b368e03d12194f0"),
	"lockup-test": ("a5ca0b673ccf6639c71eef99ecac2ef6bc3a9dc9ccaa2b334e3173350c15e441", "26e2221a238f9b3f33a19a1e4e1c6aed88cbca0fd5bbb4d41cb211916ff28078"),
	"flippers-in-play": ("743a7059e8f4e16b13f0a108045b985b17a39d1b3e851189d1ee4e13eea87cb8", "44fb4a2009de1bcef3eab9d5a7cb7b19b38ae4f2206e726685e040e07cc137d1"),
	"upper-flippers": ("dab33e6efc223e2e415ee62f8afa4d8a30241969337edda9783059a85883076c", "1d0f418510f18aa3e8b44e27bdd395c4c466638c8aae014f9b51cb87129fe7d4"),
	"ball-in-play": ("b1ab3b04e08b0d4037074fa60a94f9df3197392632c1ec165aa31355471ee528", "4e2ab410012b3ffd68411acdfd4be3549ef29920817a868e66b385ef7a41d950"),
	"loop-gates": ("e5c2a3398dd523d674064ca6d871cf27faab66a7b215992a6eac06638e8e1f7c", "ed321021c460cb0b3ddcb4d997013befa815c3f660247fe1f22bb2d9e398a4b9"),
	"animal-ramp": ("8a5ce4a173e05eedf7d5d0be671322f079e80af4286b255e5175c2e8f1f50540", "975c5e32c96599398e8b1a5fc041a7410d6140c9aea9b1f1a318aecb2b332c3a"),
	"lock-multiball": ("1f20153d4a296348abe41f6c71a275600db68cd0f9598562427d6b8e97dffc2e", "b499e7d534262265e9791d289719cf9f2da70f5f139b32f649a085a7b4c38e66"),
	"wheel-000": ("1cc9ddc25e77d25fd47287faf961f4d95f86684ef7f0743aa73c730133210ef5", "b7c37a3f11ec9bb12f93467dc2b3bd98d3b7b9940e90c8649c07969a57aa4184"),
	"wheel-100": ("cb0f68ec20b520fbd02a36730bc80230897e4a44c28f3f5384e62d3ce7e95897", "0da88377b50151afb0143d32fb3cf7c0c5f0513888b99398d2f7c59c5b2c0b1b"),
	"wheel-010": ("c1fa33056e89423b8b27a0fd824f0e6255e07c38018baea9a002860597c52edd", "afcc92128424c3980c906e49d94dc3dc44f3244b51dbaad1110d82fc51fcb01f"),
	"wheel-110": ("701d90a0f13acf0a606106da880113642cf38e2a29f49574d1c5c064236a7c4e", "80f04f933fb001d5af789345327b43a810c3f80a59b04259fd57e315a1477489"),
	"wheel-001": ("7a6b9e1c5ce600ea3f2cb036a06c08f9d7af67a2ef24bca6f1c30345c00999b7", "3be76e61863cb45dc84441f0d00ea0ef84ef25e526ff77bbd43c04ef49650bea"),
	"wheel-101": ("546f979383f8beef18556d15606cf8fa8a4591edde0fe9f68af18721fae1f9c0", "4d6eb9ccfacff777069b4c5a6f703058e98de903f9f9adb7f1315fecf794a503"),
	"wheel-011": ("c8a92b34ced35057664beac9e0177d7b4b2858d181613139d77525ccf85bd88a", "db29b09012987230d42a67039805b393f37c3c64f990d14c1d41feae5f6540a1"),
	"wheel-111": ("81efcb908a82719d97b43fb0095d2ebbc1f82f9154648b74ae907db0139d37aa", "677302efbd72322edf39f66fa1601d7da756f83288a123c887ffc166280d3973"),
}
VARIANT_RUNS = {
	"lx4-switch-edges": "4ab3b9406e2a1cb1a6a47d7038c72cb3235d3f5de9d4e7a2b621f5b05747c981",
	"lx4-solenoid-test": "7e2fbe8c2f61cd7d14bc4133208cd3e90f3ad2ff693fa8bde377dad1562ccfa3",
	"lx4-flasher-test": "d6755f5a8a4e54b1c90286cc50b4f6e48c1776a731ea5c95f2a7d783307dec4c",
	"lx4-single-lamps": "d0a8b8a306385a8ac78584ecb7c91e735fc9133d5ac643ec8a1ed31f34fedc50",
	"lx4-gi-test": "5e2839f97c19e751a81973d6d7bddd6e483a29bc11166922d74b71012d7fd6a8",
	"la4-switch-edges": "8b0eb8372e44d899e5c71b1c048edfb17922a14da8061ebd1c878112b54244a5",
	"la4-solenoid-test": "a467c37c170715d8c5f82ba4de293d95551c6b2c9264ab1b2c5a1da5516dbd47",
	"la4-flasher-test": "a9d8d217954aa5b6d8bc67d47c1d239008d435f52d5e5906d0e8fb2ad613e81e",
	"la4-single-lamps": "c30b25b639180911e72fff38436c79737fb796ffd576287ab34d8ec89267dc3e",
	"la4-gi-test": "c5e93c9597698d3e201cf5251c47cf8c3536223b288ce3c41fa87d44129601a2",
	"pa3-switch-edges": "850a3d2bcb126b914220f881493cec54b281f8d8244700bf9c9a426668ee3649",
	"pa3-solenoid-test": "47009beab6202d81b7ec76301862ab9f725d750bd16b368772712d421c0505f9",
	"pa3-flasher-test": "ac9a8034b4df0ec0712756e3986afea180e6548cb22703dbb4cec15219be1e24",
	"pa3-single-lamps": "fd4d8d181859ed7e8934c2759412676c61d9a608f548df4fb92aa34b2c397744",
	"pa3-gi-test": "9ab343f0cb1a6d216fc00e12b266696ea0498dec95c63de31dde25ab6a9260fd",
}
# Shapes that this ROM draws and the shared table lacks: letters set against a period, brackets and an ampersand.
GLYPHS = {"6:f228bc820801": "P.", "12:8bc8a28a28bc8a08a0720041": "UP.", "3:2a4888": "(", "3:8892a0": ")", "5:45288ac9a0": "&", "12:8bc8a28a28bc8a88a4722041": "UR.", "12:8a08a08a08a08a08a073e041": "UL.",
	"6:820820820f81": "L.", "6:f228bca24881": "R.", "18:f9c7a08a082283c89c8220a0882f9cf01041": "EOS."}
COLUMNS = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY")
LAMP_COLUMNS = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY")
# T.1 SWITCH EDGES: the name of each matrix address.
SWITCHES: dict[int, str] = {
	11: "LEFT LANE", 12: "BUY IN", 13: "START BUTTON", 14: "PLUMB BOB TILT", 15: "RIGHT LANE", 16: "LEFT JET", 17: "RIGHT JET", 18: "CENTER JET", 21: "SLAM TILT", 22: "COIN DOOR CLOSED", 23: "BALL LAUNCH", 24: "ALWAYS CLOSED",
	25: "LEFT LOOP", 26: "POPEYE ''E1''", 27: "POPEYE ''Y''", 28: "POPEYE ''E2''", 31: "LEFT POPPER", 32: "RIGHT POPPER", 33: "RIGHT LOOP OPTO", 34: "RAMP ENTRANCE", 35: "RAMP COMPLETION", 36: "ESCALATOR POPPER", 37: "WHEEL EXIT", 38: "HAG STANDUP",
	41: "TWO BANK", 42: "CENTER LANE", 43: "LOCKUP UPPER", 44: "LOCKUP CENTER", 45: "LOCKUP LOWER", 46: "WHEEL OPTO 1", 47: "WHEEL OPTO 2", 48: "WHEEL OPTO 3",
	51: "RIGHT TROUGH", 52: "TROUGH 2ND", 53: "TROUGH 3RD", 54: "TROUGH 4TH", 55: "TROUGH 5TH", 56: "LEFT TROUGH", 57: "TROUGH JAM", 58: "''SEA ''STANDUP",
	61: "LEFT CHEEK", 62: "RIGHT CHEEK", 63: "ESCALATOR EXIT", 64: "ANIMAL DOLPHIN", 65: "ANIMAL EAGLE", 66: "ANIMAL LEOPARD", 67: "ANIMAL PANDA", 68: "ANIMAL RHINO",
	71: "POPEYE ''P1''", 72: "POPEYE ''O''", 73: "POPEYE ''P2''", 74: "LEFT OUTLANE", 75: "LEFT FLIP. LANE", 76: "LEFT SLINGSHOT", 77: "RIGHT SLINGSHOT", 78: "RIGHT FLIP. LANE",
	81: "UP. EXIT TO WHEEL", 82: "UPPER RAMP LEFT", 83: "UPPER RAMP RIGHT", 84: "ANIMAL JACKPOT", 85: "RIGHT OUTLANE", 86: "SHOOTER LANE", 87: "LOCKUP KICKER", 88: "UPPER SHOT EXIT",
}
# The switches that the ROM reads as closed while public is 0.
OPTOS = (31, 32, 33, 34, 35, 36, 37, 46, 47, 48, 51, 52, 53, 54, 55, 56, 57, 81, 82, 83)
# Public address of the end-of-stroke contact, and of the button after it -> number, its name once the button is held, outputs of the button.
FLIPPER_COLUMN = {111: ("F1", "R. FLIPPER EOS.", "BLK-GRN", (45, 46)), 113: ("F3", "L. FLIPPER EOS.", "BLK-BLU", (47, 48)), 115: ("F5", "UR. FLIPPER EOS.", "BLK-VIO", (33, 34)), 117: ("F7", "UL. FLIPPER EOS.", "BLK-GRY", (35, 36))}
COILS = {1: "RIGHT POPPER", 2: "LEFT POPPER", 3: "BALL SHOOTER", 4: "ANIMAL DIVERTER", 5: "TROUGH COIL", 6: "LOCKUP KICKER", 7: "KNOCKER", 8: "ESCALATOR POPPER", 9: "LEFT JET", 10: "RIGHT JET", 11: "CENTER JET",
	12: "LEFT SLINGSHOT", 13: "RIGHT SLINGSHOT", 14: "LEFT GATE", 15: "RIGHT GATE", 16: "LOCKUP RELEASE", 17: "WHEEL MOTOR"}
FLASHERS = {18: "UPPER PLYFLD LFT.", 19: "R. LOOP BKBX. FLIP.", 20: "FIGHT BLUTO", 21: "L. LOOP BKBX. FLIP.", 22: "ANIMAL RAMP (3)", 23: "SKILL WHEEL (2)", 24: "R. POPPER BKBX. E.B.", 26: "RAMP JACKPOT (2)", 27: "LOCK JAW & NOSE", 28: "ESCAL. BKBX.TURTLE"}
LAMPS: dict[int, str] = {
	11: "LEFT LANE", 12: "CENTER LANE", 13: "RIGHT LANE", 14: "FIGHT BLUTO", 15: "RIGHT POPPER CAN", 16: "RIGHT LOOP ARROW", 17: "RIGHT LOOP CAN", 18: "''HAG'' STANDUP",
	21: "ISLAND RHINO", 22: "ISLAND LEOPARD", 23: "ISLAND EAGLE", 24: "ISLAND DOLPHIN", 25: "ITEM CAN OPENER", 26: "ITEM BOTTLE", 27: "ITEM KETCHUP", 28: "ISLAND PANDA",
	31: "LOCK JAW", 32: "NEVERGREEN CO.", 33: "EARTH PAVING CO.", 34: "ESCALATOR ENTER", 35: "POPEYE ''E1''", 36: "POPEYE ''Y''", 37: "POPEYE ''E2''", 38: "ITEM FLOWER",
	41: "SPILLCO OIL CO.", 42: "BLUTONIUM WASTE", 43: "LEFT OUTLANE", 44: "LEFT FLIP. LANE", 45: "RIGHT FLIP. LANE", 46: "SPECIAL", 47: "SHOOT AGAIN", 48: "SAVE OLIVE",
	51: "LEFT LOOP ARROW", 52: "LEFT LOOP CAN", 53: "POPEYE ''P1''", 54: "POPEYE ''O''", 55: "POPEYE ''P2''", 56: "RAMP JACKPOT", 57: "COLLECT ITEM", 58: "LEFT RAMP CAN",
	61: "''SEA'' STANDUP", 62: "ANIMAL DOLPHIN", 63: "INSTANT MULTI", 64: "LEFT POPPER CAN", 65: "LEFT CHEEK", 66: "RIGHT CHEEK", 67: "ANIMAL PANDA", 68: "ANIMAL LEOPARD",
	71: "BACKBOX TAIL", 72: "BACKBOX STAR", 73: "ANIMAL RHINO", 74: "BACKBOX RIGHT", 75: "ANIMAL EAGLE", 76: "UPPER RAMP LEFT", 77: "UPPER RAMP CNTR.", 78: "UPPER RAMP RIGHT",
	81: "UPPER EXTRA BALL", 82: "WIMPY 2X WHEEL", 83: "TWO BANK UPPER", 84: "TWO BANK LOWER", 85: "ANIMAL JACKPOT", 86: "BUY IN", 87: "LAUNCH BUTTON", 88: "START BUTTON",
}
# What the other ROMs call something else: run prefix -> channel, address -> name.
DIFFERENT = {"lx4": {}, "la4": {}, "pa3": {("switch", 66): "ANIMAL TIGER", ("lamp", 27): "ITEM KATSUP", ("lamp", 48): "RESCUE OLIVE"}}
# T.6: public string -> name, wires, playfield pins, backbox pins, fuse, driver.
STRINGS = (
	("LEFT PLAYFIELD", "WHT-BRN BRN", "P.F. J120-7 120-1", "B.B. J121-7 121-1", "F110 5 AMP S.B.", "DRIVER Q18"),
	("RIGHT PLAYFIELD", "WHT-ORN ORN", "P.F. J120-8 120-2", "B.B. J121-8 121-2", "F109 5 AMP S.B.", "DRIVER Q10"),
	("BACKBOX GENERAL", "WHT-YEL YEL", "P.F. J120-9 120-3", "B.B. J121-9 121-3", "F108 5 AMP S.B.", "DRIVER Q14"),
	("BACKBOX TITLE", "WHT-GRN GRN", "P.F. J120-10 120-5", "B.B. J121-10 121-5", "F107 5 AMP S.B.", "DRIVER Q16"),
	("UPPER PLAYFIELD", "WHT-VIO VIO", "P.F. J120-11 120-6", "B.B. J121-11 121-6", "F106 5 AMP S.B.", "DRIVER Q12"),
)
# T.12: name, control wire, supply wire, outputs that the coil's steps move.
FLIPPER_COILS = (("R. FLIP. POWER", "BLU-VIO BLU-YEL", {45, 46}), ("R. FLIP. HOLD", "ORN-GRN BLU-YEL", {46}), ("L. FLIP. POWER", "BLU-GRY GRY-YEL", {47, 48}), ("L. FLIP. HOLD", "ORN-BLU GRY-YEL", {48}),
	("U.R. FLIP. POWER", "BLK-YEL BLU-YEL", {33, 34}), ("U.R. FLIP. HOLD", "ORN-VIO BLU-YEL", {34}), ("U.L. FLIP. POWER", "BLK-BLU GRY-YEL", {35, 36}), ("U.L. FLIP. HOLD", "ORN-GRY GRY-YEL", {36}))
# Frames in the large fonts: snapshot -> digest, what the frame says. The awards are keyed by the levels of 46, 47 and 48.
AWARDS = {
	"000": ("award frame 1", "d81520114aaecc6ca4a5cf1b37bc01fcf073eaa3ddb6f91d5cd2139f353ae66b", "10,000,000"),
	"100": ("award frame 1", "0301ffbacc7af2027428a93f846b2dac5c8272205eb443415ee3f4ee55bc980f", "SPOT ANIMAL"),
	"010": ("award frame 1", "4ddd98fcfe537b5f556f41080314b943ca751d768ab330dd3ec7bee8983542ba", "LOCK LIT"),
	"110": ("award frame 1", "dcd5ac868842d5f817c9ca27f17946c64b0958fc314999f97eb00e377086fe97", "2,000,000"),
	"001": ("award frame 1", "26f3b328b96c3b70d2ade8f6176e63dceb9d9170960c4c25a9eee57417bc2afe", "LITE SPINACH"),
	"101": ("award frame 4", "cb2fe9fc02dc4f0443efeb984f975ad4bc93e883917484e6c0023c31c11f7844", "GET ITEMS TO LIGHT INSTANT MULTIBALL"),
	"011": ("award frame 1", "2861d799316e5963c49a71ec95b6b6e5084b74438729bee241ff9483fa5d4680", "O Y L"),
	"111": ("award frame 1", "cdaf9d914272d50dd0a7697ae608c22c6ec98340d0d841f2d2dd1851c719a130", "100,000"),
}
WHEEL_FRAMES = {
	"before the buttons": ("4846583c312c3803d1f6a1a90fc1b6a5d4e97f3b98630bb253a990276a30b236", "HOLD FLIPPER BUTTONS TO START WHEEL"),
	"optos 46, 47, 48 at 0 0 0": ("18eec5927a01c414c71ecfb14c818b3c0345577addb1830417e40a7eb5b5cdaa", "marked: OPTO 1, OPTO 2, OPTO 3, WHEEL EXIT"),
	"optos 46, 47, 48 at 1 0 0": ("8c0f77cde8db33250fc3a45031d1dde8777a7b7a05743d3c6d09fc8c818cc847", "marked: OPTO 2, OPTO 3, WHEEL EXIT"),
	"optos 46, 47, 48 at 0 1 0": ("2626292b9f1d17887cb3846581043f8f58754f24d4ef68b86d967bdf7b1e2af1", "marked: OPTO 1, OPTO 3, WHEEL EXIT"),
	"optos 46, 47, 48 at 1 1 0": ("2a998c1793bbfd59ff36a4d5b64cb730c0d1363f6585ce1e5f4aec844277bf60", "marked: OPTO 3, WHEEL EXIT"),
	"optos 46, 47, 48 at 0 0 1": ("5e463a4fd023d6ce8f9ea8fbd903f947d5f05768b6a6f27bc016b629ce17720d", "marked: OPTO 1, OPTO 2, WHEEL EXIT"),
	"optos 46, 47, 48 at 1 0 1": ("a1c072b16a8c08db5fa30841c67cc5b8903758eec5db8c0d4cedb54817a00c13", "marked: OPTO 2, WHEEL EXIT"),
	"optos 46, 47, 48 at 0 1 1": ("becc6e9cbbc52fe1d2212022bc02beae3a21aa87688430429300296952df8955", "marked: OPTO 1, WHEEL EXIT"),
	"optos 46, 47, 48 at 1 1 1": ("09dc08633a0f48d9814eae5c6b65bec6366dfa7301c8e2c5842c1ee3ad061d99", "marked: WHEEL EXIT"),
}
LOCKUP_FRAMES = {
	"Enter (first option)": ("a843c3ea29c2b9b6239c9184f84099d4bea4ee1b29e6c5657a84af462f82fe3b", "INSERT BALL, BALL COUNT: 0"),
	"lockup switch 43 closed": ("a33ea8b9d0edc2422abf68024d62f0978d0ec63d572fc6b02849898b29d4cd4b", "UPPER marked, BALL COUNT: 1"),
	"lockup switch 44 closed": ("a843c3ea29c2b9b6239c9184f84099d4bea4ee1b29e6c5657a84af462f82fe3b", "nothing marked, BALL COUNT: 0"),
	"lockup switch 45 closed": ("5cd761b8a0db8cad66d467ae0435ca9bf70262236c52d99d7deeab22d6cf9bb6", "LOWER marked, BALL COUNT: 1"),
	"lockup switch 87 closed": ("60d54a63b3cd52d8e34b81fc05842699e52c9647db71f8d83904d1c23be29990", "TEST PASSED"),
}


def switch_rows(run: Run, names: dict[int, str] = SWITCHES) -> list[dict[str, Any]]:
	rows = []
	for address, name in names.items():
		closing = 0 if address == 24 else 1
		seen, number, pair = run.lines(f"{address} -> {closing}")
		require((seen, number) == (name, f"T.1 LAST SW. {address}"), f"{address} is named {name}, not {seen}, {number}")
		row, column = address % 10 - 1, address // 10 - 1
		require(pair == f"WHT-{SWITCH_ROWS[row]} GRN-{COLUMNS[column]}", f"wires of {address}: {pair}")
		if address not in (22, 24):
			require(run.lines(f"{address} -> {1 - closing}")[0] == "SWITCH EDGES", f"{address} is unnamed again")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
	for address, (number, name, wire, outputs) in FLIPPER_COLUMN.items():
		require(run.lines(f"{address} -> 1") == ("SWITCH EDGES", f"T.1 LAST SW. {number}", f"{wire} BLK") and not run.moved(f"{address} -> 1"), f"a write to {address} names nothing")
		require(held_name(run, f"{address + 1} -> 1") == name and set(run.moved(f"{address + 1} -> 1")) == set(outputs), f"{address + 1} moves {outputs} and the ROM sees {name}")
		rows.append({"address": address, "name": None, "wires": wires(wire)})
		rows.append({"address": address + 1, "name": None, "wires": None, "seen_as": f"{number} {name}"})
	return rows


def held_name(run: Run, label: str) -> str:
	"""The first line right of the switch grid, whose frame is open to the text in these screens."""
	raster = run.raster(one(run.data["snapshots"], label))
	body = bytearray(pixels(raster))
	for start in range(0, len(body), WIDTH):
		body[start:start + 33] = bytes(33)
	return read_lines(raster[:len(raster) - len(body)] + bytes(body), run.glyphs)[0]


def level_note(run: Run) -> str:
	seen = set()
	for label in run.labels("closed switches"):
		raster = run.raster(one(run.data["snapshots"], label))
		try:
			name, number, _ = read_lines(raster, run.glyphs)
		except ValueError:
			continue  # A frame between two names.
		address = int(number.rsplit(" ", 1)[1])
		require(name in ("", SWITCHES[address]), f"{address} is named {name}")
		seen |= {address} if name else set()
	require(seen == {24, *OPTOS} - {82, 83}, f"closed at rest: {sorted(seen)}")
	return ("T.2 SWITCH LEVELS lists the closed switches one after another. With every public input at 0, and 24 at 1, it lists 24, 31 to 37, 46 to 48, 51 to 57 and 81; the run ends before 82 and 83 would follow. The contacts of the light barriers are closed while public is 0.")


def sweep_rows(run: Run, test: str, names: dict[int, str]) -> list[dict[str, Any]]:
	"""Each step of T.4 or T.5: the name, the wires and the one public output that pulses with it."""
	rows = []
	for step, (address, name) in enumerate(names.items()):
		labels = [label for label in run.labels(f"{test} step {step}") if label.split(",")[0] == f"{test} step {step}"]
		shown = [run.lines(label) for label in labels]
		require({line[0] for line in shown} - {""} == {name}, f"{test} {address} is named {name}")
		require({line[1] for line in shown} <= {f"{test} {address:02} REPEAT", f"{test} REPEAT"}, f"{test} {address} shows its number")
		[pair] = {line[2] for line in shown}
		pulses = {number for label in labels for number in run.moved(label)}
		require(pulses == {address}, f"{test} {address} pulses {sorted(pulses)}")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
	return rows


def lamp_rows(run: Run, names: dict[int, str] = LAMPS) -> list[dict[str, Any]]:
	rows = []
	for step, (address, name) in enumerate(names.items()):
		labels = [label for label in run.labels(f"T.8 step {step}") if label.split(",")[0] == f"T.8 step {step}"]
		shown, lit = [run.lines(label) for label in labels], set().union(*(run.active(label) for label in labels))
		require({line[0] for line in shown} - {""} == {name}, f"lamp {address} is named {name}")
		require(all(line[1].endswith(f"LAMP {address}") for line in shown) and lit == {address}, f"lamp {address} blinks {sorted(lit)}")
		[pair] = {line[2] for line in shown}
		row, column = address % 10 - 1, address // 10 - 1
		require(pair == f"RED-{LAMP_ROWS[row]} YEL-{LAMP_COLUMNS[column]}", f"wires of lamp {address}: {pair}")
		rows.append({"address": address, "name": name})
	return rows


def alone(test: Run) -> None:
	single = [s["active_gis"] for s in test.data["snapshots"] if s["label"].startswith("T.6 step") and len(s["active_gis"]) == 1]
	require({g for gis in single for g in gis} == {0, 1, 2, 3, 4}, "T.6 lights each string alone")


def string_rows(test: Run, information: Run) -> list[dict[str, Any]]:
	rows = []
	for address, (name, *screens) in enumerate(STRINGS):
		n = address + 1
		for label, text in zip((f"Start on string {n} (wires)", *(f"string {n}, Up (screen {k})" for k in range(2, 6))), screens, strict=True):
			require(information.lines(label)[:2] == (name, text), f"string {address}: {label}")
			require(information.active(label, "gis") == {address}, f"only string {address} is lit")
		rows.append({"address": address, "name": name, "screens": screens})
	alone(test)
	return rows


def flipper_coil_rows(run: Run) -> list[dict[str, Any]]:
	rows, order = [], [s["label"] for s in run.data["steps"]]
	for number, (name, pair, outputs) in enumerate(FLIPPER_COILS, 1):
		shown = [run.lines(label) for label in (f"flipper coil {number}", f"flipper coil {number}, later")] + ([run.lines(f"Up (flipper coil {number})")] if number > 1 else [run.lines("Up (flipper coil 9)")])
		require({line[0] for line in shown} - {""} == {name} and {line[2] for line in shown} == {pair}, f"flipper coil {number} is {name}, {pair}")
		# A pulse can begin with the step that selects the coil and end with the step that leaves it.
		own = {n for label in (f"flipper coil {number}", f"flipper coil {number}, later") for n in run.moved(label)}
		require(own <= outputs, f"{name} moves {sorted(own)}")
		rows.append({"number": number, "name": name, "wires": wires(pair), "moves": sorted(outputs)})
	require(order[-1] == "Up (flipper coil 9)", "the test has eight coils")
	return rows


def pinned(run: Run, frames: dict[str, tuple[str, str]]) -> dict[str, str]:
	for label, (digest, _) in frames.items():
		require(hashlib.sha256(run.raster(one(run.data["snapshots"], label))).hexdigest() == digest, f"frame of {label!r}")
	return {label: text for label, (_, text) in frames.items()}


def wheel_test_note(run: Run) -> str:
	shown = pinned(run, WHEEL_FRAMES)
	require(run.moved("left flipper button 114 held").get(17) == [1], "both buttons start the motor")
	return ("T.14 WHEEL TEST. Motor 17 starts while 112 and 114 are held. The display marks each light barrier whose public input is 0: OPTO 1 is 46, OPTO 2 is 47, OPTO 3 is 48, WHEEL EXIT is 37. Frames: " + json.dumps(shown, separators=(",", ":")))


def awards_note(runs: dict[str, Run]) -> str:
	for code, (label, digest, _) in AWARDS.items():
		run = runs[f"wheel-{code}"]
		pinned(run, {label: (digest, "")})
		drop = f"ball drops through the wheel exit opto 37, wheel code {code}"
		require(run.moved(drop).get(17) == [0], f"37 stops the motor at code {code}")
		require({n: int(c) for n, c in zip((46, 47, 48), code)} == {n: held(run, n, drop) for n in (46, 47, 48)}, f"code {code} is on the inputs")
	return ("Eight games in which the first ball leaves the wheel at each of the eight codes. The levels of 46, 47 and 48 when 37 is broken, and what the display then shows: " + json.dumps({code: text for code, (_, _, text) in AWARDS.items()}, separators=(",", ":"))
		+ ". 37 stops the motor each time.")


def held(run: Run, switch: int, before: str) -> int:
	"""The level last written to a switch before a step."""
	level = 0
	for step in run.data["steps"]:
		if step["label"] == before:
			return level
		if step.get("switch") == switch and "state" in step and step["state"] is not None:
			level = step["state"]
	raise ValueError(before)


def lockup_note(run: Run) -> str:
	shown = pinned(run, LOCKUP_FRAMES)
	return "T.15 LOCKUP TEST, first option, the switches closed one at a time. 43 marks UPPER, 45 marks LOWER, 44 alone marks nothing, 87 ends the test. Frames: " + json.dumps(shown, separators=(",", ":"))


BUTTONS = {"lower right": (112, {45, 46}), "lower left": (114, {47, 48}), "upper right": (116, {33, 34}), "upper left": (118, {35, 36})}


def flippers_note(run: Run, upper: Run) -> str:
	for side, (n, outputs) in BUTTONS.items():
		for when in ("in attract mode", "after the tilt"):
			require(not run.moved(f"{side} flipper button {n} {when}"), f"{n} {when}")
		lower = side.startswith("lower")
		require(run.moved(f"{side} flipper button {n} in play") == (dict.fromkeys(outputs, [1, 0]) if lower else {}), f"{n} in play")
		above, back = upper.moved(f"{side} flipper button {n} with the ball on the upper playfield"), upper.moved(f"{side} flipper button {n} with the ball back on the main playfield")
		require({k: above.get(k) for k in outputs} == dict.fromkeys(outputs, [1, 0]), f"{n} with the ball above")
		require(outputs <= set(back) if lower else not {33, 34, 35, 36} & set(back), f"{n} with the ball back")
	require(run.moved("trough coil 5 fires for the first ball").get(31) == [1] and run.moved("plumb-bob tilt 14, 3") == {31: [0]}, "31 follows the game")
	return ("Two games. 31 comes on with the first serve and goes off at the third closure of 14. In attract mode and after the tilt no button moves a flipper output. In play 112 moves 45 and 46, and 114 moves 47 and 48. "
		"116 moves 33 and 34, and 118 moves 35 and 36, only while the ball is on the upper playfield: after 36, coil 8 and 63, until 81 and 37.")


ANSWERS = {"left slingshot 76": 12, "right slingshot 77": 13, "left jet 16": 9, "right jet 17": 10, "center jet 18": 11}
LOOP_FLASHES = {22, 23, 24, 28}


def ball_note(run: Run) -> str:
	first = run.moved("trough coil 5 fires for the first ball")
	require({n: first.get(n) for n in (5, 17, 31)} == {5: [1], 17: [1], 31: [1]}, "the serve starts 5, 17 and 31")
	launches = [s for s in run.data["steps"] if s["label"] == "ball launch button 23 pressed until the ball shooter coil 3 fires"]
	require(len(launches) == 2 and all({"number": 3, "states": [1, 0]}.items() <= next(i for i in s["transitions"]["solenoids"] if i["number"] == 3).items() for s in launches), "23 fires 3")
	require(run.moved("ball drops through the wheel exit opto 37, wheel code 000").get(17) == [0], "37 stops 17")
	for label, coil in ANSWERS.items():
		require({n: states for n, states in run.moved(label).items() if n < 18} == {coil: [1, 0]}, f"{label} fires {coil}")
	require(run.moved("right popper coil 1 fires").get(1) == [1] and run.moved("escalator popper coil 8 fires").get(8) == [1], "32 fires 1 and 36 fires 8")
	for label in ("left loop 25, loop complete", "right loop opto 33, loop complete"):
		require(set(run.moved(label)) == LOOP_FLASHES, f"{label} flashes")
	require({18, 20} <= set(run.moved("target 38")) and 22 in run.moved("ramp entrance 34") and LOOP_FLASHES == set(run.moved("ramp completion 35")), "the flashers of 38, 34 and 35")
	require(run.moved("upper exit to the wheel 81") == {17: [1]} and run.moved("ball drops through the wheel exit opto 37, wheel code 001") == {17: [0]}, "81 starts 17 and 37 stops it")
	search = {1, 2, 4, 6, 8, 9, 10, 11, 12, 13, 16}
	require(run.moved("trough coil 5 fires for the second ball").get(5) == [1], "a drained ball is served again")
	idle = [s for s in run.data["steps"] if s["label"] == "ball saver time runs out"]
	require(len(idle) == 2 and {item["number"] for item in idle[0]["transitions"]["solenoids"]} == search, "the ball search")
	return ("One ball by direct switch writes, six balls in the trough. 5 serves the ball, and the wheel motor 17 and 31 come on with it. The button 23 fires 3, and 37 stops 17. 76 and 77 fire 12 and 13; 16, 17 and 18 fire 9, 10 and 11; 32 fires 1 and 36 fires 8. "
		"Both directions of the loop, 33 then 25 and 25 then 33, flash 22, 23, 24 and 28, and so does 35 after 34. 38 completes the targets 38 and 58 in any order and flashes 18 and 20. 81 starts 17 and 37 stops it. "
		"After a long time without a switch the ROM searches the ball with 1, 2, 4, 6, 8 to 13 and 16. When 56 closes again, 5 serves the next ball.")


def gates_note(run: Run, animals: Run) -> str:
	require(run.moved("left loop 25, no animal selected").get(15) == [1] and run.moved("left loop 25, animal selected") == {15: [1]}, "25 opens 15")
	require(run.moved("right loop opto 33").get(15) == [0] and run.moved("right loop opto 33, loop complete").get(15) == [0], "33 closes 15")
	require(not run.moved("right loop opto 33, no animal selected"), "the first 33 opened no gate")
	opened = [s for s in animals.data["steps"] if s["label"] == "right loop opto 33"]
	closed = [s for s in animals.data["steps"] if s["label"] == "left loop 25, loop complete"]
	state = lambda step: {item["number"]: item["states"] for item in step["transitions"]["solenoids"]}.get(14)
	require(len(opened) == len(closed) == 5 and all(state(s) == [1] for s in opened) and all(state(s) == [0] for s in closed), "33 opens 14 and 25 closes it")
	return ("Loops by direct switch writes. A ball that enters at 25 opens the right gate, 15, until 33 is reached. A ball that enters at 33 opens the left gate, 14, until 25 is reached; five loops show it. "
		"Only the first 33 of one game, soon after a 75, opened no gate.")


def animal_note(run: Run) -> str:
	pops = [s for s in run.data["steps"] if s["label"] == "left popper coil 2 fires"]
	kicks = [s for s in run.data["steps"] if s["label"] == "left flipper button 114 kicks the ball"]
	moved = lambda s: {item["number"]: item["states"][0] for item in s["transitions"]["solenoids"]}
	require(len(pops) == 5 and all(moved(s).get(2) == 1 for s in pops), "31 fires 2")
	require(len(kicks) == 5 and all(moved(s).get(4) == 1 and {47, 48} <= set(moved(s)) for s in kicks), "114 fires 4 with the flipper")
	require(run.moved("left flipper button 114").get(4) == [1], "114 fires 4 after 84")
	return ("Each ball on 31 is thrown by 2 onto the animal ramp, and the left flipper button 114 then fires 4 together with the flipper. The five animal switches 68, 67, 66, 65 and 64 were closed in turn, each followed by a loop. "
		"After a ball on the upper playfield has crossed 84, 114 fires 4 as well.")


def lock_note(run: Run) -> str:
	events = [(s["label"], {item["number"]: item["states"] for item in s["transitions"]["solenoids"]}) for s in run.data["steps"]]
	moved = lambda label: [m for name, m in events if name == label]
	require(run.moved("trough coil 5 fires for the second ball").get(5) == [1], "a locked ball brings the next one")
	require(16 in run.moved("third ball locked, lockup switch 43 closed"), "the third ball starts the release")
	for ball in (1, 2, 3):
		require(any(1 in m.get(16, []) for m in moved(f"lockup release coil 16 fires, ball {ball}")) and moved(f"lockup kicker coil 6 fires, ball {ball}")[0].get(6) == [1], f"16 and 6 release ball {ball}")
	require(1 in run.moved("ramp completion 35, jackpot").get(27, []), "the jackpot flashes 27")
	return ("61 and 62 twice light the lock. The first ball in the lock closes 45, the second 44 and the third 43; after the first and the second the ROM serves another ball with 5. With the third, 16 releases the balls one at a time to 87, and 6 kicks each of them out. "
		"Then 34 and 35 score the jackpot, which flashes 27.")


def variant_note(folder: Path, glyphs: dict[str, str]) -> str:
	found = {}
	for name, digest in VARIANT_RUNS.items():
		prefix, _, test = name.partition("-")
		if sha(folder / f"{name}-run.json") != digest:
			raise ValueError(f"raw run drift: {name}")
		run = Run(folder, name, glyphs)
		if (run.data["failure"], run.data["game"], run.data["library_sha256"], run.data["handle_mechanics"], run.data["scenario"]["sha256"]) != (None, f"pop_{prefix}", LIBRARY, 0, RUNS[test][1]):
			raise ValueError(f"invalid run parameters: {name}")
		names = lambda channel, usual: {n: DIFFERENT[prefix].get((channel, n), text) for n, text in usual.items()}
		if test == "switch-edges":
			switch_rows(run, names("switch", SWITCHES))
		elif test == "solenoid-test":
			sweep_rows(run, "T.4", COILS)
		elif test == "flasher-test":
			sweep_rows(run, "T.5", FLASHERS)
		elif test == "single-lamps":
			lamp_rows(run, names("lamp", LAMPS))
		else:
			alone(run)
		found[name] = digest
	return ("T.1, T.4, T.5, T.6 and T.8 of pop_lx4, pop_la4 and pop_pa3, with the scenarios of pop_lx5. LX-4 and LA-4 name and wire every address as LX-5 does. PA-3 calls switch 66 ANIMAL TIGER, lamp 27 ITEM KATSUP and lamp 48 RESCUE OLIVE, and is otherwise equal. "
		"ROM archives: " + json.dumps({name: digest for name, digest in ROMS.items() if name != GAME}, separators=(",", ":")) + ". Raw runs: " + json.dumps(found, separators=(",", ":")))


def build(review_root: Path) -> dict[str, Any]:
	folder, glyphs = review_root / HARNESS, load_glyphs() | GLYPHS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	for name, (digest, scenario_digest) in RUNS.items():
		scenario = SCENARIOS / f"popeye-saves-the-earth-{name}.json"
		if sha(folder / f"{name}-run.json") != digest or sha(ROOT / scenario) != scenario_digest:
			raise ValueError(f"raw run or scenario drift: {name}")
		run = runs[name] = Run(folder, name, glyphs)
		data = run.data
		if (data["failure"], data["game"], data["library_sha256"], data["handle_mechanics"], data["scenario"]["sha256"]) != (None, GAME, LIBRARY, 0, scenario_digest):
			raise ValueError(f"invalid run parameters: {name}")
		raw.append({"name": name, "sha256": digest, "self_test_pulses": sum(s.get("pulses", 1) for s in data["steps"] if s.get("switch") == 8 and s["type"].startswith("pulse")),
			"scenario_path": scenario.as_posix(), "scenario_sha256": scenario_digest, "action_count": data["scenario"]["action_count"], "snapshot_count": len(data["snapshots"]),
			"watch_switches": data["watch_switches"], "initial_switches": data["initial_switches"], "retained_from": f"external:pinmame-review-artifacts/{HARNESS}/{name}-run.json",
			"nvram_initialization": "Empty state; the ROM restores its factory settings at power-on."})
	dump = lambda rows: json.dumps(rows, separators=(",", ":"))
	named = "A name and a pulse do not prove that a load is fitted, nor where it is."
	writes = "Switch writes stand in for the ball. An output that stayed still is not proved unused."
	notes = {
		"switch-edges": {"note": "T.1 SWITCH EDGES, the name and wires that each public switch shows when it closes: " + dump(switch_rows(runs["switch-edges"])),
			"limitation": "A write to the end-of-stroke addresses 111, 113, 115 and 117 shows the number and the wire but no name. The name appears while the button after it is held, when PinMAME moves the coil."},
		"switch-levels": {"note": level_note(runs["switch-levels"]), "limitation": "The list shows what the ROM reads, not how a contact is built."},
		"solenoid-test": {"note": "T.4 SOLENOID TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["solenoid-test"], "T.4", COILS)), "limitation": named},
		"flasher-test": {"note": "T.5 FLASHER TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["flasher-test"], "T.5", FLASHERS)), "limitation": named + " The test skips 25."},
		"gi-test": {"note": "T.6 GENERAL ILLUMINATION in run mode: all strings at each brightness, then each of the public strings 0 to 4 alone.", "limitation": "The run shows the strings, not their bulbs."},
		"gi-information": {"note": "T.6 information screens, the wires, playfield and backbox pins, fuse and driver of each public string while it alone is lit: " + dump(string_rows(runs["gi-test"], runs["gi-information"])),
			"limitation": "The ROM prints one fixed set of pins for both connectors of every string; it does not know which one this game plugs in."},
		"single-lamps": {"note": "T.8 SINGLE LAMPS, the one public lamp that blinks with each name: " + dump(lamp_rows(runs["single-lamps"])), "limitation": "A name does not say where the bulb is."},
		"flipper-coil-test": {"note": "T.12 FLIPPER COIL TEST, name, wires and the public outputs that move: " + dump(flipper_coil_rows(runs["flipper-coil-test"])), "limitation": "PinMAME moves the hold output together with the power output."},
		"wheel-test": {"note": wheel_test_note(runs["wheel-test"]), "limitation": "The scenario writes the code; nothing turned."},
		"wheel-awards": {"note": awards_note(runs), "limitation": "First ball of a game with factory settings. Which hole stands under the ball at which code is a matter of the wheel, not of the ROM."},
		"lockup-test": {"note": lockup_note(runs["lockup-test"]), "limitation": "One ball at a time, as the test asks."},
		"flippers-in-play": {"note": flippers_note(runs["flippers-in-play"], runs["upper-flippers"]), "limitation": "Covers flippers-in-play and upper-flippers."},
		"ball-in-play": {"note": ball_note(runs["ball-in-play"]), "limitation": writes},
		"loop-gates": {"note": gates_note(runs["loop-gates"], runs["animal-ramp"]), "limitation": "The run does not explain the exception."},
		"animal-ramp": {"note": animal_note(runs["animal-ramp"]), "limitation": writes},
		"lock-multiball": {"note": lock_note(runs["lock-multiball"]), "limitation": writes},
		"other-roms": {"note": variant_note(folder, glyphs), "limitation": "The two versions with the changed lamp routine, pop_dx5 and pop_pa4, were not run."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.popeye-saves-the-earth.1994"], "driver_ids": list(ROMS), "extractor": {"id": "tools/popeye_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and ROM sets from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROMS[GAME],
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game pop_lx5 --rom-path <read-only-roms> --work-dir <fresh-state> --scenario <committed-scenario> --dmd-dir <frames> --output <external-run.json>",
			"raw_runs": raw, "observations": {"service_language": "English", "runs": notes}},
	}


def validate_compact(document: dict[str, Any]) -> None:
	"""Check the core of the compact file when the raw runs are not at hand."""
	if document["source"]["sha256"] != MANIFEST or document["runtime"]["game"] != GAME:
		raise ValueError("wrong compact source or driver")
	if {row["address"]: row["name"] for row in rows_of(document, "switch-edges") if row["address"] < 100} != SWITCHES:
		raise ValueError("compact switch names differ")
	for run, names in (("solenoid-test", COILS), ("flasher-test", FLASHERS), ("single-lamps", LAMPS)):
		if {row["address"]: row["name"] for row in rows_of(document, run)} != names:
			raise ValueError(f"compact {run} names differ")
	if [(row["name"], *row["screens"]) for row in rows_of(document, "gi-information")] != list(STRINGS):
		raise ValueError("compact illumination screens differ")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not review:
		if args.write:
			raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is needed to write")
		validate_compact(json.loads(OUT.read_bytes()))
		return
	document = build(Path(review))
	validate_compact(document)
	if args.write:
		write_json(OUT, document)
	elif OUT.read_bytes() != canonical_bytes(document):
		raise SystemExit("Popeye Saves the Earth runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

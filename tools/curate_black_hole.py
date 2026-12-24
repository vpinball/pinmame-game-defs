"""Curate the physical Gottlieb Black Hole (1981) machine definition.

The builder is side-effect free and deterministic: every reviewed label, wiring detail and table
coordinate is a literal here, and every picture reading is in the two seeds it evaluates, so regeneration
reproduces the canonical definition, its pinned seed, the knowledge note (from its seed) and the spatial
report byte for byte without reading the external evidence roots. ``--check`` refuses drift, and
``--regenerate`` is the only path that writes them. It does not replace an existing record that differs.

Black Hole is game #668 on Gottlieb System 80 (``GEN_GTS80``), the first System 80 machine in this
repository, and its controller contract is the new ``pinmame.gts80`` profile. Most of its playfield
mechanisms are not solenoid drivers at all: System 80 has nine solenoid drivers, and Black Hole runs
its two hole kickers, both ball gates, the ball lift, the re-entry gate and the U/L relays that switch
the flippers and illumination between the two playfields from lamp drivers (public lamps 8 and
12-18). The pop bumpers, kicking rubbers, kicking target and six flippers are fired by their own
switches and are not controller outputs.

Evidence priority actually applied here, in the runbook's order:

1. The retained known-working VPX table by cyberpez (v1.1) for runtime bindings and the lamp-driven
   device callbacks, except where it is demonstrably defective (it binds the upper pop-bumper caps to
   lamp 2, the coin lockout coil, and pulses drop-target switches instead of holding them).
2. The Black Hole instruction manual (two retained scans: Scribd document 223467608, complete, with each
   fold-out sheet on two pages; idoc.pub jlk9z9rz1545, sharper but ending at page 28) for wiring, fitment
   and behaviour.
3. Pinned PinMAME source for the System 80 contract.
4. The retained table's geometry and the scans of both boards inside it for coordinates, each compared
   with photographs of real boards and with the manual's two location drawings (black_hole_placements.py).
5. Hash-pinned LibPinMAME harness runs of the ROM's own self tests and of gameplay sequences, which
   settle the solenoid numbering the manual misprints, the switch numbering, the lamp-driven devices'
   addresses, the tilt inputs and the lightbox lamps.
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
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import drawing_callouts
from black_hole_placements import Placements
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text


MACHINE_ID = "gottlieb.black-hole.1981"
STATUS = "author_ready"
PARTIAL_PATH = ROOT / "machines/partial/gottlieb/black-hole-1981.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/gottlieb/black-hole-1981.json"
DEFINITION_PATH = AUTHOR_READY_PATH if STATUS == "author_ready" else PARTIAL_PATH
STALE_DEFINITION_PATH = PARTIAL_PATH if STATUS == "author_ready" else AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools/seeds/gottlieb/black-hole-1981.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/gottlieb/black-hole-1981.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/gottlieb/black-hole-1981.md"
KNOWLEDGE_PATH = "knowledge/gottlieb/black-hole-1981.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/gottlieb/black-hole-1981.md"
PHOTO_SEED = "tools/seeds/gottlieb/black-hole-1981-photos.json"
CALLOUT_SEED = "tools/seeds/gottlieb/black-hole-1981-callouts.json"
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
SCENARIO_DIRECTORY = "tools/harness-scenarios/gts80"
# The sound-only (668A) drivers had their own residual record; the manual documents that build as the
# same machine with the sound board fitted in place of the sound/speech board, so it is folded in here.
RETIRED_ARTIFACTS = (
	ROOT / "machines/partial/gottlieb/black-hole-1981-blkholea.json",
	ROOT / "knowledge/gottlieb/black-hole-1981-blkholea.md",
)

PINMAME_REVISION = "97aa922bf8e4b6970126192ec1ac1fb0305a4f62"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
# The harness runs and the catalog trace stay at 97aa922b; the transport facts that changed since are
# cited at the pinned baseline.
CURRENT_PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CURRENT_PINMAME_COMMITTED = "2026-10-25T20:16:49Z"
CURRENT_CORE_SOURCE = f"pinmame.core.{CURRENT_PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-gts80"
MANUAL_SOURCE = "manual.gottlieb.black-hole.1981.scribd"
MANUAL_IDOC_SOURCE = "manual.gottlieb.black-hole.1981.idoc"
IPDB_SOURCE = "ipdb.307"
VPX_TABLE_SOURCE = "vpx-table.black-hole-cyberpez-1-1"
VPX_SCRIPT_SOURCE = "vpx-script.black-hole-cyberpez-1-1"
VPX_EXTRACTION_SOURCE = "vpx-extraction.black-hole-cyberpez-1-1"
VPM_LIBRARY_SOURCE = "vpm-script-library.sys80-vbs"
SISTER_SCRIPTS_SOURCE = "vpx-script.system-80-sister-tables"

MEASUREMENT_SOURCE = "review.black-hole-photo-measurements"
CALLOUT_SOURCE = "review.black-hole-drawing-callouts"
SOUND_BOARD_SOURCE = "rom.black-hole-sound-only-board"
SOUND_BOARD_LISTING_SHA256 = "05668a33590c765215263088b0a0cbeb70f8ee409ce00b2569ac8090a5218c9a"
TILTED_MACHINE_SOURCE = "forum.black-hole-machine-stuck-in-tilt"

MANUAL_SCRIBD_MANIFEST_SHA256 = "1c65c214173f47a6a800005758b4bd6ac93b08ce12e46a9b186dbefb1ce77c66"
MANUAL_IDOC_MANIFEST_SHA256 = "156cb601d6ffaf8f6c67fbe1cb32b45252231f548c3c9cf452af6de213e1dd43"
IPDB_PAGE_SHA256 = "085657f322406e81a0682ee1886d78e2f0c724e296ddae6b0c53c016737bc64b"
TABLE_SHA256 = "23db54a8c2f3feed3e299c7c64e1cb43a516fd6bba0f55a016dc48c38ce36d3a"
DIRECTB2S_SHA256 = "dfc3b95f49bb45c657dcfa361b2bb57aa3e4407a11bf35a349001bbf4d76c392"
SCRIPT_SHA256 = "9ecdc9f67b2623360335c5ce1e7601ae792a923a6898fe9c60fd11a398530b99"
VPM_SYS80_SHA256 = "5e14a206222039389c220aac40bf410e35fd7c730786bb6686d1b8ab6494de8c"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
VPXTABLE_SCRIPTS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
LIBRARY_SHA256 = "dfcd9f9407dcb4e107d6ea066ceaccdb07333b552cd30fc1bfc491a385a4dead"
ROM_ARCHIVE_SHA256 = {
	"blckhole": "cd3263c830194b541f2eb0480a78fc1456701df5b46b16e65f5fdd0dc1bf4a99",
	"blkhole2": "4005ccb8f1af1626391f8a78ebce8eae4bfd7e5f30a0b5870aa4b89951e456eb",
	"blkholea": "4f3fba6abd4ccf4269ffdcd6e4ef301ac379a85c1907e86d56f8e79900786ca3",
	"blkhole7": "b47132083c1079b586041db79e46fc872830cabfccac363ecdb7c660a9f3c7b6",
	"blkhol7s": "2abcfb17c9a4e06b6bd251d40ba01a1c372bb31da34374150c45d155ddeb265b",
}

EXTRACTION_RELATIVE_PATH = Path("gottlieb/black-hole-1981/extracted-vpxtool/black-hole-gottlieb-1981-vpx-1.1")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("gottlieb/black-hole-1981/extracted-vpxtool/black-hole-gottlieb-1981-vpx-1.1.manifest.json")
EXTRACTION_FILE_COUNT = 1129
EXTRACTION_TOTAL_BYTES = 101152443
EXTRACTION_MANIFEST_SHA256 = "bb3615dd9725e0e98d2d271e8f4eb0c23d5e324e2a5c998913ae1410fc99dc34"
SPATIAL_CANDIDATES_SHA256 = "2df73f13d773f845bd0590ef3e4476bd969860180805457a49deb6cafe16abf4"

TABLE_BOUNDS = "left=0 top=0 right=1116 bottom=2186"
PLAYFIELD_WIDTH = 1116.0
PLAYFIELD_HEIGHT = 2186.0

# Retained harness runs under the working root's runtime-evidence/<RUN_DIRECTORIES[name]>/<name>/:
# name: (game, run.json sha256, scenario file, scenario sha256)
HARNESS_RUNS = {
	"lamp-driver-test": ("blckhole", "06827fad3431e2871bb0d40f61b2d296acecc492646d30d6515474806a9088ec", "black-hole-lamp-driver-test.json", "b4ab36dd6d7a0610895ec8c21f650f88bc3b3f427704117515ffc0d6e807862a"),
	"solenoid-test": ("blckhole", "b1005095ea4d037326ea0cd6c921156e7c94358b82464d74dbe03a6b2e5e103c", "black-hole-solenoid-test.json", "950025d0678543ebf93763033eec601e9d848a79f5b7351046702dabee8058fc"),
	"switch-test-a": ("blckhole", "56f3497216be411509ae3b016ab47584cc7fa91fe729d64158d138a4a4c5079f", "black-hole-switch-test-a.json", "4752b419b0df1a3cf7f439aa4e2531b46c8ed4f0e7401cc514988ead29ac7721"),
	"switch-test-b": ("blckhole", "206a156542eb4b2ef94cd45d2eddc1c263afae3059a9693e0dae3e3305102aa5", "black-hole-switch-test-b.json", "c091e4a0510bf77ea3122128adeb00ff0a669e8c12ca552d71f27330c53f91ac"),
	"switch-test-c": ("blckhole", "c16424834b790555b6a1ddc08b8cb6008fe0568b10ff8815c20b9dbada233071", "black-hole-switch-test-c.json", "3da64bfd48915f3898deef284396973dcd4d193fd4d2f77df58f4f6bf331afaa"),
	"switch-test-d": ("blckhole", "d7de89e9f9fe1f15b34b38600d5e8875768b52cda80899e79d1e2b719f566b21", "black-hole-switch-test-d.json", "5758f08d2c1c42fcfc1a4062bff569c46fe839a027b7cc2650665b823021cfc6"),
	"switch-test-e": ("blckhole", "4b12b4c87a74f249e9e21cd78d150046383495968c1074e5dbe5581604549aea", "black-hole-switch-test-e.json", "499d457df95ad8f36a0183bf8632752d17ece65a901c852740c574738c2a358b"),
	"gameplay-causality": ("blckhole", "9b0bf518d1a18081e5eb7afc76f3e46223aa2283dc15844987b35902e2e47585", "black-hole-gameplay-causality.json", "87db8a4534faa5f7798eb048167eedd92bf67d7abf2e7dff4a20220c8231b0d7"),
	"high-game-to-date": ("blckhole", "ea383e963888982af1a2301f1ba18628fba0d14bd443213542c336665d70872b", "black-hole-high-game-to-date.json", "0e4699165deb613fe38578728f58b39fff612706bc3a9236e81e958ce5c3c837"),
	"tilt-26": ("blckhole", "4bb8c6c77667afe04f2a6ab0a180dca6319881f0260f3313732725b10ec838a7", "black-hole-tilt-26.json", "cfb824b922e5a370f1cbd241cd709b879dd1a639a43381f419865c777346d1df"),
	"tilt-57": ("blckhole", "8c269e900893cbdc74f2fe25d9f3578514d1e2cea6506c22d74a7dce510ecaaa", "black-hole-tilt-57.json", "57346244a673c0d92526d99bba57899028c72f637a99204e31142c95d10955c2"),
	"tilt-77": ("blckhole", "e1ab90f63e79f51e69c07b3715ae950a98c4e97c35ae8c648381c5f778fb8377", "black-hole-tilt-77.json", "e307bbd0cc395665b80b9e20a888f695c5f5214129740ccaaa39f8902c047145"),
	"slam": ("blckhole", "9e97aaa8f3e531c8611648be328411e49c3644716d6a43e332cb7fabd391219e", "black-hole-slam.json", "9024b42d3c7e430082756b6edf2c055268dc1b0e21e94d421ff0148f64abd59d"),
	"reentry-gate": ("blckhole", "2397cd1d72e6641157126be2155ca790ad42fe2d57d50c273f23d98ea42a21d2", "black-hole-reentry-gate.json", "3c714a24e8b8fc9b230b97b6ceb0c9ef6491f301ccaf8f07b017ec97dd39bbca"),
	"blkhole2-service": ("blkhole2", "b7e0d00906ea9253fca4abffb31e69cee73391293484c4012bd4f22c80a07861", "black-hole-blkhole2-service.json", "cc49f77be3a9c87d6b541a7993ab83549b2aa6493bf05850456b6d3e100cd7d5"),
	"blkholea-service": ("blkholea", "fa1267ce56b2afe240dc2a2d9d24cc4866f32cf835f023da3b9715f389f26b57", "black-hole-blkholea-service.json", "a51fd25070d0aea1f432a8402e6bd39b1e3e88deef578b7140aaab3b95df1ac1"),
	"blkhole7-service": ("blkhole7", "84dc32b984e1ea89e40aedad3da7109df8bcce991f9e6d7d4e414b76b1aaa7f0", "black-hole-blkhole7-service.json", "32b99cae4c091edf6d67d831db8fb9bb73cb07ef435c68f140ea076f351dd5fb"),
	"blkhol7s-service": ("blkhol7s", "88763a17f3816185b79f679a5644dff4782ab989f95b8f66cf64b225e11f5cdf", "black-hole-blkhol7s-service.json", "01f069c222dc753b9430ca5e17813c4e4f8844ac961745097528cb7f64e850df"),
}
# (file count, total bytes, manifest.json sha256) of each directory under runtime-evidence, written by
# tools/build_external_evidence_manifest.py. A retained directory is never extended: a later run gets a directory of its own.
RUNTIME_MANIFESTS = {
	"black-hole-1981": (85, 23674680, "aa9cde8eb85149f422ef7594f8ab54f7313f093ac4d362e80590db090862f8f2"),
	"black-hole-1981-reentry-gate": (5, 1280001, "531ff814dc3f5adfbf02a418c23fe98e698629935e151d3652abd4370955eb8f"),
}
RUN_DIRECTORIES = {name: "black-hole-1981-reentry-gate" if name == "reentry-gate" else "black-hole-1981" for name in HARNESS_RUNS}

RUN_SOURCE = {name: f"runtime.black-hole.{name}" for name in HARNESS_RUNS}
SWITCH_TEST_SOURCES = tuple(RUN_SOURCE[f"switch-test-{part}"] for part in "abcde")
VARIANT_SOURCES = tuple(RUN_SOURCE[f"{game}-service"] for game in ("blkhole2", "blkholea", "blkhole7", "blkhol7s"))

SWITCH = "pinmame.input.switch"
DIP = "pinmame.input.dip"
SOLENOID = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
GI = "pinmame.output.gi"


def norm(x: float, y: float) -> tuple[float, float]:
	return round(x / PLAYFIELD_WIDTH, 6), round(y / PLAYFIELD_HEIGHT, 6)


# --- Photographs ---------------------------------------------------------------------------------
# The manifest lists every file with its page, address, size and SHA-256.
PHOTO_DIRECTORY = "by-machine/gottlieb.black-hole.1981/playfield-photos"
PHOTO_MANIFEST_SHA256 = "bd9d78dda2507509e4da0d7e10017027f177a884e93c0ad17c4e211afe200fc9"
CLUB_TOPIC = "https://pinside.com/pinball/forum/topic/black-hole-club-members-only/page"
SALE_AD = "https://pinside.com/pinball/market/classifieds/ad/178586"
SELLER, MEMBER = "Seller of a stripped playfield, Pinside marketplace ad 178586", "Member of the Black Hole club topic on Pinside"
# view or camera of the photograph seed: (source id, page, acquired, attribution)
PHOTOGRAPHS: dict[str, tuple[str, str, str, str]] = {
	"top rear": ("photo.black-hole.stripped-rear", SALE_AD, "2026-12-24T17:14:35Z", SELLER),
	"top middle": ("photo.black-hole.stripped-middle", SALE_AD, "2026-12-24T17:14:37Z", SELLER),
	"top front": ("photo.black-hole.stripped-front", SALE_AD, "2026-12-24T17:14:39Z", SELLER),
	"top whole": ("photo.black-hole.stripped-whole", SALE_AD, "2026-12-24T17:14:33Z", SELLER),
	"under whole": ("photo.black-hole.underside-whole", SALE_AD, "2026-12-24T17:14:42Z", SELLER),
	"under front": ("photo.black-hole.underside-front", SALE_AD, "2026-12-24T17:14:44Z", SELLER),
	"under rear": ("photo.black-hole.underside-rear", SALE_AD, "2026-12-24T17:14:46Z", SELLER),
	"bare rear": ("photo.black-hole.bare-board-rear", f"{CLUB_TOPIC}/26", "2026-12-24T16:50:48Z", MEMBER),
	"bare right": ("photo.black-hole.bare-board-right", f"{CLUB_TOPIC}/26", "2026-12-24T16:50:42Z", MEMBER),
	"lower bare": ("photo.black-hole.bare-lower-board", f"{CLUB_TOPIC}/26", "2026-12-24T16:50:39Z", MEMBER),
	"lower parts": ("photo.black-hole.lower-board-with-parts", f"{CLUB_TOPIC}/23", "2026-12-24T16:49:20Z", MEMBER),
	"under wired": ("photo.black-hole.ipdb-underside", "https://www.ipdb.org/machine.cgi?id=307", "2026-10-09T16:30:00Z", "Contributor to the Internet Pinball Database, image 16 of machine 307"),
	"lower bare 2": ("photo.black-hole.ipdb-lower-board", "https://www.ipdb.org/machine.cgi?id=307", "2026-10-09T16:30:00Z", "Contributor to the Internet Pinball Database, image 20 of machine 307"),
	"through window a": ("photo.black-hole.window-a", f"{CLUB_TOPIC}/8", "2026-12-24T16:41:45Z", MEMBER),
	"through window b": ("photo.black-hole.window-b", f"{CLUB_TOPIC}/6", "2026-12-24T16:40:05Z", MEMBER),
	"through window c": ("photo.black-hole.window-c", f"{CLUB_TOPIC}/10", "2026-12-24T16:42:37Z", MEMBER),
	"through window d": ("photo.black-hole.ipdb-window", "https://www.ipdb.org/machine.cgi?id=307", "2026-10-09T16:30:00Z", "Contributor to the Internet Pinball Database, image 3 of machine 307"),
}
WINDOW_PHOTOS = tuple(source for view, (source, *_) in PHOTOGRAPHS.items() if view.startswith("through window"))
TILTED_MACHINE_PHOTO = "forum_7158273_b2557ab5df2a.jpg"
TILTED_MACHINE_PHOTO_SHA256 = "69cbff79b8b937e21591b141ade5959dac6fcc4109838a45ca646fedb803131d"


def photo_images(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	images = {view: record["image"] for view, record in seed["views"].items() if view not in seed["boards"]}
	return images | {view: camera["image"] for view, camera in seed["lower_plane"]["cameras"].items()}


@lru_cache(maxsize=None)
def _seed_places() -> dict[str, Any]:
	return evaluate_places(load_json(ROOT / PHOTO_SEED))


def evaluate_places(seed: dict[str, Any]) -> dict[str, Any]:
	if set(photo_images(seed)) != set(PHOTOGRAPHS):
		raise RuntimeError("the photograph seed and the source records do not name the same photographs")
	return Placements(seed, TABLE_POINTS, (PLAYFIELD_WIDTH, PLAYFIELD_HEIGHT)).evaluate()


# --- Exact centres of the retained table objects used for placements, in table units: triggers, bumpers,
# kickers, spinners, targets and lights at their stored centre, display walls at their drag-point centroid.
# Every other position is measured on a picture.
TABLE_POINTS: dict[str, tuple[float, float]] = {
	"Tri_TopLeft": (569.16003, 278.71503),
	"Tri_TopMid": (642.81604, 278.71503),
	"Tri_TopRight": (725.4, 280.901),
	"Tsw01": (815.5711433333332, 1148.0911333333333),
	"Tsw11": (828.9377833333334, 1201.7138333333332),
	"Tsw21": (843.3465233333333, 1252.5215666666666),
	"Tsw31": (857.8153033333333, 1305.8753666666667),
	"TargetH": (841.32574, 602.7599),
	"TargetO": (853.04376, 653.5844),
	"TargetL2": (867.55176, 704.4089),
	"TargetE": (880.38574, 755.2334),
	"TargetB": (343.1172, 586.39453),
	"TargetL": (368.22717, 539.66876),
	"TargetA": (395.01117, 489.39078),
	"TargetC": (421.7952, 442.93826),
	"TargetK": (448.02118, 398.12527),
	"sw05": (64.52452, 909.88983),
	"Bumper1": (590.92206, 703.3455),
	"Bumper2": (633.33, 478.734),
	"Bumper3": (843.13806, 358.69003),
	"Bumper4": (107.69401, 1461.3411),
	"Spinner1": (87.76, 638.1156),
	"Tri_MidRightLane": (970.5, 689.0),
	"Tri_BlackHole": (225.0, 293.0),
	"Tri_LeftInlane": (868.1085, 1496.317),
	"L3": (514.197, 1883.5123),
	"L7": (144.522, 753.62354),
	"L21": (389.484, 815.92456),
	"L22": (420.87152, 769.3354),
	"L23": (449.32953, 721.1068),
	"L24": (477.92703, 671.23865),
	"L25": (508.47754, 620.82404),
	"L26": (683.82904, 749.1149),
	"L27": (698.75555, 801.30566),
	"L28": (713.403, 852.6767),
	"L29": (728.74805, 904.5942),
	"L30": (424.08002, 903.9111),
	"L31": (481.83304, 904.4575),
	"L32": (540.14404, 905.004),
	"L33": (598.176, 901.72504),
	"L34": (271.18802, 433.92102),
	"L35": (290.71802, 380.364),
	"L36": (315.828, 327.90002),
	"L37": (165.16801, 1121.4181),
	"L38": (197.53201, 1184.812),
	"L39c": (813.28503, 1384.148),
	"L40": (973.15204, 560.70905),
	"L41": (562.46405, 173.787),
	"L42": (639.468, 171.60101),
	"L43": (716.47205, 171.60101),
	"L48": (791.80206, 1176.6145),
	"L49": (804.07806, 1230.1715),
	"L50": (813.564, 1286.461),
	"L51": (828.072, 1340.0181),
	"Credits": (112.1933775, 1919.16115),
	"BallsInPlay": (181.343505, 1918.928925),
	"BonusDisplay": (512.52302, 1647.2118500000001),
}
LOWER_NOTE = (
	"A lower-playfield device. The lower playfield is a second, sloping board under the window, nearer the glass at its front "
	"end than at the backbox end. The coordinate is the device's place on that board seen square to the upper playfield, so a "
	"camera above the machine sees it somewhat elsewhere through the window."
)


# --- Switches -------------------------------------------------------------------------------------
# address: (label, manual name as printed on the matrix sheet, wire, location, switch type, extra note)
UPPER_SWITCHES: dict[int, tuple[str, str, str, str, str, str]] = {
	0: ("Top #1 Rollover", "TOP #1 ROLLOVER", "111", "upper playfield, left of the three top lanes", "leaf", ""),
	1: ("#1 Spot Target", "#1 SPOT TARGET", "344", "upper playfield, right side of the window, top of the four yellow spot targets", "leaf", ""),
	2: ("Right #1 Drop Target \"H\"", "RIGHT #1 DROP TARGET \"H\"", "033", "upper playfield, right drop bank, top target", "leaf", "Through A9J2/A9P2 pin 1."),
	3: ("Left #1 Drop Target \"B\"", "LEFT #1 DROP TARGET \"B\"", "100", "upper playfield, left drop bank, lowest target", "leaf", "Through A9J3/A9P3 pin 1."),
	4: ("Left #4 Drop Target \"C\"", "LEFT #4 DROP TARGET \"C\"", "166", "upper playfield, left drop bank, fourth target from the bottom", "leaf", "Through A9J3/A9P3 pin 4."),
	5: ("Ball Kicker Hole Switch (Upper Capture Hole)", "BALL KICKER HOLE SWITCH", "800", "upper playfield, kick-out hole at the left edge", "leaf", ""),
	6: ("Pop Bumpers (4)", "POP BUMPERS (4)", "855", "upper playfield, the four pop bumpers", "leaf", "One matrix address for all four upper pop bumpers' scoring contacts; each bumper's coil is fired by its own pop bumper driver board, not by the controller."),
	10: ("Top #2 Rollover", "TOP #2 ROLLOVER", "133", "upper playfield, middle of the three top lanes", "leaf", ""),
	11: ("#2 Spot Target", "#2 SPOT TARGET", "355", "upper playfield, right side of the window, second spot target", "leaf", ""),
	12: ("Right #2 Drop Target \"O\"", "RIGHT #2 DROP TARGET \"O\"", "055", "upper playfield, right drop bank, second target", "leaf", "Through A9J2/A9P2 pin 2."),
	13: ("Left #2 Drop Target \"L\"", "LEFT #2 DROP TARGET \"L\"", "122", "upper playfield, left drop bank, second target from the bottom", "leaf", "Through A9J3/A9P3 pin 2."),
	14: ("Left #5 Drop Target \"K\"", "LEFT #5 DROP TARGET \"K\"", "177", "upper playfield, left drop bank, top target", "leaf", "Through A9J3/A9P3 pin 5."),
	15: ("Outhole", "OUTHOLE", "833", "upper playfield, outhole below the flippers", "leaf", "Placed at the middle of the outhole cut-out in the board, over the switch; the location drawing prints SW15 without a leader. The front of the board in a photograph of the underside shows a leaf switch stack at this cut-out."),
	16: ("Left Spinning Target", "LEFT SPINNING TARGET", "811", "upper playfield, spinner in the left lane", "leaf", "The position is the spinner in the retained table; the location drawing prints SW16 at it. No retained photograph shows the part itself."),
	20: ("Top #3 Rollover", "TOP #3 ROLLOVER", "144", "upper playfield, right of the three top lanes", "leaf", ""),
	21: ("#3 Spot Target", "#3 SPOT TARGET", "366", "upper playfield, right side of the window, third spot target", "leaf", ""),
	22: ("Right #3 Drop Target \"L\"", "RIGHT #3 DROP TARGET \"L\"", "066", "upper playfield, right drop bank, third target", "leaf", "Through A9J2/A9P2 pin 3."),
	23: ("Left #3 Drop Target \"A\"", "LEFT #3 DROP TARGET \"A\"", "155", "upper playfield, left drop bank, middle target", "leaf", "Through A9J3/A9P3 pin 3."),
	24: ("Top Lane Rollunder Switch", "TOP LANE ROLLUNDER SWITCH", "844", "upper playfield, rollunder gate at the top of the left lanes", "leaf", "Placed at the hole its actuator comes through, at the top of the arc of lanes. The location drawing prints SW24 beside the lane without a leader."),
	25: ("3rd Position Ball Return (Trough)", "3RD POSITION BALL RETURN (TROUGH)", "333", "ball return trough below the playfield", "leaf", "The only trough switch: the manual requires all three balls in the ball return trough to start a game, and the ROM serves a ball only while this switch is closed. Placed at the wire that feels the ball in the return trough, as two photographs of the stripped board show it. The location drawing prints SW25 without a leader."),
	26: ("Tilt Switch (Playboard)", "TILT SWITCH (PLAYBOARD)", "011", "under the upper playfield, front left, and the plumb bob and ball roll tilts in the cabinet", "tilt", "Three normally open contacts share this address. The playfield sheet prints the playboard tilt here, a leaf switch with a long weighted blade under the board. The bottom board and cabinet sheet (printed page 48) puts the PLUMB BOB TILT and the BALL ROLL TILT in parallel on RETURN 6 too, and its diode board joins their diode to STROBE 2, not to the free pads of strobes 5 and 7. The sheet's own strobe table still reads '5 TILT SW'; the drawn wiring decides. Placed at the fixed end of the playboard tilt's blade, which two photographs of wired undersides show; the location drawing prints SW26 nearer the apron without a leader. The retained table writes its nudge tilt here (vpmNudge.TiltSwitch=26). In the ROM's switch test it is an ordinary address that shows 26; closing it once during play tilts the game (lamp 1, the T relay, energizes, solenoid 11 rises and the game-on solenoid 10 drops)."),
	30: ("Right Side Rollover", "RIGHT SIDE ROLLOVER", "300", "upper playfield, right-hand lane beside the right drop bank", "leaf", ""),
	31: ("#4 Spot Target", "#4 SPOT TARGET", "377", "upper playfield, right side of the window, bottom spot target", "leaf", ""),
	32: ("Right #4 Drop Target \"E\"", "RIGHT #4 DROP TARGET \"E\"", "077", "upper playfield, right drop bank, bottom target", "leaf", "Through A9J2/A9P2 pin 4."),
	33: ("Black Hole Rollover", "BLACK HOLE ROLLOVER", "822", "upper playfield, U-shaped lane at the upper left that leads down to the lower playfield", "leaf", "Closing it during play energizes the U relay (lamp 16) and the L relay (lamp 17), handing the flippers and illumination to the lower playfield (gameplay harness run)."),
	34: ("10 Point Switches (5)", "10 POINT SWITCHES (5)", "044", "upper playfield, five rebound rubbers: beside the left and right drop banks, at the left rail below the capture hole, above the left return lane and beside the post left of the right return lane", "leaf", "Five contacts in parallel on one address. The two beside the drop banks are placed at the bulges of the bank cut-outs that let their blades through, the one at the left rail at its slot and the other two at their round holes. The location drawing prints SW34 at all five. The retained table also pulses 34 from its right kicking rubber (Sling2), where the drawing prints no SW34: the two holes beside that rubber hold the kicking rubber's own switches."),
	35: ("Right Return Rollover", "RIGHT RETURN ROLLOVER", "711", "upper playfield, right return lane", "leaf", "The retained table names the trigger Tri_LeftInlane although it sits in the right return lane; its handler writes 35."),
}
LOWER_SWITCHES: dict[int, tuple[str, str, str, str, str, str]] = {
	40: ("Lower Left #1 Drop Target", "LEFT #1 DROP TARGET", "700", "lower playfield, yellow four-bank, nearest the player", "leaf", ""),
	41: ("Lower Right #1 Drop Target", "RIGHT #1 DROP TARGET", "744", "lower playfield, white three-bank, right end", "leaf", ""),
	42: ("Lower Hole Kicker Switch (Lower Capture Hole)", "HOLE KICKER SWITCH", "533", "lower playfield, capture hole at the lower left", "leaf", ""),
	43: ("Ball Tube Kicker Switch", "BALL TUBE KICKER SWITCH", "844", "lower playfield, the ball lift's kicker at the foot of the re-entry tube (the backbox end of the lower playfield, right side)", "leaf", "Closing it during lower-playfield play fires the ball lift (lamp 14) and releases the U and L relays (lamps 16 and 17), handing play back to the upper playfield (gameplay harness run). Placed at the opening of the tube."),
	50: ("Lower Left #2 Drop Target", "LEFT #2 DROP TARGET", "711", "lower playfield, yellow four-bank, second target", "leaf", ""),
	51: ("Lower Right #2 Drop Target", "RIGHT #2 DROP TARGET", "755", "lower playfield, white three-bank, middle target", "leaf", ""),
	52: ("Rollunder Gate", "ROLLUNDER GATE", "566", "lower playfield, rollunder gate at the lower right", "leaf", ""),
	53: ("Track Switch", "TRACK SWITCH", "855", "lower playfield, the entry track along the top guide rail where the ball waits at the lower ball gate", "leaf", "Closing it with the lower playfield selected fires the lower ball gate (lamp 8) once (gameplay harness run)."),
	60: ("Lower Left #3 Drop Target", "LEFT #3 DROP TARGET", "722", "lower playfield, yellow four-bank, third target", "leaf", ""),
	61: ("Lower Right #3 Drop Target", "RIGHT #3 DROP TARGET", "766", "lower playfield, white three-bank, left end", "leaf", ""),
	62: ("Lower Return Rollover", "RETURN ROLLOVER", "577", "lower playfield, the left lane", "leaf", ""),
	70: ("Lower Left #4 Drop Target", "LEFT #4 DROP TARGET", "733", "lower playfield, yellow four-bank, farthest from the player", "leaf", ""),
	71: ("Lower Level Pop Bumpers (2)", "LOWER LEVEL POP BUMPERS (2)", "777", "lower playfield, the two pop bumpers", "leaf", "One matrix address for both lower pop bumpers' scoring contacts; each bumper's coil is fired by its own pop bumper driver board."),
	72: ("10 Point Switches and Kicking Target", "10 POINT SWITCHES AND KICKING TARGET", "288", "lower playfield: the kicking target on the left lane wall, the kicking rubber at the upper right and the rubber at the lower right", "leaf", "Several contacts in parallel on one address. The kicking target's and the kicking rubber's coils are fired by their own switches, not by the controller. The first two contacts are placed at the opening of the kicking target and at the slot of the kicking rubber, the third at its round hole."),
}
UNUSED_MATRIX = (36, 44, 45, 46, 54, 55, 56, 63, 64, 65, 66, 73, 74, 75, 76)
SWITCH_RUNTIME_NOTE = (
	"In the ROM's own Step 18 switch test (harness runs switch-test-a to -e) the status display reads 99 with every switch "
	"open and shows {n:02d} while this address alone is held closed."
)
POLARITY_NOTE = (
	"Normally open: riot6532_0a_r hands the ROM the matrix bits unmodified and Black Hole's driver declares a zero invSw, so "
	"public 1 is the closed contact, and the ROM's switch test reports the address at 1."
)
DROP_TARGET_NOTE = " The retained table pulses this address briefly when its target drops (vpmTimer.PulseSw)."
STROBE_WIRES = ("400", "411", "422", "433", "444", "455", "466", "477")
RETURN_WIRES = ("600", "611", "622", "633", "644", "655", "666")


def matrix_wiring(address: int, wire: str) -> dict[str, Any]:
	strobe, ret = divmod(address, 10)
	lower = strobe >= 4
	wiring: dict[str, Any] = {
		"board": "A1 control board, switch matrix",
		"drive_connection": f"strobe {strobe}, A1J6-{strobe + 1}" + (f" through A9J7/A9P7-{strobe - 3}" if lower else ""),
		"return_connection": f"return {ret}, A1J6-{ret + 10}" + (f" through A9J7/A9P7-{ret + 5}" if lower else ""),
		"return_component": f"1N270 diode; cell wire {wire} as printed",
		"drive_wire": STROBE_WIRES[strobe],
		"return_wire": RETURN_WIRES[ret],
	}
	return wiring


# --- Generic helpers ---------------------------------------------------------------------------------

def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Black Hole retained extraction is missing: {extraction_root}")
	paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [
			{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": _file_sha256(path)}
			for path in paths
		],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Black Hole extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Black Hole retained extraction manifest is missing: {manifest_path}")
	if _file_sha256(manifest_path) != EXTRACTION_MANIFEST_SHA256:
		raise RuntimeError(f"Black Hole retained extraction manifest is not the pinned one: {manifest_path}")
	actual = load_json(manifest_path)
	if canonical_bytes(actual) != canonical_bytes(build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)):
		raise RuntimeError("Black Hole retained extraction manifest does not match the extracted files")
	if len(actual["files"]) != EXTRACTION_FILE_COUNT or sum(item["size"] for item in actual["files"]) != EXTRACTION_TOTAL_BYTES:
		raise RuntimeError("Black Hole retained extraction file count or size changed")
	return actual


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


GEOMETRY_REFS = (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE, VPX_EXTRACTION_SOURCE)


def place_sources(row: dict[str, Any], lower: bool) -> list[str]:
	"""Source records behind one evaluated place: where it was read, what it was compared with and the fits."""
	refs: list[str] = []
	origin = row["from"]
	if origin.startswith("table object"):
		refs += GEOMETRY_REFS
	elif origin in ("upper board", "lower board"):
		refs += (VPX_TABLE_SOURCE, VPX_EXTRACTION_SOURCE)
	else:
		refs.append(PHOTOGRAPHS[origin][0])
	refs += [MANUAL_SOURCE if view == "drawing" else PHOTOGRAPHS[view][0] for view in row["photo_checks"]]
	if lower:
		refs += WINDOW_PHOTOS
	return refs + [MEASUREMENT_SOURCE]


def located(identifier: str, role: str, *refs: str, lower: bool = False) -> dict[str, Any]:
	"""Every place the photograph seed holds for a device. A place with no comparison yet waits for its callout."""
	placements = []
	for name, row in _seed_places()["places"].items():
		if name.rpartition(".")[0] != identifier and name.rpartition(".")[0] != f"{identifier}.{role}":
			continue
		placements.append({
			"id": name, "role": role, "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": provenance(*refs, *place_sources(row, lower), status="validated" if row["photo_checks"] else "observed"),
		})
	if not placements:
		raise RuntimeError(f"the photograph seed holds no place of {identifier}")
	status = "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed"
	return {"status": status, "placements": placements}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


def _excerpt(identifier: str, locator: str, filename: str, *, image: tuple[str, str] | None = None, credit: str = "curator, read from the rendered page images") -> dict[str, Any]:
	path = EXCERPT_DIRECTORY / filename
	excerpt = {
		"id": f"excerpt.black-hole.{identifier}", "locator": locator, "path": path.relative_to(ROOT).as_posix(),
		"sha256": _file_sha256(path), "method": "manual", "transcribed_by": credit, "reviewed": True,
	}
	if image:
		image_path = EXCERPT_DIRECTORY / image[0]
		excerpt.update({"image": image_path.relative_to(ROOT).as_posix(), "image_sha256": _file_sha256(image_path), "image_derivation": image[1]})
	return excerpt


IMAGE_DERIVATIONS = {
	"bottom-board-and-cabinet": "scribd-223467608 page image 50.jpg (904x1156 JPEG, SHA-256 e77470ac56b21f7476ba2a58f91257bb8fad2abcec5b45b95750c800b7c60327), crop box 0.10,0.66,0.99,0.99 at the image's own resolution, grayscale, 804x382 WebP quality 70, Pillow 12.3.0",
	"switch-matrix": "scribd-223467608 page image 45.jpg (904x1155 JPEG, SHA-256 2e1ffa59c08fdf005e55c0088c8be82697620cabfc045c4cfd385bf43de50ed1), crop box 0.02,0.07,0.99,0.96 at the image's own resolution, grayscale, 877x1028 WebP quality 75, Pillow 12.3.0",
	"upper-playfield-assignments": "scribd-223467608 page image 44.jpg (904x1160 JPEG, SHA-256 f8f85e6bb09f9e515d72e1eb92f9021e325f8137e067f3072da80212cc88b94c), crop box 0.03,0.07,0.99,0.97 at the image's own resolution, grayscale, 868x1044 WebP quality 75, Pillow 12.3.0",
	"lower-playfield-assignments": "scribd-223467608 page image 42.jpg (904x1160 JPEG, SHA-256 5054f3a7beaf8792a19f1395901d22bf8a29562d8367596b548849d8cefdbb13), crop box 0.06,0.18,0.99,0.82 at the image's own resolution, grayscale, 841x742 WebP quality 75, Pillow 12.3.0",
	"controlled-solenoids-and-illumination": "scribd-223467608 page image 46.jpg (904x1150 JPEG, SHA-256 d0bc29db46d6b5b70186671e35ab7e7b3c87a901dcad2ed8340eb1962a76388d), crop box 0.0,0.03,1.0,0.94 at the image's own resolution, grayscale, 904x1047 WebP quality 70, Pillow 12.3.0",
	"non-controlled-solenoids-and-illumination": "scribd-223467608 page image 47.jpg (904x1158 JPEG, SHA-256 985f1fbc2b611e61794ffa213421b0417e4860ca95962fb7d24fd30cb7d86471), crop box 0.0,0.02,1.0,0.96 at the image's own resolution, grayscale, 904x1089 WebP quality 70, Pillow 12.3.0",
	"driver-board-outputs": "idoc-jlk9z9rz1545 page image 27.jpg (1230x1572 JPEG, SHA-256 ab2efa9c9c5605390fd45f634323540a28be5a3ae2da534c7177aae7b66021d8), crop box 0.0,0.06,1.0,0.94 at the image's own resolution, grayscale, 1230x1384 WebP quality 70, Pillow 12.3.0",
}


def _image(name: str) -> tuple[str, str]:
	return f"{name}.webp", IMAGE_DERIVATIONS[name]


def _run_locator(name: str) -> str:
	game, run_sha, scenario, scenario_sha = HARNESS_RUNS[name]
	files, size, manifest_sha = RUNTIME_MANIFESTS[RUN_DIRECTORIES[name]]
	return (
		f"LibPinMAME harness run of {game} with tools/run_pinmame_harness.py, library pinmame64.dll built from the pinned PinMAME "
		f"revision (SHA-256 {LIBRARY_SHA256}), ROM archive {game}.zip from the operator's authorized ROM corpus (SHA-256 "
		f"{ROM_ARCHIVE_SHA256[game]}, CRCs and SHA-1s matching the pinned driver), from a new empty state directory; System 80 "
		f"boots straight into attract mode, so no NVRAM initialization run is needed. Scenario {SCENARIO_DIRECTORY}/{scenario} "
		f"(SHA-256 {scenario_sha}). {RUN_FINDINGS[name]} The run directory (run.json, a copy of the scenario and the state "
		f"directory) is pinned by external:pinmame-runtime-evidence/{RUN_DIRECTORIES[name]}/manifest.json ({files} files, "
		f"{size} bytes, SHA-256 {manifest_sha}). No ROM bytes or NVRAM are retained in this repository."
	)


RUN_FINDINGS = {
	"lamp-driver-test": "Self/Test (07) then Credit (47) start Step 16, which pulses lamp 0 (with synthetic solenoid 10) twice, lamp 1 (with synthetic solenoid 11) twice and lamp 2 twice, then chases lamps 3-47 in ascending order, with 48-51 always the inverse of 44-47.",
	"solenoid-test": "Step 17 pulses public solenoids 1, 2, 5, 6, 8 and 9 in order, each about 0.15 s, while the status display shows the same number (1, 2, 5, 6, 8, 9) and the credit display shows 17; solenoids 3, 4 and 7 (the coin counters, the manual's Note B) are not pulsed.",
	"switch-test-a": "Step 18 shows 99 with every switch open and the address's own number while each of 00-06, 10-17 and 20-22 is held alone; the ROM then leaves the test about 127 s after entering it, before 23 is shown.",
	"switch-test-b": "Step 18 shows 99 with every switch open and the address's own number while each of 26, 27, 30-37, 40-46 and 50 is held alone (including the empty matrix cells 36 and 44-46).",
	"switch-test-c": "Step 18 shows 99 with every switch open and the address's own number while each of 54, 55 and 56 is held; closing 57 leaves the test with the displays blank, as the manual's 'close tilt switch' exit says.",
	"switch-test-d": "Step 18 shows the address's own number while each of 23-25, 51-53, 60-67 and 70-73 is held alone.",
	"switch-test-e": "Step 18 shows the address's own number while each of 74, 75 and 76 is held; closing 77 leaves the test like 57 does.",
	"gameplay-causality": "Coins on 17, 27 and 37 pulse solenoids 3, 4 and 7; the right flipper button (112) publishes nothing before a game; Credit (47) energizes lamp 0 and raises solenoid 10, pulses the four bank resets 1, 2, 5, 6 and the outhole kicker 9, and lights lamps 15 and 10 together for 2.5 s; during play 112 publishes 45/46 and 114 publishes 47/48; completing B-L-A-C-K (03, 13, 23, 04, 14) pulses solenoid 2 and completing H-O-L-E (02, 12, 22, 32) pulses solenoid 1; holding 05 before the capture is enabled pulses lamp 13 repeatedly, and after the four spot targets 01-31 it holds the ball and serves a new one (lamps 15 and 10); 33 energizes lamps 16 and 17; 53 pulses lamp 8; 52, 71, 72, 62 and the lower drop targets change no driver output; 43 pulses lamp 14, releases lamps 16, 17 and 18 and pulses solenoids 6, 5 and the knocker 8; the outhole 15 pulses solenoid 9 repeatedly while held and the captured upper ball is kicked out with lamp 13.",
	"high-game-to-date": "After a game that ends with a non-zero score, starting a second game lights lamp 10 for 2.5 s while all four player displays and the lower playfield display show the high game to date (770000) and lamp 15 releases the ball, exactly as the manual's III.A.5.b describes; lamp 11 flashes at about 2 Hz throughout game-over attract mode and stops when a game starts.",
	"tilt-26": "Closing 26 once during play energizes lamp 1 (the T relay) and synthetic solenoid 11 and drops solenoid 10.",
	"tilt-57": "Closing 57 once during play energizes lamp 1 (the T relay) and synthetic solenoid 11 and drops solenoid 10, exactly as 26 does.",
	"tilt-77": "Closing 77 once during play blanks the ball-in-play and credit displays, and about two seconds later every output and display stops changing for the rest of the 20 s observation.",
	"slam": "Setting -1 to 1 for 0.5 s during play ends the game: lamp 0 and solenoid 10 drop and lamp 11 resumes its attract-mode flashing.",
	"reentry-gate": "In single-ball play lamp 18 is on from the start of the game. It goes off within 0.3 s of the last target of the lower white bank (61) and later of the yellow bank (70), and comes back on at the next upper ten point contact (34) or pop bumper contact (06). A visit to the lower playfield without a completed bank leaves it on.",
	"blkhole2-service": "The rev. 2 game ROM fires solenoids 1, 2, 5, 6, 8 and 9 in Step 17 and shows 33 in Step 18 for switch 33, as blckhole does; same display layout.",
	"blkholea-service": "The sound-only (668A) game ROM on the sound-only board fires solenoids 1, 2, 5, 6, 8 and 9 in Step 17 and shows 33 in Step 18 for switch 33, as blckhole does; same display layout.",
	"blkhole7-service": "The Oliver seven-digit conversion fires solenoids 1, 2, 5, 6, 8 and 9 in Step 17 and shows 33 for switch 33; its four player displays are seven digits wide at the same memory starts and the lower playfield display is unchanged.",
	"blkhol7s-service": "The Oliver seven-digit sound-only conversion fires solenoids 1, 2, 5, 6, 8 and 9 in Step 17 and shows 33 for switch 33; its four player displays are seven digits wide at the same memory starts.",
}


def source_records() -> list[dict[str, Any]]:
	sources: list[dict[str, Any]] = [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned PinmameGetGames catalog records for blckhole (Black Hole (rev. 4)), its clones blkhole2 (rev. 2) and blkhole7 (Oliver 7-digit conversion), and the sound-only root blkholea with its clone blkhol7s",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/gts80games.c lines 34-39 dispNumeric2 (four 6-digit player displays at memory 2, 9, 22 and 29, DISP_SEG_CREDIT(40,41), "
				"DISP_SEG_BALLS(42,43) and a fifth 6-digit display at 50) and dispNumeric4 (the same with 7-digit player displays and the fifth "
				"display at layout column 9), lines 53-79 INIT_S80 and INIT_S80D7 (GEN_GTS80, hw.flippers 0, zero invSw, lampCol 0, the stock u2_80/u3_80 "
				"or Oliver u2g807dc/u3g807dc system ROMs), lines 433-481: INIT_S80(blckhole, dispNumeric2, SNDBRD_GTS80SS_VOTRAX) with 668-4.cpu, "
				"INIT_S80D7(blkhole7, dispNumeric4, SNDBRD_GTS80SS_VOTRAX), INIT_S80(blkhole2, ...) with 668-2.cpu, INIT_S80(blkholea, dispNumeric2, "
				"SNDBRD_GTS80S) with 668-a2.cpu and 668-a-s.snd, INIT_S80D7(blkhol7s, dispNumeric4, SNDBRD_GTS80S) and their CORE_CLONEDEFNV lines; "
				"src/wpc/gts80.c GTS80_vblank (lamps 0 and 1 published as solenoids 10 and 11, core_updateSw(gameOn & 1)), GTS80_sw2m/GTS80_m2sw, "
				"GTS80_lamp2m/GTS80_m2lamp, SWITCH_UPDATE(GTS80), riot6532_0a_r, slam_sw_r, riot6532_2a_w (solenoids 1-9, sound command with lamp 9 as "
				"Sound 16), riot6532_2b_w (twelve lamp latches and the inverted twelfth column at 48-51), MACHINE_INIT(gts80); src/wpc/gts80.h "
				"GTS80_COMPORTS, GTS80_DIPS, GTS80_SNDDIPS, GTS80_SWSLAMTILT; src/wpc/gts80s.c gts80s_init and gts80ss_init DIP reads; src/wpc/gen.h "
				"GEN_GTS80 (0x200000000); src/wpc/core.c core_updateSw and core_getSol"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": CURRENT_CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": CURRENT_PINMAME_REVISION,
			"locator": (
				"Pinned baseline. src/wpc/gts80.c lines 94-97 GTS80_vblank (solenoid 10 = relays == 0x01 for GEN_GTS80, solenoid 11 = lamp 1, "
				"solenoid 10 also written as physical output), lines 403-408 riot6532_2b_w (GI 0 and the solenoid 11 physical output from lamp "
				"1's latch bit), lines 624-629 MACHINE_INIT(gts80) (one CORE_MODOUT_BULB_44_6_3V_AC_REV GI output); src/wpc/core.c lines "
				"2456-2464 core_getSol (physical read of 1-32 with CORE_MODOUT_ENABLE_PHYSOUT_SOLENOIDS or CORE_MODOUT_ENABLE_MODSOL, binary "
				"0/1 otherwise); src/wpc/vpintf.c lines 59-65 vp_getGI"
			),
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
			"acquired_at": CURRENT_PINMAME_COMMITTED,
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/gts80.json", "revision": "repository",
			"locator": "Gottlieb System 80 public address rules: strobe*10+return switch numbers 0-77, dedicated inputs -8 to -1 (slam -1, sound test -4), the synthetic flipper column 111-118, DIPs 1-42, solenoids 1-9 with synthetic 10 (game on) and 11 (tilt relay), synthetic flipper outputs 45-48, lamps 0-63 with the inverted 48-51, and one physical-output-mode GI channel",
			"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual",
			"uri": "https://www.scribd.com/doc/223467608/Gottlieb-Black-Hole-Instruction-Manual",
			"sha256": MANUAL_SCRIBD_MANIFEST_SHA256,
			"locator": (
				"Gottlieb Black Hole (Game #668) Instruction Manual, final edition 'applicable to all games not having the letter S in their serial "
				"number', 53 pages as served by Scribd's viewer (uploader Tatooinesky). The 53 page images were downloaded unmodified from "
				"html.scribdassets.com and are retained at external:pinmame-manuals/by-machine/gottlieb.black-hole.1981/scribd-223467608/pages/; "
				"sha256 is that of the canonical page manifest pages.manifest.json, which lists every page's URL, size and SHA-256. Printed page = "
				"viewer page - 2. Each fold-out schematic sheet is scanned as two pages: the light box on printed pages 35 and 36, the "
				"playfields on 44 and 45, the bottom board and cabinet on 47 and 48."
			),
			"license": "NOASSERTION", "attribution": "D. Gottlieb & Co.; scan uploaded to Scribd by Tatooinesky",
			"acquired_at": "2026-10-09T16:20:00Z",
			"excerpts": [
				_excerpt("switch-matrix", "Printed page 43, drawing E-21340 upper and lower playfield switch matrix, every cell", "switch-matrix.md", image=_image("switch-matrix")),
				_excerpt("upper-playfield-assignments", "Printed page 42, top playfield switch and lamp assignments and the location drawing", "upper-playfield-assignments.md", image=_image("upper-playfield-assignments")),
				_excerpt("lower-playfield-assignments", "Printed pages 39-40, bottom playboard parts, switch and lamp assignments and the location drawing", "lower-playfield-assignments.md", image=_image("lower-playfield-assignments")),
				_excerpt("controlled-solenoids-and-illumination", "Printed page 44, playfields 'controlled' solenoids and illumination", "controlled-solenoids-and-illumination.md", image=_image("controlled-solenoids-and-illumination")),
				_excerpt("non-controlled-solenoids-and-illumination", "Printed page 45, playfields 'non-controlled' solenoids and illumination", "non-controlled-solenoids-and-illumination.md", image=_image("non-controlled-solenoids-and-illumination")),
				_excerpt("lightbox-and-displays", "Printed pages 34, 35-36 and 38: auxiliary lamp driver board, light box and four-digit display", "lightbox-and-displays.md"),
				_excerpt("bottom-board-and-cabinet", "Printed page 48, drawing E-21342 bottom board and cabinet: front door and tilt switches, diode board, coin chute lamps, fuses", "bottom-board-and-cabinet.md", image=_image("bottom-board-and-cabinet")),
			],
		},
		{
			"id": MANUAL_IDOC_SOURCE, "kind": "manual",
			"uri": "https://idoc.pub/documents/gottlieb-black-hole-instruction-manual-jlk9z9rz1545",
			"sha256": MANUAL_IDOC_MANIFEST_SHA256,
			"locator": (
				"A second, sharper scan of the same Black Hole instruction manual on idoc.pub (uploaded November 2019), 30 pages ending after printed "
				"page 28. The background page images of its pdf2htmlEX viewer were downloaded unmodified (the site's PDF link returned HTTP 404) and "
				"are retained with the viewer HTML at external:pinmame-manuals/by-machine/gottlieb.black-hole.1981/idoc-jlk9z9rz1545/; sha256 is that "
				"of its canonical page manifest. Used for the driver-board schematic, self test, operation, adjustments and general information pages."
			),
			"license": "NOASSERTION", "attribution": "D. Gottlieb & Co.; scan hosted by idoc.pub",
			"acquired_at": "2026-10-09T16:15:00Z",
			"excerpts": [
				_excerpt("driver-board-outputs", "Printed pages 25-26, drawing E-20915 driver board (A3): lamp latches, transistors and connector pins, solenoid and sound lines", "driver-board-outputs.md", image=_image("driver-board-outputs")),
				_excerpt("self-test", "Printed pages 12-13, bookkeeping and self test text, flow chart and notes A-D", "self-test.md"),
				_excerpt("game-operation", "Printed pages 5-9, initialization, game operation and game play", "game-operation.md"),
				_excerpt("adjustments", "Printed pages 11-12, control board switches S1-S32 and sound/speech switch bank SB1", "adjustments.md"),
				_excerpt("general-information", "Cover, contents and PROM list, printed pages 15-18 (boards, wire colours, fuses, coil chart, sound board test) and printed page 29 (System 80 sound circuitry, from the Scribd copy)", "general-information.md"),
			],
		},
		{
			"id": IPDB_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=307", "sha256": IPDB_PAGE_SHA256,
			"locator": (
				"IPDB machine 307: Black Hole, D. Gottlieb & Co., October 1981, model 668, Gottlieb System 80, widebody, 8,774 units; notable features "
				"six flippers, six pop bumpers, three slingshots, the 5-, 4- and 3-bank drop targets, two kick-out holes, a kick target, a rollunder, a "
				"right outlane ball detour gate, a score display in the playfield, the rotating backglass disc and multiball with speech on non-export "
				"games. Retrieved through the Wayback capture of 2025-12-30 (retained page SHA-256 above) with the photographs listed in the excerpt from the live site "
				"(external:pinmame-manuals/by-machine/gottlieb.black-hole.1981/ipdb-307/)."
			),
			"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
			"acquired_at": "2026-10-09T16:30:00Z",
			"excerpts": [_excerpt("ipdb-307", "Machine page fields, notable features and the photographs used", "ipdb-307.md", credit="curator, quoted from the retained page and photographs")],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/gottlieb/black-hole-1981/source/Black%20Hole%20(Gottlieb%201981)%20vpx%201.1.vpx",
			"sha256": TABLE_SHA256, "original_filename": "Black Hole (Gottlieb 1981) vpx 1.1.vpx", "revision": "vpx 1.1",
			"locator": (
				f"Community recreation by cyberpez, version 1.1 (file dated 2020-01-20), from the operator's table archive, with its backglass "
				f"'Black Hole (Gottlieb 1981) vpx 1.1.directb2s' (SHA-256 {DIRECTB2S_SHA256}). Exact playfield bounds {TABLE_BOUNDS}; normalized "
				"coordinates are x/1116 and y/2186. The table draws the lower playfield in the same plan as the upper one, under the window. "
				"The table holds scans of both printed boards, on which the holes, slots and inserts of the real boards are read: "
				"BlackHole_PF_day_off.png and BlackHole_LPF_day_off.png, pinned in the photograph seed. "
				f"Geometry authority for named objects; a normalized candidate dump is retained at external:pinmame-review-artifacts/black-hole-1981/vpx-spatial-candidates.json (SHA-256 {SPATIAL_CANDIDATES_SHA256})."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "cyberpez",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True,
			"uri": "external:pinmame-vpx-sources/gottlieb/black-hole-1981/extracted-vpxtool/black-hole-gottlieb-1981-vpx-1.1/script.vbs",
			"sha256": SCRIPT_SHA256, "original_filename": "script.vbs",
			"locator": (
				"Embedded script of the retained table, 3182 lines: LoadVPM sys80.VBS, RomSet 5 (blkhole7) by default with blckhole, blkhole2, blkholea "
				"and blkhol7s selectable, UseSolenoids=1. Runtime authority for the switch handlers, the four drop-bank and outhole SolCallbacks (1, 2, "
				"5, 6, 9), the knocker (8), sLRFlipper/sLLFlipper gated by Controller.Lamp(16) and Controller.Lamp(17), the lamp-driven devices in "
				"CheckSolenoid (lamps 8 and 12-18) and the Lights()/UpdateLamps lamp bindings. The pinned corpus copy 'Black Hole (Gottlieb 1981) vpx "
				f"1.1.vbs' (sverrewl/vpxtable_scripts {VPXTABLE_SCRIPTS_REVISION[:12]}) is a later Thalamus revision of the same script with different "
				"option defaults and FFv2/cvpmflips additions."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "cyberpez",
			"excerpts": [_excerpt("vpx-script-bindings", "Every line that binds a controller address or decides what an address drives, quoted with line numbers", "vpx-script-bindings.md", credit="curator, quoted from the extracted script")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/gottlieb/black-hole-1981/extracted-vpxtool/black-hole-gottlieb-1981-vpx-1.1.manifest.json",
			"sha256": EXTRACTION_MANIFEST_SHA256,
			"locator": (
				"Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under "
				f"extracted-vpxtool/black-hole-gottlieb-1981-vpx-1.1: {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, produced "
				f"with vpxtool git:v0.33.3 from the retained table. Bounds {TABLE_BOUNDS}."
			),
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-review-artifacts/vpm-script-libs/sys80.vbs",
			"sha256": VPM_SYS80_SHA256, "original_filename": "sys80.vbs",
			"locator": (
				"VPinMAME System 80 script library the retained table loads (LoadVPM ... \"sys80.VBS\"), retained from the contributor's working "
				f"installation beside the core.vbs it executes (SHA-256 {VPM_CORE_SHA256}). Lines 21-34 define GameOnSolenoid = 10, swTest = 07, "
				"swCoin1-3 = 17/27/37, swStartButton = 47, swTilt = 57, swSlamTilt = -1, swLRFlip = 112 and swLLFlip = 114; vpmKeyDown/vpmKeyUp "
				"write them from the cabinet keys."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-sys80-library", "Lines 18-34 and the vpmKeyDown/vpmKeyUp switch writes (lines 82-135)", "vpm-sys80-library.md", credit="curator, quoted from the library file")],
		},
		{
			"id": SISTER_SCRIPTS_SOURCE, "kind": "vpx_script", "uri": "https://github.com/sverrewl/vpxtable_scripts", "revision": VPXTABLE_SCRIPTS_REVISION,
			"locator": (
				"Pinned corpus scripts of other Gottlieb System 80 tables that bind the two lightbox lamps by number: 'Amazing Spider-man (Gottlieb "
				"1980).vbs' lines 658 and 679 (Lamp 10 'HIGH SCORE TO DATE', 'high game to date - backbox'), 'Eclipse (Gottlieb 1982).vbs' lines 801 "
				"and 815 (Lamp 11 GAME OVER, Lamp 10 HIGH SCORE TO DATE), \"Goin' Nuts (Gottlieb 1983).vbs\" lines 1835-1836 (Lamp 10 Highscore, Lamp "
				"11 Game Over) and 'Alien Star (Gottlieb 1984) 2.0_Thal.vbs' lines 264 and 278. Used only as corroboration of the platform-wide role "
				"of lamps 10 and 11; Black Hole's own runs and manual decide."
			),
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Community table authors; pinned copies in sverrewl/vpxtable_scripts",
		},
	]
	sources += photo_sources()
	sources.append({
		"id": SOUND_BOARD_SOURCE, "kind": "rom_static_analysis",
		"uri": "external:pinmame-review-artifacts/gottlieb.black-hole.1981/sound-only-board/listing.txt",
		"revision": f"blkholea.zip {ROM_ARCHIVE_SHA256['blkholea'][:12]}", "sha256": SOUND_BOARD_LISTING_SHA256,
		"locator": "Disassembly of the sound-only board's program 6530sy80.bin (CRC c8ba951d): the reads of its input port $0202 and the tests of bits 4 and 7",
		"license": "NOASSERTION", "attribution": "Gottlieb game code; ROM bytes remain external",
		"excerpts": [_excerpt("sound-only-board-dips", "Where the sound program tests the two DIP switch bits, with addresses", "sound-only-board-dips.md", credit="curator, read from the retained listing")],
	})
	for name in HARNESS_RUNS:
		sources.append({
			"id": RUN_SOURCE[name], "kind": "runtime_scenario",
			"uri": f"external:pinmame-runtime-evidence/{RUN_DIRECTORIES[name]}/{name}/run.json",
			"revision": PINMAME_REVISION, "sha256": HARNESS_RUNS[name][1],
			"locator": _run_locator(name),
			"license": "NOASSERTION", "attribution": "pinmame-game-defs curation",
		})
	return sources


def photo_sources() -> list[dict[str, Any]]:
	seed = load_json(ROOT / PHOTO_SEED)
	rights = "NOASSERTION; photo copyright retained; measurements only, the image stays outside Git"
	shows = {view: record["shows"] for view, record in seed["views"].items()}
	sources = []
	for view, image in photo_images(seed).items():
		identifier, page, acquired, owner = PHOTOGRAPHS[view]
		sources.append({
			"id": identifier, "kind": "human_review", "uri": page, "sha256": image["sha256"],
			"locator": f"Photograph: {shows.get(view, 'a complete machine, the lower playfield seen through the window')}. Retained as external:pinmame-manuals/{image['path']}. Its image address is in the retained manifest (SHA-256 {PHOTO_MANIFEST_SHA256}).",
			"acquired_at": acquired, "license": rights, "attribution": f"{owner}; measurements: PinMAME game definitions curator",
		})
	sources.append({
		"id": MEASUREMENT_SOURCE, "kind": "human_review", "uri": f"internal:{PHOTO_SEED}", "sha256": _file_sha256(ROOT / PHOTO_SEED),
		"locator": (
			"Every point read on the scans and photographs of the two boards, the fit of each picture, the slope of the lower board from four "
			"photographs through the window, and the comparison of each placement; evaluated by tools/black_hole_placements.py"
		),
		"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		"excerpts": [_excerpt("playfield-photos", "The photographs used, every measured place and the holes of both boards with their use", "playfield-photos.md", credit="curator, measured on the retained pictures")],
	})
	sources.append({
		"id": CALLOUT_SOURCE, "kind": "human_review", "uri": f"internal:{CALLOUT_SEED}", "sha256": _file_sha256(ROOT / CALLOUT_SEED),
		"locator": "Callouts of the manual's two location drawings (printed pages 40 and 42), read without table data, with the control points and the callout each placement is compared with",
		"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
	})
	sources.append({
		"id": TILTED_MACHINE_SOURCE, "kind": "human_review", "uri": f"{CLUB_TOPIC}/55",
		"sha256": TILTED_MACHINE_PHOTO_SHA256,
		"locator": (
			"Black Hole club topic, page 55, posts 2706, 2712, 2713 and 2724: an owner's machine that tilts as soon as it is switched on, described and "
			f"photographed. sha256 is that of the photograph in post 2713, retained as external:pinmame-manuals/{PHOTO_DIRECTORY}/{TILTED_MACHINE_PHOTO} "
			"beside the text of the posts (club-page-55-posts.txt, read 2026-12-24T17:38:47Z)"
		),
		"acquired_at": "2026-12-24T17:08:58Z", "license": rights, "attribution": "The machine's owner, a member of the Black Hole club topic on Pinside",
		"excerpts": [_excerpt("tilted-machine", "Posts 2706-2724, the passages about a machine stuck in tilt, and what the photograph shows", "tilted-machine.md", credit="curator, quoted from the retained text")],
	})
	return sources


# --- Inputs ------------------------------------------------------------------------------------------

MANUAL_SWITCH_REFS = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE)


def _switch(address: int, data: tuple[str, str, str, str, str, str], lower: bool) -> dict[str, Any]:
	label, printed, wire, location, switch_type, extra = data
	notes = [f"Printed on the matrix sheet as \"{printed}\" (SW.{address:02d}, strobe {address // 10}, return {address % 10})."]
	if extra:
		notes.append(extra)
	if "Drop Target" in label:
		notes.append(DROP_TARGET_NOTE.strip())
	notes.append(SWITCH_RUNTIME_NOTE.format(n=address))
	notes.append(POLARITY_NOTE)
	if lower:
		notes.append(LOWER_NOTE)
	device: dict[str, Any] = {
		"id": f"switch.{slug(label)}",
		"label": label,
		"kind": "switch",
		"binding": {"group": SWITCH, "device": address},
		"aliases": [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": f"{address:02d}"}],
		"availability": "used",
		"normally_closed": False,
		"physical": {"location": location, "switch_type": switch_type, "notes": " ".join(notes)},
		"wiring": matrix_wiring(address, wire),
		"provenance": provenance(*MANUAL_SWITCH_REFS, *SWITCH_TEST_SOURCES),
	}
	device["spatial"] = located(device["id"], "sensor", lower=lower)
	if len(device["spatial"]["placements"]) > 1:
		device["physical"]["quantity"] = len(device["spatial"]["placements"])
	if address == 26:
		device["physical"]["quantity"] = 3
		device["wiring"]["return_component"] += "; the cabinet tilts have their own 1N270 diode on diode board A15 (wire 555, A15-6)"
	return device


# address: (label, role, location, switch type, note, name on the cabinet sheet, cell wire and pin on diode board A15, strobe pin on A1J5)
CABINET_SWITCHES = {
	7: ("Self/Test Button", "service.self-test", "front door", "button", "The SELF/TEST button inside the front door (manual section VII): one press enters bookkeeping, and Credit then starts the self test (Steps 16-20). PinMAME's GTS80_COMPORTS names it Test and sys80.vbs swTest = 07. Every harness run's test entry presses it.", "PLAY/TEST SWITCH", "500", "A15-1", "A1J5-2"),
	17: ("Coin Switch, Left Chute", "cabinet.coin-1", "coin door", "leaf", "The left coin chute: a coin closure pulses coin counter solenoid 3 (gameplay harness run) and adds credits per switches S1-S4. GTS80_COMPORTS Coin 1, sys80.vbs swCoin1 = 17.", "LEFT COIN SWITCH", "511", "A15-2", "A1J5-3"),
	27: ("Coin Switch, Right Chute", "cabinet.coin-2", "coin door", "leaf", "The right coin chute: a coin closure pulses coin counter solenoid 4 (gameplay harness run) and adds credits per switches S5-S8. GTS80_COMPORTS Coin 2, sys80.vbs swCoin2 = 27.", "RIGHT COIN SWITCH", "522", "A15-3", "A1J5-4"),
	37: ("Coin Switch, Center Chute", "cabinet.coin-3", "coin door", "leaf", "The center coin chute: a coin closure pulses coin counter solenoid 7 (gameplay harness run) and adds credits per switches S9-S12. GTS80_COMPORTS Coin 3, sys80.vbs swCoin3 = 37.", "CENTER COIN SWITCH", "533", "A15-4", "A1J5-5"),
	47: ("Credit (Replay) Button", "cabinet.start", "front door", "button", "The Credit button on the front door, which the manual also calls the replay button: it starts a game and adds players, and in bookkeeping and self test it resets a step or starts and repeats a test. GTS80_COMPORTS Start, sys80.vbs swStartButton = 47.", "REPLAY BUTTON", "544", "A15-5", "A1J5-6"),
}
CABINET_REFS = (MANUAL_SOURCE, MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE)


def input_devices() -> list[dict[str, Any]]:
	devices: list[dict[str, Any]] = []
	# Dedicated inputs in internal column 0.
	devices.append({
		"id": "switch.slam", "label": "Slam Switch", "kind": "switch",
		"binding": {"group": SWITCH, "device": -1},
		"aliases": [{"namespace": "pinmame.switch", "value": "-1"}],
		"availability": "used", "normally_closed": True, "roles": ["cabinet.slam-tilt"],
		"physical": {
			"location": "inside the front door", "switch_type": "tilt",
			"notes": (
				"The manual (section III, F) describes a normally closed slam switch inside the front door whose opening ends the game for all "
				"players; the bottom board and cabinet sheet (printed page 48) draws it normally closed to ground. It is not part of the switch matrix: PinMAME's GTS80_SWSLAMTILT (-1) is read on RIOT U5 port A bit 7 (slam_sw_r), and "
				"public 1 is the slammed state, the contact open, so a consumer holds -1 at 0 for a machine at rest. The slam harness run shows "
				"-1 = 1 ending the game (lamp 0 and solenoid 10 drop, lamp 11 resumes flashing), and the self test's exit list includes 'open slam "
				"switch'. sys80.vbs writes it from the slam key as swSlamTilt = -1."
			),
		},
		"wiring": {"board": "A1 control board", "drive_connection": "A1J5-10 'ANTI-CHEAT SW.' through A15-9", "drive_wire": "700", "return_connection": "ground, A12J7-9"},
		"provenance": provenance(MANUAL_SOURCE, MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE, RUN_SOURCE["slam"]),
		"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
	})
	devices.append({
		"id": "switch.sound-board-test", "label": "Sound Board Test Button", "kind": "switch",
		"binding": {"group": SWITCH, "device": -4},
		"aliases": [{"namespace": "pinmame.switch", "value": "-4"}],
		"availability": "used", "normally_closed": False, "roles": ["service.sound-test"],
		"physical": {
			"location": "backbox, sound/speech board (A6)", "switch_type": "button",
			"notes": (
				"The test button on the sound/speech board (manual section IX, E: 'Pressing the test button on the sound board will initiate the "
				"test', in game-over mode only). PinMAME's GTS80_COMPORTS 'Sound Test' bit lands in internal column 0 row 4 (public -4), and "
				"SWITCH_UPDATE(GTS80) passes it to sndbrd_0_diag; the main ROM never reads it."
			),
		},
		"provenance": provenance(MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
		"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
	})
	for address in (-8, -7, -6, -5, -3, -2):
		reason = "Caveman's video joystick bit, published only on GTS80_DISPVIDEO drivers" if address <= -5 else "written by no input port"
		devices.append({
			"id": f"switch.unused-dedicated-{abs(address)}", "label": f"Unused Dedicated Input ({address})", "kind": "switch",
			"binding": {"group": SWITCH, "device": address},
			"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
			"availability": "unused",
			"physical": {"location": "internal public address space", "switch_type": "other", "notes": f"Internal column 0 row {address + 8}: {reason}. Black Hole is not a video game and the ROM cannot read column 0."},
			"provenance": provenance(CORE_SOURCE, CONTROLLER_SOURCE),
			"spatial": not_applicable("unused", CORE_SOURCE, CONTROLLER_SOURCE),
		})
	for strobe in range(8):
		for ret in range(8):
			address = strobe * 10 + ret
			if address in UPPER_SWITCHES:
				devices.append(_switch(address, UPPER_SWITCHES[address], False))
			elif address in LOWER_SWITCHES:
				devices.append(_switch(address, LOWER_SWITCHES[address], True))
			elif address in CABINET_SWITCHES:
				label, role, location, switch_type, note, printed, wire, pin, strobe_pin = CABINET_SWITCHES[address]
				devices.append({
					"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
					"binding": {"group": SWITCH, "device": address},
					"aliases": [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": f"{address:02d}"}],
					"availability": "used", "normally_closed": False, "roles": [role],
					"physical": {
						"location": location, "switch_type": switch_type,
						"notes": f"{note} The bottom board and cabinet sheet (printed page 48) prints it as {printed}, on RETURN 7 and STROBE {strobe} through diode board A15. {POLARITY_NOTE}",
					},
					"wiring": {
						"board": "A1 control board, switch matrix", "drive_connection": f"strobe {strobe}, {strobe_pin}", "drive_wire": STROBE_WIRES[strobe],
						"return_connection": "return 7, A1J5-1", "return_wire": "677", "return_component": f"1N270 diode on diode board A15; switch wire {wire} on {pin}",
					},
					"provenance": provenance(*CABINET_REFS, RUN_SOURCE["gameplay-causality"] if address != 7 else RUN_SOURCE["lamp-driver-test"]),
					"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
				})
			elif address in UNUSED_RETURN_7:
				devices.append(_unused_return_seven(address))
			elif address in UNUSED_MATRIX:
				devices.append({
					"id": f"switch.unused-matrix-{address:02d}", "label": f"Unused Matrix Position {address:02d}", "kind": "switch",
					"binding": {"group": SWITCH, "device": address},
					"aliases": [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": f"{address:02d}"}],
					"availability": "unused",
					"physical": {
						"location": "switch matrix", "switch_type": "other",
						"notes": (
							f"Strobe {strobe}, return {ret}: the matrix sheet draws no cell here. The ROM still scans the position: its switch test "
							f"shows {address:02d} while the address is held, so the absence of a switch is the sheet's, not the ROM's."
						),
					},
					"provenance": provenance(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, *SWITCH_TEST_SOURCES),
					"spatial": not_applicable("unused", MANUAL_SOURCE, CORE_SOURCE),
				})
			else:
				raise AssertionError(address)
	for address in range(111, 119):
		devices.append(_flipper_column(address))
	devices.extend(dip_devices())
	return devices


UNUSED_RETURN_7 = {
	57: ("Unused Return-7 Position 57 (PinMAME's Tilt)", (
		"PinMAME's GTS80_COMPORTS names this position Tilt and sys80.vbs defines swTilt = 57, but Black Hole's tilt switches are not here: all three "
		"close to RETURN 6 and read as 26. The ROM would still treat it as a tilt: closing it once during play energizes the T relay (lamp 1, solenoid "
		"11) and drops solenoid 10 (tilt-57 harness run), and closing it in the switch test leaves the test, the manual's 'close tilt switch' exit "
		"(switch-test-c). A consumer writes 26, as the retained table does."
	), (CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE, RUN_SOURCE["tilt-57"], RUN_SOURCE["switch-test-c"], VPX_SCRIPT_SOURCE)),
	67: ("Unused Return-7 Position 67", (
		"No input port writes this position. The ROM reads it: its switch test shows 67 while it is held (switch-test-d)."
	), (CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["switch-test-d"])),
	77: ("Unused Return-7 Position 77", (
		"No input port writes this position. The ROM reacts to it: closing it in the switch test leaves the test as 57 does (switch-test-e), and closing "
		"it once during play blanks the credit and ball-in-play displays, after which every output and display stops changing for the rest of a 20 s "
		"observation (tilt-77). A consumer must leave it open."
	), (CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["switch-test-e"], RUN_SOURCE["tilt-77"])),
}


def _unused_return_seven(address: int) -> dict[str, Any]:
	label, note, refs = UNUSED_RETURN_7[address]
	return {
		"id": f"switch.return-7-{address}", "label": label, "kind": "switch",
		"binding": {"group": SWITCH, "device": address},
		"aliases": [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.address", "value": f"{address:02d}"}],
		"availability": "unused",
		"physical": {
			"location": "switch matrix", "switch_type": "other",
			"notes": (
				"No switch is fitted. The playfield matrix sheet prints 'RETURN 7 NOT USED', and the bottom board and cabinet sheet (printed page 48) has five "
				f"switches on RETURN 7, the test, coin and replay switches on strobes 0-4, and none on strobe {address // 10}. {note}"
			),
		},
		"provenance": provenance(MANUAL_SOURCE, *refs),
		"spatial": not_applicable("unused", MANUAL_SOURCE, CORE_SOURCE),
	}


def _flipper_column(address: int) -> dict[str, Any]:
	bit = address - 111
	base = (
		f"PinMAME flipper switch column (CORE_FLIPPERSWCOL, internal column 11), bit 0x{1 << bit:02X}, published at {address} by "
		"GTS80_sw2m's no >= 96 branch."
	)
	refs = (CORE_SOURCE, CONTROLLER_SOURCE)
	if address in (112, 114):
		side = "right" if address == 112 else "left"
		outputs = "45/46" if address == 112 else "47/48"
		return {
			"id": f"switch.{side}-flipper-button", "label": f"{side.title()} Flipper Button", "kind": "switch",
			"binding": {"group": SWITCH, "device": address},
			"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
			"availability": "used", "normally_closed": False, "roles": [f"flipper.lower.{side}.button"],
			"physical": {
				"location": "cabinet flipper button", "switch_type": "button",
				"notes": (
					f"{base} This is the {side} cabinet flipper button as PinMAME receives it ({'CORE_SWLRFLIPBUTBIT' if address == 112 else 'CORE_SWLLFLIPBUTBIT'}). "
					"On the machine the button is a leaf switch that powers the flipper coils directly through relay contacts (the 'LEFT/RIGHT "
					"FLIPPERS SW.' lines of page 45) and the CPU never reads it. Black Hole's driver sets no FLIP_SWNO, so PinMAME copies the bit "
					f"into no matrix switch; it only fabricates the synthetic outputs {outputs} from it while solenoid 10 (game on) is set "
					f"(gameplay harness run). sys80.vbs writes it as {'swLRFlip' if address == 112 else 'swLLFlip'} = {address}. The same button "
					"works the flippers of whichever playfield the U and L relays (lamps 16 and 17) select."
				),
			},
			"provenance": provenance(*refs, VPM_LIBRARY_SOURCE, MANUAL_SOURCE, RUN_SOURCE["gameplay-causality"]),
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
		}
	reason = (
		"an end-of-stroke bit" if address in (111, 113, 115, 117) else "an upper-flipper button bit"
	)
	notes = (
		f"{base} It is {reason}, which joins locals.flipMask only when hw.flippers declares it; Black Hole's INIT_S80 sets hw.flippers to 0, "
		"so core_updateSw neither synthesizes nor copies it, and riot6532_0a_r reads only internal columns 1-8, so the ROM cannot read it."
	)
	if address in (113, 115):
		notes += (
			f" sys80.vbs names {address} {'swURFlip' if address == 113 else 'swULFlip'} and writes it from a staged flipper key only while an "
			"upper flipper solenoid is registered; the write has no effect here."
		)
	return {
		"id": f"switch.unused-flipper-column-{address}", "label": f"Unused Flipper Column Position ({address})", "kind": "switch",
		"binding": {"group": SWITCH, "device": address},
		"aliases": [{"namespace": "pinmame.switch", "value": str(address)}],
		"availability": "unused",
		"physical": {"location": "internal public address space", "switch_type": "other", "notes": notes},
		"provenance": provenance(*refs, *((VPM_LIBRARY_SOURCE,) if address in (113, 115) else ())),
		"spatial": not_applicable("unused", CORE_SOURCE, CONTROLLER_SOURCE),
	}


CPU_DIP_FUNCTIONS = {
	**{n: ("Coin Chute Adjustment, Left Chute", f"one of four left-chute coins/credits switches S1-S4 (table on page 11)") for n in range(1, 5)},
	**{n: ("Coin Chute Adjustment, Right Chute", "one of four right-chute coins/credits switches S5-S8") for n in range(5, 9)},
	**{n: ("Coin Chute Adjustment, Center Chute", "one of four center-chute coins/credits switches S9-S12") for n in range(9, 13)},
	13: ("Extra Credits", "ON adds 9 credits to the center coin chute setting; OFF no effect"),
	14: ("Coin Chute Control", "ON left and right chutes same; OFF left and right chutes separate"),
	15: ("Maximum Credits", "with S16: OFF OFF 8, OFF ON 10, ON OFF 15, ON ON 25"),
	16: ("Maximum Credits", "with S15: OFF OFF 8, OFF ON 10, ON OFF 15, ON ON 25"),
	17: ("Balls per Game", "ON 3, OFF 5"),
	18: ("Match Feature", "ON on, OFF off"),
	19: ("Replay Limit", "ON limits each player to one replay per game; OFF no replay limit"),
	20: ("Novelty Mode", "ON: playfield SPECIAL and EXTRA BALL award 50,000 points and 5 knocks, high score, high game to date and match disabled; overrides S21"),
	21: ("Game Mode", "ON extra ball, OFF replay; ON also disables the high game to date and match awards"),
	22: ("Playfield Special", "ON awards extra ball, OFF awards special"),
	23: ("High Game to Date", "with S24: OFF OFF not displayed, no award; OFF ON displayed, no award; ON OFF displayed, 2 replays; ON ON displayed, 3 replays"),
	24: ("High Game to Date", "with S23 (see S23)"),
	25: ("Must Remain On", "printed MUST REMAIN ON"),
	26: ("Must Remain On", "printed MUST REMAIN ON"),
	27: ("Coin Switch Tune", "ON yes, OFF no"),
	28: ("Credits Displayed", "ON yes, OFF no"),
	29: ("Off", "printed only as OFF"),
	30: ("Attract Features", "ON on, OFF off"),
	31: ("Must Remain Off", "printed MUST REMAIN OFF"),
	32: ("Background Tone (Sound Board Only)", "ON on, OFF off; must remain off on a game with the sound/speech board"),
}
SOUND_DIP_FUNCTIONS = {
	33: ("SB1-1 Self-Test", "used", "USED IN SELF-TEST ONLY; gts80ss_init passes it to the board as its self-test input"),
	34: ("SB1-2 Not Used", "unused", "NOT USED; gts80ss_init leaves it unread (comment: goes to the expansion board, pin J1-1)"),
	35: ("SB1-3 Attract Mode Speech", "used", "with SB1-4: OFF OFF disabled, ON OFF every 10 seconds, OFF ON every 2 minutes, ON ON every 4 minutes"),
	36: ("SB1-4 Attract Mode Speech", "used", "with SB1-3 (see SB1-3)"),
	37: ("SB1-5 Background Sound", "used", "ON enabled, OFF disabled"),
	38: ("SB1-6 Speech", "used", "ON all speech enabled, OFF all speech disabled"),
	39: ("SB1-7 Not Used", "unused", "NOT USED in the manual; gts80ss_init still passes it to the board (comment: connected, usage unknown)"),
	40: ("SB1-8 Not Used", "unused", "NOT USED; gts80ss_init leaves it unread (comment: goes to the expansion board, pin J1-17)"),
}


def dip_devices() -> list[dict[str, Any]]:
	devices = []
	for n in range(1, 33):
		label, function = CPU_DIP_FUNCTIONS[n]
		devices.append({
			"id": f"dip.cpu-s{n}", "label": f"CPU Switch S{n}: {label}", "kind": "dip_switch",
			"binding": {"group": DIP, "device": n},
			"aliases": [{"namespace": "pinmame.dip", "value": str(n)}, {"namespace": "manual.address", "value": f"S{n}"}],
			"availability": "used",
			"physical": {
				"location": "backbox, A1 control board",
				"switch_type": "dip",
				"notes": (
					f"Control board switch S{n} (manual page 11, section VI A): {function}. PinMAME's GTS80_DIPS names it S{n} at bank {(n - 1) // 8} "
					f"bit {(n - 1) % 8}; riot6532_0a_r returns the bank, bit-reversed, while RIOT U5 port B bit 7 is set. The ROM reads the switches "
					"at power-up and when the first player of a new game starts."
				),
			},
			"provenance": provenance(MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
			"spatial": not_applicable("dip_switch", MANUAL_IDOC_SOURCE, CORE_SOURCE),
		})
	for n in range(33, 41):
		label, availability, function = SOUND_DIP_FUNCTIONS[n]
		devices.append({
			"id": f"dip.sound-speech-sb1-{n - 32}", "label": f"Sound/Speech Board {label}", "kind": "dip_switch",
			"binding": {"group": DIP, "device": n},
			"aliases": [{"namespace": "pinmame.dip", "value": str(n)}, {"namespace": "manual.address", "value": f"SB1-{n - 32}"}],
			"availability": availability,
			"physical": {
				"location": "backbox, sound/speech board (A6), switch bank SB1",
				"switch_type": "dip",
				"notes": (
					f"Switch bank SB1 position {n - 32} (manual page 12): {function}. PinMAME's GTS80_SNDDIPS calls it SS:S{n - 32} (bank 4 bit {n - 33}); "
					"gts80ss_init reads it once when the sound/speech board starts. The sound-only (668A) drivers do not read bank 4."
				),
			},
			"provenance": provenance(MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
			"spatial": not_applicable("dip_switch", MANUAL_IDOC_SOURCE, CORE_SOURCE),
		})
	for n, function in ((41, "Sound/Tones"), (42, "Attract Mode Tunes")):
		devices.append({
			"id": f"dip.sound-board-s{n - 40}", "label": f"Sound-Only Board S{n - 40}: {function}", "kind": "dip_switch",
			"binding": {"group": DIP, "device": n},
			"aliases": [{"namespace": "pinmame.dip", "value": str(n)}],
			"availability": "optional",
			"physical": {
				"location": "backbox, sound board (A6) of the sound-only build",
				"switch_type": "dip",
				"notes": (
					f"PinMAME's GTS80_SNDDIPS 'S:S{n - 40}' (bank 5 bit {n - 41}), read once by gts80s_init on the sound-only board ('{function}' in its "
					"comment). "
					+ (
						"The sound program picks one of two ways to make a note by this switch. " if n == 41 else
						"The sound program plays a tune after a while without a sound command, only with this switch on. "
					)
					+ "Only the sound-only drivers blkholea and blkhol7s use it; on the sound/speech build the bank is unread. The retained "
					"manual covers the sound-only board only by its installation note (page 29) and prints no switch table for it."
				),
			},
			"provenance": provenance(CORE_SOURCE, CONTROLLER_SOURCE, SOUND_BOARD_SOURCE, MANUAL_SOURCE),
			"spatial": not_applicable("dip_switch", CORE_SOURCE, CONTROLLER_SOURCE),
		})
	return devices


# --- Outputs -----------------------------------------------------------------------------------------

DRIVER_REFS = (MANUAL_SOURCE, MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)

# address: (id, label, part, connector, wire, transistor, through, fuse, location, note)
SOLENOID_COILS = {
	1: ("coil.upper-hole-bank-reset", "Upper 4-Position Drop Target Bank Reset (H-O-L-E)", "A-18318", "A3J4-7", "266", "Q60 2N6043", "A9J2/A9P2 5 and 7", "F14 2 AMP SLO-BLO", "upper playfield, under the right (H-O-L-E) drop bank",
		"Printed on page 44 as SOLENOID #1, 4 POS. BANK; coil chart A-18318 4 BANK RESET. The ROM's solenoid test pulses public 1 while showing 1, and completing H-O-L-E during play pulses it (gameplay run). The manual's Note A misprints solenoid 1 as the lower 4-bank. The retained table binds it to HoleTargetsUp."),
	2: ("coil.upper-black-bank-reset", "Upper 5-Position Drop Target Bank Reset (B-L-A-C-K)", "A-17891", "A3J4-13", "200", "Q58 2N3055, driven by Q57 MPS-U45", "A9J3/A9P3 6 and 9", "F14 2 AMP SLO-BLO", "upper playfield, under the left (B-L-A-C-K) drop bank",
		"Printed on page 44 as SOLENOID #2, 5 POS. BANK; coil chart A-17891 5 BANK RESET. The ROM's solenoid test pulses public 2 while showing 2, and completing B-L-A-C-K during play pulses it (gameplay run). The manual's Note A misprints solenoid 2 as the lower 3-bank. The retained table binds it to BlackTargetsUp."),
	5: ("coil.lower-yellow-bank-reset", "Lower 4-Position Drop Target Bank Reset (Yellow)", "A-18318", "A3J4-6", "211", "Q62 2N3055, driven by Q61 MPS-U45", "A9J8/A9P8 7", "F18 2 AMP SLO-BLO", "lower playfield, under the yellow four-bank",
		"Printed on page 44 as SOLENOID #5, 4 POS. BANK in the block located on the lower playfield. The ROM's solenoid test pulses public 5 while showing 5; during play the ROM resets the lower banks only when the ball returns from the lower playfield (gameplay run: no reset when the bank completes, a pulse as switch 43 releases), as the manual's 'will not reset until completed for each player' implies. The retained table binds it to YellowTargetsUp."),
	6: ("coil.lower-white-bank-reset", "Lower 3-Position Drop Target Bank Reset (White)", "A-18102", "A3J4-12", "233", "Q64 2N3055, driven by Q63 MPS-U45", "A9J8/A9P8 8", "F20 1 AMP SLO-BLO", "lower playfield, under the white three-bank",
		"Printed on page 44 as SOLENOID #6, 3 POS. BANK in the lower-playfield block; coil chart A-18102 3 BANK RESET. The ROM's solenoid test pulses public 6 while showing 6, and after the bank was completed the gameplay run pulses it once, for about 0.2 s, 3.5 s into a 4 s closure of switch 43. The retained table binds it to WhiteTargetsUp."),
	9: ("coil.outhole-kicker", "Outhole Kicker", "A-16570", "A3J4-8", "244", "Q59 2N6043", "", "F15 1 AMP SLO-BLO", "below the upper playfield, at the outhole",
		"Printed on page 44 as SOLENOID #9, OUTHOLE; coil chart A-16570 OUTHOLE. It kicks a drained ball from the outhole (switch 15) into the ball return trough (switch 25). The ROM's solenoid test pulses public 9 while showing 9, and the gameplay run pulses it repeatedly while 15 is held. The manual's Note A misprints the outhole as solenoid 3 and 10. The retained table binds it to SolOuthole."),
}
CABINET_SOLENOIDS = {
	3: ("coil.coin-counter-left-chute", "Coin Counter, Left Chute", "A3J6-3", "Q54 MPS-U45", "cabinet.coin-counter-1", "Pulsed by a coin on the left chute (switch 17, gameplay run). Note B: 'Mechanical coin counters are optional and are not pulsed during solenoid test', and the solenoid test skips 3, 4 and 7."),
	4: ("coil.coin-counter-right-chute", "Coin Counter, Right Chute", "A3J6-2", "Q55 MPS-U45", "cabinet.coin-counter-2", "Pulsed by a coin on the right chute (switch 27, gameplay run). Note D: on German games solenoid #4 is assigned to the center chute."),
	7: ("coil.coin-counter-center-chute", "Coin Counter, Center Chute", "A3J6-1", "Q56 MPS-U45", "cabinet.coin-counter-3", "Pulsed by a coin on the center chute (switch 37, gameplay run). Note D: on German games solenoid #7 is assigned to the right chute."),
}


def _coil_wiring(connector: str, wire: str, transistor: str, through: str, fuse: str) -> dict[str, Any]:
	wiring: dict[str, Any] = {
		"board": "A3 driver board", "drive_connection": connector + (f", {through}" if through else ""),
		"drive_wire": wire, "driver_transistor": transistor, "nominal_voltage_v": 24, "voltage_type": "dc",
		"control_connection": f"driver board {connector}",
	}
	if fuse:
		wiring["power_connection"] = f"+24V DC bus (wire 222) through {fuse}"
	return wiring


def solenoid_outputs() -> list[dict[str, Any]]:
	devices: list[dict[str, Any]] = []
	for address in range(1, 12):
		aliases = [{"namespace": "pinmame.solenoid", "value": str(address)}]
		if address in SOLENOID_COILS:
			identifier, label, part, connector, wire, transistor, through, fuse, location, note = SOLENOID_COILS[address]
			lower = location.startswith("lower playfield")
			device = {
				"id": identifier, "label": label, "kind": "coil",
				"binding": {"group": SOLENOID, "device": address},
				"aliases": aliases + [{"namespace": "manual.address", "value": f"#{address}"}],
				"availability": "used",
				"physical": {
					"location": location, "part_number": part,
					"notes": note + (" Placed at the middle of the bank's slot in the board: it marks the bank the coil resets, not the coil itself." if address != 9 else " Placed at the middle of the outhole cut-out in the board.") + (" " + LOWER_NOTE if lower else ""),
				},
				"wiring": _coil_wiring(connector, wire, transistor, through, fuse),
				"provenance": provenance(*DRIVER_REFS, RUN_SOURCE["solenoid-test"], RUN_SOURCE["gameplay-causality"], VPX_SCRIPT_SOURCE),
				"spatial": located(identifier, "effect", lower=lower),
			}
			devices.append(device)
		elif address in CABINET_SOLENOIDS:
			identifier, label, connector, transistor, role, note = CABINET_SOLENOIDS[address]
			devices.append({
				"id": identifier, "label": label, "kind": "coil",
				"binding": {"group": SOLENOID, "device": address},
				"aliases": aliases + [{"namespace": "manual.address", "value": f"SOL. {address}"}],
				"availability": "optional", "roles": [role],
				"physical": {"location": "cabinet, coin door", "notes": f"Driver board output SOL. {address} on {connector} ({transistor}). {note} The retained table binds nothing to it."},
				"wiring": {"board": "A3 driver board", "drive_connection": connector, "driver_transistor": transistor, "control_connection": f"driver board {connector}"},
				"provenance": provenance(*DRIVER_REFS, RUN_SOURCE["gameplay-causality"], RUN_SOURCE["solenoid-test"]),
				"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
			})
		elif address == 8:
			devices.append({
				"id": "coil.knocker", "label": "Knocker", "kind": "coil",
				"binding": {"group": SOLENOID, "device": 8},
				"aliases": aliases + [{"namespace": "manual.address", "value": "SOL. 8"}],
				"availability": "used", "roles": ["cabinet.knocker"],
				"physical": {
					"location": "cabinet, fuse/knocker panel behind the front door",
					"notes": (
						"Driver board output SOL. 8 on A3J5-8 (Q53 2N6043); the manual's adjustments page puts the volume control 'on the Fuse/Knocker "
						"panel. Which is accessible through the front door', and its generic coil chart lists A-5195 for KNOCKER. The ROM's solenoid test "
						"pulses public 8 while showing 8, and the gameplay run knocks it for awarded replays. The manual's Note A misprints 8 as the upper "
						"capture hole. The retained table binds it to the knocker sound."
					),
				},
				"wiring": {"board": "A3 driver board", "drive_connection": "A3J5-8", "driver_transistor": "Q53 2N6043", "control_connection": "driver board A3J5-8"},
				"provenance": provenance(*DRIVER_REFS, RUN_SOURCE["solenoid-test"], RUN_SOURCE["gameplay-causality"], VPX_SCRIPT_SOURCE),
				"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
			})
		elif address == 10:
			devices.append({
				"id": "virtual.game-on", "label": "Game On (Q Relay Energized, T Relay Released)", "kind": "virtual",
				"binding": {"group": SOLENOID, "device": 10},
				"aliases": aliases, "availability": "used",
				"physical": {
					"notes": (
						"Synthetic: GTS80_vblank publishes lamp 0's driver state (the Q, game-over relay) while lamp 1 (the T, tilt relay) is off. It "
						"is high during play and drops on a tilt (tilt runs) or a slam (slam run). It is also the flipper enable that gates the "
						"synthetic flipper outputs 45-48. On the machine the Q and T relay contacts switch the +38V flipper and +24V kicking-rubber "
						"supplies (page 45). sys80.vbs names it GameOnSolenoid; the retained table binds it to nothing (its sEnable constant is 19, "
						"which System 80 never publishes)."
						" At the pinned 46e1a01a GTS80_vblank also writes this state to physical solenoid output 10, so it reads the same with "
						"physical or modulated solenoid output enabled. At 97aa922b, the revision of the harness runs, only binary mode published it: "
						"core_getSol then read solenoids 1-28 from physicOutputState, which System 80 wrote only for 1-9, so this address read 0 "
						"in that mode."
					),
				},
				"provenance": provenance(CORE_SOURCE, CURRENT_CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["gameplay-causality"], RUN_SOURCE["tilt-26"], VPM_LIBRARY_SOURCE),
				"spatial": not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			})
		else:
			devices.append({
				"id": "virtual.tilt-relay-state", "label": "Tilt Relay State (T Relay)", "kind": "virtual",
				"binding": {"group": SOLENOID, "device": 11},
				"aliases": aliases, "availability": "used",
				"physical": {"notes": "Synthetic: GTS80_vblank publishes lamp 1's driver state, the T (tilt) relay, here. It rises on a tilt (tilt-26 and tilt-57 runs) and is pulsed in the lamp-driver test with lamp 1. At the pinned 46e1a01a riot6532_2b_w also writes lamp 1's latch bit to physical solenoid output 11, so it reads the same with physical or modulated solenoid output enabled. At 97aa922b, the revision of the harness runs, only binary mode published it: core_getSol then read solenoids 1-28 from physicOutputState, which System 80 wrote only for 1-9, so this address read 0 in that mode."},
				"provenance": provenance(CORE_SOURCE, CURRENT_CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["tilt-26"], RUN_SOURCE["lamp-driver-test"]),
				"spatial": not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			})
	for address, identifier, label, button in (
		(45, "virtual.right-flipper-power-synthetic", "Right Flipper Power (Synthetic)", 112),
		(46, "virtual.right-flipper-hold-synthetic", "Right Flipper (Synthetic)", 112),
		(47, "virtual.left-flipper-power-synthetic", "Left Flipper Power (Synthetic)", 114),
		(48, "virtual.left-flipper-hold-synthetic", "Left Flipper (Synthetic)", 114),
	):
		devices.append({
			"id": identifier, "label": label, "kind": "virtual",
			"binding": {"group": SOLENOID, "device": address},
			"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
			"availability": "used",
			"physical": {
				"notes": (
					f"Synthetic: core_updateSw sets this bit from the flipper button {button} while solenoid 10 (game on) is set; there is no driver "
					"output behind it. The gameplay run publishes it only during play. It does not say which flippers move: the cabinet button powers "
					"the upper playfield's two flippers on its side through the U relay's normally closed contact and the lower playfield's flipper "
					"through the L relay's normally open contact (page 45), so a consumer gates it with lamps 16 and 17, as the retained table's "
					"SolLFlipper/SolRFlipper do."
				),
			},
			"provenance": provenance(CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["gameplay-causality"], MANUAL_SOURCE, VPX_SCRIPT_SOURCE),
			"spatial": not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
		})
	return devices


# Lamp connector pins from the driver board sheet (printed pages 25-26), wires from page 44.
LAMP_CONNECTOR = {
	0: "A3J3-A (overbar)", 1: "A3J3-B (overbar)", 2: "A3J5-2", 3: "A3J3-C (overbar) and A3J2-1",
	4: "A3J2-2", 5: "A3J2-3", 6: "A3J2-5", 7: "A3J2-4", 8: "A3J2-10", 9: "A3J2-9", 10: "A3J2-7", 11: "A3J2-8",
	12: "A3J3-25", 13: "A3J3-24", 14: "A3J3-22", 15: "A3J3-23", 16: "A3J3-13", 17: "A3J3-14", 18: "A3J3-16", 19: "A3J3-15",
	20: "A3J3-21", 21: "A3J3-20", 22: "A3J3-18", 23: "A3J3-19", 24: "A3J3-9", 25: "A3J3-10", 26: "A3J3-12", 27: "A3J3-11",
	28: "A3J3-Y", 29: "A3J3-X", 30: "A3J3-V", 31: "A3J3-W", 32: "A3J3-5", 33: "A3J3-6", 34: "A3J3-K", 35: "A3J3-7",
	36: "A3J4-1", 37: "A3J4-2", 38: "A3J4-4", 39: "A3J4-3", 40: "A3J3-4", 41: "A3J3-3", 42: "A3J3-T", 43: "A3J3-2",
	44: "A3J3-D", 45: "A3J3-F", 46: "A3J3-P", 47: "A3J3-M", 48: "A3J3-E", 49: "A3J3-H", 50: "A3J3-R", 51: "A3J3-N",
}
LAMP_WIRE = {
	3: "588", 4: "500", 5: "511", 6: "522", 7: "533", 8: "544", 9: "555", 10: "577", 11: "566", 12: "100", 13: "111", 14: "122", 15: "133", 16: "144", 17: "155", 18: "166", 19: "177",
	20: "300", 21: "311", 22: "322", 23: "333", 24: "344", 25: "355", 26: "366", 27: "377", 28: "500", 29: "511", 30: "522", 31: "533",
	32: "544", 33: "555", 34: "566", 35: "577", 36: "700", 37: "711", 38: "722", 39: "733", 40: "744", 41: "755", 42: "766", 43: "777",
	44: "800", 45: "811", 46: "822", 47: "833", 48: "844", 49: "855", 50: "866", 51: "877", 0: "288", 1: "277",
}
A13_LAMPS = frozenset(range(4, 12)) | frozenset(range(32, 44))

# address: (label, location, extra note)
PLAYFIELD_LAMPS: dict[int, tuple[str, str, str]] = {
	4: ("3 Pos. Bank Special (Lower Playfield)", "lower playfield, the red WHEN LIT insert beside the white three-bank", ""),
	5: ("\"+1X\" Scoring (L) (Lower Playfield)", "lower playfield, left g-force accelerator insert", ""),
	6: ("\"+1X\" Scoring (R) (Lower Playfield)", "lower playfield, right g-force accelerator insert", "The retained table omits lamp 6 from its Lights() list but drives its insert in UpdateLamps."),
	7: ("Left Spinning Target", "upper playfield, left lane below the spinner", ""),
	19: ("Hole Lights (Arrows) (Lower Playfield)", "lower playfield, three blue arrow inserts pointing at the capture hole", "Three bulbs: the location drawing prints L19 three times."),
	20: ("Loop Lights (Arrows) (Lower Playfield)", "lower playfield, three blue arrow inserts on the right", "Three bulbs: the location drawing prints L20 three times."),
	21: ("\"B\" Drop Target Light", "upper playfield, arrow insert in front of the left bank", ""),
	22: ("\"L\" Drop Target Light", "upper playfield, arrow insert in front of the left bank", ""),
	23: ("\"A\" Drop Target Light", "upper playfield, arrow insert in front of the left bank", ""),
	24: ("\"C\" Drop Target Light", "upper playfield, arrow insert in front of the left bank", ""),
	25: ("\"K\" Drop Target Light", "upper playfield, arrow insert in front of the left bank", ""),
	26: ("\"H\" Drop Target Light", "upper playfield, arrow insert in front of the right bank", ""),
	27: ("\"O\" Drop Target Light", "upper playfield, arrow insert in front of the right bank", ""),
	28: ("\"L\" Drop Target Light (Hole Bank)", "upper playfield, arrow insert in front of the right bank", ""),
	29: ("\"E\" Drop Target Light", "upper playfield, arrow insert in front of the right bank", ""),
	30: ("2X Multiplier", "upper playfield, round insert above the window", ""),
	31: ("3X Multiplier", "upper playfield, round insert above the window", ""),
	32: ("4X Multiplier", "upper playfield, round insert above the window", ""),
	33: ("5X Multiplier", "upper playfield, round insert above the window", ""),
	34: ("Top Lane #1 (10,000)", "upper playfield, left arc of lanes", ""),
	35: ("Top Lane #2 (Extra Ball)", "upper playfield, left arc of lanes", ""),
	36: ("Top Lane #3 (Special)", "upper playfield, left arc of lanes", ""),
	37: ("Top Hole #1 (Captive)", "upper playfield, below the capture hole on the left", "The blue capture-hole lamp the manual says flashes until a ball is captured once the spot targets are complete; the gameplay run makes it flash after 01-31."),
	38: ("Top Hole #2 (Extra Ball)", "upper playfield, below the capture hole on the left", ""),
	39: ("Right Return Rollover", "upper playfield, arrow insert at the right return lane", "The retained table binds Lights(39) to L39c; its L39a and L39b are the OUTLANE and RETURN arrows, which it drives from lamp 18."),
	40: ("Right Side Rollover", "upper playfield, right-hand lane", ""),
	41: ("#1 Top Rollover", "upper playfield, above the left top lane", ""),
	42: ("#2 Top Rollover", "upper playfield, above the middle top lane", ""),
	43: ("#3 Top Rollover", "upper playfield, above the right top lane", ""),
	44: ("#1 Drop Target Light (Lower Playfield)", "lower playfield, yellow insert beside the four-bank, nearest the player", ""),
	45: ("#2 Drop Target Light (Lower Playfield)", "lower playfield, yellow insert beside the four-bank", ""),
	46: ("#3 Drop Target Light (Lower Playfield)", "lower playfield, yellow insert beside the four-bank", ""),
	47: ("#4 Drop Target Light (Lower Playfield)", "lower playfield, yellow insert beside the four-bank, farthest from the player", ""),
	48: ("#1 Spot Target Light", "upper playfield, round insert beside the #1 spot target", "Driven by the inverted output of the latch that holds lamp 44 (Z12 Q1-bar, Q49): it is lit exactly when lamp 44 is off. PinMAME models this as public 48 = NOT 44."),
	49: ("#2 Spot Target Light", "upper playfield, round insert beside the #2 spot target", "Inverted latch output of lamp 45 (Z12 Q2-bar, Q50): lit exactly when lamp 45 is off."),
	50: ("#3 Spot Target Light", "upper playfield, round insert beside the #3 spot target", "Inverted latch output of lamp 46 (Z12 Q3-bar, Q51): lit exactly when lamp 46 is off."),
	51: ("#4 Spot Target Light", "upper playfield, round insert beside the #4 spot target", "Inverted latch output of lamp 47 (Z12 Q4-bar, Q52): lit exactly when lamp 47 is off."),
}
# Lamp-driven devices: address: (id, label, kind, part, location, note)
LAMP_DEVICES: dict[int, tuple[str, str, str, str, str, str]] = {
	8: ("coil.lower-ball-gate", "Lower Playfield Ball Gate", "coil", "A-16570", "lower playfield, the gate at the end of the entry track",
		"Remote transistor Q3 (2N5875) 'BALL GATE' in the lower-playfield block of page 44, fed from the light box (A10P4-6) and fused by F19 'Ball Return Gate 24VDC'. It releases the ball waiting on the track switch (53) onto the lower playfield: the gameplay run pulses lamp 8 once when 53 closes with the lower playfield selected, and the retained table kicks the ball out of sw53 on it. Placed at the square opening of the gate."),
	12: ("coil.lower-hole-kicker", "Lower Playfield Hole Kicker", "coil", "A-16570", "lower playfield, the capture hole at the lower left",
		"Remote transistor Q4 (2N5875) 'HOLE KICKER' (L) on page 44, coil chart HOLE KICKER (L) A-16570. The lower capture hole holds a ball for multiball; the manual says the lower ball is released first when multiball starts and all captive balls are ejected at game over. The lamp-driver test pulses it in its chase; the retained table kicks sw42 on it and starts its multiball lighting."),
	13: ("coil.upper-hole-kicker", "Upper Playfield Hole Kicker", "coil", "A-16570", "upper playfield, the capture hole at the left edge",
		"Remote transistor Q1 (2N5875) 'HOLE KICKER' on page 44, fused by F15 'Outhole, Hole Kicker 24VDC'. While the capture is not enabled the ROM kicks a ball in the hole straight out (repeated pulses while 05 is held, gameplay run); once the four spot targets enable it the ball is held, and it is ejected at the end of the player's turn (the gameplay run's drain)."),
	14: ("coil.ball-lift-kicker", "Ball Lift Kicker (Re-entry Tube)", "coil", "A-4893", "lower playfield, foot of the re-entry tube at the backbox end",
		"Remote transistor Q5 (2N5875) 'BALL LIFT KICKER' on page 44, coil A-4893, fused by F17 6 1/4 AMP 'Kicker (to upper playfield)'. It kicks a ball from the ball tube kicker switch (43) up the tube to the upper playfield: the gameplay run pulses it when 43 closes. The retained table kicks sw43 on it."),
	15: ("coil.trough-ball-gate", "Ball Gate (Trough Release)", "coil", "A-16570", "below the upper playfield, the ball return trough's exit to the shooter lane",
		"Remote transistor Q2 (2N5875) 'BALL GATE (CARDHOLDER)' on page 44, fused by F16 'Trough Ball Gate 24VDC'. It releases a ball from the ball return trough to the shooter lane: the ROM holds it for 2.5 s at every serve (gameplay and high-game-to-date runs), and the retained table's ReleaseBall kicks its trough exit (kicker1) on it. Placed at the wire of the gate, as two photographs of the stripped board show it."),
	18: ("coil.reentry-wireform-gate", "Wireform Ball Gate (Re-entry Gate)", "coil", "A-17564", "upper playfield, right side, where the re-entry tube returns the ball",
		"Driven directly by the driver board line A3J3-16 (L18), 'WIREFORM BALL GATE' on page 44, coil A-17564. Energized it closes the re-entry gate, and a ball lifted from the lower playfield is lost down the outlane; released, the gate is open and leads the ball back onto the upper playfield. The manual says that completing a lower bank opens the gate and that the upper pop bumpers and ten point switches close it: the ROM turns this driver off at the last target of either bank and on again at contacts 34 and 06 (reentry-gate run), and it has it on from the start of a game. The manual also opens the gate when the ball crosses the flashing right return rollover, and keeps it open in 3-ball play. Placed at the hole of the gate's pivot; the parts drawing of the upper playfield draws the Ball Return Gate, A-21160, there. A switch on the gate changes the light between the RETURN and OUTLANE arrows, a circuit of its own (gi.gate-arrows). The retained table swings its Flipper1 diverter on it, and lights its RETURN arrow while the lamp is off and its OUTLANE arrow while it is on."),
}
RELAYS: dict[int, tuple[str, str, str, str, str]] = {
	0: ("relay.game-over-q", "Game Over (Q) Relay", "under the playfield", "A-16890",
		"The Q relay, energized while a game is in play (the gameplay run raises lamp 0 at the Credit press, and the slam run drops it). Its contacts, with the T relay's, switch the +38V flipper and +24V kicking-rubber supplies (page 45). PinMAME publishes it, gated by the T relay, as solenoid 10. The manual's initialization chart: 'GAME OVER (Q) AND TILT RELAY (T) (UNDER PLAYFIELD) ARE PULSED ON/OFF'."),
	1: ("relay.tilt-t", "Tilt (T) Relay", "under the playfield", "A-16890",
		"The T relay, energized on a tilt (tilt-26 and tilt-57 runs). Its contacts cut the flipper and kicking-rubber supplies and the 6.3 V AC of the playfield illumination, which every pop bumper lamp hangs on, and light the light box's TILT lamp (pages 36, 44 and 45). So the pop bumper lamps go off on a tilt with the rest. The manual's tilt mode (printed page 6) says instead 'When the game is tilted, all the playfield lamps go off except the pop bumper lights'; a machine that a loose connector held in tilt shows the wiring sheet is right: its owner reports no lights on the playfield while TILT is lit, and the photograph shows the pop bumper caps dark. PinMAME publishes its state as solenoid 11."),
	16: ("relay.upper-playfield-u", "Upper Playfield (U) Relay", "upper playfield wiring, under the playfield", "A-16890",
		"Driver board line A3J3-13 (L16), 'U RELAY' on page 44. Energized while the ball is on the lower playfield (the gameplay run raises it when the black hole rollover 33 closes and releases it when 43 lifts the ball back). Its normally closed contacts carry the cabinet flipper buttons to the four upper flippers and the 6.3 V AC to the upper pop bumper lamps, the hole lamp and the upper playfield illumination (page 45), so energizing it disables the upper flippers and darkens the upper playfield. The retained table runs its upper flippers and upper G.I. only while lamp 16 is off."),
	17: ("relay.lower-playfield-l", "Lower Playfield (L) Relay", "lower playfield", "A-16890",
		"Driver board line A3J3-14 (L17), 'L RELAY' in the lower-playfield block of page 44. Energized together with the U relay while the ball is on the lower playfield. Its normally open contacts carry the flipper buttons to the two lower flippers, the 6.3 V AC to the lower playfield illumination and its two pop bumper lamps, and the switched +24V DC to the lower kicking rubber and kicking target (page 45). The retained table runs its lower flippers, lower bumper caps and lower G.I. only while lamp 17 is on."),
}


def lamp_outputs() -> list[dict[str, Any]]:
	devices: list[dict[str, Any]] = []
	lamp_refs = (MANUAL_SOURCE, MANUAL_IDOC_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUN_SOURCE["lamp-driver-test"])
	for address in range(64):
		aliases = [{"namespace": "pinmame.lamp", "value": str(address)}]
		if address < 52:
			aliases.append({"namespace": "manual.address", "value": f"L{address}"})
		transistor = (f"Q{address + 1}" if address < 48 else f"Q{address + 1} (inverted latch output)") + (" MPS-A13" if address in A13_LAMPS else " MPS-U45")
		wiring = {"board": "A3 driver board", "drive_connection": LAMP_CONNECTOR.get(address, ""), "driver_transistor": transistor}
		if address in LAMP_WIRE:
			wiring["drive_wire"] = LAMP_WIRE[address]
		if address in PLAYFIELD_LAMPS:
			label, location, extra = PLAYFIELD_LAMPS[address]
			lower = location.startswith("lower playfield")
			spatial = located(f"lamp.{slug(label)}", "emitter", lower=lower)
			count = len(spatial["placements"])
			notes = f"#44 bulb (page 44 note 3)." + (f" {extra}" if extra else "") + " The lamp-driver test lights it in its ascending chase." + (" " + LOWER_NOTE if lower else "")
			devices.append({
				"id": f"lamp.{slug(label)}", "label": label, "kind": "lamp",
				"binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "used",
				"physical": {"location": location, "notes": notes, **({"quantity": count} if count > 1 else {})},
				"wiring": {**wiring, "nominal_voltage_v": 6, "voltage_type": "dc", "power_connection": "+6V DC (wire 255) rectified from the controlled-lamp 8VAC winding, fuse F5 10 Amp"},
				"provenance": provenance(*lamp_refs, VPX_SCRIPT_SOURCE),
				"spatial": spatial,
			})
		elif address == 3:
			devices.append({
				"id": "lamp.shoot-again", "label": "Shoot Again", "kind": "lamp",
				"binding": {"group": LAMP, "device": 3}, "aliases": aliases, "availability": "used",
				"physical": {
					"location": "upper playfield between the flippers, and the light box",
					"quantity": 2,
					"notes": (
						"One driver (Z1 Q4, transistor Q4) feeds two bulbs: A3J3-C (overbar) 'L3 SHOOT AGAIN (PLAYBOARD)' and A3J2-1 'L2 SHOOT AGAIN "
						"(LIGHTBOX)' on the driver board sheet; the lamp-driver test lights it first in its chase. Only the playfield bulb is placed."
					),
				},
				"wiring": wiring,
				"provenance": provenance(*lamp_refs, VPX_SCRIPT_SOURCE),
				"spatial": located("lamp.shoot-again", "emitter"),
			})
		elif address in LAMP_DEVICES:
			identifier, label, kind, part, location, note = LAMP_DEVICES[address]
			lower = location.startswith("lower playfield")
			devices.append({
				"id": identifier, "label": label, "kind": kind,
				"binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "used",
				"physical": {"location": location, "part_number": part, "notes": f"A coil on a lamp driver: {note}" + (" " + LOWER_NOTE if lower else "")},
				"wiring": {**wiring, "nominal_voltage_v": 24, "voltage_type": "dc"},
				"provenance": provenance(*lamp_refs, RUN_SOURCE["gameplay-causality"], *((RUN_SOURCE["reentry-gate"],) if address == 18 else ()), VPX_SCRIPT_SOURCE),
				"spatial": located(identifier, "effect", lower=lower),
			})
		elif address in RELAYS:
			identifier, label, location, part, note = RELAYS[address]
			devices.append({
				"id": identifier, "label": label, "kind": "relay",
				"binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "used",
				"roles": [f"internal.{identifier.split('.', 1)[1]}"],
				"physical": {"location": location, "part_number": part, "notes": note},
				"wiring": wiring,
				"provenance": provenance(*lamp_refs, RUN_SOURCE["gameplay-causality"], RUN_SOURCE["tilt-26"], VPX_SCRIPT_SOURCE, *((TILTED_MACHINE_SOURCE,) if address == 1 else ())),
				"spatial": not_applicable("internal_nonvisual", MANUAL_SOURCE, MANUAL_IDOC_SOURCE),
			})
		elif address == 2:
			devices.append({
				"id": "coil.coin-lockout", "label": "Coin Lockout Coil", "kind": "coil",
				"binding": {"group": LAMP, "device": 2}, "aliases": aliases, "availability": "used", "roles": ["cabinet.coin-lockout"],
				"physical": {
					"location": "cabinet, coin door",
					"part_number": "A-16890",
					"notes": (
						"Z1 Q3 (transistor Q3) on A3J5-2, 'COIN LOCKOUT COIL'; the coil chart's A-16890 covers the 'Q, T, AND COIN LOCKOUT RELAYS'. "
						"Energized while the game accepts coins (manual initialization chart) and dropped by a slam ('All coins will be rejected'); "
						"the lamp-driver test pulses it twice after the Q and T relays. The retained table drives its four upper pop-bumper cap lights "
						"from lamp 2, a table defect: those lamps are on the 6.3 V AC illumination behind the T and U relay contacts (page 45)."
					),
				},
				"wiring": wiring,
				"provenance": provenance(*lamp_refs, VPX_SCRIPT_SOURCE),
				"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
			})
		elif address == 9:
			devices.append({
				"id": "control.sound-16", "label": "Sound 16 Line", "kind": "control_signal",
				"binding": {"group": LAMP, "device": 9}, "aliases": aliases, "availability": "used", "roles": ["internal.sound-16"],
				"physical": {
					"location": "backbox, to the sound/speech board",
					"notes": (
						"Z3 Q2 (transistor Q10) on A3J2-9 is printed 'SOUND 16' on the driver board sheet: the fifth sound-command bit beside SOUND "
						"1-8 on A3J5, which the sound board test jumpers at A6J1-2. riot6532_2a_w adds 0x10 to the sound command while lamp 9 is on, "
						"and the gameplay run shows it pulsing with scoring sounds. Not a lamp."
					),
				},
				"wiring": wiring,
				"provenance": provenance(*lamp_refs, RUN_SOURCE["gameplay-causality"]),
				"spatial": not_applicable("internal_nonvisual", MANUAL_IDOC_SOURCE, CORE_SOURCE),
			})
		elif address in (10, 11):
			hgtd = address == 10
			devices.append({
				"id": "lamp.high-game-to-date-lightbox" if hgtd else "lamp.game-over-lightbox",
				"label": "High Game to Date (Light Box)" if hgtd else "Game Over (Light Box)",
				"kind": "lamp", "binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "used",
				"roles": ["cabinet.lightbox"],
				"physical": {
					"location": "backbox light box",
					"notes": (
						f"Z3 {'Q3 (transistor Q11) on A3J2-7' if hgtd else 'Q4 (transistor Q12) on A3J2-8'}: the A3J2 lines run to the light box. "
						f"The driver board sheet labels this line {'L11' if hgtd else 'L10'}, the reverse of the Q1-Q4 order every other latch "
						"follows (Q3 'L11', Q4 'L10'); PinMAME's address follows the latch order, so the connector here follows the drawn "
						"transistor line rather than the printed label, and the ROM's behaviour below follows PinMAME's address. "
						+ (
							"The ROM lights it for 2.5 s at every ball release, exactly while all four player displays and the lower playfield display "
							"show the high game to date (high-game-to-date run: 770000 with lamp 10 lit), which the manual describes at III.A.5.b; "
							"the light box sheet (printed page 36) draws HIGH GAME TO DATE on this pin, and other System 80 tables in the pinned script "
							"corpus bind lamp 10 to HIGH SCORE TO DATE."
							if hgtd else
							"The ROM flashes it at about 2 Hz through game-over attract mode, stops it when a game starts and resumes it after a slam "
							"(high-game-to-date and slam runs), as the manual's 'GAME OVER lamp continually flashes' describes; the light box sheet (printed page 36) draws GAME OVER LIGHT on this pin, the backglass photograph "
							"shows a round GAME OVER legend, and other System 80 tables in the pinned script corpus bind lamp 11 to GAME OVER."
						)
					),
				},
				"wiring": wiring,
				"provenance": provenance(*lamp_refs, RUN_SOURCE["high-game-to-date"], IPDB_SOURCE, SISTER_SCRIPTS_SOURCE, *((RUN_SOURCE["slam"],) if not hgtd else ())),
				"spatial": not_applicable("cabinet_or_service", MANUAL_IDOC_SOURCE, CORE_SOURCE),
			})
		elif 52 <= address <= 60:
			solenoid = address - 51
			devices.append({
				"id": f"virtual.solenoid-{solenoid}-lamp-mirror", "label": f"Solenoid {solenoid} Mirror (Physical-Output Mode)", "kind": "virtual",
				"binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "optional",
				"physical": {"notes": f"In PinMAME's physical-output mode riot6532_2a_w writes solenoid {solenoid} to physical lamp output {address} as well ('solenoids are often also used to drive flashers in parallel'); in binary mode it is constant 0. No Black Hole flasher is wired in parallel with a solenoid."},
				"provenance": provenance(CORE_SOURCE, CONTROLLER_SOURCE),
				"spatial": not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			})
		else:
			devices.append({
				"id": f"virtual.unused-lamp-{address}", "label": f"Unused Lamp Address {address}", "kind": "virtual",
				"binding": {"group": LAMP, "device": address}, "aliases": aliases, "availability": "unused",
				"physical": {"notes": "Within PinMAME's 64 System 80 lamp outputs but written by no latch and no solenoid mirror: constant 0 in both output modes."},
				"provenance": provenance(CORE_SOURCE, CONTROLLER_SOURCE),
				"spatial": not_applicable("virtual", CORE_SOURCE, CONTROLLER_SOURCE),
			})
	return devices


PHYSICAL_GI = "physical.output.gi"
NO_ADDRESS = " It has no driver and no PinMAME address; the binding is this record's own."
STRING_RETURN = {"return_connection": "A12P8-1, 6.3V AC RETURN", "return_wire": "000"}
# number: (id, label, location, bulb, note, wiring, bulbs when the device is not on a playfield, role)
ILLUMINATION: dict[int, tuple[str, str, str, str, str, dict[str, Any], int, str]] = {
	1: ("gi.upper-playfield", "Upper Playfield Illumination", "upper playfield", "",
		"6.3 V AC through the normally closed contacts of the T relay (lamp 1) and the U relay (lamp 16): dark during a tilt and while the ball plays on the lower "
		"playfield. The sheet lists POP BUMPERS (4), HOLE (1) and UPPER PLAYFIELD ILLUMINATION with its quantity left blank. The board has 25 round holes of lamp size "
		"without an insert; eight of them hold switch blades or the pivot of the re-entry gate, and a photograph shows a bulb or a lamp socket at each of the other 17. "
		"With one bulb in each pop bumper that makes 21. The sheet's hole lamp is one of the 17; the pictures do not tell which.",
		{"board": "A12 transformer panel", "nominal_voltage_v": 6.3, "voltage_type": "ac", "power_connection": "A12P8-2 (wire 066), fuse F6 10A, through T and U contacts", "power_wire": "788", **STRING_RETURN}, 0, ""),
	2: ("gi.lower-playfield", "Lower Playfield Illumination", "lower playfield", "",
		"6.3 V AC through the normally closed contact of the T relay (lamp 1) and the normally open contact of the L relay (lamp 17): lit only while the ball plays on "
		"the lower playfield, and dark during a tilt. The sheet lists PLAYFIELD ILLUMINATION with its quantity left blank and POP BUMPERS (2). Of the board's round holes "
		"of lamp size four hold bulbs in the photographs, and the others hold the blades of the kicking rubber's switches, a ten point switch and the rollunder. With one "
		"bulb in each pop bumper that makes six.",
		{"board": "A12 transformer panel", "nominal_voltage_v": 6.3, "voltage_type": "ac", "power_connection": "A9J8/A9P8-14 (wire 788) through T and L contacts", "power_wire": "077", "return_connection": "A9J8/A9P8-10", "return_wire": "000"}, 0, ""),
	3: ("gi.window-lamps", "Window Lamps Over the Lower Playfield", "under the upper playfield, around the window, shining down", "#313",
		"The LOWER PLAYFIELD ILLUMINATION of #313 lamps, which the sheet counts as (9): +24 V DC, switched by the T and Q relays, through a normally open contact of the L relay (lamp 17), so lit while "
		"the ball plays on the lower playfield. Nine sockets around the window on the underside of the upper playfield, seen in two photographs of wired undersides.",
		{"board": "A12 transformer panel", "nominal_voltage_v": 24, "voltage_type": "dc", "power_connection": "A9J8/A9P8-9, SWITCHED +24V DC through the L contact", "power_wire": "888", "return_connection": "A12P1, ground"}, 0, ""),
	4: ("gi.gate-arrows", "RETURN and OUTLANE Arrows", "upper playfield, the two yellow arrows at the re-entry gate", "",
		"Two lamps on +6 V DC through a normally closed contact of the T relay and the changeover switch 'ON GATE SW.' of the re-entry gate. The switch is drawn with "
		"the contact of the arrow RETURN (wire 400) closed and that of OUTLANE (wire 411) open. So exactly one is lit outside a tilt: RETURN while the gate is open "
		"(lamp 18 off), OUTLANE while it is closed (lamp 18 on). The controller does not read the switch. The retained table lights the arrows the same way from lamp 18.",
		{"board": "A12 transformer panel", "nominal_voltage_v": 6, "voltage_type": "dc", "power_connection": "A12P8-4, +6V DC through a T contact and the gate switch", "power_wire": "255"}, 0, ""),
	5: ("gi.light-box", "Light Box Name and Scene Lamps", "backbox", "#44 or #455",
		"The light box sheet (printed pages 35 and 36) counts 50 NAME AND SCENE LAMPS, '#44 or #455 flashing', on 6.3 V AC without a relay contact: lit whenever the "
		"machine is on, a tilt included.",
		{"board": "A12 transformer panel", "nominal_voltage_v": 6.3, "voltage_type": "ac", "power_connection": "A12P4-7, fuse F7 15A", "power_wire": "077", "return_connection": "A12P4-8", "return_wire": "000"}, 50, "cabinet.backglass"),
	6: ("gi.coin-chutes", "Coin Chute Illumination", "front door", "",
		"Three lamps on the front door, on the 6.3 V AC of the playboard illumination but ahead of the relay contacts, so a tilt leaves them lit (printed page 48).",
		{"board": "A12 transformer panel", "nominal_voltage_v": 6.3, "voltage_type": "ac", "power_connection": "A12J7/A12P7-3, fuse F6 10A", "power_wire": "066", "return_connection": "A12J7/A12P7-1", "return_wire": "000"}, 3, "cabinet.coin-door"),
}


def illumination() -> list[dict[str, Any]]:
	devices = []
	for number, (identifier, label, location, bulb, note, wiring, count, role) in ILLUMINATION.items():
		lower = number == 2
		spatial = not_applicable("cabinet_or_service", MANUAL_SOURCE) if role else located(identifier, "emitter", MANUAL_SOURCE, lower=lower)
		devices.append({
			"id": identifier, "label": label, "kind": "gi",
			"binding": {"group": PHYSICAL_GI, "device": number}, "aliases": [], "availability": "used",
			**({"roles": [role]} if role else {}),
			"physical": {
				"location": location, "quantity": count or len(spatial["placements"]), **({"part_number": bulb} if bulb else {}),
				"notes": note + NO_ADDRESS + (" " + LOWER_NOTE if lower else ""),
			},
			"wiring": wiring,
			"provenance": provenance(MANUAL_SOURCE, *((TILTED_MACHINE_SOURCE,) if number == 1 else (RUN_SOURCE["reentry-gate"], VPX_SCRIPT_SOURCE) if number == 4 else ()), *(() if role else (MEASUREMENT_SOURCE,))),
			"spatial": spatial,
		})
	return devices


def gi_outputs() -> list[dict[str, Any]]:
	return illumination() + [{
		"id": "virtual.gi-0-tilt-relay-model", "label": "PinMAME GI Channel 0 (Tilt Relay Model)", "kind": "virtual",
		"binding": {"group": GI, "device": 0},
		"aliases": [{"namespace": "pinmame.gi", "value": "0"}],
		"availability": "optional",
		"physical": {
			"notes": (
				"MACHINE_INIT(gts80) declares one GI output that riot6532_2b_w fills from lamp 1's latch bit at the pinned 46e1a01a, as a reversed "
				"#44 bulb lit while the T (tilt) relay is released, in physical-GI mode only; in binary mode it is constant 0. At 97aa922b it "
				"copied lamp 0, the Q relay, instead. It is not a Black Hole G.I. string: the upper "
				"playfield illumination runs on 6.3 V AC through the T and U relay contacts and the lower playfield illumination through the L relay "
				"(page 45), so a recreation lights them from lamps 1, 16 and 17."
			),
		},
		"provenance": provenance(CORE_SOURCE, CURRENT_CORE_SOURCE, CONTROLLER_SOURCE, MANUAL_SOURCE),
		"spatial": not_applicable("virtual", CURRENT_CORE_SOURCE, CONTROLLER_SOURCE),
	}]


# --- Displays ----------------------------------------------------------------------------------------

def displays() -> list[dict[str, Any]]:
	refs = (CORE_SOURCE, MANUAL_SOURCE, MANUAL_IDOC_SOURCE, RUN_SOURCE["solenoid-test"], RUN_SOURCE["high-game-to-date"])
	items: list[dict[str, Any]] = []
	for index, start in enumerate((2, 9, 22, 29)):
		items.append({
			"id": f"display.player-{index + 1}-score", "label": f"Player {index + 1} score, six digits", "kind": "segment",
			"controller_index": index, "segment_start": start, "width": 6, "physical_location": "cabinet_or_service",
			"provenance": provenance(*refs, IPDB_SOURCE),
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
		})
	status_refs = (CORE_SOURCE, MANUAL_SOURCE, MANUAL_IDOC_SOURCE, RUN_SOURCE["solenoid-test"], *SWITCH_TEST_SOURCES)
	for index, (identifier, label, start) in enumerate((
		("display.credits-tens", "Credits, tens digit (status display, left pair)", 40),
		("display.credits-units", "Credits, units digit (status display, left pair)", 41),
		("display.ball-in-play-tens", "Ball in play / status, tens digit (status display, right pair)", 42),
		("display.ball-in-play-units", "Ball in play / status, units digit (status display, right pair)", 43),
	), start=4):
		items.append({
			"id": identifier, "label": label, "kind": "segment",
			"controller_index": index, "segment_start": start, "width": 1, "physical_location": "playfield",
			"provenance": provenance(*status_refs),
			"spatial": located(identifier, "display", MANUAL_SOURCE, CORE_SOURCE),
		})
	items.append({
		"id": "display.lower-playfield-bonus", "label": "Lower playfield (bonus) display, six digits", "kind": "segment",
		"controller_index": 8, "segment_start": 50, "width": 6, "physical_location": "playfield",
		"provenance": provenance(*refs, IPDB_SOURCE),
		"spatial": located("display.lower-playfield-bonus", "display", MANUAL_SOURCE, CORE_SOURCE),
	})
	return items


# --- Drivers ------------------------------------------------------------------------------------------

SEVEN_DIGIT_OVERRIDES = tuple(
	(f"display.player-{index + 1}-score", start) for index, start in enumerate((2, 9, 22, 29))
)


def drivers() -> list[dict[str, Any]]:
	def seven_digit(run: str) -> list[dict[str, Any]]:
		return [
			{"target": target, "segment_start": start, "width": 7, "provenance": provenance(CORE_SOURCE, RUN_SOURCE[run])}
			for target, start in SEVEN_DIGIT_OVERRIDES
		]
	return [
		{
			"id": "blckhole", "clone_of": "gts80", "description": "Black Hole (rev. 4)", "flags": 0, "manufacturer": "Gottlieb", "year": "1981",
			"physical_compatibility": "identical",
			"variant_notes": (
				"Gottlieb game PROM 668-4 with the sound/speech PROMs 668-s1 and 668-s2 on the System 80 sound/speech board (SNDBRD_GTS80SS_VOTRAX, "
				"Votrax SC-01 speech) and the stock u2_80/u3_80 system ROMs; display layout dispNumeric2. Every harness run except the variant checks "
				"uses this driver. The manual's PROM list names game PROM 668/2 for games with sound and speech; rev. 4 is PinMAME's root."
			),
		},
		{
			"id": "blkhole2", "clone_of": "blckhole", "description": "Black Hole (rev. 2)", "flags": 0, "manufacturer": "Gottlieb", "year": "1981",
			"physical_compatibility": "identical",
			"variant_notes": (
				"Gottlieb game PROM 668-2, the revision the manual's PROM list names (668/2), with the same sound/speech PROMs, system ROMs, display "
				"layout and init data as blckhole. Its solenoid and switch tests number the outputs and switches as blckhole's do (variant harness run)."
			),
		},
		{
			"id": "blkholea", "clone_of": "gts80s", "description": "Black Hole (Sound Only)", "flags": 0, "manufacturer": "Gottlieb", "year": "1981",
			"physical_compatibility": "compatible",
			"variant_notes": (
				"Game 668A: game PROM 668-a2 and sound PROM 668-a-s on the System 80 sound-only board (SNDBRD_GTS80S, no speech). The manual covers "
				"it: its PROM list names 668A/2 for 'GAMES WITH SOUND ONLY' and 668A/S, and printed page 29 tells how to fit the Sound Board in the "
				"sound/speech board's connector A6J1 with the A7 sound/speech power supply removed. IPDB says multiball, speech and the rotating "
				"backglass disc are on non-export games only. The playfield, the driver outputs and the switch matrix are the same: its solenoid and "
				"switch tests number them as blckhole's do (variant harness run). It reads the sound-only board's DIPs 41-42 instead of the "
				"sound/speech bank 33-40. PinMAME roots it under gts80s rather than blckhole, which is why the catalog once gave it its own record."
			),
		},
		{
			"id": "blkhole7", "clone_of": "blckhole", "description": "Black Hole (7-digit conversion)", "flags": 0, "manufacturer": "Oliver", "year": "2008",
			"physical_compatibility": "compatible",
			"variant_notes": (
				"Oliver 2008 seven-digit conversion: replacement system ROMs u2g807dc/u3g807dc with the stock 668-4 game PROM and sound/speech PROMs "
				"on the same System 80 boards, driving seven-digit player displays (dispNumeric4). The four player displays are seven digits at the "
				"same memory starts (see display_overrides); the lower playfield display keeps six digits at 50. Outputs and switches number as "
				"blckhole's (variant harness run). The retained table selects this driver by default (RomSet = 5)."
			),
			"display_overrides": seven_digit("blkhole7-service"),
		},
		{
			"id": "blkhol7s", "clone_of": "blkholea", "description": "Black Hole (Sound Only, 7-digit conversion)", "flags": 0, "manufacturer": "Oliver", "year": "2008",
			"physical_compatibility": "compatible",
			"variant_notes": (
				"Oliver 2008 seven-digit conversion of the sound-only game 668A: system ROMs u2g807dc/u3g807dc with game PROM 668-a2 and the "
				"sound-only board. Seven-digit player displays as blkhole7 (display_overrides); outputs and switches number as blckhole's (variant "
				"harness run)."
			),
			"display_overrides": seven_digit("blkhol7s-service"),
		},
	]


# --- Mechanisms ---------------------------------------------------------------------------------------

def mechanisms() -> list[dict[str, Any]]:
	game = RUN_SOURCE["gameplay-causality"]
	m = []

	def add(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> None:
		m.append({
			"id": identifier, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior,
			"provenance": provenance(*refs),
		})

	add("mech.ball-return-trough", "Outhole and ball return trough", "kicker",
		["coil.outhole-kicker", "coil.trough-ball-gate"], ["switch.outhole", "switch.3rd-position-ball-return-trough"],
		"Black Hole uses three balls (manual: 'THIS GAME REQUIRES 3 BALLS'; 'All three balls must be in the ball return trough to start a game'). "
		"A ball drained from the upper playfield lands in the outhole (switch 15), where the outhole kicker (solenoid 9) kicks it into the ball "
		"return trough below the playfield; the trough has one switch, at its third position (25). The ball gate (lamp 15, remote transistor Q2) "
		"releases a ball into the shooter lane: the ROM holds it for 2.5 s at every serve, with lamp 10 lighting the high game to date. The "
		"gameplay run shows 9 pulsing repeatedly while 15 is held and 15/10 at each serve once 25 is closed.",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, game, RUN_SOURCE["high-game-to-date"], VPX_SCRIPT_SOURCE)
	add("mech.upper-black-bank", "Upper B-L-A-C-K five-bank drop targets", "drop_target_bank",
		["coil.upper-black-bank-reset"], [f"switch.{slug(UPPER_SWITCHES[a][0])}" for a in (3, 13, 23, 4, 14)],
		"Five drop targets on the left, B (03) at the lower end to K (14) at the upper end, reset by solenoid 2. Completing the bank resets it "
		"(gameplay run: solenoid 2 pulses after K) and lights the spinner; completing the lamp sequence in order lights a g-force lamp on the lower "
		"playfield.",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.upper-hole-bank", "Upper H-O-L-E four-bank drop targets", "drop_target_bank",
		["coil.upper-hole-bank-reset"], [f"switch.{slug(UPPER_SWITCHES[a][0])}" for a in (2, 12, 22, 32)],
		"Four drop targets on the right, H (02) at the upper end to E (32) at the lower end, reset by solenoid 1 (gameplay run: solenoid 1 pulses "
		"after E). Completing the sequence lights the right side rollover.",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.upper-capture-hole", "Upper playfield capture hole", "kicker",
		["coil.upper-hole-kicker"], ["switch.ball-kicker-hole-switch-upper-capture-hole"],
		"A kick-out hole at the left edge (switch 05, kicker lamp 13). Until the four yellow spot targets (01-31) are completed the ROM kicks the "
		"ball straight back out (repeated lamp 13 pulses while 05 is held); once they are, the blue capture lamp (37) flashes and the next ball in "
		"the hole is held while a new ball is served. A captured upper ball is ejected at the end of the player's turn and at game over (gameplay "
		"run: lamp 13 pulses as the ball drains).",
		MANUAL_IDOC_SOURCE, MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.playfield-select-relays", "Upper (U) and lower (L) playfield relays", "other",
		["relay.upper-playfield-u", "relay.lower-playfield-l"], ["switch.black-hole-rollover", "switch.ball-tube-kicker-switch"],
		"Black Hole's two playfields share one pair of flipper buttons. The U relay (lamp 16) breaks, through normally closed contacts, the "
		"buttons' feed to the four upper flippers and the 6.3 V AC to the upper playfield, pop bumper and hole lamps; the L relay (lamp 17) makes, "
		"through normally open contacts, the feed to the two lower flippers, the lower playfield illumination, its two pop bumper lamps and the "
		"nine lamps around the window (page 45). When the ball rolls through the black hole rollover (33) the ROM energizes both "
		"(gameplay run), so the upper playfield goes dark and its flippers dead while the lower one plays; when the ball tube kicker (43) lifts "
		"the ball back up, both release.",
		MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.lower-entry-and-ball-gate", "Lower playfield entry track and ball gate", "gate",
		["coil.lower-ball-gate"], ["switch.track-switch"],
		"A ball that drops through the black hole runs down a track to the lower playfield, where it waits on the track switch (53) at the lower "
		"ball gate (lamp 8, remote transistor Q3). The ROM opens the gate once to put the ball into play (gameplay run). Because it hangs on a lamp "
		"driver, the ROM's lamp-driver test chase pulses it too.",
		MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.lower-yellow-bank", "Lower yellow four-bank drop targets", "drop_target_bank",
		["coil.lower-yellow-bank-reset"], [f"switch.{slug(LOWER_SWITCHES[a][0])}" for a in (40, 50, 60, 70)],
		"Four yellow drop targets on the lower playfield's left (40 nearest the player to 70), each with an insert (44-47) that lights when the "
		"matching right-side spot target is made. Completing the bank opens the re-entry gate and, with all targets lit, lights the extra ball; "
		"the bank resets (solenoid 5) only when the ball leaves the lower playfield (gameplay run).",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.lower-white-bank", "Lower white three-bank drop targets", "drop_target_bank",
		["coil.lower-white-bank-reset"], [f"switch.{slug(LOWER_SWITCHES[a][0])}" for a in (41, 51, 61)],
		"Three white drop targets on the lower playfield's right (41 at the right end to 61). Completing the bank opens the re-entry gate, advances "
		"the upper rollunder value and awards the special when lit; it resets (solenoid 6) when the ball leaves the lower playfield (gameplay run).",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.lower-capture-hole", "Lower playfield capture hole", "kicker",
		["coil.lower-hole-kicker"], ["switch.lower-hole-kicker-switch-lower-capture-hole"],
		"A capture hole at the lower playfield's lower left (switch 42, kicker lamp 12), always active, with three blue arrows (lamp 19) flashing "
		"until a ball is captured. A captured ball is remembered from ball to ball; multiball starts when a ball reaches the lower playfield while "
		"both capture holes are occupied, and the lower ball is released first; all captive balls are ejected at game over. The retained harness "
		"runs do not reach a multiball, so they show the kicker only in the lamp-driver test.",
		MANUAL_IDOC_SOURCE, MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.ball-lift", "Ball lift and re-entry tube", "kicker",
		["coil.ball-lift-kicker"], ["switch.ball-tube-kicker-switch"],
		"Balls drain from the lower playfield past its flippers at the backbox end into the ball tube kicker (43), where the ball lift kicker "
		"(lamp 14, coil A-4893, fused 6 1/4 A) fires them up the clear re-entry tube to the upper playfield's right side. The gameplay run pulses "
		"lamp 14 and releases the U and L relays when 43 closes.",
		MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.reentry-gate", "Re-entry wireform gate", "diverter",
		["coil.reentry-wireform-gate"], [],
		"A wireform gate (lamp 18, coil A-17564) beside the right outlane, where the re-entry tube returns the ball. While its coil is off the gate is open and "
		"leads the lifted ball onto the upper playfield; energized, it is closed and the ball is lost down the outlane. The manual opens it when either lower bank is completed "
		"or the ball crosses the flashing right return rollover, and keeps it open in 3-ball play; upper pop bumpers and ten-point switches close it except in multiball. "
		"In the reentry-gate run the ROM turns the coil on at the start of a game, off at the last target of either lower bank, and on again at contact 34 or 06. A switch on the "
		"gate, not read by the controller, moves the light between the arrows RETURN and OUTLANE.",
		RUN_SOURCE["reentry-gate"], MANUAL_IDOC_SOURCE, MANUAL_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.game-over-and-tilt-relays", "Game over (Q) and tilt (T) relays", "other",
		["relay.game-over-q", "relay.tilt-t"], ["switch.tilt-switch-playboard", "switch.slam"],
		"The Q relay (lamp 0) energizes for a game and the T relay (lamp 1) on a tilt; together their contacts switch the +38 V flipper and +24 V "
		"kicking-rubber supplies, and T also the playfield illumination with every pop bumper lamp and the light box tilt lamp. The playboard tilt, the "
		"plumb bob and the ball roll tilt share switch 26; closing it once tilts the game (tilt-26 run); opening the slam switch (-1) ends it (slam run). PinMAME publishes Q-and-not-T as solenoid 10 and T as 11.",
		MANUAL_SOURCE, MANUAL_IDOC_SOURCE, RUN_SOURCE["tilt-26"], RUN_SOURCE["slam"], game, CORE_SOURCE)
	add("mech.right-flippers", "Right flippers (two upper, one lower)", "other",
		["virtual.right-flipper-power-synthetic", "virtual.right-flipper-hold-synthetic"], ["switch.right-flipper-button"],
		"The right cabinet button powers, through the U relay's normally closed contact, the upper playfield's two right flippers (the lower right "
		"flipper and the one above the right return lane), each through its own end-of-stroke switch, and, through the L relay's normally open "
		"contact, the lower playfield's right flipper (page 45; A-17875 coils). Only the Q and T relays enable them; the CPU never reads the "
		"button. In PinMAME the consumer drives 112 and gates 45/46 by lamps 16 and 17.",
		MANUAL_SOURCE, CORE_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.left-flippers", "Left flippers (two upper, one lower)", "other",
		["virtual.left-flipper-power-synthetic", "virtual.left-flipper-hold-synthetic"], ["switch.left-flipper-button"],
		"The left cabinet button powers the upper playfield's lower left flipper and its upper left flipper (on the left side above the left pop "
		"bumper) through the U relay, and the lower playfield's left flipper through the L relay (page 45). In PinMAME the consumer drives 114 and "
		"gates 47/48 by lamps 16 and 17.",
		MANUAL_SOURCE, CORE_SOURCE, game, VPX_SCRIPT_SOURCE)
	add("mech.upper-pop-bumpers", "Upper pop bumpers (4)", "other", [], ["switch.pop-bumpers-4"],
		"Four pop bumpers, each fired by its own switch through its own pop bumper driver board (1A8-4A8, A-1496 coils, fuses F10-F13) on the "
		"switched +38 V, not by the controller; the matrix switch 06 is their shared scoring contact. Their lamps are on the upper 6.3 V AC "
		"illumination behind the T and U contacts.",
		MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	add("mech.lower-pop-bumpers", "Lower pop bumpers (2)", "other", [], ["switch.lower-level-pop-bumpers-2"],
		"Two pop bumpers on the lower playfield, each fired by its own driver board (5A8, 6A8; fuses F21, F22); matrix switch 71 is their shared "
		"scoring contact.",
		MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	add("mech.upper-kicking-rubbers", "Upper kicking rubbers (2)", "other", [], ["switch.10-point-switches-5"],
		"Two kicking-rubber (slingshot) coils (A-1496), on the left beside the capture hole and on the right beside the window, each fired by two "
		"kicking-rubber switches, one on each side of its slot, through the T and Q contacts on the switched +24 V, not by the controller (page 45). The matrix sees the "
		"surrounding rubbers' ten-point contacts on 34.",
		MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	add("mech.lower-kicking-rubber-and-target", "Lower kicking rubber and kicking target", "other", [], ["switch.10-point-switches-and-kicking-target"],
		"On the lower playfield a kicking-rubber coil fired by two kicking-rubber switches and a kicking target (A-5194 coil) fired by its own "
		"switch, both on the +24 V behind the T and Q contacts, without a contact of the L relay (page 45); matrix switch 72 is their ten-point scoring contact.",
		MANUAL_SOURCE, VPX_SCRIPT_SOURCE)
	add("mech.left-spinner", "Left spinning target", "other", [], ["switch.left-spinning-target"],
		"A spinner in the left lane; switch 16 scores each revolution (100, 1,000 when lit by completing B-L-A-C-K).",
		MANUAL_IDOC_SOURCE, VPX_SCRIPT_SOURCE)
	return m


# --- Relationships -------------------------------------------------------------------------------------

def relationships() -> list[dict[str, Any]]:
	core = (CORE_SOURCE, CONTROLLER_SOURCE)
	items = [
		("relationship.q-relay-drives-game-on", "direct", "relay.game-over-q", "virtual.game-on", (*core, RUN_SOURCE["gameplay-causality"])),
		("relationship.t-relay-inhibits-game-on", "inverted", "relay.tilt-t", "virtual.game-on", (*core, RUN_SOURCE["tilt-26"])),
		("relationship.t-relay-drives-tilt-state", "direct", "relay.tilt-t", "virtual.tilt-relay-state", (*core, RUN_SOURCE["tilt-26"])),
		("relationship.spot-1-inverse-of-lamp-44", "inverted", "lamp.1-drop-target-light-lower-playfield", "lamp.1-spot-target-light", (*core, MANUAL_IDOC_SOURCE, RUN_SOURCE["lamp-driver-test"])),
		("relationship.spot-2-inverse-of-lamp-45", "inverted", "lamp.2-drop-target-light-lower-playfield", "lamp.2-spot-target-light", (*core, MANUAL_IDOC_SOURCE, RUN_SOURCE["lamp-driver-test"])),
		("relationship.spot-3-inverse-of-lamp-46", "inverted", "lamp.3-drop-target-light-lower-playfield", "lamp.3-spot-target-light", (*core, MANUAL_IDOC_SOURCE, RUN_SOURCE["lamp-driver-test"])),
		("relationship.spot-4-inverse-of-lamp-47", "inverted", "lamp.4-drop-target-light-lower-playfield", "lamp.4-spot-target-light", (*core, MANUAL_IDOC_SOURCE, RUN_SOURCE["lamp-driver-test"])),
	]
	for side, outputs in (("right", ("power", "hold")), ("left", ("power", "hold"))):
		for kind in outputs:
			items.append((f"relationship.game-on-gates-{side}-flipper-{kind}-synthetic", "relay_gated", "virtual.game-on", f"virtual.{side}-flipper-{kind}-synthetic", (*core, RUN_SOURCE["gameplay-causality"])))
	return [
		{"id": identifier, "kind": kind, "source": source, "destination": destination, "provenance": provenance(*refs)}
		for identifier, kind, source, destination, refs in items
	]


# --- Coverage and assembly ------------------------------------------------------------------------------

MISSING: list[str] = []


def callout_label(device: dict[str, Any]) -> str:
	"""How the location drawings print a switch or lamp; no other device has a callout there."""
	return f"{'SW' if device['kind'] == 'switch' else 'L'}{device['binding']['device']:0{2 if device['kind'] == 'switch' else 1}d}"


def settle_placements(definition: dict[str, Any]) -> None:
	"""Compare the placements with the location drawings, then refuse any that no comparison supports."""
	callouts = load_json(ROOT / CALLOUT_SEED)
	owners = {item["id"]: device for device in definition["inputs"] + definition["outputs"] for item in (device.get("spatial") or {}).get("placements", [])}
	for placement, check in callouts["checks"].items():
		if placement not in owners:
			raise RuntimeError(f"a callout is compared with {placement}, which the definition does not hold")
		if owners[placement]["kind"] not in ("switch", "lamp") or check["label"] != callout_label(owners[placement]):
			raise RuntimeError(f"{placement} is compared with callout {check['label']} of another part")
	decisions = drawing_callouts.apply_to_definition(definition, callouts, CALLOUT_SOURCE)["placements"]
	disagreeing = sorted(name for name, decision in decisions.items() if not decision["agrees"])
	if disagreeing:
		raise RuntimeError(f"the location drawings put these elsewhere: {disagreeing}")
	for collection in ("inputs", "outputs", "displays"):
		for device in definition[collection]:
			for item in (device.get("spatial") or {}).get("placements", []):
				refs = item["provenance"]["source_refs"]
				if item["id"] in decisions and CALLOUT_SOURCE not in refs:
					refs.append(CALLOUT_SOURCE)
				if item["provenance"]["status"] != "validated":
					raise RuntimeError(f"{item['id']} has no comparison of its own")
	placed = {item["id"] for collection in ("inputs", "outputs", "displays") for device in definition[collection] for item in (device.get("spatial") or {}).get("placements", [])}
	if placed != set(_seed_places()["places"]):
		raise RuntimeError(f"the photograph seed and the definition hold different places: {sorted(placed ^ set(_seed_places()['places']))}")


def build() -> dict[str, Any]:
	inputs = input_devices()
	outputs = solenoid_outputs() + lamp_outputs() + gi_outputs()
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID, "name": "Black Hole", "manufacturer": "Gottlieb", "year": 1981, "kind": "physical_pinball",
			"ipdb_id": 307, "opdb_id": "G41yq-MQP65", "model_number": "668",
			"playfield": {"units": "vpx", "width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "provenance": provenance(VPX_TABLE_SOURCE)},
		},
		"coverage": {
			"status": STATUS,
			"missing": MISSING,
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "validated",
				"recreation_knowledge": "validated",
				"display_inventory": "validated",
				"spatial_placement": "validated",
			},
		},
		"controller": {"platform": "pinmame.gts80", "hardware_generation": "0x200000000", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": inputs,
		"outputs": outputs,
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"},
		"conflicts": [],
	}
	settle_placements(definition)
	return definition


PROJECTIONS = {
	"upper switches and lamps": "Inserts, rollovers, targets, bumpers and the capture hole keep the centres of the retained table, which the photographs of stripped and bare boards confirm. A target or rollover contact is placed at the part the ball touches.",
	"drop targets": "The targets of the two lower banks are spaced evenly along the slot of their bank, which the scan of the board shows. The upper ones keep the table's centres, compared with the same shares of the slot.",
	"coils": "A bank reset is placed at the middle of the bank's slot, a hole or tube kicker at its hole or tube opening, the outhole kicker at the outhole cut-out, a ball gate at its opening, wire or pivot. They mark where the mechanism acts, not a coil centre.",
	"lower playfield": "The lower board is a plane of its own. The scan inside the table gives the places on it, and four photographs through the window give its position under the upper board: it slopes 8.9 degrees, nearer the glass at its front end. A placement is the point seen square to the upper playfield.",
	"illumination": "The table's illumination lights are not used. The bulbs are placed at the lamp holes of the boards, at the sockets around the window and at the pop bumper centres.",
	"playboard tilt": "Placed at the fixed end of its blade under the board, read in one photograph of a wired underside and compared with another machine's.",
	"displays": "The table's digit walls, compared with the display windows of the location drawing. The two one-digit entries of a pair share its centre.",
}
NOT_SOCKET_EVIDENCE = [
	"Lights gi1-gi21, Flashers lgi1-lgi4 and Flasher20-Flasher27: the table's illumination, which it switches from lamps 16 and 17",
	"Lights BLight1b-BLight4b, b5light, b6light and the PBumpCap primitives: pop bumper cap lights the table drives from lamps 2 and 17",
	"Lights L39a, L39b and the TubeGlow primitive: gate and tube indicators the table drives from its own lamp numbers 123, 138 and 139",
	"Flashers H19a-c, h20a-c, h4-h6, h44, H45-H47 and CaptiveLightHalo: halo sprites over the inserts",
	"Light LCaptiveLight: a coloured glow the table adds at the capture hole from lamp 37",
	"Wall Sling2: the right upper kicking rubber, whose handler also pulses 34 although the drawing prints no SW34 there",
	"Every lower playfield object: the table draws the lower board flat and to another scale, up to 0.09 from the places measured here",
]


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	places, callouts = _seed_places(), load_json(ROOT / CALLOUT_SEED)
	devices = [device for collection in ("inputs", "outputs", "displays") for device in definition[collection]]
	placements = [item for device in devices for item in (device.get("spatial") or {}).get("placements", [])]
	open_items = [device["id"] for device in devices if device.get("availability", "used") in ("used", "optional") and not device.get("spatial")]
	open_items += [item["id"] for item in placements if item["provenance"]["status"] != "validated"]
	if open_items:
		raise RuntimeError(f"the spatial audit has open placements: {open_items}")
	decisions = drawing_callouts.evaluate(callouts, drawing_callouts.placements_of(definition), callouts["limit"])
	excluded = {}
	for device in devices:
		spatial = device.get("spatial") or {}
		if spatial.get("status") == "not_applicable":
			excluded.setdefault(spatial["reason"], []).append(device["id"])
	return {
		"format": "pinmame-spatial-audit",
		"version": 1,
		"machine_id": MACHINE_ID,
		"coverage_status": STATUS,
		"coordinate_convention": "Player view: x runs from 0 at the left to 1 at the right, y from 0 at the rear to 1 at the apron.",
		"normalization": {"left": 0, "top": 0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT, "formula": "table objects x/1116 and y/2186; upper board scan pixels over its size; lower board scan pixels through the sloping plane of the photograph seed; other points through the homography of their photograph; rounded to 6 places"},
		"extraction": {
			"fail_closed": True, "file_count": EXTRACTION_FILE_COUNT, "total_bytes": EXTRACTION_TOTAL_BYTES,
			"manifest_sha256": EXTRACTION_MANIFEST_SHA256, "source_ref": VPX_EXTRACTION_SOURCE, "vpxtool_version": "vpxtool git:v0.33.3",
		},
		"source_hashes": {"table_sha256": TABLE_SHA256, "embedded_script_sha256": SCRIPT_SHA256, "spatial_candidates_sha256": SPATIAL_CANDIDATES_SHA256, "photograph_manifest_sha256": PHOTO_MANIFEST_SHA256},
		"photo_check": {"seed": PHOTO_SEED, "seed_sha256": _file_sha256(ROOT / PHOTO_SEED), "limits": load_json(ROOT / PHOTO_SEED)["limits"], "pictures": places["controls"], "lower_plane": places["lower_plane"], "places": places["places"]},
		"drawing_callout_check": drawing_callouts.summary(callouts, decisions, CALLOUT_SEED, _file_sha256(ROOT / CALLOUT_SEED)) | {"excluded_checks": callouts["excluded_checks"]},
		"placed_device_count": sum(bool((device.get("spatial") or {}).get("placements")) for device in devices),
		"placement_count": len(placements),
		"validated_placements": len(placements),
		"not_applicable": {reason: sorted(names) for reason, names in sorted(excluded.items())},
		"projections": PROJECTIONS,
		"not_socket_evidence": NOT_SOCKET_EVIDENCE,
		"promotion_decision": "Every used playfield device is placed, and every placement was compared with a second picture, a callout of the location drawings or both.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	photos, drawings = report["photo_check"], report["drawing_callout_check"]
	limits = photos["limits"]
	compared = drawing_callouts.evaluate(load_json(ROOT / CALLOUT_SEED), {name: (row["x"], row["y"]) for name, row in photos["places"].items()}, drawings["limit"])["placements"]
	lines = [
		"# Black Hole (Gottlieb, 1981) spatial evidence", "",
		f"Coverage: **author-ready**. {report['promotion_decision']}", "", report["coordinate_convention"], "",
		f"{report['placement_count']} placements on {report['placed_device_count']} devices, all validated. The two location drawings agree with {drawings['validated']} of the {drawings['checked']} placements they are compared with. "
		"The source hashes, the fits and the unplaced devices are in the companion JSON.", "", "## Where the positions sit", "",
	]
	lines += [f"- **{name.capitalize()}:** {text}" for name, text in report["projections"].items()]
	lines += ["", "## Not used as socket evidence", ""] + [f"- {text}." for text in report["not_socket_evidence"]]
	lines += [
		"", "## Pictures", "",
		"A homography through the named points fits each picture. A point is always judged by a fit that leaves it out. Distances are normalized; the build stops when a control or a compared placement lies "
		f"more than {limits['above']} away in a picture from above, {limits['below']} in one from below or {limits['drawn_window']} from a display window of the drawing, or when a measured or compared point lies outside the area its controls enclose. The board's front edge and the paint lines give one coordinate each; they bound that area only between the controls that give both.", "",
		"| Picture | Controls | Largest distance | Control |", "| --- | ---: | ---: | --- |",
	]
	lines += [f"| {view} | {row['controls']} | {row['worst_error']:.4f} | {row['worst_control']} |" for view, row in photos["pictures"].items()]
	lines += ["", f"Both boards projected through the camera of each photograph taken through the window. The build stops at {limits['camera_pixels']['one_point']} pixels for one point or {limits['camera_pixels']['mean']} on average.", "",
		"| Photograph | Board | Points | Mean, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |"]
	lines += [f"| {view} | {board} | {row['points']} | {row['mean_pixels']} | {row['worst_pixels']} |" for view, boards in photos["lower_plane"].items() for board, row in boards.items()]
	lines += ["", "## Placements", "", "`From` is where the position was read. Each comparison gives its distance from that position; the callout distance is the larger one of the two fits of its page.", "",
		"| Placement | x | y | From | Pictures | Callout |", "| --- | ---: | ---: | --- | --- | --- |"]
	for name, row in photos["places"].items():
		pictures = ", ".join(f"{view} {value:.4f}" for view, value in row["photo_checks"].items())
		callout = f"{compared[name]['label']} {max(compared[name]['control_offset'], compared[name]['callout_offset']):.4f}" if name in compared else ""
		lines.append(f"| `{name}` | {row['x']:.4f} | {row['y']:.4f} | {row['from']} | {pictures} | {callout} |")
	lines += ["", "Not compared with the drawings:", ""] + [f"- `{name}`: {reason}." for name, reason in drawings["excluded_checks"].items()]
	return "\n".join(lines) + "\n"


def generate(root: Path = ROOT) -> Path:
	definition = build()
	target = root / DEFINITION_PATH.relative_to(ROOT)
	if STATUS == "author_ready" and target.is_file() and target.read_bytes() != canonical_bytes(definition):
		raise RuntimeError(f"refusing to overwrite the author-ready Black Hole record; remove it first to replace it deliberately: {target}")
	report = build_spatial_report(definition)
	stale = root / STALE_DEFINITION_PATH.relative_to(ROOT)
	if stale.exists():
		if STATUS != "author_ready":
			raise RuntimeError(f"refusing to replace the author-ready Black Hole definition with a {STATUS} one: {stale}")
		stale.unlink()
	for retired in RETIRED_ARTIFACTS:
		leftover = root / retired.relative_to(ROOT)
		if leftover.exists():
			leftover.unlink()
	write_json(target, definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	(root / KNOWLEDGE_PATH).write_bytes(KNOWLEDGE_SEED_PATH.read_bytes())
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	definition_path = root / DEFINITION_PATH.relative_to(ROOT)
	seed_path = root / SEED_PATH.relative_to(ROOT)
	if (root / STALE_DEFINITION_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"Black Hole is recorded {STATUS} but a stale artifact exists at {STALE_DEFINITION_PATH}")
	for retired in RETIRED_ARTIFACTS:
		if (root / retired.relative_to(ROOT)).exists():
			raise RuntimeError(f"retired Black Hole residual artifact still exists: {retired.relative_to(ROOT).as_posix()}")
	definition = build()
	expected = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected:
		raise RuntimeError(f"Black Hole definition drifted from its deterministic curator: {definition_path}")
	if not seed_path.is_file() or seed_path.read_bytes() != expected:
		raise RuntimeError(f"Black Hole seed is not byte-identical to the definition: {seed_path}")
	report = build_spatial_report(definition)
	report_path = root / SPATIAL_REPORT_PATH.relative_to(ROOT)
	markdown_path = root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Black Hole spatial report drifted from its deterministic curator: {report_path}")
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Black Hole spatial review drifted from its deterministic curator: {markdown_path}")
	knowledge_path = root / KNOWLEDGE_PATH
	if not knowledge_path.is_file() or knowledge_path.read_bytes() != KNOWLEDGE_SEED_PATH.read_bytes():
		raise RuntimeError(f"Black Hole knowledge note drifted from its pinned seed: {knowledge_path}")
	print("Black Hole definition, seed, knowledge note and spatial report match the deterministic curator.")


def verify_external_inputs() -> None:
	"""Re-hash the retained photographs, drawing pages and readings under the roots that are configured."""
	manuals, reviews = (Path(value) if value else None for value in (os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")))
	drawing_callouts.verify_retained(load_json(ROOT / CALLOUT_SEED), ROOT, manuals, reviews)
	if manuals is None:
		return
	manifest = manuals / PHOTO_DIRECTORY / "manifest.json"
	if not manifest.is_file() or _file_sha256(manifest) != PHOTO_MANIFEST_SHA256:
		raise RuntimeError(f"Black Hole photograph manifest is missing or changed: {manifest}")
	listed = {(manifest.parent / item["path"]).resolve(): item["sha256"] for item in load_json(manifest)["files"]}
	for path, digest in listed.items():
		if not path.is_file() or _file_sha256(path) != digest:
			raise RuntimeError(f"Black Hole photograph is missing or changed: {path}")
	wanted = {image["path"]: image["sha256"] for image in photo_images(load_json(ROOT / PHOTO_SEED)).values()}
	wanted[f"{PHOTO_DIRECTORY}/{TILTED_MACHINE_PHOTO}"] = TILTED_MACHINE_PHOTO_SHA256
	for path, digest in wanted.items():
		if listed.get((manuals / path).resolve()) != digest:
			raise RuntimeError(f"the photograph manifest does not pin {path}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator, the definition, the knowledge note and the pinned seeds")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, the pinned seed, the knowledge note and the spatial report")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest")
	args = parser.parse_args()
	verify_external_inputs()
	if args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		for record in load_json(ROOT / PHOTO_SEED)["views"].values():
			if record["image"]["root"] == "vpx" and _file_sha256(source_root / record["image"]["path"]) != record["image"]["sha256"]:
				raise RuntimeError(f"Black Hole board scan changed: {record['image']['path']}")
		print("Black Hole retained extraction matches its pinned manifest.")
	elif args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()

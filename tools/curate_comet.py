#!/usr/bin/env python3
"""Deterministic, fail-closed curation of Williams Comet (1985, System 9).

The reviewed manual tables live in comet_data.py, the excerpts under
evidence/excerpts/williams.comet.1985/, the compact runtime evidence in
evidence/runtime/williams/, and the table geometry, factory-drawing reads and
photograph reads in pinned seeds (comet_spatial.py). Generation reads none of the external roots. --check refuses
drift in every product and excerpt; --verify-evidence re-derives the external
evidence when the roots are configured. An existing author-ready record is
never overwritten.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.spatial import _round_point
from pinmame_game_defs.validation import validate_machine
import comet_spatial as spatial
import drawing_callouts
from pinmame_flipper_column import FLIPPER_COLUMN_ADDRESSES, VPM_LIBRARY_SOURCE, VPM_LIBRARY_URI, VPM_S11_SHA256, flipper_column_id
import comet_data as data

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = data.MACHINE_ID
DEFINITION = Path("machines/partial/williams/comet-1985.json")
AUTHOR_READY = Path("machines/author-ready/williams/comet-1985.json")
GEOMETRY = Path("tools/seeds/williams/comet-1985-geometry.json")
CALLOUTS = Path("tools/seeds/williams/comet-1985-callouts.json")
KNOWLEDGE_SEED = Path("tools/seeds/williams/comet-1985-knowledge.md")
KNOWLEDGE = Path("knowledge/williams/comet-1985.md")
REPORT = Path("reports/spatial/williams/comet-1985.json")
REPORT_MD = Path("reports/spatial/williams/comet-1985.md")
RUNTIME = Path("evidence/runtime/williams/comet-l5-diagnostics-and-gameplay.json")
RUNTIME_L4 = Path("evidence/runtime/williams/comet-l4-solenoid-test.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID

CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.46e1a01a0f73"
PROFILE = "controller-profile.pinmame-system-11"
MANUAL = "manual.williams.comet.1985"
SUPPLEMENT = "manual.williams.comet.adjustment-supplement"
PARTS = "manual.williams.parts-catalog.16-9064-b"
OWNERS = "pinside.comet-owner-reports"
IPDB = "ipdb.548"
SCRIPT = "vpx-script.comet.vr-room-v2-3"
LIBRARY = VPM_LIBRARY_SOURCE
RUNTIME_SOURCE = "runtime.comet.l5-diagnostics-and-gameplay"
RUNTIME_L4_SOURCE = "runtime.comet.l4-solenoid-test"
TABLE = "vpx-table.comet.v1-0-1"
EXTRACTION = "vpx-extraction.comet.v1-0-1"
CALLOUT_SOURCE = "drawing-callouts.comet.2026-12-24"
THREADS, GALLERY, REGISTER_SOURCE, SIGN_SOURCE = spatial.THREADS, spatial.GALLERY, spatial.REGISTER_SOURCE, spatial.SIGN_SOURCE
CPU_BOARD = "System 9 CPU Board D-10535"

SCRIPT_SHA256 = "dc60101475e01d488f595c893fc471988dd4cf30f7fac13a8b3b96a00022a13c"
SCRIPT_CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
IPDB_PAGE_SHA256 = "026b057e1a4bfae9063f1ac7878709d274bae640367765e5001ce204f0652653"
RUNTIME_MANIFEST_SHA256 = "e95f5e5098207c2df9240f8fce89ac8b18fabe6a050ab40fb461cf8fa1aa0828"
# other retained files under by-machine/williams.comet.1985/ that a source record cites
RETAINED_FILES = {
	"parts-catalog/page258.html": "4b58105eebff510bd994dec0918d02cc6121f4c1dc8fc1dc5292cfb48075dc34",
	"parts-catalog/page258-0001.jpg": "960465ac5891580b9ab8434352b1e55348424cd035f0b72d415a992f55871c4d",
	"parts-catalog/page258-0002.jpg": "00be5d6124c7c094893161d6baae4678f5acfc29d434dd8266d7afb59efd759a",
	"forum/pinside-switch-also-activates-another-switch.txt": "890ee1e69d7c4e6e323f5452901e8959034052c748f70a314ce4f15e66c8aab2",
	"forum/pinside-comet-center-ramp-points-issue.txt": "64a5ca2c5b09f5d4d7072d283102a3a98a89ac547483a607544a793908eb82e1",
	"forum/pinside-comet-backbox-relay.txt": "b91486d680af3c4cc33ea2be04a10169f98b9875528798104b9755c04e4ea1ef",
}
# IPDB photographs, under pinmame-review-artifacts/comet-1985/ipdb-photos/
PHOTOS = {
	"548f2.jpg": "17492cdd8ce34c2c848ffe69bb3a6c428459c60eb62c6ecfe6e9770c5ff44a76",
	"image-9.jpg": "5c3caa9cb23be5ce2fbe855d0bac54563eba0e6d28bc41f854a981b48a76f964",
	"image-10.jpg": "97c4add4e23416bbb6ce60c798d4c600292af775edda0b9e74f6529bd839e136",
	"image-13.jpg": "a3ba51c584fdd506f86ba1a5dbfdba00f66854610650ffcffe2275b0e3cbf648",
	"image-14.jpg": "c218f578264d2e00e0755878ca04cdf569543abecd67a0e2d30d8c0d3f565d44",
	"image-15.jpg": "541c6772112aff86091f6b42f0a39ac05407d19961abd1dedf72953942c31e9d",
	"image-17.jpg": "5fca87ef2296e9b46664489cd7505951d71d2c583795e2505cbe0ef1051e6b20",
	"image-18.jpg": "9f5ac41e0360da0bbc9f58518098216284f145f94f7a5a15b454d02256f586ee",
	"image-19.jpg": "a62e499ba180a1c24d17a9bb38bd8d91185bb2e394ce7d13df362c12e1ab3c28",
	"image-20.jpg": "dca959fadcea6d3ab59b9d16f29eb7e8caf9b26f2a6aebd1a68f36c60f298b91",
	"image-A4.jpg": "ee5b7d35634097f5d07b4eac4bea024f29745804bcdb0535191dffb4bd904f1d",
	"image-A17.jpg": "97eda3a36dbac92ef818fa1d497cab3b8e46e034b74e098618ecc6b75df7e2ff",
	"image-B19.jpg": "23e39209670d67e7696d7cadb00ef843614e8b5941272d67be72fce430a419fc",
}

# excerpt id: (file, locator, image file or None)
EXCERPT_FILES = {
	"switch-matrix": ("switch-matrix.md", "Instruction Manual PDF20 printed14, complete System 9 Switch-Matrix Table", None),
	"lamp-matrix": ("lamp-matrix.md", "Instruction Manual PDF20 printed14, complete System 9 Lamp-Matrix Table", None),
	"solenoid-table": ("solenoid-table.md", "Instruction Manual PDF19 printed13 (repeated on PDF2), complete System-9 Solenoid Table and notes", None),
	"location-parts-lists": ("location-parts-lists.md", "Instruction Manual PDF25-26 printed19-20, Switches, Solenoids/Flashers, Rubber Parts and Lamps lists", None),
	"playfield-wiring": ("playfield-wiring.md", "Instruction Manual PDF23 printed17, playfield-solenoid and special-switch wiring with its solenoid list", None),
	"operation-and-diagnostics": ("operation-and-diagnostics.md", "Instruction Manual PDF2, 7-10, 12-13, 18, 21: ROM summary, control locations, game play, adjustments, tests", None),
	"backbox-wiring": ("backbox-wiring.md", "Instruction Manual PDF24 printed18, PDF42 printed36, PDF41 and PDF28 printed22: power supply 3J7-3J9, illumination power wiring, insert board, jet bumper assembly", None),
	"cpu-flipper-relay": ("cpu-flipper-relay.md", "Instruction Manual PDF34 printed28, CPU schematic 16-8923 sheet 1: flipper relay K1 and jumper W5", "cpu-flipper-relay.webp"),
	"cabinet-wiring": ("cabinet-wiring.md", "Instruction Manual PDF27 printed21, System 9 Cabinet Wiring Diagram", "cabinet-wiring.webp"),
	"ramp-gates": ("ramp-gates.md", "Parts catalog page 258 (printed 4-4) and manual PDF25: the COMET ramp entrance and exit gates, set against every source that names switches 28 and 50", None),
	"owner-reports": ("owner-reports.md", "Extracts on the backbox relay, the lane-change switch and lamp 59", None),
	"owner-photographs": ("owner-photographs.md", "The retained pictures that show the ONE MILLION sign's sockets, the backbox relay, the illumination sockets, the flash lamps and the two switches below the board", None),
	"spatial-method": ("spatial-method.md", "Photo register, its pages and controls, the sign projection and what each position marks", None),
	"pinmame-contract": ("pinmame-contract.md", "driver.c 2719-2720; s11games.c 38-41, 119-138; s11.c 56-60, 372, 907-912; s11.h; core.h", None),
	"script-contract": ("script-contract.md", "Comet (Williams 1985) w VR Room v2.3.vbs controller bindings", None),
	"table-script": ("table-script.md", "Embedded script.vbs of the retained table: solenoid, switch, lamp and flasher bindings", None),
	"script-library": ("script-library.md", "s11.vbs lines 23-40 cabinet and flipper constants", None),
}
EXCERPT_DIGESTS = {
	"switch-matrix": "673983b81d7be92ddb3968f9fbfe13f54a2bfb4e4fd7b8d435c6dc33e535b2c1",
	"lamp-matrix": "49bd791f16e8235c3312b58a61f9f9a4d3a8f771480e770f284f8342cc388a89",
	"solenoid-table": "2505abbfa8e387b781239e749ebcfbe125dec01d0a86fc00b8eaafba4b7d4979",
	"location-parts-lists": "ca61d127f0db43f0b5454a185017b0a350f59d276edc442a58091182af58d412",
	"playfield-wiring": "494f9f32db4455bad50ba35ca5d9d0cbc32e22545e3a5ed7a387c9e5f04e503d",
	"operation-and-diagnostics": "ebedd2385b1310973898b094acf7885ac3f0db279a32eac3cc2f3ede9ea6ffde",
	"backbox-wiring": "8bb8952f32345d493248709eec98c0610b6b0de762b7ba345a566b503fbdb7b3",
	"cpu-flipper-relay": "aa4c4db1760ac2277ed918ad802fd7b9fd6595aa879f8875df263982bc1fd577",
	"cabinet-wiring": "3e8f16ce8c6f3456797de07c9fd65ea23577a685450fcd195901480b772ff7b4",
	"ramp-gates": "f71440ce6cd297457163723403ed4c841f819b71ed10c67817ccbe5eac5b9d5f",
	"owner-reports": "255ee9cb0386711ec5f69cd9fbd3fb80425229107182a4805d093cece23d6639",
	"owner-photographs": "98d5acc49c5d5a700058db3d4a9efed08bd4cf7fb15fb99643598eea64727c43",
	"spatial-method": "5d99fab636e6c56ddcfadffe3faa3f98d224114ffceef7596e08a05074e84d09",
	"pinmame-contract": "8626022ba28855a2c2adff105295b4b6a4b4b85f113b27814bf26af966caee38",
	"script-contract": "818cf2cfadfa6db067f47c5b4ae6e1f41a297e8a433a95add39b4f3825174b62",
	"table-script": "6aebc437c53a2247060f5bad50e91dd9537e467da8f2bdf039ffed307b7505c0",
	"script-library": "1fd7c9bf9c54f30fcf228ee804bd42f99df2fc14782fc2befc7cf595cbf849e0",
}
IMAGE_DERIVATIONS = {
	"cpu-flipper-relay": ("04b9d302765a8c85a0f528d74a09dde38122a22277463a182fdb29887f2aa03e", "Comet_manual.pdf page 34, crop box 0.66,0.55,0.93,0.82, scanned page rendered at its native resolution (embedded image xref 106, 4960px across 16.53in), rendered at 246 dpi, capped to 1100px wide, grayscale, 1101x729 WebP quality 80"),
	"cabinet-wiring": ("01c441fb97065703ae3e3e83a394a218d33aaa598c776d24f0c2e50d767ad23b", "Comet_manual.pdf page 27, crop box 0.07,0.36,0.6,0.785, scanned page rendered at its native resolution (embedded image xref 85, 4843px across 16.14in), rendered at 175 dpi, capped to 1500px wide, grayscale, 1501x808 WebP quality 80"),
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def provenance(*refs: str, status: str = "validated") -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def aliases(namespace: str, address: int, *, padded: bool = True) -> list[dict]:
	values = [str(address)]
	if padded and address > 0:
		values += [f"{address:02}", f"{address:03}"]
	return [{"namespace": namespace, "value": value} for value in dict.fromkeys(values)]


# ---------------------------------------------------------------- spatial

def mesh_centre(primitive: dict, mesh: Path) -> tuple[float, float]:
	"""Centre of the world-space bounds of an extracted primitive mesh.

	Primitive::RecalculateMatrices order: scale, RotAndTra 3-5 translation, rotation z/y/x by 2/1/0,
	rotation z/y/x by 8/7/6, then the primitive's position.
	"""
	size, position, turn = primitive["size"], primitive["position"], primitive["rot_and_tra"]
	xs, ys = [], []
	for line in mesh.read_text(encoding="utf-8").splitlines():
		if not line.startswith("v "):
			continue
		x, y, z = (float(v) for v in line.split()[1:4])
		x, y, z = x * size["x"] + turn[3], y * size["y"] + turn[4], z * size["z"] + turn[5]
		for index in (2, 1, 0, 8, 7, 6):
			c, s = math.cos(math.radians(turn[index])), math.sin(math.radians(turn[index]))
			if index % 3 == 2:
				x, y = x * c - y * s, x * s + y * c
			elif index % 3 == 1:
				x, z = x * c + z * s, z * c - x * s
			else:
				y, z = y * c - z * s, y * s + z * c
		xs.append(x + position["x"])
		ys.append(y + position["y"])
	return round((min(xs) + max(xs)) / 2, 3), round((min(ys) + max(ys)) / 2, 3)


# The table object of each address, as gameitems/<type>.<name>. Switches and coils are placed on theirs; for the lamps and
# illumination bulbs the photo register measures the position and checks it against the object. The lamp rows are the
# script's own "NFadeLm n, lnz" bindings, which verify_evidence reads back.
JET_BUMPERS = ["Bumper.Bumper1", "Bumper.Bumper3", "Bumper.Bumper2"]
ILLUMINATION_LIGHTS = [f"Light.Light_{n}" for n in (2, 6, 7, 8, 9, 14, 16)]
BUMPER_BULBS = ["Light.bumperL1a", "Light.bumperL3a", "Light.bumperL2a"]
CONTROL_OBJECTS = [*JET_BUMPERS, "Flipper.LeftFlipper", "Flipper.RightFlipper"]
ANCHORS = {
	"switch": {
		**{n: [f"Trigger.sw{n}"] for n in (9, 19, 20, 21, 22, 23, 26, 27, 31, 32, 43, 44, 46)}, **{n: [f"HitTarget.sw{n}"] for n in (*range(10, 19), 29)},
		24: ["Kicker.sw24"], 25: ["Kicker.sw25"], 28: ["Primitive.rampexitgate_prim"], 50: ["Primitive.rampgate_prim"], **{n: [f"Wall.sw{n}"] for n in range(33, 40)},
		40: [JET_BUMPERS[0]], 41: [JET_BUMPERS[1]], 42: [JET_BUMPERS[2]], 45: ["Kicker.Drain"], 47: ["Wall.LeftSlingShot"], 48: ["Wall.RightSlingShot"],
	},
	"solenoid": {
		1: ["Kicker.Drain"], 2: ["HitTarget.sw29"], 3: ["Kicker.sw24"], 6: ["Kicker.sw25"], 11: [*BUMPER_BULBS, *ILLUMINATION_LIGHTS],
		17: ["Wall.LeftSlingShot"], 18: ["Wall.RightSlingShot"], 19: [JET_BUMPERS[0]], 20: [JET_BUMPERS[1]], 21: [JET_BUMPERS[2]],
	},
	"lamp": {**{n: [f"Light.l{n}z"] for n in (*range(9, 57), *range(60, 65))}},
}
def geometry_object(extraction: Path, name: str) -> dict:
	"""The seed record of one extracted table object: its stored centre, or a primitive's world-space mesh centre."""
	from pinmame_game_defs.spatial import _item_point
	kind = name.split(".", 1)[0]
	file = f"gameitems/{name}.json"
	raw = load_json(extraction / file)[kind]
	record = {"file": file, "file_sha256": sha256(extraction / file), "type": kind}
	if kind == "Primitive":
		mesh = f"gameitems/{name}.obj"
		x, y = mesh_centre(raw, extraction / mesh)
		return {**record, "method": "mesh_bounds", "mesh_file": mesh, "mesh_sha256": sha256(extraction / mesh), "x": x, "y": y}
	x, y, method = _item_point(kind, raw)[:3]
	return {**record, "method": method, "x": x, "y": y}


def load_seed(root: Path, path: Path) -> dict:
	if not (root / path).is_file():
		raise RuntimeError(f"Comet seed is missing: {path}")
	return load_json(root / path)


def load_geometry(root: Path) -> dict:
	return load_seed(root, GEOMETRY)


def load_callouts(root: Path) -> dict:
	return load_seed(root, CALLOUTS)


def load_photographs(root: Path) -> dict:
	"""The photo register and the sign with their evaluated figures."""
	register, sign = load_seed(root, spatial.REGISTER), load_seed(root, spatial.SIGN)
	result = spatial.evaluate(register, load_geometry(root))
	return {"register": register, "result": result, "sign": sign, "sign_check": spatial.sign_check(sign, result)}


def device_id(kind: str, address: int) -> str:
	if kind == "switch":
		return f"switch.{slug(data.SWITCHES[address][0])}"
	return f"lamp.{data.LAMP_IDS.get(address) or slug(data.LAMPS[address][0])}" if kind == "lamp" else SOLENOID_IDS[address]


# Placements that nothing settles, and why. They keep the best position there is and stay ``observed``.
UNSETTLED = {
	("lamp", 59): (
		"The two bulbs of the ONE MILLION sign are projected from the sign that the table models. Three photographs of two machines see its words within 0.03 of the "
		"model's, but each takes the height of the words from the model, and with another lens that its controls allow and reads one pixel off the first sees them 0.038 away, more "
		"than the limit of 0.035. With the height left free, the three together put the words 0.040 to 0.078 from the model. The lamp drawing does not show the sign. Resolution path: a "
		"photograph from straight above that shows the sign's bracket and the lamp inserts around it, or the holes of the bracket on a bare board."
	),
}


def placement_id(kind: str, address: int, index: int) -> str:
	role = "sensor" if kind == "switch" else "emitter" if kind == "lamp" or SOLENOID_KINDS.get(address) in ("flasher", "gi") else "effect"
	return f"{device_id(kind, address)}.{role}.{index}"


def place(item: dict, kind: str, address: int, geometry: dict, photographs: dict) -> None:
	"""Attach the positions that the photographs measure, or those of the table objects the drawing check then decides."""
	measured = spatial.device_positions(photographs["result"], device_id(kind, address))
	if (kind, address) == ("lamp", 59):
		points = [(placement_id(kind, address, index), x, y, provenance(TABLE, EXTRACTION, SIGN_SOURCE, REGISTER_SOURCE, THREADS, status="observed"))
		          for index, (x, y) in enumerate(spatial.sign_sockets(photographs["sign"]), 1)]
	elif measured:
		sockets = (GALLERY,) if kind == "solenoid" else ()
		points = [(identifier, x, y, provenance(*spatial.sources_of(photographs["register"], identifier, (TABLE, EXTRACTION), IPDB), *sockets,
		                                        status="observed" if identifier in DRAWING_DECIDES else "validated")) for identifier, x, y in measured]
	else:
		bounds = geometry["bounds"]
		width, height = bounds["right"] - bounds["left"], bounds["bottom"] - bounds["top"]
		points = []
		for index, name in enumerate(geometry["anchors"][kind][str(address)], 1):
			obj = geometry["objects"][name]
			points.append((placement_id(kind, address, index), _round_point((obj["x"] - bounds["left"]) / width), _round_point((obj["y"] - bounds["top"]) / height),
			               provenance(TABLE, EXTRACTION, MANUAL, status="observed")))
	placements = [{"id": identifier, "role": identifier.split(".")[-2], "space": "playfield", "x": x, "y": y, "provenance": refs} for identifier, x, y, refs in points]
	item["spatial"] = {"status": "observed" if any(p["provenance"]["status"] == "observed" for p in placements) else "validated", "placements": placements}
	if (kind, address) in PROJECTIONS:
		item["physical"]["notes"] = item["physical"]["notes"].rstrip() + " " + PROJECTIONS[(kind, address)]


# ---------------------------------------------------------------- inputs

def switch_wiring(address: int) -> dict:
	column, row = divmod(address - 1, 8)
	drive_wire, drive = data.SWITCH_COLUMNS[column]
	return_wire, ret = data.SWITCH_ROWS[row]
	return {"board": CPU_BOARD + " switch matrix", "drive_connection": drive, "drive_wire": drive_wire,
	        "return_connection": ret, "return_wire": return_wire}


TABLE_BUMPER_DEFECT = (
	"Both retained scripts pulse 41 from Bumper2 and 42 from Bumper3, but in the table Bumper2 is the lower bumper and Bumper3 the left one. "
	"The switch matrix, the switch and solenoid lists and both location drawings agree that 41 is the left and 42 the lower bumper, so the two bindings are exchanged in the tables; the placements follow the drawings."
)
RAMP_GATE_NAMES = (
	"The switch list and its location drawing exchange the two ramp switches: they call 28 the entry and 50 the exit. The switch matrix calls 28 the upper and 50 the lower switch; the parts catalog calls the exit gate (A-10735) upper and the entrance gate (A-10734) lower; "
	"an owner's test found the switch at the end of the ramp on column 4, row 4 of the matrix, position 28; and the ROM scores the ride on 28 and only 10 points on 50, in either order (ramp-order run). Those sources settle it."
)
SWITCH_NOTES = {
	1: "Cabinet pendulum tilt 7SW1 on the cabinet sheet, column 1J8-1 with diode 7D1. The known-working script's vpmNudge uses it as its tilt switch. The ball ends on the third closure at the factory setting (adjustment 29).",
	2: "Cabinet ball-roll tilt 7SW2 (diode 7D2); the first closure ends the ball. Comet sets no S11_MUXSW2, so PinMAME leaves this address to the host; it is not an A/C-relay feedback here.",
	3: "Cabinet credit (start) button 7SW3 (diode 7D3).",
	4: "Coin-door right coin chute 7SW4; S11.VBS calls it swCoin3.",
	5: "Coin-door center coin chute 7SW5. The switch list prints it for international games only, so the input is optional; the wiring is in every harness.",
	6: "Coin-door left coin chute 7SW6; S11.VBS calls it swCoin1.",
	7: "Coin-door slam tilt 7SW7; it ends the whole game.",
	8: "Coin-door high-score reset button 7SW8, on the inside of the coin door.",
	9: "Star rollover at the rear left, where a ball that has ridden up the Corkscrew comes out above the top lanes. The ROM collects the lit duck bonus here, but only when 19 closed first (corkscrew-order run).",
	18: "The fixed bull's-eye behind the Dummy drop target (29): a ball reaches it only while that target is down. A hit advances the bonus multiplier and the ROM raises the drop target again with 2 (gameplay run).",
	19: "Wire gate across the left lane at the Corkscrew's lower end, passed on the way up. The matrix calls it Lower Sw; the switch list calls it Exit Switch, which does not fit the ride the ROM rewards: 19 scores 20,000 and 9 after 19 collects the lit duck bonus, while 9 before 19 leaves it lit (corkscrew-order run). The ROM fires the Corkscrew flashers (4) here.",
	24: "The Funhouse kick-out hole on the right. A ball resting here makes the ROM fire its eject (3).",
	25: "The kick-out hole in the lower ring of the Cycle Jump. A ball resting here makes the ROM fire its eject (6). Balls that land in the center or upper ring roll down into the same hole.",
	26: "Rollover wire A-5844-52 in the Cycle Jump's center ring. The ball then rolls down into the lower ring's eject hole (25).",
	27: "Rollover wire A-5844-52 in the Cycle Jump's upper ring, the One Million shot on the last ball. The ball then rolls down over 26 into the lower ring's eject hole (25).",
	28: "Wire gate A-10735 at the exit of the COMET ramp, on the right wall above the shooter lane. The ROM awards the ride here. " + RAMP_GATE_NAMES,
	29: "Microswitch on the single-target drop-target assembly D-9612; the contact latches closed while the target is down and opens when the coil (2) raises it.",
	30: (
		"Lane Change switch B-9951, stacked on the right flipper mechanism, so it closes with the right flipper; the ROM moves the lit top lane one to the right on each closure (gameplay run). "
		"The driver declares FLIP_SWNO(0,30) with no FLIP_SOL, so with keyboard handling off core_updateSw copies PinMAME flipper-column button 82 into this address on every update: drive 82, not 30. "
		"The gameplay run shows 30 at 1 while 82 is held and at 0 while 84 is held."
	),
	31: "Rollover at the right drain lane. Lit (lamp 31), it awards a credit once.",
	32: "Rollover at the left drain, where a ball from the left outside lane (43) leaves play. Lit (lamp 32), it awards a credit once.",
	40: "Jet-bumper skirt switch, trigger of special solenoid 19 through PinMAME's sxx.ssSw: while the game-on enable 23 is set, a closure publishes 19 (switch-test and gameplay runs). On the machine the bumper's own special switch on 1J18 fires the coil through the CPU board, and this matrix contact scores.",
	41: "Jet-bumper skirt switch, trigger of special solenoid 20 through PinMAME's sxx.ssSw (switch-test and gameplay runs). " + TABLE_BUMPER_DEFECT,
	42: "Jet-bumper skirt switch, trigger of special solenoid 21 through PinMAME's sxx.ssSw (switch-test and gameplay runs). " + TABLE_BUMPER_DEFECT,
	43: "Rollover in the outermost of the two left lanes; its lane leads down to the left drain (32).",
	44: "Rollover in the left flipper's return lane, the inner of the two left lanes. It lights the three Cycle Jump rings.",
	45: "Outhole switch. The one ball rests here between turns: initialize it closed. The ROM kicks it to the shooter lane with 1.",
	46: "Shooter-lane switch, closed while a served ball waits at the plunger.",
	47: "Left kicker (slingshot) switch, trigger of special solenoid 17 through PinMAME's sxx.ssSw. The playfield wiring sheet draws two parallel contacts on the kicker's trigger line, one at each end of the rubber.",
	48: "Right kicker (slingshot) switch, trigger of special solenoid 18 through PinMAME's sxx.ssSw. The playfield wiring sheet draws two parallel contacts on the kicker's trigger line, one at each end of the rubber.",
	49: "Playfield tilt, a leaf switch with a long weighted blade under the front left of the playfield; the machine carries the label TILT SWITCH beside it. One closure tilts the ball in the gameplay run (game-on 23 drops at the first closure). The retained scripts do not model it.",
	50: "Wire gate A-10734 at the mouth of the COMET ramp. The ROM scores 10 points here and starts the ramp effect on 13. " + RAMP_GATE_NAMES,
}
UNSCRIPTED_SWITCHES = frozenset({30, 49})
SLINGSHOT = "Placed on the mean of the {} wall's drag points, a projection onto the slingshot rather than its leaf contacts."
STANDUP = "Placed on the mean of the sw{} wall's drag points, a projection onto the rubber the standup switch sits behind."
INSERT = "Position: the insert's opening in the board, which photographs of bare boards confirm; the bulb stands in a socket below it, on some inserts beside the opening."
# Placements that stay observed until their callout on the factory drawing agrees: the register measures this one outside its controls.
DRAWING_DECIDES = frozenset({"switch.playfield-tilt.sensor.1"})

# Placements that are not a measured switch contact, coil or socket: what they sit on.
PROJECTIONS = {
	("switch", 28): "Placed on the world-space centre of the rampexitgate_prim mesh, the modelled exit gate.",
	("switch", 50): "Placed on the world-space centre of the rampgate_prim mesh, the modelled entrance gate.",
	("switch", 30): "Position: the stack of switch blades beside the right flipper's coil, measured on photographs of the undersides of two machines. The switch-location drawing ends callout 30's leader at a dashed circle 0.12 further right; the photographs show no switch there, and they are followed.",
	("switch", 49): "Position: the clamp of the weighted blade, measured on a photograph of one machine's underside. It lies about 0.07 outside the parts that fit that photograph. A second machine shows it 0.024 away and the switch-location drawing 0.05 away, which is the accuracy of this position.",
	("switch", 45): "Placed on the Drain kicker, the table's outhole ball-collection object, not on the contact itself.",
	("switch", 40): "Placed on the Bumper1 jet-bumper centre, not on its skirt contact.",
	("switch", 41): "Placed on the Bumper3 jet-bumper centre, not on its skirt contact.",
	("switch", 42): "Placed on the Bumper2 jet-bumper centre, not on its skirt contact.",
	("switch", 47): SLINGSHOT.format("LeftSlingShot"),
	("switch", 48): SLINGSHOT.format("RightSlingShot"),
	**{("switch", n): STANDUP.format(n) for n in range(33, 40)},
	("solenoid", 11): "Placements 1-3 are the bulbs in the three jet bumpers, on the bumpers' openings in the board. Placements 4-29 are 26 holes of the board with a lamp socket: the position is the drilled hole, measured on the playfield picture and confirmed on bare boards, and photographs of wired machines show a socket without a diode in each. Every lamp of the matrix has its own insert, so these sockets belong to the general illumination.",
	("solenoid", 1): "Effect placed on the Drain kicker (outhole), not a measured coil centre.",
	("solenoid", 2): "Effect placed on the sw29 drop target, not a measured coil centre.",
	("solenoid", 3): "Effect placed on the sw24 kicker (Funhouse hole), not a measured coil centre.",
	("solenoid", 4): "Positions: the two holes in the board in which photographs show the flash-lamp sockets, the first in the middle of the Corkscrew, the second in the rear left corner. The table lights its corkscrew flash with two render lights, one of them 0.10 from the rear hole.",
	("solenoid", 5): "Positions: the two holes in the board in which photographs show the flash-lamp sockets.",
	("solenoid", 6): "Effect placed on the sw25 kicker (lower-ring hole), not a measured coil centre.",
	("solenoid", 17): "Effect placed on the mean of the LeftSlingShot wall's drag points.",
	("solenoid", 18): "Effect placed on the mean of the RightSlingShot wall's drag points.",
	("solenoid", 19): "Effect placed on the Bumper1 jet-bumper centre.",
	("solenoid", 20): "Effect placed on the Bumper3 jet-bumper centre.",
	("solenoid", 21): "Effect placed on the Bumper2 jet-bumper centre.",
	**{("lamp", n): INSERT.format(n) for n in (*range(9, 57), *range(60, 65))},
	("lamp", 59): "Position: a projection. The sign stands above the playfield and has no hole of its own, so the two sockets, which photographs show side by side, are placed a quarter of the width in from each end of the sign that the table models. Three photographs of two machines see the middle of the sign's words within 0.03 of the middle of that model, at the height that the model gives them; with the height left free they do not agree with it, so the place is observed only.",
}


def build_inputs(geometry: dict, photographs: dict) -> tuple[list[dict], dict[int, str]]:
	result = []
	for address, identifier, label, location, note in (
		(-7, "switch.advance", "Advance", "coin door", "The coin-door ADVANCE button 7SW75 on the cabinet sheet, wired to CPU 1J14-3 (GRN). PinMAME constant S11_SWADVANCE, a direct input outside the 8x8 matrix. The diagnostic runs step every test with it."),
		(-6, "switch.auto-up-manual-down", "Auto-Up / Manual-Down", "coin door", "The coin-door AUTO-UP / MANUAL-DOWN switch 7SW74, wired to CPU 1J14-4 (BLU). Public 1 is Auto-Up; the solenoid-test runs hold a step with 0. PinMAME constant S11_SWUPDN."),
		(-5, "switch.cpu-diagnostic", "CPU Diagnostic", "backbox, CPU board", "The CPU board's DIAGNOSTIC SWITCH SW1, on the processor's NMI line; it starts the memory-chip test. PinMAME constant S11_SWCPUDIAG."),
		(-4, "switch.sound-diagnostic", "Sound Diagnostic", "backbox, CPU board", "The CPU board's SOUND DIAGNOSTIC-SWITCH near the batteries, which starts the sound-section test. PinMAME constant S11_SWSOUNDDIAG."),
	):
		result.append({"id": identifier, "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address},
		               "aliases": aliases("pinmame.switch", address), "availability": "used", "normally_closed": False,
		               "physical": {"location": location, "switch_type": "other" if address == -6 else "button", "notes": note},
		               "provenance": provenance(MANUAL, CORE, PROFILE, RUNTIME_SOURCE), "roles": [f"service.{identifier.split('.')[1]}"],
		               "spatial": na("cabinet_or_service", MANUAL, CORE)})

	matrix_ids = {}
	for address in range(1, 65):
		wiring = switch_wiring(address)
		if address in data.UNUSED_SWITCHES:
			identifier = f"switch.unused-{address}"
			note = "The matrix and the switch list both print Not Used, and the ROM's switch test shows nothing for a closure here."
			result.append({"id": identifier, "label": f"Not Used ({address})", "kind": "switch",
			               "binding": {"group": "pinmame.input.switch", "device": address}, "aliases": aliases("pinmame.switch", address),
			               "availability": "unused", "physical": {"location": "no fitted switch", "notes": note}, "wiring": wiring,
			               "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE), "spatial": na("unused", MANUAL, RUNTIME_SOURCE)})
			matrix_ids[address] = identifier
			continue
		label, literal, function, assembly, switch_type, location = data.SWITCHES[address]
		identifier = "switch." + slug(label)
		matrix_ids[address] = identifier
		note = SWITCH_NOTES.get(address, "")
		if address in range(10, 14):
			note = f"Standup target {address - 9} of the four-duck bank on the left; the targets are fixed and stay up."
		elif address in range(14, 18):
			note = f"Standup target {address - 13} of the four-rabbit bank on the right; the targets are fixed and stay up."
		elif address in range(20, 24):
			note = f"Top-lane rollover that spots the {function[-2]} of 1-9-8-6."
		elif address in range(33, 40):
			note = "Rebound standup switch behind a rubber."
		note = (note + " " if note else "") + (
			f"Printed matrix cell '{literal}', switch-list item '{function}'. Normally open: System 9 reads the matrix uninverted "
			"(s11.c pia4a_r through core_getSwCol, invSw zero) and the ROM's switch test reports this address while it is held at public 1.")
		physical = {"location": "cabinet" if location == "cabinet" else "playfield", "switch_type": switch_type, "notes": note}
		physical["part_number"] = assembly
		item = {"id": identifier, "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address},
		        "aliases": aliases("pinmame.switch", address), "availability": "optional" if address == 5 else "used",
		        "normally_closed": False, "physical": physical, "wiring": wiring,
		        "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE, *(() if address in data.CABINET_SWITCHES or address in UNSCRIPTED_SWITCHES else (SCRIPT,)), *((PARTS, OWNERS) if address in (28, 50) else ()), *((OWNERS,) if address == 30 else ()))}
		if address in data.CABINET_SWITCHES:
			item["spatial"] = na("cabinet_or_service", MANUAL)
		else:
			place(item, "switch", address, geometry, photographs)
		if address in (1, 2):
			item["roles"] = ["cabinet.tilt"]
		elif address == 3:
			item["roles"] = ["cabinet.start"]
		elif address in (4, 5, 6):
			item["roles"] = [f"cabinet.coin-{ {6: 1, 5: 2, 4: 3}[address] }"]
		elif address == 7:
			item["roles"] = ["cabinet.slam-tilt"]
		elif address == 8:
			item["roles"] = ["service.high-score-reset"]
		elif address == 45:
			item["initial_active"] = True
		result.append(item)

	for address in FLIPPER_COLUMN_ADDRESSES:
		base = (f"PinMAME flipper switch column (CORE_FLIPPERSWCOL, internal column 11), published at {address} through "
		        "core_swSeq2m(n) = n + 7.")
		if address == 82:
			result.append({"id": flipper_column_id(82), "label": "Right Flipper Button (PinMAME Flipper Column)", "kind": "switch",
			               "binding": {"group": "pinmame.input.switch", "device": 82}, "aliases": aliases("pinmame.switch", 82, padded=False),
			               "availability": "used", "normally_closed": False, "roles": ["flipper.lower.right.button"],
			               "physical": {"location": "cabinet flipper button", "switch_type": "button", "notes": base + " This is the right cabinet flipper button (7SW72) as the ROM receives it. The driver declares FLIP_SWNO(0,30) with no FLIP_SOL, so with keyboard handling off core_updateSw reads this bit as the host wrote it, copies it into matrix switch 30 (Lane Change) on every update and fabricates the synthetic 45/46 while the enable 23 is on; the gameplay run shows all three. S11.VBS writes it as swLRFlip."},
			               "provenance": provenance(CORE, PROFILE, LIBRARY, RUNTIME_SOURCE, MANUAL), "spatial": na("cabinet_or_service", CORE, MANUAL)})
		elif address == 84:
			result.append({"id": flipper_column_id(84), "label": "Left Flipper Button (PinMAME Flipper Column)", "kind": "switch",
			               "binding": {"group": "pinmame.input.switch", "device": 84}, "aliases": aliases("pinmame.switch", 84, padded=False),
			               "availability": "used", "normally_closed": False, "roles": ["flipper.lower.left.button"],
			               "physical": {"location": "cabinet flipper button", "switch_type": "button", "notes": base + " This is the left cabinet flipper button (7SW73). FLIP_SWNO(0,30) gives the left side no matrix switch, so core_updateSw copies this bit nowhere; it only fabricates the synthetic 47/48 while the enable 23 is on (gameplay run). S11.VBS writes it as swLLFlip."},
			               "provenance": provenance(CORE, PROFILE, LIBRARY, RUNTIME_SOURCE, MANUAL), "spatial": na("cabinet_or_service", CORE, MANUAL)})
		else:
			kind = "end-of-stroke" if address % 2 else "button"
			result.append({"id": flipper_column_id(address), "label": f"Unused Flipper Column {kind.title()} ({address})", "kind": "switch",
			               "binding": {"group": "pinmame.input.switch", "device": address}, "aliases": aliases("pinmame.switch", address, padded=False),
			               "availability": "unused",
			               "physical": {"location": "internal public address space", "switch_type": "other", "notes": base + " FLIP_SWNO(0,30) sets no FLIP_EOS, FLIP_SOL or upper FLIP_SW bit, so core_updateSw neither synthesizes nor copies this bit, and s11.c's pia4a_r reads only matrix columns 1-8: the ROM cannot see it. PinMAME models no end-of-stroke switch on this machine." + (" S11.VBS names it swURFlip/swULFlip, constants that do not follow this column." if address in (81, 83) else "")},
			               "provenance": provenance(CORE, PROFILE), "spatial": na("unused", CORE)})

	result.append({"id": "dip.jumper-w5", "label": "Country Jumper W5 (fitted)", "kind": "dip_switch",
	               "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": [{"namespace": "pinmame.dip", "value": "0"}],
	               "availability": "used",
	               "physical": {"location": "backbox, CPU board", "switch_type": "dip", "notes": "PinMAME's pia2a_r returns core_getDip(0)<<7 for PIA 2800 port A. On the System 9 CPU schematic that is U5's PA7, pulled up through SR14-10 and tied to ground by jumper W5, which the manual lists among the jumpers that should be connected. A fitted W5 reads 0, PinMAME's default for this game."},
	               "provenance": provenance(CORE, MANUAL, PROFILE), "spatial": na("dip_switch", MANUAL)})
	return result, matrix_ids


# ---------------------------------------------------------------- outputs

SOLENOID_IDS = {1: "coil.outhole-kicker", 2: "coil.dummy-drop-target-reset", 3: "coil.funhouse-eject", 4: "flasher.corkscrew", 5: "flasher.cycle-jump",
                6: "coil.cycle-jump-eject", 7: "flasher.backbox-player-3", 8: "flasher.backbox-player-1", 9: "flasher.backbox-player-4", 10: "flasher.backbox-player-2",
                11: "gi.general-illumination", 12: "coil.token-dispenser", 13: "relay.backbox-insert-illumination", 15: "coil.knocker", 16: "coil.coin-lockout",
                17: "coil.left-kicker", 18: "coil.right-kicker", 19: "coil.upper-jet-bumper", 20: "coil.left-jet-bumper", 21: "coil.lower-jet-bumper"}
SOLENOID_LABELS = {1: "Outhole Kicker", 2: "Dummy Drop Target Reset", 3: "Funhouse Eject", 4: "Corkscrew Flashers", 5: "Cycle Jump Flashers",
                   6: "Cycle Jump Eject", 7: "Player 3 Flashers (Backbox)", 8: "Player 1 Flashers (Backbox)", 9: "Player 4 Flashers (Backbox)", 10: "Player 2 Flashers (Backbox)",
                   11: "General Illumination Relay K1", 12: "Token Dispenser (German Games)", 13: "Backbox Insert Illumination Relay", 15: "Knocker", 16: "Coin Lockout Coil",
                   17: "Left Kicker (Slingshot)", 18: "Right Kicker (Slingshot)", 19: "Upper Jet Bumper", 20: "Left Jet Bumper", 21: "Lower Jet Bumper"}
SOLENOID_KINDS = {4: "flasher", 5: "flasher", 7: "flasher", 8: "flasher", 9: "flasher", 10: "flasher", 11: "gi", 13: "relay"}
FLASHER_PAIR = "Two #63 flash lamps in series from solenoid B+ through a 5 ohm 10 W resistor, with a 330 ohm 7 W warming resistor to ground (playfield wiring sheet)."
BACKBOX_FLASHER = FLASHER_PAIR + " They are in the backbox: the solenoid-location drawing does not number them on the playfield, and the known-working script flashes the backglass from this address."
PLAYER_NAMES = " The solenoid table and the wiring sheet call 7 Player 3 and 10 Player 2; the solenoid list beside the location drawing has the two exchanged. The two agreeing sources are followed."
SOLENOID_NOTES = {
	1: "Kicks the drained ball from the outhole (45) into the shooter lane. The ROM fires it at game start and for every new ball (gameplay run).",
	2: "Raises the Dummy drop target (29). The ROM fires it at game start, with every new ball and after the bull's-eye (18) is hit (gameplay run); adjustment 31 also times an unhit exposure out after 20 s.",
	3: "Kicks a ball resting in the Funhouse hole (24) back into play (gameplay run).",
	4: FLASHER_PAIR + " The solenoid-location drawing puts one in the middle of the Corkscrew and one in the rear left corner. The ROM fires them when a ball enters the Corkscrew at 19 and again when it collects the duck bonus at 9 (gameplay run). PinMAME's PWM block types 3 and 4 as flash bulbs, one address too low at the start of the range; that affects its modelled brightness only.",
	5: FLASHER_PAIR + " The solenoid-location drawing puts both between the Cycle Jump's center and lower rings. The ROM fires them with the Cycle Jump eject 6 (gameplay run). PinMAME's PWM block leaves 5 untyped.",
	6: "Kicks a ball resting in the Cycle Jump's lower-ring hole (25) back into play, also after it fell there from the center or upper ring (gameplay and million runs).",
	7: BACKBOX_FLASHER + PLAYER_NAMES,
	8: BACKBOX_FLASHER,
	9: BACKBOX_FLASHER,
	10: BACKBOX_FLASHER + PLAYER_NAMES + " PinMAME's PWM block stops at 9 and leaves 10 untyped.",
	11: (
		"The illumination strings behind relay K1 on the D-8345 power supply (3J7 SPECIAL RELAY, pin 1 SOL 11). Its contact is closed at rest and carries the whole 6.3 V AC illumination feed: playfield, coin door and insert board. "
		"Public 1 energizes the relay and turns that illumination off: PinMAME types 11 as a reversed 6.3 V AC output and the known-working script's PFGI turns the lights off while it is on. The ROM blinks it with game effects and holds it on while tilted (gameplay run). "
		"On the playfield it feeds 29 bulbs: 26 sockets in the board and one #44 (24-6549 in socket 24-6416) in each of the three jet bumpers, none of them in the lamp matrix. Three more bulbs are on the coin door, and the insert board has its own, which no source counts; those have no playfield position. Part 5580-09555-00 is relay K1, not a lamp. "
		"K1 stands upstream of the relay on 13, which switches only the insert board's branch: the backbox is dark while either of them is on. The script uses 11 for the playfield illumination only and 13 for its backglass."
	),
	12: (
		"Not fitted on domestic games: the solenoid table prints Not Used with the note 'On German games, the solenoid-12 wiring is used for the token-dispenser solenoid', and the wiring sheet's list prints Token Dispenser (Int'l Only). "
		"The ROM pulses it with each free-credit award (special-award run), so its state is explained either way."
	),
	13: (
		"The solenoid table prints Insert Illumination; the wiring sheet's list and the solenoid list print Not Used. The table is followed because three other sources describe the load: PinMAME types 13 as the reversed 6.3 V AC backbox illumination output, the known-working script switches its backglass lighting off while 13 is on, and owners describe a separate relay on the backbox door that switches the backbox lighting. "
		"Photographs of three machines show the place: a cube relay on the edge of the insert board beside a two-resistor strip, its coil on the strip and its contacts in the brown and green pair that feeds the insert-board bulbs, which is the branch that the power wiring sheet takes from K1 (11). "
		"Public 1 turns the backbox insert illumination off. The ROM turns it on at game start and off when the served ball closes the plunger switch 46, and turns it on again with the kickers, the COMET ramp entrance and the drain lanes (gameplay and ramp-order runs). No retained source gives the relay's part number."
	),
	15: "Cabinet knocker. The ROM fires it with a free-credit award (special-award run). The generic System 9 cabinet sheet draws a bell on SOL.15; the game's own solenoid table and list both name a knocker with this part.",
	16: "Coin lockout coil 7L16 behind the coin door, energized in attract mode and throughout the observed games, which never exceeded the maximum credits. The manual says it de-energizes once the credits exceed that maximum and stays off until they fall below it. Both ROMs drop it on entry to the diagnostic display test and pulse it in Test 02.",
}
SCRIPT_SOLENOIDS = frozenset({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15})
CABINET_ROLES = {12: "cabinet.token-dispenser", 13: "cabinet.backbox-illumination-relay", 15: "cabinet.knocker", 16: "cabinet.coin-lockout"}
SPECIAL_SWITCH = {17: 47, 18: 48, 19: 40, 20: 41, 21: 42}


def build_outputs(geometry: dict, photographs: dict) -> list[dict]:
	result = []
	for address in range(1, 65):
		binding = {"group": "pinmame.output.solenoid", "device": address}
		if address in data.SOLENOIDS:
			function, sol_type, wire, cpu, field, transistor, part = data.SOLENOIDS[address]
			wiring = {"board": CPU_BOARD, "driver_transistor": transistor, "drive_connection": f"{cpu}; {field}", "drive_wire": wire}
			if address in data.UNUSED_SOLENOIDS:
				note = f"The solenoid table ({sol_type}, {transistor}), the wiring sheet and the solenoid list all print Not Used."
				if address == 14:
					note += " The cabinet sheet ends SOL.14 at NC. Only the solenoid test pulses it; the sweep is not fitment."
				else:
					note += " Special #6 has a driver on the board and no load. PinMAME's sxx.ssSw slot for 22 is 0, so no switch fires it, but pia1ca2_w routes PIA 1 output CA2 through setSSSol to 22 while the enable 23 is set. None of the retained runs moves it, and a pulse there would reach no load."
				result.append({"id": f"coil.not-used-{address}", "label": f"Not Used ({transistor})", "kind": "coil", "binding": binding,
				               "aliases": aliases("pinmame.solenoid", address), "availability": "unused",
				               "physical": {"location": "no fitted load", "notes": note}, "wiring": wiring,
				               "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE), "spatial": na("unused", MANUAL, RUNTIME_SOURCE)})
				continue
			note = SOLENOID_NOTES.get(address, "")
			if address in SPECIAL_SWITCH:
				sp_wire, sp_cpu, sp_field = data.SPECIAL_SWITCH_WIRING[address]
				note = (f"{sol_type.capitalize()}: on the machine its own special switch ({sp_wire}, {sp_cpu}, {sp_field}) fires it through the CPU board while the game-on enable 23 is set. "
				        f"PinMAME publishes it whenever matrix switch {SPECIAL_SWITCH[address]} closes while 23 is set (sxx.ssSw), which the switch-test and gameplay runs show; the solenoid test does not step it, as the manual says.")
			note += f" Solenoid table: '{function}', {sol_type}, {wire}, {cpu}, {field}, {transistor}, {part or 'no part number'}."
			physical = {"notes": note}
			if part and not part.startswith("#") and address != 11:
				physical["part_number"] = part
			if SOLENOID_KINDS.get(address) == "flasher":
				physical["quantity"] = 2
			physical["location"] = ("playfield, coin door and backbox insert board" if address == 11 else "backbox" if address in (7, 8, 9, 10, 13) else
			                        "cabinet" if address in (12, 15, 16) else "playfield")
			item = {"id": SOLENOID_IDS[address], "label": SOLENOID_LABELS[address], "kind": SOLENOID_KINDS.get(address, "coil"), "binding": binding,
			        "aliases": aliases("pinmame.solenoid", address), "availability": "optional" if address in data.OPTIONAL_SOLENOIDS else "used",
			        "physical": physical, "wiring": wiring,
			        "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE, *((RUNTIME_L4_SOURCE,) if address <= 16 else ()), *((SCRIPT,) if address in SCRIPT_SOLENOIDS else ()), *((OWNERS, THREADS, GALLERY) if address == 13 else ()), *((THREADS, GALLERY) if address in (4, 5, 11) else ()))}
			if physical["location"] == "playfield" or address == 11:
				place(item, "solenoid", address, geometry, photographs)
			else:
				item["spatial"] = na("cabinet_or_service", MANUAL)
				item["roles"] = [CABINET_ROLES.get(address, "cabinet.backbox-flasher")]
			result.append(item)
			continue
		if address == 23:
			result.append({"id": "relay.game-on-flipper-enable", "label": "Game On (Flipper Relay K1 and Special Solenoid Enable)", "kind": "relay", "binding": binding,
			               "aliases": aliases("pinmame.solenoid", address), "availability": "used", "roles": ["cabinet.flipper-enable-relay"],
			               "physical": {"location": "backbox, CPU board", "notes": "PinMAME's S11_GAMEONSOL: the special-solenoid and flipper enable, published while the ROM enables play. The System 9 CPU schematic draws relay K1 (SA-8994) on the CPU board, switched by Q86 from the same 7402 gating as the special-solenoid drivers; its contacts carry solenoid ground onto 1J19-1 and 1J19-2, the flipper grounds of the cabinet buttons. The gameplay run shows 23 rising at game start, dropping at the playfield-tilt closure and returning with the next ball; the switch-test run shows it set throughout diagnostics. The manual's 'flipper relay is de-energized with sub-test 25' is not reproduced: this ROM's solenoid test stops at 16."},
			               "provenance": provenance(CORE, PROFILE, MANUAL, RUNTIME_SOURCE), "spatial": na("cabinet_or_service", MANUAL, CORE)})
			continue
		if address in (45, 46, 47, 48):
			side = "Right" if address < 47 else "Left"
			power = address in (45, 47)
			result.append({"id": f"virtual.{side.lower()}-flipper-{'power' if power else 'hold'}-synthetic", "label": f"{side} Flipper {'Power' if power else 'Hold'} (synthetic)",
			               "kind": "virtual", "binding": binding, "aliases": aliases("pinmame.solenoid", address), "availability": "used",
			               "physical": {"notes": f"PinMAME fabricates this state from flipper-column button {82 if side == 'Right' else 84} while the game-on enable 23 is set, because the driver declares no FLIP_SOL; both of the pair assert together (gameplay run). There is no CPU driver behind it: the cabinet button switches the {side.lower()} flipper (FL23/600-30/2600-50VDC) directly through relay K1. A recreation drives that flipper from this pair."},
			               "provenance": provenance(CORE, PROFILE, MANUAL, RUNTIME_SOURCE, SCRIPT), "spatial": na("virtual", CORE)})
			continue
		reasons = {24: "Reserved System 9/11 public output between the game-on enable and the C-side range; the driver populates nothing here.",
		           49: "CORE_FIRSTSIMSOL: the simulator's fake ball-shooter solenoid; nothing on this machine drives it."}
		if address in reasons:
			note = reasons[address]
		elif 25 <= address <= 32:
			note = "C-side relay alias: sxx.muxSol is 0 for Comet, so updsol never copies 1-8 here and the machine has no A/C relay."
		elif 33 <= address <= 36:
			note = "Generic upper-flipper range; core_getSol serves it only on WPC and SAM generations, so it reads 0 on System 9."
		elif 37 <= address <= 44:
			note = "Sound-overlay/printer range; Comet's gameSpecific1 is 0 (no S11_SNDOVERLAY or S11_PRINTERLINE), so nothing is published here."
		else:
			note = "Custom-solenoid space; the driver declares custSol 0, so PinMAME publishes no output here." if address >= 51 else "Unassigned gap below the custom-solenoid base."
		result.append({"id": f"virtual.solenoid-{address}", "label": f"Unused Solenoid {address}", "kind": "virtual", "binding": binding,
		               "aliases": aliases("pinmame.solenoid", address), "availability": "unused", "physical": {"notes": note},
		               "provenance": provenance(CORE, PROFILE, RUNTIME_SOURCE), "spatial": na("virtual", CORE)})

	for address in range(1, 65):
		label, literal, function, location = data.LAMPS[address]
		column, row = divmod(address - 1, 8)
		drive_wire, drive = data.LAMP_COLUMNS[column]
		return_wire, ret = data.LAMP_ROWS[row]
		note = f"Lamp matrix cell '{literal}', lamp-list item '{function}'."
		if location == "backbox":
			note += " A backbox lamp: the playfield lamp-location drawing does not number it."
		if address == 57:
			note += " No bulb is fitted here. Photographs of the ONE MILLION sign from several machines show two sockets, both on column 8 (YEL-GRY) and row 3 (RED-ORG), which is lamp 59; none is on this lamp's row 1 (RED-BRN). The lamp list has 57 and 59 exchanged. The ROM switches both together (million run), so its activity here is explained and reaches no bulb. The identifier predates the finding."
		if address == 59:
			note += " The illuminated ONE MILLION WHEN LIT sign that stands behind the Cycle Jump's upper ring. The matrix prints One Million here and at 57, the lamp list calls 59 NOT USED, and photographs settle it: the sign's two sockets are wired in parallel to column 8 (YEL-GRY) and row 3 (RED-ORG), this lamp. The ROM lights it when 1-9-8-6 is completed on the last ball (million run). The identifier predates the finding."
		item = {"id": device_id("lamp", address), "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": address},
		        "aliases": aliases("pinmame.lamp", address), "availability": "unused" if address == 57 else "used",
		        "physical": {"location": location, "notes": note},
		        "wiring": {"board": CPU_BOARD + " lamp matrix", "drive_connection": drive, "drive_wire": drive_wire,
		                   "return_connection": ret, "return_wire": return_wire},
		        "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE, *((OWNERS, THREADS) if address in (57, 59) else ()))}
		if address == 59:
			item["physical"]["quantity"] = 2
		if address == 57:
			item["spatial"] = na("unused", THREADS, RUNTIME_SOURCE)
		elif location == "backbox":
			item["spatial"] = na("cabinet_or_service", MANUAL)
			item["roles"] = ["cabinet.backglass"]
		else:
			place(item, "lamp", address, geometry, photographs)
		result.append(item)
	return result


# ---------------------------------------------------------------- mechanisms

def build_mechanisms(matrix_ids: dict[int, str], outputs: list[dict]) -> tuple[list[dict], list[dict]]:
	coils = {o["binding"]["device"]: o["id"] for o in outputs if o["binding"]["group"] == "pinmame.output.solenoid"}
	mechanisms, relationships = [], []

	def add(identifier, label, kind, actuators, sensors, behavior, *refs):
		mechanisms.append({"id": identifier, "label": label, "kind": kind, "actuators": actuators, "sensors": [matrix_ids.get(s, s) for s in sensors],
		                   "behavior": behavior, "provenance": provenance(MANUAL, CORE, RUNTIME_SOURCE, SCRIPT, *refs)})

	add("mech.outhole-and-shooter-lane", "Outhole and shooter lane", "kicker", [coils[1]], [45, 46],
	    "One ball and no trough. The ball rests in the outhole (45, initially closed); the outhole kicker (1) sends it into the shooter lane, where it rests on the plunger switch (46) until the manual plunger launches it. "
	    "The ROM serves at game start and after each drain, together with the drop-target reset (2).")
	add("mech.dummy-drop-target", "Dunk the Dummy drop target and bull's-eye", "drop_target_bank", [coils[2]], [29, 18],
	    "One drop target (assembly D-9612) stands in front of a fixed bull's-eye standup (18). Its microswitch (29) stays closed while it is down. With the target down the ball can hit 18, which advances the bonus multiplier 2X-5X; the ROM then raises the target with 2. "
	    "If 18 is not hit in time (adjustment 31, 20 s) the ROM raises it as well. Hold 29 closed until 2 fires, then release it.")
	add("mech.funhouse-eject", "Funhouse kick-out hole", "kicker", [coils[3]], [24],
	    "Kick-out hole on the right side (ball eject B-9361-R-3). A ball at rest closes 24; the ROM scores, collects the rabbit bonus when lit, and fires 3 to return it to play.")
	add("mech.cycle-jump", "Cycle Jump ramp and rings", "kicker", [coils[6]], [25, 26, 27],
	    "A jump ramp at the upper right throws the ball into one of three stacked plastic rings. The lower ring's kick-out hole (25) holds the ball until the ROM fires 6. The center (26) and upper (27) rings have rollover wires; the three rings stand in line over one sloping lane, so a ball in the upper ring rolls over 27, 26 and into 25, and one in the center ring over 26 into 25. The ROM awards the ring it landed in once: 27, 26, 25 in that order added exactly 1,000,000 with One Million lit. "
	    "The left return lane (44) lights all three rings. On the last ball, with 5X lit, the lit upper ring scores 1,000,000 (million run).", IPDB)
	add("mech.corkscrew", "Corkscrew", "other", [], [19, 9],
	    "A spiral ramp in the rear left corner. The ball is shot up the long lane on the left edge, passes the wire gate (19), climbs the orange spiral round its flash-lamp post and comes out over the star rollover (9) beside the top lanes. Pulse 19, then 9: the ROM scores 20,000 on 19 and collects the lit duck bonus at 9, but only after 19. "
	    "A ball too slow for the spiral rolls back out through 19. There is no coil; 4 flashes the post and the corner behind it.", IPDB, TABLE)
	add("mech.comet-ramp", "COMET ramp", "other", [], [50, 28],
	    "The center ramp climbs from an entrance gate (50), loops round the top of the playfield above the bumpers and leaves through an exit gate (28) at the right wall, just above the mouth of the shooter lane, back onto the playfield. "
	    "50 scores 10 points and starts an effect; 28 scores the ride and advances the 30K / 50K / 100K sequence. A ball that fails to climb the ramp rolls back over 50 only. There is no coil.", PARTS)
	for coil, switch, label in ((17, 47, "Left kicker (slingshot)"), (18, 48, "Right kicker (slingshot)"), (19, 40, "Upper jet bumper"), (20, 41, "Left jet bumper"), (21, 42, "Lower jet bumper")):
		add(f"mech.{slug(label.split(' (')[0])}", label, "kicker", [coils[coil]], [switch],
		    f"The ball closes switch {switch} and the special solenoid {coil} kicks it away; on the machine the device's own special switch fires the coil through the CPU board while the game-on enable 23 is set, and in PinMAME a closure of {switch} publishes {coil} (sxx.ssSw). The solenoid test does not step it. Mechanical strength and recovery are table-owned.")
		relationships.append({"id": f"rel.switch-{switch}-fires-{coil}", "kind": "pulse", "source": matrix_ids[switch], "destination": coils[coil],
		                      "provenance": provenance(CORE, MANUAL, RUNTIME_SOURCE)})
	add("mech.right-flipper", "Right flipper and lane change switch", "other", [coils[45], coils[46]], [flipper_column_id(82), 30],
	    "One 50 V right flipper (FL23/600-30/2600-50VDC) wired to the right cabinet button through relay K1. The Lane Change switch stacked on it closes with it; the ROM moves the lit top lane on it. PinMAME takes both from flipper-column button 82: it copies 82 into 30 and fabricates 45/46 while 23 is set. Stroke timing is table-owned.")
	add("mech.left-flipper", "Left flipper", "other", [coils[47], coils[48]], [flipper_column_id(84)],
	    "One 50 V left flipper (FL23/600-30/2600-50VDC) wired to the left cabinet button through relay K1. PinMAME fabricates 47/48 from button 84 while 23 is set; the left side has no matrix switch.")
	relationships.append({"id": "rel.flipper-column-82-to-matrix-30", "kind": "direct", "source": flipper_column_id(82), "destination": matrix_ids[30],
	                      "provenance": provenance(CORE, PROFILE, RUNTIME_SOURCE)})
	for address in (45, 46, 47, 48):
		relationships.append({"id": f"rel.game-on-gates-{address}", "kind": "relay_gated", "source": "relay.game-on-flipper-enable", "destination": coils[address],
		                      "provenance": provenance(CORE, MANUAL, RUNTIME_SOURCE)})
	relationships.append({"id": "rel.reset-raises-29", "kind": "inverted", "source": coils[2], "destination": matrix_ids[29],
	                      "provenance": provenance(MANUAL, SCRIPT)})
	return mechanisms, relationships


# ---------------------------------------------------------------- sources

def excerpt_records(root: Path) -> list[dict]:
	records = []
	for excerpt_id, (filename, locator, image) in EXCERPT_FILES.items():
		path = EXCERPTS / filename
		record = {"id": excerpt_id, "locator": locator, "method": "manual", "path": path.as_posix(),
		          "reviewed": True, "sha256": EXCERPT_DIGESTS[excerpt_id], "transcribed_by": "curator"}
		if image:
			digest, derivation = IMAGE_DERIVATIONS[excerpt_id]
			record.update(image=(EXCERPTS / image).as_posix(), image_sha256=digest, image_derivation=derivation)
		records.append(record)
	return records


def build_sources(root: Path, geometry: dict, photographs: dict) -> list[dict]:
	excerpts = {e["id"]: e for e in excerpt_records(root)}
	manual_ids = ["switch-matrix", "lamp-matrix", "solenoid-table", "location-parts-lists", "playfield-wiring", "operation-and-diagnostics", "backbox-wiring", "cpu-flipper-relay", "cabinet-wiring"]
	runtime = load_json(root / RUNTIME)
	retained = "external:pinmame-manuals/by-machine/williams.comet.1985/"
	sources = [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": data.PINMAME_REVISION,
		 "locator": "Pinned catalog driver records comet_l5 (root) and comet_l4 (clone)", "license": "LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{data.PINMAME_REVISION}", "revision": data.PINMAME_REVISION,
		 "locator": "src/wpc/s11games.c comet INITGAMEFULL and driver blocks; src/wpc/s11.c s11_dispS9, pia2a_r, pia4a_r, setSSSol, updsol, comet_ PWM block; src/wpc/core.c core_updateSw, core_getSol, core_swSeq2m; s11.h; core.h",
		 "license": "BSD-3-Clause AND LicenseRef-PinMAME-Old-MAME", "attribution": "PinMAME contributors; s11.c, s11.h and s11games.c are marked BSD-3-Clause, core.c, core.h and driver.c are unmarked and fall under the old MAME license in the pinned LICENSE", "excerpts": [excerpts["pinmame-contract"]]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository",
		 "locator": "Williams System 9/11 public address rules: matrix 1-64, diagnostics -7 to -4, flipper column 81-88, solenoids 1-64 with the game-on enable at 23, lamps 1-64, GI on an ordinary solenoid address",
		 "license": "MIT", "attribution": "pinmame-game-defs curation"},
		{"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/548/" + quote(data.MANUAL_FILENAME),
		 "original_filename": data.MANUAL_FILENAME, "sha256": data.MANUAL_SHA256, "acquired_at": "2026-12-23T14:16:00Z",
		 "locator": f"Comet Instruction Manual 16-540-101 with schematics, June 1985, 42 pages, IPDB machine 548; retained at {retained}ipdb/. Exact pages in the excerpts.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database",
		 "excerpts": [excerpts[e] for e in manual_ids]},
		{"id": SUPPLEMENT, "kind": "manual", "uri": "https://www.ipdb.org/files/548/" + quote(data.SUPPLEMENT_FILENAME),
		 "original_filename": data.SUPPLEMENT_FILENAME, "sha256": data.SUPPLEMENT_SHA256, "acquired_at": "2026-12-23T14:16:00Z",
		 "locator": f"One-page Manual Supplement for the Game Adjustment Table, IPDB machine 548; retained at {retained}ipdb/. Its statement on function 33 is quoted in the operation-and-diagnostics excerpt.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database",
		 "excerpts": [excerpts["operation-and-diagnostics"]]},
		{"id": PARTS, "kind": "manual", "uri": "https://www.planetarypinball.com/reference/partsmanuals/WMS_Parts_Blue_16-9064-B/files/assets/seo/page258.html",
		 "sha256": RETAINED_FILES["parts-catalog/page258.html"], "acquired_at": "2026-12-23T14:27:00Z",
		 "locator": f"Williams parts catalog 16-9064-B, page 258 (printed 4-4), WIREFORMS AND BALL GATE LOCATIONS COMET (540); the page and its two images are retained at {retained}parts-catalog/.",
		 "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by Planetary Pinball Supply", "excerpts": [excerpts["ramp-gates"]]},
		{"id": OWNERS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/comet-any-fans-out-there", "sha256": RETAINED_FILES["forum/pinside-comet-backbox-relay.txt"], "acquired_at": "2026-12-23T15:00:00Z",
		 "locator": f"Extracts of owners' threads on the ramp switches, the backbox relay, the lane-change switch and lamp 59, each with its URL, retained at {retained}forum/. Leads that corroborate factory sources; not factory documents.",
		 "license": "NOASSERTION", "attribution": "Pinside forum members", "excerpts": [excerpts["ramp-gates"], excerpts["owner-reports"]]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=548", "sha256": IPDB_PAGE_SHA256, "acquired_at": "2026-12-23T14:16:00Z",
		 "locator": f"IPDB machine 548 through the Internet Archive capture 20260130214212, retained as {retained}ipdb/machine-548.html: Comet, Williams, June 1985, model number 540, Williams System 9, 8,100 units; notable features flippers (2), pop bumpers (3), slingshots (2), standup targets (9), kick-out holes (2), drop target (1) that protects a stationary target, left crossover return lane, Corkscrew ramp upper left, Cycle Jump ramp upper right. "
		 "Its photographs, retained under external:pinmame-review-artifacts/comet-1985/ipdb-photos/ with pinned hashes, show the ONE MILLION WHEN LIT sign behind the upper ring (image-10, -17, -18), a bare playfield, whole (image-14) and its rear half (image-15), the Corkscrew spiral and its gate (image-9, -19, -A4), the front half of the bare playfield with its drilled holes (image-20), the lit playfield (image-13), the playfield underside (image-A17) and the insert board (image-B19).",
		 "license": "NOASSERTION", "attribution": "The Internet Pinball Database"},
		{"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{SCRIPT_CORPUS_REVISION}/Comet%20%28Williams%201985%29%20w%20VR%20Room%20v2.3.vbs",
		 "revision": SCRIPT_CORPUS_REVISION, "sha256": SCRIPT_SHA256,
		 "locator": "Pinned known-working corpus script of the VPX table version 2.3 by UnclePaulie, built on the retained table by bord: cGameName comet_l5, S11.VBS, UseSolenoids 2. Runtime authority for the solenoid callbacks, switch handlers and ball routing in the excerpt.",
		 "license": "NOASSERTION", "attribution": "UnclePaulie; bord; credited contributors", "excerpts": [excerpts["script-contract"]]},
		{"id": LIBRARY, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "sha256": VPM_S11_SHA256,
		 "locator": "Retained machine-neutral s11.vbs that the table loads with LoadVPM \"01560000\", \"S11.VBS\", 3.26: cabinet constants and the flipper-column buttons swLRFlip 82 and swLLFlip 84.",
		 "license": "NOASSERTION", "attribution": "VPinMAME script library contributors", "excerpts": [excerpts["script-library"]]},
		{"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": RUNTIME.as_posix(), "sha256": sha256(root / RUNTIME), "revision": data.PINMAME_REVISION,
		 "locator": f"Compact evidence recomputed by tools/summarize_comet_runtime.py from seven LibPinMAME harness runs of comet_l5 (solenoid test, switch test, gameplay, special award, One Million, COMET ramp order, Corkscrew order), each from a newly initialized state directory, library SHA-256 {data.LIBRARY_SHA256}, ROM archive {data.ROM_SHA256['comet_l5']}; raw runs under external:pinmame-review-artifacts/{MACHINE_ID}/harness, manifest SHA-256 {runtime['source']['sha256']}.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded"},
		{"id": RUNTIME_L4_SOURCE, "kind": "runtime_scenario", "uri": RUNTIME_L4.as_posix(), "sha256": sha256(root / RUNTIME_L4), "revision": data.PINMAME_REVISION,
		 "locator": f"Compact evidence recomputed by tools/summarize_comet_runtime.py from the comet_l4 solenoid-test run (ROM archive {data.ROM_SHA256['comet_l4']}), retained beside the L-5 runs.",
		 "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded"},
	]
	sources += [{**source, "excerpts": [excerpts["table-script"]]} if source["id"] == TABLE else source for source in geometry["sources"]]
	sources.append({"id": CALLOUT_SOURCE, "kind": "human_review", "uri": "internal:" + CALLOUTS.as_posix(), "sha256": sha256(root / CALLOUTS),
	                "locator": "Factory location-drawing callout check of the switch (PDF 25), solenoid and lamp (PDF 26) drawings: every callout read independently on gridded tiles of the retained renders without table data, per-page control and callout fits; a placement whose own callout lands within 0.07 normalized under both fits agrees (tools/drawing_callouts.py). Callout 30 is left out, because photographs show the switch elsewhere, and so is lamp 59, which the drawing does not number.",
	                "license": "NOASSERTION", "attribution": "pinmame-game-defs curation"})
	pictures = [excerpts["owner-photographs"], excerpts["spatial-method"]]
	for source_id, uri, attribution, what in (
		(THREADS, "https://pinside.com/pinball/forum/topic/comet-any-fans-out-there", "Pinside forum members; the post number is in each file name", "Pictures from owners' threads: a bare board from both sides, wired undersides, the ONE MILLION sign's sockets and the backbox relay"),
		(GALLERY, "https://pinside.com/pinball/machine/comet/gallery", "Pinside gallery contributors", "Pictures of the machine gallery, most of one machine's playfield taken apart, from above and below"),
	):
		folder, digest = spatial.FOLDERS[source_id]
		sources.append({"id": source_id, "kind": "human_review", "uri": uri, "sha256": digest, "acquired_at": "2026-12-24T18:00:00Z",
		                "locator": f"{what}; retained at {retained}photos/{folder}, whose manifest has this record's digest and whose sources.json gives each picture's address, topic and time.",
		                "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": attribution, "excerpts": pictures})
	register, check = photographs["register"], photographs["sign_check"]
	sources.append({"id": REGISTER_SOURCE, "kind": "human_review", "uri": "internal:" + spatial.REGISTER.as_posix(), "sha256": sha256(root / spatial.REGISTER),
	                "locator": f"Photo register: {len(register['positions'])} positions read independently on the table's playfield picture and on two wired undersides, each checked on photographs of other boards that are fitted through parts visible in both (tools/playfield_register.py, limit {register['limit']}). The reads are retained at external:pinmame-review-artifacts/{register['retained_artifacts']['directory']}, manifest SHA-256 {register['retained_artifacts']['manifest_sha256']}.",
	                "license": "NOASSERTION", "attribution": "pinmame-game-defs curation", "excerpts": [excerpts["spatial-method"]]})
	sources.append({"id": SIGN_SOURCE, "kind": "human_review", "uri": "internal:" + spatial.SIGN.as_posix(), "sha256": sha256(root / spatial.SIGN),
	                "locator": f"The table's model of the ONE MILLION sign compared with {len(check['photos'])} photographs of two assembled machines, each through a camera fitted on at least {min(p['controls'] for p in check['photos'].values())} lamp inserts (tools/photo_cameras.py): the middle of the sign's words lies at most {max(p['offset'] for p in check['photos'].values())} from the model's at the height that the model gives them, and further away with the height left free.",
	                "license": "NOASSERTION", "attribution": "pinmame-game-defs curation", "excerpts": [excerpts["spatial-method"]]})
	return sources


# ---------------------------------------------------------------- definition

def build_definition(root: Path = ROOT) -> dict:
	geometry, callouts, photographs = load_geometry(root), load_callouts(root), load_photographs(root)
	if set(data.SWITCHES) | data.UNUSED_SWITCHES != set(range(1, 65)) or set(data.SWITCHES) & data.UNUSED_SWITCHES:
		raise RuntimeError("Comet switch inventory is incomplete or overlapping")
	if set(data.SOLENOIDS) != set(range(1, 23)) or set(data.LAMPS) != set(range(1, 65)):
		raise RuntimeError("Comet solenoid or lamp inventory is incomplete")
	runtime = load_json(root / RUNTIME)
	if runtime["source"]["sha256"] != RUNTIME_MANIFEST_SHA256 or load_json(root / RUNTIME_L4)["source"]["sha256"] != RUNTIME_MANIFEST_SHA256:
		raise RuntimeError("Comet runtime evidence cites an unexpected raw-run manifest")
	inputs, matrix_ids = build_inputs(geometry, photographs)
	outputs = build_outputs(geometry, photographs)
	mechanisms, relationships = build_mechanisms(matrix_ids, outputs)
	common = "Both drivers select the same cometGameData: GEN_S9, s11_dispS9, no A/C relay, FLIP_SWNO(0,30), special switches 47/48/40/41/42, and the same sound and speech ROMs; only the U20 game ROM differs."
	drivers = [
		{"id": "comet_l5", "description": "Comet (L-5)", "year": "1985", "manufacturer": "Williams", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "Production L-5 game software, the retained tables' cGameName. " + common + " Service tests, gameplay, the credit award and the scoring probes were run on this ROM."},
		{"id": "comet_l4", "clone_of": "comet_l5", "description": "Comet (L-4)", "year": "1985", "manufacturer": "Williams", "flags": 0, "physical_compatibility": "identical",
		 "variant_notes": "Earlier production L-4 game software. " + common + " Its solenoid test steps the identical 01-16 sequence (runtime evidence); no L-4 gameplay run is claimed."},
	]
	displays = []
	for index, start, width, identifier, label in (
		(2, 21, 7, "display.player-1", "Player 1 score, seven 7-segment digits (upper left)"),
		(3, 29, 7, "display.player-2", "Player 2 score, seven 7-segment digits (upper right)"),
		(0, 1, 7, "display.player-3", "Player 3 score, seven 7-segment digits (lower left)"),
		(1, 9, 7, "display.player-4", "Player 4 score, seven 7-segment digits (lower right)"),
		(4, 0, 1, "display.credits-left", "Credits, left digit (C-8365 4-digit display)"),
		(5, 8, 1, "display.credits-right", "Credits, right digit (C-8365 4-digit display)"),
		(6, 20, 1, "display.ball-in-play-match-left", "Ball In Play / Match, left digit (C-8365 4-digit display)"),
		(7, 28, 1, "display.ball-in-play-match-right", "Ball In Play / Match, right digit (C-8365 4-digit display)"),
	):
		displays.append({"id": identifier, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1,
		                 "physical_location": "cabinet_or_service", "provenance": provenance(CORE, MANUAL, RUNTIME_SOURCE),
		                 "spatial": na("cabinet_or_service", MANUAL, CORE)})
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Comet", "manufacturer": "Williams", "year": 1985, "model_number": "540", "ipdb_id": 548,
		            "opdb_id": "Gryd3-MLqjd", "kind": "physical_pinball",
		            "playfield": geometry["playfield"]},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x800", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {
			"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
			"mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "display_inventory": "validated",
			"diagnostic_enumeration": "validated", "runtime_observation": "validated", "causal_exercise": "validated", "emulator_normalization": "validated",
			"spatial_placement": "observed"}},
		"drivers": drivers, "inputs": inputs, "outputs": outputs, "displays": displays, "mechanisms": mechanisms, "relationships": relationships,
		"sources": build_sources(root, geometry, photographs), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	drawing_callouts.apply_to_definition(definition, callouts, CALLOUT_SOURCE)
	return definition


def build_report(definition: dict, root: Path = ROOT) -> dict:
	records = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	photographs = load_photographs(root)
	return {
		"format": "pinmame-spatial-blockers" if definition["coverage"]["status"] == "partial" else "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": "x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view",
		"geometry_seed": GEOMETRY.as_posix(),
		"geometry_seed_sha256": sha256(root / GEOMETRY),
		"located": [{"id": r["id"], "label": r["label"], "binding": r["binding"], "placements": r["spatial"]["placements"]}
		            for r in records if isinstance(r.get("spatial"), dict) and "placements" in r["spatial"]],
		"blockers": [{"placements": [placement_id(*key, index) for index in (1, 2)], "reason": reason} for key, reason in UNSETTLED.items()],
		"unplaced": [{"id": r["id"], "label": r["label"], "binding": r.get("binding")} for r in records if "spatial" not in r],
		"not_applicable": [{"id": r["id"], "reason": r["spatial"]["reason"]} for r in records if isinstance(r.get("spatial"), dict) and r["spatial"].get("status") == "not_applicable"],
		"projections": [{"kind": kind, "address": address, "disclosure": text} for (kind, address), text in sorted(PROJECTIONS.items())],
		"photo_register": {"seed": spatial.REGISTER.as_posix(), "seed_sha256": sha256(root / spatial.REGISTER), "limit": photographs["register"]["limit"],
		                   "pages": {key: {"locator": photographs["register"]["pages"][key]["locator"], **page} for key, page in photographs["result"]["pages"].items()},
		                   "positions": photographs["result"]["positions"], "open_holes": photographs["result"]["open_holes"]},
		"sign_check": {"seed": spatial.SIGN.as_posix(), "seed_sha256": sha256(root / spatial.SIGN), **photographs["sign_check"]},
		"callout_check": callout_summary(definition, root),
		"readiness": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"], "unresolved_conflicts": len(unresolved_conflicts(definition))},
	}


def callout_summary(definition: dict, root: Path) -> dict:
	seed = load_callouts(root)
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed.get("limit", drawing_callouts.LIMIT))
	return drawing_callouts.summary(seed, decisions, CALLOUTS.as_posix(), sha256(root / CALLOUTS))


def render_report(report: dict) -> str:
	lines = ["# Comet (1985) spatial evidence", "", f"**Decision: {report['readiness']['status']}.** Missing: {', '.join(report['readiness']['missing']) or 'nothing'}.", "",
	         report["coordinate_convention"] + ".", ""]
	lines += [f"Geometry seed `{report['geometry_seed']}` SHA-256 `{report['geometry_seed_sha256']}`.", ""]
	lines += ["## Placed devices", "", "| Device | Binding | Placements |", "| --- | --- | --- |"]
	lines += [f"| `{r['id']}` | {r['binding']['group']} {r['binding']['device']} | " + "; ".join(f"({p['x']}, {p['y']}) {p['provenance']['status']}" for p in r["placements"]) + " |" for r in report["located"]]
	lines += ["", "## Blockers", ""] + [f"- {', '.join(f'`{name}`' for name in blocker['placements'])}: {blocker['reason']}" for blocker in report["blockers"]]
	register = report["photo_register"]
	lines += ["", "## Photo register", "", f"Seed `{register['seed']}` SHA-256 `{register['seed_sha256']}`; every check lies within {register['limit']} of its position.", ""]
	lines += [f"- `{key}` ({page['locator']})" + (f": {page['controls']} controls, largest residual {page['residual_max']}." if page["controls"] else ": the frame.") for key, page in register["pages"].items()]
	lines += ["", "| Placement | Position | Page | Enclosed | Largest check offset |", "| --- | --- | --- | --- | --- |"]
	lines += [f"| `{pid}` | ({p['x']}, {p['y']}) | {p['page']} | {'yes' if p['enclosed'] else 'no'} | {max(c['offset'] for c in p['checks'])} |" for pid, p in register["positions"].items()]
	sign = report["sign_check"]
	lines += ["", "## ONE MILLION sign", "", f"Seed `{sign['seed']}` SHA-256 `{sign['seed_sha256']}`. The middle of the modelled face is at ({sign['face_middle'][0]}, {sign['face_middle'][1]}).", ""]
	lines += [f"- {key}: {photo['controls']} lamp inserts within {photo['largest_pixels']} pixels; middle of the words at ({photo['x']}, {photo['y']}), {photo['offset']} away." for key, photo in sign["photos"].items()]
	check = report["callout_check"]
	lines += ["", "## Factory drawing callout check", "", check["rule"], "",
	          f"Seed `{check['seed']}` SHA-256 `{check['seed_sha256']}`: {check['validated']} of {check['checked']} checked placements agree with their own callout.", ""]
	for key, page in check["pages"].items():
		lines.append(f"- `{key}` ({page['locator']}): {page['controls']} controls, control RMS {page['control_rms']}, {page['callout_fit_pairs']} of {page['callout_pairs']} callout pairs in the fit, leave-one-out max {page['callout_loo_max']}.")
	if check["not_validated"]:
		lines += ["", "Not agreeing or not checked:", ""]
		lines += [f"- `{pid}`: callout {d['label']}" + (f", {d['reason']}" if "reason" in d else f", offsets {d['control_offset']} / {d['callout_offset']}") for pid, d in check["not_validated"].items()]
	lines += ["", "## What the positions mark", ""] + [f"- {p['kind']} {p['address']}: {p['disclosure']}" for p in report["projections"]]
	lines += ["", "## Unplaced devices", ""] + ([f"- `{r['id']}`: {r['label']}" for r in report["unplaced"]] or ["None."])
	lines.append("")
	return "\n".join(lines)


# ---------------------------------------------------------------- products

def verify_excerpts(root: Path = ROOT) -> None:
	for excerpt_id, (filename, _locator, image) in EXCERPT_FILES.items():
		path = root / EXCERPTS / filename
		if not path.is_file() or sha256(path) != EXCERPT_DIGESTS[excerpt_id]:
			raise RuntimeError(f"Comet excerpt missing or changed: {path}")
		if image and sha256(root / EXCERPTS / image) != IMAGE_DERIVATIONS[excerpt_id][0]:
			raise RuntimeError(f"Comet excerpt image missing or changed: {image}")


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build_definition(root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Invalid Comet definition: " + "; ".join(errors))
	report = build_report(definition, root)
	path = AUTHOR_READY if definition["coverage"]["status"] == "author_ready" else DEFINITION
	return {path: canonical_bytes(definition), KNOWLEDGE: (root / KNOWLEDGE_SEED).read_bytes(),
	        REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8")}


def check(root: Path = ROOT) -> None:
	result = products(root)
	stale = DEFINITION if AUTHOR_READY in result else AUTHOR_READY
	if (root / stale).exists():
		raise RuntimeError(f"Comet has a stale opposing-status record: {stale}")
	for path, payload in result.items():
		if not (root / path).is_file() or (root / path).read_bytes() != payload:
			raise RuntimeError(f"Comet deterministic artifact missing or drifted: {path}")
	print("Comet definition, knowledge note, excerpts and spatial reports match the deterministic curator.")


def generate(root: Path = ROOT) -> None:
	result = products(root)
	if AUTHOR_READY not in result and (root / AUTHOR_READY).exists():
		raise RuntimeError("Refusing to overwrite an author-ready Comet record with a partial one")
	for path, payload in result.items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(payload)
	if AUTHOR_READY in result and (root / DEFINITION).exists():
		(root / DEFINITION).unlink()


def verify_evidence(root: Path = ROOT) -> None:
	verify_excerpts(root)
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(n) for n in names):
		raise RuntimeError("PINMAME_MANUALS_ROOT, PINMAME_REVIEW_ARTIFACTS_ROOT and PINMAME_VPX_SOURCES_ROOT must be configured for --verify-evidence")
	manuals, review, vpx = (Path(os.environ[n]) for n in names)
	geometry, photographs = load_geometry(root), load_photographs(root)
	from build_external_evidence_manifest import build_manifest, check_manifest
	table = geometry["table"]
	extraction = vpx / table["extraction"]
	if sha256(vpx / table["path"]) != table["sha256"] or sha256(extraction / "script.vbs") != table["embedded_script_sha256"]:
		raise RuntimeError("Comet retained table or embedded script changed")
	manifest = build_manifest(extraction, "comet_l5")
	if (check_manifest(extraction, "comet_l5"), len(manifest["files"]), sum(f["size"] for f in manifest["files"])) != (table["manifest_sha256"], table["file_count"], table["total_bytes"]):
		raise RuntimeError("Comet table extraction changed")
	gamedata = load_json(extraction / "gamedata.json")
	bounds, playfield = geometry["bounds"], geometry["playfield"]
	if bounds != {side: gamedata[side] for side in ("left", "top", "right", "bottom")} or \
	   (playfield["width"], playfield["height"]) != (bounds["right"] - bounds["left"], bounds["bottom"] - bounds["top"]):
		raise RuntimeError("Comet geometry bounds disagree with the retained table")
	anchors = {kind: {str(address): [name.split(".")[1] for name in names] for address, names in rows.items()} for kind, rows in ANCHORS.items()}
	placed = {name.split(".")[1]: name for name in (*CONTROL_OBJECTS, *(name for rows in ANCHORS.values() for names in rows.values() for name in names))}
	if geometry["anchors"] != anchors or geometry["controls"] != [name.split(".")[1] for name in CONTROL_OBJECTS] or set(geometry["objects"]) != set(placed):
		raise RuntimeError("Comet geometry anchors disagree with the reviewed assignment")
	script = (extraction / "script.vbs").read_text(encoding="latin-1")
	bound = {(int(a), int(b)) for a, b in re.findall(r"(?m)^\s*NFadeLm\s+(\d+)\s*,\s*l(\d+)z\b", script)}
	if bound != {(n, n) for n in ANCHORS["lamp"]}:
		raise RuntimeError("Comet lamp anchors disagree with the table script's bindings")
	spatial.verify(photographs["register"], photographs["sign"], manuals, review, vpx, extraction, manuals / "by-machine" / MACHINE_ID)
	for name, full in placed.items():
		if geometry["objects"][name] != geometry_object(extraction, full):
			raise RuntimeError(f"Comet geometry object drifted: {name}")
	callouts = load_callouts(root)
	drawing_callouts.verify_retained(callouts, root, manuals, review)
	check = review / callouts["retained_artifacts"]["directory"]
	if load_json(check / "reviewed-seed.json") != {key: value for key, value in callouts.items() if key != "retained_artifacts"}:
		raise RuntimeError("Comet callout seed disagrees with the retained reading")
	size = (playfield["width"], playfield["height"])
	for key, page in callouts["pages"].items():
		reading = load_json(check / f"reads-{key}.json")
		if [(r["label"], r["pixel"]) for r in page["reads"]] != [(r["label"], r["pixel"]) for r in reading["reads"]] or \
		   [(c["feature"], c["pixel"]) for c in page["controls"]] != [(c["feature"], c["pixel"]) for c in reading["controls"]]:
			raise RuntimeError(f"Comet callout reads disagree with the retained reading: {key}")
		if [(c["object"], c["xy"]) for c in page["controls"]] != \
		   [(name, [_round_point(geometry["objects"][name][axis] / length) for axis, length in zip("xy", size)]) for name in geometry["controls"]]:
			raise RuntimeError(f"Comet callout controls disagree with the table geometry: {key}")
	folder = manuals / "by-machine" / MACHINE_ID / "ipdb"
	expected = {folder / data.MANUAL_FILENAME: data.MANUAL_SHA256, folder / data.SUPPLEMENT_FILENAME: data.SUPPLEMENT_SHA256, folder / "machine-548.html": IPDB_PAGE_SHA256,
	            **{folder.parent / name: digest for name, digest in RETAINED_FILES.items()},
	            **{review / "comet-1985" / "ipdb-photos" / name: digest for name, digest in PHOTOS.items()}}
	changed = [str(path) for path, digest in expected.items() if not path.is_file() or sha256(path) != digest]
	if changed:
		raise RuntimeError("Comet retained document or photograph changed: " + ", ".join(changed))
	if sha256(review / "vpm-script-libs" / "s11.vbs") != VPM_S11_SHA256:
		raise RuntimeError("Retained s11.vbs changed")
	from summarize_comet_runtime import OUTPUTS, build
	if any(canonical_bytes(value) != (root / OUTPUTS[game]).read_bytes() for game, value in build(review / MACHINE_ID / "harness").items()):
		raise RuntimeError("Comet raw runtime evidence disagrees with the compact evidence")
	print("Comet retained documents, photographs, script library, raw runs, table geometry and callout renders match the pinned evidence.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--verify-evidence", action="store_true")
	args = parser.parse_args()
	if args.check:
		check()
	elif args.verify_evidence:
		verify_evidence()
	else:
		generate()


if __name__ == "__main__":
	main()

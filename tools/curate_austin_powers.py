#!/usr/bin/env python3
"""Curate the physical Stern Austin Powers (2001) machine definition.

Deterministic, side-effect-free builder that embeds every reviewed switch, solenoid, flasher, lamp, GI,
mechanism, and variant fact alongside the committed spatial seed (``tools/seeds/stern/austin-powers-2001-spatial.json``)
and derived runtime evidence (``evidence/runtime/whitestar/austin-service-tests-and-gameplay.json``).
``--check`` refuses drift; ``--regenerate`` writes the partial definition, knowledge note, and spatial reports.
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

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
	sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402

MACHINE_ID = "stern.austin-powers.2001"
PARTIAL_PATH = ROOT / "machines/partial/stern/austin-powers-2001.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/stern/austin-powers-2001.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/austin-powers-2001.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/stern/austin-powers-2001.md"
SPATIAL_SEED_PATH = ROOT / "tools/seeds/stern/austin-powers-2001-spatial.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/stern/austin-powers-2001.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/stern/austin-powers-2001.md"
RUNTIME_EVIDENCE_PATH = "evidence/runtime/whitestar/austin-service-tests-and-gameplay.json"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
CONTROLLER_SOURCE = "controller-profile.pinmame-whitestar"
IDENTITY_IPDB_SOURCE = "ipdb.4504.austin-powers-2001"
IDENTITY_OPDB_SOURCE = "opdb.g43bw.austin-powers-2001"
MANUAL_SOURCE = "manual.stern.austin-powers.2001"
BULLETINS_SOURCE = "service-bulletins.stern.austin-powers.128-133"
VPX_TABLE_SOURCE = "vpx-table.austin-powers-javier-1-01"
VPX_SCRIPT_SOURCE = "vpx-script.austin-powers-javier-1-01"
VPX_EXTRACTION_SOURCE = "vpx-extraction.austin-powers-javier-1-01"
VPX_CORPUS_SOURCE = "vpx-script.austin-powers-vpw-1-0-4"
VPM_LIBRARY_SOURCE = "vpm-script-library.sega-vbs"
RUNTIME_SOURCE = "runtime.austin-powers.service-tests-and-gameplay"
ROM_SOURCE = "rom.stern.austin-powers.3-02"

ROM_ARCHIVE_SHA256 = "2030eb1a3a0184ffa36dcfeefb15ec49cf5d22c2ea770e30d07e464a8577d8ff"
RUN_MANIFESTS = {
	"austin-stacking-opto": "5a92f3f9c4841b50e8081ddfe3b40e967011964bd0faba47676f93a53aeca997",
	"austin-gameplay": "24187ec82c5c46581647f03e95ab6d574a1cfec5b1dbd6a2d577f81177956332",
	"austin-single-coil-test": "c160aa9872d7e66c038adec24fa64c860f554484814a9013f8554e37d59cc0ae",
}

TABLE_NAME = "Austin Powers (Stern 2001) 1.01.vpx"
TABLE_SHA256 = "e590de940b46c12da36008518ed16df4f9b088dc373bf59643a42df881b9bfbf"
SCRIPT_SHA256 = "06c326502baef4d61e62b0b81d7aaa24ec3e70a935000300560167dd0bf463bc"
CORPUS_SCRIPT_SHA256 = "e489d3f599f61f2ece80a7d26cb27a114cd1f7128fd1211c184f6d17ef277d7f"
VPX_CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
WORLD_OBJ_SHA256 = "7d16f8a635142d27a87ef4e6b4c1d9d025d3c00aa9608935f69e80468105ec95"

MANUAL_NAME = "Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf"
MANUAL_SHA256 = "43b880eb23248d78eaddb8682100135df120150ba3fae3c2b83ccd4ed212e861"
SB128_SHA256 = "91b4f72b3512d5ae06c577ba4a04b9f56baa39496834d3511b0de37d6cdb372d"
SB133_SHA256 = "6386bc8ac2ffab47024ba8aa7a5d2518b8e55ded09f184480e50d7616a9782fe"
IPDB_CAPTURE_SHA256 = "ba113b0f4f2f3e1396489e842ee1bc74fd182f5ba42f706c6c54e059ed363ef7"

VPM_SEGA_SHA256 = "d6e508aac5163fc6d93155e630a1ef5e9c57c3ef3416ada8930dca046daf4924"
VPM_CORE_SHA256 = "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2115.0
TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2115"

EXTRACTION_FILE_COUNT = 856
EXTRACTION_TOTAL_BYTES = 60752584
EXTRACTION_MANIFEST_SHA256 = "7ddbc4a55cb80d4c146db07dc51932aca1ddc07bd84700cd75d786ac5ec9061e"
EXTRACTION_RELATIVE_PATH = Path("stern/austin-powers-2001/Austin Powers (Stern 2001) 1.01")

EXCERPT_ROOT = ROOT / f"evidence/excerpts/{MACHINE_ID}"
MANUALS_DIRECTORY = f"pinmame-manuals/by-machine/{MACHINE_ID}/ipdb-4504"
IPDB_URL = "https://www.ipdb.org/machine.cgi?id=4504"
EXCERPT_CREDIT = "curator, read from the rendered page"
TEXT_CREDIT = "curator, transcribed from the rendered page and cross-checked against manual tables"

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"
GI_GROUP = "pinmame.output.gi"

DRIVER_IDS = ("aust201", "aust300", "aust301", "austin", "austinf", "austing", "austini")


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def provenance(status: str, *refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *refs)}


def _placement_note(kind: str, address: int) -> str:
	seed = _spatial_seed()
	bucket = {"switch": "switches", "solenoid": "solenoids", "lamp": "lamps"}[kind]
	entries = seed[bucket].get(str(address)) or []
	if not entries:
		return ""
	parts = []
	for entry in entries:
		text = f"{entry['vpx_type']} {entry['object']}"
		if entry.get("coord_source") == "world_obj_bounds":
			text += " (world-space OBJ bounds center)"
		if entry.get("projection"):
			text += f" [projection: {entry['projection']}]"
		if entry.get("note"):
			text += f" ({entry['note']})"
		parts.append(text)
	return " Placement from retained table: " + ", ".join(parts) + "."


def _spatial_seed() -> dict[str, Any]:
	return load_json(SPATIAL_SEED_PATH)


def located(kind: str, address: int, device_id: str, role: str) -> dict[str, Any] | None:
	seed = _spatial_seed()
	bucket = {"switch": "switches", "solenoid": "solenoids", "lamp": "lamps"}[kind]
	entries = seed[bucket].get(str(address))
	if not entries:
		return None
	placements = []
	for idx, entry in enumerate(entries, start=1):
		pid = f"{device_id}.{role}.{idx}" if len(entries) > 1 else f"{device_id}.{role}"
		placements.append({
			"id": pid,
			"role": role,
			"space": "playfield",
			"x": entry["x"],
			"y": entry["y"],
			"provenance": provenance("observed", VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
		})
	return {"status": "observed", "placements": placements}


def _device(
	identifier: str,
	label: str,
	kind: str,
	group: str,
	device_number: int,
	availability: str,
	refs: tuple[str, ...],
	*,
	status: str = "validated",
	aliases: list[dict[str, str]] | None = None,
	roles: list[str] | None = None,
	normally_closed: bool | None = None,
	pulse: bool | None = None,
	initial_active: bool | None = None,
	physical: dict[str, Any] | None = None,
	wiring: dict[str, Any] | None = None,
	spatial: dict[str, Any] | None = None,
) -> dict[str, Any]:
	rec: dict[str, Any] = {
		"id": identifier,
		"label": label,
		"kind": kind,
		"availability": availability,
		"binding": {"group": group, "device": device_number},
		"provenance": provenance(status, *refs),
	}
	if aliases:
		rec["aliases"] = aliases
	if roles:
		rec["roles"] = roles
	if normally_closed is not None:
		rec["normally_closed"] = normally_closed
	if pulse is not None:
		rec["pulse"] = pulse
	if initial_active is not None:
		rec["initial_active"] = initial_active
	if physical:
		rec["physical"] = physical
	if wiring:
		rec["wiring"] = wiring
	if spatial:
		rec["spatial"] = spatial
	return rec


# --- Switch definitions --------------------------------------------------------------------------------
SW_DRIVE_COLS = {
	1: ("Q1", "GRN-BRN", "CN5-P1"), 2: ("Q2", "GRN-RED", "CN5-P3"),
	3: ("Q3", "GRN-ORG", "CN5-P4"), 4: ("Q4", "GRN-YEL", "CN5-P5"),
	5: ("Q5", "GRN-BLK", "CN5-P6"), 6: ("Q6", "GRN-BLU", "CN5-P7"),
	7: ("Q7", "GRN-VIO", "CN5-P8"), 8: ("Q8", "GRN-GRY", "CN5-P9"),
}
SW_RETURN_ROWS = {
	1: ("U400", "WHT-BRN", "CN7-P9"), 2: ("U400", "WHT-RED", "CN7-P8"),
	3: ("U400", "WHT-ORG", "CN7-P7"), 4: ("U400", "WHT-YEL", "CN7-P6"),
	5: ("U401", "WHT-GRN", "CN7-P5"), 6: ("U401", "WHT-BLU", "CN7-P3"),
	7: ("U401", "WHT-VIO", "CN7-P2"), 8: ("U401", "WHT-GRY", "CN7-P1"),
}

# sw -> (label, printed, mounting, part, sw_type, availability, roles, pulse)
SWITCHES: dict[int, tuple[str, str, str, str, str, str, tuple[str, ...], bool]] = {
	1: ("Left Cabinet Button (UK Only)", "LEFT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", "button", "optional", ("cabinet.uk-button-left",), False),
	2: ("4th Coin Slot", "4TH COIN SLOT", "On Coin Door", "180-5024-00", "other", "optional", ("cabinet.coin.fourth",), True),
	3: ("6th Coin Slot", "6TH COIN SLOT", "On Coin Door", "Future Use", "other", "optional", ("cabinet.coin.sixth",), True),
	4: ("Right Coin Slot", "RIGHT COIN SLOT", "On Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.right",), True),
	5: ("Center Coin Slot / DBA", "CENTER COIN SLOT / DBA", "On Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.center",), True),
	6: ("Left Coin Slot", "LEFT COIN SLOT", "On Coin Door", "180-5024-00", "other", "used", ("cabinet.coin.left",), True),
	7: ("5th Coin Slot", "5TH COIN SLOT", "On Coin Door", "Future Use", "other", "optional", ("cabinet.coin.fifth",), True),
	8: ("Right Cabinet Button (UK Only)", "RIGHT BUTTON (UK ONLY)", "on Cabinet side", "180-5160-00", "button", "optional", ("cabinet.uk-button-right",), False),
	9: ("Not Used Switch 9", "NOT USED", "", "", "other", "unused", (), False),
	10: ("Not Used Switch 10", "NOT USED", "", "", "other", "unused", (), False),
	11: ("4-Ball Trough #1 (Left)", "4-BALL TROUGH #1 (LEFT)", "On Assembly", "180-5119-02", "microswitch", "used", ("trough.ball-1",), False),
	12: ("4-Ball Trough #2", "4-BALL TROUGH #2", "On Assembly", "180-5119-02", "microswitch", "used", ("trough.ball-2",), False),
	13: ("4-Ball Trough #3", "4-BALL TROUGH #3", "On Assembly", "180-5119-02", "microswitch", "used", ("trough.ball-3",), False),
	14: ("4-Ball Trough VUK Opto", "4-BALL TROUGH VUK OPTO", "On Assembly", "515-5173-00 / 515-5174-00", "opto", "used", ("trough.vuk-opto",), False),
	15: ("4-Ball Stacking Opto", "4-BALL STACKING OPTO", "On Assembly", "515-5173-00 / 515-5174-00", "opto", "used", ("trough.jam",), False),
	16: ("Shooter Lane", "SHOOTER LANE", "Under Playfield", "180-5157-00", "microswitch", "used", ("shooter-lane",), False),
	17: ("Not Used Switch 17", "NOT USED", "", "", "other", "unused", (), False),
	18: ("Center Ramp Enter", "CENTER RAMP ENTER", "On Ramp Assy.", "180-5057-00", "microswitch", "used", ("ramp.center-enter",), True),
	19: ("Not Used Switch 19", "NOT USED", "", "", "other", "unused", (), False),
	20: ("Not Used Switch 20", "NOT USED", "", "", "other", "unused", (), False),
	21: ("Toilet", "TOILET", "Under Playfield", "500-6227-01", "microswitch", "used", ("saucer.toilet",), False),
	22: ("Dr. Evil Up", "DR. EVIL UP", "On Assembly", "180-5052-00", "microswitch", "used", ("mechanism.dr-evil.up",), False),
	23: ("Dr. Evil Down", "DR. EVIL DOWN", "On Assembly", "180-5052-00", "microswitch", "used", ("mechanism.dr-evil.down",), False),
	24: ("Dr. Evil (Target)", "DR. EVIL (TARGET)", "On Assembly", "180-5083-00", "microswitch", "used", ("target.dr-evil",), True),
	25: ("(M)OJO Standup", "(M)OJO STANDUP", "Under Playfield", "500-6139-04", "leaf", "used", ("target.mojo-m",), True),
	26: ("M(O)JO Standup", "M(O)JO STANDUP", "Under Playfield", "500-6139-04", "leaf", "used", ("target.mojo-o1",), True),
	27: ("MO(J)O Standup", "MO(J)O STANDUP", "Under Playfield", "500-6139-04", "leaf", "used", ("target.mojo-j",), True),
	28: ("MOJ(O) Standup", "MOJ(O) STANDUP", "Under Playfield", "500-6139-04", "leaf", "used", ("target.mojo-o2",), True),
	29: ("Austin Standup", "AUSTIN STANDUP", "Under Playfield", "500-6139-05", "leaf", "used", ("target.austin",), True),
	30: ("Powers Standup", "POWERS STANDUP", "Under Playfield", "500-6139-05", "leaf", "used", ("target.powers",), True),
	31: ("Dr. Evil Left Standup", "DR. EVIL LEFT STANDUP", "Under Playfield", "500-6138-04", "leaf", "used", ("target.dr-evil-left",), True),
	32: ("Dr. Evil Right Standup", "DR. EVIL RIGHT STANDUP", "Under Playfield", "500-6138-04", "leaf", "used", ("target.dr-evil-right",), True),
	33: ("Left Orbit", "LEFT ORBIT", "Under Playfield", "500-6227-01", "microswitch", "used", ("orbit.left",), True),
	34: ("Spinner (Opto)", "SPINNER (OPTO)", "On Assembly", "520-5212-00", "opto", "used", ("spinner.mini-me",), True),
	35: ("Center Ramp Enter (Opto)", "CENTER RAMP ENTER (OPTO)", "On Ramp Assy.", "520-5082-00 / 520-5083-01", "opto", "used", ("ramp.center-opto",), True),
	36: ("Not Used Switch 36", "NOT USED", "", "", "other", "unused", (), False),
	37: ("Right Ramp Enter", "RIGHT RAMP ENTER", "On Ramp Assy.", "180-5087-00", "microswitch", "used", ("ramp.right-enter",), True),
	38: ("Right Ramp Exit", "RIGHT RAMP EXIT", "On Ramp Assy.", "180-5087-00", "microswitch", "used", ("ramp.right-exit",), True),
	39: ("Right Orbit", "RIGHT ORBIT", "Under Playfield", "500-6227-02", "microswitch", "used", ("orbit.right",), True),
	40: ("Not Used Switch 40", "NOT USED", "", "", "other", "unused", (), False),
	41: ("Left Ramp Enter", "LEFT RAMP ENTER", "On Ramp Assy.", "180-5087-00", "microswitch", "used", ("ramp.left-enter",), True),
	42: ("Left Ramp Exit", "LEFT RAMP EXIT", "On Ramp Assy.", "180-5087-00", "microswitch", "used", ("ramp.left-exit",), True),
	43: ("Laser Beam Home", "LASER BEAM HOME", "On Assembly", "180-5119-02", "microswitch", "used", ("mechanism.laser-beam.home",), False),
	44: ("Laser Beam Enable", "LASER BEAM ENABLE", "On Assembly", "180-5119-02", "microswitch", "used", ("mechanism.laser-beam.enable",), False),
	45: ("Laser Beam Loaded", "LASER BEAM LOADED", "On Assembly", "180-5181-00", "microswitch", "used", ("mechanism.laser-beam.loaded",), False),
	46: ("Scoop", "SCOOP", "On Assembly", "180-5183-00", "microswitch", "used", ("saucer.scoop",), False),
	47: ("Left Top Lane", "LEFT TOP LANE", "Under Playfield", "500-6227-02", "microswitch", "used", ("lane.top-left",), True),
	48: ("Right Top Lane", "RIGHT TOP LANE", "Under Playfield", "500-6227-02", "microswitch", "used", ("lane.top-right",), True),
	49: ("Left Bumper", "LEFT BUMPER", "On Assembly", "180-5015-03", "leaf", "used", ("bumper.left",), True),
	50: ("Right Bumper", "RIGHT BUMPER", "On Assembly", "180-5015-03", "leaf", "used", ("bumper.right",), True),
	51: ("Bottom Bumper", "BOTTOM BUMPER", "On Assembly", "180-5015-03", "leaf", "used", ("bumper.bottom",), True),
	52: ("Dancing Austin", "DANCING AUSTIN", "On Assembly", "180-5119-02", "microswitch", "used", ("mechanism.dancing-austin",), True),
	53: ("Fire Button", "FIRE BUTTON", "Frnt Top Molding", "180-5174-00", "button", "used", ("cabinet.fire-button",), False),
	54: ("Start Button", "START BUTTON", "Cabinet Front", "180-5174-00", "button", "used", ("cabinet.start",), False),
	55: ("Slam Tilt", "SLAM TILT", "On Coin Door", "180-5022-00", "tilt", "used", ("cabinet.slam-tilt",), True),
	56: ("Plumb Bob Tilt", "PLUMB BOB TILT", "Inside Cabinet", "535-5319-00 / 535-7563-01", "tilt", "used", ("cabinet.tilt",), True),
	57: ("Left Outlane", "LEFT OUTLANE", "Under Playfield", "500-6227-02", "microswitch", "used", ("lane.outlane-left",), True),
	58: ("Left Return Lane", "LEFT RETURN LANE", "Under Playfield", "500-6227-01", "microswitch", "used", ("lane.inlane-left",), True),
	59: ("Left Slingshot", "LEFT SLINGSHOT", "On Assembly", "180-5054-00", "leaf", "used", ("slingshot.left",), True),
	60: ("Right Outlane", "RIGHT OUTLANE", "Under Playfield", "500-6227-02", "microswitch", "used", ("lane.outlane-right",), True),
	61: ("Right Return Lane", "RIGHT RETURN LANE", "Under Playfield", "500-6227-01", "microswitch", "used", ("lane.inlane-right",), True),
	62: ("Right Slingshot", "RIGHT SLINGSHOT", "On Assembly", "180-5054-00", "leaf", "used", ("slingshot.right",), True),
	63: ("Not Used Switch 63", "NOT USED", "", "", "other", "unused", (), False),
	64: ("Not Used Switch 64", "NOT USED", "", "", "other", "unused", (), False),
}


def switch_id(address: int) -> str:
	if address in SWITCHES:
		return f"switch.{address}-{slug(SWITCHES[address][0])}"
	return {
		-3: "switch.memory-protect",
		-2: "switch.volume-red-left",
		-1: "switch.service-credit-green-right",
		0: "switch.begin-test-black-enter",
		81: "switch.81-right-flipper-end-of-stroke",
		82: "switch.82-right-flipper-button",
		83: "switch.83-left-flipper-end-of-stroke",
		84: "switch.84-left-flipper-button",
	}[address]


def _switch_wiring(address: int) -> dict[str, Any]:
	col = (address - 1) // 8 + 1
	row = (address - 1) % 8 + 1
	q_comp, d_wire, d_conn = SW_DRIVE_COLS[col]
	u_comp, r_wire, r_conn = SW_RETURN_ROWS[row]
	return {
		"board": "Whitestar CPU/Sound board 520-5136-16 switch matrix",
		"drive_wire": d_wire,
		"drive_connection": d_conn,
		"return_wire": r_wire,
		"return_connection": r_conn,
		"return_component": f"column drive {q_comp}; row receiver {u_comp}",
	}


def _dedicated_switch(address: int) -> dict[str, Any]:
	spec = {
		-3: ("Coin Door Memory Protect", "MEMORY PROTECT", "BLK-RED", "CN6-P12", True, ("cabinet.memory-protect",), "Opened when coin door opens to allow adjustments; wired N.C. to ground on PDF p. 112."),
		-2: ("Volume / Left (Red Button)", "#6 VOLUME (RED BUTTON)", "GRY-BLU", "CN6-P8", False, ("cabinet.service.down",), "Portals service LEFT / Volume Down button on coin door (DS-6)."),
		-1: ("Service Credit / Right (Green Button)", "#7 SERV. CRED. (GREEN BUTTON)", "GRY-VIO", "CN6-P9", False, ("cabinet.service.up",), "Portals service RIGHT / Service Credit button on coin door (DS-7)."),
		0: ("Begin Test / Enter (Black Button)", "#8 BEGIN TEST (BLACK BUTTON)", "GRY-BLK", "CN6-P10", False, ("cabinet.service.enter",), "Portals service ENTER / Begin Test button on coin door (DS-8)."),
		81: ("Right Flipper End-of-Stroke", "#4 RIGHT FLIPPER E.O.S.", "GRY-YEL", "CN6-P6", True, ("flipper.right.eos",), "Normally closed EOS leaf on right flipper assembly (PDF p. 110; Switch Matrix Grid p. 30 prints CN6-P5 while Flipper Circuit p. 110 skips pin 5 as key and lands GRY-YEL on CN6-P6). Because init_austin declares FLIP_SOL(FLIP_L), PinMAME 46e1a01a (core.c:1859-1870) synthesizes and overwrites public 81 every update, publishing 1 at simulated full stroke (when the physical N.C. contact is open) — the reverse of Whitestar's normal public 1 = closed-contact convention."),
		82: ("Right Flipper Button", "#3 RIGHT FLIPPER BUTTON", "GRY-ORG", "CN6-P4", False, ("cabinet.flipper.right",), "Normally open right cabinet flipper button (DS-3); drives Q16 (public 45/46), verified in austin-gameplay."),
		83: ("Left Flipper End-of-Stroke", "#2 LEFT FLIPPER E.O.S.", "GRY-RED", "CN6-P3", True, ("flipper.left.eos",), "Normally closed EOS leaf on left flipper assembly (PDF p. 110). Because init_austin declares FLIP_SOL(FLIP_L), PinMAME 46e1a01a (core.c:1859-1870) synthesizes and overwrites public 83 every update, publishing 1 at simulated full stroke (when the physical N.C. contact is open) — the reverse of Whitestar's normal public 1 = closed-contact convention."),
		84: ("Left Flipper Button", "#1 LEFT FLIPPER BUTTON", "GRY-BRN", "CN6-P2", False, ("cabinet.flipper.left",), "Normally open left cabinet flipper button (DS-1); drives Q15 (public 47/48), verified in austin-gameplay."),
	}[address]
	label, printed, wire, conn, nc, roles, notes = spec
	identifier = switch_id(address)
	aliases = [{"namespace": "pinmame.switch", "value": str(address)}, {"namespace": "manual.label", "value": printed}]
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE)
	if address in (-2, -1, 0, 82, 84):
		refs += (RUNTIME_SOURCE,)
	spatial = located("switch", address, identifier, "sensor") if address in (81, 83) else not_applicable("cabinet_or_service", MANUAL_SOURCE)
	if address in (81, 83):
		refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
		notes += _placement_note("switch", address)
	return _device(
		identifier, label, "switch", SWITCH_GROUP, address, "used", refs,
		aliases=aliases, roles=list(roles), normally_closed=nc, pulse=False,
		physical={"switch_type": "button" if address in (-2, -1, 0, 82, 84) else "leaf" if address in (81, 83) else "other", "notes": notes},
		wiring={"board": "Whitestar CPU/Sound board 520-5136-16 dedicated switch input", "drive_wire": wire, "drive_connection": conn, "return_component": "U206"},
		spatial=spatial,
	)


def _matrix_switch(address: int) -> dict[str, Any]:
	label, printed, mounting, part, sw_type, availability, roles, pulse = SWITCHES[address]
	identifier = switch_id(address)
	aliases = [
		{"namespace": "pinmame.switch", "value": str(address)},
		{"namespace": "vpe-legacy.switch", "value": str(address)},
		{"namespace": "vpe-legacy.switch", "value": f"{address:03d}"},
	]
	if availability != "unused":
		aliases.append({"namespace": "manual.label", "value": printed})
	refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE)
	physical: dict[str, Any] = {"switch_type": sw_type}
	if part and part != "Future Use":
		physical["part_number"] = part
	if availability == "unused":
		physical["notes"] = "Printed NOT USED on Switch Matrix Grid (PDF p. 30) and Playfield Switch Wiring Diagram (PDF p. 108)."
		return _device(
			identifier, label, "switch", SWITCH_GROUP, address, "unused", refs,
			aliases=aliases, normally_closed=False, pulse=False, physical=physical,
			wiring=_switch_wiring(address), spatial=not_applicable("unused", MANUAL_SOURCE),
		)

	notes = f"Manual PDF pp. 30-31: {printed} ({mounting}" + (f", part {part}" if part else "") + ")."
	if address in (14, 15):
		notes += (
			" Trough opto (515-5173-00 / 515-5174-00). Whitestar's switch_r complements core_getSwCol and invSw is zero, "
			"so public 1 is a closed contact; austin-stacking-opto proves public 1 is active (holding 11-14 at 1 with 15=0 "
			"stays quiet; raising 15 to 1 fires Trough Up-Kicker 1 six times, followed by Auto Launch 2 after 15 drops to 0 "
			"and both 1 and 2 on the second raise), establishing normally_closed=false."
		)
		refs += (RUNTIME_SOURCE,)
	elif address == 34:
		notes += (
			" Pulse-Stretcher OPTO PCB 520-5212-00 (PDF p. 147): slotted QCK4 opto triggers NE555 monostable driving Q1 "
			"(MMBT3904LT) ON only when the vane interrupts the slot, so the matrix contact rests open (normally_closed=false)."
		)
	elif address == 35:
		notes += (
			" Long-Hop OPTO 520-5082-00 / 520-5083-01 (PDF p. 148). In austin-gameplay, pulsing public 35 to 1 immediately "
			"fired Flash: Time Machine (5), Time Machine Magnet (14), and Time Machine Motor (20); under Whitestar's "
			"complemented read path, active at public 1 establishes normally_closed=false."
		)
		refs += (RUNTIME_SOURCE,)
	elif address == 26:
		notes += " Table defect in retained 1.01 script: Sub Sw26Hit omits the underscore (Sw26_Hit), leaving sw26 unbound in 1.01."
	elif address == 52:
		notes += " Table omission in retained 1.01 script: switch 52 is not bound in 1.01; projected onto Primitive AustinDancerP."
	elif address in (59, 62):
		physical["quantity"] = 2
		notes += " Two parallel leaf switches (180-5054-00) share this matrix address."
	if address in (5, 16, 18, 21, 49, 50, 51, 53, 54, 59, 62):
		refs += (RUNTIME_SOURCE,)
	if address in (4, 5, 6, 54, 55, 56):
		refs += (VPM_LIBRARY_SOURCE,)

	is_cabinet = any(r.startswith("cabinet.") for r in roles)
	if is_cabinet:
		physical["location"] = "coin door" if "Coin Door" in mounting else "cabinet"
		spatial = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	else:
		spatial = located("switch", address, identifier, "sensor")
		if spatial:
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			notes += _placement_note("switch", address)
	physical["notes"] = notes
	initial_active = True if address in (11, 12, 13, 14, 23, 43) else None
	return _device(
		identifier, label, "switch", SWITCH_GROUP, address, availability, refs,
		aliases=aliases, roles=list(roles), normally_closed=False, pulse=pulse,
		initial_active=initial_active, physical=physical, wiring=_switch_wiring(address), spatial=spatial,
	)


def input_devices() -> list[dict[str, Any]]:
	items = [_dedicated_switch(a) for a in (-3, -2, -1, 0)]
	items.extend(_matrix_switch(a) for a in range(1, 65))
	items.extend(_dedicated_switch(a) for a in (81, 82, 83, 84))
	for a in (85, 86, 87):
		items.append(_device(
			f"switch.{a}-flipper-column-hole", f"Unused Flipper-Column Input {a}", "switch", SWITCH_GROUP, a, "unused",
			(CORE_SOURCE, CONTROLLER_SOURCE), aliases=[{"namespace": "pinmame.switch", "value": str(a)}],
			normally_closed=False, pulse=False,
			physical={"notes": "dedswitch_r reads only public 81-84 and 88 from the flipper column; this bit reaches no input of U206."},
			spatial=not_applicable("unused", CORE_SOURCE),
		))
	items.append(_device(
		"switch.88-not-used-ds-5", "Not Used Dedicated Input DS-5", "switch", SWITCH_GROUP, 88, "unused",
		(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.switch", "value": "88"}, {"namespace": "manual.address", "value": "DS-5"}],
		normally_closed=False, pulse=False,
		physical={"notes": "dedswitch_r routes flipper-column bit 7 to U206 input 5 (DS-5), printed NOT USED (GRY-GRN, CN6-P7) on PDF pp. 30 and 110."},
		wiring={"board": "Whitestar CPU/Sound board 520-5136-16 dedicated switch input", "drive_wire": "GRY-GRN", "drive_connection": "CN6-P7", "return_component": "U206"},
		spatial=not_applicable("unused", MANUAL_SOURCE),
	))
	for n in range(1, 9):
		used = n <= 5
		items.append(_device(
			f"switch.dip-{n}", f"SW300 Country Selector Bit {n}" if used else f"Unused DIP Bit {n}",
			"dip_switch", DIP_GROUP, n, "used" if used else "unused",
			(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPM_LIBRARY_SOURCE),
			aliases=[{"namespace": "pinmame.dip", "value": str(n)}],
			physical={"switch_type": "dip", "location": "Whitestar CPU/Sound board", "notes": (
				"CPU/Sound board SW300 country selector (PDF p. 52): bits 1-5 select country/pricing (all OFF = USA; UK = pos 2, 3, 4 ON)."
				if used else "Above the 5-bit country selector on SW300; unused."
			)},
			spatial=not_applicable("dip_switch", CORE_SOURCE),
		))
	return items


# --- Solenoid / Flasher definitions --------------------------------------------------------------------
# Q -> (label, printed, kind, availability, part, pwr_wire, pwr_conn, voltage, ctrl_wire, ctrl_conn, qty)
Q_OUTPUTS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str, int]] = {
	1: ("Trough Up-Kicker", "TROUGH UP-KICKER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-BLK", "J8-P1", 1),
	2: ("Auto Launch", "AUTO LAUNCH", "coil", "used", "24-940 / 090-5036-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-RED", "J8-P3", 1),
	3: ("Scoop", "SCOOP", "coil", "used", "23-800 / 090-5001-00B", "YEL-VIO", "J10-P4/5", 50, "BRN-ORG", "J8-P4", 1),
	4: ("Laser Beam Eject", "LASER BEAM EJECT", "coil", "used", "24-940 / 090-5002-10", "YEL-VIO", "J10-P4/5", 50, "BRN-YEL", "J8-P5", 1),
	5: ("Flash: Time Machine", "FLASH: TIME MACHINE", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BRN-GRN", "J8-P6", 1),
	6: ("Flash: Right Ramp (Low)", "FLASH: RIGHT RAMP (LOW)", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "BRN-BLU", "J8-P7", 1),
	7: ("Dancing Austin", "DANCING AUSTIN", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BRN-VIO", "J8-P8", 1),
	8: ("Toilet Post", "TOILET POST", "coil", "used", "27-1500 / 090-5004-00T", "BRN", "J7-P1", 20, "BRN-GRY", "J8-P9", 1),
	9: ("Left Bumper", "LEFT BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-BRN", "J9-P1", 1),
	10: ("Right Bumper", "RIGHT BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-RED", "J9-P2", 1),
	11: ("Bottom Bumper", "BOTTOM BUMPER", "coil", "used", "26-1200 / 090-5044-00T", "YEL-VIO", "J10-P4/5", 50, "BLU-ORG", "J9-P4", 1),
	12: ("Flash: Left Ramp (High)", "FLASH: LEFT RAMP (HIGH)", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "BLU-YEL", "J9-P5", 1),
	13: ("Flash: Right Ramp (High)", "FLASH: RIGHT RAMP (HIGH)", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "BLU-GRN", "J9-P6", 1),
	14: ("Time Machine Magnet", "TIME MACHINE MAGNET", "magnet", "used", "20-1/2-480 / 090-5064-02", "VIO-YEL", "J10-P3", 50, "BLU-BLK", "J9-P7", 1),
	15: ("Left Flipper", "LEFT FLIPPER (50v RED/YEL)", "coil", "used", "23-900 / 090-5020-30T", "RED-YEL / GRY-YEL", "J10-P1/2", 50, "ORG-GRY", "J9-P8", 1),
	16: ("Right Flipper", "RIGHT FLIPPER (50v RED/YEL)", "coil", "used", "23-1100 / 090-5030-00T", "RED-YEL / BLU-YEL", "J10-P1/2", 50, "ORG-VIO", "J9-P9", 1),
	17: ("Left Slingshot", "LEFT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BRN", "J7-P1", 20, "VIO-BRN", "J7-P2", 1),
	18: ("Right Slingshot", "RIGHT SLINGSHOT", "coil", "used", "23-800 / 090-5001-00T", "BRN", "J7-P1", 20, "VIO-RED", "J7-P3", 1),
	19: ("Dr. Evil Motor Relay Board", "DR. EVIL MOTOR RELAY BOARD", "motor", "used", "Relay Bd. 520-5010-00 / Motor 041-5030-00", "BRN", "J7-P1", 20, "VIO-ORG", "J7-P4", 1),
	20: ("Time Machine Motor Relay Board", "TIME MACHINE MTR RELAY BD", "motor", "used", "Relay Bd. 520-5010-00 / Motor 041-5079-00", "BRN", "J7-P1", 20, "VIO-YEL", "J7-P6", 1),
	21: ("Laser Beam Motor Relay Board", "LASER BEAM MTR RELAY BD", "motor", "used", "Relay Bd. 520-5010-00 / Motor 041-5081-00", "BRN", "J7-P1", 20, "VIO-GRN", "J7-P7", 1),
	22: ("Laser Beam Diverter", "LASER BEAM DIVERTER", "coil", "used", "29-1000 / 090-5059-00", "BRN", "J7-P1", 20, "VIO-BLU", "J7-P8", 1),
	23: ("Orbit Diverter", "ORBIT DIVERTER", "coil", "used", "32-1800 / 090-5031-00", "BRN", "J7-P1", 20, "VIO-BLK", "J7-P9", 1),
	24: ("Optional Coin Meter", "OPTIONAL COIN METER", "coil", "optional", "Meter 5v / 091-5000-00", "RED", "J16-P7", 5, "VIO-GRY", "J7-P10", 1),
	25: ("Flash: Left Orbit", "FLASH: LEFT ORBIT", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-BRN", "J6-P1", 1),
	26: ("Flash: Toilet", "FLASH: TOILET", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-RED", "J6-P2", 1),
	27: ("Flash: Left Ramp", "FLASH: LEFT RAMP", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-ORG", "J6-P3", 1),
	28: ("Flash: Center Ramp", "FLASH: CENTER RAMP", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-YEL", "J6-P4", 1),
	29: ("Flash: Right Ramp", "FLASH: RIGHT RAMP", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-GRN", "J6-P5", 1),
	30: ("Flash: Right Orbit", "FLASH: RIGHT ORBIT", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-BLU", "J6-P6", 1),
	31: ("Flash: Pops X2", "FLASH: POPS X2", "flasher", "used", "#89 Bulb / 165-5000-89", "ORG", "J6-P10", 20, "BLK-VIO", "J6-P7", 2),
	32: ("Flash: Left Ramp (Low)", "FLASH: LEFT RAMP (LOW)", "flasher", "used", "#906 Bulb / 165-5004-00", "ORG", "J6-P10", 20, "BLK-GRY", "J6-P8", 1),
}
PUBLIC_SOL_BINDING = {15: 48, 16: 46}


def q_output_id(q: int) -> str:
	return f"device.q{q}-{slug(Q_OUTPUTS[q][0])}"


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for q, (label, printed, kind, availability, part, pwr_wire, pwr_conn, voltage, ctrl_wire, ctrl_conn, qty) in sorted(Q_OUTPUTS.items()):
		pub = PUBLIC_SOL_BINDING.get(q, q)
		identifier = q_output_id(q)
		aliases = [
			{"namespace": "pinmame.solenoid", "value": str(pub)},
			{"namespace": "manual.coil", "value": f"#{q}"},
			{"namespace": "manual.label", "value": printed},
		]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
		notes = f"Manual PDF pp. 34-35: #{q} {printed} (Q{q}, {part}). Confirmed in austin-single-coil-test."
		if q == 5:
			notes += " Spatial omitted: manual specifies 1 #89 bulb behind Time Machine, whereas retained 1.01 table drives two flanking lights F105/F105a."
		elif q == 24:
			notes += " Table defect in retained 1.01 script: SolCallBack(24) plays fx_knocker, whereas manual pp. 34, 35, 112 prove Q24 is Optional Coin Meter. Note: in austin-gameplay (coins on 5, Start 54) and austin-single-coil-test step 24, austin 3.02 pulses public 17, 18, 19, 20, 21, and 24 together."
		elif q == 27:
			notes += " Spatial omitted: retained 1.01 table places FlasherLight27/F127a on the right side (776.1, 734.1), whereas manual p. 33 places #27 on upper-left."
		elif q == 31:
			notes += " Spatial omitted: manual pp. 33 and 35 specify 2x #89 bulbs in the pop bumpers, whereas retained 1.01 table models only 1 light FlasherLight31."
		if q in (15, 16):
			notes += f" Whitestar PinMAME removes Q{q} from public {q} and publishes it via lower-flipper callback {pub} (power bit {pub - 1})."
			refs += (VPM_LIBRARY_SOURCE,)

		spatial = not_applicable("cabinet_or_service", MANUAL_SOURCE) if q == 24 else located("solenoid", pub, identifier, "emitter" if kind == "flasher" else "effect")
		if spatial and spatial["status"] == "observed":
			refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			notes += _placement_note("solenoid", pub)
		physical: dict[str, Any] = {"part_number": part, "quantity": qty, "notes": notes}
		wiring = {
			"board": "Whitestar I/O Power Driver board 520-5137-01",
			"driver_transistor": f"Q{q}",
			"control_wire": ctrl_wire,
			"control_connection": ctrl_conn,
			"power_wire": pwr_wire,
			"power_connection": pwr_conn,
			"nominal_voltage_v": voltage,
			"voltage_type": "dc",
		}
		items.append(_device(identifier, label, kind, SOLENOID_GROUP, pub, availability, refs, aliases=aliases, physical=physical, wiring=wiring, spatial=spatial))

	# Synthetic fast-flip / game-on at 15 and unused companion at 16
	items.append(_device(
		"device.sol15-fast-flip-game-on", "Fast-Flip / Game-On State", "virtual", SOLENOID_GROUP, 15, "used",
		(CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE, VPM_LIBRARY_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "15"}],
		physical={"notes": "PinMAME synthetic fast-flip/game-on state (se.c:366 stores fastflipaddr = 0x0 + 1 for CPU RAM offset 0x0000); observed rising on Start in austin-gameplay."},
		spatial=not_applicable("virtual", CORE_SOURCE),
	))
	items.append(_device(
		"device.sol16-unused-companion", "Unused Flipper-Slot Companion 16", "virtual", SOLENOID_GROUP, 16, "unused",
		(CORE_SOURCE, CONTROLLER_SOURCE),
		aliases=[{"namespace": "pinmame.solenoid", "value": "16"}],
		physical={"notes": "Unused companion slot after PinMAME relocates Q15/Q16 to lower-flipper pairs 47/48 and 45/46."},
		spatial=not_applicable("unused", CORE_SOURCE),
	))

	# UK-only Solenoid Expander 520-5192-00 on J3 (U206 bits 3-5 -> public 33-35; se.c:845 high = coil on)
	aux_defs = [
		(33, "device.aux3-uk-right-up-down-post", "UK Right Up/Down Post (Aux 3 / Left per p. 149)", "AUX 3: RIGHT UP/DOWN POST", "Q3", "J3-P9", "26-1200 / 090-5044-00T", "conflicted", "U206 D3 (BSTB) -> se.c:848 bit 0 -> public 33 (high = coil on; idles high on non-UK machines). Conflicted (conflict.uk-aux-posts-33-35-pinout): manual pp. 34-35 wire J3-P9 to Q3/AUX 3 (Right), whereas the 520-5192-00 schematic on p. 149 wires CN1-1 (J3-P9) to Q1/AUX 1 (Left)."),
		(34, "device.aux2-uk-center-up-down-post", "UK Center Up/Down Post (Aux 2)", "AUX 2: CENTER UP/DOWN POST", "Q2", "J3-P10", "23-1100 / 090-5030-00T", "validated", "U206 D4 (CSTB) -> se.c:848 bit 1 -> public 34 (high = coil on; idles high on non-UK machines). Both manual pp. 34-35 and p. 149 agree J3-P10 -> CN1-2 -> Q2 -> CN2-4 RED -> AUX 2 Center Up/Down Post (500-6293-00)."),
		(35, "device.aux1-uk-left-up-down-post", "UK Left Up/Down Post (Aux 1 / Right per p. 149)", "AUX 1: LEFT UP/DOWN POST", "Q1", "J3-P11", "26-1200 / 090-5044-00T", "conflicted", "U206 D5 (DSTB) -> se.c:848 bit 2 -> public 35 (high = coil on; idles high on non-UK machines). Conflicted (conflict.uk-aux-posts-33-35-pinout): manual pp. 34-35 wire J3-P11 to Q1/AUX 1 (Left), whereas the 520-5192-00 schematic on p. 149 wires CN1-4 (J3-P11) to Q3/AUX 3 (Right)."),
	]
	for pub, ident, label, printed, q_tr, conn, part, st, notes in aux_defs:
		items.append(_device(
			ident, label, "coil", SOLENOID_GROUP, pub, "optional", (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
			status=st,
			aliases=[{"namespace": "pinmame.solenoid", "value": str(pub)}, {"namespace": "manual.label", "value": printed}],
			physical={"part_number": part, "quantity": 1, "notes": notes},
			wiring={"board": "UK Solenoid Expander PC Board 520-5192-00 (on I/O Board J3)", "driver_transistor": q_tr, "control_connection": conn, "power_wire": "BRN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc"},
		))

	# Unused / reserved / synthetic power-phase slots
	for pub, ident, label, notes in [
		(36, "device.sol36-unused-aux-slot", "Unused Auxiliary Slot 36", "SE_BOARDID_520_5192_00_J3 publishes only 3 outputs (33-35); 36 is unused."),
		*[(n, f"device.sol{n}-reserved-hole", f"Reserved Solenoid Hole {n}", "Reserved Whitestar compatibility hole (37-44).") for n in range(37, 45)],
		(45, "device.sol45-right-flipper-power-phase", "Right Flipper Power-Phase Mirror (Q16)", "PinMAME power-phase mirror of Q16 (canonical callback is 46); observed with 46 in austin-gameplay and austin-single-coil-test."),
		(47, "device.sol47-left-flipper-power-phase", "Left Flipper Power-Phase Mirror (Q15)", "PinMAME power-phase mirror of Q15 (canonical callback is 48); observed with 48 in austin-gameplay and austin-single-coil-test."),
		(49, "device.sol49-simulation-shooter-slot", "Unused Simulation Shooter Slot 49", "Reserved PinMAME simulation shooter slot; unused on austin."),
		(50, "device.sol50-reserved-slot", "Reserved Solenoid Slot 50", "Reserved PinMAME Whitestar solenoid slot; unused."),
	]:
		avail = "used" if pub in (45, 47) else "unused"
		reason = "virtual" if pub in (45, 47) else "unused"
		refs = (CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE) if pub in (45, 47) else (CORE_SOURCE, CONTROLLER_SOURCE)
		items.append(_device(
			ident, label, "virtual", SOLENOID_GROUP, pub, avail, refs,
			aliases=[{"namespace": "pinmame.solenoid", "value": str(pub)}],
			physical={"notes": notes},
			spatial=not_applicable(reason, CORE_SOURCE),
		))

	items.sort(key=lambda d: d["binding"]["device"])
	return items


# --- Lamp Matrix 1-80 ----------------------------------------------------------------------------------
LAMP_COLS = {
	1: ("U17", "YEL-BRN", "J13-P9"), 2: ("U16", "YEL-RED", "J13-P8"),
	3: ("U15", "YEL-ORG", "J13-P7"), 4: ("U14", "YEL-BLK", "J13-P6"),
	5: ("U13", "YEL-GRN", "J13-P5"), 6: ("U12", "YEL-BLU", "J13-P4"),
	7: ("U11", "YEL-VIO", "J13-P3"), 8: ("U10", "YEL-GRY", "J13-P1"),
}
LAMP_ROWS = {
	1: ("Q33", "RED-BRN", "J12-P1"), 2: ("Q34", "RED-BLK", "J12-P2"),
	3: ("Q35", "RED-ORG", "J12-P3"), 4: ("Q36", "RED-YEL", "J12-P4"),
	5: ("Q37", "RED-GRN", "J12-P5"), 6: ("Q38", "RED-BLU", "J12-P6"),
	7: ("Q39", "RED-VIO", "J12-P8"), 8: ("Q40", "RED-GRY", "J12-P9"),
	9: ("Q41", "RED-WHT", "J12-P10"), 10: ("Q42", "RED", "J12-P11"),
}

LAMPS: dict[int, tuple[str, str, str, int]] = {
	1: ("Mini Me 1 (Bottom)", "MINI ME 1 (BOTTOM)", "#555", 1),
	2: ("Mini Me 2", "MINI ME 2", "#555", 1),
	3: ("Mini Me 3", "MINI ME 3", "#555", 1),
	4: ("Mini Me 4 (Top)", "MINI ME 4 (TOP)", "#555", 1),
	5: ("Ivana", "IVANA", "#555", 1),
	6: ("Alotta", "ALOTTA", "#555", 1),
	7: ("Special", "SPECIAL", "#555", 1),
	8: ("Mystery", "MYSTERY", "#44", 1),
	9: ("(M)OJO", "(M)OJO", "#44", 1),
	10: ("M(O)JO", "M(O)JO", "#44", 1),
	11: ("MO(J)O", "MO(J)O", "#44", 1),
	12: ("MOJ(O)", "MOJ(O)", "#44", 1),
	13: ("Left Bumper", "LEFT BUMPER", "#555", 1),
	14: ("Right Bumper", "RIGHT BUMPER", "#555", 1),
	15: ("Bottom Bumper", "BOTTOM BUMPER", "#555", 1),
	16: ("Shoot Again Baby", "SHOOT AGAIN BABY", "#555", 1),
	17: ("Bonus 1", "BONUS 1", "#44", 1),
	18: ("Bonus 2", "BONUS 2", "#44", 1),
	19: ("Bonus 3", "BONUS 3", "#44", 1),
	20: ("Bonus 4", "BONUS 4", "#44", 1),
	21: ("Bonus 5", "BONUS 5", "#555", 1),
	22: ("Bonus 10", "BONUS 10", "#555", 1),
	23: ("Bonus 25", "BONUS 25", "#555", 1),
	24: ("Bonus 50", "BONUS 50", "#555", 1),
	25: ("Bonus 75", "BONUS 75", "#44", 1),
	26: ("Bonus 100", "BONUS 100", "#555", 1),
	27: ("Bonus 200", "BONUS 200", "#555", 1),
	28: ("Bonus 300", "BONUS 300", "#555", 1),
	29: ("Bonus 400", "BONUS 400", "#555", 1),
	30: ("Bonus 500", "BONUS 500", "#555", 1),
	31: ("Bonus 1000", "BONUS 1000", "#555", 1),
	32: ("Bonus Held", "BONUS HELD", "#555", 1),
	33: ("(A)P", "(A)P", "#44", 1),
	34: ("A(P)", "A(P)", "#44", 1),
	35: ("Evil Henchmen", "EVIL HENCHMEN", "#555", 1),
	36: ("Sub Drill", "SUB DRILL", "#555", 1),
	37: ("Time Machine", "TIME MACHINE", "#555", 1),
	38: ("Laser Beam", "LASER BEAM", "#555", 1),
	39: ("Fat Bastard", "FAT BASTARD", "#555", 1),
	40: ("Mini Me", "MINI ME", "#555", 1),
	41: ("Toilet 1 (Bottom)", "TOILET 1 (BOTTOM)", "#555", 1),
	42: ("Toilet 2", "TOILET 2", "#555", 1),
	43: ("Toilet 3", "TOILET 3", "#555", 1),
	44: ("Toilet 4 (Top)", "TOILET 4 (TOP)", "#555", 1),
	45: ("(S)HAG", "(S)HAG", "#555", 1),
	46: ("S(H)AG", "S(H)AG", "#555", 1),
	47: ("SH(A)G", "SH(A)G", "#555", 1),
	48: ("SHA(G)", "SHA(G)", "#555", 1),
	49: ("Laser Beam 1 (Bottom)", "LASER BEAM 1 (BOTTOM)", "#555", 1),
	50: ("Laser Beam 2", "LASER BEAM 2", "#555", 1),
	51: ("Laser Beam 3", "LASER BEAM 3", "#555", 1),
	52: ("Laser Beam 4 (Top)", "LASER BEAM 4 (TOP)", "#44", 1),
	53: ("Fire Button", "FIRE BUTTON", "#555", 1),
	54: ("Dr. Evil Spotlight X2", "DR. EVIL SPOTLIGHT X2", "#555", 2),
	57: ("Time Machine 1 (Bottom)", "TIME MACHINE 1 (BOTTOM)", "#555", 1),
	58: ("Time Machine 2", "TIME MACHINE 2", "#555", 1),
	59: ("Time Machine 3", "TIME MACHINE 3", "#555", 1),
	60: ("Time Machine 4 (Top)", "TIME MACHINE 4 (TOP)", "#555", 1),
	61: ("Moon Base", "MOON BASE", "#555", 1),
	62: ("Virtucon", "VIRTUCON", "#555", 1),
	63: ("Mojo", "MOJO", "#555", 1),
	64: ("Extra Ball", "EXTRA BALL", "#44", 1),
	65: ("Sub Drill 1 (Bottom)", "SUB DRILL 1 (BOTTOM)", "#555", 1),
	66: ("Sub Drill 2", "SUB DRILL 2", "#555", 1),
	67: ("Sub Drill 3", "SUB DRILL 3", "#555", 1),
	68: ("Sub Drill 4 (Top)", "SUB DRILL 4 (TOP)", "#555", 1),
	73: ("Evil Henchmen 1 (Bottom)", "EVIL HENCHMEN 1 (BOT)", "#555", 1),
	74: ("Evil Henchmen 2", "EVIL HENCHMEN 2", "#555", 1),
	75: ("Evil Henchmen 3", "EVIL HENCHMEN 3", "#555", 1),
	76: ("Evil Henchmen 4 (Top)", "EVIL HENCHMEN 4 (TOP)", "#555", 1),
}


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for n in range(1, 81):
		row = (n - 1) // 8 + 1
		col = (n - 1) % 8 + 1
		u_comp, d_wire, d_conn = LAMP_COLS[col]
		q_comp, r_wire, r_conn = LAMP_ROWS[row]
		wiring = {
			"board": "Whitestar I/O Power Driver board 520-5137-01 lamp matrix",
			"drive_wire": d_wire,
			"drive_connection": d_conn,
			"return_wire": r_wire,
			"return_connection": r_conn,
			"return_component": f"column drive {u_comp}; row return {q_comp}",
		}
		if n not in LAMPS:
			items.append(_device(
				f"lamp.{n}-not-used", f"Not Used Lamp {n}", "lamp", LAMP_GROUP, n, "unused",
				(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
				aliases=[{"namespace": "pinmame.lamp", "value": str(n)}],
				physical={"notes": "Printed NOT USED on Lamp Matrix Grid (PDF p. 36) and Playfield Lamp Wiring Diagram (PDF p. 108)."},
				wiring=wiring, spatial=not_applicable("unused", MANUAL_SOURCE),
			))
			continue

		label, printed, bulb, qty = LAMPS[n]
		ident = f"lamp.{n}-{slug(label)}"
		aliases = [{"namespace": "pinmame.lamp", "value": str(n)}, {"namespace": "manual.label", "value": printed}]
		refs: tuple[str, ...] = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE) if n in (53, 54) else (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_SOURCE)
		notes = f"Manual PDF pp. 36-37: Lamp #{n} {printed} ({bulb} bulb, qty {qty})."
		if n == 53:
			notes += " Mounted in the cabinet front top molding (off-playfield, below apron on PDF p. 37)."
			spatial = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		elif n == 54:
			notes += " Spatial omitted: manual p. 37 draws 2x #555 bulbs flanking Dr. Evil, whereas retained 1.01 table places a single Light54 in the pop bumpers."
			spatial = None
		else:
			spatial = located("lamp", n, ident, "emitter")
			if spatial:
				refs += (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
				notes += _placement_note("lamp", n)
		part_no = "165-5002-00" if bulb == "#555" else "165-5000-44"
		items.append(_device(
			ident, label, "lamp", LAMP_GROUP, n, "used", refs,
			aliases=aliases,
			physical={"part_number": part_no, "quantity": qty, "notes": notes},
			wiring=wiring, spatial=spatial,
		))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	notes = (
		"Single G.I. relay on I/O Power Driver board 520-5137-01 (U206 D0 -> Q200 -> FRL264D024/02CK) switches 5.7v AC "
		"across four 5A fused circuits (PDF p. 107 / printed p. 93): Circuit 1 (B, F24, BRN-WHT/WHT-BRN, 10x #44 in "
		"Cabinet Light Board), Circuit 2 (Y, F25, YEL/WHT-YEL, 14x #44 Upper Left Playfield), Circuit 3 (G, F26, "
		"GRN/WHT-GRN, 10x #44 Bottom Playfield + 2x #555 Coin Door), Circuit 4 (V, F27, VIO/WHT-VIO, 12x #44 Upper & "
		"Mid Right Playfield + 1x #555 Above Playfield Spotlight on Right Ramp). Total 49 bulbs (37 playfield, 10 "
		"backbox light board, 2 coin door). PinMAME publishes aggregate GI channel 0 (observed active in austin-gameplay "
		"and austin-stacking-opto). Spatial omitted because retained 1.01 table models only 27 playfield GILights "
		"against 37 physical playfield bulbs."
	)
	return [_device(
		"gi.relay", "General Illumination Relay", "gi", GI_GROUP, 0, "used",
		(MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE, VPX_SCRIPT_SOURCE, RUNTIME_SOURCE),
		aliases=[{"namespace": "pinmame.gi", "value": "0"}],
		physical={"location": "playfield, backbox light board and coin door", "quantity": 49, "notes": notes},
		wiring={"board": "Whitestar I/O Power Driver board 520-5137-01 G.I. relay", "power_wire": "YEL / YEL-WHT 5.7v AC through F24-F27", "power_connection": "J14/J15", "nominal_voltage_v": 5.7, "voltage_type": "ac"},
	)]


def displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd",
		"label": "Dot Matrix Display",
		"kind": "dmd",
		"controller_index": 0,
		"width": 128,
		"height": 32,
		"physical_location": "cabinet_or_service",
		"provenance": provenance("validated", CORE_SOURCE, MANUAL_SOURCE, RUNTIME_SOURCE),
		"spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
	}]


def _mechanism(suffix: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, refs: tuple[str, ...], assembly: str | None = None) -> dict[str, Any]:
	rec: dict[str, Any] = {"id": f"mechanism.{suffix}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior}
	if assembly:
		rec["assembly_part_number"] = assembly
	rec["provenance"] = provenance("validated", *refs)
	return rec


def mechanisms() -> list[dict[str, Any]]:
	s = switch_id
	q = q_output_id
	run = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE, RUNTIME_SOURCE)
	return [
		_mechanism("trough-and-shooter", "4-ball trough and auto launch", "kicker", [q(1), q(2)], [s(11), s(12), s(13), s(14), s(15), s(16)],
			"Four-ball trough with three mechanical switches (11-13), VUK opto (14), and stacking opto (15). Start fires Trough Up-Kicker Q1 to serve a ball onto Shooter Lane switch 16; in austin-stacking-opto raising 15 to 1 fired Q1 six times, followed by Auto Launch Q2 after 15 dropped back to 0 (and both Q1 and Q2 on the second raise).",
			run),
		_mechanism("dr-evil-target", "Dr. Evil pop-up bash target", "motorized", [q(19)], [s(22), s(23), s(24)],
			"Relay board Q19 switches 24v AC 6RPM CCW motor 041-5030-00 (motor sub-assembly 515-5900-00) and cam 515-7160-00 to raise and lower the Dr. Evil figurine target (515-7167-00). Rests down with Sw. 23 closed; energizing Q19 lifts Dr. Evil until Sw. 22 closes, exposing bash target Sw. 24.",
			run),
		_mechanism("time-machine", "Time Machine spinning disc and magnet", "motorized", [q(20), q(14)], [s(35), s(18)],
			"Relay board Q20 switches 24v AC 20RPM CCW motor 041-5079-00 (515-7141-00) to belt-drive spinning disc 515-7142-00; Q14 energizes 50v DC magnet 090-5064-02. Center Ramp Enter Opto 35 triggers Q5, Q14, and Q20 (verified in austin-gameplay) to grab and throw the ball back or let it pass over Sw. 18.",
			run, assembly="515-7141-00"),
		_mechanism("laser-beam-cannon", "Laser Beam swiveling cannon and diverter", "motorized", [q(21), q(4), q(22)], [s(43), s(44), s(45), s(53)],
			"Laser Beam Diverter Q22 diverts left-ramp balls into the cannon trough (Sw. 45 Loaded). Relay board Q21 switches 24v AC 10RPM motor 041-5081-00 (515-7171-00) to sweep turret 535-8858-00 from Home (Sw. 43, closed at rest) into the firing arc (Sw. 44 Enable); Fire Button Sw. 53 or timeout pulses Q4 (24-940) to fire the ball.",
			run, assembly="500-6483-00"),
		_mechanism("toilet-saucer", "Toilet saucer and Fat Bastard", "kicker", [q(8)], [s(21)],
			"Ball entering the toilet bowl under Fat Bastard (beside Toilet Ramp 500-6503-00) closes Sw. 21; in austin-gameplay closing Sw. 21 flashed Q32 (Flash: Left Ramp Low) and Toilet Post Q8 (27-1500, 20v DC) fired ~1 s after Sw. 21 was released.",
			run),
		_mechanism("scoop-and-dancing-austin", "Scoop kicker and Dancing Austin", "kicker", [q(3), q(7)], [s(46), s(52)],
			"Scoop kicker Q3 (23-800) ejects balls sensed by Sw. 46; Dancing Austin coil Q7 (26-1200) shakes the Austin figurine above the Scoop with hit switch Sw. 52.",
			(MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)),
		_mechanism("spini-me-spinner", "Spini-Me opto spinner", "other", [], [s(34)],
			"Mini-Me figurine mounted on a spinner shaft driving slotted Pulse-Stretcher OPTO PCB 520-5212-00 (Sw. 34, normally open matrix contact pulsing closed on each vane pass).",
			run, assembly="515-7212-00"),
		_mechanism("orbit-diverter", "Upper orbit diverter", "diverter", [q(23)], [],
			"20v DC coil Q23 (32-1800) diverts upper-orbit shots into top lanes Sw. 47/48 and pop bumpers.",
			run),
		_mechanism("lower-flippers", "Lower flippers", "other", [q(15), q(16)], [s(84), s(83), s(82), s(81)],
			"Left (23-900, Q15 -> public 47/48) and right (23-1100, Q16 -> public 45/46) 50v DC flippers with normally closed EOS switches (83/81, synthesized by PinMAME FLIP_SOL(FLIP_L)).",
			run + (VPM_LIBRARY_SOURCE,)),
		_mechanism("bumpers-and-slingshots", "Pop bumpers and slingshots", "other", [q(9), q(10), q(11), q(17), q(18)], [s(49), s(50), s(51), s(59), s(62)],
			"Three pop bumpers (Left Q9/49, Right Q10/50, Bottom Q11/51) and two slingshots (Left Q17/59, Right Q18/62); each switch fired its corresponding coil in austin-gameplay.",
			run),
		_mechanism("uk-post-save", "UK-only Post Save up/down posts", "other",
			["device.aux1-uk-left-up-down-post", "device.aux2-uk-center-up-down-post", "device.aux3-uk-right-up-down-post"],
			[s(1), s(8)],
			"Optional UK-only Solenoid Expander Board 520-5192-00 on I/O Board J3 driving Left/Right Outlane Ball Deflectors (500-5788-02, Aux 1 public 35 / Aux 3 public 33) and Center Up/Down Post (500-6293-00, Aux 2 public 34) from UK cabinet buttons Sw. 1 and Sw. 8.",
			(MANUAL_SOURCE, CORE_SOURCE)),
	]


def _driver_note(driver_id: str) -> str:
	base = (
		"segames.c builds every Austin Powers driver from init_austin (INITGAME(austin, GEN_WS, se_dmd128x32, "
		"SE_BOARDID_520_5192_00_J3)), so controller routing, lamp columns, display, and UK auxiliary board are identical; "
	)
	if driver_id == "austin":
		return base + "CPU 3.02 (apcpu.302) with English display 3.00; parent driver loaded by the retained VPX 1.01 table and all three harness runs."
	if driver_id in ("austinf", "austing", "austini"):
		lang = {"austinf": "French", "austing": "German", "austini": "Italian"}[driver_id]
		return base + f"CPU 3.02 with {lang} display 3.00: language revision on identical physical hardware."
	if driver_id == "aust301":
		return base + "CPU 3.01 with English display 3.00: firmware revision on identical hardware."
	if driver_id == "aust300":
		return base + "CPU 3.00 with English display 3.00: first release incorporating Service Bulletin #128 (Adj. 60 Washington D.C. Enabled, default OFF) on identical hardware."
	return base + "CPU 2.01 with English display 2.00: pre-Bulletin #128 production firmware on identical hardware."


def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {d["id"]: d for d in catalog["drivers"] if d["id"] in DRIVER_IDS}
	if set(by_id) != set(DRIVER_IDS):
		raise RuntimeError(f"Austin Powers driver family differs from catalog: {sorted(set(DRIVER_IDS) ^ set(by_id))}")
	out = []
	for did in sorted(DRIVER_IDS):
		src = by_id[did]
		rec = {k: src[k] for k in ("id", "description", "year", "manufacturer", "flags")}
		if src.get("clone_of"):
			rec["clone_of"] = src["clone_of"]
		rec["physical_compatibility"] = "identical"
		rec["variant_notes"] = _driver_note(did)
		out.append(rec)
	return out


IMAGE_DERIVATIONS = {
	"switch-locations": f"{MANUAL_NAME} page 31, crop box 0.1,0.04,0.52,0.73, scanned page rendered at its native resolution (embedded image xref 5280, 1036px across 3.45in), rendered at 300 dpi, grayscale, 1072x2278 WebP quality 80",
	"coil-flash-locations": f"{MANUAL_NAME} page 33, crop box 0.1,0.04,0.93,0.7, scanned page rendered at its native resolution (tiled scan at consistent native resolution: embedded image xref 1457, 1036px across 3.45in; embedded image xref 5280, 1036px across 3.45in), rendered at 300 dpi, grayscale, 2118x2179 WebP quality 80",
	"lamp-locations": f"{MANUAL_NAME} page 37, crop box 0.42,0.02,0.94,0.92, scanned page rendered at its native resolution (embedded image xref 1650, 711px across 4.74in), rendered at 150 dpi, grayscale, 664x1486 WebP quality 80",
	"gi-wiring": f"{MANUAL_NAME} page 107, crop box 0.09,0.08,0.95,0.92, born-digital page rendered for legibility (smallest type in region 5.0pt, targeting 11px glyphs), rendered at 158 dpi, colour, 1159x1465 WebP quality 80",
	"flipper-circuit": f"{MANUAL_NAME} page 110, crop box 0.05,0.05,0.72,0.88, born-digital page rendered for legibility (smallest type in region 5.7pt, targeting 11px glyphs), rendered at 139 dpi, grayscale, 795x1274 WebP quality 80",
	"cabinet-wiring": f"{MANUAL_NAME} page 149, crop box 0.04,0.03,0.92,0.52, born-digital page rendered for legibility (smallest type in region 8.0pt, targeting 11px glyphs), rendered at 99 dpi, grayscale, 742x535 WebP quality 80",
}


def _excerpt(name: str, locator: str, *, credit: str = EXCERPT_CREDIT) -> dict[str, Any]:
	md_path = EXCERPT_ROOT / f"{name}.md"
	rec: dict[str, Any] = {
		"id": f"excerpt.austin-powers.{name}",
		"locator": locator,
		"path": f"evidence/excerpts/{MACHINE_ID}/{name}.md",
		"sha256": _file_sha256(md_path),
	}
	if name in IMAGE_DERIVATIONS:
		webp_path = EXCERPT_ROOT / f"{name}.webp"
		rec["image"] = f"evidence/excerpts/{MACHINE_ID}/{name}.webp"
		rec["image_sha256"] = _file_sha256(webp_path)
		rec["image_derivation"] = IMAGE_DERIVATIONS[name]
	rec["method"] = "manual"
	rec["transcribed_by"] = credit
	rec["reviewed"] = True
	return rec


def source_records() -> list[dict[str, Any]]:
	harness = load_json(ROOT / RUNTIME_EVIDENCE_PATH)
	return [
		{
			"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the austin clone tree (" + ", ".join(DRIVER_IDS) + ").",
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/segames.c lines 728-791 INITGAME(austin, GEN_WS, se_dmd128x32, SE_BOARDID_520_5192_00_J3) and all 7 Austin Powers ROM sets; "
				"src/wpc/se.c lines 366-367 (fastflipaddr 0x01 -> public 15), 448-452 (PWM bulb typing on 5-6, 12-13, 25-32), 845-851 (SE_BOARDID_520_5192_00_J3 "
				"U206 bits 3-5 -> public solenoids 33-35), switch_r (~core_getSwCol), dedswitch_r, dip_r, GI relay gi[0]."
			),
			"license": "NOASSERTION", "attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/whitestar.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "controllers/pinmame/whitestar.json"),
			"locator": "Whitestar public switch (-3..0, 1-64, 81-88), DIP 1-8, solenoid 1-50, lamp 1-80, and GI 0 address rules.",
			"license": "MIT", "attribution": "PinMAME game definitions contributors",
		},
		{
			"id": IDENTITY_IPDB_SOURCE, "kind": "human_review", "uri": IPDB_URL, "sha256": IPDB_CAPTURE_SHA256,
			"acquired_at": "2026-12-23T07:34:07Z",
			"locator": "IPDB machine 4504 'Austin Powers' (Stern Pinball, June 2001, Model #74, Whitestar); retained at external:pinmame-manuals/by-machine/stern.austin-powers.2001/ipdb-4504/ipdb-4504.html.",
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
		},
		{
			"id": IDENTITY_OPDB_SOURCE, "kind": "human_review", "uri": "internal:families/opdb/g43bw.json", "revision": "repository",
			"sha256": _file_sha256(ROOT / "families/opdb/g43bw.json"),
			"locator": "Committed OPDB family G43BW mapping stern.austin-powers.2001 to OPDB G43BW-M3dKV (IPDB 4504).",
			"license": "NOASSERTION", "attribution": "Open Pinball Database contributors",
		},
		{
			"id": MANUAL_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/{MANUAL_NAME}", "original_filename": MANUAL_NAME,
			"sha256": MANUAL_SHA256, "acquired_at": "2026-12-23T07:34:21Z",
			"locator": "Stern Austin Powers Pinball Game Service Manual with Paginated Schematics (SPI PN 780-5074-00, 169 pages, IPDB #4504).",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Stern Pinball, Inc.",
			"excerpts": [
				_excerpt("switch-matrix", "PDF pages 30-31 (printed pp. 16-17) and PDF page 108 (printed p. 94)", credit=TEXT_CREDIT),
				_excerpt("switch-locations", "PDF page 31 (printed p. 17) playfield switch location drawing"),
				_excerpt("coil-table", "PDF pages 34-35 (printed pp. 20-21) Coils Detailed Chart Table & I/O Power Driver Wiring", credit=TEXT_CREDIT),
				_excerpt("coil-flash-locations", "PDF page 33 (printed p. 19) Coil & Flash Lamp Locations drawing"),
				_excerpt("lamp-matrix", "PDF page 36 (printed p. 22) and PDF page 108 (printed p. 94)", credit=TEXT_CREDIT),
				_excerpt("lamp-locations", "PDF page 37 (printed p. 23) Lamp Matrix Grid Locations drawing"),
				_excerpt("gi-wiring", "PDF page 107 (printed p. 93) General Illumination Circuit Detailed Wiring Diagram"),
				_excerpt("flipper-circuit", "PDF page 110 (printed p. 96) 2-Flipper Circuit Wiring Diagram"),
				_excerpt("cabinet-wiring", "PDF pages 52, 112, 131-132, 149 (Cabinet Wiring, SW300 DIPs, U206/J3, Solenoid Expander 520-5192-00)", credit=TEXT_CREDIT),
				_excerpt("mechanism-assemblies", "PDF pages 40, 90-91, 93-97, 102, 147-148 (Mechanism assemblies, opto PCBs, and Austin Specific diagnostics)", credit=TEXT_CREDIT),
			],
		},
		{
			"id": BULLETINS_SOURCE, "kind": "manual", "uri": f"external:{MANUALS_DIRECTORY}/Stern_2001_Austin_Powers_Service_Bulletin_128.pdf",
			"original_filename": "Stern_2001_Austin_Powers_Service_Bulletin_128.pdf",
			"sha256": SB128_SHA256, "acquired_at": "2026-12-23T07:34:36Z",
			"locator": f"Stern Technical Service Bulletins #128 (SHA-256 {SB128_SHA256}, v3.00 Adj. 60 Washington D.C. Enabled) and #133 (SHA-256 {SB133_SHA256}, R106/R110 low-volume hum fix).",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Stern Pinball, Inc.",
			"excerpts": [_excerpt("service-bulletins", "Stern Service Bulletins #128 (Sept 25, 2001) and #133 (Apr 1, 2002)", credit=TEXT_CREDIT)],
		},
		{
			"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "known_working": True,
			"uri": "external:pinmame-vpx-sources/stern/austin-powers-2001/" + quote(TABLE_NAME),
			"original_filename": TABLE_NAME, "sha256": TABLE_SHA256,
			"locator": f"Retained Javier / 32Assassin / Ninuzzu VPX 1.01 table ({TABLE_BOUNDS}); world-space OBJ export SHA-256 {WORLD_OBJ_SHA256}; placement seed tools/seeds/stern/austin-powers-2001-spatial.json.",
			"license": "NOASSERTION", "attribution": "Javier, 32Assassin, DStruct, Francisco666, Rom, ClarkKent, Ninuzzu", "rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "known_working": True,
			"uri": "external:pinmame-vpx-sources/stern/austin-powers-2001/Austin%20Powers%20(Stern%202001)%201.01/script.vbs",
			"original_filename": "script.vbs", "sha256": SCRIPT_SHA256,
			"locator": "Embedded script.vbs extracted from Austin Powers (Stern 2001) 1.01.vpx (cGameName = \"austin\", LoadVPM \"01200000\", \"SEGA.VBS\", 3.10).",
			"license": "NOASSERTION", "attribution": "Javier, 32Assassin, Ninuzzu", "rights": "NOASSERTION",
			"excerpts": [_excerpt("vpx-script-bindings", "Controller bindings and script defects in Austin Powers (Stern 2001) 1.01 script.vbs", credit="curator, quoted from the script file")],
		},
		{
			"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/stern/austin-powers-2001/Austin%20Powers%20(Stern%202001)%201.01/manifest.json",
			"locator": f"Canonical vpxtool extraction manifest: {EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes, manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}. Bounds {TABLE_BOUNDS}.",
			"license": "NOASSERTION", "attribution": "vpxtool extraction",
		},
		{
			"id": VPX_CORPUS_SOURCE, "kind": "vpx_script",
			"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{VPX_CORPUS_REVISION}/" + quote("Austin Powers (Stern 2001)_VPWmod_1.0.4.vbs", safe="/"),
			"revision": VPX_CORPUS_REVISION, "sha256": CORPUS_SCRIPT_SHA256,
			"locator": "Pinned vpxtable_scripts corpus script for Austin Powers VPWmod 1.0.4; corroborates all controller bindings and adds explicit SolCallback(19)/SolCallback(21) handlers.",
			"license": "NOASSERTION", "attribution": "VPW / table authors; vpxtable_scripts contributors",
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/libraries/vpinmame-3.61/sega.vbs",
			"original_filename": "sega.vbs", "sha256": VPM_SEGA_SHA256,
			"locator": f"VPinMAME Whitestar script library sega.vbs beside core.vbs (SHA-256 {VPM_CORE_SHA256}).",
			"license": "NOASSERTION", "attribution": "VPinMAME script authors",
			"excerpts": [_excerpt("vpm-script-library", "sega.vbs and core.vbs Whitestar switch/flipper definitions", credit="curator, quoted from the library file")],
		},
		{
			"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": "external:vpinmame-roms/austin.zip", "revision": "3.02", "sha256": ROM_ARCHIVE_SHA256,
			"locator": "User-authorized read-only archive austin.zip (CPU 3.02 / Display 3.00 English) booted in all three harness runs; ROM bytes remain external.",
			"license": "NOASSERTION", "attribution": "Stern Pinball game code; ROM bytes remain external",
		},
		{
			"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_EVIDENCE_PATH}", "revision": PINMAME_REVISION,
			"sha256": _file_sha256(ROOT / RUNTIME_EVIDENCE_PATH),
			"locator": (
				f"Three hash-pinned LibPinMAME harness runs of austin 3.02 (library SHA-256 {harness['runtime']['emulator']['sha256'][:12]}..., built from {PINMAME_REVISION[:8]}) "
				"from empty NVRAM with built-in mechanisms off: austin-stacking-opto, austin-gameplay, austin-single-coil-test."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		},
	]


def build() -> dict[str, Any]:
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID,
			"name": "Austin Powers",
			"manufacturer": "Stern",
			"year": 2001,
			"kind": "physical_pinball",
			"model_number": "74",
			"ipdb_id": 4504,
			"opdb_id": "G43BW-M3dKV",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement", "unresolved_conflicts"],
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "validated",
				"recreation_knowledge": "validated",
				"spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.whitestar", "inversion_applied_by_emulator": True},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": [],
		"sources": source_records(),
		"knowledge": {"path": "knowledge/stern/austin-powers-2001.md", "status": "complete"},
		"conflicts": [
			{
				"id": "conflict.uk-aux-posts-33-35-pinout",
				"path": "outputs.device.aux3-uk-right-up-down-post",
				"description": (
					"Pinned PinMAME se.c:845-851 maps I/O Board U206 bits 3-5 ((data & 0x38) >> 3, high = coil on) to public solenoids 33 (BSTB / J3-P9), "
					"34 (CSTB / J3-P10), and 35 (DSTB / J3-P11). The official Austin Powers manual contradicts itself on which outlane deflector J3-P9 and J3-P11 "
					"drive: Coils Detailed Chart Table (PDF p. 34) and Backbox I/O Power Driver Wiring (PDF p. 35) wire J3-P9 (BRN-WHT) to Q3 / AUX 3 (Right Up/Down Post) "
					"and J3-P11 (BLU-WHT) to Q1 / AUX 1 (Left Up/Down Post), whereas the Solenoid Expander PC Board 520-5192-00 schematic (PDF p. 149) wires CN1-1 (J3-P9) "
					"to D1/R1/Q1/CN2-5 WHT (AUX 1 Left) and CN1-4 (J3-P11) to D3/R3/Q3/CN2-3 ORG (AUX 3 Right). Both pages agree J3-P10 -> CN1-2 -> Q2 -> AUX 2 Center (public 34). "
					"Resolution path: run austin 3.02 in PinMAME with UK DIP SW300 positions 2, 3, and 4 ON, press UK Left Button (Sw. 1) and UK Right Button (Sw. 8) separately, "
					"and record whether Sw. 1 drives public 33 or 35 (and verify harness pinout on a UK Austin Powers machine)."
				),
				"source_refs": [MANUAL_SOURCE, CORE_SOURCE],
			}
		],
	}
	ids = [d["id"] for d in definition["inputs"] + definition["outputs"]]
	dups = sorted({i for i in ids if ids.count(i) > 1})
	if dups:
		raise RuntimeError(f"Duplicate device IDs: {dups}")
	known = set(ids)
	for m in definition["mechanisms"]:
		unk = [x for x in m["actuators"] + m["sensors"] if x not in known]
		if unk:
			raise RuntimeError(f"Mechanism {m['id']} references unknown devices: {unk}")
	return definition


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
	devices = definition["inputs"] + definition["outputs"]
	statuses: dict[str, list[str]] = {"validated": [], "observed": [], "candidate": []}
	without: list[str] = []
	na_count = 0
	for d in devices:
		sp = d.get("spatial")
		if sp is None:
			if d["availability"] in {"used", "optional"}:
				without.append(d["id"])
			continue
		if sp["status"] == "not_applicable":
			na_count += 1
			continue
		statuses[sp["status"]].append(d["id"])
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH:g}; 0=left, 1=right",
			"y": f"y/{PLAYFIELD_HEIGHT:g}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"table_sha256": TABLE_SHA256,
			"embedded_script_sha256": SCRIPT_SHA256,
			"world_obj_sha256": WORLD_OBJ_SHA256,
			"manual_sha256": MANUAL_SHA256,
			"spatial_seed_sha256": _file_sha256(SPATIAL_SEED_PATH),
		},
		"extraction": {
			"fail_closed": True,
			"file_count": EXTRACTION_FILE_COUNT,
			"total_bytes": EXTRACTION_TOTAL_BYTES,
			"manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"source_ref": VPX_EXTRACTION_SOURCE,
		},
		"placement_status": {k: sorted(v) for k, v in statuses.items()},
		"not_applicable_device_count": na_count,
		"without_placements": sorted(without),
		"projection_classes": {
			"switch": "Direct VPX object centers (triggers, walls, hit targets, bumpers, kickers, spinner). Trough 11-15 projected onto Ballrelease; Dr. Evil limit switches 22-23 onto Sw24P world OBJ center; Laser Beam 43-44 onto PCannon world OBJ center; Dancing Austin 52 onto AustinDancerP world OBJ center; EOS 81/83 onto RightFlipper/LeftFlipper.",
			"solenoid": "Direct VPX kickers, plunger, bumpers, slingshots, flippers, magnet, gate, and modelled #906 flasher domes (Primitive68/10/9/11) and #89 flasher lights (FlasherLight25/26/28/29/30). Mechanisms Q7/Q19/Q20/Q21/Q22 projected onto world-space OBJ bounds centers of AustinDancerP, Sw24P, TimeMachineP, PCannon, and Primitive_RampDiverter.",
			"lamp": "Direct script-bound Light centers for 68 of 69 playfield lamps (pop bumper lamps 13-15 use smaller-radius Bumper*_Flasher_a). Lamp 53 (Fire Button) is cabinet not_applicable; Lamp 54 (Dr. Evil Spotlight X2) is withheld.",
		},
		"unresolved_geometry": [
			"Flasher Q5 (Time Machine, manual qty 1) is withheld because the retained 1.01 table drives two flanking lights F105/F105a.",
			"Flasher Q27 (Left Ramp, manual qty 1) is withheld because the retained 1.01 table places FlasherLight27/F127a on the right side (776.1, 734.1) opposite to manual PDF p. 33.",
			"Flasher Q31 (Pops X2, manual qty 2) is withheld because the retained 1.01 table models only a single FlasherLight31.",
			"Lamp 54 (Dr. Evil Spotlight X2, manual qty 2 flanking Dr. Evil on PDF p. 37) is withheld because the retained 1.01 table models only a single Light54 in the pop bumpers.",
			"Optional UK-only Aux coils 33-35 (Post Save Up/Down Posts) are absent from the US-layout table and PDF p. 33.",
			"General Illumination channel 0 (49 physical bulbs: 37 playfield, 10 backbox light board, 2 coin door on PDF p. 107) is withheld because the retained 1.01 table models only 27 playfield GILights.",
			"All retained-table placements remain observed pending an independent drawing-callout fit (tools/drawing_callouts.py) or second independent factory-layout table.",
		],
		"promotion_decision": "partial: 15 of 16 coverage requirements are validated (zero unresolved conflicts); spatial_placement remains in coverage.missing due to unlocated Q5/Q27/Q31 flashers, Lamp 54, UK Aux 33-35, GI channel 0, and single-table observed status.",
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	lines = [
		"# Austin Powers (Stern, 2001) spatial blockers", "",
		f"Retained VPX SHA-256 `{TABLE_SHA256}`; script `{SCRIPT_SHA256}`; {EXTRACTION_FILE_COUNT}-file extraction manifest `{EXTRACTION_MANIFEST_SHA256}`; world-space OBJ SHA-256 `{WORLD_OBJ_SHA256}`; manual `{MANUAL_SHA256}`.", "",
		f"Bounds: `{TABLE_BOUNDS}`. Normalized coordinates use `x/{PLAYFIELD_WIDTH:g}` and `y/{PLAYFIELD_HEIGHT:g}` rounded to 6 decimal places.", "",
		"## Placement status", "",
	]
	for k, v in report["placement_status"].items():
		lines.append(f"- `{k}`: {len(v)} devices")
	lines.append(f"- controlled `not_applicable` records: {report['not_applicable_device_count']}")
	lines.append(f"- used/optional devices with no placement record: {len(report['without_placements'])}")
	for item in report["without_placements"]:
		lines.append(f"  - `{item}`")
	lines += ["", "## Projection classes", ""]
	for k, v in report["projection_classes"].items():
		lines.append(f"- **{k}:** {v}")
	lines += ["", "## Unresolved physical geometry", ""]
	for item in report["unresolved_geometry"]:
		lines.append(f"- {item}")
	lines += ["", "## Promotion decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


def generate(root: Path = ROOT) -> Path:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Refusing to overwrite author-ready artifact: {AUTHOR_READY_PATH}")
	definition = build()
	write_json(PARTIAL_PATH, definition)
	report = build_spatial_report(definition)
	write_json(SPATIAL_REPORT_PATH, report)
	write_text(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report))
	KNOWLEDGE_PATH.write_bytes(KNOWLEDGE_SEED_PATH.read_bytes())
	return PARTIAL_PATH


def check(root: Path = ROOT) -> None:
	if AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"Stale author-ready artifact: {AUTHOR_READY_PATH}")
	definition = build()
	report = build_spatial_report(definition)
	expected = (
		(PARTIAL_PATH, canonical_bytes(definition)),
		(SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
		(KNOWLEDGE_PATH, KNOWLEDGE_SEED_PATH.read_bytes()),
	)
	for path, content in expected:
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"Austin Powers deterministic artifact drift: {path}")
	print("Austin Powers definition, knowledge note and spatial report match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and its generated artifacts")
	mode.add_argument("--regenerate", action="store_true", help="Write the definition, knowledge note and spatial report")
	args = parser.parse_args()
	if args.check:
		check(ROOT)
	else:
		print(f"Wrote {generate(ROOT)}")


if __name__ == "__main__":
	main()

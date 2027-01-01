"""Shared record builder for Williams System 11 games with an A/C select relay on solenoid 12.

A game's ``tools/<game>_data.py`` holds everything that is particular to it: the manual's tables, the names its ROM displays,
labels, per-address notes, mechanisms and sources. This module turns them into the canonical definition, its spatial report
and its knowledge note, so the platform's contract reads the same on every game:

- matrix switches and lamps 1-64 run sequentially by column; a switch the ROM reads as active is public 1;
- solenoids 1-8 are the "A" loads and 25-32 the "C" loads of the eight switched drivers, 9-16 the controlled ones and 17-22 the
  special ones; 23 is PinMAME's game-on enable and 45-48 its synthetic flipper outputs;
- the cabinet flipper buttons are public 82 and 84, which PinMAME copies into the lane-change switches.

Generation reads no external root. ``run`` gives a game's curator its command line: ``--check`` refuses any drift,
``--regenerate`` writes the products and ``--verify-evidence`` re-derives the evidence from the configured roots.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(ROOT / "src")]

import system11_service_evidence as service  # noqa: E402
import system11_spatial as spatial  # noqa: E402
from pinmame_flipper_column import VPM_LIBRARY_SOURCE, VPM_LIBRARY_URI, VPM_S11_SHA256  # noqa: E402
from pinmame_flipper_column import flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

REVISION = service.PINMAME_REVISION
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
PROFILE = "controller-profile.pinmame-system-11"
LIBRARY = VPM_LIBRARY_SOURCE

LAMP_COLUMNS = {
	1: ("Q66", "YEL-BRN", "1J7-1"), 2: ("Q64", "YEL-RED", "1J7-2"), 3: ("Q62", "YEL-ORN", "1J7-3"), 4: ("Q60", "YEL-BLK", "1J7-4"),
	5: ("Q58", "YEL-GRN", "1J7-6"), 6: ("Q56", "YEL-BLU", "1J7-7"), 7: ("Q54", "YEL-VIO", "1J7-8"), 8: ("Q52", "YEL-GRY", "1J7-9"),
}
LAMP_ROWS = {
	1: ("Q80", "RED-BRN", "1J6-1"), 2: ("Q81", "RED-BLK", "1J6-2"), 3: ("Q82", "RED-ORN", "1J6-3"), 4: ("Q83", "RED-YEL", "1J6-5"),
	5: ("Q84", "RED-GRN", "1J6-6"), 6: ("Q85", "RED-BLU", "1J6-7"), 7: ("Q86", "RED-VIO", "1J6-8"), 8: ("Q87", "RED-GRY", "1J6-9"),
}
SWITCH_COLUMNS = {
	1: ("Q45", "GRN-BRN", "1J8-1"), 2: ("Q49", "GRN-RED", "1J8-2"), 3: ("Q44", "GRN-ORN", "1J8-3"), 4: ("Q48", "GRN-YEL", "1J8-4"),
	5: ("Q43", "GRN-BLK", "1J8-5"), 6: ("Q47", "GRN-BLU", "1J8-7"), 7: ("Q42", "GRN-VIO", "1J8-8"), 8: ("Q46", "GRN-GRY", "1J8-9"),
}
SWITCH_ROWS = {
	1: ("WHT-BRN", "1J10-9"), 2: ("WHT-RED", "1J10-8"), 3: ("WHT-ORN", "1J10-7"), 4: ("WHT-YEL", "1J10-6"),
	5: ("WHT-GRN", "1J10-5"), 6: ("WHT-BLU", "1J10-3"), 7: ("WHT-VIO", "1J10-2"), 8: ("WHT-GRY", "1J10-1"),
}
DIAGNOSTICS = {
	-7: ("Advance (Diagnostic)", "service.advance"), -6: ("Auto-Up/Manual-Down (Diagnostic)", "service.updown"),
	-5: ("CPU Diagnostic", "service.cpu-diag"), -4: ("Sound Diagnostic", "service.sound-diag"),
}
CABINET_ROLES = {
	1: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin.right", 5: "cabinet.coin.center", 6: "cabinet.coin.left",
	7: "cabinet.slam-tilt", 8: "cabinet.service", 9: "cabinet.tilt",
}


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.casefold()).strip("-")


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(*refs: str) -> dict[str, Any]:
	return {"status": "validated", "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def row_of(address: int) -> str:
	"""The printed Solenoid Table row of a public address (pinned updsol: A 1-8, C 25-32)."""
	return f"{address:02d}A" if address <= 8 else f"{address - 24:02d}C" if address >= 25 else f"{address:02d}"


def grid(address: int) -> tuple[int, int]:
	return (address - 1) // 8 + 1, (address - 1) % 8 + 1


def aliases(data: ModuleType, kind: str, address: int, manual: str | None = None) -> list[dict[str, str]]:
	"""The address's own aliases and, where the migrated definition had it, its zero-padded numbers and name there."""
	items = [{"namespace": f"pinmame.{kind}", "value": str(address)}]
	if manual is not None:
		items.append({"namespace": "manual.address", "value": manual})
	old = data.LEGACY_ALIASES[kind]
	if address in old:
		numbers = dict.fromkeys((str(address), f"{address:02d}", f"{address:03d}")) if address > 0 else (str(address),)
		space = "vpe-legacy.coil" if kind == "solenoid" else f"vpe-legacy.{kind}"
		items += [{"namespace": space, "value": value} for value in (*numbers, *old[address])]
	return items


# ---------------------------------------------------------------- inputs


def build_inputs(data: ModuleType) -> list[dict[str, Any]]:
	manual, runtime, script = data.MANUAL, data.RUNTIME_SOURCE, data.SCRIPT
	items: list[dict[str, Any]] = []
	for address, (label, role) in DIAGNOSTICS.items():
		items.append({
			"id": f"switch.diagnostic-{abs(address)}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address},
			"availability": "used", "provenance": provenance(manual, PROFILE, CORE, runtime), "aliases": aliases(data, "switch", address),
			"roles": [role], "normally_closed": False,
			"physical": {
				"location": "coin door and CPU board diagnostic switches", "switch_type": "button",
				"notes": (
					"System 11 diagnostic input on the keyboard port (pinned s11.h S11_SWADVANCE -7, S11_SWUPDN -6, S11_SWCPUDIAG -5, S11_SWSOUNDDIAG -4). "
					"The manual enters and steps every test with the ADVANCE button and the AUTO-UP/MANUAL-DOWN switch; the retained runs do the same with -7 and -6."
				),
			},
			"spatial": na("cabinet_or_service", CORE, manual),
		})
	run = data.RUNTIME["games"][data.GAME]["runs"]
	levels = next(name for name in run if name.startswith("switch-levels"))
	copied = {number: button for button, number in data.FLIPPER_COLUMN.items()}
	for address in range(1, 65):
		column, row = grid(address)
		drive, strobe = SWITCH_COLUMNS[column], SWITCH_ROWS[row]
		part, listed = data.SWITCH_LIST[address]
		name = data.ROM_SWITCH_NAMES[address]
		printed = data.SWITCH_MATRIX[address]
		notes = f"Switch-matrix column {column}, row {row}, printed \"{printed}\"" if printed else f"Switch-matrix column {column}, row {row}, whose cell is blank"
		notes += f"; the Switches list prints \"{listed}\"." if listed and listed != printed else "."
		device: dict[str, Any] = {
			"id": f"switch.matrix-{address}", "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address},
			"aliases": aliases(data, "switch", address, f"{address:02d}"),
			"wiring": {"board": data.CPU_BOARD, "drive_wire": drive[1], "drive_connection": drive[2], "return_wire": strobe[0], "return_connection": strobe[1], "driver_transistor": drive[0]},
		}
		physical: dict[str, Any] = {}
		refs: tuple[str, ...] = (manual, runtime, CORE)
		shown = f"In the ROM's Switch Levels test (run {levels}) holding public {address} at 1 alone made the display show \"{name}\""
		if address in data.UNUSED_SWITCHES:
			device.update(label=f"Not Used (Matrix Position {address})", availability="unused", spatial=na("unused", manual, runtime))
			notes += f" No switch is fitted. {shown}."
			if address in data.SWITCH_NOTES:
				notes += " " + data.SWITCH_NOTES[address]
		else:
			device.update(label=data.SWITCH_LABELS[address], availability="optional" if address in data.OPTIONAL_SWITCHES else "used", normally_closed=False)
			if part:
				physical["part_number"] = part
			if address in data.SWITCH_TYPES:
				physical["switch_type"] = data.SWITCH_TYPES[address]
			if address in data.SWITCH_NOTES:
				notes += " " + data.SWITCH_NOTES[address]
			if address in data.SPECIAL_RESPONSES:
				coil = data.SPECIAL_RESPONSES[address]
				notes += (
					f" Its coil is special solenoid {coil}. The driver declares no special-solenoid switch (sxx.ssSw is empty), so PinMAME never raises {coil} from "
					f"this switch: the ROM fired it itself when the switch closed in the gameplay run."
				)
			if address in data.SWITCH_SCRIPT:
				notes += f" Retained script: {data.SWITCH_SCRIPT[address]}."
				refs = (*refs, script)
			if address in copied:
				button = copied[address]
				side = "left" if button == 84 else "right"
				notes += (
					f" The driver's {data.FLIP_SWNO_TEXT} without FLIP_SOL makes core_updateSw rewrite this address from PinMAME's flipper column, public {button}, on every "
					f"update, so a write to {address} lasts only until the next one: a consumer drives {button}, the {side} cabinet flipper button. Holding {button} alone in "
					f"run {levels} showed \"{name}\" and number {address}. The contact is open at rest and closed when the button is pressed."
				)
			elif address == 2 and data.MUXSW2:
				device["roles"] = ["internal.ac-relay-feedback"]
			else:
				notes += (
					f" {shown} and number {address:02d}, so the ROM reads it active at 1. pia4a_r returns core_getSwCol without inversion and the driver declares no inverted "
					"switch, so what the matrix sees is open at rest and closed when actuated."
				)
			role = CABINET_ROLES.get(address) or data.SWITCH_ROLES.get(address)
			if role:
				device["roles"] = [role]
			if address in data.SWITCH_ELSEWHERE:
				device["spatial"] = na(data.SWITCH_ELSEWHERE[address], manual)
			elif address in CABINET_ROLES:
				device["spatial"] = na("cabinet_or_service", manual)
		physical["notes"] = notes
		device["physical"], device["provenance"] = physical, provenance(*refs)
		items.append(device)
	column_items = flipper_column_inputs(
		flip_swno=data.FLIP_SWNO, flip_swno_text=data.FLIP_SWNO_TEXT, core_refs=(CORE, PROFILE), button_refs=(script, LIBRARY, runtime),
		button_notes={
			side: (
				f"{data.FLIPPER_KEYS[side]} In run {levels} holding this address showed \"{data.ROM_SWITCH_NAMES[data.FLIPPER_COLUMN[button]]}\" with number "
				f"{data.FLIPPER_COLUMN[button]}. The physical counterpart is the {side} cabinet Flipper Button ({data.FLIPPER_BUTTON}), which fires the flipper coil through the flipper circuit."
			)
			for side, button in (("left", 84), ("right", 82))
		},
		unused_notes=vpm_staged_flipper_notes(), unused_note_refs=(LIBRARY,),
	)
	for item in column_items:
		if item["availability"] == "used":
			item["normally_closed"] = False
		item["aliases"] = aliases(data, "switch", item["binding"]["device"])
	items += column_items
	items.append({
		"id": "switch.dip-0", "label": "Country Jumper W7", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "availability": "used",
		"provenance": provenance(PROFILE, CORE, runtime), "aliases": [{"namespace": "pinmame.dip", "value": "0"}],
		"physical": {
			"location": data.CPU_BOARD, "switch_type": "dip",
			"notes": (
				"System 11's single Country jumper, read as core_getDip(0)<<7 on PIA2 PA7, which pinned s11.c labels \"Jumper W7\". Only bit 0 of the host value reaches PA7: "
				"every retained run used 0 and the ROM ran its English service text." + data.DIP_NOTE
			),
		},
		"spatial": na("dip_switch", CORE),
	})
	return items


# ---------------------------------------------------------------- outputs


def solenoid_wiring(data: ModuleType, address: int) -> dict[str, Any]:
	row = data.SOLENOID_TABLE[row_of(address)]
	wiring: dict[str, Any] = {"board": data.CPU_BOARD, "driver_transistor": row["driver"], "drive_wire": row["wire"], "drive_connection": row["load"]}
	if row["cpu"]:
		wiring["control_connection"] = row["cpu"]
	if row.get("cpu_wire"):
		wiring["control_wire"] = row["cpu_wire"]
	if address <= 8 or address >= 25:
		wiring["board"] += f" through the {data.AUX_BOARD}"
	return wiring


def virtual_outputs(data: ModuleType) -> dict[int, tuple[str, str, str, str]]:
	idle = "internal.unused-platform-slot"
	items = {
		23: ("Game-On / Special-Solenoid Enable", "used", "internal.game-on-enable", (
			"PinMAME's S11_GAMEONSOL (pinned s11.h), set from PIA0 CB2 in pia0cb2_w; it gates the special solenoids 17-22 and the synthetic flipper outputs 45-48. "
			"It has no driver transistor and no Sol. No. of its own. " + data.GAME_ON_NOTE
		)),
		24: ("Unassigned Solenoid Slot 24", "unused", idle, "Platform gap between the special-solenoid enable (23) and the C-side bank (25-32); no System 11 driver populates it and no retained run published it."),
		45: ("Synthetic Lower Right Flipper Power", "used", "internal.synthetic-flipper", (
			f"PinMAME's synthetic lower-right flipper power output (CORE_FIRSTLFLIPSOL = 45). The driver declares {data.FLIP_SWNO_TEXT} with no FLIP_SOL, so core_updateSw "
			"fabricates 45/46 from the right button at public 82 and 47/48 from the left one at public 84 while the enable (23) is on. The manual prints no Sol. No. for the "
			f"flippers; their coils are {data.FLIPPER_COILS}. {data.FLIPPER_CALLBACKS}"
		)),
		46: ("Synthetic Lower Right Flipper Hold", "used", "internal.synthetic-flipper", "PinMAME's synthetic lower-right flipper hold output; see address 45."),
		47: ("Synthetic Lower Left Flipper Power", "used", "internal.synthetic-flipper", "PinMAME's synthetic lower-left flipper power output; see address 45."),
		48: ("Synthetic Lower Left Flipper Hold", "used", "internal.synthetic-flipper", "PinMAME's synthetic lower-left flipper hold output; see address 47."),
		49: ("PinMAME Simulator Ball-Shooter Channel", "unused", idle, "Platform-wide simulator-only output (CORE_FIRSTSIMSOL = 49); the driver declares no simulator."),
		50: ("Unassigned Solenoid Slot 50", "unused", idle, "Gap below the custom-solenoid base (51); the driver declares no custom solenoids, so this is the last published output."),
	}
	for address in range(33, 37):
		items[address] = (f"Unused Upper Flipper Slot {address}", "unused", idle, "PinMAME's upper-flipper outputs; the driver declares no upper flipper" + getattr(data, "UPPER_FLIPPER_NOTE", " and the game has two lower flippers only."))
	for address in range(37, 45):
		items[address] = (f"Unused Sound Overlay Slot {address}", "unused", idle, "Platform range of the sound-overlay board, which the driver does not declare (no S11_SNDOVERLAY).")
	return items


def output_id(data: ModuleType, address: int) -> str:
	label = data.SOLENOID_LABELS.get(address) or virtual_outputs(data)[address][0]
	return f"device.{slug(label)}"


def build_outputs(data: ModuleType) -> list[dict[str, Any]]:
	manual, runtime, script = data.MANUAL, data.RUNTIME_SOURCE, data.SCRIPT
	runs = data.RUNTIME["games"][data.GAME]["runs"]
	coil_run, lamp_run = (next(name for name in runs if name.startswith(prefix)) for prefix in ("coil-test", "single-lamps"))
	items: list[dict[str, Any]] = []
	for address in [*range(1, 23), *range(25, 33)]:
		row = row_of(address)
		table, (list_part, listed) = data.SOLENOID_TABLE[row], data.SOLENOID_LIST[row]
		notes = f"Solenoid Table row {row}, \"{table['name']}\"" if table["name"] else f"Solenoid Table row {row}, whose description is blank"
		notes += f", type {table['type']}, part {table['part'] or 'blank'}" + (f", quantity {table['quantity']}" if table.get("quantity") else "") + "."
		if listed != table["name"] or list_part != table["part"]:
			notes += f" The Solenoids/Flashers list prints \"{listed or 'nothing'}\", part {list_part or 'blank'}."
		if address <= 8 or address >= 25:
			pair = address if address <= 8 else address - 24
			notes += (
				f" Switched pair {pair:02d}A/{pair:02d}C on driver {table['driver']}: the A load is pulsed while the A/C Select Relay (12) is released, the C load while it is "
				f"energized. Pinned updsol publishes the A load at {pair} and the C load at {pair + 24}."
			)
		step = address if address <= 22 else address - 24
		if step in data.ROM_COIL_NAMES:
			notes += f" The ROM's Coil Test (run {coil_run}) pulses this address at step {step:02d} while the display shows \"{data.ROM_COIL_NAMES[step][address > 24]}\"."
		refs: tuple[str, ...] = (manual, runtime, CORE)
		physical: dict[str, Any] = {}
		device: dict[str, Any] = {
			"id": output_id(data, address), "label": data.SOLENOID_LABELS[address], "kind": data.SOLENOID_KIND[address],
			"binding": {"group": "pinmame.output.solenoid", "device": address}, "availability": "used",
			"aliases": aliases(data, "solenoid", address, row), "wiring": solenoid_wiring(data, address),
		}
		if 17 <= address <= 22:
			device["aliases"].append({"namespace": "manual.special-solenoid", "value": f"Special #{address - 16}"})
		if address in data.UNUSED_SOLENOIDS:
			device.update(kind="coil", availability="unused", spatial=na("unused", manual, runtime))
			notes += " No load is fitted: " + data.UNUSED_SOLENOIDS[address]
		else:
			if table["part"] and not table["part"].startswith("#"):
				physical["part_number"] = table["part"]
			if address in data.FLASHLAMPS:
				insert, board, dome = (*data.FLASHLAMPS[address], 0)[:3]
				physical["quantity"] = insert + board + dome
				if insert:
					notes += f" Of its {insert + board} bulbs, {insert} {'is' if insert == 1 else 'are'} on the insert board in the backbox (\"{getattr(data, 'INSERT_LETTER', 'i')}\") and {board} on the playfield (\"p\")."
				if dome:
					notes += f" Its {dome} bulbs are in a dome on the backbox (\"d\")."
			if address == 12:
				notes += " Pinned PinMAME publishes its own state here and, while it is set, moves the low solenoid byte to 25-32."
				device["spatial"] = na("internal_nonvisual", manual, CORE)
				device["roles"] = ["internal.ac-select-relay"]
			if 9 <= address <= 16:
				notes += " Every controlled output 9-16 shows one pulse of about 50 ms in the first third of a second after power-up, before the ROM initializes the port; it is not a drive."
			if 17 <= address <= 22 and address in data.SPECIAL_RESPONSES.values():
				notes += f" Special #{address - 16}: PinMAME publishes it only when the ROM drives its PIA control line (setSSSol), as the Coil Test and the gameplay run show."
			if address in data.SOLENOID_NOTES:
				notes += " " + data.SOLENOID_NOTES[address]
			if address in data.SOLENOID_SCRIPT:
				notes += f" Retained script: {data.SOLENOID_SCRIPT[address]}."
				refs = (*refs, script)
			else:
				notes += " The retained script has no callback for this address."
			if address in data.SOLENOID_ROLES:
				device["roles"] = data.SOLENOID_ROLES[address]
			if address in data.SOLENOID_ELSEWHERE:
				device["spatial"] = na("cabinet_or_service", manual)
		physical["notes"] = notes
		device["physical"], device["provenance"] = physical, provenance(*refs)
		items.append(device)
	for address, (label, availability, role, notes) in sorted(virtual_outputs(data).items()):
		items.append({
			"id": f"device.{slug(label)}", "label": label, "kind": "virtual", "binding": {"group": "pinmame.output.solenoid", "device": address}, "availability": availability,
			"provenance": provenance(PROFILE, CORE, *((runtime, script) if address in (23, 45) else ())),
			"aliases": aliases(data, "solenoid", address), "roles": [role], "physical": {"notes": notes}, "spatial": na("virtual", CORE),
		})
	for address in range(1, 65):
		column, row = grid(address)
		drive, back = LAMP_COLUMNS[column], LAMP_ROWS[row]
		notes = (
			f"Lamp-matrix column {column}, row {row}, printed \"{data.LAMP_MATRIX[address]}\". In the Single Lamps test (run {lamp_run}) designator {address:02d} blinks this "
			f"address alone while the display shows \"{data.ROM_LAMP_NAMES[address]}\"."
		)
		if data.LAMP_LIST.get(address, data.LAMP_MATRIX[address]) != data.LAMP_MATRIX[address]:
			notes += f" The Lamps list prints \"{data.LAMP_LIST[address]}\"."
		if address in data.LAMP_NOTES:
			notes += " " + data.LAMP_NOTES[address]
		physical = {"notes": notes}
		if address in data.LAMP_QUANTITY:
			physical["quantity"] = data.LAMP_QUANTITY[address]
		device = {
			"id": f"lamp.matrix-{address}", "label": data.LAMP_LABELS[address], "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": address}, "availability": "used",
			"provenance": provenance(manual, runtime, CORE), "aliases": aliases(data, "lamp", address, str(address)),
			"wiring": {
				"board": f"{data.CPU_BOARD} lamp matrix", "drive_wire": drive[1], "drive_connection": drive[2], "return_wire": back[1], "return_connection": back[2],
				"driver_transistor": f"column {drive[0]}, row {back[0]}",
			},
			"physical": physical,
		}
		if address in data.UNUSED_LAMPS:
			device.update(availability="unused", spatial=na("unused", manual, runtime))
		elif address in data.BACKGLASS_LAMPS:
			device.update(roles=["cabinet.backglass"], spatial=na("cabinet_or_service", manual))
		items.append(device)
	return items


# ---------------------------------------------------------------- definition


def build_mechanisms(data: ModuleType) -> list[dict[str, Any]]:
	result = []
	for item in data.MECHANISMS:
		record = {
			"id": f"mechanism.{item['id']}", "label": item["label"], "kind": item["kind"], "actuators": [output_id(data, number) for number in item["actuators"]],
			"sensors": [f"switch.matrix-{number}" for number in item["sensors"]], "behavior": item["behavior"], "provenance": provenance(*item["refs"]),
		}
		if "assembly" in item:
			record["assembly_part_number"] = item["assembly"]
		result.append(record)
	return result


def build_sources(data: ModuleType, root: Path) -> list[dict[str, Any]]:
	sources = [
		{
			"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository",
			"locator": (
				"System 11 sequential switch and lamp matrices, the diagnostic inputs -7 to -4, the Country jumper, the A/C mux alias bank, the special solenoids, the "
				"sound-overlay range, synthetic flipper outputs and the 81-88 flipper column"
			),
			"license": "MIT", "attribution": "pinmame-game-defs curation",
		},
		{
			"id": LIBRARY, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "s11.vbs", "sha256": VPM_S11_SHA256,
			"locator": "Retained machine-neutral s11.vbs (VBS v3.61), which the table loads: the cabinet constants (swTilt = 1) and the flipper buttons swLRFlip = 82 and swLLFlip = 84.",
			"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPinMAME script library contributors",
		},
	]
	for source in data.SOURCES:
		record = {key: value for key, value in source.items() if key != "excerpts"}
		if record["uri"].startswith("internal:evidence/"):
			record["sha256"] = sha256(root / record["uri"].removeprefix("internal:"))
		if "excerpts" in source:
			record["excerpts"] = [{
				"id": f"excerpt.{data.SLUG}.{name}", "locator": locator, "path": f"evidence/excerpts/{data.MACHINE_ID}/{name}.md", "sha256": data.EXCERPTS[name],
				"method": "manual", "transcribed_by": by, "reviewed": True,
			} for name, locator, by in source["excerpts"]]
		sources.append(record)
	return sources


def build_drivers(data: ModuleType, root: Path) -> list[dict[str, Any]]:
	catalog = {record["id"]: record for record in load_json(root / "catalog/pinmame.json")["drivers"]}
	items = []
	for driver in sorted(data.DRIVERS):
		item = {key: catalog[driver][key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if catalog[driver].get("clone_of"):
			item["clone_of"] = catalog[driver]["clone_of"]
		item.update(physical_compatibility="identical", variant_notes=data.DRIVERS[driver])
		items.append(item)
	return items


def read_seed(data: ModuleType, root: Path) -> dict[str, Any]:
	return spatial.read_seed(root, data.SPATIAL_SEED, data.SPATIAL_SEED_SHA256, data.MACHINE_ID)


def build_definition(data: ModuleType, root: Path = ROOT) -> dict[str, Any]:
	for game in data.RUNTIME["games"].values():
		if load_json(root / game["evidence"])["source"]["sha256"] != data.RUNTIME["manifest_sha256"]:
			raise RuntimeError("the runtime evidence cites an unexpected raw-run manifest")
	width, height = read_seed(data, root)["table"]["bounds"]
	shown = lambda *refs: provenance(CORE, data.MANUAL, *refs)
	dimensions = (
		"catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "display_inventory",
		"diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization",
	)
	definition: dict[str, Any] = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {
			"id": data.MACHINE_ID, **data.MACHINE, "kind": "physical_pinball",
			"playfield": {"width": width, "height": height, "units": "vpx", "provenance": provenance(data.TABLE, data.PHOTOS)},
		},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": data.HARDWARE_GENERATION, "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {**dict.fromkeys(dimensions, "validated"), "spatial_placement": "observed"}},
		"drivers": build_drivers(data, root), "inputs": build_inputs(data), "outputs": build_outputs(data),
		"displays": [{
			"id": f"display.{name}", "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width_, "height": 1,
			"physical_location": "cabinet_or_service", "provenance": shown(data.RUNTIME_SOURCE), "spatial": na("cabinet_or_service", CORE, data.MANUAL),
		} for index, start, name, label, width_ in data.DISPLAYS],
		"mechanisms": build_mechanisms(data),
		"relationships": flipper_column_relationships(
			flip_swno=data.FLIP_SWNO, matrix_ids={number: f"switch.matrix-{number}" for number in data.FLIP_SWNO}, refs=(CORE, data.RUNTIME_SOURCE),
		),
		"sources": build_sources(data, root), "knowledge": {"path": data.KNOWLEDGE, "status": "complete"}, "conflicts": [dict(item) for item in getattr(data, "CONFLICTS", ())],
	}
	spatial.apply(definition, read_seed(data, root), {"photos": data.PHOTOS, "table": data.TABLE, "extraction": data.EXTRACTION, "manual": data.MANUAL})
	devices = definition["inputs"] + definition["outputs"]
	identifiers = [device["id"] for device in devices]
	if len(set(identifiers)) != len(identifiers):
		raise RuntimeError("device identifiers are not unique")
	placed = {device["id"]: device.get("spatial", {}).get("status") for device in devices}
	if all(status in ("validated", "not_applicable") for status in placed.values()):
		definition["coverage"].update(status="author_ready", missing=[])
		definition["coverage"]["dimensions"]["spatial_placement"] = "validated"
	return definition


def build_report(data: ModuleType, definition: dict[str, Any], root: Path) -> dict[str, Any]:
	records = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	return {
		"format": "pinmame-spatial-blockers" if definition["coverage"]["status"] == "partial" else "pinmame-spatial-audit", "version": 1, "machine_id": data.MACHINE_ID,
		"coordinate_convention": "x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view",
		"located": [{"id": r["id"], "label": r["label"], "binding": r["binding"], "placements": r["spatial"]["placements"]} for r in records if "placements" in r.get("spatial", {})],
		"unplaced": [{"id": r["id"], "label": r["label"], "binding": r["binding"]} for r in records if "spatial" not in r],
		"not_applicable": [{"id": r["id"], "reason": r["spatial"]["reason"]} for r in records if r.get("spatial", {}).get("status") == "not_applicable"],
		"projections": [], "excluded_objects": data.EXCLUDED_OBJECTS, "measurements": spatial.summary(read_seed(data, root), data.SPATIAL_SEED, data.SPATIAL_SEED_SHA256),
		"readiness": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"], "unresolved_conflicts": 0},
	}


def render_report(data: ModuleType, report: dict[str, Any]) -> str:
	measured = report["measurements"]
	register, callouts = measured["photo_register"], measured["drawing_callouts"]
	lines = [
		f"# {data.MACHINE['name']} ({data.MACHINE['manufacturer']}, {data.MACHINE['year']}) spatial evidence", "",
		f"**Decision: {report['readiness']['status']}.** Missing: {', '.join(report['readiness']['missing']) or 'nothing'}.", "", report["coordinate_convention"] + ".", "",
		f"Spatial seed `{measured['seed']}` SHA-256 `{measured['sha256']}`.", "",
		"The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The "
		"callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. "
		+ ("Cameras solved from photographs taken at an angle locate the parts above the board. " if "photo_cameras" in measured else "") +
		f"Where a table object lies within {spatial.TABLE_AGREEMENT} of the measurement its exact coordinate is recorded, otherwise the "
		"measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.", "",
		f"- Photo register: {len(register['positions'])} positions on {len(register['pages'])} pictures, limit {register['limit']}.",
		f"- Callout check: {len(callouts['placements'])} placements against {len(callouts['pages'])} drawings, limit {callouts['limit']}; excluded callouts:",
		*(f"  - {name}: {reason}" for name, reason in sorted(callouts["excluded"].items())),
	]
	beyond = sorted(name for name, item in callouts["placements"].items() if not item["agrees"])
	if beyond:
		lines.append("- Callouts beyond the limit, which settle nothing: " + ", ".join(f"`{name}`" for name in beyond) + ".")
	for group, what in (("photo_cameras", "above the playfield"), ("photo_plate", "on the upper playfield")):
		if group in measured:
			lines.append(f"- Cameras {what}: {len(measured[group]['parts'])} parts on {len(measured[group]['photos'])} photographs.")
			lines += [
				f"  - {name}: ({item['x']}, {item['y']})" + (f", {item['offset']} from {item['object']}" if "object" in item else "") + f"; other lenses and the second reader's points move it by at most {item['mixed']}, all reads off the worst way at once by {item['worst']}."
				for name, item in measured[group]["parts"].items()
			]
			lines.append(f"  - {spatial.photo_camera_stability.describe_ranges(measured[group]['lenses'])}")
	if "plate_reads" in measured:
		lines.append("- Parts outside the controls of those cameras, each held by its callout: " + ", ".join(f"{name} ({item['x']}, {item['y']})" for name, item in sorted(measured["plate_reads"].items())) + ".")
	lines += ["", "## Placed devices", "", "| Device | Binding | Placements |", "| --- | --- | --- |"]
	lines += [
		f"| `{r['id']}` | {r['binding']['group']} {r['binding']['device']} | " + "; ".join(f"({p['x']}, {p['y']}) {p['provenance']['status']}" for p in r["placements"]) + " |"
		for r in report["located"]
	]
	lines += ["", "## Excluded table objects", ""] + [f"- {item}" for item in report["excluded_objects"]]
	if report["unplaced"]:
		lines += ["", "## Unplaced devices", "", "| Device | Label |", "| --- | --- |"] + [f"| `{r['id']}` | {r['label']} |" for r in report["unplaced"]]
	return "\n".join([*lines, ""])


# ---------------------------------------------------------------- products


def paths(data: ModuleType) -> dict[str, Path]:
	note = Path(data.KNOWLEDGE)
	maker, name = note.parent.name, note.stem
	return {
		"partial": Path(f"machines/partial/{maker}/{name}.json"), "author_ready": Path(f"machines/author-ready/{maker}/{name}.json"),
		"report": Path(f"reports/spatial/{maker}/{name}.json"), "report_md": Path(f"reports/spatial/{maker}/{name}.md"),
		"knowledge_seed": Path(f"tools/seeds/{maker}/{name}-knowledge.md"),
	}


def products(data: ModuleType, root: Path = ROOT) -> dict[Path, bytes]:
	where = paths(data)
	for name, digest in data.EXCERPTS.items():
		if sha256(root / f"evidence/excerpts/{data.MACHINE_ID}/{name}.md") != digest:
			raise RuntimeError(f"excerpt changed: {name}")
	definition = build_definition(data, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("invalid definition: " + "; ".join(errors))
	report = build_report(data, definition, root)
	return {
		where[definition["coverage"]["status"]]: canonical_bytes(definition), Path(data.KNOWLEDGE): (root / where["knowledge_seed"]).read_bytes(),
		where["report"]: canonical_bytes(report), where["report_md"]: render_report(data, report).encode("utf-8"),
	}


def check(data: ModuleType, root: Path = ROOT) -> None:
	result = products(data, root)
	where = paths(data)
	for name in ("partial", "author_ready"):
		if where[name] not in result and (root / where[name]).exists():
			raise RuntimeError(f"stale record: {where[name]}")
	for path, payload in result.items():
		if not (root / path).is_file() or (root / path).read_bytes() != payload:
			raise RuntimeError(f"deterministic artifact missing or drifted: {path}")


def generate(data: ModuleType, root: Path = ROOT) -> None:
	result = products(data, root)
	where = paths(data)
	if where["author_ready"] not in result and (root / where["author_ready"]).exists():
		raise RuntimeError("refusing to replace an author-ready record with a partial one")
	for path, payload in result.items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(payload)
	if where["author_ready"] in result:
		(root / where["partial"]).unlink(missing_ok=True)


def verify_evidence(data: ModuleType, root: Path = ROOT) -> None:
	"""Re-derive the retained evidence from the configured roots."""
	configured = {}
	for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT"):
		if not os.environ.get(name):
			raise RuntimeError(f"{name} must be configured")
		configured[name] = Path(os.environ[name]).expanduser().resolve()
	manuals, review, vpx = configured.values()
	for name, digest in data.RETAINED_MANUALS.items():
		if sha256(manuals / name) != digest:
			raise RuntimeError(f"retained document changed: {name}")
	if sha256(review / "vpm-script-libs/s11.vbs") != VPM_S11_SHA256:
		raise RuntimeError("retained s11.vbs changed")
	service.verify(data, review)
	if sha256(review / data.RUNTIME["folder"] / "manifest.json") != data.RUNTIME["manifest_sha256"]:
		raise RuntimeError("the raw harness runs differ from the pinned manifest")
	seed = read_seed(data, root)
	if sha256(vpx / seed["table"]["path"]) != seed["table"]["sha256"]:
		raise RuntimeError("the retained table changed")
	spatial.verify_external(seed, data.GAME, vpx, review)


def run(data: ModuleType) -> None:
	parser = argparse.ArgumentParser(description=data.__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="refuse drift between the curator and every product")
	mode.add_argument("--regenerate", action="store_true", help="write the definition, knowledge note and spatial reports")
	mode.add_argument("--verify-evidence", action="store_true", help="re-derive the retained evidence from the configured roots")
	arguments = parser.parse_args()
	name = data.MACHINE["name"]
	if arguments.check:
		check(data)
		print(f"{name}: definition, knowledge note, excerpts and spatial reports match the deterministic curator.")
	elif arguments.verify_evidence:
		verify_evidence(data)
		print(f"{name}: retained documents, raw runs, frame readings, photographs and table geometry match the pinned evidence.")
	else:
		generate(data)

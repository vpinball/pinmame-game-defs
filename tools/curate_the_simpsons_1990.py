"""Curate the physical Data East The Simpsons (1990) machine definition.

The printed tables are read from the excerpts under ``evidence/excerpts/data-east.the-simpsons.1990/``, the
service-test names and the coils of a played game from the two runtime evidence files, the places from
``the_simpsons_1990_spatial`` and its seeds. Nothing else is read, so the record can be reproduced without the
retained manual, table and photographs; where their folders are configured, their digests are checked first.
``--check`` refuses drift in every artifact, the catalog, the coverage reports and the priority list.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
import build_the_simpsons_1990_runtime_evidence as runtime
from pinmame_flipper_column import VPM_CORE_SHA256, VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes
from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.priorities import refresh_pinside_top100
from pinmame_game_defs.registry import rebuild_catalog
import the_simpsons_1990_spatial as spatial

ROOT = Path(__file__).resolve().parents[1]
ID = spatial.MACHINE_ID
SLUG = "the-simpsons-1990"
MACHINE = spatial.GAME.definition
SEED = Path(f"tools/seeds/data-east/{SLUG}.json")
KNOWLEDGE_SEED = Path("tools/the_simpsons_1990_knowledge.md")
KNOWLEDGE = Path(f"knowledge/data-east/{SLUG}.md")
REPORT = Path(f"reports/spatial/data-east/{SLUG}.json")
EXCERPTS = Path(f"evidence/excerpts/{ID}")

PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PIN_FILES = {
	"degames.c": "223623584396cc530c8baef577772d4b96d39784aa2624f04746871c8f89f5d8", "core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", "core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"s11.c": "03784af9fe444b3da56f72192a5b04da1aa72938435f3d902d94ab47c0f8bd9e", "s11.h": "743b0836cc84e41e793d65786a964a595fb403c4fdba29b2961e8a36a937f614",
}
CATALOG, GAMES, CORE_H, CORE_C, S11_C, S11_H = (f"pinmame.{name}.{PIN[:12]}" for name in ("catalog", "core", "core-h", "core-c", "s11-c", "s11-h"))
MANUAL, TABLE, SCAN, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.SCAN, spatial.PHOTOS
SCRIPT, EXTRACTION = "vpx-script.the-simpsons-32assassin-1-0", "vpx-extraction.the-simpsons-32assassin-1-0"
IPDB, RULES = "ipdb.data-east.the-simpsons.1990", "rulesheet.data-east.the-simpsons.1990"
WALKS = {"simp_a27": "runtime.the-simpsons-1990.simp-a27", "simp_a20": "runtime.the-simpsons-1990.simp-a20"}
ROM = tuple(WALKS.values())
MANUAL_FILE = "Data_East_1990_The_Simpsons_English_Manual_with_schematics_very_high_resolution.pdf"
MANUAL_SHA256 = "f556de9700c091251cf22f09c8070e6dbced9bd6feaf5888918613e67ebbca30"
ACQUIRED = "2027-01-01T14:39:00Z"
MISSING = ["spatial_placement"]

# Ids that the record had before it was curated. They stay; the other devices get an id from their address.
SWITCH_IDS = {
	**{n: f"switch.w{n}" for n in (14, 17, 18, 19, 20, 30, 49, 50, 51)}, **{n: f"switch.sw{n}" for n in (25, 26, 27, 29, 36, 37, 38, 39)},
	21: "switch.left-sling-shot", 22: "switch.right-sling-shot", 46: "switch.bumper1", 47: "switch.bumper2", 48: "switch.bumper3",
}
LAMP_IDS = {**{n: f"lamp.l{n}a" for n in (1, 2, 3)}, 49: "lamp.f49", 51: "lamp.f51"}
COIL_IDS = {11: "coil.pfgi", 16: "coil.kicksaver", 28: "coil.sw29-pop", 30: "coil.sw37-pop"}

CABINET_SWITCHES = {1, 3, 4, 5, 6, 7, 15, 16}
FLIP_SWNO = (15, 16)
SWITCH_TYPES = {
	"180-5011-00": "microswitch", "180-5009-00": "microswitch", "180-5010-00": "microswitch", "180-5063-00": "microswitch", "180-5027-00": "microswitch", "180-5051-00": "microswitch", "180-5067-00": "microswitch", "180-5025-01": "microswitch", "180-5054-00": "leaf", "180-0030-00": "leaf",
}
BACKBOX_ONLY = {12, 45, 46, 47, 48}
TWICE = {4, 13, 31, 40, 50}
CABINET_LAMPS = {53, 54}
# The public address of each special coil: the PIA line of the CPU sheet through the table ssSolNo in s11.c.
SPECIAL = {"SP1": 19, "SP2": 18, "SP3": 20, "SP4": 17, "SP5": 21, "SP6": 22}
COIL_LABELS = {
	17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 22: "Right Bank Reset",
	25: "Outhole", 26: "Shooter Lane Eject", 27: "Left Lock Eject", 28: "Center Lock VUK", 30: "Right Lock VUK", 31: "Center Bank Reset", 32: "Knocker",
}
FLASH_LABELS = {
	1: "Flash: Shoot Again", 2: "Flash: Bonus Held", 3: "Flash: Homer", 4: "Flash: Marge", 5: "Flash: Lisa", 6: "Flash: Maggie", 7: "Flash: Bart", 8: "Flash: Marge Hair", 9: "Flash: Jackpot", 12: "Flash: Clown", 13: "Flash: Right Bank", 14: "Flash: Millions", 15: "Flash: Spinner",
}
ASSEMBLIES = {16: "500-5080-00", 17: "500-5275-00", 18: "500-5275-00", 19: "500-5275-00", 20: "500-5226-00", 21: "500-5226-00", 22: "500-5284-00", 25: "500-5082-00", 26: "500-5012-01", 27: "500-5051-06", 28: "500-5306-00", 30: "500-5306-00", 31: "500-5196-31", 32: "500-5081-00"}
COIL_PARTS = {16: "090-5001-01", 20: "090-5001-02", 21: "090-5001-02", 22: "090-5008-00", 25: "090-5005-00", 26: "090-5005-00", 27: "090-5005-00", 28: "090-5001-01", 30: "090-5001-01", 31: "090-5001-00", 32: "090-5001-01"}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def text_json(value: object) -> str:
	return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def nowhere(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def tables(name: str) -> dict[str, list[dict[str, str]]]:
	"""The tables of an excerpt by their heading."""
	out: dict[str, list[dict[str, str]]] = {}
	heading, head = "", None
	for line in (ROOT / EXCERPTS / name).read_text(encoding="utf-8").splitlines():
		if line.startswith("## "):
			heading, head = line[3:], None
		elif line.startswith("| "):
			cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
			if head is None:
				head, out[heading] = cells, []
			elif len(cells) != len(head):
				raise ValueError(f"{name}: a row of {heading} has another number of cells")
			elif set("".join(cells)) != {"-"} or len(cells) == 1:
				out[heading].append(dict(zip(head, cells)))
	return out


def readings(driver: str) -> tuple[dict[str, dict[int, tuple[str, str]]], dict[str, list[int]]]:
	"""The ROM's names and wire codes by test and address, and the coils of each step of the game."""
	runs = load_json(ROOT / runtime.OUTPUTS[driver])["runtime"]["observations"]["runs"]
	prefix = driver.removeprefix("simp_")
	names: dict[str, dict[int, tuple[str, str]]] = {}
	for test, item in zip(("switch", "lamp", "coil"), runs[f"{prefix}-walk-1"]["named_action_observations"]):
		rows: dict[int, dict[int, str]] = {}
		for frame in item["display_responses"]:
			rows.setdefault(frame["diagnostic_address"], {})[frame["display_index"]] = frame["interpreted_text"]
		names[test] = {number: (" ".join(row[0].split()), " ".join(row[1].split())) for number, row in rows.items()}
	return names, {item["label"]: item["transitioned_solenoid_addresses"] for item in runs[f"{prefix}-game-1"]["named_action_observations"]}


NAMES, PLAYED = readings("simp_a27")


def rom(device: dict[str, Any], test: str, number: int) -> None:
	"""Put the ROM's own name beside the manual's."""
	if number not in NAMES[test]:
		return
	name, code = NAMES[test][number]
	# The display draws S as 5, and the reading marks a character with a comma or a point as ?: such a name is left out.
	if "?" not in name:
		device["aliases"].append({"namespace": "rom.diagnostic.name", "value": {"MYSTERY SX": "MYSTERY 5X", "SX": "5X", "RT BANK S": "RT BANK 5"}.get(name, name)})
	device["aliases"].append({"namespace": "rom.diagnostic.wires", "value": code.rsplit(" ", 1)[0]})
	device["provenance"]["source_refs"] += [ref for ref in ROM if ref not in device["provenance"]["source_refs"]]


def numbered(namespace: str, number: int) -> list[dict[str, str]]:
	return [{"namespace": namespace, "value": value} for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}") if namespace == "pinmame.switch" and number > 0 else (str(number),))]


def inputs() -> list[dict[str, Any]]:
	printed = tables("switch-matrix.md")
	listed = {int(row["Address"]): row for row in printed["Switch list"]}
	out = []
	extra = {
		8: "The ROM has a name for a ticket dispenser at this address. The manual has no switch here, and the cabinet wiring ends the return wire at a pin marked NC.",
		10: "A ball that drains rests on it until output 25 lifts it into the trough.",
		11: "The trough holds three balls, one on each of 11, 12 and 13.", 12: "The trough holds three balls, one on each of 11, 12 and 13.",
		13: "The trough holds three balls, one on each of 11, 12 and 13. Output 26 ejects the ball at this end.",
		21: "The slingshot has two leaf switches, which share the address.", 22: "The slingshot has two leaf switches, which share the address.",
		28: "Output 27 ejects the ball that rests here.", 29: "Output 28 lifts the ball that rests here up a tube, past switch 30.", 30: "The switch is at the top of the tube. Nothing holds a ball there.",
		37: "Output 30 lifts the ball that rests here.", 53: "Only the matrix prints Multiball Start here. The list of the same manual and the ROM of both versions say that the address is not used.",
	}
	for number, cell in enumerate(printed["Switch matrix"], 1):
		if int(cell["Address"]) != number:
			raise ValueError("the switch matrix is out of order")
		name, row = cell["Printed name"], listed.get(number)
		used = row is not None and row["Printed name"] != "Not Used"
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"Unused Switch {number}" if not used else {15: "Left Flipper Button (copy of 84)", 16: "Right Flipper Button (copy of 82)"}.get(number, row["Printed name"] if number not in (21, 22) else name)
		notes = [f"The matrix prints '{name}'" + (f", the list '{row['Printed name']}'." if row else ", the list 'Not Used' for 52 to 64.")]
		device: dict[str, Any] = {
			"id": SWITCH_IDS.get(number, f"switch.sw{number}"), "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, S11_C, *((SCRIPT,) if used and number not in (3, 4, 5, 6, 7) else ())),
			"wiring": {"board": "CPU Board", "driver_transistor": column["Transistor"], "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in extra:
			notes.append(extra[number])
		device["physical"] = {"notes": ""}
		if used:
			device["normally_closed"] = False
			notes.append("The wiring diagrams draw the contact open. With no address set the ROM's switch test names no switch, and public 1 is the closed contact.")
			if row["Part number"] != "See Cabinet":
				device["physical"]["part_number"] = row["Part number"]
				if row["Part number"] in SWITCH_TYPES:
					device["physical"]["switch_type"] = SWITCH_TYPES[row["Part number"]]
			device["physical"]["quantity"] = 2 if number in (21, 22) else 1
		if number in FLIP_SWNO:
			button = {15: 84, 16: 82}[number]
			notes.append(f"PinMAME copies {button}, the cabinet button, to this address at every update (FLIP1516 in degames.c). Write {button}, never this address. The machine has no switch at the end of a flipper's stroke.")
			device["provenance"]["source_refs"] += [GAMES, CORE_C]
		if not used:
			device["spatial"] = nowhere("unused", MANUAL, *ROM)
		elif number in CABINET_SWITCHES:
			device["physical"]["location"] = "coin door" if number in (4, 5, 6, 7) else "cabinet"
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		if number in (11, 12, 13):
			device["initial_active"] = True
		device["physical"]["notes"] = " ".join(notes)
		rom(device, "switch", number)
		out.append(device)
	gate = (
		"CPU sheet 1 pulls the line up and gates it with the interrupt, so that the PIA input changes at every interrupt only while the contact is closed. s11.c does that for public 0. "
		"The cabinet diagram names CN14-3 STEP and CN14-4 FOR/REV, the CPU sheet the other way round; both lines have the same gate."
	)
	for number, name, label, text in (
		(-7, "service-step", "Step Button (Black)", "The manual calls it STEP. It is pressed for a moment: public 1 is the pressed button, and its contact rests open."),
		(-6, "service-forward-reverse", "Forward/Reverse Button (Green)", "The manual calls it FORWARD/REVERSE. It stays where it is put: public 0 is FORWARD, button up, where Step opens the audits and adjustments; public 1 is REVERSE, button down, where Step opens the diagnostics. "
			"The cabinet diagram prints (CLOSED) for FOR and (OPENED) for REV. " + gate),
	):
		out.append({
			"id": f"switch.{name}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used", "normally_closed": number == -6,
			"physical": {"location": "coin door", "switch_type": "button", "quantity": 1, "notes": text}, "provenance": prov(MANUAL, S11_H, S11_C, *ROM), "spatial": nowhere("cabinet_or_service", MANUAL),
		})
	out += flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)", core_refs=(GAMES, CORE_H, CORE_C), button_refs=(MANUAL, SCRIPT, VPM_DE_LIBRARY_SOURCE, *ROM),
		button_notes={side: f"The {side} cabinet flipper button. The ROM's switch test shows it as switch {number}. The cabinet diagram draws its contact open." for side, number in (("left", 15), ("right", 16))},
		button_normally_closed=False, unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,),
	)
	out.append({
		"id": "dip.jumper-j8", "label": "Jumper J8", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": numbered("pinmame.dip", 0), "availability": "used", "provenance": prov(MANUAL, S11_C),
		"physical": {"quantity": 1, "location": "CPU board in the backbox", "notes": "A jumper, not a switch. CPU sheet 2 draws it between PA7 of the PIA at 11B and ground, with a pull-up of 4.7K. The manual's jumper table lists it as installed for this game: value 0, PinMAME's default."},
		"spatial": nowhere("dip_switch", MANUAL, S11_C),
	})
	return out


def lamps() -> list[dict[str, Any]]:
	printed, out = tables("lamp-matrix.md"), []
	for number, (cell, row) in enumerate(zip(printed["Lamp matrix"], printed["Lamp list"], strict=True), 1):
		if int(cell["Address"]) != number or int(row["Address"]) != number:
			raise ValueError("the lamp tables are out of order")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"MILLIONS, Letter {number - 16} ({'MILLIONS'[number - 17]})" if 17 <= number <= 24 else row["Printed name"]
		notes = [f"The matrix prints '{cell['Printed name']}', the list '{row['Printed name']}'."]
		physical: dict[str, Any] = {}
		if number in BACKBOX_ONLY:
			physical["location"] = "backbox"
			notes.append("A star in the list marks it as a speaker or backbox lamp, and the location drawing does not have it on the playfield.")
		elif number in TWICE:
			physical.update(quantity=2, location="playfield and backbox")
			notes.append("A star in the list marks it as a speaker or backbox lamp, and the location drawing has it on the playfield too: one bulb in each place.")
		elif number in CABINET_LAMPS:
			physical.update(quantity=1, location="front of the cabinet, below the start button")
			notes.append("The ROM lights it between games: " + ("a switch is stuck or was not closed for 50 games." if number == 53 else "the playfield needs cleaning, after 1500 games unless the operator changes the number."))
		elif 17 <= number <= 24:
			physical.update(quantity=1, location="panel behind the playfield")
		else:
			physical["quantity"] = 1
		if number in (49, 51):
			physical["location"] = "ramp"
		if number == 51:
			notes.append("The location drawing prints 50 beside 49 where this lamp is, and 51 nowhere; 50 stands in its right place as well.")
		if number == 50:
			notes.append("The location drawing prints the number a second time at the ramp, where lamp 51 is. The table's line for this lamp is commented out. A bare board's print has 22 at the socket; the manual and the table's light are followed.")
		if number == 12:
			notes.append("The table's line for this lamp is commented out.")
		device: dict[str, Any] = {
			"id": LAMP_IDS.get(number, f"lamp.l{number}"), "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number}, "aliases": numbered("pinmame.lamp", number), "availability": "used",
			"provenance": prov(MANUAL, *(() if number in BACKBOX_ONLY | CABINET_LAMPS | {50} else (SCRIPT,))), "physical": {**physical, "notes": " ".join(notes)},
			"wiring": {"board": "CPU Board", "driver_transistor": f"{column['Transistor']} / {line['Transistor']}", "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in BACKBOX_ONLY | CABINET_LAMPS:
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		rom(device, "lamp", number)
		out.append(device)
	return out


def _coil(number: int, label: str, kind: str, notes: str, wiring: dict[str, Any] | None = None, refs: tuple[str, ...] = (MANUAL,), **physical: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": COIL_IDS.get(number, f"coil.driver-{number}"), "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": number}, "aliases": numbered("pinmame.solenoid", number), "availability": "used",
		"provenance": prov(*refs, S11_C), "physical": {**physical, "notes": notes},
	}
	if wiring:
		device["wiring"] = wiring
	rom(device, "coil", number)
	return device


def solenoids() -> list[dict[str, Any]]:
	printed, out = tables("coils-and-flashers.md"), []
	relay = "Output 10 switches relay K1, which gives the power either to the flash lamps or to the coils of drives 1 to 8. PinMAME publishes the coils 24 higher."
	for row in printed["Drives 1 to 8"]:
		number = int(row["Drive"])
		drive = {"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		lit = {"drive_wire": row["A wire"], "drive_connection": f"PPB {row['A connector']}", "power_wire": "BRN", "power_connection": "PPB J6-3", "nominal_voltage_v": 32, "voltage_type": "dc"}
		where = "playfield and backbox" if not row["A bulbs"].startswith("0") else "playfield, ramp and back panel"
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"Side A of drive {number}. Four bulbs: {row['A bulbs']}; types {row['A bulb types']}. Insert is the lamp panel behind the backglass. {relay}"
			+ (" The inset with the backbox bulbs leaves the one of this drive out." if number == 4 else "") + (" The table has no callback for this output." if number == 8 else ""), {**drive, **lit}, (MANUAL,) if number == 8 else (MANUAL, SCRIPT), quantity=4, location=where))
		public = number + 24
		if number == 5:
			unfitted = _coil(public, "Unfitted Side B of Drive 5", "virtual", "The diagram draws no load at this side of the drive (PPB J2-5), and the ROM's coil test steps over it. The address still shows the state of drive 5 while relay K1 is on.")
			unfitted.update(availability="unused", spatial=nowhere("no_physical_device", MANUAL, *ROM))
			out.append(unfitted)
			continue
		power = {"power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"}
		if number == 8:
			power = {"power_wire": "YEL-VIO", "power_connection": "PPB J7-6/7", "nominal_voltage_v": 50, "voltage_type": "dc"}
			drive["driver_transistor"] += " / PPB Q4"
		notes = f"Side B of drive {number}, coil {row['B coil type']}; the diagram calls it {row['B coil']}. {relay}"
		device = _coil(public, COIL_LABELS[public], "coil", notes, {**drive, "drive_wire": row["B wire"], "drive_connection": f"PPB {row['B connector']}", **power}, (MANUAL, SCRIPT), quantity=1, part_number=COIL_PARTS[public], assembly_part_number=ASSEMBLIES[public])
		if public == 32:
			device["physical"]["location"] = "cabinet"
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		out.append(device)
	for row in printed["Flash lamps of their own drives"]:
		number = int(row["Drive"])
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"Four bulbs of type 89: {row['Bulbs']}. Insert is the lamp panel behind the backglass.",
			{"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}", "drive_connection": f"PPB {row['PPB connector']}", "power_wire": "RED", "power_connection": "Power Supply CN3-6/7/8", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT), quantity=4, location="playfield" if row["Bulbs"].startswith("0") else "playfield and backbox"))
	for row in printed["Relays and the laser kick"]:
		number = int(row["Drive"])
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 10:
			device = _coil(10, "Left/Right Relay K1", "relay", "On: drives 1 to 8 work the coils, which PinMAME publishes at 25 to 32. Off: they light the flash lamps, at 1 to 8. " "The ROM's coil test has no entry for it and turns it on for every entry of side B.", wiring, quantity=1, location="PPB board in the backbox")
			device["provenance"]["source_refs"] += ROM
			device["spatial"] = nowhere("internal_nonvisual", MANUAL)
		elif number == 11:
			device = _coil(11, "General Illumination", "gi", "The relay is on the power supply board and opens the strings: output 11 on means dark. The tilt turns it on, and the table's script does the same. The strings also light the backbox and the coin door. The positions are the sockets below the playfield; no source counts the bulbs on plastics and on the back panel, so no quantity is given.",
				wiring, (MANUAL, SCRIPT, PHOTOS), location="playfield, backbox and coin door")
		else:
			device = _coil(16, "Laser Kick", "coil", "The kickback at the lower end of the left outlane, coil 23-800.",
				{**wiring, "driver_transistor": "Q23 / PPB Q5", "drive_wire": "BRN-GRY", "drive_connection": "PPB J8-2", "power_wire": "VIO-YEL", "power_connection": "PPB J7-3", "nominal_voltage_v": 50, "voltage_type": "dc"}, (MANUAL, SCRIPT), quantity=1, part_number=COIL_PARTS[16], assembly_part_number=ASSEMBLIES[16])
		out.append(device)
	pia = {row["Drive"]: row["Source"] for row in printed["Where the CPU drives the special coils"]}
	for row in printed["Special coils"]:
		number = SPECIAL[row["Drive"]]
		notes = (
			f"Printed {row['Drive']} in the wiring diagram and {row['Table number']} in the table of auxiliary solenoids, coil {row['Coil type']}. Neither number is the public address: the CPU drives {row['Transistor']} from {pia[row['Drive']]}, and ssSolNo in s11.c publishes that line at {number}. "
			"The ROM's coil test names the address the same way. The CPU fires the coil itself, also in play."
		)
		if row["Drive"] == "SP6":
			notes += " The table of auxiliary solenoids prints NOT USED for this row; the wiring diagram draws the coil, and the ROM resets the bank with it."
		device = _coil(number, COIL_LABELS[number], "coil", notes, {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Wire"], "control_connection": f"CPU {row['CPU connector']}", "power_wire": "RED", "power_connection": "Power Supply CN3-6"}, (MANUAL, SCRIPT) if number == 22 else (MANUAL,),
			quantity=1, assembly_part_number=ASSEMBLIES[number], **({"part_number": COIL_PARTS[number]} if number in COIL_PARTS else {}))
		device["aliases"].append({"namespace": "manual.address", "value": row["Drive"]})
		out.append(device)
	game_on = _coil(23, "Game On", "control_signal", "The CPU's enable for the flippers and the special coils. It is on while a ball is in play and off after a tilt and between games.", refs=(S11_H, CORE_C, *ROM))
	game_on["spatial"] = nowhere("internal_nonvisual", S11_H)
	out.append(game_on)
	flippers = {row["Flipper"]: row for row in printed["Flippers"]}
	for number in range(45, 49):
		side, phase = "Right" if number < 47 else "Left", "Power" if number % 2 else "Hold"
		row = flippers[f"{side} Flipper"]
		device = _coil(number, f"{side} Flipper {phase} (made by PinMAME)", "virtual", f"PinMAME makes this state from the {side.lower()} button while 23 is on. The machine has one coil {row['Coil type']} for the {side.lower()} flipper, 090-5020-30, which the cabinet button switches through the flipper board; the CPU only closes the ground relay. Do not count the address as another coil.", refs=(CORE_C, MANUAL, VPM_DE_LIBRARY_SOURCE, *ROM))
		device["spatial"] = nowhere("virtual", CORE_C, MANUAL)
		out.append(device)
	for number in sorted(set(range(1, 51)) - {item["binding"]["device"] for item in out}):
		device = _coil(number, f"Unused Solenoid {number}", "virtual", {49: "PinMAME's ball simulator has a shooter here. The machine has a plunger that the player pulls."}.get(number, "No game device: the platform has no drive behind this address."), refs=(CORE_H, CORE_C))
		device.update(availability="unused", spatial=nowhere("unused", CORE_C))
		out.append(device)
	return sorted(out, key=lambda item: item["binding"]["device"])


def _kicks(step: str, *wanted: int) -> None:
	"""A mechanism's text may only claim coils that the evidence of both ROMs holds."""
	for driver in WALKS:
		if not set(wanted) <= set(readings(driver)[1][step]):
			raise ValueError(f"{driver}: the run does not show {wanted} at '{step}'")


def mechanisms(devices: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	_kicks("first ball is served", 26)
	_kicks("ball 1 drains onto the outhole switch", 25)
	_kicks("left outlane with the laser kick lit, switch 17", 16)
	_kicks("two-ball play starts: the left lock ejects its ball", 27)
	_kicks("three-ball play starts: the center lock lifts its ball", 28)
	_kicks("the right lock lifts its ball", 30)
	_kicks("center bank reset", 31)
	_kicks("right bank reset", 22)
	for step, coil in (("left turbo bumper, switch 46", 17), ("center turbo bumper, switch 47", 18), ("right turbo bumper, switch 48", 19), ("left slingshot, switch 21", 20), ("right slingshot, switch 22", 21)):
		_kicks(step, coil)
	rows = [
		("trough", "Outhole and Trough", "kicker", (25, 26), (10, 11, 12, 13, 14), None,
			"Three balls. A ball that drains rests on the outhole switch 10, and output 25 throws it into the trough, where the balls rest on 11, 12 and 13 from left to right. Output 26 ejects the ball at the right end into the shooter lane, 14. "
			"In the runs 25 follows the closing of 10, twice for a ball that stays. 26 serves at the start of a ball and repeats about every two seconds until the trough switch opens. The manual has no automatic launch: the player shoots with the plunger."),
		("left-lock", "Left Lock", "kicker", (27,), (28,), ASSEMBLIES[27],
			"A kick-out hole at the left edge, in front of the left cooling tower. A ball rests on 28 and output 27 ejects it. With the lock lit the ROM keeps the ball and serves another one."),
		("center-lock", "Center Lock", "kicker", (28,), (29, 30), ASSEMBLIES[28],
			"A vertical kicker at the left edge, behind the left lock. The ball rests on 29; output 28 lifts it up a tube, where it passes 30 at the top, and onto the left wire ramp, which ends at the left return lane, 18. 30 tells that the ball came out. The ROM repeats 28 about every 1.3 seconds while 29 stays closed."),
		("right-lock", "Right Lock", "kicker", (30,), (37,), ASSEMBLIES[30],
			"A vertical kicker with one switch. The ball rests on 37 and output 30 lifts it onto the wire ramp that ends at the right return lane, 20. The ROM repeats 30 while 37 stays closed."),
		("center-bank", "Center Drop Target Bank", "drop_target_bank", (31,), (33, 34, 35), ASSEMBLIES[31],
			"Three drop targets, the bowling pins, in front of the center bumper. Each closes its switch when it is down. With all three down the display shows STRIKE, output 31 raises them, and the three lock lamps 26, 28 and 30 light. With three balls in play the same bank lights the jackpot at the ramp."),
		("right-bank", "Right Drop Target Bank", "drop_target_bank", (22,), (41, 42, 43, 44, 45), ASSEMBLIES[22],
			"Five drop targets at the right edge, 41 at the rear to 45 at the front. Each flashes output 13 when it falls; with all five down output 22 raises them and the next award lights: bonus hold, extra ball, special. The wiring diagram's SP6 is this coil."),
		("left-bank", "Chocolate Targets", "other", (), (25, 26, 27), "515-5152-08",
			"Three stand-up targets at the left edge, with no coil. All three together light the laser kick again."),
		("laser-kick", "Laser Kick", "kicker", (16,), (17,), ASSEMBLIES[16],
			"A kickback at the end of the left outlane. While lamp 32 is lit, a ball on 17 makes the ROM fire output 16, which shoots it back up the lane; otherwise the ball drains. It is lit at the start of a ball."),
		("ramp", "Ramp", "other", (), (38, 39), "535-5616-00",
			"The green metal ramp, the manual's Ultimate Behemoth, which climbs along the left edge to the back panel and crosses behind it to the right, with a switch at its entrance, 38, and one at its exit, 39. A wire ramp takes the ball from there to the right return lane, 20. 38 alone starts a flash show; 39 scores the shot. Two shots in a row give a mystery award, and the jackpot is collected here."),
		("spinner", "Spinner", "other", (), (36,), "515-5236-00", "A spinner in the left lane. Each half turn closes 36, and the ROM flashes output 15, the four windows of the arc behind it."),
		("turbo-bumpers", "Turbo Bumpers", "kicker", (17, 18, 19), (46, 47, 48), ASSEMBLIES[17],
			"Three bumpers. 46, 47 and 48 are left, center and right, and so are the outputs 17, 18 and 19 that the CPU fires in answer, although the manual numbers the coils SP4, SP2 and SP1. The bumpers build the nuclear value that the locks pay."),
		("slingshots", "Slingshots", "kicker", (20, 21), (21, 22), ASSEMBLIES[20], "Two slingshots, each with two leaf switches on one address and one coil. Switch 21 is answered by output 20, the left one, and switch 22 by output 21, the right one."),
		("flippers", "Flippers", "other", (), (84, 82), "500-5177-31",
			"Two flippers, left 500-5177-32 and right 500-5177-31. Each cabinet button switches its coil through the flipper board; the CPU only closes the ground relay, public 23. Write 84 and 82. They appear at 47/48 and 45/46 while 23 is on."),
	]
	return [{
		"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": [devices["pinmame.output.solenoid", n] for n in coils], "sensors": [devices["pinmame.input.switch", n] for n in switches],
		"behavior": behavior, **({"assembly_part_number": part} if part else {}), "provenance": prov(MANUAL, SCRIPT, *((TABLE, RULES) if name in ("center-lock", "right-lock", "ramp") else ()), *ROM),
	} for name, label, kind, coils, switches, part, behavior in rows]


def excerpt(name: str, locator: str) -> dict[str, Any]:
	return {"id": f"excerpt.the-simpsons-1990.{name}", "path": (EXCERPTS / f"{name}.md").as_posix(), "sha256": sha(ROOT / EXCERPTS / f"{name}.md"), "locator": locator, "method": "manual", "transcribed_by": "project curator", "reviewed": True}


def sources() -> list[dict[str, Any]]:
	table, folder = spatial.GAME.table, f"external:pinmame-vpx-sources/{spatial.GAME.table.folder.as_posix()}"
	pinned = lambda name, filename, locator: {"id": name, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{PIN}/src/wpc/{filename}", "revision": PIN, "sha256": PIN_FILES[filename], "locator": locator, "license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	author = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "32assassin and the authors credited in the table"}
	photos = f"external:pinmame-review-artifacts/{spatial.FOLDER.as_posix()}"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PIN, "locator": "PinmameGetGames; simp_a27 and its clone simp_a20", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		pinned(GAMES, "degames.c", "INITGAMES11 (77-80), FLIP1516 (88), de_dispAlpha3 (102-104), simp (385-404)"),
		pinned(CORE_H, "core.h", "FLIP_SWNO, CORE_FIRSTSSSOL 17, the output ranges and the flipper column"),
		pinned(CORE_C, "core.c", "core_updateSw: the copy of the flipper buttons and the states 45 to 48; core_getSol"),
		pinned(S11_C, "s11.c", "setSSSol with ssSolNo (537-556), updsol (558-575), the PIA lines of the special coils (618-623), pia2a_r (372)"),
		pinned(S11_H, "s11.h", "DE_COMPORTS (30-42), the game-on output and the two diagnostic buttons"),
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/2158/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "source_id": "2158", "acquired_at": ACQUIRED,
			"locator": f"external:pinmame-manuals/by-machine/{ID}/ipdb-2158/{MANUAL_FILE}; 64 pages without a text layer", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				excerpt("switch-matrix", "PDF pages 26, 27 and 48"), excerpt("lamp-matrix", "PDF pages 28, 29 and 23"), excerpt("coils-and-flashers", "PDF pages 30, 31, 46, 47 and 53"),
				excerpt("cpu-jumpers-and-cabinet", "PDF pages 2, 42, 49, 51 and 52"), excerpt("parts-and-assemblies", "PDF pages 33 and 35 to 40"), excerpt("rules", "PDF page 8"),
			]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2158", "source_id": "2158", "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"locator": "Machine 2158, The Simpsons, Data East, September 1990, model 500-5512-01, DataEast/Sega Version 3, 5,502 units; two flippers, three bumpers, two slingshots, three stand-up targets, two vertical kickers, a five-bank and a three-bank of drop targets, one kick-out hole. The title, the year and the parts agree with the manual."},
		{"id": RULES, "kind": "human_review", "uri": "https://www.ipdb.org/rulesheets/2158/simpsons.htm", "sha256": "9b4f5231ee6bb272084415bb85433c08bfcef000c9394d68022ba44ad26f5291", "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Joe B Reeves, 26 February 1991",
			"locator": "A player's rules. Used for the wire ramps: two of the three locks push the ball onto a catwalk that leads to the flippers, and the ramp leads to the right return lane. The table's ramps give which lock leads to which side."},
		*({"id": source, "kind": "runtime_scenario", "uri": "internal:" + runtime.OUTPUTS[driver].as_posix(), "sha256": sha(ROOT / runtime.OUTPUTS[driver]), "revision": PIN, "license": "NOASSERTION", "attribution": "Recorded with the pinned PinMAME and a ROM of the project's library",
			"locator": f"Two walks through the service tests and two played games of {driver}, each from a new state directory. The raw runs are at external:pinmame-review-artifacts/{runtime.FOLDER}, manifest {runtime.FOLDER_MANIFEST}."} for driver, source in WALKS.items()),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename.replace(' ', '%20')}", "sha256": table.sha256, "original_filename": table.filename, "known_working": True, "acquired_at": ACQUIRED, "locator": "Version 1.0, 952 x 2162 units", **author},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/extracted-vpxtool/script.vbs", "sha256": table.script_sha256, "known_working": True, "acquired_at": ACQUIRED, "locator": "The table's script", **author, "excerpts": [excerpt("script-bindings", "lines 9, 27-52, 125-307, 353-456 and 635-668")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": f"{folder}/extracted-vpxtool/manifest.json", "sha256": table.manifest_sha256, "acquired_at": ACQUIRED, "locator": f"vpxtool v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes; tools/build_external_evidence_manifest.py recomputes the manifest", **author},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256, "original_filename": "de.vbs", "acquired_at": "2026-09-25T23:32:01Z", "locator": f"The library that the script loads; core.vbs beside it has the SHA-256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "VPinMAME script library maintainers", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62 and 94; core.vbs lines 2862-2865; script.vbs lines 11, 51-52 and 155-169")]},
		{"id": SCAN, "kind": "human_review", "uri": f"{photos}/board-scan-half-size.jpg", "sha256": spatial.FOLDER_MANIFEST, "acquired_at": ACQUIRED, "locator": "A flatbed scan of a bare board, in half its size; the digest is that of the folder's manifest, and sources.json has the digest of the original", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Unnamed scanner; from a collection of table-building resources"},
		{"id": PHOTOS, "kind": "human_review", "uri": photos, "sha256": spatial.FOLDER_MANIFEST, "acquired_at": ACQUIRED, "locator": "Photographs of bare boards and of the undersides of three machines. The digest is that of the folder's manifest; sources.json gives every picture's address", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "Pinside members and the contributors of the Internet Pinball Database", "excerpts": [excerpt("spatial-method", "How the places were measured")]},
	]


def build_machine() -> dict[str, Any]:
	first, second = (readings(driver) for driver in WALKS)
	if first != second:
		raise ValueError("the evidence of the two ROMs differs")
	ins, outs = inputs(), lamps() + solenoids()
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in ins + outs}
	relay = [{"id": f"relationship.relay-k1-{n}", "kind": "relay_gated", "source": devices["pinmame.output.solenoid", 10], "destination": devices["pinmame.output.solenoid", n + 24], "provenance": prov(MANUAL, S11_C, *ROM)} for n in (1, 2, 3, 4, 6, 7, 8)]
	shared = "GEN_DE, two rows of 16 characters, FLIP1516 and the DE1S sound board with the same three sound ROMs"
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": ID, "name": "The Simpsons", "manufacturer": "Data East", "year": 1990, "kind": "physical_pinball", "model_number": "500-5512-01", "ipdb_id": 2158, "opdb_id": "G5VBJ-MLy4l"},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": MISSING, "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "observed"}},
		"drivers": [
			{"id": "simp_a20", "clone_of": "simp_a27", "description": "Simpsons, The (2.0)", "year": "1990", "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical",
				"variant_notes": f"The earlier firmware, with CPU ROMs simpa2-0.b5 and simpa2-0.c5. It shares {shared}. Its service tests name every switch, lamp and coil as 2.7 does, and the same game fires the same coils."},
			{"id": "simp_a27", "description": "Simpsons, The (2.7)", "year": "1990", "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical", "variant_notes": f"Firmware 2.7, with CPU ROMs simpb5.2-7 and simpc5.2-7: {shared}."},
		],
		"inputs": ins, "outputs": outs,
		"displays": [{"id": f"display.segment-{i}", "label": label, "kind": "segment", "controller_index": i, "segment_start": start, "width": 16, "physical_location": "cabinet_or_service", "spatial": nowhere("cabinet_or_service", MANUAL, GAMES), "provenance": prov(MANUAL, GAMES, *ROM)}
			for i, (label, start) in enumerate((("Upper Row, Players 1 and 2", 0), ("Lower Row, Players 3 and 4", 20)))],
		"mechanisms": mechanisms(devices),
		"relationships": relay + flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={n: devices["pinmame.input.switch", n] for n in FLIP_SWNO}, refs=(CORE_C, GAMES)),
		"sources": sources(), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


def build_report(machine: dict[str, Any]) -> dict[str, Any]:
	data = spatial.report(machine, ROOT)
	data["blockers"] = [{
		"dimension": "spatial_placement", "devices": sorted({row["placement_id"] for row in data["unresolved"]}),
		"reason": "The parts on the ramp, on the back panel, in the trough and above the board have no second source that shows their place, and the bulbs of the general illumination on plastics and on the back panel are not counted.",
		"would_resolve": "Two sharp photographs of one machine from different sides with the ramp in place, a photograph of the back panel from straight ahead, and photographs of the trough and the shooter lane with the board's front edge.",
	}]
	data["promotion_decision"] = {"status": "partial", "author_ready": False, "reason": "Parts with one source remain."}
	return data


def desired() -> dict[Path, str]:
	machine = build_machine()
	report = build_report(machine)
	blocker = report["blockers"][0]
	rows = [row["provenance"]["status"] for item in machine["inputs"] + machine["outputs"] for row in item.get("spatial", {}).get("placements", [])]
	note = (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8").replace("{placed}", str(len(rows))).replace("{validated}", str(rows.count("validated")))
	return {
		MACHINE: text_json(machine), SEED: text_json(machine), REPORT: text_json(report), KNOWLEDGE: note,
		REPORT.with_suffix(".md"): spatial.report_markdown(report).rstrip("\n") + f"\n\n## What is missing\n\n{blocker['reason']} Resolution path: {blocker['would_resolve']}\n",
	}


def verify_external() -> None:
	roots = {name: Path(os.environ[name]) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT") if os.environ.get(name)}
	if "PINMAME_MANUALS_ROOT" in roots and sha(roots["PINMAME_MANUALS_ROOT"] / "by-machine" / ID / "ipdb-2158" / MANUAL_FILE) != MANUAL_SHA256:
		raise ValueError("the retained manual changed")
	if "PINMAME_REVIEW_ARTIFACTS_ROOT" in roots and check_manifest(roots["PINMAME_REVIEW_ARTIFACTS_ROOT"] / runtime.FOLDER, "simp_a27") != runtime.FOLDER_MANIFEST:
		raise ValueError("the retained runs changed")
	spatial.verify_external(ROOT, roots.get)


def drift(expected: dict[Path, str]) -> list[str]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	coverage, queue = build_coverage_report(ROOT), build_curation_queue(ROOT)
	priority = Path("docs/pinside-top100.md")
	expected = {
		**expected, Path("reports/coverage.json"): text_json(coverage), Path("reports/coverage.md"): render_coverage_markdown(coverage), Path("reports/curation-queue.json"): text_json(queue), Path("reports/curation-queue.md"): render_curation_queue_markdown(queue),
		priority: refresh_pinside_top100((ROOT / priority).read_text(encoding="utf-8"), catalog),
	}
	out = [str(path) for path, text in expected.items() if not (ROOT / path).is_file() or (ROOT / path).read_text(encoding="utf-8") != text]
	rows = [row for row in catalog["machines"] if row["id"] == ID]
	drivers = {row["id"]: row for row in catalog["drivers"]}
	if [(row["definition"], row["definition_sha256"]) for row in rows] != [(MACHINE.as_posix(), content_sha256(build_machine()))] or any(drivers[name]["machine_id"] != ID for name in WALKS):
		out.append("catalog/pinmame.json")
	return out


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	verify_external()
	expected = desired()
	if args.check:
		changed = drift(expected)
		if changed:
			raise SystemExit("drift: " + ", ".join(changed))
		return 0
	for path, text in expected.items():
		write_text(ROOT / path, text)
	rebuild_catalog(ROOT)
	write_coverage_report(ROOT)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

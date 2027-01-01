"""Curate the physical Data East Hook (1992) machine definition.

The printed tables are read from the excerpts under ``evidence/excerpts/data-east.hook.1992/``, the service-test names
and the coils of the played games from the three runtime evidence files, the places from ``hook_1992_spatial`` and its
seeds. Nothing else is read, so the record can be reproduced without the retained manual, table and photographs; where
their folders are configured, their digests are checked first. The record stays partial: the spatial module's blockers
name the places that are open. ``--check`` refuses drift in every artifact, the catalog, the coverage reports and the
priority list.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any

from build_external_evidence_manifest import check_manifest
import build_hook_1992_runtime_evidence as runtime
import hook_1992_spatial as spatial
from pinmame_flipper_column import VPM_CORE_SHA256, VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes
from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.priorities import refresh_pinside_top100
from pinmame_game_defs.registry import rebuild_catalog

ROOT = Path(__file__).resolve().parents[1]
ID = spatial.MACHINE_ID
SLUG = spatial.SLUG
MACHINE = spatial.GAME.definition
PROMOTED = Path(f"machines/author-ready/data-east/{SLUG}.json")
SEED = Path(f"tools/seeds/data-east/{SLUG}.json")
KNOWLEDGE_SEED = Path("tools/hook_1992_knowledge.md")
KNOWLEDGE = Path(f"knowledge/data-east/{SLUG}.md")
REPORT = Path(f"reports/spatial/data-east/{SLUG}.json")
EXCERPTS = Path(f"evidence/excerpts/{ID}")

PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PIN_FILES = {
	"degames.c": "223623584396cc530c8baef577772d4b96d39784aa2624f04746871c8f89f5d8", "core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", "core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"s11.c": "03784af9fe444b3da56f72192a5b04da1aa72938435f3d902d94ab47c0f8bd9e", "s11.h": "743b0836cc84e41e793d65786a964a595fb403c4fdba29b2961e8a36a937f614",
}
CATALOG, GAMES, CORE_H, CORE_C, S11_C, S11_H = (f"pinmame.{name}.{PIN[:12]}" for name in ("catalog", "core", "core-h", "core-c", "s11-c", "s11-h"))
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
SCRIPT, EXTRACTION, IPDB = "vpx-script.hook-1992-javier-1.0", "vpx-extraction.hook-1992-javier-1.0", "ipdb.data-east.hook.1992"
WALKS = {driver: f"runtime.hook-1992.{driver.replace('_', '-')}" for driver in runtime.OUTPUTS}
ROM = tuple(WALKS.values())
MANUAL_FILE = "Data_East_1992_Hook_English_Manual_1992_OCR_searchable_schematic_pages_45_to_67_are_cut_in_half.pdf"
MANUAL_SHA256 = "ae28a8ef7757f7cec4b73942aa9295c6cf9d0fa4a4070033a3566ba5c68612ad"
IPDB_SHA256 = "ab58c66d81483ef175510029d502da4592837b4eda7083337c7c393fa492cabb"
ACQUIRED = "2027-01-01T21:12:40Z"
DIMENSIONS = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement")

CABINET_SWITCHES = {*range(1, 8), 15, 16}
TWO_CONTACTS = {52, 53}
FLIP_SWNO = (15, 16)
SWITCH_ROLES = {1: "cabinet.tilt", 2: "cabinet.coin", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 11: "trough.position-3", 12: "trough.position-2", 13: "trough.position-1", 15: "flipper.lower.left.button", 16: "flipper.lower.right.button"}
SWITCH_TYPES = {"180-5057-00": "microswitch", "180-5064-00": "microswitch", "180-5054-00": "leaf"}
# The table's script has no line for 39 and 2 to 7, and it pulses other numbers for the bumpers.
NOT_IN_SCRIPT = {*range(2, 8), 15, 16, 39, 54, 55, 56}
LAMPS_NOT_IN_SCRIPT = {13, 17, 18, 19, 31, 38, 39}
# The addresses that the record held when it was imported; their numbers stay as aliases.
# The old definition also listed three flash lamps under lamp numbers of its own; the numbers stay as names of the flash lamps.
LEGACY_FLASH_LAMPS = {14: 114, 26: 92, 29: 95}
LEGACY = {"switch": set(spatial.SWITCH_IDS), "lamp": {*range(1, 17), *range(20, 31), *range(32, 49), *range(52, 65)}, "coil": {*range(1, 16), 22, *range(25, 33)}}
# The public address of each special coil: the PIA line of the CPU sheet through the table ssSolNo in s11.c.
SPECIAL = {"SP1": 19, "SP2": 18, "SP3": 20, "SP4": 17, "SP5": 21, "SP6": 22}
COIL_LABELS = {
	1: "Outhole", 2: "Trough Eject", 3: "Left VUK", 4: "Big Kick (Skill Shot Launch)", 5: "Drop Target Bank Reset", 6: "Power Scoop", 8: "Knocker", 15: "Laser Kick",
	17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 22: "Ramp Diverter",
}
FLASH_LABELS = {
	9: "Flash: Right Ramp, Amber", 12: "Flash: Right Ramp, Blue", 13: "Flash: Skull", 14: "Flash: Power Scoop",
	25: "Flash: Pirate Town", 26: "Flash: 2 and 3 Million", 27: "Flash: Left Ramp, Second and Fourth", 28: "Flash: Left Ramp, First and Third", 29: "Flash: Left VUK Arrow", 30: "Flash: Behind the Bumpers", 31: "Flash: Croc Clock and Right Ramp", 32: "Flash: Right Ramp, Red",
}
ASSEMBLIES = {1: "500-5082-00", 2: "500-5012-01", 3: "500-5472-00", 5: "500-5437-02", 6: "515-5468-00", 8: "500-5081-00", 15: "500-5080-00", 17: "500-5227-00", 18: "500-5227-00", 19: "500-5227-00", 20: "500-5226-00", 21: "500-5226-00", 22: "515-5596-00"}
COIL_PARTS = {1: "090-5005-00", 3: "090-5001-01", 5: "090-5001-02", 6: "090-5001-00", 15: "090-5001-01", 17: "090-5001-00", 18: "090-5001-00", 19: "090-5001-00", 20: "090-5001-02", 21: "090-5001-02", 22: "090-5015-00"}
# Side A at 50 V: a second transistor on the PPB board drives the coil.
HIGH_VOLTAGE = (3, 4, 6, 8)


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
	"""The ROM's names and wire codes by test and address, and the coils of each step of the games."""
	seen = load_json(ROOT / runtime.OUTPUTS[driver])["runtime"]["observations"]
	names: dict[str, dict[int, tuple[str, str]]] = {"switch": {}, "lamp": {}, "coil": {}}
	for frame in seen["diagnostic_snapshots"]:
		test, number = frame["label"].split(" test, address ")
		name, code = (part.strip() for part in frame["interpreted_text"].split("|"))
		names[test][int(number)] = (name, code)
	# The number of coin pulses is the one thing that the ROM sets have of their own.
	played = [item for name, run in seen["runs"].items() if "-walk-" not in name for item in run.get("named_action_observations", []) if not item["label"].startswith("the four coins")]
	return names, {item["label"]: item["transitioned_solenoid_addresses"] for item in played}


NAMES, PLAYED = readings("hook_408")


def rom(device: dict[str, Any], test: str, number: int) -> None:
	"""Put the ROM's own name beside the manual's. The font has one glyph for O and 0; after a figure it is a 0."""
	if number not in NAMES[test]:
		return
	name, code = NAMES[test][number]
	device["aliases"] += [{"namespace": "rom.diagnostic.name", "value": re.sub(r"(?<=\d)O+", lambda found: "0" * len(found[0]), name)}, {"namespace": "rom.diagnostic.wires", "value": code.rsplit(" ", 1)[0]}]
	device["provenance"]["source_refs"] += [ref for ref in ROM if ref not in device["provenance"]["source_refs"]]


def numbered(kind: str, number: int) -> list[dict[str, str]]:
	group = "solenoid" if kind == "coil" else kind
	spellings = lambda value: dict.fromkeys((str(value), f"{value:02}", f"{value:03}"))
	several = lambda: spellings(number)
	out = [{"namespace": f"pinmame.{group}", "value": value} for value in (several() if kind == "switch" and number > 0 else (str(number),))]
	return out + [{"namespace": f"vpe-legacy.{kind}", "value": value} for value in (several() if number in LEGACY.get(kind, ()) else ())] + [
		{"namespace": "vpe-legacy.lamp", "value": value} for value in (spellings(LEGACY_FLASH_LAMPS[number]) if kind == "coil" and number in LEGACY_FLASH_LAMPS else ())]


def inputs() -> list[dict[str, Any]]:
	printed = tables("switch-matrix.md")
	listed = {int(row["Address"]): row for row in printed["Switch list"]}
	trough = "The trough holds three balls, one on each of 11, 12 and 13."
	groove = "In the groove beside the shooter lane, below the three holes of the skill shot ramp. "
	extra = {
		2: "The contact of a fourth coin chute, which is an option.", 8: "The ROM has a name for a ticket dispenser at this address. The manual has no switch here.",
		10: "A ball that drains rests on it until output 1 lifts it into the trough.", 11: trough, 12: trough, 13: trough + " Output 2 ejects the ball at this end.",
		14: "A ball that waits for the plunger holds it closed.", 20: "The slanted target in front of the scoop.", 23: "The ROM answers with the laser kick, output 15, while that is lit.",
		29: groove + "Below the rear hole; its signs are the lamps 29 and 30.", 30: groove + "Below the middle hole; its signs are the lamps 27 and 28.", 31: groove + "The upper of the two switches of the front hole, whose signs are the lamps 25 and 26. In single-ball play output 4 answers it.",
		32: groove + "The lower of the two switches of the front hole, at the end of the groove, where the ball comes to rest. Output 4 answers it.",
		36: "A wire gate at the entrance of the left ramp, the Windcoaster.", 37: "On the left ramp behind its curve. The ROM counts the lap here.", 39: "At the entrance of the right ramp.", 40: "On the right ramp behind its curve.",
		47: "In the chute below the board, behind the hole in the skull. The ball rolls past it to the scoop.", 48: "A ball that rests in the scoop holds it closed until output 6 kicks it out.", 49: "A leaf switch behind the rubber of the wall between the right ramp and the shooter lane.",
		51: "A ball that rests in the hole at the left rear corner, the Clock Shop, holds it closed until output 3 lifts it out. " + "The list of switches gives 180-5064-00, the list of the kicker's parts 180-5063-00.",
		**{n: "The retained table pulses 33, 35 and 34 for its bumpers, which are the targets beside the skull. The manual and the ROM's switch test have the bumpers here." for n in (54, 55, 56)},
		**{n: "The slingshot has two leaf switches, which share the address." for n in TWO_CONTACTS},
	}
	out = []
	for number, cell in enumerate(printed["Switch matrix"], 1):
		if int(cell["Address"]) != number:
			raise ValueError("the switch matrix is out of order")
		name, row = cell["Printed name"], listed.get(number)
		used = row is not None and row["Printed name"] != "Not Used"
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"Unused Switch {number}" if not used else {15: "Left Flipper Button (copy of 84)", 16: "Right Flipper Button (copy of 82)"}.get(number, name)
		notes = [f"The matrix prints '{name}'" + (f", the list '{row['Printed name']}'." if row else ", the list 'Not Used' for 57 to 64.")]
		device: dict[str, Any] = {
			"id": spatial.device_id(("switch", number)), "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("switch", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, S11_C, *((SCRIPT,) if used and number not in NOT_IN_SCRIPT else ())),
			"wiring": {"board": "CPU Board", "driver_transistor": column["Transistor"], "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in SWITCH_ROLES:
			device["roles"] = [SWITCH_ROLES[number]]
		if number in extra:
			notes.append(extra[number])
		device["physical"] = {"notes": ""}
		if used:
			device["normally_closed"] = False
			notes.append("The contact rests open: with no address set the ROM's switch test shows NONE, and public 1 is the closed contact.")
			if row["Part number"] not in ("See Cabinet", "-"):
				device["physical"]["part_number"] = row["Part number"]
				if row["Part number"] in SWITCH_TYPES:
					device["physical"]["switch_type"] = SWITCH_TYPES[row["Part number"]]
			device["physical"]["quantity"] = 2 if number in TWO_CONTACTS else 1
		if number in FLIP_SWNO:
			button = {15: 84, 16: 82}[number]
			notes.append(f"PinMAME copies {button}, the cabinet button, to this address at every update (FLIP1516 in degames.c). Write {button}, never this address. The machine has no switch at the end of a flipper's stroke: PDF page 82 draws this contact on the flipper board.")
			device["provenance"]["source_refs"] += [GAMES, CORE_C]
		if not used:
			device["spatial"] = nowhere("unused", MANUAL, *ROM)
		elif number in CABINET_SWITCHES:
			device["physical"]["location"] = "coin door" if number in (2, 4, 5, 6, 7) else "cabinet"
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		if number in (11, 12, 13):
			device["initial_active"] = True
		device["physical"]["notes"] = " ".join(notes)
		rom(device, "switch", number)
		out.append(device)
	gate = "CPU sheet 1 pulls the line up and gates it with the interrupt, so that the PIA input changes at every interrupt only while the contact is closed. s11.c does that for public 0. Both lines have the same gate."
	for number, name, label, text in (
		(-7, "service-step", "Step Button", "The manual calls it STEP. It is pressed for a moment: public 1 is the pressed button, and its contact rests open. It is on CN14-3."),
		(-6, "service-forward-reverse", "Forward/Reverse Button", "The manual calls it FORWARD/REVERSE. It stays where it is put: public 0 is FORWARD, button up, where Step opens the audits and adjustments; public 1 is REVERSE, button down, where Step opens the diagnostics, as in the walks. The contact is closed in FORWARD. It is on CN14-4. " + gate),
	):
		out.append({
			"id": f"switch.{name}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("switch", number), "availability": "used", "roles": ["service.advance" if number == -7 else "service.diagnostic"], "normally_closed": number == -6,
			"physical": {"location": "coin door", "switch_type": "button", "quantity": 1, "notes": text}, "provenance": prov(MANUAL, S11_H, S11_C, *ROM), "spatial": nowhere("cabinet_or_service", MANUAL),
		})
	out += flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)", core_refs=(GAMES, CORE_H, CORE_C), button_refs=(MANUAL, SCRIPT, VPM_DE_LIBRARY_SOURCE, *ROM),
		button_notes={side: f"The {side} cabinet flipper button. The ROM's switch test shows it as switch {number}. The cabinet diagram draws its contact open." for side, number in (("left", 15), ("right", 16))},
		button_normally_closed=False, unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,),
	)
	out.append({
		"id": "dip.jumper-j8", "label": "Jumper J8", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": numbered("dip", 0), "availability": "used", "provenance": prov(MANUAL, S11_C),
		"physical": {"quantity": 1, "location": "CPU board in the backbox", "notes": "A jumper, not a switch. CPU sheet 2 draws it between PA7 of the PIA at 11B and ground, with a pull-up of 4.7K. The manual's jumper table lists it as installed for this game: value 0, PinMAME's default."},
		"spatial": nowhere("dip_switch", MANUAL, S11_C),
	})
	return out


def lamps() -> list[dict[str, Any]]:
	printed, out = tables("lamp-matrix.md"), []
	value = "The manual and the ROM's lamp test disagree about the value, not about the lamp; the ROM's name is among the aliases. "
	extra = {
		21: "Two bulbs: one at the left return lane, one at the target in front of the scoop.", 40: "Three bulbs: one under a yellow cap at the entrance of the left ramp, and two inside the skull, at its rear and its front.",
		38: "The left eye of the skull. The retained table has the eyes swapped.", 39: "The right eye of the skull. The retained table has the eyes swapped.", 48: value, 61: value + "The insert says SKULL 20 MIL.", 58: value + "The insert says 5 MIL.",
		62: value + "The insert says MAX X.", 63: "The matrix and the insert say BANGERANG.", 13: "The retained table lights another lamp with this address.",
		**{n: "One of the three small lamps in the mirrored back panel, which show the lit lanes at the rear because the lanes are hard to see." for n in (17, 18, 19)},
	}
	for number, (cell, row) in enumerate(zip(printed["Lamp matrix"], printed["Lamp list"], strict=True), 1):
		if int(cell["Address"]) != number or int(row["Address"]) != number:
			raise ValueError("the lamp tables are out of order")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = {31: "Start Button", 48: "Skull 20 Million Arrow", 58: "5 Million", 61: "Skull 20 Million", 62: "Max X Value"}.get(number, cell["Printed name"])
		notes = [f"The matrix prints '{cell['Printed name']}', the list '{row['Printed name']}'.", *((extra[number].strip(),) if number in extra else ())]
		place = "start button in the cabinet" if number == 31 else "mirrored back panel" if number in (17, 18, 19) else "Pirate Town, above the drop targets" if number in (49, 50, 51) else "skull" if number in (38, 39) else "entrance of the left ramp and skull" if number == 40 \
			else "above the entrance of the right ramp" if number == 53 else "sign beside the shooter lane" if 25 <= number <= 30 else "bumper cap" if number in spatial.BUMPERS else "playfield"
		device: dict[str, Any] = {
			"id": spatial.device_id(("lamp", number)), "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number}, "aliases": numbered("lamp", number), "availability": "used",
			"provenance": prov(MANUAL, *((PHOTOS,) if number in extra else ()), *((SCRIPT,) if number not in LAMPS_NOT_IN_SCRIPT else ())), "physical": {"quantity": {21: 2, 40: 3}.get(number, 1), "location": place, "notes": " ".join(notes)},
			"wiring": {"board": "CPU Board", "driver_transistor": f"{column['Transistor']} / {line['Transistor']}", "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number == 31:
			device["roles"] = ["cabinet.start-button-lamp"]
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		rom(device, "lamp", number)
		out.append(device)
	return out


def _coil(number: int, label: str, kind: str, notes: str, wiring: dict[str, Any] | None = None, refs: tuple[str, ...] = (MANUAL,), **physical: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": spatial.device_id(("solenoid", number)), "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": number}, "aliases": numbered("coil", number), "availability": "used",
		"provenance": prov(*refs, S11_C), "physical": {**physical, "notes": notes},
	}
	if wiring:
		device["wiring"] = wiring
	rom(device, "coil", number)
	return device


def solenoids() -> list[dict[str, Any]]:
	printed, out = tables("coils-and-flashers.md"), []
	relay = "Output 10 switches relay K1, which gives the power either to the coils or to the flash lamps of drives 1 to 8. PinMAME publishes the flash lamps 24 higher."
	behind = "Insert is the lamp panel behind the backglass. "
	places = {
		1: "The other two light the plastic model of Pirate Town from below.", 2: "The other two stand beside the lamps 6 and 5.", 3: "The other two stand below the second and the fourth of the four round windows beside the left ramp.",
		4: "The other two stand below the first and the third of the four round windows beside the left ramp.",
		5: "One stands beside lamp 16. The manual's pages count two on the playfield, its location drawing has one, and the ROM's coil test says '2-INSERT 3-PLFD', which would be five bulbs in all; the quantity is the manual's.",
		6: "The other two stand below the oval window behind the bumpers.", 7: "One stands beside lamp 15, one at the right ramp in the rear corner. The ROM's coil test says '2-INSERT 2-RAMP'.", 8: "The other two stand below the two red round windows at the entrance of the right ramp.",
	}
	boosted = {row["Drive"]: row for row in printed["The 50 V transistors"]}
	for row in printed["Drives 1 to 8"]:
		number, public = int(row["Drive"]), int(row["Drive"]) + 24
		drive = {"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 7:
			unfitted = _coil(7, "Unfitted Ticket Dispenser", "virtual", f"The manual calls the load of this side optional ({row['A wire']}, PPB {row['A connector']}). The ROM's coil test names it and fires nothing at this step. The address still shows the state of drive 7 while relay K1 is off.")
			unfitted.update(availability="unused", spatial=nowhere("virtual", MANUAL, *ROM))
			out.append(unfitted)
		else:
			power = {"power_wire": "BRN", "power_connection": "PPB J6-1/2/3", "nominal_voltage_v": 32, "voltage_type": "dc"}
			high = number in HIGH_VOLTAGE
			if high != (row["Drive"] in boosted):
				raise ValueError(f"drive {number}: the excerpt has another voltage")
			if high:
				power = {"power_wire": "YEL-VIO", "power_connection": "PPB J7-8/9", "nominal_voltage_v": 50, "voltage_type": "dc"}
				drive = {**drive, "driver_transistor": f"{row['Transistor']} / PPB {boosted[row['Drive']]['Transistor']}"}
			notes = f"Side A of drive {number}, coil {row['A coil type']}; the diagram calls it {row['A coil']}. {relay}"
			device = _coil(number, COIL_LABELS[number], "coil", notes, {**drive, "control_connection": f"{drive['control_connection']}, side A", "drive_wire": row["A wire"], "drive_connection": f"PPB {row['A connector']}", **power}, (MANUAL, SCRIPT), quantity=1,
				**({"part_number": COIL_PARTS[number]} if number in COIL_PARTS else {}), **({"assembly_part_number": ASSEMBLIES[number]} if number in ASSEMBLIES else {}))
			if number == 8:
				device["roles"] = ["cabinet.knocker"]
				device["physical"]["location"] = "cabinet"
				device["physical"]["notes"] += " Photographs of three machines show it on the floor of the cabinet."
				device["provenance"]["source_refs"].append(PHOTOS)
				device["spatial"] = nowhere("cabinet_or_service", PHOTOS)
			out.append(device)
		lit = {**drive, "driver_transistor": row["Transistor"], "control_connection": f"{drive['control_connection']}, side B", "drive_wire": row["B wire"], "drive_connection": f"PPB {row['B connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"}
		out.append(_coil(public, FLASH_LABELS[public], "flasher", f"Side B of drive {number}. Four bulbs: {row['B bulbs']}; types {row['B bulb types']}. {behind}{places[number]} {relay}", lit, (MANUAL, SCRIPT, PHOTOS) if number != 8 else (MANUAL, PHOTOS), quantity=4, location="playfield and backbox"))
	windows = {
		9: "The other two stand below the two amber round windows at the entrance of the right ramp.", 12: "The other two stand below the two blue round windows at the entrance of the right ramp.",
		13: "The other three are inside the skull; the location drawing prints them as 1B by mistake.", 14: "The fourth stands in the hole beside the scoop.",
	}
	for row in printed["Flash lamps of their own drives"]:
		number = int(row["Drive"])
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"Four bulbs: {row['Bulbs']}; types {row['Bulb types']}. {behind}{windows[number]} Their power comes through the contact of relay K1 that also feeds the flash lamps 25 to 32, and the ROM's coil test turns output 10 on for them too.",
			{"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}", "drive_connection": f"PPB {row['PPB connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT, PHOTOS), quantity=4, location="playfield and backbox"))
	for row in printed["Relays and the laser kick"]:
		number = int(row["Drive"])
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 10:
			device = _coil(10, "Left/Right Relay K1", "relay", "Off: drives 1 to 8 work the coils, which PinMAME publishes at 1 to 8. On: they light the flash lamps, at 25 to 32. The ROM's coil test has no entry for it and turns it on for every flash lamp. CPU sheet 3 has the line on CN12-3, the other pages on CN12-2.", wiring, quantity=1, location="PPB board in the backbox")
			device["provenance"]["source_refs"] += ROM
			device["spatial"] = nowhere("internal_nonvisual", MANUAL)
		elif number == 11:
			device = _coil(11, "General Illumination", "gi", "The relay is on the power supply board and opens the strings: output 11 on means dark, and the table's script does the same. All strings switch together, 6.3 VAC. "
				"The quantity counts the sockets that are placed: 20 in holes of the board. More bulbs stand on the playfield that no source places, and the strings also light the backbox and the coin door. Two of them stand under the tree in the circular ramp, by its designer's account at the Internet Pinball Database.",
				wiring, (MANUAL, SCRIPT, PHOTOS, IPDB), quantity=len(spatial.ILLUMINATION), location="playfield, backbox and coin door")
		elif number == 15:
			device = _coil(15, COIL_LABELS[15], "coil", "Coil 23-800. The kickback in front of the left outlane's rollover 23. Relay K1 does not switch its power. PDF page 50 has WHT-BRN between the boards, page 51 WHT-VIO.",
				{**wiring, "board": "CPU Board / PPB Board", "driver_transistor": "Q24 / PPB Q4", "drive_wire": "BRN-VIO", "drive_connection": "PPB J8-4", "power_wire": "VIO-YEL", "power_connection": "PPB J7-3", "nominal_voltage_v": 50, "voltage_type": "dc"}, (MANUAL, SCRIPT, *ROM), quantity=1, part_number=COIL_PARTS[15], assembly_part_number=ASSEMBLIES[15])
		else:
			device = _coil(16, "Unfitted Coil 16", "virtual", "The manual prints 'NO COIL AT THIS LOCATION'. The ROM's coil test says NOT USED and pulses the drive at this step all the same.")
			device.update(availability="unused", spatial=nowhere("virtual", MANUAL, *ROM))
		out.append(device)
	pia = {row["Drive"]: row["Source"] for row in printed["Where the CPU drives the special coils"]}
	table = {row["Coil"].split("(")[0].strip(): row for row in printed["Auxiliary solenoids"]}
	for row in printed["Special coils"]:
		number, listed = SPECIAL[row["Drive"]], table[row["Coil"]]
		if int(listed["Table number"]) != number or any(listed[key] != row[key] for key in ("Wire", "CPU connector", "Transistor", "Coil type")):
			raise ValueError(f"{row['Coil']}: the two tables of the manual differ")
		notes = (f"The wiring diagram calls it {row['Drive']}, coil {row['Coil type']}. The CPU drives {row['Transistor']} from {pia[row['Drive']]}, and ssSolNo in s11.c publishes that line at {number}, which is also the number in the manual's table of auxiliary solenoids and in the ROM's coil test. The CPU fires it itself, also in play.")
		if number == 22:
			notes += " It turns the flat gate 535-6082-00 through a crank arm; a spring turns it back. PDF page 53 draws the coil on the line of the right slingshot and prints no wire for it, and page 50 prints WHT-BLU; the ROM's coil test has BLU-BLK, as page 32 does."
		device = _coil(number, COIL_LABELS[number], "coil", notes, {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Wire"], "control_connection": f"CPU {row['CPU connector']}", "power_wire": "RED", "power_connection": "Power Supply CN3-6", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT, *ROM) if number == 22 else (MANUAL, *ROM), quantity=1, part_number=COIL_PARTS[number], assembly_part_number=ASSEMBLIES[number])
		device["aliases"].append({"namespace": "manual.address", "value": row["Drive"]})
		out.append(device)
	out += port_b()
	game_on = _coil(23, "Game On", "control_signal", "The CPU's enable for the flippers and the special coils. It is on while a ball is in play.", refs=(S11_H, CORE_C, *ROM))
	game_on["spatial"] = nowhere("internal_nonvisual", S11_H)
	out.append(game_on)
	flippers = {row["Flipper"]: row for row in printed["Flippers"]}
	for number in range(45, 49):
		side, phase = "Right" if number < 47 else "Left", "Power" if number % 2 else "Hold"
		row = flippers[f"{side} Flipper"]
		device = _coil(number, f"{side} Flipper {phase} (made by PinMAME)", "virtual", f"PinMAME makes this state from the {side.lower()} button while 23 is on. The machine has one coil {row['Coil type']} for the {side.lower()} flipper, which the cabinet button switches through the flipper board; the CPU only closes the ground relay. Do not count the address as another coil.", refs=(CORE_C, MANUAL, VPM_DE_LIBRARY_SOURCE, *ROM))
		device["spatial"] = nowhere("virtual", CORE_C, MANUAL)
		out.append(device)
	for number in sorted(set(range(1, 51)) - {item["binding"]["device"] for item in out}):
		device = _coil(number, f"Unused Solenoid {number}", "virtual", {49: "PinMAME's ball simulator has a shooter here. The machine has a plunger that the player pulls.", 24: "No game device: the platform has no drive behind this address. The retained table's callback for it never runs."}.get(number, "No game device: the platform has no drive behind this address."), refs=(CORE_H, CORE_C))
		device.update(availability="unused", spatial=nowhere("virtual", CORE_C))
		out.append(device)
	return sorted(out, key=lambda item: item["binding"]["device"])


def port_b() -> list[dict[str, Any]]:
	"""Port B of the PIA at 11B, which PinMAME publishes inverted at 37 to 44, and the chase lights on its first three lines."""
	pins = {line: (9, 8, 7, 5, 4, 3, 2, 1)[line - 37] for line in range(37, 45)}
	wires = {1: ("BLU-BRN", "ORG-BRN", "CN2-1/2"), 2: ("BLU-RED", "ORG-RED", "CN2-3/4"), 3: ("BLU-ORN", "ORG-BLK", "CN2-6/7")}
	out = []
	for phase, (source, drive, connector) in wires.items():
		line = 36 + phase
		device = _coil(line, f"Chase Line {phase} (PIA source)", "virtual", f"PB{phase - 1} of the PIA at 11B, inverted by s11.c. It leaves the CPU board on CN3-{pins[line]}, {source}, and is input {phase} of the light chaser board 520-5054-01. {line + 14} is its copy and stands for the lamps; use that one.", refs=(MANUAL, GAMES, *ROM))
		device["spatial"] = nowhere("virtual", MANUAL, S11_C)
		lamp = _coil(line + 14, f"Chase Lights, Phase {phase}", "lamp", f"Every third bulb of the red tube along the circular ramp. PinMAME publishes {line} a second time here (trek_getSol in degames.c). The ROM's test RUNNING LIGHTS lights the phases 1, 2 and 3 in turn, and in play they chase. No page prints how many bulbs the tube holds.",
			{"board": "Light Chaser Board 520-5054-01", "control_wire": source, "control_connection": f"CPU CN3-{pins[line]}", "drive_wire": drive, "drive_connection": connector, "power_wire": "GRY-WHT", "power_connection": "Power Supply CN6-3", "nominal_voltage_v": 12, "voltage_type": "dc"}, (MANUAL, GAMES, *ROM), part_number="500-5434-02", location="tube along the circular ramp")
		out += [device, lamp]
	for line in range(40, 45):
		text = f"PB{line - 37} of the PIA at 11B, CN3-{pins[line]}, where the manual's backbox wiring diagram prints N.U.: nothing is connected. "
		text += "The ROM pulses it five or six times after the coins, a coin meter's pulse, and once at the reset." if line == 44 else "Its only pulse, 15 ms long, comes at the reset, when the port starts at 0 and PinMAME inverts it."
		device = _coil(line, f"Unconnected PIA Line {line}", "virtual", text, refs=(MANUAL, *ROM))
		device.update(availability="unused", spatial=nowhere("virtual", MANUAL, S11_C))
		out.append(device)
	return out


def _kicks(step: str, *wanted: int) -> None:
	"""A mechanism's text may only claim coils that the evidence of all three ROMs holds."""
	for driver in WALKS:
		if not set(wanted) <= set(readings(driver)[1][step]):
			raise ValueError(f"{driver}: the run does not show {wanted} at '{step}'")


def mechanisms(devices: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	_kicks("the ROM serves the first ball", 2)
	_kicks("the first ball is locked in the upper left hole, switch 51", 2)
	_kicks("the second ball falls into the top hole, which is not lit, switch 29", 3)
	_kicks("multiball: the ROM serves the third ball", 2)
	_kicks("multiball: the third ball leaves switch 31", 3)
	# The times and the lit holes that the texts below name, as measured in every run.
	for label, *coils in (
		("timing: the start button, switch 3: 23 and 2 after 2.7 to 2.8 seconds (18 runs)", 2, 23), ("timing: the first ball is locked in the upper left hole, switch 51: 2 after 2.2 to 2.3 seconds (12 runs)", 2),
		("timing: single-ball play: the upper switch of the front hole, switch 31: 4 after 0.5 to 0.6 seconds (6 runs)", 4), ("timing: single-ball play: the lower switch of the front hole, switch 32: 4 after 0.5 seconds (6 runs)", 4),
		("timing: single-ball play: the upper left hole without a lock, switch 51: 3 after 0.3 to 0.4 seconds (6 runs)", 3), ("timing: three balls in play: a ball in the upper left hole, switch 51: 3 after 0.3 to 0.4 seconds (6 runs)", 3),
		("timing: the second ball falls through a hole that is not lit, switch 29: 3 after 1.1 seconds (6 runs)", 3), ("timing: the second ball has fallen through a lit hole and reaches the front end, switch 31: 2 after 0.5 seconds (6 runs)", 2),
		("timing: the third ball has fallen through the lit hole, three-ball multiball starts, switch 31: 3 after 6.6 seconds (4 runs)", 3), ("timing: the third ball has fallen through a hole that is not lit, switch 31: 3 after 0.4 seconds (2 runs)", 3),
		("timing: two-ball play, a ball locked again: another ball crosses the left ramp, switch 37: 22 after 0.4 seconds (6 runs)", 22), ("timing: after that a ball crosses the right ramp, switch 40: 3 after 0.3 seconds (6 runs)", 3),
		("timing: a ball rolls into the scoop from the front, switch 48: 6 after 2.1 to 3.7 seconds (6 runs)", 6), ("timing: a ball reaches the scoop through the skull, switch 48: 6 after 1.1 to 1.2 seconds (6 runs)", 6),
		("timing: the fourth drop target falls, switch 28: 5 after 1.8 seconds (6 runs)", 5),
		("lit holes, first ball: lamp 28 (12 runs)",), ("lit holes, second ball: lamp 25, lamp 27 (12 runs)",), ("lit holes, third ball: lamp 27 (2 runs)",), ("lit holes, third ball: lamp 29 (4 runs)",),
		("lit holes, two-ball play with a ball locked again, after the left ramp: lamp 25, lamp 27, lamp 29 (6 runs)",),
	):
		_kicks(label, *coils)
	_kicks("the ROM resets the bank", 5)
	_kicks("left ramp switch 37, after the skill shot", 22)
	for step, coil in (("a ball rests on the upper switch 31 of the first hole", 4), ("a ball rests on the lower switch 32 of the first hole", 4), ("a ball rests in the upper left hole, switch 51, without a lock", 3), ("a ball rolls into the left outlane, switch 23", 15)):
		_kicks(f"single-ball play: {step}", coil)
	for step, coil in (("a ball rolls into the scoop from the front, switch 48", 6), ("that ball rolls into the scoop, switch 48", 6), ("left turbo bumper switch 54", 17), ("center turbo bumper switch 55", 18), ("right turbo bumper switch 56", 19), ("left slingshot switch 52", 20), ("right slingshot switch 53", 21)):
		_kicks(step, coil)
	rows = [
		("trough", "Outhole and Trough", "kicker", (1, 2), (10, 11, 12, 13, 14), "500-5190-09",
			"Three balls. A ball that drains rests on the outhole switch 10, and output 1 throws it into the trough, where the balls rest on 11, 12 and 13 from left to right. Output 2 ejects the ball at the right end into the shooter lane, 14. In the runs 2 comes about 2.8 seconds after the start button and about 2.3 seconds after a ball is locked."),
		("skill-shot", "Skill Shot", "kicker", (4,), (29, 30, 31, 32), None,
			"The plunged ball rolls up the shooter lane ramp 515-5520-00, which has three holes, and falls through one of them into a groove in the board: onto 29 at the rear hole, 30 at the middle one, 31 at the front one. Each hole has two signs, front to rear: SKILL SHOT, lamps 26, 28 and 30, shows the lit hole for the first ball, and MULTIBALL, lamps 25, 27 and 29, the lit holes on the way to multiball. The ball rolls down the groove to its front end and rests on 32, and output 4, the Big Kick, sends it back up into play: in single-ball play about half a second after 31 or 32 closes."),
		("left-vuk", "Clock Shop, Left Vertical Kicker", "kicker", (3,), (51,), ASSEMBLIES[3],
			"The hole in the left rear corner, which is the lock too. A ball in it rests on 51. Without a lock output 3 lifts it into a wire ramp after about 0.35 seconds, and in three-ball play too. With the lock lit, which takes nine targets, the ball stays, and the ROM serves another one with 2. In the runs output 3 releases the locked ball about 1.1 seconds after the second ball has missed the lit holes of the skill shot. After the third ball it releases it in any case: 6.6 seconds after 31 when that ball made the lit hole and multiball starts, 0.4 seconds after it when the ball missed."),
		("power-scoop", "Skull and Power Scoop", "kicker", (6,), (47, 48), ASSEMBLIES[6],
			"Two ways into one scoop at the right edge. From the front the ball rolls into it over the playfield. Through the hole in the mouth of the skull it falls below the board, and a chute leads it past 47 to the scoop. It rests on 48, and output 6 kicks it out: in the runs 2.1 to 3.7 seconds later, and about 1.2 seconds later when it came through the skull."),
		("drop-targets", "Pirate Town Drop Targets", "drop_target_bank", (5,), (25, 26, 27, 28), ASSEMBLIES[5],
			"One bank of four at the left edge, 25 at the rear. Each switch stays closed while its target is down. When all four are down output 5 lifts them: in the runs about 1.8 seconds later. The bank collects what Pirate Town shows on the lamps 49, 50 and 51."),
		("laser-kick", "Laser Kick", "kicker", (15,), (23,), ASSEMBLIES[15], "A kickback in the left outlane. While it is lit, lamp 20, output 15 answers the rollover 23 at once and shoots the ball back up the lane."),
		("diverter", "Ramp Diverter", "diverter", (22,), (), ASSEMBLIES[22],
			"A flat gate on a shaft that rises through the board between the scoop and the right return lane. A coil below the board turns it through a crank arm, and a spring turns it back. In the runs the ROM fires it only once: in two-ball play, with one ball locked again in the left hole, about 0.4 seconds after the other ball has crossed the left ramp, 37. Then the MULTIBALL signs 25, 27 and 29 blink at all three holes. It fits the manual: in two-ball play the left lock, a ramp and then the lit hole bring three-ball play. "
			"The retained table opens its diverter with the same output, so that the ball of a ramp goes to the shooter lane's side for the next stage of multiball, and closes it again after 1.45 seconds. Nothing reports the gate's position."),
		("left-ramp", "Windcoaster Ramp", "other", (), (36, 37), "515-5522-00", "The left ramp, which leads into the circular plastic ramp around the tree. A gate at its entrance works 36; 37 is behind the curve. Every lap in a row raises the value, lamps 1 to 6."),
		("right-ramp", "Clock Ramp", "other", (), (39, 40), "515-5519-00", "The right ramp. 39 is at its entrance, 40 behind the curve. Two shots, AM and PM, lamps 7 and 8, light it and the Clock Shop."),
		("chase-lights", "Chase Lights", "other", (51, 52, 53), (), "500-5434-02", "A red tube along the circular ramp with three circuits of 12 V bulbs on a board of its own in the backbox. The CPU lights the circuits in turn, so that the light runs along the ramp."),
		("nine-targets", "Three Target Banks", "other", (), (33, 34, 35, 41, 42, 43, 44, 45, 46), "500-5384-01", "Nine stand-up targets in three banks with no coil: 41 to 43 on the left and 33 to 35 on the right side of the skull, 44 to 46 beside the left bumper. Each lights the lamp of its number, and all nine light the lock."),
		("turbo-bumpers", "Turbo Bumpers", "kicker", (17, 18, 19), (54, 55, 56), ASSEMBLIES[17], "Three bumpers: left, center and right are 54, 55 and 56, the center one in front. The CPU answers with 17, 18 and 19. The retained table uses the numbers of other switches."),
		("slingshots", "Slingshots", "kicker", (20, 21), (52, 53), ASSEMBLIES[20], "Two slingshots, each with two leaf switches on one address and one coil. Switch 52 is answered by output 20, the left one, and switch 53 by output 21, the right one."),
		("flippers", "Flippers", "other", (), (84, 82), "500-5177-71", "Two flippers, left 500-5177-72 and right 500-5177-71. Each cabinet button switches its coil through the flipper board; the CPU only closes the ground relay, public 23. Write 84 and 82. They appear at 47/48 and 45/46 while 23 is on."),
	]
	return [{
		"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": [devices["pinmame.output.solenoid", n] for n in coils], "sensors": [devices["pinmame.input.switch", n] for n in switches],
		"behavior": behavior, **({"assembly_part_number": part} if part else {}), "provenance": prov(MANUAL, SCRIPT, PHOTOS, *ROM),
	} for name, label, kind, coils, switches, part, behavior in rows]


def excerpt(name: str, locator: str) -> dict[str, Any]:
	return {"id": f"excerpt.{SLUG}.{name}", "path": (EXCERPTS / f"{name}.md").as_posix(), "sha256": sha(ROOT / EXCERPTS / f"{name}.md"), "locator": locator, "method": "manual", "transcribed_by": "project curator", "reviewed": True}


def pinmame_sources() -> list[dict[str, Any]]:
	pinned = lambda name, filename, locator: {"id": name, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{PIN}/src/wpc/{filename}", "revision": PIN, "sha256": PIN_FILES[filename], "locator": locator, "license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PIN, "locator": "PinmameGetGames; hook_408 and its clones hook_400, hook_401, hook_401p, hook_404, hook_500, hook_501, hook_e406 and hook_f401", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		pinned(GAMES, "degames.c", "FLIP1516 (88), de_128x16DMD (106-108), trek_getSol and trekGameData (556-569), hook (635-711)"),
		pinned(CORE_H, "core.h", "FLIP_SWNO, GEN_DEDMD16, CORE_FIRSTSSSOL 17, the output ranges and the flipper column"),
		pinned(CORE_C, "core.c", "core_updateSw: the copy of the flipper buttons and the states 45 to 48; core_getSol"),
		pinned(S11_C, "s11.c", "setSSSol with ssSolNo (537-556), updsol (558-575), the PIA lines of the special coils (618-623), pia2a_r (372), pia2b_w (392-410)"),
		pinned(S11_H, "s11.h", "DE_COMPORTS (30-42), the game-on output and the two diagnostic buttons"),
	]


def sources() -> list[dict[str, Any]]:
	table, folder = spatial.GAME.table, f"external:pinmame-vpx-sources/{spatial.GAME.table.folder.as_posix()}"
	author = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Javier, and the authors credited in the table"}
	return [
		*pinmame_sources(),
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1233/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "source_id": "1233", "acquired_at": ACQUIRED,
			"locator": f"external:pinmame-manuals/by-machine/{ID}/ipdb-1233/{MANUAL_FILE}; 95 pages", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				excerpt("switch-matrix", "PDF pages 28 and 29"), excerpt("lamp-matrix", "PDF pages 30 and 31"), excerpt("coils-and-flashers", "PDF pages 32, 33, 49 to 54, 65, 66 and 82"),
				excerpt("cpu-jumpers-and-cabinet", "PDF pages 2, 34, 46, 61 and 63"), excerpt("parts-and-assemblies", "PDF pages 35 to 37 and 39 to 45"), excerpt("rules", "PDF pages 8 to 10"), excerpt("chase-lights", "PDF pages 37, 49, 50, 63 and 93"),
			]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1233", "sha256": IPDB_SHA256, "source_id": "1233", "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"locator": "Machine 1233, Hook, Data East, January 30, 1992, model 500-5519-01, DataEast/Sega Version 3, 6,705 units; two flippers, three bumpers, two slingshots, ten stand-up targets, one bank of four drop targets, one vertical kicker, one scoop. The notes report the prototypes with a spinning disc behind the backglass and the two lamps under the tree. The title, the year and the parts agree with the manual."},
		*({"id": source, "kind": "runtime_scenario", "uri": "internal:" + runtime.OUTPUTS[driver].as_posix(), "sha256": sha(ROOT / runtime.OUTPUTS[driver]), "revision": PIN, "license": "NOASSERTION", "attribution": "Recorded with the pinned PinMAME and a ROM of the project's library",
			"locator": f"Two walks through the service tests, two played games, two runs with the kickers and two of the way to multiball of {driver}, each from a new state directory. The raw runs are at external:pinmame-review-artifacts/{runtime.FOLDER}, manifest {runtime.FOLDER_MANIFEST}."} for driver, source in WALKS.items()),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename.replace(' ', '%20')}", "sha256": table.sha256, "original_filename": table.filename, "known_working": True, "acquired_at": ACQUIRED, "locator": "Version 1.0, 952 x 2162 units", **author},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/extracted-vpxtool/script.vbs", "sha256": table.script_sha256, "known_working": True, "acquired_at": ACQUIRED, "locator": "The table's script", **author, "excerpts": [excerpt("script-bindings", "lines 696-746, 844-886, 1200-1210, 1511-1785 and 1838-1911")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": f"{folder}/extracted-vpxtool/manifest.json", "sha256": table.manifest_sha256, "acquired_at": ACQUIRED, "locator": f"vpxtool v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes; tools/build_external_evidence_manifest.py recomputes the manifest", **author},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256, "original_filename": "de.vbs", "acquired_at": "2026-09-25T23:32:01Z", "locator": f"The library that the script loads; core.vbs beside it has the SHA-256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "VPinMAME script library maintainers", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62 and 94; core.vbs lines 2862-2865; script.vbs lines 696, 715-716 and 1200-1210")]},
		{"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{spatial.GAME.picture_folders[0][1].as_posix()}", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": ACQUIRED, "locator": "Photographs of bare boards, of undersides and of whole machines. The digest is that of the folder's manifest; sources.json gives every picture's address", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "Pinside members and the contributors of the Internet Pinball Database", "excerpts": [excerpt("spatial-method", "How the places were measured")]},
	]


SHARED = "GEN_DEDMD16, the 128x16 display, FLIP1516, the DE2S sound board and the three custom outputs of the chase lights"
SAME = "Its service tests name every address as 4.08 does, and the same games fire the same coils."


def drivers() -> list[dict[str, Any]]:
	row = lambda name, title, notes, year="1992", **more: {"id": name, "description": f"Hook ({title})", "year": year, "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical", "variant_notes": f"{notes} It shares {SHARED}.", **({} if name == "hook_408" else {"clone_of": "hook_408"})}
	return [
		row("hook_400", "4.01, Display 4.00", "Firmware 4.01 with display ROM 4.00. PinMAME has no CPU ROM older than 4.01."),
		row("hook_401", "4.01", f"Firmware 4.01 with display ROM 4.01. {SAME}"),
		row("hook_401p", "4.01 with Prototype Sound", "Firmware 4.01 with the three sound ROMs of a prototype. The Internet Pinball Database has a prototype with a spinning disc behind the hologram on the backglass and says that its ROMs lack some sounds; the playfield is the same."),
		row("hook_404", "4.04", f"Firmware 4.04 with display ROM 4.01. {SAME}"),
		row("hook_408", "4.08", "Firmware 4.08 with display ROM 4.01."),
		row("hook_500", "5.00 unofficial MOD", "An owner's modification of 2016 of the CPU and the display ROM, for the same machine.", year="2016"),
		row("hook_501", "5.01 unofficial MOD", "An owner's modification of 2018 of the CPU ROM, with the display ROM of 5.00, for the same machine.", year="2018"),
		row("hook_e406", "4.06 English", "Firmware 4.06 in English with display ROM 4.01."),
		row("hook_f401", "4.01, French Display 4.01", "Firmware 4.01 with a display ROM in French."),
	]


def build_machine() -> dict[str, Any]:
	first, *others = (readings(driver) for driver in WALKS)
	if any(other != first for other in others):
		raise ValueError("the evidence of the ROMs differs")
	ins, outs = inputs(), lamps() + solenoids()
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in ins + outs}
	output = lambda number: devices["pinmame.output.solenoid", number]
	relay = [{"id": f"relationship.relay-k1-{n}", "kind": "relay_gated", "source": output(10), "destination": output(n), "provenance": prov(MANUAL, S11_C, *ROM)} for n in (9, 12, 13, 14, *range(25, 33))]
	chase = [{"id": f"mirrors.chase-{n}", "kind": "direct", "source": output(36 + n), "destination": output(50 + n), "provenance": prov(GAMES, *ROM)} for n in (1, 2, 3)]
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": ID, "name": "Hook", "manufacturer": "Data East", "year": 1992, "kind": "physical_pinball", "model_number": "500-5519-01", "ipdb_id": 1233, "opdb_id": "G42EQ-MJYpj"},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x2000", "inversion_applied_by_emulator": True},
		# The spatial report's blockers name every device that keeps this open.
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {name: "observed" if name == "spatial_placement" else "validated" for name in DIMENSIONS}},
		"drivers": drivers(), "inputs": ins, "outputs": outs,
		"displays": [{"id": "display.dmd", "label": "128x16 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 16, "physical_location": "cabinet_or_service", "spatial": nowhere("cabinet_or_service", MANUAL, GAMES), "provenance": prov(MANUAL, GAMES, *ROM)}],
		"mechanisms": mechanisms(devices),
		"relationships": relay + chase + flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={n: devices["pinmame.input.switch", n] for n in FLIP_SWNO}, refs=(CORE_C, GAMES)),
		"sources": sources(), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


def build_report(machine: dict[str, Any]) -> dict[str, Any]:
	data = spatial.report(machine, ROOT)
	data["promotion_decision"] = {"status": "partial", "author_ready": False, "reason": "The places that the blockers name are open. Every other placement is measured on photographs and confirmed by a second source."}
	return data


def desired() -> dict[Path, str]:
	if (ROOT / PROMOTED).exists():
		raise ValueError("the record is already promoted")
	machine = build_machine()
	report = build_report(machine)
	rows = [(row["id"], row["provenance"]["status"]) for item in machine["inputs"] + machine["outputs"] for row in item.get("spatial", {}).get("placements", [])]
	unsettled = {row["placement_id"] for row in report["unresolved"]}
	if {name for name, status in rows if status != "validated"} != unsettled:
		raise ValueError("a placement is open that the report does not name")
	note = (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8").replace("{placed}", str(len(rows))).replace("{validated}", str(len(rows) - len(unsettled)))
	return {MACHINE: text_json(machine), SEED: text_json(machine), REPORT: text_json(report), KNOWLEDGE: note, REPORT.with_suffix(".md"): spatial.report_markdown(report).rstrip("\n") + "\n"}


def verify_external() -> None:
	roots = {name: Path(os.environ[name]) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT") if os.environ.get(name)}
	if "PINMAME_MANUALS_ROOT" in roots and sha(roots["PINMAME_MANUALS_ROOT"] / "by-machine" / ID / "ipdb-1233" / MANUAL_FILE) != MANUAL_SHA256:
		raise ValueError("the retained manual changed")
	if "PINMAME_REVIEW_ARTIFACTS_ROOT" in roots and check_manifest(roots["PINMAME_REVIEW_ARTIFACTS_ROOT"] / runtime.FOLDER, "hook_408") != runtime.FOLDER_MANIFEST:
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

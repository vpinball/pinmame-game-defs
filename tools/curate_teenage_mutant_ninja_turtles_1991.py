"""Curate the physical Data East Teenage Mutant Ninja Turtles (1991) machine definition.

The printed tables are read from the excerpts under ``evidence/excerpts/data-east.teenage-mutant-ninja-turtles.1991/``,
the service-test names and the coils of a played game from the three runtime evidence files, the places from
``teenage_mutant_ninja_turtles_1991_spatial`` and its seeds. Nothing else is read, so the record can be reproduced
without the retained manual, table and photographs; where their folders are configured, their digests are checked first.
The record of the 0.7 prototype, whose playfield differs, is written beside it. ``--check`` refuses drift in every
artifact, the catalog, the coverage reports and the priority list.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
import build_teenage_mutant_ninja_turtles_1991_runtime_evidence as runtime
from pinmame_flipper_column import VPM_CORE_SHA256, VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes
from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.priorities import refresh_pinside_top100
from pinmame_game_defs.registry import rebuild_catalog
import teenage_mutant_ninja_turtles_1991_spatial as spatial

ROOT = Path(__file__).resolve().parents[1]
ID = spatial.MACHINE_ID
SLUG = spatial.SLUG
MACHINE = spatial.GAME.definition
SEED = Path(f"tools/seeds/data-east/{SLUG}.json")
KNOWLEDGE_SEED = Path("tools/teenage_mutant_ninja_turtles_1991_knowledge.md")
KNOWLEDGE = Path(f"knowledge/data-east/{SLUG}.md")
REPORT = Path(f"reports/spatial/data-east/{SLUG}.json")
EXCERPTS = Path(f"evidence/excerpts/{ID}")
PROTOTYPE_ID = "data-east.teenage-mutant-ninja-turtles-a07-prototype.1991"
PROTOTYPE = Path("machines/partial/data-east/teenage-mutant-ninja-turtles-a07-prototype-1991.json")
PROTOTYPE_KNOWLEDGE = Path("knowledge/data-east/teenage-mutant-ninja-turtles-a07-prototype-1991.md")

PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PIN_FILES = {
	"degames.c": "223623584396cc530c8baef577772d4b96d39784aa2624f04746871c8f89f5d8", "core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", "core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"s11.c": "03784af9fe444b3da56f72192a5b04da1aa72938435f3d902d94ab47c0f8bd9e", "s11.h": "743b0836cc84e41e793d65786a964a595fb403c4fdba29b2961e8a36a937f614",
}
CATALOG, GAMES, CORE_H, CORE_C, S11_C, S11_H = (f"pinmame.{name}.{PIN[:12]}" for name in ("catalog", "core", "core-h", "core-c", "s11-c", "s11-h"))
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
SCRIPT, EXTRACTION, IPDB = "vpx-script.teenage-mutant-ninja-turtles-1.2.2", "vpx-extraction.teenage-mutant-ninja-turtles-1.2.2", "ipdb.data-east.teenage-mutant-ninja-turtles.1991"
WALKS = {driver: f"runtime.teenage-mutant-ninja-turtles-1991.{driver.replace('_', '-')}" for driver in runtime.OUTPUTS}
ROM = (WALKS["tmnt_104"], WALKS["tmnt_103"])
MANUAL_FILE = "Data_East_1991_Teenage_Mutant_Ninja_Turtles_Manual.pdf"
MANUAL_SHA256 = "ea7e9a2799454045f6277056ef8f13e81a88645846055996943ebb7e0557a9b3"
ACQUIRED = "2027-01-01T19:01:59Z"
DIMENSIONS = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement")

CABINET_SWITCHES = {1, 3, 4, 5, 6, 7, 15, 16}
TWO_CONTACTS = {21, 22}
FLIP_SWNO = (15, 16)
SWITCH_ROLES = {1: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 11: "trough.position-3", 12: "trough.position-2", 13: "trough.position-1", 15: "flipper.lower.left.button", 16: "flipper.lower.right.button"}
SWITCH_TYPES = {"180-5011-00": "microswitch", "180-5009-00": "microswitch", "180-5010-00": "microswitch", "180-5067-00": "microswitch", "180-5080-00": "microswitch", "180-5054-00": "leaf"}
SPEAKER_PANEL = set(range(43, 49))
# The public address of each special coil: the PIA line of the CPU sheet through the table ssSolNo in s11.c.
SPECIAL = {"SP1": 19, "SP2": 18, "SP3": 20, "SP4": 17, "SP5": 21, "SP6": 22}
COIL_LABELS = {
	1: "Outhole", 2: "Trough Eject", 4: "Turbo Boost Kicker", 7: "Manhole VUK", 8: "Knocker", 16: "Manhole Cover",
	17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 22: "Spinning Pizza Motor",
}
FLASH_LABELS = {
	9: "Flash: Left Bumper", 12: "Flash: Center Bumper", 13: "Flash: Right Bumper", 14: "Flash: Sewer",
	25: "Flash: Left Ramp, Front", 26: "Flash: Left Ramp, Rear", 27: "Flash: Right Ramp, Front", 28: "Flash: Right Ramp, Rear", 29: "Flash: TURTLES Sign", 30: "Flash: Back Panel", 31: "Flash: Spinner and Skill Shot", 32: "Flash: Four Turtles",
}
ASSEMBLIES = {1: "500-5082-00", 2: "500-5012-01", 4: "500-5334-01", 7: "500-5320-00", 17: "500-5227-00", 18: "500-5227-01", 19: "500-5227-00", 20: "500-5226-00", 21: "500-5226-00", 22: "515-5398-00"}
COIL_PARTS = {1: "090-5005-00", 7: "090-5023-00", 22: "515-5397-00"}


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
	seen = load_json(ROOT / runtime.OUTPUTS[driver])["runtime"]["observations"]
	names: dict[str, dict[int, tuple[str, str]]] = {"switch": {}, "lamp": {}, "coil": {}}
	for frame in seen["diagnostic_snapshots"]:
		test, number = frame["label"].split(" test, address ")
		name, code = (part.strip() for part in frame["interpreted_text"].split("|"))
		names[test][int(number)] = (name, code)
	[game] = [run["named_action_observations"] for name, run in seen["runs"].items() if "-game-" in name and "named_action_observations" in run]
	return names, {item["label"]: item["transitioned_solenoid_addresses"] for item in game}


NAMES, PLAYED = readings("tmnt_104")
# Names that the display cuts off or that the font reads with a letter for a figure.
NAME_FIXES = {"EXIT OUTSIDE RAM": None, "FRONT CAPTIVE B?": None, "LITE SUPER AWESOMI": None, "": None, "1OOK": "100K", "15OK": "150K", "RAMP, OUTSIDE 25OK": "RAMP, OUTSIDE 250K", "RAMP, INSIDE 25OK": "RAMP, INSIDE 250K", "LITE 1O MILLION ARR": "LITE 10 MILLION ARR"}


def rom(device: dict[str, Any], test: str, number: int) -> None:
	"""Put the ROM's own name beside the manual's; a name that the display cuts off is left out."""
	if number not in NAMES[test]:
		return
	name, code = NAMES[test][number]
	if (name := NAME_FIXES.get(name, name)) is not None:
		device["aliases"].append({"namespace": "rom.diagnostic.name", "value": name})
	if "?" not in code:
		device["aliases"].append({"namespace": "rom.diagnostic.wires", "value": code.rsplit(" ", 1)[0]})
	device["provenance"]["source_refs"] += [ref for ref in ROM if ref not in device["provenance"]["source_refs"]]


def numbered(namespace: str, number: int) -> list[dict[str, str]]:
	return [{"namespace": namespace, "value": value} for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}") if namespace == "pinmame.switch" and number > 0 else (str(number),))]


def inputs() -> list[dict[str, Any]]:
	printed = tables("switch-matrix.md")
	listed = {int(row["Address"]): row for row in printed["Switch list"]}
	out = []
	extra = {
		8: "The ROM has a name for a ticket dispenser at this address. The manual has no switch here.",
		10: "A ball that drains rests on it until output 1 lifts it into the trough.",
		11: "The trough holds three balls, one on each of 11, 12 and 13.", 12: "The trough holds three balls, one on each of 11, 12 and 13.",
		13: "The trough holds three balls, one on each of 11, 12 and 13. Output 2 ejects the ball at this end.",
		14: "A ball that waits for the plunger or for the turbo boost kicker, output 4, holds it closed.",
		21: "The slingshot has two leaf switches, which share the address.", 22: "The slingshot has two leaf switches, which share the address.",
		32: "The left end of the plastic ramp, from which the yellow wire ramp leads on.", 35: "The list prints 'Left' a second time by mistake.", 40: "The right end of the plastic ramp, from which the green wire ramp leads on.",
		41: "The ball that fell into the sewer hole at the rear rests here, at the foot of the vertical kicker below the manhole. Outputs 16 and 7 bring it up.",
		49: "The target at the rear end of the captive ball's lane.", 50: "The star in the captive ball's lane, behind the place where the ball rests. The ball closes it on its way to the target and back.",
		55: "The target carries the sign SAVE APRIL.", 56: "Each half turn closes it.",
	}
	for number, cell in enumerate(printed["Switch matrix"], 1):
		if int(cell["Address"]) != number:
			raise ValueError("the switch matrix is out of order")
		name, row = cell["Printed name"], listed.get(number)
		used = row is not None and row["Printed name"] != "Not Used"
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"Unused Switch {number}" if not used else {15: "Left Flipper Button (copy of 84)", 16: "Right Flipper Button (copy of 82)"}.get(number, name)
		notes = [f"The matrix prints '{name}'" + (f", the list '{row['Printed name']}'." if row else ", the list 'Not Used' for 57 to 64.")]
		device: dict[str, Any] = {
			"id": spatial.device_id(("switch", number)), "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, S11_C, *((SCRIPT,) if used and number not in (3, 4, 5, 6, 7, 15, 16) else ())),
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
			if row["Part number"] != "See Cabinet":
				device["physical"]["part_number"] = row["Part number"]
				if row["Part number"] in SWITCH_TYPES:
					device["physical"]["switch_type"] = SWITCH_TYPES[row["Part number"]]
			device["physical"]["quantity"] = 2 if number in TWO_CONTACTS else 1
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
		"The cabinet diagram has Step on CN14-3 and For/Rev on CN14-4, the CPU sheet names these lines the other way round; both lines have the same gate."
	)
	for number, name, label, text in (
		(-7, "service-step", "Step Button", "The manual calls it STEP. It is pressed for a moment: public 1 is the pressed button, and its contact rests open."),
		(-6, "service-forward-reverse", "Forward/Reverse Button", "The manual calls it FORWARD/REVERSE. It stays where it is put: public 0 is FORWARD, button up, where Step opens the audits and adjustments; public 1 is REVERSE, button down, where Step opens the diagnostics. The contact is closed in FORWARD. " + gate),
	):
		out.append({
			"id": f"switch.{name}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used", "roles": ["service.advance" if number == -7 else "service.diagnostic"], "normally_closed": number == -6,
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
	swapped = "The location drawing and the retained table have {} here: they swap 7 and 16. The wires of the socket below this head and the turtle's mask settle it."
	lane = "The location drawing and the retained table number the lane's lamps one window too far to the front. The wires of the sockets settle it: 50 is 20K, 51 is 30K and 40K, 52 is 50K, and the star at 10K has a switch and no lamp."
	extra = {
		7: "The front head, with the blue mask. " + swapped.format("16"), 16: "The right head, with the red mask. " + swapped.format("7"), 41: "The left head, with the purple mask.", 42: "The rear head, with the orange mask.",
		50: "The window marked 20K. " + lane, 51: "Two bulbs, below the windows marked 30K and 40K. " + lane, 52: "The window marked 50K. " + lane,
		57: "The list prints 'Ransome'.", 32: "The list prints '205K', the matrix and the sign 250K.",
	}
	for number, (cell, row) in enumerate(zip(printed["Lamp matrix"], printed["Lamp list"], strict=True), 1):
		if int(cell["Address"]) != number or int(row["Address"]) != number:
			raise ValueError("the lamp tables are out of order")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		used = cell["Printed name"] != "Not Used"
		label = f"Unused Lamp {number}" if not used else f"TURTLES, Letter {number - 8} ({'TURTLES'[number - 9]})" if 9 <= number <= 15 else {42: "Michelangelo"}.get(number, cell["Printed name"])
		notes = [f"The matrix prints '{cell['Printed name']}', the list '{row['Printed name']}'."]
		physical: dict[str, Any] = {"quantity": 2 if number == 51 else 1} if used else {}
		if not used:
			notes.append("The ROM's lamp test says NOT USED as well.")
		elif number in SPEAKER_PANEL:
			physical["location"] = "speaker panel"
		elif 9 <= number <= 15:
			physical["location"] = "sign above the rear of the playfield"
		elif number in (31, 32, 39, 40):
			physical["location"] = "sign at the entrance of the ramp"
		else:
			physical["location"] = "playfield"
			if row["Star"]:
				notes.append("The list marks it with a star as a speaker panel or back panel lamp; the location drawing and the board have it on the playfield.")
		if number in extra:
			notes.append(extra[number])
		device: dict[str, Any] = {
			"id": spatial.device_id(("lamp", number)), "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number}, "aliases": numbered("pinmame.lamp", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, *((PHOTOS,) if number in extra and number not in (32, 57) else ()), *((SCRIPT,) if used and number not in (7, 16, 50, 51, 52) else ())), "physical": {**physical, "notes": " ".join(notes)},
			"wiring": {"board": "CPU Board", "driver_transistor": f"{column['Transistor']} / {line['Transistor']}", "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if not used:
			device["spatial"] = nowhere("unused", MANUAL, *ROM)
		elif number in SPEAKER_PANEL:
			device["roles"] = ["cabinet.speaker-panel-lamp"]
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		rom(device, "lamp", number)
		out.append(device)
	return out


def _coil(number: int, label: str, kind: str, notes: str, wiring: dict[str, Any] | None = None, refs: tuple[str, ...] = (MANUAL,), **physical: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": spatial.device_id(("solenoid", number)), "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": number}, "aliases": numbered("pinmame.solenoid", number), "availability": "used",
		"provenance": prov(*refs, S11_C), "physical": {**physical, "notes": notes},
	}
	if wiring:
		device["wiring"] = wiring
	rom(device, "coil", number)
	return device


def solenoids() -> list[dict[str, Any]]:
	printed, out = tables("coils-and-flashers.md"), []
	relay = "Output 10 switches relay K1, which gives the power either to the coils or to the flash lamps of drives 1 to 8. PinMAME publishes the flash lamps 24 higher."
	places = {
		1: "below two of the yellow and orange windows in front of the ramp", 2: "below two of the yellow and orange windows in front of the ramp", 3: "below two of the green windows in front of the ramp", 4: "below two of the green windows in front of the ramp",
		5: "behind the domes at the ends of the TURTLES sign and below the hole at the left edge", 6: "behind the explosion on the back panel", 7: "beside the lamps 56 and 61 and below the round window at the right edge", 8: "beside the lamps in the four turtles' heads",
	}
	for row in printed["Drives 1 to 8"]:
		number, public = int(row["Drive"]), int(row["Drive"]) + 24
		drive = {"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if row["A coil"] == "Not Used":
			unfitted = _coil(number, f"Unfitted Side A of Drive {number}", "virtual", f"The diagrams draw no coil at this side of the drive ({row['A wire']}, PPB {row['A connector']}), and the ROM's coil test says NOT USED. The address still shows the state of drive {number} while relay K1 is off.")
			unfitted.update(availability="unused", spatial=nowhere("virtual", MANUAL, *ROM))
			out.append(unfitted)
		else:
			power = {"power_wire": "BRN", "power_connection": "PPB J6-1/2/3", "nominal_voltage_v": 32, "voltage_type": "dc"}
			if number in (4, 8):
				power = {"power_wire": "YEL-VIO", "power_connection": "PPB J7-8/9", "nominal_voltage_v": 50, "voltage_type": "dc"}
				drive = {**drive, "driver_transistor": f"{row['Transistor']} / PPB {'Q5' if number == 4 else 'Q4'}"}
			notes = f"Side A of drive {number}, coil {row['A coil type']}; the diagram calls it {row['A coil']}. {relay}"
			if number == 7:
				notes += " The drawing of its assembly has coil 22-600."
			device = _coil(number, COIL_LABELS[number], "coil", notes, {**drive, "control_connection": f"{drive['control_connection']}, side A", "drive_wire": row["A wire"], "drive_connection": f"PPB {row['A connector']}", **power}, (MANUAL, SCRIPT), quantity=1,
				**({"part_number": COIL_PARTS[number]} if number in COIL_PARTS else {}), **({"assembly_part_number": ASSEMBLIES[number]} if number in ASSEMBLIES else {}))
			if number == 8:
				device["roles"] = ["cabinet.knocker"]
				device["physical"]["location"] = "cabinet"
				device["physical"]["notes"] += " Photographs of two machines show it on the floor of the cabinet, beside the speaker."
				device["provenance"]["source_refs"].append(PHOTOS)
				device["spatial"] = nowhere("cabinet_or_service", PHOTOS)
			out.append(device)
		lit = {**drive, "driver_transistor": row["Transistor"], "control_connection": f"{drive['control_connection']}, side B", "drive_wire": row["B wire"], "drive_connection": f"PPB {row['B connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"}
		insert = "insert" in row["B bulbs"]
		out.append(_coil(public, FLASH_LABELS[public], "flasher", f"Side B of drive {number}. Four bulbs: {row['B bulbs']}; types {row['B bulb types']}. " + ("Insert is the lamp panel behind the backglass; the others stand " if insert else "They stand ") + f"{places[number]}. {relay}",
			lit, (MANUAL, SCRIPT, PHOTOS), quantity=4, location="back panel" if number == 6 else "playfield and backbox" if insert else "playfield"))
	windows = {9: "the oval window to the left of the front bumper", 12: "the oval window behind the bumpers", 13: "the oval window to the right of the front bumper"}
	for row in printed["Flash lamps of their own drives"]:
		number = int(row["Drive"])
		where = f"Insert is the lamp panel behind the backglass; the other two stand below {windows[number]}." if number in windows else "Three stand beside the lamps 58, 59 and 60, the fourth below the hole at the right edge."
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"Four bulbs: {row['Bulbs']}; types {row['Bulb types']}. {where} Their power comes through the contact of relay K1 that also feeds the flash lamps 25 to 32, and the ROM's coil test turns output 10 on for them too.",
			{"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}", "drive_connection": f"PPB {row['PPB connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT, PHOTOS), quantity=4, location="playfield and backbox" if number in windows else "playfield"))
	for row in printed["Relays and the manhole cover"]:
		number = int(row["Drive"])
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 10:
			device = _coil(10, "Left/Right Relay K1", "relay", "Off: drives 1 to 8 work the coils, which PinMAME publishes at 1 to 8. On: they light the flash lamps, at 25 to 32. " "The ROM's coil test has no entry for it and turns it on for every flash lamp.", wiring, quantity=1, location="PPB board in the backbox")
			device["provenance"]["source_refs"] += ROM
			device["spatial"] = nowhere("internal_nonvisual", MANUAL)
		elif number == 11:
			device = _coil(11, "General Illumination", "gi", "The relay is on the power supply board and opens the strings: output 11 on means dark. In the runs the tilt turns it on until the next ball, and the light shows blink with it; the table's script does the same. All strings switch together, 6.3 VAC. "
				"The quantity counts the bulbs of the playfield that the photographs show: 22 in sockets below holes of the board, one under each bumper cap and one below the arrow on the ramp. The strings also light the backbox and the coin door.",
				wiring, (MANUAL, SCRIPT, PHOTOS, *ROM), quantity=len(spatial.ILLUMINATION) + len(spatial.BUMPERS) + 1, location="playfield, backbox and coin door")
		elif number == 15:
			device = _coil(15, "Unfitted Ticket Dispenser", "virtual", "The diagrams call the drive an optional ticket dispenser, not used. The ROM's coil test names it and fires nothing at this step.")
			device.update(availability="unused", spatial=nowhere("virtual", MANUAL, *ROM))
		else:
			device = _coil(16, COIL_LABELS[16], "coil", "Coil 23-840. It opens the manhole cover, and the cover falls shut when it goes off. Its wire goes from the CPU board straight to the coil, not through the PPB board. In the runs it comes on about 0.65 seconds before output 7 kicks the ball up and goes off just after the kick.",
				{**wiring, "drive_wire": "BRN-GRY", "power_wire": "RED", "power_connection": "Power Supply CN3-6/7", "nominal_voltage_v": 32, "voltage_type": "dc"}, (MANUAL, SCRIPT, *ROM), quantity=1)
		out.append(device)
	pia = {row["Drive"]: row["Source"] for row in printed["Where the CPU drives the special coils"]}
	table = {row["Coil"].split(" (")[0]: row for row in printed["Auxiliary solenoids"]}
	for row in printed["Special coils"]:
		number = SPECIAL[row["Drive"]]
		listed = table[row["Coil"]]
		notes = [
			f"The wiring diagram calls it {row['Drive']}" + (f", coil {row['Coil type']}" if row["Coil type"] != "-" else "") + f". The CPU drives {row['Transistor']} from {pia[row['Drive']]}, and ssSolNo in s11.c publishes that line at {number}, which is also the number in the manual's table of auxiliary solenoids and in the ROM's coil test.",
			"The CPU fires it itself, also in play.",
		]
		if listed["Transistor"] != row["Transistor"]:
			notes.append(f"That table prints {listed['Wire']}, {listed['CPU connector']} and {listed['Transistor']} here, which belong to another coil; the ROM names the wire of the wiring diagram.")
		if int(listed["Table number"]) != number:
			raise ValueError(f"{row['Coil']}: the table of auxiliary solenoids has another number")
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 22:
			notes.append("It switches the relay board 520-5010-00, which gives 24 VAC to the motor that turns the pizza disc in the middle of the playfield. The ROM turns it on in bursts of about 0.2 seconds, and all through multiball.")
			device = _coil(number, COIL_LABELS[number], "motor", " ".join(notes), {**wiring, "nominal_voltage_v": 24, "voltage_type": "ac"}, (MANUAL, SCRIPT, *ROM), quantity=1, part_number=COIL_PARTS[number], assembly_part_number=ASSEMBLIES[number])
		else:
			device = _coil(number, COIL_LABELS[number], "coil", " ".join(notes), {**wiring, "power_wire": "RED", "power_connection": "Power Supply CN3-6", "nominal_voltage_v": 32, "voltage_type": "dc"}, quantity=1, assembly_part_number=ASSEMBLIES[number])
		device["aliases"].append({"namespace": "manual.address", "value": row["Drive"]})
		out.append(device)
	game_on = _coil(23, "Game On", "control_signal", "The CPU's enable for the flippers and the special coils. It is on while a ball is in play and off after a tilt and between games.", refs=(S11_H, CORE_C, *ROM))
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
		device = _coil(number, f"Unused Solenoid {number}", "virtual", {49: "PinMAME's ball simulator has a shooter here. The machine has a plunger that the player pulls and the kicker of output 4."}.get(number, "No game device: the platform has no drive behind this address."), refs=(CORE_H, CORE_C))
		device.update(availability="unused", spatial=nowhere("virtual", CORE_C))
		out.append(device)
	return sorted(out, key=lambda item: item["binding"]["device"])


def _kicks(step: str, *wanted: int) -> None:
	"""A mechanism's text may only claim coils that the evidence of all three ROMs holds."""
	for driver in WALKS:
		if not set(wanted) <= set(readings(driver)[1][step]):
			raise ValueError(f"{driver}: the run does not show {wanted} at '{step}'")


def mechanisms(devices: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	_kicks("first ball is served", 2)
	_kicks("ball 1 drains onto the outhole switch", 1)
	_kicks("ball is plunged", 22)
	_kicks("multiball: the trough ejects a ball", 2)
	_kicks("the turbo boost kicker launches the second ball", 4)
	_kicks("the turbo boost kicker launches the third ball", 4)
	_kicks("the manhole kicks its ball up", 7, 16)
	_kicks("the manhole kicks the ball up in single-ball play", 7, 16)
	for step, coil in (("left turbo bumper, switch 46", 17), ("center turbo bumper, switch 47", 18), ("right turbo bumper, switch 48", 19), ("left slingshot, switch 21", 20), ("right slingshot, switch 22", 21)):
		_kicks(step, coil)
	rows = [
		("trough", "Outhole and Trough", "kicker", (1, 2), (10, 11, 12, 13, 14), "500-5044-00",
			"Three balls; the captive ball is a fourth one that never drains. A ball that drains rests on the outhole switch 10, and output 1 throws it into the trough, where the balls rest on 11, 12 and 13 from left to right. Output 2 ejects the ball at the right end into the shooter lane, 14. "
			"In the runs 1 follows the closing of 10 and is repeated while the ball stays. 2 serves at the start of a ball and repeats about every 2.4 seconds until the trough switch opens."),
		("turbo-boost-kicker", "Turbo Boost Kicker", "kicker", (4,), (14,), ASSEMBLIES[4],
			"A kicker at the front end of the shooter lane, the manual's Ninja Kicker. The player shoots the first ball with the plunger. In multiball the ROM fires output 4 by itself as soon as a ball rests on 14, and so sends the second and the third ball into play. A strong shot runs up one side of the ramp."),
		("sewer", "Sewer and Manhole", "kicker", (7, 16), (41,), ASSEMBLIES[7],
			"The Sewer hole is at the rear right, at the end of the lane that the lamps 58, 59 and 60 mark. A ball that falls into it rolls through the Under Chute 500-5332-00 below the board to the front and comes to rest on 41, at the foot of a vertical kicker under the manhole. Output 16 opens the manhole cover, 7 kicks the ball up through it about 0.65 seconds later, and 16 goes off. "
			"While 41 stays closed the ROM repeats both about every 1.2 seconds, six times in all. With the lock lit a ball on 41 starts multiball: the ROM launches the second ball from the trough, kicks the ball in the manhole up, and then launches the third. The hole itself has no switch."),
		("pizza-disc", "Spinning Pizza", "motorized", (22,), (), ASSEMBLIES[22],
			"A round disc, level with the playfield, in the large opening in its middle. A motor below turns it while output 22 is on, and a ball that rolls over it is thrown sideways. The ROM turns it in short bursts when the ball is launched and with many shots, and without a pause in multiball. Nothing reports its position."),
		("ramp", "Ramp", "other", (), (32, 40), "500-5337-00",
			"One wide clear ramp with one entrance and two exits, and a switch at each exit: 32 at the left end, after which the yellow wire ramp leads to the right return lane, and 40 at the right end, after which the green wire ramp leads to the left return lane. The plunged ball runs up it too, and either exit then counts as the skill shot. "
			"The sign at the entrance holds the lamps 31, 32, 39 and 40, and a lamp of the general illumination stands below the orange arrow on its floor."),
		("captive-ball", "Captive Ball", "other", (), (50, 49), None,
			"A ball in a closed lane at the left edge rests at the front end. Hit by another ball it rolls over the star 50 at 10K and past the windows 20K to 50K to the target 49 at the rear, then back. The target collects the value that the speaker panel shows."),
		("turtle-targets", "Turtle Target Banks", "other", (), (25, 26, 27, 28, 29, 30, 33, 34, 35, 36, 37, 38), None,
			"Four banks of three stand-up targets, with no coil: red 25 to 27 and purple 28 to 30 at the left edge, amber 33 to 35 in front of the bumpers, blue 36 to 38 at the right edge. Each target lights the lamp of the same number. Three complete banks light the lock for the first multiball, all four for the later ones."),
		("save-april", "Save April Target", "other", (), (55,), "500-5321-06", "A stand-up target at the rear left that carries the sign SAVE APRIL. The left return lane, 18, lights its lamp, 57."),
		("spinner", "Spinner", "other", (), (56,), "515-5236-00", "A spinner at the front of the lane at the right edge, beside the lane of the Sewer hole. Each half turn closes 56."),
		("turbo-bumpers", "Turbo Bumpers", "kicker", (17, 18, 19), (46, 47, 48), "500-5227-00",
			"Three bumpers, 500-5227-00 at the left and the right and the Jump Bumper 500-5227-01 in front of them. 46, 47 and 48 are left, center and right, and so are the outputs 17, 18 and 19 that the CPU fires in answer. The retained table names its objects in another order."),
		("slingshots", "Slingshots", "kicker", (20, 21), (21, 22), ASSEMBLIES[20], "Two slingshots, each with two leaf switches on one address and one coil. Switch 21 is answered by output 20, the left one, and switch 22 by output 21, the right one."),
		("flippers", "Flippers", "other", (), (84, 82), "500-5177-31",
			"Two flippers, left 500-5177-32 and right 500-5177-31. Each cabinet button switches its coil through the flipper board; the CPU only closes the ground relay, public 23. Write 84 and 82. They appear at 47/48 and 45/46 while 23 is on."),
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
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PIN, "locator": "PinmameGetGames; tmnt_104 and its clones tmnt_101, tmnt_103, tmnt_104g, tmnt_200 and tmnt_a07", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		pinned(GAMES, "degames.c", "INITGAMES11 (77-80), FLIP1516 (88), de_128x16DMD (106-108), tmnt (427-494)"),
		pinned(CORE_H, "core.h", "FLIP_SWNO, GEN_DEDMD16, CORE_FIRSTSSSOL 17, the output ranges and the flipper column"),
		pinned(CORE_C, "core.c", "core_updateSw: the copy of the flipper buttons and the states 45 to 48; core_getSol"),
		pinned(S11_C, "s11.c", "setSSSol with ssSolNo (537-556), updsol (558-575), the PIA lines of the special coils (618-623), pia2a_r (372)"),
		pinned(S11_H, "s11.h", "DE_COMPORTS (30-42), the game-on output and the two diagnostic buttons"),
	]


def sources() -> list[dict[str, Any]]:
	table, folder = spatial.GAME.table, f"external:pinmame-vpx-sources/{spatial.GAME.table.folder.as_posix()}"
	author = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Retro27 and Cyberpez, with the changes of Gedankekojote97, and the authors credited in the table"}
	return [
		*pinmame_sources(),
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/2509/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "source_id": "2509", "acquired_at": ACQUIRED,
			"locator": f"external:pinmame-manuals/by-machine/{ID}/ipdb-2509/{MANUAL_FILE}; 87 pages", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				excerpt("switch-matrix", "PDF pages 28 and 29"), excerpt("lamp-matrix", "PDF pages 30 and 31"), excerpt("coils-and-flashers", "PDF pages 32, 33, 51 to 54, 65, 80 and 82"),
				excerpt("cpu-jumpers-and-cabinet", "PDF pages 2, 46, 61 and 63"), excerpt("parts-and-assemblies", "PDF pages 34, 35, 37, 39 to 43 and 86"), excerpt("rules", "PDF pages 8 to 10"),
			]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=2509", "sha256": "7a1823650b369f9fde4c83e9531a591de01bfaf1129e079cc52d163ce7aee4ce", "source_id": "2509", "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"locator": "Machine 2509, Teenage Mutant Ninja Turtles, Data East, May 1991, model 500-5517-01, DataEast/Sega Version 3, 3,750 units; two flippers, three bumpers, two slingshots, one bank of six and two banks of three stand-up targets, a spinning disc. The title, the year and the parts agree with the manual."},
		*({"id": source, "kind": "runtime_scenario", "uri": "internal:" + runtime.OUTPUTS[driver].as_posix(), "sha256": sha(ROOT / runtime.OUTPUTS[driver]), "revision": PIN, "license": "NOASSERTION", "attribution": "Recorded with the pinned PinMAME and a ROM of the project's library",
			"locator": f"Two walks through the service tests and two played games of {driver}, each from a new state directory. The raw runs are at external:pinmame-review-artifacts/{runtime.FOLDER}, manifest {runtime.FOLDER_MANIFEST}."} for driver, source in WALKS.items()),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename.replace(' ', '%20')}", "sha256": table.sha256, "original_filename": table.filename, "known_working": True, "acquired_at": ACQUIRED, "locator": "Version 1.2.2, 952 x 2162 units", **author},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/extracted-vpxtool/script.vbs", "sha256": table.script_sha256, "known_working": True, "acquired_at": ACQUIRED, "locator": "The table's script", **author, "excerpts": [excerpt("script-bindings", "lines 212-275, 331, 622-623, 2764-3536 and 3745-3940")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": f"{folder}/extracted-vpxtool/manifest.json", "sha256": table.manifest_sha256, "acquired_at": ACQUIRED, "locator": f"vpxtool v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes; tools/build_external_evidence_manifest.py recomputes the manifest", **author},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256, "original_filename": "de.vbs", "acquired_at": "2026-09-25T23:32:01Z", "locator": f"The library that the script loads; core.vbs beside it has the SHA-256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "VPinMAME script library maintainers", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62 and 94; core.vbs lines 2862-2865; script.vbs lines 233, 585 and 622-623")]},
		{"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{spatial.GAME.picture_folders[0][1].as_posix()}", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": ACQUIRED, "locator": "Photographs of bare boards, of undersides and of whole machines. The digest is that of the folder's manifest; sources.json gives every picture's address", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "Pinside members and the contributors of the Internet Pinball Database", "excerpts": [excerpt("spatial-method", "How the places were measured")]},
	]


SHARED = "GEN_DEDMD16, the 128x16 display, FLIP1516 and the DE1S sound board with the same three sound ROMs"


def drivers() -> list[dict[str, Any]]:
	row = lambda name, title, notes, year="1991", **more: {"id": name, "description": f"Teenage Mutant Ninja Turtles ({title})", "year": year, "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical", "variant_notes": notes, **more}
	return [
		row("tmnt_101", "1.01", f"Firmware 1.01 with display ROM 1.03. It shares {SHARED}.", clone_of="tmnt_104"),
		row("tmnt_103", "1.03", f"Firmware 1.03 with display ROM 1.04. It shares {SHARED}. Its service tests name every address as 1.04 does, and the same game fires the same coils.", clone_of="tmnt_104"),
		row("tmnt_104", "1.04", f"Firmware 1.04 with display ROM 1.04: {SHARED}."),
		row("tmnt_104g", "1.04 German", f"Firmware 1.04 in German: only the CPU ROM at C5 differs. It shares {SHARED}.", clone_of="tmnt_104"),
		row("tmnt_200", "2.00 unofficial MOD", f"An owner's modification of 1.04, of 2025, for the same machine. It shares {SHARED}. The same game fires the same coils. Its service tests have other names at the lamps 42, 53, 54 and 62 and the coils 5, 12 and 22. "
			"53, 54 and 62 are for lamps that an owner can add and that the factory did not fit.", year="2025", clone_of="tmnt_104"),
	]


def build_machine() -> dict[str, Any]:
	first, second, patched = (readings(driver) for driver in ("tmnt_104", "tmnt_103", "tmnt_200"))
	if first != second or patched[1] != first[1]:
		raise ValueError("the evidence of the ROMs differs")
	ins, outs = inputs(), lamps() + solenoids()
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in ins + outs}
	relay = [{"id": f"relationship.relay-k1-{n}", "kind": "relay_gated", "source": devices["pinmame.output.solenoid", 10], "destination": devices["pinmame.output.solenoid", n], "provenance": prov(MANUAL, S11_C, *ROM)} for n in (9, 12, 13, 14, *range(25, 33))]
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": ID, "name": "Teenage Mutant Ninja Turtles", "manufacturer": "Data East", "year": 1991, "kind": "physical_pinball", "model_number": "500-5517-01", "ipdb_id": 2509, "opdb_id": "Gr8xn-MKN66"},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x2000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in DIMENSIONS}},
		"drivers": drivers(), "inputs": ins, "outputs": outs,
		"displays": [{"id": "display.dmd", "label": "128x16 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 16, "physical_location": "cabinet_or_service", "spatial": nowhere("cabinet_or_service", PHOTOS, GAMES), "provenance": prov(PHOTOS, GAMES, *ROM)}],
		"mechanisms": mechanisms(devices),
		"relationships": relay + flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={n: devices["pinmame.input.switch", n] for n in FLIP_SWNO}, refs=(CORE_C, GAMES)),
		"sources": sources(), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


def build_prototype() -> dict[str, Any]:
	"""The 0.7 prototype: identity and driver, nothing more yet."""
	unknown = {name: "unknown" for name in DIMENSIONS}
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": PROTOTYPE_ID, "name": "Teenage Mutant Ninja Turtles (A 0.7 VUK Prototype)", "manufacturer": "Data East", "year": 1991, "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x2000", "inversion_applied_by_emulator": True},
		"coverage": {
			"status": "partial", "dimensions": {**unknown, "catalog_identity": "candidate", "variant_coverage": "candidate", "recreation_knowledge": "candidate"},
			"missing": ["identity", "input_enumeration", "input_semantics", "output_enumeration", "output_semantics", "display_inventory", "mechanism_inventory", "mechanism_behavior", "polarity", "variant_differences", "recreation_notes", "provenance", "spatial_placement"],
		},
		"drivers": [{"id": "tmnt_a07", "clone_of": "tmnt_104", "description": "Teenage Mutant Ninja Turtles (A 0.7 VUK Prototype)", "year": "1991", "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical",
			"variant_notes": "Firmware 0.7 with its own display ROM. degames.c says that this game had a different topper and mentioned a VUK in the captive ball area, which the production machine does not have."}],
		"inputs": [], "outputs": [], "displays": [], "mechanisms": [], "relationships": [], "sources": pinmame_sources()[:2], "knowledge": {"path": PROTOTYPE_KNOWLEDGE.as_posix(), "status": "partial"}, "conflicts": [],
	}


PROTOTYPE_NOTE = """# Teenage Mutant Ninja Turtles, A 0.7 VUK Prototype (Data East, 1991)

Coverage: **partial. Identity, driver and platform only. No input, output, display or mechanism is recorded yet.**

This record holds one driver, `tmnt_a07`. It is apart from `data-east.teenage-mutant-ninja-turtles.1991` because its machine had another playfield.

## Why it is its own record

Pinned PinMAME's `degames.c` passes on what the ROM's contributor knew: "this game had a different topper and mentioned a VUK in the captive ball area". The production machine has no vertical kicker there. Its only one is below the manhole, and its manual has no coil at side A of drives 3, 5 and 6.

The unofficial firmware 2.00, which its author built on 1.04, calls side A of drive 5 PROTOVUK in the coil test. That is a hint at the drive of the prototype's kicker, no more: nothing shows what its author knew.

## What would settle the rest

- The ROM set. It is not in the project's library. Its service tests would name every switch, lamp and coil.
- Photographs of the machine, or an owner's report.

The production machine's manual, photographs and retained table cannot settle any of this.
"""


def build_report(machine: dict[str, Any]) -> dict[str, Any]:
	data = spatial.report(machine, ROOT)
	data["blockers"] = []
	data["promotion_decision"] = {"status": "author_ready", "author_ready": True, "reason": "Every placement is measured on photographs and confirmed by a second source."}
	return data


def desired() -> dict[Path, str]:
	machine = build_machine()
	report = build_report(machine)
	rows = [row["provenance"]["status"] for item in machine["inputs"] + machine["outputs"] for row in item.get("spatial", {}).get("placements", [])]
	if set(rows) != {"validated"}:
		raise ValueError("a placement is not validated")
	return {
		MACHINE: text_json(machine), SEED: text_json(machine), REPORT: text_json(report), KNOWLEDGE: (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8").replace("{placed}", str(len(rows))),
		REPORT.with_suffix(".md"): spatial.report_markdown(report).rstrip("\n") + "\n", PROTOTYPE: text_json(build_prototype()), PROTOTYPE_KNOWLEDGE: PROTOTYPE_NOTE,
	}


def verify_external() -> None:
	roots = {name: Path(os.environ[name]) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT") if os.environ.get(name)}
	if "PINMAME_MANUALS_ROOT" in roots and sha(roots["PINMAME_MANUALS_ROOT"] / "by-machine" / ID / "ipdb-2509" / MANUAL_FILE) != MANUAL_SHA256:
		raise ValueError("the retained manual changed")
	if "PINMAME_REVIEW_ARTIFACTS_ROOT" in roots and check_manifest(roots["PINMAME_REVIEW_ARTIFACTS_ROOT"] / runtime.FOLDER, "tmnt_104") != runtime.FOLDER_MANIFEST:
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

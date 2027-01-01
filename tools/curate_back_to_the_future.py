"""Curate the physical Data East Back to the Future (1990) machine definition.

The printed tables are read from the excerpts under ``evidence/excerpts/data-east.back-to-the-future.1990/``, the
service-test names from the readings seed that the runtime evidence proves, the coils of a played game from that
evidence, and the places from ``back_to_the_future_spatial`` and its seeds. Nothing else is read, so the record can be
reproduced without the retained manual, table, runs and photographs; where their folders are configured, their digests
are checked first. ``--check`` refuses drift in every artifact, the catalog, the coverage reports and the priority list.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

import back_to_the_future_spatial as spatial
from build_external_evidence_manifest import check_manifest
import build_back_to_the_future_runtime_evidence as runtime
from pinmame_flipper_column import VPM_CORE_SHA256, VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes
from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.priorities import refresh_pinside_top100
from pinmame_game_defs.registry import rebuild_catalog

ROOT = Path(__file__).resolve().parents[1]
ID = spatial.MACHINE_ID
SLUG = "back-to-the-future-1990"
MACHINE = spatial.GAME.definition
SEED = Path(f"tools/seeds/data-east/{SLUG}.json")
KNOWLEDGE_SEED = Path("tools/back_to_the_future_knowledge.md")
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
SCRIPT, EXTRACTION = "vpx-script.back-to-the-future-1.4", "vpx-extraction.back-to-the-future-1.4"
IPDB, ROM = f"ipdb.{ID}", "runtime.back-to-the-future.service-walk"
MANUAL_FILE = "Data_East_1990_Back_to_the_Future_Manual.pdf"
MANUAL_SHA256 = "fe34e05b8694470f01eeea8c0d4500be7a7fdc164133800d7b2625402ea58e32"
ACQUIRED, TABLE_ACQUIRED = "2027-01-01T12:20:00Z", "2027-01-01T17:29:00Z"
MISSING = ["spatial_placement"]
DRIVERS = {
	"bttf_a20": ("Back to the Future (2.0)", "1990"), "bttf_a21": ("Back to the Future (2.1)", "1990"), "bttf_a27": ("Back to the Future (2.7)", "1990"), "bttf_a28": ("Back to the Future (2.8)", "1990"), "bttf_g27": ("Back to the Future (2.7 German)", "199?"),
}

# Ids that the record had before it was curated. They stay; the other devices get an id from their address.
SWITCH_IDS = {10: "switch.drain", 11: "switch.creat-balls", 12: "switch.creat-balls-12", 13: "switch.creat-balls-13", 21: "switch.left-sling-shot", 22: "switch.right-sling-shot", 29: "switch.kick-ball-up", 46: "switch.bumper1", 47: "switch.bumper2", 48: "switch.bumper3"}
LAMP_IDS = {**{n: f"lamp.l{n}d" for n in range(25, 33)}, **{n: f"lamp.vrl{n}" for n in range(34, 40)}}
COIL_IDS = {11: "coil.sol-gi", 25: "coil.kisort", 26: "coil.kick-ball-to-lane", 27: "coil.crball-lock", 29: "coil.kick-ball-up", 30: "coil.reset-drops"}

CABINET_SWITCHES = {1, 3, 4, 5, 6, 7, 15, 16}
FLIP_SWNO = (15, 16)
SWITCH_LABELS = {
	10: "Outhole", 11: "Trough 1 (Left)", 12: "Trough 2 (Center)", 13: "Trough 3 (Right)", 15: "Left Flipper Button (copy of 84)", 16: "Right Flipper Button (copy of 82)", 21: "Left Slingshot", 22: "Right Slingshot",
	**{n: f"DOC Target {letter}" for n, letter in zip(range(25, 28), "DOC")}, **{n: f"McFLY Target {letter}" for n, letter in zip(range(33, 38), "McFLY")},
}
LAMP_LABELS = {
	**{n: f"DeLorean, Letter {n - 24} ({letter})" for n, letter in zip(range(25, 33), "DeLorean")}, **{n: f"{side} Jackpot {value}" for n, side, value in
		((34, "Left", "500,000"), (35, "Left", "750,000"), (36, "Left", "1,000,000"), (37, "Right", "500,000"), (38, "Right", "750,000"), (39, "Right", "1,000,000"))},
	15: "Ramp Sign: Skill Shot (Left)", 16: "Picture Left (Marty McFly)", 33: "Picture Right (Doc)", 46: "Ramp Sign: Skill Shot (Right)", 47: "Ramp Sign: 2015 Jackpot", 48: "Ramp Sign: Million (Right)", 56: "Ramp Sign: 1885 Jackpot", 58: "Right Bank \"O\"", 60: "Ramp Sign: Million (Left)",
}
SWITCH_TYPES = {
	"180-5011-00": "microswitch", "180-5009-00": "microswitch", "180-5010-00": "microswitch", "180-5063-00": "microswitch", "180-5027-00": "microswitch", "180-5067-00": "microswitch", "180-5054-00": "leaf",
}
SPEAKER_LAMPS = set(range(34, 40))
SIGNS = {15: "left", 56: "left", 60: "left", 46: "right", 47: "right", 48: "right"}
# The public address of each special coil: the PIA line of CPU sheet 3 through the table ssSolNo in s11.c.
SPECIAL = {"SP1": 19, "SP2": 18, "SP3": 20, "SP4": 17, "SP5": 21}
COIL_LABELS = {
	17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot",
	25: "Outhole", 26: "Shooter Lane Eject", 27: "Ball Lock Release", 28: "Clock Eject", 29: "Lock VUK", 30: "Drop Target Reset", 32: "Knocker",
}
FLASH_LABELS = {
	1: "Flash: Green Ramp Entrance", 2: "Flash: Yellow Ramp Entrance", 3: "Flash: Red Ramp Entrance", 4: "Flash: Ball Lock", 5: "Flash: Rear Left Dome", 6: "Flash: Rear Left Corner", 7: "Flash: Center Ramp", 8: "Flash: Clock Tower Dome",
	9: "Flash: Rear Right Corner", 12: "Flash: Rear Right Dome", 13: "Flash: Spinner", 14: "Flash: Marty McFly", 15: "Flash: Doc", 16: "Flash: DOC Target Dome",
}
FLASH_PLACES = {
	1: "all four below the two ramps", 2: "all four below the two ramps", 3: "all four below the two ramps", 4: "one in the amber dome in front of the ball lock, three in the back box", 5: "one in the amber dome in the rear left corner, three in the back box",
	6: "two below the board in the rear left corner, two on the back panel at its left end", 7: "one on the playfield, three in the back box", 8: "one in the clear dome behind the clock tower, three in the back box",
	9: "two below the board in the rear right corner, two on the back panel at its right end", 12: "one in the red dome in the rear right corner, three in the back box", 13: "one below the round window in front of the spinner, three in the back box",
	14: "two below the left large window, two in the back box", 15: "two below the right large window, two in the back box", 16: "one in the red dome beside the DOC targets, three in the back box",
}
ON_PLAYFIELD = {1, 2, 3, 6, 9}
ASSEMBLIES = {17: "500-5227-00", 18: "500-5227-00", 19: "500-5227-00", 20: "500-5226-00", 21: "500-5226-00", 25: "500-5082-00", 26: "500-5012-00", 27: "500-5104-01", 28: "500-5051-05", 29: "500-5067-03", 30: "500-5196-00"}
COIL_PARTS = {20: "090-5001-00", 21: "090-5001-00", 25: "090-5005-00", 26: "090-5005-00", 27: "090-5002-01", 29: "090-5001-01", 30: "090-5001-00"}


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


def readings() -> dict[str, dict[int, tuple[str, str | None]]]:
	"""The names of bttf_a28 by test and address; the coil test also has the wires."""
	seed = load_json(ROOT / runtime.READINGS_PATH)[runtime.ROOT_DRIVER]
	switches = {**seed["switch_test"], **{str(runtime.KEY_NUMBERS[key]): name for key, name in seed["switch_test_keys"].items()}}
	return {"switch": {int(n): (name, None) for n, name in switches.items()}, "lamp": {int(n): (name, None) for n, name in seed["lamp_test"].items()}, "coil": {int(n): (name, wires) for n, (name, wires) in seed["coil_test"].items()}}


def played() -> dict[int, set[int]]:
	"""The outputs that the steps of the game turn on."""
	rows = load_json(ROOT / runtime.EVIDENCE_PATH)["runtime"]["observations"]["runs"][runtime.GAME_RUN.replace("_", "-")]["named_action_observations"]
	return {step: set(row["active_solenoid_addresses"]) for step, row in zip(runtime.GAME_STEPS, rows, strict=True)}


NAMES = readings()


def rom(device: dict[str, Any], test: str, number: int) -> None:
	"""Put the ROM's own name beside the manual's."""
	if number not in NAMES[test]:
		return
	name, wires = NAMES[test][number]
	device["aliases"].append({"namespace": "rom.diagnostic.name", "value": name})
	if wires:
		device["aliases"].append({"namespace": "rom.diagnostic.wires", "value": wires})
	if ROM not in device["provenance"]["source_refs"]:
		device["provenance"]["source_refs"].append(ROM)


def plain(cell: str) -> str:
	"""A printed name without the marks of its underlined letter."""
	return cell.replace("<u>", "").replace("</u>", "")


def grid(rows: list[dict[str, str]]) -> dict[int, str]:
	"""The cells of a printed matrix by address."""
	out = {}
	for row in rows:
		for cell in list(row.values())[1:]:
			number, name = cell.split(" ", 1)
			out[int(number)] = name
	if sorted(out) != list(range(1, 65)):
		raise ValueError("the matrix does not have 64 addresses")
	return out


def numbered(namespace: str, number: int) -> list[dict[str, str]]:
	return [{"namespace": namespace, "value": value} for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}") if namespace == "pinmame.switch" and number > 0 else (str(number),))]


def inputs() -> list[dict[str, Any]]:
	printed = tables("switch-matrix.md")
	listed = {int(row["Address"].rstrip("*")): row for row in printed["Switch list"]}
	cells, out = grid(printed["Switch matrix"]), []
	extra = {
		8: "The ROM's switch test calls it TICKET. The manual has no switch here, and the cabinet wiring leaves the return's pin open.",
		10: "A ball that drains rests on it until output 25 kicks it into the trough.",
		**{n: "The trough holds three balls, one on each of 11, 12 and 13." for n in (11, 12)}, 13: "The trough holds three balls, one on each of 11, 12 and 13. Output 26 ejects the ball at this end.",
		14: "A ball that waits for the plunger rests on it.", 21: "The slingshot has a leaf switch on each side of its arm, as the undersides of two machines show; both share the address.", 22: "The slingshot has a leaf switch on each side of its arm, as the undersides of two machines show; both share the address.",
		29: "Output 29 lifts the ball that rests here onto the wire ramp of the lock.", 30: "It stands on the left branch of the plastic ramp, in the rear left corner. The location drawing leaves it out.", 31: "It stands on the right branch of the plastic ramp, in the rear right corner. The location drawing leaves it out.",
		38: "The first locked ball rests here, against the cam of the lock.", 39: "The second locked ball rests here.", 40: "The third locked ball rests here. Every ball that comes down the wire ramp passes it first.",
		45: "Output 28 kicks out the ball that rests here.", 46: "The manual's part is the switch below the bumper's skirt.", 47: "The manual's part is the switch below the bumper's skirt.", 48: "The manual's part is the switch below the bumper's skirt.",
		**{n: "The switch closes when the target is down." for n in (41, 42, 43)},
	}
	for number in range(1, 65):
		name, row = cells[number], listed.get(number)
		used = row is not None and row["Printed name"] != "Not Used"
		if used != (name != "Not Used"):
			raise ValueError(f"switch {number}: the matrix and the list disagree")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"Unused Switch {number}" if not used else SWITCH_LABELS.get(number, row["Printed name"])
		notes = [f"The matrix prints '{plain(name)}'" + (f", the list '{plain(row['Printed name'])}'." if row else ", the list 'Not Used' for 49 to 64.")]
		device: dict[str, Any] = {
			"id": SWITCH_IDS.get(number, f"switch.sw{number}"), "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, S11_C, *((SCRIPT,) if used and number not in (3, 4, 5, 6, 7, 15, 16) else ())),
			"wiring": {"board": "CPU Board", "driver_transistor": column["Transistor"], "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in extra:
			notes.append(extra[number])
		device["physical"] = {"notes": ""}
		if used:
			device["normally_closed"] = False
			notes.append("The wiring diagrams draw the contact open. With no address set the ROM's switch test names no switch, and public 1 is the closed contact.")
			device["physical"]["part_number"] = row["Part number"]
			if row["Part number"] in SWITCH_TYPES:
				device["physical"]["switch_type"] = SWITCH_TYPES[row["Part number"]]
			device["physical"]["quantity"] = 2 if number in (21, 22) else 1
		if number in FLIP_SWNO:
			button = {15: 84, 16: 82}[number]
			notes.append(f"PinMAME copies {button}, the cabinet button, to this address at every update (FLIP1516 in degames.c). Write {button}, never this address. The matrix calls it EOS, but the list has the cabinet switch, and no page shows a switch at the end of a flipper's stroke.")
			device["provenance"]["source_refs"] += [GAMES, CORE_C]
		if not used:
			device["spatial"] = nowhere("unused", MANUAL, ROM)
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
		"The cabinet diagram names CN14-3 STEP and CN14-4 FOR/REV, the back box wiring and the CPU sheet the other way round; both lines have the same gate."
	)
	for number, name, label, text in (
		(-7, "service-step", "Step Button (Black)", "The manual calls it STEP. It is pressed for a moment: public 1 is the pressed button, and its contact rests open."),
		(-6, "service-forward-reverse", "Forward/Reverse Button (Green)", "The manual calls it FORWARD/REVERSE. It stays where it is put: public 0 is FORWARD, button up, where Step opens the audits and adjustments; public 1 is REVERSE, button down, where Step opens the diagnostics. "
			"The cabinet diagram prints (CLOSED) for FOR and (OPENED) for REV. " + gate),
	):
		out.append({
			"id": f"switch.{name}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used", "normally_closed": number == -6,
			"physical": {"location": "coin door", "switch_type": "button", "quantity": 1, "notes": text}, "provenance": prov(MANUAL, S11_H, S11_C, ROM), "spatial": nowhere("cabinet_or_service", MANUAL),
		})
	out += flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)", core_refs=(GAMES, CORE_H, CORE_C), button_refs=(MANUAL, SCRIPT, VPM_DE_LIBRARY_SOURCE, ROM),
		button_notes={side: f"The {side} cabinet flipper button. The ROM's switch test shows it as switch {number}. The cabinet diagram draws its contact open." for side, number in (("left", 15), ("right", 16))},
		button_normally_closed=False, unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,),
	)
	out.append({
		"id": "dip.jumper-j8", "label": "Jumper J8", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": numbered("pinmame.dip", 0), "availability": "used", "provenance": prov(MANUAL, S11_C),
		"physical": {"quantity": 1, "location": "CPU board in the back box", "notes": "A jumper, not a switch. CPU sheet 2 draws it between PA7 of the PIA at 11B and ground, with a pull-up of 4.7K. It is installed: value 0, PinMAME's default. This game's own manual leaves its row out of the jumper table, in which every other game has J8 installed; the same table in the manual of The Simpsons has the row and lists J8 as installed."},
		"spatial": nowhere("dip_switch", MANUAL, S11_C),
	})
	return out


def lamps() -> list[dict[str, Any]]:
	printed, out = tables("lamp-matrix.md"), []
	cells = grid(printed["Lamp matrix"])
	for number, row in enumerate(printed["Lamp list"], 1):
		if int(row["Address"].rstrip("*")) != number or row["Address"].endswith("*") != (number in SPEAKER_LAMPS):
			raise ValueError("the lamp list is out of order")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		notes = [f"The matrix prints '{plain(cells[number])}', the list '{plain(row['Printed name'])}'."]
		physical: dict[str, Any] = {"quantity": 1}
		if number in SPEAKER_LAMPS:
			physical["location"] = "back box"
			notes.append("A star in the list marks it as a speaker lamp, and the wiring page calls it an insert board lamp. The location drawing has it in the upper of the two boxes above the board.")
		elif 25 <= number <= 32:
			physical["location"] = "panel behind the playfield"
		elif number in SIGNS:
			physical["location"] = f"box over the mouth of the {SIGNS[number]} ramp"
		if number in (16, 33):
			notes.append("The small bulb stands between the two flash lamps of output " + ("14" if number == 16 else "15") + ". The table's line for this lamp is commented out.")
		if number == 22:
			notes.append("The insert shows TIME, and so does the ROM.")
		if number == 58:
			notes.append("The target beside it is the O of DOC, and the ROM calls the lamp DOC O; the M of the list is a misprint.")
		device: dict[str, Any] = {
			"id": LAMP_IDS.get(number, f"lamp.l{number}"), "label": LAMP_LABELS.get(number, row["Printed name"]), "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number}, "aliases": numbered("pinmame.lamp", number), "availability": "used",
			"provenance": prov(MANUAL, *(() if number in (16, 33) else (SCRIPT,))), "physical": {**physical, "notes": " ".join(notes)},
			"wiring": {"board": "CPU Board", "driver_transistor": f"{column['Transistor']} / {line['Transistor']}", "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in SPEAKER_LAMPS:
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
		bulbs = row["L bulbs"].split("No.")[1]
		drive = {"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		lit = {"drive_wire": row["L wire"], "drive_connection": f"PPB {row['L connector']}", "power_wire": "BRN", "power_connection": "PPB J6-3", "nominal_voltage_v": 32, "voltage_type": "dc"}
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"The flash lamps of drive {number}, which the wiring calls '{row['L name']}'. Four bulbs of type {bulbs}: {FLASH_PLACES[number]}. {relay}" + (" The table's callback for this output is commented out." if number == 7 else ""),
			{**drive, **lit}, (MANUAL,) if number == 7 else (MANUAL, SCRIPT), quantity=4, location="playfield" if number in ON_PLAYFIELD else "playfield and back box"))
		public = number + 24
		if number == 7:
			unfitted = _coil(public, "Unfitted Coil Side of Drive 7", "virtual", "No wire leaves the coil side of this drive (PPB J2-2), on either wiring page. The ROM's coil test fires the address under the name TICKET, for a ticket dispenser that the machine does not have; the game never does. The address shows the state of drive 7 while relay K1 is on.")
			unfitted.update(availability="unused", spatial=nowhere("no_physical_device", MANUAL, ROM))
			out.append(unfitted)
			continue
		load = {"drive_wire": row["R wire"], "drive_connection": f"PPB {row['R connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"}
		extra = ""
		if number in (5, 8):
			power, back, wire, transistor = ("J8-1", "J8-2", "BLK-GRN", "Q5") if number == 5 else ("J8-3", "J8-4", "BLK-GRY", "Q4")
			load = {"drive_wire": wire, "drive_connection": f"PPB {back}", "power_wire": "YEL-VIO", "power_connection": "PPB J7-6/7", "nominal_voltage_v": 50, "voltage_type": "dc"}
			drive["driver_transistor"] += f" / PPB {transistor}"
			extra = f" The drive's line leaves the power board at {row['R connector']} on {row['R wire']} and returns at {power} to a second transistor, {transistor}, which works the coil with 50 V."
		if number == 3:
			extra = " The assembly page prints the coil as 24-900, 090-5002-01; the wiring pages print 23-840."
		device = _coil(public, COIL_LABELS[public], "coil", f"The coil of drive {number}, type {row['R coil type']}; the wiring calls it '{row['R coil']}'.{extra} {relay}", {**drive, **load}, (MANUAL, SCRIPT), quantity=1,
			**({"part_number": COIL_PARTS[public]} if public in COIL_PARTS else {}), **({"assembly_part_number": ASSEMBLIES[public]} if public in ASSEMBLIES else {}))
		if public == 32:
			device["physical"]["location"] = "cabinet"
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		out.append(device)
	for row in printed["Flash lamps of their own drives"]:
		number = int(row["Drive"])
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"The wiring calls it '{row['Name']}'. Four bulbs of type 89: {FLASH_PLACES[number]}." + (" The back box wiring calls the line DOC TARGET FLASH, and so does the ROM." if number == 16 else ""),
			{"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}", "drive_connection": f"PPB {row['PPB connector']}", "power_wire": "RED", "power_connection": "Power Supply CN3-6/7", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT), quantity=4, location="playfield" if number in ON_PLAYFIELD else "playfield and back box"))
	for row in printed["Relays"]:
		number = int(row["Drive"])
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 10:
			device = _coil(10, "Left/Right Relay K1", "relay", "On: drives 1 to 8 work the coils, which PinMAME publishes at 25 to 32. Off: they light the flash lamps, at 1 to 8. The ROM's coil test has no entry for it and turns it on for every coil of these drives. CPU sheet 3 prints its pin as CN12-3, both wiring pages as CN12-2.", wiring, quantity=1, location="power board in the back box")
			device["provenance"]["source_refs"].append(ROM)
			device["spatial"] = nowhere("internal_nonvisual", MANUAL)
		else:
			device = _coil(11, "General Illumination", "gi", "The relay is on the power supply board and opens the strings: output 11 on means dark. In the played game it is off while the ball rolls and on for moments when a feature is made, and the table's script switches its lights off while it is on. "
				"The strings light the board, the three turbo bumpers, the back box and the coin door. No page counts the bulbs, so no quantity is given; the positions are the sockets that photographs show. "
				"Read the binary state: for this game s11.c gives the brightness model of a reversed illumination output to 9 and the plain one to 11.", wiring, (MANUAL, SCRIPT, PHOTOS, ROM), location="playfield, back box and coin door")
		out.append(device)
	pia = {row["Drive"]: row["Source"] for row in printed["Where the CPU drives the special coils"]}
	for row in printed["Special coils"]:
		number = SPECIAL[row["Drive"]]
		device = _coil(number, COIL_LABELS[number], "coil",
			f"Printed {row['Drive']} in the wiring diagram and {row['Table number']} in the table of auxiliary solenoids, coil {row['Coil type']}. Neither number is the public address: CPU sheet 3 drives {row['Transistor']} from {pia[row['Drive']]}, and ssSolNo in s11.c publishes that line at {number}. "
			f"The location drawing and the ROM's coil test give the coil the same number. The program fires the coil itself, also in play. The table prints the wire as {row['Table wire']} for every special coil; the wiring diagram is followed.",
			{"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Wire"], "control_connection": f"CPU {row['CPU connector']}", "power_wire": "RED", "power_connection": "Power Supply CN3-6"}, (MANUAL,),
			quantity=1, assembly_part_number=ASSEMBLIES[number], **({"part_number": COIL_PARTS[number]} if number in COIL_PARTS else {}))
		device["aliases"].append({"namespace": "manual.address", "value": row["Drive"]})
		out.append(device)
	spare = _coil(22, "Unfitted Special Coil SP6", "virtual", f"Transistor Q13, CPU CN19-9, which CPU sheet 3 drives from {pia['SP6']}. The table of auxiliary solenoids prints NOT USED, and the back box wiring marks the pin N.C. No run turns it on, and the ROM's coil test steps over it.", refs=(MANUAL, ROM))
	spare.update(availability="unused", spatial=nowhere("no_physical_device", MANUAL, ROM))
	spare["aliases"].append({"namespace": "manual.address", "value": "SP6"})
	out.append(spare)
	game_on = _coil(23, "Game On", "control_signal", "The CPU's enable for the flippers and the special coils. It comes on when a game starts.", refs=(S11_H, CORE_C, ROM))
	game_on["spatial"] = nowhere("internal_nonvisual", S11_H)
	out.append(game_on)
	flippers = {row["Flipper"]: row for row in printed["Flippers"]}
	for number in range(45, 49):
		side, phase = "Right" if number < 47 else "Left", "Power" if number % 2 else "Hold"
		row = flippers[f"{side} Flipper"]
		device = _coil(number, f"{side} Flipper {phase} (made by PinMAME)", "virtual", f"PinMAME makes this state from the {side.lower()} button while 23 is on. The machine has one coil for the {side.lower()} flipper, {row['Table coil type']} in the coil table and {row['Wiring coil type']} on the flipper board's page. The cabinet button works it through the flipper board, which gives it 50 V for a moment and then holds it with 8 V; the CPU only closes the ground relay. Do not count the address as another coil.", refs=(CORE_C, MANUAL, VPM_DE_LIBRARY_SOURCE))
		device["spatial"] = nowhere("virtual", CORE_C, MANUAL)
		out.append(device)
	for number in sorted(set(range(1, 51)) - {item["binding"]["device"] for item in out}):
		device = _coil(number, f"Unused Solenoid {number}", "virtual", {49: "PinMAME's ball simulator has a shooter here. The machine has a plunger that the player pulls."}.get(number, "No game device: the platform has no drive behind this address."), refs=(CORE_H, CORE_C))
		device.update(availability="unused", spatial=nowhere("unused", CORE_C))
		out.append(device)
	return sorted(out, key=lambda item: item["binding"]["device"])


def _fires(step: int, *wanted: int) -> None:
	"""A mechanism's text may only claim coils that the retained game shows."""
	if not set(wanted) <= played()[step]:
		raise ValueError(f"step {step} of the game does not show {wanted}")


def mechanisms(devices: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	for step, coils in {6: (26,), 25: (17,), 26: (18,), 27: (19,), 28: (20,), 29: (21,), 31: (28,), 35: (30,), 42: (29,), 47: (26,), 82: (27,), 89: (30,), 99: (25,)}.items():
		_fires(step, *coils)
	rows = [
		("trough", "Outhole and Trough", "kicker", (25, 26), (10, 11, 12, 13, 14), None,
			"Three balls. A ball that drains rests on the outhole switch 10, and output 25 kicks it into the trough, where the balls rest on 11, 12 and 13 from left to right. Output 26 ejects the ball at the right end into the shooter lane, 14. "
			"The manual has no automatic launch: the player shoots with the plunger, and a one-way wire at the lane's end keeps the ball on the board."),
		("ball-lock", "Lock VUK and Ball Lock", "kicker", (29, 27), (29, 40, 39, 38), ASSEMBLIES[27],
			"A vertical up-kicker in the hole at the left rear and a wire ramp that stores three balls. The ball rests on 29; output 29 lifts it onto the wire ramp, on which it rolls forward along the left edge, past 40 and 39 to a cam that stops it on 38. The second ball stops on 39, the third on 40. "
			"Output 27 turns the cam, and the balls roll on to the left return lane, 18. In the runs the program answers a ball on 29 with output 29. A ball that reaches 38 or 39 while the lock counts makes output 26 serve the next ball, and the ball on 40 makes output 27 open the lock for multiball."),
		("clock-eject", "Clock Tower Eject", "kicker", (28,), (45,), ASSEMBLIES[28],
			"A hole at the right rear, below the clock tower. A ball rests on 45 and output 28 kicks it out to the front. It gives one of the eight Clock Tower awards: seven have a lamp, 49 to 55, and the eighth, the Century Bonus, follows once all seven are made."),
		("dmc-bank", "DMC Drop Target Bank", "drop_target_bank", (30,), (41, 42, 43), ASSEMBLIES[30],
			"Three drop targets in front of the front bumper, D, M and C from left to right. Each closes its switch when it is down. With all three down output 30 raises them, and the next lock lamp comes on: 24 Back, 23 In, 22 Time. In multiball the same bank lights the jackpots 47 and 56 at the two ramps."),
		("doc-targets", "DOC Targets", "other", (), (25, 26, 27), "500-5103-14", "Three stand-up targets at the right edge, 25 at the rear to 27 at the front, with no coil. A hit flashes outputs 15 and 16. The set raises the bonus multiplier."),
		("mcfly-targets", "McFly Targets", "other", (), (33, 34, 35, 36, 37), "500-5234-00", "Five stand-up targets at the left edge, 33 at the front to 37 at the rear, with no coil. A hit flashes outputs 4 and 14. The set pays 25,000 and raises the spinner's value to 5,000."),
		("ramps", "Skyway Ramp", "other", (), (30, 31), "515-5321-00-09",
			"One plastic ramp with two mouths, one at each side of the board. Each branch climbs to its rear corner, where it has a switch, 30 at the left and 31 at the right, and turns to the middle. There the two meet, and one lane leads the ball forward and down to the right return lane, 20. "
			"The left ramp pays the skill shot and the 1885 jackpot, the right one the 2015 jackpot. Each shot spots a letter of DeLorean."),
		("spinner", "Spinner", "other", (), (28,), "515-5236-00", "A spinner in its own lane at the right of the right bumper. The turning plate closes 28 again and again."),
		("turbo-bumpers", "Turbo Bumpers", "kicker", (17, 18, 19), (46, 47, 48), ASSEMBLIES[17],
			"Three bumpers. 46, 47 and 48 are left, center and right, the center one in front of the other two, and so are the outputs 17, 18 and 19 with which the program answers, although the wiring numbers the coils SP4, SP2 and SP1. Each has a bulb of the general illumination under its cap."),
		("slingshots", "Slingshots", "kicker", (20, 21), (21, 22), ASSEMBLIES[20], "Two slingshots, each with two leaf switches on one address and one coil. The program answers switch 21 with output 20, the left one, and switch 22 with output 21, the right one."),
		("flippers", "Flippers", "other", (), (84, 82), "500-5177-31",
			"Two flippers, left 500-5177-32 and right 500-5177-31. Each cabinet button switches its coil through the flipper board; the CPU only closes the ground relay, public 23. Write 84 and 82. They appear at 47/48 and 45/46 while 23 is on."),
	]
	return [{
		"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": [devices["pinmame.output.solenoid", n] for n in coils], "sensors": [devices["pinmame.input.switch", n] for n in switches],
		"behavior": behavior, **({"assembly_part_number": part} if part else {}), "provenance": prov(MANUAL, SCRIPT, *((TABLE, PHOTOS) if name in ("ball-lock", "ramps") else ()), ROM),
	} for name, label, kind, coils, switches, part, behavior in rows]


def excerpt(name: str, locator: str) -> dict[str, Any]:
	return {"id": f"excerpt.back-to-the-future-1990.{name}", "path": (EXCERPTS / f"{name}.md").as_posix(), "sha256": sha(ROOT / EXCERPTS / f"{name}.md"), "locator": locator, "method": "manual", "transcribed_by": "project curator", "reviewed": True}


def sources() -> list[dict[str, Any]]:
	table, folder = spatial.GAME.table, f"external:pinmame-vpx-sources/{spatial.GAME.table.folder.as_posix()}"
	pinned = lambda name, filename, locator: {"id": name, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{PIN}/src/wpc/{filename}", "revision": PIN, "sha256": PIN_FILES[filename], "locator": locator, "license": "BSD-3-Clause", "attribution": "PinMAME contributors"}
	author = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "cyberpez, after the VP9 table of JPSalas, and the authors credited in the table"}
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PIN, "locator": "PinmameGetGames; bttf_a28 and its clones bttf_a20, bttf_a21, bttf_a27 and bttf_g27", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		pinned(GAMES, "degames.c", "INITGAMES11 (77-80), FLIP1516 (88), de_dispAlpha3 (102-104), bttf (339-383)"),
		pinned(CORE_H, "core.h", "FLIP_SWNO, CORE_FIRSTSSSOL 17, the output ranges and the flipper column"),
		pinned(CORE_C, "core.c", "core_updateSw: the copy of the flipper buttons and the states 45 to 48; core_getSol"),
		pinned(S11_C, "s11.c", "setSSSol with ssSolNo (537-556), updsol (558-575), the PIA lines of the special coils (618-623), pia2a_r (372), the brightness models of this game (1205-1210)"),
		pinned(S11_H, "s11.h", "DE_COMPORTS (30-42), the game-on output and the two diagnostic buttons"),
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/126/{MANUAL_FILE}", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "source_id": "126", "acquired_at": ACQUIRED,
			"locator": f"external:pinmame-manuals/by-machine/{ID}/ipdb/{MANUAL_FILE}; 60 pages", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by the Internet Pinball Database",
			"excerpts": [
				excerpt("switch-matrix", "PDF pages 26, 27 and 46"), excerpt("lamp-matrix", "PDF pages 28, 29 and 47"), excerpt("coils-and-flashers", "PDF pages 30, 31, 43, 44, 45, 51 and 59"),
				excerpt("cabinet-and-power", "PDF pages 2, 9, 23, 32, 40, 41, 43, 49, 50 and 53"), excerpt("parts-and-assemblies", "PDF pages 33 to 38"), excerpt("rules-and-adjustments", "PDF pages 8 to 13 and 15 to 22"),
			]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=126", "source_id": "126", "acquired_at": ACQUIRED, "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"locator": "Machine 126, Back to the Future, Data East, June 1990, model 500-5509-01, DataEast/Sega Version 3, 3,000 units. The title, the year and the parts agree with the manual."},
		{"id": ROM, "kind": "runtime_scenario", "uri": "internal:" + runtime.EVIDENCE_PATH.as_posix(), "sha256": sha(ROOT / runtime.EVIDENCE_PATH), "revision": PIN, "license": "NOASSERTION", "attribution": "Recorded with the pinned PinMAME and ROMs of the project's library",
			"locator": f"One walk through the service tests for each of the five programs and a played game of bttf_a28, each from a new state directory. The raw runs are at external:pinmame-review-artifacts/{runtime.RUN_ROOT}; the evidence file has the digests of their manifests."},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename.replace(' ', '%20')}", "sha256": table.sha256, "original_filename": table.filename, "known_working": True, "acquired_at": TABLE_ACQUIRED, "locator": "Version 1.4, 952 x 1974 units", **author},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/vpxtool-extract/script.vbs", "sha256": table.script_sha256, "known_working": True, "acquired_at": TABLE_ACQUIRED, "locator": "The table's script", **author, "excerpts": [excerpt("script-bindings", "lines 174-240, 1141-1191, 1271-1611, 1823-2063 and 2290-2432")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": f"{folder}/vpxtool-extract/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool extraction, {table.file_count} files, {table.byte_count} bytes; tools/build_external_evidence_manifest.py recomputes the manifest", **author},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256, "original_filename": "de.vbs", "acquired_at": "2026-09-25T23:32:01Z", "locator": f"The library that the script loads; core.vbs beside it has the SHA-256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "VPinMAME script library maintainers", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62 and 94; core.vbs lines 2862-2865; script.vbs lines 168, 330, 345 and 1966-1967")]},
		{"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{(spatial.EVIDENCE / 'photos-20270101').as_posix()}", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": ACQUIRED, "locator": "Photographs of bare boards, of undersides and of finished machines. The digest is that of the folder's manifest; sources.json gives every picture's address", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "Pinside members and the contributors of the Internet Pinball Database", "excerpts": [excerpt("owner-photographs", "The pictures that carry a placement and what they show")]},
	]


def build_machine() -> dict[str, Any]:
	ins, outs = inputs(), lamps() + solenoids()
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in ins + outs}
	relay = [{"id": f"relationship.relay-k1-{n}", "kind": "relay_gated", "source": devices["pinmame.output.solenoid", 10], "destination": devices["pinmame.output.solenoid", n + 24], "provenance": prov(MANUAL, S11_C, ROM)} for n in (1, 2, 3, 4, 5, 6, 8)]
	shared = "All versions share the driver data (GEN_DE, two rows of 16 characters, FLIP1516) and the three sound ROMs bttfsf7, bttfsf6 and bttfsf5."
	variants = {
		"bttf_a20": "CPU ROMs bttfb5.2-0 and bttfc5.2-0. Its service tests have every address of 2.8 under the same feature, with the words of 14 switches and the flipper buttons in another order and no text for the unused switches.",
		"bttf_a21": "CPU ROMs bktofutr.b5 and bktofutr.c5. Its service tests have every address of 2.8 under the same feature, with the words of 14 switches and the flipper buttons in another order.",
		"bttf_a27": "CPU ROMs bttfb5.2-7 and bttfc5.2-7. Its service tests print the same text as 2.8 at every address.", "bttf_a28": "CPU ROMs bttfb5.2-8 and bttfc5.2-8.",
		"bttf_g27": "CPU ROMs bttfb5g.2-7 and bttfc5g.2-7. Its service tests print German names; every address has the same feature as in 2.8, and every coil the same wires. PinMAME gives the year as 199?.",
	}
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": ID, "name": "Back to the Future", "manufacturer": "Data East", "year": 1990, "kind": "physical_pinball", "model_number": "500-5509-01", "ipdb_id": 126, "opdb_id": "GRpbW-MLXq2"},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": MISSING, "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "observed"}},
		"drivers": [{"id": driver, **({"clone_of": runtime.ROOT_DRIVER} if driver != runtime.ROOT_DRIVER else {}), "description": name, "year": year, "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical", "variant_notes": f"{variants[driver]} {shared}"} for driver, (name, year) in DRIVERS.items()],
		"inputs": ins, "outputs": outs,
		"displays": [{"id": f"display.segment-{i}", "label": label, "kind": "segment", "controller_index": i, "segment_start": start, "width": 16, "physical_location": "cabinet_or_service", "spatial": nowhere("cabinet_or_service", MANUAL, GAMES), "provenance": prov(MANUAL, GAMES, ROM)}
			for i, (label, start) in enumerate((("Upper Row, Players 1 and 2", 0), ("Lower Row, Players 3 and 4", 20)))],
		"mechanisms": mechanisms(devices),
		"relationships": relay + flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={n: devices["pinmame.input.switch", n] for n in FLIP_SWNO}, refs=(CORE_C, GAMES)),
		"sources": sources(), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


def build_report(machine: dict[str, Any]) -> dict[str, Any]:
	data = spatial.report(machine, ROOT)
	data["blockers"] = [{
		"dimension": "spatial_placement", "devices": sorted({row["placement_id"] for row in data["unresolved"]} | set(data["unplaced"])),
		"reason": "No source shows where the fourth bulb of output 7 is. The right ramp switch, four flash bulbs on the back panel and one illumination socket at the rear edge are seen, but nothing confirms their places.",
		"would_resolve": "An owner's look at the bulb outside the back box that flashes in the coil test as FLASHER TOP CENT; a photograph of the back panel's rear side from straight behind; two photographs of the right ramp switch with the board's rear corners; a photograph of the board's rear edge with the back panel removed.",
	}]
	data["promotion_decision"] = {"status": "partial", "author_ready": False, "reason": "One bulb has no place, and six placements are not confirmed."}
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
	if "PINMAME_MANUALS_ROOT" in roots and sha(roots["PINMAME_MANUALS_ROOT"] / "by-machine" / ID / "ipdb" / MANUAL_FILE) != MANUAL_SHA256:
		raise ValueError("the retained manual changed")
	if "PINMAME_REVIEW_ARTIFACTS_ROOT" in roots:
		for name, (driver, _, _, digest) in runtime.RUNS.items():
			if check_manifest(roots["PINMAME_REVIEW_ARTIFACTS_ROOT"] / runtime.RUN_ROOT / name, driver) != digest:
				raise ValueError(f"the retained run {name} changed")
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
	if [(row["definition"], row["definition_sha256"]) for row in rows] != [(MACHINE.as_posix(), content_sha256(build_machine()))] or any(drivers[name]["machine_id"] != ID for name in DRIVERS):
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

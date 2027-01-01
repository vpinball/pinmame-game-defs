"""Curate the physical Data East Batman (1991) machine definition.

The printed tables are read from the excerpts under ``evidence/excerpts/data-east.batman.1991/``, the service-test names
and the coils of a played game from the four runtime evidence files, the places from ``batman_1991_spatial`` and its
seeds. Nothing else is read, so the record can be reproduced without the retained manual, table and photographs; where
their folders are configured, their digests are checked first. ``--check`` refuses drift in every artifact, the catalog,
the coverage reports and the priority list.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
import batman_1991_spatial as spatial
import build_batman_1991_runtime_evidence as runtime
from pinmame_flipper_column import VPM_CORE_SHA256, VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes
from pinmame_game_defs.coverage import build_coverage_report, build_curation_queue, render_coverage_markdown, render_curation_queue_markdown, write_coverage_report
from pinmame_game_defs.jsonio import content_sha256, load_json, write_text
from pinmame_game_defs.priorities import refresh_pinside_top100
from pinmame_game_defs.registry import rebuild_catalog

ROOT = Path(__file__).resolve().parents[1]
ID = spatial.MACHINE_ID
SLUG = spatial.SLUG
MACHINE = spatial.GAME.definition
SEED = Path(f"tools/seeds/data-east/{SLUG}.json")
KNOWLEDGE_SEED = Path("tools/batman_1991_knowledge.md")
KNOWLEDGE = Path(f"knowledge/data-east/{SLUG}.md")
REPORT = Path(f"reports/spatial/data-east/{SLUG}.json")
EXCERPTS = Path(f"evidence/excerpts/{ID}")
LOCATIONS = EXCERPTS / "coil-flash-locations.webp"

PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PIN_FILES = {
	"degames.c": "223623584396cc530c8baef577772d4b96d39784aa2624f04746871c8f89f5d8", "core.h": "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", "core.c": "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00",
	"s11.c": "03784af9fe444b3da56f72192a5b04da1aa72938435f3d902d94ab47c0f8bd9e", "s11.h": "743b0836cc84e41e793d65786a964a595fb403c4fdba29b2961e8a36a937f614",
}
CATALOG, GAMES, CORE_H, CORE_C, S11_C, S11_H = (f"pinmame.{name}.{PIN[:12]}" for name in ("catalog", "core", "core-h", "core-c", "s11-c", "s11-h"))
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
SCRIPT, EXTRACTION, IPDB = "vpx-script.batman-vpw-1-1", "vpx-extraction.batman-vpw-1-1", "ipdb.machine.195"
WALKS = {driver: f"runtime.batman-1991.{driver.replace('_', '-')}" for driver in runtime.OUTPUTS}
ROM = (WALKS["btmn_103"], WALKS["btmn_106"])
MANUAL_FILE = "Data_East_1991_Batman_Manual.pdf"
MANUAL_SHA256 = "dc1b5b533220bcf6efa2d54e5838792b666e81c5c1a3dfd7d17261c1727e01c9"
ACQUIRED = "2027-01-01T19:01:59Z"
DIMENSIONS = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "spatial_placement")

CABINET_SWITCHES = {1, 3, 4, 5, 6, 7, 15, 16}
FLIP_SWNO = (15, 16)
SWITCH_ROLES = {1: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 11: "trough.position-3", 12: "trough.position-2", 13: "trough.position-1", 15: "flipper.lower.left.button", 16: "flipper.lower.right.button"}
SWITCH_TYPES = {"180-5011-00": "microswitch", "180-5009-00": "microswitch", "180-5010-00": "microswitch", "180-5067-00": "microswitch", "180-5085-00": "microswitch", "180-5052-00": "microswitch", "180-5072-00": "microswitch", "180-5054-00": "leaf"}
INSERT_PANEL = {50, 51, 52, 53}
# The public address of each special coil: the PIA line of the CPU sheet through the table ssSolNo in s11.c.
SPECIAL = {"SP1": 19, "SP2": 18, "SP3": 20, "SP4": 17, "SP5": 21, "SP6": 22}
COIL_LABELS = {
	1: "Outhole", 2: "Trough Eject", 3: "Left VUK", 4: "Ball Launch", 6: "Museum VUK", 8: "Knocker", 16: "Bat Bar Motor Relay",
	17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 22: "Ramp Diverter",
}
FLASH_LABELS = {
	9: "Flash: 3 Million and Bat Cave", 12: "Flash: Spot Bat Monitor", 13: "Flash: Joker Insert", 14: "Flash: Jackpot",
	25: "Flash: Batman", 26: "Flash: Moon and Ramp", 27: "Flash: Left Bank Done", 28: "Flash: Right Bank Done", 29: "Flash: Left Edge", 30: "Flash: Joker Ramp", 31: "Flash: Starbursts", 32: "Flash: Museum",
}
ASSEMBLIES = {1: "500-5082-00", 2: "500-5012-01", 3: "500-5116-04", 4: "500-5406-00", 6: "500-5116-03", 8: "500-5081-00", 17: "500-5227-00", 18: "500-5227-00", 19: "500-5227-00", 20: "500-5226-00", 21: "500-5226-00", 22: "515-5453-00"}
COIL_PARTS = {1: "090-5005-00", 2: "090-5005-00", 3: "090-5001-00", 4: "090-5023-00", 8: "090-5001-01", 17: "090-5001-00", 18: "090-5001-00", 19: "090-5001-00", 20: "090-5001-02", 21: "090-5001-02", 22: "090-5015-00"}
OTHER_IDS = {23: "coil.game-on", 24: "coil.unused-24", **{n: f"coil.inert-{n}" for n in range(33, 45)}, **{n: f"coil.flipper-{n}" for n in range(45, 49)}, 49: "coil.reserved-49", 50: "coil.reserved-50"}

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
	"""The ROM's names and wire codes by test and address, and the coils of each step of the game; the German set has no names."""
	seen = load_json(ROOT / runtime.OUTPUTS[driver])["runtime"]["observations"]
	names: dict[str, dict[int, tuple[str, str]]] = {"switch": {}, "lamp": {}, "coil": {}}
	for frame in seen["diagnostic_snapshots"]:
		if " test, address " not in frame["label"]:
			continue
		test, number = frame["label"].split(" test, address ")
		name, code = (part.strip() for part in frame["interpreted_text"].split("|"))
		names[test][int(number)] = (name, code)
	[game] = [run["named_action_observations"] for name, run in seen["runs"].items() if "-game-" in name and "named_action_observations" in run]
	return names, {item["label"]: item["transitioned_solenoid_addresses"] for item in game}


NAMES, PLAYED = readings("btmn_103")


def rom(device: dict[str, Any], test: str, number: int) -> None:
	"""Put the ROM's own name and wires beside the manual's."""
	if number not in NAMES[test]:
		return
	name, code = NAMES[test][number]
	device["aliases"].append({"namespace": "rom.diagnostic.name", "value": name})
	device["aliases"].append({"namespace": "rom.diagnostic.wires", "value": code.rsplit(" ", 1)[0]})
	device["provenance"]["source_refs"] += [ref for ref in ROM if ref not in device["provenance"]["source_refs"]]


def numbered(namespace: str, number: int) -> list[dict[str, str]]:
	return [{"namespace": namespace, "value": value} for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}") if namespace == "pinmame.switch" and number > 0 else (str(number),))]


def inputs() -> list[dict[str, Any]]:
	printed = tables("switch-matrix.md")
	listed = {int(row["Address"]): row for row in printed["Switch list"]}
	out = []
	extra = {
		10: "A ball that drains rests on it until output 1 throws it into the trough.",
		11: "The trough holds three balls, one on each of 11, 12 and 13.", 12: "The trough holds three balls, one on each of 11, 12 and 13.",
		13: "The trough holds three balls, one on each of 11, 12 and 13. Output 2 ejects the ball at this end.",
		14: "A ball that waits for the plunger or for the turbo boost kicker, output 4, holds it closed.",
		28: "A gate across the centre entrance of the clear ramp, on the Bat Cave.", 29: "A gate across the clear ramp at the right rear, behind the SKILL SHOT sign.",
		36: "An opening in the floor of the Joker's ramp, with the switch's lever across it. The ball falls through it.", 37: "An opening in the floor of the Joker's ramp, with the switch's lever across it. The ball falls through it.", 38: "The opening in front of the two eyes, with the switch's lever across it. The ball falls through it.",
		39: "The hole at the left edge. The balls that fall through the Joker's openings roll through a chute below the board to its foot as well. Output 3 kicks the ball up. The drawing of its assembly has switch 180-5064-00.",
		47: "The slingshot has two leaf switches, which share the address.", 48: "The slingshot has two leaf switches, which share the address.",
		49: "One wide target plate on the bar in front of the museum, with two leaf contacts on one address. It is out of reach while the bar is down.",
		50: "Closed when the bar is up, the position in which the museum is shut and the target can be hit. The switch stands to the right of the motor's cam, where its wire WHT-RED ends; the location drawing prints 50 on the left.",
		51: "Closed when the bar is down and the museum open. The switch stands to the left of the motor's cam, where its wire WHT-ORN ends; the location drawing prints 51 on the right.",
		52: "The lower switch of the museum's kicker, on which the ball rests. The manual prints 'Right VUK Top' at 52 and 'Right VUK Bottom' at 53, the ROM has them the other way round. The ROM is right: 52's wire WHT-YEL ends at the switch beside the coil, and the ROM starts its two-ball play when 52 closes. The drawing of the assembly has switch 180-5064-00.",
		53: "The upper switch of the museum's kicker, in its chute just below the board. The ball passes it on the way in and out. The manual prints 'Right VUK Bottom' here and 'Right VUK Top' at 52; the ROM has them the other way round, and its name MUSEUM VUK TOP agrees with the wire WHT-GRN at this switch. The drawing of the chute has switch 180-5078-00.",
		55: "The bumper in front of the other two. The retained table has the contacts of its second and third bumper crossed.", 56: "The bumper at the right rear. The retained table has the contacts of its second and third bumper crossed.",
	}
	photographed = {50, 51, 52, 53}
	for number, cell in enumerate(printed["Switch matrix"], 1):
		if int(cell["Address"]) != number:
			raise ValueError("the switch matrix is out of order")
		name, row = cell["Printed name"], listed.get(number)
		used = row is not None and row["Printed name"] != "Not Used"
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		label = f"Unused Switch {number}" if not used else {15: "Left Flipper Button (copy of 84)", 16: "Right Flipper Button (copy of 82)", 52: "Museum VUK Bottom", 53: "Museum VUK Top"}.get(number, name)
		notes = [f"The matrix prints '{name}'" + (f", the list '{row['Printed name']}'." if row else ", the list 'Not Used' for 57 to 64.")]
		device: dict[str, Any] = {
			"id": spatial.device_id(("switch", number)), "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, S11_C, *((SCRIPT,) if used and number not in (1, 3, 4, 5, 6, 7, 15, 16, 53, 55, 56) else ()), *((PHOTOS,) if number in photographed else ())),
			"wiring": {"board": "CPU Board", "driver_transistor": column["Transistor"], "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if number in SWITCH_ROLES:
			device["roles"] = [SWITCH_ROLES[number]]
		if number in extra:
			notes.append(extra[number])
		device["physical"] = {"notes": ""}
		if used:
			device["normally_closed"] = False
			notes.append("The wiring diagram draws the contact open. With no address set the ROM's switch test shows NONE, and public 1 is the closed contact.")
			if row["Part number"] != "See Cabinet":
				device["physical"]["part_number"] = row["Part number"]
				if row["Part number"] in SWITCH_TYPES:
					device["physical"]["switch_type"] = SWITCH_TYPES[row["Part number"]]
			device["physical"]["quantity"] = 2 if number in (47, 48) else 1
		if number in FLIP_SWNO:
			button = {15: 84, 16: 82}[number]
			notes.append(f"PinMAME copies public {button}, the cabinet button, to this address at every update (FLIP1516 in degames.c). Write {button}, never this address. The machine has no switch at the end of a flipper's stroke.")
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
	for number, label, text in (
		(-7, "Step Button", "The manual calls it STEP. It is pressed for a moment: public 1 is the pressed button, and its contact rests open."),
		(-6, "Forward/Reverse Button", "The manual calls it FORWARD/REVERSE. It stays where it is put: public 0 is FORWARD, button up, where Step opens the audits and adjustments; public 1 is REVERSE, button down, where Step opens the diagnostics. The cabinet diagram prints CLOSED/OPENED below FOR/REV, so the contact is closed in FORWARD. " + gate),
	):
		out.append({
			"id": f"switch.diagnostic{number}", "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": numbered("pinmame.switch", number), "availability": "used", "roles": ["service.advance" if number == -7 else "service.diagnostic"], "normally_closed": number == -6,
			"physical": {"location": "coin door", "switch_type": "button", "quantity": 1, "notes": text}, "provenance": prov(MANUAL, S11_H, S11_C, *ROM), "spatial": nowhere("cabinet_or_service", MANUAL),
		})
	out += flipper_column_inputs(
		flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)", core_refs=(GAMES, CORE_H, CORE_C), button_refs=(MANUAL, SCRIPT, VPM_DE_LIBRARY_SOURCE, *ROM),
		button_notes={side: f"The {side} cabinet flipper button. The ROM's switch test shows it as switch {number}. The cabinet diagram draws its contact open." for side, number in (("left", 15), ("right", 16))},
		button_normally_closed=False, unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,),
	)
	out.append({
		"id": "dip.jumper-w7", "label": "Jumper J8 (W7 in PinMAME)", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": numbered("pinmame.dip", 0), "availability": "used", "provenance": prov(MANUAL, S11_C),
		"physical": {"quantity": 1, "location": "CPU board in the backbox", "notes": "A jumper, not a switch. CPU sheet 2 draws it between PA7 of the PIA at 11B and ground, with a pull-up of 4.7K. The manual's jumper table lists it as installed for this game: value 0, PinMAME's default. s11.c calls it W7, its name on Williams boards."},
		"spatial": nowhere("dip_switch", MANUAL, S11_C),
	})
	return out


def lamps() -> list[dict[str, Any]]:
	printed, out = tables("lamp-matrix.md"), []
	extra = {
		25: "The ROM calls 25, 26 and 27 BACKPANEL LEFT 1, 2 and 3.", 26: "The ROM calls 25, 26 and 27 BACKPANEL LEFT 1, 2 and 3.", 27: "The ROM calls 25, 26 and 27 BACKPANEL LEFT 1, 2 and 3.",
		38: "Two bulbs in two sockets below the long amber window. The ROM calls it JOKER 4 MILLION, the value that the rules give the mouth.", 50: "The list prints '(2)': two bulbs behind the moon of the backglass.",
		49: "The bulb stands on the clear ramp between its two channels, under a coloured cap. The manual has a red cap; one photographed machine has a green one.", 54: "The lamp in the start button.",
		55: "Behind the bat emblem on the roof of the museum. Two flash lamps of output 32 stand there too.", 36: "Under a coloured cap on the Joker's ramp, above his left eye.", 37: "Under a coloured cap on the Joker's ramp, above his right eye.",
	}
	for number, (cell, row) in enumerate(zip(printed["Lamp matrix"], printed["Lamp list"], strict=True), 1):
		if int(cell["Address"]) != number or int(row["Address"]) != number:
			raise ValueError("the lamp tables are out of order")
		column, line = printed["Columns"][(number - 1) // 8], printed["Rows"][(number - 1) % 8]
		used = cell["Printed name"] != "Not Used"
		label = f"Unused Lamp {number}" if not used else f"BATMAN, Letter {number - 56} ({'BATMAN'[number - 57]})" if 57 <= number <= 62 else {38: "Joker Insert"}.get(number, cell["Printed name"])
		notes = [f"The matrix prints '{cell['Printed name']}', the list '{row['Printed name']}'."]
		physical: dict[str, Any] = {"quantity": 2 if number in (38, 50) else 1} if used else {}
		if not used:
			notes.append("The ROM's lamp test says NOT USED as well.")
		elif number in INSERT_PANEL:
			physical["location"] = "insert panel behind the backglass"
		elif number == 54:
			physical["location"] = "cabinet"
		elif 25 <= number <= 29:
			physical["location"] = "back panel"
		else:
			physical["location"] = "playfield"
		if number in extra:
			notes.append(extra[number])
		device: dict[str, Any] = {
			"id": spatial.device_id(("lamp", number)), "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": number}, "aliases": numbered("pinmame.lamp", number), "availability": "used" if used else "unused",
			"provenance": prov(MANUAL, *(() if 50 <= number <= 54 else (SCRIPT,)), *((PHOTOS,) if number in (36, 37, 38, 49, 55) else ())), "physical": {**physical, "notes": " ".join(notes)},
			"wiring": {"board": "CPU Board", "driver_transistor": f"{column['Transistor']} / {line['Transistor']}", "drive_wire": column["Wire"], "drive_connection": column["CPU connector"], "return_wire": line["Wire"], "return_connection": line["CPU connector"]},
		}
		if not used:
			device["spatial"] = nowhere("unused", MANUAL, *ROM)
		elif number in INSERT_PANEL or number == 54:
			device["roles"] = ["cabinet.start-button-lamp" if number == 54 else "cabinet.insert-panel"]
			device["spatial"] = nowhere("cabinet_or_service", MANUAL)
		rom(device, "lamp", number)
		out.append(device)
	return out


def _coil(number: int, label: str, kind: str, notes: str, wiring: dict[str, Any] | None = None, refs: tuple[str, ...] = (MANUAL,), **physical: Any) -> dict[str, Any]:
	device: dict[str, Any] = {
		"id": OTHER_IDS.get(number) or spatial.device_id(("solenoid", number)), "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": number}, "aliases": numbered("pinmame.solenoid", number), "availability": "used",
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
		1: "in the board, two below Batman's head, lamp 15, and one below his chest, lamp 16", 2: "apart, one below the moon, lamp 20, and two below the floor of the clear ramp", 3: "below the round window of lamp 40", 4: "below the round window of lamp 48",
		5: "in four holes along the left edge", 6: "in three holes below the Joker's ramp", 7: "below the three starbursts at the left rear", 8: "behind the bat emblem on the roof of the museum",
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
			notes = f"Side A of drive {number}, coil {row['A coil type']}; the diagram calls it {row['A coil']}. {relay}" + {4: " The backbox wiring diagram calls it TURBO BOOST KICKER.", 6: " The backbox wiring diagram and the ROM call it MUSEUM VUK. The drawing of its assembly has coil 22-600."}.get(number, "")
			device = _coil(number, COIL_LABELS[number], "coil", notes, {**drive, "control_connection": f"{drive['control_connection']}, side A", "drive_wire": row["A wire"], "drive_connection": f"PPB {row['A connector']}", **power}, (MANUAL, SCRIPT), quantity=1,
				**({"part_number": COIL_PARTS[number]} if number in COIL_PARTS else {}), **({"assembly_part_number": ASSEMBLIES[number]} if number in ASSEMBLIES else {}))
			if number == 8:
				device["roles"] = ["cabinet.knocker"]
				device["physical"]["location"] = "cabinet"
				device["physical"]["notes"] += " The location drawing of the playfield has no 8A, and the parts list shows a knocker on its own bracket."
				device["spatial"] = nowhere("cabinet_or_service", MANUAL)
			out.append(device)
		lit = {**drive, "driver_transistor": row["Transistor"], "control_connection": f"{drive['control_connection']}, side B", "drive_wire": row["B wire"], "drive_connection": f"PPB {row['B connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"}
		insert = "insert" in row["B bulbs"]
		out.append(_coil(public, FLASH_LABELS[public], "flasher", f"Side B of drive {number}. Four bulbs: {row['B bulbs']}; types {row['B bulb types']}. " + ("Insert is the lamp panel behind the backglass; the others stand " if insert else "They stand ") + f"{places[number]}. " + ("Two other pages of the manual have another number in the panel; the wiring of the PPB board, the ROM's coil test and the sockets agree. " if number in (2, 7) else "") + relay,
			lit, (MANUAL, SCRIPT, PHOTOS), quantity=4, location="playfield and backbox" if insert else "playfield"))
	windows = {
		9: "one stands below the round window of lamp 32 and one below the floor of the clear ramp", 12: "the fourth stands below the insert of lamp 47", 13: "the other two stand at the ends of the long amber window, outside the two lamps 38", 14: "the fourth stands below the insert of lamp 56",
	}
	for row in printed["Flash lamps of their own drives"]:
		number = int(row["Drive"])
		where = f"Insert is the lamp panel behind the backglass; {windows[number]}."
		out.append(_coil(number, FLASH_LABELS[number], "flasher", f"Four bulbs: {row['Bulbs']}; types {row['Bulb types']}. {where} Their power comes through the contact of relay K1 that also feeds the flash lamps 25 to 32, and the ROM's coil test turns output 10 on for them too.",
			{"board": "CPU Board / PPB Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}", "drive_connection": f"PPB {row['PPB connector']}", "power_wire": "ORN", "power_connection": "PPB J6-4/5", "nominal_voltage_v": 32, "voltage_type": "dc"},
			(MANUAL, SCRIPT, PHOTOS), quantity=4, location="playfield and backbox"))
	for row in printed["Relays"]:
		number = int(row["Drive"])
		wiring = {"board": "CPU Board", "driver_transistor": row["Transistor"], "control_wire": row["Control wire"], "control_connection": f"CPU {row['CPU connector']}"}
		if number == 10:
			device = _coil(10, "Left/Right Relay K1", "relay", "Off: drives 1 to 8 work the coils, which PinMAME publishes at 1 to 8. On: they light the flash lamps, at 25 to 32. " "The ROM's coil test has no entry for it and turns it on for every flash lamp.", wiring, quantity=1, location="PPB board in the backbox")
			device["provenance"]["source_refs"] += ROM
			device["spatial"] = nowhere("internal_nonvisual", MANUAL)
		elif number == 11:
			device = _coil(11, "General Illumination", "gi", "The relay is on the power supply board and opens the strings: output 11 on means dark. In the runs the tilt turns it on until the next ball, and the light shows blink with it; the table's script does the same. All strings switch together, 6.3 VAC. "
				"The quantity counts the sockets of the playfield that the photographs of the undersides show. The strings also light the backbox and the coin door.",
				wiring, (MANUAL, SCRIPT, PHOTOS, *ROM), quantity=len(spatial.ILLUMINATION), location="playfield, backbox and coin door")
		elif number == 15:
			device = _coil(15, "Unfitted Ticket Dispenser", "virtual", "The diagrams call the drive an optional ticket dispenser, not used. The ROM's coil test names it and fires nothing at this step.")
			device.update(availability="unused", spatial=nowhere("virtual", MANUAL, *ROM))
		else:
			device = _coil(16, COIL_LABELS[16], "motor", "It switches the relay board 520-5010-00, which gives 28 VAC, WHT-RED, to the motor 515-5256-00-11 of the bar in front of the museum. The wiring given here is that of the relay. The motor turns a cam in one direction, so that the bar goes up and down in turn while the output is on. The ROM turns it on until the limit switch of the end that it wants closes, 51 for down and 50 for up. The ROM calls it RELAY: FOR BAR MOTOR and has a test of its own for it, the Museum Motor Test.",
				{**wiring, "power_wire": "RED", "power_connection": "Power Supply CN3-6/7", "nominal_voltage_v": 32, "voltage_type": "dc"}, (MANUAL, SCRIPT, *ROM), quantity=1, part_number="515-5256-00-11", assembly_part_number="515-5224-00")
		out.append(device)
	pia = {row["Drive"]: row["Source"] for row in printed["Where the CPU drives the special coils"]}
	table = {"Gate" if row["Table number"] == "22" else row["Coil"]: row for row in printed["Auxiliary solenoids"]}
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
			notes.append("It swings the blade of the ramp's diverter. The wiring diagram calls it GATE. The table of auxiliary solenoids prints 'Motor Circuit (See Schematic)' here, the text of the game before; the machine's only motor is at output 16. The drawing of the diverter's assembly has coil 27-1400.")
			device = _coil(number, COIL_LABELS[number], "coil", " ".join(notes), {**wiring, "power_wire": "RED", "power_connection": "Power Supply CN3-6", "nominal_voltage_v": 32, "voltage_type": "dc"}, (MANUAL, SCRIPT, *ROM), quantity=1, part_number=COIL_PARTS[number], assembly_part_number=ASSEMBLIES[number])
		else:
			device = _coil(number, COIL_LABELS[number], "coil", " ".join(notes), {**wiring, "power_wire": "RED", "power_connection": "Power Supply CN3-6", "nominal_voltage_v": 32, "voltage_type": "dc"}, quantity=1, part_number=COIL_PARTS[number], assembly_part_number=ASSEMBLIES[number])
		device["aliases"].append({"namespace": "manual.address", "value": row["Drive"]})
		out.append(device)
	game_on = _coil(23, "Game On", "control_signal", "The CPU's enable for the flippers and the special coils. It is on while a ball is in play and off after a tilt and between games.", refs=(S11_H, CORE_C, *ROM))
	game_on["spatial"] = nowhere("internal_nonvisual", S11_H)
	out.append(game_on)
	flippers = {row["Flipper"]: row for row in printed["Flippers"]}
	for number in range(45, 49):
		side, phase = "Right" if number < 47 else "Left", "Power" if number % 2 else "Hold"
		row = flippers[f"{side} Flipper"]
		device = _coil(number, f"{side} Flipper {phase} (made by PinMAME)", "virtual", f"PinMAME makes this state from the {side.lower()} button, public {82 if side == 'Right' else 84}, while 23 is on. The machine has one coil {row['Coil type']} for the {side.lower()} flipper, which the cabinet button switches through the flipper board; the CPU only closes the ground relay. Do not count the address as another coil.", refs=(CORE_C, MANUAL, VPM_DE_LIBRARY_SOURCE, *ROM))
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
	_kicks("the left vertical kicker kicks the ball up", 3)
	_kicks("the trough ejects the second ball", 2)
	_kicks("the ball launcher launches the second ball", 4)
	_kicks("the museum kicker kicks its ball up", 6, 16)
	for step, coil in (("left turbo bumper, switch 54", 17), ("center turbo bumper, switch 55", 18), ("right turbo bumper, switch 56", 19), ("left slingshot, switch 47", 20), ("right slingshot, switch 48", 21)):
		_kicks(step, coil)
	rows = [
		("bar-motor", "Bat Bar in Front of the Museum", "motorized", (16,), (49, 50, 51), "500-5386-00-11",
			"A wide target plate, 49, on a plate that slides up and down in the slanted opening in front of the Flugelheim Museum. A motor below the board turns a cam with a crank; 50 closes when the bar is up, 51 when it is down. Output 16 runs the motor through a relay. "
			"The bar starts up and shuts the museum. Each hit of the target gives a letter of BATMAN, lamps 57 to 62, two letters after the left return lane. With the word complete the ROM runs the motor until 51 closes, and the museum is open. In three of the eight runs the sixth hit started the motor; in the other five the award of a lane or a hole had completed the word before. When a ball closes 52, the ROM runs the motor again until 50 closes (six runs). "
			"The ROM turns 16 off within a tenth of a second after the limit switch closes, and it only looks at the switch of the end that it wants. If a recreation never closes that switch, the motor runs on."),
		("museum", "Flugelheim Museum", "kicker", (6,), (52, 53), ASSEMBLIES[6],
			"The ball drops into the slanted opening behind the bar, passes 53 in the chute and rests on 52, at the foot of a vertical kicker; output 6 throws it back up through the same opening. "
			"With one ball in play 52 makes the trough serve a second ball, which output 4 launches, and the first ball waits below. The ROM then starts the motor again to lower the bar and fires 6, four to eight seconds later. With both balls in play, 6 answered 52 within a tenth of a second in six of the eight runs, and was repeated about every 1.6 seconds while 52 stayed closed."),
		("ramp-diverter", "Ramp Diverter", "diverter", (22,), (29,), ASSEMBLIES[22],
			"A clear blade on a shaft where the ramp along the right edge divides. At rest it stands in line with the divider, so that a ball from the ramp runs down the left channel and drops into the right return lane. While output 22 is on, the blade swings across that channel and the ball runs down the straight one into the shooter lane, for another plunge at the skill shot. A spring brings it back. "
			"Lamp 49 stands beside it. In five of the eight runs the fifth shot and the sixth one through 29 fired 22, for 0.9 seconds each time."),
		("ramp", "Clear Ramp", "other", (), (28, 29), "500-5385-00-11",
			"Its centre entrance is on the Bat Cave, behind lamp 32, with the gate 28. It bends to the left rear, passes along the back panel and comes down the right edge through the gate 29 to the diverter. Shots collect the lit value of lamps 1 to 7 or spot a target. "
			"The plunged ball comes up the same part at the right edge and can fall through one of the three openings above the top lanes 17, 18 and 19, which is the skill shot."),
		("joker-face", "Joker Ramp", "toy", (), (36, 37, 38), "500-5388-00-11",
			"A short ramp at the left rear with the Joker's face. The ball falls through the left eye 36, the right eye 37 or the mouth 38, and the switch below each opening closes as it passes. A chute below the board, 535-5929-00, leads it to the foot of the vertical kicker at the left edge, 39. Both eyes light the mouth, lamps 38. Lamps 36 and 37 stand above the eyes."),
		("left-vuk", "Left Vertical Kicker", "kicker", (3,), (39,), ASSEMBLIES[3],
			"The hole at the left edge, the manual's Mystery Hole. The ball rests at its foot on 39, and output 3 kicks it up after about 2.6 seconds. Balls from the Joker's openings come out here too."),
		("ball-trough", "Outhole and Trough", "kicker", (1, 2), (10, 11, 12, 13), "500-5044-00",
			"Three balls. A ball that drains rests on the outhole switch 10, and output 1 throws it into the trough about half a second later, where the balls rest on 11, 12 and 13 from left to right. Output 2 ejects the ball at the right end into the shooter lane. It is repeated about every two seconds until the trough switch at the left end opens."),
		("turbo-boost-kicker", "Ball Launcher", "kicker", (4,), (14,), ASSEMBLIES[4],
			"A kicker at the front end of the shooter lane, the manual's Turbo Kicker. The player shoots the first ball with the plunger. In multiball the ROM fires output 4 by itself as soon as a ball rests on 14."),
		("left-three-bank", "Left Three-Bank Standup Targets", "other", (), (33, 34, 35), "500-5384-03", "Three stand-up targets at the left edge, Young Jack, with no coil. Each lights the lamp of the same number; the complete bank lights 40."),
		("right-three-bank", "Right Three-Bank Standup Targets", "other", (), (41, 42, 43), "500-5384-03", "Three stand-up targets at the right edge, Old Jack, with no coil. Each lights the lamp of the same number; the complete bank lights 48."),
		("turbo-bumpers", "Turbo Bumpers", "kicker", (17, 18, 19), (54, 55, 56), "500-5227-00",
			"Three bumpers, left, center and right; the center one is in front of the other two. The CPU fires 17, 18 and 19 in answer to 54, 55 and 56, in this order. The retained table has the contacts of its second and third bumper crossed."),
		("slingshots", "Slingshots", "kicker", (20, 21), (47, 48), ASSEMBLIES[20], "Two slingshots, each with two leaf switches on one address and one coil. Switch 47 is answered by output 20, the left one, and switch 48 by output 21, the right one."),
		("flippers", "Flippers", "other", (), (84, 82), "500-5177-71",
			"Two flippers, left 500-5177-72 and right 500-5177-71. Each cabinet button switches its coil through the flipper board; the CPU only closes the ground relay, public 23. Write 84 and 82. They appear at 47/48 and 45/46 while 23 is on."),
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
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PIN, "locator": "PinmameGetGames; btmn_103 and its clones btmn_101, btmn_106, btmn_f13 and btmn_g13", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		pinned(GAMES, "degames.c", "INITGAMES11 (77-80), FLIP1516 (88), de_128x16DMD (106-108), btmn (501-556)"),
		pinned(CORE_H, "core.h", "FLIP_SWNO, GEN_DEDMD16, CORE_FIRSTSSSOL 17, the output ranges and the flipper column"),
		pinned(CORE_C, "core.c", "core_updateSw: the copy of the flipper buttons and the states 45 to 48; core_getSol"),
		pinned(S11_C, "s11.c", "setSSSol with ssSolNo (537-556), updsol (558-575), the PIA lines of the special coils (618-623), pia2a_r (372)"),
		pinned(S11_H, "s11.h", "DE_COMPORTS (30-42), the game-on output and the two diagnostic buttons"),
	]


def sources() -> list[dict[str, Any]]:
	table, folder = spatial.GAME.table, f"external:pinmame-vpx-sources/{spatial.GAME.table.folder.as_posix()}"
	author = {"license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPin Workshop; based on Javier's table, with assets from Dark and the original playfield by 85vett"}
	return [
		*pinmame_sources(),
		{"id": MANUAL, "kind": "manual", "uri": "https://archive.org/details/Data_East_Batman_Manual", "sha256": MANUAL_SHA256, "original_filename": MANUAL_FILE, "source_id": "Data_East_Batman_Manual", "acquired_at": "2026-08-08T00:00:00Z",
			"locator": f"external:pinmame-manuals/by-machine/{ID}/archive-org/{MANUAL_FILE}; 70 pages", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by the Internet Archive",
			"excerpts": [
				excerpt("switch-matrix", "PDF pages 28, 29 and 52"), excerpt("lamp-matrix", "PDF pages 30, 31 and 53"), {**excerpt("coils-and-flashers", "PDF pages 32, 33, 40, 49 to 51, 57 and 65"), "image": LOCATIONS.as_posix(), "image_sha256": sha(ROOT / LOCATIONS),
					"image_derivation": f"{MANUAL_FILE} page 32, crop box 0.08,0.36,0.9,0.94 of the page, rendered at 300 dpi with pdftoppm, reduced to 900px wide grayscale, quality 55 WebP"},
				excerpt("cpu-jumpers-and-cabinet", "PDF pages 2, 46, 55 and 56"), excerpt("parts-and-assemblies", "PDF pages 35, 39 to 45, 67 and 68"), excerpt("rules", "PDF pages 8 to 10 and 27"),
			]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=195", "source_id": "195", "acquired_at": "2026-08-08T00:00:00Z", "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database contributors",
			"locator": "Machine 195, Batman, Data East, July 1991. Used for the identity and the date only."},
		*({"id": source, "kind": "runtime_scenario", "uri": "internal:" + runtime.OUTPUTS[driver].as_posix(), "sha256": sha(ROOT / runtime.OUTPUTS[driver]), "revision": PIN, "license": "NOASSERTION", "attribution": "Recorded with the pinned PinMAME and a ROM of the project's library",
			"locator": f"{'Two played games' if driver == 'btmn_g13' else 'Two walks through the service tests and two played games'} of {driver}, each from a new state directory. The raw runs are at external:pinmame-review-artifacts/{runtime.FOLDER}, manifest {runtime.FOLDER_MANIFEST}."} for driver, source in WALKS.items()),
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename.replace(' ', '%20')}", "sha256": table.sha256, "original_filename": table.filename, "known_working": True, "acquired_at": ACQUIRED, "locator": "VPW version 1.1, 952 x 1974 units", **author},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/vpxtool-extract/script.vbs", "sha256": table.script_sha256, "known_working": True, "acquired_at": ACQUIRED, "locator": "The table's script", **author, "excerpts": [excerpt("script-bindings", "lines 198-235, 285-355, 795-840, 1180-1235, 1274-1523 and 4200-4215")]},
		{"id": EXTRACTION, "kind": "vpx_table", "uri": f"{folder}/vpxtool-extract", "sha256": table.manifest_sha256, "acquired_at": ACQUIRED, "locator": f"vpxtool extraction, {table.file_count} files, {table.byte_count} bytes; tools/build_external_evidence_manifest.py computes the digest over the extraction's files", **author},
		{"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256, "original_filename": "de.vbs", "acquired_at": "2026-09-25T23:32:01Z", "locator": f"The library that the script loads; core.vbs beside it has the SHA-256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "VPinMAME script library maintainers", "excerpts": [excerpt("vpm-script-library-flippers", "de.vbs lines 33-36, 62-79 and 94-111; core.vbs lines 2061-2062, 2090, 2101-2102, 2106-2119 and 2312; script.vbs lines 182, 188, 192-193, 264, 271, 374-440 and 443-465")]},
		{"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{spatial.GAME.picture_folders[0][1].as_posix()}", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": ACQUIRED, "locator": "Photographs of bare boards, of undersides and of whole machines. The digest is that of the folder's manifest; sources.json gives every picture's address", "license": "NOASSERTION", "rights": "NOASSERTION",
			"attribution": "Pinside members and the contributors of the Internet Pinball Database", "excerpts": [excerpt("spatial-method", "How the places were measured")]},
	]


SHARED = "GEN_DEDMD16, the 128x16 display, FLIP1516 and the DE2S sound board with the same three sound ROMs"


def drivers() -> list[dict[str, Any]]:
	row = lambda name, title, notes, **more: {"id": name, "description": f"Batman ({title})", "year": "1991", "manufacturer": "Data East", "flags": 0, "physical_compatibility": "identical", "variant_notes": notes, **more}
	same = "Its service tests name every address as 1.03 does, and the same game fires the same coils."
	return [
		row("btmn_101", "1.01", f"Firmware 1.01: the CPU ROMs batcpub5.101 and batcpuc5.101, both of 32 KB, which PinMAME loads with DE_ROMSTART88, and the display ROM of 1.03. It shares {SHARED}. {same}", clone_of="btmn_103"),
		row("btmn_103", "1.03", f"Firmware 1.03: the CPU ROMs batcpub5.103 and batcpuc5.103 and the display ROM batdsp.102, with {SHARED}."),
		row("btmn_106", "1.06", f"Firmware 1.06: the CPU ROMs b5_a106.128 and c5_a106.256 and the display ROM of 1.03. It shares {SHARED}. {same}", clone_of="btmn_103"),
		row("btmn_f13", "1.03 French", f"Firmware 1.03 in French: the CPU ROM batccpuf.103 at C5 and the display ROM bat_dspf.103. It shares {SHARED}. The set is not in the project's library and was not run.", clone_of="btmn_103"),
		row("btmn_g13", "1.03 German", f"Firmware 1.03 in German: the CPU ROM batccpug.103 at C5 and the display ROM bat_dspg.104. It shares {SHARED}. The same game fires the same coils; its service tests were not walked through.", clone_of="btmn_103"),
	]


def build_machine() -> dict[str, Any]:
	first, second, third, german = (readings(driver) for driver in ("btmn_103", "btmn_101", "btmn_106", "btmn_g13"))
	if first != second or first != third or german[1] != first[1]:
		raise ValueError("the evidence of the ROMs differs")
	ins, outs = inputs(), lamps() + solenoids()
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in ins + outs}
	relay = [{"id": f"relationship.left-right-relay-{n - 24}" if n > 24 else f"relationship.relay-k1-{n}", "kind": "relay_gated", "source": devices["pinmame.output.solenoid", 10], "destination": devices["pinmame.output.solenoid", n], "provenance": prov(MANUAL, S11_C, *ROM)} for n in (9, 12, 13, 14, *range(25, 33))]
	machine = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": ID, "name": "Batman", "manufacturer": "Data East", "year": 1991, "kind": "physical_pinball", "ipdb_id": 195, "opdb_id": "GrOpb-MQ7w1", "playfield": {"width": 952.0, "height": 1974.0, "units": "vpx"}},
		"controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x2000", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {name: "validated" for name in DIMENSIONS}},
		"drivers": drivers(), "inputs": ins, "outputs": outs,
		"displays": [{"id": "display.dmd", "label": "128x16 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 16, "physical_location": "cabinet_or_service", "spatial": nowhere("cabinet_or_service", PHOTOS, GAMES), "provenance": prov(PHOTOS, GAMES, *ROM)}],
		"mechanisms": mechanisms(devices),
		"relationships": relay + flipper_column_relationships(flip_swno=FLIP_SWNO, matrix_ids={n: devices["pinmame.input.switch", n] for n in FLIP_SWNO}, refs=(CORE_C, GAMES)),
		"sources": sources(), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": [],
	}
	return spatial.apply(machine, ROOT)


def build_report(machine: dict[str, Any]) -> dict[str, Any]:
	data = spatial.report(machine, ROOT)
	data["blockers"] = []
	data["promotion_decision"] = {"status": "author_ready", "author_ready": True, "reason": "Every placement is measured on photographs and checked on others, except four on the clear ramp: the exit gate and three flash lamps come from the manual's drawing of the ramp alone, laid over the board by thirteen photographed parts that enclose them."}
	return data


def desired() -> dict[Path, str]:
	machine = build_machine()
	report = build_report(machine)
	rows = [row["provenance"]["status"] for item in machine["inputs"] + machine["outputs"] for row in item.get("spatial", {}).get("placements", [])]
	if set(rows) != {"validated"}:
		raise ValueError("a placement is not validated")
	return {
		MACHINE: text_json(machine), SEED: text_json(machine), REPORT: text_json(report), KNOWLEDGE: (ROOT / KNOWLEDGE_SEED).read_text(encoding="utf-8").replace("{placed}", str(len(rows))),
		REPORT.with_suffix(".md"): spatial.report_markdown(report).rstrip("\n") + "\n",
	}


def verify_external() -> None:
	roots = {name: Path(os.environ[name]) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT") if os.environ.get(name)}
	if "PINMAME_MANUALS_ROOT" in roots and sha(roots["PINMAME_MANUALS_ROOT"] / "by-machine" / ID / "archive-org" / MANUAL_FILE) != MANUAL_SHA256:
		raise ValueError("the retained manual changed")
	if "PINMAME_REVIEW_ARTIFACTS_ROOT" in roots and check_manifest(roots["PINMAME_REVIEW_ARTIFACTS_ROOT"] / runtime.FOLDER, "btmn_103") != runtime.FOLDER_MANIFEST:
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

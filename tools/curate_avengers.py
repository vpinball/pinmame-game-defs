"""Build author-ready Avengers Pro and Limited Edition machine definitions."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes
# Callers import this file both as a script's sibling and through the tools package.
if str(Path(__file__).resolve().parent) not in sys.path:
	sys.path.insert(0, str(Path(__file__).resolve().parent))
import avengers_le_spatial as le_spatial


ROOT = Path(__file__).resolve().parents[1]
# Where the seeds are read; ROOT is where the records are written.
SOURCE_ROOT = ROOT
CATALOG = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG["drivers"] if driver["id"].startswith("avs_")}

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
VPX_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
LE_MANUAL = "manual.avengers-limited-edition"
PRO_MANUAL = "manual.avengers-pro"
LE_SCRIPT = "vpx.avengers-le.jp-salas-v600"
PRO_SCRIPT = "vpx.avengers-pro.vpw-1-3-1"
LE_RUNTIME = "runtime.avengers-le.boot-start"
PRO_RUNTIME = "runtime.avengers-pro.boot-start"
RUNTIME_PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
# The LE switch test names 58 RIGHT ORBIT and 61 NOT USED; the Pro control run names the reverse,
# which is why the LE switch-location drawing, which numbers the right orbit 61, follows the Pro.
LE_SWITCH_TEST = "runtime.avengers-le.avs-170h.switch-test"
PRO_SWITCH_TEST_CONTROL = "runtime.avengers-pro.avs-170.switch-test"

LE_DRIVER_IDS = {"avs_120h", "avs_140h", "avs_170h", "avs_170hc"}
PRO_DRIVER_IDS = {"avs_110", "avs_140", "avs_170", "avs_170c"}

# This base generator owns the fail-closed LE bundle.  Pro definitions and
# knowledge may be built from the pure helpers below, but their files belong
# to the separately reviewed Pro curation flow and are deliberately absent
# from this output manifest.
LE_MACHINE_ID = "stern.avengers-limited-edition.2012"
LE_PARTIAL_PATH = Path("machines/partial/stern/avengers-limited-edition-2012.json")
LE_AUTHOR_READY_PATH = Path("machines/author-ready/stern/avengers-limited-edition-2012.json")
LE_EVIDENCE_PATH = Path("evidence/runtime/sam/avengers-limited-edition-boot-start.json")
LE_KNOWLEDGE_PATH = Path("knowledge/stern/avengers-limited-edition-2012.md")
LE_SPATIAL_AUDIT_PATH = Path("reports/spatial/stern/avengers-limited-edition-2012.json")
LE_SPATIAL_REPORT_PATH = Path("reports/spatial/stern/avengers-limited-edition-2012.md")
LE_LEGACY_STUB_PATHS = (
	Path("machines/stubs/avs_170h.json"),
	Path("knowledge/stubs/avs_170h.md"),
)


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*source_refs: str) -> dict[str, object]:
	return {"status": "validated", "source_refs": list(source_refs)}


def aliases(namespace: str, value: int | str, manual_value: str | None = None) -> list[dict[str, str]]:
	result = [{"namespace": namespace, "value": str(value)}]
	if manual_value is not None:
		result.append({"namespace": "manual.address", "value": manual_value})
	return result


MATRIX_RETURN = [
	("WHT-BRN", "J6-P9"), ("WHT-RED", "J6-P8"), ("WHT-ORG", "J6-P7"), ("WHT-YEL", "J6-P6"),
	("WHT-GRN", "J6-P5"), ("WHT-BLU", "J6-P3"), ("WHT-VIO", "J6-P2"), ("WHT-GRY", "J6-P1"),
	("TAN-BLK", "J12-P9"), ("TAN-RED", "J12-P8"), ("TAN-ORG", "J12-P7"), ("TAN-YEL", "J12-P6"),
	("TAN-GRN", "J12-P4"), ("TAN-BLU", "J12-P3"), ("TAN-VIO", "J12-P2"), ("TAN-WHT", "J12-P1"),
]
MATRIX_DRIVE = [("GRN-BRN", "J1-P1"), ("GRN-RED", "J1-P3"), ("GRN-ORG", "J1-P4"), ("GRN-YEL", "J1-P5")]

COMMON_SWITCHES: dict[int, tuple[str, str, bool, bool]] = {
	7: ("Tesseract standup #1", "microswitch", True, False),
	10: ("Left top lane", "microswitch", True, False),
	11: ("Center top lane", "microswitch", True, False),
	12: ("Right top lane", "microswitch", True, False),
	13: ("Tesseract standup #3", "microswitch", True, False),
	14: ("Tesseract standup #2", "microswitch", True, False),
	15: ("Tournament start", "button", False, False),
	16: ("Start", "button", False, False),
	24: ("Left outlane", "microswitch", True, False),
	25: ("Left return lane", "microswitch", True, False),
	26: ("Left slingshot", "leaf", True, False),
	27: ("Right slingshot", "leaf", True, False),
	28: ("Right return lane", "microswitch", True, False),
	29: ("Right outlane", "microswitch", True, False),
	30: ("Left pop bumper", "leaf", True, False),
	31: ("Right pop bumper", "leaf", True, False),
	32: ("Bottom pop bumper", "leaf", True, False),
	33: ("Left inner loop", "microswitch", True, False),
	34: ("Shield target", "microswitch", True, False),
	35: ("Right 2-bank target top", "microswitch", True, False),
	36: ("Right 2-bank target bottom", "microswitch", True, False),
	41: ("Hulk wheel opto #1", "opto", True, False),
	42: ("Hulk wheel opto #2", "opto", True, False),
	43: ("Left ramp exit", "microswitch", True, False),
	44: ("Center spinner", "other", True, False),
	45: ("Tesseract wheel #1", "opto", True, False),
	46: ("Tesseract wheel #2", "opto", True, False),
	47: ("Left orbit", "microswitch", True, False),
	48: ("Right ramp exit", "microswitch", True, False),
	49: ("Loki lock 1 bottom", "opto", False, True),
	50: ("Loki lock 2", "opto", False, True),
	51: ("Loki lock 3", "opto", False, True),
	52: ("(H)ULK drop target", "microswitch", False, False),
	53: ("H(U)LK drop target", "microswitch", False, False),
	54: ("HU(L)K drop target", "microswitch", False, False),
	55: ("HUL(K) drop target", "microswitch", False, False),
	57: ("Hulk platter", "microswitch", False, False),
	62: ("Hulk eject", "microswitch", False, False),
	63: ("Hulk target", "microswitch", True, False),
}


# The two drop banks and the two ramp exits, whose part numbers are opto boards and opto transceivers.
LE_OPTO_SWITCHES = (1, 2, 3, 4, 43, 48, 52, 53, 54, 55)
PRO_OPTO_SWITCHES = (43, 52, 53, 54, 55)
PRO_SWITCH_NOTES = {
	**{number: "One opto board, 520-5252-04, reads the four targets of the bank." for number in (52, 53, 54, 55)},
	21: "One beam of the trough's two-beam opto boards, 515-0173-00 and 515-0174-00. The other three ball positions are micro switches.",
	22: "One beam of the trough's two-beam opto boards, 515-0173-00 and 515-0174-00.",
	43: "An opto transceiver pair, 500-6775-01, above the playfield.",
	44: "A micro switch, 180-5010-04, above the playfield.",
	48: "The switch matrix prints a micro switch below the playfield, 180-5087-00. The Limited Edition's matrix prints the same, but the parts list of its right upper ramp names an opto pair there. The Pro manual has no ramp assembly to compare.",
}
LE_SWITCH_NOTES = {
	**{number: "One opto board, 520-5252-04, reads the four targets of the bank." for number in (1, 2, 3, 4, 52, 53, 54, 55)},
	22: "One beam of the trough's two-beam opto boards, 515-0173-00 and 515-0174-00. The other five ball positions are micro switches.",
	23: "One beam of the trough's two-beam opto boards, 515-0173-00 and 515-0174-00.",
	43: "An opto transceiver pair, 500-6775-01, on the floor of the left upper ramp.",
	44: "A micro switch, 180-5010-04, above the playfield.",
	48: "The parts list of the right upper ramp names an opto transceiver pair, 500-6775-01, on the ramp's floor. The switch matrix prints a micro switch below the playfield, 180-5087-00. The assembly is followed here.",
}


def switch_specs(limited_edition: bool) -> dict[int, tuple[str, str, bool, bool]]:
	specs = dict(COMMON_SWITCHES)
	for number, letter in enumerate(("(T)HOR", "T(H)OR", "TH(O)R", "THO(R)"), start=1):
		specs[number] = (f"{letter} {'drop target' if limited_edition else 'target'}", "microswitch", not limited_edition, False)
	for number in LE_OPTO_SWITCHES if limited_edition else PRO_OPTO_SWITCHES:
		label, _, pulse, closed = specs[number]
		specs[number] = (label, "opto", pulse, closed)
	specs[44] = ("Center spinner", "microswitch", True, False)
	if limited_edition:
		specs.update({
			8: ("Bridge motor down", "microswitch", False, False),
			9: ("Bridge motor up", "microswitch", False, False),
			17: ("Trough #6 left", "microswitch", False, False),
			18: ("Trough #5", "microswitch", False, False),
			19: ("Trough #4", "microswitch", False, False),
			20: ("Trough #3", "microswitch", False, False),
			21: ("Trough #2", "microswitch", False, False),
			22: ("Trough #1 right", "opto", False, False),
			23: ("Trough jam", "opto", False, False),
			58: ("Right orbit", "microswitch", True, False),
		})
	else:
		specs.update({
			18: ("Trough #4 left", "microswitch", False, False),
			19: ("Trough #3", "microswitch", False, False),
			20: ("Trough #2", "microswitch", False, False),
			21: ("Trough #1 right", "opto", False, False),
			22: ("Trough jam", "opto", False, False),
			23: ("Shooter lane", "microswitch", False, False),
			61: ("Right orbit", "microswitch", True, False),
		})
	return specs


def matrix_switch(number: int, manual: str, script: str, limited_edition: bool) -> dict[str, object]:
	specs = switch_specs(limited_edition)
	spec = specs.get(number)
	used = spec is not None
	label = spec[0] if spec else f"Unused matrix switch {number}"
	row, column = divmod(number - 1, 16)
	result = {
		"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases("pinmame.switch", number, str(number)),
		"normally_closed": spec[3] if spec else False, "pulse": spec[2] if spec else False,
		"availability": "used" if used else "unused",
		"physical": {"switch_type": spec[1] if spec else "unknown"},
		"wiring": {"board": "CPU/Sound board", "drive_wire": MATRIX_DRIVE[row][0], "drive_connection": MATRIX_DRIVE[row][1], "return_wire": MATRIX_RETURN[column][0], "return_connection": MATRIX_RETURN[column][1]},
		"provenance": provenance(manual, script),
	}
	if not limited_edition and number in {18, 19, 20, 21}:
		result["roles"] = ["ball.position"]
	elif not limited_edition and number == 22:
		result["roles"] = ["ball.jam"]
	if number in (notes := LE_SWITCH_NOTES if limited_edition else PRO_SWITCH_NOTES):
		result["physical"]["notes"] = notes[number]
	if limited_edition and number == 58:
		result["physical"]["notes"] = (
			"The LE switch matrix grid names 58 RIGHT ORBIT and the known-working LE script drives sw58 from the "
			"right-orbit trigger. The LE switch-location drawing numbers the same switch 61, which is the Pro's "
			"number for it: in hash-pinned switch-test runs the LE ROM avs_170h prints RIGHT ORBIT (wires GRN-YEL / "
			"TAN-RED) for public 58 and NOT USED for 61, while the Pro ROM avs_170 prints the reverse."
		)
		result["provenance"] = provenance(manual, script, LE_SWITCH_TEST, PRO_SWITCH_TEST_CONTROL)
	if limited_edition and number == 61:
		result["physical"]["notes"] = (
			"The LE ROM avs_170h's switch test prints NOT USED for public 61 (wires GRN-YEL / TAN-GRN). The 61 callout "
			"on the LE switch-location drawing is the Pro's number for the right orbit switch, which the LE wires to "
			"58; the Pro ROM avs_170 prints RIGHT ORBIT for 61 and NOT USED for 58."
		)
		result["provenance"] = provenance(manual, script, LE_SWITCH_TEST, PRO_SWITCH_TEST_CONTROL)
	return result


def conflicts(limited_edition: bool, manual: str, script: str) -> list[dict[str, object]]:
	# The LE's one conflict, the upper-right-orbit address (58 against the drawing's 61), was settled by the
	# LE and Pro ROMs' own switch tests on 2026-10-01; see switches 58 and 61.
	return []


def dedicated_switch(device: int, manual_number: int, label: str, availability: str, switch_type: str, normally_closed: bool, manual: str, script: str) -> dict[str, object]:
	refs = (manual, script, CORE_SOURCE) if availability != "unused" else (manual, CORE_SOURCE)
	return {
		"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": device},
		"aliases": aliases("pinmame.switch", device, f"D-{manual_number}"),
		"normally_closed": normally_closed, "pulse": False, "availability": availability,
		"physical": {"switch_type": switch_type}, "provenance": provenance(*refs),
	}


def inputs(manual: str, script: str, limited_edition: bool) -> list[dict[str, object]]:
	items = [matrix_switch(number, manual, script, limited_edition) for number in range(1, 65)]
	dedicated = [
		(65, 1, "Left coin chute", "used", "button", False), (66, 2, "Center coin chute", "used", "button", False),
		(67, 3, "Right coin chute", "used", "button", False), (68, 4, "Fourth coin chute", "used", "button", False),
		(69, 5, "Fifth coin chute", "optional", "button", False), (70, 6, "Unused dedicated switch D6", "unused", "unknown", False),
		(71, 7, "Unused dedicated switch D7", "unused", "unknown", False), (72, 8, "Unused dedicated switch D8", "unused", "unknown", False),
		(84, 9, "Left flipper button", "used", "button", False), (83, 10, "Left flipper end-of-stroke", "used", "leaf", True),
		(82, 11, "Right flipper button", "used", "button", False), (81, 12, "Right flipper end-of-stroke", "used", "leaf", True),
		(88, 13, "Unused dedicated switch D13", "unused", "unknown", False), (87, 14, "Unused dedicated switch D14", "unused", "unknown", False),
		(86, 15, "Shooter lane" if limited_edition else "Unused dedicated switch D15", "used" if limited_edition else "unused", "microswitch" if limited_edition else "unknown", False),
		(85, 16, "Unused dedicated switch D16", "unused", "unknown", False),
		(-7, 17, "Pendulum tilt", "used", "tilt", False), (-6, 18, "Slam tilt", "used", "tilt", True),
		(-5, 19, "Ticket notch", "optional", "microswitch", False), (-4, 20, "Unused dedicated switch D20", "unused", "unknown", False),
		(-3, 21, "Coin-door Back button", "used", "button", False), (-2, 22, "Coin-door Minus button", "used", "button", False),
		(-1, 23, "Coin-door Plus button", "used", "button", False), (0, 24, "Coin-door Select button", "used", "button", False),
	]
	for args in dedicated:
		items.append(dedicated_switch(*args, manual, script))
	for number in range(1, 9):
		items.append({
			"id": f"switch.dip-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch",
			"binding": {"group": "pinmame.input.dip", "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"),
			"availability": "used", "physical": {"switch_type": "dip", "location": "CPU/Sound board"},
			"provenance": provenance(manual, CORE_SOURCE),
		})
	return items


COMMON_MAIN_COILS = {
	1: ("Trough up-kicker", "coil", "used"), 2: ("Auto launch", "coil", "used"),
	3: ("Hulk counterclockwise", "coil", "used"), 4: ("Hulk clockwise", "coil", "used"),
	5: ("Hulk eject", "coil", "used"), 7: ("Left orbit control gate", "coil", "used"),
	8: ("Shaker motor", "motor", "optional"), 9: ("Left pop bumper", "coil", "used"),
	10: ("Right pop bumper", "coil", "used"), 11: ("Bottom pop bumper", "coil", "used"),
	13: ("Left slingshot", "coil", "used"), 14: ("Right slingshot", "coil", "used"),
	15: ("Left flipper", "coil", "used"), 16: ("Right flipper", "coil", "used"),
	18: ("Left-side flasher", "flasher", "used"), 19: ("Right-side flasher", "flasher", "used"),
	20: ("Slingshot flashers", "flasher", "used"), 21: ("Hulk flasher", "flasher", "used"),
	24: ("Coin meter", "coil", "optional"), 25: ("Pop-bumper flasher", "flasher", "used"),
	26: ("Tesseract flasher", "flasher", "used"), 27: ("Backpanel left flasher", "flasher", "used"),
	28: ("Backpanel flasher #2", "flasher", "used"), 29: ("Backpanel flasher #3", "flasher", "used"),
	30: ("Backpanel flasher #4", "flasher", "used"), 31: ("Backpanel flasher #5", "flasher", "used"),
	32: ("Backpanel right flasher", "flasher", "used"),
}

PRO_MAIN_OVERRIDES = {
	6: ("Center 4-bank drop reset", "coil", "used"), 12: ("Left ramp control gate", "coil", "used"),
	17: ("Hulk arms", "coil", "used"), 22: ("Loki lockup", "coil", "used"), 23: ("Hulk magnet", "magnet", "used"),
}
LE_MAIN_OVERRIDES = {
	6: ("Left 4-bank drop reset", "coil", "used"), 12: ("Loki lockup", "coil", "used"),
	17: ("Blue GI LED relay", "relay", "used"), 22: ("Bridge motor", "motor", "used"), 23: ("Bridge motor relay", "relay", "used"),
}

MAIN_CONTROL = [
	"BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY",
	"BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLU", "ORG-GRY", "ORG-VIO",
	"VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-WHT", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY",
	"BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY",
]
MAIN_CONTROL_CONNECTION = [
	"J8-P1", "J8-P3", "J8-P4", "J8-P5", "J8-P6", "J8-P7", "J8-P8", "J8-P9",
	# Both charts print J8 on these rows too; the Limited Edition's corrects the first two by hand to J9.
	"J9-P1", "J9-P2", "J9-P4", "J9-P5", "J9-P6", "J9-P7", "J9-P8", "J9-P9",
	"J7-P2", "J7-P3", "J7-P4", "J7-P6", "J7-P7", "J7-P8", "J7-P9", "J7-P10",
	"J6-P1", "J6-P2", "J6-P3", "J6-P4", "J6-P5", "J6-P6", "J6-P7", "J6-P8",
]

MAIN_PARTS = {
	1: "26-1200 / 090-5044-ND", 2: "24-940 / 090-5036-ND", 3: "23-800 / 090-5001-ND", 4: "23-800 / 090-5001-ND",
	5: "26-1200 / 090-5044-ND", 6: "25-1240 / 090-5034-ND", 7: "32-1250 / 090-5060-01-ND", 8: "502-5027-00",
	9: "26-1200 / 090-5044-ND", 10: "26-1200 / 090-5044-ND", 11: "26-1200 / 090-5044-ND", 13: "26-1200 / 090-5044-ND",
	14: "26-1200 / 090-5044-ND", 15: "22-1080 / 090-5032-ND", 16: "22-1080 / 090-5032-ND",
}
PRO_PARTS = {
	12: "515-6596-00-ND", 17: "24-940 / 090-5036", 22: "26-1200 / 090-5044-ND", 23: "22-650 / 090-5076-00",
	**{address: "#89 bulb / 165-5000-89" for address in (18, 19, 25, *range(27, 33))}, **{address: "#906 bulb / 165-5004-00" for address in (20, 21, 26)},
}
PRO_COIL_NOTES = {
	12: "The coil chart lists the whole gate assembly, 515-6596-00-ND, not a winding.",
	17: "The row's part number is overprinted by the next row; the wire gauge and the part number are legible.",
}


def main_wiring(address: int, limited_edition: bool) -> dict[str, object]:
	if address in (15, 16):
		# The fused end of the flipper supply, RED-YEL, which the chart also prints.
		power_wire, power_connection, voltage, voltage_type = "GRY-YEL" if address == 15 else "BLU-YEL", "J10-P6/7", 50, "dc"
	elif address <= 14 and address != 8:
		power_wire, power_connection, voltage, voltage_type = "YEL-VIO", "J10-P9/10", 50, "dc"
	elif address == 8:
		power_wire, power_connection, voltage, voltage_type = "RED-WHT", "J17-P7", 16, "ac"
	elif address in (17, 22) or (limited_edition and address == 23):
		power_wire, power_connection, voltage, voltage_type = "BRN", "J7-P1", 20, "dc"
	elif address == 23:
		power_wire, power_connection, voltage, voltage_type = "VIO-YEL", "J10-P8", 50, "dc"
	elif address == 24:
		power_wire, power_connection, voltage, voltage_type = "RED", "J16-P4-8", 5, "dc"
	else:
		power_wire, power_connection, voltage, voltage_type = "ORG", "J6-P10", 20, "dc"
	return {
		"board": "I/O Power Driver board", "driver_transistor": f"Q{address}",
		"power_wire": power_wire, "power_connection": power_connection, "control_wire": MAIN_CONTROL[address - 1],
		"control_connection": MAIN_CONTROL_CONNECTION[address - 1], "nominal_voltage_v": voltage, "voltage_type": voltage_type,
	}


def output(address: int, label: str, kind: str, availability: str, group: str, refs: tuple[str, ...], manual_address: str, output_id: str | None = None, physical: dict[str, object] | None = None, wiring: dict[str, object] | None = None) -> dict[str, object]:
	result: dict[str, object] = {
		"id": output_id or f"device.{slug(label)}", "label": label, "kind": kind,
		"binding": {"group": group, "device": address},
		"aliases": aliases("pinmame.lamp" if group.endswith("lamp") else "pinmame.gi" if group.endswith("gi") else "pinmame.solenoid", address, manual_address),
		"availability": availability, "provenance": provenance(*refs),
	}
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


LE_AUX = {
	51: (41, "Center 4-bank drop reset", "coil", "used", "25-1240 / 090-5034-ND", "YEL-VIO", "ORG-GRY", 50),
	52: (42, "Right ramp control gate", "coil", "used", "32-1800 / 515-8595-01-ND", "YEL-VIO", "ORG-RED", 50),
	53: (43, "Left ramp control gate", "coil", "used", "32-1800 / 515-8595-01-ND", "YEL-VIO", "ORG-BLU", 50),
	54: (44, "Hulk magnet", "magnet", "used", "22-650 / 090-5076-00", "VIO-YEL", "ORG-BRN", 50),
	55: (45, "Green GI LED relay", "relay", "used", "190-5004-00", "GRY", "ORG-GRN", 20),
	56: (46, "Hulk arms", "coil", "used", "24-940 / 090-5036-ND-NLB", "YEL-VIO", "ORG-BLK", 50),
	57: (47, "Right orbit control gate", "coil", "used", "32-1250 / 090-5060-01-ND", "YEL-VIO", "ORG-VIO", 50),
	58: (48, "Red GI LED relay", "relay", "used", "190-5004-00", "GRY", "ORG-YEL", 20),
}


def coils(manual: str, script: str, limited_edition: bool) -> list[dict[str, object]]:
	coil_specs = dict(COMMON_MAIN_COILS)
	coil_specs.update(LE_MAIN_OVERRIDES if limited_edition else PRO_MAIN_OVERRIDES)
	items = []
	for address in range(1, 33):
		label, kind, availability = coil_specs[address]
		physical: dict[str, object] = {"location": "Playfield, cabinet, or backpanel as shown on the manual coil-location map"}
		part = MAIN_PARTS.get(address) or (None if limited_edition else PRO_PARTS.get(address))
		if part:
			physical["part_number"] = part
		if not limited_edition and address in PRO_COIL_NOTES:
			physical["notes"] = PRO_COIL_NOTES[address]
		refs = (manual, script, CORE_SOURCE) if availability != "unused" else (manual, CORE_SOURCE)
		items.append(output(address, label, kind, availability, "pinmame.output.solenoid", refs, str(address), physical=physical, wiring=main_wiring(address, limited_edition)))
	items.append(output(33, "PinMAME SAM game-on state", "virtual", "used", "pinmame.output.solenoid", (CORE_SOURCE, LE_RUNTIME if limited_edition else PRO_RUNTIME), "33", output_id="virtual.game-on", physical={"notes": "SAM_FASTFLIPSOL synthetic state used for low-latency flipper gating; not a physical I/O Power Driver transistor."}))
	if limited_edition:
		for public_address, (physical_address, label, kind, availability, part, power_wire, control_wire, voltage) in LE_AUX.items():
			items.append(output(
				public_address, label, kind, availability, "pinmame.output.solenoid", (manual, script, CORE_SOURCE), str(physical_address),
				physical={"part_number": part, "location": "Avengers LE eight-transistor auxiliary driver assembly"},
				wiring={"board": "520-5325-00 eight-transistor auxiliary driver board", "driver_transistor": f"Q{public_address - 50}", "power_wire": power_wire, "control_wire": control_wire, "nominal_voltage_v": voltage, "voltage_type": "dc"},
			))
	else:
		for address, label in ((53, "Unpopulated LE left-ramp gate channel"), (54, "Unpopulated LE Hulk-magnet channel")):
			items.append(output(address, label, "virtual", "unused", "pinmame.output.solenoid", (PRO_MANUAL, PRO_RUNTIME, CORE_SOURCE), str(address), output_id=f"virtual.unpopulated-le-channel-{address}", physical={"notes": "The shared Pro ROM toggled this LE-compatible custom channel during the isolated run, but the Pro cabinet has no corresponding auxiliary board transistor or physical device."}))
	return items


LE_LAMPS = {
	1: "THO(R)", 2: "TH(O)R", 3: "T(H)OR", 4: "(T)HOR", 5: "Captain America", 6: "Thor", 7: "Hawkeye", 8: "Hulk",
	9: "Black Widow", 10: "Iron Man", 11: "Tesseract standup", 12: "Left inner loop red", 14: "Left return lane", 15: "Left outlane",
	16: "Shoot again", 17: "Captain America #1 bottom", 18: "Captain America #2", 19: "Captain America #3", 20: "Captain America #4",
	21: "Hulk target arrow", 22: "Special", 23: "Left orbit purple", 24: "Hawkeye #4", 25: "Hawkeye #3", 26: "Hawkeye #2",
	27: "Hawkeye #1 bottom", 28: "Black Widow #4", 29: "Black Widow #3", 30: "Black Widow #2", 31: "Left ramp red",
	32: "Black Widow #1 bottom", 33: "HUL(K)", 34: "HU(L)K", 35: "H(U)LK", 36: "(H)ULK", 37: "Extra ball",
	38: "Tesseract standup left", 39: "Tesseract standup right", 40: "Right 2-bank target top", 41: "Right 2-bank target bottom",
	42: "Right return lane", 43: "Right outlane", 44: "Left ramp green", 45: "Lock 3", 46: "Lock 2", 47: "Lock 1",
	48: "Hulk eject green", 49: "(C)OSMIC", 50: "C(O)SMIC", 51: "CO(S)MIC", 52: "COS(M)IC", 53: "COSM(I)C", 54: "COSMI(C)",
	55: "Start button", 56: "Tournament start", 57: "Tesseract #1", 58: "Tesseract #2", 59: "Tesseract #3", 60: "Tesseract #4",
	61: "Tesseract #5", 62: "Bottom pop bumper", 63: "Left pop bumper", 64: "Right pop bumper", 65: "Iron Man #1 bottom",
	66: "Iron Man #2", 67: "Iron Man #3", 68: "Iron Man #4", 72: "Top lane Hulk", 73: "Top lane Iron Man", 74: "Top lane Thor",
	75: "Top lane Captain America", 76: "Top lane Black Widow", 77: "Top lane Hawkeye", 78: "Shield Agent", 80: "Right orbit red",
}

PRO_LAMPS = {
	# Addresses 4-7 were transcribed backwards against the manual's own LAMP MATRIX GRID row 01
	# (Avengers-Pro-Manual.pdf, PDF page 19), which reads LEFT OUTLANE / LEFT RETURN LANE /
	# RIGHT RETURN LANE / RIGHT OUTLANE. The coordinates in curate_avengers_pro_spatial.py were
	# always correct (4 far-left through 7 far-right) and are pairwise co-located with switches
	# 24/25/28/29, whose own left/right labels are undisputed - lamp 4 sits at x=0.041343 and
	# switch 24 "Left outlane" at x=0.041434. Only the four labels were wrong.
	1: "Start button", 2: "Tournament start", 3: "Shoot again", 4: "Left outlane", 5: "Left return lane", 6: "Right return lane",
	7: "Right outlane", 8: "Captain America", 9: "Thor", 10: "Hawkeye", 11: "Hulk", 12: "Black Widow", 13: "Iron Man",
	14: "(T)HOR", 15: "T(H)OR", 16: "TH(O)R", 17: "THO(R)", 18: "Hawkeye #1 bottom", 19: "Hawkeye #2",
	20: "Hawkeye #3", 21: "Hawkeye #4", 22: "Left orbit purple", 23: "Tesseract standup", 24: "Captain America #1 bottom",
	25: "Captain America #2", 26: "Captain America #3", 27: "Captain America #4", 28: "Left inner loop red", 29: "Special",
	30: "Hulk target arrow", 31: "Black Widow #1 bottom", 32: "Black Widow #2", 33: "Black Widow #3", 34: "Black Widow #4",
	35: "Left ramp red", 36: "Left ramp green", 37: "Right 2-bank target top", 38: "Right 2-bank target bottom", 39: "Hulk eject green",
	41: "(C)OSMIC", 42: "C(O)SMIC", 43: "CO(S)MIC", 44: "COS(M)IC", 45: "COSM(I)C", 46: "COSMI(C)",
	47: "(H)ULK", 48: "H(U)LK", 49: "HU(L)K", 50: "HUL(K)", 51: "Tesseract standup left", 52: "Tesseract standup right",
	53: "Right orbit red", 54: "Iron Man #4", 55: "Iron Man #3", 57: "Iron Man #1 bottom", 58: "Shield Agent",
	60: "Left pop bumper", 61: "Right pop bumper", 62: "Bottom pop bumper", 63: "Top lane Hulk", 65: "Top lane Captain America",
	66: "Top lane Hawkeye", 67: "Top lane Thor", 68: "Top lane Black Widow", 69: "Extra ball", 70: "Top lane Iron Man",
	71: "Lock 1", 73: "Lock 2", 75: "Lock 3", 78: "Iron Man #2",
}

LAMP_POWER = [("YEL-BRN", "J13-P9"), ("YEL-RED", "J13-P8"), ("YEL-ORG", "J13-P7"), ("YEL-BLK", "J13-P6"), ("YEL-GRN", "J13-P5"), ("YEL-BLU", "J13-P4"), ("YEL-VIO", "J13-P3"), ("YEL-GRY", "J13-P1")]
LAMP_GROUND_WIRE = ["RED-BRN", "RED-BLK", "RED-ORG", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY", "RED-WHT", "RED"]
LAMP_GROUND_CONNECTION = ["J12-P1", "J12-P2", "J12-P3", "J12-P4", "J12-P5", "J12-P6", "J12-P8", "J12-P9", "J12-P10", "J12-P11"]


def lamps(manual: str, script: str, limited_edition: bool) -> list[dict[str, object]]:
	labels = LE_LAMPS if limited_edition else PRO_LAMPS
	items = []
	for address in range(1, 81):
		label = labels.get(address, f"Unused lamp {address}")
		availability = "used" if address in labels else "unused"
		row, column = divmod(address - 1, 8)
		refs = (manual, script) if availability == "used" else (manual,)
		items.append(output(
			address, label, "lamp", availability, "pinmame.output.lamp", refs, str(address), output_id=f"lamp.{slug(label)}" if availability == "used" else f"lamp.unused-{address}",
			physical={"location": "Playfield or cabinet as shown on the manual lamp-location map"},
			wiring={"board": "I/O Power Driver board", "drive_wire": LAMP_POWER[column][0], "drive_connection": LAMP_POWER[column][1], "return_wire": LAMP_GROUND_WIRE[row], "return_connection": LAMP_GROUND_CONNECTION[row]},
		))
	items.append(output(0, "General illumination", "gi", "used", "pinmame.output.gi", (manual, script), "GI-0", output_id="gi.general-illumination", physical={"location": "Playfield and backbox illumination"}))
	return items


def sid(number: int, limited_edition: bool) -> str:
	return f"switch.{slug(switch_specs(limited_edition)[number][0])}"


def mech(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, manual: str, script: str, positions: list[dict[str, object]] | None = None) -> dict[str, object]:
	result: dict[str, object] = {
		"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors,
		"behavior": behavior, "provenance": provenance(manual, script),
	}
	if positions:
		result["positions"] = positions
	return result


def common_mechanisms(limited_edition: bool) -> list[dict[str, object]]:
	manual = LE_MANUAL if limited_edition else PRO_MANUAL
	script = LE_SCRIPT if limited_edition else PRO_SCRIPT
	trough_switches = list(range(17, 24)) if limited_edition else list(range(18, 23))
	trough_count = 6 if limited_edition else 4
	shooter = "switch.shooter-lane"
	hulk_bank_output = "device.center-4-bank-drop-reset"
	arm_output = "device.hulk-arms"
	magnet_output = "device.hulk-magnet"
	lock_output = "device.loki-lockup"
	items = [
		mech("mechanism.trough", f"{trough_count}-ball trough", "kicker", ["device.trough-up-kicker"], [sid(number, limited_edition) for number in trough_switches], f"The {trough_count}-ball physical trough uses position sensors {trough_switches[0]}-{trough_switches[-2]} and jam sensor {trough_switches[-1]}. The working script initializes {trough_count} balls and output 1 ejects from the right end.", manual, script),
		mech("mechanism.auto-launcher", "Auto launcher", "kicker", ["device.auto-launch"], [shooter], f"Output 2 fires a ball at {('dedicated D15/public 86' if limited_edition else 'matrix switch 23')}. The working script uses a 0.6-second impulse and {'power 62 with 0.3 randomness' if limited_edition else 'power 55 with 0.5 randomness'} as a proven baseline.", manual, script),
		mech("mechanism.hulk-eject", "Hulk eject", "kicker", ["device.hulk-eject"], [sid(62, limited_edition)], f"A ball rests on switch 62 until output 5 ejects it. The working script uses angle 25, force {'16' if limited_edition else '20'}, and route variance.", manual, script),
		mech("mechanism.hulk-drop-bank", "HULK four-drop bank", "drop_target_bank", [hulk_bank_output], [sid(number, limited_edition) for number in range(52, 56)], f"Switches 52-55 stay down independently. {'Public auxiliary output 51, physical driver 41' if limited_edition else 'main output 6'} resets all four targets.", manual, script),
		mech("mechanism.hulk-turntable", "Rotating Hulk assembly", "motorized", ["device.hulk-counterclockwise", "device.hulk-clockwise"], [sid(41, limited_edition), sid(42, limited_edition)], "Outputs 3 and 4 are two equal coils below the playfield. The plunger of each is linked to one arm of the pivot that turns the Hulk, so output 3 turns him counterclockwise and output 4 clockwise; a spring on each plunger lets go again. There is no motor. Optos 41 and 42 read the wheel on the pivot and report how far he has turned. Never energize both coils together." if limited_edition else "Two equal coils turn the Hulk, 23-800 each: output 3 counterclockwise, output 4 clockwise. The coil chart lists no motor. Optos 41 and 42 read a wheel and report how far he has turned. Stop each coil at the sensed position and never energize both together.", manual, script),
		mech("mechanism.hulk-arms", "Hulk arm lift", "motorized", [arm_output], [], f"{'Public auxiliary output 56, physical driver 46' if limited_edition else 'Main output 17 through the step-up driver board'} raises the Hulk arms while active and lowers them when released. {'The coil stands upright in the figure and pulls the shaft that carries both arms; a spring returns it. ' if limited_edition else ''}The table animation moves from roughly 130 to 200 degrees in two-degree timer steps.", manual, script),
		mech("mechanism.hulk-magnet", "Hulk platter magnet", "other", [magnet_output], [sid(57, limited_edition)], f"Switch 57 reports a ball on the Hulk platter. {'Public auxiliary output 54, physical driver 44' if limited_edition else 'Main output 23 through the step-up driver board'} energizes the magnet; the working table uses radius 16 and {'does not force the ball to center' if limited_edition else 'centers the captured ball'}.", manual, script),
		mech("mechanism.loki-lock", "Three-ball Loki lock", "gate", [lock_output], [sid(number, limited_edition) for number in range(49, 52)], f"Three active-low optos are initialized high when empty and fall low as balls occupy positions bottom-to-top. {'Output 12' if limited_edition else 'Output 22 through the step-up driver board'} drops the retaining post/releases locked balls.", manual, script, [
			{"id": "position.lock-1", "label": "Bottom lock", "sensors": [sid(49, limited_edition)]},
			{"id": "position.lock-2", "label": "Middle lock", "sensors": [sid(50, limited_edition)]},
			{"id": "position.lock-3", "label": "Top lock", "sensors": [sid(51, limited_edition)]},
		]),
		mech("mechanism.tesseract-spinner", "Inertial Tesseract spinner", "rotary", [], [sid(45, limited_edition), sid(46, limited_edition)], "The playfield ball physically spins the Tesseract; it has no controller motor. Opposed optos 45 and 46 pulse as the inertial wheel crosses their positions. Preserve free rotation, collision-derived angular velocity, and gradual drag.", manual, script),
		mech("mechanism.standard-pops", "Three pop bumpers", "other", ["device.left-pop-bumper", "device.right-pop-bumper", "device.bottom-pop-bumper"], [sid(30, limited_edition), sid(31, limited_edition), sid(32, limited_edition)], "Left, right, and bottom pop switches 30-32 directly correspond to outputs 9-11; the shared pop flasher is output 25.", manual, script),
		mech("mechanism.standard-slings", "Left and right slingshots", "other", ["device.left-slingshot", "device.right-slingshot"], [sid(26, limited_edition), sid(27, limited_edition)], "Slingshot switches 26/27 drive outputs 13/14 and share flasher output 20.", manual, script),
		mech("mechanism.flippers", "Lower flipper pair", "other", ["device.left-flipper", "device.right-flipper"], ["switch.left-flipper-button", "switch.left-flipper-end-of-stroke", "switch.right-flipper-button", "switch.right-flipper-end-of-stroke"], "The two lower flippers use outputs 15/16, dedicated cabinet buttons D9/D11, and normally-closed EOS contacts D10/D12. Preserve SAM fast-flip behavior.", manual, script),
	]
	if limited_edition:
		items.extend([
			mech("mechanism.thor-drop-bank", "THOR four-drop bank", "drop_target_bank", ["device.left-4-bank-drop-reset"], [sid(number, True) for number in range(1, 5)], "Switches 1-4 stay down independently and main output 6 resets the left THOR bank.", manual, script),
			mech("mechanism.bridge", "Motorized bridge", "diverter", ["device.bridge-motor", "device.bridge-motor-relay"], [sid(8, True), sid(9, True)], "One relay sets the direction of the bridge's motor and another brakes it (511-7226-02 and 511-7226-01 below the playfield). The bridge has down switch 8 and up switch 9. Output 22 supplies the motor and relay output 23 selects motion state; the working script treats 23 active as down (8 active, 9 clear) and inactive as up (8 clear, 9 active). Implement limit-switch cutoff in both directions.", manual, script, [
				{"id": "position.bridge-down", "label": "Bridge down", "sensors": [sid(8, True)]},
				{"id": "position.bridge-up", "label": "Bridge up", "sensors": [sid(9, True)]},
			]),
			mech("mechanism.control-gates", "Orbit and ramp control gates", "gate", ["device.left-orbit-control-gate", "device.right-orbit-control-gate", "device.right-ramp-control-gate", "device.left-ramp-control-gate"], [], "Main output 7 opens the left orbit. Auxiliary public 57/physical 47 opens the right orbit. Auxiliary public 52/53, physical 42/43, actuate the right/left ramp gates. Each returns closed when its drive releases.", manual, script),
			mech("mechanism.rgb-gi-relays", "RGB GI LED relay bank", "other", ["gi.general-illumination", "device.blue-gi-led-relay", "device.green-gi-led-relay", "device.red-gi-led-relay"], [], "GI public address 0 is the common illumination channel. Main output 17 and auxiliary public outputs 55/58 switch the blue, green, and red 112-5033 LED supply rails shown on the LE GI location map. Keep the three relay channels distinct even if a table renderer also exposes a combined GI brightness.", manual, script),
		])
	else:
		items.extend([
			mech("mechanism.thor-target-bank", "THOR four-target bank", "other", [], [sid(number, False) for number in range(1, 5)], "The Pro uses four independently sensed THOR targets at switches 1-4. Unlike LE, the Pro manual and working script provide no THOR reset actuator; do not copy the LE drop-bank output into this machine.", manual, script),
			mech("mechanism.control-gates", "Left orbit and ramp control gates", "gate", ["device.left-orbit-control-gate", "device.left-ramp-control-gate"], [], "Output 7 opens the left orbit gate and output 12 raises the left ramp control gate. Both return closed when their drive releases. The Pro has no LE eight-transistor gate outputs.", manual, script),
		])
	return items


def driver_records(limited_edition: bool) -> list[dict[str, object]]:
	selected_ids = LE_DRIVER_IDS if limited_edition else PRO_DRIVER_IDS
	result = []
	for driver_id in sorted(selected_ids):
		source = DRIVERS[driver_id]
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = "Colored-ROM modification only; physical I/O and mechanisms are unchanged." if driver_id.endswith("c") else "Firmware revision within this physical edition; playfield I/O and mechanisms are unchanged."
		result.append(record)
	return result

AVENGERS_PRO_MANUAL_EXCERPTS = [
	{
		"id": "excerpt.avengers-pro.switch-matrix",
		"locator": "Avengers-Pro-Manual.pdf page 13, printed page 11, complete Switch Matrix Grid #1-#64 and dedicated switch/DIP blocks",
		"path": "evidence/excerpts/stern.avengers-pro.2012/switch-matrix.md",
		"sha256": "424b99d657299211b041fcfd4a5227702ed7282fedcafbd471f7061ce3d09dac",
		"image": "evidence/excerpts/stern.avengers-pro.2012/switch-matrix.webp",
		"image_sha256": "27b71d21ca0d805bda374c5857f7736e73a6ac16f023065109e0d80b360fb035",
		"image_derivation": "Avengers-Pro-Manual.pdf page 13, crop box 0.06,0.08,0.94,0.86, scanned page rendered at its native resolution (embedded image xref 54, 3296px across 10.99in), rendered at 72 dpi, capped to 700px wide, grayscale, 701x477 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-pro.coils-detailed-chart",
		"locator": "Avengers-Pro-Manual.pdf page 16, printed page 14, complete Coils Detailed Chart Table Q1-Q32",
		"path": "evidence/excerpts/stern.avengers-pro.2012/coils-detailed-chart.md",
		"sha256": "7991a3864b3707de7920a598e022cc664ac7157ff5cc89540f678db1810bc70b",
		"image": "evidence/excerpts/stern.avengers-pro.2012/coils-detailed-chart.webp",
		"image_sha256": "f0a195b2bc899c801fc92e533c6f355cb9cb1b56e0df4f9f26f8d19c8c59f7d8",
		"image_derivation": "Avengers-Pro-Manual.pdf page 16, crop box 0.08,0.07,0.93,0.9, scanned page rendered at its native resolution (embedded image xref 68, 2534px across 8.45in), rendered at 84 dpi, capped to 600px wide, grayscale, 601x765 WebP quality 50",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-pro.lamp-matrix",
		"locator": "Avengers-Pro-Manual.pdf page 19, printed page 17, complete Lamp Matrix Grid #1-#80",
		"path": "evidence/excerpts/stern.avengers-pro.2012/lamp-matrix.md",
		"sha256": "1416c398977ab914c9ccee791325ce5a3aafbb425345968d4c3dfc85b1dcbf81",
		"image": "evidence/excerpts/stern.avengers-pro.2012/lamp-matrix.webp",
		"image_sha256": "18e556e7c887e388467fa7411fcd7d9603350a777962eca4832b0894cb9c421d",
		"image_derivation": "Avengers-Pro-Manual.pdf page 19, crop box 0.08,0.08,0.93,0.9, scanned page rendered at its native resolution (embedded image xref 82, 3296px across 10.99in), rendered at 75 dpi, capped to 700px wide, grayscale, 701x519 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-pro.switch-locations",
		"locator": "Avengers-Pro-Manual.pdf page 14, printed page 12, switch test map of the assembled board with the typical switch wiring schematics",
		"path": "evidence/excerpts/stern.avengers-pro.2012/switch-locations.md",
		"sha256": "b7b1bff108d1649f43522c3de2dbb86572a30f6970497334211a1c01bdaae803",
		"image": "evidence/excerpts/stern.avengers-pro.2012/switch-locations.webp",
		"image_sha256": "21d25d5f8351b977fbe29fc62da33a6c1e2d60b2802d546ab9a0d4fa2c7e4773",
		"image_derivation": "Avengers-Pro-Manual.pdf page 14, full page, scanned page rendered at its native resolution (embedded image xref 39, 2528px across 8.43in), rendered at 95 dpi, capped to 800px wide, grayscale, 800x1044 WebP quality 36",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-pro.coil-locations",
		"locator": "Avengers-Pro-Manual.pdf page 17, printed page 15, coil test map of the board with the typical coil wiring schematic",
		"path": "evidence/excerpts/stern.avengers-pro.2012/coil-locations.md",
		"sha256": "32d592cf336a5ee22bc74f1e51575b976551ff94bb71d15ff6fd1a931b5255a1",
		"image": "evidence/excerpts/stern.avengers-pro.2012/coil-locations.webp",
		"image_sha256": "05949f99c41130f83727e4cffd2d201f0fe33c2c52c2b8b93505f20f74b6adb4",
		"image_derivation": "Avengers-Pro-Manual.pdf page 17, full page, scanned page rendered at its native resolution (embedded image xref 48, 2528px across 8.43in), rendered at 95 dpi, capped to 800px wide, grayscale, 800x1044 WebP quality 36",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-pro.lamp-locations",
		"locator": "Avengers-Pro-Manual.pdf page 20, printed page 18, lamp test map of the board with the typical lamp wiring schematics",
		"path": "evidence/excerpts/stern.avengers-pro.2012/lamp-locations.md",
		"sha256": "a2e0a7c0adb3f52b39c39e9ac917d4ad13ad25addf40198b586b65992b631d18",
		"image": "evidence/excerpts/stern.avengers-pro.2012/lamp-locations.webp",
		"image_sha256": "ee9aec8c33bb4312d3c276ae552ae922dad2c5327f9a3171ebf4e01d4232363e",
		"image_derivation": "Avengers-Pro-Manual.pdf page 20, full page, scanned page rendered at its native resolution (embedded image xref 57, 2528px across 8.43in), rendered at 95 dpi, capped to 800px wide, grayscale, 800x1044 WebP quality 36",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
]

AVENGERS_LE_MANUAL_EXCERPTS = [
	{
		"id": "excerpt.avengers-le.switch-matrix",
		"locator": "Avengers-LE-Manual-compressed.pdf page 63, printed page 4, complete Switch Matrix Grid #1-#64 and dedicated switch/DIP blocks",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/switch-matrix.md",
		"sha256": "211eaaa0ebfc7874b7e16e38a470cd6f2267036fd2c1547e86e77304982e79fe",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/switch-matrix.webp",
		"image_sha256": "18a0e2f4e6028f5b584e8931385ecb842492f6a6eae406f4d28d1d1fed27a959",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 63, crop box 0.06,0.08,0.94,0.87, scanned page rendered at its native resolution (embedded image xref 288, 1698px across 11.79in), rendered at 68 dpi, capped to 700px wide, grayscale, 701x446 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.lamp-matrix",
		"locator": "Avengers-LE-Manual-compressed.pdf page 65, printed page 6, complete Lamp Matrix Grid #1-#80",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/lamp-matrix.md",
		"sha256": "96fe51ae801c42e7fc0038c0f5a1c14bb5c99a7b3f20d0b60523634dd4baec39",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/lamp-matrix.webp",
		"image_sha256": "deb7c1805e3e06757c3fee6a4b86468382dd68c71fedf4a9fe728b5eeff31f68",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 65, crop box 0.07,0.08,0.94,0.9, scanned page rendered at its native resolution (embedded image xref 297, 1698px across 11.79in), rendered at 69 dpi, capped to 700px wide, grayscale, 701x467 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.coils-detailed-chart",
		"locator": "Avengers-LE-Manual-compressed.pdf page 67, printed page 8, complete Coils Detailed Chart Table Q1-Q32",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/coils-detailed-chart.md",
		"sha256": "0d12150e675b5ffecd67c5173735ae5f4d1cca6987fe1cb2eedcbf1a933ba323",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/coils-detailed-chart.webp",
		"image_sha256": "4dccab060319a1c8cae258fd150105d20cb6f30a4fd86b15f5513945fb77b778",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 67, crop box 0.08,0.07,0.94,0.9, scanned page rendered at its native resolution (embedded image xref 307, 1190px across 8.26in), rendered at 84 dpi, capped to 600px wide, grayscale, 601x820 WebP quality 50",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.auxiliary-coils",
		"locator": "Avengers-LE-Manual-compressed.pdf page 69, printed page 10, auxiliary driver table for physical drivers 41-48",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/auxiliary-coils.md",
		"sha256": "d93964b4cfecb674e298c199a8cb0b5fcff3541cc9aeb361f5a25fbfff9da1fd",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/auxiliary-coils.webp",
		"image_sha256": "0d99f624c6b557a5034c5a2e14c84cf5b08bf290c7697e3a589ecde8c4f34fce",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 69, crop box 0.08,0.08,0.92,0.48, scanned page rendered at its native resolution (embedded image xref 316, 1684px across 11.69in), rendered at 71 dpi, capped to 700px wide, grayscale, 701x236 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.auxiliary-board-wiring",
		"locator": "Avengers-LE-Manual-compressed.pdf page 108, printed sheet Y5, 520-5325-00 eight-transistor driver-board wiring and layout",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/auxiliary-board-wiring.md",
		"sha256": "e51be5dc601188c5787878e87ca743f980eb19a0f1dd68d0f7f9700db6e87361",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/auxiliary-board-wiring.webp",
		"image_sha256": "05a004f0d675e13d4e91784f8bb859f7f0c2e98051f5a6339bb332f5254b9fde",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 108, crop box 0.03,0.04,0.97,0.94, scanned page rendered at its native resolution (embedded image xref 495, 1206px across 8.38in), rendered at 90 dpi, capped to 700px wide, grayscale, 701x949 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.gi-led-locations",
		"locator": "Avengers-LE-Manual-compressed.pdf page 117, printed sheet Y15, complete GI LED locations drawing",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/gi-led-locations.md",
		"sha256": "846d9dd861ebd6cbf86122300c85c8cdf93504379f335d234e557746cd586800",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/gi-led-locations.webp",
		"image_sha256": "7320564a62c07de66cae861684fa1d7ffd95183627bb88bbbbf1f548f7e6d776",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 117, crop box 0.04,0.08,0.96,0.9, scanned page rendered at its native resolution (embedded image xref 534, 1684px across 11.69in), rendered at 65 dpi, capped to 700px wide, grayscale, 701x441 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.trough-assembly",
		"locator": "Avengers-LE-Manual-compressed.pdf page 5, six-ball trough assembly 500-6318-16-ND, parts table and pictorials",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/trough-assembly.md",
		"sha256": "268da5dd9ffcf7d296d7eedba6e7f43e4c62776b228338f9023cd119be7004f6",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/trough-assembly.webp",
		"image_sha256": "911b529cd334a327573bc5807ce2779ad76effc7afd0bc086eae05cd8c16563d",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 5, crop box 0.1,0.05,0.97,0.95, scanned page rendered at its native resolution (embedded image xref 12, 1190px across 8.26in), rendered at 92 dpi, capped to 660px wide, grayscale, 661x967 WebP quality 38",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.hulk-drop-target-bank",
		"locator": "Avengers-LE-Manual-compressed.pdf page 11, HULK drop target 4-bank assembly 500-7029-04-D3, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-drop-target-bank.md",
		"sha256": "1e5f7ba8130b441aa4140c791936dc4024c370beb89d5c2bcca5a280fd4e25bb",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-drop-target-bank.webp",
		"image_sha256": "6aa7458d696204fd9e1f6177392f3071c088567c9bf9aed2720fed3ec6dd4b63",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 11, crop box 0.02,0.04,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 30, 1190px across 8.26in), rendered at 112 dpi, capped to 880px wide, grayscale, rotated 270 degrees counter-clockwise, 1220x881 WebP quality 42",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.hulk-top-assembly",
		"locator": "Avengers-LE-Manual-compressed.pdf page 21, HULK TOP ASSEMBLY 511-7445-00, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-top-assembly.md",
		"sha256": "8daf7a64e1d87698c8f617ef69985aabc54d3823764fdfe31db7b0a8555a931f",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-top-assembly.webp",
		"image_sha256": "583ca59aa997409592454dd15b844f7d667bc559050c5fbf4d6703053c5eaadb",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 21, full page, scanned page rendered at its native resolution (embedded image xref 60, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, rotated 270 degrees counter-clockwise, 1274x900 WebP quality 42",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.hulk-lower-assembly",
		"locator": "Avengers-LE-Manual-compressed.pdf page 24, HULK LOWER PLAYFIELD ASSEMBLY 511-7446-00, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-lower-assembly.md",
		"sha256": "314109cf6556fe7f0fd58c531a3760fb486e6a40aa92a58e3bd42ad0e27dce1d",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/hulk-lower-assembly.webp",
		"image_sha256": "1694a220820861c54d4aae237f498884bcd98f2a5d3c60b56a6628b641e33b3c",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 24, full page, scanned page rendered at its native resolution (embedded image xref 69, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, rotated 90 degrees counter-clockwise, 1274x900 WebP quality 42",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.left-upper-ramp",
		"locator": "Avengers-LE-Manual-compressed.pdf page 31, LEFT RAMP - UPPER 511-7229-05, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/left-upper-ramp.md",
		"sha256": "2ab504843af6d9541b29ca8357878f5c8184344f74547afb19f3c59634ffaa05",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/left-upper-ramp.webp",
		"image_sha256": "7a74628af33e033913e3a12f31a269d9c13f16bf15d3cdbde48897ac6b83b352",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 31, crop box 0.02,0.04,0.97,0.97, scanned page rendered at its native resolution (embedded image xref 90, 1190px across 8.26in), rendered at 127 dpi, capped to 1000px wide, grayscale, rotated 270 degrees counter-clockwise, 1386x1001 WebP quality 45",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.widow-flasher",
		"locator": "Avengers-LE-Manual-compressed.pdf page 33, WIDOW FLASHER ASSEMBLY 511-7229-41, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/widow-flasher.md",
		"sha256": "ffcaf304d107ae948b87af34a1fd517e824aa63dd53b633c7d15d1f75572c7fc",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/widow-flasher.webp",
		"image_sha256": "3aec669d5f56e1d217682ee3eaabf1577b93780309e7914aea614517790eb102",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 33, crop box 0.08,0.04,0.95,0.97, scanned page rendered at its native resolution (embedded image xref 96, 1190px across 8.26in), rendered at 111 dpi, capped to 800px wide, grayscale, rotated 270 degrees counter-clockwise, 1211x801 WebP quality 45",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.right-upper-ramp",
		"locator": "Avengers-LE-Manual-compressed.pdf page 36, RAMP ASSEMBLY, RIGHT UPPER 500-7262-00, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/right-upper-ramp.md",
		"sha256": "30b7cb9a4450285ac1dadf3ea4bc90d5a66456ac18161da97df1c6edbfc0c0d1",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/right-upper-ramp.webp",
		"image_sha256": "89f00013a10b273ca9c7741068564015fad5ce0571135eea5c9b97eeb315d6d3",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 36, full page, scanned page rendered at its native resolution (embedded image xref 105, 1190px across 8.26in), rendered at 111 dpi, capped to 920px wide, grayscale, rotated 90 degrees counter-clockwise, 1302x920 WebP quality 42",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.back-panel",
		"locator": "Avengers-LE-Manual-compressed.pdf page 37, BACK PANEL ASSEMBLY 500-7260-00, complete parts table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/back-panel.md",
		"sha256": "7d343500883a66a591d9e09ff439a065e4e082a584e04cb57776ab2b661c0181",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/back-panel.webp",
		"image_sha256": "be285d1da74cf1a749d130611bae92c2008e606c3409774790a8d888e44f023e",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 37, full page, scanned page rendered at its native resolution (embedded image xref 108, 1190px across 8.26in), rendered at 111 dpi, capped to 920px wide, grayscale, rotated 270 degrees counter-clockwise, 1302x920 WebP quality 42",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.playfield-top-parts",
		"locator": "Avengers-LE-Manual-compressed.pdf page 48, Playfield Top - Miscellaneous Parts, complete table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-top-parts.md",
		"sha256": "aab022e16758c9c4a6151f151ad3556d196fe2876df0334e53484827cb25fe59",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-top-parts.webp",
		"image_sha256": "a6de04b7aed43c6c9298cabc8fb1686778ce2402ef9cc52590827aced16b561c",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 48, full page, scanned page rendered at its native resolution (embedded image xref 141, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, 900x1274 WebP quality 40",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.playfield-top-view",
		"locator": "Avengers-LE-Manual-compressed.pdf page 49, AVENGERS LE - TOP VIEW, complete drawing",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-top-view.md",
		"sha256": "8ae58ef5b208e73765f4d7abbd45220e5a36c532a74662990249b08a066092ff",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-top-view.webp",
		"image_sha256": "61b32e5cde151fb5ec4b67c35c1e21e67b5e869269dde6f88f4ad5096a5b6efe",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 49, full page, scanned page rendered at its native resolution (embedded image xref 144, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, 900x1274 WebP quality 40",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.playfield-bottom-parts",
		"locator": "Avengers-LE-Manual-compressed.pdf page 50, Playfield Bottom - Miscellaneous Parts, complete table",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-bottom-parts.md",
		"sha256": "7533a041f51de3f6902393569b75299988e858d24ebfac7806cb7d3807f3774b",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-bottom-parts.webp",
		"image_sha256": "f1d7940125ea3fb7d3e464d069a7159355d2ad5a12060cf19c750df4710b5bec",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 50, full page, scanned page rendered at its native resolution (embedded image xref 147, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, 900x1274 WebP quality 40",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.playfield-bottom-view",
		"locator": "Avengers-LE-Manual-compressed.pdf page 51, AVENGERS LE - BOTTOM VIEW, complete drawing",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-bottom-view.md",
		"sha256": "bc058702b5bae29e489bd12af062a3e7d48f93cfc891d3ab41bee9d5c6d9e5a2",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/playfield-bottom-view.webp",
		"image_sha256": "e63c2bfb4edf07c6a5df679afb82ef9b0ce35b6909be23ec97344f83b2d2ac56",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 51, full page, scanned page rendered at its native resolution (embedded image xref 150, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, 900x1274 WebP quality 40",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.switch-locations",
		"locator": "Avengers-LE-Manual-compressed.pdf page 64, switch location map with the typical switch wiring schematics",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/switch-locations.md",
		"sha256": "a8dad305249bce157bf439f1a834ba95fc8ee29a104fb26a2fc324d7fedf64e9",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/switch-locations.webp",
		"image_sha256": "1a3eb6fc103072c7a0bbc4e53d1ae04c93c6391441d3dc5133e68ec60e7a42c4",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 64, full page, scanned page rendered at its native resolution (embedded image xref 189, 1190px across 8.26in), rendered at 87 dpi, capped to 720px wide, grayscale, 720x1019 WebP quality 32",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.lamp-locations",
		"locator": "Avengers-LE-Manual-compressed.pdf page 66, AVENGERS LIMITED EDITION LED MAP, complete drawing",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/lamp-locations.md",
		"sha256": "e73b26252410afe004249d01abccd73be2663b9f9d04a028593d46e915fb8aff",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/lamp-locations.webp",
		"image_sha256": "b2504e3b0a4aaedf4bc3549fcae205a755fc8045c3bdfe7b2e91f9f8b5182f9f",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 66, full page, scanned page rendered at its native resolution (embedded image xref 195, 1190px across 8.26in), rendered at 109 dpi, capped to 900px wide, grayscale, 900x1274 WebP quality 40",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.avengers-le.coil-locations",
		"locator": "Avengers-LE-Manual-compressed.pdf page 68, coil and flash lamp location map with the typical coil wiring schematic",
		"path": "evidence/excerpts/stern.avengers-limited-edition.2012/coil-locations.md",
		"sha256": "965b596710a82d119a1c9518a916bf16ac1a8d503ee328988cb809840fa62515",
		"image": "evidence/excerpts/stern.avengers-limited-edition.2012/coil-locations.webp",
		"image_sha256": "0dcab53743e2e8a859bd40723e36f3bcfb722f25ad54b7e68a49ec9599cbf3e3",
		"image_derivation": "Avengers-LE-Manual-compressed.pdf page 68, full page, scanned page rendered at its native resolution (embedded image xref 201, 1190px across 8.26in), rendered at 97 dpi, capped to 800px wide, grayscale, 800x1133 WebP quality 36",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
]


def sources(limited_edition: bool) -> list[dict[str, object]]:
	manual = LE_MANUAL if limited_edition else PRO_MANUAL
	script = LE_SCRIPT if limited_edition else PRO_SCRIPT
	runtime = LE_RUNTIME if limited_edition else PRO_RUNTIME
	manual_record = {
		"id": manual, "kind": "manual",
		"uri": "https://wp.sternpinball.com/wp-content/uploads/2018/10/Avengers-LE-Manual-compressed.pdf" if limited_edition else "https://sternpinball.com/wp-content/uploads/2018/10/Avengers-Pro-Manual.pdf",
		"sha256": "4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62" if limited_edition else "fdabec154947bc814d1b172fe68e91ad440780282c759f71668cfe7754f50031",
		"locator": "Avengers-LE-Manual-compressed.pdf: PDF pages 63-69, 105-108, and 117, the assembly drawings on pages 5, 11, 21, 24, 31, 33, 36 and 37, and the parts tables and views of the playfield on pages 48-51" if limited_edition else "Avengers-Pro-Manual.pdf: PDF pages 13-20; the manual has no assembly drawings",
		"license": "NOASSERTION", "attribution": "Stern Pinball", "source_id": "stern",
		"original_filename": "Avengers-LE-Manual-compressed.pdf" if limited_edition else "Avengers-Pro-Manual.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-02T00:00:00Z",
		"excerpts": AVENGERS_LE_MANUAL_EXCERPTS if limited_edition else AVENGERS_PRO_MANUAL_EXCERPTS,
	}
	script_record = {
		"id": script, "kind": "vpx_script",
		"uri": f"https://github.com/sverrewl/vpxtable_scripts/blob/{VPX_REVISION}/{'JPs%20Avengers%20Classic%20LE%20%28Stern%20-%202012%29%20v600.vbs' if limited_edition else 'Avengers%20%28Stern%202012%294k1.3.1.vbs'}",
		"revision": VPX_REVISION,
		"sha256": "c6da231a360a0f062fa5b434d08faca3c1b7b6a5436cc51b5b54dac924e1a3b4" if limited_edition else "85ea928246dbdf4b59a73e5237b6d248970770d3146381b06a1620c92cba21e8",
		"locator": "JPs Avengers Classic LE (Stern - 2012) v600.vbs lines 81-151, 250-315, 343-461, and 745-845" if limited_edition else "Avengers (Stern 2012)4k1.3.1.vbs lines 130-388, 609-658, 927-1060, and 1112-1145",
		"license": "NOASSERTION", "attribution": "Table authors credited in the script and vpxtable_scripts contributors",
	}
	runtime_record = {
		"id": runtime, "kind": "runtime_scenario", "uri": f"local-evidence://pinmame-harness/{'avs_170h/boot-start-2.json' if limited_edition else 'avs_170/boot-start-1.json'}",
		"sha256": "3fdb8e048c0c8ff130163333e508953b6ec3bfb0670931af9cbddc957c011bd3" if limited_edition else "4fa936ed6307059ef69f17100390a96ef91b9a28a65346d6ca8f45e1823122d6",
		"locator": f"Isolated LibPinMAME boot/start scenario using exact {'avs_170h.zip a5ea0eafcc45671ce66b29336c81f875f49515235034520f53e3042dfdefc74d' if limited_edition else 'avs_170.zip 5bf37fe0f4a7a101d941de3659dd29dd9913b01f020d3202d644a86ed8802cc3'}; captures 128x32x4 DMD, GI 0, lamp activity, and public solenoid transitions",
		"license": "NOASSERTION", "attribution": "Generated locally from PinMAME and the user-authorized ROM corpus; ROM bytes are external",
	}
	switch_tests = [
		{
			"id": source_id, "kind": "runtime_scenario", "uri": f"internal:evidence/runtime/sam/{path}",
			"revision": RUNTIME_PINMAME_REVISION,
			"locator": (
				f"One hash-pinned LibPinMAME harness run of {game} from empty NVRAM (scenario "
				"tools/harness-scenarios/stern/avs-switch-test-58-61.json) that enters the S.A.M. switch test and holds "
				f"public 47, 58, 61, 58, 61 and 48 for 3 s each. While each is held the ROM prints its own name: {names}."
			),
			"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		}
		for source_id, game, path, names in (
			(LE_SWITCH_TEST, "avs_170h", "avengers-limited-edition-avs_170h-switch-test-58-61.json", "LEFT ORBIT (47), RIGHT ORBIT (58), NOT USED (61) and R. RAMP EXIT (48)"),
			(PRO_SWITCH_TEST_CONTROL, "avs_170", "avengers-pro-avs_170-switch-test-58-61.json", "LEFT ORBIT (47), NOT USED (58), RIGHT ORBIT (61) and R. RAMP EXIT (48); this Pro run is a control for the LE record"),
		)
	] if limited_edition else []
	folder = "external:pinmame-review-artifacts/stern/avengers-limited-edition-2012/register/"
	photos = [
		{
			"id": le_spatial.GALLERY, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/avengers-le/gallery", "acquired_at": "2026-12-24T13:13:10Z",
			"locator": f"Two pictures of the machine page's gallery, retained under {folder}: the playfield from above, pinside-603208.jpg (SHA-256 3b7f4bae8faee442add2bd36a058f5f98ec9781f4157d7c3bf1adbe028707da5), and a lit machine from above the front, pinside-1059227.jpg (8d8e56d868910b6d9cd0313a4fac394b26ad26f18071738b1fedc3c818787011)",
			"license": "NOASSERTION", "attribution": "Pinside contributors",
		},
		{
			"id": le_spatial.FORUM, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/post/543668", "acquired_at": "2026-12-24T13:15:02Z",
			"locator": f"Pictures of a Limited Edition in two posts of one topic, retained under {folder}: the middle of the playfield from above, post 543668, pinside-543668-le-middle.jpg (SHA-256 2eb45601308b231fde9b469702051ce7230a244bdde75b3ef1400ed150e702f5), and the rear around the Hulk, post 543666, pinside-le-rear.jpg (7b5c2dae6c620e82aa94cb3157bb8cf6ee9808b0fa2e12e7608e157aa4a53652)",
			"license": "NOASSERTION", "attribution": "Pinside contributors",
		},
	] if limited_edition else []
	return [
		manual_record, script_record, runtime_record, *switch_tests, *photos,
		{"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sam.c Avengers INITGAME, SAM two-color DMD, and eight-custom-solenoid transport configuration", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames Avengers driver family", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
	]


def build(limited_edition: bool) -> dict[str, object]:
	manual = LE_MANUAL if limited_edition else PRO_MANUAL
	script = LE_SCRIPT if limited_edition else PRO_SCRIPT
	runtime = LE_RUNTIME if limited_edition else PRO_RUNTIME
	name = "The Avengers Limited Edition" if limited_edition else "The Avengers Pro"
	machine_id = "stern.avengers-limited-edition.2012" if limited_edition else "stern.avengers-pro.2012"
	knowledge_path = "knowledge/stern/avengers-limited-edition-2012.md" if limited_edition else "knowledge/stern/avengers-pro-2012.md"
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 1,
		"machine": {"id": machine_id, "name": name, "manufacturer": "Stern", "year": 2012, "ipdb_id": 5940 if limited_edition else 5938, "opdb_id": "GRzNR-MyNq8" if limited_edition else "GRzNR-MLlEj"},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(limited_edition), "inputs": inputs(manual, script, limited_edition),
		"outputs": coils(manual, script, limited_edition) + lamps(manual, script, limited_edition),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance(CORE_SOURCE, manual)}, "provenance": provenance(CORE_SOURCE, runtime)}],
		"mechanisms": common_mechanisms(limited_edition), "relationships": [], "sources": sources(limited_edition),
		"knowledge": {"path": knowledge_path, "status": "complete"}, "conflicts": conflicts(limited_edition, manual, script),
	}
	if limited_edition:
		definition["schema_version"] = 2
		coverage = definition["coverage"]
		coverage.update(status="partial", missing=["spatial_placement"])
		coverage["dimensions"]["spatial_placement"] = "observed"
		le_spatial.apply_spatial(definition, SOURCE_ROOT)
	return definition


LE_KNOWLEDGE = """# The Avengers Limited Edition (Stern, 2012)

Coverage: **partial - the Tesseract flasher (output 26) has no placement, and parts on the ramps, at the lock, in Hulk's, the bridge's and the Tesseract's assemblies and in the bottom arch have only observed positions; everything else is validated**

## Identity and evidence precedence

This definition covers `avs_120h`, `avs_140h`, `avs_170h`, and `avs_170hc`. The `h` family is the physical Limited Edition; the colored `hc` ROM does not change hardware. The known-working JP Salas LE script is ground truth for PinMAME addresses, callbacks, initial state, ball routing, and mechanism causality. The official Stern LE manual governs physical inventory, service numbers, coil specifications, wiring, assembly construction, and location maps. The isolated exact-ROM run validates the native 128x32 four-bit DMD, public GI 0, conventional lamp callback range, and runtime availability without redistributing ROM content.

## Six-ball trough and launcher

The LE has six balls on trough switches 17-22 and jam switch 23. Switches 17-21 are micro switches; 22 and 23 are the two beams of the opto boards at the exit end. Initialize all six position switches active and jam clear; output 1 ejects from the right end and the table pulses jam during transfer. The shooter lane is dedicated D15/public switch 86, not matrix 23. Output 2 auto-launches with a proven 0.6-second impulse, power 62, and 0.3 randomness.

## Two drop banks

One opto board per bank (520-5252-04) reads the four targets. The left THOR bank uses maintained drop switches 1-4, numbered from the front to the rear, and main output 6 resets it. The center HULK bank uses switches 52-55, from left to right, and the LE auxiliary board: PinMAME public output 51 is physical driver 41. Do not reuse the Pro mapping, where main output 6 resets only the center HULK bank and THOR is passive.

## Hulk assembly

Two coils turn the Hulk, not a motor: output 3 counterclockwise, output 4 clockwise. Both are 23-800 coils side by side below the playfield, each linked to one arm of the pivot under the figure, with a spring on each plunger. Optos 41/42 read a wheel on the pivot. Public auxiliary 56, physical driver 46, is the coil upright in the figure that lifts both arms on one shaft; a spring lowers them. The proven animation spans roughly 130-200 degrees. Switch 57 detects a ball on the platter and public auxiliary 54/physical 44 energizes the radius-16 magnet without forcing the ball to center. Switch 62 holds a ball at the Hulk eject until main output 5 kicks it at the proven angle 25 and force 16. Switch 63 is the separate Hulk standup target.

## Loki lock

The three lock optos 49-51 are active-low: initialize them high when empty and drive them low as balls occupy bottom, middle, and top positions. Main output 12 drops the retaining post and releases the visible three-ball lock. Preserve the lock as physical ball storage; it is not a simulated bookkeeping-only lock.

## Bridge, gates, and Tesseract

The bridge uses motor output 22, direction/state relay 23, down switch 8, and up switch 9. The proven table treats relay 23 active as down and inactive as up; add limit cutoff at both sensors. Main output 7 opens the left orbit, public auxiliary 57/physical 47 opens the right orbit, and public auxiliary 52/53 (physical 42/43) move the diverters of the right/left upper ramps. Both ramp exits, switches 48 and 43, are opto pairs on the ramps' floors. The Tesseract is an inertial playfield spinner, not a ROM-driven motor: the ball imparts angular velocity, optos 45/46 pulse at opposed positions, and drag gradually stops it.

## Lighting and standard devices

The conventional 1-80 lamp matrix is fully enumerated, including unused 13, 69-71, and 79. GI is public address 0. The LE additionally uses three physical color relays: main 17 is blue, auxiliary 55/physical 45 is green, and auxiliary 58/physical 48 is red. These switch the 112-5033 RGB GI LED rails shown on the manual location map and must remain distinct even if a renderer also offers combined brightness. Three pops are switches 30-32/outputs 9-11, slings are 26/27 and 13/14, and lower flippers are outputs 15/16 with dedicated buttons and normally-closed EOS contacts.

The flash lamps of outputs 18, 21 and 26 are not fully told apart. The red dome on the left upper ramp is taken for output 18, the left-side flasher, and one of the two reflector lamps beside the left pop bumper for output 21, the Hulk flasher. The Tesseract flasher, output 26, has no placement: the coil map prints its circle where the board has no opening.

The back panel carries six domes, outputs 27-32 from left to right in blue, purple, green, red, clear and yellow, and six white LEDs of the general illumination.

## Spatial evidence

Coordinates use normalized playfield space: x=0 is left and x=1 is right; y=0 is rear/backglass and y=1 is the apron. No table of the Limited Edition with its own geometry is known. The only candidate at hand, `Avengers (Stern 2012)-WIP HD neo Hulk rascalV2.vpx`, runs the Pro ROM `avs_170` and draws the Pro, so no coordinate comes from it.

The frame is the manual's drawing of every hole of the board, the general illumination map on PDF page 117, squared by the four corners of the board. The lamp map, the switch map, the coil map, the top and bottom views and four photographs of Limited Editions are fitted to it through holes that both show. A position is measured on one picture and checked on another. The audit in `reports/spatial/stern/avengers-limited-edition-2012.md` lists every position, its checks and the open ones.

The Limited Edition's right orbit switch is 58. The switch map prints the Pro's number, 61, at the right orbit, but the switch matrix, the known-working script and the ROM's own switch test all give 58; the Pro ROM prints RIGHT ORBIT for 61 and NOT USED for 58. Switch 61 is unused on the Limited Edition.

The record stays partial because some placements are only observed and output 26 has none. The audit gives the resolution path of each.

## Recreation checklist

- Build the six-ball trough, dedicated-switch shooter lane, two resettable four-target banks, three-ball active-low Loki lock, motorized sensed bridge, full Hulk turning/arms/magnet/eject assembly, four controlled gates, and passive inertial Tesseract.
- Bind the auxiliary board by public PinMAME addresses 51-58 while retaining physical diagnostic numbers 41-48 for service UI and wiring.
- Preserve sustained/PWM behavior for motors, magnet, relay, and flipper drives; do not turn every output into a fixed pulse.
- Implement every explicit unused switch and lamp address so omissions are distinguishable from unknown data.
- Use the script force, angle, timing, and rotation values as proven authoring baselines, then align geometry to the manual assembly drawings without changing controller causality.

## Sources

- `manual.avengers-limited-edition`: official Stern `Avengers-LE-Manual-compressed.pdf`, SHA-256 `4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62`; I/O charts on PDF pages 63-69, auxiliary board on 108, RGB GI map on 117, assembly drawings throughout, and the views of the playfield from above and below on 49 and 51.
- `photos.avengers-le.pinside-gallery` and `photos.avengers-le.pinside-forum`: four photographs of Limited Editions, retained under the working root's `review-artifacts/stern/avengers-limited-edition-2012/register/` with their hashes in its `manifest.json`.
- `vpx.avengers-le.jp-salas-v600`: known-working JP Salas LE script at vpxtable_scripts revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `c6da231a360a0f062fa5b434d08faca3c1b7b6a5436cc51b5b54dac924e1a3b4`.
- `runtime.avengers-le.boot-start`: isolated exact `avs_170h.zip` run, raw SHA-256 `3fdb8e048c0c8ff130163333e508953b6ec3bfb0670931af9cbddc957c011bd3`; ROM archive SHA-256 `a5ea0eafcc45671ce66b29336c81f875f49515235034520f53e3042dfdefc74d` remains external.
- `runtime.avengers-le.avs-170h.switch-test` and `runtime.avengers-pro.avs-170.switch-test`: hash-pinned switch-test runs of the LE and Pro ROMs on the pinned-revision library (`evidence/runtime/sam/avengers-limited-edition-avs_170h-switch-test-58-61.json` and `avengers-pro-avs_170-switch-test-58-61.json`), retained under the working root's `review-artifacts/avengers-limited-edition-2012/harness/switch-test/`.
"""

PRO_KNOWLEDGE = """# The Avengers Pro (Stern, 2012)

Coverage: **partial - the flash lamps of outputs 18 to 21 and 26, the general illumination, and parts on the ramps, at the lock, below Hulk and the Tesseract and in the left rear corner have only observed positions; everything else is validated**

## Identity and evidence precedence

This definition covers `avs_110`, `avs_140`, `avs_170`, and `avs_170c`. The coloured ROM changes only how the display looks. The working VPW table of the Pro uses `avs_170c`. Its callbacks match the Pro manual, so it decides PinMAME addresses, the initial state, ball routing and what drives what. The Pro manual decides what is fitted, the service numbers, the wiring and the differences between the editions. It has charts and location maps, but no assembly drawings. The harness run of the exact ROM confirms the 128x32 four-bit DMD, GI 0 and conventional lamps.

## Four-ball trough and launcher

The Pro has four balls at switches 18 to 21, and switch 22 is the jam beam above the last place. 18, 19 and 20 are micro switches. 21 and 22 are the two beams of a pair of opto boards. The working table starts with 21, 20, 19 and 18 made, and output 1 lifts the ball at the right end. The shooter lane is matrix switch 23; on the Limited Edition it is dedicated switch D15, public 86, which the Pro leaves unused. Output 2 drives the auto launcher. The table's baseline is a 0.6-second impulse, power 55 and a randomness of 0.5.

## Pro-specific output topology

The Pro does not have the Limited Edition's auxiliary board with eight transistors. Main output 6 resets the HULK drop targets, 12 works the left ramp gate, and 17 (Hulk's arms), 22 (the lock's post) and 23 (Hulk's magnet) each go through a step-up driver board. The pinned PinMAME root configures eight custom callback slots for the whole Avengers family, so a Pro ROM can publish transitions on public 51 to 58 although no such drivers are fitted. Do not build 51 to 58 on a Pro.

The coil chart prints connector J8 for outputs 9 to 16 with pins that outputs 1 to 8 already use. The Limited Edition's chart has the same rows, and somebody corrected the first two by hand to J9. The definition uses J9, the header of these eight drivers on the S.A.M. board.

## Targets and routes

The THOR switches 1 to 4 are fixed targets without a reset output; do not copy the Limited Edition's THOR drop bank. Switch 1 is at the front and 4 at the rear. In the ROM they answer with lamps 14 to 17, in that order; the numbers on the manual's switch map run the other way. The HULK drop targets are switches 52 to 55 from left to right with lamps 47 to 50 below them, one opto board reads all four, and output 6 resets them after the last one falls. The left orbit is switch 47, the right ramp exit 48 and the right orbit 61, where the Limited Edition uses 58. Output 7 opens the left orbit gate and output 12 raises the left ramp gate.

## Hulk, Loki, and Tesseract

Outputs 3 and 4 are two equal coils that turn Hulk in opposite directions; the chart lists no motor. Optos 41 and 42 read his wheel. Output 17, a coil too, lifts the arms. Switch 57 is the plate in front of Hulk, and output 23 energizes the magnet there; the table's magnet radius is 16. Switch 62 holds the ball in the eject hole until output 5 kicks it, in the table at angle 25 with force 20. The Loki optos 49 to 51 read 1 while the lock is empty, and output 22 drops the post that holds the balls. The Tesseract has no drive. The ball turns it, and optos 45 and 46 report the turning.

## Lamps and standard devices

All 80 matrix addresses are present; 40, 56, 59, 64, 72, 74, 76, 77, 79, and 80 are unused. The numbers differ from the Limited Edition's almost everywhere, although most inserts are at the same places, so never share the two matrices by number. GI is address 0. The three pop bumpers use switches 30 to 32 and outputs 9 to 11, left, right and bottom. The slingshots use switches 26 and 27, two leaf switches on each side, and outputs 13 and 14. The flippers use outputs 15 and 16 with dedicated buttons and normally-closed end-of-stroke contacts.

## Flash lamps

The boxes on the manual's coil map are labels beside the parts, not places. Four of them are far from any flash lamp: 18 and 19 stand at the middle of the board's sides, 21 beside Hulk and 26 on the Tesseract's disc. The photographs show one red dome on the left ramp and two reflectors beside the left pop bumper that point at Hulk. Outputs 18 and 21 are placed there.

## Recreation checklist

- Build the four-ball trough, matrix shooter lane, fixed THOR targets, resettable HULK drop targets, the three-ball Loki lock with optos that read 1 when empty, Hulk with his two turning coils, arms, magnet and eject hole, the left orbit and ramp gates, and the free-turning Tesseract.
- Do not add the Limited Edition's bridge, second resettable bank, right orbit and ramp gates, three G.I. colours, six-ball trough, or physical outputs 41 to 48.
- Take addresses from the Pro manual, not from the callback slots of the PinMAME root. Activity on public 53 and 54 during boot is no proof of coils on a Pro.
- Keep the held and pulsed drive of the Hulk coils, magnet, lock, gates and flippers, and use the script's forces as a baseline.

## Sources

- `manual.avengers-pro`: official Stern `Avengers-Pro-Manual.pdf`, SHA-256 `fdabec154947bc814d1b172fe68e91ad440780282c759f71668cfe7754f50031`; switch chart PDF page 13, coil chart 16, lamp chart 19, and the location maps on 14, 17 and 20.
- `manual.avengers-limited-edition`: the Limited Edition's manual, SHA-256 `4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62`, for the plan and views of the board that both editions share.
- `photos.avengers-pro.pinside-gallery`: two photographs of a Pro.
- `vpx.avengers-pro.vpw-1-3-1`: known-working Pro script at vpxtable_scripts revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `85ea928246dbdf4b59a73e5237b6d248970770d3146381b06a1620c92cba21e8`.
- `vpx-table.avengers-pro-archive-45de3964`: the plain Pro table `Avengers (Pro), The (Stern 2012).vpx` for `avs_170`, SHA-256 `45de396493ddf562f06baa6950a5b3b46d7803f4aca1ed1df4ad7f45a6a4c5df`. It places only parts that no drawing or photograph shows, and each of those stays observed.
- `runtime.avengers-pro.avs-170.target-lamps`: harness run that ties the THOR and HULK targets to their lamps (`evidence/runtime/sam/avengers-pro-avs_170-target-lamps.json`).
- `runtime.avengers-pro.boot-start`: isolated exact `avs_170.zip` run, raw SHA-256 `4fa936ed6307059ef69f17100390a96ef91b9a28a65346d6ca8f45e1823122d6`; ROM archive SHA-256 `5bf37fe0f4a7a101d941de3659dd29dd9913b01f020d3202d644a86ed8802cc3` remains external.
"""


LE_LAMPS_SEEN = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 72, 73, 74, 75, 76, 77, 78, 80]
PRO_LAMPS_SEEN = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 60, 61, 62, 63, 65, 66, 67, 68, 69, 70, 71, 73, 75, 78]


def runtime_evidence(limited_edition: bool) -> dict[str, object]:
	machine_id = "stern.avengers-limited-edition.2012" if limited_edition else "stern.avengers-pro.2012"
	driver_id = "avs_170h" if limited_edition else "avs_170"
	raw_sha = "3fdb8e048c0c8ff130163333e508953b6ec3bfb0670931af9cbddc957c011bd3" if limited_edition else "4fa936ed6307059ef69f17100390a96ef91b9a28a65346d6ca8f45e1823122d6"
	rom_sha = "a5ea0eafcc45671ce66b29336c81f875f49515235034520f53e3042dfdefc74d" if limited_edition else "5bf37fe0f4a7a101d941de3659dd29dd9913b01f020d3202d644a86ed8802cc3"
	initial = "17 --initial-switch 18 --initial-switch 19 --initial-switch 20 --initial-switch 21 --initial-switch 22" if limited_edition else "18 --initial-switch 19 --initial-switch 20 --initial-switch 21"
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "libpinmame-gameplay-harness", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "path": f"external:pinmame-game-code/{driver_id}/harness", "sha256": raw_sha, "license": "NOASSERTION", "quality": "validated", "attribution": "Generated locally from PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
		"driver_ids": [driver_id], "machine_ids": [machine_id], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": driver_id, "rom_archive_sha256": rom_sha,
			"raw_runs": [{"name": "boot-start", "sha256": raw_sha, "self_test_pulses": 0}],
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {driver_id} --rom-path <roms> --work-dir <isolated-state> --initial-switch {initial} --pulse 65 --pulse 65 --pulse 65 --pulse 65 --pulse 16 --output <external-json>",
			"observations": {"lamp_addresses_seen": LE_LAMPS_SEEN if limited_edition else PRO_LAMPS_SEEN, "gi_addresses_seen": [0], "solenoid_addresses_seen": [22, 23, 24] if limited_edition else [24, 53, 54], "display_layouts_seen": [{"type": 14, "width": 128, "height": 32, "depth": 4}]},
		},
	}


def _remove_legacy_stubs() -> None:
	for relative_path in LE_LEGACY_STUB_PATHS:
		path = ROOT / relative_path
		if path.exists():
			path.unlink()


def artifacts() -> dict[Path, bytes]:
	"""Every generated file of the Limited Edition, by its path in the repository."""
	definition = build(True)
	audit = le_spatial.spatial_audit(definition, SOURCE_ROOT)
	return {
		LE_PARTIAL_PATH: canonical_bytes(definition),
		LE_EVIDENCE_PATH: canonical_bytes(runtime_evidence(True)),
		LE_SPATIAL_AUDIT_PATH: canonical_bytes(audit),
		LE_SPATIAL_REPORT_PATH: le_spatial.report_markdown(audit).encode("utf-8"),
		LE_KNOWLEDGE_PATH: LE_KNOWLEDGE.replace("## Identity and evidence precedence", "## Unresolved placements\n\n" + "\n".join(f"- {text}" for text in audit["unresolved"]) + "\n\n## Identity and evidence precedence", 1).encode("utf-8"),
	}


def configured_root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


def main(check: bool = False) -> None:
	"""Generate the canonical Avengers LE bundle, or compare it with the files in the repository.

	``curate_avengers_pro_spatial.py`` generates the Pro's files. A promoted LE
	definition is authoritative over the base partial, so it is never replaced here.
	"""
	if check:
		le_spatial.verify_external(SOURCE_ROOT, configured_root)
		stale = [path.as_posix() for path, content in artifacts().items() if not (ROOT / path).is_file() or (ROOT / path).read_bytes() != content]
		if stale or (ROOT / LE_AUTHOR_READY_PATH).exists():
			raise SystemExit(f"out of date: {stale or LE_AUTHOR_READY_PATH.as_posix()}")
		print("The Avengers Limited Edition definition, knowledge note, spatial report and runtime evidence match.")
		return
	if (ROOT / LE_AUTHOR_READY_PATH).exists():
		_remove_legacy_stubs()
		return

	# Build every LE artifact before the first write so generation order cannot
	# leave a newly written artifact based on a later build failure.
	generated = artifacts()
	_remove_legacy_stubs()
	for path, content in generated.items():
		write_bytes(ROOT / path, content)


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the generated files with the repository instead of writing them")
	main(parser.parse_args().check)

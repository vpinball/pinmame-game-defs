"""Build reviewed X-Men Limited Edition and Pro definitions."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from pinmame_game_defs.jsonio import write_json
from pinmame_game_defs.spatial import fail_closed_spatial_partial, spatial_partial_path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG["drivers"] if driver["id"].startswith("xmn_")}

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
VPX_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
MANUAL_HIRES_SOURCE = "manual.x-men-pro-le.2012.high-resolution"
PRODUCT_SOURCE = "stern.x-men-product-page"
LE_VPX_SOURCE = "vpx.x-men-le-vpw-1.0.6"
PRO_VPX_SOURCE = "vpx.x-men-pro-icpjuggla"
PRO_VPX_TABLE_SOURCE = "vpx-table.x-men-pro-physmod5"
LE_RUNTIME_SOURCE = "runtime.x-men-le.boot-start"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(status: str, *source_refs: str) -> dict[str, object]:
	return {"status": status, "source_refs": list(source_refs)}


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


SWITCHES: dict[int, tuple[str, str, bool, tuple[str, ...]]] = {
	1: ("Left two-bank bottom target", "microswitch", True, ()), 2: ("Left two-bank top target", "microswitch", True, ()),
	4: ("Lower-left eject", "microswitch", False, ("ball.loaded",)), 7: ("Right two-bank top target", "microswitch", True, ()),
	8: ("Right two-bank bottom target", "microswitch", True, ()), 11: ("Left ramp exit", "opto", True, ()),
	12: ("Left Nightcrawler down", "microswitch", False, ("position.down",)), 13: ("Left ramp entrance", "opto", True, ()),
	14: ("Left orbit", "leaf", False, ()), 15: ("Tournament start", "button", False, ()),
	16: ("Start", "button", False, ()), 18: ("Trough 4 left", "microswitch", False, ("ball.position",)),
	19: ("Trough 3", "microswitch", False, ("ball.position",)), 20: ("Trough 2", "microswitch", False, ("ball.position",)),
	21: ("Trough 1 right", "microswitch", False, ("ball.position",)), 22: ("Trough jam", "opto", False, ("ball.position",)),
	23: ("Shooter lane", "microswitch", False, ("ball.position",)), 24: ("Left outlane", "leaf", False, ()),
	25: ("Left return lane", "leaf", False, ()), 26: ("Left slingshot", "leaf", True, ()),
	27: ("Right slingshot", "leaf", True, ()), 28: ("Right return lane left", "leaf", False, ()),
	29: ("Right outlane", "leaf", False, ()), 30: ("Left pop bumper", "leaf", True, ()),
	31: ("Right pop bumper", "leaf", True, ()), 32: ("Bottom pop bumper", "leaf", True, ()),
	33: ("Right return lane right", "leaf", False, ()), 34: ("Iceman home", "microswitch", False, ("position.home",)),
	35: ("Iceman away", "microswitch", False, ("position.away",)), 36: ("Wolverine bash target", "microswitch", True, ()),
	38: ("Center lock 2", "opto", False, ("ball.position",)), 39: ("Center lock 3", "opto", False, ("ball.position",)),
	40: ("Center lock 4 top", "opto", False, ("ball.position",)), 41: ("Light lock target left", "microswitch", True, ()),
	42: ("Light lock target right", "microswitch", True, ()), 47: ("Cyclops spinner", "other", True, ()),
	48: ("Right ramp entrance", "opto", True, ()), 49: ("Right orbit", "leaf", False, ()),
	50: ("Left Nightcrawler hit", "microswitch", False, ()), 51: ("Right Nightcrawler hit", "microswitch", False, ()),
	52: ("Right ramp exit", "opto", False, ()), 53: ("Center lock 1 bottom", "opto", False, ("ball.position",)),
	54: ("Left inner loop", "leaf", False, ()), 55: ("Left up-kicker", "microswitch", False, ("ball.loaded",)),
	56: ("Right Nightcrawler down", "microswitch", False, ("position.down",)),
}
LE_ONLY_SWITCHES = {12, 34, 35, 50, 51, 56}


# Buttons, coin switches and service inputs in the cabinet, on both editions.
CABINET_INPUT_ROLES = {
	15: "cabinet.tournament", 16: "cabinet.start",
	65: "cabinet.coin", 66: "cabinet.coin", 67: "cabinet.coin", 68: "cabinet.coin", 69: "cabinet.coin",
	82: "flipper.right.button", 84: "flipper.left.button", 86: "flipper.upper.button",
	-7: "cabinet.tilt", -6: "cabinet.tilt", -5: "service.ticket",
	-3: "service.button", -2: "service.button", -1: "service.button", 0: "service.button",
}


def matrix_switch(number: int, le: bool) -> dict[str, object]:
	spec = SWITCHES.get(number)
	used = spec is not None and (le or number not in LE_ONLY_SWITCHES)
	label = spec[0] if used else f"Unused matrix switch {number}"
	row, column = divmod(number - 1, 16)
	if used:
		sources = (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE) if le else (MANUAL_HIRES_SOURCE, PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE)
	else:
		sources = (MANUAL_HIRES_SOURCE,)
	result: dict[str, object] = {
		"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases("pinmame.switch", number, str(number)), "normally_closed": False,
		"pulse": bool(spec[2]) if used else False, "availability": "used" if used else "unused",
		"physical": {"switch_type": spec[1] if used else "unknown"},
		"wiring": {"board": "CPU/Sound board", "drive_wire": MATRIX_DRIVE[row][0], "drive_connection": MATRIX_DRIVE[row][1], "return_wire": MATRIX_RETURN[column][0], "return_connection": MATRIX_RETURN[column][1]},
		"provenance": provenance("validated", *sources),
	}
	if used and spec[3]:
		result["roles"] = list(spec[3])
	return result


def dedicated_switch(device: int, manual_number: int, label: str, availability: str, switch_type: str, normally_closed: bool, vpx_source: str) -> dict[str, object]:
	if availability != "unused":
		sources = (MANUAL_HIRES_SOURCE, vpx_source, CORE_SOURCE) if vpx_source != PRO_VPX_SOURCE else (MANUAL_HIRES_SOURCE, PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE, CORE_SOURCE)
	else:
		sources = (MANUAL_HIRES_SOURCE, CORE_SOURCE)
	return {
		"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": device},
		"aliases": aliases("pinmame.switch", device, f"D-{manual_number}"), "normally_closed": normally_closed,
		"pulse": False, "availability": availability, "physical": {"switch_type": switch_type},
		"provenance": provenance("validated", *sources),
	}


def inputs(le: bool) -> list[dict[str, object]]:
	vpx_source = LE_VPX_SOURCE if le else PRO_VPX_SOURCE
	items = [matrix_switch(number, le) for number in range(1, 65)]
	dedicated = [
		(65, 1, "Left coin chute", "used", "button", False), (66, 2, "Center coin chute", "used", "button", False),
		(67, 3, "Right coin chute", "used", "button", False), (68, 4, "Fourth coin chute", "optional", "button", False),
		(69, 5, "Fifth coin chute", "optional", "button", False), (70, 6, "Unused dedicated switch D6", "unused", "unknown", False),
		(71, 7, "Unused dedicated switch D7", "unused", "unknown", False), (72, 8, "Unused dedicated switch D8", "unused", "unknown", False),
		(84, 9, "Left flipper button", "used", "button", False), (83, 10, "Left flipper end-of-stroke", "used", "leaf", True),
		(82, 11, "Right flipper button", "used", "button", False), (81, 12, "Right flipper end-of-stroke", "used", "leaf", True),
		(88, 13, "Unused dedicated switch D13", "unused", "unknown", False), (87, 14, "Unused dedicated switch D14", "unused", "unknown", False),
		(86, 15, "Upper-right flipper button", "used", "button", False), (85, 16, "Unused dedicated switch D16", "unused", "unknown", False),
		(-7, 17, "Pendulum tilt", "used", "tilt", False), (-6, 18, "Slam tilt", "used", "tilt", True),
		(-5, 19, "Ticket notch", "optional", "microswitch", False), (-4, 20, "Unused dedicated switch D20", "unused", "unknown", False),
		(-3, 21, "Coin-door Back button", "used", "button", False), (-2, 22, "Coin-door Minus button", "used", "button", False),
		(-1, 23, "Coin-door Plus button", "used", "button", False), (0, 24, "Coin-door Select button", "used", "button", False),
	]
	for spec in dedicated:
		items.append(dedicated_switch(*spec, vpx_source))
	for number in range(1, 9):
		items.append({"id": f"switch.dip-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"), "availability": "used", "physical": {"switch_type": "dip", "location": "CPU/Sound board"}, "provenance": provenance("validated", MANUAL_HIRES_SOURCE, CORE_SOURCE)})
	return items


MAIN_COILS = {
	1: ("Trough up-kicker", "coil", "used"), 2: ("Auto launch", "coil", "used"), 3: ("Lower-left eject", "coil", "used"),
	4: ("Magneto magnet", "magnet", "used"), 5: ("Left up-kicker", "coil", "used"), 6: ("Center lock up-posts", "coil", "used"),
	7: ("Center lock latch", "coil", "used"), 8: ("Shaker motor", "motor", "optional"),
	9: ("Left pop bumper", "coil", "used"), 10: ("Right pop bumper", "coil", "used"), 11: ("Bottom pop bumper", "coil", "used"),
	12: ("Upper-right flipper", "coil", "used"), 13: ("Left slingshot", "coil", "used"), 14: ("Right slingshot", "coil", "used"),
	15: ("Left flipper", "coil", "used"), 16: ("Right flipper", "coil", "used"), 17: ("Left-side double flasher", "flasher", "used"),
	18: ("Right-side flasher", "flasher", "used"), 19: ("Disc clear double flasher", "flasher", "used"), 20: ("Disc blue double flasher", "flasher", "used"),
	21: ("Wolverine flasher", "flasher", "used"), 22: ("Magneto left/right double flasher", "flasher", "used"),
	23: ("Disc motor power", "relay", "used"), 24: ("Coin meter", "coil", "optional"), 25: ("Pop bumper flasher", "flasher", "used"),
	26: ("Orbit diverter", "coil", "used"), 27: ("Iceman ramp motor", "motor", "used"), 28: ("Backpanel left triple flasher", "flasher", "used"),
	29: ("Backpanel right triple flasher", "flasher", "used"), 30: ("Magneto spotlight flasher", "flasher", "used"),
	31: ("Bottom-arch double flasher", "flasher", "used"), 32: ("Magneto figure flasher", "flasher", "used"),
}
MAIN_CONTROL = ["BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY", "BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLU", "ORG-GRY", "ORG-VIO", "VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-YEL", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY", "BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY"]
MAIN_CONNECTION = ["J8-P1", "J8-P3", "J8-P4", "J8-P5", "J8-P6", "J8-P7", "J8-P8", "J8-P9", "J8-P11", "J8-P12", "J8-P14", "J8-P15", "J8-P16", "J8-P17", "J8-P18", "J8-P19", "J7-P2", "J7-P3", "J7-P4", "J7-P6", "J7-P7", "J7-P8", "J7-P9", "J7-P10", "J6-P1", "J6-P2", "J6-P3", "J6-P4", "J6-P5", "J6-P6", "J6-P7", "J6-P8"]
AUX_COILS = {
	51: ("Wolverine magnet", "magnet", "Q41", "ORG-BRN"), 52: ("Left Nightcrawler raise", "coil", "Q42", "ORG-RED"),
	53: ("Right Nightcrawler raise", "coil", "Q43", "ORG-BLK"), 54: ("White GI subtract/dim", "gi", "Q44", "ORG-YEL"),
	55: ("Red GI subtract/dim", "gi", "Q45", "ORG-GRN"), 56: ("Blue GI subtract/dim", "gi", "Q46", "ORG-BLU"),
	57: ("Left Nightcrawler latch release", "coil", "Q47", "ORG-VIO"), 58: ("Right Nightcrawler latch release", "coil", "Q48", "ORG-GRY"),
}


def output(address: int, label: str, kind: str, availability: str, status: str, sources: tuple[str, ...], group: str = "pinmame.output.solenoid", manual_address: str | None = None, physical: dict[str, object] | None = None, wiring: dict[str, object] | None = None, output_id: str | None = None) -> dict[str, object]:
	alias_namespace = "pinmame.lamp" if group == "pinmame.output.lamp" else "pinmame.gi" if group == "pinmame.output.gi" else "pinmame.solenoid"
	result: dict[str, object] = {"id": output_id or f"device.{slug(label)}", "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(alias_namespace, address, manual_address), "availability": availability, "provenance": provenance(status, *sources)}
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


def main_wiring(address: int) -> dict[str, object]:
	if address == 8:
		power_wire, power_connection, voltage, voltage_type = "RED-WHT", "J17-P7", 16, "ac"
	elif address in (12, 15, 16):
		power_wire, power_connection, voltage, voltage_type = "GRY-YEL / RED-YEL", "J10-P6/7", 50, "dc"
	elif address == 4:
		power_wire, power_connection, voltage, voltage_type = "VIO-YEL", "J10-P8", 50, "dc"
	elif address <= 16:
		power_wire, power_connection, voltage, voltage_type = "YEL-VIO", "J10-P9/10", 50, "dc"
	elif address in (23, 26, 27):
		power_wire, power_connection, voltage, voltage_type = "BRN", "J7-P1", 20, "dc"
	elif address == 24:
		power_wire, power_connection, voltage, voltage_type = "RED", "J16-P4-8", 5, "dc"
	else:
		power_wire, power_connection, voltage, voltage_type = "ORG", "J6-P10" if address != 32 else "J10-P8", 20, "dc"
	return {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "power_wire": power_wire, "power_connection": power_connection, "nominal_voltage_v": voltage, "voltage_type": voltage_type, "control_wire": MAIN_CONTROL[address - 1], "control_connection": MAIN_CONNECTION[address - 1]}


def le_coils() -> list[dict[str, object]]:
	items = []
	for address, (label, kind, availability) in MAIN_COILS.items():
		sources = (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE) if availability == "used" else (MANUAL_HIRES_SOURCE,)
		items.append(output(address, label, kind, availability, "validated", sources, manual_address=str(address), wiring=main_wiring(address)))
	for address, (label, kind, transistor, wire) in AUX_COILS.items():
		items.append(output(address, label, kind, "used", "validated", (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE, CORE_SOURCE), manual_address=transistor, wiring={"board": "520-5325-00 eight-transistor auxiliary driver board", "driver_transistor": transistor, "power_wire": "YEL-VIO", "nominal_voltage_v": 50, "voltage_type": "dc", "control_wire": wire}))
	items.append(output(33, "ROM flipper-enable state", "virtual", "used", "validated", (LE_VPX_SOURCE, LE_RUNTIME_SOURCE, CORE_SOURCE), physical={"notes": "PinMAME/VPM software output used by the proven table to gate all three flippers; it is not an I/O Power Driver transistor."}, output_id="virtual.flipper-enable"))
	return items


# The device IDs come from these early labels and never change. curate_xmen_pro_spatial replaces the labels,
# notes and quantities by those of the Pro's own charts.
PRO_USED_MAIN = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 24, 25, 26, 27, 28, 29, 31, 32}
PRO_UNUSED_MAIN = {19, 20, 23, 30}
PRO_COIL_OVERRIDES = {
	17: ("Pro output 17 flasher render group", "flasher"),
	18: ("Pro output 18 flasher render group", "flasher"),
	19: ("Unused Pro output 19 (no Magneto disc clear flasher)", "flasher"),
	20: ("Unused Pro output 20 (no Magneto disc blue flasher)", "flasher"),
	22: ("Pro output 22 flasher render group", "flasher"),
	23: ("Unused Pro output 23 (no Magneto disc motor)", "relay"),
	27: ("Center-left red feature flasher", "flasher"),
	28: ("Pro output 28 backpanel render group", "flasher"),
	29: ("Pro output 29 backpanel render group", "flasher"),
	30: ("Unused Pro output 30", "flasher"),
	31: ("Unresolved Pro output 31 flasher candidate", "flasher"),
	32: ("Wolverine magnet", "magnet"),
}
PRO_COIL_PHYSICAL = {
	32: {"location": "Under the Wolverine bash-toy area", "notes": "The table's cvpmMagnet binds public solenoid 32 to the Wolverine playfield magnet with GrabCenter disabled."},
}


def pro_coils() -> list[dict[str, object]]:
	items = []
	for address, (manual_label, manual_kind, _) in MAIN_COILS.items():
		label, kind = PRO_COIL_OVERRIDES.get(address, (manual_label, manual_kind))
		availability = "used" if address in PRO_USED_MAIN else "unused"
		if address == 8:
			availability = "optional"
		elif address == 24:
			availability = "optional"
		sources = (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE, PRODUCT_SOURCE, MANUAL_HIRES_SOURCE)
		physical = PRO_COIL_PHYSICAL.get(address)
		items.append(output(address, label, kind, availability, "validated", sources, manual_address=str(address), physical=physical, wiring=main_wiring(address)))
	items.append(output(33, "PinMAME SAM game-on state", "virtual", "used", "validated", (CORE_SOURCE,), physical={"notes": "SAM_FASTFLIPSOL synthetic state used for low-latency flipper gating; not a physical I/O Power Driver transistor."}, output_id="virtual.game-on"))
	return items


LAMPS = {
	17: "Omega Red", 18: "Sentinels", 19: "Brotherhood", 20: "Rogue", 21: "Iceman", 22: "Wolverine", 23: "Xavier", 24: "Storm",
	25: "Phoenix", 26: "Cyclops", 27: "Beast", 28: "Sabretooth", 29: "Shadow King", 30: "Hellfire Club", 31: "Juggernaut", 32: "Shoot Again",
	33: "Left Special", 34: "Left return lane", 35: "Left two-bank bottom", 36: "Left two-bank top", 37: "Wolverine", 38: "Wolverine red",
	39: "Start button", 41: "Bottom pop bumper", 42: "Right pop bumper", 43: "Left pop bumper", 45: "Dark Phoenix", 46: "Extra Ball",
	47: "Danger Room", 48: "Villain", 49: "Left inner loop green", 50: "Rogue", 51: "Left inner loop red", 52: "Gambit", 53: "Beast",
	54: "Left orbit red", 55: "Left ramp red", 56: "Storm", 57: "Up-kicker red", 58: "Xavier", 59: "Left eject top", 60: "Light Lock left",
	65: "Magneto green", 66: "Magneto", 67: "Magneto red", 68: "Right return lane left", 69: "Right return lane right", 70: "Right Special",
	71: "Right two-bank bottom", 72: "Right two-bank top", 73: "Iceman", 74: "Right ramp red", 75: "Right inner loop red", 76: "Cyclops",
	77: "Light Lock right", 78: "Right orbit red", 79: "Phoenix", 80: "Right orbit green",
}


def le_lamps() -> list[dict[str, object]]:
	items = []
	for address in range(1, 81):
		label = LAMPS.get(address, f"Unused lamp {address}")
		availability = "used" if address in LAMPS else "unused"
		sources = (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE) if availability == "used" else (MANUAL_HIRES_SOURCE,)
		items.append(output(address, label, "lamp", availability, "validated", sources, "pinmame.output.lamp", str(address), wiring={"board": "I/O Power Driver board lamp matrix", "control_connection": f"matrix-{address}"}, output_id=f"lamp.{slug(label)}-{address}"))
	items.append(output(0, "General illumination master", "gi", "used", "validated", (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE, LE_RUNTIME_SOURCE), "pinmame.output.gi", "GI-0", output_id="gi.master"))
	return items


PRO_LAMPS = {
	3: "Shoot Again", 4: "Left Special", 5: "Left return lane", 6: "Blackbird launch left", 7: "Blackbird launch right", 8: "Right Special",
	9: "Left two-bank bottom", 10: "Left two-bank top", 11: "Left Nightcrawler feature insert", 12: "Dark Phoenix", 13: "Extra Ball",
	14: "Danger Room", 15: "Villain", 16: "Gambit", 17: "Beast", 18: "Far-left upper lane red arrow", 19: "Storm",
	20: "Left ramp red arrow", 21: "Upper-left orbit red arrow", 22: "Rogue", 23: "Left Lock", 24: "Upper-center lane red arrow", 25: "Xavier",
	28: "Left Light Lock", 29: "Right Light Lock", 30: "Wolverine feature insert", 31: "Wolverine red arrow", 33: "Magneto feature insert",
	34: "Center Lock", 35: "Magneto red arrow", 36: "Cyclops red arrow", 37: "Cyclops", 38: "Right Nightcrawler feature insert",
	43: "Iceman red arrow", 44: "Iceman", 45: "Phoenix red arrow", 46: "Phoenix", 47: "Right Lock",
	48: "Magneto completion medallion left", 49: "Magneto completion medallion right",
	50: "Iceman character ring", 51: "Wolverine character ring", 52: "Xavier character ring", 53: "Storm character ring",
	54: "Phoenix character ring", 55: "Cyclops character ring", 56: "Beast character ring", 57: "Rogue character ring",
	60: "Left pop bumper", 61: "Right pop bumper", 62: "Bottom pop bumper",
	65: "Sabretooth", 66: "Shadow King", 67: "Hellfire Club", 68: "Juggernaut", 69: "Brotherhood", 70: "Sentinels", 71: "Omega Red",
}
PRO_SCRIPT_ONLY_LAMPS = {59: "Wolverine feature reflection (script-only)"}


def pro_lamps() -> list[dict[str, object]]:
	items = []
	for address in range(1, 81):
		if address in PRO_LAMPS:
			label = PRO_LAMPS[address]
			items.append(output(address, label, "lamp", "used", "validated", (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE), "pinmame.output.lamp", str(address), None, {"board": "I/O Power Driver board lamp matrix", "control_connection": f"matrix-{address}"}, f"lamp.{slug(label)}-{address}"))
		elif address in PRO_SCRIPT_ONLY_LAMPS:
			label = PRO_SCRIPT_ONLY_LAMPS[address]
			items.append(output(address, label, "lamp", "unknown", "observed", (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE), "pinmame.output.lamp", str(address), None, {"board": "I/O Power Driver board lamp matrix", "control_connection": f"matrix-{address}"}, f"lamp.script-only-reflection-{address}"))
		else:
			items.append(output(address, f"Unused Pro lamp channel {address}", "lamp", "unused", "validated", (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE), "pinmame.output.lamp", str(address), wiring={"board": "I/O Power Driver board lamp matrix", "control_connection": f"matrix-{address}"}, output_id=f"lamp.unused-{address}"))
	items.append(output(0, "General illumination master", "gi", "used", "validated", (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE), "pinmame.output.gi", "GI-0", physical={"notes": "The proven Pro table treats GI callback 0 as active-high master illumination."}, output_id="gi.master"))
	return items


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources: tuple[str, ...], status: str = "validated", positions: list[dict[str, object]] | None = None) -> dict[str, object]:
	result: dict[str, object] = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(status, *sources)}
	if positions:
		result["positions"] = positions
	return result


def le_mechanisms() -> list[dict[str, object]]:
	sources = (MANUAL_HIRES_SOURCE, LE_VPX_SOURCE)
	return [
		mechanism("mechanism.trough", "Four-ball trough", "other", ["device.trough-up-kicker"], ["switch.trough-4-left", "switch.trough-3", "switch.trough-2", "switch.trough-1-right", "switch.trough-jam"], "Four physical balls occupy switches 18-21 from left to right. Output 1 advances the rightmost ball to the shooter lane through jam opto 22; the proven table initializes 18-21 closed.", sources),
		mechanism("mechanism.auto-launcher", "Auto launcher", "kicker", ["device.auto-launch"], ["switch.shooter-lane"], "Output 2 launches a ball held at shooter-lane switch 23. Preserve a manual plunger input as well because the shooter assembly supports player plunges.", sources),
		mechanism("mechanism.lower-left-eject", "Power Scoop lower-left eject", "kicker", ["device.lower-left-eject"], ["switch.lower-left-eject"], "Switch 4 stays active while a ball is held. Output 3 ejects it back onto the playfield; the working VPX geometry uses a near-horizontal 354-degree kick with high speed.", sources),
		mechanism("mechanism.left-up-kicker", "Left vertical up-kicker", "kicker", ["device.left-up-kicker"], ["switch.left-up-kicker"], "Switch 55 holds the ball below the playfield. Output 5 kicks vertically and diverts the ball onto the left ramp.", sources),
		mechanism("mechanism.center-lock", "Magneto four-ball center lock", "other", ["device.center-lock-up-posts", "device.center-lock-latch"], ["switch.center-lock-1-bottom", "switch.center-lock-2", "switch.center-lock-3", "switch.center-lock-4-top"], "A four-position vertical lock is retained by two linked up-posts. Output 6 raises both posts for release; output 7 actuates the latch and the proven script lowers both posts after a 500 ms delay. Sensors 53, 38, 39, and 40 report bottom-to-top occupancy.", sources),
		mechanism("mechanism.orbit-diverter", "Magneto orbit diverter", "diverter", ["device.orbit-diverter"], ["switch.right-orbit"], "Output 26 rotates the orbit diverter between the normal orbit and the route into the rear of the Magneto lock.", sources),
		mechanism("mechanism.magneto-disc", "Magneto magnetic spinning disc", "rotary", ["device.magneto-magnet", "device.disc-motor-power"], [], "PWM output 4 controls the playfield magnet beneath the disc. Output 23 powers the disc motor; no index or home switch exists. The proven VPX implementation uses a turntable speed of 100 with a spin-down value of 10 and keeps the magnet independent of motor state.", sources),
		mechanism("mechanism.wolverine", "Wolverine bash toy and magnet", "toy", ["device.wolverine-magnet"], ["switch.wolverine-bash-target"], "The Wolverine is a passive wobbling bash toy sensed by switch 36. Public auxiliary output 51 (physical Q41) controls the nearby magnet; the proven table does not center-grab the ball, which preserves the real toy's deflecting behavior.", sources),
		mechanism("mechanism.iceman-ramp", "Iceman motorized Ice Slide ramp", "motorized", ["device.iceman-ramp-motor"], ["switch.iceman-home", "switch.iceman-away"], "Output 27 moves the ramp toward the opposite endpoint. Home switch 34 closes at the 14-degree endpoint; away switch 35 closes at the 60-degree endpoint; both are open in transit. The proven 8 ms simulation advances 0.16 degree per tick, reverses the next travel direction at each endpoint, and carries a ball with the rotating ramp rather than letting it fall through.", sources, positions=[{"id": "position.home", "label": "Home / right-side route", "sensors": ["switch.iceman-home"]}, {"id": "position.away", "label": "Away / left-side route", "sensors": ["switch.iceman-away"]}]),
		mechanism("mechanism.left-nightcrawler", "Left Nightcrawler pop-up", "motorized", ["device.left-nightcrawler-raise", "device.left-nightcrawler-latch-release"], ["switch.left-nightcrawler-hit", "switch.left-nightcrawler-down"], "Output 52 raises the figure and clears down switch 12. The top position is held mechanically without an upper sensor. A ball strike closes switch 50 and shakes the figure; output 57 releases the latch so gravity returns it, closing switch 12 only when fully down.", sources, positions=[{"id": "position.down", "label": "Retracted", "sensors": ["switch.left-nightcrawler-down"]}, {"id": "position.up", "label": "Raised and latched", "sensors": []}]),
		mechanism("mechanism.right-nightcrawler", "Right Nightcrawler pop-up", "motorized", ["device.right-nightcrawler-raise", "device.right-nightcrawler-latch-release"], ["switch.right-nightcrawler-hit", "switch.right-nightcrawler-down"], "Output 53 raises the figure and clears down switch 56. The top position is held mechanically without an upper sensor. A ball strike closes switch 51 and shakes the figure; output 58 releases the latch so gravity returns it, closing switch 56 only when fully down.", sources, positions=[{"id": "position.down", "label": "Retracted", "sensors": ["switch.right-nightcrawler-down"]}, {"id": "position.up", "label": "Raised and latched", "sensors": []}]),
		mechanism("mechanism.color-gi", "Red, blue, and white GI mixing", "other", ["device.white-gi-subtract-dim", "device.red-gi-subtract-dim", "device.blue-gi-subtract-dim"], [], "GI 0 is the master on/off state. Modulated public outputs 54-56 map to physical Q44-Q46 and subtract/dim the white, red, and blue channels respectively: the proven table renders channel intensity as 255 minus the output value while GI 0 is on.", sources),
		mechanism("mechanism.flippers", "Three-flipper assembly", "other", ["device.left-flipper", "device.right-flipper", "device.upper-right-flipper", "virtual.flipper-enable"], ["switch.left-flipper-button", "switch.left-flipper-end-of-stroke", "switch.right-flipper-button", "switch.right-flipper-end-of-stroke", "switch.upper-right-flipper-button"], "Outputs 15 and 16 drive the lower flippers; output 12 drives the upper-right flipper. Dedicated inputs 84/83 are left button/EOS, 82/81 right button/EOS, and 86 is the upper staged button. Public virtual output 33 is the ROM flipper-enable state used by the proven table to gate all three coils.", sources),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "other", ["device.left-pop-bumper", "device.right-pop-bumper", "device.bottom-pop-bumper"], ["switch.left-pop-bumper", "switch.right-pop-bumper", "switch.bottom-pop-bumper"], "The three independently switched pops use outputs/switches 9/30 left, 10/31 right, and 11/32 bottom. Output 25 is their shared flasher.", sources),
		mechanism("mechanism.slingshots", "Two slingshots", "other", ["device.left-slingshot", "device.right-slingshot"], ["switch.left-slingshot", "switch.right-slingshot"], "Left and right slings use output/switch pairs 13/26 and 14/27.", sources),
		mechanism("mechanism.spinner", "Cyclops spinner", "rotary", [], ["switch.cyclops-spinner"], "Each rotation pulse of the passive Cyclops spinner closes switch 47.", sources),
		mechanism("mechanism.standup-targets", "Seven standup targets", "other", [], ["switch.left-two-bank-bottom-target", "switch.left-two-bank-top-target", "switch.right-two-bank-top-target", "switch.right-two-bank-bottom-target", "switch.light-lock-target-left", "switch.light-lock-target-right", "switch.wolverine-bash-target"], "The left Hellfire pair is switches 1/2, the right Brotherhood pair 7/8, the Light Lock pair 41/42, and Wolverine is switch 36. These are standups/bash targets, not resettable drop targets.", sources),
		mechanism("mechanism.ramps-and-orbits", "Ramps, loops, and lane guides", "other", [], ["switch.left-ramp-exit", "switch.left-ramp-entrance", "switch.left-orbit", "switch.right-ramp-entrance", "switch.right-orbit", "switch.right-ramp-exit", "switch.left-inner-loop"], "Build the two main molded ramps plus the Iceman transfer ramp, the left and right orbits, and the inner loop. Switches 13/11 bracket the left ramp, 48/52 the right ramp, 14/49 the outer orbits, and 54 the inner loop.", sources),
		mechanism("mechanism.optional-shaker", "Optional shaker motor", "motorized", ["device.shaker-motor"], [], "Output 8 is the optional 16 VAC shaker installation and may be absent from a stock machine.", sources),
	]


def pro_mechanisms() -> list[dict[str, object]]:
	sources = (PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE, PRODUCT_SOURCE)
	return [
		mechanism("mechanism.trough", "Four-ball trough", "other", ["device.trough-up-kicker"], ["switch.trough-4-left", "switch.trough-3", "switch.trough-2", "switch.trough-1-right", "switch.trough-jam"], "The working Pro script models four balls at switches 18-21 with output 1 feeding the shooter lane through jam opto 22.", sources),
		mechanism("mechanism.auto-launcher", "Auto launcher", "kicker", ["device.auto-launch"], ["switch.shooter-lane"], "Output 2 launches the ball from switch 23.", sources),
		mechanism("mechanism.lower-left-eject", "Power Scoop lower-left eject", "kicker", ["device.lower-left-eject"], ["switch.lower-left-eject"], "Switch 4 holds the ball and output 3 ejects it.", sources),
		mechanism("mechanism.left-up-kicker", "Left vertical up-kicker", "kicker", ["device.left-up-kicker"], ["switch.left-up-kicker"], "Switch 55 holds the ball; output 5 kicks it vertically onto the left ramp.", sources),
		mechanism("mechanism.center-lock", "Magneto four-ball center lock", "other", ["device.center-lock-up-posts", "device.center-lock-latch"], ["switch.center-lock-1-bottom", "switch.center-lock-2", "switch.center-lock-3", "switch.center-lock-4-top"], "The dual up-post lock uses outputs 6/7 and occupancy sensors 53, 38, 39, and 40.", sources),
		mechanism("mechanism.orbit-diverter", "Magneto orbit diverter", "diverter", ["device.orbit-diverter"], ["switch.right-orbit"], "Output 26 sends the orbit shot into the rear of the lock.", sources),
		mechanism("mechanism.magneto-magnet", "Magneto playfield magnet", "other", ["device.magneto-magnet"], [], "PWM output 4 controls the Magneto magnet. The Pro has no spinning disc motor.", sources),
		mechanism("mechanism.wolverine", "Wolverine bash toy and magnet", "toy", ["device.wolverine-magnet"], ["switch.wolverine-bash-target"], "Switch 36 senses the passive wobbling bash toy; the proven Pro table binds output 32 to a nearby playfield magnet with center-grab disabled, so the ball is deflected rather than rigidly centered.", sources),
		mechanism("mechanism.flippers", "Three-flipper assembly", "other", ["device.left-flipper", "device.right-flipper", "device.upper-right-flipper"], ["switch.left-flipper-button", "switch.left-flipper-end-of-stroke", "switch.right-flipper-button", "switch.right-flipper-end-of-stroke", "switch.upper-right-flipper-button"], "Physical outputs 15/16 drive the lower pair and output 12 drives the upper-right flipper; dedicated switch 86 is the staged upper button. The legacy table visually couples the upper flipper to output 16 and comments out callback 12, so recreations must retain the physical 12/86 mapping instead of copying that shortcut.", sources),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "other", ["device.left-pop-bumper", "device.right-pop-bumper", "device.bottom-pop-bumper"], ["switch.left-pop-bumper", "switch.right-pop-bumper", "switch.bottom-pop-bumper"], "The three pop output/switch pairs are 9/30, 10/31, and 11/32.", sources),
		mechanism("mechanism.slingshots", "Two slingshots", "other", ["device.left-slingshot", "device.right-slingshot"], ["switch.left-slingshot", "switch.right-slingshot"], "Left and right slings use output/switch pairs 13/26 and 14/27.", sources),
		mechanism("mechanism.spinner", "Cyclops spinner", "rotary", [], ["switch.cyclops-spinner"], "The passive spinner pulses switch 47.", sources),
		mechanism("mechanism.standup-targets", "Seven standup targets", "other", [], ["switch.left-two-bank-bottom-target", "switch.left-two-bank-top-target", "switch.right-two-bank-top-target", "switch.right-two-bank-bottom-target", "switch.light-lock-target-left", "switch.light-lock-target-right", "switch.wolverine-bash-target"], "The seven physical targets are the two Hellfire, two Brotherhood, two Light Lock, and Wolverine bash targets.", sources),
		mechanism("mechanism.ramps-and-orbits", "Two ramps and orbit network", "other", [], ["switch.left-ramp-exit", "switch.left-ramp-entrance", "switch.left-orbit", "switch.right-ramp-entrance", "switch.right-orbit", "switch.right-ramp-exit", "switch.left-inner-loop"], "The Pro has two molded ramps, left/right orbits, and the inner loop; it does not have the Iceman transfer ramp. Lamps 11 and 38 retain Nightcrawler-themed printed feature art but are static inserts, not sensors or moving mechanisms.", sources),
		mechanism("mechanism.optional-shaker", "Optional shaker motor", "motorized", ["device.shaker-motor"], [], "Output 8 is the optional 16 VAC shaker installation and may be absent from a stock machine.", sources),
	]


LE_DRIVER_IDS = {"xmn_102", "xmn_120h", "xmn_121h", "xmn_122h", "xmn_123h", "xmn_124h", "xmn_130h", "xmn_150h", "xmn_151h", "xmn_151hc"}


def driver_records(le: bool) -> list[dict[str, object]]:
	selected = []
	for driver_id, source in DRIVERS.items():
		if (driver_id in LE_DRIVER_IDS) != le:
			continue
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		if driver_id.endswith("c"):
			record["variant_notes"] = "Colored-ROM modification only; physical I/O and mechanisms are unchanged."
		elif driver_id == "xmn_102":
			record["variant_notes"] = "Early Limited Edition firmware is explicitly identified as LE by PinMAME despite lacking the later h suffix; it uses the LE playfield."
		else:
			record["variant_notes"] = "Firmware revision within this physical edition; playfield I/O and mechanisms are unchanged."
		selected.append(record)
	return sorted(selected, key=lambda record: record["id"])


X_MEN_MANUAL_EXCERPTS = [
	{
		"id": "excerpt.x-men.switch-matrix",
		"locator": "XMenManual_042214-high-resolution.pdf page 56, printed page 4, complete Switch Matrix Grid #1-#64",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/switch-matrix.md",
		"sha256": "9b8c4719bf30de4b2b1218ad3c0164331fdc583a21368a3c5265bac57959d72c",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/switch-matrix.webp",
		"image_sha256": "522d73fee3fe50e23740bd331c4e675eb4d74745a0414c8858bd0e00947236a5",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 56, crop box 0.12,0.08,0.92,0.84, scanned page rendered at its native resolution (embedded image xref 258, 3557px across 11.78in), rendered at 75 dpi, capped to 700px wide, grayscale, 700x471 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.switch-locations",
		"locator": "XMenManual_042214-high-resolution.pdf page 57, printed page 5, complete Switch Locations drawing and wiring diagrams",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/switch-locations.md",
		"sha256": "aacfb2807d55b5b5cbd3668e79cc9067794a848436be370e655cc6f19edec342",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/switch-locations.webp",
		"image_sha256": "a7a61faba7ac3dd82ea6c507397b4455984e80214188350305788647e8970131",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 57, crop box 0.03,0.07,0.98,0.96, scanned page rendered at its native resolution (embedded image xref 263, 2578px across 8.54in), rendered at 64 dpi, capped to 500px wide, grayscale, 501x663 WebP quality 50",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.trough-assembly",
		"locator": "XMenManual_042214-high-resolution.pdf page 3, printed page b3, four-ball trough cut-away and dual-opto assembly",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/trough-assembly.md",
		"sha256": "685f27f05770fe23297f2e3522927d47a22b7696b149cd6a9cb598924a7047c5",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/trough-assembly.webp",
		"image_sha256": "1925b74ccaed87f11e00a415afab806aa85f0e04e285044b9a9cd1325c45be4d",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 3, crop box 0.1,0.34,0.96,0.9, scanned page rendered at its native resolution (embedded image xref 9, 2578px across 8.54in), rendered at 113 dpi, capped to 800px wide, grayscale, 801x738 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.lamp-matrix",
		"locator": "XMenManual_042214-high-resolution.pdf page 58, printed page 6, complete Lamp Matrix Grid #1-#80",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/lamp-matrix.md",
		"sha256": "2cbd92d33d80ca12cc5e862b62a2f8f23da711196b714a57f17774c087a38400",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/lamp-matrix.webp",
		"image_sha256": "1f2dd23dcf23396431006420810bd61185807a54a98d6b575e89fdd952cff022",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 58, crop box 0.12,0.09,0.92,0.84, scanned page rendered at its native resolution (embedded image xref 267, 3562px across 11.79in), rendered at 75 dpi, capped to 700px wide, grayscale, 700x465 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.lamp-locations",
		"locator": "XMenManual_042214-high-resolution.pdf page 59, printed page 7, complete Lamp Locations drawing",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/lamp-locations.md",
		"sha256": "2129caf644e5b0b7ce922f99fcf44539a37cdf52dd144535f5d18227c65775ea",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/lamp-locations.webp",
		"image_sha256": "f35b91e79b75a7833a5fd4f013b4c1c375b074925ad8981f6fb51bb4f02e31c4",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 59, crop box 0.12,0.08,0.84,0.95, scanned page rendered at its native resolution (embedded image xref 271, 2502px across 8.28in), rendered at 84 dpi, capped to 500px wide, grayscale, 501x856 WebP quality 50",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.coils-detailed-chart",
		"locator": "XMenManual_042214-high-resolution.pdf page 60, printed page 8, complete Coils Detailed Chart Table Q1-Q32",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/coils-detailed-chart.md",
		"sha256": "c553b9423dc0cd549ba72a14bd6d188870d24829ae91b227e55e61766316fa69",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/coils-detailed-chart.webp",
		"image_sha256": "e1847c837acb855bfb977fc6265877557d6a1bdcedf25215c43838fd60279537",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 60, crop box 0.08,0.08,0.96,0.9, scanned page rendered at its native resolution (embedded image xref 275, 2537px across 8.40in), rendered at 82 dpi, capped to 600px wide, grayscale, 601x792 WebP quality 60",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.coil-locations",
		"locator": "XMenManual_042214-high-resolution.pdf page 61, printed page 9, complete coil/flasher location drawing",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/coil-locations.md",
		"sha256": "0e02b06b71b8d06404946b394ea23c03675b2a01407d0d59803e87ef18a58ac5",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/coil-locations.webp",
		"image_sha256": "61be164568e617b70f2cdbdaf0e8a88112d63d640cfae933500d86af60f16264",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 61, crop box 0.03,0.07,0.98,0.96, scanned page rendered at its native resolution (embedded image xref 280, 2530px across 8.38in), rendered at 64 dpi, capped to 500px wide, grayscale, 501x663 WebP quality 50",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.magneto-disc-coil-locations",
		"locator": "XMenManual_042214-high-resolution.pdf page 61, printed page 9, native-resolution Magneto disc region with reproducible frame and device-symbol measurements",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/magneto-disc-coil-locations.md",
		"sha256": "b625823903a591e08cdf9039e4db748a16181cc8502139433242c57880e273c2",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/magneto-disc-coil-locations.webp",
		"image_sha256": "ebec8fc15f256805cdeb96e5729756949ba6644beb5f90be4379baee12ae8cef",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 61, crop box 0.2,0.37,0.45,0.54, scanned page rendered at its native resolution (embedded image xref 280, 2530px across 8.38in), rendered at 302 dpi, grayscale, 625x602 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, measured and visually verified against the native-resolution rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.auxiliary-coils",
		"locator": "XMenManual_042214-high-resolution.pdf page 62, printed page 10, LE auxiliary coil chart Q41-Q48",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/auxiliary-coils.md",
		"sha256": "c6095e5b97b9110b45fb28b0eab8a778efba5be54c41968842f698b253810277",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/auxiliary-coils.webp",
		"image_sha256": "67956058e933cff555a3fccf1237d7493686b351b1e88208a9a87cb4de0b046f",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 62, crop box 0.08,0.08,0.86,0.62, scanned page rendered at its native resolution (embedded image xref 284, 2537px across 8.40in), rendered at 109 dpi, capped to 700px wide, grayscale, 701x687 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.red-gi-map",
		"locator": "XMenManual_042214-high-resolution.pdf page 109, printed GI sheet Y13, complete Red GI Map",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/red-gi-map.md",
		"sha256": "d88b6e6ca2d6cea5937072a5eee45072817d5f4ad6aaa0c7441a61e36fd083e5",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/red-gi-map.webp",
		"image_sha256": "e4da63b301d0936fec99a8a5964816a17f93c68a0406848cc49886881c8af96c",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 109, crop box 0.06,0.04,0.96,0.97, scanned page rendered at its native resolution (embedded image xref 500, 2509px across 8.31in), rendered at 94 dpi, capped to 700px wide, grayscale, rotated 270 degrees counter-clockwise, 1024x701 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.white-gi-map",
		"locator": "XMenManual_042214-high-resolution.pdf page 110, printed GI sheet Y14, complete White GI Map",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/white-gi-map.md",
		"sha256": "7cdec8be0f2040906ee01dd38b422f0fe218aa30dfb4b7c0d036b80b3b97b540",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/white-gi-map.webp",
		"image_sha256": "a2a05706d9dfb22cabf93d39d1dc6b8d72fd3cb7c2dc8faf9c77ed59ba2fd487",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 110, crop box 0.06,0.04,0.96,0.97, scanned page rendered at its native resolution (embedded image xref 504, 2516px across 8.33in), rendered at 94 dpi, capped to 700px wide, grayscale, rotated 90 degrees counter-clockwise, 1024x701 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
	{
		"id": "excerpt.x-men.blue-gi-map",
		"locator": "XMenManual_042214-high-resolution.pdf page 111, printed GI sheet Y15, complete Blue GI Map",
		"path": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/blue-gi-map.md",
		"sha256": "67ee5a18b24687f5f9a217d212030ad00bc34c8481bef25967d8e5ec790b3353",
		"image": "evidence/excerpts/stern.x-men-pro-limited-edition.2012/blue-gi-map.webp",
		"image_sha256": "0ec8096887545c336ed22a70ac316344c6959da8aaf3402e391a82ec7ee54b8c",
		"image_derivation": "XMenManual_042214-high-resolution.pdf page 111, crop box 0.06,0.04,0.96,0.97, scanned page rendered at its native resolution (embedded image xref 509, 2516px across 8.33in), rendered at 94 dpi, capped to 700px wide, grayscale, rotated 270 degrees counter-clockwise, 1024x701 WebP quality 70",
		"method": "manual", "transcribed_by": "curator, visually verified against the rendered page", "reviewed": True,
	},
]


def sources(le: bool) -> list[dict[str, object]]:
	vpx_source = {"id": LE_VPX_SOURCE if le else PRO_VPX_SOURCE, "kind": "vpx_script", "uri": "https://github.com/sverrewl/vpxtable_scripts/blob/0c036bb61b4b4e8c778c37559f6795df8cd1521e/X-Men%20LE%20%28Stern%202012%29%20VPW%20v1.0.6.vbs" if le else "https://github.com/sverrewl/vpxtable_scripts/blob/0c036bb61b4b4e8c778c37559f6795df8cd1521e/X-Men%28ICPjuggla%296-27c.vbs", "revision": VPX_REVISION, "sha256": "6d445e52398640bd35a498553bb0ba32f1b9ce23e2964d0694c18ff2e9225650" if le else "2441d88ab8aef581fcdef3dd5c0b9523a36feb3ce4afb6133811f1f01b381afb", "locator": "X-Men LE (Stern 2012) VPW v1.0.6.vbs: initialization, solenoid callbacks, GI callbacks, Iceman movement, Nightcrawler state machines, Magneto disc, lock, kickers, trough, and switches" if le else "X-Men(ICPjuggla)6-27c.vbs: Pro ROM xmn_151, solenoid callbacks, lamp callback addresses, Wolverine and Magneto magnets, trough, lock, kickers, ramps, and switches", "license": "NOASSERTION", "attribution": "Table authors credited in the script and vpxtable_scripts contributors"}
	result = [
		{"id": MANUAL_HIRES_SOURCE, "kind": "manual", "uri": "https://primetimeamusements.com/wp-content/uploads/2015/05/XMenManual_042214.pdf", "sha256": "d793836fefab6c0de53463943e36245c7ed800d5ca86675e3c2b2f46df693643", "locator": "Higher-resolution scan of the same Stern manual; the page-3 trough cut-away identifies the vertically stacked switch-21/switch-22 dual-opto exit assembly, switch pages 56-57 cover matrix and locations, lamp pages 58-59 cover the matrix and locations, low-current pages 60-61 cover output inventory and locations, page 62 covers auxiliary LE coils, and GI maps are on pages 109-111. Selected pages are retained as hash-locked renders under external:pinmame-manuals/by-machine/stern.x-men-pro-limited-edition.2012/primetime-amusements/extracted/rendered-pages; page 60 lacks a Q18 X2 marker while page 61 draws two Q18 callouts, and both are LE-only.", "license": "NOASSERTION", "attribution": "Stern Pinball manual mirrored by PrimeTime Amusements", "original_filename": "XMenManual_042214-high-resolution.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-02T00:00:00Z", "excerpts": X_MEN_MANUAL_EXCERPTS},
		vpx_source,
		{"id": PRODUCT_SOURCE, "kind": "human_review", "uri": "https://sternpinball.com/game/x-men-pro/", "locator": "Manufacturer Pro and Limited Edition feature inventories, including edition-only Ice Slide, Nightcrawler, spinning disc, and color GI mechanisms", "license": "NOASSERTION", "attribution": "Stern Pinball", "acquired_at": "2026-08-02T00:00:00Z"},
		{"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sam.c X-Men INITGAME and full driver family; src/wpc/sam_original.c historical ROM identity; public custom outputs 51-58 for the eight-transistor board", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames X-Men driver records", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
	]
	if le:
		result.append({"id": LE_RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": "external:pinmame-game-code/xmn_151h/harness/boot-start-le.json", "revision": PINMAME_REVISION, "sha256": "72730b25d7cec239eac1d8df6039f0c465e2c729070d49acebec8d22aa5cb61c", "locator": "Exact xmn_151h boot/start scenario with switches 18-21 initialized, four coin pulses, and start; ROM archive SHA-256 cc8069743e6a0f45c3b310c0804230241739b5cf8c51f0481d96810f9edab5be", "license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external"})
	else:
		result.append({
			"id": PRO_VPX_TABLE_SOURCE,
			"kind": "vpx_table",
			"known_working": True,
			"uri": "https://vpuniverse.com/files/file/2679-x-men-pro-stern-2012-85vett/",
			"sha256": "00784b76eb35991d4bb4b13939862f67506f06cb017426668d57a66ded8829d8",
			"locator": "Exact retained source: external:pinmame-vpx-sources/stern/x-men-pro-2012/source/XMen FS (physmod5).zip -> XMen FS (physmod5)/XMen FS  (physmod5).vpt; archive SHA-256 6f5eae417c894af5947a819448f45616cb2348a1cfdca5cff544e6bdcda439fb; embedded script SHA-256 90cd88f121798f7c91ba738713c2aae99784751637380beb864ee3e2bcde25cb. Raw coordinate candidates come from external:pinmame-vpx-sources/stern/x-men-pro-2012/analysis/physmod5/inventory.json SHA-256 d197a15cccc29b18be6d5b9128b110b83fd2aa3b109a9c0df8d2ffff174303e8, an unidentified and lossy ad-hoc .NET extraction with no retained helper source/version; it is not reproducible geometry. Pinned vpxtool git:v0.33.3 gamedata proves bounds left=0, top=0, right=959, bottom=2162. A full coordinate extraction was attempted through the repository's exact-byte .vpx copy shim and reproducibly failed with exit 101 in vpin-0.26.4 before writing any extracted files; the portable failure record is retained at external:pinmame-vpx-sources/stern/x-men-pro-2012/extraction/vpxtool-0.33.3-full/failure.json, SHA-256 1d66232147c795bcddac0b57cf8bd78f03554cf039f0e5d195773f0df513878d. The spatial audit records every artifact hash and keeps all raw positions non-canonical.",
			"license": "NOASSERTION",
			"attribution": "85vett and table authors credited by the archived table",
			"original_filename": "XMen FS (physmod5).vpt",
			"rights": "NOASSERTION",
			"acquired_at": "2026-08-02T00:00:00Z",
		})
	return result


def build_le() -> dict[str, object]:
	return {
		"format": "pinmame-machine-definition", "schema_version": 1,
		"machine": {"id": "stern.x-men-limited-edition.2012", "name": "X-Men Limited Edition (Magneto / Wolverine)", "manufacturer": "Stern", "year": 2012, "kind": "physical_pinball", "model_number": "I-00D2", "ipdb_id": 5823, "opdb_id": "Grj6X-MJNV1-AOwN1"},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(True), "inputs": inputs(True), "outputs": le_coils() + le_lamps(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance("validated", CORE_SOURCE, LE_VPX_SOURCE, LE_RUNTIME_SOURCE)}],
		"mechanisms": le_mechanisms(), "relationships": [], "sources": sources(True),
		"knowledge": {"path": "knowledge/stern/x-men-limited-edition-2012.md", "status": "complete"}, "conflicts": [],
	}


def build_pro() -> dict[str, object]:
	return {
		"format": "pinmame-machine-definition", "schema_version": 1,
		"machine": {"id": "stern.x-men-pro.2012", "name": "X-Men Pro", "manufacturer": "Stern", "year": 2012, "kind": "physical_pinball", "model_number": "I-00D1", "ipdb_id": 5822, "opdb_id": "Grj6X-MJwj5"},
		# This is only the inventory. curate_xmen_pro_spatial corrects it, places it and completes the record.
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(False), "inputs": inputs(False), "outputs": pro_coils() + pro_lamps(),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "provenance": provenance("validated", CORE_SOURCE, PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE)}],
		"mechanisms": pro_mechanisms(), "relationships": [], "sources": sources(False),
		"knowledge": {"path": "knowledge/stern/x-men-pro-2012.md", "status": "complete"},
		"conflicts": [],
	}


LE_KNOWLEDGE = """# X-Men Limited Edition (Stern, 2012)

Coverage: **partial. Two questions are open: which two of the four flashers at the Magneto disc belong to output 19 and which to output 20, and where exactly the twelve bulbs of the back panel are.**

## Identity and evidence

This definition covers both artwork packages of the Limited Edition: Magneto LE (IPDB 5823, 250 units) and Wolverine LE (IPDB 5824, 300 units), Stern model I-00D2. They share playfield and I/O and differ in trim, such as a red or a blue bottom arch. Drivers `xmn_*h`/`xmn_*hc` are their firmware, and PinMAME names early `xmn_102` a Limited Edition ROM too. The Pro has other hardware and its own record.

The known-working `X-Men LE (Stern 2012) VPW v1.0.6.vbs` decides public addresses, callbacks, initial states and causality. The manual decides the physical inventory, wiring and assemblies; the V1.51 ROM's own name tables confirm every switch, lamp and output name and the number of bulbs per flasher output. Positions are measured on the manual's drawings, on a scan of a bare Limited Edition board and on photographs of real machines, not copied from a table. The drawings are wrong about two places: SHOOT AGAIN (lamp 32) is at (.424, .854), and the spotlight behind the right slingshot stands at its front post, at (.620, .739), not at the rear post as on the Pro. The machine has I/O Power Driver board 520-5317-00, not the Pro's 520-5249-00.

## Controller and start

Switches are 1-64; cabinet switches use PinMAME's 65-72, 81-88 and -7 to 0; the DIP switches are 1-8. The four-ball trough closes 18-21 at the start: 21 is the lower opto at the up-kicker, 20, 19 and 18 are microswitches, and opto 22 above 21 sees a ball that leaves or is stuck. The ROM's transistors 1-32 are public outputs 1-32, and those of the auxiliary board, 41-48, are public 51-58. Output 33 is PinMAME's flipper-enable state and no transistor.

## What only this edition has

Switches 12, 34, 35, 50, 51 and 56; outputs 19, 20, 23, 27 and 51-58; the disc, the Iceman ramp, both Nightcrawlers and the coloured general illumination. Do not carry them over to a Pro.

## Magneto disc and its flashers

A relay on output 23 runs the disc's motor. There is no index switch. Output 4 works the magnet under the disc, whether the disc turns or not.

Four flashers stand around the disc: two red and two blue bulbs, each pair on opposite corners. The red pair is at the front left and the rear right. The chart calls output 19 DISC CLEAR and 20 DISC BLUE, the ROM calls 19 DISC (RED) and 20 DISC (BLUE), so by the names 19 is the red pair. The coil drawing prints the two numbers the other way round, and no source shows an output number and a lit bulb at once. The record follows names and bulbs and keeps the question open. In play it hardly shows: the ROM lights both pairs together, except in a chase at the start of the multiball with the fourth locked ball, where the flashers come on one by one.

## Magneto's lock

The orbit diverter on output 26 sends a ball into the rear of the lock. Four balls stand in line behind two linked posts. Output 6 raises the posts and a latch holds them up. Output 7 pulls the latch, the posts drop and the balls roll out; the proven table drops them 500 ms after the output. Switch 53, a rollover, is the first place at the posts; optos 38, 39 and 40 are the places behind it.

## Nightcrawlers

Output 52 raises the left figure and 53 the right one, and a latch holds the figure up; no switch reports the upper end. Switches 12 and 56 are closed only while a figure is fully down. A leaf switch behind each figure, 50 and 51, sees a ball strike it. Outputs 57 and 58 pull the latches and the figures fall. Move a ball that rests on the opening out of the way before a figure rises, as the proven table does.

## Iceman ramp

Output 27 works the relay board of a motor under the board. A pin on the motor's wheel runs in a slotted arm on the ramp's shaft, so the motor always turns the same way and the ramp swings to and fro. Home, switch 34, has the ramp parked along the right side, 14 degrees in the proven table; away, switch 35, has it across the playfield, 60 degrees. Both are open on the way. The relay shorts the motor at rest, so the ramp stops at once. A ball on the ramp moves with it.

## Wolverine, ejects and the rest

The Wolverine figure does not move away; it wobbles when a ball hits it and works leaf switch 36 through a lifter. Its head is lit by lamp 63, a double LED. The magnet in front of it is public output 51. Lamp 37 and flasher 21 stand side by side under the WOLVERINE insert.

The scoop at switch 4 kicks out with output 3; lamp 59 above it lights it. The up-kicker at switch 55 lifts a ball onto the left ramp with output 5. Output 2 launches from switch 23. The four ramp gates 11, 13, 48 and 52 are microswitches with a wire, not optos. Each slingshot has two contacts on one switch address. The spotlight on output 30 stands on a post by the right pop bumper and points at the Magneto figure, whose own bulb is output 32. Outputs 17 and 18 are two blue domes on the left and one yellow dome on the right.

The machine has four balls, three flippers with the upper right one on output 12 and button 86, three pop bumpers, two slingshots, one spinner (47), two ramps and seven stand-up targets: Hellfire 1 and 2, Brotherhood 7 and 8, Light Lock 41 and 42, Wolverine 36. None of them drops. The shaker on output 8 is optional.

## Lamps and general illumination

Lamps 17-80 are used but for 44, 61, 62 and 64; 1-16 are blank. Lamp 39 is the Start button and 40 the tournament button.

GI 0 switches all strings. Outputs 54, 55 and 56 each work a relay whose normally closed contact carries the white, red or blue string: a string is lit while GI is on and its output is off, which is why the proven table draws each colour as `255 - output`. The three G.I. maps of the manual lead from each colour to its sockets. Three sockets whose line is not clear, at (.186, .022), (.776, .122) and (.875, .465), and the two spotlights behind the slingshots have no colour in this record.

Six G.I. bulbs sit at the slot in the back panel, and three flash bulbs of output 28 and three of output 29 hang behind it. They lie on the rear edge, and their places along it are observed: the manual draws this edition's panel, but the scale of that drawing on the board was measured on photographs of a Pro. The row at the slot runs from .20 to .81, the hanging row from .24 to .78. A ruler laid along the panel of a Limited Edition, or two or three photographs of a lit one from clearly different heights, would settle them.

Eight outputs and two switches have places that rest on one drawing alone: the launcher (2), the slingshot coils (13 and 14), the right one of each pair of disc flashers (19 and 20), the diverter (26), the ramp's motor (27) with its limit switches (34 and 35), and the two bulbs in the bottom arch (31).
"""


PRO_KNOWLEDGE = """# X-Men Pro (Stern, 2012)

Coverage: **author ready.**

## Identity and sources

This record covers Stern model I-00D1, IPDB 5822, with the drivers `xmn_100`, `xmn_104`, `xmn_105`, `xmn_130`, `xmn_150`, `xmn_151` and `xmn_151c`. The last one only changes the ROM's colours. The two Limited Editions have their own record, playfield, auxiliary board and drivers.

The Pro has its own service book. Its switch, coil and lamp charts and its three location drawings decide what is fitted. The combined Pro and Limited Edition manual prints the Limited Edition's charts, so its lamp names, low-current outputs and general illumination maps do not describe this game. The table `XMen FS (physmod5).vpt` decides how the ROM's outputs and switches behave in play. The V1.51 ROM's own name tables and its lamp and coil tests agree with the Pro's charts on every fitted lamp and output.

## Controller

The game runs on Stern S.A.M. hardware. The switch matrix is public 1-64. The cabinet switches are 65-72, 81-88 and -7 to 0, and the DIP switches are 1-8. Lamps are 1-80, coils and flashers 1-32, the general illumination is output 0. Output 33 is PinMAME's own game-on state. The display is a 128 by 32 dot matrix in four shades. The Limited Edition's outputs 51-58 do not exist here.

Start with four balls in the trough: switches 18-21 closed, 22 clear, and all other ball switches open.

## Switches

- The ramp gates 11, 13, 48 and 52 are microswitches. The lock has three opto beams, 38, 39 and 40, and a rollover, 53, at its open end.
- The matrix prints a left spinner at 12. No Pro has one: the location drawing has no 12 and the ROM calls the address unused. The one spinner is 47, in front of the right inner loop.
- Switch 36 is the Wolverine figure. The matrix calls it DISK MAGNET SW. 1. Its part is a leaf switch. No page shows whether the six stand-up targets have leaf switches or microswitches.
- The tournament button, switch 15 with lamp 2, is optional. The factory cabinet has a black plug in its hole.
- The lower flippers have end-of-stroke contacts 83 (left) and 81 (right), both closed at rest. The buttons are 84, 82 and, for the upper flipper, 86.

## Lamps

The matrix has 61 lamps. Two are in the cabinet, 1 (Start) and 2 (optional tournament button). Three are LED boards in the pop bumpers, 60-62. Lamp 59, LEFT EJECT TOP, is a bulb over the scoop; the table draws only its reflection. All others stand under inserts, one bulb each. Lamps 50-57 form the ring of characters between the slingshots. Lamps 11 and 38 carry Nightcrawler artwork, but they mark the ramp entrances. Lamps 28 and 29 are LIGHT LOCK in the ROM and CENTER TARGETS in the chart.

The table shows each insert with two layers, `lN` and `lNa`. They are one lamp.

## Flashers

| Output | Flasher | Bulbs |
| ---: | --- | ---: |
| 17 | Two domes on the left side | 2 |
| 18 | Two domes on the right side | 2 |
| 21 | WOLVERINE insert, beside lamp 31 | 1 |
| 22 | Left and right of the entry of Magneto's lock | 2 |
| 25 | Between the pop bumpers | 1 |
| 27 | Spotlight aimed at Magneto, #161 | 1 |
| 28 | Back panel, left half | 3 |
| 29 | Back panel, right half | 3 |
| 31 | Inside the Magneto figure | 1 |

All but the spotlight have #89 bulbs. The table draws fewer: one glow for 22 and two for 29.

Outputs 19, 20, 23 and 30 drive nothing. The chart leaves their functions blank. Row 20 repeats the supply and bulb cells of the flasher rows, but the ROM has no device there, its coil test steps over the address, and the drawing has no 20.

## General illumination

Output 0 lights 38 bulbs at once and is on when the state is 1:

- two under each slingshot plastic, and a spotlight behind each slingshot
- three by the HELLFIRE targets, four by the BROTHERHOOD targets, two by the BEAST insert
- eleven under the plastics at the rear
- four #44 bulbs at the return lanes and outlanes
- six #44 bulbs behind the slot in the back panel
- two in the coin door

An owner's list has a fourth bulb by the HELLFIRE targets. All three location drawings show three sockets there, and a photograph shows a plain hole in the fourth place.

## Mechanisms

**Trough.** Four balls lie in line. The first rests on the up-kicker and is seen by opto 21, the others press microswitches 20, 19 and 18. Output 1 lifts the first ball into the shooter lane. Opto 22 is stacked above 21 and sees a ball that is on its way out or stuck.

**Shooter lane.** Switch 23 sees the waiting ball. The game has a plunger and an auto launcher, output 2.

**Magneto lock.** The lock holds up to four balls in line, over switches 53, 38, 39 and 40, with 53 at the open end and 40 at the far end. Two posts at the open end hold the balls. Output 6 raises the posts and output 7 releases their latch. The diverter, output 26, turns an orbit shot into the far end of the lock. The table raises the posts at once and lets them drop 500 ms after the latch. Keep the four switches true to the balls: the ROM uses them for retries and ball search.

**Magneto magnet.** Output 4 drives the magnet under the ball path in front of the lock. The ROM pulses it to hold a ball or to throw it. The Pro has no spinning disc.

**Wolverine.** A figure that wobbles when hit, with switch 36. The magnet in front of it, output 32, deflects the ball. The table turns off centring, so the magnet does not pin the ball.

**Scoop.** Switch 4 is closed while a ball rests in the scoop on the left. Output 3 ejects it with a coil on a plate under the board in front of the scoop.

**Up-kicker.** Switch 55 is closed while a ball rests in it. Output 5 throws the ball up onto the left ramp.

**Flippers.** Output 15 is the left flipper, 16 the lower right, 12 the upper right. The upper flipper has its own coil and its own button contact, 86, on the second stage of the right button. The table ignores output 12 and turns the upper flipper together with the lower one. Do not copy that.

**Bumpers and slingshots.** Bumpers pair switch and output as 30 and 9 (left), 31 and 10 (right), 32 and 11 (bottom). Slingshots pair 26 and 13 (left), 27 and 14 (right); each has two contacts on one address.

**Targets.** Seven fixed targets: 1 and 2 (HELLFIRE), 7 and 8 (BROTHERHOOD), 41 and 42 (beside the lock) and the Wolverine figure, 36. None of them drops.

**Shaker.** Output 8 drives an optional shaker motor. Output 24 is an optional coin meter.

## What the Pro does not have

The Limited Editions add a moving Iceman ramp, two pop-up Nightcrawler figures, a spinning disc under Magneto, general illumination in three colours and an auxiliary board. None of these is on a Pro. The same output number often has another load there: 27 is the Iceman motor, and 32 a flasher in the Magneto figure.

## Wiring

The Pro uses I/O Power Driver board 520-5249-00, the Limited Editions 520-5317-00. The coil chart repeats the connector of outputs 1-8 for outputs 9-16; the schematic of the Pro's board puts them on J9. The chart and the ROM's coil test name different wire colours for outputs 12, 14, 15, 16 and 32. The record follows the chart and keeps both readings in the notes.

## Placement

Coordinates run from 0 at the left to 1 at the right and from 0 at the rear to 1 at the apron. The board of the table is the frame. Its inserts, slots, posts, pivots and corners fit the service book's three location drawings to within .021. These are one drawing printed three times, so they do not confirm each other. The table's picture of a bare Pro board, the table's objects and photographs do: they put nearly every part within .025 of the drawing. SHOOT AGAIN (lamp 3) follows the board, (.423, .849): the drawings put it .02 farther to the front.

Four coils rest on one drawing alone: the auto launcher (output 2), the slingshot coils (13 and 14) and the diverter (26).

Four parts stand high above the board: the spotlight, the bulb over the scoop, and the Wolverine and Magneto figures. They are triangulated from photographs and recorded as seen from above. Three trough balls are projected along the trough from its exit.

The twelve bulbs of the back panel are why this record is still partial. They lie on the rear edge, and their places along it are observed. The drawing of the Limited Edition's panel shows them, and two photographed screws of the printed sheet put that drawing on the board. The row of six at the slot runs from .20 to .81, the hanging row from .24 to .78. Photographs of a lit Pro agree with the first, third and fourth bulb of the slot within .02 along the panel, but they do not settle the depth of any. No photograph shows the hanging ones. Two or three photographs of one lit Pro from clearly different heights, with the whole panel and the inserts in view, would settle the slot row; the hanging row needs the same from behind.

`reports/spatial/stern/x-men-pro-2012.json` lists every position with its checks.
"""


def runtime_evidence() -> dict[str, object]:
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["stern.x-men-limited-edition.2012"], "driver_ids": ["xmn_151h"],
		"extractor": {"id": "libpinmame-gameplay-harness", "version": 1}, "switches": [], "outputs": [], "mechanisms": [], "states": [], "recreation_notes": [],
		"runtime": {"game": "xmn_151h", "command_template": "python tools/run_pinmame_harness.py --library <libpinmame> --game xmn_151h --rom-path <vpinmame-roms> --work-dir <isolated-state> --initial-switch 18 --initial-switch 19 --initial-switch 20 --initial-switch 21 --pulse 65 --pulse 65 --pulse 65 --pulse 65 --pulse 16 --output <external-json>", "rom_archive_sha256": "cc8069743e6a0f45c3b310c0804230241739b5cf8c51f0481d96810f9edab5be", "raw_runs": [{"name": "boot-start", "sha256": "72730b25d7cec239eac1d8df6039f0c465e2c729070d49acebec8d22aa5cb61c", "self_test_pulses": 0}], "observations": {"display_layouts_seen": [{"type": 14, "width": 128, "height": 32, "depth": 4}], "lamp_addresses_seen": [17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80], "solenoid_addresses_seen": [27, 30, 33], "gi_addresses_seen": [0]}},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "path": "external:pinmame-game-code/xmn_151h/harness", "sha256": "72730b25d7cec239eac1d8df6039f0c465e2c729070d49acebec8d22aa5cb61c", "license": "NOASSERTION", "quality": "validated", "attribution": "Generated locally from PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	}


def write(path: Path, value: dict[str, object]) -> None:
	path = spatial_partial_path(path)
	value = fail_closed_spatial_partial(value)
	path.parent.mkdir(parents=True, exist_ok=True)
	write_json(path, value)


def main() -> None:
	# The two spatial curators own the canonical records, so a run of this module cannot bring back an unplaced one.
	if str(TOOLS) not in sys.path:
		sys.path.insert(0, str(TOOLS))
	import curate_xmen_le_spatial as le_spatial
	import curate_xmen_pro_spatial as pro_spatial

	pro_spatial.verify_external(pro_spatial.ROOT)
	le_spatial.verify_external(le_spatial.ROOT)
	le_spatial.generate(root=ROOT)
	pro_spatial.generate(ROOT)
	write(ROOT / "evidence/runtime/sam/x-men-limited-edition-boot-start.json", runtime_evidence())


if __name__ == "__main__":
	main()

"""Build the reviewed Star Trek Premium/Limited Edition definition and the parts it shares with the Pro."""

from __future__ import annotations

import json
import re
from pathlib import Path

from pinmame_game_defs.jsonio import write_json, write_text
from pinmame_game_defs.spatial import SPATIAL_RETROFIT_PENDING_MACHINE_IDS, fail_closed_spatial_knowledge, fail_closed_spatial_partial, spatial_partial_path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
DRIVERS = {driver["id"]: driver for driver in CATALOG["drivers"] if driver["id"].startswith("st_")}

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
VPX_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
PREMIUM_MANUAL = "manual.star-trek-premium-le"
VPX_SOURCE = "vpx.star-trek-le-1.10"
PREMIUM_LAMP_TEST = "runtime.star-trek-premium.lamp-test-sweep"
PREMIUM_SWITCH_TEST = "runtime.star-trek-premium.switch-test-sweep"
KICKBACK_RUNS = ("runtime.star-trek-premium.kickback-outlane-last", "runtime.star-trek-premium.kickback-outlane-first")

STAR_TREK_PREMIUM_EXCERPTS = [
	{"id": "excerpt.star-trek-premium.switch-table", "locator": "Star-Trek-LE-Manual.pdf PDF page 68, crop box 0.05,0.06,0.95,0.92; complete switch matrix, dedicated switches, and DIP positions.", "path": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/switch-table.md", "sha256": "e9e2c92b8f23f4bdca910d22608c9fb698411c0060db0d6788ed14cc8870a77d", "image": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/switch-table.webp", "image_sha256": "3303660129679699aa1147945bc0bcd4f7dfdb977ffb0b67dfae405cc0554b9c", "image_derivation": "Star-Trek-LE-Manual.pdf page 68, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 307, 1053px across 10.97in), rendered at 71 dpi, capped to 700px wide, grayscale, 701x518 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
	{"id": "excerpt.star-trek-premium.board-inventory", "locator": "Star-Trek-LE-Manual.pdf PDF page 114, crop box 0.05,0.06,0.95,0.92; CPU/I/O board and boot-ROM inventory table.", "path": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/board-inventory.md", "sha256": "50591eb9220b1f9c63ca2a08a92c3fc915656341e63f55a77fc220adfbb32614", "image": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/board-inventory.webp", "image_sha256": "6f5251990147784e53830c325d0da45fc6a3a9f2ce702d833a399cd01b42a760", "image_derivation": "Star-Trek-LE-Manual.pdf page 114, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 515, 815px across 8.49in), rendered at 92 dpi, capped to 700px wide, grayscale, 701x865 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
	{"id": "excerpt.star-trek-premium.opto-boards", "locator": "Star-Trek-LE-Manual.pdf PDF page 153, crop box 0.05,0.06,0.95,0.92; Pro/LE opto amplifier boards 1 and 2.", "path": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/opto-boards.md", "sha256": "0784cfcba615529345c4d19ce1e6bd055c27dab98c47d2ab4bc4a7ab8f8434e7", "image": "evidence/excerpts/stern.star-trek-premium-limited-edition.2013/opto-boards.webp", "image_sha256": "b88a56ab7665c037418fc071b6e1f33607eda5fb20e1e034a6461b86a7b84eb4", "image_derivation": "Star-Trek-LE-Manual.pdf page 153, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 699, 815px across 8.49in), rendered at 92 dpi, capped to 700px wide, grayscale, 701x865 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
]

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

SWITCHES = {
	1: ("BEAM lane", "microswitch", True), 2: ("ME lane", "microswitch", True),
	4: ("UP lane", "microswitch", True), 7: ("Right 3-bank top", "microswitch", True),
	8: ("Right 3-bank center", "microswitch", True), 9: ("Right 3-bank bottom", "microswitch", True),
	10: ("Left eject", "microswitch", False), 11: ("Center drop target", "microswitch", False),
	12: ("Spinner", "other", True), 13: ("Warp ramp entrance", "opto", True),
	14: ("Left ramp entrance", "opto", True), 15: ("Tournament start", "button", False),
	16: ("Start", "button", False), 18: ("Trough #4 left", "microswitch", False),
	19: ("Trough #3", "microswitch", False), 20: ("Trough #2", "microswitch", False),
	21: ("Trough #1", "microswitch", False), 22: ("Trough jam", "opto", False),
	23: ("Shooter lane", "microswitch", False), 24: ("(T)REK lane", "microswitch", True),
	25: ("T(R)EK lane", "microswitch", True), 26: ("Left slingshot", "leaf", True),
	27: ("Right slingshot", "leaf", True), 28: ("TR(E)K lane", "microswitch", True),
	29: ("TRE(K) lane", "microswitch", True), 30: ("Left pop bumper", "leaf", True),
	31: ("Right pop bumper", "leaf", True), 32: ("Bottom pop bumper", "leaf", True),
	33: ("Center lock bottom", "opto", False), 34: ("Center lock top", "opto", False),
	35: ("Left ramp exit", "opto", True), 36: ("Warp ramp exit", "opto", True),
	37: ("Right ramp entrance", "opto", True), 38: ("Right ramp exit", "opto", True),
	39: ("Center 3-bank top", "microswitch", True), 40: ("Center 3-bank center", "microswitch", True),
	41: ("Center 3-bank bottom", "microswitch", True), 42: ("Left 2-bank top", "microswitch", True),
	43: ("Left 2-bank bottom", "microswitch", True), 44: ("Upper flipper lane", "leaf", False),
	45: ("Red target 1", "microswitch", True), 46: ("Red target 2", "microswitch", True),
	47: ("Red target 3", "microswitch", True), 48: ("Red target 4", "microswitch", True),
	49: ("Red target 5", "microswitch", True), 50: ("Red target 6", "microswitch", True),
	51: ("Right orbit", "leaf", True), 52: ("Left orbit", "leaf", True),
	53: ("Vengeance crash opto", "opto", False),
}
# These devices keep the identifiers that both editions were published with; their labels were corrected later.
SWITCH_IDS = {
	1: "switch.beam-me-up-target-1", 2: "switch.beam-me-up-target-2", 4: "switch.beam-me-up-target-4",
	24: "switch.t-rek-target", 25: "switch.t-r-ek-target", 28: "switch.tr-e-k-target", 29: "switch.tre-k-target",
}
# Switch 44 was first published under an identifier that named another place; it stays reachable as an alias.
FORMER_SWITCH_IDS = {44: "switch.right-drain"}


def matrix_switch(number: int, manual: str, validated: bool, switches: dict[int, tuple[str, str, bool]] = SWITCHES, vpx_source: str = VPX_SOURCE) -> dict[str, object]:
	spec = switches.get(number)
	used = spec is not None
	label = spec[0] if spec else f"Unused matrix switch {number}"
	row, column = divmod(number - 1, 16)
	sources = (manual, vpx_source) if validated and used else (manual,)
	device_id = SWITCH_IDS.get(number, f"switch.{slug(label)}") if used else f"switch.{slug(label)}"
	return {
		"id": device_id, "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases("pinmame.switch", number, str(number)) + ([{"namespace": "legacy.device-id", "value": FORMER_SWITCH_IDS[number]}] if used and number in FORMER_SWITCH_IDS else []),
		"normally_closed": False, "pulse": bool(spec[2]) if spec else False,
		"availability": "used" if used else "unused",
		"physical": {"switch_type": spec[1] if spec else "unknown"},
		"wiring": {"board": "CPU/Sound board", "drive_wire": MATRIX_DRIVE[row][0], "drive_connection": MATRIX_DRIVE[row][1], "return_wire": MATRIX_RETURN[column][0], "return_connection": MATRIX_RETURN[column][1]},
		"provenance": provenance("validated" if validated else "observed", *sources),
	}


def dedicated_switch(device: int, manual_number: int, label: str, availability: str, switch_type: str, manual: str, validated: bool, normally_closed: bool = False, vpx_source: str = VPX_SOURCE) -> dict[str, object]:
	sources = (manual, vpx_source, CORE_SOURCE) if validated and availability != "unused" else (manual, CORE_SOURCE)
	return {
		"id": f"switch.{slug(label)}", "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": device},
		"aliases": aliases("pinmame.switch", device, f"D-{manual_number}"),
		"normally_closed": normally_closed, "pulse": False, "availability": availability,
		"physical": {"switch_type": switch_type},
		"provenance": provenance("validated" if validated else "observed", *sources),
	}


def inputs(manual: str, validated: bool, switches: dict[int, tuple[str, str, bool]] = SWITCHES, vpx_source: str = VPX_SOURCE) -> list[dict[str, object]]:
	items = [matrix_switch(number, manual, validated, switches, vpx_source) for number in range(1, 65)]
	dedicated = [
		(65, 1, "Left coin chute", "used", "button", False), (66, 2, "Center coin chute", "used", "button", False),
		(67, 3, "Right coin chute", "used", "button", False), (68, 4, "Fourth coin chute", "optional", "button", False),
		(69, 5, "Unused dedicated switch D5", "unused", "unknown", False), (70, 6, "Unused dedicated switch D6", "unused", "unknown", False),
		(71, 7, "Fire button", "used", "button", False), (72, 8, "Unused dedicated switch D8", "unused", "unknown", False),
		(84, 9, "Left flipper button", "used", "button", False), (83, 10, "Left flipper end-of-stroke", "used", "leaf", True),
		(82, 11, "Right flipper button", "used", "button", False), (81, 12, "Right flipper end-of-stroke", "used", "leaf", True),
		(88, 13, "Unused dedicated switch D13", "unused", "unknown", False), (87, 14, "Unused dedicated switch D14", "unused", "unknown", False),
		(86, 15, "Upper-right flipper button", "used", "button", False), (85, 16, "Unused dedicated switch D16", "unused", "unknown", False),
		(-7, 17, "Pendulum tilt", "used", "tilt", False), (-6, 18, "Slam tilt", "used", "tilt", True),
		(-5, 19, "Ticket notch", "optional", "microswitch", False), (-4, 20, "Unused dedicated switch D20", "unused", "unknown", False),
		(-3, 21, "Coin-door Back button", "used", "button", False), (-2, 22, "Coin-door Minus button", "used", "button", False),
		(-1, 23, "Coin-door Plus button", "used", "button", False), (0, 24, "Coin-door Select button", "used", "button", False),
	]
	for device, manual_number, label, availability, switch_type, normally_closed in dedicated:
		items.append(dedicated_switch(device, manual_number, label, availability, switch_type, manual, validated, normally_closed, vpx_source))
	for number in range(1, 9):
		items.append({"id": f"switch.dip-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"), "availability": "used", "physical": {"switch_type": "dip", "location": "CPU/Sound board"}, "provenance": provenance("validated" if validated else "observed", manual, CORE_SOURCE)})
	return items


MAIN_COILS = {
	1: ("Trough up-kicker", "coil", "used"), 2: ("Auto launch", "coil", "used"), 3: ("Center lock magnet", "magnet", "used"),
	4: ("Center drop target up", "coil", "used"), 5: ("Center drop target down", "coil", "used"), 6: ("Left eject", "coil", "used"),
	7: ("Vengeance super-speed kickback", "coil", "used"), 8: ("Shaker motor", "motor", "optional"),
	9: ("Left pop bumper", "coil", "used"), 10: ("Right pop bumper", "coil", "used"), 11: ("Bottom pop bumper", "coil", "used"),
	12: ("Upper-right flipper", "coil", "used"), 13: ("Left slingshot", "coil", "used"), 14: ("Right slingshot", "coil", "used"),
	15: ("Left flipper", "coil", "used"), 16: ("Right flipper", "coil", "used"),
	17: ("Asteroid left flasher", "flasher", "used"), 18: ("Asteroid right flasher", "flasher", "used"),
	19: ("Left ramp top flasher", "flasher", "used"), 20: ("Right ramp top flasher", "flasher", "used"),
	21: ("Kickback flasher", "flasher", "used"), 22: ("Laser projector motor", "motor", "used"),
	23: ("Left ramp flasher", "flasher", "used"), 24: ("Coin meter", "coil", "optional"),
	25: ("Pop bumper flasher", "flasher", "used"), 26: ("Warp ramp entrance flasher", "flasher", "used"),
	27: ("Center three-bank flasher", "flasher", "used"), 28: ("Right ramp flasher", "flasher", "used"),
	29: ("Left loop flasher", "flasher", "used"), 30: ("Upper-right flipper flasher", "flasher", "used"),
	31: ("Vengeance ship flasher", "flasher", "used"), 32: ("Bottom spot left flasher", "flasher", "used"),
}

AUX_COILS = {
	51: ("Left orbit control gate", "coil", "used", "Q51"), 52: ("Right orbit control gate", "coil", "used", "Q52"),
	53: ("Vengeance ship actuator", "motor", "used", "Q53"), 54: ("Bottom drain kickback", "coil", "used", "Q54"),
	55: ("Rotating VUK", "coil", "used", "Q55"), 56: ("Vengeance ship latch", "coil", "used", "Q56"),
	57: ("Unused auxiliary output 57", "coil", "unused", "compatibility-gap"), 58: ("Unused auxiliary output 58", "coil", "unused", "compatibility-gap"),
	59: ("Bottom spot right flasher", "flasher", "used", "Q41"), 60: ("Backbox flasher 1", "flasher", "used", "Q42"),
	61: ("Backbox flasher 2", "flasher", "used", "Q43"), 62: ("Backbox flasher 3", "flasher", "used", "Q44"),
	63: ("Backbox flasher 4", "flasher", "used", "Q45"), 64: ("Backbox flasher 5", "flasher", "used", "Q46"),
	65: ("Unused auxiliary output 65", "coil", "unused", "compatibility-gap"), 66: ("Unused auxiliary output 66", "coil", "unused", "compatibility-gap"),
}

MAIN_CONTROL = ["BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY", "BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLU", "ORG-GRY", "ORG-VIO", "VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-YEL", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY", "BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY"]
AUX_CONTROL = {51: "YEL-BRN", 52: "YEL-GRY", 53: "YEL-ORG", 54: "YEL-BLK", 55: "YEL-GRN", 56: "YEL-BLU", 59: "ORG-BRN", 60: "ORG-RED", 61: "ORG-BLK", 62: "ORG-YEL", 63: "ORG-GRN", 64: "ORG-BLU"}


def output(address: int, label: str, kind: str, availability: str, status: str, sources: tuple[str, ...], group: str = "pinmame.output.solenoid", manual_address: str | None = None, physical: dict[str, object] | None = None, wiring: dict[str, object] | None = None, output_id: str | None = None) -> dict[str, object]:
	result = {"id": output_id or f"device.{slug(label)}", "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases("pinmame.lamp" if group.endswith("lamp") else "pinmame.solenoid", address, manual_address), "availability": availability, "provenance": provenance(status, *sources)}
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


def coils(manual: str, validated: bool, include_auxiliary: bool = True, vpx_source: str = VPX_SOURCE) -> list[dict[str, object]]:
	status = "validated" if validated else "candidate"
	items = []
	for address in range(1, 33):
		label, kind, availability = MAIN_COILS[address]
		power = "VIO-YEL" if address == 3 else ("YEL-VIO" if address <= 16 and address != 8 else "ORG")
		voltage = 50 if address <= 16 and address != 8 else (16 if address == 8 else 20)
		wiring = {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "power_wire": power, "control_wire": MAIN_CONTROL[address - 1], "nominal_voltage_v": voltage, "voltage_type": "dc"}
		sources = (manual, vpx_source) if validated and availability == "used" else (manual,)
		items.append(output(address, label, kind, availability, status, sources, manual_address=str(address), wiring=wiring))
	items.append(output(33, "PinMAME SAM game-on state", "virtual", "used", status, (CORE_SOURCE,), physical={"notes": "SAM_FASTFLIPSOL synthetic state used for low-latency flipper gating; not a physical I/O Power Driver transistor."}, output_id="virtual.game-on"))
	if not include_auxiliary:
		return items
	for address in range(51, 67):
		label, kind, availability, transistor = AUX_COILS[address]
		wiring = {"board": "12-transistor auxiliary driver board", "driver_transistor": transistor}
		if address in AUX_CONTROL:
			wiring.update({"power_wire": "YEL-VIO" if address <= 56 else "ORG", "control_wire": AUX_CONTROL[address], "nominal_voltage_v": 50 if address <= 56 else 20, "voltage_type": "dc"})
		sources = (manual, vpx_source, CORE_SOURCE) if validated and availability != "unused" else (manual, CORE_SOURCE)
		manual_address = f"Q{address}" if address <= 56 else (f"Q{address - 18}" if address <= 64 else None)
		items.append(output(address, label, kind, availability, status, sources, manual_address=manual_address, wiring=wiring))
	return items


PHYSICAL_LAMPS = {
	1: "Left ramp emblem", 2: "Red target 2", 3: "Left ramp Enterprise arrow", 4: "Red target 3", 5: "Center lane emblem",
	6: "Center lane Enterprise arrow", 7: "Red target 4", 8: "Black hole arrow", 9: "Right orbit emblem", 10: "Right orbit Enterprise arrow",
	11: "Red target 6", 12: "Right ramp emblem", 13: "Right ramp Enterprise arrow", 14: "Red target 5", 15: "Special",
	16: "Away team", 17: "Left eject lock", 18: "Mission start", 19: "Left 2-bank top", 20: "Left orbit emblem",
	21: "Red target 1", 22: "Left orbit Enterprise arrow", 23: "Left 2-bank bottom", 24: "Left eject emblem", 25: "Left eject Enterprise arrow",
	26: "Kickback", 27: "(T)REK", 28: "T(R)EK", 29: "Center 3-bank bottom", 30: "Center 3-bank center",
	31: "Center 3-bank top", 32: "Center lane lock", 33: "Extra ball", 34: "Shoot again", 35: "Captain's Chair",
	36: "Save the Enterprise", 37: "Nero", 38: "Destroy the Drill", 39: "Space Jump", 40: "Prime Directive",
	41: "Klingon Battle", 42: "Status 1 bottom", 43: "Status 2", 44: "Status 3", 45: "Status 4", 46: "Status 5",
	47: "Status 6", 48: "Status 7", 49: "Status 8 top", 50: "Warp ramp red", 51: "Enterprise",
	52: "Warp ramp emblem", 53: "(BEAM) ME UP", 54: "BEAM (ME) UP", 55: "BEAM ME (UP)", 56: "Vengeance saucer",
	57: "Vengeance nacelles", 58: "Right 3-bank top", 59: "Right 3-bank center", 60: "Right 3-bank bottom", 61: "TR(E)K",
	62: "TRE(K)", 63: "Left apron", 64: "Right apron", 65: "Start button", 66: "Fire button red",
	67: "Fire button green", 68: "Fire button blue", 69: "Tournament start button",
	70: "Warp chaser 1", 71: "Warp chaser 2", 72: "Warp chaser 3", 73: "Warp chaser 4", 74: "Warp chaser 5",
	75: "Warp chaser 6", 76: "Warp chaser 7", 77: "Warp chaser 8", 78: "Cabinet Enterprise",
	**{number: f"Cabinet phaser {number - 78}" for number in range(79, 101)},
}

RGB_PUBLIC = {
	1: (84, 85, 86), 2: (81, 87, 88), 3: (83, 82, 89), 4: (92, 91, 90), 5: (93, 94, 95), 6: (96, 97, 98),
	7: (99, 100, 101), 8: (102, 103, 104), 9: (113, 114, 115), 10: (116, 117, 118), 11: (119, 120, 121),
	12: (122, 123, 124), 13: (125, 126, 127), 14: (128, 129, 130), 15: (131, 133, 132), 16: (134, 136, 135),
	17: (146, 147, 148), 18: (149, 150, 151), 19: (152, 153, 154), 20: (155, 156, 157), 21: (158, 159, 160),
	22: (161, 162, 163), 23: (164, 165, 166), 24: (167, 168, 169), 25: (170, 171, 172), 26: (179, 177, 178),
	27: (182, 180, 181), 28: (185, 183, 184), 29: (186, 187, 188), 30: (189, 190, 191), 31: (192, 193, 194),
	32: (195, 197, 196), 33: (198, 200, 199), 34: (214, 215, 216), 35: (211, 217, 218), 36: (213, 212, 219),
	37: (222, 221, 220), 38: (223, 224, 225), 39: (226, 227, 228), 40: (229, 230, 231), 41: (232, 233, 234),
	42: (235, 236, 237), 43: (238, 239, 240), 44: (241, 242, 243), 45: (244, 245, 246), 46: (247, 248, 249),
	47: (250, 251, 252), 48: (253, 254, 255), 49: (256, 257, 258), 52: (278, 279, 280), 53: (281, 283, 282),
	54: (284, 286, 285), 55: (287, 289, 288), 58: (308, 309, 310), 59: (311, 312, 313), 60: (314, 315, 316),
	61: (317, 319, 318), 62: (320, 322, 321), 63: (300, 302, 301), 64: (303, 305, 304),
}
SINGLE_PUBLIC = {50: 276, 51: 277, 56: 290, 57: 291, 65: 80, 66: 78, 67: 77, 68: 76, 69: 79, 70: 295, 71: 292, 72: 293, 73: 294, 74: 299, 75: 296, 76: 297, 77: 298, 78: 50, **{number: number - 28 for number in range(79, 101)}}


def lamps(manual: str, validated: bool) -> list[dict[str, object]]:
	status = "validated" if validated else "candidate"
	by_public: dict[int, tuple[str, int, str]] = {}
	for physical_number, channels in RGB_PUBLIC.items():
		for color, address in zip(("red", "green", "blue"), channels):
			by_public[address] = (f"{PHYSICAL_LAMPS[physical_number]} {color}", physical_number, color)
	for physical_number, address in SINGLE_PUBLIC.items():
		by_public[address] = (PHYSICAL_LAMPS[physical_number], physical_number, "single-color")
	items = []
	for address in list(range(1, 145)) + list(range(146, 210)) + list(range(211, 275)) + list(range(276, 340)):
		entry = by_public.get(address)
		if entry:
			label, physical_number, color = entry
			physical = {"location": "Playfield, apron, cabinet, or backbox as shown on the lamp-location and cabinet-wiring diagrams", "notes": f"Physical diagnostic lamp {physical_number}; {color} channel"}
			sources = (manual, VPX_SOURCE, CORE_SOURCE) if validated else (manual, CORE_SOURCE)
			items.append(output(address, label, "lamp", "used", status, sources, "pinmame.output.lamp", str(physical_number), physical, output_id=f"lamp.physical-{physical_number}-{slug(color)}"))
		else:
			board = 0 if address <= 80 else 5 + ((address - 81) // 65)
			label = f"Unused lamp channel {address}" if board == 0 else f"Unused node-board {board} channel {address}"
			items.append(output(address, label, "lamp", "unused", status, (manual, CORE_SOURCE), "pinmame.output.lamp", output_id=f"lamp.unused-{address}"))
	items.append(output(0, "General illumination", "gi", "used", status, (manual, VPX_SOURCE) if validated else (manual,), "pinmame.output.gi", "GI-0", output_id="gi.general-illumination"))
	return items


def mechanism(mechanism_id: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, manual: str, validated: bool, positions: list[dict[str, object]] | None = None, vpx_source: str = VPX_SOURCE, extra_sources: tuple[str, ...] = ()) -> dict[str, object]:
	source_refs = (manual, vpx_source, *extra_sources) if validated else (manual, CORE_SOURCE)
	result = {"id": mechanism_id, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance("validated" if validated else "observed", *source_refs)}
	if positions:
		result["positions"] = positions
	return result


def premium_mechanisms() -> list[dict[str, object]]:
	m = PREMIUM_MANUAL
	return [
		mechanism("mechanism.trough", "Four-ball trough", "kicker", ["device.trough-up-kicker"], ["switch.trough-4-left", "switch.trough-3", "switch.trough-2", "switch.trough-1", "switch.trough-jam"], "The physical trough uses position switches 18-21 and downstream jam opto 22. The official manual and exact Neo table agree that four balls occupy 18-21 and output 1 ejects from switch 21; Neo pulses switch 22 on ejection. The older v1.10 table's 19-22 ball chain and switch-18 drain are a documented virtual-table layout exception, not physical construction evidence.", m, True),
		mechanism("mechanism.auto-launcher", "Auto launcher", "kicker", ["device.auto-launch"], ["switch.shooter-lane"], "Output 2 launches a ball resting at shooter-lane switch 23. The working table uses power 52 with random variation 3.", m, True),
		mechanism("mechanism.left-eject", "Left eject and rotating VUK", "kicker", ["device.left-eject", "device.rotating-vuk"], ["switch.left-eject"], "Switch 10 stays active with a captured ball. Output 55 rotates the two-way VUK/deflector; output 6 then ejects along the selected path. The working table's standard path uses direction 85 degrees, force 38, and Z 100.", m, True, [{"id": "position.normal", "label": "Normal route", "sensors": []}, {"id": "position.rotated", "label": "Rotated route", "sensors": []}]),
		mechanism("mechanism.center-drop-target", "Center memory drop target", "drop_target_bank", ["device.center-drop-target-up", "device.center-drop-target-down"], ["switch.center-drop-target"], "Output 4 raises and output 5 lowers the single memory target. Switch 11 is active while down; a ball held behind it is released when the target rises.", m, True, [{"id": "position.up", "label": "Up", "sensors": []}, {"id": "position.down", "label": "Down", "sensors": ["switch.center-drop-target"]}]),
		mechanism("mechanism.center-lock", "Center magnet lock", "toy", ["device.center-lock-magnet"], ["switch.center-lock-bottom", "switch.center-lock-top"], "Output 3 is a PWM-capable magnet behind the memory target. The working table uses a centered capture field of radius 135 and permits multiple-ball capture; switches 33 and 34 track balls in the center lock lane.", m, True),
		mechanism("mechanism.vengeance", "Animated Vengeance battleship", "motorized", ["device.vengeance-ship-actuator", "device.vengeance-ship-latch", "device.vengeance-super-speed-kickback"], ["switch.vengeance-crash-opto"], "PWM output 53 drives the ship down and into a shake/crash phase; output 56 releases or restores its latch, and switch 53 reports the crashed/latched state. Output 7 fires the captured ball back at super speed. The working animation advances at 100 Hz through down steps 2-50, shake steps 101-154, and return steps 201-250.", m, True, [{"id": "position.raised", "label": "Raised", "sensors": []}, {"id": "position.crashed", "label": "Crashed and latched", "sensors": ["switch.vengeance-crash-opto"]}]),
		mechanism("mechanism.orbit-gates", "Left and right orbit control gates", "gate", ["device.left-orbit-control-gate", "device.right-orbit-control-gate"], ["switch.left-orbit", "switch.right-orbit"], "Outputs 51 and 52 independently control the left and right orbit gates; switches 52 and 51 respectively report ball travel through the adjacent orbits.", m, True),
		mechanism("mechanism.kickback", "Bottom drain kickback", "kicker", ["device.bottom-drain-kickback"], ["switch.t-rek-target"], "The kicker stands at the end of the left outlane. In a game the ROM fires output 54 when the outlane's (T)REK switch 24 closes while the kickback lamp (manual 26) is lit. The lamp then flashes, and a second closure while it still flashed fired the kicker again. After it had gone dark a closure fired nothing. The upper flipper lane, both return lanes and the right outlane never fire it, in either of two switch orders. Do not confuse it with output 7, which is the Vengeance super-speed kickback.", m, True, extra_sources=KICKBACK_RUNS),
		mechanism("mechanism.flippers", "Three flippers", "other", ["device.left-flipper", "device.right-flipper", "device.upper-right-flipper"], ["switch.left-flipper-button", "switch.left-flipper-end-of-stroke", "switch.right-flipper-button", "switch.right-flipper-end-of-stroke", "switch.upper-right-flipper-button"], "Lower outputs 15/16 use buttons 84/82 and normally-closed EOS inputs 83/81. Upper-right output 12 uses dedicated button 86.", m, True),
		mechanism("mechanism.pop-bumpers", "Three pop bumpers", "kicker", ["device.left-pop-bumper", "device.right-pop-bumper", "device.bottom-pop-bumper"], ["switch.left-pop-bumper", "switch.right-pop-bumper", "switch.bottom-pop-bumper"], "Switches 30, 31, and 32 pulse outputs 9, 10, and 11 respectively.", m, True),
		mechanism("mechanism.slingshots", "Left and right slingshots", "kicker", ["device.left-slingshot", "device.right-slingshot"], ["switch.left-slingshot", "switch.right-slingshot"], "Switches 26/27 pulse outputs 13/14.", m, True),
		mechanism("mechanism.laser", "Laser projector", "motorized", ["device.laser-projector-motor"], [], "Output 22 runs the playfield laser-projector motor. It has no controller-facing position switch in the manual or working table.", m, True),
		mechanism("mechanism.spinner", "Spinner", "other", [], ["switch.spinner"], "Each rotation pulses switch 12.", m, True),
	]


def driver_records(premium: bool) -> list[dict[str, object]]:
	selected = []
	for driver_id, source in DRIVERS.items():
		is_premium = bool(re.fullmatch(r"st_\d+h(?:c)?", driver_id))
		if is_premium != premium:
			continue
		record = {key: source[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if source.get("clone_of"):
			record["clone_of"] = source["clone_of"]
		record["physical_compatibility"] = "identical"
		record["variant_notes"] = "Colored-ROM modification only; physical I/O and mechanisms are unchanged." if driver_id.endswith("c") else "Firmware revision within this physical edition; playfield I/O and mechanisms are unchanged."
		selected.append(record)
	return sorted(selected, key=lambda record: record["id"])


def sources(manual: str) -> list[dict[str, object]]:
	return [
		{"id": manual, "kind": "manual", "uri": "https://sternpinball.com/support/game-code/", "sha256": "ca2007093bb4c1425d728a46e548d3af5a3d8fdd844c41dab48cd4ddbacb985d", "locator": "Star-Trek-LE-Manual.pdf, PDF pages 68-77, 114-119, and 153-155", "license": "NOASSERTION", "attribution": "Stern Pinball", "source_id": "stern", "original_filename": "Star-Trek-LE-Manual.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-02T00:00:00Z", "excerpts": STAR_TREK_PREMIUM_EXCERPTS},
		{"id": VPX_SOURCE, "kind": "vpx_script", "uri": "https://github.com/sverrewl/vpxtable_scripts/blob/0c036bb61b4b4e8c778c37559f6795df8cd1521e/special_audiopan_and_audiofade_patched/Star%20Trek%20LE%20%28Stern%202013%29%20v1.10.vbs", "revision": VPX_REVISION, "sha256": "3337481b28144a67f1df3c3650355be91699104930d8b3cc8503e14225a9d4ff", "locator": "Star Trek LE (Stern 2013) v1.10.vbs lines 438-470, 673-1080, 1490-1590, and 1900-2120", "license": "NOASSERTION", "attribution": "Table authors credited in the script and vpxtable_scripts contributors"},
		{"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sam.c Star Trek INITGAME, four-node-board topology, custom-solenoid routing, and fast-flip configuration", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
	]


def build_premium() -> dict[str, object]:
	return {
		"format": "pinmame-machine-definition", "schema_version": 1,
		"machine": {"id": "stern.star-trek-premium-limited-edition.2013", "name": "Star Trek Premium / Limited Edition", "manufacturer": "Stern", "year": 2013, "ipdb_id": 6046, "opdb_id": "Gryw4-MNEKn"},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(True), "inputs": inputs(PREMIUM_MANUAL, True), "outputs": coils(PREMIUM_MANUAL, True) + lamps(PREMIUM_MANUAL, True),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": {"status": "validated", "source_refs": [CORE_SOURCE, PREMIUM_MANUAL]}}, "provenance": provenance("validated", CORE_SOURCE, VPX_SOURCE)}],
		"mechanisms": premium_mechanisms(), "relationships": [], "sources": sources(PREMIUM_MANUAL),
		"knowledge": {"path": "knowledge/stern/star-trek-premium-limited-edition-2013.md", "status": "complete"}, "conflicts": [],
	}


PREMIUM_KNOWLEDGE = """# Star Trek Premium / Limited Edition (Stern, 2013)

Coverage: **author-ready - physical inventory, PinMAME bindings, custom mechanisms, and recreation behavior validated**

## Identity and evidence precedence

This definition covers `st_*h` and `st_*hc` drivers. Those revisions share the Premium/LE playfield; `c` only changes ROM display colorization. Non-`h` drivers are the different Pro machine and have their own definition. The known-working `Star Trek LE (Stern 2013) v1.10.vbs` is ground truth for controller bindings, callbacks, mechanism causality, and active behavior. For the trough alone, the exact Neo table governs initialization and ejection sensing because its switches 18-21 and downstream switch-22 pulse agree with the official manual; v1.10's switch-18 drain and 19-22 ball chain remain a documented virtual-table exception. The official Stern manual governs physical inventory, wiring, diagnostic numbering, and assemblies. Pinned PinMAME source governs the SAM transport, display, custom-solenoid serialization, node-board topology, and driver identity.

## Controller topology

The four node boards expose public lamp ranges 81-144, 146-209, 211-274, and 276-339. Public addresses 145, 210, and 275 are deliberate compatibility gaps, not lamps. The JSON enumerates every addressable lamp channel and marks unused channels explicitly. Main solenoids are 1-32. The auxiliary board exposes Q51-Q56 as public 51-56 and physical Q41-Q46 as public 59-64; 57-58 and 65-66 are explicit unused holes.

## Switches and initial ball state

All matrix positions 1-64, dedicated D1-D24, and DIP inputs are enumerated. The physical four-ball trough has left-to-right sensors 18-21 plus downstream jam opto 22. The official manual and exact Neo table agree that the four balls occupy 18-21 and output 1 ejects from switch 21; Neo pulses switch 22 on ejection. The older v1.10 table instead uses switch 18 as its drain and creates balls on 19-22. That virtual-table layout is preserved as a portability warning but rejected for physical construction and initial switch state. Shooter lane is 23. Fire is public 71/D7; the upper-right flipper button is public 86/D15. Lower buttons are 84 left and 82 right, with normally-closed EOS contacts 83 left and 81 right.

## Lamps

Manual physical lamp numbers are diagnostic identities, while the JSON binding is the PinMAME `ChangedLamps` callback address observed in the working script. Physical lamps 1-49 are RGB node-board devices; their public channels are not their printed numbers. For example physical lamp 1 maps red/green/blue to public 84/85/86. Physical 50 and 51 map to 276/277. The RGB warp emblem 52 maps to 278/279/280. Start, tournament, and fire-button channels occupy public 76-80. Warp chasers map to 292-299 in script order. Cabinet Enterprise is public 50: the single lamp test lights that address at position 78, and public 75 at none of its 100 positions. Cabinet phaser diagnostics 79-100 map to public 51-72. Always bind to public addresses and retain the printed number only as `manual.address`. The manual's lamp list marks the warp chasers (70-77) and the cabinet side lamps (78-100) `(LE)`, so leave them out of a Premium.

## Center memory target and magnet lock

The single center target uses switch 11, output 4 up, and output 5 down. The script activates switch 11 while down and releases a captured ball when raising it. The lock magnet is PWM output 3; the proven table uses a radius-135 centered field and allows multiple-ball capture. Lower and upper lock optos are 33 and 34.

## Left eject and rotating VUK

Switch 10 remains active while the left eject holds a ball. Output 55 rotates its two-way VUK/deflector and output 6 ejects along the selected path; no position switch exists. The known normal path uses 85 degrees, force 38, and Z 100. Build the rotating routing geometry even though both operations share the same scoop opening.

## Vengeance battleship

The ship is a latched animated mechanism, not a decorative flasher. PWM output 53 drives its dive and shake, output 56 controls the latch/return, and switch 53 represents the crashed/latched state. Output 7 then returns the ball at super speed. The working 100 Hz animation uses down steps 2-50, shake steps 101-154, and return steps 201-250; use these as a proven timing and motion baseline, then align geometry to the physical ship.

## Gates, kickback, laser, and standard devices

Outputs 51/52 control the left/right orbit gates. Output 54 is the kickback at the end of the left outlane. The ROM fires it when the outlane's (T)REK switch 24 closes while the kickback lamp is lit or still flashing; output 7 is instead the Vengeance kicker. Switch 44 has nothing to do with it: the manual's matrix calls it `BEHIND UPPER FLIPPER` and the ROM `UPPER FLIPPER LANE`, although the location drawing labels it `RT-DRAIN`. Output 22 drives the laser projector without a position sensor. The machine has three flippers, three pops, two slings, a spinner at switch 12, three ramps, four balls, a six-target red bank, a center three-bank, a left two-bank, and the four TREK lane rollovers. BEAM, ME and UP are lane rollovers too. Output 8 is the optional shaker and output 24 the optional coin meter.

## Recreation checklist

- Construct all physical inputs and outputs, including explicit unused controller addresses, four node boards, auxiliary board, GI group, and native 128x32 DMD.
- Initialize four physical trough balls on switches 18-21 and keep downstream jam opto 22 clear until ejection; do not reproduce the older v1.10 table's switch-18 drain and 19-22 ball-chain simplification.
- Preserve PWM for the center magnet and Vengeance actuator; do not reduce either to a simple pulse.
- Model the memory target, multi-ball magnet hold, rotating VUK route, Vengeance latch/crash/return sequence, orbit gates, left-outlane kickback, laser motor, upper flipper, and all sensed ball paths.
- Use public JSON callback bindings for node LEDs and auxiliary outputs; use manual numbers only in service/diagnostic UI.
- Treat VPX force, angle, animation, and capture values as proven authoring baselines and refine only the physical geometry without changing controller causality.

## Sources

- `manual.star-trek-premium-le`: official Stern `Star-Trek-LE-Manual.pdf`, SHA-256 `ca2007093bb4c1425d728a46e548d3af5a3d8fdd844c41dab48cd4ddbacb985d`; I/O and wiring tables on PDF pages 68-77, 114-119, and 153-155.
- `vpx.star-trek-le-1.10`: known-working script at vpxtable_scripts revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `3337481b28144a67f1df3c3650355be91699104930d8b3cc8503e14225a9d4ff`.
- `pinmame.core.4ec52ff0ac13`: pinned SAM implementation, four node boards, custom outputs, display, and driver configuration.
- `runtime.star-trek-premium.*`: st_161h harness runs of the single lamp test (all 100 positions), the switch test, and two games that pulse the lane switches in different orders to find the one that fires the kickback.
"""


def write(path: Path, value: dict[str, object]) -> None:
	path = spatial_partial_path(path)
	value = fail_closed_spatial_partial(value)
	path.parent.mkdir(parents=True, exist_ok=True)
	write_json(path, value)


def main() -> None:
	old = ROOT / "machines/partial/stern/star-trek-enterprise-limited-edition-2013.json"
	if old.exists():
		old.unlink()
	old_knowledge = ROOT / "knowledge/stubs/st_162h.md"
	if old_knowledge.exists():
		old_knowledge.unlink()
	premium_machine_id = "stern.star-trek-premium-limited-edition.2013"
	if premium_machine_id in SPATIAL_RETROFIT_PENDING_MACHINE_IDS:
		write(ROOT / "machines/partial/stern/star-trek-premium-limited-edition-2013.json", build_premium())
		write_text(ROOT / "knowledge/stern/star-trek-premium-limited-edition-2013.md", fail_closed_spatial_knowledge(premium_machine_id, PREMIUM_KNOWLEDGE))


if __name__ == "__main__":
	main()

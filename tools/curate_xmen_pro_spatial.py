"""Complete the X-Men Pro from its own service book, ROM tables, table geometry and photographs.

``curate_xmen.build_pro`` supplies the inventory. This module corrects it from the Pro's own charts and
places every playfield device. The register seed ``tools/seeds/stern/x-men-pro-2012-photo-register.json``
fits the book's location drawings to the board of the Pro table and measures each part on them. The three
drawings are one drawing printed three times, so the checks that count are the table's own picture of the
bare board, its objects, and photographs. ``--check`` compares the committed artifacts with what this module builds.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import math
import os
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import photo_camera  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register as register  # noqa: E402
import xmen_pro_rom_names as rom_names  # noqa: E402
import xmen_pro_vpt_geometry as geometry  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from curate_xmen import CABINET_INPUT_ROLES, CORE_SOURCE, MANUAL_HIRES_SOURCE, PRO_KNOWLEDGE, PRO_VPX_SOURCE, PRO_VPX_TABLE_SOURCE, build_pro  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, load_json  # noqa: E402

MACHINE_ID = "stern.x-men-pro.2012"
GAME = "xmn_151"
DEFINITION = Path("machines/partial/stern/x-men-pro-2012.json")
AUTHOR_READY = Path("machines/author-ready/stern/x-men-pro-2012.json")
REPORT = Path("reports/spatial/stern/x-men-pro-2012.json")
KNOWLEDGE = Path("knowledge/stern/x-men-pro-2012.md")
EXCERPTS = Path("evidence/excerpts/stern.x-men-pro.2012")
ASSEMBLIES_EXCERPT = Path("evidence/excerpts/stern.x-men-pro-limited-edition.2012/limited-edition-assemblies.md")
BACK_PANEL_EXCERPT = Path("evidence/excerpts/stern.x-men-pro-limited-edition.2012/back-panel-assembly.md")
SEEDS = Path("tools/seeds/stern")
REGISTER = SEEDS / "x-men-pro-2012-photo-register.json"
PANEL = SEEDS / "x-men-pro-2012-panel.json"
OBJECTS = SEEDS / "x-men-pro-2012-vpt-geometry.json"
READINGS = SEEDS / "x-men-pro-2012-service-readings.json"
COIL_WIRING = SEEDS / "x-men-pro-2012-coil-wiring.json"
ROM_NAMES = SEEDS / "x-men-pro-2012-rom-names.json"
PINS = {
	REGISTER: "4edd36048f2fa603acf1b6616e935af541e3d91051186364afbbc56453a89606",
	PANEL: "43272aed3743826997b402a705b2f993688ab496c38ec15da7c2b5755e27e264",
	OBJECTS: "0b9c2044efc8490c0977421cc4c2e1c16af92e83869899daf8d08cedf488df86",
	READINGS: "f963097dc4fd678140be1544197a68d5628064dc16d0ab457ea3b6d83d133b32",
	COIL_WIRING: "3fb3281e1e55a39dad0238345461ff0828479d87b961b29f41a0fa3edb0a45a0",
	ROM_NAMES: "00f0088b9339955731dd8a82ca448091e92266784c63bd174f479c3a84a112ec",
}
MANUAL_FOLDER = "by-machine/stern.x-men-pro.2012"
MANUAL_FILE = f"{MANUAL_FOLDER}/pinside-redundor-2015/Stern_2012_X-Men_Pro.pdf"
MANUAL_SHA = "d6ae672cf65299ff60e108a6b039275dd2393619b6c9e930c681cd285f635fbe"
BOARD_SHA = "c09621893c439a966d2c48436b482fdf6326bc99ed5acd45a5634d5ae39c3219"
BULLETIN_SHA = "9eb0e9f6eaa277a1c4f005d575b3015720f31df0fe083760bfe1b44c152cecf9"
CABINET_CROP_SHA = "f14e9fea00fad5459709177507e81ac5574b20e55b8cc1fdbc5dbf94467eef23"
VPX_FOLDER = "stern/x-men-pro-2012"
RAW_STREAMS = f"{VPX_FOLDER}/extraction/7zip-22.01-20261106"
SERVICE_RUNS = "stern/x-men-pro-2012/session-20261106"
BOARD_PICTURE_STREAM = "GameStg/Image55"

MANUAL_SOURCE = "manual.x-men-pro.redundor.2012"
RUNTIME_SOURCE = "diagnostic.x-men-pro-151.20261106"
ROM_SOURCE = "rom.x-men-pro-151.names"
GEOMETRY_SOURCE = "geometry.x-men-pro-vpt-biff.20261106"
MAGNETO_SOURCE = "review.x-men-pro-magneto-hardware.20261106"
OWNER_SOURCE = "owner.x-men-pro.bulb-list"
CABINET_SOURCE = "manufacturer.x-men-pro.cabinet.2012"
BOARD_SOURCE = "manufacturer.sam-520-5249.schematic"
BULLETIN_SOURCE = "manufacturer.sam.service-bulletin-178"
PANEL_PHOTO = "photo.x-men-pro.factory-back-panel"
HELLFIRE_PHOTO = "photo.x-men-pro.sale-28-07"
FIGURE_PHOTO = "photo.x-men-pro.post-6671751-00"
BOARD_PICTURE = "photo.x-men-pro.table-board"
GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "solenoid", "pinmame.output.lamp": "lamp", "pinmame.output.gi": "gi"}

BOARD = (959, 2162)
# The Wall95 surface is a lane guide; one of its drawn corners is a control.
GUIDE_TIP = ("Wall95.8", "Wall95", 8)
LAMP_NAMES = {
	1: "Start button", 2: "Tournament start button", 3: "Shoot Again", 4: "Left Special", 5: "Left return lane", 6: "Right return lane 1", 7: "Right return lane 2", 8: "Right Special",
	9: "Left two-bank bottom", 10: "Left two-bank top", 11: "Left ramp entrance", 12: "Dark Phoenix", 13: "Extra Ball", 14: "Danger Room", 15: "Villain", 16: "Gambit", 17: "Beast", 18: "Left orbit red",
	19: "Storm", 20: "Left ramp red", 21: "Left inner loop red", 22: "Rogue", 23: "Left inner loop green", 24: "VUK red", 25: "Xavier", 28: "Center targets left", 29: "Center targets right",
	30: "Wolverine red", 31: "Wolverine", 33: "Center Magneto red", 34: "Magneto", 35: "Center Magneto green", 36: "Right inner loop red", 37: "Cyclops", 38: "Right ramp entrance", 43: "Right ramp red",
	44: "Iceman", 45: "Right orbit red", 46: "Phoenix", 47: "Right orbit green", 48: "Right two-bank top", 49: "Right two-bank bottom", 50: "Iceman character ring", 51: "Wolverine character ring",
	52: "Xavier character ring", 53: "Storm character ring", 54: "Phoenix character ring", 55: "Cyclops character ring", 56: "Beast character ring", 57: "Rogue character ring", 59: "Left eject top",
	60: "Left pop bumper", 61: "Right pop bumper", 62: "Bottom pop bumper", 65: "Sabretooth", 66: "Shadow King", 67: "Hellfire Club", 68: "Juggernaut", 69: "Brotherhood", 70: "Sentinels", 71: "Omega Red",
}
FLASHERS = {
	17: ("Left-side flashers", 2), 18: ("Right-side flashers", 2), 21: ("Wolverine insert flasher", 1), 22: ("Magneto left and right flashers", 2), 25: ("Pop bumper flasher", 1),
	27: ("Magneto spotlight", 1), 28: ("Back panel left flashers", 3), 29: ("Back panel right flashers", 3), 31: ("Magneto figure flasher", 1),
}
UNUSED_OUTPUTS = (19, 20, 23, 30)
# The part numbers of the Pro's own switch matrix, with the construction where the part settles it.
SWITCH_PARTS: dict[int, tuple[str, str | None]] = {
	**dict.fromkeys((1, 2), ("515-7568-08", "unknown")), 4: ("180-5183-00", None), **dict.fromkeys((7, 8), ("515-7640-08", "unknown")), **dict.fromkeys((11, 13, 48, 52), ("180-5087-00", "microswitch")),
	**dict.fromkeys((14, 49, 53, 54), ("500-6227-04", "leaf")), **dict.fromkeys((15, 16), ("180-5174-00", None)), **dict.fromkeys((18, 19, 20), ("180-5119-02", None)),
	**dict.fromkeys((21, 22), ("515-0173-00 / 515-0174-00", "opto")), 23: ("180-5157-00", None), **dict.fromkeys((24, 25, 28, 29, 33), ("500-6227-03", "leaf")), **dict.fromkeys((26, 27), ("180-5054-00", None)),
	**dict.fromkeys((30, 31, 32), ("180-5015-04", None)), 36: ("180-5218-00", "leaf"), **dict.fromkeys((38, 39, 40), ("500-6775-01", "opto")), **dict.fromkeys((41, 42), ("515-7581-04", "unknown")),
	47: ("180-5010-04", None), 55: ("180-5209-00", None),
}
BOARD_PINS = dict(enumerate([f"J8-P{n}" for n in (1, 3, 4, 5, 6, 7, 8, 9)] + [f"J9-P{n}" for n in (1, 2, 4, 5, 6, 7, 8, 9)] + [f"J7-P{n}" for n in (2, 3, 4, 6, 7, 8, 9, 10)] + [f"J6-P{n}" for n in range(1, 9)], 1))
PRINTED_GROUP_2_PINS = dict(zip(range(9, 17), (1, 2, 4, 5, 6, 7, 8, 9)))
WIRE_CORRECTIONS: dict[int, dict[str, Any]] = {
	12: {"power_wire": "GRY-YEL"}, 14: {"control_wire": "BLU-BLU"}, 16: {"power_wire": "BLU-YEL / RED-YEL"},
	27: {"power_wire": "ORG", "power_connection": "J6-P10", "nominal_voltage_v": 20}, 32: {"power_wire": "VIO-YEL", "power_connection": "J10-P8", "nominal_voltage_v": 50},
}
LAMP_DRIVES = list(zip(("YEL-BRN", "YEL-RED", "YEL-ORG", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY"), (9, 8, 7, 6, 5, 4, 3, 1)))
LAMP_RETURNS = list(zip(("RED-BRN", "RED-BLK", "RED-ORG", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY", "RED-WHT", "RED"), (1, 2, 3, 4, 5, 6, 8, 9, 10, 11)))

PANEL_GI = [f"panel-{n}" for n in range(1, 7)]
PANEL_FLASHERS = [f"panel-flash-{n}" for n in range(1, 7)]
GI_AREAS = {
	"in left sling": ["sling-light-left-rear", "sling-light-left-front"], "in right sling": ["sling-light-right-rear", "sling-light-right-front"], "by Hellfire": ["gi-13", "gi-14", "gi-15"],
	"by Brotherhood": ["gi-16", "gi-17", "gi-18", "gi-19"], "by Beast": ["gi-11", "beast-second"], "spotlights": ["spot-left", "spot-right"],
	"remainder in back": [f"gi-{n:02d}" for n in (*range(1, 11), 12)], "at inlanes": ["gi-20", "gi-21", "gi-22", "gi-23"], "on back panel": PANEL_GI,
}
COIN_DOOR_GI = 2
# docs/SPATIAL.md, "Back-panel parts": how far two sources may differ along the panel.
PANEL_AGREEMENT = 0.02
ONE_DRAWING = " This place rests on one drawing alone: the location drawing of the service book shows the part itself, and no table object, hole of the bare board or photograph confirms it."


def plan() -> dict[tuple[str, int], list[str]]:
	"""Every placed device by group and public address, with the position of each of its placements."""
	out: dict[tuple[str, int], list[str]] = {}
	switches = {
		4: "scoop-corners", 18: "trough-4", 19: "trough-3", 20: "trough-2", 21: "trough-exit", 22: "trough-exit", 23: "lane-slot", 30: "bumper-left", 31: "bumper-right", 32: "bumper-bottom", 36: "wolverine-target",
		47: "spinner", 55: "vuk-opening", 81: "pivot-right", 83: "pivot-left",
		**{n: f"target-{n}" for n in (1, 2, 7, 8, 41, 42)}, **{n: f"gate-{n}" for n in (11, 13, 48, 52)}, **{n: f"slot-{n}" for n in (14, 24, 25, 28, 29, 33, 49, 53, 54)}, **{n: f"lock-{n}" for n in (38, 39, 40)},
	}
	out.update({("switch", n): [name] for n, name in switches.items()})
	out["switch", 26] = ["sling-left-rear", "sling-left-front"]
	out["switch", 27] = ["sling-right-rear", "sling-right-front"]
	outputs = {
		1: "trough-exit", 2: "launch", 3: "eject-coil", 4: "magnet-magneto", 5: "vuk-opening", 6: "lock-posts", 7: "lock-posts", 9: "bumper-left", 10: "bumper-right", 11: "bumper-bottom", 12: "pivot-upper",
		13: "sling-coil-left", 14: "sling-coil-right", 15: "pivot-left", 16: "pivot-right", 21: "flash-21", 25: "flash-25", 26: "diverter", 27: "spotlight-27", 31: "figure-31", 32: "magnet-wolverine",
	}
	out.update({("solenoid", n): [name] for n, name in outputs.items()})
	out["solenoid", 17] = ["dome-left-rear", "dome-left-front"]
	out["solenoid", 18] = ["dome-right-rear", "dome-right-front"]
	out["solenoid", 22] = ["magneto-left", "magneto-right"]
	out["solenoid", 28] = PANEL_FLASHERS[:3]
	out["solenoid", 29] = PANEL_FLASHERS[3:]
	for n in LAMP_NAMES:
		if n not in {1, 2, 59, 60, 61, 62}:
			out["lamp", n] = [f"ring-{n}" if 50 <= n <= 57 else f"lamp-{n}"]
	out["lamp", 59], out["lamp", 60], out["lamp", 61], out["lamp", 62] = ["scoop-bulb"], ["bumper-left"], ["bumper-right"], ["bumper-bottom"]
	out["gi", 0] = [name for area in GI_AREAS.values() for name in area]
	return out


OUTPUT_CABINET_ROLES = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 1): "cabinet.start", ("lamp", 2): "cabinet.tournament"}

NOTES: dict[tuple[str, int], str] = {
	**{("switch", n): "A stand-up target. No page of the Pro's book draws its contacts, so their construction is not recorded." for n in (1, 2, 41, 42)},
	**{("switch", n): "A stand-up target. No page of the Pro's book draws its contacts, so their construction is not recorded. The placement is the block of contacts behind the target's face, over the opening of the board." for n in (7, 8)},
	("switch", 4): "The placement is the middle of the scoop's drawn opening, where the ball rests.",
	**{("switch", n): "The gate stands above the board on its ramp. The placement is the middle of the gate in plan." for n in (11, 13, 48, 52)},
	("switch", 12): "The Pro's matrix prints LEFT SPINNER, 180-5010-04, ABOVE P.F. here, but nothing is fitted: its location drawing has no 12 and one spinner, 47, and the ROM's own switch table names 12 NOT USED. The Limited Edition uses the address.",
	("switch", 15): "Optional. The ROM and the matrix name the button, and the manufacturer's photograph of a Pro shows a black plug in its hole below the Start button.",
	**{("switch", n): "Projected: the balls of the trough lie one ball diameter apart along its axis, counted from the exit." for n in (18, 19, 20)},
	("switch", 21): "The lower of two opto beams stacked at the trough's exit. It sees the ball on the up-kicker. The placement is the exit.",
	("switch", 22): "The upper of the two opto beams at the trough's exit. The placement is the exit, shared with switch 21.",
	**{("switch", n): "One contact stands behind each end of the slingshot rubber; both share this address." for n in (26, 27)},
	**{("switch", n): "The contact is in the bumper; the placement is the bumper's centre." for n in (30, 31, 32)},
	("switch", 36): "The matrix prints DISK MAGNET SW. 1, the ROM WOLVERINE TARGET, and the drawing prints 36 at the Wolverine figure. The matrix gives part 180-5218-00. On the Limited Edition's assembly page that part is a leaf switch that the figure works through a nylon lifter. The placement is the figure's middle in plan, triangulated from photographs.",
	**{("switch", n): "The placement is where the drawn opto pair looks across the ball track." for n in (38, 39, 40)},
	("switch", 53): "A rollover in the board at the open end of the lock, unlike the three opto beams behind it.",
	("switch", 55): "The placement is the opening of the up-kicker, where the ball rests.",
	**{("switch", n): "The contact is part of the flipper mechanism; the placement is the flipper's pivot." for n in (81, 83)},
	("solenoid", 1): "The placement is the trough's exit, over the coil.",
	("solenoid", 2): "The placement is the launcher drawn at the front of the shooter lane." + ONE_DRAWING,
	("solenoid", 3): "The placement is the middle of the eject's mechanism plate, which the drawing shows under the board in front of the scoop. The coil lies on the rear half of that plate.",
	**{("solenoid", n): "The placement is the centre of the magnet's core." for n in (4, 32)},
	("solenoid", 5): "The placement is the opening of the up-kicker.",
	**{("solenoid", n): "Outputs 6 and 7 work the same pair of posts at the open end of the lock: 6 raises them, 7 releases the latch. The placement is the middle between the two posts." for n in (6, 7)},
	**{("solenoid", n): "The placement is the bumper's centre." for n in (9, 10, 11)},
	**{("solenoid", n): "The placement is the flipper's pivot." for n in (12, 15, 16)},
	**{("solenoid", n): "The placement is the coil drawn behind the slingshot." + ONE_DRAWING for n in (13, 14)},
	**{("solenoid", n): "Two domes, each over its own bulb." for n in (17, 18)},
	("solenoid", 21): "The bulb stands under the WOLVERINE insert beside the bulb of lamp 31.",
	("solenoid", 22): "One bulb stands on each side of the entry of Magneto's lock.",
	("solenoid", 26): "The placement is the diverter's pivot." + ONE_DRAWING,
	("solenoid", 27): "A small spotlight on a stalk, aimed at the Magneto figure. The placement is its head in plan, triangulated from photographs.",
	**{("solenoid", n): "Three bulbs hang behind the back panel. The placements are observed: they come from the drawing of the Limited Edition's panel, at the scale of two photographed screws, and lie on the rear edge. The printed sheet hides the bulbs on every photograph, so nothing else confirms them." for n in (28, 29)},
	("solenoid", 31): "The bulb is inside the Magneto figure, which stands on a plastic above the lock. The placement is the middle of the figure in plan, triangulated from photographs.",
	("lamp", 1): "The lit Start button that the manufacturer's photograph of a Pro shows.",
	("lamp", 2): "The lamp of the optional tournament button. The manufacturer's photograph of a Pro shows a black plug in the button's hole.",
	("lamp", 3): "The placement is the SHOOT AGAIN insert on the picture of the bare board, where the table has its light too. The service book's drawings put it .02 farther to the front.",
	("lamp", 59): "The bulb stands above the scoop and lights it. Matrix, ROM and location drawing name it. The table draws only a reflection for it, f59b at (.210, .506). The placement is the bulb in plan, triangulated from photographs.",
	**{("lamp", n): "An LED board in the bumper cap; the placement is the bumper's centre." for n in (60, 61, 62)},
	("gi", 0): "One circuit lights all 38 bulbs: 30 on the playfield, six behind the back panel and two in the coin door. The drawings show 28 sockets that belong to no numbered lamp, 24 with #555 and four with #44 bulbs, and two spotlights behind the slingshots. "
		"An owner's bulb list agrees with this in every area but one: it counts four bulbs by the HELLFIRE targets, where all three drawings show three sockets and a photograph shows a plain hole in the fourth place. The six back panel placements are observed. They come from the drawing of the Limited Edition's panel at the scale of two photographed screws and lie on the rear edge. Photographs of a lit Pro put the first, third and fourth from the left within .02 of it along the panel for every lens that they allow, but none of them where a second source has to put it, on the panel; the second is on one photograph only. The coin door bulbs have no playfield placement.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def read_seed(root: Path, path: Path) -> dict[str, Any]:
	if sha(root / path) != PINS[path]:
		raise RuntimeError(f"seed changed: {path.as_posix()}")
	return load_json(root / path)


def board_objects(seed: dict[str, Any]) -> dict[str, register.Point]:
	"""Normalized points of the table objects that the register names, and the corners of the board."""
	items = {item["name"]: item for item in seed["items"]}
	if len(items) != len(seed["items"]):
		raise ValueError("ambiguous table object name")
	out = {}
	for name, item in items.items():
		points = [item["center"]] if "center" in item else item["drag_points"]
		out[name] = tuple(sum(point[axis] for point in points) / len(points) / BOARD[axis] for axis in (0, 1))
	name, wall, corner = GUIDE_TIP
	out[name] = tuple(items[wall]["drag_points"][corner][axis] / BOARD[axis] for axis in (0, 1))
	for side, x in (("left", 0.0), ("right", 1.0)):
		out[f"corner-rear-{side}"], out[f"corner-front-{side}"] = (x, 0.0), (x, 1.0)
	return out


def same_panel(seed: dict[str, Any]) -> dict[str, float]:
	"""How far the Pro's own panel differs from the Limited Edition's drawing, in shares of the panel's width.

	Both views are from behind. The photograph takes its scale from the two corners of the window in the panel,
	so its ends, sockets and bulbs are all free to disagree with the drawing. The panel is not as wide as the
	board, so these shares show that the two panels are alike and give no place on the board.
	"""
	drawing, photo = seed["back_panel"]["drawing"], seed["back_panel"]["photograph"]
	left, right = drawing["ends"]
	drawn = {key: [(x - left) / (right - left) for x in drawing[key]] for key in ("ends", "window", "sockets", "bulbs")}
	(a, b), (c, d) = photo["window"], drawn["window"]
	seen = {key: [c + (x - a) * (d - c) / (b - a) for x in photo[key]] for key in ("ends", "sockets", "bulbs")}
	if any(len(part[key]) != 6 for part in (drawing, photo) for key in ("sockets", "bulbs")):
		raise ValueError("the back panel has six sockets and six hanging bulbs")
	out = {}
	for key, names in (("ends", ["right end", "left end"]), ("sockets", PANEL_GI), ("bulbs", PANEL_FLASHERS)):
		# Turned to the player's view: the last part of the rear view is the first from the left.
		for name, here, there in zip(names, drawn[key][::-1], seen[key][::-1], strict=True):
			offset = round(abs(here - there), 4)
			if offset > seed["limit"]:
				raise ValueError(f"{name}: the photograph of the Pro's panel puts it {offset} away from the drawing")
			out[name] = offset
	return out


def panel_shares(holes: dict[str, list[float]]) -> dict[str, float]:
	"""Each hole's share of the way from the left to the right corner screws of the printed sheet, in the player's view.

	The drawing is a parallel projection, so the four corner screws give the two directions of the panel.
	"""
	near_top, near_low, far_top, far_low = (holes[f"corner-{name}"] for name in ("left-up", "left-low", "right-up", "right-low"))
	along = [(far_top[i] - near_top[i] + far_low[i] - near_low[i]) / 2 for i in (0, 1)]
	up = [(near_top[i] - near_low[i] + far_top[i] - far_low[i]) / 2 for i in (0, 1)]
	middle = [(near_top[i] + near_low[i] + far_top[i] + far_low[i]) / 4 for i in (0, 1)]
	size = along[0] * up[1] - along[1] * up[0]
	return {name: 0.5 + ((x - middle[0]) * up[1] - (y - middle[1]) * up[0]) / size for name, (x, y) in holes.items()}


def back_panel(seed: dict[str, Any]) -> dict[str, Any]:
	"""The panel's twelve places along the rear edge from its drawing, beside what photographs of a lit Pro show.

	Two screws of the printed sheet, measured on photographs of one Pro, give the drawing its scale on the board. The
	photographs of a second Pro show the general illumination bulbs. The rule for back-panel parts also asks that these
	photographs by themselves put a bulb on the panel. They are taken from nearly the same height, so the depth they
	give swings with the lens and with a few pixels of a read, over all that the controls allow.
	"""
	points = {name: tuple(point) for name, point in seed["board_points"].items()}
	screws = photo_cameras.evaluate(seed, points)
	if {key for reads in seed["bulbs"].values() for key in reads} & {key for part in seed["parts"].values() for key in part["reads"]}:
		raise ValueError("the photographs that scale the drawing may not show the bulbs as well")
	share, holes = panel_shares(seed["drawing"]["holes"]), seed["drawing"]["holes"]
	if set(holes) != {*PANEL_GI, *PANEL_FLASHERS, "middle", *(f"corner-{side}-{end}" for side in ("left", "right") for end in ("up", "low"))}:
		raise ValueError("the drawing shows twelve sockets and five screws of the sheet")
	left, middle = (screws["parts"][f"panel-screw-{side}"]["x"] for side in ("left", "middle"))
	places = {name: left + share[name] / share["middle"] * (middle - left) for name in [*PANEL_GI, *PANEL_FLASHERS, "corner-right-up"]}

	def camera(key: str) -> tuple[list[float], tuple[float, float]]:
		photo = seed["photos"][key]
		size = (photo["image"]["width"], photo["image"]["height"])
		return photo_cameras.solve_camera(photo["start"], size, [(tuple(photo["reads"][read]), [points[name][0] * BOARD[0], points[name][1] * BOARD[1], 0.0]) for read, name in photo["controls"].items()]), size

	name, keys = "panel-screw-right", seed["outside_controls"]["panel-screw-right"]
	(x, _, _), _ = photo_cameras.locate([(*camera(key), tuple(seed["photos"][key]["reads"][name])) for key in keys], BOARD)
	right = {"drawing_x": round(places["corner-right-up"], 3), "photographs_x": round(x, 3), "offset": round(abs(x - places["corner-right-up"]), 3)}
	if right["offset"] > PANEL_AGREEMENT:
		raise ValueError(f"right screw: the photographs put it {right['offset']} away from the drawing")
	twice = {name: keys for name, keys in seed["bulbs"].items() if len(keys) > 1}
	trial = {**seed, "photos": {key: seed["photos"][key] for key in sorted({key for keys in twice.values() for key in keys})}, "parts": {name: {"reads": dict.fromkeys(keys, name), "panel": True, "object": name} for name, keys in twice.items()}}
	spreads = photo_camera_stability.spreads(trial, points | {name: (places[name], 0.0) for name in twice})
	bulbs: dict[str, Any] = {}
	for name in PANEL_GI:
		bulbs[name] = {"drawing_x": round(places[name], 3), "photographs": seed["bulbs"][name]}
		if name in twice:
			seen = spreads["parts"][name]
			bulbs[name].update(photographs_x=seen["x"], photographs_y=seen["y"], farthest_along=seen["worst_along"], depth=seen["depth"])
	return {"screws": {**{key: {"x": part["x"], "located_y": part["located_y"], "photographs": part["photos"]} for key, part in screws["parts"].items()}, "panel-screw-right": right}, "lenses": spreads["lenses"], "bulbs": bulbs, "places": {name: round(places[name], 3) for name in [*PANEL_GI, *PANEL_FLASHERS]}}


def panel_positions(root: Path) -> dict[str, dict[str, Any]]:
	"""The twelve back panel positions; none of them has the two sources that a validated one needs."""
	seed = read_seed(root, PANEL)
	alike, panel = same_panel(read_seed(root, REGISTER)), back_panel(seed)
	scale = sorted({key for part in seed["parts"].values() for key in part["reads"]})
	return {name: {"x": x, "y": 0.0, "status": "observed", "basis": "back panel drawing at the scale of two photographed screws, projected onto the rear edge", "checks": [{"photograph": "factory back panel", "share_of_panel_offset": alike[name]}],
		"sources": [MANUAL_HIRES_SOURCE, PANEL_PHOTO, *(f"photo.x-men-pro.{key}" for key in [*scale, *seed["bulbs"].get(name, [])])]} for name, x in panel["places"].items()}


def raised(seed: dict[str, Any], objects: dict[str, register.Point], known: dict[str, dict[str, Any]], photo_prefix: str = "photo.x-men-pro.", drawn: tuple[str, ...] = (MANUAL_SOURCE, GEOMETRY_SOURCE)) -> dict[str, dict[str, Any]]:
	"""Parts above the board, from the sight lines of several photographs whose cameras are fitted to the inserts."""
	rule, photos = seed["raised"], seed["photographs"]
	inches = rule["board_inches"]
	views = {key: photo_camera.camera([(c["pixel"], [objects[c["object"]][axis] * inches[axis] for axis in (0, 1)]) for c in photo["controls"]], (photo["image"]["width"], photo["image"]["height"])) for key, photo in photos.items()}

	def meet(reads: list[str], without: str | None = None) -> tuple[register.Point, float]:
		"""The mean of the named points of one part, in plan, and its height."""
		points = [photo_camera.locate([(views[key], photo["reads"][read]) for key, photo in photos.items() if read in photo["reads"] and key != without])[0] for read in reads]
		x, y, height = (sum(point[axis] for point in points) / len(points) for axis in range(3))
		return (x / inches[0], y / inches[1]), height

	for name, reads in rule["agreement"].items():
		offset = register.distance(meet(reads)[0], (known[name]["x"], known[name]["y"]))
		if offset > seed["limit"]:
			raise ValueError(f"{name}: the photographs put it {offset:.4f} away from the drawings")
		known[name]["checks"].append({"photographs": sum(reads[0] in photo["reads"] for photo in photos.values()), "offset": round(offset, 4)})
	out = {}
	for name, item in rule["positions"].items():
		here, height = meet(item["reads"])
		using = [key for key, photo in photos.items() if any(read in photo["reads"] for read in item["reads"])]
		if len(using) < 3:
			raise ValueError(f"{name}: needs three photographs, so that each can be left out")
		spread = max(register.distance(here, meet(item["reads"], key)[0]) for key in using)
		if spread > rule["limit"]:
			raise ValueError(f"{name}: without one photograph it moves {spread:.4f}")
		out[name] = {"x": round(here[0], 3), "y": round(here[1], 3), "basis": f"triangulated from {len(using)} photographs, in plan", "inches_above_board": round(height, 1),
			"checks": [{"photographs": len(using), "largest_move_without_one": round(spread, 4)}], "sources": [*(f"{photo_prefix}{key}" for key in using), *drawn]}
	return out


def callouts(seed: dict[str, Any], pairs: dict[str, Any], out: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""How far the manual's printed numbers stand from the parts they name."""
	items = {**seed["callouts"], **{name: item["callout"] for name, item in seed["raised"]["positions"].items()}}
	result, limit, exceptions = {}, seed["callout_limit"], seed["callout_exceptions"]
	for name, item in sorted(items.items()):
		(there,), enclosed = register._locate(seed, pairs, item["page"], [item["read"]], (9.0, 9.0))
		offset = round(register.distance(there, (out[name]["x"], out[name]["y"])), 3)
		if (offset > limit) != (name in exceptions):
			raise ValueError(f"{name}: its number stands {offset} away; an exception must be named exactly when it is farther than {limit}")
		result[name] = {"page": item["page"], "number": item["read"].removeprefix("callout-"), "offset": offset, **({} if enclosed else {"outside_controls": True}), **({"exception": exceptions[name]} if name in exceptions else {})}
	return result


def openings(seed: dict[str, Any], out: dict[str, dict[str, Any]]) -> None:
	"""Parts that must stand in one certain opening of the bare board."""
	rule = seed["openings"]
	image = seed["pages"][rule["page"]]["image"]
	for name, opening in rule["parts"].items():
		outline = [(x / image["width"], y / image["height"]) for x, y in rule["outlines"][opening]]
		x, y = out[name]["x"], out[name]["y"]
		crossed = False
		for (ax, ay), (bx, by) in zip(outline, outline[1:] + outline[:1]):
			if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
				crossed = not crossed
		if not crossed:
			raise ValueError(f"{name}: it does not stand in the opening for the {opening}")
		out[name]["checks"].append({"page": rule["page"], "inside_opening": opening})


def single_drawing(known: dict[str, dict[str, Any]]) -> dict[str, list[str]]:
	"""The playfield positions that no table object, bare board or photograph confirms."""
	drawn = {name: item for name, item in known.items() if not name.startswith("panel-") and not any("object" in check or "photographs" in check or check.get("page") in {"board", "underside"} for check in item["checks"])}
	projected = sorted(name for name, item in drawn.items() if item["basis"].startswith("projected"))
	# ``positions`` refuses a part that the drawing it is measured on does not enclose.
	return {"measured_inside_the_controls": sorted(set(drawn) - set(projected)), "measured_beyond_the_controls": [], "projected": projected}


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and sources; raises when any check fails."""
	seed, objects = read_seed(root, REGISTER), board_objects(read_seed(root, OBJECTS))
	measured = register.evaluate(seed, objects)
	pairs = {key: register._pairs(seed, key, objects) for key, page in seed["pages"].items() if "controls" in page}
	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		if item["enclosed"] == (name in seed["edge"]):
			raise ValueError(f"{name}: a position needs an edge reason exactly when no second drawing encloses it")
		if not item["enclosed"] and not register._locate(seed, pairs, item["page"], [item["read"]], (item["x"], item["y"]))[1]:
			raise ValueError(f"{name}: the drawing it is measured on does not enclose it")
		out[name] = {"x": item["x"], "y": item["y"], "basis": "picture of the bare board" if item["page"] == "board" else f"drawing, PDF {item['page'].replace('-0', ' ')}", "checks": item["checks"], "sources": [MANUAL_SOURCE, GEOMETRY_SOURCE]}
		if name in seed["edge"]:
			out[name]["edge"] = seed["edge"][name]
	out.update(raised(seed, objects, out))

	trough = seed["trough"]
	left, right = register._locate(seed, pairs, trough["page"], trough["axis"], (9.0, 9.0))[0]
	step = [(a - b) / p for a, b, p in zip(left, right, trough["pitch"])]
	start = (out[trough["start"]]["x"], out[trough["start"]]["y"])
	balls = [tuple(start[i] + n * step[i] / math.hypot(*step) * trough["pitch"][i] for i in (0, 1)) for n in range(4)]
	middle = tuple(sum(ball[i] for ball in balls) / 4 for i in (0, 1))
	(printed,), _ = register._locate(seed, pairs, trough["callout"]["page"], [trough["callout"]["read"]], (9.0, 9.0))
	offset = round(register.distance(middle, printed), 4)
	if offset > seed["callout_limit"]:
		raise ValueError(f"trough: the box 18-22 stands {offset} from the middle of the four balls")
	for number, ball in zip((2, 3, 4), balls[1:]):
		out[f"trough-{number}"] = {"x": round(ball[0], 3), "y": round(ball[1], 3), "basis": "projected along the trough's drawn axis from its exit, one ball diameter per ball", "checks": [{"page": trough["callout"]["page"], "callout": "18-22", "of": "the middle of the four balls", "offset": offset}], "sources": [MANUAL_SOURCE, GEOMETRY_SOURCE]}
	openings(seed, out)
	out.update(panel_positions(root))
	for name in GI_AREAS["by Hellfire"]:
		out[name]["sources"].append(HELLFIRE_PHOTO)
	for name in ("figure-31", "magneto-left", "magneto-right"):
		out[name]["sources"] += [MAGNETO_SOURCE, FIGURE_PHOTO]
	photos = seed["photographs"]
	for name, item in out.items():
		if item["basis"] == "picture of the bare board" or any(check.get("page") == "board" for check in item["checks"]):
			item["sources"].append(BOARD_PICTURE)
		if any(check.get("page") == "underside" for check in item["checks"]):
			item["sources"].append(seed["limited_edition_picture"]["id"])
		if name in seed["raised"]["agreement"]:
			item["sources"] += [f"photo.x-men-pro.{key}" for key, photo in photos.items() if seed["raised"]["agreement"][name][0] in photo["reads"]]
	for name, item in out.items():
		if not (0 <= item["x"] <= 1 and 0 <= item["y"] <= 1):
			raise ValueError(f"{name}: off the board")
	return {"register": measured, "positions": out, "callouts": callouts(seed, pairs, out)}


def rows(definition: dict[str, Any], known: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
	out = []
	by_key = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	for key, names in sorted(plan().items()):
		device = by_key[key]
		role = "sensor" if key[0] == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for index, name in enumerate(names, start=1):
			item = known[name]
			out.append({"group": key[0], "address": key[1], "device_id": device["id"], "placement_id": f"{device['id']}.{role}" + (f".{index}" if len(names) > 1 else ""), "role": role, "position": name, "x": item["x"], "y": item["y"], "status": item.get("status", "validated"), "source_refs": list(dict.fromkeys(item["sources"]))})
	return out


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical['notes']} {text}" if physical.get("notes") else text


def correct_inventory(definition: dict[str, Any], root: Path) -> None:
	"""Replace what the shared inventory took from the Limited Edition or from render objects by the Pro's own charts."""
	runtime, wiring, names = read_seed(root, READINGS), read_seed(root, COIL_WIRING), read_seed(root, ROM_NAMES)
	audit = {row["address"]: row for row in wiring["readings"]}
	fitted = {row["address"] for row in names["outputs"] if row["device"]}
	if wiring["runtime_seed_sha256"] != PINS[READINGS] or not set(audit) == {row["address"] for row in runtime["runs"]["coil"]["readings"]} == fitted == set(range(1, 33)) - set(UNUSED_OUTPUTS):
		raise ValueError("the coil test, its wire readings and the ROM's output table disagree about which outputs exist")
	if any(row["quantity"] != FLASHERS[row["address"]][1] for row in names["outputs"] if row["address"] in FLASHERS):
		raise ValueError("the ROM counts other bulbs than the coil chart")
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		if device["binding"]["group"] != "pinmame.input.switch":
			continue
		if address in CABINET_INPUT_ROLES and device["availability"] != "unused":
			device["roles"] = [CABINET_INPUT_ROLES[address]]
		if 1 <= address <= 64:
			device["provenance"] = provenance(MANUAL_SOURCE, ROM_SOURCE, *device["provenance"]["source_refs"])
			if (names["switches"][address - 1]["name"] == "NOT USED") != (device["availability"] == "unused"):
				raise ValueError(f"switch {address}: the ROM's name table disagrees with its availability")
		if address in SWITCH_PARTS:
			part, construction = SWITCH_PARTS[address]
			device["physical"]["part_number"] = part
			if construction:
				device["physical"]["switch_type"] = construction
		if address == 15:
			device["availability"] = "optional"
			device["provenance"]["source_refs"].append(CABINET_SOURCE)
	for device in definition["outputs"]:
		group, address = GROUPS.get(device["binding"]["group"]), device["binding"]["device"]
		if group == "gi":
			device["physical"] = {}
			device["provenance"]["source_refs"] += [MANUAL_SOURCE, OWNER_SOURCE]
		elif group == "lamp" and address not in LAMP_NAMES:
			device["provenance"] = provenance(MANUAL_SOURCE, RUNTIME_SOURCE)
		elif group == "lamp":
			device.update(label=LAMP_NAMES[address], availability="optional" if address == 2 else "used", provenance=provenance(MANUAL_SOURCE, RUNTIME_SOURCE, PRO_VPX_TABLE_SOURCE, *([CABINET_SOURCE] if address in {1, 2} else [])), physical={})
			(return_wire, return_pin), (drive_wire, drive_pin) = LAMP_RETURNS[(address - 1) // 8], LAMP_DRIVES[(address - 1) % 8]
			device["wiring"] = {"board": "I/O Power Driver board lamp matrix", "drive_wire": drive_wire, "drive_connection": f"J13-P{drive_pin}", "return_wire": return_wire, "return_connection": f"J12-P{return_pin}", "driver_transistor": f"Q{33 + (address - 1) // 8}", "nominal_voltage_v": 18, "voltage_type": "dc"}
		elif group == "solenoid" and 1 <= address <= 32:
			device["wiring"].update(WIRE_CORRECTIONS.get(address, {}))
			device["wiring"]["control_connection"] = BOARD_PINS[address]
			if address in UNUSED_OUTPUTS:
				device.update(label=f"Unused output {address}", kind="control_signal", availability="unused", provenance=provenance(MANUAL_SOURCE, ROM_SOURCE))
				device["wiring"] = {key: value for key, value in device["wiring"].items() if key in {"board", "control_wire", "control_connection", "driver_transistor"}}
				device["physical"] = {"notes": "No load is fitted. The ROM's own output table has no device here, its coil test steps over the address, and the location drawing prints no such number."
					+ (" The coil chart leaves the function blank but repeats the supply and #89 bulb cells of the flasher rows around it (ORG, J6-P10, 20V, 165-5000-89)." if address == 20 else " The coil chart prints only the control wire, pin and transistor.")
					+ ("" if address == 30 else " The wording of the ID is historical.")}
			if address in FLASHERS:
				device.update(label=FLASHERS[address][0], provenance=provenance(MANUAL_SOURCE, RUNTIME_SOURCE, ROM_SOURCE, PRO_VPX_TABLE_SOURCE))
				device["physical"] = {"part_number": "165-5032-00" if address == 27 else "165-5000-89"}
			device["provenance"] = provenance(*device["provenance"]["source_refs"], MANUAL_SOURCE, BOARD_SOURCE, BULLETIN_SOURCE)
			if address in PRINTED_GROUP_2_PINS:
				_note(device, f"The coil chart prints control pin J8-P{PRINTED_GROUP_2_PINS[address]}, a repeat of group 1. The schematic of the Pro's board 520-5249-00 has {BOARD_PINS[address]} for Q{address}.")
			if address in audit and audit[address]["comparison_note"]:
				_note(device, f"The chart prints power {audit[address]['pro_chart_power_cell']} and control {audit[address]['pro_chart_control_wire']}; the ROM's coil test names {audit[address]['rom_power_wire']} and {audit[address]['rom_control_wire']}. The record follows the chart.")


def place(definition: dict[str, Any], placed_rows: list[dict[str, Any]]) -> None:
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in placed_rows:
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for kind in ("inputs", "outputs"):
		for device in definition[kind]:
			group = device["binding"]["group"]
			key = (GROUPS.get(group, group), device["binding"]["device"])
			if key in placed:
				if device["availability"] == "unused":
					raise RuntimeError(f"{device['id']}: an unused device has no placement")
				device["spatial"] = {"status": "observed" if any(r["status"] == "observed" for r in placed[key]) else "validated", "placements": [{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": provenance(*r["source_refs"], status=r["status"])} for r in placed[key]]}
				if device["kind"] in {"lamp", "flasher", "gi"}:
					device.setdefault("physical", {})["quantity"] = len(placed[key]) + (COIN_DOOR_GI if key == ("gi", 0) else 0)
			else:
				if key in OUTPUT_CABINET_ROLES:
					device["roles"] = [OUTPUT_CABINET_ROLES[key]]
				if key in {("lamp", 1), ("lamp", 2)}:
					device["physical"]["quantity"] = 1
				if group == "pinmame.input.dip":
					reason, refs = "dip_switch", [MANUAL_SOURCE]
				elif device["kind"] == "virtual":
					reason, refs = "virtual", [CORE_SOURCE]
				elif device["availability"] == "unused":
					in_rom = key[0] == "solenoid" or key[0] == "switch" and 1 <= key[1] <= 64
					reason, refs = "unused", [MANUAL_SOURCE, *([ROM_SOURCE] if in_rom else [])]
				elif any(role.startswith(("cabinet.", "service.")) or role.endswith(".button") for role in device.get("roles", [])):
					reason, refs = "cabinet_or_service", [MANUAL_SOURCE, *([CABINET_SOURCE] if key in {("lamp", 1), ("lamp", 2), ("switch", 15), ("switch", 16)} else [])]
				else:
					raise RuntimeError(f"{device['id']} has no spatial disposition")
				device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}
			if key in NOTES:
				_note(device, NOTES[key])
	for display in definition["displays"]:
		display["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance(CORE_SOURCE, CABINET_SOURCE)}


def excerpt(root: Path, name: str, locator: str) -> dict[str, Any]:
	path = EXCERPTS / f"{name}.md"
	out = {"id": f"excerpt.x-men-pro.{name.removeprefix('pro-')}", "locator": locator, "path": path.as_posix(), "sha256": sha(root / path), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True}
	if name == "pro-cabinet-fitment":
		image = EXCERPTS / "pro-cabinet-buttons.webp"
		if sha(root / image) != CABINET_CROP_SHA:
			raise RuntimeError("the crop of the cabinet photograph changed")
		out.update(image=image.as_posix(), image_sha256=CABINET_CROP_SHA, image_derivation="Crop (420, 1000, 650, 1380) of the 1275x1650 photograph on page 1 of the flyer, SHA-256 0334a7f5b3e041273d4499fa92f15bd866ef04da3097425ced4d4dc237b720b2; not resized. Pillow 12.3.0, converted to grey, WebP quality 80, method 6.")
	return out


def add_sources(definition: dict[str, Any], root: Path) -> None:
	seed, closed = read_seed(root, REGISTER), {"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed"}
	by_id = {source["id"]: source for source in definition["sources"]}
	by_id[PRO_VPX_SOURCE]["known_working"] = False
	by_id[PRO_VPX_SOURCE]["locator"] += ". Its header says that the table is not verified yet, so it only corroborates."
	by_id[PRO_VPX_TABLE_SOURCE]["locator"] = (
		"The Pro table and its script: controller callbacks, ball routing and mechanisms. external:pinmame-vpx-sources/stern/x-men-pro-2012/source/XMen FS (physmod5).zip -> XMen FS (physmod5)/XMen FS  (physmod5).vpt; "
		"archive SHA-256 6f5eae417c894af5947a819448f45616cb2348a1cfdca5cff544e6bdcda439fb; embedded script SHA-256 90cd88f121798f7c91ba738713c2aae99784751637380beb864ee3e2bcde25cb. vpxtool git:v0.33.3 reads its bounds, 959 by 2162, but fails on its images; the geometry comes from the raw streams.")
	by_id[MANUAL_HIRES_SOURCE]["excerpts"] = [*by_id[MANUAL_HIRES_SOURCE]["excerpts"], {"id": "excerpt.x-men.back-panel-assembly", "locator": "PDF page 34 (printed b36), BACK PANEL ASSEMBLY, LE 500-7233-01", "path": BACK_PANEL_EXCERPT.as_posix(), "sha256": sha(root / BACK_PANEL_EXCERPT), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True}]
	definition["sources"] += [
		{"id": MANUAL_SOURCE, "kind": "manual", "uri": "https://o.pinside.com/5/7c/97/57c9760c4ee131cc69cafd7cb89f8be26535b327.pdf", "sha256": MANUAL_SHA, "original_filename": "Stern_2012_X-Men_Pro.pdf", "acquired_at": "2026-11-06T21:05:16.571Z",
			"locator": f"The Pro's own service book, 38 pages, scanned by an owner (https://pinside.com/pinball/forum/topic/x-men#post-2591274). It holds the Pro's switch, coil and lamp charts and their three location drawings. Retained as external:pinmame-manuals/{MANUAL_FILE}.", "attribution": "Stern Pinball; scan by redundor / Pinside", **closed,
			"excerpts": [excerpt(root, "pro-switches", "PDF page 13 (printed 11), Switch Matrix Grid #1-#64 and Dedicated Switches"), excerpt(root, "pro-switches-locations", "PDF page 14 (printed 12), switch locations"), excerpt(root, "pro-coils", "PDF page 16 (printed 14), Coils Detailed Chart Table"), excerpt(root, "pro-coils-locations", "PDF page 17 (printed 15), coil and flasher locations"), excerpt(root, "pro-lamps", "PDF page 19 (printed 17), Lamp Matrix Grid #1-#80"), excerpt(root, "pro-lamps-locations", "PDF page 20 (printed 18), lamp locations")]},
		{"id": RUNTIME_SOURCE, "kind": "service_diagnostic", "uri": f"external:pinmame-review-artifacts/{SERVICE_RUNS}", "sha256": PINS[READINGS], "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
			"locator": f"The V1.51 ROM's Single Lamp Test over lamps 1-80 and its Coil Test. {READINGS.as_posix()} pairs each displayed name with the public output that changed.", "license": "NOASSERTION", "attribution": "Stern's firmware, run locally; only readings and digests are committed",
			"excerpts": [excerpt(root, "service-tests", "The two service tests and how they were read"), excerpt(root, "pro-coil-wiring-audit", "Wire colours of the 28 Coil Test screens beside the coil chart")]},
		{"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": f"repo:{ROM_NAMES.as_posix()}", "sha256": PINS[ROM_NAMES], "revision": rom_names.ROM_SHA256,
			"locator": "The V1.51 ROM's own tables of output and switch names, read with tools/xmen_pro_rom_names.py. They mark outputs 19, 20, 23 and 30 as no device.", "license": "NOASSERTION", "attribution": "Stern's firmware; only names, counts and offsets are committed",
			"excerpts": [excerpt(root, "pro-rom-names", "Output table at 0xd8320 and 0xd8680, switch table at 0xebf14")]},
		{"id": GEOMETRY_SOURCE, "kind": "human_review", "uri": f"external:pinmame-vpx-sources/{RAW_STREAMS}", "sha256": geometry.RAW_MANIFEST_SHA256,
			"locator": f"Centres and drag points of the Pro table's objects, read from its raw streams with tools/xmen_pro_vpt_geometry.py into {OBJECTS.as_posix()}. They are the frame and the controls of the position register.", "license": "NOASSERTION", "attribution": "85vett and the table's credited authors",
			"excerpts": [excerpt(root, "geometry-method", "How the objects are read, and how the script binds them")]},
		{"id": OWNER_SOURCE, "kind": "human_review", "uri": "https://docs.google.com/spreadsheets/d/1T0hKz5FzJRvHd7AjFHOp3T-z_8kowrf2dTbWm7i5dwU/edit", "sha256": "d2f9bfb5125223a1508a0e7f3cbac7bec412da7ea9f60a96f0b55b780cc4bb16",
			"locator": "An owner's list of all bulbs of a Pro by area and base, made for a change to LEDs.", "attribution": "redundor / Pinside", **closed, "excerpts": [excerpt(root, "pro-general-illumination", "The list's general illumination rows beside the sockets of the three location drawings")]},
		{"id": MAGNETO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/x-men/page/246#post-6671751", "locator": "An owner who took the Magneto figure of a Pro apart says that flasher 31 is inside it and that one more flasher stands on each side of the lock entry.", "attribution": "D0N / Pinside", "license": "NOASSERTION", "rights": "Rights not asserted; short quotation",
			"excerpts": [excerpt(root, "pro-magneto-hardware", "The post's passage about the flashers, and a second owner's bulb types")]},
		{"id": CABINET_SOURCE, "kind": "manual", "uri": "https://pinball-universe.de/mediafiles/pdf/stern-pinball/x-men/x-men-pro-flyer.pdf", "sha256": "120eba395dd40cbb3a1eab3f5a9472e2720e61fdc709c33f23569fd42a113c16", "original_filename": "pro-flyer.pdf",
			"locator": "Page 1 of the Pro's flyer: the cabinet front with a green Start button and a black plug below it, and the lit display in the speaker panel.", "attribution": "Stern Pinball", **closed, "excerpts": [excerpt(root, "pro-cabinet-fitment", "Page 1, the buttons beside the coin door and the display")]},
		{"id": BOARD_SOURCE, "kind": "manual", "uri": "https://sternpinball.com/wp-content/uploads/2018/11/Batman_TDK_Manual.pdf", "sha256": BOARD_SHA, "original_filename": "Batman_TDK_Manual.pdf", "acquired_at": "2026-11-07T01:38:32.536819+00:00",
			"locator": f"PDF pages 136, 137 and 142: schematic and layout of I/O Power Driver 520-5249-00. Used only for the pins on the board itself, not for a harness or a load. Retained as external:pinmame-manuals/{MANUAL_FOLDER}/stern-sam-board/Batman_TDK_Manual.pdf.", "attribution": "Stern Pinball", **closed, "excerpts": [excerpt(root, "pro-sam-board-connectors", "Output header pins of Q1-Q32")]},
		{"id": BULLETIN_SOURCE, "kind": "service_bulletin", "uri": "https://sternpinball.com/wp-content/uploads/2018/10/sb178.pdf", "sha256": BULLETIN_SHA, "original_filename": "sb178.pdf", "acquired_at": "2026-11-07T01:20:26.238568+00:00",
			"locator": f"Service Bulletin 178, board type table: X-MEN has board 520-5249-00, X-MEN (L/E) 520-5317-00. Retained as external:pinmame-manuals/{MANUAL_FOLDER}/stern-sam-board/sb178.pdf.", "attribution": "Stern Pinball", **closed, "excerpts": [excerpt(root, "sb178-board-type-table", "Pages 1-2, the whole Board Type Table")]},
	]
	by_id[MANUAL_HIRES_SOURCE]["excerpts"].append({"id": "excerpt.x-men-le.assemblies", "locator": "PDF pages 8-37 and 112-115, assemblies and relays", "path": ASSEMBLIES_EXCERPT.as_posix(), "sha256": sha(root / ASSEMBLIES_EXCERPT), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True})
	board, under = seed["pages"]["board"]["image"], seed["limited_edition_picture"]
	definition["sources"] += [
		{"id": BOARD_PICTURE, "kind": "human_review", "uri": f"external:pinmame-vpx-sources/{board['path']}", "sha256": board["sha256"], "original_filename": Path(board["path"]).name,
			"locator": f"The Pro table's own playfield picture, 1024 by 2048, byte for byte the retained stream {BOARD_PICTURE_STREAM}. It is a straight view of a bare Pro board: its sockets, lock posts, slingshots and targets show as holes with a rim of bare wood. The table's author darkened it and drew a lit bulb over most of the general illumination holes, whose rims stay visible.", "attribution": "85vett and the table's credited authors", **closed},
		{"id": under["id"], "kind": "human_review", "uri": under["url"], "acquired_at": under["acquired_at"], "sha256": under["sha256"], "original_filename": Path(under["file"]).name,
			"locator": f"Photograph of the underside of a Limited Edition. Both editions' coil charts name the same eject coil, 090-5001-ND; the picture shows the plate it is mounted on. Shown on {under['page']}. Retained as external:pinmame-review-artifacts/{seed['pages']['underside']['image']['path']}.", "attribution": "Pinside member", **closed},
	]
	panel = read_seed(root, PANEL)
	for source_id, folder, picture in [(source_id, part["retained_evidence"]["directory"], picture) for part in (seed, panel) for source_id, picture in part["pictures"].items()]:
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": picture["url"], "acquired_at": picture["acquired_at"], "sha256": picture["sha256"], "original_filename": Path(picture["file"]).name,
			"locator": f"Photograph of a Pro: {picture['shows']}. Shown on {picture['page']}. Retained as external:pinmame-review-artifacts/{folder}/{picture['file']}.", "attribution": "Michael Minn" if source_id == PANEL_PHOTO else "Pinside member", **closed})


def definition(root: Path = ROOT) -> dict[str, Any]:
	out = copy.deepcopy(build_pro())
	out["schema_version"] = 2
	out["machine"]["playfield"] = {"width": BOARD[0], "height": BOARD[1], "units": "vpx", "provenance": provenance(GEOMETRY_SOURCE)}
	out["coverage"]["status"], out["coverage"]["missing"] = "partial", ["spatial_placement"]
	out["coverage"]["dimensions"]["spatial_placement"] = "observed"
	add_sources(out, root)
	correct_inventory(out, root)
	place(out, rows(out, positions(root)["positions"]))
	trough = next(m for m in out["mechanisms"] if m["id"] == "mechanism.trough")
	trough["behavior"] = "Four balls rest in line, the first on the up-kicker at opto 21 and the others on microswitches 20, 19 and 18. Output 1 lifts the first ball into the shooter lane; opto 22, stacked above 21, sees a ball that is on its way out or stuck. At power-on with all balls home, 18-21 are closed and 22 is clear."
	for mechanism in out["mechanisms"]:
		mechanism["provenance"]["source_refs"].append(MANUAL_SOURCE)
	return out


def report(built: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed, known, panel = read_seed(root, REGISTER), positions(root), read_seed(root, PANEL)
	measured_panel = back_panel(panel)
	placed = rows(built, known["positions"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "status": "partial", "definition_sha256": content_sha256(built),
		"promotion_decision": "Partial: the twelve bulbs of the back panel are observed, because no second source settles where they are. Every other playfield device has a validated placement measured on the service book's drawing, the picture of the bare board or photographs. The checks of each position name what confirms it; single_drawing lists the few that rest on one drawing alone.",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the bounds of the Pro table, to three decimals",
		"frame": "The board of the Pro table, 959 by 2162, is the frame. Its inserts, slots, posts, pivots and corners are the controls that fit the three location drawings of the Pro's service book. The three pages print one drawing: fitted to each other, their reads of the same parts differ by a median of .0011 to .0013. So a check on another page only catches a wrong read and does not confirm a place. The table's picture of the bare board shares the frame. Every position is measured on a drawing, on that picture or on photographs, never copied from the table.",
		"register": {"seed": REGISTER.as_posix(), "sha256": PINS[REGISTER], "table_objects": OBJECTS.as_posix(), "limit": seed["limit"], "pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], **values} for key, values in known["register"]["pages"].items()}},
		"retained_evidence": seed["retained_evidence"], "board_evidence": seed["board_evidence"], "read_by": seed["read_by"],
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())},
		"printed_numbers": {"use": f"The numbers name the parts. They stand beside them, so they confirm which part is meant, not where it is. A number farther than {seed['callout_limit']} from its part needs a reason.", "offsets": known["callouts"]},
		"single_drawing": {"meaning": "These positions rest on one drawing alone, the service book's. It draws the part itself, and its controls enclose it. No table object, hole of the bare board or photograph confirms them.", **single_drawing(known["positions"]),
			"tried": "Two photographs of Limited Edition undersides show both slingshot coils and the diverter near the places the drawing gives. The coils stand off the board and shift with the camera, by up to .030, and wires hide the diverter's lever, so none of them is counted. The launcher lies outside the parts that fit those photographs."},
		"back_panel": {"seed": PANEL.as_posix(), "sha256": PINS[PANEL], "retained_evidence": panel["retained_evidence"], "read_by": panel["read_by"],
			"places": "Only the Limited Edition's drawing shows all twelve sockets. Its wooden panel is not as wide as the board, so shares of the panel are no places on the board; earlier versions of this record took them for that and were up to .076 out. Photographs of one Pro now give the places of two screws of the printed sheet, and the drawing the rest. The right screw lies beyond the inserts of those photographs and only serves as a check.",
			"agreement_limit": PANEL_AGREEMENT, "depth_limit": photo_cameras.PANEL_DEPTH, **{key: value for key, value in measured_panel.items() if key != "places"},
			"decision": "Three photographs of a second Pro show the lit bulbs, each bulb but the second on two of them. The rule asks that they put a bulb within agreement_limit of the drawing along the panel, and within depth_limit of the panel, for every lens that their controls allow. farthest_along and depth say how far they can be off, with each read moved by one pixel. Along the panel the first, the third and the fourth bulb agree with the drawing, the fifth and the sixth do not for every lens. None of the five keeps to the panel. The photographs look at it from nearly the same height, so they do not measure the depth, and all six stay observed. The six hanging bulbs are hidden by the printed sheet on every photograph.",
			"resolution_path": "Two or three photographs of one lit Pro that show the whole back panel and the inserts from clearly different heights, or a ruler laid along the panel with the bulbs and the cabinet's sides in view. For the six hanging bulbs, the same from behind the panel."},
		"placements": placed, "placement_count": len(placed), "placed_devices": dict(sorted(Counter(group for group, _ in plan()).items())),
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in built[kind] if d["spatial"]["status"] == "not_applicable"},
		"general_illumination": {"areas": {area: len(names) for area, names in GI_AREAS.items()}, "coin_door_not_placed": COIN_DOOR_GI,
			"basis": "The sockets were listed on each of the three drawings by a reader without table data, and the numbered lamps and flashers taken out. An owner's bulb list by area gives the same counts except by the HELLFIRE targets, where it has four. All three drawings show three sockets there and a photograph of a Pro without its plastics shows a plain hole in the fourth place, so three are recorded.",
			"beast_second": "The two sockets by the BEAST insert overlap on the drawings. The second shows part of its ring and is measured as the centre of a ring of the same size."},
		"raised_parts": "The spotlight, the scoop's bulb, the Wolverine figure and the Magneto figure stand above the board, so a flat fit would shift them. Each photograph's camera is fitted to the inserts it shows, and a part lies where the sight lines meet. Twelve parts that the drawings also show, among them all four domes and both spotlights behind the slingshots, come out within the register's limit by the same method, and leaving any one photograph out moves no result by more than .01.",
		"observations": [
			"Targets 7 and 8 were first read on the feet of their brackets under the printed strip, .037 too far to the left. They are now read on the contacts behind the targets' faces, like targets 1 and 2. The table's objects and the opening of the board agree with that.",
			"Lamp 3 is the one insert that the drawings misplace: they put SHOOT AGAIN .02 in front of the insert of the board. The Limited Edition's drawings and board show the same difference.",
			"The table draws the Magneto figure as a flat picture whose foot is at (.544, .226), .055 from the triangulated figure. The photographs decide.",
			"The box 31 on the coil drawing has no pointer and stands behind the figure, near the rear edge.",
			"The back panel drawing is the Limited Edition's. A factory photograph of the Pro's own panel, scaled only by the window in it, shows both ends, the six sockets and the six hanging bulbs at the same shares of the panel within the limit. So the two panels are alike; the photograph gives no place on the board.",
			"Three trough places are projections from the exit, whose own place is measured.",
			"Lamp 31 and flasher 21 are two bulbs under one insert, as are lamp 16 and flasher 25; the drawings show both sockets. For the flashers the insert of the bare board is the check, so it is good to the size of the insert.",
		],
		"unresolved": ["The six general illumination bulbs and the six flasher bulbs (outputs 28 and 29) of the back panel: see back_panel."],
	}


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	built = definition(root)
	return {DEFINITION: canonical_bytes(built), REPORT: canonical_bytes(report(built, root)), KNOWLEDGE: (PRO_KNOWLEDGE.rstrip() + "\n").encode("utf-8")}


def configured_root(name: str) -> Path | None:
	return Path(os.environ[name]) if os.environ.get(name) else None


def verify_service_runs(root: Path, session: Path) -> None:
	"""The two service tests again from their retained runs: each displayed name beside the output that changed."""
	readings, wiring = read_seed(root, READINGS), read_seed(root, COIL_WIRING)
	frames = {row["address"]: row for row in readings["runs"]["coil"]["readings"]}
	for row in wiring["readings"]:
		if any(row[key] != frames[row["address"]][key] for key in ("artifact", "artifact_sha256", "pixel_sha256")):
			raise RuntimeError(f"coil {row['address']}: its wire colours were read from another frame")

	def run_of(bundle: dict[str, Any]) -> dict[str, Any]:
		if sha(session / bundle["path"]) != bundle["sha256"]:
			raise RuntimeError(f"service run changed: {bundle['path']}")
		run = load_json(session / bundle["path"])
		if run["failure"] or run["game"] != GAME or run["library_sha256"] != readings["library_sha256"]:
			raise RuntimeError(f"wrong or failed service run: {bundle['path']}")
		return run

	for bundle in readings["checkpoint_repeats"].values():
		run = run_of(bundle)
		matched = [step["matched_text"] for step in run["steps"] if step["type"] == "pulse_until_display"]
		if sha(root / bundle["scenario"]) != bundle["scenario_sha256"] or len(run["steps"]) != bundle["steps"] or len(run["snapshots"]) != bundle["snapshots"] or matched != bundle["checkpoints"]:
			raise RuntimeError(f"the repeat does not follow its scenario: {bundle['path']}")
	for kind, bundle in readings["runs"].items():
		run = run_of(bundle)
		snapshots, steps = ({row["label"]: row for row in run[key]} for key in ("snapshots", "steps"))
		for record in bundle["readings"]:
			if snapshots[record["snapshot_label"]]["displays"][0]["pixel_sha256"] != record["pixel_sha256"] or sha(session / record["artifact"]) != record["artifact_sha256"]:
				raise RuntimeError(f"{kind} {record['address']}: its frame changed")
			seen = {row["number"] for row in steps[record["snapshot_label"]]["transitions"]["lamps" if kind == "lamp" else "solenoids"] if any(row["states"])}
			# The optional coil 24 is named but switches nothing.
			if record["address"] not in seen and record["address"] != 24:
				raise RuntimeError(f"{kind} {record['address']}: no output changed with its name")


def verify_external(root: Path, configured_root: Callable[[str], Path | None] = configured_root) -> None:
	"""Read the retained sources again that the configured roots hold."""
	seed, panel = read_seed(root, REGISTER), read_seed(root, PANEL)
	pictures = [part["image"] for group in (seed["pages"], seed["photographs"], seed["back_panel"], panel["photos"], {"drawing": panel["drawing"]}) for part in group.values()]
	if (tables := configured_root("PINMAME_VPX_SOURCES_ROOT")) is not None:
		if sha(tables / VPX_FOLDER / "source/XMen FS (physmod5)/XMen FS  (physmod5).vpt") != geometry.SOURCE_SHA256:
			raise RuntimeError("the Pro table changed")
		objects = read_seed(root, OBJECTS)
		found = geometry.recover(tables / RAW_STREAMS)
		names = {item["name"] for item in objects["items"]}
		found["extracted_item_count"], found["items"] = len(found["items"]), [item for item in found["items"] if item.get("name") in names]
		if found != objects:
			raise RuntimeError("the table's streams give other objects than the seed")
		board = (tables / seed["pages"]["board"]["image"]["path"]).read_bytes()
		if hashlib.sha256(board).hexdigest() != seed["pages"]["board"]["image"]["sha256"] or board not in (tables / RAW_STREAMS / BOARD_PICTURE_STREAM).read_bytes():
			raise RuntimeError("the picture of the bare board changed")
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		for path, digest in {MANUAL_FILE: MANUAL_SHA, f"{MANUAL_FOLDER}/stern-sam-board/Batman_TDK_Manual.pdf": BOARD_SHA, f"{MANUAL_FOLDER}/stern-sam-board/sb178.pdf": BULLETIN_SHA, **{image["path"]: image["sha256"] for image in pictures if image["root"] == "manuals"}}.items():
			if sha(manuals / path) != digest:
				raise RuntimeError(f"retained manual changed: {path}")
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		kept = seed["retained_evidence"]
		if check_manifest(review / kept["directory"], GAME) != kept["manifest_sha256"]:
			raise RuntimeError("retained pictures or reads changed")
		if check_manifest(review / seed["board_evidence"]["directory"], GAME) != seed["board_evidence"]["manifest_sha256"]:
			raise RuntimeError("retained reads of the bare board changed")
		if check_manifest(review / panel["retained_evidence"]["directory"], GAME) != panel["retained_evidence"]["manifest_sha256"]:
			raise RuntimeError("retained photographs or reads of the back panel changed")
		for path, digest in [*((image["path"], image["sha256"]) for image in pictures if image["root"] == "review"), *((f"{kept['directory']}/{picture['file']}", picture["sha256"]) for picture in seed["pictures"].values())]:
			if sha(review / path) != digest:
				raise RuntimeError(f"retained picture changed: {path}")
		verify_service_runs(root, review / SERVICE_RUNS)
	if (library := configured_root("PINMAME_ROM_LIBRARY_ROOT")) is not None:
		if rom_names.read(rom_names.rom_image(library)) != read_seed(root, ROM_NAMES):
			raise RuntimeError("the ROM's name tables differ from the seed")


def generate(root: Path = ROOT) -> None:
	"""Write the artifacts under ``root``; the seeds and excerpts are always this repository's."""
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"refusing to write while an author-ready record exists: {AUTHOR_READY}")
	built = artifacts()
	stale = [path.as_posix() for path, data in built.items() if (root / path).is_file() and (root / path).read_bytes() != data]
	if stale:
		raise RuntimeError(f"refusing to overwrite artifacts that differ from this curator: {stale}")
	for path, data in built.items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(data)


def check(root: Path = ROOT) -> None:
	stale = [path.as_posix() for path, data in artifacts(root).items() if not (root / path).is_file() or (root / path).read_bytes() != data]
	if stale or (root / AUTHOR_READY).exists():
		raise SystemExit(f"X-Men Pro artifacts differ from their curator: {stale or AUTHOR_READY.as_posix()}")


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the committed artifacts instead of writing them")
	checking = parser.parse_args().check
	verify_external(ROOT)
	if checking:
		check()
		print("X-Men Pro artifacts are current")
	else:
		generate()
		print(f"wrote {DEFINITION.as_posix()}")

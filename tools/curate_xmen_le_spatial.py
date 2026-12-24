"""Complete the X-Men Limited Edition from its own manual, ROM tables, table geometry and photographs.

``curate_xmen.build_le`` supplies the inventory. This module corrects it from the Limited Edition's own
charts and places every playfield device. The register seed
``tools/seeds/stern/x-men-limited-edition-2012-photo-register.json`` fits the manual's drawings to the board
of the Limited Edition table and measures each part on them. The drawings are one drawing printed several times, so the
checks that count are a scan of a bare Limited Edition board, the table's objects, and photographs. The record stays
partial while the two outputs of the disc flashers are not told apart and no second source settles the bulbs of the
back panel. ``--check`` compares the committed
artifacts with what this module builds.
"""

from __future__ import annotations

import argparse
import copy
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import curate_xmen_pro_spatial as pro  # noqa: E402
import playfield_register as register  # noqa: E402
import xmen_le_rom_names as rom_names  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from curate_xmen import CABINET_INPUT_ROLES, CORE_SOURCE, LE_KNOWLEDGE, LE_VPX_SOURCE, MANUAL_HIRES_SOURCE, build_le  # noqa: E402
from curate_xmen_pro_spatial import _note, callouts, configured_root, openings, provenance, raised, sha  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, load_json  # noqa: E402

MACHINE_ID = "stern.x-men-limited-edition.2012"
GAME = "xmn_151h"
DEFINITION = Path("machines/partial/stern/x-men-limited-edition-2012.json")
AUTHOR_READY = Path("machines/author-ready/stern/x-men-limited-edition-2012.json")
LEGACY = Path("machines/partial/stern/x-men-le-2012.json")
REPORT = Path("reports/spatial/stern/x-men-limited-edition-2012.json")
KNOWLEDGE = Path("knowledge/stern/x-men-limited-edition-2012.md")
EXCERPTS = Path("evidence/excerpts/stern.x-men-pro-limited-edition.2012")
BULLETIN_EXCERPT = Path("evidence/excerpts/stern.x-men-pro.2012/sb178-board-type-table.md")
SEEDS = Path("tools/seeds/stern")
REGISTER = SEEDS / "x-men-limited-edition-2012-photo-register.json"
OBJECTS = SEEDS / "x-men-limited-edition-2012-table-objects.json"
ROM_NAMES = SEEDS / "x-men-limited-edition-2012-rom-names.json"
PINS = {
	REGISTER: "472ef0c58b528d17be78772ab46ce6be4b7113566e4b522bff424fa559f44de5",
	OBJECTS: "9cadccc83c4dca8895355d21f9bce2944d48c9a535f6e5305691f09d1ef6f8d5",
	ROM_NAMES: "1d7f66bfeadaed60423f3f70c396f051c2879dbee04f19418dc5d4155e9960be",
}
MANUAL_FILE = "by-machine/stern.x-men-pro-limited-edition.2012/primetime-amusements/XMenManual_042214-high-resolution.pdf"
MANUAL_SHA = "d793836fefab6c0de53463943e36245c7ed800d5ca86675e3c2b2f46df693643"
VPX_FOLDER = "stern/x-men-limited-edition-2012"
CHASE_RUN = "runs/disc-flashers.json"

MANUAL_SOURCE = MANUAL_HIRES_SOURCE
SCRIPT_SOURCE = LE_VPX_SOURCE
TABLE_SOURCE = "vpx-table.x-men-le-vpw-1.0"
ROM_SOURCE = "rom.x-men-le-151.names"
CHASE_SOURCE = "runtime.x-men-le.disc-flashers"
VIDEO_SOURCE = "video.x-men-le.tournament-play"
BOARD_PICTURE = "photo.x-men-le.bare-board"
BULLETIN_SOURCE = "manufacturer.sam.service-bulletin-178"
PHOTO = "photo.x-men-le."
DISC_PHOTOS = (f"{PHOTO}219568-25", f"{PHOTO}226808-10")
MEASURED = (MANUAL_SOURCE, TABLE_SOURCE)
GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "solenoid", "pinmame.output.lamp": "lamp", "pinmame.output.gi": "gi"}
BOARD = (952, 2115)

TABLE_SOURCE_RECORD = {
	"id": TABLE_SOURCE,
	"kind": "vpx_table",
	"known_working": True,
	"uri": "external:pinmame-vpx-sources/stern/x-men-limited-edition-2012/source/X-Men LE (Stern 2012) VPW v1.0.vpx",
	"original_filename": "X-Men LE (Stern 2012) VPW v1.0.vpx",
	"sha256": "332c0a822024e7e0701e3939bdde0c0e0e4026479ef86414f93887681b3fa22e",
	"locator": f"The Limited Edition table whose inserts, slots, posts, pivots and corners are the frame and the controls of the position register; {OBJECTS.as_posix()} holds the points used. No coordinate of the record is copied from it. Its board is 952 by 2115. vpxtool git:v0.33.3 extraction: external:pinmame-vpx-sources/stern/x-men-limited-edition-2012/extraction/VPW_v1.0.",
	"license": "NOASSERTION",
	"attribution": "VPW table authors",
	"rights": "NOASSERTION",
}
CORROBORATING_TABLE_SOURCE_RECORDS = [
	{
		"id": f"vpx-table.x-men-le-{key}",
		"kind": "vpx_table",
		"uri": f"external:pinmame-vpx-sources/stern/x-men-limited-edition-2012/source/X-Men LE (Stern 2012) {name}.vpx",
		"original_filename": f"X-Men LE (Stern 2012) {name}.vpx",
		"sha256": digest,
		"locator": f"Another Limited Edition table, read for comparison only. vpxtool git:v0.33.3 extraction: external:pinmame-vpx-sources/stern/x-men-limited-edition-2012/extraction/{name}.",
		"license": "NOASSERTION",
		"attribution": "The table's credited authors",
		"rights": "NOASSERTION",
	}
	for key, name, digest in (("v2.0.1", "v2.0.1", "5b78b36d07ed2f06c5aad360deb04c67d8f31fce9770843a178aac1bd624f5a7"), ("v2.2.7a-test", "v2.2.7a_TEST", "68a4ffd02b70cdba06377c51b6feffe6bd1b5d332917fe1fef0f89c52b0d730b"))
]

# Part numbers of the Limited Edition's own switch chart, with the construction where the part settles it.
SWITCH_PARTS: dict[int, tuple[str, str | None]] = {
	**dict.fromkeys((1, 2), ("515-7568-08", "unknown")), 4: ("180-5183-00", None), **dict.fromkeys((7, 8), ("515-7640-08", "unknown")), **dict.fromkeys((11, 13, 48, 52), ("180-5087-00", "microswitch")),
	**dict.fromkeys((12, 18, 19, 20, 34, 35, 56), ("180-5119-02", "microswitch")), **dict.fromkeys((14, 49, 53, 54), ("500-6227-04", "leaf")), **dict.fromkeys((15, 16), ("180-5174-00", "button")),
	**dict.fromkeys((21, 22), ("515-0173-00 / 515-0174-00", "opto")), 23: ("180-5157-00", None), **dict.fromkeys((24, 25, 28, 29, 33), ("500-6227-03", "leaf")), **dict.fromkeys((26, 27), ("180-5054-00", "leaf")),
	**dict.fromkeys((30, 31, 32), ("180-5015-04", "leaf")), 36: ("180-5218-00", "leaf"), **dict.fromkeys((38, 39, 40), ("500-6775-01", "opto")), **dict.fromkeys((41, 42), ("515-7581-04", "unknown")),
	47: ("180-5010-04", None), **dict.fromkeys((50, 51), ("180-5220-00", "leaf")), 55: ("180-5209-00", None),
}
COIL_PARTS = {
	**dict.fromkeys((1, 6, 9, 10, 11, 13, 14), "090-5044-ND (26-1200)"), **dict.fromkeys((2, 26), "090-5036-ND (24-940)"), **dict.fromkeys((3, 5), "090-5001-ND (23-800)"), 4: "090-5076-00 (22-600)", 7: "515-7695-00-ND (32-1800)",
	8: "502-5027-00", **dict.fromkeys((12, 15, 16), "090-5032-ND (22-1080)"), **dict.fromkeys((17, 18, 19, 20, 21, 22, 25, 28, 29, 31), "165-5000-89"), 23: "190-5004-00", 27: "041-5113-00", **dict.fromkeys((30, 32), "165-5032-00"),
	51: "090-5076-00 (22-650)", **dict.fromkeys((52, 53), "090-5030-ND (23-1100)"), **dict.fromkeys((54, 55, 56), "190-5004-00"), **dict.fromkeys((57, 58), "515-7595-00-ND"),
}
FLASHER_BULBS = {17: 2, 18: 1, 19: 2, 20: 2, 21: 1, 22: 2, 25: 1, 28: 3, 29: 3, 30: 1, 31: 2, 32: 1}
# Supply of the auxiliary outputs: wire, pin of the auxiliary board and voltage.
AUX_SUPPLY = {51: ("VIO-YEL", "J2-P8", 50), 52: ("VIO", "J2-P7", 50), 53: ("VIO", "J2-P6", 50), 54: ("BRN", "J2-P5", 20), 55: ("BRN", "J2-P4", 20), 56: ("BRN", "J2-P3", 20), 57: ("VIO", "J2-P2", 50), 58: ("VIO", "J2-P1", 50)}
PRINTED_GROUP_2_PINS = dict(zip(range(9, 17), (1, 2, 4, 5, 6, 7, 8, 9)))
GI_RELAYS = {54: "white", 55: "red", 56: "blue"}
LAMP_PARTS = {
	**dict.fromkeys(range(17, 81), "520-5307-00"), **dict.fromkeys((17, 18, 19, 49, 50, 51, 65, 66, 67), "520-6779-01"), **dict.fromkeys((45, 46, 47, 48), "520-6779-03"), **dict.fromkeys((39, 40, 41, 42, 43), "112-5024-08"), 63: "112-5033-01",
}
FITTED_AGAIN = {40: "Tournament start button", 63: "Wolverine head"}

PANEL_GI, PANEL_FLASHERS = pro.PANEL_GI, pro.PANEL_FLASHERS
ONE_DRAWING = " {} on one drawing alone: the manual's drawing shows the part itself, and no table object, hole of the bare board or photograph confirms it."
# The published suffix of each general illumination placement, and the socket of the drawings that it is.
GI_SOCKETS = {
	**{f"white.{n:02d}": name for n, name in enumerate(("gi-21", "sling-light-left-front", "gi-22", "sling-light-right-front", "gi-15", "gi-31", "gi-34", "gi-33", "gi-11", "gi-10", "gi-25", "gi-07"), 1)},
	**{f"red.{n:02d}": name for n, name in enumerate(("gi-04", "sling-light-left-rear", "sling-light-right-rear", "gi-13", "gi-17", "gi-30", "gi-05", "gi-27", "gi-12"), 1)},
	**{f"blue.{n:02d}": name for n, name in enumerate(("gi-20", "gi-23", "gi-14", "gi-18", "beast-second", "gi-29", "gi-06", "gi-09"), 1)},
	"base.01": "spot-left", "base.02": "spot-right",
	"white.13": "gi-02", "white.14": "gi-03", "white.15": "gi-28", "white.16": "gi-16", "red.10": "gi-24", "red.11": "gi-26", "base.03": "gi-01", "base.04": "gi-08", "base.05": "gi-32",
	**{f"panel.{n:02d}": name for n, name in enumerate(PANEL_GI, 1)},
}
# Reading of the bulb colours and the ROM's names; the coil drawing prints the numbers the other way round.
DISC_PAIRS = {19: {"clear.01": "disc-rear-right", "clear.02": "disc-front-left"}, 20: {"blue.01": "disc-rear-left", "blue.02": "disc-front-right"}}
DISC_CONFLICT = {
	"id": "conflict.disc-flasher-pairs",
	"path": "outputs[binding.device=19,20].spatial",
	"description": "Four flashers stand around the Magneto disc, two on output 19 and two on output 20, and the sources disagree about which two. "
		"The coil location drawing, PDF page 61, prints 19 at the rear left and the front right and 20 at the rear right and the front left. The coil chart calls 19 DISC CLEAR and 20 DISC BLUE, and the V1.51 ROM calls 19 DISC (RED) and 20 DISC (BLUE). "
		"Photographs of the undersides of two machines show a red-banded bulb at the front left and, on one of them, a blue-banded bulb at the rear left; a video of a third machine shows the front left and rear right corners light red together. If the names are right, 19 is the pair at the front left and the rear right, the opposite of the drawing. "
		"The record places the outputs by names and bulb colours. In play the ROM fires both together, except in a chase at the start of the fourth-ball multiball. "
		"Resolution path: an owner steps the coil test to output 19 and says which two corners of the disc light, or photographs the wires on the four sockets from below (19 is VIO-ORG, 20 is VIO-YEL).",
	"source_refs": [MANUAL_SOURCE, ROM_SOURCE, CHASE_SOURCE, VIDEO_SOURCE, *DISC_PHOTOS],
}

OUTPUT_CABINET_ROLES = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 39): "cabinet.start", ("lamp", 40): "cabinet.tournament"}


def plan() -> dict[tuple[str, int], dict[str, str]]:
	"""Every placed device by group and public address: placement suffix (may be empty) to position."""
	switches = {
		4: "scoop-corners", 12: "nightcrawler-left", 18: "trough-4", 19: "trough-3", 20: "trough-2", 21: "trough-exit", 22: "trough-exit", 23: "lane-slot", 30: "bumper-left", 31: "bumper-right", 32: "bumper-bottom",
		34: "iceman-left-limit", 35: "iceman-right-limit", 36: "wolverine-figure", 47: "spinner", 50: "nightcrawler-left", 51: "nightcrawler-right", 55: "vuk-opening", 56: "nightcrawler-right", 81: "pivot-right", 83: "pivot-left",
		**{n: f"target-{n}" for n in (1, 2, 7, 8, 41, 42)}, **{n: f"gate-{n}" for n in (11, 13, 48, 52)}, **{n: f"slot-{n}" for n in (14, 24, 25, 28, 29, 33, 49, 53, 54)}, **{n: f"lock-{n}" for n in (38, 39, 40)},
	}
	outputs = {
		1: "trough-exit", 2: "launch", 3: "eject-coil", 4: "magnet-magneto", 5: "vuk-opening", 6: "lock-posts", 7: "lock-posts", 9: "bumper-left", 10: "bumper-right", 11: "bumper-bottom", 12: "pivot-upper", 13: "sling-coil-left",
		14: "sling-coil-right", 15: "pivot-left", 16: "pivot-right", 18: "dome-right-rear", 21: "flash-21", 23: "relay-disc", 25: "flash-25-left", 26: "diverter", 27: "iceman-motor", 32: "figure-32",
		51: "magnet-wolverine", 52: "nightcrawler-left", 53: "nightcrawler-right", 54: "relay-44", 55: "relay-45", 56: "relay-46", 57: "nightcrawler-left", 58: "nightcrawler-right",
	}
	lamps = {41: "bumper-bottom", 42: "bumper-right", 43: "bumper-left", 59: "scoop-bulb", 63: "wolverine-figure"}
	lamps.update({n: f"lamp-{n}" for n in range(17, 81) if n not in {*lamps, 39, 40, 44, 61, 62, 64}})
	return {
		**{("switch", n): {"": name} for n, name in switches.items()},
		# The first contact keeps the placement ID that was published for the whole slingshot.
		("switch", 26): {"": "sling-left-rear", "2": "sling-left-front"}, ("switch", 27): {"": "sling-right-rear", "2": "sling-right-front"},
		**{("solenoid", n): {"": name} for n, name in outputs.items()},
		("solenoid", 17): {"1": "dome-left-rear", "2": "dome-left-front"}, **{("solenoid", n): pair for n, pair in DISC_PAIRS.items()},
		("solenoid", 22): {"f122a": "magneto-right", "f122b": "magneto-left"},
		("solenoid", 28): dict(zip(("f28a", "f28b", "f28c"), PANEL_FLASHERS[:3])), ("solenoid", 29): dict(zip(("f29a", "f29b", "f29c"), PANEL_FLASHERS[3:])),
		("solenoid", 30): {"spotlight": "spotlight-30"}, ("solenoid", 31): {"f131a": "arch-left", "f131b": "arch-right"},
		**{("lamp", n): {"": name} for n, name in lamps.items()}, ("gi", 0): dict(GI_SOCKETS),
	}


NOTES: dict[tuple[str, int], str] = {
	**{("switch", n): "A stand-up target. No page of the manual draws its contacts, so their construction is not recorded." for n in (1, 2, 41, 42)},
	**{("switch", n): "A stand-up target. No page of the manual draws its contacts, so their construction is not recorded. The placement is the block of contacts behind the target's face, over the opening of the board." for n in (7, 8)},
	("switch", 4): "The placement is the middle of the scoop's drawn opening, where the ball rests.",
	**{("switch", n): "The gate stands above the board on its ramp. Its part is a microswitch with a wire, not an opto. The placement is the middle of the gate in plan." for n in (11, 13, 48, 52)},
	**{("switch", n): "The switch closes when the figure is fully down. The placement is the middle of the opening the figure rises through." for n in (12, 56)},
	**{("switch", n): "A leaf switch behind the figure, which only a raised figure can offer to the ball. The placement is the middle of the opening the figure rises through." for n in (50, 51)},
	**{("switch", n): "Projected: the balls of the trough lie one ball diameter apart along its axis, counted from the exit." for n in (18, 19, 20)},
	("switch", 21): "The lower of two opto beams stacked at the trough's exit. It sees the ball on the up-kicker. The placement is the exit.",
	("switch", 22): "The upper of the two opto beams at the trough's exit. The placement is the exit, shared with switch 21.",
	**{("switch", n): "One contact stands behind each end of the slingshot rubber; both share this address." for n in (26, 27)},
	**{("switch", n): "The contact is in the bumper; the placement is the bumper's centre." for n in (30, 31, 32)},
	("switch", 34): "The left of the two limit switches beside the wheel of the ramp's motor, under the board. The arm on the ramp's shaft points to the rear, so it is at the left while the front end of the ramp is at the right." + ONE_DRAWING.format("This place rests"),
	("switch", 35): "The right of the two limit switches beside the wheel of the ramp's motor, under the board. The arm on the ramp's shaft points to the rear, so it is at the right while the ramp lies across the playfield." + ONE_DRAWING.format("This place rests"),
	("switch", 36): "A leaf switch that the figure works through a nylon lifter; the assembly page names part 180-5218-00, the matrix 515-7568-08. The placement is the figure's middle in plan, triangulated from photographs.",
	**{("switch", n): "The placement is where the drawn opto pair looks across the ball track." for n in (38, 39, 40)},
	("switch", 53): "A leaf rollover in the board at the open end of the lock, unlike the three opto beams behind it.",
	("switch", 55): "The placement is the opening of the up-kicker, where the ball rests.",
	**{("switch", n): "The contact is part of the flipper mechanism; the placement is the flipper's pivot." for n in (81, 83)},
	("solenoid", 1): "The placement is the trough's exit, over the coil.",
	("solenoid", 2): "The placement is the launcher drawn at the front of the shooter lane." + ONE_DRAWING.format("This place rests"),
	("solenoid", 3): "The placement is the middle of the eject's mechanism plate, which the drawing shows under the board in front of the scoop.",
	**{("solenoid", n): "The placement is the centre of the magnet's core." for n in (4, 51)},
	("solenoid", 5): "The placement is the opening of the up-kicker.",
	**{("solenoid", n): "Outputs 6 and 7 work the same pair of posts at the open end of the lock: 6 raises them, 7 releases the latch. The placement is the middle between the two posts." for n in (6, 7)},
	**{("solenoid", n): "The placement is the bumper's centre." for n in (9, 10, 11)},
	**{("solenoid", n): "The placement is the flipper's pivot." for n in (12, 15, 16)},
	**{("solenoid", n): "The placement is the coil drawn behind the slingshot." + ONE_DRAWING.format("This place rests") for n in (13, 14)},
	("solenoid", 17): "Two blue domes, each over its own bulb.",
	("solenoid", 18): "One yellow dome. The coil drawing prints the number a second time near the front of the right side; the chart, the ROM's count of one and the assembly page of the single dome speak for the rear place only.",
	("solenoid", 19): "Two of the four sockets around the disc. The chart names the pair clear, the ROM red. Which two they are is an open conflict with output 20." + ONE_DRAWING.format("The socket at the rear right rests"),
	("solenoid", 20): "Two of the four sockets around the disc. Which two they are is an open conflict with output 19." + ONE_DRAWING.format("The socket at the front right rests"),
	("solenoid", 21): "The bulb stands under the WOLVERINE insert beside the board of lamp 37.",
	("solenoid", 22): "One bulb stands on each side of the entry of Magneto's lock.",
	("solenoid", 23): "The relay closes the supply of the disc's motor. The placement is the relay under the board, in front of the disc.",
	("solenoid", 26): "The placement is the diverter's pivot." + ONE_DRAWING.format("This place rests"),
	("solenoid", 27): "The output drives the relay board of the motor, under the board at (.711, .279), which also brakes the motor at rest. The motor turns one way. The placement is the motor." + ONE_DRAWING.format("This place rests"),
	**{("solenoid", n): "Three bulbs hang behind the back panel. The placements are observed and lie on the rear edge. They come from this edition's own drawing of the panel, at the scale of two screws photographed on a Pro. No second source confirms them." for n in (28, 29)},
	("solenoid", 30): "A small spotlight on a stalk, aimed at the Magneto figure. The placement is its head in plan, triangulated from photographs. The coil drawing's box reads WOLV FLASH, but chart and ROM name the Magneto spotlight.",
	("solenoid", 31): "Two bulbs in the bottom arch, each behind a window." + ONE_DRAWING.format("Each place rests"),
	("solenoid", 32): "The bulb is inside the Magneto figure, which stands above the lock. The placement is the middle of the figure in plan, triangulated from photographs.",
	**{("solenoid", n): "The output raises the figure. The placement is the middle of its opening." for n in (52, 53)},
	**{("solenoid", n): "The output pulls the latch that holds the figure up. The placement is the middle of its opening." for n in (57, 58)},
	**{("solenoid", n): f"A relay under the board. Its normally closed contact carries the {colour} string, so the string is lit while GI is on and this output is off. The placement is the relay as two photographs of undersides show it; the number box of the coil drawing stands up to .05 to its right." for n, colour in GI_RELAYS.items()},
	("lamp", 32): "The placement is the insert on the bare board, where two undersides show its LED board. The manual's drawings put the insert .022 farther to the front.",
	("lamp", 40): "The lamp of the tournament button in the cabinet. The wording of the ID is historical.",
	**{("lamp", n): "An LED in the bumper cap; the placement is the bumper's centre." for n in (41, 42, 43)},
	("lamp", 59): "The bulb stands above the scoop and lights it. The placement is the bulb in plan, triangulated from photographs.",
	("lamp", 63): "A double LED inside the Wolverine figure. The placement is the figure's middle in plan, triangulated from photographs. The wording of the ID is historical.",
	("gi", 0): "One public address carries all strings. The placements are 40 sockets of the playfield drawings and six behind the back panel. Those six are observed and lie on the rear edge: they come from this edition's own drawing of the panel, at the scale of two screws photographed on a Pro. The words white, red and blue in the placement IDs follow the leader lines of the three G.I. maps; three sockets whose line is not clear and the two spotlights behind the slingshots have the word base. "
		"The spotlight behind the right slingshot is placed by photographs: on three Limited Editions, as in the table, it stands at the front post of the slingshot, while the manual draws it at the rear post, where the Pro has it. "
		"Bulbs in the cabinet are not counted.",
}


def read_seed(root: Path, path: Path) -> dict[str, Any]:
	if sha(root / path) != PINS[path]:
		raise RuntimeError(f"seed changed: {path.as_posix()}")
	return load_json(root / path)


def board_objects(seed: dict[str, Any]) -> dict[str, register.Point]:
	out = {name: tuple(point) for name, point in seed["objects"].items()}
	for side, x in (("left", 0.0), ("right", 1.0)):
		out[f"corner-rear-{side}"], out[f"corner-front-{side}"] = (x, 0.0), (x, 1.0)
	return out


def single_drawing(known: dict[str, dict[str, Any]]) -> dict[str, list[str]]:
	"""The playfield positions that no table object, bare board or photograph confirms."""
	published = {name for places in plan().values() for name in places.values()}
	drawn = {name: item for name, item in known.items() if name in published and not name.startswith("panel-") and not any({"object", "photograph", "photographs"} & set(check) or check.get("page") == "board" and "offset" in check for check in item["checks"]) and "photograph" not in item["basis"]}
	inside_an_opening = {name for name, item in drawn.items() if any("inside_opening" in check for check in item["checks"])}
	projected = {name for name, item in drawn.items() if item["basis"].startswith("projected")}
	# ``positions`` refuses a part that the drawing it is measured on does not enclose.
	return {"measured_inside_the_controls": sorted(set(drawn) - projected - inside_an_opening), "measured_beyond_the_controls": [], "projected": sorted(projected)}


def panel_positions(root: Path) -> dict[str, dict[str, Any]]:
	"""The twelve back panel positions: this edition's drawing at the scale of two screws photographed on a Pro."""
	places = pro.back_panel(pro.read_seed(root, pro.PANEL))["places"]
	return {name: {"x": places[name], "y": 0.0, "status": "observed", "basis": "back panel drawing, PDF page 34, at the scale of two screws photographed on a Pro, projected onto the rear edge", "checks": [], "sources": [MANUAL_SOURCE, *scale_photographs(root)]} for name in [*PANEL_GI, *PANEL_FLASHERS]}


def scale_photographs(root: Path) -> list[str]:
	"""The photographs of one Pro that show the screws of the panel's printed sheet."""
	return [f"photo.x-men-pro.{key}" for key in sorted({key for part in pro.read_seed(root, pro.PANEL)["parts"].values() for key in part["reads"]})]


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and sources; raises when any check fails."""
	seed, objects = read_seed(root, REGISTER), board_objects(read_seed(root, OBJECTS))
	measured = register.evaluate(seed, objects)
	pairs = {key: register._pairs(seed, key, objects) for key, page in seed["pages"].items() if "controls" in page}
	limit = seed["limit"]

	def read(page: str, *names: str) -> list[register.Point]:
		return register._locate(seed, pairs, page, list(names), (9.0, 9.0))[0]

	def near(name: str, here: register.Point, callout: dict[str, str], allowed: float) -> dict[str, Any]:
		offset = round(register.distance(here, read(callout["page"], callout["read"])[0]), 4)
		if offset > allowed:
			raise ValueError(f"{name}: its printed number stands {offset} away")
		return {"page": callout["page"], "callout": callout["read"].removeprefix("callout-"), "offset": offset}

	def entry(point: register.Point, basis: str, checks: list[dict[str, Any]], *sources: str) -> dict[str, Any]:
		return {"x": round(point[0], 3), "y": round(point[1], 3), "basis": basis, "checks": checks, "sources": [*MEASURED, *sources]}

	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		if item["enclosed"] == (name in seed["edge"]):
			raise ValueError(f"{name}: a position needs an edge reason exactly when no second drawing encloses it")
		if not item["enclosed"] and not register._locate(seed, pairs, item["page"], [item["read"]], (item["x"], item["y"]))[1]:
			raise ValueError(f"{name}: the drawing it is measured on does not enclose it")
		out[name] = {"x": item["x"], "y": item["y"], "basis": "scan of a bare board" if item["page"] == "board" else f"drawing, PDF {item['page'].replace('-0', ' ').replace('-', ' ')}", "checks": item["checks"], "sources": list(MEASURED)}
		if name in seed["edge"]:
			out[name]["edge"] = seed["edge"][name]
	out.update(raised(seed, objects, out, PHOTO, MEASURED))
	for name, item in seed["raised"]["positions"].items():
		if "object" in item:
			offset = round(register.distance(objects[item["object"]], (out[name]["x"], out[name]["y"])), 4)
			if offset > limit:
				raise ValueError(f"{name}: the table's object stands {offset} away")
			out[name]["checks"].append({"object": item["object"], "offset": offset})

	# The relays, on two photographs of undersides that are fitted to the measured sockets and coils.
	under, measured_parts = {"format": seed["format"], "limit": limit, **seed["underside"]}, {name: (item["x"], item["y"]) for name, item in out.items()}
	seen = register.evaluate(under, measured_parts)
	under_pairs = {key: register._pairs(under, key, measured_parts) for key in under["pages"]}
	for key, parts in under["confirmed"].items():
		for name, pixel in parts.items():
			page = {**under, "pages": {key: {**under["pages"][key], "reads": {name: {"pixel": pixel}}}}}
			(there,), enclosed = register._locate(page, under_pairs, key, [name], measured_parts[name])
			offset = round(register.distance(there, measured_parts[name]), 4)
			# The scan already places the insert in front of the last controls, so there the photograph may reach a little beyond them.
			if offset > limit or not enclosed and out[name]["basis"] != "scan of a bare board":
				raise ValueError(f"{name}: the photograph {key} does not confirm it ({offset} away)")
			out[name]["checks"].append({"photograph": key, "offset": offset, "enclosed": enclosed})
			out[name]["sources"].append(DISC_PHOTOS[list(under["pages"]).index(key)])
	for name in ("relay-44", "relay-45", "relay-46"):
		item = seen["positions"][name]
		if not item["enclosed"]:
			raise ValueError(f"{name}: a photograph does not enclose it")
		box = near(name, (item["x"], item["y"]), {"page": "page-061", "read": f"callout-{name[-2:]}"}, seed["callout_limit"])
		out[name] = entry((item["x"], item["y"]), "photograph of an underside, fitted to parts measured on the drawings", [*item["checks"], box], *DISC_PHOTOS)
	out["relay-disc"]["checks"] += [{"photograph": key, "offset": round(register.distance((item["x"], item["y"]), (out["relay-disc"]["x"], out["relay-disc"]["y"])), 4)} for key, item in seen["positions"].items() if key == "relay-disc-seen"]
	out["relay-disc"]["sources"] += DISC_PHOTOS

	rule = seed["iceman"]
	left, right, motor, relay = read(rule["page"], *rule["limits"], rule["motor"], rule["relay"])
	middle = ((left[0] + right[0]) / 2, (left[1] + right[1]) / 2)
	if register.distance(middle, motor) > limit:
		raise ValueError("the Iceman's motor does not stand between its limit switches")
	limits, coil = near("iceman limits", middle, rule["callout"], limit), near("iceman relay", relay, rule["coil_callout"], seed["callout_limit"])
	symmetry = {"of": "the middle of the two switches from the motor's shaft", "offset": round(register.distance(middle, motor), 4)}
	basis = "drawing of the underside, PDF page 42"
	out["iceman-left-limit"], out["iceman-right-limit"] = entry(left, basis, [limits, symmetry]), entry(right, basis, [limits, symmetry])
	out["iceman-motor"] = entry(motor, basis, [limits, {**coil, "of": "the motor's relay board"}])

	rule = seed["arch"]
	bulb, tab = read(rule["page"], rule["bulb"], rule["tab"])
	reads = seed["pages"][rule["page"]]["reads"]
	length, other = (math.dist(reads[a]["pixel"], reads[b]["pixel"]) for a, b in ((rule["bulb"], rule["tab"]), rule["like"]))
	if abs(length / other - 1) > rule["length_tolerance"]:
		raise ValueError("the right bulb of the arch does not stand as far from its holder as the left one")
	out["arch-right"] = entry(bulb, "drawing, PDF page 61", [{"of": "length of bulb and holder against the left bulb", "ratio": round(length / other, 3)}, near("arch-right", bulb, rule["callout"], seed["callout_limit"])])
	out["arch-right"]["edge"] = "Only page 61 shows this bulb. Its holder, which page 57 confirms, stands beside it, and the left bulb with the same holder has the same length."

	trough = seed["trough"]
	left, right = read(trough["page"], *trough["axis"])
	step = [(a - b) / p for a, b, p in zip(left, right, trough["pitch"])]
	start = (out[trough["start"]]["x"], out[trough["start"]]["y"])
	balls = [tuple(start[i] + n * step[i] / math.hypot(*step) * trough["pitch"][i] for i in (0, 1)) for n in range(4)]
	box = near("trough", tuple(sum(ball[i] for ball in balls) / 4 for i in (0, 1)), trough["callout"], seed["callout_limit"])
	for number, ball in zip((2, 3, 4), balls[1:]):
		out[f"trough-{number}"] = entry(ball, "projected along the trough's drawn axis from its exit, one ball diameter per ball", [{**box, "of": "the middle of the four balls"}])

	out.update(panel_positions(root))
	for name in {name for pair in DISC_PAIRS.values() for name in pair.values()}:
		out[name]["sources"] += DISC_PHOTOS
	for name, item in out.items():
		if not (0 <= item["x"] <= 1 and 0 <= item["y"] <= 1):
			raise ValueError(f"{name}: off the board")
	openings(seed, out)
	for name, item in out.items():
		if item["basis"] == "scan of a bare board" or any(check.get("page") == "board" for check in item["checks"]):
			item["sources"].append(BOARD_PICTURE)
		if name in seed["raised"]["agreement"]:
			item["sources"] += [f"{PHOTO}{key}" for key, photo in seed["photographs"].items() if seed["raised"]["agreement"][name][0] in photo["reads"]]
	# The spotlight behind the slingshot carries no printed number.
	numbered = {name: item for name, item in seed["raised"]["positions"].items() if "callout" in item}
	numbers = callouts({**seed, "raised": {**seed["raised"], "positions": numbered}}, pairs, out)
	return {"register": measured, "underside": seen["pages"], "positions": out, "callouts": numbers}


def rows(definition: dict[str, Any], known: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
	out = []
	by_key = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	for key, places in sorted(plan().items()):
		device = by_key[key]
		role = "sensor" if key[0] == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for suffix, name in places.items():
			item = known[name]
			out.append({"group": key[0], "address": key[1], "device_id": device["id"], "placement_id": f"{device['id']}.{role}" + (f".{suffix}" if suffix else ""), "role": role, "position": name, "x": item["x"], "y": item["y"], "status": "conflicted" if key[0] == "solenoid" and key[1] in DISC_PAIRS else item.get("status", "validated"), "source_refs": list(dict.fromkeys(item["sources"]))})
	return out


def correct_inventory(definition: dict[str, Any], root: Path) -> None:
	"""Correct the shared inventory by the Limited Edition's own charts and by the names in its ROM."""
	names = read_seed(root, ROM_NAMES)
	counts = {row["address"]: row["quantity"] for row in names["outputs"]}
	if any(counts[address] != bulbs for address, bulbs in FLASHER_BULBS.items()):
		raise ValueError("the ROM counts other bulbs than the coil chart")
	for device in definition["inputs"]:
		address = device["binding"]["device"]
		if device["binding"]["group"] != "pinmame.input.switch":
			continue
		if address in CABINET_INPUT_ROLES and device["availability"] != "unused":
			device["roles"] = [CABINET_INPUT_ROLES[address]]
		if 1 <= address <= 64:
			device["provenance"] = provenance(*device["provenance"]["source_refs"], ROM_SOURCE)
			if (names["switches"][address - 1]["name"] == "NOT USED") != (device["availability"] == "unused"):
				raise ValueError(f"switch {address}: the ROM's name table disagrees with its availability")
		if address in SWITCH_PARTS:
			part, construction = SWITCH_PARTS[address]
			device["physical"]["part_number"] = part
			if construction:
				device["physical"]["switch_type"] = construction
	for device in definition["outputs"]:
		group, address = GROUPS.get(device["binding"]["group"]), device["binding"]["device"]
		if group == "lamp":
			if address in FITTED_AGAIN:
				device.update(label=FITTED_AGAIN[address], availability="used")
			if (names["lamps"][address - 1]["name"] == "NOT USED") != (device["availability"] == "unused") and names["lamps"][address - 1]["name"]:
				raise ValueError(f"lamp {address}: the ROM's name table disagrees with its availability")
			device["provenance"] = provenance(*device["provenance"]["source_refs"], ROM_SOURCE)
			if device["availability"] == "used":
				device["physical"] = {"part_number": LAMP_PARTS[address]}
		elif group == "solenoid" and address != 33:
			device["provenance"] = provenance(*device["provenance"]["source_refs"], ROM_SOURCE)
			if address in COIL_PARTS:
				device.setdefault("physical", {})["part_number"] = COIL_PARTS[address]
			if address == 12:
				device["wiring"]["power_wire"] = "GRY-YEL"
			if address in PRINTED_GROUP_2_PINS:
				_note(device, f"The coil chart prints control pin J8-P{PRINTED_GROUP_2_PINS[address]}, a repeat of group 1; the record keeps one pin per driver.")
			if address in AUX_SUPPLY:
				wire, pin, volts = AUX_SUPPLY[address]
				device["wiring"].update(power_wire=wire, power_connection=pin, nominal_voltage_v=volts)
			if address in GI_RELAYS:
				device.update(label=f"{GI_RELAYS[address].capitalize()} GI relay", kind="relay")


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
				status = min((r["status"] for r in placed[key]), key=["conflicted", "observed", "validated"].index)
				device["spatial"] = {"status": status, "placements": [{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": provenance(*r["source_refs"], status=r["status"])} for r in placed[key]]}
				if device["kind"] in {"lamp", "flasher", "gi"}:
					device.setdefault("physical", {})["quantity"] = 2 if key == ("lamp", 63) else len(placed[key])
			else:
				if key in OUTPUT_CABINET_ROLES:
					device["roles"] = [OUTPUT_CABINET_ROLES[key]]
				if key in {("lamp", 39), ("lamp", 40)}:
					device["physical"]["quantity"] = 1
				if group == "pinmame.input.dip":
					reason, refs = "dip_switch", [MANUAL_SOURCE]
				elif device["kind"] == "virtual":
					reason, refs = "virtual", [CORE_SOURCE]
				elif device["availability"] == "unused":
					reason, refs = "unused", [MANUAL_SOURCE, *([ROM_SOURCE] if key[0] == "lamp" or key[0] == "switch" and 1 <= key[1] <= 64 else [])]
				elif any(role.startswith(("cabinet.", "service.")) or role.endswith(".button") for role in device.get("roles", [])):
					reason, refs = "cabinet_or_service", [MANUAL_SOURCE]
				else:
					raise RuntimeError(f"{device['id']} has no spatial disposition")
				device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}
			if key in NOTES:
				_note(device, NOTES[key])
	for display in definition["displays"]:
		display["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance(CORE_SOURCE, MANUAL_SOURCE)}


def correct_mechanisms(definition: dict[str, Any]) -> None:
	behavior = {
		"mechanism.trough": "Four balls rest in line, the first on the up-kicker at opto 21 and the others on microswitches 20, 19 and 18. Output 1 lifts the first ball into the shooter lane; opto 22, stacked above 21, sees a ball that is on its way out or stuck. The proven table starts with 18-21 closed.",
		"mechanism.center-lock": "Four balls stand in line behind two linked posts at the open end of the lock. Output 6 raises the posts and a latch holds them up, so the balls stay. Output 7 pulls the latch, the posts drop and the balls roll out; the proven script drops them 500 ms after output 7. Rollover 53 sees the first ball at the posts, optos 38, 39 and 40 the balls behind it.",
		"mechanism.iceman-ramp": "Output 27 works the relay board of the ramp's motor, which also brakes the motor at rest. A pin on the motor's wheel runs in a slotted arm on the ramp's shaft, so the motor turns one way and the ramp swings to and fro. Home switch 34 closes at the 14-degree endpoint, with the ramp parked along the right side; away switch 35 closes at the 60-degree endpoint; both are open in transit. "
			"The proven 8 ms simulation advances 0.16 degree per tick, reverses the next travel direction at each endpoint, and carries a ball with the rotating ramp rather than letting it fall through.",
		"mechanism.color-gi": "GI 0 is the master on/off state. Public outputs 54, 55 and 56 (physical Q44-Q46) each work a relay whose normally closed contact carries the white, red or blue string: a string is lit while GI is on and its output is off. The proven table draws each colour as 255 minus the output value while GI 0 is on; the ROM only switches these outputs fully on or off.",
		"mechanism.slingshots": "Left and right slings use output/switch pairs 13/26 and 14/27. Each sling has two contacts, one behind each end of its rubber, on the one switch address.",
	}
	for mechanism in definition["mechanisms"]:
		if mechanism["id"] in behavior:
			mechanism["behavior"] = behavior.pop(mechanism["id"])
	if behavior:
		raise RuntimeError(f"no such mechanism: {sorted(behavior)}")


def excerpt(root: Path, name: str, locator: str, path: Path | None = None) -> dict[str, Any]:
	path = path or EXCERPTS / f"{name}.md"
	return {"id": f"excerpt.x-men-le.{name.removeprefix('limited-edition-')}", "locator": locator, "path": path.as_posix(), "sha256": sha(root / path), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True}


def add_sources(definition: dict[str, Any], root: Path) -> None:
	seed, closed = read_seed(root, REGISTER), {"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed"}
	by_id = {source["id"]: source for source in definition["sources"]}
	by_id[MANUAL_SOURCE]["excerpts"] = [
		*by_id[MANUAL_SOURCE]["excerpts"],
		excerpt(root, "limited-edition-switches", "PDF page 56 (printed 4), names, parts and places of all switches"), excerpt(root, "limited-edition-coils", "PDF pages 60 and 62 (printed 8 and 10), Coils Detailed Chart Table"), excerpt(root, "limited-edition-lamps", "PDF page 58 (printed 6), Lamp Matrix Grid #1-#80"),
		excerpt(root, "limited-edition-drawings", "PDF pages 42, 57, 59 and 61, the location drawings"), excerpt(root, "limited-edition-general-illumination", "PDF pages 109-111, the leader lines of the three G.I. maps"),
		excerpt(root, "limited-edition-assemblies", "PDF pages 8-37 and 112-115, assemblies and relays"), {**excerpt(root, "back-panel-assembly", "PDF page 34 (printed b36), BACK PANEL ASSEMBLY, LE 500-7233-01"), "id": "excerpt.x-men.back-panel-assembly"},
	]
	folder = seed["retained_evidence"]["directory"]
	definition["sources"] += [
		TABLE_SOURCE_RECORD, *CORROBORATING_TABLE_SOURCE_RECORDS,
		{"id": ROM_SOURCE, "kind": "rom_static_analysis", "uri": f"repo:{ROM_NAMES.as_posix()}", "sha256": PINS[ROM_NAMES], "revision": rom_names.ROM_SHA256, "locator": "The V1.51 ROM's own tables of output, lamp and switch names, read with tools/xmen_le_rom_names.py.", "license": "NOASSERTION", "attribution": "Stern's firmware; only names, counts and offsets are committed",
			"excerpts": [excerpt(root, "limited-edition-rom-names", "Output, lamp and switch tables")]},
		{"id": CHASE_SOURCE, "kind": "runtime_scenario", "uri": f"external:pinmame-review-artifacts/{folder}/{CHASE_RUN}", "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "sha256": "7d213fd20b4aed9bdb39c0c3aa587df20cd5dc9ef97154e538f105e6b31a01b5", "locator": "A game of the V1.51 ROM up to the fourth locked ball: every flasher output with its times. 19 and 20 fire together everywhere but in the chase after the lock.", "license": "NOASSERTION", "attribution": "Stern's firmware, run locally with LibPinMAME; ROM bytes stay external",
			"excerpts": [excerpt(root, "limited-edition-disc-flashers", "The chase and all other readings of the disc flashers")]},
		{"id": VIDEO_SOURCE, "kind": "human_review", "uri": "https://www.youtube.com/watch?v=Ez545QosvUI", "acquired_at": "2026-12-24T18:00:00Z", "locator": f"Tournament play on a real Magneto Limited Edition. At 543.98 s two corners of the disc light red. Frames retained as external:pinmame-review-artifacts/{folder}/video/yt4c.jpg.", "attribution": "Wormhole Pinball / YouTube", **closed},
		{"id": BULLETIN_SOURCE, "kind": "service_bulletin", "uri": "https://sternpinball.com/wp-content/uploads/2018/10/sb178.pdf", "sha256": "9eb0e9f6eaa277a1c4f005d575b3015720f31df0fe083760bfe1b44c152cecf9", "original_filename": "sb178.pdf", "acquired_at": "2026-11-07T01:20:26.238568+00:00", "locator": "Service Bulletin 178, board type table: X-MEN (L/E) has I/O Power Driver 520-5317-00, not the Pro's 520-5249-00.", "attribution": "Stern Pinball", **closed,
			"excerpts": [excerpt(root, "sb178-board-type-table", "Pages 1-2, the whole Board Type Table", BULLETIN_EXCERPT)]},
	]
	board = seed["pages"]["board"]["image"]
	definition["sources"].append({"id": BOARD_PICTURE, "kind": "human_review", "uri": f"external:pinmame-vpx-sources/{board['path']}", "sha256": board["sha256"], "original_filename": Path(board["path"]).name,
		"locator": "The playfield picture inside the Limited Edition table v2.0.1, 1844 by 4096: a scan of a bare Limited Edition board, with the disc's hole and the two square openings of the Nightcrawlers that the Pro does not have. Every socket hole, insert and opening shows.", "attribution": "EBisLit and the table's credited authors", **closed})
	shared = pro.read_seed(root, pro.REGISTER)
	for source_id in scale_photographs(root):
		picture = shared["pictures"][source_id]
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": picture["url"], "acquired_at": picture["acquired_at"], "sha256": picture["sha256"], "original_filename": Path(picture["file"]).name,
			"locator": f"Photograph of a Pro, not of this edition: {picture['shows']}. It only gives the back panel's drawing its scale. Shown on {picture['page']}. Retained as external:pinmame-review-artifacts/{shared['retained_evidence']['directory']}/{picture['file']}.", "attribution": "Pinside member", **closed})
	for source_id, picture in seed["pictures"].items():
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": picture["url"], "acquired_at": picture["acquired_at"], "sha256": picture["sha256"], "original_filename": Path(picture["file"]).name,
			"locator": f"Photograph of a Limited Edition: {picture['shows']}. Shown on {picture['page']}. Retained as external:pinmame-review-artifacts/{folder}/{picture['file']}.", "attribution": "Pinside member", **closed})


def definition(root: Path = ROOT) -> dict[str, Any]:
	out = copy.deepcopy(build_le())
	out["schema_version"] = 2
	out["machine"]["playfield"] = {"width": BOARD[0], "height": BOARD[1], "units": "vpx", "provenance": provenance(TABLE_SOURCE)}
	add_sources(out, root)
	correct_inventory(out, root)
	correct_mechanisms(out)
	place(out, rows(out, positions(root)["positions"]))
	out["conflicts"] = [copy.deepcopy(DISC_CONFLICT)]
	out["coverage"]["status"], out["coverage"]["missing"] = "partial", ["spatial_placement", "unresolved_conflicts"]
	out["coverage"]["dimensions"]["spatial_placement"] = "conflicted"
	return out


def report(built: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed, known = read_seed(root, REGISTER), positions(root)
	panel, alike = pro.back_panel(pro.read_seed(root, pro.PANEL)), pro.same_panel(pro.read_seed(root, pro.REGISTER))
	placed = rows(built, known["positions"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "status": "partial", "definition_sha256": content_sha256(built),
		"promotion_decision": "Partial: the sources disagree about which two of the four disc flashers belong to output 19 and which to output 20, and the twelve bulbs of the back panel are observed, because no second source confirms where they are. Every other playfield device has a validated placement; single_drawing lists those that rest on one drawing alone.",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the bounds of the Limited Edition table, to three decimals",
		"frame": "The board of the Limited Edition table, 952 by 2115, is the frame. Its inserts, lights, slots, posts, pivots and corners are the controls that fit the seven drawings of the manual. The seven pages print one drawing, so a check on another page only catches a wrong read and does not confirm a place. The scan of a bare board fills the same frame: the centres of 14 round inserts on it lie within .002 of the measured lamps. Every position is measured on a drawing, on the scan or on photographs, never copied from the table.",
		"register": {"seed": REGISTER.as_posix(), "sha256": PINS[REGISTER], "table_objects": OBJECTS.as_posix(), "limit": seed["limit"], "pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], **values} for key, values in known["register"]["pages"].items()}},
		"underside_photographs": {"pages": known["underside"], "use": f"They place the three G.I. relays, whose places on the drawings are covered by their number boxes, and confirm the disc's relay, the eject plate, two of the disc's sockets and lamp 32. The two photographs are of two machines and put each of the three G.I. relays within .016 of each other; leaving a control out moves the second one's fit by up to {known['underside']['underside-226808']['leave_one_out_max']:.3f}."},
		"retained_evidence": seed["retained_evidence"], "read_by": seed["read_by"],
		"single_drawing": {"meaning": "Positions that rest on the manual's one drawing. It draws the part itself, and its controls enclose it. No table object, hole of the bare board or photograph confirms them.", **single_drawing(known["positions"]),
			"tried": "One photograph of an underside shows both slingshot coils and the ramp's motor. They stand off the board and shift with the camera, and wires hide the diverter's lever, so none of them is counted. The other half of the disc's sockets is hidden behind the disc's motor. The arch covers its two bulbs."},
		"back_panel": {"seed": pro.PANEL.as_posix(), "sha256": pro.PINS[pro.PANEL], "screws": {name: item for name, item in panel["screws"].items() if name != "panel-screw-right"}, "scale_photographs": scale_photographs(root),
			"places": f"The drawing shows this edition's own panel, but its scale on the board comes from two screws of the printed sheet on photographs of a Pro. A photograph of the Pro's bare panel puts its ends, sockets and bulbs within {max(alike.values()):.3f} of this drawing, in shares of the panel's width. That the sheet is fixed to the board at the same place on both editions is assumed and not measured. Earlier versions of this record took shares of the wooden panel for places on the board. The panel is not as wide as the board, so they were up to .076 out.",
			"decision": "Observed: one drawing with a borrowed scale. The rule for back panel parts asks for photographs of one machine and for a second source.",
			"resolution_path": "Two or three photographs of one lit Limited Edition that show the whole back panel and the inserts from clearly different heights, or a ruler laid along the panel with the bulbs and the cabinet's sides in view. For the six hanging bulbs, the same from behind the panel."},
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())},
		"printed_numbers": {"use": f"The numbers name the parts. They stand beside them, so they confirm which part is meant, not where it is. A number farther than {seed['callout_limit']} from its part needs a reason.", "offsets": known["callouts"]},
		"placements": placed, "placement_count": len(placed), "placed_devices": dict(sorted(Counter(group for group, _ in plan()).items())),
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in built[kind] if d["spatial"]["status"] == "not_applicable"},
		"raised_parts": "The spotlight, the scoop's bulb, the Wolverine figure and the Magneto figure stand above the board, so a flat fit would shift them. Each photograph's camera is fitted to the inserts it shows, and a part lies where the sight lines meet. Seven parts that the drawings also show, among them the three domes and the left spotlight, come out within the register's limit by the same method, and leaving any one photograph out moves no result by more than .01.",
		"observations": [
			"Targets 7 and 8 were first read on the feet of their brackets under the printed strip, .037 too far to the left. They are now read on the contacts behind the targets' faces, like targets 1 and 2. The contacts stand in the opening of the bare Limited Edition board.",
			"Lamp 32 is the one insert that the drawings misplace: they put SHOOT AGAIN .022 in front of the insert of the board.",
			"The drawings show the spotlight behind the right slingshot at its rear post, where the Pro has it. Three photographed Limited Editions and the table have it at the front post.",
			"The coil drawing covers the three G.I. relays with number boxes that stand up to .05 to the right of the relays; page 42 and the photographs agree on the places used.",
			"The two contacts of each Nightcrawler and its two coils are parts of one assembly under the opening its figure rises through; all four share the middle of that opening.",
			"The coil drawing prints 18 twice. Chart and ROM count one bulb, and only the rear place has a dome.",
			"The switch drawing carries a second 12 and a second 54 at places where the chart has no switch.",
			"Three trough places are projections from the exit, whose own place is measured. All four stand in the trough's opening of the bare board.",
			"The back panel's sockets and bulbs come from its drawing alone, at a scale measured on a Pro.",
		],
		"withdrawn": {"device.iceman-ramp-motor.effect.1": "stood at a table trigger of the ramp's right-hand route, not at the motor", "device.iceman-ramp-motor.effect.2": "stood at a table trigger of the ramp's far end, not at the motor"},
		"unresolved": [{"conflict": DISC_CONFLICT["id"], "devices": [d["id"] for d in built["outputs"] if d["spatial"]["status"] == "conflicted"]},
			{"places": "the twelve bulbs of the back panel, see back_panel", "devices": [d["id"] for d in built["outputs"] if d["spatial"]["status"] == "observed"]}],
	}


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	built = definition(root)
	return {DEFINITION: canonical_bytes(built), REPORT: canonical_bytes(report(built, root)), KNOWLEDGE: (LE_KNOWLEDGE.rstrip() + "\n").encode("utf-8")}


def table_objects(extraction: Path, names: list[str]) -> dict[str, list[float]]:
	"""The named objects of a vpxtool extraction as parts of the board, to six decimals."""
	out = {}
	for name in names:
		item = load_json(extraction / "gameitems" / f"{name}.json")
		item = item.get(name.split(".")[0], item)
		center = item.get("center")
		points = [center] if center else item["drag_points"]
		out[name] = [round(sum(point[axis] for point in points) / len(points) / BOARD[i], 6) for i, axis in enumerate("xy")]
	return out


def chases(run: dict[str, Any]) -> list[list[tuple[float, int]]]:
	"""The runs in which every flasher comes on alone, in the order of the addresses."""
	flashers, lit, rises = list(FLASHER_BULBS), {}, []
	flashers.remove(30)
	for event in run["events"]:
		if event["event"].startswith("solenoid") and event["number"] in flashers:
			if event["state"] and not lit.get(event["number"]):
				rises.append((event["time_s"], event["number"]))
			lit[event["number"]] = event["state"]
	windows = [rises[i:i + len(flashers)] for i in range(len(rises) - len(flashers) + 1)]
	return [w for w in windows if [n for _, n in w] == flashers and all(b[0] - a[0] > .05 for a, b in zip(w, w[1:]))]


def verify_external(root: Path, configured_root: Callable[[str], Path | None] = configured_root) -> None:
	"""Read the retained sources again that the configured roots hold."""
	seed, objects = read_seed(root, REGISTER), read_seed(root, OBJECTS)
	if (tables := configured_root("PINMAME_VPX_SOURCES_ROOT")) is not None:
		if table_objects(tables / VPX_FOLDER / "extraction/VPW_v1.0", list(objects["objects"])) != objects["objects"]:
			raise RuntimeError("the table's extraction gives other objects than the seed")
		if sha(tables / seed["pages"]["board"]["image"]["path"]) != seed["pages"]["board"]["image"]["sha256"]:
			raise RuntimeError("the picture of the bare board changed")
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		if sha(manuals / MANUAL_FILE) != MANUAL_SHA:
			raise RuntimeError("the retained manual changed")
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		kept = seed["retained_evidence"]
		if check_manifest(review / kept["directory"], GAME) != kept["manifest_sha256"]:
			raise RuntimeError("retained pictures, reads or runs changed")
		for folder in (pro.read_seed(root, path)["retained_evidence"] for path in (pro.PANEL, pro.REGISTER)):
			if check_manifest(review / folder["directory"], pro.GAME) != folder["manifest_sha256"]:
				raise RuntimeError("retained photographs or reads of the back panel changed")
		pictures = [page["image"] for group in ({key: page for key, page in seed["pages"].items() if key != "board"}, seed["photographs"], seed["underside"]["pages"]) for page in group.values()]
		for path, digest in [*((image["path"], image["sha256"]) for image in pictures), *((f"{kept['directory']}/{picture['file']}", picture["sha256"]) for picture in seed["pictures"].values())]:
			if sha(review / path) != digest:
				raise RuntimeError(f"retained picture changed: {path}")
		run = load_json(review / kept["directory"] / CHASE_RUN)
		if run["failure"] or run["game"] != GAME or len(chases(run)) != 2:
			raise RuntimeError("the retained run does not show the two chases")
	if (library := configured_root("PINMAME_ROM_LIBRARY_ROOT")) is not None:
		if rom_names.read(rom_names.rom_image(library)) != read_seed(root, ROM_NAMES):
			raise RuntimeError("the ROM's name tables differ from the seed")


def generate(root: Path = ROOT) -> None:
	"""Write the artifacts under ``root``; the seeds and excerpts are always this repository's."""
	if (root / LEGACY).exists():
		raise RuntimeError(f"refusing to write beside a second X-Men Limited Edition record: {LEGACY}")
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"refusing to write a partial beside the author-ready record: {AUTHOR_READY}")
	for path, data in artifacts().items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(data)


def check(root: Path = ROOT) -> None:
	stale = [path.as_posix() for path, data in artifacts().items() if not (root / path).is_file() or (root / path).read_bytes() != data]
	if stale or (root / AUTHOR_READY).exists():
		raise RuntimeError(f"X-Men LE generated artifact drift: {stale or AUTHOR_READY.as_posix()}")


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the committed artifacts instead of writing them")
	checking = parser.parse_args().check
	verify_external(ROOT)
	if checking:
		check()
		print("X-Men Limited Edition artifacts are current")
	else:
		generate()
		print(f"wrote {DEFINITION.as_posix()}")

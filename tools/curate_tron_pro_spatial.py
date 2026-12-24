"""Place the devices of the TRON: Legacy Pro from its own playfield scan, manual drawings and photographs.

No table of the Pro exists. The frame is the flat scan of its bare playfield, and the register seed
``tools/seeds/stern/tron-legacy-pro-2011-photo-register.json`` fits the manual's Pro location drawings, the
underside of a second bare board and two photographs to it. The camera seed beside it locates the parts above the
board from several photographs. ``--check`` compares the committed record and report with what this module builds.
"""

from __future__ import annotations

import argparse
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

import photo_cameras  # noqa: E402
import playfield_register as register  # noqa: E402
import tron_panel_stability as stability  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from curate_tron import CORE_SOURCE, MANUAL_SOURCE, PRO_KNOWLEDGE, VPX_SOURCE, build, pro_table_search  # noqa: E402
from curate_tron_le_spatial import SPATIAL_EVIDENCE_SHA256, TABLE_SOURCE, _source_record  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, load_json  # noqa: E402

MACHINE_ID = "stern.tron-legacy-pro.2011"
GAME = "trn_174"
DEFINITION = Path("machines/partial/stern/tron-legacy-pro-2011.json")
AUTHOR_READY = Path("machines/author-ready/stern/tron-legacy-pro-2011.json")
REPORT = Path("reports/spatial/stern/tron-legacy-pro-2011.json")
KNOWLEDGE = Path("knowledge/stern/tron-legacy-pro-2011.md")
REGISTER = Path("tools/seeds/stern/tron-legacy-pro-2011-photo-register.json")
REGISTER_SHA = "e74cb1b76b947a0eab5c8807360c955acd38a479ba8e30c82f39337522fd3716"
CAMERAS = Path("tools/seeds/stern/tron-legacy-pro-2011-cameras.json")
CAMERAS_SHA = "1afedd3cb852ac0ef031d578e492238cc2aaa9fc66a3b53175eead7c205e488c"
RETAINED = "by-machine/stern.tron-legacy-pro.2011"
RETAINED_SHA = "e63e913e12f39cfb9c942ae8b37f4782044a25aef7abf96f5f334b7a0119167a"
MANUAL_FILE = "by-machine/stern.tron-legacy-pro-limited-edition.2011/official-stern/Tron-Manual.pdf"
LIMITED_EDITION_TABLE = Path("evidence/vpx/tron-legacy-limited-edition-2011-v11-spatial-candidates.json")
EXCERPTS = Path("evidence/excerpts/stern.tron-legacy-pro-limited-edition.2011")

SCAN = "scan.tron-legacy-pro.bare-playfield"
PHOTO_STANDUPS = "photo.tron-legacy-pro.ipdb-9"
PHOTO_DISC = "photo.tron-legacy-pro.ipdb-10"
PHOTO_ARCADE = "photo.tron-legacy-pro.ipdb-11"
PHOTO_UNDERSIDE = "photo.tron-legacy-pro.underside"
PHOTO_PANEL = "photo.tron-legacy-pro.back-panel"
PHOTO_SIDE = "photo.tron-legacy-pro.recognizer-side"
PHOTO_FLYNN = "photo.tron-legacy-pro.flynns-plastic"
PHOTO_OWNER_REAR = "photo.tron-legacy-pro.owner-rear"
PHOTO_OWNER_WHOLE = "photo.tron-legacy-pro.owner-whole"
PHOTO_BARE_UNDERSIDE = "photo.tron-legacy.bare-underside"
OWNER_POSTS = "posts.tron-legacy-pro.recognizer-flasher"
OWNER_POSTS_SHA = "10ab934c6d070f27cbb8bea769f77db2602246b4ab10ed92b7db0ddaa425f496"
PAGE_SOURCES = {"board": SCAN, "underside": PHOTO_BARE_UNDERSIDE, "photo-disc": PHOTO_DISC, "photo-arcade": PHOTO_ARCADE, **{f"page-{n}": MANUAL_SOURCE for n in (41, 50, 52, 54)}}
CAMERA_SOURCES = {"rear": PHOTO_DISC, "middle": PHOTO_STANDUPS, "arcade": PHOTO_ARCADE, "rear-right": PHOTO_SIDE, "owner-rear": PHOTO_OWNER_REAR, "owner-whole": PHOTO_OWNER_WHOLE}
GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "solenoid", "pinmame.output.lamp": "lamp", "pinmame.output.gi": "gi"}

PLAYFIELD_GI = [f"gi-{n:02d}" for n in range(1, 26)]
REFLECTORS = ["reflector-left", "reflector-right"]
PANEL_GI = [f"panel-{n}" for n in range(1, 7)]
# The same circuit lights the coin door, with a third bulb in Europe. Those bulbs count but have no playfield placement.
COIN_DOOR_GI = 2


def plan() -> dict[tuple[str, int], list[str]]:
	"""Every placed device by group and public address, with the position of each of its placements."""
	out: dict[tuple[str, int], list[str]] = {}
	switches = {
		**{n: f"standup-{n}" for n in range(1, 5)}, 7: "target-7", 8: "target-8", 11: "eject-opening", 12: "slot-12", 13: "target-13", 14: "slot-14",
		18: "trough-4", 19: "trough-3", 20: "trough-2", 21: "up-kicker", 22: "up-kicker", 23: "lane-slot", 24: "slot-24", 25: "slot-25", 28: "slot-28", 29: "slot-29",
		30: "bumper-left", 31: "bumper-right", 32: "bumper-bottom", 34: "ramp-34", 35: "ramp-35", 36: "spinner-36", 37: "ramp-37", 38: "ramp-38", 39: "slot-39",
		41: "disc-opto", 43: "slot-43", 44: "spinner-44", 46: "slot-46", 48: "target-48", 49: "bank-1", 50: "bank-2", 51: "bank-3", 52: "bank-assembly", 53: "bank-assembly",
		81: "pivot-right", 83: "pivot-left", 87: "pivot-upper",
	}
	out.update({("switch", n): [name] for n, name in switches.items()})
	out["switch", 26] = ["sling-left-rear", "sling-left-front"]
	out["switch", 27] = ["sling-right-rear", "sling-right-front"]
	outputs = {
		1: "up-kicker", 2: "launch", 3: "relay-direction", 4: "eject-coil", 5: "disc", 6: "relay-bank", 7: "post", 9: "bumper-left", 10: "bumper-right", 11: "bumper-bottom",
		12: "pivot-upper", 13: "sling-coil-left", 14: "sling-coil-right", 15: "pivot-left", 16: "pivot-right", 17: "zen-opening", 18: "eject-opening", 19: "dome-19",
		20: "arch-left", 21: "arch-right", 22: "dome-22", 23: "dome-23", 25: "dome-25", 26: "ring-26", 27: "ring-27", 29: "recognizer-flasher", 30: "relay-motor",
	}
	out.update({("solenoid", n): [name] for n, name in outputs.items()})
	out["solenoid", 28] = ["panel-dome-left", "panel-dome-right"]
	out["solenoid", 31] = ["wedge-31-1", "wedge-31-2"]
	out["solenoid", 32] = ["wedge-32-1", "wedge-32-2"]
	for n in [*range(3, 36), *range(37, 46), *range(48, 54), *range(55, 60), 63, 64, 66]:
		out["lamp", n] = [f"lamp-{n}"]
	out["lamp", 60], out["lamp", 61], out["lamp", 62] = ["bumper-left"], ["bumper-right"], ["bumper-bottom"]
	out["gi", 0] = [*PLAYFIELD_GI, *REFLECTORS, *PANEL_GI]
	return out


CABINET_ROLES = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 1): "cabinet.start", ("lamp", 2): "cabinet.tournament"}

NOTES: dict[tuple[str, int], str] = {
	**{("switch", n): "The placement is the target's own quarter of the board opening that the four standups share." for n in range(1, 5)},
	("switch", 11): "The placement is the centre of the scoop's opening in the board.",
	**{("switch", n): "Projected: the balls of the trough lie one ball diameter apart along its axis, counted from the one over the up-kicker." for n in (18, 19, 20)},
	("switch", 21): "The placement is the trough's up-kicker, over which this ball rests.",
	("switch", 22): "The placement is the trough's up-kicker, whose exit this opto watches.",
	("switch", 23): "The placement is the narrow slit in the shooter lane's ball groove.",
	**{("switch", n): "One contact stands behind each end of the slingshot rubber; both share this address." for n in (26, 27)},
	**{("switch", n): "The switch stands on a ramp. The placement is where photographs from different directions put it, within .025 of the same switch in the retained Limited Edition table." for n in (34, 35, 37, 38)},
	("switch", 41): "Projected: the opto looks across the front of the disc between the two housings at its front corners. The placement is the middle of that beam, where the manual prints the number; it is not the disc's centre.",
	**{("switch", n): "The switch belongs to the target bank's motor assembly under the board. The placement is the middle of the four fixing points at the front of that assembly; both limit switches share it." for n in (52, 53)},
	**{("switch", n): "The contact is part of the flipper mechanism; the placement is the flipper's pivot." for n in (81, 83, 87)},
	("solenoid", 2): "The placement is the kicker's bracket under the shooter lane, just behind the lane switch. A bare board has the bracket's screw holes there.",
	("solenoid", 3): "The placement is the relay's own board under the playfield, one of three drawn behind and beside the disc. A bare board has its screw holes there.",
	("solenoid", 6): "The placement is the relay's own board under the playfield; a bare board has its screw holes there. The motor it switches belongs to the target bank's assembly, at the placement of switches 52 and 53.",
	("solenoid", 30): "The placement is the relay's own board under the playfield, one of three drawn behind and beside the disc. A bare board has its screw holes there.",
	("solenoid", 5): "The motor stands under the disc; the placement is the disc's centre.",
	**{("solenoid", n): "The placement is the flipper's pivot." for n in (12, 15, 16)},
	("solenoid", 17): "The bulb stands in the larger of two joined holes under the FLYNN'S plastic; the smaller holds a general illumination bulb.",
	("solenoid", 18): "Projected onto the scoop's opening: the bulb is inside the arcade cabinet that stands over its rear edge.",
	("solenoid", 4): "The placement is the coil drawn under the board; a bare board has its plate's screw holes there.",
	**{("solenoid", n): "The placement is the coil drawn under the board; a bare board has its bracket's screw holes there." for n in (13, 14)},
	("solenoid", 20): "The placement is the bulb drawn under the apron's left window. It rests on the manual's drawing alone.",
	("solenoid", 28): "Two blue domes on the back panel, projected onto the playfield's rear edge. The placements are observed: the panel's drawing gives them, and photographs of a Pro do not confirm them beyond doubt.",
	("solenoid", 29): "The bulb stands under the RECOGNIZER insert in front of the three-target bank, which it shares with lamp 44; the placement is the insert's centre. The Pro's Recognizer model over the disc has no lamp of its own.",
	("lamp", 44): "The insert also holds the bulb of flasher 29.",
	**{("solenoid", n): "Two wedge lamps share one black housing at the front corner of the disc's cover." for n in (31, 32)},
	("solenoid", 21): "The placement is the bulb drawn under the apron's right window. It rests on the manual's drawing alone.",
	("gi", 0): "One relay on the I/O board (RLY1, driven by Q44) switches four fused circuits together. 25 #44 bulbs stand in the playfield, two #555 bulbs in the light reflectors on the slingshot plastics, and six bulbs on the back panel, projected onto the rear edge. The six bulbs of the back panel and the two in the reflectors are observed. The panel's bulbs come from its drawing, and photographs of a Pro do not confirm them beyond doubt. The reflectors come from the manual's drawing, and the Limited Edition's table contradicts it: it has both more than .04 nearer the player. "
		"The first two groups match the totals of circuits 1, 2 and 4 on the manual's wiring diagram (PDF page 94): 10, 6 and 9 #44 bulbs and one #555 bulb on each of circuits 2 and 4. For circuit 3 that page prints 10 bulbs and adds that quantities may change during production; the Pro's back panel drawing (PDF page 28) and a photograph of a lit Pro panel show six. The circuit also feeds the #555 bulbs in the coin door, two in the US and three in Europe, which have no playfield placement. The quantity of 35 is the US game: 33 placed bulbs and two in the coin door; a European game has 36.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if sha(root / REGISTER) != REGISTER_SHA:
		raise RuntimeError(f"register seed changed: {REGISTER}")
	return load_json(root / REGISTER)


def read_cameras(root: Path) -> dict[str, Any]:
	if sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"camera seed changed: {CAMERAS}")
	return load_json(root / CAMERAS)


class Page:
	"""One register page and where its reads fall on the board."""

	def __init__(self, seed: dict[str, Any], key: str) -> None:
		self.reads = seed["pages"][key]["reads"]
		pairs = register._pairs(seed, key, {})
		self.transform = register.homography(pairs)
		self.hull = register.hull([pixel for pixel, _ in pairs])

	def __call__(self, read: str) -> register.Point:
		return register.project(self.transform, tuple(self.reads[read]["pixel"]))

	def encloses(self, read: str) -> bool:
		return register.inside(tuple(self.reads[read]["pixel"]), self.hull)


def panel_point(seed: dict[str, Any], objects: dict[str, register.Point], key: str, pixels: list[list[float]]) -> float:
	"""The mean place along the rear edge that one photograph sees at the pixels, taken as points of the upright back panel."""
	photo, bounds = seed["photos"][key], seed["bounds"]
	size = photo["image"]["width"], photo["image"]["height"]
	controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
	camera = photo_cameras.solve_camera(photo["start"], size, controls, photo.get("focal"))
	places = []
	for pixel in pixels:
		def residuals(point: list[float]) -> list[float]:
			seen = photo_cameras.image_of(camera, size, [point[0], 0.0, point[1]])
			return [seen[0] - pixel[0], seen[1] - pixel[1]]
		point = photo_cameras.least_squares(residuals, [bounds[0] / 2, -200.0], [1.0, 1.0])
		if math.hypot(*residuals(point)) > 0.5:
			raise ValueError(f"{key}: a pixel does not look at the back panel")
		places.append(point[0] / bounds[0])
	return sum(places) / len(places)


def back_panel(seed: dict[str, Any], cameras: dict[str, Any], objects: dict[str, register.Point], located: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""The panel's sockets and domes from its drawing, each checked on photographs of one Pro.

	The drawing gives the share of the plastic sheet at which each hole lies. The sheet is narrower than the board and than the
	wooden panel behind it, so a photograph of another Pro gives the places of its two edges.
	"""
	rule, sheet = seed["back_panel"], cameras["panel_sheet"]
	drawing, photo = rule["drawing"], rule["photograph"]
	names = ["panel-dome-left", *PANEL_GI, "panel-dome-right"]
	if list(drawing["holes"]) != names or (len(photo["sockets"]), len(photo["domes"])) != (6, 2):
		raise ValueError("the back panel has six sockets and two domes")
	users = {key for name in names for reads in photo_cameras._read_sets(cameras["parts"][name]) for key in reads}
	if sheet["photo"] in users:
		raise ValueError("the photograph that gives the sheet's edges may not check the drawing")
	left, right = (panel_point(cameras, objects, sheet["photo"], sheet[side]) for side in ("left", "right"))
	near, far = drawing["sheet_edges"]
	shares = {name: (hole[1] - near) / (far - near) for name, hole in drawing["holes"].items()}
	mean_seen, mean_drawn = (sum(values) / 6 for values in ([pixel[0] for pixel in photo["sockets"]], [shares[name] for name in PANEL_GI]))
	slope = sum((pixel[0] - mean_seen) * (shares[name] - mean_drawn) for pixel, name in zip(photo["sockets"], PANEL_GI)) / sum((pixel[0] - mean_seen) ** 2 for pixel in photo["sockets"])
	spacing = {name: round(abs(mean_drawn + slope * (pixel[0] - mean_seen) - shares[name]), 4) for name, pixel in zip(PANEL_GI, photo["sockets"], strict=True)}
	out = {}
	for name in names:
		x, there = left + shares[name] * (right - left), located[name]["x"]
		offset = round(abs(x - there), 3)
		if offset > min(rule["limit"], seed["limit"]) or spacing.get(name, 0) > seed["limit"]:
			raise ValueError(f"{name}: the photographs put it {offset} away from the drawing")
		out[name] = {"x": round(x, 3), "y": 0.0, "basis": "back panel drawing, projected onto the rear edge", "checks": [{"photographs": located[name]["photos"], "drawing_x": round(x, 3), "photographs_x": there, "offset": offset}, *([{"photograph": "spacing on the gallery picture of a panel", "offset": spacing[name]}] if name in spacing else [])],
			"sources": [MANUAL_SOURCE, CAMERA_SOURCES[sheet["photo"]], *(CAMERA_SOURCES[key] for key in sorted(users)), PHOTO_PANEL]}
	out["panel-dome-left"]["sheet_edges_x"] = [round(left, 3), round(right, 3)]
	return out


def mountings(seed: dict[str, Any], pages: dict[str, Page], out: dict[str, dict[str, Any]]) -> None:
	"""Parts under the board, checked on the screw holes of a bare one.

	The screws drawn on a part have to fall on the holes. Where the drawing shows no screw of a relay's board, the middle
	between its two holes has to fall on the part.
	"""
	rule = seed["mountings"]
	drawing, board = pages[rule["drawing"]], pages[rule["board"]]
	for name, screws in rule["screws"].items():
		offsets = [register.distance(drawing(screw), board(screw)) for screw in screws]
		middle = tuple(sum(drawing(screw)[axis] for screw in screws) / len(screws) for axis in (0, 1))
		if not all(board.encloses(screw) and drawing.encloses(screw) for screw in screws):
			raise ValueError(f"{name}: a screw lies outside the controls")
		if max(offsets) > rule["limit"] or register.distance(middle, (out[name]["x"], out[name]["y"])) > rule["reach"]:
			raise ValueError(f"{name}: its screws are {max(offsets):.4f} away from the holes of the bare board")
		out[name]["checks"].append({"page": rule["board"], "screw_holes": len(screws), "offset": round(max(offsets), 4)})
	for name, holes in rule["between_holes"].items():
		middle = tuple(sum(board(hole)[axis] for hole in holes) / len(holes) for axis in (0, 1))
		offset = round(register.distance(middle, (out[name]["x"], out[name]["y"])), 4)
		if offset > rule["limit"]:
			raise ValueError(f"{name}: the middle between its holes lies {offset} from it")
		out[name]["checks"].append({"page": rule["board"], "between_holes": len(holes), "offset": offset})
	for name in (*rule["screws"], *rule["between_holes"]):
		out[name]["sources"].append(PHOTO_BARE_UNDERSIDE)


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


# Only the manual's drawing shows these; their notes say so.
ONE_DRAWING = {"arch-left", "arch-right"}
# No second source settles these. The Limited Edition's table has the reflectors, by these lights, somewhere else than the drawing.
REFLECTOR_LIGHTS = {"reflector-left": "gi_4", "reflector-right": "gi_8"}
OBSERVED = {"panel-dome-left", "panel-dome-right", *PANEL_GI, *REFLECTORS}
# Projected onto the playfield from a part whose own place is measured.
PROJECTED = {"recognizer-flasher", "disc-opto", "trough-2", "trough-3", "trough-4"}
# The checks that are not another page of the manual.
OTHER_SOURCES = ("board", "underside", "photo-disc", "photo-arcade")


def single_drawing(known: dict[str, dict[str, Any]]) -> dict[str, list[str]]:
	"""The positions that no table, board or photograph confirms: the manual's pages are one drawing."""
	drawn = {name for name, item in known.items() if name not in OBSERVED and item["basis"] != "board scan" and not any(check.get("page") in OTHER_SOURCES or "photographs" in check or "limited_edition_table" in check for check in item["checks"])}
	# ``positions`` refuses a part that the page it is measured on does not enclose.
	return {"measured_inside_the_controls": sorted(drawn - PROJECTED), "measured_beyond_the_controls": [], "projected": sorted(PROJECTED)}


def check_socket_holes(seed: dict[str, Any], out: dict[str, dict[str, Any]]) -> None:
	"""The flasher and the general illumination bulb under one plastic stand in two joined holes; their sizes tell them apart."""
	rule, board = seed["socket_holes"], seed["pages"]["board"]["image"]
	flasher, holes = rule["flasher"], rule["holes"]
	inch = board["width"] / rule["board_inches"][0]
	for name, hole in holes.items():
		centre = hole["pixel"][0] / board["width"], hole["pixel"][1] / board["height"]
		if register.distance(centre, (out[name]["x"], out[name]["y"])) > rule["offset"]:
			raise ValueError(f"{name}: its hole is somewhere else")
	common = sorted(hole["diameter"] for name, hole in holes.items() if name != flasher)
	middle = common[len(common) // 2]
	if any(abs(size / middle - 1) > rule["tolerance"] for size in common):
		raise ValueError("the general illumination holes differ in size")
	if not max(common) / inch < rule["flasher_globe_inches"] < holes[flasher]["diameter"] / inch:
		raise ValueError("a #89 globe must fit the flasher's hole and no general illumination hole")
	out[flasher]["checks"].append({"hole_inches": round(holes[flasher]["diameter"] / inch, 2), "globe_inches": rule["flasher_globe_inches"]})
	out["gi-21"]["checks"].append({"hole_inches": round(holes["gi-21"]["diameter"] / inch, 2), "other_general_illumination_holes": round(middle / inch, 2)})


def check_parts_page_shapes(seed: dict[str, Any], measured: dict[str, Any]) -> None:
	"""The parts page shows the sockets under the domes. Its limit is narrow enough to tell a socket from the dome beside it."""
	rule = seed["parts_page_shapes"]
	for name in rule["names"]:
		if max(check["offset"] for check in measured["positions"][name]["checks"]) > rule["limit"]:
			raise ValueError(f"{name}: the parts page draws it more than {rule['limit']} away")


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and sources; raises when any check fails."""
	seed = read_seed(root)
	measured = register.evaluate(seed, {})
	check_parts_page_shapes(seed, measured)
	pages = {key: Page(seed, key) for key, page in seed["pages"].items() if page.get("frame") != "table"}
	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: no page encloses it")
		refs = [PAGE_SOURCES[p] for p in (item["page"], *(c["page"] for c in item["checks"]))]
		out[name] = {"x": item["x"], "y": item["y"], "basis": "board scan" if item["page"] == "board" else f"drawing, {item['page'].replace('-', ' ')}", "checks": item["checks"], "sources": list(dict.fromkeys(refs))}

	def callout(name: str, here: register.Point, item: dict[str, Any]) -> dict[str, Any]:
		page, read, link = pages[item["page"]], item["read"], seed["apron_link"]
		if (link["from"], link["read"]) == (item["page"], read):
			# The number lies in front of every board control of its page, so the apron parts that two pages share carry it over.
			pixel, shared = tuple(page.reads[read]["pixel"]), [(tuple(pair["from"]), tuple(pair["to"])) for pair in link["pairs"]]
			if not register.inside(pixel, register.hull([first for first, _ in shared])):
				raise ValueError(f"{name}: the shared parts do not enclose {read}")
			page, carried = pages[link["to"]], register.project(register.homography(shared), pixel)
			enclosed, there = register.inside(carried, page.hull), register.project(page.transform, carried)
		else:
			enclosed, there = page.encloses(read), page(read)
		if not enclosed:
			raise ValueError(f"{name}: {read} is extrapolated on {item['page']}")
		offset = round(register.distance(here, there), 4)
		if offset > seed["callout_limit"]:
			raise ValueError(f"{name}: the manual's {item['read']} lies {offset} from it")
		return {"page": item["page"], "callout": item["read"].removeprefix("callout-"), "offset": offset}

	for name, item in seed["callouts"].items():
		page = pages[item["page"]]
		if not page.encloses(item["read"]):
			raise ValueError(f"{name}: extrapolated on {item['page']}")
		here = page(item["read"])
		out[name] = {"x": round(here[0], 3), "y": round(here[1], 3), "basis": f"drawing, {item['page'].replace('-', ' ')}", "checks": [callout(name, here, item["callout"])], "sources": [MANUAL_SOURCE]}
	out["gi-21"]["sources"].append(PHOTO_FLYNN)
	out["bank-assembly"]["sources"].append(PHOTO_UNDERSIDE)
	for number in range(1, 5):
		out[f"standup-{number}"]["sources"].append(PHOTO_STANDUPS)
	for name, item in seed["projection_callouts"].items():
		out[name]["checks"].append(callout(name, (out[name]["x"], out[name]["y"]), item))

	corners = [out[name] for name in seed["disc_opto"]["housings"]]
	beam = tuple(sum(corner[axis] for corner in corners) / len(corners) for axis in ("x", "y"))
	out["disc-opto"] = {"x": round(beam[0], 3), "y": round(beam[1], 3), "basis": "projected: the middle between the two housings at the disc's front corners", "checks": [callout("disc-opto", beam, seed["disc_opto"]["callout"])], "sources": [MANUAL_SOURCE, PHOTO_SIDE]}

	if sha(root / LIMITED_EDITION_TABLE) != SPATIAL_EVIDENCE_SHA256:
		raise RuntimeError("Limited Edition table evidence changed")
	table = {(o["type"].casefold(), o["name"].casefold()): (o["x"], o["y"]) for o in load_json(root / LIMITED_EDITION_TABLE)["objects"]}
	board = seed["pages"]["board"]
	common = [(table["light", light], register._on_scan(board, read)) for light, read in seed["ramp_table_controls"].items()]
	common += [(table["trigger", part], register._on_scan(board, read)) for part, read in seed["ramp_table_parts"].items()]
	shared, common_hull = register.homography(common), register.hull([point for point, _ in common])
	cameras = read_cameras(root)
	objects = {name: (item["x"], item["y"]) for name, item in out.items()} | {read: register._on_scan(board, read) for read in board["reads"] if read.startswith("corner-")}
	raised = photo_cameras.evaluate(cameras, objects)
	located, using = raised["parts"], {name: sorted({key for reads in photo_cameras._read_sets(part) for key in reads}) for name, part in cameras["parts"].items()}
	for name in seed["raised"]["agreement"]:
		out[name]["checks"].append({"photographs": located[name]["photos"], "offset": located[name]["offset"]})
		out[name]["sources"] += [CAMERA_SOURCES[key] for key in using[name]]
	for name, item in seed["raised"]["switches"].items():
		if not register.inside(table["trigger", item["table"]], common_hull):
			raise ValueError(f"{name}: extrapolated in the Limited Edition table")
		here, other = (located[name]["x"], located[name]["y"]), register.project(shared, table["trigger", item["table"]])
		offset = round(register.distance(here, other), 4)
		if offset > seed["limit"]:
			raise ValueError(f"{name}: the Limited Edition table's switch lies {offset} from the photographs'")
		out[name] = {"x": here[0], "y": here[1], "basis": f"triangulated from {located[name]['photos']} photographs, in plan", "largest_pixels": located[name]["largest_pixels"], "checks": [{"limited_edition_table": item["table"], "offset": offset}, callout(name, here, item["callout"])], "sources": [*(CAMERA_SOURCES[key] for key in using[name]), TABLE_SOURCE, MANUAL_SOURCE]}

	for name, light in REFLECTOR_LIGHTS.items():
		if not register.inside(table["light", light], common_hull):
			raise ValueError(f"{name}: extrapolated in the Limited Edition table")
		offset = round(register.distance((out[name]["x"], out[name]["y"]), register.project(shared, table["light", light])), 4)
		if offset <= seed["limit"]:
			raise ValueError(f"{name}: the Limited Edition table no longer contradicts the drawing; review its status")
		out[name]["contradicted_by"] = {"limited_edition_table": f"Light.{light.upper()}", "offset": offset}
		out[name]["sources"].append(TABLE_SOURCE)

	insert = seed["shared_insert"]
	here = (out[insert["insert"]]["x"], out[insert["insert"]]["y"])
	lights = [register.project(shared, table["light", light]) for light in insert["limited_edition_lights"]]
	other = tuple(sum(light[axis] for light in lights) / len(lights) for axis in (0, 1))
	offset = round(register.distance(here, other), 4)
	if offset > seed["limit"]:
		raise ValueError(f"{insert['flasher']}: the Limited Edition table's flasher lies {offset} from the insert")
	out[insert["flasher"]] = {"x": here[0], "y": here[1], "basis": "projected onto the centre of the insert that the bulb shares with lamp 44", "checks": [{"limited_edition_table": "+".join(insert["limited_edition_lights"]), "offset": offset}], "sources": [MANUAL_SOURCE, OWNER_POSTS, TABLE_SOURCE]}
	check_socket_holes(seed, out)

	trough = seed["trough"]
	left, right = (pages[trough["page"]](read) for read in trough["axis"])
	step = [(a - b) / p for a, b, p in zip(left, right, trough["pitch"])]
	length = math.hypot(*step)
	start = (out[trough["start"]]["x"], out[trough["start"]]["y"])
	balls = [tuple(start[i] + n * step[i] / length * trough["pitch"][i] for i in (0, 1)) for n in range(4)]
	middle = tuple(sum(ball[i] for ball in balls) / 4 for i in (0, 1))
	check = callout("trough", middle, trough["callout"])
	for number, ball in zip((3, 2, 4), (balls[2], balls[1], balls[3])):
		out[f"trough-{number}"] = {"x": round(ball[0], 3), "y": round(ball[1], 3), "basis": "projected along the trough's axis from the up-kicker, one ball diameter per ball", "checks": [{**check, "of": "the middle of the four balls"}], "sources": [MANUAL_SOURCE, SCAN]}
	mountings(seed, pages, out)
	openings(seed, out)
	out.update(back_panel(seed, cameras, objects, located))
	for name, item in out.items():
		item["sources"] = list(dict.fromkeys(item["sources"]))
		item["status"] = "observed" if name in OBSERVED else "validated"
		# The bare board is the frame of every coordinate but the back panel's, which has its own drawing.
		if not name.startswith("panel-") and SCAN not in item["sources"]:
			item["sources"].append(SCAN)
	if single_drawing(out)["measured_inside_the_controls"] != sorted(ONE_DRAWING):
		raise ValueError("the parts that rest on one drawing are not the ones that the notes name")
	return {"register": measured, "cameras": raised, "positions": out}


def panel_trials(root: Path, known: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""Every bulb and every fixing ear of the domes from the two photographs of one Pro, for each lens and with the read error."""
	cameras, board = read_cameras(root), read_seed(root)["pages"]["board"]
	bounds = tuple(cameras["bounds"])
	objects = {name: (item["x"], item["y"]) for name, item in known.items()} | {read: register._on_scan(board, read) for read in board["reads"] if read.startswith("corner-")}
	solved = {}
	for key in cameras["second_reads"]:
		photo = cameras["photos"][key]
		controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		solved[key] = stability.cameras({"size": (photo["image"]["width"], photo["image"]["height"]), "start": photo["start"], "focal": photo["focal"], "controls": controls})
	out = {}
	for read in next(iter(cameras["second_reads"].values())):
		pairs = {key: (tuple(cameras["photos"][key]["reads"][read]), tuple(second[read])) for key, second in cameras["second_reads"].items()}
		name = read.removesuffix("-upper-ear").removesuffix("-lower-ear")
		out[read] = stability.along(stability.stability(solved, pairs, bounds), known[name]["x"])
	return out


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	known, out = positions(root)["positions"], []
	by_key = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}
	for key, names in sorted(plan().items()):
		device = by_key[key]
		role = "sensor" if key[0] == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for index, name in enumerate(names, start=1):
			item = known[name]
			out.append({"group": key[0], "address": key[1], "device_id": device["id"], "placement_id": f"{device['id']}.{role}" + (f".{index}" if len(names) > 1 else ""),
				"role": role, "position": name, "x": item["x"], "y": item["y"], "status": item["status"], "source_refs": item["sources"]})
	return out


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical['notes']} {text}" if physical.get("notes") else text


def apply(definition: dict[str, Any], root: Path) -> None:
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition, root):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for kind in ("inputs", "outputs"):
		for device in definition[kind]:
			group = device["binding"]["group"]
			key = (GROUPS.get(group, group), device["binding"]["device"])
			if key in placed:
				if device["availability"] == "unused":
					raise RuntimeError(f"{device['id']}: an unused device has no placement")
				device["spatial"] = {"status": "observed" if any(r["status"] == "observed" for r in placed[key]) else "validated", "placements": [
					{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in placed[key]]}
				if device["kind"] in {"lamp", "flasher", "gi"}:
					device.setdefault("physical", {})["quantity"] = len(placed[key]) + (COIN_DOOR_GI if key == ("gi", 0) else 0)
			else:
				if key in CABINET_ROLES:
					device["roles"] = [CABINET_ROLES[key]]
				if group == "pinmame.input.dip":
					reason, refs = "dip_switch", [MANUAL_SOURCE]
				elif device["kind"] == "virtual":
					reason, refs = "virtual", [CORE_SOURCE, VPX_SOURCE]
				elif device["availability"] == "unused":
					reason, refs = "unused", [MANUAL_SOURCE]
				elif any(role.startswith(("cabinet.", "service.")) or role.endswith(".button") for role in device.get("roles", [])):
					reason, refs = "cabinet_or_service", [MANUAL_SOURCE]
				else:
					raise RuntimeError(f"{device['id']} has no spatial disposition")
				device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": {"status": "validated", "source_refs": refs}}
			if key in NOTES:
				_note(device, NOTES[key])


NEW_EXCERPTS = (
	("pro-back-panel-assembly", "excerpt.tron.pro-back-panel-assembly", "PDF page 28 (printed b30), BACK PANEL ASSEMBLY, TRON 500-7199-00"),
	("recognizer-plate-assembly", "excerpt.tron.recognizer-plate-assembly", "PDF page 23 (printed b25), ASSEMBLY, RECOGNIZER / PLATE, TRON 511-6933-00"),
	("playfield-rubber-parts-drawing", "excerpt.tron.playfield-rubber-parts-drawing", "PDF page 41 (printed P13), playfield drawing with the rubber chart's part keys"),
	("general-illumination-wiring", "excerpt.tron.general-illumination-wiring", "PDF page 94 (printed Y3), General Illumination Circuit Detailed Wiring Diagram"),
)
# id -> (address, acquisition time, retained file, original name, attribution, what it shows)
PICTURES = {
	SCAN: ("external:pinmame-manuals/{path}", "2026-12-24T11:41:00Z", "playfield/TRON-Playfield.png", "TRON Playfield.png", "Unknown; the file carries no credit",
		"Flat picture of a bare Pro playfield, 1460x3315, from the contributor's pinball resource collection (folder Disney TRON Legacy, IPD No. 5682). It shows the whole board, every insert, routed hole and slot. A pixel divided by the picture's size is a coordinate of this record."),
	PHOTO_STANDUPS: ("https://www.ipdb.org/images/5682/image-9.jpg", "2026-12-24T11:52:11Z", "photographs/ipdb-5682-image-9.jpg", "image-9.jpg", "Mark Steinman / Internet Pinball Database",
		"IPDB 5682 photograph of a Pro's middle playfield. It shows the four fixed standup targets facing right out of their common opening."),
	PHOTO_DISC: ("https://www.ipdb.org/images/5682/image-10.jpg", "2026-12-24T11:52:11Z", "photographs/ipdb-5682-image-10.jpg", "image-10.jpg", "Mark Steinman / Internet Pinball Database",
		"IPDB 5682 photograph of a Pro's rear playfield. It shows the disc, the fixed and unlit Recognizer model above its front, the raised target bank and the two black lamp housings at the front corners of the disc's cover."),
	PHOTO_ARCADE: ("https://www.ipdb.org/images/5682/image-11.jpg", "2026-12-24T11:52:11Z", "photographs/ipdb-5682-image-11.jpg", "image-11.jpg", "Mark Steinman / Internet Pinball Database",
		"IPDB 5682 photograph of a Pro's video game scoop. It shows the lit bulb under the FLYNN'S plastic and the one beside the wire guide."),
	PHOTO_UNDERSIDE: ("https://imgproxy.pinside.com/Zp4B1-K92Jq1Ju9QnAwObqR-fsnsK_RrWiWxqfaUZXk/rs:fit:2048/fn:pinside_archive_1182_65bc8cda35be/enc/pJ7Vjp1zMvY5wHb6GzYDHgUqnAtHUJOsGuD2GMaAEZdwnkFJEhXawjlLKpbkeHhw5Sa831r4Z5rvpRdTCF9yEo8CdXOcdgbZDt6e64kbsCV1YEBvaX6QHrIIu_QvzvVo.jpg", "2026-12-24T11:53:48Z", "photographs/pinside_archive_1182_65bc8cda35be.jpg", "DSC00302.JPG", "Pinside gallery contributor",
		"Pinside gallery photograph, 450x600: the whole underside of a Pro playfield, player's end at the top. It shows the target bank's metal assembly with its motor, in front of the disc motor. No position is measured on it."),
	PHOTO_SIDE: ("https://imgproxy.pinside.com/oBamj-z_BwwIZs6SiPXUNke3fQAovzhCqyByXBSUP20/rs:fit:2048/fn:pinside_archive_1182_bbd5dd62cef2/enc/YqMkUZ7x7L4kK0uR0zYJX-JMqqJWG5AzXJbYKPuMAqY8CNvzaRhNAvwGYPZQ3Pnd-6XB8F8baUiJTOy-HOP1eBSrGvsxfnV7tishqKugXL7XHR22ZCOzXvxNB4YPt0b0.jpg", "2026-12-24T11:54:02Z", "photographs/pinside_archive_1182_bbd5dd62cef2.jpg", "california extreme 2011 081.JPG", "Pinside gallery contributor",
		"Pinside gallery photograph, 2048x1539: a Pro's rear playfield from the front right. It shows the Recognizer model standing on the clear plastic over the front of the disc, and small red lights at the housing on the disc's right front corner."),
	PHOTO_FLYNN: ("https://imgproxy.pinside.com/AWR4hGq-Y1xS_CHxhunMSZX3ev2xe2fEkJaqbnbRNro/rs:fit:2048/fn:pinside_archive_1182_b82f15c519d8/enc/2Wdr4Soqk1OGLaTxuekGa0E9JSa5ULkjig3Z1DrpW_L8Fh9p9mW1RvX0wCaPMhlLGSYhJA5laxeStHyq8RVihrdBX8l9qyGsxBQNdlFYr7WWRhxqHO-dqw5ORupkYfh-.jpg", "2026-12-24T11:53:59Z", "photographs/pinside_archive_1182_b82f15c519d8.jpg", "california extreme 2011 083.JPG", "Pinside gallery contributor",
		"Pinside gallery photograph, 2048x1539: a Pro's front right playfield. Under the FLYNN'S plastic it shows the flasher's large round bulb in front, and behind it a lit bulb that shines through the lettering."),
	PHOTO_PANEL: ("https://imgproxy.pinside.com/LnVrBO_8xJHcTABz4_pSd_svtxYIgpZ5KZ-C3yPv0rc/rs:fit:2048/fn:pinside_archive_1182_8e937cf8020c/enc/H_i7vpMltDr2DZ0ZJLaR8lfej-BOjWucK8RANsOXcQmv6OR79P52rgR4eFk91NabZ1FJwBVv5TUCxbIuT13hk-k0OhOjMV0B4cgJAlACNF_7fa6gOYkyo60BQKUtHunC.jpg", "2026-12-24T11:53:30Z", "photographs/pinside_archive_1182_8e937cf8020c.jpg", "DSC00323.JPG", "Pinside gallery contributor",
		"Pinside gallery photograph, 600x450: a Pro's lit back panel with six bulbs in a row and a blue dome at each end."),
}
# id -> the same, for the pictures that owners posted in the forum
FORUM = "by-machine/stern.tron-legacy-pro.2011-forum-photographs"
FORUM_PICTURES = {
	PHOTO_OWNER_REAR: ("https://imgproxy.pinside.com/I0lLg_LDNT-bATx-Fx7kXlJxQyYL2oHYN6iN_2_NFXk/rs:fit:2048:2048/fn:pinside_forum_785896_d9987a1f3b87/enc/8DAH9aYksMX5ldJjSh1q9xwcBrQhQjpSVjwHN3fUxpe1V4Xv7WHqh9RKH0qFSRPZwZ8DtQcsNFtdyd1J8CUxs76mGs6BY1zVaoiffdPEO_EUCo2GqM7XleVCf5C3w2jT.jpg", "2026-12-24T21:47:00Z", "pinside_forum_785896_d9987a1f3b87.jpg", "photo(1).JPG", "Underspin / Pinside",
		"Pinside forum photograph, 1600x1200: the lit rear of the owner's Pro. The two rear ramps' switches, the six panel bulbs and both panel domes are read on it.", "https://pinside.com/pinball/forum/topic/tron-teardown-completehave-a-look#post-785896", "f70bba4915e0faa08e8ddcf6a9d1f69aaa307b7dad994790df0732488a2efca9"),
	PHOTO_OWNER_WHOLE: ("https://imgproxy.pinside.com/tIuD4aNIDkXm5aD380CTFiSnqeOc_1tKEv0Y3i3p-Gg/rs:fit:2048:2048/fn:pinside_forum_785908_3e0c45097af7/enc/zjk4CqUNVfZ3Ktxa0q-TrVYl1yJv6F6vc4VXTdbPDskkSHvWw41h53I_fEHkr67llQhpjBSdFUJTR-AqRZE__IBRhmYqckKyJkZ8zlFKJSlJUFTFclxMA0wj7wG6Xdzf.jpg", "2026-12-24T21:47:00Z", "pinside_forum_785908_3e0c45097af7.jpg", "0002.JPG", "Underspin / Pinside",
		"Pinside forum photograph, 1192x1600: the same owner's whole lit Pro from the front. The panel's bulbs and domes, four domes and two ramp switches are read on it.", "https://pinside.com/pinball/forum/topic/tron-teardown-completehave-a-look#post-785908", "7a7dacfd414f196b1b2a697931470d0a8cf543e6354fadf1ec2901eabd88efaf"),
	PHOTO_BARE_UNDERSIDE: ("https://imgproxy.pinside.com/OnfjSz0iL5fo8PB08iYN9KmfkMy3tUYQcRDkD4jAn3o/rs:fit:3000:3000/fn:pinside_market_44859_870be18a786b/wm:0.8:soea:10:10:0.07/wmu:aHR0cHM6Ly9waW5zaWRlLmNvbS9pbWcvbG9nby9waW5zaWRlLXdhdGVybWFyay1mdWxsLW9wLnN2Zw/enc/ufcqrmpPkaTCcVwAHNMx5-HJvVsJf94_DySYXlAjWqaTDgS2SZtCNWepNMEahjQovXJP26WeZLYq4KZW-yu9ZQihxae7IN95s0jP-idtd2L1gXmDZyI5HAlnSCpX5MXA.jpg", "2026-12-24T21:47:00Z", "pinside_market_44859_870be18a786b.jpg", "pinside_market_44859_870be18a786b.jpg", "BroncoBob / Pinside",
		"Pinside forum photograph, 2250x3000: the underside of a bare TRON board, offered for sale without naming the edition. Its inserts, slots and openings are those of the scan. The screw holes of the parts under the board are read on it.", "https://pinside.com/pinball/forum/topic/tron-playfield-hep#post-3576473", "206c77531091e19a589512da82e7c97277eddc8b678375517858358332a06739"),
}


def page_of(uri: str) -> str:
	"""The page that shows a downloaded picture."""
	pages = {"https://www.ipdb.org/": "https://www.ipdb.org/machine.cgi?id=5682", "https://imgproxy.pinside.com/": "https://pinside.com/pinball/machine/tron/gallery"}
	return next((f"Shown on {page}. " for host, page in pages.items() if uri.startswith(host)), "")


def add_sources(definition: dict[str, Any], root: Path) -> None:
	digests = {page["image"]["path"].removeprefix(RETAINED + "/"): page["image"]["sha256"] for page in read_seed(root)["pages"].values()}
	digests["photographs/pinside_archive_1182_8e937cf8020c.jpg"] = read_seed(root)["back_panel"]["photograph"]["image"]["sha256"]
	digests["photographs/pinside_archive_1182_bbd5dd62cef2.jpg"] = "e3f4c03ce482d311409ac833962f721ad51bf6a84fa3404f93eef16b77c399d2"
	digests["photographs/pinside_archive_1182_b82f15c519d8.jpg"] = "677253e5c14f17bcee64e66fa9149116c217392a7cf178c514d46d41280cd13e"
	digests["photographs/pinside_archive_1182_65bc8cda35be.jpg"] = "a89b5912f9d8ddb5cdb99f166b2d1bff2fde33ad1f9a90b525db05e962f7a0c1"
	digests["photographs/ipdb-5682-image-9.jpg"] = "c995248ffff38ed9414c64f25ad2474f73da539690999267540a552627137b20"
	manual = next(s for s in definition["sources"] if s["id"] == MANUAL_SOURCE)
	for stem, excerpt_id, locator in NEW_EXCERPTS:
		path = EXCERPTS / f"{stem}.md"
		manual["excerpts"].append({"id": excerpt_id, "locator": locator, "path": path.as_posix(), "sha256": sha(root / path), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True})
	for source_id, (uri, acquired, path, original, attribution, shows) in PICTURES.items():
		retained = f"{RETAINED}/{path}"
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": uri.format(path=retained), "acquired_at": acquired, "sha256": digests[path], "original_filename": original,
			"locator": f"{shows} {page_of(uri)}Retained as external:pinmame-manuals/{retained}.", "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution})
	for source_id, (uri, acquired, path, original, attribution, shows, page, digest) in FORUM_PICTURES.items():
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": uri, "acquired_at": acquired, "sha256": digest, "original_filename": original,
			"locator": f"{shows} Shown on {page}. Retained as external:pinmame-manuals/{FORUM}/{path}.", "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution})
	definition["sources"].append({"id": OWNER_POSTS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/mod-led-wiring-help#post-207552", "acquired_at": "2026-12-24T13:29:30Z", "sha256": OWNER_POSTS_SHA, "original_filename": "owner-posts.json",
		"locator": "Two owners' forum posts, transcribed with their addresses. perryd (post 207552), who is adding lights to the Recognizer toy, asks whether to take their power from \"the Recognizer insert (flasher socket itself)\". marcd (post 3408399 in tron-pro-moving-recognizer) describes a finished modification of a Pro whose added lights flash \"in sync with the recognizer flasher (in front of the three targets)\". "
			f"Retained as external:pinmame-manuals/{RETAINED}/owner-posts.json.", "license": "NOASSERTION", "rights": "Rights not asserted; short quotations", "attribution": "perryd and marcd / Pinside"})
	table = _source_record()
	table["locator"] = "Limited Edition table, used only as a check of ramp switches 34, 35, 37 and 38, whose ramps both editions share, and of flasher 29 at the RECOGNIZER insert; it supplies no coordinate of this record. It has the two slingshot reflectors in another place than the manual's drawing. " + str(table["locator"])
	definition["sources"].append(table)


def definition(root: Path = ROOT) -> dict[str, Any]:
	out = build(False)
	add_sources(out, root)
	out["schema_version"] = 2
	out["coverage"]["status"], out["coverage"]["missing"] = "partial", ["spatial_placement"]
	out["coverage"]["dimensions"]["spatial_placement"] = "observed"
	apply(out, root)
	return out


def report(built: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	seed, known, placed = read_seed(root), positions(root), rows(built, root)
	cameras, trials = read_cameras(root), panel_trials(root, known["positions"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "status": "partial", "definition_sha256": content_sha256(built),
		"promotion_decision": "Partial: the six bulbs and two domes of the back panel and the two reflectors on the slingshots are observed, because no second source settles where they are. Every other playfield device has a placement measured on the Pro's own board, drawings or photographs, with the checks that it lists or the statement that it rests on one drawing.",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the edges of the bare board, to three decimals",
		"frame": "The flat picture of the bare Pro board is the coordinate frame. Its proportions, 1460 by 3315, are those of a 20.25 by 46 inch board. The outline corners of the manual's drawings fall on the picture's corners within .02 when they are fitted.",
		"cameras": {"seed": CAMERAS.as_posix(), "sha256": CAMERAS_SHA, **known["cameras"]},
		"single_drawing": {"meaning": "Positions that rest on the manual's drawing alone; its pages are one drawing. Each is the part's own drawn outline inside the controls, and no table, hole of a bare board or photograph confirms it. The projected ones follow from a measured part.", **single_drawing(known["positions"])},
		"back_panel": {"meaning": "Place along the rear edge, from the drawing and from photographs. The drawing (PDF page 28) gives each hole's share of the clear sheet on the panel. The sheet is narrower than the board; IPDB image 10 shows where its edges stand. The photographs are two of another owner's Pro.", "limit": seed["back_panel"]["limit"], "sheet_edges_x": known["positions"]["panel-dome-left"]["sheet_edges_x"],
			"places": {name: {key: known["positions"][name]["checks"][0][key] for key in ("drawing_x", "photographs_x", "offset")} for name in ["panel-dome-left", *PANEL_GI, "panel-dome-right"]},
			"test": f"Each bulb, and each fixing ear of the domes, is located from both photographs with every lens in turn, always the same one for both. read_error_pixels is the largest distance between two readers' reads, at least one pixel; worst_x_offset is the largest distance along the panel from the drawing, for the lenses alone, with all reads moved by the read error at once in the worst directions, and for every mixture of both readers' reads. y_range is the depth, 0 at the rear edge. A part is confirmed when the x offset stays within {seed['back_panel']['limit']} and y within {photo_cameras.PANEL_DEPTH} of the edge, both with the read error. The error of the drawing's own scale is not included.",
			"trials": trials, "confirmed": [name for name, result in trials.items() if stability.passes(result, seed["back_panel"]["limit"])], "second_reads": cameras["second_reads_retained"],
			"decision": "With one focal length for both photographs, all eight parts come out within .01 of the drawing. But that focal length was assumed, and with other lenses only bulbs 3 and 4 stay within .02 along the panel; the others move .021 to .055 away. The depth changes by .04 to .13 and leaves the limit for every part. The photographs' controls all lie on the board, and the panel stands high above it. So the photographs confirm no part, and all eight stay observed.",
			"resolution_path": "Two photographs of one lit Pro from clearly different heights or sides, with both ends of the back panel and the inserts in view, or a ruler laid along the panel with the bulbs and the cabinet's sides in view."},
		"reflectors": {"drawing": {name: {axis: known["positions"][name][axis] for axis in ("x", "y")} for name in REFLECTORS}, "contradicted_by": {name: known["positions"][name]["contradicted_by"] for name in REFLECTORS},
			"decision": "The manual draws both reflectors at one place on three pages, which are one drawing. The Limited Edition's table contradicts it: its bulbs stand .044 and .047 nearer the player. So the rule for a part that only one drawing shows does not apply, and both stay observed.",
			"resolution_path": "A photograph from straight above a slingshot with its plastic, posts and reflector in view."},
		"register": {"seed": REGISTER.as_posix(), "sha256": REGISTER_SHA, "limit": seed["limit"], "callout_limit": seed["callout_limit"], "pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], **values} for key, values in known["register"]["pages"].items()}},
		"retained_pictures": {"directory": RETAINED, "manifest_sha256": RETAINED_SHA}, "forum_photographs": seed["forum_photographs"], "retained_reads": seed["retained_reads"], "photograph_reads": seed["photograph_reads"], "read_by": seed["read_by"],
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())},
		"placements": placed, "placement_count": len(placed),
		"placed_devices": dict(sorted(Counter(group for group, _ in plan()).items())),
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in built[kind] if d["spatial"]["status"] == "not_applicable"},
		"general_illumination": {"playfield_44": len(PLAYFIELD_GI), "reflector_555": len(REFLECTORS), "back_panel": len(PANEL_GI), "coin_door_555_not_placed": "2 in the US, 3 in Europe",
			"printed_totals": {"circuit 1, upper left and middle": "10 #44", "circuit 2, lower left": "6 #44 and 1 #555", "circuit 3, back panel and coin door": "10 #44 and 2 #555", "circuit 4, right": "9 #44 and 1 #555"},
			"basis": "The sockets match the printed totals of circuits 1, 2 and 4, 25 #44 and two #555. No socket is assigned to a circuit: one relay switches all four, and the line drawn between circuits 1 and 4 passes too close to the rear sockets to divide them.",
			"hidden_sockets": "The raised domes of outputs 25, 19 and 22 cover gi-01, gi-08 and gi-13 on the location drawings, which show only the dome there and are not used as a check. PDF page 41, a parts view of the same board, leaves those domes off and exposes the sockets. Its reader listed the socket ring of gi-01 and of gi-13 among all rings of the page, and told the round shape of gi-08 from the larger one of dome 19, which covers part of it; the centre of gi-08 comes from the arc that stays visible. All three lie within .004 of the holes in the board. Their limit is .01, which the larger shape fails. Without them the playfield would hold 22 #44 sockets, three fewer than the wiring diagram prints.",
			"gi-21": "The board has two joined round holes under the FLYNN'S plastic. The rear one is .64 inches wide, like the holes of all the other #44 sockets that the script measured. A #89 globe is .75 inches wide and passes only through the front one, .9 inches wide, the only hole of that size. So the rear hole is the 25th #44 socket of the printed total and the front one is flasher 17. Two photographs agree: they show a large globe in front and light behind it that shines through the lettering.",
			"parts_pages": {"pages": "PDF pages 42 to 44, one total per bulb type, with a warning that quantities differ per game", "printed": {"#44": 36, "#555": 64, "#89": 10, "#161": 5, "LED": 3}, "this_record_on_the_playfield": {"#44": 27, "#555": 56, "#89": 10, "#161": 5, "LED": 3},
				"difference": "#44: 25 sockets here and lamps 35 and 44, nine fewer than printed; the six back panel bulbs are not counted. #555: 54 matrix lamps and the two reflectors, eight fewer than printed. The pages do not explain the difference, so the two totals are not used as a check."}},
		"recognizer_flasher": "The coil chart names flasher 29 RECOGNIZER and gives it one #89 bulb. Two owners place its socket at the RECOGNIZER insert in front of the three-target bank: one names \"the Recognizer insert (flasher socket itself)\" while planning extra lights for the toy, the other calls it \"in front of the three targets\" when describing a finished modification. The Limited Edition table lights the same insert. The manual prints box 29 on the outline of the Recognizer toy, which its location drawings show in front of the insert and which also carries box 52, 53, so the box is not used as a check. The parts list of the toy's assembly (PDF page 23) has no lamp. The chart gives the insert's lamp 44 a #44 bulb instead of a #555, as it does for lamp 35. The placement is the insert's centre; no picture shows where under the insert the socket stands.",
		"observations": [
			"Switches 52 and 53 are part of the target bank's motor assembly. The drawings show its fixing points but not the two switches. The manual prints their number .036 further forward, on the outline of the Recognizer toy, so the number is not used as a check. The photograph of the underside shows the motor on this assembly; its height above the board hides how far forward it stands, so the picture gives no position.",
			"Page 52 prints a box 28 outside each end of the rear edge. The boxes label the two back panel domes and are not used as a check.",
			"The large rounded slot that the drawings show at the front end of the shooter lane belongs to the launcher's plate, not to switch 23. The board has the switch's own slit behind it.",
			"The manual prints 34, 35, 37 and 38 on the ramps, not on the switches: the number 35 is .03 from the switch. The numbers are used only as a coarse check.",
			"The board, its inserts and its openings are the same on the scan and on the photographed underside, which its seller calls only a TRON playfield.",
			"Three trough places are projections from the up-kicker, whose own place is measured.",
		],
		"unresolved": ["The six bulbs of the back panel (general illumination) and its two domes (output 28): see back_panel.", "The two reflectors on the slingshots (general illumination): see reflectors."],
		"table_search": pro_table_search(),
	}


def knowledge() -> str:
	return PRO_KNOWLEDGE


def artifacts(root: Path = ROOT) -> dict[Path, bytes]:
	built = definition(root)
	return {DEFINITION: canonical_bytes(built), REPORT: canonical_bytes(report(built, root)), KNOWLEDGE: (knowledge().rstrip() + "\n").encode("utf-8")}


def configured_root(name: str) -> Path | None:
	return Path(os.environ[name]) if os.environ.get(name) else None


def verify_external(root: Path, configured_root: Callable[[str], Path | None] = configured_root) -> None:
	"""Recompute the digests of the retained pictures and reads that the configured roots hold."""
	seed = read_seed(root)
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		if check_manifest(manuals / RETAINED, GAME) != RETAINED_SHA:
			raise RuntimeError("retained pictures changed")
		if check_manifest(manuals / seed["forum_photographs"]["directory"], GAME) != seed["forum_photographs"]["manifest_sha256"]:
			raise RuntimeError("retained forum photographs changed")
		images = [part["image"] for part in (*seed["pages"].values(), *read_cameras(root)["photos"].values(), seed["back_panel"]["drawing"], seed["back_panel"]["photograph"])]
		manual = next(source for source in definition(root)["sources"] if source["id"] == MANUAL_SOURCE)
		if sha(manuals / MANUAL_FILE) != manual["sha256"]:
			raise RuntimeError("the service manual changed")
		for image in images:
			if sha(manuals / image["path"]) != image["sha256"]:
				raise RuntimeError(f"register picture changed: {image['path']}")
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		cameras = read_cameras(root)
		for reads in (seed["retained_reads"], seed["photograph_reads"], cameras["second_reads_retained"]):
			if check_manifest(review / reads["directory"], GAME) != reads["manifest_sha256"]:
				raise RuntimeError("retained reads changed")
		second = load_json(review / cameras["second_reads_retained"]["directory"] / "panel-second-reads.json")
		if (second["reads"], second["sheet_edges"]["rear"]) != (cameras["second_reads"], cameras["second_sheet_edges"]):
			raise RuntimeError("the camera seed differs from the retained second reads")


def generate(root: Path = ROOT) -> None:
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"refusing to write the partial record while the author-ready one exists: {AUTHOR_READY}")
	built = artifacts(root)
	stale = [path.as_posix() for path, data in built.items() if (root / path).is_file() and (root / path).read_bytes() != data]
	if stale:
		raise RuntimeError(f"refusing to overwrite artifacts that differ from this curator: {stale}")
	for path, data in built.items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		(root / path).write_bytes(data)


def check(root: Path = ROOT) -> None:
	stale = [path.as_posix() for path, data in artifacts(root).items() if not (root / path).is_file() or (root / path).read_bytes() != data]
	if stale or (root / AUTHOR_READY).exists():
		raise SystemExit(f"TRON: Legacy Pro artifacts differ from their curator: {stale or AUTHOR_READY.as_posix()}")


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the committed artifacts instead of writing them")
	checking = parser.parse_args().check
	verify_external(ROOT)
	if checking:
		check()
		print("TRON: Legacy Pro artifacts are current")
	else:
		generate()
		print(f"wrote {DEFINITION.as_posix()}")

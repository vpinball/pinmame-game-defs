"""Guns N' Roses (1994) placements: the photo register over the table's playfield picture, cameras for the raised parts, and the manual's drawings."""
from __future__ import annotations

import copy
import functools
import json
import statistics
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import drawing_callouts
import photo_camera_stability as camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.guns-n-roses.1994"
TABLE = "vpx-table.guns-n-roses.team-pp"
MANUAL = "manual.guns-n-roses.1994"
CALLOUTS = "drawing-callouts.guns-n-roses.2026-10-01"
TOPIC = "photos.guns-n-roses.topic"
MARKET = "photos.guns-n-roses.market"
SCAN = "photos.guns-n-roses.playfield-scan"
PHOTOS = Path("by-machine") / MACHINE_ID / "photos"
FOLDERS = {
	"topic": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-topic", "fdc36680caaa685d7f5596ce2b8f440bc2a530dead1264955c0d387fa949906a"),
	"market": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-market", "49fc1c7158db38906bdaafa400d80719c5cc77443ea18bb1cc2807a198cf40c0"),
	"scan": ("PINMAME_MANUALS_ROOT", PHOTOS / "playfield-scan", "354f34c1808ef318f68167a8fd265d9e059d65540972195a51ed57cdf6f88ef9"),
}
CAMERAS = Path("tools/seeds/data-east/guns-n-roses-1994-photo-cameras.json")
CAMERAS_SHA = "5cb772167d7e4a6719302416f3bdcec21f57d4a9b49596e4c75f01e888ff3815"
CALLOUT_SEED = Path("tools/seeds/data-east/guns-n-roses-1994-callouts.json")
DRAWING = "coil-drawing"

Planned = str | tuple[str, ...]
ROLLOVERS = {
	16: "lane-slot-right", 21: "slot-j", 22: "slot-a", 23: "slot-m", 24: "lane-slot-left", 48: "slot-inner-orbit", 53: "slot-return-left", 54: "slot-outlane-left", 55: "slot-outlane-right", 56: "slot-return-right",
	58: "slot-orbit-right", 60: "slot-orbit-left",
}
STANDUPS = {17: "duff-1", 18: "duff-2", 19: "duff-3", 20: "duff-4"}
DROP_TARGETS = {33: "SW33", 34: "SW34", 59: "SW59", 35: "SW35", 36: "sw36", 57: "sw57"}
# Position -> address of its switch and of its coil.
KICK_HOLES = {"eject-hole": (37, 4), "scoop": (38, 6), "vuk-hole": (39, 5)}
BUMPERS = {"bumper-left": (25, 17), "bumper-bottom": (26, 18), "bumper-right": (27, 19)}
# Slingshot: its switch and that switch's two leaf contacts, its coil and the slot of the kicker arm.
SLINGSHOTS = {29: (("sl1", "sl3"), 20, "sling-left-slot"), 28: (("sr1", "sr3"), 21, "sling-right-slot"), 30: (("d1", "d2"), 22, "top-sling-slot")}
MAGNETS = {51: "mag-left", 52: "mag-middle", 53: "mag-right"}
FLASHERS: dict[int, Planned] = {
	25: ("a1", "e4"), 26: ("g2", "j1"), 27: "i3", 28: ("mid-insert", "skull-left"), 29: "lamp-34", 30: "lamp-39", 31: ("flash-white-1", "flash-white-2"), 32: ("flash-yellow-1", "flash-yellow-2"),
}
GI = 11
ILLUMINATION = (
	"b1", "b4", "c1", "c2", "e3", "e5", "f2", "f3", "g1", "g5", "g6", "h2", "h3", "i4", "j2", "j4", "k2", "l2", "sl2", "sl4", "sr2", "sr4", "skull-right")
SPOTS = ("spot-left-rear", "spot-left-front", "spot-right-rear", "spot-right-front")
# Holes of the board in which the undersides show no socket clearly; some may hold further illumination bulbs.
UNREAD_HOLES = ("a2", "a4", "a5", "a6", "b3", "c3", "d3", "i2", "j3", "l3")
RAISED_LAMPS = (9, 35, 36, 40, 54, 55, 62)
WINDOWS = {n: f"lamp-{n}" for n in range(1, 62) if n not in RAISED_LAMPS}
TROUGH = tuple(range(9, 16))
# Raised parts: device -> (number of its placement, part of the camera seed).
RAISED: dict[placements.Key, tuple[tuple[int, str], ...]] = {
	("lamp", 35): ((1, "r-lamp"),), ("lamp", 40): ((1, "g-lamp-right"),), ("lamp", 54): ((1, "mystery-lamp"),), ("lamp", 55): ((2, "g-lamp-left"),),
	("switch", 49): ((1, "ramp-r-enter"),), ("switch", 50): ((1, "ramp-r-exit"),), ("switch", 51): ((1, "ramp-g-enter"),), ("switch", 52): ((1, "ramp-g-exit"),),
	("solenoid", GI): tuple((len(ILLUMINATION) + n, spot) for n, spot in enumerate(SPOTS, 1)),
}
# The same part on other machines' photographs, which is reported and decides nothing.
FURTHER = {"g-lamp-left": ("g-lamp-left-m2", "g-lamp-left-m3"), "g-lamp-right": ("g-lamp-right-m2", "g-lamp-right-m3"), "r-lamp": ("r-lamp-m2", "r-lamp-m3", "r-lamp-m4"), "mystery-lamp": ("mystery-lamp-m2",), "ramp-r-enter": ("ramp-r-enter-m2",), "ramp-r-exit": ("ramp-r-exit-m2", "ramp-r-exit-m3")}
# Table objects that the callout check of the factory drawings validates: device -> (number of its placement, object).
BY_CALLOUT: dict[placements.Key, tuple[int, str]] = {("switch", 40): (1, "sw40"), ("solenoid", 2): (1, "BallRelease"), ("lamp", 9): (1, "l9"), ("lamp", 36): (1, "l36"), ("lamp", 55): (1, "l55"), ("lamp", 62): (1, "l62")}
OUTPUTS = {
	1: "device.trough-eject", 2: "device.ball-release-shooter-lane", 3: "device.auto-fire-plunger", 4: "device.upper-left-vuk-kicker", 5: "device.upper-right-vuk-kicker", 6: "device.scoop-kicker", 7: "device.trap-door",
	9: "device.reset-right-drop-targets", GI: "device.gi-relay", 12: "device.reset-left-drop-targets", 14: "device.kickback", **{n: f"coil.address-{n}" for n in range(17, 23)}, **{n: f"device.flasher-{n - 24}" for n in range(25, 33)},
	51: "device.left-magnet", 52: "device.middle-magnet", 53: "device.right-magnet",
}
SWITCHES = {40: "switch.snake-funnel", 49: "switch.r-ramp-entrance", 50: "switch.r-ramp-made", 51: "switch.g-ramp-entrance", 52: "switch.g-ramp-made"}


def _plan() -> dict[placements.Key, Planned]:
	plan: dict[placements.Key, Planned] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in (ROLLOVERS | STANDUPS | DROP_TARGETS).items()})
	for name, (switch, coil) in (KICK_HOLES | BUMPERS).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	for switch, (contacts, coil, slot) in SLINGSHOTS.items():
		plan.update({("switch", switch): contacts, ("solenoid", coil): slot})
	plan.update({("solenoid", 3): "lane-slot-right", ("solenoid", 7): "h1", ("solenoid", 9): "drop-right", ("solenoid", 12): "drop-left", ("solenoid", 14): "coil-14", ("solenoid", GI): ILLUMINATION})
	plan.update({("solenoid", n): name for n, name in (MAGNETS | FLASHERS).items()})
	return plan


def device_id(key: placements.Key) -> str:
	return f"lamp.lamp-{key[1]}" if key[0] == "lamp" else {"switch": SWITCHES, "solenoid": OUTPUTS}[key[0]][key[1]]


def role_of(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" and (key[1] == GI or 25 <= key[1] <= 32) else placements.ROLES[key[0]]


PLAN = _plan()
_WINDOW = "the window in the board; the bulb stands in a socket below it"
_HOLE = "the ball's hole in the board; the coil and the switch hang below it"
_BUMPER = "the jet bumper's centre"
_BANK = "the middle of the bank that the coil lifts; the coil itself hangs below the board"
_STANDING = "the tip of the lamp's coloured cap on its bracket above the ramp"
_APRON = "the table's light, which the manual's lamp drawing confirms"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n in WINDOWS}, ("lamp", 35): "the tip of the lamp's coloured cap on the bracket over the entrance of the R ramp", ("lamp", 40): _STANDING + ", the right one of the two over the G ramp",
	("lamp", 54): "the table's light, which photographs of two assembled machines confirm. The lamp stands on a thin bracket, and on a third machine it is bent 0.03 away",
	("lamp", 55): "the table's light at the left shooter lane, which the manual's lamp drawing confirms, and the tip of the coloured cap of the left lamp over the G ramp", ("lamp", 9): _APRON + "; it stands on the apron", ("lamp", 36): _APRON + "; it stands on the apron",
	("lamp", 62): _APRON + "; it stands at the right shooter lane", **{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	**{("switch", n): "the slot in the board through which the standup target's bracket reaches up" for n in STANDUPS}, **{("switch", n): "the table's drop target, over the target's third of the bank's opening in the board" for n in DROP_TARGETS},
	**{(group, address): _HOLE for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)}, **{(group, address): _BUMPER for pair in BUMPERS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{("switch", n): "the two openings in the board through which the leaf contacts behind the rubber are wired" for n in SLINGSHOTS}, **{("solenoid", coil): "the slot of the kicker arm in the board" for _, coil, _ in SLINGSHOTS.values()},
	("switch", 40): "the table's switch at the rear left, which the manual's switch drawing confirms; the switch stands on the snake's funnel above the board",
	("switch", 49): "the middle of the switch's wire loop in the entrance of the R ramp", ("switch", 50): "the bend of the switch's wire over the R ramp's exit", ("switch", 51): "the bend of the switch's wire in the entrance of the G ramp",
	("switch", 52): "the bend of the switch's wire over the G ramp's exit",
	("solenoid", 1): "the end of the arrow that the manual's coil drawing puts into the ball trough for this coil", ("solenoid", 2): "the table's kicker at the right end of the trough, which the manual's coil drawing confirms",
	("solenoid", 3): "the slot at the foot of the shooter lane, where the plunger strikes the ball", ("solenoid", 7): "the trap door's hole, through which the ball falls from the G ramp", ("solenoid", 9): _BANK, ("solenoid", 12): _BANK,
	("solenoid", 14): "the body of the Laser Kick's coil, which stands above the board in the routed recess below the left outlane and strikes the ball there; a stripped board still carries it",
	("solenoid", GI): "the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket at a slingshot, or the spotlight. The relay is on the power supply board. More bulbs may be fitted: "
		"the undersides at hand do not show what stands in ten further holes",
	**{("solenoid", n): "the round window in the board above the magnet's core" for n in MAGNETS}, ("solenoid", 25): "the holes of the two playfield lamps at the rear corners, and the domes of the two lamps on the back panel",
	("solenoid", 26): "the holes of the two domes on the right side of the playfield", ("solenoid", 27): "the two holes on the left side of the playfield", ("solenoid", 28): "the window behind the bumpers and the skull's window in front of the DUFF targets",
	("solenoid", 29): "the window in front of the R ramp, which the bank shares with lamp 34", ("solenoid", 30): "the window in front of the G ramp, which the bank shares with lamp 39", ("solenoid", 31): "the two white windows under the R ramp",
	("solenoid", 32): "the two yellow windows under the G ramp",
}
I1_REASON = ("the drawing's upper arrow for bank 3R merges with the rails beside this hole, and an underside shows a socket in it whose wires cannot be told apart, so nothing yet names the bank for it. "
	"Resolution path: a photograph of the underside that shows the wires at this socket, black and orange for bank 3R")
OPEN_REASONS = {
	("solenoid", 1): "the drawing's arrow ends inside the trough's outline and draws no coil. Resolution path: a photograph of the trough with the apron off, or of the underside with the strap in front of the trough removed",
	("solenoid", 27): I1_REASON,
}
TROUGH_REASON = ("The switches 9 to 15 sit on the ball trough, which hangs far below the board behind a steel strap. Two undersides show parts of the row, but no two photographs of one machine do, and those of two machines put a switch "
	"0.04 to 0.10 apart. The table has no object for them and the drawing prints their numbers beside the trough only.")

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Guns N' Roses (Data East 1994)", driver="gnr_300", definition=Path("machines/partial/data-east/guns-n-roses-1994.json"),
	geometry=Path("tools/seeds/data-east/guns-n-roses-1994-geometry.json"), geometry_sha256="89ff2d7a33cf4648e8952ddfe554dff1230bc6b4eb86ed77b4998da045bdc30f",
	register=Path("tools/seeds/data-east/guns-n-roses-1994-photo-register.json"), register_sha256="4410f7961d17f8cba98fe50a7153504b33e1b1a3cf1b8bea6e6c26fa65e49ba1",
	table=placements.Table(source=TABLE, folder=Path("data-east/guns-n-roses-1994"), filename="tables/team-pp-2019-4e54ffbde40c/Guns and Roses (Data East 1994) Team PP 180 Final 1.08 MB.vpx",
		sha256="4e54ffbde40cc949256252244745c92e75ef00c6a498150b3d4eecb4fb52d71b", size=95268864, manifest_sha256="3de342d5609b109f1762002e83819540a88e3e9c71c80298e4f766e5ad1e8d66",
		file_count=1204, byte_count=117209740, script_sha256="d42debb0e6c30e4498e6ed77ac475a04141a799448c7fcbfff26f3a247b376a9", extracted="extractions/team-pp-2019-4e54ffbde40c"),
	page_sources={"photos/pinside-topic/": TOPIC, "photos/pinside-market/": MARKET, "photos/playfield-scan/": SCAN, "/ipdb/": MANUAL, "extractions/team-pp-2019-4e54ffbde40c/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=PLAN, frame_picture="a photograph of a bare board, another board than the retained scan's",
	projections={key: text for key, text in PROJECTIONS.items() if key in PLAN}, extra_sources={key: (MANUAL,) for key in PLAN if key != ("solenoid", GI)},
	roles={key: "emitter" for key in PLAN if key[0] == "solenoid" and role_of(key) == "emitter"}, role_ids=True, published_ids={("solenoid", 25): ("device.flasher-1.emitter-1", "device.flasher-1.emitter-4")})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def matched(root: Path) -> dict[str, register.Point]:
	"""The places of the flat parts that the cameras are fitted to: reads of the playfield picture, table objects and register positions."""
	geometry, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	width, height = frame["image"]["width"], frame["image"]["height"]
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	points = {name: (read["pixel"][0] / width, read["pixel"][1] / height) for name, read in frame["reads"].items()} | objects
	points.update({name: (float(item["x"]), float(item["y"])) for name, item in register.evaluate(seed, objects)["positions"].items()})
	return points


def _panel_domes(seed: dict[str, Any], points: dict[str, register.Point]) -> dict[str, dict[str, Any]]:
	"""Where each photograph's line of sight to a dome meets the back panel, which stands on the playfield's rear edge."""
	bounds, result = tuple(seed["bounds"]), {}
	for side, keys in seed["panel_domes"].items():
		across = {}
		for key in keys:
			photo = seed["photos"][key]
			size = (photo["image"]["width"], photo["image"]["height"])
			camera = cameras.solve_camera(photo["start"], size, camera_stability._controls(photo, seed["levels"], bounds, points), photo.get("focal"))

			def at(height: float) -> cameras.Vector:
				return cameras.locate_level(camera, size, tuple(photo["reads"][f"back-dome-{side}"]), height, bounds)
			low, high = 0.0, 400.0
			if (at(low)[1] > 0) == (at(high)[1] > 0):
				raise RuntimeError(f"{key}: the line of sight to the {side} dome does not meet the back panel")
			for _ in range(40):
				middle = (low + high) / 2
				low, high = (middle, high) if (at(middle)[1] > 0) == (at(low)[1] > 0) else (low, middle)
			across[key] = round(at(low)[0], 3)
		result[side] = {"x": round(statistics.median(across.values()), 3), "y": 0.0, "photos": across, "spread": round(max(across.values()) - min(across.values()), 3)}
	return result


@functools.lru_cache(maxsize=2)
def _measured(root: Path, digests: tuple[str, ...]) -> str:
	seed, points = camera_seed(root), matched(root)
	beyond = camera_stability.measure({**seed, "parts": seed["beyond"]}, points, seed["beyond"], lens_range="controls")
	compared = {part: {"object": name, "offset": round(register.distance((beyond[part]["x"], beyond[part]["y"]), points[name]), 3)} for part, name in seed["compared"].items()}
	return json.dumps({"located": cameras.evaluate(seed, points), "stability": camera_stability.evaluate(seed, points, lens_range="controls"), "lenses": camera_stability.lens_ranges(seed, points),
		"beyond": beyond, "compared": compared, "panel": _panel_domes(seed, points)})


def measured(root: Path) -> dict[str, Any]:
	"""The raised parts, how far each can move, the lenses tried, the parts beyond the controls and the back panel's domes."""
	return json.loads(_measured(root, tuple(placements.sha(root / path) for path in SEEDS)))


def arrow_1l(root: Path) -> register.Point:
	"""Where the coil drawing's arrow 1L ends, through that page's own fit."""
	geometry, seed = placements.read_seeds(GAME, root)
	page = load_json(root / CALLOUT_SEED)["pages"]["pdf-40"]
	if page["image"]["sha256"] != seed["pages"][DRAWING]["image"]["sha256"]:
		raise RuntimeError("the callouts were read on another render of the coil drawing")
	[pixel] = [read["pixel"] for read in page["reads"] if read["label"] == "1L"]
	x, y = register.project(register.homography(register._pairs(seed, DRAWING, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()})), tuple(pixel))
	return round(x, 3), round(y, 3)


def callout_seed(root: Path) -> dict[str, Any]:
	"""The callout seed without the check of coil 14, whose place the same drawing confirms in the register."""
	seed = copy.deepcopy(load_json(root / CALLOUT_SEED))
	del seed["checks"]["device.kickback.effect-1"]
	return seed


def extra_rows(root: Path) -> list[dict[str, Any]]:
	"""The placements that the register does not give: raised parts, the arrow of coil 1, the back panel's domes, a hole of unknown bank and the table objects behind the callout check."""
	seed, points, result, rows = camera_seed(root), matched(root), measured(root), []

	def row(key: placements.Key, number: int, part: str, place: register.Point, basis: str, refs: list[str], reason: str | None = None) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device_id(key), "placement_id": f"{device_id(key)}.{role_of(key)}-{number}", "part": part, "role": role_of(key), "x": place[0], "y": place[1],
			"status": "observed" if reason else "validated", "basis": basis, "projection": PROJECTIONS[key], "source_refs": refs, **({"reason": reason} if reason else {})})
	for key, parts in sorted(RAISED.items()):
		for number, part in parts:
			if part in seed["beyond"]:
				item, seen = seed["beyond"][part], result["beyond"][part]
				where, worst = f"it lies outside the parts of the board that the photographs' cameras are fitted to, so its place is not checked there; under the test it moves by up to {seen['worst']}", None
				if part in SPOTS:
					where = f"the spotlight can be turned by hand, and it was measured on one machine only; on a second one the lamps stand elsewhere, one of them 0.12 away. Under the test the place moves by up to {seen['worst']}"
				reason = where + ". Resolution path: " + ("photographs of the spotlights from two sides on further machines" if part in SPOTS else "photographs from two sides with a flat part of the board to the left of the ramp's exit in view")
			else:
				item, seen, reason = seed["parts"][part], result["located"]["parts"][part], None
				if (worst := result["stability"][part]["worst"]) > seed["limit"]:
					reason = f"its place moves by up to {worst} under the test, more than the {seed['limit']} allowed. Resolution path: further photographs of the part from other sides"
			row(key, number, part, points[item["object"]] if "object" in item else (seen["x"], seen["y"]), "table object, confirmed by photographs" if "object" in item else "measured on photographs", [TABLE, MARKET, MANUAL], reason)
	row(("solenoid", 1), 1, "arrow 1L", arrow_1l(root), "end of an arrow on the manual's coil drawing", [MANUAL, TABLE], OPEN_REASONS["solenoid", 1])
	for number, side in ((2, "left"), (3, "right")):
		item = result["panel"][side]
		row(("solenoid", 25), number, f"back-panel dome, {side}", (item["x"], item["y"]), "measured on photographs at the back panel", [TABLE, MARKET, MANUAL],
			f"{len(item['photos'])} machines put the dome between {min(item['photos'].values())} and {max(item['photos'].values())} across, read by one person only, and the manual's coil drawing ends its arrow at another place. "
			"Resolution path: a straight view of the back panel of one machine, and a second machine that agrees within 0.02")
	row(("solenoid", 27), 2, "hole i1", points["i1"], "hole of the board, measured in the photo register", [TABLE, SCAN, MARKET, MANUAL], OPEN_REASONS["solenoid", 27])
	for key, (number, name) in BY_CALLOUT.items():
		row(key, number, f"table object {name}", points[name], "table object, confirmed by the callout check of the manual's drawings", [TABLE, MANUAL, CALLOUTS])
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, later, blank = placements.devices_by_key(definition), [], {"status": "unplaced"}
	for row in extra_rows(root):
		key = (row["group"], row["address"])
		device = devices[key]
		if device["id"] != row["device_id"]:
			raise RuntimeError(f"{key} is {device['id']}, not {row['device_id']}")
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
		elif "spatial" in device:
			device["spatial"]["placements"].append(entry)
			device["spatial"]["placements"].sort(key=lambda item: item["id"])
			device["spatial"]["status"] = "observed" if "observed" in (row["status"], device["spatial"]["status"]) else row["status"]
		else:
			device["spatial"] = {"status": row["status"], "placements": [entry]}
			device["physical"]["notes"] += f" Position: {row['projection']}."
			if "reason" in row:
				device["physical"]["notes"] += f" Position not confirmed: {row['reason']}."
	for number in TROUGH:
		devices["switch", number]["spatial"] = blank
	placements.apply(GAME, definition, root)
	for number in TROUGH:
		del devices["switch", number]["spatial"]
		devices["switch", number]["physical"]["notes"] += " Unplaced: no photograph or drawing at hand locates the switch on the trough."
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		device["spatial"]["placements"].sort(key=lambda item: int(item["id"].rsplit("-", 1)[1]))
		if entry["provenance"]["status"] == "observed":
			device["spatial"]["status"] = "observed"
	check = callout_check(definition, root)
	for key, (number, _) in BY_CALLOUT.items():
		if f"{device_id(key)}.{role_of(key)}-{number}" in check["not_validated"]:
			raise RuntimeError(f"the callout check no longer confirms {device_id(key)}")
	return definition


def callout_check(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Every placement that the callout seed names, held against the manual's drawings; it alone decides the objects in ``BY_CALLOUT``."""
	seed = callout_seed(root)
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed.get("limit", drawing_callouts.LIMIT))
	return drawing_callouts.summary(seed, decisions, CALLOUT_SEED.as_posix(), placements.sha(root / CALLOUT_SEED))


def blockers(definition: dict[str, Any]) -> list[dict[str, Any]]:
	devices = placements.devices_by_key(definition)
	return [
		{"dimension": "spatial_placement", "records": [devices["switch", n]["id"] for n in TROUGH], "reason": TROUGH_REASON,
			"resolution": "A photograph of the trough from above with the apron off, or two photographs of one underside from different sides without the strap."},
		{"dimension": "spatial_placement", "records": [devices["solenoid", GI]["id"]], "reason": f"{len(ILLUMINATION)} sockets of the illumination and four spotlights are placed. In {len(UNREAD_HOLES)} further holes of the board ("
			+ ", ".join(UNREAD_HOLES) + ") the undersides show wires or parts, but no socket clearly enough to count it.", "resolution": "A lit photograph of the playfield without its ramps, or a sharp underside with the harness lifted."},
	]


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	# The shared report reads every device's disposition, which the trough's switches lack.
	filled = {**definition, "inputs": [{"spatial": {"status": "unplaced"}, **d} for d in definition["inputs"]]}
	data, seed, result, points, extra = placements.report(GAME, filled, root), camera_seed(root), measured(root), matched(root), extra_rows(root)
	data["seeds"].update({CAMERAS.as_posix(): CAMERAS_SHA, CALLOUT_SEED.as_posix(): placements.sha(root / CALLOUT_SEED)})
	data["placement_count"] += len(extra)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in extra if row["status"] == "observed"]
	data["blockers"] = blockers(definition)
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	if definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	parts = result["located"]["parts"]
	data["drawing_callout_check"] = callout_check(definition, root)
	data["open_holes"] = {name: [round(v, 3) for v in points[name]] for name in UNREAD_HOLES if name in points}
	data["raised"] = {
		"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "read_by": seed["read_by"], "lenses_tried": result["lenses"], "stability": result["stability"], "parts": parts, "placements": extra,
		"beyond_the_controls": result["beyond"], "compared_with_table": result["compared"], "back_panel": result["panel"],
		"further_machines": {part: [{"part": other, "apart": round(register.distance((parts[part]["x"], parts[part]["y"]), (parts[other]["x"], parts[other]["y"])), 3)} for other in others] for part, others in FURTHER.items()},
		"not_used": seed["not_used"],
		"photos": {key: {"image": photo["image"]["path"], "sha256": photo["image"]["sha256"], "machine": photo["machine"], **result["located"]["photos"][key]} for key, photo in seed["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	"""The audit in prose; the raised parts, the drawings and the blockers stand after what the shared module writes."""
	raised, check = data["raised"], data["drawing_callout_check"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['photos'])} photographs of assembled machines locate what stands above the board. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines of sight of two or more "
		"photographs of one machine meet.", "", raised["read_by"], "",
		"| Photograph | Machine | Controls | Largest offset, pixels |", "| --- | --- | ---: | ---: |",
		*(f"| `{key}` {photo['image'].rsplit('/', 1)[-1]} | {photo['machine']} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in raised["photos"].items()), "",
		"The test tries every lens, with and without distortion, that a photograph's controls allow, and moves all reads of a part at once by the readers' largest difference, at least one pixel, in the directions that hurt most. "
		f"A place counts when it moves by no more than {raised['limit']}. The column of mixed readers takes either reader's own read on each photograph; it decides nothing.", "",
		camera_stability.describe_ranges(raised["lenses_tried"]), "",
		"| Part | x | y | Height | Photographs | Table object or hole, offset | Read error, pixels | Moves by at most | Readers mixed |", "| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |"]
	for name, item in raised["parts"].items():
		stable = raised["stability"][name]
		lines.append(f"| `{name}` | {item['x']} | {item['y']} | {item['height']} | {item['photos']} | {f'`{item['object']}`, {item['offset']}' if 'object' in item else '-'} | {stable['read_error_pixels']} | {stable['worst']} | {stable['mixed']} |")
	lines += ["", "The parts whose names end in `-m2` to `-m4` are the same parts on other machines. They are compared and decide nothing. `side-dome` is the dome of flash bank 2R over hole `g2`; its known place extends the ground "
		"that the cameras are checked on to the right side.", "", "| Part | On another machine | Apart |", "| --- | --- | ---: |",
		*(f"| `{part}` | `{item['part']}` | {item['apart']} |" for part, others in raised["further_machines"].items() for item in others), "",
		"Some parts lie outside the flat parts that the cameras are fitted to. No placement is validated by these figures. The apron's lamps and those at the shooter lanes keep the table's places, which the callout check confirms; "
		"the comparison shows how far the photographs put them from there.", "",
		"| Part | x | y | Height | Read error, pixels | Moves by at most | Readers mixed | Table object, offset |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
		*(f"| `{name}` | {item['x']} | {item['y']} | {item['height']} | {item['read_error_pixels']} | {item['worst']} | {item['mixed']} | "
			+ (f"`{raised['compared_with_table'][name]['object']}`, {raised['compared_with_table'][name]['offset']}" if name in raised["compared_with_table"] else "-") + " |" for name, item in raised["beyond_the_controls"].items()), "",
		"Bank 1R's two domes on the back panel were read once on each photograph. A line of sight meets the panel, which stands on the playfield's rear edge, at the place given here; the record takes the median.", "",
		"| Dome | Published | On each photograph | Spread |", "| --- | ---: | --- | ---: |",
		*(f"| {side} | {item['x']} | {', '.join(f'`{key}` {x}' for key, x in item['photos'].items())} | {item['spread']} |" for side, item in raised["back_panel"].items()), "",
		"Reads that were not used:", "", *(f"- {name}: {reason}." for name, reason in raised["not_used"].items()), "", "## The manual's drawings", "",
		f"The callouts of three drawings (PDF 37, 39 and 40) were read without table data and compared with {check['checked']} placements; {check['validated']} lie within {check['limit']} under both fits of the page. The check decides "
		"only these placements, which are table objects and which no photograph settles: " + ", ".join(f"`{row['placement_id']}`" for row in raised["placements"] if "callout check" in row["basis"]) + ". "
		"All other placements rest on the evidence above, and an arrow that ends beside its part takes nothing from them. The placements that the callouts miss:", "",
		*(f"- `{name}`: callout {item['label']}, " + (f"{max(item['control_offset'], item['callout_offset'])} away" if "control_offset" in item else item["reason"]) + "." for name, item in check["not_validated"].items()), "",
		"## What keeps the record partial", "", *(f"- {', '.join(f'`{name}`' for name in item['records'])}: {item['reason']} Resolution path: {item['resolution']}" for item in data["blockers"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (base := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = base / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

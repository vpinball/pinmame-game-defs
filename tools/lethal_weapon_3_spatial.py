"""Lethal Weapon 3 (1992) placements: the photo register over the table's playfield picture, and cameras for the raised parts."""
from __future__ import annotations

import functools
import itertools
import json
import math
import operator
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.lethal-weapon-3.1992"
TABLE = "vpx-table.lethal-weapon-3-vpw-2-0"
SCRIPT = "vpx-script.lethal-weapon-3-vpw-2-0"
MANUAL = "manual.data-east.lethal-weapon-3.1992"
THREADS = "photos.lethal-weapon-3-threads"
GALLERY = "photos.lethal-weapon-3-gallery"
PHOTOS = Path("by-machine") / MACHINE_ID / "photos"
FOLDERS = {
	"threads": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-threads", "acbfc0a59d6704557c2afbe30728e43b2844c2803de7846fa2857e6b191a5d82"),
	"gallery": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-gallery", "af6fa6d53cd4013cc7f227d290d9513c39fe0aac6e8684b176949da633c9efb0"),
	"ipdb": ("PINMAME_MANUALS_ROOT", PHOTOS / "ipdb", "30e347e6b043d90a2bda1aa7a66301e9b397d45a21a44cfb9bda46213b8af9b6"),
	"location drawings": ("PINMAME_MANUALS_ROOT", PHOTOS.parent / "location-drawings", "d6a3c8450272e3468ccb80a1a3d10aa6f336fcdafafd99c171f6da6c286d844a"),
}
CAMERAS = Path("tools/seeds/data-east/lethal-weapon-3-1992-photo-cameras.json")
CAMERAS_SHA = "fada3bf5ea8b2a547ddf0ec5b3f6d856d4e9a3c233167ba6233b9c7c19ad59ff"

# The focal length, in lengths of a picture's long side, and the distortion that fit all photographs of a machine best
# together: with the distortion fitted and without any.
COMMON_LENS = {
	"machine of post 6639629": ((0.8682, -0.0984), (0.8761, 0.0)), "machine of post 4768912": ((0.8733, 0.0224), (0.8742, 0.0)),
	"stripped machine of the gallery": ((0.99, 0.066), (0.9817, 0.0)),
}
FOCAL_SHARES = (1.0, 0.95, 0.97, 1.03, 1.05)
# A read counts as at least this uncertain, in pixels, however well two readers agree.
SMALLEST_READ_ERROR = 1.0
# Two sources for a part on the upright back panel have to agree this well along the panel.
PANEL_LIMIT = 0.02

WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n: f"bullet-{n}" for n in range(1, 7)}, 7: ("slot-shooter-front", "fire-uzi"), 8: "vest", 9: ("getaway", "start-getaway"), **{n + 9: f"gun-{n}" for n in range(1, 8)}, 17: "shoot-again",
	18: ("badge-left", "badge-right"), 19: "wires-centre-left", 20: "clock-centre", 21: "wires-centre-right", 22: "wires-right-rear", 23: "clock-right", 24: "wires-right-front",
	25: "lite-karate", 26: "million-plus", 28: "x2", 29: "x4", 30: "x6", 31: "x8", 32: "bonus-hold", 35: "top-1", 36: "top-2", 37: "top-3",
	38: "lw-1", 39: "jackpot-1", 40: "extra-ball", **{n + 44: f"skill-{n}" for n in range(1, 5)}, **{n + 48: f"mil-{5 * n}" for n in range(1, 6)}, 54: "lw-2", 55: "jackpot-2",
	56: "video-mode", 57: "fist-window", 58: "collect-jackpot", 59: "freeway", 62: "lw-3", 63: "jackpot-3", 64: "leo-getz",
}
ROLLOVERS = {14: "slot-shooter", 21: "slot-arch", 22: "slot-right-rear", 28: "slot-out-left", 29: "slot-return-left", 36: "slot-out-right", 37: "slot-return-right",
	41: "slot-top-1", 42: "slot-top-2", 43: "slot-top-3", 54: "slot-left", 55: "slot-right-front"}
TARGETS = (17, 18, 19, 20, 25, 26, 27, 33, 34, 35)
# Address of the switch, of the coil that the same bumper has, and of the lamp in it.
BUMPERS = {"bumper-left": (44, 17, 60), "bumper-front": (45, 18, 34), "bumper-right": (46, 19, 61)}
KICK_HOLES = {"hole-ramp": (31, 15), "hole-right": (32, 5), "hole-left": (40, 4)}
SLINGSHOTS = {"sling-left": (30, 20), "sling-right": (38, 21)}
# The playfield's illumination sockets, in the order of their published placements.
ILLUMINATION = ("hole-47", "guide-1", "guide-2", "guide-3", "guide-4", "hole-post", "hole-25", "hole-23", "hole-18", "hole-12", "hole-2", "hole-7", "hole-1", "hole-8", "hole-21", "hole-33", "hole-9",
	"hole-34", "hole-53", "hole-60", "hole-65", "hole-52", "hole-54", "hole-58", "right-guide-rear", "right-guide-front", "hole-63", "sling-left-rear", "sling-right-rear", "sling-right-front",
	"sling-left-front", "hole-73", "hole-74")
FLASHERS: dict[int, str | tuple[str, ...]] = {
	9: ("building-socket-rear", "building-socket-front"), 16: ("fire-uzi", "slot-shooter-front"), 25: "dynamite-right", 26: "hole-64", 27: ("train-left", "hole-48"), 28: ("trackman", "hole-3", "blue-left-socket"),
	29: "blast", 30: ("disc-right-rear", "hole-17", "hole-5"), 31: "dynamite-centre", 32: ("train-right", "hole-57"),
}
# Raised parts: device -> (published id, or None for the usual one; part of the camera seed).
RAISED: dict[placements.Key, tuple[tuple[str | None, str], ...]] = {
	("lamp", 27): (("lamp.matrix-27.emitter.1", "eye-left"), ("lamp.matrix-27.emitter.2", "eye-right-m2")),
	("lamp", 41): ((None, "sign-1"),), ("lamp", 42): ((None, "sign-2"),), ("lamp", 43): ((None, "sign-3"),), ("lamp", 44): ((None, "dome-front"),),
	("solenoid", 9): (("coil.driver-9.effect.3", "dome-front"),),
	("solenoid", 26): (("flasher.driver-2-right.effect.2", "dome-back-3"), ("flasher.driver-2-right.effect.3", "dome-back-2"), ("flasher.driver-2-right.effect.4", "dome-back-1")),
}
# Switches that stand above the board: the table's object, and the part that the manual's switch location drawing draws there.
DRAWING = "switch-drawing"
# Of the ramp's exit it draws only the open end, not the switch, so switch 50 is not settled.
OPEN_END = 50
DRAWN = {47: ("Sw47", "spinner-left"), 48: ("Sw48", "spinner-right"), 49: ("Sw49", "ramp-entrance"), 50: ("Sw50", "ramp-exit")}
# The two sources that settle a raised part, each a part of the camera seed or an object of the table.
SOURCES = {
	**{f"sign-{n}": (f"sign-{n}", f"sign-{n}-m2") for n in (1, 2, 3)}, "dome-front": ("dome-front", "dome-front-m2"),
	**{f"dome-back-{n}": (f"dome-back-{n}", f"dome-back-{n}-m2") for n in (1, 2, 3)}, "eye-left": ("eye-left", "L27"), "eye-right-m2": ("eye-right-m2", "L27b"),
}
# Further pairs of the same parts, which are reported and decide nothing.
FURTHER = {
	**{f"{part}, third machine": (part, f"{part}-m5") for part in ("sign-1", "sign-2", "sign-3", "dome-front", "eye-left")},
	"eye-right, two machines": ("eye-right", "eye-right-m2"), "eye-right, first machine": ("eye-right", "L27b"),
}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in ROLLOVERS.items()})
	plan.update({("switch", n): f"sw{n}" for n in TARGETS})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in (KICK_HOLES | SLINGSHOTS).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 10): "trough-front", ("switch", 11): "trough-wire-1", ("switch", 12): "trough-wire-2", ("switch", 13): "trough-rear", ("switch", 39): "slot-kick", ("switch", 52): "leaf-ten"})
	plan.update({("solenoid", 1): "trough-front", ("solenoid", 2): "trough-rear", ("solenoid", 6): "sw26", ("solenoid", 7): "sw34", ("solenoid", 11): ILLUMINATION, ("solenoid", 12): "slot-shooter-front",
		("solenoid", 22): "lane-entry"})
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


def _published_ids(plan: dict[placements.Key, str | tuple[str, ...]]) -> dict[placements.Key, tuple[str, ...]]:
	"""One placement is named after its role alone, several are numbered; the entries below keep ids published before the sockets were known."""
	ids: dict[placements.Key, tuple[str, ...]] = {}
	for (group, address), planned in plan.items():
		device = f"flasher.driver-{address - 24}-right" if group == "solenoid" and address > 24 else {"switch": "switch.matrix", "lamp": "lamp.matrix", "solenoid": "coil.driver"}[group] + f"-{address}"
		stem = f"{device}.{'emitter' if (group, address) == ('solenoid', 11) else placements.ROLES[group]}"
		ids[group, address] = (stem,) if isinstance(planned, str) else tuple(f"{stem}.{n}" for n in range(1, len(planned) + 1))
	ids["solenoid", 16] = ("coil.driver-16.effect", "coil.driver-16.effect.2")
	ids["solenoid", 26] = ("flasher.driver-2-right.effect.1",)
	ids["solenoid", 29] = ("flasher.driver-5-right.effect.1",)
	ids["solenoid", 30] = tuple(f"flasher.driver-6-right.effect.{n}" for n in (1, 2, 4))
	return ids


PLAN = _plan()
_LANE = "the front end of the shooter lane's slot"
_HOLE = "the ball's hole in the board; the coil and the switch hang below it"
_BUMPER = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the board"
_DROP = "the drop target's face where it stands in the board"
_SIGN = "the round light in the sign on the building, over the ramp's entrance"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the window in the board; the bulb stands in a socket below it" for n in WINDOWS if n not in (7, 9, 18)},
	**{("lamp", n): "the two windows in the board; one bulb stands below each" for n in (9, 18)},
	("lamp", 7): f"the first placement is {_LANE}, over which the plastic gun of the ball launcher holds one bulb about 0.01 to the right; the second is the FIRE UZI window, with the other bulb below it",
	**{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()}, **{("lamp", n): _SIGN for n in (41, 42, 43)},
	("lamp", 27): "the round red lamps in the two SUPER SPIN signs, which stand over the spinners",
	("lamp", 44): "the red dome in the front of the building",
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	**{("switch", n): "the stand-up target's face where it stands in the board" for n in (17, 18, 19, 20)}, **{("switch", n): _DROP for n in (25, 26, 27, 33, 34, 35)},
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _HOLE for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	("switch", 10): "the front end of the ball trough, where a drained ball rests on the outhole switch", ("solenoid", 1): "the front end of the ball trough, where the outhole kicker strikes the drained ball",
	("switch", 11): "the switch's wire in the slot of the ball trough", ("switch", 12): "the switch's wire in the slot of the ball trough",
	("switch", 13): "the rear end of the ball trough's slot, where the ball next to be served rests", ("solenoid", 2): "the rear end of the ball trough's slot, from which the coil lifts the ball into the shooter lane",
	("switch", 39): "the slot in the board in which the stand-up target stands", ("switch", 52): "the leaf switch behind the rubber",
	**{("switch", n): "the middle of the spinner's axle, which the manual's switch drawing draws; the switch stands on the bracket at its outer end" for n in (47, 48)},
	("switch", 49): "the table's gate over the ramp's entrance, whose switch block the manual's switch drawing draws", ("switch", 50): "the table's gate at the ramp's exit, beside the ramp's open end",
	("solenoid", 6): "the middle one of the three drop targets that it raises", ("solenoid", 7): "the middle one of the three drop targets that it raises",
	("solenoid", 9): "two clip sockets on brackets under the building, the rear one first, and the building's front, behind which two more sockets stand beside lamp 44",
	("solenoid", 11): "the playfield bulbs that the relay switches, each its socket's hole in the board or the bulb itself on a lane guide or slingshot; the relay is on the power supply board",
	("solenoid", 12): _LANE + ", where the launcher's plunger strikes the ball; the coil lies in the cut-out in front of it",
	("solenoid", 16): f"the FIRE UZI window, with two sockets below it, and {_LANE}: the third socket is in the gun over the lane, about 0.045 nearer the player",
	("solenoid", 22): "the end of the left outlane in front of the kicker, where the plunger strikes the ball; the coil lies about 0.015 nearer the player",
	**{("solenoid", n): "the window in the board, with two sockets below it" for n in (25, 29, 31)},
	("solenoid", 26): "the hole of the dome on the left side, and the three domes on the back panel from right to left",
	("solenoid", 27): "the window in the board, with two sockets below it, and the hole of the blue dome", ("solenoid", 32): "the window in the board, with two sockets below it, and the hole of the blue dome",
	("solenoid", 28): "the window in the board, the hole of the red dome and the socket of the blue dome on its bracket",
	("solenoid", 30): "the window in the board, the hole of the blue dome and the hole of the red dome",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Lethal Weapon 3 (Data East 1992)", driver="lw3_208", definition=Path("machines/partial/data-east/lethal-weapon-3-1992.json"),
	geometry=Path("tools/seeds/data-east/lethal-weapon-3-1992-geometry.json"), geometry_sha256="c857f93035dbd37df66a4d5880180fd087bd5e1da0c80c55876f9bae2775b859",
	register=Path("tools/seeds/data-east/lethal-weapon-3-1992-photo-register.json"), register_sha256="cd4634ec07da0af9ce7c8324c6274326c8e155c02825fc763687937b37914516",
	table=placements.Table(source=TABLE, folder=Path("data-east/lethal-weapon-3-1992"), filename="Lethal Weapon 3 (Data East 1992) VPW 2.0.vpx",
		sha256="915b733234b95497e2b47d4cfaa47e6c9fdea535d768ad61b54242419b734a52", size=374038528, manifest_sha256="cfe65ea4f5f784cb582cd29445bc662bbca4e4312c046ed748d98a6a6607a421",
		file_count=2135, byte_count=842643935, script_sha256="d6c42eb3bd059ccc8126aa2ba27972ff59beb77ec53cf2efca6c1a9f6a204f11", extracted="vpxtool-extract"),
	page_sources={"photos/pinside-threads/": THREADS, "photos/pinside-gallery/": GALLERY, "/location-drawings/": MANUAL, "vpxtool-extract/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN if key != ("solenoid", 11)}, roles={("solenoid", 11): "emitter"}, published_ids=_published_ids(PLAN))
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def matched(root: Path) -> dict[str, register.Point]:
	"""The places of the flat parts that the cameras are fitted to, and of the table's objects."""
	geometry, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size = (frame["image"]["width"], frame["image"]["height"])
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	points = {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in frame["reads"].items()} | objects
	points.update({name: (item["x"], item["y"]) for name, item in register.evaluate(seed, objects)["positions"].items()})
	return points


def located(root: Path) -> dict[str, Any]:
	"""The raised parts, seen by cameras that are fitted to the reads of the playfield picture and to register positions."""
	return cameras.evaluate(camera_seed(root), matched(root))


def drawn_parts(root: Path) -> dict[int, dict[str, Any]]:
	"""The switches that the manual's drawing draws. The drawing is fitted to the board through its windows and slots, those near the part left out.

	A switch takes the table object's place. The drawn part has to lie within the register's limit of it, and the drawing's controls have to enclose it.
	"""
	geometry, seed = placements.read_seeds(GAME, root)
	objects, result = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}, {}
	pairs = {DRAWING: register._pairs(seed, DRAWING, objects)}
	for number, (name, read) in DRAWN.items():
		point = objects[name]
		(drawn,), _ = register._locate(seed, pairs, DRAWING, [read], point)
		controls = [target for _, target in pairs[DRAWING] if register.distance(target, point) >= register.HOLD_OUT]
		offset, enclosed = round(register.distance(drawn, point), 4), register.inside(point, register.hull(controls))
		if not enclosed or offset > seed["limit"]:
			raise RuntimeError(f"{MACHINE_ID}: the drawing does not confirm switch {number}: {offset} apart, enclosed {enclosed}")
		result[number] = {"object": name, "read": read, "x": round(point[0], 6), "y": round(point[1], 6), "drawn": [round(drawn[0], 3), round(drawn[1], 3)], "offset": offset}
	return result


def drawn_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	devices, rows = placements.devices_by_key(definition), []
	for number, item in drawn_parts(root).items():
		device = devices["switch", number]["id"]
		rows.append({"group": "switch", "address": number, "device_id": device, "placement_id": f"{device}.sensor", "part": item["read"], "role": "sensor", "x": item["x"], "y": item["y"], "status": "observed" if number == OPEN_END else "validated",
			"projection": PROJECTIONS["switch", number], "source_refs": [TABLE, MANUAL]})
		if number == OPEN_END:
			rows[-1]["reason"] = (f"the manual's switch drawing draws the open end of the ramp {item['offset']} from the table's gate, but not the switch itself. One photograph each of two machines (`m1a`, `m2a`) shows its wire in a slot of the ramp's "
				"rear wall at that end, and no second photograph of either machine shows it clearly. Resolution path: a second sharp photograph of the ramp's exit on either machine, from another side")
	return rows


def lens_models(root: Path) -> dict[str, dict[str, list[float]]]:
	"""The cameras under every lens tried: each photograph as the seed has it, or one lens for all photographs of a machine."""
	seed, points = camera_seed(root), matched(root)
	bounds, models = seed["bounds"], {}
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [points[name][0] * bounds[0], points[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		own = cameras.solve_camera(photo["start"], size, controls, photo.get("focal"))
		models.setdefault("the seed's lens", {})[key] = own
		for lens, title in zip(COMMON_LENS[photo["machine"]], ("common lens", "common lens without distortion")):
			for share in FOCAL_SHARES:
				fixed = [lens[0] * share * max(size) / 1000, lens[1]]

				def residuals(free: list[float], fixed: list[float] = fixed, size: tuple[int, int] = size, controls: list[Any] = controls) -> list[float]:
					return [offset for pixel, point in controls for offset in map(operator.sub, cameras.image_of(fixed + free, size, point), pixel)]
				free = cameras.least_squares(residuals, own[2:], cameras.CAMERA_STEPS[2:])
				models.setdefault(title if share == 1 else f"{title}, focal length {share - 1:+.0%}", {})[key] = fixed + free
	return models


def _place(views: list[tuple[list[float], tuple[int, int]]], pixels: list[tuple[float, float]], near: list[float], bounds: list[float]) -> list[float]:
	def residuals(point: list[float]) -> list[float]:
		return [offset for (camera, size), pixel in zip(views, pixels) for offset in map(operator.sub, cameras.image_of(camera, size, point), pixel)]
	point = cameras.least_squares(residuals, [near[0] * bounds[0], near[1] * bounds[1], -near[2]], [1.0, 1.0, 1.0])
	return [point[0] / bounds[0], point[1] / bounds[1], -point[2]]


def read_errors(seed: dict[str, Any], part: str) -> dict[str, float | None]:
	"""On every photograph of the part the largest distance in pixels between two readers; None where no later reader was sure of it."""
	later = seed["second_reads"]["photos"]
	errors: dict[str, float | None] = {}
	for key, read in seed["parts"][part]["reads"].items():
		reads = [seed["photos"][key]["reads"][read], *later.get(key, {}).get(read, ())]
		errors[key] = round(max(math.dist(a, b) for a, b in itertools.combinations(reads, 2)), 1) if len(reads) > 1 else None
	return errors


def _stability(seed: dict[str, Any], models: dict[str, dict[str, list[float]]], points: dict[str, register.Point], pair: tuple[str, str]) -> dict[str, Any]:
	bounds, panel = seed["bounds"], pair[0].startswith("dome-back")
	axes, limit = (0,) if panel else (0, 1), PANEL_LIMIT if panel else seed["limit"]
	seen = [name for name in pair if name in seed["parts"]]
	errors = {name: read_errors(seed, name) for name in seen}
	confirmed = all(any(value is not None for value in item.values()) for item in errors.values())
	error = max(SMALLEST_READ_ERROR, *(value for item in errors.values() for value in item.values() if value is not None))
	ways = [(1.0,), (-1.0,)] if panel else [(math.cos(math.radians(angle)), math.sin(math.radians(angle))) for angle in range(0, 360, 5)]
	amounts = {"lenses only": 0.0, "1 px": 1.0, "read error": error}
	worst, mixed, depths = {title: (0.0, "") for title in amounts}, 0.0, []
	for title, lens in models.items():
		places, moves, mixtures = [], [], []
		for side, name in zip((1, -1), pair):
			if name not in seed["parts"]:
				places.append([*points[name], 0.0])
				mixtures.append([places[-1]])
				continue
			reads = seed["parts"][name]["reads"]
			views = [(lens[key], (seed["photos"][key]["image"]["width"], seed["photos"][key]["image"]["height"])) for key in reads]
			pixels = [tuple(seed["photos"][key]["reads"][read]) for key, read in reads.items()]
			place = cameras.locate([(*view, pixel) for view, pixel in zip(views, pixels)], tuple(bounds))[0]
			places.append(place)
			deep = 0.0
			for index, (x, y) in enumerate(pixels):
				# What one pixel in x and one in y of this read move the place by.
				moved = [_place(views, [*pixels[:index], step, *pixels[index + 1:]], place, bounds) for step in ((x + 1, y), (x, y + 1))]
				moves.append([[side * (point[axis] - place[axis]) for axis in axes] for point in moved])
				deep += math.hypot(*(point[1] - place[1] for point in moved))
			depths += [place[1] - error * deep, place[1] + error * deep]
			later = seed["second_reads"]["photos"]
			choices = [[pixel, *map(tuple, later.get(key, {}).get(read, ()))] for (key, read), pixel in zip(reads.items(), pixels)]
			mixtures.append([_place(views, list(chosen), place, bounds) for chosen in itertools.product(*choices)])
		apart = [places[0][axis] - places[1][axis] for axis in axes]
		for amount, pixels_moved in amounts.items():
			for way in ways:
				reached = sum(map(operator.mul, apart, way)) + pixels_moved * sum(math.hypot(*(sum(map(operator.mul, step, way)) for step in move)) for move in moves)
				worst[amount] = max(worst[amount], (reached, title))
		mixed = max([mixed, *(math.hypot(*(a[axis] - b[axis] for axis in axes)) for a, b in itertools.product(*mixtures))])
	result = {
		"sources": list(pair), "compared": "along the panel" if panel else "in the plane of the board", "limit": limit, "reader_distances": errors, "read_error": error,
		"seen_by_a_second_reader": confirmed, "disagreement": {amount: round(value, 4) for amount, (value, _) in worst.items()}, "worst_lens": worst["read error"][1],
		"mixed_reads": round(mixed, 4), "stable": confirmed and round(worst["read error"][0], 4) <= limit,
	}
	if panel:
		# A part on the panel also has to stay on it, whatever the lens and the reads.
		result["depth"] = [round(min(depths), 4), round(max(depths), 4)]
		result["stable"] = result["stable"] and max(map(abs, result["depth"])) <= cameras.PANEL_DEPTH
	return result


@functools.lru_cache(maxsize=2)
def _stabilities(root: Path, digests: tuple[str, ...]) -> str:
	seed, models, points = camera_seed(root), lens_models(root), matched(root)
	return json.dumps({name: _stability(seed, models, points, pair) for name, pair in (SOURCES | FURTHER).items()})


def stability(root: Path) -> dict[str, dict[str, Any]]:
	"""Whether the two sources of every raised part still agree when the lenses are changed and the reads are moved.

	``disagreement`` moves every read by the part's read error at once, in the worst directions, under every lens; the first
	reader's distance to a later one is the read error, and each read moves by it in the direction that hurts most. A move
	of a read shifts the place in proportion, so the worst case adds up the shifts of the single reads. A part on the back
	panel is compared along the panel and has to stay within the panel's depth under the same moves. ``mixed_reads`` takes any reader's own read on each photograph instead; it is
	reported and decides nothing, and so do the pairs of ``FURTHER``.
	"""
	return json.loads(_stabilities(root, tuple(placements.sha(root / path) for path in SEEDS)))


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	seed, seen, settled, devices, rows = camera_seed(root), located(root)["parts"], stability(root), placements.devices_by_key(definition), []
	for key, parts in sorted(RAISED.items()):
		device, role = devices[key]["id"], placements.ROLES[key[0]]
		for published, part in parts:
			photos = {THREADS if "/pinside-threads/" in seed["photos"][name]["image"]["path"] else GALLERY for source in SOURCES[part] if source in seed["parts"] for name in seed["parts"][source]["reads"]}
			row = {"group": key[0], "address": key[1], "device_id": device, "placement_id": published or f"{device}.{role}", "part": part, "role": role, "x": seen[part]["x"], "y": seen[part]["y"],
				"status": "validated" if settled[part]["stable"] else "observed", "projection": PROJECTIONS[key], "source_refs": [TABLE, *sorted(photos), MANUAL]}
			if row["status"] == "observed":
				row["reason"] = open_reason(settled[part])
			rows.append(row)
	return rows


def open_reason(item: dict[str, Any]) -> str:
	"""Why a raised part is not settled."""
	reached, error, depth = item["disagreement"]["read error"], item["read_error"], item["depth"]
	reasons = [text for text, failed in (
		(f"the places can lie {reached} apart, more than the {item['limit']} allowed", reached > item["limit"]),
		(f"the lines of sight meet up to {depth[1]} in front of the rear edge, more than the {cameras.PANEL_DEPTH} within which the panel's parts stand", max(map(abs, depth)) > cameras.PANEL_DEPTH)) if failed]
	return (f"the two machines' photographs put it within {item['disagreement']['lenses only']} of each other {item['compared']} under every lens tried, but the readers differ by up to {error} pixels, "
		f"and with every read moved by that much {' and '.join(reasons)}. "
		"Resolution path: a sharp photograph, or two from different sides, of the mirrored back panel of a further machine, on which the domes and a dozen parts of the board show")


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, rows = placements.devices_by_key(definition), drawn_rows(definition, root) + raised_rows(definition, root)
	later = []
	for row in rows:
		key, device = (row["group"], row["address"]), devices[row["group"], row["address"]]
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
		elif "spatial" in device:
			device["spatial"]["placements"].append(entry)
			device["spatial"]["status"] = "observed" if "observed" in (row["status"], device["spatial"]["status"]) else row["status"]
		else:
			device["spatial"] = {"status": row["status"], "placements": [entry]}
			device["physical"]["notes"] += f" Position: {row['projection']}."
	placements.apply(GAME, definition, root)
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		if entry["provenance"]["status"] == "observed":
			device["spatial"]["status"] = "observed"
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, seen = placements.report(GAME, definition, root), camera_seed(root), located(root)
	raised = drawn_rows(definition, root) + raised_rows(definition, root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["placement_count"] += len(raised)
	still_open = [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in raised if row["status"] == "observed"]
	if still_open:
		data["unresolved"] += still_open
		data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
		if definition["coverage"]["status"] != "partial":
			raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	data["raised"] = {"drawn": {str(number): item for number, item in drawn_parts(root).items()}, "lenses_tried": {"common": COMMON_LENS, "focal_shares": list(FOCAL_SHARES), "smallest_read_error": SMALLEST_READ_ERROR}, "second_reads": seed["second_reads"]["read_by"], "stability": stability(root), "limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "parts": seen["parts"], "placements": raised, "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in seen["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	"""The audit in prose; the raised parts stand after what the shared module writes."""
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['photos'])} photographs of assembled machines locate what stands above the board. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines "
		f"of sight of two or more photographs of one machine meet. Another machine or the table's object has to agree within {raised['limit']}, on the upright back panel within {PANEL_LIMIT} along the panel.", "",
		"| Photograph | Machine | Controls | Largest offset, pixels |", "| --- | --- | ---: | ---: |",
		*(f"| `{key}` {photo['image'].rsplit('/', 1)[-1]} | {photo['machine']} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in raised["photos"].items()), "",
		"Every settled place also has to survive a stability test. All photographs of a machine get one common lens, with and without distortion, and its focal length is moved to "
		+ ", ".join(str(share) for share in FOCAL_SHARES[1:]) + " of its value. A second reader measured the parts on new tiles without the first result. Every read of a part is then moved by the largest "
		"distance between two readers, at least one pixel, all at once and each in the direction that hurts most. "
		f"A dome on the back panel is compared along the panel, and its lines of sight also have to meet within {cameras.PANEL_DEPTH} of the rear edge under the same moves. The last column takes any reader's own read on each photograph; it decides nothing.", "",
		"| Part | Sources | Compared | Read error, pixels | Apart, lenses only | Apart, 1 px | Apart, read error | Limit | Readers mixed | Result |", "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
	for name, item in raised["stability"].items():
		apart = item["disagreement"]
		lines.append(f"| `{name}` | {' and '.join(f'`{source}`' for source in item['sources'])} | {item['compared']} | {item['read_error']} | {apart['lenses only']} | {apart['1 px']} | {apart['read error']} | {item['limit']} | {item['mixed_reads']} | "
			f"{'reported only' if name in FURTHER else 'settled' if item['stable'] else 'open'} |")
	lines += ["", "The depths in front of the rear edge at which the lines of sight to the domes meet, over every lens with every read moved by the read error:", "",
		*(f"- `{name}`: {item['depth'][0]} to {item['depth'][1]}" for name, item in raised["stability"].items() if "depth" in item)]
	parts = raised["parts"]
	lines += ["", "Two sources settle a part. The rows marked as reported only compare it with a further machine, the stripped one of the gallery (`-m5`), or with the other machine that shows it. The stripped machine agrees as read and under every lens. Its two photographs look at the sign from directions only 17 degrees apart, against 34 to 54 degrees on the other machines, so a moved read shifts its places farther.", "", "The places of every part, by machine:", "", "| Part | x | y | Height | Photographs | Check |", "| --- | ---: | ---: | ---: | ---: | --- |"]
	for name, item in parts.items():
		check = f"{item['offset']} from `{item.get('agrees_with') or item['object']}`" if "offset" in item else "-"
		lines.append(f"| `{name}` | {item['x']} | {item['y']} | {item['height']} | {item['photos']} | {check} |")
	lines += ["", "The spinners and the ramp's gates are the table's objects. The manual's switch location drawing, printed page 25, draws the spinners and the switch over the ramp's entrance. Of the ramp's exit it draws the open end, not the switch, "
		"so switch 50 stays open. The drawing's fit to the board leaves out the controls near the part, and the rest enclose it:", "",
		"| Switch | Table object | Place | On the drawing | Apart |", "| ---: | --- | --- | --- | ---: |"]
	for number, item in raised["drawn"].items():
		lines.append(f"| {number} | `{item['object']}` | {item['x']}, {item['y']} | {item['drawn'][0]}, {item['drawn'][1]} | {item['offset']} |")
	lines += ["", "Pictures that were read and not used:", "",
		*(f"- `{name}`: {reason}." for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (base := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = base / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

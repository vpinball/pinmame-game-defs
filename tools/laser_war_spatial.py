"""Laser War (Data East 1987) placements: a photo register over the retained table's playfield picture, and cameras for the parts above the board and on the back panel."""
from __future__ import annotations

import itertools
import math
from pathlib import Path
from typing import Any, Callable

import aimed_lamps
from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

register = placements.register

MACHINE_ID = "data-east.laser-war.1987"
TABLE = "vpx-table.laser-war-vr-2-0"
MANUAL = "manual.data-east.laser-war.1987"
PHOTOS = "photos.laser-war.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "2e69a2afd2eb007add19546af96fa4c812a4b14bfdb0ab26921e22b8601bb96d"
RENDER_MANIFEST = "3d11eb7f4791ad8535269b424e5d41325f71756d5d4689101b0acea3ba721424"
CAMERAS = Path("tools/seeds/data-east/laser-war-1987-photo-cameras.json")
CAMERAS_SHA = "a1c45d9ea45033bc8a03ae2417d552154d3e6745916e26355eb6417fd54075c9"
CANNON = "tools/seeds/data-east/laser-war-1987-aimed-lamps.json"
PANEL_MANIFEST = "3acd0d35e876a30dd24703e4550a8080065c60f341ea5c45b10788dc4f175c78"
DRAWING = "drawing"
GAME_RELAY = 11

# The playfield's holes for general illumination, then the bulb in each pop bumper.
ILLUMINATION = (*(f"gi-hole-{n:02d}" for n in range(1, 27)), "bumper-43", "bumper-45", "bumper-44")
INSERTS = (*range(3, 9), *range(12, 41), *range(42, 49), *range(50, 65))
STARS = (26, 34, 39, 48, 49, 50)
LANES = (17, 18, 19, 20, 40, 41, 42, 52)
EJECTS = {25: 12, 33: 13, 38: 14}
BUMPERS = {43: 17, 44: 18, 45: 19}
HOT_DOGS = {2: 19, 3: 27, 4: 35}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"trough-switch-{n}" for n in (10, 11, 12)}
	plan.update({("switch", n): f"lane-slot-{n}" for n in LANES})
	plan.update({("switch", n): f"star-{n}" for n in STARS})
	plan.update({("switch", n): f"eject-hole-{n}" for n in EJECTS})
	plan.update({("switch", n): f"bumper-{n}" for n in BUMPERS})
	plan.update({("switch", 13): "outhole-blade", ("switch", 27): "red-spinner-hole", ("switch", 51): "yellow-spinner-hole", ("switch", 21): ("ten-point-hole-front", "ten-point-hole-rear"),
		("switch", 14): ("right-slingshot-hole-rear", "right-slingshot-hole-front"), ("switch", 15): ("left-slingshot-hole-rear", "left-slingshot-hole-front")})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan[("lamp", 41)] = ("insert-41-left", "insert-41-right")
	plan.update({("solenoid", output): f"eject-hole-{switch}" for switch, output in EJECTS.items()})
	plan.update({("solenoid", output): f"bumper-{switch}" for switch, output in BUMPERS.items()})
	plan.update({("solenoid", output): f"insert-{lamp}" for output, lamp in HOT_DOGS.items()})
	plan.update({("solenoid", 1): "insert-8", ("solenoid", 9): "trough-exit", ("solenoid", GAME_RELAY): ILLUMINATION, ("solenoid", 15): "lane-slot-17", ("solenoid", 16): "outhole-blade",
		("solenoid", 20): "left-slingshot-arm", ("solenoid", 21): "right-slingshot-arm", ("solenoid", 25): "insert-7", ("solenoid", 26): "insert-12"})
	return plan


_TROUGH = "the point where the switch's wire enters the ball trough; the switch stands beside it below the board"
_EJECT = "the eject hole; the switch's arm reaches into it from the assembly below the board"
_SLING = "the two holes for the leaf switches behind the slingshot's rubber, the rear one first"
_BENT = "Its sleeved sockets stand on brackets below it that can be bent, and they stand elsewhere on each machine photographed, so the lamps take the insert's place"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover's wire" for n in LANES}, **{("switch", n): "the round hole of the star rollover, whose button stands in it" for n in STARS},
	**{("switch", n): _TROUGH for n in (10, 11, 12)}, **{("switch", n): _EJECT for n in EJECTS}, **{("switch", n): "the pop bumper's centre" for n in BUMPERS}, **{("switch", n): _SLING for n in (14, 15)},
	("switch", 13): "the free end of the switch's blade, which reaches over the outhole",
	**{("switch", n): "the hole through which the spinner's wire works the switch below the board; the vane hangs about 0.05 of the board's width to the side" for n in (27, 51)},
	("switch", 21): "the two round holes through which the wires of the two switches pass, the front one first; each switch stands on the board beside its hole, behind a rubber",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS}, ("lamp", 41): "the two inserts, the left one first; a bulb stands below each",
	("lamp", 8): "the large insert in the middle of the board, which it shares with the four lamps of the explosion flash, output 1",
	("solenoid", 1): f"the large insert in the middle of the board, which it shares with lamp 8. {_BENT}",
	**{("solenoid", n): f"the hot dog insert, which it shares with lamp {lamp}. {_BENT}" for n, lamp in HOT_DOGS.items()},
	("solenoid", 9): "the slot through which the arm lifts the ball out of the trough into the shooter lane; the coil hangs below the board",
	("solenoid", GAME_RELAY): "the 26 holes in the board that carry a socket of the general illumination, then one bulb in the red, the blue and the yellow pop bumper",
	**{("solenoid", n): "the eject hole, where the coil's arm strikes the ball; the coil hangs below the board" for n in EJECTS.values()},
	("solenoid", 15): "the slot of the lane's rollover. The relay is on a small board below the playfield; the kickback coil that it fires stands at the foot of the lane, in front of the slot, and throws the ball back up the lane over it",
	("solenoid", 16): "the outhole, at the end of the switch's blade; the coil below it kicks the ball from there into the trough",
	**{("solenoid", n): "the pop bumper's centre; the coil is in its body below the board" for n in BUMPERS.values()},
	**{("solenoid", n): "the slot of the slingshot's arm; the coil hangs below the board" for n in (20, 21)},
	("solenoid", 25): "for the front lamp, the Ramp Multiplier insert, which it shares with lamp 7", ("solenoid", 26): "for the front lamp, the Green Shield insert, which it shares with lamp 12",
}
PLAN = _plan()
# Parts above the board or on the back panel: key -> (number of the placement, part in the camera seed, what it is).
_TARGET = "the middle of the target's face"
_COVER = "the rear screw of the cannon's cover; the bulbs stand below the cover around it"
RAISED: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	**{("switch", n): ((1, f"target-{n}", _TARGET),) for n in (22, 23, 24, 30, 31, 32, 35, 36, 37)},
	("switch", 29): ((1, "ramp-switch", "the slot in the ramp through which the switch's wire reaches"),),
	**{("lamp", n): ((1, "cannon-cover", _COVER),) for n in (9, 10, 11)},
	("solenoid", 5): ((1, "cannon-cover", _COVER),),
	("solenoid", 6): ((1, "dome-yellow-rear", "the cap of the yellow dome at the rear"), (2, "dome-yellow-front", "the cap of the yellow dome beside the W lane")),
	("solenoid", 7): ((1, "dome-red-rear", "the cap of the red dome in the rear corner"), (2, "dome-red-left", "the cap of the red dome at the left edge")),
	("solenoid", 8): ((1, "dome-blue-right", "the cap of the blue dome at the right edge"), (2, "lens-right", "the foot of the right lens on the back panel")),
	("solenoid", 25): ((2, "lens-middle", "the foot of the middle lens on the back panel"),), ("solenoid", 26): ((2, "lens-left", "the foot of the left lens on the back panel"),),
}
# Part -> what the coil location drawing shows of it. The drawing spaces the three lenses of the back panel evenly across its margin, so it says nothing of their places.
DRAWN = {"dome-red-rear": "circle of the rear red dome", "dome-yellow-rear": "circle of the rear yellow dome", "dome-yellow-front": "cap of the front yellow dome", "dome-red-left": "cap of the left red dome",
	"dome-blue-right": "cap of the right blue dome", "cannon-cover": "circle of the cannon"}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "emitter"}
DEVICES = {"switch": "switch.matrix", "lamp": "lamp.matrix", "solenoid": "coil.driver"}


def _device(key: placements.Key) -> str:
	return f"{DEVICES[key[0]]}-{key[1]}"


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Laser War (Data East 1987)", driver="lwar_a83", definition=Path("machines/author-ready/data-east/laser-war-1987.json"),
	geometry=Path("tools/seeds/data-east/laser-war-1987-geometry.json"), geometry_sha256="0ec628a332c06a9e68f7c9def45ee03e0f4133b2c597771cb49049f9a36d8a5f",
	register=Path("tools/seeds/data-east/laser-war-1987-photo-register.json"), register_sha256="55ee28d0054b515b355cfd51f1ee4314511abd876b9424b457cf99141ab2ae4e",
	table=placements.Table(source=TABLE, folder=Path("data-east/laser-war-1987"), filename="Laser War (Data East 1987) w VR Room v2.0.vpx",
		sha256="43b88ba675a1e8430d822930100c386f5cf63c2e18fa048b339cf54eb4fed586", size=132730880, manifest_sha256="dd849ba38180cb766f897b756af785aad1e558e6e7f0c36d86dc5ce501a5093e",
		file_count=2927, byte_count=163816471, script_sha256="18c2679106173f13dc4a2b38f3d41e76c6be9d86f0637be04a6c6b8ec749d163", extracted="vpxtool-extract"),
	frame_picture="a redrawn picture of the whole board that the table draws edge to edge",
	page_sources={"photos-20270101/": PHOTOS, "vpxtool-extract/": TABLE, "manual-renders-20270101/": MANUAL},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "panel-foot-reads-20270101", PANEL_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "manual-renders-20270101", RENDER_MANIFEST)),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	published_ids={key: tuple(f"{_device(key)}.placement-{n}" for n in range(1, 2 if isinstance(names, str) else len(names) + 1)) for key, names in PLAN.items()},
	roles={("solenoid", n): "emitter" for n in (1, *HOT_DOGS, GAME_RELAY, 25, 26)})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _objects(root: Path, seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The artwork that holds the cameras, and the table's objects that check the parts."""
	geometry = placements.read_seeds(GAME, root)[0]
	return {**{name: tuple(point) for name, point in seed["artwork"].items()}, **{name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}}


def seen(root: Path) -> dict[str, Any]:
	"""Every part above the board as the cameras see it; a part too far from its table object, or outside the controls, stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, _objects(root, seed))


def stable(root: Path) -> dict[str, Any]:
	"""How far each part moves from its measured place with the lenses that the controls allow and with the difference between two readers; slow, so tests run it only with the retained evidence."""
	seed = camera_seed(root)
	bare = {**seed, "parts": {name: {k: v for k, v in part.items() if k != "object"} for name, part in seed["parts"].items()}}
	return stability.measure(bare, _objects(root, seed), list(seed["parts"]), lens_range="controls")


def _on_panel(camera: list[float], size: tuple[float, float], pixel: list[float], depth: float, bounds: tuple[float, float]) -> float:
	"""The place along the panel that a photograph sees at a pixel, with the panel at a given depth."""
	def residuals(point: list[float]) -> list[float]:
		seen = cameras.image_of(camera, size, [point[0], depth * bounds[1], point[1]])
		return [seen[0] - pixel[0], seen[1] - pixel[1]]
	point = cameras.least_squares(residuals, [bounds[0] / 2, -80.0], [1.0, 1.0])
	if math.hypot(*residuals(point)) > 0.5:
		raise ValueError("the pixel does not look at the panel")
	return point[0] / bounds[0]


def _machine_on_panel(seed: dict[str, Any], key: str, camera: list[float]) -> tuple[dict[str, float], dict[str, list[float]]]:
	"""The panel's depth for each reader, and the places of the lenses for every mixture of the readers, from one photograph alone."""
	photo, panel, bounds = seed["photos"][key], seed["panel"], tuple(seed["bounds"])
	size = (photo["image"]["width"], photo["image"]["height"])
	depth = {reader: sum(cameras.locate_level(camera, size, (read["column"], read[reader]), 0.0, bounds)[1] for read in panel["foot"][key]) / len(panel["foot"][key]) for reader in ("first", "second")}
	return depth, {lens: [_on_panel(camera, size, pixel, depth[reader], bounds) for pixel in reads.values() for reader in depth] for lens, reads in panel["lenses"][key].items()}


def panel(root: Path) -> dict[str, Any]:
	"""Where each machine, by itself, has the lenses of the back panel: the middle over the readers, and the distance from the recorded place."""
	seed = camera_seed(root)
	objects, places, found = _objects(root, seed), seen(root)["parts"], {}
	for key in (*seed["panel"]["agree"], *seed["panel"]["others"]):
		photo = seed["photos"][key]
		controls = [(tuple(photo["reads"][read]), [objects[name][0] * seed["bounds"][0], objects[name][1] * seed["bounds"][1], 0.0]) for read, name in photo["controls"].items()]
		camera = cameras.solve_camera(photo["start"], (photo["image"]["width"], photo["image"]["height"]), controls, photo.get("focal"))
		depth, lenses = _machine_on_panel(seed, key, camera)
		found[key] = {"machine": photo["machine"], "controls": len(controls), "depth": round(sum(depth.values()) / 2, 3),
			"lenses": {lens: {"x": round(sum(spots) / len(spots), 3), "from_place": round(abs(sum(spots) / len(spots) - places[lens]["x"]), 3)} for lens, spots in lenses.items()}}
	return found


def panel_stable(root: Path) -> dict[str, dict[str, float]]:
	"""The same over every lens that the controls allow and every mixture of the two readers; slow. ``apart`` is the largest distance between two of the machines that agree, ``from_place`` the largest from the recorded place."""
	seed = camera_seed(root)
	objects, places, spots = _objects(root, seed), seen(root)["parts"], {}
	for key in seed["panel"]["agree"]:
		for camera in stability.lenses(seed["photos"][key], seed.get("levels", {}), tuple(seed["bounds"]), objects, "controls"):
			for lens, found in _machine_on_panel(seed, key, camera)[1].items():
				spots.setdefault(lens, {}).setdefault(key, []).extend(found)
	return {lens: {"apart": math.ceil(1000 * max(abs(a - b) for one, other in itertools.combinations(by.values(), 2) for a in one for b in other)) / 1000,
		"from_place": math.ceil(1000 * max(abs(a - places[lens]["x"]) for found in by.values() for a in found)) / 1000} for lens, by in spots.items()}


def _settled_panel(root: Path, seed: dict[str, Any]) -> dict[str, Any]:
	"""The machines one by one, refused unless those that settle the lenses agree along the panel for every lens and reader."""
	data, found = seed["panel"], panel(root)
	if len({seed["photos"][key]["machine"] for key in data["agree"]}) != len(data["agree"]) or len(data["agree"]) < 2:
		raise RuntimeError("the back panel needs photographs of two machines")
	for lens, item in data["places"].items():
		if max(item.values()) > data["limit"] or any(found[key]["lenses"][lens]["from_place"] > data["limit"] for key in data["agree"]):
			raise RuntimeError(f"{lens}: the machines do not put it at the same place along the panel")
	return found


def drawn(root: Path) -> dict[str, tuple[float, float]]:
	"""Where the coil location drawing has the domes and the cannon, through the fit of the register's page."""
	geometry, seed = placements.read_seeds(GAME, root)
	pairs = {DRAWING: register._pairs(seed, DRAWING, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()})}
	result = {}
	for part, read in DRAWN.items():
		(point,), _ = register._locate(seed, pairs, DRAWING, [read], (-1.0, -1.0))
		result[part] = (round(point[0], 3), round(point[1], 3))
	return result


def raised_rows(root: Path) -> list[dict[str, Any]]:
	seed, rows, drawing = camera_seed(root), [], drawn(root)
	parts, moved, limit = seen(root)["parts"], seed["stability"]["parts"], seed["limit"]
	for name, part in parts.items():
		if moved[name]["mixed"] > limit:
			raise RuntimeError(f"{name}: it moves farther than {limit}")
		base = name.removesuffix("-second").removesuffix("-third")
		if register.distance((part["x"], part["y"]), (parts[base]["x"], parts[base]["y"])) > limit:
			raise RuntimeError(f"{name}: it lies farther than {limit} from {base}")
	lenses = _settled_panel(root, seed)
	for part, point in drawing.items():
		if register.distance(point, (parts[part]["x"], parts[part]["y"])) > limit:
			raise RuntimeError(f"{part}: the coil location drawing has it at {point}")
	for key, items in sorted(RAISED.items()):
		for number, part, what in items:
			place = parts[part]
			count = sum(other == part or other.startswith(part + "-") for other in parts) if place["photos"] == 1 else place["photos"]
			note = f"{what}, {place['height']} units above the board, from {count} photographs through cameras; it moves by at most {moved[part]['mixed']} with the lenses and the readers"
			if "object" in place:
				note += f", and the table's `{place['object']}` lies {place['offset']} away"
			if part in drawing:
				note += f"; the coil location drawing has it at ({drawing[part][0]}, {drawing[part][1]})"
			if part in seed["panel"]["places"]:
				alone = ", ".join(f"{lenses[machine]['lenses'][part]['x']} ({lenses[machine]['machine']})" for machine in seed["panel"]["agree"])
				note += f"; taken one by one, each with its own camera and its own depth of the panel, {len(seed['panel']['agree'])} machines put it along the panel at {alone}, at most {seed['panel']['places'][part]['apart']} apart for every lens and reader"
			rows.append({"group": key[0], "address": key[1], "device_id": _device(key), "placement_id": f"{_device(key)}.placement-{number}", "part": part, "role": ROLES[key[0]], "x": place["x"], "y": place["y"],
				"status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	for identifier, place in aimed_lamps.places(CANNON, root).items():
		rows.append({"group": "lamp", "address": 49, "device_id": "lamp.matrix-49", "placement_id": identifier, "part": "cannon-cover", "role": "emitter", "x": place["x"], "y": place["y"],
			"status": place["status"], "projection": place["text"].rstrip("."), "source_refs": [aimed_lamps.source(CANNON, root)["id"], PHOTOS]})
	return sorted(rows, key=lambda row: (row["group"], row["address"], row["placement_id"]))


def _add(device: dict[str, Any], row: dict[str, Any]) -> None:
	spatial = device.setdefault("spatial", {"status": "validated", "placements": []})
	spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": list(row["source_refs"])}})
	device["physical"]["notes"] += f" Position of `{row['placement_id']}`: {row['projection']}."


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, rows = {d["id"]: d for kind in ("inputs", "outputs") for d in definition[kind]}, raised_rows(root)
	mixed = {_device(key) for key in PLAN if key in RAISED}
	for row in rows:
		if row["device_id"] not in mixed:
			_add(devices[row["device_id"]], row)
	placements.apply(GAME, definition, root)
	for row in rows:
		if row["device_id"] in mixed:
			_add(devices[row["device_id"]], row)
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, photographed = placements.report(GAME, definition, root), camera_seed(root), seen(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["seeds"][CANNON] = placements.sha(root / CANNON)
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"],
		"panel": {**{key: seed["panel"][key] for key in ("limit", "agree", "others", "what", "others_say", "places")}, "machines": panel(root), "reads": {"directory": f"{MACHINE_ID}/panel-foot-reads-20270101", "manifest_sha256": PANEL_MANIFEST}},
		"cannon": {"seed": CANNON, "measured": aimed_lamps.measure(CANNON, root)},
		"drawing": {part: list(point) for part, point in drawn(root).items()}, "placements": raised_rows(root), "notes": seed["notes"], "other_sets": seed["other_sets"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["conflicts"] = []
	return data


def _cannon_rows(measured: dict[str, Any]) -> list[tuple[str, tuple[float, float] | None, tuple[float, float] | None]]:
	tips, screws = measured["lamps"]["49"]["machines"], measured["mounts"]["cover screw"]["machines"]
	return [(machine, *((found[machine]["x"], found[machine]["y"]) if machine in found else None for found in (tips, screws))) for machine in dict.fromkeys([*tips, *screws])]


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Parts above the board and on the back panel", "",
		f"{len(raised['placements'])} more placements, all `validated`, come from photographs through cameras: {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines, read by two readers who did not see each other's reads. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the two readers' reads and every lens that the controls allow.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Table object, distance | Mixed | Worst | Drawing |", "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |"]
	for name, p in raised["parts"].items():
		moved, place = raised["stability"]["parts"][name], raised["drawing"].get(name)
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {p['object'] + ', ' + str(p['offset']) if 'object' in p else '-'} | {moved['mixed']} | {moved['worst']} | {f'({place[0]}, {place[1]})' if place else '-'} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "### The lenses of the back panel, machine by machine", "", raised["panel"]["what"], "",
		"| Photograph | Machine | Controls | Depth of the panel | " + " | ".join(f"{lens}, x | from the recorded place" for lens in raised["panel"]["places"]) + " |", "| --- | --- | ---: | ---: |" + " ---: | ---: |" * len(raised["panel"]["places"]),
		*(f"| `{key}`{'' if key in raised['panel']['agree'] else ', settles nothing'} | {item['machine']} | {item['controls']} | {item['depth']} | " + " | ".join(f"{item['lenses'][lens]['x']} | {item['lenses'][lens]['from_place']}" for lens in raised["panel"]["places"]) + " |" for key, item in raised["panel"]["machines"].items()), "",
		f"The limit along the panel is {raised['panel']['limit']}. Over every lens that the controls allow and every mixture of the two readers, the {len(raised['panel']['agree'])} machines stand at most " + ", ".join(f"{item['apart']} apart on {lens} ({item['from_place']} from its recorded place)" for lens, item in raised["panel"]["places"].items()) + ".", "", raised["panel"]["others_say"],
		"", "### The cannon, machine by machine", "", "| Machine | Tip of the barrel | Rear screw of the cover |", "| --- | --- | --- |",
		*(f"| {machine} | {f'({tip[0]}, {tip[1]})' if tip else '-'} | {f'({screw[0]}, {screw[1]})' if screw else '-'} |" for machine, tip, screw in _cannon_rows(raised["cannon"]["measured"])), "", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		"For comparison:", "", *(f"- {text}" for text in raised["other_sets"]), "", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

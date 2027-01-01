"""Teenage Mutant Ninja Turtles (Data East 1991) placements: a photo register over the retained table's playfield picture, cameras for the parts above the board and on the back panel, and the manual's drawing of the ramp."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

register = placements.register

MACHINE_ID = "data-east.teenage-mutant-ninja-turtles.1991"
SLUG = "teenage-mutant-ninja-turtles-1991"
TABLE = "vpx-table.teenage-mutant-ninja-turtles-1.2.2"
MANUAL = "manual.data-east.teenage-mutant-ninja-turtles.1991"
PHOTOS = "photos.teenage-mutant-ninja-turtles.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "e72a68f8ff72956e5eb498b94386ef9c7fd89f2c7e894ba84e62ec5680359d1b"
CAMERAS = Path(f"tools/seeds/data-east/{SLUG}-photo-cameras.json")
CAMERAS_SHA = "c10fb12f6d8c2393e069777a030478a738f819f17c506760192bf56d894b32f5"
ILLUMINATION_RELAY = 11

# Ids that the record had before it was curated. They stay; the other devices get an id from their address.
SWITCH_IDS = {
	**{n: f"switch.sw{n}" for n in (14, 17, 18, 19, 20, 32, 40, 50, 56)}, 10: "switch.drain", 11: "switch.creat-balls", 12: "switch.creat-balls-12", 13: "switch.creat-balls-13", 21: "switch.left-sling-shot", 22: "switch.right-sling-shot",
	25: "switch.double-target5", 26: "switch.double-target4", 27: "switch.double-target3", 28: "switch.double-target2", 29: "switch.double-target1", 30: "switch.double-target1-30", 33: "switch.double-target6", 34: "switch.double-target6-34",
	35: "switch.double-target7", 36: "switch.double-target8", 37: "switch.double-target8-37", 38: "switch.double-target9", 41: "switch.sewer-up-kick", 46: "switch.bumper2", 47: "switch.bumper1", 48: "switch.bumper3", 49: "switch.t49", 55: "switch.t55",
}
LAMP_IDS = {n: f"lamp.l{n}a" for n in (26, 29, 34, 37)}
COIL_IDS = {1: "coil.kisort", 2: "coil.kick-ball-to-lane", 4: "coil.sol-autofire", 7: "coil.sewer-up-kick", 11: "coil.sol-gi", 16: "coil.sewer-open", 22: "coil.sol-pizza-spin"}


def device_id(key: placements.Key) -> str:
	group, number = key
	return {"switch": SWITCH_IDS.get(number, f"switch.sw{number}"), "lamp": LAMP_IDS.get(number, f"lamp.l{number}"), "solenoid": COIL_IDS.get(number, f"coil.driver-{number}")}[group]


# The sockets of the general illumination below holes in the board.
ILLUMINATION = (*(f"gi-rear-{n}" for n in range(1, 5)), *(f"gi-{n}" for n in range(5, 23)))
INSERTS = (*range(1, 9), *range(16, 31), *range(33, 39), 41, 42, 49, 50, 52, *range(55, 62))
LANES = (14, 17, 18, 19, 20)
TROUGH = (11, 12, 13)
BUMPERS = {46: 17, 47: 18, 48: 19}
SLINGSHOTS = {"left": (21, 20), "right": (22, 21)}
TURTLES = (7, 16, 41, 42)


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", 10): "outhole-blade", ("solenoid", 1): "outhole-blade", ("solenoid", 2): "trough-wire-13", ("solenoid", 4): "slot-14"}
	plan.update({("switch", n): f"trough-wire-{n}" for n in TROUGH})
	plan.update({("switch", n): f"slot-{n}" for n in (*LANES, 55)})
	plan.update({("switch", 41): "manhole", ("switch", 49): "captive-hole", ("switch", 50): "rollover-50", ("solenoid", 7): "manhole", ("solenoid", 16): "manhole", ("solenoid", 22): "disc"})
	for switch, coil in BUMPERS.items():
		plan.update({("switch", switch): f"bumper-{switch}", ("solenoid", coil): f"bumper-{switch}"})
	for side, (switch, coil) in SLINGSHOTS.items():
		plan.update({("switch", switch): (f"{side}-sling-rear", f"{side}-sling-front"), ("solenoid", coil): f"{side}-sling-arm"})
	plan.update({("lamp", n): f"lamp-{n}" for n in INSERTS})
	plan[("lamp", 51)] = ("lamp-51-front", "lamp-51-rear")
	plan.update({
		("solenoid", 9): "oval-left", ("solenoid", 12): "oval-rear", ("solenoid", 13): "oval-right", ("solenoid", 14): ("lamp-58", "lamp-59", "lamp-60", "flash-right"),
		("solenoid", 25): ("yellow-2", "yellow-4"), ("solenoid", 26): ("yellow-1", "yellow-3"), ("solenoid", 27): ("green-2", "green-4"), ("solenoid", 28): ("green-1", "green-3"), ("solenoid", 29): "flash-left",
		("solenoid", 31): ("lamp-56", "lamp-61", "skill-shot"), ("solenoid", 32): tuple(f"lamp-{n}" for n in TURTLES), ("solenoid", ILLUMINATION_RELAY): (*ILLUMINATION, *(f"bumper-{n}" for n in BUMPERS)),
	})
	return plan


_BUMPER = "the pop bumper's centre"
_INSERT = "the insert; its bulb stands in a socket below it"
_OVAL = "the middle of the oval window in the board, below which two of the flash lamps stand"
_CHASE = "two of the eight inserts in the two rows of round windows that lead to the ramp, the rear one first"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover's wire" for n in LANES}, **{("switch", n): "the wire of the switch in the ball trough below the board, where it comes up through the trough's slot" for n in TROUGH},
	("switch", 10): "the free end of the switch's blade, at the outhole", ("switch", 41): "the hole that the manhole cover closes; the switch stands at the foot of the kicker below it",
	**{("switch", n): _BUMPER for n in BUMPERS}, **{("switch", n): "the two holes for the leaf switches behind the slingshot's rubber, the rear one first" for n, _ in SLINGSHOTS.values()},
	("switch", 49): "the hole for the target's switch at the end of the captive ball's lane", ("switch", 50): "the star rollover", ("switch", 55): "the slot in which the target stands",
	**{("lamp", n): _INSERT for n in INSERTS}, ("lamp", 51): "the two inserts 30K and 40K, in that order; below each stands one bulb",
	**{("lamp", n): "the round window in the turtle's head; the bulb stands below it, beside the flash lamp of output 32" for n in TURTLES},
	("solenoid", 1): "the outhole, at the free end of the switch's blade; the coil below it kicks the ball into the trough", ("solenoid", 2): "the last ball of the trough, which the coil throws into the shooter lane",
	("solenoid", 4): "the slot of the shooter lane's rollover. The kicker stands in front of it and shoots the ball that rests there", ("solenoid", 7): "the hole; the coil hangs below it",
	("solenoid", 16): "the hole whose cover the coil opens", ("solenoid", 22): "the middle of the round opening that the disc fills; the motor hangs below it",
	**{("solenoid", coil): "the pop bumper's centre; the coil is in its body below the board" for coil in BUMPERS.values()}, **{("solenoid", coil): "the slot of the slingshot's arm; the coil hangs below the board" for _, coil in SLINGSHOTS.values()},
	**{("solenoid", n): _OVAL for n in (9, 12, 13)}, ("solenoid", 14): "the inserts of lamps 58, 59 and 60, in that order, and the hole at the right edge; a flash lamp stands below each, at the inserts beside the lamp",
	**{("solenoid", n): _CHASE for n in range(25, 29)}, ("solenoid", 29): "the hole at the left edge, with a flash lamp below it",
	("solenoid", 31): "the inserts of lamps 56 and 61, each with a flash lamp beside the lamp, and the round window at the right edge in front of the skill shot",
	("solenoid", 32): "the round windows in the heads of Leonardo, Raphael, Donatello and Michelangelo, in that order; below each a flash lamp stands beside the lamp",
	("solenoid", ILLUMINATION_RELAY): "the 22 holes in the board with a socket of the general illumination below them, counted from the rear, and then the lamps under the caps of the left, center and right bumper",
}
PLAN = _plan()
# Parts that only cameras place: key -> (number of the placement, part in the camera seed, what it is).
_TARGET = "the middle of the target's face"
_LETTER = "the middle of the letter {} on the TURTLES sign above the rear of the board; the bulb stands behind it"
_SIGN = "the middle of the legend {} on the SKILL SHOT sign, which the lamp lights from behind"
RAISED: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	**{("switch", n): ((1, f"target-{n}", _TARGET),) for n in (*range(25, 31), *range(33, 39))},
	**{("switch", n): ((1, f"ramp-switch-{n}", "the blade of the switch at the exit of the ramp"),) for n in (32, 40)}, ("switch", 56): ((1, "spinner", "the middle of the spinner's wire"),),
	**{("lamp", n): ((1, f"sign-letter-{n}", _LETTER.format(letter)),) for n, letter in zip(range(9, 16), "TURTLES")},
	**{("lamp", n): ((1, f"skill-shot-cap-{n}", "the cap of the lamp on the ramp entrance sign, which the lamp lights"),) for n in (31, 32, 39, 40)},
	("solenoid", 29): ((2, "sign-dome-left", "the dome at the left end of the TURTLES sign"), (3, "sign-dome-right", "the dome at its right end")),
}
# The parts that other means place: one photograph and the known face of the panel, or the drawing of the ramp.
EXPLOSION = ("solenoid", 30)
ARROW = (("solenoid", ILLUMINATION_RELAY), len(ILLUMINATION) + len(BUMPERS) + 1)
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "emitter"}


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Teenage Mutant Ninja Turtles (Data East 1991)", driver="tmnt_104", definition=Path(f"machines/author-ready/data-east/{SLUG}.json"),
	geometry=Path(f"tools/seeds/data-east/{SLUG}-geometry.json"), geometry_sha256="c9de782accc4dd84b134f30554c7ead00d10d2c0c57e6759d42798f7f71a5b6c",
	register=Path(f"tools/seeds/data-east/{SLUG}-photo-register.json"), register_sha256="89a44b702433233d4b9b19e9b412c0e0b5d001dd637d26afd7ce4930f0cdca60",
	table=placements.Table(source=TABLE, folder=Path(f"data-east/{SLUG}/gedankekojote97-1.2.2"), filename="Teenage Mutant Ninja Turtles - Gedankekojote97.vpx",
		sha256="a92cf9b285e51c0c91e7c02085041b2d2f83c2ccc014f400c7894f9a4ebfccfe", size=135995392, manifest_sha256="0a45990380f03f0d9a0ec9b2f2f1f57e8cf8cb1438773eafdb01d86922273abe",
		file_count=1941, byte_count=185172864, script_sha256="4118228c626ed66b1ed4218e56aecc70f320e94bc6282cfffd13da55fac7d09d"),
	frame_picture="a redrawn picture of the whole board that the table draws edge to edge",
	page_sources={"photos-20270101/": PHOTOS}, picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST),),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	published_ids={key: tuple(f"{device_id(key)}.placement-{n}" for n in range(1, 2 if isinstance(names, str) else len(names) + 1)) for key, names in PLAN.items()},
	roles={("solenoid", n): "emitter" for n in (9, ILLUMINATION_RELAY, 12, 13, 14, *range(25, 33))})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def artwork(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: tuple(point) for name, point in seed["artwork"].items()}


def seen(root: Path) -> dict[str, Any]:
	"""Every part as the cameras see it; a part outside the controls stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, artwork(seed))


def stable(seed: dict[str, Any]) -> dict[str, Any]:
	"""How far each part moves with the lenses that the controls allow and with the difference between two readers; slow, so tests run it only with the retained evidence."""
	return stability.measure(seed, artwork(seed), list(seed["parts"]), lens_range="controls")


def _views(seed: dict[str, Any], name: str) -> dict[str, list[tuple[Any, tuple[int, int], list[float]]]]:
	"""For every photograph of a single sighting, its camera with each lens that the controls allow and each reader's pixel."""
	out = {}
	for key in seed["single"][name]:
		photo = seed["photos"][key]
		size = (photo["image"]["width"], photo["image"]["height"])
		out[key] = [(camera, size, photo[reads][name]) for camera in stability.lenses(photo, {}, tuple(seed["bounds"]), artwork(seed), "controls") for reads in ("reads", "second_reads")]
	return out


def panel_sightings(seed: dict[str, Any]) -> dict[str, dict[str, float]]:
	"""Where each single photograph puts the end of the painted ray on the back panel, whose face is the board's rear edge: y is known, so one photograph gives x and the height."""
	out = {}
	for key, views in _views(seed, "explosion-ray").items():
		found = []
		for camera, size, pixel in views:
			point = cameras.least_squares(lambda v: [a - b for a, b in zip(cameras.image_of(camera, size, [v[0], 0.0, v[1]]), pixel)], [100.0, -150.0], [1.0, 1.0])
			found.append((point[0] / seed["bounds"][0], -point[1]))
		out[key] = {"lowest_x": round(min(x for x, _ in found), 3), "highest_x": round(max(x for x, _ in found), 3), "lowest_height": round(min(h for _, h in found)), "highest_height": round(max(h for _, h in found))}
	return out


def drawn(seed: dict[str, Any]) -> dict[str, Any]:
	"""The ramp's drawing laid over the board by its four screws, which the cameras place: the other parts that it draws, and what either reader makes of them."""
	drawing, width, height = seed["drawing"], *seed["bounds"]
	parts, out = cameras.evaluate(seed, artwork(seed))["parts"], {}
	for reads in ("reads", "second_reads"):
		pairs = [(complex(*drawing[reads][name]), complex(parts[name]["x"] * width, parts[name]["y"] * height)) for name in drawing["screws"]]
		middle = [sum(values) / len(pairs) for values in zip(*pairs)]
		turn = sum((q - middle[1]) * (p - middle[0]).conjugate() for p, q in pairs) / sum(abs(p - middle[0]) ** 2 for p, _ in pairs)
		place = lambda pixel: (lambda z: (z.real / width, z.imag / height))(middle[1] + turn * (complex(*pixel) - middle[0]))
		residual = max(math.dist(place(drawing[reads][name]), (parts[name]["x"], parts[name]["y"])) for name in drawing["screws"])
		out[reads] = {"scale": round(abs(turn), 4), "turned_degrees": round(math.degrees(math.atan2(turn.imag, turn.real)), 2), "residual_max": round(residual, 4), "places": {name: [round(v, 3) for v in place(pixel)] for name, pixel in sorted(drawing[reads].items()) if name not in drawing["screws"]}}
	return out


def arrow_sighting(seed: dict[str, Any], place: list[float]) -> dict[str, float]:
	"""How near the line of sight to the lit lamp passes to the drawing's place for it, with every lens and reader, and at which height."""
	(views,), rows = _views(seed, "arrow-bulb").values(), []
	for camera, size, pixel in views:
		rows.append(min((math.dist(cameras.locate_level(camera, size, tuple(pixel), h, tuple(seed["bounds"]))[:2], place), h) for h in range(80, 201, 5)))
	return {"nearest": round(min(rows)[0], 3), "farthest": round(max(rows)[0], 3), "lowest_height": min(h for _, h in rows), "highest_height": max(h for _, h in rows)}


def explosion(root: Path) -> dict[str, Any]:
	"""The explosion on the back panel: the cameras place its window on one machine, and the end of the painted ray beside it proves the same place on two others."""
	seed = camera_seed(root)
	parts, single, limit = seen(root)["parts"], seed["stability"]["panel_sightings"], seed["limit"]
	first = {seed["photos"][key]["machine"] for name in ("explosion-middle", "explosion-ray") for key in seed["parts"][name]["reads"]}
	if first & {seed["photos"][key]["machine"] for key in single} or len({seed["photos"][key]["machine"] for key in single}) < 2:
		raise RuntimeError("the explosion is not confirmed on two more machines")
	ray = parts["explosion-ray"]["x"]
	apart = round(max(max(abs(item["lowest_x"] - ray), abs(item["highest_x"] - ray)) for item in single.values()), 3)
	if max(apart, seed["stability"]["parts"]["explosion-middle"]["mixed_along"]) > limit or not parts["explosion-left"]["x"] < parts["explosion-middle"]["x"] < parts["explosion-right"]["x"]:
		raise RuntimeError("the explosion lies elsewhere on another machine")
	return {"x": parts["explosion-middle"]["x"], "height": parts["explosion-middle"]["height"], "left": parts["explosion-left"]["x"], "right": parts["explosion-right"]["x"], "ray": ray, "ray_farthest_apart": apart}


def arrow(root: Path) -> dict[str, Any]:
	"""The lamp below the arrow on the ramp: the drawing gives the place, and a photograph of the lit lamp confirms it."""
	seed = camera_seed(root)
	laid, sighting = drawn(seed), seed["stability"]["arrow_sighting"]
	first, second = (laid[reads]["places"]["arrow-bulb"] for reads in ("reads", "second_reads"))
	if max(sighting["farthest"], math.dist(first, second)) > seed["limit"]:
		raise RuntimeError("the photograph does not show the arrow's lamp where the drawing has it")
	return {"x": first[0], "y": first[1], "readers_apart": round(math.dist(first, second), 3), "sighting": sighting}


def raised_rows(root: Path) -> list[dict[str, Any]]:
	"""The placements that the register's plan does not hold."""
	seed, rows = camera_seed(root), []
	parts, moved, limit = seen(root)["parts"], seed["stability"]["parts"], seed["limit"]

	def row(key: placements.Key, number: int, part: str, x: float, y: float, note: str) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device_id(key), "placement_id": f"{device_id(key)}.placement-{number}", "part": part, "role": ROLES[key[0]], "x": x, "y": y, "status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	for key, items in sorted(RAISED.items()):
		for number, part, what in items:
			place = parts[part]
			if moved[part]["mixed"] > limit:
				raise RuntimeError(f"{part}: it moves farther than {limit}")
			row(key, number, part, place["x"], place["y"], f"{what}, {place['height']} units above the board, from {place['photos']} photographs through cameras; it moves by at most {moved[part]['mixed']} with the lenses and the readers")
	window = explosion(root)
	row(EXPLOSION, 1, "explosion-middle", window["x"], 0.0, f"the middle of the window in the painted explosion on the back panel, {window['height']} units above the board; the four flash lamps stand behind it. Photographs of one machine place it through cameras. "
		f"On two other machines the white ray beside the window ends at most {window['ray_farthest_apart']} farther along the panel. The panel stands on the rear edge of the board, so y is 0")
	key, number = ARROW
	lamp = arrow(root)
	row(key, number, "arrow-bulb", lamp["x"], lamp["y"], f"then the lamp below the orange arrow on the floor of the ramp, where the manual's drawing of the ramp, in full size, has it. The drawing is laid over the board by four screws that the cameras place, and a photograph of the lit lamp looks past that place at a distance of at most {lamp['sighting']['farthest']}")
	return sorted(rows, key=lambda item: (item["group"], item["address"], item["placement_id"]))


def _add(device: dict[str, Any], row: dict[str, Any]) -> None:
	spatial = device.setdefault("spatial", {"status": "validated", "placements": []})
	spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": list(row["source_refs"])}})
	device["physical"]["notes"] += f" Position of `{row['placement_id']}`: {row['projection']}."


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, rows = {d["id"]: d for kind in ("inputs", "outputs") for d in definition[kind]}, raised_rows(root)
	planned = {device_id(key) for key in PLAN}
	for row in rows:
		if row["device_id"] not in planned:
			_add(devices[row["device_id"]], row)
	placements.apply(GAME, definition, root)
	for row in rows:
		if row["device_id"] in planned:
			_add(devices[row["device_id"]], row)
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, photographed = placements.report(GAME, definition, root), camera_seed(root), seen(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"],
		"explosion": explosion(root), "arrow": arrow(root), "ramp_drawing": {"image": seed["drawing"]["image"], "locator": seed["drawing"]["locator"], "laid": drawn(seed)}, "placements": raised_rows(root), "notes": seed["notes"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["conflicts"] = []
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	laid = raised["ramp_drawing"]["laid"]["reads"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## The parts above the board and on the back panel", "",
		f"{len(raised['placements'])} more placements, all `validated`. They come from photographs through cameras, {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines, except one lamp on the ramp, which the manual's drawing places. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the readers' reads and every lens that the controls allow; a part of the back panel must do so along the panel.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Mixed | Worst |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {moved['mixed']} | {moved['worst']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "### The explosion on the back panel", "",
		f"Photographs of one machine place the left end, the middle and the right end of its window at x {raised['explosion']['left']}, {raised['explosion']['x']} and {raised['explosion']['right']}, and the inner end of the level white ray at {raised['explosion']['ray']}. "
		"The photographs of two other machines look along each other too closely to give a place on their own. The face of the panel is known, however: it is the rear edge of the board. So each of them gives x and the height by itself:", "",
		"| Photograph | Machine | x, smallest and largest | Height, smallest and largest |", "| --- | --- | --- | --- |",
		*(f"| `{key}` | {raised['photos'][key]['machine']} | {item['lowest_x']} to {item['highest_x']} | {item['lowest_height']} to {item['highest_height']} |" for key, item in raised["stability"]["panel_sightings"].items()), "",
		"### The drawing of the ramp", "",
		f"The {raised['ramp_drawing']['locator']}. Four screws of the ramp's clear plastic, placed by the cameras, lay it over the board with a residual of {laid['residual_max']}. "
		f"It puts the lamp below the arrow at ({laid['places']['arrow-bulb'][0]}, {laid['places']['arrow-bulb'][1]}). With every lens and reader the line of sight to the lit lamp on `{_ARROW_PHOTO}` passes {raised['arrow']['sighting']['nearest']} to {raised['arrow']['sighting']['farthest']} beside that place, at a height of {raised['arrow']['sighting']['lowest_height']}. "
		f"The drawing ends the blades of the exit switches 32 and 40 at ({laid['places']['ramp-switch-32'][0]}, {laid['places']['ramp-switch-32'][1]}) and ({laid['places']['ramp-switch-40'][0]}, {laid['places']['ramp-switch-40'][1]}), "
		f"{_apart(raised, 'ramp-switch-32')} and {_apart(raised, 'ramp-switch-40')} from where the cameras see them on two machines. They are long strips that are bent by hand to meet the ball; the cameras' places are recorded.",
		"", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


_ARROW_PHOTO = "ad-171398-8"


def _apart(raised: dict[str, Any], name: str) -> float:
	return round(math.dist(raised["ramp_drawing"]["laid"]["reads"]["places"][name], (raised["parts"][name]["x"], raised["parts"][name]["y"])), 3)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		seed = camera_seed(root)
		for key, image in {**{key: photo["image"] for key, photo in seed["photos"].items()}, "the ramp's drawing": seed["drawing"]["image"]}.items():
			path = review / image["path"]
			if not path.is_file() or placements.sha(path) != image["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

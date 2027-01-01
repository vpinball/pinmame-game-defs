"""Batman (Data East 1991) placements: a photo register over a scan of the bare board, cameras for the parts above the board and on the back panel, and the manual's drawing of the clear ramp."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements
from playfield_register import hull, inside

register = placements.register

MACHINE_ID = "data-east.batman.1991"
SLUG = "batman-1991"
TABLE = "vpx-table.batman-vpw-1-1"
MANUAL = "manual.data-east.batman.1991"
PHOTOS = "photos.batman.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "32a7bc4c0138529dd7b98de2661095f87657fb060735f4a7a7c3677ab0f5c73b"
CAMERAS = Path(f"tools/seeds/data-east/{SLUG}-photo-cameras.json")
CAMERAS_SHA = "b8da1d1bd8ea26f9b597f85fa3ddde82ec999e31cae44b14ec3fabea7a529489"
ILLUMINATION_RELAY = 11
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}

# The sockets of the general illumination, counted from the rear.
ILLUMINATION = tuple(f"gi-{n}" for n in range(1, 25))
# A bumper's switch, its coil and the lamp under its cap.
BUMPERS = {54: (17, 44), 55: (18, 45), 56: (19, 46)}
SLINGSHOTS = {"left": (47, 20), "right": (48, 21)}
LANES = (17, 18, 19, 21, 22, 23, 24)
INSERTS = (*range(1, 25), *range(30, 36), *range(39, 44), 47, 48, *range(56, 65))
FLASH = {n: n + 24 for n in range(1, 9)}
EMITTERS = (9, ILLUMINATION_RELAY, 12, 13, 14, *FLASH.values())


def role(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" and key[1] in EMITTERS else ROLES[key[0]]


def device_id(key: placements.Key) -> str:
	group, number = key
	if group == "solenoid":
		return f"flasher.driver-{number - 24}-right" if 25 <= number <= 32 else f"coil.driver-{number}"
	return f"{group}.matrix-{number}"


def placement_id(key: placements.Key, number: int) -> str:
	return f"{device_id(key)}.{role(key)}" + (f"-{number}" if number > 1 else "")


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {
		("switch", 10): "outhole-arm", ("solenoid", 1): "outhole-arm", ("switch", 11): "trough-wire-11", ("switch", 12): "trough-wire-12", ("switch", 13): "trough-end_right", ("solenoid", 2): "trough-end_right",
		("switch", 14): "slot-14", ("solenoid", 4): "slot-14", ("switch", 39): "vuk-39", ("solenoid", 3): "vuk-39", ("switch", 52): "museum-hole", ("switch", 53): "museum-hole", ("solenoid", 6): "museum-hole",
		("switch", 49): "bat-bar-slot", ("solenoid", 16): "bat-bar-slot", ("switch", 50): "switch-50", ("switch", 51): "switch-51", ("solenoid", 22): "diverter-shaft",
	}
	plan.update({("switch", n): f"slot-{n}" for n in LANES})
	for switch, (coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): f"bumper-{switch}", ("solenoid", coil): f"bumper-{switch}", ("lamp", lamp): f"bumper-{switch}"})
	for side, (switch, coil) in SLINGSHOTS.items():
		plan.update({("switch", switch): (f"{side}-sling-rear", f"{side}-sling-front"), ("solenoid", coil): f"{side}-sling-arm"})
	plan.update({("lamp", n): f"lamp-{n}" for n in INSERTS})
	plan[("lamp", 38)] = ("lamp-38-rear", "lamp-38-front")
	plan.update({
		("solenoid", 9): "lamp-32", ("solenoid", ILLUMINATION_RELAY): ILLUMINATION, ("solenoid", 12): "lamp-47", ("solenoid", 13): ("flash-13-rear", "flash-13-front"), ("solenoid", 14): "lamp-56",
		("solenoid", 25): ("lamp-15", "lamp-16"), ("solenoid", 26): "lamp-20", ("solenoid", 27): "lamp-40", ("solenoid", 28): "lamp-48",
		("solenoid", 29): tuple(f"flash-29-{n}" for n in range(1, 5)), ("solenoid", 30): tuple(f"flash-30-{n}" for n in range(1, 4)), ("solenoid", 31): tuple(f"burst-{n}" for n in range(1, 4)),
	})
	return plan


_BUMPER = "the pop bumper's centre"
_INSERT = "the insert; its bulb stands in a socket below it"
_MUSEUM = "the slanted opening of the museum, below which the ball rests; {}"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 10): "the free end of the switch's arm, at the outhole", ("solenoid", 1): "the outhole, at the free end of the switch's arm; the coil below it kicks the ball into the trough",
	**{("switch", n): "the wire of the switch in the ball trough below the board, where it comes up through the trough's opening" for n in (11, 12)},
	("switch", 13): "the right end of the trough's opening, where the ball rests that the coil ejects next; the wire of the switch comes up 0.03 to the left of it, below that ball",
	("solenoid", 2): "the right end of the trough's opening, where the ball rests that the coil throws into the shooter lane",
	("switch", 14): "the middle of the slot of the shooter lane's rollover", ("solenoid", 4): "the slot of the shooter lane's rollover. The kicker stands in front of it and shoots the ball that rests there",
	**{("switch", n): "the middle of the slot of the rollover's wire" for n in LANES}, ("switch", 39): "the hole at the left edge, at whose foot the ball rests on the switch", ("solenoid", 3): "the hole; the coil hangs below it",
	("switch", 52): _MUSEUM.format("the lower switch of the vertical kicker, beside its coil"), ("switch", 53): _MUSEUM.format("the upper switch of the vertical kicker, just below the board"), ("solenoid", 6): _MUSEUM.format("the coil hangs there"),
	("switch", 49): "the middle of the slanted opening in which the bar moves up and down; its one wide target plate sits on the bar's front", ("solenoid", 16): "the middle of the slanted opening in which the bar moves; the motor hangs beside it below the board",
	("switch", 50): "the switch to the right of the motor's cam, below the board", ("switch", 51): "the switch to the left of the motor's cam, below the board", ("solenoid", 22): "the hole for the diverter's shaft; the coil with its crank hangs below it",
	**{("switch", n): _BUMPER for n in BUMPERS}, **{("solenoid", coil): "the pop bumper's centre; the coil is in its body below the board" for coil, _ in BUMPERS.values()}, **{("lamp", lamp): "the pop bumper's centre; the bulb stands under the cap" for _, lamp in BUMPERS.values()},
	**{("switch", n): "the two holes for the leaf switches behind the slingshot's rubber, the rear one first" for n, _ in SLINGSHOTS.values()}, **{("solenoid", coil): "the slot of the slingshot's arm; the coil hangs below the board" for _, coil in SLINGSHOTS.values()},
	**{("lamp", n): _INSERT for n in INSERTS}, ("lamp", 38): "the open ends of the two sockets in the middle of the long amber window, the rear one first",
	("solenoid", 9): "the round window of lamp 32, with a flash lamp beside the lamp below it", ("solenoid", ILLUMINATION_RELAY): "the 24 sockets of the general illumination in holes of the board, counted from the rear",
	("solenoid", 12): "the insert of lamp 47, with a flash lamp beside the lamp below it", ("solenoid", 13): "the sockets of the flash lamps at the two ends of the long amber window, the rear one first; the two lamps 38 stand between them",
	("solenoid", 14): "the insert of lamp 56, with a flash lamp beside the lamp below it", ("solenoid", 25): "the inserts of Batman's head and chest, lamps 15 and 16; two flash lamps stand beside the lamp below the head and one below the chest",
	("solenoid", 26): "the moon, the insert of lamp 20, with a flash lamp beside the lamp below it", ("solenoid", 27): "the yellow round window of lamp 40; both flash lamps stand beside the lamp below it", ("solenoid", 28): "the yellow round window of lamp 48; both flash lamps stand beside the lamp below it",
	("solenoid", 29): "the four holes along the left edge, from the rear to the front, with a flash lamp in each", ("solenoid", 30): "the three holes at the left rear corner, below the Joker's ramp, with a flash lamp in each",
	("solenoid", 31): "the three starburst inserts at the left rear, with a flash lamp below each",
}
PLAN = _plan()
# Parts that only cameras place: key -> (number of the placement, part in the camera seed, what it is).
_TARGET = "the middle of the target's face"
_DOME = "the dome on the back panel, whose bulb stands behind it"
RAISED: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	("switch", 28): ((1, "switch-28", "the middle of the gate at the entrance of the clear ramp, halfway between the ends of its strip"),),
	**{("switch", n): ((1, f"target-{n}", _TARGET),) for n in (33, 34, 35, 41, 42, 43)},
	("switch", 36): ((1, "eye-36", "the Joker's left eye, the opening through which the ball falls onto the switch"),), ("switch", 37): ((1, "eye-37", "the Joker's right eye, the opening through which the ball falls onto the switch"),),
	("switch", 38): ((1, "mouth-38", "the Joker's mouth, the opening through which the ball falls onto the switch"),),
	**{("lamp", n): ((1, f"dome-{n}", _DOME),) for n in range(25, 30)}, **{("lamp", n): ((1, f"cap-{n}", "the coloured cap over the bulb, above the Joker's eye"),) for n in (36, 37)},
	("lamp", 49): ((1, "cap-49", "the red cap over the bulb on the clear ramp, at the diverter"),), ("lamp", 55): ((1, "emblem", "the bat emblem on the roof of the museum, which the lamp lights from behind"),),
	("solenoid", 32): ((1, "emblem", "the bat emblem on the roof of the museum; two of the flash lamps stand behind it"),),
}
# Parts that the drawing of the clear ramp places: key -> (number of the placement, pixels in the drawing whose middle is meant, what it is).
DRAWN: dict[placements.Key, tuple[tuple[int, tuple[str, ...], str], ...]] = {
	("switch", 29): ((1, ("strip-29-front", "strip-29-rear"), "the middle of the gate at the exit of the clear ramp, halfway between the ends of its strip"),),
	("solenoid", 9): ((2, ("bulb-9",), "the flash lamp below the clear ramp that points to the front"),),
	("solenoid", 26): ((2, ("bulb-26-left",), "the left one of the two flash lamps below the clear ramp that point to the rear"), (3, ("bulb-26-right",), "the right one of the two")),
}


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Batman (Data East 1991)", driver="btmn_103", definition=Path(f"machines/author-ready/data-east/{SLUG}.json"),
	geometry=Path(f"tools/seeds/data-east/{SLUG}-geometry.json"), geometry_sha256="f33e7f1f876f6e2342fec16b4868219c6975c52f764f47fcaf0745c2fef36e1e",
	register=Path(f"tools/seeds/data-east/{SLUG}-photo-register.json"), register_sha256="60896f2891e7aba2ac5bbcb52adfde465d8f697a16ec3139f82d7079a289f332",
	table=placements.Table(source=TABLE, folder=Path(f"data-east/{SLUG}"), filename="Batman (Data East 1991) VPW v1.1.vpx",
		sha256="e3af88daaf88439d6cb1406b1f55889724b1a7da7acd786a8fd63f6cd633d25f", size=178216960, manifest_sha256="95ce848caa8e2194f4479d2cb1bc42a6fe525862740eaf7c8fa49354372312ff",
		file_count=1882, byte_count=220169171, script_sha256="f78f6b40b92c6acef4febe659fd891620773aa6a18715d2ace0cfa6565c1c53b", extracted="vpxtool-extract"),
	frame_picture="a scan of a real bare board that the table draws edge to edge",
	page_sources={"photos-20270101/": PHOTOS}, picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST),),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	published_ids={key: tuple(placement_id(key, n) for n in range(1, 2 if isinstance(names, str) else len(names) + 1)) for key, names in PLAN.items()},
	roles={key: role(key) for key in PLAN})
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


def _laid(pairs: list[tuple[complex, complex]]) -> tuple[complex, complex, complex]:
	"""The turn and scale that lay the drawing over the board, with the two middles around which it turns."""
	middle = [sum(values) / len(pairs) for values in zip(*pairs)]
	return sum((q - middle[1]) * (p - middle[0]).conjugate() for p, q in pairs) / sum(abs(p - middle[0]) ** 2 for p, _ in pairs), middle[0], middle[1]


def drawn(seed: dict[str, Any]) -> dict[str, Any]:
	"""The drawing of the clear ramp laid over the board by the parts of it that the cameras place, and where that puts the other parts that it draws. ``left_out`` says how far each control lies from the place that the others give it."""
	drawing, width, height = seed["drawing"], *seed["bounds"]
	parts, out = cameras.evaluate(seed, artwork(seed))["parts"], {}
	point = lambda pixel: complex(*(value * scale for value, scale in zip(pixel, drawing["pixel_scale"])))
	board = lambda name: (parts[name]["x"], parts[name]["y"])
	for reads in ("reads", "second_reads"):
		pairs = {name: (point(drawing[reads][name]), complex(board(name)[0] * width, board(name)[1] * height)) for name in drawing["controls"]}

		def place(name: str, without: str | None = None) -> tuple[float, float]:
			turn, drawn_middle, board_middle = _laid([pair for key, pair in pairs.items() if key != without])
			at = board_middle + turn * (point(drawing[reads][name]) - drawn_middle)
			return at.real / width, at.imag / height
		turn = _laid(list(pairs.values()))[0]
		out[reads] = {"scale": round(abs(turn), 4), "turned_degrees": round(math.degrees(math.atan2(turn.imag, turn.real)), 2), "residual_max": round(max(math.dist(place(name), board(name)) for name in pairs), 4),
			"left_out": {name: round(math.dist(place(name, name), board(name)), 4) for name in sorted(pairs)}, "places": {name: [round(v, 3) for v in place(name)] for name in sorted(drawing[reads]) if name not in pairs}}
	return out


def _middle(places: dict[str, list[float]], names: tuple[str, ...]) -> tuple[float, float]:
	return tuple(round(sum(places[name][axis] for name in names) / len(names), 3) for axis in (0, 1))


def drawing_checks(root: Path) -> dict[str, Any]:
	"""The drawing may place a part only inside the hull of its controls, and every control must lie where the others put it."""
	seed = camera_seed(root)
	laid, parts = drawn(seed), seen(root)["parts"]
	left_out = max(value for reads in laid.values() for value in reads["left_out"].values())
	readers = round(max(math.dist(place, laid["second_reads"]["places"][name]) for name, place in laid["reads"]["places"].items()), 3)
	if max(left_out, readers, *(laid[reads]["residual_max"] for reads in laid)) > seed["limit"]:
		raise RuntimeError("the photographs do not show the clear ramp where the drawing has it")
	corners = hull([(parts[name]["x"], parts[name]["y"]) for name in seed["drawing"]["controls"]])
	for items in DRAWN.values():
		for _, names, what in items:
			if not inside(_middle(laid["reads"]["places"], names), corners):
				raise RuntimeError(f"the drawing's controls do not enclose {what}")
	return {"controls": len(seed["drawing"]["controls"]), "residual_max": laid["reads"]["residual_max"], "left_out_max": left_out, "readers_apart": readers}


def panel_machines(root: Path) -> dict[str, Any]:
	"""Every dome of the back panel on each machine by itself, along the panel. Several photographs of one machine cross their sight lines; a single photograph's sight line is cut with the panel's face at the rear edge. Nothing is borrowed from another machine."""
	seed = camera_seed(root)
	width, height = seed["bounds"]
	places, solved, out = artwork(seed), {}, {}
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		solved[key] = (cameras.solve_camera(photo["start"], size, [(tuple(photo["reads"][read]), [places[name][0] * width, places[name][1] * height, 0.0]) for read, name in photo["controls"].items()]), size)
	for part, entry in seed["parts"].items():
		if not entry.get("panel"):
			continue
		views: dict[str, list[Any]] = {}
		for key, read in entry["reads"].items():
			views.setdefault(seed["photos"][key]["machine"], []).append((*solved[key], tuple(seed["photos"][key]["reads"][read])))
		along = {}
		for machine, rows in sorted(views.items()):
			if len(rows) > 1:
				x = cameras.locate(rows, (width, height))[0][0]
			else:
				[(camera, size, pixel)] = rows
				at = lambda point: cameras.image_of(camera, size, [point[0], 0.0, point[1]])
				x = cameras.least_squares(lambda point: [a - b for a, b in zip(at(point), pixel)], [width / 2, -200.0], [1.0, 1.0])[0] / width
			along[machine] = {"photos": len(rows), "x": round(x, 3)}
		values = [item["x"] for item in along.values()]
		apart = round(max(values) - min(values), 3)
		if len(values) < 2 or apart > seed["limit"]:
			raise RuntimeError(f"{part}: two machines do not show it at one place along the panel")
		out[part] = {"machines": along, "apart": apart}
	return out


def table_target(seed: dict[str, Any], part: str, place: dict[str, Any]) -> tuple[str, float]:
	"""The retained table's object for a part that one photograph shows, and how far it lies from the photograph's place."""
	entry = seed["table_points"][part]
	x, y = (sum(values) / len(values) / size for values, size in zip(zip(*entry["drag_points"]), seed["bounds"]))
	apart = round(math.dist((x, y), (place["x"], place["y"])), 3)
	if apart > seed["limit"]:
		raise RuntimeError(f"{part}: the table's {entry['object']} lies {apart} away")
	return entry["object"], apart


def raised_rows(root: Path) -> list[dict[str, Any]]:
	"""The placements that the register's plan does not hold."""
	seed, rows = camera_seed(root), []
	parts, moved, limit, machines = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], panel_machines(root)

	def row(key: placements.Key, number: int, part: str, x: float, y: float, note: str) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device_id(key), "placement_id": placement_id(key, number), "part": part, "role": role(key), "x": x, "y": y, "status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	for key, items in RAISED.items():
		for number, part, what in items:
			place = parts[part]
			if moved[part]["mixed"] > limit:
				raise RuntimeError(f"{part}: it moves farther than {limit}")
			if place["photos"] > 1:
				photographs = f"from {place['photos']} photographs through cameras"
			else:
				name, apart = table_target(seed, part, place)
				photographs = f"from one photograph through a camera, at the height of the target beside it; the retained table's {name}, {apart} away, agrees"
			if part in machines:
				photographs += f"; {len(machines[part]['machines'])} machines, each by itself, show it within {machines[part]['apart']} along the panel"
			row(key, number, part, place["x"], place["y"], f"{what}, {place['height']} units above the board, {photographs}; it moves by at most {moved[part]['mixed']} with the lenses and the readers")
	laid, checks = drawn(seed)["reads"]["places"], drawing_checks(root)
	for key, items in DRAWN.items():
		for number, names, what in items:
			x, y = _middle(laid, names)
			row(key, number, " and ".join(names), x, y, f"{what}. This place rests on one factory drawing alone, the manual's drawing of the ramp, which draws the part itself. {checks['controls']} parts that the cameras place lay the drawing over the board and enclose the part; the largest residual is {checks['residual_max']}, and a control that is left out lies at most {checks['left_out_max']} from where the others put it")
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
		"ramp_drawing": {"image": seed["drawing"]["image"], "locator": seed["drawing"]["locator"], "pixel_scale": seed["drawing"]["pixel_scale"], "laid": drawn(seed), "checks": drawing_checks(root)}, "panel_machines": panel_machines(root), "placements": raised_rows(root), "notes": seed["notes"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["conflicts"] = []
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	laid, checks = raised["ramp_drawing"]["laid"]["reads"], raised["ramp_drawing"]["checks"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## The parts above the board and on the back panel", "",
		f"{len(raised['placements'])} more placements, all `validated`. They come from photographs through cameras, {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines, except {sum(len(v) for v in DRAWN.values())} parts of the clear ramp, which the manual's drawing places. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the readers' reads and every lens that the controls allow.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Mixed | Worst |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {moved['mixed']} | {moved['worst']} |")
	machines = sorted({name for item in raised["panel_machines"].values() for name in item["machines"]})
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "### The domes on the back panel, machine by machine", "",
		"No control surrounds a part on the panel, so each machine has its own fit here. The five photographs of one machine cross their sight lines. Each of the others has one photograph, whose sight line is cut with the panel's face at the rear edge. The columns give x along the panel.", "",
		f"| Dome | {' | '.join(machines)} | Largest difference |", "| --- |" + " ---: |" * (len(machines) + 1),
		*(f"| {part} | " + " | ".join(str(item["machines"][name]["x"]) if name in item["machines"] else "not read" for name in machines) + f" | {item['apart']} |" for part, item in raised["panel_machines"].items()), "",
		"### The drawing of the clear ramp", "",
		f"The {raised['ramp_drawing']['locator']}. The PDF page stretches the scanned sheet by a tenth, so that its circles are higher than wide; the factors {raised['ramp_drawing']['pixel_scale'][0]} and {raised['ramp_drawing']['pixel_scale'][1]} undo that. "
		f"{checks['controls']} of its parts lay it over the board with a residual of {laid['residual_max']}: the three rings, the two posts between them, the foot of lamp 49, the four fasteners of the metal flap at the ramp's foot, the two screws of the entrance gate's strip and the bend at the end of the exit gate's strip. They enclose every part that the drawing places. "
		f"Each of them, left out, lies at most {checks['left_out_max']} from where the others put it. Two reads of every part agree within {checks['readers_apart']}. "
		"Four places rest on this one factory drawing alone: the middle of the exit gate, which the SKILL SHOT sign and the museum hide on every photograph, and the three flash lamps below the ramp. No hole, photograph or table object contradicts them.",
		"", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		seed = camera_seed(root)
		for key, image in {**{key: photo["image"] for key, photo in seed["photos"].items()}, "the ramp's drawing": seed["drawing"]["image"]}.items():
			path = review / image["path"]
			if not path.is_file() or placements.sha(path) != image["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")
	if (tables := configured_root("PINMAME_VPX_SOURCES_ROOT")) is not None:
		for part, entry in camera_seed(root)["table_points"].items():
			[item] = load_json(tables / GAME.table.folder / GAME.table.extracted / f"gameitems/{entry['object']}.json").values()
			if [[round(p["x"], 4), round(p["y"], 4)] for p in item["drag_points"]] != entry["drag_points"]:
				raise RuntimeError(f"{part}: the table's {entry['object']} changed")

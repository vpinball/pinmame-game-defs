"""Time Machine (Data East 1988) placements: a photo register over the retained table's playfield picture, and cameras for the parts above and below the board and on the back panel."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

register = placements.register

MACHINE_ID = "data-east.time-machine.1988"
TABLE = "vpx-table.time-machine-2.4.1"
MANUAL = "manual.data-east.time-machine.1988"
PHOTOS = "photos.time-machine.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "8a2e9586380b9ccc3a5cd68693b9a0092d2d35b1728ef1bfeb658c60623c68d6"
CAMERAS = Path("tools/seeds/data-east/time-machine-1988-photo-cameras.json")
CAMERAS_SHA = "2451c08135e54c26c15da81d3596ea094c077a68b672b14a84d2470fd0416efc"
ILLUMINATION_RELAY = 11
OUTHOLE = "outhole-blade"

# The holes in the board that carry a socket of the general illumination.
ILLUMINATION = tuple(f"gi-hole-{n:02d}" for n in (*range(1, 31), 32))
INSERTS = (*range(9, 25), *range(31, 44), 45, 46, 48, 49, 50, 51, *range(55, 62), 63, 64)
LANES = (14, 17, 18, 19, 20, 25, 26, 27)
TROUGH = (11, 12, 13)
BUMPERS = {46: (52, 17), 47: (53, 18), 48: (54, 19)}
PAIRS = {12: (63, 39), 13: (64, 40), 14: (56, 32), 15: (55, 31)}
SLINGSHOTS = {"left": (21, 20), "right": (22, 21)}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"trough-switch-{n}" for n in TROUGH}
	plan.update({("switch", n): f"lane-slot-{n}" for n in LANES})
	plan.update({("switch", 31): "star-31", ("switch", 45): "super-vuk-cup"})
	for name, (lamp, coil) in BUMPERS.items():
		plan.update({("switch", name): f"bumper-{name}", ("lamp", lamp): f"bumper-{name}", ("solenoid", coil): f"bumper-{name}"})
	for side, (switch, coil) in SLINGSHOTS.items():
		plan.update({("switch", switch): (f"{side}-slingshot-hole-rear", f"{side}-slingshot-hole-front"), ("solenoid", coil): f"{side}-slingshot-arm"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan.update({("lamp", n): f"hot-dog-{n}-middle" for n in (44, 47)})
	plan.update({("solenoid", output): tuple(f"insert-{lamp}" for lamp in lamps) for output, lamps in PAIRS.items()})
	plan.update({("solenoid", 5): ("ramp-03", "ramp-06", "ramp-09", "insert-48"), ("solenoid", 6): ("ramp-02", "ramp-05", "ramp-08", "insert-48"), ("solenoid", 7): ("ramp-01", "ramp-04", "ramp-07", "ramp-10"),
		("solenoid", 8): ("hot-dog-47-rear", "hot-dog-47-front"), ("solenoid", 9): ("hot-dog-44-rear", "hot-dog-44-front"), ("solenoid", ILLUMINATION_RELAY): ILLUMINATION,
		("solenoid", 16): "lane-slot-17", ("solenoid", 26): "trough-switch-13", ("solenoid", 27): "super-vuk-cup", ("solenoid", 28): "lock-coil"})
	return plan


_BUMPER = "the pop bumper's centre"
_RAMP = "lamps of the row of ten below the floor of the centre ramp, counted from the rear"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover's wire" for n in LANES}, ("switch", 31): "the round hole of the star rollover, whose button stands in it",
	**{("switch", n): "the switch in the ball trough below the board" for n in TROUGH}, ("switch", 45): "the cup of the Super Vertical Up Kicker, whose switch stands at its side below the board",
	**{("switch", n): _BUMPER for n in BUMPERS}, **{("switch", n): "the two holes for the leaf switches behind the slingshot's rubber, the rear one first" for n, _ in SLINGSHOTS.values()},
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS}, **{("lamp", n): "the middle one of the three sockets below the long hot dog insert" for n in (44, 47)},
	("lamp", 48): "the large insert; its two bulbs stand in sockets below it",
	**{("lamp", lamp): "the pop bumper's centre; the bulb is under its cap" for lamp, _ in BUMPERS.values()},
	("solenoid", 5): f"three {_RAMP} (3, 6 and 9), then the STARWARP insert, which it shares with lamp 48 and output 6",
	("solenoid", 6): f"three {_RAMP} (2, 5 and 8), then the STARWARP insert, which it shares with lamp 48 and output 5",
	("solenoid", 7): f"four {_RAMP} (1, 4, 7 and 10)",
	**{("solenoid", output): f"the two sockets at the ends of the long hot dog insert, the rear one first; lamp {lamp} stands between them" for output, lamp in ((8, 47), (9, 44))},
	("solenoid", ILLUMINATION_RELAY): "the 31 holes in the board that carry a socket of the general illumination",
	**{("solenoid", output): f"the inserts of lamps {lamps[0]} and {lamps[1]}, in that order; below each the socket of the flash lamp stands beside the one of the lamp on a printed board" for output, lamps in PAIRS.items()},
	("solenoid", 16): "the slot of the lane's rollover. The kickback stands in front of it, at the foot of the lane, and throws the ball back up the lane over it",
	**{("solenoid", coil): "the pop bumper's centre; the coil is in its body below the board" for _, coil in BUMPERS.values()},
	**{("solenoid", coil): "the slot of the slingshot's arm; the coil hangs below the board" for _, coil in SLINGSHOTS.values()},
	("solenoid", 26): "the front position of the trough, from which the coil throws the ball into the shooter lane",
	("solenoid", 27): "the cup in which the ball rests; the coil stands below it", ("solenoid", 28): "the coil of the ball lock, which stands at the left edge beside the wireform",
}
PLAN = _plan()
# Parts that only cameras place: key -> (number of the placement, part in the camera seed, what it is).
_TARGET = "the middle of the target's face"
_LOCK = "the body of the switch on its bracket at the left edge; its lever reaches the wireform's track about 0.05 to the right"
_RAMP_SWITCH = "the switch at the end of the ramp"
LEGENDS = {30: ("legend-25k", "25K"), 29: ("legend-50k", "50K"), 28: ("legend-100k", "100K"), 27: ("legend-bonus", "BONUS HOLD"), 26: ("legend-extra", "EXTRA BALL"), 25: ("legend-double", "ALL SCORES DOUBLE")}
RAISED: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	**{("switch", n): ((1, f"target-{n}", _TARGET),) for n in (33, 34, 35, 41, 42, 43, 49, 50, 51)},
	**{("switch", n): ((1, f"lock-switch-{n}", _LOCK),) for n in (36, 37, 38)},
	**{("switch", n): ((1, f"ramp-switch-{side}", _RAMP_SWITCH),) for n, side in ((28, "left"), (29, "center"), (30, "right"))},
	("switch", 32): ((1, "star-32", "the star rollover's button"),), ("switch", 44): ((1, "wireform-switch", "the switch on the lower wire ramp"),),
	**{("lamp", n): ((1, part, f"the middle of the legend {text} on the back panel, which the lamp lights from behind"),) for n, (part, text) in LEGENDS.items()},
	("solenoid", 8): ((3, "dome-red", "the cap of the red dome in the rear left corner"), (4, "dome-green", "the cap of the green dome at the left edge")),
	("solenoid", 9): ((3, "dome-yellow", "the cap of the yellow dome in the rear right corner"), (4, "dome-blue", "the cap of the blue dome at the right edge")),
}
# The outhole's place is the one that the board's front edge does not reach.
OUTHOLE_ROWS = {("switch", 10): "the free end of the switch's blade, at the outhole", ("solenoid", 25): "the outhole, at the free end of the switch's blade; the coil below it kicks the ball from there into the trough"}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "emitter"}
DEVICES = {"switch": "switch.matrix", "lamp": "lamp.matrix", "solenoid": "coil.driver"}


def _device(key: placements.Key) -> str:
	return f"{DEVICES[key[0]]}-{key[1]}"


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Time Machine (Data East 1988)", driver="tmac_a24", definition=Path("machines/author-ready/data-east/time-machine-1988.json"),
	geometry=Path("tools/seeds/data-east/time-machine-1988-geometry.json"), geometry_sha256="f5960e50ffe419832a2dbddbc6ff9994b4500163d599888acad9e580aa62a050",
	register=Path("tools/seeds/data-east/time-machine-1988-photo-register.json"), register_sha256="3e4aa134e7e400f69444bbb89840a4b012a8e5d039bf2c6248e65aadfd9d3bd4",
	table=placements.Table(source=TABLE, folder=Path("data-east/time-machine-1988"), filename="Time Machine (Data East 1988) v.2.4.1.vpx",
		sha256="b6c4b39bc7a672c1914b25e19192ec4cde8432aae00f9a5cd913c9b2f3c3c4f4", size=223330304, manifest_sha256="48a001a522463f21c671058d1e8751fbce81dae11bc6d66e977844bb5217651b",
		file_count=3049, byte_count=313925219, script_sha256="1ab7a5cfd7c6e55652a1fc4f9a28e05fd55e24b732b897355e0daec1a5602ee1", extracted="vpxtool-extract"),
	frame_picture="a picture of the whole board that the table draws edge to edge",
	page_sources={"photos-20270101/": PHOTOS, "vpxtool-extract/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST),),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	published_ids={key: tuple(f"{_device(key)}.placement-{n}" for n in range(1, 2 if isinstance(names, str) else len(names) + 1)) for key, names in PLAN.items()},
	roles={("solenoid", n): "emitter" for n in (*range(5, 10), ILLUMINATION_RELAY, *range(12, 16))})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _objects(root: Path, seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The artwork that holds the cameras, and what checks the parts: the table's objects and the register's positions."""
	geometry, positions = placements.read_seeds(GAME, root)[0], placements.positions(GAME, root)["positions"]
	return {**{name: tuple(point) for name, point in seed["artwork"].items()}, **{name: (p["x"], p["y"]) for name, p in positions.items()}, **{name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}}


def seen(root: Path) -> dict[str, Any]:
	"""Every part as the cameras see it; a part too far from its object, or outside the controls, stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, _objects(root, seed))


def stable(root: Path) -> dict[str, Any]:
	"""How far each part moves from its measured place with the lenses that the controls allow and with the difference between two readers; slow, so tests run it only with the retained evidence."""
	seed = camera_seed(root)
	bare = {**seed, "parts": {name: {k: v for k, v in part.items() if k != "object"} for name, part in seed["parts"].items()}}
	return stability.measure(bare, _objects(root, seed), list(seed["parts"]), lens_range="controls")


def legends(root: Path) -> dict[int, dict[str, float]]:
	"""The legends of the back panel, placed by two sets of photographs; refused unless the sets agree along the panel."""
	seed = camera_seed(root)
	parts, moved, limit, out = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], {}
	for lamp, (part, _) in sorted(LEGENDS.items()):
		second = f"{part}-second"
		machines = [{seed["photos"][key]["machine"] for key in seed["parts"][name]["reads"]} for name in (part, second)]
		if machines[0] & machines[1]:
			raise RuntimeError(f"{part}: both sets of photographs show {sorted(machines[0] & machines[1])}")
		apart = round(abs(parts[part]["x"] - parts[second]["x"]), 3)
		if max(apart, moved[second]["apart_mixed_along"], moved[part]["mixed_along"], moved[second]["mixed_along"]) > limit:
			raise RuntimeError(f"{part}: the two sets do not put it at the same place along the panel")
		out[lamp] = {"first": parts[part]["x"], "second": parts[second]["x"], "apart": apart, "apart_mixed": moved[second]["apart_mixed_along"]}
	return out


def _outhole_rows(root: Path) -> list[dict[str, Any]]:
	position = placements.positions(GAME, root)["positions"][OUTHOLE]
	if not 1.0 < position["y"] <= 1.0 + camera_seed(root)["limit"] or position["status"] != "validated":
		raise RuntimeError("the outhole no longer lies just beyond the board's front edge")
	return [{"group": group, "address": address, "device_id": _device((group, address)), "placement_id": f"{_device((group, address))}.placement-1", "part": OUTHOLE, "role": "sensor" if group == "switch" else "effect",
		"x": position["x"], "y": 1.0, "status": "validated", "source_refs": [TABLE, PHOTOS, MANUAL],
		"projection": f"{what}, clamped to the board's front edge: the photographs put it at y {position['y']}, just in front of the board, where the manual's drawings have it as well; {placements.extrapolation_note(position['extrapolation'])}"}
		for (group, address), what in OUTHOLE_ROWS.items()]


def raised_rows(root: Path) -> list[dict[str, Any]]:
	"""The placements that the register's plan does not hold: those of the cameras, and the two at the outhole."""
	seed, rows = camera_seed(root), _outhole_rows(root)
	parts, moved, limit, panel = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], legends(root)
	for name in parts:
		if moved[name]["mixed_along" if "panel" in seed["parts"][name] else "mixed"] > limit:
			raise RuntimeError(f"{name}: it moves farther than {limit}")
	for key, items in sorted(RAISED.items()):
		for number, part, what in items:
			place, along = parts[part], key[0] == "lamp"
			height = f"{abs(place['height'])} units {'below' if place['height'] < 0 else 'above'} the board"
			note = f"{what}, {height}, from {place['photos']} photographs through cameras; it moves by at most {moved[part]['mixed_along' if along else 'mixed']}{' along the panel' if along else ''} with the lenses and the readers"
			if along:
				other = panel[key[1]]
				note += f". Photographs of other machines put it at x {other['second']} instead of {other['first']}, {other['apart']} apart and at most {other['apart_mixed']} for every mixture of the readers. The panel stands on the rear edge of the board, so y is 0"
			elif "object" in place:
				name = place["object"]
				note += f", and {'the hole below it in the corner of the board' if name in ('red-dome-plug', 'yellow-dome-hole') else f'the object `{name}` of the table'} lies {place['offset']} away"
			rows.append({"group": key[0], "address": key[1], "device_id": _device(key), "placement_id": f"{_device(key)}.placement-{number}", "part": part, "role": ROLES[key[0]], "x": place["x"], "y": 0.0 if along else place["y"],
				"status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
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
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"],
		"legends": {str(lamp): item for lamp, item in legends(root).items()}, "placements": raised_rows(root), "notes": seed["notes"], "other_sets": seed["other_sets"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["conflicts"] = []
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## The outhole, the parts above and below the board, and the back panel", "",
		f"{len(raised['placements'])} more placements, all `validated`. Two are at the outhole, which the register measures just beyond the board's front edge. The others come from photographs through cameras: {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the readers' reads and every lens that the controls allow; a legend on the back panel must do so along the panel.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Checked by, distance | Mixed | Worst |", "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {p['object'] + ', ' + str(p['offset']) if 'object' in p else '-'} | {moved['mixed']} | {moved['worst']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "### The legends of the back panel, from two sets of photographs", "", "| Lamp | First set, x | Second set, x | Apart | Apart for every mixture of the readers |", "| ---: | ---: | ---: | ---: | ---: |",
		*(f"| {lamp} | {item['first']} | {item['second']} | {item['apart']} | {item['apart_mixed']} |" for lamp, item in raised["legends"].items()), "", "No machine is in both sets. The two sets differ more in depth and height, which the recorded place does not use.",
		"", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		"For comparison:", "", *(f"- {text}" for text in raised["other_sets"]), "", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

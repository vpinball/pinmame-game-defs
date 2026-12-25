"""Measured positions of the Doctor Who record.

Two pinned seeds carry the evidence beside the drawing callouts. The photo register compares openings of the table's flat
picture of the playfield with the same parts on photographs of a bare board and of the undersides of two machines, and the
lamps of the mini-playfield on a scan and a photograph of it. The camera seed locates the ESCAPE targets and the five white
buttons of the raised mini-playfield from photographs taken at an angle. ``apply`` gives the definition the settled
placements and runs the drawing callout check on them; ``summary`` reports how each was settled, together with the figures
of the parts that the photographs show but do not settle.
"""

from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability as stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "bally.doctor-who.1992"
GAME = "dw_l2"
CALLOUTS = Path("tools/seeds/bally/doctor-who-1992-callouts.json")
SEEDS = {
	"register": (Path("tools/seeds/bally/doctor-who-1992-photo-register.json"), "db4fadeee4a0690f883b3bf92d88e63ea64813a68e4b760c5d880f818af14b68"),
	"cameras": (Path("tools/seeds/bally/doctor-who-1992-cameras.json"), "3bf28b221710471cd7a82796481aaa34718e59377c684bb71c28fac5fee2e84c"),
}
WIDTH, HEIGHT = 952.965, 2162.0
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "e0d3cc5d023f435998e771937ce2da803de7b22f63d5b5d0d86416de3c488e55",
	"placement-reads": "7c3f2ff202c98488d9063bab70efb0039fe19047421f2d31f96cce27dbe3747f",
}
EXTRACTION = Path("bally/doctor-who-1992/extracted-vpxtool")

TABLE = "vpx-table.dw-vpw-1-1"
PHOTOS = "photographs.doctor-who.owners"
# A coil acts on the ball where the switch beside it senses the ball.
FOLLOWS = {
	"device.outhole.effect": "switch.matrix-28.sensor",
	"device.trough-ball-release.effect": "switch.matrix-25.sensor",
	"device.shooter.effect": "switch.matrix-17.sensor",
}
# The socket of string 3 for which the table has no light.
ADDED = "gi.string-3.emitter.10"
MEASURED_PART = {
	"switch.matrix-25.sensor": "the end of the switch's wire over the ball slot of the trough",
	"switch.matrix-26.sensor": "the point where the switch's wire crosses the ball slot of the trough",
	"switch.matrix-27.sensor": "the point where the switch's wire crosses the ball slot of the trough",
	"switch.matrix-28.sensor": "the end of the switch's wire in the round end of the slot under the outhole",
	"device.escape-doctor-1-flasher.emitter": "the hole of its socket",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> dict[str, dict[str, Any]]:
	seeds = {}
	for name, (path, digest) in SEEDS.items():
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
		seeds[name] = load_json(root / path)
		if seeds[name]["machine_id"] != MACHINE_ID:
			raise RuntimeError("spatial seeds belong to another machine")
	return seeds


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every measured placement and the results of the checks; ``table`` holds the table coordinates by placement ID."""
	objects = {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seeds["register"]["objects"].items()}
	measured = register.evaluate(seeds["register"], objects)
	points = {**{name: tuple(point) for name, point in seeds["cameras"]["matched"].items()}, **table}
	located = {}
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row: dict[str, Any] = {"x": item["x"], "y": item["y"], "measurement": item, "settled": item["enclosed"] or "extrapolation" in item}
		for check in item["checks"]:
			if "object" in check:
				# The table's own coordinate stays where the measurement confirms it.
				if register.distance(objects[check["object"]], table[name]) > 1e-4:
					raise ValueError(f"{name}: the checked object is not the one that places it")
				row.update(x=table[name][0], y=table[name][1], object=check["object"], object_offset=check["offset"])
		rows[name] = row
	for group, seed in seeds["cameras"]["groups"].items():
		located[group] = {**cameras.evaluate(seed, points), "spreads": stability.spreads(seed, points)}
		cameras.check_placements(seed, located[group], table)
		for part, item in seed["parts"].items():
			if "placement" not in item:
				continue
			name, seen = item["placement"], located[group]["parts"][part]
			if name in rows or seen["object"] != name:
				raise ValueError(f"{name} is placed twice or compared with another part")
			rows[name] = {"x": table[name][0], "y": table[name][1], "cameras": seen, "settled": True}
	return rows, {"register": measured, "cameras": located}


def _camera(photo: dict[str, Any], names: list[str], points: dict[str, tuple[float, float]]) -> tuple[list[float], tuple[float, float]]:
	size = (photo["image"]["width"], photo["image"]["height"])
	controls = [(tuple(photo["reads"][name]), [points[name][0] * WIDTH, points[name][1] * HEIGHT, 0.0]) for name in names]
	return cameras.solve_camera(photo["start"], size, controls), size


def _fit(photo: dict[str, Any], camera: tuple[list[float], tuple[float, float]], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	offsets = [math.dist(cameras.image_of(*camera, [points[name][0] * WIDTH, points[name][1] * HEIGHT, 0.0]), photo["reads"][name]) for name in photo["controls"]]
	return {"board": photo["board"], "locator": photo["locator"], "image_sha256": photo["image"]["sha256"], "controls": len(offsets), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1)}


def _crossed(photos: dict[str, Any], views: dict[str, Any], reads: dict[str, str]) -> dict[str, Any]:
	point, spread = cameras.locate([(*views[key], tuple(photos[key]["reads"][read])) for key, read in reads.items()], (WIDTH, HEIGHT))
	return {"x": round(point[0], 3), "y": round(point[1], 3), "height": round(point[2]), "largest_pixels": round(spread, 1)}


def ramp_gate(seeds: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""Where two photographs put the wire of the lower ramp's entry gate. Its place lies outside their controls, so it settles nothing."""
	item, points = seeds["cameras"]["unsettled"]["ramp gate"], seeds["cameras"]["matched"]
	photos = item["photos"]
	views = {key: _camera(photo, sorted(photo["controls"]), points) for key, photo in photos.items()}
	ends = {end: _crossed(photos, views, {key: end for key in photos}) for end in item["ends"]}
	middle = tuple(sum(end[axis] for end in ends.values()) / len(ends) for axis in ("x", "y"))
	corners = register.hull([tuple(points[name]) for photo in photos.values() for name in photo["controls"]])
	return {"photos": {key: _fit(photo, views[key], points) for key, photo in photos.items()}, "ends": ends,
		"middle": [round(value, 3) for value in middle], "beyond_controls": round(register.beyond(middle, corners), 3)}


def back_panel(seeds: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""What each photograph says about the three bulbs at the panel behind the playfield.

	``at_edge`` is the point of the line of sight that lies over the rear edge, which assumes what it would have to show.
	``hold_out`` repeats the fit without the rear controls: the kept ones lie as far from the rearmost control as twice its
	distance from the edge, and the largest error with which the others are then found is the worth of the photograph at the edge.
	"""
	item, points = seeds["cameras"]["unsettled"]["back panel"], seeds["cameras"]["matched"]
	photos, views, result = item["photos"], {}, {"photos": {}, "bulbs": {}}
	for key, photo in photos.items():
		views[key] = _camera(photo, sorted(photo["controls"]), points)
		rear = min(points[name][1] for name in photo["controls"])
		kept = [name for name in sorted(photo["controls"]) if points[name][1] >= 3 * rear]
		held = [name for name in sorted(photo["controls"]) if name not in kept]
		entry = {**_fit(photo, views[key], points), "edge_beyond_controls": round(rear, 3), "enough_controls": len(photo["controls"]) >= cameras.MIN_CONTROLS}
		if len(kept) >= cameras.MIN_CONTROLS:
			camera, size = _camera(photo, kept, points)
			errors = [math.dist(cameras.locate_level(camera, size, tuple(photo["reads"][name]), 0.0, (WIDTH, HEIGHT))[:2], points[name]) for name in held]
			entry["hold_out"] = {"held_out": len(held), "worst_error": round(max(errors), 4)}
		result["photos"][key] = entry
	for bulb, placement in item["bulbs"].items():
		edge = {}
		for key, photo in photos.items():
			def residuals(point: list[float]) -> list[float]:
				seen = cameras.image_of(*views[key], [point[0], 0.0, point[1]])
				return [seen[axis] - photo["reads"][bulb][axis] for axis in (0, 1)]
			point = cameras.least_squares(residuals, [WIDTH * 0.85, -50.0], [1.0, 1.0])
			if math.hypot(*residuals(point)) <= 0.5:
				edge[key] = {"x": round(point[0] / WIDTH, 3), "height": round(-point[1])}
		boards = sorted({photo["board"] for photo in photos.values()})
		crossed = {}
		for board in boards:
			keys = [key for key, photo in photos.items() if photo["board"] == board]
			if len(keys) > 1:
				crossed[board] = _crossed(photos, views, {key: bulb for key in keys})
		good = [key for key in photos if result["photos"][key]["enough_controls"]]
		crossed["one photograph of each machine"] = _crossed(photos, views, {key: bulb for key in good})
		result["bulbs"][bulb] = {"placement": placement, "at_edge": edge, "crossed": crossed}
	return result


def sentence(name: str, row: dict[str, Any]) -> str:
	"""How one placement was settled, for its device note."""
	if "cameras" in row:
		seen = row["cameras"]
		return f"located on {seen['photos']} photographs taken at an angle, {seen['offset']} from the table's object, which gives the coordinate"
	item = row["measurement"]
	seen = [check for check in item["checks"] if "page" in check]
	where = "the picture of the playfield" if item["page"] == "picture" else f"the photograph '{item['page']}'"
	text = f"{MEASURED_PART.get(name, 'the shaft hole of the flipper')}, measured on {where} and found within {max(check['offset'] for check in seen)} on {len(seen)} other picture{'s' if len(seen) > 1 else ''} ({', '.join(check['page'] for check in seen)})"
	if "extrapolation" in item:
		text += f"; accepted outside the controls of one of two machines' photographs ({register.extrapolation_figures(item['extrapolation'])}; they differ by {item['extrapolation']['disagreement']})"
	if "object" in row:
		text += f"; the table's object lies {row['object_offset']} away and gives the coordinate"
	return text


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of one general-illumination string were settled."""
	board = [name for name in names if rows[name]["measurement"]["page"] == "picture"]
	ring = max(check["offset"] for name in board for check in rows[name]["measurement"]["checks"] if check.get("page") == "bare board")
	table = max(rows[name]["object_offset"] for name in board if "object" in rows[name])
	text = (
		f"{len(board)} sockets lie in the playfield, each measured at its hole on the picture of the playfield and found within {ring} on the photograph of another "
		f"machine's bare board, whose owner ringed every hole in the colour of its string; the table's lights lie within {table} of them and give the coordinates"
	)
	if ADDED in names:
		text += f". Placement 10 ({rows[ADDED]['x']}, {rows[ADDED]['y']}) has no light in the table and is recorded where it was measured"
	mini = [name for name in names if name not in board]
	if mini:
		held = [name for name in mini if not rows[name]["settled"]]
		text += (
			f". {len(mini)} more sockets are on the mini-playfield, measured on a scan of it and found within {max(check['offset'] for name in mini for check in rows[name]['measurement']['checks'] if 'page' in check)} "
			f"on a photograph of another one; placements {' and '.join(name.rsplit('.', 1)[1] for name in held)} lie outside the parts that tie the scan to the playfield and stay observed"
		)
	return text


def apply(definition: dict[str, Any], root: Path, callout_source: str) -> dict[str, dict[str, Any]]:
	"""Give the definition its measured placements, then let the drawing callouts decide the remaining ones."""
	seeds = read_seeds(root)
	callouts = load_json(root / CALLOUTS)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	rows, _ = resolve(seeds, drawing.placements_of(definition))
	owner = {placement["id"]: device for device in devices.values() for placement in (device.get("spatial") or {}).get("placements") or []}
	string = devices[ADDED.split(".emitter")[0]]
	owner[ADDED] = string
	string["spatial"]["placements"].append({"id": ADDED, "role": "emitter", "space": "playfield", "x": 0.0, "y": 0.0, "provenance": {"status": "observed", "source_refs": []}})
	placements = {placement["id"]: placement for device in devices.values() for placement in (device.get("spatial") or {}).get("placements") or []}
	for name, row in rows.items():
		refs = [TABLE] if "cameras" in row or "object" in row else []
		placements[name].update(x=row["x"], y=row["y"], provenance={"status": "observed", "source_refs": refs + [PHOTOS]})
	for name, other in FOLLOWS.items():
		placements[name].update(x=placements[other]["x"], y=placements[other]["y"], provenance={"status": "observed", "source_refs": list(placements[other]["provenance"]["source_refs"])})
	drawing.apply_to_definition(definition, callouts, callout_source)
	for name, row in rows.items():
		if row["settled"]:
			placements[name]["provenance"]["status"] = "validated"
	for name, other in FOLLOWS.items():
		placements[name]["provenance"] = {"status": placements[other]["provenance"]["status"], "source_refs": list(dict.fromkeys(placements[other]["provenance"]["source_refs"] + placements[name]["provenance"]["source_refs"]))}
	rank = {"observed": 0, "validated": 1}
	for identifier, device in devices.items():
		mine = [placement for name, placement in placements.items() if owner[name] is device]
		if not mine:
			continue
		device["spatial"]["status"] = min((placement["provenance"]["status"] for placement in mine), key=rank.__getitem__)
		names = [placement["id"] for placement in mine if placement["id"] in rows]
		if device["kind"] == "gi":
			device["physical"]["quantity"] = len(names)
			text = sockets(names, rows)
		elif names:
			text = ". ".join(sentence(name, rows[name]) for name in names)
		elif mine[0]["id"] in FOLLOWS:
			text = f"where {FOLLOWS[mine[0]['id']].rsplit('.', 1)[0]} senses the ball on which the coil acts"
		else:
			continue
		device["physical"]["notes"] += f" Position (see the spatial report): {text}."
	return rows


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements behind ``definition``."""
	seeds = read_seeds(root)
	rows, results = resolve(seeds, drawing.placements_of(definition))
	photos, views = seeds["register"], seeds["cameras"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"], "rejected_reads": photos["rejected_reads"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"],
		},
		"photo_cameras": {
			**entry("cameras"), "second_reads_by": views["second_reads_by"],
			"groups": {group: {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "photos": {key: {**results["cameras"][group]["photos"][key], "board": photo["board"], "locator": photo["locator"], "image_sha256": photo["image"]["sha256"]} for key, photo in seed["photos"].items()}, "parts": results["cameras"][group]["parts"], "spreads": results["cameras"][group]["spreads"]} for group, seed in views["groups"].items()},
		},
		"not_settled_by_photographs": {"ramp_gate": ramp_gate(seeds), "back_panel": back_panel(seeds)},
		"measured_parts": MEASURED_PART, "follows": FOLLOWS, "socket_without_table_light": ADDED,
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	pages = [page["image"] for page in seeds["register"]["pages"].values() if page["image"]["root"] == "review-artifacts"]
	pages += [photo["image"] for group in (*seeds["cameras"]["groups"].values(), *seeds["cameras"]["unsettled"].values()) for photo in group["photos"].values()]
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
		for image in pages:
			if sha(review_artifacts / image["path"]) != image["sha256"]:
				raise RuntimeError(f"retained picture changed: {image['path']}")
	if vpx_sources is None:
		return
	picture = seeds["register"]["pages"]["picture"]["image"]
	if sha(vpx_sources / picture["path"]) != picture["sha256"]:
		raise RuntimeError("the table's playfield picture changed")
	for name, item in seeds["register"]["objects"].items():
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		place = body.get("center") or body.get("position")
		if place is None:
			corners = body["drag_points"]
			place = {axis: sum(point[axis] for point in corners) / len(corners) for axis in ("x", "y")}
		if (place["x"], place["y"]) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")

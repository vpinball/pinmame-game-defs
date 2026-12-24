"""Measured positions of the Stargate record.

Three pinned seeds carry the evidence. The photo register compares holes and slots on a flat scan of a bare playfield with
the same holes and bulbs on a photograph of a populated one. The callout seed fits the numbered callouts of the manual's two
location drawings and measures the parts that only the drawings show. The camera seed locates parts above the board from
photographs taken at an angle. ``apply`` replaces the playfield placements that the curator took from the table with the
settled ones; ``summary`` reports how each was settled.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "gottlieb.stargate.1995"
GAME = "stargat5"
SEEDS = {
	"register": (Path("tools/seeds/gottlieb/stargate-1995-photo-register.json"), "9ef60f6f8db6797d561b66cb8e34672403e02694a9e494270141ad1d02c9183b"),
	"callouts": (Path("tools/seeds/gottlieb/stargate-1995-callouts.json"), "675d8f11e5d025e1dde7e1ccb2a800e0c13f707bb7bfe673db37a8601e66259e"),
	"cameras": (Path("tools/seeds/gottlieb/stargate-1995-cameras.json"), "7cdbb66df87bd63f652a6a1c9897d27077190c26d8281ce1897c6ce893c575f2"),
}
WIDTH, HEIGHT = 952.941, 2164.706
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "c9cc76d577b9898f81a2a158c52cd7d56a1df2c6a0c5171b835c61d07827f26b",
	"scan": "36f391414730589cb8cca4cee318ba498654c3d6996d073679b52801e7dbc245",
	"placement-reads": "0fdaea0e53e7ca4e1bb38224fb970cd436ff39815fd7a1c6a115d0d780c8f70c",
}
MANUAL_FOLDER_SHA256 = "0459a79c24fd961665e378590dcdf54746957942671f38501629797ac0025acd"
EXTRACTION = Path("gottlieb/stargate-1995/v2.0/extracted-vpxtool")
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02
# The glider's forward drive swings, so its cover screw may be turned about the axis but has to keep its distance (table units).
SWING_RADIUS_LIMIT = 10

TABLE = "vpx-table.stargate-vpw-2-0"
TABLE_EXTRACTION = "vpx-extraction.stargate-vpw-2-0"
MANUAL = "manual.gottlieb.stargate.operation"
PHOTOS = "photographs.stargate.owners"
SCAN = "scan.stargate.bare-playfield"

# What was measured where the device itself is not the measured part.
MEASURED_PART = {
	"switch.matrix-14.sensor": "the opening behind the kicking target",
	"device.left-kicking-target.effect": "the opening behind the kicking target",
	"switch.matrix-21.sensor": "the glider drive assembly that carries the switch",
	"switch.matrix-24.sensor": "the outhole switch's lever",
	"switch.matrix-34.sensor": "the trough switch's lever",
	"switch.matrix-101.sensor": "the ball gate's pivot hole",
	"device.lower-left-ball-gate.effect": "the ball gate's pivot hole",
	"device.glider-motor-forward.effect": "the glider drive assembly that carries the motor",
	"device.ball-release.effect": "the coil",
	"lamp.matrix-67.emitter": "the insert's printed text",
}
FOLLOWS = {"device.outhole.effect": "switch.matrix-24.sensor"}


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


def object_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""The points a photograph's parts and controls are compared with: table objects, scan reads and drawing measurements."""
	points = {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seeds["register"]["objects"].items()}
	scan = seeds["register"]["pages"]["scan"]
	points.update({f"scan {name}": (read["pixel"][0] / scan["image"]["width"], read["pixel"][1] / scan["image"]["height"]) for name, read in scan["reads"].items()})
	points.update({f"drawing {name}": drawing.measured(seeds["callouts"], name) for name in seeds["callouts"]["measurements"]})
	points.update({name: tuple(point) for name, point in seeds["cameras"]["matched"].items()})
	return points


def _swing(seeds: dict[str, dict[str, Any]], axis_point: tuple[float, float], located: dict[str, Any]) -> dict[str, float]:
	"""Compare the distance of the glider drive's cover screw from the swing axis on the drawing and on the photographs."""
	arms = [((x - axis_point[0]) * WIDTH, (y - axis_point[1]) * HEIGHT) for x, y in (drawing.measured(seeds["callouts"], "part.glider-cover-screw"), (located["x"], located["y"]))]
	drawn, seen = (math.hypot(*arm) for arm in arms)
	if abs(drawn - seen) > SWING_RADIUS_LIMIT:
		raise ValueError(f"the glider drive's cover screw is {seen:.0f} units from the swing axis, {drawn:.0f} on the drawing")
	turn = math.degrees(math.atan2(arms[1][0], -arms[1][1]) - math.atan2(arms[0][0], -arms[0][1]))
	return {"drawn_distance": round(drawn), "photographed_distance": round(seen), "turned_degrees": round(turn)}


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the three checks; ``table`` holds the table coordinates by placement ID."""
	objects = object_points(seeds)
	measured = register.evaluate(seeds["register"], objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		if name.startswith("part."):
			continue
		row = {"x": item["x"], "y": item["y"], "measurement": item}
		near = [check for check in item["checks"] if "object" in check]
		if near:
			if len(near) != 1 or near[0]["offset"] > TABLE_AGREEMENT:
				raise ValueError(f"{name}: the table object does not confirm the measurement")
			row.update(x=round(objects[near[0]["object"]][0], 6), y=round(objects[near[0]["object"]][1], 6), object=near[0]["object"], object_offset=near[0]["offset"])
		rows[name] = row
	axis_point = None
	for name, ends in seeds["register"]["midpoints"].items():
		sides = [measured["positions"][end] for end in ends]
		axis_point = tuple(sum(side[axis] for side in sides) / 2 for axis in "xy")
		rows[name] = {"x": round(axis_point[0], 3), "y": round(axis_point[1], 3), "midpoint": ends, "enclosed": all(side["enclosed"] for side in sides)}
	for name, item in seeds["callouts"]["measurements"].items():
		if not name.startswith("part."):
			x, y = drawing.measured(seeds["callouts"], name)
			rows[name] = {"x": x, "y": y, "drawn": item}
	swing = _swing(seeds, axis_point, located["parts"]["cover_screw_2"])
	for name in ("switch.matrix-21.sensor", "device.glider-motor-forward.effect"):
		rows[name]["swing"] = swing
	for part, item in seeds["cameras"]["parts"].items():
		name = item.get("placement")
		if name is None:
			continue
		seen = located["parts"][part]
		if name not in rows:
			rows[name] = {"x": seen["x"], "y": seen["y"]}
			if "object" in seen:
				if seen["offset"] > TABLE_AGREEMENT:
					raise ValueError(f"{name}: the table object does not confirm the photographs")
				x, y = objects[seen["object"]]
				rows[name].update(x=round(x, 6), y=round(y, 6), object=seen["object"], object_offset=seen["offset"])
		rows[name]["cameras"] = seen
	for name, other in FOLLOWS.items():
		rows[name] = {"x": rows[other]["x"], "y": rows[other]["y"], "follows": other}
	for name in seeds["callouts"]["checks"]:
		if name not in rows:
			rows[name] = {"x": table[name][0], "y": table[name][1], "from_table": True}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")}
	cameras.check_placements(seeds["cameras"], located, places)
	cameras.refuse_swaps([(name, (item["x"], item["y"])) for name, item in measured["positions"].items() if name in places], places)
	for row in rows.values():
		settled = row.get("measurement", row).get("enclosed") or "cameras" in row or "swing" in row or row.get("callout", {}).get("agrees")
		row["status"] = "validated" if settled else "observed"
	return rows, {"register": measured, "callouts": decided, "cameras": located, "swing": swing}


def references(row: dict[str, Any]) -> list[str]:
	refs = [TABLE, TABLE_EXTRACTION] if "object" in row or "from_table" in row or "follows" in row else []
	if "measurement" in row or "midpoint" in row:
		refs += [SCAN, PHOTOS]
	if "drawn" in row or row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	if "cameras" in row or "swing" in row:
		refs.append(PHOTOS)
	return list(dict.fromkeys(refs))


def sentence(name: str, row: dict[str, Any], seeds: dict[str, dict[str, Any]]) -> str:
	"""How one placement was settled, for its device note."""
	parts = []
	what = MEASURED_PART.get(name)
	if "object" in row:
		parts.append(f"the table's {row['object']}")
	elif "from_table" in row:
		parts.append("the table's own object")
	elif "follows" in row:
		parts.append("at the outhole switch, where the coil meets the ball")
	elif "midpoint" in row:
		parts.append("the axis of the glider's swing drive, halfway between the two arc-shaped slots in which the arms of its bracket move, on the scan and on the populated board")
	elif "drawn" in row:
		parts.append(f"measured on the {seeds['callouts']['pages'][row['drawn']['page']]['locator'].split(': ')[1]} drawing, {row['drawn']['part']}")
	elif "cameras" in row:
		parts.append(f"{what}, located on {row['cameras']['photos']} photographs taken at an angle")
	else:
		parts.append(what or "its socket hole")
	if "measurement" in row:
		item = row["measurement"]
		seen = next(check for check in item["checks"] if "page" in check)
		parts.append(f"{what + ' ' if what and 'object' in row else ''}measured on the scan of a bare playfield, seen within {seen['offset']} on the populated board" + (f", {row['object_offset']} from the table object" if "object" in row else ""))
	if "cameras" in row and "drawn" in row:
		parts.append(f"photographs of the machine show it {row['cameras']['offset']} away")
	elif "cameras" in row and "object" in row:
		parts.append(f"{what}, located on {row['cameras']['photos']} photographs taken at an angle, lies {row['object_offset']} from it")
	if "swing" in row:
		parts.append(f"the assembly swings with the glider: photographs show its cover screw about as far from the axis as drawn ({row['swing']['photographed_distance']} against {row['swing']['drawn_distance']} table units), turned by {row['swing']['turned_degrees']} degrees; the placement is the drawn centre position")
	if "callout" in row:
		callout = row["callout"]
		parts.append(f"callout {callout['label']} of the {seeds['callouts']['pages'][callout['page']]['locator'].split(': ')[1]} drawing marks a part {max(callout['control_offset'], callout['callout_offset'])} away")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of a lamp string were settled."""
	seen = max(next(check["offset"] for check in rows[name]["measurement"]["checks"] if "page" in check) for name in names)
	matched = [rows[name]["object_offset"] for name in names if "object" in rows[name]]
	moved = [name.rsplit(".", 1)[1] for name in names if "object" not in rows[name]]
	return (
		f"{len(names)} socket holes measured on the scan of a bare playfield, each seen within {seen} on the populated board; {len(matched)} keep the "
		f"coordinate of the table's light, which lies within {max(matched)}, and placement {', '.join(moved)} is recorded where its hole was measured"
	)


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def table_points(definition: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {p["id"]: (p["x"], p["y"]) for key in ("inputs", "outputs") for device in definition[key] for p in device.get("spatial", {}).get("placements", [])}


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Replace every playfield placement by the settled ones and return them."""
	seeds = read_seeds(root)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	table = table_points(definition)
	rows, _ = resolve(seeds, table)
	if set(table) != set(rows):
		raise RuntimeError(f"placements not settled or unknown: {sorted(set(table) ^ set(rows))}")
	placed: dict[str, list[str]] = {}
	for name in table:
		placed.setdefault(split(name)[0], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		placements = [{"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name])}} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		text = sentence(names[0], rows[names[0]], seeds) if len(names) == 1 else sockets(names, rows)
		device["physical"]["notes"] += (" Position (see the spatial report): " + text).rstrip(".") + "."
	return rows


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements behind ``definition``."""
	seeds = read_seeds(root)
	_, results = resolve(seeds, table_points(definition))
	photos, callouts, views = seeds["register"], seeds["callouts"], seeds["cameras"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"], "midpoints": photos["midpoints"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"], "measurements": callouts["measurements"],
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()}, "placements": results["callouts"]["placements"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"],
			"photos": {key: {**value, "locator": views["photos"][key]["locator"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"parts": results["cameras"]["parts"], "glider_drive": results["swing"],
		},
		"measured_parts": MEASURED_PART,
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None, manuals: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
		for seed in seeds.values():
			for page in (seed.get("pages") or seed["photos"]).values():
				if sha(review_artifacts / page["image"]["path"]) != page["image"]["sha256"]:
					raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	if manuals is not None and check_manifest(manuals / "by-machine" / MACHINE_ID / "local", GAME) != MANUAL_FOLDER_SHA256:
		raise RuntimeError("retained manual changed")
	if vpx_sources is None:
		return
	for name, item in seeds["register"]["objects"].items():
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		centre = body.get("center") or body["position"]
		if (centre["x"], centre["y"]) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")
	for page in seeds["callouts"]["pages"].values():
		for control in page["controls"]:
			if "object_file" not in control:
				continue
			if sha(vpx_sources / EXTRACTION / control["object_file"]) != control["object_sha256"]:
				raise RuntimeError(f"table object changed: {control['object_file']}")
			centre = next(iter(load_json(vpx_sources / EXTRACTION / control["object_file"]).values()))["center"]
			if register.distance((centre["x"] / WIDTH, centre["y"] / HEIGHT), tuple(control["xy"])) > 1e-6:
				raise RuntimeError(f"control does not lie at its table object: {control['object']}")

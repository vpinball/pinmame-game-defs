"""Measured positions of the Cyclone record.

Three pinned seeds carry the evidence. The photo register compares holes, windows and sockets on the table's flat picture
of the playfield with the same parts on photographs of the undersides of an original board, of a new one and of another
machine. The callout seed fits the numbered callouts of the manual's three location drawings. The camera seed locates the
parts above the board and on the panel behind it from photographs taken at an angle. ``apply`` replaces the playfield
placements that the curator took from the table with the settled ones and adds those the table has no object for;
``summary`` reports how each was settled.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.cyclone.1988"
GAME = "cycln_l5"
SEEDS = {
	"register": (Path("tools/seeds/williams/cyclone-1988-photo-register.json"), "70abd2f9aa1205ef68782f4fc2682e846904c187d799c3485ed4ffbce9591213"),
	"callouts": (Path("tools/seeds/williams/cyclone-1988-callouts.json"), "cc6ce15a9deb329b09d6ac7afe97e2b5d4edaf572080812022add71c1f5ee5f4"),
	"cameras": (Path("tools/seeds/williams/cyclone-1988-cameras.json"), "85a5581eee0637e08139079df5a35bd67c2d5c5d5955b360c78cded51f128089"),
}
GEOMETRY = Path("tools/seeds/williams/cyclone-1988-geometry.json")
WIDTH, HEIGHT = 952.965, 1976.52
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "daca4a4f84f5d535343e50883bda00a7783239b28bb234e57aa9081b7e64d15d",
	"placement-reads": "5a3da69a80303ed4794c7548ec36d5acec549e8fbc4a9dde146422e6bae7c8ff",
}
EXTRACTION = Path("williams/cyclone-1988/v1.5/extracted-vpxtool")
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02

TABLE = "vpx-table.cyclone.v1-5"
TABLE_EXTRACTION = "vpx-extraction.cyclone.v1-5"
MANUAL = "manual.williams.cyclone.1988"
PHOTOS = "photographs.cyclone.owners"

GI = "device.playfield-g-i-relay"
# Lights of the table's G.I. collection with no socket on any photographed board: one stands over a plain hole, the other
# over the hole through which a flasher's wires pass. Their placement IDs are retired.
REMOVED = {f"{GI}.emitter.10": "GILight10", f"{GI}.emitter.32": "GILight35"}
# Placements at the position of another one.
FOLLOWS = {"device.outhole-kicker.effect": "switch.matrix-10.sensor"}
# What was measured where the device itself is not the measured part.
MEASURED_PART = {
	"switch.matrix-10.sensor": "the end of the outhole microswitch's arm, over the opening under the outhole",
	"switch.matrix-11.sensor": "the microswitch on the clear ball channel under the playfield, below the cellar hole",
	"switch.matrix-13.sensor": "the opening of the kickbig",
	"device.boomerang-kickbig.effect": "the opening of the kickbig",
	"switch.matrix-18.sensor": "the slot of the drop target",
	"device.center-drop-target-reset.effect": "the slot of the drop target",
	"switch.matrix-19.sensor": "the rear sixth of the slot of the three duck targets",
	"switch.matrix-20.sensor": "the middle of the slot of the three duck targets",
	"switch.matrix-21.sensor": "the front sixth of the slot of the three duck targets",
	"switch.matrix-22.sensor": "the rear sixth of the slot of the three Ball Toss targets",
	"switch.matrix-23.sensor": "the middle of the slot of the three Ball Toss targets",
	"switch.matrix-24.sensor": "the front sixth of the slot of the three Ball Toss targets",
	"switch.matrix-26.sensor": "the slot at the end of the shooter channel",
	"device.ball-shooter-kickbig.effect": "the front end of the slot at the end of the shooter channel",
	"switch.matrix-32.sensor": "the middle of the switch's wire over the ramp",
	"switch.matrix-34.sensor": "the middle between the two upper corners of the switch's wire over the ramp",
	"switch.matrix-35.sensor": "the hole of the leaf switch behind the rubber",
	"switch.matrix-36.sensor": "the hole of the leaf switch behind the rubber",
	"switch.matrix-37.sensor": "the hole of the leaf switch behind the rubber",
	"switch.matrix-57.sensor": "the flipper's shaft hole",
	"switch.matrix-58.sensor": "the flipper's shaft hole",
	"switch.matrix-59.sensor": "the opening behind the target",
	"switch.matrix-60.sensor": "the centre hole of the jet bumper",
	"switch.matrix-61.sensor": "the centre hole of the jet bumper",
	"switch.matrix-62.sensor": "the centre hole of the jet bumper",
	"device.left-jet-bumper.effect": "the centre hole of the jet bumper",
	"device.right-jet-bumper.effect": "the centre hole of the jet bumper",
	"device.bottom-jet-bumper.effect": "the centre hole of the jet bumper",
	"switch.matrix-63.sensor": "the window of the kicker arm",
	"switch.matrix-64.sensor": "the window of the kicker arm",
	"device.left-kicker-sling.effect": "the window of the kicker arm",
	"device.right-kicker-sling.effect": "the window of the kicker arm",
	"device.ferris-wheel-motor-relay.effect": "the cut-out under the Ferris wheel",
	"device.cyclone-right-eye-flashers.emitter": "the hole under the dome",
	"device.spins-mystery-wheel-flasher.emitter": "its socket under the arrow insert it shares with lamp 18",
	"device.boomerang-flashers.emitter.1": "the glass of its bulb, whose socket lies flat beside the rear window of the boomerang channel",
	"device.boomerang-flashers.emitter.2": "the glass of its bulb, whose socket lies flat beside the middle window of the boomerang channel",
	"device.boomerang-flashers.emitter.3": "the visible end of its socket at the edge of the kickbig's plate, which covers the bulb",
	"device.spook-house-left-fireworks-flashers.emitter": "its tube-shaped socket",
	"device.ferris-wheel-flashers.emitter": "the top of the dome behind the Ferris wheel",
	"device.ferris-wheel-flashers.emitter.2": "the left dome on the panel behind the playfield",
	"device.top-middle-left-eye-flashers.emitter": "the right dome on the panel behind the playfield",
	"device.ducks-right-fireworks-flashers.emitter": "the top of the dome above the duck targets",
	"device.ducks-right-fireworks-flashers.emitter.2": "its socket in the hole behind the duck targets",
	"lamp.matrix-9.emitter.1": "the front seat of the bracket over the arrow insert",
	"lamp.matrix-9.emitter.2": "the rear seat of the bracket over the arrow insert",
	**{f"lamp.matrix-{number}.emitter": "its COMET window on the panel behind the playfield" for number in range(27, 33)},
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


def object_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""The points a photograph's parts and controls are compared with: table objects, matched picture features and drawing measurements."""
	points = {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seeds["register"]["objects"].items()}
	points.update({name: tuple(point) for name, point in seeds["cameras"]["matched"].items()})
	points.update({f"drawing {name}": drawing.measured(seeds["callouts"], name) for name in seeds["callouts"]["measurements"]})
	return points


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def order(identifier: str) -> tuple[str, int]:
	device, role = split(identifier)
	tail = identifier.rsplit(".", 1)[1]
	return device, int(tail) if tail.isdigit() else 1


def lens_reach(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""How far from the end of its callout each part compared with a drawing lands with any lens that fits its photographs' controls
	as well, and with every read a pixel off."""
	names = [name for name, part in seed["parts"].items() if part.get("object", "").startswith("drawing ")]
	photos = {key: {**photo, "second_reads": photo["reads"]} for key, photo in seed["photos"].items()}
	found = photo_camera_stability.measure({**seed, "photos": photos}, objects, names, lens_range="controls")
	return {name: item["worst"] for name, item in found.items()}


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the three checks; ``table`` holds the table coordinates by placement ID."""
	objects = object_points(seeds)
	measured = register.evaluate(seeds["register"], objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	for name, reach in lens_reach(seeds["cameras"], objects).items():
		located["parts"][name]["other_lenses"] = reach
	located["lenses"] = photo_camera_stability.lens_ranges(seeds["cameras"], objects)
	rows: dict[str, dict[str, Any]] = {}

	def take_table(row: dict[str, Any], name: str, item: str, offset: float) -> None:
		if offset > TABLE_AGREEMENT:
			raise ValueError(f"{name}: the table object does not confirm the measurement")
		row.update(x=round(objects[item][0], 6), y=round(objects[item][1], 6), object=item, object_offset=offset)

	for name, item in measured["positions"].items():
		rows[name] = {"x": item["x"], "y": item["y"], "measurement": item}
		near = [check for check in item["checks"] if "object" in check]
		if len(near) > 1:
			raise ValueError(f"{name}: more than one table object")
		if near:
			take_table(rows[name], name, near[0]["object"], near[0]["offset"])
	for part, item in seeds["cameras"]["parts"].items():
		name, seen = item["placement"], located["parts"][part]
		if name in rows:
			raise ValueError(f"{name} is placed twice")
		rows[name] = {"x": seen["x"], "y": seen["y"], "cameras": seen}
		if "object" in seen and not seen["object"].startswith("drawing "):
			take_table(rows[name], name, seen["object"], seen["offset"])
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
	for row in rows.values():
		seen = row.get("measurement", {})
		settled = seen.get("enclosed") or "extrapolation" in seen or "cameras" in row or row.get("callout", {}).get("agrees")
		if row.get("cameras", {}).get("other_lenses", 0) > seeds["cameras"]["limit"]:
			# The photographs alone do not hold it; the drawing's own check has to.
			settled = row.get("callout", {}).get("agrees")
		row["status"] = "validated" if settled else "observed"
	return rows, {"register": measured, "callouts": decided, "cameras": located}


def references(row: dict[str, Any]) -> list[str]:
	refs = [TABLE, TABLE_EXTRACTION] if {"object", "from_table", "measurement"} & set(row) else []
	if {"measurement", "cameras", "follows"} & set(row):
		refs.append(PHOTOS)
	if row.get("callout", {}).get("agrees") or row.get("cameras", {}).get("object", "").startswith("drawing "):
		refs.append(MANUAL)
	return list(dict.fromkeys(refs))


def _title(seeds: dict[str, dict[str, Any]], page: str) -> str:
	return seeds["callouts"]["pages"][page]["locator"].split(": ")[1]


def sentence(name: str, row: dict[str, Any], seeds: dict[str, dict[str, Any]]) -> str:
	"""How one placement was settled, for its device note."""
	parts = []
	what = MEASURED_PART.get(name, "its insert" if name.startswith("lamp.") else "its socket hole" if name.endswith(("emitter", ".1", ".2")) else "its slot")
	if "from_table" in row:
		parts.append("the table's own object")
	elif "follows" in row:
		parts.append("at the outhole switch, where the coil meets the ball")
	elif "measurement" in row:
		item = row["measurement"]
		seen = [check for check in item["checks"] if "page" in check]
		first = f"{what}, measured on the {item['page'] if item['page'] == 'picture' else 'photograph of the ' + item['page']}"
		parts.append(f"{first} and seen within {max(check['offset'] for check in seen)} on {len(seen)} {'' if item['page'] == 'picture' else 'other '}photograph{'s' if len(seen) > 1 else ''} ({'; '.join(check['page'] for check in seen)})")
		if "extrapolation" in item:
			parts.append(extrapolation(item))
	else:
		seen = row["cameras"]
		parts.append(f"{what}, located on {seen['photos']} photographs taken at an angle")
		if seen.get("object", "").startswith("drawing "):
			parts.append(f"the end of its callout lies {seen['offset']} away")
			if seen["other_lenses"] > seeds["cameras"]["limit"]:
				parts.append(
					f"with other lenses that fit their controls as well, the photographs put it up to {seen['other_lenses']} from there, more than their limit of "
					f"{seeds['cameras']['limit']}, so the callout, which has a limit of {seeds['callouts']['limit']} under both fits of the drawing, holds the position"
				)
	if "object" in row:
		parts.append(f"the table's {row['object']} lies {row['object_offset']} from it and gives the coordinate")
	if "callout" in row and "object" not in row.get("cameras", {}) or "callout" in row and "object" in row:
		callout = row["callout"]
		parts.append(f"callout {callout['label']} of the {_title(seeds, callout['page'])} drawing ends {max(callout['control_offset'], callout['callout_offset'])} away")
	return "; ".join(parts)


def extrapolation(item: dict[str, Any]) -> str:
	"""The four values that must be stated for a position outside its controls."""
	seen = item["extrapolation"]
	parts = [
		f"{page['beyond_hull']} outside the controls on the {name} (controls held out as far as {page['hold_out_distance']} from the rest "
		f"come out within {page['worst_held_out_error']})"
		for name, page in sorted(seen["pages"].items()) if page["beyond_hull"] > 0
	]
	return f"{' and '.join(parts)}, where the photographs of two boards differ by {seen['disagreement']}"


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the G.I. string were settled."""
	seen = max(check["offset"] for name in names for check in rows[name]["measurement"]["checks"] if check.get("page") in ("old board", "new board"))
	matched = [rows[name]["object_offset"] for name in names if "object" in rows[name]]
	measured = [name.rsplit(".", 1)[1] for name in names if "object" not in rows[name]]
	return (
		f"{len(names)} sockets, each measured on the picture of the playfield or on the original board's underside and seen within {seen} on "
		f"the photographed boards; {len(matched)} keep the coordinate of the table's light, which lies within {max(matched)}, and placements "
		f"{', '.join(measured)}, whose table light stands elsewhere or is missing, are recorded where they were measured"
		+ "".join(f". Placement {name.rsplit('.', 1)[1]} lies {extrapolation(rows[name]['measurement'])}" for name in names if "extrapolation" in rows[name]["measurement"])
	)


def table_points(definition: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {p["id"]: (p["x"], p["y"]) for key in ("inputs", "outputs") for device in definition[key] for p in device.get("spatial", {}).get("placements", [])}


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Give every playfield device its settled placements and return them."""
	seeds = read_seeds(root)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	table = table_points(definition)
	rows, _ = resolve(seeds, table)
	lost = sorted(set(table) - set(rows) - set(REMOVED))
	if lost or set(REMOVED) & set(rows):
		raise RuntimeError(f"placements not settled: {lost}")
	placed: dict[str, list[str]] = {}
	for name in sorted(rows, key=order):
		placed.setdefault(split(name)[0], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		placements = [{"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name])}} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier == GI:
			text = sockets(names, rows)
			device["physical"]["quantity"] = len(names)
		else:
			text = ". ".join(f"{f'Placement {index}: ' if len(names) > 1 else ''}{sentence(name, rows[name], seeds)}" for index, name in enumerate(names, 1))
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
			"positions": results["register"]["positions"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"], "measurements": callouts["measurements"],
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()}, "placements": results["callouts"]["placements"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"],
			"photos": {key: {**value, "locator": views["photos"][key]["locator"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"parts": results["cameras"]["parts"], "lenses": results["cameras"]["lenses"],
		},
		"measured_parts": MEASURED_PART, "follows": FOLLOWS, "retired_placements": REMOVED,
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	geometry = load_json(root / GEOMETRY)["objects"]
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
		for seed in seeds.values():
			for page in (seed.get("pages") or seed["photos"]).values():
				if page["image"].get("root") != "vpx-sources" and sha(review_artifacts / page["image"]["path"]) != page["image"]["sha256"]:
					raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	for name, item in seeds["register"]["objects"].items():
		if name in geometry and any(geometry[name][key] != item[key] for key in ("file", "x", "y")):
			raise RuntimeError(f"table object differs from the geometry seed: {name}")
	if vpx_sources is None:
		return
	picture = seeds["register"]["pages"]["picture"]["image"]
	if sha(vpx_sources / picture["path"]) != picture["sha256"]:
		raise RuntimeError("the table's playfield picture changed")
	for name, item in seeds["register"]["objects"].items():
		if name in geometry:
			continue
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		if (body["center"]["x"], body["center"]["y"]) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")
	for page in seeds["callouts"]["pages"].values():
		for control in page["controls"]:
			if sha(vpx_sources / EXTRACTION / control["object_file"]) != control["object_sha256"]:
				raise RuntimeError(f"table object changed: {control['object_file']}")
			if register.distance(object_points(seeds)[control["object"]], tuple(control["xy"])) > 1e-6:
				raise RuntimeError(f"control does not lie at its table object: {control['object']}")

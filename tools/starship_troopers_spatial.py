"""Measured positions of the Starship Troopers record.

Three pinned seeds carry the evidence. The photo register compares sockets, switches and coils on the manual's bottom view and
location drawings with the holes of a photographed bare board (the retained table's playfield picture) and with photographs of two
machines' undersides. The callout seed fits the numbers of the manual's switch, lamp, coil and flash lamp location drawings and
carries the warrior bug's assembly drawing onto the playfield. The camera seed locates parts above the board from photographs
taken at an angle. ``apply`` settles every playfield placement of the definition; ``summary`` reports how each was settled.

The manual's bottom view and location drawings are one source here, whatever page they stand on: a drawing never confirms a
drawing. A part that was measured on one needs the bare board, a photograph or a table object as its check.
"""

from __future__ import annotations

import copy
import functools
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability as stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "sega.starship-troopers.1997"
GAME = "startrp"
SEEDS = {
	"register": (Path("tools/seeds/sega/starship-troopers-1997-photo-register.json"), "2c610617a1dd10bfcb0b0ab0093bdcbd362ac5eb57e9ec04234d7b4ee9c11746"),
	"callouts": (Path("tools/seeds/sega/starship-troopers-1997-callouts.json"), "2f219e663bd7511f5f5d128b01b4e9e7594aacb058acc511c03c277d475c42d4"),
	"cameras": (Path("tools/seeds/sega/starship-troopers-1997-cameras.json"), "fde2112fea9e3d2943f8f971053f7f3e2a60ad44aaecc35a1c2bd07101c1989a"),
}
TABLE_SEED = Path("tools/seeds/sega/starship-troopers-1997-spatial.json")
RETAINED = "starship-troopers-1997"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"starship-troopers-1997/photographs": "f75e8cbb4a2a0663ec6728725e02566c5a21aabebfb905879540b9b01601bf1c",
	"starship-troopers-1997/placement-reads": "3037d283845b0527c2eac4a9d3f8d6d43d6754abe4d4fca849a4e74c0e4a2db6",
	"starship-troopers-1997-20261225-second-reads": "1eed8a1e81680c51e27f5c9a117178d4490ed1129800326dc9766e6a9775098d",
}
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02

TABLE_EXTRACTION = "vpx-extraction.starship-troopers-vpw-2-0"
MANUAL = "manual.sega.starship-troopers.1997"
PHOTOS = "photographs.starship-troopers.owners"

# What was measured, where it is not simply the device's socket.
MEASURED_PART = {
	"switch.9-under-trough-skill-shot.sensor": "the switch's lever in the plastic under-trough",
	"switch.10-under-trough-bug-hole.sensor": "the switch's lever in the plastic under-trough",
	"switch.12-4-ball-trough-1-left.sensor": "the switch in the trough, at the middle of its printed number",
	"switch.13-4-ball-trough-2.sensor": "the switch in the trough, at the middle of its printed number",
	"switch.14-4-ball-trough-3.sensor": "the switch in the trough, at the middle of its printed number",
	"switch.16-shooter-lane.sensor": "the leaf switch beside the lane",
	"switch.35-warrior-bug-target.sensor": "the target under the bug, with the carriage at the front end of its travel",
	"device.q2-auto-launch.effect": "the coil",
	"device.q29-f5-multiball-flashers-x4.emitter.4": "the pear-shaped bulb behind the upright plastic",
	"lamp.34-warrior-bug.emitter": "the tube-shaped bulb behind the upright plastic",
	"gi.relay.emitter.32": "the light reflector left of the middle of the playfield",
	"gi.relay.emitter.33": "the light reflector above the right ramp",
}
# Parts of one flipper assembly, placed at its pivot.
PIVOTS = {
	"device.q15-left-flipper.effect": "part.left-flipper-pivot",
	"switch.83-left-flipper-end-of-stroke.sensor": "part.left-flipper-pivot",
	"device.q16-right-flipper.effect": "part.right-flipper-pivot",
	"switch.81-right-flipper-end-of-stroke.sensor": "part.right-flipper-pivot",
	"device.q14-mini-flipper.effect": "part.mini-flipper-pivot",
}
# Parts of the brain bug assembly, placed at its middle.
FOLLOWS = {
	"switch.37-brain-bug-up.sensor": "device.q7-brain-bug.effect",
	"switch.38-brain-bug-hit.sensor": "device.q7-brain-bug.effect",
	"switch.39-brain-bug-up.sensor": "device.q7-brain-bug.effect",
}
PAGE_NAMES = {
	"board": "the photographed bare board",
	"bottom": "the manual's bottom view (printed page 91)",
	"dr5": "the switch location drawing (DR. 5)",
	"dr7": "the flash lamp location drawing (DR. 7)",
	"dr7c": "the coil location drawing (DR. 7)",
	"under-front": "the front half of one machine's underside",
	"under-full": "the underside of another machine",
	"dr5-switches": "the switch location drawing (DR. 5)",
	"dr5-lamps": "the lamp location drawing (DR. 5)",
	"dr7-coils": "the coil location drawing (DR. 7)",
	"dr7-flash": "the flash lamp location drawing (DR. 7)",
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


def table_objects(root: Path) -> dict[str, tuple[float, float]]:
	"""The normalized points of the table objects that the table seed records."""
	seed = load_json(root / TABLE_SEED)
	return {entry["object"]: (entry["x"], entry["y"]) for group in ("switch", "solenoid", "lamp", "gi") for entries in seed[group].values() for entry in entries}


def is_drawing(page: dict[str, Any]) -> bool:
	return page["board"] == "factory drawing"


def object_points(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""Everything that a control or a check may name.

	Table objects by their names; ``board <read>``, a read on the bare board; the four corners of the playfield; and
	``drawing <read>``, a point of the bottom view carried onto the playfield by that page's own controls.
	"""
	points = dict(table)
	pages = seeds["register"]["pages"]
	board, bottom = pages["board"], pages["bottom"]
	points.update({f"{end} {side} corner": (float(side == "right"), float(end == "front")) for side in ("left", "right") for end in ("rear", "front")})
	points.update({f"board {name}": (read["pixel"][0] / board["image"]["width"], read["pixel"][1] / board["image"]["height"]) for name, read in board["reads"].items()})
	pairs = [(tuple(control["pixel"]), points[control["object"]] if "object" in control else points[f"board {control['read']}"]) for control in bottom["controls"]]
	transform = register.homography(pairs)
	points.update({f"drawing {name}": register.project(transform, tuple(bottom["reads"][name]["pixel"])) for name in seeds["register"]["drawn_controls"]})
	return points


def is_settled(position: dict[str, Any], pages: dict[str, Any]) -> bool:
	"""Whether a photograph or the bare board encloses the part and confirms it, whatever drawings agree with each other."""
	drawn = is_drawing(pages[position["page"]])
	others = [check for check in position["checks"] if "page" in check and not (drawn and is_drawing(pages[check["page"]]))]
	return position["enclosed"] and any(check["enclosed"] for check in others)


def check_controls(callouts: dict[str, Any], objects: dict[str, tuple[float, float]]) -> None:
	"""Every control of a location drawing stands at the point it names, or at the middle of the points."""
	for key, page in callouts["pages"].items():
		for control in page["controls"]:
			names = control["point"] if isinstance(control["point"], list) else [control["point"]]
			middle = [sum(objects[name][axis] for name in names) / len(names) for axis in (0, 1)]
			if register.distance(tuple(middle), tuple(control["xy"])) > 1e-5:
				raise ValueError(f"{key}: control {control['feature']} does not stand at {control['point']}")


def end_switches(callouts: dict[str, Any], located: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The warrior bug's two end switches, carried from its assembly drawing onto the playfield.

	The drawing's top view is fitted to the two bulbs and the four ends of the two support pins, all located on photographs.
	"""
	page = callouts["assembly"]
	pairs = [(tuple(page["reads"][read]), (located["parts"][part]["x"], located["parts"][part]["y"])) for read, part in page["controls"].items()]
	transform = drawing.fit(pairs)
	residual = max(drawing.distance(drawing.apply(transform, pixel), point) for pixel, point in pairs)
	if residual > page["limit"]:
		raise ValueError(f"the assembly drawing misses a part by {residual:.4f}")
	rows = {}
	for name, read in page["positions"].items():
		x, y = drawing.apply(transform, page["reads"][read])
		rows[name] = {"x": round(x, 3), "y": round(y, 3), "assembly": {"read": read, "residual_max": round(residual, 4)}}
	return rows


@functools.lru_cache(maxsize=1)
def _spreads(cameras_json: str, objects_json: str) -> dict[str, Any]:
	seed, objects = json.loads(cameras_json), json.loads(objects_json)
	twice = {part: all(read in seed["photos"][view].get("second_reads", {}) for view, read in item["reads"].items()) for part, item in seed["parts"].items()}
	for view in seed["photos"].values():
		view["second_reads"] = {**view["reads"], **view.get("second_reads", {})}
	return {
		"lenses": stability.lens_ranges(seed, objects),
		"parts": {part: {**item, "read_twice": twice[part]} for part, item in stability.measure(seed, objects, seed["parts"], lens_range="controls").items()},
	}


def spreads(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""How far every part on the angled photographs can lie from its recorded place over the lenses that their controls allow.

	The recorded place of a part that the table models is the table's. A part that two readers read is moved by their largest
	difference, any other part by one pixel.
	"""
	return copy.deepcopy(_spreads(json.dumps(seeds["cameras"]), json.dumps(objects)))


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]], placed: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the three checks.

	``table`` holds the table objects and ``placed`` the coordinates that the curator took from the table, by placement ID.
	"""
	objects = object_points(seeds, table)
	measured = register.evaluate(seeds["register"], objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	moves = spreads(seeds, objects)
	check_controls(seeds["callouts"], objects)
	pages = seeds["register"]["pages"]
	rows: dict[str, dict[str, Any]] = {}
	parts: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row = {"x": item["x"], "y": item["y"], "measurement": item, "settled": is_settled(item, pages)}
		near = [check for check in item["checks"] if "object" in check]
		if near and near[0]["offset"] <= TABLE_AGREEMENT:
			x, y = objects[near[0]["object"]]
			row.update(x=round(x, 6), y=round(y, 6), object=near[0]["object"], object_offset=near[0]["offset"])
		(parts if name.startswith("part.") else rows)[name] = row
	for name, part in PIVOTS.items():
		rows[name] = {**parts[part], "pivot": part}
	rows.update(end_switches(seeds["callouts"], located))
	for part, item in seeds["cameras"]["parts"].items():
		name = item.get("placement")
		if name is None:
			continue
		seen = located["parts"][part]
		if "object" in seen:
			rows[name] = {"x": placed[name][0], "y": placed[name][1], "from_table": True}
		else:
			rows[name] = {"x": seen["x"], "y": seen["y"]}
		# A part seen on one photograph has a borrowed height, so it needs its printed number as well.
		rows[name].update(cameras=seen, settled="level_with" not in seen)
	for name in placed:
		if name not in rows and name not in FOLLOWS:
			rows[name] = {"x": placed[name][0], "y": placed[name][1], "from_table": True}
	for name, other in FOLLOWS.items():
		rows[name] = {"x": rows[other]["x"], "y": rows[other]["y"], "follows": other}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	drawn = {name for name, item in measured["positions"].items() if is_drawing(pages[item["page"]])}
	if drawn & set(seeds["callouts"]["checks"]):
		raise ValueError(f"measured on a drawing and checked against one: {sorted(drawn & set(seeds['callouts']['checks']))}")
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees") if key in item}
	cameras.check_placements(seeds["cameras"], located, places)
	cameras.refuse_swaps([(name, (item["x"], item["y"])) for name, item in measured["positions"].items() if name in places], places)
	for row in rows.values():
		row["status"] = "validated" if row.get("settled") or row.get("callout", {}).get("agrees") else "observed"
	for name, other in FOLLOWS.items():
		rows[name]["status"] = rows[other]["status"]
	return rows, {"register": measured, "callouts": decided, "cameras": located, "spreads": moves}


def references(row: dict[str, Any], pages: dict[str, Any], origin: list[str]) -> list[str]:
	"""The sources of one placement; ``origin`` holds those of the table coordinate, if it had one."""
	refs = list(origin) if {"object", "from_table", "follows"} & set(row) else []
	if "measurement" in row:
		for page in (row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"] if "page" in check)):
			refs.append(MANUAL if is_drawing(pages[page]) else TABLE_EXTRACTION if page == "board" else PHOTOS)
	if "assembly" in row or "follows" in row or row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	if "cameras" in row or "assembly" in row:
		refs.append(PHOTOS)
	return list(dict.fromkeys(refs))


def sentence(name: str, row: dict[str, Any], placed: dict[str, tuple[float, float]]) -> str:
	"""How one placement was settled, for its device note."""
	what = MEASURED_PART.get(name, "the socket" if name.startswith(("device.", "gi.")) else "the part")
	parts = []
	if "follows" in row:
		return (
			"the middle of the Brain Bug Assembly, which carries this switch; the coil's number on DR. 7 confirms that place, and the three switch "
			"numbers on DR. 5 stand on the assembly around it, up to 0.1 from its middle, so where on the assembly each switch sits is not recorded"
		)
	if "pivot" in row:
		parts.append(f"the flipper's pivot at the table's {row['object']}, {row['object_offset']} from the pivot hole of the photographed bare board")
	elif "assembly" in row:
		parts.append(
			"carried onto the playfield from the top view of the Warrior Bug Assembly (printed page 78), which was fitted to the assembly's two bulbs and "
			f"the ends of its two support pins as located on photographs (largest miss {row['assembly']['residual_max']})"
		)
	elif "measurement" in row:
		item = row["measurement"]
		checks = [f"{check['offset']} on {PAGE_NAMES[check['page']]}" for check in item["checks"] if "page" in check]
		parts.append(f"{what}, measured on {PAGE_NAMES[item['page']]} and found again within " + " and ".join(checks))
		if "object" in row:
			parts.append(f"the table's {row['object']} lies {row['object_offset']} from it and gives the coordinate")
		elif not any(check.get("enclosed") and check["page"].startswith("under") for check in item["checks"]) and any("object" in check for check in item["checks"]):
			parts.append("the photograph's controls end short of it, so the table's object is its second check")
	elif "from_table" in row:
		parts.append("the table's own object")
	if "cameras" in row:
		seen = row["cameras"]
		if "from_table" in row:
			parts.append(f"photographs taken at an angle show it {seen['offset']} away")
		elif "level_with" in seen:
			parts.append(f"{what}, located on one photograph taken at an angle at the height of the plastic's upper edge, which two photographs give")
		else:
			parts.append(f"{what}, located on {seen['photos']} photographs taken at an angle, {seen['height']} units above the playfield")
	if row.get("callout", {}).get("agrees"):
		callout = row["callout"]
		offset = max(callout["control_offset"], callout["callout_offset"])
		if name.startswith("lamp.") and "-7-segment-" in name:
			parts.append(f"the middle of its display on {PAGE_NAMES[callout['page']]} stands {offset} away")
		else:
			parts.append(f"its number {callout['label']} on {PAGE_NAMES[callout['page']]} stands {offset} away")
	if name in placed and not {"from_table", "object"} & set(row):
		parts.append(f"the table's object for it stands {drawing.distance(placed[name], (row['x'], row['y'])):.3f} away")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the G.I. were settled."""
	on_board = [name for name in names if rows[name].get("measurement", {}).get("page") == "board"]
	drawn = [name for name in names if "measurement" in rows[name] and name not in on_board]
	raised = [name for name in names if "cameras" in rows[name]]
	number = lambda items: ", ".join(name.rsplit(".", 1)[1] for name in items)
	offsets = [check["offset"] for name in on_board for check in rows[name]["measurement"]["checks"] if "page" in check]
	return (
		f"placements 1-{len(on_board)} are the table's lights, each within {max(rows[name]['object_offset'] for name in on_board)} of a socket hole of the photographed bare "
		f"board and within {max(offsets)} of the same socket on the manual's bottom view or an underside; {number(drawn)} are sockets the table lacks, measured on the "
		f"bottom view and found again on the bare board or an underside; {number(raised)} are the two light reflectors above the playfield, each located on two "
		"photographs taken at an angle"
	)


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def _order(identifier: str) -> int:
	tail = identifier.rsplit(".", 1)[1]
	return int(tail) if tail.isdigit() else 0


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Settle every playfield placement of ``definition``, add the ones the table lacks and return them."""
	seeds = read_seeds(root)
	pages = seeds["register"]["pages"]
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	placed = drawing.placements_of(definition)
	origins = {item["id"]: item["provenance"]["source_refs"] for device in devices.values() for item in (device.get("spatial") or {}).get("placements", [])}
	rows, _ = resolve(seeds, table_objects(root), placed)
	groups: dict[str, list[str]] = {}
	for name in rows:
		groups.setdefault(split(name)[0], []).append(name)
	for identifier, names in groups.items():
		device = devices[identifier]
		names.sort(key=_order)
		if len(names) > 1 and [_order(name) for name in names] != list(range(1, len(names) + 1)):
			raise RuntimeError(f"{identifier}: its placements are not numbered from 1 on")
		placements = [{
			"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], pages, origins.get(name, []))},
		} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier == "gi.relay":
			text = sockets(names, rows)
		elif len(names) == 1:
			text = sentence(names[0], rows[names[0]], placed)
		else:
			text = "; ".join(f"({_order(name)}) {sentence(name, rows[name], placed)}" for name in names)
		device["physical"]["notes"] = device["physical"]["notes"].rstrip() + " Position (see the spatial report): " + text + "."
	return rows


def summary(root: Path, placed: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements; ``placed`` as in ``resolve``."""
	seeds = read_seeds(root)
	rows, results = resolve(seeds, table_objects(root), placed)
	photos, callouts, views = seeds["register"], seeds["callouts"], seeds["cameras"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	moved = {name: round(drawing.distance(placed[name], (row["x"], row["y"])), 4) for name, row in rows.items() if name in placed}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "board": page["board"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"],
			"assembly": {key: callouts["assembly"][key] for key in ("locator", "limit", "controls", "positions")},
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()},
			"placements": results["callouts"]["placements"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"], "missed_parts": views["missed_parts"],
			"photos": {key: {**value, "locator": views["photos"][key]["locator"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"parts": results["cameras"]["parts"], "spreads": results["spreads"],
		},
		"moved_from_the_table": {name: offset for name, offset in sorted(moved.items()) if offset > TABLE_AGREEMENT},
		"measured_parts": MEASURED_PART,
		"retained_folders": dict(FOLDERS),
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts}
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	pages = [*seeds["register"]["pages"].values(), *seeds["callouts"]["pages"].values(), seeds["callouts"]["assembly"], *seeds["cameras"]["photos"].values()]
	for page in pages:
		folder = roots[page["image"]["root"]]
		if folder is not None and sha(folder / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")

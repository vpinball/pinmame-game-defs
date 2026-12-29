"""Measured positions of the F-14 Tomcat record.

Three pinned seeds carry the evidence. The photo register compares insert openings, lamp sockets and bracket holes on the
table's flat picture of the playfield, on photographs of the undersides of three boards and on a scan of a bare board. The
callout seed fits the numbered callouts of the manual's three location drawings. The camera seed locates the parts above
the board from photographs taken at an angle; what stands outside the printed artwork, the six domes on the rear panel and one coil in
the lower left corner, is located on two machines, each by itself. Such a part is settled only if the two machines still agree when
the lenses are changed and every read is moved by as much as a second reader differs from the first.

``apply`` settles the table placements of the authored seed, moves those that the measurement contradicts, retires table
lights without a socket and adds the placements the table has no usable object for; ``summary`` reports how each was settled.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.f-14-tomcat.1987"
GAME = "f14_l1"
SEEDS = {
	"register": (Path("tools/seeds/williams/f-14-tomcat-1987-photo-register.json"), "5b4413a7ef4a6cebddd44923a69e7897d27414f026c835847bc3539f37bac895"),
	"callouts": (Path("tools/seeds/williams/f-14-tomcat-1987-callouts.json"), "dd02b016e32049cc0650c452351b851fc3328eff8b96154ca995ebb5294849c5"),
	"cameras": (Path("tools/seeds/williams/f-14-tomcat-1987-cameras.json"), "633766f128fe60f1a428c5ee32a6ad371f3ea5aceb3ee779dd3a00659315fa81"),
}
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "1ab628202fc93359e8f778895e1c5e660c6d10eb532405c81f6d01371fc13033",
	"placement-reads": "242cf2df06b4adab0054a36578dd76111d6f4ead78605f11714bcfa7f5ef6f8e",
	"second-reads": "cad4cf1de0b036a480f1b09c5dd94f191e90f2faadc7576ee86ac98d13d7967e",
}
EXTRACTION = Path("williams/f-14-tomcat-1987/vpw-2025/extracted")
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02
# The places that two machines give for a part outside the controls have to agree this well, and so do held-out controls.
MACHINES_LIMIT = 0.02

TABLE = "vpx-table.f14.vpw2025"
GEOMETRY = "vpx-geometry.f14.vpw2025"
MANUAL = "manual.f14.factory"
PHOTOS = "photographs.f14.owners"

GI = "device.general-illumination-relay"
RADAR = "device.flasher-8c-radar-flasher"
# Table lights with neither a socket nor an opening for one on any photographed board. Their placement IDs are retired.
REMOVED = {f"{GI}.pbulb005": "pBulb005", f"{GI}.pbulb007": "pBulb007", f"{GI}.pbulb024": "pBulb024"}
# What was measured where the device itself is not the measured part.
MEASURED_PART = {
	"switch.playfield-tilt.sensor": "the middle between the two screw holes of its bracket, beside the printed words TILT SWITCH",
	f"{GI}.bumperbulb1": "the opening of the jet bumper, whose cap this bulb lights",
	f"{GI}.emitter.29": "the screw hole of its bracket at the rim of the radar window",
	f"{RADAR}.emitter.1": "the screw hole of its bracket at the rim of the radar window",
	f"{RADAR}.emitter.2": "the screw hole of its bracket at the rim of the radar window",
	f"{RADAR}.emitter.3": "the screw hole of its bracket at the rim of the radar window",
	f"{RADAR}.emitter.4": "the opening above the two centre targets",
	"device.flasher-2c-left-lane.pfiliment02c": "its opening in the lane",
	"device.flasher-3c-right-lane.pfiliment03c": "its opening in the lane",
	"device.rescue-kickback-left-outlane.laserkick": "the body of its coil, which lies on top of the board",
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


def table_points(definition: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {p["id"]: (p["x"], p["y"]) for key in ("inputs", "outputs") for device in definition[key] for p in device.get("spatial", {}).get("placements", [])}


def owner(name: str, devices: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""The device of a placement ID."""
	found = [identifier for identifier in devices if name.startswith(f"{identifier}.")]
	if not found:
		raise ValueError(f"no device for the placement {name}")
	return devices[max(found, key=len)]


def held_out(camera: dict[str, Any], point: tuple[float, float], bounds: tuple[float, float], focal: float | None) -> dict[str, float]:
	"""How well a photograph predicts controls at least twice as far outside the rest as ``point`` lies outside them all."""
	controls, size = camera["controls"], camera["size"]
	corners = register.hull([xy for _, xy in controls])
	beyond, edge = register.beyond(point, corners), register._nearest(point, corners)
	ordered = sorted(controls, key=lambda item: (item[1][0] - edge[0]) * (point[0] - edge[0]) + (item[1][1] - edge[1]) * (point[1] - edge[1]), reverse=True)
	for count in range(2, len(ordered) - cameras.MIN_CONTROLS + 1):
		held, kept = ordered[:count], ordered[count:]
		inner = register.hull([xy for _, xy in kept])
		reach = max(register.beyond(xy, inner) for _, xy in held)
		if reach < 2 * beyond:
			continue
		fitted = cameras.solve_camera(camera["start"], size, [(pixel, [xy[0] * bounds[0], xy[1] * bounds[1], 0.0]) for pixel, xy in kept], focal)
		worst = max(math.dist(cameras.locate_level(fitted, size, pixel, 0.0, bounds)[:2], xy) for pixel, xy in held)
		return {"beyond_hull": round(beyond, 4), "held_out": count, "kept": len(kept), "hold_out_distance": round(reach, 4), "worst_held_out_error": round(worst, 4)}
	raise ValueError(f"no controls can be held out far enough for {point}")


def two_machines(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every part outside the printed artwork, where no control can enclose it, as each of two machines shows it by itself.

	A place counts only if the two machines, each located by its own cameras and its own reads, agree within
	``MACHINES_LIMIT``, and if on every photograph used the controls held out over at least twice the part's distance from
	the rest come out within the same limit.
	"""
	bounds = tuple(seed["bounds"])
	views: dict[str, dict[str, Any]] = {}
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), tuple(seed["matched"][name])) for read, name in photo["controls"].items()]
		views[key] = {"size": size, "start": photo["start"], "controls": controls}
	result = {}
	for name, part in seed["two_machines"].items():
		read = part["read"]
		machines: dict[str, Any] = {}
		for key, photo in seed["photos"].items():
			if read in photo["reads"]:
				machines.setdefault(photo["machine"], []).append(key)
		if len(machines) != 2 or any(len(keys) < 2 for keys in machines.values()):
			raise ValueError(f"{name}: it needs two photographs of each of two machines")
		seen, pages = {}, {}
		for machine, keys in sorted(machines.items()):
			for key in keys:
				if "camera" not in views[key]:
					view = views[key]
					view["camera"] = cameras.solve_camera(view["start"], view["size"], [(pixel, [xy[0] * bounds[0], xy[1] * bounds[1], 0.0]) for pixel, xy in view["controls"]], seed["photos"][key].get("focal"))
			point, spread = cameras.locate([(views[key]["camera"], views[key]["size"], tuple(seed["photos"][key]["reads"][read])) for key in keys], bounds)
			if spread > seed["pixel_limit"]:
				raise ValueError(f"{name}: the reads of the {machine} disagree by {spread:.1f} pixels")
			seen[machine] = {"x": round(point[0], 4), "y": round(point[1], 4), "height": round(point[2]), "photos": keys, "largest_pixels": round(spread, 1)}
			for key in keys:
				pages[key] = held_out(views[key], (point[0], point[1]), bounds, seed["photos"][key].get("focal"))
				if pages[key]["worst_held_out_error"] > MACHINES_LIMIT:
					raise ValueError(f"{name}: held-out controls of {key} come out {pages[key]['worst_held_out_error']} off")
		first, second = seen.values()
		disagreement = round(math.dist((first["x"], first["y"]), (second["x"], second["y"])), 4)
		if disagreement > MACHINES_LIMIT:
			raise ValueError(f"{name}: the two machines differ by {disagreement}")
		middle = [(first[axis] + second[axis]) / 2 for axis in ("x", "y")]
		if part["panel"] and abs(middle[1]) > cameras.PANEL_DEPTH:
			raise ValueError(f"{name}: it does not stand at the rear edge")
		result[name] = {"x": round(middle[0], 3), "y": 0.0 if part["panel"] else round(middle[1], 3), "located_y": round(middle[1], 4), "panel": part["panel"], "machines": seen, "disagreement": disagreement, "pages": pages}
	order = sorted((name for name in result if result[name]["panel"]), key=lambda item: result[item]["x"])
	if order != list(seed["rear_dome_order"]):
		raise ValueError(f"the rear domes do not stand in the order that the drawing prints: {order}")
	return result


def read_errors(seed: dict[str, Any], read: str) -> dict[str, float | None]:
	"""The distance in pixels between the two readers on every photograph; None where the second one called the part hidden or unsure."""
	second = seed["second_reads"]["photos"]
	return {
		key: round(math.dist(photo["reads"][read], second[key][read]), 1) if read in second.get(key, {}) else None
		for key, photo in seed["photos"].items() if read in photo["reads"]
	}


def stability_seed(seed: dict[str, Any]) -> dict[str, Any]:
	"""The parts outside the printed artwork in the form of ``photo_camera_stability``: one part for each machine, from the photographs that both readers read.

	A part that the second reader did not make out on two photographs of each machine is left out.
	"""
	second = seed["second_reads"]["photos"]
	parts: dict[str, Any] = {}
	for name, part in seed["two_machines"].items():
		machines: dict[str, dict[str, str]] = {}
		for key, error in read_errors(seed, part["read"]).items():
			if error is not None:
				machines.setdefault(seed["photos"][key]["machine"], {})[key] = part["read"]
		if len(machines) != 2 or any(len(reads) < 2 for reads in machines.values()):
			continue
		first, other = sorted(machines)
		panel = {"panel": True} if part["panel"] else {}
		parts[name] = {"reads": machines[first], **panel}
		parts[f"{name}, {other}"] = {"reads": machines[other], "agrees_with": name, **panel}
	used = {key for part in parts.values() for key in part["reads"]}
	return {
		**{key: seed[key] for key in ("bounds", "format", "machine_id", "pixel_limit", "version")}, "limit": MACHINES_LIMIT, "frame_points": seed["matched"], "parts": parts,
		"photos": {key: {**photo, "second_reads": second[key]} for key, photo in seed["photos"].items() if key in used},
	}


def stability(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""How far the places of the two machines come apart when the lenses and the reads are changed.

	Every lens that the controls of a photograph allow is tried. ``mixed`` takes the first or the second reader's own read
	on each photograph, in every mixture; ``worst`` moves every read by the largest distance between the two readers at
	once, in the worst directions. A part on the panel is compared along the panel only. ``mixed`` decides: a part is
	``stable`` if both machines' places and the distance between them stay within ``MACHINES_LIMIT``. A part that was not
	read twice on both machines has neither number and is not stable.
	"""
	work = stability_seed(seed)
	found = photo_camera_stability.measure(work, {name: tuple(point) for name, point in work["frame_points"].items()}, work["parts"], lens_range="controls") if work["parts"] else {}
	result = {}
	for name, part in seed["two_machines"].items():
		errors, along = read_errors(seed, part["read"]), "_along" if part["panel"] else ""
		moved = [item for key, item in found.items() if key.split(", ")[0] == name]
		result[name] = {"axes": "x" if part["panel"] else "x and y", "reader_distances": errors, "read_error": None, "worst": None, "mixed": None, "stable": False}
		if moved:
			result[name].update(
				read_error=max(item["read_error_pixels"] for item in moved),
				worst=max(item[key + along] for item in moved for key in ("worst", "apart_worst") if key + along in item),
				mixed=max(item[key + along] for item in moved for key in ("mixed", "apart_mixed") if key + along in item),
			)
			result[name]["stable"] = result[name]["mixed"] <= MACHINES_LIMIT
	return result


def lenses(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The focal lengths that the controls of each photograph used for ``stability`` allow."""
	work = stability_seed(seed)
	return photo_camera_stability.lens_ranges(work, {name: tuple(point) for name, point in work["frame_points"].items()})


_RESOLVED: dict[str, tuple[dict[str, dict[str, Any]], dict[str, Any]]] = {}


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the checks; ``table`` holds the table coordinates by placement ID."""
	key = hashlib.sha256(json.dumps([seeds, sorted(table.items())], sort_keys=True).encode()).hexdigest()
	if key not in _RESOLVED:
		_RESOLVED[key] = _resolve(seeds, table)
	return copy.deepcopy(_RESOLVED[key])


def _resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	views = seeds["cameras"]
	measured = register.evaluate(seeds["register"], {})
	points = {name: tuple(point) for name, point in views["matched"].items()}
	points.update({part["object"]: table[part["placement"]] for part in views["parts"].values() if "object" in part})
	located, apart = cameras.evaluate(views, points), two_machines(views)
	for name, item in stability(views).items():
		apart[name]["stability"] = item
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		rows[name] = {"x": item["x"], "y": item["y"], "measurement": item}
	corners = {key: register.hull([tuple(views["matched"][name]) for name in photo["controls"].values()]) for key, photo in views["photos"].items()}
	for part, item in views["parts"].items():
		seen = located["parts"][part]
		seen["beyond_hull"] = {key: round(register.beyond((seen["x"], seen["y"]), corners[key]), 4) for key in sorted(cameras._photos_of(item))}
		rows[item["placement"]] = {"x": located["parts"][part]["x"], "y": located["parts"][part]["y"], "cameras": located["parts"][part]}
	for name, item in apart.items():
		rows[name] = {"x": item["x"], "y": item["y"], "apart": item}
	if len(rows) != len(measured["positions"]) + len(views["parts"]) + len(apart):
		raise ValueError("a placement is measured twice")
	for name, row in rows.items():
		if name in table:
			row["table_offset"] = round(math.dist((row["x"], row["y"]), table[name]), 4)
			if row["table_offset"] <= TABLE_AGREEMENT:
				row.update(x=table[name][0], y=table[name][1], table_kept=True)
	for name, point in table.items():
		if name not in rows and name not in REMOVED:
			rows[name] = {"x": point[0], "y": point[1], "from_table": True}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places, seeds["callouts"]["limit"])
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {field: item.get(field) for field in ("page", "label", "control_offset", "callout_offset", "agrees")}
	for row in rows.values():
		seen = row.get("measurement", {})
		if "apart" in row:
			# The drawing's limit checks a table object; it does not settle a place measured away from the table's.
			settled = row["apart"]["stability"]["stable"]
		else:
			settled = seen.get("enclosed") or "extrapolation" in seen or row.get("callout", {}).get("agrees")
		row["status"] = "validated" if settled else "observed"
	return rows, {"register": measured, "callouts": decided, "cameras": located, "apart": apart}


def references(row: dict[str, Any]) -> list[str]:
	refs = [TABLE, GEOMETRY] if {"from_table", "table_kept", "measurement"} & set(row) else []
	if {"measurement", "cameras", "apart"} & set(row):
		refs.append(PHOTOS)
	if row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	return refs


def extrapolation(item: dict[str, Any]) -> str:
	"""The values that must be stated for a position outside its controls."""
	seen = item["extrapolation"]
	parts = [
		f"{page['beyond_hull']} outside the controls on the {name} (controls held out as far as {page['hold_out_distance']} from the rest "
		f"come out within {page['worst_held_out_error']})"
		for name, page in sorted(seen["pages"].items()) if page["beyond_hull"] > 0
	]
	return f"{' and '.join(parts)}, where the photographs of two boards differ by {seen['disagreement']}"


def apart_sentence(what: str, item: dict[str, Any]) -> str:
	worst = max(page["worst_held_out_error"] for page in item["pages"].values())
	far = max(page["beyond_hull"] for page in item["pages"].values())
	machines = "; ".join(f"the {name} gives ({seen['x']}, {seen['y']}) from {len(seen['photos'])} photographs" for name, seen in item["machines"].items())
	stable = item["stability"]
	if stable["read_error"] is None:
		doubt = "a second reader could not make it out on one of the machines, so nothing says how far its reads can be off, and the position stays observed"
	else:
		reached = (
			f"over every lens that the photographs' controls allow, the machines differ by up to {stable['mixed']} {'along the panel ' if item['panel'] else ''}in every mixture of two readers' reads, and by up to {stable['worst']} "
			f"with every read moved by the {stable['read_error']} pixels that the readers differ by in the worst directions"
		)
		doubt = reached if stable["stable"] else f"{reached}, more than {MACHINES_LIMIT}, so the position stays observed"
	return (
		f"{what}, located on two machines, each by its own photographs: {machines}; they differ by {item['disagreement']} and the middle is recorded"
		f"{', at the rear edge' if item['panel'] else ''}. It stands up to {far} outside the controls; on every photograph controls held out over at least twice "
		f"that photograph's distance come out within {worst}; {doubt}"
	)


def sentence(name: str, row: dict[str, Any], seeds: dict[str, dict[str, Any]]) -> str:
	"""How one placement was settled, for its device note."""
	parts = []
	what = MEASURED_PART.get(name, "its insert" if name.startswith("lamp.") else "its dome" if "cameras" in row else "its socket hole")
	if "from_table" in row:
		parts.append("the table's own object")
	elif "measurement" in row:
		item = row["measurement"]
		first = f"{what}, measured on the {'picture of the playfield' if item['page'] == 'picture' else item['page']}"
		parts.append(f"{first} and seen within {max(check['offset'] for check in item['checks'])} on {', '.join('the ' + check['page'] for check in item['checks'])}")
		if "extrapolation" in item:
			parts.append(extrapolation(item))
	elif "apart" in row:
		parts.append(apart_sentence("the dome on the panel behind the playfield" if row["apart"]["panel"] else what, row["apart"]))
	else:
		parts.append(f"{what}, located on {row['cameras']['photos']} photographs of one machine taken at an angle")
		outside = {key: value for key, value in row["cameras"]["beyond_hull"].items() if value > 0}
		if outside:
			inside = [key for key in row["cameras"]["beyond_hull"] if key not in outside]
			parts.append(f"it stands outside the printed artwork's controls on {', '.join(f'{key} ({value})' for key, value in outside.items())} and {'inside them only on ' + ', '.join(inside) if inside else 'inside them on none'}, so its status rests on the drawing's callout and the photographs only agree with it")
	if "table_offset" in row:
		parts.append(f"the table's object lies {row['table_offset']} from it and {'gives the coordinate' if row.get('table_kept') else 'is not used'}")
	if "callout" in row:
		callout = row["callout"]
		if callout["control_offset"] is None:
			parts.append(f"the drawing has no separate callout {callout['label']} for it")
		else:
			title = seeds["callouts"]["pages"][callout["page"]]["locator"].split(": ")[1]
			parts.append(f"callout {callout['label']} of the manual's drawing \"{title}\" ends {max(callout['control_offset'], callout['callout_offset'])} away")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the general illumination were settled."""
	seen = max(check["offset"] for name in names for check in rows[name]["measurement"]["checks"])
	kept = [rows[name]["table_offset"] for name in names if rows[name].get("table_kept")]
	new = [name.rsplit(".", 1)[1] for name in names if not rows[name].get("table_kept")]
	return (
		f"{len(names)} bulbs on the playfield, each measured on the picture of the playfield or on a bare underside and seen within {seen} on the photographs of other boards; "
		f"{len(kept)} keep the coordinate of the table's bulb, which lies within {max(kept)}, and emitters {', '.join(new)} have no table bulb. "
		f"The table's {', '.join(REMOVED.values())} have no socket on any photographed board and are not placed"
		+ "".join(f". Placement {name.removeprefix(GI + '.')} is {MEASURED_PART[name]}" for name in names if name in MEASURED_PART)
		+ "".join(f". Placement {name.removeprefix(GI + '.')} lies {extrapolation(rows[name]['measurement'])}" for name in names if "extrapolation" in rows[name]["measurement"])
	)


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Give every playfield device its settled placements and return them."""
	seeds = read_seeds(root)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	inputs = {device["id"] for device in definition["inputs"]}
	table = table_points(definition)
	if not set(REMOVED) <= set(table):
		raise RuntimeError("a retired table light is not in the authored seed")
	rows, _ = resolve(seeds, table)
	placed: dict[str, list[str]] = {}
	for name in [*(name for name in table if name in rows), *(name for name in rows if name not in table)]:
		placed.setdefault(owner(name, devices)["id"], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		role = "sensor" if identifier in inputs else "emitter" if device["kind"] in ("lamp", "flasher", "gi") else "effect"
		placements = [{"id": name, "role": role, "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name])}} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier == GI:
			text = sockets(names, rows)
			device["physical"]["quantity"] = len(names)
		else:
			text = ". ".join(f"{f'Placement {index}: ' if len(names) > 1 else ''}{sentence(name, rows[name], seeds)}" for index, name in enumerate(names, 1))
		notes = device["physical"].get("notes", "")
		device["physical"]["notes"] = f"{notes} Position (see the spatial report): {text}.".strip()
	return rows


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements; ``definition`` is the authored seed."""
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
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"],
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()}, "placements": results["callouts"]["placements"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"],
			"photos": {key: {**value, "machine": views["photos"][key]["machine"], "locator": views["photos"][key]["locator"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"parts": results["cameras"]["parts"],
		},
		"two_machines": {"limit": MACHINES_LIMIT, "drawing": callouts["excluded"]["solenoids 01C-06C, rear row"], "parts": results["apart"], "lenses": lenses(views), "second_reads_by": views["second_reads"]["read_by"]},
		"measured_parts": MEASURED_PART, "retired_placements": REMOVED,
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
		for seed in seeds.values():
			for page in (seed.get("pages") or seed["photos"]).values():
				if page["image"].get("root") != "vpx-sources" and sha(review_artifacts / page["image"]["path"]) != page["image"]["sha256"]:
					raise RuntimeError(f"retained picture changed: {page['image']['path']}")
		reads = load_json(review_artifacts / MACHINE_ID / "second-reads/second-reads.json")["reads"]
		kept = sorted(pixel for page in seeds["cameras"]["second_reads"]["photos"].values() for pixel in page.values())
		if kept != sorted(pixel for value in reads.values() for pixel in (value.values() if isinstance(value, dict) else [value])):
			raise RuntimeError("the second reads differ from the retained ones")
	if vpx_sources is None:
		return
	picture = seeds["register"]["pages"]["picture"]["image"]
	if sha(vpx_sources / picture["path"]) != picture["sha256"]:
		raise RuntimeError("the table's playfield picture changed")
	for page in seeds["callouts"]["pages"].values():
		for control in page["controls"]:
			path = vpx_sources / EXTRACTION / control["object_file"]
			if sha(path) != control["object_sha256"]:
				raise RuntimeError(f"table object changed: {control['object_file']}")
			center = next(iter(load_json(path).values()))["center"]
			if math.dist((center["x"] / 952, center["y"] / 1974), control["xy"]) > 1e-6:
				raise RuntimeError(f"control does not lie at its table object: {control['object']}")

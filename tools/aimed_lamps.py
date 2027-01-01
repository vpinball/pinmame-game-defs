"""Lamps that can be turned on their mounting, compared between machines.

A reflector lamp on a bracket, swivel or gooseneck points where the factory or an owner turned it, so the place measured on one
machine need not be another's. A seed ``<machine>-aimed-lamps.json`` holds photographs of several machines. Each photograph is
solved by itself, from controls whose place on the playfield is known, and gives the places of the lamps and of the parts that
hold them. ``measure`` takes the distances between the machines and stops the build when the seed's list of the lamps that
differ no longer matches its limit. The reads of a second reader are measured the same way, and the larger distance counts.

A place is taken from two or more photographs of one machine where they show the part from different sides. Otherwise it is
taken at the height the seed gives, and the seed says where that height comes from.

A lamp is ``observed`` unless the seed says what it is ``settled`` by: its own ``bulb``, or the mount that holds it and doesn't
move when the lamp is turned (docs/SPATIAL.md, "Lamps that can be turned"). The placement of a lamp settled by its mount is the
mount's. ``_refuse`` stops the build unless two readers have read the part on every photograph, at least two machines show it,
and it stays within the limit for both readers and over every lens that the controls allow (``_play``). Where fewer than two
machines measure its height themselves, it has to do so over the whole ``height_range`` of the seed too. A lamp whose bulb already passes is not moved to its mount.
"""

from __future__ import annotations

import functools
import itertools
import json
import math
from pathlib import Path
from typing import Any

import photo_camera_stability as stability
import photo_cameras as cameras
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]


def _solved(seed: dict[str, Any]) -> tuple[dict[str, Any], dict[str, float]]:
	"""The camera of every photograph and its largest distance from a control, in pixels."""
	solved, largest = {}, {}
	width, length = seed["bounds"]
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [((u, v), [x * width, y * length, -height]) for u, v, x, y, height in photo["controls"]]
		camera = cameras.solve_camera(photo["start"], size, controls)
		off = max(math.dist(cameras.image_of(camera, size, point), pixel) for pixel, point in controls)
		if off > photo["pixel_limit"]:
			raise ValueError(f"{key}: a control lies {off:.1f} px off")
		solved[key], largest[key] = (camera, size), round(off, 1)
	return solved, largest


def _places(seed: dict[str, Any], solved: dict[str, Any], part: dict[str, Any], reads: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The part on every machine."""
	bounds, found, single = tuple(seed["bounds"]), {}, {}
	for machine in seed["machines"]:
		views = [(*solved[key], tuple(pixel)) for key, pixel in reads.items() if seed["photos"][key]["machine"] == machine]
		if len(views) > 1 and machine not in part.get("level", ()):
			(x, y, height), _ = cameras.locate(views, bounds)
			found[machine] = {"x": x, "y": y, "height": height, "photos": len(views)}
		elif views:
			single[machine] = views
	for machine, views in single.items():
		spots = [cameras.locate_level(*view, part["height"], bounds) for view in views]
		found[machine] = {"x": sum(spot[0] for spot in spots) / len(spots), "y": sum(spot[1] for spot in spots) / len(spots), "height": part["height"], "photos": len(spots)}
	return {machine: {"x": round(spot["x"], 3), "y": round(spot["y"], 3), "height": round(spot["height"]), "photos": spot["photos"]} for machine, spot in found.items()}


def _apart(places: dict[str, dict[str, Any]]) -> float:
	spots = [(item["x"], item["y"]) for item in places.values()]
	return round(max(math.dist(a, b) for a in spots for b in spots), 3)


def _lenses(seed: dict[str, Any], keys: set[str]) -> dict[str, list[list[float]]]:
	"""The camera of each photograph with every lens that its controls allow."""
	found = {}
	for key in keys:
		photo = seed["photos"][key]
		names = [f"control {index}" for index in range(len(photo["controls"]))]
		levels = {f"level {control[4]}": control[4] for control in photo["controls"] if control[4]}
		view = {
			"image": photo["image"], "start": photo["start"], "controls": {name: name for name in names},
			"reads": {name: control[:2] for name, control in zip(names, photo["controls"])},
			"levels": {name: f"level {control[4]}" for name, control in zip(names, photo["controls"]) if control[4]},
		}
		found[key] = stability.lenses(view, levels, tuple(seed["bounds"]), {name: tuple(control[2:4]) for name, control in zip(names, photo["controls"])}, "controls")
	return found


def _play(seed: dict[str, Any], part: dict[str, Any], place: list[float]) -> dict[str, Any]:
	"""How far the part can lie from ``place`` over all these lenses.

	``mixed`` takes every mixture of the two readers' reads, and ``apart`` is the largest distance between two machines then.
	``worst`` moves all reads of a machine at once in the worst directions, by the largest distance between its two reads.
	"""
	bounds, spots, worst = tuple(seed["bounds"]), {}, 0.0
	lenses = _lenses(seed, set(part["reads"]))
	for machine in seed["machines"]:
		keys = [key for key in part["reads"] if seed["photos"][key]["machine"] == machine]
		if not keys:
			continue
		error = max(1.0, *(math.dist(part["reads"][key], part["second_reads"][key]) for key in keys))
		sizes = [(seed["photos"][key]["image"]["width"], seed["photos"][key]["image"]["height"]) for key in keys]
		level = len(keys) == 1 or machine in part.get("level", ())

		def spot(solved: tuple[list[float], ...], reads: Any) -> tuple[float, float]:
			views = [(camera, size, tuple(read)) for camera, size, read in zip(solved, sizes, reads)]
			if not level:
				(x, y, _), _ = cameras.locate(views, bounds)
				return x, y
			found = [cameras.locate_level(*view, part["height"], bounds) for view in views]
			return sum(item[0] for item in found) / len(found), sum(item[1] for item in found) / len(found)
		spots[machine] = []
		for solved in itertools.product(*(lenses[key] for key in keys)):
			spots[machine] += [spot(solved, reads) for reads in itertools.product(*((part["reads"][key], part["second_reads"][key]) for key in keys))]
			first = [list(part["reads"][key]) for key in keys]
			x, y = spot(solved, first)
			moves = []
			for index in range(len(keys)):
				moved = [spot(solved, [[u + (at == index and not axis), v + (at == index and axis)] for at, (u, v) in enumerate(first)]) for axis in (0, 1)]
				moves.append([(a - x, b - y) for a, b in moved])
			for u, v in stability.DIRECTIONS:
				worst = max(worst, (x - place[0]) * u + (y - place[1]) * v + error * sum(math.hypot(*(a * u + b * v for a, b in pair)) for pair in moves))
	apart = max((math.dist(a, b) for one, other in itertools.combinations(spots.values(), 2) for a in one for b in other), default=0.0)
	mixed = max(math.dist(item, place) for found in spots.values() for item in found)
	return {"mixed": math.ceil(mixed * 1000) / 1000, "worst": math.ceil(worst * 1000) / 1000, "apart": math.ceil(apart * 1000) / 1000}


def _over_heights(seed: dict[str, Any], solved: dict[str, Any], part: dict[str, Any], place: list[float]) -> dict[str, float]:
	"""The largest distances between the machines and from ``place`` with the assumed height anywhere in the seed's range."""
	low, high = part["height_range"]
	if not low <= part["height"] <= high:
		raise ValueError("the height lies outside its own range")
	apart, off = 0.0, 0.0
	for height in (*range(low, high, 10), high):
		for reads in (part["reads"], part["second_reads"]):
			machines = _places(seed, solved, {**part, "height": height}, reads)
			apart = max(apart, _apart(machines))
			off = max(off, *(math.dist((item["x"], item["y"]), place) for item in machines.values()))
	return {"apart": apart, "from_place": round(off, 3)}


def _refuse(seed: dict[str, Any], solved: dict[str, Any], name: str, found: dict[str, Any]) -> None:
	"""Add what settles a lamp to its measurement, or stop the build where that doesn't hold."""
	limit, by = seed["limit"], seed["lamps"][name]["settled"]
	group, key = ("lamps", name) if by == "bulb" else ("mounts", by)
	part, item = seed[group][key], found[group][key]
	what = f"{name}, settled by its {by}"
	if group == "mounts" and part["of"] != name:
		raise ValueError(f"{what}: this mount holds another lamp")
	if set(part.get("second_reads") or ()) != set(part["reads"]):
		raise ValueError(f"{what}: a second reader has not read it on every photograph")
	if len(item["machines"]) < 2:
		raise ValueError(f"{what}: one machine alone shows it")
	place = item["place"] if group == "lamps" else item["middle"]
	item["play"] = _play(seed, part, place)
	if max(item["farthest_apart"], item["play"]["apart"], item["play"]["mixed"], item.get("from_place", 0)) > limit:
		raise ValueError(f"{what}: it does not stay within the limit of {limit}")
	item["measure_height"] = [machine for machine, spot in item["machines"].items() if spot["photos"] > 1 and machine not in part.get("level", ())]
	if len(item["measure_height"]) < 2:
		item["over_heights"] = _over_heights(seed, solved, part, place)
		if max(item["over_heights"].values()) > limit:
			raise ValueError(f"{what}: it does not stay within the limit over its heights")
	if group == "mounts":
		lamp, bulb = seed["lamps"][name], found["lamps"][name]
		if set(lamp.get("second_reads") or ()) == set(lamp["reads"]):
			bulb["play"] = _play(seed, lamp, bulb["place"])
			if max(bulb["farthest_apart"], bulb["from_place"], bulb["play"]["apart"]) <= limit:
				raise ValueError(f"{what}: its bulb stays within the limit, so it needs no mount")


@functools.lru_cache(maxsize=128)
def _measured(text: str) -> str:
	seed = json.loads(text)
	solved, largest = _solved(seed)
	found: dict[str, Any] = {"limit": seed["limit"], "largest_pixels": largest, "lamps": {}, "mounts": {}}
	for group in ("lamps", "mounts"):
		for name, part in seed[group].items():
			machines = _places(seed, solved, part, part["reads"])
			spots = list(machines.values())
			middle = (sum(item["x"] for item in spots) / len(spots), sum(item["y"] for item in spots) / len(spots))
			item = {"machines": machines, "apart": _apart(machines), "middle": [round(value, 3) for value in middle]}
			item["farthest_apart"], read = item["apart"], list(spots)
			if part.get("second_reads"):
				again = _places(seed, solved, part, part["second_reads"])
				item["second_reader"] = {"machines": again, "apart": _apart(again)}
				item["farthest_apart"] = max(item["apart"], item["second_reader"]["apart"])
				read += again.values()
			if "place" in part:
				if part["from"] == "machines" and part["place"] != item["middle"]:
					raise ValueError(f"{name}: the middle of the machines is {item['middle']}, the seed says {part['place']}")
				item["place"] = part["place"]
				item["from_place"] = round(max(math.dist((spot["x"], spot["y"]), part["place"]) for spot in read), 3)
			found[group][name] = item
	differ = {name for name, item in found["lamps"].items() if len(item["machines"]) > 1 and max(item["farthest_apart"], item["from_place"]) > seed["limit"]}
	if differ != set(seed["differ"]):
		raise ValueError(f"the machines differ on {sorted(differ)}, the seed says {sorted(seed['differ'])}")
	for name, lamp in seed["lamps"].items():
		if "settled" in lamp:
			_refuse(seed, solved, name, found)
	return json.dumps(found)


def compare(seed: dict[str, Any]) -> dict[str, Any]:
	return json.loads(_measured(json.dumps(seed, sort_keys=True)))


def measure(path: str, root: Path = ROOT) -> dict[str, Any]:
	return compare(load_json(root / path))


def places(path: str, root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The place, the status and the words for every lamp, by the placement ID that the seed names."""
	seed, measured = load_json(root / path), measure(path, root)
	found = {}
	for name, lamp in seed["lamps"].items():
		by = lamp.get("settled", "bulb")
		x, y = lamp["place"] if by == "bulb" else measured["mounts"][by]["middle"]
		found[lamp["placement"]] = {"x": x, "y": y, "status": "validated" if "settled" in lamp else "observed", "text": text(seed, measured, name)}
	return found


def apply(device: dict[str, Any], path: str, root: Path = ROOT) -> None:
	"""Give the lamps of one device their places and their words."""
	seed, wanted = load_json(root / path), places(path, root)
	kept = {lamp["placement"] for lamp in seed["lamps"].values() if lamp["from"] == "record"}
	found = [placement for placement in device["spatial"]["placements"] if placement["id"] in wanted]
	if len(found) != len(wanted):
		raise ValueError(f"{device['id']} doesn't have the placements {sorted(wanted)}")
	for placement in found:
		place = wanted[placement["id"]]
		if placement["id"] in kept and (placement["x"], placement["y"]) != (place["x"], place["y"]):
			raise ValueError(f"{placement['id']}: the record has another place than the seed")
		refs = placement["provenance"]["source_refs"] if placement["id"] in kept else []
		placement.update({"x": place["x"], "y": place["y"], "provenance": {"status": place["status"], "source_refs": [*refs, seed["source"]["id"]]}})
	device["spatial"]["status"] = "validated" if all(item["provenance"]["status"] == "validated" for item in device["spatial"]["placements"]) else "observed"
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join([physical.get("notes", ""), *(place["text"] for place in wanted.values())]).strip()


def unresolved(path: str, root: Path = ROOT) -> list[dict[str, str]]:
	"""What a spatial report lists as open."""
	path_out = "Resolution path: a picture from the maker that shows how the factory turned this lamp, or photographs of two machines that put the same mounting within the limit."
	return [{"id": identifier, "reason": f"{place['text']} {path_out}"} for identifier, place in places(path, root).items() if place["status"] == "observed"]


def text(seed: dict[str, Any], measured: dict[str, Any], name: str) -> str:
	"""What the record says about one lamp."""
	lamp, item = seed["lamps"][name], measured["lamps"][name]
	x, y = lamp["place"]
	off = {machine: math.dist((spot["x"], spot["y"]), (x, y)) for machine, spot in item["machines"].items()}
	result = f"{lamp['label']}: {lamp['turns']}"
	if len(off) > 1:
		each = ", ".join(f"{distance:.3f} (machine {machine})" for machine, distance in off.items())
		stands = "It stands differently" if item["farthest_apart"] > seed["limit"] else "It was measured"
		apart = f"{item['apart']:.3f} apart"
		if item["farthest_apart"] > item["apart"]:
			apart = f"{item['farthest_apart']:.3f} apart by the second reader and {item['apart']:.3f} by the first"
		result += f" {stands} on {len(off)} machines, up to {apart}; the limit is {seed['limit']}."
		if lamp["from"] == "machines":
			result += f" {'The place' if lamp.get('settled', 'bulb') == 'bulb' else 'The bulb at'} ({x}, {y}) is the middle of these machines, and they stand {each} from it."
		else:
			result += f" The machines stand {each} from the place ({x}, {y})."
	else:
		result += f" One machine alone shows it, {'at the place' if lamp['from'] == 'machines' else f'{max(off.values()):.3f} from the place'} ({x}, {y})."
	if not lamp.get("second_reads"):
		result += " It was read once on each photograph."
	if "before" in lamp:
		result += f" The place that the record had before is {math.dist(lamp['before'], (x, y)):.3f} from it."
	if lamp.get("says"):
		result += f" {lamp['says']}"
	by = lamp.get("settled")
	if by == "bulb":
		result += f" So its own place counts. {_steady(item, lamp, seed['limit'])}"
	elif by:
		part, held = seed["mounts"][by], measured["mounts"][by]
		at = held["middle"]
		bulbs = ", ".join(f"{math.dist((spot['x'], spot['y']), at):.3f} (machine {machine})" for machine, spot in item["machines"].items())
		if item["farthest_apart"] <= seed["limit"]:
			result += f" Over every lens that the photographs' controls allow, the machines can be {item['play']['apart']:.3f} apart, beyond the limit."
		result += (
			f" The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: {part['label'][0].lower()}{part['label'][1:]}, at ({at[0]}, {at[1]}), which doesn't move when "
			f"the lamp is turned. Two readers put it up to {held['farthest_apart']:.3f} apart on {len(held['machines'])} machines. {_steady(held, part, seed['limit'])} The bulb lies {bulbs} from the placement."
		)
		if part.get("says"):
			result += f" {part['says']}"
	else:
		result += " Its place is therefore observed only."
	for mount in (mount for mount in seed["mounts"] if seed["mounts"][mount]["of"] == name and mount != by):
		part, held = seed["mounts"][mount], measured["mounts"][mount]
		place = f"({held['middle'][0]}, {held['middle'][1]})"
		if len(held["machines"]) > 1:
			result += f" {part['label']} is at {place}, up to {held['farthest_apart']:.3f} apart on {len(held['machines'])} machines."
		else:
			result += f" {part['label']} is at {place} on the one machine that shows it."
		if part.get("says"):
			result += f" {part['says']}"
	return result


def _steady(item: dict[str, Any], part: dict[str, Any], limit: float) -> str:
	"""Both measures of how far a settled part can lie from its place, and what its assumed height does."""
	result = (
		f"Over every lens that the photographs' controls allow it lies up to {item['play']['mixed']:.3f} from the placement with the two readers' own points, "
		f"which decides, and up to {item['play']['worst']:.3f} with all reads moved the worst way at once{', which is beyond the limit' if item['play']['worst'] > limit else ''}."
	)
	if "over_heights" in item:
		low, high = part["height_range"]
		result += (
			f" At any height from {low} to {high} VPX units the machines are at most {item['over_heights']['apart']:.3f} apart and {item['over_heights']['from_place']:.3f} from the placement, "
			f"which is taken at {part['height']}."
		)
	elif len(item["measure_height"]) < len(item["machines"]):
		result += f" Machines {' and '.join(item['measure_height'])} measure its height themselves; the others are taken at {part['height']}."
	return result


def source(path: str, root: Path = ROOT) -> dict[str, Any]:
	"""The definition's record of the photographs."""
	return {**load_json(root / path)["source"], "kind": "human_review", "license": "NOASSERTION"}

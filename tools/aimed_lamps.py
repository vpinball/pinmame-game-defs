"""Lamps that can be turned on their mounting, compared between machines.

A reflector lamp on a bracket, swivel or gooseneck points where the factory or an owner turned it, so the place measured on one
machine need not be another's. A seed ``<machine>-aimed-lamps.json`` holds photographs of several machines. Each photograph is
solved by itself, from controls whose place on the playfield is known, and gives the places of the lamps and of the parts that
hold them. ``measure`` takes the distances between the machines and stops the build when the seed's list of the lamps that
differ no longer matches its limit. The reads of a second reader are measured the same way, and the larger distance counts.

A place is taken from two or more photographs of one machine where they show the part from different sides. Otherwise it is
taken at the height the seed gives, and the seed says where that height comes from.
"""

from __future__ import annotations

import functools
import json
import math
from pathlib import Path
from typing import Any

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


@functools.lru_cache(maxsize=16)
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
	return json.dumps(found)


def measure(path: str, root: Path = ROOT) -> dict[str, Any]:
	return json.loads(_measured(json.dumps(load_json(root / path), sort_keys=True)))


def places(path: str, root: Path = ROOT) -> dict[str, dict[str, Any]]:
	"""The place, the status and the words for every lamp, by the placement ID that the seed names."""
	seed, measured = load_json(root / path), measure(path, root)
	return {
		lamp["placement"]: {"x": lamp["place"][0], "y": lamp["place"][1], "status": "observed", "text": text(seed, measured, name)}
		for name, lamp in seed["lamps"].items()
	}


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
	device["spatial"]["status"] = "observed"
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join([physical.get("notes", ""), *(place["text"] for place in wanted.values())]).strip()


def unresolved(path: str, root: Path = ROOT) -> list[dict[str, str]]:
	"""What a spatial report lists as open."""
	path_out = "Resolution path: a picture from the maker that shows how the factory turned this lamp, or a rule that places a lamp that can be turned at its fixed mounting."
	return [{"id": identifier, "reason": f"{place['text']} {path_out}"} for identifier, place in places(path, root).items()]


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
			result += f" The place ({x}, {y}) is the middle of these machines, and they stand {each} from it."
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
	result += " Its place is therefore observed only."
	for mount in (mount for mount in seed["mounts"] if seed["mounts"][mount]["of"] == name):
		part, held = seed["mounts"][mount], measured["mounts"][mount]
		place = f"({held['middle'][0]}, {held['middle'][1]})"
		if len(held["machines"]) > 1:
			result += f" {part['label']} is at {place}, up to {held['farthest_apart']:.3f} apart on {len(held['machines'])} machines."
		else:
			result += f" {part['label']} is at {place} on the one machine that shows it."
		if part.get("says"):
			result += f" {part['says']}"
	return result


def source(path: str, root: Path = ROOT) -> dict[str, Any]:
	"""The definition's record of the photographs."""
	return {**load_json(root / path)["source"], "kind": "human_review", "license": "NOASSERTION"}

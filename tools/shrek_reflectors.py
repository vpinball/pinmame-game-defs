"""The five spot lights of Shrek's playfield, compared between three machines.

A reflector is screwed to a bracket and can be turned, so a place measured on one machine need not be another's. The camera
seed (``shrek-2008-cameras.json``) has photographs of machines A and B with the reads of two independent readers;
``shrek-2008-reflectors.json`` adds two photographs of machine C, read twice by one reader, and the screw that holds the left spot
light's bracket on its post. ``measure`` solves all of them the same way, takes the distance between the machines and from the
recorded place, and stops the build when the seed's list of the lights that differ no longer matches the limit.
"""

from __future__ import annotations

import copy
import functools
import json
import math
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras as cameras
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
CAMERA_SEED = "tools/seeds/stern/shrek-2008-cameras.json"
SEED = "tools/seeds/stern/shrek-2008-reflectors.json"


def views(seed: dict[str, Any], photographs: dict[str, Any]) -> dict[str, Any]:
	"""One camera seed with the photographs of all machines and a part for every light on every machine that two of them show."""
	photos = copy.deepcopy({**photographs["photos"], **seed["photos"]})
	for photo in photos.values():
		# Each photograph gets its own lens.
		photo.pop("camera", None)
	for key, reads in seed["added_reads"].items():
		photos[key]["reads"].update(reads["first"])
		photos[key]["second_reads"].update(reads["second"])
	parts = {}
	for name, light in {**seed["lights"], **seed["mounts"]}.items():
		for machine, keys in seed["machines"].items():
			reads = {key: light["reads"][machine] for key in keys if light["reads"].get(machine) in photos[key]["reads"]}
			if len(reads) > 1:
				parts[f"{name}@{machine}"] = {"object": name, "reads": reads}
	# measure compares with the seed's own limit and says what lies beyond it, so the solver must not stop there.
	return {**photographs, "limit": 1, "photos": photos, "parts": parts}


@functools.lru_cache(maxsize=2)
def _measured(text: str) -> str:
	joined, sight = json.loads(text)
	return json.dumps([cameras.evaluate(joined, sight), photo_camera_stability.spreads(joined, sight)["parts"]])


def _level(seed: dict[str, Any], joined: dict[str, Any], sight: dict[str, tuple[float, float]], mount: str, height: float, known: dict[str, Any]) -> dict[str, Any]:
	"""The mount on every machine that one photograph alone shows it on, taken at another machine's height."""
	found, bounds = {}, tuple(joined["bounds"])
	for machine, keys in seed["machines"].items():
		shown = [key for key in keys if seed["mounts"][mount]["reads"][machine] in joined["photos"][key]["reads"]]
		if machine in known or len(shown) != 1:
			continue
		photo = joined["photos"][shown[0]]
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [sight[name][0] * bounds[0], sight[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		x, y, _ = cameras.locate_level(cameras.solve_camera(photo["start"], size, controls), size, tuple(photo["reads"][seed["mounts"][mount]["reads"][machine]]), height, bounds)
		found[machine] = {"x": round(x, 3), "y": round(y, 3), "height": height, "photos": 1, "offset": round(math.dist((x, y), sight[mount]), 3)}
	return found


def measure(places: dict[str, tuple[float, float]], root: Path = ROOT) -> dict[str, Any]:
	"""``places`` holds the recorded place of every light, by the names that the register gives them."""
	seed, photographs = load_json(root / SEED), load_json(root / CAMERA_SEED)
	sight = {**photographs["artwork"], **seed["artwork"], **{name: places[name] for name in seed["lights"]}, **{name: mount["place"] for name, mount in seed["mounts"].items()}}
	joined = views(seed, photographs)
	seen, moved = json.loads(_measured(json.dumps([joined, sight], sort_keys=True)))
	found: dict[str, Any] = {"limit": seed["limit"], "cameras": {key: seen["photos"][key] for key in seed["photos"]}, "lights": {}, "mounts": {}}
	for group in ("lights", "mounts"):
		for name in seed[group]:
			machines = {
				part.partition("@")[2]: {key: item[key] for key in ("x", "y", "height", "photos", "largest_pixels", "offset")} | {"farthest_mixed": moved[part]["mixed"], "farthest_worst": moved[part]["worst"]}
				for part, item in seen["parts"].items() if part.partition("@")[0] == name
			}
			if group == "mounts":
				machines |= _level(seed, joined, sight, name, machines["A"]["height"], machines)
			if len(machines) < 2:
				raise ValueError(f"{name}: two machines have to show it")
			spots = [(item["x"], item["y"]) for item in machines.values()]
			found[group][name] = {"machines": machines, "apart": round(max(math.dist(a, b) for a in spots for b in spots), 3), "from_place": max(item["offset"] for item in machines.values())}
	differ = {name for name, item in found["lights"].items() if max(item["apart"], item["from_place"]) > seed["limit"]}
	if differ != set(seed["differ"]):
		raise ValueError(f"the machines differ on {sorted(differ)}, the seed says {sorted(seed['differ'])}")
	if any(max(item["apart"], item["from_place"]) > seed["limit"] for item in found["mounts"].values()):
		raise ValueError("the machines differ on a mount")
	found["differ"] = {name: seed["differ"][name] for name in sorted(differ)}
	return found

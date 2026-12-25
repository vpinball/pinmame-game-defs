"""Measured positions of Earthshaker: photographs, cameras and the manual's location drawings.

Three seeds hold pixel reads made without table data: a register of holes, sockets and inserts on a flat scan and twelve
photographs (``playfield_register.py``), cameras for the parts that stand off the playfield (``photo_cameras.py``) and the
callouts of the manual's location drawings (``drawing_callouts.py``). ``apply`` compares every published position with
them, names the sources that carry it, and refuses a position that none of them confirms.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import drawing_callouts
import photo_camera_stability
import photo_cameras
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
SEEDS = {name: f"tools/seeds/williams/earthshaker-1989-{name}.json" for name in ("photo-register", "photo-cameras", "callouts")}
PHOTO_SOURCE = "evidence.earthshaker.playfield-photographs"
REGISTER_SOURCE = "evidence.earthshaker.photo-register"
CAMERA_SOURCE = "evidence.earthshaker.photo-cameras"
CALLOUT_SOURCE = "evidence.earthshaker.drawing-callouts"
# Two devices of one assembly share its position; the confirmed one carries the other.
PLACED_WITH = {
	"switch.matrix-40.sensor": "device.bottom-ball-popper.effect",
	"device.outhole-kicker.effect": "switch.matrix-10.sensor",
}


def read_seed(name: str) -> dict[str, Any]:
	return json.loads((ROOT / SEEDS[name]).read_bytes())


def seed_sha256(name: str) -> str:
	return hashlib.sha256((ROOT / SEEDS[name]).read_bytes()).hexdigest()


def camera_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {
		**{f"table-print.{name}": (point["x"], point["y"]) for name, point in seed["table_prints"]["prints"].items()},
		**{f"table-window.{name}": (point["x"], point["y"]) for name, point in seed["table_windows"].items()},
		**{f"table-trigger.{name}": (point["x"], point["y"]) for name, point in seed["table_triggers"].items()},
	}


@functools.lru_cache(maxsize=1)
def _measured() -> str:
	register, cameras = read_seed("photo-register"), read_seed("photo-cameras")
	objects = camera_objects(cameras)
	# Every photograph takes its own lens, also where one owner took several.
	alone = {**cameras, "photos": {key: {field: value for field, value in photo.items() if field != "camera"} for key, photo in cameras["photos"].items()}}
	stability = photo_camera_stability.evaluate(alone, objects, lens_range="controls")
	ranges = photo_camera_stability.lens_ranges(alone, objects)
	for name, item in stability.items():
		limit = register["limit"] if "object" not in cameras["parts"][name] else cameras["limit"]
		if item["worst"] > limit:
			raise RuntimeError(f"Earthshaker: {name} moves by {item['worst']} when its reads and lenses change")
	return json.dumps({"register": playfield_register.evaluate(register, {}), "cameras": photo_cameras.evaluate(cameras, objects), "stability": stability, "lens_ranges": ranges})


def measured() -> dict[str, Any]:
	return json.loads(_measured())


def apply(definition: dict[str, Any]) -> dict[str, Any]:
	"""Check every placement of a built definition, add the measuring sources to it, and return the figures for the report."""
	result = measured()
	placements = drawing_callouts.placements_of(definition)
	limit = result["register"]["limit"]
	beyond = {}
	for name, item in result["register"]["positions"].items():
		if "extrapolation" in item:
			claim = item["extrapolation"]
			beyond[name] = f"two boards agree within {claim['disagreement']}; {playfield_register.extrapolation_figures(claim)}"
		elif not item["enclosed"]:
			raise RuntimeError(f"Earthshaker: no photograph's controls enclose {name}, and no two boards carry it")
	offsets = {}
	for name, item in result["register"]["positions"].items():
		offsets[name] = round(math.dist((item["x"], item["y"]), placements[name]), 3)
		if offsets[name] > limit:
			raise RuntimeError(f"Earthshaker: {name} is published {offsets[name]} from its measured place")
	camera_seed = read_seed("photo-cameras")
	camera_offsets = photo_cameras.check_placements(camera_seed, result["cameras"], placements)
	for name, part in camera_seed["parts"].items():
		if "object" not in part and camera_offsets[name] > limit:
			raise RuntimeError(f"Earthshaker: {part['placement']} is published {camera_offsets[name]} from where the photographs put its {name}")
	in_cameras = {part["placement"] for part in camera_seed["parts"].values()}
	callouts = drawing_callouts.apply_to_definition(definition, read_seed("callouts"), CALLOUT_SOURCE)
	agreeing = {name for name, item in callouts["placements"].items() if item["agrees"]}
	for name, partner in PLACED_WITH.items():
		if placements[name] != placements[partner]:
			raise RuntimeError(f"Earthshaker: {name} is not placed with {partner}")
		if partner not in set(offsets) | in_cameras | agreeing:
			raise RuntimeError(f"Earthshaker: nothing confirms {partner}, which carries {name}")
	unconfirmed = sorted(set(placements) - set(offsets) - in_cameras - agreeing - set(PLACED_WITH))
	if unconfirmed:
		raise RuntimeError(f"Earthshaker: neither a photograph nor a drawing confirms {unconfirmed}")
	for device in definition["inputs"] + definition["outputs"]:
		outside = [(placement["id"], beyond[placement["id"]]) for placement in (device.get("spatial") or {}).get("placements") or [] if placement["id"] in beyond]
		if outside:
			device["physical"]["notes"] += " Measured on the flat scan and extrapolated on the photographs: " + ". ".join(f"{name}: {figures}" for name, figures in outside) + "."
		for placement in (device.get("spatial") or {}).get("placements") or []:
			refs = placement["provenance"]["source_refs"]
			confirmed = PLACED_WITH.get(placement["id"], placement["id"])
			if confirmed in offsets:
				refs += [PHOTO_SOURCE, REGISTER_SOURCE]
			if confirmed in in_cameras:
				refs += [PHOTO_SOURCE, CAMERA_SOURCE]
			if confirmed != placement["id"] and confirmed in agreeing:
				refs.append(CALLOUT_SOURCE)
	return {
		**result, "register_offsets": offsets, "camera_offsets": camera_offsets, "callouts": callouts,
		"drawing_only": sorted(agreeing - set(offsets) - in_cameras), "placed_with": dict(PLACED_WITH),
		"extrapolated": beyond,
	}


def report(figures: dict[str, Any]) -> dict[str, Any]:
	"""The part of the spatial report that records the measurements."""
	register = read_seed("photo-register")
	return {
		"callout_check": drawing_callouts.summary(read_seed("callouts"), figures["callouts"], SEEDS["callouts"], seed_sha256("callouts")),
		"photo_measurement": {
			"register_seed": SEEDS["photo-register"], "register_seed_sha256": seed_sha256("photo-register"), "register": figures["register"],
			"register_offsets": figures["register_offsets"], "not_used_as_checks": register["not_used_as_checks"], "extrapolated": figures["extrapolated"],
			"camera_seed": SEEDS["photo-cameras"], "camera_seed_sha256": seed_sha256("photo-cameras"), "cameras": figures["cameras"],
			"camera_offsets": figures["camera_offsets"], "stability": figures["stability"],
			"lens_ranges": figures["lens_ranges"],
			"stability_terms": "Reads moved by the distance between the two readers' reads, at least one pixel, all at once in the worst directions, with every photograph's lens as short and as long as its own controls allow, with and without distortion, in every combination; mixed takes every mixture of the two readings instead. A part without a table object has to stay within 0.02, one that checks a table object within 0.07. " + photo_camera_stability.describe_ranges(figures["lens_ranges"]) + " One lens for all photographs of one owner moves no part farther.",
			"drawing_only": figures["drawing_only"], "placed_with": figures["placed_with"],
		},
	}


def render(section: dict[str, Any]) -> list[str]:
	photo, callouts = section["photo_measurement"], section["callout_check"]
	lines = ["", "## Factory drawing check", "", f"Seed `{callouts['seed']}`, SHA-256 `{callouts['seed_sha256']}`. {callouts['validated']} of {callouts['checked']} checked placements agree with their own callout.", ""]
	lines += [f"- {name}: callout {item['label']} on {item['page']} does not confirm it ({item.get('reason') or str(max(item['control_offset'], item['callout_offset'])) + ' away'})." for name, item in callouts["not_validated"].items()]
	lines += ["", "Left out of the check on purpose:", ""] + [f"- {name}: {reason}." for name, reason in sorted(read_seed("callouts")["excluded_checks"].items())]
	lines += ["", "## Photographs", "", f"Seed `{photo['register_seed']}`, SHA-256 `{photo['register_seed_sha256']}`. The scan is the frame; each photograph is registered to it by a homography.", "", "| Image | Controls | Largest residual |", "| --- | --- | --- |"]
	lines += [f"| {key} | {page['controls']} | {page.get('residual_max', 'frame')} |" for key, page in photo["register"]["pages"].items()]
	lines += ["", "| Placement | Measured | Published off by | Checks (offset) | Enclosed |", "| --- | --- | --- | --- | --- |"]
	for name, item in sorted(photo["register"]["positions"].items()):
		checks = ", ".join(f"{check['page']} {check['offset']}" for check in item["checks"])
		lines.append(f"| {name} | {item['x']}, {item['y']} | {photo['register_offsets'][name]} | {checks} | {'yes' if item['enclosed'] else 'no'} |")
	lines += ["", "A position marked `no` was measured on the scan but lies outside the controls of the photographs that show it. Two photographs of different boards carry each:", ""]
	lines += [f"- {name}: {figures}." for name, figures in sorted(photo["extrapolated"].items())]
	lines += ["", f"Tried as checks and left out because they miss by more than {photo['register']['limit']}: " + ("; ".join(f"{item['position']} on {item['page']} ({item['offset']})" for item in photo["not_used_as_checks"]) or "none") + "."]
	lines += ["", "## Raised parts from cameras", "", f"Seed `{photo['camera_seed']}`, SHA-256 `{photo['camera_seed_sha256']}`. {photo['stability_terms']}", "", "| Part | Place | Height | Largest miss in pixels | Published off by | Read error in pixels | Worst move | Mixed reads |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
	for name, item in photo["cameras"]["parts"].items():
		firm = photo["stability"][name]
		lines.append(f"| {name} | {item['x']}, {item['y']} | {item['height']} | {item['largest_pixels']} | {photo['camera_offsets'][name]} | {firm['read_error_pixels']} | {firm['worst']} | {firm['mixed']} |")
	lines += ["", "Heights are in table units above the playfield; a negative height is below it."]
	lines += ["", "Placements that rest on the table and the factory drawing, without a photograph: " + (", ".join(photo["drawing_only"]) or "none") + "."]
	lines += ["", "Placed with another device of the same assembly: " + "; ".join(f"{name} with {partner}" for name, partner in photo["placed_with"].items()) + "."]
	return lines


def verify_external(vpx_sources: Path, review_artifacts: Path) -> None:
	"""Compare every pinned image with the retained one."""
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts, "review_artifacts": review_artifacts}
	for name in SEEDS:
		seed = read_seed(name)
		pages = seed.get("pages") or seed["photos"]
		for key, page in pages.items():
			path = roots[page["image"]["root"]] / page["image"]["path"]
			if hashlib.sha256(path.read_bytes()).hexdigest() != page["image"]["sha256"]:
				raise RuntimeError(f"Earthshaker: {key} of {name} is not the retained image")
		manifest = review_artifacts / seed["retained_artifacts"]["directory"] / "manifest.json"
		if hashlib.sha256(manifest.read_bytes()).hexdigest() != seed["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError(f"Earthshaker: the photograph manifest of {name} is not the retained one")

"""Measured positions of Fire!: photographs, cameras and the manual's location drawings.

Three seeds hold pixel reads made without table data: a register of holes, slots, inserts and sockets on the table's
flat playfield scan and eight photographs of four boards (``playfield_register.py``), cameras for the sockets that stand
above or hang below the board (``photo_cameras.py``) and the callouts of the manual's location drawings
(``drawing_callouts.py``). ``place`` hands the curator the measured point of a part that the table does not model;
``apply`` compares every published position with the measurements and names the sources that carry it. A position that
none of them confirms has to be listed in ``OPEN`` and stays ``observed``.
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
SEEDS = {name: f"tools/seeds/williams/fire-1987-{name}.json" for name in ("photo-register", "photo-cameras", "callouts")}
PHOTO_SOURCE = "evidence.fire.playfield-photographs"
REGISTER_SOURCE = "evidence.fire.photo-register"
CAMERA_SOURCE = "evidence.fire.photo-cameras"
CALLOUT_SOURCE = "evidence.fire.drawing-callouts"
SCAN = "scan"
# Points of the flat scan that no photograph shows: the callouts of the drawings confirm them.
SCAN_POINTS = {
	"switch.matrix-41.sensor": "slot-16", "device.left-ramp-raise.effect": "slot-16", "device.left-ramp-lower.effect": "slot-16",
	"switch.matrix-42.sensor": "slot-15", "device.right-ramp-raise.effect": "slot-15", "device.right-ramp-lower.effect": "slot-15",
	"switch.matrix-59.sensor": "slot-7", "switch.matrix-63.sensor": "slot-7", "device.center-ramp-motor-relay.effect": "slot-7",
	"device.playfield-g-i-relay.emitter.9": "hole-3", "device.playfield-g-i-relay.emitter.12": "hole-10",
}
# The ladder ramp's motor turns the cam that works both of its limit switches.
PLACED_WITH = {"device.center-ramp-motor-relay.effect": "switch.matrix-59.sensor"}
# Read once on the underside of board-2; the socket hangs so low that the flat fit shifts it.
SINGLE_READS = {"device.center-ramp-flashers.emitter.1": ("board-2-underside", "under-circle-flash-a-mouth")}
_REAR = "the lamp stands on a building board at the rear edge; the leader of its callout ends in empty space, and no two photographs with enough controls show it"
_BOARD = "the lamp stands on the small building board; only one photograph shows it clearly, and the leader of its callout ends in empty space"
OPEN = {
	**{f"lamp.matrix-{number}.emitter": _REAR for number in range(51, 57)},
	**{f"lamp.matrix-{number}.emitter": _BOARD for number in range(57, 60)},
	"device.center-ramp-flashers.emitter.1": "the socket was read well on one photograph only, and it hangs too low for a flat fit",
	"device.playfield-g-i-relay.emitter.9": "the hole is on the flat scan and a photograph shows its bulb, but it lies beyond the controls of that photograph",
	"device.playfield-g-i-relay.emitter.12": "the hole is on the flat scan and a photograph shows its bulb, but it lies beyond the controls of that photograph",
}


def read_seed(name: str) -> dict[str, Any]:
	return json.loads((ROOT / SEEDS[name]).read_bytes())


def seed_sha256(name: str) -> str:
	return hashlib.sha256((ROOT / SEEDS[name]).read_bytes()).hexdigest()


def camera_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {f"table-print.{name}": (point["x"], point["y"]) for name, point in seed["table_prints"]["prints"].items()}


@functools.lru_cache(maxsize=1)
def _measured() -> str:
	register, cameras = read_seed("photo-register"), read_seed("photo-cameras")
	objects = camera_objects(cameras)
	stability = photo_camera_stability.evaluate(cameras, objects, lens_range="controls")
	for name, item in stability.items():
		if item["worst"] > cameras["limit"]:
			raise RuntimeError(f"Fire!: {name} moves by {item['worst']} when its reads and lenses change")
	return json.dumps({
		"register": playfield_register.evaluate(register, {}), "cameras": photo_cameras.evaluate(cameras, objects),
		"stability": stability, "lens_ranges": photo_camera_stability.lens_ranges(cameras, objects),
	})


def measured() -> dict[str, Any]:
	return json.loads(_measured())


def _scan_point(read: str) -> tuple[float, float]:
	page = read_seed("photo-register")["pages"][SCAN]
	(x, y), image = page["reads"][read]["pixel"], page["image"]
	return round(x / image["width"], 3), round(y / image["height"], 3)


def _single_read(key: str, read: str) -> tuple[float, float]:
	seed = read_seed("photo-register")
	pairs = [(tuple(control["pixel"]), _scan_exact(seed, control["read"])) for control in seed["pages"][key]["controls"]]
	x, y = playfield_register.project(playfield_register.homography(pairs), tuple(seed["pages"][key]["reads"][read]["pixel"]))
	return round(x, 3), round(y, 3)


def _scan_exact(seed: dict[str, Any], read: str) -> tuple[float, float]:
	page = seed["pages"][SCAN]
	(x, y), image = page["reads"][read]["pixel"], page["image"]
	return x / image["width"], y / image["height"]


def place(identifier: str) -> tuple[float, float]:
	"""The measured point of a placement, normalized to three decimals."""
	result = measured()
	for part_name, part in read_seed("photo-cameras")["parts"].items():
		if part["placement"] == identifier:
			item = result["cameras"]["parts"][part_name]
			return item["x"], item["y"]
	if identifier in result["register"]["positions"]:
		item = result["register"]["positions"][identifier]
		return item["x"], item["y"]
	if identifier in SCAN_POINTS:
		return _scan_point(SCAN_POINTS[identifier])
	if identifier in SINGLE_READS:
		return _single_read(*SINGLE_READS[identifier])
	return drawing_callouts.measured(read_seed("callouts"), identifier)


def apply(definition: dict[str, Any]) -> dict[str, Any]:
	"""Check every placement of a built definition, set its status and sources, and return the figures for the report."""
	result = measured()
	placements = drawing_callouts.placements_of(definition)
	register = result["register"]
	beyond = {}
	offsets = {}
	for name, item in register["positions"].items():
		if "extrapolation" in item:
			claim = item["extrapolation"]
			beyond[name] = f"two boards agree within {claim['disagreement']}; {playfield_register.extrapolation_figures(claim)}"
		elif not item["enclosed"]:
			raise RuntimeError(f"Fire!: no photograph's controls enclose {name}, and no two boards carry it")
		offsets[name] = round(math.dist((item["x"], item["y"]), placements[name]), 3)
		if offsets[name] > register["limit"]:
			raise RuntimeError(f"Fire!: {name} is published {offsets[name]} from its measured place")
	camera_seed = read_seed("photo-cameras")
	camera_offsets = photo_cameras.check_placements(camera_seed, result["cameras"], placements)
	for name, offset in camera_offsets.items():
		if offset > register["limit"]:
			raise RuntimeError(f"Fire!: {camera_seed['parts'][name]['placement']} is published {offset} from where the photographs put its {name}")
	in_cameras = {part["placement"] for part in camera_seed["parts"].values()}
	for device in definition["inputs"] + definition["outputs"]:
		for placement in (device.get("spatial") or {}).get("placements") or []:
			placement["provenance"]["status"] = "observed"
	callouts = drawing_callouts.apply_to_definition(definition, read_seed("callouts"), CALLOUT_SOURCE)
	agreeing = {name for name, item in callouts["placements"].items() if item["agrees"]}
	for name, partner in PLACED_WITH.items():
		if placements[name] != placements[partner] or partner not in set(offsets) | in_cameras | agreeing:
			raise RuntimeError(f"Fire!: {name} is not carried by {partner}")
	confirmed = set(offsets) | in_cameras | agreeing | set(PLACED_WITH)
	if set(placements) - confirmed != set(OPEN):
		raise RuntimeError(f"Fire!: the open positions are not the listed ones: {sorted((set(placements) - confirmed) ^ set(OPEN))}")
	drawn = read_seed("callouts")["measurements"]
	for device in definition["inputs"] + definition["outputs"]:
		spatial = device.get("spatial") or {}
		if not spatial.get("placements"):
			continue
		for placement in spatial["placements"]:
			name, evidence = placement["id"], placement["provenance"]
			refs = evidence["source_refs"]
			evidence["status"] = "validated" if name in confirmed else "observed"
			if name in offsets or name in SCAN_POINTS or name in SINGLE_READS:
				refs += [PHOTO_SOURCE, REGISTER_SOURCE]
			if name in in_cameras:
				refs += [PHOTO_SOURCE, CAMERA_SOURCE]
			if (name in drawn or PLACED_WITH.get(name) in agreeing) and CALLOUT_SOURCE not in refs:
				refs.append(CALLOUT_SOURCE)
			evidence["source_refs"] = list(dict.fromkeys(refs))
			if name in beyond:
				device["physical"]["notes"] += f" {name} is measured on the flat scan and extrapolated on the photographs: {beyond[name]}."
			if name in OPEN:
				device["physical"]["notes"] += f" {name} stays observed: {OPEN[name]}."
		spatial["status"] = "observed" if any(placement["id"] in OPEN for placement in spatial["placements"]) else "validated"
	return {
		**result, "register_offsets": offsets, "camera_offsets": camera_offsets, "callouts": callouts,
		"drawing_only": sorted(agreeing - set(offsets) - in_cameras), "placed_with": dict(PLACED_WITH), "extrapolated": beyond,
	}


def report(figures: dict[str, Any]) -> dict[str, Any]:
	"""The part of the spatial report that records the measurements."""
	return {
		"callout_check": drawing_callouts.summary(read_seed("callouts"), figures["callouts"], SEEDS["callouts"], seed_sha256("callouts")),
		"photo_measurement": {
			"register_seed": SEEDS["photo-register"], "register_seed_sha256": seed_sha256("photo-register"), "register": figures["register"],
			"register_offsets": figures["register_offsets"], "not_used_as_checks": read_seed("photo-register")["not_used_as_checks"],
			"extrapolated": figures["extrapolated"],
			"camera_seed": SEEDS["photo-cameras"], "camera_seed_sha256": seed_sha256("photo-cameras"), "cameras": figures["cameras"],
			"camera_offsets": figures["camera_offsets"], "stability": figures["stability"], "lens_ranges": figures["lens_ranges"],
			"stability_terms": "Reads moved by the distance between the two readers' reads, at least one pixel, all at once in the worst directions, with every photograph's lens as short and as long as its own controls allow, with and without distortion, in every combination; mixed takes every mixture of the two readings instead. Every part has to stay within 0.07. " + photo_camera_stability.describe_ranges(figures["lens_ranges"]),
			"drawing_only": figures["drawing_only"], "placed_with": figures["placed_with"], "open": dict(OPEN),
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
	lines += ["", "A position marked `no` lies outside the controls of the photographs that show it. Two photographs of different boards carry each:", ""]
	lines += [f"- {name}: {figures}." for name, figures in sorted(photo["extrapolated"].items())]
	lines += ["", f"Tried as checks and left out because they miss by more than {photo['register']['limit']}: " + ("; ".join(f"{item['position']} on {item['page']} ({item['offset']})" for item in photo["not_used_as_checks"]) or "none") + ". The front photograph of board-4 has only eight controls, none of them in front."]
	lines += ["", "The sockets behind the FIRE! logo and the middle windows hang below the board. The photograph of board-2 was taken from straight above the logo, so the flat fit shifts them by less than 0.01."]
	lines += ["", "## Parts above and below the board from cameras", "", f"Seed `{photo['camera_seed']}`, SHA-256 `{photo['camera_seed_sha256']}`. {photo['stability_terms']}", "", "| Part | Place | Height | Largest miss in pixels | Published off by | Read error in pixels | Worst move | Mixed reads |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
	for name, item in photo["cameras"]["parts"].items():
		firm = photo["stability"][name]
		lines.append(f"| {name} | {item['x']}, {item['y']} | {item['height']} | {item['largest_pixels']} | {photo['camera_offsets'][name]} | {firm['read_error_pixels']} | {firm['worst']} | {firm['mixed']} |")
	lines += ["", "Heights are in table units above the playfield; a negative height is below it."]
	lines += ["", "Placements that rest on the table or its playfield scan and the factory drawing, without a photograph: " + (", ".join(photo["drawing_only"]) or "none") + "."]
	lines += ["", "Placed with another device of the same assembly: " + "; ".join(f"{name} with {partner}" for name, partner in photo["placed_with"].items()) + "."]
	lines += ["", "## Open positions", ""] + [f"- {name}: {reason}." for name, reason in sorted(photo["open"].items())]
	return lines


def verify_external(vpx_sources: Path, review_artifacts: Path) -> None:
	"""Compare every pinned image with the retained one."""
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts, "review_artifacts": review_artifacts}
	for name in SEEDS:
		seed = read_seed(name)
		for key, page in (seed.get("pages") or seed["photos"]).items():
			path = roots[page["image"]["root"]] / page["image"]["path"]
			if hashlib.sha256(path.read_bytes()).hexdigest() != page["image"]["sha256"]:
				raise RuntimeError(f"Fire!: {key} of {name} is not the retained image")
		manifest = review_artifacts / seed["retained_artifacts"]["directory"] / "manifest.json"
		if hashlib.sha256(manifest.read_bytes()).hexdigest() != seed["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError(f"Fire!: the photograph manifest of {name} is not the retained one")

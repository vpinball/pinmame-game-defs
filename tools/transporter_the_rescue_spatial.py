"""Measured positions of Transporter the Rescue: photographs, cameras and the manual's location drawings.

Three seeds hold pixel reads made without table data: a register of openings, sockets and switches on the table's flat
playfield pictures and on photographs of nine boards (``playfield_register.py``), cameras for the lamps that stand above
the board (``photo_cameras.py``) and the callouts of the manual's location drawings (``drawing_callouts.py``). ``place``
gives a placement its measured point; ``apply`` compares every published position with the measurements and names the
sources that carry it. A position that none of them carries has to be listed in ``OPEN`` and stays ``observed``.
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
SEEDS = {name: f"tools/seeds/bally/transporter-the-rescue-1989-{name}.json" for name in ("photo-register", "photo-cameras", "callouts")}
PHOTO_SOURCE = "evidence.transporter.playfield-photographs"
REGISTER_SOURCE = "evidence.transporter.photo-register"
CAMERA_SOURCE = "evidence.transporter.photo-cameras"
CALLOUT_SOURCE = "drawing-callouts.transporter.1989"
GI = "device.gi-relay.emitter."
# Devices of one assembly: the bulb and the coil under a jet bumper stand on the axis of its cap, and a lock's coil acts on
# the ball that rests on the lock's switch.
PLACED_WITH = {
	GI + "3": "switch.pop-bumper-3-bottom.sensor.1", GI + "4": "switch.pop-bumper-1-top.sensor.1", GI + "5": "switch.pop-bumper-2-middle.sensor.1",
	"device.solenoid-17.effect.1": "switch.pop-bumper-1-top.sensor.1", "device.solenoid-19.effect.1": "switch.pop-bumper-2-middle.sensor.1",
	"device.solenoid-21.effect.1": "switch.pop-bumper-3-bottom.sensor.1",
	"device.left-ball-lock.effect.1": "switch.lane-rollover.sensor.1", "device.right-ball-lock.effect.1": "switch.lane-rollover.34.sensor.1",
}
# Lamps on bent brackets: the photographs of different machines show the bulb at different places. The middle is published.
SPREAD = {
	"device.ball-lock-flasher.emitter.1": {"board-3-lock-plate": "flash-bulb", "board-8-lock-plate": "flash-bulb", "board-9-lock-plate": "flash-bulb"},
	"lamp.lamp-40.emitter.1": {"board-3-underside-rear": "glass-40b", "board-4-underside": "glass-40b", "board-5-underside": "glass-40b"},
	"lamp.lamp-40.emitter.2": {"board-3-underside-rear": "glass-40a", "board-4-underside": "glass-40a", "board-5-underside": "glass-40a"},
}
SINGLE_READS = {"lamp.lamp-13.emitter.2": ("board-6-underside", "socket-13b")}
# Measured with cameras, but not yet by the terms for the back panel.
HELD = {"device.top-left-flasher.emitter.2": "two photographs of one machine and one photograph each of two others agree on it, but no second machine shows it on two photographs of its own"}
_BRACKET = "the lamp hangs on a bent bracket, and the photographs of three machines show its bulb"
OPEN = {
	"device.ball-lock-flasher.emitter.1": _BRACKET + " at different places",
	"lamp.lamp-40.emitter.1": _BRACKET + " at different places",
	"lamp.lamp-40.emitter.2": _BRACKET + " at different places",
	"lamp.lamp-13.emitter.2": "only one photograph shows this socket free of its wires",
	"lamp.lamp-28.emitter.1": "the lamp stands behind the target under the board, and no two photographs show its bulb; the position is the table's",
	"device.turn-1-flasher.emitter.1": "the dome stands on the clear dish just outside the controls of the photographs that show it, and the end of its leader on the drawing is uncertain; the position is the table's",
	"device.turn-2-flasher.emitter.1": "the dome stands on the clear dish just outside the controls of the photographs that show it, and its number on the drawing has no leader; the position is the table's",
	"device.auto-fire-kickback.effect.1": "the leader of its callout ends beside the slot of the outer lane, the drawing does not show the kicker there, and no photograph shows it; the position is the table's",
	GI + "13": "one photograph shows its bulb, from the side only; the position is the table's",
	"switch.trough-3.sensor.1": "the photographs show the balls of the first two places of the trough only; the position is the table's",
	"switch.transporter-loop.sensor.1": "the switch sits on the raised path, one photograph shows it, and the leader of its callout is broken; the position is the table's",
	**HELD,
}


def read_seed(name: str) -> dict[str, Any]:
	return json.loads((ROOT / SEEDS[name]).read_bytes())


def seed_sha256(name: str) -> str:
	return hashlib.sha256((ROOT / SEEDS[name]).read_bytes()).hexdigest()


def camera_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {f"table-print.{name}": (point["x"], point["y"]) for name, point in seed["table_prints"]["prints"].items()}


def _reach(part: dict[str, Any], item: dict[str, Any]) -> float:
	"""How far a part can move; a dome on the back panel is measured along the panel only."""
	return item["worst_along"] if part.get("panel") else item["worst"]


@functools.lru_cache(maxsize=1)
def _measured() -> str:
	register, cameras = read_seed("photo-register"), read_seed("photo-cameras")
	objects = camera_objects(cameras)
	stability = photo_camera_stability.evaluate(cameras, objects, lens_range="controls")
	for name, item in stability.items():
		part = cameras["parts"][name]
		if _reach(part, item) > (playfield_register.AGREEMENT if part.get("panel") else cameras["limit"]):
			raise RuntimeError(f"Transporter: {name} moves by {_reach(part, item)} when its reads and lenses change")
	located = photo_cameras.evaluate(cameras, objects)
	for name, part in cameras["parts"].items():
		if part.get("panel") and "agrees_with" in part:
			apart = abs(located["parts"][name]["x"] - located["parts"][part["agrees_with"]]["x"])
			if apart > playfield_register.AGREEMENT:
				raise RuntimeError(f"Transporter: {name} lies {apart:.3f} from {part['agrees_with']} along the panel")
	return json.dumps({
		"register": playfield_register.evaluate(register, {}), "cameras": located,
		"stability": stability, "lens_ranges": photo_camera_stability.lens_ranges(cameras, objects),
	})


def measured() -> dict[str, Any]:
	return json.loads(_measured())


def _flat_read(key: str, read: str) -> tuple[float, float]:
	"""One read of a photograph in the frame of the flat picture that the photograph is registered to."""
	seed = read_seed("photo-register")
	pairs = []
	for control in seed["pages"][key]["controls"]:
		page = seed["pages"][control["page"]]
		(x, y), image = page["reads"][control["read"]]["pixel"], page["image"]
		pairs.append((tuple(control["pixel"]), (x / image["width"], y / image["height"])))
	return playfield_register.project(playfield_register.homography(pairs), tuple(seed["pages"][key]["reads"][read]["pixel"]))


@functools.lru_cache(maxsize=1)
def _spread() -> str:
	result = {}
	for name, reads in SPREAD.items():
		points = {key: _flat_read(key, read) for key, read in reads.items()}
		result[name] = {
			"reads": {key: [round(value, 3) for value in point] for key, point in points.items()},
			"apart": round(max(math.dist(p, q) for p in points.values() for q in points.values()), 3),
			"middle": [round(sum(point[axis] for point in points.values()) / len(points), 3) for axis in (0, 1)],
		}
		if result[name]["apart"] <= playfield_register.AGREEMENT:
			raise RuntimeError(f"Transporter: the photographs agree on {name}")
	return json.dumps(result)


def spread() -> dict[str, Any]:
	return json.loads(_spread())


def place(identifier: str) -> tuple[float, float] | None:
	"""The measured point of a placement, normalized to three decimals, or None where only the table or a drawing has it."""
	identifier = PLACED_WITH.get(identifier, identifier)
	result = measured()
	for part_name, part in read_seed("photo-cameras")["parts"].items():
		if part.get("placement") == identifier:
			item = result["cameras"]["parts"][part_name]
			return item["x"], item["y"]
	if identifier in result["register"]["positions"]:
		item = result["register"]["positions"][identifier]
		return item["x"], item["y"]
	if identifier in SPREAD:
		x, y = spread()[identifier]["middle"]
		return x, y
	if identifier in SINGLE_READS:
		x, y = _flat_read(*SINGLE_READS[identifier])
		return round(x, 3), round(y, 3)
	return None


def align(definition: dict[str, Any]) -> None:
	"""Give every placement of ``PLACED_WITH`` the coordinates of its partner."""
	devices = definition["inputs"] + definition["outputs"]
	placements = {item["id"]: item for device in devices for item in (device.get("spatial") or {}).get("placements", [])}
	for name, partner in PLACED_WITH.items():
		placements[name].update(x=placements[partner]["x"], y=placements[partner]["y"])


def apply(definition: dict[str, Any]) -> dict[str, Any]:
	"""Check every placement of a built definition, set its status and sources, and return the figures for the report."""
	result = measured()
	placements = drawing_callouts.placements_of(definition)
	register = result["register"]
	beyond, offsets = {}, {}
	for name, item in register["positions"].items():
		if "extrapolation" in item:
			claim = item["extrapolation"]
			beyond[name] = f"two boards agree within {claim['disagreement']}; {playfield_register.extrapolation_figures(claim)}"
		elif not item["enclosed"]:
			raise RuntimeError(f"Transporter: no photograph's controls enclose {name}, and no two boards carry it")
		offsets[name] = round(math.dist((item["x"], item["y"]), placements[name]), 3)
		if offsets[name] > register["limit"]:
			raise RuntimeError(f"Transporter: {name} is published {offsets[name]} from its measured place")
	camera_seed = read_seed("photo-cameras")
	camera_offsets = photo_cameras.check_placements(camera_seed, result["cameras"], placements)
	for name, offset in camera_offsets.items():
		if offset > register["limit"]:
			raise RuntimeError(f"Transporter: {camera_seed['parts'][name]['placement']} is published {offset} from where the photographs put its {name}")
	in_cameras = {part["placement"] for part in camera_seed["parts"].values() if "placement" in part}
	devices = [device for device in definition["inputs"] + definition["outputs"] if (device.get("spatial") or {}).get("placements")]
	for device in devices:
		for placement in device["spatial"]["placements"]:
			placement["provenance"]["status"] = "observed"
	callouts = drawing_callouts.apply_to_definition(definition, read_seed("callouts"), CALLOUT_SOURCE)
	agreeing = {name for name, item in callouts["placements"].items() if item["agrees"]}
	carried = set(offsets) | in_cameras | agreeing
	for name, partner in PLACED_WITH.items():
		if math.dist(placements[name], placements[partner]) > 1e-9 or partner not in carried:
			raise RuntimeError(f"Transporter: {name} is not carried by {partner}")
	confirmed = (carried | set(PLACED_WITH)) - set(HELD)
	if set(placements) - confirmed != set(OPEN):
		raise RuntimeError(f"Transporter: the open positions are not the listed ones: {sorted((set(placements) - confirmed) ^ set(OPEN))}")
	drawing_only = sorted(agreeing - set(offsets) - in_cameras - set(PLACED_WITH))
	varying = spread()
	for device in devices:
		notes = []
		for placement in device["spatial"]["placements"]:
			name, evidence = placement["id"], placement["provenance"]
			refs = evidence["source_refs"]
			evidence["status"] = "validated" if name in confirmed else "observed"
			if name in offsets or name in SPREAD or name in SINGLE_READS or PLACED_WITH.get(name) in offsets:
				refs += [PHOTO_SOURCE, REGISTER_SOURCE]
			if name in in_cameras:
				refs += [PHOTO_SOURCE, CAMERA_SOURCE]
			if PLACED_WITH.get(name) in agreeing:
				refs.append(CALLOUT_SOURCE)
			evidence["source_refs"] = list(dict.fromkeys(refs))
			if name in beyond:
				notes.append(f"{name} is extrapolated on the photographs: {beyond[name]}.")
			if name in drawing_only:
				notes.append(f"{name} has the table's coordinates; the part drawn on the manual's location drawing confirms them, and no photograph used here shows it.")
			if name in PLACED_WITH:
				notes.append(f"{name} is placed with {PLACED_WITH[name]}, a part of the same assembly.")
			if name in varying:
				where = ", ".join(f"({x}, {y})" for x, y in varying[name]["reads"].values())
				notes.append(f"{name} is the middle of the places on three machines: {where}.")
			if name in OPEN:
				notes.append(f"{name} stays observed: {OPEN[name]}.")
		device["physical"]["notes"] = " ".join([device["physical"].get("notes", ""), *notes]).strip()
		device["spatial"]["status"] = "observed" if any(placement["id"] in OPEN for placement in device["spatial"]["placements"]) else "validated"
	return {
		**result, "register_offsets": offsets, "camera_offsets": camera_offsets, "callouts": callouts,
		"drawing_only": drawing_only, "placed_with": dict(PLACED_WITH), "extrapolated": beyond, "spread": varying,
	}


def report(figures: dict[str, Any]) -> dict[str, Any]:
	"""The part of the spatial report that records the measurements."""
	return {
		"callout_check": drawing_callouts.summary(read_seed("callouts"), figures["callouts"], SEEDS["callouts"], seed_sha256("callouts")),
		"photo_measurement": {
			"register_seed": SEEDS["photo-register"], "register_seed_sha256": seed_sha256("photo-register"), "register": figures["register"],
			"register_offsets": figures["register_offsets"], "not_used_as_checks": read_seed("photo-register")["not_used_as_checks"],
			"extrapolated": figures["extrapolated"], "spread": figures["spread"],
			"camera_seed": SEEDS["photo-cameras"], "camera_seed_sha256": seed_sha256("photo-cameras"), "cameras": figures["cameras"],
			"camera_offsets": figures["camera_offsets"], "stability": figures["stability"], "lens_ranges": figures["lens_ranges"],
			"stability_terms": "Reads moved by the distance between the two readers' reads, at least one pixel, all at once in the worst directions, with every photograph's lens as short and as long as its own controls allow, with and without distortion, in every combination; mixed takes every mixture of the two readings instead. A part has to stay within 0.07, a dome on the back panel within 0.02 along the panel. " + photo_camera_stability.describe_ranges(figures["lens_ranges"]),
			"drawing_only": figures["drawing_only"], "placed_with": figures["placed_with"], "open": dict(OPEN),
		},
	}


def render(section: dict[str, Any]) -> list[str]:
	photo, callouts = section["photo_measurement"], section["callout_check"]
	lines = ["", "## Factory drawing check", "", f"Seed `{callouts['seed']}`, SHA-256 `{callouts['seed_sha256']}`. {callouts['validated']} of {callouts['checked']} checked placements agree with their own callout.", ""]
	lines += [f"- {name}: callout {item['label']} on {item['page']} does not confirm it ({item.get('reason') or str(max(item['control_offset'], item['callout_offset'])) + ' away'})." for name, item in callouts["not_validated"].items()]
	lines += ["", "Left out of the check on purpose:", ""] + [f"- {name}: {reason}." for name, reason in sorted(read_seed("callouts")["excluded_checks"].items())]
	lines += ["", "## Photographs", "", f"Seed `{photo['register_seed']}`, SHA-256 `{photo['register_seed_sha256']}`. `scan` is the table's picture of the playfield and `plate-scan` its picture of the upper right level; each photograph is registered to one of them by a homography.", "", "| Image | Controls | Largest residual |", "| --- | --- | --- |"]
	lines += [f"| {key} | {page['controls']} | {page.get('residual_max', 'frame')} |" for key, page in photo["register"]["pages"].items()]
	lines += ["", "| Placement | Measured | Published off by | Checks (offset) | Enclosed |", "| --- | --- | --- | --- | --- |"]
	for name, item in sorted(photo["register"]["positions"].items()):
		checks = ", ".join(f"{check['page']} {check['offset']}" for check in item["checks"])
		lines.append(f"| {name} | {item['x']}, {item['y']} | {photo['register_offsets'][name]} | {checks} | {'yes' if item['enclosed'] else 'no'} |")
	lines += ["", "A position marked `no` lies outside the controls of the photographs that show it. Two photographs of different boards carry each:", ""]
	lines += [f"- {name}: {figures}." for name, figures in sorted(photo["extrapolated"].items())]
	lines += ["", f"Tried as checks and left out because they miss by more than {photo['register']['limit']}: " + ("; ".join(f"{item['position']} on {item['page']} ({item['offset']})" for item in photo["not_used_as_checks"]) or "none") + ". The front photograph of board-7 has few controls on its left side; where it serves there, it is read against a socket beside the part."]
	lines += ["", "Lamps that stand at different places on different machines:", ""]
	lines += [f"- {name}: " + ", ".join(f"{key} ({x}, {y})" for key, (x, y) in item["reads"].items()) + f"; up to {item['apart']} apart." for name, item in photo["spread"].items()]
	lines += ["", "## Parts above the board from cameras", "", f"Seed `{photo['camera_seed']}`, SHA-256 `{photo['camera_seed_sha256']}`. {photo['stability_terms']}", "", "| Part | Place | Height | Largest miss in pixels | Published off by | Read error in pixels | Worst move | Mixed reads | Worst move along the panel |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
	for name, item in photo["cameras"]["parts"].items():
		firm = photo["stability"][name]
		lines.append(f"| {name} | {item['x']}, {item['y']} | {item['height']} | {item['largest_pixels']} | {photo['camera_offsets'].get(name, 'check only')} | {firm['read_error_pixels']} | {firm['worst']} | {firm['mixed']} | {firm.get('worst_along', '-')} |")
	lines += ["", "Heights are in table units above the playfield. The bulb of the Turn 3 flasher sits in a clip that is screwed to the rim of the clear dish; its place and the cup under the ramp come from two photographs of one machine."]
	lines += ["", "Placements that rest on the table and the factory drawing, without a photograph: " + (", ".join(photo["drawing_only"]) or "none") + "."]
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
				raise RuntimeError(f"Transporter: {key} of {name} is not the retained image")
		manifest = review_artifacts / seed["retained_artifacts"]["directory"] / "manifest.json"
		if hashlib.sha256(manifest.read_bytes()).hexdigest() != seed["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError(f"Transporter: the photograph manifest of {name} is not the retained one")

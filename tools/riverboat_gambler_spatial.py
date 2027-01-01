"""Riverboat Gambler (1990) placements: a photo register of the board, the manual's drawing, and cameras for what stands above it.

- The register's frame is a picture of a bare printed board laid on the whole extent of the retained table, so its positions are table
  coordinates. ``riverboat-gambler-1990-photo-register.json`` holds its pages.
- Seven rollovers under the ramps keep the coordinate of the table object; the drawing's read of each switch wire confirms it.
- The back panel's lamps and domes, two lane switches and a ramp gate come from ``photo_cameras``. The camera seed gives the board its
  true shape, so a part is located there and carried back to table coordinates. What the cameras allow takes half a minute to compute and
  is recorded in ``riverboat-gambler-1990-camera-stability.json``; ``--check-cameras`` computes it again.
"""
from __future__ import annotations

import argparse
import functools
import math
from collections import Counter
from pathlib import Path
from typing import Any, Callable

import photo_camera_stability
import photo_register_placements as placements
import playfield_register as register
import wiring_drawing as wiring
from pinmame_game_defs.jsonio import load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.riverboat-gambler.1990"
TABLE = "vpx-table.riverboat-gambler.build-01"
MANUAL = "manual.williams.riverboat-gambler.1990"
PHOTOS = "photos.riverboat-gambler"
SEEDS = Path("tools/seeds/williams")
CAMERAS = SEEDS / "riverboat-gambler-1990-cameras.json"
CAMERAS_SHA256 = "b795611baa2a568f873caac3c2adda234365406ff3f38bcc5e0a2a6936ab4a60"
STABILITY = SEEDS / "riverboat-gambler-1990-camera-stability.json"
STABILITY_SHA256 = "5716d61055cd54557db10da59b03b358cde9c66421f4f34d4c4f83dab43fa7b8"
# How far apart two machines' photographs may put a part along the back panel, and how far its free depth may lie from the panel's face.
PANEL_ALONG = 0.02
PANEL_DEPTH = 0.03

SOCKETS = tuple(f"socket-{n}" for n in (2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 16, 17, 19, 21, 22, 24, 25, 26, 29, 30, 32, 33, 34, 37, 39, 41, 43, 46, 48, 50)) + tuple(f"socket-chips-{n}" for n in (1, 3, 4))
CAM, DRAWN = "camera:", "drawn:"
Plan = dict[placements.Key, tuple[str, ...]]
PLAN: Plan = {
	("switch", 9): ("slot-9",), ("switch", 10): ("trough-lever-10",), ("switch", 11): ("trough-wire-11",), ("switch", 12): ("trough-wire-12",), ("switch", 13): ("trough-right-end",),
	("switch", 14): (CAM + "flap-14",), ("switch", 24): (CAM + "lever-24",), ("switch", 48): (CAM + "lever-48",),
	**{("switch", n): (f"slot-{n}",) for n in (15, 17, 18, 19, 22, 23)}, **{("switch", n): (f"{DRAWN}switch-{n}",) for n in (16, 20, 25, 26, 27, 39, 42)},
	("switch", 28): ("left-sling-leaf-rear", "left-sling-leaf-front"), ("switch", 32): ("right-sling-leaf-rear", "right-sling-leaf-front"),
	("switch", 29): ("jet-top",), ("switch", 30): ("jet-bottom",), ("switch", 31): ("jet-right",), **{("switch", n): (f"target-{n}",) for n in range(33, 38)},
	("switch", 40): ("target-40-slot",), ("switch", 43): ("target-43-slot",), ("switch", 44): ("locker-switch-slot",), ("switch", 45): ("lifter-switch",),
	**{("switch", n): (f"drop-target-{n}",) for n in range(49, 57)}, ("switch", 64): ("rebound-left", "rebound-rear", "rebound-right"),
	("solenoid", 1): ("trough-lever-10",), ("solenoid", 2): ("trough-right-end",), ("solenoid", 3): ("left-bank",), ("solenoid", 4): ("right-bank",), ("solenoid", 5): ("lifter-slot",),
	("solenoid", 6): ("locker-opening",), ("solenoid", 8): ("lifter-slot",), ("solenoid", 9): (CAM + "dome-right",), ("solenoid", 10): SOCKETS, ("solenoid", 13): ("diverter-hole",),
	("solenoid", 17): ("jet-top",), ("solenoid", 18): ("left-kicker",), ("solenoid", 19): ("jet-bottom",), ("solenoid", 20): ("right-kicker",), ("solenoid", 21): ("jet-right",),
	**{("solenoid", 24 + n): (f"flash-{n}",) for n in range(1, 8)}, ("solenoid", 32): (CAM + "dome-left",),
	**{("lamp", n): (f"insert-{n}",) for n in (*range(8, 24), *range(25, 29), *range(33, 38), 39, *range(41, 46), *range(48, 57), 64)},
	("lamp", 4): ("insert-4", CAM + "window-4"), ("lamp", 24): ("bulb-24a", "bulb-24b"), ("lamp", 40): ("bulb-40a", "bulb-40b"), **{("lamp", n): (f"bulb-{n}a", f"bulb-{n}b") for n in (46, 47)},
	("lamp", 29): ("jet-top", CAM + "oval-1"), ("lamp", 30): ("jet-bottom", CAM + "oval-3"), ("lamp", 31): ("jet-right", CAM + "oval-2"),
}
_JET, _SLOT, _TARGET = "the middle of the jet bumper", "the slot of the rollover's wire", "the front of the standup target at the board"
_WIRE = "the middle of the switch's wire across the ramp"
_SLING = "the two holes of the slingshot's leaf switches, the rear one first"
_KICKER = "the opening of the slingshot's kicker arm"
_BANK = "the middle of the drop target bank's slot; the reset coil hangs below it"
_PANEL = "on the upright back panel"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 9): "the slot of the switch's wire in the shooter lane", ("switch", 10): "the roller of the switch at the drain end of the ball trough",
	**{("switch", n): "the spot where the switch's wire enters the ball trough, below the playfield" for n in (11, 12)},
	("switch", 13): "the upper end of the ball trough's slot, where the first ball rests on the switch's wire",
	("switch", 14): "the middle of the bracket across the entrance of the right ramp, from which the gate's wire hangs; the switch sits at the bracket's right end", ("switch", 24): "the switch's lever where the right return ramp ends",
	("switch", 48): "the switch's lever at the diverter, above the playfield", **{("switch", n): _SLOT for n in (15, 17, 18, 19, 22, 23)}, **{("switch", n): _WIRE for n in (16, 20, 25, 26, 27, 39, 42)},
	**{("switch", n): _SLING for n in (28, 32)}, **{("switch", n): _JET for n in (29, 30, 31)}, **{("switch", n): _TARGET for n in range(33, 38)},
	**{("switch", n): "the slot of the standup target in the board" for n in (40, 43)}, ("switch", 44): "the slot of the switch in front of the ball locker",
	("switch", 45): "the body of the microswitch on the ramp lifter, below the playfield", **{("switch", n): "the middle of the target's face" for n in range(49, 57)},
	("switch", 64): "the holes of its three leaf switches behind rubbers: left of the upper lanes, behind the jet bumpers and right of them",
	("solenoid", 1): "the drain end of the ball trough, where the kicker strikes the ball", ("solenoid", 2): "the upper end of the ball trough's slot, where the feeder throws the ball into the shooter lane",
	**{("solenoid", n): _BANK for n in (3, 4)}, ("solenoid", 5): "the slot through which the lift crank raises the ramp; the coil hangs below it",
	("solenoid", 8): "the slot through which the lift crank holds the ramp; the coil that releases the crank hangs below it", ("solenoid", 6): "the opening of the ball kicker at the locker",
	("solenoid", 9): f"the right dome {_PANEL}", ("solenoid", 32): f"the left dome {_PANEL}", ("solenoid", 10): "the thirty-three lamp sockets in the board", ("solenoid", 13): "the hole of the diverter's shaft; the coil hangs below it",
	**{("solenoid", n): _JET for n in (17, 19, 21)}, **{("solenoid", n): _KICKER for n in (18, 20)}, **{("solenoid", n): "the hole of the flash bulb in the board; its second bulb is on the insert panel in the backbox" for n in range(25, 32)},
	**{key: "the insert; its bulb stands in a socket below it" for key in PLAN if key[0] == "lamp"},
	("lamp", 4): f"first the insert, then the window {_PANEL}", **{("lamp", n): f"first {_JET}, then the oval window {_PANEL}" for n in (29, 30, 31)},
	("lamp", 24): "the two twist sockets of the lamp board below the insert, the rear one first", ("lamp", 40): "first the twist socket of the small lamp board below the insert, then the socket on a bracket beside it",
	**{("lamp", n): "the two sockets below the insert, the left one first" for n in (46, 47)},
}
ROLES = {("solenoid", n): "emitter" for n in (9, 10, *range(25, 33))}
# Where another source puts a part somewhat elsewhere: device -> what differs.
DIFFERENCES: dict[placements.Key, str] = {
	("switch", 14): "The retained table puts its trigger 0.074 and the manual's drawing the end of the gate's wire 0.046 farther to the rear",
	("switch", 15): "The retained table's trigger lies 0.023 away",
	("switch", 17): "The retained table's trigger lies 0.032 and the slot on the manual's drawing 0.030 away; three boards agree on the slot within 0.003",
	("switch", 24): "The manual's drawing marks the switch 0.05 farther to the rear", ("switch", 48): "The retained table's kicker lies 0.029 away",
	**{("solenoid", n): "The manual's drawing prints a circle 0.06 nearer the middle; eight pictures agree on the hole, and the flasher's socket hangs in it" for n in (25, 26)},
}
GAME = placements.Game(
	machine_id=MACHINE_ID, title="Riverboat Gambler (Williams 1990)", driver="rvrbt_l3", definition=Path("machines/author-ready/williams/riverboat-gambler-1990.json"),
	geometry=SEEDS / "riverboat-gambler-1990-geometry.json", geometry_sha256="d79571c9e8350cada4495a77076d5dcc6955c602935ee3fc6b9c0aee0bf12fee", register=SEEDS / "riverboat-gambler-1990-photo-register.json", register_sha256="0af0de88dcb3ce52177942840deb45fd3c69c4baa70bc639ac18afbfc07504cc",
	table=placements.Table(source=TABLE, folder=Path("williams/riverboat-gambler-1990/build-01-vpuniverse-31637"), filename="Riverboat Gambler (Williams 1990) nFozzy-Fleep 1.0.vpx",
		sha256="582e13b1acc861b47ff902445a70f6fb708a3d1277868a022a5483b63826d30e", size=62185472, manifest_sha256="854b904e1b1a2ebb03d0371db8846b7536c74e1f80ac579c9be21443d7e68433",
		file_count=1368, byte_count=65970626, script_sha256="c479f7579bd140041155f5a12fd41ee2c36a28e074577163350c07d93404c277"),
	frame_picture="a picture of a bare board", plan={},
	page_sources={"riverboat-gambler-1990/photographs/": PHOTOS, "riverboat-gambler-1990/drawings/": MANUAL, "build-01-vpuniverse-31637/extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("riverboat-gambler-1990/photographs"), "dce82f2d870d4aa35050f14a7118b892125a963a7cd54c3f13da806c46ddece4"),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("riverboat-gambler-1990/drawings"), "0a613bf04f5ccf5ca431a840881fb32d9019c97f40f5f4fa80c0e02454daab73")))


def _seed(root: Path, path: Path, digest: str) -> dict[str, Any]:
	if not (root / path).is_file() or placements.sha(root / path) != digest:
		raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / path)


def camera_figures(root: Path = ROOT) -> dict[str, Any]:
	"""Where the photographs put every raised part, and how far it moves with every lens the controls allow and both readers' reads."""
	seed, geometry = load_json(root / CAMERAS), load_json(root / GAME.geometry)
	shape = lambda point: (point[0] + seed["shear"] * point[1], point[1])
	objects = {name: shape(point) for name, point in seed["frame_points"].items()} | {name: shape((geometry["objects"][name]["x"], geometry["objects"][name]["y"])) for name in seed["table_objects"]}
	# A table object only checks the cameras; the recorded place, from which the moves count, is the cameras' own.
	own = {name: {k: v for k, v in part.items() if k != "object"} for name, part in seed["parts"].items()}
	figures = {**seed, "parts": own}
	return {"camera_seed_sha256": placements.sha(root / CAMERAS), "parts": photo_camera_stability.measure(figures, objects, own, lens_range="controls"),
		"lenses": photo_camera_stability.describe_ranges(photo_camera_stability.lens_ranges(figures, objects))}


def check_cameras(root: Path = ROOT) -> None:
	if camera_figures(root) != _seed(root, STABILITY, STABILITY_SHA256):
		raise RuntimeError("the camera seed gives other figures than the recorded ones")


def _raised(seed: dict[str, Any], figures: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The parts above the board in table coordinates, each with what checks it; raises when a check fails."""
	if figures["camera_seed_sha256"] != CAMERAS_SHA256:
		raise RuntimeError("the recorded camera figures belong to another camera seed")
	limit, out = seed["limit"], {}
	flat = lambda item: (item["x"] - seed["shear"] * item["y"], item["y"])
	for name, part in seed["parts"].items():
		item = figures["parts"][name]
		x, y = flat(item)
		entry = {"x": round(x, 3), "y": round(y, 3), "height": item["height"], "photos": sorted({key for reads in part.get("ends", [part.get("reads", {})]) for key in reads}), "mixed": item["mixed"], "worst": item["worst"]}
		if "object" in part:
			entry.update(object=part["object"], offset=round(math.dist((x, y), objects[part["object"]]), 3))
			if entry["offset"] > limit:
				raise RuntimeError(f"{name}: {entry['offset']} from the table's {part['object']}")
		if "panel" in part:
			other = figures["parts"][f"{name} ipdb"]
			if seed["parts"][f"{name} ipdb"]["agrees_with"] != name:
				raise RuntimeError(f"{name}: no second machine shows it")
			along = round(abs(x - flat(other)[0]), 3)
			if along > PANEL_ALONG or max(item["mixed_along"], other["mixed_along"]) > PANEL_ALONG or max(abs(item["y"] - part["panel"]), abs(other["y"] - part["panel"])) > PANEL_DEPTH:
				raise RuntimeError(f"{name}: two machines do not put it at one place on the back panel")
			entry.update(y=part["panel"], located_y=round(y, 3), mixed=item["mixed_along"], worst=item["worst_along"], second_machine={"x": round(flat(other)[0], 3), "y": round(other["y"], 3), "apart": along, "mixed": other["mixed_along"], "worst": other["worst_along"]})
		if "agrees_with" not in part and entry["mixed"] > limit:
			raise RuntimeError(f"{name}: its two readings move it up to {entry['mixed']}")
		out[name] = entry
	return out


@functools.lru_cache(maxsize=2)
def measure(root: Path) -> dict[str, Any]:
	"""Every named position with the evidence it rests on."""
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (item["x"], item["y"]) for name, item in geometry["objects"].items()}
	wiring.refuse_repeated_controls(seed)
	cameras = _seed(root, CAMERAS, CAMERAS_SHA256)
	raised = _raised(cameras, _seed(root, STABILITY, STABILITY_SHA256), objects)
	lever, mark = raised["lever-48"], wiring.locate(seed, objects, "drawing-lamps", "arm-48")
	lever["drawing"] = round(math.dist((lever["x"], lever["y"]), mark[0]), 3)
	if lever["drawing"] > cameras["limit"] or not mark[1]:
		raise RuntimeError("lever-48: the drawing does not show it there")
	return {"register": placements.positions(GAME, root), "drawn": wiring.confirm(seed, objects), "cameras": raised, "camera_seed": cameras, "lenses": _seed(root, STABILITY, STABILITY_SHA256)["lenses"]}


def place(measured: dict[str, Any], name: str) -> dict[str, Any]:
	"""A planned position with its status, sources and where it was measured."""
	if name.startswith(CAM):
		part = measured["cameras"][name[len(CAM):]]
		return {"x": part["x"], "y": part["y"], "status": "validated", "where": "back panel" if "second_machine" in part else "above the playfield", "basis": "located by the cameras of several photographs",
			"sources": [TABLE, PHOTOS, *([MANUAL] if "drawing" in part else [])], "cameras": {key: part[key] for key in ("photos", "height", "mixed", "worst", "object", "offset", "drawing", "located_y", "second_machine") if key in part}}
	if name.startswith(DRAWN):
		item = measured["drawn"][name[len(DRAWN):]]
		return {"x": item["x"], "y": item["y"], "status": "validated", "where": "playfield", "basis": "table object, confirmed by the manual's drawing", "sources": [TABLE, MANUAL], "checks": item["checks"]}
	item = measured["register"]["positions"][name]
	out = {"x": item["x"], "y": item["y"], "status": item["status"], "where": "playfield", **{key: item[key] for key in ("basis", "sources", "checks", "extrapolation") if key in item}}
	if not 0 <= out["y"] <= 1:
		out.update(measured_y=out["y"], y=min(1.0, max(0.0, out["y"])))
	return out


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	measured, devices, out = measure(root), placements.devices_by_key(definition), []
	for (group, address), names in sorted(PLAN.items()):
		if not names or len(set(names)) != len(names):
			raise RuntimeError(f"{group} {address}: the plan names no position, or one twice")
		for number, name in enumerate(names, 1):
			found, device_id, role = place(measured, name), devices[group, address]["id"], ROLES.get((group, address), placements.ROLES[group])
			out.append({"group": group, "address": address, "device_id": device_id, "placement_id": f"{device_id}.{role}.{number}", "position": name, "role": role,
				"source_refs": found.pop("sources"), **found, "projection": PROJECTIONS[group, address]})
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Write every placement into ``definition``; a device left without a spatial disposition is an error."""
	devices, by_device = placements.devices_by_key(definition), {}
	for row in rows(definition, root):
		by_device.setdefault((row["group"], row["address"]), []).append(row)
	for key, items in by_device.items():
		device = devices[key]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		if any(row["status"] != "validated" for row in items):
			raise RuntimeError(f"{device['id']}: a placement is not confirmed")
		device["spatial"] = {"status": "validated", "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": "validated", "source_refs": row["source_refs"]}} for row in items]}
		notes = [f"Position: {PROJECTIONS[key]}."]
		if key in DIFFERENCES:
			notes.append(DIFFERENCES[key] + ".")
		for row in items:
			if "extrapolation" in row:
				notes.append(f"`{row['placement_id']}` is {placements.extrapolation_note(row['extrapolation'])}.")
			if "measured_y" in row:
				notes.append(f"`{row['placement_id']}` was measured at y {row['measured_y']} and is recorded at the front edge.")
		physical = device.setdefault("physical", {})
		physical["notes"] = " ".join([physical.get("notes", ""), *notes]).strip()
	missing = [d["id"] for kind in ("inputs", "outputs") for d in definition[kind] if "spatial" not in d]
	if missing:
		raise RuntimeError(f"devices without a spatial disposition: {missing}")
	definition["machine"]["playfield"] = {"width": 1000.0, "height": 2000.0, "units": "vpx", "provenance": {"status": "validated", "source_refs": [TABLE]}}
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	measured, placed, (geometry, seed), table = measure(root), rows(definition, root), placements.read_seeds(GAME, root), GAME.table
	ids = placements.devices_by_key(definition)
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID, "status": f"validated and promoted to {GAME.definition.as_posix()}",
		"coordinate_convention": {"space": "playfield", "source_bounds": geometry["bounds"], "x": "x/1000; 0=left, 1=right", "y": "y/2000; 0=rear/backglass, 1=apron/player", "precision": "table objects six decimals, measurements three"},
		"table": {"path": (table.folder / table.filename).as_posix(), "sha256": table.sha256, "size": table.size, "transformation": geometry["transformation"]},
		"extraction": {"path": table.extraction.as_posix(), "manifest_algorithm": placements.MANIFEST_ALGORITHM, "manifest_sha256": table.manifest_sha256, "file_count": table.file_count, "byte_count": table.byte_count},
		"seeds": {GAME.geometry.as_posix(): GAME.geometry_sha256, GAME.register.as_posix(): GAME.register_sha256, CAMERAS.as_posix(): CAMERAS_SHA256, STABILITY.as_posix(): STABILITY_SHA256},
		"picture_folders": {directory.as_posix(): digest for _, directory, digest in GAME.picture_folders},
		"register": {"limit": seed["limit"], "read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
			"pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], "locator": seed["pages"][key]["locator"], "board": seed["pages"][key]["board"], **values}
				for key, values in measured["register"]["register"]["pages"].items()},
			"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(measured["register"]["positions"].items())}, "confirmed_by_the_drawing": measured["drawn"]},
		"cameras": {"limit": measured["camera_seed"]["limit"], "parts": measured["cameras"], "lenses": measured["lenses"], "read_by": measured["camera_seed"]["read_by"],
			"photos": {key: {"image": photo["image"]["path"], "sha256": photo["image"]["sha256"], "locator": photo["locator"], "controls": len(photo["controls"])} for key, photo in measured["camera_seed"]["photos"].items()}},
		"counts": dict(sorted(Counter(group for group, _ in PLAN).items())), "placement_count": len(placed), "where": dict(sorted(Counter(row["where"] for row in placed).items())), "placements": placed,
		"differences": {ids[key]["id"]: text for key, text in DIFFERENCES.items()},
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind] if d["spatial"]["status"] == "not_applicable"},
		"unresolved": [],
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts, where, drawn, cameras = data["counts"], data["where"], data["register"]["confirmed_by_the_drawing"], data["cameras"]
	def checks(part: dict[str, Any]) -> str:
		if "second_machine" in part:
			other = part["second_machine"]
			return f"a second machine has it at x {other['x']}, {other['apart']} away (mixed {other['mixed']}, worst {other['worst']}); located at y {part['located_y']} and {other['y']}"
		found = [f"the table's `{part['object']}` lies {part['offset']} away"] if "object" in part else []
		return "; ".join([*found, *([f"the manual's drawing marks it {part['drawing']} away"] if "drawing" in part else [])]) or "none of its own"
	return "\n".join(["# Riverboat Gambler (Williams 1990) spatial audit", "",
		f"{counts['switch']} switches, {counts['lamp']} lamps and {counts['solenoid']} coils and flashers have {data['placement_count']} placements: {where['playfield']} on the playfield, {where['above the playfield']} on parts above it and "
		f"{where['back panel']} on the upright back panel. Every one is `validated`. The JSON report lists each with its checks.", "", "## The playfield", "",
		"The frame is a picture of a bare printed board laid on the whole extent of the retained table, so a pixel divided by the picture's size is a table coordinate. Every photograph and drawing is fitted to it by a homography through parts visible in both. "
		f"A position is measured on one page and checked on others; generation fails when a check lies more than {data['register']['limit']} away. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than "
		f"{register.HOLD_OUT} left out of the fit, or when two boards' photographs extrapolate to it and pass a test over twice the distance.", "", data["register"]["read_by"]["method"], "", data["register"]["read_by"]["verification"], "",
		"| Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {page['locator']} | {page['board']} | {page['controls'] or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in data["register"]["pages"].items()), "",
		"## Switches under the ramps", "", "These rollovers have no slot in the board: their wires reach over it from brackets. Each keeps the coordinate of the retained table's trigger, and the manual's drawing, inside its own controls, shows the switch's wire there.", "",
		*(f"- `{item['object']}`: {', '.join(str(check['offset']) for check in item['checks'])} away." for item in drawn.values()), "",
		"## Parts above the playfield and on the back panel", "", "Cameras fitted to the printed artwork locate these parts from two or three photographs of one machine. *Mixed* is the largest move of a part over every mixture of the two readers' points and every lens the controls allow; "
		f"it has to stay within {cameras['limit']}. *Worst* moves all reads in the worst directions at once and is stated only. The back panel's parts are placed on its face, which the manual's drawings put at y 0.1, and count along the panel only: photographs of two machines, each with "
		f"cameras of its own, have to agree there within {PANEL_ALONG}. Parts named after a jet bumper's cap, and `lever-39`, only test the cameras.", "", *(text + "\n" for text in cameras["read_by"].values()), cameras["lenses"], "",
		"| Part | x | y | Height | Mixed | Worst | Checks |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
		*(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['mixed']} | {part['worst']} | {checks(part)} |" for name, part in cameras["parts"].items() if not (name.endswith(" ipdb") and name != "lever-39 ipdb")), "",
		"## What the positions stand for", "", *(f"- `{d}`: {p}." for d, p in dict.fromkeys((row["device_id"], row["projection"]) for row in data["placements"])), "",
		"## Extrapolated placements", "", *(f"- `{row['placement_id']}`: {placements.extrapolation_note(row['extrapolation'])}." for row in data["placements"] if "extrapolation" in row), "",
		"## Measured past the front edge", "", *(f"- `{row['placement_id']}`: measured at y {row['measured_y']}, recorded at 1." for row in data["placements"] if "measured_y" in row), "",
		"## Where a source differs", "", *(f"- `{device}`: {text}." for device, text in data["differences"].items()), ""])


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for photo in _seed(root, CAMERAS, CAMERAS_SHA256)["photos"].values():
			if placements.sha(review / photo["image"]["path"]) != photo["image"]["sha256"]:
				raise RuntimeError(f"photograph absent or changed: {photo['image']['path']}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write-cameras", action="store_true", help="compute the camera figures and write them")
	mode.add_argument("--check-cameras", action="store_true", help="compute the camera figures again and compare them")
	if parser.parse_args().write_cameras:
		write_json(ROOT / STABILITY, camera_figures())
	else:
		check_cameras()
		print("The camera figures match the camera seed.")


if __name__ == "__main__":
	main()

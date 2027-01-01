"""Banzai Run (1988) placements: two boards, each with a photo register of its own, and the parts above the lower one.

- The lower playfield's register has the table's playfield picture as its frame, so its positions are machine coordinates.
- The upper playfield's register has the upper board's own picture as its frame. ``on_machine`` carries a position over: the
  board stands upright at the rear edge and is as wide as the lower one, so a part keeps its fraction of the width, gets ``y`` 0, and
  its place up the board goes into the note and the report. ``banzai_run_upright`` checks this on photographs of two machines.
- Parts that stand on brackets or on the ramp above the lower playfield come from ``photo_cameras``.
"""
from __future__ import annotations

import functools
from collections import Counter
from pathlib import Path
from typing import Any, Callable

import banzai_run_upright as upright
import photo_camera_stability
import photo_cameras
import photo_register_placements as placements
import playfield_register as register
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.banzai-run.1988"
TABLE = "vpx-table.banzai-run.build-01"
MANUAL = "manual.williams.banzai-run.1988"
PHOTOS = "photos.banzai-run"
PHOTO_FOLDER = Path("banzai-run-1988/photographs")
PHOTO_MANIFEST = "d479b718b042968f8dfa0801c16e77a7ab9b5f73fb7d5393d28b8d64f1b69e75"
DRAWING_FOLDER = Path("banzai-run-1988/drawings")
DRAWING_MANIFEST = "eff1746874c85ed811ad5da9c41f2c1ba53e1f403d66e4df73408e7e6ba0cc4c"
CAMERAS = Path("tools/seeds/williams/banzai-run-1988-cameras.json")
CAMERAS_SHA256 = "426b179d9f6c579675b636f4a915086e46ba5448830ff006ca3f4fd31610c9d7"
UPRIGHT = Path("tools/seeds/williams/banzai-run-1988-upright.json")
UPRIGHT_SHA256 = "5cd7722c3f978d0681caecc6fc72a466290e688a73407f1ac0736caa56962080"

SOCKETS = tuple(f"socket-{n}" for n in (*range(1, 9), *range(10, 16), *range(17, 37)))
UPPER_SOCKETS = tuple(f"hole-{n}" for n in (2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 19, 20, 22, 23))
JETS = ("jet-left", "jet-upper-right", "jet-lower-right")
UP, CAM = "upper:", "camera:"
Plan = dict[placements.Key, tuple[str, ...]]

PLAN: Plan = {
	("switch", 2): ("tilt-leaf",), ("switch", 9): ("trough-left-end",), **{("switch", 9 + n): (f"trough-switch-{n}",) for n in (1, 2, 3)},
	("switch", 13): ("eject-rear-left",), ("switch", 14): ("lane-race",), ("switch", 15): ("lane-green",), ("switch", 16): ("lane-machine",), ("switch", 17): ("eject-center",),
	**{("switch", n): (f"Target_{n}",) for n in (18, 41, 45, 46)}, ("switch", 19): ("shooter-lane",), ("switch", 20): ("right-outlane",), ("switch", 21): (CAM + "spinner-left",),
	("switch", 22): (CAM + "spinner-right",), ("switch", 23): ("left-flipper-lane",), ("switch", 24): ("right-flipper-lane",), ("switch", 26): (CAM + "ramp-exit-rear",),
	**{("switch", 27 + n): (name,) for n, name in enumerate(JETS)}, ("switch", 30): ("left-kicker",), ("switch", 31): ("right-kicker",), ("switch", 32): ("left-outlane",),
	("switch", 33): (CAM + "ramp-entrance-gate",), ("switch", 35): (CAM + "ramp-exit-front",), ("switch", 36): ("ball-cannon",), ("switch", 37): ("captive-ball-slot",),
	**{("switch", n): (f"{CAM}target-{n}",) for n in (38, 39, 40)},
	("switch", 42): (UP + "target-42",), ("switch", 43): ("Target_43", UP + "slot-43"), ("switch", 44): ("Target_44", UP + "target-44"),
	("switch", 47): ("lap-left", UP + "slot-47"), ("switch", 48): ("lap-right-slot", UP + "slot-48"),
	("switch", 50): (UP + "post-hole",), ("switch", 51): (UP + "lifter-slot-foot",), ("switch", 53): (UP + "roll-under-53",), ("switch", 54): (UP + "roll-under-54",),
	**{("switch", n): (f"{UP}slot-{n}",) for n in (49, 52, 55, 56, 57, 58, 59, 60)}, ("switch", 61): (UP + "target-61",), ("switch", 62): (UP + "target-62",),
	("switch", 63): (UP + "lifter-switch-upper",), ("switch", 64): (UP + "ball-popper",),
	("solenoid", 1): ("trough-left-end",), ("solenoid", 2): ("trough-right-end",), ("solenoid", 3): (UP + "ball-popper",), ("solenoid", 4): ("ball-cannon",), ("solenoid", 5): (UP + "post-hole",),
	("solenoid", 6): (UP + "freestyle-kicker",), ("solenoid", 8): ("eject-center",), ("solenoid", 10): (*SOCKETS, *JETS), ("solenoid", 11): tuple(UP + name for name in UPPER_SOCKETS),
	("solenoid", 13): (UP + "lifter-slot-foot",), ("solenoid", 14): ("kickback-coil",), ("solenoid", 15): (UP + "lifter-slot-top",), ("solenoid", 16): ("eject-rear-left",),
	("solenoid", 17): ("jet-left",), ("solenoid", 18): ("left-kicker",), ("solenoid", 19): ("jet-upper-right",), ("solenoid", 20): ("right-kicker",), ("solenoid", 21): ("jet-lower-right",),
	("solenoid", 25): ("insert-13",), ("solenoid", 26): ("insert-22",), ("solenoid", 27): ("insert-8", CAM + "ramp-dome-1"), ("solenoid", 28): ("speedometer-insert", CAM + "ramp-dome-2"),
	("solenoid", 29): (CAM + "ramp-dome-3", UP + "hole-1"), ("solenoid", 30): (CAM + "ramp-dome-4", UP + "hole-5"),
	("solenoid", 31): ("tachometer-insert", CAM + "ramp-dome-5"), ("solenoid", 32): ("captive-ball-insert", CAM + "ramp-dome-6"),
	**{("lamp", n): (f"insert-{n}",) for n in (1, 2, 3, *range(5, 17), *range(33, 56), *range(57, 65))},
	**{("lamp", n): (f"insert-{n}", f"{UP}insert-{n + 48}") for n in range(17, 23)},
	**{("lamp", n): (f"insert-{n}a", f"insert-{n}b", f"{UP}insert-{n + 48}") for n in (23, 24)},
	**{("lamp", n): (f"insert-{n}", f"{UP}insert-{n}") for n in (37, 47, 48, 49, 50)},
	**{("lamp", n): (f"{UP}insert-{n}",) for n in (*range(25, 33), 56)},
}
_JET, _KICKER, _EJECT = "the middle of the jet bumper", "the slot of the slingshot's kicker arm", "the eject hole; its mechanism hangs below the playfield"
_FACE, _SLOT, _CAP = "the face of the standup target", "the slot of the rollover's wire", "the top of the red cap on the ramp's flange, whose bulb stands below it"
_ON_SLOT = "the slot of the standup target in the board"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 2): "the middle of the switch's long straight leaf, below the front left corner of the lower playfield",
	("switch", 9): "the left end of the ball trough's slot, over which the switch's lever reaches; the slot ends past the front edge of the table's picture",
	("switch", 10): "the end of the switch's long wire in the ball trough's slot, below the playfield",
	**{("switch", n): "the slot in the switch plate below the ball trough through which the switch's wire passes" for n in (11, 12)},
	**{("switch", n): _SLOT for n in (14, 15, 16, 19, 20, 23, 24, 32)}, **{("switch", n): _EJECT for n in (13, 17)}, **{("switch", n): _JET for n in (27, 28, 29)},
	**{("switch", n): _KICKER + "; the two leaf switches stand beside it" for n in (30, 31)}, **{("switch", n): _FACE for n in (18, 38, 39, 40, 41, 42, 45, 46, 61, 62)},
	("switch", 43): f"first {_FACE} on the lower playfield, then {_ON_SLOT} on the upper one", ("switch", 44): f"{_FACE}, first on the lower and then on the upper playfield",
	**{("switch", n): f"{_ON_SLOT}, first on the lower and then on the upper playfield" for n in (47, 48)}, **{("switch", n): _ON_SLOT for n in (37, 49, 55, 56, 57, 58, 60)},
	**{("switch", n): "the middle of the spinner's bracket; the switch sits at its end" for n in (21, 22)}, ("switch", 33): "the middle of the gate's bracket across the ramp's entrance",
	**{("switch", n): "the point where the switch's lever leaves its body, at the outer wall of the ramp along the left side" for n in (26, 35)},
	("switch", 36): "the slot of the ball cannon",
	("switch", 50): "the hole of the pop-up post, which keeps the switch closed while it is down; the switch itself is on the bracket behind the board",
	("switch", 51): "the foot of the lifter's slot, where the carrier closes the switch", **{("switch", n): "the slot of the switch's wire in the tunnel or mouse hole" for n in (52, 59)},
	**{("switch", n): "the middle of the swinging arm of the roll-under" for n in (53, 54)}, ("switch", 63): "the switch's lever at the lifter's slot, behind the board",
	("switch", 64): "midway between the two slots of the ball popper",
	("solenoid", 1): "the left end of the ball trough's slot, where the kicker strikes the drained ball; the slot ends past the front edge of the table's picture",
	("solenoid", 2): "the right end of the ball trough's slot, where the feeder throws the ball into the shooter lane; the coil hangs below the playfield",
	("solenoid", 3): "midway between the two slots of the ball popper; the coil is behind the board", ("solenoid", 4): "the slot of the ball cannon; the coil hangs below the playfield",
	("solenoid", 5): "the hole of the pop-up post; the coil is behind the board", ("solenoid", 6): "the slot of the kicker in the Freestyle area; the coil is behind the board",
	**{("solenoid", n): _EJECT for n in (8, 16)}, ("solenoid", 10): "first the thirty-four lamp sockets of the lower playfield, then the bulb in each jet bumper", ("solenoid", 11): "the eighteen lamp sockets of the upper playfield",
	("solenoid", 13): "the foot of the lifter's slot, where the magnet at the end of the carrier tube picks the ball up; the magnet travels with the carrier",
	("solenoid", 14): "the coil of the kickback at the foot of the left outlane, as the manual's two drawings outline it",
	("solenoid", 15): "the top of the slot along which the motor moves the carrier; the motor is behind the upper left part of the board",
	**{("solenoid", n): _JET for n in (17, 19, 21)}, **{("solenoid", n): _KICKER for n in (18, 20)},
	("solenoid", 25): "the insert of lamp 13, under which the flash bulb stands too", ("solenoid", 26): "the insert of lamp 22, under which the flash bulb stands too",
	("solenoid", 27): f"first the insert of lamp 8, under which the flash bulb stands too, then {_CAP}", ("solenoid", 28): f"first the speedometer's insert, then {_CAP}",
	**{("solenoid", n): f"first {_CAP}, then the socket on the upper playfield" for n in (29, 30)},
	("solenoid", 31): f"first the tachometer's insert, then {_CAP}", ("solenoid", 32): f"first the insert in front of the captive ball, then {_CAP}",
	**{key: "the insert; its bulb stands in a socket below it" + (
		", first on the lower and then on the upper playfield" if {name.startswith(UP) for name in names} == {True, False} else "") for key, names in PLAN.items() if key[0] == "lamp"},
}
ROLES = {("solenoid", n): "emitter" for n in (10, 11, *range(25, 33))}
# Where another source puts a part somewhat elsewhere: device -> what differs.
DIFFERENCES: dict[placements.Key, str] = {
	("solenoid", 4): "The manual's two drawings show the hole 0.023 farther to the rear",
	("solenoid", 28): "The manual's drawing puts the circle of the ramp flasher at (0.216, 0.196), 0.04 to the right and rear of the cap on the photographs of two machines",
	("solenoid", 15): "The drawing and a photograph of the prototype's rear show the motor itself left of the slot, at 0.12 of the board's width and 0.19 of its height",
	("switch", 2): "The weight on its other leaf swings; two photographs show it 0.025 apart",
	("switch", 9): "The manual's drawings mark the device at a small circle 0.04 in front of the slot's end",
	("switch", 26): "The manual's drawing puts its mark at (0.061, 0.292)", ("switch", 33): "The leader on the manual's drawing ends at (0.903, 0.454), right of the gate",
	("switch", 50): "The leader on the manual's drawing ends at the insert of lamp 71, 0.05 of the board's height above the hole",
	("switch", 51): "On one photograph of the prototype's rear the lower switch's lever stands 0.016 to the right and higher up the slot, 0.71 of the way down the board",
	("switch", 10): "The numbers 10, 11 and 12 on the manual's drawing run the other way than in its own list, which calls 10 the right one; the list fits the photographs",
}
FRAME = "a picture of a bare board that the table draws edge to edge"
_TABLE = placements.Table(source=TABLE, folder=Path("williams/banzai-run-1988/build-01-banzai-run-williams-1988"), filename="Banzai Run (Williams 1988).vpx",
	sha256="38812fc9b06d46aa57583733631156a82a27400370ebf1f338fc9c16dc88c1b1", size=112873472, manifest_sha256="7d4dd6d394cb029200164cff7e3040a66e49de564edf05c61b6917b168269deb",
	file_count=1436, byte_count=125449993, script_sha256="6467dd85efe0ebd4863802617b0923298d0150f6ea2d9cd46edc63fe8ed1c859")


def _game(title: str, path: str, digest: str, folders: tuple[tuple[str, Path, str], ...]) -> placements.Game:
	return placements.Game(
		machine_id=MACHINE_ID, title=title, driver="bnzai_l3", definition=Path("machines/author-ready/williams/banzai-run-1988.json"),
		geometry=Path("tools/seeds/williams/banzai-run-1988-geometry.json"), geometry_sha256="a2a596b8a2229aef692833c97973fcd51abd61a98227d4bd467adcfdf5d6ea27", register=Path(path), register_sha256=digest, table=_TABLE, frame_picture=FRAME,
		page_sources={"banzai-run-1988/photographs/": PHOTOS, "banzai-run-1988/drawings/": MANUAL, "build-01-banzai-run-williams-1988/extracted-vpxtool/": TABLE}, picture_folders=folders, plan={})


LOWER = _game("Banzai Run (Williams 1988), lower playfield", "tools/seeds/williams/banzai-run-1988-photo-register.json", "2a7ead3ff7f73628eb78b76c812c4cb713bb6df415c9444506f62f214c178118",
	(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", DRAWING_FOLDER, DRAWING_MANIFEST)))
UPPER = _game("Banzai Run (Williams 1988), upper playfield", "tools/seeds/williams/banzai-run-1988-upper-photo-register.json", "d1b71e2019f8dacd167218d5bdf8b27f995a4513e45e5922b3da3a57b9a6110e", ())


def _seed(root: Path, path: Path, digest: str) -> dict[str, Any]:
	if not (root / path).is_file() or placements.sha(root / path) != digest:
		raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / path)


def _frame_points(seed: dict[str, Any], names: set[str]) -> dict[str, tuple[float, float]]:
	"""Reads of a register's frame page as fractions of its picture."""
	page = next(page for page in seed["pages"].values() if page.get("frame") == "table")
	size = page["image"]["width"], page["image"]["height"]
	return {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in page["reads"].items() if name in names}


@functools.lru_cache(maxsize=4)
def measure(root: Path) -> dict[str, Any]:
	"""Every named position of both boards, with the evidence it rests on."""
	geometry, lower_seed = placements.read_seeds(LOWER, root)
	_, upper_seed = placements.read_seeds(UPPER, root)
	lower, upper = placements.positions(LOWER, root), placements.positions(UPPER, root)
	cameras, board = _seed(root, CAMERAS, CAMERAS_SHA256), _seed(root, UPRIGHT, UPRIGHT_SHA256)
	everything = set(next(page for page in lower_seed["pages"].values() if page.get("frame") == "table")["reads"])
	objects = {**_frame_points(lower_seed, everything), **{name: (item["x"], item["y"]) for group in ("objects", "meshes") for name, item in geometry[group].items()}}
	raised = photo_cameras.evaluate(cameras, objects)
	# A table object only checks the cameras; the recorded place, from which the moves count, is the cameras' own.
	own = {name: {k: v for k, v in part.items() if k != "object"} for name, part in cameras["parts"].items()}
	moves = photo_camera_stability.measure({**cameras, "parts": own}, objects, own)
	parts = {}
	for name, item in raised["parts"].items():
		if moves[name]["mixed"] > cameras["limit"]:
			raise RuntimeError(f"{name}: its two readings place it up to {moves[name]['mixed']} away")
		parts[name] = {**item, "mixed": moves[name]["mixed"], "worst": moves[name]["worst"]}
	upper_reads = next(page for page in upper_seed["pages"].values() if page.get("frame") == "table")["reads"]
	return {"lower": lower, "upper": upper, "cameras": {**raised, "parts": parts}, "camera_seed": cameras, "upright_seed": board,
		"upright": upright.evaluate(board, objects, _frame_points(upper_seed, set(upper_reads)))}


def on_machine(measured: dict[str, Any], name: str) -> dict[str, Any]:
	"""A planned position in machine coordinates with its status, sources and where it was measured."""
	if name.startswith(CAM):
		part, seed = measured["cameras"]["parts"][name[len(CAM):]], measured["camera_seed"]
		return {"board": "above the lower playfield", "x": part["x"], "y": part["y"], "status": "validated", "basis": "located by the cameras of several photographs", "sources": [TABLE, PHOTOS],
			"cameras": {key: part[key] for key in ("photos", "largest_pixels", "mixed", "worst", "offset") if key in part} | {"limit": seed["limit"]}}
	if name.startswith(UP):
		item = measured["upper"]["positions"][name[len(UP):]]
		x = round(upright.board_x(measured["upright_seed"], item["x"]), 3)
		return {"board": "upper playfield", "x": x, "y": 0.0, "down_the_board": round(item["y"], 3), "status": item["status"], "basis": "measured on the upright upper playfield",
			"sources": [*item["sources"], *([] if PHOTOS in item["sources"] else [PHOTOS])], "checks": item["checks"], **({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})}
	item = measured["lower"]["positions"][name]
	out = {"board": "lower playfield", "x": item["x"], "y": item["y"], "status": item["status"], "basis": item["basis"], "sources": item["sources"], "checks": item["checks"],
		**({"extrapolation": item["extrapolation"]} if "extrapolation" in item else {})}
	if not 0 <= out["y"] <= 1:
		out.update(measured_y=out["y"], y=min(1.0, max(0.0, out["y"])))
	return out


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	measured, devices, out = measure(root), placements.devices_by_key(definition), []
	for (group, address), names in sorted(PLAN.items()):
		if not names or len(set(names)) != len(names):
			raise RuntimeError(f"{group} {address}: the plan names no position, or one twice")
		for number, name in enumerate(names, 1):
			place, device_id, role = on_machine(measured, name), devices[group, address]["id"], ROLES.get((group, address), placements.ROLES[group])
			out.append({"group": group, "address": address, "device_id": device_id, "placement_id": f"{device_id}.{role}.{number}", "position": name, "role": role,
				"source_refs": place.pop("sources"), **place, "projection": PROJECTIONS[group, address]})
	return out


def _upper_note(items: list[dict[str, Any]], alone: bool) -> str:
	if len(items) > 2:
		return "All of them are on the upright upper playfield and have y 0; the spatial report gives how far down that board each is."
	where = " and ".join(f"{item['down_the_board']}" for item in items)
	return f"{'It is' if alone else 'The last placement is'} on the upright upper playfield, which stands at the rear edge, so its y is 0; it is {where} of the way down that board."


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
		if above := [row for row in items if row["board"] == "upper playfield"]:
			notes.append(_upper_note(above, len(above) == len(items)))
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
	definition["machine"]["playfield"] = {"width": 1024.0, "height": 2260.0, "units": "vpx", "provenance": {"status": "validated", "source_refs": [TABLE]}}
	return definition


def _register(game: placements.Game, root: Path, known: dict[str, Any]) -> dict[str, Any]:
	_, seed = placements.read_seeds(game, root)
	return {"limit": seed["limit"], "read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
		"pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], "locator": seed["pages"][key]["locator"], "board": seed["pages"][key]["board"], **values}
			for key, values in known["register"]["pages"].items()},
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())}}


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	measured, placed, geometry = measure(root), rows(definition, root), placements.read_seeds(LOWER, root)[0]
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID, "status": f"validated and promoted to {LOWER.definition.as_posix()}",
		"coordinate_convention": {"space": "playfield", "source_bounds": geometry["bounds"], "x": "x/1024; 0=left, 1=right", "y": "y/2260; 0=rear/backglass, 1=apron/player; 0 for every part of the upright upper playfield",
			"precision": "table objects six decimals, measurements three"},
		"table": {"path": (_TABLE.folder / _TABLE.filename).as_posix(), "sha256": _TABLE.sha256, "size": _TABLE.size, "transformation": geometry["transformation"], "mesh_transformation": geometry["mesh_transformation"]},
		"extraction": {"path": _TABLE.extraction.as_posix(), "manifest_algorithm": placements.MANIFEST_ALGORITHM, "manifest_sha256": _TABLE.manifest_sha256, "file_count": _TABLE.file_count, "byte_count": _TABLE.byte_count},
		"seeds": {LOWER.geometry.as_posix(): LOWER.geometry_sha256, LOWER.register.as_posix(): LOWER.register_sha256, UPPER.register.as_posix(): UPPER.register_sha256, CAMERAS.as_posix(): CAMERAS_SHA256, UPRIGHT.as_posix(): UPRIGHT_SHA256},
		"picture_folders": {PHOTO_FOLDER.as_posix(): PHOTO_MANIFEST, DRAWING_FOLDER.as_posix(): DRAWING_MANIFEST},
		"lower_register": _register(LOWER, root, measured["lower"]), "upper_register": _register(UPPER, root, measured["upper"]),
		"cameras": {**measured["cameras"], "read_by": measured["camera_seed"]["read_by"]}, "upright_board": {**measured["upright"], "read_by": measured["upright_seed"]["read_by"]},
		"counts": dict(sorted(Counter(group for group, _ in PLAN).items())), "placement_count": len(placed), "boards": dict(sorted(Counter(row["board"] for row in placed).items())), "placements": placed,
		"differences": {placements.devices_by_key(definition)[key]["id"]: text for key, text in DIFFERENCES.items()},
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind] if d["spatial"]["status"] == "not_applicable"},
		"unresolved": [],
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts, boards, front = data["counts"], data["boards"], data["upright_board"]["photos"]
	first, second = front["prototype-front"], front["production-before"]
	lines = ["# Banzai Run (Williams 1988) spatial audit", "",
		f"{counts['switch']} switches, {counts['lamp']} lamps and {counts['solenoid']} coils and flashers have {data['placement_count']} placements: {boards['lower playfield']} on the lower playfield, "
		f"{boards['above the lower playfield']} on parts that stand above it and {boards['upper playfield']} on the upright upper playfield. Every one is `validated`. The JSON report lists each with its checks.", "",
		"## The lower playfield", "",
		"The frame is the retained table's picture of the lower playfield, " + FRAME + ", so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through "
		f"parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than {data['lower_register']['limit']} away. A table object supplies a coordinate only when the register confirms it. "
		f"A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than {register.HOLD_OUT} left out of the fit, or when two boards' photographs extrapolate to it and pass a test over twice the distance.",
		"", data["lower_register"]["read_by"]["method"], "", data["lower_register"]["read_by"]["verification"], ""]
	head = ["| Page | Picture | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	def pages(item: dict[str, Any]) -> list[str]:
		return [f"| `{key}` | {page['locator']} | {page['controls'] or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in item["pages"].items()]
	lines += [*head, *pages(data["lower_register"]), "", "## The upper playfield", "",
		"The upper playfield is a second board that stands upright at the rear of the lower one. It has a register of its own, with a picture of the bare upper board as the frame and the same rules.", "", data["upper_register"]["read_by"]["method"], "", *head, *pages(data["upper_register"]), "",
		"One coordinate space holds both boards, so the upper one is projected on to the lower: `x` is the part's fraction of the upper board's own width and `y` is 0, the rear edge. How far down the board a part is, as a share of the board's height from its top edge, is in the table below and in the device's note. "
		"Two machines show that the widths match. On a photograph of the prototype with "
		f"{first['lower_reads']} known parts of the lower and {first['upper_reads']} of the upper board, the ends of the upper board's foot lie {first['foot']['left']} and {first['foot']['right']} from the lower board's edges and no part of the upper board is more than {abs(first['largest_offset']['x'])} from its place. "
		f"On a photograph of a production machine the ends of the foot lie {second['foot']['left']} and {second['foot']['right']} away. That picture shows only {second['lower_reads']} known parts of the lower board, one of which decides how upright the upper one comes out: its top corner lies {abs(second['largest_offset']['x'])} off with it and less than 0.01 without it, so only the foot counts there. "
		"The board's foot stands about 0.04 of the playfield's length in front of the rear edge, and the board leans back.", "", data["upright_board"]["read_by"]["focal"], "",
		"| Placement | x | Down the board |", "| --- | ---: | ---: |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['down_the_board']} |" for row in data["placements"] if row["board"] == "upper playfield"), "",
		"## Parts above the lower playfield", "",
		"Spinners, the ramp's flashers, gate and switches, and three standup targets cannot be placed by a flat fit. Cameras fitted to inserts of the lower playfield place them from two or three photographs of two machines. "
		"Table objects that show the same part check the cameras. *Mixed* is the largest move of the part over every mixture of two independent readings and every lens tried, and has to stay within "
		f"{data['cameras']['limit']}; *worst* moves all reads in the worst directions at once.", "", data["cameras"]["read_by"]["method"], "", data["cameras"]["read_by"]["focal"], "",
		"| Part | x | y | Photographs | Mixed | Worst | Table object |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
		*(f"| {name} | {part['x']} | {part['y']} | {part['photos']} | {part['mixed']} | {part['worst']} | {part['object'] + ', ' + str(part['offset']) + ' away' if 'object' in part else '-'} |" for name, part in data["cameras"]["parts"].items()), "",
		"## What the positions stand for", "", *(f"- `{d}`: {p}." for d, p in dict.fromkeys((row["device_id"], row["projection"]) for row in data["placements"])), "",
		"## Extrapolated placements", "", *(f"- `{row['placement_id']}`: {placements.extrapolation_note(row['extrapolation'])}." for row in data["placements"] if "extrapolation" in row), "",
		"## Measured past the front edge", "", *(f"- `{row['placement_id']}`: measured at y {row['measured_y']}, recorded at 1." for row in data["placements"] if "measured_y" in row), "",
		"## Where a source differs", "", *(f"- `{device}`: {text}." for device, text in data["differences"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(LOWER, root, configured_root)
	placements.verify_external(UPPER, root, configured_root)
	review, vpx = configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT"), configured_root("PINMAME_VPX_SOURCES_ROOT")
	measured = measure(root)
	if review is not None:
		for photo in (*measured["camera_seed"]["photos"].values(), *measured["upright_seed"]["photos"].values()):
			if placements.sha(review / photo["image"]["path"]) != photo["image"]["sha256"]:
				raise RuntimeError(f"photograph absent or changed: {photo['image']['path']}")
	if vpx is not None:
		for name, item in placements.read_seeds(LOWER, root)[0]["meshes"].items():
			mesh, settings = _TABLE.extraction / item["file"], _TABLE.extraction / item["settings"]
			if placements.sha(vpx / settings) != item["settings_sha256"]:
				raise RuntimeError(f"table object changed: {name}")
			# The pruned extraction keeps the settings only; the full one is checked through its manifest.
			if not (vpx / mesh).is_file():
				continue
			(value,) = load_json(vpx / settings).values()
			points = [[float(number) for number in line.split()[1:4]] for line in (vpx / mesh).read_text(encoding="ascii").splitlines() if line.startswith("v ")]
			middle = [(min(axis) + max(axis)) / 2 for axis in zip(*points)]
			x, y = -middle[0] * value["size"]["x"], -middle[2] * value["size"]["y"]
			if placements.sha(vpx / mesh) != item["file_sha256"] or (round(x, 4), round(y, 4)) != (item["raw_x"], item["raw_y"]) or (round(x / 1024, 6), round(y / 2260, 6)) != (item["x"], item["y"]):
				raise RuntimeError(f"table mesh disagrees with the seed: {name}")

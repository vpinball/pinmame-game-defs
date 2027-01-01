"""Gilligan's Island (1991) placements: the photo register over the table's playfield picture, cameras for the raised parts, and the factory drawings."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "bally.gilligan-s-island.1991"
TABLE = "vpx-table.gilligan-s-island.modulated-flashers-1.1"
PHOTOS = "photos.gilligan-s-island.owners"
IPDB_PHOTO = "photo.gilligan-s-island.blank-playfield"
MANUAL = "manual.bally.gilligan-s-island.1991"
REVIEW = Path("gilligan-s-island-1991")
PHOTO_MANIFEST = "b2a60298b6b7f0a0dfac0ec4ae7f7ff1a788214ad0eb13982b1307c22c022f39"
IPDB_MANIFEST = "93c22fb4f274bc5ed66d4aeb06c60a5d0afddcbf5f1673e685faeef2ba99e716"
DRAWINGS_MANIFEST = "ff19f8b48471cb2b51f38ec2e4584422a8d3708e35d9d4d2773d02ae298bf66c"
CAMERAS = Path("tools/seeds/bally/gilligan-s-island-1991-photo-cameras.json")
CAMERAS_SHA = "23a479d7fc7bf2b5d4237cdbcf863979e29fd09d3aff29046e81d9f94001c15b"

FRAME_PAGE = "playfield-picture"
LANES = (25, 26, 27, 28, 31, 63, 64, 65, 68, 75, 78, 83, 84)
TARGETS = (35, 36, 37, 38, 46, 47, 48, *range(51, 57))
JETS = {"left": (41, 13), "right": (42, 14), "bottom": (43, 15)}
INSERTS = (*range(11, 19), *range(21, 29), *range(31, 39), *range(41, 49), *range(51, 59), *range(61, 69), *range(71, 75), 76, 77)
HOLE_FLASHERS = (12, 18, 19, 20, 21, 25)
# The playfield sockets of the three general illumination strings: public address -> position names.
ILLUMINATION = {1: tuple(f"gi-2-{n:02d}" for n in range(1, 7)), 2: tuple(f"gi-3-{n:02d}" for n in range(1, 19)),
	4: (*(f"gi-5-{n:02d}" for n in range(1, 9)), "jet-left", "jet-right", "jet-bottom")}
ILLUMINATION_NOTES = {1: "each socket stands in its own round hole, numbered from the rear", 2: "each socket stands in its own round hole, numbered from the rear",
	4: "eight sockets in round holes of their own, numbered from the rear, then the sockets in the left, right and bottom jet bumper"}

# Raised devices that photographs of assembled machines show: address -> part of the camera seed, fewest photographs.
RAISED: dict[placements.Key, tuple[str, int]] = {("switch", 72): ("gate-plate-72", 4), ("switch", 73): ("plate-73", 4), ("switch", 74): ("plate-74", 4), ("solenoid", 17): ("dome-17", 3)}
# The same parts on the switch drawing.
DRAWN = {f"drawn:switch-{n}": ("switch-drawing", f"gate-plate-{n}") for n in (72, 73, 74)}
# The second head flasher stands behind the face, where no photograph shows it: the table's light and the drawn number.
HEAD_FLASHER = (("solenoid", 22), "F122")

# A device's number on its factory drawing stands beside the part. Reach, then the numbers that stand farther away.
NUMBER_REACH = 0.07
NUMBER_PAGES = {"switch": "switch-drawing", "solenoid": "solenoid-drawing", "lamp": "lamp-drawing"}
_APRON = "printed in the blank apron, which hides the trough"
FAR_NUMBERS: dict[placements.Key, str] = {("solenoid", 3): _APRON, ("solenoid", 10): _APRON, ("switch", 16): _APRON, ("switch", 17): _APRON}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"trough-{n}" for n in (16, 17, 18)}
	plan.update({("switch", n): f"lane-{n}" for n in LANES} | {("switch", n): f"target-{n}" for n in TARGETS})
	plan.update({("switch", 32): "leaf-32", ("switch", 33): "lock-stem", ("switch", 44): ("sling-44-rear", "sling-44-front"), ("switch", 45): ("sling-45-rear", "sling-45-front"),
		("switch", 57): "ramp-target", ("switch", 58): "leaf-58", ("switch", 61): ("island-entry-rear", "island-entry-front"), ("switch", 62): "ramp-slot", ("switch", 66): "popper",
		("switch", 67): "eject", ("switch", 71): "drop-hole", ("switch", 76): "lock-window", ("switch", 77): "opto-place"})
	for side, (switch, coil) in JETS.items():
		plan.update({("switch", switch): f"jet-{side}", ("solenoid", coil): f"jet-{side}"})
	plan.update({("solenoid", 1): "lock-box", ("solenoid", 2): "lock-window", ("solenoid", 3): "trough-low", ("solenoid", 4): "popper", ("solenoid", 5): "sling-arm-right", ("solenoid", 6): "sling-arm-left",
		("solenoid", 8): "kickback-pocket", ("solenoid", 9): "motor-opening", ("solenoid", 10): "trough-high", ("solenoid", 11): "lock-window", ("solenoid", 16): "eject",
		("solenoid", 23): "ramp-slot", ("solenoid", 24): "ramp-slot", ("solenoid", 26): "insert-56"})
	plan.update({("solenoid", n): f"flasher-{n}" for n in HOLE_FLASHERS})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	return plan


_JET = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the playfield"
_LOCK = "the window in the playfield below the island's edge, through which the locking pin rises into the ring under the island"
_RAMP = "the slot through which the lifting crank reaches the jungle run ramp"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 16): "the end of the switch's actuator wire, which lies along the slot of the ball trough, read from below; the ball that presses it rests a little farther left",
	("switch", 17): "the end of the switch's actuator wire in the slot of the ball trough, next to the ball release, read from below",
	("switch", 18): "the tip of the switch's lever at the lower left end of the ball trough, read from below",
	**{("switch", n): "the slot of the rollover" for n in LANES}, ("switch", 33): "the slot of the rollover in front of the left lock's kicker",
	**{("switch", n): "the standup target's share of the slot in the playfield" for n in TARGETS}, ("switch", 57): "the slot of the standup target behind the raised ramp",
	**{("switch", n): "the leaf switch's hole behind its rubber" for n in (32, 58)},
	**{("switch", n): "the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first" for n in (44, 45)},
	**{("switch", switch): _JET for switch, _ in JETS.values()},
	("switch", 61): "the two rollovers at the island's entrance, the rear one first",
	("switch", 62): f"{_RAMP}; the microswitch is part of the same assembly below the playfield",
	("switch", 66): "the popper's hole", ("switch", 67): "the eject hole, over which the switch's lever ends", ("switch", 71): "the big hole at the left rear corner, in which the ball falls past the switch",
	("switch", 72): "the middle of the bracket of the one-way gate behind the island's rear exit, whose wire works the switch", ("switch", 73): "the switch plate at the island's right front exit",
	("switch", 74): "the switch plate at the island's left front exit",
	("switch", 76): f"{_LOCK}; the microswitch is part of the lock below the playfield", ("switch", 77): "the optical switch beside the island's shaft, through which the notched rim of the hub below the island runs",
	("solenoid", 1): "the kicker at the front end of the left lock lane", ("solenoid", 2): _LOCK, ("solenoid", 11): f"{_LOCK}; this is the second winding of the same coil",
	("solenoid", 3): "the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield",
	("solenoid", 4): "the popper's hole; the coil hangs below it", ("solenoid", 5): _SLING, ("solenoid", 6): _SLING, ("solenoid", 8): "the pocket of the kickback at the lower end of the left outlane",
	("solenoid", 9): "the opening in the playfield through which the motor turns the island", ("solenoid", 16): "the eject hole; the coil hangs below it",
	("solenoid", 10): "the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield",
	**{("solenoid", coil): _JET for _, coil in JETS.values()}, ("solenoid", 23): _RAMP, ("solenoid", 24): _RAMP,
	**{("solenoid", n): "the hole in which the bulb stands" for n in HOLE_FLASHERS},
	("solenoid", 17): "the red dome at the left rear corner, above the big hole",
	("solenoid", 22): "the bulb behind Kona's face, where the table has its light; the factory drawing prints the number there",
	("solenoid", 26): "the Treasure insert, which the bulb lights from below beside the lamp 56",
	**{("lamp", n): "the insert; its bulb stands below it" for n in INSERTS},
}

EMITTERS = (*HOLE_FLASHERS, 17, 22, 26)
GAME = placements.Game(
	machine_id=MACHINE_ID, title="Gilligan's Island (Bally 1991)", driver="gi_l9", definition=Path("machines/author-ready/bally/gilligan-s-island-1991.json"),
	geometry=Path("tools/seeds/bally/gilligan-s-island-1991-geometry.json"), geometry_sha256="2fb8b272228afc1db5a6bc7787f56c94a6adedeca202b3fb9ed52c119db0eb93",
	register=Path("tools/seeds/bally/gilligan-s-island-1991-photo-register.json"), register_sha256="27bb715fefc0631a59dc7a53b9fd0edaadee05b834345574b550af4f1b2bf914",
	table=placements.Table(source=TABLE, folder=Path("bally/gilligan-s-island-1991/build-01-modulated-flashers-1.1"), filename="Gilligan's Island  (Bally 1991)_Modulated Flashers.vpx",
		sha256="67091939758eea04fdc5e11c1d8c3ec172a3f00cd078e2e3eaf4814758b71150", size=73588736, manifest_sha256="e27d89612d3348c7cc54d20ac7f012d15b9ba0b96e50d7f72e5a8dfc33a9a0a3",
		file_count=1286, byte_count=139873082, script_sha256="9545ea02abb50f7cb0ba9ac908c57461ff6cffd6aa940595f95b3116e1bc5126"),
	frame_picture="a cleaned picture of a bare board that the table draws edge to edge",
	page_sources={"gilligan-s-island-1991/build-01-modulated-flashers-1.1/extracted-vpxtool/": TABLE, "gilligan-s-island-1991/ipdb/": IPDB_PHOTO, "gilligan-s-island-1991/drawings/": MANUAL,
		"gilligan-s-island-1991/photographs/": PHOTOS},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "photographs", PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "ipdb", IPDB_MANIFEST),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "drawings", DRAWINGS_MANIFEST)),
	plan=_plan(), projections=PROJECTIONS, roles={("solenoid", n): "emitter" for n in EMITTERS}, role_ids=True, id_separator=".")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}
GI_GROUP = "pinmame.output.gi"


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _frame(seed: dict[str, Any]) -> dict[str, register.Point]:
	page = seed["pages"][FRAME_PAGE]
	return {name: (read["pixel"][0] / page["image"]["width"], read["pixel"][1] / page["image"]["height"]) for name, read in page["reads"].items()}


def carried(root: Path) -> dict[str, dict[str, register.Point]]:
	"""Every read of the three factory drawings, carried onto the frame by the same controls that the register uses."""
	_, seed = placements.read_seeds(GAME, root)
	frame, out = _frame(seed), {}
	for name in NUMBER_PAGES.values():
		page = seed["pages"][name]
		width, height = page["image"]["width"], page["image"]["height"]
		matrix = register.homography([((c["pixel"][0] / width, c["pixel"][1] / height), frame[c["read"]]) for c in page["controls"]])
		out[name] = {key: register.project(matrix, (read["pixel"][0] / width, read["pixel"][1] / height)) for key, read in page["reads"].items()}
	return out


def drawn(root: Path) -> dict[str, register.Point]:
	reads = carried(root)
	return {name: reads[page][read] for name, (page, read) in DRAWN.items()}


def located(root: Path) -> dict[str, Any]:
	"""The raised parts, seen by cameras that are fitted to the inserts of the playfield picture and checked on the switch drawing."""
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	return cameras.evaluate(camera_seed(root), _frame(seed) | objects | drawn(root))


def own_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""Every placement that the shared register plan cannot express: the raised parts, the second head flasher and the illumination strings."""
	known, seen = placements.positions(GAME, root)["positions"], located(root)["parts"]
	devices, rows = placements.devices_by_key(definition), []

	def add(key: placements.Key, device: str, role: str, number: int, point: register.Point, basis: str, sources: list[str], projection: str) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "role": role, "x": round(point[0], 3), "y": round(point[1], 3),
			"status": "validated", "basis": basis, "projection": projection, "source_refs": sources})

	for key, (part, fewest) in sorted(RAISED.items()):
		if seen[part]["photos"] < fewest or "offset" not in seen[part]:
			raise RuntimeError(f"{part}: too few photographs or no check")
		add(key, devices[key]["id"], "emitter" if key[0] == "solenoid" else placements.ROLES[key[0]], 1, (seen[part]["x"], seen[part]["y"]), f"cameras, part {part}", [TABLE, MANUAL, PHOTOS], PROJECTIONS[key])
	key, name = HEAD_FLASHER
	light = placements.read_seeds(GAME, root)[0]["objects"][name]
	add(key, devices[key]["id"], "emitter", 1, (light["x"], light["y"]), f"table light {name}, checked by the drawn number", [TABLE, MANUAL], PROJECTIONS[key])
	strings = {d["binding"]["device"]: d["id"] for d in definition["outputs"] if d["binding"]["group"] == GI_GROUP}
	for address, names in ILLUMINATION.items():
		for number, name in enumerate(names, 1):
			position = known[name]
			if position["status"] != "validated":
				raise RuntimeError(f"{name}: not validated")
			add(("gi", address), strings[address], "emitter", number, (position["x"], position["y"]), f"register, position {name}", position["sources"], ILLUMINATION_NOTES[address])
	return rows


def numbers(definition: dict[str, Any], root: Path) -> dict[placements.Key, float]:
	"""How far each device's number on the factory drawing stands from the device. A number out of reach has to be a known one."""
	reads, out = carried(root), {}
	for key, device in placements.devices_by_key(definition).items():
		marks = reads.get(NUMBER_PAGES.get(key[0], ""), {})
		found = [marks[name] for name in (f"mark-{key[1]}", f"mark-{key[1]}-2") if name in marks]
		if not found or not device["spatial"].get("placements"):
			continue
		out[key] = round(max(min(math.dist(mark, (p["x"], p["y"])) for p in device["spatial"]["placements"]) for mark in found), 4)
	far = {key for key, distance in out.items() if distance > NUMBER_REACH}
	if far != set(FAR_NUMBERS) or HEAD_FLASHER[0] not in out:
		raise RuntimeError(f"drawn numbers away from their devices: {sorted(far ^ set(FAR_NUMBERS))}")
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {device["id"]: device for device in definition["inputs"] + definition["outputs"]}
	for row in own_rows(definition, root):
		device = devices[row["device_id"]]
		if "spatial" not in device:
			device["spatial"] = {"status": "validated", "placements": []}
			device["physical"]["notes"] += f" Position: {row['projection']}."
		device["spatial"]["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
	result = placements.apply(GAME, definition, root)
	numbers(definition, root)
	return result


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, seen, rows = placements.report(GAME, definition, root), camera_seed(root), located(root), own_rows(definition, root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "parts": seen["parts"], "not_used": seed["not_used"],
		"drawn_places": {name: {"x": round(x, 3), "y": round(y, 3)} for name, (x, y) in sorted(drawn(root).items())},
		"placements": [row for row in rows if row["group"] != "gi"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in seen["photos"].items()}}
	data["illumination"] = [row for row in rows if row["group"] == "gi"]
	data["drawn_numbers"] = {"reach": NUMBER_REACH, "offsets": {f"{group} {address}": distance for (group, address), distance in sorted(numbers(definition, root).items())},
		"out_of_reach": {f"{group} {address}": reason for (group, address), reason in sorted(FAR_NUMBERS.items())}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, lights, marks = data["raised"], data["illumination"], data["drawn_numbers"]
	strings = {device: [row for row in lights if row["device_id"] == device] for device in dict.fromkeys(row["device_id"] for row in lights)}
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['placements'])} more devices stand above the playfield. A camera is fitted to the flat inserts that each photograph shows, and a part is the point that all its photographs agree on. "
		f"The switch drawing, or for the dome the table's light, gives the same part a place of its own, which has to lie within {raised['limit']}. "
		"No photograph shows the bulb behind Kona's face. It takes the place of the table's light, and the factory drawing prints its number there. All are `validated`.", "",
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Photographs | Checked against | Offset |", "| --- | ---: | ---: | ---: | --- | ---: |",
		*(f"| {name} | {p['x']} | {p['y']} | {p['photos']} | {p.get('object', '-')} | {p.get('offset', '-')} |" for name, p in raised["parts"].items()), "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}), {p['basis']}: {p['projection']}." for p in raised["placements"]), "",
		*(f"Not used: {name}: {reason}." for name, reason in raised["not_used"].items()), "", "## Drawn numbers", "",
		f"The three factory drawings print {len(marks['offsets'])} device numbers beside their parts. Carried onto the playfield, each stands within {marks['reach']} of its device"
		+ (", except: " + "; ".join(f"{key} at {marks['offsets'][key]}, {reason}" for key, reason in marks["out_of_reach"].items()) if marks["out_of_reach"] else "") + ".", "",
		"## General illumination", "",
		"Every position is the register's, seen on the table's picture and on the unused playfield. The manual names the three strings bottom, middle and top. On the undersides orange feeds end at the first group and yellow ones at the second; the third is the rest at the rear, where no feed could be followed. The retained table groups the first and the third string the same way.", "",
		*(f"- `{device}`, {rows[0]['projection']}: " + ", ".join(f"({row['x']}, {row['y']})" for row in rows) + "." for device, rows in strings.items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

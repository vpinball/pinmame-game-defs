"""Space Shuttle (1984) placements: the photo register over the table's playfield picture, and cameras for the raised parts."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "williams.space-shuttle.1984"
TABLE = "vpx-table.space-shuttle.bord"
PHOTOS = "photos.space-shuttle.owners"
PHOTO_FOLDER = Path("space-shuttle-1984/owner-photographs")
PHOTO_MANIFEST = "751d819f2d5d4215e6c8af6450d88fb5dee634dd8fca63e1e6f651c38ec68953"
CAMERAS = Path("tools/seeds/williams/space-shuttle-1984-photo-cameras.json")
CAMERAS_SHA = "9cb130f9e8d6b47d35fd3ebac89f152f02164e7c6510c32c060944dccfda8e9e"

INSERTS = (*range(8, 15), *range(16, 25), *range(28, 38), *range(42, 49), *range(50, 65))
ROLLOVERS = (13, 14, 15, 28, 29, 30, 31)
LEAF_SWITCHES = (42, 43, 44, 46, 47, 48)
TARGETS = {17: "target-left-3", 18: "target-left-2", 19: "target-left-1", 21: "target-right-1", 22: "target-right-2", 23: "target-right-3"}
BUMPERS = {25: "bumper-left", 26: "bumper-right", 27: "bumper-lower"}
# The playfield sockets on the relay's strings: the 25 round lamp holes and the two outer holes at each slingshot.
ILLUMINATION = (*(f"gi-g{n:02d}" for n in range(1, 26)), "gi-sl-1", "gi-sl-4", "gi-sr-1", "gi-sr-4")
# Raised devices: address -> part of the camera seed.
RAISED: dict[placements.Key, str] = {("switch", 32): "ramp-upper-bracket", ("switch", 33): "drop-target-1", ("switch", 34): "drop-target-2", ("switch", 35): "drop-target-3",
	("switch", 38): "ramp-target", ("switch", 45): "ramp-lower-gate", ("solenoid", 6): "drop-target-2"}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"slot-{n}" for n in ROLLOVERS}
	plan.update({("switch", n): f"leaf-hole-{n}" for n in LEAF_SWITCHES})
	plan.update({("switch", n): name for n, name in (TARGETS | BUMPERS).items()})
	plan.update({("switch", 9): "outhole-lever", ("switch", 10): "trough-10", ("switch", 11): "trough-11", ("switch", 12): "trough-12", ("switch", 16): "eject-left",
		("switch", 20): "t-slot", ("switch", 24): "eject-right", ("switch", 36): "shooter-slot", ("switch", 37): "spinner-hole", ("switch", 39): "left-kicker",
		("switch", 40): "right-kicker", ("switch", 41): "lane-change", ("switch", 49): "playfield-tilt"})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 2): "ball-release", ("solenoid", 3): "eject-left", ("solenoid", 4): "eject-right", ("solenoid", 5): "t-slot",
		("solenoid", 7): "post", ("solenoid", 8): "post", ("solenoid", 9): ("space-socket-rear", "space-socket-front"), ("solenoid", 10): ("shuttle-socket-rear", "shuttle-socket-front"),
		("solenoid", 11): ILLUMINATION, ("solenoid", 13): "outlane-gate", ("solenoid", 17): "left-kicker", ("solenoid", 18): "right-kicker",
		("solenoid", 19): "bumper-left", ("solenoid", 20): "bumper-lower", ("solenoid", 21): "bumper-right"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan.update({("lamp", n): name for n, name in BUMPERS.items()})
	plan.update({("lamp", 7): ("post-socket-left", "post-socket-right"), ("lamp", 15): ("insert-15-left", "insert-15-right"), ("lamp", 41): ("insert-41-left", "insert-41-right"),
		("lamp", 49): ("stop-socket-rear", "stop-socket-front")})
	return plan


_BUMPER = "the jet bumper's centre, the printed ring on the playfield"
_KICKER = "the slot of the kicker arm in the playfield"
_EJECT = "the eject hole; the coil and its switch hang below it"
_POST = "the hole of the post between the flippers, which both post coils move; the coils hang below it"
_DROP = "the top edge of the drop target; the contact that reads it is on the target bank below the playfield"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 9): "the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot",
	**{("switch", n): "the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield" for n in (10, 11, 12)},
	**{("switch", n): "the slot of the rollover" for n in (*ROLLOVERS, 36)},
	**{("switch", n): "the eject hole, over which the switch's lever ends" for n in (16, 24)},
	**{("switch", n): "the standup target where it meets the playfield; its leaf switch stands behind it in the same slot" for n in TARGETS},
	("switch", 20): "the slot of the single drop target",
	**{("switch", n): _BUMPER for n in BUMPERS},
	("switch", 32): "the middle between the two screws of the metal bracket that spans the ramp; the leaf switch and its wire gate hang from it",
	**{("switch", n): _DROP for n in (33, 34, 35)},
	("switch", 37): "the hole in which the spinner's crank meets the tip of the long leaf switch below the playfield; the spinner itself stands to the right of it",
	("switch", 38): "the centre of the bull's-eye target",
	**{("switch", n): _KICKER + "; its leaf switches stand in the round holes in front of it and behind it" for n in (39, 40)},
	("switch", 41): "the clamped block of the leaf switch below the playfield, beside the right flipper's coil",
	**{("switch", n): "the hole in which the leaf switch's blade stands behind the rubber" for n in LEAF_SWITCHES},
	("switch", 45): "the middle of the wire gate's axle in the toy shuttle's nose; the microswitch that the gate works is screwed into the shuttle's underside",
	("switch", 49): "the middle between the two screws of the switch's bracket below the playfield; its long leaf points to the front",
	("solenoid", 1): "the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield",
	("solenoid", 2): "the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield",
	("solenoid", 3): _EJECT, ("solenoid", 4): _EJECT,
	("solenoid", 5): "the drop target that it raises; the coil hangs below the playfield",
	("solenoid", 6): "the middle one of the three drop targets that it raises; the coil hangs below the playfield",
	("solenoid", 7): _POST, ("solenoid", 8): _POST,
	**{("solenoid", n): "the two clip sockets below the flash window, the rear one first" for n in (9, 10)},
	("solenoid", 11): "the playfield sockets that the relay switches, 25 round lamp holes and the two outer holes at each slingshot. The relay itself is in the backbox",
	("solenoid", 13): "the hole of the gate's shaft; the coil lies beside it below the playfield",
	**{("solenoid", n): _KICKER for n in (17, 18)}, **{("solenoid", n): _BUMPER for n in (19, 20, 21)},
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in (*INSERTS, 15, 41)},
	**{("lamp", n): "the jet bumper's centre; the bulb is in the bumper's body" for n in BUMPERS},
	("lamp", 7): "the two sockets that lie sideways below the post's bracket, each where its barrel passes under the plate",
	("lamp", 49): "the two sockets below the insert, the rear one first",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Space Shuttle (Williams 1984)", driver="sshtl_l7", definition=Path("machines/author-ready/williams/space-shuttle-1984.json"),
	geometry=Path("tools/seeds/williams/space-shuttle-1984-geometry.json"), geometry_sha256="bd7898bae49a4e2367381507ff55778c0ae61061a0ebfac57c2a61d13fbb11b8",
	register=Path("tools/seeds/williams/space-shuttle-1984-photo-register.json"), register_sha256="b355bd8887b028c23c44002af338049af422337c3a6ed61d26b6c31511361563",
	table=placements.Table(source=TABLE, folder=Path("williams/space-shuttle-1984"), filename="source/Space Shuttle (Williams 1984).vpx",
		sha256="e32d28e331c44aff2ad829d5395d35051d25d72e9dbc6fbfc735c64dc2ff4bcd", size=211595264, manifest_sha256="6c6d5a62e75f9258c7285cf4cf44e06134b28a334e70853d48e502c45e0e1c56",
		file_count=1487, byte_count=293591375, script_sha256="d4bf74c9f42617c96f2a1675113ef115bf1f8eaa293030aa6b79183e321cca57"),
	frame_picture="a scan of an unused playfield that the table draws edge to edge",
	page_sources={"space-shuttle-1984/owner-photographs/": PHOTOS, "space-shuttle-1984/extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST),), plan=_plan(), projections=PROJECTIONS,
	roles={("solenoid", 9): "emitter", ("solenoid", 10): "emitter", ("solenoid", 11): "emitter"}, role_ids=True, id_separator=".")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def located(root: Path) -> dict[str, Any]:
	"""The raised parts, seen by cameras that are fitted to the reads of the playfield picture and checked on register positions."""
	_, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size = (frame["image"]["width"], frame["image"]["height"])
	points = {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in frame["reads"].items()}
	points.update({name: (item["x"], item["y"]) for name, item in register.evaluate(seed, _objects(root))["positions"].items()})
	return cameras.evaluate(camera_seed(root), points)


def _objects(root: Path) -> dict[str, register.Point]:
	return {name: (o["x"], o["y"]) for name, o in load_json(root / GAME.geometry)["objects"].items()}


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	seen, devices, rows = located(root)["parts"], placements.devices_by_key(definition), []
	for key, part in sorted(RAISED.items()):
		if not any(other.get("agrees_with") == part for other in seen.values()):
			raise RuntimeError(f"{part}: no second machine confirms it")
		device, role = devices[key]["id"], placements.ROLES[key[0]]
		rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.1", "part": part, "role": role, "x": seen[part]["x"], "y": seen[part]["y"],
			"status": "validated", "projection": PROJECTIONS[key], "source_refs": [TABLE, PHOTOS]})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	for row in raised_rows(definition, root):
		device = devices[row["group"], row["address"]]
		device["spatial"] = {"status": row["status"], "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}}]}
		device["physical"]["notes"] += f" Position: {row['projection']}."
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, seen = placements.report(GAME, definition, root), camera_seed(root), located(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "parts": seen["parts"], "placements": raised_rows(definition, root), "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in seen["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['placements'])} more devices stand above the playfield or on the ramp. Each is located from two photographs of one assembled machine, whose cameras are fitted to flat parts of the playfield, "
		f"and again on a second machine, which has to agree within {raised['limit']}. Posts, bumper caps, the \"T\" drop target and a corner screw, each above its own hole, check the cameras. All seven placements are `validated`.", "",
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Checked against | Offset |", "| --- | ---: | ---: | --- | ---: |",
		*(f"| {name} | {p['x']} | {p['y']} | {p.get('object') or p.get('agrees_with') or '-'} | {p.get('offset', '-')} |" for name, p in raised["parts"].items()), "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		*(f"Not used: {name}: {reason}." for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

"""Hurricane (1991) placements: the photo register over the table's playfield picture, cameras for the raised parts, and the factory drawings."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "williams.hurricane.1991"
TABLE = "vpx-table.hurricane.herweh-1.0.1"
PHOTOS = "photos.hurricane.owners"
IPDB_PHOTO = "photo.hurricane.blank-playfield"
MANUAL = "manual.williams.hurricane.1991"
REVIEW = Path("hurricane-1991")
PHOTO_MANIFEST = "4934dbfce549c78e0246d89772177d09cbb02b83c20cd2cfde964b6aa6100b4a"
IPDB_MANIFEST = "8d9aaa3d7ed220011f433869a31d16ba501e9e2457c6e7c5584d930ccf98ffc3"
DRAWINGS_MANIFEST = "8310f810e4950de6f74f967614a4826b9afa9773788755ffee0924378f2b88a2"
CAMERAS = Path("tools/seeds/williams/hurricane-1991-photo-cameras.json")
CAMERAS_SHA = "34f8350d524bbee88390e6913f9dfdbd24faa679b235143ad441c4b5a0963a27"

FRAME_PAGE = "playfield-picture"
LANES = (26, 27, 37, 38)
DROPS = (33, 34, 35)
STANDUPS = (42, 43, 44, 45)
TROUGH = (15, 16, 17, 18)
JETS = {"left": (51, 13), "right": (52, 14), "bottom": (53, 15)}
INSERTS = (*range(11, 19), *range(21, 29), *range(31, 39), *range(41, 46), *range(51, 59), *range(61, 65), 68, *range(71, 79))
# The playfield sockets of the two general illumination strings: public address -> position names.
ILLUMINATION = {2: tuple(f"gi-3-{n:02d}" for n in range(1, 19)), 4: tuple(f"gi-5-{n:02d}" for n in range(1, 20))}
ILLUMINATION_NOTE = "each playfield socket of the string stands in its own round hole, numbered from the rear"

# Raised devices that photographs of assembled machines show: address -> part of the camera seed.
RAISED: dict[placements.Key, str] = {("switch", 61): "gate-hurricane", ("switch", 63): "gate-comet", ("switch", 64): "lever-comet-exit",
	("lamp", 46): "digit-1", ("lamp", 47): "digit-2", ("lamp", 48): "digit-5"}

# A place on a factory drawing: the drawing, the reads that span it, and their weights. The four juggler lamps stand
# along the rear of the box at the share of its width that the drawing's own front view of the box gives them.
_BOX = ("box-rear-left", "box-rear-right")
DRAWN: dict[str, tuple[str, tuple[str, ...], tuple[float, ...]]] = {
	"drawn:switch-61": ("switch-drawing", ("bar-61-left", "bar-61-right"), (.5, .5)),
	"drawn:switch-63": ("switch-drawing", ("bar-63-left", "bar-63-right"), (.5, .5)),
	"drawn:switch-64": ("switch-drawing", ("slot-64",), (1.,)),
	"drawn:sign-front": ("lamp-drawing", ("sign-front-dash",), (1.,)),
	"drawn:box-front": ("lamp-drawing", ("box-front-left", "box-front-right"), (.5, .5)),
	"drawn:flasher-18-outer": ("solenoid-drawing", ("disc-18-outer",), (1.,)),
	"drawn:flasher-23-front": ("solenoid-drawing", ("disc-23-front",), (1.,)),
}
JUGGLER_LAMPS = {address: f"drawn:lamp-{address}" for address in (81, 82, 83, 84)}
# Devices placed at a drawn place: address -> (drawn place, the camera part that checks it).
AT_DRAWING: dict[placements.Key, tuple[str, str]] = {**{("lamp", address): (name, "juggler-box-front") for address, name in JUGGLER_LAMPS.items()},
	("solenoid", 18): ("drawn:flasher-18-outer", "dome-rear-right"), ("solenoid", 23): ("drawn:flasher-23-front", "dome-wheel")}
# The other bulb of the same two flashers stands over a hole in the playfield.
BESIDE_DRAWING = {("solenoid", 18): "flasher-18-inner", ("solenoid", 23): "flasher-23-rear"}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"trough-{n}" for n in TROUGH}
	plan.update({("switch", n): f"lane-{n}" for n in LANES} | {("switch", n): f"drop-{n}" for n in DROPS} | {("switch", n): f"standup-{n}" for n in STANDUPS})
	plan.update({("switch", 25): ("sling-25-rear", "sling-25-front"), ("switch", 36): ("sling-36-rear", "sling-36-front"), ("switch", 28): "shooter-lane-slot",
		("switch", 31): "opto-slot-right", ("switch", 55): "dunk-slot", ("switch", 56): "juggler-left", ("switch", 57): "juggler-right", ("switch", 62): "ramp-recess"})
	for side, (switch, coil) in JETS.items():
		plan.update({("switch", switch): f"jet-{side}", ("solenoid", coil): f"jet-{side}"})
	plan.update({("solenoid", 2): "drop-slot", ("solenoid", 4): "juggler-left", ("solenoid", 5): "juggler-right", ("solenoid", 6): "ferris-opening", ("solenoid", 9): "trough-low",
		("solenoid", 10): "trough-high", ("solenoid", 11): "sling-arm-left", ("solenoid", 12): "sling-arm-right",
		("solenoid", 17): ("flasher-17-rear", "flasher-17-front"), ("solenoid", 19): "insert-73", ("solenoid", 20): "insert-58", ("solenoid", 21): "insert-jackpot-arrow",
		("solenoid", 22): "insert-57", ("solenoid", 24): "flasher-24", ("solenoid", 25): "flasher-25", ("solenoid", 26): "insert-red", ("solenoid", 27): "flasher-27",
		("solenoid", 28): ("flasher-28-rear", "flasher-28-front")})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan.update({("lamp", 85): ("socket-85-left", "socket-85-right"), ("lamp", 87): "socket-87", ("lamp", 88): "socket-88"})
	return plan


_JET = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the playfield"
_BOX_LAMP = ("the factory drawing's place along the rear wall of the juggler box; photographs of four machines give the box the same place, "
	"and show the four red spots of its panel in this order")
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 15): "the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot",
	**{("switch", n): "the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield" for n in (16, 17, 18)},
	**{("switch", n): "the two leaf switches of the slingshot, in the round holes behind and in front of the kicker arm, the rear one first" for n in (25, 36)},
	**{("switch", n): "the slot of the rollover" for n in (*LANES, 28)},
	("switch", 31): "the slot beside the juggler box, at the right of the lane that leads up into the first Ferris wheel; the drawing shades it, and the manual puts the detector of the light barrier on this side of the ball's path",
	**{("switch", n): "the target's third of the bank's slot" for n in DROPS},
	**{("switch", n): "the standup target's quarter of the slot that the four targets share" for n in STANDUPS},
	**{("switch", switch): _JET for switch, _ in JETS.values()},
	("switch", 55): "the slot of the standup target",
	("switch", 56): "the eject hole at the left of the juggler box, over which the switch's lever ends",
	("switch", 57): "the eject hole at the right of the juggler box, over which the switch's lever ends",
	("switch", 61): "the middle of the wire gate over the ramp's entrance, whose axle works the switch",
	("switch", 62): "the recess in the playfield's edge below the top of the ramp, where the drawing shows the switch",
	("switch", 63): "the middle of the wire gate over the ramp's entrance, whose axle works the switch",
	("switch", 64): "the switch's lever in the ramp's floor",
	("solenoid", 2): "the slot of the drop target bank that it raises; the coil hangs below the playfield",
	("solenoid", 4): "the eject hole; the coil hangs below it", ("solenoid", 5): "the eject hole; the coil hangs below it",
	("solenoid", 6): "the opening in the playfield in which the front Ferris wheel turns; the one motor that drives both wheels hangs below the playfield",
	("solenoid", 9): "the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield",
	("solenoid", 10): "the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield",
	("solenoid", 11): _SLING, ("solenoid", 12): _SLING,
	**{("solenoid", coil): _JET for _, coil in JETS.values()},
	("solenoid", 17): "the two holes at the right edge, the rear one first; the backbox bulb has no place on the playfield",
	("solenoid", 18): "the two domes at the right rear corner, first the one over a hole in the playfield, then the outer one, which photographs of two machines show within 0.023 of its drawn place",
	**{("solenoid", n): "the insert that the bulb lights from below; the other bulb of the circuit is in the backbox" for n in (19, 20, 21, 22, 26)},
	("solenoid", 23): "the two domes at the Ferris wheels, first the one over a hole in the playfield, then the front one, which photographs of two machines show within 0.009 of its drawn place",
	**{("solenoid", n): "the hole in which the bulb stands; the other bulb of the circuit is in the hood" for n in (24, 25)},
	("solenoid", 27): "the hole in which the bulb stands; the other bulb of the circuit is in the backbox",
	("solenoid", 28): "the two holes at the left edge, the rear one first; the backbox bulb has no place on the playfield",
	**{("lamp", n): "the insert; its bulb stands below it" for n in INSERTS},
	("lamp", 68): "the insert under the printed dunk tank, which cannot be told from the print on a bare board; its hole and socket show from below",
	**{("lamp", n): "the lit digit at the front of the \"HURRICANE\" sign above the ramp's entrance" for n in (46, 47, 48)},
	**{("lamp", n): _BOX_LAMP for n in JUGGLER_LAMPS},
	("lamp", 85): "the two sockets at the flipper lanes, the left one first",
	("lamp", 87): "the socket behind the left slingshot", ("lamp", 88): "the socket behind the right slingshot",
}

FLASHERS = range(17, 29)
GAME = placements.Game(
	machine_id=MACHINE_ID, title="Hurricane (Williams 1991)", driver="hurr_l2", definition=Path("machines/author-ready/williams/hurricane-1991.json"),
	geometry=Path("tools/seeds/williams/hurricane-1991-geometry.json"), geometry_sha256="5743c61c59fc993cbd29abcad0eba2f375c585f9a820b659ecf34d5e456f83c0",
	register=Path("tools/seeds/williams/hurricane-1991-photo-register.json"), register_sha256="5dfca7d206226c347d457ddedfc95aa2ae8d16734a4bf14d8f77c9f7973f84c4",
	table=placements.Table(source=TABLE, folder=Path("williams/hurricane-1991/build-01-hurricane-williams-1991"), filename="Hurricane (Williams 1991).vpx",
		sha256="aabb234c307f53885203ef6cb4ecf31de2f3c47adf90687cb282caa416345ac2", size=68182016, manifest_sha256="bbb4262d1b8f3f352a196c830fcde490d07fbc713bbba3e17ff5fd2cefc94a60",
		file_count=1191, byte_count=98755997, script_sha256="472acabfbdc40d0cc5bd1309c5b20ca252777d319665b6f68a753a3509d995c2"),
	frame_picture="a cleaned scan of a bare board that the table draws edge to edge",
	page_sources={"hurricane-1991/build-01-hurricane-williams-1991/extracted-vpxtool/": TABLE, "hurricane-1991/ipdb/": IPDB_PHOTO, "hurricane-1991/drawings/": MANUAL, "hurricane-1991/photographs/": PHOTOS},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "photographs", PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "ipdb", IPDB_MANIFEST),
		("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / "drawings", DRAWINGS_MANIFEST)),
	plan=_plan(), projections=PROJECTIONS, roles={("solenoid", n): "emitter" for n in FLASHERS}, role_ids=True, id_separator=".")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}
GI_GROUP = "pinmame.output.gi"


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _frame(seed: dict[str, Any]) -> dict[str, register.Point]:
	page = seed["pages"][FRAME_PAGE]
	return {name: (read["pixel"][0] / page["image"]["width"], read["pixel"][1] / page["image"]["height"]) for name, read in page["reads"].items()}


def drawn(root: Path) -> dict[str, register.Point]:
	"""The places that only the factory drawings show, carried onto the frame by the same controls that the register uses."""
	_, seed = placements.read_seeds(GAME, root)
	frame, maps = _frame(seed), {}
	for name, page in seed["pages"].items():
		if name.endswith("-drawing"):
			width, height = page["image"]["width"], page["image"]["height"]
			maps[name] = register.homography([((c["pixel"][0] / width, c["pixel"][1] / height), frame[c["read"]]) for c in page["controls"]])
	inset = {name: read["pixel"][0] for name, read in seed["pages"]["lamp-drawing"]["reads"].items()}
	places = dict(DRAWN)
	for address, name in JUGGLER_LAMPS.items():
		share = (inset[f"inset-{address}"] - inset["frame-left"]) / (inset["frame-right"] - inset["frame-left"])
		places[name] = ("lamp-drawing", _BOX, (1 - share, share))
	out = {}
	for name, (page, reads, weights) in places.items():
		image, pixels = seed["pages"][page]["image"], [seed["pages"][page]["reads"][read]["pixel"] for read in reads]
		x, y = (sum(weight * pixel[axis] for weight, pixel in zip(weights, pixels, strict=True)) for axis in (0, 1))
		out[name] = register.project(maps[page], (x / image["width"], y / image["height"]))
	return out


def located(root: Path) -> dict[str, Any]:
	"""The raised parts, seen by cameras that are fitted to the inserts of the playfield picture and checked on the drawings."""
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	return cameras.evaluate(camera_seed(root), _frame(seed) | objects | drawn(root))


def own_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""Every placement that the shared register plan cannot express: the raised parts, the drawn places and the illumination strings."""
	known, seen, places = placements.positions(GAME, root)["positions"], located(root)["parts"], drawn(root)
	devices, rows = placements.devices_by_key(definition), []

	def add(key: placements.Key, device: str, role: str, number: int, point: register.Point, basis: str, sources: list[str], projection: str) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "role": role, "x": round(point[0], 3), "y": round(point[1], 3),
			"status": "validated", "basis": basis, "projection": projection, "source_refs": sources})

	for key, part in sorted(RAISED.items()):
		if seen[part]["photos"] < 4:
			raise RuntimeError(f"{part}: fewer than four photographs show it")
		add(key, devices[key]["id"], placements.ROLES[key[0]], 1, (seen[part]["x"], seen[part]["y"]), f"cameras, part {part}", [TABLE, MANUAL, PHOTOS], PROJECTIONS[key])
	for key, (place, part) in sorted(AT_DRAWING.items()):
		if "offset" not in seen[part]:
			raise RuntimeError(f"{part}: no camera check")
		device, number = devices[key]["id"], 1
		if key in BESIDE_DRAWING:
			position = known[BESIDE_DRAWING[key]]
			if position["status"] != "validated":
				raise RuntimeError(f"{BESIDE_DRAWING[key]}: not validated")
			add(key, device, "emitter", 1, (position["x"], position["y"]), f"register, position {BESIDE_DRAWING[key]}", position["sources"], PROJECTIONS[key])
			number = 2
		add(key, device, "emitter", number, places[place], f"factory drawing, checked by the cameras at part {part}", [TABLE, MANUAL, PHOTOS], PROJECTIONS[key])
	strings = {d["binding"]["device"]: d["id"] for d in definition["outputs"] if d["binding"]["group"] == GI_GROUP}
	for address, names in ILLUMINATION.items():
		for number, name in enumerate(names, 1):
			position = known[name]
			if position["status"] != "validated":
				raise RuntimeError(f"{name}: not validated")
			add(("gi", address), strings[address], "emitter", number, (position["x"], position["y"]), f"register, position {name}", position["sources"], ILLUMINATION_NOTE)
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {device["id"]: device for device in definition["inputs"] + definition["outputs"]}
	for row in own_rows(definition, root):
		device = devices[row["device_id"]]
		if "spatial" not in device:
			device["spatial"] = {"status": "validated", "placements": []}
			device["physical"]["notes"] += f" Position: {row['projection']}."
		device["spatial"]["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, seen, rows = placements.report(GAME, definition, root), camera_seed(root), located(root), own_rows(definition, root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "parts": seen["parts"], "not_used": seed["not_used"],
		"drawn_places": {name: {"x": round(x, 3), "y": round(y, 3)} for name, (x, y) in sorted(drawn(root).items())},
		"placements": [row for row in rows if row["group"] != "gi"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in seen["photos"].items()}}
	data["illumination"] = [row for row in rows if row["group"] == "gi"]
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, lights = data["raised"], data["illumination"]
	strings = {device: [row for row in lights if row["device_id"] == device] for device in dict.fromkeys(row["device_id"] for row in lights)}
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len({row['device_id'] for row in raised['placements']})} more devices stand above the playfield, on a ramp, in the juggler box or under a dome, with {len(raised['placements'])} placements. "
		f"Photographs of five assembled machines show them. A camera is fitted to the flat inserts that each photograph shows, and a part is the point that all its photographs agree on. "
		f"The factory drawings give the same parts a place of their own, which has to lie within {raised['limit']}. The switches and the lit digits take the cameras' place. "
		"The outer and front domes of two flashers and the four lamps in the juggler box take the drawn place, because the cameras see only the caps of the domes and the front of the box. "
		"All are `validated`.", "",
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Photographs | Checked against | Offset |", "| --- | ---: | ---: | ---: | --- | ---: |",
		*(f"| {name} | {p['x']} | {p['y']} | {p['photos']} | {p.get('object', '-')} | {p.get('offset', '-')} |" for name, p in raised["parts"].items()), "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}), {p['basis']}: {p['projection']}." for p in raised["placements"]), "",
		*(f"Not used: {name}: {reason}." for name, reason in raised["not_used"].items()), "", "## General illumination", "",
		f"{ILLUMINATION_NOTE[0].upper()}{ILLUMINATION_NOTE[1:]}. Every position is the register's, seen on the table's picture and on the blank playfield; the wires' colours on the undersides tell the two strings apart.", "",
		*(f"- `{device}`: {len(rows)} sockets: " + ", ".join(f"({row['x']}, {row['y']})" for row in rows) + "." for device, rows in strings.items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

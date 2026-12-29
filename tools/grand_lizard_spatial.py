"""Grand Lizard (1986) placements: the photo register over the table's playfield picture, and cameras for the parts of the lizard head."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "williams.grand-lizard.1986"
TABLE = "vpx-table.grand-lizard.build-01"
MANUAL = "manual.williams.grand-lizard.1986"
PHOTOS = "photos.grand-lizard.owners"
PHOTO_FOLDER = Path("grand-lizard-1986/owner-photographs")
PHOTO_MANIFEST = "f4167bf964ee6e55b0456e4cc848679d49ecaa74c4105193e08f183024b1ed05"
CAMERAS = Path("tools/seeds/williams/grand-lizard-1986-photo-cameras.json")
CAMERAS_SHA = "7c16f2c87a820d6b86ee9802b658bff8317aa055f1f5d12feaec2f0ca4671e34"

ROLLOVERS = (11, 15, 16, 17, 18, 19, 28, 29, 30, 31)
TARGETS = (35, 36, 37, 38, 39, 40, 41)
INSERTS = tuple(n for n in range(7, 65) if n != 51)
# The round lamp holes of the playfield's general illumination, which no controller output switches.
ILLUMINATION = tuple(f"gi-g{n:02d}" for n in range(1, 32) if n not in (11, 13, 19, 26))
FLASHERS = {6: ("flash-lock-rear", "flash-lock-front"), 7: ("flash-liz", "flash-left-lane"), 12: ("flash-bank-left", "flash-bank-right"), 19: ("flash-standup", "flash-right-lane")}
EYES, TONGUE = ("left-eye", "right-eye"), ("switch", 42)
# The tongue switch's wire is hidden below the head. These camera parts lie around it on the same ramp.
TONGUE_FRAME = ("ramp-tab-left", "ramp-tab-right", "tongue-fork")
TONGUE_OBJECT = "SW42"


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"slot-{n}" for n in (*ROLLOVERS, 24)}
	plan.update({("switch", n): f"drop-{n}" for n in (20, 21, 22, 23, 25, 26, 27)})
	plan.update({("switch", n): f"switch-{n}" for n in (9, 10, 12, 13, 14, 32, 33, 34, *TARGETS, 48)})
	plan.update({("switch", 43): "left-kicker", ("switch", 44): "right-kicker"})
	plan.update({("solenoid", 1): "outhole", ("solenoid", 2): "drop-26", ("solenoid", 3): "drop-pair-left", ("solenoid", 4): "drop-pair-right", ("solenoid", 5): "lock-eject",
		("solenoid", 8): "ball-release", ("solenoid", 9): "magnet-left", ("solenoid", 10): "magnet-right", ("solenoid", 17): "left-kicker", ("solenoid", 18): "right-kicker"})
	plan.update({("solenoid", n): names for n, names in FLASHERS.items()})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	return plan


_KICKER = "the slot of the kicker arm in the playfield"
_MAGNET = "the ring printed over the middle of the magnet, where it holds the ball; the relay that switches it is below the playfield"
_PAIR = "the seam between the two drop targets that it raises; the coil hangs below the playfield"
PROJECTIONS: dict[placements.Key, str] = {
	("switch", 9): "the weight at the end of the tilt switch's long leaf, below the playfield",
	("switch", 10): "the tip of the switch's flat lever, which lies over the lower left end of the ball trough's slot",
	**{("switch", n): "the switch's actuator wire in the slot of the ball trough; the microswitch hangs below the playfield" for n in (12, 13, 14)},
	**{("switch", n): "the slot of the rollover" for n in (*ROLLOVERS, 24)},
	("switch", 24): "the slot of the standup target",
	("switch", 28): "the slot at the spinner in which the pusher of its leaf switch stands",
	**{("switch", n): "the slot beside the gate at the front end of the ramp, in which the pusher of its leaf switch stands" for n in (29, 31)},
	("switch", 30): "the slot beside the right chute, below the bracket that holds a flag over the lane; the pusher of its leaf switch stands in it",
	**{("switch", n): "the top edge of the lowered drop target; the lever of its microswitch is below the playfield" for n in (20, 21, 22, 23, 25, 26, 27)},
	**{("switch", n): "the point where the microswitch's bent wire reaches the slot of the lock lane" for n in (32, 33)},
	("switch", 34): "the tip of the switch's flat lever over the eject hole at the end of the lock lane",
	**{("switch", n): "the standup target's leaf switch in its slot" for n in TARGETS},
	TONGUE: "the middle of the switch's actuator wire, which lies across the line where the tongue is riveted to the two ramps. The lizard head hides it. Both ends of the frame were located by "
		"cameras, the two lugs inside the ramps and the inner end of the tongue's slit, and the manual's drawing says how far between them the wire lies",
	**{("switch", n): _KICKER + "; its leaf switches stand in the round holes beside it" for n in (43, 44)},
	("switch", 48): "the blades of the leaf switch on the lower right flipper's bracket below the playfield",
	("solenoid", 1): "the lower left end of the ball trough's slot, where the outhole kicker strikes a drained ball; the coil hangs below the playfield",
	("solenoid", 2): "the middle one of the three drop targets that it raises; the coil hangs below the playfield",
	("solenoid", 3): _PAIR, ("solenoid", 4): _PAIR,
	("solenoid", 5): "the eject hole at the end of the lock lane; the coil hangs below the playfield",
	("solenoid", 6): "the two lamp holes beside the lock lane under the left ramp, the rear one first",
	("solenoid", 7): "the lamp hole behind the L-I-Z targets and the one beside the left return lane",
	("solenoid", 8): "the upper right end of the ball trough's slot, where the ball leaves for the shooter lane; the coil hangs below the playfield",
	("solenoid", 9): _MAGNET, ("solenoid", 10): _MAGNET,
	("solenoid", 12): "the lamp hole in the rear left corner and the one in front of the three drop targets",
	("solenoid", 13): "the pupil of each of the lizard's eyes; the two flash bulbs stand behind the eyes on the sides of the bracket below the head",
	**{("solenoid", n): _KICKER for n in (17, 18)},
	("solenoid", 19): "the lamp socket behind the right standup target and the lamp hole beside the right return lane",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS},
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Grand Lizard (Williams 1986)", driver="grand_l4", definition=Path("machines/author-ready/williams/grand-lizard-1986.json"),
	geometry=Path("tools/seeds/williams/grand-lizard-1986-geometry.json"), geometry_sha256="36505c33ed3dd653444e8eede58bd6cb16b17ebcc26ceb5d777ee9e93f2bdbf2",
	register=Path("tools/seeds/williams/grand-lizard-1986-photo-register.json"), register_sha256="1d45ef89f763e8e72cee225d7045e18ba5749861e05b608dba3c86c1eeda6291",
	table=placements.Table(source=TABLE, folder=Path("williams/grand-lizard-1986/build-01-grand-lizard-williams-1986"), filename="Grand Lizard (Williams 1986).vpx",
		sha256="eba3f271bd338801d9307841618ca2d9a03da230b2bc8a914eb7e528efd87f4e", size=257671168, manifest_sha256="cd6f24f1124565013850ddeb209edbbf8c8af7aa34c9b5280b01e00e3b48708a",
		file_count=940, byte_count=296811871, script_sha256="13576dd5caaf0e356d8a752ca055a0b35c57caaf0417a7bd4e283899fda4af35", extracted="extraction"),
	frame_picture="a flat picture of a bare playfield that the table draws edge to edge",
	page_sources={"grand-lizard-1986/owner-photographs/": PHOTOS, "build-01-grand-lizard-williams-1986/extraction/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST),), plan=_plan(), projections=PROJECTIONS,
	extra_sources={("lamp", n): ("runtime.grand-lizard.l4-service-and-gameplay",) for n in range(42, 48)},
	roles={("solenoid", n): "emitter" for n in FLASHERS}, role_ids=True, id_separator=".")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def _objects(root: Path) -> dict[str, register.Point]:
	return {name: (o["x"], o["y"]) for name, o in load_json(root / GAME.geometry)["objects"].items()}


def camera_points(root: Path) -> dict[str, register.Point]:
	"""The places of the cameras' controls: the reads of the playfield picture and the register's positions."""
	_, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size = (frame["image"]["width"], frame["image"]["height"])
	points = {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in frame["reads"].items()}
	points.update({name: (item["x"], item["y"]) for name, item in register.evaluate(seed, _objects(root))["positions"].items()})
	return points


def located(root: Path) -> dict[str, Any]:
	"""The raised parts, seen by cameras that are fitted to the reads of the playfield picture and checked on a register position."""
	return cameras.evaluate(camera_seed(root), camera_points(root))


def eye_stability(root: Path) -> dict[str, Any]:
	"""How far the two machines can put each eye from its place and from each other, over every lens and both readers' reads; refuse an eye that leaves the limit."""
	seed, points = camera_seed(root), camera_points(root)
	names = [name for name, part in seed["parts"].items() if name in EYES or part.get("agrees_with") in EYES]
	found = photo_camera_stability.measure(seed, points, names, lens_range="controls")
	loose = {name: item for name, item in found.items() if max(item["mixed"], item.get("apart_mixed", 0.0)) > seed["limit"]}
	if loose:
		raise RuntimeError(f"an eye does not hold within {seed['limit']}: {loose}")
	return {"parts": found, "lenses": photo_camera_stability.lens_ranges(seed, points), "read_by": seed["second_reads_by"]}


def tongue_switch(root: Path, parts: dict[str, Any]) -> dict[str, Any]:
	"""The wire of switch 42, between three located parts of its ramp by the proportions of the manual's drawing.

	The bracket and the ramp are drawn to one scale and both show the big round hole, so laying the holes on each
	other puts the wire on the ramp. Both machines have to give the same point, and the table's trigger has to
	confirm it.
	"""
	seed = camera_seed(root)
	reads, limit = seed["drawing"]["reads"], seed["limit"]
	lugs, fork = (reads["ramp-tab-left"][1] + reads["ramp-tab-right"][1]) / 2, reads["tongue-fork"][1]
	wire = reads["ramp-hole"][1] + (reads["mount-wire-left"][1] + reads["mount-wire-right"][1]) / 2 - reads["mount-hole"][1]
	share = (wire - lugs) / (fork - lugs)
	points = []
	for machine in ("", " machine 2"):
		left, right, slit = (parts[name + machine] for name in TONGUE_FRAME)
		rear = (left["y"] + right["y"]) / 2
		points.append((round((left["x"] + right["x"]) / 2, 3), round(rear + share * (slit["y"] - rear), 3)))
	trigger = _objects(root)[TONGUE_OBJECT]
	offsets = {"machine 2": round(math.dist(*points), 3), TONGUE_OBJECT: round(math.dist(points[0], trigger), 3)}
	if not 0 < share < 1 or max(offsets.values()) > limit:
		raise ValueError(f"switch 42: its wire comes out {offsets} from its checks, {share:.2f} of the way to the slit")
	return {"x": points[0][0], "y": points[0][1], "share": round(share, 3), "between": list(TONGUE_FRAME), "offsets": offsets}


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	seen, devices, rows = located(root)["parts"], placements.devices_by_key(definition), []
	for part in (*EYES, *TONGUE_FRAME):
		if not any(other.get("agrees_with") == part for other in seen.values()):
			raise RuntimeError(f"{part}: no second machine confirms it")
	wire = tongue_switch(root, seen)
	for key, role, points in ((TONGUE, "sensor", {"tongue-wire": wire}), (("solenoid", 13), "emitter", {part: seen[part] for part in EYES})):
		device = devices[key]["id"]
		rows += [{"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "part": part, "role": role, "x": point["x"], "y": point["y"],
			"status": "validated", "projection": PROJECTIONS[key], "source_refs": [TABLE, PHOTOS, MANUAL]} for number, (part, point) in enumerate(points.items(), 1)]
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	for row in raised_rows(definition, root):
		device = devices[row["group"], row["address"]]
		if "spatial" not in device:
			device["spatial"] = {"status": row["status"], "placements": []}
			device["physical"]["notes"] += f" Position: {row['projection']}."
		device["spatial"]["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
	return placements.apply(GAME, definition, root)


def illumination(root: Path) -> list[dict[str, Any]]:
	"""The playfield's general-illumination sockets with their positions; no output of the controller switches them."""
	known = placements.positions(GAME, root)["positions"]
	if any(known[name]["status"] != "validated" for name in ILLUMINATION):
		raise RuntimeError("a general-illumination socket has no enclosed confirmation")
	return [{"position": name, "x": known[name]["x"], "y": known[name]["y"]} for name in ILLUMINATION]


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, seen = placements.report(GAME, definition, root), camera_seed(root), located(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "parts": seen["parts"], "placements": raised_rows(definition, root), "not_used": seed["not_used"],
		"tongue_switch": tongue_switch(root, seen["parts"]), "eye_stability": eye_stability(root),
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in seen["photos"].items()}}
	data["unswitched_illumination"] = illumination(root)
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, wire, eyes = data["raised"], data["raised"]["tongue_switch"], data["raised"]["eye_stability"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Lizard head", "",
		"The two eyes and the ramp-tongue switch stand above the playfield. Each part is located from two photographs of one assembled machine, whose cameras are fitted to flat parts of the playfield, "
		f"and again on a second machine, which has to agree within {raised['limit']}. The bolt of the right ramp, above the hole of its post, checks the cameras. All three placements are `validated`.", "",
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Checked against | Offset |", "| --- | ---: | ---: | --- | ---: |",
		*(f"| {name} | {p['x']} | {p['y']} | {p.get('object') or p.get('agrees_with') or '-'} | {p.get('offset', '-')} |" for name, p in raised["parts"].items()), "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		f"The manual's drawing puts the tongue switch's wire {wire['share']} of the way from the lugs to the slit. The second machine gives a point {wire['offsets']['machine 2']} away, "
		f"and the table's own trigger lies {wire['offsets'][TONGUE_OBJECT]} away.", "",
		"A second reader read the pupils again on all four photographs, without the first reads. Every lens that the controls of each photograph allow was tried. \"Mixed\" takes every mixture of the two readers' reads and decides; "
		f"\"worst\" moves all reads in the worst directions at once. The limit is {raised['limit']}. {photo_camera_stability.describe_ranges(eyes['lenses'])}", "",
		"| Eye | Read error, pixels | Moves, mixed | Moves, worst | Machines apart, mixed | Machines apart, worst |", "| --- | ---: | ---: | ---: | ---: | ---: |",
		*(f"| {name} | {p['read_error_pixels']} | {p['mixed']} | {p['worst']} | {p.get('apart_mixed', '-')} | {p.get('apart_worst', '-')} |" for name, p in eyes["parts"].items()), "",
		*(f"Not used: {name}: {reason}." for name, reason in raised["not_used"].items()), "",
		"## Unswitched general illumination", "",
		f"The playfield's {len(data['unswitched_illumination'])} general-illumination sockets are always lit while the machine is on. No controller output reaches them, so the definition has no device for them. "
		"They were measured with the other lamp holes and every one is confirmed.", "",
		"| Socket | x | y |", "| --- | ---: | ---: |", *(f"| {p['position']} | {p['x']} | {p['y']} |" for p in data["unswitched_illumination"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

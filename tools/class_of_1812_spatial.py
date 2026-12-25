"""Class of 1812 (1991) placements: a photo register for the flat parts, cameras for the raised ones, and what stays open."""
from __future__ import annotations

import functools
import json
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "gottlieb.class-of-1812.1991"
TABLE = "vpx-table.class-of-1812-nztt-1-0"
EXPORT = "vpx-obj-export.class-of-1812-nztt-1-0"
PHOTOS = "photos.class-of-1812.owners"
PHOTO_FOLDER = Path("gottlieb.class-of-1812.1991/pinside-photographs-2026-12-25")
PHOTO_MANIFEST = "cbee6058b0eea713e8066de74a0aa7141c4708e9e7fbc1b3406692546b23ebfe"
CAMERAS = Path("tools/seeds/gottlieb/class-of-1812-1991-photo-cameras.json")
CAMERAS_SHA = "e1ca4ee25bd8660b3dd1ab379fcadb61eb8b43765d6f0e97f3b873d393d85f92"
# How far from its recorded place a raised part may lie on the photographs of each of two machines, for every lens and read.
STABLE = 0.02

# Lamps with an insert in the board, each at the table's light of the same number.
RAISED_LAMPS = (2, 10, 11, 12, 13, 14, 36, 37, 46, 47, 67)
UNFITTED_LAMPS = (1, 24, 87)
SLOTS = (23, 24, 25, 33, 34, 35, 43, 45, 55)
TARGETS = (16, 26, 36, 46, 17, 27, 37, 47, 20, 30, 40, 22, 32, 42, 21, 31, 41)
# Placement number of the T relay's list -> the drilled hole that holds the socket. Number 18 is retired: its hole is empty.
SOCKETS = {
	1: "hole-d1", 2: "hole-a2", 3: "hole-b2", 4: "hole-a4", 5: "hole-c1", 6: "hole-c2", 7: "hole-mr", 8: "hole-tr", 9: "hole-sr", 10: "hole-ml", 11: "hole-tl", 12: "hole-sl",
	15: "hole-b4", 17: "hole-d2", 19: "hole-l11", 20: "hole-l8", 21: "hole-l9", 22: "hole-r3", 23: "hole-lane2", 24: "hole-lane3", 25: "hole-lane4",
}
RELAY = "device.t-relay-general-illumination"


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"sw{n}" for n in (*SLOTS, *TARGETS, 52)}
	plan.update({("switch", 13): "kicker-left", ("switch", 14): "kicker-right", ("switch", 15): "hole-sl2", ("switch", 53): "sw53k", ("switch", 54): "outhole-blade"})
	plan.update({("solenoid", 4): "kicker-left", ("solenoid", 5): "kicker-right", ("solenoid", 6): "sw52", ("solenoid", 7): "sw53k", ("solenoid", 8): "sw30", ("solenoid", 9): "sw32",
		("solenoid", 10): "hole-l5", ("solenoid", 28): "coil-28", ("solenoid", 29): "coil-29", ("solenoid", 31): tuple(SOCKETS.values())})
	# The second board shows only the rear end of this slot, so the place is the measured one, not the table's.
	plan["switch", 45] = "slot-45"
	plan.update({("lamp", n): f"l{n}" for n in INSERTS})
	return plan


INSERTS = tuple(n for n in (0, *range(3, 8), *range(15, 18), *range(20, 24), *range(25, 28), *range(30, 36), *range(40, 46), *range(50, 58), *range(60, 67), *range(70, 78), *range(80, 87),
	*range(90, 98), *range(100, 108), *range(110, 118)) if n not in RAISED_LAMPS + UNFITTED_LAMPS)

_DROP = "the middle of the top edge of the drop target's plate, seen from above; the contact that reads it is on the target bank below the playfield"
_ROUND = "the centre of the round target's face, which stands behind the drop target bank in the same cut-out"
_SPOT = "the middle of the spot target's plate; the three stand in one slanted slot and their contacts hang below it"
_KICKER = "the slot of the kicker arm in the playfield"
_RESET = "the middle one of the round targets in the bank's cut-out, below which the reset coil lifts the four drop targets"
_BUMPER = "the middle of the pop bumper's cap between its two screws"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover" for n in SLOTS if n != 43},
	("switch", 43): "the slot of the shooter lane's switch wire",
	**{("switch", n): _DROP for n in (16, 26, 36, 46, 17, 27, 37, 47)}, **{("switch", n): _ROUND for n in (20, 30, 40, 22, 32, 42)}, **{("switch", n): _SPOT for n in (21, 31, 41)},
	**{("switch", n): _BUMPER for n in (10, 11, 12)}, **{("solenoid", n): _BUMPER for n in (1, 2, 3)},
	**{("switch", n): _KICKER + ". Two leaf switches on this one address stand in the round holes behind the rubber, one on each side of the arm" for n in (13, 14)},
	**{("solenoid", n): _KICKER for n in (4, 5)},
	("switch", 15): "the hole through which the spinner's wire reaches its switch; the spinner itself hangs across the lane to the right of it",
	("switch", 52): "the hole of the upkicker", ("solenoid", 6): "the hole of the upkicker; the coil hangs below it",
	("switch", 53): "the front end of the top kicker's slanted slot, where the ball rests", ("solenoid", 7): "the front end of the top kicker's slanted slot, where the ball rests; the coil hangs below it",
	("solenoid", 8): _RESET, ("solenoid", 9): _RESET,
	("solenoid", 10): "the hole of the gate's shaft; the coil lies behind it below the playfield and turns the shaft by a crank",
	("switch", 54): "the middle of the flat blade that lies in the front end of the ball trough's slot",
	("solenoid", 28): "the middle of the coil's body, beside the front end of the shooter lane", ("solenoid", 29): "the middle of the coil's body, right of the outhole",
	("solenoid", 31): "the playfield sockets that the relay switches: 21 in drilled holes and one in each of the three pop bumpers. The relay itself is not on the playfield",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS},
	**{("lamp", n): "the cap of the bulb on the sign above the ramp" for n in (36, 37, 46, 47)},
	**{("lamp", n): "the light's row on the upright Bat-O-Meter sign" for n in range(10, 15)},
	("solenoid", 22): "the tops of the front yellow dome on the left ramp and of the clear dome at the rear right, in this order", ("solenoid", 23): "the tops of the rear yellow dome on the left ramp and of the red dome at the right, in this order",
	("solenoid", 24): "the top of the blue dome on the right ramp",
}

# Raised devices: key -> (placement id, camera part, the table's point for it).
RAISED: dict[placements.Key, tuple[tuple[str, str, str], ...]] = {
	("switch", 10): (("switch.matrix-10.sensor", "bumper-left", "sw10"),), ("switch", 11): (("switch.matrix-11.sensor", "bumper-top", "sw11"),), ("switch", 12): (("switch.matrix-12.sensor", "bumper-bottom", "sw12"),),
	("solenoid", 1): (("device.left-pop-bumper.effect", "bumper-left", "sw10"),), ("solenoid", 2): (("device.top-pop-bumper.effect", "bumper-top", "sw11"),),
	("solenoid", 3): (("device.bottom-pop-bumper.effect", "bumper-bottom", "sw12"),),
	("solenoid", 22): (("device.ramp-1-flasher.emitter.1", "dome-yellow-front", "F22"), ("device.ramp-1-flasher.emitter.2", "dome-clear", "F22a")),
	("solenoid", 23): (("device.ramp-2-flasher.emitter.1", "dome-yellow-rear", "F22x"), ("device.ramp-2-flasher.emitter.2", "dome-red", "F23")),
	("solenoid", 24): (("device.ramp-3-flasher.emitter", "dome-blue", "F24a"),),
	("solenoid", 31): ((f"{RELAY}.emitter.13", "bumper-bottom", "sw12"), (f"{RELAY}.emitter.14", "bumper-left", "sw10"), (f"{RELAY}.emitter.16", "bumper-top", "sw11")),
	("lamp", 36): (("lamp.matrix-36.emitter", "sign-left-left", "bulb1"),), ("lamp", 37): (("lamp.matrix-37.emitter", "sign-left-right", "bulb2"),),
	("lamp", 46): (("lamp.matrix-46.emitter", "sign-right-left", "bulb3"),), ("lamp", 47): (("lamp.matrix-47.emitter", "sign-right-right", "bulb4"),),
	**{("lamp", n): ((f"lamp.matrix-{n}.emitter", f"meter-{15 - n}", f"bulb{19 - n}"),) for n in range(10, 15)},
}
_SHELF = "it stands on the shelf behind the board's rear edge, and no photograph found shows the shelf with a dozen parts of the board; the place is the table's, moved to the rear edge"
_RAMP = "the switch hangs under the ramp's plastic and no photograph found shows it; the place is the trigger that the table's author put on the ramp"
TROUGH = ("switch", 44)
# Devices that keep the table's place because nothing found shows the part, with the reason.
UNSEEN: dict[placements.Key, str] = {
	("solenoid", 11): _SHELF, ("solenoid", 12): _SHELF, ("solenoid", 25): _SHELF, ("lamp", 2): _SHELF, ("switch", 50): _RAMP, ("switch", 51): _RAMP,
	("lamp", 67): "the bulb stands behind the TO CRYPT sign and no photograph found shows it; the place is the bulb that the table's author drew there",
	TROUGH: "the switch's blade shows in the trough's slot on one stripped board only, which measures the place; on an underside a second reader could not tell the blade from the cables in front of it",
}
RESOLUTION = "Resolution path: two sharp photographs of one machine from different sides that show the part and the board around it, or a view of the bare part's mounting on the board"


def _published(plan: dict[placements.Key, str | tuple[str, ...]]) -> dict[placements.Key, tuple[str, ...]]:
	slugs = {4: "left-kicking-rubber-coil", 5: "right-kicking-rubber-coil", 6: "bottom-upkicker-coil", 7: "top-kicker-coil", 8: "left-drop-target-bank-reset", 9: "right-drop-target-bank-reset", 10: "gate",
		28: "ball-release", 29: "outhole-kicker"}
	ids = {("solenoid", n): (f"device.{name}.effect",) for n, name in slugs.items()} | {("solenoid", 31): tuple(f"{RELAY}.emitter.{n}" for n in SOCKETS)}
	return ids | {(group, n): (f"{group}.matrix-{n}.{placements.ROLES[group]}",) for group, n in plan if group != "solenoid"}


PLAN = _plan()
GAME = placements.Game(
	machine_id=MACHINE_ID, title="Class of 1812 (Gottlieb 1991)", driver="clas1812", definition=Path("machines/partial/gottlieb/class-of-1812-1991.json"),
	geometry=Path("tools/seeds/gottlieb/class-of-1812-1991-geometry.json"), geometry_sha256="eab6441e5cc188508290409a2643621003fda715e34ebfd92730890dbad722ff",
	register=Path("tools/seeds/gottlieb/class-of-1812-1991-photo-register.json"), register_sha256="9d0a2e264df8041a52e6048797dbf43f1b4dc6d4dde1573b4f3909526308fb34",
	table=placements.Table(source=TABLE, folder=Path("gottlieb/class-of-1812-1991/nztt-1.0"), filename="source/Class of 1812  - NZ&TT 1.0.vpx", sha256="27e1842e63714b2507aa828c1f8751a0324f756259b453ddc8c8d95583cc1500", size=54398976, manifest_sha256="d4f0d9eb5f989339e6282a0eac15119237be43d7260dd9a754b66528bf799c01",
		file_count=1320, byte_count=68838044, script_sha256="ff98cc7740b1b81cedf0322090034879fc66ce8906759f8d5e897c00e1ac1914"),
	frame_picture="a photograph of a stripped board that the table draws edge to edge",
	page_sources={"pinside-photographs-2026-12-25/": PHOTOS, "extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST),), plan=PLAN, projections=PROJECTIONS,
	roles={("solenoid", 31): "emitter"}, published_ids=_published(PLAN))
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def camera_objects(root: Path) -> dict[str, register.Point]:
	"""The table's points and the places on the playfield picture of the artwork that the cameras are fitted to."""
	geometry, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size, cams = (frame["image"]["width"], frame["image"]["height"]), camera_seed(root)
	points = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()} | {name: (o["x"], o["y"]) for name, o in cams["table_points"].items()}
	return points | {name: (x / size[0], y / size[1]) for name, (x, y) in cams["frame_reads"].items()}


@functools.lru_cache(maxsize=2)
def _cameras(root: Path, digests: tuple[str, ...]) -> str:
	seed, objects = camera_seed(root), camera_objects(root)
	full = {**seed, "parts": {**seed["parts"], **seed["unsettled"]}}
	return json.dumps({"located": cameras.evaluate(seed, objects), "stability": photo_camera_stability.measure(full, objects, list(full["parts"]), lens_range="controls"),
		"lenses": photo_camera_stability.describe_ranges(photo_camera_stability.lens_ranges(full, objects))})


def located(root: Path) -> dict[str, Any]:
	"""The raised parts that pass, how far other lenses and the second reader move every part, and the lenses that were tried."""
	return json.loads(_cameras(root, tuple(placements.sha(root / path) for path in SEEDS)))


def second_machine(part: str, stability: dict[str, Any]) -> tuple[str, float] | None:
	"""How far the photographs of a second machine leave a part: from its recorded place, or a cap's rear screw from the same screw on the first machine."""
	if f"{part}-rear-2" in stability:
		return f"{part}-rear-2", stability[f"{part}-rear-2"]["apart_worst"]
	return (f"{part}-2", stability[f"{part}-2"]["worst"]) if f"{part}-2" in stability else None


def raised_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The recorded place is the table's. It is ``validated`` when two machines, each by its own photographs, keep the part within ``STABLE`` of it."""
	stability, points, devices, rows = located(root)["stability"], camera_objects(root), placements.devices_by_key(definition), []
	for key, parts in sorted(RAISED.items()):
		for identifier, part, point in parts:
			first, second = stability[part], second_machine(part, stability)
			row = {"group": key[0], "address": key[1], "device_id": devices[key]["id"], "placement_id": identifier, "part": part, "role": "emitter" if ".emitter" in identifier else identifier.rsplit(".", 1)[1],
				"x": round(points[point][0], 6), "y": round(points[point][1], 6), "worst": first["worst"], "second_worst": second and second[1],
				"status": "validated" if first["worst"] <= STABLE and second and second[1] <= STABLE else "observed", "projection": PROJECTIONS[key],
				"source_refs": [TABLE, *((EXPORT,) if point.startswith("bulb") else ()), PHOTOS]}
			if row["status"] == "observed":
				other = f"those of a second machine leave it up to {second[1]} away" if second else "no second machine has two photographs that show it"
				row["reason"] = (f"the place is the table's; photographs of one machine put the part at {first['x']}, {first['y']}, and with the lenses that their controls allow and the reader's error it can lie up to "
					f"{first['worst']} from the table's place; {other}. Both machines have to keep it within {STABLE}")
			rows.append(row)
	return rows


def trough_blade(root: Path) -> register.Point:
	"""The middle of the trough switch's blade on the one board that shows it."""
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	(place,), _ = register._locate(seed, {"topA": register._pairs(seed, "topA", objects)}, "topA", ["trough-blade"], (9.0, 9.0))
	return round(place[0], 3), round(place[1], 3)


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Write every placement; the devices of ``UNSEEN`` come with the table's place, except the trough switch, which is measured here."""
	devices, later = placements.devices_by_key(definition), []
	x, y = trough_blade(root)
	devices[TROUGH]["spatial"] = {"status": "observed", "placements": [{"id": "switch.matrix-44.sensor", "role": "sensor", "space": "playfield", "x": x, "y": y,
		"provenance": {"status": "observed", "source_refs": [TABLE, PHOTOS]}}]}
	for key, reason in UNSEEN.items():
		if devices[key]["spatial"]["status"] != "observed":
			raise RuntimeError(f"{devices[key]['id']}: only an observed place may stay unseen")
		devices[key]["physical"]["notes"] += f" Position not confirmed: {reason}."
	for row in raised_rows(definition, root):
		key, device = (row["group"], row["address"]), devices[row["group"], row["address"]]
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
			continue
		if "spatial" not in device:
			device["spatial"] = {"status": row["status"], "placements": []}
			device["physical"]["notes"] += f" Position: {row['projection']}."
		device["spatial"]["placements"].append(entry)
		if row["status"] == "observed":
			device["spatial"]["status"] = "observed"
			device["physical"]["notes"] += f" `{row['placement_id']}` is not confirmed: {row['reason']}."
	placements.apply(GAME, definition, root)
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		if entry["provenance"]["status"] == "observed":
			device["spatial"]["status"] = "observed"
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, found, raised = placements.report(GAME, definition, root), camera_seed(root), located(root), raised_rows(definition, root)
	devices = placements.devices_by_key(definition)
	unseen = [{"placement_id": p["id"], "reason": f"{reason}. {RESOLUTION}", "x": p["x"], "y": p["y"]} for key, reason in UNSEEN.items() for p in devices[key]["spatial"]["placements"]]
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["placement_count"] += len(raised) + len(unseen)
	data["counts"] = dict(sorted(Counter(group for group, _ in set(PLAN) | set(RAISED) | set(UNSEEN)).items()))
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": f"{row['reason']}. {RESOLUTION}"} for row in raised if row["status"] == "observed"] + [{k: item[k] for k in ("placement_id", "reason")} for item in unseen]
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	if definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	geometry, register_seed = placements.read_seeds(GAME, root)
	data["open_holes"] = register.evaluate(register_seed, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()})["open_holes"]
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "stable": STABLE, "lenses": found["lenses"],
		"parts": {name: {**{k: part[k] for k in ("object", "agrees_with") if k in part}, "photographs": sorted({key for reads in part.get("ends") or [part["reads"]] for key in reads})} for name, part in {**seed["parts"], **seed["unsettled"]}.items()}, "stability": found["stability"], "placements": raised,
		"unseen": unseen, "photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in found["located"]["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	text = placements.report_markdown(GAME, data).rstrip("\n").replace("coils have one placement each, except ", "coils have one placement each, except the two flashers of two domes and ").replace(f"`{RELAY}` with {len(SOCKETS)}", f"`{RELAY}` with {len(SOCKETS) + 3}")
	settled = [row for row in raised["placements"] if row["status"] == "validated"]
	lines = [text, "", "## Empty holes", "", *(f"- ({hole['x']}, {hole['y']}): {hole['part']}." for hole in data["open_holes"]), "", "## Raised parts", "",
		"Pop bumper caps, bulbs on signs, flasher domes and the Bat-O-Meter stand above the board. The camera of each photograph below is fitted to 40 pieces of the board's artwork at their places on the table's playfield picture, "
		"and a part stands where the lines of sight of photographs of one machine meet. A second reader read every part again without knowing the first reading. `tools/photo_camera_stability.py` then solves every camera with all the lenses that its "
		"controls allow, moves the reads by the largest distance between the two readings of the part, and gives the farthest that the part can lie from the table's place (`worst`) and the farthest over all mixtures of the two readings (`mixed`).", "",
		f"The table's place is recorded for every raised part. It is `validated` when the photographs of two machines, each with its own cameras, keep the part within {raised['stable']} of it at worst. For the pop bumpers the second machine's photographs show only the rear "
		f"screw of each cap; there the same screw has to lie at the same place on both machines. {len(settled)} of {len(raised['placements'])} placements pass.", "", raised["lenses"], "",
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | Photographs | x | y | Height | Read error, pixels | Compared with | Worst | Mixed |", "| --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |"]
	for name, part in raised["parts"].items():
		moved, pair = raised["stability"][name], "agrees_with" in part
		lines.append(f"| `{name}` | {', '.join(part['photographs'])} | {moved['x']} | {moved['y']} | {moved['height']} | {moved['read_error_pixels']} | {'`' + part['agrees_with'] + '`' if pair else 'its own place' if 'object' not in part else 'the table'} | "
			f"{moved['apart_worst' if pair else 'worst']} | {moved['apart_mixed' if pair else 'mixed']} |")
	lines += ["", *(f"- `{row['placement_id']}` ({row['x']}, {row['y']}), {row['status']}: {row['projection']}." for row in raised["placements"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

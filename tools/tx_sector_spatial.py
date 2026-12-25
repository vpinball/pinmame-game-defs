"""TX-Sector (1988) placements: a photo register over the retained table's playfield picture, and cameras for the lamps of the plastic ramp."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "gottlieb.tx-sector.1988"
TABLE = "newer-extraction.tx-sector"
MANUAL = "manual.tx-sector"
PHOTOS = "photos.tx-sector.owners"
ARCHIVE = "photo-investigation.tx-sector"
ARCHIVE_REAR = "photo.pinside-2850228"
PHOTO_FOLDER = Path("gottlieb.tx-sector.1988/photos-20261225")
PHOTO_MANIFEST = "9c40f6516ab72542f65ea9aa489d0f662fc6e11bf3b2796bfd99821ba879219b"
CAMERAS = Path("tools/seeds/gottlieb/tx-sector-1988-photo-cameras.json")
CAMERAS_SHA = "bf37681393e9cfd0bd14e4234a2067e824997ed6ed791391855e8cb2a4d8c1d1"
DRAWING = "drawing"

# The holes of the board's general illumination, which relay T switches.
ILLUMINATION = tuple(f"gi-hole-{n}" for n in ("right-rear", "right-spinner", "left-spinner", "left-ramp", "right-ramp", "right-target", "left-target", "left-slingshot", "right-slingshot"))
# Lamp address -> its three sockets on the ramp, in the order of the manual's numbers.
RAMP_LAMPS = {n: tuple(f"ramp-lamp-{n}-{side}" for side in ("left", "rear", "right")) for n in range(15, 20)}
DOME = "corner-dome"
DOME_READ = "corner-dome-foot"

_HOLES = {1: ("45", "left-dome", "upright", "lying", "screw"), 2: ("55", "right-dome", "upright", "lying", "screw"), 5: ("65", "left-ramp", "upper", "lower", "flash-hole"), 6: ("75", "right-ramp", "upper", "lower", "flash-hole")}
_HOLE_COILS = {1: ("coil.top-left-hole-and-left-teleport-flash-circuit", "kickertre"), 2: ("coil.lower-left-hole-and-right-teleport-flash-circuit", "kickertre1"),
	5: ("coil.top-right-hole-and-left-ramp-flash-circuit", "kickerpassagebottom"), 6: ("coil.lower-right-hole-and-right-ramp-flash-circuit", "kickerpassagebottom1")}
_TOP_BANK, _RIGHT_BANK = (40, 50, 60, 70), (41, 51, 61, 71)


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"lane-slot-{n}" for n in (35, 36)}
	plan.update({("switch", n): f"drop-target-{n}" for n in (*_TOP_BANK, *_RIGHT_BANK)})
	plan.update({("switch", n): f"wire-hole-{n}" for n in (43, 44, 63, 73, 74)})
	plan.update({("switch", n): f"kick-hole-{n}" for n in (45, 55, 65, 75)})
	plan.update({("switch", n): f"spot-slot-{n}" for n in (53, 54, 64)})
	plan.update({("switch", 42): "rollover-target-42", ("switch", 46): ("lane-slot-46-left", "lane-slot-46-right"), ("switch", 52): "bumper-5", ("switch", 62): "bumper-6", ("switch", 72): "bumper-7",
		("switch", 56): "trough-switch-screw", ("switch", 57): "tilt-screw", ("switch", 66): "outhole",
		("switch", 76): ("kicking-rubber-left", "kicking-rubber-right", "kicking-target-left", "kicking-target-right", "bank-bay-top", "bank-bay-right", "rubber-hole-76")})
	plan.update({("solenoid", n): (f"kick-hole-{hole}", f"{part}-{place}-{first}", f"{part}-{place}-{second}") for n, (hole, place, first, second, part) in _HOLES.items()})
	plan.update({("solenoid", 3): "bank-slot-right", ("solenoid", 4): "bank-slot-top", ("solenoid", 7): "rollover-target-42", ("solenoid", 9): "outhole"})
	plan.update({("lamp", n): f"insert-{n}" for n in (8, 9, *range(20, 29), *range(30, 47), 50)})
	plan.update({("lamp", 2): "ball-release-cutout", ("lamp", 3): ("insert-3-left", "insert-3-right"), ("lamp", 5): "bumper-5", ("lamp", 6): "bumper-6", ("lamp", 7): "bumper-7",
		("lamp", 10): "warning-hole", ("lamp", 13): "rollover-target-42", ("lamp", 29): ("lock-socket-left", "lock-socket-right"),
		("lamp", 47): ("insert-47-ramp", "insert-47-return"), ("lamp", 51): ("insert-51-ramp", "insert-51-return")})
	return plan


_DROP = "the drop target in its slot, seen with the targets down; the contact that reads it is on the bank below the board"
_HOLE = "the capture hole; the switch's arm reaches into it from the kicker assembly below the board"
_WIRE = "the round hole in the board through which the switch's wire reaches up into the ball's path; the switch itself is below the board"
_LANE = "the slot of the rollover's wire"
_SPOT = "the slot of the spot target; its contacts stand behind it in the same slot"
_BUMPER = "the pop bumper's centre"
_BANK = "the middle of the bank's slot; the reset coil hangs below it and lifts all four targets at once"
_BRACKET = "the holes of the screws that fix the two bulb brackets under the dome, the standing one first. The bulbs themselves stand a little way off the screws"
_RAMP_FLASH = "the two holes in the board under the ramp, the rear one first, in which its bulbs stand"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): _LANE for n in (35, 36, 46)}, **{("switch", n): _DROP for n in (*_TOP_BANK, *_RIGHT_BANK)}, **{("switch", n): _WIRE for n in (43, 44, 63)},
	**{("switch", n): "the hole in the board through which the spinner's wire works its switch below" for n in (73, 74)},
	**{("switch", n): _HOLE for n in (45, 55, 65, 75)}, **{("switch", n): _SPOT for n in (53, 54, 64)}, **{("switch", n): _BUMPER for n in (52, 62, 72)},
	("switch", 42): "the rollover drop target in its slot; the contact that reads it is on the assembly below the board",
	("switch", 56): "the inner fixing screw of the switch below the board. Its blade runs about 0.08 of the width to the left from there and ends at the slot of the trough, which the second ball presses",
	("switch", 57): "the fixing screw of the playboard contact, a weighted leaf switch below the board. The plumb-bob and ball-roll contacts are in the cabinet and have no placement",
	("switch", 66): "the outhole",
	("switch", 76): ("the seven scoring contacts: the left and the right kicking rubber, the left and the right kicking target, the bays behind the top and the right bank in which the banks' rubber switches stand, "
		"and the hole of the top right rubber switch. The contacts themselves stand beside or behind these openings"),
	**{("solenoid", n): f"first the hole that the coil empties, where the coil acts, then {_BRACKET if n in (1, 2) else _RAMP_FLASH}" for n in _HOLES},
	("solenoid", 3): _BANK, ("solenoid", 4): _BANK, ("solenoid", 7): "the drop target that it raises; the coil hangs below the board", ("solenoid", 9): "the outhole, where the coil's arm strikes the ball",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in (8, 9, *range(20, 29), *range(30, 47), 50)},
	("lamp", 2): "the cut-out at the shooter end of the trough, where the coil's arm pushes the ball out",
	("lamp", 3): "the two inserts, the left one first; a bulb stands below each",
	**{("lamp", n): "the pop bumper's centre; the bulb is in the bumper's body" for n in (5, 6, 7)},
	("lamp", 10): "the round hole beside the rollover drop target in which the bulb stands behind its warning shield; the board has no insert for it",
	("lamp", 13): "the drop target that it trips; the coil is below the board",
	("lamp", 29): "the two sockets at the rear edge of the long insert, the left one first; their bulbs reach below it",
	**{("lamp", n): "the insert in front of the spinner and the one at the return lane; a bulb stands below each" for n in (47, 51)},
}
_RAMP = ("the three sockets on the plastic ramp, first the one at the left, then the one at the rear, then the one at the right. The manual's playboard drawing draws each lamp and gives the place; photographs of four machines, "
	"through cameras, put each lamp within 0.02 of it")
RAISED: dict[placements.Key, tuple[str, ...]] = {("lamp", 11): (DOME,), **{("lamp", n): parts for n, parts in RAMP_LAMPS.items()}}
RAISED_NOTES = {("lamp", 11): ("the dome at the corner of the plastic ramp. The manual's playboard drawing draws it and gives the place; photographs of four machines, through cameras, put the foot of the dome within 0.02 of it"),
	**{("lamp", n): _RAMP for n in RAMP_LAMPS}}
RAISED_IDS = {("lamp", 11): ("lamp.ball-in-transit.light11",), **{("lamp", n): tuple(f"lamp.right-ramp-lightshow-{n - 14}-{n - 9}-{n - 4}.l{n}{suffix}" for suffix in ("", "a", "b")) for n in RAMP_LAMPS}}
RAISED_SOURCES = [MANUAL, TABLE, PHOTOS, ARCHIVE, ARCHIVE_REAR]
GI_NOTE = "the nine holes without an insert that no other circuit uses; a socket stands below each"

GAME = placements.Game(
	machine_id=MACHINE_ID, title="TX-Sector (Gottlieb 1988)", driver="txsector", definition=Path("machines/author-ready/gottlieb/tx-sector-1988.json"),
	geometry=Path("tools/seeds/gottlieb/tx-sector-1988-geometry.json"), geometry_sha256="16d5b793ee4b3d31e198d14cb1189d2f48f1d7c971cdd5708ef5f29b3cd6b592",
	register=Path("tools/seeds/gottlieb/tx-sector-1988-photo-register.json"), register_sha256="e71d10e4e32a5df5bcb4b627a28d62cef19509d7e925b561c22b388f7c1bfbe5",
	table=placements.Table(source=TABLE, folder=Path("gottlieb/tx-sector-1988/newer-sg1bson-1-1"), filename="TX-Sector (Gottlieb 1988) SG1bsoN Mod V1.1.vpx",
		sha256="eaab51777892f9a6f79905a840934b775390d01e98bc3469408cff125bcbbad5", size=271892480, manifest_sha256="5633fc402f19af7331ee8d293d2316547b45885420f6ec2a2dca56055b72bbda",
		file_count=3003, byte_count=343628374, script_sha256="37154087cb216dbfb45ab154aa1b9735df90d1cbf35fa87cac6075bd46f448eb", extracted="full-extraction-vpxtool"),
	frame_picture="a flat picture of the whole board that the table draws edge to edge",
	page_sources={"photos-20261225/": PHOTOS, "newer-sg1bson-1-1/": TABLE, "native-pages/": MANUAL},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST),), plan=_plan(), projections=PROJECTIONS,
	extra_sources={**{("switch", n): (MANUAL,) for n in (*_TOP_BANK, *_RIGHT_BANK, 35, 36, *range(42, 47), *range(52, 58), *range(62, 67), *range(72, 77))},
		**{("solenoid", n): (MANUAL,) for n in (1, 2, 3, 4, 5, 6, 7, 9)}, **{("lamp", n): (MANUAL,) for n in (2, 3, *range(5, 11), 13, *range(20, 48), 50, 51)}},
	role_ids=True, id_separator=".",
	published_ids={**{("switch", n): (f"{device}.{suffix}",) for n, device, suffix in (
			(35, "switch.left-return-rollover", "sw35"), (36, "switch.right-return-rollover", "sw36"), (40, "switch.top-drop-target-1", "sw40"), (41, "switch.right-drop-target-1", "sw41"),
			(42, "switch.rollover-drop-target", "sw42"), (43, "switch.left-ramp-rollunder", "sw43"), (44, "switch.right-ramp-rollunder", "sw44"), (45, "switch.top-left-hole", "kickertre"),
			(50, "switch.top-drop-target-2", "sw50"), (51, "switch.right-drop-target-2", "sw51"), (52, "switch.top-left-pop-bumper", "bumper2"), (53, "switch.left-spot-target", "sw53"),
			(54, "switch.right-spot-target", "sw54"), (55, "switch.lower-left-hole", "kickertre1"), (57, "switch.tilt", "playboard-contact"), (60, "switch.top-drop-target-3", "sw60"),
			(61, "switch.right-drop-target-3", "sw61"), (62, "switch.top-right-pop-bumper", "bumper3"), (63, "switch.shooter-ramp-rollunder", "sw63"), (64, "switch.top-spot-target", "sw64"),
			(65, "switch.top-right-hole", "kickerpassagebottom"), (66, "switch.outhole", "drain"), (70, "switch.top-drop-target-4", "sw70"), (71, "switch.right-drop-target-4", "sw71"),
			(72, "switch.bottom-pop-bumper", "bumper1"), (73, "switch.left-spinner", "sw73"), (74, "switch.right-spinner", "sw74"), (75, "switch.lower-right-hole", "kickerpassagebottom1"))},
		("switch", 46): ("switch.outside-rollovers.sw46l", "switch.outside-rollovers.sw46r"),
		**{("solenoid", n): (f"{device}.{suffix}", f"{device}.flash-1", f"{device}.flash-2") for n, (device, suffix) in _HOLE_COILS.items()},
		("solenoid", 7): ("coil.rollover-drop-target-reset.sw42",), ("solenoid", 9): ("coil.outhole.drain",), ("lamp", 2): ("coil.ball-release.ballrelease",),
		("lamp", 5): ("lamp.top-left-pop-bumper-lamp.l5",), ("lamp", 6): ("lamp.top-right-pop-bumper-lamp.l6",), ("lamp", 7): ("lamp.bottom-pop-bumper-lamp.l7",),
		("lamp", 13): ("coil.rollover-drop-target-trip.sw42",)},
	roles={("lamp", 2): "effect", ("lamp", 13): "effect"})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def drawn(root: Path) -> dict[str, dict[str, Any]]:
	"""The lamps of the ramp as the manual's drawing has them, with whether the drawing's controls enclose each."""
	geometry, seed = placements.read_seeds(GAME, root)
	page = seed["pages"][DRAWING]
	pairs = register._pairs(seed, DRAWING, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()})
	transform, corners, out = register.homography(pairs), register.hull([target for _, target in pairs]), {}
	for name, read in camera_seed(root)["drawing_reads"].items():
		x, y = register.project(transform, tuple(page["reads"][read]["pixel"]))
		out[name] = {"read": read, "x": round(x, 3), "y": round(y, 3), "enclosed": register.inside((x, y), corners)}
	return out


def camera_points(root: Path) -> dict[str, register.Point]:
	seed = camera_seed(root)
	return {**{name: tuple(point) for name, point in seed["artwork"].items()}, **{name: (p["x"], p["y"]) for name, p in drawn(root).items()}}


def seen(root: Path) -> dict[str, Any]:
	"""Every lamp of the ramp as the cameras see it; a lamp farther than the limit from its drawn place stops the build."""
	return cameras.evaluate(camera_seed(root), camera_points(root))


def stable(root: Path) -> dict[str, Any]:
	"""How far each lamp moves with the lenses that the controls allow and with the difference between two readers; slow, so tests and --verify-evidence run it."""
	seed = camera_seed(root)
	return stability.measure(seed, camera_points(root), list(seed["parts"]), lens_range="controls")


def raised_rows(root: Path) -> list[dict[str, Any]]:
	places, photographed, rows = drawn(root), seen(root)["parts"], []
	for key, parts in sorted(RAISED.items()):
		for part, name in zip(parts, RAISED_IDS[key], strict=True):
			if not places[part]["enclosed"]:
				raise RuntimeError(f"{part}: the drawing's controls do not enclose it")
			check = photographed[DOME_READ if part == DOME else part]
			rows.append({"group": key[0], "address": key[1], "device_id": name.rsplit(".", 1)[0], "placement_id": name, "part": part, "role": "emitter", "x": places[part]["x"], "y": places[part]["y"],
				"status": "validated", "projection": RAISED_NOTES[key], "offset": check["offset"], "source_refs": RAISED_SOURCES})
	return rows


def illumination_rows(root: Path) -> list[dict[str, Any]]:
	known, rows = placements.positions(GAME, root)["positions"], []
	for number, name in enumerate(ILLUMINATION, 1):
		p = known[name]
		if p["status"] != "validated":
			raise RuntimeError(f"{name}: no page whose controls enclose it confirms it")
		rows.append({"group": "gi", "address": 0, "device_id": "gi.playboard-illumination", "placement_id": f"gi.playboard-illumination.socket-{number}", "position": name, "role": "emitter",
			"x": p["x"], "y": p["y"], "status": "validated", "source_refs": [*p["sources"], MANUAL]})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {d["id"]: d for d in definition["outputs"]}
	for row in (*raised_rows(root), *illumination_rows(root)):
		spatial = devices[row["device_id"]].setdefault("spatial", {"status": "validated", "placements": []})
		spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": "validated", "source_refs": list(row["source_refs"])}})
	for key, note in RAISED_NOTES.items():
		devices[RAISED_IDS[key][0].rsplit(".", 1)[0]]["physical"]["notes"] += f" Position: {note}."
	devices["gi.playboard-illumination"]["physical"]["notes"] += f" Position: {GI_NOTE}."
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, photographed = placements.report(GAME, definition, root), camera_seed(root), seen(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["general_illumination"] = illumination_rows(root)
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "drawing": drawn(root), "parts": photographed["parts"], "stability": seed["stability"], "placements": raised_rows(root), "notes": seed["notes"],
		"other_sets": seed["other_sets"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in photographed["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, illumination = data["raised"], data["general_illumination"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## General illumination", "", f"`gi.playboard-illumination` has {len(illumination)} more placements, all `validated`: {GI_NOTE}.", "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): `{p['position']}`." for p in illumination), "",
		"## Lamps of the plastic ramp", "",
		f"{len(raised['placements'])} more placements belong to the fifteen lamps on the plastic ramp and the dome at its corner. They stand above the board, so no bare board shows them. Each takes its place from the one playboard drawing of the manual, "
		f"which draws the lamp itself; the drawing's controls enclose all of them. {len(raised['photos'])} photographs of four machines check that: a camera is fitted to each, two readers read every lamp without seeing the other's reads, "
		f"and the place where the sight lines meet has to lie within {raised['limit']} of the drawn one. All placements are `validated`.", "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Lamp | Drawn x | Drawn y | Seen x | Seen y | Height | Photographs | Largest misfit, pixels | Offset | Worst | Mixed |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		place, moved = raised["drawing"][p["object"]], raised["stability"]["parts"][name]
		lines.append(f"| {name} | {place['x']} | {place['y']} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {p['offset']} | {moved['worst']} | {moved['mixed']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "Other sets of photographs, with the same limit:", "", *(f"- {text}" for text in raised["other_sets"]), "",
		*(f"Not used: {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

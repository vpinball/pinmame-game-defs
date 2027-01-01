"""Genesis (1986) placements: a photo register over the retained table's playfield picture, and cameras for the parts above and below the board."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "gottlieb.genesis.1986"
TABLE = "vpx-extraction.genesis"
MANUAL = "manual.genesis"
PHOTOS = "photos.genesis.owners"
PHOTO_FOLDER = Path("gottlieb.genesis.1986/pinside")
PHOTO_MANIFEST = "2156b56ede4e8d9230f8c61fd11af82e7cf6c7a3c7dc21da20d43ed4b518ab51"
CAMERAS = Path("tools/seeds/gottlieb/genesis-1986-photo-cameras.json")
CAMERAS_SHA = "ab83aa4169feea1cf3d22739382e71e8b831521feb4a6e29b0832f48363d14ca"
PICTURE = "playfield-picture"

# A part that the cameras see on the board -> its hole on the scanned board, which gives the recorded place.
HOLES = {**{name: name for name in ("bumper-top-left", "bumper-top-right", "bumper-bottom-left", "bumper-bottom-right")}, "left-flipper": "left-flipper-hole", "right-flipper": "right-flipper-hole"}
BUMPERS = ("bumper-top-left", "bumper-top-right", "bumper-bottom-left", "bumper-bottom-right")
# The holes of the board's general illumination, which relay T switches; its other bulbs are in the pop bumpers.
ILLUMINATION = tuple(f"gi-hole-{n}" for n in ("top-1", "top-2", "top-3", "top-4", "behind-bumpers", "right-side", "below-bumpers", "above-right-target", "above-left-target", "left-kicking-rubber", "right-kicking-rubber")) + ("left-target-corner", "right-target-corner")
ROBOT_BULBS = tuple(f"{side}-bulb-{n}" for side in ("left", "right") for n in range(1, 6))
WINDOWS = {15: ("arms", "blue"), 16: ("legs", "green"), 17: ("brain", "orange"), 18: ("body", "red")}
LETTERS = {number: f"{part}-{letter}" for number, (part, letter) in enumerate(((p, c) for p in ("arms", "brain", "body", "legs") for c in p), 28)}
_ARROWS = {2: "extra-ball", 3: "shoot-again", 5: "vari-target-10k", 6: "vari-target-20k", 7: "vari-target-30k", 8: "vari-target-40k", 9: "drop-target-1", 10: "drop-target-2", 11: "drop-target-3", 19: "spot-letter",
	20: "arms-letter", 21: "legs-letter", 22: "left-brain-letter", 23: "right-brain-letter", 24: "lifeforce-generator", 25: "top-lane-a", 26: "top-lane-b", 27: "top-lane-c", 45: "left-special", 46: "right-special"}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): "vari-target-slot-front" for n in (40, 50, 60, 70)}
	plan.update({("switch", 41): "drop-target-1", ("switch", 51): "drop-target-2", ("switch", 61): "drop-target-3", ("switch", 42): "top-lane-1", ("switch", 52): "top-lane-2", ("switch", 62): "top-lane-3",
		("switch", 43): "top-left-hole", ("switch", 73): "top-right-kicker-hole", ("switch", 44): ("left-return-slot", "right-return-slot"), ("switch", 45): "left-target-opening", ("switch", 65): "right-target-opening",
		("switch", 53): "left-lane-slot", ("switch", 63): "right-lane-slot", ("switch", 54): "left-outlane-slot", ("switch", 64): "right-outlane-slot", ("switch", 55): "outhole-slot", ("switch", 57): "playboard-contact",
		("switch", 72): ("left-kicking-rubber-slot", "right-kicking-rubber-slot"), ("switch", 74): "trough-slot",
		("solenoid", 1): "vari-target-slot-front", ("solenoid", 2): "top-right-kicker-hole", ("solenoid", 4): ("left-ramp-flash-hole-rear", "left-ramp-flash-hole-front"), ("solenoid", 5): "top-left-hole",
		("solenoid", 6): "drop-target-2", ("solenoid", 7): ("right-ramp-flash-hole-rear", "right-ramp-flash-hole-front"), ("solenoid", 9): "outhole-slot",
		("lamp", 14): "ball-release-opening", ("lamp", 47): ("insert-47-outlane", "insert-47-target"), ("lamp", 51): ("insert-51-outlane", "insert-51-target")})
	plan.update({("lamp", n): f"insert-{n}" for n in _ARROWS})
	return plan


_VARI = "the front end of the slot in which the vari-target travels, where the target rests; the four contacts are on the assembly below the board"
_DROP = "the drop target in its slot; the contact that reads it is on the bank below the board"
_LANE = "the slot of the rollover's wire"
_RAMP = "the two holes in the board under the ramp, the rear one first, in which its bulbs stand"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): _VARI for n in (40, 50, 60, 70)}, **{("switch", n): _DROP for n in (41, 51, 61)}, **{("switch", n): _LANE for n in (42, 52, 62, 44, 53, 54, 64)},
	("switch", 63): "the slot through which the rollunder's wire reaches up into the lane; the switch itself is below the board",
	("switch", 43): "the hole in which the ball comes to rest", ("switch", 73): "the hole in which the ball comes to rest",
	("switch", 45): "the opening of the kicking target, behind whose rubber the contact stands", ("switch", 65): "the opening of the kicking target, behind whose rubber the contact stands",
	("switch", 55): "the slot of the outhole", ("switch", 57): "the playboard's own tilt contact, a weighted leaf switch below the board. The plumb-bob and ball-roll contacts are in the cabinet and have no placement",
	("switch", 72): "the slots of the two kicking rubbers, the left one first, in which the scoring contacts stand",
	("switch", 74): "the slot in the trough through which the second ball presses the switch",
	("solenoid", 1): "the front end of the vari-target's slot, where the coil lets the target return to; the coil is on the assembly below the board",
	("solenoid", 2): "the hole that the coil empties", ("solenoid", 5): "the hole that the coil empties",
	("solenoid", 4): _RAMP, ("solenoid", 7): _RAMP, ("solenoid", 6): "the middle one of the three drop targets, which the coil below the board raises at once", ("solenoid", 9): "the slot of the outhole, where the coil's arm strikes the ball",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in _ARROWS},
	("lamp", 14): "the cut-out at the shooter end of the trough, where the coil's lever pushes the ball out",
	**{("lamp", n): "the insert at the outside lane and the one in front of the kicking target; a bulb stands below each" for n in (47, 51)},
}

# Placements that the cameras settle: (group, address) -> (device id, [(placement id, part)], what the place means).
RAISED: dict[placements.Key, tuple[str, tuple[tuple[str, str], ...], str]] = {
	("switch", 71): ("switch.pop-bumpers", tuple((f"switch.pop-bumpers.bumper-{n}", part) for n, part in enumerate(BUMPERS, 1)),
		"the centres of the four pop bumpers, which are their holes in the board: top left, top right, bottom left, bottom right"),
	("switch", 75): ("switch.flipper-lane-change", (("switch.flipper-lane-change.right-flipper", "right-flipper"),), "the shaft of the right flipper, which closes the contact below the board"),
	("lamp", 13): ("relay.aux-lamp", tuple((f"relay.aux-lamp.{part}", part) for part in ROBOT_BULBS),
		"the ten bulbs of the playboard's auxiliary lamps, five down each side of the robot's window, the rearmost first on each side. They hang below the board; photographs of three machines place them through cameras, the rearmost right one photographs of one machine. The relay itself is below the board and has no placement"),
	**{("lamp", n): (f"lamp.regenerator-{colour}", ((f"lamp.regenerator-{colour}.l{n}", f"{part}-window"),),
		"the coloured window with its lettering at the rear edge of the robot's window. It lies below the board, next to or under the other window of its side; photographs of three machines place it through cameras") for n, (part, colour) in WINDOWS.items()},
	**{("lamp", n): (f"lamp.{name}", ((f"lamp.{name}.l{n}", f"letter-{n}"),),
		"the letter on the upright panel behind the board's rear edge. Photographs of four machines place it through cameras, on the plane of the panel") for n, name in LETTERS.items()},
}
GI_NOTE = ("the eleven lamp holes without an insert that no other circuit uses, the bulbs in the corners behind the two kicking targets, and the centres of the four pop bumpers, whose bulbs are in their bodies")

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Genesis (Gottlieb 1986)", driver="genesis", definition=Path("machines/author-ready/gottlieb/genesis-1986.json"),
	geometry=Path("tools/seeds/gottlieb/genesis-1986-geometry.json"), geometry_sha256="f7f567317ed7d92b61ba549ad7e0c6065c4bff401a1b84fd83a44e6c5138d380",
	register=Path("tools/seeds/gottlieb/genesis-1986-photo-register.json"), register_sha256="019fcd304891e54352528ab04a590b2d9185e81dc13ea3376b4f4f2d1575413f",
	table=placements.Table(source=TABLE, folder=Path("gottlieb/genesis-1986"), filename="source/Genesis (Gottlieb 1986) 1.0.vpx",
		sha256="100bd3b4f600b0bf905310fd499a94d751defdb361b245e09c483fb3d6f686fb", size=63459328, manifest_sha256="2a25a32413a9cd5178f65e6b7aeec0dee9873204d48d08d3d656ec706b9b5e15",
		file_count=1663, byte_count=133085824, script_sha256="d6bbd663fcd63dadf99942d848280ba0c4d2beaefc4954e8e82c1edfd6f4d969"),
	frame_picture="a scan of a bare board that the table draws edge to edge",
	page_sources={"genesis.1986/pinside/": PHOTOS, "GenisisPF.png": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST),), plan=_plan(), projections=PROJECTIONS,
	extra_sources={**{("switch", n): (MANUAL,) for n in (*range(40, 46), *range(50, 56), 57, *range(60, 66), 70, 72, 73, 74)}, **{("solenoid", n): (MANUAL,) for n in (1, 2, 4, 5, 6, 7, 9)},
		**{("lamp", n): (MANUAL,) for n in (*_ARROWS, 14, 47, 51)}},
	role_ids=True, id_separator=".",
	published_ids={**{("switch", n): (f"{device}.{suffix}",) for n, device, suffix in (
			(40, "switch.vari-target-1", "varitarget1"), (50, "switch.vari-target-2", "varitarget2"), (60, "switch.vari-target-3", "varitarget3"), (70, "switch.vari-target-4", "varitarget4"),
			(41, "switch.drop-target-1", "dt1"), (51, "switch.drop-target-2", "dt2"), (61, "switch.drop-target-3", "dt3"), (42, "switch.top-lane-a", "toplane1"), (52, "switch.top-lane-b", "toplane2"),
			(62, "switch.top-lane-c", "toplane3"), (43, "switch.arms-lock", "armslock"), (73, "switch.legs-lock", "legslock"), (45, "switch.left-kicking-target", "leftkick2"), (65, "switch.right-kicking-target", "rightkick2"),
			(53, "switch.left-lane", "leftlane"), (63, "switch.right-lane", "sw63"), (54, "switch.left-outlane", "leftoutlane"), (64, "switch.right-outlane", "rightoutlane"), (55, "switch.outhole", "drain"),
			(57, "switch.tilt", "playboard-contact"), (74, "switch.trough-ball-2", "trough-slot"))},
		("switch", 44): ("switch.return-inlanes.left-inlane", "switch.return-inlanes.right-inlane"), ("switch", 72): ("switch.slingshots.left-slingshot", "switch.slingshots.right-slingshot"),
		("solenoid", 1): ("coil.vari-target-reset.varitarget",), ("solenoid", 2): ("coil.legs-lock-kicker.legslock",), ("solenoid", 4): ("flasher.left-ramp-flashers.fl2", "flasher.left-ramp-flashers.fl3"),
		("solenoid", 5): ("coil.arms-lock-kicker.armslock",), ("solenoid", 6): ("coil.drop-target-bank-reset.dt-mean",), ("solenoid", 7): ("flasher.right-ramp-flashers.fr2", "flasher.right-ramp-flashers.fr3"),
		("solenoid", 9): ("coil.outhole-kicker.drain",), ("lamp", 14): ("coil.ball-release.ballrelease",), **{("lamp", n): (f"lamp.{name}.l{n}",) for n, name in _ARROWS.items()},
		("lamp", 47): tuple(f"lamp.right-outlane-50k-and-left-kicker-10k.l47{s}" for s in ("", "b")), ("lamp", 51): tuple(f"lamp.left-outlane-50k-and-right-kicker-10k.l51{s}" for s in ("", "b"))},
	roles={("lamp", 14): "effect", ("solenoid", 4): "emitter", ("solenoid", 7): "emitter"})


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def holes(root: Path) -> dict[str, dict[str, Any]]:
	"""The holes of the pop bumpers and flipper shafts on the scanned board, by the name under which the cameras see the part."""
	page = placements.read_seeds(GAME, root)[1]["pages"][PICTURE]
	size = (page["image"]["width"], page["image"]["height"])
	return {part: {"read": read, "x": round(page["reads"][read]["pixel"][0] / size[0], 3), "y": round(page["reads"][read]["pixel"][1] / size[1], 3)} for part, read in HOLES.items()}


def camera_points(root: Path) -> dict[str, register.Point]:
	return {**{name: tuple(point) for name, point in camera_seed(root)["artwork"].items()}, **{name: (p["x"], p["y"]) for name, p in holes(root).items()}}


def seen(root: Path) -> dict[str, Any]:
	"""Every part as the cameras see it; a part farther than the limit from its hole in the board stops the build."""
	return cameras.evaluate(camera_seed(root), camera_points(root))


def stable(root: Path) -> dict[str, Any]:
	"""How far each part moves with the lenses that the controls allow and with the difference between two readers; slow, so only a test runs it."""
	seed = camera_seed(root)
	return stability.measure(seed, camera_points(root), list(seed["parts"]), lens_range="controls")


def raised_rows(root: Path) -> list[dict[str, Any]]:
	known, photographed, rows = holes(root), seen(root)["parts"], []
	for key, (device, parts, note) in sorted(RAISED.items()):
		for name, part in parts:
			place = known.get(part, photographed[part])
			rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": name, "part": part, "role": "effect" if key == ("lamp", 13) else placements.ROLES[key[0]], "x": place["x"], "y": place["y"], "status": "validated",
				"projection": note, **({"offset": photographed[part]["offset"]} if part in known else {}), "source_refs": [*([TABLE] if part in known else []), PHOTOS, MANUAL]})
	return rows


def illumination_rows(root: Path) -> list[dict[str, Any]]:
	known, scanned, rows = placements.positions(GAME, root)["positions"], holes(root), []
	for number, name in enumerate((*ILLUMINATION, *BUMPERS), 1):
		p = known[name] if name in known else {**scanned[name], "status": "validated", "sources": [TABLE, PHOTOS]}
		if p["status"] != "validated":
			raise RuntimeError(f"{name}: no page whose controls enclose it confirms it")
		rows.append({"group": "gi", "address": 0, "device_id": "gi.playboard-illumination", "placement_id": f"gi.playboard-illumination.{name.removeprefix('gi-hole-')}", "position": name, "role": "emitter",
			"x": p["x"], "y": p["y"], "status": "validated", "source_refs": [*p["sources"], MANUAL]})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {d["id"]: d for d in (*definition["inputs"], *definition["outputs"])}
	for row in (*raised_rows(root), *illumination_rows(root)):
		spatial = devices[row["device_id"]].setdefault("spatial", {"status": "validated", "placements": []})
		spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": "validated", "source_refs": list(row["source_refs"])}})
	for device, _, note in RAISED.values():
		devices[device]["physical"]["notes"] += f" Position: {note}."
	devices["gi.playboard-illumination"]["physical"]["notes"] += f" Position: {GI_NOTE}."
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, photographed = placements.report(GAME, definition, root), camera_seed(root), seen(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["general_illumination"] = illumination_rows(root)
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "holes": holes(root), "parts": photographed["parts"], "stability": seed["stability"], "placements": raised_rows(root), "notes": seed["notes"],
		"controls_from": seed["controls_from"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values}
			for key, values in photographed["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised, illumination = data["raised"], data["general_illumination"]
	machines = len({p["machine"] for p in raised["photos"].values()})
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## General illumination", "", f"`gi.playboard-illumination` has {len(illumination)} more placements, all `validated`: {GI_NOTE}.", "",
		*(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): `{p['position']}`." for p in illumination), "",
		"## Parts above and below the board", "",
		f"{len(raised['placements'])} more placements belong to parts that a homography of the board cannot place: the pop bumpers and the right flipper, the lamps in the robot's window below the board, and the letters on the panel behind it. "
		f"{len(raised['photos'])} photographs of {machines} machines show them. A camera is fitted to each, two readers read every part without seeing the other's reads, and the place is where the sight lines meet. "
		f"Where the board has a hole for the part, the hole on the scanned board is the recorded place and the cameras have to agree with it within {raised['limit']}. All placements are `validated`.", "",
		raised["controls_from"], "", *(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		f"No sight line may miss its part by more than {raised['pixel_limit']} pixels.", "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Offset from the hole | Worst | Mixed |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {p.get('offset', '-')} | {moved['worst']} | {moved['mixed']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", *(f"Not used: {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

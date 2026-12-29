"""RoboCop (Data East 1989) placements: a photo register over the retained table's playfield picture, and cameras for the parts above the board and on the back panel."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

MACHINE_ID = "data-east.robocop.1989"
TABLE = "vpx-table.robocop-drakkon-mod-1.2"
SCRIPT = "vpx-script.robocop-drakkon-mod-1.2"
MANUAL = "manual.data-east.robocop.1989"
PHOTOS = "photos.robocop.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "6d5dd542b9cc355c4012a6ae769a87f822c54aa97cc6e8705e658efa380c15f8"
RENDER_MANIFEST = "23c118cdb37744054bfffbec2b2b86a397eb5e0a5407c88b9e749b435e0422bf"
CAMERAS = Path("tools/seeds/data-east/robocop-1989-photo-cameras.json")
CAMERAS_SHA = "f3c1196861132fbaf16c2040145285b997c9262f3ac8115be815d2b6ba42f757"
GAME_RELAY = 11

# The playfield's holes for general illumination, then the bulb in each turbo bumper.
ILLUMINATION = (*(f"gi-hole-{n:02d}" for n in range(1, 27)), "bumper-46", "bumper-47", "bumper-48")
FLASH_SOCKETS = {9: ("serve-flash-rear", "serve-flash-front"), 12: ("protect-flash-left", "protect-flash-right"), 13: ("uphold-flash-right", "uphold-flash-left")}
# In the order of the published ids: from the front of the ramp to its rear.
RAMP_FLASHES = {14: tuple(f"ramp-insert-red-{n}" for n in (3, 2, 1)), 15: tuple(f"ramp-insert-blue-{n}" for n in (3, 2, 1))}
COILS = {16: "lane-slot-17", 17: "bumper-48", 18: "left-slingshot-arm", 19: "bumper-46", 21: "right-slingshot-arm", 22: "bumper-47", 25: "outhole-blade", 26: "ball-release-arm",
	27: "eject-hole-28", 28: "eject-hole-29", 29: "eject-hole-30", 30: "kicker-hole-45"}
FLASHES = (*range(1, 7), *FLASH_SOCKETS, *RAMP_FLASHES)
INSERTS = (*range(1, 41), 44, 45, 46, 49, 50, 51)


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"lane-slot-{n}" for n in (14, 17, 18, 19, 20, 25, 26, 27)}
	plan.update({("switch", n): f"trough-switch-{n}" for n in (11, 12, 13)})
	plan.update({("switch", n): f"eject-hole-{n}" for n in (28, 29, 30)})
	plan.update({("switch", 40 + n): f"yellow-target-{n}" for n in (1, 2, 3)})
	plan.update({("switch", n): f"bumper-{n}" for n in (46, 47, 48)})
	plan.update({("switch", 10): "outhole-blade", ("switch", 23): "trap-ball-slot", ("switch", 37): "ten-point-hole-top", ("switch", 38): "ten-point-hole-bottom", ("switch", 44): "spinner-hole", ("switch", 45): "kicker-hole-45",
		("switch", 21): ("left-slingshot-hole-rear", "left-slingshot-hole-front"), ("switch", 22): ("right-slingshot-hole-rear", "right-slingshot-hole-front")})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	plan.update({("lamp", n): "insert-47-48" for n in (47, 48)})
	plan.update({("lamp", n): f"ball-guide-hole-{n}" for n in range(52, 56)})
	plan.update({("lamp", n): f"ladder-lamp-{n}" for n in range(57, 63)})
	plan.update({("solenoid", n): f"ladder-flash-{n}" for n in range(1, 7)})
	plan.update({("solenoid", n): names for n, names in {**FLASH_SOCKETS, **RAMP_FLASHES, GAME_RELAY: ILLUMINATION, **COILS}.items()})
	return plan


_LANE = "the slot of the rollover's wire"
_TROUGH = "the point where the switch's wire enters the ball trough; the switch stands beside it below the board"
_EJECT = "the eject hole; the switch's arm reaches into it from the assembly below the board"
_BUMPER = "the turbo bumper's centre"
_YELLOW = "the two rivets that hold the target in its bank, seen from below; the face stands just in front of them"
_SLING = "the two holes for the leaf switches behind the slingshot's rubber, the rear one first"
_TEN = "the round hole through which the switch's wires pass; the two-leaf standup stands on the board beside it"
_KICK = "the eject hole, where the coil's arm strikes the ball; the coil hangs below the board"
_ARM = "the slot of the slingshot's arm; the coil hangs below the board"
_LADDER = "the socket on the bracket below the board, beside the flash lamp of the same step, under one insert"
_BRIGHT = "the flash lamp's socket on the bracket below the board, under the insert"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): _LANE for n in (14, 17, 18, 19, 20, 25, 26, 27)}, **{("switch", n): _TROUGH for n in (11, 12, 13)}, **{("switch", n): _EJECT for n in (28, 29, 30)},
	**{("switch", n): _YELLOW for n in (41, 42, 43)}, **{("switch", n): _BUMPER for n in (46, 47, 48)}, **{("switch", n): _SLING for n in (21, 22)}, **{("switch", n): _TEN for n in (37, 38)},
	("switch", 10): "the free end of the switch's blade, which reaches over the outhole",
	("switch", 23): "the slot of the target; its contacts stand behind it",
	("switch", 44): "the hole through which the spinner's wire works the switch below the board",
	("switch", 45): "the kicker hole; the switch's arm reaches into it from below",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS},
	**{("lamp", n): ("the one insert that lamps 47 and 48 share. Each has a socket of its own on a bracket below it, one green and one orange; the brackets can be bent, and their bulbs stand elsewhere on each machine photographed, "
		"so both lamps take the insert's place") for n in (47, 48)},
	**{("lamp", n): "the hole in the board in which the bulb stands below the ball guide" for n in range(52, 56)}, **{("lamp", n): _LADDER for n in range(57, 63)},
	**{("solenoid", n): _LADDER.replace("beside the flash lamp", "beside the matrix lamp") for n in range(1, 7)},
	("solenoid", 9): f"{_BRIGHT}, the rear lamp first", ("solenoid", 12): f"{_BRIGHT}, the left lamp first", ("solenoid", 13): f"{_BRIGHT}, the right lamp first",
	**{("solenoid", n): f"the three {colour} inserts in front of the right ramp, the front one first; a bulb stands below each" for n, colour in ((14, "red"), (15, "blue"))},
	("solenoid", 11): "the 26 holes in the board that carry a socket of the general illumination, then one bulb in the left, the center and the right turbo bumper",
	("solenoid", 16): "the slot of the lane's rollover. The coil stands behind the foot of the lane, about 0.05 of the board's length in front of the slot, and throws the ball back up the lane over it",
	("solenoid", 25): "the outhole, at the end of the switch's blade; the coil below it kicks the ball from there into the trough",
	("solenoid", 26): "the end of the arm that lifts the ball out of the trough into the shooter lane; the coil hangs below the board",
	**{("solenoid", n): _KICK for n in (27, 28, 29)}, ("solenoid", 30): "the kicker hole, from which the coil drives the ball upwards",
	**{("solenoid", n): f"{_BUMPER}; the coil is in its body below the board" for n in (17, 19, 22)}, **{("solenoid", n): _ARM for n in (18, 21)},
}


def _ids(kind: str, n: int, form: str = "placement", count: int = 1) -> tuple[str, ...]:
	device = {"switch": "switch.matrix", "lamp": "lamp.matrix", "solenoid": "coil.driver"}[kind]
	return tuple(f"{device}-{n}.{form}-{number}" for number in range(1, count + 1))


PLAN = _plan()
_FORMS = {("switch", 21): "sensor", ("switch", 22): "sensor", ("solenoid", GAME_RELAY): "socket", **{("solenoid", n): "socket" for n in FLASH_SOCKETS}}
# Parts above the board or on the back panel -> (part in the camera seed, what it is).
RAISED: dict[placements.Key, tuple[str, str]] = {
	("switch", 32): ("right-ramp-switch", "the black switch at the exit of the plastic ramp, where its wire comes out"),
	**{("switch", n): (f"green-target-{n}", "the middle of the target's face") for n in range(33, 37)},
	("lamp", 63): ("left-gun-tip", "the tip of ED-209's gun on the left"), ("lamp", 64): ("right-gun-tip", "the tip of ED-209's gun on the right"),
	("solenoid", 7): ("left-ramp-dome", "the cap of the red dome over the bulb"),
	**{("lamp", n): (f"panel-{colour}", f"the {colour} lens on the upright panel behind the board, whose rear edge gives y") for n, colour in ((41, "red"), (42, "yellow"), (43, "green"))},
}
_RAISED_FORMS = {("solenoid", 7): "socket"}
RAMP_31 = ("the switch stands at the exit of the plastic left ramp. On ten photographs, through cameras, its wire comes out at (0.085, 0.164), 0.027 to the left of the table's trigger. That point lies left of and behind every flat part "
	"that the photographs show, so no control encloses it, and nothing else measures it. The recorded place is the trigger of the retained table")
FLASH_08 = ("the lamp stands on the plastic left ramp, behind the decal of the police car. On an owner's loose ramp the socket is riveted there, and its wires are brown and violet with a grey stripe: the BRN +32VL and the VIO-GRY of PPB connector J9 pin 12 "
	"that the coil schematic leads to Top Left. The same decal stands on all six machines photographed. By eye, its place on them puts the socket at about (0.17, 0.115), 0.01 from the table's light, but no flat part of the board shows to the left of or behind it, "
	"so no control encloses it. Some machines carry another flash socket on the blue plastic below ED-209, whose wiring no photograph shows. The recorded place is the light of the retained table")
# Nothing whose controls enclose them confirms these two; they keep the retained table's object.
OPEN: dict[placements.Key, tuple[str, float, float, str, str]] = {
	("switch", 31): ("sw31", 107.0, 372.5, RAMP_31, "A photograph of the fitted left ramp that also shows flat parts of the board to the left of and behind its exit, or a dimensioned drawing of the ramp."),
	("solenoid", 8): ("F8", 170.0, 273.0, FLASH_08, "The same photograph or drawing as for switch 31, with the socket or the decal read on it."),
}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="RoboCop (Data East 1989)", driver="robo_a34", definition=Path("machines/partial/data-east/robocop-1989.json"),
	geometry=Path("tools/seeds/data-east/robocop-1989-geometry.json"), geometry_sha256="f4c8d5b53fd9e85caa425481291e67ffd9abe1ad053b9fbdf621fac64524226a",
	register=Path("tools/seeds/data-east/robocop-1989-photo-register.json"), register_sha256="b5beac3bd163d135fc765af76112e9612ba25d15aebf8dad41375ff341f1d6ce",
	table=placements.Table(source=TABLE, folder=Path("data-east/robocop-1989"), filename="Robocop (Data East 1989)_drakkon(mod_1.2).vpx",
		sha256="e6f5545be1155856bd684f13e3910c378f7d6f3689425e3696b7329eb65e8ab8", size=70033408, manifest_sha256="d8e39c447f5c0bba1919fd94adcf5ed7213f40fb40ef19aba546e5907ef8c78f",
		file_count=2064, byte_count=94583062, script_sha256="00abf00a3f2e9cc3977e1053765902071a7caf381407b58ad09c4bef8abe3dd8", extracted="vpxtool-extract"),
	frame_picture="a redrawn picture of the whole board that the table draws edge to edge",
	page_sources={"photos-20261226/": PHOTOS, "vpxtool-extract/": TABLE, "manual-renders-20261226/": MANUAL},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20261226", PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "manual-renders-20261226", RENDER_MANIFEST)),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	published_ids={key: _ids(*key, _FORMS.get(key, "placement"), 1 if isinstance(names, str) else len(names)) for key, names in PLAN.items()},
	roles={("solenoid", n): "emitter" for n in (*FLASHES, GAME_RELAY)})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def seen(root: Path) -> dict[str, Any]:
	"""Every part above the board as the cameras see it; a part outside the controls stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, {name: tuple(point) for name, point in seed["artwork"].items()})


def stable(root: Path) -> dict[str, Any]:
	"""How far each part moves with the lenses that the controls allow and with the difference between two readers; slow, so tests run it only with the retained evidence."""
	seed = camera_seed(root)
	return stability.measure(seed, {name: tuple(point) for name, point in seed["artwork"].items()}, list(seed["parts"]), lens_range="controls")


def _role(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" else ROLES[key[0]]


def raised_rows(root: Path) -> list[dict[str, Any]]:
	seed, rows = camera_seed(root), []
	parts, moved = seen(root)["parts"], seed["stability"]["parts"]
	for key, (part, what) in sorted(RAISED.items()):
		place, panel = parts[part], seed["parts"][part].get("panel", False)
		reach = moved[part]["worst_along" if panel else "worst"]
		others = {name: parts[name] for name, item in seed["parts"].items() if item.get("agrees_with") == part}
		if panel and not others:
			raise RuntimeError(f"{part}: no second machine confirms a lamp of the back panel")
		if max([reach, *(moved[name]["worst_along"] for name in others), *(abs(p["x"] - place["x"]) for p in others.values())]) > seed["limit"]:
			raise RuntimeError(f"{part}: it moves farther than {seed['limit']}")
		note = f"{what}, {place['height']} units above the board"
		if panel:
			second, third = (round(abs(p["x"] - place["x"]), 3) for p in others.values())
			xs = [p["x"] for p in others.values()]
			note += f". Photographs of three machines with separate fits put it at x {place['x']}, {xs[0]} and {xs[1]}, {second} and {third} from the recorded place"
		else:
			note += f", from {place['photos']} photographs through cameras; it moves by at most {reach} with the lens and the readers"
		rows.append({"group": key[0], "address": key[1], "device_id": _ids(*key)[0].rsplit(".", 1)[0], "placement_id": _ids(*key, _RAISED_FORMS.get(key, "placement"))[0], "part": part, "role": _role(key),
			"x": place["x"], "y": round(place["y"] + seed["board_rear_edge"], 3), "status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	return rows


def open_rows(root: Path) -> list[dict[str, Any]]:
	table, rows = GAME.table.source, []
	for key, (name, x, y, why, path) in sorted(OPEN.items()):
		rows.append({"group": key[0], "address": key[1], "device_id": _ids(*key)[0].rsplit(".", 1)[0], "placement_id": _ids(*key)[0], "object": name, "role": _role(key), "x": round(x / 952, 6), "y": round(y / 2256, 6),
			"status": "observed", "reason": why, "would_resolve": path, "source_refs": [table, SCRIPT, PHOTOS, MANUAL]})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {d["id"]: d for kind in ("inputs", "outputs") for d in definition[kind]}
	for row in (*raised_rows(root), *open_rows(root)):
		device = devices[row["device_id"]]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		device["spatial"] = {"status": row["status"], "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": list(row["source_refs"])}}]}
		device["physical"]["notes"] += f" Position: {row['projection']}." if "projection" in row else f" Position not confirmed: {row['reason']}."
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, photographed, still_open = placements.report(GAME, definition, root), camera_seed(root), seen(root), open_rows(root)
	if definition["coverage"]["status"] != "partial" or definition["coverage"]["missing"] != ["spatial_placement"]:
		raise RuntimeError("two placements are open, so spatial_placement and nothing else is missing")
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"], "placements": raised_rows(root),
		"notes": seed["notes"], "other_sets": seed["other_sets"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["unresolved"] = [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in still_open]
	data["blockers"] = [{"dimension": "spatial_placement", "devices": [row["device_id"]], "x": row["x"], "y": row["y"], "reason": row["reason"], "would_resolve": row["would_resolve"]} for row in still_open]
	data["conflicts"] = []
	return data


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, {key: value for key, value in data.items() if key != "unresolved"} | {"unresolved": []}).rstrip("\n"), "", "## Parts above the board and on the back panel", "",
		f"{len(raised['placements'])} more placements, all `validated`, come from photographs through cameras: {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines, read by two readers who did not see each other's reads. "
		f"A part has to lie inside the controls and stay within {raised['limit']} of its place.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y of the table | Height | Photographs | Largest misfit, pixels | Worst | Mixed | Worst along the panel |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {round(p['y'] + 0.052, 3)} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {moved['worst']} | {moved['mixed']} | {moved.get('worst_along', '-')} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]), "",
		"Other sets of photographs, for comparison:", "", *(f"- {text}" for text in raised["other_sets"]), "", *(line for name, reason in raised["not_used"].items() for line in (f"Not used: {name}: {reason}", "")),
		"## Blockers", "", "The machine stays `partial` for two placements, both `observed`.", ""]
	for row in data["blockers"]:
		lines += [f"### `{row['devices'][0]}`", "", f"At ({row['x']}, {row['y']}): {row['reason']}.", "", f"Would resolve: {row['would_resolve']}", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

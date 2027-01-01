"""Hook (Data East 1992) placements: a photo register over the retained table's playfield picture and cameras for the parts above the board. The record stays partial; ``BLOCKERS`` says which places are open and what would settle them."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as stability
import photo_cameras as cameras
import photo_register_placements as placements

register = placements.register

MACHINE_ID = "data-east.hook.1992"
SLUG = "hook-1992"
TABLE = "vpx-table.hook-1992-javier-1.0"
MANUAL = "manual.data-east.hook.1992"
PHOTOS = "photos.hook-1992.owners"
EVIDENCE = Path(MACHINE_ID)
PHOTO_MANIFEST = "5d9f603a8f495260936d06e39af7081a53804b17e7ebf17491a61026cbc05e28"
CAMERAS = Path(f"tools/seeds/data-east/{SLUG}-photo-cameras.json")
CAMERAS_SHA = "fecbd2e1cac4a031e19f3f87d51907a6187b73c81b16b8e8e19ddf52d051dae6"
ILLUMINATION_RELAY = 11

# Ids that the record had before it was curated. They stay, also where the name they came from was wrong; the other devices get an id from their address.
SWITCH_IDS = {
	1: "switch.tilt-plumb-bob", 10: "switch.trough-entry-drain", 11: "switch.trough-3-nearest-shooter", 12: "switch.trough-2", 13: "switch.trough-1-nearest-drain", 14: "switch.plunger-lane-shooter-lane",
	17: "switch.top-lane-left", 18: "switch.top-lane-center", 19: "switch.top-lane-right", 20: "switch.stand-up-target-left", 21: "switch.left-outlane", 22: "switch.left-return-lane", 23: "switch.right-return-lane", 24: "switch.right-outlane",
	**{24 + n: f"switch.drop-target-{n}-left-bank" for n in range(1, 5)}, 29: "switch.left-orbit-left-loop", 30: "switch.right-orbit-right-loop", 31: "switch.upper-playfield-switch", 32: "switch.skill-shot-kicker-saucer",
	33: "switch.pop-bumper-top-left-stand-up-target", 34: "switch.pop-bumper-center-stand-up-target", 35: "switch.pop-bumper-top-right-stand-up-target", 36: "switch.left-ramp-switch", 37: "switch.right-ramp-entry", 40: "switch.right-ramp",
	**{40 + n: f"switch.stand-up-target-row-{n}" for n in range(1, 7)}, 47: "switch.subway-entrance", 48: "switch.powerscoop-kicker", 49: "switch.dead-sling-bumper", 50: "switch.upper-playfield-switch.50", 51: "switch.left-vuk-kicker",
	52: "switch.left-slingshot", 53: "switch.right-slingshot",
}
COIL_IDS = {
	**{36 + n: f"solenoid.chase-line-{n}-pia-source" for n in (1, 2, 3)}, **{n: f"solenoid.unconnected-pia-line-{n}" for n in range(40, 45)}, **{50 + n: f"lamp.chase-lights-phase-{n}" for n in (1, 2, 3)},
	1: "device.trough-entry", 2: "device.trough-eject-ball-release", 3: "device.left-vuk-kick", 4: "device.kickback-skill-shot-release", 5: "device.drop-target-bank-reset", 6: "device.powerscoop-kickout", 7: "device.ticket-dispenser-unused",
	8: "device.knocker", 9: "device.flash-9-top-right-ramp-flasher", 10: "device.l-r-coil-select-relay-unused", 11: "device.gi-relay-inverted", 12: "device.flash-12-top-right-ramp-flasher", 13: "device.flash-skull", 14: "device.right-vuk-flasher",
	15: "device.auto-plunge-ball-launch", 22: "device.diverter", 25: "device.flash-1b-pirate-town", **{24 + n: f"device.flash-{n}b" for n in range(2, 8)}, 32: "device.flash-8b-top-right-ramp-flasher",
}


def device_id(key: placements.Key) -> str:
	group, number = key
	return {"switch": SWITCH_IDS.get(number, f"switch.sw{number}"), "lamp": f"lamp.outputs-{number}", "solenoid": COIL_IDS.get(number, f"device.solenoid-{number}")}[group]


# Holes of the bare board in which an underside shows a lamp holder on the bare wire of the general illumination.
ILLUMINATION = tuple(f"h{n}" for n in (17, 25, 26, 27, 28, 29, 34, 37, 41, 46, 49, 56, 58, 66, 78, 79, 82, 83, 88, 89))
INSERTS = (*range(1, 17), 20, 22, 23, 24, *range(32, 38), *range(41, 49), 52, *range(57, 65))
LANES = (17, 18, 19, 21, 22, 23, 24)
SKILL_SHOT = (29, 30, 50)
BUMPERS = {54: ("bumper-l", 17), 55: ("bumper-c", 18), 56: ("bumper-r", 19)}
SLINGSHOTS = {52: ("h77", "h81", "sling-l", 20), 53: ("h76", "h80", "sling-r", 21)}
UPPER_BANK = (44, 45, 46)


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"slot-{n}" for n in (*LANES, *SKILL_SHOT, 20)}
	plan.update({("switch", n): f"switch-{n}" for n in (12, 13, *UPPER_BANK)})
	plan.update({
		("switch", 32): "groove-hole", ("switch", 47): "switch-47-opening", ("switch", 48): "scoop-opening", ("switch", 49): "h53", ("switch", 51): "slot-vuk",
		("solenoid", 3): "slot-vuk", ("solenoid", 4): "groove-hole", ("solenoid", 6): "scoop-opening", ("solenoid", 15): "slot-23", ("solenoid", 22): "h69",
	})
	for switch, (part, coil) in BUMPERS.items():
		plan.update({("switch", switch): part, ("solenoid", coil): part, ("lamp", switch): part})
	for switch, (rear, front, arm, coil) in SLINGSHOTS.items():
		plan.update({("switch", switch): (rear, front), ("solenoid", coil): arm})
	plan.update({("lamp", n): f"lamp-{n}" for n in INSERTS})
	plan.update({
		("lamp", 21): "lamp-21b", ("solenoid", 9): ("amber-l", "amber-r"), ("solenoid", 12): ("blue-l", "blue-r"), ("solenoid", 14): "h63", ("solenoid", 26): ("lamp-6", "lamp-5"), ("solenoid", 27): ("win-2", "win-4"), ("solenoid", 28): ("win-1", "win-3"),
		("solenoid", 29): "lamp-16", ("solenoid", 31): "lamp-15", ("solenoid", 32): ("red-l", "red-r"), ("solenoid", ILLUMINATION_RELAY): ILLUMINATION,
	})
	return plan


_BUMPER = "the turbo bumper's centre"
_WINDOWS = "the two {} round windows in the board at the entrance of the right ramp, the left one first; a flash lamp stands below each"
_RAMP_WINDOWS = "two of the four round windows in the board beside the left ramp, the {} ones from the rear; a flash lamp stands below each"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover's wire" for n in (*LANES, 50)}, **{("switch", n): "the slot in the groove beside the shooter lane, through which the wire of the switch rises at the hole" for n in (29, 30)},
	**{("switch", n): "the body of the trough switch, seen from below the board; its lever reaches into the slot of the trough" for n in (12, 13)}, ("switch", 20): "the slanted slot in which the target stands",
	("switch", 32): "the hole at the front end of the groove beside the shooter lane, in which the ball rests on the switch", **{("switch", n): "the contacts below the slot in which the target stands" for n in UPPER_BANK},
	("switch", 47): "the hole in the skull, seen from below the board. The chute that holds the switch starts under it", ("switch", 48): "the opening of the scoop; the switch is on the scoop's side", ("switch", 49): "the hole for the leaf switch behind the wall's rubber",
	("switch", 51): "the hole in the left rear corner; the switch stands at the kicker below it",
	**{("switch", n): _BUMPER for n in BUMPERS}, **{("switch", n): "the two holes for the leaf switches behind the slingshot's rubber, the rear one first" for n in SLINGSHOTS},
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS}, **{("lamp", n): _BUMPER + "; the bulb stands under its cap" for n in BUMPERS},
	("lamp", 21): "the insert in front of the single target, which has one of the lamp's two bulbs below it",
	("solenoid", 3): "the hole; the coil hangs below it", ("solenoid", 4): "the hole from which the coil kicks the ball up the groove",
	("solenoid", 6): "the opening of the scoop; the coil hangs below the board beside it", ("solenoid", 15): "the slot of the left outlane's rollover. The kicker stands in front of it and shoots the ball back up the lane",
	("solenoid", 22): "the hole through which the diverter's shaft rises; the coil hangs below the board beside it",
	**{("solenoid", coil): _BUMPER + "; the coil is in its body below the board" for _, coil in BUMPERS.values()}, **{("solenoid", item[3]): "the slot of the slingshot's arm; the coil hangs below the board" for item in SLINGSHOTS.values()},
	("solenoid", 9): _WINDOWS.format("amber"), ("solenoid", 12): _WINDOWS.format("blue"), ("solenoid", 32): _WINDOWS.format("red"), ("solenoid", 14): "the hole beside the scoop; the flash lamp stands in it",
	("solenoid", 26): "the round windows of the lamps 6 and 5, in that order; a flash lamp stands beside each lamp", ("solenoid", 27): _RAMP_WINDOWS.format("second and fourth"), ("solenoid", 28): _RAMP_WINDOWS.format("first and third"),
	("solenoid", 29): "the pointed window of lamp 16, where one of the flash lamps stands beside the lamp", ("solenoid", 31): "the round window of lamp 15, where one of the flash lamps stands beside the lamp",
	("solenoid", ILLUMINATION_RELAY): "20 holes in the board with a lamp holder of the general illumination below them, from the rear to the front",
}
_TROUGH = "only photographs of two undersides show it, and it lies in front of every part that they can be fitted by"
_OUTLANE = "two boards show the slot within 0.02, but it lies at the edge, outside the parts that the photographs are fitted by"
UNSETTLED = {("switch", 12): _TROUGH, ("switch", 13): _TROUGH, ("switch", 23): _OUTLANE, ("solenoid", 15): _OUTLANE}
PLAN = _plan()
# The four drop targets divide the two halves of their slot evenly; the coil that lifts them stands at its middle.
BANK = (25, 26, 27, 28)
BANK_COIL = 5
# Parts that only cameras place: key -> (number of the placement, part in the camera seed, what it is).
_TARGET = "the middle of the target's face"
_CAP = "the cap of the lamp {} beside the shooter lane"
RAISED: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	**{("switch", n): ((1, f"target-{n}", _TARGET),) for n in (33, 34, 35, 41, 42, 43)}, ("switch", 36): ((1, "left-ramp-gate", "the middle of the wire gate at the entrance of the left ramp, whose arm works the switch"),),
	**{("lamp", 23 + 2 * n): ((1, f"multiball-cap-{n}", _CAP.format(f"at the {where} hole")),) for n, where in ((1, "front"), (2, "middle"), (3, "rear"))},
	**{("lamp", 24 + 2 * n): ((1, f"skill-sign-{n}", f"the SKILL SHOT sign at the {where} hole, which the lamp lights"),) for n, where in ((1, "front"), (2, "middle"), (3, "rear"))},
	("lamp", 38): ((1, "skull-eye-left", "the left eye of the skull; the bulb stands in it"),), ("lamp", 39): ((1, "skull-eye-right", "the right eye of the skull; the bulb stands in it"),),
	("lamp", 40): ((1, "windcoaster-cap", "the cap of the lamp above the entrance of the left ramp, one of the three bulbs"),), ("lamp", 53): ((1, "baseball-cap", "the cap of the lamp above the entrance of the right ramp"),),
	("lamp", 49): ((1, "town-special", "the sign SPECIAL on Pirate Town, which the lamp lights from behind"),), ("lamp", 50): ((1, "town-ten-million", "the sign 10 MILLION on Pirate Town, which the lamp lights from behind"),),
	("lamp", 51): ((1, "town-extra-ball", "the sign EXTRA BALL on Pirate Town, which the lamp lights from behind"),),
}
# Devices that the machine has and that no retained source places.
UNPLACED: dict[placements.Key, str] = {
	("switch", 10): "the outhole below the apron", ("switch", 11): "the first switch of the trough; only one underside shows it", ("switch", 14): "the shooter lane's switch; only one photograph shows its slot",
	("switch", 31): "the upper switch below the front skill shot hole, in the groove", ("switch", 37): "on the left ramp behind its curve", ("switch", 39): "at the entrance of the right ramp", ("switch", 40): "on the right ramp behind its curve",
	("lamp", 17): "on the mirrored back panel", ("lamp", 18): "on the mirrored back panel", ("lamp", 19): "on the mirrored back panel",
	("solenoid", 1): "the outhole below the apron", ("solenoid", 2): "at the right end of the trough; both undersides show the coil beside the switch 13, and no reader measured it", ("solenoid", 13): "three bulbs inside the skull", ("solenoid", 25): "two bulbs on Pirate Town", ("solenoid", 30): "two bulbs below the oval window behind the bumpers",
	**{("solenoid", n): "the red tube along the circular ramp" for n in (51, 52, 53)},
}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "emitter"}


def _blocker(name: str, detail: str, path: str, *keys: placements.Key) -> dict[str, Any]:
	return {"id": name, "severity": "major", "detail": f"{detail} Resolution path: {path}", "devices": [device_id(key) for key in keys]}


BLOCKERS = [
	_blocker("trough-and-shooter-lane", "The outhole, the three switches of the trough and the switch in the shooter lane lie at the front edge. Two undersides show the switches 12 and 13, but no part of the board beyond them can be seen on both, so that the places are `observed`; the switches 10, 11 and 14, the outhole coil and the trough eject have none.",
		"a photograph from straight below, or of a stripped board from straight above, that shows the front edge of the board and both front corners together with the slingshots, of two machines.", ("switch", 10), ("switch", 11), ("switch", 12), ("switch", 13), ("switch", 14), ("solenoid", 1), ("solenoid", 2)),
	_blocker("left-outlane", "Two bare boards show the slot of the left outlane's switch within 0.02 of each other. It lies at the edge, outside the parts by which the photographs are fitted, so that it is `observed`, and so is the kicker in front of it.",
		"a photograph of a bare board from straight above that shows its left edge and its left front corner.", ("switch", 23), ("solenoid", 15)),
	_blocker("switches-on-the-ramps", "The switches 37 and 40 are on the ramps behind their curves, 39 at the entrance of the right ramp and 31 in the groove below the front skill shot hole. No retained photograph shows one of them from two sides.",
		"two sharp photographs of one machine from different sides for each of them, with a dozen parts of the board around it.", ("switch", 31), ("switch", 37), ("switch", 39), ("switch", 40)),
	_blocker("chase-lights", "The outputs 51 to 53 light three circuits of bulbs in the red tube along the circular ramp. The tube hides the bulbs; no source gives their number or their places.",
		"a photograph of an open tube beside a ruler, or of the lit tube in each of the three phases from two sides.", ("solenoid", 51), ("solenoid", 52), ("solenoid", 53)),
	_blocker("bulbs-in-the-skull", "Drive 13 has three bulbs inside the skull, and lamp 40 has two there beside the one above the left ramp. The shell hides them.", "photographs of the skull's lamp boards from above with the shell taken off, from two sides.", ("solenoid", 13), ("lamp", 40)),
	_blocker("flash-lamps-without-a-place", "The two bulbs of 1B light Pirate Town from below its plastic. The two of 6B stand below the oval window behind the bumpers: undersides of two machines show one of them, but only one picture of a board shows the window. The bulbs of 5B beyond the one at lamp 16, and the bulb of 7B at the right ramp, are on no photograph. "
		"The manual counts two bulbs of 5B on the playfield on four pages and draws one, and the ROM's coil test names three.",
		"a second bare board from straight above with the oval window, and photographs of the left rear corner, the right rear corner and the underside of Pirate Town that show the orange wires of the sockets.", ("solenoid", 25), ("solenoid", 29), ("solenoid", 30), ("solenoid", 31)),
	_blocker("left-return-lamp", "Lamp 21 has two bulbs. The one at the left return lane is at (0.130, 0.648) on one board, and the other photographs of it differ by up to 0.03.", "a photograph of a bare board from straight above that shows its left edge.", ("lamp", 21)),
	_blocker("back-panel-lamps", "The lamps 17, 18 and 19 stand in the mirrored back panel. A photograph shows them, but a place on the panel needs two separate sources.", "photographs of the back panel of two machines from straight in front, with the ends of the panel in view.", ("lamp", 17), ("lamp", 18), ("lamp", 19)),
	_blocker("general-illumination", "20 sockets below holes of the board are placed. The undersides show at least two more, near the left rear hole and in the right rear corner, that no hole of a bare board belongs to, and photographs of whole machines show bulbs above the board.",
		"photographs of the underside of a machine with its ramps taken off, and of the same board from above, with every bulb of the strings lit.", ("solenoid", ILLUMINATION_RELAY)),
]


GAME = placements.Game(
	machine_id=MACHINE_ID, title="Hook (Data East 1992)", driver="hook_408", definition=Path(f"machines/partial/data-east/{SLUG}.json"),
	geometry=Path(f"tools/seeds/data-east/{SLUG}-geometry.json"), geometry_sha256="b16e2351d9273736154c1aedc399a7ac12a2def6fa66791db736ce3cf43c1d57",
	register=Path(f"tools/seeds/data-east/{SLUG}-photo-register.json"), register_sha256="5b26a982fa2f8d5cd26d8cd75365e87a487b8697177d52c769d0b53f41272085",
	table=placements.Table(source=TABLE, folder=Path(f"data-east/{SLUG}/javier-1.0"), filename="Hook (Data East 1992).vpx",
		sha256="465a1dede216a239bc6f6dc8b11cc0f18279b07bc2e72e19492b43ede0338c23", size=131280896, manifest_sha256="d071405eae3b2ba5bf78ed6d9a43093bb709da81ad5b0c1fb45a132c207f3249",
		file_count=1057, byte_count=161130180, script_sha256="6b23d8f033d410835918f25788ba0797a28f1488fee722ef52153aea15a11e51"),
	frame_picture="a photograph of a bare board that the table draws edge to edge, stretched lengthwise",
	page_sources={"photos-20270101/": PHOTOS}, picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", EVIDENCE / "photos-20270101", PHOTO_MANIFEST),),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN}, unsettled=UNSETTLED,
	published_ids={key: tuple(f"{device_id(key)}.placement-{n}" for n in range(1, 2 if isinstance(names, str) else len(names) + 1)) for key, names in PLAN.items()},
	roles={("solenoid", n): "emitter" for n in (9, ILLUMINATION_RELAY, 12, 14, *range(26, 33))})
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def artwork(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: tuple(point) for name, point in seed["artwork"].items()}


def seen(root: Path) -> dict[str, Any]:
	"""Every part as the cameras see it; a part outside the controls stops the build."""
	seed = camera_seed(root)
	return cameras.evaluate(seed, artwork(seed))


def stable(seed: dict[str, Any]) -> dict[str, Any]:
	"""How far each part moves with the lenses that the controls allow and with the difference between two readers; slow, so tests run it only with the retained evidence."""
	return stability.measure(seed, artwork(seed), list(seed["parts"]), lens_range="controls")


def bank(root: Path) -> dict[str, tuple[float, float]]:
	"""The middles of the four drop targets, which divide their slot evenly, and the middle of the slot."""
	known = placements.positions(GAME, root)["positions"]
	rear, front = known["drop-slot-rear"], known["drop-slot-front"]
	if {rear["status"], front["status"]} != {"validated"}:
		raise RuntimeError("an end of the drop targets' slot is not confirmed")
	at = lambda share: tuple(round(rear[axis] + (front[axis] - rear[axis]) * share, 3) for axis in ("x", "y"))
	return {**{f"switch-{n}": at((2 * k + 1) / 8) for k, n in enumerate(BANK)}, "coil": at(0.5)}


def raised_rows(root: Path) -> list[dict[str, Any]]:
	"""The placements that the register's plan does not hold."""
	seed, rows = camera_seed(root), []
	parts, moved, limit, slot = seen(root)["parts"], seed["stability"]["parts"], seed["limit"], bank(root)

	def row(key: placements.Key, number: int, part: str, x: float, y: float, note: str, role: str | None = None) -> None:
		rows.append({"group": key[0], "address": key[1], "device_id": device_id(key), "placement_id": f"{device_id(key)}.placement-{number}", "part": part, "role": role or ROLES[key[0]], "x": x, "y": y, "status": "validated", "projection": note, "source_refs": [TABLE, PHOTOS, MANUAL]})
	for key, items in sorted(RAISED.items()):
		for number, part, what in items:
			place = parts[part]
			if moved[part]["mixed"] > limit:
				raise RuntimeError(f"{part}: it moves farther than {limit}")
			row(key, number, part, place["x"], place["y"], f"{what}, {place['height']} units above the board, from {place['photos']} photographs through cameras; it moves by at most {moved[part]['mixed']} with the lenses and the readers")
	for k, number in enumerate(BANK, 1):
		row(("switch", number), 1, "drop-slot", *slot[f"switch-{number}"], f"target {k} of 4 from the rear. The photo register measures the two ends of the bank's slot, and the four equal targets divide it evenly")
	row(("solenoid", BANK_COIL), 1, "drop-slot", *slot["coil"], "the middle of the slot of the four drop targets, between the two ends that the photo register measures; the coil that lifts the targets hangs below it", "effect")
	return sorted(rows, key=lambda item: (item["group"], item["address"], item["placement_id"]))


def _add(device: dict[str, Any], row: dict[str, Any]) -> None:
	spatial = device.setdefault("spatial", {"status": "validated", "placements": []})
	spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": list(row["source_refs"])}})
	device["physical"]["notes"] += f" Position of `{row['placement_id']}`: {row['projection']}."


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = {d["id"]: d for kind in ("inputs", "outputs") for d in definition[kind]}
	for row in raised_rows(root):
		_add(devices[row["device_id"]], row)
	# The shared module stops at a device without a place, so that these carry a mark while it works.
	for key, where in UNPLACED.items():
		device = devices[device_id(key)]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} has a place")
		device["spatial"] = None
		device["physical"]["notes"] += f" No position: {where}. The spatial report says what would settle it."
	placements.apply(GAME, definition, root)
	for key in UNPLACED:
		del devices[device_id(key)]["spatial"]
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	for key in UNPLACED:
		_device(definition, key)["spatial"] = {"status": "unplaced"}
	data, seed, photographed = placements.report(GAME, definition, root), camera_seed(root), seen(root)
	for key in UNPLACED:
		del _device(definition, key)["spatial"]
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["raised"] = {"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "frame": seed["frame"], "controls_from": seed["controls_from"], "parts": photographed["parts"], "stability": seed["stability"],
		"placements": raised_rows(root), "notes": seed["notes"], "not_used": seed["not_used"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in photographed["photos"].items()}}
	data["blockers"] = BLOCKERS
	data["without_a_position"] = {device_id(key): where for key, where in UNPLACED.items()}
	data["conflicts"] = []
	return data


def _device(definition: dict[str, Any], key: placements.Key) -> dict[str, Any]:
	[device] = [d for kind in ("inputs", "outputs") for d in definition[kind] if d["id"] == device_id(key)]
	return device


def report_markdown(data: dict[str, Any]) -> str:
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Blockers", "", "The record stays partial for these places.", "",
		*(f"- **{b['id']}** ({', '.join(f'`{d}`' for d in b['devices'])}). {b['detail']}" for b in data["blockers"]), "",
		"These devices have no position at all:", "", *(f"- `{name}`: {where}." for name, where in data["without_a_position"].items()), "", "## The parts above the board and the drop targets", "",
		f"{len(raised['placements'])} more placements, all `validated`. Those above the board come from {len(raised['photos'])} photographs of {len({p['machine'] for p in raised['photos'].values()})} machines through cameras; the drop targets divide the slot that the register measures. "
		f"A part must stay within {raised['limit']} of its place for every mixture of the readers' reads and every lens that the controls allow.", "", raised["controls_from"], "", raised["frame"], "",
		*(line for note in raised["notes"] for line in (note, "")),
		"| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | {p['machine']} | {p['controls']} | {p['rms_pixels']} | {p['largest_pixels']} |" for key, p in raised["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest misfit, pixels | Mixed | Worst |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
	for name, p in raised["parts"].items():
		moved = raised["stability"]["parts"][name]
		lines.append(f"| {name} | {p['x']} | {p['y']} | {p['height']} | {p['photos']} | {p['largest_pixels']} | {moved['mixed']} | {moved['worst']} |")
	lines += ["", raised["stability"]["text"], "", raised["stability"]["lenses"], "", "Placements:", "", *(f"- `{p['placement_id']}` ({p['x']}, {p['y']}): {p['projection']}." for p in raised["placements"]),
		"", "Not used:", "", *(f"- {name}: {reason}" for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = review / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

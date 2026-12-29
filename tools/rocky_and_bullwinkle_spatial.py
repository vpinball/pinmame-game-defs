"""The Adventures of Rocky and Bullwinkle and Friends (1993) placements: the photo register over two bare boards and two wired undersides, and cameras for the raised gates and lamps."""
from __future__ import annotations

import functools
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register
import rab_semantics as sem

MACHINE_ID = "data-east.adventures-of-rocky-and-bullwinkle-and-friends.1993"
SLUG = "adventures-of-rocky-and-bullwinkle-and-friends-1993"
TABLE, SCRIPT, MANUAL = "vpx-table.rocky-and-bullwinkle-cyberpez-1-0", "vpx-script.rocky-and-bullwinkle-cyberpez-1-0", f"manual.{MACHINE_ID}"
PHOTOS, POSTS = "photos.rocky-and-bullwinkle-owners", "posts.rocky-and-bullwinkle-owners"
FOLDER, FOLDER_MANIFEST = Path(SLUG) / "photos-20261225", "1ff9b9654cb7126a70d52f409dfe37f7bf5bb0d5009222ceac802d1bfd843699"
POSTS_FOLDER, POSTS_MANIFEST = Path(SLUG) / "owner-posts-20261225", "3dff458abb06183c3f637d0bb85957b383b19624b453dbf3024eb56e545bd979"
CAMERAS, CAMERAS_SHA = Path(f"tools/seeds/data-east/{SLUG}-photo-cameras.json"), "70efb209c6dd6b7dd94c7fe54c7d8d80b449657c6fbdefc17bb4491976c0c33e"

WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n + 16: f"d{n}" for n in range(1, 6)}, 22: "ret-l", 23: "ret-r", 24: "out-r", 25: "bomb-b1", 26: "bomb-o", 27: "bomb-m", 28: "bomb-b2", 29: "mil-1", 30: "mil-3", 31: "mil-5", 32: "adv-x",
	**{n: f"w{n}" for n in range(33, 41)}, 41: "s1", 42: "e1", 43: "l", 44: "e2", 45: "c", 46: "t", 47: "extra-ball", 49: "top-1", 50: "top-2", 51: "top-3", 52: ("tri", "ball"), 54: "jackpot", 55: "lite-wabac",
	56: "rocket", 57: "hat-1", 58: "hat-2", 59: "hat-3", 60: "hat-trick", 61: "rhino", 62: "laser-arrow", 63: "special", 64: "again",
}
ROLLOVERS = {14: "shooter", 31: "slot-l-ret", 32: "slot-l-out", 34: "slot-orb-l", 35: "slot-orb-r", 36: "slot-orb-r2", 39: "slot-r-ret", 40: "slot-r-out", 41: "slot-lane-1", 42: "slot-lane-2", 43: "slot-lane-3"}
DROP_TARGETS = {n: f"t{n}" for n in range(17, 22)}
HAT_TARGETS = {22: "t22", 23: "t23", 24: "T24"}
BOMB_TARGETS = {25: "h-29", 26: "h-28", 27: "h-27", 28: "h-26"}
# Position -> the switch and the coil that the same part has.
PAIRS = {"bump-l": (44, 17), "bump-c": (45, 18), "bump-r": (46, 19), "sling-l": (30, 20), "sling-r": (38, 21), "cut-super": (29, 5), "vuk-hole": (52, 4)}
ILLUMINATION = tuple(f"h-{n}" for n in (2, 3, 5, 6, 10, 11, 12, 13, 14, 16, 22, 30, 31, 32, 35, 37, 39, 41, 43, 44, 45))
FLASHERS: dict[int, tuple[str, ...]] = {
	25: ("h-25", "aesop", "h-34"), 26: ("ul-3", "trick", "arrow-left"), 27: ("h-4", "ul-1", "ul-2", "h-8"), 28: ("grey-disc", "h-17"), 29: ("h-20", "h-19"), 30: ("disc-2", "h-33"),
	31: ("under-small", "under-big", "disc-3"), 32: ("bomb-face", "h-15"),
}
# Raised parts that cameras place: device -> part of the camera seed.
RAISED: dict[placements.Key, str] = {("switch", 33): "gate-orbit", ("switch", 47): "gate-left", ("switch", 49): "gate-right", ("lamp", 16): "lamp-left", ("lamp", 53): "lamp-right"}
COILS = {1: "coil.outhole", 2: "coil.trough-eject", 4: "coil.playfield-vuk", 5: "coil.super-vuk", 9: "motor.saw", 11: "gi.general-illumination", 12: "coil.ramp-diverter", 13: "coil.playfield-diverter",
	14: "coil.top-control-gate", 15: "coil.drop-target-reset", 16: "coil.auto-launch", 17: "coil.left-turbo-bumper", 18: "coil.center-turbo-bumper", 19: "coil.right-turbo-bumper", 20: "coil.left-slingshot",
	21: "coil.right-slingshot", 22: "coil.laser-kick", **{n + 24: f"flasher.{n}r" for n in range(1, 9)}}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in (ROLLOVERS | DROP_TARGETS | HAT_TARGETS | BOMB_TARGETS).items()})
	for name, (switch, coil) in PAIRS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 37): "trough-lever", ("solenoid", 9): "slot-saw", ("solenoid", 11): ILLUMINATION, ("solenoid", 12): "h-23", ("solenoid", 13): "h-7", ("solenoid", 15): "slot-drops",
		("solenoid", 16): "shooter", ("solenoid", 22): "slot-l-out"})
	plan.update({("solenoid", n): names for n, names in FLASHERS.items()})
	return plan


def _device(key: placements.Key) -> str:
	group, address = key
	return f"switch.{sem.SWITCHES[address][0]}" if group == "switch" else f"lamp.{sem.LAMPS[address][0]}" if group == "lamp" else COILS[address]


def _role(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" and key[1] in (11, *FLASHERS) else placements.ROLES[key[0]]


def _published(plan: dict[placements.Key, str | tuple[str, ...]]) -> dict[placements.Key, tuple[str, ...]]:
	"""A device with one place has an id without a number. Drive 3R was published with one place and keeps that id for it."""
	out = {}
	for key, planned in plan.items():
		base = f"{_device(key)}.{_role(key)}"
		out[key] = (base,) if isinstance(planned, str) else tuple(base if key == ("solenoid", 27) and n == 1 else f"{base}.{n}" for n in range(1, len(planned) + 1))
	return out


PLAN = _plan()
_BUMPER = "the bumper's opening in the board"
_SLING = "the slot of the kicker arm in the board"
_FLASH = "the windows and socket holes of the drive's bulbs on the playfield"
_ONE = " two bulbs, whose separate places are not measured"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the window in the board; the bulb stands in a socket below it" for n in WINDOWS if n != 52}, ("lamp", 52): "the two windows TRI and BALL in the board; one bulb stands below each",
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS}, ("switch", 14): "the middle of the shooter lane's slot, in which the rollover's wire stands",
	**{("switch", n): "the drop target's place in the bank's long slot, one of five equal parts" for n in DROP_TARGETS}, **{("switch", n): "the target's place in the bank's long slot, one of three equal parts" for n in HAT_TARGETS},
	**{("switch", n): "the opening in the board in which the stand-up target stands" for n in BOMB_TARGETS},
	**{(group, address): text for name, text in (("bump-l", _BUMPER), ("bump-c", _BUMPER), ("bump-r", _BUMPER), ("sling-l", _SLING), ("sling-r", _SLING), ("cut-super", "the opening in the board over the kicker's cup; the coil and the switch hang below it"),
		("vuk-hole", "the hole in the bottom of the recess into which the ball falls; the coil and the switch hang below it")) for group, address in zip(("switch", "solenoid"), PAIRS[name])},
	("switch", 37): "the end of the switch's lever, which stands in the under-playfield trough some 30 table units below the board; the two undersides see it from below, so its place carries their parallax",
	("solenoid", 9): "the long slot in which the saw disc and the log stand; the motor is below the board", ("solenoid", 12): "the hole of the diverter's shaft; the coil and its crank are below the board",
	("solenoid", 13): "the hole of the diverter's shaft; the coil and its crank are below the board", ("solenoid", 15): "the middle of the slot of the bank that it raises",
	("solenoid", 16): "the shooter lane's slot, where the ball rests; the launcher's plunger strikes it from the front", ("solenoid", 22): "the outlane rollover's slot, where the ball lies when the kicker strikes it from the front",
	("solenoid", 11): "the playfield bulbs that the relay switches, each the hole of its socket in the board. They are the holes that the manual's bulb drawing marks with a #44 bulb; the relay is on the power supply board",
	**{("solenoid", n): _FLASH for n in (25, 27)}, ("solenoid", 26): f"{_FLASH}; the long window beside the left orbit covers{_ONE}", ("solenoid", 28): f"{_FLASH}; the large grey window covers{_ONE}",
	("solenoid", 29): f"{_FLASH}: the two upright bulbs under the right ramp", ("solenoid", 30): f"{_FLASH}; the large round window beside SAVE NELL, which the artwork covers, stands over{_ONE}", ("solenoid", 31): f"{_FLASH}: two round windows under the left ramp and one between the slingshots, which the artwork covers",
	("solenoid", 32): f"{_FLASH}. The manual's bulb drawing prints two bulbs under the large window, but both photographed undersides have one socket there, and the coil drawing puts the other bulb in the rear right corner",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="The Adventures of Rocky and Bullwinkle and Friends (Data East 1993)", driver="rab_320", definition=Path(f"machines/partial/data-east/{SLUG}.json"),
	geometry=Path(f"tools/seeds/data-east/{SLUG}-geometry.json"), geometry_sha256="791d793216dc31278b05c774407c4686e4ed342de3bf099d685cb8ddf4b5a6f5",
	register=Path(f"tools/seeds/data-east/{SLUG}-photo-register.json"), register_sha256="44fbf8e9100fee5fa3f7a9246b4c1838ee288cd4274262f02eb0a81ce7d6a737",
	table=placements.Table(source=TABLE, folder=Path("data-east") / SLUG, filename="source/The Adventures of Rocky and Bullwinkle and Fiends (Data East 1993) 1.0.vpx",
		sha256="eb8806c40a3b1102ef7ee4d706dfb322dcc39b5909ae23b0132a7888f7971fa2", size=85962752, manifest_sha256="8683db8f7ac4e3b4fa1cb512743c0347a30a77958c34f23cc565d779f7edda62",
		file_count=1374, byte_count=131952476, script_sha256="09f43d857b0a97eb2c6c1384db91e5f2aee6ab55541fcdb64292a77f8b4eb464"),
	page_sources={"/drawings/": MANUAL, "/extracted-vpxtool/": TABLE, **{f"/photos-20261225/{name}": PHOTOS for name in ("bare", "9143590", "207635")}},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", POSTS_FOLDER, POSTS_MANIFEST)), plan=PLAN, projections=PROJECTIONS,
	extra_sources={key: (MANUAL,) for key in PLAN}, roles={key: "emitter" for key in PLAN if _role(key) != placements.ROLES[key[0]]}, published_ids=_published(PLAN),
	frame_picture="a photograph of a real bare board that the table draws edge to edge")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}

_SAME = "Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine"
_DISC = ("the lamp stands on the round board of the Spin & Win disc, which is raised over the right ramp. The place is the table's light for this position; the manual's lamp drawing and an owner's photograph of the removed lamp board confirm the "
	"order of the lamps, not where the board stands. " + _SAME)
_TROUGH = ("the two photographed undersides show the trough's three switches one behind the other in one row, but not which lever a ball presses where. The place is the table's ball seat. Resolution path: a photograph of the trough from "
	"straight below without its wires, with the board's front edge and a ball on each switch")
_OUTHOLE = ("the lever and its coil hang below the board outside the parts that the photographs are fitted to, and the table's drain lies 0.09 to the left. The place is the end of the switch's lever on the two undersides. "
	"Resolution path: a photograph of the outhole from straight below with the board's front edge")
_EXIT = "the wire gate stands on a ramp, and only the table's trigger places it. " + _SAME
# Devices whose place is not settled, and why. The place is the table's object, or the lever that the undersides show.
OPEN: dict[placements.Key, str] = {
	**{("lamp", n): _DISC for n in range(1, 15)}, ("switch", 10): _OUTHOLE, ("solenoid", 1): _OUTHOLE, **{("switch", n): _TROUGH for n in (11, 12, 13)}, ("solenoid", 2): _TROUGH, ("switch", 48): _EXIT, ("switch", 50): _EXIT,
	("solenoid", 14): "the gate hangs over the orbit at the rear, and only the table's gate and a number on the manual's coil drawing place it. " + _SAME,
}
SEATS: dict[placements.Key, str] = {**{("lamp", n): f"l{n}" for n in range(1, 15)}, ("switch", 11): "kicker3", ("switch", 12): "kicker2", ("switch", 13): "kicker1", ("solenoid", 2): "kicker1", ("switch", 48): "Sw48",
	("switch", 50): "Sw50", ("solenoid", 14): "Gate2"}
# Fitted bulbs without a placement. They keep the record partial and are never given a guessed place.
UNPLACED = (
	{"address": 26, "what": "the separate places of two of the four bulbs of flash drive 2R", "reason": "both stand below one long window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires"},
	{"address": 28, "what": "the separate places of two of the three playfield bulbs of flash drive 4R", "reason": "both stand below one large window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires"},
	{"address": 29, "what": "the two bulbs of flash drive 5R under red domes at the rear left", "reason": "the domes stand on the ramp and only the table's effects, at about (0.085, 0.097) and (0.129, 0.057), locate them. " + _SAME},
	{"address": 30, "what": "the separate places of two of the three playfield bulbs of flash drive 6R", "reason": "both stand below one large window, whose middle is placed. Resolution path: a photograph of the underside at that window without its wires"},
	{"address": 11, "what": "the illumination sockets at the holes h-9, h-18, h-21 and h-24 of the board", "reason": "photographed machines have sockets there and the table lights them, but the manual's bulb drawing marks none, so owners may have added "
		"them. Resolution path: the factory's lamp harness drawing, or the undersides of two unaltered machines"},
)


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def matched(root: Path) -> dict[str, register.Point]:
	"""Every read of the table's playfield picture, and the table's objects."""
	geometry, seed = placements.read_seeds(GAME, root)
	page = seed["pages"]["table-playfield"]
	size = (page["image"]["width"], page["image"]["height"])
	return {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in page["reads"].items()} | {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}


@functools.lru_cache(maxsize=4)
def _measured(root: Path, digests: tuple[str, ...]) -> dict[str, Any]:
	seed, points = camera_seed(root), matched(root)
	return {"places": cameras.evaluate(seed, points), "stability": photo_camera_stability.spreads(seed, points)}


def measured(root: Path) -> dict[str, Any]:
	"""The raised parts by the cameras of three machines, and how far each can move over every lens and read that the photographs allow."""
	return _measured(root.resolve(), tuple(placements.sha(root / path) for path in SEEDS))


def settled(root: Path, part: str) -> bool:
	"""Whether the table's place holds for every lens and read, and two readers saw the part on every photograph."""
	seed, spread = camera_seed(root), measured(root)["stability"]["parts"][part]
	return "object" in seed["parts"][part] and spread["read_twice"] and spread["worst"] <= seed["limit"]


def further_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The devices that no flat position settles: raised parts by cameras, and the places that stay open."""
	devices, seen, geometry, out = placements.devices_by_key(definition), measured(root)["places"]["parts"], placements.read_seeds(GAME, root)[0]["objects"], []
	lever = placements.positions(GAME, root)["positions"]["outhole-lever"]
	for key in sorted(set(RAISED) | set(OPEN)):
		device, role = devices[key]["id"], placements.ROLES[key[0]]
		if device != _device(key):
			raise RuntimeError(f"{key} is {device}, not {_device(key)}")
		row = {"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}", "role": role, "status": "observed"}
		if key in RAISED:
			part = RAISED[key]
			if not settled(root, part):
				raise RuntimeError(f"{device}: the cameras no longer settle {part}")
			row |= {"status": "validated", "part": part, "x": seen[part]["x"], "y": seen[part]["y"], "basis": "cameras of one machine, checked against the table" + (" and a second machine" if key[0] == "switch" else ""), "source_refs": [TABLE, PHOTOS, MANUAL],
				"projection": "the middle of the wire gate's bar" if key[0] == "switch" else "the middle of the bulb between its holder and its tip" if part == "lamp-left" else "the holder of the bulb"}
		elif key in SEATS:
			row |= {"x": geometry[SEATS[key]]["x"], "y": geometry[SEATS[key]]["y"], "basis": f"table object {SEATS[key]}", "source_refs": [TABLE, MANUAL], "reason": OPEN[key]}
			if key[0] == "lamp":
				row["source_refs"].append(POSTS)
		else:
			row |= {"x": lever["x"], "y": lever["y"], "basis": "two undersides", "source_refs": [PHOTOS, TABLE, MANUAL], "reason": OPEN[key]}
		out.append(row)
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	for row in further_rows(definition, root):
		device = devices[row["group"], row["address"]]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		device["spatial"] = {"status": row["status"], "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}}]}
		note = f" Position: {row['projection']}, measured by cameras." if "projection" in row else f" Position not confirmed: {row['reason']}."
		device["physical"]["notes"] = (device["physical"].get("notes", "") + note).strip()
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, more, seed, result = placements.report(GAME, definition, root), further_rows(definition, root), camera_seed(root), measured(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["placement_count"] += len(more)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in more if row["status"] == "observed"]
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	if definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	devices, spread = placements.devices_by_key(definition), result["stability"]["parts"]
	data["unplaced"] = [{"device_id": devices["solenoid", row["address"]]["id"], **row} for row in UNPLACED]
	data["raised"] = {
		"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "placements": more, "lenses": result["stability"]["lenses"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in result["places"]["photos"].items()},
		"parts": {name: {**part, "stability": spread[name]} for name, part in result["places"]["parts"].items()},
	}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	"""The audit in prose; the raised parts and the bulbs without a place stand after what the shared module writes."""
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['photos'])} photographs of three assembled machines locate three wire gates and two bulbs that stand above the board. The camera of each photograph is fitted to flat parts and printed points of the playfield, and a part stands "
		f"where the lines of sight meet. The place comes from one machine and has to agree with the table's object within {raised['limit']}. Each gate is measured on a second machine by itself and has to agree with "
		"the first. Each photograph also takes every lens that its own controls allow, and every read moves by the largest distance between two independent readers, at least one pixel, all at once and each in the direction that hurts most. "
		"`Worst` is the largest distance from the place it is checked against; `mixed` takes the readers' own points in every mixture and decides nothing.", "",
		"| Photograph | Machine | Controls | Largest offset, pixels |", "| --- | --- | ---: | ---: |",
		*(f"| `{key}` {photo['image'].rsplit('/', 1)[-1]} | {photo['machine']} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in raised["photos"].items()), "",
		photo_camera_stability.describe_ranges(raised["lenses"]), "", "| Part | x | y | Height | Checked against | Offset | Read error, pixels | Worst | Mixed |", "| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |"]
	for name, part in raised["parts"].items():
		spread = part["stability"]
		lines.append(f"| `{name}` | {part['x']} | {part['y']} | {part['height']} | `{part.get('object') or part['agrees_with']}` | {part['offset']} | {spread['read_error_pixels']} | {spread.get('apart_worst', spread['worst'])} | "
			f"{spread.get('apart_mixed', spread['mixed'])} |")
	lines += ["", "On the third machine the two photographs' lines of sight miss each other at the two ramp gates, so those reads are left out. Measured on the other machines by themselves, the left bulb lies 0.009 and 0.019 and the right bulb 0.013 from "
		"the places above. But each of these lies nearer to the gate beside the bulb, so none counts as a check: the two bulbs rest on the photographs of one machine and the table. The table binds the two bulbs the other way round; the ROM's names and the manual's chart decide which "
		"is lamp 16 and which is lamp 53.", "", "## Bulbs without a placement", "", *(f"- `{row['device_id']}`: {row['what']}: {row['reason']}." for row in data["unplaced"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (base := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = base / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

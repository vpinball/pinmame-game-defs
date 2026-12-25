"""WWF Royal Rumble (1994) placements: the photo register over two bare-board pictures of the table, and cameras for the raised lamps."""
from __future__ import annotations

import functools
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.wwf-royal-rumble.1994"
TABLE = "vpx-table.wwf-vpu203"
OLD_TABLE, OLD_SCRIPT = "vpx-table.wwf-local", "vpx-script.wwf-local"
MANUAL = "manual.wwf"
PHOTOS = "photos.wwf-owners"
FOLDER = Path(MACHINE_ID) / "photos-20261225"
FOLDER_MANIFEST = "e0424ddd2d98ff92711b17238d440ca03787c17fdea051e7207966532f9cc7c4"
CAMERAS = Path("tools/seeds/data-east/wwf-royal-rumble-1994-photo-cameras.json")
CAMERAS_SHA = "7756320fe40ab25290960cdac378940e69cdf6c6295af31798879ef803359457"

WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n: f"w1-{n}" for n in range(1, 5)}, **{n + 4: f"w2-{n}" for n in range(1, 5)}, **{n + 8: f"w3-{n}" for n in range(1, 5)}, 14: "start-centre", 17: "coffin", 18: "lite-macho",
	19: "tag1-g", 20: "tag1-a", 21: "tag1-t", 22: "tag2-t", 23: "tag2-a", 24: "tag2-g", 25: "tv-left", 26: "lite-mode", 28: ("special-left", "special-right"), 29: "collect-tag",
	**{n + 29: f"top-{n}" for n in range(1, 4)}, **{n + 32: f"left-{n}" for n in range(1, 4)}, 36: "jackpot-left", **{n + 36: f"mid-{n}" for n in range(1, 4)}, 40: "jackpot-centre",
	**{n + 40: f"right-{n}" for n in range(1, 4)}, 44: "jackpot-right", 46: "start-left", 59: "macho", 60: "mball", 64: "again",
}
RING_WINDOWS = {49: "belt-1", 50: "belt-2", 51: "belt-3", 55: "arrow-multi", 56: "arrow-exit"}
ROLLOVERS = {16: "slot-shooter", 17: "slot-out-left", 18: "slot-in-left", 25: "slot-out-right", 26: "slot-in-right", 45: "slot-rear-right", 46: "slot-arch", 52: "slot-top-1", 53: "slot-top-2", 54: "slot-top-3",
	55: "slot-left-1", 56: "slot-left-2"}
TARGETS = (*range(21, 25), *range(33, 39))
RING_TARGETS = (30, 31, 32)
# Address of the switch, of the coil that the same bumper has, and of the lamp in it.
BUMPERS = {"bumper-left": (49, 17, 61), "bumper-front": (50, 18, 62), "bumper-right": (51, 19, 63)}
SLINGSHOTS = {"arm-left": (19, 20), "arm-right": (27, 21)}
KICK_HOLES = {"cut-right": (20, 5), "cut-centre": (40, 6)}
ILLUMINATION = tuple(f"hole-{n}" for n in (2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 19, 20, 22, 24, 25, 26, 27, *range(30, 43)))
FLASHERS: dict[int, str | tuple[str, ...]] = {
	25: ("logo-l", "logo-c", "logo-r"), 26: ("in-ring", "web-1", "web-2"), 27: ("disc-right", "macho-side"), 28: "tv-arrow", 29: ("fan-right", "hole-15"), 30: ("disc-rear-left", "fan-left"), 31: "oblong", 32: ("hole-gl", "hole-gr"),
}
# Raised lamps that cameras place: address -> part of the camera seed. The first four are checked against the table's cap.
RAISED = {47: "cap-47", 52: "cap-52", 57: "cap-57", 58: "cap-58", 53: "cap-53", 54: "cap-54"}
# The parts of the ring whose cameras have to confirm where the table lays the ring over the playfield.
RING_CHECKS = ("belt-2", "logo", "triangle", "arrow-exit-tip")


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in (WINDOWS | RING_WINDOWS).items()}
	plan.update({("switch", n): name for n, name in ROLLOVERS.items()})
	plan.update({("switch", n): f"sw{n}" for n in (*TARGETS, *RING_TARGETS)})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in (SLINGSHOTS | KICK_HOLES).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 28): "cut-rect", ("switch", 29): "slot-29", ("switch", 39): "cut-extra"})
	plan.update({("solenoid", 3): "slot-shooter", ("solenoid", 4): "cut-rect", ("solenoid", 7): "sw22", ("solenoid", 9): "sw31", ("solenoid", 11): ILLUMINATION, ("solenoid", 22): "hole-tr"})
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


PLAN = _plan()
RING = {*(("lamp", n) for n in RING_WINDOWS), ("switch", 28), ("switch", 29), *(("switch", n) for n in RING_TARGETS), ("solenoid", 4), ("solenoid", 9), ("solenoid", 22), ("solenoid", 32)}
_RING = "in the board of the raised ring, which stands about 100 table units above the playfield"
_BUMPER = "the jet bumper's opening in the board"
_SLING = "the slot of the kicker arm in the board"
_WINDOW = "the window in the board; the bulb stands in a socket below it"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n in WINDOWS if n != 28}, ("lamp", 28): "the two outlane windows in the board, left and right; one bulb stands below each",
	**{("lamp", n): f"the window {_RING}" for n in RING_WINDOWS}, **{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()},
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS}, ("switch", 29): f"the rollover's slot {_RING}",
	("switch", 16): "the middle of the shooter lane's slot, in which the rollover's wire stands", ("solenoid", 3): "the shooter lane's slot, where the ball rests; the launcher's plunger strikes it from the front",
	**{("switch", n): "the target's face where it stands in the board" for n in TARGETS}, **{("switch", n): f"the drop target's place in the long slot {_RING}" for n in RING_TARGETS},
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{(group, address): "the opening in the board over the ball's seat; the coil and the switch hang below it" for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)},
	("switch", 39): "the scoop's opening in the board, from which the ball runs over the switch in the trough below",
	("switch", 28): f"the ejector's rectangular opening {_RING}", ("solenoid", 4): f"the ejector's rectangular opening {_RING}",
	("solenoid", 7): "the second of the four drop targets that it raises", ("solenoid", 9): "the middle one of the three drop targets that it raises",
	("solenoid", 11): "the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed",
	("solenoid", 22): f"the hole of the diverter's shaft {_RING}; the coil and its crank are below",
	("solenoid", 25): "the three sockets under the wrestling federation's logo in the middle of the board",
	("solenoid", 26): "the IN THE RING window and the two sockets below the cobweb beside the drop targets", ("solenoid", 27): "the round window beside the right ramp and the socket beside the MACHO MADNESS window",
	("solenoid", 28): "the window in front of the middle scoop", ("solenoid", 29): "the window below the right ramp and the hole at the rear right corner",
	("solenoid", 30): "the two windows below the left ramp's entrance; the manual counts three bulbs, and photographs show two sockets under the pair of windows and none for the third",
	("solenoid", 31): "the oblong window between the top lanes and the bumpers; the manual counts three bulbs below it", ("solenoid", 32): f"the two round holes behind the drop targets {_RING}",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="WWF Royal Rumble (Data East 1994)", driver="wwfr_106", definition=Path("machines/partial/data-east/wwf-royal-rumble-1994.json"),
	geometry=Path("tools/seeds/data-east/wwf-royal-rumble-1994-geometry.json"), geometry_sha256="75c9c657781008280ed4f0f1b70239bb8c0e746a96f07e09037bf0440b9e0a91",
	register=Path("tools/seeds/data-east/wwf-royal-rumble-1994-photo-register.json"), register_sha256="10db41e5342014e1552fd2bc3fa229c475213e22d3f5775e360044bae19ebf3b",
	table=placements.Table(source=TABLE, folder=Path("data-east/wwf-royal-rumble-1994/vpu-7733-2.0.3-20261106"), filename="WWF Royal Rumble (Data East 1994) 2.0.3 VR.vpx",
		sha256="11766cd5ed1577a21d55e656b95f1a7d856be5f8da2c5ae739c06e50a8c7e438", size=153640960, manifest_sha256="a840532009b5c518e4ef5fe9780875297b37ecf70baee5a34ac187a4c387e1c2",
		file_count=1482, byte_count=171517977, script_sha256="1eb89f1895a3d6196d72e7febe719bf4c66edafc552193d1b68d577a632262aa", extracted="extracted"),
	page_sources={"/drawings/": MANUAL, "/extracted/": TABLE, **{f"/photos-20261225/{digit}": PHOTOS for digit in "1278"}},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST),), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	roles={("solenoid", n): "emitter" for n in (11, *range(25, 33))}, role_ids=True, id_separator=".",
	frame_picture="a photograph of a real bare board that the table draws edge to edge; the raised ring's board has a second picture of its own, which the table lays over the whole playfield")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}

_SAME = "Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine"
_TROUGH = ("the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 "
	"table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler")
_GATE = "the wire gate stands on a ramp, and only the table's gate and one manual drawing without enough parts around it show it. " + _SAME
# Devices whose place is not settled, and why. The place is the table's object, the cameras' or a single photograph's.
OPEN: dict[placements.Key, str] = {
	**{("switch", n): _TROUGH for n in range(9, 16)}, ("solenoid", 1): _TROUGH, ("solenoid", 2): _TROUGH,
	**{("switch", n): _GATE for n in (41, 43, 44, 58)},
	("switch", 42): "the manual's switch drawing puts the bar of the gate about 0.014 from the table's gate, but outside the parts that the drawing is fitted to. " + _SAME,
	("switch", 47): "the captive ball's switch hangs under the raised lane; only the table's trigger places it. " + _SAME,
	("solenoid", 12): "the coil and paddle stand on the back panel; only the table's paddle places them. Resolution path: photographs of the back panel of two machines from straight ahead",
	("solenoid", 13): "only the table's paddle places it; a hole at about (0.53, 0.19) in the ring's board may be its shaft, but no photograph shows the shaft in it. Resolution path: a photograph of the ring from below with the diverter fitted",
	("lamp", 13): "the yellow cap stands beside lamp 45 on the left ramp's sign, but on one photographed machine only one of the two is fitted there, and on the others they differ. The place is the table's cap. " + _SAME,
	("lamp", 45): "the orange cap stands on the left ramp's sign, outside the parts that the photographs' cameras are fitted to. The place is the table's cap, and photographs put it some 0.03 behind that. " + _SAME,
	("lamp", 48): "one photograph shows the clear cap under the ring's front edge, and the manual's lamp drawing points there; the table's lamp is 0.012 to 0.02 away and stands on the board. The place is read from that photograph alone. " + _SAME,
	("lamp", 52): "photographs of one machine place the red cap over the ring's drop targets, 0.013 from the table's cap, but one of its reads is so uncertain that the place can move by 0.053. " + _SAME,
	("lamp", 53): "photographs of one machine place the yellow cap behind the ring's left side, 0.03 from the table's cap. " + _SAME,
	("lamp", 54): "photographs of one machine place the green cap behind the ring's left side, 0.04 from the table's cap. " + _SAME,
}
LAMP_48 = (0.761, 0.293)
# Fitted bulbs without a placement. They keep the record partial and are never given a guessed place.
UNPLACED = (
	{"address": 30, "what": "the third playfield bulb of flash drive 6R", "reason": "the manual counts three playfield bulbs, and photographs show sockets for two. Resolution path: photographs of the left ramp's underside and entrance"},
	{"address": 31, "what": "the separate places of the three bulbs of flash drive 7R", "reason": "all three stand below one oblong window, whose middle is placed. Resolution path: a photograph of the underside behind the bumpers without the wire bundle"},
	{"address": 11, "what": "the illumination bulbs on plastics, on the ring and in the spotlights", "reason": "they stand on raised parts that no two photographs locate. Resolution path: photographs of the plastics and of the ring from above, with the parts of the board around them"},
)


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def matched(root: Path) -> dict[str, register.Point]:
	"""Every read of the table's two board pictures, and the table's objects."""
	geometry, seed = placements.read_seeds(GAME, root)
	points: dict[str, register.Point] = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	# The playfield's own picture comes last: a name on both pictures means the playfield.
	for page in sorted((page for page in seed["pages"].values() if page.get("frame") == "table"), key=lambda page: page["image"]["path"].endswith("Playfield.png")):
		size = (page["image"]["width"], page["image"]["height"])
		points |= {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in page["reads"].items()}
	return points


@functools.lru_cache(maxsize=4)
def _measured(root: Path, digests: tuple[str, ...]) -> dict[str, Any]:
	seed, points = camera_seed(root), matched(root)
	return {"places": cameras.evaluate(seed, points), "stability": photo_camera_stability.spreads(seed, points)}


def measured(root: Path) -> dict[str, Any]:
	"""The raised parts by the cameras of one machine, and how far each can move over every lens and read that the photographs allow."""
	return _measured(root.resolve(), tuple(placements.sha(root / path) for path in SEEDS))


def settled(root: Path, part: str) -> bool:
	"""Whether the table's place holds for every lens and read, and two readers saw the part on every photograph."""
	seed, spread = camera_seed(root), measured(root)["stability"]["parts"][part]
	return "object" in seed["parts"][part] and spread["read_twice"] and spread["worst"] <= seed["limit"]


def further_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The devices that no flat position settles: raised lamps by cameras, and the places that stay open."""
	unstable = [part for part in RING_CHECKS if not settled(root, part)]
	if unstable:
		raise RuntimeError(f"the cameras no longer confirm where the ring lies: {unstable}")
	devices, seen, geometry = placements.devices_by_key(definition), measured(root)["places"]["parts"], placements.read_seeds(GAME, root)[0]["objects"]
	old, out = load_json(root / "tools/wwf_places.json")["devices"], []
	for group, address in sorted({("lamp", n) for n in RAISED} | set(OPEN)):
		device, role = devices[group, address]["id"], placements.ROLES[group]
		row = {"group": group, "address": address, "device_id": device, "placement_id": f"{device}.{role}.1", "role": role, "status": "observed"}
		if group == "lamp" and address in RAISED:
			part = RAISED[address]
			row |= {"part": part, "x": seen[part]["x"], "y": seen[part]["y"], "basis": "cameras of one machine", "source_refs": [TABLE, PHOTOS, MANUAL], "projection": "the middle of the coloured cap over the bulb"}
			if (group, address) not in OPEN:
				if not settled(root, part):
					raise RuntimeError(f"{device}: the cameras no longer settle {part}")
				row["status"] = "validated"
		elif (group, address) == ("lamp", 48):
			row |= {"x": LAMP_48[0], "y": LAMP_48[1], "basis": "one photograph", "source_refs": [PHOTOS, MANUAL]}
		elif group == "lamp":
			name = f"F{address}"
			row |= {"x": geometry[name]["x"], "y": geometry[name]["y"], "basis": f"table object {name}", "source_refs": [TABLE, MANUAL]}
		else:
			place, = old[f"{group}.{address}"]
			row |= {"x": place["x"], "y": place["y"], "basis": place["method"], "source_refs": place.get("source_refs", [OLD_TABLE, OLD_SCRIPT, MANUAL])}
		if row["status"] == "observed":
			row["reason"] = OPEN[group, address]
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
		physical = device.setdefault("physical", {})
		note = f" Position: {row['projection']}." if "projection" in row else ""
		note += f" Position not confirmed: {row['reason']}." if "reason" in row else ""
		physical["notes"] = (physical.get("notes", "") + note).strip()
	return placements.apply(GAME, definition, root)


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, more, seed, result = placements.report(GAME, definition, root), further_rows(definition, root), camera_seed(root), measured(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["placement_count"] += len(more)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in more if row["status"] == "observed"]
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	if definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	spread = result["stability"]["parts"]
	devices = placements.devices_by_key(definition)
	data["unplaced"] = [{"device_id": devices["solenoid", row["address"]]["id"], **row} for row in UNPLACED]
	data["raised"] = {
		"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "placements": more, "lenses": result["stability"]["lenses"],
		"photos": {key: {"image": seed["photos"][key]["image"]["path"], "sha256": seed["photos"][key]["image"]["sha256"], "machine": seed["photos"][key]["machine"], **values} for key, values in result["places"]["photos"].items()},
		"parts": {name: {**part, "stability": spread[name], "result": "settled" if settled(root, name) else "open"} for name, part in result["places"]["parts"].items()},
	}
	data["ring"] = {"placements": [row["placement_id"] for row in data["placements"] if (row["group"], row["address"]) in RING], "confirmed_by": list(RING_CHECKS),
		"basis": "The ring's board has its own photographs, but where it stands over the playfield is the table's: the picture that the table lays over the whole playfield. The cameras of one machine and the manual's parts drawing confirm that."}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	"""The audit in prose; the ring and the raised lamps stand after what the shared module writes."""
	raised, ring = data["raised"], data["ring"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## The raised ring", "", ring["basis"],
		f"The parts that have to agree within {raised['limit']} for every lens and read are {', '.join(f'`{name}`' for name in ring['confirmed_by'])}. {len(ring['placements'])} placements rest on this.", "", "## Raised parts", "",
		f"{len(raised['photos'])} photographs of one assembled machine locate what stands above the board. The camera of each is fitted to flat parts of the playfield, and a part stands where the lines of sight meet. "
		f"The table's object or the ring's picture has to agree within {raised['limit']}. Each photograph also takes every lens that its own controls allow, and every read moves by the largest distance between two independent readers, "
		"at least one pixel, all at once and each in the direction that hurts most. `Worst` is the largest distance from the table's place that comes out; `mixed` takes the readers' own points in every mixture and decides nothing.", "",
		"| Photograph | Controls | Largest offset, pixels |", "| --- | ---: | ---: |", *(f"| `{key}` {photo['image'].rsplit('/', 1)[-1]} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in raised["photos"].items()), "",
		photo_camera_stability.describe_ranges(raised["lenses"]), "", "| Part | x | y | Height | Checked against | Offset | Read error, pixels | Worst | Mixed | Result |", "| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |"]
	for name, part in raised["parts"].items():
		spread = part["stability"]
		lines.append(f"| `{name}` | {part['x']} | {part['y']} | {part['height']} | {'`' + part['object'] + '`' if 'object' in part else '-'} | {part.get('offset', '-')} | {spread['read_error_pixels']} | {spread['worst']} | {spread['mixed']} | {part['result']} |")
	lines += ["", "A part without a check has no second source and stays open.", "", "## Bulbs without a placement", "",
		*(f"- `{row['device_id']}`: {row['what']}: {row['reason']}." for row in data["unplaced"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (base := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = base / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

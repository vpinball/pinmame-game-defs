"""The Who's Tommy Pinball Wizard (Data East 1994) placements: the photo register over the playfield picture of the VPW table, and the devices whose place stays open."""
from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.the-who-s-tommy-pinball-wizard.1994"
TABLE = "vpx-table.the-who-s-tommy-pinball-wizard-vpw-mod-1-2-1"
MANUAL = f"manual.{MACHINE_ID}"
PHOTOS = "photos.the-who-s-tommy-owners"
FOLDER = Path(MACHINE_ID) / "photos-20270101"
FOLDER_MANIFEST = "8d40998dd0ccf07307b29ef038c1c54db3459ef0437958d1a9f01abc317cf698"

ROLLOVERS = {n: f"slot-{n}" for n in (29, 36, 37, 48, 55, 56)}
# Address of the switch, of the coil that the same bumper has, and of the lamp in it.
BUMPERS = {"bumper-left": (49, 17, 49), "bumper-center": (50, 18, 50), "bumper-right": (51, 19, 51)}
SLINGSHOTS = {"arm-left": (17, 20), "arm-right": (18, 21)}
# Openings where a ball drops in and its coil kicks it out.
KICK_HOLES = {"vuk": (19, 4), "scoop-left": (23, 5), "eject": (47, 6)}
STANDUPS = (20, 21, 22, 24, 38, 43)
WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n: f"lamp-{n}" for n in (*range(2, 10), *range(11, 19), 20, 21, 22, 24, 25, 26, 27, *range(29, 37), 38, *range(41, 46), 47, 48, 52, 53, 54, 57, 58, 59, 62, 63)},
	46: ("outlane-left", "outlane-right"), 55: ("return-left", "return-right"),
}
ILLUMINATION = tuple(f"hole-{n}" for n in (3, 4, 7, 15, 17, 18, 20, 21, 22, 27, 32, 33, 39, 40, 41, 43, 45, 47, 49, 51, 55))
FLASHERS: dict[int, str | tuple[str, ...]] = {15: "flash-15", 28: ("hole-11", "hole-13"), 31: ("flash-7r-front", "flash-7r-rear")}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in (ROLLOVERS | {n: f"stand-{n}" for n in STANDUPS}).items()})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in (SLINGSHOTS | KICK_HOLES).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 26): "bank-left", ("switch", 34): "bank-right", ("switch", 41): "mirror-hole", ("switch", 42): "skill-hole"})
	plan.update({("switch", 32): "mirror-slot", ("solenoid", 14): "mirror-slot", ("solenoid", 12): "hole-5", ("solenoid", 11): ILLUMINATION})
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


PLAN = _plan()
_BUMPER, _SLING = "the turbo bumper's opening in the board", "the slot of the kicker arm in the board"
_WINDOW = "the window in the board; the bulb stands in a socket below it"
_ENTER = "the opening in the board through which the ball enters the trough; the switch hangs in the trough below"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n, name in WINDOWS.items() if isinstance(name, str)},
	("lamp", 46): "the two outlane windows, left and right; one bulb stands below each", ("lamp", 55): "the two return-lane windows, left and right; one bulb stands below each",
	**{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()},
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	**{("switch", n): "the opening in the board in which the target stands" for n in STANDUPS},
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{(group, address): "the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it" for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{("switch", n): "the middle of the long slot in which the bank's three targets stand; this is the middle one" for n in (26, 34)},
	("switch", 41): _ENTER, ("switch", 42): _ENTER,
	("switch", 32): "the slot in the board out of which the mirror rises; the switch is on the mirror", ("solenoid", 14): "the slot in the board out of which the mirror rises; the motor hangs below",
	("solenoid", 12): "the hole at the rear edge that the manual's pointer 12 ends at",
	("solenoid", 11): "the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics and on brackets are not placed",
	("solenoid", 15): "the clear window in front of the mirror; the bulb stands on a bracket below it. The other three bulbs are in the backbox",
	("solenoid", 28): "the two holes in the board at which the manual's two pointers 4R end; a photographed underside has a flash lamp's socket at the first. The other two bulbs are in the backbox",
	("solenoid", 31): "the two windows beside the captive ball, front and rear; one bulb stands below each. The other two bulbs are in the backbox",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="The Who's Tommy Pinball Wizard (Data East 1994)", driver="tomy_500", definition=Path("machines/partial/data-east/the-who-s-tommy-pinball-wizard-1994.json"),
	geometry=Path("tools/seeds/data-east/the-who-s-tommy-pinball-wizard-1994-geometry.json"), geometry_sha256="1c303d20ff0ab856423812e50b7e5ae11281214b05734136cd991e4bb6475b27",
	register=Path("tools/seeds/data-east/the-who-s-tommy-pinball-wizard-1994-photo-register.json"), register_sha256="3290d93785ed204cb8925e066fff6aef7c9b0f680fab5bd23be3cf4d28d28581",
	table=placements.Table(source=TABLE, folder=Path("data-east/the-who-s-tommy-pinball-wizard/vpw-mod-1.2.1"), filename="The Who's Tommy Pinball Wizard (Data East 1994) VPWMod 1.2.1.vpx",
		sha256="65b781c4ce13f253dace8003b4c06fe55d447255d51eb9821732c64bad4c7d0b", size=217427968, manifest_sha256="fc3f74ec1c6a35dac4a56050b394ef6e7c7ff0de36a61344bb2940a5d3e2696b",
		file_count=2286, byte_count=247222456, script_sha256="c6d74cb6fafd0aad6c12129272a3cd0a4f5086b2f75c7f6f8d00850e555717d1", extracted="extracted"),
	page_sources={"/drawings/": MANUAL, "/frame-playfield-picture": TABLE, "/pinside_": PHOTOS},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST),), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	roles={("solenoid", n): "emitter" for n in (11, 15, *range(25, 33))}, role_ids=True, id_separator=".",
	unsettled={
		("switch", 48): "the slot lies just outside the parts that the photographs are fitted to, and the two photographs that show it are of one board. Resolution path: a photograph of another machine's rear right corner from above",
		("solenoid", 12): "only the table's picture and the manual's pointer show the hole. Resolution path: a photograph of the rear edge from above",
		("solenoid", 11): "the two sockets in the rear left corner and the one in the rear right corner lie outside the parts that the photographs are fitted to, and the bulbs on plastics and brackets are not placed. Resolution path: photographs of the rear corners of a bare underside",
	},
	frame_picture="the picture of a real board that the table lays over its playfield edge to edge",
)

_SAME = "Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine"
_TROUGH = "the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat, and the manual's drawing agrees. Resolution path: a photograph of the trough from straight below with the board's front edge"
_SHOOTER = "the shooter lane lies outside the parts that the photographs are fitted to, and only the table's object places it. Resolution path: a photograph of the shooter lane from above with the board's front edge"
_BANK = "the three targets share one slot, whose middle is measured; this target's share of it is the table's, and the manual's drawing agrees. Resolution path: a photograph of the bank from above"
_RAMP = "the switch stands on a ramp or a wire rail, and only the table's object places it. " + _SAME
_SPINNER = "the spinner hangs above the board; the table places it, and the manual's drawing agrees. " + _SAME
_LIMIT = "the place is the number's on the manual's Switch Locations drawing, beside the mirror. The switch itself is at the mirror's drive below the board. Resolution path: a photograph of the mirror's motor bracket"
_RAISED = "the bulb stands on a ramp, and the place is the number's on the manual's Lamp Locations drawing. " + _SAME
_UNDER = "the bulbs stand on brackets below the board, and the sockets are measured on one underside. On the other machine's they are tilted, blurred or under the harness. Resolution path: a sharp photograph of this part of another underside from straight below"
# Devices whose place is not settled: the places, each the table's object, and the reason.
OPEN: dict[placements.Key, tuple[tuple[str, ...], str]] = {
	**{("switch", n): ((f"sw{n}",), _TROUGH) for n in range(9, 16)}, ("solenoid", 1): (("sw14",), _TROUGH), ("solenoid", 2): (("sw15",), _TROUGH),
	("switch", 16): (("sw16",), _SHOOTER), ("solenoid", 3): (("swPlunger",), _SHOOTER),
	**{("switch", n): ((f"sw{n}",), _BANK) for n in (25, 27, 33, 35)}, **{("switch", n): ((f"sw{n}",), _RAMP) for n in (30, 57, 58, 62)}, **{("switch", n): ((f"sw{n}",), _SPINNER) for n in (39, 40)},
	("lamp", 56): (("l56",), "the bulb is on the airplane above the playfield, and only the table's object places it. " + _SAME),
	("solenoid", 25): (("F25B", "F25A", "F25C", "F25D"), "the table places two bulbs under each of the two windows at the bottom arch, and the manual's drawing prints 1R at both. On the underside that shows this part the harness hides most of both windows, and one lamp holder can be read at each. "
		"Resolution path: a photograph of the front edge of an underside"),
	("solenoid", 27): (("F27", "Flasherbase2"), "the table places the two bulbs on either side of the left scoop. The manual's drawing prints 3R once, at the rear one, and an underside has flash lamp wires in the hole between the two. " + _SAME),
}
# The same, by the printed number on a factory drawing, in table units.
DRAWN: dict[placements.Key, tuple[int, int, str]] = {
	("switch", 28): (720, 515, _LIMIT), ("switch", 31): (735, 547, _LIMIT),
	("lamp", 39): (176, 684, _RAISED), ("lamp", 40): (620, 706, _RAISED), ("lamp", 60): (334, 630, _RAISED), ("lamp", 61): (656, 786, _RAISED),
}
# The same, by the middle of the table's mesh, in table units.
MESHES: dict[placements.Key, tuple[tuple[tuple[str, float, float], ...], str]] = {
	("solenoid", 13): ((("Propeller1", 224.3, 216.7), ("Propeller2", 727.3, 216.7)), "the two motors turn the propellers of the airplane above the playfield, and only the table places them. " + _SAME),
	("solenoid", 30): ((("Flasherbase3", 148.2, 21.9), ("Flasherbase4", 308.2, 21.9), ("Flasherbase5", 644.3, 21.9), ("Flasherbase6", 787.2, 21.9)),
		"the four bulbs are on the back panel, and only the table places them. Resolution path: a photograph of the back panel from straight ahead"),
	("solenoid", 51): ((("BlinderP2", 589.4, 2027.6), ("BlinderP1", 601.3, 2022.5)), "the places are the middles of the two blades in the table's folded pose, under the arch; the servo stands beside them. Resolution path: a photograph of the blinder from above with the arch removed"),
}
# Flash lamp sockets that a single photograph of an underside shows: (page, reads).
SOCKETS: dict[placements.Key, tuple[str, tuple[str, ...], str]] = {
	("solenoid", 26): ("under-e", ("socket-2r-1", "socket-2r-2"), "the first place is the table's dome in the rear right corner, where an underside shows a hole with orange wires; the others are sockets. " + _UNDER[0].upper() + _UNDER[1:]),
	("solenoid", 29): ("under-e", tuple(f"socket-5r-{n}" for n in (1, 2, 3, 4)), _UNDER),
	("solenoid", 32): ("under-e", tuple(f"socket-8r-{n}" for n in (1, 2, 3)), _UNDER.replace("On the other machine's they are", "On the other machine's only the second can be read, in the same place; the others are")),
}
# Bulbs without a placement. They keep the record partial and are never given a guessed place.
UNPLACED = (
	{"address": 11, "what": "the illumination bulbs on plastics and on brackets, and the sockets that wires and boards hide on the photographed undersides", "reason": "no two photographs locate them. Resolution path: photographs of the plastics from above and of a bare underside"},
	{"address": 26, "what": "the fourth bulb of flash drive 2R", "reason": "the manual counts four on the playfield, and two sockets and the table's dome are located. Resolution path: a photograph of the rear right corner of an underside"},
	{"address": 32, "what": "the fourth bulb of flash drive 8R", "reason": "the manual counts four on the playfield, and three sockets are located. Resolution path: a photograph of the rear left corner of an underside"},
)
# Published placements without a number in a group that now has more than one.
PUBLISHED: dict[placements.Key, tuple[str, ...]] = {("solenoid", 26): ("flasher.2r.emitter", "flasher.2r.emitter.2", "flasher.2r.emitter.3")}


def _role(key: placements.Key) -> str:
	return GAME.roles.get(key, placements.ROLES[key[0]])


def _ids(device: str, key: placements.Key, count: int) -> tuple[str, ...]:
	"""The ids the placements were published under: ``<device>.<role>``, numbered only when a device has several."""
	stem = f"{device}.{_role(key)}"
	return PUBLISHED.get(key) or ((stem,) if count == 1 else tuple(f"{stem}.{number}" for number in range(1, count + 1)))


def game(definition: dict[str, Any]) -> placements.Game:
	devices = placements.devices_by_key(definition)
	return dataclasses.replace(GAME, published_ids={key: _ids(devices[key]["id"], key, 1 if isinstance(planned, str) else len(planned)) for key, planned in PLAN.items()})


def further_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The devices that no position of the register settles."""
	devices, (geometry, seed) = placements.devices_by_key(definition), placements.read_seeds(GAME, root)
	width, height, objects, out = geometry["bounds"]["right"], geometry["bounds"]["bottom"], geometry["objects"], []
	table = lambda name: (objects[name]["x"], objects[name]["y"], f"table object {name}")
	places: dict[placements.Key, tuple[list[tuple[float, float, str]], str, list[str]]] = {key: ([table(name) for name in names], reason, [TABLE, MANUAL]) for key, (names, reason) in OPEN.items()}
	for key, (x, y, reason) in DRAWN.items():
		places[key] = ([(round(x / width, 3), round(y / height, 3), "number on the manual's drawing")], reason, [MANUAL])
	for key, (meshes, reason) in MESHES.items():
		places[key] = ([(round(x / width, 6), round(y / height, 6), f"middle of the table's mesh {name}") for name, x, y in meshes], reason, [TABLE, MANUAL])
	for key, (page, reads, reason) in SOCKETS.items():
		found = []
		for read in reads:
			((x, y),), _ = register._locate(seed, {page: register._pairs(seed, page, {})}, page, [read], (9.0, 9.0))
			found.append((round(x, 3), round(y, 3), f"socket on page {page}"))
		first = [table("Flasherbase1")] if key == ("solenoid", 26) else []
		places[key] = (first + found, reason, [TABLE, PHOTOS, MANUAL])
	for key, (points, reason, refs) in sorted(places.items()):
		device = devices[key]["id"]
		for name, (x, y, basis) in zip(_ids(device, key, len(points)), points, strict=True):
			out.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": name, "role": _role(key), "x": x, "y": y, "status": "observed", "basis": basis, "reason": reason, "source_refs": refs})
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, seen = placements.devices_by_key(definition), set()
	for row in further_rows(definition, root):
		key = (row["group"], row["address"])
		device = devices[key]
		if key not in seen:
			if "spatial" in device:
				raise RuntimeError(f"{device['id']} already carries a spatial disposition")
			device["spatial"] = {"status": "observed", "placements": []}
			physical = device.setdefault("physical", {})
			physical["notes"] = (physical.get("notes", "") + f" Position not confirmed: {row['reason']}.").strip()
			seen.add(key)
		device["spatial"]["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": "observed", "source_refs": row["source_refs"]}})
	placements.apply(game(definition), definition, root)
	for row in UNPLACED:
		physical = devices["solenoid", row["address"]]["physical"]
		physical["notes"] += f" Without a placement: {row['what']}; {row['reason']}."
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	data, more = placements.report(game(definition), definition, root), further_rows(definition, root)
	data["placement_count"] += len(more)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in more]
	data["further_placements"] = more
	data["unplaced"] = [{"device_id": devices["solenoid", row["address"]]["id"], **row} for row in UNPLACED]
	return data


def report_markdown(data: dict[str, Any]) -> str:
	more = data["further_placements"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Places that are not measured twice", "",
		f"{len(more)} of the unresolved placements come from the table, from a number on the manual's drawing or from a single photograph.", "", "| Placement | x | y | Basis |", "| --- | ---: | ---: | --- |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | {row['basis']} |" for row in more), "", "## Bulbs without a placement", "", *(f"- `{row['device_id']}`: {row['what']}: {row['reason']}." for row in data["unplaced"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

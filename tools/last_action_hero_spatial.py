"""Last Action Hero (Data East 1993) placements: the photo register over the playfield picture of the VPW table, and the devices whose place stays open."""
from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "data-east.last-action-hero.1993"
TABLE = "vpx-table.last-action-hero-vpw-1-1"
MANUAL = f"manual.{MACHINE_ID}"
SCHEMATICS = f"{MANUAL}.schematics"
PHOTOS, POSTS = "photos.last-action-hero-owners", "posts.last-action-hero-owners"
FOLDER = Path(MACHINE_ID) / "photos-20270101"
FOLDER_MANIFEST = "a08a83f1e3c1ab131db293e1b01e5fb3ff626e27165f4763fba2d9eb00bbbe59"

ROLLOVERS = {24: "slot-24", **{n: f"slot-{n}" for n in (28, 29, 30, 38, 39, 41, 42, 43, 44, 55)}}
# Address of the switch, of the coil that the same bumper has, and of the lamp in it.
BUMPERS = {"bumper-left": (33, 17, 6), "bumper-bottom": (34, 18, 7), "bumper-right": (35, 19, 8)}
SLINGSHOTS = {"arm-left": (36, 20), "arm-right": (37, 21)}
# Openings where a ball drops in and its coil kicks it out.
KICK_HOLES = {"scoop-right": (31, 6), "scoop-middle-left": (57, 15), "vuk": (47, 5)}
TARGETS = {40: "captive-left-target", 56: "captive-right-target", 25: "stand-top", 26: "stand-middle", 27: "stand-bottom"}
WINDOWS: dict[int, str | tuple[str, ...]] = {
	**{n: f"lamp-{n}" for n in (*range(1, 6), *range(9, 23), *range(24, 31), *range(32, 40), 41, 42, *range(44, 48), 49, 55)},
	31: ("captive-left", "captive-right"), 40: ("return-left", "return-right"), 43: ("outlane-left", "outlane-right"),
}
ILLUMINATION = tuple(f"hole-{n}" for n in (1, 3, 4, 5, 6, 9, 12, 13, 14, 15, 19, 20, 21, 22, 23, 29, 31, 33, 35, 37, 38, 39))
FLASHERS: dict[int, str | tuple[str, ...]] = {26: ("flash-2r-rear", "flash-2r-middle", "flash-2r-front"), 29: "flash-5r", 30: ("flash-6r", "flash-6r-front"), 32: "hole-25"}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in (ROLLOVERS | TARGETS).items()})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in (SLINGSHOTS | KICK_HOLES).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 16): "slot-shooter", ("solenoid", 3): "slot-shooter", ("switch", 48): "slot-48", ("solenoid", 22): "slot-48", ("switch", 58): "scoop-middle-right"})
	plan.update({("switch", 19): "drop-bank", ("switch", 54): "drop-bank", ("solenoid", 13): "drop-bank", ("solenoid", 12): "hole-8", ("solenoid", 14): "crane-opening", ("solenoid", 11): ILLUMINATION})
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


PLAN = _plan()
_BUMPER, _SLING = "the turbo bumper's opening in the board", "the slot of the kicker arm in the board"
_WINDOW = "the window in the board; the bulb stands in a socket below it"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n, name in WINDOWS.items() if isinstance(name, str)},
	("lamp", 31): "the two windows at the captive balls, left and right; one bulb stands below each",
	("lamp", 40): "the two return-lane windows, left and right; one bulb stands below each", ("lamp", 43): "the two outlane windows, left and right; one bulb stands below each",
	**{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()},
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	("switch", 16): "the middle of the shooter lane's slot, in which the rollover's wire stands", ("solenoid", 3): "the shooter lane's slot, where the ball rests; the launcher strikes it from the front",
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{(group, address): "the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it" for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)},
	("switch", 58): "the right middle scoop's opening in the board, from which the ball runs over the switch in the trough below",
	("switch", 48): "the slot in the Ripper lane in which the switch's wire stands", ("solenoid", 22): "the switch's slot in the Ripper lane; the kicker stands behind it at the lane's end",
	**{("switch", n): "the face of the captive ball's target where it stands in the board" for n in (40, 56)}, **{("switch", n): "the target's face where it stands in the board" for n in (25, 26, 27)},
	("switch", 19): "the middle of the long slot in which the five drop targets stand; this is the middle one",
	("switch", 54): "the middle of the drop targets' slot; the bar stands behind the targets, and its two switches hang below the two short arms of the slot",
	("solenoid", 13): "the middle of the drop targets' slot; the coil hangs below it and raises all five",
	("solenoid", 12): "the hole of the diverter's shaft; the coil and its crank hang below", ("solenoid", 14): "the opening in the board through which the crane's shaft rises; the motor hangs below",
	("solenoid", 11): "the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics are not placed",
	("solenoid", 26): "the three windows in front of the left ramp's entrance", ("solenoid", 29): "the window between the top lanes and the bumpers; it shows where the group's light comes up",
	("solenoid", 30): "the window beside the right captive ball's lane and the one under the castle's explosion; the two bulbs on the right side of the playfield are not placed",
	("solenoid", 32): "the hole in the board beside which the manual's drawing prints 8R; both photographed undersides have a flash lamp's socket at it",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Last Action Hero (Data East 1993)", driver="lah_112", definition=Path("machines/partial/data-east/last-action-hero-1993.json"),
	geometry=Path("tools/seeds/data-east/last-action-hero-1993-geometry.json"), geometry_sha256="3b32672a6646b50070dc9312c279e1853871e2c9588985de60b7e119d56f8256",
	register=Path("tools/seeds/data-east/last-action-hero-1993-photo-register.json"), register_sha256="9387b18cdc87a75f65aae16429986301de3d2772659b0ada8eb5993f16cfbab7",
	table=placements.Table(source=TABLE, folder=Path("data-east/last-action-hero-1993/vpw-1.1"), filename="source/Last Action Hero (Data East 1993) VPW v1.1.vpx",
		sha256="0a1e3fcfc652086003106fb22290ec54166dd5121f8d405f4a3cd2389d59b173", size=479010816, manifest_sha256="d25545f4c1c0316d2e496b164049f2a5a30226fd8e60f2168d6498270acd74c9",
		file_count=2650, byte_count=1996073235, script_sha256="1038027da4bdabe7a447d96df6eb79bb3830b2af18a17330d709feb4eaa139e5"),
	page_sources={"/drawings/": MANUAL, "/frame-playfield-mesh": TABLE, "/pinside_": PHOTOS},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST),), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	roles={("solenoid", n): "emitter" for n in (11, *range(26, 31), 32)}, role_ids=True, id_separator=".",
	unsettled={
		("switch", 16): "one photograph of the bare board shows the slot, but too near the board's edge for the parts it is fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge",
		("solenoid", 3): "one photograph of the bare board shows the slot, but too near the board's edge for the parts it is fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge",
		("switch", 25): "the target stands just outside the parts that the photographs are fitted to. Resolution path: a photograph of the right side of the playfield from above",
		("solenoid", 11): "one of the sockets, at the right slingshot, lies just outside the parts that the photographs are fitted to, and the bulbs on plastics are not placed. Resolution path: a photograph of the right slingshot's underside",
	},
	frame_picture="the picture of a real board on the table's playfield mesh, drawn from straight above",
)

_SAME = "Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine"
_TROUGH = "the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. The place is the table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge"
_LANE = "the switch stands on a ramp or in the raised lock, and only the table's object places it. " + _SAME
_DROP = "the five targets share one slot, whose middle is measured; this target's share of it is the table's. Resolution path: a photograph of the standing bank from above"
_LIMIT = ("the place is the number's on the manual's Switch Locations drawing, which prints 60 at the left ramp's entrance and 61 at the up-kicker, the two ends of the boom's sweep. The switch itself is at the crane's drive. "
	"Resolution path: a photograph of the crane's motor bracket")
_RAISED = "the bulb stands on a raised part, and the place is the number's on the manual's Lamp Locations drawing. " + _SAME
_APRON = "the cap is on the card holder, and the place is the number's on the manual's Lamp Locations drawing. Resolution path: a photograph of the card holder from straight above with the board's side edges"
_MAGNET = ("undersides of two machines show a magnet here, and the place is measured there; which of the three it is rests on the names in the retained table's script, center for 38, left for 37 and right for 39. "
	"The magnets' wires are all black, and the letters an owner wrote beside them do not settle it. Resolution path: the Magnet Test on a machine, or a trace of each magnet's wire to pins 3, 4 and 7 of the magnet board's J2")
# Devices whose place is not settled, and why. The place is the table's object, the drawing's number or, for the magnets, the register's.
OPEN: dict[placements.Key, tuple[str, str]] = {
	**{("switch", n): (f"sw{n}", _TROUGH) for n in range(9, 16)}, ("solenoid", 1): ("sw14", _TROUGH), ("solenoid", 2): ("sw15", _TROUGH),
	**{("switch", n): (f"sw{n}", _DROP) for n in (17, 18, 20, 21)}, **{("switch", n): (f"sw{n}", _LANE) for n in (22, 23)}, **{("switch", n): (f"Sw{n}", _LANE) for n in (45, 46)},
	("switch", 32): ("Sw32", "only the table places the cat's target; photographs show its figure, not where the target meets the board. " + _SAME),
	("switch", 59): ("Sw59", "the spinner hangs above the board, and only the table places it. " + _SAME),
	**{("solenoid", n): (f"magnet-{name}", _MAGNET) for n, name in ((37, "left"), (38, "rear"), (39, "right"))},
}
# The same, by the printed number on a factory drawing, in table units.
DRAWN: dict[placements.Key, tuple[int, int, str]] = {
	("switch", 60): (40, 679, _LIMIT), ("switch", 61): (807, 138, _LIMIT),
	**{("lamp", n): (x, y, _RAISED) for n, x, y in ((23, 120, 298), (48, 814, 1119), (50, 99, 590), (51, 30, 540), (52, 413, 750), (53, 474, 748), (54, 582, 740), (56, 649, 732))},
	**{("lamp", n): (x, y, _APRON) for n, x, y in ((57, 815, 1839), (58, 49, 1813), (59, 99, 1846), (60, 138, 1880), (61, 186, 1908), (62, 233, 1946), (63, 282, 1977))},
}
# By the hole in the board that the part stands over, which the table's playfield picture and the bare board both show.
OVER_HOLE: dict[placements.Key, tuple[str, str]] = {
	("solenoid", 27): ("hole-2", "the manual's drawing prints 3R beside this hole at the rear left corner, photographs show a red dome above it, and the lamp's wires pass through it. The bulb stands above the board. " + _SAME),
	("solenoid", 28): ("hole-18", "the manual's drawing prints 4R beside this hole at the rear right corner, photographs show a red dome above it, and the lamp's wires pass through it. The bulb stands above the board. " + _SAME),
}
LOCK_COIL = (0.061822, 0.4328)
_LOCK = "the coil stands in the raised lock on the left side, and the place is the middle of the table's lock post. " + _SAME
# Devices and bulbs without a placement. They keep the record partial and are never given a guessed place.
UNPLACED = (
	{"address": 4, "what": "the crane lock's coil", "reason": "it rides under the swinging boom and has no fixed place. Resolution path: a rule for parts that move over the playfield"},
	{"address": 9, "what": "the two bulbs in the crane's cab and the two behind the backglass", "reason": "the cab turns with the boom, and the other two are in the backbox. Resolution path: a rule for parts that move over the playfield"},
	{"address": 11, "what": "the illumination bulbs on plastics, and the sockets that wires and brackets hide on both photographed undersides", "reason": "no two photographs locate them. Resolution path: photographs of the plastics from above and of a bare underside"},
	{"address": 27, "what": "the second playfield bulb of flash drive 3R", "reason": "the manual's drawing prints 3R a second time at about (0.04, 0.25), beside the raised lock, and no photograph shows a bulb there. Resolution path: a photograph of the lock's left side"},
	{"address": 28, "what": "the second playfield bulb of flash drive 4R", "reason": "the manual's drawing prints 4R a second time above the right end of the board's rear edge, where the back panel stands. Resolution path: a photograph of the back panel from straight ahead"},
	{"address": 29, "what": "the separate places of the three bulbs of flash drive 5R", "reason": "the wiring drawings count three on the playfield, the location drawing prints two numbers, and one window is measured. Resolution path: a photograph of the underside behind the bumpers without the wires"},
	{"address": 30, "what": "the two bulbs of flash drive 6R on the right side", "reason": "the manual's drawing prints them at about (0.93, 0.55) and (0.98, 0.59), beside the right ramp, and no photograph shows them clearly. Resolution path: a photograph of the right side from above"},
)
UNLOCATED = tuple(("solenoid", row["address"]) for row in UNPLACED if row["address"] in (4, 9))


def game(definition: dict[str, Any]) -> placements.Game:
	"""The game with the ids its placements were published under: ``<device>.<role>``, numbered only when a device has several."""
	devices, ids = placements.devices_by_key(definition), {}
	for key, planned in PLAN.items():
		stem = f"{devices[key]['id']}.{GAME.roles.get(key, placements.ROLES[key[0]])}"
		ids[key] = (stem,) if isinstance(planned, str) else tuple(f"{stem}.{number}" for number in range(1, len(planned) + 1))
	return dataclasses.replace(GAME, published_ids=ids)


def further_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The devices that no position of the register settles."""
	devices, (geometry, seed) = placements.devices_by_key(definition), placements.read_seeds(GAME, root)
	bounds, known, out = geometry["bounds"], placements.positions(GAME, root)["positions"], []
	places: dict[placements.Key, tuple[float, float, str, str, list[str]]] = {("solenoid", 7): (*LOCK_COIL, "middle of the table's mesh blockPost_BM_Room", _LOCK, [TABLE, MANUAL])}
	for key, (name, reason) in OPEN.items():
		if name in geometry["objects"]:
			item = geometry["objects"][name]
			places[key] = (item["x"], item["y"], f"table object {name}", reason, [TABLE, MANUAL])
		else:
			places[key] = (known[name]["x"], known[name]["y"], f"register position {name}", reason, [*known[name]["sources"], MANUAL])
	for key, (x, y, reason) in DRAWN.items():
		places[key] = (round(x / bounds["right"], 3), round(y / bounds["bottom"], 3), "number on the manual's drawing", reason, [MANUAL])
	page = seed["pages"]["table-playfield"]
	for key, (name, reason) in OVER_HOLE.items():
		x, y = page["reads"][name]["pixel"]
		places[key] = (round(x / page["image"]["width"], 3), round(y / page["image"]["height"], 3), f"{name} in the table's playfield picture", reason, [TABLE, MANUAL, PHOTOS])
	for (group, address), (x, y, basis, reason, refs) in sorted(places.items()):
		device, role = devices[group, address]["id"], "emitter" if group == "lamp" or address in (27, 28) and group == "solenoid" else placements.ROLES[group]
		out.append({"group": group, "address": address, "device_id": device, "placement_id": f"{device}.{role}", "role": role, "x": x, "y": y, "status": "observed", "basis": basis, "reason": reason, "source_refs": refs})
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	for row in further_rows(definition, root):
		device = devices[row["group"], row["address"]]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		device["spatial"] = {"status": "observed", "placements": [{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": "observed", "source_refs": row["source_refs"]}}]}
		physical = device.setdefault("physical", {})
		physical["notes"] = (physical.get("notes", "") + f" Position not confirmed: {row['reason']}.").strip()
	# The two devices without any place would stop the shared check, which every other device has to pass.
	for key in UNLOCATED:
		if "spatial" in devices[key]:
			raise RuntimeError(f"{devices[key]['id']} already carries a spatial disposition")
		devices[key]["spatial"] = {}
	placements.apply(game(definition), definition, root)
	for key in UNLOCATED:
		del devices[key]["spatial"]
	for row in UNPLACED:
		physical = devices["solenoid", row["address"]].setdefault("physical", {})
		physical["notes"] = (physical.get("notes", "") + f" Without a placement: {row['what']}; {row['reason']}.").strip()
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	for key in UNLOCATED:
		devices[key]["spatial"] = {"status": "unplaced"}
	data, more = placements.report(game(definition), definition, root), further_rows(definition, root)
	for key in UNLOCATED:
		del devices[key]["spatial"]
	data["placement_count"] += len(more)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in more]
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	if definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	data["further_placements"] = more
	data["unplaced"] = [{"device_id": devices["solenoid", row["address"]]["id"], **row} for row in UNPLACED]
	return data


def report_markdown(data: dict[str, Any]) -> str:
	more = data["further_placements"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Places that are not measured", "",
		f"{len(more)} of the unresolved placements do not come from the register, or, for the magnets, lack a source that says which magnet is which.", "", "| Placement | x | y | Basis |", "| --- | ---: | ---: | --- |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | {row['basis']} |" for row in more), "", "## Devices and bulbs without a placement", "", *(f"- `{row['device_id']}`: {row['what']}: {row['reason']}." for row in data["unplaced"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

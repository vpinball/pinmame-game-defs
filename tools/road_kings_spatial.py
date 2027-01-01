"""Road Kings (1986) placements: the photo register over the table's playfield picture, and what stays open.

``GAME`` holds every position that two pages confirm, and two flash bulbs of the lightning bolts that no page
encloses. ``SINGLE_VIEWS`` are parts that only one usable page shows; they are recorded as ``observed``. The rear
flashers have no position at all.
"""
from __future__ import annotations

import copy
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "williams.road-kings.1986"
TABLE = "vpx-table.road-kings.build-01"
MANUAL = "manual.williams.road-kings.1986"
PHOTOS = "photos.road-kings.owners"
PHOTO_FOLDER = Path("road-kings-1986/photographs")
PHOTO_MANIFEST = "b53d2ff6fc436fdc623cae6b4e094c811d75b52725552ac8da31e95c7376fa7f"
DRAWING_FOLDER = Path("road-kings-1986/drawings")
DRAWING_MANIFEST = "3d2a19004f148420fe4cc999a51fddf206c71d36d8985e65a9e2202797682518"

INSERTS = tuple(range(5, 56))
SOCKETS = tuple(f"gi-{letter}" for letter in "abcdefgijklmopqrsvz")
JETS = {24: "jet-top", 25: "jet-left", 26: "jet-right", 27: "jet-front"}

PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	**{("switch", n): f"target-{n}" for n in range(9, 18)}, **{("switch", n): f"slot-{n}" for n in (18, 19, 28, 29)},
	("switch", 20): "slot-lane-3", ("switch", 21): "slot-lane-4", **{("switch", n): name for n, name in JETS.items()},
	("switch", 30): "drop-target", ("switch", 31): "loop-gate", ("switch", 32): "lane-gate", ("switch", 33): "leaf-right", ("switch", 34): "upper-left-kicker",
	("switch", 35): "rollunder-right", ("switch", 36): "rollunder-left", ("switch", 37): "eject-left", ("switch", 38): "eject-center", ("switch", 39): "shooter-lane",
	("switch", 40): "outhole-lever", ("switch", 41): "trough-right", ("switch", 42): "trough-left", ("switch", 43): "left-kicker", ("switch", 44): "right-kicker",
	("switch", 45): "leaf-middle", ("switch", 46): "tilt-weight", ("switch", 47): "left-flipper-switch", ("switch", 48): "right-flipper-switch",
	("solenoid", 1): "ball-trough-low", ("solenoid", 2): "ball-trough-high", ("solenoid", 3): "eject-left", ("solenoid", 4): "eject-center", ("solenoid", 6): "kickback",
	("solenoid", 7): ("bolt-left-rear-outer", "bolt-left-front-outer"),
	("solenoid", 8): ("bolt-right-rear-inner", "bolt-right-rear-outer", "bolt-right-front-inner", "bolt-right-front-outer"),
	("solenoid", 9): "gate-left", ("solenoid", 10): "gate-right", ("solenoid", 11): (*SOCKETS, *JETS.values()), ("solenoid", 17): "left-kicker", ("solenoid", 18): "right-kicker",
	**{("solenoid", n): name for n, name in zip((19, 20, 21, 22), JETS.values())},
	("solenoid", 25): "upper-left-kicker", ("solenoid", 26): "ramp-lift", ("solenoid", 27): "ramp-lift", ("solenoid", 28): "drop-target",
	**{("lamp", n): {20: "insert-lane-3", 21: "insert-lane-4"}.get(n, f"insert-{n}") for n in INSERTS},
}
_JET = "the middle of the jet bumper"
_LIFT = "the slot in the playfield through which the arm of the lifting mechanism raises the front end of the right ramp; the coil hangs below the playfield"
_KICKER = "the slot of the slingshot's kicker arm"
_EJECT = "the eject hole; its mechanism hangs below the playfield"
_BOLT = "the sockets of the flash bulbs below the long lightning bolt insert"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the face of the standup target" for n in range(9, 18)},
	**{("switch", n): "the slot of the rollover's wire" for n in (18, 19, 20, 21, 28, 29, 39)},
	**{("switch", n): _JET for n in JETS},
	("switch", 30): "the slot of the drop target; the lever of its microswitch is below the playfield",
	("switch", 31): "the slot for the rod that leads from the wireform of the loop shot down to the microswitch",
	("switch", 32): "the gate across the right end of the Y ramp; its leaf switch sits on the same bracket, above the right return lane",
	**{("switch", n): "the hole through which the leaf switch below the playfield reaches the rubber" for n in (33, 45)},
	("switch", 34): "the slot in the side lane along which the kicker's arm moves; the ball rests over it",
	**{("switch", n): "the slot in which the leaf switch of the rollunder stands" for n in (35, 36)},
	**{("switch", n): _EJECT for n in (37, 38)},
	("switch", 40): "the microswitch's lever at the lower left end of the ball trough",
	**{("switch", n): "the microswitch's actuator at the upper right end of the ball trough" for n in (41, 42)},
	**{("switch", n): _KICKER + "; the leaf switches stand beside it" for n in (43, 44)},
	("switch", 46): "the weight at the end of the tilt switch's long leaf, below the playfield",
	**{("switch", n): "the blades of the leaf switch on the flipper's bracket below the playfield" for n in (47, 48)},
	("solenoid", 1): "the lower left end of the ball trough's slot, where the kicker strikes the drained ball; the coil hangs below the playfield",
	("solenoid", 2): "the upper right end of the ball trough's slot, where the feeder throws the ball into the shooter lane; the coil hangs below the playfield",
	**{("solenoid", n): _EJECT for n in (3, 4)},
	("solenoid", 6): "the kickback plunger at the foot of the left outlane",
	("solenoid", 7): _BOLT + ", the rear outer one first, then the front outer one, the rear inner one and the front inner one",
	("solenoid", 8): _BOLT + ", in the order rear inner, rear outer, front inner, front outer",
	**{("solenoid", n): "the hole for the gate's rod, which its coil turns from below" for n in (9, 10)},
	("solenoid", 11): "first the nineteen lamp holes of the playfield, then the bulb in each jet bumper",
	**{("solenoid", n): _KICKER for n in (17, 18)}, **{("solenoid", n): _JET for n in (19, 20, 21, 22)},
	("solenoid", 25): "the slot in the side lane along which the kicker's arm moves; the coil hangs below the playfield",
	("solenoid", 26): _LIFT, ("solenoid", 27): _LIFT,
	("solenoid", 28): "the slot of the drop target, which its coil raises from below",
	**{("lamp", n): "the insert; its bulb stands in a socket below it" for n in INSERTS},
}
_OUTSIDE = "underside 3 shows the socket too and agrees, but neither page has controls all round it"
UNSETTLED = {("solenoid", 7): f"for the rear outer bulb, {_OUTSIDE}", ("solenoid", 8): f"for the front outer bulb, {_OUTSIDE}"}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Road Kings (Williams 1986)", driver="rdkng_l4", definition=Path("machines/partial/williams/road-kings-1986.json"),
	geometry=Path("tools/seeds/williams/road-kings-1986-geometry.json"), geometry_sha256="c1ad99f5cd64a06f60733f52e1c3108d994bf9214a8fe73f19f352929aaf47f7",
	register=Path("tools/seeds/williams/road-kings-1986-photo-register.json"), register_sha256="94d97aee1b4a2c71fd89961b4bca6316e44b90f8ad1275dba39b8c39cd21156a",
	table=placements.Table(source=TABLE, folder=Path("williams/road-kings-1986/build-01-road-kings-williams-1986"), filename="Road Kings (Williams 1986).vpx",
		sha256="aac1fc2f0e5c52eaea58fc5b928d54243caffe77e93db998066dff3dcbc3ba44", size=44417024, manifest_sha256="f5973a50138d81c83542859e754b74565c00c6474bde4de7ccc28a3e7cc1ff18",
		file_count=1298, byte_count=52812933, script_sha256="df56365bf667525eaf600764cfe0149b904089e0c2bf054d2285747ee11a8328"),
	frame_picture="a scan of a bare playfield with redrawn art that the table draws edge to edge",
	page_sources={"road-kings-1986/photographs/": PHOTOS, "road-kings-1986/drawings/": MANUAL, "build-01-road-kings-williams-1986/extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", PHOTO_FOLDER, PHOTO_MANIFEST), ("PINMAME_REVIEW_ARTIFACTS_ROOT", DRAWING_FOLDER, DRAWING_MANIFEST)),
	plan=PLAN, projections=PROJECTIONS, roles={("solenoid", n): "emitter" for n in (7, 8, 11)}, unsettled=UNSETTLED, role_ids=True, id_separator=".")

_DRAWN = "only the manual's switch drawing shows it; the drawing's controls do not surround it, and the photographs show this stretch of the ramp from above at a height that a flat fit cannot place"
# Parts that one page shows: device -> (page, read, what the place is, why it is not confirmed), in the order of the placement numbers.
SINGLE_VIEWS: dict[placements.Key, tuple[tuple[str, str, str, str], ...]] = {
	("switch", 22): (("switch-drawing", "mark-22", "the mark of 22 on the rear stretch of the right ramp on the switch drawing", _DRAWN),),
	("switch", 54): (("switch-drawing", "mark-54", "the mark of 54 on the rear stretch of the right ramp on the switch drawing", _DRAWN),),
	("switch", 23): (("underside-1", "lift-switch", "the microswitch beside the coil of the ramp's lifting mechanism, below the playfield",
		"the switch hangs well below the playfield, and the second underside puts it 0.025 away"),),
	("solenoid", 7): (
		("underside-2", "left-rear-inner-glass", "the glass of the rear inner bulb", "no page has controls all round it, and underside 3 puts it 0.037 away"),
		("underside-1", "left-front-inner-glass", "the glass of the front inner bulb", "only one underside shows it clear of the wiring")),
}
REAR_FLASHERS = ("solenoid", 5)
REAR_PANEL = "they stand behind the city skyline plastic at the rear edge of the playfield. Films of three machines show one bright area near each end of it, but no picture found shows the sockets or counts them"
SKYLINE = "the bulbs that light the skyline plastic from behind have no placement: no picture found shows their sockets"
RESOLUTION = {
	"panel": "Resolution path: a photograph of the back panel with the skyline plastic taken off, or two views of one machine from different sides with the rear flashers lit and a second machine that agrees",
	"ramp": "Resolution path: two sharp photographs of one machine from different sides that show the rear stretch of the right ramp and a dozen playfield features around it, or the ramp assembly's drawing with dimensions",
	"below": "Resolution path: two photographs of bare undersides, taken straight on, that show the part with lamp sockets or holes on every side of it",
}
_PATHS = {("switch", 22): "ramp", ("switch", 54): "ramp", ("switch", 23): "below", ("solenoid", 7): "below", ("solenoid", 8): "below"}


def single_views(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (item["x"], item["y"]) for name, item in geometry["objects"].items()}
	devices, rows = placements.devices_by_key(definition), []
	for key, parts in SINGLE_VIEWS.items():
		role = GAME.roles.get(key, placements.ROLES[key[0]])
		first = len(PLAN[key]) + 1 if key in PLAN else 1
		for number, (page, read, meaning, why) in enumerate(parts, first):
			(point,), enclosed = register._locate(seed, {page: register._pairs(seed, page, objects)}, page, [read], (9, 9))
			identifier = devices[key]["id"]
			rows.append({"group": key[0], "address": key[1], "device_id": identifier, "placement_id": f"{identifier}.{role}.{number}", "page": page, "read": read, "role": role, "x": round(point[0], 3), "y": round(point[1], 3),
				"status": "observed", "enclosed": enclosed, "projection": meaning, "reason": why, "source_refs": [TABLE, placements.page_source(GAME, seed["pages"][page])]})
	return rows


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = placements.devices_by_key(definition)
	rows = single_views(definition, root)
	def place(row: dict[str, Any]) -> None:
		device = devices[row["group"], row["address"]]
		spatial = device.setdefault("spatial", {"status": "observed", "placements": []})
		spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": "observed", "source_refs": row["source_refs"]}})
		_note(device, f"`{row['placement_id']}` is {row['projection']}. It is not confirmed: {row['reason']}.")
	for row in rows:
		if (row["group"], row["address"]) not in PLAN:
			place(row)
	rear = devices[REAR_FLASHERS]
	# The shared writer demands a disposition for every device; this one has none to give.
	rear["spatial"] = {}
	placements.apply(GAME, definition, root)
	del rear["spatial"]
	for row in rows:
		if (row["group"], row["address"]) in PLAN:
			place(row)
	_note(rear, f"No position is recorded: {REAR_PANEL}.")
	relay = devices["solenoid", 11]
	relay["spatial"]["status"] = "observed"
	_note(relay, f"The placements are not complete: {SKYLINE}.")
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	# The shared report reads every device's disposition; the rear flashers have none to read.
	stand_in = copy.deepcopy(definition)
	placements.devices_by_key(stand_in)[REAR_FLASHERS]["spatial"] = {"status": "unplaced"}
	data, devices = placements.report(GAME, stand_in, root), placements.devices_by_key(definition)
	rows = single_views(definition, root)
	data["single_view_placements"] = rows
	data["unplaced"] = [{"device_id": devices[REAR_FLASHERS]["id"], "reason": REAR_PANEL}, {"device_id": devices["solenoid", 11]["id"], "reason": SKYLINE}]
	keys = {row["placement_id"]: (row["group"], row["address"]) for row in data["placements"]}
	still_open = [{**item, "reason": f"{item['reason']}. {RESOLUTION[_PATHS[keys[item['placement_id']]]]}"} for item in data["unresolved"]]
	still_open += [{"placement_id": row["placement_id"], "reason": f"{row['reason']}. {RESOLUTION[_PATHS[row['group'], row['address']]]}"} for row in rows]
	still_open += [{"device_id": item["device_id"], "reason": f"{item['reason']}. {RESOLUTION['panel']}"} for item in data["unplaced"]]
	data["unresolved"] = still_open
	return data


def report_markdown(data: dict[str, Any]) -> str:
	measured = {row["placement_id"] for row in data["placements"]}
	still_open = [item for item in data["unresolved"] if item.get("placement_id") in measured]
	base = placements.report_markdown(GAME, {**data, "unresolved": still_open}).split("\n## Unresolved\n")[0].rstrip("\n")
	lines = [base, "", "## Parts seen on one page", "", "These placements are `observed` and come on top of the count above.", "",
		"| Placement | x | y | Page | What it is |", "| --- | ---: | ---: | --- | --- |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | `{row['page']}` | {row['projection']} |" for row in data["single_view_placements"]), "",
		"## Unresolved", "", *(f"- `{item.get('placement_id') or item['device_id']}`: {item['reason']}." for item in data["unresolved"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

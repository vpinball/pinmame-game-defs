"""Phantom of the Opera (1990) placements: the photo register over the table's playfield picture, and the parts that it leaves open."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.phantom-of-the-opera.1990"
SLUG = "phantom-of-the-opera-1990"
TABLE = "vpx-table.phantom-of-the-opera-1.25"
MANUAL = "manual.data-east.phantom-of-the-opera.1990"
PHOTOS = "photos.phantom-pinside"
FOLDER = Path("by-machine") / MACHINE_ID / "photos/pinside-2026-12-25"
FOLDER_SHA = "8fa4b2299ebb07c3f0287c53ac095ec4c4524239b1e6c4866514069411080d98"

WINDOWS = {
	1: "sq-r4", 2: "sq-r3", 3: "sq-r2", 4: "sq-r1", 5: "circle-right", 6: "scorp-3", 7: "scorp-2", 8: "sq-special", 9: "mystery-right", 10: "lock", 11: "laser-arrow", 12: "candle-right", 13: "ex-arrow", 14: "scorp-1",
	15: "sq-100k", 16: "sq-extra", 17: "sq-l4", 18: "candle-left", 19: "face", 20: "sq-l3", 21: "sq-l2", 22: "sq-l1", 23: "sq-hold", 24: "sing-again", 25: "circle-left", 26: "arrow-5x", 27: "arrow-4x", 28: "arrow-hold",
	29: "arrow-3x", 30: "arrow-2x", 31: "extra-right", 32: "return-right", 33: "grass-1", 34: "grass-2", 35: "grass-3", 36: "double-score", 37: "mystery-left", 38: "special-window", 41: "note-3", 42: "note-2", 43: "note-1",
	44: "return-left", 45: "extra-left", 46: "laser-kick", 57: "box-window", 58: "jackpot-window", 59: "two-t", 60: "two-w", 61: "two-o", 62: "one-o", 63: "one-n", 64: "one-e",
}
ROLLOVERS = {14: "slot-shooter", 17: "slot-out-left", 18: "slot-return-left", 19: "slot-out-right", 20: "slot-return-right", 25: "slot-lane-1", 26: "slot-lane-2", 27: "slot-lane-3"}
# Each bank of three targets stands in one slot; the outer two are the middles of its front and rear third.
TARGETS = (33, 34, 35, 49, 50, 51)
BUMPERS = {"bumper-left": (46, 19), "bumper-front": (47, 22), "bumper-right": (48, 17)}
KICK_HOLES = {"hole-left-vuk": ((28, 29), 27), "hole-top-vuk": ((36,), 28), "hole-right-vuk": ((44,), 29)}
SLINGSHOTS = {"slot-sling-left": (21, 18), "slot-sling-right": (22, 21)}
TROUGH = (11, 12, 13)
# The playfield's illumination bulbs, each with the number of its published placement; number 9 was a flash lamp's hole and stays retired.
ILLUMINATION = {
	"gi-sling-right-front": 1, "gi-sling-left-front": 2, "gi-sling-right-mid": 3, "gi-sling-right-rear": 4, "gi-sling-left-mid": 5, "gi-sling-left-rear": 6, "gi-right-front": 7, "gi-right-rear": 8, "gi-left-front": 10, "gi-left-rear": 11,
	"gi-rear-left": 12, "gi-lane-1": 13, "gi-lane-2": 14, "gi-lane-3": 15, "gi-lane-4": 16, "window-rear-1": 17, "window-rear-4": 18, "bumper-left": 19, "bumper-front": 20, "bumper-right": 21,
}
FLASHERS: dict[int, str | tuple[str, ...]] = {
	2: ("candle-left", "circle-left"), 3: "face", 4: ("candle-right", "circle-right"), 5: "double-score", 7: ("jackpot-window", "box-window"), 9: ("window-rear-2", "window-rear-3"),
	12: ("pool-1", "pool-3", "pool-5", "pool-7"), 13: ("pool-2", "pool-4", "pool-6"), 15: "hole-left",
}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in ROLLOVERS.items()})
	plan.update({("switch", n): f"target-sw{n}" for n in TARGETS})
	for name, (switch, coil) in (BUMPERS | SLINGSHOTS).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	for name, (switches, coil) in KICK_HOLES.items():
		plan.update({("switch", n): name for n in switches} | {("solenoid", coil): name})
	plan.update({("switch", 10): "trough-front", ("solenoid", 25): "trough-front", ("solenoid", 26): "trough-rear"} | {("switch", n): f"trough-{n}" for n in TROUGH})
	plan["solenoid", 11] = tuple(ILLUMINATION)
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


def _device(key: placements.Key) -> str:
	return {"switch": "switch.matrix", "lamp": "lamp.matrix", "solenoid": "coil.driver"}[key[0]] + f"-{key[1]}"


PLAN = _plan()
PUBLISHED = {key: tuple(f"{_device(key)}.placement-{n}" for n in (ILLUMINATION.values() if key == ("solenoid", 11) else range(1, 2 if isinstance(names, str) else len(names) + 1))) for key, names in PLAN.items()}
_BUMPER = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the board"
_HOLE = "the ball's hole in the board; the coil hangs below it"
_CANDLE = "the window in the candelabra and the round window in front of it"
_THIRD = "third of the slot in the board in which the bank's three targets stand"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): "the window in the board; the bulb stands in a socket below it" for n in WINDOWS},
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	**{("switch", n): f"the middle of the {third} {_THIRD}" for third, pair in (("front", (33, 51)), ("middle", (34, 50)), ("rear", (35, 49))) for n in pair},
	**{(group, address): _BUMPER for pair in BUMPERS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{("solenoid", coil): _HOLE for _, coil in KICK_HOLES.values()},
	("switch", 28): "the ball's hole in the board, at which the manual's switch drawing puts this switch and switch 29; both sit on the assembly below it", ("switch", 29): "the ball's hole in the board, at which the manual's switch drawing puts this switch and switch 28; both sit on the assembly below it",
	("switch", 36): "the ball's hole in the board; the switch sits on the assembly below it", ("switch", 44): "the ball's hole in the board; the switch sits on the assembly below it",
	("switch", 10): "the front end of the ball trough, where a drained ball rests on the outhole switch", ("solenoid", 25): "the front end of the ball trough, where the outhole kicker strikes the drained ball",
	("solenoid", 26): "the rear end of the ball trough's slot, from which the coil lifts the ball into the shooter lane", **{("switch", n): "the switch's body below the board, beside the ball trough" for n in TROUGH},
	("solenoid", 11): "the playfield bulbs that the relay switches: fifteen sockets that stand in holes of the board, the first and the last of the four windows in the right rear corner, and the three jet bumpers; the relay is on the power supply board",
	("solenoid", 2): _CANDLE + ", with one socket below each; the third bulb of this side stands behind the back panel", ("solenoid", 4): _CANDLE + ", with one socket below each",
	("solenoid", 3): "the Phantom's face in the middle of the board, with four sockets below it around lamp 19", ("solenoid", 5): "the Double Score window, with one socket below it beside lamp 36",
	("solenoid", 7): "the Jackpot window and the window of the box, each with one socket below it beside the matrix lamp",
	("solenoid", 9): "the second and the third of the four windows in the right rear corner, and the two bulbs on brackets below the organ's trap door",
	("solenoid", 12): "the first, third, fifth and seventh hole from the rear in the row under the left ramp", ("solenoid", 13): "the second, fourth and sixth hole from the rear in the row under the left ramp, and the amber dome in the left rear corner",
	("solenoid", 15): "the hole on the left side in which the red dome's socket stands, and the amber dome in the right rear corner",
	("switch", 23): "the middle of the spinner's axle, which the manual's switch drawing draws",
}
_WIRED = "read on photographs of two wired machines, but beyond the parts that both could be fitted to, and the fits miss held-out parts there by more than the limit. Resolution path: a photograph of a wired playfield from below, square to its front right corner"
UNSETTLED = {("switch", n): _WIRED for n in TROUGH}
_DOME = "it stands above the board, and only the table places it. Resolution path: two sharp photographs of it on each of two machines, from different sides"
_RAMP = "it stands on the ramp, and only the table places it. Resolution path: two sharp photographs of the ramp on each of two machines, from different sides"
_ORGAN = "it stands on the moving organ, and only the table places it. Resolution path: two sharp photographs of the closed organ on each of two machines, from different sides"
# Parts with one source: device -> (number of the placement, page and read, or the table's object; why it stays open).
OPEN: dict[placements.Key, tuple[tuple[int, tuple[str, ...], str], ...]] = {
	**{("switch", n): ((1, (f"sw{n}",), _RAMP),) for n in (30, 31)}, **{("switch", n): ((1, (f"sw{n}",), _ORGAN),) for n in (41, 42, 43)},
	("switch", 37): ((1, ("underside-3", "subway-switch-organ"), "it hangs on the ball's channel below the board and one photograph shows it. Resolution path: a second machine's playfield from below"),),
	("switch", 45): ((1, ("wired-1", "subway-switch-mirror"), "it hangs on the ball's channel below the board; of three machines two agree within 0.012 and the third lies 0.03 away, because it was photographed from another side. Resolution path: a photograph square to this part"),),
	("solenoid", 6): tuple((n, ("underside-3", f"mirror-bulb-{end}"), "the bulb stands on a bracket below the board, and two machines photographed from different sides show it 0.05 or more apart. Resolution path: a photograph square to this part")
		for n, end in ((1, "rear"), (2, "front"))),
	("solenoid", 8): ((1, ("Flasherbase4",), _DOME), (2, ("Flasherbase5",), _DOME)),
	("solenoid", 9): tuple((n, ("underside-3", f"trap-bulb-{side}"), "the bulb stands on a long bracket below the board, and one photograph shows it clearly. Resolution path: a second machine's playfield from below, square to this part") for n, side in ((3, "left"), (4, "right"))),
	("solenoid", 13): ((4, ("Flasherbase1",), _DOME),), ("solenoid", 15): ((2, ("Flasherbase3",), _DOME),),
	("solenoid", 14): ((1, ("wired-1", "motor"), "the motor hangs below the board, and only one photograph shows its body. Resolution path: a second machine's playfield from below, square to this part"),),
	("solenoid", 16): ((1, ("switch-drawing", "kicker-front"), "only the manual's switch drawing draws the kicker, at the edge of the parts it is fitted to. Resolution path: a photograph of the left outlane's front end from above"),),
}
OPEN_PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the table's gate over the ramp" for n in (30, 31)}, **{("switch", n): "the table's stand-up target on the organ" for n in (41, 42, 43)},
	("switch", 37): "the switch's body on the ball's channel below the organ", ("switch", 45): "the switch's body on the ball's channel below the mirror",
	("solenoid", 6): "two bulbs on brackets below the board, beside the hole under the magic mirror", ("solenoid", 8): "the two domes on the organ's hood", ("solenoid", 14): "the motor's body below the board; it turns the crank that moves the organ",
	("solenoid", 16): "the front end of the left outlane, where the plunger strikes the ball",
}
# Devices of which no picture shows the place.
UNPLACED = {
	**{("switch", n): "the two limit switches sit on the plate of the organ's motor, near (0.885, 0.12) and (0.865, 0.17) on the first machine, and no picture shows which is which" for n in (52, 53)},
	**{("lamp", n): "the seven letters stand in the back panel, and only the table places them. The manual's drawing of the panel is schematic" for n in range(49, 56)},
}
UNPLACED_PATH = {"switch": "a photograph of the organ's motor plate with the wire colours of both switches readable", "lamp": "a photograph of the back panel from the front and one from the rear on one machine, and one of either on a second"}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Phantom of the Opera (Data East 1990)", driver="poto_a32", definition=Path(f"machines/partial/data-east/{SLUG}.json"),
	geometry=Path(f"tools/seeds/data-east/{SLUG}-geometry.json"), geometry_sha256="f1959b900db4dd1e639bfabbf9300b17f892ebe1674e9672b2ce3b1b8b261c44",
	register=Path(f"tools/seeds/data-east/{SLUG}-photo-register.json"), register_sha256="ac3a7ca944e78a54d629c1824ac55599dc23b4ce29a56eaf6c46ba82c2a31cbd",
	table=placements.Table(source=TABLE, folder=Path(f"data-east/{SLUG}"), filename="Phantom Of The Opera (Data East 1990) v1.25.vpx",
		sha256="e609fdfe0c358957ac2314f298cc6236523a62cd5cd6b979d0c1bc4f475e3bd9", size=247521280, manifest_sha256="029e0bdb66b39060e5de73294a1f9cd5b72f5615ea1ecab2c10ec282091e0c12",
		file_count=2699, byte_count=272164712, script_sha256="e373bf66dab343166e954fb2a7ed9c1ee0d8627ae5e125b13e4339b46757d5f6", extracted="extracted"),
	page_sources={"photos/pinside-2026-12-25/": PHOTOS, "ipdb-1777/": MANUAL, "/extracted/": TABLE}, picture_folders=(("PINMAME_MANUALS_ROOT", FOLDER, FOLDER_SHA),), plan=PLAN, projections=PROJECTIONS,
	frame_picture="a drawing over a scan of a real board that matches the bare boards of two machines", extra_sources={key: (MANUAL,) for key in PLAN if key != ("solenoid", 11)}, roles={("solenoid", 11): "emitter", **{("solenoid", n): "emitter" for n in FLASHERS}},
	unsettled=UNSETTLED, published_ids=PUBLISHED)
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256}
SPINNER = ("sw23", "switch-drawing", "spinner")


def _seen(root: Path, page: str, read: str) -> tuple[register.Point, dict[str, Any], dict[str, register.Point]]:
	"""Where a page shows a part when the page is fitted to all its flat parts."""
	geometry, seed = placements.read_seeds(GAME, root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	(point,), _ = register._locate(seed, {page: register._pairs(seed, page, objects)}, page, [read], (9.0, 9.0))
	return point, seed, objects


def spinner(root: Path) -> dict[str, Any]:
	"""The spinner is the table's object; the manual's drawing, fitted without the controls near it, has to show it there and enclose it."""
	name, page, read = SPINNER
	_, seed, objects = _seen(root, page, read)
	pairs, point = {page: register._pairs(seed, page, objects)}, objects[name]
	(drawn,), _ = register._locate(seed, pairs, page, [read], point)
	controls = [target for _, target in pairs[page] if register.distance(target, point) >= register.HOLD_OUT]
	offset, enclosed = round(register.distance(drawn, point), 4), register.inside(point, register.hull(controls))
	if not enclosed or offset > seed["limit"]:
		raise RuntimeError(f"{MACHINE_ID}: the drawing does not confirm the spinner: {offset} apart, enclosed {enclosed}")
	return {"object": name, "x": round(point[0], 6), "y": round(point[1], 6), "drawn": [round(drawn[0], 3), round(drawn[1], 3)], "offset": offset}


def further_rows(root: Path) -> list[dict[str, Any]]:
	"""The spinner, and every part that has one source and stays open."""
	drawn, rows = spinner(root), []
	rows.append({"group": "switch", "address": 23, "device_id": _device(("switch", 23)), "placement_id": "switch.matrix-23.placement-1", "role": "sensor", "x": drawn["x"], "y": drawn["y"], "status": "validated",
		"projection": PROJECTIONS["switch", 23], "source_refs": [TABLE, MANUAL], "part": SPINNER[2]})
	for key, parts in sorted(OPEN.items()):
		for number, part, reason in parts:
			if len(part) == 1:
				point, digits, refs = placements.read_seeds(GAME, root)[0]["objects"][part[0]], 6, [TABLE]
				x, y = point["x"], point["y"]
			else:
				((x, y), seed, _), digits = _seen(root, *part), 3
				refs = [TABLE, placements.page_source(GAME, seed["pages"][part[0]])]
			rows.append({"group": key[0], "address": key[1], "device_id": _device(key), "placement_id": f"{_device(key)}.placement-{number}", "role": "sensor" if key[0] == "switch" else "effect" if key[1] in (14, 16) else "emitter",
				"x": round(x, digits), "y": round(y, digits), "status": "observed", "source_refs": refs, "part": "/".join(part), "reason": reason, **({"projection": OPEN_PROJECTIONS[key]} if key in OPEN_PROJECTIONS else {})})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Write every placement; the devices of ``UNPLACED`` keep no spatial record."""
	devices, later = placements.devices_by_key(definition), []
	for key in UNPLACED:
		if "spatial" in devices[key]:
			raise RuntimeError(f"{_device(key)} has a place")
		devices[key]["spatial"] = {}
	for row in further_rows(root):
		key, device = (row["group"], row["address"]), devices[row["group"], row["address"]]
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
			continue
		if "spatial" not in device:
			device["physical"]["notes"] += f" Position: {row['projection']}."
		device.setdefault("spatial", {"status": row["status"], "placements": []})["placements"].append(entry)
		if "reason" in row and len(device["spatial"]["placements"]) == 1:
			device["physical"]["notes"] += f" Position not confirmed: {row['reason']}."
	placements.apply(GAME, definition, root)
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		device["spatial"]["status"] = "observed"
	for key, reason in UNPLACED.items():
		del devices[key]["spatial"]
		devices[key]["physical"]["notes"] += f" No position: {reason}. Resolution path: {UNPLACED_PATH[key[0]]}."
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	marked = {**definition, **{kind: [device if "spatial" in device else {**device, "spatial": {"status": "open"}} for device in definition[kind]] for kind in ("inputs", "outputs")}}
	data, further = placements.report(GAME, marked, root), further_rows(root)
	data["placement_count"] += len(further)
	data["further_placements"], data["spinner"] = further, spinner(root)
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in further if "reason" in row]
	data["unplaced_devices"] = {_device(key): f"{reason}. Resolution path: {UNPLACED_PATH[key[0]]}" for key, reason in UNPLACED.items()}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	found = data["spinner"]
	base, still_open = placements.report_markdown(GAME, data).rstrip("\n").split("\n"), len(data["unresolved"])
	base[2] = (f"{data['placement_count']} placements: {data['placement_count'] - still_open} are `validated` and {still_open} are `observed`. {len(data['unplaced_devices'])} used devices have no place. The JSON report lists every position with its checks.")
	lines = [*base, "", "## Parts outside the register", "",
		f"The spinner is the table's object at {found['x']}, {found['y']}. The manual's switch drawing, fitted to the board through its windows and slots without those near the part, draws it at {found['drawn'][0]}, {found['drawn'][1]}, {found['offset']} away. "
		"The parts below have one source each and stay `observed`.", "", "| Placement | x | y | Source |", "| --- | ---: | ---: | --- |"]
	lines += [f"| `{row['placement_id']}` | {row['x']} | {row['y']} | `{row['part']}` |" for row in data["further_placements"] if row["status"] == "observed"]
	lines += ["", "## Devices without a place", "", *(f"- `{device}`: {reason}." for device, reason in data["unplaced_devices"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

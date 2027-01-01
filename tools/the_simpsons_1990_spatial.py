"""The Simpsons (Data East 1990) placements: the photo register over the playfield picture of the retained table, and the devices whose place stays open."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements

MACHINE_ID = "data-east.the-simpsons.1990"
TABLE = "vpx-table.the-simpsons-32assassin-1-0"
MANUAL = f"manual.{MACHINE_ID}"
SCAN = "playfield-scan.the-simpsons-1990"
PHOTOS = "photos.the-simpsons-1990-owners"
FOLDER = Path(MACHINE_ID) / "photos-20270101"
FOLDER_MANIFEST = "52fd924031e67dd6c1abcc71a8d415b9915c968ca61e4274c3aa9b5c945d8f70"

ROLLOVERS = (17, 18, 19, 20, 49, 50, 51)
WINDOWS = (*range(5, 12), 14, 15, 16, *range(25, 31), *range(32, 39), *range(41, 45), 52, 55, 56, *range(57, 65))
SOCKETS = (4, 13, 31, 39, 40, 50)
# Address of the switch, of the coil that the same bumper has, and of the lamp in it.
BUMPERS = {"bumper-left": (46, 17, 1), "bumper-center": (47, 18, 2), "bumper-right": (48, 19, 3)}
# Openings where a ball drops in and its coil kicks it out.
KICK_HOLES = {"lock-left": (28, 27), "vuk": (29, 28), "lock-right": (37, 30)}
ILLUMINATION = tuple(f"hole-{n}" for n in (1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 14, 15, 17, 18, 19, 20, 21, 23, 24, 25, 26, 28, 30, 32, 34, 35, 37, 39))
FLASHERS: dict[int, tuple[str, ...]] = {
	1: ("lamp-8",), 2: ("flash-2a-1", "flash-2a-2"), 3: ("flash-3a-1", "flash-3a-2"), 4: ("flash-4a", "hole-13"), 5: ("flash-5a",), 6: ("flash-6a",), 7: ("flash-7a-1", "flash-7a-2"),
	8: ("flash-8a-front", "flash-8a-rear"), 9: ("lamp-55", "col-3", "col-6"), 12: ("lamp-52", "col-2", "col-5"), 13: ("lamp-56",), 14: ("col-1", "col-4"), 15: ("arc-1", "arc-2", "arc-3", "arc-4"),
}
# A target bank's slot: its switches from the first measured end to the second, and the coil that resets it.
BANKS: dict[str, tuple[tuple[int, ...], int | None]] = {"bank-left": ((27, 26, 25), None), "bank-center": ((33, 34, 35), 31), "bank-right": ((41, 42, 43, 44, 45), 22)}


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("lamp", n): f"lamp-{n}" for n in WINDOWS}
	plan.update({("lamp", n): f"socket-{n}" for n in SOCKETS})
	plan.update({("switch", n): f"slot-{n}" for n in ROLLOVERS})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in KICK_HOLES.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", 21): ("hole-27", "hole-29"), ("switch", 22): ("hole-31", "hole-33"), ("solenoid", 20): "arm-left", ("solenoid", 21): "arm-right", ("solenoid", 11): ILLUMINATION})
	plan.update({("solenoid", n): names for n, names in FLASHERS.items()})
	return plan


PLAN = _plan()
_BUMPER = "the bumper's opening in the board"
_WINDOW = "the window in the board; the bulb stands in a socket below it"
_SOCKET = "the socket on the lamp board below the Mystery panel, seen from below"
_KICK = "the opening in the board through which the ball drops in and is kicked out; the coil and the switch hang below it"
_LEAF = "the two holes in the board through which the slingshot's two leaf switches stand"
_ARM = "the slot of the kicker arm in the board"
_INSERT = "Further bulbs of this drive are in the backbox"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n in WINDOWS}, **{("lamp", n): _SOCKET for n in SOCKETS if n != 39}, ("lamp", 39): "the socket below the window of Marge's hair, seen from below",
	("lamp", 8): "the middle between Bart's two eyes, which are the window's two openings; the bulb stands in a socket below",
	**{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()},
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS},
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _KICK for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)},
	("switch", 21): _LEAF, ("switch", 22): _LEAF, ("solenoid", 20): _ARM, ("solenoid", 21): _ARM,
	("solenoid", 11): "the holes of the illumination sockets in the board, of which a scan of a bare board shows the lamp holders; the relay is on the power supply board. Bulbs on plastics and on the back panel are not placed",
	("solenoid", 1): f"the Shoot Again window, which the drive shares with lamp 8. {_INSERT}", ("solenoid", 2): f"the two bulbs below the long window above the flippers. {_INSERT}",
	("solenoid", 3): "the two bulbs below Homer's window", ("solenoid", 4): "the window of Marge, and the large hole in the rear right corner at which the manual's drawing prints the drive's number",
	("solenoid", 5): f"the window of Lisa. {_INSERT}", ("solenoid", 6): f"the window of Maggie. {_INSERT}", ("solenoid", 7): f"the two bulbs below Bart's window. {_INSERT}",
	("solenoid", 8): f"the front and the rear bulb below the window of Marge's hair. {_INSERT}", ("solenoid", 9): f"the Jackpot window, which the drive shares with lamp 55, and two windows of the left column. {_INSERT}",
	("solenoid", 12): f"the Krusty window, which the drive shares with lamp 52, and two windows of the left column. {_INSERT}", ("solenoid", 13): f"the window in front of the right bank, which the drive shares with lamp 56. {_INSERT}",
	("solenoid", 14): f"two windows of the left column. {_INSERT}", ("solenoid", 15): "the four windows of the arc in the rear left corner",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="The Simpsons (Data East 1990)", driver="simp_a27", definition=Path("machines/partial/data-east/the-simpsons-1990.json"),
	geometry=Path("tools/seeds/data-east/the-simpsons-1990-geometry.json"), geometry_sha256="5700d2aa3237d0e4b2f28e069aa1d755c2c5ebe22651132b0af9561e98a3d61a",
	register=Path("tools/seeds/data-east/the-simpsons-1990-photo-register.json"), register_sha256="19032eaab7a21c9e79fc15d0e79c6bfddbf883b1f92f47292e62279d72cea638",
	table=placements.Table(source=TABLE, folder=Path("data-east/the-simpsons-1990/32assassin-1.0"), filename="Simpsons, The (Data East 1990).vpx", sha256="3a034c9cc12a73963a3c176f137f58e9c5bfe4a1de50e4c9e49ce7ae859d73ca",
		size=53248000, manifest_sha256="11b940cf3351951aa7b8c109de80fdc441af8db7e312a3b702120abe73117a86", file_count=1168, byte_count=75705956, script_sha256="3cf05b3db2ce7c5470032cb28f7382750796f61aaa3ce425794011c39c3940c5"),
	page_sources={"/drawings/": MANUAL, "/frame-playfield-picture": TABLE, "/board-scan": SCAN, "/image-77805": PHOTOS, "/pinside_": PHOTOS},
	picture_folders=(("PINMAME_REVIEW_ARTIFACTS_ROOT", FOLDER, FOLDER_MANIFEST),), plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN},
	roles={("solenoid", n): "emitter" for n in (11, *FLASHERS)},
	unsettled={("lamp", 4): "one photograph of an underside shows the socket, at its edge. Resolution path: a photograph of the right end of the lamp board below the Mystery panel from straight below"},
	frame_picture="the picture of a real board that the table lays over its playfield edge to edge",
)

_SAME = "Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it"
_TROUGH = "the trough hangs below the board's front edge, outside the parts that the photographs are fitted to. Resolution path: a photograph of the trough from straight below with the board's front edge"
_SHOOTER = "the shooter lane lies outside the parts that the photographs are fitted to. Resolution path: a photograph of the shooter lane from above with the board's front edge"
_RAMP = "it stands on the ramp, and only the table's object places it. " + _SAME
_PANEL = "the bulb is on the back panel, and only the table's object places it. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge"
# Devices whose place is not settled. Each place is a table object, or the printed number on a factory drawing in table units.
Place = str | tuple[int, int]
OPEN: dict[placements.Key, tuple[tuple[Place, ...], str]] = {
	("switch", 10): (("Drain",), _TROUGH), ("switch", 11): (((703, 1996),), _TROUGH), ("switch", 12): (((777, 1955),), _TROUGH), ("switch", 13): (((849, 1904),), _TROUGH),
	("switch", 14): (("sw14",), _SHOOTER), ("switch", 30): (("Sw30",), "the switch is at the top of the center lock's tube above the board, and only the table's object and the manual's number place it. " + _SAME),
	("switch", 36): (("Sw36",), "the spinner hangs above the board, and only the table's object and the manual's number place it. " + _SAME),
	("switch", 38): (("Sw38",), _RAMP), ("switch", 39): (("Sw39",), _RAMP), **{("lamp", n): ((f"F{n}",), _PANEL) for n in range(17, 25)}, ("lamp", 49): (("F49",), _RAMP), ("lamp", 51): (("F51",), _RAMP),
	("solenoid", 16): (("Plunger1",), "the kicker stands at the lower end of the left outlane below the apron, and only the table's object and the manual's number place it. Resolution path: a photograph of the outlane with the apron removed"),
	("solenoid", 25): (((473, 2133),), _TROUGH), ("solenoid", 26): (((826, 1917),), _TROUGH),
}
# Bulbs of a drive that has measured ones too.
FURTHER: dict[placements.Key, tuple[tuple[Place, ...], str]] = {
	("solenoid", 3): (("S103a", (228, 96)), "the third place is the ramp bulb's in the table, the fourth the number on the manual's drawing for the bulb on the back panel. " + _SAME),
	("solenoid", 4): (((711, 87),), "the third place is the number on the manual's drawing for the bulb on the back panel. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge"),
	("solenoid", 5): (("S105a",), "the second bulb stands at the ramp, and only the table's object and the manual's number place it. " + _SAME),
	("solenoid", 6): (("S106a",), "the second bulb stands above the right lane, and only the table's object and the manual's number place it. " + _SAME),
	("solenoid", 7): (("S107a",), "the third bulb stands beside the right bank, and only the table's object and the manual's number place it. " + _SAME),
	("solenoid", 14): (((470, 81),), "the third place is the number on the manual's drawing for the bulb on the back panel. Resolution path: a photograph of the back panel from straight ahead with the board's rear edge"),
}


def _open_row(geometry: dict[str, Any], key: placements.Key, device: str, name: str, place: Place, reason: str) -> dict[str, Any]:
	if isinstance(place, str):
		item = geometry["objects"][place]
		x, y, basis, refs = item["x"], item["y"], f"table object {place}", [TABLE, MANUAL]
	else:
		x, y, basis, refs = round(place[0] / geometry["bounds"]["right"], 3), round(place[1] / geometry["bounds"]["bottom"], 3), "number on the manual's drawing", [MANUAL]
	return {"group": key[0], "address": key[1], "device_id": device, "placement_id": name, "role": GAME.roles.get(key, placements.ROLES[key[0]]), "x": x, "y": y, "status": "observed", "basis": basis, "reason": reason, "source_refs": refs}


def open_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The places that no position of the register settles."""
	devices, (geometry, _), out = placements.devices_by_key(definition), placements.read_seeds(GAME, root), []
	for key, (places, reason) in sorted((OPEN | FURTHER).items()):
		first, several = len(PLAN.get(key, ())) + 1, key in PLAN or len(places) > 1
		for number, place in enumerate(places, first):
			out.append(_open_row(geometry, key, devices[key]["id"], f"placement.{key[0]}-{key[1]}" + (f"-{number}" if several else ""), place, reason))
	return out


def bank_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""The targets of the three banks: equal shares of a slot of which both ends are measured, each checked against the table's target."""
	devices, known, (geometry, seed), out = placements.devices_by_key(definition), placements.positions(GAME, root)["positions"], placements.read_seeds(GAME, root), []
	for bank, (switches, coil) in BANKS.items():
		ends = [known[f"{bank}-end-{n}"] for n in (1, 2)]
		if any(end["status"] != "validated" for end in ends):
			raise RuntimeError(f"{bank}: an end of the slot is not confirmed")
		at = lambda share: tuple(round(ends[0][axis] + (ends[1][axis] - ends[0][axis]) * share, 3) for axis in "xy")
		refs = list(dict.fromkeys([*ends[0]["sources"], *ends[1]["sources"], MANUAL]))
		count = len(switches)
		items = [("switch", n, at((i + 0.5) / count), f"target {i + 1} of {count}, counted from the slot's rear end, the middle of its equal share of the slot; both ends of the slot are measured") for i, n in enumerate(switches)]
		for _, n, point, _ in items:
			target = geometry["objects"][f"Sw{n}"]
			if placements.register.distance(point, (target["x"], target["y"])) > seed["limit"]:
				raise RuntimeError(f"switch {n}: the share of the slot disagrees with the table's target")
		if coil:
			items.append(("solenoid", coil, at(0.5), "the middle of the slot in which the bank's targets stand, of which both ends are measured; the reset coil hangs below"))
		for group, address, (x, y), projection in items:
			out.append({"group": group, "address": address, "device_id": devices[group, address]["id"], "placement_id": f"placement.{group}-{address}", "position": f"{bank}-end-1 to {bank}-end-2", "role": placements.ROLES[group],
				"x": x, "y": y, "status": "validated", "basis": "equal share of a slot measured in the photo register", "projection": projection, "source_refs": refs})
	return out


def _write(device: dict[str, Any], row: dict[str, Any]) -> None:
	spatial = device.setdefault("spatial", {"status": row["status"], "placements": []})
	spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
	note = f" Position: {row['projection']}." if "projection" in row else f" Position not confirmed: {row['reason']}."
	physical = device.setdefault("physical", {})
	if note.strip() not in physical.get("notes", ""):
		physical["notes"] = (physical.get("notes", "") + note).strip()
	if row["status"] != "validated":
		spatial["status"] = row["status"]


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, pending = placements.devices_by_key(definition), open_rows(definition, root)
	for row in bank_rows(definition, root) + [r for r in pending if (r["group"], r["address"]) in OPEN]:
		_write(devices[row["group"], row["address"]], row)
	placements.apply(GAME, definition, root)
	for row in pending:
		if (row["group"], row["address"]) in FURTHER:
			_write(devices[row["group"], row["address"]], row)
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, banks, more = placements.report(GAME, definition, root), bank_rows(definition, root), open_rows(definition, root)
	data["placement_count"] += len(banks) + len(more)
	data["bank_placements"], data["further_placements"] = banks, more
	data["projections"] += [{"placement_id": row["placement_id"], "projection": row["projection"]} for row in banks]
	data["unresolved"] += [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in more]
	return data


def report_markdown(data: dict[str, Any]) -> str:
	more, banks = data["further_placements"], data["bank_placements"]
	# The shared summary counts the register's placements only; this record has two more kinds.
	rows = [*data["placements"], *banks, *more]
	per = Counter((row["group"], row["address"], row["device_id"]) for row in rows)
	kinds = Counter(group for group, _, _ in per)
	several = " and ".join(f"`{device}` with {count}" for (_, _, device), count in sorted(per.items(), key=lambda item: item[0][2]) if count > 1)
	summary = (f"{kinds['switch']} switches, {kinds['lamp']} lamps and {kinds['solenoid']} outputs have one placement each, except {several}: {len(rows)} in all. "
		f"{len(rows) - len(data['unresolved'])} are `validated`. The other {len(data['unresolved'])} are `observed`: " + ", ".join(f"`{row['placement_id']}`" for row in data["unresolved"]) + ". The JSON report lists every position with its checks.")
	shared = placements.report_markdown(GAME, data).rstrip("\n").split("\n")
	if "one placement each" not in shared[2]:
		raise RuntimeError("the shared report's summary moved")
	shared[2] = summary
	lines = ["\n".join(shared), "", "## Targets of the three banks", "",
		f"{len(banks)} placements lie in three slots of which both ends are measured on photographs of several boards: each target at the middle of its equal share, each reset coil at the slot's middle. "
		"Generation fails when a target lies farther than the limit from the table's.", "", "| Placement | x | y |", "| --- | ---: | ---: |", *(f"| `{row['placement_id']}` | {row['x']} | {row['y']} |" for row in banks), "",
		"## Places that are not measured", "", f"{len(more)} of the unresolved placements come from the table or from a number on the manual's drawing.", "", "| Placement | x | y | Basis |", "| --- | ---: | ---: | --- |",
		*(f"| `{row['placement_id']}` | {row['x']} | {row['y']} | {row['basis']} |" for row in more), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

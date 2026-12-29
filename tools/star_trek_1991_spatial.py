"""Star Trek (Data East 1991) placements: a photo register over the table's playfield picture, and the manual's lamp drawing for the crystal bank."""
from __future__ import annotations

import dataclasses
import functools
import json
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.star-trek.1991"
TABLE = "vpx-table.data-east.star-trek-0.9"
MANUAL = "manual.data-east.star-trek.operations"
MARKET = "photos.data-east.star-trek.market"
TOPIC = "photos.data-east.star-trek.topic"
SLING_PHOTO = "human.data-east.star-trek-sling-blades"
SLING_BOARD = "human.data-east.star-trek-sling-apertures"
PHOTOS = Path("by-machine") / MACHINE_ID / "photos"
FOLDERS = {
	"market": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-market", "4b8a1fbf56e6c2d2375a3b2afa20dedc2c0e804fbffd57b8c0cfeedc05dd2c43"),
	"topic": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-topic", "6a439de1b1bd429fd28c9d0daab7f754d88604e939f9b610cf652f722398e5a1"),
	"drawings": ("PINMAME_MANUALS_ROOT", PHOTOS / "factory-drawings", "27dc1037d2ee20f4d46a28b07b00f778b775ca0ab847148c311b383864b1ef42"),
	"chase": ("PINMAME_MANUALS_ROOT", PHOTOS / "chase-posts", "bc554bee9680bcfc9b2723a3290838b4d04ca24fe6fc32d1495ba90d76f30d50"),
}
LAMP_DRAWING = "lamp-drawing"

Planned = str | tuple[str, ...]
ROLLOVERS = {
	17: "slot-outlane-left", 18: "slot-return-left", 41: "slot-top-left", 42: "slot-top-middle", 43: "slot-top-right", 48: "slot-rear-right", 49: "slot-outlane-right", 50: "slot-return-right",
}
STANDUPS = {24: "foot-left", 26: "foot-right"}
DROP_TARGETS = (20, 21, 22, 23, 44, 45, 46, 47)
CHUTE_HOLES = {27: "hole-lower-left", 28: "hole-rear-left", 29: "sw29a"}
# Bumper: its switch and its coil.
BUMPERS = {"Bumper1": (33, 17), "Bumper3": (34, 18), "Bumper2": (35, 19)}
# Slingshot: its switch and that switch's two contacts, its coil and the kicker arm's opening.
SLINGSHOTS = {19: (("sl2", "sl3"), 20, "sling-oval-left"), 51: (("sr2", "sr3"), 21, "sling-oval-right")}
GI = 11
# The published ids keep the numbers of the table's lights, in the order of the record's first version. Number 20 stood at a cable hole and is withdrawn.
ILLUMINATION = {
	1: "sl4", 2: "sr4", 3: "c3", 4: "a10", 5: "a8", 6: "g2", 7: "c1", 8: "c2", 9: "a9", 10: "a7", 11: "a6", 12: "b5", 13: "b4", 14: "b3", 15: "a5", 16: "a4", 17: "e2", 18: "a3", 19: "a1",
	21: "sr1", 22: "sl1", 23: "t1", 24: "t2", 25: "t3", 26: "t4", 27: "b1", 28: "b2",
}
# Flash circuit -> {number of the placement: position}. The other bulbs of circuits 9 and 12 stand on raised parts and come from the curator's seed.
FLASHERS: dict[int, dict[int, str]] = {
	9: {3: "lamp-51"}, 12: {3: "flash-left-upper", 4: "flash-left-lower"}, 25: {1: "lamp-41", 2: "lamp-42", 3: "centre-board-left", 4: "centre-board-right"}, 27: {1: "f2", 2: "f4"}, 28: {1: "f1", 2: "f3"}, 31: {1: "lamp-6"}, 32: {1: "lamp-23"},
}
# Crystal 4 has two lamps side by side under one window.
WINDOWS = {**{n: f"lamp-{n}" for n in (*range(1, 8), *range(9, 15), *range(16, 22), *range(23, 27), 28, *range(32, 36), *range(37, 44), *range(46, 50), 51, 52)}, 62: "lamp-52"}
CRYSTALS = tuple(range(53, 62))


def _plan() -> dict[placements.Key, Planned]:
	plan: dict[placements.Key, Planned] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan[("lamp", 50)] = ("Bumper1", "Bumper2")
	plan.update({("switch", n): name for n, name in (ROLLOVERS | STANDUPS | CHUTE_HOLES | {n: f"sw{n}" for n in DROP_TARGETS}).items()})
	for name, (switch, coil) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	for switch, (contacts, coil, arm) in SLINGSHOTS.items():
		plan.update({("switch", switch): contacts, ("solenoid", coil): arm})
	plan.update({
		("switch", 11): "trough-switch-11", ("switch", 12): "trough-switch-12", ("switch", 13): "trough-switch-13", ("switch", 14): "lane-slot", ("switch", 25): "Targ5", ("switch", 39): "cut-left", ("switch", 40): "scoop-right",
		("solenoid", 2): "trough-end-right", ("solenoid", 3): "lane-slot", ("solenoid", 4): "drop-left", ("solenoid", 5): "cut-left", ("solenoid", 6): "cut-left", ("solenoid", 7): "drop-right", ("solenoid", 14): "scoop-right",
		("solenoid", 16): "Targ5", ("solenoid", 46): "RightFlipper", ("solenoid", 48): "LeftFlipper", ("solenoid", GI): tuple(ILLUMINATION.values()),
	})
	plan.update({("solenoid", n): tuple(places.values()) for n, places in FLASHERS.items()})
	return plan


PLAN = _plan()
_WINDOW = "the window in the board; the bulb stands in a socket below it"
_BANK = "the middle of the opening of the bank that the coil lifts; the coil itself hangs below the board"
_CUT = "the square opening at the left edge of the board, under which both ramp coils, the latch and the Ramp Up switch hang on one bracket"
_BUMPER = "the jet bumper's centre"
_LANE = "the slot at the foot of the shooter lane"
_VUK = "the ball's opening in the board; the coil and the switch hang below it"
_CHUTE = "the ball's opening in the board; the switch sits on the chute below it"
_TARGET = "the middle of the target's sweep, at the front edge of its opening"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n in WINDOWS}, ("lamp", 52): _WINDOW + ", beside the one of lamp 62", ("lamp", 62): _WINDOW + ", beside the one of lamp 52", ("lamp", 50): "the centres of the left and the right jet bumper, whose caps the two bulbs light",
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS}, **{("switch", n): "the rounded foot of the centre opening, through which the standup target reaches up" for n in STANDUPS},
	**{("switch", n): "the table's drop target, over the target's quarter of the bank's opening in the board" for n in DROP_TARGETS}, **{("switch", n): _CHUTE for n in CHUTE_HOLES},
	**{(group, address): _BUMPER for pair in BUMPERS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{("switch", n): "the two openings in the board behind the rubber, through which the contacts' blades reach up" for n in SLINGSHOTS}, **{("solenoid", coil): "the opening of the kicker arm in the board" for _, coil, _ in SLINGSHOTS.values()},
	**{("switch", n): "the body of the switch under the board, on the trough's plate" for n in (11, 12)}, ("switch", 13): "the body of the switch under the board, on its own bracket beside the trough", ("switch", 14): _LANE + ", in which the switch's wire stands",
	("switch", 25): _TARGET, ("solenoid", 16): _TARGET + "; the motor hangs below it", ("switch", 39): _CUT, ("solenoid", 5): _CUT, ("solenoid", 6): _CUT, ("switch", 40): _VUK, ("solenoid", 14): _VUK,
	("solenoid", 2): "the upper right end of the trough's opening, into which the coil's lever kicks", ("solenoid", 3): _LANE + ", where the plunger strikes the ball", ("solenoid", 4): _BANK, ("solenoid", 7): _BANK,
	("solenoid", 46): "the flipper's pivot", ("solenoid", 48): "the flipper's pivot",
	("solenoid", GI): "the 27 playfield bulbs that the relay switches, each its socket's hole in the board. The relay is on the power supply board. The number 20 is withdrawn: its place is a hole for cables",
	("solenoid", 9): "the window that the third bulb shares with lamp 51; the first two stand behind the swinging target", ("solenoid", 12): "the two round windows in the lane under the Transporter ramp; the other two bulbs stand on the back panel",
	("solenoid", 25): "the windows of the ship's two engines, which the first two bulbs share with lamps 41 and 42, and the two sockets on the lamp board below the ship's body", ("solenoid", 27): "the holes of the two bulbs under the right ramp",
	("solenoid", 28): "the holes of the two bulbs under the right ramp", ("solenoid", 31): "the window that the bulb shares with lamp 6", ("solenoid", 32): "the window that the bulb shares with lamp 23",
}
_UNDER = "Resolution path: a photograph of another machine's underside, front end, square on, with the board's front corners in view"
_TROUGH = "the two undersides that show the switch put it {} apart, but it lies outside the parts of the board that they are fitted to, and one of them has no controls to prove a fit over that distance. " + _UNDER
UNSETTLED = {("switch", 11): _TROUGH.format("0.014"), ("switch", 13): _TROUGH.format("0.020")}

# What stays observed: device -> why. The curator's seed holds these places, except those of ``OUTHOLE``.
_GATE = "it is the table's gate on the ramp, and no photograph or drawing at hand measures the switch. Resolution path: photographs of the ramp's switch bracket from two sides with flat parts of the board around it in view"
_DOME = "the places are the table's domes, which stand on the raised ramps; the coil drawing prints the circuit's number beside them only. Resolution path: photographs of the domes from two sides on one machine"
_PANEL = "the lens stands on the upright back panel, and only the lamp drawing's number marks its place along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02"
OUTHOLE = "trough-nub"
_OUTHOLE = "the place is the front left end of the trough's opening, where the drained ball comes to rest"
OPEN = {
	("switch", 10): _OUTHOLE + ". The body of the switch was read on two undersides 0.07 apart, at 0.604, 0.967 and at 0.673, 0.939, so the switch may be mounted differently. " + _UNDER,
	("switch", 36): _GATE, ("switch", 37): _GATE, ("switch", 38): _GATE,
	("switch", 52): "the place is the switch drawing's number. A photograph of the underside shows the switch on the chute in front of switch 28 but no part that fixes its place. Resolution path: an underside photograph of the rear left corner with the harness lifted",
	("solenoid", 1): _OUTHOLE + "; the coil drawing prints the number near it and draws no coil. " + _UNDER,
	("solenoid", 9): "the bulbs 1 and 2 stand behind the swinging target, and only the coil drawing's two numbers mark their places. Resolution path: a photograph of the opening with the crystal bank removed",
	("solenoid", 12): "the bulbs 1 and 2 stand on the upright back panel, and only the coil drawing's two numbers mark their places along it. Resolution path: a straight view of the back panel, and a second machine that agrees within 0.02",
	("solenoid", 15): "it is the table's plunger. A photograph shows the coil above the board at the left front, but no part around it fixes its place. Resolution path: a photograph from above with the apron off",
	("solenoid", 22): "it is the table's gate. Resolution path: a photograph of the gate and its coil with the plastics removed",
	("solenoid", 26): _DOME + ". The lamp drawing draws a plain circle for the right one at 0.870, 0.399, which is 0.06 from the table's dome", ("solenoid", 29): _DOME, ("solenoid", 30): _DOME,
	("lamp", 27): "the lamp stands in the raised COLLECT SCANNER VALUE sign over the right scoop, and only the lamp drawing's number marks it. Resolution path: photographs of the sign from two sides on one machine",
	("lamp", 36): "it is the table's lamp in the raised TRANSPORTER arch; the backbox bulb of the same circuit has no playfield place. Resolution path: photographs of the arch from two sides on one machine",
	**{("lamp", n): _PANEL for n in (44, 45, 63, 64)},
}
CHASE = (51, 52, 53)
CHASE_REASON = ("Three circuits light every third bulb of two tubes that are strapped along the ramps. One owner who repaired them counts 12 bulbs in each tube; no second source confirms the count. "
	"The bulbs hang on loose wires inside the tubes, and no source gives a place for them.")
CRYSTAL_NOTE = "the centre of the lamp's diamond on the manual's lamp drawing, which rests on that one drawing alone. The bank is raised and sloped, so this is the place seen from straight above. The table's glow for each lamp lies within 0.022 of it, but a glow marks no bulb"

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Star Trek (Data East 1991)", driver="trek_201", definition=Path("machines/partial/data-east/star-trek-1991.json"),
	geometry=Path("tools/seeds/data-east/star-trek-1991-geometry.json"), geometry_sha256="c9eb0ee7612168e89595950b45982903c56c315f1faf2e04ae4ee1b6be294fbc",
	register=Path("tools/seeds/data-east/star-trek-1991-photo-register.json"), register_sha256="0ccaf34ad2b97b1367380330fc177b6f7bd04bde5fd4f4d0ac08fbc350ffdba7",
	table=placements.Table(source=TABLE, folder=Path("data-east/star-trek-1991"), filename="source/Star Trek 25th Anniversary (Data East 1991).vpx", sha256="77d1617960b6e64b70aa857ddbecf2accd90dfff2b2b5201f92b784d29e9a9e2", size=61267968,
		manifest_sha256="a9386211097848f6209459ace82afd4a4a9a4434f6a296f24f4860ce7d5f8785", file_count=813, byte_count=68562091, script_sha256="f4b31a47a4178e27b4339f4ed41eb1a34e17dfc820a545280327b5c258dd7214", extracted="analysis/vpxtool-extract"),
	page_sources={"photos/pinside-market/": MARKET, "photos/pinside-topic/": TOPIC, "photos/factory-drawings/": MANUAL, "analysis/vpxtool-extract/": TABLE}, picture_folders=tuple(FOLDERS.values()), plan=PLAN,
	frame_picture="a cleaned-up picture whose holes, slots and windows lie where two bare boards have them, with a median difference of 0.003", projections=PROJECTIONS,
	extra_sources={**{key: (MANUAL,) for key in PLAN if key != ("solenoid", GI)}, ("switch", 19): (MANUAL, SLING_BOARD), ("switch", 51): (MANUAL, SLING_PHOTO, SLING_BOARD)},
	roles={("solenoid", n): "emitter" for n in (GI, *FLASHERS)}, unsettled=UNSETTLED)


def numbers(key: placements.Key) -> tuple[int, ...]:
	"""The numbers of a planned device's published placements."""
	if key == ("solenoid", GI):
		return tuple(ILLUMINATION)
	if key[0] == "solenoid" and key[1] in FLASHERS:
		return tuple(FLASHERS[key[1]])
	return (1,) if isinstance(PLAN[key], str) else tuple(range(1, len(PLAN[key]) + 1))


def game(definition: dict[str, Any]) -> placements.Game:
	"""The game with the ids that the record published before the register existed, ``<device>.p<number>``."""
	devices = placements.devices_by_key(definition)
	return dataclasses.replace(GAME, published_ids={key: tuple(f"{devices[key]['id']}.p{n}" for n in numbers(key)) for key in PLAN})


@functools.lru_cache(maxsize=2)
def _crystals(root: Path, digest: str) -> str:
	geometry, seed = placements.read_seeds(GAME, root)
	pairs = {LAMP_DRAWING: register._pairs(seed, LAMP_DRAWING, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()})}
	result = {}
	for number in CRYSTALS:
		(rough,), _ = register._locate(seed, pairs, LAMP_DRAWING, [f"crystal-{number}"], (9.0, 9.0))
		(point,), enclosed = register._locate(seed, pairs, LAMP_DRAWING, [f"crystal-{number}"], rough)
		if not enclosed:
			raise RuntimeError(f"the lamp drawing's controls no longer enclose crystal lamp {number}")
		result[number] = {"x": round(point[0], 3), "y": round(point[1], 3)}
	if (worst := max(register._left_out(pairs[LAMP_DRAWING]))) > seed["limit"]:
		raise RuntimeError(f"the lamp drawing misses a control left out of its fit by {worst:.4f}")
	return json.dumps(result)


def crystals(root: Path) -> dict[int, dict[str, float]]:
	"""The crystal bank's nine lamps on the manual's lamp drawing, the only source that shows their places."""
	return {int(k): v for k, v in json.loads(_crystals(root, placements.sha(root / GAME.register))).items()}


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = (physical.get("notes", "") + " " + text).strip()


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Write every placement. A device that already carries placements got them from the curator's seed; they stay ``observed``."""
	devices, seeded = placements.devices_by_key(definition), {}
	for key, device in devices.items():
		if device.get("spatial", {}).get("status") == "observed":
			seeded[key] = device.pop("spatial")["placements"]
	if set(seeded) != set(OPEN) - {("switch", 10), ("solenoid", 1)}:
		raise RuntimeError(f"the seed's observed places and their reasons differ: {sorted(set(seeded) ^ set(OPEN))}")
	outhole = placements.positions(GAME, root)["positions"][OUTHOLE]
	for key in (("switch", 10), ("solenoid", 1)):
		seeded[key] = [{"id": f"{devices[key]['id']}.p1", "role": placements.ROLES[key[0]], "space": "playfield", "x": outhole["x"], "y": outhole["y"], "provenance": {"status": "observed", "source_refs": [*outhole["sources"], MANUAL]}}]
	for key, found in seeded.items():
		if key not in PLAN:
			devices[key]["spatial"] = {"status": "observed", "placements": found}
	for number, point in crystals(root).items():
		device = devices["lamp", number]
		device["spatial"] = {"status": "validated", "placements": [{"id": f"{device['id']}.p1", "role": "emitter", "space": "playfield", **point, "provenance": {"status": "validated", "source_refs": [MANUAL, TABLE]}}]}
		_note(device, f"Position: {CRYSTAL_NOTE}.")
	for number in CHASE:
		devices["solenoid", number]["spatial"] = {"status": "unplaced"}
	placements.apply(game(definition), definition, root)
	for number in CHASE:
		del devices["solenoid", number]["spatial"]
	for key, found in seeded.items():
		if key in PLAN:
			spatial = devices[key]["spatial"]
			spatial["placements"] = sorted(spatial["placements"] + found, key=lambda item: int(item["id"].rsplit(".p", 1)[1]))
			spatial["status"] = "observed"
		_note(devices[key], f"Position not confirmed: {OPEN[key]}.")
	return definition


def blockers(definition: dict[str, Any]) -> list[dict[str, Any]]:
	devices = placements.devices_by_key(definition)
	return [
		{"dimension": "spatial_placement", "records": [devices["solenoid", n]["id"] for n in CHASE], "reason": CHASE_REASON, "resolution": "Photographs of an original pair of tubes on the ramps with each circuit lit in turn, on two machines. They also settle the count."},
		{"dimension": "spatial_placement", "records": [devices[key]["id"] for key in sorted({**OPEN, **UNSETTLED})], "reason": "Their placements, or some of them, are observed only; the list of unresolved placements gives the reason for each.",
			"resolution": "As named there for each placement."},
	]


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	filled = {**definition, "outputs": [{"spatial": {"status": "unplaced"}, **d} for d in definition["outputs"]]}
	data, devices = placements.report(game(definition), filled, root), placements.devices_by_key(definition)
	planned = {row["placement_id"] for row in data["placements"]}
	found = [(key, entry) for key in OPEN for entry in devices[key]["spatial"]["placements"] if entry["id"] not in planned]
	data["unresolved"] += [{"placement_id": entry["id"], "reason": OPEN[key]} for key, entry in found]
	data["observed_placements"] = [{"placement_id": entry["id"], "x": entry["x"], "y": entry["y"], "source_refs": entry["provenance"]["source_refs"]} for _, entry in found]
	data["one_drawing_alone"] = {"page": LAMP_DRAWING, "basis": CRYSTAL_NOTE, "placements": [{"placement_id": devices["lamp", n]["spatial"]["placements"][0]["id"], **point} for n, point in crystals(root).items()]}
	data["placement_count"] += len(found) + len(CRYSTALS)
	places = [(key[0], entry) for key, device in devices.items() for entry in device.get("spatial", {}).get("placements", [])]
	data["counts"] = {group: len([key for key, d in devices.items() if key[0] == group and d.get("spatial", {}).get("placements")]) for group in placements.GROUPS}
	data["placements_by_status"] = {status: sum(entry["provenance"]["status"] == status for _, entry in places) for status in ("validated", "observed")}
	data["withdrawn"] = [{"placement_id": f"{devices['solenoid', GI]['id']}.p20", "x": 0.09845, "y": 0.060381, "reason": "The table draws a bulb there. It is a large round hole without a socket on every underside at hand, and leads pass through it."}]
	data["blockers"] = blockers(definition)
	return data


def report_markdown(data: dict[str, Any]) -> str:
	alone = data["one_drawing_alone"]
	counts, by_status = data["counts"], data["placements_by_status"]
	shared = placements.report_markdown(GAME, data).rstrip("\n").split("\n")
	shared[2] = (f"{counts['switch']} switches, {counts['lamp']} lamps and {counts['solenoid']} coils, flash circuits and illumination have {data['placement_count']} placements: "
		f"{by_status['validated']} are `validated`, {by_status['observed']} are `observed`. The three chase circuits have none. The JSON report lists every position with its checks.")
	lines = ["\n".join(shared), "", "## Placements that rest on one drawing alone", "",
		f"The nine lamps of the crystal bank take {alone['basis']}. The page's controls surround them, and photographs of the bank on two machines show the same nine lenses in the same rows of two, three and four; they were not measured.", "",
		"| Placement | x | y |", "| --- | ---: | ---: |", *(f"| `{row['placement_id']}` | {row['x']} | {row['y']} |" for row in alone["placements"]), "", "## Withdrawn", "",
		*(f"- `{row['placement_id']}` ({row['x']}, {row['y']}): {row['reason']}" for row in data["withdrawn"]), "", "## What keeps the record partial", "",
		*(f"- {', '.join(f'`{name}`' for name in item['records'])}: {item['reason']} Resolution path: {item['resolution']}" for item in data["blockers"]), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

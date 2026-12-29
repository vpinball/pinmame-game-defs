"""Mary Shelley's Frankenstein (Sega 1995) placements: a photo register, and a table or drawing place for what it cannot confirm."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "sega.mary-shelley-s-frankenstein.1995"
MANUAL = "manual.mary-shelley-s-frankenstein.production"
TABLE = "vpx-table.mary-shelley-s-frankenstein.1-2"
OWNERS = "photos.mary-shelley-s-frankenstein.owners"
FOLDER = Path("by-machine") / MACHINE_ID
PHOTOS = FOLDER / "photos/pinside-photographs-2026-12-26"
DRAWINGS = FOLDER / "location-drawings"
PHOTO_MANIFEST = "4a2ceb3613d436037933701ebdd7d714303465717da42ef433a07495e25f2b47"
DRAWING_MANIFEST = "506e8f0d371f00e16022155b10fed06cec2a70f019473196cff0e57c9075082c"

# The playfield sockets of the G.I. relay in the order of their published ids; the last ten have no light in the table.
ILLUMINATION = (
	"g-275b", "g-1435", "sll2", "slr2", "g-55", "g-163", "g-32", "g-658", "g-78", "g-205", "g-275", "g-103", "g-848", "g-1235", "g-1163", "g-1722", "g-1757", "g-1787", "g-1743", "g-1805", "sl-345", "sl-1361",
	"g-555", "g-497", "g-370", "g-267", "g-1055", "g-1127", "g-1575", "g-1622", "g-393", "g-478",
)
BUMPERS = ("b-top", "b-left", "b-right", "b-bot")
INSERTS = {**{n: f"insert-{n}" for n in (*range(1, 13), *range(17, 25), *range(33, 48), 55)}, 25: "jack-25", 26: "jack-50", 27: "jack-27", 28: "jack-28"}
TARGETS = (*range(17, 25), 28, 29)
SLOTS = (16, *range(33, 41), 56)
FLASHERS: dict[int, tuple[str, ...]] = {
	25: ("notch-1r",), 26: ("c-85b",), 27: ("notch-3r",), 28: ("c-88", "i-363", "i-410"), 29: ("h-1810", "i-1700"), 30: ("h-328",), 31: ("c-ur", "h-1198", "oval-937"),
}
PLAN: dict[placements.Key, str | tuple[str, ...]] = {
	**{("lamp", n): name for n, name in INSERTS.items()}, **{("lamp", 13 + i): name for i, name in enumerate(BUMPERS)},
	**{("switch", n): f"sw{n}" for n in (*TARGETS, 45, 46, 54)}, **{("switch", n): f"slot-{n}" for n in SLOTS}, **{("switch", 41 + i): name for i, name in enumerate(BUMPERS)},
	("switch", 15): "BallRelease", ("switch", 25): "oval-25", ("switch", 26): "hole-1313", ("switch", 27): "hole-1570", ("switch", 31): "scoop-u", ("switch", 32): "scoop-l",
	("switch", 47): "sll", ("switch", 48): "slr", ("switch", 53): "vuk", ("switch", 55): "eject-hole",
	("solenoid", 2): "BallRelease", ("solenoid", 3): "AutoPlunger", ("solenoid", 4): "scoop-l", ("solenoid", 5): "scoop-u", ("solenoid", 6): "eject-hole", ("solenoid", 7): "vuk",
	("solenoid", 9): "trUpperRampTrap1", ("solenoid", 11): ILLUMINATION, ("solenoid", 12): "trUpperRampTrap2", ("solenoid", 13): "big", ("solenoid", 14): "h-1597", ("solenoid", 16): "laser-coil",
	**{("solenoid", 17 + i): name for i, name in enumerate(BUMPERS)}, ("solenoid", 21): "sll", ("solenoid", 22): "slr", **{("solenoid", n): names for n, names in FLASHERS.items()},
}
EMITTERS = (11, 15, *range(25, 32))
# The number in the placement id where a place is new. The number of a place that was given up is not used again.
NUMBERS: dict[placements.Key, tuple[int, ...]] = {
	("switch", 31): (2,), ("switch", 32): (2,), ("solenoid", 4): (2,), ("solenoid", 5): (2,), ("solenoid", 13): (3,), ("solenoid", 14): (2,), ("solenoid", 16): (2,),
	("solenoid", 26): (2,), ("solenoid", 28): (1, 2, 6), ("solenoid", 29): (1, 3), ("solenoid", 30): (4,),
}

# What is placed but not confirmed: key -> (placement number, where its coordinate comes from, a name there).
OPEN: dict[placements.Key, tuple[tuple[int, str, str], ...]] = {
	**{("switch", n): ((1, "trough", str(n)),) for n in range(9, 15)}, ("solenoid", 1): ((1, "object", "BallLockout"),),
	**{("lamp", n): ((1, "object", f"lPlasticBulb{n}"),) for n in (29, 30, 48)}, ("lamp", 31): ((1, "drawing", "lamp-31"),), ("lamp", 32): ((1, "drawing", "lamp-32"),), ("lamp", 56): ((2, "drawing", "lamp-56"),),
	("solenoid", 15): tuple((i, "object", f"lFlasher15{letter}") for i, letter in enumerate(("Ab", "Ba", "Ca", "Da"), 1)),
	("solenoid", 26): ((1, "object", "lFlasher2Ab"),), ("solenoid", 28): ((5, "position", "i-165"),), ("solenoid", 30): ((1, "position", "c-ul"), (2, "position", "h-438")),
}
# The trough's six ball places on the board: the right-hand one and the step to the next, one ball's width along the cut-out, in pixels of the playfield picture.
TROUGH_RIGHT, TROUGH_STEP, PICTURE = (1461.0, 3684.0), (-88.4, 46.0), (1897, 4096)

_TWO_CAMERAS = "Read the part on photographs of two machines through the cameras of tools/photo_cameras.py, or find a photograph that shows it straight from above"
_RAISED = "the bulb stands above the board on a plastic, so neither the bare boards nor the undersides show it, and the lamp drawing (PDF 37) prints only the number near it. The place is the table's light"
_SIGN = "the bulb hangs under the front edge of the North Pole sign, above the board. Photographs show the three bulbs of the sign side by side, and the place is the one that the lamp drawing (PDF 37) prints; the table has a light for the middle one only, {apart} away"
_TROUGH = ("the switch hangs under the board in the trough. Its place is laid out along the trough's cut-out from the side view of the trough (PDF 57 / printed 53), one ball's width from switch to switch; the table has no object for it and the undersides hide it")
WIRE = "Follow the wires of each socket on an open machine: "
REASONS: dict[placements.Key, tuple[str, str]] = {
	**{("switch", n): (_TROUGH, "Photograph the trough from below with its cover off, or measure the switches on a removed trough") for n in range(9, 15)},
	("solenoid", 1): ("the table's kicker marks where the lock-out holds the ball, and the coil drawing (PDF 39) covers the coil with its number", "Photograph the lock-out assembly from below with the trough's cover off"),
	**{("lamp", n): (_RAISED, _TWO_CAMERAS) for n in (29, 30, 48)}, **{("lamp", n): (_SIGN, _TWO_CAMERAS) for n in (31, 32, 56)},
	("solenoid", 15): ("the four places are the table's. The flash lamp drawing (PDF 39) prints its four stars at {drawn}. The first and third lie farther apart than the limit, and the undersides show sockets near these places that no photograph lets one assign to this circuit or to 7R", WIRE + "BRN-VIO is output 15 and BLK-VIO is 7R"),
	("solenoid", 26): ("the first of the two bulbs, in the dome on the left wall, stands above the board; the table's light is {apart} from the star on the flash lamp drawing (PDF 39)", _TWO_CAMERAS),
	("solenoid", 28): ("the left one of the three clear yellow inserts between the bumpers, whose socket stands at one place on three undersides. Both other sources put this bulb farther away than the limit: the star of the flash lamp drawing (PDF 39) lies {apart} from it and the light of the table 0.036. "
		"The photographs do not show the tracer of the socket's black wire", WIRE + "BLK-YEL is 4R"),
	("solenoid", 30): ("the undersides of four machines show exactly three flash lamp sockets with the orange supply wire in the left rear corner, as many as the driver table gives 6R. Two of them, the first two placements, have no star on the flash lamp drawing (PDF 39) within the limit: "
		"it prints its stars at {drawn}, and the second one stands over a hole that is empty on all four machines. The tracers of the black wires cannot be told apart on the photographs", WIRE + "BLK-BLU is 6R"),
}
DRAWN = {("solenoid", 15): ("flash-lamp-drawing", ("f-15-1", "f-15-2", "f-15-3", "f-15-4")), ("solenoid", 26): ("flash-lamp-drawing", ("f-26-rear",)), ("solenoid", 28): ("flash-lamp-drawing", ("f-28-3",)), ("solenoid", 30): ("flash-lamp-drawing", ("f-30-1", "f-30-2", "f-30-3"))}

_INSERT = "the insert; its bulb stands in a socket below it"
_BUMPER = "the middle of the pop bumper's cut-out"
_ROLLOVER = "the slot in the board in which the rollover's wire stands"
_SLING = "the slot of the slingshot's kicking arm"
_TARGET = "the middle of the stand-up target's face, in front of the slot of its bank"
_HOLE = "the hole in the board below the stand-up target's switch"
_UPKICKER = "the table's kicker at the right end of the trough, where the ball lies on the up-kicker; the coil and parts drawings put the up-kicker there"
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _INSERT for n in INSERTS}, **{(group, first + i): _BUMPER for group, first in (("lamp", 13), ("switch", 41), ("solenoid", 17)) for i in range(4)},
	**{("switch", n): _TARGET for n in TARGETS}, **{("switch", n): _ROLLOVER for n in SLOTS}, ("switch", 26): _HOLE, ("switch", 27): _HOLE, ("switch", 25): "the slot in the board below the stand-up target",
	("switch", 15): _UPKICKER, ("solenoid", 2): _UPKICKER, ("switch", 45): "the wire gate at the ramp's entrance, at the bracket that both drawings print across the ramp",
	("switch", 46): "the wire gate at the ramp's exit. The coil drawing and the flash lamp drawing (PDF 39) print the bar that the switch drawing (PDF 35) labels 46, about 0.02 nearer the rear", ("switch", 54): "the spinner in its gate",
	**{(group, n): "the middle of the scoop's cut-out in the board; the table holds the ball farther inside the scoop" for group, n in (("switch", 31), ("switch", 32), ("solenoid", 4), ("solenoid", 5))},
	**{(group, n): _SLING for group, n in (("switch", 47), ("switch", 48), ("solenoid", 21), ("solenoid", 22))},
	**{(group, n): "the hole of the up-kicker" for group, n in (("switch", 53), ("solenoid", 7))}, **{(group, n): "the eject hole" for group, n in (("switch", 55), ("solenoid", 6))},
	("solenoid", 3): "the plunger of the auto launcher at the front end of the shooter lane",
	**{("solenoid", n): "the trap door in the upper level ramp, on which the coil drawing prints this coil's number" for n in (9, 12)},
	("solenoid", 11): "32 lamp sockets in the board, in this order. Each one is a hole on the scan and on photographs of bare boards, and holds a socket with a G.I. wire on the bare underside of one of them. The relay itself is not on the playfield",
	("solenoid", 13): "the middle of the round cut-out below the creature. The coil drawing shows the axle of the arms across it, and the coil hangs under it. The hands into which the balls drop are at about 0.31, 0.11 and 0.60, 0.11 in the table",
	("solenoid", 14): "the hole through which the diverter's shaft passes. Undersides of four machines show the crank on it, and the parts drawing (PDF 55) the coil beside it; the blade swings above the board to the left of the hole",
	("solenoid", 16): "the coil of the kickback on the coil drawing (PDF 39) and on the view of the playfield from below (PDF 55), which are pages of one manual: this place rests on one drawing alone. The ball lies on rollover 37, about 0.06 nearer the rear",
	("solenoid", 25): "the notch at the end of the middle stand-up bank in which the flash lamp stands", ("solenoid", 27): "the notch at the end of the right stand-up bank in which the flash lamp stands",
	("solenoid", 26): "the second placement, the hole in the board left of the bottom stand-up bank",
	("solenoid", 28): "the hole left of the bumpers for the first placement, and the rear and the right one of the three clear yellow inserts between the bumpers for the second and the last. The flash lamp drawing prints stars for the three inserts only and leaves out the fourth bulb of the driver table. That one is the hole: the table has a light of this circuit there and four undersides show a flash lamp socket",
	("solenoid", 29): "the hole beside the spinner lane and the round blue insert before the right orbit, in this order",
	("solenoid", 30): "the last placement, a hole in the board in the left rear corner with a flash lamp socket below it",
	("solenoid", 31): "the hole in the right rear corner, the round hole and the oval hole left of the up-kicker, in this order; each has a flash lamp socket below it",
}


def device_role(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" and key[1] in EMITTERS else placements.ROLES[key[0]]


DEVICES = {
	("switch", 31): "switch.sarcophagus-upper-scoop", ("switch", 32): "switch.geneva-lower-scoop", ("solenoid", 4): "coil.geneva-lower-scoop-kick-big", ("solenoid", 5): "coil.sarcophagus-upper-scoop-kick-big",
	("solenoid", 13): "coil.creature-arms-throw", ("solenoid", 14): "coil.right-orbit-ball-diverter", ("solenoid", 16): "coil.laser-kick-kickback", ("solenoid", 26): "flasher.flasher-2r-above-f-r",
	("solenoid", 28): "flasher.flasher-4r-pop-bumpers", ("solenoid", 29): "flasher.flasher-5r-by-spinner", ("solenoid", 30): "flasher.flasher-6r-upper-left-corner",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Mary Shelley's Frankenstein (Sega 1995)", driver="frankst", definition=Path("machines/partial/sega/mary-shelley-s-frankenstein-1995.json"),
	geometry=Path("tools/seeds/sega/mary-shelley-s-frankenstein-1995-geometry.json"), geometry_sha256="5c3bb5f1055723f1c18ec6d6e11a5ccec1356e1894ceaf899431100128072f94",
	register=Path("tools/seeds/sega/mary-shelley-s-frankenstein-1995-photo-register.json"), register_sha256="bb57556dddaa7a7ba46cc0771c51cb4f2dc229db787dfbb4d4db2ad8b9e08228",
	table=placements.Table(source=TABLE, folder=Path("sega/mary-shelley-s-frankenstein-1995"), filename="Mary Shelley's Frankenstein (Sega 1995) v1.2.vpx", sha256="6f254182c77934f6a62fb02f675578532a40d14b87902a2944d1ba56280c3d2c", size=148905984, manifest_sha256="445c14af3a52b3f3039f59cc54fe617919e4654660a8a858781b080a52b499c2", file_count=888, byte_count=179073322, script_sha256="53f8c80ad721dd92916c0d318decf95b4c4434c94a3c0efa3648b87f332fe571"),
	page_sources={"/photos/pinside-photographs-2026-12-26/": OWNERS, "/location-drawings/": MANUAL, "extracted-vpxtool/": TABLE},
	picture_folders=(("PINMAME_MANUALS_ROOT", PHOTOS, PHOTO_MANIFEST), ("PINMAME_MANUALS_ROOT", DRAWINGS, DRAWING_MANIFEST)),
	plan=PLAN, projections=PROJECTIONS, extra_sources={key: (MANUAL,) for key in PLAN if key != ("solenoid", 11)}, roles={("solenoid", n): "emitter" for n in EMITTERS},
	role_ids=True, id_separator=".", published_ids={key: tuple(f"{DEVICES[key]}.{device_role(key)}.{n}" for n in numbers) for key, numbers in NUMBERS.items()})


def objects(root: Path) -> dict[str, register.Point]:
	return {name: (o["x"], o["y"]) for name, o in placements.read_seeds(GAME, root)[0]["objects"].items()}


def drawn(root: Path, page: str, read: str) -> register.Point:
	"""Where a location drawing has a part that no placement is confirmed by; the controls need not enclose it."""
	seed = placements.read_seeds(GAME, root)[1]
	pairs = {page: register._pairs(seed, page, objects(root))}
	(rough,), _ = register._locate(seed, pairs, page, [read], (9.0, 9.0))
	(place,), _ = register._locate(seed, pairs, page, [read], rough)
	return round(place[0], 3), round(place[1], 3)


def _place(root: Path, known: dict[str, Any], basis: str, name: str) -> tuple[register.Point, list[str]]:
	if basis == "object":
		return objects(root)[name], [TABLE, MANUAL]
	if basis == "drawing":
		return drawn(root, "lamp-drawing", name), [TABLE, OWNERS, MANUAL]
	if basis == "position":
		return (known[name]["x"], known[name]["y"]), [*known[name]["sources"], MANUAL]
	steps = 14 - int(name)
	return tuple(round((a + steps * b) / size, 3) for a, b, size in zip(TROUGH_RIGHT, TROUGH_STEP, PICTURE)), [TABLE, MANUAL]


def _reason(root: Path, key: placements.Key) -> tuple[str, dict[str, Any]]:
	text, found = REASONS[key][0], {}
	table = objects(root)
	if key in DRAWN:
		page, reads = DRAWN[key]
		found["drawn"] = {read: list(drawn(root, page, read)) for read in reads}
		if key != ("solenoid", 30):
			places = table | {name: (p["x"], p["y"]) for name, p in placements.positions(GAME, root)["positions"].items()}
			found["apart"] = {name: round(register.distance(places[name], place), 3) for (_, _, name), place in zip(OPEN[key], found["drawn"].values(), strict=True)}
	elif key in (("lamp", 31), ("lamp", 32), ("lamp", 56)):
		found["apart"] = {"lPlasticBulb56": round(register.distance(table["lPlasticBulb56"], drawn(root, "lamp-drawing", "lamp-56")), 3)}
	apart = list(found.get("apart", {}).values())
	return text.format(apart=apart[0] if apart else "", drawn="; ".join(f"{x}, {y}" for x, y in found.get("drawn", {}).values())), found


def open_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	devices, known, rows = placements.devices_by_key(definition), placements.positions(GAME, root)["positions"], []
	for key, places in sorted(OPEN.items()):
		device, role, (reason, found) = devices[key]["id"], device_role(key), _reason(root, key)
		for number, basis, name in places:
			(x, y), sources = _place(root, known, basis, name)
			rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "role": role, "x": x, "y": y, "basis": basis, "part": name, "status": "observed",
				"reason": reason, "compared": found, "resolution_path": REASONS[key][1], "source_refs": sources})
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, later, told = placements.devices_by_key(definition), [], set()
	for key, planned in PLAN.items():
		if key in NUMBERS and DEVICES[key] != devices[key]["id"]:
			raise RuntimeError(f"published ids name another device: {DEVICES[key]}")
	for row in open_rows(definition, root):
		key = (row["group"], row["address"])
		device = devices[key]
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": "observed", "source_refs": row["source_refs"]}}
		if key not in told:
			told.add(key)
			later.append((device, f" Position not confirmed: {row['reason']}. Resolution path: {row['resolution_path']}."))
		if key in PLAN:
			later.append((device, entry))
		else:
			device.setdefault("spatial", {"status": "observed", "placements": []})["placements"].append(entry)
	placements.apply(GAME, definition, root)
	for device, item in later:
		if isinstance(item, str):
			device["physical"]["notes"] = device["physical"]["notes"].rstrip() + item
		else:
			device["spatial"]["placements"].append(item)
			device["spatial"]["placements"].sort(key=lambda p: int(p["id"].rsplit(".", 1)[1]))
			device["spatial"]["status"] = "observed"
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, rows = placements.report(GAME, definition, root), open_rows(definition, root)
	if definition["coverage"]["status"] != "partial" or "spatial_placement" not in definition["coverage"]["missing"]:
		raise RuntimeError("the unconfirmed places keep this machine partial")
	keys = set(PLAN) | set(OPEN)
	data["placement_count"] += len(rows)
	data["counts"] = {group: sum(key[0] == group for key in keys) for group in sorted({key[0] for key in keys})}
	data |= {"format": "pinmame-spatial-blockers", "status": f"partial at {GAME.definition.as_posix()}", "not_confirmed": rows,
		"unresolved": [{"placement_id": row["placement_id"], "reason": row["reason"], "resolution_path": row["resolution_path"]} for row in rows]}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	text = placements.report_markdown(GAME, data | {"unresolved": []}).rstrip("\n")
	first = next(line for line in text.splitlines() if "in all, and every one is `validated`" in line)
	counts, rows = data["counts"], data["not_confirmed"]
	head = f"{counts['switch']} switches, {counts['lamp']} lamps and {counts['solenoid']} coils and flash lamp circuits have {data['placement_count']} placements. {data['placement_count'] - len(rows)} are `validated`; {len(rows)}, listed at the end, are `observed`. The JSON report lists every position with its checks."
	lines = [text.replace(first, head), "", "## Not confirmed", "", "| Placement | x | y | Taken from |", "| --- | ---: | ---: | --- |"]
	basis = {"object": "table object `{}`", "drawing": "lamp drawing, `{}`", "position": "photo register, `{}`", "trough": "side view of the trough, switch {}"}
	lines += [f"| `{r['placement_id']}` | {r['x']} | {r['y']} | {basis[r['basis']].format(r['part'])} |" for r in rows] + [""]
	groups: dict[tuple[str, str], list[str]] = {}
	for r in rows:
		names = groups.setdefault((r["reason"], r["resolution_path"]), [])
		if r["device_id"] not in names:
			names.append(r["device_id"])
	lines += [f"- {', '.join(f'`{n}`' for n in names)}: {reason}. Resolution path: {path}." for (reason, path), names in groups.items()]
	lines += ["", "The place of `coil.laser-kick-kickback` rests on one factory drawing alone: PDF 39 and PDF 55 are pages of one manual. The controls of PDF 39 enclose the drawn coil, and no photograph or table object shows the coil elsewhere.", "",
		"At least one machine carries spotlights on posts beside the inserts. They can be turned by hand and are not placed.", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

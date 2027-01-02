"""Popeye Saves the Earth (1994) placements: the photo register over the table's two playfield pictures, and table objects beside the factory drawings."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Callable

import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "bally.popeye-saves-the-earth.1994"
TABLE = "vpx-table.popeye-saves-the-earth.jpj-mfuegemann-team-pp-1.1"
PHOTOS = "photos.popeye-saves-the-earth.owners"
ROTISSERIE = "photos.popeye-saves-the-earth.restorations"
IPDB_PHOTO = "photo.popeye-saves-the-earth.ipdb"
BLANK = "scan.popeye-saves-the-earth.blank-playfield"
MANUAL = "manual.bally.popeye-saves-the-earth.1994"
PARTS = "parts.bally.popeye-saves-the-earth.1994"
REVIEW = Path("popeye-saves-the-earth-1994")
PHOTO_MANIFEST = "3d278d5d3fd9bd504be206b1e03f6de2fbaacf87ecb1598a472d18e770ef86ab"
ROTISSERIE_MANIFEST = "9baf115e839a003096a328f3bfe92c0d0132fa1b9a9452c3cf65d6accffe266b"
IPDB_MANIFEST = "2df78f1c4c99cad1a3401662924664f0d56def669780a7646b3c2ca24c3f64ce"
DRAWINGS_MANIFEST = "879859523eb3235456606dc7ccef001d2277434f9bcfce3dd610b8d8f54dbec8"
BLANK_MANIFEST = "36b2f2635c40b4952bcc04e5a2d31ed5906f7e7cc6b9a0dcc197af46f1c5a8e1"
GI_GROUP = "pinmame.output.gi"

LANES = (11, 15, 25, 42, 74, 75, 78, 85, 86, 88)
TARGETS = (26, 27, 28, 38, 58, 61, 62, 71, 72, 73)
JETS = {"left": (16, 9), "right": (17, 10), "center": (18, 11)}
INSERTS = (*range(11, 19), *range(31, 38), *range(41, 49), *range(51, 59), 61, 63, 64, 65, 66, 76, 77, 78, 81, 82, 85)
# The playfield sockets of the two strings of the main playfield: public address -> position names.
ILLUMINATION = {0: tuple(f"gi-1-{n:02d}" for n in range(1, 16)), 1: tuple(f"gi-2-{n:02d}" for n in range(1, 12))}
# A socket nearer than this to the middle line is not assigned with certainty to the left or the right string.
MIDDLE = 0.1
UPPER_STRING = 4


def _plan() -> dict[placements.Key, str | tuple[str, ...]]:
	plan: dict[placements.Key, str | tuple[str, ...]] = {("switch", n): f"lane-{n}" for n in LANES} | {("switch", n): f"target-{n}" for n in TARGETS}
	plan.update({("switch", 31): "left-popper", ("switch", 32): "right-popper", ("switch", 33): "opto-33", ("switch", 34): "opto-34", ("switch", 41): ("target-41-rear", "target-41-front"),
		("switch", 56): "trough-opening", ("switch", 76): ("sling-76-rear", "sling-76-front"), ("switch", 77): ("sling-77-rear", "sling-77-front")})
	plan.update({("switch", n): "wheel-motor" for n in (46, 47, 48)})
	for side, (switch, coil) in JETS.items():
		plan.update({("switch", switch): f"jet-{side}", ("solenoid", coil): f"jet-{side}"})
	plan.update({("solenoid", 1): "right-popper", ("solenoid", 2): "left-popper", ("solenoid", 4): "diverter", ("solenoid", 12): "sling-arm-left", ("solenoid", 13): "sling-arm-right",
		("solenoid", 17): "wheel-motor", ("solenoid", 19): "insert-16", ("solenoid", 21): "insert-51", ("solenoid", 23): "dome-23", ("solenoid", 26): "insert-56",
		("solenoid", 45): "flipper-right", ("solenoid", 46): "flipper-right", ("solenoid", 47): "flipper-left", ("solenoid", 48): "flipper-left"})
	plan.update({("lamp", n): f"insert-{n}" for n in INSERTS})
	return plan


_JET = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the playfield"
_WHEEL = "the opening for the wheel's motor; the three light barriers of the code wheel are part of the motor assembly"
_PIVOT = "the flipper's shaft"
_UNDER = "the coil hangs below the playfield"
_TROUGH = "the opening over the left end of the trough, through which a drained ball falls"
_GATE = "a light switch gate over the animal ramp, where the ball rolls into the animal's pen"
_DRAWN = "the place the factory drawing gives; the part sits below the playfield and no picture shows it from above"
PROJECTIONS: dict[placements.Key, str] = {
	**{("switch", n): "the slot of the rollover" for n in LANES}, **{("switch", n): "the standup target's share of its slot in the playfield" for n in TARGETS},
	("switch", 31): "the hole of the left popper", ("switch", 32): "the hole of the right popper", ("switch", 33): "the middle between the two openings of the light barrier across the right loop",
	("switch", 34): "the opening of the light barrier at the ramp's entrance", ("switch", 41): "the two standup targets of the bank at equal parts of its slot in the upper playfield, the rear one first",
	("switch", 56): _TROUGH, **{("switch", n): "the two leaf switches of the slingshot, behind and in front of the kicker arm, the rear one first" for n in (76, 77)},
	**{("switch", n): _WHEEL for n in (46, 47, 48)}, **{("switch", switch): _JET for switch, _ in JETS.values()}, **{("solenoid", coil): _JET for _, coil in JETS.values()},
	("solenoid", 1): f"the popper's hole; {_UNDER}", ("solenoid", 2): f"the popper's hole; {_UNDER}", ("solenoid", 4): "the opening through which the kicker strikes the ball on the animal ramp",
	("solenoid", 12): _SLING, ("solenoid", 13): _SLING,
	("solenoid", 17): "the opening for the wheel's motor", **{("solenoid", n): "the arrow insert, which the bulb lights from below beside the lamp" for n in (19, 21, 26)},
	("solenoid", 23): "the red dome beside the skill wheel", **{("solenoid", n): _PIVOT for n in (33, 34, 35, 36, 45, 46, 47, 48)},
	**{("lamp", n): "the insert; its bulb stands below it" for n in (*INSERTS, *range(21, 29), 38)},
}

# Table objects that the factory drawing confirms: device -> object, drawing page, its read.
CONFIRMED: dict[placements.Key, tuple[str, str, str]] = {
	("switch", 36): ("EscalatorPopper", "switch-drawing", "mark-36"), ("solenoid", 8): ("EscalatorPopper", "solenoid-drawing", "mark-8"), ("switch", 57): ("BallRelease", "switch-drawing", "mark-57"),
	("solenoid", 3): ("Plunger", "solenoid-drawing", "mark-3"), ("switch", 63): ("Trigger63", "switch-drawing-upper", "mark-63"), ("switch", 81): ("Kicker81Up", "switch-drawing-upper", "mark-81"),
	**{("switch", 63 + n): (f"gate0{n}", "switch-drawing", f"mark-{63 + n}") for n in range(1, 6)},
	**{("solenoid", n): ("UpperRightFlipper", "solenoid-drawing-upper", "flipper-upper-right") for n in (33, 34)}, **{("solenoid", n): ("UpperLeftFlipper", "solenoid-drawing-upper", "flipper-upper-left") for n in (35, 36)},
	**{("lamp", n): (f"Lamp{n}", "lamp-drawing", f"mark-{n}") for n in (*range(21, 29), 38)},
}
PROJECTIONS.update({("switch", 36): "the hole of the escalator popper", ("solenoid", 8): f"the popper's hole; {_UNDER}", ("switch", 57): "the upper end of the trough, where the ball leaves it",
	("solenoid", 3): "the ball shooter's tip at the lower end of the shooter lane", ("switch", 63): "the rollover at the escalator's upper end", ("switch", 81): "the hole in the upper playfield that drops the ball into the wheel",
	**{("switch", n): _GATE for n in range(64, 69)}})

# Single sources, or two that lie farther apart than the register allows: device -> object or None, drawing page or None, its read, what the place is.
_ANIMAL = "the lamp beside the animal's pen on the animal ramp"
_BANK = "the lamp board beside the two-bank targets"
Single = tuple[str | None, str | None, str, str]
OBSERVED: dict[placements.Key, tuple[Single, ...]] = {
	("switch", 35): (("Trigger35", None, "", "the light barrier across the end of the centre ramp; the drawing does not show the number"),),
	("switch", 37): ((None, "switch-drawing", "mark-37", "the light barrier at the wheel's exit"),),
	("switch", 43): ((None, "switch-drawing", "mark-43", _DRAWN),), ("switch", 44): ((None, "switch-drawing", "mark-44", _DRAWN),), ("switch", 45): ((None, "switch-drawing", "mark-45", _DRAWN),),
	("switch", 87): ((None, "switch-drawing", "mark-87", _DRAWN),), **{("switch", n): ((None, "switch-drawing", f"mark-{n}", "a light barrier of the trough below the apron, at the place the factory drawing gives"),) for n in range(51, 56)},
	("switch", 82): (("Trigger82", "switch-drawing-upper", "mark-82", "the light barrier behind the doorways of the centre ramp, between the left and the middle one"),),
	("switch", 83): (("Trigger83", "switch-drawing-upper", "mark-83", "the light barrier behind the doorways of the centre ramp, between the middle and the right one"),),
	("switch", 84): (("Trigger84", "switch-drawing-upper", "mark-84", "the rollover where the upper playfield's upper left shot enters the animal ramp"),),
	("solenoid", 5): (("BallRelease", "solenoid-drawing", "mark-5", "the exit of the trough, where the coil lifts the ball; the drawing puts the number at the trough's opening, at the other end"),),
	("solenoid", 6): ((None, "solenoid-drawing", "mark-6", _DRAWN),), ("solenoid", 16): ((None, "solenoid-drawing", "mark-16", _DRAWN),),
	("solenoid", 14): (("LeftGate", "solenoid-drawing", "mark-14", "the one-way gate at the rear of the left loop"),), ("solenoid", 15): (("RightGate", "solenoid-drawing", "mark-15", "the one-way gate at the rear of the right loop"),),
	("solenoid", 18): ((None, "solenoid-drawing-upper", "mark-18", "a bulb under the upper playfield's left cover, at the place the factory drawing gives"),),
	("solenoid", 20): ((None, "solenoid-drawing-upper", "mark-20", "a bulb under the upper playfield's right cover, at the place the factory drawing gives"),),
	("solenoid", 22): (("FLamp22", "solenoid-drawing-upper", "mark-22", "the red dome at the left rear corner"), (None, "solenoid-drawing", "mark-22", "the blue dome at the left edge")),
	("solenoid", 24): ((None, "solenoid-drawing", "mark-24", "the blue dome on the back panel, at the rear edge"),),
	("solenoid", 27): ((None, "solenoid-drawing", "mark-27", "the bulb in the nose of Bluto's face above the lock"),),
	("solenoid", 28): ((None, "solenoid-drawing", "mark-28", "the yellow dome beside the right loop"),),
	**{("lamp", n): ((f"Lamp{n}", "lamp-drawing", f"mark-{n}", _ANIMAL),) for n in (62, 67, 68, 73, 75)}, **{("lamp", n): ((f"Lamp{n}", "lamp-drawing-upper", f"mark-{n}", _BANK),) for n in (83, 84)},
}
# Flashers with one bulb below a register insert and another one among the observed.
SHARED = {18: "insert-63", 20: "insert-14", 27: "insert-31"}
ARROW = "the arrow insert, which the bulb lights from below beside the lamp"
EMITTERS = (18, 19, 20, 21, 22, 23, 24, 26, 27, 28)

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Popeye Saves the Earth (Bally 1994)", driver="pop_lx5", definition=Path("machines/partial/bally/popeye-saves-the-earth-1994.json"),
	geometry=Path("tools/seeds/bally/popeye-saves-the-earth-1994-geometry.json"), geometry_sha256="167fe86a94fedfb0e0187774be269cd2f1b073539da47e8efe8c3569452f4fd9",
	register=Path("tools/seeds/bally/popeye-saves-the-earth-1994-photo-register.json"), register_sha256="8b29649fb615f4ebb154d71c105f5a03ee29bcf8c31c3f941d5318fe58c39b13",
	table=placements.Table(source=TABLE, folder=Path("bally/popeye-saves-the-earth-1994/build-01-jpj-mfuegemann-team-pp-1.1"), filename="Popeye saves the Earth (Bally 1994) 1.1 JPJ - Mfuegemann - Team PP.vpx",
		sha256="47f6cb9c7f6bdcf9d9238addbadcb3a093f3fd23b8368dc0c79150ce86191605", size=54874112, manifest_sha256="1129bfe75e98571626874e4f814c6fb029fb86a2f18929873e7ae48dba658f77",
		file_count=1416, byte_count=71557697, script_sha256="f63f884b99cdd915dcce9dec00c62c5c0f6e5b0df610489358509bef097d8013"),
	frame_picture="redrawn from a real board, which the table draws edge to edge",
	page_sources={"popeye-saves-the-earth-1994/build-01-jpj-mfuegemann-team-pp-1.1/extracted-vpxtool/": TABLE, "popeye-saves-the-earth-1994/blank-playfield/": BLANK, "popeye-saves-the-earth-1994/drawings/": MANUAL},
	picture_folders=tuple(("PINMAME_REVIEW_ARTIFACTS_ROOT", REVIEW / folder, digest) for folder, digest in (("photographs", PHOTO_MANIFEST), ("rotisserie", ROTISSERIE_MANIFEST), ("ipdb", IPDB_MANIFEST),
		("drawings", DRAWINGS_MANIFEST), ("blank-playfield", BLANK_MANIFEST))),
	plan=_plan(), projections=PROJECTIONS, roles={("solenoid", n): "emitter" for n in EMITTERS}, role_ids=True, id_separator=".")
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256}


def carried(root: Path) -> dict[str, dict[str, register.Point]]:
	"""Every read of the factory drawings, carried onto the frame by the same controls that the register uses."""
	_, seed = placements.read_seeds(GAME, root)
	out = {}
	for name, page in seed["pages"].items():
		if not name.endswith(("-drawing", "-drawing-upper")):
			continue
		(frame_name,) = {c["page"] for c in page["controls"]}
		frame, size = seed["pages"][frame_name], lambda p, pixel: (pixel[0] / p["image"]["width"], pixel[1] / p["image"]["height"])
		matrix = register.homography([(size(page, c["pixel"]), size(frame, frame["reads"][c["read"]]["pixel"])) for c in page["controls"]])
		out[name] = {key: register.project(matrix, size(page, read["pixel"])) for key, read in page["reads"].items()}
	return out


def own_rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	"""Every placement that the shared register plan cannot express."""
	known, (geometry, seed), reads = placements.positions(GAME, root)["positions"], placements.read_seeds(GAME, root), carried(root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	devices, rows, count = placements.devices_by_key(definition), [], {}

	def add(key: placements.Key, device: str, role: str, point: register.Point, status: str, basis: str, sources: list[str], projection: str, **extra: Any) -> None:
		number = count[key] = count.get(key, 0) + 1
		if not (0 <= point[0] <= 1 and 0 <= point[1] <= 1):
			extra["raw"] = {"x": round(point[0], 3), "y": round(point[1], 3)}
			projection += f"; the drawing's place ({point[0]:.3f}, {point[1]:.3f}) is moved to the edge"
			point = (min(max(point[0], 0.0), 1.0), min(max(point[1], 0.0), 1.0))
		rows.append({"group": key[0], "address": key[1], "device_id": device, "placement_id": f"{device}.{role}.{number}", "role": role, "x": point[0], "y": point[1],
			"status": status, "basis": basis, "projection": projection, "source_refs": sources, **extra})

	def role(key: placements.Key) -> str:
		return "emitter" if key[0] == "solenoid" and key[1] in EMITTERS else placements.ROLES[key[0]]

	def near(point: register.Point) -> register.Point:
		return round(point[0], 3), round(point[1], 3)

	for key, (name, page, mark) in sorted(CONFIRMED.items()):
		offset = math.dist(objects[name], reads[page][mark])
		if offset > seed["limit"]:
			raise RuntimeError(f"{name}: {offset:.4f} from the drawing's {mark}")
		add(key, devices[key]["id"], role(key), objects[name], "validated", f"table object {name}, confirmed by {page}", [TABLE, MANUAL], PROJECTIONS[key], drawing_offset=round(offset, 4))
	for address, name in SHARED.items():
		if known[name]["status"] != "validated":
			raise RuntimeError(f"{name}: not validated")
		key = ("solenoid", address)
		add(key, devices[key]["id"], "emitter", (known[name]["x"], known[name]["y"]), "validated", f"register, position {name}", known[name]["sources"], ARROW)
	for key, singles in sorted(OBSERVED.items()):
		for name, page, mark, meaning in singles:
			if name and page:
				offset = math.dist(objects[name], reads[page][mark])
				if offset <= seed["limit"]:
					raise RuntimeError(f"{name}: the drawing confirms it")
				add(key, devices[key]["id"], role(key), objects[name], "observed", f"table object {name}", [TABLE, MANUAL], meaning, drawing_offset=round(offset, 4),
					reason=f"the table and the factory drawing place it {offset:.3f} apart")
			elif name:
				add(key, devices[key]["id"], role(key), objects[name], "observed", f"table object {name}", [TABLE], meaning, reason="only the table gives a place")
			else:
				point = reads[page][mark]
				add(key, devices[key]["id"], role(key), near(point), "observed", f"{page}, {mark}", [MANUAL], meaning, reason="only the factory drawing gives a place")
	strings = {d["binding"]["device"]: d["id"] for d in definition["outputs"] if d["binding"]["group"] == GI_GROUP}
	for address, names in ILLUMINATION.items():
		for name in names:
			position = known[name]
			if position["status"] != "validated" or (position["x"] < 0.5) != (address == 0):
				raise RuntimeError(f"{name}: not validated or on the other side")
			middle = abs(position["x"] - 0.5) < MIDDLE
			add(("gi", address), strings[address], "emitter", (position["x"], position["y"]), "observed" if middle else "validated", f"register, position {name}", [*position["sources"], PHOTOS],
				"each socket stands in its own round hole, numbered from the rear", **({"reason": "the hole is certain, but it lies near the middle and no wire was followed to the left or the right string"} if middle else {}))
	return rows


UPPER_REASON = ("The string's sockets stand below white covers and plastics of the upper playfield. The factory drawings leave them out, the retained table has only lights for their glow, "
	"and the photographs show the sockets either hidden or hanging loose from a stripped board")
RESOLUTION = ("Resolution path: a photograph of the upper playfield with the covers A-17648 and A-17649 taken off and the sockets still in place, or of the covers from below. The owner of a machine can take it")


def unplaced(definition: dict[str, Any]) -> dict[str, Any]:
	return next(d for d in definition["outputs"] if d["binding"] == {"group": GI_GROUP, "device": UPPER_STRING})


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, notes = {device["id"]: device for device in definition["inputs"] + definition["outputs"]}, {}
	for row in own_rows(definition, root):
		device = devices[row["device_id"]]
		if "spatial" not in device:
			device["spatial"] = {"status": "validated", "placements": []}
		said = notes.setdefault(row["device_id"], [])
		text = row["projection"] + (f" (observed: {row['reason']})" if "reason" in row and row["group"] != "gi" else "")
		if text not in said:
			said.append(text)
		if row["status"] != "validated":
			device["spatial"]["status"] = row["status"]
		device["spatial"]["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
	for identifier, said in notes.items():
		devices[identifier]["physical"]["notes"] += f" Position: {'; '.join(said)}."
	# The shared module wants a disposition for every device. The one string without a place gets none.
	open_string = unplaced(definition)
	open_string["spatial"] = {"status": "not_applicable"}
	placements.apply(GAME, definition, root)
	del open_string["spatial"]
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	open_string = unplaced(definition)
	open_string["spatial"] = {"status": "unknown"}
	data = placements.report(GAME, definition, root)
	del open_string["spatial"]
	rows = own_rows(definition, root)
	data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
	data["further_placements"] = [row for row in rows if row["group"] != "gi"]
	data["illumination"] = [row for row in rows if row["group"] == "gi"]
	data["unresolved"] = [{"device_id": open_string["id"], "reason": f"{UPPER_REASON}. {RESOLUTION}."}] + [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in rows if row["status"] != "validated"]
	return data


def report_markdown(data: dict[str, Any]) -> str:
	rows, lights = data["further_placements"], data["illumination"]
	confirmed, observed = [r for r in rows if r["status"] == "validated"], [r for r in rows if r["status"] != "validated"]
	base = placements.report_markdown(GAME, {**data, "unresolved": []}).rstrip("\n").replace(", and every one is `validated`.", ". They come from the photo register, and every one is `validated`.", 1)
	strings = {device: [row for row in lights if row["device_id"] == device] for device in dict.fromkeys(row["device_id"] for row in lights)}
	lines = [base, "", "## Table objects that a drawing confirms", "",
		f"{len(confirmed)} more placements are `validated`. The table's object and the factory drawing, carried onto the playfield by the register's controls, agree within {data['register']['limit']}. "
		"The second bulbs of the flashers 18, 20 and 27 stand below inserts that the register confirms.", "",
		*(f"- `{r['placement_id']}` ({round(r['x'], 3)}, {round(r['y'], 3)}), {r['basis']}{', offset ' + str(r['drawing_offset']) if 'drawing_offset' in r else ''}: {r['projection']}." for r in confirmed), "",
		"## Observed only", "", f"{len(observed)} placements rest on one source, or on two that disagree.", "",
		*(f"- `{r['placement_id']}` ({round(r['x'], 3)}, {round(r['y'], 3)}), {r['basis']}: {r['projection']}. Reason: {r['reason']}." for r in observed), "",
		"## General illumination", "",
		"Every hole is the register's, seen on the table's picture and on the unused playfield, and photographs of undersides show a socket at each. The manual names the two strings left and right, and the sockets are divided at the middle of the playfield. "
		f"Those nearer than {MIDDLE} to the middle line are `observed`, because no wire was followed there.", "",
		*(f"- `{device}`: " + ", ".join(f"({r['x']}, {r['y']})" + (" observed" if r["status"] != "validated" else "") for r in rows_) + "." for device, rows_ in strings.items()), "",
		"The parts list counts 29 sockets of this kind and two more on a cable for the main playfield. The undersides show 26. The other five are not placed.", "",
		"## Not placed", "", f"`{data['unresolved'][0]['device_id']}`: {data['unresolved'][0]['reason']}", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)

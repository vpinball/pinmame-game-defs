"""Settled playfield positions of the Capcom Pinball Magic (1995) record.

Five pinned seeds under ``tools/seeds/capcom`` carry the evidence:

- ``pinball-magic-1995-objects.json``: the table objects, with their raw positions in the retained extraction.
- ``pinball-magic-1995-callouts.json``: the numbered discs of the manual's two location drawings.
- ``pinball-magic-1995-photo-register.json``: windows and holes read on the table's playfield picture, on photographs of two
  bare boards and on photographs of two wired undersides.
- ``pinball-magic-1995-cameras.json``: parts above the board, from six photographs of four machines.
- ``pinball-magic-1995-undersides.json``: parts below the board, from six photographs of two machines' undersides. Seen from
  below, left and right change places, so this seed works in the mirrored frame, x counted from the right-hand edge.

``PLACES`` names where every placement comes from. ``resolve`` computes the positions, compares each with its evidence and
returns the status it earns; nothing is validated by assertion except the projections in ``PROJECTED``, which are disclosed.
"""

from __future__ import annotations

import hashlib
import math
from functools import lru_cache
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability as stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "capcom.pinball-magic.1995"
GAME = "pmv112"
WIDTH, HEIGHT = 952.0, 2096.0
SEEDS = {name: Path(f"tools/seeds/capcom/pinball-magic-1995-{stem}.json") for name, stem in (
	("objects", "objects"), ("callouts", "callouts"), ("register", "photo-register"), ("cameras", "cameras"), ("undersides", "undersides"))}
EXTRACTION = Path("capcom/pinball-magic-1995/extracted-vpxtool")

TABLE = "vpx-table.pinball-magic-208"
SCRIPT = "vpx-script.pinball-magic-208"
MANUAL = "manual.capcom.pinball-magic.1995"
PHOTOS = "photos.pinball-magic.pinside"
LAMP_VIDEO = "video.pinball-magic.lamp-test"
SOLENOID_VIDEO = "video.pinball-magic.solenoid-test"


def table(*names: str) -> dict[str, Any]:
	return {"objects": list(names)}


def hole(name: str) -> dict[str, Any]:
	return {"register": name}


def below(name: str) -> dict[str, Any]:
	return {"undersides": name}


# Where each placement comes from: table ``objects`` (their mean, where several are named), a ``register`` position, a part
# measured on the ``undersides``, or a part measured on a location ``drawing``.
WAND = table("Primitive.HandP")
SWITCH_PLACES: dict[int, list[dict[str, Any]]] = {
	17: [table("Trigger.sw17")], 18: [table("Trigger.sw18")],
	19: [hole("left_sling_1"), hole("left_sling_3")],
	20: [table("Flipper.LeftFlipper")], 21: [table("Flipper.RightFlipper")],
	22: [hole("right_sling_1"), hole("right_sling_3")],
	23: [table("Trigger.sw23")], 24: [table("Trigger.sw24")], 25: [table("Trigger.sw25")], 26: [table("Trigger.sw26")], 27: [table("Trigger.sw27")],
	28: [below("opto_1")], 29: [below("opto_2")], 30: [below("opto_3")],
	31: [table("HitTarget.sw31")], 33: [table("Trigger.sw33")], 34: [table("HitTarget.sw34")], 35: [hole("hat_hole")],
	36: [table("Trigger.sw36")], 37: [table("Trigger.sw37")], 38: [table("Trigger.sw38")], 40: [table("Trigger.sw40")],
	**{address: [table(f"HitTarget.sw{address}")] for address in range(41, 46)},
	46: [table("Wall.RightSlingShot1")], 49: [table("Gate.sw49")], 51: [table("Trigger.sw51a")], 52: [table("Trigger.sw52")],
	57: [table("Kicker.Elevator")], 58: [table("Kicker.Elevator")], 59: [table("Kicker.Elevator")],
	60: [table("Kicker.stagein")], 61: [table("Primitive.DoorL")], 62: [table("Primitive.DoorR")],
	65: [table("HitTarget.sw65")], 66: [table("Spinner.Spinner")], 67: [WAND], 68: [WAND], 69: [table("Bumper.Bumper1b")],
	**{address: [table(f"HitTarget.sw{address}")] for address in range(70, 73)},
	73: [table("Kicker.Drain")], 74: [table("Kicker.Slot3")], 75: [table("Kicker.Slot2")], 76: [table("Kicker.Slot1")],
}
SOLENOID_PLACES: dict[int, list[dict[str, Any]]] = {
	1: [table("Wall.TrunkDoor")], 2: [below("opto_1")], 3: [table("Wall.LeftSlingShot")], 4: [table("Wall.RightSlingShot")],
	5: [table("Plunger.Kickback")], 6: [table("Kicker.Slot1")], 7: [table("Kicker.Drain")],
	9: [table("Flipper.LeftFlipper")], 10: [table("Flipper.RightFlipper")], 11: [table("Primitive.DoorL", "Primitive.DoorR")],
	12: [table("Kicker.stagein")], 13: [table("Wall.StageDiverter3")], 14: [table("Wall.WandDiv")], 15: [table("Bumper.Bumper1b")],
	16: [table("Wall.RightSlingShot1")], 17: [WAND], 18: [table("Kicker.Elevator")],
	19: [table(*(f"HitTarget.sw{address}" for address in range(41, 46)))], 20: [WAND],
	24: [{"drawing": "red_dome"}], 26: [hole("left_edge_big_2")], 27: [hole("matra_face")], 28: [table("Primitive.l178p")],
	29: [hole("rear_mid_big_2"), hole("rear_mid_big_1")], 30: [table("Primitive.L114P")], 31: [table("Primitive.F181")], 32: [hole("right_edge_big")],
}
LAMP_PLACES: dict[int, list[dict[str, Any]]] = {
	**{address: [hole(name)] for address, name in {
		5: "left_when_lit", 6: "save_hand", 7: "genie_neck", 8: "extra_ball", 9: "jinx", 12: "right_when_lit", 14: "power_change",
		15: "triple_power_play", 16: "silence_triangle", 33: "hansen_lock", 34: "hansen_box", 35: "hansen_balloon", 36: "hansen_face",
		39: "nost_world", 40: "nost_face", 41: "shaman_sword", 42: "shaman_snake", 43: "shaman_spell", 44: "shaman_face", 45: "encore",
		47: "nost_spoon", 48: "nost_morph", 49: "jadugar_genie_lamp", 50: "jadugar_bottle", 51: "jadugar_carpet", 52: "jadugar_face",
		53: "mystique_balloon", 54: "mystique_face", 57: "kenzo_rings", 58: "kenzo_elephant", 59: "kenzo_magic8", 60: "kenzo_face",
		61: "mystique_barrel", 62: "mystique_sleeve", 63: "reappearing_ball", 76: "letter_m", 77: "letter_a", 78: "letter_g", 79: "letter_i",
		80: "letter_c", 81: "mayhem_burst", 82: "vanishing_spot", 85: "build_jackpot", 86: "loop_2", 89: "carpet_ride", 90: "jackpot",
		91: "silence_mouth", 94: "trunk_lid_rear", 95: "trunk_lid_middle", 96: "trunk_lid_front", 100: "sword_trick", 103: "super_spinner",
		104: "loop_1", 109: "showtime", 112: "spoon_man", 121: "presto_changeo",
		# General illumination with one bulb on the address.
		28: "rear_mid_small", 29: "rear_lane_hole", 105: "side_hole_rear", 106: "side_hole_front", 107: "right_wood_hole",
	}.items()},
	# General illumination with two bulbs on one address.
	**{address: [hole(first), hole(second)] for address, (first, second) in {
		10: ("front_left_1", "front_left_2"), 11: ("left_sling_2", "left_sling_4"), 19: ("left_edge_mid", "notch_bay_2"),
		20: ("notch_bay_1", "left_field"), 37: ("rear_right_corner_hole", "black_hole_2"), 38: ("stage_hole_right", "right_edge_1"),
		46: ("triangle_hole_right", "right_edge_2"), 55: ("hat_side_hole", "right_edge_3"), 56: ("front_right_2", "front_right_1"),
		64: ("right_sling_2", "right_sling_4"),
	}.items()},
	13: [hole("matra_socket_left"), hole("matra_socket_right")],
	**{address: [below(f"captive_{index}")] for index, address in enumerate((17, 18, 21, 22, 23, 24), start=1)},
	**{address: [hole("ball_window")] for address in (25, 26, 27, 30, 31, 32)},
	87: [table("Primitive.l87p")], 88: [table("Primitive.l88p")],
	97: [table("Primitive.l97p")], 98: [table("Primitive.l98p")], 99: [table("Primitive.l99p")],
	113: [table("Primitive.l113p")], 114: [table("Primitive.l117p")], 115: [table("Primitive.L114P")], 116: [table("Primitive.l116p")], 117: [table("Primitive.l115p")],
	118: [WAND],
}
# The table's own objects for parts that are measured on photographs, compared within the cameras' limit.
TABLE_TWINS = {f"captive_{index}": f"Primitive.{name}" for index, name in enumerate(("l17", "L18", "L21", "L22", "L23", "L24"), start=1)}
GI_LAMPS = frozenset({10, 11, 19, 20, 28, 29, 37, 38, 46, 55, 56, 64, 105, 106, 107})

# Placements that are disclosed projections, and why nothing better exists.
TROUGH_REASON = (
	"Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. "
	"The placement is the retained table's {object}, {role}; a documented projection."
)
LIFT_REASON = (
	"The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; "
	"a documented projection onto that mechanism. {where}"
)
RING_REASON = "The lamp sits in the ring on the hand and turns with it. The placement is the hand's pivot, the one point of it that does not move; a documented projection."
COLOUR_REASON = (
	"The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the "
	"ball, the same for all six; a documented projection."
)
PROJECTED: dict[tuple[str, int], str] = {
	("switch", 58): LIFT_REASON.format(where="The drawing prints 58 to the left of the elevator, where the motor and its two limit switches are, and draws no part there."),
	("switch", 59): LIFT_REASON.format(where="The drawing prints 59 to the left of the elevator, where the motor and its two limit switches are, and draws no part there."),
	("solenoid", 18): LIFT_REASON.format(where="The solenoid drawing prints 18 further left, where the motor is, and draws no part there."),
	("solenoid", 17): (
		"The motor sits below the playfield and turns the hand. The placement is the hand's pivot, which the switch drawing's discs 67 and 68 and the solenoid drawing's disc 20 confirm; "
		"a documented projection onto that mechanism. The solenoid drawing prints 17 to the right of the hand, where no part is drawn."
	),
	("switch", 73): TROUGH_REASON.format(object="kicker Drain", role="where its trough object takes the drained ball and sets 73"),
	**{("switch", address): TROUGH_REASON.format(object=f"kicker {slot}", role=f"the place in the trough where it sets {address}") for address, slot in ((74, "Slot3"), (75, "Slot2"), (76, "Slot1"))},
	("solenoid", 6): TROUGH_REASON.format(object="kicker Slot1", role="from which this coil serves the ball"),
	("solenoid", 7): TROUGH_REASON.format(object="kicker Drain", role="the outhole this coil empties"),
	("solenoid", 11): (
		"One coil opens both doors of the stage. The placement is the middle between the two doors, the retained table's primitives DoorL and DoorR, which the "
		"switch drawing's discs 61 and 62 confirm; a documented projection onto that mechanism. The solenoid drawing prints 11 to the left of the stage, where no part is drawn."
	),
	("solenoid", 12): (
		"The kicker that throws the ball out through the doors. The placement is the ball's place on the stage, the retained table's kicker stagein, which the "
		"switch drawing's disc 60 confirms; a documented projection onto that mechanism. The solenoid drawing prints 12 behind it at the rear edge, where no part is drawn."
	),
	**{("lamp", address): COLOUR_REASON for address in (25, 26, 27, 30, 31, 32)},
	("lamp", 118): RING_REASON,
	("solenoid", 20): (
		"The two coils stand side by side in the hand, where the solenoid drawing prints 20 twice, and turn with it. One placement at the hand's pivot, the one point of it that does not move, "
		"stands for both; a documented projection."
	),
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


@lru_cache(maxsize=None)
def _seeds() -> dict[str, dict[str, Any]]:
	seeds = {name: load_json(ROOT / path) for name, path in SEEDS.items()}
	if any(seed["machine_id"] != MACHINE_ID for seed in seeds.values()):
		raise RuntimeError("a Pinball Magic spatial seed belongs to another machine")
	return seeds


def object_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""Every named table object in the normalized frame."""
	return {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seeds["objects"]["objects"].items()}


def _mean(points: list[tuple[float, float]]) -> tuple[float, float]:
	return sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)


def placement_ids(ids: dict[tuple[str, int], str], places: dict[str, dict[int, list[dict[str, Any]]]]) -> dict[str, tuple[tuple[str, int], int, dict[str, Any]]]:
	"""Placement ID -> (device key, index, place) for device identifiers ``ids`` keyed by kind and address."""
	roles = {"switch": "sensor", "lamp": "emitter"}
	result = {}
	for kind, table_places in places.items():
		for address, entries in table_places.items():
			role = roles.get(kind) or ("emitter" if 21 <= address <= 32 else "effect")
			for index, place in enumerate(entries, start=1):
				suffix = f".{index}" if len(entries) > 1 else ""
				result[f"{ids[(kind, address)]}.{role}{suffix}"] = ((kind, address), index, place)
	return result


PLACES = {"switch": SWITCH_PLACES, "solenoid": SOLENOID_PLACES, "lamp": LAMP_PLACES}


def playfield_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""Every point read on the table's playfield picture, which is the normalized frame itself, as ``Playfield.<name>``."""
	page = seeds["register"]["pages"]["playfield"]
	return {f"Playfield.{name}": register._on_scan(page, name) for name in page["reads"]}


def camera_objects(seeds: dict[str, dict[str, Any]]) -> tuple[dict[str, tuple[float, float]], dict[str, tuple[float, float]]]:
	"""The points the two camera seeds refer to: as they are, and mirrored for the undersides."""
	objects = {**object_points(seeds), **playfield_points(seeds)}
	sockets = register.evaluate(seeds["register"], objects)["positions"]
	objects |= {f"Drawing.{name}": drawing.measured(seeds["callouts"], name) for name in seeds["callouts"]["measurements"]}
	objects |= {f"Measured.{name}": (sockets[name]["x"], sockets[name]["y"]) for name in ("matra_socket_left", "matra_socket_right")}
	return objects, {name: (1 - x, y) for name, (x, y) in objects.items()}


def located_parts(seeds: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""What the two camera seeds give: every part's place, and how far it moves between the readers and the lenses."""
	upright, mirrored = camera_objects(seeds)
	result = {}
	for name, objects in (("cameras", upright), ("undersides", mirrored)):
		found = cameras.evaluate(seeds[name], objects)
		spread = stability.spreads(seeds[name], objects)["parts"]
		parts = {}
		for part, item in found["parts"].items():
			x = item["x"] if name == "cameras" else round(1 - item["x"], 3)
			parts[part] = {"x": x, "y": item["y"], "photos": item["photos"], "mixed": spread[part]["mixed"], "worst": spread[part]["worst"], **({"object": seeds[name]["parts"][part]["object"], "offset": item["offset"]} if "offset" in item else {})}
			if part in TABLE_TWINS:
				(tx, ty), twin = object_points(seeds)[TABLE_TWINS[part]], parts[part]
				twin.update(object=TABLE_TWINS[part], offset=round(math.hypot(twin["x"] - tx, twin["y"] - ty), 4))
		result[name] = {"photos": found["photos"], "parts": parts}
	return result


def drawn_alone(seed: dict[str, Any], name: str, place: tuple[float, float]) -> dict[str, Any]:
	"""The terms under which one factory drawing may place a part it draws: a good control fit whose controls reach round it."""
	page = seed["pages"][seed["measurements"][name]["page"]]
	controls = [(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]]
	error = max(drawing.leave_one_out(controls))
	return {"control_error": round(error, 4), "agrees": error <= seed["limit"] and register.inside(place, register.hull([xy for _, xy in controls]))}


def resolve(ids: dict[tuple[str, int], str]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every placement with its position, status, sources and reasons, and the results of the checks."""
	seeds = _seeds()
	objects = object_points(seeds)
	measured = register.evaluate(seeds["register"], objects)
	located = located_parts(seeds)
	limit = seeds["cameras"]["limit"]
	rows: dict[str, dict[str, Any]] = {}
	for name, (device, index, place) in placement_ids(ids, PLACES).items():
		row: dict[str, Any] = {"device": device, "index": index, "place": place}
		if "register" in place:
			item = measured["positions"][place["register"]]
			row.update(x=item["x"], y=item["y"], measurement=item, refs=[TABLE] * (item["page"] == "playfield") + [PHOTOS])
		elif "undersides" in place:
			item = located["undersides"]["parts"][place["undersides"]]
			row.update(x=item["x"], y=item["y"], cameras={**item, "agrees": max(item["mixed"], item.get("offset", 0.0)) <= limit}, refs=[PHOTOS] + [TABLE] * ("object" in item))
		elif "drawing" in place:
			x, y = drawing.measured(seeds["callouts"], place["drawing"])
			row.update(x=x, y=y, refs=[MANUAL], drawn=drawn_alone(seeds["callouts"], place["drawing"], (x, y)))
		else:
			x, y = _mean([objects[item] for item in place["objects"]])
			if not (0 <= x <= 1 and 0 <= y <= 1):
				raise ValueError(f"{name}: its table object lies off the playfield")
			row.update(x=round(x, 6), y=round(y, 6), refs=[TABLE])
		rows[name] = row
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")}
	for part, item in seeds["cameras"]["parts"].items():
		seen = located["cameras"]["parts"][part]
		for name in item["placements"]:
			if item["object"] != rows[name]["place"].get("objects", ["Drawing." + rows[name]["place"].get("drawing", "")])[0]:
				raise ValueError(f"{name}: the photographs checked another object than the one it is placed at")
			rows[name]["cameras"] = {**seen, "agrees": seen["offset"] <= limit and seen["mixed"] <= limit}
	known = camera_objects(seeds)[0]
	for key in ("cameras", "undersides"):
		named = {part: item["object"] for part, item in located[key]["parts"].items() if "object" in item}
		cameras.refuse_swaps([(part, (located[key]["parts"][part]["x"], located[key]["parts"][part]["y"])) for part in named], {part: known[name] for part, name in named.items()})
	for name, row in rows.items():
		kind, address = row["device"]
		reason = PROJECTED.get(row["device"])
		callout = row.get("callout", {}).get("agrees", False)
		if reason:
			row["projection"] = reason
		if callout or (reason and kind != "lamp"):
			row["refs"].append(MANUAL)
		if row.get("cameras", {}).get("agrees"):
			row["refs"].append(PHOTOS)
		if kind == "lamp":
			row["refs"].append(LAMP_VIDEO)
		elif kind == "solenoid" and address >= 21:
			row["refs"].append(SOLENOID_VIDEO)
		row["refs"] = list(dict.fromkeys(row["refs"]))
		settled = reason or callout or row.get("cameras", {}).get("agrees") or row.get("measurement", {}).get("enclosed") or "extrapolation" in row.get("measurement", {})
		settled = settled or (row.get("drawn", {}).get("agrees") and row["cameras"]["offset"] <= limit)
		row["status"] = "validated" if settled else "observed"
	return rows, {"register": measured, "callouts": decided, **located}


HOLES = {
	"left_sling_1": "the slingshot's rear switch hole", "left_sling_3": "the slingshot's front switch hole",
	"right_sling_1": "the slingshot's rear switch hole", "right_sling_3": "the slingshot's front switch hole",
	"hat_hole": "the opening under the top hat", "ball_window": "the opening under the colour ball",
	"matra_face": "the round window with Matra Magna's face", "matra_socket_left": "the left socket behind the round window", "matra_socket_right": "the right socket behind the round window",
}


def describe(names: list[str]) -> str:
	kind = {"Kicker": "kicker", "Trigger": "trigger", "HitTarget": "hit target", "Wall": "the outline centre of wall", "Flipper": "the pivot of flipper", "Bumper": "bumper", "Spinner": "spinner", "Primitive": "primitive", "Gate": "gate", "Plunger": "plunger"}
	if len(names) > 1:
		return f"the centre of {' and '.join(', '.join(name.split('.')[1] for name in names).rsplit(', ', 1))} of the retained table"
	prefix, name = names[0].split(".")
	return f"{kind[prefix]} {name} of the retained table"


def sentence(row: dict[str, Any]) -> str:
	"""How one placement was settled, for its device note."""
	place = row["place"]
	camera = row.get("cameras")
	parts = []
	if "register" in place:
		name, item = place["register"], row["measurement"]
		what = HOLES.get(name) or ("its bulb's hole" if row["device"][0] == "solenoid" or row["device"][1] in GI_LAMPS else "its window")
		seen = " and ".join(str(check["offset"]) for check in item["checks"])
		where = {"playfield": "the retained table's playfield picture", "board-1": "a photograph of a bare board", "underside-1": "a photograph of a wired underside"}[item["page"]]
		on = {"playfield": "two bare boards", "board-1": "another bare board", "underside-1": "another machine's underside"}[item["page"]]
		parts.append(f"{what}, measured on {where} and seen {seen} away on {on}" + ("; it lies at the board's edge beyond the photographs' controls, and both photographs predict controls held out farther than that" if "extrapolation" in item else ""))
	elif "undersides" in place:
		parts.append(("its socket under the captive ball lane" if "object" in camera else "the middle between the two halves of the opto pair at the trough under the bottle" if row["device"][0] == "switch" else "the place of the trough's lowest opto pair, where the ball waits for this kicker")
			+ f", measured on {camera['photos']} photographs of undersides; it moves {camera['mixed']} between two readers and the possible lenses"
			+ (f" and lies {camera['offset']} from the table's {camera['object'].split('.')[1]}" if "object" in camera else ""))
	elif "drawing" in place:
		parts.append(f"the centre of the red dome as the solenoid drawing draws it. This rests on that one drawing. {camera['photos']} photographs of assembled machines put the dome {camera['offset']} away, but vary by "
			f"{camera['mixed']} between two readers and the possible lenses, so they only support it. The table's own red dome stands elsewhere")
	else:
		parts.append(describe(place["objects"]))
		if row["device"] in (("solenoid", 13), ("solenoid", 14)):
			parts.append("the blade with the coil on")
	if "projection" in row:
		parts.append(row["projection"][0].lower() + row["projection"][1:].rstrip("."))
	if "callout" in row and row["callout"]["agrees"]:
		offset = max(row["callout"]["control_offset"], row["callout"]["callout_offset"])
		parts.append(f"disc {row['callout']['label']} of the location drawing lies within {offset}")
	if camera and "objects" in place:
		parts.append(f"{camera['photos']} photographs of assembled machines put it {camera['offset']} away")
	return "; ".join(parts)


def verify_external(vpx_sources: Path | None, review_artifacts: Path | None, manuals: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = _seeds()
	drawing.verify_retained(seeds["callouts"], ROOT, manuals, review_artifacts)
	if review_artifacts is not None:
		retained = seeds["register"]["retained_artifacts"]
		if check_manifest(review_artifacts / retained["directory"], GAME) != retained["manifest_sha256"]:
			raise RuntimeError("retained picture reads changed")
	if manuals is not None:
		pages = [*seeds["register"]["pages"].values(), *seeds["cameras"]["photos"].values(), *seeds["undersides"]["photos"].values()]
		for page in pages:
			image = page["image"]
			if image.get("root", "manuals") == "manuals" and sha(manuals / "by-machine" / image["path"]) != image["sha256"]:
				raise RuntimeError(f"retained picture changed: {image['path']}")
	if vpx_sources is None:
		return
	for page in seeds["register"]["pages"].values():
		if page["image"].get("root") == "vpx_sources" and sha(vpx_sources / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	for name, item in seeds["objects"]["objects"].items():
		if object_position(vpx_sources / EXTRACTION / item["file"]) != {key: item[key] for key in ("x", "y", "outline") if key in item}:
			raise RuntimeError(f"table object changed: {name}")


def object_position(path: Path) -> dict[str, Any]:
	"""The position of one extracted table object: its centre, or the area centroid of a wall's outline."""
	body = next(iter(load_json(path).values()))
	centre = body.get("center") or body.get("position")
	if centre:
		return {"x": centre["x"], "y": centre["y"]}
	outline = [[point["x"], point["y"]] for point in body["drag_points"]]
	area = cx = cy = 0.0
	for (x0, y0), (x1, y1) in zip(outline, outline[1:] + outline[:1]):
		cross = x0 * y1 - x1 * y0
		area, cx, cy = area + cross, cx + (x0 + x1) * cross, cy + (y0 + y1) * cross
	return {"x": round(cx / (3 * area), 4), "y": round(cy / (3 * area), 4), "outline": outline}

"""Settled playfield positions of the Capcom Airborne (1996) record.

Four pinned seeds under ``tools/seeds/capcom`` carry the evidence:

- ``airborne-1996-objects.json``: the table objects, with their raw positions in the retained extraction.
- ``airborne-1996-callouts.json``: the numbered discs of the manual's three location drawings, and the exploded drawing of
  the back panel, read along the panel.
- ``airborne-1996-photo-register.json``: openings read on the table's playfield picture, on a photograph of a bare board and
  on a photograph of a wired underside.
- ``airborne-1996-cameras.json``: parts above the board and on the back panel, from three photographs of one machine.

``PLACES`` names where every placement comes from. ``resolve`` computes the positions, compares each with its evidence and
returns the status it earns; nothing is validated by assertion except the projections in ``PROJECTED``, which are disclosed.
"""

from __future__ import annotations

import hashlib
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
MACHINE_ID = "capcom.airborne.1996"
GAME = "abv106"
WIDTH, HEIGHT = 952.0, 2162.0
SEEDS = {name: Path(f"tools/seeds/capcom/airborne-1996-{stem}.json") for name, stem in (
	("objects", "objects"), ("callouts", "callouts"), ("register", "photo-register"), ("cameras", "cameras"))}
EXTRACTION = Path("capcom/airborne-1996/extracted-vpxtool")

TABLE = "vpx-table.airborne-rc4"
SCRIPT = "vpx-script.airborne-rc4"
MANUAL = "manual.capcom.airborne.1996.operators"
BOARD = "photo.airborne.bare-board-ipdb-20"
MACHINE_PHOTOS = "photos.airborne.pinside-8301139"

# Two sources put one part at the same place when they lie this close together along the back panel (docs/SPATIAL.md).
PANEL_AGREEMENT = 0.02


def light(*names: str) -> dict[str, Any]:
	return {"objects": [f"Light.{name}" for name in names]}


def table(*names: str, **extra: Any) -> dict[str, Any]:
	return {"objects": list(names), **extra}


# Where each placement comes from: table ``objects`` (their mean, where several are named), a ``register`` position, an
# ``underside`` measurement, or the place of another device (``same_as``).
SWITCH_PLACES: dict[int, list[dict[str, Any]]] = {
	25: [table("Flipper.LeftFlipper")], 26: [table("Flipper.RightFlipper")], 27: [table("Trigger.sw27")],
	28: [table("Kicker.Drain")], 29: [table("Kicker.BallRelease")], 30: [table("Kicker.BallRelease")], 31: [table("Kicker.BallRelease")],
	33: [{"register": "sling_left_upper"}, {"register": "sling_left_lower"}],
	34: [{"register": "sling_right_upper"}, {"register": "sling_right_lower"}],
	35: [table("Trigger.LeftInlane")], 36: [table("Trigger.LeftOutlane")], 37: [table("Trigger.RightInlane")], 38: [table("Trigger.RightOutlane")],
	39: [table("Kicker.Kicker5")], 41: [table("HitTarget.Sw41")], 42: [table("HitTarget.Sw42")], 43: [table("HitTarget.sw43")],
	44: [table("Trigger.Trigger7")], 45: [table("Trigger.Trigger8")], 46: [table("Kicker.Kicker4")], 47: [table("Kicker.Kicker3")],
	49: [table("HitTarget.sw49")], 50: [table("HitTarget.sw50")], 51: [table("Wall.DropR")], 52: [table("Wall.DropI")], 53: [table("Wall.DropA")],
	54: [table("Spinner.Spinner1")], 55: [table("Trigger.RampRight")], 56: [table("Kicker.Kicker2")], 57: [table("Kicker.Kicker1")],
	58: [table("Wall.DropW")], 59: [table("Wall.DropO")], 60: [table("Wall.DropH")], 61: [table("Wall.DropS")], 62: [table("HitTarget.sw62")],
	63: [table("Trigger.Trigger10")], 64: [table("Trigger.Trigger11")], 65: [table("HitTarget.sw65")], 66: [table("HitTarget.sw66")],
	67: [{"register": "left_ramp_slot"}], 69: [table("Trigger.Trigger1")], 70: [table("Trigger.Trigger2")], 71: [table("Trigger.Trigger3")],
	72: [{"register": "under_ramp_opto"}], 73: [table("Kicker.Kicker6")], 74: [table("Kicker.Kicker7")], 75: [table("Trigger.HighOrbit")],
	78: [table("Bumper.Bumper1")], 79: [table("Bumper.Bumper2")], 80: [table("Bumper.Bumper3")],
}
SOLENOID_PLACES: dict[int, list[dict[str, Any]]] = {
	1: [table("Kicker.Drain")], 2: [table("Kicker.BallRelease")], 4: [table("Wall.LeftSlingShot")], 5: [table("Wall.RightSlingShot")],
	6: [table("Kicker.Kicker5")], 7: [{"register": "lock_door_slot"}], 8: [table("Kicker.Kicker1")], 9: [table("Flipper.LeftFlipper")],
	10: [table("Flipper.RightFlipper")], 11: [table("Wall.DropS", "Wall.DropH", "Wall.DropO", "Wall.DropW")], 12: [table("Flipper.Flipper1")],
	13: [table("Bumper.Bumper3")], 14: [table("Bumper.Bumper2")], 15: [table("Bumper.Bumper1")], 16: [table("Wall.DropA", "Wall.DropI", "Wall.DropR")],
	17: [{"underside": "diverter_left_arm"}], 19: [{"register": "left_ramp_slot"}], 20: [light("F20")], 21: [light("L40")], 22: [light("L48")],
	23: [light("L67")], 24: [light("L73")], 25: [light("L81")], 26: [light("F26")],
	27: [{**light("F27"), "rear_edge": True}, {**light("F27a"), "rear_edge": True}], 28: [light("L93")],
	29: [table("Primitive.InjectorBar", rear_edge=True)], 30: [{"register": "centre_hole"}], 31: [{"underside": "diverter_right_arm"}], 32: [table("Kicker.Kicker2")],
}
# Drawing number 88 is public lamp 89 and so on: the ROM's matrix has the backbox's lamp 31 at public 88.
_PAIRS = {11: "bc", 12: "bc", 23: "bc", 24: "bc", 29: "ac", 35: "ac", 46: "ac", 87: "ac", 103: "ac"}
_BULB_LIGHTS = {8, 25, 26, 27, 28, 30, 31, 32, 44, 45, 47, 55, 56, 70, 77, 78, 79, 80, 85, 86, 91, 92, 99}
_BUMPER_LIGHTS = {88: "Lbumper1", 89: "Lbumper3", 90: "Lbumper2"}


def drawn_lamp(address: int) -> int:
	"""The lamp drawing's number of a public playfield lamp."""
	return address if address < 88 else address - 1


def _lamp_places() -> dict[int, list[dict[str, Any]]]:
	places: dict[int, list[dict[str, Any]]] = {}
	for address in [*range(5, 88), *range(89, 105)]:
		number = drawn_lamp(address)
		if number == 10:
			places[address] = [{"underside": "saucer_bulb"}]
		elif number in _PAIRS:
			places[address] = [light(f"L{number}{letter}") for letter in _PAIRS[number]]
		else:
			places[address] = [light(_BUMPER_LIGHTS.get(number, f"L{number}{'a' if number in _BULB_LIGHTS else ''}"))]
	return places


LAMP_PLACES = _lamp_places()

# Placements that are disclosed projections, and why nothing better exists.
TROUGH_REASON = (
	"Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. "
	"The placement is the retained table's {object}, {role}; a documented projection."
)
PROJECTED: dict[tuple[str, int], str] = {
	("switch", 28): TROUGH_REASON.format(object="kicker Drain", role="where its trough object takes the drained ball and sets 28"),
	**{("switch", address): TROUGH_REASON.format(object="kicker BallRelease", role="the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough") for address in (29, 30, 31)},
	("solenoid", 1): TROUGH_REASON.format(object="kicker Drain", role="the outhole this coil empties"),
	("solenoid", 2): TROUGH_REASON.format(object="kicker BallRelease", role="from which this coil serves the ball"),
	("switch", 39): (
		"The opto pair of the left outlane lock. Both switch drawings print its disc below the apron's edge, in open space away from the lock, so it "
		"checks nothing. The placement is the lock itself, the retained table's Kicker5 that reports 39, which the solenoid drawing's disc 6 "
		"confirms as the place of the lock's kicker; a documented projection onto that mechanism."
	),
	("switch", 67): (
		"The switch of the up/down ramp mechanism. The switch drawings predate it and print no 67. The placement is the slot through which that "
		"mechanism's coil S19 moves the ramp; a documented projection onto the mechanism. On the photographed underside the "
		"switch sits about 0.04 to the left of the coil."
	),
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


@lru_cache(maxsize=None)
def _seeds() -> dict[str, dict[str, Any]]:
	seeds = {name: load_json(ROOT / path) for name, path in SEEDS.items()}
	if any(seed["machine_id"] != MACHINE_ID for seed in seeds.values()):
		raise RuntimeError("an Airborne spatial seed belongs to another machine")
	return seeds


def object_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""Every named table object in the normalized frame."""
	return {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seeds["objects"]["objects"].items()}


def _mean(points: list[tuple[float, float]]) -> tuple[float, float]:
	return sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)


def underside(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Parts measured on the photograph of the wired underside, which the register tool cannot check on a second picture.

	The photograph's controls are its inserts and the two rear corners of the board. A corner has no table object; its place comes
	from the bare board's own fit. Every part must lie inside the controls unless a location drawing confirms it, was read twice by
	different readers where ``second_read`` is given, and where the table models the part it must lie near the table's object.
	"""
	seed = seeds["register"]
	item = seed["underside_parts"]
	pages = seed["pages"]
	bare = register.homography(register._pairs(seed, "board", objects))
	corners = [(tuple(pages["underside"]["reads"][below]["pixel"]), register.project(bare, tuple(pages["board"]["reads"][above]["pixel"]))) for below, above in item["corners"].items()]
	pairs = register._pairs(seed, "underside", objects) + corners
	left_out = register._left_out(pairs)
	if max(left_out) > seed["limit"]:
		raise ValueError(f"the underside photograph misses a control left out of its fit by {max(left_out):.4f}")
	transform = register.homography(pairs)
	hull = register.hull([target for _, target in pairs])
	parts = {}
	for name, part in item["parts"].items():
		point = register.project(transform, tuple(pages["underside"]["reads"][name]["pixel"]))
		entry: dict[str, Any] = {"x": round(point[0], 3), "y": round(point[1], 3), "enclosed": register.beyond(point, hull) == 0.0}
		if "second_read" in part:
			second = register.project(transform, tuple(pages["underside"]["reads"][part["second_read"]]["pixel"]))
			entry["second_read_offset"] = round(register.distance(point, second), 4)
			if entry["second_read_offset"] > seed["limit"]:
				raise ValueError(f"{name}: the two readers disagree")
		if "object" in part:
			outline = [(x / WIDTH, y / HEIGHT) for x, y in seeds["objects"]["objects"][part["object"]].get("outline", [])] or [objects[part["object"]]]
			gap = register.distance(point, register._nearest(point, outline)) if len(outline) > 1 else register.distance(point, outline[0])
			entry.update(object=part["object"], object_offset=round(gap, 4))
			if gap > item["object_limit"]:
				raise ValueError(f"{name}: lies {gap:.4f} from the table's {part['object']}")
		parts[name] = entry
	return {"controls": len(pairs), "leave_one_out_max": round(max(left_out), 4), "parts": parts}


def panel_drawing(seeds: dict[str, dict[str, Any]]) -> dict[str, dict[str, float]]:
	"""Where the exploded back-panel drawing puts each part along the panel, once per drawn panel."""
	result: dict[str, dict[str, float]] = {}
	for key, page in seeds["callouts"]["elevations"].items():
		c0, c1 = drawing.line_fit((drawing.elevation_coordinate(page, c["pixel"]), c["x"]) for c in page["controls"])
		for name, pixels in page["parts"].items():
			values = [c0 + c1 * drawing.elevation_coordinate(page, pixel) for pixel in pixels]
			result.setdefault(name, {})[key] = round(sum(values) / len(values), 4)
	return result


def placement_ids(ids: dict[tuple[str, int], str], places: dict[str, dict[int, list[dict[str, Any]]]]) -> dict[str, tuple[tuple[str, int], int, dict[str, Any]]]:
	"""Placement ID -> (device key, index, place) for device identifiers ``ids`` keyed by kind and address."""
	roles = {"switch": "sensor", "lamp": "emitter"}
	result = {}
	for kind, table_places in places.items():
		for address, entries in table_places.items():
			role = roles.get(kind) or ("emitter" if 20 <= address <= 28 else "effect")
			for index, place in enumerate(entries, start=1):
				suffix = f".{index}" if len(entries) > 1 else ""
				result[f"{ids[(kind, address)]}.{role}{suffix}"] = ((kind, address), index, place)
	return result


PLACES = {"switch": SWITCH_PLACES, "solenoid": SOLENOID_PLACES, "lamp": LAMP_PLACES}


def resolve(ids: dict[tuple[str, int], str]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every placement with its position, status, sources and reasons, and the results of the four checks."""
	seeds = _seeds()
	objects = object_points(seeds)
	measured = register.evaluate(seeds["register"], objects)
	below = underside(seeds, objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	spread = stability.spreads(seeds["cameras"], objects)
	panel = panel_drawing(seeds)
	rows: dict[str, dict[str, Any]] = {}
	for name, (device, index, place) in placement_ids(ids, PLACES).items():
		row: dict[str, Any] = {"device": device, "index": index, "place": place}
		if "register" in place:
			item = measured["positions"][place["register"]]
			row.update(x=item["x"], y=item["y"], measurement=item, refs=[TABLE, BOARD] + [MACHINE_PHOTOS] * any(check.get("page") == "underside" for check in item["checks"]))
		elif "underside" in place:
			item = below["parts"][place["underside"]]
			row.update(x=item["x"], y=item["y"], underside=item, refs=[MACHINE_PHOTOS] + [TABLE] * ("object" in item))
		else:
			x, y = _mean([objects[item] for item in place["objects"]])
			row.update(x=round(x, 6), y=round(y, 6), refs=[TABLE] + [SCRIPT] * (device != ("switch", 25) and device != ("switch", 26)))
			if place.get("rear_edge"):
				row.update(y=0.0, raw_y=round(y, 6))
			elif not (0 <= x <= 1 and 0 <= y <= 1):
				raise ValueError(f"{name}: its table object lies off the playfield")
		rows[name] = row
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")}
	for part, item in seeds["cameras"]["parts"].items():
		if "placement" not in item:
			continue
		row, seen = rows[item["placement"]], located["parts"][part]
		along = spread["parts"][part]
		camera = {"x": seen["x"], "y": seen["y"], "photos": seen["photos"]}
		if item.get("panel"):
			camera.update(offset=round(abs(seen["x"] - row["x"]), 4), mixed=along["mixed_along"], worst=along["worst_along"], drawing=panel[part],
				drawing_offset=round(max(abs(value - seen["x"]) for value in panel[part].values()), 4))
			agrees = camera["offset"] <= PANEL_AGREEMENT and camera["drawing_offset"] <= PANEL_AGREEMENT
		else:
			camera.update(offset=seen["offset"], mixed=along["mixed"], worst=along["worst"])
			agrees = camera["offset"] <= seeds["cameras"]["limit"]
		camera["agrees"] = agrees and camera["mixed"] <= seeds["cameras"]["limit"]
		row["cameras"] = camera
	cameras.check_placements(seeds["cameras"], located, places)
	for name, row in rows.items():
		reason = PROJECTED.get(row["device"])
		callout = row.get("callout", {}).get("agrees", False)
		if reason:
			row["projection"] = reason
		if callout or reason:
			row["refs"].append(MANUAL)
		if row.get("cameras", {}).get("agrees"):
			row["refs"] += [MACHINE_PHOTOS, MANUAL] if "drawing" in row["cameras"] else [MACHINE_PHOTOS]
		row["refs"] = list(dict.fromkeys(row["refs"]))
		settled = reason or callout or row.get("cameras", {}).get("agrees") or row.get("measurement", {}).get("enclosed") or (row.get("underside", {}).get("enclosed") and "object" in row["underside"])
		row["status"] = "validated" if settled else "observed"
	return rows, {"register": measured, "underside": below, "callouts": decided, "cameras": located, "spread": spread, "panel": panel}


MEASURED_PART = {
	"sling_left_upper": "the slingshot's upper switch hole", "sling_left_lower": "the slingshot's lower switch hole",
	"sling_right_upper": "the slingshot's upper switch hole", "sling_right_lower": "the slingshot's lower switch hole",
	"left_ramp_slot": "the long slot through which the mechanism moves the ramp", "under_ramp_opto": "the opening for the opto pair beside the lane under the left ramp",
	"lock_door_slot": "the slanting slot in which the lock's door drops", "centre_hole": "the single hole in front of the centre bumper through which the lock's post works",
	"saucer_bulb": "its bulb, on the photographed underside", "diverter_left_arm": "the clamp bolt of the diverter's shaft, on the photographed underside",
	"diverter_right_arm": "the clamp bolt of the diverter's shaft, on the photographed underside",
}


def describe(names: list[str]) -> str:
	kind = {"Light": "light", "Kicker": "kicker", "Trigger": "trigger", "HitTarget": "hit target", "Wall": "the outline centre of wall", "Flipper": "the pivot of flipper", "Bumper": "bumper", "Spinner": "spinner", "Primitive": "primitive"}
	if len(names) > 1:
		return f"the centre of {' and '.join(', '.join(name.split('.')[1] for name in names).rsplit(', ', 1))} of the retained table"
	prefix, name = names[0].split(".")
	return f"{kind[prefix]} {name} of the retained table"


def sentence(row: dict[str, Any]) -> str:
	"""How one placement was settled, for its device note."""
	place = row["place"]
	parts = []
	if "register" in place:
		item = row["measurement"]
		seen = {check["page"]: check["offset"] for check in item["checks"]}
		parts.append(f"{MEASURED_PART[place['register']]}, measured on the retained table's playfield picture and seen {seen['board']} away on a bare board" + (f" and {seen['underside']} away on a wired underside" if "underside" in seen else ""))
	elif "underside" in place:
		item = row["underside"]
		parts.append(MEASURED_PART[place["underside"]] + (f", {item['object_offset']} from the table's {item['object'].split('.')[1]}" if "object" in item else ""))
	else:
		parts.append(describe(place["objects"]) + (f", moved from its y of {row['raw_y']} to the rear edge, where the back panel stands" if "raw_y" in row else ""))
	if "projection" in row:
		parts.append(row["projection"][0].lower() + row["projection"][1:].rstrip("."))
	if "callout" in row:
		offset = max(row["callout"]["control_offset"], row["callout"]["callout_offset"])
		if row["callout"]["agrees"]:
			parts.append(f"disc {row['callout']['label']} of the location drawing lies within {offset}")
	if "cameras" in row:
		camera = row["cameras"]
		if "drawing" in camera:
			parts.append(f"photographs of one machine put it at x {camera['x']} and the exploded drawing of the back panel at {' and '.join(str(v) for v in camera['drawing'].values())}")
		else:
			parts.append(f"{camera['photos']} photographs of one machine put it {camera['offset']} away")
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
		pages = [*seeds["register"]["pages"].values(), *seeds["cameras"]["photos"].values()]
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

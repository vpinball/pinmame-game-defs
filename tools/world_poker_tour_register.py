"""Placements of Stern World Poker Tour (2006) measured on bare boards, the manual's drawings and photographs.

The retained table models no trough switch, no 10-point switch behind the rails, no G.I. socket and nothing of the back panel.
``world-poker-tour-2006-register.json`` holds the pages of a playfield register (``playfield_register.py``): the table's picture of
the drilled playfield, the vector drawing of the underside, a photograph of a stripped board and two of the manual's plans.
``world-poker-tour-2006-cameras.json`` holds four photographs of another machine from above (``photo_cameras.py``).

``PLAN`` names the measured position of every device placed or checked here, and each position has a check that can fail:

- ``positions`` measures a hole on the table's picture and finds it again on the drawing and on the photograph;
- ``confirmed`` keeps the coordinate of a table object that another page puts at the same place, and ``displays`` does so for the
  fourteen card displays;
- ``trough`` reads the three levers on the stripped board at the one depth that puts switch 20 on the drawing, and compares the
  other two with the drawing;
- ``raised`` intersects the sight lines of the photographs, or compares them with a table object;
- ``panel`` places a part of the upright back panel along the panel from the photographs and compares it with the factory drawing.

Every part from the photographs is measured again with other lenses and moved reads (``photo_camera_stability.py``).
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import photo_camera_stability as stability
import photo_cameras as cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
STEM = "world-poker-tour-2006"
SPATIAL_SEED = f"tools/seeds/stern/{STEM}-spatial.json"
REGISTER_SEED = f"tools/seeds/stern/{STEM}-register.json"
CAMERA_SEED = f"tools/seeds/stern/{STEM}-cameras.json"
MANIFEST_KEY = "wpt_140a"
MANUAL = "manual.stern-wpt-2006"
TABLE = "vpx.table.wpt-062018a"
TABLE_OLD = "vpx.table.wpt-archive"
REGISTER_SOURCE = "register.wpt.2026-12-25"
PHOTO_SOURCE = "photos.wpt.2026-12-25"

PAGES = {
	"board": "the archived table's picture of the drilled playfield", "wiring": "the drawing of the underside (PDF 125)", "stripped": "a photograph of a stripped board",
	"lamps": "the plan of the lamp location page (PDF 9)", "plan": "the plan of the coil location page (PDF 11)",
}
PAGE_SOURCE = {"board": TABLE_OLD, "stripped": PHOTO_SOURCE}

HIDDEN = "The switch stands below the board; the place is the opening through which its leaf reaches the rubber or the ball."
TROUGH = "The place is the switch's lever on the ball trough under the apron, in the player's view of the machine."
SERVE = "The opto boards face each other across the ball that rests at the trough's up-kicker, so the switch shares coil Q1's validated place."
VUK = "The place is the up-kicker's opening in the back panel, where the ball rests above the coil and leaves the tube; coil Q4 and switches 55 and 56 belong to this one assembly."
JAIL = "The place is the middle of the two bars; the assembly's coils and its three opto switches share it."
STANDUP = "The place is the target on the back panel."
SOCKET = "The place is the bulb on the back panel."
DOME = "The place is the dome on the back panel."
# (category, public address) -> (role, [position], what the place is).
PLAN: dict[tuple[str, int], tuple[str, str, str]] = {
	("switch", 14): ("sensor", "switch-14 opening", HIDDEN),
	("switch", 18): ("sensor", "trough-18", TROUGH),
	("switch", 19): ("sensor", "trough-19", TROUGH),
	("switch", 20): ("sensor", "trough-20", TROUGH),
	("switch", 41): ("sensor", "switch-41 slot", HIDDEN),
	("switch", 54): ("sensor", "left-ramp-opto", "The place is the middle between the two opto boards on the sides of the left ramp's hood."),
	("switch", 55): ("sensor", "vuk-opening", VUK),
	("switch", 56): ("sensor", "vuk-opening", VUK),
	("switch", 57): ("sensor", "jail-bars", JAIL),
	("switch", 58): ("sensor", "jail-bars", JAIL),
	("switch", 59): ("sensor", "transfer-trough-opto", "The place is the opto board on the right end of the transfer trough, whose light the photographs show; the ball crosses the beam between this board and its partner on the trough's left side."),
	("switch", 60): ("sensor", "target-60", STANDUP),
	("switch", 61): ("sensor", "target-61", STANDUP),
	("switch", 62): ("sensor", "target-62", STANDUP),
	("switch", 63): ("sensor", "jail-bars", JAIL),
	("solenoid", 4): ("effect", "vuk-opening", VUK),
	("solenoid", 12): ("effect", "jail-bars", JAIL),
	("solenoid", 19): ("effect", "jail-bars", JAIL),
	("solenoid", 26): ("emitter", "dome-26", DOME),
	("solenoid", 27): ("emitter", "dome-27", DOME),
	("solenoid", 28): ("emitter", "dome-28", DOME),
	("solenoid", 29): ("emitter", "dome-29", DOME),
	("solenoid", 30): ("emitter", "dome-30", DOME),
	("solenoid", 32): ("effect", "down-post", "The coil stands under the grey cover on the back panel. The place is its assembly on the panel's face; the tip of its post drops into the right ramp in front of it, at y 0.094 on the photographs and 0.087 on the plan."),
	("lamp", 3): ("emitter", "deal-again", "The place is the round Deal Again insert in front of the flippers."),
	("lamp", 67): ("emitter", "lamp-67", SOCKET),
	("lamp", 68): ("emitter", "lamp-68", SOCKET),
	("lamp", 75): ("emitter", "lamp-75", SOCKET),
	("lamp", 76): ("emitter", "lamp-76", SOCKET),
}
# Placement of the curator -> position that confirms its table object.
CONFIRMED = {
	"placement.bumper1b": "bumper 30", "placement.sw43s": "spinner 43", "placement.sw44": "left-orbit-gate",
	"placement.coil-14.uprightflipper": "flipper 14", "placement.coil-15.leftflipper": "flipper 15", "placement.coil-16.rightflipper": "flipper 16",
	**{f"placement.card-{number}-display": f"display {number}" for number in range(1, 15)},
}
# Switches 21 and 22 take the validated place of the coil that serves the ball between their opto boards.
SERVE_SWITCHES, SERVE_COIL = (21, 22), 1
# Emitters 1-24 are the sockets on the playfield, 25-31 those on the back panel from left to right.
GI = {number: f"gi-{number}" for number in range(1, 25)} | {number + 24: f"panel-gi-{number}" for number in range(1, 8)}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(spatial: dict[str, Any], seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The table's objects, and the points on its picture that the photographs' controls name."""
	board = seed["pages"]["board"]
	return {name: (entry[0], entry[1]) for name, entry in spatial["objects"].items()} | {name: register._on_scan(board, name) for name in board["reads"] if name.startswith("art:")}


def displays(seed: dict[str, Any], spatial: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Compare the centre of every card display in the table with the block that the stripped board carries there."""
	centres = {f"display {item['controller_index']}": (item["x"], item["y"]) for item in spatial["mini_displays"]}
	result = {}
	for number, read in seed["displays"].items():
		name = f"display {number}"
		point, enclosed = wiring.locate(seed, objects, "stripped", read)
		offset = math.dist(point, centres[name])
		if offset > seed["limit"] or not enclosed or min(centres, key=lambda other: math.dist(point, centres[other])) != name:
			raise ValueError(f"{name}: the stripped board shows it {offset:.4f} away")
		result[name] = {"x": centres[name][0], "y": centres[name][1], "page": "stripped", "offset": round(offset, 4)}
	return result


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The three levers on the stripped board, at the depth below it where the lever of ``depth_from`` meets the drawing."""
	item, bounds = seed["trough"], tuple(seed["bounds"])
	page = seed["pages"][item["page"]]
	size = (page["image"]["width"], page["image"]["height"])
	board = seed["pages"]["board"]
	ground = {control["read"]: register._on_scan(board, control["read"]) for control in page["controls"]}
	controls = [(tuple(control["pixel"]), [ground[control["read"]][0] * bounds[0], ground[control["read"]][1] * bounds[1], 0.0]) for control in page["controls"]]
	camera = cameras.solve_camera(page["start"], size, controls)
	largest = max(math.dist(cameras.image_of(camera, size, point), pixel) for pixel, point in controls)
	drawn = {name: wiring.locate(seed, objects, item["drawing"], read) for name, read in item["bodies"].items()}
	reference = item["depth_from"]
	if not drawn[reference][1]:
		raise ValueError(f"the drawing's controls do not enclose switch {reference}")

	def at(name: str, reads: dict[str, Any], depth: float) -> tuple[float, float]:
		x, y, _ = cameras.locate_level(camera, size, tuple(reads[item["levers"][name]]), -depth, bounds)
		return x, y
	first = {read: entry["pixel"] for read, entry in page["reads"].items()}
	depth = min(range(0, 201, 5), key=lambda value: math.dist(at(reference, first, value), drawn[reference][0]))
	corners, levers = register.hull(list(ground.values())), {}
	for name in item["levers"]:
		x, y = at(name, first, depth)
		offset, repeated = math.dist((x, y), drawn[name][0]), math.dist((x, y), at(name, page["second_reads"], depth))
		if max(offset, repeated) > item["limit"] or not register.inside((x, y), corners):
			raise ValueError(f"trough switch {name}: the drawing puts it {offset:.4f} away and the second read {repeated:.4f}")
		levers[f"trough-{name}"] = {"x": round(x, 3), "y": round(y, 3), "offset": round(offset, 4), "second_read": round(repeated, 4), "drawing_encloses": drawn[name][1]}
	return {"controls": len(controls), "largest_pixels": round(largest, 1), "depth": depth, "depth_from": f"trough-{reference}", "levers": levers}


def drawn_along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> tuple[dict[str, float], dict[str, float], float]:
	"""Where the factory drawings put each part along the back panel, the y of what stands ``in_front`` of it, and that of its face."""
	panel = seed["panel"]

	def on_plan(read: str) -> tuple[float, float]:
		return wiring.locate(seed, objects, panel["page"], read)[0]
	along = {name: on_plan(read)[0] for name, read in panel["reads"].items()}
	elevation = panel["elevation"]
	(left, right), (low, high) = (on_plan(read)[0] for read in elevation["plan_ends"]), elevation["ends"]
	along.update({name: left + (pixel - low) * (right - left) / (high - low) for name, pixel in elevation["reads"].items()})
	return along, {name: on_plan(panel["reads"][name])[1] for name in panel["in_front"]}, on_plan(panel["face"])[1]


def from_above(seed: dict[str, Any], views: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The parts of the photographs from above, each with its worst case, and those of the panel with their place on the drawing."""
	bounds, limit = tuple(views["bounds"]), views["limit"]
	for key, photo in views["photos"].items():
		if len(photo["controls"]) < cameras.MIN_CONTROLS:
			raise ValueError(f"{key}: too few controls")
	along, in_front, face = drawn_along(seed, objects)
	found = {name: stability.measure(views, objects, views["parts"], lens_range=name) for name in ("controls", "change")}
	corners = register.hull([objects[name] for photo in views["photos"].values() for name in photo["controls"].values()])
	solved = {}
	for key, photo in views["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		camera = cameras.solve_camera(photo["start"], size, controls)
		solved[key] = max(math.dist(cameras.image_of(camera, size, point), pixel) for pixel, point in controls)
	if max(solved.values()) > views["pixel_limit"]:
		raise ValueError(f"a control lies {max(solved.values()):.1f} pixels from its image")
	result: dict[str, dict[str, Any]] = {}
	for name, part in views["parts"].items():
		near, wide = found["controls"][name], found["change"][name]
		entry = {
			"x": near["x"], "y": near["y"], "height": near["height"], "photos": len(cameras._photos_of(part)), "read_error_pixels": near["read_error_pixels"],
			"worst": near["worst"], "mixed": near["mixed"], "worst_with_changed_lens": wide["worst"], "mixed_with_changed_lens": wide["mixed"],
		}
		if name in along:
			apart = abs(near["x"] - along[name])
			entry.update(
				worst=near["worst_along"], mixed=near["mixed_along"], worst_with_changed_lens=wide["worst_along"], mixed_with_changed_lens=wide["mixed_along"],
				depth=near["depth"], drawn_x=round(along[name], 4), apart=round(apart, 4), apart_worst=round(apart + near["worst_along"], 4),
				page="elevation" if name in seed["panel"]["elevation"]["reads"] else seed["panel"]["page"],
			)
			# The transfer trough is fixed to the panel's rear, so its opto boards stand between the panel and the rear end of the table's frame.
			stands = 0 <= near["y"] < face if name in seed["panel"]["behind"] else abs(near["y"] - in_front.get(name, face)) <= cameras.PANEL_DEPTH
			if entry["apart_worst"] > min(limit, seed["panel"]["limit"]) or not stands:
				raise ValueError(f"{name}: photographs and drawing lie {apart:.4f} apart along the panel, {entry['apart_worst']} in the worst case, and the photographs put it at y {near['y']}")
			entry.update(y=round(face, 3), seen_y=near["y"])
			if name in in_front:
				entry["drawn_y"] = round(in_front[name], 4)
		elif part.get("panel"):
			raise ValueError(f"{name}: no drawing shows it on the panel")
		elif entry["worst"] > limit or not register.inside((near["x"], near["y"]), corners) and "object" not in part:
			raise ValueError(f"{name}: it moves {entry['worst']} in the worst case")
		if "object" in part:
			entry.update(object=part["object"], offset=round(math.dist((near["x"], near["y"]), objects[part["object"]]), 4), x=objects[part["object"]][0], y=objects[part["object"]][1])
		if name in seed["raised_on_plan"]["reads"]:
			drawn, _ = wiring.locate(seed, objects, seed["raised_on_plan"]["page"], seed["raised_on_plan"]["reads"][name])
			entry.update(drawn=[round(value, 4) for value in drawn], drawn_offset=round(math.dist(drawn, (entry["x"], entry["y"])), 4))
			if entry["drawn_offset"] > limit:
				raise ValueError(f"{name}: the plan puts it {entry['drawn_offset']} away")
		result[name] = entry
	result["photographs"] = {key: {"controls": len(views["photos"][key]["controls"]), "largest_pixels": round(value, 1)} for key, value in solved.items()}
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed, views, spatial = (load_json(root / path) for path in (REGISTER_SEED, CAMERA_SEED, SPATIAL_SEED))
	objects = table_objects(spatial, seed)
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	if not all(settled.values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked)}")
	above = from_above(seed, views, objects)
	figures = {
		"pages": pages["pages"], "photographs": above.pop("photographs"), "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects),
		"displays": displays(seed, spatial, objects), "trough": trough(seed, objects),
		"panel": {name: item for name, item in above.items() if "drawn_x" in item}, "raised": {name: item for name, item in above.items() if "drawn_x" not in item},
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], used: list[str], text: str, *extra: str) -> None:
		sources = list(dict.fromkeys([PAGE_SOURCE.get(page, MANUAL) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"x": round(item["x"], 6), "y": round(item["y"], 6), "sources": sources, "text": text}

	def checks(item: dict[str, Any]) -> str:
		return " and ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
	for name, item in figures["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: the controls do not enclose it")
		add(name, item, [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checks(item)}")
	for name, item in figures["confirmed"].items():
		add(name, item, [check["page"] for check in item["checks"]], f"the centre of the retained table's {item['object']}; {checks(item)}", TABLE)
	for name, item in figures["displays"].items():
		add(name, item, ["stripped"], f"the central pixel of the retained table's display; {PAGES['stripped']} puts the block {item['offset']:.3f} away", TABLE)
	for name, item in figures["trough"]["levers"].items():
		add(name, item, ["stripped", "wiring"], f"the lever on {PAGES['stripped']}, {figures['trough']['depth']} table units below the playfield, the depth that puts switch 20 on the drawing; {PAGES['wiring']} puts this switch {item['offset']:.3f} away")
	for name, item in figures["panel"].items():
		page = "the front view of the back panel (PDF 7)" if item["page"] == "elevation" else PAGES[item["page"]]
		add(name, item, ["plan"], f"along the panel where the sight lines of {item['photos']} photographs of one machine meet, on the panel's face as the plan draws it; {page} puts it {item['apart']:.3f} away along the panel, and with every read and lens at its worst they stay within {item['apart_worst']:.3f}", PHOTO_SOURCE)
	for name, item in figures["raised"].items():
		worst = f"with every read and lens at its worst it moves {item['worst']:.3f}"
		drawn = f"; {PAGES['plan']} puts it {item['drawn_offset']:.3f} away" if "drawn" in item else ""
		if "object" in item:
			add(name, item, [], f"the centre of the retained table's {item['object']}; the sight lines of {item['photos']} photographs of one machine meet {item['offset']:.3f} away, and with every read and lens at its worst within {item['worst']:.3f}{drawn}", TABLE, PHOTO_SOURCE)
		else:
			add(name, item, ["plan"] if drawn else [], f"where the sight lines of {item['photos']} photographs of one machine meet; {worst}{drawn}", PHOTO_SOURCE)
	planned = {name for _, name, _ in PLAN.values()} | set(GI.values()) | set(CONFIRMED.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions}


def placement(name: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": name, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": "validated", "source_refs": list(position["sources"])}}


def _describe(device: dict[str, Any], sources: list[str], *texts: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join(part for part in (physical.get("notes", ""), *texts) if part)
	device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + sources))


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured places into the devices, and validate the table's places that a measurement confirms."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, name, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		kind = "coil" if category == "solenoid" else category
		device["spatial"] = {"status": "validated", "placements": [placement(f"placement.{kind}-{address}.{role}", role, positions[name])]}
		_describe(device, positions[name]["sources"], what, f"Placement: {positions[name]['text']}.")
	[coil_place] = devices[GROUPS["solenoid"], SERVE_COIL]["spatial"]["placements"]
	if coil_place["provenance"]["status"] != "validated":
		raise ValueError("coil 1 has no validated place to share")
	for address in SERVE_SWITCHES:
		device = devices[GROUPS["switch"], address]
		sources = coil_place["provenance"]["source_refs"]
		device["spatial"] = {"status": "validated", "placements": [placement(f"placement.switch-{address}.sensor", "sensor", {"x": coil_place["x"], "y": coil_place["y"], "sources": sources})]}
		_describe(device, sources, SERVE)
	waiting = dict(CONFIRMED)
	for device in definition["inputs"] + definition["outputs"] + definition["displays"]:
		for place in (device.get("spatial") or {}).get("placements", []):
			if place["id"] not in waiting:
				continue
			position = positions[waiting.pop(place["id"])]
			if (place["x"], place["y"]) != (position["x"], position["y"]):
				raise ValueError(f"{place['id']}: the confirmed object is another one")
			place["provenance"] = {"status": "validated", "source_refs": list(dict.fromkeys(place["provenance"]["source_refs"] + position["sources"]))}
			device["spatial"]["status"] = "validated"
			if device["kind"] != "dmd":
				_describe(device, position["sources"], f"Placement: {position['text']}.")
	if waiting:
		raise ValueError(f"no such placements: {sorted(waiting)}")
	illumination = devices["pinmame.output.gi", 0]
	illumination["spatial"] = {"status": "validated", "placements": [placement(f"placement.gi-{number}.emitter", "emitter", positions[name]) for number, name in GI.items()]}
	illumination["provenance"]["source_refs"] = list(dict.fromkeys(illumination["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "panel_limit": seed["panel"]["limit"], "camera_limit": views["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"lens_ranges": "The four photographs come from one phone and share one lens. worst and mixed move the lens as far as the controls allow, about 2 % in focal length, with and without distortion; the figures with_changed_lens move the focal length by 5 %. worst moves every read by the larger of one pixel and the distance between its two readings, all in the worst direction at once; mixed takes every mixture of the two readings. For a part of the back panel the figures are those along the panel.",
		"panel_rule": "A part of the back panel stands along the panel where the photographs of one machine put it, on the panel's face as the plan draws it. The factory drawing of the panel is the separate source; apart_worst adds the worst case of the photographs to the distance between the two.",
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		"panel_elevation": {key: seed["panel"]["elevation"][key] for key in ("locator", "image")},
		**{key: figures[key] for key in ("photographs", "positions", "confirmed", "displays", "trough", "panel", "raised")},
		"emitters": {str(number): name for number, name in GI.items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the photographs against the retained files whose root is configured."""
	variables = {"vpx-sources": "PINMAME_VPX_SOURCES_ROOT", "review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "manuals": "PINMAME_MANUALS_ROOT"}
	roots = {name: Path(value).expanduser().resolve() for name, variable in variables.items() if (value := os.environ.get(variable))}
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	if "review-artifacts" in roots:
		retained = seed["retained_artifacts"]
		if check_manifest(roots["review-artifacts"] / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
			raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], "panel elevation": seed["panel"]["elevation"], **views["photos"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise ValueError(f"{variables[image['root']]}: missing or wrong retained artifact {path}")

"""Measured positions of the Harley-Davidson records of Stern and Sega.

Five pinned seeds carry the evidence. The photo register compares holes, inserts, sockets and assemblies on photographs of six
playfields and on two factory drawings of the playfield's bottom with the retained table's playfield picture and with the table's
objects. The callout seed fits the numbers of the manual's switch, lamp, coil and flash lamp location drawings and the circuit letters
of its general illumination drawing. The camera seed locates the parts that stand above the playfield, the stop light, the Next City
lamp, the red domes and the ramp's gates, on angled photographs of two machines; ``stability`` tests how firmly the photographs hold
them, and a part that they do not hold rests on the table and the drawings. The drawn-parts seed holds the four switches inside the
motorcycle trough, which only a factory drawing shows. The deflector seed holds the screw holes of the UK outlane deflectors, which
the photographed playfields have although only UK machines carry the parts. ``apply`` settles every playfield placement of the definition; ``summary``
reports how each was settled.

All drawings come from one manual and count as one source. They check points that the table, the playfield picture or a photograph gave.
Only the four switches in the trough rest on a drawing alone, and the ramp's middle gate is measured on one and checked by the table.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import operator
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "stern.harley-davidson.1999"
GAME = "harl_a40"
SEEDS = {
	"register": (Path("tools/seeds/stern/harley-davidson-1999-photo-register.json"), "ddf336c6b1b61b3ad61caaba2acd319ec386dc958eaf1f8eb5bec6c9c03f1a7a"),
	"callouts": (Path("tools/seeds/stern/harley-davidson-1999-callouts.json"), "cfdb4a802be2affa0f24457407c61dcf74e727d6231278b126eada743dd4d460"),
	"cameras": (Path("tools/seeds/stern/harley-davidson-1999-cameras.json"), "f1e785abb6b2c20ab67a4e105743bd13bd7ae5c531e35c69159860172dfe34c6"),
	"drawn": (Path("tools/seeds/stern/harley-davidson-1999-drawn-parts.json"), "a3dd6cec96423115e6feeec9e1c24f5c4ee05fc8823a4d378e53f1f51603e03d"),
	"deflectors": (Path("tools/seeds/stern/harley-davidson-1999-deflector-holes.json"), "7bb7be5746cdaaa7dba68195ed3b7d92b2908c5dcc57e121b8ba6b69270a2b1d"),
}
TABLE_SEED = Path("tools/seeds/stern/harley-davidson-1999-spatial.json")
RETAINED = "harley-davidson-stern-1999"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photographs": "1e1f389ad9d9420dc93f079a65af83d3b381b9a2b1e704d1c4e248906e8dc549",
	"placement-reads": "5be5d30379ce1d71da0e55501593f06a9781f902c8f69fd87e695efa8f56d93e",
	"raised-parts-second-reading": "529ee187fa24883df29295386edd8db784af38c626ffd62f02506f2d88cc8b86",
}
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02
# The lenses with which a raised part is located again: the focal length as a share of the fitted one, and whether the distortion is
# fitted or left out. ``ONE_LENS`` changes all photographs alike, ``OWN_LENS`` each by itself, in every combination.
ONE_LENS = tuple((share, distorted) for share in (None, 0.95, 0.97, 1.03, 1.05) for distorted in (True, False))
OWN_LENS = ((None, True), (None, False), (0.95, True), (1.05, True))
# A read counts as at least this uncertain, however well two readers agree.
SMALLEST_READ_ERROR = 1.0

TABLE_EXTRACTION = "vpx-extraction.harley-davidson-1-2"
MANUAL = "manual.stern.harley-davidson.1999"
PHOTOS = "photographs.harley-davidson.owners"

# What was measured, where it is not simply the device's insert, hole or socket.
MEASURED_PART = {
	**{f"switch.{number}-4-ball-trough-{name}.sensor": "the micro switch in the trough" for number, name in ((11, "1-left"), (12, "2"), (13, "3"))},
	"switch.16-shooter-lane.sensor": "the switch under the shooter lane",
	**{f"switch.{number}-{side}-4-bank-drop-target-{letter}.sensor": "the target's place in the bank's cut-out" for side, first, word in (("left", 17, "live"), ("right", 21, "ride")) for number, letter in enumerate(word, first)},
	**{f"switch.{number}-{name}.sensor": "the target" for number, name in ((29, "motorcycle-stand-up-target-left"), (30, "motorcycle-stand-up-target-right"), (31, "right-ramp-stand-up-target-left"), (32, "right-ramp-stand-up-target-right"))},
	**{f"switch.{number}-{name}.sensor": "the slot for the switch wire" for number, name in ((33, "left-orbit"), (34, "right-orbit"), (57, "left-outlane"), (58, "left-return-lane"), (60, "right-outlane"), (61, "right-return-lane"))},
	"switch.35-motor-up.sensor": "the micro switch on the lift assembly",
	"switch.36-motor-down.sensor": "the micro switch on the lift assembly",
	"switch.37-motorcycle-enter-opto.sensor": "the middle between the two opto boards, where the beam crosses the lane",
	"switch.45-super-vuk.sensor": "the long opening of the up-kicker",
	"switch.46-ball-eject-scoop.sensor": "the switch on the scoop",
	"switch.48-behind-top-vuk.sensor": "the small opening behind the up-kicker",
	"device.q2-auto-launch.effect": "the coil",
	"device.q3-super-vuk.effect": "the long opening of the up-kicker",
	"device.q4-power-scoop-kick-big.effect": "the scoop's opening",
	"device.q5-motorcycle-ball-launch.effect": "the coil at the low end of the motorcycle trough",
	"device.q6-left-4-bank-drop-target-reset.effect": "the middle of the bank's cut-out",
	"device.q7-right-4-bank-drop-target-reset.effect": "the middle of the bank's cut-out",
	"device.q14-magnet.effect": "the magnet's core",
	"device.q19-motor-relay.effect": "the relay board under the rear left of the playfield",
	**{f"device.q{number}-{side}-outlane-ball-deflector-uk-only.effect": "the middle of the four screw holes for the deflector's bracket" for number, side in ((21, "left"), (22, "right"))},
	"device.q23-up-down-post-skill.effect": "the opening for the post",
	**{f"lamp.{number}-stop-light-{colour}.emitter": f"the {colour} lens on the front of the stop light" for number, colour in ((57, "green"), (58, "yellow"), (59, "red"))},
	"lamp.72-next-city.emitter": "the white globe under the Next City plate of one machine, where the lit lamp of another glows",
	**{f"switch.{number}-right-ramp-{name}.sensor": "the middle between the two ends of the gate's axle" for number, name in ((25, "enter"), (26, "exit"), (27, "mid"))},
	**{f"device.{name}-flashers-x2.emitter.{index}": "the base of the red dome" for name in ("q26-ramp-left", "q28-ramp-top") for index in (1, 2)},
}
# Parts of one assembly, placed at the middle that was measured.
PIVOTS = {
	"device.q15-left-flipper.effect": "part.left-flipper-pivot",
	"switch.83-left-flipper-end-of-stroke.sensor": "part.left-flipper-pivot",
	"device.q16-right-flipper.effect": "part.right-flipper-pivot",
	"switch.81-right-flipper-end-of-stroke.sensor": "part.right-flipper-pivot",
	"device.q17-left-slingshot.effect": "part.left-slingshot",
	"switch.59-left-slingshot.sensor": "part.left-slingshot",
	"device.q18-right-slingshot.effect": "part.right-slingshot",
	"switch.62-right-slingshot.sensor": "part.right-slingshot",
	**{name: f"part.{side}-turbo-bumper" for side, coil, switch, lamp in (("left", 9, 49, 28), ("right", 10, 50, 29), ("bottom", 11, 51, 30), ("top", 12, 52, 31)) for name in (f"device.q{coil}-{side}-turbo-bumper.effect", f"switch.{switch}-{side}-turbo-bumper.sensor", f"lamp.{lamp}-{side}-turbo-bumper.emitter")},
}
PIVOT_NAMES = {"bumper": "the bumper's middle", "slingshot": "the opening for the slingshot's arm", "flipper": "the flipper's pivot"}
PAGE_NAMES = {
	"board": "the playfield picture",
	"under-a": "the underside of board 1",
	"under-a-2": "the front underside of board 1",
	"under-b": "the underside of board 2",
	"under-c-rear": "the rear underside of board 3",
	"under-c-front": "the front underside of board 3",
	"under-d": "the underside of board 4",
	"top-f": "the rear top of board 4",
	"top-f-2": "the rear right top of board 4",
	"top-h": "the front top of board 4",
	"under-e": "the underside of board 5",
	"top-g": "the front top of board 6",
	"gi-drawing": "the manual's general illumination drawing",
	"mech-drawing": "the manual's drawing of the wired playfield (PDF page 103)",
	"dr5-switches": "the switch location drawing (DR. 5)",
	"dr5-lamps": "the lamp location drawing (DR. 5)",
	"dr7-coils": "the coil location drawing (DR. 7)",
	"dr7-flash": "the flash lamp location drawing (DR. 7)",
	"gi-wiring": "the general illumination drawing",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> dict[str, dict[str, Any]]:
	seeds = {}
	for name, (path, digest) in SEEDS.items():
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
		seeds[name] = load_json(root / path)
		if seeds[name]["machine_id"] != MACHINE_ID:
			raise RuntimeError("spatial seeds belong to another machine")
	return seeds


def table_objects(root: Path) -> dict[str, tuple[float, float]]:
	"""The normalized points of the table objects that the table seed records."""
	seed = load_json(root / TABLE_SEED)
	return {entry["object"]: (entry["x"], entry["y"]) for group in ("switch", "solenoid", "lamp", "gi") for entries in seed[group].values() for entry in entries}


def stand_ins(root: Path, placed: dict[str, tuple[float, float]]) -> frozenset[str]:
	"""The placements whose table coordinate belongs to a neighbouring object, as the table does not model the device."""
	seed = load_json(root / TABLE_SEED)
	prefixes = tuple(f"{word}{address}-" for group, word in (("switch", "switch."), ("solenoid", "device.q")) for address, entries in seed[group].items() if any("projection" in entry for entry in entries))
	return frozenset(name for name in placed if name.startswith(prefixes))


def object_points(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""Everything that a control or a check may name.

	Table objects by their names; ``board <read>``, a read on the playfield picture; and the corners of the playfield.
	"""
	points = dict(table)
	board = seeds["register"]["pages"]["board"]
	points.update({f"{end} {side} corner": (float(side == "right"), float(end == "front")) for side in ("left", "right") for end in ("rear", "front")})
	points.update({f"board {name}": (read["pixel"][0] / board["image"]["width"], read["pixel"][1] / board["image"]["height"]) for name, read in board["reads"].items()})
	return points


@lru_cache(maxsize=4)
def _register(root: Path) -> dict[str, Any]:
	seeds = read_seeds(root)
	return register.evaluate(seeds["register"], object_points(seeds, table_objects(root)))


def is_settled(position: dict[str, Any], boards: dict[str, str]) -> bool:
	"""Whether pictures of two boards enclose the part and agree, or an extrapolation from two boards held.

	``boards`` names the playfield that each picture shows; two views of one playfield do not settle a part.
	"""
	own = boards[position["page"]]
	return "extrapolation" in position or (position["enclosed"] and any(check.get("enclosed") and boards[check["page"]] != own for check in position["checks"] if "page" in check))


def check_controls(callouts: dict[str, Any], objects: dict[str, tuple[float, float]]) -> None:
	"""Every control of a location drawing stands at the point it names."""
	for key, page in callouts["pages"].items():
		for control in page["controls"]:
			if register.distance(objects[control["point"]], tuple(control["xy"])) > 1e-5:
				raise ValueError(f"{key}: control {control['feature']} does not stand at {control['point']}")


def drawn_parts(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The four switches of the motorcycle trough, which only a factory drawing shows, each measured on the drawn switch itself.

	They are read on the plan of the trough, which eight of its own features lay onto the drawing of the wired playfield, and that
	drawing is fitted to the playfield picture. The controls of both steps enclose the switch.
	"""
	seed = seeds["drawn"]
	plan = seed["trough_plan"]
	onto = seeds["register"]["pages"][plan["onto"]]
	laid = [(tuple(control["pixel"]), tuple(control["onto_pixel"])) for control in plan["controls"]]
	field = [(tuple(control["pixel"]), objects[f"board {control['read']}"]) for control in onto["controls"]]
	flat, outer, inner = register.homography(field), register.hull([pixel for pixel, _ in field]), register.hull([pixel for pixel, _ in laid])
	miss = round(max(
		drawing.distance(register.project(flat, drawing.apply(drawing.fit(laid[:index] + laid[index + 1:]), pixel)), register.project(flat, target))
		for index, (pixel, target) in enumerate(laid)
	), 4)
	result = {}
	for name, item in plan["positions"].items():
		pixel = drawing.apply(drawing.fit(laid), tuple(item["pixel"]))
		x, y = register.project(flat, pixel)
		enclosed = register.inside(tuple(item["pixel"]), inner) and register.inside(pixel, outer)
		result[name] = {"x": round(x, 3), "y": round(y, 3), "enclosed": enclosed, "leave_one_out_max": miss, "settled": enclosed and miss <= seed["limit"] / 2}
	return result


def _bracket(corners: dict[str, list[float]], seen: dict[str, tuple[float, float]]) -> tuple[tuple[float, float], float, float]:
	"""Lay the drawn screw holes of the bracket onto the ones seen, turned and scaled but not bent.

	Returns the middle of the four holes, the scale and the largest residual. ``seen`` is in units of the playfield's width.
	"""
	middle = sum(complex(*corner) for corner in corners.values()) / len(corners)
	drawn, found = [complex(*corners[name]) - middle for name in seen], [complex(*point) for point in seen.values()]
	here, there = sum(drawn) / len(drawn), sum(found) / len(found)
	turn = sum((a - here).conjugate() * (b - there) for a, b in zip(drawn, found)) / sum(abs(a - here) ** 2 for a in drawn)
	place = there - turn * here
	return (place.real, place.imag), abs(turn), max(abs(place + turn * a - b) for a, b in zip(drawn, found))


def deflectors(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The two UK outlane deflectors, at the middle of the four screw holes for their bracket.

	The manual draws the bracket with its holes, and the undersides show two or three of the four at each outlane; a second drawing
	shows the deflector's own hole as a dashed circle. Pictures of two playfields must enclose the place, all of them and the circle
	must agree on it, and the drawn pattern must fit at one scale. ``read_moves`` is how far one wrong hole read moves a picture's place.
	"""
	seed, photos = seeds["deflectors"], seeds["register"]
	picture = photos["pages"]["board"]["image"]
	stretch = picture["height"] / picture["width"]

	def controls(page: str) -> list[tuple[tuple[float, float], tuple[float, float]]]:
		added = [(tuple(item.get("pixel") or photos["pages"][page]["reads"][item["read"]]["pixel"]), objects[item["point"]]) for item in seed["added_controls"].get(page, [])]
		if page in photos["pages"]:
			return register._pairs(photos, page, objects) + added
		return [(tuple(control["pixel"]), tuple(control["xy"])) for control in seeds["callouts"]["pages"][page]["controls"]] + added

	result = {}
	for name, item in seed["positions"].items():
		views = {}
		for page, holes in item["photographs"].items():
			pairs = controls(page)
			flat, outer = register.homography(pairs), register.hull([target for _, target in pairs])

			def place(pixels: dict[str, list[float]]) -> tuple[tuple[float, float], float, float]:
				points = {hole: register.project(flat, tuple(pixel)) for hole, pixel in pixels.items()}
				(x, y), scale, residual = _bracket(seed["bracket"]["holes"], {hole: (x, y * stretch) for hole, (x, y) in points.items()})
				return (x, y / stretch), scale, residual
			here, scale, residual = place(holes)
			turned = [(seed["read_error"] * math.cos(math.radians(angle)), seed["read_error"] * math.sin(math.radians(angle))) for angle in range(0, 360, 45)]
			moves = max(math.dist(here, place({**holes, hole: [x + dx, y + dy]})[0]) for hole, (x, y) in holes.items() for dx, dy in turned)
			views[page] = {
				"x": round(here[0], 4), "y": round(here[1], 4), "holes": len(holes), "enclosed": register.inside(here, outer), "scale": scale, "residual": round(residual, 5),
				"leave_one_out_max": round(max(register._left_out(pairs)), 4), "read_moves": round(moves, 4),
			}
		size = sum(view["scale"] for view in views.values()) / len(views)
		for view in views.values():
			view["scale"] = round(view["scale"] / size, 3)
		x, y = (round(sum(view[axis] for view in views.values()) / len(views), 3) for axis in ("x", "y"))
		for view in views.values():
			view["offset"] = round(math.dist((view["x"], view["y"]), (x, y)), 4)
		circle = item["drawn_circle"]
		pairs = controls(circle["page"])
		drawn = drawing.apply(drawing.fit(pairs), tuple(circle["pixel"]))
		mark = {"page": circle["page"], "x": round(drawn[0], 4), "y": round(drawn[1], 4), "enclosed": register.inside(tuple(circle["pixel"]), register.hull([pixel for pixel, _ in pairs])), "offset": round(math.dist(drawn, (x, y)), 4)}
		boards = {photos["pages"][page]["board"] for page, view in views.items() if view["enclosed"]}
		result[name] = {
			"x": x, "y": y, "photographs": views, "drawn_circle": mark, "post_slot_offset": round(math.dist(objects[item["post_slot"]], (x, y)), 4),
			"settled": len(boards) > 1 and mark["enclosed"] and max(mark["offset"], *(view["offset"] for view in views.values())) <= seed["limit"]
			and all(view["residual"] <= seed["residual_limit"] and abs(view["scale"] - 1) <= seed["scale_tolerance"] for view in views.values()),
		}
	return result


def _ends(part: dict[str, Any]) -> list[dict[str, str]]:
	return part.get("ends") or [part["reads"]]


def _with_lens(camera: list[float], size: tuple[float, float], controls: list[tuple[Any, list[float]]], share: float | None, distorted: bool) -> list[float]:
	"""Fit a solved camera again with a share of its focal length, or without distortion."""
	fixed = {**({} if share is None else {0: camera[0] * share}), **({} if distorted else {1: 0.0})}
	free = [index for index in range(len(camera)) if index not in fixed]

	def whole(values: list[float]) -> list[float]:
		given = {**dict(zip(free, values)), **fixed}
		return [given[index] for index in range(len(camera))]

	def offsets(values: list[float]) -> list[float]:
		trial = whole(values)
		return [offset for pixel, point in controls for offset in map(operator.sub, cameras.image_of(trial, size, point), pixel)]
	return whole(cameras.least_squares(offsets, [camera[index] for index in free], [cameras.CAMERA_STEPS[index] for index in free])) if fixed else camera


def drawn_place(callouts: dict[str, Any], label: str, near: tuple[float, float], page: str) -> tuple[float, float]:
	"""Where a location drawing draws the part whose number stands nearest a point, by that drawing's controls."""
	fitted = drawing.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in callouts["pages"][page]["controls"]])
	reads = [read for read in callouts["pages"][page]["reads"] if read["label"] == label and read.get("region", "playfield") == "playfield"]
	return min((drawing.apply(fitted, tuple(read.get("part", read["pixel"]))) for read in reads), key=lambda point: math.dist(point, near))


@lru_cache(maxsize=8)
def _stability(text: str) -> str:
	seed, controls, callouts = json.loads(text)
	bounds, result = tuple(seed["bounds"]), {}
	views: dict[str, dict[Any, tuple[list[float], tuple[int, int]]]] = {}
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		camera = cameras.solve_camera(photo["start"], size, controls[key], photo.get("focal"))
		views[key] = {lens: (_with_lens(camera, size, controls[key], *lens), size) for lens in ONE_LENS}
	directions = [(math.cos(math.radians(angle)), math.sin(math.radians(angle))) for angle in range(0, 360, 10)]
	for name, part in seed["parts"].items():
		ends = _ends(part)
		photos = list(ends[0])
		pairs = [(seed["photos"][key]["reads"][read], seed["photos"][key].get("second_reads", {}).get(read)) for reads in ends for key, read in reads.items()]
		confirmed = all(second is not None for _, second in pairs)
		error = max(SMALLEST_READ_ERROR, *(math.dist(*pair) for pair in pairs)) if confirmed else None

		def trial(lenses: Any) -> tuple[list[float], list[Any]]:
			"""The part's place with these lenses, and how far a pixel across or down in every read moves it."""
			places, moves = [], []
			for reads in ends:
				used = [views[key][lens] for key, lens in zip(photos, lenses)]
				pixels = [tuple(seed["photos"][key]["reads"][reads[key]]) for key in photos]
				start = cameras.locate([(*views[key][ONE_LENS[0]], pixel) for key, pixel in zip(photos, pixels)], bounds)[0]

				def place(points: list[Any]) -> list[float]:
					def residuals(point: list[float]) -> list[float]:
						return [offset for view, pixel in zip(used, points) for offset in map(operator.sub, cameras.image_of(*view, point), pixel)]
					x, y, z = cameras.least_squares(residuals, [start[0] * bounds[0], start[1] * bounds[1], -start[2]], [1.0, 1.0, 1.0])
					return [x / bounds[0], y / bounds[1], -z]
				middle = place(pixels)
				places.append(middle)
				for index, (x, y) in enumerate(pixels):
					steps = [place([*pixels[:index], step, *pixels[index + 1:]]) for step in ((x + 1, y), (x, y + 1))]
					moves.append([[(step[axis] - middle[axis]) / len(ends) for step in steps] for axis in (0, 1)])
			return [sum(values) / len(places) for values in zip(*places)], moves
		here = trial([ONE_LENS[0]] * len(photos))[0]
		drawn = drawn_place(callouts, part["drawn"]["label"], (here[0], here[1]), part["drawn"]["page"])
		tried = {"one_lens": [[lens] * len(photos) for lens in ONE_LENS], "own_lens": list(itertools.product(OWN_LENS, repeat=len(photos)))}
		row: dict[str, Any] = {"read_error": round(error, 1) if confirmed else None, "from_drawing": round(math.dist(drawn, here[:2]), 3)}
		heights = []
		for kind, sets in tried.items():
			moved, apart = 0.0, 0.0
			for lenses in sets:
				middle, moves = trial(lenses)
				heights.append(middle[2])
				for ux, uy in directions:
					reach = (error or SMALLEST_READ_ERROR) * sum(math.hypot(*(ux * across + uy * down for across, down in zip(*move))) for move in moves)
					moved = max(moved, (middle[0] - here[0]) * ux + (middle[1] - here[1]) * uy + reach)
					apart = max(apart, (middle[0] - drawn[0]) * ux + (middle[1] - drawn[1]) * uy + reach)
			row[kind] = {"moves": round(moved, 3), "from_drawing": round(apart, 3)}
		row.update(heights=[round(min(heights)), round(max(heights))], stable=confirmed and max(row[kind]["from_drawing"] for kind in tried) <= seed["limit"])
		result[name] = row
	return json.dumps(result)


def stability(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""How far the photographs' places of the raised parts change with their lenses and reads.

	The read error of a part is the largest distance between its two readers on one photograph. Every read moves by that much at
	once, in the worst directions, under every lens. ``moves`` is the largest move of the part, ``from_drawing`` its largest
	distance from the part on the manual's location drawing. The part is ``stable``, and its photographs count as evidence, if that
	distance stays within the seed's limit.
	"""
	seed = seeds["cameras"]
	bounds = seed["bounds"]
	controls = {key: [(photo["reads"][read], [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()] for key, photo in seed["photos"].items()}
	return json.loads(_stability(json.dumps([seed, controls, seeds["callouts"]])))


def drawn_gate(callouts: dict[str, Any], name: str, table: tuple[float, float], limit: float) -> dict[str, Any]:
	"""A part measured on its drawn shape on a location drawing, which the table's object has to confirm."""
	x, y = drawing.measured(callouts, name)
	item = callouts["measurements"][name]
	enclosed = register.inside(tuple(item["pixel"]), register.hull([tuple(control["pixel"]) for control in callouts["pages"][item["page"]]["controls"]]))
	offset = round(math.dist((x, y), table), 4)
	return {"x": x, "y": y, "page": item["page"], "enclosed": enclosed, "object_offset": offset, "settled": enclosed and offset <= limit}


def seen_on_two_machines(part: dict[str, Any], photos: dict[str, Any]) -> bool:
	"""Whether every read end of a raised part shows on photographs of at least two machines."""
	return all(len({photos[photo]["board"] for photo in reads}) > 1 for reads in part.get("ends", [part.get("reads")]))


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]], placed: dict[str, tuple[float, float]], measured: dict[str, Any] | None = None) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the four checks.

	``table`` holds the table objects and ``placed`` the coordinates that the curator took from the table, by placement ID;
	``measured`` is an evaluation of the photo register that was made before.
	"""
	objects = object_points(seeds, table)
	measured = measured or register.evaluate(seeds["register"], objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	check_controls(seeds["callouts"], objects)
	drawn, holes = drawn_parts(seeds, objects), deflectors(seeds, objects)
	boards = {name: page["board"] for name, page in seeds["register"]["pages"].items()}
	rows: dict[str, dict[str, Any]] = {}
	parts: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row = {"x": item["x"], "y": item["y"], "measurement": item, "settled": is_settled(item, boards)}
		near = [check for check in item["checks"] if "object" in check]
		if near and near[0]["offset"] <= TABLE_AGREEMENT:
			x, y = objects[near[0]["object"]]
			row.update(x=round(x, 6), y=round(y, 6), object=near[0]["object"], object_offset=near[0]["offset"])
		(parts if name.startswith("part.") else rows)[name] = row
	for name, part in PIVOTS.items():
		rows[name] = {**parts[part], "pivot": part}
	for name, item in drawn.items():
		rows[name] = {"x": item["x"], "y": item["y"], "drawn": item, "settled": item["settled"]}
	for name, item in holes.items():
		rows[name] = {"x": item["x"], "y": item["y"], "bracket": item, "settled": item["settled"]}
	firm = stability(seeds, objects)
	for part, item in seeds["cameras"]["parts"].items():
		name, seen = item["placement"], {**located["parts"][part], "stability": firm[part]}
		if not firm[part]["stable"]:
			if name in seeds["callouts"]["measurements"]:
				gate = drawn_gate(seeds["callouts"], name, objects[item["object"]], seeds["cameras"]["limit"])
				rows[name] = {"x": gate["x"], "y": gate["y"], "gate": gate, "weak_cameras": seen, "settled": gate["settled"]}
			else:
				x, y = placed[name]
				drawn_at = drawn_place(seeds["callouts"], item["drawn"]["label"], (x, y), item["drawn"]["page"])
				rows[name] = {"x": x, "y": y, "from_table": True, "weak_cameras": seen, "settled": False, "drawn_offset": round(math.dist(drawn_at, (x, y)), 4)}
			continue
		if seen.get("offset", 1.0) <= TABLE_AGREEMENT:
			rows[name] = {"x": placed[name][0], "y": placed[name][1], "from_table": True}
		else:
			rows[name] = {"x": seen["x"], "y": seen["y"]}
		rows[name].update(cameras=seen, settled=seen_on_two_machines(item, seeds["cameras"]["photos"]))
	for name in placed:
		if name not in rows:
			rows[name] = {"x": placed[name][0], "y": placed[name][1], "from_table": True}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "point", "control_offset", "callout_offset", "agrees") if key in item}
	cameras.check_placements(seeds["cameras"], located, places)
	for row in rows.values():
		row["status"] = "validated" if row.get("settled") or row.get("callout", {}).get("agrees") else "observed"
	return rows, {"register": measured, "callouts": decided, "cameras": located, "drawn": drawn, "deflectors": holes, "stability": firm}


def settle(root: Path, placed: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	return resolve(read_seeds(root), table_objects(root), placed, _register(root))


def references(row: dict[str, Any], origin: list[str]) -> list[str]:
	"""The sources of one placement; ``origin`` holds those of the table coordinate, if it had one."""
	refs = list(origin) if {"object", "from_table"} & set(row) else []
	if "measurement" in row:
		for page in (row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"] if "page" in check)):
			refs.append(TABLE_EXTRACTION if page == "board" else MANUAL if page.endswith("-drawing") else PHOTOS)
	if "bracket" in row:
		refs += [PHOTOS, MANUAL]
	if "cameras" in row:
		refs.append(PHOTOS)
	if "gate" in row:
		refs += origin + [MANUAL]
	if "drawn" in row or row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	return list(dict.fromkeys(refs))


def sentence(name: str, row: dict[str, Any], placed: dict[str, tuple[float, float]]) -> str:
	"""How one placement was settled, for its device note; ``placed`` holds the coordinates of the table's own objects."""
	what = MEASURED_PART.get(name, "the insert" if name.startswith("lamp.") and not row.get("measurement", {}).get("page", "").startswith("under") else "the bulb's socket or its hole")
	parts = []
	if "drawn" in row:
		return (
			"the switch in the drawn motorcycle trough, measured on the plan of the trough (PDF page 89), which eight features of the trough lay onto the manual's drawing of the wired "
			"playfield; the place rests on the drawings of this one manual alone, as the switch hides inside the trough on every photograph; the photographs do confirm the trough's coil (Q5)"
		)
	if "bracket" in row:
		item = row["bracket"]
		parts.append(
			f"{what}, 535-6857-02, seen on the undersides of {len(item['photographs'])} playfields without the part, which agree within {max(view['offset'] for view in item['photographs'].values())} of their mean; "
			f"the hole that DR. 7 draws there as a dashed circle stands {item['drawn_circle']['offset']} away. This is not the short slot beside it, {item['post_slot_offset']} away, which holds the adjustable outlane post "
			"on its plate 535-5091-02"
		)
	elif "pivot" in row:
		kind = next(text for key, text in PIVOT_NAMES.items() if key in row["pivot"])
		others = max(check["offset"] for check in row["measurement"]["checks"] if "page" in check)
		parts.append(f"{kind} at the table's {row['object']}, {row['object_offset']} from it on {PAGE_NAMES[row['measurement']['page']]} and found again within {others} on other pictures")
	elif "measurement" in row:
		item = row["measurement"]
		checks = [f"{check['offset']} on {PAGE_NAMES[check['page']]}" for check in item["checks"] if "page" in check]
		parts.append(f"{what}, measured on {PAGE_NAMES[item['page']]} and found again within " + ", ".join(checks))
		if "extrapolation" in item:
			parts.append("it lies outside the controls of these photographs: " + re.sub(r"[a-z0-9-]+(?=: )", lambda key: PAGE_NAMES.get(key[0], key[0]), register.extrapolation_figures(item["extrapolation"])))
		elif not row["settled"]:
			reason = "the pictures' controls enclose it on one playfield only" if item["enclosed"] else "the controls of these pictures end short of it"
			parts.append(f"{reason}, so the mark on the location drawing is the second check")
		if "object" in row:
			parts.append(f"the table's {row['object']} lies {row['object_offset']} from it and gives the coordinate")
	elif "from_table" in row:
		parts.append("the table's own object" if name in placed else "the table's release kicker, which stands over the up-kicker where the beam crosses the trough")
	if "gate" in row:
		parts.append(f"the middle of the gate drawn on {PAGE_NAMES[row['gate']['page']]}; the table's object for it stands {row['gate']['object_offset']} away and confirms it")
	if "weak_cameras" in row:
		seen = row["weak_cameras"]
		farthest = max(seen["stability"][kind]["moves"] for kind in ("one_lens", "own_lens"))
		away = drawing.distance((seen["x"], seen["y"]), (row["x"], row["y"]))
		parts.append(f"two photographs of two machines taken at an angle put {what} {away:.3f} away, but with other lenses and reads that place moves by up to {farthest}, so they do not count as a check")
	if "cameras" in row:
		seen = row["cameras"]
		where = f"on {seen['photos']} photographs of two machines taken at an angle"
		parts.append(f"{where[3:]} show {what} {seen['offset']} away" if "from_table" in row else f"{what}, located {where}, {seen['height']} units above the playfield")
	if row.get("callout", {}).get("agrees"):
		callout = row["callout"]
		mark = "the drawn part of" if callout.get("point") == "part_center" else "its mark" if callout["page"] == "gi-wiring" else "its number"
		if "drawn_offset" in row and callout["point"] != "part_center":
			parts.append(f"the part drawn beside its number stands {row['drawn_offset']} away")
		parts.append(f"{mark} {callout['label']} on {PAGE_NAMES[callout['page']]} stands {max(callout['control_offset'], callout['callout_offset'])} away")
	if name in placed and not {"from_table", "object", "gate"} & set(row):
		parts.append(f"the table's object for it stands {drawing.distance(placed[name], (row['x'], row['y'])):.3f} away")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the G.I. were settled."""
	number = lambda items: ", ".join(name.rsplit(".", 1)[1] for name in items)
	by_string = {letter: [name for name in names if rows[name]["callout"]["label"] == letter] for letter in "BVYG"}
	beyond = [name for name in names if not rows[name]["settled"]]
	offsets = [check["offset"] for name in names if name not in beyond for check in rows[name]["measurement"]["checks"] if "page" in check]
	marks = [rows[name]["callout"] for name in beyond]
	return (
		"every placement is a socket hole of the playfield picture that carries a circuit letter on the manual's general illumination drawing; "
		+ "; ".join(f"string {letter} feeds placements {number(items)}" for letter, items in by_string.items())
		+ f"; {len(names) - len(beyond)} of the holes were found again within {max(offsets)} on photographs or on that drawing with controls around them; {number(beyond)} lie in front of the "
		f"drawing's last control, and there the letters themselves, fitted as marks, stand within {max(max(mark['control_offset'], mark['callout_offset']) for mark in marks)}"
	)


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def _order(identifier: str) -> int:
	tail = identifier.rsplit(".", 1)[1]
	return int(tail) if tail.isdigit() else 0


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Settle every playfield placement of ``definition``, add the ones the table lacks and return them."""
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	placed = drawing.placements_of(definition)
	origins = {item["id"]: item["provenance"]["source_refs"] for device in devices.values() for item in (device.get("spatial") or {}).get("placements", [])}
	rows, _ = settle(root, placed)
	own = {name: point for name, point in placed.items() if name not in stand_ins(root, placed)}
	groups: dict[str, list[str]] = {}
	for name in rows:
		groups.setdefault(split(name)[0], []).append(name)
	for identifier, names in groups.items():
		device = devices[identifier]
		names.sort(key=_order)
		placements = [{
			"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], origins.get(name, []))},
		} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier == "gi.relay":
			text = sockets(names, rows)
		elif len(names) == 1:
			text = sentence(names[0], rows[names[0]], own)
		else:
			text = "; ".join(f"({_order(name) or 1}) {sentence(name, rows[name], own)}" for name in names)
		device["physical"]["notes"] = device["physical"]["notes"].rstrip() + " Position (see the spatial report): " + text + "."
	return rows


def summary(root: Path, placed: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements; ``placed`` as in ``resolve``."""
	seeds = read_seeds(root)
	rows, results = settle(root, placed)
	photos, callouts, views, drawn, holes = seeds["register"], seeds["callouts"], seeds["cameras"], seeds["drawn"], seeds["deflectors"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	borrowed = stand_ins(root, placed)
	moved = {name: round(drawing.distance(placed[name], (row["x"], row["y"])), 4) for name, row in rows.items() if name in placed and name not in borrowed}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "board": page["board"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"],
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()},
			"placements": results["callouts"]["placements"],
			"drawn_parts_beside_the_table_objects": {name: row["drawn_offset"] for name, row in rows.items() if "drawn_offset" in row},
			"measured": {name: row["gate"] for name, row in rows.items() if "gate" in row},
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"], "bounds": views["bounds"], "bounds_from": views["bounds_from"], "missed_parts": views["missed_parts"],
			"photos": {key: {**value, "locator": views["photos"][key]["locator"], "board": views["photos"][key]["board"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"second_reading": f"{RETAINED}/raised-parts-second-reading/second-reads.json",
			"parts": {name: {**part, "stability": results["stability"][name]} for name, part in results["cameras"]["parts"].items()},
		},
		"drawn_parts": {
			**entry("drawn"), "limit": drawn["limit"], "locator": drawn["trough_plan"]["locator"], "image_sha256": drawn["trough_plan"]["image"]["sha256"],
			"positions": results["drawn"],
		},
		"uk_deflectors": {
			**entry("deflectors"), **{key: holes[key] for key in ("limit", "residual_limit", "scale_tolerance", "read_error", "added_controls")},
			"locator": holes["bracket"]["locator"], "image_sha256": holes["bracket"]["image"]["sha256"], "positions": results["deflectors"],
		},
		"moved_from_the_table": {name: offset for name, offset in sorted(moved.items()) if offset > TABLE_AGREEMENT},
		"stand_ins": sorted(borrowed),
		"measured_parts": MEASURED_PART,
		"retained_folders": {f"{RETAINED}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts, "repository": root}
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / RETAINED / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	pages = [*seeds["register"]["pages"].values(), *seeds["callouts"]["pages"].values(), *seeds["cameras"]["photos"].values(), seeds["drawn"]["trough_plan"], seeds["deflectors"]["bracket"]]
	for page in pages:
		folder = roots[page["image"]["root"]]
		if folder is not None and sha(folder / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")

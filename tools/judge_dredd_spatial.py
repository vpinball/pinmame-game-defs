"""Where Judge Dredd's trough, crane magnet and the bulbs that the retained table does not model sit.

The frame is the retained table's playfield picture with the board's cut-outs. Photographs of five wired undersides, fitted to those
cut-outs, show the two Drain Shield sockets and the line of the ball trough. The fourteen bulbs below the Deadworld ring stand on one
light board, which the manual draws to scale. That board is placed as one piece: cameras fitted to four photographs of the underside say where
it lies, and the drawing says where each bulb stands on it. One bulb that the drawing leaves out is carried into it from the other
bulbs, corners and pins on photographs of four machines.

Above the playfield, cameras fitted to the artwork place one more socket of general-illumination string 2 and check the bulbs that the table
models in its two Pursuit light bars.
"""

from __future__ import annotations

import functools
import math
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import file_sha256, load_json

from build_external_evidence_manifest import check_manifest
import photo_camera_stability
import photo_cameras
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = Path("tools/seeds/bally/judge-dredd-1993-photo-register.json")
CAMERA_SEED = Path("tools/seeds/bally/judge-dredd-1993-cameras.json")
BOARD_SEED = Path("tools/seeds/bally/judge-dredd-1993-light-board.json")
TOPSIDE_SEED = Path("tools/seeds/bally/judge-dredd-1993-topside-cameras.json")
REGISTER_SOURCE = "human-review.judge-dredd.photo-register"
CAMERA_SOURCE = "human-review.judge-dredd.light-board"
PHOTOGRAPH_SOURCE = "photo.judge-dredd.playfields"
TOPSIDE_SOURCE = "human-review.judge-dredd.topside"
TOPSIDE_PHOTOGRAPH_SOURCE = "photo.judge-dredd.topside"
MANIFEST_GAME = "jd_l7"

Point = tuple[float, float]
Vector = list[float]

WIDTH, HEIGHT = 1093.0, 2162.0
# The bulbs of the light board A-16891, counted along each side from the front.
FLASHER_BULBS = ("left 2", "right 4")
STRING_5_BULBS = ("left 1", "left 3", "left 4", "left 5", "left 6", "left 7", "left 8", "right 1", "right 2", "right 3", "right 5", "rear")
UNDRAWN_BULB = "right 1"
# No single bulb may lie farther from the place the board gives it.
BOARD_LIMIT = 0.025

# Positions on the phototransistor board A-16926, printed 3-16: pixels from its drain end on the retained render, 615 pixels long.
TROUGH_BOARD_LENGTH = 615.0
TROUGH_SENSORS = {81: 32.0, 82: 139.6, 83: 247.2, 84: 354.8, 85: 462.4, 86: 570.0, 87: 597.0}
TROUGH_ENDS = ("drain end of the trough board", "lane end of the trough board")
# The photographs that show the trough's board best; each of them ends the board behind a bracket or wires.
TROUGH_PAGES = ("a122", "c533")

# The table's light for lamp 58, whose bulb the topside cameras check.
LAMP_58: Point = (0.355465, 0.272403)

# The crane arm in the frame: its pivot and the magnet, at .92 of the arm from the pivot on printed 2-24.
ARM_PIVOT: Point = (0.107114, 0.102134)
ARM_FREE_END_Y = 530.0 / HEIGHT
ARM_REAR_END_Y = 171.0 / HEIGHT
MAGNET_ALONG_ARM = 0.92


def _seed(relative: Path) -> dict[str, Any]:
	return load_json(ROOT / relative)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(REGISTER_SEED), {})


@functools.lru_cache(maxsize=1)
def openings() -> dict[str, Point]:
	"""The cut-outs of the board, read on the table's playfield picture."""
	page = _seed(REGISTER_SEED)["pages"]["table-picture"]
	width, height = page["image"]["width"], page["image"]["height"]
	return {name: (read["pixel"][0] / width, read["pixel"][1] / height) for name, read in page["reads"].items()}


def drain_shield() -> list[Point]:
	positions = register()["positions"]
	return [(positions[f"{side} Drain Shield socket"]["x"], positions[f"{side} Drain Shield socket"]["y"]) for side in ("left", "right")]


# --- The trough ---------------------------------------------------------------------------------------------------------


def _trough_line() -> tuple[Point, Point, float]:
	"""The drain opening in table units, the direction from it to the opening of the shooter lane, and their distance."""
	(x1, y1), (x2, y2) = openings()["drain opening"], openings()["opening to the shooter lane"]
	start, end = (x1 * WIDTH, y1 * HEIGHT), (x2 * WIDTH, y2 * HEIGHT)
	length = math.dist(start, end)
	return start, ((end[0] - start[0]) / length, (end[1] - start[1]) / length), length


@functools.lru_cache(maxsize=1)
def trough_board() -> dict[str, list[float]]:
	"""On every underside, how far along the trough's line the two ends of its phototransistor board lie, in table units."""
	seed = _seed(REGISTER_SEED)
	start, direction, _ = _trough_line()
	result = {}
	for key, page in seed["pages"].items():
		if "controls" not in page:
			continue
		transform = playfield_register.homography([(tuple(control["pixel"]), openings()[control["read"]]) for control in page["controls"]])
		points = [playfield_register.project(transform, tuple(page["reads"][end]["pixel"])) for end in TROUGH_ENDS]
		result[key] = [round((x * WIDTH - start[0]) * direction[0] + (y * HEIGHT - start[1]) * direction[1], 1) for x, y in points]
	return result


def trough_positions() -> dict[int, Point]:
	"""The seven ball positions, projected onto the line between the trough's two openings."""
	ends = trough_board()
	first, last = (sum(ends[key][i] for key in TROUGH_PAGES) / len(TROUGH_PAGES) for i in (0, 1))
	start, direction, _ = _trough_line()
	result = {}
	for address, pixel in TROUGH_SENSORS.items():
		along = first + (last - first) * pixel / TROUGH_BOARD_LENGTH
		result[address] = (round((start[0] + along * direction[0]) / WIDTH, 4), round((start[1] + along * direction[1]) / HEIGHT, 4))
	return result


def magnet_position() -> Point:
	return ARM_PIVOT[0], round(ARM_REAR_END_Y + MAGNET_ALONG_ARM * (ARM_FREE_END_Y - ARM_REAR_END_Y), 4)


# --- The light board ----------------------------------------------------------------------------------------------------


@functools.lru_cache(maxsize=1)
def _objects() -> dict[str, Point]:
	return {name: point for name, point in openings().items() if name.startswith("camera control ")}


@functools.lru_cache(maxsize=1)
def undrawn_bulb() -> dict[str, Point]:
	"""The bulb that the drawing leaves out, in the drawing's pixels, from each photograph's homography of the board."""
	seed = _seed(BOARD_SEED)
	drawing = seed["drawing"]["reads"]
	return {
		key: playfield_register.project(
			playfield_register.homography([(tuple(pixel), tuple(drawing[name])) for name, pixel in photo["reads"].items() if name != UNDRAWN_BULB]),
			tuple(photo["reads"][UNDRAWN_BULB]),
		)
		for key, photo in seed["photographs"].items()
	}


@functools.lru_cache(maxsize=1)
def _drawn() -> dict[str, Point]:
	reads = {name: tuple(pixel) for name, pixel in _seed(BOARD_SEED)["drawing"]["reads"].items()}
	points = list(undrawn_bulb().values())
	return {**reads, UNDRAWN_BULB: (sum(x for x, _ in points) / len(points), sum(y for _, y in points) / len(points))}


def _on_playfield(pose: Vector, pixel: Point) -> Vector:
	"""A point of the drawing on the board: shifted, turned and scaled in the board's plane, at one level."""
	x, y = pixel
	return [pose[0] * 1000 + (pose[2] * x - pose[3] * y) * 0.4, pose[1] * 1000 + (pose[3] * x + pose[2] * y) * 0.4, pose[4] * 100]


def _place_board(cameras: dict[str, Vector], reads: str = "reads") -> tuple[Vector, float]:
	"""The pose of the board at which its drawn bulbs and screws fall on the photographs' reads, and the rms miss.

	A miss counts as a share of the photograph's long side, in thousandths, so that no photograph weighs more for its size.
	"""
	seed, drawn = _seed(CAMERA_SEED), _drawn()
	items = []
	for key, camera in cameras.items():
		photo = seed["photos"][key]
		size = (photo["image"]["width"], photo["image"]["height"])
		items += [(camera, size, drawn[name], read) for name, read in photo[reads].items() if name != UNDRAWN_BULB and name in drawn]

	def misses(pose: Vector) -> Vector:
		result = []
		for camera, size, pixel, read in items:
			seen = photo_cameras.image_of(camera, size, _on_playfield(pose, pixel))
			result += [(seen[axis] - read[axis]) * 1000 / max(size) for axis in (0, 1)]
		return result

	pose = photo_cameras.least_squares(misses, [-0.12, -0.15, 1.04, -0.05, 0.6], [1e-3, 1e-3, 1e-3, 1e-3, 1e-2])
	return pose, math.sqrt(sum(miss * miss for miss in misses(pose)) / len(items))


def _bulbs(pose: Vector) -> dict[str, Point]:
	result = {}
	for name in sorted({*FLASHER_BULBS, *STRING_5_BULBS}):
		x, y, _ = _on_playfield(pose, _drawn()[name])
		result[name] = (x / WIDTH, y / HEIGHT)
	return result


@functools.lru_cache(maxsize=1)
def light_board() -> dict[str, Any]:
	"""The board's bulbs, how far each lies from the point its own sight lines give, and how far anything uncertain moves them."""
	seed = _seed(CAMERA_SEED)
	cameras = photo_cameras.evaluate(seed, _objects())
	lenses = {
		key: photo_camera_stability.lenses(photo, seed.get("levels", {}), tuple(seed["bounds"]), _objects(), "controls") for key, photo in seed["photos"].items()
	}
	best = {key: states[0] for key, states in lenses.items()}
	pose, rms = _place_board(best)
	bulbs = _bulbs(pose)

	def moved(other: Vector) -> float:
		return max(math.dist(point, bulbs[name]) for name, point in _bulbs(other).items())
	shifts = {
		"another lens for one photograph": max(moved(_place_board({**best, key: state})[0]) for key, states in lenses.items() for state in states[1:]),
		"the second reads": moved(_place_board(best, "second_reads")[0]),
		"one photograph left out": max(moved(_place_board({key: camera for key, camera in best.items() if key != left_out})[0]) for left_out in best),
	}
	offsets = {name: round(math.dist(bulbs[name], (item["x"], item["y"])), 4) for name, item in cameras["parts"].items() if name in bulbs}
	if max([*offsets.values(), *shifts.values()]) > BOARD_LIMIT:
		raise ValueError(f"The light board is not settled within {BOARD_LIMIT}: {offsets}, {shifts}")
	return {
		"limit": BOARD_LIMIT,
		"photographs": cameras["photos"],
		"rms_thousandths_of_the_long_side": round(rms, 1),
		"height": round(-pose[4] * 100),
		"bulbs": {name: [round(x, 3), round(y, 3)] for name, (x, y) in bulbs.items()},
		"offset_from_own_sight_lines": offsets,
		"largest_shift": {name: round(value, 4) for name, value in shifts.items()},
		"undrawn_bulb_on_the_drawing": {key: [round(x), round(y)] for key, (x, y) in undrawn_bulb().items()},
	}


def bulb_positions(names: tuple[str, ...]) -> list[Point]:
	return [tuple(light_board()["bulbs"][name]) for name in names]


# --- Sockets of strings 1 to 3 --------------------------------------------------------------------------------------------

# The bulb openings of the board, read as cut-outs of the table's playfield picture. Two of them are keyholes, whose round lobe is meant.
GI_HOLES: dict[str, Point] = {
	"gi.string-1.emitter.1": (0.035, 0.59),
	"gi.string-1.emitter.2": (0.0309, 0.4836),
	"gi.string-1.emitter.3": (0.8863, 0.5435),
	"gi.string-1.emitter.4": (0.7017, 0.3966),
	"gi.string-1.emitter.5": (0.0394, 0.3939),
	"gi.string-2.emitter.1": (0.8851, 0.0745),
	"gi.string-2.emitter.2": (0.739, 0.167),
	"gi.string-2.emitter.3": (0.6009, 0.1403),
	"gi.string-2.emitter.4": (0.4708, 0.1585),
	"gi.string-2.emitter.5": (0.4609, 0.2599),
	"gi.string-3.emitter.1": (0.7064, 0.7805),
	"gi.string-3.emitter.2": (0.7371, 0.7395),
	"gi.string-3.emitter.3": (0.2769, 0.7803),
	"gi.string-3.emitter.4": (0.2438, 0.7395),
	"gi.string-3.emitter.5": (0.0978, 0.7696),
}


def socket_offsets(positions: dict[str, Point]) -> dict[str, float]:
	"""How far each published emitter of strings 1 to 3 lies from the opening of the board that it fills."""
	return {name: round(math.dist(positions[name], hole), 4) for name, hole in GI_HOLES.items()}


# --- Above the playfield --------------------------------------------------------------------------------------------------

# The glass globes in the meshes Primitive.Pursuit_LLights and Pursuit_RLights, which the retained script flashes with solenoids 21 and 22:
# the centre of each globe's bounding box, from the mesh axes (-x, -z) times 1000.
PURSUIT_BULBS: dict[str, Point] = {
	"left bar, left bulb": (0.1737, 0.3813),
	"left bar, right bulb": (0.3005, 0.3658),
	"right bar, left bulb": (0.6646, 0.4695),
	"right bar, right bulb": (0.7875, 0.4909),
}
PURSUIT_MESHES = {"left bar": "Primitive.Pursuit_LLights.obj", "right bar": "Primitive.Pursuit_RLights.obj"}
SUBWAY_SOCKET = "socket eyelet"
# The small routed recess in the board below that socket, on the table's playfield picture.
SUBWAY_RECESS: Point = (0.303, 0.291)
SUBWAY_SINGLE_VIEWS = ("g329", "s747")


@functools.lru_cache(maxsize=1)
def topside() -> dict[str, Any]:
	"""The raised parts that the topside cameras see, and how far anything uncertain moves them."""
	seed = _seed(TOPSIDE_SEED)
	width, height = seed["frame"]["image"]["width"], seed["frame"]["image"]["height"]
	objects = {name: (x / width, y / height) for name, (x, y) in seed["artwork"].items()}
	objects.update(PURSUIT_BULBS)
	objects["lamp 58"] = LAMP_58
	solved = photo_cameras.evaluate(seed, objects)
	spreads = photo_camera_stability.spreads(seed, objects)
	stability = spreads["parts"]
	socket = solved["parts"][SUBWAY_SOCKET]
	alone = {key: _at_height(seed["photos"][key], objects, seed["bounds"], SUBWAY_SOCKET, socket["height"]) for key in SUBWAY_SINGLE_VIEWS}
	offsets = {key: round(math.dist(point, (socket["x"], socket["y"])), 4) for key, point in alone.items()}
	offsets["recess"] = round(math.dist(SUBWAY_RECESS, (socket["x"], socket["y"])), 4)
	if max(*offsets.values(), stability[SUBWAY_SOCKET]["worst"]) > seed["limit"]:
		raise ValueError(f"The socket beside the subway entrance is not settled: {offsets}")
	return {"photographs": solved["photos"], "parts": solved["parts"], "stability": stability, "lenses": spreads["lenses"], "limit": seed["limit"], "socket_offsets": offsets}


def _at_height(photo: dict[str, Any], objects: dict[str, Point], bounds: list[float], read: str, height: float) -> Point:
	"""Where the sight line of one read crosses a level above the playfield."""
	camera = photo_camera_stability.lenses(photo, {}, tuple(bounds), objects, "controls")[0]
	size = (photo["image"]["width"], photo["image"]["height"])
	pixel = photo["reads"][read]

	def misses(place: Vector) -> Vector:
		seen = photo_cameras.image_of(camera, size, [place[0] * 1000, place[1] * 1000, -height])
		return [seen[0] - pixel[0], seen[1] - pixel[1]]

	x, y = photo_cameras.least_squares(misses, [SUBWAY_RECESS[0] * WIDTH / 1000, SUBWAY_RECESS[1] * HEIGHT / 1000], [1e-3, 1e-3])
	return x * 1000 / WIDTH, y * 1000 / HEIGHT


def subway_socket() -> Point:
	part = topside()["parts"][SUBWAY_SOCKET]
	return part["x"], part["y"]


def pursuit_bulbs(bar: str) -> list[Point]:
	return [PURSUIT_BULBS[f"{bar}, {side} bulb"] for side in ("left", "right")]


def mesh_globes(obj: Path) -> list[Point]:
	"""The centres of the glass globes in one mesh of a light bar: its two connected pieces some 43 by 33 by 39 units large, from left to right."""
	vertices, faces = [], []
	for line in obj.read_text(encoding="utf-8").splitlines():
		words = line.split()
		if words[:1] == ["v"]:
			vertices.append(tuple(round(float(word), 4) for word in words[1:4]))
		elif words[:1] == ["f"]:
			faces.append([int(word.split("/")[0]) - 1 for word in words[1:]])
	parent = {vertex: vertex for vertex in vertices}

	def root(vertex: Any) -> Any:
		while parent[vertex] != vertex:
			parent[vertex] = parent[parent[vertex]]
			vertex = parent[vertex]
		return vertex

	for face in faces:
		for other in face[1:]:
			parent[root(vertices[other])] = root(vertices[face[0]])
	pieces: dict[Any, list[Any]] = {}
	for vertex in parent:
		pieces.setdefault(root(vertex), []).append(vertex)
	globes = []
	for piece in pieces.values():
		low, high = ([bound(vertex[axis] for vertex in piece) for axis in range(3)] for bound in (min, max))
		if all(abs((high[axis] - low[axis]) * 1000 - size) <= 2 for axis, size in enumerate((43, 33, 38.5))):
			globes.append((round(-(low[0] + high[0]) * 500 / WIDTH, 4), round(-(low[2] + high[2]) * 500 / HEIGHT, 4)))
	return sorted(globes)


# --- Report ---------------------------------------------------------------------------------------------------------------


def report() -> dict[str, Any]:
	return {
		"seeds": {name: {"path": path.as_posix(), "sha256": file_sha256(ROOT / path)} for name, path in (("register", REGISTER_SEED), ("cameras", CAMERA_SEED), ("light_board", BOARD_SEED), ("topside", TOPSIDE_SEED))},
		"retained_artifacts": [_seed(REGISTER_SEED)["retained_artifacts"], _seed(TOPSIDE_SEED)["retained_artifacts"]],
		"undersides": register(),
		"trough": {
			"openings": {name: [round(value, 4) for value in openings()[name]] for name in ("drain opening", "opening to the shooter lane")},
			"length_between_openings": round(_trough_line()[2], 1),
			"board_ends_along_the_line": trough_board(),
			"ends_used": list(TROUGH_PAGES),
		},
		"light_board": light_board(),
		"topside": topside(),
	}


def render(measured: dict[str, Any]) -> list[str]:
	"""The report's sections on the photographs."""
	board, trough, seeds = measured["light_board"], measured["trough"], measured["seeds"]
	link = lambda name: f"[seed](../../../{seeds[name]['path']})"
	lines = [
		"",
		"## Photographed undersides: lamp 83",
		"",
		f"Photographs of five wired undersides, each of another machine, are fitted to the cut-outs of the retained table's playfield picture ({link('register')}). "
		"The controls of every one of them enclose both Drain Shield sockets. The bare board of IPDB image 31 is another board than the table's picture.",
		"",
		"| Page | Controls | Largest leave-one-out error |",
		"| --- | ---: | ---: |",
	]
	lines += [f"| {name} | {page['controls']} | {page['leave_one_out_max']:.4f} |" for name, page in measured["undersides"]["pages"].items() if "leave_one_out_max" in page]
	lines += ["", "| Position | x | y | Offset on each other underside |", "| --- | ---: | ---: | --- |"]
	for name, item in measured["undersides"]["positions"].items():
		lines.append(f"| {name} | {item['x']:.3f} | {item['y']:.3f} | {', '.join(f'{check["page"]} {check["offset"]:.4f}' for check in item['checks'])} |")
	lines += [
		"",
		"## Trough",
		"",
		"The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show where the trough is. The trough runs below the board "
		f"from the drain opening {tuple(trough['openings']['drain opening'])} to the opening of the shooter lane {tuple(trough['openings']['opening to the shooter lane'])}, "
		f"{trough['length_between_openings']} table units apart. Its phototransistor board (printed 3-16) carries one receiver per ball, and the seven switches "
		"are projected onto the line between the openings with that spacing. Where the board begins and ends on the line, in table units from the drain opening:",
		"",
		"| Underside | Drain end | Lane end |",
		"| --- | ---: | ---: |",
	]
	lines += [f"| {name} | {ends[0]} | {ends[1]} |" for name, ends in trough["board_ends_along_the_line"].items()]
	lines += [
		"",
		f"The mean of {' and '.join(trough['ends_used'])} is used. These reads are approximate: the ends lie outside the controls, partly behind the trough's bracket and wires, and below the "
		"board, so that they shift with the camera. The lane end agrees within 40 table units on all five, the drain end within 70, against 57 for one ball. The switches are "
		"therefore projections onto the trough and no measured sockets.",
		"",
		"## Light board A-16891",
		"",
		"The board below the playfield beside the Deadworld ring carries fourteen bulbs, which the table does not model: the twelve #555 of general-illumination string 5 and the two #906 of flasher 24. "
		"Its three-pin connector has a violet and a white-violet wire, those of string 5, and its four-pin connector a blue-gray and a red one, those of flasher 24, on the "
		"photographs of the advertisements 26, 42, 1993-2011 and 1993-2024. Printed 2-29 draws the board to scale.",
		"",
		f"The board is placed as one piece. Cameras are fitted to four photographs of undersides on the cut-outs and screws of the playfield ({link('cameras')}); the board's place, turn, scale and "
		f"height are then solved so that the drawn bulbs and screws ({link('light_board')}) fall on their images. The rms miss is "
		f"{board['rms_thousandths_of_the_long_side']} thousandths of a picture's long side, at a height of {abs(board['height'])} table units below the playfield. The bulb right 1 is missing in the drawing. "
		"Homographies over the board's other bulbs, screws, pins and corners carry it into the drawing from photographs of four machines, to "
		f"{', '.join(f'({x}, {y})' for x, y in board['undrawn_bulb_on_the_drawing'].values())} pixels of a 2544 by 3302 render.",
		"",
		"| Photograph | Controls | rms, pixels | Largest, pixels |",
		"| --- | ---: | ---: | ---: |",
	]
	lines += [f"| {name} | {page['controls']} | {page['rms_pixels']} | {page['largest_pixels']} |" for name, page in board["photographs"].items()]
	single = {"left 1": "-, read on h244 only", "left 2": "-, covered by the crane's bracket"}
	lines += ["", "| Bulb | x | y | From the point its own sight lines give |", "| --- | ---: | ---: | ---: |"]
	lines += [f"| {name} | {x:.3f} | {y:.3f} | {board['offset_from_own_sight_lines'].get(name, single.get(name))} |" for name, (x, y) in board["bulbs"].items()]
	shifts = board["largest_shift"]
	lines += [
		"",
		f"No bulb moves by more than {max(shifts.values())} with {', '.join(f'{name} ({value})' for name, value in shifts.items())}; the limit is {board['limit']}. "
		"Taken one by one, some bulbs do not pass the camera stability test: with the worst lenses the point that the sight lines give moves by up to .041 (left 3 and rear) "
		"and .031 (right 1 and right 5). That is why the board is placed as one piece and not bulb by bulb. The second reads of right 1, right 5 and rear were taken with the first ones known, so they are no independent check of these three. The bulbs left 1, seen on one photograph, and left 2, which is one of flasher 24's and hidden on all, are carried by the fit of the whole board.",
		"",
		"Flasher 24's two published places, the table's lights, lie {:.3f} and {:.3f} from the bulbs left 2 and right 4 that the board gives, and are moved there.".format(
			*(math.dist(old, board["bulbs"][name]) for old, name in zip(((0.15704, 0.24277), (0.331432, 0.117367)), FLASHER_BULBS))
		),
	]
	above = measured["topside"]
	parts, stability, offsets = above["parts"], above["stability"], above["socket_offsets"]
	socket = parts[SUBWAY_SOCKET]
	lines += [
		"",
		"## Above the playfield: string 2's sixth bulb and the Pursuit light bars",
		"",
		f"Cameras are fitted to photographs from above on artwork that each shares with the table's playfield picture ({link('topside')}). g425a, g425b, g425c and g329 show one machine, s747 another.",
		"",
		"| Photograph | Controls | rms, pixels | Largest, pixels |",
		"| --- | ---: | ---: | ---: |",
	]
	lines += [f"| {name} | {page['controls']} | {page['rms_pixels']} | {page['largest_pixels']} |" for name, page in above["photographs"].items()]
	lines += [
		"",
		f"| Part | x | y | Height | From the table's object | Read error, pixels | {photo_camera_stability.SPREAD_COLUMNS} |",
		"| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
	]
	lines += [
		f"| {name} | {part['x']:.3f} | {part['y']:.3f} | {part['height']} | {part.get('offset', '-')} | {stability[name]['read_error_pixels']} | {stability[name]['worst']} | {stability[name]['mixed']} |"
		for name, part in parts.items()
	]
	lines += [
		"",
		photo_camera_stability.describe_spreads() + " " + photo_camera_stability.describe_ranges(above["lenses"]),
		"",
		"**String 2 has one bulb more than the table.** A wedge socket with an orange and a white-orange wire stands above the board behind the JUDGE targets, left of the Subway Entrance hood. It is seen on the "
		"machine of g425a, on s747 and on the parts machine of r355, and lit on c010; the table has no light there. Its place is the eyelet that fixes the socket, solved from g425a and g425b at "
		f"({socket['x']:.3f}, {socket['y']:.3f}). At the same height the sight line of s747, the other machine, passes {offsets['s747']} from it, that of g329, the first machine at another time, {offsets['g329']}, "
		f"and the routed recess in the board, bare on s747b, lies {offsets['recess']} away. The socket can be turned: the bulb points to the front on g425a, to the right on g329 and to the left on s747, "
		"about .02 to .03 from the eyelet each time. The placement is the eyelet. It stays `observed`, because the rule for sockets that swivel in docs/SPATIAL.md makes no exception for the mounting.",
		"",
		"**Pursuit light bars.** The table's lights F21, F21a, F22 and F22a lie on the artwork in front of the bars. The bars themselves are the meshes Pursuit_LLights and Pursuit_RLights, which the script flashes "
		"with solenoids 21 and 22, and each holds two bulbs. The flashers take the centres of those four glass globes. The cameras find the bulbs of one machine "
		f"{min(parts[name]['offset'] for name in parts if 'bar' in name)} to {max(parts[name]['offset'] for name in parts if 'bar' in name)} from them, farther apart along the bar than the table's. "
		f"With the readers' own points and every lens that the controls allow, each stays within {max(stability[name]['mixed'] for name in parts if 'bar' in name)} of its globe; with all reads moved the worst way at once "
		f"that grows to {max(stability[name]['worst'] for name in parts if 'bar' in name)}, past the limit of {above['limit']}. The cameras are a check here and give no place.",
	]
	return lines


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained, above = (_seed(path)["retained_artifacts"] for path in (REGISTER_SEED, TOPSIDE_SEED))
	common = {"kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"}
	return [
		{
			"id": REGISTER_SOURCE,
			**common,
			"uri": f"internal:{REGISTER_SEED.as_posix()}",
			"sha256": file_sha256(ROOT / REGISTER_SEED),
			"locator": "Cut-outs of the retained table's playfield picture, and the Drain Shield sockets and trough board under five wired playfields, read in pixels (tools/playfield_register.py).",
		},
		{
			"id": CAMERA_SOURCE,
			**common,
			"uri": f"internal:{CAMERA_SEED.as_posix()}",
			"sha256": file_sha256(ROOT / CAMERA_SEED),
			"locator": (
				"Bulbs and screws of the light board A-16891 on four photographs of undersides, with the controls of their cameras (tools/photo_cameras.py). The same bulbs on the "
				f"factory drawing, printed 2-29, and the board on photographs of four machines are read in {BOARD_SEED.as_posix()}, SHA-256 {file_sha256(ROOT / BOARD_SEED)}. "
				"tools/judge_dredd_spatial.py places the board as one piece."
			),
		},
		{
			"id": TOPSIDE_SOURCE,
			**common,
			"uri": f"internal:{TOPSIDE_SEED.as_posix()}",
			"sha256": file_sha256(ROOT / TOPSIDE_SEED),
			"locator": "Lamp socket beside the subway entrance, lamp 58 and the bulbs of the Pursuit light bars on five photographs from above, with artwork controls for the cameras (tools/photo_cameras.py) and second reads.",
		},
		{
			"id": TOPSIDE_PHOTOGRAPH_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/gold-judge-dredd",
			"acquired_at": "2026-12-25T04:53:27Z",
			"locator": (
				"Pictures from above of four machines, in the topics gold-judge-dredd, judge-dredd-full-restoration-from-parts-machine, shop-job-log-judge-dredd and judge-dredd-planet-ring-colors. "
				f"provenance.json gives each picture's page, address and time. Retained as external:pinmame-review-artifacts/{above['directory']}, manifest SHA-256 {above['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the members who posted the pictures (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [excerpt("topside", "Lamp socket beside the subway entrance and the Pursuit light bars, pictures g425a to c010", "topside.md")],
		},
		{
			"id": PHOTOGRAPH_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-judge-dredd-15",
			"acquired_at": "2026-12-25T03:38:44Z",
			"locator": (
				"Closed sale advertisements for-sale-judge-dredd-15, -26, -42, -43, -52, -60, -bally-1993-1997, -bally-1993-2011 and -bally-1993-2024, the topic "
				"judge-dredd-planet-gearbox-revealed-2, and IPDB 1322 images 21 and 31: wired undersides, with the light board A-16891 on several, the bare board and the planet's light board. provenance.json gives each "
				f"picture's page, address and time. Retained as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers and members who posted the pictures (Pinside), and the Internet Pinball Database",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [excerpt("undersides", "Light board, Drain Shield sockets, G.I. wiring and planet, pictures p0120 to p1380 and IPDB images 21 and 31", "undersides.md")],
		},
	]


def excerpt(name: str, locator: str, file: str) -> dict[str, Any]:
	path = f"evidence/excerpts/bally.judge-dredd.1993/{file}"
	return {
		"id": f"excerpt.judge-dredd.{name}",
		"locator": locator,
		"path": path,
		"sha256": file_sha256(ROOT / path),
		"method": "manual",
		"transcribed_by": "curator",
		"reviewed": True,
	}


def verify_retained() -> None:
	"""Hash the retained pictures that the configured root reaches."""
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		return
	review = Path(value)
	board = _seed(BOARD_SEED)
	pages = [*_seed(REGISTER_SEED)["pages"].values(), *_seed(CAMERA_SEED)["photos"].values(), *_seed(TOPSIDE_SEED)["photos"].values(), *board["photographs"].values(), board["drawing"]]
	for page in pages:
		if page["image"]["root"] == "review-artifacts" and file_sha256(review / page["image"]["path"]) != page["image"]["sha256"]:
			raise ValueError(f"A retained picture changed: {page['image']['path']}")
	for path in (REGISTER_SEED, TOPSIDE_SEED):
		retained = _seed(path)["retained_artifacts"]
		if check_manifest(review / retained["directory"], MANIFEST_GAME) != retained["manifest_sha256"]:
			raise ValueError(f"A photograph manifest of Judge Dredd changed: {retained['directory']}")
	verify_meshes()


def verify_meshes() -> None:
	"""Take the bulbs of the light bars from the retained table again."""
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		return
	folder = Path(value) / "bally/judge-dredd-1993/extracted-vpxtool/gameitems"
	for bar, name in PURSUIT_MESHES.items():
		if mesh_globes(folder / name) != pursuit_bulbs(bar):
			raise ValueError(f"The bulbs of the {bar} changed: {mesh_globes(folder / name)}")

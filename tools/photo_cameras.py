"""Locate raised parts from several photographs of one playfield.

A homography (``playfield_register.py``) places only what lies on the playfield. A ramp dome, a sign bulb or a wire gate
stands above it, so its place needs two or more views. A camera seed records, for each photograph, its SHA-256, its size
and the pixel of every part an independent reader found on it, and which of those reads are ``controls``: insert windows,
whose table lights lie on the insert artwork of the playfield plane.

Each camera is a pinhole with one radial distortion term and its centre in the middle of the image. ``solve_camera`` fits its
eight values (focal length, distortion, rotation vector, translation) to the controls by damped least squares from the start
values in the seed. ``locate`` then finds the point in space whose images lie nearest the part's reads. Playfield units are
the table's: x and y normalized, height in table units above the playfield.

``bounds`` is the size of the playfield in one unit for both directions. A table whose picture is stretched has other
bounds: its circles are not round, and cameras fitted with them put every raised part in the wrong place although the
controls still fit. A view nearly square on to the playfield cannot tell the focal length from the distance; such a photograph
carries a ``focal`` length, in lengths of its long side, which is kept while the rest is fitted without distortion.
``photo_camera_stability`` refuses it where the controls contradict it: where their residual is more than ``RESIDUAL_GROWTH`` times that of the photograph's
own best lens among the ``ORDINARY_LENSES``, both with the distortion fitted.

A machine with raised or sunken playing levels has controls on those too: ``levels`` of a photograph names the level of
such a control and ``levels`` of the seed gives each level's height. The height is a measured number like any other, and the
controls test it: with a wrong one the photographs' reads and the levels' places do not fit one camera.

``parts`` names what was read of each raised part. A part with an ``object`` is a check and must land within the seed's limit
of that table object. A part that ``agrees_with`` another is the same part on other photographs and must land within the limit
of it and nearer to it than to any other. Any other part is measured: it has to lie inside the convex hull of the controls and the checked
parts, so nothing is placed beyond ground where the cameras were tested. The largest distance between a part's reads and the
images of the located point is reported and limited, so reads of different features cannot pass as one part. ``rejected_reads``
of a photograph are places that a reader looked at and found to be something else; no part may be read within
``REJECTED_RADIUS`` pixels of one.

A part with two ``ends``, such as the wire of a gate, is read at both; each end is located by itself and the part lies halfway
between them. A part on the back ``panel`` stands at the rear edge, where no control can surround it: its reads must put it
within ``PANEL_DEPTH`` of that edge by themselves, which checks them, and its ``y`` is then the edge. Where the panel stands
in front of the table's rear edge, ``panel`` gives the ``y`` of its face, measured on its own, instead of true.

A part that is ``level_with`` another shows on one photograph only and is located at the height of the other part, which has to
be read on that photograph too. Nothing checks that height, so whoever uses the place has to state what it is worth.

Where a part names a ``placement``, ``check_placements`` compares it with the position that was published for that ID, whatever
object the position came from. ``refuse_swaps`` serves every kind of measurement: two placements whose measurements fit better
the other way round are refused, even where both lie within the limit.
"""

from __future__ import annotations

import math
import re
import struct
from operator import mul
from typing import Any, Callable

from playfield_register import hull, inside

FORMAT = "pinmame-photo-cameras"
REJECTED_RADIUS = 25
PANEL_DEPTH = 0.03
MIN_CONTROLS = 12
# A lens that raises the residual of a photograph's controls by more than this factor is not that photograph's lens.
RESIDUAL_GROWTH = 1.1
# The focal lengths that ordinary cameras and phones have, in lengths of the picture's long side.
ORDINARY_LENSES = (0.5, 3.0)

Vector = list[float]


def _linear(matrix: list[Vector], values: Vector) -> Vector:
	size = len(values)
	rows = [list(row) + [value] for row, value in zip(matrix, values)]
	for col in range(size):
		pivot = max(range(col, size), key=lambda row: abs(rows[row][col]))
		rows[col], rows[pivot] = rows[pivot], rows[col]
		if abs(rows[col][col]) < 1e-18:
			raise ValueError("degenerate camera system")
		for row in range(size):
			if row != col and rows[row][col]:
				factor = rows[row][col] / rows[col][col]
				rows[row] = [a - factor * b for a, b in zip(rows[row], rows[col])]
	return [rows[i][size] / rows[i][i] for i in range(size)]


def least_squares(residuals: Any, start: Vector, steps: Vector) -> Vector:
	"""Levenberg-Marquardt with a numeric Jacobian; ``steps`` are the difference steps and set each value's scale."""
	values = list(start)
	current = residuals(values)
	cost = sum(map(mul, current, current))
	damping = 1e-3
	for _ in range(200):
		columns = []
		for i, step in enumerate(steps):
			ahead, behind = list(values), list(values)
			ahead[i] += step
			behind[i] -= step
			columns.append([(a - b) / 2 for a, b in zip(residuals(ahead), residuals(behind))])
		normal = [[0.0] * len(columns) for _ in columns]
		for i, p in enumerate(columns):
			for j in range(i, len(columns)):
				normal[i][j] = normal[j][i] = sum(map(mul, p, columns[j]))
		gradient = [sum(map(mul, column, current)) for column in columns]
		gain = 0.0
		while damping < 1e12:
			damped = [[value * (1 + damping) if i == j else value for j, value in enumerate(row)] for i, row in enumerate(normal)]
			change = _linear(damped, [-g for g in gradient])
			trial = [value + delta * step for value, delta, step in zip(values, change, steps)]
			seen = residuals(trial)
			total = sum(map(mul, seen, seen))
			if total < cost:
				gain = cost - total
				values, current, cost, damping = trial, seen, total, damping / 5
				break
			damping *= 5
		if gain < 1e-10 * (1 + cost):
			break
	return values


def _rotate(vector: Vector, point: Vector) -> Vector:
	return _rotations(vector, [point])[0]


def _turn(vector: Vector) -> tuple[float, ...] | None:
	"""The axis of a rotation with the cosine and the sine of its angle; None where nothing turns."""
	angle = math.sqrt(sum(v * v for v in vector))
	if angle < 1e-12:
		return None
	x, y, z = (v / angle for v in vector)
	return x, y, z, math.cos(angle), math.sin(angle)


def _rotations(vector: Vector, points: list[Vector]) -> list[Vector]:
	turn = _turn(vector)
	if turn is None:
		return [list(point) for point in points]
	x, y, z, c, s = turn
	rest, found = 1 - c, []
	for a, b, d in points:
		dot = (x * a + y * b + z * d) * rest
		found.append([a * c + (y * d - z * b) * s + x * dot, b * c + (z * a - x * d) * s + y * dot, d * c + (x * b - y * a) * s + z * dot])
	return found


def image_of(camera: Vector, size: tuple[float, float], point: Vector) -> tuple[float, float]:
	"""The pixel of a point given in table units, with z counted downwards so that heights are negative."""
	return viewer(camera, size)(point)


def viewer(camera: Vector, size: tuple[float, float]) -> Callable[[Vector], tuple[float, float]]:
	"""``image_of`` for many points seen by one camera."""
	focal, distortion = camera[:2]
	right, down, away = (1000 * b for b in camera[5:8])
	width, height = size[0] / 2, size[1] / 2
	turn = _turn(camera[2:5])
	if turn is None:
		p = q = r = s = 0.0
		c = 1.0
	else:
		p, q, r, c, s = turn
	rest = 1 - c

	def see(point: Vector) -> tuple[float, float]:
		x, y, z = point
		if turn is not None:
			dot = (p * x + q * y + r * z) * rest
			x, y, z = x * c + (q * z - r * y) * s + p * dot, y * c + (r * x - p * z) * s + q * dot, z * c + (p * y - q * x) * s + r * dot
		z += away
		u, v = (x + right) / z, (y + down) / z
		scale = (1 + distortion * (u * u + v * v)) * focal * 1000
		return u * scale + width, v * scale + height
	return see


def misses_of(size: tuple[float, float], controls: list[tuple[tuple[float, float], Vector]]) -> Callable[[Vector], Vector]:
	"""The function that gives, for a camera, the distances across and down from every control's pixel to its image.

	A fit tries many cameras that differ in their lens or their place alone, so the points are kept as the last directions turned them.
	"""
	pixels, points = [pixel for pixel, _ in controls], [point for _, point in controls]
	width, height = size[0] / 2, size[1] / 2
	turned: dict[bytes, list[Vector]] = {}

	def misses(camera: Vector) -> Vector:
		focal, distortion = camera[:2]
		right, down, away = (1000 * b for b in camera[5:8])
		key = struct.pack("3d", *camera[2:5])
		if key not in turned:
			if len(turned) > 8:
				turned.clear()
			turned[key] = _rotations(camera[2:5], points)
		result = []
		for (x, y, z), pixel in zip(turned[key], pixels):
			z += away
			u, v = (x + right) / z, (y + down) / z
			scale = (1 + distortion * (u * u + v * v)) * focal * 1000
			result += (u * scale + width - pixel[0], v * scale + height - pixel[1])
		return result
	return misses


CAMERA_STEPS = [1e-4, 1e-4, 1e-5, 1e-5, 1e-5, 1e-4, 1e-4, 1e-4]


def solve_camera(start: Vector, size: tuple[float, float], controls: list[tuple[tuple[float, float], Vector]], focal: float | None = None) -> Vector:
	"""Fit a camera; with a ``focal`` length, in lengths of the picture's long side, only its place and direction."""
	lens, misses = [] if focal is None else [focal * max(size) / 1000, 0.0], misses_of(size, controls)
	return lens + least_squares(lambda free: misses(lens + free), start[len(lens):], CAMERA_STEPS[len(lens):])


def best_ordinary_lens(solve: Callable[..., Any], focal_of: Callable[[Any], float], cost: Callable[[Any], float], near: float) -> Any:
	"""The best solution among the ``ORDINARY_LENSES``.

	``solve`` takes a focal length in lengths of the long side, or None for a fitted one, and a solution to start from. Controls
	that hardly tell the lens can fit best with one that no camera has; then the ordinary ones are searched from ``near``.
	"""
	low, high = ORDINARY_LENSES
	try:
		found = solve(None)
		if low <= focal_of(found) <= high:
			return found
	except ValueError:
		pass
	steps = 12
	grid = [low * (high / low) ** (i / steps) for i in range(steps + 1)]
	first = min(range(steps + 1), key=lambda i: abs(math.log(grid[i] / near)))
	states = {first: solve(grid[first])}
	for side in (-1, 1):
		at = first
		while at + side in range(steps + 1):
			states[at + side] = solve(grid[at + side], states[at])
			at += side
	best = min(states, key=lambda i: cost(states[i]))
	state, below, above = states[best], grid[max(best - 1, 0)], grid[min(best + 1, steps)]
	for _ in range(12):
		tried = [solve(below + (above - below) * part, state) for part in (0.382, 0.618)]
		if cost(tried[0]) < cost(tried[1]):
			above = below + (above - below) * 0.618
		else:
			below = below + (above - below) * 0.382
		state = min(state, *tried, key=cost)
	return state


def refuse_contradicted_focal(start: Vector, size: tuple[float, float], controls: list[tuple[tuple[float, float], Vector]], focal: float) -> None:
	"""Refuse a given focal length that the photograph's own controls contradict."""
	unit, residuals = max(size) / 1000, misses_of(size, controls)

	def solve(length: float | None, near: Vector | None = None) -> Vector:
		near = near or solve_camera(start, size, controls, focal)
		if length is None:
			return solve_camera(near, size, controls)
		lens = length * unit
		return [lens] + least_squares(lambda free: residuals([lens, *free]), [*near[1:7], near[7] * lens / near[0]], CAMERA_STEPS[1:])

	def cost(camera: Vector) -> float:
		return sum(r * r for r in residuals(camera))
	given, own = cost(solve(focal)), cost(best_ordinary_lens(solve, lambda camera: camera[0] / unit, cost, focal))
	if given > RESIDUAL_GROWTH ** 2 * own + 1e-9:
		raise ValueError(f"the controls contradict the given focal length: their residual is {math.sqrt(given / own) if own else math.inf:.2f} times that of their own lens")


def locate(views: list[tuple[Vector, tuple[float, float], tuple[float, float]]], bounds: tuple[float, float]) -> tuple[Vector, float]:
	"""The (x, y, height) seen at the views' pixels and the largest distance in pixels from a read to its image."""
	seers = [(viewer(camera, size), *pixel) for camera, size, pixel in views]

	def residuals(point: Vector) -> Vector:
		result = []
		for see, across, down in seers:
			u, v = see(point)
			result += (u - across, v - down)
		return result
	found = []
	for x in (0.25, 0.75):
		for y in (0.15, 0.55):
			try:
				found.append(least_squares(residuals, [bounds[0] * x, bounds[1] * y, -100.0], [1.0, 1.0, 1.0]))
			except ValueError:
				# A start on the far side of the board can run away; the others still find the part.
				continue
	if not found:
		raise ValueError("degenerate camera system")
	point = min(found, key=lambda value: sum(r * r for r in residuals(value)))
	offsets = residuals(point)
	return [point[0] / bounds[0], point[1] / bounds[1], -point[2]], max(math.hypot(offsets[i], offsets[i + 1]) for i in range(0, len(offsets), 2))


def locate_level(camera: Vector, size: tuple[float, float], pixel: tuple[float, float], height: float, bounds: tuple[float, float]) -> Vector:
	"""The (x, y, height) that one photograph sees at a pixel, given the height."""
	see = viewer(camera, size)

	def residuals(point: Vector) -> Vector:
		seen = see([*point, -height])
		return [seen[0] - pixel[0], seen[1] - pixel[1]]
	point = least_squares(residuals, [bounds[0] / 2, bounds[1] / 2], [1.0, 1.0])
	if math.hypot(*residuals(point)) > 0.5:
		raise ValueError("the pixel does not look at that height")
	return [point[0] / bounds[0], point[1] / bounds[1], height]


def _read_sets(part: dict[str, Any]) -> list[dict[str, str]]:
	"""The reads of a part by photograph: one set, or one for each of its two ends."""
	return part["ends"] if "ends" in part else [part["reads"]]


def _photos_of(part: dict[str, Any]) -> set[str]:
	return {key for reads in _read_sets(part) for key in reads}


def evaluate(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Solve every camera and locate every part; ``objects`` holds the table objects' normalized points."""
	if seed.get("format") != FORMAT:
		raise ValueError("not a photo camera seed")
	bounds = tuple(seed["bounds"])
	limit = seed["limit"]
	if len({photo["image"]["sha256"] for photo in seed["photos"].values()}) != len(seed["photos"]):
		raise ValueError("two photographs of a camera seed are the same image")
	cameras: dict[str, tuple[Vector, tuple[float, float]]] = {}
	result: dict[str, Any] = {"limit": limit, "photos": {}, "parts": {}}
	ground: list[tuple[float, float]] = []
	for key, photo in seed["photos"].items():
		if not re.fullmatch(r"[0-9a-f]{64}", photo["image"]["sha256"]):
			raise ValueError(f"{key}: the image digest is not a lower-case SHA-256")
		size = (photo["image"]["width"], photo["image"]["height"])
		level_of = photo.get("levels", {})
		if set(level_of) - set(photo["controls"]):
			raise ValueError(f"{key}: a level is given for something that is not a control")
		controls = [
			(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], -seed["levels"][level_of[read]] if read in level_of else 0.0])
			for read, name in photo["controls"].items()
		]
		if len(controls) < MIN_CONTROLS or 2 * sum(read not in level_of for read in photo["controls"]) < MIN_CONTROLS:
			raise ValueError(f"{key}: a camera needs at least {MIN_CONTROLS} controls, half of them on the playfield itself")
		camera = solve_camera(photo["start"], size, controls, photo.get("focal"))
		offsets = [math.dist(image_of(camera, size, point), pixel) for pixel, point in controls]
		if max(offsets) > photo.get("pixel_limit", seed["pixel_limit"]):
			raise ValueError(f"{key}: a control lies {max(offsets):.1f} pixels from its image")
		cameras[key] = (camera, size)
		ground += [tuple(objects[name]) for name in photo["controls"].values()]
		result["photos"][key] = {"controls": len(controls), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1), "largest_pixels": round(max(offsets), 1)}
	places: dict[str, Vector] = {}
	for name, part in seed["parts"].items():
		points, spreads = [], []
		level = part.get("level_with")
		if level and (level not in places or len(part["reads"]) != 1 or not _photos_of(part) <= _photos_of(seed["parts"][level])):
			raise ValueError(f"{name}: it needs one read, on a photograph that shows {level}, and {level} before it")
		for reads in _read_sets(part):
			if len(reads) < 2 and not level:
				raise ValueError(f"{name}: a raised part needs reads on two photographs")
			if any(read in seed["photos"][key]["controls"] for key, read in reads.items()):
				raise ValueError(f"{name}: a control may not be located")
			for key, read in reads.items():
				for reason, pixel in seed["photos"][key].get("rejected_reads", {}).items():
					if math.dist(seed["photos"][key]["reads"][read], pixel) < REJECTED_RADIUS:
						raise ValueError(f"{name}: its read on {key} is {reason}")
			if level:
				[(key, read)] = reads.items()
				points.append(locate_level(*cameras[key], tuple(seed["photos"][key]["reads"][read]), places[level][2], bounds))
				spreads.append(0.0)
				continue
			point, spread = locate([(*cameras[key], tuple(seed["photos"][key]["reads"][read])) for key, read in reads.items()], bounds)
			if spread > seed["pixel_limit"]:
				raise ValueError(f"{name}: its reads disagree by {spread:.1f} pixels")
			points.append(point)
			spreads.append(spread)
		place, spread = [sum(values) / len(points) for values in zip(*points)], max(spreads)
		places[name] = place
		entry = {"x": round(place[0], 3), "y": round(place[1], 3), "height": round(place[2]), "photos": len(_photos_of(part)), "largest_pixels": round(spread, 1)}
		if level:
			entry["level_with"] = level
		if "object" in part:
			entry["object"] = part["object"]
			entry["offset"] = round(math.dist(place[:2], objects[part["object"]]), 3)
			if entry["offset"] > limit:
				raise ValueError(f"{name}: {entry['offset']} from {part['object']}")
			ground.append((place[0], place[1]))
		result["parts"][name] = entry
	for name, part in seed["parts"].items():
		if "agrees_with" in part:
			other = part["agrees_with"]
			if _photos_of(part) & _photos_of(seed["parts"][other]):
				raise ValueError(f"{name}: it shares a photograph with {other}")
			entry = result["parts"][name]
			entry["agrees_with"] = other
			entry["offset"] = round(math.dist(places[name][:2], places[other][:2]), 3)
			nearest = min((key for key, value in seed["parts"].items() if "agrees_with" not in value), key=lambda key: math.dist(places[name][:2], places[key][:2]))
			if entry["offset"] > limit or nearest != other:
				raise ValueError(f"{name}: {entry['offset']} from {other}, nearest to {nearest}")
	corners = hull(ground)
	for name, part in seed["parts"].items():
		if part.get("panel"):
			across = [point[0] for point in ground]
			face = 0.0 if part["panel"] is True else part["panel"]
			if abs(places[name][1] - face) > PANEL_DEPTH or not min(across) < places[name][0] < max(across):
				raise ValueError(f"{name}: it does not lie on the back panel, but at {places[name][:2]}")
			result["parts"][name].update(y=face, located_y=round(places[name][1], 3))
		elif "object" not in part and "agrees_with" not in part and not inside((places[name][0], places[name][1]), corners):
			raise ValueError(f"{name}: it lies outside the controls and the checked parts")
	return result


def refuse_swaps(measured: list[tuple[str, tuple[float, float]]], placements: dict[str, tuple[float, float]]) -> None:
	"""Refuse two placements when each lies nearer the other's measurement; ``measured`` pairs IDs with measured points."""
	for i, (first, p) in enumerate(measured):
		for second, q in measured[i + 1:]:
			if first == second:
				continue
			own = math.dist(p, placements[first]) + math.dist(q, placements[second])
			swapped = math.dist(p, placements[second]) + math.dist(q, placements[first])
			if swapped < own:
				raise ValueError(f"{first} and {second} fit better the other way round ({swapped:.4f} against {own:.4f})")


def check_placements(seed: dict[str, Any], result: dict[str, Any], placements: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""Compare every located part with the published position of its ``placement``; returns the offsets by part."""
	offsets = {}
	placed = {name: part for name, part in seed["parts"].items() if "placement" in part}
	for name, part in placed.items():
		entry = result["parts"][name]
		offsets[name] = round(math.dist((entry["x"], entry["y"]), placements[part["placement"]]), 3)
		if offsets[name] > seed["limit"]:
			raise ValueError(f"{part['placement']}: {offsets[name]} from the photographs' {name}")
	for photos in {tuple(sorted(_photos_of(part))) for part in placed.values()}:
		refuse_swaps([(part["placement"], (result["parts"][name]["x"], result["parts"][name]["y"])) for name, part in placed.items() if _photos_of(part) & set(photos)], placements)
	return offsets

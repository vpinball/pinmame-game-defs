"""How far a part placed by ``photo_cameras.py`` moves when the lens and the reads are not quite as assumed.

The controls of a photograph fix its focal length and distortion only loosely. Every photograph is therefore solved again
with the focal length ``FOCAL_CHANGE`` shorter and longer than its best value, and each of these with and without
distortion, and every part is located with every combination of these cameras. A photograph with a given ``focal`` length has
no best one of its own: its given value is changed in the same way.

How far a read can be off is measured, not assumed: ``second_reads`` of a photograph holds the same points read
again without knowledge of the first reads. The error of a part is the largest distance between its two reads on one
photograph, and at least one pixel. ``evaluate`` returns, for each part,

- ``worst``: the largest distance from its recorded place with all its reads moved by the error at once, in the worst
  directions;
- ``mixed``: the largest distance over every mixture of the two sets of reads, and ``lowest`` and ``highest``, the
  heights that come out of these mixtures.

A part that ``agrees_with`` another is measured against its own place like any other, and has ``apart_worst`` and ``apart_mixed``
besides: the largest distance between the two places when both move, each with its own lenses and reads. The first pair tells
how far one source is to be trusted, the second whether two sources agree for every lens and read. A part on the back ``panel``
has all of them again, named ``..._along``, measured along the panel only, and ``depth``, the smallest and largest y with the
reads moved by the error. A part ``level_with`` another moves with the other's height, and one with two ``ends`` as their
middle does.

What the lenses may do is the caller's choice, and a stricter one than the default has to be named in the report:

- Photographs that carry the same ``camera`` name were taken by one camera with one lens. They get one focal length, in lengths
  of the long side, and one distortion, fitted to all their controls together, and change them together.
- ``together`` gives all photographs of a part the same change at once instead of every combination.
- ``lens_range="controls"`` goes as far as the controls allow instead of a fixed change: out to where their residual is
  ``RESIDUAL_GROWTH`` times that of the best of the ``ORDINARY_LENSES``. Controls that never say so leave the range open,
  which then ends at the edge of those. A lens without distortion counts only if it fits as well. ``lens_ranges`` returns the
  range of each photograph and what ended it.

A given ``focal`` length that the photograph's own controls contradict is refused, as in ``photo_cameras``.

A fit that has not converged gives a wrong lens and, through it, a wrong answer. Every fit of a lens value is started again from its own result
with other lens values and has to come back to the same residual.

``measure`` returns the same for single parts without the checks of ``photo_cameras.evaluate``, for parts that fail them.

A part whose place depends on such a choice is no evidence, however well its reads agree under one lens.
"""

from __future__ import annotations

import copy
import functools
import itertools
import json
import math
import sys
from operator import add, mul
from typing import Any, Callable, Iterable, NamedTuple

import photo_cameras

FOCAL_CHANGE = 0.05
# How much shorter and longer the focal length gets at a time on the way to the end of the range.
FOCAL_STEP = 0.15
RESIDUAL_GROWTH = photo_cameras.RESIDUAL_GROWTH
ORDINARY_LENSES = photo_cameras.ORDINARY_LENSES
# A fit started again has to reach the same sum of squares within this share, or, for an exact one, within this many square pixels.
CONVERGED = 1e-3
CONVERGED_PIXELS = 1e-3
# More combinations than this are not tried one by one: each camera then moves the part by itself, and the moves add up.
COMBINATIONS = 1296
DIRECTIONS = [(math.cos(math.tau * i / 36), math.sin(math.tau * i / 36)) for i in range(36)]
FINE_DIRECTIONS = [(math.cos(math.tau * i / 360), math.sin(math.tau * i / 360)) for i in range(360)]
ALONG = ((1.0, 0.0), (-1.0, 0.0))
ACROSS = ((0.0, -1.0), (0.0, 1.0))

Vector = list[float]
Controls = list[tuple[tuple[float, float], Vector]]
Objects = dict[str, tuple[float, float]]


# What was measured in this process, by everything it depends on.
_KNOWN: dict[tuple[Any, ...], Any] = {}
KNOWN_RESULTS = 256


def _rules() -> tuple[Any, ...]:
	"""Every function and value of the two camera modules, so that a replaced one is used."""
	named = [item for module in (photo_cameras, sys.modules[__name__]) for item in vars(module).items()]
	return tuple((name, value if callable(value) else repr(value)) for name, value in named if not name.startswith("__") and value is not _KNOWN)


def _remembered(solve: Callable[..., Any], *given: Any) -> Any:
	"""``solve(*given)``, worked out once for the same content of ``given`` and the same rules, however often a record is built; a copy, so that a caller may change it."""
	key = (solve, repr(given), _rules())
	if key not in _KNOWN:
		found = solve(*given)
		if len(_KNOWN) >= KNOWN_RESULTS:
			_KNOWN.clear()
		_KNOWN[key] = found
	return copy.deepcopy(_KNOWN[key])


def _size(photo: dict[str, Any]) -> tuple[float, float]:
	return photo["image"]["width"], photo["image"]["height"]


def _controls(photo: dict[str, Any], levels: dict[str, float], bounds: tuple[float, float], objects: Objects) -> Controls:
	level_of = photo.get("levels", {})
	return [
		(photo["reads"][read], [objects[name][0] * bounds[0], objects[name][1] * bounds[1], -levels[level_of[read]] if read in level_of else 0.0])
		for read, name in photo["controls"].items()
	]


def _misses(camera: Vector, size: tuple[float, float], controls: Controls) -> Vector:
	return photo_cameras.misses_of(size, controls)(camera)


def _squares(values: Iterable[float]) -> float:
	values = list(values)
	return sum(map(mul, values, values))


def _farthest(places: tuple[tuple[float, ...], ...], u: float, v: float) -> float:
	"""The largest ``a * u + b * v`` of the places (a, b), which are given as all a and all b."""
	return max(map(add, map(mul, places[0], itertools.repeat(u)), map(mul, places[1], itertools.repeat(v))))


def _outer(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
	"""The points that can be the farthest one in some direction.

	A point that lies inside a polygon of others is never the farthest. It must lie 1e-9 inside, far more than the rounding of ``_farthest``, so
	leaving it out changes no digit of a result.
	"""
	if len(points) < 64:
		return points
	corners = list(dict.fromkeys(max(points, key=lambda point: point[0] * u + point[1] * v) for u, v in DIRECTIONS[::2]))
	inner = points
	for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
		dx, dy = bx - ax, by - ay
		margin = 1e-9 * math.hypot(dx, dy)
		inner = [(x, y) for x, y in inner if dx * (y - ay) - dy * (x - ax) > margin]
	left_out = set(inner)
	return [point for point in points if point not in left_out]


def _converged(fit: Callable[[Vector], Vector], cost: Callable[[Vector], float], start: Vector, nudges: Vector) -> Vector:
	"""The fit's result, which a new start with nudged values must reach again; a better one found on the way is taken."""
	best = fit(start)
	if not any(nudges):
		return best
	for _ in range(5):
		again = fit([value + nudge for value, nudge in zip(best, nudges)])
		before, after = cost(best), cost(again)
		if abs(after - before) <= max(CONVERGED * before, CONVERGED_PIXELS):
			return best
		if after >= before:
			break
		best = again
	raise ValueError("a camera's fit does not converge")


def _fit(size: tuple[float, float], controls: Controls, start: Vector, fixed: dict[int, float]) -> Vector:
	"""The camera with the ``fixed`` ones of its eight values, and the others fitted to the controls."""
	misses = photo_cameras.misses_of(size, controls)
	free = [i for i in range(8) if i not in fixed]

	def camera(values: Vector) -> Vector:
		given = {**fixed, **dict(zip(free, values))}
		return [given[i] for i in range(8)]

	def residuals(values: Vector) -> Vector:
		return misses(camera(values))
	return camera(_converged(
		lambda values: photo_cameras.least_squares(residuals, values, [photo_cameras.CAMERA_STEPS[i] for i in free]),
		lambda values: _squares(residuals(values)), [start[i] for i in free], [{0: 0.02 * start[0], 1: 0.02}.get(i, 0.0) for i in free],
	))


class _Found(NamedTuple):
	"""The cameras with every lens to be tried for one photograph, or for the photographs of one camera, and the focal lengths they span."""

	states: list[Any]
	range: dict[str, Any]


class _Lenses:
	"""Every lens to be tried for one photograph, or for the photographs of one camera.

	``solve`` takes a focal length and a distortion, or None for a fitted one, and the solution to start from. ``states`` holds
	the solutions, the recorded lens first, and ``ends`` the shortest and the longest focal length with what ended the range.
	"""

	def __init__(self, solve: Callable[..., Any], focal_of: Callable[[Any], float], cost: Callable[[Any], float], unit: float, near: float, given: float | None, lens_range: str) -> None:
		if lens_range not in ("change", "controls"):
			raise ValueError(f"unknown lens range {lens_range}")
		self.solve, self.focal_of, self.cost, self.unit = solve, focal_of, cost, unit
		self.states: list[Any] = []
		self.ends: dict[int, list[tuple[float, str]]] = {-1: [], 1: []}
		if lens_range == "change":
			# A given focal length belongs to a lens without distortion, which is then the one to start from.
			for distortion in (None, 0.0) if given is None else (0.0, None):
				best = solve(given, distortion)
				self.states += [best, *(solve(focal_of(best) * (1 + side * FOCAL_CHANGE), distortion) for side in (-1, 1))]
			self.ends = {side: [(focal_of(state) / unit, "change") for state in self.states] for side in (-1, 1)}
			return
		if given is not None:
			self.states.append(solve(given, 0.0))
		own = {distortion: photo_cameras.best_ordinary_lens(
			lambda focal, start=None, distortion=distortion: solve(None if focal is None else focal * unit, distortion, start), lambda state: focal_of(state) / unit, cost, near,
		) for distortion in (None, 0.0)}
		self.allowed = RESIDUAL_GROWTH ** 2 * min(cost(state) for state in own.values())
		for distortion, best in own.items():
			if cost(best) <= self.allowed:
				self.states.append(best)
				for side in (-1, 1):
					self._walk(best, distortion, side)

	def _walk(self, best: Any, distortion: float | None, side: int) -> None:
		"""From the best lens to the one where the controls or the edge of the ordinary lenses end the range."""
		edge = ORDINARY_LENSES[side > 0] * self.unit
		inside, focal = best, self.focal_of(best)
		while (edge - focal) * side > 0:
			step = focal * (1 + side * FOCAL_STEP)
			outside = step if (edge - step) * side > 0 else edge
			tried = self.solve(outside, distortion, inside)
			if self.cost(tried) <= self.allowed:
				# A part need not lie farthest out at an end of a long range, so the steps in between are tried too.
				if inside is not best:
					self.states.append(inside)
				inside, focal = tried, outside
				continue
			for _ in range(7):
				middle = (focal + outside) / 2
				tried = self.solve(middle, distortion, inside)
				if self.cost(tried) <= self.allowed:
					inside, focal = tried, middle
				else:
					outside = middle
			self._end(inside, side, "controls", best)
			return
		self._end(inside, side, "edge", best)

	def _end(self, state: Any, side: int, by: str, best: Any) -> None:
		if state is not best:
			self.states.append(state)
		self.ends[side].append((self.focal_of(state) / self.unit, by))

	def range(self) -> dict[str, Any]:
		"""The focal lengths, in lengths of the long side."""
		(shortest, first), (longest, last) = min(self.ends[-1], key=lambda end: end[0]), max(self.ends[1], key=lambda end: end[0])
		return {"shortest": round(shortest, 3), "longest": round(longest, 3), "ended_by": [first, last]}


def _lenses(photo: dict[str, Any], levels: dict[str, float], bounds: tuple[float, float], objects: Objects, lens_range: str) -> _Found:
	"""What ``_solved_lenses`` finds, solved once for the same controls, start, range and rules, however often a record is built."""
	given = (_size(photo), _controls(photo, levels, bounds, objects), photo["start"], [photo["focal"]] if "focal" in photo else [], lens_range)
	return _remembered(_solved_lenses, *given)


def _solved_lenses(size: tuple[float, float], controls: Controls, first: Vector, lengths: list[float], lens_range: str) -> _Found:
	for length in lengths:
		photo_cameras.refuse_contradicted_focal(first, size, controls, length)

	def solve(focal: float | None, distortion: float | None, start: Vector | None = None) -> Vector:
		start = list(start or first)
		if focal is not None:
			# A longer lens sees the same from farther away.
			start[7] *= focal / start[0]
		return _fit(size, controls, start, {**({} if focal is None else {0: focal}), **({} if distortion is None else {1: distortion})})
	unit = max(size) / 1000
	misses = photo_cameras.misses_of(size, controls)
	found = _Lenses(solve, lambda camera: camera[0], lambda camera: _squares(misses(camera)), unit, first[0] / unit, lengths[0] * unit if lengths else None, lens_range)
	return _Found(found.states, found.range())


def lenses(photo: dict[str, Any], levels: dict[str, float], bounds: tuple[float, float], objects: Objects, lens_range: str = "change") -> list[Vector]:
	"""The photograph's camera with every lens to be tried; the first is its best or given one."""
	return _lenses(photo, levels, bounds, objects, lens_range).states


def _shared(photos: dict[str, dict[str, Any]], levels: dict[str, float], bounds: tuple[float, float], objects: Objects, lens_range: str) -> _Found:
	"""As ``_lenses``, for photographs of one camera: what ``_solved_shared`` finds, solved once for the same content."""
	if any("focal" in photo for photo in photos.values()):
		raise ValueError("photographs of one camera have their focal length fitted, not given")
	views = [(key, _size(photo), _controls(photo, levels, bounds, objects), photo["start"]) for key, photo in photos.items()]
	return _remembered(_solved_shared, views, lens_range)


def _solved_shared(views: list[tuple[str, tuple[float, float], Controls, Vector]], lens_range: str) -> _Found:
	misses = {key: photo_cameras.misses_of(size, controls) for key, size, controls, _ in views}
	long_side = {key: max(size) / 1000 for key, size, _, _ in views}
	starts = {key: first for key, _, _, first in views}

	def solve(focal: float | None, distortion: float | None, start: dict[str, Vector] | None = None) -> dict[str, Vector]:
		known = start or starts
		poses = {key: list(camera[2:]) for key, camera in known.items()}
		if focal is not None:
			for key, camera in known.items():
				poses[key][5] *= focal * long_side[key] / camera[0]
		fixed = {i: value for i, value in enumerate((focal, distortion)) if value is not None}
		free = [i for i in (0, 1) if i not in fixed]

		def cameras(values: Vector) -> dict[str, Vector]:
			"""The best cameras with this lens: each photograph's place and direction depend on no other photograph."""
			given = {**fixed, **dict(zip(free, values))}
			result = {}
			for key in starts:
				lens = [given[0] * long_side[key], given[1]]
				pose = photo_cameras.least_squares(lambda pose: misses[key](lens + pose), poses[key], photo_cameras.CAMERA_STEPS[2:])
				result[key] = lens + pose
			return result

		def residuals(values: Vector) -> Vector:
			return [miss for key, camera in cameras(values).items() for miss in misses[key](camera)]
		first = [sum(camera[0] / long_side[key] for key, camera in known.items()) / len(known), sum(camera[1] for camera in known.values()) / len(known)]
		values = _converged(
			lambda values: photo_cameras.least_squares(residuals, values, [1e-3] * len(free)),
			lambda values: _squares(residuals(values)), [first[i] for i in free], [0.02] * len(free),
		) if free else []
		return cameras(values)
	found = _Lenses(
		solve, lambda state: next(camera[0] / long_side[key] for key, camera in state.items()),
		lambda state: sum(_squares(misses[key](camera)) for key, camera in state.items()), 1.0,
		sum(first[0] / long_side[key] for key, first in starts.items()) / len(starts), None, lens_range,
	)
	return _Found(found.states, found.range())


def shared_lenses(photos: dict[str, dict[str, Any]], levels: dict[str, float], bounds: tuple[float, float], objects: Objects, lens_range: str = "change") -> list[dict[str, Vector]]:
	"""As ``lenses``, for photographs of one camera: every state holds the camera of each, all with one lens."""
	return _shared(photos, levels, bounds, objects, lens_range).states


def _meet(views: list[tuple[Vector, tuple[float, float], Vector]]) -> Vector:
	"""The point where the views' lines of sight come nearest each other, by linear equations and so from any side."""
	rows, values = [], []
	for camera, size, pixel in views:
		seen = [(pixel[k] - size[k] / 2) / (camera[0] * 1000) for k in (0, 1)]
		straight = list(seen)
		for _ in range(20):
			straight = [value / (1 + camera[1] * (straight[0] ** 2 + straight[1] ** 2)) for value in seen]
		axes = [photo_cameras._rotate(camera[2:5], [float(i == axis) for i in range(3)]) for axis in range(3)]
		for k in (0, 1):
			rows.append([axes[axis][k] - straight[k] * axes[axis][2] for axis in range(3)])
			values.append(1000 * (straight[k] * camera[7] - camera[5 + k]))
	return photo_cameras._linear([[sum(row[i] * row[j] for row in rows) for j in range(3)] for i in range(3)], [sum(row[i] * value for row, value in zip(rows, values)) for i in range(3)])


def _solve(views: list[tuple[Vector, tuple[float, float], Vector]], start: Vector) -> tuple[Vector, list[Vector]]:
	"""The point seen by the views, found from ``start``, and what each pixel of a read moves it by."""
	point, seers = list(start), [(photo_cameras.viewer(camera, size), pixel) for camera, size, pixel in views]
	for _ in range(6):
		rows, offsets = [], []
		for see, pixel in seers:
			seen = see(point)
			sides = _sides(see, point)
			rows += [[side[k] for side in sides] for k in (0, 1)]
			offsets += [seen[k] - pixel[k] for k in (0, 1)]
		normal = [[sum(row[i] * row[j] for row in rows) for j in range(3)] for i in range(3)]
		# Column by column the pseudo-inverse: the move of the point for one pixel in one read coordinate.
		moves = [photo_cameras._linear(normal, row) for row in rows]
		change = [-sum(move[i] * offset for move, offset in zip(moves, offsets)) for i in range(3)]
		point = [value + change[i] for i, value in enumerate(point)]
		if max(map(abs, change)) < 1e-3:
			break
	return point, moves


def _sides(see: Callable[[Vector], tuple[float, float]], point: Vector) -> list[Vector]:
	"""How the image of a point moves when the point moves by one unit along each axis; ``see`` is the camera's ``viewer``."""
	sides = []
	for axis in range(3):
		ahead = [value + (i == axis) for i, value in enumerate(point)]
		behind = [value - (i == axis) for i, value in enumerate(point)]
		a, b = see(ahead), see(behind)
		sides.append([(a[0] - b[0]) / 2, (a[1] - b[1]) / 2])
	return sides


def _solve_level(view: tuple[Vector, tuple[float, float], Vector], start: Vector, depth: float) -> tuple[Vector, list[Vector], Vector]:
	"""The point one view sees at a given depth, what each pixel of the read moves it by, and what one unit of depth does."""
	camera, size, pixel = view
	see = photo_cameras.viewer(camera, size)
	point = [start[0], start[1], depth]
	for _ in range(20):
		seen, (across, along, down) = see(point), _sides(see, point)
		determinant = across[0] * along[1] - along[0] * across[1]
		inverse = [[along[1] / determinant, -along[0] / determinant], [-across[1] / determinant, across[0] / determinant]]
		change = [-sum(inverse[i][k] * (seen[k] - pixel[k]) for k in (0, 1)) for i in (0, 1)]
		point = [point[0] + change[0], point[1] + change[1], depth]
		if max(map(abs, change)) < 1e-3:
			break
	moves = [[inverse[0][k], inverse[1][k], 0.0] for k in (0, 1)]
	return point, moves, [-sum(inverse[i][k] * down[k] for k in (0, 1)) for i in (0, 1)] + [1.0]


def _reads_of(part: dict[str, Any]) -> list[tuple[str, str]]:
	return [item for reads in photo_cameras._read_sets(part) for item in reads.items()]


def read_error(seed: dict[str, Any], name: str) -> float:
	"""The largest distance between the two reads of a part on one photograph, in pixels, and at least one."""
	distances = [1.0]
	for key, read in _reads_of(seed["parts"][name]):
		photo = seed["photos"][key]
		if read not in photo.get("second_reads", {}):
			raise ValueError(f"{name}: a second reader has not read it on {key}")
		distances.append(math.dist(photo["reads"][read], photo["second_reads"][read]))
	return max(distances)


class _Reach:
	"""How far a part's place goes in every direction, over all lenses and reads."""

	def __init__(self) -> None:
		self.worst = {direction: -math.inf for direction in (*DIRECTIONS, *ALONG, *ACROSS)}
		self.mixed = {direction: -math.inf for direction in (*FINE_DIRECTIONS, *ALONG)}
		self.points: list[tuple[float, float]] | None = []
		self.lowest, self.highest = math.inf, -math.inf

	def against(self, place: tuple[float, float] | "_Reach", directions: Iterable[tuple[float, float]], kind: str) -> float:
		mine = getattr(self, kind)
		if isinstance(place, _Reach):
			other = getattr(place, kind)
			opposite = {(round(x, 9) + 0.0, round(y, 9) + 0.0): value for (x, y), value in other.items()}
			return max(mine[x, y] + opposite[round(-x, 9) + 0.0, round(-y, 9) + 0.0] for x, y in directions)
		return max(mine[x, y] - place[0] * x - place[1] * y for x, y in directions)

	def mixed_distance(self, place: tuple[float, float] | "_Reach") -> float:
		if self.points is not None and not isinstance(place, _Reach):
			return max(math.dist(point, place) for point in self.points)
		return self.against(place, FINE_DIRECTIONS, "mixed")


class _Seed:
	def __init__(self, seed: dict[str, Any], objects: Objects, together: bool, lens_range: str) -> None:
		self.seed, self.objects, self.together, self.lens_range = seed, objects, together, lens_range
		self.bounds = tuple(seed["bounds"])
		self.units: dict[str, list[dict[str, Vector]]] = {}
		self.ranges: dict[str, dict[str, Any]] = {}
		self.reaches: dict[str, _Reach] = {}

	def unit(self, key: str) -> str:
		"""The name under which a photograph's lens changes: its camera's, or its own."""
		return f"camera {self.seed['photos'][key]['camera']}" if "camera" in self.seed["photos"][key] else key

	def states(self, unit: str) -> list[dict[str, Vector]]:
		if unit not in self.units:
			photos, levels = self.seed["photos"], self.seed.get("levels", {})
			members = {key: photo for key, photo in photos.items() if self.unit(key) == unit}
			if len(members) == 1:
				[(key, photo)] = members.items()
				try:
					found = _lenses(photo, levels, self.bounds, self.objects, self.lens_range)
				except ValueError as error:
					raise ValueError(f"{key}: {error}") from None
				self.units[unit] = [{key: camera} for camera in found.states]
				self.ranges[key] = found.range
			else:
				shared = _shared(members, levels, self.bounds, self.objects, self.lens_range)
				self.units[unit] = shared.states
				self.ranges.update({key: copy.deepcopy(shared.range) for key in members})
		return self.units[unit]

	def views(self, reads: dict[str, str], cameras: dict[str, Vector]) -> list[tuple[Vector, tuple[float, float], Vector]]:
		return [(cameras[key], _size(self.seed["photos"][key]), self.seed["photos"][key]["reads"][read]) for key, read in reads.items()]

	def photos_of(self, name: str) -> list[str]:
		part = self.seed["parts"][name]
		keys = [key for key, _ in _reads_of(part)]
		return list(dict.fromkeys(keys + (self.photos_of(part["level_with"]) if "level_with" in part else [])))

	def place(self, name: str, cameras: dict[str, Vector], starts: list[Vector]) -> tuple[Vector, list[tuple[str, str, str, list[Vector]]]]:
		"""The part's point and, for every read it depends on, the part it belongs to and what its two coordinates move the point by."""
		part = self.seed["parts"][name]
		if "level_with" in part:
			other, moves = self.place(part["level_with"], cameras, self.start(part["level_with"]))
			[(key, read)] = part["reads"].items()
			[view] = self.views(part["reads"], cameras)
			point, own, by_depth = _solve_level(view, starts[0], other[2])
			return point, [(name, key, read, own)] + [(owner, k, r, [[value * move[2] for value in by_depth] for move in pair]) for owner, k, r, pair in moves]
		sets = photo_cameras._read_sets(part)
		points, result = [], []
		for reads, start in zip(sets, starts):
			point, moves = _solve(self.views(reads, cameras), start)
			points.append(point)
			result += [(name, key, read, [[value / len(sets) for value in move] for move in moves[2 * i : 2 * i + 2]]) for i, (key, read) in enumerate(reads.items())]
		return [sum(values) / len(points) for values in zip(*points)], result

	def best(self, name: str) -> dict[str, Vector]:
		return {key: camera for unit in dict.fromkeys(map(self.unit, self.photos_of(name))) for key, camera in self.states(unit)[0].items()}

	def start(self, name: str) -> list[Vector]:
		"""Where the part is with the best lenses, one point for each of its ends."""
		part, cameras, result = self.seed["parts"][name], self.best(name), []
		if "level_with" in part:
			[[x, y, _]] = self.start(part["level_with"])[:1]
			return [[x, y, 0.0]]
		for reads in photo_cameras._read_sets(part):
			views = self.views(reads, cameras)
			result.append(_solve(views, _meet(views))[0])
		return result

	def reach(self, name: str, starts: list[Vector] | None = None) -> _Reach:
		if name in self.reaches:
			return self.reaches[name]
		starts = starts or self.start(name)
		reach = _Reach()
		units = [self.states(unit) for unit in dict.fromkeys(map(self.unit, self.photos_of(name)))]
		if self.together:
			if len({len(states) for states in units}) != 1:
				raise ValueError(f"{name}: the photographs' lenses cannot change together")
			units = [[{key: camera for state in states for key, camera in state.items()} for states in zip(*units)]]
		if math.prod(map(len, units)) <= COMBINATIONS:
			for chosen in itertools.product(*units):
				point, moves = self.place(name, {key: camera for state in chosen for key, camera in state.items()}, starts)
				self._add(reach, point, moves, [])
		else:
			best = {key: camera for states in units for key, camera in states[0].items()}
			point, _ = self.place(name, best, starts)
			tried = [[self.place(name, {**best, **state}, starts) for state in states] for states in units]
			added = [[self._difference(there, point) for there, _ in unit] for unit in tried]
			# What a read moves the part by depends a little on the lens as well.
			for _, moves in itertools.chain(*tried):
				self._add(reach, point, moves, added)
		self.reaches[name] = reach
		return reach

	@staticmethod
	def _difference(a: Vector, b: Vector) -> Vector:
		return [x - y for x, y in zip(a, b)]

	def _add(self, reach: _Reach, point: Vector, moves: list[tuple[str, str, str, list[Vector]]], lens_moves: list[list[Vector]]) -> None:
		"""Extend the reach by one point: its reads moved by the error or mixed, and the moves that each camera's lenses add."""
		flat = lambda vector: (vector[0] / self.bounds[0], vector[1] / self.bounds[1])  # noqa: E731
		x, y = flat(point)
		pulls = [(read_error(self.seed, owner), *map(flat, pair)) for owner, _, _, pair in moves]
		steps = []
		for _, key, read, pair in moves:
			photo = self.seed["photos"][key]
			change = [b - a for a, b in zip(photo["reads"][read], photo["second_reads"][read])]
			steps.append([sum(pair[k][axis] * change[k] for k in (0, 1)) for axis in range(3)])
		added = [tuple(zip(*map(flat, unit))) for unit in lens_moves]
		for (u, v), value in reach.worst.items():
			total = x * u + y * v + sum(error * math.hypot(a[0] * u + a[1] * v, b[0] * u + b[1] * v) for error, a, b in pulls)
			reach.worst[u, v] = max(value, total + sum(_farthest(unit, u, v) for unit in added))
		mixtures = [
			[value + sum(step[axis] for step, use in zip(steps, taken) if use) for axis, value in enumerate(point)]
			for taken in itertools.product((0, 1), repeat=len(steps))
		]
		heights = [-mixture[2] for mixture in mixtures]
		reach.lowest = min(reach.lowest, min(heights) + sum(min(-move[2] for move in unit) for unit in lens_moves))
		reach.highest = max(reach.highest, max(heights) + sum(max(-move[2] for move in unit) for unit in lens_moves))
		flats = [flat(mixture) for mixture in mixtures]
		if lens_moves:
			reach.points = None
		elif reach.points is not None:
			reach.points += flats
		# A part that was read once stays where it is in half of the mixtures.
		mixed = tuple(zip(*_outer(list(dict.fromkeys(flats)))))
		for (u, v), value in reach.mixed.items():
			reach.mixed[u, v] = max(value, _farthest(mixed, u, v) + sum(_farthest(unit, u, v) for unit in added))


def _up(value: float) -> float:
	return math.ceil(value * 1000 - 1e-6) / 1000


def _entry(work: _Seed, name: str, place: tuple[float, float] | None, starts: list[Vector] | None = None) -> dict[str, Any]:
	"""``place`` is the recorded one; None takes the part's own best place."""
	part = work.seed["parts"][name]
	error = read_error(work.seed, name)
	reach = work.reach(name, starts)
	target = place
	if target is None:
		point, _ = work.place(name, work.best(name), starts or work.start(name))
		target = (point[0] / work.bounds[0], point[1] / work.bounds[1])
	other = work.reach(part["agrees_with"]) if "agrees_with" in part else None
	result = {
		"read_error_pixels": round(error, 1), "worst": _up(reach.against(target, DIRECTIONS, "worst")), "mixed": _up(reach.mixed_distance(target)),
		"lowest": round(reach.lowest), "highest": round(reach.highest),
	}
	if other is not None:
		result.update(apart_worst=_up(reach.against(other, DIRECTIONS, "worst")), apart_mixed=_up(reach.mixed_distance(other)))
	if part.get("panel") or work.seed["parts"].get(part.get("agrees_with"), {}).get("panel"):
		result["worst_along"] = _up(reach.against(target, ALONG, "worst"))
		result["mixed_along"] = _up(reach.against(target, ALONG, "mixed"))
		if other is not None:
			result.update(apart_worst_along=_up(reach.against(other, ALONG, "worst")), apart_mixed_along=_up(reach.against(other, ALONG, "mixed")))
		result["depth"] = [-_up(reach.worst[ACROSS[0]]), _up(reach.worst[ACROSS[1]])]
	return result


def evaluate(seed: dict[str, Any], objects: Objects, *, together: bool = False, lens_range: str = "change") -> dict[str, dict[str, Any]]:
	"""The read error, worst cases and range of heights of every part of a camera seed; ``objects`` as for ``photo_cameras``."""
	return _remembered(_evaluate, seed, objects, together, lens_range)


def _evaluate(seed: dict[str, Any], objects: Objects, together: bool, lens_range: str) -> dict[str, dict[str, Any]]:
	located = photo_cameras.evaluate(seed, objects)["parts"]
	work = _Seed(seed, objects, together, lens_range)
	result = {}
	for name, part in seed["parts"].items():
		found = located[name]
		place = objects[part["object"]] if "object" in part else (found["x"], found.get("located_y", found["y"]))
		starts = None if set(part) & {"ends", "level_with"} else [[found["x"] * work.bounds[0], found.get("located_y", found["y"]) * work.bounds[1], -found["height"]]]
		result[name] = _entry(work, name, place, starts)
	return result


def measure(seed: dict[str, Any], objects: Objects, names: Iterable[str], *, together: bool = False, lens_range: str = "change") -> dict[str, dict[str, Any]]:
	"""As ``evaluate`` for the named parts, but with no check that a part lies where ``photo_cameras`` accepts one, and with its place."""
	return _remembered(_measure, seed, objects, list(names), together, lens_range)


def _measure(seed: dict[str, Any], objects: Objects, names: list[str], together: bool, lens_range: str) -> dict[str, dict[str, Any]]:
	work = _Seed(seed, objects, together, lens_range)
	result = {}
	for name in names:
		part = seed["parts"][name]
		point, _ = work.place(name, work.best(name), work.start(name))
		result[name] = {
			"x": round(point[0] / work.bounds[0], 3), "y": round(point[1] / work.bounds[1], 3), "height": round(-point[2]),
			**_entry(work, name, objects[part["object"]] if "object" in part else None),
		}
	return result


def lens_ranges(seed: dict[str, Any], objects: Objects, lens_range: str = "controls") -> dict[str, dict[str, Any]]:
	"""The shortest and longest focal length tried for every photograph, in lengths of its long side, and what ended the range: its ``controls`` or the ``edge``."""
	work = _Seed(seed, objects, False, lens_range)
	for key in seed["photos"]:
		work.states(work.unit(key))
	return {key: work.ranges[key] for key in seed["photos"]}


@functools.lru_cache(maxsize=4)
def _spreads(seed_json: str, objects_json: str) -> dict[str, Any]:
	seed, objects = json.loads(seed_json), json.loads(objects_json)
	twice = {
		name: all(read in seed["photos"][key].get("second_reads", {}) for reads in part.get("ends", [part.get("reads", {})]) for key, read in reads.items())
		for name, part in seed["parts"].items()
	}
	for photo in seed["photos"].values():
		photo["second_reads"] = {**photo["reads"], **photo.get("second_reads", {})}
	return {
		"lenses": lens_ranges(seed, objects),
		"parts": {name: {**item, "read_twice": twice[name]} for name, item in measure(seed, objects, seed["parts"], lens_range="controls").items()},
	}


def spreads(seed: dict[str, Any], objects: Objects) -> dict[str, Any]:
	"""The lenses that the controls allow, and how far every part of the seed can lie from its recorded place over them.

	The recorded place of a part with an ``object`` is that object's. A part is moved by the largest difference between two readers
	on any photograph that both read, and by at least one pixel; ``read_twice`` says whether both read it on every photograph.
	"""
	return copy.deepcopy(_spreads(json.dumps(seed), json.dumps(objects)))


SPREAD_COLUMNS = "Farthest from its place | With the readers' own points"


def describe_spreads() -> str:
	"""What a report has to say about the two columns that give ``worst`` and ``mixed``."""
	return (
		"The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all "
		"reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a "
		"part that was read once only feels the lenses."
	)


def describe_ranges(ranges: dict[str, dict[str, Any]]) -> str:
	"""What a report has to say about the lenses that were tried."""
	edges = [f"the {name} end of `{key}`" for key, item in ranges.items() for name, by in zip(("short", "long"), item["ended_by"]) if by == "edge"]
	return (
		"The focal lengths tried, in lengths of each photograph's long side: " + "; ".join(f"`{key}` {item['shortest']} to {item['longest']}" for key, item in ranges.items())
		+ f". A range ends where the residual of the controls has grown by {round(100 * (RESIDUAL_GROWTH - 1))} %"
		+ (f", but for {' and '.join(edges)}: there the controls allow every ordinary lens on that side and the range ends at {ORDINARY_LENSES[0]} or {ORDINARY_LENSES[1]}." if edges else ".")
	)

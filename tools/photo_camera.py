"""Find where a part above the playfield stands when only flat controls are known.

``photo_triangulate`` fits a photograph to controls at two or more known heights. A photograph with
controls on the board alone still fixes its camera when it is uncropped: the camera has square
pixels and its axis meets the picture's centre. This module recovers each camera that way, then
returns the point nearest to the sight lines of all photographs that show the part. Its distance from
the farthest line tells how well the photographs agree.

Lengths are in the board's own unit.
"""
from __future__ import annotations

import functools
from math import cos, hypot, sin, sqrt
from operator import mul
from typing import NamedTuple, Sequence

from photo_fit import _solve, fit

Vector = tuple[float, float, float]
MIN_CONTROLS = 6


class Camera(NamedTuple):
	centre: Vector
	rows: tuple[Vector, Vector, Vector]
	focal: float
	size: tuple[int, int]
	residual: float


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
	return sum(map(mul, a, b))


def _cross(a: Sequence[float], b: Sequence[float]) -> Vector:
	return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _unit(a: Sequence[float]) -> Vector:
	length = sqrt(_dot(a, a))
	return a[0] / length, a[1] / length, a[2] / length


def _turn(angles: Sequence[float], rows: Sequence[Vector]) -> tuple[Vector, ...]:
	"""Rows of a rotation after small turns about the camera's three axes."""
	(a, b, c), (x, y, z) = angles, rows
	y, z = tuple(cos(a) * p - sin(a) * q for p, q in zip(y, z)), tuple(sin(a) * p + cos(a) * q for p, q in zip(y, z))
	x, z = tuple(cos(b) * p + sin(b) * q for p, q in zip(x, z)), tuple(cos(b) * q - sin(b) * p for p, q in zip(x, z))
	x, y = tuple(cos(c) * p - sin(c) * q for p, q in zip(x, y)), tuple(sin(c) * p + cos(c) * q for p, q in zip(x, y))
	return x, y, z


def camera(pairs: Sequence[tuple[Sequence[float], Sequence[float]]], size: tuple[int, int]) -> Camera:
	"""Fit a camera to pairs of a pixel and the flat board point that it shows."""
	return _camera(tuple((tuple(pixel), tuple(point)) for pixel, point in pairs), tuple(size))._replace(size=size)


@functools.lru_cache(maxsize=1024)
def _camera(pairs: tuple[tuple[tuple[float, ...], tuple[float, ...]], ...], size: tuple[int, int]) -> Camera:
	"""``camera``, kept for the same pairs: a record measures every part against the same few photographs."""
	if len(pairs) < MIN_CONTROLS:
		raise ValueError(f"a camera needs at least {MIN_CONTROLS} controls")
	pixels = [(p[0] - size[0] / 2, p[1] - size[1] / 2) for p, _ in pairs]
	board = [(float(b[0]), float(b[1])) for _, b in pairs]
	middle = tuple(sum(b[axis] for b in board) / len(board) for axis in (0, 1))
	flat = [(x - middle[0], y - middle[1]) for x, y in board]
	extent = max(hypot(*b) for b in flat)
	h = fit([((x / extent * 1000, y / extent * 1000), p) for (x, y), p in zip(flat, pixels)])

	def start(focal: float) -> tuple[tuple[Vector, ...], list[float]]:
		first, second, offset = ((h[i] / focal, h[i + 3] / focal, h[i + 6]) for i in range(3))
		scale = 2 / (sqrt(_dot(first, first)) + sqrt(_dot(second, second)))
		one = _unit(first)
		two = _unit([b - _dot(one, second) * a for a, b in zip(one, second)])
		three = _cross(one, two)
		return tuple(zip(one, two, three)), [value * scale * extent for value in offset]

	def errors(rows: Sequence[Vector], shift: Sequence[float], focal: float) -> list[float]:
		out = []
		for (x, y), (u, v) in zip(flat, pixels):
			seen = [row[0] * x + row[1] * y + t for row, t in zip(rows, shift)]
			out += [focal * seen[0] / seen[2] - u, focal * seen[1] / seen[2] - v]
		return out

	def settle(focal: float) -> tuple[float, tuple[Vector, ...], list[float], float]:
		rows, shift = start(focal)
		damping, now = 1e-3, errors(rows, shift, focal)
		cost = _dot(now, now)
		for _ in range(200):
			def moved(step: Sequence[float]) -> tuple[tuple[Vector, ...], list[float], float]:
				return _turn(step[:3], rows), [t + s * extent for t, s in zip(shift, step[3:6])], focal * (1 + step[6])

			columns = []
			for index in range(7):
				step = [1e-6 if index == i else 0.0 for i in range(7)]
				columns.append([(b - a) / 1e-6 for a, b in zip(now, errors(*moved(step)))])
			normal = [[0.0] * 7 for _ in range(7)]
			for i in range(7):
				for j in range(i, 7):
					normal[i][j] = normal[j][i] = _dot(columns[i], columns[j])
			for index in range(7):
				normal[index][index] *= 1 + damping
			trial = moved(_solve(normal, [-_dot(column, now) for column in columns]))
			after = errors(*trial)
			if _dot(after, after) < cost:
				gain = cost - _dot(after, after)
				(rows, shift, focal), now, cost, damping = trial, after, _dot(after, after), damping / 10
				if gain < 1e-10 * (cost + 1e-12):
					break
			else:
				damping *= 10
				if damping > 1e12:
					break
		return cost, rows, shift, focal

	cost, rows, shift, focal = min((settle(max(size) * factor) for factor in (0.8, 1.2, 2.0)), key=lambda found: found[0])
	centre = [-sum(rows[i][axis] * shift[i] for i in range(3)) for axis in range(3)]
	return Camera((centre[0] + middle[0], centre[1] + middle[1], centre[2]), tuple(rows), focal, size, sqrt(cost / len(pairs)))


def sight(view: Camera, pixel: Sequence[float]) -> Vector:
	"""Direction from the camera to what the pixel shows."""
	local = ((pixel[0] - view.size[0] / 2) / view.focal, (pixel[1] - view.size[1] / 2) / view.focal, 1.0)
	return _unit([sum(view.rows[i][axis] * local[i] for i in range(3)) for axis in range(3)])


def locate(sights: Sequence[tuple[Camera, Sequence[float]]]) -> tuple[Vector, float]:
	"""Point nearest to all sight lines, its height counted upwards from the board, and its distance from the farthest line."""
	if len(sights) < 2:
		raise ValueError("a raised part needs at least two photographs")
	lines = [(view.centre, sight(view, pixel)) for view, pixel in sights]
	if max(_dot(across, across) for i, (_, a) in enumerate(lines) for _, b in lines[:i] for across in (_cross(a, b),)) < 1e-3:
		raise ValueError("the photographs look along nearly the same line")
	# Each line rejects movement across itself; the sum of those projections fixes the point.
	across = [[[(1.0 if i == j else 0.0) - d[i] * d[j] for j in range(3)] for i in range(3)] for _, d in lines]
	matrix = [[sum(m[i][j] for m in across) for j in range(3)] for i in range(3)]
	point = _solve(matrix, [sum(_dot(m[i], centre) for m, (centre, _) in zip(across, lines)) for i in range(3)])
	worst = 0.0
	for centre, direction in lines:
		reach = [p - c for p, c in zip(point, centre)]
		along = _dot(reach, direction)
		if along <= 0:
			raise ValueError("the sight lines meet behind a camera")
		worst = max(worst, sqrt(max(0.0, _dot(reach, reach) - along * along)))
	up = 1 if lines[0][0][2] > 0 else -1
	return (point[0], point[1], up * point[2]), worst

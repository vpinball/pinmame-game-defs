"""Map a perspective photograph of a flat playfield onto normalized table coordinates.

A photograph is fitted by a plane homography through control points whose table coordinates are
known. Leave-one-out errors show how well the remaining controls predict each one.
"""
from __future__ import annotations

from math import hypot
from operator import mul
from typing import Iterable, Sequence

Point = Sequence[float]
Pair = tuple[Point, Sequence["float | None"]]
PIXEL_SCALE = 1000.0


def _solve(matrix: list[list[float]], values: list[float]) -> list[float]:
	size = len(values)
	rows = [row[:] + [value] for row, value in zip(matrix, values)]
	for column in range(size):
		pivot = max(range(column, size), key=lambda index: abs(rows[index][column]))
		if abs(rows[pivot][column]) < 1e-12:
			raise ValueError("control points do not determine a homography")
		rows[column], rows[pivot] = rows[pivot], rows[column]
		for index in range(size):
			if index != column:
				factor = rows[index][column] / rows[column][column]
				rows[index] = [a - factor * b for a, b in zip(rows[index], rows[column])]
	return [rows[index][size] / rows[index][index] for index in range(size)]


def fit(pairs: Iterable[Pair]) -> tuple[float, ...]:
	"""Least-squares homography from pixels to table coordinates, with its last term fixed at 1.

	A control may know only one table coordinate, such as a corner of the board's front edge whose place along
	the edge is not known; the other is then None and constrains nothing.
	"""
	rows: list[tuple[list[float], float]] = []
	for (px, py), (x, y) in pairs:
		u, v = px / PIXEL_SCALE, py / PIXEL_SCALE
		if x is not None:
			rows.append(([u, v, 1.0, 0.0, 0.0, 0.0, -x * u, -x * v], x))
		if y is not None:
			rows.append(([0.0, 0.0, 0.0, u, v, 1.0, -y * u, -y * v], y))
	if len(rows) < 8:
		raise ValueError("a homography needs at least four control points")
	columns, values = list(zip(*(row for row, _ in rows))), [value for _, value in rows]
	normal = [[0.0] * 8 for _ in range(8)]
	for i in range(8):
		for j in range(i, 8):
			normal[i][j] = normal[j][i] = sum(map(mul, columns[i], columns[j]))
	return tuple(_solve(normal, [sum(map(mul, column, values)) for column in columns])) + (1.0,)


def apply(homography: Sequence[float], pixel: Point) -> tuple[float, float]:
	u, v = pixel[0] / PIXEL_SCALE, pixel[1] / PIXEL_SCALE
	a, b, c, d, e, f, g, h, i = homography
	scale = g * u + h * v + i
	return (a * u + b * v + c) / scale, (d * u + e * v + f) / scale


def distance(first: Point, second: Point) -> float:
	return hypot(first[0] - second[0], first[1] - second[1])


def miss(point: Point, known: Sequence[float | None]) -> float:
	"""Distance between a point and a control, over the coordinates the control knows."""
	return hypot(*(value - expected for value, expected in zip(point, known) if expected is not None))


def leave_one_out(pairs: Sequence[Pair]) -> list[float]:
	"""Distance between each control and where the other controls put it."""
	return [miss(apply(fit(pairs[:index] + pairs[index + 1:]), pixel), known) for index, (pixel, known) in enumerate(pairs)]


def inside(point: Point, polygon: Sequence[Point]) -> bool:
	"""Whether a point lies in a polygon given by its corners in order."""
	x, y = point
	result = False
	for (ax, ay), (bx, by) in zip(polygon, [*polygon[1:], polygon[0]]):
		if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
			result = not result
	return result


def convex_hull(points: Iterable[Point]) -> list[Point]:
	"""Corners of the smallest convex outline around the points, in order."""
	ordered = sorted({(x, y) for x, y in points})

	def half(sequence: Sequence[Point]) -> list[Point]:
		kept: list[Point] = []
		for x, y in sequence:
			while len(kept) > 1 and (kept[-1][0] - kept[-2][0]) * (y - kept[-2][1]) <= (kept[-1][1] - kept[-2][1]) * (x - kept[-2][0]):
				kept.pop()
			kept.append((x, y))
		return kept[:-1]

	return half(ordered) + half(ordered[::-1])


def position_on_segment(point: Point, first: Point, last: Point) -> tuple[float, float]:
	"""Position along a segment (0 at its first end, 1 at its last) and the distance from its line."""
	dx, dy = last[0] - first[0], last[1] - first[1]
	length = hypot(dx, dy)
	px, py = point[0] - first[0], point[1] - first[1]
	return (px * dx + py * dy) / length ** 2, abs(px * dy - py * dx) / length

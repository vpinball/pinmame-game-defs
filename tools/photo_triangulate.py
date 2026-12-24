"""Locate raised parts by triangulating them across photographs of a playfield.

A homography fits one flat plane, so it cannot place a bulb that stands above the playfield. A
photograph whose artwork is read at two or more known heights fixes the full projection instead: the
eleven-parameter direct linear transform from table coordinates and height to pixels. Two photographs
taken from different places then intersect at the part.

A seed records ``points`` (table x, y and height z in table units, for every artwork feature and
raised part used as a control) and ``photographs`` (each with its SHA-256, pixel size, the ``reads``
of those points and the reads of the ``targets``). ``measure`` fits every photograph, leaves each
control out in turn and predicts it at its own height, triangulates each target and says whether the
controls of every photograph that shows it enclose it in all three dimensions.
"""

from __future__ import annotations

import math
from itertools import combinations
from typing import Any

from photo_fit import _solve

FORMAT = "pinmame-photo-triangulation"
# Eleven unknowns need six points; fewer than this leaves nothing to check the fit with.
MIN_CONTROLS = 10

Vector = list[float]


def _least_squares(rows: list[Vector], values: Vector) -> Vector:
	size = len(rows[0])
	normal = [[sum(row[i] * row[j] for row in rows) for j in range(size)] for i in range(size)]
	return _solve(normal, [sum(row[i] * value for row, value in zip(rows, values)) for i in range(size)])


def _spread(points: list[Vector]) -> tuple[Vector, float]:
	axes = len(points[0])
	centre = [sum(p[i] for p in points) / len(points) for i in range(axes)]
	return centre, max(max(abs(p[i] - centre[i]) for i in range(axes)) for p in points)


def fit(points: dict[str, Vector], reads: dict[str, Vector]) -> dict[str, Any]:
	"""Fit one photograph's projection, solved on centred and scaled coordinates."""
	names = sorted(reads)
	if len(names) < MIN_CONTROLS:
		raise ValueError(f"a photograph needs at least {MIN_CONTROLS} controls, not {len(names)}")
	world, pixel = _spread([points[n] for n in names]), _spread([reads[n] for n in names])
	rows, values = [], []
	for name in names:
		x, y, z = ((a - c) / world[1] for a, c in zip(points[name], world[0]))
		u, v = ((a - c) / pixel[1] for a, c in zip(reads[name], pixel[0]))
		rows += [
			[x, y, z, 1.0, 0.0, 0.0, 0.0, 0.0, -u * x, -u * y, -u * z],
			[0.0, 0.0, 0.0, 0.0, x, y, z, 1.0, -v * x, -v * y, -v * z],
		]
		values += [u, v]
	return {"world": world, "pixel": pixel, "p": _least_squares(rows, values)}


def _ray(projection: dict[str, Any], pixel: Vector) -> tuple[list[Vector], Vector]:
	"""Return the two planes, in table coordinates, that a pixel's line of sight lies on."""
	p, (centre, scale) = projection["p"], projection["world"]
	u, v = ((a - c) / projection["pixel"][1] for a, c in zip(pixel, projection["pixel"][0]))
	planes, values = [], []
	for offset, value in ((0, u), (4, v)):
		plane = [(p[offset + i] - value * p[8 + i]) / scale for i in range(3)]
		planes.append(plane)
		values.append(value - p[offset + 3] + sum(a * c for a, c in zip(plane, centre)))
	return planes, values


def project(projection: dict[str, Any], point: Vector) -> Vector:
	"""The pixel at which a photograph shows a table point."""
	p, (centre, scale) = projection["p"], projection["world"]
	x, y, z = ((a - c) / scale for a, c in zip(point, centre))
	depth = p[8] * x + p[9] * y + p[10] * z + 1
	(cu, cv), size = projection["pixel"]
	return [
		(p[0] * x + p[1] * y + p[2] * z + p[3]) / depth * size + cu,
		(p[4] * x + p[5] * y + p[6] * z + p[7]) / depth * size + cv,
	]


def at_height(projection: dict[str, Any], pixel: Vector, height: float) -> Vector:
	"""Table x and y where a pixel's line of sight crosses a known height."""
	planes, values = _ray(projection, pixel)
	return _solve([plane[:2] for plane in planes], [value - plane[2] * height for plane, value in zip(planes, values)])


def triangulate(sights: list[tuple[dict[str, Any], Vector]]) -> Vector:
	"""Least-squares meeting point of one part's lines of sight from at least two photographs."""
	if len(sights) < 2:
		raise ValueError("a triangulated part needs at least two photographs")
	rows, values = [], []
	for projection, pixel in sights:
		planes, offsets = _ray(projection, pixel)
		for plane, offset in zip(planes, offsets):
			norm = math.sqrt(sum(a * a for a in plane))
			rows.append([a / norm for a in plane])
			values.append(offset / norm)
	origin = sights[0][0]["world"][0]
	shifted = [value - sum(a * c for a, c in zip(row, origin)) for row, value in zip(rows, values)]
	return [a + c for a, c in zip(_least_squares(rows, shifted), origin)]


def _cross(a: Vector, b: Vector, c: Vector) -> Vector:
	"""Normal of the plane through three points."""
	u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
	return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def _norm(vector: Vector) -> float:
	return math.sqrt(sum(a * a for a in vector))


def _dot(normal: Vector, origin: Vector, point: Vector) -> float:
	return sum(n * (q - p) for n, p, q in zip(normal, origin, point))


def enclosed(point: Vector, controls: list[Vector]) -> bool:
	"""Whether a point lies in the solid hull of the controls: no face of the hull separates them."""
	centre, scale = _spread(controls)
	cloud = [[(a - c) / scale for a, c in zip(p, centre)] for p in controls]
	target = [(a - c) / scale for a, c in zip(point, centre)]
	# Flat controls enclose nothing: some four of them must span a real volume.
	first = max(cloud, key=lambda q: math.dist(q, cloud[0]))
	second = max(cloud, key=lambda q: _norm(_cross(cloud[0], first, q)))
	normal = _cross(cloud[0], first, second)
	if _norm(normal) < 1e-6 or max(abs(_dot(normal, cloud[0], q)) for q in cloud) / _norm(normal) < 1e-6:
		return False
	for a, b, c in combinations(cloud, 3):
		normal = _cross(a, b, c)
		length = _norm(normal)
		if length < 1e-12:
			continue
		sides = [_dot(normal, a, other) / length for other in cloud]
		side = _dot(normal, a, target) / length
		if (max(sides) <= 1e-7 and side > 1e-7) or (min(sides) >= -1e-7 and side < -1e-7):
			return False
	return True


def measure(seed: dict[str, Any]) -> dict[str, Any]:
	"""Fit every photograph, check it against its own controls and triangulate the targets."""
	if seed["format"] != FORMAT:
		raise ValueError(f"unexpected photo triangulation format: {seed['format']}")
	points, (width, depth) = seed["points"], seed["bounds"]
	fits, checks = {}, {}
	for name, photograph in seed["photographs"].items():
		reads = photograph["reads"]
		fits[name] = fit(points, reads)
		checks[name] = {}
		for control in reads:
			held_out = fit(points, {k: v for k, v in reads.items() if k != control})
			x, y = at_height(held_out, reads[control], points[control][2])
			checks[name][control] = math.hypot((x - points[control][0]) / width, (y - points[control][1]) / depth)
	targets = {}
	for target in seed["targets"]:
		seen = [name for name, photograph in seed["photographs"].items() if target in photograph["targets"]]
		x, y, z = triangulate([(fits[name], seed["photographs"][name]["targets"][target]) for name in seen])
		position = (x / width, y / depth)
		targets[target] = {
			"position": [round(position[0], 6), round(position[1], 6)],
			"height": round(z, 1),
			"photographs": seen,
			"pixel_error": {
				name: round(math.dist(project(fits[name], [x, y, z]), seed["photographs"][name]["targets"][target]), 1)
				for name in seen
			},
			"enclosed": all(
				enclosed([x, y, z], [points[c] for c in seed["photographs"][name]["reads"]])
				for name in seen
			),
		}
	return {
		"leave_one_out": {
			name: {"rms": math.sqrt(sum(d * d for d in values.values()) / len(values)), "max": max(values.values()), "controls": values}
			for name, values in checks.items()
		},
		"targets": targets,
	}

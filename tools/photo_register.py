"""Measure playfield positions on physical photographs through registered homographies.

A register seed (``tools/seeds/<manufacturer>/<machine>-photo-register.json``) records, for each
photograph, its SHA-256 and pixel size, the controls that tie it to the playfield frame and every
point an independent reader measured on it. A control is a crisp part (a lane slot, a flipper shaft,
a bumper cut-out) with either the playfield coordinate of the same part's table object or the name of
a point already measured on an earlier page. A flat playfield seen from any angle maps to the frame by
a homography, which ``evaluate`` fits by least squares over the page's controls, so a test can recompute
every measurement from the seed alone.

``positions`` names, for each measured part, the read that places it and the independent checks that
must land within the seed's limit: a read of the same part on another photograph, a table object's
coordinate, or, for a socket seen only by its barrel, that barrel shifted by the mean barrel-to-part
offset of the sockets named in ``like``. A position without a passing check is an error, so a seed
cannot carry an unconfirmed one.
"""

from __future__ import annotations

import math
from typing import Any

FORMAT = "pinmame-photo-register"
MIN_CONTROLS = 6

Point = tuple[float, float]
Matrix = list[list[float]]


def _solve(matrix: Matrix, values: list[float]) -> list[float]:
	size = len(values)
	rows = [list(row) + [value] for row, value in zip(matrix, values)]
	for col in range(size):
		pivot = max(range(col, size), key=lambda row: abs(rows[row][col]))
		rows[col], rows[pivot] = rows[pivot], rows[col]
		if abs(rows[col][col]) < 1e-12:
			raise ValueError("degenerate photo register: the controls do not fix a homography")
		for row in range(size):
			if row != col:
				factor = rows[row][col] / rows[col][col]
				rows[row] = [a - factor * b for a, b in zip(rows[row], rows[col])]
	return [rows[i][size] / rows[i][i] for i in range(size)]


def _normalizer(points: list[Point]) -> tuple[float, float, float]:
	cx = sum(p[0] for p in points) / len(points)
	cy = sum(p[1] for p in points) / len(points)
	return cx, cy, math.sqrt(2) * len(points) / sum(math.hypot(p[0] - cx, p[1] - cy) for p in points)


def homography(pairs: list[tuple[Point, Point]]) -> dict[str, Any]:
	"""Least-squares homography from (pixel, playfield) pairs, solved on centred and scaled points."""
	source, target = _normalizer([p for p, _ in pairs]), _normalizer([q for _, q in pairs])
	rows: Matrix = []
	values: list[float] = []
	for (px, py), (qx, qy) in pairs:
		x, y = (px - source[0]) * source[2], (py - source[1]) * source[2]
		u, v = (qx - target[0]) * target[2], (qy - target[1]) * target[2]
		rows += [[x, y, 1.0, 0.0, 0.0, 0.0, -u * x, -u * y], [0.0, 0.0, 0.0, x, y, 1.0, -v * x, -v * y]]
		values += [u, v]
	normal = [[sum(row[i] * row[j] for row in rows) for j in range(8)] for i in range(8)]
	return {"source": source, "target": target, "h": _solve(normal, [sum(row[i] * value for row, value in zip(rows, values)) for i in range(8)])}


def project(transform: dict[str, Any], pixel: Point) -> Point:
	(sx, sy, ss), (tx, ty, ts), h = transform["source"], transform["target"], transform["h"]
	x, y = (pixel[0] - sx) * ss, (pixel[1] - sy) * ss
	w = h[6] * x + h[7] * y + 1.0
	return (h[0] * x + h[1] * y + h[2]) / w / ts + tx, (h[3] * x + h[4] * y + h[5]) / w / ts + ty


def distance(p: Point, q: Point) -> float:
	return math.hypot(p[0] - q[0], p[1] - q[1])


def outside_hull(point: Point, controls: list[Point]) -> float:
	"""The distance from a point to the convex hull of a page's controls, 0 inside it."""
	ordered = sorted(set(controls))

	def half(points: list[Point]) -> list[Point]:
		chain: list[Point] = []
		for p in points:
			while len(chain) > 1 and (chain[-1][0] - chain[-2][0]) * (p[1] - chain[-2][1]) <= (chain[-1][1] - chain[-2][1]) * (p[0] - chain[-2][0]):
				chain.pop()
			chain.append(p)
		return chain[:-1]

	corners = half(ordered) + half(ordered[::-1])
	inside, nearest = True, math.inf
	for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
		dx, dy = bx - ax, by - ay
		inside = inside and dx * (point[1] - ay) - dy * (point[0] - ax) >= 0
		along = min(max(((point[0] - ax) * dx + (point[1] - ay) * dy) / (dx * dx + dy * dy), 0.0), 1.0)
		nearest = min(nearest, math.hypot(point[0] - ax - along * dx, point[1] - ay - along * dy))
	return 0.0 if inside else nearest


def beyond_controls(result: dict[str, Any], page: str, read: str) -> float:
	"""How far a read lies outside its page's controls, 0 when inside or no farther out than the page's own largest residual."""
	beyond = outside_hull(result["points"][page][read], result["controls"][page])
	return beyond if beyond > result["fit_errors"][page] else 0.0


def require_independent(seed: dict[str, Any], name: str) -> None:
	"""Raise when a check of ``name`` rests on the measurement it is meant to confirm."""
	item = seed["positions"][name]

	def photograph(page: str) -> str:
		return seed["pages"][page]["image"]["sha256"]

	def pixel(page: str, read: str) -> tuple[Any, ...]:
		x, y = seed["pages"][page]["reads"][read]["pixel"]
		return photograph(page), float(x), float(y)

	def basis(page: str) -> set[Any]:
		"""Every table object and every read that a page's fit rests on, through all the pages its controls come from."""
		found: set[Any] = set()
		for control in seed["pages"][page]["controls"]:
			found |= {control["object"]} if "object" in control else {pixel(control["page"], control["read"])} | basis(control["page"])
		return found

	measured, rests_on = pixel(item["page"], item["read"]), basis(item["page"])
	for check in item["checks"]:
		if "object" in check:
			circular = check["object"] in rests_on
		else:
			seen = pixel(check["page"], check["read"])
			circular = photograph(check["page"]) == photograph(item["page"]) or seen in rests_on or measured in basis(check["page"])
			for other, read in check.get("like", {}).items():
				reference = seed["positions"][other]
				circular = circular or other == name or pixel(reference["page"], reference["read"]) == measured or measured in basis(reference["page"]) or pixel(check["page"], read) == seen
		if circular:
			raise ValueError(f"{name}: its check {check} is not independent, so it cannot confirm the measurement")


def evaluate(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Fit every page and measure every position; ``objects`` holds the table objects' normalized points.

	Returns ``{"pages": ..., "positions": ...}`` with every read's ``points``, every page's ``controls`` on the
	playfield and its largest residual in ``fit_errors``. Raises when a page has too few controls, or a position has no check, one that rests on
	the measurement itself, one read outside the convex hull of its page's controls by more than the page's
	largest residual, or one beyond the limit.
	"""
	if seed.get("format") != FORMAT:
		raise ValueError("not a photo register seed")
	limit = seed["limit"]
	points: dict[str, dict[str, Point]] = {}
	enclosing: dict[str, list[Point]] = {}
	fit_errors: dict[str, float] = {}
	result: dict[str, Any] = {"limit": limit, "pages": {}, "positions": {}, "points": points, "controls": enclosing, "fit_errors": fit_errors}
	for key in seed["page_order"]:
		page = seed["pages"][key]
		pairs = []
		for control in page["controls"]:
			if "object" in control:
				target = objects[control["object"]]
			else:
				target = points[control["page"]][control["read"]]
			pairs.append((tuple(control["pixel"]), target))
		if len(pairs) < MIN_CONTROLS:
			raise ValueError(f"{key}: a photo register needs at least {MIN_CONTROLS} controls")
		enclosing[key] = [target for _, target in pairs]
		transform = homography(pairs)
		residuals = [distance(project(transform, pixel), target) for pixel, target in pairs]
		fit_errors[key] = max(residuals)
		left_out = [distance(project(homography(pairs[:i] + pairs[i + 1:]), pixel), target) for i, (pixel, target) in enumerate(pairs)]
		points[key] = {name: project(transform, tuple(read["pixel"])) for name, read in page["reads"].items()}
		result["pages"][key] = {"controls": len(pairs), "residual_max": round(max(residuals), 4), "leave_one_out_max": round(max(left_out), 4)}
	placed = {name: points[item["page"]][item["read"]] for name, item in seed["positions"].items()}
	for name, item in seed["positions"].items():
		offsets = []
		require_independent(seed, name)
		photographed = [check for check in item["checks"] if "page" in check]
		for page, read in [(item["page"], item["read"]), *((check["page"], read) for check in photographed for read in (check["read"], *check.get("like", {}).values()))]:
			beyond = beyond_controls(result, page, read)
			if beyond:
				raise ValueError(f"{name}: read {beyond:.3f} beyond the controls of {page}")
		for check in item["checks"]:
			if "object" in check:
				seen = objects[check["object"]]
			else:
				seen = points[check["page"]][check["read"]]
				if "like" in check:
					shifts = [(points[check["page"]][read], placed[other]) for other, read in check["like"].items()]
					seen = tuple(seen[axis] - sum(a[axis] - b[axis] for a, b in shifts) / len(shifts) for axis in (0, 1))
			offsets.append(round(distance(placed[name], seen), 4))
		if not offsets or max(offsets) > limit:
			raise ValueError(f"{name}: its checks {offsets} do not confirm the measurement within {limit}")
		result["positions"][name] = {
			"x": round(placed[name][0], 3), "y": round(placed[name][1], 3), "page": item["page"], "read": item["read"], "check_offsets": offsets,
		}
	return result

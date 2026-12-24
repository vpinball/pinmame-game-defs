"""Measure playfield positions on a flat scan and on photographs registered to it by homographies.

A register seed (``tools/seeds/<manufacturer>/<machine>-photo-register.json``) records, for each
image, its SHA-256 and pixel size and every point an independent reader measured on it. A page is one
of two kinds:

- ``"frame": "table"``: a flat scan of the bare playfield that the retained table uses as its own
  playfield picture, so a pixel divided by the image size is a table coordinate. Nothing is fitted, and
  nothing on the page is extrapolated. Without a table, a flat scan of the whole bare board defines the
  frame itself.
- a photograph with ``controls``: crisp parts (a drilled hole, a lane slot, a corner of the artwork),
  each with the coordinate of the same part's table object or of the same part's read on a scan page. A
  flat playfield seen from any angle maps to the frame by a homography, which is fitted by least squares.

``positions`` names, for each measured part, the read that places it and its ``checks``: a read of the
same part on another image, a table object, or, for a socket seen only by its barrel, that barrel shifted
by the mean barrel-to-part offset of the sockets named in ``like``. Every check must land within the
seed's limit. A photograph's fit leaves out, for each position, every control within ``HOLD_OUT`` of it,
so no check can rest on a calibration point at the part it confirms, whatever that point is called.

A point outside the convex hull of its page's remaining controls is extrapolated. Each position reports
whether it is ``enclosed``: measured on a scan or inside the hull, and confirmed by at least one
photograph inside its hull. A table object never encloses a position, because its author may have placed
it over the same scan.

``open_holes`` is an optional census of the drilled holes a reader found on the bare wood. Each entry
names the position that fills the hole, which must lie within the limit of it, or the ``part`` that
does, so an unexplained hole cannot be passed over.
"""

from __future__ import annotations

import math
import re
from typing import Any

FORMAT = "pinmame-playfield-register"
MIN_CONTROLS = 6
# Controls nearer than this to a position belong to the same part and take no share in measuring or checking it.
HOLD_OUT = 0.02

Point = tuple[float, float]
Matrix = list[list[float]]


def _solve(matrix: Matrix, values: list[float]) -> list[float]:
	size = len(values)
	rows = [list(row) + [value] for row, value in zip(matrix, values)]
	for col in range(size):
		pivot = max(range(col, size), key=lambda row: abs(rows[row][col]))
		rows[col], rows[pivot] = rows[pivot], rows[col]
		if abs(rows[col][col]) < 1e-12:
			raise ValueError("degenerate playfield register: the controls do not fix a homography")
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


def hull(points: list[Point]) -> list[Point]:
	ordered = sorted(set(points))

	def chain(items: list[Point]) -> list[Point]:
		out: list[Point] = []
		for c in items:
			while len(out) > 1 and (out[-1][0] - out[-2][0]) * (c[1] - out[-2][1]) <= (out[-1][1] - out[-2][1]) * (c[0] - out[-2][0]):
				out.pop()
			out.append(c)
		return out[:-1]

	return chain(ordered) + chain(ordered[::-1])


def inside(point: Point, corners: list[Point]) -> bool:
	return all((b[0] - a[0]) * (point[1] - a[1]) >= (b[1] - a[1]) * (point[0] - a[0]) for a, b in zip(corners, corners[1:] + corners[:1]))


def _pairs(seed: dict[str, Any], key: str, objects: dict[str, Point]) -> list[tuple[Point, Point]]:
	pairs = []
	for control in seed["pages"][key]["controls"]:
		if "object" in control:
			target = objects[control["object"]]
		else:
			scan = seed["pages"][control["page"]]
			if scan.get("frame") != "table":
				raise ValueError(f"{key}: a control may only be tied to a scan page, not to {control['page']}")
			target = _on_scan(scan, control["read"])
		pairs.append((tuple(control["pixel"]), target))
	return pairs


def _on_scan(page: dict[str, Any], read: str) -> Point:
	(x, y), (width, height) = page["reads"][read]["pixel"], (page["image"]["width"], page["image"]["height"])
	return x / width, y / height


def _locate(seed: dict[str, Any], pairs: dict[str, list[tuple[Point, Point]]], key: str, reads: list[str], away_from: Point) -> tuple[list[Point], bool]:
	"""The frame points of ``reads`` on page ``key``, and whether the first is enclosed, with controls at ``away_from`` held out."""
	page = seed["pages"][key]
	if page.get("frame") == "table":
		return [_on_scan(page, read) for read in reads], True
	kept = [pair for pair in pairs[key] if distance(pair[1], away_from) >= HOLD_OUT]
	if len(kept) < MIN_CONTROLS:
		raise ValueError(f"{key}: a playfield register needs at least {MIN_CONTROLS} controls")
	transform = homography(kept)
	pixels = [tuple(page["reads"][read]["pixel"]) for read in reads]
	return [project(transform, pixel) for pixel in pixels], inside(pixels[0], hull([pixel for pixel, _ in kept]))


def evaluate(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Fit every page and measure every position; ``objects`` holds the table objects' normalized points.

	Returns ``{"pages": ..., "positions": ...}``. Raises when a page has too few controls or a position
	has no check on another page, one that leads back to the measurement, or one beyond the seed's limit.
	"""
	if seed.get("format") != FORMAT:
		raise ValueError("not a playfield register seed")
	limit = seed["limit"]
	result: dict[str, Any] = {"limit": limit, "pages": {}, "positions": {}}
	pairs: dict[str, list[tuple[Point, Point]]] = {}
	for key, page in seed["pages"].items():
		# One spelling per digest, so that two pages of one image are recognized as such.
		if not re.fullmatch(r"[0-9a-f]{64}", page["image"]["sha256"]):
			raise ValueError(f"{key}: the image digest is not a lower-case SHA-256")
		if page.get("frame") == "table":
			result["pages"][key] = {"controls": 0}
			continue
		pairs[key] = _pairs(seed, key, objects)
		if len(pairs[key]) < MIN_CONTROLS:
			raise ValueError(f"{key}: a playfield register needs at least {MIN_CONTROLS} controls")
		transform = homography(pairs[key])
		residuals = [distance(project(transform, pixel), target) for pixel, target in pairs[key]]
		left_out = [distance(project(homography(pairs[key][:i] + pairs[key][i + 1:]), pixel), target) for i, (pixel, target) in enumerate(pairs[key])]
		result["pages"][key] = {"controls": len(pairs[key]), "residual_max": round(max(residuals), 4), "leave_one_out_max": round(max(left_out), 4)}
	placed: dict[str, Point] = {}
	measured_inside: dict[str, bool] = {}
	for name, item in seed["positions"].items():
		(rough,), _ = _locate(seed, pairs, item["page"], [item["read"]], (9.0, 9.0))
		(placed[name],), measured_inside[name] = _locate(seed, pairs, item["page"], [item["read"]], rough)
	for name, item in seed["positions"].items():
		here = placed[name]
		checks = []
		for check in item["checks"]:
			if "object" in check:
				checks.append({"object": check["object"], "offset": round(distance(here, objects[check["object"]]), 4)})
				continue
			like = list(check.get("like", {}).items())
			reads = seed["pages"][check["page"]]["reads"]
			if seed["pages"][check["page"]]["image"]["sha256"] == seed["pages"][item["page"]]["image"]["sha256"]:
				raise ValueError(f"{name}: its check {check} is not independent of the measurement")
			(seen, *others), enclosed = _locate(seed, pairs, check["page"], [check["read"], *(read for _, read in like)], here)
			for (other, read), point in zip(like, others):
				if distance(placed[other], here) < HOLD_OUT or distance(point, seen) < HOLD_OUT or reads[read]["pixel"] == reads[check["read"]]["pixel"]:
					raise ValueError(f"{name}: its check {check} is not independent of the measurement")
			if like:
				seen = tuple(seen[axis] - sum(point[axis] - placed[other][axis] for (other, _), point in zip(like, others)) / len(like) for axis in (0, 1))
			checks.append({"page": check["page"], "offset": round(distance(here, seen), 4), "enclosed": enclosed})
		offsets = [check["offset"] for check in checks]
		if not any("page" in check for check in checks) or max(offsets) > limit:
			raise ValueError(f"{name}: its checks {offsets} do not confirm the measurement within {limit}")
		result["positions"][name] = {
			"x": round(here[0], 3), "y": round(here[1], 3), "page": item["page"], "read": item["read"], "checks": checks,
			"enclosed": measured_inside[name] and any(check.get("enclosed", False) for check in checks),
		}
	if "open_holes" in seed:
		result["open_holes"] = []
		for hole in seed["open_holes"]:
			page = seed["pages"][hole["page"]]
			seen = (hole["pixel"][0] / page["image"]["width"], hole["pixel"][1] / page["image"]["height"]) if page.get("frame") == "table" else project(homography(pairs[hole["page"]]), tuple(hole["pixel"]))
			entry = {"page": hole["page"], "x": round(seen[0], 3), "y": round(seen[1], 3)}
			if "position" in hole:
				offset = distance(seen, placed[hole["position"]])
				if offset > limit:
					raise ValueError(f"{hole['position']}: the open hole at {hole['pixel']} on {hole['page']} lies {offset:.4f} from it")
				entry.update(position=hole["position"], offset=round(offset, 4))
			else:
				entry["part"] = hole["part"]
			result["open_holes"].append(entry)
	return result

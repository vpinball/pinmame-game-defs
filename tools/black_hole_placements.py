"""Measure and check Black Hole's placements on photographs of its two boards.

The seed ``tools/seeds/gottlieb/black-hole-1981-photos.json`` holds, for each picture, its SHA-256 and the
pixel of every point read on it, each under a name shared by all pictures that show the same point. This
module turns those readings into table positions and compares them:

- The upper board is the table frame: its scan has the table's own bounds.
- The lower board is a second, sloping plane under the window. Its scan carries its own frame, which four
  photographs taken through the window place in the table (``lower_plane``). Every lower position is that
  plane point seen square to the upper playfield.
- The points of the apron, which the scan does not show, are measured on one photograph.

A photograph is fitted by a homography through every named point whose position is known. The point under
check never takes part in the fit that judges it and is compared with a position that did not come from
that photograph. Whether it is checked or measured, it has to lie inside the area its controls enclose. A
measured point can control another picture only because it has met that rule itself. A control that knows
one coordinate, such as the board's front edge, bounds that area only where the picture puts its other
coordinate between those of the controls that know both.
"""
from __future__ import annotations

from math import cos, hypot, radians, sin
from typing import Any

from drawing_callouts import apply as drawing_apply, fit as drawing_fit
from photo_fit import apply, convex_hull, distance, fit, inside, miss

FORMAT = "pinmame-black-hole-placements"
Point = tuple[float, float]


def along(ends: Any, share: float = 0.5) -> Point:
	first, last = ends
	return first[0] + share * (last[0] - first[0]), first[1] + share * (last[1] - first[1])


class Placements:
	def __init__(self, seed: dict[str, Any], table_points: dict[str, tuple[float, float]], bounds: tuple[float, float]) -> None:
		if seed.get("format") != FORMAT or seed.get("version") != 1:
			raise ValueError("not a Black Hole placement seed")
		self.seed, self.limits, self.width, self.height = seed, seed["limits"], *bounds
		self.table = {name: (x / self.width, y / self.height) for name, (x, y) in table_points.items()}
		self.views = seed["views"]
		self.home: dict[str, Any] = {name: tuple(point) for name, point in seed["known_edges"].items()}
		for name, item in seed["table_points"].items():
			self.home[name] = self.table[item]
		for board, view in seed["boards"].items():
			place = self.upper_board if view == "upper" else self.lower_board
			size = self.views[board]["image"]["pixels"]
			for name, pixel in self.views[board]["points"].items():
				if name in self.home:
					raise ValueError(f"{name} has two positions")
				self.home[name] = tuple(place(end, size) for end in pixel) if isinstance(pixel[0], list) else place(pixel, size)
		self.source = {name: board for board in seed["boards"] for name in self.views[board]["points"]}
		for view, names in seed["measured"].items():
			known = [name for name in self.controls(view)]
			for name in names:
				if name in self.home:
					raise ValueError(f"{name} is measured although its position is known")
			mapping = self.mapping(view, known)
			outline = self.outline(view, known, mapping)
			for name in names:
				pixel = self.views[view]["points"][name]
				point = along([apply(mapping, end) for end in pixel]) if isinstance(pixel[0], list) else apply(mapping, pixel)
				if not inside(point, outline):
					raise ValueError(f"{view}: {name} is measured outside the points that control it")
				self.home[name] = tuple(apply(mapping, end) for end in pixel) if isinstance(pixel[0], list) else apply(mapping, pixel)
				self.source[name] = view

	def upper_board(self, pixel: Any, size: Any) -> Point:
		return pixel[0] / size[0], pixel[1] / size[1]

	def lower_point(self, pixel: Any) -> tuple[float, float, float]:
		"""Table units of a pixel of the lower board's scan; the third is its height below the upper board."""
		plane = self.seed["lower_plane"]
		x, y, depth = plane["origin"]
		slope = radians(plane["slope_degrees"])
		return x + plane["scale"] * pixel[0], y + plane["scale"] * cos(slope) * pixel[1], depth + plane["scale"] * sin(slope) * pixel[1]

	def lower_board(self, pixel: Any, size: Any) -> Point:
		x, y, _ = self.lower_point(pixel)
		return x / self.width, y / self.height

	def controls(self, view: str, without: str | None = None) -> list[str]:
		excluded = {without, *self.views[view].get("not_controls", {})}
		return [name for name in self.views[view]["points"] if name in self.home and name not in excluded and self.source.get(name) != view]

	def pair(self, view: str, name: str) -> tuple[Any, Any]:
		pixel, home = self.views[view]["points"][name], self.home[name]
		if isinstance(pixel[0], list):
			pixel = along(pixel)
		if isinstance(home[0], tuple):
			home = along(home)
		return tuple(pixel), home

	def mapping(self, view: str, names: list[str]) -> tuple[float, ...]:
		return fit([self.pair(view, name) for name in names])

	def outline(self, view: str, names: list[str], mapping: tuple[float, ...]) -> list[Point]:
		"""Corners of the area the controls enclose."""
		pairs = [self.pair(view, name) for name in names]
		corners = [home for _, home in pairs if None not in home]
		spans = [(min(values), max(values)) for values in zip(*corners)]
		for pixel, home in pairs:
			if None in home:
				free = home.index(None)
				value = apply(mapping, pixel)[free]
				if spans[free][0] <= value <= spans[free][1]:
					corners.append((value, home[1]) if free == 0 else (home[0], value))
		return convex_hull(corners)

	def seen(self, view: str, name: str, share: float = 0.5) -> Point:
		"""Where a photograph shows a point, by the fit of its other points; refuses an extrapolation."""
		names = self.controls(view, name)
		mapping = self.mapping(view, names)
		pixel, home = self.views[view]["points"][name], self.home.get(name)
		if isinstance(pixel[0], list):
			ends = [apply(mapping, end) for end in pixel]
			if home and isinstance(home[0], tuple) and sum(map(distance, ends, home)) > sum(map(distance, ends[::-1], home)):
				ends.reverse()
			point = along(ends, share)
		else:
			point = apply(mapping, pixel)
		if not inside(point, self.outline(view, names, mapping)):
			raise ValueError(f"{view}: {name} lies outside the points that control it")
		return point

	def control_errors(self, view: str) -> dict[str, float]:
		errors = {}
		for name in self.controls(view):
			pixel, home = self.pair(view, name)
			errors[name] = miss(apply(self.mapping(view, self.controls(view, name)), pixel), home)
		return errors

	def check_controls(self) -> dict[str, dict[str, Any]]:
		result = {}
		for view, item in self.views.items():
			if view in self.seed["boards"]:
				continue
			errors, limit = self.control_errors(view), self.limits[item["kind"]]
			worst = max(errors, key=errors.__getitem__)
			if errors[worst] > limit:
				raise ValueError(f"{view}: control {worst} misses its position by {errors[worst]:.4f}, more than {limit}")
			result[view] = {"controls": len(errors), "limit": limit, "worst_control": worst, "worst_error": round(errors[worst], 4)}
		return result

	def place(self, identifier: str) -> dict[str, Any]:
		row = self.seed["places"][identifier]
		share = row.get("share", 0.5)
		if "table" in row:
			position, origin = self.table[row["table"]], f"table object {row['table']}"
		else:
			home = self.home[row["point"]]
			if None in home:
				raise ValueError(f"{identifier}: {row['point']} is not a point")
			position = along(home, share) if isinstance(home[0], tuple) else home
			origin = self.source.get(row["point"]) or f"table object {self.seed['table_points'][row['point']]}"
		checks = {}
		for check in row.get("photos", []):
			view, name = check if isinstance(check, list) else (check, row["point"])
			if view in self.seed["boards"] or view == origin:
				raise ValueError(f"{identifier}: {view} cannot check a position it supplied")
			checks[view] = round(distance(position, self.seen(view, name, share)), 4)
			if checks[view] > self.limits[self.views[view]["kind"]]:
				raise ValueError(f"{identifier}: {view} shows it {checks[view]} away, more than {self.limits[self.views[view]['kind']]}")
		if "drawn_window" in row:
			checks["drawing"] = round(self.drawn_window(position, row["drawn_window"]), 4)
			if checks["drawing"] > self.limits["drawn_window"]:
				raise ValueError(f"{identifier}: the drawing shows it {checks['drawing']} away, more than {self.limits['drawn_window']}")
		return {"x": round(position[0], 6), "y": round(position[1], 6), "from": origin, "photo_checks": checks}

	def drawn_window(self, position: Point, name: str) -> float:
		page = self.seed["drawn_windows"]
		controls = [(tuple(item["pixel"]), tuple(item["xy"])) for item in page["controls"]]
		return distance(position, drawing_apply(drawing_fit(controls), page["windows"][name]))

	def check_lower_plane(self) -> dict[str, dict[str, Any]]:
		"""Project both boards through each stored camera and compare with what the photograph shows."""
		limits, result = self.limits["camera_pixels"], {}
		for view, camera in self.seed["lower_plane"]["cameras"].items():
			for board in ("upper", "lower"):
				misses = {}
				for name, pixel in camera[board].items():
					if board == "upper":
						x, y = self.home[name] if not isinstance(self.home[name][0], tuple) else along(self.home[name])
						world = (x * self.width, y * self.height, 0.0)
					else:
						world = self.lower_point(self.views["lower board"]["points"][name])
					misses[name] = distance(project(camera, world), pixel)
				worst, mean = max(misses, key=misses.__getitem__), sum(misses.values()) / len(misses)
				if misses[worst] > limits["one_point"] or mean > limits["mean"]:
					raise ValueError(f"{view}: the {board} board does not project onto the photograph; {worst} misses by {misses[worst]:.1f} pixels, {mean:.1f} on average")
				result.setdefault(view, {})[board] = {"points": len(misses), "mean_pixels": round(mean, 1), "worst_point": worst, "worst_pixels": round(misses[worst], 1)}
		return result

	def evaluate(self) -> dict[str, Any]:
		return {"controls": self.check_controls(), "lower_plane": self.check_lower_plane(), "places": {identifier: self.place(identifier) for identifier in self.seed["places"]}}


def project(camera: dict[str, Any], world: tuple[float, float, float]) -> Point:
	"""Pinhole projection with a rotation vector, a translation and a focal length in pixels."""
	rx, ry, rz = camera["rotation"]
	angle = hypot(rx, ry, rz)
	kx, ky, kz = rx / angle, ry / angle, rz / angle
	x, y, z = world
	c, s = cos(angle), sin(angle)
	dot = (kx * x + ky * y + kz * z) * (1 - c)
	turned = (x * c + (ky * z - kz * y) * s + kx * dot, y * c + (kz * x - kx * z) * s + ky * dot, z * c + (kx * y - ky * x) * s + kz * dot)
	a, b, depth = (value + shift for value, shift in zip(turned, camera["translation"]))
	width, height = camera["pixels"]
	return camera["focal"] * a / depth + width / 2, camera["focal"] * b / depth + height / 2

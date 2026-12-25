"""Avatar (2010) placements for both editions, from the photo register, the factory plans and the retained table.

The two editions share one playfield. A table object supplies a coordinate only where a scan, a factory
plan or a photograph confirms it; every other coordinate is measured on those pictures. Parts standing
above the board are triangulated from several photographs.
"""
from __future__ import annotations

import hashlib
import math
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import build_manifest, canonical_bytes, check_manifest
import aimed_lamps
import playfield_register as register
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _item_point

GEOMETRY = Path("tools/seeds/stern/avatar-2010-spatial.json")
GEOMETRY_SHA = "5b8a4cde486599b176567d5caac33834578ca91947e2d0b328c89d7d73e1e0ef"
REGISTER = Path("tools/seeds/stern/avatar-2010-photo-register.json")
REGISTER_SHA = "8870e13f197bda39efe4111f8c2134db21e435a8d78bcbfc69426e71583ecef7"
RETAINED_GAME = "avatar-2010"
TABLE_PATH = Path("stern/avatar-limited-edition-2010/archive-local/Avatar.vpx")
PRO_TABLE_PATH = Path("stern/avatar-pro-2010/inventory/archive/Avatar.vpx")
EXTRACTION = Path("stern/avatar-limited-edition-2010/analysis/archive-local")
MANUAL_PATH = Path("by-machine/stern.avatar-pro-limited-edition.2010/official-official-stern/Avatar-Manual.pdf")
MANUAL_SHA = "afaed95b1b3406193a234a4afa579f15bc5bb3c4cd92859def4ad7b202fab04b"
WIDTH, HEIGHT = 952.0, 2115.0
# The table draws a 1 1/16 inch ball 50 units wide.
UNITS_PER_INCH = 50 / 1.0625
BALL_INCH = 1.0625
# The register's limit of .035, across the board.
MISS_LIMIT_INCH = 0.035 * WIDTH / UNITS_PER_INCH

MANUAL = "manual.avatar-pro-le.2010"
SCRIPT = "vpx.avatar-pro-lw-vpumod-1.12"
PRO_TABLE = "vpx-table.avatar-pro.archive-080116a-geometry"
LE_TABLE = "vpx-table.avatar-pro.local-archive-2020"
PRO_PHOTO = "photo.avatar-pro.pinside-5795461"
LE_OWNER_PHOTO = "photo.avatar-le.pinside-4155259"
SPOT_PHOTOS = "photos.avatar.left-spot-lamp"
SPOT_PICTURES = Path("stern/avatar-2010/left-spot-lamp-20261225")
SPOT_PICTURES_SHA = "3c50fec2909fa88e9c751a7a7e6adb521ea8ba46586d2f86f87a1f42e504c242"
AIMED_LAMPS = "tools/seeds/stern/avatar-2010-aimed-lamps.json"
SPOT_LEFT = "gi.master.emitter.spot-left"
SPOT_MOUNTING = "evidence.avatar.left-spot-mounting"
SPOT_MOUNTING_READS = Path("stern/avatar-2010/left-spot-mounting-20261229")
LE_IPDB_PHOTOS = "photos.avatar-le.ipdb-5653"
LE_SHOP_PHOTO = "photo.avatar-le.playfield-vendor"
PAGE_SOURCES = {
	"scan": "table", "lighting-plan": MANUAL, "top-plan": MANUAL, "parts-plan": MANUAL, "trough-drawing": MANUAL, "motor-drawing": MANUAL, "panel-drawing": MANUAL, "ramp-drawing": MANUAL,
	"pro-stripped": PRO_PHOTO, "le-top": LE_IPDB_PHOTOS, "le-lit": LE_IPDB_PHOTOS,
	"le-underside": LE_IPDB_PHOTOS, "le-motor": LE_IPDB_PHOTOS, "le-shop": LE_SHOP_PHOTO, "le-owner": LE_OWNER_PHOTO, "le-lane": LE_IPDB_PHOTOS,
}
TITLES = {"stern.avatar-pro.2010": "Avatar Pro (Stern 2010)", "stern.avatar-limited-edition.2010": "Avatar Limited Edition (Stern 2010)"}
GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid", "gi": "pinmame.output.gi"}

GI_BULBS = [
	"rear-left", "rear-right", "orbit-left", "pop-left", "link-left", "center", "lane-1", "lane-2", "lane-3", "lane-4", "left-1", "left-2", "left-3", "left-4", "left-5",
	"right-rear", "right-1", "right-2", "right-3", "sling-left-rear", "sling-left-front", "sling-right-rear", "sling-right-front",
	"guide-left-rear", "guide-left-front", "guide-right-rear", "guide-right-front", "spot-left", "spot-right",
]
SPOTLIGHTS = ("spot-left", "spot-right")
BACK_PANEL_BULBS = [f"back-panel-{n}" for n in range(1, 5)]
COIN_DOOR_BULBS = 2
# The ROM names these scoring lamps, but the bare Pro board has no insert for them.
SCORING_LAMPS = {20, 44, 45, 46}
UNFITTED_LAMPS = {25, *range(65, 81)}
LE_ONLY = {("switch", 41), ("switch", 47), ("switch", 48), ("switch", 72), ("solenoid", 4), ("solenoid", 12), ("solenoid", 14), ("solenoid", 27)}
# Placed at the visible end of its light only: no picture shows the bulbs.
WINDOWS = ("solenoid", 27)


def plan(limited_edition: bool) -> dict[tuple[str, int], list[tuple[str, str]]]:
	"""Every placed device: its group and address, and for each placement a suffix and its position name."""
	out: dict[tuple[str, int], list[tuple[str, str]]] = {}
	table_switches = [1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 17, 23, 24, 25, 28, 29, 30, 31, 32, 35, 36, 37, 38, 39, 40, 42, 43, 44, 81, 83]
	switches: dict[int, list[str]] = {n: [f"sw{n}"] for n in table_switches}
	switches.update({
		7: ["two-bank-front"], 8: ["two-bank-rear"], 18: ["trough-18"], 19: ["trough-19"], 20: ["trough-20"], 21: ["trough-21"], 22: ["trough-22"],
		26: ["sling-left-rear", "sling-left-front"], 27: ["sling-right-rear", "sling-right-front"], 41: ["gate-bracket"], 45: ["three-bank"], 46: ["three-bank"],
		47: ["pod-switches"], 48: ["pod-switches"], 52: ["gate-exit"], 57: ["suit-stack"], 58: ["suit-stack"], 72: ["detector"],
	})
	coils = {
		1: ["trough-lift"], 2: ["auto-launch"], 3: ["Magnet1"], 4: ["leg-right"], 5: ["three-bank"], 6: ["link-lock"], 7: ["link-lock"], 9: ["sw30"], 10: ["sw31"], 11: ["sw32"],
		12: ["leg-left"], 13: ["suit-motor"], 14: ["pod-motor"], 15: ["sw83"], 16: ["sw81"], 17: ["kicker-left"], 18: ["kicker-right"], 19: ["suit-motor"],
		20: ["q20"], 21: ["panel-dome-1", "panel-dome-2"], 22: ["q22"], 23: ["q23"], 25: ["q25"], 26: ["q26"], 27: ["arch-left", "arch-right"], 28: ["q28-right", "q28-left"], 29: ["q29"],
		30: ["q30-rear", "q30-front"], 31: ["dome-right-rear", "dome-right-front"], 32: ["q32"],
	}
	for group, items in (("switch", switches), ("solenoid", coils)):
		for address, names in items.items():
			out[group, address] = [("" if len(names) == 1 else str(i), name) for i, name in enumerate(names, 1)]
	for n in range(3, 65):
		if n not in UNFITTED_LAMPS | SCORING_LAMPS:
			out["lamp", n] = [("", f"l{n}")]
	out["gi", 0] = [(bulb, bulb if bulb in SPOTLIGHTS else f"gi-{bulb}") for bulb in GI_BULBS] + [(bulb, bulb.replace("back-panel", "panel-bulb")) for bulb in BACK_PANEL_BULBS]
	return {key: value for key, value in out.items() if limited_edition or key not in LE_ONLY}


SUIT_SWITCHES = "Both end switches of the suit are screwed to the motor's drive-side bracket, one on either side of the crank's hub; they share the point between them."
PROJECTED = {
	("solenoid", 1): "Placed at the ball it lifts at the exit end of the trough; the coil stands below it.",
	("solenoid", 5): "Placed at the middle of the bank's slot, over the motor the relay switches.",
	("solenoid", 6): "Placed at the lock's bracket, which carries both coils upright below the board.",
	("solenoid", 7): "Placed at the lock's bracket, which carries both coils upright below the board.",
	("solenoid", 13): "Placed at the gear motor whose direction the relay sets.",
	("solenoid", 19): "Placed at the gear motor below the board.",
	("solenoid", 14): "Placed at the gear motor whose direction the relay sets, below the left orbit.",
	("solenoid", 4): "Placed at the foot of the leg it moves.", ("solenoid", 12): "Placed at the foot of the leg it moves.",
	("solenoid", 17): "Placed at the kicker's opening in the board; the coil hangs below it.", ("solenoid", 18): "Placed at the kicker's opening in the board; the coil hangs below it.",
	("solenoid", 21): "Both lamps are on the upright panel at the rear edge of the playfield, about six inches above the board; the placements are the points of the edge below them.",
	("gi", 0): "The four back panel bulbs are on the upright panel at the rear edge of the playfield, about seven and a half inches above the board; their placements are the points of the edge below them. The two spot lamps swivel on their posts over the slingshots. The right one's placement is the point of the board below its collar, where the bulb sits in its reflector; the left one's is the point below the screw that holds it on its post.",
	("solenoid", 27): "Each placement is the middle of a lit window of the bottom arch, the visible end of the light; the bulb behind the window is not seen in any picture. The flash lamp test of a real machine names the output 'BOTTOM ARCH (X2)'.",
	("solenoid", 31): "The domes stand about three inches above the board on the ramp; the placements are the points of the board below them.",
	("switch", 41): "The switch is on the ramp's entry gate, about two inches above the board; the placement is the point of the board below it.",
	("switch", 45): "Placed at the middle of the bank's slot; both end switches sit on the bank's motor below it.", ("switch", 46): "Placed at the middle of the bank's slot; both end switches sit on the bank's motor below it.",
	("switch", 47): "Both end switches of the pod are one stack beside the crank of its motor, and share one point.", ("switch", 48): "Both end switches of the pod are one stack beside the crank of its motor, and share one point.",
	("switch", 57): SUIT_SWITCHES, ("switch", 58): SUIT_SWITCHES,
	("switch", 72): "The sensor is a pair of metal strips, one along each side of the shooter lane; the placement is the point midway between them.",
	("switch", 52): "The switch is a gate that stands on the ramp at the rear right corner, about two inches above the board; the placement is the point of the board below the wire the ball pushes.",
	("solenoid", 2): "Placed at the end of the shooter lane, where the head of the welded launch arm meets the ball; the coil is below the lane, behind that point.",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	for path, digest in ((GEOMETRY, GEOMETRY_SHA), (REGISTER, REGISTER_SHA)):
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / GEOMETRY), load_json(root / REGISTER)


def camera(pairs: list[tuple[register.Point, register.Point]], size: tuple[int, int]) -> tuple[float, tuple[float, float, float]]:
	"""Focal length in pixels and lens position in board inches (z up) of a photograph, from its controls on the flat board."""
	centre = (size[0] / 2, size[1] / 2)
	to_inch = (WIDTH / UNITS_PER_INCH, HEIGHT / UNITS_PER_INCH)
	fit = register.homography([((q[0] * to_inch[0], q[1] * to_inch[1]), (p[0] - centre[0], p[1] - centre[1])) for p, q in pairs])
	(sx, sy, ss), (tx, ty, ts), h = fit["source"], fit["target"], fit["h"]
	normal = [[ss, 0.0, -sx * ss], [0.0, ss, -sy * ss], [0.0, 0.0, 1.0]]
	middle = [[h[0], h[1], h[2]], [h[3], h[4], h[5]], [h[6], h[7], 1.0]]
	back = [[1 / ts, 0.0, tx], [0.0, 1 / ts, ty], [0.0, 0.0, 1.0]]

	def product(a: register.Matrix, b: register.Matrix) -> register.Matrix:
		return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

	matrix = product(back, product(middle, normal))
	a = [[matrix[i][j] for i in range(3)] for j in range(3)]
	# The first two columns are orthogonal and of one length once the focal length is divided out.
	e1 = (a[0][0] * a[1][0] + a[0][1] * a[1][1], a[0][2] * a[1][2])
	e2 = (a[0][0] ** 2 + a[0][1] ** 2 - a[1][0] ** 2 - a[1][1] ** 2, a[0][2] ** 2 - a[1][2] ** 2)
	inverse_square = -(e1[0] * e1[1] + e2[0] * e2[1]) / (e1[0] ** 2 + e2[0] ** 2)
	if inverse_square <= 0:
		raise ValueError("the controls do not fix the photograph's focal length")
	focal = 1 / math.sqrt(inverse_square)
	b = [[v[0] / focal, v[1] / focal, v[2]] for v in a]
	scale = 1 / math.sqrt(math.sqrt(sum(x * x for x in b[0]) * sum(x * x for x in b[1])))
	r1, r2, t = ([x * scale for x in v] for v in b)
	if t[2] < 0:
		r1, r2, t = ([-x for x in v] for v in (r1, r2, t))
	r3 = [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]
	x, y, z = (-sum(r[i] * t[i] for i in range(3)) for r in (r1, r2, r3))
	return focal, (x, y, abs(z))


def beyond_controls(seed: dict[str, Any], page: str, pixel: register.Point) -> float:
	"""How far, in inches on the board, ``pixel`` lies outside the hull of the photograph's controls."""
	pairs = register._pairs(seed, page, {})
	corners = register.hull([p for p, _ in pairs])
	if register.inside(pixel, corners):
		return 0.0
	fit, best = register.homography(pairs), math.inf
	x, y = register.project(fit, pixel)
	for a, b in zip(corners, corners[1:] + corners[:1]):
		dx, dy = b[0] - a[0], b[1] - a[1]
		t = max(0.0, min(1.0, ((pixel[0] - a[0]) * dx + (pixel[1] - a[1]) * dy) / (dx * dx + dy * dy)))
		u, v = register.project(fit, (a[0] + t * dx, a[1] + t * dy))
		best = min(best, math.hypot((x - u) * WIDTH, (y - v) * HEIGHT) / UNITS_PER_INCH)
	return round(best, 1)


def triangulate(seed: dict[str, Any], part: str) -> dict[str, Any]:
	"""The point nearest to the sight lines of every photograph that shows ``part``.

	It is ``settled`` only when at least two photographs show the part inside their controls; the others then
	only add to it. A part seen beyond them rests on an extrapolated fit, however well the sight lines meet.
	"""
	to_inch = (WIDTH / UNITS_PER_INCH, HEIGHT / UNITS_PER_INCH)
	lines = []
	for sighting in seed["sightings"][part]:
		page = seed["pages"][sighting["page"]]
		pairs = register._pairs(seed, sighting["page"], {})
		_, eye = camera(pairs, (page["image"]["width"], page["image"]["height"]))
		flat = register.project(register.homography(pairs), tuple(sighting["pixel"]))
		ray = [flat[0] * to_inch[0] - eye[0], flat[1] * to_inch[1] - eye[1], -eye[2]]
		length = math.sqrt(sum(v * v for v in ray))
		lines.append((sighting["page"], eye, [v / length for v in ray]))
	matrix, values = [[0.0] * 3 for _ in range(3)], [0.0] * 3
	for _, eye, ray in lines:
		for i in range(3):
			for j in range(3):
				m = (i == j) - ray[i] * ray[j]
				matrix[i][j] += m
				values[i] += m * eye[j]
	point = register._solve(matrix, values)
	views = []
	for page, eye, ray in lines:
		gap = [point[i] - eye[i] for i in range(3)]
		along = sum(g * r for g, r in zip(gap, ray))
		miss = math.sqrt(sum((g - along * r) ** 2 for g, r in zip(gap, ray)))
		if miss > MISS_LIMIT_INCH:
			raise ValueError(f"{part}: the sight line on {page} misses the point by {miss:.2f} in")
		views.append({"page": page, "miss_inch": round(miss, 2)})
	for view, sighting in zip(views, seed["sightings"][part]):
		if outside := beyond_controls(seed, view["page"], tuple(sighting["pixel"])):
			view["beyond_controls_inch"] = outside
	settled = sum("beyond_controls_inch" not in view for view in views) >= 2
	return {"x": point[0] / to_inch[0], "y": point[1] / to_inch[1], "height_inch": round(point[2], 1), "views": views, "settled": settled}


def similarity(pairs: list[tuple[register.Point, register.Point]]) -> tuple[Callable[[register.Point], register.Point], float]:
	"""Least-squares turn, scale and shift of a flat drawing, and the largest distance it leaves between two pairs."""
	source, target = [complex(*p) for p, _ in pairs], [complex(*q) for _, q in pairs]
	a, b = sum(source) / len(pairs), sum(target) / len(pairs)
	turn = sum((q - b) * (p - a).conjugate() for p, q in zip(source, target)) / sum(abs(p - a) ** 2 for p in source)

	def move(point: register.Point) -> register.Point:
		out = turn * (complex(*point) - a) + b
		return out.real, out.imag

	return move, max(abs(turn * (p - a) + b - q) for p, q in zip(source, target))


def trough_row(reads: dict[str, list[float]], ball: float) -> tuple[dict[int, register.Point], float]:
	"""The trough's five sensing points on its side view, and the kicker coil's axis at the level of switch 21.

	Switches 18 to 20 are the ends of their actuators. The two beams run across the trough from the light
	sources on the transmitter board, which the page draws beside the receiver board. Both boards take the
	same three screws, and these lay one on the other.
	"""
	move, miss = similarity([(tuple(reads[f"ring-{n}"]), tuple(reads[f"screw-{n}"])) for n in ("top", "left", "bottom")])
	if miss > 0.05 * ball:
		raise ValueError("the trough's transmitter board does not fit the receiver board's screws")
	row = {n: tuple(reads[f"sw{n}"]) for n in (18, 19, 20)} | {n: move(tuple(reads[f"light-{n}"])) for n in (21, 22)}
	(ax, ay), (bx, by) = (tuple((reads[f"coil-{end}-left"][i] + reads[f"coil-{end}-right"][i]) / 2 for i in (0, 1)) for end in ("top", "bottom"))
	return row, ax + (row[21][1] - ay) * (ax - bx) / (ay - by)


def trough(seed: dict[str, Any]) -> tuple[dict[int, register.Point], dict[int, float], register.Point]:
	"""The side view's switches laid along the trough's opening in the scan, how far a second reading of each lies from the first, in balls, and the point the kicker lifts the ball from."""
	scan, reads, second = seed["pages"]["scan"], seed["trough"]["reads"], seed["trough"]["second_reads"]
	left, right = (register._on_scan(scan, f"trough.{end}-end") for end in ("left", "right"))
	x0, x1 = reads["plate-left"][0], reads["plate-right"][0]
	length = math.hypot((right[0] - left[0]) * WIDTH, (right[1] - left[1]) * HEIGHT) / UNITS_PER_INCH
	pixels = reads["ball-right"][0] - reads["ball-left"][0]
	ball = pixels * length / (x1 - x0)
	if abs(ball / BALL_INCH - 1) > 0.05:
		raise ValueError(f"the side view's ball measures {ball:.2f} in on the trough's opening")
	row, axis = trough_row(reads, pixels)
	again, second_axis = trough_row(second, pixels)
	apart = {n: round(register.distance(row[n], again[n]) / pixels, 3) for n in row}
	if max(*apart.values(), abs(axis - second_axis) / pixels) > 0.1 or max(abs(reads[end][0] - second[end][0]) for end in ("plate-left", "plate-right")) > 0.1 * pixels:
		raise ValueError("the two readings of the trough drawing disagree")
	x = [row[n][0] for n in range(18, 23)]
	# Balls rest against each other, so the row's micro switches stand about one ball apart. The beam of 21 crosses the last ball, which rests on the kicker; 22 is above it.
	if any(not 0.8 <= (b - a) / pixels <= 1.1 for a, b in zip(x[:2], x[1:3])) or not 1.0 <= (x[3] - x[2]) / pixels <= 1.5 or not 0 < x[4] - x[3] < 0.5 * pixels or row[22][1] >= row[21][1]:
		raise ValueError("the trough's switches are out of order")
	if abs(x[3] - axis) > 0.15 * pixels:
		raise ValueError(f"the beam of switch 21 passes {abs(x[3] - axis) / pixels:.2f} balls from the kicker's axis")

	def lay(pixel: float) -> register.Point:
		share = (pixel - x0) / (x1 - x0)
		return left[0] + share * (right[0] - left[0]), left[1] + share * (right[1] - left[1])

	return {n: lay(point[0]) for n, point in row.items()}, apart, lay(axis)


def spotlights(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The collars of the two spot lamps on the slingshots' posts.

	The point is the one on the factory's top view. The lamps swivel on their posts, so on a machine the same
	collar may be turned about the post, but it stays as far from it: two machines check that distance.
	A lamp is settled only when both machines also show its collar where the plan draws it. ``mounted`` places the left one, which they don't.
	"""
	spots, limit = seed["spotlights"], seed["limit"]
	plan_page, near, far = spots["plan"], spots["near"], spots["far"]
	mean: dict[str, dict[str, register.Point]] = {}
	for side, reads in spots["collars"].items():
		mean[side] = {}
		for page, (one, two) in reads.items():
			fit = register.homography(register._pairs(seed, page, {}))
			if register.distance(register.project(fit, tuple(one)), register.project(fit, tuple(two))) > limit / 2:
				raise ValueError(f"the two readings of the {side} spot lamp on {page} disagree")
			mean[side][page] = ((one[0] + two[0]) / 2, (one[1] + two[1]) / 2)
	# The right lamp is turned alike on both machines, so its two sight lines give the height of a collar.
	height = triangulate({**seed, "sightings": {"collar": [{"page": page, "pixel": mean["right"][page]} for page in (near, far)]}}, "collar")["height_inch"]

	def seen(page: str, pixel: register.Point) -> register.Point:
		view = seed["pages"][page]
		pairs = register._pairs(seed, page, {})
		_, eye = camera(pairs, (view["image"]["width"], view["image"]["height"]))
		flat = register.project(register.homography(pairs), pixel)
		share, middle = 1 - height / eye[2], (eye[0] * UNITS_PER_INCH / WIDTH, eye[1] * UNITS_PER_INCH / HEIGHT)
		return middle[0] + share * (flat[0] - middle[0]), middle[1] + share * (flat[1] - middle[1])

	def reach(point: register.Point, post: register.Point) -> float:
		return math.hypot((point[0] - post[0]) * WIDTH, (point[1] - post[1]) * HEIGHT) / UNITS_PER_INCH

	out, plan_fit = {}, register.homography(register._pairs(seed, plan_page, {}))
	for side, pixels in mean.items():
		here = register.project(plan_fit, pixels[plan_page])
		post = register._on_scan(seed["pages"]["scan"], f"spot-{side}")
		length, checks = reach(here, post), []
		for page in (near, far):
			there = seen(page, pixels[page])
			checks.append({"page": page, "part": "distance between the lamp's collar and its post", "offset_inch": round(abs(reach(there, post) - length), 2), "collar_from_plan_inch": round(reach(there, here), 2)})
			if there[1] >= post[1] or checks[-1]["offset_inch"] > MISS_LIMIT_INCH / 2:
				raise ValueError(f"the {side} spot lamp's collar on {page} is not as far behind its post as the plan's")
		if here[1] >= post[1] or max(margin(seed, page, here) for page in (plan_page, near, far)) > 0:
			raise ValueError(f"the {side} spot lamp lies outside what fixes its pictures")
		out[f"spot-{side}"] = {"x": round(here[0], 3), "y": round(here[1], 3), "basis": "the lamp's collar on the factory's top view; two machines show it as far from the lamp's post", "height_inch": height, "post_distance_inch": round(length, 2), "settled": max(check["collar_from_plan_inch"] for check in checks) <= MISS_LIMIT_INCH,
			"checks": checks, "pages": [plan_page, near, far, "scan"]}
	return out


def mounted(root: Path, lamp: dict[str, Any]) -> dict[str, Any]:
	"""The left spot lamp at the screw that holds it on its post, because its bulb stands differently on every machine."""
	seed, place = load_json(root / AIMED_LAMPS), aimed_lamps.places(AIMED_LAMPS, root)[SPOT_LEFT]
	measured = aimed_lamps.measure(AIMED_LAMPS, root)
	if seed["limit"] != load_json(root / REGISTER)["limit"] or seed["lamps"]["left"]["place"] != [lamp["x"], lamp["y"]]:
		raise ValueError("the comparison of the left spot lamp has another limit or another place on the factory's plan than the register")
	return {"x": place["x"], "y": place["y"], "basis": "the screw that holds the lamp's bracket on its post, a projection of the bulb, which turns about it", "settled": place["status"] == "validated",
		"checks": [{"machines": measured["mounts"]["left-post"]}, {"bulb": measured["lamps"]["left"]}, {"collar_on_plan": [lamp["x"], lamp["y"]], "checks": lamp["checks"]}], "pages": [*seed["lamps"]["left"]["reads"], "scan"]}


def back_panel(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The bulbs and domes of the upright panel at the rear edge.

	The assembly is drawn without perspective, so a part's share of the panel's width is its share of the
	drawing's. The factory's top view gives the panel's two ends, and the photograph of the stripped Pro
	checks every part: its sight line is cut with the panel's plane, the rear edge of the board.
	"""
	panel, limit = seed["back_panel"], seed["limit"]
	plan, photo, assembled, sheet = panel["plan"], panel["photo"], panel["assembled"], panel["sheet"]
	fit = register.homography(register._pairs(seed, plan["page"], {}))
	ends = [register.project(fit, tuple(plan[end])) for end in ("left", "right")]
	if max(abs(end[1]) for end in ends) > 0.01:
		raise ValueError("the panel does not stand at the rear edge of the board")
	page = seed["pages"][photo["page"]]
	pairs = register._pairs(seed, photo["page"], {})
	_, eye = camera(pairs, (page["image"]["width"], page["image"]["height"]))
	flat = register.homography(pairs)

	def drawn(view: dict[str, Any], pixel: list[float]) -> float:
		return ends[0][0] + (pixel[0] - view["left"][0]) / (view["right"][0] - view["left"][0]) * (ends[1][0] - ends[0][0])

	def seen(pixel: list[float]) -> tuple[float, float]:
		on_board = register.project(flat, tuple(pixel))
		share = -eye[1] / (on_board[1] * HEIGHT / UNITS_PER_INCH - eye[1])
		return (eye[0] + share * (on_board[0] * WIDTH / UNITS_PER_INCH - eye[0])) * UNITS_PER_INCH / WIDTH, eye[2] * (1 - share)

	screws = {name: (drawn(sheet, pixel), seen(photo["screws"][name])[0]) for name, pixel in sheet["screws"].items()}
	worst = max(abs(a - b) for a, b in screws.values())
	if worst > limit:
		raise ValueError(f"a screw of the panel lies {worst:.4f} from its place in the assembly")
	across = [x for _, x in screws.values()]
	out = {}
	for kind, name in (("bulbs", "panel-bulb"), ("domes", "panel-dome")):
		if len(assembled[kind]) != len(photo[kind]):
			raise ValueError(f"the photograph shows another number of {kind} on the panel")
		for n, (pixel, sight) in enumerate(zip(assembled[kind], photo[kind]), 1):
			x, (check, height) = drawn(assembled, pixel), seen(sight)
			if abs(x - check) > limit or not min(across) < check < max(across):
				raise ValueError(f"{name}-{n}: the photograph puts it {abs(x - check):.4f} away")
			out[f"{name}-{n}"] = {"x": round(x, 3), "y": 0.0, "basis": "its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge", "height_inch": round(height, 1),
				"checks": [{"page": photo["page"], "offset": round(abs(x - check), 4)}, {"panel_screws": len(screws), "largest_offset": round(worst, 4)}], "pages": ["panel-drawing", plan["page"], photo["page"]]}
	return out


def suit_switches(seed: dict[str, Any]) -> dict[str, Any]:
	"""The point between the two end switches on the suit motor's drive-side bracket, checked against that bracket's flange on the underside photograph."""
	bracket, limit = seed["suit_bracket"], seed["limit"]
	plan, photo = (register.homography(register._pairs(seed, bracket[key], {})) for key in ("plan", "photo"))
	here = register.project(plan, tuple(bracket["switches"]))
	motor = register.distance(register.project(plan, tuple(bracket["motor_side"]["plan"][0])), register.project(photo, tuple(bracket["motor_side"]["photo"][0])))
	if motor > limit:
		raise ValueError(f"the motor-side screw of the suit's bracket lies {motor:.4f} from the plan's")
	screws = [register.project(photo, tuple(pixel)) for pixel in bracket["drive_side"]["photo"]]
	# In inches: the board's two axes have different scales, and a right angle needs one.
	(ax, ay), (bx, by), (x, y) = ((px * WIDTH / UNITS_PER_INCH, py * HEIGHT / UNITS_PER_INCH) for px, py in (*screws, here))
	along = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
	offset = math.hypot(x - ax - along * (bx - ax), y - ay - along * (by - ay))
	if offset > MISS_LIMIT_INCH or not 0 < along < 1:
		raise ValueError(f"the suit's end switches lie {offset:.2f} in from the drive-side bracket")
	# The two switches stand on either side of the hub, in the middle of the bracket.
	middle = abs(along - 0.5) * math.hypot(bx - ax, by - ay)
	if middle > 0.25:
		raise ValueError(f"the suit's end switches lie {middle:.2f} in from the middle of the drive-side bracket")
	outside = max(margin(seed, bracket["photo"], screw) for screw in screws)
	if outside > 0:
		raise ValueError("the drive-side bracket lies outside what fixes the underside photograph")
	return {"x": round(here[0], 3), "y": round(here[1], 3), "basis": "between the two switches on the drive-side bracket of the motor in the factory's bottom view", "checks": [{"page": bracket["photo"], "part": "line between the two flange screws of the drive-side bracket", "offset_inch": round(offset, 2)},
		{"page": bracket["photo"], "part": "middle between those two screws, measured along the bracket", "offset_inch": round(middle, 2)},
		{"page": bracket["photo"], "part": "flange screw of the motor-side bracket", "offset": round(motor, 4)}], "pages": [bracket["plan"], "motor-drawing", bracket["photo"]]}


def edge_marks(seed: dict[str, Any]) -> dict[str, float]:
	"""How far each screw at the left edge lies from the factory plan's on the photograph around the transporter motor, whose fit does not use them."""
	marks = seed["edge_marks"]
	photo, plan = (register.homography(register._pairs(seed, marks[key], {})) for key in ("photo", "plan"))
	out = {name: round(register.distance(register.project(photo, tuple(mark["photo"])), register.project(plan, tuple(mark["plan"]))), 4) for name, mark in marks["marks"].items()}
	if max(out.values()) > seed["limit"]:
		raise ValueError("the photograph around the transporter motor does not reach the screws at the left edge")
	return out


def launch_arm(seed: dict[str, Any]) -> dict[str, Any]:
	"""Where the launch arm's two bars meet the ball at the end of the shooter lane."""
	launch, limit = seed["auto_launch"], seed["limit"]
	fit = register.homography(register._pairs(seed, launch["page"], {}))
	bars = [register.project(fit, tuple(pixel)) for pixel in launch["bars"]]
	x, y = (sum(bar[i] for bar in bars) / 2 for i in (0, 1))
	check = launch["check"]
	top = register.homography(register._pairs(seed, check["page"], {}))
	corners = [register.project(top, tuple(pixel)) for pixel in check["groove_tips"]]
	offset = register.distance((x, y), (sum(c[0] for c in corners) / 2, sum(c[1] for c in corners) / 2))
	if offset > limit or max(abs(bar[1] - corners[0][1]) for bar in bars) > limit / 2:
		raise ValueError(f"the launch arm lies {offset:.4f} from the front tips of the lane's groove")
	if any(not corners[0][0] - limit / 2 < bar[0] < corners[1][0] + limit / 2 for bar in bars):
		raise ValueError("the launch arm does not lie across the shooter lane")
	# A ball waiting in the lane rests against the arm; the ball itself is the photograph's scale.
	photo, ball = launch["photo"], launch["photo"]["ball"]
	wide = ball["right"][0] - ball["left"][0]
	size = seed["pages"]["scan"]["image"]
	front = launch["scan_slot_rear"][1] / size["height"] + (ball["top"][1] + wide - photo["slot_rear"][1]) / wide * BALL_INCH * UNITS_PER_INCH / HEIGHT
	if abs(front - y) > limit:
		raise ValueError(f"the waiting ball ends {abs(front - y):.4f} from the launch arm")
	# Across the lane, the slot's two edges are carried forward to the ball's middle.
	(near_x, near_y), (far_x, far_y) = (tuple((a[i] + b[i]) / 2 for i in (0, 1)) for a, b in photo["slot_edges"])
	level = (ball["left"][1] + ball["right"][1]) / 2
	groove = far_x + (level - far_y) * (far_x - near_x) / (far_y - near_y)
	across = seed["pages"]["scan"]["reads"]["lane-slot"]["pixel"][0] / size["width"] + ((ball["left"][0] + ball["right"][0]) / 2 - groove) / wide * BALL_INCH * UNITS_PER_INCH / WIDTH
	if abs(across - x) > limit / 2:
		raise ValueError(f"the waiting ball lies {abs(across - x):.4f} beside the launch arm")
	return {"x": round(x, 3), "y": round(y, 3), "basis": "the rear edge of the launch arm's head on the factory's bottom view, midway between its two prongs, at the end of the shooter lane",
		"checks": [{"page": check["page"], "part": "middle between the two front tips of the forked groove in the shooter lane", "offset": round(offset, 4)}, {"page": "le-lane", "part": "front of the waiting ball, measured in ball widths from the lane's slot", "offset": round(abs(front - y), 4)}, {"page": "le-lane", "part": "middle of the waiting ball, measured in ball widths from the middle of the lane's slot", "offset": round(abs(across - x), 4)}], "pages": [launch["page"], check["page"], "le-lane", "scan"]}


def board_edges(seed: dict[str, Any]) -> dict[str, float]:
	"""The largest distance between each edge of the board on the underside photograph and the same edge of the factory plan."""
	edges, out = seed["board_edges"], {}
	fits = {page: register.homography(register._pairs(seed, edges[page], {})) for page in ("photo", "plan")}
	for side, reads in edges["sides"].items():
		axis = 1 if side == "rear" else 0
		seen, drawn = ([register.project(fits[page], tuple(pixel))[axis] for pixel in reads[page]] for page in ("photo", "plan"))
		line = sum(drawn) / len(drawn)
		out[side] = round(max(abs(value - line) for value in seen), 4)
		if out[side] > seed["limit"]:
			raise ValueError(f"the {side} edge of the board lies {out[side]} from the plan's")
	return out


def held_out(seed: dict[str, Any]) -> dict[str, dict[str, float]]:
	"""How well each photograph foretells the marks at the right rail, and each factory plan the corners of the board, when its fit leaves them out."""
	out = {}
	for page, marks in seed["held_out"].items():
		controls = seed["pages"][page]["controls"]
		reduced = {**seed, "pages": {**seed["pages"], page: {**seed["pages"][page], "controls": [c for c in controls if c.get("read") not in marks]}}}
		fit = register.homography(register._pairs(reduced, page, {}))
		out[page] = {c["read"]: round(register.distance(register.project(fit, tuple(c["pixel"])), register._on_scan(seed["pages"]["scan"], c["read"])), 4) for c in controls if c.get("read") in marks}
		if max(out[page].values()) > seed["limit"]:
			raise ValueError(f"{page} does not reach the marks its fit leaves out")
	return out


def apron_offset(seed: dict[str, Any], side: str, corners: list[register.Point]) -> float:
	"""Distance between the middle of a triangulated arch window and the same window of the table's own apron picture."""
	apron = seed["apron"]
	size, (rear, front) = apron["image"], (apron["rear"], apron["front"])
	drawn = [(x / size["width"], (rear + (front - rear) * y / size["height"]) / HEIGHT) for x, y in apron["windows"][side]]
	middle = [tuple(sum(p[i] for p in points) / 3 for i in (0, 1)) for points in (drawn, corners)]
	offset = register.distance(*middle)
	if offset > seed["limit"]:
		raise ValueError(f"the table's apron puts the {side} window {offset:.4f} away")
	return round(offset, 4)


def margin(seed: dict[str, Any], page: str, point: register.Point) -> float:
	"""How far ``point`` lies outside what fixes ``page``: its controls, and the board's edges or the screws there that agree with the factory plan."""
	corners = [target for _, target in register._pairs(seed, page, {}) if register.distance(target, point) >= register.HOLD_OUT]
	if page == seed["board_edges"]["photo"]:
		fit = register.homography(register._pairs(seed, page, {}))
		corners += [register.project(fit, tuple(pixel)) for side in seed["board_edges"]["sides"].values() for pixel in side["photo"]]
	if page == seed["edge_marks"]["photo"]:
		fit = register.homography(register._pairs(seed, page, {}))
		corners += [register.project(fit, tuple(mark["photo"])) for mark in seed["edge_marks"]["marks"].values()]
	corners = register.hull(corners)
	if register.inside(point, corners):
		return 0.0
	best = math.inf
	for a, b in zip(corners, corners[1:] + corners[:1]):
		dx, dy = b[0] - a[0], b[1] - a[1]
		t = max(0.0, min(1.0, ((point[0] - a[0]) * dx + (point[1] - a[1]) * dy) / (dx * dx + dy * dy)))
		best = min(best, register.distance(point, (a[0] + t * dx, a[1] + t * dy)))
	return best


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, checks and pages."""
	geometry, seed = read_seeds(root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	limit, out = seed["limit"], {}
	measured = register.evaluate(seed, objects)
	edges, marks = board_edges(seed), edge_marks(seed)

	def add(name: str, x: float, y: float, basis: str, pages: list[str], checks: list[dict[str, Any]], **more: Any) -> None:
		if name in out:
			raise RuntimeError(f"position measured twice: {name}")
		if name in objects:
			offset = register.distance((x, y), objects[name])
			if offset > limit:
				raise ValueError(f"{name}: the table object lies {offset:.4f} from the measurement")
			more["measured"], (x, y) = [round(x, 3), round(y, 3)], objects[name]
			basis = f"table object, confirmed: {basis}"
			pages = ["table", *pages]
		out[name] = {"x": round(x, 6 if name in objects else 3), "y": round(y, 6 if name in objects else 3), "basis": basis, "checks": checks, "pages": list(dict.fromkeys(pages)), **more}

	aliases = {"suit-magnet": "Magnet1", "q28-left": "f28-left", "q28-right": "f28-right"}
	for name, item in measured["positions"].items():
		pages = [item["page"], *(c["page"] for c in item["checks"] if "page" in c)]
		here = (item["x"], item["y"])
		more: dict[str, Any] = {}
		if not item["enclosed"]:
			outside = {page: 0.0 if seed["pages"][page].get("frame") else margin(seed, page, here) for page in pages}
			own, other = outside[item["page"]], min(outside[page] for page in pages[1:])
			if own > 0 or other > 0:
				raise ValueError(f"{name}: measured {own:.3f} and confirmed {other:.3f} outside what fixes the pictures")
			# Edges or screws that agree with the factory plan, not controls, enclose the point on these photographs.
			reach = {seed["board_edges"]["photo"]: ("edges of the board", max(edges.values())), seed["edge_marks"]["photo"]: ("four screws at the left edge", max(marks.values()))}
			more["enclosed_by"] = [{"page": page, "part": reach[page][0], "largest_offset_from_plan": reach[page][1]} for page in dict.fromkeys(pages) if page in reach]
			pages.append(seed["edge_marks"]["plan"])
		object_name = aliases.get(name, name)
		if object_name in objects:
			x, y = objects[object_name]
			more["measured"] = [item["x"], item["y"]]
			basis = "table object, confirmed by the photo register"
			pages = ["table", *pages]
		else:
			x, y, basis = *here, "measured in the photo register"
		out["Magnet1" if name == "suit-magnet" else name] = {"x": x, "y": y, "basis": basis, "checks": [*item["checks"], *more.pop("enclosed_by", [])], "pages": list(dict.fromkeys(pages)), **more}
	for name, item in seed["comparisons"].items():
		page = seed["pages"][item["page"]]
		seen = register._on_scan(page, item["read"]) if page.get("frame") else register.project(register.homography(register._pairs(seed, item["page"], {})), tuple(page["reads"][item["read"]]["pixel"]))
		what = "the scan's opening for it" if page.get("frame") else "the factory plan's drawing of it"
		add(name, *seen, what, [item["page"]], [{"page": item["page"], "offset": round(register.distance(seen, objects[name]), 4)}])
	left, right = (register._on_scan(seed["pages"]["scan"], f"slot-bank.{end}") for end in ("left", "right"))
	for name, share in (("sw42", 1 / 6), ("sw43", 1 / 2), ("sw44", 5 / 6)):
		seen = (left[0] + share * (right[0] - left[0]), left[1] + share * (right[1] - left[1]))
		if name not in out:
			add(name, *seen, "a third of the bank's slot in the scan", ["scan"], [{"page": "scan", "offset": round(register.distance(seen, objects[name]), 4)}])
	drawn, apart, lift = trough(seed)
	for n in range(18, 23):
		part = "the end of the switch's actuator" if n < 21 else "the beam's light source, carried from the transmitter board to the receiver board by their common screws,"
		out[f"trough-{n}"] = {"x": round(drawn[n][0], 3), "y": round(drawn[n][1], 3), "basis": f"{part} on the trough drawing's side view, laid along the trough's opening in the scan", "checks": [{"second_reading_in_balls": apart[n]}], "pages": ["trough-drawing", "scan"]}
	offset = round(register.distance(lift, objects["BallRelease"]), 4)
	if offset > limit:
		raise ValueError(f"the table's trough exit lies {offset} from the kicker's axis on the drawing")
	out["trough-lift"] = {"x": round(lift[0], 3), "y": round(lift[1], 3), "basis": "the axis of the kicker's coil at the last ball on the trough drawing's side view, laid along the trough's opening in the scan", "checks": [{"page": "trough-drawing", "part": "the beam across the last ball, switch 21", "offset": round(register.distance(lift, drawn[21]), 4)}, {"object": "BallRelease", "offset": offset}], "pages": ["trough-drawing", "scan", "table"]}
	out["trough-21"]["checks"].append({"page": "trough-drawing", "part": "axis of the kicker's coil at the last ball", "offset": round(register.distance(lift, drawn[21]), 4)})
	out.update(spotlights(seed))
	out["spot-left"] = mounted(root, out["spot-left"])
	out.update(back_panel(seed))
	out["suit-stack"] = suit_switches(seed)
	for name in ("dome-right-rear", "dome-right-front", "gate-bracket"):
		point = triangulate(seed, name)
		out[name] = {"x": round(point["x"], 3), "y": round(point["y"], 3), "basis": "triangulated from the photographs", "height_inch": point["height_inch"], "settled": point["settled"], "checks": point["views"], "pages": [*(["ramp-drawing"] if name.startswith("dome-") else []), *(v["page"] for v in point["views"])]}
	for side in ("left", "right"):
		corners = [triangulate(seed, f"arch-{side}.{c}") for c in "abc"]
		worst: dict[str, float] = {}
		beyond: dict[str, float] = {}
		for corner in corners:
			for view in corner["views"]:
				worst[view["page"]] = max(worst.get(view["page"], 0.0), view["miss_inch"])
				beyond[view["page"]] = max(beyond.get(view["page"], 0.0), view.get("beyond_controls_inch", 0.0))
		out[f"arch-{side}"] = {"x": round(sum(c["x"] for c in corners) / 3, 3), "y": round(sum(c["y"] for c in corners) / 3, 3), "basis": "middle of the window's three corners, triangulated from the photographs", "settled": all(c["settled"] for c in corners),
			"checks": [*({"page": page, "miss_inch": miss, "beyond_controls_inch": beyond[page]} for page, miss in worst.items()), {"table_apron_offset": apron_offset(seed, side, [(c["x"], c["y"]) for c in corners])}], "pages": [*worst, "table"]}
	ends = [triangulate(seed, f"detector-strip-{end}") for end in ("rear", "front")]
	lane = register._on_scan(seed["pages"]["scan"], "lane-slot")
	across = [abs(e["x"] - lane[0]) for e in ends]
	if max(across) > limit:
		raise ValueError("the metal strip does not lie along the shooter lane")
	out["detector"] = {"x": round(lane[0], 3), "y": round(sum(e["y"] for e in ends) / 2, 3), "basis": "midway between the lane's two metal strips: across, the scan's slot in the middle of the lane; along, the middle of the right strip, triangulated from two photographs", "settled": all(e["settled"] for e in ends),
		"checks": [*({"strip_end": end, "x": round(e["x"], 3), "y": round(e["y"], 3), "height_inch": e["height_inch"], "views": e["views"]} for end, e in zip(("rear", "front"), ends)), {"page": "scan", "strip_from_lane_slot": round(max(across), 4)}], "pages": ["scan", *(v["page"] for v in ends[0]["views"])]}
	wire, inner, outer = (triangulate(seed, f"gate-exit.{part}") for part in ("wire-low", "strip-inner", "strip-outer"))
	out["gate-exit"] = {"x": round(wire["x"], 3), "y": round(wire["y"], 3), "basis": "lowest point of the gate's wire, triangulated from two photographs", "height_inch": wire["height_inch"], "settled": wire["settled"],
		"checks": [*wire["views"], *({"bracket_end": end, "x": round(p["x"], 3), "y": round(p["y"], 3), "views": p["views"]} for end, p in (("inner", inner), ("outer", outer)))], "pages": ["ramp-drawing", "le-lit", "le-shop"]}
	# The wire form reaches less than three inches forward of the bracket it hangs from.
	if not inner["x"] <= wire["x"] <= outer["x"] or not 0 <= wire["y"] - inner["y"] <= 3 * UNITS_PER_INCH / HEIGHT:
		raise ValueError("the gate's wire does not hang below its bracket")
	out["auto-launch"] = launch_arm(seed)
	return {"register": measured, "positions": out, "board_edges": edges, "edge_marks": marks, "held_out": held_out(seed)}


def devices_by_key(definition: dict[str, Any]) -> dict[tuple[str, int], dict[str, Any]]:
	inverse = {v: k for k, v in GROUPS.items()}
	return {(inverse[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in inverse}


def rows(definition: dict[str, Any], root: Path, limited_edition: bool) -> list[dict[str, Any]]:
	known, devices, out = positions(root)["positions"], devices_by_key(definition), []
	table = LE_TABLE if limited_edition else PRO_TABLE
	for (group, address), items in sorted(plan(limited_edition).items()):
		device = devices[group, address]
		role = "sensor" if group == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		# The windows of the bottom arch are where its light shows, not where its bulbs are. The placements keep their published names.
		shown = "effect" if (group, address) == WINDOWS else role
		for suffix, name in items:
			position = known[name]
			refs = [{"table": table, "script": SCRIPT}.get(source, source) for source in (PAGE_SOURCES.get(page, page) for page in position["pages"])]
			if name == "spot-left":
				refs += [SPOT_PHOTOS, SPOT_MOUNTING]
			out.append({"group": group, "address": address, "device_id": device["id"], "placement_id": f"{device['id']}.{role}" + (f".{suffix}" if suffix else ""), "position": name, "role": shown,
				"x": position["x"], "y": position["y"], "basis": position["basis"], "status": "validated" if position.get("settled", True) and (group, address) != WINDOWS else "observed", "source_refs": list(dict.fromkeys(refs))})
	return out


def spot_text(root: Path) -> str:
	return aimed_lamps.places(AIMED_LAMPS, root)[SPOT_LEFT]["text"]


def apply(definition: dict[str, Any], root: Path, limited_edition: bool) -> None:
	devices = devices_by_key(definition)
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition, root, limited_edition):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for key, items in placed.items():
		device = devices[key]
		if "spatial" in device or device["availability"] == "unused":
			raise RuntimeError(f"{device['id']} already has a spatial disposition or is not fitted")
		status = "observed" if any(r["status"] == "observed" for r in items) else "validated"
		device["spatial"] = {"status": status, "placements": [
			{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in items]}
		physical = device.setdefault("physical", {})
		if key == ("gi", 0):
			physical["quantity"] = len(items) + COIN_DOOR_BULBS
		elif key[0] != "switch" or len(items) > 1:
			physical["quantity"] = len(items)
		if key in PROJECTED:
			physical["notes"] = f"{physical.get('notes', '')} {PROJECTED[key]}".strip()
		if key == ("gi", 0):
			physical["notes"] += f" {spot_text(root)}"
	table = LE_TABLE if limited_edition else PRO_TABLE
	definition["machine"]["playfield"] = {"width": WIDTH, "height": HEIGHT, "units": "vpx", "provenance": {"status": "validated", "source_refs": [table]}}


EXCLUDED = {
	"Light.f20, f22, f23, f25, f26": "render lights of the table that stand away from the sockets the factory's lighting plan draws",
	"Light.f29 and f32 pairs": "stand at the blue domes of Q30 and Q31; the plan draws the sockets of Q29 and Q32 in the board elsewhere",
	"Light.f30 and f31 pairs": "each pair stands at one dome, and the machine has two domes on either side",
	"GI lights": "render lights with no socket under them",
}
NOTES = [
	"The board carries 29 general illumination bulbs. The manual's circuit chart prints 10, 7 and 10 for the three playfield circuits. The plan on the same page draws all but the ones over the slingshots and the lane guides. The parts drawing on page 26 shows those over the slingshots, and a photograph of a stripped Pro shows them all.",
	"The panel behind the playfield has four general illumination bulbs and the two domes of Q21. The chart prints 'Backpanel X10' for its circuit, but the panel's own assembly drawing lists four bulbs and the photograph of the stripped Pro shows the same four. The assembly sets the panel's right bracket further in than the factory's top view draws it; no position uses the brackets.",
	"That plan also draws a socket near (0.61, 0.24). The bare board has no hole there, and no photograph shows a bulb.",
	"Lamps 20 and 44-46 (1X, 2X, 4X, 8X in the ROM) have no insert in the scan of the bare Pro board.",
	"The lighting plan's drawing of the captive ball's wire loop lies .03 from switch 39. The switch is under the slot in the captive ball's lane, which the scan shows exactly at the table's trigger.",
	"The table's trigger for switch 52 stands on the ramp's straight part at (0.941, 0.167). The manual's ramp assembly (page 19) fixes the only switch of the ramp, a rollunder gate, to the ramp's rear right corner, and photographs show it there. The table's point is not used.",
	"The table's plunger stands at (0.951, 0.977), below the apron. The factory's bottom view draws the arms of the launch assembly at the end of the shooter lane instead.",
	"The retained photographs show Limited Editions. The placements they alone give on the Pro are switch 52 and the two blue domes of Q31. The manual, whose drawings and coil chart are the Pro's, lists the same ramp with the same gate and domes.",
	"Every validated position lies inside what fixes the pictures that measure and confirm it. A triangulated part whose photographs show it beyond their controls is observed, and `beyond_controls_inch` says how far. The two factory plans are also fitted through the corners of the board, and the three photographs from above through marks beside the right rail. Without them each fit foretold them, by the offsets given as held_out under register. The transporter's and the suit's motors lie outside the controls of the underside photographs, but inside the board's edges on one and four screws at the left edge on the other. These fall on the factory plan's.",
	"The spot lamps over the slingshots swivel on their posts. The right lamp's placement is the one the factory draws, and it stands there on both machines photographed. The left lamp's collar is as far from its post as in the drawing, but turned further left, by 1.1 in on one machine and 0.7 in on the other, and seven more posts show it turned to the right or nearly straight. Its placement is therefore the screw that holds it on its post, not the bulb.",
	"The trough's side view shows the receiver board of switches 21 and 22 from behind, with three slotted screws and no sensor. The transmitter board is drawn beside it with the same three holes and its two light sources, which give the beams.",
]


SCORING_OPEN = "Lamps 20 and 44-46 (1X, 2X, 4X, 8X). The ROM drives them and names them, and the bare Pro board has no insert for them, but nobody has traced their wires"
ARCH_OPEN = "Output 27, the pair of flashers in the metal bottom arch. Their placements are the middles of the two blue windows, measured on photographs beyond their controls, and no picture shows the bulbs behind them: not the service manual, whose charts and drawings are the Pro's, not the archived pictures of IPDB 5653, not the owner and dealer photographs found. Resolution path: a photograph of the underside of the Limited Edition's bottom arch, or of the arch taken off, that shows its two sockets."
RAMP_OPEN = "The parts on the ramps. The two blue domes of Q31 and the exit gate, switch 52, are triangulated from photographs that show them 1.0 to 11.7 in beyond the parts of the board that fix the pictures. The sight lines meet within 0.44 in, and the ramp's assembly drawing (manual page 19) names the same parts at the same places without dimensions, but the factory's plans of the board do not draw the ramps. Resolution path: a photograph from above that shows these parts and, further out, parts whose places are known, such as the corners of the board; or the bare ramp measured against its mounting holes."


def open_points(limited_edition: bool) -> list[str]:
	"""What keeps an edition partial, each with its resolution path."""
	if not limited_edition:
		return [f"{SCORING_OPEN} on this edition. Resolution path: a Pro in the single lamp test at lamps 20, 44, 45 and 46, noting what lights, or its lamp harness traced from J13 pins 4, 5 and 6 with J12 pin 6, and J13 pin 6 with J12 pin 3.", RAMP_OPEN]
	return [ARCH_OPEN,
		f"{SCORING_OPEN} on this edition. A photograph of its underside shows no socket that could be theirs, and none lights in one with every insert lit. A real machine's single lamp test names them with their wire pairs, and IPDB prints 'All previously unused lamps are not fully-functioning', which can be read either way. Resolution path: a Limited Edition in the single lamp test at lamps 20, 44, 45 and 46, noting what lights, or its lamp harness traced from J13 pins 4, 5 and 6 with J12 pin 6, and J13 pin 6 with J12 pin 3.",
		RAMP_OPEN, "Two parts of this edition alone. Switch 41, the gate at the entry of the ramp, and the metal detector's strips along the shooter lane (public switch 72) are triangulated from photographs that show them 2.8 to 8.8 in beyond the parts that fix the pictures. Resolution path: a photograph from above whose controls reach past them, such as the corners of the board."]


LE_NOTES = [
	"The bottom arch's window corners are triangulated from sight lines that miss each other by up to 0.60 in. The limit for sight lines, 0.71 in, is the register's .035 across the board. The table's own apron picture draws the same two windows within .026.",
]


def report(definition: dict[str, Any], root: Path, limited_edition: bool) -> dict[str, Any]:
	geometry, seed = read_seeds(root)
	known, placed = positions(root), rows(definition, root, limited_edition)
	used = {r["position"] for r in placed}
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": definition["machine"]["id"], "decision": "partial", "unresolved": open_points(limited_edition),
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the table's own bounds; table objects carry six decimals, measurements three",
		"table_geometry": {"path": TABLE_PATH.as_posix(), "sha256": geometry["table_sha256"], "script_sha256": geometry["script_sha256"], "bounds": geometry["bounds"], "extraction": geometry["extraction"], "transformation": geometry["transformation"]},
		"seeds": {GEOMETRY.as_posix(): GEOMETRY_SHA, REGISTER.as_posix(): REGISTER_SHA, AIMED_LAMPS: sha(root / AIMED_LAMPS)},
		"read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
		"register": {"limit": seed["limit"], "sight_line_limit_inch": round(MISS_LIMIT_INCH, 2), "board_edges": known["board_edges"], "edge_marks": known["edge_marks"], "held_out": known["held_out"],
			"pages": {key: {"image": page["image"]["path"], "sha256": page["image"]["sha256"], "shows": page["locator"], **known["register"]["pages"][key]} for key, page in seed["pages"].items()}},
		"positions": {name: item for name, item in sorted(known["positions"].items()) if name in used},
		"counts": {"devices": dict(sorted(Counter(group for group, _ in plan(limited_edition)).items())), "placements": len(placed), "observed": sum(r["status"] == "observed" for r in placed)},
		"placements": placed, "projections": {f"{group} {address}": text for (group, address), text in PROJECTED.items() if limited_edition or (group, address) not in LE_ONLY},
		"excluded_table_objects": EXCLUDED, "notes": [*NOTES, spot_text(root), *(LE_NOTES if limited_edition else [])],
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind] if d.get("spatial", {}).get("status") == "not_applicable"},
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts, reg = data["counts"], data["register"]
	edges = ", ".join(f"{side} {value}" for side, value in reg["board_edges"].items())
	foretold = ", ".join(f"`{page}` {max(marks.values())}" for page, marks in reg["held_out"].items())
	lines = [f"# {TITLES[data['machine_id']]} spatial audit", "", f"Every device known to be fitted on the playfield has a position. {counts['observed']} of the {counts['placements']} placements are only observed.", "", "## Unresolved placements", "", *(f"- {text}" for text in data["unresolved"]), "", "## Counts", "",
		f"{counts['devices']['switch']} switches, {counts['devices']['lamp']} lamps, {counts['devices']['solenoid']} solenoid outputs and the general illumination have {counts['placements']} placements.", "",
		"## Method", "",
		"The frame is the retained table's playfield picture, a flat scan of a bare Pro board that the table draws edge to edge. Each factory plan and photograph is fitted to it through parts visible in both. "
		f"A position is measured on one picture and checked on another; generation fails when a check lies more than {reg['limit']} away. A table object supplies the coordinate only when a picture confirms it. "
		f"Parts that stand above the board are triangulated from two or more photographs, whose sight lines may miss the point by {reg['sight_line_limit_inch']} in at most.", "",
		data["read_by"]["method"], "", data["read_by"]["verification"], "",
		"| Picture | Shows | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	for key, page in reg["pages"].items():
		lines.append(f"| `{key}` | {page['shows']} | {page.get('controls') or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	lines += ["", f"Distance between the board's edges on `le-underside` and on the factory plan: {edges}. Screws at the left edge on `le-motor`, up to {max(reg['edge_marks'].values())} from the plan's. Largest error with which each fit foretold the marks it leaves out, those at the right rail or the corners of the board: {foretold}.", "",
		"## Placements", "", "| Device | x | y | Status | Position | Basis |", "| --- | ---: | ---: | --- | --- | --- |"]
	for row in data["placements"]:
		lines.append(f"| `{row['device_id']}` | {row['x']} | {row['y']} | {row['status']} | `{row['position']}` | {row['basis']} |")
	lines += ["", "## Projections", "", *(f"- {key}: {text}" for key, text in data["projections"].items()), "", "## Notes", "", *(f"- {note}" for note in data["notes"]), "",
		"Table objects left out: " + "; ".join(f"{name}: {why}" for name, why in data["excluded_table_objects"].items()) + ".", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	geometry, seed = read_seeds(root)
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		for image in [*(page["image"] for page in seed["pages"].values()), seed["trough"]["image"], seed["back_panel"]["image"], seed["auto_launch"]["photo"]["image"], seed["apron"]["image"]]:
			if sha(review / image["path"]) != image["sha256"]:
				raise RuntimeError(f"register picture changed: {image['path']}")
		if check_manifest(review / seed["retained_artifacts"]["directory"], RETAINED_GAME) != seed["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError("retained photo reads changed")
		if check_manifest(review / SPOT_PICTURES, RETAINED_GAME) != SPOT_PICTURES_SHA:
			raise RuntimeError("the photographs of the left spot lamp changed")
		if check_manifest(review / SPOT_MOUNTING_READS, RETAINED_GAME) != load_json(root / AIMED_LAMPS)["source"]["sha256"]:
			raise RuntimeError("the reads of the left spot lamp's mounting changed")
		reads, lamps = load_json(review / SPOT_MOUNTING_READS / "reads.json"), load_json(root / AIMED_LAMPS)
		for title, part in (("screw at the end of the lamp's bracket", lamps["mounts"]["left-post"]), ("collar of the lamp", lamps["lamps"]["left"])):
			if reads[title] != {"first": part["reads"], "second": part["second_reads"]}:
				raise RuntimeError(f"the seed has other reads of the {title}")
		folder = review / EXTRACTION
		extraction = build_manifest(folder, RETAINED_GAME)
		if {"files": len(extraction["files"]), "manifest_sha256": hashlib.sha256(canonical_bytes(extraction) + b"\n").hexdigest()} != geometry["extraction"]:
			raise RuntimeError("the table's extraction differs from its pinned manifest")
		if sha(folder / "images/pf.png") != seed["pages"]["scan"]["image"]["sha256"] or sha(folder / "script.vbs") != geometry["script_sha256"]:
			raise RuntimeError("table extraction changed")
		apron = seed["apron"]
		if sha(folder / apron["table_object"]) != apron["table_object_sha256"]:
			raise RuntimeError("the table's apron changed")
		rears = [point["y"] for point in load_json(folder / apron["table_object"])["Ramp"]["drag_points"]]
		if (min(rears), max(rears)) != (apron["rear"], apron["front"]):
			raise RuntimeError("the table's apron disagrees with the seed")
		data = load_json(folder / "gamedata.json")
		if {k: data[k] for k in geometry["bounds"]} != geometry["bounds"]:
			raise RuntimeError("table bounds changed")
		for name, item in geometry["objects"].items():
			if sha(folder / item["file"]) != item["sha256"]:
				raise RuntimeError(f"table object changed: {name}")
			(kind, value), = load_json(folder / item["file"]).items()
			x, y, _ = _item_point(kind, value)
			if (item["x"], item["y"]) != (round(x / WIDTH, 6), round(y / HEIGHT, 6)):
				raise RuntimeError(f"table object disagrees with the seed: {name}")
	if (vpx := configured_root("PINMAME_VPX_SOURCES_ROOT")) is not None:
		for path in (TABLE_PATH, PRO_TABLE_PATH):
			if sha(vpx / path) != geometry["table_sha256"]:
				raise RuntimeError(f"retained table changed: {path.as_posix()}")
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None and sha(manuals / MANUAL_PATH) != MANUAL_SHA:
		raise RuntimeError("retained manual changed")

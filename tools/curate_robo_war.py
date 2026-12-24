"""Reproduce the reviewed Robo-War definition, its knowledge note and its spatial audit.

The seed is reviewed factual data with every table placement at its table status; this curator
applies two checks. The playfield photographs
(tools/seeds/gottlieb/robo-war-1988-photos.json) validate the lamps and coil anchors whose hole or
slot agrees, and supply the positions of the parts the table does not model. The factory
location-drawing callouts (tools/seeds/gottlieb/robo-war-1988-callouts.json) validate the
placements whose own callout agrees. External sources are optional for ordinary regeneration;
when configured, they must match their pinned hashes and complete extraction manifest before any
write.

Usage::

	python tools/curate_robo_war.py --check        # fail if the committed artifacts drift
	python tools/curate_robo_war.py --regenerate   # rewrite them from the seeds
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_against_schema, validate_machine

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import drawing_callouts  # noqa: E402
import photo_fit  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1024, 2240
MACHINE_ID = "gottlieb.robo-war.1988"
GAME = "robowars"
SEED = ROOT / "tools/seeds/gottlieb/robo-war-1988.json"
NOTE_SEED = ROOT / "tools/seeds/gottlieb/robo-war-1988.md"
AUDIT_SEED = ROOT / "tools/seeds/gottlieb/robo-war-1988-spatial.json"
CALLOUT_SEED = ROOT / "tools/seeds/gottlieb/robo-war-1988-callouts.json"
PHOTO_SEED = ROOT / "tools/seeds/gottlieb/robo-war-1988-photos.json"
CALLOUTS = "review.robo-war-drawing-callouts-2026-11-13"
PARTIAL = ROOT / "machines/partial/gottlieb/robo-war-1988.json"
READY = ROOT / "machines/author-ready/gottlieb/robo-war-1988.json"
NOTE = ROOT / "knowledge/gottlieb/robo-war-1988.md"
AUDIT = ROOT / "reports/spatial/gottlieb/robo-war-1988.json"
AUDIT_MD = ROOT / "reports/spatial/gottlieb/robo-war-1988.md"
EXPECTED = {
	"pinmame.input.switch": set(range(-8, 0)) | {10 * s + r for s in range(8) for r in range(8)} | set(range(111, 119)),
	"pinmame.input.dip": set(range(1, 43)),
	"pinmame.output.solenoid": set(range(1, 12)) | set(range(45, 49)),
	"pinmame.output.lamp": set(range(64)),
	"pinmame.output.gi": {0},
}
KINDS = {"SW": "switch", "L": "lamp", "SOL": "solenoid"}
VIEWS = ("board", "underside", "rear", "front", "wired")
# The lamp inserts each photograph must hold, then how many cut-outs and corners.
CONTROLS = {
	"board": ("3 5 6 7 8 9 10 11 15 16 17 18 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 44 45 46 47", 15, 2),
	"underside": ("3 5 6 7 8 9 10 11 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47", 7, 0),
	"rear": ("19 20 21 22 23 24 25 26 27 28 29 30 34 35 39 40 42 43 44", 0, 2),
	"front": ("3 5 6 7 8 9 10 11 15 16 17 18 35 36 37 38 39 41", 12, 0),
	"wired": ("3 5 6 7 8 9 10 11 16 17 18 19 20 21 22 33 35 37 38 41", 8, 0),
}
# The three photographs of the Glass Stop, with the inserts that fix each camera.
GLASS_STOP_CONTROLS = {
	"above": "19 20 21 22 23 24 25 26 27 28 29 30 31 40 44",
	"lit": "5 6 7 8 9 10 11 23 24 25 26 27 28 29 30 31 32 33 34 36 39 40 42 43 44",
	"front": "5 6 7 8 9 10 11 27 28 29 30 31 32 33 34 36 42 43 44",
}
# Marks printed on the board, read on the bare reproduction board and in the view from above, which shows few inserts on its right side.
MARKS = {"WAR lettering, right leg of the R", "web outline, rear line", "web outline, front line", "web grid, left crossing", "web grid, right crossing"}
# Their widths and heights, because the lens axis is taken from the middle of the picture.
GLASS_STOP_PIXELS = {"above": [1024, 768], "lit": [768, 1024], "front": [1024, 768]}
# Brackets seen on both the bare and the wired underside, compared between the two.
COMPARED = {"playboard tilt bracket"} | {f"right flipper bracket, {corner} corner" for corner in ("front left", "front right", "rear right")}
# The Glass Stop lamps from left to right, by the light show row each one lights with.
GLASS_STOP = tuple(f"relay.aux-lamp-a.glass-stop-{row}" for row in (1, 10, 2, 9, 3, 8, 4, 7, 5, 6))
# Parts of known place whose tops are compared, and in how many of the three photographs each is seen.
RAISED = {"lamp.top-left-pop-bumper.bumper1": 3, "lamp.top-right-pop-bumper.bumper2": 2, "lamp.bottom-pop-bumper.bumper3": 2, "coil.top-bank-reset-and-right-top-dome.dome": 2}
# Largest distances the build accepts, normalized: a control from where the other controls put it, a
# table object from its hole or slot, one part in two photographs, the board's outline between
# photographs, and a dome's socket or a light show lamp from its cap or triangle on the factory drawing.
LIMITS = {"control": 0.012, "table": 0.015, "photographs": 0.015, "outline": 0.01, "frame": 0.02, "drawing": 0.03, "bracket": 0.015, "place": 0.01, "sight lines": 0.01, "raised part": 0.015, "row": 0.01}
# What the photograph seed must hold, so that a lost row stops the build instead of leaving a gap.
# Each placement needs the photographs named with it: some show the opening, others the part in it.
CONFIRMED = {pid: checks for checks, pids in {
	"board, rear": ["switch.stargate-spot-target.stargatetarget"],
	"board, underside": ["switch.left-drop-target.alpha1", "coil.alpha-one-reset-and-left-top-dome.alpha1", "coil.alpha-two-reset-and-left-center-dome.alpha-two-targets",
		"coil.alpha-three-reset-and-left-bottom-dome.alpha-three-targets", "coil.top-bank-reset-and-right-top-dome.top-targets", "coil.hole-kicker-and-stargate-flashers.kicker"],
	"board, front": ["switch.outhole.drain", "coil.outhole.drain", "coil.ball-release.ballrelease"],
}.items() for pid in pids}
# The drawing's own callout for each dome.
DOMES = {
	"coil.alpha-one-reset-and-left-top-dome.dome": "SOL1", "coil.alpha-two-reset-and-left-center-dome.dome": "SOL2",
	"coil.alpha-three-reset-and-left-bottom-dome.dome": "SOL5", "coil.top-bank-reset-and-right-top-dome.dome": "SOL6",
}
MEASURED = {pid: checks for checks, pids in {
	"board, underside": [*(f"gi.playboard-illumination.socket-{n}" for n in range(1, 17)), "flasher.right-side.rpf", "coil.stargate-ramp.stargateramp"],
	"board, underside, rear": ["flasher.left-side.lpf", *(f"coil.hole-kicker-and-stargate-flashers.stargate-flasher-{n}" for n in (1, 2))],
	"rear, drawing": ["coil.alpha-one-reset-and-left-top-dome.dome", "coil.alpha-two-reset-and-left-center-dome.dome", "coil.alpha-three-reset-and-left-bottom-dome.dome", "coil.top-bank-reset-and-right-top-dome.dome"],
	"underside, wired": [f"lamp.multiplier-{x}x.l{n}.bulb-{b}" for n, x in ((15, 1), (16, 2), (17, 4), (18, 8)) for b in (1, 2)],
	"front, wired": ["switch.shooter-lane-rollover.shooterlane", "switch.trough-2.contact"],
	"wired, bracket": ["switch.right-flipper-switch.rightflipper", "switch.tilt.playboard-contact"],
	"underside, rear": ["coil.stargate-ramp.launch-attack-lamp"],
	"underside, board, drawing": [f"relay.aux-lamp-a.light-show-{n}{which}" for n in range(1, 11) for which in "ab"],
}.items() for pid in pids}
# The contacts that hang below the board, whose brackets left outlines on the bare underside.
BRACKETED = {"switch.right-flipper-switch.rightflipper", "switch.tilt.playboard-contact"}


def digest(path: Path) -> str:
	with path.open("rb") as stream:
		return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_excerpts(definition: dict) -> None:
	for source in definition["sources"]:
		for excerpt in source.get("excerpts", []):
			for key, hash_key in (("path", "sha256"), ("image", "image_sha256")):
				if key not in excerpt:
					continue
				path = ROOT / excerpt[key]
				if not path.is_file() or digest(path) != excerpt[hash_key]:
					raise ValueError(f"Missing or changed excerpt: {path}")
				if key == "path" and b"tokens truncated" in path.read_bytes():
					raise ValueError(f"Truncated source excerpt: {path}")


def verify_external(audit: dict) -> None:
	for artifact in audit["retained_artifacts"]:
		root = os.environ.get(artifact["environment"])
		if not root:
			continue
		path = Path(root) / artifact["relative_path"]
		if artifact.get("directory_manifest"):
			actual = check_manifest(path, GAME)
		else:
			if not path.is_file():
				raise ValueError(f"Missing retained artifact: {path}")
			actual = digest(path)
		if actual != artifact["sha256"]:
			raise ValueError(f"Changed retained artifact: {path}")


def verify_callouts() -> None:
	manuals, reviews = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	drawing_callouts.verify_retained(load_json(CALLOUT_SEED), ROOT, Path(manuals) if manuals else None, Path(reviews) if reviews else None)


def build() -> tuple[dict, dict]:
	definition = load_json(SEED)
	if definition["machine"]["id"] != MACHINE_ID:
		raise ValueError("Wrong machine seed")
	verify_excerpts(definition)
	sources = {source["id"]: source for source in definition["sources"]}
	if sources.get(CALLOUTS, {}).get("sha256") != digest(CALLOUT_SEED):
		raise ValueError("The drawing callout source record does not pin the committed callout seed")
	for group, addresses in EXPECTED.items():
		actual = {d["binding"]["device"] for d in definition["inputs"] + definition["outputs"] if d["binding"]["group"] == group}
		if actual != addresses:
			raise ValueError(f"Incomplete controller address inventory: {group}")
	photos = load_json(PHOTO_SEED)
	if photos["machine_id"] != MACHINE_ID:
		raise ValueError("Wrong photograph seed")
	for view, record in [*photos["photographs"].items(), *photos["glass_stop"].items()]:
		pinned = sources.get(record["source"], {})
		if pinned.get("sha256") != record["sha256"] or f"/{record['path']}." not in pinned["locator"]:
			raise ValueError(f"The source record of the {view} photograph does not pin it")
	photo_check = apply_photographs(definition)
	decisions = drawing_callouts.apply_to_definition(definition, load_json(CALLOUT_SEED), CALLOUTS)["placements"]
	for device in definition["inputs"] + definition["outputs"]:
		for placement in (device.get("spatial") or {}).get("placements", []):
			# A placement the photographs already settled still cites the callout that agrees with it.
			refs = placement["provenance"]["source_refs"]
			if decisions.get(placement["id"], {}).get("agrees") and CALLOUTS not in refs:
				refs.append(CALLOUTS)
		if ", so this placement stays validated." in device["physical"].get("notes", ""):
			if not {p["id"] for p in device["spatial"]["placements"]} <= set(photo_check["confirmed"]) | set(photo_check["measured"]):
				raise ValueError(f"{device['id']} is validated without a photograph")
			device["physical"]["notes"] = device["physical"]["notes"].replace(", so this placement stays validated.", "; the photographs confirm this placement instead.")
	errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", str(SEED)) + validate_machine(definition, ROOT)
	if errors:
		raise ValueError("Invalid reviewed seed: " + "; ".join(errors))
	for device in definition["inputs"] + definition["outputs"]:
		for placement in (device.get("spatial") or {}).get("placements", []):
			pid = placement["id"]
			if pid not in photo_check["confirmed"] and pid not in photo_check["measured"] and pid not in photo_check["glass_stop"]["lamps"] and not decisions.get(pid, {}).get("agrees"):
				raise ValueError(f"{pid} has no comparison of its own")
	return definition, photo_check


def segment_distance(point: photo_fit.Point, first: photo_fit.Point, last: photo_fit.Point) -> float:
	along = (last[0] - first[0], last[1] - first[1])
	share = ((point[0] - first[0]) * along[0] + (point[1] - first[1]) * along[1]) / (along[0] ** 2 + along[1] ** 2)
	share = min(1.0, max(0.0, share))
	return photo_fit.distance(point, (first[0] + share * along[0], first[1] + share * along[1]))


class Photographs:
	"""The playfield photographs, each fitted to the table and checked before anything is read from it."""

	def __init__(self, seed: dict[str, Any], table: dict[int, tuple[float, float]], callouts: dict[str, Any]) -> None:
		self.views = seed["photographs"]
		if set(self.views) != set(VIEWS):
			raise ValueError("The photograph seed does not hold the five fitted photographs")
		self.fits: dict[str, tuple[float, ...]] = {}
		self.hulls: dict[str, list[photo_fit.Point]] = {}
		self.controls: dict[str, dict[str, float]] = {}
		for view in VIEWS:
			record = self.views[view]
			pairs = {f"lamp {number}": (tuple(pixel), table[int(number)]) for number, pixel in record["inserts"].items()}
			if view != "board":
				# Cut-outs and corners the table does not model are carried over from the reproduction board.
				for kind in ("cut_outs", "corners"):
					for name, pixel in record.get(kind, {}).items():
						pairs[name] = (tuple(pixel), photo_fit.apply(self.fits["board"], self.views["board"][kind][name]))
			errors = dict(zip(pairs, photo_fit.leave_one_out(list(pairs.values()))))
			for name, error in errors.items():
				if error > LIMITS["control"]:
					raise ValueError(f"{name} does not fit the {view} photograph: {error:.4f}")
			self.controls[view] = errors
			self.fits[view] = photo_fit.fit(pairs.values())
			outline = [photo_fit.apply(self.fits[view], pixel) for points in record.get("edges", {}).values() for pixel in points]
			if view == "board":
				outline += [photo_fit.apply(self.fits[view], pixel) for pixel in record["corners"].values()]
			self.hulls[view] = photo_fit.convex_hull([known for _, known in pairs.values()] + outline)
		self.outline = self.board_outline()
		page = callouts["pages"]["folio-48"]
		self.drawing = drawing_callouts.fit([(c["pixel"], c["xy"]) for c in page["controls"]])
		self.caps = {read["label"]: read["pixel"] for read in page["reads"] if read["label"] in {"SOL1", "SOL2", "SOL5", "SOL6"}}
		# The two triangles of each number on the drawing, the rear one first.
		self.triangles: dict[str, list[tuple[int, int]]] = {}
		for read in page["reads"]:
			for x, y in re.findall(r"triangle (?:insert )?centre about \((\d+),(\d+)\)", read.get("note", "")):
				self.triangles.setdefault(read["label"], []).append((int(x), int(y)))
		for centres in self.triangles.values():
			centres.sort(key=lambda centre: centre[1])

	def board_outline(self) -> dict[str, Any]:
		"""The board's edges, which no fit uses: the photographs must agree on them and put them at the table's bounds."""
		result = {}
		for side, axis, bound in (("left", 0, 0), ("right", 0, 1), ("front", 1, 1)):
			reads = {view: [photo_fit.apply(self.fits[view], pixel)[axis] for pixel in self.views[view]["edges"][side]] for view in VIEWS if side in self.views[view].get("edges", {})}
			values = [value for points in reads.values() for value in points]
			middle = (min(values) + max(values)) / 2
			if len(reads) < 2 or max(values) - middle > LIMITS["outline"]:
				raise ValueError(f"The photographs disagree on the board's {side} edge")
			if max(abs(value - bound) for value in values) > LIMITS["frame"]:
				raise ValueError(f"The board's {side} edge is not at the table's bound")
			result[side] = {"axis": "xy"[axis], "from": round(min(values), 4), "to": round(max(values), 4), "photographs": sorted(reads)}
		return result

	def points(self, view: str, reading: Any) -> list[tuple[float, float]]:
		pixels = [reading] if isinstance(reading, list) else next(iter(reading.values()))
		result = [photo_fit.apply(self.fits[view], pixel) for pixel in pixels]
		if not all(photo_fit.inside(point, self.hulls[view]) for point in result):
			raise ValueError(f"A reading lies outside the checked part of the {view} photograph: {reading}")
		return result

	def position(self, view: str, reading: Any) -> tuple[float, float]:
		found = self.points(view, reading)
		return sum(p[0] for p in found) / len(found), sum(p[1] for p in found) / len(found)

	def triangle(self, pid: str) -> dict[str, Any]:
		"""The one triangle of the drawing that belongs to a light show placement: its number, then rear or front."""
		number, which = re.fullmatch(r"relay\.aux-lamp-a\.light-show-(\d+)([ab])", pid).groups()
		centres = self.triangles.get(f"#{number}", [])
		if len(centres) != 2:
			raise ValueError(f"The drawing does not show two triangles #{number}")
		return {"label": f"#{number}", "triangle": list(centres["ab".index(which)])}

	def distance(self, view: str, reading: Any, point: photo_fit.Point) -> float:
		if view == "drawing":
			if isinstance(reading, dict):
				return photo_fit.distance(drawing_callouts.apply(self.drawing, reading["triangle"]), point)
			return photo_fit.distance(drawing_callouts.apply(self.drawing, self.caps[reading]), point)
		if view == "bracket":
			view = "underside"
		if isinstance(reading, dict) and "segment" in reading:
			return segment_distance(point, *self.points(view, reading))
		return photo_fit.distance(self.position(view, reading), point)


class Camera:
	"""Where a photograph of a complete machine was taken from, worked out from controls that lie on the board.

	The lens axis is taken to pass through the middle of the picture. Lengths are in thousands of table units,
	the third axis points down into the cabinet.
	"""

	def __init__(self, record: dict[str, Any], controls: list[tuple[photo_fit.Point, photo_fit.Point]]) -> None:
		self.middle = [size / 2 for size in record["pixels"]]
		pairs = [((known[0] * WIDTH, known[1] * HEIGHT), (pixel[0] - self.middle[0], pixel[1] - self.middle[1])) for pixel, known in controls]
		h = photo_fit.fit(pairs)
		across, along, origin = [h[0], h[3], h[6]], [h[1], h[4], h[7]], [h[2], h[5], h[8]]
		# The board's two directions are seen at the same scale, which fixes the focal length.
		self.focal = ((along[0] ** 2 + along[1] ** 2 - across[0] ** 2 - across[1] ** 2) / (across[2] ** 2 - along[2] ** 2)) ** 0.5
		across, along, origin = ([v[0] / self.focal, v[1] / self.focal, v[2]] for v in (across, along, origin))
		scale = (sum(v * v for v in across) * sum(v * v for v in along)) ** 0.25
		across, along, origin = ([v / scale for v in values] for values in (across, along, origin))
		self.axes = [across, along, cross(across, along)]
		self.place = [-v for v in self.turn(origin)]

	def turn(self, vector: list[float]) -> list[float]:
		"""A direction seen by the camera, in the directions of the table."""
		first, second, third = self.axes
		volume = dot(first, cross(second, third))
		return [dot(vector, cross(second, third)) / volume, dot(vector, cross(third, first)) / volume, dot(vector, cross(first, second)) / volume]

	def sight_line(self, pixel: photo_fit.Point) -> list[float]:
		line = self.turn([(pixel[0] - self.middle[0]) / self.focal, (pixel[1] - self.middle[1]) / self.focal, 1.0])
		length = dot(line, line) ** 0.5
		return [v / length for v in line]


def dot(first: list[float], second: list[float]) -> float:
	return sum(a * b for a, b in zip(first, second))


def cross(a: list[float], b: list[float]) -> list[float]:
	return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def meeting_point(lines: list[tuple[list[float], list[float]]]) -> tuple[tuple[float, float], float, float]:
	"""Where sight lines meet: the normalized place, the height above the board in table units, and the largest miss in board widths."""
	normal, right = [[0.0] * 3 for _ in range(3)], [0.0] * 3
	for place, line in lines:
		for i in range(3):
			for j in range(3):
				share = (i == j) - line[i] * line[j]
				normal[i][j] += share
				right[i] += share * place[j]
	columns = list(zip(*normal))
	volume = dot(columns[0], cross(columns[1], columns[2]))
	point = [dot(right, cross(columns[1], columns[2])) / volume, dot(columns[0], cross(right, columns[2])) / volume, dot(columns[0], cross(columns[1], right)) / volume]
	misses = [cross(line, [p - q for p, q in zip(point, place)]) for place, line in lines]
	unit = photo_fit.PIXEL_SCALE
	return (point[0] * unit / WIDTH, point[1] * unit / HEIGHT), -point[2] * unit, max(dot(m, m) ** 0.5 for m in misses) * unit / WIDTH


def place_glass_stop(seed: dict[str, Any], definition: dict[str, Any], photographs: Photographs) -> dict[str, Any]:
	"""Place the ten lamps of the upright panel behind the board from three photographs of complete machines."""
	views, table = seed["glass_stop"], table_points(definition)
	if {view: " ".join(sorted(record["inserts"], key=int)) for view, record in views.items()} != GLASS_STOP_CONTROLS:
		raise ValueError("The Glass Stop photographs do not hold every insert")
	if any(len(record["lamps"]) != len(GLASS_STOP) for record in views.values()):
		raise ValueError("A Glass Stop photograph does not show ten lamps")
	if {view: record["pixels"] for view, record in views.items()} != GLASS_STOP_PIXELS:
		raise ValueError("The size of a Glass Stop photograph is wrong")
	board = photographs.views["board"].get("marks", {})
	if set(board) != MARKS or any(set(record.get("marks", {})) != (MARKS if view == "above" else set()) for view, record in views.items()):
		raise ValueError("The Glass Stop photographs do not hold every printed mark")
	controls, cameras = {}, {}
	for view, record in views.items():
		pairs = {f"lamp {number}": (tuple(pixel), table[int(number)]) for number, pixel in record["inserts"].items()}
		pairs |= {name: (tuple(pixel), photo_fit.apply(photographs.fits["board"], board[name])) for name, pixel in record.get("marks", {}).items()}
		if len({pixel for pixel, _ in pairs.values()}) != len(pairs):
			raise ValueError(f"Two controls share a place in the {view} Glass Stop photograph")
		controls[view] = dict(zip(pairs, photo_fit.leave_one_out(list(pairs.values()))))
		for name, error in controls[view].items():
			if error > LIMITS["control"]:
				raise ValueError(f"{name} does not fit the {view} Glass Stop photograph: {error:.4f}")
		cameras[view] = Camera(record, list(pairs.values()))
	devices = {d["id"]: d for d in definition["inputs"] + definition["outputs"]}
	known = {p["id"]: (p["x"], p["y"]) for d in devices.values() for p in (d.get("spatial") or {}).get("placements", [])}

	def meet(name: str, pixels: dict[str, Any]) -> tuple[tuple[float, float], float, float]:
		found = meeting_point([(cameras[view].place, cameras[view].sight_line(pixel)) for view, pixel in pixels.items()])
		if found[2] > LIMITS["sight lines"]:
			raise ValueError(f"The sight lines of {name} do not meet: {found[2]:.4f}")
		return found

	raised = {}
	for pid, count in RAISED.items():
		pixels = {view: record["raised"][pid] for view, record in views.items() if pid in record["raised"]}
		if len(pixels) != count:
			raise ValueError(f"{pid} is not read in {count} Glass Stop photographs")
		point, height, _ = meet(pid, pixels)
		raised[pid] = {"distance": round(photo_fit.distance(point, known[pid]), 4), "height": round(height)}
		if raised[pid]["distance"] > LIMITS["raised part"]:
			raise ValueError(f"The Glass Stop photographs put {pid} elsewhere: {raised[pid]['distance']}")
	found = [meet(pid, {view: record["lamps"][index] for view, record in views.items()}) for index, pid in enumerate(GLASS_STOP)]
	plane = sum(point[1] for point, _, _ in found) / len(found)
	first, last = found[0][0][0], found[-1][0][0]
	lamps, placements = {}, devices["relay.aux-lamp-a"]["spatial"]["placements"]
	for index, (pid, (point, height, miss)) in enumerate(zip(GLASS_STOP, found)):
		even = first + (last - first) * index / (len(found) - 1)
		if max(abs(point[0] - even), abs(point[1] - plane)) > LIMITS["row"]:
			raise ValueError(f"{pid} does not stand in the even row of the others")
		if photo_fit.distance((point[0], plane), seed["places"][pid]) > LIMITS["place"]:
			raise ValueError(f"{pid} is not at its place")
		lamps[pid] = {"from_left": index + 1, "height": round(height), "miss": round(miss, 4), "off_row": round(max(abs(point[0] - even), abs(point[1] - plane)), 4)}
	for pid in sorted(GLASS_STOP, key=lambda name: int(name.rsplit("-", 1)[1])):
		point = found[GLASS_STOP.index(pid)][0]
		placements.append({"id": pid, "role": "effect", "space": "playfield", "x": round(point[0], 3), "y": round(plane, 3), "provenance": {"status": "validated", "source_refs": [record["source"] for record in views.values()]}})
	return {"focal_lengths": {view: round(camera.focal) for view, camera in cameras.items()}, "photograph_sha256": {view: record["sha256"] for view, record in views.items()}, "controls": {view: {name: round(value, 4) for name, value in errors.items()} for view, errors in controls.items()}, "raised_parts": raised, "lamps": lamps}


def table_points(definition: dict) -> dict[int, tuple[float, float]]:
	"""Where the table puts each controlled lamp: the centre of its insert or of its pop bumper."""
	return {d["binding"]["device"]: (p["x"], p["y"]) for d in definition["outputs"] if d["binding"]["group"] == "pinmame.output.lamp" and d["kind"] == "lamp" for p in (d.get("spatial") or {}).get("placements", [])[:1]}


def apply_photographs(definition: dict) -> dict[str, Any]:
	"""Validate the table placements the photographs confirm and add or move the ones they measure."""
	seed = load_json(PHOTO_SEED)
	if {view: (" ".join(sorted(record["inserts"], key=int)), len(record.get("cut_outs", {})), len(record.get("corners", {}))) for view, record in seed["photographs"].items()} != CONTROLS:
		raise ValueError("The photograph seed does not hold every control")
	photographs = Photographs(seed, table_points(definition), load_json(CALLOUT_SEED))
	for device in definition["inputs"] + definition["outputs"]:
		for placement in (device.get("spatial") or {}).get("placements", []):
			if not placement["id"].startswith(device["id"] + "."):
				raise ValueError(f"{placement['id']} does not belong to {device['id']}")
	devices = {d["id"]: d for d in definition["inputs"] + definition["outputs"]}
	placements = {p["id"]: p for d in devices.values() for p in (d.get("spatial") or {}).get("placements", [])}
	source = {view: photographs.views[view]["source"] for view in VIEWS} | {"drawing": "manual.robo-war-part-2", "bracket": photographs.views["underside"]["source"]}
	for device in devices.values():
		here = {p["id"] for p in (device.get("spatial") or {}).get("placements", [])}
		if device["kind"] == "lamp" and len(here) > 1 and not here <= set(MEASURED):
			raise ValueError(f"{device['id']} has more placements than its insert confirms")
	measured_ids = {row["placement"] for row in seed["measured"]}
	if set(seed["confirmed"]) != set(CONFIRMED) or measured_ids != set(MEASURED) or len(seed["measured"]) != len(MEASURED):
		raise ValueError(f"The photograph seed does not hold every reading: {sorted((set(seed['confirmed']) ^ set(CONFIRMED)) | (measured_ids ^ set(MEASURED)))}")
	if set(seed["places"]) != set(MEASURED) | set(GLASS_STOP):
		raise ValueError("The list of places does not hold every measured placement")
	confirmed = {pid: {"part": row["part"], "readings": row["readings"]} for pid, row in seed["confirmed"].items()}
	for number in table_points(definition):
		device = next(d for d in devices.values() if d["binding"] == {"group": "pinmame.output.lamp", "device": number})
		for placement in device["spatial"]["placements"]:
			if placement["id"] not in measured_ids:
				readings = {view: photographs.views[view]["inserts"][str(number)] for view in VIEWS if str(number) in photographs.views[view]["inserts"]}
				confirmed[placement["id"]] = {"part": "pop bumper opening" if number in (45, 46, 47) else "insert", "readings": readings, "control": f"lamp {number}"}
	result: dict[str, Any] = {"confirmed": {}, "measured": {}}
	for pid, row in sorted(confirmed.items()):
		placement = placements[pid]
		point = (placement["x"], placement["y"])
		if len(row["readings"]) < 2 or not {"board", "underside"} & set(row["readings"]):
			raise ValueError(f"{pid} needs a bare board and a second photograph")
		# An insert that holds a fit is compared with a fit the other controls make without it.
		if pid in CONFIRMED and set(row["readings"]) != set(CONFIRMED[pid].split(", ")):
			raise ValueError(f"{pid} is not read in {CONFIRMED[pid]}")
		distances = {view: photographs.controls[view][row["control"]] if "control" in row else photographs.distance(view, reading, point) for view, reading in row["readings"].items()}
		if max(distances.values()) > LIMITS["table"]:
			raise ValueError(f"The photographs do not confirm {pid}: {distances}")
		placement["provenance"] = {"status": "validated", "source_refs": placement["provenance"]["source_refs"] + [source[view] for view in distances]}
		result["confirmed"][pid] = {"part": row["part"]} | {view: round(value, 4) for view, value in distances.items()}
	for row in seed["measured"]:
		pid, view = row["placement"], row["photograph"]
		if not pid.startswith(row["device"] + "."):
			raise ValueError(f"{pid} does not belong to {row['device']}")
		position = photographs.position(view, row["reading"])
		if row["device"] == "relay.aux-lamp-a" and row["checks"].get("drawing") != photographs.triangle(pid):
			raise ValueError(f"{pid} is not compared with its own triangle")
		if pid in DOMES and row["checks"].get("drawing") != DOMES[pid]:
			raise ValueError(f"{pid} is not compared with its own callout")
		if "bracket" in row["checks"] and pid not in BRACKETED:
			raise ValueError(f"{pid} has no bracket to compare")
		if not {source[other] for other in row["checks"]} - {source[view]}:
			raise ValueError(f"{pid} has no second source to compare")
		if {view, *row["checks"]} != set(MEASURED[pid].split(", ")):
			raise ValueError(f"{pid} is not read in {MEASURED[pid]}")
		distances = {other: photographs.distance(other, reading, position) for other, reading in row["checks"].items()}
		if any(value > LIMITS[other if other in {"drawing", "bracket"} else "photographs"] for other, value in distances.items()):
			raise ValueError(f"The photographs disagree on {pid}: {distances}")
		if photo_fit.distance(position, seed["places"][pid]) > LIMITS["place"]:
			raise ValueError(f"{pid} is not at its place")
		placement = {
			"id": pid, "role": row["role"], "space": "playfield", "x": round(position[0], 3), "y": round(position[1], 3),
			"provenance": {"status": "validated", "source_refs": [source[view]] + sorted({source[other] for other in distances} - {source[view]})},
		}
		if pid in placements:
			placements[pid].clear()
			placements[pid].update(placement)
		else:
			spatial = devices[row["device"]].setdefault("spatial", {"status": "observed", "placements": []})
			spatial["placements"].append(placement)
		result["measured"][pid] = {"part": row["part"], "photograph": view} | {other: round(value, 4) for other, value in distances.items()}
	result["glass_stop"] = place_glass_stop(seed, definition, photographs)
	for device in devices.values():
		spatial = device.get("spatial") or {}
		if spatial.get("placements"):
			spatial["status"] = "validated" if all(p["provenance"]["status"] == "validated" for p in spatial["placements"]) else "observed"
	parts = {}
	if set(seed["parts"]) != COMPARED:
		raise ValueError("The photograph seed does not compare every bracket")
	for name, reads in seed["parts"].items():
		first, second = photographs.position("underside", reads["underside"]), photographs.position("wired", reads["wired"])
		parts[name] = round(photo_fit.distance(first, second), 4)
		if parts[name] > LIMITS["photographs"]:
			raise ValueError(f"The photographs disagree on the {name}")
	return result | {
		"limits": LIMITS, "seed": PHOTO_SEED.relative_to(ROOT).as_posix(), "seed_sha256": digest(PHOTO_SEED),
		"photograph_sha256": {view: photographs.views[view]["sha256"] for view in VIEWS},
		"controls": {view: {name: round(value, 4) for name, value in errors.items()} for view, errors in photographs.controls.items()},
		"board_outline": photographs.outline, "parts": parts,
	}


def callout_check(definition: dict) -> dict:
	seed = load_json(CALLOUT_SEED)
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition))
	return drawing_callouts.summary(seed, decisions, CALLOUT_SEED.relative_to(ROOT).as_posix(), digest(CALLOUT_SEED))


def callout_sentence(check: dict) -> str:
	rest: dict[str, set[int]] = {}
	for item in check["not_validated"].values():
		prefix = item["label"].rstrip("0123456789")
		rest.setdefault(KINDS[prefix], set()).add(int(item["label"][len(prefix):]))
	parts = [f"{kind}{'' if len(numbers) == 1 else 'es' if kind == 'switch' else 's'} {', '.join(str(n) for n in sorted(numbers))}" for kind, numbers in sorted(rest.items())]
	left = f" Beyond that limit, each settled by the photographs instead: {'; '.join(parts)}." if parts else ""
	return (f"A factory location-drawing callout check validates {check['validated']} of the {check['checked']} placements it covers: "
	        "every callout on the folio 48 playboard drawing was read independently, the page was fitted against its three pop-bumper caps "
	        "and two flipper pivots and against its other callouts, and a placement validates when its own callout lands within 0.07 "
	        f"normalized under both fits (`{check['seed']}`).{left}")


def audit(definition: dict, check: dict, photo_check: dict) -> dict:
	seed = load_json(AUDIT_SEED)
	if seed.get("machine_id") != MACHINE_ID or seed.get("format") != "pinmame-spatial-audit":
		raise ValueError("Wrong spatial evidence seed")
	groups = ("inputs", "outputs", "displays")
	placed = [d for group in groups for d in definition[group] if (d.get("spatial") or {}).get("placements")]
	placements = [p for d in placed for p in d["spatial"]["placements"]]
	open_ids = [d["id"] for group in groups for d in definition[group] if d.get("availability", "used") in {"used", "optional"} and "spatial" not in d]
	if open_ids or any(p["provenance"]["status"] != "validated" for p in placements):
		raise ValueError(f"The spatial audit has open placements: {open_ids}")
	return {
		**seed, "drawing_callout_check": check, "photo_check": photo_check,
		"placed_device_count": len(placed), "placement_count": len(placements), "source_seed_sha256": digest(AUDIT_SEED),
	}


def audit_markdown(record: dict) -> bytes:
	check, photos = record["drawing_callout_check"], record["photo_check"]
	columns = [*VIEWS, "bracket", "drawing"]
	rows = ["# Robo-War spatial evidence", "", "Coverage: **author-ready**. " + record["promotion_decision"], "", record["coordinate_convention"], "",
	        f"{record['placement_count']} placements on {record['placed_device_count']} devices, all validated. The folio 48 callout check agrees with {check['validated']} of the {check['checked']} it covers, "
	        f"the photographs confirm {len(photos['confirmed'])} table positions, and {len(photos['measured'])} positions are measured in a photograph and {len(photos['glass_stop']['lamps'])} from three together.", "",
	        "## Evidence and transformation", "", record["method"], ""]
	rows.extend("- " + item for item in record["projections"])
	limits = photos["limits"]
	rows.extend(["", "## Photographs", "",
	             "| Photograph | Controls | Largest leave-one-out distance |", "| --- | ---: | ---: |"])
	rows.extend(f"| {view} | {len(photos['controls'][view])} | {max(photos['controls'][view].values()):.4f} |" for view in VIEWS)
	rows.extend(["", f"Distances are normalized. The build stops when a control lies more than {limits['control']} from where the others put it, when a table position lies more than {limits['table']} "
	             f"from its hole or slot, when two photographs place one part more than {limits['photographs']} apart, when a dome's socket or a light show lamp lies more than {limits['drawing']} from its cap or triangle on the factory drawing, "
	             f"when a contact lies more than {limits['bracket']} from its bracket on the bare underside, when a measured part lies more than {limits['place']} from its place in the excerpt, "
	             f"when an edge of the board lies more than {limits['frame']} from the table's bound or more than {limits['outline']} from the middle of its readings, "
	             "or when a reading lies outside the outline of the points that check its photograph. Those points are the controls and the board's own edges, which no fit uses.", "",
	             "| Board edge | Read at | Photographs |", "| --- | --- | --- |"])
	rows.extend(f"| {side} | {row['axis']} {row['from']} to {row['to']} | {', '.join(row['photographs'])} |" for side, row in photos["board_outline"].items())
	rows.extend(["", "| Assembly seen as an outline on the bare underside and fitted in the wired one | Distance |", "| --- | ---: |"])
	rows.extend(f"| {name} | {value:.4f} |" for name, value in photos["parts"].items())
	stop = photos["glass_stop"]
	rows.extend(["", "## Glass Stop lamps", "", "The ten lamps stand in an upright panel behind the board, above its plane, so one photograph does not place them. Three photographs of complete machines do: the inserts on the board, and in the view from above five marks printed on it, show where each camera stood, "
	             f"and a part lies where its sight lines meet. The build stops when one of these controls lies more than {limits['control']} from where the others put it, when a line misses that point by more than {limits['sight lines']}, when a part whose place on the board is known lands more than {limits['raised part']} from it, "
	             f"or when a lamp lies more than {limits['row']} from an even, straight row. All ten are placed on the plane of the panel, the mean of their y. Heights are in table units of about 0.5 mm.", "",
	             "| Photograph | Controls | Largest distance from where the others put it |", "| --- | ---: | ---: |"])
	rows.extend(f"| {view} | {len(errors)} | {max(errors.values()):.4f} |" for view, errors in stop["controls"].items())
	rows.extend(["", "| Known part, its top | Distance from its place | Height |", "| --- | ---: | ---: |"])
	rows.extend(f"| `{pid}` | {row['distance']:.4f} | {row['height']} |" for pid, row in stop["raised_parts"].items())
	rows.extend(["", "| Lamp, from the left | Largest miss of a sight line | From the even row | Height |", "| --- | ---: | ---: | ---: |"])
	rows.extend(f"| `{pid}` | {row['miss']:.4f} | {row['off_row']:.4f} | {row['height']} |" for pid, row in stop["lamps"].items())
	for title, key in (("Table positions the photographs confirm", "confirmed"), ("Positions measured in a photograph", "measured")):
		rows.extend(["", f"## {title}", "", "| Placement | Part | " + ("Measured in | " if key == "measured" else "") + " | ".join(columns) + " |", "| --- | --- | " + ("--- | " if key == "measured" else "") + " | ".join("---:" for _ in columns) + " |"])
		for pid, row in photos[key].items():
			rows.append(f"| `{pid}` | {row['part']} | " + (f"{row['photograph']} | " if key == "measured" else "") + " | ".join(f"{row[c]:.4f}" if c in row else "" for c in columns) + " |")
	rows.append("")
	return "\n".join(rows).encode("utf-8")


def artifacts() -> dict[Path, bytes]:
	definition, photo_check = build()
	record = audit(definition, callout_check(definition), photo_check)
	verify_external(record)
	verify_callouts()
	note = NOTE_SEED.read_text(encoding="utf-8")
	if "{CALLOUT_CHECK}" not in note:
		raise ValueError("The knowledge note seed has no callout check placeholder")
	return {
		READY: canonical_bytes(definition),
		NOTE: note.replace("{CALLOUT_CHECK}", callout_sentence(record["drawing_callout_check"])).encode("utf-8"),
		AUDIT: canonical_bytes(record),
		AUDIT_MD: audit_markdown(record),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true")
	parser.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	if args.check == args.regenerate:
		parser.error("choose --check or --regenerate")
	if PARTIAL.exists():
		raise ValueError("A partial record of the same machine still exists")
	for path, data in artifacts().items():
		if args.check:
			if not path.is_file() or path.read_bytes() != data:
				raise ValueError(f"Curator drift: {path}")
		else:
			if path == READY and path.is_file() and path.read_bytes() != data:
				raise ValueError("Refusing to overwrite the author-ready record; remove it first to replace it deliberately")
			write_bytes(path, data)
	print("Robo-War: checked" if args.check else "Robo-War: regenerated")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

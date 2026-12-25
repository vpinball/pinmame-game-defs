#!/usr/bin/env python3
"""Measure placements of Elvira and the Party Monsters on photographs of its boards and machines.

``tools/seeds/bally/elvira-and-the-party-monsters-1989-photo-register.json`` holds the pixel reads of the flat pictures. The frame is
the scan of a real board that the retained table uses as its playfield picture; every other picture is fitted to holes, inserts and
fasteners read on that scan. ``tools/playfield_register.py`` does the arithmetic and states the rules for ``positions``. Beside them:

``drawn``      the two switch wires that the switch location drawing draws at the lock guide. Its controls must enclose them.
               A photograph of a machine shows both above the board and must not contradict the drawing.
``apart``      a bulb whose socket stands differently on two machines: the middle of both reads, never validated.
``slots``      slots of the board, read on the scan and on the bare underside, as landmarks.
``rear_edge``  the board's rear edge on the scan, where the back panel stands.

``-cameras.json`` holds photographs of raised parts for ``tools/photo_cameras.py``, with y counted from the rear edge, and under
``single`` one photograph each of two more machines, with a camera of its own. Such a photograph gives the x of a part known to stand
on the back panel, or checks a raised part at the height that the other machine gave it; ``sk-lock`` checks the two drawn wires.

The panel's general-illumination bulb has both sources that a back-panel part needs. The three Dead Head lamps do not: the plate hides
them on every machine photographed twice. One photograph of a machine without the plate and a loose panel, fitted to the panel's points
that the cameras located, show them; both are reported and the lamps stay ``observed``.

    python tools/elvira_register.py [--images] [--stability]
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from bally_board_register import verify_images  # noqa: E402
from playfield_register import HOLD_OUT, MIN_CONTROLS, distance, evaluate, homography, hull, inside, project  # noqa: E402

SEEDS = ROOT / "tools" / "seeds" / "bally"
SEED = SEEDS / "elvira-and-the-party-monsters-1989-photo-register.json"
CAMERAS = SEEDS / "elvira-and-the-party-monsters-1989-cameras.json"
SCAN, DRAWING = "board-scan", "switch-drawing"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT"}
# Raised parts and the placement each gives. The two plates and the blade are the middles of their ends.
RAISED = {
	"device.skull-house-flashers.emitter": "skull-flasher", "lamp.matrix-17.emitter": "eye-1", "lamp.matrix-18.emitter": "eye-2",
	"switch.matrix-31.sensor": "ramp-switch-blade", "switch.matrix-55.sensor": "plate-1", "switch.matrix-56.sensor": "plate-2",
}
PANEL_BULB = "device.playfield-gi-relay.emitter.29"
# The lock switches' wires cross the path of the ball, whose centre rolls this high above the board.
BALL_RADIUS = 27
PANEL_LAMPS = {"lamp.matrix-57.emitter": "lamp-1", "lamp.matrix-58.emitter": "lamp-2", "lamp.matrix-59.emitter": "lamp-3"}

Point = tuple[float, float]


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def _pairs(seed: dict[str, Any], key: str) -> list[tuple[Point, Point]]:
	scan = seed["pages"][SCAN]
	size = scan["image"]["width"], scan["image"]["height"]
	return [(tuple(item["pixel"]), tuple(p / s for p, s in zip(scan["reads"][item["read"]]["pixel"], size))) for item in seed["pages"][key]["controls"]]


def _held_out(pairs: list[tuple[Point, Point]], pixel: Point) -> tuple[Point, bool]:
	"""Where a page puts a pixel without the controls beside it, and whether the others enclose it."""
	here = project(homography(pairs), pixel)
	kept = [pair for pair in pairs if distance(pair[1], here) >= HOLD_OUT]
	return project(homography(kept), pixel), len(kept) >= MIN_CONTROLS and inside(pixel, hull([p for p, _ in kept]))


def _on_scan(seed: dict[str, Any], read: str) -> Point:
	scan = seed["pages"][SCAN]
	x, y = scan["reads"][read]["pixel"]
	return x / scan["image"]["width"], y / scan["image"]["height"]


def _plane(pairs: list[tuple[Point, float]]) -> list[float]:
	"""Least-squares coefficients of x = a * px + b * py + c."""
	rows = [(px / 1000, py / 1000, 1.0) for (px, py), _ in pairs]
	matrix = [[sum(row[i] * row[j] for row in rows) for j in range(3)] for i in range(3)]
	return photo_cameras._linear(matrix, [sum(row[i] * x for row, (_, x) in zip(rows, pairs)) for i in range(3)])


def camera_objects(seed: dict[str, Any], rear: float) -> dict[str, Point]:
	"""The scan's points as controls of the cameras, with y counted from the rear edge of the board."""
	return {f"scan.{name}": (point[0], point[1] - rear) for name in seed["pages"][SCAN]["reads"] for point in [_on_scan(seed, name)]}


class Single:
	"""One photograph of one machine with a camera of its own."""

	def __init__(self, photo: dict[str, Any], objects: dict[str, Point], bounds: tuple[float, float], pixel_limit: float) -> None:
		self.photo, self.bounds, self.size = photo, bounds, (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		if len(controls) < photo_cameras.MIN_CONTROLS:
			raise ValueError("too few controls")
		self.camera = photo_cameras.solve_camera(photo["start"], self.size, controls)
		offsets = [math.dist(photo_cameras.image_of(self.camera, self.size, point), pixel) for pixel, point in controls]
		if max(offsets) > pixel_limit:
			raise ValueError(f"a control lies {max(offsets):.1f} pixels from its image")
		self.figures = {"controls": len(controls), "largest_pixels": round(max(offsets), 1), "rms_pixels": round(math.sqrt(sum(o * o for o in offsets) / len(offsets)), 1)}

	def on_panel(self, read: str, reads: str = "reads") -> tuple[float, float]:
		"""x and height of a read on the upright plane through the board's rear edge."""
		pixel = self.photo[reads][read]

		def residuals(free: list[float]) -> list[float]:
			seen = photo_cameras.image_of(self.camera, self.size, [free[0], 0.0, free[1]])
			return [seen[0] - pixel[0], seen[1] - pixel[1]]
		x, z = photo_cameras.least_squares(residuals, [self.bounds[0] / 2, -100.0], [1.0, 1.0])
		return x / self.bounds[0], -z

	def at_height(self, read: str, height: float) -> Point:
		x, y, _ = photo_cameras.locate_level(self.camera, self.size, tuple(self.photo["reads"][read]), height, self.bounds)
		return x, y


def panel_lamps(seed: dict[str, Any], walls: dict[str, float], machine: Single) -> dict[str, dict[str, Any]]:
	"""The Dead Head lamps on the photograph that shows them, and on the loose panel fitted to the cameras' points."""
	loose = seed["loose_panel"]
	pairs = [(tuple(pixel), walls[name]) for name, pixel in loose["reads"].items() if name in walls]
	a, b, c = _plane(pairs)
	misses = [abs(a * px / 1000 + b * py / 1000 + c - x) for (px, py), x in pairs]
	result = {}
	for placement, name in PANEL_LAMPS.items():
		px, py = loose["reads"][name]
		seen, other = machine.on_panel(name)[0], a * px / 1000 + b * py / 1000 + c
		result[placement] = {"x": round(seen, 3), "loose_panel_x": round(other, 3), "apart": round(abs(seen - other), 4), "status": "observed"}
	return {"lamps": result, "fit": {"points": len(pairs), "largest": round(max(misses), 4)}}


def measure(seed: dict[str, Any], photos: dict[str, Any]) -> dict[str, Any]:
	"""Evaluate both seeds; raises on any claim that the reads do not support."""
	limit = seed["limit"]
	result = evaluate(seed, {})
	for name, item in result["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: no controls enclose it")
		item["status"] = "validated"
	result["drawn"], result["apart"], result["slots"] = {}, {}, {}
	for name, read in seed["drawn"].items():
		here, enclosed = _held_out(_pairs(seed, DRAWING), tuple(seed["pages"][DRAWING]["reads"][read]["pixel"]))
		if not enclosed:
			raise ValueError(f"{name}: the drawing's controls do not enclose it")
		result["drawn"][name] = {"x": round(here[0], 3), "y": round(here[1], 3), "status": "validated"}
	for name, item in seed["apart"].items():
		points = [_held_out(_pairs(seed, page), tuple(seed["pages"][page]["reads"][item["read"]]["pixel"])) for page in item["pages"]]
		if len(points) != 2 or not all(enclosed for _, enclosed in points):
			raise ValueError(f"{name}: it needs two pictures that enclose it")
		(first, _), (second, _) = points
		result["apart"][name] = {"x": round((first[0] + second[0]) / 2, 3), "y": round((first[1] + second[1]) / 2, 3), "disagreement": round(distance(first, second), 4), "status": "observed"}
	for name, reads in seed["slots"].items():
		ends = [_on_scan(seed, read) for read in reads]
		other = [project(homography(_pairs(seed, "underside-bare")), tuple(seed["pages"]["underside-bare"]["reads"][read]["pixel"])) for read in reads]
		apart = max(distance(p, q) for p, q in zip(ends, other))
		if apart > limit:
			raise ValueError(f"{name}: two boards have it {apart:.4f} apart")
		result["slots"][name] = {"ends": [[round(v, 3) for v in end] for end in ends], "disagreement": round(apart, 4)}
	(x, rear), (_, front) = result["slots"]["lock-slot"]["ends"]
	for name in ("switch.matrix-50.sensor", "switch.matrix-51.sensor"):
		item = result["positions"][name]
		if not rear < item["y"] < front or abs(item["x"] - x) > limit / 2:
			raise ValueError(f"{name}: its wire does not stand in the lock slot")
	rear = round(sum(_on_scan(seed, read)[1] for read in seed["rear_edge"]) / len(seed["rear_edge"]), 3)
	objects, bounds = camera_objects(seed, rear), tuple(photos["bounds"])
	seen = photo_cameras.evaluate(photos, objects)
	stripped, other, guide = (Single(photos["single"][key], objects, bounds, photos["pixel_limit"]) for key in ("sk", "mo", "sk-lock"))
	for name, read in seed["drawn"].items():
		x, y = guide.at_height(read, BALL_RADIUS)
		item = result["drawn"][name]
		item["photograph_apart"] = round(distance((x, y + rear), (item["x"], item["y"])), 4)
		if item["photograph_apart"] > limit:
			raise ValueError(f"{name}: a photograph puts it {item['photograph_apart']} from the drawing")
	raised = {}
	for placement, name in RAISED.items():
		part = seen["parts"][name]
		raised[placement] = {"x": part["x"], "y": round(part["y"] + rear, 3), "height": part["height"], "largest_pixels": part["largest_pixels"], "part": name, "status": "validated"}
		if name in other.photo["reads"]:
			x, y = other.at_height(name, part["height"])
			raised[placement]["other_machine_apart"] = round(distance((x, y), (part["x"], part["y"])), 4)
	bulb, single = seen["parts"]["panel-bulb"], stripped.on_panel("panel-bulb")[0]
	apart = abs(bulb["x"] - single)
	if apart > min(limit, photos["limit"], 0.02):
		raise ValueError(f"{PANEL_BULB}: the two machines put it at x {bulb['x']} and {single:.3f}")
	walls = {name: part["x"] for name, part in seen["parts"].items() if name.startswith("wall-")}
	lamps = panel_lamps(seed, walls, stripped)
	result["cameras"] = {
		"photos": seen["photos"], "single": {"sk": stripped.figures, "mo": other.figures, "sk-lock": guide.figures}, "rear_edge": rear, "raised": raised, "loose_panel_fit": lamps["fit"],
		"panel": {
			PANEL_BULB: {"x": bulb["x"], "y": rear, "located_y": round(bulb["located_y"] + rear, 3), "other_machine_x": round(single, 3), "apart": round(apart, 4), "status": "validated"},
			**{name: {"y": rear, **item} for name, item in lamps["lamps"].items()},
		},
	}
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every measured placement with its x, y and status."""
	merged: dict[str, dict[str, Any]] = {}
	for group in (result["positions"], result["drawn"], result["apart"], result["cameras"]["raised"], result["cameras"]["panel"]):
		if set(group) & set(merged):
			raise ValueError(f"measured twice: {sorted(set(group) & set(merged))}")
		merged.update(group)
	return merged


def stability(seed: dict[str, Any], photos: dict[str, Any], result: dict[str, Any]) -> dict[str, float]:
	"""How far the raised parts, and the panel's bulb along the panel, move with other reads and with every lens; raises beyond the limit.

	Every photograph takes its own lens, five percent off the best one and as far off as its controls allow; the larger move counts.
	"""
	names = {**{name: place for place, name in RAISED.items()}, "panel-bulb": PANEL_BULB}
	alone = {key: {field: value for field, value in photo.items() if field != "camera"} for key, photo in photos["photos"].items()}
	only = {**photos, "photos": alone, "parts": {name: part for name, part in photos["parts"].items() if name in names}}
	objects = camera_objects(seed, result["cameras"]["rear_edge"])
	moved: dict[str, float] = {}
	for lenses in ({}, {"lens_range": "controls"}):
		for name, item in photo_camera_stability.evaluate(only, objects, **lenses).items():
			figure = max((item["worst_along"], item["mixed_along"]) if name == "panel-bulb" else (item["worst"], item["mixed"]))
			moved[names[name]] = max(moved.get(names[name], 0.0), round(figure, 3))
	if max(moved.values()) > photos["limit"]:
		raise ValueError(f"parts move too far: {moved}")
	return moved


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The register's part of the spatial report."""
	return {
		"back_panel": result["cameras"]["panel"], "bulb_that_stands_differently": result["apart"], "drawn_on_one_drawing_alone": result["drawn"],
		"limit": seed["limit"], "loose_panel_fit": result["cameras"]["loose_panel_fit"], "measured_on_boards": len(result["positions"]),
		"pages": {key: {"image_sha256": page["image"]["sha256"], **result["pages"].get(key, {})} for key, page in seed["pages"].items()},
		"photographs": result["cameras"]["photos"], "raised": result["cameras"]["raised"], "rear_edge": result["cameras"]["rear_edge"],
		"single_photographs": result["cameras"]["single"], "slots": result["slots"],
		"worst_disagreement_of_two_boards": max(check["offset"] for item in result["positions"].values() for check in item["checks"]),
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	parser.add_argument("--stability", action="store_true", help="also move the lenses and reads of the photographs")
	args = parser.parse_args()
	seed, photos = load(), load(CAMERAS)
	result = measure(seed, photos)
	if args.images:
		roots = {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()}
		verify_images(seed, roots)
		verify_images({"pages": {**photos["photos"], **photos["single"], "loose-panel": seed["loose_panel"]}}, roots)
	if args.stability:
		print(stability(seed, photos, result))
	print(f"{len(places(result))} placements measured, {sum(item['status'] == 'validated' for item in places(result).values())} of them validated")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

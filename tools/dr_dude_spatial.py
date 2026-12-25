"""Measured positions of the production Dr. Dude record.

The pinned photo register measures insert outlines, lamp sockets, switch slots and coil openings on the table's flat picture of the
playfield, or on a flat scan of a bare board where the picture does not draw the opening, and compares them with photographs of five
boards. Its landmarks (steps, bolt holes and slit ends at the front of the board, corners of the trough's mounting plate, mounting holes
of the Mixmaster) are measured first and serve photographs of wired undersides and two assembly drawings as controls. An assembly drawing
is to scale, so a similarity ties it to its landmarks; what it draws inside them is validated, anything beyond them only observed. The
factory's lamp location drawing checks the three lamps in the Mixmaster's domes. ``verify`` requires the machine seed and the spatial seed to state exactly what the register gives: a table coordinate stays
when it lies within ``TABLE_AGREEMENT`` of the measurement, otherwise the measurement is recorded.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import bally_board_register
import drawing_callouts
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "bally.dr-dude-and-his-excellent-ray.1990"
GAME = "dd_l2"
SEED = Path("tools/seeds/bally/dr-dude-and-his-excellent-ray-1990-photo-register.json")
SEED_SHA256 = "624a77b58bd3da4f3941da023f4b1d0a718649c4deeadaceeff378e6af74dce1"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "a5aac818797360179d0fdd9be69c5a4bbede2eab240feba3505ee2959aef6ec4",
	"placement-reads": "4cd9938c85461bc67daadcefd7975004813ac2aa49bc07c013b71b51356638c6",
	"trough-and-mixmaster": "2982643e7e3f451aefb64df0275a908be171eb9e6e13b99ec0ce835c36fc5f0f",
}
CALLOUT_SEED = Path("tools/seeds/bally/dr-dude-and-his-excellent-ray-1990-callouts.json")
CALLOUT_SEED_SHA256 = "9e2859ac24c36f14b1b2b804b719c9da91728283f5148f8b3914fb3d1f26a5ed"
# The placements that the callouts settle; the other callouts of the page only support its fit.
CALLOUT_PLACEMENTS = ("lamp.33.placement-1", "lamp.34.placement-1", "lamp.35.placement-1")
TABLE_AGREEMENT = 0.02
GI = "gi.playfield"


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if not (root / SEED).is_file() or sha(root / SEED) != SEED_SHA256:
		raise RuntimeError(f"spatial evidence absent or changed: {SEED}")
	seed = load_json(root / SEED)
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the photo register belongs to another machine")
	return seed


def table_points(report: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The normalized table coordinate behind each recorded placement."""
	bounds = report["bounds"]
	width, height = bounds["right"] - bounds["left"], bounds["bottom"] - bounds["top"]
	return {r["placement_id"]: (round((r["raw_x"] - bounds["left"]) / width, 6), round((r["raw_y"] - bounds["top"]) / height, 6)) for r in report["records"]}


def _similarity(pairs: list[tuple[tuple[float, float], tuple[float, float]]], ratio: float, mirrored: bool) -> tuple[float, float, float, float]:
	"""The least-squares similarity from drawing pixels to the playfield, whose width is ``ratio`` of its height."""
	flip = -1.0 if mirrored else 1.0
	drawn = [complex(u, flip * v) for (u, v), _ in pairs]
	seen = [complex(x * ratio, y) for _, (x, y) in pairs]
	here, there = sum(drawn) / len(drawn), sum(seen) / len(seen)
	turn = sum((b - there) * (a - here).conjugate() for a, b in zip(drawn, seen)) / sum(abs(a - here) ** 2 for a in drawn)
	shift = there - turn * here
	return turn.real, turn.imag, shift.real, shift.imag


def _placed(transform: tuple[float, float, float, float], pixel: tuple[float, float], ratio: float, mirrored: bool) -> tuple[float, float]:
	seen = complex(*transform[:2]) * complex(pixel[0], -pixel[1] if mirrored else pixel[1]) + complex(*transform[2:])
	return seen.real / ratio, seen.imag


def drawings(seed: dict[str, Any], points: dict[str, tuple[float, float]], ratio: float) -> dict[str, dict[str, Any]]:
	"""Tie each assembly drawing to its measured landmarks and place the parts it draws."""
	result = {}
	for name, drawing in seed["drawings"].items():
		pairs = [(tuple(control["pixel"]), points[control["object"]]) for control in drawing["controls"]]
		if len(pairs) < 3:
			raise ValueError(f"{name}: a drawing needs three landmarks")
		mirrored = drawing["mirrored"]
		transform = _similarity(pairs, ratio, mirrored)
		left_out = [math.dist(_placed(_similarity(pairs[:i] + pairs[i + 1:], ratio, mirrored), pixel, ratio, mirrored), point) for i, (pixel, point) in enumerate(pairs)]
		if max(left_out) > seed["limit"]:
			raise ValueError(f"{name}: a landmark lies {max(left_out):.4f} from where the others put it")
		corners = register.hull([pixel for pixel, _ in pairs])
		parts = {}
		for part, read in drawing["parts"].items():
			pixel = tuple(drawing["reads"][read]["pixel"])
			x, y = _placed(transform, pixel, ratio, mirrored)
			parts[part] = {"x": round(x, 3), "y": round(y, 3), "read": read, "enclosed": register.inside(pixel, corners)}
		compared = {part: dict(zip(("x", "y"), (round(v, 3) for v in _placed(transform, tuple(drawing["reads"][read]["pixel"]), ratio, mirrored)))) for part, read in drawing.get("compared", {}).items()}
		result[name] = {"landmarks": len(pairs), "residual_max": round(max(math.dist(_placed(transform, pixel, ratio, mirrored), point) for pixel, point in pairs), 4), "leave_one_out_max": round(max(left_out), 4), "parts": parts, "compared": compared}
	return result


@functools.lru_cache(maxsize=4)
def _landmarks(text: str) -> dict[str, tuple[float, float]]:
	return bally_board_register.landmarks(json.loads(text), {})[0]


def landmarks(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The measured landmarks; one content is computed once."""
	return dict(_landmarks(json.dumps(seed, sort_keys=True)))


def callouts(root: Path, table: dict[str, tuple[float, float]], rows: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""Compare the table's domes and the measured inserts with the lamp location drawing."""
	if sha(root / CALLOUT_SEED) != CALLOUT_SEED_SHA256:
		raise RuntimeError(f"spatial evidence absent or changed: {CALLOUT_SEED}")
	seed = load_json(root / CALLOUT_SEED)
	if seed["machine_id"] != MACHINE_ID:
		raise RuntimeError("the callouts belong to another machine")
	places = {name: (rows[name]["x"], rows[name]["y"]) if name in rows else table[name] for name in seed["checks"]}
	return drawing_callouts.evaluate(seed, places)


def measurements(seed: dict[str, Any], table: dict[str, tuple[float, float]], ratio: float) -> dict[str, dict[str, Any]]:
	"""What the register and the drawings give for each placement; ``table`` holds the table coordinates by placement ID."""
	points = landmarks(seed)
	rows = {}
	for name, item in register.evaluate(seed, points)["positions"].items():
		row = {
			"x": item["x"], "y": item["y"], "page": item["page"], "opening": item["read"],
			"seen_on": [check["page"] for check in item["checks"]], "largest_offset": max(check["offset"] for check in item["checks"]),
			"enclosed": item["enclosed"], "status": "validated" if item["enclosed"] or "extrapolation" in item else "observed",
		}
		if "extrapolation" in item:
			row["extrapolation"] = item["extrapolation"]
		rows[name] = row
	for name, drawing in drawings(seed, points, ratio).items():
		for part, item in drawing["parts"].items():
			if part in rows:
				raise ValueError(f"{part}: measured twice")
			rows[part] = {"x": item["x"], "y": item["y"], "page": name, "opening": item["read"], "seen_on": [], "enclosed": item["enclosed"], "status": "validated" if item["enclosed"] else "observed"}
	for name, row in rows.items():
		if name in table:
			row["table_offset"] = round(math.dist((row["x"], row["y"]), table[name]), 4)
			if row["table_offset"] <= TABLE_AGREEMENT:
				row.update(x=table[name][0], y=table[name][1])
	return rows


def width_ratio(report: dict[str, Any]) -> float:
	bounds = report["bounds"]
	return (bounds["right"] - bounds["left"]) / (bounds["bottom"] - bounds["top"])


def verify(definition: dict[str, Any], report: dict[str, Any], root: Path) -> None:
	"""Refuse a machine or spatial seed that disagrees with the register."""
	table = table_points(report)
	rows = measurements(read_seed(root), table, width_ratio(report))
	if report.get("measurements") != rows:
		raise RuntimeError("the spatial seed does not state the register's measurements")
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	for name, row in rows.items():
		device = devices[name.rsplit(".", 1)[0]]
		places = [p for p in device.get("spatial", {}).get("placements", []) if p["id"] == name]
		if len(places) != 1 or (places[0]["x"], places[0]["y"], places[0]["provenance"]["status"]) != (row["x"], row["y"], row["status"]):
			raise RuntimeError(f"the machine seed does not state the measured place of {name}")
	checked = callouts(root, table, rows)["placements"]
	for name in CALLOUT_PLACEMENTS:
		[place] = devices[name.rsplit(".", 1)[0]]["spatial"]["placements"]
		if not checked[name]["agrees"] or (place["id"], place["x"], place["y"], place["provenance"]["status"]) != (name, *table[name], "validated"):
			raise RuntimeError(f"the lamp location drawing does not confirm the recorded place of {name}")
	sockets = [p["id"] for p in devices[GI]["spatial"]["placements"]]
	if len(sockets) != devices[GI]["physical"]["quantity"] or not set(sockets) <= set(rows):
		raise RuntimeError("a general illumination socket has no measurement")


def verify_external(root: Path, vpx_sources: Path, review_artifacts: Path) -> None:
	"""Compare the register with the retained files it was read from."""
	for name, digest in FOLDERS.items():
		if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
			raise RuntimeError(f"retained folder changed: {name}")
	seed = read_seed(root)
	for page in (*seed["pages"].values(), *seed["drawings"].values(), *load_json(root / CALLOUT_SEED)["pages"].values()):
		image = page["image"]
		base = vpx_sources if image.get("root") == "vpx-sources" else review_artifacts
		if sha(base / image["path"]) != image["sha256"]:
			raise RuntimeError(f"retained picture changed: {image['path']}")

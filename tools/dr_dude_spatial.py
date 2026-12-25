"""Measured positions of the production Dr. Dude record.

The pinned photo register measures insert outlines, lamp sockets, switch slots and coil openings on the table's flat picture of the
playfield, or on a flat scan of a bare board where the picture does not draw the opening, and compares them with photographs of five
boards. ``verify`` requires the machine seed and the spatial seed to state exactly what the register gives: a table coordinate stays
when it lies within ``TABLE_AGREEMENT`` of the measurement, otherwise the measurement is recorded.
"""

from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "bally.dr-dude-and-his-excellent-ray.1990"
GAME = "dd_l2"
SEED = Path("tools/seeds/bally/dr-dude-and-his-excellent-ray-1990-photo-register.json")
SEED_SHA256 = "959528210b356a68ef2dc058ee9b15887257faa3fe7da4546625127c5326688d"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "a5aac818797360179d0fdd9be69c5a4bbede2eab240feba3505ee2959aef6ec4",
	"placement-reads": "4cd9938c85461bc67daadcefd7975004813ac2aa49bc07c013b71b51356638c6",
}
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


def measurements(seed: dict[str, Any], table: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""What the register gives for each placement; ``table`` holds the table coordinates by placement ID."""
	rows = {}
	for name, item in register.evaluate(seed, {})["positions"].items():
		row = {
			"x": item["x"], "y": item["y"], "page": item["page"], "opening": item["read"],
			"seen_on": [check["page"] for check in item["checks"]], "largest_offset": max(check["offset"] for check in item["checks"]),
			"enclosed": item["enclosed"], "status": "validated" if item["enclosed"] or "extrapolation" in item else "observed",
		}
		if "extrapolation" in item:
			row["extrapolation"] = item["extrapolation"]
		if name in table:
			row["table_offset"] = round(math.dist((item["x"], item["y"]), table[name]), 4)
			if row["table_offset"] <= TABLE_AGREEMENT:
				row.update(x=table[name][0], y=table[name][1])
		rows[name] = row
	return rows


def verify(definition: dict[str, Any], report: dict[str, Any], root: Path) -> None:
	"""Refuse a machine or spatial seed that disagrees with the register."""
	rows = measurements(read_seed(root), table_points(report))
	if report.get("measurements") != rows:
		raise RuntimeError("the spatial seed does not state the register's measurements")
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	for name, row in rows.items():
		device = devices[name.rsplit(".", 1)[0]]
		places = [p for p in device.get("spatial", {}).get("placements", []) if p["id"] == name]
		if len(places) != 1 or (places[0]["x"], places[0]["y"], places[0]["provenance"]["status"]) != (row["x"], row["y"], row["status"]):
			raise RuntimeError(f"the machine seed does not state the measured place of {name}")
	sockets = [p["id"] for p in devices[GI]["spatial"]["placements"]]
	if len(sockets) != devices[GI]["physical"]["quantity"] or not set(sockets) <= set(rows):
		raise RuntimeError("a general illumination socket has no measurement")


def verify_external(root: Path, vpx_sources: Path, review_artifacts: Path) -> None:
	"""Compare the register with the retained files it was read from."""
	for name, digest in FOLDERS.items():
		if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
			raise RuntimeError(f"retained folder changed: {name}")
	for page in read_seed(root)["pages"].values():
		image = page["image"]
		base = vpx_sources if image.get("root") == "vpx-sources" else review_artifacts
		if sha(base / image["path"]) != image["sha256"]:
			raise RuntimeError(f"retained picture changed: {image['path']}")

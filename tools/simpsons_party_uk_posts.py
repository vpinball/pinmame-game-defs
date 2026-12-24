"""Locate the three UK Post Save assemblies on the manual's coil location drawing."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import Any

import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest

DRIVER = "simpprty"
# Public solenoid of each drawn assembly.
READS = {33: "aux-1", 34: "aux-2", 35: "aux-3"}


def measure(seed: dict[str, Any], lamps: dict[int, list[tuple[float, float]]]) -> dict[str, Any]:
	"""Fit the drawing to the board's front corners, lane slots and inserts, and place each assembly inside those controls."""
	objects = {f"lamp-{address}": positions[0] for address, positions in lamps.items()}
	wiring.refuse_repeated_controls(seed)
	page = register.evaluate(seed, objects)["pages"]["coil-map"]
	if page["leave_one_out_max"] > seed["limit"]:
		raise ValueError(f"a control of the coil location drawing misses its place by {page['leave_one_out_max']}")
	places = {}
	for address, name in READS.items():
		item = seed["drawn"][name]
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		places[address] = (round(point[0], 3), round(point[1], 3))
	# The deflectors stand above the two outlanes and the post between them, nearer to the player.
	if not places[33][0] < places[34][0] < places[35][0] or min(places[34][1] - places[address][1] for address in (33, 35)) < 0.1:
		raise ValueError("the three assemblies are out of order")
	return {"page": page, "places": places}


def verify_external(seed: dict[str, Any]) -> None:
	"""Check the pictures against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	if "review-artifacts" in roots:
		retained = seed["retained_artifacts"]
		if check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for name, page in {**seed["pages"], "bare_board": seed["bare_board"]}.items():
		image = page["image"]
		if image["root"] in roots:
			path = roots[image["root"]] / image["path"]
			if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != image["sha256"]:
				raise RuntimeError(f"{name}: picture absent or changed: {image['path']}")

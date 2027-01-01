#!/usr/bin/env python3
"""Measure Wipe Out's placements on a factory drawing and on photographs of real machines.

``tools/seeds/gottlieb/wipe-out-1993-photo-register.json`` holds the pixel reads of the flat pictures. The frame is the playfield
picture of the retained table, whose inserts, slots and drilled holes were read on it. Two readers each read the factory's top view of
the playfield in the instruction sheet and two undersides of two machines, without table data. ``tools/playfield_register.py`` does the
arithmetic and states the rules for ``positions``.

``-cameras.json`` holds ten photographs of complete machines for ``tools/photo_cameras.py``. Their controls are patches of the printed
artwork, matched between each photograph and the table's picture. They locate the parts that stand above the board: the caps and slots
of the tilting slalom, the apron's letters, four domes, two pop bumpers and the four bowl targets.

A published coordinate is the table object's. ``measure`` decides which of them these sources confirm.

    python tools/wipe_out_register.py [--images] [--stability]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from bally_board_register import verify_images  # noqa: E402

SEEDS = ROOT / "tools" / "seeds" / "gottlieb"
SEED = SEEDS / "wipe-out-1993-photo-register.json"
CAMERAS = SEEDS / "wipe-out-1993-cameras.json"
FRAME = "picture"
DRAWING = "drawing"
ROOT_VARIABLES = {"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT", "vpx-sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT"}
# Raised parts and the placement each confirms.
RAISED = {
	"lamp.matrix-42.emitter": "left slalom cap, rear", "lamp.matrix-43.emitter": "left slalom cap, center", "lamp.matrix-44.emitter": "left slalom cap, front",
	"lamp.matrix-72.emitter": "right slalom cap, rear", "lamp.matrix-73.emitter": "right slalom cap, center", "lamp.matrix-74.emitter": "right slalom cap, front",
	**{f"lamp.matrix-{11 + n}.emitter": f"apron led {n}" for n in range(1, 7)},
	"switch.matrix-20.sensor": "left slalom slot, rear", "switch.matrix-21.sensor": "left slalom slot, center", "switch.matrix-22.sensor": "left slalom slot, front",
	"switch.matrix-30.sensor": "right slalom slot, rear", "switch.matrix-31.sensor": "right slalom slot, center", "switch.matrix-32.sensor": "right slalom slot, front",
	"switch.matrix-92.sensor": "bowl target B", "switch.matrix-93.sensor": "bowl target O", "switch.matrix-94.sensor": "bowl target W", "switch.matrix-95.sensor": "bowl target L",
	"switch.matrix-10.sensor": "top bumper cap", "switch.matrix-12.sensor": "bottom bumper cap",
	"device.top-pop-bumper-flasher.emitter": "top bumper cap", "device.bottom-pop-bumper-flasher.emitter": "bottom bumper cap",
	"device.left-center-flasher.emitter": "drop target dome", "device.left-top-flasher.emitter": "mountain dome",
	"device.right-top-flasher.emitter": "bowl target dome", "device.right-center-flasher.emitter": "upkicker dome",
	"device.left-slalom-coil.effect": "slalom pivot", "device.right-slalom-coil.effect": "slalom pivot",
}
# Coils that act on a confirmed part.
FOLLOWS = {
	"device.upkicker-coil.effect": "switch.matrix-35.sensor", "device.top-pop-bumper-coil.effect": "switch.matrix-10.sensor",
	"device.bottom-pop-bumper-coil.effect": "switch.matrix-12.sensor",
}
# How far ``stability`` finds each part to move, as (every mixture of the two readers' reads, all reads at their worst), for every lens
# that the controls allow; kept here so the report can say it without solving every camera again.
MOVED: dict[str, tuple[float, float]] = {
	"left slalom cap, rear": (0.012, 0.016),
	"left slalom cap, center": (0.011, 0.014),
	"left slalom cap, front": (0.007, 0.011),
	"right slalom cap, rear": (0.012, 0.023),
	"right slalom cap, center": (0.008, 0.016),
	"right slalom cap, front": (0.01, 0.016),
	"apron led 1": (0.005, 0.007),
	"apron led 2": (0.003, 0.003),
	"apron led 3": (0.004, 0.005),
	"apron led 4": (0.008, 0.008),
	"apron led 5": (0.01, 0.011),
	"apron led 6": (0.017, 0.021),
	"mountain dome": (0.013, 0.015),
	"drop target dome": (0.008, 0.013),
	"upkicker dome": (0.014, 0.019),
	"bowl target dome": (0.019, 0.033),
	"top bumper cap": (0.011, 0.013),
	"bottom bumper cap": (0.004, 0.007),
	"bowl target B": (0.012, 0.022),
	"bowl target O": (0.013, 0.019),
	"bowl target W": (0.009, 0.014),
	"bowl target L": (0.007, 0.012),
	"slalom pivot": (0.013, 0.015),
	"left slalom slot, rear": (0.017, 0.031),
	"right slalom slot, rear": (0.015, 0.026),
	"left slalom slot, center": (0.006, 0.008),
	"right slalom slot, center": (0.009, 0.015),
	"left slalom slot, front": (0.007, 0.018),
	"right slalom slot, front": (0.012, 0.019),
}
# Parts under the playfield that one machine's underside alone shows: placement and the read of it.
SEEN_ONCE = {
	"switch.matrix-24.sensor": "switch 24 block", "switch.matrix-34.sensor": "switch 34 micro switch",
	"device.ball-release.effect": "ball release coil", "device.outhole-kicker.effect": "outhole coil",
}


def load(path: Path = SEED) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def camera_objects(cameras: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""The artwork patches the cameras are fitted to, and the table's objects that the located parts are compared with."""
	return {**points, **{name: tuple(point) for name, point in cameras["artwork"].items()}}


def measure(seed: dict[str, Any], cameras: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Evaluate both seeds against the table's normalized ``points``; raises on any claim the reads do not support."""
	result = playfield_register.evaluate(seed, points)
	for name, item in result["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: no controls enclose it and no extrapolation supports it")
		if not any("object" in check for check in item["checks"]):
			raise ValueError(f"{name}: it is not compared with the table's object")
	seen = photo_cameras.evaluate(cameras, camera_objects(cameras, points))
	if set(seen["parts"]) != set(RAISED.values()) or set(MOVED) != set(seen["parts"]):
		raise ValueError("the cameras do not locate the listed parts")
	for name, (mixed, _) in MOVED.items():
		if mixed > cameras["limit"]:
			raise ValueError(f"{name}: it moves by {mixed} with its lenses and reads")
	result["cameras"] = {
		"photos": seen["photos"],
		"raised": {place: {**seen["parts"][name], "part": name, "moves": MOVED[name][0], "moves_at_worst": MOVED[name][1]} for place, name in RAISED.items()},
	}
	return result


def places(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Every confirmed placement; a coil that acts on a confirmed part carries that part's figures."""
	merged = {**result["positions"], **result["cameras"]["raised"]}
	if len(merged) != len(result["positions"]) + len(RAISED) or set(FOLLOWS) & set(merged):
		raise ValueError("a placement is measured twice")
	return {**merged, **{name: {**merged[part], "acts_on": part} for name, part in FOLLOWS.items()}}


def seen_once(seed: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""Where one machine's underside shows a part, by the mean of the two readers' reads. Nothing checks these places."""
	found: dict[str, tuple[float, float]] = {}
	pairs = {key: playfield_register._pairs(seed, key, points) for key in ("underside-a", "underside-a-second")}
	for name, read in SEEN_ONCE.items():
		spots = [playfield_register.project(playfield_register.homography(pairs[key]), tuple(seed["pages"][key]["reads"][read]["pixel"])) for key in pairs]
		found[name] = (round(sum(x for x, _ in spots) / 2, 3), round(sum(y for _, y in spots) / 2, 3))
	return found


def stability(cameras: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""How far the raised parts move with other reads and with every lens the controls allow; raises off ``MOVED``."""
	measured = photo_camera_stability.measure(cameras, camera_objects(cameras, points), list(cameras["parts"]), lens_range="controls")
	moved = {name: (item["mixed"], item["worst"]) for name, item in measured.items()}
	if moved != MOVED:
		raise ValueError(f"parts do not move as recorded: {moved}")
	return moved


def report(seed: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""The measurements' part of the spatial report."""
	return {
		"seeds": [path.relative_to(ROOT).as_posix() for path in (SEED, CAMERAS)], "limit": seed["limit"],
		"pages": {key: {"board": page["board"], "image_sha256": page["image"]["sha256"], **result["pages"].get(key, {})} for key, page in seed["pages"].items()},
		"measured": {name: {**item, "largest_offset": round(max(check["offset"] for check in item["checks"]), 4), "checks": len(item["checks"])} for name, item in result["positions"].items()},
		"photographs": result["cameras"]["photos"], "raised": result["cameras"]["raised"], "follow_a_measured_part": FOLLOWS,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--images", action="store_true", help="also check the retained pictures under the evidence roots")
	parser.add_argument("--stability", action="store_true", help="also move the lenses and reads of the photographs")
	args = parser.parse_args()
	import curate_wipe_out
	seed, cameras, points = load(), load(CAMERAS), curate_wipe_out.normalized_points()
	result = measure(seed, cameras, points)
	if args.images:
		roots = {root: Path(os.environ[variable]) for root, variable in ROOT_VARIABLES.items()}
		verify_images(seed, roots)
		verify_images({"pages": cameras["photos"]}, roots)
	if args.stability:
		print(stability(cameras, points))
	print(f"{len(places(result))} placements confirmed")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

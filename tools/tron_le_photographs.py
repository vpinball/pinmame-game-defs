"""Test the TRON: Legacy Limited Edition's back panel and reflectors on photographs of two machines.

A camera is fitted to each photograph from points that it shares with the picture of the bare Pro board. The photographs
give the drawing of the back panel its scale: the places where the printed sheet ends. They do not confirm any place on
the panel, because the depth that they give there changes with the lens that the fit assumes. ``tron_panel_stability`` tests this.
"""

from __future__ import annotations

import functools
import hashlib
import math
import os
import sys
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
for import_root in (TOOLS.parent / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import photo_cameras  # noqa: E402
import tron_panel_stability  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402

GAME = "trn_174h"
SEED = Path("tools/seeds/stern/tron-legacy-limited-edition-2011-photographs.json")
SEED_SHA = "ab4aaed20b56a4f078cab7e88204b975b8e0c2123766cb3aba171125cda5aa1c"
SOCKETS = [f"panel-{n}" for n in range(1, 7)]
DOMES = ["panel-dome-left", "panel-dome-right"]
# The lower fixing screw of a dome lies on the panel, straight under the middle of the dome.
READS = {"panel-dome-left": "screw-left", "panel-dome-right": "screw-right"}

Point = tuple[float, float]


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	if sha(root / SEED) != SEED_SHA:
		raise RuntimeError(f"photograph seed changed: {SEED}")
	return load_json(root / SEED)


def _size(photo: dict[str, Any]) -> Point:
	return photo["image"]["width"], photo["image"]["height"]


def cameras(seed: dict[str, Any], key: str) -> dict[str, tron_panel_stability.Camera]:
	photo, (width, height) = seed["photographs"][key], seed["bounds"]
	return tron_panel_stability.cameras({"size": _size(photo), "start": photo["start"], "focal": photo["focal"], "controls": [((x, y), [u * width, v * height, 0.0]) for x, y, u, v in photo["controls"]]})


def _on_panel(seed: dict[str, Any], view: tron_panel_stability.Camera, pixel: Point) -> float:
	"""How far along the rear edge a pixel lies, for a part that stands upright on that edge."""
	camera, size = view

	def residuals(free: list[float]) -> list[float]:
		seen = photo_cameras.image_of(camera, size, [free[0], 0.0, free[1]])
		return [seen[0] - pixel[0], seen[1] - pixel[1]]

	return photo_cameras.least_squares(residuals, [seed["bounds"][0] / 2, -200.0], [1.0, 1.0])[0] / seed["bounds"][0]


def sheet_shares(seed: dict[str, Any], wood: dict[str, float]) -> dict[str, float]:
	"""Shares of the drawn sheet's width, from the player's left. ``wood`` gives the same holes, and the arm's slot, on the wooden panel."""
	drawing = seed["back_panel"]
	near, far = drawing["sheet_edges_x"]
	shares = {name: (x - near) / (far - near) for name, x in drawing["holes_x"].items()}
	if sorted(shares) != sorted([*SOCKETS, *DOMES]):
		raise ValueError("the sheet has six bulb holes and two dome holes")
	mean_wood, mean_sheet = (sum(values[name] for name in shares) / len(shares) for values in (wood, shares))
	slope = sum((wood[name] - mean_wood) * (shares[name] - mean_sheet) for name in shares) / sum((wood[name] - mean_wood) ** 2 for name in shares)
	placed = {name: mean_sheet + slope * (share - mean_wood) for name, share in wood.items()}
	if any(abs(placed[name] - shares[name]) > seed["limit"] / 2 for name in shares):
		raise ValueError("the holes of the sheet and of the wooden panel do not match")
	return {**shares, "recognizer-motor": placed["recognizer-motor"]}


@functools.lru_cache(maxsize=2)
def _measure(root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	photos, bounds = seed["photographs"], tuple(seed["bounds"])
	views = {key: cameras(seed, key) for key in photos}
	lenses = tron_panel_stability.LENSES
	edges = {}
	for key in seed["sheet_edges_from"]:
		for lens in lenses[:2]:
			edges[f"{key}, {lens}"] = [round(sum(_on_panel(seed, views[key][lens], tuple(pixel)) for pixel in photos[key]["reads"][side]) / 2, 3) for side in ("edge-left", "edge-right")]
	domes = {
		name: {machine: tron_panel_stability.stability(views, {key: (photos[key]["reads"][read], photos[key]["second_reads"][read]) for key in pair}, bounds) for machine, pair in seed["machines"].items()}
		for name, read in READS.items()}
	reflectors: dict[str, list[dict[str, Any]]] = {}
	for name in ("reflector-left", "reflector-right"):
		for what in ("junction", "socket", "rim"):
			for lens in lenses:
				(x, y, _), off = photo_cameras.locate([(*views[key][lens], tuple(photos[key]["reads"][name][what])) for key in seed["machines"][seed["reflectors_from"]]], bounds)
				reflectors.setdefault(name, []).append({"read": what, "lens": lens, "x": round(x, 3), "y": round(y, 3), "pixels_off": round(off, 1)})
	lit = seed["bulbs_from"]
	bulbs = {lens: [round(_on_panel(seed, views[lit][lens], tuple(pixel)), 3) for pixel in photos[lit]["reads"]["bulbs"]] for lens in lenses}
	return {"edges": edges, "sheet": [round(sum(pair[side] for pair in edges.values()) / len(edges), 4) for side in (0, 1)], "domes": domes, "reflectors": reflectors, "bulbs_on_one_photograph": bulbs}


def measure(root: Path) -> dict[str, Any]:
	return _measure(root.resolve())


def panel(root: Path, wood: dict[str, float]) -> dict[str, float]:
	"""The place of every part of the panel along the rear edge of the bare board's picture."""
	left, right = measure(root)["sheet"]
	return {name: left + share * (right - left) for name, share in sheet_shares(read_seed(root), wood).items()}


def domes_along(root: Path, wood: dict[str, float]) -> dict[str, dict[str, Any]]:
	"""Each dome on the photographs of each machine against the drawing."""
	drawn = panel(root, wood)
	return {name: {machine: tron_panel_stability.along(result, drawn[name]) for machine, result in machines.items()} for name, machines in measure(root)["domes"].items()}


def configured_root(name: str) -> Path | None:
	return Path(os.environ[name]) if os.environ.get(name) else None


def verify_external(root: Path, configured_root: Callable[[str], Path | None] = configured_root) -> None:
	"""Recompute the digests of the retained photographs and reads, and find the seed's controls, reads and tube results in them."""
	seed = read_seed(root)
	retained = seed["retained"]
	if (manuals := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		if check_manifest(manuals / retained["photographs"]["directory"], GAME) != retained["photographs"]["manifest_sha256"]:
			raise RuntimeError("retained photographs changed")
		for photo in seed["photographs"].values():
			if sha(manuals / photo["image"]["path"]) != photo["image"]["sha256"]:
				raise RuntimeError(f"photograph changed: {photo['image']['path']}")
	if (review := configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")) is not None:
		folder = review / retained["reads"]["directory"]
		if check_manifest(folder, GAME) != retained["reads"]["manifest_sha256"]:
			raise RuntimeError("retained reads changed")
		matches, reads = load_json(folder / "board-matches.json")["photographs"], load_json(folder / "panel-and-reflector-reads.json")
		for key, photo in seed["photographs"].items():
			pairs = matches[Path(photo["image"]["path"]).name]
			known = {(*pixel, *board) for pixel, board in zip(pairs["pixel"], pairs["board"], strict=True)}
			if not all(tuple(control) in known for control in photo["controls"]) or photo["reads"] != reads["first"]["reads"][key] or photo["second_reads"] != reads["second"]["reads"][key]:
				raise RuntimeError(f"photograph {key}: the seed differs from the retained reads")
		if load_json(folder / "tube-solve.json")["result"] != seed["ramp_tubes"]["result"]:
			raise RuntimeError("the seed differs from the retained solution of the ramp tubes")


def spread(points: list[dict[str, Any]], here: Point, to_frame: Callable[[Point], Point]) -> dict[str, float]:
	"""The smallest and largest distance of several measurements from a place, in the record's frame."""
	away = [math.dist(to_frame((point["x"], point["y"])), here) for point in points]
	return {"nearest": round(min(away), 3), "farthest": round(max(away), 3)}

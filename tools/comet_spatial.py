"""Comet (1985) positions measured on photographs: the photo register over the table's playfield picture and the ONE MILLION sign.

The register seed places every lamp insert, illumination socket and flash lamp hole on the playfield picture and checks it on
photographs of bare boards, and places two switches below the board on photographs of wired undersides. The sign stands above
the playfield, so its two sockets are projected from the sign that the table models; ``sign_check`` compares that model with
photographs of two assembled machines, each seen through a camera fitted on the lamp inserts.
"""
from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path
from typing import Any

import photo_cameras
import playfield_register

REGISTER = Path("tools/seeds/williams/comet-1985-photo-register.json")
SIGN = Path("tools/seeds/williams/comet-1985-sign.json")
SIGN_MESH = "gameitems/Primitive.millionbackglass_prim.obj"
BOUNDS = (952.0, 1974.0)

REGISTER_SOURCE = "photo-register.comet"
SIGN_SOURCE = "photo-sign-check.comet"
THREADS = "photos.comet.owners-threads"
GALLERY = "photos.comet.machine-gallery"
# source id: (folder under by-machine/williams.comet.1985/photos, manifest digest)
FOLDERS = {
	THREADS: ("pinside-threads", "d3b5d1b7eed779b64e9f2579333cf21947bce32b5c55ffcdb40acf126c450720"),
	GALLERY: ("pinside-gallery", "52a80b0cbb5f4a7815a29eae7dca7d0e2fbc985945ff916af48c24bb531ee917"),
}
UNDERSIDE_SWITCHES = {"switch.lane-change-right-flipper.sensor.1", "switch.playfield-tilt.sensor.1"}


def object_points(geometry: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""The table objects' normalized points, as the register's object checks name them."""
	return {name: (item["x"] / BOUNDS[0], item["y"] / BOUNDS[1]) for name, item in geometry["objects"].items()}


def evaluate(register: dict[str, Any], geometry: dict[str, Any]) -> dict[str, Any]:
	"""The register's figures; every position has to be enclosed except the tilt switch, which the factory drawing checks."""
	result = playfield_register.evaluate(register, object_points(geometry))
	outside = {name for name, item in result["positions"].items() if not item["enclosed"]}
	if outside != {"switch.playfield-tilt.sensor.1"}:
		raise RuntimeError(f"Comet register positions outside their controls changed: {sorted(outside)}")
	return result


def device_positions(result: dict[str, Any], device: str) -> list[tuple[str, float, float]]:
	"""The register's placements of one device in the order of their numbers."""
	pattern = re.compile(re.escape(device) + r"\.[a-z]+\.(\d+)")
	found = [(int(m.group(1)), name) for name in result["positions"] if (m := pattern.fullmatch(name))]
	return [(name, result["positions"][name]["x"], result["positions"][name]["y"]) for _, name in sorted(found)]


def sources_of(register: dict[str, Any], identifier: str, table: tuple[str, ...], ipdb: str) -> list[str]:
	"""The source records whose pictures measure and check a position."""
	item = register["positions"][identifier]
	refs: list[str] = []
	for entry in (item, *item["checks"]):
		if "object" in entry:
			refs += table
			continue
		image = register["pages"][entry["page"]]["image"]
		refs += table if image["root"] == "vpx_sources" else [ipdb] if "/ipdb-photos/" in image["path"] else [THREADS]
	return list(dict.fromkeys([*refs, REGISTER_SOURCE]))


def sign_face(extraction: Path) -> dict[str, Any]:
	"""The left and right end and the heights of the modelled sign's face, from the mesh, which is stored in units of 100 with z down."""
	points = [tuple(float(v) * 100 for v in line.split()[1:4]) for line in (extraction / SIGN_MESH).read_text(encoding="utf-8").splitlines() if line.startswith("v ")]
	middle = (min(p[0] for p in points) + max(p[0] for p in points)) / 2
	ends = []
	for side in (lambda x: x < middle, lambda x: x >= middle):
		group = [p for p in points if side(p[0])]
		ends.append([round(sum(p[axis] for p in group) / len(group) / BOUNDS[axis], 4) for axis in (0, 1)])
	return {"left": ends[0], "right": ends[1], "bottom": round(min(-p[2] for p in points)), "top": round(max(-p[2] for p in points)),
	        "mesh": SIGN_MESH, "mesh_sha256": hashlib.sha256((extraction / SIGN_MESH).read_bytes()).hexdigest()}


def sign_sockets(sign: dict[str, Any]) -> list[tuple[float, float]]:
	left, right = sign["face"]["left"], sign["face"]["right"]
	return [(round(left[0] + part * (right[0] - left[0]), 3), round(left[1] + part * (right[1] - left[1]), 3)) for part in sign["sockets"]]


def sign_check(sign: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
	"""How far from the modelled face each photograph sees the middle of the sign's words, at the height the model gives them."""
	face = sign["face"]
	middle = tuple((a + b) / 2 for a, b in zip(face["left"], face["right"]))
	height = face["top"] - sign["words_from_top"] * (face["top"] - face["bottom"])
	figures: dict[str, Any] = {}
	for key, photo in sign["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = []
		for read, identifier in photo["controls"].items():
			place = result["positions"][identifier]
			controls.append((tuple(photo["reads"][read]), [place["x"] * BOUNDS[0], place["y"] * BOUNDS[1], 0.0]))
		if len(controls) < photo_cameras.MIN_CONTROLS:
			raise RuntimeError(f"{key}: too few controls for a camera")
		camera = photo_cameras.solve_camera(photo["start"], size, controls)
		worst = max(math.dist(photo_cameras.image_of(camera, size, point), pixel) for pixel, point in controls)
		if worst > sign["pixel_limit"]:
			raise RuntimeError(f"{key}: a control lies {worst:.1f} pixels from its image")
		ends = [photo_cameras.locate_level(camera, size, tuple(photo["reads"][f"sign-text-{side}"]), height, BOUNDS) for side in ("left", "right")]
		seen = tuple((a + b) / 2 for a, b in zip(*[end[:2] for end in ends]))
		offset = math.dist(seen, middle)
		if offset > sign["limit"]:
			raise RuntimeError(f"{key}: sees the sign {offset:.3f} from the modelled one")
		figures[key] = {"controls": len(controls), "largest_pixels": round(worst, 1), "x": round(seen[0], 3), "y": round(seen[1], 3), "offset": round(offset, 3)}
	return {"height": round(height), "face_middle": [round(v, 3) for v in middle], "limit": sign["limit"], "photos": figures}


def verify(register: dict[str, Any], sign: dict[str, Any], manuals: Path, review: Path, vpx: Path, extraction: Path, retained: Path) -> None:
	"""Re-hash every picture, folder and read behind the two seeds."""
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.jsonio import load_json
	roots = {"manuals": manuals, "review_artifacts": review, "vpx_sources": vpx}
	for page in (*register["pages"].values(), *sign["photos"].values()):
		image = page["image"]
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != image["sha256"]:
			raise RuntimeError(f"Comet picture missing or changed: {path}")
	for folder, digest in FOLDERS.values():
		if check_manifest(retained / "photos" / folder, "comet_l5") != digest:
			raise RuntimeError(f"Comet photograph folder changed: {folder}")
	reads = review / register["retained_artifacts"]["directory"]
	if check_manifest(reads, "comet_l5") != register["retained_artifacts"]["manifest_sha256"]:
		raise RuntimeError("Comet photo reads changed")
	if sign["face"] != sign_face(extraction):
		raise RuntimeError("Comet sign mesh drifted")
	known = {tuple(entry["pixel"]) for path in sorted(reads.glob("*.json")) if path.name not in ("manifest.json", "matches.json")
	         for entries in load_json(path).values() for entry in entries}
	used = [*(read["pixel"] for page in register["pages"].values() for read in page["reads"].values()),
	        *(control["pixel"] for page in register["pages"].values() for control in page.get("controls", [])),
	        *(hole["pixel"] for hole in register["open_holes"]), *(pixel for photo in sign["photos"].values() for pixel in photo["reads"].values())]
	unread = [pixel for pixel in used if tuple(pixel) not in known]
	if unread:
		raise RuntimeError(f"Comet seeds use pixels that no reader measured: {unread[:5]}")

"""SlugFest (1991) positions measured on photographs of six machines and on three factory drawings.

The lamp map of the operations manual draws the board's outline and the outline of every insert. ``drawing_points``
takes its corners as the frame: the board is as wide as the playfield and its front edge is ``y = 1``; its rear corners
lie at ``REAR_CORNERS``, which the board's curved rear edge confirms. The photo register then measures each insert on a
bare board, a removed overlay or a wired underside and checks it against the drawing and the other machines.

Parts below the board are located with cameras fitted to three wired undersides. Three groups are measured but not
confirmed by a second machine: the flash lamps behind the HIT THE HECKLER window, the illumination sockets on the raised
target board, and the three optos of the home run bracket, which stand on that board.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras
import playfield_register

REGISTER = Path("tools/seeds/williams/slugfest-l-1-1991-photo-register.json")
CAMERAS = Path("tools/seeds/williams/slugfest-l-1-1991-photo-cameras.json")
REAR_CORNERS = 0.175
# The insert of home plate is hidden below the playfield and lies in front of every other control of the lit board, so it rests
# on one photograph that encloses it and on the drawing, which draws the insert itself.
ONE_PHOTOGRAPH = {"lamp.68"}
ROUND = 3

Point = tuple[float, float]


def drawing_points(register: dict[str, Any]) -> dict[str, Point]:
	"""Every outline of the lamp map in playfield coordinates."""
	drawing = register["drawing"]
	corners = {"rear-left": (0.0, REAR_CORNERS), "rear-right": (1.0, REAR_CORNERS), "front-left": (0.0, 1.0), "front-right": (1.0, 1.0)}
	transform = playfield_register.homography([(tuple(drawing["outline"][name]), point) for name, point in corners.items()])
	points = {name: playfield_register.project(transform, tuple(pixel)) for name, pixel in drawing["points"].items()}
	return {**points, **{f"corner-{name}": point for name, point in corners.items()}}


def evaluate(register: dict[str, Any]) -> dict[str, Any]:
	"""The register's figures; each insert is enclosed on two pages, extrapolated on two boards, or named above."""
	result = playfield_register.evaluate(register, drawing_points(register))
	loose = {name for name, item in result["positions"].items() if not item["enclosed"] and "extrapolation" not in item}
	if loose != ONE_PHOTOGRAPH:
		raise ValueError(f"SlugFest positions without the agreed confirmation changed: {sorted(loose)}")
	return result


def camera_objects(register: dict[str, Any], result: dict[str, Any]) -> dict[str, Point]:
	"""The measured inserts and the board's corners, which the cameras are fitted to."""
	corners = {name: point for name, point in drawing_points(register).items() if name.startswith("corner-")}
	return {**{name: (item["x"], item["y"]) for name, item in result["positions"].items()}, **corners}


def below_board(cameras: dict[str, Any], objects: dict[str, Point]) -> dict[str, dict[str, Any]]:
	"""The parts below the board, with their distances over every lens and both readers; ``confirmed`` keeps within the limit."""
	located = photo_cameras.evaluate({**cameras, "parts": {name: part for name, part in cameras["parts"].items() if "outside" not in part}}, objects)
	# A part marked ``outside`` lies beyond the controls, so the cameras may not accept it; it is measured all the same.
	plain = {**cameras, "parts": {name: {key: value for key, value in part.items() if key != "outside"} for name, part in cameras["parts"].items()}}
	spread = photo_camera_stability.spreads(plain, objects)["parts"]
	parts = {}
	for name, part in cameras["parts"].items():
		moved = spread[name]
		parts[name] = {"x": moved["x"], "y": moved["y"], "height": moved["height"], "photos": len({key for reads in part.get("ends", [part.get("reads")]) for key in reads}),
		               "mixed": moved["mixed"], "worst": moved["worst"], "inside": name in located["parts"],
		               "confirmed": name in located["parts"] and moved["mixed"] <= cameras["limit"]}
	return parts


def flash_lamps(register: dict[str, Any], result: dict[str, Any]) -> dict[str, Point]:
	"""The lamps behind the HIT THE HECKLER window, on one photograph fitted to the window's letters.

	The letters' places come from the removed overlay, whose own fit the register holds.
	"""
	overlay, window = register["pages"]["overlay-back"], register["window"]
	points = drawing_points(register)
	fit = playfield_register.homography([(tuple(control["pixel"]), points[control["object"]]) for control in overlay["controls"]])
	pairs = [(tuple(window["reads"][name]), playfield_register.project(fit, tuple(pixel))) for name, pixel in window["letters"].items()]
	pairs.append((tuple(window["reads"]["window-corner"]), points["window-front-left"]))
	transform = playfield_register.homography(pairs)
	return {device: tuple(round(v, ROUND) for v in playfield_register.project(transform, tuple(window["reads"][read]))) for device, read in window["lamps"].items()}


def target_board(register: dict[str, Any], contacts: dict[int, Point]) -> dict[str, list[Point]]:
	"""Sockets and optos of the target board, from its assembly drawing laid on the table's seven target contacts.

	The drawing is a view from above to one scale, so it may only be turned, scaled and moved.
	"""
	board, (width, height) = register["target_board"], register["bounds"]
	source = [complex(*board["pivots"][str(n)]) for n in range(1, 8)]
	target = [complex(contacts[40 + n][0] * width, contacts[40 + n][1] * height) for n in range(1, 8)]
	ms, mt = sum(source) / 7, sum(target) / 7
	turn = sum((b - mt) * (a - ms).conjugate() for a, b in zip(source, target)) / sum(abs(a - ms) ** 2 for a in source)
	place = lambda pixel: (lambda z: (round(z.real / width, ROUND), round(z.imag / height, ROUND)))(turn * (complex(*pixel) - ms) + mt)
	return {"fit": [place(board["pivots"][str(n)]) for n in range(1, 8)], "sockets": [place(pixel) for pixel in board["sockets"]], "optos": [place(pixel) for pixel in board["optos"]]}


def _mean(reads: list[dict[str, Any]], page: str, name: str) -> list[float] | None:
	found = [entry[page][name] for entry in reads if entry.get(page, {}).get(name)]
	return [round(sum(values) / len(found), 1) for values in zip(*found)] if found else None


def verify(register: dict[str, Any], cameras: dict[str, Any], review: Path) -> None:
	"""Re-hash every picture and recompute the seeds' pixels from the readers' own files."""
	from build_external_evidence_manifest import check_manifest
	from pinmame_game_defs.jsonio import load_json
	folder = review / register["retained_artifacts"]["directory"]
	if check_manifest(folder, "sf_l1") != register["retained_artifacts"]["manifest_sha256"]:
		raise ValueError("SlugFest photographs or reads changed")
	for page in (*register["pages"].values(), register["window"], register["target_board"], *cameras["photos"].values()):
		image = page["image"]
		if hashlib.sha256((review / image["path"]).read_bytes()).hexdigest() != image["sha256"]:
			raise ValueError(f"SlugFest picture changed: {image['path']}")
	files = {path.stem: load_json(path) for path in (folder / "reads").glob("*.json")}
	reads = [files[name] for name in ("first-1", "second-1", "first-2", "second-2", "first-4", "first-5")]
	used = [(key, name, read["pixel"]) for key, page in register["pages"].items() for name, read in page["reads"].items()]
	used += [("drawing-board", f"outline-{name}", pixel) for name, pixel in register["drawing"]["outline"].items()]
	used += [("drawing-targets", f"target-{n}-pivot", pixel) for n, pixel in register["target_board"]["pivots"].items()]
	used += [("drawing-targets", f"{kind}-{n}", pixel) for kind, pixels in (("opening", register["target_board"]["optos"]),) for n, pixel in enumerate(pixels, 1)]
	used += [("heckler", name, pixel) for name, pixel in ((register["window"]["names"][key], pixel) for key, pixel in register["window"]["reads"].items())]
	used += [("overlay-back", name, pixel) for name, pixel in register["window"]["letters"].items()]
	wrong = [(key, name) for key, name, pixel in used if _mean(reads, key, name) != pixel]
	traced = files["drawing-outlines"]["drawing-outlines"]
	wrong += [("drawing", name) for name, pixel in register["drawing"]["points"].items() if name.startswith("lamp.") and traced[f"L{name[5:]}"] != pixel]
	known = {(key.removesuffix("-middle"), name, tuple(pixel)) for entry in reads for key, points in entry.items() if key != "notes" for name, pixel in points.items() if pixel and not isinstance(pixel[0], list)}
	known |= {(key, name, tuple(read["pixel"])) for key, page in register["pages"].items() for name, read in page["reads"].items()}
	wrong += [(key, name) for key, photo in cameras["photos"].items() for kind in ("reads", "second_reads") for name, pixel in photo[kind].items() if (key, name, tuple(pixel)) not in known]
	if wrong:
		raise ValueError(f"SlugFest seeds use pixels that the readers did not measure: {wrong[:5]}")

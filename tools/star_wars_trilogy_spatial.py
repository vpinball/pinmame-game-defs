"""Measured positions of the Star Wars Trilogy record.

Three pinned seeds carry the evidence. The photo register places holes, slots and drawn parts on the table's flat scan of a bare
board or on the manual's drawings, and finds each again on another page: a photograph of a stripped playfield, of an
underside, or another drawing. The camera seed locates the parts that stand above the board from several photographs taken at
an angle. The seed of the cameras below does the same with four undersides, and lays the manual's assembly drawings over the
parts found there: it confirms the units under the board, which the register knows only from drawings. ``settled`` returns every placement they carry, ``sentence`` says how one device was placed, and ``summary`` is the
part of the spatial report that shows the measurements.
"""

from __future__ import annotations

import functools
import hashlib
import math
import re
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "sega.star-wars-trilogy.1997"
GAME = "swtril43"
SEEDS = {
	"register": (Path("tools/seeds/sega/star-wars-trilogy-1997-photo-register.json"), "342e0a087c8846cb57ab5e8f91c9210260cff3d69dff5ab1e4a8c60fa4dd14c4"),
	"cameras": (Path("tools/seeds/sega/star-wars-trilogy-1997-cameras.json"), "02ddf9fdb16e5efba808040937c6bc186164538b13dc42c672baf7f0c31d9c6a"),
	"below": (Path("tools/seeds/sega/star-wars-trilogy-1997-cameras-below.json"), "2202ba7191044051b89fe395dfeb8f2e2a4bbeb6586b32c800b4d6ab03491918"),
}
WIDTH, HEIGHT = 952.0, 2162.0
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"star-wars-trilogy-1997/photos": "dac86649af06e75c9661eeb37ee508009d119f0ed1e5699a76b2347c5bf00b81",
	"star-wars-trilogy-1997/placement-reads": "392ec08f85ce74f605eeed5133ff1f29ad815f21d70b11836719f045d0016d9e",
	"star-wars-trilogy-1997/led-reads": "428d2eecc11bb08c51a716850c5d02ccaaaef3246bc35cb5bbf52a2a3b789063",
}
EXTRACTION = Path("sega/star-wars-trilogy-1997/Star Wars Trilogy (Sega 1997)")

TABLE_EXTRACTION = "vpx-extraction.star-wars-trilogy"
MANUAL = "manual.sega.star-wars-trilogy.1997"
PHOTOS = "photographs.star-wars-trilogy.owners"

PAGE_NAMES = {
	"scan": "the flat scan of a bare board",
	"pdf-71": "the manual's bottom view of the playfield (PDF page 71)",
	"pdf-72": "the manual's top view of the assemblies (PDF page 72)",
	"pdf-63": "the manual's general switch drawing (PDF page 63)",
	"pdf-26": "the switch location drawing (PDF page 26)",
	"pdf-7": "the coil location drawing (PDF page 7)",
	"under-a": "a photograph of an underside",
	"under-b": "a photograph of an underside",
	"bench": "a photograph of a playfield without its slingshot plastics",
	"strip": "a photograph of a stripped playfield",
}

# What was measured for each device, by the start of its ID.
MEASURED_PART = {
	"switch.12-": "the trough switch",
	"switch.13-": "the trough switch",
	"switch.14-": "the trough switch",
	"switch.15-": "the up-kicker, between the two opto boards",
	"switch.21-": "the reed switch on the large under-trough",
	"switch.34-": "the end of the lane slot where the switch lever enters it",
	"switch.35-": "the roller switch on the X-Wing drive",
	"switch.36-": "the roller switch on the X-Wing drive, between its body and the end of its lever",
	"switch.37-": "the reed switch on the cannon frame",
	"switch.43-": "the rollover's slot",
	"switch.46-": "the bottom VUK",
	"switch.49-": "the bumper's opening",
	"switch.50-": "the bumper's opening",
	"switch.51-": "the bumper's opening",
	"switch.52-": "the bumper's opening",
	"switch.59-": "the slots of the two slingshot switches",
	"switch.62-": "the slots of the two slingshot switches",
	"switch.81-": "the flipper's shaft hole, the end-of-stroke contact being projected onto the flipper",
	"switch.83-": "the flipper's shaft hole, the end-of-stroke contact being projected onto the flipper",
	"device.q1-": "the up-kicker coil",
	"device.q2-": "the auto launch coil",
	"device.q3-": "the middle of the drop target bank, a projection of the reset coil onto the targets it lifts (only the coil location drawing shows the coil itself, to the left of the bank near 0.655, 0.295)",
	"device.q4-": "the hole of the top VUK",
	"device.q5-": "the shaft of the cannon",
	"device.q6-": "the bottom VUK",
	"device.q7-": "the core of the round magnet",
	"device.q9-": "the bumper's opening",
	"device.q10-": "the bumper's opening",
	"device.q11-": "the bumper's opening",
	"device.q12-": "the slot of the slingshot's kicker arm",
	"device.q13-": "the slot of the slingshot's kicker arm",
	"device.q14-": "the bumper's opening",
	"device.q15-": "the flipper's shaft hole",
	"device.q16-": "the flipper's shaft hole",
	"device.q17-": "the magnet on the left ramp",
	"device.q18-": "the relay board, screwed to the underside near the middle of the playfield",
	"device.q20-": "the slot of the target that the coil drops, a projection of the trip coil onto its target (only the coil location drawing shows the coil itself, about 0.1 to the left)",
	"device.q21-": "the slot of the target that the coil drops, a projection of the trip coil onto its target (only the coil location drawing shows the coil itself, about 0.1 to the left)",
	"device.q22-": "the slot of the target that the coil drops, a projection of the trip coil onto its target (only the coil location drawing shows the coil itself, about 0.1 to the left)",
	"device.q23-": "the slot of the target that the coil drops, a projection of the trip coil onto its target (only the coil location drawing shows the coil itself, about 0.1 to the left)",
	"device.q25-": "the slide coil",
	"device.q26-": "the coil on the Tie Fighter's bracket",
	"lamp.59-": "the bumper's opening",
	"lamp.63-": "the end of the left gun barrel",
	"lamp.64-": "the end of the right gun barrel",
}
# The assembly drawings that are laid over the photographed parts.
PLAN_NAMES = {
	"trough": "the side view of the 4-Ball Trough Assembly (PDF page 74), laid over the first two photographed switches",
	"cannon drive": "the plan of the X-Wing Drive Assembly (PDF page 84), laid over the photographed bushing and motor",
	"cannon": "the plan of the X-Wing Assembly (PDF page 83), laid over the frame on a photograph of a playfield whose cannon carries no model",
}
# The four LEDs of each upright board beside the Han Solo relief: the placement is the board's foot on the playfield.
LED_BOARDS = {
	f"{side} LED board base": tuple(f"lamp.{first + index}-han-solo-{side}-{index + 1}.emitter" for index in range(4)) for side, first in (("left", 49), ("right", 53))
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> dict[str, dict[str, Any]]:
	seeds = {}
	for name, (path, digest) in SEEDS.items():
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
		seeds[name] = load_json(root / path)
		if seeds[name]["machine_id"] != MACHINE_ID:
			raise RuntimeError("spatial seeds belong to another machine")
	return seeds


def object_points(seeds: dict[str, dict[str, Any]]) -> dict[str, tuple[float, float]]:
	"""The normalized points that controls and parts are compared with.

	They are table objects, reads on the scan, parts of a drawing carried through that page's fit, and the printed features
	of the scan that the cameras were solved from.
	"""
	photos = seeds["register"]
	points = {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in photos["objects"].items()}
	image = photos["pages"]["scan"]["image"]
	on_scan = lambda pixel: (pixel[0] / image["width"], pixel[1] / image["height"])
	points.update({f"scan {name}": on_scan(read["pixel"]) for name, read in photos["pages"]["scan"]["reads"].items()})
	points.update({f"art.{name}": on_scan(pixel) for name, pixel in seeds["cameras"]["scan_points"].items()})
	points.update({f"below.{name}": on_scan(pixel) for name, pixel in seeds["below"]["scan_points"].items()})
	fits: dict[str, Any] = {}
	for name, item in photos["drawn"].items():
		page = item["page"]
		if page not in fits:
			fits[page] = register.homography(register._pairs(photos, page, points))
		points[f"drawn {name}"] = register.project(fits[page], tuple(photos["pages"][page]["reads"][item["read"]]["pixel"]))
	return points


def assembly_plan(seeds: dict[str, dict[str, Any]], located: dict[str, Any], places: dict[str, tuple[float, float]]) -> dict[str, dict[str, float]]:
	"""Carry the magna-diverter's own plan drawing onto the playfield through its two photographed barrels.

	The plan is a view from above, so a turn, a scale and a shift place it. It then predicts where the ramp magnet and the
	slide coil sit, which has to agree with the places read on the location drawing.
	"""
	plan = seeds["register"]["assembly_plan"]
	point = lambda name: complex(*plan["reads"][name]["pixel"])
	table = lambda name: complex(located[name]["x"] * WIDTH, located[name]["y"] * HEIGHT)
	(left, right), (barrel_left, barrel_right) = plan["barrels"], ("left barrel", "right barrel")
	turn = (table(right) - table(left)) / (point(barrel_right) - point(barrel_left))
	result = {}
	for name, read in plan["checks"].items():
		seen = table(left) + turn * (point(read) - point(barrel_left))
		x, y = seen.real / WIDTH, seen.imag / HEIGHT
		offset = math.dist((x, y), places[name])
		if offset > seeds["register"]["limit"]:
			raise ValueError(f"{name}: {offset:.3f} from its place on the assembly plan")
		result[name] = {"x": round(x, 3), "y": round(y, 3), "offset": round(offset, 3)}
	return result


def _on_table(place: complex) -> tuple[float, float]:
	return place.real / WIDTH, place.imag / HEIGHT


def _similarity(pairs: list[tuple[complex, complex]]) -> tuple[complex, complex]:
	"""The turn with scale and the shift that lay the first points of the pairs on the second ones, by least squares."""
	middle = [sum(values) / len(pairs) for values in zip(*pairs)]
	turn = sum((a - middle[0]).conjugate() * (b - middle[1]) for a, b in pairs) / sum(abs(a - middle[0]) ** 2 for a, _ in pairs)
	return turn, middle[1] - turn * middle[0]


def _bench_frame(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]], plan: dict[str, Any], shaft: complex) -> tuple[complex, complex, dict[str, float]]:
	"""Where the shaft hole and the tip pin of the cannon's frame lie, seen on the one photograph without the toy on top.

	The frame turns with the shaft and is level, so its height is the one at which its shaft hole lies nearest the shaft.
	"""
	photo = seeds["cameras"]["photos"][plan["photo"]]
	size = (photo["image"]["width"], photo["image"]["height"])
	controls = [(tuple(photo["reads"][read]), [objects[name][0] * WIDTH, objects[name][1] * HEIGHT, 0.0]) for read, name in photo["controls"].items()]
	camera = cameras.solve_camera(photo["start"], size, controls)
	def seen(name: str, height: float) -> complex:
		x, y, _ = cameras.locate_level(camera, size, tuple(plan["photo_reads"][name]["pixel"]), height, (WIDTH, HEIGHT))
		return complex(x * WIDTH, y * HEIGHT)
	low, high = 0.0, 300.0
	for _ in range(24):
		first, second = low + (high - low) / 3, high - (high - low) / 3
		low, high = (low, second) if abs(seen("shaft", first) - shaft) < abs(seen("shaft", second) - shaft) else (first, high)
	height = (low + high) / 2
	hole = seen("shaft", height)
	return hole, seen("tip pin", height), {"height": round(height), "hole_offset": round(math.dist(_on_table(hole), _on_table(shaft)), 3)}


def assembly_plans(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]], located: dict[str, Any], places: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Lay three assembly drawings over what the photographs show and compare the switches they carry with their placements."""
	limit = seeds["below"]["limit"]
	table = lambda part: complex(located[part]["x"] * WIDTH, located[part]["y"] * HEIGHT)
	result: dict[str, dict[str, Any]] = {}
	for key, plan in seeds["below"]["plans"].items():
		point = lambda name: complex(*plan["reads"][name]["pixel"])
		entry: dict[str, Any] = {}
		if plan["kind"] == "plan":
			pairs = [(point(name), table(part)) for name, part in plan["fit"].items()]
			turn, shift = _similarity(pairs)
			entry["largest_fit_offset"] = round(max(math.dist(_on_table(turn * a + shift), _on_table(b)) for a, b in pairs), 3)
			place = lambda name: turn * point(name) + shift
		elif plan["kind"] == "row":
			(left, first), (middle, second) = ((name, table(part)) for name, part in plan["fit"].items())
			place = lambda name: second + (second - first) * abs(point(name) - point(middle)) / abs(point(middle) - point(left))
		else:
			hole, tip, entry = _bench_frame(seeds, objects, plan, table(plan["shaft"]))
			turn = (tip - hole) / (point("tip pin") - point("shaft"))
			place = lambda name: hole + turn * (point(name) - point("shaft"))
			if entry["hole_offset"] > limit:
				raise ValueError(f"{key}: the shaft hole lies {entry['hole_offset']} from the shaft")
		if entry.get("largest_fit_offset", 0) > limit:
			raise ValueError(f"{key}: the drawing does not fit the photographed parts")
		entry["predicted"] = {}
		for name, read in plan["checks"].items():
			x, y = _on_table(place(read))
			offset = math.dist((x, y), places[name])
			if offset > limit:
				raise ValueError(f"{name}: {offset:.3f} from its place on the {key} drawing")
			entry["predicted"][name] = {"x": round(x, 3), "y": round(y, 3), "offset": round(offset, 3)}
		result[key] = entry
	return result


def seen_below(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]], rows: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""Find the units under the board on photographs of undersides and compare them with their placements."""
	seed = seeds["below"]
	located = cameras.evaluate(seed, objects)
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	for name, part in seed["confirms"].items():
		seen = located["parts"][part]
		offset = math.dist((seen["x"], seen["y"]), places[name])
		if offset > seed["limit"]:
			raise ValueError(f"{name}: {offset:.3f} from the {part} on the undersides")
		rows[name]["below"] = {"part": part, "offset": round(offset, 3), **{key: seen[key] for key in ("x", "y", "height", "photos")}}
	cameras.refuse_swaps([(name, (rows[name]["below"]["x"], rows[name]["below"]["y"])) for name in seed["confirms"]], places)
	plans = assembly_plans(seeds, objects, located["parts"], places)
	for key, plan in plans.items():
		for name, item in plan["predicted"].items():
			rows[name]["drawing"] = {"plan": key, **item}
	return {**located, "plans": plans}


def drawings_alone(row: dict[str, Any]) -> bool:
	"""Whether nothing but pages of the manual, which share one drawing of the playfield, stands behind a placement."""
	if "measurement" not in row:
		return False
	pages = [row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"])]
	return all(page.startswith("pdf") for page in pages) and not {"below", "drawing", "plan"} & set(row)


def board_stability(seeds: dict[str, dict[str, Any]], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""How far the foot of each LED board can lie from its end on the drawing, over every lens and both readers' reads; refuse one that leaves the limit."""
	seed = seeds["cameras"]
	found = photo_camera_stability.measure(seed, objects, list(LED_BOARDS), lens_range="controls")
	loose = {name: item for name, item in found.items() if item["mixed"] > seed["limit"]}
	if loose:
		raise ValueError(f"the foot of an LED board does not hold within {seed['limit']}: {loose}")
	return {"parts": found, "lenses": photo_camera_stability.lens_ranges(seed, objects)}


@functools.lru_cache(maxsize=2)
def _resolve(root: Path) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	seeds = read_seeds(root)
	objects = object_points(seeds)
	measured = register.evaluate(seeds["register"], objects)
	located = cameras.evaluate(seeds["cameras"], objects)
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: the controls do not enclose it")
		rows[name] = {"x": item["x"], "y": item["y"], "measurement": item}
	steady = board_stability(seeds, objects)
	for board, names in LED_BOARDS.items():
		foot = located["parts"][board]
		rows.update({name: {"x": foot["x"], "y": foot["y"], "cameras": foot, "board": board} for name in names})
	for part, item in seeds["cameras"]["parts"].items():
		if "placement" not in item:
			continue
		name, seen = item["placement"], located["parts"][part]
		if name in rows:
			raise ValueError(f"{name} is placed twice")
		rows[name] = {"x": seen["x"], "y": seen["y"], "cameras": seen}
	x, y = objects["drawn q25"]
	slide = "device.q25-magnet-slide.effect"
	rows[slide] = {"x": round(x, 3), "y": round(y, 3)}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	plan = assembly_plan(seeds, located["parts"], places)
	for name, item in plan.items():
		rows[name]["plan"] = item
	cameras.check_placements(seeds["cameras"], located, places)
	below = seen_below(seeds, objects, rows)
	alone = [name for name, row in rows.items() if drawings_alone(row)]
	if alone:
		raise ValueError(f"only the manual's drawings place {', '.join(alone)}")
	return rows, {"register": measured, "cameras": located, "plan": plan, "below": below, "boards": steady}


def settled(root: Path) -> dict[str, dict[str, Any]]:
	"""Every placement the seeds carry, by placement ID."""
	return _resolve(root)[0]


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def of_device(root: Path, identifier: str) -> dict[str, dict[str, Any]]:
	"""The settled placements of one device, in the order of their numbers."""
	number = lambda name: int(name.rsplit(".", 1)[1]) if name.rsplit(".", 1)[1].isdigit() else 0
	rows = settled(root)
	return {name: rows[name] for name in sorted((name for name in rows if split(name)[0] == identifier), key=number)}


def references(row: dict[str, Any]) -> list[str]:
	"""The sources behind one placement."""
	pages = [row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"])] if "measurement" in row else []
	refs = [TABLE_EXTRACTION] if "scan" in pages or "cameras" in row else []
	if {"plan", "drawing", "board"} & set(row) or row.get("cameras", {}).get("object", "").startswith("drawn") or any(page.startswith("pdf") for page in pages):
		refs.append(MANUAL)
	if {"cameras", "plan", "below", "drawing"} & set(row) or any(PAGE_NAMES[page].startswith("a photograph") for page in pages):
		refs.append(PHOTOS)
	return refs


def _photographs(count: int) -> str:
	return "one photograph" if count == 1 else f"{count} photographs"


def _seen(checks: list[dict[str, Any]]) -> str:
	found: dict[str, float] = {}
	for check in checks:
		found[PAGE_NAMES[check["page"]]] = max(check["offset"], found.get(PAGE_NAMES[check["page"]], 0))
	return " and ".join(f"within {offset:.3f} on {page}" for page, offset in found.items())


def sentence(identifier: str, rows: dict[str, dict[str, Any]]) -> str:
	"""How the placements of one device were settled, for its note."""
	what = next((text for prefix, text in MEASURED_PART.items() if identifier.startswith(prefix)), None)
	name, row = next(iter(rows.items()))
	if "board" in row:
		foot = row["cameras"]
		side = row["board"].split(" ", 1)[0]
		return (
			f" Placement: the four LEDs of this side stand one above another on an upright board, so the placement is the foot of the {side} board, located on "
			f"{foot['photos']} photographs, {foot['offset']} from the board's end on the manual's top view (PDF page 72). The LED's own place up the board is not "
			"given: the photographs do not settle it."
		)
	if "cameras" in row:
		seen = row["cameras"]
		how = f"located on {seen['photos']} photographs" if "level_with" not in seen else "located on a photograph of a playfield whose bracket carries no model, at the height of the bracket's lower screw"
		text = f" Placement: {what}, {how}, about {seen['height']} table units above the playfield"
		return text + (f", {seen['offset']} from its place on the coil location drawing (PDF page 7)." if "offset" in seen else ".")
	if "measurement" not in row:
		return f" Placement: {what}, measured on {PAGE_NAMES['pdf-7']}; the plan of the Magna-Diverter Assembly (PDF page 81), laid over the two photographed gun barrels, puts it {row['plan']['offset']} away."
	checks = [check for item in rows.values() for check in item["measurement"]["checks"]]
	text = f" Placement: {what}, measured on {PAGE_NAMES[row['measurement']['page']]} and found {_seen(checks)}"
	if "plan" in row:
		text += f"; the plan of the Magna-Diverter Assembly (PDF page 81), laid over the two photographed gun barrels, puts it {row['plan']['offset']} away"
	if "below" in row:
		seen = row["below"]
		text += f"; on {_photographs(seen['photos'])} from below, the {seen['part']} lies {seen['offset']} away, about {-seen['height']} table units under the board"
	if "drawing" in row:
		text += f"; {PLAN_NAMES[row['drawing']['plan']]}, puts it {row['drawing']['offset']} away"
	return text + "."


def summary(root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements."""
	seeds = read_seeds(root)
	_, results = _resolve(root)
	photos, views, under = seeds["register"], seeds["cameras"], seeds["below"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"],
		},
		"photo_cameras": {
			**entry("cameras"), "limit": views["limit"], "pixel_limit": views["pixel_limit"],
			"photos": {key: {**value, "locator": views["photos"][key]["locator"], "image_sha256": views["photos"][key]["image"]["sha256"]} for key, value in results["cameras"]["photos"].items()},
			"parts": results["cameras"]["parts"], "board_stability": results["boards"],
		},
		"cameras_below": {
			**entry("below"), "limit": under["limit"], "pixel_limit": under["pixel_limit"],
			"photos": {key: {**value, "locator": under["photos"][key]["locator"], "image_sha256": under["photos"][key]["image"]["sha256"]} for key, value in results["below"]["photos"].items()},
			"parts": results["below"]["parts"], "confirms": under["confirms"],
			"plans": {key: {**value, "locator": under["plans"][key]["locator"], "image_sha256": under["plans"][key]["image"]["sha256"]} for key, value in results["below"]["plans"].items()},
		},
		"assembly_plan": {"locator": photos["assembly_plan"]["locator"], "image_sha256": photos["assembly_plan"]["image"]["sha256"], "predicted": results["plan"]},
		"retained_folders": dict(FOLDERS),
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None, manuals: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	folders = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts, "manuals": manuals / "by-machine" if manuals else None}
	pages = [*seeds["register"]["pages"].values(), seeds["register"]["assembly_plan"], *(photo for name in ("cameras", "below") for photo in seeds[name]["photos"].values()), *seeds["below"]["plans"].values()]
	for image in (page["image"] for page in pages):
		if folders[image["root"]] is not None and sha(folders[image["root"]] / image["path"]) != image["sha256"]:
			raise RuntimeError(f"retained picture changed: {image['path']}")
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	if vpx_sources is not None:
		for name, item in seeds["register"]["objects"].items():
			body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
			centre = body.get("center") or body["position"]
			if (centre["x"], centre["y"]) != (item["x"], item["y"]):
				raise RuntimeError(f"table object changed: {name}")

"""Measured positions of the Black Knight 2000 record.

Two pinned seeds carry the evidence. The photo register measures holes, bulbs and slots on pictures of
several boards and compares them with each other and with the retained table's objects. The callout seed
fits the numbered callouts of the manual's location drawings. ``apply`` replaces the playfield placements
that the curator took from the table with the resolved ones; ``summary`` reports how each was settled.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.black-knight-2000.1989"
GAME = "bk2k_l4"
REGISTER = Path("tools/seeds/williams/black-knight-2000-1989-photo-register.json")
REGISTER_SHA256 = "56875c3ce89165af9f69c094107f930ee668a174416f1d3d3cd4a28e2f6ee879"
CALLOUTS = Path("tools/seeds/williams/black-knight-2000-1989-callouts.json")
CALLOUTS_SHA256 = "5f8c66c30e39eb44e1c2a40a5398c3673ea1ea3cd6e0be3716c8258f42e8ec1c"
WIDTH, HEIGHT = 954.0, 2052.0
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "a745dc8128ced0d0b2b7ee875f5a63116d3b72bc3e65d08df92cdbd4c5fc6cb1",
	"scan": "f5ce4da3296fd99f0e8fec74cf4ef075e230fd4e5d1540401940831bc03cf861",
	"placement-reads": "d37cad51519aa3eb3a9756efd74536102c5a8bebf3688c802c109d99c84e839a",
}
EXTRACTION = Path("williams/black-knight-2000-1989/extracted-vpxtool")
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02

TABLE = "vpx-table.black-knight-2000-flupper-1-1"
TABLE_EXTRACTION = "vpx-extraction.black-knight-2000-flupper-1-1"
MANUAL = "manual.williams.black-knight-2000.operations"
PHOTOS = "photographs.black-knight-2000.owners"
SCAN = "scan.black-knight-2000.lower-board"

# Lights of the table's two G.I. collections with no socket on any photographed board. Their placement IDs are retired.
REMOVED = {
	"device.upf-g-i-relay.emitter.8": "GI12", "device.upf-g-i-relay.emitter.16": "GI6", "device.upf-g-i-relay.emitter.17": "GI7",
	"device.upf-g-i-relay.emitter.19": "GI31", "device.upf-g-i-relay.emitter.20": "GI32", "device.upf-g-i-relay.emitter.22": "GI33",
	"device.upf-g-i-relay.emitter.23": "GI34", "device.lpf-g-i-relay.emitter.8": "GI18", "device.lpf-g-i-relay.emitter.9": "GI20",
}
# A slingshot's two switches sit on its rubber beside the kicker, so they are placed at the slingshot whose coil the drawing calls out.
FOLLOWS = {
	"switch.matrix-18.sensor": "device.left-slingshot.effect",
	"switch.matrix-20.sensor": "device.right-slingshot.effect",
}
# What was measured where the device itself is not the measured part.
MEASURED_PART = {
	"switch.matrix-10.sensor": "the outhole's ball rest",
	"device.outhole-kicker.effect": "the outhole's ball rest",
	"switch.matrix-11.sensor": "the switch wire in the trough",
	"switch.matrix-12.sensor": "the switch wire in the trough",
	"switch.matrix-13.sensor": "the switch wire in the trough",
	"switch.matrix-16.sensor": "the switch at one end of the drawbridge motor",
	"switch.matrix-24.sensor": "the switch at the other end of the drawbridge motor",
	"switch.matrix-41.sensor": "the outer sixth of the three-target slot",
	"switch.matrix-42.sensor": "the middle of the three-target slot",
	"switch.matrix-43.sensor": "the outer sixth of the three-target slot",
	"switch.matrix-45.sensor": "the middle of the three-target slot",
	"device.left-3-bank-drop-target-reset.effect": "the middle of the three-target slot",
	"device.right-3-bank-drop-target-reset.effect": "the middle of the three-target slot",
	"device.motor-targets-upf-relay.effect": "the slot of the drawbridge targets",
	"device.lpf-ramp-flasher.emitter": "the screw hole of its bulb holder",
	"device.upf-lockup-kickback-flasher.emitter": "the screw hole of its bulb holder",
	"device.right-eject-and-upper-flipper-flashers.emitter.2": "the screw of its bulb holder",
	"device.upf-big-red-bolt-flasher.emitter.2": "its bulb holder",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	for path, digest in ((REGISTER, REGISTER_SHA256), (CALLOUTS, CALLOUTS_SHA256)):
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
	photos, callouts = load_json(root / REGISTER), load_json(root / CALLOUTS)
	if {photos["machine_id"], callouts["machine_id"]} != {MACHINE_ID}:
		raise RuntimeError("spatial seeds belong to another machine")
	return photos, callouts


def object_points(photos: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in photos["objects"].items()}


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def resolve(photos: dict[str, Any], callouts: dict[str, Any], table: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Every settled placement; ``table`` holds the table coordinates by placement ID."""
	objects = object_points(photos)
	measured = register.evaluate(photos, objects)
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		near = [check for check in item["checks"] if "object" in check]
		row = {"x": item["x"], "y": item["y"], "measurement": item}
		if near:
			if len(near) != 1 or near[0]["offset"] > TABLE_AGREEMENT:
				raise ValueError(f"{name}: the table object does not confirm the measurement")
			row.update(x=round(objects[near[0]["object"]][0], 6), y=round(objects[near[0]["object"]][1], 6), object=near[0]["object"], object_offset=near[0]["offset"])
		rows[name] = row
	for name, item in photos["single_reads"].items():
		if name in rows:
			raise ValueError(f"{name} is placed twice")
		page = photos["pages"][item["page"]]
		pairs = [(tuple(c["pixel"]), objects[c["object"]] if "object" in c else _on_picture(photos["pages"][c["page"]], c["read"])) for c in page["controls"]]
		pixel = tuple(page["reads"][item["read"]]["pixel"])
		if not register.inside(pixel, register.hull([p for p, _ in pairs])):
			raise ValueError(f"{name}: a single read must lie among its page's controls")
		x, y = register.project(register.homography(pairs), pixel)
		rows[name] = {"x": round(x, 3), "y": round(y, 3), "single": {"page": item["page"], "read": item["read"]}}
	for name in callouts["checks"]:
		if name not in rows:
			rows[name] = {"x": table[name][0], "y": table[name][1], "from_table": True}
	decided = drawing.evaluate(callouts, {name: (row["x"], row["y"]) for name, row in rows.items()})
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")}
	for name, other in FOLLOWS.items():
		if name in rows or table[name] != (rows[other]["x"], rows[other]["y"]):
			raise ValueError(f"{name} does not lie at {other}")
		rows[name] = {"x": rows[other]["x"], "y": rows[other]["y"], "follows": other, "callout": rows[other]["callout"]}
	for name, row in rows.items():
		seen = row.get("measurement", {})
		row["status"] = "validated" if seen.get("enclosed") or "extrapolation" in seen or row.get("callout", {}).get("agrees") else "observed"
	return rows


def _on_picture(page: dict[str, Any], read: str) -> tuple[float, float]:
	if page.get("frame") != "table":
		raise ValueError("a control may only be tied to the table's picture")
	(x, y), image = page["reads"][read]["pixel"], page["image"]
	return x / image["width"], y / image["height"]


def pages_of(row: dict[str, Any]) -> list[str]:
	pages = [row["measurement"]["page"], *(c["page"] for c in row["measurement"]["checks"] if "page" in c)] if "measurement" in row else []
	return pages + ([row["single"]["page"]] if "single" in row else [])


def references(row: dict[str, Any], photos: dict[str, Any]) -> list[str]:
	refs = [TABLE, TABLE_EXTRACTION] if "object" in row or "from_table" in row or "follows" in row else []
	for page in pages_of(row):
		path = photos["pages"][page]["image"]["path"]
		refs += [TABLE, TABLE_EXTRACTION] if "extracted-vpxtool" in path else [SCAN] if "/scan/" in path else [MANUAL] if "/placement-reads/" in path else [PHOTOS]
	if row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	return list(dict.fromkeys(refs))


def sentence(name: str, row: dict[str, Any], callouts: dict[str, Any]) -> str:
	"""How one placement was settled, for its device note."""
	parts = []
	if "object" in row:
		parts.append(f"the table's {row['object']}")
	elif "from_table" in row:
		parts.append("the table's own object")
	elif "follows" in row:
		parts.append(f"the slingshot of {row['follows'].removesuffix('.effect')}, a projection of the two contacts on its rubber")
	else:
		parts.append(MEASURED_PART.get(name, "its hole"))
	if "measurement" in row:
		item = row["measurement"]
		checks = [check for check in item["checks"] if "page" in check]
		part = f" ({MEASURED_PART[name]})" if "object" in row and name in MEASURED_PART else ""
		parts.append(f"measured{part} on {item['page']}, seen within {max(check['offset'] for check in checks)} on {', '.join(check['page'] for check in checks)}" + (f", {row['object_offset']} from the table object" if "object" in row else ""))
		if "extrapolation" in item:
			parts.append(f"extrapolated from photographs of two boards that agree within {item['extrapolation']['disagreement']} ({register.extrapolation_figures(item['extrapolation'])})")
	if "single" in row:
		parts.append(f"measured on {row['single']['page']} only")
	if "callout" in row:
		callout = row["callout"]
		offset = max(callout["control_offset"], callout["callout_offset"])
		parts.append(f"callout {callout['label']} of the {callouts['pages'][callout['page']]['locator'].split(': ')[1]} drawing ends {offset} away")
	return "; ".join(parts)


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Replace every playfield placement by the settled ones and return them."""
	photos, callouts = read_seeds(root)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	table = {p["id"]: (p["x"], p["y"]) for device in devices.values() for p in device.get("spatial", {}).get("placements", [])}
	rows = resolve(photos, callouts, table)
	lost = set(table) - set(rows)
	if lost != set(REMOVED):
		raise RuntimeError(f"placements neither settled nor retired: {sorted(lost ^ set(REMOVED))}")
	placed: dict[str, list[str]] = {}
	for name in rows:
		placed.setdefault(split(name)[0], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		names.sort(key=lambda name: int(name.rsplit(".", 1)[1]) if name.rsplit(".", 1)[1].isdigit() else 0)
		placements = [{"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], photos)}} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		text = sentence(names[0], rows[names[0]], callouts) if len(names) == 1 else " ".join(f"{name.removeprefix(identifier + '.')}: {sentence(name, rows[name], callouts)}." for name in names)
		device["physical"]["notes"] += (" Position (pages as in the spatial report): " + text).rstrip(".") + "."
	return rows


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements behind ``definition``."""
	photos, callouts = read_seeds(root)
	placements = {p["id"]: p for key in ("inputs", "outputs") for device in definition[key] for p in device.get("spatial", {}).get("placements", [])}
	measured = register.evaluate(photos, object_points(photos))
	decided = drawing.evaluate(callouts, {name: (p["x"], p["y"]) for name, p in placements.items()})
	return {
		"photo_register": {
			"seed": REGISTER.as_posix(), "sha256": REGISTER_SHA256, "limit": photos["limit"], "read_by": photos["read_by"],
			"pages": {key: {**measured["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": measured["positions"], "single_reads": photos["single_reads"],
		},
		"drawing_callouts": {
			"seed": CALLOUTS.as_posix(), "sha256": CALLOUTS_SHA256, "limit": callouts["limit"], "read_by": callouts["read_by"],
			"corrections": {key: page["corrections"] for key, page in callouts["pages"].items() if "corrections" in page},
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in decided["pages"].items()}, "placements": decided["placements"],
		},
		"projections": {name: f"placed at {other}" for name, other in FOLLOWS.items()},
		"measured_parts": MEASURED_PART,
		"retired_placements": {name: f"the table's light {light} has no socket on any photographed board" for name, light in REMOVED.items()},
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare both seeds with the retained files they were read from."""
	photos, callouts = read_seeds(root)
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	roots = {"review-artifacts": review_artifacts, "vpx-sources": vpx_sources, "review_artifacts": review_artifacts}
	for page in [*photos["pages"].values(), *callouts["pages"].values()]:
		base = roots[page["image"]["root"]]
		if base is not None and sha(base / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	if vpx_sources is None:
		return
	points = {}
	for name, item in photos["objects"].items():
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		if "drag_point" in item:
			x, y = (body["drag_points"][item["drag_point"]][axis] for axis in "xy")
		elif item.get("centroid"):
			x, y = (round(sum(point[axis] for point in body["drag_points"]) / len(body["drag_points"]), 4) for axis in "xy")
		else:
			centre = body.get("center") or body["position"]
			x, y = centre["x"], centre["y"]
		if (x, y) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")
		points[name] = (x / WIDTH, y / HEIGHT)
	for page in callouts["pages"].values():
		for control in page["controls"]:
			if sha(vpx_sources / EXTRACTION / control["object_file"]) != control["object_sha256"]:
				raise RuntimeError(f"table object changed: {control['object_file']}")
			if control["object"] in points and register.distance(points[control["object"]], tuple(control["xy"])) > 1e-6:
				raise RuntimeError(f"control does not lie at its table object: {control['object']}")

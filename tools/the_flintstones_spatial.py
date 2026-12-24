"""Measured positions of The Flintstones record.

Two pinned seeds carry the evidence. The photo register compares the openings and insert windows of the table's flat picture of
the playfield with the same parts on photographs of the undersides of two bare boards, of one of them with its lamp boards
fitted, and of a second machine. The callout seed compares the placements with the factory location drawings. ``apply`` gives
the definition its placements and decides which of them the evidence validates; ``summary`` reports how.
"""

from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.the-flintstones.1994"
GAME = "fs_lx5"
REGISTER = Path("tools/seeds/williams/the-flintstones-1994-photo-register.json")
REGISTER_SHA256 = "40f2189e94f299ee0fb0ecd12c630a61aab8e47ce7aa215a4f88fa012ce3f7f2"
CALLOUTS = Path("tools/seeds/williams/the-flintstones-1994-callouts.json")
WIDTH, HEIGHT = 964.0, 2162.0
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "2b92e854a3523130e6929207b4a526ccfe0ab1128aaceddcf3102bfce4f2e45f",
	"placement-reads": "de03ac77e0329187be037143cb399299aa678279115976bd9f2c1471e4f571b0",
}
EXTRACTION = Path("williams/the-flintstones-1994/extracted-vpxtool")

TABLE = "vpx-table.the-flintstones-1-25-7"
MANUAL = "manual.williams.the-flintstones.1994.operations-manual"
ROM = "rom.the-flintstones.name-tables"
PHOTOS = "photographs.the-flintstones.owners"
CALLOUT_SOURCE = "drawing-callouts.the-flintstones.2026-12-24"

# A placement that takes the measurement of another one: the popper's coil and optos act at one hole, the two windings of a
# flipper turn one shaft.
FOLLOWS = {
	"device.top-popper.effect": "switch.matrix-36.sensor",
	"device.lower-left-flipper-hold.effect": "device.lower-left-flipper-power.effect",
	"device.lower-right-flipper-hold.effect": "device.lower-right-flipper-power.effect",
	"device.upper-right-flipper-hold.effect": "device.upper-right-flipper-power.effect",
}
# The middle of a bulb in the table's mesh of all general-illumination and flasher bulbs, where the table has no single object.
MESH_FILE = "gameitems/Primitive.RG_Bulbs.obj"
MESH_BULB = {"device.bowl-o-rama-flasher.emitter": (0.3122, 0.2654)}
# The drawing numbers the four targets of the 4-bank from the front, the ROM and the lamps from the rear: R-O-C-K.
DROP_TARGET_LABEL = {41: "44", 42: "43", 43: "42", 44: "41"}
GATE = ("device.left-up-down-gate.effect", "Gate.Gate4.json")
GATE_POSITION = (0.515772, 0.022302)
MEASURED_PART = {
	"device.under-left-ramp-flasher.emitter": "the hole of its bulb",
	"device.under-right-ramp-flasher.emitter": "the hole of its bulb",
	"device.freds-choice-flasher.emitter": "the hole of the bulb that the location drawing shows",
	"device.boulder-machine-flasher.emitter": "the hole of its bulb",
	"device.dig-millions-flasher.emitter": "the middle of the round window under which its bulb stands",
	"device.popper-ramp-flasher.emitter.1": "its socket",
	"device.popper-ramp-flasher.emitter.2": "its socket",
	"device.lower-left-flipper-power.effect": "the shaft hole of the flipper",
	"device.lower-right-flipper-power.effect": "the shaft hole of the flipper",
	"device.upper-right-flipper-power.effect": "the shaft hole of the flipper",
	"switch.matrix-36.sensor": "the popper hole",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	if sha(root / REGISTER) != REGISTER_SHA256:
		raise RuntimeError(f"spatial evidence absent or changed: {REGISTER}")
	photos, callouts = load_json(root / REGISTER), load_json(root / CALLOUTS)
	if photos["machine_id"] != MACHINE_ID or callouts["machine_id"] != MACHINE_ID:
		raise RuntimeError("spatial seeds belong to another machine")
	return photos, callouts


def lamp_placement(name: str) -> str:
	"""``lamp 41L`` is the first emitter of lamp 41, ``lamp 51`` the only one of lamp 51."""
	number = name.removeprefix("lamp ")
	return f"lamp.matrix-{number[:2]}.emitter" + {"": "", "L": ".1", "R": ".2"}[number[2:]]


def resolve(seed: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every measured placement and the results of the checks."""
	objects = {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seed["objects"].items()}
	measured = register.evaluate(seed, objects)
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row: dict[str, Any] = {"x": item["x"], "y": item["y"], "measurement": item, "settled": item["enclosed"] or "extrapolation" in item}
		for check in item["checks"]:
			if "object" in check:
				# The table's own coordinate stays where the measurement confirms it.
				x, y = objects[check["object"]]
				row.update(x=round(x, 6), y=round(y, 6), object=check["object"], object_offset=check["offset"])
		rows[name] = row
	return rows, measured


def drop_targets(callouts: dict[str, Any], points: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""How far each target of the 4-bank lies from the drawn target at its place, whatever number the drawing gives it."""
	page = callouts["pages"]["pdf-108"]
	transform = drawing.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
	reads = {read["label"]: drawing.apply(transform, read["pixel"]) for read in page["reads"] if read["label"] in DROP_TARGET_LABEL.values()}
	if len(reads) != len(DROP_TARGET_LABEL):
		raise ValueError("the drawing does not mark the four targets of the 4-bank")
	offsets = {}
	for address, label in DROP_TARGET_LABEL.items():
		point = points[f"switch.matrix-{address}.sensor"]
		if min(reads, key=lambda other: drawing.distance(reads[other], point)) != label:
			raise ValueError(f"target {address} does not stand at the drawn target {label}")
		offsets[f"switch.matrix-{address}.sensor"] = round(drawing.distance(reads[label], point), 4)
	return {"offsets": offsets, "limit": callouts["limit"], "drawn_number_at_its_place": {str(address): label for address, label in DROP_TARGET_LABEL.items()}}


def sentence(name: str, row: dict[str, Any]) -> str:
	"""How one placement was measured, for its device note."""
	item = row["measurement"]
	seen = [check for check in item["checks"] if "page" in check]
	part = MEASURED_PART.get(name, "the window of the insert" if name.startswith("lamp.") else "the slot of the switch")
	where = "the table's picture of the playfield" if item["page"] == "picture" else f"photograph {item['page']}"
	names = sorted({check["page"] for check in seen})
	found = "the socket below it" if name.startswith("lamp.") else "it"
	text = f"{part}, measured on {where}; {found} lies within {max(check['offset'] for check in seen)} of that on photograph{'s' if len(names) > 1 else ''} {', '.join(names)}"
	if "extrapolation" in item:
		text += f", outside the controls of two photographs of different boards that predict held-out controls ({register.extrapolation_figures(item['extrapolation'])})"
	if "object" in row:
		text += f"; the table's object lies {row['object_offset']} away and gives the coordinate"
	return text


def placement(name: str, point: tuple[float, float], refs: list[str]) -> dict[str, Any]:
	role = "emitter" if ".emitter" in name else "effect" if ".effect" in name else "sensor"
	return {"id": name, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": {"status": "observed", "source_refs": refs}}


def apply(definition: dict[str, Any], root: Path) -> None:
	photos, callouts = read_seeds(root)
	rows, _ = resolve(photos)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	placements = {item["id"]: item for device in devices.values() for item in (device.get("spatial") or {}).get("placements") or []}
	added: dict[str, dict[str, Any]] = {}
	for name, item in photos["objects"].items():
		if name.startswith("lamp "):
			identifier = lamp_placement(name)
			added[identifier] = placement(identifier, (round(item["x"] / WIDTH, 6), round(item["y"] / HEIGHT, 6)), [TABLE])
	for identifier, point in MESH_BULB.items():
		added[identifier] = placement(identifier, point, [TABLE])
	for identifier in callouts["measurements"]:
		added[identifier] = placement(identifier, drawing.measured(callouts, identifier), [MANUAL, CALLOUT_SOURCE])
	added[GATE[0]] = placement(GATE[0], GATE_POSITION, [TABLE, PHOTOS])
	for name, row in rows.items():
		target = placements.get(name) or added.setdefault(name, placement(name, (row["x"], row["y"]), []))
		target.update(x=row["x"], y=row["y"], provenance={"status": "observed", "source_refs": ([TABLE] if "object" in row else []) + [PHOTOS]})
	for name in sorted(added):
		if name in placements:
			raise ValueError(f"{name} is placed twice")
		owner = devices[name.split(".emitter")[0].split(".effect")[0]]
		owner.setdefault("spatial", {"status": "observed", "placements": []})["placements"].append(added[name])
	placements.update(added)
	for name, other in FOLLOWS.items():
		placements[name].update(x=placements[other]["x"], y=placements[other]["y"], provenance={"status": "observed", "source_refs": list(placements[other]["provenance"]["source_refs"])})
	drawing.apply_to_definition(definition, callouts, CALLOUT_SOURCE)
	for name, row in rows.items():
		if row["settled"]:
			placements[name]["provenance"]["status"] = "validated"
	for name, other in FOLLOWS.items():
		if placements[other]["provenance"]["status"] == "validated":
			placements[name]["provenance"]["status"] = "validated"
	targets = drop_targets(callouts, drawing.placements_of(definition))
	for name, offset in targets["offsets"].items():
		if offset > targets["limit"]:
			raise ValueError(f"{name} lies {offset} from the drawn target at its place")
		placements[name]["provenance"] = {"status": "validated", "source_refs": [TABLE, CALLOUT_SOURCE, ROM, PHOTOS]}
	for device in devices.values():
		mine = [item for item in (device.get("spatial") or {}).get("placements") or []]
		if not mine:
			continue
		device["spatial"]["status"] = "validated" if all(item["provenance"]["status"] == "validated" for item in mine) else "observed"
		texts = [sentence(item["id"], rows[item["id"]]) for item in mine if item["id"] in rows]
		texts += [f"the place of {FOLLOWS[item['id']].rsplit('.', 1)[0]}" for item in mine if item["id"] in FOLLOWS]
		if texts:
			device["physical"]["notes"] += f" Position (see the spatial report): {'. '.join(texts)}."
		open_ones = [item["id"] for item in mine if item["provenance"]["status"] == "observed" and item["id"] in callouts["excluded_checks"]]
		if device["kind"] == "lamp" and open_ones:
			device["physical"]["notes"] += " " + " ".join(f"{name.split('.emitter')[-1].lstrip('.') and 'Emitter ' + name.rsplit('.', 1)[1] or 'The emitter'} stays observed at the table's light: {callouts['excluded_checks'][name]}." for name in open_ones)


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements behind ``definition``."""
	photos, callouts = read_seeds(root)
	_, measured = resolve(photos)
	points = drawing.placements_of(definition)
	check = drawing.evaluate(callouts, points, callouts["limit"])
	drawn = drawing.summary(callouts, check, CALLOUTS.as_posix(), sha(root / CALLOUTS))
	# The shared rule text names the default limit; this record uses a stricter one.
	drawn["rule"] = drawn["rule"].replace(f"within {drawing.LIMIT} normalized", f"within {callouts['limit']} normalized")
	return {
		"drawing_callouts": {**drawn, "excluded": callouts["excluded_checks"], "measured_on_a_drawing": callouts["measurements"], "drop_targets": drop_targets(callouts, points)},
		"photo_register": {
			"seed": REGISTER.as_posix(), "sha256": REGISTER_SHA256, "read_by": photos["read_by"], "limit": photos["limit"], "rejected_reads": photos["rejected_reads"],
			"pages": {key: {**measured["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"], **({"board": page["board"]} if "board" in page else {})} for key, page in photos["pages"].items()},
			"positions": measured["positions"],
		},
		"follows": FOLLOWS,
		"retained_folders": {f"{MACHINE_ID}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None, manuals: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	photos, callouts = read_seeds(root)
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	roots = {"review-artifacts": review_artifacts, "vpx-sources": vpx_sources, "manuals": manuals}
	for page in (*photos["pages"].values(), *callouts["pages"].values()):
		base = roots[page["image"]["root"]]
		if base is not None and sha(base / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	if vpx_sources is None:
		return
	items = vpx_sources / EXTRACTION / "gameitems"
	for name, item in photos["objects"].items():
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		place = body.get("center") or body["position"]
		if (place["x"], place["y"]) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")
	gate = next(iter(load_json(items / GATE[1]).values()))["center"]
	if (round(gate["x"] / WIDTH, 6), round(gate["y"] / HEIGHT, 6)) != GATE_POSITION:
		raise RuntimeError("the table's gate changed")
	body = next(iter(load_json(vpx_sources / EXTRACTION / MESH_FILE.replace(".obj", ".json")).values()))
	scale, origin = body["size"], body["position"]
	vertices = [tuple(float(value) for value in line.split()[1:3]) for line in (vpx_sources / EXTRACTION / MESH_FILE).read_text(encoding="utf-8").splitlines() if line.startswith("v ")]
	for name, (x, y) in MESH_BULB.items():
		at = (x * WIDTH, y * HEIGHT)
		bulb = [point for point in (((vx * scale["x"] + origin["x"]), (-vy * scale["y"] + origin["y"])) for vx, vy in vertices) if math.dist(point, at) < 20]
		if not bulb:
			raise RuntimeError(f"no bulb of the mesh at {name}")
		middle = [(min(point[axis] for point in bulb) + max(point[axis] for point in bulb)) / 2 for axis in (0, 1)]
		if math.dist(middle, at) > 0.5:
			raise RuntimeError(f"the mesh bulb of {name} moved: {middle}")

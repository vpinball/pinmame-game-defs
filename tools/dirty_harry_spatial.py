"""Measured positions of the Dirty Harry record.

Two pinned seeds carry the evidence. The photo register compares the openings and insert windows of the table's flat picture of
the playfield with the underside of a bare board and with two views of the lit underside of a complete machine. The callout seed
compares the placements with the factory location drawings. ``apply`` gives the definition its placements and decides which of
them the evidence validates; ``summary`` reports how.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.dirty-harry.1995"
GAME = "dh_lx2"
REGISTER = Path("tools/seeds/williams/dirty-harry-1995-photo-register.json")
REGISTER_SHA256 = "67690620a3fe66a5efc4d969e3fd8a7fe10b9bd698a7eb20cfa187da5f3b402d"
CALLOUTS = Path("tools/seeds/williams/dirty-harry-1995-callouts.json")
WIDTH, HEIGHT = 964.0, 2162.0
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "506763c990d96d9cea94792a0356d3977f56f9d1873efff94dee96017b5eb23b",
	"placement-reads": "6ed95a3ddf07ac45eb0cb96b8ef0edcf5a9669c38d7d355b0cbbedae2e4c555f",
}
EXTRACTION = Path("williams/dirty-harry-1995/extracted")

TABLE = "vpx-table.dirty-harry-2-0"
MANUAL = "manual.dirty-harry"
PHOTOS = "photographs.dirty-harry.undersides"
CALLOUT_SOURCE = "drawing-callouts.dirty-harry.2026-12-24"

# Holes that only the photograph of the bare board shows: the table's picture leaves them out.
HOLES = {
	"device.solenoid-18.emitter-1": "hole q14",
	"device.solenoid-21.emitter-1": "hole q30",
}
# The table's dome stands over such a hole and keeps its own coordinate; the offset is reported.
DOMES = {
	"device.solenoid-17.emitter-1": "hole q24",
	"device.solenoid-23.emitter-1": "hole q3",
	"device.solenoid-24.emitter-1": "hole q2",
}
# A placement that takes the place of another one.
FOLLOWS = {
	"switch.matrix-61.sensor-1": ("device.solenoid-9.effect-1", "the opening through which the slingshot's kicker arm works"),
	"switch.matrix-62.sensor-1": ("device.solenoid-10.effect-1", "the opening through which the slingshot's kicker arm works"),
	"device.solenoid-11.effect-1": ("switch.matrix-63.sensor-1", "the centre of the jet bumper"),
	"device.solenoid-12.effect-1": ("switch.matrix-64.sensor-1", "the centre of the jet bumper"),
	"device.solenoid-13.effect-1": ("switch.matrix-65.sensor-1", "the centre of the jet bumper"),
	"device.solenoid-5.effect-1": ("switch.matrix-45.sensor-1", "the popper hole; a photograph of the underside shows the coil there"),
	"device.solenoid-14.effect-1": ("switch.matrix-47.sensor-1", "the popper hole; a photograph of the underside shows the coil at that edge of the board"),
	"device.solenoid-16.effect-1": ("device.solenoid-8.effect-1", "the opening of the trapdoor, which both windings move"),
	"device.solenoid-34.effect-1": ("device.solenoid-33.effect-1", "the shaft of the flipper, which both windings turn"),
	"device.solenoid-46.effect-1": ("device.solenoid-45.effect-1", "the shaft of the flipper, which both windings turn"),
	"device.solenoid-48.effect-1": ("device.solenoid-47.effect-1", "the shaft of the flipper, which both windings turn"),
	"switch.fliptronic-111.sensor-1": ("device.solenoid-45.effect-1", "the shaft of its flipper, a projection: the switch sits on the flipper assembly below the board"),
	"switch.fliptronic-113.sensor-1": ("device.solenoid-47.effect-1", "the shaft of its flipper, a projection: the switch sits on the flipper assembly below the board"),
	"switch.fliptronic-115.sensor-1": ("device.solenoid-33.effect-1", "the shaft of its flipper, a projection: the switch sits on the flipper assembly below the board"),
	"switch.matrix-73.sensor-1": ("device.solenoid-26.effect-1", "the hole of the Safehouse saucer, from which the popper lifts the ball"),
	"device.solenoid-3.effect-1": ("switch.matrix-44.sensor-1", "the chamber of the gun, out of which the coil fires the ball"),
	"device.solenoid-20.effect-1": ("switch.matrix-44.sensor-1", "the chamber of the gun, which stands on the shaft that the motor turns"),
}
# Measured, but not settled by the measurement.
HELD = {
	**{f"gi.string-{string}.emitter-{n}": "the sockets stand there, but no wiring trace proves which string feeds them" for string, count in ((1, 3), (2, 3), (5, 8)) for n in range(1, count + 1)},
	"switch.matrix-76.sensor-1": "the location drawing points at the other side of the gun, and the photographs do not show the colours of the switch's wires",
	"device.solenoid-3.effect-1": "the location drawing ends its leader on the body of the gun, 0.09 away",
	"device.solenoid-14.effect-1": "the location drawing ends its leader at the round socket beside the popper, 0.056 away",
	"device.solenoid-20.effect-1": "the location drawing ends its leader on the rear block of the gun, and the photographs show the motor below the board on the other side",
	"device.solenoid-18.emitter-1": "the location drawing ends its leader 0.05 away",
	"device.solenoid-21.emitter-1": "the hole lies just outside the points that fix the photograph, and no second photograph shows it",
}
MEASURED_PART = {
	"device.solenoid-8.effect-1": "the opening of the trapdoor",
	"device.solenoid-9.effect-1": "the opening through which the slingshot's kicker arm works",
	"device.solenoid-10.effect-1": "the opening through which the slingshot's kicker arm works",
	"device.solenoid-22.emitter-1": "the hole of its socket",
	"device.solenoid-33.effect-1": "the shaft hole of the flipper",
	"device.solenoid-35.effect-1": "the hole of the magnet's core",
	"device.solenoid-45.effect-1": "the shaft hole of the flipper",
	"device.solenoid-47.effect-1": "the shaft hole of the flipper",
	"switch.matrix-18.sensor-1": "the opening for the target",
	"switch.matrix-45.sensor-1": "the popper hole that the opto guards",
	"switch.matrix-46.sensor-1": "the hole of the Warehouse popper's entry",
	"switch.matrix-47.sensor-1": "the popper hole that the opto guards",
	"switch.matrix-54.sensor-1": "the opening for the target",
	"switch.matrix-55.sensor-1": "the opening for the target",
	"switch.matrix-63.sensor-1": "the centre of the jet bumper",
	"switch.matrix-64.sensor-1": "the centre of the jet bumper",
	"switch.matrix-65.sensor-1": "the centre of the jet bumper",
	"switch.matrix-76.sensor-1": "the microswitch at the linkage of the gun's motor",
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


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"] / WIDTH, item["y"] / HEIGHT) for name, item in seed["objects"].items()}


def resolve(seed: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every measured placement and the results of the checks."""
	objects = table_objects(seed)
	measured = register.evaluate(seed, objects)
	rows: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row: dict[str, Any] = {"x": item["x"], "y": item["y"], "measurement": item, "settled": item["enclosed"]}
		for check in item["checks"]:
			if "object" in check:
				# The table's own coordinate stays where the measurement confirms it.
				x, y = objects[check["object"]]
				row.update(x=round(x, 6), y=round(y, 6), object=check["object"], object_offset=check["offset"])
		rows[name] = row
	return rows, measured


def hole_points(seed: dict[str, Any]) -> dict[str, tuple[float, float, bool]]:
	"""Where the holes that only the bare board shows lie on the frame, and whether its controls enclose them.

	As in the register, controls at the hole itself take no share in measuring it.
	"""
	picture, bare = seed["pages"]["picture"], seed["pages"]["bare"]
	size = picture["image"]
	pairs = [(tuple(control["pixel"]), (picture["reads"][control["read"]]["pixel"][0] / size["width"], picture["reads"][control["read"]]["pixel"][1] / size["height"])) for control in bare["controls"]]
	points = {}
	for name, hole in (HOLES | DOMES).items():
		pixel = tuple(bare["reads"][hole]["pixel"])
		rough = register.project(register.homography(pairs), pixel)
		kept = [pair for pair in pairs if register.distance(pair[1], rough) >= register.HOLD_OUT]
		x, y = register.project(register.homography(kept), pixel)
		enclosed = register.inside(pixel, register.hull([source for source, _ in kept]))
		if name in HOLES and name not in HELD and not enclosed:
			raise ValueError(f"{name}: the controls of the bare board do not enclose {hole}")
		points[name] = (round(x, 3), round(y, 3), enclosed)
	return points


def sentence(name: str, row: dict[str, Any]) -> str:
	"""How one placement was measured, for its device note."""
	item = row["measurement"]
	seen = [check for check in item["checks"] if "page" in check]
	lamp = name.startswith("lamp.")
	part = MEASURED_PART.get(name, "the window of the insert" if lamp else "a hole of the board" if name.startswith("gi.") else "the slot of the switch")
	where = "the table's picture of the playfield" if item["page"] == "picture" else f"photograph {item['page']}"
	names = sorted({check["page"] for check in seen})
	found = "the socket or bulb below it" if lamp else "it"
	text = f"{part}, measured on {where}; {found} lies within {max(check['offset'] for check in seen)} of that on photograph{'s' if len(names) > 1 else ''} {', '.join(names)}"
	if not item["enclosed"]:
		text += ", but not between the points that fix the photograph"
	if "object" in row:
		text += f"; the table's object lies {row['object_offset']} away and gives the coordinate"
	return text


def placement(name: str, point: tuple[float, float], refs: list[str]) -> dict[str, Any]:
	return {"id": name, "role": name.rsplit(".", 1)[1].rsplit("-", 1)[0], "space": "playfield", "x": point[0], "y": point[1], "provenance": {"status": "observed", "source_refs": refs}}


def window(seed: dict[str, Any], name: str) -> tuple[float, float]:
	picture = seed["pages"]["picture"]
	x, y = picture["reads"][name]["pixel"]
	return round(x / picture["image"]["width"], 3), round(y / picture["image"]["height"], 3)


def apply(definition: dict[str, Any], root: Path) -> None:
	photos, callouts = read_seeds(root)
	rows, _ = resolve(photos)
	holes = hole_points(photos)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	placements = {item["id"]: item for device in devices.values() for item in (device.get("spatial") or {}).get("placements") or []}
	texts: dict[str, str] = {}

	def put(name: str, point: tuple[float, float], refs: list[str], text: str) -> None:
		if name not in placements:
			owner = devices[name.rsplit(".", 1)[0]]
			mine = owner.setdefault("spatial", {"status": "observed", "placements": []})["placements"]
			placements[name] = placement(name, point, refs)
			mine.append(placements[name])
			mine.sort(key=lambda item: int(item["id"].rsplit("-", 1)[1]))
		placements[name].update(x=point[0], y=point[1], provenance={"status": "observed", "source_refs": list(refs)})
		texts[name] = text

	for name, row in rows.items():
		put(name, (row["x"], row["y"]), ([TABLE] if "object" in row or row["measurement"]["page"] == "picture" else []) + [PHOTOS], sentence(name, row))
	for name, read in photos["windows_without_socket"].items():
		put(name, window(photos, read), [TABLE, PHOTOS], f"the window of the insert, measured on the table's picture of the playfield; {callouts['excluded_checks'][name]}")
	for name in HOLES:
		put(name, holes[name][:2], [PHOTOS], "a hole of the bare board that the table's picture leaves out")
	for name, item in callouts["measurements"].items():
		put(name, drawing.measured(callouts, name), [MANUAL, CALLOUT_SOURCE], item["note"].rstrip("."))
	for name, (*point, enclosed) in holes.items():
		if name in DOMES:
			offset = drawing.distance(point, (placements[name]["x"], placements[name]["y"]))
			if offset > photos["limit"]:
				raise ValueError(f"{name} lies {offset} from the hole of its bulb")
			placements[name]["provenance"]["source_refs"].append(PHOTOS)
			texts[name] = f"the table's dome, {offset:.4f} from the hole of its bulb on the bare board" + ("" if enclosed else ", which lies outside the points that fix that photograph")
	for name, (other, text) in FOLLOWS.items():
		put(name, (placements[other]["x"], placements[other]["y"]), list(placements[other]["provenance"]["source_refs"]), text)
	drawing.apply_to_definition(definition, callouts, CALLOUT_SOURCE)
	for name, row in rows.items():
		if row["settled"]:
			placements[name]["provenance"]["status"] = "validated"
	for name, (other, _) in FOLLOWS.items():
		# The followed placement may have gained its callout source by now; the manual pairs the two parts.
		anchor, own = placements[other]["provenance"], placements[name]["provenance"]
		own.update(status=anchor["status"], source_refs=list(dict.fromkeys([*anchor["source_refs"], *own["source_refs"], MANUAL])))
	for name, reason in HELD.items():
		if name in placements:
			placements[name]["provenance"]["status"] = "observed"
			texts[name] = f"{texts.get(name, 'the bulb of the table')}. It stays observed: {reason}"
	for device in devices.values():
		mine = (device.get("spatial") or {}).get("placements") or []
		if not mine:
			continue
		device["spatial"]["status"] = "validated" if all(item["provenance"]["status"] == "validated" for item in mine) else "observed"
		if told := [item["id"] for item in mine if item["id"] in texts]:
			parts = [(f"{name.rsplit('.', 1)[1]}: " if len(mine) > 1 else "") + texts[name] for name in told]
			note = (device.setdefault("physical", {}).get("notes", "") + f" Position (see the spatial report): {'. '.join(parts)}.").strip()
			device["physical"]["notes"] = note


def summary(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements behind ``definition``."""
	photos, callouts = read_seeds(root)
	_, measured = resolve(photos)
	check = drawing.evaluate(callouts, drawing.placements_of(definition), callouts["limit"])
	drawn = drawing.summary(callouts, check, CALLOUTS.as_posix(), sha(root / CALLOUTS))
	# The shared rule text names the default limit; this record uses a stricter one.
	drawn["rule"] = drawn["rule"].replace(f"within {drawing.LIMIT} normalized", f"within {callouts['limit']} normalized")
	return {
		"drawing_callouts": {**drawn, "excluded": callouts["excluded_checks"], "measured_on_a_drawing": callouts["measurements"]},
		"photo_register": {
			"seed": REGISTER.as_posix(), "sha256": REGISTER_SHA256, "read_by": photos["read_by"], "limit": photos["limit"], "rejected_reads": photos["rejected_reads"],
			"pages": {key: {**measured["pages"][key], "locator": page["locator"], "image_sha256": page["image"]["sha256"], **({"board": page["board"]} if "board" in page else {})} for key, page in photos["pages"].items()},
			"positions": measured["positions"],
			"holes_of_the_bare_board": {name: {"hole": (HOLES | DOMES)[name], "x": x, "y": y, "enclosed": enclosed} for name, (x, y, enclosed) in hole_points(photos).items()},
		},
		"follows": {name: other for name, (other, _) in FOLLOWS.items()},
		"held_as_observed": HELD,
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
	for name, item in photos["objects"].items():
		body = next(iter(load_json(vpx_sources / EXTRACTION / item["file"]).values()))
		place = body.get("center") or body["position"]
		if (place["x"], place["y"]) != (item["x"], item["y"]):
			raise RuntimeError(f"table object changed: {name}")

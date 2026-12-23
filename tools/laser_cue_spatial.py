"""Laser Cue (1984) placements from the retained UnclePaulie 3.0.2 table.

Every placement is an `observed` reading of one pinned table object, or the mean of the five drop
targets for the coil that drops the whole bank. The manual has no location drawing, so no placement
has a drawing check. A lamp uses its modelled bulb, and the light the script binds to the same
number must lie on that bulb.
"""
from __future__ import annotations

import hashlib
import math
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _round_point

SEED = Path("tools/seeds/williams/laser-cue-1984-spatial.json")
SEED_SHA = "8f8c8888416f76758883b093f8162ec245d8ccfe311c3afa50a7cad00d3792d6"
EXCERPT = Path("evidence/excerpts/williams.laser-cue.1984/spatial-method.md")
EXCERPT_SHA = "dce237f4368b92964a2c38d5e7f2767060cb4cc57239db919b144e38bedba045"
RETENTION_SHA = "db3e4d9874b74b753e0b984ce43914f86221ec5af0e2d514a4148aa37044543d"
MACHINE_ID = "williams.laser-cue.1984"
GAME = "lsrcu_l2"
TABLE = "geometry.laser-cue-3-0-2"
EMBEDDED = "script.laser-cue-3-0-2-embedded"
GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid"}
LIGHT_TOLERANCE = 0.5
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path) -> dict[str, Any]:
	for path, digest in [(SEED, SEED_SHA), (EXCERPT, EXCERPT_SHA)]:
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / SEED)


def normalized(seed: dict[str, Any], raw: tuple[float, float]) -> tuple[float, float]:
	b = seed["table"]["bounds"]
	point = ((raw[0] - b["left"]) / (b["right"] - b["left"]), (raw[1] - b["top"]) / (b["bottom"] - b["top"]))
	if not all(0 <= v <= 1 for v in point):
		raise ValueError(f"out-of-range source point: {raw}")
	return tuple(_round_point(v) for v in point)


def object_point(seed: dict[str, Any], name: str, method: str) -> tuple[float, float]:
	fields = seed["objects"][name]["fields"]
	if method not in {"center", "position"} or method not in fields:
		raise ValueError(f"object {name} has no {method}")
	return (fields[method]["x"], fields[method]["y"])


def spec_point(seed: dict[str, Any], spec: dict[str, Any]) -> tuple[float, float]:
	if spec["method"] == "object_centroid":
		points = [object_point(seed, name, "position") for name in spec["objects"]]
		if len(points) < 2:
			raise ValueError(f"several objects expected for {spec['group']} {spec['address']}")
		return tuple(sum(p[i] for p in points) / len(points) for i in (0, 1))
	if len(spec["objects"]) != 1:
		raise ValueError(f"one object expected for {spec['group']} {spec['address']}")
	point = object_point(seed, spec["objects"][0], spec["method"])
	if (spec["group"] == "lamp") != ("script_light" in spec):
		raise ValueError(f"script light expected on lamps only: {spec['group']} {spec['address']}")
	if "script_light" in spec:
		light = seed["objects"][spec["script_light"]]["fields"]
		if light["timer_interval"] != spec["address"]:
			raise ValueError(f"light {spec['script_light']} is bound to lamp {light['timer_interval']}, not {spec['address']}")
		if math.dist(point, object_point(seed, spec["script_light"], "center")) >= LIGHT_TOLERANCE:
			raise ValueError(f"light {spec['script_light']} is not on bulb {spec['objects'][0]}")
	return point


def rows(seed: dict[str, Any]) -> list[dict[str, Any]]:
	out = []
	for spec in seed["specs"]:
		point = spec_point(seed, spec)
		x, y = normalized(seed, point)
		out.append({**spec, "placement_id": f"placement.{spec['group']}-{spec['address']}", "x": x, "y": y, "raw_point": [round(v, 5) for v in point], "status": "observed"})
	keys = [(r["group"], r["address"]) for r in out]
	if len(keys) != len(set(keys)):
		raise RuntimeError("a device has two placement specs")
	return out


def devices_by_key(definition: dict[str, Any]) -> dict[str, dict[str, Any]]:
	inverse = {v: k for k, v in GROUPS.items()}
	return {f"{inverse[d['binding']['group']]}-{d['binding']['device']}": d
			for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in inverse}


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	devices = devices_by_key(definition)
	for row in rows(seed):
		d = devices[f"{row['group']}-{row['address']}"]
		if "spatial" in d:
			raise RuntimeError(f"{d['id']} already carries a spatial disposition")
		d["spatial"] = {"status": "observed", "placements": [
			{"id": row["placement_id"], "role": ROLES[row["group"]], "space": "playfield", "x": row["x"], "y": row["y"],
				"provenance": {"status": "observed", "source_refs": [TABLE, EMBEDDED]}}]}
		objects = ", ".join(row["objects"])
		d.setdefault("physical", {})
		d["physical"]["notes"] = (d["physical"].get("notes", "") + f" Spatial: {row['classification'].replace('_', ' ')} from retained-table object{'s' if len(row['objects']) > 1 else ''} {objects} "
			f"({row['method'].replace('_', ' ')}); observed only, no drawing check.").strip()
	for key, reason in seed["unplaced"].items():
		d = devices[key]
		if "spatial" in d:
			raise RuntimeError(f"unplaced device {d['id']} carries a spatial disposition")
		d.setdefault("physical", {})
		d["physical"]["notes"] = (d["physical"].get("notes", "") + " Spatial unresolved: " + reason).strip()
	b = seed["table"]["bounds"]
	definition["machine"]["playfield"] = {"width": b["right"] - b["left"], "height": b["bottom"] - b["top"], "units": "vpx",
		"provenance": {"status": "observed", "source_refs": [TABLE]}}
	return definition


def object_rows(seed: dict[str, Any], key: str, method: str) -> list[dict[str, Any]]:
	points = [(name, normalized(seed, object_point(seed, name, method))) for name in seed[key]]
	return [{"object": name, "x": x, "y": y} for name, (x, y) in points]


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	devices = devices_by_key(definition)
	placed = rows(seed)
	for row in placed:
		row["device_id"] = devices[f"{row['group']}-{row['address']}"]["id"]
	missing = sorted(d["id"] for kind in ("inputs", "outputs") for d in definition[kind] if "spatial" not in d)
	if missing != sorted(devices[k]["id"] for k in seed["unplaced"]):
		raise RuntimeError("spatial unresolved-device accounting differs from the definition")
	return {
		"format": "pinmame-spatial-blockers", "version": 2, "machine_id": MACHINE_ID, "decision": "partial",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; VPX normalized by the table's own bounds with the shared six-decimal rounding",
		"table_geometry": {**seed["table"], "retention_sha256": RETENTION_SHA},
		"extraction_manifest": {"algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"sha256": seed["table"]["manifest_sha256"], "file_count": seed["table"]["file_count"], "byte_count": seed["table"]["byte_count"]},
		"seed": {"path": SEED.as_posix(), "sha256": SEED_SHA}, "method_excerpt": {"path": EXCERPT.as_posix(), "sha256": EXCERPT_SHA},
		"supplementary_table_objects": {
			"note": "Read from the same table and bound to no public address. The G.I. bulbs all follow relay 11; the flipper pivots follow the cabinet buttons. Of the two kicker leaves, no source shows which feeds matrix switch 41 and which the direct circuit of solenoid 17.",
			"kicker_leaf_switches": object_rows(seed, "kicker_leaf_objects", "position"), "gi_bulbs": object_rows(seed, "gi_bulb_objects", "position"), "flipper_pivots": object_rows(seed, "flipper_objects", "center")},
		"counts": dict(sorted(Counter(r["group"] for r in placed).items())),
		"placements": placed,
		"unplaced_devices": missing,
		"unplaced_reasons": {devices[k]["id"]: v for k, v in sorted(seed["unplaced"].items(), key=lambda kv: devices[kv[0]]["id"])},
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind]
			if d.get("spatial", {}).get("status") == "not_applicable"},
		"blockers": [
			"Every placement is observed from one retained table (UnclePaulie 3.0.2). The manual has no switch, lamp or solenoid location drawing, so none has a measured factory-drawing check.",
			"Switch 32 (Playfield Tilt) has no object in the retained table and no location in the manual.",
			"Switch 41 (Left Kicker) is placed on the kicker arm between its two leaf switches, because no source shows which leaf feeds the matrix.",
			"Solenoid 14 (Bell) has no object in the retained table, which only plays a sound; the manual prints its wiring and part number but no location.",
		],
	}


def report_markdown(report: dict[str, Any]) -> str:
	counts = report["counts"]
	return ("# Laser Cue (1984) spatial blockers\n\nCoverage remains **partial**. "
		f"The retained UnclePaulie 3.0.2 table supplies positions for {counts['switch']} switches, {counts['solenoid']} coils and {counts['lamp']} lamps, all `observed`. "
		"The JSON report lists each object, method, raw and normalized point, every unplaced device with its reason, and the table's G.I. bulbs and flipper pivots.\n\n"
		+ "\n".join("- " + s for s in report["blockers"]) + "\n")


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	seed = read_seed(root)
	t = seed["table"]
	vpx = configured_root("PINMAME_VPX_SOURCES_ROOT")
	if vpx is None:
		return
	directory = vpx / t["path"]
	source = directory / t["filename"]
	if not source.is_file() or sha(source) != t["sha256"] or source.stat().st_size != t["size"]:
		raise RuntimeError("retained spatial VPX absent or changed")
	if not (directory / "retention.json").is_file() or sha(directory / "retention.json") != RETENTION_SHA:
		raise RuntimeError("spatial retention metadata absent or changed")
	extracted = directory / t["extraction"]
	if check_manifest(extracted, GAME) != t["manifest_sha256"]:
		raise RuntimeError("spatial extraction manifest changed")
	manifest = load_json(extracted / "manifest.json")
	if len(manifest["files"]) != t["file_count"] or sum(f["size"] for f in manifest["files"]) != t["byte_count"]:
		raise RuntimeError("spatial extraction totals changed")
	for rel, digest in t["inputs"].items():
		if sha(extracted / rel) != digest:
			raise RuntimeError(f"spatial source changed: {rel}")
	if sha(extracted / "script.vbs") != t["script_sha256"]:
		raise RuntimeError("embedded script changed")
	data = load_json(extracted / "gamedata.json")
	if {k: data[k] for k in t["bounds"]} != t["bounds"]:
		raise RuntimeError("spatial normalization bounds changed")
	for name, o in seed["objects"].items():
		if sha(extracted / o["path"]) != o["sha256"]:
			raise RuntimeError(f"spatial object changed: {name}")
		typ, value = next(iter(load_json(extracted / o["path"]).items()))
		fields = {k: value[k] for k in o["fields"]}
		for k in ("center", "position"):
			if k in fields:
				fields[k] = {"x": fields[k]["x"], "y": fields[k]["y"]}
		if typ != o["type"] or fields != o["fields"]:
			raise RuntimeError(f"spatial derived fields differ: {name}")

"""Pharaoh (1981) placements from the retained Uncle Paulie VR Room v2.0.3 table.

Every placement is an `observed` reading of one pinned table object (or the mean of a pinned 3-bank
of drop targets for a bank-reset coil). No drawing callout check backs any of them, and no lamp is
placed because no public lamp in the retained tables sits on a modelled bulb mesh.
"""
from __future__ import annotations

import hashlib
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _round_point

SEED = Path("tools/seeds/williams/pharaoh-1981-spatial.json")
SEED_SHA = "3e162df90f48366a0c26c14ceb94ee875104f8dd98d2a2d16c3c231e3df85972"
EXCERPT = Path("evidence/excerpts/williams.pharaoh.1981/spatial-method.md")
EXCERPT_SHA = "3178951b26354244b42d6baff3730e5f3c6e5b61d86291abfa74d964df21638b"
RETENTION_SHA = "185a2ff81178dcadabbc472f234ab964e80acb96102c792dc600512d14841c44"
MACHINE_ID = "williams.pharaoh.1981"
GAME = "pharo_l2"
TABLE = "geometry.pharaoh-vr-room-2-0-3"
EMBEDDED = "script.pharaoh-embedded"
GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid"}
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
	if method == "drag_point_centroid":
		pts = fields["drag_points"]
		return tuple(sum(p[a] for p in pts) / len(pts) for a in ("x", "y"))
	if method == "slingshot_edge_midpoint":
		pts = fields["drag_points"]
		edges = [(p, pts[(i + 1) % len(pts)]) for i, p in enumerate(pts) if p["is_slingshot"]]
		if len(edges) != 1:
			raise ValueError(f"expected one active sling edge: {name}")
		return tuple((edges[0][0][a] + edges[0][1][a]) / 2 for a in ("x", "y"))
	if method not in {"center", "position"} or method not in fields:
		raise ValueError(f"object {name} has no {method}")
	return (fields[method]["x"], fields[method]["y"])


def spec_point(seed: dict[str, Any], spec: dict[str, Any]) -> tuple[float, float]:
	if spec["method"] == "object_centroid":
		points = [object_point(seed, name, "position") for name in spec["objects"]]
		return tuple(sum(p[i] for p in points) / len(points) for i in (0, 1))
	if len(spec["objects"]) != 1:
		raise ValueError(f"one object expected for {spec['group']} {spec['address']}")
	return object_point(seed, spec["objects"][0], spec["method"])


def rows(seed: dict[str, Any]) -> list[dict[str, Any]]:
	out = []
	for spec in seed["specs"]:
		x, y = normalized(seed, spec_point(seed, spec))
		out.append({**spec, "placement_id": f"placement.{spec['group']}-{spec['address']}", "x": x, "y": y, "status": "observed"})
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
		placement = {"id": row["placement_id"], "role": ROLES[row["group"]], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": "observed", "source_refs": [TABLE, EMBEDDED]}}
		d["spatial"] = {"status": "observed", "placements": [placement]}
		objects = ", ".join(row["objects"])
		d.setdefault("physical", {})
		d["physical"]["notes"] = (d["physical"].get("notes", "") + f" Spatial: {row['classification'].replace('_', ' ')} from retained-table object {objects} "
			f"({row['method'].replace('_', ' ')}); observed only, no drawing check.").strip()
	for key, reason in seed["unplaced"].items():
		d = devices[key]
		if "spatial" in d:
			raise RuntimeError(f"unplaced device {d['id']} carries a spatial disposition")
		d.setdefault("physical", {})
		d["physical"]["notes"] = (d["physical"].get("notes", "") + " Spatial unresolved: " + reason).strip()
	b = seed["table"]["bounds"]
	definition["machine"]["playfield"] = {"width": int(b["right"] - b["left"]), "height": int(b["bottom"] - b["top"]), "units": "vpx",
		"provenance": {"status": "observed", "source_refs": [TABLE]}}
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	seed = read_seed(root)
	devices = devices_by_key(definition)
	placed = rows(seed)
	for row in placed:
		row["device_id"] = devices[f"{row['group']}-{row['address']}"]["id"]
		row["raw_point"] = [round(v, 5) for v in spec_point(seed, row)]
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
		"counts": dict(sorted(Counter(r["group"] for r in placed).items())),
		"placements": placed,
		"unplaced_devices": missing,
		"unplaced_reasons": {devices[k]["id"]: v for k, v in sorted(seed["unplaced"].items(), key=lambda kv: devices[kv[0]]["id"])},
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind]
			if d.get("spatial", {}).get("status") == "not_applicable"},
		"blockers": [
			"Playfield matrix lamps 8-35 and 43-64 have no placement: the retained VR Room v2.0.3 table models no bulb mesh for any matrix lamp (show_bulb_mesh is false), leaves lamps 44 and 45 unbound, and the retained manual/booklet has no lamp-location drawing.",
			"Switch 42 (Playfield Tilt) and solenoids 4 and 5 (Upper and Lower Playfield G.I. Relays, which switch distributed multi-bulb G.I. strings rather than a single localized actuator) have no object in the retained table; their Figure 2 / Figure 3 callouts were not measured. Relays 7, 21, and 22 are placed by projection onto the single localized actuator each switches (8L30 at Kicker43, 8L28 at MagnetL, 8L29 at MagnetR).",
			"Every placement is observed from one retained table (VR Room v2.0.3); none is yet checked against a measured factory drawing.",
		],
	}


def report_markdown(report: dict[str, Any]) -> str:
	counts = report["counts"]
	return ("# Pharaoh (1981) spatial blockers\n\nCoverage remains **partial**. "
		f"The retained VR Room v2.0.3 table supplies {counts.get('switch', 0)} switch placements and {counts.get('solenoid', 0)} coil placements, all `observed`; "
		"no playfield matrix lamp is placed. The JSON report lists each object, method, raw and normalized point, and every unplaced device with its reason.\n\n"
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
		fields = {k: value[k] for k in o["fields"] if k != "drag_points"}
		for k in ("center", "position"):
			if k in fields:
				fields[k] = {"x": fields[k]["x"], "y": fields[k]["y"]}
		if "drag_points" in o["fields"]:
			fields["drag_points"] = [{k: p[k] for k in ("x", "y", "is_slingshot")} for p in value["drag_points"]]
		if typ != o["type"] or fields != o["fields"]:
			raise RuntimeError(f"spatial derived fields differ: {name}")

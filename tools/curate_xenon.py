#!/usr/bin/env python3
"""Reproduce the Bally Xenon (1980) definition, its knowledge note and its spatial report.

The base seed holds the electrical facts and names, for every playfield placement, the table object,
the opening of the board or the raised part that gives its position. The positions themselves come
from the photo register, the photo cameras and the numbered factory drawing. --check never writes.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import os
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import drawing_callouts
import photo_cameras
import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.validation import validate_machine
from tools import build_external_evidence_manifest as manifest

MACHINE_ID = "bally.xenon.1980"
SEED_PATH = Path("tools/seeds/bally/xenon-1980.json")
KNOWLEDGE_SEED_PATH = Path("tools/seeds/bally/xenon-1980-knowledge.md")
REGISTER_PATH = Path("tools/seeds/bally/xenon-1980-photo-register.json")
CAMERAS_PATH = Path("tools/seeds/bally/xenon-1980-cameras.json")
CALLOUTS_PATH = Path("tools/seeds/bally/xenon-1980-callouts.json")
KNOWLEDGE_PATH = Path("knowledge/bally/xenon-1980.md")
REPORT_PATH = Path("reports/spatial/bally/xenon-1980.json")
MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
ROOT_ENV = {
	"manuals": "PINMAME_MANUALS_ROOT",
	"vpx-sources": "PINMAME_VPX_SOURCES_ROOT",
	"review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT",
}
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
SCAN = "playfield-picture"
TABLE, SCRIPT, CALLOUTS = "vpx-extraction.xenon-2-5-2", "vpx-script.xenon-2-5-2", "drawing-callouts.xenon-1980"
ILLUMINATION = "gi.general-illumination"
# Holes of the board halfway between which a raised part is fixed.
MIDDLES = {"middle:tube-switch-cover": ("screw-w03", "screw-w05"), "middle:trough-switch": ("screw-w29", "screw-w31")}
PINSIDE_PATH, PINSIDE_MANIFEST_HASH = "by-machine/bally.xenon.1980/pinside", "dc80b7e0738fc8facc8db288ccc46fbd697e21ebaf5643214432487223b3c69d"


def load_seed(root: Path | None = None) -> dict[str, Any]:
	base = root or ROOT
	path = base / SEED_PATH
	if not path.is_file():
		raise ValueError(f"missing seed: {path}")
	seed = load_json(path)
	if not isinstance(seed, dict):
		raise ValueError("seed must be an object")
	return assemble(seed, base)


def table_points(seed: dict[str, Any], bounds: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (round(item["raw_x"] / bounds["width"], 6), round(item["raw_y"] / bounds["height"], 6)) for name, item in seed["table_objects"].items()}


def camera_objects(register: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""The table objects, and the holes and prints read on the table's own playfield picture."""
	page = register["pages"][SCAN]
	width, height = page["image"]["width"], page["image"]["height"]
	points = {f"picture:{name}": (read["pixel"][0] / width, read["pixel"][1] / height) for name, read in page["reads"].items()}
	for name, (first, second) in MIDDLES.items():
		a, b = points[f"picture:{first}"], points[f"picture:{second}"]
		points[name] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
	return {**objects, **points}


def photo_source(page: str) -> str:
	return TABLE if page == SCAN else f"photo.xenon.{page}"


def _pages(register: dict[str, Any], opening: str) -> list[str]:
	position = register["positions"][opening]
	return [position["page"], *(check["page"] for check in position["checks"] if "page" in check)]


def openings_of_objects(register: dict[str, Any]) -> dict[str, str]:
	"""The opening that each table object was compared with."""
	return {check["object"]: name for name, position in register["positions"].items() for check in position["checks"] if "object" in check}


def locate_placements(seed: dict[str, Any], register: dict[str, Any], cameras: dict[str, Any], callouts: dict[str, Any], bounds: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, Any], dict[str, Any], dict[str, Any]]:
	"""Every playfield placement with its position, its source references and the checks it passed."""
	objects = table_points(seed, bounds)
	measured = playfield_register.evaluate(register, objects)
	for name, item in measured["positions"].items():
		if not item["enclosed"] and "extrapolation" not in item:
			raise ValueError(f"{name}: neither enclosed by controls nor a tested extrapolation")
	points = camera_objects(register, objects)
	raised = photo_cameras.evaluate(cameras, points)
	by_object = openings_of_objects(register)
	places: dict[str, dict[str, Any]] = {}
	for device, items in seed["placements"].items():
		for item in items:
			name, opening, camera = item.get("object"), item.get("opening"), item.get("camera")
			checks, refs = [], list(item.get("source_refs", []))
			if name:
				xy = objects[name]
				refs.append(TABLE)
				if opening not in (None, by_object.get(name)):
					raise ValueError(f"{item['id']}: {opening} is not compared with {name}")
				opening = by_object.get(name)
			if opening:
				if not name:
					xy = (measured["positions"][opening]["x"], measured["positions"][opening]["y"])
				checks.append(f"opening {opening}")
				refs += map(photo_source, _pages(register, opening))
			if camera:
				part = cameras["parts"][camera]
				if name and part.get("object") != name:
					raise ValueError(f"{item['id']}: {camera} is not compared with {name}")
				if not name:
					found = raised["parts"][camera]
					xy = points[part["object"]] if "object" in part else (found["x"], found["y"])
				checks.append(f"raised part {camera}")
				refs += [photo_source(page) for reads in photo_cameras._read_sets(part) for page in reads]
			if not name and not opening and not camera:
				raise ValueError(f"{item['id']}: no source for its position")
			if item["id"] in places:
				raise ValueError(f"duplicate placement: {item['id']}")
			places[item["id"]] = {"device": device, "role": item["role"], "point": (round(xy[0], 6), round(xy[1], 6)), "checks": checks, "refs": refs}
			if "projection" in item:
				places[item["id"]]["projection"] = item["projection"]
	decisions = drawing_callouts.evaluate(callouts, {name: place["point"] for name, place in places.items()})
	for name, decision in decisions["placements"].items():
		if decision["agrees"]:
			places[name]["checks"].append(f"factory drawing, label {decision['label']}")
			places[name]["refs"].append(CALLOUTS)
	for name, place in places.items():
		if not place["checks"]:
			shared = [other for other, item in places.items() if item["point"] == place["point"] and item["checks"]]
			if "projection" in place and shared:
				place["checks"].append(f"stands at {shared[0]}")
				place["refs"] += places[shared[0]]["refs"]
	for name, place in places.items():
		if not place["checks"]:
			raise ValueError(f"{name}: the position has no check")
	return places, measured, raised, decisions


def assemble(seed: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Give the devices of the base seed their positions, and write the report from the same figures."""
	seed = copy.deepcopy(seed)
	definition = seed["definition"]
	register, cameras, callouts = (load_json(root / path) for path in (REGISTER_PATH, CAMERAS_PATH, CALLOUTS_PATH))
	places, measured, raised, decisions = locate_placements(seed, register, cameras, callouts, definition["machine"]["playfield"])
	devices = {device["id"]: device for collection in ("inputs", "outputs") for device in definition[collection]}
	for identifier, place in places.items():
		device = devices[place["device"]]
		spatial = device.setdefault("spatial", {"status": "validated", "placements": []})
		if "placements" not in spatial:
			raise ValueError(f"{place['device']} is not on the playfield")
		x, y = place["point"]
		spatial["placements"].append({"id": identifier, "space": "playfield", "role": place["role"], "x": x, "y": y, "provenance": {"status": "validated", "source_refs": list(dict.fromkeys(place["refs"]))}})
	for source in definition["sources"]:
		uri = source["uri"]
		if uri == f"internal:{CALLOUTS_PATH.as_posix()}":
			source["sha256"] = file_sha256(root / CALLOUTS_PATH)
	seed["knowledge_note"] = (root / KNOWLEDGE_SEED_PATH).read_text(encoding="utf-8")
	seed["spatial_report"] = compose_report(seed, register, cameras, places, measured, raised, decisions)
	seed["spatial_markdown"] = compose_markdown(seed["spatial_report"])
	seed["photographs"] = [page["image"] for page in (*register["pages"].values(), *cameras["photos"].values())]
	return seed


def compose_report(seed: dict[str, Any], register: dict[str, Any], cameras: dict[str, Any], places: dict[str, Any], measured: dict[str, Any], raised: dict[str, Any], decisions: dict[str, Any]) -> dict[str, Any]:
	definition = seed["definition"]
	located = [device for collection in ("inputs", "outputs") for device in definition[collection] if "placements" in device.get("spatial", {})]
	absent = [device["id"] for collection in ("inputs", "outputs") for device in definition[collection] if device.get("spatial", {}).get("status") == "not_applicable"]
	extraction = seed["extraction"]
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
		"status": definition["coverage"]["status"], "coverage": definition["coverage"],
		"coordinate_convention": "x 0 left, 1 right; y 0 rear (back box), 1 front (apron)",
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"transformation": "A table object's position is its raw x / 952 and raw y / 1974, rounded to six decimals: the centre of a trigger, kicker, bumper, light or wall. A tube bulb is the centre of the world-space bounds of its glass body. A measured opening is its pixel on the table's playfield picture divided by the picture's size, 1975 by 4096 pixels.",
		"extraction": {"root": extraction["root"], "path": extraction["path"], "manifest_sha256": extraction["manifest_sha256"], "file_count": extraction["file_count"], "total_bytes": extraction["total_bytes"], "tool": "vpxtool git:v0.33.3", "source_refs": [TABLE, "vpx-table.xenon-2-5-2"]},
		"table_objects": seed["table_objects"],
		"counts": {"devices_on_the_playfield": len(located), "placements": len(places), "devices_elsewhere_or_unused": len(absent)},
		"placements": [
			{"placement_id": name, "device_id": place["device"], "x": place["point"][0], "y": place["point"][1], "checks": place["checks"], **({"projection": place["projection"]} if "projection" in place else {})}
			for name, place in places.items()
		],
		"not_applicable": absent,
		"photo_register": {"rule": "Every opening is read on the playfield picture of the table and again on photographs of bare or wired boards. A photograph is fitted to the picture over the holes and inserts seen on both. A position counts when each photograph and the table object, where there is one, agree within the limit, and when controls surround it on the picture and on at least one photograph.", "read_by": register["read_by"], **measured},
		"photo_cameras": {"rule": "A part above or below the board is located from the sight lines of two or more photographs, each solved from twelve or more holes of the board. Where the part stands over holes or a table object of its own, the point must agree with them within the limit.", "read_by": cameras["read_by"], **raised},
		"callout_decisions": decisions,
		**seed["report_notes"],
		"unresolved": [],
	}


def compose_markdown(report: dict[str, Any]) -> str:
	register, cameras, drawing = report["photo_register"], report["photo_cameras"], report["callout_decisions"]
	agrees = sum(item["agrees"] for item in drawing["placements"].values())
	lines = [
		"# Xenon spatial audit", "",
		f"Status: **{report['status']}**. {report['counts']['placements']} placements for {report['counts']['devices_on_the_playfield']} devices; {report['counts']['devices_elsewhere_or_unused']} devices are elsewhere in the machine, internal or unused.", "",
		report["transformation"], "",
		"## Openings of the board", "", register["rule"], "",
		"| Page | Controls | Largest offset | Largest offset when left out |", "| --- | ---: | ---: | ---: |",
		*(f"| {name} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for name, page in register["pages"].items() if page["controls"]), "",
		"| Opening | x | y | Checks |", "| --- | ---: | ---: | --- |",
		*(f"| {name} | {item['x']} | {item['y']} | {', '.join('%s %s' % (check.get('page', check.get('object')), check['offset']) for check in item['checks'])} |" for name, item in register["positions"].items()), "",
		"## Raised and hanging parts", "", cameras["rule"], "",
		"| Photograph | Controls | RMS (pixels) | Largest (pixels) |", "| --- | ---: | ---: | ---: |",
		*(f"| {name} | {photo['controls']} | {photo['rms_pixels']} | {photo['largest_pixels']} |" for name, photo in cameras["photos"].items()), "",
		"| Part | x | y | Height | Photographs | Largest miss (pixels) | Compared with | Offset |", "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |",
		*(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} | {part.get('object', '')} | {part.get('offset', '')} |" for name, part in cameras["parts"].items()), "",
		"## Factory drawing", "", f"The numbered playfield drawing of the manual agrees with {agrees} of the {len(drawing['placements'])} placements it numbers, within {drawing['limit']}.", "",
	]
	for title, key in (("Projections", "projections"), ("Table objects that are not used", "excluded_objects"), ("Reads left out", "rejected_measurements"), ("What the evidence cannot show", "limits")):
		lines += [f"## {title}", "", *(f"- {item}" for item in report[key]), ""]
	lines += ["## Decision", "", report["promotion_decision"], ""]
	return "\n".join(lines)


def build_definition(seed: dict[str, Any] | None = None) -> dict[str, Any]:
	return copy.deepcopy((load_seed() if seed is None else seed)["definition"])


def build_knowledge(seed: dict[str, Any] | None = None) -> str:
	return (load_seed() if seed is None else seed)["knowledge_note"]


def build_spatial_report(seed: dict[str, Any] | None = None) -> dict[str, Any]:
	return copy.deepcopy((load_seed() if seed is None else seed)["spatial_report"])


def _safe_path(root: Path, relative: Any) -> Path:
	if not isinstance(relative, str) or not relative or "\\" in relative:
		raise ValueError(f"invalid relative POSIX path: {relative!r}")
	p = PurePosixPath(relative)
	if p.is_absolute() or p.as_posix() != relative or any(part in {".", ".."} or ":" in part for part in p.parts):
		raise ValueError(f"invalid relative POSIX path: {relative!r}")
	base = root.resolve()
	path = (base / relative).resolve()
	if not path.is_relative_to(base):
		raise ValueError(f"path escapes root: {relative}")
	return path


def _source_refs(value: Any, source_ids: set[str]) -> None:
	if isinstance(value, dict):
		for key, item in value.items():
			if key == "source_ref" and (not isinstance(item, str) or item not in source_ids):
				raise ValueError(f"unknown source reference: {item!r}")
			if key == "source_refs" and (not isinstance(item, list) or any(not isinstance(ref, str) or ref not in source_ids for ref in item)):
				raise ValueError(f"unknown source references: {item!r}")
			_source_refs(item, source_ids)
	elif isinstance(value, list):
		for item in value:
			_source_refs(item, source_ids)


def validate_seed(seed: dict[str, Any], root: Path) -> None:
	required = {"definition", "knowledge_note", "spatial_report", "spatial_markdown", "external_files", "extraction"}
	if not isinstance(seed, dict) or not required <= seed.keys():
		raise ValueError(f"missing seed keys: {sorted(required - seed.keys()) if isinstance(seed, dict) else sorted(required)}")
	definition, report = seed["definition"], seed["spatial_report"]
	for name in ("knowledge_note", "spatial_markdown"):
		if not isinstance(seed[name], str) or not seed[name].strip():
			raise ValueError(f"{name} must be a nonempty string")
	for label, value, schema in (("definition", definition, "machine.schema.json"), ("report", report, "spatial-report.schema.json")):
		errors = validate_against_schema(value, ROOT / "schemas" / schema, label)
		if errors:
			raise ValueError("\n".join(errors))
	machine = definition["machine"]
	if (machine.get("id"), machine.get("name"), machine.get("manufacturer"), machine.get("year")) != (MACHINE_ID, "Xenon", "Bally", 1980) or report["machine_id"] != MACHINE_ID:
		raise ValueError("wrong machine identity")
	if definition.get("knowledge", {}).get("path") != KNOWLEDGE_PATH.as_posix():
		raise ValueError("wrong knowledge path")
	# The note is itself an output and may not exist before regeneration.
	errors = validate_machine(definition)
	if errors:
		raise ValueError("\n".join(errors))
	for source in definition["sources"]:
		uri = source["uri"]
		local = uri.removeprefix("internal:") if uri.startswith("internal:") else uri if uri.startswith("evidence/") else None
		if local is not None and local.startswith("controllers/") and source.get("revision") and "sha256" not in source:
			# The shared controller profile is cited at a Git revision; it changes for other machines.
			if not _safe_path(root, local).is_file() or not re.fullmatch("[0-9a-f]{40}", source["revision"]):
				raise ValueError(f"missing or unpinned controller profile: {local}")
		elif local is not None:
			path = _safe_path(root, local)
			if not path.is_file() or file_sha256(path) != source.get("sha256"):
				raise ValueError(f"missing or drifted repository source: {path}")
		for excerpt in source.get("excerpts", []):
			for field, digest_field in (("path", "sha256"), ("image", "image_sha256")):
				if field in excerpt:
					path = _safe_path(root, excerpt[field])
					if not path.is_file() or file_sha256(path) != excerpt.get(digest_field):
						raise ValueError(f"missing or drifted excerpt: {path}")
	status = definition["coverage"]["status"]
	if (report["format"] == "pinmame-spatial-audit") != (status == "author_ready"):
		raise ValueError("spatial report format contradicts coverage status")
	ids = {source["id"] for source in definition["sources"]}
	_source_refs(definition, ids)
	_source_refs(report, ids)
	files = seed["external_files"]
	if not isinstance(files, list) or not files:
		raise ValueError("external_files must contain pinned assertions")
	assertions = {}
	for item in files:
		if not isinstance(item, dict) or set(item) != {"root", "path", "sha256"} or not isinstance(item["root"], str) or item["root"] not in ROOT_ENV or not isinstance(item["sha256"], str) or not SHA256.fullmatch(item["sha256"]):
			raise ValueError(f"invalid external file assertion: {item!r}")
		_safe_path(root, item["path"])
		key = (item["root"], item["path"])
		if key in assertions:
			raise ValueError(f"duplicate external file assertion: {key}")
		assertions[key] = item["sha256"]
	for image in seed.get("photographs", []):
		inside = image["root"] == "vpx-sources" and image["path"].startswith(seed["extraction"]["path"] + "/") or image["root"] == "manuals" and image["path"].startswith(PINSIDE_PATH + "/")
		if not inside and assertions.get((image["root"], image["path"])) != image["sha256"]:
			raise ValueError(f"a measured photograph is not pinned: {image['path']}")
	ext = seed["extraction"]
	if not isinstance(ext, dict) or set(ext) != {"root", "path", "game", "manifest_sha256", "file_count", "total_bytes"}:
		raise ValueError("invalid extraction assertion")
	if ext["root"] != "vpx-sources" or ext["path"] != "bally/xenon-1980/extracted-v2.5.2" or ext["game"] != "xenon" or not isinstance(ext["manifest_sha256"], str) or not SHA256.fullmatch(ext["manifest_sha256"]) or any(type(ext[k]) is not int or ext[k] < 0 for k in ("file_count", "total_bytes")):
		raise ValueError("invalid extraction identity or digest")
	if (ext["root"], ext["path"]) in assertions:
		raise ValueError("extraction directory cannot also be an external file")
	assertions[(ext["root"], ext["path"])] = ext["manifest_sha256"]
	for secondary in seed.get("secondary_extractions", []):
		if not isinstance(secondary, dict) or set(secondary) != set(ext):
			raise ValueError("invalid secondary extraction assertion")
		if secondary["root"] != "vpx-sources" or secondary["path"] != "bally/xenon-1980/extracted-v600" or secondary["game"] != "xenon" or not SHA256.fullmatch(str(secondary["manifest_sha256"])) or any(type(secondary[k]) is not int or secondary[k] < 0 for k in ("file_count", "total_bytes")):
			raise ValueError("invalid secondary extraction identity")
		_safe_path(root, secondary["path"])
	for source in definition["sources"]:
		uri = source["uri"]
		if uri.startswith("external:"):
			prefix, sep, path = uri.removeprefix("external:").partition("/")
			label = prefix.removeprefix("pinmame-") if prefix.startswith("pinmame-") else ""
			if not sep or label not in ROOT_ENV or (label, path) not in assertions or assertions[(label, path)] != source.get("sha256"):
				raise ValueError(f"missing or inconsistent external source assertion: {uri}")


def verify_bally_excerpt(source: Path, excerpt: Path) -> None:
	"""Check literal code against the retained library, not only its excerpt digest."""
	lines = source.read_text(encoding="utf-8").splitlines()
	blocks = re.findall(r"Lines (\d+)-(\d+):[^\n]*\n\n```vb\n(.*?)\n```", excerpt.read_text(encoding="utf-8"), re.S)
	if [(int(start), int(end)) for start, end, _ in blocks] != [(20, 47), (72, 139)]:
		raise ValueError("Bally excerpt must declare the constants and both complete keyboard-handler ranges")
	for start, end, code in blocks:
		if code != "\n".join(lines[int(start) - 1:int(end)]):
			raise ValueError(f"Bally excerpt is not source-literal at lines {start}-{end}")


def verify_evidence(seed: dict[str, Any], *, required: bool = False, root: Path | None = None) -> None:
	items = seed["external_files"]
	needed = {item["root"] for item in items} | {seed["extraction"]["root"]}
	roots = {}
	for label in needed:
		value = os.environ.get(ROOT_ENV[label])
		if not value:
			if required:
				raise ValueError(f"{ROOT_ENV[label]} is required")
			continue
		evidence_root = Path(value).expanduser().resolve()
		if not evidence_root.is_dir():
			raise ValueError(f"configured evidence root is missing: {evidence_root}")
		roots[label] = evidence_root
	for item in items:
		if item["root"] in roots:
			path = _safe_path(roots[item["root"]], item["path"])
			if not path.is_file() or file_sha256(path) != item["sha256"]:
				raise ValueError(f"missing or drifted external file: {path}")
	for image in seed.get("photographs", []):
		if image["root"] in roots:
			path = _safe_path(roots[image["root"]], image["path"])
			if not path.is_file() or file_sha256(path) != image["sha256"]:
				raise ValueError(f"missing or drifted photograph: {path}")
	if seed.get("photographs") and "manuals" in roots:
		if manifest.check_manifest(_safe_path(roots["manuals"], PINSIDE_PATH), MACHINE_ID) != PINSIDE_MANIFEST_HASH:
			raise ValueError("missing or changed retained Pinside photographs")
	bally_hashes = {item["sha256"] for item in items if item["root"] == "vpx-sources" and PurePosixPath(item["path"]).name.casefold() == "bally.vbs"}
	bally_claims = []
	for source in seed["definition"]["sources"]:
		claims = [e for e in source.get("excerpts", []) if e["id"] == "bally-library" or e["path"] == "evidence/excerpts/bally.xenon.1980/bally-library.md"]
		retained_bally = source.get("sha256") in bally_hashes or PurePosixPath(source["uri"]).name.casefold() == "bally.vbs"
		if retained_bally or claims:
			bally_claims.append((source, claims))
	if bally_claims:
		if len(bally_claims) != 1 or len(bally_claims[0][1]) != 1:
			raise ValueError("Bally literal claim must identify one retained source and one excerpt")
		source, (excerpt,) = bally_claims[0]
		prefix = "external:pinmame-vpx-sources/"
		if not source["uri"].startswith(prefix):
			raise ValueError("Bally literal claim requires a supported external source URI")
		if "vpx-sources" in roots:
			verify_bally_excerpt(_safe_path(roots["vpx-sources"], source["uri"].removeprefix(prefix)), _safe_path(root or ROOT, excerpt["path"]))
	for ext in [seed["extraction"], *seed.get("secondary_extractions", [])]:
		if ext["root"] in roots:
			path = _safe_path(roots[ext["root"]], ext["path"])
			actual = manifest.build_manifest(path, ext["game"])
			digest = hashlib.sha256(manifest.canonical_bytes(actual) + b"\n").hexdigest()
			if (digest, len(actual["files"]), sum(f["size"] for f in actual["files"])) != (ext["manifest_sha256"], ext["file_count"], ext["total_bytes"]):
				raise ValueError(f"extraction identity mismatch: {path}")
			if manifest.check_manifest(path, ext["game"]) != digest:
				raise ValueError(f"extraction manifest mismatch: {path}")


def artifacts(seed: dict[str, Any], root: Path) -> dict[Path, bytes]:
	status = seed["definition"]["coverage"]["status"]
	directory = {"author_ready": "author-ready", "partial": "partial", "stub": "stubs"}[status]
	return {
		root / "machines" / directory / "bally/xenon-1980.json": canonical_bytes(build_definition(seed)),
		root / KNOWLEDGE_PATH: build_knowledge(seed).encode("utf-8"),
		root / REPORT_PATH: canonical_bytes(build_spatial_report(seed)),
		root / MARKDOWN_PATH: seed["spatial_markdown"].encode("utf-8"),
	}


def run(root: Path, mode: str, seed: dict[str, Any] | None = None) -> None:
	seed = load_seed(root) if seed is None else seed
	validate_seed(seed, root)
	verify_evidence(seed, required=mode == "verify-evidence", root=root)
	if mode == "verify-evidence":
		return
	expected = artifacts(seed, root)
	author_ready = root / "machines/author-ready/bally/xenon-1980.json"
	if author_ready.exists() and (author_ready not in expected or author_ready.read_bytes() != expected[author_ready]):
		raise ValueError(f"refusing to overwrite or demote author-ready artifact: {author_ready}")
	other_paths = [root / "machines" / folder / "bally/xenon-1980.json" for folder in ("author-ready", "partial", "stubs")]
	stale = [path for path in other_paths if path not in expected and path.exists()]
	if mode == "check":
		if stale:
			raise ValueError(f"stale machine artifact: {stale[0]}")
		for path, contents in expected.items():
			if not path.is_file() or path.read_bytes() != contents:
				raise ValueError(f"missing or drifted artifact: {path}")
	elif mode == "regenerate":
		for path, contents in expected.items():
			write_bytes(path, contents)
		for path in stale:
			path.unlink()
	else:
		raise ValueError(f"unknown mode: {mode}")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	modes = parser.add_mutually_exclusive_group(required=True)
	modes.add_argument("--check", action="store_true")
	modes.add_argument("--regenerate", action="store_true")
	modes.add_argument("--verify-evidence", action="store_true")
	args = parser.parse_args()
	mode = "check" if args.check else "regenerate" if args.regenerate else "verify-evidence"
	try:
		run(ROOT, mode)
	except (ValueError, OSError) as exc:
		print(f"Xenon curator: {exc}", file=sys.stderr)
		return 1
	print(f"Xenon curator {mode} succeeded")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Materialize the reviewed F-14 Tomcat seed and its spatial report.

The seed owns source-authority decisions and carries the table's own anchors.
``f14_spatial`` replaces them with the measured and checked placements. The
record stays partial while the part in ``OPEN_PLACES`` is not settled.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any

import f14_spatial as spatial
import photo_camera_stability
from build_external_evidence_manifest import check_manifest
from pinmame_flipper_column import FLIPPER_COLUMN_ADDRESSES
from pinmame_game_defs.jsonio import canonical_bytes
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.f-14-tomcat.1987"
SLUG = "f-14-tomcat-1987"
SEED = Path(f"tools/seeds/williams/{SLUG}.json")
KNOWLEDGE_SEED = Path(f"tools/seeds/williams/{SLUG}.md")
EVIDENCE = Path(f"tools/seeds/williams/{SLUG}-evidence.json")
DEFINITION = Path(f"machines/partial/williams/{SLUG}.json")
AUTHOR_READY = Path(f"machines/author-ready/williams/{SLUG}.json")
KNOWLEDGE = Path(f"knowledge/williams/{SLUG}.md")
REPORT = Path(f"reports/spatial/williams/{SLUG}.json")
REPORT_MD = Path(f"reports/spatial/williams/{SLUG}.md")
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DRIVERS = {"f14_l1", "f14_p3", "f14_p4", "f14_p5"}
# The dome on the rear panel that a second reader could not make out on one of the two machines.
OPEN_PLACES = ["device.flasher-6c-bottom-blue.flasherbase11"]
BLOCKERS = [
	"The dome of circuit 06C on the rear panel is observed only. Two machines put it 0.001 apart along the panel, but a second reader could not make it out on the "
	"photographs of the second machine, so nothing says how far its reads there can be off. The manual prints only the order of the six domes. Resolution path: a sharp "
	"photograph of the left end of the rear panel of a machine from nearly straight in front, or a factory drawing of the panel.",
]
SWITCHES = set(range(-7, -3)) | set(range(1, 65)) | set(FLIPPER_COLUMN_ADDRESSES)


def _json(path: Path) -> dict[str, Any]:
	try:
		raw = path.read_bytes()
		value = json.loads(raw)
	except (OSError, ValueError) as error:
		raise RuntimeError(f"Missing or malformed F-14 input: {path}") from error
	if not isinstance(value, dict) or raw != canonical_bytes(value):
		raise RuntimeError(f"F-14 input must be canonical JSON: {path}")
	return value


def _safe(root: Path, relative: str) -> Path:
	path = PurePosixPath(relative)
	if (not relative or "\\" in relative or path.is_absolute() or PureWindowsPath(relative).drive
		or any(part in {"", ".", ".."} or ":" in part for part in relative.split("/"))):
		raise RuntimeError(f"Unsafe F-14 evidence path: {relative!r}")
	result = root.joinpath(*path.parts)
	if not result.resolve().is_relative_to(root.resolve()):
		raise RuntimeError(f"F-14 evidence path escapes root: {relative}")
	return result


def _digest(path: Path, sha256: str, size: int | None = None) -> None:
	try:
		data = path.read_bytes()
	except OSError as error:
		raise RuntimeError(f"Missing F-14 evidence: {path}") from error
	if (size is not None and len(data) != size) or hashlib.sha256(data).hexdigest() != sha256:
		raise RuntimeError(f"F-14 evidence hash or size drift: {path}")


def authored(root: Path = ROOT) -> dict[str, Any]:
	"""The reviewed seed with the table's placements, before the measurements are applied."""
	definition = _json(root / SEED)
	errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", "F-14 seed")
	errors.extend(validate_machine(definition))
	if errors:
		raise RuntimeError("Invalid F-14 seed:\n" + "\n".join(errors))
	if definition["machine"]["id"] != MACHINE_ID or definition["coverage"]["status"] != "partial" or definition["coverage"]["missing"] != ["spatial_placement"]:
		raise RuntimeError("F-14 materializer requires this game's reviewed seed, which lacks only the measured placements")
	if {d["id"] for d in definition["drivers"]} != DRIVERS:
		raise RuntimeError("F-14 driver set drift")
	if definition["controller"]["platform"] != "pinmame.system-11":
		raise RuntimeError("F-14 controller platform drift")
	bindings = lambda collection, group: [d["binding"]["device"] for d in definition[collection] if d["binding"]["group"] == group]
	for collection, group, expected in (
		("inputs", "pinmame.input.switch", SWITCHES),
		("inputs", "pinmame.input.dip", {0}),
		("outputs", "pinmame.output.solenoid", set(range(1, 65))),
		("outputs", "pinmame.output.lamp", set(range(1, 65))),
	):
		actual = bindings(collection, group)
		if len(actual) != len(expected) or set(actual) != expected:
			raise RuntimeError(f"F-14 incomplete/duplicate {group} enumeration")
	if any(d["binding"]["group"] == "pinmame.output.gi" for d in definition["outputs"]):
		raise RuntimeError("F-14 has no independent GI callback group")
	for source in definition["sources"]:
		uri = source["uri"].removeprefix("internal:")
		if uri.startswith("evidence/"):
			_digest(_safe(root, uri), source["sha256"])
		for excerpt in source.get("excerpts", []):
			if not excerpt["path"].startswith(f"evidence/excerpts/{MACHINE_ID}/"):
				raise RuntimeError("F-14 excerpt belongs to another machine")
			_digest(_safe(root, excerpt["path"]), excerpt["sha256"])
			if "image" in excerpt:
				_digest(_safe(root, excerpt["image"]), excerpt["image_sha256"])
	_json(root / EVIDENCE)
	if not (root / KNOWLEDGE_SEED).is_file():
		raise RuntimeError("Missing F-14 knowledge seed")
	return definition


def build(root: Path = ROOT) -> dict[str, Any]:
	definition = authored(root)
	rows = spatial.apply(definition, root)
	open_places = sorted(name for name, row in rows.items() if row["status"] != "validated")
	if open_places != OPEN_PLACES:
		raise RuntimeError(f"F-14 placements not settled: {open_places}")
	errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", "F-14 definition")
	errors.extend(validate_machine(definition))
	if errors:
		raise RuntimeError("Invalid F-14 definition:\n" + "\n".join(errors))
	return definition


def verify_retained(vpx_root: Path, manuals_root: Path, review_root: Path, *, root: Path = ROOT) -> None:
	register = _json(root / EVIDENCE)
	roots = {"vpx": Path(vpx_root), "manuals": Path(manuals_root), "review": Path(review_root)}
	for entry in register["files"]:
		_digest(_safe(roots[entry["root"]], entry["path"]), entry["sha256"], entry["size"])
	# All retained bundles use the production-ROM label f14_l1, including the harness.
	# This manifest grouping label does not assert prototype hardware compatibility.
	for extraction in register["extractions"]:
		manifest = _safe(roots[extraction.get("root", "vpx")], extraction["path"])
		_digest(manifest, extraction["sha256"])
		if check_manifest(manifest.parent, "f14_l1") != extraction["sha256"]:
			raise RuntimeError("F-14 extraction manifest drift")
		files = json.loads(manifest.read_bytes())["files"]
		if len(files) != extraction["file_count"] or sum(f["size"] for f in files) != extraction["total_bytes"]:
			raise RuntimeError("F-14 extraction count/byte drift")
	if (root / spatial.SEEDS["register"][0]).is_file():
		spatial.verify_external(root, roots["vpx"], roots["review"])


def spatial_report(definition: dict[str, Any], root: Path = ROOT, measurements: dict[str, Any] | None = None) -> dict[str, Any]:
	devices = []
	for collection in ("inputs", "outputs", "displays"):
		for device in definition[collection]:
			devices.append({"collection": collection, **device})
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"coordinate_convention": "playfield: x0 left, x1 right, y0 rear, y1 front; at most six decimals",
		"transformation": "x = (VPW 2025 x - 0) / 952; y = (VPW 2025 y - 0) / 1974; round once to six decimals. Earlier 964x2162 extractions are not coordinate sources.",
		"evidence": _json(root / EVIDENCE), "sources": definition["sources"],
		"located": [d for d in devices if d.get("spatial", {}).get("placements")],
		"not_applicable": [d for d in devices if d.get("spatial", {}).get("status") == "not_applicable"],
		"missing_spatial": [d for d in devices if "spatial" not in d],
		"measurements": measurements or {},
		"coverage": definition["coverage"],
		"promotion_decision": "Partial. Every placement is confirmed by photographs of real boards or by the manual's location drawings, not by the table alone, except the one part listed as a blocker.",
		"blockers": BLOCKERS,
		"projection_policy": "Coils below the playfield are placed where they act and switches where the ball works them. The domes on the rear panel are recorded at the rear edge, y = 0. No render helper, lightmap or primitive origin gives a position.",
	}


def report_markdown(report: dict[str, Any]) -> str:
	lines = ["# F-14 Tomcat spatial blockers", "", report["promotion_decision"], "", *(f"- {item}" for item in report["blockers"]), "",
		f"Definition SHA-256: `{report['definition_sha256']}`", "", report["coordinate_convention"], "",
		report["transformation"], "", report["projection_policy"], "", "## Exact retained artifacts", ""]
	for entry in report["evidence"]["files"]:
		lines.append(f"- `{entry['root']}:{entry['path']}`: {entry['size']} bytes, SHA-256 `{entry['sha256']}`.")
	for entry in report["evidence"]["extractions"]:
		lines.append(f"- `{entry['path']}`: {entry['file_count']} files, {entry['total_bytes']} bytes; manifest SHA-256 `{entry['sha256']}`.")
	lines += ["", "## Located devices", ""]
	for device in report["located"]:
		places, notes = device["spatial"]["placements"], device.get("physical", {}).get("notes", "")
		if len(places) > 1:
			lines.append(f"- `{device['id']}`, {len(places)} placements; {notes}")
		for place in places:
			where = f"({place['x']}, {place['y']}), {place['role']}"
			lines.append(f"  - `{place['id']}`: {where}" if len(places) > 1 else f"- `{device['id']}` / `{place['id']}`: {where}; {notes}")
	lines += ["", "## Parts located on two machines", "", "| Placement | First machine | Second machine | Difference | Recorded | Picture: outside its controls / held out / worst error |", "| --- | --- | --- | ---: | --- | --- |"]
	for name, item in report["measurements"].get("two_machines", {}).get("parts", {}).items():
		first, second = item["machines"]["first machine"], item["machines"]["second machine"]
		pages = "; ".join(f"{key}: {page['beyond_hull']} / {page['hold_out_distance']} / {page['worst_held_out_error']}" for key, page in item["pages"].items())
		lines.append(f"| `{name}` | ({first['x']}, {first['y']}) | ({second['x']}, {second['y']}) | {item['disagreement']} | ({item['x']}, {item['y']}) | {pages} |")
	machines = report["measurements"].get("two_machines", {})
	lines += ["", "### How stable these places are", "",
		"A second reader read the same photographs on new crops, without the first reads. The read error is the largest distance between the two readers, but at least one pixel. "
		"Every place was located again with every lens that the controls of each photograph allow, on the photographs that both readers read. \"Mixed\" is the largest distance between the two machines with every mixture of the "
		"two readers' own reads, and \"Worst\" the same with every read moved by the read error at once in the worst directions. A dome is compared along the panel only. "
		f"\"Mixed\" decides: beyond {machines.get('limit')} the part stays observed. " + photo_camera_stability.describe_ranges(machines.get("lenses", {})), "",
		"| Placement | Distance between the readers, in pixels | Read error | Mixed | Worst | Status |", "| --- | --- | ---: | ---: | ---: | --- |"]
	for name, item in machines.get("parts", {}).items():
		seen = item["stability"]
		readers = ", ".join(f"{key} {'not made out' if error is None else error}" for key, error in seen["reader_distances"].items())
		read_error, mixed, worst = ("not known" if seen[key] is None else seen[key] for key in ("read_error", "mixed", "worst"))
		lines.append(f"| `{name}` | {readers} | {read_error} | {mixed} | {worst} | {'validated' if seen['stable'] else 'observed'} |")
	if report["missing_spatial"]:
		lines += ["", "## Unplaced records", ""]
	for device in report["missing_spatial"]:
		lines.append(f"- `{device['id']}`: {device['label']}; {device.get('physical', {}).get('notes', '')}")
	lines += ["", "## Controlled not-applicable records", ""]
	for device in report["not_applicable"]:
		lines.append(f"- `{device['id']}`: `{device['spatial']['reason']}`.")
	return "\n".join(lines) + "\n"


def run(*, check: bool = False, root: Path = ROOT) -> dict[str, Any]:
	definition = build(root)
	if (root / AUTHOR_READY).exists():
		raise RuntimeError("Refusing to coexist with an author-ready F-14 artifact")
	report = spatial_report(definition, root, spatial.summary(authored(root), root))
	artifacts = {DEFINITION: canonical_bytes(definition), KNOWLEDGE: (root / KNOWLEDGE_SEED).read_bytes(),
		REPORT: canonical_bytes(report), REPORT_MD: report_markdown(report).encode("utf-8")}
	for path, data in artifacts.items():
		if check:
			if not (root / path).is_file() or (root / path).read_bytes() != data:
				raise RuntimeError(f"F-14 generated artifact drift: {path}")
		else:
			(root / path).parent.mkdir(parents=True, exist_ok=True)
			(root / path).write_bytes(data)
	return definition


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	parser.add_argument("--verify-retained", action="store_true")
	args = parser.parse_args()
	if args.verify_retained:
		variables = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
		if any(not os.environ.get(key) for key in variables):
			raise RuntimeError("--verify-retained requires all three evidence roots")
		verify_retained(*(Path(os.environ[key]) for key in variables))
	run(check=args.check)
	print(f"{MACHINE_ID}: {'checked' if args.check else 'regenerated'} (partial)")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

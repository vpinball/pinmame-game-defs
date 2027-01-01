"""Reproduce the reviewed Bone Busters Inc. definition, its knowledge note, and its spatial audit.

External sources are optional for ordinary regeneration; when configured, they must match their
pinned hashes and complete extraction manifest before any write.

Usage::

	python tools/curate_bone_busters_inc.py --check        # fail if the committed artifacts drift
	python tools/curate_bone_busters_inc.py --regenerate   # rewrite them from the seeds
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_against_schema, validate_machine

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

from build_external_evidence_manifest import check_manifest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.bone-busters-inc.1989"
GAME = "bonebstr"
SEED = ROOT / "tools/seeds/gottlieb/bone-busters-inc-1989.json"
NOTE_SEED = ROOT / "tools/seeds/gottlieb/bone-busters-inc-1989.md"
AUDIT_SEED = ROOT / "tools/seeds/gottlieb/bone-busters-inc-1989-spatial.json"
PARTIAL = ROOT / "machines/partial/gottlieb/bone-busters-inc-1989.json"
READY = ROOT / "machines/author-ready/gottlieb/bone-busters-inc-1989.json"
NOTE = ROOT / "knowledge/gottlieb/bone-busters-inc-1989.md"
AUDIT = ROOT / "reports/spatial/gottlieb/bone-busters-inc-1989.json"
AUDIT_MD = ROOT / "reports/spatial/gottlieb/bone-busters-inc-1989.md"
EXPECTED = {
	"pinmame.input.switch": set(range(-8, 0)) | {10 * s + r for s in range(8) for r in range(8)} | set(range(111, 119)),
	"pinmame.input.dip": set(range(1, 43)),
	"pinmame.output.solenoid": set(range(1, 12)) | set(range(45, 49)),
	"pinmame.output.lamp": set(range(64)),
	"pinmame.output.gi": {0},
	"physical.output.direct": set(range(1, 8)),
	"physical.output.direct-lamp": set(range(1, 12)),
}


def digest(path: Path) -> str:
	with path.open("rb") as stream:
		return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_excerpts(definition: dict) -> None:
	for source in definition["sources"]:
		for excerpt in source.get("excerpts", []):
			for key, hash_key in (("path", "sha256"), ("image", "image_sha256")):
				if key not in excerpt:
					continue
				path = ROOT / excerpt[key]
				if not path.is_file() or digest(path) != excerpt[hash_key]:
					raise ValueError(f"Missing or changed excerpt: {path}")
				if key == "path" and b"tokens truncated" in path.read_bytes():
					raise ValueError(f"Truncated source excerpt: {path}")


def verify_external(audit_doc: dict) -> None:
	for artifact in audit_doc["retained_artifacts"]:
		root = os.environ.get(artifact["environment"])
		if not root:
			continue
		path = Path(root) / artifact["relative_path"]
		if artifact.get("directory_manifest"):
			actual = check_manifest(path, GAME)
		else:
			if not path.is_file():
				raise ValueError(f"Missing retained artifact: {path}")
			actual = digest(path)
		if actual != artifact["sha256"]:
			raise ValueError(f"Changed retained artifact: {path}")


def build() -> dict:
	definition = load_json(SEED)
	if definition["machine"]["id"] != MACHINE_ID:
		raise ValueError("Wrong machine seed")
	if definition["coverage"]["status"] != "partial" or not definition["coverage"]["missing"]:
		raise ValueError("This partial curator cannot authorize promotion")
	verify_excerpts(definition)
	for group, addresses in EXPECTED.items():
		actual = {d["binding"]["device"] for d in definition["inputs"] + definition["outputs"] if d["binding"]["group"] == group}
		if actual != addresses:
			raise ValueError(f"Incomplete controller address inventory: {group}")
	errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", str(SEED)) + validate_machine(definition, ROOT)
	if errors:
		raise ValueError("Invalid reviewed seed: " + "; ".join(errors))
	return definition


def audit(definition: dict) -> dict:
	seed = load_json(AUDIT_SEED)
	if seed.get("machine_id") != MACHINE_ID or seed.get("format") != "pinmame-spatial-blockers":
		raise ValueError("Wrong spatial evidence seed")
	groups = ("inputs", "outputs", "displays")
	placements = [p for group in groups for device in definition[group] for p in (device.get("spatial") or {}).get("placements", [])]
	return {
		**seed,
		"located_observations": len(placements),
		"missing_spatial_ids": [d["id"] for group in groups for d in definition[group] if d.get("availability", "used") in {"used", "optional"} and "spatial" not in d],
		"source_seed_sha256": digest(AUDIT_SEED),
		"validated_placements": sum(p["provenance"]["status"] == "validated" for p in placements),
	}


def render_audit_markdown(audit_doc: dict) -> str:
	lines = [
		"# Bone Busters Inc. (Gottlieb 1989) — Spatial Audit",
		"",
		f"- Machine ID: `{audit_doc['machine_id']}`",
		f"- Promotion decision: `{audit_doc['promotion_decision']}`",
		f"- Coordinate space: `{audit_doc['coordinate_space']['formula']}` (`{audit_doc['coordinate_space']['source']}`)",
		f"- Located observations: {audit_doc['located_observations']}",
		f"- Validated placements: {audit_doc['validated_placements']}",
		f"- Used devices missing spatial placement ({len(audit_doc['missing_spatial_ids'])}): "
		+ ", ".join(f"`{item}`" for item in audit_doc["missing_spatial_ids"]),
		"",
		"## Retained Artifacts",
		"",
		"| Role | Environment | Relative Path | SHA-256 |",
		"| --- | --- | --- | --- |",
	]
	for item in audit_doc["retained_artifacts"]:
		lines.append(f"| `{item['role']}` | `{item['environment']}` | `{item['relative_path']}` | `{item['sha256']}` |")
	lines.extend(["", "## Blockers", ""])
	for blocker in audit_doc["blockers"]:
		lines.append(f"- {blocker}")
	return "\n".join(lines) + "\n"


def expected_outputs() -> dict[Path, bytes]:
	definition = build()
	audit_doc = audit(definition)
	verify_external(audit_doc)
	return {
		PARTIAL: canonical_bytes(definition),
		NOTE: NOTE_SEED.read_bytes(),
		AUDIT: canonical_bytes(audit_doc),
		AUDIT_MD: render_audit_markdown(audit_doc).encode("utf-8"),
	}


def main(argv: list[str] | None = None) -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	args = parser.parse_args(argv)
	if READY.exists():
		raise ValueError(f"Refusing to overwrite author-ready artifact: {READY}")
	outputs = expected_outputs()
	if args.check:
		drifted = [str(p.relative_to(ROOT)) for p, content in outputs.items() if not p.is_file() or p.read_bytes() != content]
		if drifted:
			raise ValueError("Drifted outputs: " + ", ".join(drifted))
		print(f"{MACHINE_ID}: OK ({len(outputs)} artifacts verified)")
		return 0
	for path, content in outputs.items():
		write_bytes(path, content)
	print(f"{MACHINE_ID}: regenerated {len(outputs)} artifacts")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

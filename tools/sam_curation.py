"""Shared steps of the curators of Stern S.A.M. games built on ``sam_devices`` and ``sam_placements``.

Each game's curator supplies a ``Curation`` with its texts, sources and mechanisms. This module builds the definition, the
spatial report, the knowledge note and the excerpt with the texts of the ROM's service tests, and runs ``--check`` and ``--write``.

A ``partial`` record built here is complete except for places that no source settles yet; ``open_points`` lists them with what would
settle each. It holds no open conflict.
"""

from __future__ import annotations

import argparse
import copy
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import sys
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import sam_placements as placements  # noqa: E402
import sam_service_evidence as service  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, write_bytes  # noqa: E402
from sam_devices import CORE, SAM_REFERENCE, Game, inputs, outputs  # noqa: E402
from shrek_devices import provenance  # noqa: E402

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SAM_REFERENCE_SHA256 = "20f04adaba96926b74aa91dba7f88024a70012eb601242d18dfb15ed3da1f990"
# (name, locator, how the picture was made) of the pages of another S.A.M. manual that show what the boards share.
SAM_REFERENCE_PAGES = (
	("switch-matrix-left", "IronMan_Vault_web.pdf page 16, dedicated SAM inputs D-1 through D-24 and DIP positions D-25 through D-30; shared board convention only", "IronMan_Vault_web.pdf page 16, crop box 0.04,0.1,0.52,0.84, born-digital page rendered for legibility (smallest type in region 1.8pt, targeting 11px glyphs), rendered at 147 dpi, capped to 600px wide, grayscale, rotated 90 degrees counter-clockwise, 1198x600 WebP quality 25"),
	("switch-matrix-right", "IronMan_Vault_web.pdf page 16, standard SAM switch-matrix rows, columns, wire colors, and CPU/Sound-board connections; shared topology only", "IronMan_Vault_web.pdf page 16, crop box 0.48,0.1,0.97,0.84, born-digital page rendered for legibility (smallest type in region 5.5pt, targeting 11px glyphs), rendered at 143 dpi, grayscale, rotated 90 degrees counter-clockwise, 1168x598 WebP quality 25"),
	("coil-table", "IronMan_Vault_web.pdf page 20, SAM I/O Power Driver Q1 through Q32 driver and control-connector table; shared board convention only", "IronMan_Vault_web.pdf page 20, crop box 0.08,0.05,0.94,0.84, born-digital page rendered for legibility (smallest type in region 5.5pt, targeting 11px glyphs), rendered at 106 dpi, capped to 1000px wide, grayscale, rotated 90 degrees counter-clockwise, 711x1001 WebP quality 50"),
)
REPORTED_SWEEPS = {"switch-test-sweep": "Switch test", "coil-sweep": "Single coil test", "lamp-sweep": "Single lamp test"}


@dataclass(frozen=True)
class Curation:
	stem: str
	machine: dict[str, Any]
	game: Game
	layout: placements.Layout
	dated: str
	sources: Callable[[], list[dict[str, Any]]]
	mechanisms: Callable[[], list[dict[str, Any]]]
	variant_note: str
	revision_notes: dict[str, str]
	# (what still stands open, what would settle it) by (category, address), or by emitter number for the G.I. output.
	open_points: dict[tuple[str, int], tuple[str, str]]
	source_hashes: dict[str, str]
	projections: dict[str, str]
	disclosures: list[str]
	decision: str
	# (root variable, path below it, SHA-256) of every retained input.
	retained: tuple[tuple[str, str, str], ...]
	status: str = "partial"
	# Displays beside the dot-matrix display of every S.A.M. game.
	displays: tuple[dict[str, Any], ...] = ()

	@property
	def machine_id(self) -> str:
		return self.machine["id"]

	@property
	def definition_path(self) -> Path:
		return ROOT / "machines" / self.status.replace("_", "-") / "stern" / f"{self.stem}.json"

	@property
	def knowledge_path(self) -> Path:
		return ROOT / "knowledge/stern" / f"{self.stem}.md"

	@property
	def audit_path(self) -> Path:
		return ROOT / "reports/spatial/stern" / f"{self.stem}.json"

	@property
	def excerpt_root(self) -> Path:
		return ROOT / "evidence/excerpts" / self.machine_id


def sha256_file(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def excerpt(machine_id: str, name: str, locator: str, dated: str, method: str = "manual", reviewed: bool = True, image: str | None = None, derivation: str | None = None) -> dict[str, Any]:
	"""The record of the committed excerpt ``<name>.md``, with its picture if it has one."""
	path = ROOT / "evidence/excerpts" / machine_id / f"{name}.md"
	record = {"id": f"excerpt.{machine_id.split('.')[1]}.{name}", "locator": locator, "method": method, "path": path.relative_to(ROOT).as_posix(), "reviewed": reviewed, "sha256": sha256_file(path), "transcribed_by": f"curator, {dated}"}
	if image:
		record |= {"image": image, "image_sha256": sha256_file(ROOT / image), "image_derivation": derivation}
	return record


def sam_reference_source(machine_id: str, title: str, dated: str) -> dict[str, Any]:
	return {
		"id": SAM_REFERENCE, "kind": "manual", "uri": "https://wp.sternpinball.com/wp-content/uploads/2022/06/IronMan_Vault_web.pdf", "sha256": SAM_REFERENCE_SHA256, "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.", "source_id": "stern", "original_filename": "IronMan_Vault_web.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-03T03:02:35.240041Z",
		"locator": f"Service manual of a later machine with the same S.A.M. CPU/Sound and I/O Power Driver boards. Used only for what the boards share: the connector pins of the switch and lamp matrices, the dedicated inputs and the coil drivers. It shows nothing about {title}'s own devices.",
		"excerpts": [excerpt(machine_id, f"sam-reference-{name}", locator, dated, image=f"evidence/excerpts/stern.iron-man-vault-edition.2014/{name}.webp", derivation=derivation) for name, locator, derivation in SAM_REFERENCE_PAGES],
	}


def runtime_sources(stem: str, machine_id: str, dated: str) -> list[dict[str, Any]]:
	"""One source for each run of the service-readings seed; the switch sweep carries the excerpt with the texts of all three tests."""
	records = service.source_records(stem)
	records["switch-test-sweep"]["excerpts"] = [excerpt(machine_id, "rom-service-tests", "Every text the ROM's switch, single coil and single lamp tests print", dated, method="mixed")]
	return list(records.values())


def service_tests_text(curation: Curation) -> str:
	"""The texts of the three sweeps, as read from the retained frames."""
	seed = service.load_seed(curation.stem)
	runs = {run["kind"]: run for run in seed["runs"]}
	names = ", ".join(f"`{kind}-{seed['driver']}`" for kind in REPORTED_SWEEPS)
	lines = [
		f"# {curation.game.title}: the ROM's service tests", "",
		f"What the display of `{seed['driver']}` prints, read from the retained frames of the runs {names} under `review-artifacts/{seed['folder']}/`. "
		f"`tools/seeds/stern/{curation.stem}-service-readings.json` holds the reading of every frame. Lines of the display are separated by ` / `.",
	]
	for kind, title in REPORTED_SWEEPS.items():
		lamps, rows = runs[kind].get("lamp_map", {}), []
		for frame in runs[kind]["frames"]:
			number = frame["text"].split("LAMP #")[-1].split(" ")[0]
			rows.append((frame["label"], frame["text"], ", ".join([*(f"solenoid {n}" for n in frame.get("solenoids", [])), *(f"lamp {n}" for n in lamps.get(number, []))])))
		answers = any(answer for _, _, answer in rows)
		lines += ["", f"## {title}", "", "| Step of the run | Display |" + (" Public output |" if answers else ""), "| --- | --- |" + (" --- |" if answers else "")]
		lines += [f"| {step} | {shown} |" + (f" {answer or '-'} |" if answers else "") for step, shown, answer in rows]
	return "\n".join(lines) + "\n"


def driver_records(curation: Curation) -> list[dict[str, Any]]:
	catalog = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
	rows = sorted((driver for driver in catalog["drivers"] if driver.get("machine_id") == curation.machine_id), key=lambda driver: driver["id"])
	if {driver["id"] for driver in rows} != set(curation.revision_notes):
		raise ValueError("the catalog's drivers and the revision notes differ")
	return [{
		**{key: row[key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if row.get(key) is not None},
		"physical_compatibility": "identical", "variant_notes": f"{curation.variant_note} {curation.revision_notes[row['id']]}".strip(),
	} for row in rows]


def mechanism(name: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources: tuple[str, ...], positions: list[dict[str, Any]] | None = None, assembly: str | None = None) -> dict[str, Any]:
	result: dict[str, Any] = {"id": name, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": provenance(*sources)}
	if positions is not None:
		result["positions"] = positions
	if assembly:
		result["assembly_part_number"] = assembly
	return result


def position(name: str, label: str, *sensors: str) -> dict[str, Any]:
	return {"id": name, "label": label, "sensors": list(sensors)}


def build(curation: Curation, measured: dict[str, Any] | None = None) -> dict[str, Any]:
	partial = curation.status == "partial"
	dimensions = ("address_enumeration", "catalog_identity", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "variant_coverage")
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2, "machine": curation.machine,
		"coverage": {"status": curation.status, "missing": ["spatial_placement"] if partial else [], "dimensions": {**{name: "validated" for name in dimensions}, "spatial_placement": "observed" if partial else "validated"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(curation), "inputs": inputs(curation.game), "outputs": outputs(curation.game),
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", **({"controller_index": 0} if curation.displays else {}), "width": 128, "height": 32, "provenance": provenance(CORE, curation.game.rt_switch)}, *(copy.deepcopy(item) for item in curation.displays)],
		"mechanisms": curation.mechanisms(), "relationships": [], "sources": curation.sources(),
		"knowledge": {"path": curation.knowledge_path.relative_to(ROOT).as_posix(), "status": "complete"}, "conflicts": [],
	}
	placements.apply(curation.layout, definition, measured or placements.measure(curation.layout))
	return definition


CATEGORIES = {group: category for category, group in placements.GROUPS.items()}


def unresolved(curation: Curation, definition: dict[str, Any]) -> list[dict[str, str]]:
	"""Every placement that is not validated, with its reason and the evidence that would settle it."""
	rows, used = [], set()
	for device in [*definition["inputs"], *definition["outputs"]]:
		for place in device["spatial"].get("placements", []):
			if place["provenance"]["status"] == "validated":
				continue
			lighting = device["binding"]["group"] == "pinmame.output.gi"
			key = ("gi", int(place["id"].rsplit(".", 1)[1])) if lighting else (CATEGORIES[device["binding"]["group"]], device["binding"]["device"])
			reason, needed = curation.open_points[key]
			used.add(key)
			rows.append({"placement": place["id"], "reason": reason, "needed": needed})
	if used != set(curation.open_points):
		raise ValueError(f"settled places are still listed as open: {sorted(set(curation.open_points) - used)}")
	return rows


def audit(curation: Curation, definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if device["spatial"].get("placements")]
	items = [place for device in placed for place in device["spatial"]["placements"]]
	width, height = json.loads((ROOT / curation.layout.seed("spatial")).read_text(encoding="utf-8"))["bounds"]
	partial = curation.status == "partial"
	return {
		"format": "pinmame-spatial-blockers" if partial else "pinmame-spatial-audit", "version": 1, "machine_id": curation.machine_id, **({} if partial else {"status": curation.status}),
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": width, "bottom": height}, "x": f"x/{width:g}; 0=left, 1=right", "y": f"y/{height:g}; 0=rear/backglass, 1=apron/player"},
		"source_hashes": curation.source_hashes, "placed_device_count": len(placed), "placement_count": len(items),
		"validated_placement_count": sum(place["provenance"]["status"] == "validated" for place in items),
		"not_applicable_device_count": sum(device["spatial"].get("status") == "not_applicable" for device in devices),
		"unresolved_geometry": unresolved(curation, definition), "register": placements.report(curation.layout, measured),
		"projections": curation.projections, "disclosures": curation.disclosures, "promotion_decision": curation.decision,
	}


def knowledge_text(curation: Curation, measured: dict[str, Any]) -> str:
	"""The note, with the pages' figures filled in from the register."""
	text = (ROOT / f"tools/seeds/stern/{curation.stem}-knowledge.md").read_text(encoding="utf-8")
	return text.replace("{PAGE_TABLE}", placements.page_table(measured, curation.layout))


def verify_external(curation: Curation) -> list[str]:
	"""Check every retained input whose root is configured; a configured root without its files fails."""
	checked = []
	for variable, relative, pin in curation.retained:
		root = os.environ.get(variable)
		if not root:
			continue
		path = Path(root) / relative
		if not path.is_file() or sha256_file(path) != pin:
			raise SystemExit(f"the retained {path} is missing or differs from its pin")
		checked.append(path.name)
	placements.verify_external(curation.layout)
	return checked


def artifacts(curation: Curation, measured: dict[str, Any]) -> dict[Path, bytes]:
	definition = build(curation, measured)
	return {
		curation.definition_path: canonical_bytes(definition), curation.knowledge_path: knowledge_text(curation, measured).encode("utf-8"),
		curation.audit_path: canonical_bytes(audit(curation, definition, measured)),
	}


def main(curation: Curation, description: str) -> None:
	parser = argparse.ArgumentParser(description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true", help="fail if the committed artifacts drift")
	group.add_argument("--write", action="store_true", help="write the definition, the note, the spatial report and the service tests' excerpt")
	args = parser.parse_args()
	checked = verify_external(curation)
	if checked:
		print("retained inputs match their pins: " + "; ".join(checked))
	tests = {curation.excerpt_root / "rom-service-tests.md": service_tests_text(curation).encode("utf-8")}
	if args.write:
		for path, wanted in tests.items():
			write_bytes(path, wanted)
	measured = placements.measure(curation.layout)
	wanted_files = {**tests, **artifacts(curation, measured)}
	if args.write:
		for path, wanted in wanted_files.items():
			write_bytes(path, wanted)
		print("wrote " + ", ".join(path.relative_to(ROOT).as_posix() for path in wanted_files))
		return
	problems = [path.relative_to(ROOT).as_posix() for path, wanted in wanted_files.items() if not path.is_file() or path.read_bytes() != wanted]
	if problems:
		raise SystemExit("drift in: " + ", ".join(problems))
	print(f"{curation.game.title}: the artifacts are current")

from __future__ import annotations

import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.cli import main as cli_main
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.spatial import (
	SPATIAL_RETROFIT_PENDING_MACHINE_IDS,
	extract_spatial_candidates,
	fail_closed_spatial_knowledge,
	render_spatial_overlay,
)
from pinmame_game_defs.coverage import build_coverage_report
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine


ROOT = Path(__file__).resolve().parents[1]


def provenance() -> dict[str, object]:
	return {"status": "validated", "source_refs": ["review.geometry"]}


def placement(identifier: str, role: str, x: float = 0.25, y: float = 0.75) -> dict[str, object]:
	return {"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance()}


def author_ready_definition() -> dict[str, object]:
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {"id": "test.spatial.2000", "name": "Spatial Test", "manufacturer": "Test", "year": 2000},
		"coverage": {
			"status": "author_ready",
			"missing": [],
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "validated",
				"recreation_knowledge": "validated",
				"spatial_placement": "validated",
			},
		},
		"drivers": [{"id": "testspat", "description": "Spatial Test", "year": "2000", "manufacturer": "Test", "flags": 0, "physical_compatibility": "identical", "variant_notes": "Same physical test machine."}],
		"inputs": [{"id": "switch.target", "label": "Target", "kind": "switch", "binding": {"group": "test.input", "device": 1}, "aliases": [], "availability": "used", "normally_closed": False, "provenance": provenance(), "spatial": {"status": "validated", "placements": [placement("switch.target.sensor", "sensor")]}}],
		"outputs": [{"id": "lamp.target", "label": "Target lamp", "kind": "lamp", "binding": {"group": "test.output", "device": 1}, "aliases": [], "availability": "used", "provenance": provenance(), "spatial": {"status": "validated", "placements": [placement("lamp.target.emitter", "emitter", 0.5, 0.5)]}}],
		"displays": [{"id": "display.dmd", "label": "Display", "kind": "dmd", "width": 128, "height": 32, "spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}, "provenance": provenance()}],
		"mechanisms": [{"id": "mechanism.target", "label": "Target", "kind": "other", "actuators": ["lamp.target"], "sensors": ["switch.target"], "behavior": "Test mechanism.", "provenance": provenance()}],
		"relationships": [],
		"sources": [{"id": "review.geometry", "kind": "human_review", "uri": "https://example.invalid/spatial-test", "locator": "reviewed geometry", "known_working": True}],
		"knowledge": {"path": "knowledge/test/spatial.md", "status": "complete"},
		"conflicts": [],
	}


class SpatialSchemaAndValidationTests(unittest.TestCase):
	def test_v1_partial_remains_schema_compatible(self) -> None:
		definition = author_ready_definition()
		definition["schema_version"] = 1
		definition["coverage"]["status"] = "partial"
		definition["coverage"]["missing"] = ["spatial_placement"]
		del definition["coverage"]["dimensions"]["spatial_placement"]
		self.assertEqual([], validate_against_schema(definition, ROOT / "schemas" / "machine.schema.json", "fixture"))

	def test_schema_rejects_v1_author_ready(self) -> None:
		definition = author_ready_definition()
		definition["schema_version"] = 1
		errors = validate_against_schema(definition, ROOT / "schemas" / "machine.schema.json", "fixture")
		self.assertTrue(errors)
		self.assertIn("schema_version", " ".join(errors))

	def test_source_extensions_include_known_working_and_vpe_scene(self) -> None:
		definition = author_ready_definition()
		definition["sources"][0]["kind"] = "vpe_scene"
		self.assertEqual([], validate_against_schema(definition, ROOT / "schemas" / "machine.schema.json", "fixture"))

	def test_author_ready_requires_v2_and_complete_spatial_records(self) -> None:
		definition = author_ready_definition()
		definition["schema_version"] = 1
		errors = validate_machine(definition)
		self.assertTrue(any("author-ready definitions must use schema version 2" in error for error in errors))
		definition = author_ready_definition()
		del definition["inputs"][0]["spatial"]
		errors = validate_machine(definition)
		self.assertTrue(any("author-ready devices require spatial evidence" in error for error in errors))
		definition = author_ready_definition()
		del definition["displays"][0]["spatial"]
		errors = validate_machine(definition)
		self.assertTrue(any("author-ready displays require spatial evidence" in error for error in errors))

	def test_author_ready_cabinet_display_spatial_is_controlled(self) -> None:
		definition = author_ready_definition()
		definition["displays"][0]["spatial"] = {
			"status": "not_applicable",
			"reason": "cabinet_or_service",
			"provenance": provenance(),
		}
		self.assertEqual([], validate_machine(definition))
		definition["displays"][0]["spatial"] = {
			"status": "validated",
			"placements": [placement("display.dmd.screen", "emitter")],
		}
		errors = validate_machine(definition)
		self.assertTrue(any("located displays require a documented playfield location" in error for error in errors))
		definition["displays"][0]["spatial"] = {
			"status": "not_applicable",
			"reason": "internal_nonvisual",
			"provenance": provenance(),
		}
		errors = validate_machine(definition)
		self.assertTrue(any("displays must use reason cabinet_or_service" in error for error in errors))

	def test_schema_shape_and_coordinate_rules_fail_closed(self) -> None:
		self.assertEqual([], validate_machine(author_ready_definition()))
		for coordinate, value, expected in (("x", 1.1, "inclusive 0..1"), ("y", float("nan"), "finite number"), ("x", 0.1234567, "six fractional")):
			definition = author_ready_definition()
			definition["inputs"][0]["spatial"]["placements"][0][coordinate] = value
			self.assertTrue(any(expected in error for error in validate_machine(definition)), coordinate)
		definition = author_ready_definition()
		definition["outputs"][0]["spatial"]["placements"][0]["id"] = "switch.target.sensor"
		self.assertTrue(any("duplicate spatial placement ID" in error for error in validate_machine(definition)))

	def test_spatial_provenance_roles_and_na_alignment_are_enforced(self) -> None:
		definition = author_ready_definition()
		definition["inputs"][0]["spatial"]["placements"][0]["provenance"]["source_refs"] = ["missing.source"]
		self.assertTrue(any("unknown source reference" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["outputs"][0]["spatial"]["placements"][0]["role"] = "sensor"
		self.assertTrue(any("require only emitter placements" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["outputs"][0]["kind"] = "coil"
		definition["outputs"][0]["spatial"]["placements"][0]["role"] = "emitter"
		self.assertTrue(any("require only effect placements" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["inputs"][0]["roles"] = ["cabinet.start"]
		definition["inputs"][0]["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition["inputs"][0]["spatial"]["reason"] = "unused"
		self.assertTrue(any("does not align" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["inputs"][0]["roles"] = ["flipper.lower.left.button"]
		definition["inputs"][0]["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition["inputs"][0]["roles"] = ["flipper.lower.left.eos"]
		self.assertTrue(any("does not align" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["inputs"][0]["roles"] = ["internal.trough"]
		definition["inputs"][0]["spatial"] = {"status": "not_applicable", "reason": "internal_nonvisual", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition = author_ready_definition()
		definition["outputs"][0]["kind"] = "coil"
		definition["outputs"][0]["spatial"] = {"status": "not_applicable", "reason": "internal_nonvisual", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition = author_ready_definition()
		definition["outputs"][0]["roles"] = ["cabinet.start"]
		definition["outputs"][0]["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition["outputs"][0]["spatial"]["reason"] = "internal_nonvisual"
		self.assertTrue(any("does not align" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["outputs"][0]["roles"] = ["internal.load"]
		definition["outputs"][0]["spatial"] = {"status": "not_applicable", "reason": "internal_nonvisual", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))
		definition["outputs"][0]["spatial"]["reason"] = "cabinet_or_service"
		self.assertTrue(any("does not align" in error for error in validate_machine(definition)))
		definition = author_ready_definition()
		definition["outputs"][0]["kind"] = "coil"
		definition["outputs"][0]["roles"] = ["cabinet.knocker"]
		definition["outputs"][0]["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}
		self.assertEqual([], validate_machine(definition))

	def test_author_ready_physical_displays_are_fail_closed_to_cabinet_service_na(self) -> None:
		definition = author_ready_definition()
		self.assertEqual([], validate_machine(definition))
		for reason in ("dip_switch", "unused", "virtual", "optional_absent", "internal_nonvisual"):
			invalid = author_ready_definition()
			invalid["displays"][0]["spatial"]["reason"] = reason
			errors = validate_machine(invalid)
			self.assertTrue(any("displays must use reason cabinet_or_service" in error for error in errors), reason)

		valid = author_ready_definition()
		valid["displays"][0]["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance()}
		self.assertEqual([], validate_machine(valid))

	def test_located_playfield_displays_require_physical_core_and_geometry_evidence(self) -> None:
		definition = author_ready_definition()
		definition["sources"].extend([
			{"id": "manual.display", "kind": "manual", "uri": "https://example.invalid/display.pdf", "sha256": "a" * 64, "locator": "playfield display drawing", "license": "NOASSERTION", "attribution": "Fixture maker"},
			{"id": "core.display", "kind": "pinmame_core", "uri": "https://example.invalid/core", "revision": "b" * 40, "locator": "layout callback"},
			{"id": "table.display", "kind": "vpx_table", "uri": "https://example.invalid/table", "sha256": "c" * 64, "locator": "exact pixel center", "license": "NOASSERTION", "attribution": "Fixture maker"},
		])
		definition["displays"][0]["physical_location"] = "playfield"
		definition["displays"][0]["spatial"] = {
			"status": "validated",
			"placements": [{"id": "display.dmd.screen", "role": "display", "space": "playfield", "x": 0.5, "y": 0.5, "provenance": {"status": "validated", "source_refs": ["manual.display", "core.display", "table.display"]}}],
		}
		self.assertEqual([], validate_machine(definition))
		for missing in ("manual.display", "core.display", "table.display"):
			invalid = copy.deepcopy(definition)
			invalid["displays"][0]["spatial"]["placements"][0]["provenance"]["source_refs"].remove(missing)
			self.assertTrue(any("located displays require manual physical" in error for error in validate_machine(invalid)), missing)
		invalid = copy.deepcopy(definition)
		invalid["displays"][0]["physical_location"] = "cabinet_or_service"
		self.assertTrue(any("documented playfield location" in error for error in validate_machine(invalid)))
		invalid = copy.deepcopy(definition)
		invalid["displays"][0]["spatial"]["placements"][0]["role"] = "emitter"
		self.assertTrue(any("located displays require display placements" in error for error in validate_machine(invalid)))

	def test_local_l_drive_source_is_rejected(self) -> None:
		definition = author_ready_definition()
		definition["sources"][0]["locator"] = "Acquired from L:\\Visual Pinball\\Tables\\Spatial Test.vpx"
		self.assertTrue(any("local L: paths" in error for error in validate_machine(definition)))


class SpatialToolTests(unittest.TestCase):
	def _populate_extraction_fixture(self, extracted: Path) -> None:
		(extracted / "gameitems").mkdir(parents=True)
		(extracted / "gamedata.json").write_text(json.dumps({"left": 100, "top": 200, "right": 1100, "bottom": 2200}), encoding="utf-8")
		(extracted / "gameitems" / "Trigger.Zeta.json").write_text(json.dumps({"Trigger": {"center": {"x": 600, "y": 1200}, "name": "Zeta"}}), encoding="utf-8")
		(extracted / "gameitems" / "Bumper.Alpha.json").write_text(json.dumps({"Bumper": {"center": {"x": 350, "y": 700}, "name": "Alpha"}}), encoding="utf-8")
		(extracted / "gameitems" / "Flasher.Beta.json").write_text(json.dumps({"Flasher": {"pos_x": 850, "pos_y": 1700, "name": "Beta"}}), encoding="utf-8")
		(extracted / "gameitems" / "HitTarget.Gamma.json").write_text(json.dumps({"HitTarget": {"position": {"x": 1100, "y": 2200}, "name": "Gamma"}}), encoding="utf-8")
		(extracted / "gameitems" / "Primitive.Delta.json").write_text(json.dumps({"Primitive": {"position": {"x": 400, "y": 800}, "name": "Delta"}}), encoding="utf-8")
		(extracted / "gameitems" / "Wall.Sling.json").write_text(json.dumps({"Wall": {"drag_points": [{"x": 300, "y": 600}, {"x": 500, "y": 600}, {"x": 500, "y": 1000}, {"x": 300, "y": 1000}], "name": "Sling"}}), encoding="utf-8")

	def _write_extraction_fixture(self, root: Path) -> Path:
		extracted = root / "table-extracted"
		self._populate_extraction_fixture(extracted)
		(extracted / "gameitems" / "Light.Backglass.json").write_text(json.dumps({"Light": {"center": {"x": 500, "y": 500}, "name": "Backglass", "is_backglass": True}}), encoding="utf-8")
		(extracted / "gameitems" / "Light.Outside.json").write_text(json.dumps({"Light": {"center": {"x": 1200, "y": 500}, "name": "Outside"}}), encoding="utf-8")
		(extracted / "gameitems" / "Primitive.Ignore.json").write_text(json.dumps({"data": {"x": 999, "y": 999}}), encoding="utf-8")
		return extracted

	def test_extractor_normalizes_orders_and_ignores_paths(self) -> None:
		with tempfile.TemporaryDirectory() as first_directory, tempfile.TemporaryDirectory() as second_directory:
			first = Path(first_directory)
			second = Path(second_directory)
			first_vpx = first / "source.vpx"
			second_vpx = second / "different-name.vpx"
			first_vpx.write_bytes(b"same source bytes")
			second_vpx.write_bytes(b"same source bytes")
			first_report = extract_spatial_candidates(self._write_extraction_fixture(first), first_vpx)
			second_report = extract_spatial_candidates(self._write_extraction_fixture(second), second_vpx)
			self.assertEqual(first_report, second_report)
			self.assertEqual(2, first_report["version"])
			self.assertEqual(
				[
					{"type": "Bumper", "name": "Alpha", "x": 0.25, "y": 0.25},
					{"type": "Flasher", "name": "Beta", "x": 0.75, "y": 0.75},
					{"type": "HitTarget", "name": "Gamma", "x": 1.0, "y": 1.0},
					{"type": "Primitive", "name": "Delta", "x": 0.3, "y": 0.3, "center_method": "position", "source_path": "gameitems/Primitive.Delta.json"},
					{"type": "Trigger", "name": "Zeta", "x": 0.5, "y": 0.5},
					{"type": "Wall", "name": "Sling", "x": 0.3, "y": 0.3, "center_method": "drag_point_centroid", "source_path": "gameitems/Wall.Sling.json"},
				],
				first_report["objects"],
			)
			self.assertEqual([], validate_against_schema(first_report, ROOT / "schemas" / "vpx-spatial-candidates.schema.json", "fixture"))
			invalid_report = copy.deepcopy(first_report)
			del invalid_report["objects"][3]["source_path"]
			self.assertTrue(validate_against_schema(invalid_report, ROOT / "schemas" / "vpx-spatial-candidates.schema.json", "fixture"))

	def test_cli_vpx_route_uses_fresh_extraction_root_and_schema_contract(self) -> None:
		with tempfile.TemporaryDirectory() as temporary_directory:
			root = Path(temporary_directory)
			source_vpx = root / "source.vpx"
			vpxtool = root / "vpxtool"
			output = root / "fresh-report.json"
			source_vpx.write_bytes(b"fresh source bytes")
			vpxtool.write_text("fake vpxtool", encoding="utf-8")

			def fake_run(command: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
				if "extract" in command:
					destination = Path(command[command.index("--output-dir") + 1])
					self._populate_extraction_fixture(destination)
					return subprocess.CompletedProcess(command, 0, "", "")
				return subprocess.CompletedProcess(command, 0, "vpxtool test 1.0\n", "")

			with patch("pinmame_game_defs.spatial.subprocess.run", side_effect=fake_run):
				with self.assertRaises(SystemExit) as exit_result:
					cli_main(["--repository-root", str(ROOT), "extract-spatial", "--vpx", str(source_vpx), "--vpxtool", str(vpxtool), "--output", str(output)])
				self.assertEqual(0, exit_result.exception.code)

			report = load_json(output)
			self.assertEqual("vpxtool test 1.0", report["source"]["vpxtool_version"])
			self.assertEqual([], validate_against_schema(report, ROOT / "schemas" / "vpx-spatial-candidates.schema.json", "fresh-vpx-route"))
			self.assertTrue(all(item["source_path"].startswith("gameitems/") for item in report["objects"] if item["type"] in {"Primitive", "Wall"}))

	def test_overlay_is_deterministic_and_includes_markers_and_na_counts(self) -> None:
		definition = author_ready_definition()
		definition["outputs"][0]["availability"] = "unused"
		definition["outputs"][0]["spatial"] = {"status": "not_applicable", "reason": "unused", "provenance": provenance()}
		first = render_spatial_overlay(definition)
		self.assertEqual(first, render_spatial_overlay(copy.deepcopy(definition)))
		self.assertIn("switch.target:switch.target.sensor", first)
		self.assertIn("N/A devices: cabinet_or_service=1, unused=1", first)
		self.assertIn("#1769aa", first)

	def test_overlay_includes_playfield_display_without_a_cabinet_marker(self) -> None:
		definition = author_ready_definition()
		definition["displays"].append({
			"id": "display.cards", "physical_location": "playfield",
			"spatial": {"status": "observed", "placements": [{
				"id": "placement.card", "role": "display", "space": "playfield",
				"x": 0.25, "y": 0.5, "provenance": provenance(),
			}]},
		})
		overlay = render_spatial_overlay(definition)
		self.assertIn("display.cards:placement.card", overlay)
		self.assertNotIn("display.dmd:", overlay)
		self.assertIn("#207d49", overlay)
		self.assertEqual(overlay, render_spatial_overlay(copy.deepcopy(definition)))

	def test_rolling_stones_spatial_promotion_has_no_fixed_review_artifact_path(self) -> None:
		source = (ROOT / "tools" / "curate_rolling_stones_le_spatial.py").read_text(encoding="utf-8").casefold()
		self.assertNotIn("e:\\_vpe-2025", source)
		self.assertNotIn("e:/_vpe-2025", source)
		self.assertIn("explicit-output", source)


class SpatialMigrationTests(unittest.TestCase):
	def test_knowledge_banner_is_idempotent_and_nonpending_is_unchanged(self) -> None:
		machine_id = SPATIAL_RETROFIT_PENDING_MACHINE_IDS[0]
		text = "# Example recreation knowledge\n\nCoverage: **author-ready - switches and wiring validated**\n\nBody."
		expected = (
			"# Example recreation knowledge\n"
			"\nCoverage: **partial — normalized spatial placements pending.**\n"
			"Previously validated non-spatial scope: **switches and wiring validated**\n\nBody."
		)
		transformed = fail_closed_spatial_knowledge(machine_id, text)
		self.assertEqual(expected, transformed)
		self.assertEqual(transformed, fail_closed_spatial_knowledge(machine_id, transformed))
		self.assertEqual(text, fail_closed_spatial_knowledge("stern.not-pending.2000", text))
		self.assertFalse(fail_closed_spatial_knowledge(machine_id, text).endswith("\n"))
		self.assertTrue(fail_closed_spatial_knowledge(machine_id, text + "\n").endswith("\n"))

	def test_pending_spatial_retrofits_are_conspicuous_v2_partials_and_reports_reconcile(self) -> None:
		definitions = [load_json(path) for path in sorted((ROOT / "machines" / "partial").rglob("*.json"))]
		migrated = {definition["machine"]["id"]: definition for definition in definitions if definition["machine"]["id"] in SPATIAL_RETROFIT_PENDING_MACHINE_IDS}
		self.assertEqual(set(SPATIAL_RETROFIT_PENDING_MACHINE_IDS), set(migrated))
		self.assertEqual(2, len(migrated))
		for definition in migrated.values():
			self.assertEqual(2, definition["schema_version"])
			self.assertEqual("partial", definition["coverage"]["status"])
			# A pending retrofit that also holds unresolved conflicts must
			# list both; the downgrade used to append only spatial_placement.
			expected = ["spatial_placement"]
			if unresolved_conflicts(definition):
				expected.append("unresolved_conflicts")
			self.assertEqual(expected, definition["coverage"]["missing"])
			self.assertEqual("unknown", definition["coverage"]["dimensions"]["spatial_placement"])
			self.assertTrue(all(value == "validated" for key, value in definition["coverage"]["dimensions"].items() if key != "spatial_placement"))
		# Whirlwind's physical socket completion moves one more partial to author_ready.
		# The Avengers Pro moved back from author_ready to partial.
		# X-Men Limited Edition moved back from author_ready to partial.
		# X-Men Pro moved back from author_ready to partial.
		# TRON: Legacy Limited Edition moved back from author_ready to partial.
		# TRON: Legacy Pro moved back from author_ready to partial.
		# Pharaoh moved from partial to author_ready.
		# Both editions of The Lord of the Rings moved back from author_ready to partial.
		# Transformers Limited Edition moved back from author_ready to partial.
		# Shrek moved from partial to author_ready.
		# Apollo 13 moved from partial to author_ready.
		# Apollo 13 moved back from author_ready to partial.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Flash moved from partial to author_ready.
		# World Poker Tour moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Teenage Mutant Ninja Turtles moved from partial to author_ready.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		self.assertEqual(138, len(list((ROOT / "machines" / "author-ready").rglob("*.json"))))
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		report = build_coverage_report(ROOT)
		self.assertEqual(catalog["summary"]["machine_count"], report["catalog_record_count"])
		self.assertEqual(catalog["summary"]["game_count"], report["machine_count"])
		self.assertEqual(catalog["summary"]["author_ready_count"], report["author_ready_count"])
		# The 2026-10-05 PinMAME b7a60eb0 baseline adds 71 in-scope drivers and drops 5. Most join existing records; the new
		# roots are the four Spooky pinHeck games, Recreativos Franco's Super Star, the Recel System III BIOS
		# (a non-game record) and fifteen System III games, of which Torneo's two dumps share one record. The 97aa922b baseline
		# renames the four pinHeck sets after their code version and adds America's Most Haunted V22 to that record. The 2026-10-09 Black Hole curation folds its blkholea
		# residual record into the main one, and the 2026-10-22 Lord of the Rings promotion splits off the 2009
		# Limited Edition as a record of its own, and the 2026-10-23 Limited Edition curation promotes that record.
		# Dr. Dude's documented WPC batch adds one separate partial physical record.
		# Wild Texas's physical conversion adds another separate partial record.
		# Scared Stiff's promotion moves one partial to author_ready and its D.01R prototype split adds one partial.
		# Alien Poker's hardware-changing multiball conversion adds a partial physical record.
		# Radical's P-3 prototype is now a separate physical partial.
		# Breakshot's curation splits Illinois Pinball's Pool Player conversion into a partial of its own.
		# Meteor's curation folds its meteora residual record into the main one, removing one partial.
		# Rollergames' drop-target edition is split from the production machine as a partial of its own.
		# Flash Gordon's prototype on the 6801-family board is split from the production machine as a partial of its own.
		# The Party Zone's machines with conventional flippers are split from the Fliptronic ones as a partial of their own.
		# Saturn 2, split from Spy Hunter, adds one more.
		# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
		self.assertEqual(824, report["machine_count"])
		# Congo's and Whirlwind's promotions each move one more partial to author_ready.
		# X-Men Limited Edition moved back from author_ready to partial.
		# Apollo 13 moved back from author_ready to partial.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Flash moved from partial to author_ready.
		# World Poker Tour moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Teenage Mutant Ninja Turtles moved from partial to author_ready.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		self.assertEqual(138, report["author_ready_count"])
		# The 2026-08-28 Junk Yard curation and the Big Buck Hunter Pro pass each replaced one
		# stub with an honest partial, and the 2026-08-29 catalog-wide identity promotion
		# converted every residual generated stub into an identity-only partial, so no stubs
		# remain and every physical game is at least a named partial record. The 2026-08-30
		# review fixes classified ten test-fixture/test-chip records as diagnostic_software,
		# so they no longer count as physical games. Breakshot's Pool Player split adds one partial,
		# and Meteor's meteora fold removes one. Rollergames' drop-target edition split adds one.
		# Sharkey's Shootout moved from partial to author_ready.
		# Count-Down likewise.
		# Eight Ball too.
		# Strikes and Spares moved from partial to author_ready.
		# Joker Poker moved from partial to author_ready.
		# Evel Knievel moved from partial to author_ready.
		# Sinbad likewise.
		# Breakshot moved from partial to author_ready.
		# Star Wars Episode I's prototype split adds one partial.
		# FunHouse moved from partial to author_ready.
		# High Speed is author ready, removing one.
		# Paragon moved from partial to author_ready.
		# Blackout moved from partial to author_ready.
		# Harlem Globetrotters On Tour moved from partial to author_ready.
		# Transformers Pro moved from partial to author_ready.
		# Robo-War moved from partial to author_ready.
		# Devil's Dare moved from partial to author_ready.
		# Sorcerer is author ready, removing one.
		# Bram Stoker's Dracula is author ready, removing one.
		# Barracora moved from partial to author_ready.
		# Tales of the Arabian Nights moved from partial to author_ready.
		# Pin-Bot is author ready, removing one.
		# Space Station is author ready, removing one.
		# Flash Gordon moved from partial to author_ready, and its prototype split adds one partial.
		# Frontier moved from partial to author_ready.
		# The Transformers Limited Edition moved from partial to author_ready.
		# Johnny Mnemonic moved from partial to author_ready.
		# Batman: The Dark Knight Pro moved from partial to author_ready.
		# Black Knight 2000 moved from partial to author_ready.
		# The Avengers Pro moved back from author_ready to partial.
		# Fathom moved from partial to author_ready.
		# Medusa moved from partial to author_ready.
		# Stargate moved from partial to author_ready.
		# Laser Cue moved from partial to author_ready.
		# Cyclone moved from partial to author_ready.
		# Alien Poker moved from partial to author_ready.
		# Xenon moved from partial to author_ready.
		# No Good Gofers moved from partial to author_ready.
		# X-Men Limited Edition moved back from author_ready to partial.
		# The Shadow moved from partial to author_ready.
		# So did Starship Troopers.
		# Star Wars Trilogy moved from partial to author_ready.
		# Mata Hari moved from partial to author_ready.
		# Comet moved from partial to author_ready.
		# Skateball moved from partial to author_ready.
		# The Party Zone moved from partial to author_ready, and its split adds one partial.
		# Space Shuttle moved from partial to author_ready.
		# Playboy (Bally) moved from partial to author_ready.
		# Flight 2000 moved from partial to author_ready.
		# Viking moved from partial to author_ready.
		# Gorgar moved from partial to author_ready.
		# Galaxy moved from partial to author_ready.
		# Star Gazer moved from partial to author_ready.
		# Quicksilver moved from partial to author_ready.
		# F-14 Tomcat moved to author_ready and back to partial: a second reading left its rear domes and one coil open.
		# So did South Park.
		# White Water moved from partial to author_ready.
		# Meteor moved from partial to author_ready.
		# South Park moved back from author_ready to partial: two back-panel bulbs lack a second source.
		# Cactus Canyon is back among them with unproven bulb places.
		# Grand Lizard moved from partial to author_ready.
		# Big Game moved from partial to author_ready.
		# Nine Ball moved from partial to author_ready.
		# Space Station moved back from author_ready to partial: eleven bulbs lack a second source.
		# The Shadow went back to partial: ring lamp 84, the Battlefield's rear drop targets and their reset coil are observed only.
		# Elektra moved from partial to author_ready.
		# The Party Zone went back to partial: the mouth of the Comic is observed only; the conventional-flipper record gets the same blocker.
		# Comet went back to partial: the two bulbs of its ONE MILLION sign are observed only.
		# Pharaoh moved from partial to author_ready.
		# Seawitch moved from partial to author_ready.
		# Both Harley-Davidson records moved from partial to author_ready.
		# Swords of Fury moved from partial to author_ready.
		# Embryon moved from partial to author_ready.
		# Catacomb moved from partial to author_ready.
		# Stars moved from partial to author_ready.
		# Johnny Mnemonic returned to partial for spatial_placement.
		# Judge Dredd's prototype record was split off as a partial of its own.
		# Apollo 13 moved back from author_ready to partial.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Flash moved from partial to author_ready.
		# World Poker Tour moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready, and Saturn 2 was split from it as a partial of its own.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Teenage Mutant Ninja Turtles moved from partial to author_ready, and its A-07 prototype was split from it as a partial of its own.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		self.assertEqual(669, report["partial_count"])
		self.assertEqual(17, report["stub_count"])
		self.assertEqual(23, report["non_game_record_count"])
		# Saturn 2, split from Spy Hunter, adds one more.
		# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
		self.assertEqual(847, report["catalog_record_count"])
		# The Pinball 2000 baseline adds Revenge From Mars and Star Wars Episode I as two
		# honest physical-game stubs. Its other new root, taf_i4bs, joins the existing
		# Addams Family definition and therefore does not add another physical record.
		# The ten retrofit-pending machines above (which already include X-Men Pro), plus
		# Terminator 2, plus Twilight Zone. Centaur was counted here until its 2026-10-22 promotion,
		# which found its one unplaced device, auxiliary lamp 113, to be an unwired A9 circuit. Monster Bash is
		# also not a retrofit: it was demoted for an unresolved switch-polarity conflict (74-78),
		# not a missing spatial record, so it is not counted here either. Twilight Zone genuinely
		# has unresolved spatial gaps (its main-playfield G.I. sockets and the count of its street-lamp
		# bulbs are not surveyed), so it is counted alongside Terminator 2.
		# Star Trek: The Next Generation is likewise not a retrofit: it was curated directly from a
		# legacy candidate-only stub, and three lamps (53, 85, 86) have no world-space Light object
		# in the retained extraction (only a local-origin Primitive with an unresolved parent
		# transform), so it is counted as an 18th machine with a genuine spatial gap.
		# Tales of the Arabian Nights is likewise not a retrofit: it was curated directly from a
		# legacy stub, and two GI addresses (3, 4) -- the manual's genuine playfield strings -- have
		# no VPX object bound to them in the retained (non-VPW) extraction, so it is counted as a
		# 19th machine with a genuine spatial gap.
		# Theatre of Magic is likewise not a retrofit: it was curated directly from a legacy stub,
		# and GI address 4 (String 5) -- playfield-wired per the manual -- has no UpdateGI case and
		# therefore no VPX object binding, so it is counted as a 20th machine with a genuine spatial
		# gap.
		# Scared Stiff is likewise not a retrofit: it was curated directly from a legacy candidate-
		# only partial record, and sixteen driver-declared auxiliary lamp addresses (91-98, 101-108)
		# have no spatial key at all because their fitment is a genuine, unresolved two-source
		# disagreement (conflict.aux-lamp-column-fitment), so it is counted as a 21st machine with a
		# genuine spatial gap.
		# The Simpsons Pinball Party was curated directly from a legacy candidate-only partial.
		# Its later promotion locates both lamp-80 LEDs and the complete GI inventory, removing
		# its former spatial gap.
		# Creature from the Black Lagoon is likewise not a retrofit: it was curated directly from a
		# legacy candidate-only partial record. Its retained table is the smallest extraction in the
		# project at 856 files, so GI address 3, the Sequential G.I. chase lamps 91-98 and six fitted
		# flasher solenoids have no bound object, and it is counted as a 23rd machine with a genuine
		# spatial gap.
		# Bally Flash Gordon and Bally Judge Dredd each added one genuine spatial gap (33 from 31):
		# Flash Gordon's two outlane Special inserts sit on the wrong sides in the retained table and
		# are recorded as an unresolved conflict rather than swapped, and Judge Dredd's unplaced
		# devices were later placed on photographs. Neither replaced a stub, so the
		# partial/stub totals below are unchanged by those two passes.
		# Every catalog count above is one higher than before Bally Eight Ball Deluxe was curated,
		# and none of that increase is a newly covered machine. Curating it claimed the production
		# eballdlx tree and left the four Motorola-68701 hardware prototypes (eballdp1-eballdp4,
		# declared clones by PinMAME but living in by68701.c on different boards) holding the
		# leftover stub, exactly as Kiss's Intel-8035 prototypes did. So the physical-game count
		# went 786 -> 787 by splitting one record into two, not by adding coverage.
		# Lord of the Rings and Data East Batman each replace a legacy candidate-only partial
		# record in place, so the physical coverage totals remain unchanged. Their unresolved
		# placements stay represented in the generated repository-wide count below.
		# Data East Lethal Weapon 3 replaces a legacy candidate-only partial record in place, so
		# partial/stub/author-ready totals are unchanged by it. Every one of its 64 lamp addresses
		# resolved, but exactly one recreation was retained, so the placements are observed rather
		# than validated and the dimension stays incomplete.
		# Playboy 35th Anniversary replaces one residual stub with one partial definition, so it
		# moves only the partial/stub totals and leaves the physical-machine total unchanged.
		# Data East Time Machine likewise replaces one residual stub with one partial definition;
		# its honest partial blockers add one spatial-placement and one unresolved-conflict gap.
		# Torpedo Alley replaces one stub with a partial record and adds a genuine spatial gap: its
		# known-working table supplies candidate geometry, but a physical socket/address and
		# under-playfield actuator survey is still required for validated placement.
		# Data East Secret Service replaces another residual stub with one partial definition. Its
		# unresolved lamp bindings and manual/emulator output conflict add one gap in each count.
		# Data East Laser War replaces one residual stub with one partial definition. Its unresolved
		# tower/GI placements and special-solenoid public mapping add one gap in each count.
		# No Good Gofers replaces one residual stub with one partial definition and adds one spatial
		# gap. Its apparent auxiliary-output discrepancy is a PinMAME type-metadata defect, not an
		# unresolved runtime address map, so it does not add an unresolved-conflict gap.
		# FunHouse's evidence pass resolved its prior semantic conflicts but deliberately retains one
		# spatial gap for the unidentified right-rear-playfield emitters on mixed G.I. circuit 04.
		# Revenge from Mars now resolves its stock geometry from the four factory location drawings;
		# its supplied hybrid AFM table remains rejected; documented expansion optos have observed
		# positions while the remaining per-firmware expansion fitment stays a variant blocker.
		# The 2026-08-29 identity promotion gives every machine an identity-only partial record that
		# lists spatial_placement as missing, so this count rose from 45 by the 666 promoted stubs.
		# Cactus Canyon's 2026-09-25 promotion to author_ready removes its spatial gap, and the Firepower curation
		# removes three more: its own partial becomes author-ready and the three Oliver System 7
		# residual records merge into one conversion record, which still lists spatial_placement.
		# Johnny Mnemonic's curation adds one: its legacy record never listed the requirement.
		# Williams Earthshaker adds another for the same reason: its legacy-migrated record's fixed
		# MIGRATION_MISSING list omitted spatial_placement, and its curated record lists the gaps.
		# Sega GoldenEye's legacy-migrated record never listed spatial_placement either; its curated partial
		# keeps every coordinate observed (the manual scan lost its location-drawing callouts), adding one.
		# Guns N' Roses also omitted this requirement in its legacy record; its curated
		# partial now names the unplaced trough contacts and physical flash/G.I. sockets.
		# Taxi's legacy record also omitted this requirement; the curated partial restores its gap.
		# Jurassic Park's legacy record omitted it as well; the curated partial names the unplaced trough contacts,
		# glow-only lamps and partial flash banks.
		# Doctor Who's legacy record omitted it too; its curated partial names the unvalidated general-illumination bulbs.
		# Stern Quicksilver's legacy record omitted it too; the curated partial restores its gap.
		# The four Spooky pinHeck games replace stubs with partials that have no placement yet.
		# Tales from the Crypt's legacy record omitted it as well; its curated partial keeps every coordinate observed.
		# Diner's legacy record omitted it too; its curated partial names the unvalidated G.I. and flasher sockets.
		# NBA Fastbreak's legacy record omitted it too; its curated partial names the unplaced always-on G.I. strings.
		# The Who's Tommy Pinball Wizard's legacy record omitted it too; its curated partial keeps every coordinate observed.
		# Stargate's legacy record omitted it too; its curated partial keeps every coordinate observed.
		# Black Hole folds its blkholea residual into its curated record, which still lists the requirement, removing one.
		# Black Knight's curated record is author_ready and leaves the count.
		# Black Rose's legacy record omitted it too; its curated partial names the unvalidated G.I. bulbs and the unplaced Top Popper flashers.
		# Star Trek: The Next Generation's 2026-10-21 author-ready promotion removes one spatial-placement gap.
		# Star Wars' spatial retrofit uses observed table/manual positions and
		# keeps the requirement listed, adding one.
		# Centaur's 2026-10-22 author-ready promotion removes one, and Terminator 2's removes one more.
		# World Cup Soccer's 2026-10-23 author-ready promotion removes one more, and the Lord of the Rings
		# Limited Edition's another. Bram Stoker's Dracula's 2026-10-23 rework validates every placement,
		# removing one more. Space Station's legacy record omitted it too; its curated partial keeps every table
		# placement observed, adding one.
		# Sega Godzilla's legacy record omitted it too; its curated partial explicitly
		# names the unvalidated GI sockets and optional UK device locations.
		# Dr. Dude's WPC batch has independently unresolved physical socket placement, adding one.
		# Gold's complete physical inventory and disclosed placements remove one gap.
		# The separate Wild Texas conversion also lacks spatial evidence.
		# Congo's switch-25 placement and its promotion remove one more.
		# Harlem Globetrotters' legacy record omitted it too; its curated partial names the 53 playfield
		# lamps the retained table draws without bulbs, adding one.
		# The separately identified Alien Poker multiball conversion adds one spatial gap.
		# Transporter's legacy record omitted it too; its curated partial explicitly retains
		# the unverified lamp/G.I. sockets and three unplaced physical flasher circuits.
		# Radical's old migration omitted the requirement; both physical editions retain it.
		# Skateball's legacy record omitted it too; the curated partial explicitly retains
		# its unplaced lamp sockets and outhole assembly.
		# Haunted House's legacy record omitted it too; its curated partial names
		# the unexplained lamp4 load and unvalidated controlled-lamp/G.I. sockets.
		# F-14 Tomcat's legacy record omitted it too; its curated partial retains
		# unplaced physical lamp sockets and incomplete rear-panel flasher placement.
		# Whirlwind now places its complete physical lamp/GI inventories.
		# No Fear's legacy record omitted it too; its curated partial keeps every table placement observed, adding one.
		# Breakshot's legacy record omitted it too; its curated partial keeps seven drawing-only G.I. sockets, adding one.
		# Pool Player, split from Breakshot as its own conversion record, has no placements yet, adding one.
		# The separately identified Pinstar Gamatron conversion adds one spatial gap.
		# Last Action Hero's legacy record omitted it too; its curated partial leaves the matrix lamps, flash lamps and G.I. unplaced, adding one.
		# Starship Troopers' legacy record omitted it too; its curated partial keeps every table placement observed and
		# projects the trough, under-trough and toy parts and the insert lamps, adding one.
		# Meteor's curated partial still lacks spatial placement, and folding its meteora residual record removes one.
		# Austin Powers' legacy record omitted it; the curated partial explicitly retains spatial_placement, adding one.
		# Maverick's legacy record omitted it too; its curated partial keeps the trough switches unplaced and the
		# placements the drawings do not confirm observed, adding one.
		# Sharkey's Shootout is author ready, removing one.
		# Eight Ball is author ready, removing one.
		# Strikes and Spares is author ready, removing one.
		# Joker Poker is author ready, removing one.
		# Evel Knievel is author ready, removing one.
		# Sinbad is author ready, removing one.
		# Monopoly is author ready, removing one.
		# Star Wars Episode I still lists the requirement for one bulb, and its prototype record adds one.
		# Breakshot's lighting settles its placements, removing one.
		# FunHouse is author ready, removing one.
		# High Speed is author ready, removing one.
		# Paragon is author ready, removing one.
		# Blackout is author ready, removing one.
		# Harlem Globetrotters On Tour is author ready, removing one.
		# TRON: Legacy Pro is author ready, removing one.
		# Robo-War is author ready, removing one.
		# Devil's Dare is author ready, removing one.
		# Sorcerer is author ready, removing one.
		# Barracora is author ready, removing one.
		# Tales of the Arabian Nights is author ready, removing one.
		# X-Men Pro is author ready, removing one.
		# Pin-Bot is author ready, removing one.
		# Space Station is author ready, removing one.
		# Twilight Zone is author ready, removing one.
		# Flash Gordon is author ready, removing one, and its prototype record adds one.
		# Frontier is author ready, removing one.
		# The Transformers Limited Edition is author ready, removing one.
		# Johnny Mnemonic is author ready, removing one.
		# Batman: The Dark Knight Pro is author ready, removing one.
		# The Avengers Pro's placements are open again, adding one.
		# Fathom's sockets and contacts are placed, removing one.
		# Medusa is author ready, removing one.
		# Stargate's sockets and mechanisms are placed, removing one.
		# Laser Cue is author ready, removing one.
		# Cyclone's lamps, flashers and G.I. sockets are placed, removing one.
		# Alien Poker is author ready, removing one.
		# Xenon is author ready, removing one.
		# No Good Gofers too.
		# X-Men Limited Edition has open placements again, adding one.
		# The Shadow's playfield is placed, removing one.
		# Starship Troopers' placements are measured, removing one.
		# Star Wars Trilogy's coils, switches and G.I. sockets too.
		# Mata Hari is author ready, removing one.
		# Comet is author ready, removing one.
		# Skateball is author ready, removing one.
		# The Party Zone is author ready, removing one.
		# Space Shuttle is author ready, removing one.
		# Playboy (Bally) is author ready, removing one.
		# Flight 2000 is author ready, removing one.
		# Viking is author ready, removing one.
		# Gorgar is author ready, removing one.
		# Galaxy is author ready, removing one.
		# Star Gazer is author ready, removing one.
		# Quicksilver is author ready, removing one.
		# F-14 Tomcat still lacks seven settled placements.
		# South Park's placements are measured, removing one.
		# White Water is author ready, removing one.
		# Meteor is author ready, removing one.
		# South Park moved back from author_ready to partial: two back-panel bulbs lack a second source.
		# Cactus Canyon's gun and mine flashers and back-panel bulbs have no proven place, adding one.
		# Grand Lizard is author ready, removing one.
		# Big Game is author ready, removing one.
		# Nine Ball is author ready, removing one.
		# Space Station moved back from author_ready to partial: eleven bulbs lack a second source.
		# The Shadow went back to partial: ring lamp 84, the Battlefield's rear drop targets and their reset coil are observed only.
		# Elektra is author ready, removing one.
		# The Party Zone went back to partial: the mouth of the Comic is observed only; the conventional-flipper record gets the same blocker.
		# Comet went back to partial: the two bulbs of its ONE MILLION sign are observed only.
		# Pharaoh is author ready, removing one.
		# Seawitch is author ready, removing one.
		# Both Harley-Davidson records: every placement checked on photographs or the manual's drawings.
		# Swords of Fury is author ready, removing one.
		# Embryon is author ready, removing one.
		# Catacomb is author ready, removing one.
		# Stars is author ready, removing one.
		# Johnny Mnemonic returned to partial for spatial_placement.
		# Apollo 13 is author ready, removing one.
		# Judge Dredd's prototype record adds one.
		# Apollo 13 moved back from author_ready to partial.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Flash moved from partial to author_ready.
		# World Poker Tour is author ready, removing one.
		# Black Hole moved from partial to author_ready.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# Street Fighter II: the imported partial did not list it, the curated record does, adding one.
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready, and Saturn 2 was split from it as a partial of its own.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Teenage Mutant Ninja Turtles moved from partial to author_ready, and its A-07 prototype was split from it as a partial of its own.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		# Hook names its open places now.
		self.assertEqual(658, report["missing_requirement_counts"]["spatial_placement"])
		# 33 until the coverage rule was made symmetric. Eighteen definitions held
		# unresolved conflicts while omitting the requirement — fourteen because
		# `import-legacy` wrote a fixed `MIGRATION_MISSING` list whatever it had just
		# emitted, and four because `fail_closed_spatial_partial` appended only
		# `spatial_placement` when it downgraded an author-ready record. Both are
		# fixed at source; this count is now the honest one.
		# FunHouse resolves one of the 51 unresolved-conflict requirements present on the rebased
		# baseline, leaving only its independently documented spatial blocker.
		# Junk Yard and Big Buck Hunter Pro each add one definition carrying unresolved conflicts.
		# The 2026-09-25 Monster Bash T.19 DRACULA harness runs resolve one, and the Lord of the
		# Rings stacking-opto runs resolve another.
		# The Machine: Bride of Pinbot's curation replaced a legacy record whose one migration conflict
		# is resolved, removing one more. The Kingpin curation adds its flasher-29 orbit-side conflict,
		# and Elvira and the Party Monsters adds one definition carrying unresolved conflicts.
		# The 2026-09-25 switch-edges harness runs resolve the last polarity conflicts of Indiana
		# Jones (switch 71) and Cirqus Voltaire (37/38), removing two more.
		# The 2026-09-25 Simpsons Pinball Party runs settle both of its conflicts, removing one more.
		# The Tales of the Arabian Nights G.I. correction withdraws its only conflict, removing one more.
		# Star Trek: The Next Generation's 2026-09-25 spatial pass adds its Ship Mode 1/2 insert-position
		# conflict. Johnny Mnemonic's curation replaces a legacy record whose one migration conflict the
		# printed solenoid table resolves, removing one more.
		# Sega GoldenEye's curation adds its bulb-type conflict (lamp grid and flash lamp chart against the
		# playfield bulb pages).
		# Fish Tales' 2026-09-25 switch-edges runs settle both of its conflicts, removing one more.
		# Twilight Zone's clock-drive naming conflict is withdrawn (the complete manual and the ROM's clock test agree), removing one more.
		# Guns N' Roses adds the factory chart versus upper-flipper assembly coil conflict.
		# World Poker Tour and WHO dunnit each add one definition with unresolved factory conflicts.
		# This requirement counts machines, so additional conflicts on these games add no further gap.
		# Taxi retains its equal-authority factory load disagreement instead of guessing; its connector disagreements are ignored wiring details.
		# Black Knight 2000 adds its upper-flipper button conflict (the Solenoid Table and the cabinet wiring drawing disagree).
		# Bram Stoker's Dracula's only conflict, a circuit-side naming detail, is now ignored, removing one.
		# The Getaway's 2026-10-01 harness runs settle both of its conflicts, removing one more.
		# The Avengers LE and Pro switch tests settle the LE's right-orbit address, removing one more.
		# Black Rose's flasher test settles its only (legacy solenoid-19) conflict, removing one more.
		# No Fear's flasher test settles its only (legacy solenoid-19) conflict, removing one more.
		# NBA Fastbreak's switch-edges and flasher tests settle all four of its legacy label conflicts, removing one more.
		# Doctor Who's flasher test settles its only (legacy solenoid-19) conflict, removing one more.
		# Red and Ted's Road Show's "TED" test settles its only (legacy solenoid-19) conflict, removing one more.
		# Diner's gameplay run settles its only (legacy solenoid-23) conflict, removing one more.
		# Harlem Globetrotters' gameplay run settles its only (legacy switch-2) conflict, removing one more.
		# Skateball's gameplay run settles both of its (legacy switch-2 and solenoid-19) conflicts, removing one more.
		# Special Force's service tests settle all four of its legacy label conflicts, removing one more.
		# Beat the Clock's gameplay run settles its three legacy switch conflicts, removing one more.
		# Spectrum's gameplay run settles both of its legacy switch conflicts, removing one more.
		# Jurassic Park's curation adds one: the bank 1R bulb-count disagreement between its schematic, drawing and ROM.
		# Black Hole's curation adds one: its manual's tilt mode and illumination sheet disagree on the pop bumper lamps.
		# Corvette's table pass adds one: its retained table lights the opposite G.I. halves from the manual's string names.
		# The same Star Trek: The Next Generation promotion resolves one unresolved-conflicts requirement.
		# Baywatch adds the documented #89/#906 flasher-population disagreement.
		# Mystery Castle adds one: its coil table and GI wiring drawing disagree on relay 16/26 regions.
		# Star Wars records contradictory factory flash-bank counts.
		# Centaur's promotion settles its lamp-113 conflict, removing one.
		# Terminator 2's ROM G.I. test and drop-target parts list settle both of its conflicts, removing one more.
		# World Cup Soccer's location drawings and jet-bumper harness run settle its jet-bumper conflict, removing one more.
		# Theatre of Magic's owner G.I. reports withdraw its insert-string conflict, removing one.
		# Bram Stoker's Dracula's 2026-10-23 rework adds one: its 3-8 table and 2-45 drawing disagree on flasher 19's
		# playfield bulb count.
		# TX-Sector's retained S-label record is ignored: its public branch routing is settled.
		# Firepower II records the unresolved physical Ball in Play6/40 routing.
		# Scared Stiff's development notes and ROM probe settle its auxiliary lamp-column conflict, removing one.
		# Space Shuttle records where its insert flash lamps (solenoid 14) are mounted.
		# NBA records which side each lower pop bumper is on.
		# High Speed's upper-flipper wiring reading settles one conflict and its coin-lockout part number
		# is recorded as not blocking, removing one.
		# The Adventures of Rocky and Bullwinkle records which hat target switches 22 and 24 are.
		# Nine Ball's manual prints opposite settings for its background-sound option switch, adding one.
		# WWF adds one affected machine: its lamp62/63 physical location maps disagree.
		# F-14 Tomcat's own switch table and pinned core settle its three legacy
		# coin-chute label conflicts, removing one affected machine.
		# Embryon adds one: A9 and W-1255 disagree on captive-ball lamp counts.
		# Whirlwind's factory mounting pages and retained playfield effects resolve its former
		# backglass-proxy conflict; its physical socket inventories and positions are now complete.
		# Star Trek records the unresolved additional playfield load on lamp 36.
		# Last Action Hero adds one: it records the right captive-ball lamp (31 or 32) and the 8R flash lamp count (three or four).
		# Meteor adds one: its playfield sheet and its scripts disagree on each three-bank's middle target switch.
		# Apollo 13's trough up-kicker winding conflict adds one.
		# NASCAR's lower accelerator magnets Q25/Q26 conflict adds one.
		# Austin Powers' UK Aux posts 33/35 pinout conflict adds one.
		# Fire!'s lamp 60 fitment conflict (location page vs matrix table/ROM) adds one.
		# Maverick's 4R flasher socket count conflict (driver table vs location drawing) adds one.
		# Junk Yard's lamp 86 conflict is settled, removing one.
		# Avatar Pro's three conflicts are settled, removing one.
		# Bram Stoker's Dracula's playfield-swap photographs settle flasher 19's bulb count, removing it again.
		# X-Men Pro's lamp 59 is settled, removing one.
		# Flash Gordon's conflicts are settled, removing one.
		# Fathom's bumper lamp conflict is settled, removing one.
		# Taxi's output 16 conflict is settled, removing one.
		# X-Men Limited Edition's disc flasher pairs are an open conflict, adding one.
		# Firepower II's Ball in Play lamp conflict is settled, removing one.
		# Comet's settled ONE MILLION sign removes one.
		# Space Shuttle's settled conflict removes one.
		# Meteor's settled three-bank binding removes one.
		# Nine Ball's settled background-sound option removes one.
		# NASCAR's settled lower accelerator magnets remove one.
		# Lethal Weapon 3's two settled conflicts remove one record.
		# Embryon's settled captive-ball lamp counts removes one.
		# Austin Powers' settled UK post order removes one.
		# Creature from the Black Lagoon's settled chase-board wiring removes one.
		# Corvette's settled G.I. string wiring removes one.
		# Apollo 13's settled up-kicker coil and orbit flame lamps remove one.
		# Jurassic Park's settled raptor pit flash bank conflict removes one.
		# Elvira and the Party Monsters' three settled conflicts remove one.
		# Judge Dredd's settled G.I. order and left-ramp opto remove one.
		# Pirates of the Caribbean's settled conflicts remove one.
		# 24 is no longer blocked by a conflict.
		# WWF Royal Rumble's settled bumpers remove one.
		# Baywatch's settled flash bulb populations remove one.
		# GoldenEye's later manual revision settles its bulb types, removing one.
		# Guns N' Roses' settled upper flipper coil removes one.
		# NBA's settled pop-bumper sides remove one.
		# Data East Star Trek's second bulb on lamp 36 is found, removing one.
		# The Adventures of Rocky and Bullwinkle's settled hat targets remove one.
		# Maverick's settled 4R flash lamp count removes one.
		# World Poker Tour's switch 54 is settled and its coil part number does not block, removing one.
		# Black Hole's settled tilt conflict removes one.
		# WHO dunnit's settled coil parts remove one.
		# Last Action Hero's settled captive-ball lamp and tar-pit flash lamps, and its harmless supply conflict, remove one.
		# Laser War's eight conflicts are settled.
		# Big Buck Hunter Pro's conflict about public 85 is settled.
		# Time Machine's three conflicts are settled.
		self.assertEqual(14, report["missing_requirement_counts"]["unresolved_conflicts"])
		# The Lord of the Rings promotion splits off its 2009 Limited Edition, adding one record.
		# Dr. Dude's WPC batch adds a second physical hardware record without adding drivers.
		# Wild Texas likewise separates a physical conversion without adding drivers.
		# Scared Stiff's D.01R prototype split adds one record, and its promotion one author_ready.
		# Cumulatively, Alien Poker's multiball conversion and Radical's P-3 prototype each add a physical partial,
		# and so does Breakshot's Pool Player split. Meteor's meteora fold removes one record.
		# Rollergames' drop-target edition split adds one record.
		# The Party Zone's split by flipper circuit adds one record.
		# Judge Dredd's prototype split adds one record.
		# Saturn 2, split from Spy Hunter, adds one more.
		# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
		self.assertEqual(847, len(catalog["machines"]))
		# Saturn 2, split from Spy Hunter, adds one more.
		# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
		self.assertEqual(824, catalog["summary"]["game_count"])
		# Saturn 2, split from Spy Hunter, adds one more.
		# The A-07 prototype, split from Teenage Mutant Ninja Turtles, adds one more.
		self.assertEqual(847, catalog["summary"]["machine_count"])
		# Apollo 13 moved back from author_ready to partial.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Flash moved from partial to author_ready.
		# World Poker Tour moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Teenage Mutant Ninja Turtles moved from partial to author_ready.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		self.assertEqual(138, catalog["summary"]["author_ready_count"])
		self.assertEqual(26, catalog["summary"]["stub_count"])
		# The catalog count includes the separately classified partial diagnostic plus the ten
		# test-fixture/test-chip records classified diagnostic_software by the 2026-08-30 review
		# fixes; coverage counts only the physical games and therefore reports the partial count
		# above. The 2026-09-25 Firepower curation merged the three Oliver System 7 residual
		# records (frpwr_a7, frpwr_d7, frpwr_e7) into one System 7 conversion record, which also
		# took frpwr_b7 and frpwr_c7 from the production machine, so the physical-game count fell
		# from 777 to 775. The 2026-10-09 Black Hole curation folds its blkholea residual into the
		# main record, removing one more. Centaur's 2026-10-22 promotion, Terminator 2's, World Cup
		# Soccer's and the Lord of the Rings Limited Edition's 2026-10-23 ones each move one record to author_ready.
		# Congo's and Whirlwind's promotions each move one more partial to author_ready.
		# Breakshot's Pool Player split adds one partial, and Meteor's meteora fold removes one.
		# Rollergames' drop-target edition split adds one partial.
		# Star Wars Episode I's prototype split adds one partial.
		# Breakshot's promotion moves one more to author_ready.
		# FunHouse's promotion moves one more to author_ready.
		# High Speed is author ready, removing one.
		# The Transformers Pro's promotion moves one more to author_ready.
		# Sorcerer is author ready, removing one.
		# Bram Stoker's Dracula's promotion moves one more to author_ready.
		# Pin-Bot is author ready, removing one.
		# Space Station is author ready, removing one.
		# Flash Gordon's promotion moves one more to author_ready, and its prototype split adds one partial.
		# So is the Transformers Limited Edition.
		# So is Batman: The Dark Knight Pro.
		# The Avengers Pro moved back from author_ready to partial.
		# So is Fathom.
		# So is Medusa.
		# So is Stargate.
		# So is Cyclone.
		# So is No Good Gofers.
		# X-Men Limited Edition moved back from author_ready to partial.
		# So is The Shadow.
		# So is Starship Troopers.
		# So is Star Wars Trilogy.
		# So is The Party Zone, whose split adds one partial.
		# Viking's promotion moves one more to author_ready.
		# F-14 Tomcat went back to partial.
		# So is South Park.
		# White Water's promotion moves one more to author_ready.
		# Meteor's promotion moves one more to author_ready.
		# South Park moved back from author_ready to partial: two back-panel bulbs lack a second source.
		# Cactus Canyon was put back.
		# Nine Ball's promotion moves one more to author_ready.
		# Space Station moved back from author_ready to partial: eleven bulbs lack a second source.
		# The Shadow went back to partial: ring lamp 84, the Battlefield's rear drop targets and their reset coil are observed only.
		# The Party Zone went back to partial: the mouth of the Comic is observed only; the conventional-flipper record gets the same blocker.
		# Comet went back to partial: the two bulbs of its ONE MILLION sign are observed only.
		# Pharaoh's promotion moves one more to author_ready.
		# Both Harley-Davidson records moved from partial to author_ready.
		# Embryon's promotion moves one more to author_ready.
		# Catacomb's promotion moves one more to author_ready.
		# Stars's promotion moves one more to author_ready.
		# Johnny Mnemonic returned to partial for spatial_placement.
		# Xenon went back to partial: one lamp of the tube's light strip is observed only.
		# The Simpsons Pinball Party went back to partial: its five reflector lamps are observed only.
		# Apollo 13 moved back from author_ready to partial.
		# Shrek went back to partial: its left spot light is observed only.
		# TX-Sector moved from partial to author_ready.
		# Silverball Mania moved from partial to author_ready.
		# Star Trek Pro went back to partial: its lamp names were corrected and some of its places are open.
		# Future Spa moved from partial to author_ready.
		# Metallica Premium / Limited Edition went back to partial: its three G.I. reflectors are observed only.
		# Metallica Pro did too, for its two reflectors.
		# Both Iron Man records did too, for their two reflectors.
		# No Good Gofers did too, for its five spotlights.
		# Star Wars Trilogy did too, for its three spotlights.
		# Starship Troopers did too, for its two light reflectors.
		# FunHouse did too, for Rudy's spotlight.
		# Scared Stiff did too, for its Coffin Spotlight.
		# Flash moved from partial to author_ready.
		# World Poker Tour moved from partial to author_ready.
		# Black Hole moved from partial to author_ready.
		# Metallica Premium / Limited Edition returned to author_ready: its three G.I. reflectors are placed at their fixed mountings.
		# Metallica Pro did too, with its two reflectors at theirs.
		# Both Iron Man records did too: one reflector at its bulb, one at its mounting.
		# FunHouse returned too: its spotlight stands alike on the machines that hold it on the factory's post.
		# Shrek returned too: its left spot light is placed at the screw that holds it.
		# Bobby Orr's Power Play moved from partial to author_ready.
		# Dolly Parton moved from partial to author_ready.
		# Genie moved from partial to author_ready.
		# Star Trek (Bally) moved from partial to author_ready.
		# Lost World moved from partial to author_ready.
		# Vector moved from partial to author_ready.
		# Airborne moved from partial to author_ready.
		# Space Invaders moved from partial to author_ready.
		# The Amazing Spider-Man moved from partial to author_ready.
		# RollerCoaster Tycoon moved from partial to author_ready.
		# Six Million Dollar Man moved from partial to author_ready.
		# So did Laser War (Data East).
		# The X Files moved from partial to author_ready.
		# Pinball Magic moved from partial to author_ready.
		# Jokerz! moved from partial to author_ready.
		# Police Force moved from partial to author_ready.
		# Genesis moved from partial to author_ready.
		# Banzai Run moved from partial to author_ready.
		# Time Machine (Data East) moved from partial to author_ready.
		# Hollywood Heat moved from partial to author_ready.
		# Mr. & Mrs. Pac-Man moved from partial to author_ready.
		# Spy Hunter moved from partial to author_ready, and Saturn 2 was split from it as a partial of its own.
		# Independence Day moved from partial to author_ready.
		# Hurricane moved from partial to author_ready.
		# Raven moved from partial to author_ready.
		# High Roller Casino moved from partial to author_ready.
		# Riverboat Gambler moved from partial to author_ready.
		# Pool Sharks moved from partial to author_ready.
		# Gold Wings moved from partial to author_ready.
		# Baby Pac-Man moved from partial to author_ready.
		# Twister moved from partial to author_ready.
		# Gilligan's Island moved from partial to author_ready.
		# Batman (Data East) moved from partial to author_ready.
		# Strange Science moved from partial to author_ready.
		# The Lost World: Jurassic Park moved from partial to author_ready.
		self.assertEqual(683, catalog["summary"]["partial_count"])
		self.assertEqual(23, catalog["summary"]["non_game_count"])
		note_paths = {definition["knowledge"]["path"] for definition in migrated.values()}
		self.assertEqual(2, len(note_paths))
		for relative_path in note_paths:
			note = (ROOT / relative_path).read_text(encoding="utf-8")
			self.assertIn("Coverage: **partial — normalized spatial placements pending.**", note.splitlines())
			self.assertFalse(any(line.startswith("Coverage: **author-ready") for line in note.splitlines()))


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import curate_genesis  # noqa: E402
from pinmame_game_defs.jsonio import load_json  # noqa: E402
from pinmame_game_defs.validation import validate_against_schema, validate_machine  # noqa: E402
from pinmame_game_defs.workspace import resolve_working_root  # noqa: E402


def sha256(path: Path) -> str:
	with path.open("rb") as stream:
		return hashlib.file_digest(stream, "sha256").hexdigest()


class GenesisDefinitionTest(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curate_genesis.PARTIAL)
		cls.audit = load_json(curate_genesis.AUDIT)
		cls.catalog = load_json(ROOT / "catalog/pinmame.json")
		cls.note = curate_genesis.NOTE.read_text(encoding="utf-8")

	def test_identity_and_driver_variants(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(machine["id"], "gottlieb.genesis.1986")
		self.assertEqual(machine["manufacturer"], "Gottlieb")
		self.assertEqual(machine["name"], "Genesis")
		self.assertEqual(machine["year"], 1986)
		self.assertEqual(machine["model_number"], "705")
		self.assertEqual(machine["ipdb_id"], 996)
		self.assertEqual(machine["opdb_id"], "Gr2wz-MLBob")
		self.assertEqual(self.definition["controller"]["platform"], "pinmame.gts80b")
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"genesis", "genesisf", "genesisg", "genesifp", "genesffp", "genesgfp"})
		for d in drivers.values():
			self.assertEqual(d["physical_compatibility"], "identical")
			self.assertTrue(d.get("variant_notes"))

	def test_full_gts80b_address_enumeration_and_displays(self) -> None:
		for group, expected in curate_genesis.EXPECTED.items():
			actual = {
				d["binding"]["device"]
				for d in self.definition["inputs"] + self.definition["outputs"]
				if d["binding"]["group"] == group
			}
			self.assertEqual(actual, expected, msg=f"Mismatch in {group}")
		self.assertEqual(len(self.definition["displays"]), 2)
		self.assertEqual([(d["segment_start"], d["width"]) for d in self.definition["displays"]], [(0, 20), (20, 20)])

	def test_key_semantic_mappings_and_fail_closed_unknowns(self) -> None:
		by_key = {(d["binding"]["group"], d["binding"]["device"]): d for d in self.definition["inputs"] + self.definition["outputs"]}
		self.assertEqual(by_key[("pinmame.output.solenoid", 1)]["id"], "coil.vari-target-reset")
		self.assertEqual(by_key[("pinmame.output.solenoid", 1)]["availability"], "used")
		self.assertEqual(by_key[("pinmame.output.solenoid", 3)]["availability"], "unknown")
		self.assertEqual(by_key[("pinmame.output.solenoid", 4)]["kind"], "flasher")
		self.assertEqual(by_key[("pinmame.output.solenoid", 7)]["kind"], "flasher")
		self.assertEqual(by_key[("pinmame.output.lamp", 0)]["kind"], "relay")
		self.assertEqual(by_key[("pinmame.output.lamp", 1)]["kind"], "relay")
		self.assertEqual(by_key[("pinmame.output.lamp", 4)]["kind"], "control_signal")
		self.assertEqual(by_key[("pinmame.output.lamp", 12)]["kind"], "relay")
		self.assertEqual(by_key[("pinmame.output.lamp", 13)]["kind"], "relay")
		self.assertEqual(by_key[("pinmame.output.lamp", 14)]["kind"], "coil")
		self.assertEqual(by_key[("pinmame.output.lamp", 47)]["availability"], "used")
		self.assertEqual(by_key[("pinmame.output.lamp", 51)]["availability"], "used")
		for comp in (48, 49, 50):
			self.assertEqual(by_key[("pinmame.output.lamp", comp)]["availability"], "unknown")
		# Contact polarity stays unasserted without the factory manual
		self.assertNotIn("normally_closed", by_key[("pinmame.input.switch", -1)])
		# Lamps 28-44 (VPX Flasher sprites only) must have no spatial placement
		for letter_lamp in range(28, 45):
			self.assertNotIn("spatial", by_key[("pinmame.output.lamp", letter_lamp)])
		self.assertEqual(by_key[("pinmame.input.dip", 33)]["availability"], "used")
		for unused_dip in (34, 35, 36):
			self.assertEqual(by_key[("pinmame.input.dip", unused_dip)]["availability"], "unused")
		unmapped = [
			d for d in self.definition["inputs"]
			if d["binding"]["group"] == "pinmame.input.switch" and d["availability"] == "unknown"
		]
		self.assertEqual(len(unmapped), 32)

	def test_spatial_invariants_and_partial_gate(self) -> None:
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(
			self.definition["coverage"]["missing"],
			["input_semantics", "output_semantics", "mechanism_behavior", "polarity", "spatial_placement"],
		)
		self.assertFalse(curate_genesis.READY.exists())
		seen_ids: set[str] = set()
		for group in ("inputs", "outputs", "displays"):
			for dev in self.definition[group]:
				sp = dev.get("spatial")
				if not sp or sp.get("status") == "not_applicable":
					continue
				placements = sp.get("placements", [])
				qty = (dev.get("physical") or {}).get("quantity")
				if qty is not None:
					self.assertEqual(len(placements), qty, msg=dev["id"])
				for p in placements:
					self.assertNotIn(p["id"], seen_ids)
					seen_ids.add(p["id"])
					self.assertGreaterEqual(p["x"], 0.0)
					self.assertLessEqual(p["x"], 1.0)
					self.assertGreaterEqual(p["y"], 0.0)
					self.assertLessEqual(p["y"], 1.0)
		self.assertEqual(self.audit["located_observations"], len(seen_ids))
		self.assertEqual(self.audit["validated_placements"], 0)
		self.assertIn("switch.trough-ball-2", self.audit["missing_spatial_ids"])
		self.assertIn("switch.flipper-lane-change", self.audit["missing_spatial_ids"])
		self.assertIn("gi.playboard-illumination", self.audit["missing_spatial_ids"])
		self.assertEqual(len(self.audit["missing_spatial_ids"]), 20)

	def test_schema_validation_and_excerpts(self) -> None:
		errors = validate_against_schema(self.definition, ROOT / "schemas/machine.schema.json", str(curate_genesis.PARTIAL))
		errors += validate_machine(self.definition, ROOT)
		self.assertEqual(errors, [])
		curate_genesis.verify_excerpts(self.definition)

	def test_scenario_hashes_match_committed_files_and_excerpt(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		excerpt = (ROOT / "evidence/excerpts/gottlieb.genesis.1986/runtime-observations.txt").read_text(encoding="utf-8")
		for src_id, rel_path in (
			("runtime.genesis-service-sweep", "tools/harness-scenarios/gts80/genesis-1986/genesis-service-sweep.json"),
			("runtime.genesis-gameplay-probe", "tools/harness-scenarios/gts80/genesis-1986/genesis-gameplay-probe.json"),
		):
			digest = sha256(ROOT / rel_path)
			self.assertIn(digest, sources[src_id]["locator"])
			self.assertIn(digest, excerpt)

	def test_catalog_reconciliation_and_no_stale_stub(self) -> None:
		machines = {m["id"]: m for m in self.catalog["machines"]}
		self.assertIn("gottlieb.genesis.1986", machines)
		self.assertNotIn("stub.pinmame.genesis", machines)
		entry = machines["gottlieb.genesis.1986"]
		self.assertEqual(entry["coverage_status"], "partial")
		self.assertEqual(entry["completion_score"], 69)
		self.assertEqual(entry["definition"], "machines/partial/gottlieb/genesis-1986.json")

	def test_curator_check_deterministic(self) -> None:
		env = os.environ.copy()
		env["PYTHONPATH"] = str(ROOT / "src")
		env["PYTHONDONTWRITEBYTECODE"] = "1"
		res = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools/curate_genesis.py"), "--check"],
			cwd=str(ROOT),
			env=env,
			capture_output=True,
			text=True,
		)
		self.assertEqual(res.returncode, 0, msg=res.stderr + res.stdout)

	def test_external_evidence_and_runtime_traces_when_configured(self) -> None:
		if not os.environ.get("PINMAME_VPX_SOURCES_ROOT") and not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("Optional external evidence roots not configured")
		curate_genesis.verify_external(self.audit)
		working_root = resolve_working_root(ROOT)
		sources = {s["id"]: s for s in self.definition["sources"]}
		for src_id, trace_name, scen_rel in (
			("runtime.genesis-service-sweep", "genesis-service-sweep.json", "tools/harness-scenarios/gts80/genesis-1986/genesis-service-sweep.json"),
			("runtime.genesis-gameplay-probe", "genesis-gameplay-probe.json", "tools/harness-scenarios/gts80/genesis-1986/genesis-gameplay-probe.json"),
		):
			trace_path = working_root / "runtime-evidence" / "gottlieb.genesis.1986" / trace_name
			self.assertTrue(trace_path.is_file(), msg=f"Missing trace: {trace_path}")
			self.assertEqual(sha256(trace_path), sources[src_id]["sha256"])
			trace = load_json(trace_path)
			self.assertEqual(trace["scenario"]["sha256"], sha256(ROOT / scen_rel))


if __name__ == "__main__":
	unittest.main()

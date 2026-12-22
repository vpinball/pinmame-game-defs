"""Regression tests for the Bally The Party Zone (1991) partial definition."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import load_json
import curate_party_zone as curator

DEFINITION = ROOT / curator.DEFINITION_PATH
KNOWLEDGE = ROOT / curator.KNOWLEDGE_PATH
SPATIAL_JSON = ROOT / curator.SPATIAL_JSON_PATH
SPATIAL_MD = ROOT / curator.SPATIAL_MD_PATH
GEOMETRY_SEED = ROOT / curator.GEOMETRY_SEED_PATH


class PartyZoneDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION)
		cls.catalog = load_json(ROOT / "catalog/pinmame.json")
		cls.spatial = load_json(SPATIAL_JSON)
		cls.geometry = load_json(GEOMETRY_SEED)

	def test_curator_check_is_deterministic(self) -> None:
		completed = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools/curate_party_zone.py"), "--check"],
			cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, completed.returncode, completed.stderr or completed.stdout)

	def test_identity_drivers_and_catalog(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.the-party-zone.1991", "The Party Zone", "Bally", 1991, "20004", 1764, "G5oBw-ML3Kw"), (
			machine["id"], machine["name"], machine["manufacturer"], machine["year"],
			machine["model_number"], machine["ipdb_id"], machine["opdb_id"],
		))
		self.assertEqual({"platform": "pinmame.wpc-fliptronic", "hardware_generation": "0x8", "inversion_applied_by_emulator": True}, self.definition["controller"])
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		expected = {"pz_d1", "pz_d2", "pz_d3", "pz_f4", "pz_f4pfx", "pz_f5", "pz_l1", "pz_l2", "pz_l3"}
		self.assertEqual(expected, set(drivers))
		self.assertNotIn("clone_of", drivers["pz_f4"])
		self.assertEqual("identical", drivers["pz_f4"]["physical_compatibility"])
		for did in ("pz_l1", "pz_l2", "pz_l3", "pz_d1", "pz_d2", "pz_d3"):
			self.assertEqual("different", drivers[did]["physical_compatibility"])
		for did in ("pz_f4", "pz_f4pfx", "pz_f5"):
			self.assertEqual("identical", drivers[did]["physical_compatibility"])
		mapped = {d["id"]: d["machine_id"] for d in self.catalog["drivers"] if d["id"] in expected}
		self.assertEqual({did: curator.MACHINE_ID for did in expected}, mapped)
		self.assertFalse((ROOT / "machines/stubs/pz_f4.json").exists())

	def test_coverage_is_fail_closed_partial(self) -> None:
		cov = self.definition["coverage"]
		self.assertEqual("partial", cov["status"])
		self.assertEqual(["driver_mapping", "spatial_placement", "variant_differences"], cov["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertTrue(KNOWLEDGE.is_file())
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_full_address_enumeration(self) -> None:
		sw = {d["binding"]["device"]: d for d in self.definition["inputs"] if d["binding"]["group"] == curator.SWITCH}
		dips = {d["binding"]["device"]: d for d in self.definition["inputs"] if d["binding"]["group"] == curator.DIP}
		coils = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.COIL}
		lamps = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.LAMP}
		gis = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.GI}
		expected_sw = set(range(1, 9)) | {c * 10 + r for c in range(1, 9) for r in range(1, 9)} | set(range(111, 119))
		self.assertEqual(expected_sw, set(sw))
		self.assertEqual(set(range(1, 9)), set(dips))
		self.assertEqual(set(range(1, 51)), set(coils))
		self.assertEqual({c * 10 + r for c in range(1, 9) for r in range(1, 9)}, set(lamps))
		self.assertEqual(set(range(0, 5)), set(gis))

	def test_settled_manual_discrepancies_and_polarity(self) -> None:
		sw = {d["binding"]["device"]: d for d in self.definition["inputs"] if d["binding"]["group"] == curator.SWITCH}
		lamps = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.LAMP}
		gis = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.GI}
		coils = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == curator.COIL}
		# G.I. 0 is Red Playfield (Brown, Q18), G.I. 1 is Left Playfield (Orange, Q10)
		self.assertEqual("Red Playfield G.I.", gis[0]["label"])
		self.assertEqual("Brown", gis[0]["wiring"]["drive_wire"])
		self.assertEqual("Left Playfield G.I.", gis[1]["label"])
		self.assertEqual("Orange", gis[1]["wiring"]["drive_wire"])
		self.assertEqual("Right Playfield G.I.", gis[2]["label"])
		self.assertEqual("not_applicable", gis[3]["spatial"]["status"])
		self.assertEqual("not_applicable", gis[4]["spatial"]["status"])
		# Lamps 65-68 are Bonus 2X..8X (not 5X..20X)
		self.assertEqual(["Bonus 2X", "Bonus 4X", "Bonus 6X", "Bonus 8X"], [lamps[a]["label"] for a in (65, 66, 67, 68)])
		self.assertEqual("unused", lamps[87]["availability"])
		self.assertEqual("unused", lamps[88]["availability"])
		# Slingshot switches 73-74
		self.assertEqual("Left Sling", sw[73]["label"])
		self.assertEqual("Right Sling", sw[74]["label"])
		# Head optos 51-53
		for a in (51, 52, 53):
			self.assertEqual("opto", sw[a]["physical"]["switch_type"])
			self.assertFalse(sw[a]["normally_closed"])
		# Always Closed 24
		self.assertTrue(sw[24]["constant_active"])
		self.assertTrue(sw[24]["normally_closed"])
		# Fliptronic lower EOS 111/113 are normally_closed=True (invSw[11]=0x05 cancels WPC_FLIPPERS complement; manual p. 2.16 note 2)
		for a in (111, 113):
			self.assertTrue(sw[a]["normally_closed"])
		for a in (45, 46, 47, 48):
			self.assertNotIn("wiring", coils[a])
		self.assertEqual("not_applicable", coils[24]["spatial"]["status"])
		self.assertNotIn("part_number", coils[24]["physical"])
		self.assertNotIn("quantity", coils[24]["physical"])
		# Fliptronic upper flippers unfitted
		for a in (115, 116, 117, 118):
			self.assertEqual("unused", sw[a]["availability"])
		for a in (33, 34, 35, 36):
			self.assertEqual("unused", coils[a]["availability"])
		# Head motor lines 23/24 on A-14768
		self.assertEqual("A-14768", coils[23]["physical"]["assembly_part_number"])
		self.assertEqual("A-14768", coils[24]["physical"]["assembly_part_number"])
		self.assertEqual("motor", coils[23]["kind"])
		self.assertEqual("control_signal", coils[24]["kind"])

	def test_spatial_counts_and_blockers(self) -> None:
		c = self.spatial["counts"]
		self.assertEqual(43, c["switches_placed"])
		self.assertEqual(20, c["solenoids_and_flashers_placed"])
		self.assertEqual(3, c["lamps_placed"])
		self.assertEqual(22, c["gi_bulbs_placed"])
		self.assertEqual(88, c["total_playfield_placements"])
		self.assertEqual(55, c["insert_overlays_not_published"])
		self.assertEqual("keep_partial", self.spatial["promotion_decision"])
		self.assertTrue(SPATIAL_MD.is_file())

	def test_mechanisms_and_displays(self) -> None:
		mechs = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertIn("mech.captain-b-zarr-head", mechs)
		positions = {p["id"]: p for p in mechs["mech.captain-b-zarr-head"]["positions"]}
		self.assertEqual(7, len(positions))
		self.assertEqual(["switch.head-opto-1", "switch.head-opto-2"], positions["pos.right-0"]["sensors"])
		self.assertEqual([], positions["pos.front-3"]["sensors"])
		self.assertEqual(["switch.head-opto-2"], positions["pos.left-6"]["sensors"])
		self.assertEqual(10, len(mechs))
		self.assertEqual(1, len(self.definition["displays"]))
		self.assertEqual((128, 32, "dmd"), (
			self.definition["displays"][0]["width"],
			self.definition["displays"][0]["height"],
			self.definition["displays"][0]["kind"],
		))

	def test_external_evidence_when_configured(self) -> None:
		if not any(os.environ.get(k) for k in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
			self.skipTest("no external evidence roots configured")
		curator.verify_external_evidence(ROOT)


if __name__ == "__main__":
	unittest.main()

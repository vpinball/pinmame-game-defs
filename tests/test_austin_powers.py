"""Tests for the Stern Austin Powers (2001) machine definition and curator."""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
import curate_austin_powers as curator  # noqa: E402


class AustinPowersTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.PARTIAL_PATH)
		cls.catalog = load_json(ROOT / "catalog/pinmame.json")
		cls.spatial_report = load_json(curator.SPATIAL_REPORT_PATH)

	def test_identity_and_variants(self) -> None:
		m = self.definition["machine"]
		self.assertEqual(m["id"], "stern.austin-powers.2001")
		self.assertEqual(m["manufacturer"], "Stern")
		self.assertEqual(m["year"], 2001)
		self.assertEqual(m["model_number"], "74")
		self.assertEqual(m["ipdb_id"], 4504)
		self.assertEqual(m["opdb_id"], "G43BW-M3dKV")
		self.assertEqual(self.definition["controller"]["platform"], "pinmame.whitestar")
		self.assertFalse(curator.AUTHOR_READY_PATH.exists())
		self.assertFalse((ROOT / "machines/stubs/stern/austin-powers-2001.json").exists())

		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), set(curator.DRIVER_IDS))
		for d in drivers.values():
			self.assertEqual(d["physical_compatibility"], "identical")

	def test_complete_address_enumeration(self) -> None:
		sw_addrs = {d["binding"]["device"] for d in self.definition["inputs"] if d["binding"]["group"] == "pinmame.input.switch"}
		self.assertEqual(sw_addrs, set(range(-3, 1)) | set(range(1, 65)) | set(range(81, 89)))
		dip_addrs = {d["binding"]["device"] for d in self.definition["inputs"] if d["binding"]["group"] == "pinmame.input.dip"}
		self.assertEqual(dip_addrs, set(range(1, 9)))
		sol_addrs = {d["binding"]["device"] for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		self.assertEqual(sol_addrs, set(range(1, 51)))
		lamp_addrs = {d["binding"]["device"] for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.lamp"}
		self.assertEqual(lamp_addrs, set(range(1, 81)))
		gi_addrs = {d["binding"]["device"] for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.gi"}
		self.assertEqual(gi_addrs, {0})

	def test_polarity_and_uk_aux_mapping(self) -> None:
		by_sw = {d["binding"]["device"]: d for d in self.definition["inputs"] if d["binding"]["group"] == "pinmame.input.switch"}
		for nc_sw in (-3, 81, 83):
			self.assertTrue(by_sw[nc_sw]["normally_closed"], f"switch {nc_sw} must be normally_closed")
		for opto_sw in (14, 15, 34, 35):
			self.assertFalse(by_sw[opto_sw]["normally_closed"], f"opto {opto_sw} must rest open")
		for init_sw in (11, 12, 13, 14, 23, 43):
			self.assertTrue(by_sw[init_sw].get("initial_active"))

		by_sol = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		self.assertEqual(by_sol[33]["provenance"]["status"], "conflicted")
		self.assertEqual(by_sol[34]["provenance"]["status"], "validated")
		self.assertEqual(by_sol[35]["provenance"]["status"], "conflicted")
		for aux in (33, 34, 35):
			self.assertEqual(by_sol[aux]["availability"], "optional")
			self.assertNotIn("spatial", by_sol[aux])
		self.assertEqual(by_sol[46]["id"], "device.q16-right-flipper")
		self.assertEqual(by_sol[48]["id"], "device.q15-left-flipper")
		self.assertEqual(by_sol[15]["availability"], "used")
		self.assertEqual(by_sol[24]["availability"], "optional")

	def test_spatial_blockers_and_partial_gate(self) -> None:
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["spatial_placement", "unresolved_conflicts"])
		self.assertEqual([c["id"] for c in self.definition["conflicts"]], ["conflict.uk-aux-posts-33-35-pinout"])

		by_lamp = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.lamp"}
		self.assertEqual(by_lamp[53]["spatial"]["status"], "not_applicable")
		self.assertNotIn("spatial", by_lamp[54])
		self.assertEqual(by_lamp[54]["physical"]["quantity"], 2)

		by_sol = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		for withheld in (5, 27, 31):
			self.assertNotIn("spatial", by_sol[withheld])
		self.assertEqual(by_sol[31]["physical"]["quantity"], 2)

		gi = next(d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.gi")
		self.assertEqual(gi["physical"]["quantity"], 49)
		self.assertNotIn("spatial", gi)

	def test_schema_validation_and_catalog(self) -> None:
		errors = validate_machine(self.definition, ROOT)
		self.assertEqual(errors, [])

		cat_machine = next(m for m in self.catalog["machines"] if m["id"] == "stern.austin-powers.2001")
		self.assertEqual(cat_machine["completion_score"], 88)
		self.assertEqual(cat_machine["coverage_status"], "partial")
		mapped = sorted(d["id"] for d in self.catalog["drivers"] if d["machine_id"] == "stern.austin-powers.2001")
		self.assertEqual(mapped, list(curator.DRIVER_IDS))

	def test_curator_check_and_excerpts(self) -> None:
		res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/curate_austin_powers.py"), "--check"], capture_output=True, text=True)
		self.assertEqual(res.returncode, 0, res.stderr or res.stdout)
		for src in self.definition["sources"]:
			for ex in src.get("excerpts", []):
				p = ROOT / ex["path"]
				self.assertTrue(p.is_file(), f"Missing excerpt {p}")
				self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), ex["sha256"])
				if "image" in ex:
					ip = ROOT / ex["image"]
					self.assertTrue(ip.is_file(), f"Missing excerpt image {ip}")
					self.assertEqual(hashlib.sha256(ip.read_bytes()).hexdigest(), ex["image_sha256"])

	def test_runtime_observations_support_causal_claims(self) -> None:
		ev = load_json(ROOT / curator.RUNTIME_EVIDENCE_PATH)
		obs = ev["runtime"]["observations"]["named_action_observations"]
		self.assertGreaterEqual(len(obs), 150)
		by_label = {o["label"]: o for o in obs}

		# Stacking opto 15 active-high proof
		self.assertEqual(by_label["austin-stacking-opto: public 15 raised to 1 in attract mode"]["active_solenoid_addresses"], [1])
		self.assertEqual(by_label["austin-stacking-opto: public 15 lowered back to 0"]["active_solenoid_addresses"], [2])
		self.assertEqual(by_label["austin-stacking-opto: public 15 raised to 1 a second time"]["active_solenoid_addresses"], [1, 2])

		# Gameplay causal proofs
		self.assertIn(1, by_label["austin-gameplay: Start button (public 54)"]["active_solenoid_addresses"])
		self.assertIn(15, by_label["austin-gameplay: Start button (public 54)"]["active_solenoid_addresses"])
		self.assertEqual(by_label["austin-gameplay: Left Bumper switch 49"]["active_solenoid_addresses"], [9, 31])
		self.assertEqual(by_label["austin-gameplay: Right Bumper switch 50"]["active_solenoid_addresses"], [10, 31])
		self.assertEqual(by_label["austin-gameplay: Bottom Bumper switch 51"]["active_solenoid_addresses"], [11, 31])
		self.assertEqual(by_label["austin-gameplay: Left Slingshot switch 59"]["active_solenoid_addresses"], [17])
		self.assertEqual(by_label["austin-gameplay: Right Slingshot switch 62"]["active_solenoid_addresses"], [18])
		self.assertEqual(by_label["austin-gameplay: ball enters Toilet saucer switch 21"]["active_solenoid_addresses"], [32])
		self.assertEqual(by_label["austin-gameplay: ball ejected from Toilet saucer switch 21"]["active_solenoid_addresses"], [8, 32])
		self.assertEqual(by_label["austin-gameplay: Center Ramp Opto switch 35"]["active_solenoid_addresses"], [5, 14, 20])
		self.assertEqual(by_label["austin-gameplay: Left Flipper Button switch 84"]["active_solenoid_addresses"], [47, 48])
		self.assertEqual(by_label["austin-gameplay: Right Flipper Button switch 82"]["active_solenoid_addresses"], [45, 46])

		# Single coil test sequential 1..32 coverage
		fired = set()
		for o in obs:
			if o["label"].startswith("austin-single-coil-test:") and "fired" in o["label"]:
				fired.update(o["active_solenoid_addresses"])
		expected_main = set(range(1, 15)) | set(range(17, 33)) | {45, 46, 47, 48}
		self.assertTrue(expected_main.issubset(fired))

	def test_external_evidence_when_configured(self) -> None:
		vpx_root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if vpx_root:
			base = Path(vpx_root) / "stern/austin-powers-2001"
			vpx_file = base / curator.TABLE_NAME
			self.assertTrue(vpx_file.is_file(), f"Missing retained VPX {vpx_file}")
			self.assertEqual(hashlib.sha256(vpx_file.read_bytes()).hexdigest(), curator.TABLE_SHA256)
			obj_file = base / "Austin Powers (Stern 2001) 1.01_obj" / "Austin Powers (Stern 2001) 1.01.obj"
			self.assertTrue(obj_file.is_file(), f"Missing world OBJ {obj_file}")
			self.assertEqual(hashlib.sha256(obj_file.read_bytes()).hexdigest(), curator.WORLD_OBJ_SHA256)
			extracted = base / "Austin Powers (Stern 2001) 1.01"
			res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/build_external_evidence_manifest.py"), "--game", "stern.austin-powers.2001", "--check", str(extracted)], capture_output=True, text=True)
			self.assertEqual(res.returncode, 0, res.stderr or res.stdout)
			mf = load_json(extracted / "manifest.json")
			self.assertEqual(len(mf["files"]), curator.EXTRACTION_FILE_COUNT)
			self.assertEqual(sum(int(f["size"]) for f in mf["files"]), curator.EXTRACTION_TOTAL_BYTES)
			self.assertEqual(hashlib.sha256((extracted / "manifest.json").read_bytes()).hexdigest(), curator.EXTRACTION_MANIFEST_SHA256)
			seed_res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/austin_spatial_seed.py"), "--extracted", str(extracted), "--vpx", str(vpx_file), "--obj", str(obj_file), "--check"], capture_output=True, text=True)
			self.assertEqual(seed_res.returncode, 0, seed_res.stderr or seed_res.stdout)
		manuals_root = os.environ.get("PINMAME_MANUALS_ROOT")
		if manuals_root:
			pdf_file = Path(manuals_root) / "by-machine/stern.austin-powers.2001/ipdb-4504" / curator.MANUAL_NAME
			self.assertTrue(pdf_file.is_file(), f"Missing retained manual {pdf_file}")
			self.assertEqual(hashlib.sha256(pdf_file.read_bytes()).hexdigest(), curator.MANUAL_SHA256)
		runtime_root = os.environ.get("PINMAME_RUNTIME_EVIDENCE_ROOT")
		if not runtime_root and os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			candidate = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]).parent / "runtime-evidence"
			if candidate.is_dir():
				runtime_root = str(candidate)
		if runtime_root:
			rt_res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/austin_runtime_evidence.py"), "--runtime-root", runtime_root, "--check"], capture_output=True, text=True)
			self.assertEqual(rt_res.returncode, 0, rt_res.stderr or rt_res.stdout)


if __name__ == "__main__":
	unittest.main()

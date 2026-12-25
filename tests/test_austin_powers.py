"""Tests for the Stern Austin Powers (2001) machine definition and curator."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402
import austin_powers_register as register  # noqa: E402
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
		# The CPU ROM starts bit 0 from the left cabinet button and bit 2 from the right one; the published IDs moved with the parts.
		for aux, identifier, pin in (
			(33, "device.aux1-uk-left-up-down-post", "J3-P9"), (34, "device.aux2-uk-center-up-down-post", "J3-P10"), (35, "device.aux3-uk-right-up-down-post", "J3-P11"),
		):
			self.assertEqual(by_sol[aux]["id"], identifier)
			self.assertEqual(by_sol[aux]["wiring"]["control_connection"], pin)
			self.assertEqual(by_sol[aux]["availability"], "optional")
			self.assertEqual(by_sol[aux]["provenance"]["status"], "validated")
			self.assertIn(curator.ROM_SOURCE, by_sol[aux]["provenance"]["source_refs"])
			self.assertIn("They read a constant 1", by_sol[aux]["physical"]["notes"])
		self.assertEqual(by_sol[46]["id"], "device.q16-right-flipper")
		self.assertEqual(by_sol[48]["id"], "device.q15-left-flipper")
		self.assertEqual(by_sol[15]["availability"], "used")
		self.assertEqual(by_sol[24]["availability"], "optional")

	def test_spatial_blockers_and_partial_gate(self) -> None:
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["spatial_placement"])
		self.assertEqual(self.definition["conflicts"], [])
		devices = self.definition["inputs"] + self.definition["outputs"]
		self.assertEqual([], [d["id"] for d in devices if d["availability"] in {"used", "optional"} and "spatial" not in d])
		observed = {p["id"] for d in devices for p in d["spatial"].get("placements", []) if p["provenance"]["status"] == "observed"}
		self.assertEqual(observed, {
			"switch.43-laser-beam-home.sensor", "switch.44-laser-beam-enable.sensor", "switch.45-laser-beam-loaded.sensor", "switch.83-left-flipper-end-of-stroke.sensor",
			"device.q4-laser-beam-eject.effect", "device.q21-laser-beam-motor-relay-board.effect", "device.aux2-uk-center-up-down-post.effect",
			"lamp.54-dr-evil-spotlight-x2.emitter.1", "lamp.54-dr-evil-spotlight-x2.emitter.2", "gi.relay.emitter.37",
		})
		by_lamp = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.lamp"}
		self.assertEqual(by_lamp[53]["spatial"]["status"], "not_applicable")
		for device in devices:
			if device["binding"]["group"] in {"pinmame.output.lamp", "pinmame.output.solenoid"} and "placements" in device["spatial"] and "quantity" in device["physical"]:
				self.assertEqual(len(device["spatial"]["placements"]), device["physical"]["quantity"], device["id"])

	def test_the_record_and_the_report_hold_the_measured_places(self) -> None:
		measured = register.measure()
		self.assertEqual(json.loads(json.dumps(register.report(measured))), self.spatial_report["register"])
		self.assertEqual(register.blockers(self.definition, measured), self.spatial_report["blockers"])
		self.assertEqual([], self.spatial_report["without_placements"])
		devices = self.definition["inputs"] + self.definition["outputs"]
		placements = [p for d in devices for p in d.get("spatial", {}).get("placements", [])]
		self.assertEqual(len(placements), len({p["id"] for p in placements}))
		fresh = copy.deepcopy(self.definition)
		register.apply(fresh, measured)
		self.assertEqual(placements, [p for d in fresh["inputs"] + fresh["outputs"] for p in d.get("spatial", {}).get("placements", [])])
		for page, figure in measured["figures"]["pages"].items():
			if page != "table":
				self.assertGreaterEqual(figure["controls"], 26, page)
				self.assertLess(figure["leave_one_out_max"], 0.02, page)

	def test_the_gi_list_is_the_wiring_drawings_census(self) -> None:
		gi = next(d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.gi")
		self.assertEqual(gi["physical"]["quantity"], 49)
		names = list(register.GI.values())
		self.assertEqual({"gi-y": 14, "gi-g": 10, "gi-v": 12}, {circuit: sum(name.startswith(circuit) for name in names) for circuit in ("gi-y", "gi-g", "gi-v")})
		self.assertEqual([f"gi.relay.emitter.{number}" for number in range(1, 38)], [p["id"] for p in gi["spatial"]["placements"]])

	def test_the_uk_deflectors_are_not_the_adjustable_outlane_posts(self) -> None:
		by_sol = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		for address in (33, 35):
			notes = by_sol[address]["physical"]["notes"]
			for text in ("UK ball deflector", "not the adjustable outlane post", "No fitted deflector is on a photograph"):
				self.assertIn(text, notes)
			self.assertAlmostEqual(0.685, by_sol[address]["spatial"]["placements"][0]["y"], delta=0.01)
		self.assertLess(by_sol[33]["spatial"]["placements"][0]["x"], 0.1)
		self.assertGreater(by_sol[35]["spatial"]["placements"][0]["x"], 0.8)

	def test_changed_reads_are_refused(self) -> None:
		seed = load_json(ROOT / register.REGISTER_SEED)

		def move(page: str, read: str, axis: int, offset: float) -> dict:
			changed = copy.deepcopy(seed)
			changed["pages"][page]["reads"][read]["pixel"][axis] += offset
			return changed

		beyond = copy.deepcopy(seed)
		beyond["along"]["trough"]["parts"]["trough-1"] = 950
		letter = copy.deepcopy(seed)
		letter["pages"]["wiring"]["reads"]["gi-g1"]["note"] = "circuit letter V"
		swapped = copy.deepcopy(seed)
		reads = swapped["pages"]["wiring"]["reads"]
		reads["gi-y1"]["pixel"], reads["gi-y4"]["pixel"] = reads["gi-y4"]["pixel"], reads["gi-y1"]["pixel"]
		for name, changed in (
			("gi-y7", move("board", "gi-y7", 0, 60)), ("slot-57", move("board", "slot-57", 0, 60)), ("aux-1", move("drill", "aux-1", 0, 60)), ("trough-left", move("board", "trough-left", 0, 60)),
			("time-machine", move("map", "disc", 1, 80)), ("dome-12", move("map", "Q12", 0, 2000)), ("trough-1", beyond), ("gi-g1", letter), ("gi-y1", swapped),
		):
			with self.subTest(name), mock.patch.object(register, "load_json", side_effect=lambda path, changed=changed: changed if path.name.endswith("-register.json") else load_json(path)):
				with self.assertRaisesRegex(ValueError, name):
					register.measure()

	def test_schema_validation_and_catalog(self) -> None:
		errors = validate_machine(self.definition, ROOT)
		self.assertEqual(errors, [])

		cat_machine = next(m for m in self.catalog["machines"] if m["id"] == "stern.austin-powers.2001")
		self.assertEqual(cat_machine["completion_score"], 94)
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

		# The steps of the three UK posts change no public output
		for step in (33, 34, 35):
			fired_step = by_label[f"austin-single-coil-test: Black ENTER on RUN: coil step {step} fired"]
			self.assertEqual((fired_step["active_solenoid_addresses"], fired_step["transitioned_solenoid_addresses"]), ([], []))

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
			for name, item in load_json(ROOT / register.SPATIAL_SEED)["objects"].items():
				value = next(iter(json.loads((extracted / "gameitems" / f"{item['type']}.{name}.json").read_bytes().decode("utf-8-sig")).values()))
				if item["type"] == "Wall":
					x, y = (sum(point[axis] for point in value["drag_points"]) / len(value["drag_points"]) for axis in ("x", "y"))
				else:
					point = value.get("center") or value.get("position") or {"x": value.get("pos_x"), "y": value.get("pos_y")}
					x, y = point["x"], point["y"]
				self.assertEqual((item["x"], item["y"]), (round(x / curator.PLAYFIELD_WIDTH, 6), round(y / curator.PLAYFIELD_HEIGHT, 6)), name)
		register.verify_external()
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

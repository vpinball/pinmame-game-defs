"""Regression checks for the Bally Elektra (1981) partial definition."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import curate_elektra as curator  # noqa: E402
import elektra_runtime_summary as runtime_summary  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

DEFINITION = ROOT / "machines" / "partial" / "bally" / "elektra-1981.json"
SUMMARY = ROOT / "evidence" / "runtime" / "by35" / "elektra-1981-harness.json"

# Printed solenoid test number -> public output, as the ROM's own solenoid test pairs them.
EXPECTED_SOLENOIDS = {"01": 6, "02": 10, "03": 11, "04": 8, "05": 9, "06": 12, "07": 7, "08": 13, "09": 17, "10": 18, "11": 19}
BACKBOX_LAMPS = {9, 11, 13, 25, 27, 29, 41, 45, 57, 61, 71, 87, 103, 117, 119}
UNSETTLED_LAMPS = {47, 58, 116}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


class ElektraDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION)
		cls.inputs = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["inputs"]}
		cls.outputs = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["outputs"]}

	def switch(self, address: int) -> dict:
		return self.inputs[("pinmame.input.switch", address)]

	def solenoid(self, address: int) -> dict:
		return self.outputs[("pinmame.output.solenoid", address)]

	def lamp(self, address: int) -> dict:
		return self.outputs[("pinmame.output.lamp", address)]

	def test_curator_reproduces_the_artifacts(self) -> None:
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_elektra.py"), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.elektra.1981", 778, "1248", "GRVld-MDE3l"), (machine["id"], machine["ipdb_id"], machine["model_number"], machine["opdb_id"]))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"elektra", "elektraa"}, set(drivers))
		self.assertEqual("elektra", drivers["elektraa"]["clone_of"])
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in drivers.values()))

	def test_catalog_maps_both_drivers_here(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		mapped = {d["id"]: d["machine_id"] for d in catalog["drivers"] if d["id"] in ("elektra", "elektraa")}
		self.assertEqual({"elektra": curator.MACHINE_ID, "elektraa": curator.MACHINE_ID}, mapped)

	def test_coverage_stays_partial_with_named_blockers(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual("partial", coverage["status"])
		self.assertEqual(["output_semantics", "spatial_placement"], coverage["missing"])
		self.assertEqual([], self.definition["conflicts"])

	def test_full_address_enumeration(self) -> None:
		switches = {a for g, a in self.inputs if g == "pinmame.input.switch"}
		self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), switches)
		for address in (81, 83, 85, 86, 87, 88):
			self.assertEqual(("virtual", "unused"), (self.switch(address)["kind"], self.switch(address)["availability"]), address)
		dips = {d["binding"]["device"]: d["label"] for (g, _), d in self.inputs.items() if g == "pinmame.input.dip"}
		self.assertEqual(("Coin chute 3 credits bit 1", "Coin chute 3 credits bit 5", "Coin chute 2 credits bit 1", "Coin chute 2 credits bit 4"), (dips[9], dips[13], dips[17], dips[20]))
		self.assertEqual(set(range(1, 33)), {a for g, a in self.inputs if g == "pinmame.input.dip"})
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), {a for g, a in self.outputs if g == "pinmame.output.solenoid"})
		expected_lamps = {n for n in range(1, 128) if n % 16 != 0}
		self.assertEqual(expected_lamps, {a for g, a in self.outputs if g == "pinmame.output.lamp"})
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 17, 7), (3, 25, 7), (4, 35, 2), (5, 38, 2), (6, 44, 2)],
			[(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]])

	def test_switch_matrix(self) -> None:
		for address in range(1, 41):
			device = self.switch(address)
			self.assertEqual("used", device["availability"], address)
			self.assertFalse(device["normally_closed"], address)
		for address in range(41, 49):
			self.assertEqual(("virtual", "unused"), (self.switch(address)["kind"], self.switch(address)["availability"]))
		quantities = {2: 2, 15: 3, 16: 2, 17: 2, 21: 2, 22: 2, 23: 2, 25: 2, 26: 2, 27: 3, 28: 3, 29: 2, 30: 2, 31: 2, 32: 2, 38: 2}
		for address, quantity in quantities.items():
			self.assertEqual(quantity, self.switch(address)["physical"]["quantity"], address)
		self.assertEqual(("A4J3-2", "A4J3-13"), (self.switch(5)["wiring"]["drive_connection"], self.switch(5)["wiring"]["return_connection"]))
		self.assertIn("A4J4-8", self.switch(41)["physical"]["notes"])
		self.assertEqual("A4J2-1", self.switch(1)["wiring"]["drive_connection"])
		for address in range(33, 38):
			self.assertEqual("ASE-2911-83", self.switch(address)["physical"]["part_number"], address)
		self.assertEqual(("ASE-2911-85", "ASE-2911-87"), (self.switch(7)["physical"]["part_number"], self.switch(20)["physical"]["part_number"]))
		for address in (21, 22, 23, 29, 30, 31):
			self.assertNotIn("part_number", self.switch(address)["physical"], address)
			self.assertIn("ASE-2911-86", self.switch(address)["physical"]["notes"], address)
		self.assertIn("pulses 25 from its left spinner", self.switch(26)["physical"]["notes"])

	def test_solenoids_follow_the_rom_service_test(self) -> None:
		actual = {}
		for (group, address), device in self.outputs.items():
			if group != "pinmame.output.solenoid":
				continue
			for alias in device["aliases"]:
				if alias["namespace"] == "manual.self-test":
					actual[alias["value"]] = address
		self.assertEqual(EXPECTED_SOLENOIDS, actual)
		summary_pairs = {int(k): v for k, v in runtime_summary.EXPECTED_PAIRS.items()}
		self.assertEqual({int(k): v for k, v in EXPECTED_SOLENOIDS.items()}, summary_pairs)
		for address in (1, 2, 3, 4, 5, 14, 15):
			self.assertEqual(("virtual", "unused"), (self.solenoid(address)["kind"], self.solenoid(address)["availability"]))
		self.assertEqual("control_signal", self.solenoid(20)["kind"])
		self.assertEqual("relay", self.solenoid(19)["kind"])
		self.assertEqual(("Q15", "A3J4-8", "A3J3-5"), tuple(self.solenoid(19)["wiring"][k] for k in ("driver_transistor", "control_connection", "power_connection")))
		# W-1183-37c: knocker Q3 on A3J2-5, outhole kicker Q4 on A3J1-5, gate Q17 on A3J5-7, lockout Q19 on A3J2-8.
		drivers = {address: (self.solenoid(address)["wiring"]["driver_transistor"], self.solenoid(address)["wiring"]["drive_connection"]) for address in (6, 7, 8, 9, 10, 11, 12, 13, 17, 18)}
		self.assertEqual({6: ("Q3", "A3J2-5"), 7: ("Q4", "A3J1-5"), 8: ("Q8", "A3J5-10"), 9: ("Q13", "A3J5-12"), 10: ("Q14", "A3J5-11"), 11: ("Q9", "A3J5-9"), 12: ("Q10", "A3J5-15"), 13: ("Q12", "A3J5-13"), 17: ("Q17", "A3J5-7"), 18: ("Q19", "A3J2-8")}, drivers)
		for address in (63, 118):
			self.assertEqual("AS-2518-68", self.lamp(address)["physical"]["assembly_part_number"])
		self.assertEqual(("button", "E-658-1"), (self.switch(-5)["physical"]["switch_type"], self.switch(-5)["physical"]["part_number"]))
		for address in (46, 48):
			self.assertEqual(3, self.solenoid(address)["physical"]["quantity"])
			self.assertEqual(3, len(self.solenoid(address)["spatial"]["placements"]))

	def test_lamp_dispositions(self) -> None:
		for address in (72, 88, 104, 120):
			self.assertEqual(("virtual", "unused"), (self.lamp(address)["kind"], self.lamp(address)["availability"]))
		for address in UNSETTLED_LAMPS:
			self.assertEqual("unknown", self.lamp(address)["availability"], address)
		aliases = {n for base in (65, 81, 97, 113) for n in range(base + 8, base + 15)}
		for address in aliases:
			lamp = self.lamp(address)
			self.assertEqual(("virtual", "unknown", "candidate"), (lamp["kind"], lamp["availability"], lamp["provenance"]["status"]), address)
			self.assertEqual("no_physical_device", lamp["spatial"]["reason"], address)
		scrs = {1: "Q14", 26: "Q17", 40: "Q20", 43: "Q40", 47: "Q31", 58: "Q46", 60: "Q53", 63: "Q45"}
		for address, scr in scrs.items():
			self.assertEqual(scr, self.lamp(address)["wiring"]["driver_transistor"], address)
		for address in [n for n in range(1, 64) if n % 16 != 0 and n not in (47, 58, 63)]:
			self.assertEqual("A5 lamp driver AS-2518-23", self.lamp(address)["wiring"]["board"], address)
			self.assertIn("driver_transistor", self.lamp(address)["wiring"], address)
		self.assertIn("A5J2-3", self.lamp(60)["physical"]["notes"])
		self.assertEqual(("E-146-795", "AS-2518-66"), (self.lamp(102)["physical"]["part_number"], self.lamp(102)["physical"]["assembly_part_number"]))
		self.assertEqual(("gi", "gi", "relay"), (self.lamp(63)["kind"], self.lamp(118)["kind"], self.lamp(102)["kind"]))
		backbox = {a for (g, a), d in self.outputs.items() if g == "pinmame.output.lamp" and d.get("spatial", {}).get("reason") == "cabinet_or_service"}
		self.assertEqual(BACKBOX_LAMPS, backbox)
		for address in (9, 25, 41, 57, 71, 87, 103, 119):
			self.assertEqual(2, self.lamp(address)["physical"]["quantity"], address)
		self.assertEqual(("A9J3-7", "Q20", "82"), tuple(self.lamp(102)["wiring"][k] for k in ("drive_connection", "driver_transistor", "drive_wire")))
		self.assertEqual("96", self.lamp(62)["wiring"]["drive_wire"])

	def test_relationships_and_mechanisms(self) -> None:
		pairs = {(r["source"], r["destination"], r["kind"]) for r in self.definition["relationships"]}
		self.assertEqual({("solenoid.19", "solenoid.46", "relay_gated"), ("solenoid.19", "solenoid.48", "relay_gated")}, pairs)
		ids = {d["id"] for d in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), ids, mechanism["id"])

	def test_placements_are_observed_and_normalized(self) -> None:
		seed = load(curator.SPATIAL_SEED)
		width = seed["bounds"]["right"] - seed["bounds"]["left"]
		height = seed["bounds"]["bottom"] - seed["bounds"]["top"]
		drain_x, drain_y = seed["objects"]["Kicker.Drain"]
		placement = self.switch(1)["spatial"]["placements"][0]
		self.assertAlmostEqual(drain_x / width, placement["x"], places=6)
		self.assertAlmostEqual(drain_y / height, placement["y"], places=6)
		release_x, release_y = seed["objects"]["Kicker.BallRelease"]
		placement = self.solenoid(7)["spatial"]["placements"][0]
		self.assertEqual((round(release_x / width, 6), round(release_y / height, 6)), (placement["x"], placement["y"]))
		for address in (8, 9, 10, 11, 13):
			self.assertIn("assembly_part_number", self.solenoid(address)["physical"], address)
		ids = []
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device.get("spatial")
			if spatial and spatial["status"] != "not_applicable":
				self.assertEqual("observed", spatial["status"], device["id"])
				ids += [p["id"] for p in spatial["placements"]]
		self.assertEqual(len(ids), len(set(ids)))
		for address in (2, 15):
			self.assertNotIn("spatial", self.switch(address))
		# Switch 32: one placement per slingshot edge of the retained wall, not the wall's mean.
		rebounds = self.switch(32)["spatial"]["placements"]
		self.assertEqual(2, len(rebounds))
		for placement, (x, y) in zip(rebounds, ((364.75, 468.86249), (500.86859, 496.33664))):
			self.assertAlmostEqual(x / width, placement["x"], places=5)
			self.assertAlmostEqual(y / height, placement["y"], places=5)
		placed_lamps = set()
		for device in self.definition["outputs"]:
			if device["binding"]["group"] == "pinmame.output.lamp" and device.get("spatial", {}).get("status") == "observed":
				self.assertNotIn("quantity", device.get("physical", {}), device["id"])
				placed_lamps.add(device["binding"]["device"])
		self.assertEqual({7, 23, 39}, placed_lamps)
		for name in ("Light.L7", "Light.L23", "Light.L39"):
			self.assertTrue(seed["lights"][name]["show_bulb_mesh"], name)
		report = load(curator.REPORT_JSON)
		overlays = {o["device"] for o in report["insert_overlays"]}
		self.assertEqual(["Light.L53", "Light.L53a"], [o["object"] for o in report["insert_overlays"] if o["device"] == "lamp.53"])
		self.assertEqual({f"lamp.{n}" for n in curator.LAMP_OBJECTS} - {"lamp.7", "lamp.23", "lamp.39"}, overlays)
		for overlay in report["insert_overlays"]:
			self.assertFalse(seed["lights"][overlay["object"]]["show_bulb_mesh"], overlay["object"])
			self.assertIn(overlay["device"], report["unplaced_physical_devices"])
		for address in (51, 63, 102, 118):
			self.assertNotIn("spatial", self.lamp(address))

	def test_sources_and_excerpts(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		script = sources[curator.SCRIPT]
		self.assertTrue(script["known_working"])
		self.assertEqual("d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627", script["sha256"])
		self.assertIn("/blob/15d112648a1b94b9f59eb8b3c335d57283653c50/Elektra%20%28Bally%201981%29", script["uri"])
		self.assertEqual(file_sha256(SUMMARY), sources[curator.RUNTIME]["sha256"])
		for source in sources.values():
			for excerpt in source.get("excerpts", []):
				self.assertEqual(file_sha256(ROOT / excerpt["path"]), excerpt["sha256"], excerpt["path"])

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional VPX evidence root not configured")
	def test_spatial_seed_matches_the_retained_table(self) -> None:
		base = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally" / "elektra-1981" / "local-2020"
		self.assertEqual(curator.TABLE_SHA256, file_sha256(base / "Elektra (Bally 1981).vpx"))
		self.assertEqual(curator.TABLE_SCRIPT_SHA256, file_sha256(base / "Elektra (Bally 1981).vbs"))
		self.assertEqual(curator.DIRECTB2S_SHA256, file_sha256(base / "Elektra (Bally 1981).directb2s"))
		extraction = base / "extract" / "table"
		self.assertEqual(curator.TABLE_SCRIPT_SHA256, file_sha256(extraction / "script.vbs"))
		# check_manifest rebuilds the manifest from every file under the extraction and compares bytes.
		self.assertEqual(load(curator.SPATIAL_SEED)["extraction_manifest_sha256"], check_manifest(extraction, "elektra"))
		files = load(extraction / "manifest.json")["files"]
		self.assertEqual((curator.EXTRACTION_FILES, curator.EXTRACTION_BYTES), (len(files), sum(f["size"] for f in files)))
		self.assertEqual(curator.render_json(curator.seed_from_extraction(extraction)), curator.SPATIAL_SEED.read_bytes())

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
	def test_retained_manual_matches_its_source_record(self) -> None:
		manual = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine" / curator.MACHINE_ID / "ipdb" / curator.MANUAL_FILE
		source = {s["id"]: s for s in self.definition["sources"]}[curator.MANUAL]
		self.assertEqual(source["sha256"], file_sha256(manual))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
	def test_runtime_summary_matches_the_retained_runs(self) -> None:
		runs = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "elektra-1981" / "harness"
		self.assertEqual(load(SUMMARY)["source"]["sha256"], check_manifest(runs, "elektra"))
		self.assertEqual(runtime_summary.render(runtime_summary.build(runs)).encode("utf-8"), SUMMARY.read_bytes())


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_twenty_four as curator  # noqa: E402
import twenty_four_devices as dev  # noqa: E402
import twenty_four_register as register  # noqa: E402
import twenty_four_runtime as runtime  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

MACHINE_ID = "stern.twenty-four.2009"
UNUSED_MATRIX = {12, 17, 35, 36, 37, 38, 42, 47, 49, 50, 51, 52, 53, 59, 63, 64}


def summary(name: str) -> dict:
	return load_json(ROOT / "evidence/runtime/sam" / name)["runtime"]


class TwentyFourTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.DEFINITION_PATH)
		cls.measured = register.measure()
		cls.switches = {item["binding"]["device"]: item for item in cls.definition["inputs"] if item["binding"]["group"] == "pinmame.input.switch"}
		cls.outputs = {(item["binding"]["group"].rsplit(".", 1)[1], item["binding"]["device"]): item for item in cls.definition["outputs"]}
		cls.mechanisms = {item["id"]: item for item in cls.definition["mechanisms"]}

	def test_artifacts_reproduce(self) -> None:
		definition = curator.build(self.measured)
		self.assertEqual(curator.DEFINITION_PATH.read_bytes(), canonical_bytes(definition))
		self.assertEqual(curator.KNOWLEDGE_PATH.read_bytes(), curator.knowledge_text(self.measured).encode("utf-8"))
		self.assertEqual(curator.AUDIT_PATH.read_bytes(), canonical_bytes(curator.audit(definition, self.measured)))

	def test_identity_and_coverage(self) -> None:
		self.assertEqual({"id": MACHINE_ID, "ipdb_id": 5419, "kind": "physical_pinball", "manufacturer": "Stern", "name": "24", "opdb_id": "GrEkZ-ML13O", "year": 2009}, self.definition["machine"])
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual("observed", coverage["dimensions"].pop("spatial_placement"))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / "machines/author-ready/stern/twenty-four-2009.json").exists())

	def test_all_four_revisions_are_one_machine(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({"twenty4_130", "twenty4_140", "twenty4_144", "twenty4_150"}, set(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("twenty4_")})
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in catalog["drivers"] if driver["id"] in drivers})

	def test_every_address_is_enumerated(self) -> None:
		self.assertEqual({*range(1, 73), *range(81, 89), *range(-7, 1)}, set(self.switches))
		self.assertEqual(UNUSED_MATRIX, {n for n in range(1, 65) if self.switches[n]["availability"] == "unused"})
		self.assertEqual({*range(1, 34), *range(51, 67)}, {n for group, n in self.outputs if group == "solenoid"})
		self.assertEqual(set(range(1, 81)), {n for group, n in self.outputs if group == "lamp"})
		self.assertEqual([9], [n for n in range(1, 81) if self.outputs["lamp", n]["availability"] == "unused"])
		self.assertEqual("used", self.outputs["gi", 0]["availability"])

	def test_names_and_wires_are_the_ones_the_rom_prints(self) -> None:
		shots = {shot["label"]: shot["interpreted_text"] for shot in summary("twenty-four-switch-test-sweep.json")["observations"]["diagnostic_snapshots"]}
		for number in range(1, 65):
			drive, back = dev.matrix_wires(number)
			name = dev.SWITCHES[number][6] if number in dev.SWITCHES else dev.ROM_UNUSED_SWITCH_NAME.format(n=number)
			text = shots[f"switch test while public {number} is held at 1"]
			self.assertIn(name, text)
			self.assertIn(drive, text)
			self.assertIn(back, text)
		readings = load_json(runtime.FRAME_READINGS_PATH)["runs"]["coil-sweep-twenty4_150"]
		for index, address in enumerate(dev.COIL_SEQUENCE, start=1):
			text = readings["Select 5: single coil test, coil 1 shown" if index == 1 else f"advance coil test {index}"]["reading"]
			self.assertIn(dev.COILS[address][3], text)
			self.assertIn(f"#{address}", text)
		self.assertEqual(28, len(dev.COIL_SEQUENCE))
		self.assertFalse(set(dev.STEPPERS) & set(dev.COIL_SEQUENCE))

	def test_contacts_follow_the_parts_pages(self) -> None:
		kinds = {n: self.switches[n]["physical"]["switch_type"] for n in self.switches}
		self.assertEqual({11, 13, 21, 22, 60, 61}, {n for n, kind in kinds.items() if kind == "opto"})
		self.assertEqual({18, 19, 20, 43, 44, 45, 48}, {n for n, item in self.switches.items() if item["physical"].get("part_number") == "180-5119-02"})
		self.assertEqual({81, 83}, {n for n, item in self.switches.items() if item.get("normally_closed")})
		self.assertEqual({18, 19, 20, 21, 48}, {n for n, item in self.switches.items() if item.get("initial_active")})
		self.assertEqual("switch.14-left-control-gate", self.switches[14]["id"])
		self.assertEqual("Left ramp made", self.switches[14]["label"])
		self.assertNotIn(self.switches[14]["id"], self.mechanisms["mechanism.control-gates"]["sensors"])

	def test_the_motor_steps_in_one_order(self) -> None:
		template = summary("twenty-four-suitcase-motor-latches.json")["command_template"]
		self.assertIn("4 movements", template)
		self.assertIn("Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25 and round again, for opening and closing alike", template)
		suitcase = self.mechanisms["mechanism.suitcase"]
		self.assertEqual({21, 23, 25, 28, 30}, {n for (group, n), item in self.outputs.items() if group == "solenoid" and item["id"] in suitcase["actuators"]})
		self.assertIn("Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25", suitcase["behavior"])
		for address, wire in ((21, "VIO-GRN"), (23, "VIO-BLK"), (25, "BLK-BRN"), (30, "BLK-BLU")):
			self.assertEqual(wire, self.outputs["solenoid", address]["wiring"]["control_wire"])
			self.assertEqual("motor", self.outputs["solenoid", address]["kind"])

	def test_gameplay_probe_supports_the_mechanisms(self) -> None:
		observations = summary("twenty-four-gameplay-probe.json")["observations"]
		fired: dict[int, list[set[int]]] = {}
		for item in observations["named_action_observations"]:
			fired.setdefault(item["input_address"], []).append(set(item["transitioned_solenoid_addresses"]))
		for switch, coils in ((30, {9, 26}), (31, {10, 26}), (32, {11, 26}), (26, {17}), (27, {18}), (46, {7}), (54, {6}), (10, {32}), (1, {12, 19}), (2, {12, 19})):
			self.assertEqual([coils] * len(fired[switch]), fired[switch], switch)
		self.assertEqual([True, True], [{12, 19} <= coils for coils in fired[3]])
		self.assertEqual([True, True], [{14, 29} <= coils for coils in fired[62]])
		self.assertEqual({4, 5, 13}, set(range(1, 33)) - set(observations["solenoid_addresses_seen"]))
		self.assertIn("did not fire Q13", self.mechanisms["mechanism.house-drop-bank"]["behavior"])

	def test_every_device_has_a_place_or_a_reason(self) -> None:
		placed = {}
		for item in [*self.definition["inputs"], *self.definition["outputs"], *self.definition["displays"]]:
			spatial = item["spatial"]
			if spatial["status"] == "not_applicable":
				self.assertIn(spatial["reason"], {"cabinet_or_service", "dip_switch", "unused", "virtual"})
				continue
			for place in spatial["placements"]:
				self.assertNotIn(place["id"], placed)
				placed[place["id"]] = place
				self.assertTrue(0 <= place["x"] <= 1 and 0 <= place["y"] <= 1)
		self.assertEqual((201, 157), (len(placed), sum(place["provenance"]["status"] == "validated" for place in placed.values())))
		report = load_json(curator.AUDIT_PATH)
		self.assertEqual({key for key, place in placed.items() if place["provenance"]["status"] != "validated"}, {row["placement"] for row in report["unresolved_geometry"]})
		self.assertEqual("pinmame-spatial-blockers", report["format"])
		general = self.outputs["gi", 0]
		self.assertEqual(general["physical"]["quantity"], len(general["spatial"]["placements"]))

	def test_a_position_needs_a_second_source_inside_its_controls(self) -> None:
		positions = self.measured["figures"]["positions"]
		self.assertEqual(56, len(positions))
		for name, item in positions.items():
			with self.subTest(name=name):
				self.assertTrue(item["enclosed"])
				self.assertTrue(item["checks"])
				self.assertTrue(all(check["offset"] <= 0.025 for check in item["checks"]))
		for name, item in self.measured["figures"]["confirmed"].items():
			with self.subTest(name=name):
				self.assertTrue(any(check["offset"] <= 0.025 for check in item["checks"]))

	def test_a_moved_table_object_is_refused(self) -> None:
		seed = load_json(ROOT / register.REGISTER_SEED)
		spatial = copy.deepcopy(load_json(ROOT / register.SPATIAL_SEED))
		name, item = next(iter(seed["confirmed"].items()))
		spatial["objects"][item["object"]][0] += 0.05
		original = register.load_json
		with mock.patch.object(register, "load_json", lambda path: spatial if str(path).endswith("spatial.json") else original(path)):
			with self.assertRaises(ValueError, msg=name):
				register.measure()

	def test_an_open_point_must_match_its_placement(self) -> None:
		with mock.patch.dict(curator.OPEN_POINTS, {("switch", 1): ("reason", "needed")}):
			with self.assertRaises(ValueError):
				curator.unresolved(self.definition)

	def test_retained_evidence(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not configured")
		self.assertTrue(curator.verify_external())
		for name, document in runtime.build_all(runtime.artifacts_root()).items():
			self.assertEqual((runtime.RUNTIME_ROOT / name).read_bytes(), runtime.document_bytes(document))

	def test_a_break_in_the_phase_order_is_refused(self) -> None:
		with tempfile.TemporaryDirectory() as folder:
			log = Path(folder) / "suitcase-latches.txt"
			log.write_bytes(b"1.00 0 10\n1.00 1 20\n1.01 0 40\n1.02 1 01\n1.03 0 10\n")
			self.assertEqual(3, runtime.latch_movements(Path(folder))[0]["steps"])
			log.write_bytes(b"1.00 0 10\n1.00 1 20\n1.01 1 01\n")
			with self.assertRaises(RuntimeError):
				runtime.latch_movements(Path(folder))


if __name__ == "__main__":
	unittest.main()

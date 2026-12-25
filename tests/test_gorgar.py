import copy
import math
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_gorgar as curator
import gorgar_spatial as spatial
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine

# Where the archive table draws the light that its script binds to each public lamp.
LIGHTS = {
	1: (0.448, 0.879), 2: (0.051, 0.784), 3: (0.847, 0.785), 4: (0.339, 0.788), 5: (0.412, 0.788), 6: (0.486, 0.788), 7: (0.56, 0.789), 8: (0.275, 0.653),
	9: (0.339, 0.636), 10: (0.363, 0.602), 11: (0.389, 0.569), 12: (0.413, 0.536), 13: (0.487, 0.536), 14: (0.511, 0.569), 15: (0.537, 0.603), 16: (0.562, 0.636),
	18: (0.625, 0.654), 19: (0.451, 0.591), 20: (0.506, 0.066), 21: (0.615, 0.074), 22: (0.725, 0.093), 23: (0.174, 0.762), 24: (0.726, 0.763), 25: (0.132, 0.561),
	26: (0.73, 0.463), 27: (0.745, 0.509), 28: (0.76, 0.555), 29: (0.176, 0.598), 30: (0.664, 0.495), 31: (0.678, 0.541), 32: (0.692, 0.588), 33: (0.257, 0.277),
	34: (0.232, 0.249), 35: (0.26, 0.222), 36: (0.273, 0.194), 37: (0.244, 0.168), 38: (0.576, 0.26), 39: (0.375, 0.285), 40: (0.521, 0.357), 41: (0.342, 0.454),
	42: (0.161, 0.294), 43: (0.301, 0.394), 44: (0.182, 0.521), 45: (0.153, 0.497), 46: (0.123, 0.472), 48: (0.765, 0.347),
}
# Player-view places of the switches, written from booklet Figure 4 and the photographs.
SWITCHES = {
	9: (0.55, 0.94), 10: (0.04, 0.71), 11: (0.10, 0.70), 12: (0.21, 0.72), 13: (0.07, 0.58), 14: (0.06, 0.53), 15: (0.08, 0.40), 16: (0.17, 0.42), 17: (0.10, 0.32),
	18: (0.09, 0.24), 19: (0.10, 0.21), 20: (0.11, 0.18), 21: (0.10, 0.21), 22: (0.06, 0.21), 23: (0.14, 0.04), 24: (0.36, 0.14), 25: (0.41, 0.09),
	26: (0.51, 0.15), 27: (0.62, 0.15), 28: (0.72, 0.15), 29: (0.91, 0.81), 30: (0.79, 0.34), 31: (0.82, 0.43), 32: (0.83, 0.48), 33: (0.85, 0.53),
	34: (0.87, 0.71), 35: (0.80, 0.70), 36: (0.69, 0.72), 37: (0.37, 0.29), 38: (0.57, 0.26), 39: (0.52, 0.36), 40: (0.50, 0.40), 41: (0.43, 0.39), 42: (0.47, 0.41), 43: (0.51, 0.43), 44: (0.47, 0.41),
}
COILS = {1: [(0.55, 0.94)], 2: [(0.08, 0.40)], 3: [(0.47, 0.41)], 4: [(0.10, 0.21)], 5: [(0.18, 0.10)], 6: [(0.08, 0.05), (0.23, 0.04)],
	17: [(0.57, 0.26)], 18: [(0.37, 0.29)], 19: [(0.52, 0.36)], 20: [(0.21, 0.72)], 21: [(0.69, 0.72)]}


class GorgarTest(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.devices = {
			(d["binding"]["group"], d["binding"]["device"]): d
			for section in ("inputs", "outputs") for d in cls.definition[section]
		}

	def test_driver_family(self):
		catalog = load_json(ROOT / "catalog/pinmame.json")
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"grgar_c1", "grgar_l1", "grgar_l1ff", "grgar_l2", "grgar_t1", "grgar_t1ff"})
		self.assertTrue(all(d.get("clone_of") == "grgar_l1" for k, d in drivers.items() if k != "grgar_l1"))
		self.assertEqual(drivers["grgar_l2"]["physical_compatibility"], "identical")
		records = [m for m in catalog["machines"] if m["id"] in {curator.MACHINE, "stub.pinmame.grgar_l1"}]
		self.assertEqual([m["id"] for m in records], [curator.MACHINE])

	def test_full_controller_inventory(self):
		profile = load_json(ROOT / "controllers/pinmame/system-6.json")
		for group in profile["groups"]:
			if not group["transports"]:
				continue  # The profile's own identities for uncontrolled illumination, which this record does not list.
			expected = {
				n for rule in group["address_rules"] for n in range(rule["minimum"], rule["maximum"] + 1)
			}
			actual = {address for group_id, address in self.devices if group_id == group["id"]}
			self.assertEqual(actual, expected, group["id"])
		self.assertEqual(
			[(d["segment_start"], d["width"]) for d in self.definition["displays"]],
			[(0, 6), (8, 6), (20, 6), (28, 6), (14, 2), (6, 2)],
		)

	def test_physical_and_emulator_contracts(self):
		solenoid = lambda address: self.devices[curator.SOLENOID, address]
		lamp = lambda address: self.devices[curator.LAMP, address]
		self.assertEqual(solenoid(5)["id"], "relay.magnet-relay")
		self.assertEqual(solenoid(6)["kind"], "flasher")
		self.assertEqual(solenoid(6)["physical"]["quantity"], 2)
		self.assertEqual(solenoid(15)["availability"], "unused")
		self.assertEqual(lamp(56)["availability"], "used")
		self.assertEqual(lamp(47)["availability"], "unused")
		self.assertIn(curator.ROM_READING, lamp(47)["provenance"]["source_refs"])
		self.assertEqual(lamp(47)["spatial"]["reason"], "unused")
		self.assertEqual(lamp(63)["physical"]["quantity"], 2)
		self.assertEqual(lamp(63)["spatial"]["reason"], "cabinet_or_service")

	def test_the_record_is_author_ready(self):
		self.assertEqual(self.definition["coverage"]["status"], "author_ready")
		self.assertEqual(self.definition["coverage"]["missing"], [])
		self.assertEqual(set(self.definition["coverage"]["dimensions"].values()), {"validated"})
		self.assertEqual(self.definition["conflicts"], [])
		self.assertEqual(validate_machine(self.definition, ROOT), [])
		self.assertFalse((ROOT / curator.PARTIAL).exists())

	def _places(self, group):
		return {address: [(p["x"], p["y"]) for p in d["spatial"]["placements"]]
			for (group_id, address), d in self.devices.items() if group_id == group and "placements" in d["spatial"]}

	def test_each_address_sits_on_its_part(self):
		lamps, switches, coils = (self._places(group) for group in (curator.LAMP, curator.SWITCH, curator.SOLENOID))
		self.assertEqual(set(lamps), set(LIGHTS) | {56})
		for address, light in LIGHTS.items():
			self.assertLess(math.dist(lamps[address][0], light), 0.007, address)
		self.assertLess(math.dist(lamps[56][0], (0.10, 0.86)), 0.01)
		self.assertEqual(set(switches), set(SWITCHES))
		for address, place in SWITCHES.items():
			self.assertLess(math.dist(switches[address][0], place), 0.0085, address)
		self.assertEqual(set(coils), set(COILS))
		for address, places in COILS.items():
			self.assertEqual(len(coils[address]), len(places), address)
			for found, place in zip(coils[address], places):
				self.assertLess(math.dist(found, place), 0.0085, address)
		self.assertEqual([p["id"] for p in self.devices[curator.SOLENOID, 6]["spatial"]["placements"]], ["placement.solenoid-6-1", "placement.solenoid-6-2"])

	def test_only_parts_of_one_assembly_share_a_place(self):
		shared = {}
		for name, group in (("switch", curator.SWITCH), ("lamp", curator.LAMP), ("coil", curator.SOLENOID)):
			for address, places in self._places(group).items():
				for place in places:
					shared.setdefault(place, set()).add((name, address))
		self.assertEqual(sorted(sorted(group) for group in shared.values() if len(group) > 1), sorted(sorted(group) for group in [
			{("switch", 9), ("coil", 1)}, {("switch", 15), ("coil", 2)}, {("switch", 12), ("coil", 20)}, {("switch", 36), ("coil", 21)},
			{("switch", 19), ("switch", 21), ("coil", 4)}, {("switch", 42), ("switch", 44), ("coil", 3)},
			{("switch", 37), ("coil", 18), ("lamp", 39)}, {("switch", 38), ("coil", 17), ("lamp", 38)}, {("switch", 39), ("coil", 19), ("lamp", 40)}]))

	def test_every_placement_is_checked_and_every_projection_disclosed(self):
		report = load_json(ROOT / curator.REPORT)
		self.assertEqual({p["status"] for p in report["placements"]}, {"validated"})
		self.assertEqual({p["placement_id"] for p in report["placements"]} - {p["placement_id"] for p in report["projections"]}, {"placement.switch-30"})
		self.assertEqual({p["placement_id"] for p in report["extrapolations"]},
			{"placement.solenoid-4", *(f"placement.switch-{n}" for n in (18, 19, 20, 21, 29, 30))})
		for row in report["placements"]:
			group = {"switch": curator.SWITCH, "lamp": curator.LAMP, "solenoid": curator.SOLENOID}[row["group"]]
			notes = self.devices[group, row["address"]].get("physical", {}).get("notes", "")
			if "projection" in row:
				self.assertIn(f"Position: {row['projection']}.", notes, row["placement_id"])
			if "extrapolation" in row:
				self.assertIn("extrapolated from photographs of two boards", notes, row["placement_id"])

	def test_a_moved_read_or_object_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["sw42"]["x"] += 0.05
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "sw42"):
				spatial.placements.positions(spatial.GAME, ROOT)
		moved = copy.deepcopy(seed)
		moved["pages"]["table-playfield"]["reads"]["eject-hole"]["pixel"][0] += 120
		with patch.object(spatial.placements, "read_seeds", return_value=(geometry, moved)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "eject-hole"):
				spatial.placements.positions(spatial.GAME, ROOT)

	def test_lamp_wire_order(self):
		for address, expected in enumerate(("BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"), 1):
			self.assertEqual(self.devices[curator.LAMP, address]["wiring"]["return_wire"], f"RED-{expected}")
		self.assertEqual(self.devices[curator.LAMP, 64]["wiring"]["drive_wire"], "YEL-GRY")
		self.assertEqual(self.devices[curator.LAMP, 64]["wiring"]["drive_connection"], "9J1-7")

	def test_gameplay_evidence(self):
		runtime = load_json(ROOT / curator.RUNTIME)
		observed = {
			int(step["label"].split()[-1]): (step["input_address"], step["transitioned_solenoid_addresses"])
			for step in runtime["runtime"]["observations"]["named_action_observations"]
		}
		self.assertEqual(observed[12], (23, [5, 6]))
		self.assertEqual(observed[14], (15, [2]))
		self.assertEqual(observed[18], (20, []))
		self.assertEqual(observed[19], (21, [4]))
		self.assertEqual(observed[26], (43, []))
		self.assertEqual(observed[27], (44, [3]))
		self.assertEqual(observed[32], (9, [1, 3, 4]))
		self.assertIn(47, runtime["runtime"]["observations"]["lamp_addresses_seen"])

	def test_generation(self):
		curator.curate(ROOT, check=True)

	def test_external_evidence(self):
		roots = [
			Path(value) if (value := os.getenv(env)) else None
			for env in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
		]
		if not any(roots):
			self.skipTest("external evidence roots are not configured")
		curator.verify_external(load_json(ROOT / curator.SEED), *roots)

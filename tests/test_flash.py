import copy
import math
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_flash as curator
import flash_runtime_evidence as runtime
import flash_spatial as spatial
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine

# Where the retained table draws the light of each matrix lamp, under the address the manual gives it.
LIGHTS = {
	2: [(0.526, 0.69)], 3: [(0.57, 0.719)], 4: [(0.57, 0.756)], 5: [(0.527, 0.786)], 6: [(0.454, 0.797)], 7: [(0.385, 0.787)], 8: [(0.341, 0.757)], 9: [(0.342, 0.72)],
	10: [(0.384, 0.691)], 12: [(0.456, 0.679)], 13: [(0.457, 0.706)], 14: [(0.312, 0.802)], 15: [(0.602, 0.802)], 16: [(0.458, 0.9)], 17: [(0.404, 0.64)], 18: [(0.457, 0.636)],
	19: [(0.511, 0.639)], 20: [(0.457, 0.743)], 21: [(0.056, 0.709)], 22: [(0.858, 0.703)], 23: [(0.123, 0.674)], 24: [(0.794, 0.67)], 25: [(0.212, 0.613)], 26: [(0.22, 0.58)],
	27: [(0.229, 0.544)], 28: [(0.238, 0.511)], 29: [(0.247, 0.477)], 30: [(0.568, 0.467)], 31: [(0.516, 0.458)], 32: [(0.467, 0.447)], 33: [(0.8, 0.502)], 34: [(0.833, 0.468)],
	35: [(0.863, 0.428)], 36: [(0.384, 0.098)], 37: [(0.489, 0.087)], 38: [(0.593, 0.074)], 39: [(0.698, 0.063)], 40: [(0.433, 0.247)], 41: [(0.646, 0.222)], 42: [(0.582, 0.323)],
	43: [(0.099, 0.266), (0.186, 0.25)], 44: [(0.844, 0.218), (0.842, 0.273)], 45: [(0.812, 0.319), (0.78, 0.364)],
}
# Player-view places of the switches and coils, written from Figure 8 of the manual and the photographs.
SWITCHES = {
	9: [(0.08, 0.15)], 10: [(0.29, 0.09)], 11: [(0.31, 0.20)], 12: [(0.38, 0.14)], 13: [(0.49, 0.13)], 14: [(0.59, 0.12)], 15: [(0.70, 0.11)], 16: [(0.77, 0.14)], 17: [(0.88, 0.17)],
	18: [(0.44, 0.24)], 19: [(0.65, 0.21)], 20: [(0.58, 0.32)], 21: [(0.84, 0.27)], 22: [(0.81, 0.32)], 23: [(0.78, 0.36)], 24: [(0.93, 0.21)], 25: [(0.87, 0.30)], 26: [(0.80, 0.39)],
	27: [(0.93, 0.32)], 28: [(0.59, 0.38)], 29: [(0.54, 0.37)], 30: [(0.48, 0.36)], 31: [(0.54, 0.37)], 32: [(0.15, 0.37)], 33: [(0.13, 0.40)], 34: [(0.11, 0.43)], 35: [(0.10, 0.46)],
	36: [(0.08, 0.49)], 37: [(0.11, 0.43)], 38: [(0.10, 0.39), (0.07, 0.45)], 39: [(0.05, 0.56)], 40: [(0.87, 0.55)], 41: [(0.19, 0.71), (0.23, 0.76)], 42: [(0.71, 0.71), (0.68, 0.76)],
	43: [(0.05, 0.76)], 44: [(0.12, 0.74)], 45: [(0.79, 0.74)], 46: [(0.86, 0.76)], 47: [(0.48, 0.98)], 48: [(0.57, 0.98)],
}
COILS = {1: [(0.57, 0.98)], 2: [(0.13, 0.40)], 3: [(0.09, 0.48)], 4: [(0.54, 0.37)], 5: [(0.93, 0.32)], 6: [(0.44, 0.58), (0.53, 0.58)],
	17: [(0.65, 0.21)], 18: [(0.44, 0.24)], 19: [(0.58, 0.32)], 20: [(0.71, 0.73)], 21: [(0.21, 0.74)]}
EXTRAPOLATED = {"placement.lamp-16", "placement.lamp-56", "placement.switch-47", "placement.switch-48", "placement.solenoid-1"}
EXTRAPOLATED_SOCKETS = {f"gi.general-illumination.socket-{n}" for n in (1, 3, 5)}


class FlashTest(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.devices = {(d["binding"]["group"], d["binding"]["device"]): d for section in ("inputs", "outputs") for d in cls.definition[section]}

	def places(self, group):
		return {address: [(p["x"], p["y"]) for p in d["spatial"]["placements"]]
			for (group_id, address), d in self.devices.items() if group_id == group and "placements" in d["spatial"]}

	def test_driver_family(self):
		catalog = load_json(ROOT / "catalog/pinmame.json")
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"flash_l1", "flash_l1ff", "flash_l2", "flash_t1", "flash_t1ff"})
		self.assertTrue(all(d.get("clone_of") == "flash_l1" for k, d in drivers.items() if k != "flash_l1"))
		self.assertEqual({k: d["physical_compatibility"] for k, d in drivers.items() if d["physical_compatibility"] != "identical"}, {"flash_l2": "compatible"})
		self.assertEqual({k for k, d in drivers.items() if "Not run here" in d["variant_notes"]}, set(drivers) - set(runtime.ROMS))
		self.assertEqual([m["id"] for m in catalog["machines"] if m["id"] in {curator.MACHINE, "stub.pinmame.flash_l1"}], [curator.MACHINE])

	def test_full_controller_inventory(self):
		profile = load_json(ROOT / "controllers/pinmame/system-6.json")
		for group in profile["groups"]:
			expected = {n for rule in group["address_rules"] for n in range(rule["minimum"], rule["maximum"] + 1)}
			self.assertEqual({address for group_id, address in self.devices if group_id == group["id"]}, expected, group["id"])
		self.assertEqual([(d["segment_start"], d["width"]) for d in self.definition["displays"]], [(0, 6), (8, 6), (20, 6), (28, 6), (14, 2), (6, 2)])

	def test_the_record_is_author_ready(self):
		self.assertEqual((self.definition["coverage"]["status"], self.definition["coverage"]["missing"]), ("author_ready", []))
		self.assertEqual(set(self.definition["coverage"]["dimensions"].values()), {"validated"})
		self.assertEqual(self.definition["conflicts"], [])
		self.assertEqual(validate_machine(self.definition, ROOT), [])
		self.assertFalse((ROOT / curator.PARTIAL).exists())

	def test_unused_addresses(self):
		unused = lambda group: {address for (group_id, address), d in self.devices.items() if group_id == group and d["availability"] == "unused"}
		self.assertEqual(unused(curator.SWITCH), {*range(49, 65), 81, 83, *range(85, 89)})
		self.assertEqual(unused(curator.LAMP), {1, 11, 46, 47, 48, 49})
		self.assertEqual(unused(curator.SOLENOID), {7, 8, 15, 22})
		self.assertEqual(unused(curator.DIP), {1, *range(9, 17), *range(20, 25)})
		for address in (11, 46, 47, 48):
			self.assertRegex(self.devices[curator.LAMP, address]["physical"]["notes"], "pulse", address)

	def test_wiring(self):
		lamp, switch, solenoid = (lambda n, group=group: self.devices[group, n]["wiring"] for group in (curator.LAMP, curator.SWITCH, curator.SOLENOID))
		self.assertEqual((lamp(2)["drive_connection"], lamp(2)["return_wire"]), ("2P5-8", "RED-BLK"))
		self.assertEqual((lamp(55)["drive_wire"], lamp(55)["drive_connection"], lamp(55)["return_connection"]), ("YEL-VIO", "2P5-1", "2P7-9"))
		self.assertEqual((switch(48)["drive_wire"], switch(48)["drive_connection"], switch(48)["return_wire"], switch(48)["return_connection"]), ("GRN-BLU", "2P2-3", "WHT-GRY", "2P3-1"))
		self.assertEqual((solenoid(6)["drive_wire"], solenoid(6)["driver_transistor"]), ("GRY-BLU", "Q25"))
		self.assertEqual({n: solenoid(n)["driver_transistor"] for n in range(17, 23)}, {17: "Q4", 18: "Q2", 19: "Q6", 20: "Q8", 21: "Q10", 22: "Q12"})
		self.assertEqual((solenoid(17)["drive_wire"], solenoid(18)["drive_wire"]), ("BLU-RED", "BLU-BRN"))

	def test_each_address_sits_on_its_part(self):
		lamps, switches, coils = (self.places(group) for group in (curator.LAMP, curator.SWITCH, curator.SOLENOID))
		self.assertLess(math.dist(lamps.pop(56)[0], (0.10, 0.90)), 0.01)
		for found, wanted, limit in ((lamps, LIGHTS, 0.0145), (switches, SWITCHES, 0.0085), (coils, COILS, 0.0085)):
			self.assertEqual(set(found), set(wanted))
			for address, places in wanted.items():
				self.assertEqual(len(found[address]), len(places), address)
				for a, b in zip(found[address], places):
					self.assertLess(math.dist(a, b), limit, address)

	def test_general_illumination(self):
		strings = {n: self.devices[curator.GI, n] for n in (1, 2, 3)}
		self.assertEqual([d["physical"]["quantity"] for d in strings.values()], [31, 33, 2])
		self.assertTrue(all("no PinMAME output switches it" in d["physical"]["notes"] and d["aliases"] == [] for d in strings.values()))
		playfield = {p["id"].rsplit(".", 1)[1]: (p["x"], p["y"]) for p in strings[1]["spatial"]["placements"]}
		self.assertEqual(set(playfield), {"outside-star", "inside-star", *(f"socket-{n}" for n in range(1, 30))})
		self.assertEqual((playfield["outside-star"], playfield["inside-star"]), tuple(self.places(curator.SWITCH)[n][0] for n in (9, 10)))
		self.assertEqual(len(set(playfield.values())), 31)
		lamps = {place for places in self.places(curator.LAMP).values() for place in places}
		self.assertGreater(min(math.dist(a, b) for a in playfield.values() for b in lamps), 0.02)

	def test_only_parts_of_one_assembly_share_a_place(self):
		shared = {}
		for name, group in (("switch", curator.SWITCH), ("lamp", curator.LAMP), ("coil", curator.SOLENOID)):
			for address, places in self.places(group).items():
				for place in places:
					shared.setdefault(place, set()).add((name, address))
		self.assertEqual(sorted(sorted(group) for group in shared.values() if len(group) > 1), sorted(sorted(group) for group in [
			{("switch", 48), ("coil", 1)}, {("switch", 27), ("coil", 5)}, {("switch", 29), ("switch", 31), ("coil", 4)}, {("switch", 34), ("switch", 37)}, {("switch", 33), ("coil", 2)},
			{("switch", 18), ("coil", 18), ("lamp", 40)}, {("switch", 19), ("coil", 17), ("lamp", 41)}, {("switch", 20), ("coil", 19), ("lamp", 42)},
			{("switch", 21), ("lamp", 44)}, {("switch", 22), ("lamp", 45)}, {("switch", 23), ("lamp", 45)}]))

	def test_every_placement_is_checked_and_disclosed(self):
		report = load_json(ROOT / curator.REPORT)
		rows = report["placements"] + report["general_illumination"]
		self.assertEqual({p["status"] for p in rows}, {"validated"})
		self.assertEqual({p["placement_id"] for p in report["placements"]}, {p["placement_id"] for p in report["projections"]})
		self.assertEqual({p["placement_id"] for p in rows if "extrapolation" in p}, EXTRAPOLATED | EXTRAPOLATED_SOCKETS)
		for row in rows:
			if "extrapolation" in row:
				self.assertLessEqual(row["extrapolation"]["disagreement"], 0.0102, row["placement_id"])
		markdown = (ROOT / curator.REPORT.with_suffix(".md")).read_text(encoding="utf-8")
		for identifier in EXTRAPOLATED | EXTRAPOLATED_SOCKETS:
			self.assertIn(f"- `{identifier}`: extrapolated from photographs of two boards", markdown)
		for row in report["placements"]:
			group = {"switch": curator.SWITCH, "lamp": curator.LAMP, "solenoid": curator.SOLENOID}[row["group"]]
			self.assertIn(f"Position: {row['projection']}.", self.devices[group, row["address"]]["physical"]["notes"], row["placement_id"])

	def test_the_table_supports_no_place_that_it_gets_wrong(self):
		for (group, address), device in ((key, self.devices[{"switch": curator.SWITCH, "lamp": curator.LAMP, "solenoid": curator.SOLENOID}[key[0]], key[1]]) for key in spatial.PLAN):
			refs = {ref for p in device["spatial"]["placements"] for ref in p["provenance"]["source_refs"]}
			self.assertEqual(spatial.SCRIPT in refs, (group, address) not in spatial.WITHOUT_SCRIPT, (group, address))

	def test_a_moved_read_or_object_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["sw29"]["x"] += 0.05
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "sw29"):
				spatial.placements.positions(spatial.GAME, ROOT)
		moved = copy.deepcopy(seed)
		name = seed["positions"]["eject"]
		moved["pages"][name["page"]]["reads"][name["read"]]["pixel"][0] += 300
		with patch.object(spatial.placements, "read_seeds", return_value=(geometry, moved)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "eject"):
				spatial.placements.positions(spatial.GAME, ROOT)

	def test_mechanisms(self):
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		ids = lambda group, *addresses: [self.devices[group, n]["id"] for n in addresses]
		self.assertEqual(mechanisms["mech.5-bank-drop-targets"]["actuators"], ids(curator.SOLENOID, 2, 3))
		self.assertEqual(mechanisms["mech.5-bank-drop-targets"]["sensors"], ids(curator.SWITCH, *range(32, 38)))
		self.assertEqual(mechanisms["mech.3-bank-drop-targets"]["sensors"], ids(curator.SWITCH, *range(28, 32)))
		self.assertEqual(mechanisms["mech.upper-right-flipper"]["actuators"], [])
		self.assertEqual({(r["source"], r["destination"]) for r in self.definition["relationships"]},
			{(*ids(curator.SWITCH, sensor), *ids(curator.SOLENOID, coil)) for coil, sensor in {17: 19, 18: 18, 19: 20, 20: 42, 21: 41}.items()})

	def test_generation(self):
		curator.curate(ROOT, check=True)

	def test_external_evidence(self):
		roots = [Path(value) if (value := os.getenv(env)) else None for env in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")]
		if not any(roots):
			self.skipTest("external evidence roots are not configured")
		curator.verify_external(load_json(ROOT / curator.SEED), *roots)


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "williams" / "johnny-mnemonic-1995.json"
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "johnny-mnemonic-1995.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "williams" / "johnny-mnemonic-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "johnny-mnemonic-1995.md"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "johnny-mnemonic-1995.json"
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"
MACHINE_ID = "williams.johnny-mnemonic.1995"
NEW_SEEDS = {
	"photo_register_seed_sha256": "johnny-mnemonic-1995-photo-register.json",
	"camera_seed_sha256": "johnny-mnemonic-1995-cameras.json",
	"underside_camera_seed_sha256": "johnny-mnemonic-1995-underside-cameras.json",
	"underside_stability_seed_sha256": "johnny-mnemonic-1995-underside-stability.json",
	"callout_seed_sha256": "johnny-mnemonic-1995-callouts.json",
}

DRIVER_IDS = {"jm_12r", "jm_12b", "jm_05r"}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
# jmGameData's inverted-switch mask as printed in src/wpc/sims/wpc/prelim/jm.c.
INVERTED_MASK = (0x00, 0x00, 0x00, 0x3F, 0x00, 0x00, 0x00, 0x78, 0x00, 0x00, 0x00, 0x00)
PRINTED_SHADED = {31, 32, 33, 34, 35, 36, 74, 75, 76, 77}


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def first_xy(device: dict) -> tuple[float, float]:
	placement = device["spatial"]["placements"][0]
	return placement["x"], placement["y"]


def mask_addresses(mask: tuple[int, ...]) -> set[int]:
	return {column * 10 + bit + 1 for column, value in enumerate(mask) for bit in range(8) if value >> bit & 1}


class JohnnyMnemonicTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gis = by_address(cls.definition, "outputs", "pinmame.output.gi")
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}
		cls.mechanisms = {mechanism["id"]: mechanism for mechanism in cls.definition["mechanisms"]}

	def test_identity_and_partial_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, "Johnny Mnemonic", "Williams", 1995), (machine["id"], machine["name"], machine["manufacturer"], machine["year"]))
		self.assertEqual((3683, "GR6W8-Mb55B", "physical_pinball"), (machine["ipdb_id"], machine["opdb_id"], machine["kind"]))
		coverage = self.definition["coverage"]
		self.assertEqual("partial", coverage["status"])
		self.assertEqual(["spatial_placement"], coverage["missing"])
		self.assertEqual("observed", coverage["dimensions"]["spatial_placement"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("pinmame.wpc-security", self.definition["controller"]["platform"])
		self.assertEqual({"path": "knowledge/williams/johnny-mnemonic-1995.md", "status": "complete"}, self.definition["knowledge"])
		self.assertFalse(AUTHOR_READY_PATH.exists())

	def test_catalog_maps_exactly_the_three_drivers_here(self) -> None:
		catalog = load_json(CATALOG_PATH)
		mapped = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == MACHINE_ID}
		self.assertEqual(DRIVER_IDS, mapped)
		compatibility = {driver["id"]: driver["physical_compatibility"] for driver in self.definition["drivers"]}
		self.assertEqual({"jm_12r": "identical", "jm_12b": "identical", "jm_05r": "compatible"}, compatibility)

	def test_the_full_input_space_is_enumerated(self) -> None:
		expected = set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119))
		self.assertEqual(expected, set(self.switches))
		self.assertEqual(set(range(1, 9)), set(self.dips))
		unused = {address for address, device in self.switches.items() if device["availability"] == "unused"}
		self.assertEqual(set(range(81, 89)) | {117}, unused)
		self.assertEqual({116, 118}, {address for address, device in self.switches.items() if device["availability"] == "optional" and address > 100})

	def test_opto_polarity_matches_the_re_derived_pinmame_mask(self) -> None:
		normalized = mask_addresses(INVERTED_MASK)
		self.assertEqual(PRINTED_SHADED, normalized)
		closed = {address for address, device in self.switches.items() if address in MATRIX_ADDRESSES and device.get("normally_closed")}
		self.assertEqual(normalized, closed)
		optos = {address for address, device in self.switches.items() if device.get("physical", {}).get("switch_type") == "opto" and address < 100}
		self.assertEqual(normalized, optos)

	def test_fliptronic_column(self) -> None:
		for address in (112, 114):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"])
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"])
		for address in (111, 113):
			self.assertEqual("leaf", self.switches[address]["physical"]["switch_type"])
			self.assertIn("must not drive it", self.switches[address]["physical"]["notes"])
		ball_in_hand = self.switches[115]
		self.assertEqual(("Ball In Hand", "used", "leaf"), (ball_in_hand["label"], ball_in_hand["availability"], ball_in_hand["physical"]["switch_type"]))
		self.assertIn("service-bulletin.williams.johnny-mnemonic.sb85", ball_in_hand["provenance"]["source_refs"])

	def test_hand_controls_are_matrix_buttons_and_the_mechanics_copy_is_disclosed(self) -> None:
		for address, source in ((67, 116), (68, 118)):
			device = self.switches[address]
			self.assertEqual("button", device["physical"]["switch_type"])
			self.assertIn(f"copies public {source} into this address", device["physical"]["notes"])
			self.assertIn(f"switch {address}", self.switches[source]["physical"]["notes"])

	def test_hand_sensors_stand_at_their_own_drive(self) -> None:
		import curate_johnny_mnemonic as curator

		expected = {12: (0.163, 0.016), 37: (0.237, 0.079), 74: (0.139, 0.022), 75: (0.139, 0.021), 76: (0.231, 0.022), 77: (0.231, 0.021)}
		self.assertEqual(expected, {address: first_xy(self.switches[address]) for address in expected})
		# The X pair shares the fixed bracket with the X home switch; the Y pair travels with the carriage.
		seed = load_json(ROOT / curator.CALLOUT_SEED_RELATIVE)
		self.assertEqual({74: "76", 75: "77", 76: "74", 77: "75"}, {address: seed["measurements"][f"switch.matrix-{address}.sensor"]["callout"] for address in (74, 75, 76, 77)})
		for address in (74, 75, 76, 77):
			self.assertIn("read as exchanged", self.switches[address]["physical"]["notes"])
		self.assertEqual(first_xy(self.solenoids[6]), first_xy(self.switches[115]))
		self.assertIn("no callout", self.switches[115]["physical"]["notes"])
		self.assertEqual({"A-20533.1"}, {self.switches[address]["physical"]["part_number"] for address in (74, 75, 76, 77)})
		self.assertEqual({"5647-12693-06"}, {self.switches[address]["physical"]["part_number"] for address in (12, 37)})

	def test_always_closed_switch(self) -> None:
		device = self.switches[24]
		self.assertEqual("constant", device["kind"])
		self.assertTrue(device["constant_active"])

	def test_the_output_space_is_enumerated_with_honest_kinds(self) -> None:
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.gis))
		kinds = {address: device["kind"] for address, device in self.solenoids.items()}
		self.assertEqual({21, 22, 23, 24}, {address for address, kind in kinds.items() if kind == "control_signal"})
		self.assertEqual({17, 18, 19, 20, 25, 26, 27, 28}, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual("magnet", kinds[6])
		self.assertEqual(set(range(29, 33)) | set(range(37, 45)) | {49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		self.assertEqual({4, 8, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50}, {address for address, device in self.solenoids.items() if device["availability"] == "unused"})
		self.assertEqual({37}, {address for address, device in self.lamps.items() if device["availability"] == "unused"})

	def test_diverters_keep_their_crossed_fliptronic_circuits(self) -> None:
		printed = {45: "29", 46: "30", 47: "31", 48: "32", 33: "33", 34: "34", 35: "35", 36: "36"}
		for address, number in printed.items():
			aliases = {alias["namespace"]: alias["value"] for alias in self.solenoids[address]["aliases"]}
			self.assertEqual(number, aliases["manual.address"], address)
		self.assertTrue(self.solenoids[33]["label"].startswith("Left Diverter"))
		self.assertTrue(self.solenoids[35]["label"].startswith("Right Diverter"))
		self.assertIn("Upper Right flipper circuit", self.solenoids[34]["physical"]["notes"])
		self.assertIn("Upper Left flipper circuit", self.solenoids[36]["physical"]["notes"])

	def test_cyber_matrix_lamps_pair_with_holes_by_label(self) -> None:
		for lamp, switch in {51: 71, 52: 72, 53: 73, 61: 61, 62: 62, 63: 63, 71: 51, 72: 52, 73: 53}.items():
			self.assertEqual(self.lamps[lamp]["label"][-2:], self.switches[switch]["label"][-2:])
			lamp_xy, switch_xy = first_xy(self.lamps[lamp]), first_xy(self.switches[switch])
			self.assertLess(abs(lamp_xy[0] - switch_xy[0]) + abs(lamp_xy[1] - switch_xy[1]), 0.01, lamp)

	def test_geometric_ordering(self) -> None:
		xy = {address: first_xy(device) for address, device in self.switches.items() if device["spatial"]["status"] != "not_applicable"}
		# Matrix: 51/52/53 rear row left to right, 71/72/73 front row.
		self.assertLess(xy[51][0], xy[52][0])
		self.assertLess(xy[52][0], xy[53][0])
		self.assertLess(xy[51][1], xy[61][1])
		self.assertLess(xy[61][1], xy[71][1])
		# Jets: left upper-left, bottom lowest, right to the right.
		self.assertLess(xy[44][0], xy[46][0])
		self.assertGreater(xy[45][1], xy[44][1])
		self.assertGreater(xy[45][1], xy[46][1])
		self.assertLess(xy[64][0], xy[65][0])
		self.assertLess(xy[65][0], xy[66][0])
		self.assertLess(xy[15][0], xy[16][0])
		self.assertLess(xy[17][0], xy[18][0])
		self.assertLess(xy[25][0], xy[26][0])
		self.assertLess(xy[27][0], xy[28][0])
		self.assertGreater(xy[32][0], xy[35][0])
		self.assertLess(first_xy(self.solenoids[47])[0], first_xy(self.solenoids[45])[0])
		self.assertLess(first_xy(self.solenoids[19])[0], first_xy(self.solenoids[20])[0])

	def test_every_device_is_placed_or_carries_a_controlled_reason(self) -> None:
		ids = []
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			status = "observed" if device["id"] in {"device.clear-matrix", "device.hand-popper-flasher"} else "validated"
			self.assertEqual(status, spatial["status"], device["id"])
			for placement in spatial["placements"]:
				ids.append(placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				self.assertEqual(status, placement["provenance"]["status"], placement["id"])
		self.assertEqual(len(ids), len(set(ids)))
		self.assertEqual("cabinet_or_service", self.gis[4]["spatial"]["reason"])

	def test_playfield_gi_bulbs(self) -> None:
		for address, count in {0: 11, 1: 11, 2: 12}.items():
			placements = self.gis[address]["spatial"]["placements"]
			self.assertEqual([f"gi.string-{address + 1}.emitter.{index}" for index in range(1, count + 1)], [item["id"] for item in placements])
			self.assertEqual(count, self.gis[address]["physical"]["quantity"])
		self.assertEqual(["gi.string-4.emitter"], [item["id"] for item in self.gis[3]["spatial"]["placements"]])
		self.assertEqual((0.145, 0.273), first_xy(self.gis[3]))
		self.assertEqual(1, self.gis[3]["physical"]["quantity"])
		self.assertIn("hidden in every photograph", self.gis[3]["physical"]["notes"])
		self.assertIn("by elimination", self.gis[0]["physical"]["notes"])
		# The jet bumpers carry one bulb each, at the bumper's centre.
		for string, index, coil in ((1, 11, 13), (2, 11, 12), (2, 12, 11)):
			placement = self.gis[string]["spatial"]["placements"][index - 1]
			self.assertEqual(first_xy(self.solenoids[coil]), (placement["x"], placement["y"]))
			self.assertIn("do not settle", self.gis[string]["physical"]["notes"])

	def test_the_gi_excerpt_has_one_row_per_published_bulb(self) -> None:
		text = (ROOT / "evidence/excerpts" / MACHINE_ID / "gi-sockets-and-wires.md").read_text(encoding="utf-8")
		rows = re.findall(r"(?m)^\| ([\d.]+) \| (\d) \|", text)
		expected = [(f"{address + 1}.{index}", str(address + 1)) for address in (0, 1, 2) for index in range(1, len(self.gis[address]["spatial"]["placements"]) + 1)]
		self.assertEqual([*expected, ("4", "4")], rows)

	def test_clear_matrix_coil_is_not_a_matrix_hole(self) -> None:
		self.assertEqual((0.852, 0.04), first_xy(self.solenoids[5]))
		self.assertNotIn("hangs below", self.solenoids[5]["physical"]["notes"])

	def test_connector_list_readings_are_disclosed(self) -> None:
		self.assertIn("read as the device's name", self.solenoids[28]["physical"]["notes"])
		self.assertEqual(1, self.solenoids[28]["physical"]["quantity"])
		self.assertIn("read as a misprint", self.gis[3]["physical"]["notes"])
		self.assertIn("'solenoid 21'", self.solenoids[20]["physical"]["notes"])
		self.assertIn("J134", self.lamps[11]["physical"]["notes"])
		self.assertNotIn("quantity", self.lamps[88]["physical"])

	def test_flashers_stand_where_their_measurements_put_them(self) -> None:
		expected = {17: (0.279, 0.261), 18: (0.473, 0.329), 19: (0.198, 0.75), 20: (0.708, 0.751), 25: (0.058, 0.289), 26: (0.945, 0.196), 27: (0.283, 0.107), 28: (0.928, 0.037)}
		self.assertEqual(expected, {address: first_xy(self.solenoids[address]) for address in expected})
		for address in (5, *expected):
			refs = self.solenoids[address]["spatial"]["placements"][0]["provenance"]["source_refs"]
			self.assertIn("human-review.johnny-mnemonic.drawing-callouts", refs)
		self.assertIn("hidden behind the sign", self.solenoids[18]["physical"]["notes"])
		self.assertIn("only support it", self.solenoids[28]["physical"]["notes"])

	def test_the_register_measures_every_socket_on_the_wood(self) -> None:
		import curate_johnny_mnemonic as curator

		register = curator.photo_register()
		published = {item["id"]: (item["x"], item["y"]) for address in (0, 1, 2) for item in self.gis[address]["spatial"]["placements"]}
		self.assertEqual(set(published) - set(curator.JET_BUMPER_BULBS), set(register["positions"]) - {"insert of flasher 17"})
		for name, item in register["positions"].items():
			self.assertTrue(item["enclosed"], name)
			self.assertTrue(item["checks"], name)
			self.assertLess(max(check["offset"] for check in item["checks"]), 0.0025, name)
			if name in published:
				self.assertLess(math.dist(published[name], (item["x"], item["y"])), 0.001, name)

	def test_the_register_refuses_a_moved_hole_and_a_moved_bumper(self) -> None:
		import curate_johnny_mnemonic as curator

		original = load_json(ROOT / curator.REGISTER_SEED_RELATIVE)
		seed = copy.deepcopy(original)
		hole = seed["bumpers"]["gi.string-3.emitter.12"][0]
		seed["pages"]["bare-top"]["reads"][hole]["pixel"][0] += 60
		with self.assertRaises(RuntimeError):
			curator.photo_register(seed)
		seed = copy.deepcopy(original)
		position = seed["positions"]["gi.string-1.emitter.8"]
		seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][1] += 90
		with self.assertRaises((RuntimeError, ValueError)):
			curator.photo_register(seed)

	def test_the_cameras_refuse_a_moved_read_and_foreign_table_points(self) -> None:
		import curate_johnny_mnemonic as curator

		original = load_json(ROOT / curator.CAMERA_SEED_RELATIVE)
		seed = copy.deepcopy(original)
		seed["photos"]["13"]["reads"]["spotlight bulb"][0] += 200
		with self.assertRaises(ValueError):
			curator.camera_result(seed)
		seed = copy.deepcopy(original)
		seed["table_objects"]["dome 19"][0] += 0.01
		with self.assertRaises(RuntimeError):
			curator.camera_result(seed)
		# The reads left out are named, and with them no part moves by more than 0.003.
		parts = curator.camera_result()["parts"]
		for name, omitted in original["omitted_reads"].items():
			if name in parts:
				self.assertFalse(set(omitted["photos"]) & set(original["parts"][name]["reads"]), name)
				moved = max(abs(parts[name][axis] - omitted["with_them"][axis]) for axis in ("x", "y"))
				self.assertLessEqual(round(moved, 3), 0.003, name)

	def test_the_underside_cameras_refuse_a_moved_read(self) -> None:
		import curate_johnny_mnemonic as curator

		result = curator.underside_result()["parts"]
		# The coil sits in its cutout, the globe hangs well below the wood.
		self.assertLess(result["clear matrix coil"]["depth_range"][1], 0)
		self.assertGreater(result["flasher 27 bulb"]["depth_range"][0], 100)
		seed = load_json(ROOT / curator.UNDERSIDE_SEED_RELATIVE)
		seed["photos"]["92"]["reads"]["coil centre"][0] += 80
		with self.assertRaises(RuntimeError):
			curator.underside_result(seed)

	def test_the_photographs_do_not_hold_the_two_observed_parts(self) -> None:
		import curate_johnny_mnemonic as curator

		found = curator.underside_stability()
		self.assertEqual(0.0125, found["limit"])
		self.assertEqual({"27", "57", "1059"}, set(found["photographs"]))
		self.assertEqual({("controls", "controls")}, {tuple(item["ended_by"]) for item in found["focal_lengths_in_long_sides"].values()})
		self.assertEqual({"flasher 27 bulb", "clear matrix coil", "clear matrix coil pin"}, set(found["parts"]))
		for name, part in found["parts"].items():
			self.assertGreater(part["worst"], found["limit"], name)
			if name != "clear matrix coil pin":
				self.assertGreater(part["mixed"], found["limit"], name)
			self.assertGreater(part["worst"], part["mixed"], name)
		blockers = curator.unsettled_parts()
		self.assertEqual([["device.hand-popper-flasher.emitter"], ["device.clear-matrix.effect"]], [item["placements"] for item in blockers])
		self.assertTrue(all("Resolution path: " in item["reason"] for item in blockers))

	def test_the_raised_parts_hold_with_the_reads_of_both_readers(self) -> None:
		import curate_johnny_mnemonic as curator

		found = curator.raised_stability()
		self.assertEqual(curator.READ_TWICE, set(found["parts"]))
		dome = found["parts"]["dome 26 base"]
		self.assertEqual((0.0125, 0.008, 0.027), (found["limit"], dome["mixed"], dome["worst"]))
		report = (ROOT / "reports/spatial/williams/johnny-mnemonic-1995.md").read_text(encoding="utf-8")
		self.assertIn("at most 0.008 from the table's dome", report)
		rivet, bulb = found["parts"]["sign right rivet"], found["parts"]["spotlight bulb"]
		self.assertEqual((0.001, 0.001, 0.002, 0.003), (rivet["mixed"], rivet["worst"], bulb["mixed"], bulb["worst"]))
		self.assertIn("moves by at most 0.001 (mixed), 0.001 (worst), on eight photographs", report)

	def test_the_spotlight_stands_at_the_bolt_that_two_machines_share(self) -> None:
		import curate_johnny_mnemonic as curator

		seed = load_json(ROOT / curator.CAMERA_SEED_RELATIVE)
		parts = {name: seed["parts"][name] for name in ("spotlight bolt", "spotlight bolt on a second machine")}
		first, second = ({seed["photos"][key]["image"]["path"].split("/")[-1].split(".")[1] for key in part["reads"]} for part in parts.values())
		self.assertEqual({"ohnny-mnemonic-project-1", "ohnny-mnemonic-project-2"}, first)
		self.assertEqual({"le-johnny-mnemonicloaded"}, second)
		self.assertTrue(all(len(part["reads"]) > 1 for part in parts.values()))
		found = curator.raised_stability()["parts"]
		self.assertEqual((0.003, 0.009), tuple(found["spotlight bolt"][key] for key in ("mixed", "worst")))
		self.assertEqual((0.006, 0.012), tuple(found["spotlight bolt on a second machine"][key] for key in ("apart_mixed", "apart_worst")))
		lamp = next(item for item in self.definition["outputs"] if item["id"] == "gi.string-4")
		self.assertEqual("validated", lamp["spatial"]["status"])
		self.assertEqual([(0.145, 0.273)], [(item["x"], item["y"]) for item in lamp["spatial"]["placements"]])
		self.assertIn("a projection of the emitter", lamp["physical"]["notes"])
		self.assertIn("the bulb lies 0.029 from the placement", lamp["physical"]["notes"])
		# Dome 25 checks the cameras to the left of the bolt on both machines, so the bolt is enclosed without its own check.
		dome = set(seed["parts"]["dome 25 top"]["reads"])
		self.assertTrue(all(dome & set(part["reads"]) for part in parts.values()))
		unchecked = copy.deepcopy(seed)
		del unchecked["parts"]["spotlight bolt"]["object"]
		self.assertEqual((0.145, 0.273), tuple(curator.camera_result(unchecked)["parts"]["spotlight bolt"][axis] for axis in ("x", "y")))
		# A second machine whose bolt stands elsewhere stops the build.
		moved = copy.deepcopy(seed)
		for key in parts["spotlight bolt on a second machine"]["reads"]:
			for reads in ("reads", "second_reads"):
				moved["photos"][key][reads]["spotlight bolt"][0] += 90
		with self.assertRaises(ValueError):
			curator.camera_result(moved)

	def test_moved_placements_are_refused(self) -> None:
		import curate_johnny_mnemonic as curator

		placements = curator.drawing_callouts.placements_of(self.definition)
		curator.placement_checks(placements)
		for name in (
			"device.jets-flasher.emitter", "device.crazy-bobs-flasher.emitter", "device.left-ramp-flasher.emitter", "device.hand-popper-flasher.emitter",
			"device.right-back-panel-flasher.emitter", "device.clear-matrix.effect", "gi.string-4.emitter", "switch.matrix-12.sensor", "switch.matrix-76.sensor",
		):
			moved = {**placements, name: (placements[name][0] + 0.03, placements[name][1])}
			with self.assertRaises((RuntimeError, ValueError), msg=name):
				curator.placement_checks(moved)
		left, right = "device.left-slingshot-flasher.emitter", "device.right-slingshot-flasher.emitter"
		with self.assertRaises((RuntimeError, ValueError)):
			curator.placement_checks({**placements, left: placements[right], right: placements[left]})

	def test_the_report_pins_the_seeds_and_names_the_weaker_points(self) -> None:
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual(("pinmame-spatial-blockers", "partial", 2), (report["format"], report["status"], len(report["blockers"])))
		self.assertEqual([5, 27], [item["address"] for item in report["observed_output_bindings"]])
		for key, name in NEW_SEEDS.items():
			path = ROOT / "tools/seeds/williams" / name
			self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), report["source_hashes"][key])
			self.assertEqual(report["source_hashes"]["photographs_manifest_sha256"], load_json(path)["retained_artifacts"]["manifest_sha256"])
		# A place measured on the photographs is not listed as confirmed by them.
		self.assertFalse(set(report["placed_by_photographs"]) & set(report["second_measurements"]))
		self.assertIn("## Weaker points", SPATIAL_REPORT_PATH.with_suffix(".md").read_text(encoding="utf-8"))

	def test_every_used_actuator_belongs_to_a_mechanism(self) -> None:
		actuators = {actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]}
		driven = {device["id"] for address, device in self.solenoids.items() if device["kind"] in {"coil", "magnet", "control_signal"} and device["availability"] == "used"}
		self.assertEqual(set(), driven - actuators)
		ids = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertEqual(set(), set(mechanism["actuators"] + mechanism["sensors"]) - ids, mechanism["id"])
		glove = self.mechanisms["mechanism.data-glove"]
		self.assertEqual({"switch.matrix-12", "switch.matrix-37", "switch.matrix-74", "switch.matrix-75", "switch.matrix-76", "switch.matrix-77", "switch.generic-115", "switch.matrix-67", "switch.matrix-68"}, set(glove["sensors"]))

	def test_sources_carry_hashed_excerpts_without_local_paths(self) -> None:
		text = json.dumps(self.definition)
		self.assertNotIn("E:/", text)
		self.assertNotIn("C:\\", text)
		for source in self.sources.values():
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest(), excerpt["id"])
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], hashlib.sha256((ROOT / excerpt["image"]).read_bytes()).hexdigest(), excerpt["id"])
				self.assertTrue(excerpt["reviewed"])
		self.assertTrue(self.sources["manual.williams.johnny-mnemonic.1995.operations-manual"]["uri"].startswith("https://web.archive.org/web/"))

	def test_no_catalog_or_other_machine_identifier_leaks_into_the_artifacts(self) -> None:
		# The curator was modelled on another WPC-Security curator; forbid every other machine's
		# driver ids so inherited prose cannot survive unnoticed.
		catalog = load_json(CATALOG_PATH)
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != MACHINE_ID}
		artifacts = DEFINITION_PATH.read_text(encoding="utf-8") + KNOWLEDGE_PATH.read_text(encoding="utf-8") + SPATIAL_REPORT_PATH.read_text(encoding="utf-8")
		tokens = set(re.findall(r"[a-z0-9]+_[a-z0-9]+", artifacts))
		self.assertEqual(set(), tokens & foreign)
		for word in ("i500", "Indianapolis", "Turbo", "Race Track"):
			self.assertNotIn(word, artifacts)

	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_johnny_mnemonic as curator
		from pinmame_game_defs.jsonio import canonical_bytes

		expected = canonical_bytes(curator.build())
		self.assertEqual(expected, canonical_bytes(curator.build()))
		self.assertEqual(expected, DEFINITION_PATH.read_bytes())
		self.assertEqual(expected, SEED_PATH.read_bytes())
		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_refuses_drift(self) -> None:
		import shutil
		import tempfile

		import curate_johnny_mnemonic as curator

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			for path in (DEFINITION_PATH, SEED_PATH, SPATIAL_REPORT_PATH, SPATIAL_REPORT_PATH.with_suffix(".md")):
				target = root / path.relative_to(ROOT)
				target.parent.mkdir(parents=True, exist_ok=True)
				shutil.copyfile(path, target)
			curator.check(root)
			drifted = root / DEFINITION_PATH.relative_to(ROOT)
			drifted.write_bytes(drifted.read_bytes().replace(b"Ball In Hand", b"Ball ln Hand", 1))
			with self.assertRaises(RuntimeError):
				curator.check(root)

	def test_pinned_pinmame_declares_the_mask_flippers_and_hand(self) -> None:
		from pinmame_game_defs.workspace import resolve_working_root

		checkout = os.environ.get("PINMAME_SOURCE_ROOT")
		candidates = [Path(checkout)] if checkout else []
		working_root = resolve_working_root(ROOT)
		if working_root is not None:
			candidates.append(working_root / "source-checkouts" / "pinmame")
		source = next((path / "src/wpc/sims/wpc/prelim/jm.c" for path in candidates if (path / "src/wpc/sims/wpc/prelim/jm.c").is_file()), None)
		if source is None:
			self.skipTest("pinned PinMAME checkout is not available")
		text = source.read_text(encoding="utf-8", errors="replace")
		self.assertIn("{ 0x00, 0x00, 0x00, 0x3f, 0x00, 0x00, 0x00, 0x78, 0x00, 0x00, 0x00, 0x00}", text)
		self.assertIn("FLIP_SW(FLIP_L | FLIP_U) | FLIP_SOL(FLIP_L) | FLIP_BUT(FLIP_L | FLIP_U)", text)
		self.assertIn("GEN_WPCSECURITY", text)
		self.assertNotIn("wpc_set_fastflip_addr", text)
		self.assertIn("core_setSw(68, core_getSw(118));", text)
		self.assertIn("core_setSw(67, core_getSw(116));", text)
		self.assertIn("wpc_data[WPC_SOLENOID3] >> 4", text)
		self.assertIn("core_setSw(12, locals.xPos < 1 ? 1 : 0);", text)
		self.assertIn("core_setSw(37, locals.yPos < 1 ? 1 : 0);", text)


class JohnnyMnemonicRetainedEvidenceTests(unittest.TestCase):
	def _root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not set")
		return Path(value)

	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_johnny_mnemonic as curator

		curator.verify_extraction_manifest(self._root("PINMAME_VPX_SOURCES_ROOT"))

	def test_retained_table_and_script_hashes_and_claims(self) -> None:
		import curate_johnny_mnemonic as curator

		root = self._root("PINMAME_VPX_SOURCES_ROOT") / "williams" / "johnny-mnemonic-1995"
		self.assertEqual(curator.TABLE_SHA256, hashlib.sha256((root / "Johnny Mnemonic (Williams 1995) VPW v1.2.2.vpx").read_bytes()).hexdigest())
		script = (root / "extracted-vpxtool" / "script.vbs").read_bytes()
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256(script).hexdigest())
		text = script.decode("latin-1")
		# Claims the definition makes about the script, checked against the script itself.
		self.assertIn('Const cGameName = "jm_12r"', text)
		self.assertIn(".HandleMechanics = 0", text)
		self.assertIn("Controller.Switch(24) = 1", text)
		self.assertIn("If KeyCode = rightmagnasave Then Controller.Switch(67)=1", text)
		self.assertIn("If KeyCode = leftmagnasave Then Controller.Switch(68)=1", text)
		self.assertIn(".Sol1=22", text)
		self.assertIn(".Sol2=-21", text)
		self.assertIn(".Sol1=24", text)
		self.assertIn(".Sol2=-23", text)
		self.assertIn("vpmTimer.PulseSw 31", text)
		self.assertIn('SolCallBack(34)\t= "SolLeftDiverterHold"', text)
		self.assertIn('SolCallBack(36)\t= "SolRightDiverterHold"', text)
		self.assertNotRegex(text, r"(?m)^\s*SolCallback\((33|35)\)")
		self.assertIn("Case 3 : l143a.State = level", text)

	def test_retained_manual_and_bulletin_hashes(self) -> None:
		import curate_johnny_mnemonic as curator

		root = self._root("PINMAME_MANUALS_ROOT") / "by-machine" / MACHINE_ID
		for name, digest in (
			("Williams_1995_Johnny_Mnemonic_English_Manual.pdf", curator.MANUAL_SHA256),
			("Williams_1995_Johnny_Mnemonic_Service_Bulletin_85.pdf", curator.SB85_SHA256),
			("Williams_1995_Johnny_Mnemonic_Service_Bulletin_87.pdf", curator.SB87_SHA256),
			("Williams_1995_Johnny_Mnemonic_Manual_Addendum_1.pdf", curator.ADDENDUM1_SHA256),
			("Williams_1995_Johnny_Mnemonic_Manual_Addendum_2.pdf", curator.ADDENDUM2_SHA256),
		):
			self.assertEqual(digest, hashlib.sha256((root / name).read_bytes()).hexdigest(), name)

	def test_retained_photographs_match_the_seeds(self) -> None:
		root = self._root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		folder = root / "johnny-mnemonic" / "photographs"
		digest = hashlib.sha256((folder / "manifest.json").read_bytes()).hexdigest()
		for name in NEW_SEEDS.values():
			seed = load_json(ROOT / "tools/seeds/williams" / name)
			self.assertEqual({"directory": "johnny-mnemonic/photographs", "manifest_sha256": digest}, seed["retained_artifacts"])
			for key, item in {**seed.get("pages", {}), **seed.get("photos", {})}.items():
				self.assertEqual(item["image"]["sha256"], hashlib.sha256((root / item["image"]["path"]).read_bytes()).hexdigest(), key)
		for item in load_json(folder / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], hashlib.sha256((folder / item["path"]).read_bytes()).hexdigest(), item["path"])

	def test_retained_archive_table_hashes(self) -> None:
		import curate_johnny_mnemonic as curator

		root = self._root("PINMAME_VPX_SOURCES_ROOT") / "williams" / "johnny-mnemonic-1995" / "archive-2020"
		self.assertEqual(curator.ARCHIVE_TABLE_SHA256, hashlib.sha256((root / "Johnny Mnemonic (Williams 1995).vpx").read_bytes()).hexdigest())
		self.assertEqual(curator.ARCHIVE_SCRIPT_SHA256, hashlib.sha256((root / "Johnny Mnemonic (Williams 1995)" / "script.vbs").read_bytes()).hexdigest())
		from pinmame_game_defs.jsonio import canonical_bytes, load_json

		manifest = load_json(root / "extracted-vpxtool.manifest.json")
		self.assertEqual(canonical_bytes(curator.build_extraction_manifest(root / "Johnny Mnemonic (Williams 1995)")), canonical_bytes(manifest))
		self.assertEqual(curator.ARCHIVE_MANIFEST_SHA256, hashlib.sha256(canonical_bytes(manifest)).hexdigest())


if __name__ == "__main__":
	unittest.main()

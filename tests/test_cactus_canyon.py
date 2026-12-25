from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "cactus-canyon-1998.json"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "cactus-canyon-1998.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "cactus-canyon-1998.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "cactus-canyon-1998.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-95.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "bally" / "cactus-canyon-1998.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports" / "spatial" / "bally" / "cactus-canyon-1998.md"

DRIVER_IDS = {"cc_10", "cc_104", "cc_12", "cc_13", "cc_13k"}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {11, 12, 23, 25, 38, 43, 45, 74, 76, 81, 88}
OPTO_ADDRESSES = {31, 32, 33, 34, 35, 36, 37, 41, 42, 71, 77, 78}


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {
		item["binding"]["device"]: item
		for item in definition[collection]
		if item["binding"]["group"] == group
	}


def _run_curator_without_mode() -> None:
	"""Invoke the curator's CLI with no mode so argparse rejects it instead of writing files."""
	import curate_cactus_canyon as curator

	argv = sys.argv
	sys.argv = ["curate_cactus_canyon.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


def _placement_xy(spatial: dict[str, object]) -> tuple[float, float]:
	placement = spatial["placements"][0]
	return float(placement["x"]), float(placement["y"])


class CactusCanyonDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_identity_and_coverage(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		for dimension, state in self.definition["coverage"]["dimensions"].items():
			self.assertEqual("observed" if dimension == "spatial_placement" else "validated", state, dimension)
		self.assertEqual("bally.cactus-canyon.1998", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(4445, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1998, self.definition["machine"]["year"])
		self.assertEqual("Bally", self.definition["machine"]["manufacturer"])
		self.assertEqual("pinmame.wpc-95", self.definition["controller"]["platform"])
		self.assertEqual("0x80", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_no_opto_polarity_conflict_is_recorded(self) -> None:
		# Unlike Monster Bash's Dracula-position column, the full opto sweep found
		# ccGameData normalizes every physically normally-closed opto -- so this
		# machine's conflicts array must be empty.
		self.assertEqual([], self.definition["conflicts"])

	def test_the_stale_author_ready_artifact_is_gone(self) -> None:
		self.assertFalse(AUTHOR_READY_PATH.exists())
		self.assertTrue(DEFINITION_PATH.is_file())
		self.assertTrue(KNOWLEDGE_PATH.is_file())
		self.assertTrue(SPATIAL_REPORT_PATH.is_file())
		self.assertTrue(SPATIAL_REPORT_MARKDOWN_PATH.is_file())
		self.assertTrue(CONTROLLER_PATH.is_file())

	def test_every_cc_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		for driver in self.definition["drivers"]:
			self.assertIn(driver["physical_compatibility"], {"identical", "compatible"}, driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual("cc_13", by_id["cc_10"]["clone_of"])
		self.assertEqual("cc_13", by_id["cc_12"]["clone_of"])
		self.assertEqual("cc_13", by_id["cc_104"]["clone_of"])
		self.assertEqual("cc_13", by_id["cc_13k"]["clone_of"])
		self.assertNotIn("clone_of", by_id["cc_13"])

	def test_the_full_wpc95_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(bindings(self.definition, "inputs", "pinmame.input.dip")))
		for address in sorted(UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("used", self.switches[address]["availability"], address)
		# There are no upper flippers: 115-118 are unused, 111-114 are used.
		for address in (111, 112, 113, 114):
			self.assertEqual("used", self.switches[address]["availability"], address)
		for address in (115, 116, 117, 118):
			self.assertEqual("unused", self.switches[address]["availability"], address)

	def test_printed_opto_polarity_is_normalized_for_every_opto(self) -> None:
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {24}):
			switch = self.switches[address]
			self.assertEqual(address in OPTO_ADDRESSES, switch["normally_closed"], address)
			if address in OPTO_ADDRESSES:
				self.assertIn("opto", switch["physical"]["switch_type"], address)
		# The Fliptronic column is complemented on the read, so its optos rest open.
		for address in (112, 114):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"], address)
			self.assertFalse(self.switches[address]["normally_closed"], address)

	def test_always_closed_switch_is_constant(self) -> None:
		switch = self.switches[24]
		self.assertEqual("constant", switch["kind"])
		self.assertTrue(switch["constant_active"])
		self.assertTrue(switch["initial_active"])

	def test_solenoid_7_and_23_are_enumerated_unfitted_not_missing(self) -> None:
		for address in (7, 23):
			solenoid = self.solenoids[address]
			self.assertEqual("unused", solenoid["availability"], address)
			self.assertEqual("unused", solenoid["spatial"]["reason"], address)

	def test_lpdc_train_motor_mirrors_are_virtual_not_duplicate_devices(self) -> None:
		for address in (41, 42):
			solenoid = self.solenoids[address]
			self.assertEqual("virtual", solenoid["kind"], address)
			self.assertEqual("virtual", solenoid["spatial"]["reason"], address)
		fitted_train = {self.solenoids[37]["label"], self.solenoids[38]["label"]}
		self.assertEqual({"Train Reverse", "Train Forward"}, fitted_train)

	def test_bart_toy_repurposes_upper_flipper_solenoid_circuit_asymmetrically(self) -> None:
		self.assertEqual("Move Bart Toy", self.solenoids[33]["label"])
		self.assertEqual("Bart Toy Hat", self.solenoids[36]["label"])
		self.assertEqual("unused", self.solenoids[34]["availability"])
		self.assertEqual("unused", self.solenoids[35]["availability"])

	def test_flipper_lower_flipper_public_addresses_carry_manual_alias(self) -> None:
		expected = {45: "29", 46: "30", 47: "31", 48: "32"}
		for address, manual_address in expected.items():
			aliases = {alias["namespace"]: alias["value"] for alias in self.solenoids[address]["aliases"]}
			self.assertEqual(manual_address, aliases["manual.address"], address)

	def test_dual_bulb_flashers_place_only_their_playfield_bulb(self) -> None:
		# Each of 24, 26, 27 and 28 fits a playfield bulb plus a backbox insert-panel bulb; only the
		# playfield bulb gets a coordinate, as in the author-ready WPC-95 records.
		for address in (24, 26, 27, 28):
			solenoid = self.solenoids[address]
			self.assertEqual(2, solenoid["physical"]["quantity"], address)
			self.assertEqual(1, len(solenoid["spatial"]["placements"]), address)
			self.assertIn("insert-panel bulb is backbox hardware", solenoid["physical"]["notes"], address)

	def test_flasher_placements_are_bulb_objects_not_helpers_or_centroids(self) -> None:
		# Exact retained-object centers: the smallest-radius bulb Light of each script-bound collection,
		# the Flasherbase primitive of each Flupper dome, or for 26 the spotlight primitive SpotP at the
		# end of the printed 2-37 leader. The f27r*/f28r* F_refl back-wall
		# reflection sprites (0.847689/0.009251, 0.994748/0.032234, 0.160714/0.007863,
		# 0.002101/0.175301) and the object-less 24 x of 0.6428 must never return.
		expected = {
			18: (0.340267, 0.278301), 19: (0.092962, 0.827937), 20: (0.809786, 0.831389),
			24: (0.611894, 0.571833), 25: (0.953894, 0.367023), 26: (0.800694, 0.216224),
			27: (0.95042, 0.034507), 28: (0.109553, 0.166406),
		}
		for address, (x, y) in expected.items():
			placement = self.solenoids[address]["spatial"]["placements"][0]
			self.assertEqual((x, y), (placement["x"], placement["y"]), address)

	def test_flasher_placements_recompute_from_the_retained_objects(self) -> None:
		"""With the VPX sources root set, every flasher placement is a named object's own center."""
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT is not set")
		import curate_cactus_canyon as curator

		gameitems = Path(root) / "bally" / "cactus-canyon-1998" / "extracted-vpxtool" / "gameitems"
		centers = {}
		for path in gameitems.glob("*.json"):
			kind, item = next(iter(json.loads(path.read_text(encoding="utf-8")).items()))
			center = item.get("center") or item.get("position")
			if kind in {"Light", "Primitive"} and center:
				centers[item["name"].lower()] = (round(center["x"] / 952, 6), round(center["y"] / 2162, 6))
		source = (ROOT / "tools" / "curate_cactus_canyon.py").read_text(encoding="utf-8")
		import re

		for table in ("FLASHER_POSITIONS",):
			block = source[source.index(f"{table} = {{"):]
			block = block[: block.index("\n}\n")]
			pairs = re.findall(r"\(([0-9.]+), ([0-9.]+)\)\S*\s*# (\w+)", block)
			self.assertTrue(pairs, table)
			for x, y, name in pairs:
				self.assertEqual(centers[name.lower()], (float(x), float(y)), name)
		# The measurements are compared with these table objects.
		for name, point in curator.places.TABLE_OBJECTS.items():
			kind, item = name.split(".")
			if kind != "switch":
				self.assertLess(max(abs(a - b) for a, b in zip(centers[item.lower()], point)), 0.000005, name)
		# No placement may use an object the spatial report lists as excluded (the names before each
		# entry's first parenthesis).
		excluded = set()
		for entry in curator.build_spatial_report(self.definition)["excluded_object_classes"]:
			if "listed twice" in entry:  # a duplicate collection entry, not an excluded object
				continue
			excluded.update(re.findall(r"\b(\w+)\b", entry.split("(")[0].lower()))
		for table in ("FLASHER_POSITIONS",):
			block = source[source.index(f"{table} = {{"):]
			block = block[: block.index("\n}\n")]
			for name in re.findall(r"# (\w+)", block):
				self.assertNotIn(name.lower(), excluded, name)

	def test_lamp_matrix_is_enumerated_with_correct_unused_positions(self) -> None:
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		for address in (85, 86, 87):
			self.assertEqual("unused", self.lamps[address]["availability"], address)
		for address in MATRIX_ADDRESSES - {85, 86, 87}:
			self.assertEqual("used", self.lamps[address]["availability"], address)
		self.assertEqual("not_applicable", self.lamps[88]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", self.lamps[88]["spatial"]["reason"])

	def test_lamp_23_has_a_bulb_at_each_end_of_the_beacon(self) -> None:
		lamp = self.lamps[23]
		self.assertEqual(2, lamp["physical"]["quantity"])
		self.assertEqual(
			{"lamp.matrix-23.emitter": (0.668067, 0.587137), "lamp.matrix-23.emitter.2": (0.55187, 0.564662)},
			{item["id"]: (item["x"], item["y"]) for item in lamp["spatial"]["placements"]},
		)

	def test_gi_strings_follow_the_wires_not_the_table(self) -> None:
		self.assertEqual({0, 1, 2, 3, 4}, set(self.gi))
		placements = {address: self.gi[address]["spatial"]["placements"] for address in (0, 1, 2)}
		self.assertEqual({0: 12, 1: 9, 2: 16}, {address: len(items) for address, items in placements.items()})
		for address, items in placements.items():
			self.assertEqual(len(items), self.gi[address]["physical"]["quantity"])
		# String 1 is the right half of the playfield, string 2 the left half, string 3 the rear.
		self.assertTrue(all(item["x"] > 0.69 for item in placements[0]))
		self.assertTrue(all(item["x"] < 0.22 for item in placements[1]))
		self.assertTrue(all(item["y"] < 0.26 for item in placements[2]))
		# Every published ID stays on its bulb; the two that stood for no bulb are never used again.
		where = {item["id"]: (item["x"], item["y"]) for items in placements.values() for item in items}
		self.assertEqual((0.064, 0.401), where["gi.string-1.emitter.1"])
		self.assertEqual((0.691, 0.764), where["gi.string-2.emitter.1"])
		self.assertEqual((0.955, 0.476), where["gi.string-1.emitter.11"])
		self.assertFalse({"gi.string-1.emitter.5", "gi.string-2.emitter.5"} & set(where))
		for address in (3, 4):
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"])

	def test_placements_without_a_second_check_stay_observed(self) -> None:
		observed = {
			placement["id"]
			for device in self.definition["inputs"] + self.definition["outputs"]
			for placement in device["spatial"].get("placements", [])
			if placement["provenance"]["status"] != "validated"
		}
		self.assertEqual(
			{
				"device.front-left-flasher.emitter", "device.front-right-flasher.emitter", "device.mine-flasher.emitter", "device.mine-motor.effect", "device.auto-plunger.effect",
				"switch.matrix-55.sensor.2", "switch.matrix-77.sensor", "switch.matrix-78.sensor", "lamp.matrix-17.emitter", "lamp.matrix-18.emitter",
				*(f"gi.string-3.emitter.{index}" for index in (3, 5, 8, 9, 11)),
			},
			observed,
		)
		for device in self.definition["inputs"] + self.definition["outputs"]:
			ids = {placement["id"] for placement in device["spatial"].get("placements", [])}
			if ids:
				self.assertEqual("observed" if ids & observed else "validated", device["spatial"]["status"], device["id"])

	def test_double_contacts_have_two_placements(self) -> None:
		expected = {
			15: [(0.373, 0.311), (0.372, 0.328)], 51: [(0.206, 0.711), (0.239, 0.752)],
			52: [(0.701, 0.711), (0.668, 0.752)], 55: [(0.236, 0.218), (0.322, 0.196)],
		}
		for address, points in expected.items():
			switch = self.switches[address]
			self.assertEqual(2, switch["physical"]["quantity"], address)
			self.assertEqual([f"switch.matrix-{address}.sensor", f"switch.matrix-{address}.sensor.2"], [item["id"] for item in switch["spatial"]["placements"]])
			self.assertEqual(points, [(item["x"], item["y"]) for item in switch["spatial"]["placements"]], address)

	def test_geometric_ordering_left_right_ascending(self) -> None:
		# Slingshots: left (51) west of right (52).
		self.assertLess(_placement_xy(self.switches[51]["spatial"])[0], _placement_xy(self.switches[52]["spatial"])[0])
		# Jet bumpers: left (53) west of right (54); bottom (55) is further toward the player (higher y) than both.
		left_x, left_y = _placement_xy(self.switches[53]["spatial"])
		right_x, right_y = _placement_xy(self.switches[54]["spatial"])
		bottom_x, bottom_y = _placement_xy(self.switches[55]["spatial"])
		self.assertLess(left_x, right_x)
		self.assertGreater(bottom_y, left_y)
		self.assertGreater(bottom_y, right_y)
		# Gunfight posts: left solenoid 14 west of right solenoid 15.
		self.assertLess(_placement_xy(self.solenoids[14]["spatial"])[0], _placement_xy(self.solenoids[15]["spatial"])[0])
		# Lower flippers: right flipper (45/46) west of... no, left flipper (47/48) is west of right (45/46).
		self.assertLess(_placement_xy(self.solenoids[47]["spatial"])[0], _placement_xy(self.solenoids[45]["spatial"])[0])
		# Drop target bank ascends left to right across all four targets.
		xs = [_placement_xy(self.switches[address]["spatial"])[0] for address in (61, 62, 63, 64)]
		self.assertEqual(sorted(xs), xs)
		# Loop gates: left gate west of right gate.
		self.assertLess(_placement_xy(self.solenoids[21]["spatial"])[0], _placement_xy(self.solenoids[22]["spatial"])[0])

	def test_flipper_buttons_are_cabinet_devices(self) -> None:
		reasons = {111: "internal_nonvisual", 112: "cabinet_or_service", 113: "internal_nonvisual", 114: "cabinet_or_service"}
		for address in range(111, 119):
			self.assertEqual("not_applicable", self.switches[address]["spatial"]["status"], address)
			self.assertEqual(reasons.get(address, "unused"), self.switches[address]["spatial"]["reason"], address)

	def test_train_and_mine_parts_sit_where_photographs_show_them(self) -> None:
		self.assertEqual((0.069, 0.533), _placement_xy(self.switches[71]["spatial"]))
		self.assertEqual((0.881, 0.308), _placement_xy(self.switches[72]["spatial"]))
		for address in (37, 38):
			self.assertEqual((0.786, 0.231), _placement_xy(self.solenoids[address]["spatial"]))
		self.assertEqual((0.947, 0.849), _placement_xy(self.solenoids[1]["spatial"]))
		self.assertEqual(_placement_xy(self.switches[77]["spatial"]), _placement_xy(self.switches[78]["spatial"]))

	def test_dip_switches_are_cabinet_service_devices(self) -> None:
		dips = bindings(self.definition, "inputs", "pinmame.input.dip")
		self.assertEqual(set(range(1, 9)), set(dips))
		for dip in dips.values():
			self.assertEqual("not_applicable", dip["spatial"]["status"])

	def test_display_is_cabinet_hardware(self) -> None:
		display = self.definition["displays"][0]
		self.assertEqual("dmd", display["kind"])
		self.assertEqual("not_applicable", display["spatial"]["status"])
		self.assertEqual("cabinet_or_service", display["spatial"]["reason"])

	def test_mechanisms_reference_only_declared_devices(self) -> None:
		switch_ids = set(self.definition["inputs"] and [item["id"] for item in self.definition["inputs"]])
		output_ids = {item["id"] for item in self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			for sensor in mechanism["sensors"]:
				self.assertIn(sensor, switch_ids, mechanism["id"])
			for actuator in mechanism["actuators"]:
				self.assertIn(actuator, output_ids, mechanism["id"])

	def test_seed_is_byte_identical_to_the_definition(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())

	def test_curator_cli_requires_a_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_is_idempotent(self) -> None:
		import curate_cactus_canyon as curator

		curator.check(ROOT)
		curator.check(ROOT)


class CactusCanyonMeasurementTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		import cactus_canyon_spatial as places

		cls.places = places
		cls.definition = load_json(DEFINITION_PATH)
		cls.placements = {
			placement["id"]: (placement["x"], placement["y"])
			for device in cls.definition["inputs"] + cls.definition["outputs"]
			for placement in device["spatial"].get("placements", [])
		}

	def test_every_measured_position_is_enclosed_and_checked_on_another_machine(self) -> None:
		register, _ = self.places.measurements()
		boards = {name: page["board"] for name, page in load_json(ROOT / self.places.REGISTER_SEED)["pages"].items()}
		self.assertEqual(4, len(set(boards.values())))
		for name, position in register["positions"].items():
			self.assertTrue(position["enclosed"], name)
			self.assertTrue(any("page" in check and boards[check["page"]] != boards[position["page"]] for check in position["checks"]), name)
			self.assertLessEqual(max(check["offset"] for check in position["checks"]), 0.02, name)

	def test_a_moved_placement_is_refused(self) -> None:
		self.assertEqual(69, self.places.checked(self.placements)["drawings"]["validated"])
		for identifier, message in (
			("switch.matrix-61.sensor", "Callouts"), ("lamp.matrix-41.emitter", "Insert lamps"), ("device.saloon-flasher.emitter", ""),
			("switch.matrix-83.sensor", ""), ("device.back-left-flasher.emitter", ""),
		):
			x, y = self.placements[identifier]
			with self.assertRaisesRegex((RuntimeError, ValueError), message, msg=identifier):
				self.places.checked(self.placements | {identifier: (x + 0.1, y)})

	def test_a_place_that_the_photographs_do_not_hold_cannot_be_validated(self) -> None:
		solenoids = {key: (identifier, name, "validated" if name == "auto plunger coil lug" else status) for key, (identifier, name, status) in self.places.CAMERA_SOLENOIDS.items()}
		self.assertNotEqual(solenoids, self.places.CAMERA_SOLENOIDS)
		with mock.patch.object(self.places, "CAMERA_SOLENOIDS", solenoids), self.assertRaisesRegex(RuntimeError, "do not hold these places within the limit: .'auto plunger coil lug'"):
			self.places.checked(self.placements)

	def test_the_note_gives_the_published_places_and_their_spread(self) -> None:
		note, spreads = (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8"), self.places.camera_spreads()["parts"]
		for name in ("auto plunger coil lug", "mine motor", "mine opto board"):
			x, y = self.places._camera_place("", name, "observed")[1]
			before, found, after = note.partition(f"({x:g}, {y:g})")
			self.assertTrue(found, f"the note does not give {name} at ({x:g}, {y:g})")
			self.assertIn(f" {spreads[name]['worst']:g} ", after[:200], name)

	def test_every_playfield_part_of_the_drawings_is_checked_or_explained(self) -> None:
		seed = load_json(ROOT / self.places.CALLOUT_SEED)
		expected = {
			identifier for identifier in self.placements
			if not identifier.startswith(("lamp.", "gi."))
		}
		self.assertEqual(expected, set(seed["checks"]) | set(seed["not_checked"]))
		self.assertFalse(set(seed["checks"]) & set(seed["not_checked"]))

	def test_retained_pictures_match_their_hashes(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
		self.places.verify_retained()


class CactusCanyonCatalogReconciliationTests(unittest.TestCase):
	def test_catalog_binds_every_cc_driver_to_this_definition(self) -> None:
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		by_id = {record["id"]: record for record in catalog["drivers"]}
		for driver_id in DRIVER_IDS:
			self.assertIn(driver_id, by_id)
			record = by_id[driver_id]
			self.assertEqual("bally.cactus-canyon.1998", record["machine_id"])
			self.assertEqual("machines/partial/bally/cactus-canyon-1998.json", record["definition"])
			self.assertEqual("partial", record["coverage_status"])
			self.assertEqual("cc_13", record["root_driver"])


if __name__ == "__main__":
	unittest.main()

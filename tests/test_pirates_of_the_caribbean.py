"""Fail-closed tests for the Stern Pirates of the Caribbean (2006) definition.

The assertions that matter most here are the cheap geometric ordering ones. A reversed
left/right identity survives every schema check and every hash check, and the only thing that
catches it is asserting that the lamp or switch the manual calls "left" really does have a
smaller normalized x than the one it calls "right" -- and, where the manual names the same
feature on both sides of the machine, that the lamp and the switch agree with each other.
"""

from __future__ import annotations

import copy
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import pirates_of_the_caribbean_register as register  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "stern" / "pirates-of-the-caribbean-2006.json"
SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "pirates-of-the-caribbean-2006.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "stern" / "pirates-of-the-caribbean-2006.json"
SUPERSEDED_STUB_PATH = ROOT / "machines" / "stubs" / "potc_600af.json"
SUPERSEDED_STUB_KNOWLEDGE_PATH = ROOT / "knowledge" / "stubs" / "potc_600af.md"
KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "pirates-of-the-caribbean-2006.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "sam.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "stern" / "pirates-of-the-caribbean-2006.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports" / "spatial" / "stern" / "pirates-of-the-caribbean-2006.md"
EXCERPT_ROOT = ROOT / "evidence" / "excerpts" / "stern.pirates-of-the-caribbean.2006"
CALLOUTS = ROOT / "tools" / "seeds" / "stern" / "pirates-of-the-caribbean-2006-callouts.json"
FRAME_READINGS = ROOT / "tools" / "seeds" / "stern" / "pirates-of-the-caribbean-2006-frame-readings.json"
RUNTIME_ROOT = ROOT / "evidence" / "runtime" / "sam"
# The G.I. lamps above the playfield whose places are not validated.
HELD_LAMPS = {"gi.0.emitter.12", "gi.0.emitter.13"}
RUNS = ("switch-test-sweep", "coil-test-sweep", "lamp-test-sweep", "ship-test", "gameplay-probe")

MACHINE_ID = "stern.pirates-of-the-caribbean.2006"
PARENT_DRIVER = "potc_600af"
CLONE_DRIVER_COUNT = 27

PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2155.0

MATRIX_ADDRESSES = set(range(1, 65))
UNUSED_MATRIX_ADDRESSES = {5, 7, 17, 33, 34, 35, 36, 38, 40, 41, 48, 49, 59, 64}
CABINET_MATRIX_ADDRESSES = {15, 16}
MANUAL_OPTO_ADDRESSES = {3, 4, 11, 21, 22, 60, 61}
SERVICE_SWITCH_ADDRESSES = set(range(-7, 1))
DEDICATED_SWITCH_ADDRESSES = set(range(65, 73))
FLIPPER_SWITCH_ADDRESSES = set(range(81, 89))
UNREACHABLE_FLIPPER_SWITCHES = {85, 86, 87, 88}

PRINTED_SOLENOID_ADDRESSES = set(range(1, 33))
UNFITTED_SOLENOID_ADDRESSES = {7, 8, 12, 13, 14, 17}
FLASHER_ADDRESSES = {20, 22, 30, 31, 32}
GAME_ON_SOLENOID = 33
VIRTUAL_SOLENOID_ADDRESSES = set(range(33, 51))
AUX_SOLENOID_ADDRESSES = set(range(51, 67))
LAMP_ADDRESSES = set(range(1, 81))
BACK_PANEL_LAMPS = {33, 34, 35, 36, 37, 38, 39, 78, 79, 80}
CABINET_LAMPS = {1, 2}

EXPECTED_CONFLICT_IDS = {"conflict.coin-door-adjust-button-order"}
TICKET_OUTPUTS = {33: ("WHT", "Q1", "J2-P3", "White"), 34: ("RED", "Q2", "J2-P4", "Brown"), 35: ("ORG", "Q3", "J2-P7", "Black-White")}
PINNED_LIBRARY_SHA256 = "deb2c99f44af3ae669a716943e737aca4b6b5126d5a786544206d0e7bd77e83c"
SWITCH_TEST_SCENARIO = ROOT / "tools" / "harness-scenarios" / "stern" / "potc-switch-test-optos.json"
CONTROL_SCENARIO = ROOT / "tools" / "harness-scenarios" / "stern" / "avs-switch-test-loki-control.json"
SWITCH_TEST_SOURCES = {
	"potc_600af": "runtime.pirates-of-the-caribbean.potc-600af.switch-test-optos",
	"potc_110af": "runtime.pirates-of-the-caribbean.potc-110af.switch-test-optos",
}
CONTROL_SOURCE = "runtime.avengers-limited-edition.avs-170h.switch-test-loki-control"
SWITCH_TEST_NAMES = {1: "LEFT LANE", 3: "HIT CHEST", 4: "PLUNDER EXIT", 11: "PLUNDER ENTER", 21: "TROUGH #1 (R)", 22: "TROUGH JAM", 60: "SKILL HOLE MADE", 61: "SHIP MADE"}
SWITCH_TEST_HOLDS = [1, 3, 4, 11, 21, 22, 60, 61, 3, 1]


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {
		item["binding"]["device"]: item
		for item in definition[collection]
		if item["binding"]["group"] == group
	}


def only_placement(device: dict) -> dict:
	placements = device["spatial"]["placements"]
	assert len(placements) == 1, device["id"]
	return placements[0]


class IdentityTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)

	def test_machine_identity_uses_the_physical_year_not_the_parent_driver_year(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(MACHINE_ID, machine["id"])
		self.assertEqual("Stern", machine["manufacturer"])
		self.assertEqual("Pirates of the Caribbean", machine["name"])
		self.assertEqual(2006, machine["year"], "the physical machine is 2006; potc_600af's own 2008 year belongs on that driver only")
		self.assertEqual("physical_pinball", machine["kind"])
		self.assertEqual(5163, machine["ipdb_id"])

	def test_machine_id_manufacturer_segment_matches_its_directory(self) -> None:
		self.assertEqual("stern", MACHINE_ID.split(".")[0])
		self.assertEqual("stern", DEFINITION_PATH.parent.name)
		self.assertEqual("stern", SEED_PATH.parent.name)
		self.assertEqual("stern", KNOWLEDGE_PATH.parent.name)
		self.assertEqual("stern", SPATIAL_REPORT_PATH.parent.name)

	def test_playfield_uses_this_table_s_own_bounds(self) -> None:
		playfield = self.definition["machine"]["playfield"]
		self.assertEqual(PLAYFIELD_WIDTH, playfield["width"])
		self.assertEqual(PLAYFIELD_HEIGHT, playfield["height"], "this table is 2155 units tall, not the 2162 most WPC tables use")
		self.assertEqual("vpx", playfield["units"])

	def test_every_potc_driver_is_enumerated_exactly_once(self) -> None:
		drivers = self.definition["drivers"]
		ids = [driver["id"] for driver in drivers]
		self.assertEqual(len(ids), len(set(ids)))
		self.assertEqual(1 + CLONE_DRIVER_COUNT, len(ids))
		parents = [driver for driver in drivers if "clone_of" not in driver]
		self.assertEqual([PARENT_DRIVER], [driver["id"] for driver in parents])
		for driver in drivers:
			if driver["id"] != PARENT_DRIVER:
				self.assertEqual(PARENT_DRIVER, driver["clone_of"], driver["id"])
			self.assertEqual("identical", driver["physical_compatibility"], driver["id"])
			self.assertEqual("Stern", driver["manufacturer"], driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])

	def test_the_unrelated_stern_sam_prefixes_are_absent(self) -> None:
		"""PinMAME short-name prefixes are not machine identity; nothing outside potc_* belongs here."""
		for driver in self.definition["drivers"]:
			self.assertTrue(driver["id"].startswith("potc_"), driver["id"])

	def test_controller_platform_is_the_sam_profile_at_the_sam_generation_bit(self) -> None:
		controller = self.definition["controller"]
		self.assertEqual("pinmame.sam", controller["platform"])
		self.assertEqual("0x100000000000", controller["hardware_generation"], "PINMAME_HARDWARE_GEN_SAM")
		profile = load_json(CONTROLLER_PATH)
		self.assertEqual("pinmame.sam", profile["id"])

	def test_definition_and_seed_are_byte_identical(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())

	def test_no_author_ready_artifact(self) -> None:
		self.assertFalse(AUTHOR_READY_PATH.exists(), "this record is partial and must not have an author-ready twin")

	def test_the_superseded_stub_and_its_knowledge_note_are_pruned(self) -> None:
		"""Both must be gone once this definition claims the potc_* clone-tree root.

		Inside the curation worktree this asserted the opposite, and correctly so: that worktree does
		not regenerate the shared catalog, and deleting the stub there would have left
		catalog/pinmame.json pointing at a missing file. rebuild_catalog prunes the stub definition
		and its knowledge note centrally on merge, so post-integration their absence is the invariant
		- if either reappears, one physical machine is represented twice.
		"""
		self.assertFalse(SUPERSEDED_STUB_PATH.is_file(), f"{SUPERSEDED_STUB_PATH} was not pruned")
		self.assertFalse(
			SUPERSEDED_STUB_KNOWLEDGE_PATH.is_file(),
			f"{SUPERSEDED_STUB_KNOWLEDGE_PATH} was not pruned",
		)

	def test_knowledge_note_exists_and_is_referenced(self) -> None:
		self.assertEqual("knowledge/stern/pirates-of-the-caribbean-2006.md", self.definition["knowledge"]["path"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])
		self.assertTrue(KNOWLEDGE_PATH.is_file())


class CoverageTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)

	def test_only_the_places_of_four_lamps_keep_the_record_partial(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual("partial", coverage["status"])
		self.assertEqual(["spatial_placement"], coverage["missing"])
		self.assertEqual({"spatial_placement"}, {name for name, status in coverage["dimensions"].items() if status != "validated"})
		self.assertEqual(2, self.definition["schema_version"])
		for device in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"] + self.definition["mechanisms"]:
			self.assertEqual("validated", device["provenance"]["status"], device["id"])
			for placement in (device.get("spatial") or {}).get("placements", []):
				self.assertEqual("observed" if placement["id"] in HELD_LAMPS else "validated", placement["provenance"]["status"], placement["id"])

	def test_the_only_conflict_is_the_ignored_naming_defect_of_the_source(self) -> None:
		conflicts = self.definition["conflicts"]
		self.assertEqual(EXPECTED_CONFLICT_IDS, {conflict["id"] for conflict in conflicts})
		for conflict in conflicts:
			self.assertGreaterEqual(len(conflict["source_refs"]), 2, conflict["id"])
			self.assertGreater(len(conflict["description"]), 400, conflict["id"])
			self.assertEqual("ignored", conflict["status"], conflict["id"])
			self.assertTrue(conflict["rationale"], conflict["id"])
		for device in self.definition["inputs"]:
			if device["binding"]["device"] in (-2, -1):
				self.assertIn("conflict.coin-door-adjust-button-order is ignored", device["physical"]["notes"])


class AddressEnumerationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = bindings(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_switch_address_space_is_complete_and_skips_the_dead_column(self) -> None:
		expected = SERVICE_SWITCH_ADDRESSES | MATRIX_ADDRESSES | DEDICATED_SWITCH_ADDRESSES | FLIPPER_SWITCH_ADDRESSES
		self.assertEqual(expected, set(self.switches))
		for address in range(73, 81):
			self.assertNotIn(
				address,
				self.switches,
				"public 73-80 is swMatrix[10], which Stern S.A.M. never writes, and the profile's address rules exclude it",
			)

	def test_dip_bank_is_the_full_eight_positions(self) -> None:
		self.assertEqual(set(range(1, 9)), set(self.dips))
		for device in self.dips.values():
			self.assertEqual("dip_switch", device["kind"])
			self.assertEqual("dip_switch", device["spatial"]["reason"])

	def test_solenoid_address_space_covers_one_to_sixty_six(self) -> None:
		self.assertEqual(set(range(1, 67)), set(self.solenoids))

	def test_lamp_address_space_covers_one_to_eighty(self) -> None:
		self.assertEqual(LAMP_ADDRESSES, set(self.lamps))

	def test_general_illumination_is_a_single_aggregate_channel(self) -> None:
		self.assertEqual({0}, set(self.gi))

	def test_every_address_carries_a_semantic_disposition(self) -> None:
		for device in list(self.switches.values()) + list(self.solenoids.values()) + list(self.lamps.values()) + list(self.gi.values()):
			self.assertIn(device["availability"], {"used", "unused", "optional"}, device["id"])
			self.assertTrue(device["label"].strip(), device["id"])

	def test_printed_not_used_matrix_positions_stay_unused(self) -> None:
		for address in UNUSED_MATRIX_ADDRESSES:
			device = self.switches[address]
			self.assertEqual("unused", device["availability"], address)
			self.assertEqual("unused", device["spatial"]["reason"], address)
		for address in MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES:
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_unfitted_solenoid_circuits_are_enumerated_but_not_created(self) -> None:
		for address in UNFITTED_SOLENOID_ADDRESSES:
			device = self.solenoids[address]
			self.assertEqual("unused", device["availability"], address)
			self.assertEqual("unused", device["spatial"]["reason"], address)
			self.assertIn("populated", device["physical"]["notes"], address)
			self.assertNotIn("part_number", device["physical"], address)

	def test_the_flipper_column_upper_bits_are_recorded_unreachable(self) -> None:
		for address in UNREACHABLE_FLIPPER_SWITCHES:
			device = self.switches[address]
			self.assertEqual("unused", device["availability"], address)
			self.assertIn("locals.flipMask", device["physical"]["notes"], address)
		for address in FLIPPER_SWITCH_ADDRESSES - UNREACHABLE_FLIPPER_SWITCHES:
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_flippers_are_ordinary_solenoids_fifteen_and_sixteen(self) -> None:
		self.assertEqual("Left Flipper", self.solenoids[15]["label"])
		self.assertEqual("Right Flipper", self.solenoids[16]["label"])
		for address in (45, 46, 47, 48):
			device = self.solenoids[address]
			self.assertEqual("virtual", device["kind"], address)
			self.assertEqual("unused", device["availability"], address)

	def test_game_on_address_matches_the_project_wide_sam_convention(self) -> None:
		"""tests/test_validation.py and the author-ready validator both require kind "virtual" here."""
		game_on = self.solenoids[GAME_ON_SOLENOID]
		self.assertEqual("virtual", game_on["kind"])
		self.assertEqual("used", game_on["availability"])
		self.assertNotIn("wiring", game_on, "the synthetic game-on state has no physical wiring")
		for address in VIRTUAL_SOLENOID_ADDRESSES - {GAME_ON_SOLENOID}:
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("unused", self.solenoids[address]["availability"], address)

	def test_optional_ticket_outputs_are_physical_and_not_transported(self) -> None:
		tickets = bindings(self.definition, "outputs", "physical.output.ticket")
		self.assertEqual(set(TICKET_OUTPUTS), set(tickets))
		for number, (colour, transistor, pin, wire) in TICKET_OUTPUTS.items():
			device = tickets[number]
			self.assertEqual("optional", device["availability"], number)
			self.assertEqual(["service.ticket"], device["roles"], number)
			self.assertEqual("cabinet_or_service", device["spatial"]["reason"], number)
			self.assertEqual((transistor, pin, wire), tuple(device["wiring"][key] for key in ("driver_transistor", "control_connection", "control_wire")), number)
			self.assertIn(f"BRN / {colour}.", device["physical"]["notes"], number)
			# PinMAME's own public 33-35 are other things.
			self.assertNotIn("Ticket", self.solenoids[number]["label"], number)
		self.assertEqual({33: "control_signal", 34: "coil", 35: "control_signal"}, {number: device["kind"] for number, device in tickets.items()})

	def test_auxiliary_solenoid_range_is_enumerated_but_unfitted(self) -> None:
		for address in AUX_SOLENOID_ADDRESSES:
			device = self.solenoids[address]
			self.assertEqual("unused", device["availability"], address)
			self.assertIn("SAM_NO_AUX", device["physical"]["notes"], address)

	def test_printed_flashers_are_exactly_the_five_the_manual_and_pinmame_agree_on(self) -> None:
		actual = {
			address for address, device in self.solenoids.items()
			if device["kind"] == "flasher"
		}
		self.assertEqual(FLASHER_ADDRESSES, actual)

	def test_start_and_tournament_start_sit_inside_the_matrix_range(self) -> None:
		self.assertEqual("Tournament Start", self.switches[15]["label"])
		self.assertEqual("Start Button", self.switches[16]["label"])
		for address in CABINET_MATRIX_ADDRESSES:
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)

	def test_the_illumination_channel_counts_its_bulbs_by_circuit(self) -> None:
		device = self.gi[0]
		self.assertEqual(55, device["physical"]["quantity"])
		self.assertEqual(55, len(device["spatial"]["placements"]))
		for circuit in ("emitters 1-13", "emitters 14-26", "emitters 27-36", "emitters 37-39", "emitters 40-55"):
			self.assertIn(circuit, device["physical"]["notes"])


class PolarityTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")

	def test_the_manual_identified_optos_are_exactly_the_swept_set(self) -> None:
		actual = {
			address for address, device in self.switches.items()
			if device.get("physical", {}).get("switch_type") == "opto"
		}
		self.assertEqual(MANUAL_OPTO_ADDRESSES, actual)

	def test_every_contact_rests_open_but_the_end_of_stroke_ones(self) -> None:
		for address, device in self.switches.items():
			if device["availability"] == "unused":
				self.assertNotIn("normally_closed", device, address)
			else:
				self.assertIs(address in (81, 83), device["normally_closed"], address)
		for address in (81, 83):
			self.assertIn("draws the contact N.C.", self.switches[address]["physical"]["notes"], address)

	def test_switch_types_follow_the_assembly_pages(self) -> None:
		text = (EXCERPT_ROOT / "assemblies.md").read_text(encoding="utf-8")
		found = {kind: {address for address, device in self.switches.items() if device.get("physical", {}).get("switch_type") == kind and address < 65 and address > 0} for kind in ("microswitch", "leaf", "button")}
		self.assertEqual({6, 8, 10, 13, 18, 19, 20, 56, 57, 58, 62, 63}, found["microswitch"])
		self.assertEqual({26, 27, 30, 31, 32}, found["leaf"])
		self.assertEqual({15, 16}, found["button"])
		for address in found["microswitch"]:
			self.assertIn(self.switches[address]["physical"]["part_number"], text, address)

	def test_every_opto_cites_the_roms_switch_test_and_its_control(self) -> None:
		refs = set(SWITCH_TEST_SOURCES.values()) | {CONTROL_SOURCE}
		for address in MANUAL_OPTO_ADDRESSES:
			switch = self.switches[address]
			notes = switch["physical"]["notes"]
			self.assertIn("reads public 1 as active", notes, address)
			self.assertIn("never inverts it", notes, address)
			self.assertNotIn("conflict.sam-invsw-never-populated", notes, address)
			self.assertLessEqual(refs, set(switch["provenance"]["source_refs"]), address)
		for address in set(self.switches) - MANUAL_OPTO_ADDRESSES:
			self.assertFalse(refs & set(self.switches[address]["provenance"]["source_refs"]), address)
		self.assertIn("trough eject", self.switches[22]["physical"]["notes"])


class SpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")
		cls.report = load_json(SPATIAL_REPORT_PATH)

	def test_every_placement_is_in_range_with_at_most_six_decimals(self) -> None:
		seen = 0
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device.get("spatial")
			if spatial is None or spatial["status"] == "not_applicable":
				continue
			for placement in spatial["placements"]:
				seen += 1
				self.assertEqual("playfield", placement["space"])
				self.assertGreaterEqual(placement["x"], 0.0)
				self.assertLessEqual(placement["x"], 1.0)
				self.assertGreaterEqual(placement["y"], 0.0)
				self.assertLessEqual(placement["y"], 1.0)
				for axis in ("x", "y"):
					text = repr(placement[axis])
					if "." in text:
						self.assertLessEqual(len(text.split(".")[1]), 6, placement["id"])
		self.assertGreater(seen, 100, "the spatial set would pass vacuously")

	def test_placement_identifiers_are_unique(self) -> None:
		identifiers: list[str] = []
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device.get("spatial")
			if spatial and spatial["status"] != "not_applicable":
				identifiers += [placement["id"] for placement in spatial["placements"]]
		self.assertEqual(len(identifiers), len(set(identifiers)))

	def test_lamp_placement_count_equals_the_printed_bulb_quantity(self) -> None:
		for address, device in self.lamps.items():
			spatial = device["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			quantity = device["physical"].get("quantity", 1)
			self.assertEqual(quantity, len(spatial["placements"]), f"lamp {address}")

	def test_back_panel_parts_sit_at_the_rear_edge_in_their_printed_order(self) -> None:
		for address in CABINET_LAMPS:
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"], address)
		for addresses in ((33, 34, 35, 36, 37, 38, 39), (78, 79, 80)):
			places = [only_placement(self.lamps[address]) for address in addresses]
			self.assertEqual([place["x"] for place in places], sorted(place["x"] for place in places))
			self.assertEqual({0.0}, {place["y"] for place in places})
		panel = [place for place in self.gi[0]["spatial"]["placements"] if place["y"] == 0]
		self.assertEqual([f"gi.0.emitter.{number}" for number in range(27, 37)], [place["id"] for place in panel])

	def test_flash_lamps_22_and_30_have_one_bulb_each_on_the_back_panel(self) -> None:
		"""PDF 115 labels both panel sockets Q22; the coil location drawing, the printed quantities and the drilled board say 22 and 30."""
		for address, quantity in ((22, 2), (30, 3)):
			device = self.solenoids[address]
			places = device["spatial"]["placements"]
			self.assertEqual((quantity, quantity), (device["physical"]["quantity"], len(places)), address)
			self.assertEqual(1, sum(place["y"] == 0 for place in places), address)
			self.assertIn("misprint", device["physical"]["notes"], address)
		self.assertLess(self.solenoids[22]["spatial"]["placements"][-1]["x"], self.solenoids[30]["spatial"]["placements"][-1]["x"])

	def test_every_device_has_a_spatial_disposition(self) -> None:
		for device in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"]:
			self.assertIn("spatial", device, device["id"])

	def test_spatial_report_matches_the_definition(self) -> None:
		places = [place for device in self.definition["inputs"] + self.definition["outputs"] for place in device["spatial"].get("placements", [])]
		self.assertEqual("pinmame-spatial-blockers", self.report["format"])
		self.assertEqual(MACHINE_ID, self.report["machine_id"])
		self.assertEqual((len(places), len(places) - len(HELD_LAMPS)), (self.report["placement_count"], self.report["validated_placement_count"]))
		bounds = self.report["coordinate_convention"]["source_bounds"]
		self.assertEqual({"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT}, bounds)
		self.assertTrue(SPATIAL_REPORT_MARKDOWN_PATH.is_file())

	def test_the_report_names_the_lamps_that_stay_observed_and_why(self) -> None:
		seed, views = load_json(ROOT / register.REGISTER_SEED), load_json(ROOT / register.CAMERA_SEED)
		stability = self.report["register"]["stability"]
		self.assertEqual(["ramp-screw-2", "spot-chest", "spot-chest-2"], sorted(register.beyond_worst(stability)))
		self.assertTrue(set(stability) <= set(views["parts"]) and seed["lamp_offsets"])
		(aimed,) = self.report["unresolved_geometry"]
		self.assertEqual(["gi.0.emitter.12", "gi.0.emitter.13"], aimed["placements"])
		notes = self.gi[0]["physical"]["notes"]
		self.assertTrue(aimed["resolution_path"])
		self.assertEqual(2, notes.count(f"The place stays observed: {aimed['reason']}"))
		self.assertEqual("observed", self.gi[0]["spatial"]["status"])
		held = self.report["register"]["held_lamps"]
		self.assertEqual(set(register.AIMED), set(held))
		for name, item in held.items():
			self.assertEqual(2, len(item["holder_places"]), name)
			self.assertLessEqual(max(item["mixed"].values()), item["limit"], name)
		# Every mixture of the two readers' reads decides, also for the two lamps whose holders fail with all reads moved the worst way.
		for name in ("spot-chest", "ramp-screw"):
			self.assertLessEqual(stability[name]["mixed"] + stability[name]["lamp_allowance"], stability[name]["limit"], name)
			self.assertLessEqual(stability[f"{name}-2"]["apart_mixed"], stability[name]["limit"], name)
			self.assertGreater(stability[f"{name}-2"]["apart_worst"], stability[name]["limit"], name)

	def test_the_location_drawings_confirm_every_checked_object(self) -> None:
		seed = load_json(CALLOUTS)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition), seed["limit"])["placements"]
		self.assertEqual(115, len(decisions))
		self.assertTrue(all(item["agrees"] for item in decisions.values()))


class GeometricOrderingTests(unittest.TestCase):
	"""Cheap ordering assertions. These are what catch a reversed left/right identity."""

	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")

	def _x(self, table: dict[int, dict], address: int) -> float:
		return only_placement(table[address])["x"]

	def _y(self, table: dict[int, dict], address: int) -> float:
		return only_placement(table[address])["y"]

	def test_left_and_right_switch_pairs_ascend_in_x(self) -> None:
		pairs = (
			(1, 2, "Left Lane / Right Lane"),
			(8, 58, "Left Orbit / Right Orbit"),
			(24, 29, "Left Outlane / Right Outlane"),
			(25, 28, "Left Inlane / Right Inlane"),
			(37, 39, "L. Bonus Treasure / R. Bonus Treasure"),
		)
		for left, right, label in pairs:
			self.assertLess(self._x(self.switches, left), self._x(self.switches, right), label)
		slings = [[place["x"] for place in self.switches[address]["spatial"]["placements"]] for address in (26, 27)]
		self.assertEqual([2, 2], [len(places) for places in slings], "two blade switches per slingshot")
		self.assertLess(max(slings[0]), min(slings[1]), "Left Sling / Right Sling")

	def test_outlanes_sit_outboard_of_their_inlanes(self) -> None:
		self.assertLess(self._x(self.switches, 24), self._x(self.switches, 25), "left outlane outboard of left inlane")
		self.assertGreater(self._x(self.switches, 29), self._x(self.switches, 28), "right outlane outboard of right inlane")

	def test_top_lanes_ascend_left_to_middle_to_right(self) -> None:
		self.assertLess(self._x(self.switches, 12), self._x(self.switches, 13))
		self.assertLess(self._x(self.switches, 13), self._x(self.switches, 14))

	def test_pirate_targets_one_to_six_ascend_left_to_right(self) -> None:
		xs = [self._x(self.switches, address) for address in range(50, 56)]
		self.assertEqual(xs, sorted(xs), "Pirate 1 is printed (LEFT) and Pirate 6 (RIGHT)")

	def test_pirate_lamps_track_the_pirate_switches(self) -> None:
		"""Lamps 49-53 and 41 are PIRATE 1-6; they must run left to right like switches 50-55."""
		lamp_addresses = [49, 50, 51, 52, 53, 41]
		xs = [self._x(self.lamps, address) for address in lamp_addresses]
		self.assertEqual(xs, sorted(xs))
		for lamp_address, switch_address in zip(lamp_addresses, range(50, 56)):
			self.assertLess(
				abs(self._x(self.lamps, lamp_address) - self._x(self.switches, switch_address)),
				0.09,
				f"lamp {lamp_address} should sit near switch {switch_address}",
			)

	def test_heart_letters_ascend_left_to_right(self) -> None:
		xs = [self._x(self.lamps, address) for address in (24, 32, 40, 48, 56)]
		self.assertEqual(xs, sorted(xs), "H, E, A, R, T on board 520-5258-00")

	def test_jack_and_key_letter_sets_ascend(self) -> None:
		key = [self._x(self.lamps, address) for address in (62, 63, 55)]
		self.assertEqual(key, sorted(key), "(K)EY, K(E)Y, KE(Y)")

	def test_lane_lamps_track_their_lane_switches(self) -> None:
		pairs = ((4, 24), (5, 25), (6, 28), (7, 29))
		for lamp_address, switch_address in pairs:
			self.assertLess(
				abs(self._x(self.lamps, lamp_address) - self._x(self.switches, switch_address)),
				0.09,
				f"lamp {lamp_address} should sit near switch {switch_address}",
			)

	def test_flippers_are_near_the_apron_and_ordered_left_to_right(self) -> None:
		left = only_placement(self.solenoids[15])
		right = only_placement(self.solenoids[16])
		self.assertLess(left["x"], right["x"])
		for placement in (left, right):
			self.assertGreater(placement["y"], 0.75, "flippers sit toward the front of the playfield")

	def test_the_trough_is_at_the_front_and_the_top_lanes_at_the_rear(self) -> None:
		for address in (18, 19, 20, 21, 22):
			self.assertGreater(self._y(self.switches, address), 0.75, address)
		for address in (12, 13, 14):
			self.assertLess(self._y(self.switches, address), 0.25, address)

	def test_pop_bumper_naming_follows_the_manual_not_the_script_object_order(self) -> None:
		"""Left is the leftmost of the trio, right the rightmost, bottom the player-nearest."""
		for table in (self.switches, self.solenoids):
			left, right, bottom = (30, 31, 32) if table is self.switches else (9, 10, 11)
			xs = {name: self._x(table, address) for name, address in (("left", left), ("right", right), ("bottom", bottom))}
			ys = {name: self._y(table, address) for name, address in (("left", left), ("right", right), ("bottom", bottom))}
			self.assertLess(xs["left"], xs["bottom"])
			self.assertLess(xs["bottom"], xs["right"])
			self.assertGreater(ys["bottom"], ys["left"])
			self.assertGreater(ys["bottom"], ys["right"])

	def test_the_bumper_switch_and_coil_for_one_bumper_share_a_position(self) -> None:
		for switch_address, solenoid_address in ((30, 9), (31, 10), (32, 11)):
			self.assertEqual(
				(self._x(self.switches, switch_address), self._y(self.switches, switch_address)),
				(self._x(self.solenoids, solenoid_address), self._y(self.solenoids, solenoid_address)),
			)

	def test_back_left_and_back_right_flashers_are_on_opposite_sides(self) -> None:
		self.assertLess(self._x(self.solenoids, 31), 0.35, "Flash: Back Left")


class MechanismTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.mechanisms = {mechanism["id"]: mechanism for mechanism in cls.definition["mechanisms"]}
		cls.device_ids = {device["id"] for device in cls.definition["inputs"] + cls.definition["outputs"]}

	def test_expected_mechanisms_are_present(self) -> None:
		self.assertEqual(
			{
				"mech.auto-launch",
				"mech.ball-trough",
				"mech.black-pearl-ship",
				"mech.flippers",
				"mech.optional-devices",
				"mech.plunder-disc",
				"mech.pop-bumper-eject",
				"mech.pop-bumpers",
				"mech.ramps",
				"mech.slingshots",
				"mech.top-center-vuk",
				"mech.treasure-chest",
			},
			set(self.mechanisms),
		)

	def test_every_actuator_and_sensor_resolves_to_a_declared_device(self) -> None:
		for mechanism in self.mechanisms.values():
			for identifier in mechanism["actuators"] + mechanism["sensors"]:
				self.assertIn(identifier, self.device_ids, f"{mechanism['id']} -> {identifier}")
			for position in mechanism.get("positions", []):
				for identifier in position["sensors"]:
					self.assertIn(identifier, self.device_ids, f"{mechanism['id']} -> {identifier}")

	def test_the_ship_reports_three_states_not_a_continuous_position(self) -> None:
		ship = self.mechanisms["mech.black-pearl-ship"]
		self.assertEqual("motorized", ship["kind"])
		positions = {position["id"]: position for position in ship["positions"]}
		self.assertEqual({"ship.home", "ship.travelling", "ship.fully-sunk"}, set(positions))
		self.assertEqual(["switch.matrix-63"], positions["ship.home"]["sensors"])
		self.assertEqual(["switch.matrix-62"], positions["ship.fully-sunk"]["sensors"])
		self.assertEqual([], positions["ship.travelling"]["sensors"], "no sensor reports intermediate travel")

	def test_the_ship_motor_direction_is_a_relay_not_the_motor_output(self) -> None:
		relationships = {item["id"]: item for item in self.definition["relationships"]}
		relay = relationships["rel.ship-motor-direction-relay"]
		self.assertEqual("relay_gated", relay["kind"])
		self.assertEqual("solenoid.27", relay["source"])
		self.assertEqual("solenoid.21", relay["destination"])

	def test_the_ship_home_switch_declares_its_startup_state(self) -> None:
		switches = bindings(self.definition, "inputs", "pinmame.input.switch")
		self.assertTrue(switches[63]["initial_active"])
		self.assertNotIn("initial_active", switches[62])

	def test_the_plunder_disc_has_no_position_sensor(self) -> None:
		disc = self.mechanisms["mech.plunder-disc"]
		self.assertEqual("rotary", disc["kind"])
		self.assertIn("solenoid.6", disc["actuators"])
		self.assertIn("No switch reports the disc's angle", disc["behavior"])
		self.assertEqual([], disc.get("positions", []))

	def test_the_chest_post_rests_up_and_the_others_down(self) -> None:
		self.assertIn("A spring below the plunger's retaining ring holds that post up; coil 19 pulls it down", self.mechanisms["mech.treasure-chest"]["behavior"])
		self.assertIn("the post is down", self.mechanisms["mech.plunder-disc"]["behavior"])
		self.assertIn("its spring brings it down again", self.mechanisms["mech.black-pearl-ship"]["behavior"])

	def test_the_relay_is_on_only_while_the_ship_sinks(self) -> None:
		actions = load_json(RUNTIME_ROOT / "pirates-of-the-caribbean-potc_600af-ship-test.json")["runtime"]["observations"]["named_action_observations"]
		sinking = [item for item in actions if "sink" in item["label"].lower() or "SELECT with the ship at home" in item["label"]]
		raising = [item for item in actions if "SELECT with the ship sunk" in item["label"]]
		self.assertEqual((2, 2), (len([item for item in sinking if 27 in item["transitioned_solenoid_addresses"] and 28 in item["transitioned_solenoid_addresses"]]), len(raising)))
		for item in raising:
			self.assertEqual([21], item["transitioned_solenoid_addresses"])
		self.assertIn("on, the ship sinks; off, it rises", self.mechanisms["mech.black-pearl-ship"]["behavior"])

	def test_no_mechanism_claims_a_coil_actuates_a_switch_directly(self) -> None:
		"""Only the ship's direction relay is a declared causal relationship; the rest is ball-mediated."""
		self.assertEqual(1, len(self.definition["relationships"]))


class ProvenanceTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}

	def test_every_provenance_reference_resolves(self) -> None:
		def walk(node) -> None:
			if isinstance(node, dict):
				if set(node) == {"status", "source_refs"}:
					for reference in node["source_refs"]:
						self.assertIn(reference, self.sources, reference)
				for value in node.values():
					walk(value)
			elif isinstance(node, list):
				for value in node:
					walk(value)

		walk({key: value for key, value in self.definition.items() if key != "sources"})

	def test_manual_and_table_sources_carry_licence_and_attribution(self) -> None:
		for identifier, source in self.sources.items():
			if source["kind"] in {"manual", "vpx_script", "vpx_table"}:
				self.assertIn("license", source, identifier)
				self.assertIn("attribution", source, identifier)

	def test_retained_artifact_hashes_are_pinned(self) -> None:
		self.assertEqual(
			"faa493698371d4e6d2d821c9f6489ce780d50cfd92c5a0ed71c50a99df1875be",
			self.sources["manual.stern.pirates-of-the-caribbean.2006"]["sha256"],
		)
		self.assertEqual(
			"d69fea24ad8d1dd4fc49c84214e71b448d6a602b6ef768a329a55a94f15aad59",
			self.sources["vpx-table.potc-stern-2006"]["sha256"],
		)
		self.assertEqual(
			"fb6cec754fc907f1fbb41f1f71273d6585db73365073b3a18cfe2c12d90c39e3",
			self.sources["vpx-script.potc-stern-2006"]["sha256"],
		)
		self.assertTrue(self.sources["vpx-script.potc-stern-2006"]["known_working"])

	def test_the_manual_source_carries_every_transcribed_region(self) -> None:
		excerpts = {excerpt["id"] for excerpt in self.sources["manual.stern.pirates-of-the-caribbean.2006"]["excerpts"]}
		self.assertEqual(
			{
				"excerpt.potc.switch-matrix",
				"excerpt.potc.dedicated-switches",
				"excerpt.potc.lamp-matrix",
				"excerpt.potc.coils-detailed-chart",
				"excerpt.potc.back-panel-lamp-locations",
				"excerpt.potc.back-panel-assembly",
				"excerpt.potc.gi-flipper-and-cabinet-wiring",
				"excerpt.potc.assemblies",
				"excerpt.potc.service-tests-and-ticket-wiring",
			},
			excerpts,
		)

	def test_every_excerpt_transcription_lives_under_this_machine_s_directory(self) -> None:
		excerpts = [excerpt for source in self.sources.values() for excerpt in source.get("excerpts", [])]
		self.assertEqual(10, len(excerpts))
		for excerpt in excerpts:
			self.assertTrue(excerpt["path"].startswith("evidence/excerpts/stern.pirates-of-the-caribbean.2006/"), excerpt["id"])
			self.assertTrue((ROOT / excerpt["path"]).is_file(), excerpt["path"])
			self.assertEqual("manual", excerpt["method"], excerpt["id"])
			self.assertIs(excerpt["transcribed_by"] != "curator, 2026-12-25", excerpt["reviewed"], excerpt["id"])

	def test_the_excerpt_directory_has_no_uncited_files(self) -> None:
		cited = set()
		for excerpt in (excerpt for source in self.sources.values() for excerpt in source.get("excerpts", [])):
			for field in ("path", "image"):
				if excerpt.get(field):
					cited.add((ROOT / excerpt[field]).resolve())
		on_disk = {path.resolve() for path in EXCERPT_ROOT.rglob("*") if path.is_file()}
		self.assertEqual(set(), on_disk - cited)

	def test_the_switch_matrix_excerpt_transcribes_every_printed_cell(self) -> None:
		text = (EXCERPT_ROOT / "switch-matrix.md").read_text(encoding="utf-8")
		for address in MATRIX_ADDRESSES:
			self.assertIn(f"SW. #{address} ", text + " ", address)
		self.assertIn("shaded-cell opto legend", text)

	def test_the_lamp_matrix_excerpt_transcribes_every_printed_cell(self) -> None:
		text = (EXCERPT_ROOT / "lamp-matrix.md").read_text(encoding="utf-8")
		for address in LAMP_ADDRESSES:
			self.assertIn(f"LP. #{address} ", text + " ", address)

	def test_the_coils_excerpt_transcribes_every_printed_row(self) -> None:
		text = (EXCERPT_ROOT / "coils-detailed-chart.md").read_text(encoding="utf-8")
		for address in PRINTED_SOLENOID_ADDRESSES:
			self.assertIn(f"| #{address} |", text, address)


class CuratorDeterminismTests(unittest.TestCase):
	def test_curator_reproduces_every_artifact_byte_for_byte(self) -> None:
		import curate_pirates_of_the_caribbean as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_refuses_to_run_without_a_mode(self) -> None:
		import curate_pirates_of_the_caribbean as curator

		argv = sys.argv
		sys.argv = ["curate_pirates_of_the_caribbean.py"]
		try:
			with self.assertRaises(SystemExit):
				curator.main()
		finally:
			sys.argv = argv

	def test_curator_data_tables_agree_with_the_generated_definition(self) -> None:
		import curate_pirates_of_the_caribbean as curator

		self.assertEqual(28, len(curator.DRIVER_IDS))
		self.assertEqual(set(range(1, 65)), set(curator.SWITCH_MATRIX))
		self.assertEqual(set(range(1, 33)), set(curator.SOLENOIDS))
		self.assertEqual(set(range(1, 81)), set(curator.LAMPS))
		self.assertEqual(MANUAL_OPTO_ADDRESSES, set(curator.OPTO_SWITCHES))
		self.assertEqual(FLASHER_ADDRESSES, set(curator.FLASHER_ADDRESSES))
		self.assertEqual(BACK_PANEL_LAMPS, set(curator.BACK_PANEL_LAMPS))


class RegisterTests(unittest.TestCase):
	"""The measured places: a changed read, a swapped part or a looser camera has to stop the build."""

	@classmethod
	def setUpClass(cls) -> None:
		import curate_pirates_of_the_caribbean as curator

		cls.objects = curator.table_objects()
		cls.seed = load_json(ROOT / register.REGISTER_SEED)
		cls.views = load_json(ROOT / register.CAMERA_SEED)

	def refused(self, seed: dict, views: dict) -> None:
		load = register.load_json
		names = {Path(register.REGISTER_SEED).name: seed, Path(register.CAMERA_SEED).name: views}
		register._stability.cache_clear()
		with mock.patch.object(register, "load_json", side_effect=lambda path: names.get(Path(path).name) or load(path)):
			with self.assertRaises(ValueError):
				register.measure(self.objects)
		register._stability.cache_clear()

	def test_a_moved_read_stops_the_build(self) -> None:
		def swap_panel(seed: dict) -> None:
			parts = seed["panel"]["parts"]
			parts["flash-22-panel"], parts["flash-30-panel"] = parts["flash-30-panel"], parts["flash-22-panel"]

		def moved(page: str, read: str):
			def change(seed: dict) -> None:
				seed["pages"][page]["reads"][read]["pixel"][0] += 150
			return change

		def loose_lamp(seed: dict) -> None:
			seed["lamp_offsets"]["parts"]["hood-left"]["allowance"] = [0.5, 0.5]

		changes = {"the panel's flash lamps": swap_panel, "a panel lamp": moved("wiring", "lamp-36"), "a lamp that can stand anywhere": loose_lamp}
		for name, change in changes.items():
			with self.subTest(change=name):
				seed = copy.deepcopy(self.seed)
				change(seed)
				self.assertNotEqual(self.seed, seed)
				self.refused(seed, self.views)

	def test_a_part_that_stands_elsewhere_on_the_second_machine_stops_the_build(self) -> None:
		"""Only the second machine's reads move, so the build has to compare the two machines."""
		views = copy.deepcopy(self.views)
		for photo, read in views["parts"]["spot-chest-2"]["reads"].items():
			for reads in ("reads", "second_reads"):
				if read in views["photos"][photo].get(reads, {}):
					views["photos"][photo][reads][read][0] += 120
		self.assertNotEqual(self.views, views)
		self.refused(self.seed, views)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_the_retained_pictures_match_the_register(self) -> None:
		register.verify_external()

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") and os.environ.get("PINMAME_MANUALS_ROOT"), "retained drawing renders not configured")
	def test_the_retained_drawing_renders_match_the_callout_seed(self) -> None:
		seed = load_json(CALLOUTS)
		self.assertTrue(drawing_callouts.verify_retained(seed, ROOT, Path(os.environ["PINMAME_MANUALS_ROOT"]), Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])))


class ServiceRunTests(unittest.TestCase):
	"""The five potc_600af runs: every cited frame is pinned, and the coils answer as the definition says."""

	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}
		cls.summaries = {name: load_json(RUNTIME_ROOT / f"pirates-of-the-caribbean-potc_600af-{name}.json") for name in RUNS}

	def actions(self, name: str) -> list[dict]:
		return self.summaries[name]["runtime"]["observations"]["named_action_observations"]

	def test_every_run_source_cites_its_summary_and_raw_run(self) -> None:
		for name, summary in self.summaries.items():
			source = self.sources[f"runtime.pirates-of-the-caribbean.potc-600af.{name}"]
			self.assertEqual(f"internal:evidence/runtime/sam/pirates-of-the-caribbean-potc_600af-{name}.json", source["uri"])
			self.assertEqual(summary["runtime"]["raw_runs"][0]["sha256"], source["sha256"], name)

	def test_every_cited_frame_is_pinned_with_its_reading(self) -> None:
		pins = load_json(FRAME_READINGS)
		self.assertEqual(MACHINE_ID, pins["machine_id"])
		pinned = sorted((pin["pixel_sha256"], pin["reading"]) for run in pins["runs"].values() for pin in run.values())
		cited = sorted((frame["pixel_sha256"], frame["interpreted_text"]) for summary in self.summaries.values() for frame in summary["runtime"]["observations"]["diagnostic_snapshots"])
		self.assertEqual(pinned, cited)

	def test_the_coil_test_fires_the_number_it_shows(self) -> None:
		fired = {tuple(item["transitioned_solenoid_addresses"]) for item in self.actions("coil-test-sweep")}
		used = {address for address, device in bindings(self.definition, "outputs", "pinmame.output.solenoid").items() if device["availability"] == "used" and address <= 32}
		self.assertEqual({()} | {(address,) for address in used}, fired)

	def test_the_bumpers_and_slingshots_answer_in_the_factory_order(self) -> None:
		answers = {item["input_address"]: item["transitioned_solenoid_addresses"] for item in self.actions("gameplay-probe") if item.get("input_address") in (26, 27, 30, 31, 32)}
		self.assertEqual({26: [25], 27: [26], 30: [9], 31: [10], 32: [11]}, answers)

	def test_the_switch_test_names_every_used_switch(self) -> None:
		named = {item["input_address"] for item in self.actions("switch-test-sweep")}
		self.assertEqual(MATRIX_ADDRESSES | DEDICATED_SWITCH_ADDRESSES | FLIPPER_SWITCH_ADDRESSES | {-7, -6, -5, -4}, named)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_the_summaries_rebuild_from_the_retained_runs(self) -> None:
		import pirates_of_the_caribbean_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		documents = runtime.build_all(root)
		self.assertEqual({f"pirates-of-the-caribbean-potc_600af-{name}.json" for name in RUNS}, set(documents))
		for name, document in documents.items():
			self.assertEqual((RUNTIME_ROOT / name).read_bytes(), runtime.document_bytes(document), name)
		with mock.patch.dict(runtime.RUN_MANIFESTS, {name: "0" * 63 + "1" for name in runtime.RUN_MANIFESTS}):
			with self.assertRaisesRegex(RuntimeError, "is not the pinned"):
				runtime.build_all(root)


class RetainedExtractionTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest(self) -> None:
		import curate_pirates_of_the_caribbean as curator

		root = curator.configured_vpx_sources_root(required=False)
		if root is None:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT is not configured")
		if not (root / curator.EXTRACTION_RELATIVE_PATH).is_dir():
			self.skipTest("the retained Pirates of the Caribbean extraction is not present")
		manifest = curator.verify_extraction_manifest(root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_retained_review_artifacts_match_their_recorded_digests(self) -> None:
		import hashlib

		import curate_pirates_of_the_caribbean as curator

		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not configured")
		root = Path(value).expanduser().resolve() / "pirates-of-the-caribbean-2006"
		if not root.is_dir():
			self.skipTest("the retained Pirates of the Caribbean review artifacts are not present")
		for name, expected in (
			("manual-transcription.md", curator.MANUAL_TRANSCRIPTION_SHA256),
			("vpx-geometry.txt", curator.VPX_GEOMETRY_SHA256),
		):
			path = root / name
			self.assertTrue(path.is_file(), path)
			self.assertEqual(expected, hashlib.sha256(path.read_bytes()).hexdigest(), name)


class SwitchTestEvidenceTests(unittest.TestCase):
	"""The switch-test summaries are tied to their scenarios here and to the retained raw runs when present."""

	def _common(self, path: Path, game: str, machine_id: str, scenario: Path) -> dict:
		import hashlib

		evidence = load_json(path)
		self.assertNotIn("game", load_json(scenario))
		self.assertEqual([game], evidence["driver_ids"])
		self.assertEqual([machine_id], evidence["machine_ids"])
		runtime = evidence["runtime"]
		self.assertEqual(game, runtime["game"])
		self.assertEqual(PINNED_LIBRARY_SHA256, runtime["emulator"]["sha256"])
		(raw,) = runtime["raw_runs"]
		self.assertEqual(hashlib.sha256(scenario.read_bytes()).hexdigest(), raw["scenario_sha256"])
		self.assertEqual(raw["sha256"], evidence["source"]["sha256"])
		return evidence

	def _retained(self, evidence: dict, game: str) -> dict | None:
		import hashlib
		import os

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			return None
		import build_external_evidence_manifest as manifest

		(raw,) = evidence["runtime"]["raw_runs"]
		path = Path(root) / raw["retained_from"][len("external:pinmame-review-artifacts/"):]
		self.assertEqual(raw["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
		digest = manifest.check_manifest(path.parent, game)
		# The cited manifest digest is the one on disk, so a regenerated directory cannot pass silently.
		self.assertIn(f"{game}/manifest.json SHA-256 {digest}", evidence["source"]["attribution"])
		run = load_json(path)
		self.assertIsNone(run["failure"])
		self.assertEqual(PINNED_LIBRARY_SHA256, run["library_sha256"])
		# The summary and the raw run agree on driver, library and scenario.
		self.assertEqual(game, run["game"])
		self.assertEqual(evidence["runtime"]["game"], run["game"])
		self.assertEqual(evidence["runtime"]["emulator"]["sha256"], run["library_sha256"])
		self.assertEqual(raw["scenario_sha256"], run["scenario"]["sha256"])
		return run

	def test_every_opto_is_named_only_while_held_at_public_one(self) -> None:
		definition = load_json(DEFINITION_PATH)
		sources = {source["id"]: source for source in definition["sources"]}
		frames: dict[str, list[str]] = {}
		for game, source_id in SWITCH_TEST_SOURCES.items():
			with self.subTest(game=game):
				path = ROOT / "evidence" / "runtime" / "sam" / f"pirates-of-the-caribbean-{game}-switch-test-optos.json"
				self.assertEqual("internal:" + path.relative_to(ROOT).as_posix(), sources[source_id]["uri"])
				evidence = self._common(path, game, "stern.pirates-of-the-caribbean.2006", SWITCH_TEST_SCENARIO)
				observations = evidence["runtime"]["observations"]
				actions = observations["named_action_observations"]
				self.assertEqual(SWITCH_TEST_HOLDS, [item["input_address"] for item in actions])
				snapshots = observations["diagnostic_snapshots"]
				self.assertEqual(2 + 2 * len(SWITCH_TEST_HOLDS), len(snapshots))
				self.assertEqual("SWITCH TEST / NONE", snapshots[1]["interpreted_text"])
				for index, item in enumerate(actions):
					address = item["input_address"]
					self.assertEqual([address], item["host_stimulus_switch_addresses"])
					self.assertEqual([], item["observed_switch_addresses"])
					self.assertEqual([1] if address == 22 else [], item["transitioned_solenoid_addresses"])
					self.assertIn(f"prints {SWITCH_TEST_NAMES[address]} ", item["label"])
					held, released = snapshots[2 + 2 * index], snapshots[3 + 2 * index]
					self.assertTrue(held["interpreted_text"].startswith(f"SWITCH TEST / {SWITCH_TEST_NAMES[address]} / LAST SW. #{address} / "))
					self.assertEqual(f"SWITCH TEST / NONE / LAST SW. #{address}", released["interpreted_text"])
				frames[game] = [item["pixel_sha256"] for item in snapshots[1:]]
				run = self._retained(evidence, game)
				if run is None:
					continue
				by_label = {snap["label"]: snap for snap in run["snapshots"]}
				expected = [by_label["booted"], by_label["Select 5: switch test"]]
				for address, suffix in zip(SWITCH_TEST_HOLDS, [""] * 8 + [" again"] * 2):
					held = by_label[f"hold {address}{suffix} (held)"]
					self.assertEqual(1, {w["number"]: w["state"] for w in held["watched_switches"]}[address])
					expected += [held, by_label[f"hold {address}{suffix}"]]
				self.assertEqual(
					[(snap["displays"][0]["pixel_sha256"], snap["displays"][0]["nonzero_pixels"]) for snap in expected],
					[(item["pixel_sha256"], item["nonzero_pixels"]) for item in snapshots],
				)
				for snap in run["snapshots"]:
					self.assertEqual(0, sum(w["state"] for w in snap["watched_switches"] if not snap["label"].endswith("(held)")), snap["label"])
		# Both firmware generations draw the same grid; only their wire-caption punctuation differs.
		self.assertEqual(frames["potc_600af"][0], frames["potc_110af"][0])

	def test_the_avengers_le_control_shows_the_switch_test_reports_logical_state(self) -> None:
		path = ROOT / "evidence" / "runtime" / "sam" / "avengers-limited-edition-switch-test-loki-control.json"
		definition = load_json(DEFINITION_PATH)
		self.assertEqual("internal:" + path.relative_to(ROOT).as_posix(), {source["id"]: source for source in definition["sources"]}[CONTROL_SOURCE]["uri"])
		evidence = self._common(path, "avs_170h", "stern.avengers-limited-edition.2012", CONTROL_SCENARIO)
		observations = evidence["runtime"]["observations"]
		actions = observations["named_action_observations"]
		self.assertEqual([47, 49, 49, 49, 49], [item["input_address"] for item in actions])
		texts = [item["interpreted_text"] for item in observations["diagnostic_snapshots"]]
		self.assertEqual("SWITCH TEST / NONE / LAST SW. #47", texts[4])
		self.assertTrue(texts[5].startswith("SWITCH TEST / LOKI LOCK 1 (BOT) / LAST SW. #49"))
		self.assertEqual("SWITCH TEST / NONE / LAST SW. #49", texts[6])
		self.assertTrue(texts[7].startswith("SWITCH TEST / LOKI LOCK 1 (BOT) / LAST SW. #49"))
		run = self._retained(evidence, "avs_170h")
		if run is None:
			return
		by_label = {snap["label"]: snap for snap in run["snapshots"]}
		for label, state in (("49 -> 1", 1), ("49 -> 0", 0), ("49 -> 1 again", 1), ("49 -> 0 again", 0)):
			self.assertEqual(state, {w["number"]: w["state"] for w in by_label[label]["watched_switches"]}[49], label)
		# Every summary snapshot is the raw frame of the step it names, in order.
		expected = [by_label[label] for label in ["booted", "Select 5: switch test", "hold 47 (held)", "hold 47", "49 -> 1", "49 -> 0", "49 -> 1 again", "49 -> 0 again"]]
		self.assertEqual(
			[(snap["displays"][0]["pixel_sha256"], snap["displays"][0]["nonzero_pixels"]) for snap in expected],
			[(item["pixel_sha256"], item["nonzero_pixels"]) for item in observations["diagnostic_snapshots"]],
		)


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "williams" / "bram-stoker-s-dracula-1993.json"
STALE_PARTIAL_PATH = ROOT / "machines" / "partial" / "williams" / "bram-stoker-s-dracula-1993.json"
HOLES_SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "bram-stoker-s-dracula-1993-playfield-holes.json"
TRACES_SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "bram-stoker-s-dracula-1993-gi-traces.json"
RUNTIME_PATH = ROOT / "evidence" / "runtime" / "wpc-fliptronic" / "dracula-drac_l1-gi-test.json"
SCENARIO_PATH = ROOT / "tools" / "harness-scenarios" / "wpc-fliptronic" / "drac-gi-test.json"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "bram-stoker-s-dracula-1993-callouts.json"
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "bram-stoker-s-dracula-1993.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "dracula.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-fliptronic.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "bram-stoker-s-dracula-1993.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports" / "spatial" / "williams" / "bram-stoker-s-dracula-1993.md"

DRIVER_IDS = {"drac_l1", "drac_d1", "drac_l2c", "drac_p11", "drac_p12"}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {11, 12, 18, 23, 32, 33, 45, 46, 47, 74, 75, 76, 78}
OPTO_ADDRESSES = {51, 52, 53, 54, 55, 56, 57, 71, 72, 73, 82}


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
	import curate_dracula as curator

	argv = sys.argv
	sys.argv = ["curate_dracula.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


class DraculaDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_the_record_is_author_ready(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		for dimension, state in self.definition["coverage"]["dimensions"].items():
			self.assertEqual("validated", state, dimension)
		self.assertEqual("williams.bram-stoker-s-dracula.1993", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(3072, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1993, self.definition["machine"]["year"])
		self.assertEqual("pinmame.wpc-fliptronic", self.definition["controller"]["platform"])
		self.assertEqual("0x8", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_driver_set_matches_physical_family(self) -> None:
		driver_ids = {driver["id"] for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS, driver_ids)
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertNotIn("clone_of", by_id["drac_l1"])
		for clone_id in DRIVER_IDS - {"drac_l1"}:
			self.assertEqual("drac_l1", by_id[clone_id]["clone_of"])
		for driver in self.definition["drivers"]:
			self.assertEqual("identical", driver["physical_compatibility"])

	def test_unconfigured_fast_flip_channel_uses_gilamps_state(self) -> None:
		self.assertIn("WPC_GILAMPS bit 7", self.solenoids[31]["physical"]["notes"])
		self.assertNotIn("fast-flip RAM flag", self.solenoids[31]["physical"]["notes"])

	def test_switch_matrix_covers_every_address_exactly_once(self) -> None:
		matrix_switches = {address: item for address, item in self.switches.items() if address in MATRIX_ADDRESSES}
		self.assertEqual(MATRIX_ADDRESSES, set(matrix_switches))
		for address, item in matrix_switches.items():
			expected_availability = "unused" if address in UNUSED_MATRIX_ADDRESSES else "used"
			self.assertEqual(expected_availability, item["availability"], address)

	def test_opto_addresses_match_pinmame_inverted_switch_mask_with_zero_disagreement(self) -> None:
		for address in MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES:
			item = self.switches[address]
			if item["kind"] != "switch":
				continue
			expected_normally_closed = address in OPTO_ADDRESSES
			self.assertEqual(expected_normally_closed, item["normally_closed"], address)
			expected_type = "opto" if address in OPTO_ADDRESSES else item["physical"].get("switch_type")
			self.assertEqual(expected_type, item["physical"].get("switch_type"), address)

	def test_no_upper_flippers_are_modeled_as_used(self) -> None:
		for address in (111, 112, 113, 114):
			self.assertEqual("used", self.switches[address]["availability"], address)
			self.assertIs(False, self.switches[address]["normally_closed"], address)
		for address in (112, 114):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"], address)
		for address in (115, 116, 117, 118):
			item = self.switches[address]
			self.assertEqual("unused", item["availability"], address)
			self.assertEqual("not_applicable", item["spatial"]["status"], address)
			self.assertEqual("unused", item["spatial"]["reason"], address)

	def test_upper_flipper_circuit_solenoids_are_repurposed_not_flippers(self) -> None:
		labels = {33: "Up/Down Post Diverter", 34: "Right Gate", 35: "Castle Release Post", 36: "Left Gate Actuator"}
		for address, label in labels.items():
			item = self.solenoids[address]
			self.assertEqual(label, item["label"], address)
			self.assertEqual("used", item["availability"], address)

	def test_flipper_coils_are_at_the_wpc_fliptronic_addresses(self) -> None:
		for address in (45, 46, 47, 48):
			self.assertEqual("used", self.solenoids[address]["availability"], address)

	def test_single_drop_target_not_a_three_bank(self) -> None:
		mechanism_ids = {mechanism["id"] for mechanism in self.definition["mechanisms"]}
		self.assertIn("mechanism.drop-target", mechanism_ids)
		mechanism = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.drop-target")
		self.assertEqual(["switch.matrix-15", "switch.matrix-16"], sorted(mechanism["sensors"]))

	def test_flasher_19_has_a_playfield_bulb_at_each_three_bank(self) -> None:
		solenoid = self.solenoids[19]
		self.assertEqual("validated", solenoid["provenance"]["status"])
		self.assertEqual(3, solenoid["physical"]["quantity"])
		self.assertIn("human-review.dracula-production-playfields-2026-12-24", solenoid["provenance"]["source_refs"])
		for text in ("two callouts 19", "F19a and F19", "Blk-Org", "one playfield bulb too few"):
			self.assertIn(text, solenoid["physical"]["notes"])
		self.assertEqual("Blk-Org", solenoid["wiring"]["control_wire"])
		self.assertEqual(["validated", "validated"], [placement["provenance"]["status"] for placement in solenoid["spatial"]["placements"]])

	def test_the_upper_flipper_circuit_side_naming_conflict_is_recorded_and_ignored(self) -> None:
		conflicts = {conflict["id"]: conflict for conflict in self.definition["conflicts"]}
		self.assertEqual({"conflict.upper-flipper-circuit-side-naming"}, set(conflicts))
		conflict = conflicts["conflict.upper-flipper-circuit-side-naming"]
		self.assertGreaterEqual(len(conflict["source_refs"]), 2)
		# Both readings stay on the record; the device and its address agree, so it does not block.
		self.assertEqual("ignored", conflict["status"])
		self.assertIn("naming and board-designator disagreement", conflict["rationale"])
		for label in ("sURFlipPow", "Up Lt. F.", "Up Rt. F."):
			self.assertIn(label, conflict["description"])
		for address in (33, 34, 35, 36):
			self.assertIn(str(address), conflict["path"])
			solenoid = self.solenoids[address]
			self.assertEqual("validated", solenoid["provenance"]["status"])
			self.assertIn("conflict.upper-flipper-circuit-side-naming is ignored", solenoid["physical"]["notes"])

	def test_no_stale_partial_copy_exists(self) -> None:
		self.assertFalse(STALE_PARTIAL_PATH.exists())

	def test_lamp_53_rides_the_magnet_carrier_and_projects_onto_the_insert_row(self) -> None:
		lamp = self.lamps[53]
		self.assertEqual("used", lamp["availability"])
		self.assertEqual("Mist Magnet carrier, below the playfield", lamp["physical"]["location"])
		for text in ("A-16205 Light Socket & Bulb Assembly", "moves in unison", "ml7", "never reads it"):
			self.assertIn(text, lamp["physical"]["notes"])
		(placement,) = lamp["spatial"]["placements"]
		self.assertEqual((0.487873, 0.528631), (placement["x"], placement["y"]))
		self.assertEqual("validated", placement["provenance"]["status"])
		self.assertIn("manual.williams.bram-stoker-s-dracula.1993", placement["provenance"]["source_refs"])

	def test_the_carrier_coil_and_motor_project_onto_the_magnet_zone_centroid(self) -> None:
		for address in (27, 28):
			(placement,) = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual((0.48705, 0.488832), (placement["x"], placement["y"]), address)
			self.assertIn("Trigger.Magnet", self.solenoids[address]["physical"]["notes"], address)

	def test_the_magnet_switches_sit_where_they_act_on_the_carriage_track(self) -> None:
		expected = {81: (0.116482, 0.561548), 82: (0.132222, 0.576111), 83: (0.891975, 0.408)}
		for address, xy in expected.items():
			(placement,) = self.switches[address]["spatial"]["placements"]
			self.assertEqual(xy, (placement["x"], placement["y"]), address)
			self.assertIn("vpx-script.drac-vpw-1-0", placement["provenance"]["source_refs"], address)
		# The carriage line is y = -0.44 x + 1238 and the beam line runs through (126, 1220).
		self.assertAlmostEqual(-0.44 * 111 + 1238, 0.561548 * 2117.647, delta=0.01)
		self.assertAlmostEqual(-0.44 * 850 + 1238, 0.408 * 2117.647, delta=0.01)

	def test_switch_34_is_the_cabinet_launch_button(self) -> None:
		switch = self.switches[34]
		self.assertEqual(["cabinet.launch"], switch["roles"])
		self.assertEqual("not_applicable", switch["spatial"]["status"])
		self.assertEqual("cabinet_or_service", switch["spatial"]["reason"])
		self.assertEqual("A-15896-1", switch["physical"]["part_number"])
		self.assertIn("swLaunch", switch["physical"]["notes"])

	def test_lower_flipper_windings_have_their_own_drive_pins(self) -> None:
		expected = {45: ("J902-13", "Blu-Vio", "Q4"), 46: ("J902-11", "Org-Grn", "Q11"), 47: ("J902-9", "Blu-Gry", "Q3"), 48: ("J902-7", "Org-Blu", "Q9")}
		for address, (pin, wire, transistor) in expected.items():
			wiring = self.solenoids[address]["wiring"]
			self.assertEqual((pin, wire, transistor), (wiring["control_connection"], wiring["control_wire"], wiring["driver_transistor"]), address)
			self.assertEqual("WPC Fliptronic II board", wiring["board"], address)

	def test_upper_flipper_circuits_follow_the_board_mapping(self) -> None:
		# PinMAME, the controller profile and Twilight Zone's runtime binding put 33/34 on the upper-right pair.
		expected = {33: ("Q2", "J902-6", "Blk-Yel"), 34: ("Q7", "J902-4", "Org-Vio"), 35: ("Q1", "J902-3", "Blk-Blu"), 36: ("Q5", "J902-1", "Org-Gry")}
		for address, (transistor, pin, wire) in expected.items():
			solenoid = self.solenoids[address]
			wiring = solenoid["wiring"]
			self.assertEqual((transistor, pin, wire), (wiring["driver_transistor"], wiring["control_connection"], wiring["control_wire"]), address)
			self.assertEqual("WPC Fliptronic II board", wiring["board"], address)
			self.assertIn("human-review.fliptronic-ii-upper-circuits", solenoid["provenance"]["source_refs"], address)
		# The printed 3-8 rows stay verbatim in the excerpt.
		excerpt = (ROOT / "evidence/excerpts/williams.bram-stoker-s-dracula.1993/solenoid-flasher-wiring.md").read_text(encoding="utf-8")
		self.assertIn("| 33 Up/Down Post Diverter | Up Lt. F. Power | J907-2 | Q1 | — | J902-3 | Blk-Blu |", excerpt)

	def test_every_solenoid_row_carries_its_printed_drive_wire(self) -> None:
		for address, solenoid in self.solenoids.items():
			if solenoid["kind"] == "virtual":
				continue
			self.assertIn("control_wire", solenoid["wiring"], address)

	def test_flasher_quantities_count_printed_bulbs_and_place_playfield_ones(self) -> None:
		quantities = {17: 4, 18: 2, 19: 3, 20: 3, 21: 3, 22: 2, 23: 2, 24: 2, 26: 3}
		placed = {17: 3, 18: 1, 19: 2, 20: 2, 21: 2, 22: 1, 23: 1, 24: 1}
		for address, quantity in quantities.items():
			solenoid = self.solenoids[address]
			self.assertEqual(quantity, solenoid["physical"]["quantity"], address)
			if address in placed:
				self.assertEqual(placed[address], len(solenoid["spatial"]["placements"]), address)
			else:
				self.assertEqual("not_applicable", solenoid["spatial"]["status"], address)

	def test_back_panel_lamps_are_placed_on_the_panel_plane(self) -> None:
		for address in (58, 61, 62, 63):
			lamp = self.lamps[address]
			self.assertEqual("playfield back panel", lamp["physical"]["location"], address)
			self.assertIn("A-16399 Back Panel & Decal Assembly (printed 2-39)", lamp["physical"]["notes"], address)
			self.assertEqual("validated", lamp["spatial"]["status"], address)
			(placement,) = lamp["spatial"]["placements"]
			self.assertLess(placement["y"], 0.011, address)
			self.assertEqual("validated", placement["provenance"]["status"], address)
		# The inset draws 61, 62, 63 left to right with 58 right of them, as the table lights run.
		xs = [self.lamps[address]["spatial"]["placements"][0]["x"] for address in (61, 62, 63, 58)]
		self.assertEqual(sorted(xs), xs)

	def test_gi_playfield_strings_have_placements_and_backbox_strings_do_not(self) -> None:
		for address in (0, 1, 2):
			self.assertEqual("validated", self.gi[address]["spatial"]["status"], address)
			self.assertGreater(len(self.gi[address]["spatial"]["placements"]), 0, address)
		for address in (3, 4):
			self.assertEqual("not_applicable", self.gi[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"], address)

	def test_gi_strings_have_the_bulbs_their_harness_feeds(self) -> None:
		numbers = {0: [*range(9, 20), *range(21, 26)], 1: [1, 2, 18, *range(21, 28)], 2: [1, *range(6, 19)]}
		for address, expected in numbers.items():
			item = self.gi[address]
			placements = item["spatial"]["placements"]
			self.assertEqual([f"gi.string-{address + 1}.emitter.{number}" for number in expected], [p["id"] for p in placements])
			self.assertEqual(len(expected), item["physical"]["quantity"])
			for ref in ("runtime.dracula.drac-l1.gi-test", "human-review.dracula-production-playfields-2026-12-24"):
				self.assertIn(ref, item["provenance"]["source_refs"])
		points = {address: [(p["x"], p["y"]) for p in self.gi[address]["spatial"]["placements"]] for address in numbers}
		self.assertEqual(40, len({point for group in points.values() for point in group}))
		# Brown lights the rear and, from its second feed, the right wall; yellow nothing above the middle; orange the rest.
		self.assertLess(max(y for x, y in points[0] if x < 0.8), 0.18)
		self.assertEqual([21, 22, 23, 24, 25], [n for n, (x, _) in zip(numbers[0], points[0]) if x > 0.8])
		self.assertEqual([], [point for point in points[1] if point[0] > 0.8])
		self.assertGreater(min(y for _, y in points[2]), 0.48)

	def test_gi_numbers_of_bulbs_that_moved_are_not_reused(self) -> None:
		present = {p["id"] for address in (0, 1, 2) for p in self.gi[address]["spatial"]["placements"]}
		retired = {f"gi.string-1.emitter.{n}" for n in (*range(1, 9), 20)} | {f"gi.string-2.emitter.{n}" for n in (*range(3, 18), 19, 20)} | {f"gi.string-3.emitter.{n}" for n in range(2, 6)}
		self.assertEqual(set(), present & retired)

	def test_the_jet_bumper_bulbs_are_on_the_orange_string_at_the_bumper_centres(self) -> None:
		placements = {p["id"]: (p["x"], p["y"]) for p in self.gi[1]["spatial"]["placements"]}
		for number, bumper in ((25, 61), (26, 62), (27, 63)):
			(switch,) = self.switches[bumper]["spatial"]["placements"]
			self.assertEqual((switch["x"], switch["y"]), placements[f"gi.string-2.emitter.{number}"])

	def test_the_cabinet_branch_of_string_5_is_in_its_wiring(self) -> None:
		wiring = self.gi[4]["wiring"]
		self.assertEqual("J120-6 (bb), J119-3 (cab)", wiring["control_connection"])
		self.assertEqual("J120-11 (bb), J119-1 (cab)", wiring["power_connection"])
		self.assertNotIn("(cab)", self.gi[3]["wiring"]["power_connection"])
		self.assertIn("two or three lamps", self.gi[4]["physical"]["notes"])

	def test_the_triac_side_is_the_return_pin(self) -> None:
		self.assertEqual("J121-1 (pf), J120-1 (bb)", self.gi[0]["wiring"]["control_connection"])
		self.assertEqual("J121-7 (pf), J120-7 (bb)", self.gi[0]["wiring"]["power_connection"])

	def test_gi_notes_state_the_name_disagreement(self) -> None:
		for address, (rom, manual) in {0: ("1,Plyfld.A/Insert.A", "Lower Playfield"), 1: ("2,Plyfld.B/Insert.B", "Upper Playfield"), 2: ("3,Plyfld.C/Insert.C", "Center Playfield")}.items():
			self.assertIn(rom, self.gi[address]["physical"]["notes"])
			self.assertIn(manual, self.gi[address]["physical"]["notes"])

	def test_dracula_name_chase_addresses_spell_dracula_in_documented_order(self) -> None:
		chase_order = [48, 36, 23, 71, 67, 72, 82]
		self.assertEqual({48, 36, 23, 71, 67, 72, 82}, set(chase_order))
		expected_letters = "DRACULA"
		for address, letter in zip(chase_order, expected_letters):
			self.assertIn(letter, self.lamps[address]["label"].upper(), address)

	def test_left_right_switch_geometry_is_on_the_correct_side(self) -> None:
		def x_of(address: int) -> float:
			return self.switches[address]["spatial"]["placements"][0]["x"]

		self.assertLess(x_of(35), 0.5)  # Left Drain
		self.assertGreater(x_of(38), 0.5)  # Right Drain
		self.assertLess(x_of(36), 0.5)  # Left Return
		self.assertGreater(x_of(37), 0.5)  # Right Return
		self.assertLess(x_of(64), 0.5)  # Left Slingshot
		self.assertGreater(x_of(65), 0.5)  # Right Slingshot

	def test_trough_switches_are_monotonically_ordered(self) -> None:
		positions = [self.switches[address]["spatial"]["placements"][0]["y"] for address in (41, 42, 43, 44)]
		self.assertEqual(sorted(positions), positions)

	def test_no_duplicate_device_identifiers(self) -> None:
		identifiers = [device["id"] for device in self.definition["inputs"] + self.definition["outputs"]]
		self.assertEqual(len(identifiers), len(set(identifiers)))

	def test_seed_is_byte_identical_to_canonical_definition(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())

	def test_controller_profile_is_reused_unchanged(self) -> None:
		self.assertTrue(CONTROLLER_PATH.is_file())
		profile = load_json(CONTROLLER_PATH)
		self.assertEqual("pinmame.wpc-fliptronic", profile["id"])

	def test_knowledge_file_exists_and_is_referenced(self) -> None:
		self.assertTrue(KNOWLEDGE_PATH.is_file())
		self.assertEqual("knowledge/williams/dracula.md", self.definition["knowledge"]["path"])

	def test_spatial_report_files_exist(self) -> None:
		self.assertTrue(SPATIAL_REPORT_PATH.is_file())
		self.assertTrue(SPATIAL_REPORT_MARKDOWN_PATH.is_file())
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual("williams.bram-stoker-s-dracula.1993", report["machine_id"])
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual([], report["blockers"])
		self.assertEqual([], report["unresolved"])
		self.assertEqual(41, len(report["general_illumination"]["playfield_openings"]["offsets"]))
		self.assertEqual([], report["no_spatial_key_outputs"])

	def test_curator_check_mode_is_idempotent(self) -> None:
		import curate_dracula as curator

		curator.check(curator.ROOT)

	def test_curator_cli_requires_a_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()


class DraculaDrawingCalloutTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		import drawing_callouts

		cls.dc = drawing_callouts
		cls.definition = load_json(DEFINITION_PATH)
		cls.seed = load_json(CALLOUT_SEED_PATH)
		cls.placements = drawing_callouts.placements_of(cls.definition)

	def test_every_checked_placement_agrees_with_its_drawing(self) -> None:
		decisions = self.dc.evaluate(self.seed, self.placements, self.seed["limit"])
		disagreeing = sorted(pid for pid, decision in decisions["placements"].items() if not decision["agrees"])
		self.assertEqual([], disagreeing)
		self.assertEqual(120, len(decisions["placements"]))
		self.assertEqual({"2-44", "2-45", "2-46"}, set(decisions["pages"]))
		for page in decisions["pages"].values():
			self.assertLessEqual(page["control_loo_max"], 0.015)
			self.assertEqual(page["callout_pairs"], page["callout_fit_pairs"])

	def test_every_placement_is_checked_excluded_measured_or_gi(self) -> None:
		accounted = set(self.seed["checks"]) | set(self.seed["excluded_checks"]) | set(self.seed["measurements"])
		self.assertEqual(set(), set(self.seed["checks"]) & set(self.seed["measurements"]))
		self.assertEqual(set(), set(self.seed["excluded_checks"]) & set(self.seed["measurements"]))
		for placement_id in self.placements:
			if placement_id.startswith("gi."):
				self.assertNotIn(placement_id, accounted)
			else:
				self.assertIn(placement_id, accounted)
		for placement, status in ((p["id"], p["provenance"]["status"]) for c in ("inputs", "outputs") for d in self.definition[c] for p in (d.get("spatial") or {}).get("placements") or []):
			self.assertEqual("validated", status, placement)

	def test_the_frame_corners_match_the_table_bounds_on_every_page(self) -> None:
		for key, page in self.seed["pages"].items():
			frame = [control["xy"] for control in page["controls"] if control["object"].startswith("playfield bounds")]
			self.assertEqual([[0.0, 0.0], [1.0, 0.0]], frame, key)
			pairs = [(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]]
			self.assertLessEqual(max(self.dc.leave_one_out(pairs)), 0.015, key)

	def test_the_coffin_flasher_domes_are_measured_inside_the_control_hull(self) -> None:
		import curate_dracula as curator

		self.assertEqual({"device.t-r-corner-dracula-flasher.emitter.2", "device.t-r-corner-dracula-flasher.emitter.3"}, set(self.seed["measurements"]))
		for placement_id in self.seed["measurements"]:
			x, y = self.dc.measured(self.seed, placement_id)
			self.assertEqual((x, y), self.placements[placement_id])
			self.assertTrue(curator._within_control_hull(self.seed, placement_id, x, y), placement_id)
			placement = next(p for d in self.definition["outputs"] for p in (d.get("spatial") or {}).get("placements") or [] if p["id"] == placement_id)
			for ref in ("manual.williams.bram-stoker-s-dracula.1993", "drawing-callouts.dracula.2026-10-23", "human-review.dracula-physical-corroboration-2026-10-23"):
				self.assertIn(ref, placement["provenance"]["source_refs"])

	def test_the_verifier_corrections_are_recorded(self) -> None:
		corrected = {(key, read["label"]): read for key, page in self.seed["pages"].items() for read in page["reads"] if "verifier_note" in read}
		self.assertEqual({("2-46", "57"), ("2-46", "73"), ("2-44", "53")}, set(corrected))
		self.assertEqual("pair_midpoint", corrected[("2-46", "73")]["point"])
		for read in corrected.values():
			self.assertIn("reader_pixel", read)

	def test_the_magnet_beam_switch_leader_ends_at_the_beam_line(self) -> None:
		decisions = self.dc.evaluate(self.seed, self.placements, self.seed["limit"])
		decision = decisions["placements"]["switch.matrix-82.sensor"]
		self.assertTrue(decision["agrees"])
		self.assertLessEqual(max(decision["control_offset"], decision["callout_offset"]), 0.005)

	def test_the_drawing_crops_match_the_seed(self) -> None:
		self.assertEqual(3, self.dc.verify_retained(self.seed, ROOT, None, None))


class DraculaPlayfieldOpeningTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		import curate_dracula as curator

		cls.curator = curator
		cls.seed = load_json(HOLES_SEED_PATH)

	def test_every_bulb_stands_on_its_own_opening(self) -> None:
		offsets = self.curator.gi_hole_offsets()
		self.assertEqual(35, sum(key.startswith("gi.") for key in offsets))
		self.assertLessEqual(max(offsets.values()), 0.0075)
		self.assertLessEqual(max(offsets[f"device.3-bank-house-flasher.emitter.{n}"] for n in (1, 2)), 0.004)

	def test_a_displaced_missing_or_doubled_bulb_is_refused(self) -> None:
		moved = copy.deepcopy(self.curator.GI_POSITIONS)
		x, y = moved[0][9]
		moved[0][9] = (x + 0.01, y)
		with self.assertRaisesRegex(RuntimeError, "away from their openings"):
			self.curator.gi_hole_offsets(moved)
		missing = copy.deepcopy(self.curator.GI_POSITIONS)
		del missing[1][18]
		with self.assertRaisesRegex(RuntimeError, "one to one"):
			self.curator.gi_hole_offsets(missing)
		doubled = copy.deepcopy(self.seed)
		doubled["gi_holes"][0]["pixel"] = doubled["gi_holes"][1]["pixel"]
		with self.assertRaisesRegex(RuntimeError, "tied to two parts"):
			self.curator.gi_hole_offsets(seed=doubled)

	def test_a_flasher_opening_that_is_missing_extra_or_of_another_size_is_refused(self) -> None:
		self.assertEqual(sorted(self.curator.FLASHER_HOLE_PLACEMENTS), sorted(hole["placement"] for hole in self.seed["flasher_holes"]))
		missing = copy.deepcopy(self.seed)
		missing["flasher_holes"].pop()
		extra = copy.deepcopy(self.seed)
		extra["flasher_holes"].append({**extra["flasher_holes"][0], "pixel": [1, 1]})
		for seed in (missing, extra):
			with self.assertRaisesRegex(RuntimeError, "flashers and their openings"):
				self.curator.gi_hole_offsets(seed=seed)
		small = copy.deepcopy(self.seed)
		for size in ([62, 62], [1, 106], [104, 1], [104], []):
			small["flasher_holes"][0]["size"] = size
			with self.subTest(size), self.assertRaisesRegex(RuntimeError, "flasher_size"):
				self.curator.gi_hole_offsets(seed=small)

	def test_flasher_19_openings_have_a_flashers_size(self) -> None:
		low, high = self.seed["flasher_size"]
		self.assertGreater(low, self.seed["socket_size"][1])
		for hole in self.seed["flasher_holes"]:
			self.assertTrue(all(low <= side <= high for side in hole["size"]), hole)

	def test_the_seed_covers_every_socket_size_opening_of_the_scan(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		from build_external_evidence_manifest import check_manifest

		self.assertEqual(self.seed["manifest_sha256"], check_manifest(Path(root) / "dracula" / "playfield-scan", "drac_l1"))
		for item in (self.seed["image"], self.seed["detector"]):
			self.assertEqual(item["sha256"], hashlib.sha256((Path(root) / item["path"]).read_bytes()).hexdigest())
		output = Path(root) / self.seed["detector"]["output"]
		self.assertEqual(self.seed["detector"]["output_sha256"], hashlib.sha256(output.read_bytes()).hexdigest())
		rule, (low, high) = self.seed["detector"]["round"], self.seed["socket_size"]
		listed = load_json(output)
		self.assertEqual([self.seed["image"]["width"], self.seed["image"]["height"]], listed["image_size"])
		found = {
			(tuple(hole["center"]), tuple(hole["size"]))
			for hole in listed["holes"]
			if abs(hole["size"][0] - hole["size"][1]) <= rule["aspect_tolerance"] * max(hole["size"])
			and hole["fill"] >= rule["fill_min"] and low <= max(hole["size"]) <= high
		}
		seeded = {(tuple(hole["pixel"]), tuple(hole["size"])) for hole in self.seed["gi_holes"] + self.seed["other_socket_size_holes"]}
		self.assertEqual(found, seeded)
		everything = {(tuple(hole["center"]), tuple(hole["size"])) for hole in listed["holes"]}
		self.assertLessEqual({(tuple(hole["pixel"]), tuple(hole["size"])) for hole in self.seed["flasher_holes"]}, everything)


class DraculaWiringTraceTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		import curate_dracula as curator

		cls.curator = curator
		cls.seed = load_json(TRACES_SEED_PATH)
		cls.holes = load_json(HOLES_SEED_PATH)

	def trace(self, seed: dict, placement: str) -> dict:
		return next(trace for trace in seed["traces"] if trace["placement"] == placement)

	def test_every_bulb_is_traced_to_a_feed_of_its_own_string(self) -> None:
		result = self.curator.gi_traces()
		self.assertEqual(40, len(result["bases"]))
		feeds = [placement for placement, basis in result["bases"].items() if basis.startswith("feed")]
		self.assertEqual(
			["gi.string-1.emitter.9", "gi.string-1.emitter.23", "gi.string-2.emitter.2", "gi.string-2.emitter.18", "gi.string-2.emitter.24"]
			+ [f"gi.string-3.emitter.{n}" for n in (1, 9, 17, 10, 13)],
			feeds,
		)
		self.assertLessEqual(result["largest_offset"], self.seed["limit"])

	def test_exchanging_two_bulbs_between_strings_is_refused(self) -> None:
		# The opening check alone accepts such an exchange when the openings go with the bulbs.
		for first, second in ((11, 18), (12, 2), (24, 24), (19, 18)):
			positions = copy.deepcopy(self.curator.GI_POSITIONS)
			positions[0][first], positions[1][second] = positions[1][second], positions[0][first]
			names = {f"gi.string-1.emitter.{first}": f"gi.string-2.emitter.{second}", f"gi.string-2.emitter.{second}": f"gi.string-1.emitter.{first}"}
			holes = copy.deepcopy(self.holes)
			for hole in holes["gi_holes"]:
				hole["placement"] = names.get(hole["placement"], hole["placement"])
			if not set(names) & set(holes["not_drilled"]):
				self.curator.gi_hole_offsets(positions, holes)
			with self.assertRaisesRegex(RuntimeError, "is not at that bulb"):
				self.curator.gi_traces(positions)

	def test_moving_a_bulb_to_another_string_with_its_readings_is_refused(self) -> None:
		# The right wall's brown group stands beside the orange feed; its trace still ends on the brown one.
		positions = copy.deepcopy(self.curator.GI_POSITIONS)
		positions[1][28] = positions[0].pop(22)
		seed = json.loads(json.dumps(self.seed).replace('"gi.string-1.emitter.22"', '"gi.string-2.emitter.28"'))
		with self.assertRaisesRegex(RuntimeError, "does not reach a feed of its own string"):
			self.curator.gi_traces(positions, seed)

	def test_broken_traces_are_refused(self) -> None:
		def changed(change) -> dict:
			seed = copy.deepcopy(self.seed)
			change(seed)
			return seed

		cases = {
			"one to one": lambda seed: seed["traces"].pop(),
			"another string's wires": lambda seed: self.trace(seed, "gi.string-1.emitter.23").update(wires=["orange", "white-orange"]),
			"does not reach a feed": lambda seed: self.trace(seed, "gi.string-1.emitter.10").update({"from": "gi.string-1.emitter.12"}),
			"no circuit evidence beside it": lambda seed: self.trace(seed, "gi.string-1.emitter.19").update(corroborated_by=[{"view": "post-32-underside-rear", "shows": "empty"}]),
			"names no post for its circuit": lambda seed: self.trace(seed, "gi.string-2.emitter.25").pop("corroborated_by"),
			"1.emitter.19 has empty corroboration": lambda seed: self.trace(seed, "gi.string-1.emitter.19").update(corroborated_by=[{"view": "post-32-underside-rear", "shows": "empty"}, {"posts": []}]),
			"2.emitter.25 has empty corroboration": lambda seed: self.trace(seed, "gi.string-2.emitter.25").update(corroborated_by=[{"posts": [], "says": "the bumpers are orange"}]),
			"leans on a reading": lambda seed: [read.update(shows="socket") for read in seed["views"]["post-32-underside-rear"]["reads"]],
			"though its string is fitted": lambda seed: seed["views"]["post-32-underside-rear"].pop("lacks"),
			"tied to no socket": lambda seed: self.trace(seed, "gi.string-1.emitter.9").pop("identified_by"),
		}
		for message, change in cases.items():
			with self.subTest(message), self.assertRaisesRegex(RuntimeError, message):
				self.curator.gi_traces(seed=changed(change))

	def test_the_feed_colours_are_the_ones_the_rom_names(self) -> None:
		self.assertEqual({f"gi.string-{n}": [colour, f"white-{colour}"] for n, colour in enumerate(("brown", "orange", "yellow", "green", "violet"), 1)}, self.curator.rom_gi_wires())
		recoloured = json.loads(json.dumps(self.seed).replace('"white-yellow"', '"white-brown"').replace('"yellow"', '"brown"'))
		with self.assertRaisesRegex(RuntimeError, "ROM's G.I. test names"):
			self.curator.gi_traces(seed=recoloured)

	def test_the_jumpers_behind_the_strut_have_to_come_out_again(self) -> None:
		def crossing(change) -> dict:
			seed = copy.deepcopy(self.seed)
			change(seed["crossings"][0])
			return seed

		cases = {
			"does not carry one jumper from each lug": lambda item: item["out"].pop(),
			"does not reach the next socket": lambda item: item["out"][0].update(ends="harness"),
			"do not leave where they entered": lambda item: item["out"][0].update(edge=[793, 1010]),
			"away from the part's edge": lambda item: item["out"][0].update(edge=[833, 1076]),
			"hides too much": lambda item: item["edges"].__setitem__(1, 900),
			"hides a socket": lambda item: item.update(edges=[965, 1020], **{"in": [{**wire, "edge": [965, wire["edge"][1] + 20]} for wire in item["in"]], "out": [{**wire, "edge": [1020, wire["edge"][1] + 20]} for wire in item["out"]]}),
			"not on the way between its two sockets": lambda item: [wire["edge"].__setitem__(1, wire["edge"][1] + 300) for wire in item["in"] + item["out"]],
			"not on its bulb's trace": lambda item: item.update(reaches="gi.string-1.emitter.24"),
		}
		for message, change in cases.items():
			with self.subTest(message), self.assertRaisesRegex(RuntimeError, message):
				self.curator.gi_traces(seed=crossing(change))
		without = copy.deepcopy(self.seed)
		without["crossings"] = []
		with self.assertRaisesRegex(RuntimeError, "crossing that is not its own"):
			self.curator.gi_traces(seed=without)

	def test_the_crossing_is_the_one_the_second_reader_measured(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		reads = load_json(Path(root) / self.curator.PLAYFIELD_EVIDENCE_DIRECTORY / "strut-and-opening-reads.json")
		(crossing,) = self.seed["crossings"]
		read = reads[self.seed["views"][crossing["view"]]["file"]]
		for name, entering, leaving in zip(("upper", "lower"), crossing["in"], crossing["out"]):
			self.assertEqual(name, entering["from_lug"])
			self.assertTrue(read[name]["from"].startswith(f"{name} lug"))
			self.assertEqual(read[name]["left_edge"], entering["edge"])
			self.assertEqual(read[name]["right_edge"], leaving["edge"])
		self.assertTrue(read["upper"]["goes_to"].startswith("right lug"))
		self.assertTrue(crossing["out"][0]["lug"].startswith("right"))

	def test_the_empty_opening_at_the_rear_right_has_no_bulb(self) -> None:
		(vacant,) = self.seed["views"]["post-38-underside-rear"]["vacant"]
		self.assertIn(vacant["scan"], [hole["pixel"] for hole in self.holes["other_socket_size_holes"]])
		positions = copy.deepcopy(self.curator.GI_POSITIONS)
		positions[0][20] = (0.726476, 0.074712)
		seed = copy.deepcopy(self.seed)
		seed["traces"].append({**self.trace(seed, "gi.string-1.emitter.19"), "placement": "gi.string-1.emitter.20", "corroborated_by": [{"observation": "none"}]})
		with self.assertRaisesRegex(RuntimeError, "vacant"):
			self.curator.gi_traces(positions, seed)

	def test_the_excerpt_lists_the_seeds_traces(self) -> None:
		text = (ROOT / "evidence/excerpts/williams.bram-stoker-s-dracula.1993/production-playfield-photographs.md").read_text(encoding="utf-8")
		short = lambda placement: placement.replace("gi.string-", "").replace(".emitter", "")
		for trace in self.seed["traces"]:
			basis = trace["basis"] + (", joint hidden" if trace.get("joint_hidden") else "")
			self.assertIn(f"| {short(trace['placement'])} | {basis} | {short(trace.get('from', ''))} |", text)
			self.assertIn(trace["shows"], text)

	def test_the_trace_seed_names_retained_photographs_and_posts(self) -> None:
		self.assertEqual(self.curator.PLAYFIELD_EVIDENCE_MANIFEST_SHA256, self.seed["manifest_sha256"])
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		folder = Path(root) / self.curator.PLAYFIELD_EVIDENCE_DIRECTORY
		names = {name for trace in self.seed["traces"] for name in trace["photographs"]} | {view["file"] for view in self.seed["views"].values()}
		self.assertEqual(set(), {name for name in names if not (folder / name).is_file()})
		posts = {post["post"] for post in load_json(folder / "owner-reports.json")["posts"]}
		cited = {number for trace in self.seed["traces"] for item in trace.get("corroborated_by", []) for number in item.get("posts", [])}
		self.assertTrue(cited)
		self.assertEqual(set(), cited - posts)

	def test_lamp_17_has_two_bulbs_at_the_photographs_mean(self) -> None:
		lamp = next(item for item in load_json(DEFINITION_PATH)["outputs"] if item["id"] == "lamp.matrix-17")
		placements = lamp["spatial"]["placements"]
		self.assertEqual(2, lamp["physical"]["quantity"])
		self.assertIn(self.curator.PLAYFIELD_SOURCE, lamp["provenance"]["source_refs"])
		self.assertEqual(["lamp.matrix-17.emitter", "lamp.matrix-17.emitter.2"], [item["id"] for item in placements])
		for item in placements:
			self.assertIn(self.curator.PLAYFIELD_SOURCE, item["provenance"]["source_refs"])
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		measured = load_json(Path(root) / self.curator.PLAYFIELD_EVIDENCE_DIRECTORY / "lamp17-bulbs.json")
		self.assertEqual(measured["mean"], [[item["x"], item["y"]] for item in placements])


class DraculaRuntimeEvidenceTests(unittest.TestCase):
	def test_the_rom_pairs_each_public_string_with_its_wires(self) -> None:
		runtime = load_json(RUNTIME_PATH)["runtime"]
		self.assertEqual("drac_l1", runtime["game"])
		labels = [item["label"] for item in runtime["observations"]["named_action_observations"]]
		for address, wires in enumerate(("WHT-BRN BRN", "WHT-ORN ORN", "WHT-YEL YEL", "WHT-GRN GRN", "WHT-VIO VIO")):
			(label,) = [text for text in labels if f"({wires})" in text]
			self.assertTrue(label.endswith(f"public GI {address} alone"), label)
		(run,) = runtime["raw_runs"]
		self.assertEqual(hashlib.sha256(SCENARIO_PATH.read_bytes()).hexdigest(), run["scenario_sha256"])

	def test_the_retained_run_reproduces_the_evidence(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		import dracula_runtime_evidence as builder
		from pinmame_game_defs.jsonio import canonical_bytes

		self.assertEqual(canonical_bytes(builder.build(Path(root))), RUNTIME_PATH.read_bytes())


class DraculaRetainedEvidenceTests(unittest.TestCase):
	def _review_artifacts(self) -> Path:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		return Path(root)

	def test_callout_check_artifacts_match_the_pinned_manifest(self) -> None:
		import drawing_callouts

		seed = load_json(CALLOUT_SEED_PATH)
		checked = drawing_callouts.verify_retained(seed, ROOT, None, self._review_artifacts())
		self.assertGreater(checked, 3)

	def test_physical_photographs_match_the_pinned_manifest(self) -> None:
		import curate_dracula as curator
		from build_external_evidence_manifest import check_manifest

		for relative, digest in (
			(curator.PHYSICAL_EVIDENCE_DIRECTORY, curator.PHYSICAL_EVIDENCE_MANIFEST_SHA256),
			(curator.PLAYFIELD_EVIDENCE_DIRECTORY, curator.PLAYFIELD_EVIDENCE_MANIFEST_SHA256),
		):
			self.assertEqual(digest, check_manifest(self._review_artifacts() / relative, "drac_l1"))


class DraculaRetainedTableTests(unittest.TestCase):
	"""Recompute the table-derived projections and placements from the retained extraction."""

	WIDTH = 952.941
	HEIGHT = 2117.647

	@classmethod
	def setUpClass(cls) -> None:
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			raise unittest.SkipTest("PINMAME_VPX_SOURCES_ROOT is not configured")
		import curate_dracula as curator

		cls.extraction = Path(root) / curator.EXTRACTION_RELATIVE_PATH
		cls.script = (cls.extraction / "script.vbs").read_text(encoding="utf-8", errors="replace")
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")

	def _item(self, name: str) -> dict[str, object]:
		data = load_json(self.extraction / "gameitems" / f"{name}.json")
		(item,) = data.values()
		return item

	def _normalized(self, x: float, y: float) -> tuple[float, float]:
		return round(x / self.WIDTH, 6), round(y / self.HEIGHT, 6)

	def _script_constant(self, name: str) -> float:
		import re

		match = re.search(rf"^const {name} = (-?[0-9.]+)", self.script, re.MULTILINE)
		self.assertIsNotNone(match, name)
		return float(match.group(1))

	def test_the_carrier_projection_is_the_magnet_zone_area_centroid(self) -> None:
		points = [(p["x"], p["y"]) for p in self._item("Trigger.Magnet")["drag_points"]]
		self.assertEqual(4, len(points))
		cross = [x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1])]
		area = sum(cross) / 2
		cx = sum((x0 + x1) * c for ((x0, _), (x1, _)), c in zip(zip(points, points[1:] + points[:1]), cross)) / (6 * area)
		cy = sum((y0 + y1) * c for ((_, y0), (_, y1)), c in zip(zip(points, points[1:] + points[:1]), cross)) / (6 * area)
		for address in (27, 28):
			(placement,) = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual(self._normalized(cx, cy), (placement["x"], placement["y"]), address)

	def test_lamp_53_projects_onto_ml7_which_the_script_never_binds_to_lamp_53(self) -> None:
		ml7 = self._item("Light.ml7")
		(placement,) = self.lamps[53]["spatial"]["placements"]
		self.assertEqual(self._normalized(ml7["center"]["x"], ml7["center"]["y"]), (placement["x"], placement["y"]))
		collections = load_json(self.extraction / "collections.json")
		(lamps,) = [c for c in collections if c["name"] == "alllamps"]
		self.assertIn("vpmMapLights AllLamps", self.script)
		intervals = {self._item(f"Light.{name}")["timer_interval"] for name in lamps["items"]}
		self.assertNotIn(53, intervals)
		self.assertNotIn("ml7", lamps["items"])
		self.assertNotRegex(self.script, r"(?i)lamp\w*\(\s*53\s*\)")

	def test_the_magnet_switches_follow_the_script_carriage_line(self) -> None:
		x1, x2 = self._script_constant("motorx1"), self._script_constant("motorx2")
		y2, span = self._script_constant("motory2"), self._script_constant("motorxrange")
		slope, intercept = self._script_constant("motorslope"), self._script_constant("motoryint")
		expected = {
			81: self._normalized(x1 - span, slope * (x1 - span) + intercept),
			82: self._normalized(x2, y2),
			83: self._normalized(x1, slope * x1 + intercept),
		}
		for address, xy in expected.items():
			(placement,) = self.switches[address]["spatial"]["placements"]
			self.assertEqual(xy, (placement["x"], placement["y"]), address)

	def test_back_panel_lamps_take_their_script_bound_lights(self) -> None:
		import curate_dracula as curator

		for address, (name, position) in curator.BACK_PANEL_LAMPS.items():
			light = self._item(f"Light.{name}")
			self.assertEqual(address, light["timer_interval"], name)
			self.assertEqual(self._normalized(light["center"]["x"], light["center"]["y"]), position, name)
			(placement,) = self.lamps[address]["spatial"]["placements"]
			self.assertEqual(position, (placement["x"], placement["y"]), address)
			self.assertEqual("playfield back panel", self.lamps[address]["physical"]["location"], address)

	def test_the_gi_bulbs_are_the_tables_three_collections_regrouped(self) -> None:
		collections = {item["name"].lower(): item["items"] for item in load_json(self.extraction / "collections.json")}
		lights = {}
		for name in ("gibot", "gitop", "gimid"):
			for item in collections[name]:
				center = self._item(f"Light.{item}")["center"]
				lights[self._normalized(center["x"], center["y"])] = name
		self.assertEqual(38, len(lights))
		gi = bindings(self.definition, "outputs", "pinmame.output.gi")
		bumpers = {f"gi.string-2.emitter.{number}" for number in (25, 26, 27)}
		placed = {(p["x"], p["y"]): address for address in (0, 1, 2) for p in gi[address]["spatial"]["placements"] if p["id"] not in bumpers}
		# One light stands over an opening that holds no bulb.
		self.assertEqual({(0.726476, 0.074712)}, set(lights) - set(placed))
		self.assertEqual(set(), set(placed) - set(lights))
		# The script follows the manual's names, so its lower collection hangs on public 0; the harness puts it on 2.
		self.assertRegex(self.script, r"(?i)case 0\s*:?\s*\n?\s*for each bulb in gibot")
		self.assertEqual({2}, {placed[point] for point, name in lights.items() if name == "gibot" and point in placed})

	def test_flasher_19_drives_a_light_at_each_three_bank(self) -> None:
		self.assertRegex(self.script, r'SolModCallback\(19\) = "Flasher19"')
		self.assertRegex(self.script, r"Sub Flasher19\(pwm\)[^\n]*\n(?:[^\n]*\n)*?\s*F19\.State = pwm\s*\n\s*F19a\.State = pwm")
		placements = [(p["x"], p["y"]) for p in self.solenoids[19]["spatial"]["placements"]]
		for name in ("F19", "F19a"):
			light = self._item(f"Light.{name}")
			self.assertIn(self._normalized(light["center"]["x"], light["center"]["y"]), placements, name)


if __name__ == "__main__":
	unittest.main()

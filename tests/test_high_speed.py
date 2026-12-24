from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

PARTIAL_PATH = ROOT / "machines" / "partial" / "williams" / "high-speed-1986.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "williams" / "high-speed-1986.json"
DEFINITION_PATH = AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "high-speed-1986.json"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "high-speed-1986-callouts.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "high-speed-1986.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "system-11.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "high-speed-1986.json"
SPATIAL_MARKDOWN_PATH = ROOT / "reports" / "spatial" / "williams" / "high-speed-1986.md"
EXCERPT_DIR = ROOT / "evidence" / "excerpts" / "williams.high-speed.1986"

DRIVER_IDS = {"hs_l4", "hs_l3", "hs_l1", "hs_p4g", "hs_l4c"}
MATRIX_ADDRESSES = set(range(1, 65))
UNUSED_MATRIX_ADDRESSES = set(range(53, 65))
CABINET_SWITCH_ADDRESSES = {1, 2, 3, 4, 5, 6, 7, 8, 41}
BACKGLASS_LAMPS = {1, 2, 6}
STOPLIGHT_LAMPS = (42, 43, 44)
TWO_BULB_LAMPS = {1, 3, 9, 40}
# sxx.ssSw = {49,50,35,34,33,0} for hsGameData: public solenoid 17+i is driven by switch ssSw[i].
SPECIAL_SOLENOID_SWITCH = {17: 49, 18: 50, 19: 35, 20: 34, 21: 33}


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def _run_curator_without_mode() -> None:
	import curate_high_speed as curator

	argv = sys.argv
	sys.argv = ["curate_high_speed.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


def _positions(devices: dict[int, dict[str, object]]) -> dict[int, tuple[float, float]]:
	result: dict[int, tuple[float, float]] = {}
	for address, device in devices.items():
		spatial = device.get("spatial")
		if spatial is None or spatial["status"] == "not_applicable":
			continue
		placement = spatial["placements"][0]
		result[address] = (placement["x"], placement["y"])
	return result


class HighSpeedDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = bindings(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")

	def test_identity_and_author_ready_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual("williams.high-speed.1986", machine["id"])
		self.assertEqual("High Speed", machine["name"])
		self.assertEqual("Williams", machine["manufacturer"])
		self.assertEqual(1986, machine["year"])
		self.assertEqual({"width": 952.0, "height": 1974.0, "units": "vpx"}, machine["playfield"])
		coverage = self.definition["coverage"]
		self.assertEqual("author_ready", coverage["status"])
		self.assertEqual([], coverage["missing"])
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertFalse(PARTIAL_PATH.exists(), "an author-ready record must not leave a partial twin behind")

	def test_the_machine_id_matches_its_directory_and_file_paths(self) -> None:
		# Three earlier games in this project shipped artifacts under the wrong manufacturer directory.
		machine_id = self.definition["machine"]["id"]
		manufacturer, _, _ = machine_id.partition(".")
		self.assertEqual("williams", manufacturer)
		self.assertEqual(manufacturer, DEFINITION_PATH.parent.name)
		self.assertEqual(manufacturer, SEED_PATH.parent.name)
		self.assertEqual(manufacturer, KNOWLEDGE_PATH.parent.name)
		self.assertEqual(manufacturer, SPATIAL_REPORT_PATH.parent.name)
		self.assertEqual(machine_id, EXCERPT_DIR.name)
		self.assertEqual(machine_id, load_json(SPATIAL_REPORT_PATH)["machine_id"])

	def test_controller_is_system_11_at_the_gen_s11x_bit(self) -> None:
		controller = self.definition["controller"]
		self.assertEqual("pinmame.system-11", controller["platform"])
		# GEN_S11X == GEN_S11A == GEN_S11B == 0x100 in src/wpc/gen.h.
		self.assertEqual("0x100", controller["hardware_generation"])
		self.assertTrue(controller["inversion_applied_by_emulator"])

	def test_every_hs_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		drivers = self.definition["drivers"]
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in drivers})
		for driver in drivers:
			self.assertEqual("identical", driver["physical_compatibility"], driver["id"])
			self.assertTrue(driver["variant_notes"].strip())
		parent = next(driver for driver in drivers if driver["id"] == "hs_l4")
		self.assertNotIn("clone_of", parent)
		for driver in drivers:
			if driver["id"] != "hs_l4":
				self.assertEqual("hs_l4", driver["clone_of"])
		licence_build = next(driver for driver in drivers if driver["id"] == "hs_l1")
		self.assertEqual("1985", licence_build["year"])
		self.assertIn("Unidesa", licence_build["manufacturer"])
		self.assertIn("not a different physical machine", licence_build["variant_notes"])

	def test_the_full_system_11_switch_matrix_is_enumerated_column_major(self) -> None:
		matrix_only = {address for address in self.switches if 0 < address <= 64}
		self.assertEqual(MATRIX_ADDRESSES, matrix_only)
		for address in UNUSED_MATRIX_ADDRESSES:
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES:
			self.assertEqual("used", self.switches[address]["availability"], address)
		diagnostic = {
			device["binding"]["device"]
			for device in self.definition["inputs"]
			if device["binding"]["group"] == "pinmame.input.switch" and device["binding"]["device"] < 0
		}
		self.assertEqual({-7, -6, -5, -4}, diagnostic)
		self.assertEqual(1, len(self.dips))
		self.assertIn(0, self.dips)

	def test_switch_address_formula_is_sequential_column_major(self) -> None:
		# address = (column-1)*8+row, so each of the eight columns is a contiguous run of eight.
		for column in range(8):
			for address in range(column * 8 + 1, column * 8 + 9):
				self.assertIn(address, self.switches)
				notes = self.switches[address]["physical"]["notes"]
				self.assertIn(f"drive column {column + 1}", notes)

	def test_every_used_switch_rests_open(self) -> None:
		# hsGameData's wpc struct is written by the positional initializer {{0}}, so wpc.invSw is
		# entirely unset and PinMAME normalizes no address; System 11 reads the matrix uninverted, the
		# script treats every switch as active at 1, and the manual shades nothing and lists no opto.
		for address, switch in self.switches.items():
			self.assertNotEqual("opto", switch.get("physical", {}).get("switch_type"), address)
			if switch["availability"] == "used":
				self.assertIs(False, switch["normally_closed"], address)
			else:
				self.assertNotIn("normally_closed", switch, address)
		self.assertNotIn("polarity", self.definition["coverage"]["missing"])

	def test_untyped_switches_say_why_they_are_untyped(self) -> None:
		import curate_high_speed as curator

		for address in curator.UNTYPED_SWITCH_ADDRESSES:
			physical = self.switches[address]["physical"]
			self.assertNotIn("switch_type", physical, address)
			self.assertIn("never states the switch", physical["notes"], address)

	def test_flipper_lane_change_switches_are_not_eos_switches(self) -> None:
		for address in (37, 38):
			switch = self.switches[address]
			self.assertIn("Lane Change", switch["label"])
			self.assertIn("SW-1A-150", switch["physical"]["part_number"])
			self.assertIn("(EOS)", switch["physical"]["notes"])
			self.assertIn("03-7811", switch["physical"]["notes"])
		self.assertEqual("SW-1A-150-1", self.switches[37]["physical"]["part_number"])
		self.assertEqual("SW-1A-150", self.switches[38]["physical"]["part_number"])

	def test_flipper_column_81_to_88_is_enumerated_and_only_82_84_are_live(self) -> None:
		# FLIP_SWNO(37,38): core_updateSw copies public 84 (CORE_SWLLFLIPBUTBIT) into FLIP_SWL = 37 and
		# 82 (CORE_SWLRFLIPBUTBIT) into FLIP_SWR = 38; no FLIP_EOS or upper FLIP_SW bit is declared.
		column = {address: self.switches[address] for address in range(81, 89)}
		self.assertEqual({82, 84}, {address for address, switch in column.items() if switch["availability"] == "used"})
		self.assertEqual({81, 83, 85, 86, 87, 88}, {address for address, switch in column.items() if switch["availability"] == "unused"})
		self.assertEqual(["flipper.lower.right.button"], column[82]["roles"])
		self.assertEqual(["flipper.lower.left.button"], column[84]["roles"])
		self.assertIn("matrix switch 38", column[82]["physical"]["notes"])
		self.assertIn("matrix switch 37", column[84]["physical"]["notes"])
		self.assertIn("vpm-script-library.s11-vbs", column[84]["provenance"]["source_refs"])
		self.assertIn("upper-right flipper", column[82]["physical"]["notes"])
		self.assertIn("printed page 46", column[84]["physical"]["notes"])
		relationships = {(item["source"], item["destination"]) for item in self.definition["relationships"]}
		self.assertIn(("switch.flipper-column-84", "switch.matrix-37"), relationships)
		self.assertIn(("switch.flipper-column-82", "switch.matrix-38"), relationships)
		self.assertIn("public 84", self.switches[37]["physical"]["notes"])
		self.assertIn("public 82", self.switches[38]["physical"]["notes"])
		self.assertIn("public 82", self.solenoids[45]["physical"]["notes"])
		self.assertNotIn("live flipper-button state", json.dumps(self.definition))

	def test_switch_two_is_ball_roll_tilt_not_mux_feedback(self) -> None:
		# hw.gameSpecific1 is 0, so S11_MUXSW2 is unset for this driver.
		switch_two = self.switches[2]
		self.assertEqual("Ball Roll Tilt", switch_two["label"])
		self.assertIn("S11_MUXSW2 is unset", switch_two["physical"]["notes"])
		self.assertEqual("cabinet_or_service", switch_two["spatial"]["reason"])

	def test_cabinet_switches_have_no_playfield_coordinate(self) -> None:
		for address in CABINET_SWITCH_ADDRESSES:
			spatial = self.switches[address]["spatial"]
			self.assertEqual("not_applicable", spatial["status"], address)
			self.assertEqual("cabinet_or_service", spatial["reason"], address)

	def test_projected_switches_say_they_are_projected(self) -> None:
		import curate_high_speed as curator

		for address in curator.SWITCH_PROJECTIONS:
			notes = self.switches[address]["physical"]["notes"]
			self.assertTrue(
				"rojected" in notes or "Taken from" in notes,
				f"switch {address} must disclose its projection",
			)
			self.assertEqual("validated", self.switches[address]["spatial"]["status"], address)

	def test_the_full_solenoid_address_space_1_to_50_is_enumerated_with_no_gaps(self) -> None:
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(), set(self.solenoids) & set(range(51, 65)))

	def test_the_ac_mux_alias_bank_is_unpopulated_because_muxsol_is_zero(self) -> None:
		for address in range(25, 33):
			solenoid = self.solenoids[address]
			self.assertEqual("virtual", solenoid["kind"], address)
			self.assertEqual("unused", solenoid["availability"], address)
			self.assertIn("sxx.muxSol = 0", solenoid["physical"]["notes"], address)
			self.assertIn(f"alias of solenoid {address - 24}", solenoid["physical"]["notes"], address)

	def test_the_sound_overlay_range_is_unpopulated_because_gamespecific1_is_zero(self) -> None:
		for address in range(37, 45):
			solenoid = self.solenoids[address]
			self.assertEqual("virtual", solenoid["kind"], address)
			self.assertEqual("unused", solenoid["availability"], address)
			self.assertIn("S11_SNDOVERLAY is unset", solenoid["physical"]["notes"], address)

	def test_synthetic_flipper_solenoids_are_virtual_with_no_physical_device(self) -> None:
		for address in (45, 46, 47, 48):
			solenoid = self.solenoids[address]
			self.assertEqual("virtual", solenoid["kind"], address)
			self.assertEqual("used", solenoid["availability"], address)
			self.assertEqual("virtual", solenoid["spatial"]["reason"], address)
		self.assertIn("no FLIP_SOL bit", self.solenoids[45]["physical"]["notes"])
		for address in (33, 34, 35, 36):
			self.assertEqual("unused", self.solenoids[address]["availability"], address)

	def test_special_solenoids_are_driven_from_their_own_switch_via_sssw(self) -> None:
		relationships = {item["id"]: item for item in self.definition["relationships"] if item["id"].startswith("relationship.special-solenoid-")}
		self.assertEqual(len(SPECIAL_SOLENOID_SWITCH), len(relationships))
		for solenoid, switch in SPECIAL_SOLENOID_SWITCH.items():
			key = f"relationship.special-solenoid-{solenoid}"
			self.assertIn(key, relationships)
			record = relationships[key]
			self.assertEqual("direct", record["kind"])
			self.assertEqual(f"switch.matrix-{switch}", record["source"])
			notes = self.solenoids[solenoid]["physical"]["notes"]
			self.assertIn(f"sxx.ssSw entry for this slot is {switch}", notes)
			self.assertIn(f"switch {switch}", notes)
		# Special #6 (public 22) is the one slot left at zero and must have no relationship.
		self.assertNotIn("relationship.special-solenoid-22", relationships)
		self.assertIn("no direct switch", self.solenoids[22]["physical"]["notes"])
		for address in range(17, 23):
			aliases = {alias["namespace"]: alias["value"] for alias in self.solenoids[address]["aliases"]}
			self.assertEqual(f"Special #{address - 16}", aliases["manual.special-solenoid"])

	def test_relationship_endpoints_all_resolve(self) -> None:
		device_ids = {device["id"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		for record in self.definition["relationships"]:
			self.assertIn(record["source"], device_ids, record["id"])
			self.assertIn(record["destination"], device_ids, record["id"])

	def test_gi_is_one_solenoid_bound_address_placed_at_the_table_bulbs(self) -> None:
		import curate_high_speed as curator

		gi_devices = [device for device in self.definition["outputs"] if device["kind"] == "gi"]
		self.assertEqual(1, len(gi_devices))
		gi = gi_devices[0]
		self.assertEqual(11, gi["binding"]["device"])
		self.assertEqual("pinmame.output.solenoid", gi["binding"]["group"])
		self.assertEqual("validated", gi["spatial"]["status"])
		self.assertEqual(
			[position for _, position, _ in curator.GI_SOCKETS],
			[(placement["x"], placement["y"]) for placement in gi["spatial"]["placements"]],
		)
		self.assertEqual(28, len(gi["spatial"]["placements"]))
		# The table's grouping gives no quantity, and the manual prints no GI bulb inventory.
		self.assertNotIn("quantity", gi["physical"])
		self.assertIn("B-9414", gi["physical"]["notes"])
		# Render doubles collapse onto one bulb: no two kept sockets sit within the double distance.
		for index, (first, a, _) in enumerate(curator.GI_SOCKETS):
			for second, b, _ in curator.GI_SOCKETS[index + 1:]:
				distance = ((a[0] - b[0]) * 952.0) ** 2 + ((a[1] - b[1]) * 1974.0) ** 2
				self.assertGreater(distance, curator.GI_RENDER_DOUBLE_DISTANCE ** 2, (first, second))
		self.assertIn("9J2", gi["physical"]["notes"])
		self.assertIn("7J4", gi["physical"]["notes"])
		self.assertIn("8J4", gi["physical"]["notes"])
		self.assertIn("Backbox GI output", gi["physical"]["notes"])

	def test_backbox_and_cabinet_solenoids_have_controlled_records(self) -> None:
		for address in (4, 10, 15, 16):
			spatial = self.solenoids[address]["spatial"]
			self.assertEqual("not_applicable", spatial["status"], address)
			self.assertEqual("cabinet_or_service", spatial["reason"], address)
		police = self.solenoids[4]
		self.assertEqual("relay", police["kind"])
		self.assertIn("#1683", police["physical"]["notes"])
		self.assertIn("Backbox", police["wiring"]["power_connection"])

	def test_the_hideout_coils_use_the_amended_name(self) -> None:
		for address in (7, 8):
			solenoid = self.solenoids[address]
			self.assertIn("Hideout Coil", solenoid["label"])
			self.assertIn("Hideout Relay", solenoid["physical"]["notes"])
			self.assertIn("B-11160", solenoid["physical"]["notes"])

	def test_solenoid_wiring_matches_the_printed_connector_banks(self) -> None:
		for address in range(1, 9):
			self.assertTrue(self.solenoids[address]["wiring"]["control_connection"].startswith("1P11-"), address)
		for address in range(9, 17):
			self.assertTrue(self.solenoids[address]["wiring"]["control_connection"].startswith("1P12-"), address)
		for address in range(17, 23):
			self.assertTrue(self.solenoids[address]["wiring"]["control_connection"].startswith("1P19-"), address)
		# The Amendments sheet's own special-solenoid transistor list.
		expected = {17: "Q75", 18: "Q71", 19: "Q73", 20: "Q69", 21: "Q77", 22: "Q79"}
		for address, transistor in expected.items():
			self.assertEqual(transistor, self.solenoids[address]["wiring"]["driver_transistor"], address)

	def test_the_full_lamp_matrix_is_enumerated_with_the_printed_two_bulb_circuits(self) -> None:
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		for address in MATRIX_ADDRESSES:
			expected = 2 if address in TWO_BULB_LAMPS else 1
			self.assertEqual(expected, self.lamps[address]["physical"]["quantity"], address)
		for address in BACKGLASS_LAMPS:
			spatial = self.lamps[address]["spatial"]
			self.assertEqual("not_applicable", spatial["status"], address)
			self.assertEqual("cabinet_or_service", spatial["reason"], address)
		for address in STOPLIGHT_LAMPS:
			self.assertEqual("validated", self.lamps[address]["spatial"]["status"], address)
			self.assertIn("B-10921", self.lamps[address]["physical"]["notes"], address)
		# Lamp 3's two bulbs straddle backglass and playfield, so one placement is correct.
		self.assertEqual(1, len(self.lamps[3]["spatial"]["placements"]))
		# Lamp 9's two bulbs are both on the playfield.
		self.assertEqual(2, len(self.lamps[9]["spatial"]["placements"]))

	def test_lamp_40_has_both_sockets_at_its_one_insert(self) -> None:
		import curate_high_speed as curator

		self.assertEqual(2, self.lamps[40]["physical"]["quantity"])
		placements = {item["id"]: item for item in self.lamps[40]["spatial"]["placements"]}
		self.assertEqual({"lamp.matrix-40.emitter", "lamp.matrix-40.emitter.2"}, set(placements))
		measured = curator.lamp_40_measurement()
		self.assertEqual((20, 10), (measured["board_controls"], measured["shared_features"]))
		for name, item in placements.items():
			self.assertEqual("validated", item["provenance"]["status"])
			self.assertEqual(curator.LAMP_40_SOURCE, item["provenance"]["source_refs"][0])
			self.assertEqual(measured["sockets"][name]["normalized"], [item["x"], item["y"]])
		self.assertLessEqual({curator.LAMP_40_SOURCE, curator.VPX_TABLE_SOURCE}, set(self.lamps[40]["provenance"]["source_refs"]))
		side_socket = measured["side_socket"]
		self.assertEqual(3, measured["known_sockets"])
		for first, last, value in zip(side_socket["mouth"], side_socket["opposite_edge"], measured["sockets"]["lamp.matrix-40.emitter.2"]["normalized"]):
			self.assertAlmostEqual((first + last) / 2, value, places=5)
		excerpt = (ROOT / "evidence/excerpts/williams.high-speed.1986/lamp-40-sockets.md").read_text(encoding="utf-8")
		report = curator.SPATIAL_REPORT_MARKDOWN_PATH.read_text(encoding="utf-8")
		self.assertAlmostEqual(side_socket["estimated_error"], side_socket["bulb_bound"] + side_socket["height_shift"] + side_socket["camera_error"], delta=0.0002)
		self.assertLess(side_socket["estimated_error"], 0.0225)
		self.assertAlmostEqual(side_socket["insert_bound"], side_socket["insert_radius"] + measured["board_loo_max"], delta=0.0001)
		self.assertLess(side_socket["insert_bound"], 0.0531)
		# The hull check is made on the published position itself, carried back onto the photograph.
		seed = load_json(curator.LAMP_40_SEED_PATH)
		to_bare = curator.photo_fit.fit([(pair["wired"], pair["bare"]) for pair in seed["wired"]["shared_features"].values()])
		side_reading = measured["sockets"]["lamp.matrix-40.emitter.2"]
		for value, expected in zip(curator.photo_fit.apply(to_bare, side_reading["pixel"]), side_reading["bare_board_pixel"]):
			self.assertAlmostEqual(expected, value, delta=0.2)
		self.assertEqual(["lamp.matrix-40.emitter"], measured["read_sockets"])
		self.assertLess(measured["strip_socket_estimated_error"], 0.0125)
		for bound in (side_socket["bulb_bound"], side_socket["height_shift"], side_socket["camera_error"], side_socket["insert_radius"], side_socket["insert_bound"], measured["known_socket_error_max"]):
			self.assertIn(str(bound), report)
			self.assertIn(str(bound), excerpt)
		strip, side = placements["lamp.matrix-40.emitter"], placements["lamp.matrix-40.emitter.2"]
		light_x, light_y = curator.LAMP_POSITIONS[40][0]
		# The table's one Light lies between the two sockets, the side one nearer the insert's tip.
		self.assertLess(side["x"], light_x)
		self.assertLess(light_x, strip["x"])
		self.assertLess(abs(strip["y"] - light_y), 0.01)
		self.assertLess(abs(side["y"] - light_y), 0.01)

	def test_lamp_40_measurement_refuses_bad_readings(self) -> None:
		import copy
		from unittest import mock

		import curate_high_speed as curator

		good = load_json(curator.LAMP_40_SEED_PATH)

		def refuses(change: object, message: str) -> None:
			seed = copy.deepcopy(good)
			change(seed)
			with mock.patch.object(curator, "load_json", return_value=seed), self.assertRaisesRegex(RuntimeError, message):
				curator.lamp_40_measurement()

		refuses(lambda seed: seed["bare"]["round_insert_rims"].update({"22": seed["bare"]["round_insert_rims"]["23"]}), "do not fit")
		# The hole behind the strip's screw was first taken for the harness clamp's; the other features refuse it.
		refuses(lambda seed: seed["wired"]["shared_features"]["lamp strip 22-24, screw beside 24"].update({"bare": [863, 1045]}), "do not fit")
		strip = "lamp.matrix-40.emitter"
		refuses(lambda seed: seed["wired"]["sockets"].update({strip: [500, 847]}), "outside the features")
		refuses(lambda seed: seed["wired"]["sockets"].update({strip: [760, 700]}), "does not lie at")
		# A bare board read only below the insert encloses neither socket, although the wired features still do.
		front = [name for name, (_, _, top, _) in good["bare"]["round_insert_rims"].items() if top > 1020]
		self.assertEqual({"13", "17", "18", "19", "22", "23", "24"}, set(front))
		refuses(
			lambda seed: seed["bare"].update({"round_insert_rims": {name: seed["bare"]["round_insert_rims"][name] for name in front}}),
			"outside the features",
		)
		# An insert that ends short of a socket, or a socket beyond its tip.
		insert = good["bare"]["insert_40"]
		tip, (first, second) = insert["tip"], insert["wide_end"]
		toward = lambda point, share: [point[axis] + share * (tip[axis] - point[axis]) for axis in (0, 1)]
		refuses(lambda seed: seed["bare"]["insert_40"].update({"wide_end": [toward(first, 0.3), toward(second, 0.3)]}), r"does not lie at .*: 1\.")
		(tip_seen,) = [pair["wired"] for name, pair in good["wired"]["shared_features"].items() if "tip" in name]
		socket = good["wired"]["sockets"][strip]
		beyond = [tip_seen[axis] + 0.05 * (tip_seen[axis] - socket[axis]) for axis in (0, 1)]
		with mock.patch.object(curator, "LAMP_40_STABILITY_LIMIT", 0.005):
			refuses(lambda seed: seed["wired"]["sockets"].update({strip: beyond}), r"does not lie at .*: -")
		# The solder tab's end, first read as the mouth, is not a corner of the barrel.
		refuses(lambda seed: seed["wired"]["side_socket_barrel"].update({"far_end_corners": [[708, 847], [721, 846]]}), "not one barrel")
		refuses(
			lambda seed: seed["wired"]["side_socket_barrel"].update({"base_end_corners": [[679, 867], [701, 880]]}), "does not point across",
		)
		# A barrel read the wrong way round points out of the insert, away from its opposite edge.
		barrel = good["wired"]["side_socket_barrel"]
		(far_x, far_y), (base_x, base_y) = (
			[sum(corner[axis] for corner in barrel[end]) / 2 for axis in (0, 1)] for end in ("far_end_corners", "base_end_corners")
		)
		behind = [[x + 2 * (far_x - base_x), y + 2 * (far_y - base_y)] for x, y in barrel["base_end_corners"]]
		refuses(lambda seed: seed["wired"]["side_socket_barrel"].update({"base_end_corners": behind}), "does not point across")
		refuses(lambda seed: seed["wired"].update({"sockets": {}}), "do not name its two sockets")
		refuses(lambda seed: seed["wired"]["side_socket_barrel"].update({"placement": strip}), "do not name its two sockets")
		refuses(lambda seed: seed["wired"]["known_sockets"].pop("22"), "do not name the sockets of lamps 22-24")
		# Both readings at the side bracket's site are one socket read twice.
		side_pixel = curator.lamp_40_measurement()["sockets"]["lamp.matrix-40.emitter.2"]["pixel"]
		refuses(lambda seed: seed["wired"]["sockets"].update({strip: side_pixel}), "do not show two separate sockets")
		refuses(lambda seed: seed["wired"]["sockets"].update({strip: [748, 843]}), "do not show two separate sockets")
		refuses(lambda seed: seed["wired"]["known_sockets"].update({"23": [792, 1100]}), "do not land at their inserts")
		for limit, message in (
			("LAMP_40_BULB_LIMIT", "not held closely enough"), ("LAMP_40_CAMERA_LIMIT", "one camera position"),
			("LAMP_40_ERROR_LIMIT", "not placed closely enough"), ("LAMP_40_INSERT_LIMIT", "too far from an end of its insert"), ("LAMP_40_HEIGHT_LIMIT", "do not land at their inserts"),
			("LAMP_40_BOARD_LIMIT", "do not fit"), ("LAMP_40_TRANSFER_LIMIT", "do not fit"),
			("LAMP_40_STABILITY_LIMIT", "single feature"), ("LAMP_40_AXIS_LIMIT", "does not lie at"),
			("LAMP_40_BARREL_LIMIT", "not one barrel"),
		):
			with self.subTest(limit=limit), mock.patch.object(curator, limit, 0.0), self.assertRaisesRegex(RuntimeError, message):
				curator.lamp_40_measurement()

	def test_the_stoplight_sockets_are_measured_on_the_lamp_drawing(self) -> None:
		import curate_high_speed as curator
		import drawing_callouts

		seed = load_json(CALLOUT_SEED_PATH)
		self.assertEqual("williams.high-speed.1986", seed["machine_id"])
		self.assertEqual({}, seed["checks"])
		self.assertEqual({f"lamp.matrix-{address}.emitter" for address in STOPLIGHT_LAMPS}, set(seed["measurements"]))
		positions = []
		for address in STOPLIGHT_LAMPS:
			placement_id = f"lamp.matrix-{address}.emitter"
			(placement,) = self.lamps[address]["spatial"]["placements"]
			x, y = drawing_callouts.measured(seed, placement_id)
			self.assertEqual((x, y), (placement["x"], placement["y"]))
			self.assertTrue(curator._within_control_hull(seed, placement_id, x, y), placement_id)
			self.assertEqual(
				["manual.williams.high-speed.1986", curator.CALLOUT_SOURCE, curator.PHYSICAL_SOURCE],
				placement["provenance"]["source_refs"],
			)
			positions.append((x, y))
		# Red, yellow, green from left to right, in one row left of the 17-19 bank and level with lamp 19.
		self.assertLess(positions[0][0], positions[1][0])
		self.assertLess(positions[1][0], positions[2][0])
		bank = [self.lamps[address]["spatial"]["placements"][0] for address in (17, 18, 19)]
		for x, y in positions:
			self.assertLess(x, min(item["x"] for item in bank))
			self.assertLess(abs(y - bank[2]["y"]), 0.01)
		self.assertLess(max(y for _, y in positions) - min(y for _, y in positions), 0.01)

	def test_lamp_wiring_names_both_a_column_and_a_row_driver(self) -> None:
		# Unlike the switch matrix, this manual's lamp matrix prints row transistors Q80-Q87.
		for address in (1, 8, 57, 64):
			transistor = self.lamps[address]["wiring"]["driver_transistor"]
			self.assertIn("column driver Q", transistor)
			self.assertIn("row driver Q8", transistor)

	def test_every_spatial_placement_is_validated_unique_and_in_range(self) -> None:
		seen: set[str] = set()
		located = 0
		for device in list(self.definition["inputs"]) + list(self.definition["outputs"]):
			spatial = device.get("spatial")
			if spatial is None or spatial["status"] == "not_applicable":
				continue
			self.assertEqual("validated", spatial["status"], device["id"])
			for placement in spatial["placements"]:
				located += 1
				self.assertNotIn(placement["id"], seen)
				seen.add(placement["id"])
				self.assertEqual("playfield", placement["space"])
				for axis in ("x", "y"):
					self.assertGreaterEqual(placement[axis], 0.0)
					self.assertLessEqual(placement[axis], 1.0)
					self.assertLessEqual(len(str(placement[axis]).partition(".")[2]), 6)
				self.assertEqual("validated", placement["provenance"]["status"])
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual(located, report["placement_count"])

	def test_the_trough_and_flippers_land_near_the_front_of_the_playfield(self) -> None:
		switch_pos = _positions(self.switches)
		self.assertGreater(switch_pos[9][1], 0.9)  # outhole
		for address in (10, 11, 12):
			self.assertGreater(switch_pos[address][1], 0.8)
		for address in (37, 38):
			self.assertGreater(switch_pos[address][1], 0.8)
		self.assertGreater(switch_pos[36][1], 0.8)  # ball shooter

	def test_geometric_ordering_regression_assertions(self) -> None:
		switch_pos = _positions(self.switches)
		lamp_pos = _positions(self.lamps)
		solenoid_pos = _positions(self.solenoids)
		# The jet-bumper triangle. The retained table binds 34 and 35 to the wrong two objects; these
		# three assertions are what make that error impossible to reintroduce silently.
		self.assertLess(switch_pos[34][0], switch_pos[35][0], "Lower Left bumper must be left of the Right bumper")
		self.assertLess(switch_pos[33][1], switch_pos[34][1], "Upper Left bumper must sit behind the Lower Left one")
		self.assertLess(switch_pos[33][0], switch_pos[35][0], "Upper Left bumper must be left of the Right bumper")
		# Each bumper coil sits on its own bumper.
		self.assertEqual(switch_pos[33], solenoid_pos[21])
		self.assertEqual(switch_pos[34], solenoid_pos[20])
		self.assertEqual(switch_pos[35], solenoid_pos[19])
		# Hideouts: upper switch behind lower one on each side, and left lane left of right lane.
		self.assertLess(switch_pos[39][1], switch_pos[40][1])
		self.assertLess(switch_pos[47][1], switch_pos[48][1])
		self.assertLess(switch_pos[39][0], switch_pos[47][0])
		self.assertLess(switch_pos[40][0], switch_pos[48][0])
		# Left/right pairs keep their sides.
		self.assertLess(switch_pos[20][0], switch_pos[21][0])  # flipper return lanes
		self.assertLess(switch_pos[31][0], switch_pos[32][0])  # outlanes
		self.assertLess(switch_pos[49][0], switch_pos[50][0])  # slingshot kickers
		self.assertLess(switch_pos[42][0], switch_pos[43][0])  # ramp rollovers
		self.assertLess(switch_pos[51][0], switch_pos[52][0])  # star rollovers
		self.assertLess(switch_pos[37][0], switch_pos[38][0])  # flipper lane change
		self.assertLess(solenoid_pos[17][0], solenoid_pos[18][0])  # slingshot coils
		# Spinners run left, centre, right.
		self.assertLess(switch_pos[44][0], switch_pos[45][0])
		self.assertLess(switch_pos[45][0], switch_pos[46][0])
		# Each spinner's own 1000-point arrow insert keeps the same order (lamps 7, 10, 8).
		self.assertLess(lamp_pos[7][0], lamp_pos[10][0])
		self.assertLess(lamp_pos[10][0], lamp_pos[8][0])
		# Freeway score ladder runs left to right, 25,000 through Lights Extra Ball.
		for lower, upper in zip(range(31, 35), range(32, 36)):
			self.assertLess(lamp_pos[lower][0], lamp_pos[upper][0], (lower, upper))
		# Stoplight banks: red behind yellow behind green on the two vertical banks.
		for red, yellow, green in ((13, 14, 15), (17, 18, 19)):
			self.assertLess(lamp_pos[red][1], lamp_pos[yellow][1])
			self.assertLess(lamp_pos[yellow][1], lamp_pos[green][1])
			self.assertLess(switch_pos[red][1], switch_pos[yellow][1])
			self.assertLess(switch_pos[yellow][1], switch_pos[green][1])
		# The right stoplight bank runs diagonally left to right instead.
		self.assertLess(lamp_pos[22][0], lamp_pos[23][0])
		self.assertLess(lamp_pos[23][0], lamp_pos[24][0])
		self.assertLess(switch_pos[22][0], switch_pos[23][0])
		self.assertLess(switch_pos[23][0], switch_pos[24][0])
		# Each arrow standup's insert sits on the same side of the playfield as its target.
		for address in (25, 26, 27):
			self.assertLess(lamp_pos[address][0], 0.5, address)
			self.assertLess(switch_pos[address][0], 0.5, address)
		for address in (28, 29, 30):
			self.assertGreater(lamp_pos[address][0], 0.5, address)
			self.assertGreater(switch_pos[address][0], 0.5, address)
		# Outlane specials keep their sides.
		self.assertLess(lamp_pos[4][0], lamp_pos[5][0])
		# The two Left Red flashers are both on the left, the two Right Red ones both on the right.
		for placement in self.solenoids[9]["spatial"]["placements"]:
			self.assertLess(placement["x"], 0.5)
		for placement in self.solenoids[12]["spatial"]["placements"]:
			self.assertGreater(placement["x"], 0.5)
		# The two Top Playfield flashers are both near the rear edge.
		for placement in self.solenoids[22]["spatial"]["placements"]:
			self.assertLess(placement["y"], 0.1)
		# Lamp 9's two bulbs are one per flipper return lane.
		left, right = sorted(placement["x"] for placement in self.lamps[9]["spatial"]["placements"])
		self.assertLess(left, 0.5)
		self.assertGreater(right, 0.5)

	def test_mechanism_inventory_covers_every_used_coil_motor_and_relay(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"mechanism.trough", "mechanism.eject-hole", "mechanism.left-hideout", "mechanism.right-hideout",
				"mechanism.ramp-gate", "mechanism.main-ramp", "mechanism.outlane-kickback",
				"mechanism.jet-bumpers", "mechanism.slingshots", "mechanism.spin-targets",
				"mechanism.stoplight-target-banks", "mechanism.standup-target-arrows", "mechanism.flippers",
				"mechanism.police-beacon", "mechanism.traffic-light", "mechanism.knocker",
			},
			set(mechanisms),
		)
		device_ids = {device["id"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		owners: dict[str, str] = {}
		for mechanism in self.definition["mechanisms"]:
			self.assertTrue(mechanism["behavior"].strip(), mechanism["id"])
			self.assertEqual("validated", mechanism["provenance"]["status"], mechanism["id"])
			for reference in list(mechanism["actuators"]) + list(mechanism["sensors"]):
				self.assertIn(reference, device_ids, reference)
			for actuator in mechanism["actuators"]:
				self.assertNotIn(actuator, owners, actuator)
				owners[actuator] = mechanism["id"]
		physical = {
			device["id"]
			for device in self.definition["outputs"]
			if device["kind"] in {"coil", "motor"} and device["availability"] == "used"
		}
		self.assertEqual(set(), physical - set(owners))

	def test_there_are_no_drop_targets_on_this_machine(self) -> None:
		for mechanism in self.definition["mechanisms"]:
			self.assertNotEqual("drop_target_bank", mechanism["kind"], mechanism["id"])
		banks = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.stoplight-target-banks")
		self.assertEqual(9, len(banks["sensors"]))
		self.assertEqual([], banks["actuators"])
		self.assertIn("standup", banks["behavior"])

	def test_the_ramp_gate_has_no_position_sensor(self) -> None:
		gate = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.ramp-gate")
		self.assertEqual("gate", gate["kind"])
		self.assertEqual([], gate["sensors"])
		self.assertIn("D-10884", gate["assembly_part_number"])
		self.assertIn("no switch, opto or sensor part of any kind", gate["behavior"])

	def test_the_police_beacon_is_a_backbox_mechanism_on_solenoid_four(self) -> None:
		beacon = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.police-beacon")
		self.assertEqual("motorized", beacon["kind"])
		self.assertEqual([], beacon["sensors"])
		self.assertEqual("C-10933", beacon["assembly_part_number"])
		self.assertIn("Backbox", beacon["behavior"])
		self.assertEqual([self.solenoids[4]["id"]], beacon["actuators"])

	def test_display_inventory_is_the_six_displays_the_manual_names(self) -> None:
		displays = {display["id"]: display for display in self.definition["displays"]}
		self.assertEqual(
			{
				"display.speeder-1", "display.speeder-2", "display.speeder-3", "display.speeder-4",
				"display.ball-in-play-match", "display.credits",
			},
			set(displays),
		)
		for display in displays.values():
			self.assertEqual("segment", display["kind"])
			self.assertEqual("not_applicable", display["spatial"]["status"])
			self.assertEqual("cabinet_or_service", display["spatial"]["reason"])
		# s11_dispS11: two 7-digit 16-segment, two 7-digit 7-segment, four single small digits.
		self.assertEqual([1, 9, 21, 29], [displays[f"display.speeder-{n}"]["segment_start"] for n in (1, 2, 3, 4)])
		for n in (1, 2, 3, 4):
			self.assertEqual(7, displays[f"display.speeder-{n}"]["width"])
		self.assertEqual(2, displays["display.ball-in-play-match"]["width"])
		self.assertEqual(2, displays["display.credits"]["width"])
		self.assertEqual(0, displays["display.ball-in-play-match"]["segment_start"])
		self.assertEqual(20, displays["display.credits"]["segment_start"])
		for identifier in ("display.ball-in-play-match", "display.credits"):
			self.assertIn("non-contiguous", displays[identifier]["label"])
		self.assertEqual(
			{0, 1, 2, 3, 4, 5},
			{display["controller_index"] for display in displays.values()},
		)

	def test_only_the_ignored_part_number_conflict_remains(self) -> None:
		conflicts = {item["id"]: item for item in self.definition["conflicts"]}
		self.assertEqual({"conflict.coin-lockout-relay-part-number"}, set(conflicts))
		lockout = conflicts["conflict.coin-lockout-relay-part-number"]
		self.assertEqual("ignored", lockout["status"])
		self.assertIn("never its part number", lockout["rationale"])
		self.assertGreaterEqual(len(lockout["source_refs"]), 2)
		self.assertIn("Resolution path:", lockout["description"])
		self.assertIn("16", conflicts["conflict.coin-lockout-relay-part-number"]["path"])
		self.assertIn("904218-696", conflicts["conflict.coin-lockout-relay-part-number"]["description"])
		self.assertIn("404603-22", conflicts["conflict.coin-lockout-relay-part-number"]["description"])
		self.assertEqual("404603-22", self.solenoids[16]["physical"]["part_number"])
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual([], report["unresolved"])
		self.assertEqual(["conflict.coin-lockout-relay-part-number"], report["ignored_conflicts"])
		# The upper-right flipper's button is settled by the Power Wiring Diagram, not a conflict.
		flippers = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.flippers")
		self.assertIn("right cabinet button fires both right flippers", flippers["behavior"])

	def test_sources_are_hashed_licensed_and_free_of_local_paths(self) -> None:
		sources = {source["id"]: source for source in self.definition["sources"]}
		self.assertIn("vpx-script.high-speed-1986", sources)
		self.assertTrue(sources["vpx-script.high-speed-1986"]["known_working"])
		self.assertEqual(
			"149cab01a1fbe7657ffae87f72fa6982ed631653627b938186d5d8ed893195eb",
			sources["vpx-script.high-speed-1986"]["sha256"],
		)
		self.assertEqual(
			"f57801a428f78f85b6cd40f4e47a74bd8e063227355d26ec4f15ef7f11d78af1",
			sources["vpx-table.high-speed-1986"]["sha256"],
		)
		self.assertEqual(
			"4aa21267d2edf016c2450f35e23b01eea74ff07e25b4b9a9d9c472f5c9e8c1dd",
			sources["manual.williams.high-speed.1986"]["sha256"],
		)
		for source in self.definition["sources"]:
			self.assertNotEqual("runtime_scenario", source["kind"])
			self.assertNotEqual("rom_static_analysis", source["kind"])
			if source["kind"] in {"vpx_script", "manual", "service_bulletin"}:
				self.assertTrue(source.get("license"), source["id"])
				self.assertTrue(source.get("attribution"), source["id"])
			for value in source.values():
				if isinstance(value, str):
					self.assertNotIn("e:\\", value.lower())
					self.assertNotIn("e:/", value.lower())
					self.assertNotIn("l:\\", value.lower())
					self.assertNotIn("l:/", value.lower())

	def test_the_pinmame_source_locator_records_the_decoded_initgamefull_expansion(self) -> None:
		core = next(source for source in self.definition["sources"] if source["kind"] == "pinmame_core")
		locator = core["locator"]
		for fragment in (
			"INITGAMEFULL(hs,GEN_S11X,s11_dispS11,0,FLIP_SWNO(37,38),S11_BCDDIAG,0,0,0,49,50,35,34,33,0)",
			"sxx.ssSw = {49,50,35,34,33,0}",
			"sxx.muxSol = 0",
			"wpc.invSw",
			"lines 191-200",
		):
			self.assertIn(fragment, locator, fragment)

	def test_manual_source_declares_every_excerpt_and_every_crop_is_derived(self) -> None:
		manual = next(source for source in self.definition["sources"] if source["id"] == "manual.williams.high-speed.1986")
		excerpts = {excerpt["id"]: excerpt for excerpt in manual["excerpts"]}
		self.assertEqual(
			{
				"excerpt.high-speed.switch-matrix", "excerpt.high-speed.switch-locations",
				"excerpt.high-speed.lamp-matrix", "excerpt.high-speed.lamp-locations",
				"excerpt.high-speed.solenoid-table", "excerpt.high-speed.solenoid-flasher-locations",
				"excerpt.high-speed.general-illumination", "excerpt.high-speed.flipper-circuits",
				"excerpt.high-speed.boards-and-assemblies", "excerpt.high-speed.diagnostics-and-amendments",
			},
			set(excerpts),
		)
		for excerpt in excerpts.values():
			self.assertEqual("manual", excerpt["method"])
			self.assertTrue(excerpt["reviewed"])
			self.assertTrue(excerpt["path"].startswith("evidence/excerpts/williams.high-speed.1986/"))
			if excerpt.get("image"):
				self.assertTrue(excerpt["image_derivation"])
		self.assertEqual(
			10,
			sum(1 for excerpt in excerpts.values() if excerpt.get("image")),
			"every excerpt whose page could be cropped now carries the region it was read from",
		)

	def test_controller_profile_declares_every_used_binding_group(self) -> None:
		profile = load_json(CONTROLLER_PATH)
		self.assertEqual("pinmame.system-11", profile["id"])
		self.assertTrue(profile["inversion_applied_by_emulator"])
		groups = {group["id"]: group for group in profile["groups"]}
		used = {device["binding"]["group"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		self.assertTrue(used <= set(groups))

		def allowed(group_id: str, address: int) -> bool:
			for rule in groups[group_id]["address_rules"]:
				if "values" in rule and address in rule["values"]:
					return True
				if "minimum" in rule and rule["minimum"] <= address <= rule["maximum"]:
					return True
			return False

		for device in list(self.definition["inputs"]) + list(self.definition["outputs"]):
			self.assertTrue(allowed(device["binding"]["group"], device["binding"]["device"]), device["id"])

	def test_knowledge_note_exists_and_is_referenced(self) -> None:
		self.assertEqual("knowledge/williams/high-speed-1986.md", self.definition["knowledge"]["path"])
		self.assertTrue(KNOWLEDGE_PATH.is_file())
		text = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("sxx.ssSw", text)
		self.assertIn("The Getaway", text)  # the sequel must be explicitly disambiguated
		self.assertIn("no drop-target", text.lower().replace("drop targets", "drop-target"))


class HighSpeedCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_high_speed as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		first = canonical_bytes(curator.build())
		second = canonical_bytes(curator.build())
		self.assertEqual(first, second)
		self.assertEqual(first, DEFINITION_PATH.read_bytes())
		self.assertEqual(first, SEED_PATH.read_bytes())

	def test_curator_check_mode_passes_twice_on_the_committed_tree(self) -> None:
		import curate_high_speed as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_requires_an_explicit_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_mode_refuses_drift(self) -> None:
		import curate_high_speed as curator

		original = DEFINITION_PATH.read_bytes()
		try:
			DEFINITION_PATH.write_bytes(original.replace(b"High Speed", b"Hgih Speed", 1))
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
		finally:
			DEFINITION_PATH.write_bytes(original)
		curator.check(ROOT)

	def test_curator_refuses_to_overwrite_a_changed_author_ready_definition(self) -> None:
		import tempfile

		import curate_high_speed as curator

		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder) / DEFINITION_PATH.relative_to(ROOT)
			target.parent.mkdir(parents=True)
			changed = DEFINITION_PATH.read_bytes().replace(b"High Speed", b"Hgih Speed", 1)
			target.write_bytes(changed)
			with self.assertRaisesRegex(RuntimeError, "Refusing to overwrite"):
				curator.generate(Path(folder))
			self.assertEqual(changed, target.read_bytes())

	def test_curator_refuses_a_partial_twin(self) -> None:
		import curate_high_speed as curator

		self.assertFalse(PARTIAL_PATH.exists())
		PARTIAL_PATH.parent.mkdir(parents=True, exist_ok=True)
		PARTIAL_PATH.write_text("{}", encoding="utf-8")
		try:
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
			with self.assertRaises(RuntimeError):
				curator.generate(ROOT)
		finally:
			PARTIAL_PATH.unlink()
		curator.check(ROOT)

	def test_spatial_report_is_regenerated_from_the_definition(self) -> None:
		import curate_high_speed as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		definition = curator.build()
		report = curator.build_spatial_report(definition)
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())
		self.assertEqual(
			curator.render_spatial_report(report),
			SPATIAL_MARKDOWN_PATH.read_text(encoding="utf-8"),
		)

	def test_spatial_report_has_no_blocker(self) -> None:
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual([], report["omitted_outputs"])
		self.assertEqual([], report["blockers"])
		self.assertEqual(2, len(report["lamp_40_measurement"]["sockets"]))
		self.assertEqual([], report["unresolved"])
		self.assertEqual(3, len(report["drawing_measurements"]))
		self.assertEqual(28, len(report["general_illumination"]["sockets"]))
		self.assertEqual(0, report["drawing_callout_check"]["checked"])


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
class HighSpeedRetainedEvidenceTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_high_speed as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		manifest = curator.verify_extraction_manifest(source_root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_retained_table_and_script_hashes_match_the_definition(self) -> None:
		import curate_high_speed as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		table = source_root / "williams/high-speed-1986/source/High Speed (Williams 1986).vpx"
		script = source_root / "williams/high-speed-1986/extracted-vpxtool/script.vbs"
		self.assertEqual(curator.TABLE_SHA256, curator._file_sha256(table))
		self.assertEqual(curator.SCRIPT_SHA256, curator._file_sha256(script))

	def test_manual_hash_matches_the_definition(self) -> None:
		import curate_high_speed as curator

		root = os.environ.get("PINMAME_MANUALS_ROOT")
		if not root:
			self.skipTest("manuals root is not configured")
		manual = (
			Path(root)
			/ "by-machine"
			/ "williams.high-speed.1986"
			/ "archive-williams-high-speed-instruction-manual"
			/ "high_speed_instruction_manual.pdf"
		)
		self.assertEqual(curator.MANUAL_SHA256, curator._file_sha256(manual))

	def test_review_artifacts_match_their_pinned_hashes(self) -> None:
		import curate_high_speed as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		base = Path(root) / "high-speed-1986"
		self.assertEqual(curator.MANUAL_TRANSCRIPTION_SHA256, curator._file_sha256(base / "manual-transcription.md"))
		self.assertEqual(curator.VPX_GEOMETRY_SHA256, curator._file_sha256(base / "vpx-geometry.txt"))

	def test_gi_sockets_reproduce_from_the_retained_extraction(self) -> None:
		import curate_high_speed as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		self.assertEqual(curator.GI_SOCKETS, curator.derive_gi_sockets(source_root))


@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "review-artifacts root is not configured")
class HighSpeedReviewArtifactTests(unittest.TestCase):
	def test_stoplight_measurement_and_photo_artifacts_match_their_pinned_hashes(self) -> None:
		import curate_high_speed as curator
		import drawing_callouts

		root = os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]
		checked = drawing_callouts.verify_retained(load_json(CALLOUT_SEED_PATH), ROOT, None, Path(root))
		self.assertGreater(checked, 1)
		photos = Path(root) / curator.PHYSICAL_EVIDENCE_DIRECTORY / "manifest.json"
		self.assertEqual(curator.PHYSICAL_EVIDENCE_MANIFEST_SHA256, curator._file_sha256(photos))
		for entry in load_json(photos)["files"]:
			self.assertEqual(entry["sha256"], curator._file_sha256(photos.parent / entry["path"]), entry["path"])

	def test_lamp_40_photographs_match_their_pinned_hashes(self) -> None:
		import curate_high_speed as curator

		root = os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]
		manifest = Path(root) / curator.LAMP_40_EVIDENCE_DIRECTORY / "manifest.json"
		self.assertEqual(curator.LAMP_40_EVIDENCE_MANIFEST_SHA256, curator._file_sha256(manifest))
		for entry in load_json(manifest)["files"]:
			self.assertEqual(entry["sha256"], curator._file_sha256(manifest.parent / entry["path"]), entry["path"])
		seed = load_json(curator.LAMP_40_SEED_PATH)
		for view in ("bare", "wired"):
			self.assertEqual(seed[view]["sha256"], curator._file_sha256(Path(root) / seed[view]["path"]))

	def test_retained_vpm_script_library_matches_its_pinned_hashes(self) -> None:
		import curate_high_speed as curator

		root = os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]
		library = Path(root) / "vpm-script-libs"
		self.assertEqual(curator.VPM_S11_SHA256, curator._file_sha256(library / "s11.vbs"))
		self.assertEqual(curator.VPM_CORE_SHA256, curator._file_sha256(library / "core.vbs"))


if __name__ == "__main__":
	unittest.main()

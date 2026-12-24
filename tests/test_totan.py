from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "williams" / "tales-of-the-arabian-nights-1996.json"
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "tales-of-the-arabian-nights-1996.json"
STALE_PARTIAL_PATH = ROOT / "machines" / "partial" / "williams" / "tales-of-the-arabian-nights-1996.json"
REGISTER_SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "tales-of-the-arabian-nights-1996-photo-register.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "tales-of-the-arabian-nights-1996.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-95.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "tales-of-the-arabian-nights-1996.json"

DRIVER_IDS = {"totan_04", "totan_12", "totan_13", "totan_14", "totan_15c"}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {71, 72, 73, 74, 75, 76, 77, 78, 81, 82, 83, 84, 85, 86, 87, 88}
OPTO_ADDRESSES = {31, 32, 33, 34, 35, 36, 37}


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
	import curate_totan as curator
	import sys

	argv = sys.argv
	sys.argv = ["curate_totan.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


class TotanDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_author_ready_identity_and_coverage(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertTrue(set(self.definition["coverage"]["dimensions"].values()) <= {"validated", "not_applicable"})
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["spatial_placement"])
		self.assertEqual("williams.tales-of-the-arabian-nights.1996", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(3824, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1996, self.definition["machine"]["year"])
		self.assertEqual("pinmame.wpc-95", self.definition["controller"]["platform"])
		self.assertEqual("0x80", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_the_withdrawn_gi_conflict_does_not_return(self) -> None:
		# The 2-40 G.I. rows list their connectors under the wrong location columns; the manual's own
		# power-driver connector list (printed 3-26) puts strings 1-3 on the playfield, so the script's
		# use of GI 2 for playfield dimming agrees with the machine and nothing is left in doubt.
		self.assertEqual([], self.definition["conflicts"])

	def test_the_gi_misprint_is_documented_from_the_board_connector_list(self) -> None:
		sources = {source["id"]: source for source in self.definition["sources"]}
		excerpts = {excerpt["id"]: excerpt for excerpt in sources["manual.williams.tales-of-the-arabian-nights.1996"]["excerpts"]}
		board = excerpts["excerpt.totan.power-driver-gi-connectors"]
		self.assertIn("printed 3-26", board["locator"])
		self.assertTrue(board["reviewed"])
		board_text = (ROOT / board["path"]).read_text(encoding="utf-8")
		for line in (
			"| J106-1 | Brown, return, G.I. to playfield |",
			"| J106-7 | White-Brown, 6.8Vac, G.I. to playfield |",
			"| J106-9 | White-Yellow, 6.8Vac, G.I. to playfield |",
			"| J105-5 | Green, return, G.I. to insert panel |",
			"| J105-11 | White-Violet, 6.8Vac, G.I. to inset panel |",
			"| J104-3 | White-Violet, 6.8Vac, G.I. to Coin Door BrdJ2-5 |",
		):
			self.assertIn(line, board_text)
		table_text = (ROOT / excerpts["excerpt.totan.general-illumination"]["path"]).read_text(encoding="utf-8")
		# The misprint itself stays literal in the 2-40 transcription: connectors under the wrong
		# location column, bulbs under the right one.
		self.assertIn("| 01 | ILLUMINATION STRING 1 | G.I. | — | J106-1 | — | Q5 | — | J106-7 | — | Wht-Brn | #44 | — |", table_text)
		self.assertIn("| 04 | \\*ILLUMINATION STRING 4 | G.I. | J105-5 | — | — | Q2 | J105-10 | — | — | Wht-Grn | — | #555 |", table_text)
		for address in (0, 1, 2, 3, 4):
			self.assertIn("wrong location column", self.gi[address]["physical"]["notes"], address)
		self.assertIn("runtime.totan.attract-gi-dimming", sources)
		self.assertEqual("runtime_scenario", sources["runtime.totan.attract-gi-dimming"]["kind"])

	def test_the_stale_partial_artifact_is_gone(self) -> None:
		self.assertFalse(STALE_PARTIAL_PATH.exists())
		self.assertTrue(DEFINITION_PATH.is_file())
		self.assertTrue(KNOWLEDGE_PATH.is_file())

	def test_every_totan_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		for driver in self.definition["drivers"]:
			self.assertIn(driver["physical_compatibility"], {"identical", "compatible"}, driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual("totan_14", by_id["totan_04"]["clone_of"])
		self.assertEqual("totan_14", by_id["totan_12"]["clone_of"])
		self.assertEqual("totan_14", by_id["totan_13"]["clone_of"])
		self.assertEqual("totan_14", by_id["totan_15c"]["clone_of"])
		self.assertNotIn("clone_of", by_id["totan_14"])
		self.assertEqual("compatible", by_id["totan_15c"]["physical_compatibility"])

	def test_the_full_wpc95_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(bindings(self.definition, "inputs", "pinmame.input.dip")))
		for address in sorted(UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_printed_opto_polarity_matches_pinmame_with_zero_disagreement(self) -> None:
		import curate_totan as curator

		# Column index 3 (0-based) is 0x7f: rows 1-7 (addresses 31-37) are the only opto column, and
		# PinMAME normalizes exactly that set -- zero polarity conflicts on this game, unlike Monster
		# Bash's Dracula-position asymmetry.
		mask = (0x00, 0x00, 0x00, 0x7f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00)
		self.assertEqual(0x7f, mask[3])
		self.assertEqual(curator.OPTO_SWITCHES, curator.PINMAME_NORMALIZED_OPTO_SWITCHES)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {24}):
			switch = self.switches[address]
			self.assertEqual(address in OPTO_ADDRESSES, switch["normally_closed"], address)
			if address in OPTO_ADDRESSES:
				self.assertEqual("opto", switch["physical"]["switch_type"], address)
		self.assertEqual("constant", self.switches[24]["kind"])
		self.assertTrue(self.switches[24]["constant_active"])
		self.assertTrue(self.switches[24]["initial_active"])
		self.assertEqual("constant", self.switches[24]["spatial"]["reason"])

	def test_each_flipper_button_has_two_optos_that_rest_open(self) -> None:
		for address in (111, 112, 113, 114, 116, 118):
			self.assertEqual("used", self.switches[address]["availability"], address)
			self.assertFalse(self.switches[address]["normally_closed"], address)
		for address in (115, 117):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
			self.assertNotIn("normally_closed", self.switches[address])
		for side, first, second in (("right", 112, 116), ("left", 114, 118)):
			for address in (first, second):
				self.assertEqual([f"flipper.lower.{side}.button"], self.switches[address]["roles"], address)
				self.assertEqual("opto", self.switches[address]["physical"]["switch_type"], address)
				self.assertIn(f"of the {side} cabinet button's Flipper Opto Board", self.switches[address]["physical"]["notes"])
				self.assertIn("runtime.totan.flipper-button-polarity", self.switches[address]["provenance"]["source_refs"])

	def test_the_full_wpc95_output_space_is_enumerated_with_honest_kinds(self) -> None:
		expected_solenoids = set(range(1, 65))
		self.assertEqual(expected_solenoids, set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(0, 5)), set(self.gi))
		for address in list(range(17, 21)) + list(range(22, 29)):
			self.assertEqual("flasher", self.solenoids[address]["kind"], address)
		self.assertEqual("motor", self.solenoids[21]["kind"])
		for address in (29, 30, 31, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("virtual", self.solenoids[address]["spatial"]["reason"], address)
		for address in range(51, 65):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("unused", self.solenoids[address]["availability"], address)

	def test_no_unfitted_solenoid_positions_between_1_and_36(self) -> None:
		# Unlike Monster Bash (4, 7, and unfitted 33-36), every printed position 1-36 on this game is
		# physically fitted; there is a real knocker on address 7.
		for address in list(range(1, 29)) + [33, 34, 35, 36]:
			self.assertEqual("used", self.solenoids[address]["availability"], address)
		self.assertIn("knocker", self.solenoids[7]["label"].lower())
		self.assertEqual("not_applicable", self.solenoids[7]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", self.solenoids[7]["spatial"]["reason"])

	def test_flipper_manual_address_mapping_no_upper_flipper_translation(self) -> None:
		manual_aliases = {
			address: {alias["value"] for alias in self.solenoids[address]["aliases"] if alias["namespace"] == "manual.address"}
			for address in (45, 46, 47, 48, 33, 34, 35, 36)
		}
		self.assertEqual({"29"}, manual_aliases[45])
		self.assertEqual({"30"}, manual_aliases[46])
		self.assertEqual({"31"}, manual_aliases[47])
		self.assertEqual({"32"}, manual_aliases[48])
		# Printed 33-36 are NOT translated (contrast Monster Bash's 37/38 -> 41/42 LPDC mirror): this
		# game declares no FLIP_SOL(FLIP_UR)/FLIP_SOL(FLIP_UL) bit, so core_getSol serves them as plain
		# driver-board bits at their own printed address.
		self.assertEqual({"33"}, manual_aliases[33])
		self.assertEqual({"34"}, manual_aliases[34])
		self.assertEqual({"35"}, manual_aliases[35])
		self.assertEqual({"36"}, manual_aliases[36])
		self.assertEqual("Left Diverter Power", self.solenoids[33]["label"])
		self.assertEqual("Left Diverter Hold", self.solenoids[34]["label"])
		self.assertEqual("Vanish Magnet", self.solenoids[35]["label"])
		self.assertEqual("Loop Post Diverter", self.solenoids[36]["label"])
		for address in (33, 34, 35, 36):
			self.assertEqual("used", self.solenoids[address]["availability"], address)
			self.assertNotIn("flipper", self.solenoids[address]["label"].lower())

	def test_physical_solenoid_wiring_connections_are_unique(self) -> None:
		connections: dict[tuple[object, object], int] = {}
		for address, device in self.solenoids.items():
			if device["kind"] == "virtual" or device["availability"] != "used":
				continue
			wiring = device.get("wiring", {})
			connection = wiring.get("control_connection")
			if not connection:
				continue
			key = (wiring.get("board"), connection)
			self.assertNotIn(key, connections, f"{address} duplicates {connections.get(key)}")
			connections[key] = address
		self.assertEqual("J116-1", self.solenoids[1]["wiring"]["control_connection"])
		self.assertEqual("Q72", self.solenoids[1]["wiring"]["driver_transistor"])

	def test_gi_playfield_strings_place_every_bulb_and_backbox_strings_are_not_applicable(self) -> None:
		# Strings 1-3 (public 0-2) are the dimmable playfield strings; photographs give each bulb its string.
		for address, count, wires in ((0, 14, "Brown and White-Brown"), (1, 14, "Orange and White-Orange"), (2, 16, "Yellow and White-Yellow")):
			device = self.gi[address]
			self.assertEqual("used", device["availability"], address)
			self.assertEqual(count, device["physical"]["quantity"], address)
			placements = device["spatial"]["placements"]
			self.assertEqual([f"gi.string-{address + 1}.emitter.{number}" for number in range(1, count + 1)], [item["id"] for item in placements])
			self.assertEqual("#44", device["physical"]["notes"].split("printed bulb type ")[1][:3], address)
			self.assertIn(f"Its wires are {wires}, and it feeds {count} bulbs", device["physical"]["notes"])
		# Below the middle of the playfield each slingshot, inlane and flipper lane belongs to its own side's string.
		self.assertTrue(all(item["x"] > 0.6 for item in self.gi[0]["spatial"]["placements"] if item["y"] > 0.3))
		self.assertTrue(all(item["x"] < 0.3 for item in self.gi[2]["spatial"]["placements"]))
		self.assertTrue(all(item["y"] < 0.45 for item in self.gi[1]["spatial"]["placements"]))
		# The bulbs under the jet bumper caps share the coils' centres.
		bulbs = {item["id"]: (item["x"], item["y"]) for item in self.gi[1]["spatial"]["placements"]}
		for bulb, coil in (("gi.string-2.emitter.1", 12), ("gi.string-2.emitter.3", 14), ("gi.string-2.emitter.4", 13)):
			(centre,) = self.solenoids[coil]["spatial"]["placements"]
			self.assertEqual((centre["x"], centre["y"]), bulbs[bulb])
		# Strings 4-5 (public 3-4) are the always-on backbox insert-panel strings; string 5 also feeds
		# the coin door through J104.
		for address in (3, 4):
			self.assertEqual("not_applicable", self.gi[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"], address)
			self.assertEqual("used", self.gi[address]["availability"], address)
			self.assertIn("#555", self.gi[address]["physical"]["notes"], address)
		self.assertEqual(["cabinet.insert-panel"], self.gi[3]["roles"])
		self.assertEqual(["cabinet.insert-panel", "cabinet.coin-door"], self.gi[4]["roles"])
		self.assertIn("J104", self.gi[4]["physical"]["notes"])
		self.assertIn("coin door", self.gi[4]["physical"]["notes"])

	def test_lamp_quantities_and_cabinet_lamps_are_explicit(self) -> None:
		self.assertEqual(2, self.lamps[28]["physical"]["quantity"])
		self.assertEqual(2, len(self.lamps[28]["spatial"]["placements"]))
		for address in sorted(MATRIX_ADDRESSES - {28, 88}):
			self.assertEqual(1, self.lamps[address]["physical"]["quantity"], address)
			self.assertEqual(1, len(self.lamps[address]["spatial"]["placements"]), address)
			self.assertEqual("used", self.lamps[address]["availability"], address)
		self.assertEqual("not_applicable", self.lamps[88]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", self.lamps[88]["spatial"]["reason"])
		self.assertEqual(["cabinet.start"], self.lamps[88]["roles"])
		self.assertEqual("Magic Carpet", self.lamps[31]["label"])
		self.assertEqual("Outlane Special", self.lamps[28]["label"])
		self.assertEqual("Start Button", self.lamps[88]["label"])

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
		self.assertEqual("author_ready", report["status"])
		self.assertNotIn("unresolved", report)
		self.assertEqual(hashlib.sha256(REGISTER_SEED_PATH.read_bytes()).hexdigest(), report["source_hashes"]["photo_register_seed_sha256"])
		self.assertEqual(located, report["placement_count"])

	def test_flashers_and_skill_targets_are_measured(self) -> None:
		import curate_totan as curator

		positions = curator.photo_register()["positions"]
		for address, count in ((16, 2), (17, 2), (20, 1), (25, 2), (26, 2), (28, 1)):
			placements = self.solenoids[address]["spatial"]["placements"]
			base = self.solenoids[address]["id"]
			self.assertEqual([f"{base}.emitter", f"{base}.emitter.2"][:count], [item["id"] for item in placements], address)
			for item in placements:
				if item["id"] in positions:
					self.assertEqual((positions[item["id"]]["x"], positions[item["id"]]["y"]), (item["x"], item["y"]))
		# 25 and 26 also light the two domes of the back panel, and one bulb each in the backbox.
		for address, x in ((25, 0.155), (26, 0.889)):
			self.assertEqual(3, self.solenoids[address]["physical"]["quantity"])
			self.assertEqual((x, 0.0), tuple(self.solenoids[address]["spatial"]["placements"][1][axis] for axis in ("x", "y")))
		for address, name in curator.SKILL_READS.items():
			(target,) = self.switches[address]["spatial"]["placements"]
			self.assertEqual((positions[name]["x"], positions[name]["y"]), (target["x"], target["y"]))
		self.assertEqual(2, len(self.switches[46]["spatial"]["placements"]))

	def test_photo_register_refuses_moved_or_unchecked_reads(self) -> None:
		import curate_totan as curator
		import playfield_register

		seed = load_json(REGISTER_SEED_PATH)
		register = curator.photo_register()
		self.assertTrue(all(item["enclosed"] for item in register["positions"].values()))
		name = "gi.string-3.emitter.8"
		position = seed["positions"][name]
		moved = copy.deepcopy(seed)
		moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 60
		with self.assertRaises(ValueError):
			playfield_register.evaluate(moved, curator.register_objects())
		unchecked = copy.deepcopy(seed)
		unchecked["positions"][name]["checks"] = []
		with self.assertRaises(ValueError):
			playfield_register.evaluate(unchecked, curator.register_objects())

	def test_back_panel_lamps_agree_from_both_photographs(self) -> None:
		import curate_totan as curator

		seed = load_json(REGISTER_SEED_PATH)
		panel = curator.back_panel()
		self.assertEqual(4, len(panel["placements"]))
		for name, hole in panel["placements"].items():
			address = int(name.split("-")[1][0]) - 1
			(placement,) = [item for item in self.gi[address]["spatial"]["placements"] if item["id"] == name]
			self.assertEqual((panel["holes"][hole]["x"], 0.0), (placement["x"], placement["y"]))
		for view in ("front", "bare"):
			moved = copy.deepcopy(seed)
			moved["back_panel"][view]["holes"]["panel-left-inner"][1] += 60
			moved["back_panel"][view]["holes"]["panel-left-inner"][0] += 60
			with self.assertRaises(RuntimeError):
				curator.back_panel(moved)
		moved = copy.deepcopy(seed)
		moved["back_panel"]["bare"]["controls"][0]["pixel"][0] += 60
		with self.assertRaises(RuntimeError):
			curator.back_panel(moved)

	def test_geometric_ordering_regression_assertions(self) -> None:
		switch_x = {addr: pos[0] for addr, pos in _switch_positions(self.switches).items()}
		switch_y = {addr: pos[1] for addr, pos in _switch_positions(self.switches).items()}
		lamp_x = {addr: pos[0] for addr, pos in _emitter_positions(self.lamps).items()}
		# Left/right standup banks: three distinct, monotonically-ordered target positions each.
		left_bank_y = [p["y"] for p in self.switches[61]["spatial"]["placements"]]
		right_bank_y = [p["y"] for p in self.switches[62]["spatial"]["placements"]]
		self.assertEqual(3, len(set(left_bank_y)))
		self.assertEqual(3, len(set(right_bank_y)))
		self.assertEqual(sorted(left_bank_y, reverse=True), left_bank_y)
		self.assertEqual(sorted(right_bank_y, reverse=True), right_bank_y)
		# Left jet bumper sits left of right jet bumper.
		self.assertLess(switch_x[53], switch_x[54])
		# Left cage opto sits left of right cage opto (mirrored inlanes).
		self.assertLess(switch_x[36], switch_x[37])
		# Outlane is outboard of inlane on both sides.
		self.assertLess(switch_x[16], switch_x[26])
		self.assertGreater(switch_x[27], switch_x[17])
		# Left slingshot sits left of right slingshot; lamp inserts agree.
		self.assertLess(switch_x[51], switch_x[52])
		self.assertLess(lamp_x[48], lamp_x[47])
		self.assertLess(lamp_x[47], lamp_x[46])
		# Lower-left flipper coil anchor sits left of lower-right flipper coil anchor.
		left_flip = self.solenoids[47]["spatial"]["placements"][0]
		right_flip = self.solenoids[45]["spatial"]["placements"][0]
		self.assertLess(left_flip["x"], right_flip["x"])
		# Outlane-special lamp pair: right-side placement has the larger x.
		outlane_positions = sorted(p["x"] for p in self.lamps[28]["spatial"]["placements"])
		self.assertLess(outlane_positions[0], 0.1)
		self.assertGreater(outlane_positions[1], 0.8)

	def test_mechanism_inventory_covers_every_used_coil_or_motor(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"mechanism.knocker",
				"mechanism.trough", "mechanism.cages", "mechanism.vanishing-ball", "mechanism.lock",
				"mechanism.bazaar-scoop", "mechanism.ramp-magnet", "mechanism.ramp-diverter",
				"mechanism.playfield-diverter", "mechanism.loop-post-diverter",
				"mechanism.spinning-lamp-unit", "mechanism.genie", "mechanism.slingshots",
				"mechanism.jet-bumpers", "mechanism.lower-flippers", "mechanism.left-kicker",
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
		self.assertIn("no PinMAME mech table", mechanisms["mechanism.spinning-lamp-unit"]["behavior"])
		self.assertIn("rock angle", mechanisms["mechanism.genie"]["behavior"])

	def test_relationships_use_proven_causality_only(self) -> None:
		relationships = {item["id"]: item for item in self.definition["relationships"]}
		self.assertEqual({"relationship.trough-eject-opto"}, set(relationships))
		self.assertEqual("switch.matrix-31", relationships["relationship.trough-eject-opto"]["destination"])
		self.assertEqual("pulse", relationships["relationship.trough-eject-opto"]["kind"])

	def test_display_inventory_is_the_backbox_dmd(self) -> None:
		displays = self.definition["displays"]
		self.assertEqual(1, len(displays))
		self.assertEqual("dmd", displays[0]["kind"])
		self.assertEqual(128, displays[0]["width"])
		self.assertEqual(32, displays[0]["height"])
		self.assertEqual("not_applicable", displays[0]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", displays[0]["spatial"]["reason"])

	def test_sources_are_hashed_licensed_and_free_of_local_paths(self) -> None:
		sources = {source["id"]: source for source in self.definition["sources"]}
		self.assertIn("vpx-script.totan-jpsalas-flupper-1-0", sources)
		self.assertTrue(sources["vpx-script.totan-jpsalas-flupper-1-0"]["known_working"])
		self.assertEqual(
			"c4a742f2188c9e3dcba70a7717d5b8985bbd1d913cc05c17df3b2f9d341b876b",
			sources["vpx-script.totan-jpsalas-flupper-1-0"]["sha256"],
		)
		self.assertEqual(
			"487375925e6f44998cd416b6d28983f08144d2bfe7a1432ac9ad16af7b23fec0",
			sources["vpx-table.totan-jpsalas-flupper-1-0"]["sha256"],
		)
		self.assertNotIn("rom.totan", sources)
		runtime = sources["runtime.totan.attract-gi-dimming"]
		self.assertEqual("runtime_scenario", runtime["kind"])
		self.assertEqual("fea7675de0c9f542bbf3841a1bc4728bb1e13bcbcb98908dfc65ecf7186bf572", runtime["sha256"])
		# The run came from a committed, schema-validated scenario whose bytes the locator pins.
		import curate_totan as curator

		self.assertEqual(curator.FLIPPER_PROBE_SCENARIO_SHA256, hashlib.sha256((ROOT / curator.FLIPPER_PROBE_SCENARIO_PATH).read_bytes()).hexdigest())
		scenario_path = ROOT / curator.RUNTIME_GI_SCENARIO_PATH
		self.assertEqual(curator.RUNTIME_GI_SCENARIO_SHA256, hashlib.sha256(scenario_path.read_bytes()).hexdigest())
		self.assertIn(curator.RUNTIME_GI_SCENARIO_SHA256, runtime["locator"])
		self.assertIn(curator.RUNTIME_GI_MANIFEST_SHA256, runtime["locator"])
		scenario = load_json(scenario_path)
		self.assertEqual("pinmame-harness-scenario", scenario["format"])
		self.assertEqual("totan_14", scenario["game"])
		from jsonschema import Draft202012Validator

		Draft202012Validator(load_json(ROOT / "schemas" / "harness-scenario.schema.json")).validate(scenario)
		self.assertTrue(runtime["uri"].startswith("external:pinmame-review-artifacts/"))
		for source in self.definition["sources"]:
			if source["id"] not in {"runtime.totan.attract-gi-dimming", "runtime.totan.flipper-button-polarity"}:
				self.assertNotEqual("runtime_scenario", source["kind"])
			self.assertNotEqual("rom_static_analysis", source["kind"])
			if source["kind"] in {"vpx_script", "manual", "service_bulletin"}:
				self.assertTrue(source.get("license"), source["id"])
				self.assertTrue(source.get("attribution"), source["id"])
			for value in source.values():
				if isinstance(value, str):
					self.assertNotIn("l:\\", value.lower())
					self.assertNotIn("l:/", value.lower())

	def test_controller_profile_declares_every_used_binding_group(self) -> None:
		profile = load_json(CONTROLLER_PATH)
		self.assertEqual("pinmame.wpc-95", profile["id"])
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


def _switch_positions(switches: dict[int, dict[str, object]]) -> dict[int, tuple[float, float]]:
	result: dict[int, tuple[float, float]] = {}
	for address, device in switches.items():
		spatial = device["spatial"]
		if spatial["status"] == "not_applicable":
			continue
		placement = spatial["placements"][0]
		result[address] = (placement["x"], placement["y"])
	return result


def _emitter_positions(lamps: dict[int, dict[str, object]]) -> dict[int, tuple[float, float]]:
	result: dict[int, tuple[float, float]] = {}
	for address, device in lamps.items():
		spatial = device["spatial"]
		if spatial["status"] == "not_applicable":
			continue
		placement = spatial["placements"][0]
		result[address] = (placement["x"], placement["y"])
	return result


class TotanCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_totan as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		first = canonical_bytes(curator.build())
		second = canonical_bytes(curator.build())
		self.assertEqual(first, second)
		self.assertEqual(first, DEFINITION_PATH.read_bytes())
		self.assertEqual(first, SEED_PATH.read_bytes())

	def test_curator_check_mode_passes_twice_on_the_committed_tree(self) -> None:
		import curate_totan as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_requires_an_explicit_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_mode_refuses_drift(self) -> None:
		import curate_totan as curator

		original = DEFINITION_PATH.read_bytes()
		try:
			DEFINITION_PATH.write_bytes(original.replace(b"Tales of the Arabian Nights", b"Tales of the Arabian Days", 1))
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
		finally:
			DEFINITION_PATH.write_bytes(original)
		curator.check(ROOT)

	def test_spatial_report_is_regenerated_from_the_definition(self) -> None:
		import curate_totan as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		report = curator.build_spatial_report(curator.build())
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
class TotanRetainedEvidenceTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_totan as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		manifest = curator.verify_extraction_manifest(source_root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_retained_table_and_script_hashes_match_the_definition(self) -> None:
		import curate_totan as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		table = source_root / "williams/tales-of-the-arabian-nights-1996/source/Tales of the Arabian Nights (Williams 1996).vpx"
		script = source_root / "williams/tales-of-the-arabian-nights-1996/extracted-vpxtool/script.vbs"
		self.assertEqual(curator.TABLE_SHA256, curator._file_sha256(table))
		self.assertEqual(curator.SCRIPT_SHA256, curator._file_sha256(script))

	def test_manual_transcription_matches_its_pinned_hash(self) -> None:
		import curate_totan as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		transcription = Path(root) / "tales-of-the-arabian-nights-1996" / "manual-transcription.md"
		self.assertEqual(curator.MANUAL_TRANSCRIPTION_SHA256, curator._file_sha256(transcription))

	def test_retained_photographs_match_the_register(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		seed = load_json(REGISTER_SEED_PATH)
		for name, page in seed["pages"].items():
			self.assertEqual("review-artifacts", page["image"]["root"])
			self.assertEqual(page["image"]["sha256"], hashlib.sha256((Path(root) / page["image"]["path"]).read_bytes()).hexdigest(), name)
		folder = Path(root) / seed["retained_artifacts"]["directory"]
		self.assertEqual(seed["retained_artifacts"]["manifest_sha256"], hashlib.sha256((folder / "manifest.json").read_bytes()).hexdigest())
		for item in load_json(folder / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], hashlib.sha256((folder / item["path"]).read_bytes()).hexdigest(), item["path"])

	def test_flipper_button_run_fires_each_flipper_from_both_optos(self) -> None:
		import curate_totan as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		folder = Path(root).parent / "runtime-evidence" / curator.FLIPPER_PROBE_DIRECTORY if root else None
		if folder is None or not folder.is_dir():
			self.skipTest("the retained runtime evidence is not configured")
		self.assertEqual(curator.FLIPPER_PROBE_RUN_SHA256, curator._file_sha256(folder / "run.json"))
		self.assertEqual(curator.FLIPPER_PROBE_MANIFEST_SHA256, curator._file_sha256(folder / "manifest.json"))
		run = load_json(folder / "run.json")
		self.assertIsNone(run["failure"])
		self.assertEqual(curator.FLIPPER_PROBE_LIBRARY_SHA256, run["library_sha256"])
		pressed, fired = None, {}
		for event in run["events"]:
			if event["event"] == "switch" and event["number"] in (112, 114, 115, 116, 118):
				pressed = event["number"] if event["state"] else None
				if pressed:
					fired[pressed] = set()
			elif event["event"] == "solenoid" and event["number"] in (45, 46, 47, 48) and event["state"]:
				self.assertIsNotNone(pressed)
				fired[pressed].add(event["number"])
		self.assertEqual({112: {45, 46}, 116: {45, 46}, 114: {47, 48}, 118: {47, 48}, 115: set()}, fired)

	def test_gi_harness_run_matches_its_pinned_hashes_and_moves_gi_0_2_together(self) -> None:
		import curate_totan as curator
		from pinmame_game_defs.jsonio import canonical_bytes

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		run_path = Path(root) / curator.RUNTIME_GI_RUN_RELATIVE_PATH
		self.assertEqual(curator.RUNTIME_GI_RUN_SHA256, curator._file_sha256(run_path))
		run = load_json(run_path)
		self.assertEqual(curator.RUNTIME_LIBRARY_SHA256, run["library_sha256"])
		self.assertEqual("totan_14", run["game"])
		self.assertIsNone(run["failure"])
		self.assertEqual(curator.RUNTIME_GI_SCENARIO_SHA256, run["scenario"]["sha256"])
		# The manifest pins the run JSON and its whole PinMAME state directory, and is recomputed here.
		manifest_path = Path(root) / curator.RUNTIME_GI_MANIFEST_RELATIVE_PATH
		manifest = load_json(manifest_path)
		self.assertEqual(curator.RUNTIME_GI_MANIFEST_SHA256, hashlib.sha256(canonical_bytes(manifest)).hexdigest())
		harness = manifest_path.parent
		members = [harness / "run3-scenario-attract.json"] + [
			path for path in (harness / "run3-scenario-state").rglob("*") if path.is_file()
		]
		recomputed = sorted(
			(
				{
					"path": path.relative_to(harness).as_posix(),
					"size": path.stat().st_size,
					"sha256": curator._file_sha256(path),
				}
				for path in members
			),
			key=lambda item: item["path"],
		)
		self.assertEqual(recomputed, manifest["files"])
		self.assertEqual(curator.RUNTIME_GI_MANIFEST_FILE_COUNT, len(recomputed))
		self.assertEqual(curator.RUNTIME_GI_MANIFEST_TOTAL_BYTES, sum(item["size"] for item in recomputed))
		gi_events = [event for event in run["events"] if event.get("event") == "gi"]
		# GI 3/4 are set once at start-up and never change (WPC-95 always-on triacs).
		self.assertEqual([8], [event["state"] for event in gi_events if event["number"] == 3])
		self.assertEqual([8], [event["state"] for event in gi_events if event["number"] == 4])
		# In this attract-mode run GI 0-2 move between levels 0 and 3-8 (never 1 or 2) and spend the
		# same time at each level within sampling jitter.
		dwell: dict[int, dict[int, float]] = {0: {}, 1: {}, 2: {}}
		state = {0: 8, 1: 8, 2: 8}
		last = 0.0
		for event in gi_events:
			for number in dwell:
				dwell[number][state[number]] = dwell[number].get(state[number], 0.0) + event["time_s"] - last
			last = event["time_s"]
			if event["number"] in state:
				state[event["number"]] = event["state"]
		for number in dwell:
			self.assertEqual({0, 3, 4, 5, 6, 7, 8}, set(dwell[number]), number)
		for level in range(3, 9):
			values = [dwell[number].get(level, 0.0) for number in dwell]
			self.assertGreater(min(values), 0.0, level)
			self.assertLess(max(values) - min(values), 1.0, level)


if __name__ == "__main__":
	unittest.main()

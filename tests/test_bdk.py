from __future__ import annotations

import contextlib
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

from pinmame_game_defs.spatial import SPATIAL_RETROFIT_PENDING_MACHINE_IDS
from pinmame_game_defs.validation import validate_machine


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_bdk_home_spatial as home_spatial  # noqa: E402
import curate_bdk_pro_spatial as pro_spatial  # noqa: E402
import drawing_callouts  # noqa: E402

PRO_PATH = ROOT / "machines" / "partial" / "stern" / "batman-the-dark-knight-pro-2008.json"
HOME_PATH = ROOT / "machines" / "partial" / "stern" / "batman-the-dark-knight-standard-home-edition-2010.json"
PRO_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "batman-the-dark-knight-pro-boot-start.json"
HOME_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "batman-the-dark-knight-home-boot-start-and-diagnostics.json"
HOME_KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "batman-the-dark-knight-standard-home-edition-2010.md"


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class BatmanDarkKnightDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.home = load_json(HOME_PATH)
		cls.pro_evidence = load_json(PRO_EVIDENCE_PATH)
		cls.home_evidence = load_json(HOME_EVIDENCE_PATH)
		cls.home_knowledge = HOME_KNOWLEDGE_PATH.read_text(encoding="utf-8")

	def test_two_physical_products_keep_their_own_identity_and_status(self) -> None:
		self.assertEqual(("stern.batman-the-dark-knight-pro.2008", 5307, 2008), (self.pro["machine"]["id"], self.pro["machine"]["ipdb_id"], self.pro["machine"]["year"]))
		self.assertEqual(("stern.batman-the-dark-knight-standard-home-edition.2010", 5583, 2010), (self.home["machine"]["id"], self.home["machine"]["ipdb_id"], self.home["machine"]["year"]))
		self.assertEqual(("partial", ["spatial_placement"]), (self.pro["coverage"]["status"], self.pro["coverage"]["missing"]))
		self.assertEqual(("partial", ["spatial_placement"]), (self.home["coverage"]["status"], self.home["coverage"]["missing"]))
		for definition in (self.pro, self.home):
			self.assertEqual(2, definition["schema_version"])
			self.assertEqual("complete", definition["knowledge"]["status"])
			self.assertEqual([], definition["conflicts"])
		self.assertFalse((ROOT / "machines" / "stubs" / "bdk_294.json").exists())
		self.assertFalse((ROOT / "knowledge" / "stubs" / "bdk_294.md").exists())

	def test_driver_family_is_exhaustive_and_split_at_bdk_300(self) -> None:
		pro_drivers = {driver["id"] for driver in self.pro["drivers"]}
		home_drivers = {driver["id"] for driver in self.home["drivers"]}
		self.assertEqual({"bdk_130", "bdk_150", "bdk_160", "bdk_200", "bdk_210", "bdk_220", "bdk_240", "bdk_290", "bdk_294"}, pro_drivers)
		self.assertEqual({"bdk_300"}, home_drivers)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(pro_drivers | home_drivers, {driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("bdk_")})
		self.assertEqual("stern.batman-the-dark-knight-standard-home-edition.2010", next(driver for driver in catalog["drivers"] if driver["id"] == "bdk_300")["machine_id"])

	def test_complete_input_spaces_and_model_specific_start_troughs(self) -> None:
		expected_switches = set(range(1, 73)) | set(range(81, 89)) | set(range(-7, 1))
		for definition in (self.pro, self.home):
			self.assertEqual(expected_switches, set(bindings(definition, "inputs", "pinmame.input.switch")))
			self.assertEqual(set(range(1, 9)), set(bindings(definition, "inputs", "pinmame.input.dip")))
		pro = bindings(self.pro, "inputs", "pinmame.input.switch")
		home = bindings(self.home, "inputs", "pinmame.input.switch")
		self.assertEqual(("Start button", "Tournament Start"), (pro[16]["label"], pro[15]["label"]))
		self.assertEqual(("Start button", "Tournament Start"), (home[35]["label"], home[34]["label"]))
		self.assertEqual(["Trough 4 left", "Trough 3", "Trough 2", "Trough 1 right", "Trough jam"], [pro[number]["label"] for number in range(18, 23)])
		self.assertEqual(["Trough 3 left", "Trough 2", "Trough 1 right", "Trough jam"], [home[number]["label"] for number in range(53, 57)])
		self.assertEqual("Scarecrow crane hit", home[85]["label"])
		self.assertIn("matrix sweep covers only addresses 1-64", home[85]["physical"]["notes"])
		self.assertTrue(home[83]["normally_closed"])
		self.assertTrue(home[81]["normally_closed"])
		self.assertEqual("opto", pro[23]["physical"]["switch_type"])

	def test_switch_pulse_contract_distinguishes_observed_pro_behavior_from_home_inference(self) -> None:
		pro = bindings(self.pro, "inputs", "pinmame.input.switch")
		home = bindings(self.home, "inputs", "pinmame.input.switch")
		pro_matrix_pulses = {address for address in range(1, 65) if pro[address]["availability"] == "used" and pro[address]["pulse"]}
		home_matrix_pulses = {address for address in range(1, 65) if home[address]["availability"] == "used" and home[address]["pulse"]}
		self.assertEqual({1, 2, 3, 4, 5, 6, 11, 13, 14, 26, 27, 30, 31, 32, 34, 35, 36, 37, 38, 39, 41, 42, 47, 48, 49}, pro_matrix_pulses)
		self.assertEqual({4, 5, 7, 8, 9, 16, 17, 18, 19, 20, 21, 22, 23, 25, 29, 45, 48, 49, 59, 60, 61, 62, 63, 64}, home_matrix_pulses)
		self.assertFalse(home[26]["pulse"])
		self.assertIn("not contact duration", home[26]["physical"]["notes"])
		self.assertIn("functional inference", home[26]["physical"]["notes"])

	def test_q_outputs_are_complete_and_variant_specific(self) -> None:
		expected = set(range(1, 34)) | set(range(51, 67))
		pro = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		home = bindings(self.home, "outputs", "pinmame.output.solenoid")
		self.assertEqual(expected, set(pro))
		self.assertEqual(expected, set(home))
		self.assertEqual({20}, {address for address in range(1, 33) if pro[address]["availability"] == "unused"})
		self.assertEqual({5, 7, 12, 13, 14, 20, 30}, {address for address in range(1, 33) if home[address]["availability"] == "unused"})
		self.assertEqual(("Joker motor", "motor", "BRN"), (pro[26]["label"], pro[26]["kind"], pro[26]["wiring"]["power_wire"]))
		self.assertEqual(("Batmobile flasher", "flasher", "ORG"), (home[26]["label"], home[26]["kind"], home[26]["wiring"]["power_wire"]))
		self.assertEqual(("VIO-WHT", "J7-P6"), (pro[20]["wiring"]["control_wire"], pro[20]["wiring"]["control_connection"]))
		self.assertEqual("used", pro[33]["availability"])
		self.assertEqual("unused", home[33]["availability"])
		for address in range(51, 67):
			self.assertEqual(("virtual", "unused"), (pro[address]["kind"], pro[address]["availability"]))
			self.assertEqual(("virtual", "unused"), (home[address]["kind"], home[address]["availability"]))

	def test_lamp_spaces_and_home_transport_correction_are_explicit(self) -> None:
		pro = bindings(self.pro, "outputs", "pinmame.output.lamp")
		home = bindings(self.home, "outputs", "pinmame.output.lamp")
		self.assertEqual(set(range(1, 89)), set(pro))
		self.assertEqual(set(range(1, 89)), set(home))
		self.assertEqual({30, 46, 81, 82, 83, 84, 85}, {address for address, item in pro.items() if item["availability"] == "unused"})
		self.assertEqual({47, 68, 73, 74, 75, 81, 82, 83, 84, 85}, {address for address, item in home.items() if item["availability"] == "unused"})
		self.assertEqual(("Harvey Dent", "used"), (home[30]["label"], home[30]["availability"]))
		self.assertEqual(("Crane Position 3", "used"), (home[46]["label"], home[46]["availability"]))
		for address in (30, 46):
			self.assertIn("restore a non-NONE lamp output type", home[address]["physical"]["notes"])
		self.assertIn("ignore any callback", home[47]["physical"]["notes"])
		self.assertEqual("165-5000-44-HF", pro[76]["physical"]["part_number"])
		self.assertEqual("112-5024-08", pro[70]["physical"]["part_number"])
		self.assertEqual("The Scarecrow (Lamp 44)", home[44]["label"])
		self.assertIn("same The Scarecrow text as lamp 28", home[44]["physical"]["notes"])
		self.assertIn("manual.stern-batman-the-dark-knight.2008", home[86]["provenance"]["source_refs"])

	def test_pro_custom_mechanisms_capture_working_script_causality(self) -> None:
		mechanisms = {item["id"]: item for item in self.pro["mechanisms"]}
		joker = mechanisms["mechanism.joker-reveal"]
		self.assertEqual(["device.26-joker-motor", "device.30-joker-motor-relay"], joker["actuators"])
		self.assertIn("1500 ms, 360-step", joker["behavior"])
		self.assertIn("178-182", joker["behavior"])
		crane = mechanisms["mechanism.scarecrow-crane"]
		self.assertEqual(["device.31-scarecrow-motor", "device.28-scarecrow-motor-relay"], crane["actuators"])
		self.assertIn("56=0-1", crane["behavior"])
		self.assertIn("two factory crane/motor assembly variants", crane["behavior"])
		self.assertEqual(["Crane position 6 away", "Crane position 5", "Crane position 4", "Crane position 3", "Crane position 2", "Crane position 1 home"], [position["label"] for position in crane["positions"]])
		batmobile = mechanisms["mechanism.batmobile-ramp"]
		self.assertIn("moving its collision geometry and any captured ball", batmobile["behavior"])
		self.assertIn("invisible helper ball is implementation scaffolding", batmobile["behavior"])
		self.assertIn("mechanism.upper-mini-playfield", mechanisms)
		self.assertNotIn("switch.15-tournament-start", mechanisms["mechanism.routes-and-targets"]["sensors"])
		self.assertNotIn("switch.16-start-button", mechanisms["mechanism.routes-and-targets"]["sensors"])

	def test_home_mechanisms_capture_omissions_and_readdressed_crane(self) -> None:
		mechanisms = {item["id"]: item for item in self.home["mechanisms"]}
		crane = mechanisms["mechanism.scarecrow-crane"]
		self.assertEqual(["device.31-scarecrow-motor", "device.28-scarecrow-motor-relay"], crane["actuators"])
		self.assertEqual([f"switch.{number}-{['crane-position-6-away', 'crane-position-5', 'crane-position-4', 'crane-position-3', 'crane-position-2', 'crane-position-1-home'][number - 10]}" for number in range(10, 16)], crane["sensors"][:6])
		self.assertEqual(["Crane position 6 away", "Crane position 5", "Crane position 4", "Crane position 3", "Crane position 2", "Crane position 1 home"], [position["label"] for position in crane["positions"]])
		self.assertIn("do not copy Pro switch numbers", crane["behavior"])
		fixed = mechanisms["mechanism.fixed-batmobile-ramp"]
		self.assertEqual([], fixed["actuators"])
		self.assertIn("no Q13 pivoting bridge", fixed["behavior"])
		self.assertNotIn("mechanism.joker-reveal", mechanisms)
		self.assertNotIn("mechanism.joker-drop", mechanisms)
		self.assertNotIn("mechanism.upper-mini-playfield", mechanisms)
		self.assertNotIn("switch.34-tournament-start", mechanisms["mechanism.routes-and-targets"]["sensors"])
		self.assertNotIn("switch.35-start-button", mechanisms["mechanism.routes-and-targets"]["sensors"])

	def test_runtime_evidence_locks_correct_initial_state_and_metadata_defect(self) -> None:
		self.assertEqual(["stern.batman-the-dark-knight-pro.2008"], self.pro_evidence["machine_ids"])
		self.assertEqual(["stern.batman-the-dark-knight-standard-home-edition.2010"], self.home_evidence["machine_ids"])
		self.assertEqual("e54ff7c90c52a3305e10961f5e5833a20506e04f373b58d955f47a40b8780bb4", self.pro_evidence["runtime"]["raw_runs"][0]["sha256"])
		self.assertEqual([33], self.pro_evidence["runtime"]["observations"]["solenoid_addresses_seen"])
		self.assertIn("--initial-switch 18", self.pro_evidence["runtime"]["command_template"])
		self.assertIn("--initial-switch 53", self.home_evidence["runtime"]["command_template"])
		self.assertEqual([30, 46], self.home_evidence["runtime"]["observations"]["lamp_decoder_holes_not_seen"])
		self.assertIn(47, self.home_evidence["runtime"]["observations"]["lamp_addresses_seen"])
		self.assertNotIn(30, self.home_evidence["runtime"]["observations"]["lamp_addresses_seen"])
		self.assertEqual([], self.home_evidence["runtime"]["observations"]["solenoid_addresses_seen"])

	def test_home_knowledge_repeats_contact_duration_and_d16_evidence_limits(self) -> None:
		self.assertIn("not contact duration; pulse/sustained behavior is a functional inference", self.home_knowledge)
		self.assertIn("D16 lies outside the 1-64 matrix sweep", self.home_knowledge)
		self.assertIn("shared `SAM_GAME_3LEDS_BSTB` configuration", self.home_knowledge)

	def test_sources_pin_manual_script_rom_and_diagnostic_hashes(self) -> None:
		pro = {source["id"]: source for source in self.pro["sources"]}
		home = {source["id"]: source for source in self.home["sources"]}
		self.assertEqual("c09621893c439a966d2c48436b482fdf6326bc99ed5acd45a5634d5ae39c3219", pro["manual.stern-batman-the-dark-knight.2008"]["sha256"])
		self.assertIn("PDF pages 6, 8, and 10", pro["manual.stern-batman-the-dark-knight.2008"]["locator"])
		self.assertEqual("1c6bc48c74e7bb8e48293152ee226318a9a8dce230bd6b63554f9c92075dbff0", pro["vpx.batman-the-dark-knight-pro-1.16"]["sha256"])
		self.assertIn("semantic ground truth for Pro", pro["vpx.batman-the-dark-knight-pro-1.16"]["locator"])
		self.assertEqual("b82a4b996c6561b273a7eda6bcf2a540cb67b3b8947bf439b8e9a8928ace3f49", pro["rom.stern-batman-the-dark-knight.bdk-294"]["sha256"])
		self.assertEqual("4d34254e60422503a203206e2a50970a2becdb20941f008da159927ed8292612", home["rom.stern-batman-the-dark-knight-home.bdk-300"]["sha256"])
		self.assertEqual("028db927129a01aeb2226081b21c63203b0f6fc547187e7b487113538f16a7d1", home["runtime.batman-the-dark-knight-home.switch-diagnostic"]["sha256"])
		self.assertEqual("cb5eedfa59f79658cd91f68104c8062dd329cbe9cc582d504b822c16584f50f6", home["runtime.batman-the-dark-knight-home.lamp-diagnostic"]["sha256"])
		self.assertEqual("fb2850475661a0e3470e7dbeb2d5d1ff852db86e421a625204fa1b0640a4c52e", home["runtime.batman-the-dark-knight-home.coil-diagnostic"]["sha256"])
		self.assertIn("incorrectly applies Pro unused lamps 30/46", home["pinmame.core.4ec52ff0ac13"]["locator"])

	def test_ids_bindings_and_actuator_ownership_are_unique(self) -> None:
		for definition in (self.pro, self.home):
			for collection in (definition["inputs"], definition["outputs"]):
				ids = [item["id"] for item in collection]
				self.assertEqual(len(ids), len(set(ids)))
				controller_bindings = [(item["binding"]["group"], item["binding"]["device"]) for item in collection]
				self.assertEqual(len(controller_bindings), len(set(controller_bindings)))
			actuators = [actuator for mechanism in definition["mechanisms"] for actuator in mechanism["actuators"]]
			self.assertEqual(len(actuators), len(set(actuators)))


class BatmanDarkKnightProSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.places = {
			placement["id"]: placement
			for collection in ("inputs", "outputs", "displays") for device in cls.pro[collection] for placement in device["spatial"].get("placements", [])
		}

	def seed(self, name: str) -> dict[str, object]:
		return load_json(ROOT / f"tools/seeds/stern/batman-the-dark-knight-pro-2008-{name}.json")

	def at(self, identifier: str) -> tuple[float, float]:
		return self.places[identifier]["x"], self.places[identifier]["y"]

	def refuse(self, path: Path, seed: dict, message: str, reviewed: bool = True) -> None:
		load = pro_spatial._load
		with mock.patch.object(pro_spatial, "_load", side_effect=lambda wanted: seed if wanted == path else load(wanted)):
			with mock.patch.object(pro_spatial, "check_seeds") if reviewed else contextlib.nullcontext():
				with self.assertRaisesRegex((ValueError, RuntimeError), message):
					pro_spatial.build_definition()

	def test_pro_is_partial_and_reproduces(self) -> None:
		self.assertEqual([], validate_machine(self.pro, ROOT))
		self.assertEqual(("partial", ["spatial_placement"]), (self.pro["coverage"]["status"], self.pro["coverage"]["missing"]))
		self.assertNotIn(pro_spatial.MACHINE_ID, SPATIAL_RETROFIT_PENDING_MACHINE_IDS)
		self.assertFalse(pro_spatial.STALE_AUTHOR_READY_PATH.exists())
		note = (ROOT / self.pro["knowledge"]["path"]).read_text(encoding="utf-8")
		self.assertIn("Coverage: **partial", note)
		pro_spatial.check()

	def test_every_position_is_validated_or_named_as_open(self) -> None:
		observed = {name for name, placement in self.places.items() if placement["provenance"]["status"] == "observed"}
		self.assertEqual(set(pro_spatial.UNRESOLVED), observed)
		self.assertEqual(29, len(observed))
		self.assertEqual(observed, {entry["placement"] for entry in load_json(pro_spatial.REPORT_PATH)["unresolved_geometry"]})
		for device in self.pro["inputs"] + self.pro["outputs"] + self.pro["displays"]:
			spatial = device["spatial"]
			with self.subTest(device=device["id"]):
				if spatial["status"] == "not_applicable":
					if device.get("availability") == "used":
						self.assertIn(spatial["reason"], {"cabinet_or_service", "dip_switch", "virtual"})
				else:
					loose = any(placement["id"] in observed for placement in spatial["placements"])
					self.assertEqual("observed" if loose else "validated", spatial["status"])
					self.assertIn(device["availability"], {"used", "optional"})
					self.assertLessEqual({placement["provenance"]["status"] for placement in spatial["placements"]}, {"validated", "observed"})

	def test_positions(self) -> None:
		self.assertEqual((0.841, 0.538), self.at("switch.d16-scarecrow-crane-hit.sensor"))
		self.assertEqual((0.909, 0.349), self.at("lamp.80-scarecrow-illumination.emitter"))
		self.assertEqual((0.165, 0.59), self.at("switch.1-batman-b-target.sensor"))
		self.assertEqual([(0.184, 0.713), (0.226, 0.755)], [self.at(f"switch.26-left-slingshot.sensor.{end}") for end in ("upper", "lower")])
		self.assertEqual([(0.701, 0.712), (0.685, 0.755)], [self.at(f"switch.27-right-slingshot.sensor.{end}") for end in ("upper", "lower")])
		self.assertEqual([(0.3, 0.711), (0.605, 0.716)], [self.at(f"device.{name}-slingshot.effect") for name in ("17-left", "18-right")])
		trough = [self.at(f"switch.{name}.sensor") for name in ("18-trough-4-left", "19-trough-3", "20-trough-2", "21-trough-1-right", "22-trough-jam")]
		self.assertEqual(sorted(trough), trough)
		targets = [self.at(f"switch.{address}-batman-{letter}-target.sensor")[1] for address, letter in ((1, "b"), (2, "a"), (3, "t"), (4, "m"), (5, "a2"), (6, "n"))]
		self.assertEqual(sorted(targets, reverse=True), targets)
		self.assertEqual({0.0}, {self.at(f"lamp.{name}.emitter")[1] for name in ("59-mini-playfield-bottom-left", "62-mini-playfield-top-left", "68-mini-playfield-bottom-right", "75-mini-playfield-top-right")})

	def test_the_crane_optos_follow_its_board_from_away_to_home(self) -> None:
		names = ("56-crane-position-6-away", "57-crane-position-5", "58-crane-position-4", "59-crane-position-3", "60-crane-position-2", "61-crane-position-1-home")
		places = [self.at(f"switch.{name}.sensor") for name in names]
		self.assertEqual(sorted(places), places)
		seed = self.seed("callouts")
		leds = seed["crane_board"]["leds"]
		leds["L86"], leds["L87"] = leds["L87"], leds["L86"]
		self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "crane's board")

	def test_general_illumination_inventory(self) -> None:
		gi = next(device for device in self.pro["outputs"] if device["id"] == "gi.master")
		names = [placement["id"].rsplit(".", 1)[1] for placement in gi["spatial"]["placements"]]
		self.assertEqual({"b": 15, "y": 10, "v": 12, "g": 14}, {letter: sum(name.startswith(letter) for name in names) for letter in "byvg"})
		self.assertEqual(len(names) + 2, gi["physical"]["quantity"])
		self.assertEqual({0.0}, {placement["y"] for placement in gi["spatial"]["placements"] if ".g" in placement["id"].removeprefix("gi.")})

	def test_every_placement_is_checked_or_explained(self) -> None:
		seed = self.seed("callouts")
		self.assertEqual(set(seed["excluded_checks"]), set(pro_spatial.OTHER_CHECKS))
		self.assertFalse(set(seed["checks"]) & set(seed["excluded_checks"]))
		unlisted = set(self.places) - set(seed["checks"]) - set(seed["excluded_checks"])
		self.assertTrue(all(identifier.startswith("gi.master.") for identifier in unlisted), unlisted)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.pro), seed["limit"])
		self.assertTrue(all(decision["agrees"] for decision in decisions["placements"].values()))
		self.assertEqual([], [identifier for identifier, decision in decisions["placements"].items() if decision["point"] == "label_beside"])

	def test_a_projection_without_a_note_is_refused(self) -> None:
		with mock.patch.dict(pro_spatial.SWITCH_NOTES, {52: "Beside the Joker."}):
			with self.assertRaisesRegex(ValueError, "joker-position-3-away.*projection"):
				pro_spatial.build_definition()

	def test_a_part_of_one_drawing_must_say_so(self) -> None:
		self.assertEqual(["device.2-auto-launch.effect"], [name for name, (kind, _) in pro_spatial.OTHER_CHECKS.items() if kind == "drawing"])
		with mock.patch.dict(pro_spatial.OUTPUT_NOTES, {2: "The housing of the launcher."}):
			with self.assertRaisesRegex(ValueError, "auto-launch.*drawing"):
				pro_spatial.build_definition()

	def test_a_part_that_other_reads_move_too_far_is_not_validated(self) -> None:
		identifier = "lamp.78-batmobile-illumination.emitter"
		with mock.patch.dict(pro_spatial.OTHER_CHECKS, {identifier: ("photographs", None)}):
			with self.assertRaisesRegex(ValueError, "batmobile-illumination.*other lenses"):
				pro_spatial.build_definition()
		unresolved = {name: entry for name, entry in pro_spatial.UNRESOLVED.items() if name != "gi.master.emitter.v12"}
		with mock.patch.object(pro_spatial, "UNRESOLVED", unresolved):
			with self.assertRaisesRegex(ValueError, "other parts open.*right-slingshot-reflector"):
				pro_spatial.build_definition()

	def test_a_second_read_elsewhere_opens_a_part(self) -> None:
		seed = self.seed("cameras")
		seed["photos"]["P2"]["second_reads"]["left-loop-spinner"][0] += 60
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "left-loop-spinner.*other lenses")
		seed = self.seed("cameras")
		del seed["photos"]["P2"]["second_reads"]["left-loop-spinner"]
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "left-loop-spinner.*other lenses")

	def test_a_changed_seed_is_refused(self) -> None:
		for name, path in (("spatial", pro_spatial.SPATIAL_SEED_PATH), ("callouts", pro_spatial.CALLOUT_SEED_PATH), ("cameras", pro_spatial.CAMERA_SEED_PATH), ("sockets", pro_spatial.SOCKET_SEED_PATH)):
			seed = self.seed(name)
			seed["note"] = "changed"
			with self.subTest(name):
				self.refuse(path, seed, "reviewed", reviewed=False)

	def test_an_object_of_another_address_is_refused(self) -> None:
		for objects, first, second in (("SWITCH_OBJECTS", 36, 37), ("INSERT_OBJECTS", 20, 21)):
			table = getattr(pro_spatial, objects)
			with self.subTest(objects), mock.patch.dict(table, {first: table[second], second: table[first]}):
				with self.assertRaisesRegex(ValueError, "the table ties it to"):
					pro_spatial.build_definition()

	def test_swapped_devices_are_refused(self) -> None:
		cases = (
			(("switch", 1), ("switch", 2)),
			(("switch", 7), ("switch", 8)),
			(("switch", 50), ("switch", 51)),
			(("switch", 53), ("switch", 55)),
			(("lamp", 12), ("lamp", 16)),
			(("lamp", 62), ("lamp", 59)),
			(("lamp", 72), ("lamp", 73)),
			(("solenoid", 12), ("solenoid", 14)),
			(("solenoid", 27), ("solenoid", 29)),
		)
		for first, second in cases:
			places = {**pro_spatial.PLACES, first: pro_spatial.PLACES[second], second: pro_spatial.PLACES[first]}
			with self.subTest(first=first, second=second), mock.patch.object(pro_spatial, "PLACES", places):
				with self.assertRaises((ValueError, RuntimeError)):
					pro_spatial.build_definition()

	def test_a_moved_insert_is_refused(self) -> None:
		seed = self.seed("sockets")
		seed["pages"]["board"]["reads"]["insert-52"][0] += 60
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "insert of the scan")

	def test_another_row_on_the_back_panel_is_refused(self) -> None:
		seed = self.seed("callouts")
		seed["back_panel"]["lower"].pop()
		self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "eight and six bulbs")
		seed = self.seed("callouts")
		seed["back_panel"]["upper"][3][0] += 12
		self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "rows of the back panel")

	def test_a_reflector_seen_elsewhere_is_refused(self) -> None:
		seed = self.seed("cameras")
		read = seed["parts"]["right-drum-reflector"]["reads"]["P2"]
		seed["photos"]["P2"]["reads"][read][0] += 80
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "right-drum-reflector")

	def test_retained_evidence(self) -> None:
		roots = [os.environ.get(name) for name in ("PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")]
		if not all(roots):
			raise unittest.SkipTest("external evidence roots are not configured")
		self.assertGreater(pro_spatial.verify_retained(*map(Path, roots)), 100)


class BatmanDarkKnightHomeSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.home = load_json(HOME_PATH)
		cls.devices = {device["id"]: device for collection in ("inputs", "outputs", "displays") for device in cls.home[collection]}

	def evidence(self, change=lambda seed: None) -> home_spatial.Evidence:
		seed = load_json(home_spatial.SEED_PATH)
		change(seed)
		load = home_spatial._load
		with mock.patch.object(home_spatial, "_load", side_effect=lambda path: seed if path == home_spatial.SEED_PATH else load(path)):
			return home_spatial.Evidence()

	def test_home_is_an_improved_partial_and_reproduces(self) -> None:
		self.assertEqual([], validate_machine(self.home, ROOT))
		self.assertNotIn(home_spatial.MACHINE_ID, SPATIAL_RETROFIT_PENDING_MACHINE_IDS)
		self.assertEqual("observed", self.home["coverage"]["dimensions"]["spatial_placement"])
		home_spatial.check()

	def test_only_two_production_photographs_validate(self) -> None:
		statuses: dict[str, int] = {}
		for device in self.devices.values():
			status = device.get("spatial", {}).get("status", "unplaced")
			statuses[status] = statuses.get(status, 0) + 1
			for placement in device.get("spatial", {}).get("placements", []):
				self.assertEqual(status, placement["provenance"]["status"])
				if status == "validated":
					self.assertNotIn(home_spatial.PROTOTYPE_SOURCE, placement["provenance"]["source_refs"])
		self.assertEqual({"validated": 51, "observed": 45, "unplaced": 54, "not_applicable": 85}, statuses)
		for entry in home_spatial.Evidence().inserts:
			self.assertEqual(entry["result"] == "validated", len(entry["production"]) > 1)

	def test_devices_without_evidence_have_no_position(self) -> None:
		for identifier in ("lamp.8-pop-bumpers", "device.31-scarecrow-motor", "switch.53-trough-3-left", "switch.15-crane-position-1-home"):
			self.assertNotIn("spatial", self.devices[identifier])
		report = load_json(home_spatial.REPORT_PATH)
		self.assertEqual({identifier for identifier, device in self.devices.items() if "spatial" not in device}, set(report["unresolved_geometry"]))
		self.assertIn("Not a complete list", self.devices["gi.master"]["physical"]["notes"])

	def test_one_photograph_does_not_validate_an_insert(self) -> None:
		def change(seed: dict) -> None:
			entry = next(entry for entry in seed["inserts"] if entry["lamp"] == 1)
			for photo in [photo for photo in entry["matches"] if seed["photos"][photo]["machine"] == "production"][1:]:
				entry["matches"][photo][0] = 0.1
		entry = next(entry for entry in self.evidence(change).inserts if entry["lamp"] == 1)
		self.assertNotEqual("validated", entry["result"])

	def test_a_shifted_insert_is_refused(self) -> None:
		def change(seed: dict) -> None:
			next(match for entry in seed["inserts"] for match in entry["matches"].values() if home_spatial.insert_found(match))[2] = 0.02
		with self.assertRaisesRegex(ValueError, "finds the insert"):
			self.evidence(change)

	def test_swapped_underside_parts_are_refused(self) -> None:
		def swap(first: str, second: str):
			def change(seed: dict) -> None:
				reads = {read["pro"]: read for read in seed["underside"]["reads"]}
				reads[first]["pixel"], reads[second]["pixel"] = reads[second]["pixel"], reads[first]["pixel"]
			return change
		for first, second in (("switch.1-batman-b-target.sensor", "switch.2-batman-a-target.sensor"), ("gi.master.emitter.b3", "gi.master.emitter.b4")):
			with self.subTest(first), self.assertRaisesRegex(ValueError, "away|lies nearer"):
				self.evidence(swap(first, second))

	def test_a_misread_raised_part_is_refused(self) -> None:
		def change(seed: dict) -> None:
			next(iter(seed["raised"]["left-standup-target"]["reads"].values()))[0] += 30
		with self.assertRaisesRegex(ValueError, "misses its reads"):
			self.evidence(change)

	def test_a_dome_that_moves_with_the_lenses_stays_observed(self) -> None:
		evidence = home_spatial.Evidence()
		dome, target = evidence.raised["left-slingshot-dome"], evidence.raised["left-standup-target"]
		self.assertEqual("raised-lenses", dome["result"])
		self.assertGreater(min(dome["worst"], dome["mixed"]), home_spatial.RAISED_LIMIT)
		self.assertEqual("validated", target["result"])
		self.assertLessEqual(max(target["worst"], target["mixed"]), home_spatial.RAISED_LIMIT)
		self.assertEqual("observed", self.devices["device.27-left-slingshot-flasher"]["spatial"]["status"])
		self.assertEqual("validated", self.devices["switch.45-left-standup-target"]["spatial"]["status"])

	def test_a_raised_part_needs_a_second_reader(self) -> None:
		cameras = load_json(home_spatial.CAMERA_SEED_PATH)
		del cameras["photos"]["H5"]["second_reads"]["left-standup-target"]
		load = home_spatial._load
		with mock.patch.object(home_spatial, "_load", side_effect=lambda path: cameras if path == home_spatial.CAMERA_SEED_PATH else load(path)):
			with self.assertRaisesRegex(ValueError, "read only once"):
				home_spatial.Evidence()

	def test_a_changed_seed_is_refused(self) -> None:
		evidence = home_spatial.Evidence()
		evidence.seed["note"] = "changed"
		with self.assertRaisesRegex(ValueError, "reviewed"):
			home_spatial.build_definition(evidence)

	def test_retained_evidence(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
		self.assertGreater(home_spatial.verify_retained(Path(root)), 25)


if __name__ == "__main__":
	unittest.main()

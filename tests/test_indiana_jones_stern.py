"""Fail-closed tests for the Stern Indiana Jones (2008) definition.

The load-bearing assertions are the ones that survive every schema check but would not survive a
wrong derivation: the public-address contract the ROM's own service tests prove, the auxiliary LED
flash rows at public 54-56, the synthetic game-on solenoid that no retained run observes, the motor
tests' limit switches, and the spatial gate that keeps the record partial.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import sys
import unittest
from unittest import mock
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "stern" / "indiana-jones-2008.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "indiana-jones-2008.md"
RUNTIME_ROOT = ROOT / "evidence" / "runtime" / "sam"
EXCERPT_ROOT = ROOT / "evidence" / "excerpts" / "stern.indiana-jones.2008"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "stern" / "indiana-jones-2008-spatial.json"
AUDIT = ROOT / "reports" / "spatial" / "stern" / "indiana-jones-2008.json"
MACHINE_ID = "stern.indiana-jones.2008"
MANUAL_SHA256 = "47608a85e89140fd19fe183dab16d13591e879379296265840f8e1a0f926051e"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"

OPTO_SWITCHES = {21, 22, 39, 40, 64}
UNUSED_LAMPS = {3, 4, 5, 6, 17, 18, 40, 44, 57, 58, 59, 74, 75, 76, 78}
FLASHERS = {19, 20, 21, 22, 23, 25, 28, 29, 31, 32}
AUX_LEDS = {54: "#36", 55: "#37", 56: "#38"}


def load_json(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def by_binding(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class IndianaJonesSternDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.knowledge = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		cls.catalog = load_json(ROOT / "catalog" / "pinmame.json")
		cls.inputs = by_binding(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = by_binding(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_binding(cls.definition, "outputs", "pinmame.output.lamp")

	def summary(self, name: str) -> dict:
		return load_json(RUNTIME_ROOT / f"indiana-jones-stern-ij4_210-{name}.json")

	def test_identity_coverage_and_regeneration(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, 5306, 2008, "G4e1d-MJ5Bj"), (machine["id"], machine["ipdb_id"], machine["year"], machine["opdb_id"]))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual("observed", self.definition["coverage"]["dimensions"]["spatial_placement"])
		self.assertEqual({"platform": "pinmame.sam", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / "machines" / "stubs" / "stern" / "indiana-jones-2008.json").exists())
		self.assertFalse((ROOT / "machines" / "author-ready" / "stern" / "indiana-jones-2008.json").exists())
		import curate_indiana_jones_stern as curator

		self.assertEqual(self.definition, json.loads(json.dumps(curator.build())))
		self.assertEqual(self.knowledge, curator.knowledge_text(self.definition))
		self.assertEqual(load_json(AUDIT), json.loads(json.dumps(curator.audit(self.definition))))

	def test_driver_family_is_exhaustive_and_firmware_only(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		catalog_drivers = {driver["id"] for driver in self.catalog["drivers"] if driver["id"].startswith("ij4_")}
		self.assertEqual(catalog_drivers, set(drivers))
		self.assertEqual(17, len(drivers))
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in self.catalog["drivers"] if driver["id"] in drivers})
		for driver in drivers.values():
			self.assertEqual("identical", driver["physical_compatibility"])
		self.assertIn("ij4_210", drivers)
		self.assertIn("ij4_210f", drivers)

	def test_input_spaces_and_polarity(self) -> None:
		self.assertEqual(set(range(1, 65)) | set(range(65, 73)) | set(range(81, 89)) | set(range(-7, 1)), set(self.inputs))
		self.assertEqual(set(range(1, 9)), set(by_binding(self.definition, "inputs", "pinmame.input.dip")))
		self.assertEqual({34}, {number for number in range(1, 65) if self.inputs[number]["availability"] != "used"})
		self.assertEqual(OPTO_SWITCHES, {number for number in range(1, 65) if self.inputs[number]["physical"].get("switch_type") == "opto"})
		for number in range(1, 65):
			self.assertFalse(self.inputs[number]["normally_closed"], number)
		self.assertEqual({81, 83}, {number for number, device in self.inputs.items() if device.get("normally_closed")})
		self.assertIn("Ark Auto Load", self.inputs[17]["label"].title())
		for number in (85, 86, 87, 88):
			self.assertEqual("unused", self.inputs[number]["availability"], number)

	def test_solenoid_space_matches_the_coil_test(self) -> None:
		self.assertEqual(set(range(1, 34)) | set(range(51, 67)), set(self.solenoids))
		self.assertEqual(FLASHERS, {number for number in range(1, 33) if self.solenoids[number]["kind"] == "flasher"})
		self.assertEqual({6: "relay", 30: "relay", 27: "motor", 8: "motor", 3: "magnet"}, {number: self.solenoids[number]["kind"] for number in (6, 30, 27, 8, 3)})
		self.assertEqual({8, 24}, {number for number in range(1, 33) if self.solenoids[number]["availability"] == "optional"})
		for number, row in AUX_LEDS.items():
			device = self.solenoids[number]
			self.assertEqual(("flasher", "used"), (device["kind"], device["availability"]), number)
			self.assertIn(row, device["physical"]["notes"], number)
		self.assertEqual(set(range(51, 67)) - set(AUX_LEDS), {number for number in range(51, 67) if self.solenoids[number]["availability"] == "unused"})
		for number in set(range(51, 67)) - set(AUX_LEDS):
			self.assertEqual("virtual", self.solenoids[number]["kind"], number)

	def test_auxiliary_board_outputs_stay_apart_from_public_solenoids(self) -> None:
		tickets = by_binding(self.definition, "outputs", "physical.output.ticket")
		self.assertEqual({33: ("WHT", "J2-P3"), 34: ("BRN", "J2-P4"), 35: ("BLK-WHT", "J2-P7")}, {number: (device["wiring"]["control_wire"], device["wiring"]["control_connection"]) for number, device in tickets.items()})
		optional = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.optional-devices")
		for device in tickets.values():
			self.assertEqual("optional", device["availability"])
			self.assertEqual("not_applicable", device["spatial"]["status"])
			self.assertIn(device["id"], optional["actuators"])
		for number, pin in ((54, "J2-P5"), (55, "J2-P6"), (56, "J2-P7")):
			self.assertEqual(("I/O Power Driver board", pin), (self.solenoids[number]["wiring"]["board"], self.solenoids[number]["wiring"]["control_connection"]))

	def test_parts_pages_settle_the_trough_the_grail_bulbs_and_the_flash_lamp_total(self) -> None:
		trough = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.trough")
		self.assertEqual("500-6318-25-ND", trough["assembly_part_number"])
		self.assertEqual(("165-5053-03-HF", "165-5054-03"), (self.lamps[73]["physical"]["part_number"], self.lamps[80]["physical"]["part_number"]))
		for number in (73, 80):
			self.assertIn("Holy Grail", self.lamps[number]["physical"]["location"])
		# PDF page 81 counts 15 #89 bulbs and 15 sockets for them in the whole game.
		self.assertEqual(15, sum(self.solenoids[number]["physical"]["quantity"] for number in FLASHERS))
		self.assertEqual(("180-5179-00", "180-5178-00"), (self.inputs[61]["physical"]["part_number"], self.inputs[62]["physical"]["part_number"]))
		for number in (26, 27, 46, 47):
			self.assertIn("two blade switches", self.inputs[number]["physical"]["notes"])

	def test_only_the_game_on_state_owns_the_public_33_alias(self) -> None:
		owners = [item["id"] for item in self.definition["outputs"] for alias in item["aliases"] if (alias["namespace"], alias["value"]) == ("pinmame.solenoid", "33")]
		self.assertEqual(["virtual.game-on"], owners)
		for number, device in by_binding(self.definition, "outputs", "physical.output.ticket").items():
			self.assertIn({"namespace": "manual.service-output", "value": str(number)}, device["aliases"])

	def test_temple_and_upper_captive_balls_are_separate_assemblies(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual([self.inputs[number]["id"] for number in (52, 53, 59)], mechanisms["mechanism.temple"]["sensors"])
		upper = mechanisms["mechanism.upper-captive-balls"]
		self.assertEqual(([self.inputs[61]["id"], self.inputs[62]["id"]], []), (upper["sensors"], upper["actuators"]))

	def test_shaker_feed_is_the_ac_line_to_its_own_board(self) -> None:
		wiring = self.solenoids[8]["wiring"]
		self.assertEqual(("J17-P7", 16, "ac"), (wiring["power_connection"], wiring["nominal_voltage_v"], wiring["voltage_type"]))
		self.assertEqual({8}, {number for number in range(1, 33) if self.solenoids[number]["wiring"]["voltage_type"] == "ac"})

	def test_insert_board_sockets_follow_the_lamp_matrix_wiring(self) -> None:
		import indiana_jones_stern_devices as dev

		self.assertEqual([9, 10, 11, 14, 16, 35, 36, 37, 38, 39, 49, 50, 51, 52, 53, 66, 67, 68, 69, 72], sorted(dev.INSERT_SOCKETS, key=lambda lamp: dev.INSERT_SOCKETS[lamp][0]))
		self.assertEqual(list(range(1, 21)), sorted(socket for socket, *_ in dev.INSERT_SOCKETS.values()))
		excerpt = (EXCERPT_ROOT / "manual-assemblies-and-circuits.md").read_text(encoding="utf-8")
		for lamp, (socket, connector, column_pin, row_pin) in dev.INSERT_SOCKETS.items():
			wiring = self.lamps[lamp]["wiring"]
			self.assertIn(f"| {connector} | {column_pin} | LMP{socket:>2} = {lamp} | {wiring['drive_wire']} {wiring['drive_connection']} |", excerpt)
			self.assertRegex(excerpt, rf"\| {connector} \| {row_pin} \| LMP\d+ - LMP\d+ \(GND I/O\) \| {wiring['return_wire']} {wiring['return_connection']} \|")

	def test_no_switch_claims_a_startup_state(self) -> None:
		self.assertEqual([], [item["id"] for item in self.definition["inputs"] if "initial_active" in item])

	def test_action_records_carry_the_solenoids_active_in_their_snapshots(self) -> None:
		def actions(name: str) -> list[dict]:
			return self.summary(name)["runtime"]["observations"]["named_action_observations"]

		held = {item["input_address"]: item["active_solenoid_addresses"] for item in actions("dedicated-switch-sweep") if item["active_solenoid_addresses"]}
		self.assertEqual({82: [16], 84: [15]}, held)
		fired = [item["active_solenoid_addresses"] for item in actions("coil-test-sweep") if item["label"].startswith("selector position")]
		self.assertEqual([[number] if number in {6, 8, 27, 30} else [] for number in range(1, 41)], fired)

	def test_held_flipper_buttons_leave_the_public_eos_switches_alone(self) -> None:
		for number in (81, 83):
			self.assertIn("only in the word the CPU reads", self.inputs[number]["physical"]["notes"])

	def test_curator_never_writes_a_partial_beside_an_author_ready_record(self) -> None:
		import curate_indiana_jones_stern as curator

		roots = {name: "" for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")}
		with contextlib.ExitStack() as stack:
			# Any existing file stands in for a promoted record; nothing may be written.
			stack.enter_context(mock.patch.object(curator, "AUTHOR_READY_PATH", DEFINITION_PATH))
			stack.enter_context(mock.patch.object(curator, "write_bytes", side_effect=AssertionError("an artifact was written")))
			stack.enter_context(mock.patch.object(sys, "argv", ["curate_indiana_jones_stern.py", "--write"]))
			stack.enter_context(mock.patch.dict(os.environ, roots))
			with self.assertRaisesRegex(SystemExit, "refusing to write a partial"):
				curator.main()

	def test_game_on_solenoid_is_cited_from_source_only(self) -> None:
		device = self.solenoids[33]
		self.assertEqual(("virtual", "used"), (device["kind"], device["availability"]))
		self.assertIn("0x01072dea", device["physical"]["notes"])
		cited = set(device["provenance"]["source_refs"])
		self.assertTrue(cited)
		self.assertFalse(any(source.startswith("runtime.") for source in cited), cited)
		boot = self.summary("boot-start")
		self.assertNotIn(33, boot["runtime"]["observations"]["solenoid_addresses_seen"])
		self.assertEqual([1, 2, 6, 7, 24, 27], boot["runtime"]["observations"]["solenoid_addresses_seen"])

	def test_lamp_space_and_typing_notes(self) -> None:
		self.assertEqual(set(range(1, 81)), set(self.lamps))
		self.assertEqual(UNUSED_LAMPS, {number for number in self.lamps if self.lamps[number]["availability"] == "unused"})
		self.assertIn("LED strobe", self.lamps[27]["physical"]["notes"])
		self.assertIn("#555", self.lamps[27]["physical"]["notes"])
		gi = by_binding(self.definition, "outputs", "pinmame.output.gi")
		self.assertEqual({0}, set(gi))

	def test_coil_sweep_pairs_each_position_with_its_public_solenoid(self) -> None:
		import indiana_jones_stern_runtime as runtime

		actions = [item for item in self.summary("coil-test-sweep")["runtime"]["observations"]["named_action_observations"] if item["label"].startswith("selector position")]
		self.assertEqual(len(runtime.COIL_SELECTOR), len(actions))
		for expected, item in zip(runtime.COIL_SELECTOR, actions, strict=True):
			self.assertEqual([] if expected is None else [expected], item["transitioned_solenoid_addresses"], item["label"])
		motors = [item for item in self.summary("coil-test-sweep")["runtime"]["observations"]["named_action_observations"] if item["label"].startswith("motor test")]
		self.assertEqual([6, 27, 30], [item["transitioned_solenoid_addresses"][0] for item in motors])

	def test_lamp_sweep_lights_lamp_n_at_position_n(self) -> None:
		actions = self.summary("lamp-test-sweep")["runtime"]["observations"]["named_action_observations"]
		positions = [item for item in actions if item["label"].startswith("selector position")]
		# Position 81 is the test wrapping back to lamp 1.
		self.assertEqual(81, len(positions))
		for number, item in enumerate(positions, start=1):
			self.assertIn(f"lamp {(number - 1) % 80 + 1} is the only lamp-matrix address", item["label"])
			self.assertEqual("observed", item["result"], item["label"])
			self.assertEqual("service_select" if number == 1 else "service_plus", item["input_name"], item["label"])
		self.assertEqual(list(range(1, 81)), self.summary("lamp-test-sweep")["runtime"]["observations"]["lamp_addresses_seen"])

	def test_switch_sweep_names_every_matrix_switch(self) -> None:
		actions = self.summary("switch-test-sweep")["runtime"]["observations"]["named_action_observations"]
		self.assertEqual(list(range(1, 65)), [item["input_address"] for item in actions])
		for item in actions:
			self.assertEqual([item["input_address"]], item["host_stimulus_switch_addresses"])

	def test_excerpt_digests_and_known_rows(self) -> None:
		manual = next(source for source in self.definition["sources"] if source["kind"] == "manual")
		self.assertEqual(MANUAL_SHA256, manual["sha256"])
		cited = [excerpt for source in self.definition["sources"] for excerpt in source.get("excerpts", [])]
		self.assertEqual({path.name for path in EXCERPT_ROOT.glob("*.md")}, {Path(excerpt["path"]).name for excerpt in cited})
		for excerpt in cited:
			self.assertEqual(excerpt["sha256"], hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest(), excerpt["id"])
		assemblies = next(excerpt for excerpt in cited if excerpt["path"].endswith("manual-assemblies-and-circuits.md"))
		self.assertFalse(assemblies["reviewed"])
		self.assertIn("| 17 | ARK AUTO LOAD | 180-5119-02 | below playfield |", (EXCERPT_ROOT / "manual-switch-matrix.md").read_text(encoding="utf-8"))
		self.assertIn("| #36 | FLASH: ARK LEDS (X2) | B3 |", (EXCERPT_ROOT / "manual-coil-chart.md").read_text(encoding="utf-8"))
		for path in EXCERPT_ROOT.glob("*.md"):
			self.assertNotIn(b"\r", path.read_bytes(), path.name)

	def test_every_runtime_source_cites_its_summary_and_raw_run(self) -> None:
		cited = {source["uri"] for source in self.definition["sources"] if source["kind"] == "runtime_scenario"}
		files = {"internal:evidence/runtime/sam/" + path.name for path in RUNTIME_ROOT.glob("indiana-jones-stern-*.json")}
		self.assertEqual(files, cited)
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		for source in self.definition["sources"]:
			if source["kind"] != "runtime_scenario":
				continue
			evidence = load_json(ROOT / source["uri"][len("internal:"):])
			(raw,) = evidence["runtime"]["raw_runs"]
			self.assertEqual(source["sha256"], raw["sha256"])
			self.assertEqual([MACHINE_ID], evidence["machine_ids"])
			self.assertEqual("ij4_210", evidence["runtime"]["game"])
			self.assertEqual(PINNED_LIBRARY_SHA256, evidence["runtime"]["emulator"]["sha256"])
			if not root:
				continue
			import build_external_evidence_manifest as manifest

			path = Path(root) / raw["retained_from"][len("external:pinmame-review-artifacts/"):]
			self.assertEqual(raw["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), source["id"])
			digest = manifest.check_manifest(path.parent, "ij4_210")
			self.assertIn(f"{path.parent.name}/manifest.json SHA-256 {digest}", evidence["source"]["attribution"], source["id"])
			run = json.loads(path.read_text(encoding="utf-8"))
			self.assertIsNone(run["failure"])
			self.assertEqual(PINNED_LIBRARY_SHA256, run["library_sha256"])

	def placements(self, device: dict) -> list[dict]:
		return (device.get("spatial") or {}).get("placements", [])

	def test_spatial_gate_keeps_the_record_partial(self) -> None:
		audit = load_json(AUDIT)
		self.assertEqual("partial", audit["promotion"])
		self.assertEqual([], audit["missing_spatial_ids"])
		self.assertEqual(hashlib.sha256(SPATIAL_SEED.read_bytes()).hexdigest(), audit["source_seed_sha256"])
		placements = [pl for group in ("inputs", "outputs") for item in self.definition[group] for pl in self.placements(item)]
		self.assertEqual((221, 58), (len(placements), audit["validated_placements"]))
		self.assertEqual(audit["located_observations"], len(placements))
		for pl in placements:
			for axis in ("x", "y"):
				self.assertGreaterEqual(pl[axis], 0)
				self.assertLessEqual(pl[axis], 1)
		self.assertEqual(len({pl["id"] for pl in placements}), len(placements))

	def test_drawing_check_decides_every_placement_status(self) -> None:
		import drawing_callouts
		import indiana_jones_stern_spatial as spatial

		seed = spatial.load_callouts()
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))["placements"]
		self.assertEqual(set(seed["checks"]), set(decisions))
		self.assertEqual({True}, {decision["agrees"] for decision in decisions.values()})
		self.assertEqual(29, sum(".switch-" in identifier for identifier in decisions))
		self.assertEqual(set(), set(seed["checks"]) & (set(seed["measurements"]) | set(seed["excluded_checks"])))
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for pl in self.placements(device):
				self.assertEqual("validated" if pl["id"] in decisions else "observed", pl["provenance"]["status"], pl["id"])
				measured = pl["id"] in seed["measurements"]
				self.assertEqual(measured or pl["id"] in decisions, spatial.CALLOUTS in pl["provenance"]["source_refs"], pl["id"])
				self.assertEqual(not measured, spatial.TABLE in pl["provenance"]["source_refs"], pl["id"])
				if measured:
					self.assertEqual(list(drawing_callouts.measured(seed, pl["id"])), [pl["x"], pl["y"]], pl["id"])
		# The gates lie outside the page's controls, and their notes say so.
		for number in (48, 49, 60):
			self.assertTrue(spatial.extrapolated(seed, f"placement.switch-{number}.sensor"))
			self.assertIn("extrapolated", self.inputs[number]["physical"]["notes"])
		self.assertFalse(spatial.extrapolated(seed, "placement.flasher-20.emitter"))

	def test_general_illumination_counts_match_the_wiring_page(self) -> None:
		gi = by_binding(self.definition, "outputs", "pinmame.output.gi")[0]
		self.assertEqual(60, gi["physical"]["quantity"])
		kinds: dict[str, int] = {}
		for pl in self.placements(gi):
			kinds[pl["id"].split(".")[-1].rsplit("-", 1)[0]] = kinds.get(pl["id"].split(".")[-1].rsplit("-", 1)[0], 0) + 1
		# 58 of the 60 printed bulbs; the other two light the coin door.
		self.assertEqual({"circuit-1": 14, "circuit-2": 14, "circuit-4": 16, "reflector": 4, "back-panel": 10}, kinds)

	def test_flash_lamp_quantities_match_their_placements(self) -> None:
		for number in sorted(FLASHERS | set(AUX_LEDS)):
			device = self.solenoids[number]
			self.assertEqual(device["physical"].get("quantity", 1), len(self.placements(device)), number)
		self.assertEqual((2, 3), (self.solenoids[29]["physical"]["quantity"], self.solenoids[31]["physical"]["quantity"]))

	def test_frame_readings_pin_every_cited_frame(self) -> None:
		import indiana_jones_stern_runtime as runtime

		runs = runtime.frame_readings()
		for kind, name in (("switch", "switch-test-sweep"), ("dedicated", "dedicated-switch-sweep"), ("coil", "coil-test-sweep"), ("lamp", "lamp-test-sweep")):
			records = self.summary(name)["runtime"]["observations"]["diagnostic_snapshots"]
			self.assertEqual(sorted((pin["pixel_sha256"], pin["reading"]) for pin in runs[f"{kind}-sweep-ij4_210"].values()),
			                 sorted((record["pixel_sha256"], record["interpreted_text"].removesuffix(" (selector wrapped)")) for record in records), kind)
		self.assertEqual("INDIANA JONES / U.S.A. V2.1 / ENGLISH", runs["switch-sweep-ij4_210"]["booted"]["reading"])
		self.assertEqual("COIL TEST / FLASH: SKULL LEDS / #38 / ORG / BLK / ORG-BLU", runs["coil-sweep-ij4_210"]["fire coil test 35"]["reading"])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_runtime_summaries_rebuild_and_refuse_changed_evidence(self) -> None:
		import indiana_jones_stern_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		for name, document in runtime.build_all(root).items():
			self.assertEqual((RUNTIME_ROOT / name).read_bytes(), runtime.document_bytes(document), name)
		original = runtime.load_run

		def swapped(*args):
			path, run = original(*args)
			snaps = runtime.snapshot_map(run)
			snaps["hold 33 (held)"]["displays"] = snaps["hold 35 (held)"]["displays"]
			return path, run

		with mock.patch.object(runtime, "load_run", swapped), self.assertRaisesRegex(RuntimeError, "does not carry the frame the curator read"):
			runtime.switch_summary(root)
		names = dict(runtime.dev.SWITCHES)
		names[33] = names[33][:7] + ("LEFT BUMPER",) + names[33][8:]
		with mock.patch.dict(runtime.dev.SWITCHES, names), self.assertRaisesRegex(RuntimeError, "differs from the device tables"):
			runtime.switch_summary(root)
		with mock.patch.dict(runtime.RUN_MANIFESTS, {"switch-sweep-ij4_210": "unpinned"}), self.assertRaisesRegex(RuntimeError, "is not the pinned"):
			runtime.switch_summary(root)

	def test_retained_inputs_match_their_pins(self) -> None:
		import curate_indiana_jones_stern as curator

		curator.verify_external()
		with mock.patch.dict(os.environ, {"PINMAME_MANUALS_ROOT": str(ROOT / "missing"), "PINMAME_REVIEW_ARTIFACTS_ROOT": "", "PINMAME_VPX_SOURCES_ROOT": ""}), self.assertRaises((SystemExit, OSError, ValueError)):
			curator.verify_external()


if __name__ == "__main__":
	unittest.main()

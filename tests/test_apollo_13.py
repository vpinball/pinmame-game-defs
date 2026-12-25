from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import apollo_13_register as register_tool  # noqa: E402
import apollo_13_runtime_evidence as evidence_tool  # noqa: E402
import apollo_13_spatial_seed as seed_tool  # noqa: E402
import curate_apollo_13 as curator  # noqa: E402

MACHINE_ID = "sega.apollo-13.1995"
DEFINITION_PATH = ROOT / "machines" / "partial" / "sega" / "apollo-13-1995.json"
STALE_AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "sega" / "apollo-13-1995.json"
SPOT_LAMPS = {f"gi.relay.emitter.{number}" for number in range(32, 36)}
KNOWLEDGE_PATH = ROOT / "knowledge" / "sega" / "apollo-13-1995.md"
SEED_PATH = ROOT / "tools" / "seeds" / "sega" / "apollo-13-1995-spatial.json"
EXCERPT_DIRECTORY = ROOT / "evidence" / "excerpts" / MACHINE_ID
RUNS = {game: (ROOT / path, f"{game}-gameplay") for game, path in curator.RUNTIME_PATHS.items()}

DRIVER_IDS = {"apollo13", "apollo14", "apollo2", "apollo1"}
# The Switch Matrix Grid's NOT USED cells and page 21's "The following switches are not used: 8, 39, 42".
NOT_USED_SWITCHES = {8, 39, 42}
# The lamp page's "The following Lamps are not used".
NOT_USED_LAMPS = {14, 58, 59, *range(73, 81)}
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def steps(path: Path, run: str) -> dict[int, dict]:
	result = {}
	for item in load(path)["runtime"]["observations"]["named_action_observations"]:
		match = re.match(rf"{re.escape(run)} step (\d+): ", item["label"])
		if match:
			result[int(match.group(1))] = item
	return result


def lamp_changes(item: dict) -> tuple[dict[int, list[int]], set[int]]:
	"""The lamps a step set or cleared (with their states) and the lamps it lists as blinking."""
	states: dict[int, list[int]] = {}
	match = re.search(r"; lamp states during the step: (.*?)(?:; lamps blinking|$)", item["label"])
	if match:
		for part in match.group(1).split("; "):
			number, values = part.split(" = ")
			states[int(number)] = [int(value) for value in values.split(", ")]
	match = re.search(r"; lamps blinking during the step: (.*)$", item["label"])
	blinking = {int(number) for number in match.group(1).split(", ")} if match else set()
	return states, blinking


def solenoid_states(item: dict) -> dict[int, list[int]]:
	"""The per-solenoid state sequences the extractor writes into a step's label, in recorded order."""
	match = re.search(r"; solenoid states during the step: (.*?)(?:; GI 0 states|; lamp states|; lamps blinking|$)", item["label"])
	if not match:
		return {}
	result = {}
	for part in match.group(1).split("; "):
		number, states = part.split(" = ")
		result[int(number)] = [int(state) for state in states.split(", ")]
	return result


class Apollo13Tests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.definition["inputs"] + cls.definition["outputs"]}

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def test_identity_drivers_and_the_gate(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, 3592, "G411e-MJrEL", 1995, "44"), (machine["id"], machine["ipdb_id"], machine["opdb_id"], machine["year"], machine["model_number"]))
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS, set(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		self.assertNotIn("clone_of", drivers["apollo13"])
		for clone in ("apollo14", "apollo2", "apollo1"):
			self.assertEqual("apollo13", drivers[clone]["clone_of"], clone)
		self.assertIn("alone publishes the fast-flip", drivers["apollo13"]["variant_notes"])
		self.assertIn("No harness run booted it", drivers["apollo14"]["variant_notes"])
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual({"spatial_placement"}, {name for name, status in coverage["dimensions"].items() if status != "validated"})
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(STALE_AUTHOR_READY_PATH.exists())
		for item in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"] + self.definition["mechanisms"]:
			self.assertEqual("validated", item["provenance"]["status"], item["id"])
		catalog = load(ROOT / "catalog/pinmame.json")
		claimed = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == MACHINE_ID}
		self.assertEqual(DRIVER_IDS, claimed)

	def test_every_public_address_is_declared_exactly_once(self) -> None:
		def addresses(group: str) -> set[int]:
			return {item["binding"]["device"] for item in self.definition["inputs"] + self.definition["outputs"] if item["binding"]["group"] == group}
		self.assertEqual(set(range(-3, 1)) | set(range(1, 65)) | set(range(81, 89)), addresses("pinmame.input.switch"))
		self.assertEqual(set(range(1, 9)), addresses("pinmame.input.dip"))
		self.assertEqual(set(range(1, 51)), addresses("pinmame.output.solenoid"))
		self.assertEqual(set(range(1, 81)), addresses("pinmame.output.lamp"))
		self.assertEqual({0}, addresses("pinmame.output.gi"))
		keys = [(item["binding"]["group"], item["binding"]["device"]) for item in self.definition["inputs"] + self.definition["outputs"]]
		self.assertEqual(len(keys), len(set(keys)))
		self.assertEqual([], [item["id"] for item in self.definition["inputs"] + self.definition["outputs"] if item["availability"] == "unknown"])

	def test_unused_and_optional_cells_follow_the_grids(self) -> None:
		def availability(group: str, addresses, value: str) -> set[int]:
			return {address for address in addresses if self.device(group, address)["availability"] == value}
		self.assertEqual(NOT_USED_SWITCHES, availability("input.switch", range(1, 65), "unused"))
		self.assertEqual({2}, availability("input.switch", range(1, 65), "optional"))
		self.assertEqual(NOT_USED_LAMPS, availability("output.lamp", range(1, 81), "unused"))
		self.assertEqual({24}, availability("output.solenoid", range(1, 51), "optional"))
		self.assertEqual({6, 16, *range(35, 45), 49, 50}, availability("output.solenoid", range(1, 51), "unused"))
		# DS-1, DS-3 and DS-5 are printed NOT USED; the flipper buttons are matrix 63 and 64 on this game.
		self.assertEqual({82, 84, 85, 86, 87, 88}, availability("input.switch", range(81, 89), "unused"))
		self.assertEqual({81, 83}, availability("input.switch", range(81, 89), "used"))
		self.assertEqual({1, 2, 3, 4, 5}, availability("input.dip", range(1, 9), "used"))
		self.assertEqual(["flipper.lower.left.button"], self.device("input.switch", 63)["roles"])
		self.assertEqual(["flipper.lower.right.button"], self.device("input.switch", 64)["roles"])

	def test_polarity_and_initial_state(self) -> None:
		unfitted = {8, 39, 42, 82, 84, 88, 85, 86, 87}
		for address in [*range(-3, 1), *range(1, 65)]:
			if address not in unfitted:
				self.assertFalse(self.device("input.switch", address)["normally_closed"], address)
		# An input with no contact fitted has no contact construction to record.
		for address in unfitted:
			self.assertNotIn("normally_closed", self.device("input.switch", address), address)
		for address in (81, 83):
			eos = self.device("input.switch", address)
			self.assertEqual(("virtual", ["internal.synthetic-flipper"]), (eos["kind"], eos["roles"]), address)
			self.assertNotIn("initial_active", eos, address)
			self.assertNotIn("normally_closed", eos, address)
			self.assertIn("FLIP_SOL includes FLIP_EOS", eos["physical"]["notes"], address)
			self.assertIn("must not drive it", eos["physical"]["notes"], address)
		initial = {address for address in range(1, 65) if self.device("input.switch", address).get("initial_active")}
		self.assertEqual({10, 11, 12, 13, 14, *range(17, 25), 36, 50}, initial)
		self.assertTrue(self.device("input.switch", -3)["initial_active"])
		self.assertEqual({15}, {address for address in range(1, 65) if self.device("input.switch", address)["physical"].get("switch_type") == "opto"})
		self.assertIn("SWITCH CLOSED", self.device("input.switch", 15)["physical"]["notes"])
		# The page-21 part and the motor assembly disagree on the moon switches: no part number is recorded.
		for address in (36, 37):
			physical = self.device("input.switch", address)["physical"]
			self.assertNotIn("part_number", physical, address)
			self.assertIn("180-5019-00", physical["notes"], address)
			self.assertIn("180-5119-00", physical["notes"], address)
		knowledge = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("Leave 81 and 83 alone", knowledge)
		self.assertEqual(KNOWLEDGE_PATH.read_bytes(), (ROOT / "tools/seeds/sega/apollo-13-1995.md").read_bytes())

	def test_flipper_enables_game_on_and_the_magnet(self) -> None:
		expected = {45: "device.q16-right-flipper-enable", 46: "device.q16-right-flipper-enable-hold-view", 47: "device.q15-left-flipper-enable", 48: "device.q15-left-flipper-enable-hold-view"}
		for address, identifier in expected.items():
			enable = self.device("output.solenoid", address)
			self.assertEqual((identifier, "control_signal", "used"), (enable["id"], enable["kind"], enable["availability"]), address)
			self.assertEqual("not_applicable", enable["spatial"]["status"], address)
		self.assertEqual(("Q15", "ORG-GRY", "J9-P8"), tuple(self.device("output.solenoid", 47)["wiring"][key] for key in ("driver_transistor", "control_wire", "control_connection")))
		self.assertEqual(("Q16", "ORG-VIO", "J9-P9"), tuple(self.device("output.solenoid", 45)["wiring"][key] for key in ("driver_transistor", "control_wire", "control_connection")))
		# Only the power-phase addresses carry the Q alias; 46 and 48 mirror 45 and 47.
		manual = {address: [alias["value"] for alias in self.device("output.solenoid", address)["aliases"] if alias["namespace"] == "manual.address"] for address in (45, 46, 47, 48)}
		self.assertEqual({45: ["Q16"], 46: [], 47: ["Q15"], 48: []}, manual)
		for address, mirrored in ((46, 45), (48, 47)):
			self.assertIn(f"It mirrors public {mirrored}", self.device("output.solenoid", address)["physical"]["notes"], address)
		game_on = self.device("output.solenoid", 15)
		self.assertEqual(("virtual", "used"), (game_on["kind"], game_on["availability"]))
		self.assertIn("apollo13", game_on["label"])
		grab = self.device("output.solenoid", 33)
		hold = self.device("output.solenoid", 34)
		self.assertEqual(("magnet", "magnet"), (grab["kind"], hold["kind"]))
		self.assertEqual(("D5", "D4"), (grab["aliases"][1]["value"], hold["aliases"][1]["value"]))
		# The wiring fields hold the interface board's own J2 pins; the I/O board pins are in the notes.
		self.assertEqual(("J2-5", "J2-6"), (grab["wiring"]["control_connection"], hold["wiring"]["control_connection"]))
		for device in (grab, hold):
			self.assertNotIn("power_connection", device["wiring"])
		self.assertIn("ORN/BLU from I/O board J2-7 to the interface board's J2-5", grab["physical"]["notes"])
		self.assertIn("ORN/GRN from I/O board J2-6 to the interface board's J2-6", hold["physical"]["notes"])
		self.assertIn("I/O J2-8 (ORN/VIO) and J2-9 (ORN/GRY) reach its J2-8 and J2-7, labelled D6 and D7", hold["physical"]["notes"])
		self.assertIn("by elimination", grab["physical"]["notes"])
		self.assertIn("one pulse of about 0.8 s in apollo13's trap-door probe", grab["physical"]["notes"])
		self.assertIn("No harness run saw it change", hold["physical"]["notes"])
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 33)}
		self.assertEqual(set(range(25, 33)), {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual({19, 20}, {address for address, kind in kinds.items() if kind == "relay"})
		self.assertEqual({7}, {address for address, kind in kinds.items() if kind == "motor"})

	def test_no_alias_value_repeats_within_a_namespace_and_binding_group(self) -> None:
		seen: dict[tuple[str, str, str], str] = {}
		for item in self.definition["inputs"] + self.definition["outputs"]:
			for alias in item.get("aliases", []):
				key = (item["binding"]["group"], alias["namespace"], alias["value"])
				self.assertNotIn(key, seen, (item["id"], seen.get(key)))
				seen[key] = item["id"]

	def test_only_apollo13_publishes_the_fast_flip_state(self) -> None:
		for game, (path, run) in RUNS.items():
			observed = steps(path, run)
			self.assertEqual(57, len(observed), game)
			edges = [(number, solenoid_states(item)[15]) for number, item in sorted(observed.items()) if 15 in solenoid_states(item)]
			self.assertEqual([(13, [1]), (48, [0]), (52, [1]), (57, [0])] if game == "apollo13" else [], edges, game)
			for number, value in ((13, 1), (48, 0), (52, 1), (57, 0)):
				states = solenoid_states(observed[number])
				self.assertEqual({45: [value], 46: [value], 47: [value], 48: [value]}, {address: states[address] for address in (45, 46, 47, 48)}, (game, number))
			seen = set(load(path)["runtime"]["observations"]["solenoid_addresses_seen"])
			self.assertFalse(seen & {6, 8, 16, 19, 20, 22, 34}, game)
			# 21 changes only in the trap-door probe, and 33 only in apollo13's.
			self.assertEqual({21, 33} if game == "apollo13" else {21}, seen & {21, 33}, game)
			self.assertFalse([number for number, item in observed.items() if {21, 33} & set(item["transitioned_solenoid_addresses"])], game)
			self.assertEqual(game == "apollo13", 15 in seen, game)

	def test_gameplay_steps_support_the_switch_to_coil_claims(self) -> None:
		expected = {
			2: {24}, 6: {17}, 10: {1}, 13: {2, 7}, 15: {7, 9}, 16: {7, 10}, 17: {7, 11}, 21: {12, 30}, 22: {13, 29},
			30: {25, 26, 27}, 40: {25, 26, 27}, 41: {18}, 46: {5, 7, 23, 32}, 50: {4, 7, 28}, 52: {14}, 54: {3, 7, 23, 29},
		}
		for game, (path, run) in RUNS.items():
			observed = steps(path, run)
			for number, coils in expected.items():
				self.assertTrue(coils <= set(observed[number]["active_solenoid_addresses"]), (game, number))
			for number in (8, 12, 14, 31, 32, 33, 34, 49, 56):
				self.assertEqual([], observed[number]["transitioned_solenoid_addresses"], (game, number))
				self.assertNotIn("GI 0 states", observed[number]["label"], (game, number))
			# The shooter lane exit (14) and the plumb bob (56) set or clear lamps without a solenoid or G.I. change: observed.
			for number in (14, 56):
				self.assertEqual("observed", observed[number]["result"], (game, number))
				self.assertTrue(lamp_changes(observed[number])[0], (game, number))
			for number in (8, 12, 31, 32, 33, 34, 49):
				self.assertEqual("no_matching_transition", observed[number]["result"], (game, number))
			# The right ball eject step drops the enables and fires no coil; the ramp exit holds the up/down ramp until the left outlane.
			self.assertEqual({15, 45, 46, 47, 48} if game == "apollo13" else {45, 46, 47, 48}, set(observed[48]["transitioned_solenoid_addresses"]), game)
			self.assertEqual([1], solenoid_states(observed[41])[18], game)
			self.assertEqual([0], solenoid_states(observed[42])[18], game)
			for item in observed.values():
				changed = item["transitioned_solenoid_addresses"] or "GI 0 states" in item["label"] or lamp_changes(item)[0]
				result = "observed" if changed else "no_matching_transition"
				self.assertEqual(result, item["result"], item["label"])
				expected_stimulus = [item["input_address"]] if item["input_kind"] == "switch" else []
				self.assertEqual(expected_stimulus, item["host_stimulus_switch_addresses"], item["label"])
			lamps = set(load(path)["runtime"]["observations"]["lamp_addresses_seen"])
			missing = set(range(67, 73)) if game == "apollo13" else set(range(66, 73))
			self.assertEqual(set(range(1, 81)) - missing, lamps, game)
			self.assertEqual([0, 1], load(path)["runtime"]["observations"]["display_indices_seen"], game)
		# The rocket eject hold (step 46): nine Q5 pulses everywhere; the flash lamps differ by ROM.
		flashes = {
			"apollo13": {5: 9, 7: 1, 23: 1, 28: 2, 29: 2, 30: 2, 31: 2, 32: 2},
			"apollo2": {5: 9, 7: 1, 23: 1, 28: 8, 29: 8, 30: 8, 31: 8, 32: 1},
			"apollo1": {5: 9, 7: 1, 23: 1, 32: 1},
		}
		for game, (path, run) in RUNS.items():
			pulses = {address: states.count(1) for address, states in solenoid_states(steps(path, run)[46]).items()}
			self.assertEqual(flashes[game], pulses, game)
		self.assertIn("apollo2 each of F4-F7 (28-31) eight times and F8 (32) once", self.device("input.switch", 43)["physical"]["notes"].replace("\n", " "))
		# apollo1's rules draw fewer flash-lamp responses: none from the orbits or the coins.
		apollo1 = steps(*RUNS["apollo1"])
		self.assertEqual([], apollo1[36]["transitioned_solenoid_addresses"])
		self.assertEqual([24], apollo1[2]["transitioned_solenoid_addresses"])

	def test_the_dedicated_input_probe_drew_nothing_from_82_84_and_88(self) -> None:
		for game, (path, _) in RUNS.items():
			observed = steps(path, f"{game}-dedicated-probe")
			self.assertEqual(19, len(observed), game)
			for number, address in ((15, 82), (16, 84), (17, 88), (18, 63)):
				item = observed[number]
				self.assertEqual((address, [], "no_matching_transition"), (item["input_address"], item["transitioned_solenoid_addresses"], item["result"]), (game, number))
				self.assertNotIn("GI 0 states", item["label"], (game, number))
			# The control hold of 64 lasts into the ROM's ball search, which fires the playfield coils in turn.
			self.assertEqual((64, [1, 2, 3, 4, 9, 10, 11, 12, 14, 18, 23]), (observed[19]["input_address"], observed[19]["transitioned_solenoid_addresses"]), game)
			self.assertTrue({2, 7, 45, 46, 47, 48} <= set(observed[13]["transitioned_solenoid_addresses"]), game)
		for address in (82, 84, 88):
			device = self.device("input.switch", address)
			self.assertEqual("unused", device["availability"], address)
			notes = device["physical"]["notes"]
			self.assertIn("Failure to observe a response is not proof", notes, address)
			self.assertIn("In the in-play probe of apollo13, apollo2 and apollo1", notes, address)
			self.assertIn("each matrix flipper button changed the lit top lane (lamps 50 and 51)", notes, address)
			self.assertIn("the record keeps it unused", notes, address)
			self.assertIn("so that run alone established nothing about it", notes, address)
			self.assertNotIn("no game logic", device["physical"]["notes"], address)
			self.assertTrue(set(curator.ALL_RUNS) <= set(device["provenance"]["source_refs"]), address)
		# The gameplay outputs seen while 63 and 64 were held stay unexplained; the in-play probe establishes the top-lane change, and
		# the fault-state probe's holds are disclosed as made with the auto launch alert displayed.
		for address in (63, 64):
			notes = self.device("input.switch", address)["physical"]["notes"]
			self.assertIn("not established", notes, address)
			self.assertIn("the ROM answers the flipper buttons by changing the lit top lane", notes, address)
			self.assertIn("auto launch alert displayed", notes, address)
		for address in (82, 84, 88):
			self.assertIn("'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION' displayed", self.device("input.switch", address)["physical"]["notes"], address)
		self.assertIn("fault-state", curator.PROBE_COVERAGE)
		self.assertNotIn("no output at all", json.dumps(self.definition))
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			return
		# The raw probe runs: steps 15-18 (82, 84, 88 and the control 63) change no solenoid and no G.I., and only lamps
		# that were already blinking as the ball left the shooter lane (step 14) change, the same set in each step.
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY
		for game in RUNS:
			run = {step["step"]: step for step in load(root / f"{game}-dedicated-probe" / "run.json")["steps"]}
			blinking = {lamp["number"] for lamp in run[14]["transitions"]["lamps"]}
			sets = []
			for number in (15, 16, 17, 18):
				transitions = run[number]["transitions"]
				self.assertEqual(([], []), (transitions["solenoids"], transitions["gis"]), (game, number))
				lamps = {lamp["number"] for lamp in transitions["lamps"]}
				self.assertTrue(lamps and lamps <= blinking, (game, number, lamps, blinking))
				sets.append(lamps)
			self.assertEqual(1, len({frozenset(lamps) for lamps in sets}), game)

	def test_the_in_play_probe_shows_the_buttons_change_the_top_lane_and_82_84_88_change_nothing(self) -> None:
		for game, (path, _) in RUNS.items():
			probe = steps(path, f"{game}-dedicated-in-play-probe")
			self.assertEqual(20, len(probe), game)
			self.assertEqual([52, 63, 82, 84, 88, 64], [probe[number]["input_address"] for number in range(15, 21)], game)
			# The left top lane sets lamp 51 blinking; the left button lights 50 and clears 51; the right button turns them back.
			self.assertIn(51, lamp_changes(probe[15])[1], game)
			self.assertEqual({50: [1], 51: [0]}, lamp_changes(probe[16])[0], game)
			self.assertEqual({50: [0], 51: [1]}, lamp_changes(probe[20])[0], game)
			blinking = {1, 9, 24, 33, 57} if game != "apollo2" else {6, 9, 24, 33, 57}
			for number in range(16, 21):
				# The buttons' lamp change makes their steps observed; the dedicated inputs' steps change nothing.
				result = "observed" if number in (16, 20) else "no_matching_transition"
				self.assertEqual(([], result), (probe[number]["transitioned_solenoid_addresses"], probe[number]["result"]), (game, number))
				self.assertNotIn("GI 0 states", probe[number]["label"], (game, number))
				self.assertEqual(blinking, lamp_changes(probe[number])[1], (game, number))
			for number in (17, 18, 19):
				self.assertEqual({}, lamp_changes(probe[number])[0], (game, number))
		self.assertIn("no malfunction alert", curator.IN_PLAY_PROBE_COVERAGE)
		for source in self.definition["sources"]:
			if source["kind"] == "runtime_scenario":
				self.assertIn(curator.IN_PLAY_PROBE_COVERAGE, source["locator"], source["id"])
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			return
		# The raw runs: steps 16-20 change no solenoid and no G.I.; 63 and 64 change lamps 50 and 51 once each beyond the
		# blinking set, and 82, 84 and 88 change nothing beyond it.
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY
		for game in RUNS:
			run = {step["step"]: step for step in load(root / f"{game}-dedicated-in-play-probe" / "run.json")["steps"]}
			blinking = {1, 9, 24, 33, 57} if game != "apollo2" else {6, 9, 24, 33, 57}
			for number in range(16, 21):
				transitions = run[number]["transitions"]
				self.assertEqual(([], []), (transitions["solenoids"], transitions["gis"]), (game, number))
				extra = {lamp["number"]: lamp["states"] for lamp in transitions["lamps"] if lamp["number"] not in blinking}
				expected = {16: {50: [1], 51: [0]}, 20: {50: [0], 51: [1]}}.get(number, {})
				self.assertEqual(expected, extra, (game, number))

	def test_the_curator_refuses_an_incomplete_placement_seed(self) -> None:
		from unittest import mock

		original = curator.load_json

		def damaged(change):
			def load_seed(path: Path):
				data = original(path)
				if Path(path) == curator.SPATIAL_SEED_PATH:
					change(data)
				return data
			return load_seed

		def drop_switch_16(data: dict) -> None:
			del data["switch"]["16"]

		def empty_switch_16(data: dict) -> None:
			data["switch"]["16"] = []

		def strip_switch_16_x(data: dict) -> None:
			del data["switch"]["16"][0]["x"]

		cases = (
			(drop_switch_16, r"switch addresses differ from the pinned set: missing \[16\]"),
			(empty_switch_16, r"switch 16 has an empty placement list"),
			(strip_switch_16_x, r"switch 16 has an entry without normalized x and y"),
		)
		for change, message in cases:
			with mock.patch.object(curator, "load_json", damaged(change)):
				with self.assertRaisesRegex(SystemExit, message):
					curator.check()
		for category, addresses in curator.SEED_ADDRESSES.items():
			self.assertEqual(addresses, {int(address) for address in load(SEED_PATH)[category]}, category)

	def test_the_trap_door_probe_shows_q21_opening_the_door_to_the_lock(self) -> None:
		for game, (path, run) in RUNS.items():
			probe = steps(path, f"{game}-trap-door-probe")
			self.assertEqual(16, len(probe), game)
			self.assertEqual({2: [1, 0, 1, 0], 21: [1, 0, 1]}, solenoid_states(probe[12]), game)
			self.assertEqual({21: [0]}, solenoid_states(probe[13]), game)
			self.assertEqual({2: [1, 0], 21: [1, 0]}, solenoid_states(probe[14]), game)
			self.assertEqual(17, probe[15]["input_address"], game)
			# With the lock held full the gameplay run never fires the trap door.
			self.assertFalse([number for number, item in steps(path, run).items() if 21 in solenoid_states(item)], game)
		q21 = self.device("output.solenoid", 21)
		notes = q21["physical"]["notes"]
		for text in ("RELOADING 8 BALL LOCK", "step 12: 2 = 1, 0, 1, 0 and 21 = 1, 0, 1", "step 14: 2 = 1, 0 and 21 = 1, 0",
				"Q21 on opens the trap door to the 8-ball lock trough", "in attract mode from boot", "it never fired"):
			self.assertIn(text, notes, text)
		self.assertNotIn("No harness run opened the trap door", notes)
		self.assertTrue(set(curator.ALL_RUNS) <= set(q21["provenance"]["source_refs"]))
		self.assertIn("trap-door probe", self.device("input.switch", 17)["physical"]["notes"])
		knowledge = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("Q21 on opens it", knowledge)
		self.assertNotIn("no run fired it", knowledge)
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			return
		# Every Q21 hold in the raw probe runs begins within 0.3 s of an auto launch pulse and lasts about 1.5 s.
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY
		for game in RUNS:
			events = [event for event in load(root / f"{game}-trap-door-probe" / "run.json")["events"] if event["event"] == "solenoid"]
			launches = [event["time_s"] for event in events if event["number"] == 2 and event["state"] == 1]
			rises = [event["time_s"] for event in events if event["number"] == 21 and event["state"] == 1]
			falls = [event["time_s"] for event in events if event["number"] == 21 and event["state"] == 0]
			self.assertTrue(rises, game)
			for rise in rises:
				self.assertTrue(any(0 <= rise - launch <= 0.3 for launch in launches), (game, rise))
				fall = min(time for time in falls if time > rise)
				self.assertAlmostEqual(1.5, fall - rise, delta=0.2, msg=(game, rise))

	def test_apollo2_flashes_differently_from_apollo13(self) -> None:
		def pulses(game: str, number: int) -> dict[int, int]:
			path, run = RUNS[game]
			return {address: states.count(1) for address, states in solenoid_states(steps(path, run)[number]).items()}

		launch = {game: {address: pulses(game, 13).get(address) for address in (28, 29, 30, 31)} for game in ("apollo13", "apollo2")}
		self.assertEqual({"apollo13": {28: 7, 29: 7, 30: 2, 31: 2}, "apollo2": {28: 5, 29: 4, 30: 2, 31: 2}}, launch)
		for number in (36, 37):
			self.assertEqual({28: 1, 29: 1, 30: 1, 31: 1}, {address: pulses("apollo13", number)[address] for address in (28, 29, 30, 31)}, number)
			self.assertEqual({28: 2, 29: 2, 30: 2, 31: 2}, {address: pulses("apollo2", number)[address] for address in (28, 29, 30, 31)}, number)
		self.assertEqual((4, 2), (pulses("apollo13", 57)[17], pulses("apollo2", 57)[17]))
		note = curator.DRIVER_NOTES["apollo2"]
		self.assertNotIn("same switch-to-output responses", note)
		for phrase in ("five F4 (28) and four F5 (29)", "twice each against once", "eight times each and F8 (32) once", "lock ball coil 17 twice"):
			self.assertIn(phrase, note, phrase)

	def test_flipper_magnet_and_orbit_lamp_readings(self) -> None:
		for address, pins, drivers, chart in ((45, "CN2-4/5", "Q2 (TIP32C) and Q3 (TIP36C)", "CN2-7, 8"), (47, "CN2-1/2", "Q9 (TIP32C) and Q10 (TIP36C)", "CN2-4, 5")):
			notes = self.device("output.solenoid", address)["physical"]["notes"]
			for reading in (pins, drivers, chart, "printed page 99", "printed page 102"):
				self.assertIn(reading, notes, (address, reading))
		self.assertIn("on Q2, which the schematic gives to the right coil", self.device("output.solenoid", 47)["physical"]["notes"])
		for address in (33, 34):
			notes = self.device("output.solenoid", address)["physical"]["notes"]
			self.assertIn("prints as 3A", notes, address)
			self.assertIn("4A 250v Slo-Blo", notes, address)
		for address in (43, 47):
			lamp = self.device("output.lamp", address)
			self.assertIn("RED-BLU", lamp["physical"]["notes"], address)
			self.assertIn("swap", lamp["physical"]["notes"], address)
		x = {address: self.device("output.lamp", address)["spatial"]["placements"][0]["x"] for address in (43, 47)}
		self.assertGreater(x[43], 0.5)
		self.assertLess(x[47], 0.5)
		sources = {source["id"]: source for source in self.definition["sources"]}
		self.assertEqual("2026-12-04T10:42:23Z", sources[curator.VPX_OBJ_SOURCE]["acquired_at"])
		self.assertEqual("2026-12-04T10:41:13Z", sources[curator.VPM_LIBRARY_SOURCE]["acquired_at"])

	def test_wiring_comes_from_the_printed_tables(self) -> None:
		trough = self.device("output.solenoid", 1)
		self.assertEqual(("Q1", "BRN-BLK", "J8-P1", "YEL-VIO", "J10-P4/5", 50), tuple(trough["wiring"][key] for key in ("driver_transistor", "control_wire", "control_connection", "power_wire", "power_connection", "nominal_voltage_v")))
		lock = self.device("output.solenoid", 17)["wiring"]
		self.assertEqual(("VIO-BRN", "J7-P2", "BRN", "J7-P1", 20), (lock["control_wire"], lock["control_connection"], lock["power_wire"], lock["power_connection"], lock["nominal_voltage_v"]))
		# The wrappers of the coils settle the three windings that the pages print for the trough up-kicker.
		for address, part, winding in ((1, "090-5036-01", "24-940"), (17, "090-5034-00", "25-1240")):
			coil = self.device("output.solenoid", address)
			self.assertEqual(part, coil["physical"]["part_number"], address)
			self.assertIn(f"{part} {winding}", coil["physical"]["notes"], address)
			self.assertIn(register_tool.COIL_SOURCE, coil["provenance"]["source_refs"], address)
		# The bumpers and slingshots follow the agreeing chart, wiring diagram and assembly pages.
		for address in (9, 10, 11, 12, 13):
			self.assertEqual("090-5044-00", self.device("output.solenoid", address)["physical"]["part_number"], address)
		# Only the coil part number differs for 18, 22 and 23 (same winding): none carries a part number.
		for address in (18, 22, 23):
			self.assertNotIn("part_number", self.device("output.solenoid", address)["physical"], address)
		for address in (18, 22, 23):
			notes = self.device("output.solenoid", address)["physical"]["notes"]
			self.assertIn("090-5004-01", notes, address)
			self.assertIn("090-5004-00", notes, address)
		for address in (3, 4):
			self.assertEqual("090-5004-01", self.device("output.solenoid", address)["physical"]["part_number"], address)
		# Q7 drives the Shaker Motor Board, which takes its own AC feed from the transformer; the two pages read 15 and 16 VAC.
		shaker = self.device("output.solenoid", 7)["wiring"]
		self.assertEqual(("BRN-VIO", "J8-P8", "RED-WHT", "ac"), (shaker["control_wire"], shaker["control_connection"], shaker["power_wire"], shaker["voltage_type"]))
		self.assertNotIn("nominal_voltage_v", shaker)
		self.assertNotIn("YEL-VIO", shaker["power_wire"])
		shaker_notes = self.device("output.solenoid", 7)["physical"]["notes"]
		for reading in ("+15 VAC", "+16 VAC", "530-5065-00", "520-5065-00", "1N5404", "J1 pins 3 and 4", "N.C.", "F2 and F3, 2-1/2A"):
			self.assertIn(reading, shaker_notes, reading)
		self.assertNotIn("through three 2.5A fuses", shaker_notes)
		# The slingshot positions are two contacts each, wired in parallel.
		for address in (61, 62):
			sling = self.device("input.switch", address)
			self.assertEqual(2, sling["physical"]["quantity"], address)
			self.assertEqual(2, len(sling["spatial"]["placements"]), address)
		# Flash lamp 6: the I/O board diagram, the drawing and the back panel's three domes put all three bulbs on the playfield.
		flash6 = self.device("output.solenoid", 30)["physical"]
		for reading in ("UPR-LT X1, LWR-LT X1, BP", "UPPER LEFT X 1 / ROCKET X 1 LOWER LEFT X 1", "left of the rocket", "500-6028-00-44", "Mini Mars", "all three of this group's bulbs are on the playfield"):
			self.assertIn(reading, flash6["notes"], reading)
		self.assertNotIn("unsettled", flash6["location"] + flash6["notes"])
		self.assertTrue(flash6["location"].startswith("three #89 on the playfield"))
		for address in (28, 29, 31):
			self.assertIn("three Mini Mars", self.device("output.solenoid", address)["physical"]["notes"], address)
		# The coin meter keeps the cabinet page's 5 VDC reading and states the I/O board diagram's 20 VDC branch.
		meter = self.device("output.solenoid", 24)
		self.assertEqual(("RED", "J16-P7", 5), (meter["wiring"]["power_wire"], meter["wiring"]["power_connection"], meter["wiring"]["nominal_voltage_v"]))
		self.assertIn("20 VDC BRN rail", meter["physical"]["notes"])
		quantities = {address: self.device("output.solenoid", address)["physical"]["quantity"] for address in range(25, 33)}
		self.assertEqual({25: 4, 26: 4, 27: 4, 28: 4, 29: 4, 30: 3, 31: 3, 32: 4}, quantities)
		for address in (25, 26, 27):
			self.assertNotIn("part_number", self.device("output.solenoid", address)["physical"], address)
		for address in range(28, 33):
			self.assertEqual("165-5000-89", self.device("output.solenoid", address)["physical"]["part_number"], address)
		self.assertEqual("J7-P10", self.device("output.solenoid", 24)["wiring"]["control_connection"])
		self.assertEqual(("WHT-BRN", "CN7-P9"), (self.device("input.switch", 1)["wiring"]["return_wire"], self.device("input.switch", 1)["wiring"]["return_connection"]))
		self.assertEqual(("WHT-GRY", "CN7-P1"), (self.device("input.switch", 64)["wiring"]["return_wire"], self.device("input.switch", 64)["wiring"]["return_connection"]))
		self.assertEqual(("WHT-VIO", "CN7-P2"), (self.device("input.switch", 7)["wiring"]["return_wire"], self.device("input.switch", 7)["wiring"]["return_connection"]))
		self.assertEqual(("YEL-BRN", "J13-P9", "RED-GRY", "J12-P9"), tuple(self.device("output.lamp", 57)["wiring"][key] for key in ("drive_wire", "drive_connection", "return_wire", "return_connection")))
		self.assertEqual(("YEL-GRY", "J13-P1", "RED", "J12-P11"), tuple(self.device("output.lamp", 80)["wiring"][key] for key in ("drive_wire", "drive_connection", "return_wire", "return_connection")))
		self.assertEqual("165-5002-00", self.device("output.lamp", 54)["physical"]["part_number"])
		self.assertEqual("165-5000-44", self.device("output.lamp", 9)["physical"]["part_number"])

	def test_mechanisms_reference_declared_devices(self) -> None:
		ids = {item["id"] for item in self.definition["inputs"] + self.definition["outputs"]}
		by_id = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertTrue(set(mechanism["actuators"] + mechanism["sensors"]) <= ids, mechanism["id"])
		self.assertTrue({"mechanism.trough", "mechanism.rocket", "mechanism.moon", "mechanism.eight-ball-lock", "mechanism.super-vuk", "mechanism.lower-flippers"} <= set(by_id))
		moon = by_id["mechanism.moon"]
		self.assertEqual({"device.33-moon-magnet-grab-d5", "device.34-moon-magnet-hold-d4", curator.q_output_id(19)}, set(moon["actuators"]))
		self.assertEqual([curator.switch_id(36)], next(position["sensors"] for position in moon["positions"] if position["id"].endswith(".home")))
		rocket = by_id["mechanism.rocket"]
		self.assertEqual([curator.switch_id(51)], next(position["sensors"] for position in rocket["positions"] if position["id"].endswith(".up")))
		actuators = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(actuators), len(set(actuators)))

	def test_super_vuk_trap_door_and_ramp_diverter_routes(self) -> None:
		by_id = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		self.assertIn("is kicked out and fed into the 5-Ball Trough", by_id["mechanism.super-vuk"]["behavior"])
		q14 = self.device("output.solenoid", 14)["physical"]["notes"]
		self.assertIn("fed into the 5-Ball Trough", q14)
		self.assertIn("'VUK under apron controlling rocket ball from subway to TroughVUKOut' (line 182)", q14)
		self.assertIn("Q14 kicks them up into the 5-Ball Trough", self.device("input.switch", 48)["physical"]["notes"])
		self.assertNotIn("kicks it back onto the playfield", json.dumps(self.definition))
		trap = by_id["mechanism.trap-door"]
		self.assertEqual(("diverter", [curator.q_output_id(21)], []), (trap["kind"], trap["actuators"], trap["sensors"]))
		for text in ("drops through into the 8-ball lock trough", "rolls over it into the top lanes", "Q21 on opens it", "Q21 never fired",
				"A recreation opens the door while Q21 is on and closes it when Q21 drops"):
			self.assertIn(text, trap["behavior"])
		self.assertNotIn("No page says which coil state opens the door", trap["behavior"])
		diverter = by_id["mechanism.ramp-exit-diverter"]
		self.assertEqual(("diverter", [], [curator.switch_id(44), curator.switch_id(56)]), (diverter["kind"], diverter["actuators"], diverter["sensors"]))
		for text in ("No coil drives it; the ball moves it.", "Diverter Plate 535-7511-00", "DiverterTriggerLeft and DiverterTriggerRight"):
			self.assertIn(text, diverter["behavior"])
		self.assertEqual([], by_id["mechanism.up-down-ramp"]["sensors"])
		self.assertIn("left orbit will roll up onto this ramp", by_id["mechanism.up-down-ramp"]["behavior"])
		self.assertTrue((EXCERPT_DIRECTORY / "playfield-overview-rules.md").is_file())

	def test_harness_artifacts_and_unexplained_transitions_are_disclosed(self) -> None:
		by_id = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		self.assertIn("#2 AUTO LAUNCH COIL MALFUNCTION", curator.HARNESS_COVERAGE)
		self.assertIn("Lander Video Mode", curator.HARNESS_COVERAGE)
		self.assertIn("'OPERATOR ALERT! #2 AUTO LAUNCH COIL MALFUNCTION', an artifact of the scenario", self.device("output.solenoid", 2)["physical"]["notes"])
		self.assertIn("'OPERATOR ALERT! #14 SUPER VUK (UNDER ARCH) COIL MALFUNCTION', an artifact of the scenario", self.device("output.solenoid", 14)["physical"]["notes"])
		q20 = self.device("output.solenoid", 20)["physical"]["notes"]
		self.assertIn("'OPERATOR ALERT! #20 ROCKET MOTOR RELAY COIL MALFUNCTION', although PinMAME published no Q20 change", q20)
		self.assertIn("a rising edge starts RocketTimer and the motor sound, and the falling edge only stops the sound; RocketTimer runs on", q20)
		self.assertIn("lines 190, 1189-1247", q20)
		self.assertIn("started that video mode", by_id["mechanism.right-eject"]["behavior"])
		for address in (3, 7, 23):
			self.assertIn("not established", self.device("output.solenoid", address)["physical"]["notes"], address)
		q23 = self.device("output.solenoid", 23)["physical"]["notes"]
		self.assertIn("first 30 seconds of the multiball", q23)
		self.assertIn("about the first 10 seconds of 13 Ball Play", q23)
		self.assertIn("(twice on apollo13, once on apollo2 and apollo1)", self.device("output.solenoid", 29)["physical"]["notes"])
		# The step 54 pulses the F5 note states, read from the compact runtime evidence.
		self.assertEqual({"apollo13": 2, "apollo2": 1, "apollo1": 1}, {game: solenoid_states(steps(*RUNS[game])[54])[29].count(1) for game in RUNS})

	def test_gi_relay_feed_and_906_count_are_stated_apart(self) -> None:
		gi = self.device("output.gi", 0)["physical"]["notes"]
		self.assertIn("takes 20 VDC on its terminal 8", gi)
		self.assertIn("'is controlled by Q200 which supplies power to the 24V coil winding'", gi)
		self.assertNotIn("20 VDC coil", gi)
		excerpt = next(item for source in self.definition["sources"] for item in source.get("excerpts", []) if item["id"] == "excerpt.apollo-13.gi-wiring")
		self.assertEqual(("mixed", False), (excerpt["method"], excerpt["reviewed"]))
		self.assertIn("Windows OCR text only", excerpt["transcribed_by"])
		for address in (25, 26, 27):
			self.assertIn("lists 15 #906 Wedge Base Bulbs 165-5004-00, where the flash lamps account for nine", self.device("output.solenoid", address)["physical"]["notes"], address)

	def test_the_flash_lamps_of_the_back_panel(self) -> None:
		"""Left to right F7, F4 and F5; the table's left and middle domes stand too far left and place nothing."""
		panel = {address: [item for item in self.device("output.solenoid", address)["spatial"]["placements"] if item["y"] == 0] for address in range(25, 33)}
		self.assertEqual({28, 29, 31}, {address for address, items in panel.items() if items})
		x = [panel[address][0]["x"] for address in (31, 28, 29)]
		self.assertEqual(sorted(x), x)
		objects = load(SEED_PATH)["unplaced_solenoid_objects"]
		self.assertEqual({"Flasherbase5"}, {entry["object"] for entry in objects.get("29", [])})
		cap = self.device("output.lamp", 63)["spatial"]["placements"]
		self.assertEqual([0], [item["y"] for item in cap])
		# The panel's places come from one machine's photographs and agree with a second machine's along the panel.
		raised = load(curator.SPATIAL_REPORT_PATH)["register"]["raised"]
		for name in ("f7-panel", "f4-panel", "f5-panel", "lamp-63"):
			self.assertTrue(raised[name]["agreeing"], name)
			for machine, other in raised[name]["agreeing"].items():
				self.assertNotEqual(raised[name]["machine"], machine, name)
				self.assertLessEqual(other["apart_worst_along"], 0.02, (name, machine))

	def test_table_and_library_defects_stay_out_of_the_conflicts(self) -> None:
		self.assertIn("sw22_Unhit", self.device("input.switch", 22)["physical"]["notes"])
		self.assertIn("swSlamTilt = 8", self.device("input.switch", 7)["physical"]["notes"])
		self.assertEqual("unused", self.device("input.switch", 8)["availability"])

	def test_every_excerpt_is_pinned_and_every_source_is_cited(self) -> None:
		cited = set()
		for item in self.definition["inputs"] + self.definition["outputs"] + self.definition["mechanisms"] + self.definition["displays"]:
			cited.update(item["provenance"]["source_refs"])
			for placement in item.get("spatial", {}).get("placements", []):
				cited.update(placement["provenance"]["source_refs"])
		declared = {source["id"] for source in self.definition["sources"]}
		self.assertTrue(cited <= declared, cited - declared)
		paths = set()
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], sha256(ROOT / excerpt["path"]), excerpt["id"])
				self.assertNotIn("image", excerpt, excerpt["id"])
				paths.add(Path(excerpt["path"]).name)
		self.assertEqual({path.name for path in EXCERPT_DIRECTORY.iterdir()}, paths)
		unreviewed = {excerpt["id"] for source in self.definition["sources"] for excerpt in source.get("excerpts", []) if not excerpt["reviewed"]}
		self.assertEqual({"excerpt.apollo-13.gi-wiring", "excerpt.apollo-13.mechanism-assemblies", "excerpt.apollo-13.ipdb-page"}, unreviewed)
		corpus = next(source for source in self.definition["sources"] if source["id"] == curator.VPX_CORPUS_SOURCE)
		self.assertEqual((curator.CORPUS_SCRIPT_SHA256, curator.VPX_CORPUS_REVISION), (corpus["sha256"], corpus["revision"]))

	def test_committed_text_names_no_other_machine(self) -> None:
		catalog = load(ROOT / "catalog/pinmame.json")
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != MACHINE_ID and len(driver["id"]) >= 5}
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		words = set(re.findall(r"[a-z0-9_]{5,}", "\n".join(texts)))
		# "rotation" and "pinball" are other machines' driver ids and also English words the notes and credits use.
		self.assertEqual(set(), words & foreign - {"rotation", "pinball"})

	def test_every_placement_is_the_measured_position(self) -> None:
		seed = load(SEED_PATH)
		self.assertEqual(curator.TABLE_SHA256, seed["table"]["sha256"])
		register, report = load(ROOT / register_tool.REGISTER_SEED), load(curator.SPATIAL_REPORT_PATH)
		published = {}
		for item in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"]:
			spatial = item["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			self.assertEqual("observed" if item["id"] == "gi.relay" else "validated", spatial["status"], item["id"])
			for placement in spatial["placements"]:
				self.assertEqual("observed" if placement["id"] in SPOT_LAMPS else "validated", placement["provenance"]["status"], placement["id"])
				self.assertIn(register_tool.REGISTER_SOURCE, placement["provenance"]["source_refs"], placement["id"])
				self.assertNotIn(placement["id"], published)
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				published[placement["id"]] = (placement["x"], placement["y"])
		self.assertEqual(set(register["placements"]), set(published))
		measured = {name: (item["x"], item["y"]) for kind in ("positions", "confirmed", "along", "drawn", "raised") for name, item in report["register"][kind].items()}
		self.assertEqual(published, {key: measured[name] for key, name in register["placements"].items()})
		placed = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in range(25, 33)}
		self.assertEqual({25: 3, 26: 3, 27: 3, 28: 3, 29: 4, 30: 3, 31: 2, 32: 2}, placed)
		self.assertEqual(3, len(self.device("input.switch", 49)["spatial"]["placements"]))
		self.assertEqual(35, len(self.device("output.gi", 0)["spatial"]["placements"]))
		digit = next(display for display in self.definition["displays"] if display["id"] == "display.playfield-7-segment")
		self.assertEqual((1, 0, 1, "playfield"), (digit["controller_index"], digit["segment_start"], digit["width"], digit["physical_location"]))
		refs = digit["spatial"]["placements"][0]["provenance"]["source_refs"]
		self.assertTrue({curator.MANUAL_SOURCE, curator.CORE_SOURCE, curator.VPX_TABLE_SOURCE} <= set(refs))
		for address in (7, 8, 24):
			self.assertEqual("not_applicable", self.device("output.solenoid", address)["spatial"]["status"], address)
		# The start button's lamp and the eight letters of the backbox's speaker panel.
		self.assertEqual({57, *range(65, 73)}, {address for address in range(1, 81) if self.device("output.lamp", address)["availability"] == "used" and self.device("output.lamp", address)["spatial"]["status"] == "not_applicable"})

	def test_the_spot_lamps_stay_observed_because_they_can_be_aimed(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)
		[blocker] = report["unresolved_geometry"]
		self.assertEqual(SPOT_LAMPS, set(blocker["placements"]))
		self.assertIn(blocker["reason"], self.device("output.gi", 0)["physical"]["notes"])
		self.assertIn("front rim, not at the bulb", blocker["reason"])
		raised = report["register"]["raised"]
		apart = {name: raised[name]["apart"] for name in register_tool.AIMED}
		self.assertEqual({"n and q", "n and u", "q and u"}, set(apart["spot-left-inner"]))
		self.assertEqual({"n and q", "n and u", "q and u"}, set(apart["spot-left-outer"]))
		self.assertEqual([{"q and u"}] * 2, [set(apart[name]) for name in ("spot-right-inner", "spot-right-outer")])
		self.assertEqual(0.036, max(distance for pairs in apart.values() for distance in pairs.values()))
		for pairs in apart.values():
			for pair, distance in pairs.items():
				self.assertIn(f"{pair} {distance:.3f}", blocker["reason"])

	def test_four_parts_rest_on_one_drawing_and_say_so(self) -> None:
		parts = {"switch.36-moon-home-position", "switch.37-moon-forward-position", "device.q19-moon-motor-relay", "device.q20-rocket-motor-relay"}
		devices = {item["id"]: item for item in self.definition["inputs"] + self.definition["outputs"]}
		self.assertEqual(parts, {identifier for identifier, item in devices.items() if "it rests on one drawing alone" in item["physical"].get("notes", "")})
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		self.assertEqual(4, len(report["drawn"]))
		for name, item in report["drawn"].items():
			self.assertTrue(item["reason"], name)
		# The wire colours tell the relays apart: the rocket's is the left one.
		x = {address: self.device("output.solenoid", address)["spatial"]["placements"][0]["x"] for address in (19, 20)}
		self.assertLess(x[20], x[19])

	def test_the_register_refuses_a_moved_read_and_a_moved_table_object(self) -> None:
		from unittest import mock

		original = register_tool.load_json

		def damaged(path_name: str, change):
			def load_seed(path: Path):
				data = original(path)
				if Path(path) == ROOT / path_name:
					change(data)
				return data
			return load_seed

		def move_board_hole(data: dict) -> None:
			name = next(name for name, item in data["positions"].items() if item["page"] == "board")
			reads = data["pages"]["board"]["reads"]
			reads[data["positions"][name]["read"]]["pixel"][0] += 200

		def move_insert(data: dict) -> None:
			data["lamp"]["9"][0]["x"] += 0.1

		for path_name, change in ((register_tool.REGISTER_SEED, move_board_hole), (register_tool.SPATIAL_SEED, move_insert)):
			with mock.patch.object(register_tool, "load_json", damaged(path_name, change)):
				with self.assertRaises((ValueError, RuntimeError), msg=path_name):
					register_tool.measure(ROOT)

	def test_the_camera_seeds_reproduce_the_raised_parts(self) -> None:
		register_tool.check_cameras(ROOT)

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check()

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_retained_pictures_and_reads_match_their_pins(self) -> None:
		register_tool.verify_external(ROOT)

	def test_the_seed_builder_refuses_an_unpinned_extraction(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			extraction = Path(directory) / "extracted"
			(extraction / "gameitems").mkdir(parents=True)
			(extraction / "gameitems" / "Trigger.sw16.json").write_bytes(b'{"Trigger": {"center": {"x": 838.0, "y": 1650.0}}}\n')
			with self.assertRaisesRegex(SystemExit, "not the pinned retained extraction"):
				seed_tool.build(extraction, Path(directory) / "table.vpx", Path(directory) / "table.obj")

	def test_scenarios_name_only_their_game_and_evidence_pins_its_runs(self) -> None:
		manifests = {}
		for game, (path, run) in RUNS.items():
			document = load(path)
			self.assertEqual(LIBRARY_SHA256, document["runtime"]["emulator"]["sha256"])
			self.assertEqual(curator.RUNTIME_LIBRARY_SHA256, document["runtime"]["emulator"]["sha256"])
			self.assertEqual(curator.ROM_ARCHIVES[game][0], document["runtime"]["rom_archive_sha256"], game)
			self.assertEqual(curator.PINMAME_REVISION, document["source"]["revision"])
			relative = path.relative_to(ROOT).as_posix()
			self.assertEqual((game, curator.ROM_ARCHIVES[game][0]), evidence_tool.DOCUMENTS[relative][:2])
			self.assertEqual(
				{run, f"{game}-dedicated-probe", f"{game}-trap-door-probe", f"{game}-dedicated-in-play-probe"},
				{raw["name"] for raw in document["runtime"]["raw_runs"]},
			)
			manifests.update(evidence_tool.DOCUMENTS[relative][2])
			for raw in document["runtime"]["raw_runs"]:
				scenario = ROOT / raw["scenario_path"]
				self.assertEqual(raw["scenario_sha256"], sha256(scenario), raw["name"])
				self.assertEqual(game, load(scenario)["game"])
				self.assertNotIn(b"\r", scenario.read_bytes(), raw["name"])
				toggled = {action["switch"] for action in load(scenario)["actions"] if "switch" in action}
				initial = {item["switch"]: item["state"] for item in load(scenario)["initial_switches"]}
				self.assertFalse({81, 83} & (set(initial) | toggled), raw["name"])
				if raw["name"].endswith(("-dedicated-probe", "-dedicated-in-play-probe")):
					self.assertTrue({63, 64, 82, 84, 88} <= toggled, raw["name"])
					continue
				if raw["name"].endswith("-trap-door-probe"):
					# The lock trough starts empty and the probe closes only its top position.
					self.assertEqual({address: 1 for address in (10, 11, 12, 13, 14, 36, 50)}, initial, raw["name"])
					self.assertEqual({17}, toggled & set(range(17, 25)), raw["name"])
					continue
				# The coverage the sources state: the placed matrix switches the scenario never toggles are the ones it holds
				# closed from boot (10-13, 17-24, 36, 50) and the two it never writes (37, 51).
				placed = {address for address in range(1, 65) if self.device("input.switch", address)["spatial"]["status"] == "validated"}
				self.assertEqual({10, 11, 12, 13, *range(17, 25), 36, 37, 50, 51}, placed - toggled, raw["name"])
				self.assertEqual({address: 1 for address in (10, 11, 12, 13, *range(17, 25), 36, 50)}, {address: state for address, state in initial.items() if address in placed - toggled}, raw["name"])
		for source in self.definition["sources"]:
			if source["kind"] == "runtime_scenario":
				self.assertIn(curator.HARNESS_COVERAGE, source["locator"], source["id"])
				self.assertIn(curator.PROBE_COVERAGE, source["locator"], source["id"])
				self.assertIn(curator.TRAP_DOOR_PROBE_COVERAGE, source["locator"], source["id"])
				self.assertIn("extractor version 4", source["locator"], source["id"])
				self.assertIn("Four hash-pinned LibPinMAME harness runs", source["locator"], source["id"])
				self.assertRegex(source["acquired_at"], r"^2026-12-04T\d\d:\d\d:\d\dZ$", source["id"])
				self.assertEqual(source["sha256"], sha256(ROOT / source["uri"][len("internal:"):]), source["id"])
		for identifier in (curator.VPX_SCRIPT_SOURCE, curator.VPX_EXTRACTION_SOURCE):
			source = next(item for item in self.definition["sources"] if item["id"] == identifier)
			self.assertIn("acquired_at", source, identifier)
			self.assertIn("vpxtool git:v0.33.3", source["locator"], identifier)
		self.assertEqual(manifests, curator.RUN_MANIFESTS)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_compact_runtime_evidence_matches_the_retained_raw_runs(self) -> None:
		from pinmame_game_defs.jsonio import canonical_bytes

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		for relative, (game, rom, runs) in evidence_tool.DOCUMENTS.items():
			self.assertEqual(canonical_bytes(evidence_tool.build(root, game, rom, runs)), (ROOT / relative).read_bytes(), relative)
			source = load(ROOT / relative)["source"]
			prefix = "external:pinmame-review-artifacts/"
			self.assertTrue(source["path"].startswith(prefix) and source["path"].endswith("/manifest.json"), relative)
			self.assertEqual(source["sha256"], sha256(root / source["path"][len(prefix):]), relative)
		for name in curator.RUN_MANIFESTS:
			events = load(root / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
			edges = [event["state"] for event in events if event["event"] == "solenoid" and event["number"] == 15]
			self.assertEqual({"apollo13-gameplay": [1, 0, 1, 0], "apollo13-dedicated-probe": [1], "apollo13-dedicated-in-play-probe": [1]}.get(name, []), edges, name)
			# The only magnet-bit change in any run is one 33 pulse in apollo13's boot coil sequence with the lock empty.
			magnet = [(event["number"], event["state"]) for event in events if event["event"] == "solenoid" and event["number"] in (33, 34)]
			self.assertEqual([(33, 1), (33, 0)] if name == "apollo13-trap-door-probe" else [], magnet, name)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
	def test_the_retained_extraction_script_and_seed_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifest(root)
		table = root / curator.VPX_DIRECTORY / curator.TABLE_NAME
		self.assertEqual(curator.TABLE_SHA256, sha256(table))
		script = root / curator.EXTRACTION_RELATIVE_PATH / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, sha256(script))
		built = seed_tool.canonical(seed_tool.build(root / curator.EXTRACTION_RELATIVE_PATH, table, root / curator.OBJ_EXPORT_RELATIVE_PATH))
		self.assertEqual(built.encode("utf-8"), SEED_PATH.read_bytes())
		code = "\n".join(line for line in script.read_text(encoding="latin-1").splitlines() if not line.strip().startswith("'"))
		self.assertIn('Const cGameName="apollo13"', code)
		self.assertRegex(code, r'SolCallback\(34\)\s*=\s*"SolMoon"')
		self.assertIsNone(re.search(r"SolCallback\(33\)", code, re.IGNORECASE))
		self.assertIn("Sub sw22_Unhit()", code)
		# No live write to the synthetic EOS inputs.
		for address in (81, 83):
			self.assertIsNone(re.search(rf"(Switch\(\s*{address}\s*\)|PulseSw\s*\(?\s*{address}\b)", code, re.IGNORECASE), address)

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine" / curator.MACHINE_ID / "ipdb"
		self.assertEqual(curator.MANUAL_SHA256, sha256(root / curator.MANUAL_NAME))
		# The identity source pins the bytes of the retained Wayback capture of the IPDB page as stored (gzip).
		self.assertEqual(curator.IPDB_PAGE_SHA256, sha256(root / "ipdb-3592-wayback-20261016075317.html.gz"))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_retained_vpm_libraries_match_their_pins(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "vpm-script-libs"
		self.assertEqual(curator.VPM_SEGA2_SHA256, sha256(root / "sega2.vbs"))
		self.assertEqual(curator.VPM_CORE_SHA256, sha256(root / "core-3.62.vbs"))


if __name__ == "__main__":
	unittest.main()

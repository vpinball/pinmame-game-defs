from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_high_roller_casino as curator  # noqa: E402
import high_roller_casino_register as register  # noqa: E402
import high_roller_casino_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

DRIVER_IDS = {"hirolcas", "hirolcat", "hirol_g3", "hirol_fr", "hirol_it", "hirol210", "hirol_gr"}
UNUSED_SWITCHES = {63, 64}
OPTIONAL_SWITCHES = {1, 2, 3, 7, 8}
CABINET_SWITCHES = {*range(1, 9), 54, 55, 56}
BACKGLASS_LAMPS = set(range(61, 77))
BACK_PANEL_LAMPS = [47, 48, 55, 56, 59, 60, 77, 78, 79, 80]
FLASHERS = {8, 21, 30, 31, 32}
STEPPER = {26, 27, 28, 29}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class HighRollerCasinoTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.DEFINITION_PATH)
		cls.devices = cls.definition["inputs"] + cls.definition["outputs"]
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.devices}
		cls.by_id = {item["id"]: item for item in cls.devices}
		cls.note = curator.KNOWLEDGE_PATH.read_text(encoding="utf-8")

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def place(self, group: str, address: int, index: int = 0) -> tuple[float, float]:
		item = self.device(group, address)["spatial"]["placements"][index]
		return item["x"], item["y"]

	def observations(self, path: str, run: str) -> dict[str, set[int]]:
		items = load(ROOT / path)["runtime"]["observations"]["named_action_observations"]
		return {
			item["label"].split(": ", 1)[1].split(";")[0]: set(item["active_solenoid_addresses"])
			for item in items if item["label"].startswith(f"{run} ")
		}

	def test_identity_drivers_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("stern.high-roller-casino.2001", "65", 4502, "G4JZ4-ML0pL", 2001), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in self.definition["drivers"]})
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(curator.STALE_PARTIAL_PATH.exists())
		catalog = load(ROOT / "catalog/pinmame.json")
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == curator.MACHINE_ID})

	def test_every_public_address_is_declared_exactly_once(self) -> None:
		expected = {
			"input.switch": {*range(-3, 65), *range(81, 89)}, "input.dip": set(range(1, 9)), "output.solenoid": set(range(1, 51)), "output.lamp": set(range(1, 81)), "output.gi": {0},
		}
		self.assertEqual(sum(map(len, expected.values())), len(self.devices))
		for group, addresses in expected.items():
			self.assertEqual(addresses, {address for name, address in self.by_binding if name == f"pinmame.{group}"}, group)
		self.assertEqual([(0, 128, 32), (1, 15, 7)], [(item["controller_index"], item["width"], item["height"]) for item in self.definition["displays"]])

	def test_availability_follows_the_grids(self) -> None:
		def addresses(group: str, availability: str, limit: int) -> set[int]:
			return {address for address in range(1, limit + 1) if self.device(group, address)["availability"] == availability}
		self.assertEqual(UNUSED_SWITCHES, addresses("input.switch", "unused", 64))
		self.assertEqual(OPTIONAL_SWITCHES, addresses("input.switch", "optional", 64))
		self.assertEqual(set(range(1, 81)), addresses("output.lamp", "used", 80))
		self.assertEqual({24, 33, 34, 35}, addresses("output.solenoid", "optional", 50))
		self.assertEqual({4, 6, 12, 16, *range(36, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({14, 15, 32, 33, 34, 35, 41, 42, 43, 44}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 11, 12, 13, 14, 38, 52}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(FLASHERS, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(({7, *STEPPER}, {13}), tuple({address for address, kind in kinds.items() if kind == name} for name in ("motor", "magnet")))
		self.assertEqual({15, 16, *range(36, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (17, "Q17")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		bulbs = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in FLASHERS}
		self.assertEqual({address: 2 if address == 31 else 1 for address in FLASHERS}, bulbs)
		self.assertEqual(1, len({self.place("output.solenoid", address) for address in STEPPER}))

	def test_the_uk_posts_follow_the_expander_schematic(self) -> None:
		"""The coil chart prints the outer two of the three input pins the other way round."""
		chart = (curator.EXCERPT_ROOT / "coil-table.md").read_text(encoding="utf-8")
		for address, pin, printed, wire in ((33, "J3-P9", "J3-P11", "WHT"), (34, "J3-P10", "J3-P10", "RED"), (35, "J3-P11", "J3-P9", "ORG")):
			device = self.device("output.solenoid", address)
			self.assertIn(f"I/O board output {pin} to this coil", device["physical"]["notes"], address)
			self.assertEqual((wire, f"Q{address - 32}"), (device["wiring"]["control_wire"], device["wiring"]["driver_transistor"]), address)
			row = next(line for line in chart.splitlines() if line.startswith(f"| AUX {address - 32} "))
			self.assertIn(f"| {wire} | {printed} |", row, address)

	def test_the_sockets_of_the_general_illumination_match_the_bulb_table(self) -> None:
		relay = self.device("output.gi", 0)
		self.assertEqual(39, len(relay["spatial"]["placements"]))
		self.assertEqual(42, relay["physical"]["quantity"])
		self.assertEqual(set(BACK_PANEL_LAMPS), {address for address in range(1, 81) if self.device("output.lamp", address)["physical"].get("part_number") == "165-5000-44"})
		table = (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8")
		# 34 sockets stand below the board, ten more #44 bulbs light the back panel and one sits in the backbox.
		for row in ("| 76 | 2-Lug Stand-Up Lg. Shell Socket (GIs) | 34 |", "| 76 | 3-Lug Stand-Up Long Shell Socket | 10 |", "| 76 | 2-Lug Stand-Up Long Socket | 1 |"):
			self.assertIn(row, table)

	def test_only_hirolcas_publishes_the_game_on_state(self) -> None:
		self.assertEqual({"hirolcas"}, {driver["id"] for driver in self.definition["drivers"] if "the only driver that publishes the game-on state at public 15" in driver["variant_notes"]})
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			observations = load(ROOT / path)["runtime"]["observations"]
			tilt = next(item for item in observations["named_action_observations"] if item["label"].startswith(f"{game}-flippers-and-tilt ") and "plumb bob tilt 2" in item["label"])
			self.assertEqual(game == "hirolcas", 15 in observations["solenoid_addresses_seen"], path)
			self.assertEqual(game == "hirolcas", 15 in tilt["transitioned_solenoid_addresses"], path)
			self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "hirolcas-single-coil-test")
		for step in range(1, 36):
			expected = {15: {47, 48}, 16: {45, 46}, 4: set(), 6: set(), 12: set(), **{number: set() for number in STEPPER}}.get(step, {step})
			self.assertEqual([expected], [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]

		def plain(text: str) -> str:
			text = re.sub(r"\[.*?\]|\((?:S\.U\. TRGT|TARGET)\)", "", text.upper())
			return re.sub(r"[\s\-:/.]|TURBO", "", text)

		for address in range(1, 81):
			_, name, wires = readings["hirolcas-single-lamp-test"][f"Black ENTER on +: lamp step {address}"]["reading"].split(" / ")
			self.assertEqual(plain(curator.LAMP_TEST_NAMES.get(address, curator.LAMPS[address][1])), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for address in range(1, 65):
			reading = readings["hirolcas-switch-test"][f"switch {address} closed in the Switch Test"]["reading"]
			name, wires = reading.removeprefix("SWITCH TEST / ").rsplit(" / ", 1)
			printed = curator.SWITCH_TEST_NAMES.get(address, curator.SWITCHES[address][1]) if address in curator.SWITCHES else "NOT USED"
			self.assertEqual(plain(printed), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			# The test prints GRN-GRN for the drive of column 5.
			drive = "GRN-GRN" if 33 <= address <= 40 else wiring["drive_wire"]
			self.assertEqual(f"{drive} {wiring['return_wire']} #{address:02d}", wires, address)
		for number in range(1, 33):
			_, name, wires = readings["hirolcas-single-coil-test"][f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ", 2)
			if number in (15, 16):
				continue
			printed = curator.COIL_TEST_NAMES.get(number, curator.Q_OUTPUTS[number][1]) if number in curator.Q_OUTPUTS else "NOT USED"
			self.assertEqual(plain(printed), plain(name.split(" ", 1)[1]), number)
			if number in curator.Q_OUTPUTS:
				wiring = self.device("output.solenoid", number)["wiring"]
				self.assertEqual(f"{wiring['power_wire'].split(' / ')[0]} {wiring['control_wire'].split(' / ')[0]}", wires, number)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			steps = self.observations(path, f"{game}-flippers-and-tilt")
			self.assertEqual(({47, 48}, {45, 46}), (steps["left flipper button (public 84) held"], steps["right flipper button (public 82) held"]), game)
			for label in ("unused upper flipper input (public 88) held", "right end-of-stroke input (public 81) held", "left end-of-stroke input (public 83) held"):
				self.assertEqual(set(), steps[label], (game, label))
			for label in ("left flipper button held after the tilt", "right flipper button held after the tilt"):
				self.assertFalse(steps[label] & {45, 46, 47, 48}, (game, label))
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "hirolcas-shots-gameplay")
		for label, output in (
			("left bumper (public 49)", 9), ("right bumper (public 50)", 10), ("bottom bumper (public 51)", 11), ("left slingshot (public 59)", 17), ("right slingshot (public 62)", 18), ("top left slingshot (public 47)", 19),
			("top right slingshot (public 48)", 20), ("ball enters the roulette wheel (public 53)", 8), ("spinner (public 24), turn 2", 13), ("gate at the exit of the left ramp (public 40) opens", 25),
		):
			self.assertIn(output, shots[label], label)

	def test_the_roulette_test_reads_the_numbers_of_the_note(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]["hirolcas-roulette-opto-test"]
		rows = set()
		for item in readings.values():
			_, number, *boxes = item["reading"].split(" / ")
			state = {int(re.search(r"SW\.(\d+)", box).group(1)): int(box.startswith("[filled")) for box in boxes}
			rows.add(f"| {state[41]} | {state[42]} | {state[43]} | {state[44]} | {number} |")
		self.assertEqual(8, len(rows))
		for row in rows:
			self.assertIn(row, self.note)

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		moving = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "motor", "magnet"} and item["availability"] in {"used", "optional"} and item["binding"]["device"] != 24}
		self.assertEqual(moving, {owner for owner in owners if self.by_id[owner]["kind"] != "flasher"})
		ramp = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.slot-machine-ramp")
		self.assertEqual([{38, 52}, set(), set()], [{self.by_id[sensor]["binding"]["device"] for sensor in position["sensors"]} for position in ramp["positions"]])

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual(BACKGLASS_LAMPS, {address for address in range(1, 81) if self.device("output.lamp", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in [*self.devices, *self.definition["displays"]] for item in device["spatial"].get("placements", [])]
		self.assertEqual(193, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		for group, addresses in (
			("input.switch", (11, 12, 13, 14, 16)), ("input.switch", (17, 18, 19, 20)), ("input.switch", (21, 22, 23)), ("input.switch", (57, 58, 61, 60)), ("output.lamp", (9, 10, 11, 12)),
			("output.lamp", tuple(BACK_PANEL_LAMPS)), ("input.switch", (52, 38)), ("output.solenoid", (33, 34, 35)),
		):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		# The lock fills from the post at the front; the standing targets are behind the drop targets.
		for group, addresses in (("input.switch", (27, 26, 25)), ("input.switch", (22, 18)), ("input.switch", (35, 38))):
			column = [self.place(group, address)[1] for address in addresses]
			self.assertEqual(sorted(column), column, addresses)
		for switch, coil, lamp in ((49, 9, 13), (50, 10, 14), (51, 11, 15)):
			self.assertEqual({self.place("output.solenoid", coil)}, {self.place("output.lamp", lamp), self.place("input.switch", switch)}, switch)
		wheel = self.place("output.solenoid", 7)
		self.assertEqual({wheel}, {self.place("input.switch", address) for address in range(41, 45)})

	def test_the_ball_path_through_the_wheel(self) -> None:
		"""53 is on the ramp to the wheel, 32 and the post Q22 below it, and the magnet in the orbit behind it."""
		wheel = self.place("output.solenoid", 7)
		for group, address in (("input.switch", 53), ("input.switch", 32), ("output.solenoid", 22), ("output.solenoid", 13), ("output.solenoid", 8)):
			self.assertLess(math.dist(self.place(group, address), wheel), 0.2, address)
		self.assertLess(math.dist(self.place("input.switch", 32), self.place("output.solenoid", 22)), 0.05)

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {name for name, item in report["insets"].items() if not {"seen", "table"} & item.keys()} | set(report["drawn"])
		self.assertEqual({"coil-3", "coil-25", "post-left", "post-right", "post-centre"}, alone)
		text = "it rests on one drawing alone"
		self.assertEqual({3, 25, 33, 34, 35}, {item["binding"]["device"] for item in self.devices if text in item["physical"].get("notes", "")})
		markdown = curator.SPATIAL_REPORT_MARKDOWN_PATH.read_text(encoding="utf-8")
		for name in alone:
			self.assertIn(f"`{name}`", markdown)
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], 0.021 if key == "front" else 0.0145, key)

	def test_a_moved_read_is_refused(self) -> None:
		"""A misread of a part must not pass the check against the other pages or the table."""
		path = ROOT / register.REGISTER_SEED
		register.measure(ROOT)
		seed = load(path)
		original = register.load_json
		for page in ("second", "under", "map"):
			changed = copy.deepcopy(seed)
			reads = changed["pages"][page]["reads"]
			name = sorted(reads)[0]
			reads[name]["pixel"] = [reads[name]["pixel"][0] + 150, reads[name]["pixel"][1]]
			with mock.patch.object(register, "load_json", side_effect=lambda target: changed if Path(target) == path else original(target)):
				with self.assertRaises((ValueError, RuntimeError), msg=(page, name)):
					register.measure(ROOT)

	def test_the_note_carries_the_places_of_the_lamps_above_the_board(self) -> None:
		for identifier, item in register.aimed_lamps.places(register.AIMED_SEED, ROOT).items():
			device = self.by_id[identifier.split(".emitter")[0]]
			self.assertIn(item["text"], self.note, identifier)
			self.assertIn(item["text"], device["physical"]["notes"], identifier)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_raw_runs_show_the_timing_the_notes_give(self) -> None:
		def edges(name: str) -> dict[tuple[str, int], list[tuple[float, int]]]:
			found: dict[tuple[str, int], list[tuple[float, int]]] = {}
			for item in load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]:
				if item["event"] in {"solenoid", "switch", "gi"} and not item.get("initial"):
					found.setdefault((item["event"], item["number"]), []).append((item["time_s"], item["state"]))
			return found

		def times(found: dict, kind: str, number: int, state: int = 1) -> list[float]:
			return [moment for moment, value in found.get((kind, number), []) if value == state]

		def after(moments: list[float], start: float) -> float:
			return min((moment for moment in moments if moment >= start), default=math.inf) - start

		def between(low: float, value: float, high: float) -> None:
			self.assertTrue(low < value < high, value)

		shots = edges("hirolcas-shots-gameplay")
		self.assertEqual(8, len(times(shots, "solenoid", 24)))
		for moment in times(shots, "switch", 53):
			between(0, after(times(shots, "solenoid", 8), moment), 0.2)
		first, second = (after(times(shots, "solenoid", 22), moment) for moment in times(shots, "switch", 32))
		between(0, first, 0.4)
		between(2.3, second, 2.6)
		between(0.5, after(times(shots, "solenoid", 22, 0), times(shots, "solenoid", 22)[0]), 0.7)
		between(0.9, after(times(shots, "solenoid", 25, 0), times(shots, "solenoid", 25)[0]), 1.2)
		# The magnet answers the ball that comes in over the spinner, not the one from the left.
		pulls = times(shots, "solenoid", 13)
		self.assertEqual(1, len(pulls))
		self.assertLess(times(shots, "switch", 45)[0], times(shots, "switch", 24)[0])
		between(0, pulls[0] - times(shots, "switch", 24)[0], 0.5)
		between(1.4, after(times(shots, "solenoid", 13, 0), pulls[0]), 1.7)
		between(12, after(times(shots, "solenoid", 23), times(shots, "switch", 25)[0]), 14)
		# The twentieth bumper hit turns the centre diverter and starts the wheel.
		hits = sorted(moment for number in (49, 50, 51) for moment in times(shots, "switch", number))
		between(0, times(shots, "solenoid", 14)[0] - hits[19], 0.5)
		game = edges("hirolcas-slot-machine-multiball")
		rests, off, on = times(game, "switch", 35), times(game, "gi", 0, 0), times(game, "gi", 0, 9)
		for start in (rests[0], rests[2]):
			dark = after(off, start)
			between(1.0, dark, 1.4)
			between(1.7, after(times(game, "solenoid", 5), start), 2.1)
			light = after(on, start + dark) + dark
			lowered = after(times(game, "solenoid", 26), start)
			between(5.4, light, 6.5)
			between(0, lowered - light, 0.4)
			pulled = start + after(times(game, "solenoid", 5), start)
			between(1.3, after(times(game, "solenoid", 5, 0), pulled), 1.7)
		# The ramp takes 3.4 s to the top, and a hit on the bash plate moves nothing while it is there.
		raised = times(game, "solenoid", 26)[0]
		between(3.2, after(times(game, "solenoid", 26, 0), raised), 3.5)
		self.assertGreater(after(times(game, "solenoid", 26), times(game, "switch", 34)[0]), 5)
		# The ball search starts about 10 s after the tilt.
		tilted = edges("hirolcas-flippers-and-tilt")
		dark = times(tilted, "gi", 0, 0)[-1]
		between(9, after(times(tilted, "solenoid", 23), dark), 11)
		search = sorted((moment, number) for number in (*range(1, 26), 33) for moment in times(tilted, "solenoid", number) if moment > dark + 1)
		self.assertEqual([23, 2, 9, 22, 19, 11, 33, 7, 14, 20], [number for _, number in search])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_no_run_moved_an_unused_output(self) -> None:
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
				self.assertFalse({item["number"] for item in events if item["event"] == "solenoid" and item["state"]} & {4, 6, 12, 16, *range(36, 45), 49, 50}, name)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "hirolcas-stacking-opto"
		with tempfile.TemporaryDirectory() as directory:
			target = Path(directory) / evidence_tool.HARNESS_DIRECTORY / name
			shutil.copytree(Path(value) / evidence_tool.HARNESS_DIRECTORY / name, target)
			run, manifest = load(target / "run.json"), load(target / "manifest.json")
			run["scenario"]["sha256"] = "f" * 64
			(target / "run.json").write_text(json.dumps(run), encoding="utf-8")
			for entry in manifest["files"]:
				if entry["path"] == "run.json":
					entry["sha256"] = sha256(target / "run.json")
			(target / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
			with self.assertRaisesRegex(RuntimeError, "scenario|digest"):
				evidence_tool._load_run(Path(directory), name, "hirolcas", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([10, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Ten harness runs of `hirolcas` and one of `hirol210`", self.note)

	def test_scenarios_name_only_this_game_and_evidence_pins_its_runs(self) -> None:
		for path, (game, rom, manifests) in evidence_tool.DOCUMENTS.items():
			document = load(ROOT / path)
			self.assertEqual((curator.RUNTIME_LIBRARY_SHA256, rom), (document["runtime"]["emulator"]["sha256"], document["runtime"]["rom_archive_sha256"]))
			self.assertEqual(set(manifests), {run["name"] for run in document["runtime"]["raw_runs"]})
			for run in document["runtime"]["raw_runs"]:
				scenario = ROOT / run["scenario_path"]
				self.assertEqual((run["scenario_sha256"], game), (sha256(scenario), load(scenario)["game"]), run["name"])
				self.assertNotIn(b"\r", scenario.read_bytes(), run["name"])

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check()

	def test_regeneration_never_replaces_a_changed_definition(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			changed = Path(directory) / "definition.json"
			changed.write_bytes(b"{}\n")
			others = [(Path(directory) / "report.json", b"new\n")]
			with mock.patch.object(curator, "DEFINITION_PATH", changed), mock.patch.object(curator, "artifacts", return_value=((changed, canonical_bytes(self.definition)), *others)):
				with self.assertRaisesRegex(RuntimeError, "Refusing to overwrite"):
					curator.generate()
			self.assertEqual(b"{}\n", changed.read_bytes())
			self.assertFalse(others[0][0].exists())

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_runtime_evidence_matches_the_retained_runs(self) -> None:
		for relative, document in evidence_tool.build_all(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])).items():
			self.assertEqual(canonical_bytes(document), (ROOT / relative).read_bytes(), relative)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") or os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "no retained evidence root is configured")
	def test_the_pictures_and_tables_match_their_pins(self) -> None:
		register.verify_external(ROOT)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
	def test_the_retained_extraction_and_script_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifest(root)
		self.assertEqual(curator.TABLE_SHA256, sha256(root / "stern" / curator.SLUG / curator.TABLE_NAME))
		script = curator.extraction_folder(root) / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, sha256(script))
		lines = script.read_text(encoding="latin-1").splitlines()
		quoted = (curator.EXCERPT_ROOT / "vpx-script-bindings.md").read_text(encoding="utf-8").splitlines()
		numbered = [match.groups() for match in map(re.compile(r"^ *(\d+): (.*)$").match, quoted) if match]
		self.assertGreater(len(numbered), 200)
		for number, text in numbered:
			self.assertEqual(lines[int(number) - 1].rstrip(), text, number)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, curator.CARDS_ORIGINAL_NAME: curator.CARDS_SHA256, "ipdb-4502.html": curator.IPDB_CAPTURE_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}, records)


if __name__ == "__main__":
	unittest.main()

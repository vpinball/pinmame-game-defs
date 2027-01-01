from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_twister as curator  # noqa: E402
import twister_register as register  # noqa: E402
import twister_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

DRIVER_IDS = {"twst_405", "twst_404", "twst_300"}
UNUSED_SWITCHES = {1, 8, 46, 47, 48, 52, 53, 63, 64}
CABINET_SWITCHES = {*range(2, 8), 54, 55, 56}
UNUSED_LAMPS = {7, 8, *range(10, 17), *range(52, 57), *range(73, 81)}
# public address -> bulbs
FLASHERS = {22: 2, 23: 1, 25: 2, 26: 2, 27: 2, 28: 3, 29: 2, 30: 2, 31: 1, 32: 1}
RELAYS, MAGNETS = {5, 6}, {33, 34}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class TwisterTests(unittest.TestCase):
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
		self.assertEqual(("sega.twister.1996", "41", 3976, "GRwbv-MkPP0", 1996), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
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
		self.assertEqual([(0, 128, 32)], [(item["controller_index"], item["width"], item["height"]) for item in self.definition["displays"]])

	def test_availability_follows_the_grids(self) -> None:
		def addresses(group: str, availability: str, limit: int) -> set[int]:
			return {address for address in range(1, limit + 1) if self.device(group, address)["availability"] == availability}
		self.assertEqual(UNUSED_SWITCHES, addresses("input.switch", "unused", 64))
		self.assertEqual({2, 3, 7}, addresses("input.switch", "optional", 64))
		self.assertEqual(UNUSED_LAMPS, addresses("output.lamp", "unused", 80))
		self.assertEqual({8, 24}, addresses("output.solenoid", "optional", 50))
		self.assertEqual({7, 16, 18, 19, 20, 21, *range(35, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({15}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 10, 11, 12, 13, 14}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(set(FLASHERS), {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(MAGNETS, {address for address, kind in kinds.items() if kind == "magnet"})
		self.assertEqual(RELAYS, {address for address, kind in kinds.items() if kind == "relay"})
		self.assertEqual({15, 16, *range(35, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (17, "Q17")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		bulbs = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in FLASHERS}
		self.assertEqual(FLASHERS, bulbs)
		# The bulb table counts 18 #89 bulbs.
		self.assertEqual(18, sum(bulbs.values()))
		self.assertIn("| #89 Bulb | 18 |", (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8"))

	def test_the_lamps_and_the_general_illumination_match_the_bulb_table(self) -> None:
		relay = self.device("output.gi", 0)
		self.assertEqual(39 + 2, len(relay["spatial"]["placements"]))
		self.assertEqual(39 + 2 + 2, relay["physical"]["quantity"])
		parts = [self.device("output.lamp", address)["physical"].get("part_number") for address in range(1, 81)]
		table = (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8")
		self.assertEqual(49, 39 + parts.count("165-5000-44"))
		self.assertIn("| #44 Bulb | 49 |", table)
		# The two spot lamps are the #555 bulbs that the lamp matrix leaves over.
		self.assertEqual(48, 2 + parts.count("165-5002-00"))
		self.assertIn("| #555 Wedge Base Bulb | 48 |", table)
		boards = (curator.EXCERPT_ROOT / "playfield-parts-below.md").read_text(encoding="utf-8")
		on_boards = sum(int(line.rstrip(" |").rsplit("|", 1)[1]) for line in boards.splitlines() if line.startswith("| L"))
		self.assertEqual(parts.count("165-5002-00"), on_boards + 3 + 5)

	def test_only_the_last_driver_publishes_the_game_on_state(self) -> None:
		self.assertEqual({"twst_405"}, {driver["id"] for driver in self.definition["drivers"] if "publishes the game-on state at public 15" in driver["variant_notes"]})
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			observations = load(ROOT / path)["runtime"]["observations"]
			self.assertEqual(game == "twst_405", 15 in observations["solenoid_addresses_seen"], path)
			tilt = next(item for item in observations["named_action_observations"] if item["label"].startswith(f"{game}-flippers-and-tilt ") and "closure 2" in item["label"])
			self.assertEqual(game == "twst_405", 15 in tilt["transitioned_solenoid_addresses"], path)
			self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "twst_405-single-coil-test")
		for step in range(1, 33):
			# The test leaves the two flipper coils alone.
			expected = set() if step in (15, 16) else {step}
			self.assertEqual([expected], [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]
		plain = lambda text: "".join(text.upper().split()).replace("-", "").replace(":", "")
		for address in range(1, 81):
			_, name, wires = readings["twst_405-single-lamp-test"][f"Black ENTER on +: lamp step {address}"]["reading"].split(" / ")
			printed = curator.LAMPS[address][1] if address in curator.LAMPS else "NOT USED"
			self.assertEqual(plain(printed), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for address in range(1, 65):
			_, name, wires = next(item["reading"] for label, item in readings["twst_405-switch-test"].items() if label.startswith(f"switch {address} ")).split(" / ")
			printed = curator.SWITCHES[address][1] if address in curator.SWITCHES else "NOT USED"
			self.assertEqual(plain(curator.SWITCH_TEST_NAMES.get(address, printed)), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for number in range(1, 33):
			name = readings["twst_405-single-coil-test"][f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[1]
			self.assertEqual(plain(curator.runtime_coil_name(number) if number in curator.Q_OUTPUTS else "NOT USED"), plain(name.split(" ", 1)[1]), number)

	def test_the_rom_names_the_wires_of_every_coil(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]["twst_405-single-coil-test"]
		for number in range(1, 33):
			wires = readings[f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[2]
			control = curator.UNUSED_Q.get(number) or curator.Q_OUTPUTS[number][7]
			self.assertEqual(control, wires.split()[1], number)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			steps = self.observations(path, f"{game}-flippers-and-tilt")
			self.assertEqual(({47, 48}, {45, 46}), (steps["left button 84 held"], steps["right button 82 held"]), game)
			for label in ("right end-of-stroke input 81 held", "left end-of-stroke input 83 held", "input 88 held", "left button held after the tilt", "right button held after the tilt"):
				self.assertEqual(set(), steps[label], (game, label))
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "twst_405-shots-gameplay")
		for label, output in (("left turbo bumper", 9), ("bottom turbo bumper", 10), ("right turbo bumper", 11), ("left slingshot", 12), ("right slingshot", 13), ("left orbit switch", 33)):
			self.assertEqual({output}, shots[label] - set(FLASHERS) - RELAYS, label)
		for label in ("right orbit switch", "left orbit switch after the right orbit", "a ball over the diverter magnet", "a ball over the disc magnet"):
			self.assertEqual(set(), shots[label] - set(FLASHERS) - RELAYS, label)
		for labels, flash in ((("target 33", "target 34", "target 35"), 32), (("target 36",), 28), (("target 37", "target 38", "target 39"), 31), (("West stand-up", "Northwest stand-up"), 30), (("North stand-up", "Northeast stand-up"), 25), (("East stand-up", "Southeast stand-up"), 29)):
			for label in labels:
				self.assertEqual({flash} | RELAYS, shots[label], label)
		magnets = self.observations(curator.RUNTIME_EVIDENCE_PATH, "twst_405-magnet-tests")
		self.assertEqual(({6, 34}, {33}), (magnets["Start held: the disc magnet test runs"], magnets["Start held: the diverter magnet test runs"]))
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]["twst_405-magnet-tests"]
		for label, sensed in (
			("disc magnet switch 25 closed", True), ("diverter magnet switch 32 closed in the disc magnet test", False),
			("diverter magnet switch 32 closed", True), ("disc magnet switch 25 closed in the diverter magnet test", False),
		):
			self.assertEqual(sensed, "[filled box]" in readings[label]["reading"], label)

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		moving = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "magnet", "relay"} and item["availability"] == "used"}
		self.assertEqual(moving, set(owners))
		lock = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.ball-lock")
		self.assertEqual([9, 45, 41, 42, 43, 44], [self.by_id[sensor]["binding"]["device"] for sensor in lock["sensors"]])

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual({5, 8, 24}, {address for address in range(1, 51) if self.device("output.solenoid", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in self.devices for item in device["spatial"].get("placements", [])]
		self.assertEqual(183, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		for group, addresses in (
			("input.switch", (10, 11, 12, 13, 14, 15, 16)), ("input.switch", (17, 18, 19)), ("output.lamp", (22, 23, 24)), ("output.lamp", (17, 18, 19, 20, 21)), ("output.lamp", (4, 5)),
			("input.switch", (33, 34, 35, 36, 37, 38, 39)), ("output.lamp", (65, 66, 67, 68, 69, 70, 71)), ("input.switch", (57, 58, 61, 60)), ("input.switch", (26, 27, 28, 29, 30, 31)),
		):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		# The locked balls queue from the up-kicker towards the drop target.
		queue = [self.place("input.switch", address)[1] for address in (45, 41, 42, 43, 44, 9)]
		self.assertEqual(sorted(queue), queue)
		for switch, coil, lamp in ((49, 9, 57), (50, 10, 58), (51, 11, 59)):
			self.assertEqual({self.place("output.solenoid", coil)}, {self.place("output.lamp", lamp), self.place("input.switch", switch)}, switch)
		self.assertLess(self.place("input.switch", 49)[0], self.place("input.switch", 50)[0])
		self.assertLess(self.place("input.switch", 50)[0], self.place("input.switch", 51)[0])
		# The outlane lies outside its return lane and the slingshot inside it, which the drawing's swapped numbers deny.
		self.assertGreater(self.place("input.switch", 60)[0], self.place("input.switch", 61)[0])
		self.assertLess(self.place("input.switch", 62)[0], self.place("input.switch", 61)[0])
		for magnet, sense in ((33, 32), (34, 25)):
			self.assertEqual(self.place("output.solenoid", magnet), self.place("input.switch", sense))
		# The diverter magnet lies behind the top lanes and right of them.
		self.assertGreater(self.place("output.solenoid", 33)[0], self.place("input.switch", 19)[0])
		self.assertLess(self.place("output.solenoid", 33)[1], self.place("input.switch", 19)[1])

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {*report["drawn"], *(name for name, item in report["insets"].items() if "seen" not in item)}
		self.assertEqual({"flash-26-ramp"}, alone)
		say_so = {device["binding"]["device"] for device in self.devices if "it rests on one drawing alone" in device["physical"]["notes"]}
		self.assertEqual({26}, say_so)
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], report["limit"], key)

	def test_the_lamps_above_the_board_keep_their_measured_stability(self) -> None:
		raised = load(curator.SPATIAL_REPORT_PATH)["register"]["raised"]
		self.assertEqual({"l4", "l5", "gi-spot-rear", "gi-spot-front", "flash-29-front"}, set(raised))
		limit = load(ROOT / register.CAMERA_SEED)["limit"]
		for name, item in raised.items():
			self.assertLess(item["mixed"], limit, name)
		self.assertEqual([(raised[name]["x"], raised[name]["y"]) for name in ("l4", "l5")], [self.place("output.lamp", address) for address in (4, 5)])
		self.assertEqual((raised["flash-29-front"]["x"], raised["flash-29-front"]["y"]), self.place("output.solenoid", 29, 1))
		register.check_cameras(ROOT)

	def test_a_moved_read_is_refused(self) -> None:
		"""A misread of a part must not pass the check against the other pages or the table."""
		path = ROOT / register.REGISTER_SEED
		register.measure(ROOT)
		seed = load(path)
		original = register.load_json
		for page in ("board", "top", "under"):
			changed = copy.deepcopy(seed)
			reads = changed["pages"][page]["reads"]
			name = sorted(reads)[0]
			reads[name]["pixel"] = [reads[name]["pixel"][0] + 150, reads[name]["pixel"][1]]
			with mock.patch.object(register, "load_json", side_effect=lambda target: changed if Path(target) == path else original(target)):
				with self.assertRaises((ValueError, RuntimeError), msg=(page, name)):
					register.measure(ROOT)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_raw_runs_show_the_timing_the_notes_give(self) -> None:
		def edges(name: str) -> dict[tuple[str, int], list[tuple[float, int]]]:
			found: dict[tuple[str, int], list[tuple[float, int]]] = {}
			for item in load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]:
				if item["event"] in {"solenoid", "switch"} and not item.get("initial"):
					found.setdefault((item["event"], item["number"]), []).append((item["time_s"], item["state"]))
			return found

		def delays(found: dict, switch: int, coil: int, state: int = 1) -> list[float]:
			"""Delay from every such switch edge to the coil's next rise, infinite without one."""
			rises = [moment for moment, value in found.get(("solenoid", coil), []) if value]
			return [min((rise - start for rise in rises if rise >= start), default=math.inf) for start, value in found["switch", switch] if value == state]

		def between(low: float, value: float, high: float) -> None:
			self.assertTrue(low < value < high, value)

		def spans(found: dict, output: int) -> list[float]:
			changes = found["solenoid", output]
			return [end - start for (start, on), (end, _) in zip(changes, changes[1:]) if on]

		shots = edges("twst_405-shots-gameplay")
		self.assertEqual(8, sum(value for _, value in shots["solenoid", 24]))
		between(0.2, delays(shots, 54, 17)[0], 0.5)
		between(0.2, delays(shots, 15, 1)[0], 0.35)
		between(0, delays(shots, 21, 33)[0], 0.1)
		between(1.9, spans(shots, 33)[0], 2.1)
		self.assertEqual(1, len(spans(shots, 33)))
		for value in spans(shots, 6):
			between(0.25, value, 0.45)
		for value in spans(shots, 5):
			between(0.6, value, 0.9)
		for start, value in shots["solenoid", 6]:
			if value:
				between(0.1, min(moment for moment, on in shots["solenoid", 5] if on and moment > start) - start, 0.25)
		# The disc magnet falls with the first playfield switch of the ball.
		between(0, [moment for moment, value in shots["solenoid", 34] if not value][0] - shots["switch", 18][0][0], 0.1)
		locks = edges("twst_405-locks-and-multiball")
		for switch in (45, 41):
			between(0.2, delays(locks, switch, 3)[0], 0.4)
		self.assertGreater(delays(locks, 42, 3)[0], 20)
		for wait in delays(locks, 16, 2)[1:]:
			between(0.3, wait, 0.5)
		third = [moment for moment, value in locks["switch", 42] if value][0]
		rise, fall = [next(moment for moment, value in locks["solenoid", 34] if value == state and moment > third) for state in (1, 0)]
		first_kick = next(moment for moment, value in locks["solenoid", 14] if value)
		between(1.3, rise - third, 1.7)
		between(1, first_kick - rise, 1.4)
		between(0.8, fall - [moment for moment, value in locks["switch", 25] if value][-1], 1.2)
		kicks = [moment for moment, value in locks["solenoid", 14] if value and moment < fall]
		between(1.3, kicks[1] - kicks[0], 1.6)
		serves = [moment for moment, value in locks["solenoid", 17] if value]
		between(0.5, serves[2] - serves[1], 0.9)
		wrong = edges("twst_405-lock-row-from-the-wrong-end")
		self.assertFalse([moment for moment, value in wrong["solenoid", 34] if value and moment > wrong["switch", 43][0][0]])
		self.assertNotIn(("solenoid", 14), wrong)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_no_run_moved_a_reserved_output(self) -> None:
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
				self.assertFalse({item["number"] for item in events if item["event"] == "solenoid" and item["state"]} & {*range(35, 45), 49, 50}, name)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "twst_405-knocker-test"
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
				evidence_tool._load_run(Path(directory), name, "twst_405", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([10, 1, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Ten harness runs of `twst_405` and one of each other driver", self.note)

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
		self.assertEqual(curator.TABLE_SHA256, sha256(root / "sega" / curator.SLUG / curator.TABLE_NAME))
		script = curator.extraction_folder(root) / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, sha256(script))
		lines = script.read_text(encoding="latin-1").splitlines()
		for address in curator.LAMPS:
			self.assertRegex(lines[curator._lamp_line(address) - 1].lower(), rf"^\s*(nfadel|flash) {address}, l{address}\w*\b", address)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}/ipdb"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, curator.CARDS_ORIGINAL_NAME: curator.CARDS_SHA256, "ipdb-3976.html": curator.IPDB_CAPTURE_SHA256, "ipdb-rulesheet-3976.html": curator.RULE_SHEET_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}.items() - records.items(), set())


if __name__ == "__main__":
	unittest.main()

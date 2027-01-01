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

import curate_the_lost_world as curator  # noqa: E402
import the_lost_world_register as register  # noqa: E402
import the_lost_world_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

DRIVER_IDS = {"jplstw22", "jplstw20"}
UNUSED_SWITCHES = {1, 8, 10, 11, 20, 25, 26, 27, 28, 52, 63, 64}
CABINET_SWITCHES = {*range(2, 8), 53, 54, 55, 56}
UNUSED_LAMPS = {41, 48, 52, 53, 55, *range(57, 81)}
# public address -> bulbs
FLASHERS = {17: 1, 22: 2, 23: 3, 25: 1, 26: 1, 27: 2, 28: 1, 29: 1, 30: 2, 31: 1, 32: 2}
RELAYS, MAGNETS, MOTORS = {19}, {5, 7, 14}, {6, 18}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class TheLostWorldTests(unittest.TestCase):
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
		self.assertEqual(("sega.the-lost-world-jurassic-park.1997", "53", 4136, "G4kBL-MLndo", 1997), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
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
		self.assertEqual({16, *range(33, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({15, 35, 36}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 12, 13, 14, 15, 35}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(set(FLASHERS), {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(MAGNETS, {address for address, kind in kinds.items() if kind == "magnet"})
		self.assertEqual(RELAYS, {address for address, kind in kinds.items() if kind == "relay"})
		self.assertEqual(MOTORS, {address for address, kind in kinds.items() if kind == "motor"})
		self.assertEqual({15, 16, *range(33, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		bulbs = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in FLASHERS}
		self.assertEqual(FLASHERS, bulbs)
		# The bulb table counts 16 #89 bulbs and the one #906 in the egg.
		table = (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8")
		self.assertEqual(16 + 1, sum(bulbs.values()))
		self.assertIn("| #89 Bulb | 16 |", table)
		self.assertIn("| #906 Wedge Base Bulb | 1 |", table)

	def test_the_lamps_and_the_general_illumination_match_the_bulb_table(self) -> None:
		relay = self.device("output.gi", 0)
		self.assertEqual(35, len(relay["spatial"]["placements"]))
		self.assertEqual(35 + 2, relay["physical"]["quantity"])
		parts = [self.device("output.lamp", address)["physical"].get("part_number") for address in range(1, 81)]
		table = (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8")
		self.assertEqual(38, 35 + parts.count("165-5000-44"))
		self.assertIn("| #44 Bulb | 38 |", table)
		# The launch button's bulb in the cabinet is not one of the playfield's.
		self.assertEqual(47, parts.count("165-5002-00") - 1)
		self.assertIn("| #555 Wedge Base Bulb | 47 |", table)

	def test_only_the_last_driver_publishes_the_game_on_state(self) -> None:
		self.assertEqual({"jplstw22"}, {driver["id"] for driver in self.definition["drivers"] if "publishes the game-on state at public 15" in driver["variant_notes"]})
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			observations = load(ROOT / path)["runtime"]["observations"]
			self.assertEqual(game == "jplstw22", 15 in observations["solenoid_addresses_seen"], path)
			tilt = next(item for item in observations["named_action_observations"] if item["label"].startswith(f"{game}-flippers-and-tilt ") and "closure 2" in item["label"])
			self.assertEqual(game == "jplstw22", 15 in tilt["transitioned_solenoid_addresses"], path)
			self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "jplstw22-single-coil-test")
		for step in range(1, 33):
			# Step 18 prints USE SNAGGER TEST and moves nothing; the flipper steps move the remapped addresses.
			expected = {15: {47, 48}, 16: {45, 46}, 18: set()}.get(step, {step})
			self.assertEqual([expected], [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]
		plain = lambda text: "".join(text.upper().split()).replace("-", "").replace(":", "")
		for address in range(1, 81):
			_, name, wires = readings["jplstw22-single-lamp-test"][f"Black ENTER on +: lamp step {address}"]["reading"].split(" / ")
			printed = curator.LAMPS[address][1] if address in curator.LAMPS else "NOT USED"
			self.assertEqual(plain(printed), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for address in range(1, 65):
			_, name, wires = next(item["reading"] for label, item in readings["jplstw22-switch-test"].items() if label.startswith(f"switch {address} ")).split(" / ")
			printed = curator.SWITCHES[address][1] if address in curator.SWITCHES else "NOT USED"
			self.assertEqual(plain(printed.removesuffix(" S-U") if address in (30, 31, 32, 38, 39, 40) else printed), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for number in range(1, 33):
			name = readings["jplstw22-single-coil-test"][f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[1]
			self.assertEqual("USESNAGGERTEST" if number == 18 else plain(curator.Q_OUTPUTS[number][1]), plain(name.split(" ", 1)[1]), number)

	def test_the_rom_names_the_wires_of_every_coil(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]["jplstw22-single-coil-test"]
		for number in range(1, 33):
			wires = readings[f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[2].split()
			_, _, _, _, power, _, _, control, _ = curator.Q_OUTPUTS[number]
			# The two flipper steps show the control wire first.
			self.assertEqual([control, power.split(" / ")[0]] if number in (15, 16) else [power, control], wires, number)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			steps = self.observations(path, f"{game}-flippers-and-tilt")
			self.assertEqual(({47, 48}, {45, 46}), (steps["left button 84 held"], steps["right button 82 held"]), game)
			for label in ("right end-of-stroke input 81 held", "left end-of-stroke input 83 held", "upper flipper input 88 held", "left button held after the tilt", "right button held after the tilt"):
				self.assertEqual(set(), steps[label], (game, label))
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "jplstw22-shots-gameplay")
		for label, active in (
			("left bumper", {6, 9, 23}), ("bottom bumper", {6, 10, 23}), ("right bumper", {6, 11, 23}), ("left slingshot", {6, 12, 31}), ("right slingshot", {6, 13, 26}), ("target 9", {23}),
			("left spinner", {6, 30}), ("right spinner", {6, 27}), ("left orbit", {30}), ("right orbit", {27, 28, 29}), ("inner loop", {30}), ("inner loop gate", {6, 30}),
			("left ramp enter", {6, 22}), ("left ramp exit", {6, 29, 30}), ("right ramp enter", {6, 28, 32}), ("right ramp exit", {6, 27}), ("left return lane", {31}), ("right return lane", {26}),
			*((f"target {number}", {27}) for number in (30, 31, 32)), *((f"target {number}", {30}) for number in (38, 39)), ("target 40", {27, 30}), *((f"target {number}", {32}) for number in (41, 42)), *((f"target {number}", {22}) for number in (43, 44, 45)),
		):
			self.assertEqual(active, shots[label], label)
		knocker = self.observations(curator.RUNTIME_EVIDENCE_PATH, "jplstw22-knocker-test")
		self.assertEqual([{8}, {8}], [knocker[label] for label in ("Black ENTER: FIRE KNOCKER", "Black ENTER: FIRE KNOCKER again")])

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		moving = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "magnet", "relay", "motor"} and item["availability"] == "used"}
		self.assertEqual(moving, set(owners))
		snagger = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.snagger")
		self.assertEqual([14, 18, 19, 7], [self.by_id[actuator]["binding"]["device"] for actuator in snagger["actuators"]])
		self.assertEqual({"position.home": [35], "position.down": [36]}, {item["id"]: [self.by_id[sensor]["binding"]["device"] for sensor in item["sensors"]] for item in snagger["positions"]})

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual({6, 8, 24}, {address for address in range(1, 51) if self.device("output.solenoid", address)["spatial"].get("reason") == "cabinet_or_service"})
		self.assertEqual({56}, {address for address in range(1, 81) if self.device("output.lamp", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in self.devices for item in device["spatial"].get("placements", [])]
		self.assertEqual(166, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		for group, addresses in (
			("input.switch", (12, 13, 14, 15, 16)), ("input.switch", (47, 48)), ("output.lamp", (31, 32)), ("input.switch", (45, 44, 43, 42, 41)), ("output.lamp", (37, 36, 35, 34, 33)),
			("input.switch", (57, 58, 61, 60)), ("output.lamp", (54, 22, 24, 23)), ("output.lamp", (6, 7)),
		):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		for group, addresses in (("input.switch", (40, 39, 38)), ("input.switch", (32, 31, 30)), ("output.lamp", (11, 10, 9)), ("output.lamp", (14, 13, 12)), ("output.lamp", (5, 4, 3, 2, 1, 8))):
			column = [self.place(group, address)[1] for address in addresses]
			self.assertEqual(sorted(column), column, addresses)
		for switch, coil in ((49, 9), (50, 10), (51, 11)):
			self.assertEqual({self.place("output.solenoid", coil)}, {self.place("output.lamp", switch), self.place("input.switch", switch)}, switch)
		self.assertLess(self.place("input.switch", 49)[0], self.place("input.switch", 50)[0])
		self.assertLess(self.place("input.switch", 50)[0], self.place("input.switch", 51)[0])
		for coil in (3, 20):
			self.assertEqual(self.place("input.switch", 29), self.place("output.solenoid", coil))
		# The lowered arm takes the ball from the playfield magnet, which lies in front of the drop target.
		self.assertEqual(self.place("output.solenoid", 14), self.place("output.solenoid", 7))
		self.assertLess(self.place("input.switch", 29)[1], self.place("output.solenoid", 14)[1])
		# The orbit magnet lies behind everything in the rear lane, between the inner loop and the top lanes.
		self.assertLess(self.place("input.switch", 17)[0], self.place("output.solenoid", 5)[0])
		self.assertLess(self.place("output.solenoid", 5)[0], self.place("input.switch", 47)[0])

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {*report["drawn"], *(name for name, item in report["insets"].items() if "seen" not in item)}
		self.assertEqual({"snagger-motor", "snagger-relay", "snagger-home", "snagger-down"}, alone)
		say_so = {device["binding"]["device"] for device in self.devices if "it rests on one drawing alone" in device["physical"]["notes"]}
		self.assertEqual({18, 19, 35, 36}, say_so)
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], report["limit"], key)

	def test_the_parts_above_the_board_keep_their_measured_stability(self) -> None:
		raised = load(curator.SPATIAL_REPORT_PATH)["register"]["raised"]
		self.assertEqual({"gate-37", "spinner-33", "spinner-34"}, set(raised))
		limit = load(ROOT / register.CAMERA_SEED)["limit"]
		for name, item in raised.items():
			self.assertLess(item["mixed"], limit, name)
		for address in (33, 34, 37):
			item = raised[f"{'gate' if address == 37 else 'spinner'}-{address}"]
			self.assertEqual((item["x"], item["y"]), self.place("input.switch", address))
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

		def falls(found: dict, switch: int, output: int) -> list[float]:
			"""Delay from every rise of the switch to the output's next fall."""
			return [min((moment - start for moment, on in found["solenoid", output] if not on and moment >= start), default=math.inf) for start, value in found["switch", switch] if value]

		shots = edges("jplstw22-shots-gameplay")
		self.assertEqual(8, sum(value for _, value in shots["solenoid", 24]))
		between(0.2, delays(shots, 54, 1)[0], 0.5)
		between(0.2, delays(shots, 16, 15)[0], 0.35)
		between(0, delays(shots, 53, 2)[0], 0.15)
		strikes = [moment for moment, value in shots["solenoid", 2] if value]
		between(2.2, strikes[1] - strikes[0], 2.4)
		# Without a lit lock the lanes and the gate move neither magnet nor target.
		self.assertFalse({3, 5, 7, 14, 18, 19, 20} & {number for kind, number in shots if kind == "solenoid"})
		for wait in delays(shots, 46, 4):
			between(2, wait, 9)
		for start, value in shots["switch", 46]:
			if value:
				end = start + 9
				kick = min(moment for moment, on in shots["solenoid", 4] if on and moment > start)
				self.assertIn(sum(1 for moment, on in shots["solenoid", 21] if on and start < moment < min(kick, end)), (1, 3))
		between(1, spans(shots, 21)[-1], 1.3)
		self.assertEqual(7, len(spans(shots, 21)))

		locks = edges("jplstw22-locks-and-multiball")
		for wait in delays(locks, 29, 3)[:3]:
			between(0.4, wait, 0.5)
		for lane in (18, 19):
			between(0, delays(locks, lane, 5)[0], 0.1)
		for value in spans(locks, 5):
			between(0.55, value, 0.65)
		on = lambda output: [moment for moment, value in locks["solenoid", output] if value]
		for turn, hold in enumerate(on(14)):
			between(0.8, delays(locks, 37, 14)[turn], 0.9)
			between(2.9, on(20)[turn] - hold, 3.1)
			between(0.6, on(18)[turn] - on(20)[turn], 0.8)
			for output in (7, 19):
				between(0.1, delays(locks, 36, output)[turn], 0.2)
			between(0.1, falls(locks, 36, 14)[turn], 0.2)
			for output in (18, 19, 7):
				between(0.1, falls(locks, 35, output)[turn], 0.3)
			between(0.1, delays(locks, 35, 3)[turn], 0.3)
			between(1.3, delays(locks, 46, 4)[turn], 1.5)
			# The relay is off while the arm goes down.
			self.assertLess(on(18)[turn], [moment for moment, value in locks["switch", 36] if value][turn])
			self.assertLess([moment for moment, value in locks["switch", 36] if value][turn], on(19)[turn])
		self.assertEqual(2, len(on(14)))
		third = locks["switch", 17][0][0]
		between(0, delays(locks, 17, 5)[0], 0.15)
		between(0.3, min(moment for moment in on(1) if moment > third) - third, 0.5)
		for wait in delays(locks, 16, 2)[1:]:
			between(0.2, wait, 1)
		serves = on(1)
		between(2.7, serves[3] - serves[2], 3.1)

		for game in ("jplstw22", "jplstw20"):
			tilt = edges(f"{game}-flippers-and-tilt")
			warning = tilt["switch", 56][0][0]
			sequence = sorted((moment, number) for (kind, number), changes in tilt.items() if kind == "solenoid" for moment, value in changes if value and warning < moment < warning + 4)
			between(0.5, sequence[0][0] - warning, 0.8)
			self.assertEqual([2, 4, 5, 9, 10, 11, 12, 13, 21], [number for _, number in sequence if number != 20], game)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_no_run_moved_a_reserved_output(self) -> None:
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
				self.assertFalse({item["number"] for item in events if item["event"] == "solenoid" and item["state"]} & {*range(33, 45), 49, 50}, name)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "jplstw22-knocker-test"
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
				evidence_tool._load_run(Path(directory), name, "jplstw22", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([9, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Nine harness runs of `jplstw22` and one of `jplstw20`", self.note)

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
			self.assertRegex(lines[curator._lamp_line(address) - 1].lower(), rf"^\s*nfadel {address}, light{address}a?\b", address)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}/ipdb"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, curator.CARDS_ORIGINAL_NAME: curator.CARDS_SHA256, "ipdb-4136.html": curator.IPDB_CAPTURE_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}.items() - records.items(), set())


if __name__ == "__main__":
	unittest.main()

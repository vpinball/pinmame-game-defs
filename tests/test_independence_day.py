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

import curate_independence_day as curator  # noqa: E402
import independence_day_register as register  # noqa: E402
import independence_day_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

DRIVER_IDS = {"id4", "id4f", "id4_201", "id4_201f"}
UNUSED_SWITCHES = {1, 8, 10, 17, 26, 63, 64}
CABINET_SWITCHES = {*range(2, 8), 53, 54, 55, 56}
UNUSED_LAMPS = {40, *range(66, 81)}
# public address -> bulbs, of which one each of 28 and 29 is a #906 under the ship
FLASHERS = {6: 2, 7: 2, 23: 1, 25: 1, 26: 1, 27: 1, 28: 2, 29: 3, 30: 1, 31: 1, 32: 1}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class IndependenceDayTests(unittest.TestCase):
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
		self.assertEqual(("sega.independence-day.1996", "45", 3878, "G4doQ-MKNN9", 1996), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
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
		self.assertEqual({4, 5, 16, 18, 21, 22, 33, *range(35, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({15, 42}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 11, 12, 13, 14}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(set(FLASHERS), {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual({34}, {address for address, kind in kinds.items() if kind == "servo"})
		self.assertEqual({15, 16, 33, *range(35, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (14, "Q14"), (17, "Q17")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		bulbs = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in FLASHERS}
		self.assertEqual(FLASHERS, bulbs)
		# The bulb table counts 14 #89 bulbs and the two #906 under the ship.
		self.assertEqual(14 + 2, sum(bulbs.values()))
		table = (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8")
		self.assertIn("| #89 Bulb | 14 |", table)
		self.assertIn("| #906 Wedge Base Bulb | 2 |", table)

	def test_the_sockets_of_the_general_illumination_match_the_bulb_table(self) -> None:
		relay = self.device("output.gi", 0)
		self.assertEqual(38, len(relay["spatial"]["placements"]))
		self.assertEqual(40, relay["physical"]["quantity"])
		miniature = {address for address in range(1, 81) if self.device("output.lamp", address)["physical"].get("part_number") == "165-5000-44"}
		# The launch button's lamp is in the cabinet and not on the playfield's list.
		self.assertEqual(60, 38 + len(miniature - {64}))
		self.assertIn("| #44 Bulb | 60 |", (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8"))

	def test_every_driver_publishes_the_game_on_state(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"] if "publishes the game-on state at public 15" in driver["variant_notes"]})
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			observations = load(ROOT / path)["runtime"]["observations"]
			self.assertIn(15, observations["solenoid_addresses_seen"], path)
			tilt = next(item for item in observations["named_action_observations"] if item["label"].startswith(f"{game}-flippers-and-tilt ") and "closure 2" in item["label"])
			self.assertIn(15, tilt["transitioned_solenoid_addresses"])
			self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "id4-single-coil-test")
		for step in range(1, 33):
			# The ROM pulses 21 in the step of the unused 5 and nothing in the step of the optional coin meter.
			expected = {5: {21}, 15: {47, 48}, 16: {45, 46}, 24: set()}.get(step, {step})
			self.assertEqual([expected], [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]
		plain = lambda text: "".join(text.upper().split()).replace("-", "").replace(":", "")
		for address in range(1, 81):
			_, name, wires = readings["id4-single-lamp-test"][f"Black ENTER on +: lamp step {address}"]["reading"].split(" / ")
			printed = curator.LAMPS[address][1] if address in curator.LAMPS else "NOT USED"
			self.assertEqual(plain(curator.LAMP_TEST_NAMES.get(address, printed)), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for address in range(1, 65):
			_, name, wires = next(item["reading"] for label, item in readings["id4-switch-test"].items() if label.startswith(f"switch {address} ")).split(" / ")
			printed = curator.SWITCHES[address][1] if address in curator.SWITCHES else "NOT USED"
			self.assertEqual(plain(curator.SWITCH_TEST_NAMES.get(address, printed)), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for number in range(1, 33):
			name = readings["id4-single-coil-test"][f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[1]
			self.assertEqual(plain(curator.runtime_coil_name(number) if number in curator.Q_OUTPUTS else "NOT USED"), plain(name.split(" ", 1)[1]), number)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			steps = self.observations(path, f"{game}-flippers-and-tilt")
			self.assertEqual(({47, 48}, {45, 46}, {14}), (steps["left button 84 held"], steps["right button 82 held"], steps["upper flipper input 88 held"]), game)
			for label in ("right end-of-stroke input 81 held", "left end-of-stroke input 83 held", "right button held after the tilt", "upper flipper input held after the tilt"):
				self.assertEqual(set(), steps[label], (game, label))
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "id4-shots-gameplay")
		for label, output in (
			("left turbo bumper", 9), ("bottom turbo bumper", 10), ("right turbo bumper", 11), ("left slingshot", 12), ("right slingshot", 13),
			("lit right orbit: bottom right switch", 19), ("lit left orbit: bottom left switch", 20), ("mini-loop", 20),
		):
			self.assertEqual({output}, shots[label] - set(FLASHERS), label)
		for label in ("unlit right orbit: bottom switch", "unlit right orbit: top switch", "unlit left orbit: bottom switch", "unlit left orbit: top switch"):
			self.assertEqual(set(), shots[label] - set(FLASHERS), label)
		servo = self.observations(curator.RUNTIME_EVIDENCE_PATH, "id4-head-servo-test")
		self.assertEqual([True, False, True], [34 in servo[f"Black ENTER on RUN: the head {moves}"] for moves in ("opens", "closes", "opens again")])

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		moving = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "servo"} and item["availability"] == "used"}
		self.assertEqual(moving, set(owners))
		head = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.alien-head")
		self.assertEqual([set(), {52}], [{self.by_id[sensor]["binding"]["device"] for sensor in position["sensors"]} for position in head["positions"]])

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual({64}, {address for address in range(1, 81) if self.device("output.lamp", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in self.devices for item in device["spatial"].get("placements", [])]
		self.assertEqual(183, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		for group, addresses in (("input.switch", (11, 12, 13, 14, 15, 16)), ("input.switch", (30, 31, 32)), ("output.lamp", (52, 53, 54)), ("output.lamp", (55, 59, 60, 56, 61, 63)), ("output.lamp", (1, 2, 3, 4, 5)), ("input.switch", (27, 28, 29))):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		for group, addresses in (("input.switch", (33, 34, 47)), ("output.lamp", (19, 18, 17)), ("input.switch", (43, 46)), ("input.switch", (38, 37)), ("input.switch", (39, 40))):
			column = [self.place(group, address)[1] for address in addresses]
			self.assertEqual(sorted(column), column, addresses)
		for switch, coil, lamp in ((49, 9, 49), (50, 10, 50), (51, 11, 51)):
			self.assertEqual({self.place("output.solenoid", coil)}, {self.place("output.lamp", lamp), self.place("input.switch", switch)}, switch)
		# Each side ramp ends at the other side of the board.
		self.assertLess(self.place("input.switch", 18)[0], self.place("input.switch", 19)[0])
		self.assertGreater(self.place("input.switch", 22)[0], self.place("input.switch", 23)[0])
		# So do the domes of their flash lamps: 7 on the right ramp at the left, 31 on the left ramp at the right.
		self.assertLess(self.place("output.solenoid", 7, 1)[0], 0.3)
		self.assertGreater(self.place("output.solenoid", 31)[0], 0.7)
		# The ball from the head runs over 43 or 46 and then 41 to the up-kicker at the right.
		path = [self.place("input.switch", address)[0] for address in (43, 41, 44)]
		self.assertEqual(sorted(path), path)
		# The beam 42 crosses in front of the head, and the lamp of the eyes stands inside it.
		self.assertGreater(self.place("input.switch", 42)[1], self.place("output.solenoid", 34)[1])
		self.assertLess(math.dist(self.place("output.lamp", 57), self.place("output.solenoid", 34)), 0.03)

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {*report["drawn"], *(name for name, item in report["insets"].items() if "seen" not in item)}
		self.assertEqual({"switch-43", "switch-46", "switch-52", "flash-28-ship", "flash-29-ship"}, alone)
		say_so = {device["binding"]["device"] for device in self.devices if "it rests on one drawing alone" in device["physical"]["notes"]}
		self.assertEqual({43, 46, 52, 28, 29}, say_so)
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], 0.0135, key)

	def test_the_lamp_in_the_head_keeps_its_measured_stability(self) -> None:
		eyes = load(curator.SPATIAL_REPORT_PATH)["register"]["raised"]["eyes"]
		self.assertEqual((eyes["x"], eyes["y"]), self.place("output.lamp", 57))
		self.assertLess(eyes["mixed"], load(ROOT / register.CAMERA_SEED)["limit"])
		register.check_cameras(ROOT)

	def test_a_moved_read_is_refused(self) -> None:
		"""A misread of a part must not pass the check against the other pages or the table."""
		path = ROOT / register.REGISTER_SEED
		register.measure(ROOT)
		seed = load(path)
		original = register.load_json
		for page in ("board", "top", "under-a"):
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

		shots = edges("id4-shots-gameplay")
		self.assertEqual(8, sum(value for _, value in shots["solenoid", 24]))
		between(0.5, delays(shots, 54, 17)[0], 0.7)
		between(0.2, delays(shots, 15, 1)[0], 0.35)
		between(0, delays(shots, 53, 2)[0], 0.1)
		# The third pass of each orbit switch follows its lit return lane; the unlit pass before it moves no gate.
		right, left = delays(shots, 40, 19), delays(shots, 37, 20)
		between(0, right[1], 0.1)
		between(0, left[2], 0.1)
		self.assertGreater(right[0], 2)
		self.assertGreater(left[0], 2)
		between(0, delays(shots, 9, 20)[0], 0.1)
		game_on = [moment for moment, value in shots["solenoid", 15] if not value]
		between(2, game_on[-1] - [moment for moment, value in shots["switch", 11] if value][-1], 3.5)
		locks = edges("id4-locks-and-multiball")
		opens = delays(locks, 42, 34)
		for index in (0, 2, 4):
			between(0, opens[index], 0.1)
		closes = [moment for moment, value in locks["solenoid", 34] if not value]
		on_kicker = [moment for moment, value in locks["switch", 44] if value]
		self.assertEqual(2, len(closes))
		for moment, start in zip(closes, on_kicker):
			between(0, moment - start, 0.15)
		waits = delays(locks, 44, 3)
		self.assertEqual(4, len(waits))
		for wait, (low, high) in zip(waits, ((4, 4.6), (4, 4.6), (11, 12.5), (0.9, 1.3))):
			between(low, wait, high)
		for wait in delays(locks, 16, 2)[1:]:
			between(0.3, wait, 0.7)
		empty = [moment for moment, value in edges("id4-serve-without-a-ball")["solenoid", 17] if value]
		self.assertGreaterEqual(len(empty), 5)
		between(0.5, empty[1] - empty[0], 0.9)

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
		name = "id4-head-servo-test"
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
				evidence_tool._load_run(Path(directory), name, "id4", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([9, 1, 1, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Nine harness runs of `id4` and one of each other driver", self.note)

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
			dark = "'" if address in curator.DARK_IN_TABLE else ""
			self.assertRegex(lines[curator._lamp_line(address) - 1], rf"^{dark}NFadeL {address}, Light{address}\b", address)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}/ipdb"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, curator.CARDS_ORIGINAL_NAME: curator.CARDS_SHA256, "ipdb-3878.html": curator.IPDB_CAPTURE_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}.items() - records.items(), set())


if __name__ == "__main__":
	unittest.main()

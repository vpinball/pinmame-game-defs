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

import curate_the_x_files as curator  # noqa: E402
import the_x_files_register as register  # noqa: E402
import the_x_files_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

DRIVER_IDS = {"xfiles", "xfilesf", "xfiles2", "xfiles20", "xfiles304"}
UNUSED_SWITCHES = {1, 8, 9, 10, 11, 23, 24, 32, 34, 36, 52, 63, 64}
CABINET_SWITCHES = {*range(2, 8), 53, 54, 55, 56}
UNUSED_LAMPS = {67, 69, 70, 72, *range(75, 81)}
FLASHERS = {22, 23, *range(25, 33)}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class TheXFilesTests(unittest.TestCase):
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
		self.assertEqual(("sega.the-x-files.1997", "46", 4137, "G4jPq-MQdlK", 1997), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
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
		self.assertEqual({4, 5, 6, 7, 16, 20, *range(33, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({15, 43, 44, 45, 46, 47}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 12, 13, 14, 15, 43}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(FLASHERS, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(({21}, {14}), tuple({address for address, kind in kinds.items() if kind == name} for name in ("motor", "magnet")))
		self.assertEqual({15, 16, *range(33, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (17, "Q17")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		bulbs = {address: len(self.device("output.solenoid", address)["spatial"]["placements"]) for address in FLASHERS}
		self.assertEqual({address: 2 if address in {22, 26, 27, 28} else 1 for address in FLASHERS}, bulbs)
		# The parts list counts 13 #89 bulbs; the one behind the trap door is a #906.
		self.assertEqual(13, sum(count for address, count in bulbs.items() if address != 23))

	def test_the_sockets_of_the_general_illumination_match_the_bulb_table(self) -> None:
		relay = self.device("output.gi", 0)
		self.assertEqual(49, len(relay["spatial"]["placements"]))
		self.assertEqual(51, relay["physical"]["quantity"])
		miniature = {address for address in range(1, 81) if self.device("output.lamp", address)["physical"].get("part_number") == "165-5000-44"}
		self.assertEqual({39, 40, 47}, miniature)
		self.assertEqual(52, 49 + len(miniature))
		self.assertIn("| A | #44 Bulb | 52 |", (curator.EXCERPT_ROOT / "bulbs-and-sockets.md").read_text(encoding="utf-8"))

	def test_every_driver_publishes_the_game_on_state(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"] if "publishes the game-on state at public 15" in driver["variant_notes"]})
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			observations = load(ROOT / path)["runtime"]["observations"]
			self.assertIn(15, observations["solenoid_addresses_seen"], path)
			tilt = next(item for item in observations["named_action_observations"] if item["label"].startswith(f"{game}-flippers-and-tilt ") and "closure 2" in item["label"])
			self.assertIn(15, tilt["transitioned_solenoid_addresses"])
			self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "xfiles-single-coil-test")
		for step in range(1, 33):
			expected = {15: {47, 48}, 16: {45, 46}}.get(step, {step})
			self.assertEqual([expected], [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]
		plain = lambda text: "".join(text.upper().split()).replace("-", "").replace(":", "")
		for address in range(1, 81):
			_, name, wires = readings["xfiles-single-lamp-test"][f"Black ENTER on +: lamp step {address}"]["reading"].split(" / ")
			printed = curator.LAMPS[address][1] if address in curator.LAMPS else "NOT USED"
			self.assertEqual(plain(curator.LAMP_TEST_NAMES.get(address, printed)), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for address in range(1, 65):
			_, name, wires = next(item["reading"] for label, item in readings["xfiles-switch-test"].items() if label.startswith(f"switch {address} ")).split(" / ")
			printed = curator.SWITCHES[address][1] if address in curator.SWITCHES else "NOT USED"
			self.assertEqual(plain(printed).removesuffix("(ONCOINDOOR)"), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		for number in range(1, 33):
			name = readings["xfiles-single-coil-test"][f"Black ENTER on RUN: coil step {number} fired"]["reading"].split(" / ")[1]
			self.assertEqual(plain(curator.runtime_coil_name(number) if number in curator.Q_OUTPUTS else "NOT USED"), plain(name.split(" ", 1)[1]), number)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, (game, _, _) in evidence_tool.DOCUMENTS.items():
			steps = self.observations(path, f"{game}-flippers-and-tilt")
			self.assertEqual(({47, 48}, {45, 46}), (steps["left input 84 held"], steps["right input 82 held"]), game)
			for label in ("unused upper right input 88 held", "right end-of-stroke input 81 held", "left end-of-stroke input 83 held", "left button held after the tilt"):
				self.assertEqual(set(), steps[label], (game, label))
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "xfiles-shots-gameplay")
		for label, output in (("top turbo bumper", 9), ("bottom turbo bumper", 10), ("right turbo bumper", 11), ("left slingshot", 12), ("right slingshot", 13), ("left orbit enters", 19), ("right orbit enters", 19), ("left ramp exit", 18), ("right ramp exit", 17)):
			self.assertEqual({output}, shots[label] - FLASHERS, label)
		for label in ("right orbit leaves", "left orbit leaves"):
			self.assertEqual(set(), shots[label], label)

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		moving = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "motor", "magnet"} and item["availability"] == "used"}
		self.assertEqual(moving, set(owners))
		cabinet = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.file-cabinet")
		self.assertEqual([{43}, {44}, {45}], [{self.by_id[sensor]["binding"]["device"] for sensor in position["sensors"]} for position in cabinet["positions"]])

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual({65}, {address for address in range(1, 81) if self.device("output.lamp", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in self.devices for item in device["spatial"].get("placements", [])]
		self.assertEqual(192, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		for group, addresses in (("input.switch", (12, 13, 14, 15, 16)), ("input.switch", (29, 30, 31)), ("output.lamp", (49, 50, 51)), ("output.lamp", tuple(range(57, 64))), ("output.lamp", (41, 42, 43)), ("output.lamp", (66, 68, 73, 74))):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		for group, addresses in (("input.switch", (19, 18, 17)), ("input.switch", (22, 21, 20))):
			column = [self.place(group, address)[1] for address in addresses]
			self.assertEqual(sorted(column), column, addresses)
		for switch, coil, lamp in ((49, 9, 52), (50, 10, 53), (51, 11, 54)):
			self.assertEqual({self.place("output.solenoid", coil)}, {self.place("output.lamp", lamp), self.place("input.switch", switch)}, switch)
		# The bottom bumper stands at the left, the right one beside the left ramp.
		self.assertLess(self.place("input.switch", 50)[0], self.place("input.switch", 51)[0])
		# Every ball path below the board runs towards the up-kicker at the right edge.
		self.assertLess(self.place("input.switch", 41)[0], self.place("input.switch", 48)[0])
		self.assertLess(self.place("input.switch", 42)[0], self.place("input.switch", 48)[0])

	def test_the_under_trough_switches_keep_the_numbers_of_the_matrix(self) -> None:
		"""The assembly pages swap the harness names of 41 and 42; matrix, location map and ROM agree with each other."""
		door, cabinet = self.place("output.solenoid", 17), self.place("output.solenoid", 21)
		self.assertLess(math.dist(self.place("input.switch", 42), door), 0.07)
		self.assertGreater(math.dist(self.place("input.switch", 41), door), 0.1)
		self.assertLess(math.dist(self.place("input.switch", 41), cabinet), 0.32)
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "xfiles-cabinet-multiball")
		self.assertIn(21, shots["ball passes the top under-trough switch"])

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {name for name, item in report["insets"].items() if "seen" not in item}
		self.assertEqual({"switch-39", "coil-18"}, alone)
		for device in (self.device("input.switch", 39), self.device("output.solenoid", 18)):
			self.assertIn("it rests on one drawing alone", device["physical"]["notes"], device["id"])
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], 0.026 if key.startswith("flippers") else 0.0125, key)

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
			device = self.by_id[identifier.removesuffix(".emitter")]
			self.assertIn(item["text"], self.note, identifier)
			self.assertIn(item["text"], device["physical"]["notes"], identifier)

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

		shots = edges("xfiles-shots-gameplay")
		self.assertEqual(8, sum(value for _, value in shots["solenoid", 24]))
		between(0, delays(shots, 53, 2)[0], 0.2)
		between(0, delays(shots, 33, 19)[0], 0.1)
		between(0, delays(shots, 35, 19)[1], 0.1)
		between(0, delays(shots, 26, 18)[0], 0.1)
		between(0, delays(shots, 28, 17)[0], 0.2)
		dropped = next(moment for moment, value in shots["solenoid", 17] if not value)
		between(0, dropped - next(moment for moment, value in shots["switch", 42] if value), 0.2)
		waits = delays(shots, 48, 3)
		between(5, waits[0], 6)
		between(0.7, waits[1], 0.9)
		diverter = shots["solenoid", 18]
		between(1.1, diverter[1][0] - diverter[0][0], 1.2)
		cabinet = edges("xfiles-cabinet-multiball")
		starts = delays(cabinet, 47, 21)
		for delay in starts[:2]:
			between(0, delay, 0.2)
		between(0, delays(cabinet, 41, 21)[0], 0.25)
		# The motor stops right after 44 on the way down, after 45 and after 43, and runs past 44 on the way up.
		stops = [moment for moment, value in cabinet["solenoid", 21] if not value]
		middle, bottom, top = ([moment for moment, value in cabinet["switch", number] if value] for number in (44, 45, 43))
		for stop, sensor in zip(stops, (middle[0], bottom[0], top[-1])):
			between(0, stop - sensor, 0.2)
		self.assertEqual(3, len(stops))
		self.assertTrue(bottom[0] < middle[1] < top[-1])
		between(8, delays(cabinet, 48, 3)[0], 9)
		magnet = delays(cabinet, 47, 14)
		self.assertEqual([True, False, True], [delay < 0.15 for delay in magnet[-3:]])
		self.assertTrue(all(delay > 5 for delay in magnet[:3]))
		for delay in delays(cabinet, 16, 2)[-2:]:
			between(0.6, delay, 1)
		home = edges("xfiles-cabinet-home")
		stop = next(moment for moment, value in home["solenoid", 21] if not value)
		self.assertGreater(stop, next(moment for moment, value in home["switch", 44] if value))
		between(0, stop - next(moment for moment, value in home["switch", 43] if value), 0.2)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_no_run_moved_an_expansion_output(self) -> None:
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
				self.assertFalse({item["number"] for item in events if item["event"] == "solenoid" and item["state"]} & {*range(33, 45), 49, 50}, name)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "xfiles-stacking-opto"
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
				evidence_tool._load_run(Path(directory), name, "xfiles", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([9, 1, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Nine harness runs of `xfiles` and one each of `xfiles2` and `xfiles20`", self.note)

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
			self.assertRegex(lines[curator._lamp_line(address) - 1], rf"(?i)^\s*L{address}\.State = Controller\.Lamp\({address}\)", address)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, curator.CARDS_ORIGINAL_NAME: curator.CARDS_SHA256, "ipdb-4137.html": curator.IPDB_CAPTURE_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}, records)


if __name__ == "__main__":
	unittest.main()

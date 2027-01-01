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

import curate_rollercoaster_tycoon as curator  # noqa: E402
import rollercoaster_tycoon_register as register  # noqa: E402
import rollercoaster_tycoon_runtime_evidence as evidence_tool  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

LANGUAGES = ("", "f", "g", "i", "l")
DRIVER_IDS = {f"{version}{language}" for version in ("rctycn", "rct701", "rct600", "rct400") for language in LANGUAGES} - {"rct600g"}
UNUSED_SWITCHES = {9, 10, 41, 55, 63, 64}
CABINET_SWITCHES = {*range(1, 9), 53, 54, 56}
FLASHERS = {21, 22, 23, 27, 29, 30, 31, 32}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class RollerCoasterTycoonTests(unittest.TestCase):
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
		self.assertEqual(
			("stern.rollercoaster-tycoon.2002", "78", 4536, "Grybw-M5R0n", 2002),
			(machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]),
		)
		self.assertEqual(19, len(DRIVER_IDS))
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
		self.assertEqual([(0, 128, 32), (1, 21, 5)], [(item["controller_index"], item["width"], item["height"]) for item in self.definition["displays"]])

	def test_availability_follows_the_grids(self) -> None:
		def addresses(group: str, availability: str, limit: int) -> set[int]:
			return {address for address in range(1, limit + 1) if self.device(group, address)["availability"] == availability}
		self.assertEqual(UNUSED_SWITCHES, addresses("input.switch", "unused", 64))
		self.assertEqual({1, 2, 3, 7, 8, 53}, addresses("input.switch", "optional", 64))
		self.assertEqual({80}, addresses("output.lamp", "optional", 80))
		self.assertEqual(79, len(addresses("output.lamp", "used", 80)))
		self.assertEqual({24, 33, 34, 35}, addresses("output.solenoid", "optional", 50))
		self.assertEqual({16, *range(36, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({14, 15, 20, 38}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 11, 12, 13, 14, 36}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual(FLASHERS, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual({15, 16, *range(36, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (13, "Q13"), (14, "Q14"), (33, "Q1"), (34, "Q2"), (35, "Q3")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		self.assertEqual({78}, {address for address in range(1, 80) if address != 64 and len(self.device("output.lamp", address)["spatial"]["placements"]) == 2})
		self.assertEqual(26, len(self.device("output.gi", 0)["spatial"]["placements"]))

	def test_only_the_702_drivers_publish_the_game_on_state(self) -> None:
		named = {driver["id"] for driver in self.definition["drivers"] if "publishes the game-on state at public 15" in driver["variant_notes"]}
		self.assertEqual({f"rctycn{language}" for language in LANGUAGES}, named)
		documents = {path: load(ROOT / path)["runtime"]["observations"] for path in (curator.RUNTIME_EVIDENCE_PATH, curator.RUNTIME_400_PATH)}
		self.assertIn(15, documents[curator.RUNTIME_EVIDENCE_PATH]["solenoid_addresses_seen"])
		self.assertNotIn(15, documents[curator.RUNTIME_400_PATH]["solenoid_addresses_seen"])
		tilt = next(item for item in documents[curator.RUNTIME_EVIDENCE_PATH]["named_action_observations"] if item["label"].startswith("rctycn-flippers-and-tilt ") and "plumb bob tilt 2" in item["label"])
		self.assertIn(15, tilt["transitioned_solenoid_addresses"])
		self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "rctycn-single-coil-test")
		for step in range(1, 33):
			expected = {15: {47, 48}, 16: {45, 46}}.get(step, {step})
			fired = [active - {33, 34, 35} for label, active in steps.items() if label.endswith(f"coil step {step} fired")]
			self.assertEqual([expected], fired, step)
		for step in (33, 34, 35):
			self.assertEqual([set()], [active - {33, 34, 35} for label, active in steps.items() if label.endswith(f"coil step {step} fired")], step)

	def test_the_service_tests_show_the_printed_names_and_wires(self) -> None:
		readings = load(evidence_tool.FRAME_READINGS_PATH)["runs"]
		plain = lambda text: "".join(text.upper().split()).replace("RAMPDIVERTER", "DIVERTER")
		lamps = {label: item["reading"] for label, item in readings["rctycn-single-lamp-test"].items()}
		for address, (_, printed) in curator.LAMPS.items():
			_, name, wires = lamps[f"Black ENTER on +: lamp step {address}"].split(" / ")
			self.assertEqual(plain(printed.replace("_", " ").replace('"', "")), plain(name), address)
			wiring = self.device("output.lamp", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)
		switches = {label: item["reading"] for label, item in readings["rctycn-switch-test"].items()}
		for address, (_, printed, *_) in curator.SWITCHES.items():
			_, name, wires = switches[f"switch {address} {'opened' if address in (20, 36) else 'closed in the Switch Test'}"].split(" / ")
			self.assertEqual(plain(printed).replace("LEFTBUTTON", "LTBUTTON").replace("RIGHTBUTTON", "RTBUTTON"), plain(name), address)
			wiring = self.device("input.switch", address)["wiring"]
			self.assertEqual(f"{wiring['drive_wire']} {wiring['return_wire']} #{address:02d}", wires, address)

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		for path, run in ((curator.RUNTIME_EVIDENCE_PATH, "rctycn-flippers-and-tilt"), (curator.RUNTIME_400_PATH, "rct400-flippers-and-tilt")):
			flippers = self.observations(path, run)
			buttons = {contact: next(active for label, active in flippers.items() if f"(public {contact})" in label) for contact in (84, 82, 88, 1, 8)}
			self.assertEqual({13, 47, 48}, buttons[84] - {15, 34}, run)
			self.assertEqual({45, 46}, buttons[82] - {15, 34}, run)
			self.assertEqual({14}, buttons[88] - {15, 34}, run)
			for button in (1, 8):
				self.assertFalse(buttons[button] - {15, 33, 34, 35} - FLASHERS, button)
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "rctycn-shots-gameplay")
		for label, output in (("left bumper (public 49)", 9), ("right bumper (public 50)", 10), ("bottom bumper (public 51)", 11), ("left slingshot (public 59)", 17), ("right slingshot (public 62)", 18), ("dummy left target (public 28)", 28), ("dummy right target (public 29)", 28)):
			self.assertEqual({output}, shots[label] - FLASHERS - {15, 20, 34, *({28} - {output})}, label)

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		coils = {item["id"] for item in self.definition["outputs"] if item["kind"] == "coil" and item["binding"]["device"] != 24}
		sign = {self.device("output.solenoid", number)["id"] for number in (29, 30, 31)}
		self.assertEqual(coils | sign, set(owners))
		ghost = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.ghost-gate")
		self.assertEqual([set(), {36}], [{self.by_id[sensor]["binding"]["device"] for sensor in position["sensors"]} for position in ghost["positions"]])

	def test_the_bank_trip_drops_the_middle_target_alone(self) -> None:
		self.assertIn("drops that one alone", next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.drop-target-bank")["behavior"])
		for path in sorted((ROOT / evidence_tool.SCENARIO_DIRECTORY).glob("rct*.json")):
			follows = [action["switch"] for action, previous in zip(load(path)["actions"][1:], load(path)["actions"]) if action["type"] == "set_switch" and "three-bank trip" in previous.get("label", "")]
			self.assertLessEqual(set(follows), {31}, path.name)

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)
		self.assertEqual({64, 80}, {address for address in range(1, 81) if self.device("output.lamp", address)["spatial"].get("reason") == "cabinet_or_service"})

	def test_placements(self) -> None:
		placements = [item for device in self.devices + self.definition["displays"] for item in device["spatial"].get("placements", [])]
		self.assertEqual(191, len(placements))
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in placements})
		panel = [self.place("output.lamp", address) for address in (*range(65, 70), *range(73, 78))]
		self.assertEqual(sorted(panel), panel)
		# The first locked ball rests at the front of the lane, the next one behind it.
		self.assertLess(self.place("input.switch", 42)[1], self.place("input.switch", 43)[1])
		self.assertLess(self.place("input.switch", 43)[1], self.place("output.solenoid", 3)[1])
		for group, addresses in (("output.solenoid", (31, 30, 29)), ("input.switch", (30, 31, 32)), ("input.switch", (25, 26, 27)), ("output.lamp", (70, 71, 72))):
			row = [self.place(group, address)[0] for address in addresses]
			self.assertEqual(sorted(row), row, addresses)
		for switch, coil, lamp in ((49, 9, 57), (50, 10, 58), (51, 11, 59)):
			self.assertLess(math.dist(self.place("output.solenoid", coil), self.place("output.lamp", lamp)), 0.03, lamp)
			self.assertLess(math.dist(self.place("output.solenoid", coil), self.place("input.switch", switch)), 0.1, switch)
		self.assertLess(math.dist(self.place("output.solenoid", 27), self.place("output.lamp", 79)), 0.06)

	def test_parts_on_one_drawing_say_so(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)["register"]
		alone = {name for name, item in report["drawn"].items() if "object" not in item}
		self.assertEqual({"ghost-latch-switch", "ghost-latch-coil", "wheel-opto", "left-eos", "right-eos", "aux-1", "aux-2", "aux-3", "dummy-coil", "flash-27"}, alone)
		devices = [self.device("input.switch", address) for address in (20, 36, 81, 83)] + [self.device("output.solenoid", address) for address in (19, 27, 28, 33, 34, 35)]
		for device in devices:
			self.assertIn(register.ONE_DRAWING, device["physical"]["notes"], device["id"])
		for key, page in report["pages"].items():
			if "leave_one_out_max" in page:
				self.assertLess(page["leave_one_out_max"], 0.01, key)

	def test_a_moved_read_is_refused(self) -> None:
		"""A misread of any part must not pass the check against the other page or the table."""
		seed, objects = load(ROOT / register.REGISTER_SEED), register.table_objects(load(ROOT / register.SPATIAL_SEED))
		checked = [name for name, item in seed["drawn"].items() if "object" in item]
		self.assertTrue(checked)
		register.drawn(seed, objects)
		changed = copy.deepcopy(seed)
		item = changed["drawn"][checked[0]]
		read = changed["pages"][item["page"]]["reads"][item["read"]]
		read["pixel"] = [read["pixel"][0] + 60, read["pixel"][1]]
		with self.assertRaises((ValueError, RuntimeError)):
			register.drawn(changed, objects)

	def test_display_one_is_announced_but_never_delivered(self) -> None:
		display = self.definition["displays"][1]
		self.assertEqual(("playfield", 1), (display["physical_location"], len(display["spatial"]["placements"])))
		self.assertIn("LibPinMAME announces display 1 but delivered no frame for it", self.note)
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			return
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				run = load(Path(root) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")
				self.assertEqual({0, 1}, {event["index"] for event in run["events"] if event["event"] == "display_available"}, name)
				self.assertEqual({"0"}, set(run["dmd_event_summary"]), name)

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

		shots = edges("rctycn-shots-gameplay")
		between(1.5, delays(shots, 39, 4)[0], 2)
		between(0, delays(shots, 16, 20, state=0)[0], 0.15)
		self.assertGreaterEqual(sum(value for _, value in shots["solenoid", 24]), 8)
		sweeper = edges("rctycn-sweeper-opto")
		# Three drops of the target are answered after the same time; only the last rise of 38 but one finds the target standing and gets a prompt answer.
		for delay in delays(sweeper, 39, 4)[:3]:
			between(1.5, delay, 2)
		prompt = [delay for delay in delays(sweeper, 38, 4) if delay < 0.5]
		self.assertEqual(1, len(prompt))
		between(0, prompt[0], 0.15)
		self.assertTrue(any(value for _, value in sweeper["solenoid", 5][-4:]))
		ghost = edges("rctycn-ghost-and-ramps")
		for delay in delays(ghost, 40, 19):
			between(0, delay, 0.15)
		between(0.3, delays(ghost, 34, 19)[0], 0.6)
		self.assertNotIn(("solenoid", 25), ghost)
		ramp = edges("rctycn-ramp-multiball")
		passes = delays(ramp, 23, 25)
		self.assertEqual(6, len(passes))
		between(0, passes[0], 0.25)
		self.assertGreater(passes[4], 5)
		between(0, passes[5], 0.25)
		between(0.8, delays(ramp, 43, 1)[0], 1.3)
		between(10, delays(ramp, 35, 3)[-1], 12)
		self.assertEqual(math.inf, delays(ramp, 35, 26)[-1])
		lock = edges("rctycn-lockup-and-multiball")
		between(1.5, delays(lock, 52, 7)[0], 3)
		rises = [moment for moment, value in lock["solenoid", 3] if value]
		self.assertEqual(3, len(rises[-3:]))
		rocket = next(moment for moment, value in lock["solenoid", 7] if value)
		between(1.5, rises[-3] - rocket, 2.5)
		between(0.8, delays(lock, 43, 3)[-1], 1.2)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_post_outputs_idle_high_in_every_run(self) -> None:
		for _, _, runs in evidence_tool.DOCUMENTS.values():
			for name in runs:
				events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]
				for address in (33, 34, 35):
					edges = [(item["time_s"], item["state"]) for item in events if item["event"] == "solenoid" and item["number"] == address]
					self.assertEqual(1, edges[0][1], (name, address))
					self.assertLess(max(after[0] - before[0] for before, after in zip(edges, edges[1:]) if before[1] == 0), 0.05, (name, address))

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "rctycn-stacking-opto"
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
				evidence_tool._load_run(Path(directory), name, "rctycn", sha256(target / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual([11, 1], [len(runs) for _, _, runs in evidence_tool.DOCUMENTS.values()])
		self.assertIn("Eleven harness runs of `rctycn` and one of `rct400`", self.note)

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
	def test_the_retained_extractions_and_scripts_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifests(root)
		for key, (name, digest, script, *_) in curator.TABLES.items():
			self.assertEqual(digest, sha256(root / "stern" / curator.SLUG / name), key)
			self.assertEqual(script, sha256(curator.extraction_folder(root, key) / "script.vbs"), key)
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}"
		pins = {curator.MANUAL_ORIGINAL_NAME: curator.MANUAL_SHA256, "Stern_2002_RollerCoaster_Tycoon_Instruction_Cards.pdf": curator.CARDS_SHA256, "ipdb-4536.html": curator.IPDB_CAPTURE_SHA256}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item["sha256"] for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		self.assertEqual({f"{directory}/{name}": digest for name, digest in pins.items() if name.endswith(".pdf")}, records)


if __name__ == "__main__":
	unittest.main()

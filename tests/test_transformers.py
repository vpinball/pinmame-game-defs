from __future__ import annotations

import contextlib
import copy
import json
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from pinmame_game_defs.jsonio import canonical_bytes
from pinmame_game_defs.spatial import SPATIAL_RETROFIT_PENDING_MACHINE_IDS
from pinmame_game_defs.validation import validate_machine


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_transformers_le_spatial as le_spatial  # noqa: E402
import curate_transformers_pro_spatial as pro_spatial  # noqa: E402
import transformers_pro_underside as pro_underside  # noqa: E402
import drawing_callouts  # noqa: E402
import lamp_sockets  # noqa: E402
import photo_cameras  # noqa: E402

PRO_PATH = ROOT / "machines" / "partial" / "stern" / "transformers-pro-2011.json"
LE_PATH = ROOT / "machines" / "partial" / "stern" / "transformers-limited-edition-2011.json"
PRO_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "transformers-pro-boot-start.json"
LE_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "transformers-limited-edition-boot-start.json"


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def external_root(variable: str) -> Path:
	value = os.environ.get(variable)
	if not value:
		raise unittest.SkipTest(f"{variable} is not configured; external evidence verification skipped")
	return Path(value).expanduser()


def load_curator_module() -> object:
	spec = importlib.util.spec_from_file_location("curate_transformers_test", ROOT / "tools" / "curate_transformers.py")
	assert spec is not None and spec.loader is not None
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


class TransformersDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.le = load_json(LE_PATH)
		cls.pro_evidence = load_json(PRO_EVIDENCE_PATH)
		cls.le_evidence = load_json(LE_EVIDENCE_PATH)

	def test_pro_manual_locator_cites_every_pro_chart_and_location_page(self) -> None:
		curator = load_curator_module()
		sources = {source["id"]: source for source in self.pro["sources"]}
		self.assertEqual(curator.PRO_MANUAL_LOCATOR, sources["manual.transformers-pro-le.2011"]["locator"])
		self.assertIn("switch chart PDF page 129 and switch locations 130", curator.PRO_MANUAL_LOCATOR)
		self.assertIn("coil/flasher chart 131 and coil/flasher locations 132", curator.PRO_MANUAL_LOCATOR)
		self.assertIn("lamp matrix chart 133 and physical lamp locations 134", curator.PRO_MANUAL_LOCATOR)

	def test_editions_exhaustively_split_the_supported_driver_family(self) -> None:
		pro = {driver["id"] for driver in self.pro["drivers"]}
		limited_edition = {driver["id"] for driver in self.le["drivers"]}
		self.assertEqual({"tf_120", "tf_140", "tf_150", "tf_160", "tf_170", "tf_180"}, pro)
		self.assertEqual({"tf_088h", "tf_100h", "tf_120h", "tf_130h", "tf_140h", "tf_150h", "tf_180h"}, limited_edition)
		self.assertFalse(pro & limited_edition)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("tf_")}, pro | limited_edition)

	def test_complete_switch_and_dip_address_space_is_explicit(self) -> None:
		for definition in (self.pro, self.le):
			switches = bindings(definition, "inputs", "pinmame.input.switch")
			self.assertEqual(set(range(1, 73)) | set(range(81, 89)) | set(range(-7, 1)), set(switches))
			self.assertEqual(set(range(1, 9)), set(bindings(definition, "inputs", "pinmame.input.dip")))
			self.assertTrue(switches[83]["normally_closed"])
			self.assertTrue(switches[81]["normally_closed"])
		self.assertEqual("Right ramp exit", bindings(self.pro, "inputs", "pinmame.input.switch")[14]["label"])
		self.assertEqual("unused", bindings(self.le, "inputs", "pinmame.input.switch")[14]["availability"])
		self.assertEqual("Right ramp exit", bindings(self.le, "inputs", "pinmame.input.switch")[52]["label"])
		self.assertEqual("Starscream left limit", bindings(self.le, "inputs", "pinmame.input.switch")[71]["label"])
		self.assertEqual("unused", bindings(self.pro, "inputs", "pinmame.input.switch")[71]["availability"])
		roles = {role for item in self.pro["inputs"] for role in item.get("roles", [])}
		self.assertTrue({"cabinet.start", "cabinet.coin.left", "cabinet.tilt", "service.back", "service.down", "service.up", "service.enter", "flipper.lower.left.button", "flipper.lower.right.button"} <= roles)

	def test_pro_main_outputs_resolve_the_shared_script_gate_exception(self) -> None:
		outputs = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		self.assertEqual(set(range(1, 34)), set(outputs))
		self.assertEqual("unused", outputs[4]["availability"])
		self.assertIn("official Pro chart", outputs[4]["physical"]["notes"])
		self.assertEqual("Orbit control gate", outputs[5]["label"])
		self.assertEqual("Optimus Prime bash solenoid", outputs[12]["label"])
		self.assertEqual("Optimus Prime ramp motor relay", outputs[30]["label"])
		self.assertEqual("virtual", outputs[33]["kind"])
		self.assertNotIn("wiring", outputs[33])
		le_outputs = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual("J16-P4", le_outputs[24]["wiring"]["power_connection"])
		self.assertEqual(20, le_outputs[24]["wiring"]["nominal_voltage_v"])

	def test_le_auxiliary_board_serialization_is_explicit(self) -> None:
		outputs = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual(set(range(1, 34)) | set(range(51, 67)), set(outputs))
		self.assertTrue(all(outputs[address]["availability"] == "unused" for address in set(range(51, 59)) | {65, 66}))
		self.assertEqual("Q41", outputs[59]["wiring"]["driver_transistor"])
		self.assertEqual("Q46", outputs[64]["wiring"]["driver_transistor"])
		self.assertEqual("Starscream platform motor", outputs[59]["label"])
		self.assertEqual("Optimus Prime bash solenoid", outputs[62]["label"])
		self.assertEqual("Ironhide mini-playfield left", outputs[63]["label"])

	def test_lamp_matrices_are_complete_and_edition_specific(self) -> None:
		pro = bindings(self.pro, "outputs", "pinmame.output.lamp")
		limited_edition = bindings(self.le, "outputs", "pinmame.output.lamp")
		self.assertEqual(set(range(1, 81)), set(pro))
		self.assertEqual(set(range(1, 81)), set(limited_edition))
		self.assertEqual({56} | set(range(63, 81)), {address for address, lamp in pro.items() if lamp["availability"] == "unused"})
		self.assertEqual(set(range(1, 17)) | {60}, {address for address, lamp in limited_edition.items() if lamp["availability"] == "unused"})
		self.assertEqual("Megatron bottom", pro[57]["label"])
		self.assertEqual("Ironhide mini-playfield 1", limited_edition[59]["label"])
		self.assertEqual("Start button", limited_edition[80]["label"])
		self.assertEqual({0}, set(bindings(self.pro, "outputs", "pinmame.output.gi")))
		self.assertEqual({0}, set(bindings(self.le, "outputs", "pinmame.output.gi")))

	def test_custom_mechanisms_capture_complete_causality(self) -> None:
		pro = {item["id"]: item for item in self.pro["mechanisms"]}
		limited_edition = {item["id"]: item for item in self.le["mechanisms"]}
		self.assertIn("four-position vertical mini-trough", pro["mechanism.megatron-lock"]["behavior"])
		self.assertEqual([["switch.optimus-ramp-down"], ["switch.optimus-ramp-up"]], [position["sensors"] for position in pro["mechanism.optimus-ramp"]["positions"]])
		self.assertEqual(["device.orbit-control-gate"], pro["mechanism.orbit-gate"]["actuators"])
		self.assertNotIn("mechanism.starscream", pro)
		self.assertEqual(["switch.starscream-left-limit", "switch.starscream-right-limit", "switch.starscream-target"], limited_edition["mechanism.starscream"]["sensors"])
		self.assertEqual("511-6979-00", limited_edition["mechanism.starscream"]["assembly_part_number"])
		self.assertEqual(4, len(limited_edition["mechanism.ironhide-mini-playfield"]["sensors"]))
		self.assertIn("does not physically travel through the cannon", limited_edition["mechanism.megatron-figure-and-cannon"]["behavior"])
		actuators = [actuator for mechanism in limited_edition.values() for actuator in mechanism["actuators"]]
		self.assertEqual(len(actuators), len(set(actuators)))

	def test_source_and_exact_rom_hash_constants_are_pinned(self) -> None:
		pro_sources = {source["id"]: source for source in self.pro["sources"]}
		le_sources = {source["id"]: source for source in self.le["sources"]}
		self.assertEqual("9a4ff4cc3f5391bf730d226eb969c855c7c8c0f429c33e66d846d4069c7898b8", pro_sources["manual.transformers-pro-le.2011"]["sha256"])
		self.assertEqual("9a4ff4cc3f5391bf730d226eb969c855c7c8c0f429c33e66d846d4069c7898b8", le_sources["manual.transformers-pro-le.2011"]["sha256"])
		self.assertEqual("987b8cae80fbe6cb00c652507fba2eaf422afef8a57852a7e4c59d5b3f9e157b", pro_sources["vpx.transformers-pro-vpw-2.3.1"]["sha256"])
		self.assertEqual("8689f01315ad4f6b7001c7a99147093c64297631104610a7ac03e34152e8f352", self.pro_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("5f7c0caa85b1b5b8799e6cceef8e7d9ec7d9ddd63f0b8364ab5e9168c88443da", self.pro_evidence["runtime"]["raw_runs"][0]["sha256"])
		self.assertEqual("0ce389603bb0ccc237e71937ddadb8a5534f2499fdf610f6ec4087bdf29d22f4", self.le_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("b3a32d9033023bc9c3d2d36b32f56645e5f002225f43f2fdbe4779b81b6045f7", self.le_evidence["runtime"]["raw_runs"][0]["sha256"])
		for evidence in (self.pro_evidence, self.le_evidence):
			self.assertEqual([{"depth": 4, "height": 32, "type": 14, "width": 128}], evidence["runtime"]["observations"]["display_layouts_seen"])

	def test_every_runtime_observation_resolves_to_a_declared_output(self) -> None:
		for definition, evidence in ((self.pro, self.pro_evidence), (self.le, self.le_evidence)):
			groups = {
				"solenoid_addresses_seen": bindings(definition, "outputs", "pinmame.output.solenoid"),
				"lamp_addresses_seen": bindings(definition, "outputs", "pinmame.output.lamp"),
				"gi_addresses_seen": bindings(definition, "outputs", "pinmame.output.gi"),
			}
			for observation, declared in groups.items():
				self.assertFalse(set(evidence["runtime"]["observations"][observation]) - set(declared), observation)

	def test_bindings_and_semantic_ids_are_unique(self) -> None:
		for definition in (self.pro, self.le):
			for collection in (definition["inputs"], definition["outputs"]):
				bindings_seen = [(item["binding"]["group"], item["binding"]["device"]) for item in collection]
				self.assertEqual(len(bindings_seen), len(set(bindings_seen)))
				ids = [item["id"] for item in collection]
				self.assertEqual(len(ids), len(set(ids)))

	def test_curator_source_path_shim_is_cwd_independent(self) -> None:
		environment = os.environ.copy()
		environment.pop("PYTHONPATH", None)
		environment["PYTHONNOUSERSITE"] = "1"
		with tempfile.TemporaryDirectory() as temporary:
			result = subprocess.run(
				[
					sys.executable,
					"-c",
					"""
import importlib.util
import sys
from pathlib import Path

curator_path = Path(sys.argv[1]).resolve()
repository_root = curator_path.parents[1]
source_root = repository_root / "src"

def is_repository_or_site_package_path(entry: str) -> bool:
    if not entry:
        return True
    path = Path(entry).resolve()
    return (
        path == repository_root
        or repository_root in path.parents
        # Editable installs may expose a different checkout's src directory.
        or (path / "pinmame_game_defs" / "__init__.py").is_file()
        or any(part.casefold() in {"site-packages", "dist-packages"} for part in path.parts)
    )

sys.path[:] = [entry for entry in sys.path if not is_repository_or_site_package_path(entry)]
assert "pinmame_game_defs" not in sys.modules
assert importlib.util.find_spec("pinmame_game_defs") is None

spec = importlib.util.spec_from_file_location("isolated_curate_transformers", curator_path)
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

loaded = sys.modules["pinmame_game_defs"]
assert Path(loaded.__file__).resolve().is_relative_to(source_root)
assert str(source_root) in sys.path
""",
					str(ROOT / "tools" / "curate_transformers.py"),
				],
				cwd=temporary,
				env=environment,
				capture_output=True,
				text=True,
				check=False,
			)
		self.assertEqual(0, result.returncode, result.stderr)

	def test_inventory_curator_writes_no_definition(self) -> None:
		curator = load_curator_module()
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			curator.regenerate(root)
			self.assertEqual({"transformers-pro-boot-start.json", "transformers-limited-edition-boot-start.json"}, {path.name for path in root.rglob("*") if path.is_file()})

	def test_the_lane_behind_megatron_keeps_its_published_id(self) -> None:
		for definition in (self.pro, self.le):
			switch = bindings(definition, "inputs", "pinmame.input.switch")[13]
			self.assertEqual(("switch.right-ramp-back-door", "Megatron back door"), (switch["id"], switch["label"]))


def placements_by_id(definition: dict[str, object]) -> dict[str, dict[str, object]]:
	return {placement["id"]: placement for device in definition["inputs"] + definition["outputs"] for placement in device["spatial"].get("placements", [])}


class TransformersProSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.places = placements_by_id(cls.pro)
		cls.evidence = pro_spatial.Evidence()

	def seed(self, name: str) -> dict[str, object]:
		return load_json(ROOT / f"tools/seeds/stern/transformers-pro-2011-{name}.json")

	def test_pro_is_partial_and_reproduces(self) -> None:
		self.assertEqual("partial", self.pro["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.pro["coverage"]["missing"])
		self.assertEqual([], validate_machine(self.pro, ROOT))
		self.assertNotIn("stern.transformers-pro.2011", SPATIAL_RETROFIT_PENDING_MACHINE_IDS)
		self.assertFalse(pro_spatial.STALE_AUTHOR_READY_PATH.exists())
		pro_spatial.check()

	def test_every_device_has_a_position_or_a_reason(self) -> None:
		for device in self.pro["inputs"] + self.pro["outputs"] + self.pro["displays"]:
			spatial = device["spatial"]
			with self.subTest(device=device["id"]):
				if spatial["status"] == "not_applicable":
					if device.get("availability") == "used":
						self.assertIn(spatial["reason"], {"cabinet_or_service", "dip_switch", "virtual"})
				else:
					states = {placement["id"]: placement["provenance"]["status"] for placement in spatial["placements"]}
					self.assertEqual({key: "observed" if key in pro_spatial.UNRESOLVED else "validated" for key in states}, states)
					self.assertEqual("observed" if "observed" in states.values() else "validated", spatial["status"])
					self.assertIn(device["availability"], {"used", "optional"})
		self.assertEqual(13, len(pro_spatial.UNRESOLVED))
		self.assertLess(set(pro_spatial.UNRESOLVED), set(self.places))
		cabinet = {device["id"] for device in self.pro["outputs"] if device["spatial"].get("reason") == "cabinet_or_service"}
		self.assertEqual({"device.shaker-motor", "device.coin-meter", *(device["id"] for device in self.pro["outputs"] if device["binding"] in ({"group": "pinmame.output.lamp", "device": 1}, {"group": "pinmame.output.lamp", "device": 2}))}, cabinet)

	def test_positions_of_parts_the_table_draws_elsewhere(self) -> None:
		at = lambda identifier: (self.places[identifier]["x"], self.places[identifier]["y"])  # noqa: E731
		self.assertEqual((0.766, 0.294), at("device.bumblebee-flasher.emitter"))
		self.assertEqual((0.339, 0.268), at("device.megatron-flasher.emitter"))
		self.assertEqual((0.378, 0.326), at("lamp.megatron-top-58.emitter"))
		self.assertEqual((0.847, 0.457), at(next(identifier for identifier in self.places if identifier.startswith("lamp.") and identifier.endswith("-53.emitter"))))
		self.assertLess(at("device.left-slingshot-flasher.emitter")[0], 0.5)
		self.assertGreater(at("device.right-slingshot-flasher.emitter")[0], 0.5)
		self.assertLess(at("lamp.megatron-bottom-57.emitter")[0], at("lamp.megatron-top-58.emitter")[0])
		self.assertEqual((0.454, 0.14), at("device.optimus-prime-bash-solenoid.effect"))
		self.assertEqual(at("switch.optimus-ramp-up.sensor"), at("switch.optimus-ramp-down.sensor"))
		trough = [at(f"switch.trough-{name}.sensor")[0] for name in ("4-left", "3", "2", "1-right", "jam")]
		self.assertTrue(all(a < b for a, b in zip(trough, trough[1:])), trough)
		lock = [at(f"switch.megatron-lock-{name}.sensor")[1] for name in ("jam", "1", "2", "3", "4")]
		self.assertTrue(all(a < b for a, b in zip(lock, lock[1:])), lock)

	def test_general_illumination_inventory(self) -> None:
		gi = next(device for device in self.pro["outputs"] if device["id"] == "gi.master")
		names = [placement["id"].rsplit(".", 1)[1] for placement in gi["spatial"]["placements"]]
		self.assertEqual({"b": 10, "y": 7, "v": 11, "x": 1, "g": 6}, {letter: sum(name.startswith(letter) for name in names) for letter in "byvxg"})
		self.assertEqual(len(names) + 2, gi["physical"]["quantity"])
		self.assertEqual({0.0}, {placement["y"] for placement in gi["spatial"]["placements"] if ".g" in placement["id"].removeprefix("gi.")})
		unseen = {name for name, entry in self.evidence.sockets["sockets"].items() if entry.get("unseen")}
		self.assertEqual({"y6", "y7", "v10", "v11"}, unseen)

	def test_every_placement_is_checked_or_explained(self) -> None:
		seed = self.seed("callouts")
		unlisted = set(self.places) - set(seed["checks"]) - set(seed["excluded_checks"])
		self.assertTrue(all(identifier.startswith("gi.master.") for identifier in unlisted))
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.pro), seed["limit"])
		self.assertTrue(all(decision["agrees"] for decision in decisions["placements"].values()))
		self.assertEqual(set(seed["checks"]), set(decisions["placements"]))

	def test_a_moved_or_swapped_part_is_refused(self) -> None:
		objects = pro_spatial.table_objects()
		for name, error, message in (("sw4", ValueError, "left-ramp-entry-wire"), ("li60", (ValueError, RuntimeError), "top-pop-bumper")):
			with self.subTest(name), mock.patch.object(pro_spatial, "table_objects", return_value={**objects, name: (0.5, 0.6)}):
				with self.assertRaisesRegex(error, message):
					pro_spatial.build_definition()
		swapped = {**pro_spatial.OUTPUT_OBJECTS, 26: "Flasherbase1", 27: "Flasherbase2"}
		with mock.patch.object(pro_spatial, "OUTPUT_OBJECTS", swapped), mock.patch.object(pro_spatial, "check_bindings"):
			with self.assertRaisesRegex(ValueError, "slingshot-flasher.*from the photographs'"):
				pro_spatial.build_definition()

	def test_an_object_of_another_address_is_refused(self) -> None:
		cases = (("SWITCH_OBJECTS", {4: "sw10", 10: "sw4"}), ("LAMP_OBJECTS", {49: "li52", 52: "li49"}), ("LAMP_OBJECTS", {57: "li3"}), ("OUTPUT_OBJECTS", {17: "f25", 25: "f17"}))
		for name, swapped in cases:
			with self.subTest(swapped=swapped), mock.patch.object(pro_spatial, name, {**getattr(pro_spatial, name), **swapped}):
				with self.assertRaisesRegex(ValueError, "the table ties it to"):
					pro_spatial.build_definition()

	def test_swapped_positions_are_refused_without_the_bindings(self) -> None:
		cases = (
			("SWITCH_OBJECTS", {4: "sw10", 10: "sw4"}, "from the photographs'"),
			("LAMP_OBJECTS", {49: "li52", 52: "li49"}, "the other way round|unconfirmed|on the board"),
			("LAMP_OBJECTS", {13: "li14", 14: "li13"}, "the other way round|unconfirmed"),
		)
		for name, swapped, message in cases:
			with self.subTest(swapped=swapped), mock.patch.object(pro_spatial, "check_bindings"), mock.patch.object(pro_spatial, name, {**getattr(pro_spatial, name), **swapped}):
				with self.assertRaisesRegex((ValueError, RuntimeError), message):
					pro_spatial.build_definition()

	def test_a_binding_override_needs_a_use(self) -> None:
		with mock.patch.object(pro_spatial, "BINDING_OVERRIDES", {**pro_spatial.BINDING_OVERRIDES, ("lamp", 3): "no reason"}):
			with self.assertRaisesRegex(ValueError, "without a use"):
				pro_spatial.check_bindings()

	def test_a_binding_override_names_its_object(self) -> None:
		cases = (("SWITCH_OBJECTS", {81: "LeftFlipper", 83: "RightFlipper"}), ("OUTPUT_OBJECTS", {26: "gi41"}), ("OUTPUT_OBJECTS", {27: "gi46"}))
		for name, swapped in cases:
			with self.subTest(swapped=swapped), mock.patch.object(pro_spatial, name, {**getattr(pro_spatial, name), **swapped}):
				with self.assertRaisesRegex(ValueError, "the table ties it to"):
					pro_spatial.build_definition()

	def test_a_label_that_marks_no_part_confirms_nothing(self) -> None:
		seed = self.seed("callouts")
		self.assertEqual(set(seed["excluded_checks"]), set(pro_spatial.OTHER_CHECKS))
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.pro), seed["limit"])
		self.assertEqual([], [identifier for identifier, decision in decisions["placements"].items() if decision["point"] == "label_beside"])

	def test_a_lost_check_is_refused(self) -> None:
		cameras, sockets = self.seed("cameras"), self.seed("sockets")
		del cameras["parts"]["left-ramp-entry-wire"]
		del sockets["board_checks"]["switch.shooter-lane.sensor"]
		load = pro_spatial._load
		for path, seed, message in ((pro_spatial.CAMERA_SEED_PATH, cameras, "left-ramp-entrance.*photographs"), (pro_spatial.SOCKET_SEED_PATH, sockets, "shooter-lane.*board")):
			with self.subTest(message), mock.patch.object(pro_spatial, "_load", side_effect=lambda wanted, path=path, seed=seed: seed if wanted == path else load(wanted)):
				with self.assertRaisesRegex(ValueError, message):
					pro_spatial.build_definition()

	def test_a_projection_without_a_note_is_refused(self) -> None:
		with mock.patch.dict(pro_spatial.OUTPUT_NOTES, {15: "Beside the bat."}):
			with self.assertRaisesRegex(ValueError, "left-flipper.*projection"):
				pro_spatial.build_definition()

	def test_an_open_position_must_be_one_that_the_evidence_leaves_open(self) -> None:
		reason = pro_spatial.UNRESOLVED["switch.right-ramp-exit.sensor"]
		cases = (
			("lamp.special-53.emitter", ("No reason.", "sign-special"), "other parts open"),
			("switch.right-ramp-exit.sensor", (reason[0], None), "other parts open"),
			("lamp.special-53.emitter", ("No reason.", None), "OTHER_CHECKS"),
		)
		for identifier, entry, message in cases:
			with self.subTest(message=message, identifier=identifier), mock.patch.dict(pro_spatial.UNRESOLVED, {identifier: entry}):
				with self.assertRaisesRegex(ValueError, message):
					pro_spatial.build_definition()

	def test_a_part_that_moves_with_the_second_reads_is_refused(self) -> None:
		seed = self.seed("cameras")
		seed["photos"]["A"]["second_reads"]["left-ramp-entry-wire"][1] += 30
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "left-ramp-entrance.*other lenses and reads")
		seed = self.seed("cameras")
		del seed["photos"]["C"]["second_reads"]["left-ramp-entry-wire"]
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "no second reader.*left-ramp-entrance")

	def refuse(self, path: Path, seed: dict, message: str) -> None:
		load = pro_spatial._load
		with mock.patch.object(pro_spatial, "_load", side_effect=lambda wanted: seed if wanted == path else load(wanted)):
			with self.assertRaisesRegex((ValueError, RuntimeError), message):
				pro_spatial.build_definition()

	def test_contacts_away_from_their_assembly_are_refused(self) -> None:
		for row, message in (("trough", "trough: its balls|outside the controls|shows it"), ("ball-trap", "ball-trap: its balls|shows it")):
			seed = self.seed("sockets")
			end = seed["rows"][row]["ends"][1]
			seed["rows"][row]["ends"][1] = [end[0] + 60, end[1] - 150]
			with self.subTest(row):
				self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, message)
		seed = self.seed("sockets")
		seed["rows"]["trough"]["points"].reverse()
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "in order|shows it")
		seed = self.seed("sockets")
		seed["points"]["switch.trough-3"] = {"page": "wiring", "pixel": [601.2, 460.4]}
		self.assertEqual(self.evidence.point("switch.trough-3"), tuple(lamp_sockets.evaluate(seed, self.evidence.objects)["points"]["switch.trough-3"][axis] for axis in "xy"))

	def test_a_lost_or_added_lighting_socket_is_refused(self) -> None:
		seed = self.seed("sockets")
		del seed["sockets"]["b4"]
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "not those found fitted.*b4")

	def test_a_board_read_of_another_insert_is_refused(self) -> None:
		seed = self.seed("sockets")
		seed["board_checks"]["lamp.top-lane-purple-top-51.emitter"]["read"] = seed["board_checks"]["lamp.top-lane-purple-bottom-50.emitter"]["read"]
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "already belongs to")

	def test_the_end_of_the_cannon_is_not_the_lamp_behind_megatron(self) -> None:
		seed = self.seed("cameras")
		seed["photos"]["C"]["reads"]["tank-lamp"] = [788, 228]
		seed["parts"]["megatron-lamp"]["reads"]["C"] = "tank-lamp"
		self.refuse(pro_spatial.CAMERA_SEED_PATH, seed, "other photographs than those reviewed")
		with self.assertRaisesRegex(ValueError, "squared end of the cannon"):
			photo_cameras.evaluate(seed, self.evidence.objects)

	def test_a_read_that_marks_no_part_is_refused(self) -> None:
		seed = self.seed("callouts")
		check = seed["checks"]["lamp.roll-out-3.emitter"]
		reads = [read for read in seed["pages"][check["page"]]["reads"] if read["label"] == check["label"]]
		self.assertTrue(reads)
		for read in reads:
			read["point"] = "label_beside"
		self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "marks no part.*roll-out")

		for value in (None, "somewhere"):
			for read in reads:
				read["point"] = value
			self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "marks no part.*roll-out")
		for read in reads:
			del read["point"]
		with self.subTest("missing"):
			self.refuse(pro_spatial.CALLOUT_SEED_PATH, seed, "marks no part.*roll-out")

	def test_a_changed_read_is_refused(self) -> None:
		seed = self.seed("cameras")
		part = seed["parts"]["megatron-lamp"]["reads"]
		for photo in part:
			moved = copy.deepcopy(seed)
			moved["photos"][photo]["reads"][part[photo]][1] += 15
			with self.subTest(photo):
				self.refuse(pro_spatial.CAMERA_SEED_PATH, moved, "seeds other than those reviewed|megatron")

	def test_a_compressed_ball_trap_is_refused(self) -> None:
		seed = self.seed("sockets")
		row = seed["rows"]["ball-trap"]
		middle = [sum(axis) / 2 for axis in zip(*row["ends"])]
		row["ends"] = [[(a + b) / 2 for a, b in zip(end, middle)] for end in row["ends"]]
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "ball-trap: its balls")

	def test_every_row_contact_carries_the_point_of_its_own_id(self) -> None:
		for name in pro_spatial.ROWS:
			place = self.places[f"{name}.sensor"]
			self.assertEqual(self.evidence.point(name), (place["x"], place["y"]))
		for first, second in (("switch.trough-2", "switch.trough-3"), ("switch.megatron-lock-2", "switch.megatron-lock-3")):
			seed = self.seed("sockets")
			points = next(row["points"] for row in seed["rows"].values() if first in row["points"])
			i, j = points.index(first), points.index(second)
			points[i], points[j] = points[j], points[i]
			self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "in order")

	def test_a_copied_board_pixel_is_refused(self) -> None:
		seed = self.seed("sockets")
		reads, checks = seed["pages"]["board"]["reads"], seed["board_checks"]
		reads[checks["lamp.top-lane-purple-top-51.emitter"]["read"]] = list(reads[checks["lamp.top-lane-purple-bottom-50.emitter"]["read"]])
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "already belongs to")
		seed = self.seed("sockets")
		seed["shared_reads"]["optimus-challenge"]["placements"].pop()
		self.refuse(pro_spatial.SOCKET_SEED_PATH, seed, "already belongs to")

	def test_the_seeds_hold_the_retained_reads(self) -> None:
		root = external_root("PINMAME_REVIEW_ARTIFACTS_ROOT") / pro_spatial.MACHINE_ID
		sockets, cameras = self.seed("sockets"), self.seed("cameras")
		drawn = load_json(root / "callout-check/reads-drawings.json")["p48"]
		self.assertEqual({entry["name"]: entry["pixel"] for entry in drawn["sockets"]}, sockets["pages"]["bottom"]["sockets"])
		inserts = load_json(root / "photo-reads/reads-board.json")["inserts"]
		for identifier, check in sockets["board_checks"].items():
			if check["read"] in inserts:
				read = inserts[check["read"]]
				centre = [sum(axis) / len(read["corners"]) for axis in zip(*read["corners"])] if read.get("corners") else [(read["edges"]["left"] + read["edges"]["right"]) / 2, (read["edges"]["top"] + read["edges"]["bottom"]) / 2]
				self.assertLess(max(abs(a - b) for a, b in zip(centre, sockets["pages"]["board"]["reads"][check["read"]])), 0.06, identifier)
		lights = load_json(root / "photo-reads/reads-lights.json")
		self.assertIn(sockets["sockets"]["x1"]["underside"], [entry["pixel"] for entry in lights["U"]["lit"]] if isinstance(lights["U"].get("lit"), list) else [])
		self.assertEqual(lights["C"]["emblem"]["pixel"], cameras["photos"]["C"]["reads"]["left-ramp-emblem"])

	def test_a_measurement_outside_its_drawings_controls_is_refused(self) -> None:
		page = self.evidence.callouts["pages"]["p132"]
		inner = [control for control in page["controls"] if "corner" not in control]
		with mock.patch.dict(page, {"controls": inner}):
			with mock.patch.object(drawing_callouts, "measured", return_value=(0.957, 0.882)):
				with self.assertRaisesRegex(ValueError, "outside the controls"):
					self.evidence.measured("device.orbit-control-gate.effect")

	def test_retained_evidence(self) -> None:
		self.assertGreater(pro_spatial.verify_retained(external_root("PINMAME_REVIEW_ARTIFACTS_ROOT")), 300)

	def test_geometry_seed_matches_the_retained_table(self) -> None:
		import transformers_pro_2011_spatial_seed as geometry
		directory = external_root("PINMAME_VPX_SOURCES_ROOT") / pro_spatial.TABLE_DIRECTORY
		self.assertEqual(self.seed("spatial"), geometry.build(directory / "extracted", directory / pro_spatial.TABLE_NAME))


class TransformersProUndersideTests(unittest.TestCase):
	"""Coils and switches under the board, on photographs of the underside of one machine."""

	@classmethod
	def setUpClass(cls) -> None:
		cls.evidence = pro_spatial.Evidence()

	def measure(self, change=lambda seed: None) -> dict:
		seed = load_json(ROOT / pro_underside.SEED)
		change(seed)
		with mock.patch.object(pro_underside, "load_json", return_value=seed):
			return pro_underside.measure(self.evidence._page("board"), self.evidence._page("bottom"))

	def test_every_part_holds_within_the_limit(self) -> None:
		parts = self.measure()["parts"]
		self.assertEqual(self.evidence.underside["parts"], parts)
		self.assertEqual({name for names in pro_spatial.UNDERSIDE_PARTS.values() for name in names}, set(parts))
		for name, part in parts.items():
			with self.subTest(name):
				self.assertTrue(part["holds"])
				self.assertLessEqual(part["worst_offset"]["lenses"], part["worst_offset"]["lenses_and_read_error"])

	def test_a_known_point_below_the_board_is_recovered(self) -> None:
		seed = load_json(ROOT / pro_underside.SEED)
		views = pro_underside._cameras(seed, self.evidence._page("board"))
		lens = (0.75, False)
		point = [400.0, 700.0, 90.0]
		reads = {key: [list(photo_cameras.image_of(*views[key]["cameras"][lens], point))] * 2 for key in ("U1", "U2")}
		only = {key: {"cameras": {lens: views[key]["cameras"][lens]}} for key in reads}
		part = pro_underside._part(reads, only, None, (952, 2164))
		self.assertEqual((round(400 / 952, 3), round(700 / 2164, 3)), (part["x"], part["y"]))
		self.assertEqual([90, 90], part["depth_below_board"])

	def test_a_part_away_from_the_drawing_does_not_hold(self) -> None:
		def move(seed: dict) -> None:
			for reads in seed["parts"]["left-slingshot-coil"]["reads"].values():
				for read in reads:
					read[1] += 150
		self.assertFalse(self.measure(move)["parts"]["left-slingshot-coil"]["holds"])
		with mock.patch.dict(self.evidence.underside["parts"]["left-slingshot-coil"], {"holds": False}):
			with self.assertRaisesRegex(ValueError, "left-slingshot.*do not hold"):
				self.evidence.under_board("device.left-slingshot.effect")

	def test_readers_who_disagree_do_not_hold_a_part(self) -> None:
		def move(seed: dict) -> None:
			seed["parts"]["ramp-switch-left"]["reads"]["U2"][1][0] += 40
		self.assertFalse(self.measure(move)["parts"]["ramp-switch-left"]["holds"])

	def test_weak_photographs_are_refused(self) -> None:
		def lose_view(seed: dict) -> None:
			del seed["parts"]["bash-coil-winding"]["reads"]["U2"]

		def lose_holes(seed: dict) -> None:
			controls = seed["photos"]["U3"]["controls"]
			for name in list(controls)[11:]:
				del controls[name]

		def misread(seed: dict) -> None:
			for read in seed["photos"]["U1"]["controls"]["h94"]:
				read[0] += 60
		for change, message in ((lose_view, "two photographs"), (lose_holes, "at least 12 controls"), (misread, "pixels from its image")):
			with self.subTest(message), self.assertRaisesRegex(ValueError, message):
				self.measure(change)

	def test_retained_photographs(self) -> None:
		external_root("PINMAME_MANUALS_ROOT")
		self.assertTrue(pro_underside.verify_external())

	def test_the_seed_holds_the_retained_reads(self) -> None:
		root = external_root("PINMAME_REVIEW_ARTIFACTS_ROOT") / pro_spatial.SECOND_READS[0]
		seed, readers = load_json(ROOT / pro_underside.SEED), [load_json(root / f"reader-{number}-underside.json") for number in (1, 2)]
		for key, photo in seed["photos"].items():
			self.assertEqual({name: [reader[key][name] for reader in readers] for name in photo["controls"]}, photo["controls"])
			for part in seed["parts"].values():
				if key in part["reads"]:
					self.assertIn(part["reads"][key], [[reader[key][name] for reader in readers] for name in readers[0][key]])


class TransformersLimitedEditionSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.le = load_json(LE_PATH)
		cls.places = placements_by_id(cls.le)
		cls.evidence = le_spatial.Evidence()

	def seed(self, name: str) -> dict[str, object]:
		return load_json(ROOT / f"tools/seeds/stern/transformers-limited-edition-2011-{name}.json")

	def at(self, identifier: str) -> tuple[float, float]:
		return self.places[identifier]["x"], self.places[identifier]["y"]

	def refuse(self, path: Path, seed: dict, message: str, reviewed: bool = True) -> None:
		load = le_spatial._load
		with mock.patch.object(le_spatial, "_load", side_effect=lambda wanted: seed if wanted == path else load(wanted)):
			with mock.patch.object(le_spatial, "check_seeds") if reviewed else contextlib.nullcontext():
				with self.assertRaisesRegex((ValueError, RuntimeError), message):
					le_spatial.build_definition()

	def test_only_positions_are_open_and_the_record_reproduces(self) -> None:
		self.assertEqual(("partial", ["spatial_placement"]), (self.le["coverage"]["status"], self.le["coverage"]["missing"]))
		self.assertEqual({"spatial_placement"}, {name for name, state in self.le["coverage"]["dimensions"].items() if state != "validated"})
		self.assertEqual([], self.le["conflicts"])
		self.assertEqual([], validate_machine(self.le, ROOT))
		self.assertNotIn("stern.transformers-limited-edition.2011", SPATIAL_RETROFIT_PENDING_MACHINE_IDS)
		self.assertFalse(le_spatial.STALE_AUTHOR_READY_PATH.exists())
		self.assertFalse((ROOT / "machines" / "stubs" / "tf_180h.json").exists())
		self.assertNotIn("Spatial retrofit blocker register", (ROOT / self.le["knowledge"]["path"]).read_text(encoding="utf-8"))
		le_spatial.check()

	def test_every_device_has_a_position_or_a_reason(self) -> None:
		opened = {placement["id"] for placement in self.places.values() if placement["provenance"]["status"] != "validated"}
		self.assertEqual({"gi.master.emitter.g1", "gi.master.emitter.g2", "gi.master.emitter.g6", "device.backpanel-right-flasher.emitter"}, opened)
		self.assertEqual(opened, set(le_spatial.UNRESOLVED))
		for device in self.le["inputs"] + self.le["outputs"] + self.le["displays"]:
			spatial = device["spatial"]
			with self.subTest(device=device["id"]):
				if spatial["status"] == "not_applicable":
					if device.get("availability") == "used":
						self.assertIn(spatial["reason"], {"cabinet_or_service", "dip_switch", "virtual"})
				else:
					states = {placement["provenance"]["status"] for placement in spatial["placements"]}
					self.assertLessEqual(states, {"validated", "observed"})
					self.assertEqual("observed" if "observed" in states else "validated", spatial["status"])
					self.assertIn(device["availability"], {"used", "optional"})

	def test_no_position_cites_the_pro_table_alone(self) -> None:
		for identifier, placement in self.places.items():
			self.assertNotEqual([le_spatial.RULER_SOURCE], placement["provenance"]["source_refs"], identifier)

	def test_positions_of_the_parts_only_this_edition_has(self) -> None:
		self.assertEqual((0.41, 0.308), self.at("lamp.megatron-top-48.emitter"))
		self.assertEqual((0.088, 0.18), self.at("device.left-ramp-flasher.emitter"))
		self.assertEqual((0.423, 0.433), self.at("switch.megatron-drop-target.sensor"))
		self.assertEqual((0.158, 0.026), self.at("device.left-orbit-gate.effect"))
		self.assertEqual(1, len({self.at(f"switch.ironhide-mini-playfield-opto-{number}.sensor") for number in range(1, 5)}))
		lock = [self.at(f"switch.megatron-lock-{name}.sensor")[1] for name in ("jam", "1", "2", "3", "4")]
		self.assertTrue(all(a < b for a, b in zip(lock, lock[1:])), lock)

	def test_general_illumination_inventory(self) -> None:
		gi = next(device for device in self.le["outputs"] if device["id"] == "gi.master")
		names = [placement["id"].rsplit(".", 1)[1] for placement in gi["spatial"]["placements"]]
		self.assertEqual({"b": 10, "y": 7, "v": 13, "x": 1, "g": 6}, {letter: sum(name.startswith(letter) for name in names) for letter in "byvxg"})
		self.assertEqual(len(names) + 2, gi["physical"]["quantity"])
		self.assertEqual({0.0}, {placement["y"] for placement in gi["spatial"]["placements"] if ".g" in placement["id"].removeprefix("gi.")})

	def test_the_back_panel_holds_only_what_every_lens_holds(self) -> None:
		panel = self.evidence.photographs["panel"]
		self.assertEqual({f"gi.master.emitter.g{number}" for number in (3, 4, 5)}, {name for name, light in panel.items() if light["holds"]})
		for name, light in panel.items():
			for pair in light["pairs"].values():
				self.assertGreaterEqual(pair["read_error_pixels"], 1.0, name)
				within = pair["worst_x_offset"]["lenses_and_read_error"] <= 0.02 and max(map(abs, pair["y_range"]["lenses_and_read_error"])) <= 0.03
				self.assertEqual(within, pair["holds"], name)
		# The second bulb stays within the limit along the panel; only its depth is open.
		second = panel["gi.master.emitter.g2"]
		self.assertLessEqual(max(second["pairs"]["machine 1"]["worst_x_offset"]["lenses_and_read_error"], second["other_sources_worst_offset"]), 0.02)
		self.assertLess(second["pairs"]["machine 1"]["y_range"]["lenses_and_read_error"][0], -0.03)

	def test_a_light_that_settles_or_moves_has_to_be_decided_again(self) -> None:
		import transformers_le_photographs as photographs

		with mock.patch.object(photographs.stability, "passes", return_value=True), self.assertRaisesRegex(ValueError, "other lights of the back panel"):
			le_spatial.build_definition()
		seed = load_json(ROOT / photographs.SEED)
		self.assertTrue(all(len(photo["controls"]) >= 25 for photo in seed["photos"].values()))
		seed["panel"]["gi.master.emitter.g4"]["L"] = [[x + 40, y] for x, y in seed["panel"]["gi.master.emitter.g4"]["L"]]
		with mock.patch.object(photographs, "load_json", return_value=seed), self.assertRaisesRegex(ValueError, "other lights of the back panel"):
			le_spatial.build_definition()

	def test_photographs_confirm_the_caps_on_the_slingshots(self) -> None:
		caps = self.evidence.photographs["caps"]
		self.assertEqual({f"device.slingshot-flasher.emitter.{side}" for side in ("left", "right")}, set(caps))
		for name, cap in caps.items():
			self.assertGreaterEqual(cap["photographs"], 3, name)
			self.assertLess(cap["worst_offset"]["lenses_and_read_error"], 0.01, name)

	def test_the_underside_holds_the_coils(self) -> None:
		self.assertEqual((0.454, 0.14), self.at("device.optimus-prime-bash-solenoid.effect"))
		held = {identifier for identifier, (kind, _) in le_spatial.OTHER_CHECKS.items() if kind == "underside"}
		self.assertEqual({f"device.{name}.effect" for name in ("auto-launch", "left-slingshot", "right-slingshot", "optimus-prime-bash-solenoid")}, held)
		for identifier in held:
			self.assertLessEqual(set(le_spatial.COIL_SOURCES), set(self.places[identifier]["provenance"]["source_refs"]), identifier)
		seed = load_json(ROOT / pro_underside.SEED)
		for reads in seed["parts"]["bash-coil-screw-front"]["reads"].values():
			for pixel in reads:
				pixel[0] += 80
		with mock.patch.object(pro_underside, "load_json", return_value=seed), self.assertRaisesRegex(ValueError, "optimus-prime-bash-solenoid.*underside do not hold it"):
			le_spatial.build_definition()

	def test_places_of_one_drawing_say_so(self) -> None:
		devices = {f"{device['id']}.effect": device for device in self.le["outputs"]}
		saying = {identifier for identifier, device in devices.items() if "This place rests on one factory drawing alone." in device.get("physical", {}).get("notes", "")}
		self.assertEqual(le_spatial.ONE_DRAWING, saying)
		report = load_json(le_spatial.REPORT_PATH)
		self.assertEqual(sorted(saying), report["single_drawing"])
		# Each is a drawn part: no place is the read of a printed number.
		self.assertTrue(all(report["placed_by"][identifier].split()[0] in ("point", "drawn") for identifier in saying))
		self.assertEqual("pinmame-spatial-blockers", report["format"])
		self.assertEqual(set(le_spatial.UNRESOLVED), {entry["placement"] for entry in report["unresolved_geometry"]})

	def test_every_placement_is_checked_or_explained(self) -> None:
		seed = self.seed("callouts")
		self.assertEqual(set(seed["excluded_checks"]), set(le_spatial.OTHER_CHECKS))
		self.assertFalse(set(seed["checks"]) & set(seed["excluded_checks"]))
		unlisted = set(self.places) - set(seed["checks"]) - set(seed["excluded_checks"])
		self.assertTrue(all(identifier.startswith("gi.master.") for identifier in unlisted), unlisted)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.le), seed["limit"])
		self.assertTrue(all(decision["agrees"] for decision in decisions["placements"].values()))
		self.assertEqual([], [identifier for identifier, decision in decisions["placements"].items() if decision["point"] == "label_beside"])

	def test_a_projection_without_a_note_is_refused(self) -> None:
		with mock.patch.dict(le_spatial.OUTPUT_NOTES, {61: "Beside the figure."}):
			with self.assertRaisesRegex(ValueError, "cannon-recoil.*projection"):
				le_spatial.build_definition()

	def test_a_changed_seed_is_refused(self) -> None:
		for name, path in (("callouts", le_spatial.CALLOUT_SEED_PATH), ("cameras", le_spatial.CAMERA_SEED_PATH), ("sockets", le_spatial.SOCKET_SEED_PATH), ("photographs", le_spatial.PHOTOGRAPH_SEED_PATH)):
			seed = self.seed(name)
			seed["note"] = "changed"
			with self.subTest(name):
				self.refuse(path, seed, "reviewed", reviewed=False)

	def test_swapped_devices_are_refused(self) -> None:
		cases = (
			(("switch", 4), ("switch", 10)),
			(("lamp", 49), ("lamp", 52)),
			(("lamp", 74), ("lamp", 75)),
			(("solenoid", 17), ("solenoid", 25)),
			(("solenoid", 4), ("solenoid", 5)),
		)
		for first, second in cases:
			places = {**le_spatial.PLACES, first: le_spatial.PLACES[second], second: le_spatial.PLACES[first]}
			with self.subTest(first=first, second=second), mock.patch.object(le_spatial, "PLACES", places):
				with self.assertRaises((ValueError, RuntimeError)):
					le_spatial.build_definition()

	def test_a_drawing_that_does_not_share_the_frame_is_refused(self) -> None:
		seed = self.seed("callouts")
		corner = next(control for control in seed["pages"]["p46"]["controls"] if "corner" in control)
		corner["pixel"][0] += 40
		self.refuse(le_spatial.CALLOUT_SEED_PATH, seed, "corners of the assembly drawing")

	def test_a_part_seen_elsewhere_than_drawn_is_refused(self) -> None:
		seed = self.seed("callouts")
		seed["pages"]["p46"]["parts"]["drop-target"][1] += 200
		self.refuse(le_spatial.CALLOUT_SEED_PATH, seed, "drop-target")

	def test_another_row_on_the_back_panel_is_refused(self) -> None:
		seed = self.seed("callouts")
		seed["back_panel"]["holes"].pop()
		self.refuse(le_spatial.CALLOUT_SEED_PATH, seed, "six bulb holes")
		seed = self.seed("callouts")
		seed["back_panel"]["holes"][2] = [sum(pair) / 2 for pair in zip(*seed["back_panel"]["holes"][1:3])]
		self.refuse(le_spatial.CALLOUT_SEED_PATH, seed, "row of the back panel")

	def test_a_moved_post_of_the_mini_playfield_is_refused(self) -> None:
		seed = self.seed("callouts")
		name = next(iter(seed["mini_playfield"]["held_out"]))
		seed["mini_playfield"]["held_out"][name][0] += 60
		self.refuse(le_spatial.CALLOUT_SEED_PATH, seed, "posts of the mini-playfield")

	def test_the_figures_of_other_makers_place_nothing(self) -> None:
		parts = self.seed("cameras")["parts"]
		for name in ("megatron-head", "megatron-lamp"):
			self.assertFalse(set(parts[name]["reads"]) & {"C", "E", "G"}, name)

	def test_retained_evidence(self) -> None:
		self.assertGreater(le_spatial.verify_retained(external_root("PINMAME_REVIEW_ARTIFACTS_ROOT")), 30)

	def test_retained_sale_photographs(self) -> None:
		import transformers_le_photographs as photographs

		external_root("PINMAME_MANUALS_ROOT")
		self.assertTrue(photographs.verify_external(ROOT))


class PhotoCameraTests(unittest.TestCase):
	def setUp(self) -> None:
		self.seed = load_json(ROOT / "tools/seeds/stern/transformers-pro-2011-cameras.json")
		self.objects = pro_spatial.table_objects()

	def test_a_known_point_is_recovered_from_two_views(self) -> None:
		size = (2048, 1536)
		cameras = [self.seed["photos"][key]["start"] for key in "AB"]
		point = [300.0, 700.0, -120.0]
		place, spread = photo_cameras.locate([(camera, size, photo_cameras.image_of(camera, size, point)) for camera in cameras], (952, 2164))
		self.assertAlmostEqual(300 / 952, place[0], 4)
		self.assertAlmostEqual(700 / 2164, place[1], 4)
		self.assertAlmostEqual(120, place[2], 1)
		self.assertLess(spread, 0.1)

	def test_wrong_reads_are_refused(self) -> None:
		photo = self.seed["photos"]["A"]
		control = next(iter(photo["controls"]))
		original = photo["reads"][control]
		photo["reads"][control] = [original[0] + 60, original[1]]
		with self.assertRaisesRegex(ValueError, "pixels from its image"):
			photo_cameras.evaluate(self.seed, self.objects)
		photo["reads"][control] = original
		photo["reads"]["cube"] = [photo["reads"]["cube"][0] + 80, photo["reads"]["cube"][1]]
		with self.assertRaisesRegex(ValueError, "cube"):
			photo_cameras.evaluate(self.seed, self.objects)

	def test_one_photograph_does_not_place_a_raised_part(self) -> None:
		self.seed["parts"]["sign-special"]["reads"] = {"A": "sign-special"}
		with self.assertRaisesRegex(ValueError, "two photographs"):
			photo_cameras.evaluate(self.seed, self.objects)

	def test_a_part_level_with_another_needs_it_on_the_same_photograph(self) -> None:
		size = (2048, 1536)
		camera = self.seed["photos"]["A"]["start"]
		place = photo_cameras.locate_level(camera, size, photo_cameras.image_of(camera, size, [300.0, 700.0, -120.0]), 120.0, (952, 2164))
		self.assertAlmostEqual(300 / 952, place[0], 4)
		self.assertAlmostEqual(700 / 2164, place[1], 4)
		part = {"reads": {"A": "sign-special"}, "level_with": "sign-extra-ball"}
		self.seed["parts"]["beside"] = part
		result = photo_cameras.evaluate(self.seed, self.objects)
		self.assertEqual(result["parts"]["sign-extra-ball"]["height"], result["parts"]["beside"]["height"])
		for change in ({"level_with": "nothing"}, {"reads": {"A": "sign-special", "B": "sign-special"}}):
			self.seed["parts"]["beside"] = {**part, **change}
			with self.subTest(change), self.assertRaisesRegex(ValueError, "it needs one read"):
				photo_cameras.evaluate(self.seed, self.objects)

	def test_a_part_with_two_ends_lies_between_them(self) -> None:
		apart = photo_cameras.evaluate(self.seed, self.objects)["parts"]
		first, second = (self.seed["parts"][name]["reads"] for name in ("sign-special", "sign-extra-ball"))
		self.seed["parts"]["both"] = {"ends": [first, second]}
		both = photo_cameras.evaluate(self.seed, self.objects)["parts"]["both"]
		for axis in "xy":
			self.assertAlmostEqual((apart["sign-special"][axis] + apart["sign-extra-ball"][axis]) / 2, both[axis], 2)

	def test_a_part_away_from_the_rear_edge_is_not_on_the_back_panel(self) -> None:
		self.seed["parts"]["sign-special"]["panel"] = True
		with self.assertRaisesRegex(ValueError, "back panel"):
			photo_cameras.evaluate(self.seed, self.objects)

	def test_the_same_image_twice_is_refused(self) -> None:
		self.seed["photos"]["B"]["image"]["sha256"] = self.seed["photos"]["A"]["image"]["sha256"]
		with self.assertRaisesRegex(ValueError, "same image"):
			photo_cameras.evaluate(self.seed, self.objects)


	def test_a_part_seen_elsewhere_on_other_photographs_is_refused(self) -> None:
		self.seed["parts"]["sign-extra-ball, other machines"]["agrees_with"] = "sign-special"
		with self.assertRaisesRegex(ValueError, "nearest to sign-extra-ball"):
			photo_cameras.evaluate(self.seed, self.objects)

	def test_a_published_position_away_from_its_part_is_refused(self) -> None:
		result = photo_cameras.evaluate(self.seed, self.objects)
		placements = drawing_callouts.placements_of(load_json(PRO_PATH))
		photo_cameras.check_placements(self.seed, result, placements)
		for identifier, position in (("lamp.megatron-top-58.emitter", self.objects["li3"]), ("device.megatron-flasher.emitter", self.objects["Bumper2"])):
			with self.subTest(identifier), self.assertRaisesRegex(ValueError, identifier):
				photo_cameras.check_placements(self.seed, result, {**placements, identifier: position})

	def test_two_positions_that_fit_better_swapped_are_refused(self) -> None:
		measured = [("a", (0.5, 0.5)), ("b", (0.5, 0.53))]
		photo_cameras.refuse_swaps(measured, {"a": (0.5, 0.51), "b": (0.5, 0.54)})
		with self.assertRaisesRegex(ValueError, "other way round"):
			photo_cameras.refuse_swaps(measured, {"a": (0.5, 0.54), "b": (0.5, 0.51)})


class LampSocketTests(unittest.TestCase):
	def setUp(self) -> None:
		self.seed = load_json(ROOT / "tools/seeds/stern/transformers-pro-2011-sockets.json")
		self.objects = pro_spatial.table_objects()

	def test_a_read_away_from_its_socket_is_refused(self) -> None:
		self.seed["sockets"]["b6"]["underside"][0] += 60
		with self.assertRaisesRegex(ValueError, "b6"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_one_read_may_not_serve_two_sockets(self) -> None:
		self.seed["sockets"]["b5"]["underside"] = self.seed["sockets"]["b6"]["underside"]
		with self.assertRaises(ValueError):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_few_controls_are_refused(self) -> None:
		self.seed["pages"]["underside"]["controls"] = self.seed["pages"]["underside"]["controls"][:5]
		with self.assertRaisesRegex(ValueError, "controls"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_a_nut_is_not_a_socket(self) -> None:
		self.seed["sockets"]["v1"]["bottom"] = [1231, 1370]
		with self.assertRaises((ValueError, TypeError)):
			lamp_sockets.evaluate(self.seed, self.objects)
		self.seed["sockets"]["v1"]["bottom"] = "socket-18"
		self.seed["pages"]["bottom"]["sockets"]["socket-18"] = [1231, 1300]
		with self.assertRaisesRegex(ValueError, "socket-18 lies on a nut"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_two_points_may_not_share_a_read(self) -> None:
		self.seed["points"]["switch.left-slingshot.upper"] = self.seed["points"]["switch.left-slingshot.lower"]
		with self.assertRaisesRegex(ValueError, "its read already belongs to"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_an_insert_away_from_its_lamp_is_refused(self) -> None:
		placements = drawing_callouts.placements_of(load_json(PRO_PATH))
		lamp_sockets.check_board(self.seed, self.objects, placements)
		with self.assertRaisesRegex(ValueError, "on the board"):
			lamp_sockets.check_board(self.seed, self.objects, {**placements, "lamp.roll-out-3.emitter": (0.5, 0.8)})

	def test_a_hole_without_a_drawn_or_photographed_socket_is_refused(self) -> None:
		del self.seed["sockets"]["v11"]["bottom"]
		with self.assertRaisesRegex(ValueError, "v11: no photograph or drawing"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_a_point_outside_the_controls_is_refused(self) -> None:
		page = self.seed["pages"]["wiring"]
		page["controls"] = [control for control in page["controls"] if "object" in control]
		with self.assertRaisesRegex(ValueError, "outside the controls"):
			lamp_sockets.evaluate(self.seed, self.objects)

	def test_extrapolated_sockets_say_so(self) -> None:
		sockets = lamp_sockets.evaluate(self.seed, self.objects)["sockets"]
		self.assertGreater(sockets["b4"]["beyond_controls"]["underside"], 0.3)
		self.assertEqual({}, sockets["y4"]["beyond_controls"])

	def test_a_socket_that_only_photographs_show_needs_controls_around_it(self) -> None:
		sockets = lamp_sockets.evaluate(self.seed, self.objects)["sockets"]
		self.assertNotIn("board", sockets["x1"]["beyond_controls"])
		self.assertLess(sockets["x1"]["bracket_offset"], 0.02)
		board = self.seed["pages"]["board"]
		control = board["controls"].pop()
		self.assertEqual("gi65", control["object"])
		with self.assertRaisesRegex(ValueError, "x1: .*outside the controls of the board"):
			lamp_sockets.evaluate(self.seed, self.objects)
		board["controls"].append(control)
		for name in [name for name in self.seed["sockets"] if name[0] in "bv" and "bottom" in self.seed["sockets"][name]]:
			self.seed["sockets"][name].pop("underside", None)
		with self.assertRaisesRegex(ValueError, "x1: .*none surrounds it"):
			lamp_sockets.evaluate(self.seed, self.objects)


if __name__ == "__main__":
	unittest.main()

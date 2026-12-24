from __future__ import annotations

import json
import hashlib
import importlib.util
import os
import re
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LE_PATH = ROOT / "machines" / "partial" / "stern" / "x-men-limited-edition-2012.json"
PRO_PATH = ROOT / "machines" / "partial" / "stern" / "x-men-pro-2012.json"
EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "x-men-limited-edition-boot-start.json"
PRO_SPATIAL_AUDIT_PATH = ROOT / "reports" / "spatial" / "stern" / "x-men-pro-2012.json"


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


class XMenDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.le = load_json(LE_PATH)
		cls.pro = load_json(PRO_PATH)
		cls.evidence = load_json(EVIDENCE_PATH)

	def test_pro_lacks_its_back_panel_and_limited_edition_has_one_open_question(self) -> None:
		self.assertEqual(2, self.le["schema_version"])
		self.assertEqual("partial", self.le["coverage"]["status"])
		self.assertEqual(["spatial_placement", "unresolved_conflicts"], self.le["coverage"]["missing"])
		self.assertEqual({"spatial_placement": "conflicted"}, {name: value for name, value in self.le["coverage"]["dimensions"].items() if value != "validated"})
		self.assertEqual(["conflict.disc-flasher-pairs"], [conflict["id"] for conflict in self.le["conflicts"]])
		self.assertEqual(2, self.pro["schema_version"])
		self.assertEqual("partial", self.pro["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.pro["coverage"]["missing"])
		self.assertEqual([], self.pro["conflicts"])
		for definition in (self.le, self.pro):
			self.assertEqual("complete", definition["knowledge"]["status"])
		self.assertFalse((ROOT / "machines" / "author-ready" / "stern" / "x-men-limited-edition-2012.json").exists())
		self.assertFalse((ROOT / "machines" / "author-ready" / "stern" / "x-men-pro-2012.json").exists())
		self.assertEqual(
			{"width": 952, "height": 2115, "units": "vpx", "provenance": {"status": "validated", "source_refs": ["vpx-table.x-men-le-vpw-1.0"]}},
			self.le["machine"]["playfield"],
		)

	def test_le_vpx_cache_is_byte_identical_and_review_artifacts_are_retained(self) -> None:
		sources = {source["id"]: source for source in self.le["sources"]}
		source_root = external_root("PINMAME_VPX_SOURCES_ROOT") / "stern" / "x-men-limited-edition-2012" / "source"
		review_root = external_root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "stern" / "x-men-limited-edition-2012"
		for source_id in ("vpx-table.x-men-le-vpw-1.0", "vpx-table.x-men-le-v2.0.1", "vpx-table.x-men-le-v2.2.7a-test"):
			path = source_root / sources[source_id]["original_filename"]
			self.assertTrue(path.is_file(), path)
			digest = hashlib.sha256()
			with path.open("rb") as stream:
				for chunk in iter(lambda: stream.read(1024 * 1024), b""):
					digest.update(chunk)
			self.assertEqual(sources[source_id]["sha256"], digest.hexdigest())
		self.assertTrue((review_root / "spatial-candidates-vpw-v1.0.json").is_file())
		self.assertTrue((source_root.parent / "extraction" / "VPW_v1.0").is_dir())

	def test_changed_xmen_files_contain_no_developer_absolute_paths(self) -> None:
		for path in (
			ROOT / "knowledge" / "stern" / "x-men-limited-edition-2012.md",
			ROOT / "knowledge" / "stern" / "x-men-pro-2012.md",
			LE_PATH,
			ROOT / "machines" / "partial" / "stern" / "x-men-pro-2012.json",
			PRO_SPATIAL_AUDIT_PATH,
			ROOT / "tests" / "test_xmen.py",
			ROOT / "tools" / "curate_xmen.py",
			ROOT / "tools" / "curate_xmen_le_spatial.py",
		):
			self.assertNotRegex(path.read_text(encoding="utf-8"), re.compile(r"(?i)\b[a-z]:[\\/]"), path)

	def test_editions_split_every_supported_xmen_driver(self) -> None:
		limited_edition = {driver["id"] for driver in self.le["drivers"]}
		pro = {driver["id"] for driver in self.pro["drivers"]}
		self.assertEqual({"xmn_102", "xmn_120h", "xmn_121h", "xmn_122h", "xmn_123h", "xmn_124h", "xmn_130h", "xmn_150h", "xmn_151h", "xmn_151hc"}, limited_edition)
		self.assertEqual({"xmn_100", "xmn_104", "xmn_105", "xmn_130", "xmn_150", "xmn_151", "xmn_151c"}, pro)
		self.assertFalse(limited_edition & pro)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("xmn_")}, limited_edition | pro)

	def test_switch_inventory_is_complete_and_marks_le_only_hardware(self) -> None:
		for definition in (self.le, self.pro):
			switches = bindings(definition, "inputs", "pinmame.input.switch")
			self.assertEqual(set(range(1, 73)) | set(range(81, 89)) | set(range(-7, 1)), set(switches))
			self.assertEqual(set(range(1, 9)), set(bindings(definition, "inputs", "pinmame.input.dip")))
			self.assertTrue(switches[83]["normally_closed"])
			self.assertTrue(switches[81]["normally_closed"])
		self.assertEqual("Iceman home", bindings(self.le, "inputs", "pinmame.input.switch")[34]["label"])
		self.assertEqual("Right Nightcrawler down", bindings(self.le, "inputs", "pinmame.input.switch")[56]["label"])
		pro_switches = bindings(self.pro, "inputs", "pinmame.input.switch")
		self.assertTrue(all(pro_switches[address]["availability"] == "unused" for address in (12, 34, 35, 50, 51, 56)))

	def test_le_main_auxiliary_and_virtual_outputs_are_distinct(self) -> None:
		outputs = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual(set(range(1, 34)) | set(range(51, 59)), set(outputs))
		self.assertEqual("virtual", outputs[33]["kind"])
		self.assertNotIn("wiring", outputs[33])
		self.assertEqual("Q41", outputs[51]["wiring"]["driver_transistor"])
		self.assertEqual("Q48", outputs[58]["wiring"]["driver_transistor"])
		self.assertEqual("ORG-BLU", outputs[56]["wiring"]["control_wire"])
		self.assertEqual("Iceman ramp motor", outputs[27]["label"])
		self.assertEqual("Disc motor power", outputs[23]["label"])

	def test_le_lamp_matrix_and_gi_are_complete(self) -> None:
		lamps = bindings(self.le, "outputs", "pinmame.output.lamp")
		self.assertEqual(set(range(1, 81)), set(lamps))
		expected_unused = set(range(1, 17)) | {44, 61, 62, 64}
		self.assertEqual(expected_unused, {address for address, lamp in lamps.items() if lamp["availability"] == "unused"})
		self.assertEqual("Dark Phoenix", lamps[45]["label"])
		self.assertEqual("Magneto green", lamps[65]["label"])
		self.assertEqual({0}, set(bindings(self.le, "outputs", "pinmame.output.gi")))

	def test_custom_mechanisms_capture_sensor_and_actuator_causality(self) -> None:
		mechanisms = {item["id"]: item for item in self.le["mechanisms"]}
		self.assertEqual(["device.magneto-magnet", "device.disc-motor-power"], mechanisms["mechanism.magneto-disc"]["actuators"])
		self.assertIn("no index or home switch exists", mechanisms["mechanism.magneto-disc"]["behavior"])
		self.assertEqual(["switch.iceman-home", "switch.iceman-away"], mechanisms["mechanism.iceman-ramp"]["sensors"])
		self.assertEqual([["switch.iceman-home"], ["switch.iceman-away"]], [position["sensors"] for position in mechanisms["mechanism.iceman-ramp"]["positions"]])
		self.assertEqual([], mechanisms["mechanism.left-nightcrawler"]["positions"][1]["sensors"])
		self.assertIn("mechanically", mechanisms["mechanism.left-nightcrawler"]["behavior"])
		self.assertIn("255 minus the output value", mechanisms["mechanism.color-gi"]["behavior"])
		self.assertEqual(["switch.center-lock-1-bottom", "switch.center-lock-2", "switch.center-lock-3", "switch.center-lock-4-top"], mechanisms["mechanism.center-lock"]["sensors"])

	def test_pro_excludes_le_auxiliary_devices_and_preserves_known_difference(self) -> None:
		outputs = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		self.assertEqual(set(range(1, 34)), set(outputs))
		self.assertEqual("virtual", outputs[33]["kind"])
		self.assertNotIn("wiring", outputs[33])
		self.assertEqual("Wolverine magnet", outputs[32]["label"])
		self.assertFalse(set(range(51, 59)) & set(outputs))
		mechanisms = {item["id"] for item in self.pro["mechanisms"]}
		self.assertFalse({"mechanism.iceman-ramp", "mechanism.left-nightcrawler", "mechanism.right-nightcrawler", "mechanism.magneto-disc", "mechanism.color-gi"} & mechanisms)

	def test_pro_lamp_matrix_is_complete_semantic_and_hash_locked(self) -> None:
		lamps = bindings(self.pro, "outputs", "pinmame.output.lamp")
		self.assertEqual(set(range(1, 81)), set(lamps))
		expected_used = {1, 59, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 60, 61, 62, 65, 66, 67, 68, 69, 70, 71}
		self.assertEqual("optional", lamps[2]["availability"])
		self.assertEqual(expected_used, {address for address, lamp in lamps.items() if lamp["availability"] == "used"})
		self.assertEqual("Left ramp entrance", lamps[11]["label"])
		self.assertEqual("Right two-bank bottom", lamps[49]["label"])
		self.assertEqual("Bottom pop bumper", lamps[62]["label"])
		self.assertEqual("used", lamps[59]["availability"])
		self.assertEqual("validated", lamps[59]["provenance"]["status"])
		self.assertEqual("Left eject top", lamps[59]["label"])
		self.assertIn("f59b", lamps[59]["physical"]["notes"])
		self.assertNotIn("location", lamps[59]["physical"])
		self.assertEqual("validated", lamps[49]["spatial"]["status"])
		sources = {source["id"]: source for source in self.pro["sources"]}
		self.assertEqual("00784b76eb35991d4bb4b13939862f67506f06cb017426668d57a66ded8829d8", sources["vpx-table.x-men-pro-physmod5"]["sha256"])

	def test_pro_selected_manual_review_artifacts_are_hash_locked(self) -> None:
		root = external_root("PINMAME_MANUALS_ROOT") / "by-machine" / "stern.x-men-pro-limited-edition.2012" / "primetime-amusements" / "extracted"
		expected_renders = {
			"page-056.png": (493289, "4570d89f3d7fd35ab9957336e92270fc3888e55a12669d265233f633f5b7323c"),
			"page-057.png": (539057, "f7f970c003b56e048d3ea744b7a2b75fe7feeaea6aa655bd72586c503359a30f"),
			"page-058.png": (342231, "cf70a3b5455f6bf8f0eba84749ed000cf532e80d4b5a3219231a7cad6c2b49b5"),
			"page-059.png": (365760, "ecc488adf364b9447f9ef43fa9140c0e5def1de8d15db410b558217e3166f9b7"),
			"page-060.png": (290727, "15bb165e604bc9839a4cee9c6a66f0cb7b3a8c265311d4f40334bef98bc44f73"),
			"page-061.png": (481891, "45b714f85813592f5599da964f74421539106c2cd684cbec3365f2ec972c0580"),
			"page-062.png": (79570, "9a399dd617d684313adcb50786fb970d2509b496bbed9a757bed3e7e0857f3df"),
			"page-109.png": (278677, "1e086f5c459a3f0f10b3063aa132eb8ea1894f3003c328268dc13481dca12b38"),
			"page-110.png": (286150, "c58b6c0cb5ad52cffb13355f631688087c59cc4bb4eaeff8f9a73368f3b4a805"),
			"page-111.png": (273435, "38081cfe6492152210d0f7c0995843a900378de322ea7ce44cc0f3c8f4d9842e"),
		}
		for name, (size, expected_hash) in expected_renders.items():
			path = root / "rendered-pages" / name
			self.assertEqual(size, path.stat().st_size, path)
			self.assertEqual(expected_hash, hashlib.sha256(path.read_bytes()).hexdigest(), path)
		ocr_path = root / "ocr-selected" / "pages-056-062-109-111.md"
		self.assertEqual(3180, ocr_path.stat().st_size)
		self.assertEqual("1b194820180e5a7a90b573cebff45de2c48b8354d298557b8aa210c76d1ac755", hashlib.sha256(ocr_path.read_bytes()).hexdigest())

	def test_sources_and_exact_rom_run_are_hash_locked(self) -> None:
		sources = {source["id"]: source for source in self.le["sources"]}
		self.assertNotIn("manual.x-men-pro-le.2012", sources)
		self.assertEqual("d793836fefab6c0de53463943e36245c7ed800d5ca86675e3c2b2f46df693643", sources["manual.x-men-pro-le.2012.high-resolution"]["sha256"])
		self.assertIn("page 60 lacks a Q18 X2 marker", sources["manual.x-men-pro-le.2012.high-resolution"]["locator"])
		excerpts = {excerpt["id"]: excerpt for excerpt in sources["manual.x-men-pro-le.2012.high-resolution"]["excerpts"]}
		magneto = excerpts["excerpt.x-men.magneto-disc-coil-locations"]
		self.assertEqual("b625823903a591e08cdf9039e4db748a16181cc8502139433242c57880e273c2", magneto["sha256"])
		self.assertEqual("ebec8fc15f256805cdeb96e5729756949ba6644beb5f90be4379baee12ae8cef", magneto["image_sha256"])
		for key, digest in (("path", magneto["sha256"]), ("image", magneto["image_sha256"])):
			self.assertEqual(digest, hashlib.sha256((ROOT / magneto[key]).read_bytes()).hexdigest())
		self.assertEqual("6d445e52398640bd35a498553bb0ba32f1b9ce23e2964d0694c18ff2e9225650", sources["vpx.x-men-le-vpw-1.0.6"]["sha256"])
		runtime = self.evidence["runtime"]
		self.assertEqual("xmn_151h", runtime["game"])
		self.assertEqual("cc8069743e6a0f45c3b310c0804230241739b5cf8c51f0481d96810f9edab5be", runtime["rom_archive_sha256"])
		self.assertEqual("72730b25d7cec239eac1d8df6039f0c465e2c729070d49acebec8d22aa5cb61c", runtime["raw_runs"][0]["sha256"])
		self.assertEqual([{"depth": 4, "height": 32, "type": 14, "width": 128}], runtime["observations"]["display_layouts_seen"])

	def test_bindings_are_unique_within_each_controller_group(self) -> None:
		for definition in (self.le, self.pro):
			for collection in (definition["inputs"], definition["outputs"]):
				bindings_seen = [(item["binding"]["group"], item["binding"]["device"]) for item in collection]
				self.assertEqual(len(bindings_seen), len(set(bindings_seen)))

	def test_base_and_spatial_curators_share_byte_stable_canonical_le_generation(self) -> None:
		base_spec = importlib.util.spec_from_file_location("curate_xmen_ordering_test", ROOT / "tools" / "curate_xmen.py")
		self.assertIsNotNone(base_spec)
		self.assertIsNotNone(base_spec.loader)
		base_module = importlib.util.module_from_spec(base_spec)
		base_spec.loader.exec_module(base_module)
		spec = importlib.util.spec_from_file_location("curate_xmen_le_spatial_regeneration_test", ROOT / "tools" / "curate_xmen_le_spatial.py")
		self.assertIsNotNone(spec)
		self.assertIsNotNone(spec.loader)
		spatial_module = importlib.util.module_from_spec(spec)
		spec.loader.exec_module(spatial_module)

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			spatial_module.generate(root=root)
			paths = [root / "machines" / "partial" / "stern" / "x-men-limited-edition-2012.json", root / "knowledge" / "stern" / "x-men-limited-edition-2012.md"]
			spatial_first = [path.read_bytes() for path in paths]
			spatial_module.generate(root=root)
			self.assertEqual(spatial_first, [path.read_bytes() for path in paths])

			base_module.ROOT = root
			base_module.main()
			self.assertEqual(spatial_first, [path.read_bytes() for path in paths])
			self.assertEqual([LE_PATH.read_bytes(), (ROOT / "knowledge" / "stern" / "x-men-limited-edition-2012.md").read_bytes()], spatial_first)
			pro_paths = [root / "machines" / "partial" / "stern" / "x-men-pro-2012.json", root / "knowledge" / "stern" / "x-men-pro-2012.md", root / "reports" / "spatial" / "stern" / "x-men-pro-2012.json"]
			pro_first = [path.read_bytes() for path in pro_paths]
			self.assertEqual([PRO_PATH.read_bytes(), (ROOT / "knowledge" / "stern" / "x-men-pro-2012.md").read_bytes(), PRO_SPATIAL_AUDIT_PATH.read_bytes()], pro_first)
			base_module.main()
			self.assertEqual(spatial_first, [path.read_bytes() for path in paths])
			self.assertEqual(pro_first, [path.read_bytes() for path in pro_paths])
			self.assertFalse((root / "machines" / "author-ready" / "stern" / "x-men-limited-edition-2012.json").exists())


if __name__ == "__main__":
	unittest.main()

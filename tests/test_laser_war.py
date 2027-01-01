from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import aimed_lamps  # noqa: E402
import build_laser_war_runtime_evidence as builder  # noqa: E402
import curate_laser_war as curator  # noqa: E402
import laser_war_spatial as spatial  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.laser-war.1987"
DEFINITION_PATH = ROOT / "machines/author-ready/data-east/laser-war-1987.json"
SEED_PATH = ROOT / "tools/seeds/data-east/laser-war-1987.json"
MANIFEST_PATH = ROOT / "tools/seeds/data-east/laser-war-1987-extraction-manifest.json"
READINGS_PATH = ROOT / "tools/seeds/data-east/laser-war-1987-service-readings.json"
REPORT_PATH = ROOT / "reports/spatial/data-east/laser-war-1987.json"
KNOWLEDGE_PATH = ROOT / "knowledge/data-east/laser-war-1987.md"
RUNTIME_PATH = ROOT / "evidence/runtime/data-east/laser-war-service-walk.json"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
DRIVERS = {"lwar_a83", "lwar_a81", "lwar_e90"}

# Independent fixtures, transcribed from the manual's charts and the wiring pages.
UNUSED_SWITCHES = {8, 16, 28, *range(53, 65)}
PROGRAM_SWITCHES = {17: "LEFT KICKBCK", 29: "RAMP", 46: "RIGHT EOS", 47: "LEFT EOS"}
# public address -> (transistor, coil wire, pin, trigger pin, switch, label, number on the wiring page)
SPECIAL = {
	17: ("Q11", "BLU-BRN", "CN19-7", "CN18-5", 43, "Red Pop Bumper", "L17"), 18: ("Q9", "BLU-RED", "CN19-4", "CN18-3", 44, "Yellow Pop Bumper", "L18"), 19: ("Q8", "BLU-ORN", "CN19-3", "CN18-2", 45, "Blue Pop Bumper", "L19"),
	20: ("Q10", "BLU-YEL", "CN19-6", "CN18-4", 15, "Left Slingshot", "L20"), 21: ("Q12", "BLU-GRN", "CN19-8", "CN18-8", 14, "Right Slingshot", "L21"),
}
FLASHES = {1: 4, **{number: 2 for number in (2, 3, 4, 5, 6, 7, 8, 25, 26)}}
MORE_THAN_ONE = {"coil.driver-6": 2, "coil.driver-7": 2, "coil.driver-8": 2, "coil.driver-11": 29, "coil.driver-25": 2, "coil.driver-26": 2, "lamp.matrix-41": 2, "switch.matrix-14": 2, "switch.matrix-15": 2, "switch.matrix-21": 2}


def load_json(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		for block in iter(lambda: stream.read(1024 * 1024), b""):
			digest.update(block)
	return digest.hexdigest()


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class LaserWarDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.sources = {item["id"]: item for item in cls.definition["sources"]}
		cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
		cls.mechanisms = {item["id"].removeprefix("mechanism."): item for item in cls.definition["mechanisms"]}

	def point(self, devices: dict[int, dict], number: int, index: int = 0) -> tuple[float, float]:
		place = devices[number]["spatial"]["placements"][index]
		return place["x"], place["y"]

	def test_identity_drivers_and_coverage(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, "Laser War", 1987, 1415, "G5one-MQY5V"), tuple(machine[key] for key in ("id", "name", "year", "ipdb_id", "opdb_id")))
		self.assertEqual({"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		drivers = {item["id"]: item for item in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertNotIn("clone_of", drivers["lwar_a83"])
		self.assertEqual({"lwar_a83"}, {drivers[name]["clone_of"] for name in ("lwar_a81", "lwar_e90")})
		rows = {item["id"]: item for item in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
		self.assertEqual({(MACHINE_ID, "machines/author-ready/data-east/laser-war-1987.json")}, {(rows[name]["machine_id"], rows[name]["definition"]) for name in DRIVERS})
		self.assertFalse((ROOT / "machines/partial/data-east/laser-war-1987.json").exists())

	def test_full_address_enumeration(self) -> None:
		self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(self.switches))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 21, 7), (3, 29, 7), (4, 20, 1), (5, 28, 1), (6, 0, 1), (7, 8, 1)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {number for number, item in self.switches.items() if item["availability"] == "unused"})
		self.assertEqual({"used"}, {item["availability"] for item in self.lamps.values()})
		self.assertEqual({22, 24, *range(30, 45), 49, 50}, {number for number, item in self.solenoids.items() if item["availability"] == "unused"})
		self.assertFalse(any(item["availability"] == "unknown" for item in [*self.switches.values(), *self.solenoids.values()]))
		self.assertEqual({-6}, {number for number, item in self.switches.items() if item.get("normally_closed")})
		self.assertEqual({10, 11, 12}, {number for number, item in self.switches.items() if item.get("initial_active")})

	def test_lamps_1_and_2_follow_the_program_and_the_game(self) -> None:
		self.assertEqual(("Match", "Ball in Play"), (self.lamps[1]["label"], self.lamps[2]["label"]))
		names = load_json(READINGS_PATH)["english"]["lamp_test"]
		self.assertEqual(("MATCH", "BALL IN PLAY"), (names["1"], names["2"]))
		self.assertIn("2 is Ball in Play", load_json(RUNTIME_PATH)["runtime"]["observations"]["runs"]["lwar-a83-gameplay"]["note"])

	def test_program_names_stand_in_the_notes(self) -> None:
		names = load_json(READINGS_PATH)["english"]
		for section, devices in (("switch_test", self.switches), ("lamp_test", self.lamps), ("coil_test", self.solenoids)):
			for number, name in names[section].items():
				self.assertIn(f"`{name}`", devices[int(number)]["physical"]["notes"], (section, number))
		for number, name in PROGRAM_SWITCHES.items():
			self.assertIn(name, self.switches[number]["physical"]["notes"])

	def test_switched_coils_by_transistor_and_switch(self) -> None:
		for number, (transistor, wire, pin, trigger, switch, label, printed) in SPECIAL.items():
			item = self.solenoids[number]
			self.assertEqual((label, transistor, wire, pin, trigger), (item["label"], *(item["wiring"][key] for key in ("driver_transistor", "drive_wire", "drive_connection", "control_connection"))), number)
			self.assertIn({"namespace": "manual.address", "value": printed}, item["aliases"])
			self.assertIn("always reads 0", item["physical"]["notes"])
			self.assertIn(f"The pairing of {transistor} with public {number} is a convention of this project", item["physical"]["notes"])
			self.assertIn(f"the coil at {number}.", self.switches[switch]["physical"]["notes"])
			self.assertIn(f"fires it from switch {switch}.", item["physical"]["notes"])
			self.assertIn(([f"coil.driver-{number}"], [f"switch.matrix-{switch}"]), [(m["actuators"], m["sensors"]) for m in self.mechanisms.values()])
			# The coil stands at the contact that fires it.
			contacts = [self.point(self.switches, switch, n) for n in range(len(self.switches[switch]["spatial"]["placements"]))]
			x, y = self.point(self.solenoids, number)
			self.assertLess(min(abs(x - a) + abs(y - b) for a, b in contacts), 0.12, number)
		self.assertEqual(("virtual", "unused", "Q13"), (self.solenoids[22]["kind"], self.solenoids[22]["availability"], self.solenoids[22]["wiring"]["driver_transistor"]))

	def test_no_special_line_appears_in_the_runs(self) -> None:
		for name, run in load_json(RUNTIME_PATH)["runtime"]["observations"]["runs"].items():
			self.assertFalse(set(range(17, 23)) & set(run["solenoid_addresses_seen"]), name)

	def test_flash_lamps_and_relays(self) -> None:
		self.assertEqual({*FLASHES, 27, 28}, {number for number, item in self.solenoids.items() if item["kind"] == "flasher"})
		for number, count in FLASHES.items():
			self.assertEqual(count, self.solenoids[number]["physical"]["quantity"], number)
		self.assertEqual(("relay", "gi", "relay", "coil"), tuple(self.solenoids[number]["kind"] for number in (10, 11, 15, 29)))
		self.assertEqual({f"coil.driver-{number}" for number in range(25, 30)}, {item["destination"] for item in self.definition["relationships"] if item["source"] == "coil.driver-10"})
		self.assertEqual(["CN12-2", "CN12-4"], [self.solenoids[number]["wiring"]["drive_connection"] for number in (10, 11)])
		self.assertIn("all general illumination is dark", self.solenoids[11]["physical"]["notes"])

	def test_matrix_wires(self) -> None:
		drives = {(number - 1) // 8: item["wiring"]["drive_connection"] for number, item in self.lamps.items()}
		returns = {(number - 1) % 8: item["wiring"]["return_connection"] for number, item in self.lamps.items()}
		self.assertEqual([f"CN7-{pin}" for pin in (1, 2, 3, 4, 6, 7, 8, 9)], [drives[n] for n in range(8)])
		self.assertEqual([f"CN6-{pin}" for pin in (1, 2, 3, 5, 6, 7, 8, 9)], [returns[n] for n in range(8)])
		for devices, excerpt in ((self.switches, "switch-matrix"), (self.lamps, "lamp-matrix")):
			text = (EXCERPTS / f"{excerpt}.md").read_text(encoding="utf-8")
			for number in range(1, 65):
				self.assertIn(devices[number]["wiring"]["drive_wire"], text)
				self.assertIn(devices[number]["wiring"]["return_wire"], text)

	def test_service_buttons_and_flipper_copies(self) -> None:
		# The cabinet page prints FOR (CLOSED) and REV (OPENED).
		self.assertEqual((False, True), (self.switches[-7]["normally_closed"], self.switches[-6]["normally_closed"]))
		for copy, button, side in ((46, 82, "right"), (47, 84, "left")):
			self.assertEqual("cabinet_or_service", self.switches[copy]["spatial"]["reason"])
			self.assertIn(f"copy public {button} into this address", self.switches[copy]["physical"]["notes"])
			self.assertEqual([f"flipper.lower.{side}.button"], self.switches[copy]["roles"])

	def test_places_agree_with_the_ball_path(self) -> None:
		ids = [place["id"] for kind in ("inputs", "outputs") for item in self.definition[kind] for place in item["spatial"].get("placements", [])]
		self.assertEqual((160, 160), (len(ids), len(set(ids))))
		devices = {item["id"]: item for kind in ("inputs", "outputs") for item in self.definition[kind]}
		self.assertEqual(MORE_THAN_ONE, {name: len(item["spatial"]["placements"]) for name, item in devices.items() if len(item["spatial"].get("placements", [])) > 1})
		self.assertEqual({"validated", "not_applicable"}, {item["spatial"]["status"] for item in devices.values()})
		y = lambda number: self.point(self.switches, number)[1]  # noqa: E731
		self.assertTrue(y(25) < y(26) < y(27), "red lane")
		self.assertTrue(y(33) < y(34) < y(51), "yellow lane")
		self.assertLess(y(38), y(39), "blue eject behind its star")
		for bank in ((22, 23, 24), (30, 31, 32), (35, 36, 37)):
			for switch, lamp in zip(bank, {22: (16, 17, 18), 30: (24, 25, 26), 35: (32, 33, 34)}[bank[0]]):
				a, b = self.point(self.switches, switch), self.point(self.lamps, lamp)
				self.assertLess(abs(a[0] - b[0]) + abs(a[1] - b[1]), 0.1, switch)
		self.assertEqual([["switch.matrix-10"], ["switch.matrix-11"], ["switch.matrix-12"]], [item["sensors"] for item in self.mechanisms["ball-trough"]["positions"]])
		xs = [self.point(self.switches, number)[0] for number in (10, 11, 12)]
		self.assertEqual(sorted(xs), xs)

	def test_placement_build_refuses_changed_or_weak_evidence(self) -> None:
		with mock.patch.object(spatial, "CAMERAS_SHA", ""), self.assertRaisesRegex(RuntimeError, "absent or changed"):
			spatial.raised_rows(ROOT)
		weak = spatial.camera_seed(ROOT)
		weak["stability"]["parts"]["cannon-cover"]["mixed"] = weak["limit"] + 0.001
		with mock.patch.object(spatial, "camera_seed", return_value=weak), self.assertRaisesRegex(RuntimeError, "cannon-cover: it moves farther"):
			spatial.raised_rows(ROOT)
		with mock.patch.object(spatial, "drawn", return_value={"dome-blue-right": (0.8, 0.383)}), self.assertRaisesRegex(RuntimeError, "dome-blue-right: the coil location drawing"):
			spatial.raised_rows(ROOT)

	def test_lamp_in_the_barrel_stands_at_its_mounting(self) -> None:
		(place,), (cover,) = self.lamps[49]["spatial"]["placements"], self.lamps[9]["spatial"]["placements"]
		self.assertLess(abs(place["x"] - cover["x"]) + abs(place["y"] - cover["y"]), 0.005)
		for text in ("a projection of the emitter", "0.092 (machine 195043)"):
			self.assertIn(text, self.lamps[49]["physical"]["notes"])
		measured = aimed_lamps.measure(spatial.CANNON)
		self.assertGreater(measured["lamps"]["49"]["apart"], 0.08)
		self.assertLessEqual(measured["mounts"]["cover screw"]["play"]["apart"], measured["limit"])

	def test_back_panel_lenses_agree_machine_by_machine(self) -> None:
		found = spatial.panel(ROOT)
		for key in ("ad-140894-3", "archive-254e2675a91c", "ad-195043-21", "ad-162015-3"):
			for lens, item in found[key]["lenses"].items():
				self.assertLessEqual(item["from_place"], 0.02, (key, lens))
		for change in ("foot", "places", "agree"):
			weak = spatial.camera_seed(ROOT)
			if change == "foot":
				for read in weak["panel"]["foot"]["ad-140894-3"]:
					read["first"] += 60
					read["second"] += 60
			elif change == "places":
				weak["panel"]["places"]["lens-right"]["apart"] = 0.021
			else:
				weak["panel"]["agree"] = ["ad-140894-3"]
			with self.subTest(change), mock.patch.object(spatial, "camera_seed", return_value=weak), self.assertRaisesRegex(RuntimeError, "panel"):
				spatial.raised_rows(ROOT)

	def test_excerpts_exist_and_hashes_match(self) -> None:
		excerpts = [excerpt for source in self.definition["sources"] for excerpt in source.get("excerpts", [])]
		self.assertEqual({path.name for path in EXCERPTS.iterdir()}, {Path(excerpt["path"]).name for excerpt in excerpts})
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], sha256(ROOT / excerpt["path"]), excerpt["id"])
		self.assertEqual(sha256(RUNTIME_PATH), self.sources["runtime.laser-war.service-walk"]["sha256"])

	def test_manifest_canonical_digest(self) -> None:
		manifest = load_json(MANIFEST_PATH)
		self.assertEqual((2927, 163816471), (manifest["file_count"], manifest["total_bytes"]))
		canonical = json.dumps({key: value for key, value in manifest.items() if key != "manifest_sha256"}, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
		self.assertEqual(manifest["manifest_sha256"], hashlib.sha256(canonical).hexdigest())
		self.assertEqual(sha256(MANIFEST_PATH), self.sources["vpx-extraction.laser-war-vr-2-0"]["sha256"])

	def test_no_other_machine_identity_leaks(self) -> None:
		catalog = load_json(ROOT / "catalog/pinmame.json")
		text = "\n".join(path.read_text(encoding="utf-8") for path in (DEFINITION_PATH, REPORT_PATH, KNOWLEDGE_PATH)).casefold()
		tokens = set(re.findall(r"[a-z0-9_]+", text))
		self.assertEqual(set(), tokens & {item["id"].casefold() for item in catalog["drivers"] if item["id"] not in DRIVERS and re.search(r"[0-9_]", item["id"])})
		self.assertEqual(set(), set(re.findall(r"[a-z0-9]+(?:[.-][a-z0-9]+)+", text)) & {item["id"].casefold() for item in catalog["machines"] if item["id"] != MACHINE_ID})

	def test_seed_is_byte_identical_and_curator_check_is_clean(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())
		curator.check()


class LaserWarExternalEvidenceTests(unittest.TestCase):
	def root(self, variable: str) -> Path:
		if not os.environ.get(variable):
			self.skipTest(f"{variable} is not configured")
		return Path(os.environ[variable])

	def test_retained_table_photographs_and_rom_listing(self) -> None:
		review = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		spatial.verify_external(ROOT, lambda name: Path(value) if (value := os.environ.get(name)) else None)
		self.assertEqual(curator.ROM_SCAN_SHA256, sha256(review / MACHINE_ID / "rom-scan-20270101/pia-control-registers.txt"))

	def test_camera_parts_stay_put_with_every_lens_and_reader(self) -> None:
		self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		measured, recorded = spatial.stable(ROOT), spatial.camera_seed(ROOT)["stability"]["parts"]
		self.assertEqual(set(recorded), set(measured))
		for name, values in recorded.items():
			for key in ("worst", "mixed"):
				self.assertAlmostEqual(values[key], measured[name][key], delta=0.0011, msg=(name, key))

	def test_back_panel_lenses_stay_put_with_every_lens_and_reader(self) -> None:
		self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		measured, recorded = spatial.panel_stable(ROOT), spatial.camera_seed(ROOT)["panel"]["places"]
		self.assertEqual(set(recorded), set(measured))
		for lens, values in recorded.items():
			for key, value in values.items():
				self.assertAlmostEqual(value, measured[lens][key], delta=0.0011, msg=(lens, key))

	def test_retained_manuals(self) -> None:
		folder = self.root("PINMAME_MANUALS_ROOT") / "by-machine" / MACHINE_ID
		for path, digest in ((folder / "ipdb" / curator.MANUAL_FILE, curator.MANUAL_SHA256), (folder / "ipdb" / curator.WIRING_FILE, curator.WIRING_SHA256), (folder / "pinballrebel/Data_East_Laser_War_Tech_Chart.pdf", curator.CHART_SHA256)):
			self.assertEqual(digest, sha256(path), path.name)

	def test_builder_rejects_a_reading_shifted_onto_its_neighbour(self) -> None:
		run, _ = builder.load_run(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"), "lwar_a83")
		readings, titles = load_json(READINGS_PATH)["english"], builder.TITLES["english"]
		builder.walk(run, readings, titles)
		for section in ("switch_test", "lamp_test", "coil_test"):
			keys = list(readings[section])
			for previous, current in zip(keys, keys[1:]):
				if builder.folded(readings[section][previous]) == builder.folded(readings[section][current]):
					continue
				changed = json.loads(json.dumps(readings))
				changed[section][current] = readings[section][previous]
				with self.assertRaises(ValueError, msg=(section, current)):
					builder.walk(run, changed, titles)

	def test_runtime_evidence_rebuilds_from_the_retained_runs(self) -> None:
		self.assertEqual(RUNTIME_PATH.read_bytes(), builder.canonical_bytes(builder.build(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"))))


if __name__ == "__main__":
	unittest.main()

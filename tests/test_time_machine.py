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

import build_time_machine_runtime_evidence as builder  # noqa: E402
import curate_time_machine as curator  # noqa: E402
import time_machine_spatial as spatial  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.time-machine.1988"
DEFINITION_PATH = ROOT / "machines/author-ready/data-east/time-machine-1988.json"
SEED_PATH = ROOT / "tools/seeds/data-east/time-machine-1988.json"
MANIFEST_PATH = ROOT / "tools/seeds/data-east/time-machine-1988-extraction-manifest.json"
READINGS_PATH = ROOT / "tools/seeds/data-east/time-machine-1988-service-readings.json"
REPORT_PATH = ROOT / "reports/spatial/data-east/time-machine-1988.json"
KNOWLEDGE_PATH = ROOT / "knowledge/data-east/time-machine-1988.md"
RUNTIME_PATH = ROOT / "evidence/runtime/data-east/time-machine-service-walk.json"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
DRIVERS = {"tmac_a24", "tmac_a18", "tmac_g18"}

# Independent fixtures, transcribed from the manual's charts and wiring pages.
UNUSED_SWITCHES = {2, 8, 9, 23, 24, 39, 40, *range(52, 65)}
# public address -> (transistor, coil wire, pin, trigger pin, switch, label, printed number)
SPECIAL = {
	17: ("Q11", "BLU-BRN", "CN19-7", "CN18-5", 46, "Left Pop Bumper", "SP4"), 18: ("Q9", "BLU-RED", "CN19-4", "CN18-3", 47, "Center Pop Bumper", "SP2"), 19: ("Q8", "BLU-ORN", "CN19-3", "CN18-2", 48, "Right Pop Bumper", "SP1"),
	20: ("Q10", "BLU-YEL", "CN19-6", "CN18-4", 21, "Left Slingshot", "SP3"), 21: ("Q12", "BLU-GRN", "CN19-8", "CN18-8", 22, "Right Slingshot", "SP5"),
}
# address -> (wire to the device, transistor, part)
COILS = {1: ("VIO-BRN", "Q46", "29-900"), 2: ("VIO-RED", "Q45", "27-1400"), 3: ("VIO-ORN", "Q44", "27-1400"), 4: ("VIO-YEL", "Q43", "27-1400"), 16: ("BRN-GRY", "Q23", "23-800"), 25: ("BLK-BRN", "Q46", "23-840"), 26: ("BLK-RED", "Q45", "23-840"), 27: ("BLK-ORN", "Q44", "23-800"), 28: ("BLK-YEL", "Q43", "24-900")}
MORE_THAN_ONE = {**{f"coil.driver-{n}": 4 for n in range(5, 10)}, "coil.driver-11": 31, **{f"coil.driver-{n}": 2 for n in range(12, 16)}, "switch.matrix-21": 2, "switch.matrix-22": 2}
INSERT_BOARD = {*range(1, 9), 62}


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


class TimeMachineDefinitionTests(unittest.TestCase):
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
		self.assertEqual((MACHINE_ID, "Time Machine", 1988, 2565, "GR99Y-MJ9Zy"), tuple(machine[key] for key in ("id", "name", "year", "ipdb_id", "opdb_id")))
		self.assertEqual({"platform": "pinmame.dataeast", "hardware_generation": "0x1000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		drivers = {item["id"]: item for item in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertNotIn("clone_of", drivers["tmac_a24"])
		self.assertEqual({"tmac_a24"}, {drivers[name]["clone_of"] for name in ("tmac_a18", "tmac_g18")})
		rows = {item["id"]: item for item in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
		self.assertEqual({(MACHINE_ID, "machines/author-ready/data-east/time-machine-1988.json")}, {(rows[name]["machine_id"], rows[name]["definition"]) for name in DRIVERS})
		self.assertFalse((ROOT / "machines/partial/data-east/time-machine-1988.json").exists())

	def test_full_address_enumeration(self) -> None:
		self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(self.switches))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 21, 7), (3, 29, 7)], [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {number for number, item in self.switches.items() if item["availability"] == "unused"})
		self.assertEqual({"used"}, {item["availability"] for item in self.lamps.values()})
		self.assertEqual({22, 24, *range(29, 45), 49, 50}, {number for number, item in self.solenoids.items() if item["availability"] == "unused"})
		self.assertFalse(any(item["availability"] == "unknown" for item in [*self.switches.values(), *self.solenoids.values()]))
		self.assertEqual({-6}, {number for number, item in self.switches.items() if item.get("normally_closed")})
		self.assertEqual({11, 12, 13}, {number for number, item in self.switches.items() if item.get("initial_active")})

	def test_program_names_stand_in_the_notes(self) -> None:
		names = load_json(READINGS_PATH)["english"]
		for section, devices in (("switch_test", self.switches), ("lamp_test", self.lamps), ("coil_test", self.solenoids)):
			for number, name in names[section].items():
				self.assertIn(f"`{name}`" if name else "without a name", devices[int(number)]["physical"]["notes"], (section, number))
		self.assertEqual({2, 9, 23, 24, 39, 40, *range(52, 65)}, {int(number) for number, name in names["switch_test"].items() if not name})
		for number, name in ((15, "LEFT EOS"), (16, "RIGHT EOS")):
			self.assertIn(name, self.switches[number]["physical"]["notes"])

	def test_coils_by_circuit(self) -> None:
		for number, (wire, transistor, part) in COILS.items():
			item = self.solenoids[number]
			self.assertEqual((wire, transistor, part, "coil"), (item["wiring"]["drive_wire"], item["wiring"]["driver_transistor"], item["physical"]["part_number"], item["kind"]), number)
		self.assertEqual({16, 27}, {number for number, item in self.solenoids.items() if item.get("wiring", {}).get("nominal_voltage_v") == 50})
		for number in range(25, 33):
			self.assertEqual(self.solenoids[number - 24]["wiring"]["driver_transistor"], self.solenoids[number]["wiring"]["driver_transistor"])
		self.assertEqual({f"coil.driver-{number}" for number in range(25, 29)}, {item["destination"] for item in self.definition["relationships"] if item["source"] == "coil.driver-10"})
		self.assertEqual(("relay", "gi"), (self.solenoids[10]["kind"], self.solenoids[11]["kind"]))
		self.assertIn("all general illumination is dark", self.solenoids[11]["physical"]["notes"])

	def test_unconnected_branches(self) -> None:
		text = (EXCERPTS / "coil-and-flipper.md").read_text(encoding="utf-8")
		self.assertIn("J2 pins 5, 4, 2 and 1, each marked `N.C.`", text)
		for number, pin in zip(range(29, 33), (5, 4, 2, 1)):
			item = self.solenoids[number]
			self.assertEqual(("virtual", "unused"), (item["kind"], item["availability"]))
			self.assertIn(f"J2-{pin} `N.C.`", item["physical"]["notes"])

	def test_switched_coils_by_transistor_and_switch(self) -> None:
		for number, (transistor, wire, pin, trigger, switch, label, printed) in SPECIAL.items():
			item = self.solenoids[number]
			self.assertEqual((label, transistor, wire, pin, trigger), (item["label"], *(item["wiring"][key] for key in ("driver_transistor", "drive_wire", "drive_connection", "control_connection"))), number)
			self.assertIn({"namespace": "manual.address", "value": printed}, item["aliases"])
			self.assertIn("always reads 0", item["physical"]["notes"])
			self.assertIn(f"The pairing of {transistor} with public {number} is a convention of this project", item["physical"]["notes"])
			self.assertIn(f"fires it from switch {switch}.", item["physical"]["notes"])
			self.assertIn(([f"coil.driver-{number}"], [f"switch.matrix-{switch}"]), [(m["actuators"], m["sensors"]) for m in self.mechanisms.values()])
			self.assertIn(f"the coil at {number}.", self.switches[switch]["physical"]["notes"])
			# The coil stands at the contact that fires it.
			contacts = [self.point(self.switches, switch, n) for n in range(len(self.switches[switch]["spatial"]["placements"]))]
			x, y = self.point(self.solenoids, number)
			self.assertLess(min(abs(x - a) + abs(y - b) for a, b in contacts), 0.12, number)
		self.assertEqual(("virtual", "unused", "Q13"), (self.solenoids[22]["kind"], self.solenoids[22]["availability"], self.solenoids[22]["wiring"]["driver_transistor"]))
		# Bumpers from left to right: SP4, SP2, SP1.
		self.assertEqual([17, 18, 19], sorted((17, 18, 19), key=lambda n: self.point(self.solenoids, n)[0]))

	def test_lines_that_never_appear_in_the_runs(self) -> None:
		for name, run in load_json(RUNTIME_PATH)["runtime"]["observations"]["runs"].items():
			self.assertFalse({*range(17, 23), *range(29, 33)} & set(run["solenoid_addresses_seen"]), name)

	def test_flash_lamps(self) -> None:
		self.assertEqual({*range(5, 10), *range(12, 16)}, {number for number, item in self.solenoids.items() if item["kind"] == "flasher"})
		for number in (*range(5, 10), *range(12, 16)):
			self.assertEqual(4, self.solenoids[number]["physical"]["quantity"], number)
		# The ten lamps of the ramp belong to outputs 7, 6, 5 in turn, from the rear.
		ramp = sorted((place["y"], number) for number in (5, 6, 7) for place in self.solenoids[number]["spatial"]["placements"] if place["y"] < 0.4)
		self.assertEqual([7, 6, 5, 7, 6, 5, 7, 6, 5, 7], [number for _, number in ramp])
		for output, (first, second) in {12: (63, 39), 13: (64, 40), 14: (56, 32), 15: (55, 31)}.items():
			self.assertEqual([self.point(self.lamps, first), self.point(self.lamps, second)], [self.point(self.solenoids, output, n) for n in (0, 1)], output)
			self.assertIn("insert board behind the back glass", self.solenoids[output]["physical"]["notes"])
		# Domes: rear left and left edge on 8, rear right and right edge on 9.
		for output, side in ((8, lambda x: x < 0.15), (9, lambda x: x > 0.8)):
			self.assertTrue(all(side(self.point(self.solenoids, output, n)[0]) for n in (2, 3)), output)

	def test_back_panel_and_insert_board(self) -> None:
		xs = [self.point(self.lamps, number)[0] for number in (30, 29, 28, 27, 26, 25)]
		self.assertEqual(sorted(xs), xs)
		self.assertEqual({0.0}, {self.point(self.lamps, number)[1] for number in range(25, 31)})
		self.assertEqual(INSERT_BOARD, {number for number, item in self.lamps.items() if item["spatial"]["status"] == "not_applicable"})
		self.assertGreater(self.point(self.lamps, 32)[1], 0.3)
		labels = [item["label"] for item in load_json(RUNTIME_PATH)["runtime"]["observations"]["runs"]["tmac-a24-top-lanes"]["named_action_observations"]]
		self.assertTrue(any("lamp 25 flashes on the back panel" in label and "lights lamp 32" in label for label in labels))

	def test_matrix_wires(self) -> None:
		drives = {(number - 1) // 8: item["wiring"]["drive_connection"] for number, item in self.lamps.items()}
		returns = {(number - 1) % 8: item["wiring"]["return_connection"] for number, item in self.lamps.items()}
		self.assertEqual([f"CN7-{pin}" for pin in (1, 2, 3, 4, 6, 7, 8, 9)], [drives[n] for n in range(8)])
		self.assertEqual([f"CN6-{pin}" for pin in (1, 2, 3, 5, 6, 7, 8, 9)], [returns[n] for n in range(8)])
		for devices, excerpt in ((self.switches, "switch-matrix"), (self.lamps, "lamp-matrix")):
			text = (EXCERPTS / f"{excerpt}.md").read_text(encoding="utf-8")
			header = next(line for line in text.splitlines() if line.startswith("| Row / return")).strip("| ").split(" | ")[1:]
			rows = {line.split(" | ")[0].strip("| "): [cell.strip(" |") for cell in line.split(" | ")[1:]] for line in text.splitlines() if re.match(r"\| (WHT|RED)-[A-Z]{3} \| \d", line)}
			self.assertEqual((8, 8), (len(header), len(rows)), excerpt)
			for number in range(1, 65):
				wiring = devices[number]["wiring"]
				self.assertTrue(rows[wiring["return_wire"]][header.index(wiring["drive_wire"])].startswith(f"{number} "), (excerpt, number))

	def test_service_buttons_and_flipper_copies(self) -> None:
		# The cabinet page prints FOR (CLOSED) and REV (OPENED).
		self.assertEqual((False, True), (self.switches[-7]["normally_closed"], self.switches[-6]["normally_closed"]))
		for copy, button, side in ((16, 82, "right"), (15, 84, "left")):
			self.assertEqual("cabinet_or_service", self.switches[copy]["spatial"]["reason"])
			self.assertIn(f"copy public {button} into this address", self.switches[copy]["physical"]["notes"])
			self.assertEqual([f"flipper.lower.{side}.button"], self.switches[copy]["roles"])

	def test_places_agree_with_the_ball_path(self) -> None:
		ids = [place["id"] for kind in ("inputs", "outputs") for item in self.definition[kind] for place in item["spatial"].get("placements", [])]
		self.assertEqual((162, 162), (len(ids), len(set(ids))))
		devices = {item["id"]: item for kind in ("inputs", "outputs") for item in self.definition[kind]}
		self.assertEqual(MORE_THAN_ONE, {name: len(item["spatial"]["placements"]) for name, item in devices.items() if len(item["spatial"].get("placements", [])) > 1})
		self.assertEqual({"validated", "not_applicable"}, {item["spatial"]["status"] for item in devices.values()})
		x, y = (lambda number: self.point(self.switches, number)[0]), (lambda number: self.point(self.switches, number)[1])
		self.assertTrue(y(38) < y(37) < y(36), "the first ball rests in front")
		self.assertTrue(x(10) < x(11) < x(12) < x(13), "trough")
		self.assertTrue(x(25) < x(26) < x(27), "top lanes")
		self.assertTrue(x(41) < x(42) < x(43), "center bank")
		self.assertTrue(y(33) > y(34) > y(35), "left bank, bottom first")
		self.assertTrue(y(49) < y(50) < y(51), "right bank, top first")
		for switches, lamps in (((33, 34, 35), (33, 34, 35)), ((41, 42, 43), (11, 10, 9)), ((49, 50, 51), (43, 42, 41)), ((25, 26, 27), (49, 50, 51))):
			for switch, lamp in zip(switches, lamps):
				a, b = self.point(self.switches, switch), self.point(self.lamps, lamp)
				self.assertLess(abs(a[0] - b[0]) + abs(a[1] - b[1]), 0.15, switch)
		self.assertEqual([["switch.matrix-13"], ["switch.matrix-12"], ["switch.matrix-11"]], [item["sensors"] for item in self.mechanisms["ball-trough"]["positions"]])

	def test_placement_build_refuses_changed_or_weak_evidence(self) -> None:
		with mock.patch.object(spatial, "CAMERAS_SHA", ""), self.assertRaisesRegex(RuntimeError, "absent or changed"):
			spatial.raised_rows(ROOT)
		for part, key, message in (("dome-red", "mixed", "dome-red: it moves farther"), ("legend-double", "mixed_along", "legend-double: the two sets")):
			weak = spatial.camera_seed(ROOT)
			weak["stability"]["parts"][part][key] = weak["limit"] + 0.001
			with self.subTest(part), mock.patch.object(spatial, "camera_seed", return_value=weak), self.assertRaisesRegex(RuntimeError, message):
				spatial.raised_rows(ROOT)
		shared = spatial.camera_seed(ROOT)
		first, second = (next(iter(shared["parts"][name]["reads"])) for name in ("legend-25k", "legend-25k-second"))
		shared["photos"][second]["machine"] = shared["photos"][first]["machine"]
		with mock.patch.object(spatial, "camera_seed", return_value=shared), self.assertRaisesRegex(RuntimeError, "both sets of photographs"):
			spatial.legends(ROOT)

	def test_excerpts_exist_and_hashes_match(self) -> None:
		excerpts = [excerpt for source in self.definition["sources"] for excerpt in source.get("excerpts", [])]
		self.assertEqual({path.name for path in EXCERPTS.iterdir()}, {Path(excerpt["path"]).name for excerpt in excerpts})
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], sha256(ROOT / excerpt["path"]), excerpt["id"])
		self.assertEqual(sha256(RUNTIME_PATH), self.sources["runtime.time-machine.service-walk"]["sha256"])

	def test_manifest_canonical_digest(self) -> None:
		manifest = load_json(MANIFEST_PATH)
		self.assertEqual((3049, 313925219), (manifest["file_count"], manifest["total_bytes"]))
		canonical = json.dumps({key: value for key, value in manifest.items() if key != "manifest_sha256"}, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
		self.assertEqual(manifest["manifest_sha256"], hashlib.sha256(canonical).hexdigest())
		self.assertEqual(sha256(MANIFEST_PATH), self.sources["vpx-extraction.time-machine-2.4.1"]["sha256"])

	def test_no_other_machine_identity_leaks(self) -> None:
		catalog = load_json(ROOT / "catalog/pinmame.json")
		text = "\n".join(path.read_text(encoding="utf-8") for path in (DEFINITION_PATH, REPORT_PATH, KNOWLEDGE_PATH)).casefold()
		tokens = set(re.findall(r"[a-z0-9_]+", text))
		self.assertEqual(set(), tokens & {item["id"].casefold() for item in catalog["drivers"] if item["id"] not in DRIVERS and re.search(r"[0-9_]", item["id"])})
		self.assertEqual(set(), set(re.findall(r"[a-z0-9]+(?:[.-][a-z0-9]+)+", text)) & {item["id"].casefold() for item in catalog["machines"] if item["id"] != MACHINE_ID})

	def test_seed_is_byte_identical_and_curator_check_is_clean(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())
		curator.check()


class TimeMachineExternalEvidenceTests(unittest.TestCase):
	def root(self, variable: str) -> Path:
		if not os.environ.get(variable):
			self.skipTest(f"{variable} is not configured")
		return Path(os.environ[variable])

	def test_retained_table_photographs_and_rom_listing(self) -> None:
		review = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		spatial.verify_external(ROOT, lambda name: Path(value) if (value := os.environ.get(name)) else None)
		self.assertEqual(curator.ROM_SCAN_SHA256, sha256(review / MACHINE_ID / "rom-scan-20270101/pia-control-registers.txt"))
		self.assertEqual(curator.CPU_RUNS_SHA256, sha256(review / MACHINE_ID / "cpu-runs-20270101/special-lines.txt"))

	def test_camera_parts_stay_put_with_every_lens_and_reader(self) -> None:
		self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		measured, recorded = spatial.stable(ROOT), spatial.camera_seed(ROOT)["stability"]["parts"]
		self.assertEqual(set(recorded), set(measured))
		for name, values in recorded.items():
			for key in ("worst", "mixed"):
				self.assertAlmostEqual(values[key], measured[name][key], delta=0.0011, msg=(name, key))

	def test_retained_manual(self) -> None:
		folder = self.root("PINMAME_MANUALS_ROOT") / "by-machine" / MACHINE_ID
		self.assertEqual(curator.MANUAL_SHA256, sha256(folder / "ipdb" / curator.MANUAL_FILE))

	def test_builder_rejects_a_reading_shifted_onto_its_neighbour(self) -> None:
		run, _ = builder.load_run(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"), "tmac_a24")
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

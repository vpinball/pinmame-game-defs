"""Regression tests for the two The Party Zone (Bally 1991) records."""

from __future__ import annotations

from collections import Counter
import copy
import math
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import load_json
import curate_party_zone as curator
import party_zone_conventional_evidence as conventional_evidence
import party_zone_spatial as places

EVIDENCE = ROOT / "evidence/runtime/wpc-fliptronic"
FLIPTRONIC_DRIVERS = {"pz_f4", "pz_f4pfx", "pz_f5"}
CONVENTIONAL_DRIVERS = {"pz_l1", "pz_l2", "pz_l3", "pz_d1", "pz_d2", "pz_d3"}


def devices(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class PartyZoneTestCase(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.records = {build: load_json(ROOT / path) for build, path in curator.DEFINITION_PATHS.items()}
		cls.fliptronic = cls.records[curator.FLIPTRONIC]
		cls.conventional = cls.records[curator.CONVENTIONAL]
		cls.catalog = load_json(ROOT / "catalog/pinmame.json")

	def switches(self, build: str) -> dict[int, dict]:
		return devices(self.records[build], "inputs", curator.SWITCH)

	def coils(self, build: str) -> dict[int, dict]:
		return devices(self.records[build], "outputs", curator.COIL)

	def lamps(self, build: str) -> dict[int, dict]:
		return devices(self.records[build], "outputs", curator.LAMP)

	def gi(self, build: str) -> dict[int, dict]:
		return devices(self.records[build], "outputs", curator.GI)


class PartyZoneDefinitionTests(PartyZoneTestCase):
	def test_curator_check_is_deterministic(self) -> None:
		completed = subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools/curate_party_zone.py"), "--check"],
			cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
		)
		self.assertEqual(0, completed.returncode, completed.stderr or completed.stdout)

	def test_identity(self) -> None:
		machine = self.fliptronic["machine"]
		self.assertEqual(("bally.the-party-zone.1991", "The Party Zone", "Bally", 1991, "20004", 1764, "G5oBw-ML3Kw"), (
			machine["id"], machine["name"], machine["manufacturer"], machine["year"],
			machine["model_number"], machine["ipdb_id"], machine["opdb_id"],
		))
		machine = self.conventional["machine"]
		self.assertEqual(("bally.the-party-zone-conventional-flippers.1991", "Bally", 1991, "20004", 1764), (
			machine["id"], machine["manufacturer"], machine["year"], machine["model_number"], machine["ipdb_id"],
		))
		self.assertNotIn("opdb_id", machine, "OPDB does not tell the two flipper builds apart")
		for record in self.records.values():
			self.assertEqual({"platform": "pinmame.wpc-fliptronic", "hardware_generation": "0x8", "inversion_applied_by_emulator": True}, record["controller"])

	def test_the_two_flipper_builds_stay_apart(self) -> None:
		for record, expected in ((self.fliptronic, FLIPTRONIC_DRIVERS), (self.conventional, CONVENTIONAL_DRIVERS)):
			self.assertEqual(expected, {driver["id"] for driver in record["drivers"]})
			self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in record["drivers"]})
			owners = {driver["id"]: driver["machine_id"] for driver in self.catalog["drivers"] if driver["id"] in expected}
			self.assertEqual(dict.fromkeys(expected, record["machine"]["id"]), owners)
		self.assertFalse((ROOT / curator.STALE_PATH).exists())
		self.assertFalse((ROOT / "machines/stubs/pz_f4.json").exists())
		family = load_json(ROOT / "families/opdb/g5obw.json")
		self.assertEqual([record["machine"]["id"] for record in self.records.values()], [member["machine_id"] for member in family["members"]])

	def test_coverage(self) -> None:
		self.assertEqual(("partial", ["spatial_placement"]), (self.fliptronic["coverage"]["status"], self.fliptronic["coverage"]["missing"]))
		self.assertEqual(("partial", ["identity", "spatial_placement"]), (self.conventional["coverage"]["status"], self.conventional["coverage"]["missing"]))
		for build, record in self.records.items():
			self.assertEqual([], record["conflicts"])
			self.assertEqual("complete", record["knowledge"]["status"])
			self.assertTrue((ROOT / curator.KNOWLEDGE_PATHS[build]).is_file())
			for item in (*record["inputs"], *record["outputs"], *record["mechanisms"], *record["displays"]):
				self.assertEqual("validated", item["provenance"]["status"], item["id"])
				if "spatial" in item:
					self.assertIn(item["spatial"]["status"], {"observed"} if item["id"] in {"solenoid.comic-mouth", "solenoid.back-ball-popper", "switch.back-ball-popper"} else {"validated", "not_applicable"}, item["id"])
			observed = [place["id"] for item in (*record["inputs"], *record["outputs"]) for place in item["spatial"].get("placements", []) if place["provenance"]["status"] != "validated"]
			self.assertEqual(["placement.switch.41", "placement.solenoid.1", "placement.solenoid.6"], observed)

	def test_full_address_enumeration(self) -> None:
		matrix = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
		for build, record in self.records.items():
			self.assertEqual(set(range(1, 9)) | matrix | set(range(111, 119)), set(self.switches(build)))
			self.assertEqual(set(range(1, 9)), set(devices(record, "inputs", curator.DIP)))
			self.assertEqual(set(range(1, 51)), set(self.coils(build)))
			self.assertEqual(matrix, set(self.lamps(build)))
			self.assertEqual(set(range(0, 5)), set(self.gi(build)))

	def test_settled_manual_discrepancies_and_polarity(self) -> None:
		for build in self.records:
			switches, coils, lamps, strings = self.switches(build), self.coils(build), self.lamps(build), self.gi(build)
			self.assertEqual(["Red Playfield G.I.", "Left Playfield G.I.", "Right Playfield G.I."], [strings[address]["label"] for address in range(3)])
			self.assertEqual(["Brown", "Orange"], [strings[address]["wiring"]["drive_wire"] for address in range(2)])
			self.assertEqual(["Bonus 2X", "Bonus 4X", "Bonus 6X", "Bonus 8X"], [lamps[address]["label"] for address in (65, 66, 67, 68)])
			self.assertEqual(["unused", "unused"], [lamps[address]["availability"] for address in (87, 88)])
			self.assertEqual(["Left Sling", "Right Sling"], [switches[address]["label"] for address in (73, 74)])
			for address in (51, 52, 53):
				self.assertEqual("opto", switches[address]["physical"]["switch_type"])
				self.assertFalse(switches[address]["normally_closed"])
			self.assertTrue(switches[24]["constant_active"])
			self.assertTrue(switches[24]["normally_closed"])
			for address in (23, 24):
				self.assertEqual("A-14768", coils[address]["physical"]["assembly_part_number"])
			self.assertEqual(("motor", "control_signal"), (coils[23]["kind"], coils[24]["kind"]))
			self.assertEqual("not_applicable", coils[24]["spatial"]["status"])
			for address in (115, 116, 117, 118):
				self.assertEqual("unused", switches[address]["availability"])
			for address in (33, 34, 35, 36):
				self.assertEqual("unused", coils[address]["availability"])

	def test_mechanisms_and_displays(self) -> None:
		for record in self.records.values():
			mechanisms = {item["id"]: item for item in record["mechanisms"]}
			self.assertEqual(10, len(mechanisms))
			positions = {item["id"]: item for item in mechanisms["mech.captain-b-zarr-head"]["positions"]}
			self.assertEqual(7, len(positions))
			self.assertEqual(["switch.head-opto-1", "switch.head-opto-2"], positions["pos.right-0"]["sensors"])
			self.assertEqual([], positions["pos.front-3"]["sensors"])
			self.assertEqual(["switch.head-opto-2"], positions["pos.left-6"]["sensors"])
			[display] = record["displays"]
			self.assertEqual((128, 32, "dmd"), (display["width"], display["height"], display["kind"]))


class PartyZoneFlipperTests(PartyZoneTestCase):
	def test_fliptronic_build(self) -> None:
		switches, coils = self.switches(curator.FLIPTRONIC), self.coils(curator.FLIPTRONIC)
		for address in (111, 113):
			# pzGameData.invSw[11] = 0x05 cancels the register's complement, so public 0 is a closed contact.
			self.assertEqual("used", switches[address]["availability"])
			self.assertTrue(switches[address]["normally_closed"])
		for address in (112, 114):
			self.assertFalse(switches[address]["normally_closed"])
		self.assertEqual(("Blue-Violet", "Blue-Gray"), (switches[112]["wiring"]["drive_wire"], switches[114]["wiring"]["drive_wire"]))
		for address in (45, 46, 47, 48):
			self.assertEqual("used", coils[address]["availability"])
			self.assertEqual("validated", coils[address]["spatial"]["status"])
			self.assertNotIn("wiring", coils[address], "no document shows this build's flipper wiring")
		self.assertEqual("virtual", coils[31]["kind"])
		flippers = {item["id"]: item for item in self.fliptronic["mechanisms"]}["mech.lower-flippers"]
		self.assertEqual(4, len(flippers["actuators"]))

	def test_conventional_build(self) -> None:
		switches, coils = self.switches(curator.CONVENTIONAL), self.coils(curator.CONVENTIONAL)
		for address in (111, 113):
			self.assertEqual("unused", switches[address]["availability"])
			self.assertNotIn("normally_closed", switches[address])
		for address in (11, 12, 112, 114):
			self.assertEqual("used", switches[address]["availability"])
			self.assertFalse(switches[address]["normally_closed"])
		for address in (45, 46, 47, 48):
			self.assertEqual("unused", coils[address]["availability"])
			self.assertEqual("not_applicable", coils[address]["spatial"]["status"])
		self.assertEqual(("relay", "used"), (coils[31]["kind"], coils[31]["availability"]))
		flippers = {item["id"]: item for item in self.conventional["mechanisms"]}["mech.lower-flippers"]
		self.assertEqual(["solenoid.state-31"], flippers["actuators"])
		self.assertFalse(any(item["id"].startswith("rel.lower-") for item in self.conventional["relationships"]))

	def test_only_the_flippers_differ(self) -> None:
		own = {(curator.SWITCH, address) for address in (11, 12, *range(111, 119))} | {(curator.COIL, address) for address in (31, 45, 46, 47, 48)}
		for collection in ("inputs", "outputs"):
			first, other = (
				{(item["binding"]["group"], item["binding"]["device"]): item for item in record[collection]} for record in self.records.values()
			)
			self.assertEqual(set(first), set(other))
			for key in set(first) - own:
				for field in ("id", "label", "kind", "availability", "normally_closed", "wiring", "physical"):
					self.assertEqual(first[key].get(field), other[key].get(field), (key, field))
				self.assertEqual(first[key]["spatial"].get("placements"), other[key]["spatial"].get("placements"), key)

	def test_conventional_record_cites_its_own_programs(self) -> None:
		sources = {item["id"] for item in self.conventional["sources"]}
		self.assertLessEqual(set(curator.RUNTIME_CONVENTIONAL), sources)
		self.assertFalse(set(curator.RUNTIME_CONVENTIONAL) & {item["id"] for item in self.fliptronic["sources"]})
		for item in (*self.conventional["inputs"], *self.conventional["outputs"]):
			refs = set(item["provenance"]["source_refs"])
			if curator.REPEATED_TESTS & refs:
				self.assertLessEqual(set(curator.RUNTIME_CONVENTIONAL), refs, item["id"])

	def test_runtime_documents(self) -> None:
		for game in conventional_evidence.CONVENTIONAL:
			document = load_json(EVIDENCE / f"party-zone-{game}-conventional.json")
			self.assertEqual([curator.CONVENTIONAL_ID], document["machine_ids"])
		for name in ("flippers-in-play", "switch-levels"):
			self.assertEqual([curator.MACHINE_ID], load_json(EVIDENCE / f"party-zone-pz_f4-{name}.json")["machine_ids"])


class PartyZonePlacementTests(PartyZoneTestCase):
	@classmethod
	def setUpClass(cls) -> None:
		super().setUpClass()
		cls.report = load_json(ROOT / curator.SPATIAL_JSON_PATHS[curator.FLIPTRONIC])
		cls.placements = {
			placement["id"]: (placement["x"], placement["y"])
			for item in (*cls.fliptronic["inputs"], *cls.fliptronic["outputs"])
			for placement in item["spatial"].get("placements", [])
		}

	def test_every_playfield_device_is_placed(self) -> None:
		for build in self.records:
			for address, item in {**self.switches(build), **{1000 + key: value for key, value in self.lamps(build).items()}}.items():
				if item["availability"] == "used" and item["spatial"]["status"] != "validated" and address != 41:
					self.assertIn(item["spatial"]["reason"], {"cabinet_or_service", "internal_nonvisual", "constant"}, address)
			unplaced = {address for address, item in self.coils(build).items() if item["availability"] == "used" and item["kind"] != "virtual" and item["spatial"]["status"] != "validated"}
			self.assertEqual({1, 6, 7, 24} | ({31} if build == curator.CONVENTIONAL else set()), unplaced)
		for path in curator.SPATIAL_JSON_PATHS.values():
			report = load_json(ROOT / path)
			self.assertEqual("pinmame-spatial-blockers", report["format"])
			self.assertEqual([["placement.switch.41", "placement.solenoid.1"], ["placement.solenoid.6"]], [blocker["placements"] for blocker in report["blockers"][:2]])
			for blocker in report["blockers"][:2]:
				self.assertIn("Resolution path: ", blocker["reason"])
			self.assertEqual([{"group": "pinmame.output.solenoid", "address": address} for address in (1, 6)], report["observed_output_bindings"])
			self.assertEqual([41], report["observed_input_addresses"])

	def test_photographs_from_below_do_not_hold_the_back_popper(self) -> None:
		seed, popper = load_json(ROOT / places.CAMERA_SEED), places.popper_spread()
		self.assertEqual({"U", "X"}, set(popper["lenses"]))
		self.assertGreater(popper["part"]["worst"], seed["limit"])
		drawn = places._drawn(load_json(ROOT / places.CALLOUT_SEED), "solenoids", "1")
		self.assertLess(math.dist(drawn, self.placements["placement.switch.41"]), 0.0035)
		self.assertEqual(self.placements["placement.switch.41"], self.placements["placement.solenoid.1"])
		control = min(item["xy"][1] for page in ("switches", "solenoids") for item in load_json(ROOT / places.CALLOUT_SEED)["pages"][page]["controls"])
		self.assertAlmostEqual(0.1, control, 3)

	def test_general_illumination(self) -> None:
		for build in self.records:
			strings = self.gi(build)
			for address in range(3):
				self.assertEqual(18, strings[address]["physical"]["quantity"])
				self.assertEqual(18, len(strings[address]["spatial"]["placements"]))
			for address in (3, 4):
				self.assertEqual("not_applicable", strings[address]["spatial"]["status"])
		sockets = [name for bulbs in places.GI_BULBS.values() for name in bulbs.values()]
		self.assertEqual({name: 1 for name in sockets}, dict(Counter(sockets)), "a socket belongs to one string")
		self.assertEqual(45, sum(name.startswith("hole ") for name in sockets))
		self.assertEqual(9, sum("bank notch" in name for name in sockets))

	def test_published_bulbs_keep_their_place(self) -> None:
		"""Three bulbs changed their string with their ID; none was renumbered."""
		strings = self.gi(curator.FLIPTRONIC)
		red = {placement["id"] for placement in strings[0]["spatial"]["placements"]}
		self.assertLessEqual({"placement.gi.1.05", "placement.gi.1.06", "placement.gi.2.06"}, red)

	def test_published_places_agree_with_their_second_readings(self) -> None:
		report = places.checked(self.placements)
		self.assertEqual(128, report["callouts"]["checked"])
		self.assertEqual(128, report["callouts"]["validated"])
		self.assertLessEqual(max(report["openings"].values()), places.OPENING_LIMIT)

	def test_a_moved_placement_is_refused(self) -> None:
		for name in ("placement.switch.71", "placement.switch.76", "placement.lamp.33", "placement.solenoid.45", "placement.solenoid.9", "placement.lamp.84"):
			with self.subTest(name=name):
				x, y = self.placements[name]
				moved = {**self.placements, name: (x, y - 0.12 if y > 0.5 else y + 0.12)}
				with self.assertRaises((RuntimeError, ValueError)):
					places.checked(moved)

	def test_an_unread_placement_is_refused(self) -> None:
		with self.assertRaisesRegex(RuntimeError, "without a second reading"):
			places.checked({**self.placements, "placement.lamp.99": (0.5, 0.5)})

	def test_a_misread_socket_is_refused(self) -> None:
		seed = load_json(ROOT / places.REGISTER_SEED)
		reads = seed["pages"]["playfield-scan"]["reads"]
		for name in ("hole 5", "hole 23", "keyhole stem"):
			with self.subTest(name=name):
				broken = copy.deepcopy(seed)
				broken["pages"]["playfield-scan"]["reads"][name]["pixel"][0] = reads[name]["pixel"][0] + seed["pages"]["playfield-scan"]["image"]["width"] // 10
				with self.assertRaises(ValueError):
					places.evaluate_register(broken)

	def test_measured_parts_left_the_tables_places(self) -> None:
		geometry = load_json(ROOT / curator.GEOMETRY_SEED_PATH)
		for address in ("71", "72"):
			table = geometry["switches"][address]["normalized"]
			self.assertGreater(math.dist(table, self.placements[f"placement.switch.{address}"]), 0.05)


class PartyZoneRetainedEvidenceTests(unittest.TestCase):
	def test_external_evidence_when_configured(self) -> None:
		if not any(os.environ.get(name) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
			self.skipTest("no external evidence roots configured")
		curator.verify_external_evidence(ROOT)


if __name__ == "__main__":
	unittest.main()

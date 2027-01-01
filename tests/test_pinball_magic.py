from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import unittest
import unittest.mock
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_pinball_magic_runtime_evidence as runtime  # noqa: E402
import curate_pinball_magic as curator  # noqa: E402
import pinball_magic_spatial as spatial  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402

MASK = {25, 26, 27, 28, 29, 30, 35, 60, 74, 75, 76}
DOOR_OPTOS = {61, 62}


def root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


class PinballMagicDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.DEFINITION_PATH)
		cls.devices = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}

	def notes(self, group: str, address: int) -> str:
		return self.devices[(group, address)]["physical"]["notes"]

	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			("capcom.pinball-magic.1995", "Pinball Magic", "Capcom", 1995, 3596, "GrZnn-MJj46"),
			tuple(machine[key] for key in ("id", "name", "manufacturer", "year", "ipdb_id", "opdb_id")),
		)
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual({"validated"}, set(self.definition["coverage"]["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("0x20000000000000", self.definition["controller"]["hardware_generation"])
		self.assertFalse(curator.PARTIAL_PATH.exists())

	def test_every_driver_is_claimed_once(self) -> None:
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claimed = {d["id"] for d in catalog["drivers"] if d.get("definition") == curator.DEFINITION_PATH.relative_to(ROOT).as_posix()}
		self.assertEqual({"pmv112", "pmv112r"}, claimed)
		self.assertEqual(
			{"pmv112": "identical", "pmv112r": "compatible"},
			{d["id"]: d["physical_compatibility"] for d in self.definition["drivers"]},
		)

	def test_every_address_is_enumerated(self) -> None:
		for group, last in (("switch", 96), ("solenoid", 51), ("lamp", 136)):
			self.assertEqual(set(range(1, last + 1)), {address for kind, address in self.devices if kind == group}, group)

	def test_optos_are_the_emulator_mask_and_the_two_door_optos(self) -> None:
		optos = {a for (g, a), d in self.devices.items() if g == "switch" and d.get("physical", {}).get("switch_type") == "opto"}
		self.assertEqual(MASK | DOOR_OPTOS, optos)
		self.assertEqual(optos, {a for (g, a), d in self.devices.items() if g == "switch" and d.get("normally_closed")})
		readings = curator.rom_readings()["switch_test"]
		for address in DOOR_OPTOS:
			self.assertEqual("optional", self.devices[("switch", address)]["availability"])
			self.assertTrue(readings[address].startswith("UNUSED"), address)

	def test_names_and_wires_come_from_the_rom(self) -> None:
		readings = curator.rom_readings()
		self.assertEqual((set(range(1, 81)), set(range(1, 33)), set(range(1, 129))), tuple(set(readings[test]) for test in ("switch_test", "solenoid_test", "lamp_test")))
		for address in range(1, 81):
			device = self.devices[("switch", address)]
			if device["availability"] == "used":
				self.assertTrue(readings["switch_test"][address].endswith(f"{address:02d}) {device['wiring']['drive_wire']}"), address)
		for address in range(1, 33):
			wiring = self.devices[("solenoid", address)]["wiring"]
			self.assertTrue(readings["solenoid_test"][address].endswith(f"/ {wiring['control_wire']} {wiring['control_connection']} / {wiring['power_wire']} PWR {wiring['nominal_voltage_v']}V"), address)
		for address in set(range(1, 129)) - {108}:
			wiring = self.devices[("lamp", address)]["wiring"]
			matrix = f"{(address - 1) % 64 // 8 + 1}{(address - 1) % 8 + 1}{'A' if address <= 64 else 'B'}"
			self.assertTrue(readings["lamp_test"][address].startswith(f"{matrix} - "), address)
			self.assertIn(f"{wiring['drive_connection']} {wiring['drive_wire']} / ", readings["lamp_test"][address])

	def test_unfitted_switches_match_the_rom(self) -> None:
		readings = curator.rom_readings()["switch_test"]
		unnamed = {address for address, reading in readings.items() if reading.startswith("UNUSED")}
		unused = {a for (g, a), d in self.devices.items() if g == "switch" and a <= 80 and d["availability"] == "unused"}
		self.assertLessEqual(unnamed - DOOR_OPTOS, unused)
		self.assertEqual("DISPENSER NOTCH", readings[16].split(" / ")[0])

	def test_the_general_illumination_is_controlled(self) -> None:
		strings = {a: d for (g, a), d in self.devices.items() if g == "lamp" and d["label"].startswith("G.I.")}
		self.assertEqual(spatial.GI_LAMPS, set(strings))
		self.assertEqual(25, sum(d["physical"].get("quantity", 1) for d in strings.values()))
		self.assertEqual({28, 29, 105, 106, 107}, {a for a, d in strings.items() if d["physical"].get("quantity", 1) == 1})
		self.assertEqual({108}, {a for (g, a), d in self.devices.items() if g == "lamp" and a <= 128 and d["availability"] == "unused"})

	def test_flashers_of_the_playfield_and_the_backbox(self) -> None:
		flashers = {a: d for (g, a), d in self.devices.items() if g == "solenoid" and d["kind"] == "flasher"}
		self.assertEqual(set(range(21, 33)), set(flashers))
		self.assertEqual({21, 22, 23, 25}, {a for a, d in flashers.items() if d["spatial"]["status"] == "not_applicable"})
		for address in (24, 27, 28, 32):
			self.assertIn("backbox", flashers[address]["physical"]["notes"])

	def test_quantities_match_the_placements(self) -> None:
		for device in self.devices.values():
			if device["spatial"]["status"] == "validated":
				expected = 1 if device["id"] == "device.wand-magnets" else device["physical"].get("quantity", 1)  # two coils that turn with the hand
				self.assertEqual(expected, len(device["spatial"]["placements"]), device["id"])

	def test_host_flipper_inputs(self) -> None:
		for address, coil, mirrors, button in ((84, 9, (47, 48), 5), (82, 10, (45, 46), 6)):
			fired = next(item["fired"] for item in runtime.load_seed()["games"]["gameplay"] if item["step"].startswith("hold") and f"({address})" in item["step"])
			self.assertEqual([coil, *mirrors], fired)
			self.assertIn(f"through public {address}", self.notes("switch", button))
			for mirror in mirrors:
				self.assertEqual("used", self.devices[("solenoid", mirror)]["availability"])
		self.assertEqual({45, 46, 47, 48, 51}, {a for (g, a), d in self.devices.items() if g == "solenoid" and a > 32 and d["availability"] == "used"})

	def test_mechanism_claims_follow_the_games(self) -> None:
		games = {name: {item["step"]: item["fired"] for item in items} for name, items in runtime.load_seed()["games"].items()}
		self.assertEqual([6, 19], games["gameplay"]["Start with a credit and a full trough"])
		self.assertEqual([19], games["gameplay"]["drop C (41) down: the MAGIC bank is complete"])
		self.assertEqual([5], games["gameplay"]["left outlane, miraculous save lit (17)"])
		self.assertEqual([2], games["gameplay"]["through the hidden tunnel: rests at the bottom opto (28)"])
		self.assertEqual([14], games["locks"]["ball 1: ramp entry (49)"])
		self.assertEqual([20], games["locks"]["ball 1: wand entry (51)"])
		self.assertEqual([[6], [6], [1]], [games["locks"][step] for step in ("ball 1: rests at 25", "ball 2: rests at 26", "ball 3: rests at 27")])
		self.assertEqual([13, 18], games["stage"]["captive ball (65), the second trick: the stage shot is next"])
		self.assertEqual([11, 18], games["stage"]["float the ball: the ball rests in the bucket (57)"])
		self.assertEqual([11, 12], games["stage"]["amateur hour: the ball is on the stage (60)"])
		ids = {device["id"] for device in self.devices.values()}
		coils = {d["id"] for (g, a), d in self.devices.items() if g == "solenoid" and d["kind"] == "coil" and d["availability"] == "used"}
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), ids, mechanism["id"])
		driven = {actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]}
		self.assertEqual({curator.solenoid_id(address) for address in (3, 4, 8, 9, 10, 15, 16)}, coils - driven)

	def test_excerpts_are_pinned(self) -> None:
		cited = set()
		for source in self.definition["sources"]:
			for item in source.get("excerpts", []):
				cited.add(item["path"])
				self.assertEqual(item["sha256"], hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest(), item["id"])
				if "image" in item:
					self.assertEqual(item["image_sha256"], hashlib.sha256((ROOT / item["image"]).read_bytes()).hexdigest(), item["id"])
		self.assertEqual({path.relative_to(ROOT).as_posix() for path in curator.EXCERPT_DIR.glob("*.md")}, cited)

	def test_scenarios_keep_line_feeds(self) -> None:
		for path in sorted((ROOT / "tools/harness-scenarios/capcom").glob("pmv112-*.json")):
			self.assertNotIn(b"\r", path.read_bytes(), path.name)


class PinballMagicCuratorTests(unittest.TestCase):
	def test_check_passes_and_refuses_drift(self) -> None:
		curator.check()
		definition = curator.DEFINITION_PATH.read_bytes()
		self.assertEqual(definition, curator.SEED_PATH.read_bytes())
		built = curator.artifacts()
		self.assertEqual(definition, built[curator.DEFINITION_PATH])
		for path in built:
			drifted = {**built, path: built[path] + b"\n"}
			with self.subTest(path=path.name), unittest.mock.patch.object(curator, "artifacts", return_value=drifted), self.assertRaisesRegex(RuntimeError, "drifted"):
				curator.check()

	def test_an_explicit_mode_is_required(self) -> None:
		with unittest.mock.patch.object(sys, "argv", ["curate_pinball_magic.py"]), unittest.mock.patch("sys.stderr"), self.assertRaises(SystemExit):
			curator.main()

	def test_an_unsettled_placement_stops_the_build(self) -> None:
		rows, results = curator.placements()
		weak = {**rows, "switch.matrix-65.sensor": {**rows["switch.matrix-65.sensor"], "status": "observed"}}
		curator.placements.cache_clear()
		try:
			with unittest.mock.patch.object(spatial, "resolve", return_value=(weak, results)), self.assertRaisesRegex(RuntimeError, "switch.matrix-65.sensor"):
				curator.placements()
		finally:
			curator.placements.cache_clear()


class PinballMagicSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.rows, cls.results = spatial.resolve(curator.device_ids())

	def resolve(self, change) -> dict:
		seeds = copy.deepcopy(spatial._seeds())
		change(seeds)
		with unittest.mock.patch.object(spatial, "_seeds", return_value=seeds):
			return spatial.resolve(curator.device_ids())[0]

	def test_the_record_carries_the_resolved_positions(self) -> None:
		recorded = {
			placement["id"]: (placement["x"], placement["y"], placement["provenance"]["status"])
			for device in (d for key in ("inputs", "outputs") for d in load_json(curator.DEFINITION_PATH)[key])
			for placement in device["spatial"].get("placements", [])
		}
		self.assertEqual({name: (row["x"], row["y"], "validated") for name, row in self.rows.items()}, recorded)
		self.assertEqual(185, len(recorded))

	def test_every_placement_rests_on_a_check_or_is_a_disclosed_projection(self) -> None:
		for name, row in self.rows.items():
			if "projection" in row:
				continue
			self.assertTrue(
				row.get("callout", {}).get("agrees") or row.get("cameras", {}).get("agrees") or row.get("drawn", {}).get("agrees") or row.get("measurement", {}).get("enclosed") or "extrapolation" in row.get("measurement", {}), name,
			)
		self.assertEqual(
			{("switch", a) for a in (58, 59, 73, 74, 75, 76)} | {("solenoid", a) for a in (6, 7, 11, 12, 17, 18, 20)} | {("lamp", a) for a in (25, 26, 27, 30, 31, 32, 118)},
			{row["device"] for row in self.rows.values() if "projection" in row},
		)
		self.assertEqual([], [name for name, row in self.rows.items() if row.get("callout", {}).get("agrees") is False])
		self.assertEqual(["device.wand-flashers.emitter"], [name for name, row in self.rows.items() if "drawn" in row])

	def test_what_the_cameras_leave_open_is_settled_elsewhere(self) -> None:
		weak = {name for name, row in self.rows.items() if row.get("cameras", {}).get("agrees") is False}
		self.assertEqual({"device.wand-flashers.emitter", "device.genie-bottle-kicker.effect", "switch.matrix-28.sensor", "switch.matrix-29.sensor"}, weak)
		for name in weak - {"device.wand-flashers.emitter"}:
			self.assertTrue(self.rows[name]["callout"]["agrees"], name)

	def test_a_disc_read_elsewhere_leaves_the_placement_unsettled(self) -> None:
		def move(seeds: dict) -> None:
			read = next(item for item in seeds["callouts"]["pages"]["switches"]["reads"] if item.get("label", item.get("text")) == "65")
			read["pixel"] = [read["pixel"][0] - 200, read["pixel"][1] + 300]

		self.assertEqual("observed", self.resolve(move)["switch.matrix-65.sensor"]["status"])

	def test_a_moved_opening_is_refused(self) -> None:
		def move(seeds: dict) -> None:
			seeds["register"]["pages"]["playfield"]["reads"]["encore"]["pixel"][0] += 150

		with self.assertRaises(ValueError):
			self.resolve(move)

	def test_a_captive_lamp_far_from_the_table_light_is_not_settled(self) -> None:
		def move(seeds: dict) -> None:
			seeds["objects"]["objects"]["Primitive.l17"]["x"] -= 20

		self.assertEqual("observed", self.resolve(move)["lamp.matrix-17.emitter"]["status"])

	def test_the_report_repeats_the_seeds(self) -> None:
		report = load_json(curator.SPATIAL_REPORT_PATH)
		self.assertEqual(("pinmame-spatial-audit", "validated", [], 185), (report["format"], report["status"], report["unresolved"], report["placement_count"]))
		for name, key in (("objects", "table_objects"), ("callouts", "drawing_callouts"), ("register", "photo_register"), ("cameras", "photo_cameras"), ("undersides", "underside_cameras")):
			self.assertEqual(hashlib.sha256((ROOT / spatial.SEEDS[name]).read_bytes()).hexdigest(), report["evidence"][key]["sha256"], name)


class PinballMagicRetainedEvidenceTests(unittest.TestCase):
	def test_seeds_match_the_retained_files(self) -> None:
		vpx, review, manuals = (root(f"PINMAME_{name}_ROOT") for name in ("VPX_SOURCES", "REVIEW_ARTIFACTS", "MANUALS"))
		if not (vpx or review or manuals):
			self.skipTest("no retained evidence root configured")
		spatial.verify_external(vpx, review, manuals)

	def test_manuals_are_the_cited_ones(self) -> None:
		manuals = root("PINMAME_MANUALS_ROOT")
		if manuals is None:
			self.skipTest("PINMAME_MANUALS_ROOT not configured")
		folder = manuals / "by-machine" / curator.MACHINE_ID
		for name, digest in curator.EXTERNAL_MANIFESTS.items():
			self.assertEqual(digest, check_manifest(folder / name, "pmv112"), name)
		for name, digest in ((curator.MANUAL_PDF, curator.MANUAL_SHA256), ("ipdb-machine-3596.html", curator.IPDB_PAGE_SHA256)):
			self.assertEqual(digest, hashlib.sha256((folder / "ipdb" / name).read_bytes()).hexdigest(), name)

	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		review = root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if review is None:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		self.assertEqual(runtime.EVIDENCE_PATH.read_bytes(), runtime.build(review))

	def test_timing_claims_follow_the_raw_runs(self) -> None:
		review = root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if review is None:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")

		def changes(run: str, number: int, event: str = "solenoid") -> list[tuple[float, bool]]:
			events = json.loads((review / "pinball-magic-1995/harness-runs" / run / "run.json").read_text(encoding="utf-8"))["events"]
			return [(item["time_s"], bool(item["state"])) for item in events if item["event"] == event and item["number"] == number]

		def after(items: list[tuple[float, bool]], state: bool, start: float) -> float:
			return next(time for time, value in items if value == state and time > start) - start

		# The magnets hold for about two seconds after the wand's entrance; the diverter lets go with it.
		entry = changes("locks", 51, "switch")[0][0]
		self.assertAlmostEqual(2.2, after(changes("locks", 20), False, entry), delta=0.3)
		self.assertLess(after(changes("locks", 14), False, entry), 0.3)
		# A ball in the bucket: doors after two seconds, lift after four.
		bucket = next(time for time, state in changes("stage", 57, "switch") if state)
		self.assertAlmostEqual(2.2, after(changes("stage", 11), True, bucket), delta=0.3)
		self.assertAlmostEqual(4.4, after(changes("stage", 18), True, bucket), delta=0.3)
		# A ball on the stage: doors at once, kicker a third of a second later.
		stage = next(time for time, state in changes("stage", 60, "switch") if state)
		self.assertLess(after(changes("stage", 11), True, stage), 0.2)
		self.assertAlmostEqual(0.4, after(changes("stage", 12), True, stage), delta=0.15)

	def test_extraction_and_table_match_their_digests(self) -> None:
		vpx = root("PINMAME_VPX_SOURCES_ROOT")
		if vpx is None:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		curator.verify_extraction_manifest(vpx)
		folder = vpx / "capcom/pinball-magic-1995"
		self.assertEqual(curator.TABLE_SHA256, hashlib.sha256((folder / "source" / curator.TABLE_FILE).read_bytes()).hexdigest())
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256((folder / "extracted-vpxtool/script.vbs").read_bytes()).hexdigest())


if __name__ == "__main__":
	unittest.main()

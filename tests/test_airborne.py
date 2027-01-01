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

import airborne_spatial as spatial  # noqa: E402
import build_airborne_runtime_evidence as runtime  # noqa: E402
import curate_airborne as curator  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402

OPTOS = {29, 30, 31, 39, 44, 45, 46, 47, 63, 72, 73, 74}


def root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


class AirborneDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.DEFINITION_PATH)
		cls.devices = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}

	def notes(self, group: str, address: int) -> str:
		return self.devices[(group, address)]["physical"]["notes"]

	def test_identity_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			("capcom.airborne.1996", "Airborne", "Capcom", 1996, 3783, "G4EZe-MJ424"),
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
		self.assertEqual({"abv106", "abv105", "abv106r"}, claimed)
		self.assertEqual(
			{"abv106": "identical", "abv105": "identical", "abv106r": "compatible"},
			{d["id"]: d["physical_compatibility"] for d in self.definition["drivers"]},
		)

	def test_every_address_is_enumerated(self) -> None:
		for group, last in (("switch", 96), ("solenoid", 51), ("lamp", 136)):
			self.assertEqual(set(range(1, last + 1)), {address for kind, address in self.devices if kind == group}, group)

	def test_optos_are_the_emulator_mask(self) -> None:
		optos = {a for (g, a), d in self.devices.items() if g == "switch" and d.get("physical", {}).get("switch_type") == "opto"}
		self.assertEqual(OPTOS, optos)
		self.assertEqual(OPTOS, {a for (g, a), d in self.devices.items() if g == "switch" and d.get("normally_closed")})
		# The table's own opto column has two more, which are contacts, and the receiver column names the twelve.
		printed = {a for a, rows in curator.manual_switches().items() if "OPTO" in rows[0][1]}
		self.assertEqual({64}, printed - OPTOS - {75})
		for address in (64, 75):
			self.assertIn("The switch table prints an opto pair for it", self.notes("switch", address))

	def test_names_and_wires_come_from_the_rom(self) -> None:
		seed = runtime.load_seed()
		readings = {test: {item["public"]: item["reading"] for item in seed[test]} for test in ("switch_test", "solenoid_test", "lamp_test")}
		self.assertEqual((set(range(1, 81)), set(range(1, 33)), set(range(1, 129))), tuple(set(readings[test]) for test in ("switch_test", "solenoid_test", "lamp_test")))
		for address in range(1, 81):
			device = self.devices[("switch", address)]
			if device["availability"] == "used":
				self.assertTrue(readings["switch_test"][address].endswith(f"{address:02d}) {device['wiring']['drive_wire']}"), address)
		for address in range(1, 33):
			if address != 18:
				wiring = self.devices[("solenoid", address)]["wiring"]
				self.assertTrue(readings["solenoid_test"][address].endswith(f"/ {wiring['control_wire']} {wiring['control_connection']} / {wiring['power_wire']} PWR {wiring['nominal_voltage_v']}V"), address)
		for address in range(1, 129):
			wiring = self.devices[("lamp", address)]["wiring"]
			matrix = f"{(address - 1) % 64 // 8 + 1}{(address - 1) % 8 + 1}{'A' if address <= 64 else 'B'}"
			self.assertTrue(readings["lamp_test"][address].startswith(f"{matrix} - "), address)
			self.assertIn(f"{wiring['drive_connection']} {wiring['drive_wire']} / ", readings["lamp_test"][address])

	def test_unfitted_positions_match_both_sources(self) -> None:
		unused = {a for (g, a), d in self.devices.items() if g == "switch" and a <= 80 and d["availability"] != "used"}
		self.assertEqual({a for a, rows in curator.manual_switches().items() if rows[0][1] == "NOT USED"} - {67} | {14}, unused)
		self.assertIn("optional ticket dispenser", self.notes("switch", 14))
		self.assertEqual("unused", self.devices[("solenoid", 18)]["availability"])
		self.assertNotIn("PWR", runtime.load_seed()["solenoid_test"][17]["reading"])

	def test_the_lamp_drawing_counts_past_the_backbox_lamp(self) -> None:
		self.assertEqual("backbox", self.devices[("lamp", 88)]["physical"]["location"])
		self.assertEqual((87, 88, 103), tuple(spatial.drawn_lamp(address) for address in (87, 89, 104)))
		self.assertIn("ref 88,", self.notes("lamp", 89))
		self.assertEqual({88, *range(105, 129)}, {a for (g, a), d in self.devices.items() if g == "lamp" and a <= 128 and d["physical"].get("location") == "backbox"})

	def test_quantities_match_the_placements(self) -> None:
		for device in self.devices.values():
			if device["spatial"]["status"] == "validated":
				self.assertEqual(device["physical"].get("quantity", 1), len(device["spatial"]["placements"]), device["id"])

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
		self.assertEqual([2, 11, 16], games["gameplay"]["Start with a credit and a full trough"])
		self.assertEqual([16, 19], games["gameplay"]["drop R (51) down: the AIR bank is complete"])
		self.assertEqual([31], games["gameplay"]["ball under the left ramp (72)"])
		self.assertEqual([12], games["locks"]["lower right standup (50)"])
		self.assertEqual([6, 7], games["locks"]["the ball rests at the left lock opto (39)"])
		self.assertEqual([30], games["injector"]["ball 2 rests behind ball 1 (46)"])
		presses = [fired for step, fired in games["injector"].items() if "during ball 1's plunger shot" in step]
		self.assertEqual([29 in fired for fired in presses], [True] + [False] * 5)
		self.assertFalse(any(29 in fired for step, fired in games["injector"].items() if step.endswith(("after the right ramp", "after the high orbit"))))
		ids = {device["id"] for device in self.devices.values()}
		coils = {d["id"] for (g, a), d in self.devices.items() if g == "solenoid" and d["kind"] == "coil" and d["availability"] == "used"}
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), ids, mechanism["id"])
		driven = {actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]}
		self.assertEqual({curator.solenoid_id(address) for address in (3, 4, 5, 9, 10, 13, 14, 15)}, coils - driven)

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
		for path in sorted((ROOT / "tools/harness-scenarios/capcom").glob("abv106-*.json")):
			self.assertNotIn(b"\r", path.read_bytes(), path.name)


class AirborneCuratorTests(unittest.TestCase):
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
		with unittest.mock.patch.object(sys, "argv", ["curate_airborne.py"]), unittest.mock.patch("sys.stderr"), self.assertRaises(SystemExit):
			curator.main()

	def test_an_unsettled_placement_stops_the_build(self) -> None:
		rows, results = curator.placements()
		weak = {**rows, "switch.matrix-54.sensor": {**rows["switch.matrix-54.sensor"], "status": "observed"}}
		curator.placements.cache_clear()
		try:
			with unittest.mock.patch.object(spatial, "resolve", return_value=(weak, results)), self.assertRaisesRegex(RuntimeError, "switch.matrix-54.sensor"):
				curator.placements()
		finally:
			curator.placements.cache_clear()


class AirborneSpatialTests(unittest.TestCase):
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
		self.assertEqual(191, len(recorded))

	def test_every_placement_rests_on_a_check_or_is_a_disclosed_projection(self) -> None:
		for name, row in self.rows.items():
			if "projection" in row:
				continue
			self.assertTrue(
				row.get("callout", {}).get("agrees") or row.get("cameras", {}).get("agrees") or row.get("measurement", {}).get("enclosed") or row.get("underside", {}).get("enclosed"), name,
			)
		self.assertEqual({("switch", a) for a in (28, 29, 30, 31, 39, 67)} | {("solenoid", 1), ("solenoid", 2)}, {row["device"] for row in self.rows.values() if "projection" in row})
		self.assertEqual(["switch.matrix-55.sensor"], [name for name, row in self.rows.items() if row.get("callout", {}).get("agrees") is False])

	def test_a_disc_read_elsewhere_leaves_the_placement_unsettled(self) -> None:
		def move(seeds: dict) -> None:
			read = next(item for item in seeds["callouts"]["pages"]["switches"]["reads"] if item.get("label", item.get("text")) == "54")
			read["pixel"] = [read["pixel"][0] - 200, read["pixel"][1] + 300]

		self.assertEqual("observed", self.resolve(move)["switch.matrix-54.sensor"]["status"])

	def test_a_moved_opening_is_refused(self) -> None:
		def move(seeds: dict) -> None:
			seeds["register"]["pages"]["playfield"]["reads"]["centre_hole"]["pixel"][0] += 150

		with self.assertRaises(ValueError):
			self.resolve(move)

	def test_a_diverter_away_from_the_table_is_refused(self) -> None:
		def move(seeds: dict) -> None:
			seeds["register"]["underside_parts"]["object_limit"] = 0.01

		with self.assertRaises(ValueError):
			self.resolve(move)

	def test_a_back_panel_part_needs_photographs_and_drawing_to_agree(self) -> None:
		def move(seeds: dict) -> None:
			for page in seeds["callouts"]["elevations"].values():
				page["parts"]["injector_plate"] = [[x + 20, y] for x, y in page["parts"]["injector_plate"]]

		row = self.resolve(move)["device.injector.effect"]
		self.assertFalse(row["cameras"]["agrees"])

	def test_the_report_repeats_the_seeds(self) -> None:
		report = load_json(curator.SPATIAL_REPORT_PATH)
		self.assertEqual(("pinmame-spatial-audit", "validated", [], 191), (report["format"], report["status"], report["unresolved"], report["placement_count"]))
		for name, key in (("objects", "table_objects"), ("callouts", "drawing_callouts"), ("register", "photo_register"), ("cameras", "photo_cameras")):
			self.assertEqual(hashlib.sha256((ROOT / spatial.SEEDS[name]).read_bytes()).hexdigest(), report["evidence"][key]["sha256"], name)


class AirborneRetainedEvidenceTests(unittest.TestCase):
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
			self.assertEqual(digest, check_manifest(folder / name, "abv106"), name)
		for name, digest in ((curator.OPERATORS_PDF, curator.MANUAL_SHA256), (curator.PRELIMINARY_PDF, curator.PRELIMINARY_SHA256), (curator.SCHEMATICS_PDF, curator.SCHEMATICS_SHA256)):
			self.assertEqual(digest, hashlib.sha256((folder / "ipdb" / name).read_bytes()).hexdigest(), name)

	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		review = root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if review is None:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		self.assertEqual(runtime.EVIDENCE_PATH.read_bytes(), runtime.build(review))

	def test_held_coils_follow_the_raw_runs(self) -> None:
		review = root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if review is None:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")

		def first(run: str, coil: int) -> tuple[float, float]:
			events = [e for e in json.loads((review / "airborne-1996/harness-runs" / run / "run.json").read_text(encoding="utf-8"))["events"] if e["event"] == "solenoid" and e["number"] == coil]
			on = next(e["time_s"] for e in events if e["state"])
			return on, next(e["time_s"] for e in events if not e["state"] and e["time_s"] > on)

		for run, seconds in (("gameplay", 34), ("locks", 5)):
			on, off = first(run, 19)
			self.assertAlmostEqual(seconds, off - on, delta=0.5)
		on, off = first("locks", 12)
		self.assertAlmostEqual(66, off - on, delta=0.5)

	def test_extraction_and_table_match_their_digests(self) -> None:
		vpx = root("PINMAME_VPX_SOURCES_ROOT")
		if vpx is None:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		curator.verify_extraction_manifest(vpx)
		folder = vpx / "capcom/airborne-1996"
		self.assertEqual(curator.TABLE_SHA256, hashlib.sha256((folder / "source" / curator.TABLE_FILE).read_bytes()).hexdigest())
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256((folder / "extracted-vpxtool/script.vbs").read_bytes()).hexdigest())


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path

from pinmame_game_defs.jsonio import file_sha256

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_external_evidence_manifest import check_manifest
import curate_data_east_star_trek as curator
import star_trek_1991_spatial as spatial


class DataEastStarTrekTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition, _ = curator.build()
		cls.switches = cls.devices("inputs", "pinmame.input.switch")
		cls.solenoids = cls.devices("outputs", "pinmame.output.solenoid")
		cls.lamps = cls.devices("outputs", "pinmame.output.lamp")

	@classmethod
	def devices(cls, field, group):
		return {d["binding"]["device"]: d for d in cls.definition[field] if d["binding"]["group"] == group}

	def test_generated_artifacts_match(self):
		for path, expected in curator.artifacts().items():
			with self.subTest(path=path.relative_to(ROOT)):
				self.assertEqual(path.read_bytes(), expected)
		self.assertFalse(curator.AUTHOR_READY.exists())
		self.assertEqual(file_sha256(curator.SCENARIO), curator.SCENARIO_HASH)

	def test_driver_group_display_and_address_envelopes(self):
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {f"trek_{suffix}" for suffix in ("110", "117", "11a", "120", "200", "201", "300", "301")})
		self.assertEqual({d.get("clone_of") for d in drivers.values() if d["id"] != "trek_201"}, {"trek_201"})
		self.assertEqual(drivers["trek_11a"]["physical_compatibility"], "identical")
		self.assertNotIn("display_overrides", drivers["trek_11a"])
		self.assertIn("520-5042-00", drivers["trek_11a"]["variant_notes"])
		self.assertEqual(self.definition["machine"]["ipdb_id"], 2356)
		display, = self.definition["displays"]
		self.assertEqual((display["controller_index"], display["width"], display["height"]), (0, 128, 16))
		self.assertEqual(set(self.switches), {-7, -6, *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.solenoids), set(range(1, 54)))
		self.assertEqual(set(self.lamps), set(range(1, 65)))

	def test_j8_and_upper_left_hole_cover_factory_inputs(self):
		dip, = self.devices("inputs", "pinmame.input.dip").values()
		self.assertEqual(dip["label"], "CPU PA7 Jumper J8")
		self.assertEqual(dip["availability"], "used")
		self.assertFalse(dip["initial_active"])
		self.assertIn(curator.PA7_ROM, dip["provenance"]["source_refs"])
		self.assertIs(self.switches[-7]["normally_closed"], False)
		self.assertIs(self.switches[-6]["normally_closed"], True)
		for address, label, wire in ((28, "Upper Left Hole Top", "GRN-YEL"), (52, "Upper Left Hole Bottom", "GRN-VIO")):
			contact = self.switches[address]
			self.assertEqual(contact["label"], label)
			self.assertFalse(contact["normally_closed"])
			self.assertEqual(contact["wiring"]["drive_wire"], wire)
			self.assertIn(curator.SWITCH_TEST, contact["provenance"]["source_refs"])
		self.assertNotIn("input_semantics", self.definition["coverage"]["missing"])

	def test_auxiliary_lines_and_rear_lamp_id_stability(self):
		for address in range(40, 45):
			output = self.solenoids[address]
			self.assertEqual((output["kind"], output["availability"]), ("virtual", "unused"))
			self.assertLessEqual({curator.CHASE_ROM, curator.PORT_RUNS}, set(output["provenance"]["source_refs"]))
		for address, label, previous_slug in (
			(44, "Left Ramp Green", "left-ramp-red"),
			(45, "Left Million Red", "left-million-green"),
			(63, "Right Million Red", "right-million-green"),
			(64, "Right Ramp Green", "right-ramp-red"),
		):
			lamp = self.lamps[address]
			self.assertEqual(lamp["id"], f"lamp.{previous_slug}")
			self.assertEqual(lamp["label"], label)
			self.assertIn(curator.REAR_PHOTO, lamp["provenance"]["source_refs"])
		self.assertNotIn("variant_differences", self.definition["coverage"]["missing"])

	def test_mirrors_are_distinct_from_physical_devices(self):
		pairs = {(link["source"], link["destination"]) for link in self.definition["relationships"]}
		for button, matrix in ((84, 15), (82, 16)):
			self.assertEqual(self.switches[button]["kind"], "switch")
			self.assertEqual(self.switches[matrix]["kind"], "virtual")
			self.assertIn((self.switches[button]["id"], self.switches[matrix]["id"]), pairs)
		for origin, output in zip(range(37, 40), range(51, 54), strict=True):
			self.assertEqual(self.solenoids[origin]["kind"], "virtual")
			self.assertEqual(self.solenoids[output]["kind"], "lamp")
			self.assertIn((self.solenoids[origin]["id"], self.solenoids[output]["id"]), pairs)

	def test_physical_quantities_and_partial_gate(self):
		self.assertEqual(self.solenoids[11]["kind"], "gi")
		self.assertEqual(self.solenoids[13]["kind"], "motor")
		self.assertEqual((self.lamps[36]["provenance"]["status"], self.lamps[36]["physical"]["quantity"]), ("validated", 2))
		self.assertEqual(len(self.lamps[36]["spatial"]["placements"]), 1)
		self.assertEqual((self.lamps[36]["wiring"]["drive_wire"], self.lamps[36]["wiring"]["return_wire"]), ("YEL-GRN", "RED-YEL"))
		self.assertEqual(self.definition["conflicts"], [])
		self.assertEqual(self.lamps[50]["physical"]["quantity"], 2)
		self.assertEqual(len(self.lamps[50]["spatial"]["placements"]), 2)
		self.assertEqual(self.solenoids[25]["physical"]["quantity"], 4)
		self.assertEqual(len(self.solenoids[25]["spatial"]["placements"]), 4)
		# The slingshots' contacts keep the earlier texture reads within the register's error.
		for address, pixels in ((19, [(403, 3077), (468, 3261)]), (51, [(1419, 3076), (1355, 3260)])):
			switch = self.switches[address]
			self.assertEqual(switch["physical"]["quantity"], 2)
			for placement, (x, y) in zip(switch["spatial"]["placements"], pixels, strict=True):
				self.assertAlmostEqual(placement["x"], x / 1992, delta=0.003)
				self.assertAlmostEqual(placement["y"], y / 4295, delta=0.003)
				self.assertEqual((placement["role"], placement["provenance"]["status"]), ("sensor", "validated"))
				self.assertIn(curator.SLING_BOARD, placement["provenance"]["source_refs"])
			self.assertEqual(curator.SLING_PHOTO in switch["spatial"]["placements"][0]["provenance"]["source_refs"], address == 51)
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["spatial_placement"])
		self.assertEqual({m["provenance"]["status"] for m in self.definition["mechanisms"]}, {"validated"})
		report = json.loads(curator.artifacts()[curator.REPORT.with_suffix(".json")])
		inventory = report["flasher_inventory"]
		self.assertEqual({row["unplaced_playfield_bulbs"] for row in inventory.values()}, {0})
		self.assertEqual(inventory["flasher.circuit-7b"]["backbox_bulbs"], 3)
		for row in inventory.values():
			self.assertEqual(row["total_bulbs"], row["backbox_bulbs"] + row["placed_playfield_bulbs"] + row["unplaced_playfield_bulbs"])

	def test_placements_and_what_stays_open(self):
		devices = {("switch", n): d for n, d in self.switches.items()} | {("solenoid", n): d for n, d in self.solenoids.items()} | {("lamp", n): d for n, d in self.lamps.items()}
		status = {key: d["spatial"]["status"] for key, d in devices.items() if "spatial" in d}
		self.assertEqual({key for key in devices if key not in status}, {("solenoid", n) for n in spatial.CHASE})
		self.assertEqual({key for key, value in status.items() if value == "observed"}, set(spatial.OPEN) | set(spatial.UNSETTLED))
		for key in {**spatial.OPEN, **spatial.UNSETTLED}:
			self.assertIn("Position not confirmed", devices[key]["physical"]["notes"])
		for number in spatial.CHASE:
			self.assertNotIn("quantity", devices["solenoid", number]["physical"])
			self.assertIn("The bulb count stays open", devices["solenoid", number]["physical"]["notes"])
			self.assertIn("Positions stay open", devices["solenoid", number]["physical"]["notes"])
		ids = [p["id"] for d in devices.values() for p in d.get("spatial", {}).get("placements", [])]
		self.assertEqual(len(ids), len(set(ids)))
		gi = devices["solenoid", 11]
		self.assertEqual([p["id"] for p in gi["spatial"]["placements"]], [f"gi.general-illumination.p{n}" for n in range(1, 29) if n != 20])
		self.assertEqual(gi["physical"]["quantity"], 27)
		statuses = {n: [p["provenance"]["status"] for p in devices["solenoid", n]["spatial"]["placements"]] for n in (9, 12)}
		self.assertEqual(statuses, {9: ["observed", "observed", "validated"], 12: ["observed", "observed", "validated", "validated"]})

	def test_crystal_bank_rests_on_the_lamp_drawing_alone(self):
		points = spatial.crystals(ROOT)
		self.assertEqual(set(points), set(range(53, 62)))
		for number, point in points.items():
			lamp = self.lamps[number]
			place, = lamp["spatial"]["placements"]
			self.assertEqual((place["x"], place["y"], place["provenance"]["status"]), (point["x"], point["y"], "validated"))
			self.assertEqual(place["provenance"]["source_refs"], [spatial.MANUAL, spatial.TABLE])
			self.assertIn("rests on that one drawing alone", lamp["physical"]["notes"])
		rows = [[points[n] for n in row] for row in ((53, 54), (55, 56, 57), (58, 59, 60, 61))]
		for row in rows:
			self.assertEqual([p["x"] for p in row], sorted(p["x"] for p in row))
			self.assertLess(max(p["y"] for p in row) - min(p["y"] for p in row), 0.002)
		report = json.loads(curator.REPORT.with_suffix(".json").read_bytes())
		self.assertEqual(len(report["one_drawing_alone"]["placements"]), 9)

	def test_ball_order_on_the_chutes(self):
		mechanism, = [m for m in self.definition["mechanisms"] if m["id"] == "mech.subway-vuk"]
		self.assertIn("28, 52, 29 and 40", mechanism["behavior"])
		self.assertIn("passes 28 first, then 52", self.switches[52]["physical"]["notes"])

	def test_port_runs_when_configured(self):
		root = os.getenv("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("Review evidence root is not configured")
		directory = Path(root) / curator.PORT_RUNS_REL
		self.assertEqual(check_manifest(directory, curator.DRIVER), curator.PORT_RUNS_MANIFEST_HASH)
		self.assertEqual(file_sha256(directory / "runtime/trek_201/run.json"), curator.PORT_RUN_HASH)
		excerpt = (curator.EXCERPTS / "port-runs.md").read_text(encoding="utf-8")
		runs = sorted((directory / "runtime").glob("*/run.json"))
		self.assertEqual(len(runs), 7)
		for path in runs:
			trace = json.loads(path.read_bytes())
			self.assertIsNone(trace["failure"])
			self.assertIn(file_sha256(path), excerpt)
			name = path.parent.name.removeprefix("trek_")
			scenario = "star-trek-" + ("201-no-coin" if name == "201-nocoin" else name + "-coins") + ".json"
			self.assertEqual(trace["scenario"]["sha256"], file_sha256(ROOT / "tools/harness-scenarios/data-east" / scenario))
			moves = [e for e in trace["events"] if e["event"] == "solenoid"]
			for line in range(40, 45):
				self.assertEqual([e["state"] for e in moves if e["number"] == line], [1, 0])
				self.assertLess(max(e["time_s"] for e in moves if e["number"] == line), 0.2)
			# The trough serves a ball only when a coin was counted.
			self.assertEqual(any(e["number"] == 2 for e in moves), "nocoin" not in name)

	def test_retained_pictures_when_configured(self):
		roots = {name: os.getenv(name) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")}
		if not all(roots.values()):
			self.skipTest("Evidence roots are not configured")
		spatial.verify_external(ROOT, lambda name: Path(roots[name]))
		posts = Path(roots["PINMAME_MANUALS_ROOT"]) / spatial.FOLDERS["chase"][1] / "posts.txt"
		self.assertEqual(file_sha256(posts), curator.CHASE_POSTS_HASH)

	def test_retained_vpx_source_when_configured(self):
		root = os.getenv("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("VPX evidence root is not configured")
		curator.verify_vpx(Path(root))

	def test_retained_manuals_when_configured(self):
		root = os.getenv("PINMAME_MANUALS_ROOT")
		if not root:
			self.skipTest("Manual evidence root is not configured")
		root = Path(root)
		self.assertEqual(file_sha256(root / curator.SHORT), curator.SHORT_HASH)
		self.assertEqual(file_sha256(root / curator.FULL), curator.FULL_HASH)
		for number, _, digest, _, _ in curator.BULLETINS:
			self.assertEqual(file_sha256(root / curator.MANUAL_REL / "factory-bulletins" / f"Sb{number}.pdf"), digest)
		report = json.loads(curator.REPORT.with_suffix(".json").read_bytes())
		for drawing in report["drawings"].values():
			self.assertEqual(file_sha256(root / curator.SHORT.parent / drawing["render"]), drawing["sha256"])

	def test_retained_runtime_source_when_configured(self):
		root = os.getenv("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("Review evidence root is not configured")
		path = Path(root) / curator.TRACE_REL
		self.assertEqual(check_manifest(path.parent, curator.DRIVER), curator.TRACE_MANIFEST_HASH)
		self.assertEqual(file_sha256(path), curator.TRACE_HASH)
		self.assertEqual(file_sha256(path.with_name("trek-201-start.json")), curator.RAW_SCENARIO_HASH)
		self.assertEqual(json.loads(curator.SCENARIO.read_bytes()), json.loads(path.with_name("trek-201-start.json").read_bytes()))
		trace = json.loads(path.read_bytes())
		self.assertIsNone(trace["failure"])
		transitions = [{t["number"]: t["states"] for t in step["transitions"]["solenoids"]} for step in trace["steps"]]
		self.assertEqual(transitions[3][2], [1, 0, 1, 0])
		self.assertEqual(transitions[6][3], [1, 0])
		self.assertEqual(transitions[8][1], [1, 0, 1])
		for step in transitions:
			for original in range(37, 40):
				self.assertEqual(step.get(original), step.get(original + 14))

	def test_retained_follow_up_sources_when_configured(self):
		root = os.getenv("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("Review evidence root is not configured")
		root = Path(root)
		for path, expected in ((curator.MOTOR_REL, curator.MOTOR_HASH), (curator.CHASE_REL, curator.CHASE_HASH),
		                       (curator.PA7_REL, curator.PA7_HASH)):
			self.assertEqual(file_sha256(root / path), expected)
		for photo in json.loads(curator.SEED.read_bytes())["photos"]:
			if photo.get("source_id") in (curator.SLING_PHOTO, curator.SLING_BOARD):
				self.assertEqual(file_sha256(root / photo["retained"]), photo["sha256"])
		display_path = root / curator.DISPLAY_REL
		self.assertEqual(check_manifest(display_path.parent, curator.MACHINE), curator.DISPLAY_HASH)
		switch_path = root / curator.SWITCH_TEST_REL
		self.assertEqual(check_manifest(switch_path.parent, curator.DRIVER), curator.SWITCH_TEST_HASH)
		self.assertEqual(file_sha256(curator.SWITCH_TEST_SCENARIO), curator.SWITCH_TEST_SCENARIO_HASH)
		for dip in (0, 1):
			trace = json.loads((switch_path.parent / f"switch-test-{dip}.json").read_bytes())
			self.assertIsNone(trace["failure"])
			self.assertEqual(trace["scenario"]["sha256"], curator.SWITCH_TEST_SCENARIO_HASH)
			stimulus, = [event for event in trace["events"] if event["event"] == "dip_stimulus"]
			self.assertEqual((stimulus["bank"], stimulus["default"], stimulus["state"]), (0, 0, dip))
			self.assertEqual(trace["steps"][3]["matched_text"], "STAR TREK SWITCH EDGES")
			samples = {row["label"]: row["displays"][0]["pixel_sha256"] for row in trace["snapshots"]}
			self.assertEqual(samples["18 reference left return first sample"],
			                 "ffc2ec9a47e28cd886ef2f467a4703a4ef8db22b8903af988d77c8cd60958758")
			self.assertEqual(samples["18 reference left return repeated first sample"],
			                 samples["18 reference left return first sample"])
			self.assertEqual(samples["28 upper-left top first sample"],
			                 "9ef4dc004b028b12181d4704998005dc3fd1ba8e2ce3fb4d4d235f6ab9ca5551")
			self.assertEqual(samples["52 upper-left bottom first sample"],
			                 "3dd0cadfecbe86a0a9e9c0ced1cc164e405f2b13b4f079d650121b1391023d9b")
			self.assertEqual(samples["28 release"], samples["reach the switch test"])
			self.assertEqual(samples["52 release"], samples["reach the switch test"])

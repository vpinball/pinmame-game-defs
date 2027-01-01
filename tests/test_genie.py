"""Identity, System 1 routing, wiring, placement and evidence guards for Genie."""
from __future__ import annotations

import copy
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_genie as curator
import genie_runtime_evidence as runtime
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")


def addressed(items, group):
	return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


def points(item):
	return [(placement["x"], placement["y"]) for placement in item["spatial"].get("placements", [])]


class GenieTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION_PATH)
		cls.switches = addressed(cls.definition["inputs"], curator.SWITCH)
		cls.dips = addressed(cls.definition["inputs"], curator.DIP)
		cls.contacts = addressed(cls.definition["inputs"], curator.CONTACT)
		cls.solenoids = addressed(cls.definition["outputs"], curator.SOLENOID)
		cls.lamps = addressed(cls.definition["outputs"], curator.LAMP)
		cls.coils = addressed(cls.definition["outputs"], curator.DIRECT)
		cls.legends = addressed(cls.definition["outputs"], curator.LEGEND)
		cls.circuits = addressed(cls.definition["outputs"], curator.ILLUMINATION)
		cls.mechanisms = {item["id"]: item for item in cls.definition["mechanisms"]}
		cls.report = load_json(ROOT / curator.REPORT_PATH)
		cls.evidence = load_json(ROOT / curator.RUNTIME_PATH)
		cls.geometry = curator.Geometry(ROOT)

	def copy_inputs(self, target: Path) -> None:
		for path in (curator.OBJECTS_PATH, curator.REGISTER_PATH, curator.BELOW_PATH, curator.RUNS_PATH, curator.KNOWLEDGE_SEED_PATH, curator.RUNTIME_PATH):
			(target / path).parent.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(ROOT / path, target / path)
		shutil.copytree(ROOT / curator.EXCERPTS, target / curator.EXCERPTS)

	def changed(self, file, edit):
		"""The curator reading one of its seeds with a change."""
		original = curator.load_json

		def read(path):
			data = copy.deepcopy(original(path))
			if Path(path).name == file.name:
				edit(data)
			return data
		return patch.object(curator, "load_json", side_effect=read)

	def test_identity_and_driver(self):
		machine = self.definition["machine"]
		self.assertEqual((curator.MACHINE_ID, "435", 1979, 997, "GRBKZ-ML8Oe"), tuple(machine[key] for key in ("id", "model_number", "year", "ipdb_id", "opdb_id")))
		self.assertEqual([("genie", "gts1s", "identical")], [(driver["id"], driver["clone_of"], driver["physical_compatibility"]) for driver in self.definition["drivers"]])
		self.assertEqual(("pinmame.gts1", "0x100000000", True), tuple(self.definition["controller"][key] for key in ("platform", "hardware_generation", "inversion_applied_by_emulator")))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(["author_ready"], [entry["coverage_status"] for entry in catalog["machines"] if entry["id"] == curator.MACHINE_ID])
		self.assertNotEqual([curator.MACHINE_ID], [entry["machine_id"] for entry in catalog["drivers"] if entry["id"] == "hexagone"])
		self.assertFalse((ROOT / curator.PARTIAL_PATH).exists())
		self.assertFalse((ROOT / "machines/stubs/pinmame/genie.json").exists())

	def test_every_controller_address_is_settled(self):
		self.assertEqual(set(range(-8, 0)) | {10 * line + strobe for line in range(8) for strobe in range(8)} | set(range(81, 89)), set(self.switches))
		self.assertEqual((set(range(1, 33)), set(range(1, 49)), set(range(1, 65))), (set(self.dips), set(self.solenoids), set(self.lamps)))
		used = lambda items: {address for address, item in items.items() if item["availability"] == "used"}
		self.assertEqual(runtime.ASSIGNED_CELLS | {-1, 0, 4, 56, 66, 76, 82, 84}, used(self.switches))
		self.assertEqual(({*range(1, 25), 29, 32}) - {15, 16, 24}, used(self.dips))
		self.assertEqual({*range(1, 9), 17, 45, 46, 47, 48}, used(self.solenoids))
		self.assertEqual({*range(1, 34), 36, *range(37, 45)}, used(self.lamps))
		self.assertEqual({*range(37, 45)}, {address for address in used(self.lamps) if self.lamps[address]["kind"] == "virtual"})
		self.assertEqual(set(), {item["availability"] for item in self.definition["inputs"] + self.definition["outputs"]} - {"used", "unused"})

	def test_normally_closed_contacts(self):
		self.assertEqual([76], [address for address, item in self.switches.items() if item.get("normally_closed")])
		self.assertEqual([False] * 6 + [True] * 2, [self.contacts[number]["normally_closed"] for number in range(1, 9)])
		self.assertEqual([2, 1, 1, 1, 1, 1, 2, 3], [self.contacts[number]["physical"]["quantity"] for number in range(1, 9)])

	def test_sound_board_lines_are_no_chimes(self):
		self.assertEqual({"control_signal"}, {self.solenoids[address]["kind"] for address in (3, 4, 5)})
		self.assertEqual({3: "sound board, lower cabinet", 9: "CPU board", 29: "sound board", 32: "sound board"}, {3: self.solenoids[3]["physical"]["location"], **{address: self.dips[address]["physical"]["location"] for address in (9, 29, 32)}})
		self.assertEqual(["service.sound-test"], self.switches[-1]["roles"])

	def test_wiring_follows_the_chart_and_genies_own_sheets(self):
		self.assertEqual({"board": "A1 CPU board", "drive_connection": "A1J7-2", "drive_wire": "Blk-Brn-Brn (011)", "return_connection": "A1J7-13", "return_wire": "Brn-Blk-Blk (100)"}, self.switches[10]["wiring"])
		for address in range(4):
			self.assertEqual("A1J6-3", self.switches[address]["wiring"]["return_connection"])
		self.assertEqual("A1J6-3 and A1J7-12", self.switches[4]["wiring"]["return_connection"])
		self.assertEqual({1: "A-16570", 2: "A-5195", 3: None, 4: None, 5: None, 6: "A-16570", 7: "A-18318", 8: "A-18102"}, {address: self.solenoids[address]["physical"].get("part_number") for address in range(1, 9)})
		self.assertEqual({1: "A-5194", 2: "A-1496", 3: "A-1496", 4: "A-5194", 5: "A-16890"}, {number: item["physical"]["part_number"] for number, item in self.coils.items()})
		self.assertIn("(866)", self.switches[33]["physical"]["notes"])
		self.assertIn("WHITE", self.switches[74]["physical"]["notes"].upper())

	def test_a_transcription_that_differs_is_rejected(self):
		chart, factory = curator.CHART_EXCERPT, curator.FACTORY_EXCERPT
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			outputs, switches = curator.output_wiring(target), curator.switch_wiring(target)
			self.assertEqual((44, 40), (len(outputs), len(switches)))
			texts = {path: (target / path).read_bytes().decode() for path in (chart, factory)}

			def rejected(path, before, after, check):
				self.assertIn(before, texts[path])
				(target / path).write_bytes(texts[path].replace(before, after, 1).encode())
				with self.subTest(after), self.assertRaises((RuntimeError, KeyError)):
					check(target)
				(target / path).write_bytes(texts[path].encode())
			pin = outputs["L17"]["wiring"]["control_connection"].removeprefix("A3")
			rejected(chart, f"| {pin} |", f"| {pin}9 |", curator.output_wiring)
			rejected(factory, "| A-18318 |", "| A-18319 |", curator.output_wiring)
			drive = switches[13]["wiring"]["drive_connection"]
			rejected(chart, drive, drive + "9", curator.switch_wiring)
			rejected(factory, "| 866 |", "| 366 |", curator.switch_wiring)

	def test_lamps_have_one_insert_each(self):
		placed = {address: points(item) for address, item in self.lamps.items() if item["spatial"]["status"] == "validated"}
		self.assertEqual({*range(4, 34), 36}, set(placed))
		self.assertEqual({1}, {len(places) for places in placed.values()})
		self.assertEqual(31, len({places[0] for places in placed.values()}))

		def drop(data): data["positions"].pop("insert L33")
		with self.changed(curator.REGISTER_PATH, drop), self.assertRaises((RuntimeError, KeyError)):
			curator.Geometry(ROOT)

	def test_multiplier_and_bonus_lamps(self):
		self.assertEqual({factor: f"lamp.bonus-{factor}x" for factor in range(2, 6)}, {factor: self.lamps[runtime.MULTIPLIERS[factor]]["id"] for factor in range(2, 6)})
		self.assertEqual("signal.multiplier-1x", self.lamps[runtime.MULTIPLIERS[1]]["id"])
		# Both columns run from the player to the rear.
		for column in ([points(self.lamps[address])[0][1] for address in range(23, 32)], [points(self.lamps[runtime.MULTIPLIERS[factor]])[0][1] for factor in range(2, 6)]):
			self.assertEqual(sorted(column, reverse=True), column)
		# The lit half of a letter stands at its own lane, not at the other one.
		for address, (top, left) in {10: (16, 9), 11: (15, 10), 13: (13, 8), 14: (14, 7)}.items():
			lanes = points(self.switches[address])
			for lamp, lane in ((top, lanes[0]), (left, lanes[1])):
				here = points(self.lamps[lamp])[0]
				nearest = min((curator.playfield_register.distance(here, point), number) for number in (10, 11, 13, 14) for point in points(self.switches[number]))
				self.assertEqual(address, nearest[1], lamp)
				self.assertLess(curator.playfield_register.distance(here, lane), 0.07)

	def test_target_banks(self):
		groups = {"seven-target-bank": (8, (30, 70, 31, 71, 60, 74, 61), ("red", "white", "red", "white", "red", "white", "red")), "four-target-bank": (7, (20, 21, 23, 24), ("yellow",) * 4)}
		for name, (coil, switches, colours) in groups.items():
			bank = self.mechanisms[f"mechanism.{name}"]
			self.assertEqual([self.solenoids[coil]["id"]], bank["actuators"])
			self.assertEqual([self.switches[address]["id"] for address in switches], bank["sensors"])
			self.assertEqual([f"{colour}-drop-{number}" for number, colour in enumerate(colours, 1)], [self.switches[address]["id"].removeprefix("switch.") for address in switches])
			across = [points(self.switches[address])[0][0] for address in switches]
			self.assertEqual(sorted(across), across)
			ends = points(self.solenoids[coil])
			self.assertTrue(all(across[0] - 0.05 < x < across[-1] + 0.05 for x, _ in ends))
		self.assertEqual((2, 1), (len(points(self.solenoids[8])), len(points(self.solenoids[7]))))

	def test_switch_placements(self):
		self.assertEqual({10: 2, 11: 2, 13: 2, 14: 2, 50: 10, 53: 5, 54: 2, 63: 4, 64: 2, 73: 2}, {address: len(points(item)) for address, item in self.switches.items() if len(points(item)) > 1})
		for address in (10, 11, 13, 14, 50, 53, 54, 63, 64, 73):
			self.assertEqual(len(points(self.switches[address])), self.switches[address]["physical"]["quantity"])
		self.assertEqual(15, sum(name.startswith("lane ") for entry in curator.PLAYFIELD_SWITCHES.values() for name in entry[2]))
		left, right = points(self.switches[73])
		self.assertTrue(left[0] < 0.2 and right[0] > 0.8)
		self.assertIn("print three", self.switches[73]["physical"]["notes"])
		# One of the two tilt contacts is in the cabinet.
		self.assertEqual((2, 1), (self.switches[4]["physical"]["quantity"], len(points(self.switches[4]))))

	def test_flippers(self):
		for address, button, side, feed, stroke in ((46, 82, "right", 6, 8), (48, 84, "left", 5, 7)):
			coil, second = self.solenoids[address], self.solenoids[address - 1]
			self.assertEqual(("coil", len(curator.FLIPPERS[address][2]), "A-17875"), (coil["kind"], coil["physical"]["quantity"], coil["physical"]["part_number"]))
			self.assertEqual(points(coil), points(self.contacts[stroke]))
			self.assertEqual(points(coil)[0], points(self.contacts[feed])[0])
			down = [y for _, y in points(coil)]
			self.assertEqual(sorted(down, reverse=True), down)
			self.assertEqual(("virtual", "not_applicable"), (second["kind"], second["spatial"]["status"]))
			self.assertEqual([self.switches[button]["id"], f"switch.top-{side}-flipper-feed", f"switch.{side}-flippers-end-of-stroke"], self.mechanisms[f"mechanism.{side}-flippers"]["sensors"])

	def test_general_illumination(self):
		self.assertEqual({1: "gi.playfield", 2: "gi.backbox", 3: "gi.coin-chutes"}, {number: item["id"] for number, item in self.circuits.items()})
		lamps = points(self.circuits[1])
		self.assertEqual((36, 36, 36), (self.circuits[1]["physical"]["quantity"], len(lamps), len(set(lamps))))
		self.assertIn("is not known", self.circuits[1]["physical"]["notes"])
		self.assertNotIn("quantity", self.circuits[2]["physical"])
		self.assertEqual({"not_applicable"}, {self.circuits[number]["spatial"]["status"] for number in (2, 3)})

	def test_what_a_tilt_leaves_lit(self):
		self.assertIn("a tilt does not cut it", self.lamps[4]["physical"]["notes"])
		self.assertIn("a tilt does not darken it", self.lamps[3]["physical"]["notes"])
		self.assertEqual({1: "lamp.ball-in-play-legend", 2: "lamp.game-over-legend", 3: "lamp.match-legend", 4: "lamp.tilt-legend"}, {number: item["id"] for number, item in self.legends.items()})

	def test_option_switches_and_displays(self):
		self.assertEqual(["S4", "S3", "S2", "S1", "S8", "S7", "S6", "S5", *(f"S{number}" for number in range(9, 25))], [self.dips[address]["aliases"][-1]["value"] for address in range(1, 25)])
		self.assertEqual({29: "S2", 32: "S1"}, {address: self.dips[address]["aliases"][-1]["value"] for address in (29, 32)})
		self.assertEqual(2, self.switches[73]["physical"]["quantity"])
		self.assertEqual([(12, 6), (18, 6), (0, 6), (6, 6), (40, 2), (32, 2)], [(item["segment_start"], item["width"]) for item in self.definition["displays"]])

	def test_sound_switches_are_described_by_the_value_pinmame_takes(self):
		# A closed switch grounds the line, and the driver passes the DIP's value on as its level.
		for address, one, zero in ((32, "Value 1: the scoring switches make sounds", "Value 0: plain tones"), (29, "Value 1: a tune plays", "Value 0: none")):
			notes = self.dips[address]["physical"]["notes"]
			self.assertIn(one, notes)
			self.assertIn(zero, notes)
			self.assertIn(curator.MANUAL, self.dips[address]["provenance"]["source_refs"])

	def test_numbers_stand_where_the_factory_draws_them(self):
		offsets = self.report["location_drawing"]
		self.assertEqual(65, len(offsets))
		self.assertEqual(offsets, curator.compare_with_drawing(ROOT, self.geometry))
		self.assertLess(max(offsets.values()), curator.DRAWING_LIMIT)
		for first, second in (("insert L28", "insert L29"), ("sw61", "sw74"), ("insert L5", "insert L6")):
			geometry = copy.deepcopy(self.geometry)
			store = geometry.objects if first.startswith("sw") else geometry.rows
			store[first], store[second] = store[second], store[first]
			with self.subTest(first), self.assertRaisesRegex(RuntimeError, "location drawing"):
				curator.compare_with_drawing(ROOT, geometry)

	def test_every_placement_was_measured(self):
		placements = {placement["id"]: [placement["x"], placement["y"]] for item in self.definition["inputs"] + self.definition["outputs"] if item["spatial"]["status"] == "validated" for placement in item["spatial"]["placements"]}
		self.assertEqual(placements, {identifier: row["point"] for identifier, row in self.report["placements"].items()})
		self.assertEqual((len(placements), 79), (self.report["placement_count"], self.report["placed_device_count"]))
		parts = {row["part"] for row in self.report["placements"].values()}
		# What is measured but not placed: the ends of two openings at which no coil acts, and the coil of the kicking rubber, which its note gives.
		self.assertEqual({"four-target bank opening, left end", "outhole opening, right part", "kicking rubber coil"}, set(self.report["positions"]) - parts)
		self.assertEqual({name for _, _, name, _ in curator.TARGETS.values()}, parts - set(self.report["positions"]))
		for name, row in self.report["positions"].items():
			self.assertTrue(row["enclosed"] or row["extrapolation"], name)
			self.assertTrue(row["checks"], name)

	def test_moved_and_swapped_objects_are_rejected(self):
		def moved(data): data["objects"]["SW73A"][0] += 0.02
		def swapped(data): data["objects"]["L23"], data["objects"]["L24"] = data["objects"]["L24"], data["objects"]["L23"]
		def targets(data): data["objects"]["sw61"], data["objects"]["sw74"] = data["objects"]["sw74"], data["objects"]["sw61"]
		def target(data): data["objects"]["sw20"][1] += 0.03
		def flipper(data): data["objects"]["RightFlipper1"][1] += 0.08
		for edit in (moved, swapped, targets, target, flipper):
			with self.subTest(edit.__name__), self.changed(curator.OBJECTS_PATH, edit), self.assertRaises(RuntimeError):
				curator.Geometry(ROOT)

	def test_an_output_the_chart_names_cannot_be_unused(self):
		chart = curator.output_wiring(ROOT)
		for code in ("L34", "L35"):
			changed = copy.deepcopy(chart)
			changed[code]["printed"] = "Fitted Lamp"
			with self.subTest(code), patch.object(curator, "output_wiring", return_value=changed), self.assertRaisesRegex(RuntimeError, "names a load"):
				curator.build_outputs(ROOT, self.geometry)

	def test_outputs_in_play_are_the_fitted_ones(self):
		def run(number): return {"events": [{"event": "lamp", "number": number, "state": 1} for number in (*sorted(runtime.FLAG_LAMPS), number)], "steps": []}
		runtime.check_outputs_in_play({"gameplay": run(36)})
		for number in (34, 35, 45):
			with self.assertRaises(RuntimeError):
				runtime.check_outputs_in_play({"gameplay": run(number)})
		self.assertEqual(runtime.FLAG_LAMPS, set(curator.FLAG_LAMPS))

	def test_sources_are_used_and_scripts_are_told_apart(self):
		sources = {item["id"]: item for item in self.definition["sources"]}
		self.assertFalse(sources[curator.SCRIPT]["known_working"])
		self.assertTrue(sources[curator.CORPUS]["known_working"])
		for address in (61, 74):
			self.assertIn("swapped", self.switches[address]["physical"]["notes"])
		used = set()

		def walk(value):
			if isinstance(value, dict):
				used.update(value.get("source_refs", ()))
				for child in value.values():
					walk(child)
			elif isinstance(value, list):
				for child in value:
					walk(child)
		walk({key: value for key, value in self.definition.items() if key != "sources"})
		self.assertLessEqual(used, set(sources))
		self.assertEqual(set(), set(sources) - used - {curator.CATALOG})

	def test_definition_is_author_ready_and_uses_profile_addresses(self):
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		groups = {group["id"]: group["address_rules"] for group in load_json(ROOT / "controllers/pinmame/gts1.json")["groups"]}
		for item in self.definition["inputs"] + self.definition["outputs"]:
			rules, address = groups[item["binding"]["group"]], item["binding"]["device"]
			self.assertTrue(any(rule["minimum"] <= address <= rule["maximum"] for rule in rules), item["id"])

	def test_curated_artifacts_are_deterministic(self):
		with patch.object(curator, "check_external_evidence"):
			curator.check(ROOT)
		self.assertEqual((ROOT / curator.SEED_PATH).read_bytes(), (ROOT / curator.DEFINITION_PATH).read_bytes())

	def test_check_and_regeneration_keep_changed_records(self):
		with tempfile.TemporaryDirectory() as folder, patch.object(curator, "check_external_evidence"):
			target = Path(folder)
			self.copy_inputs(target)
			curator.regenerate(target)
			curator.check(target)
			note, partial, definition = target / curator.KNOWLEDGE_PATH, target / curator.PARTIAL_PATH, target / curator.DEFINITION_PATH
			original = note.read_bytes()
			note.write_bytes(original + b"x")
			with self.assertRaisesRegex(RuntimeError, "drift"):
				curator.check(target)
			note.write_bytes(original)
			partial.parent.mkdir(parents=True, exist_ok=True)
			partial.write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "stale partial"):
				curator.check(target)
			with self.assertRaisesRegex(RuntimeError, "changed partial"):
				curator.regenerate(target)
			self.assertTrue(partial.exists())
			partial.unlink()
			definition.write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "changed author-ready"):
				curator.regenerate(target)
			self.assertEqual(b"{}", definition.read_bytes())

	def test_wrong_external_root_fails_instead_of_skipping(self):
		with tempfile.TemporaryDirectory() as folder:
			for name in ROOTS:
				with self.subTest(name), patch.dict(os.environ, {key: "" for key in ROOTS} | {name: folder}), self.assertRaisesRegex(RuntimeError, "external evidence"):
					curator.check_external_evidence()

	def test_retained_evidence(self):
		if not any(os.environ.get(name) for name in ROOTS):
			self.skipTest("no retained evidence root is set")
		curator.check_external_evidence()

	def test_scenarios_match_the_pinned_runs(self):
		pins = load_json(ROOT / curator.RUNS_PATH)["runs"]
		self.assertEqual(set(pins), set(self.evidence["runtime"]["observations"]["runs"]))
		raw = self.evidence["runtime"]["raw_runs"]
		self.assertEqual({path.name for path in (ROOT / runtime.SCENARIOS).glob("genie-*.json")}, {Path(run["scenario_path"]).name for run in raw})
		for run in raw:
			self.assertEqual(run["scenario_sha256"], hashlib.sha256((ROOT / run["scenario_path"]).read_bytes()).hexdigest())
			self.assertEqual(run["sha256"], pins[run["name"]]["sha256"])

	def test_retained_runs_rebuild_the_compact_evidence(self):
		root = os.environ.get("PINMAME_RUNTIME_EVIDENCE_ROOT")
		if not root:
			self.skipTest("PINMAME_RUNTIME_EVIDENCE_ROOT is not set")
		self.assertEqual((ROOT / curator.RUNTIME_PATH).read_bytes(), canonical_bytes(runtime.derive(Path(root) / curator.MACHINE_ID)))


if __name__ == "__main__":
	unittest.main()

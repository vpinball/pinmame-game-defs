"""Identity, System 80 routing, wiring, placement, rule and evidence guards for The Amazing Spider-Man."""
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
import curate_the_amazing_spider_man as curator
import the_amazing_spider_man_runtime_evidence as runtime
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")


def addressed(items, group):
	return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


def points(item):
	return [(placement["x"], placement["y"]) for placement in item["spatial"].get("placements", [])]


def distance(one, other):
	return curator.playfield_register.distance(one, other)


class SpiderManTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION_PATH)
		cls.switches = addressed(cls.definition["inputs"], curator.SWITCH)
		cls.dips = addressed(cls.definition["inputs"], curator.DIP)
		cls.solenoids = addressed(cls.definition["outputs"], curator.SOLENOID)
		cls.lamps = addressed(cls.definition["outputs"], curator.LAMP)
		cls.mechanisms = {item["id"]: item for item in cls.definition["mechanisms"]}
		cls.report = load_json(ROOT / curator.REPORT_PATH)
		cls.evidence = load_json(ROOT / curator.RUNTIME_PATH)
		cls.geometry = curator.Geometry(ROOT)

	def copy_inputs(self, target: Path) -> None:
		for path in (curator.OBJECTS_PATH, curator.REGISTER_PATH, curator.RUNS_PATH, curator.KNOWLEDGE_SEED_PATH, curator.RUNTIME_PATH):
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

	def test_identity_and_drivers(self):
		machine = self.definition["machine"]
		self.assertEqual((curator.MACHINE_ID, "653", 1980, 2285, "GrXlr-MOEE2"), tuple(machine[key] for key in ("id", "model_number", "year", "ipdb_id", "opdb_id")))
		self.assertEqual([("spidermn", "gts80s", "identical"), ("spiderm7", "spidermn", "compatible")], [(driver["id"], driver["clone_of"], driver["physical_compatibility"]) for driver in self.definition["drivers"]])
		self.assertEqual(("pinmame.gts80", "0x200000000", True), tuple(self.definition["controller"][key] for key in ("platform", "hardware_generation", "inversion_applied_by_emulator")))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(["author_ready"], [entry["coverage_status"] for entry in catalog["machines"] if entry["id"] == curator.MACHINE_ID])
		self.assertEqual({"spidermn", "spiderm7"}, {entry["id"] for entry in catalog["drivers"] if entry["machine_id"] == curator.MACHINE_ID})
		self.assertFalse((ROOT / curator.PARTIAL_PATH).exists())

	def test_every_controller_address_is_settled(self):
		self.assertEqual(set(range(-8, 0)) | {10 * strobe + line for strobe in range(8) for line in range(8)} | set(range(111, 119)), set(self.switches))
		self.assertEqual((set(range(1, 43)), set(range(1, 12)) | set(range(45, 49)), set(range(64))), (set(self.dips), set(self.solenoids), set(self.lamps)))
		having = lambda items, state: {address for address, item in items.items() if item["availability"] == state}
		self.assertEqual({0, 10, 20, 30, 40, 1, 11, 21, 31, 41, 51, 61, 2, 12, 22, 32, 42, 50, 60, 70, 71, 72, 57, 67, 7, 17, 27, 37, 47, 112, 114, -1, -4}, having(self.switches, "used"))
		self.assertEqual({*range(1, 31), 41, 42}, having(self.dips, "used"))
		self.assertEqual({3, 4, 7}, having(self.solenoids, "optional"))
		self.assertEqual(set(range(52)) - {8, 9, 48}, having(self.lamps, "used"))
		self.assertEqual(set(range(52, 61)), having(self.lamps, "optional"))

	def test_slam_line_is_the_only_normally_closed_switch(self):
		self.assertEqual([-1], [address for address, item in self.switches.items() if item.get("normally_closed")])
		self.assertIs(False, self.switches[-1]["initial_active"])
		self.assertEqual(2, self.switches[-1]["physical"]["quantity"])

	def test_wiring_follows_the_manual(self):
		self.assertEqual({"board": "A1 control board", "drive_connection": "A1J6-7", "return_connection": "A1J6-17"}, {key: value for key, value in self.switches[67]["wiring"].items() if not key.endswith("wire")})
		self.assertEqual("A1J5-1", self.switches[47]["wiring"]["return_connection"])
		self.assertEqual({1: "A3J4-7", 2: "A3J4-13"}, {address: self.solenoids[address]["wiring"]["control_connection"] for address in (1, 2)})
		self.assertEqual(("A3J2-7", "A3J2-8"), tuple(self.lamps[address]["wiring"]["control_connection"] for address in (10, 11)))
		for address in (10, 11):
			self.assertIn(f"L{21 - address}", self.lamps[address]["physical"]["notes"])
		self.assertEqual(24, self.solenoids[9]["wiring"]["nominal_voltage_v"])

	def test_a_transcription_that_differs_is_rejected(self):
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			outputs, switches = curator.output_wiring(target), curator.switch_wiring(target)
			texts = {path: (target / path).read_bytes().decode() for path in (curator.SCHEMATICS, curator.CONNECTORS, curator.PLAYBOARD)}

			def rejected(path, before, after, check):
				self.assertIn(before, texts[path])
				(target / path).write_bytes(texts[path].replace(before, after, 1).encode())
				with self.subTest(after), self.assertRaises((RuntimeError, KeyError)):
					check(target)
				(target / path).write_bytes(texts[path].encode())
			pin = outputs["L17"]["wiring"]["control_connection"]
			rejected(curator.SCHEMATICS, f"| {pin} |", f"| {pin}9 |", curator.output_wiring)
			rejected(curator.SCHEMATICS, f"| {pin.removeprefix('A3')} |", f"| {pin.removeprefix('A3')}9 |", curator.output_wiring)
			drive = switches[13]["wiring"]["drive_connection"]
			rejected(curator.SCHEMATICS, f"| {drive} |", f"| {drive}9 |", curator.switch_wiring)
			rejected(curator.CONNECTORS, "STR 3", "STR 4", curator.switch_wiring)
			rejected(curator.PLAYBOARD, "| 42 |", "| 43 |", curator.switch_wiring)

	def test_lamps_have_their_inserts(self):
		placed = {address: points(item) for address, item in self.lamps.items() if item["spatial"]["status"] == "validated"}
		self.assertEqual({3, *range(12, 48), 49, 50, 51}, set(placed))
		self.assertEqual({25: 3, 45: 2, 46: 2, 47: 2, 49: 2, 50: 2}, {address: len(places) for address, places in placed.items() if len(places) > 1})
		self.assertEqual(sum(map(len, placed.values())), len({place for places in placed.values() for place in places}))

		def drop(data): data["positions"].pop("insert L33")
		with self.changed(curator.REGISTER_PATH, drop), self.assertRaises((RuntimeError, KeyError)):
			curator.Geometry(ROOT)

	def test_each_insert_stands_before_its_switch(self):
		# The five spots stand before the right bank in the same slanting line, at one distance from their targets.
		gaps = [[one - other for one, other in zip(points(self.lamps[15 + index])[0], points(self.switches[10 * index])[0])] for index in range(5)]
		for axis in (0, 1):
			self.assertLess(max(gap[axis] for gap in gaps) - min(gap[axis] for gap in gaps), 0.005)
		near = {12: 2, 13: 12, 14: 22}
		for lamp, switch in near.items():
			here = points(self.lamps[lamp])[0]
			self.assertEqual(switch, min((distance(here, points(self.switches[other])[0]), other) for other in near.values())[1], lamp)
		# A lane switch and the lamp that is lit for it, lane by lane.
		for lamp, switch in {45: 51, 46: 61, 49: 31, 50: 41}.items():
			for insert, lane in zip(points(self.lamps[lamp]), points(self.switches[switch]), strict=True):
				self.assertEqual(lane, min((distance(insert, place), place) for other in (31, 41, 51, 61) for place in points(self.switches[other]))[1], lamp)
		self.assertEqual(points(self.switches[72]), points(self.lamps[47]))
		self.assertEqual(points(self.switches[50]), points(self.lamps[51]))

	def test_switch_placements(self):
		self.assertEqual({31: 2, 32: 4, 41: 2, 42: 8, 51: 2, 61: 2, 72: 2}, {address: len(points(item)) for address, item in self.switches.items() if len(points(item)) > 1})
		for address in (31, 32, 41, 42, 51, 61, 72):
			self.assertEqual(len(points(self.switches[address])), self.switches[address]["physical"]["quantity"])
		outside, back = points(self.switches[51])
		self.assertTrue(outside[0] < 0.1 and back[0] > 0.8)
		back, outside = points(self.switches[61])
		self.assertTrue(back[0] < 0.1 < 0.85 < outside[0])
		self.assertEqual((2, 1), (self.switches[57]["physical"]["quantity"], len(points(self.switches[57]))))

	def test_target_banks_and_holes(self):
		for name, coil, switches, axis in (("right-bank", 6, (0, 10, 20, 30, 40), 1), ("left-bank", 5, (1, 11, 21), 0)):
			bank = self.mechanisms[f"mechanism.{name}"]
			self.assertEqual(([self.solenoids[coil]["id"]], [self.switches[address]["id"] for address in switches]), (bank["actuators"], bank["sensors"]))
			along = [points(self.switches[address])[0][axis] for address in switches]
			self.assertEqual(sorted(along), along)
			self.assertEqual(points(self.switches[switches[len(switches) // 2]]), points(self.solenoids[coil]))
		self.assertEqual(points(self.switches[12]), points(self.solenoids[1]))
		self.assertEqual(points(self.switches[2]) + points(self.switches[22]), points(self.solenoids[2]))
		across = [points(self.switches[address])[0][0] for address in (2, 12, 22)]
		self.assertEqual(sorted(across), across)

	def test_flippers_follow_the_buttons(self):
		for side, button, outputs in (("right", 112, (45, 46)), ("left", 114, (47, 48))):
			self.assertEqual([self.switches[button]["id"]], self.mechanisms[f"mechanism.{side}-flippers"]["sensors"])
			for address in outputs:
				self.assertEqual("virtual", self.solenoids[address]["kind"])
				self.assertIn(f"({button})", self.solenoids[address]["physical"]["notes"])
			for name in curator.FLIPPERS[side]:
				self.assertEqual(side == "left", self.geometry.point(name)[0][0] < 0.5)

	def test_general_illumination(self):
		circuits = {item["id"]: item for item in self.definition["outputs"] if item["kind"] == "gi"}
		self.assertEqual({"gi.playboard-illumination": (curator.GI_CHANNEL, 0), "gi.light-box": (curator.ILLUMINATION, 5), "gi.coin-chutes": (curator.ILLUMINATION, 6)}, {name: (item["binding"]["group"], item["binding"]["device"]) for name, item in circuits.items()})
		lamps = points(circuits["gi.playboard-illumination"])
		self.assertEqual((26, 26, 26), (circuits["gi.playboard-illumination"]["physical"]["quantity"], len(lamps), len(set(lamps))))
		self.assertLessEqual({points(self.switches[address])[0] for address in (2, 12, 22, 70, 71)}, set(lamps))

	def test_displays_of_both_drivers(self):
		self.assertEqual([(2, 6), (9, 6), (22, 6), (29, 6), (40, 1), (41, 1), (42, 1), (43, 1)], [(item["segment_start"], item["width"]) for item in self.definition["displays"]])
		self.assertEqual(list(range(8)), self.evidence["runtime"]["observations"]["display_indices_seen"])
		wider = self.definition["drivers"][1]["display_overrides"]
		self.assertEqual([(item["id"], item["segment_start"], 7) for item in self.definition["displays"][:4]], [(item["target"], item["segment_start"], item["width"]) for item in wider])

	def test_every_placement_was_measured(self):
		placements = {placement["id"]: [placement["x"], placement["y"]] for item in self.definition["inputs"] + self.definition["outputs"] if item["spatial"]["status"] == "validated" for placement in item["spatial"]["placements"]}
		self.assertEqual(placements, {identifier: row["point"] for identifier, row in self.report["placements"].items()})
		self.assertEqual(len(placements), self.report["placement_count"])
		parts = {row["part"] for row in self.report["placements"].values()}
		# What no PinMAME address belongs to is described in the mechanisms.
		self.assertEqual({*(name for names in curator.FLIPPERS.values() for name in names), "left kicking rubber contact 1", "left kicking rubber contact 2", "right kicking rubber contact"}, set(self.report["positions"]) - parts)
		text = " ".join(item["behavior"] for item in self.definition["mechanisms"])
		for name in set(self.report["positions"]) - parts:
			self.assertIn(self.geometry.text(name), text)
		for name, row in self.report["positions"].items():
			self.assertTrue(row["enclosed"] or row["extrapolation"], name)
			self.assertTrue(row["checks"], name)

	def test_moved_and_swapped_objects_are_rejected(self):
		def moved(data): data["objects"]["sw51"][0] += 0.02
		def swapped(data): data["objects"]["l23"], data["objects"]["l24"] = data["objects"]["l24"], data["objects"]["l23"]
		def targets(data): data["objects"]["sw30"], data["objects"]["sw40"] = data["objects"]["sw40"], data["objects"]["sw30"]
		def lanes(data): data["objects"]["sw31"], data["objects"]["sw41"] = data["objects"]["sw41"], data["objects"]["sw31"]
		def contact(data): data["objects"]["sw42d"][1] += 0.04
		for edit in (moved, swapped, targets, lanes, contact):
			with self.subTest(edit.__name__), self.changed(curator.OBJECTS_PATH, edit), self.assertRaises(RuntimeError):
				curator.Geometry(ROOT)

	def test_an_output_with_a_load_cannot_be_unused(self):
		sheet = curator.output_wiring(ROOT)
		for code in ("L8", "L48"):
			changed = copy.deepcopy(sheet)
			changed[code]["printed"] = "Fitted Lamp"
			with self.subTest(code), patch.object(curator, "output_wiring", return_value=changed), self.assertRaisesRegex(RuntimeError, "has a load"):
				curator.build_outputs(ROOT, self.geometry)

	def test_rules(self):
		options = [0, 0, 0, 0, 0, 0]

		def switch_on(*numbers):
			return [value | sum(1 << (number - 1) % 8 for number in numbers if (number - 1) // 8 == index) for index, value in enumerate(options)]
		three, five = runtime.Game(switch_on(17)), runtime.Game(options)
		for game, target, highest in ((three, 3000, 29), (five, 500, 20)):
			game.close(40)
			self.assertEqual(target, game.score)
			for _ in range(40):
				game.add_bonus(1)
			self.assertEqual(highest, game.bonus)
		game = runtime.Game(switch_on(17))
		game.close(31)
		self.assertEqual({45, 50}, game.lamps() & {45, 46, 49, 50})
		for _ in range(2):
			game.close(51)
		self.assertEqual((15000, 3, True), (game.score, game.multiplier, 45 in game.lamps()))
		for hole in (22, 2, 12):
			game.close(hole)
		# The third hole completes the set and counts out the bonus at once: it stands at 1 + 2 + 3.
		self.assertEqual((15000 + 15000 + 6000 * 3, 1, 2), (game.score, game.bonus, len(game.spots)))

	def test_outputs_in_play_are_the_fitted_ones(self):
		def run(kind, number): return {"run": {"events": [{"event": kind, "number": number, "state": 1}]}}
		self.assertEqual({51}, runtime.check_outputs(run("lamp", 51)))
		runtime.check_outputs(run("solenoid", 9))
		for kind, number in (("lamp", 52), ("solenoid", 12)):
			with self.assertRaises(RuntimeError):
				runtime.check_outputs(run(kind, number))

	def test_sources_are_used_and_scripts_are_told_apart(self):
		sources = {item["id"]: item for item in self.definition["sources"]}
		self.assertFalse(sources[curator.SCRIPT]["known_working"])
		self.assertTrue(sources[curator.CORPUS]["known_working"] and sources[curator.SECOND_CORPUS]["known_working"])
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
		self.assertEqual({curator.CATALOG, curator.IPDB, curator.SECOND_CARD, curator.CABINET}, set(sources) - used)

	def test_definition_is_author_ready_and_uses_profile_addresses(self):
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		groups = {group["id"]: group["address_rules"] for group in load_json(ROOT / "controllers/pinmame/gts80.json")["groups"]}
		for item in self.definition["inputs"] + self.definition["outputs"]:
			rules, address = groups[item["binding"]["group"]], item["binding"]["device"]
			self.assertTrue(any(address in rule.get("values", ()) or rule.get("minimum", 999) <= address <= rule.get("maximum", -999) for rule in rules), item["id"])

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
		self.assertEqual({path.name for path in (ROOT / runtime.SCENARIOS).glob("*.json")}, {Path(run["scenario_path"]).name for run in raw})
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

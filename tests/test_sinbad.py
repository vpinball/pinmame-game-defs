"""Identity, System 1 routing, wiring, placement and evidence guards for Sinbad."""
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
import curate_sinbad as curator
import sinbad_runtime_evidence as runtime
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine

ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")


def addressed(items, group):
	return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


def point(item, index=0):
	placement = item["spatial"]["placements"][index]
	return placement["x"], placement["y"]


class SinbadTests(unittest.TestCase):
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
		cls.photos = load_json(ROOT / curator.PHOTOS_PATH)
		cls.evidence = load_json(ROOT / curator.RUNTIME_PATH)
		cls.runs = cls.evidence["runtime"]["observations"]["runs"]

	def copy_inputs(self, target: Path) -> None:
		for path in (curator.OBJECTS_PATH, curator.PHOTOS_PATH, curator.RUNS_PATH, curator.KNOWLEDGE_SEED_PATH, curator.RUNTIME_PATH):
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
		self.assertEqual((curator.MACHINE_ID, "412 SS", 1978, 2159, "G4xqN-MD1Rj"), tuple(machine[key] for key in ("id", "model_number", "year", "ipdb_id", "opdb_id")))
		self.assertEqual([("sinbad", "gts1", "identical"), ("sinbadn", "sinbad", "identical")], [(driver["id"], driver["clone_of"], driver["physical_compatibility"]) for driver in self.definition["drivers"]])
		self.assertIn("score 50,000 points each time", self.definition["drivers"][1]["variant_notes"])
		self.assertEqual(("pinmame.gts1", "0x100000000", True), tuple(self.definition["controller"][key] for key in ("platform", "hardware_generation", "inversion_applied_by_emulator")))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(["author_ready"], [entry["coverage_status"] for entry in catalog["machines"] if entry["id"] == curator.MACHINE_ID])
		self.assertFalse((ROOT / curator.PARTIAL_PATH).exists())
		for driver in ("sinbad", "sinbadn"):
			self.assertFalse((ROOT / f"machines/stubs/pinmame/{driver}.json").exists())

	def test_every_controller_address_is_settled(self):
		self.assertEqual(set(range(-8, 0)) | {10 * line + strobe for line in range(8) for strobe in range(8)} | set(range(81, 89)), set(self.switches))
		self.assertEqual((set(range(1, 25)), set(range(1, 49)), set(range(1, 65))), (set(self.dips), set(self.solenoids), set(self.lamps)))
		used = lambda items: {address for address, item in items.items() if item["availability"] == "used"}
		self.assertEqual(runtime.ASSIGNED_CELLS | {0, 4, 56, 66, 76, 82, 84}, used(self.switches))
		self.assertEqual(set(range(1, 25)) - {15, 16, 24}, used(self.dips))
		self.assertEqual({*range(1, 9), 17, 45, 46, 47, 48}, used(self.solenoids))
		self.assertEqual({*range(1, 12), *range(13, 35)}, used(self.lamps))
		self.assertEqual("virtual", self.lamps[13]["kind"])
		self.assertEqual(set(), {item["availability"] for item in self.definition["inputs"] + self.definition["outputs"]} - {"used", "unused"})

	def test_normally_closed_contacts(self):
		self.assertEqual([76], [address for address, item in self.switches.items() if item.get("normally_closed")])
		self.assertEqual([False, False, True, True], [self.contacts[number]["normally_closed"] for number in range(1, 5)])
		self.assertEqual([], [alias for item in self.contacts.values() for alias in item["aliases"]])

	def test_reset_groups_follow_the_shafts(self):
		groups = {"white-yellow-targets": (6, (20, 21, 24)), "purple-targets": (7, (30, 31, 34)), "red-targets": (8, (50, 51, 60, 61))}
		for name, (coil, switches) in groups.items():
			bank = self.mechanisms[f"mechanism.{name}"]
			self.assertEqual([self.solenoids[coil]["id"]], bank["actuators"])
			self.assertEqual([self.switches[address]["id"] for address in switches], bank["sensors"])
		self.assertEqual({1: "relay", 2: "relay"}, {address: item["kind"] for address, item in self.lamps.items() if item["kind"] not in ("lamp", "virtual")})

	def test_wiring_follows_the_chart(self):
		self.assertEqual({"board": "A1 CPU board", "drive_connection": "A1J7-6", "drive_wire": "Purple", "return_connection": "A1J7-15", "return_wire": "Purple-White"}, self.switches[54]["wiring"])
		for address in range(4):
			self.assertEqual("A1J6-3", self.switches[address]["wiring"]["return_connection"])
		self.assertEqual("A1J6-7 and A1J7-6", self.switches[4]["wiring"]["drive_connection"])
		self.assertEqual(("A3J5-15", "Wht-Grn", "Q04 (MPS-U45)"), tuple(self.lamps[4]["wiring"][key] for key in ("control_connection", "control_wire", "driver_transistor")))
		self.assertEqual({1: "A-16570", 2: "A-5195", 3: "A-17876", 4: "A-17876", 5: "A-17876", 6: "A-16570", 7: "A-16570", 8: "A-17891"}, {address: self.solenoids[address]["physical"]["part_number"] for address in range(1, 9)})

	def test_a_chart_that_differs_from_the_factory_drawings_is_rejected(self):
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			curator.output_wiring(target)
			curator.switch_wiring(target)
			for path, before, after, check in ((curator.CHART_EXCERPT, "| Q17 | J5-1 | L17 |", "| Q17 | J5-2 | L17 |", curator.output_wiring),
					(curator.CHART_EXCERPT, "| STROBE 3 | A1J7-7;", "| STROBE 3 | A1J7-6;", curator.switch_wiring),
					(curator.CHART_EXCERPT, "| STROBE 4 | A1J7-6;", "| STROBE 4 | A1J7-7;", curator.switch_wiring)):
				original = (target / path).read_bytes()
				self.assertEqual(1, original.count(before.encode()), before)
				(target / path).write_bytes(original.replace(before.encode(), after.encode()))
				with self.subTest(after), self.assertRaises(RuntimeError):
					check(target)
				(target / path).write_bytes(original)

	def test_lamps_have_one_insert_each(self):
		inserts = {int(name[1:]) for name in self.photos["board"]["objects"] if curator.is_lamp(name)}
		self.assertEqual(29, len(inserts))
		self.assertEqual(inserts, {address for address, item in self.lamps.items() if item["spatial"]["status"] == "validated"})
		for address in inserts:
			views = self.report["lamps"][self.lamps[address]["id"] + ".emitter"]["photographs"]
			self.assertTrue({"back", "below"} & set(views), address)
		with self.changed(curator.PHOTOS_PATH, lambda data: data["board"]["objects"].pop("L33")), self.assertRaisesRegex(RuntimeError, "not in the playfield picture: .'L33'"):
			curator.Geometry(ROOT)

	def test_multiplier_and_bonus_lamps(self):
		self.assertEqual({factor: f"lamp.bonus-{factor}x" for factor in runtime.MULTIPLIERS}, {factor: self.lamps[address]["id"] for factor, address in runtime.MULTIPLIERS.items()})
		self.assertEqual([f"lamp.bonus-{thousand}000" for thousand in range(1, 11)], [self.lamps[address]["id"] for address in runtime.BONUS])
		# The column runs from the player to the rear.
		column = [point(self.lamps[address])[1] for address in runtime.BONUS]
		self.assertEqual(sorted(column, reverse=True), column)
		self.assertEqual({"yellow": {7, 8, 33, 34}, "white": {9, 10, 11}}, {name: runtime.BANK_LAMPS[name] for name in ("yellow", "white")})

	def test_an_output_the_chart_names_cannot_be_unused(self):
		geometry, chart = curator.Geometry(ROOT), curator.output_wiring(ROOT)
		for code in ("L12", "L13", "L35"):
			changed = copy.deepcopy(chart)
			changed[code]["printed"] = "Fitted Lamp"
			with self.subTest(code), patch.object(curator, "output_wiring", return_value=changed), self.assertRaisesRegex(RuntimeError, "names a load"):
				curator.build_outputs(ROOT, geometry)

	def test_option_switches_and_displays(self):
		self.assertEqual(["S4", "S3", "S2", "S1", "S8", "S7", "S6", "S5", *(f"S{number}" for number in range(9, 25))], [self.dips[address]["aliases"][-1]["value"] for address in range(1, 25)])
		self.assertEqual([(12, 6), (18, 6), (0, 6), (6, 6), (40, 2), (32, 2)], [(item["segment_start"], item["width"]) for item in self.definition["displays"]])

	def test_switch_placements(self):
		self.assertEqual({14: 2, 40: 2, 41: 3, 44: 2, 54: 8, 74: 4}, {address: len(item["spatial"]["placements"]) for address, item in self.switches.items() if len(item["spatial"].get("placements", [])) > 1})
		for bank, axis, sign in (((21, 24), 0, 1), ((30, 31, 34), 0, 1), ((50, 51, 60, 61), 1, -1)):
			line = [sign * point(self.switches[address])[axis] for address in bank]
			self.assertEqual(sorted(line), line)
		lanes = [point(self.switches[address], 0)[0] for address in (70, 71, 40, 41)]
		self.assertEqual(sorted(lanes), lanes)
		for lamp, switch, index in ((5, 70, 0), (6, 71, 0), (7, 40, 0), (8, 40, 1), (9, 41, 0), (10, 41, 1), (11, 41, 2), (33, 44, 0), (34, 44, 1)):
			nearest = min((curator.photo_fit.distance(point(self.lamps[lamp]), point(self.switches[address], number)), address, number) for address in (40, 41, 44, 70, 71) for number in range(len(self.switches[address]["spatial"].get("placements", ()))))
			self.assertEqual((switch, index), nearest[1:], lamp)

	def test_tilt_places_only_its_playfield_contact(self):
		self.assertEqual((2, 1), (self.switches[4]["physical"]["quantity"], len(self.switches[4]["spatial"]["placements"])))
		self.assertEqual(tuple(self.report["under_playfield_parts"]["weighted tilt switch, contacts"]), point(self.switches[4]))

	def test_parts_seen_from_below_stand_where_the_photograph_shows_them(self):
		parts = curator.under_playfield_parts()
		for item, index, name in ((self.solenoids[1], 0, "outhole coil"), (self.solenoids[6], 0, "white and yellow bank reset coil"), (self.solenoids[7], 0, "purple bank reset coil"), (self.solenoids[8], 0, "red bank reset coil"), (self.switches[66], 0, "outhole switch"),
				(self.switches[14], 0, "left bumper contacts"), (self.switches[14], 1, "right bumper contacts"), (self.contacts[1], 0, "left bumper contacts"), (self.contacts[2], 0, "right bumper contacts")):
			self.assertEqual(tuple(parts[name]), point(item, index), name)

	def test_no_placement_is_extrapolated(self):
		geometry = curator.Geometry(ROOT)
		for section in ("switches", "coils_at_table_objects", "flipper_pivots", "lamps", "general_illumination"):
			for identifier, row in self.report[section].items():
				if row["photographs"]:
					self.assertEqual(0, curator.nearest(row["photographs"]), identifier)
		for row in self.report["seen_from_below"].values():
			self.assertEqual(0, curator.beyond(row["point"], geometry.outlines["below"]), row["part"])
		# Only the drop targets and the contacts in the notches of their slots rest on the playfield picture alone.
		unseen = {row["part"] for section in ("switches", "coils_at_table_objects", "lamps", "general_illumination") for row in self.report[section].values() if not row["photographs"]}
		self.assertEqual({name for _, _, name, _ in curator.TARGETS.values()} | {"SW54c", "SW54f", "SW54h"}, unseen)

	def test_the_points_at_the_edge_are_needed(self):
		def without(*names):
			def edit(data):
				for view in (*curator.VIEWS, "board"):
					for name in names:
						data[view].get("fixings", {}).pop(name, None)
			return edit
		for names in (("printed corner, left",), ("edge hole, right",), ("hinge bolts, left", "hinge bolts, right"), ("insert opening, red lane",)):
			with self.subTest(names), self.changed(curator.PHOTOS_PATH, without(*names)), self.assertRaises(RuntimeError):
				curator.build(ROOT)

	def test_every_placement_is_checked(self):
		placements = {placement["id"] for item in self.definition["inputs"] + self.definition["outputs"] if item["spatial"]["status"] == "validated" for placement in item["spatial"]["placements"]}
		sections = [set(self.report[name]) for name in ("switches", "coils_at_table_objects", "lamps", "general_illumination", "seen_from_below")]
		self.assertEqual(placements, set().union(*sections))
		self.assertEqual(len(placements), sum(map(len, sections)))
		self.assertEqual((63, 107), (self.report["placed_device_count"], self.report["placement_count"]))

	def test_wrong_readings_and_moved_objects_are_rejected(self):
		def moved(data): data["objects"]["SW71"][0] += 0.05
		def swapped(data): data["objects"]["TR1"], data["objects"]["TR4"] = data["objects"]["TR4"], data["objects"]["TR1"]
		def rubber(data): data["objects"]["SW54b"][1] += 0.05
		def target(data): data["objects"]["TargetSW41a"][0] += 0.08
		for edit in (moved, swapped, rubber, target):
			with self.subTest(edit.__name__), self.changed(curator.OBJECTS_PATH, edit), self.assertRaises(RuntimeError):
				curator.Geometry(ROOT)
		for view, group, name in (("above", "objects", "L18"), ("restored", "objects", "SW44"), ("back", "objects", "L24"), ("below", "lamp_sockets", "L26"), ("below", "general_illumination_sockets", "yellow bank"), ("board", "general_illumination_holes", "yellow bank"), ("board", "contact_holes", "SW54g")):
			def shift(data): data[view][group][name][0] += data[view]["pixels"][0] * 0.05
			with self.subTest(f"{view} {name}"), self.changed(curator.PHOTOS_PATH, shift), self.assertRaises(RuntimeError):
				curator.Geometry(ROOT)

	def test_beyond_measures_the_distance_outside_an_outline(self):
		square = [(0, 0), (1, 0), (1, 1), (0, 1)]
		self.assertEqual(0.0, curator.beyond((0.5, 0.5), square))
		self.assertAlmostEqual(0.2, curator.beyond((0.5, 1.2), square))
		self.assertAlmostEqual(0.5, curator.beyond((1.3, 1.4), square))

	def test_a_reading_is_also_held_in_the_photograph_itself(self):
		rows = curator.photo_pairs(ROOT)["below"]
		socket = load_json(ROOT / curator.PHOTOS_PATH)["below"]["star_button_sockets"]["star rollover 1"]
		self.assertEqual(0, curator.outside(socket, rows))
		# Without the insert opening the socket lies inside in table coordinates and half a pixel outside in the photograph.
		self.assertAlmostEqual(0.46, curator.outside(socket, curator.photo_pairs(ROOT, ("insert opening, red lane",))["below"]), 2)
		self.assertEqual({"relay, left", "relay, right"}, curator.Geometry(ROOT).unheld)

	def test_flipper_coils_stand_where_they_hang(self):
		objects, parts = load_json(ROOT / curator.OBJECTS_PATH)["objects"], curator.under_playfield_parts()
		for address, pivots, side, button in ((46, ["RightFlipper", "Flipper1"], "right", 82), (48, ["LeftFlipper", "Flipper2"], "left", 84)):
			coil, second = self.solenoids[address], self.solenoids[address - 1]
			self.assertEqual(("coil", 2, "A-17875"), (coil["kind"], coil["physical"]["quantity"], coil["physical"]["part_number"]))
			self.assertEqual([tuple(parts[f"{place} {side} flipper coil"]) for place in ("lower", "upper")], [point(coil, index) for index in range(2)])
			for name in pivots:
				self.assertIn("x {}, y {}".format(*objects[name]), coil["physical"]["notes"])
			self.assertEqual(("virtual", "not_applicable"), (second["kind"], second["spatial"]["status"]))
			self.assertEqual([self.switches[button]["id"], f"switch.{side}-flippers-end-of-stroke"], self.mechanisms[f"mechanism.{side}-flippers"]["sensors"])

	def test_general_illumination(self):
		self.assertEqual({1: "gi.playfield", 2: "gi.backbox", 3: "gi.coin-chutes"}, {number: item["id"] for number, item in self.circuits.items()})
		self.assertEqual((26, 26), (self.circuits[1]["physical"]["quantity"], len(self.circuits[1]["spatial"]["placements"])))
		self.assertEqual({"round hole": 18, "star button socket": 4, "hole of the standup target": 2, "bumper cap": 2}, {place: sum(row["place"] == place for row in self.report["general_illumination"].values()) for place in ("round hole", "star button socket", "hole of the standup target", "bumper cap")})
		# The lamp and the button of one number belong together; the lamp hangs beside its button.
		lamps = {placement["id"]: (placement["x"], placement["y"]) for placement in self.circuits[1]["spatial"]["placements"]}
		buttons = [point(self.switches[74], index) for index in range(4)]
		for number in range(1, 5):
			lamp = lamps[f"gi.playfield.star-rollover-{number}"]
			distances = [curator.photo_fit.distance(lamp, button) for button in buttons]
			self.assertEqual(number - 1, distances.index(min(distances)))
			self.assertTrue(0 < min(distances) <= curator.STAR_SOCKET_LIMIT)
		self.assertIn("dark while lamp output 2 is on", self.circuits[1]["physical"]["notes"])
		self.assertEqual({"not_applicable"}, {self.circuits[number]["spatial"]["status"] for number in (2, 3)})

	def test_hard_wired_coils_and_legends(self):
		self.assertEqual({1: ("coil.pop-bumper-left", "A-1496"), 2: ("coil.pop-bumper-right", "A-1496"), 3: ("coil.coin-lockout", "A-16890")}, {number: (item["id"], item["physical"]["part_number"]) for number, item in self.coils.items()})
		self.assertEqual({1: "unused", 2: "used", 3: "used", 4: "used"}, {number: item["availability"] for number, item in self.legends.items()})
		self.assertEqual("lamp.ball-in-play-legend", self.legends[1]["id"])
		self.assertEqual(["coil.pop-bumper-left", "coil.pop-bumper-right"], self.mechanisms["mechanism.pop-bumpers"]["actuators"])

	def test_a_tilt_leaves_the_backglass_legends_their_supply(self):
		self.assertIn("The T relay cuts the playfield bulb only", self.lamps[4]["physical"]["notes"])
		self.assertIn("a tilt does not darken it", self.lamps[3]["physical"]["notes"])
		for address in (2, 3, 4):
			self.assertLessEqual({curator.LIGHT_BOX, curator.BOTTOM_BOARD}, set(self.lamps[address]["provenance"]["source_refs"]))

	def test_banks_reset_on_the_tenth_target_only(self):
		def run(*reset):
			return {"order-wypr": {"steps": [{"label": f"{number:03} target {number} drops", "transitions": {"solenoids": [{"number": coil, "states": [1, 0]} for coil in (6, 7, 8)] if number in reset else []}} for number in range(1, 11)]}}
		self.assertEqual(1, runtime.check_no_early_reset(run(10)))
		for reset in ((1, 10), (9,), ()):
			with self.subTest(reset), self.assertRaises(RuntimeError):
				runtime.check_no_early_reset(run(*reset))

	def test_norwegian_awards_are_told_apart(self):
		for item in (self.switches[70], self.switches[71], self.lamps[5], self.lamps[6]):
			self.assertIn("sinbadn", item["physical"]["notes"])
			self.assertIn("run with three balls a game only", item["physical"]["notes"])

	def test_outputs_in_play_are_the_fitted_ones(self):
		run = lambda number: {"events": [{"event": "lamp", "number": number, "state": 1}], "steps": []}
		runtime.check_outputs_in_play({"gameplay": run(34)})
		for number in (12, 35):
			with self.assertRaises(RuntimeError):
				runtime.check_outputs_in_play({"gameplay": run(number)})

	def test_sources_are_used_and_scripts_are_told_apart(self):
		sources = {item["id"]: item for item in self.definition["sources"]}
		self.assertFalse(sources[curator.SCRIPT]["known_working"])
		self.assertTrue(sources[curator.CORPUS]["known_working"] and sources[curator.SECOND_CORPUS]["known_working"])
		self.assertIn("pulses it for the right bumper", self.switches[13]["physical"]["notes"])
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

	def test_definition_validates_and_is_author_ready(self):
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		groups = {group["id"] for group in load_json(ROOT / "controllers/pinmame/gts1.json")["groups"]}
		self.assertEqual(set(), {item["binding"]["group"] for item in self.definition["inputs"] + self.definition["outputs"]} - groups)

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
		self.assertEqual(set(pins), set(self.runs))
		raw = self.evidence["runtime"]["raw_runs"]
		self.assertEqual({path.name for path in (ROOT / runtime.SCENARIOS).glob("sinbad*-*.json")}, {Path(run["scenario_path"]).name for run in raw})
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

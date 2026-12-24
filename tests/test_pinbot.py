"""Fail-closed tests for the Williams Pin-Bot (1986) definition.

Each test pins one fact against the evidence that decided it: the ROM's own coil, lamp and switch
tables and service tests for names and addresses, pinned PinMAME's pbGameData for the A/C bank, the
special-solenoid switch map and the flipper copy, and the factory drawings for the placements the
callout check validates. A regression names the fact that broke.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_pinbot  # noqa: E402
import drawing_callouts  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "williams" / "pinbot-1986.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "pinbot-1986.md"
RUNTIME_PATH = ROOT / "evidence" / "runtime" / "system-11" / "pinbot-l5-service-and-mechanisms.json"
CALLOUT_SEED = ROOT / "tools" / "seeds" / "williams" / "pinbot-1986-callouts.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "williams.pinbot.1986"

DRIVERS = {"pb_l5", "pb_l3", "pb_l2", "pb_l1", "pb_p4", "pb_l5h", "pb_j1", "pb_j2", "pb_j3", "pb_j5"}
# Coil-test step order as the ROM displays it, paired with the address that pulsed (run coil-test).
COIL_TEST = [1, 25, 2, 26, 3, 27, 4, 28, 5, 29, 6, 30, 7, 31, 8, 32, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
SPECIAL_SWITCHES = {17: 53, 19: 48, 20: 54, 21: 55, 22: 52}
UNUSED_SWITCHES = {21, 27, 41, 42, 43, 57, 58, 61, 62, 63, 64}
CHEST = {28, 29, 30, 31, 32, 36, 37, 38, 39, 40, 44, 45, 46, 47, 48, 52, 53, 54, 55, 56, 60, 61, 62, 63, 64}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


class PinbotDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"] if i["binding"]["group"] == "pinmame.input.switch"}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(RUNTIME_PATH)

	def test_curator_reproduces_every_artifact(self) -> None:
		curate_pinbot.check(ROOT)

	def test_definition_validates_and_is_author_ready(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertFalse(curate_pinbot.STALE_DEFINITION_PATH.exists())
		self.assertEqual([], self.definition["conflicts"])

	def test_driver_tree_is_exactly_the_pb_clone_tree(self) -> None:
		self.assertEqual(DRIVERS, {d["id"] for d in self.definition["drivers"]})
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in self.definition["drivers"]))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		owners = {d["id"]: d.get("machine_id") for d in catalog["drivers"] if d["id"].startswith("pb_")}
		self.assertEqual(DRIVERS, set(owners))
		self.assertEqual({"williams.pinbot.1986"}, set(owners.values()))

	def test_every_controller_address_is_enumerated(self) -> None:
		self.assertEqual(set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)), set(self.switches))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))

	def test_coil_names_follow_the_rom_coil_test(self) -> None:
		observed = self.runtime["runtime"]["observations"]["runs"]["coil-test"]["ordered_solenoid_on_sequence"]
		self.assertEqual(COIL_TEST, observed)
		for address in COIL_TEST:
			self.assertIn(curate_pinbot.ROM_COIL_NAMES[address], self.solenoids[address]["physical"]["notes"])

	def test_ac_bank_is_published_at_25_to_32(self) -> None:
		for pair in range(1, 9):
			a, c = self.solenoids[pair], self.solenoids[pair + 24]
			self.assertEqual(f"{pair:02d}A", [x["value"] for x in a["aliases"] if x["namespace"] == "manual.address"][0])
			self.assertEqual(f"{pair:02d}C", [x["value"] for x in c["aliases"] if x["namespace"] == "manual.address"][0])
			self.assertEqual(a["wiring"]["driver_transistor"], c["wiring"]["driver_transistor"])
			self.assertNotEqual(a["wiring"]["control_connection"], c["wiring"]["control_connection"])
		self.assertEqual("Solenoid Select (A/C) Relay", self.solenoids[14]["label"])
		self.assertEqual("relay", self.solenoids[14]["kind"])

	def test_special_solenoids_follow_their_own_switches(self) -> None:
		relations = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["id"].startswith("relationship.special-solenoid-")}
		expected = {(f"switch.matrix-{sw}", curate_pinbot.output_id(sol)) for sol, sw in SPECIAL_SWITCHES.items()}
		self.assertEqual(expected, relations)
		self.assertEqual("gi", self.solenoids[18]["kind"])
		gameplay = self.runtime["runtime"]["observations"]["runs"]["gameplay"]["solenoid_addresses_seen"]
		self.assertTrue(set(SPECIAL_SWITCHES) <= set(gameplay))

	def test_flipper_buttons_are_copied_into_the_lane_change_switches(self) -> None:
		relations = {(r["source"], r["destination"]) for r in self.definition["relationships"] if "flipper-column" in r["id"]}
		self.assertEqual({("switch.flipper-column-82", "switch.matrix-11"), ("switch.flipper-column-84", "switch.matrix-10")}, relations)
		for address in (10, 11):
			self.assertIn("cannot drive it directly", self.switches[address]["physical"]["notes"])
		levels = self.runtime["runtime"]["observations"]["runs"]["switch-levels"]["note"]
		self.assertIn("public 82: displayed 'R. LANE CHANGE'", levels)
		self.assertIn("public 84: displayed 'L. LANE CHANGE'", levels)

	def test_every_fitted_switch_is_normally_open(self) -> None:
		levels = self.runtime["runtime"]["observations"]["runs"]["switch-levels"]["note"]
		self.assertIn("for public 1-60.", levels)
		for address in range(1, 65):
			device = self.switches[address]
			if address in UNUSED_SWITCHES:
				self.assertEqual("unused", device["availability"])
				self.assertNotIn("normally_closed", device)
			else:
				self.assertEqual("used", device["availability"])
				self.assertIs(False, device["normally_closed"], address)

	def test_unused_lamp_and_backbox_lamps(self) -> None:
		self.assertEqual("unused", self.lamps[59]["availability"])
		for address in range(1, 9):
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"])
		self.assertEqual(2, self.lamps[1]["physical"]["quantity"])
		chest = {a for a, lamp in self.lamps.items() if lamp["label"].startswith("Chest ")}
		self.assertEqual(CHEST, chest)

	def test_rom_name_excerpt_matches_the_curator(self) -> None:
		text = (EXCERPTS / "rom-name-tables.md").read_text(encoding="utf-8")
		section = text.split("## Switch table")[1].split("## Coil table")[0]
		rows = dict(re.findall(r"^\| (\d+) \| (.+?) \|$", section, re.M))
		self.assertEqual({str(k): v for k, v in curate_pinbot.ROM_SWITCH_NAMES.items()}, rows)
		section = text.split("## Lamp table")[1].split("## Switch table")[0]
		rows = dict(re.findall(r"^\| (\d+) \| (.+?) \|$", section, re.M))
		self.assertEqual({str(k): v for k, v in curate_pinbot.ROM_LAMP_NAMES.items()}, rows)

	def test_callout_check_validates_exactly_the_agreeing_placements(self) -> None:
		seed = load(CALLOUT_SEED)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		failing = {pid for pid, d in decisions["placements"].items() if not d["agrees"]}
		self.assertEqual({"switch.matrix-40.sensor"}, failing)
		statuses = {p["id"]: p["provenance"]["status"] for p in [pl for c in ("inputs", "outputs") for d in self.definition[c] for pl in (d.get("spatial") or {}).get("placements", [])]}
		# The callout check fails for the ramp switch; the photograph of the ramp settles that one.
		self.assertEqual({"validated"}, set(statuses.values()))
		corrected = [r for r in seed["pages"]["pdf-58"]["reads"] if "verifier_note" in r]
		self.assertEqual(["24"], [r["label"] for r in corrected])

	def test_photographs_place_the_lamps_the_table_lacks(self) -> None:
		def points(address: int) -> list[tuple]:
			return [(p["id"], p["x"], p["y"]) for p in self.solenoids[address]["spatial"]["placements"]]

		def refs(device: dict) -> set[str]:
			return set.intersection(*(set(p["provenance"]["source_refs"]) for p in device["spatial"]["placements"]))

		measured = curate_pinbot.photo_measurement(load(curate_pinbot.PHOTO_SEED_PATH))
		self.assertEqual(measured, load(curate_pinbot.SPATIAL_REPORT_PATH)["photo_measurement"])
		self.assertEqual([
			("device.right-visor-g-i.emitter.1", 0.527978, 0.036422), ("device.right-visor-g-i.emitter.2", 0.482297, 0.09849),
			("device.right-visor-g-i.emitter.3", 0.553344, 0.087973)], points(10))
		self.assertEqual([
			("device.left-visor-g-i.emitter.1", 0.380532, 0.036947), ("device.left-visor-g-i.emitter.2", 0.427447, 0.098503),
			("device.left-visor-g-i.emitter.3", 0.353524, 0.088739)], points(18))
		self.assertEqual([
			("device.energy-flashers.emitter", 0.896053, 0.327605), ("device.energy-flashers.emitter.2", 0.876083, 0.315853),
			("device.energy-flashers.emitter.3", 0.905088, 0.312919), ("device.energy-flashers.emitter.4", 0.879332, 0.300151)], points(30))
		self.assertEqual([
			("device.sun-flasher.emitter", 0.431349, 0.610817), ("device.sun-flasher.emitter.2", 0.470008, 0.606881),
			("device.sun-flasher.emitter.3", 0.441746, 0.592821), ("device.sun-flasher.emitter.4", 0.462643, 0.588304)], points(32))
		relay = points(12)
		self.assertEqual([f"device.playfield-g-i-relay.emitter.{n}" for n in range(1, 29)], [p[0] for p in relay])
		self.assertEqual([tuple(xy) for _, xy in curate_pinbot.GI_POSITIONS], [p[1:] for p in relay[:27]])
		self.assertEqual((0.881923, 0.02962), relay[27][1:])
		self.assertEqual({10: 3, 12: 28, 18: 3, 30: 4, 32: 4}, {a: self.solenoids[a]["physical"]["quantity"] for a in (10, 12, 18, 30, 32)})
		for device in (*(self.solenoids[a] for a in (10, 12, 18, 30, 32)), self.switches[40]):
			self.assertIn(curate_pinbot.PHOTO_SOURCE, refs(device), device["id"])
			self.assertIn(curate_pinbot.VPX_TABLE_SOURCE, refs(device), device["id"])
		self.assertEqual("Light17", measured["gi_bulb_hidden"])

	def test_photograph_excerpt_states_the_measured_figures(self) -> None:
		measured = curate_pinbot.photo_measurement(load(curate_pinbot.PHOTO_SEED_PATH))
		excerpt = (EXCERPTS / "playfield-photographs.md").read_text(encoding="utf-8")
		figures = [measured[key] for key in (
			"scan_fit_max", "board_edge_max", "gi_hole_offset_max", "gi_bulb_offset_max", "jet_bulb_offset_max", "visor_turn_from_below",
			"ramp_fit_max", "ramp_switch_offset", "flasher_fit_max")]
		figures += [*measured["corner_gi_bulb_offsets"].values(), *measured["visor_bulb_offsets"].values(), *measured["eye_saucer_offsets"].values()]
		figures += [*measured["visor_turn_expected"].values(), *measured["flasher_opening_offsets"].values(), max(measured["flasher_second_offsets"]["32"].values())]
		for figure in figures:
			self.assertRegex(excerpt, rf"(?<![\d.]){re.escape(str(figure))}(?!\d)")
		self.assertIn(curate_pinbot.PHOTO_MANIFEST_SHA256, excerpt)
		for name, view in load(curate_pinbot.PHOTO_SEED_PATH).items():
			if isinstance(view, dict):
				self.assertIn(view["sha256"], excerpt, name)

	def test_photograph_readings_that_do_not_fit_are_refused(self) -> None:
		seed = load(curate_pinbot.PHOTO_SEED_PATH)

		def shift(*path, dx: float = 0, dy: float = 0):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path[:-1]:
					place = place[key]
				value = place[path[-1]]
				if len(value) == 4:
					place[path[-1]] = [value[0] + dx, value[1] + dx, value[2] + dy, value[3] + dy]
				else:
					place[path[-1]] = [value[0] + dx, value[1] + dy]
			return mutate

		def drop(*path):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path[:-1]:
					place = place[key]
				place.pop(path[-1])
			return mutate

		def put(*path):
			*where, value = path
			def mutate(broken: dict) -> None:
				place = broken
				for key in where[:-1]:
					place = place[key]
				place[where[-1]] = value
			return mutate

		def swap(*path, first: str, second: str):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path:
					place = place[key]
				place[first], place[second] = place[second], place[first]
			return mutate

		cases = (
			(drop("scan", "guide_posts", "centre"), "are not all read"),
			(drop("scan", "board_edge", "left notch"), "are not all read"),
			(shift("scan", "insert_boxes", "15", dx=40), "bare playfield does not fit"),
			(shift("scan", "board_edge", "left notch", dx=-40), "edge is off the table's"),
			(shift("scan", "corner_gi_hole", dx=400), "outside the features that hold the scan"),
			(shift("scan", "gi_holes", 0, dx=60), "no lamp hole under"),
			(lambda broken: broken["scan"]["gi_holes"].append([1000, 2000]), "a lamp hole has no table light"),
			(shift("populated", "insert_boxes", "15", dx=40), "populated playfield does not fit"),
			(shift("populated", "gi_bulbs", 0, dx=60), "no table light of its own"),
			(shift("populated", "jet_bulbs", 0, dx=100), "no table light of its own"),
			(lambda broken: broken["populated_2"]["gi_bulbs"].append(list(broken["populated_2"]["gi_bulbs"][0])), "no table light of its own"),
			(lambda broken: (broken["populated"]["gi_bulbs"].clear(), broken["populated_2"]["gi_bulbs"].clear()), "are not the table's"),
			(shift("populated_2", "corner_gi_bulb", dx=40), "corner bulb is not over its hole"),
			(drop("scan", "visor_holes", "left", "front"), "two holes are not both read"),
			(shift("scan", "eye_saucers", "left", dx=30), "eye saucer is not at the table's kicker"),
			(shift("populated", "visor_rear_bulbs", "left", dx=20), "rear visor bulb is not over its hole"),
			(lambda broken: broken["visor"].update(flat_sockets=[[1600 - x, y] for x, y in broken["visor"]["flat_sockets"]], eye_opening=[1600 - broken["visor"]["eye_opening"][0], broken["visor"]["eye_opening"][1]]), "are not the left side's"),
			(drop("ramp", "flasher_domes", "31 rear"), "flasher domes are not all read"),
			(shift("ramp", "ramp_screws", "flange, front", dx=60), "view of the ramp does not fit"),
			(put("ramp", "switch_slot", [[0, 0], [5, 5], [9, 9]]), "ramp switch lies outside"),
			(shift("ramp", "switch_slot", 1, dx=-60, dy=20), "ramp switch is not at the table's trigger"),
			(shift("flashers", "insert_openings", "22", dx=20), "flash lamps from below does not fit"),
			(shift("flashers", "gi_socket", dx=30), "flash lamps from below does not fit"),
			(shift("flashers", "rear_right_corner", dx=30), "flash lamps from below does not fit"),
			(shift("flashers_2", "lamp_sockets", "24", dx=40), "second machine from below does not fit"),
			(drop("flashers", "sockets", "30", "rear"), "30's four sockets are not all read"),
			(shift("flashers", "openings", "30", "centre", dx=12), "30's opening is not at the table's light"),
			(shift("flashers", "openings", "32", "centre", dx=20), "32's opening is not at the table's light"),
			(shift("flashers", "sockets", "30", "right", "mouth", dx=60), "is outside its opening"),
			(drop("flashers_2", "sockets", "32", "rear left"), "four Sun sockets are not all read"),
			(swap("flashers_2", "sockets", "32", first="rear left", second="front left"), "arranged differently"),
			(shift("flashers_2", "sockets", "32", "front right", dx=40), "arranged differently"),
		)
		for number, (mutate, message) in enumerate(cases):
			with self.subTest(number=number, message=message):
				broken = copy.deepcopy(seed)
				mutate(broken)
				with self.assertRaisesRegex(RuntimeError, message):
					curate_pinbot.photo_measurement(broken)

		first, second, *rest = curate_pinbot.GI_POSITIONS
		with mock.patch.object(curate_pinbot, "GI_POSITIONS", [first, (second[0], first[1]), *rest]), self.assertRaisesRegex(RuntimeError, "share a lamp hole"):
			curate_pinbot.photo_measurement(seed)
		with mock.patch.dict(curate_pinbot.PHOTO_LIMITS, {"bulb": 0.2}), self.assertRaisesRegex(RuntimeError, "one the table already has"):
			curate_pinbot.photo_measurement(seed)
		# The Energy opening and its bulbs moved together past the board's features on the right.
		broken = copy.deepcopy(seed)
		energy = broken["flashers"]["openings"]["30"]["centre"]
		for place in (energy, *(socket["mouth"] for socket in broken["flashers"]["sockets"]["30"].values())):
			place[0] += 60
		with mock.patch.dict(curate_pinbot.PHOTO_LIMITS, {"flasher_opening": 1}), self.assertRaisesRegex(RuntimeError, "outside the features that hold its photograph"):
			curate_pinbot.photo_measurement(broken)
		# A lane-guide lamp hole 10 pixels to the side still lies near its table light, but off the line of the posts.
		lane = next(iter(curate_pinbot.GUIDE_LIGHTS))
		posts = [seed["scan"]["guide_posts"][post] for post in curate_pinbot.GUIDE_LIGHTS[lane]]
		number = min(range(len(seed["scan"]["gi_holes"])), key=lambda n: sum(math.dist(seed["scan"]["gi_holes"][n], post) for post in posts))
		broken = copy.deepcopy(seed)
		broken["scan"]["gi_holes"][number][0] += 10
		with self.assertRaisesRegex(RuntimeError, "not between its guide's posts"):
			curate_pinbot.photo_measurement(broken)

	def test_misprinted_parts_list_row_asserts_no_part_number(self) -> None:
		self.assertNotIn("part_number", self.switches[33]["physical"])
		self.assertIn("Visor Target top,yellow)", self.switches[33]["physical"]["notes"])
		for address in range(34, 38):
			self.assertEqual("A-11317-3", self.switches[address]["physical"]["part_number"])

	def test_country_jumper_is_w7(self) -> None:
		notes = next(i for i in self.definition["inputs"] if i["binding"]["group"] == "pinmame.input.dip")["physical"]["notes"]
		self.assertIn("W7", notes)
		self.assertNotIn("W8", notes)

	def test_manual_sources_carry_acquisition_provenance(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		archive, ipdb = sources[curate_pinbot.MANUAL_SOURCE], sources[curate_pinbot.IPDB_MANUAL_SOURCE]
		for source in (archive, ipdb):
			self.assertRegex(source["acquired_at"], r"^2026-10-09T\d\d:\d\d:\d\dZ$")
			self.assertTrue(source["sha256"] and source["original_filename"] and source["source_id"])
		self.assertIn("https://archive.org/details/PinBotInstructionManualSchematics600dpi", archive["locator"])
		self.assertIn("https://archive.org/download/PinBotInstructionManualSchematics600dpi/", archive["locator"])
		self.assertIn("mhkohne@kohne.org", archive["locator"])
		self.assertIn("https://www.ipdb.org/machine.cgi?id=1796", ipdb["locator"])
		self.assertIn("https://www.ipdb.org/files/1796/Williams_1986_Pin_bot_Manual.pdf", ipdb["locator"])
		self.assertEqual(curate_pinbot.EXTRACTION_MANIFEST_SHA256, sources[curate_pinbot.VPX_EXTRACTION_SOURCE]["sha256"])

	def test_extraction_verifier_refuses_a_refreshed_manifest(self) -> None:
		import tempfile

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			extraction = root / curate_pinbot.EXTRACTION_RELATIVE_PATH
			extraction.mkdir(parents=True)
			(extraction / "script.vbs").write_bytes(b"altered\n")
			curate_pinbot.write_extraction_manifest(root)
			with self.assertRaisesRegex(RuntimeError, "not the pinned one"):
				curate_pinbot.verify_extraction_manifest(root)

	def test_excerpt_digests_match(self) -> None:
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				path = ROOT / excerpt["path"]
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {d["id"] for d in catalog["drivers"] if not d["id"].startswith("pb_") and len(d["id"]) >= 5 and "_" in d["id"]}
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		texts += [path.read_text(encoding="utf-8") for path in EXCERPTS.glob("*.md")]
		for text in texts:
			words = set(re.findall(r"\b[a-z0-9]+_[a-z0-9_]+\b", text))
			self.assertEqual(set(), words & foreign)


class PinbotRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import pinbot_runtime_evidence
		from pinmame_game_defs.jsonio import canonical_bytes

		review_root = pinbot_runtime_evidence.working_root()
		if not (review_root / pinbot_runtime_evidence.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Pin-Bot runs are not present under this review-artifacts root")
		_, evidence, _ = pinbot_runtime_evidence.build(review_root)
		self.assertEqual(canonical_bytes(evidence), RUNTIME_PATH.read_bytes())

	def test_retained_extraction_matches_its_manifest(self) -> None:
		root = curate_pinbot.configured_vpx_sources_root(required=False)
		if root is None:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		if not (root / curate_pinbot.EXTRACTION_RELATIVE_PATH).is_dir():
			self.skipTest("retained Pin-Bot extraction is not present under this root")
		curate_pinbot.verify_extraction_manifest(root)
		curate_pinbot.verify_guide_posts(root)

	def test_retained_photographs_match_their_manifest(self) -> None:
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		if not (Path(review) / curate_pinbot.PHOTO_DIRECTORY).is_dir():
			self.skipTest("retained Pin-Bot photographs are not present under this root")
		curate_pinbot.verify_photographs(Path(review))
		with mock.patch.object(curate_pinbot, "PHOTO_MANIFEST_SHA256", ""), self.assertRaisesRegex(RuntimeError, "photographs changed"):
			curate_pinbot.verify_photographs(Path(review))
		broken = load(curate_pinbot.PHOTO_SEED_PATH)
		broken["scan"]["sha256"] = ""
		with mock.patch.object(curate_pinbot, "load_json", return_value=broken), self.assertRaisesRegex(RuntimeError, "differs from its seed: scan"):
			curate_pinbot.verify_photographs(Path(review))

	def test_callout_renders_and_reads_are_unchanged(self) -> None:
		manuals = os.environ.get("PINMAME_MANUALS_ROOT")
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not manuals and not review:
			self.skipTest("no evidence roots configured")
		checked = drawing_callouts.verify_retained(
			load(CALLOUT_SEED), ROOT, Path(manuals) if manuals else None, Path(review) if review else None
		)
		self.assertGreater(checked, 0)


if __name__ == "__main__":
	unittest.main()

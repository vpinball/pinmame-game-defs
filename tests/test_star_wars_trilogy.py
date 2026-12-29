from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import aimed_lamps  # noqa: E402
import curate_star_wars_trilogy as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import photo_cameras as cameras  # noqa: E402
import playfield_register as register  # noqa: E402
import star_wars_trilogy_runtime_evidence as evidence_tool  # noqa: E402
import star_wars_trilogy_spatial as spatial  # noqa: E402
import star_wars_trilogy_spatial_seed as seed_tool  # noqa: E402

MACHINE_ID = "sega.star-wars-trilogy.1997"
DEFINITION_PATH = ROOT / "machines/partial/sega/star-wars-trilogy-1997.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/sega/star-wars-trilogy-1997.json"
SEED_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997-spatial.json"
CALLOUT_SEED_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997-callouts.json"
EVIDENCE_403 = "evidence/runtime/whitestar/star-wars-trilogy-swtril43-service-tests-and-gameplay.json"
EVIDENCE_401 = "evidence/runtime/whitestar/star-wars-trilogy-swtril41-gameplay.json"
GAMEPLAY = ((EVIDENCE_403, "swtril43-gameplay"), (EVIDENCE_401, "swtril41-gameplay"))
EXCERPT_DIRECTORY = ROOT / "evidence/excerpts" / MACHINE_ID
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"

DRIVER_IDS = {"swtril30", "swtril41", "swtril43"}
NOT_USED_SWITCHES = {1, 8, 9, 10, 11, 25, 26, 27, 33, 41, 42, 48, 63, 64}
NOT_USED_LAMPS = {1, 2, 14, 15, 16}
FLASHER_QUANTITY = {27: 2, 28: 1, 29: 1, 30: 4, 31: 1, 32: 4}
# The devices that the photo register, the cameras and the assembly plan place; every other one keeps a table object that its callout confirms.
MEASURED = {
	"input.switch": {12, 13, 14, 15, 21, 34, 35, 36, 37, 43, 46, 49, 50, 51, 52, 59, 62, 81, 83},
	"output.solenoid": {*range(1, 8), 9, 10, 11, 12, 13, 14, 17, 18, 20, 21, 22, 23, 25, 26, 46, 48},
	"output.lamp": {*range(49, 57), 59, 63, 64},
	"output.gi": {0},
}
# Sockets 1-14 and 17 on count up from the rear; 16 was a table light without a socket.
GI_PLACEMENTS = set(range(1, 36)) - {16}
SPOTLIGHTS = {15, 18, 35}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def steps(relative: str, run: str) -> dict[str, dict]:
	observations = load(ROOT / relative)["runtime"]["observations"]["named_action_observations"]
	return {item["label"].split(": ", 1)[1].split(";")[0]: item for item in observations if item["label"].startswith(f"{run} step ")}


class StarWarsTrilogyTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.devices = cls.definition["inputs"] + cls.definition["outputs"]
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.devices}

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def test_identity_drivers_and_the_gate(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, 4054, "GrybN-MLl5X", 1997, "56"), (machine["id"], machine["ipdb_id"], machine["opdb_id"], machine["year"], machine["model_number"]))
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS, set(drivers))
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in drivers.values()})
		self.assertEqual(("swtril43", "swtril43"), (drivers["swtril41"]["clone_of"], drivers["swtril30"]["clone_of"]))
		self.assertNotIn("clone_of", drivers["swtril43"])
		self.assertIn("was not run", drivers["swtril30"]["variant_notes"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(AUTHOR_READY_PATH.exists())
		catalog = load(ROOT / "catalog/pinmame.json")
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == MACHINE_ID})

	def test_every_public_address_is_declared_exactly_once(self) -> None:
		expected = {
			"pinmame.input.switch": set(range(-3, 1)) | set(range(1, 65)) | set(range(81, 89)), "pinmame.input.dip": set(range(1, 9)),
			"pinmame.output.solenoid": set(range(1, 51)), "pinmame.output.lamp": set(range(1, 81)), "pinmame.output.gi": {0},
		}
		for group, addresses in expected.items():
			self.assertEqual(sorted(addresses), sorted(item["binding"]["device"] for item in self.devices if item["binding"]["group"] == group), group)
		self.assertEqual(sum(len(addresses) for addresses in expected.values()), len(self.devices))

	def test_unused_and_optional_cells_follow_the_grids(self) -> None:
		def having(group: str, addresses: range, availability: str) -> set[int]:
			return {address for address in addresses if self.device(group, address)["availability"] == availability}
		self.assertEqual(NOT_USED_SWITCHES, having("input.switch", range(1, 65), "unused"))
		self.assertEqual({2, 3, 7}, having("input.switch", range(1, 65), "optional"))
		self.assertEqual({85, 86, 87, 88}, having("input.switch", range(81, 89), "unused"))
		self.assertEqual(NOT_USED_LAMPS, having("output.lamp", range(1, 81), "unused"))
		self.assertEqual({8, 24}, having("output.solenoid", range(1, 51), "optional"))
		self.assertEqual({16, 19} | set(range(33, 45)) | {49, 50}, having("output.solenoid", range(1, 51), "unused"))

	def test_polarity_and_initial_state(self) -> None:
		for address in range(1, 65):
			self.assertFalse(self.device("input.switch", address)["normally_closed"], address)
		self.assertEqual({81, 83}, {address for address in (-3, -2, -1, 0, *range(81, 89)) if self.device("input.switch", address)["normally_closed"]})
		self.assertEqual({-3, 12, 13, 14, 15, 35, 36}, {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")})
		for address in (81, 83):
			self.assertIn("A host write is overwritten", self.device("input.switch", address)["physical"]["notes"], address)
		self.assertEqual({15}, {address for address in range(1, 65) if self.device("input.switch", address).get("physical", {}).get("switch_type") == "opto"})
		self.assertEqual({21, 22, 23, 24, 37, 46}, {address for address in range(1, 65) if self.device("input.switch", address).get("physical", {}).get("switch_type") == "reed"})

	def test_flipper_remap_and_output_kinds(self) -> None:
		self.assertEqual("device.q15-left-flipper", self.device("output.solenoid", 48)["id"])
		self.assertEqual("device.q16-right-flipper", self.device("output.solenoid", 46)["id"])
		for address in (15, 45, 47):
			self.assertEqual(("virtual", "used"), (self.device("output.solenoid", address)["kind"], self.device("output.solenoid", address)["availability"]), address)
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 33)}
		self.assertEqual(FLASHER_QUANTITY, {address: self.device("output.solenoid", address)["physical"]["quantity"] for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual({7, 17}, {address for address, kind in kinds.items() if kind == "magnet"})
		self.assertEqual({18}, {address for address, kind in kinds.items() if kind == "relay"})

	def test_wiring_cells_the_manual_contradicts_follow_the_rom(self) -> None:
		def wiring(address: int) -> tuple:
			item = self.device("output.solenoid", address)["wiring"]
			return item["driver_transistor"], item["control_wire"], item["control_connection"], item["power_wire"], item["power_connection"], item["nominal_voltage_v"]
		self.assertEqual(("Q1", "BRN-BLK", "J8-P1", "YEL-VIO", "J10-P4/5", 50), wiring(1))
		self.assertEqual(("Q4", "BRN-YEL", "J8-P5", "YEL-VIO", "J10-P4/5", 50), wiring(4))
		self.assertEqual(("Q7", "BRN-VIO", "J8-P8", "VIO-YEL", "J10-P3", 50), wiring(7))
		self.assertEqual(("Q25", "BLK-BRN", "J6-P1", "BRN", "J7-P1", 20), wiring(25))
		self.assertEqual("ORG-GRY", self.device("output.solenoid", 48)["wiring"]["control_wire"])
		self.assertEqual("ORG-VIO", self.device("output.solenoid", 46)["wiring"]["control_wire"])
		lamp = self.device("output.lamp", 10)
		self.assertEqual(("YEL-RED", "J13-P8", "RED-BLK", "J12-P2"), tuple(lamp["wiring"][key] for key in ("drive_wire", "drive_connection", "return_wire", "return_connection")))
		self.assertIn("printed page 96) draws it on YEL/BRN", lamp["physical"]["notes"])
		start = self.device("input.switch", 54)["wiring"]
		self.assertEqual(("GRN-VIO", "CN5-P8", "WHT-BLU", "CN7-P3"), tuple(start[key] for key in ("drive_wire", "drive_connection", "return_wire", "return_connection")))

	def test_excerpt_tables_agree_with_the_definition(self) -> None:
		def rows(name: str) -> dict[int, list[str]]:
			cells = [[cell.strip() for cell in line[1:-1].split("|")] for line in (EXCERPT_DIRECTORY / f"{name}.md").read_text(encoding="utf-8").splitlines() if line.startswith("| ")]
			return {int(row[0].lstrip("#")): row for row in cells if len(row) >= 6 and re.fullmatch(r"#?\d+", row[0])}
		switches, lamps, coils = rows("switch-matrix"), rows("lamp-matrix"), rows("coil-table")
		self.assertEqual(set(range(1, 65)), set(switches))
		self.assertEqual(NOT_USED_SWITCHES, {number for number, row in switches.items() if row[3] == "NOT USED"})
		self.assertEqual(set(range(1, 81)), set(lamps))
		self.assertEqual(NOT_USED_LAMPS, {number for number, row in lamps.items() if row[3] == "NOT USED"})
		self.assertEqual(set(range(1, 27)), set(coils))
		parts = {"#555 Bulb": "165-5002-00", "#44 Bulb": "165-5000-44", "RED LED": "165-5102-00", "GRN LED": "165-5101-00"}
		for number, row in lamps.items():
			if number not in NOT_USED_LAMPS:
				self.assertEqual(parts[row[4]], self.device("output.lamp", number)["physical"]["part_number"], number)

	def test_mechanisms_cover_the_load_and_fire_sequence(self) -> None:
		by_id = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		self.assertEqual(len(by_id), len(self.definition["mechanisms"]))
		ids = {item["id"] for item in self.devices}
		for mechanism in by_id.values():
			self.assertTrue(set(mechanism["actuators"] + mechanism["sensors"]) <= ids, mechanism["id"])
		self.assertIn("device.q7-ramp-magnet", by_id["mechanism.magna-diverter"]["actuators"])
		self.assertIn("device.q25-magnet-slide", by_id["mechanism.magna-diverter"]["actuators"])
		cannon = by_id["mechanism.x-wing-cannon"]
		self.assertEqual(["device.q18-x-wing-motor-relay", "device.q5-x-wing-cannon"], cannon["actuators"])
		self.assertEqual([2, 1, 0], [len(position["sensors"]) for position in cannon["positions"]])

	def test_table_defects_stay_out_of_the_conflicts(self) -> None:
		for address in (30, 31):
			self.assertIn("the crossing is a defect of the table", self.device("output.solenoid", address)["physical"]["notes"], address)
		self.assertIn("no handler for it", self.device("input.switch", 61)["physical"]["notes"])

	def test_every_excerpt_is_pinned_and_every_source_is_cited(self) -> None:
		cited = {ref for item in self.devices + self.definition["mechanisms"] + self.definition["displays"] for ref in item["provenance"]["source_refs"]}
		declared = {source["id"] for source in self.definition["sources"]}
		self.assertTrue(cited <= declared, cited - declared)
		paths = set()
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], sha256(ROOT / excerpt["path"]), excerpt["id"])
				paths.add(Path(excerpt["path"]).name)
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], sha256(ROOT / excerpt["image"]), excerpt["id"])
					paths.add(Path(excerpt["image"]).name)
		self.assertEqual({path.name for path in EXCERPT_DIRECTORY.iterdir()}, paths)

	def test_committed_text_names_no_other_machine(self) -> None:
		catalog = load(ROOT / "catalog/pinmame.json")
		# "pinball" is a driver ID too, and a path element of the photographs' page addresses.
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != MACHINE_ID and len(driver["id"]) >= 5} - {"pinball"}
		text = DEFINITION_PATH.read_text(encoding="utf-8") + (ROOT / "knowledge/sega/star-wars-trilogy-1997.md").read_text(encoding="utf-8")
		self.assertEqual(set(), set(re.findall(r"[a-z0-9_]{5,}", text)) & foreign)

	def test_every_used_playfield_device_is_placed(self) -> None:
		seed = load(SEED_PATH)
		self.assertEqual(curator.TABLE_SHA256, seed["table"]["sha256"])
		self.assertEqual([], [item["id"] for item in self.devices if "spatial" not in item])
		placements = [placement for item in self.devices for placement in item["spatial"].get("placements", [])]
		self.assertEqual(len(placements), len({placement["id"] for placement in placements}))
		for placement in placements:
			self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
		for address, quantity in FLASHER_QUANTITY.items():
			self.assertEqual(quantity, len(self.device("output.solenoid", address)["spatial"]["placements"]), address)
		gi = self.device("output.gi", 0)
		self.assertEqual({f"gi.relay.emitter.{index}" for index in GI_PLACEMENTS}, {placement["id"] for placement in gi["spatial"]["placements"]})
		self.assertEqual(len(GI_PLACEMENTS), gi["physical"]["quantity"])

	def test_every_placement_but_the_spotlights_is_confirmed_by_a_second_source(self) -> None:
		seed = load(CALLOUT_SEED_PATH)
		placements = {placement["id"]: placement for item in self.devices for placement in item["spatial"].get("placements", [])}
		self.assertEqual({f"gi.relay.emitter.{index}" for index in SPOTLIGHTS}, {name for name, placement in placements.items() if placement["provenance"]["status"] != "validated"})
		settled = spatial.settled(ROOT)
		devices = {self.device(group, address)["id"] for group, addresses in MEASURED.items() for address in addresses}
		self.assertEqual(devices, {spatial.split(name)[0] for name in settled})
		for name, row in settled.items():
			self.assertEqual((row["x"], row["y"]), (placements[name]["x"], placements[name]["y"]), name)
			self.assertNotIn(curator.VPX_TABLE_SOURCE, placements[name]["provenance"]["source_refs"], name)
		# Everything the seeds do not place is a table object, and its own callout agrees with it.
		decisions = drawing_callouts.evaluate(seed, {name: (placement["x"], placement["y"]) for name, placement in placements.items()}, seed["limit"])["placements"]
		for name in set(placements) - set(settled):
			self.assertTrue(decisions[name]["agrees"], name)
			self.assertIn(curator.CALLOUT_SOURCE, placements[name]["provenance"]["source_refs"], name)
		self.assertEqual({}, seed["measurements"])
		self.assertEqual({f"switch.{number}-" for number in (43, 49, 50, 51, 52)}, {re.match(r"switch\.\d+-", name).group() for name in seed["excluded_checks"]})

	def test_the_evidence_kinds_behind_the_measured_placements(self) -> None:
		rows, results = spatial._resolve(ROOT)
		self.assertTrue(all(row["measurement"]["enclosed"] for row in rows.values() if "measurement" in row))
		self.assertEqual({f"gi.relay.emitter.{index}" for index in SPOTLIGHTS}, {name for name, row in rows.items() if name.startswith("gi.") and "cameras" in row})
		self.assertEqual({"device.q7-ramp-magnet.effect", "device.q25-magnet-slide.effect"}, {name for name, row in rows.items() if "plan" in row})
		# The pages of the manual share one drawing, so what they alone would place needs an underside or an assembly drawing over photographed parts.
		pages = lambda row: [row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"])]
		drawn = {name for name, row in rows.items() if "measurement" in row and all(page.startswith("pdf") for page in pages(row)) and "plan" not in row}
		self.assertEqual({12, 13, 14, 21, 35, 36, 37, 46}, {int(name.split(".")[1].split("-")[0]) for name in drawn if name.startswith("switch.")})
		self.assertEqual({"device.q6-bottom-vuk.effect"}, {name for name in drawn if not name.startswith("switch.")})
		for name in drawn:
			self.assertTrue("below" in rows[name] or "drawing" in rows[name], name)
			self.assertIn(spatial.PHOTOS, spatial.references(rows[name]), name)
		for side, addresses in (("left", range(49, 53)), ("right", range(53, 57))):
			points = set()
			for address in addresses:
				device = self.device("output.lamp", address)
				(placement,) = device["spatial"]["placements"]
				points.add((placement["x"], placement["y"]))
				self.assertIn(f"the foot of the {side} board", device["physical"]["notes"])
				self.assertNotIn("this LED was located", device["physical"]["notes"])
			foot = results["cameras"]["parts"][f"{side} LED board base"]
			self.assertEqual({(foot["x"], foot["y"])}, points, side)
		for address in (3, 20, 21, 22, 23):
			self.assertIn("projection", self.device("output.solenoid", address)["physical"]["notes"], address)
		for address in (49, 50, 51, 52, 81, 83):
			self.assertIn("project", self.device("input.switch", address)["physical"]["notes"], address)

	def test_the_leds_of_a_board_stand_in_an_even_row(self) -> None:
		photos = spatial.read_seeds(ROOT)["cameras"]["photos"]
		rows = 0
		for name, photo in photos.items():
			for side in ("left", "right"):
				reads = [photo["reads"].get(f"{side} LED {number} from the top") for number in range(1, 5)]
				for before, middle, after in zip(reads, reads[1:], reads[2:]):
					if before and middle and after:
						rows += 1
						for axis in (0, 1):
							self.assertAlmostEqual((before[axis] + after[axis]) / 2, middle[axis], delta=8, msg=f"{name}, {side}")
		self.assertEqual(8, rows)

	def test_the_photographs_do_not_settle_the_single_leds(self) -> None:
		seeds = spatial.read_seeds(ROOT)
		views = seeds["cameras"]
		self.assertEqual({"left LED board base", "right LED board base"}, {name for name in views["parts"] if "LED" in name})
		name = "left LED 2 from the top"
		reads = {key: name for key, photo in views["photos"].items() if name in photo["reads"]}
		self.assertEqual(3, len(reads))
		views["parts"] = {name: {"object": "drawn board left", "reads": reads}}
		with self.assertRaisesRegex(ValueError, "left LED 2 from the top: 0.044 from drawn board left"):
			cameras.evaluate(views, spatial.object_points(seeds))

	def test_the_feet_of_the_boards_hold_over_every_lens_and_both_readers_reads(self) -> None:
		found = spatial._resolve(ROOT)[1]["boards"]["parts"]
		self.assertEqual({"left LED board base": (0.026, 0.055), "right LED board base": (0.017, 0.023)}, {name: (item["mixed"], item["worst"]) for name, item in found.items()})
		text = (ROOT / "reports/spatial/sega/star-wars-trilogy-1997.md").read_text(encoding="utf-8")
		self.assertIn("The left LED board then lies up to 0.026 from its end on the drawing", text)
		self.assertIn("up to 0.055 with all reads moved in the worst directions at once, which is beyond the limit", text)
		seeds = spatial.read_seeds(ROOT)
		seeds["cameras"]["limit"] = 0.025
		with self.assertRaisesRegex(ValueError, "left LED board base"):
			spatial.board_stability(seeds, spatial.object_points(seeds))

	def test_the_bracket_screws_do_not_settle_the_spotlights(self) -> None:
		seed = json.loads((ROOT / "tools/seeds/sega/star-wars-trilogy-1997-aimed-lamps.json").read_text(encoding="utf-8"))
		found = aimed_lamps.compare(seed)
		screw = found["mounts"]["1-foot"]
		self.assertEqual(0.032, aimed_lamps._play(seed, seed["mounts"]["1-foot"], screw["middle"])["apart"])
		self.assertEqual(0.033, found["mounts"]["2-foot"]["farthest_apart"])
		for name, mount in (("1", "1-foot"), ("2", "2-foot")):
			moved = copy.deepcopy(seed)
			moved["lamps"][name]["settled"] = mount
			with self.assertRaises(ValueError):
				aimed_lamps.compare(moved)

	def test_a_moved_reading_is_refused(self) -> None:
		seeds = spatial.read_seeds(ROOT)
		objects = spatial.object_points(seeds)
		moved = copy.deepcopy(seeds["register"])
		moved["pages"]["pdf-71"]["reads"][moved["positions"]["gi.relay.emitter.33"]["checks"][0]["read"]]["pixel"][0] += 40
		with self.assertRaisesRegex(ValueError, "gi.relay.emitter.33"):
			register.evaluate(moved, objects)
		moved = copy.deepcopy(seeds["cameras"])
		moved["photos"]["137859-6"]["reads"]["barrel left"][0] += 80
		with self.assertRaisesRegex(ValueError, "barrel left"):
			cameras.evaluate(moved, objects)
		rows, results = spatial._resolve(ROOT)
		places = {name: (row["x"], row["y"]) for name, row in rows.items()}
		moved = copy.deepcopy(seeds)
		moved["register"]["assembly_plan"]["barrels"].reverse()
		with self.assertRaisesRegex(ValueError, "assembly plan"):
			spatial.assembly_plan(moved, results["cameras"]["parts"], places)
		for part, photo in (("rubber bumper of the bottom VUK", "under-b"), ("first trough switch", "219463-10")):
			moved = copy.deepcopy(seeds)
			moved["below"]["photos"][photo]["reads"][part][0] += 90
			with self.subTest(part=part), self.assertRaisesRegex(ValueError, part):
				spatial.seen_below(moved, objects, copy.deepcopy(rows))
		for plan, read, placement in (("cannon", "reed switch", "switch.37"), ("cannon drive", "side switch", "switch.36"), ("trough", "right switch", "switch.14")):
			moved = copy.deepcopy(seeds)
			moved["below"]["plans"][plan]["reads"][read]["pixel"][0] += 160
			with self.subTest(plan=plan), self.assertRaisesRegex(ValueError, placement):
				spatial.seen_below(moved, objects, copy.deepcopy(rows))
		alone = {key: value for key, value in rows["switch.36-x-wing-enable.sensor"].items() if key != "drawing"}
		self.assertTrue(spatial.drawings_alone(alone))
		with tempfile.TemporaryDirectory() as directory, self.assertRaisesRegex(RuntimeError, "absent or changed"):
			spatial.read_seeds(Path(directory))

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check()

	def test_the_seed_builder_refuses_an_unpinned_extraction(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			extraction = Path(directory) / "extracted"
			(extraction / "gameitems").mkdir(parents=True)
			(extraction / "gameitems/Trigger.sw16.json").write_bytes(b"{}\n")
			with self.assertRaises(SystemExit):
				seed_tool.build(extraction, Path(directory) / "table.vpx")

	def test_scenarios_name_only_their_game_and_evidence_pins_its_runs(self) -> None:
		self.assertEqual({EVIDENCE_403, EVIDENCE_401}, set(evidence_tool.DOCUMENTS))
		for relative, (game, rom_sha256, runs) in evidence_tool.DOCUMENTS.items():
			document = load(ROOT / relative)
			self.assertEqual((LIBRARY_SHA256, rom_sha256), (document["runtime"]["emulator"]["sha256"], document["runtime"]["rom_archive_sha256"]), relative)
			self.assertEqual(curator.PINMAME_REVISION, document["source"]["revision"], relative)
			self.assertEqual(set(runs), {run["name"] for run in document["runtime"]["raw_runs"]}, relative)
			for run in document["runtime"]["raw_runs"]:
				scenario = ROOT / run["scenario_path"]
				self.assertEqual((run["scenario_sha256"], game), (sha256(scenario), load(scenario)["game"]), run["name"])
				self.assertNotIn(b"\r", scenario.read_bytes(), run["name"])

	def test_service_tests_reach_each_address_by_its_own_number(self) -> None:
		coils = steps(EVIDENCE_403, "swtril43-single-coil-test")
		for number in range(1, 33):
			fired = [item for label, item in coils.items() if label.endswith(f"coil step {number} fired")]
			self.assertEqual(1, len(fired), number)
			self.assertEqual({15: [47, 48], 16: [45, 46]}.get(number, [number]), fired[0]["active_solenoid_addresses"], number)
		lamps = [item["label"] for item in load(ROOT / EVIDENCE_403)["runtime"]["observations"]["named_action_observations"] if item["label"].startswith("swtril43-single-lamp-test")]
		for number in range(1, 81):
			(label,) = [label for label in lamps if f"lamp step {number} lit" in label]
			self.assertIn(str(number), label.split("lamps switched on during the step: ")[1].split(", "), number)

	def test_gameplay_steps_support_the_switch_to_coil_claims(self) -> None:
		expected = {
			"top turbo bumper (public 49) closed once": 9, "left turbo bumper (public 50) closed once": 10, "right turbo bumper (public 51) closed once": 11,
			"bottom turbo bumper (public 52) closed once": 14, "left slingshot (public 59) closed once": 12, "right slingshot (public 62) closed once": 13,
			"the ball reaches the bottom VUK (public 46) and stays": 6,
			"the ROM kicks the top VUK (public solenoid 4) with the ball still on 45 (no new input)": 4,
			"the ball drops into the X-Wing cannon: loaded reed (public 37) closes": 18,
			"Launch button (public 53) pressed with the enable switch 36 open": 5,
			"Launch button (public 53) pressed with the ball on the shooter lane": 2,
			"left flipper button (public 84) held 1.5 s": 48, "right flipper button (public 82) held 1.5 s": 46,
		}
		for relative, run in GAMEPLAY:
			observed = steps(relative, run)
			for label, address in expected.items():
				self.assertIn(address, observed[label]["active_solenoid_addresses"], (run, label))
			self.assertEqual([], observed["Launch button (public 53) pressed while the enable switch 36 is still closed"]["active_solenoid_addresses"], run)
			for label in ("the top VUK (public 45) empties", "big ramp enter left (public 22) closed once after the cannon shot"):
				self.assertTrue({7, 17, 25} <= set(observed[label]["active_solenoid_addresses"]), (run, label))
			for number in (17, 18, 19, 20):
				(item,) = [item for label, item in observed.items() if f"(public {number}) falls and stays down" in label]
				self.assertEqual([3, 26, 27], item["active_solenoid_addresses"], (run, number))
			quiet = {item["input_address"] for item in observed.values() if "closed once" in item["label"] and not item["active_solenoid_addresses"]}
			self.assertEqual(set(curator.GAMEPLAY_QUIET) | {21}, quiet, run)

	def test_only_the_root_driver_publishes_the_game_on_state(self) -> None:
		seen = {run: 15 in {address for item in steps(relative, run).values() for address in item["active_solenoid_addresses"]} for relative, run in GAMEPLAY}
		self.assertEqual({"swtril43-gameplay": True, "swtril41-gameplay": False}, seen)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_compact_evidence_matches_the_retained_runs(self) -> None:
		from pinmame_game_defs.jsonio import canonical_bytes

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		for relative, document in evidence_tool.build_all(root).items():
			self.assertEqual(canonical_bytes(document), (ROOT / relative).read_bytes(), relative)
		self.assertEqual(curator.VPM_SEGA_SHA256, sha256(root / "vpm-script-libs/sega.vbs"))
		self.assertEqual(curator.VPM_CORE_SHA256, sha256(root / "vpm-script-libs/core.vbs"))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_callout_readings_match_the_retained_artifacts(self) -> None:
		manuals = os.environ.get("PINMAME_MANUALS_ROOT")
		checked = drawing_callouts.verify_retained(load(CALLOUT_SEED_PATH), ROOT, Path(manuals) if manuals else None, Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]))
		self.assertGreater(checked, 0)

	def test_the_measurements_match_the_retained_pictures(self) -> None:
		roots = {name: Path(value) if (value := os.environ.get(variable)) else None for name, variable in (
			("vpx_sources", "PINMAME_VPX_SOURCES_ROOT"), ("review_artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"),
		)}
		if not any(roots.values()):
			self.skipTest("no retained evidence root is configured")
		spatial.verify_external(ROOT, **roots)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
	def test_the_retained_extraction_script_and_seed_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifest(root)
		table = root / curator.VPX_DIRECTORY / curator.TABLE_NAME
		self.assertEqual(curator.TABLE_SHA256, sha256(table))
		script = root / curator.EXTRACTION_RELATIVE_PATH / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, sha256(script))
		self.assertEqual(load(SEED_PATH), seed_tool.build(root / curator.EXTRACTION_RELATIVE_PATH, table))
		lines = script.read_bytes().decode("latin-1").replace("\r\n", "\n").split("\n")
		quoted = re.findall(r"^ *(\d+): (.*)$", (EXCERPT_DIRECTORY / "vpx-script-bindings.md").read_text(encoding="utf-8"), re.MULTILINE)
		self.assertGreater(len(quoted), 300)
		for number, text in quoted:
			self.assertEqual(lines[int(number) - 1].rstrip(), text, number)
		# The defects the notes state: the 3-bank handlers name objects the table lacks, and sw61 has no handler.
		names = {path.stem.split(".", 1)[1].casefold() for path in (root / curator.EXTRACTION_RELATIVE_PATH / "gameitems").glob("*.json")}
		self.assertFalse({"sw38", "sw39", "sw40"} & names)
		self.assertIn("sw61", names)
		self.assertIsNone(re.search(r"^\s*Sub\s+sw61_", "\n".join(lines), re.IGNORECASE | re.MULTILINE))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_and_identity_page_match_their_pins(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine" / MACHINE_ID / "ipdb-4054"
		self.assertEqual(curator.MANUAL_SHA256, sha256(root / curator.MANUAL_NAME))
		self.assertEqual(curator.IPDB_PAGE_SHA256, sha256(root / "ipdb-machine-4054.html"))


if __name__ == "__main__":
	unittest.main()

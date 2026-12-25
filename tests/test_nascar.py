from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_nascar as curator  # noqa: E402
import nascar_register as register  # noqa: E402
import nascar_runtime_evidence as evidence_tool  # noqa: E402
import nascar_spatial_seed as seed_tool  # noqa: E402
import wiring_drawing as wiring  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "stern" / "nascar-2005.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "stern" / "nascar-2005.json"
SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "nascar-2005-spatial.json"
CALLOUT_SEED_PATH = ROOT / "tools" / "seeds" / "stern" / "nascar-2005-callouts.json"
EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "whitestar" / "nascar-service-tests-and-gameplay.json"
EVIDENCE_NAS301_PATH = ROOT / "evidence" / "runtime" / "whitestar" / "nascar-nas301-lower-magnets.json"
EVIDENCE_NAS400_PATH = ROOT / "evidence" / "runtime" / "whitestar" / "nascar-nas400-lower-magnets.json"
EXCERPT_DIRECTORY = ROOT / "evidence" / "excerpts" / "stern.nascar.2005"

DRIVER_IDS = {
	"nascar", "nascarl",
	"nas400", "nas400l",
	"nas352", "nas352l",
	"nas350", "nas350l",
	"nas340", "nas340l",
	"nas301", "nas301l",
}
NOT_USED_SWITCHES = {9, 10, 22, 31, 41, 46, 63, 64}
OPTIONAL_SWITCHES = {1, 2, 3, 7, 8, 53, 55}
OPTO_SWITCHES = {14, 15, 20, 21, 32, 34, 35, 37, 47, 48}
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "3b54fcbeacbb01cc2ea80ed1113da709dc56b761f808c27c0214f9c84c06614f"


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class NascarTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.definition["inputs"] + cls.definition["outputs"]}

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def test_identity_drivers_and_the_honest_gate(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("stern.nascar.2005", "I-0086", 5093, "G5YWX-MQ4VW", 2005), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertTrue(all(driver["physical_compatibility"] == "identical" for driver in self.definition["drivers"]))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertFalse(AUTHOR_READY_PATH.exists())
		self.assertEqual([], self.definition["conflicts"])
		catalog = load(ROOT / "catalog/pinmame.json")
		claimed = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == "stern.nascar.2005"}
		self.assertEqual(DRIVER_IDS, claimed)

	def test_every_public_address_is_declared_exactly_once(self) -> None:
		def addresses(group: str) -> set[int]:
			return {item["binding"]["device"] for item in self.definition["inputs"] + self.definition["outputs"] if item["binding"]["group"] == group}
		self.assertEqual(set(range(-3, 1)) | set(range(1, 65)) | set(range(81, 89)), addresses("pinmame.input.switch"))
		self.assertEqual(set(range(1, 9)), addresses("pinmame.input.dip"))
		self.assertEqual(set(range(1, 51)), addresses("pinmame.output.solenoid"))
		self.assertEqual(set(range(1, 81)), addresses("pinmame.output.lamp"))
		self.assertEqual({0}, addresses("pinmame.output.gi"))
		keys = [(item["binding"]["group"], item["binding"]["device"]) for item in self.definition["inputs"] + self.definition["outputs"]]
		self.assertEqual(len(keys), len(set(keys)))

	def test_unused_and_optional_cells_follow_the_grids(self) -> None:
		unused = {address for address in range(1, 65) if self.device("input.switch", address)["availability"] == "unused"}
		self.assertEqual(NOT_USED_SWITCHES, unused)
		optional = {address for address in range(1, 65) if self.device("input.switch", address)["availability"] == "optional"}
		self.assertEqual(OPTIONAL_SWITCHES, optional)
		self.assertEqual(set(), {address for address in range(1, 81) if self.device("output.lamp", address)["availability"] == "unused"})
		self.assertEqual("optional", self.device("output.lamp", 79)["availability"])
		self.assertEqual({24, 33, 34, 35}, {address for address in range(1, 51) if self.device("output.solenoid", address)["availability"] == "optional"})
		self.assertEqual("unused", self.device("input.switch", 88)["availability"])

	def test_polarity_initial_active_and_multi_contact_switches(self) -> None:
		for address in range(1, 65):
			self.assertFalse(self.device("input.switch", address)["normally_closed"], address)
		self.assertTrue(self.device("input.switch", 81)["normally_closed"])
		self.assertTrue(self.device("input.switch", 83)["normally_closed"])
		for address in (82, 84, -3, -2, -1, 0):
			self.assertFalse(self.device("input.switch", address)["normally_closed"], address)
		self.assertEqual({11, 12, 13, 14, 39}, {address for address in range(1, 65) if self.device("input.switch", address).get("initial_active")})
		self.assertTrue(self.device("input.switch", -3)["initial_active"])
		self.assertEqual(OPTO_SWITCHES, {address for address in range(1, 65) if self.device("input.switch", address).get("physical", {}).get("switch_type") == "opto"})
		for address in (36, 59, 62):
			self.assertEqual(2, self.device("input.switch", address)["physical"]["quantity"], address)
		# Physical N.C. EOS contacts vs. PinMAME core_updateSw FLIP_EOS synthesis (core.h FLIP_SOL includes FLIP_EOS).
		for address in (81, 83):
			notes = self.device("input.switch", address)["physical"]["notes"]
			self.assertIn("FLIP_EOS(x)", notes, address)
			self.assertIn("core_updateSw", notes, address)
			self.assertIn("CORE_FLIPSTROKETIME", notes, address)
			self.assertNotIn("without FLIP_EOS", notes, address)
			self.assertNotIn("no FLIP_EOS", notes, address)
			self.assertNotIn("public 1 is a closed contact", notes, address)
		for address in (82, 84):
			notes = self.device("input.switch", address)["physical"]["notes"]
			self.assertIn("FLIP_SOL(FLIP_L)", notes, address)
			self.assertNotIn("copied into lower-flipper outputs", notes, address)

	def test_flipper_remap_flashers_and_crossed_magnets(self) -> None:
		left = self.device("output.solenoid", 48)
		right = self.device("output.solenoid", 46)
		self.assertEqual(("device.q15-left-flipper", "coil"), (left["id"], left["kind"]))
		self.assertEqual(("device.q16-right-flipper", "coil"), (right["id"], right["kind"]))
		for address in (15, 45, 47):
			self.assertEqual(("virtual", "used"), (self.device("output.solenoid", address)["kind"], self.device("output.solenoid", address)["availability"]), address)
		self.assertEqual("virtual.45-right-flipper-drive-state", self.device("output.solenoid", 45)["id"])
		self.assertEqual("virtual.47-left-flipper-drive-state", self.device("output.solenoid", 47)["id"])
		for address in (45, 46, 47, 48):
			self.assertNotIn("power-phase", self.device("output.solenoid", address)["physical"]["notes"].casefold(), address)
		for address in (16, 36, *range(37, 45), 49, 50):
			self.assertEqual(("virtual", "unused"), (self.device("output.solenoid", address)["kind"], self.device("output.solenoid", address)["availability"]), address)
		self.assertEqual("motor", self.device("output.solenoid", 4)["kind"])
		flashers = {address for address in range(1, 33) if self.device("output.solenoid", address)["kind"] == "flasher"}
		self.assertEqual({19, 30, 31, 32}, flashers)
		magnets = {address for address in range(1, 33) if self.device("output.solenoid", address)["kind"] == "magnet"}
		self.assertEqual({20, 25, 26}, magnets)
		# Lower accelerator magnets follow the ROM firing contract and the production harness, against the manual.
		mag_right = self.device("output.solenoid", 25)
		mag_left = self.device("output.solenoid", 26)
		self.assertEqual(("device.q25-lower-accelerator-magnet-right", "validated"), (mag_right["id"], mag_right["provenance"]["status"]))
		self.assertEqual(("device.q26-lower-accelerator-magnet-left", "validated"), (mag_left["id"], mag_left["provenance"]["status"]))
		self.assertEqual(["ORG-BRN", "ORG-RED"], [magnet["wiring"]["control_wire"].split("~")[0] for magnet in (mag_right, mag_left)])
		for magnet in (mag_right, mag_left):
			self.assertIn("forum.pinside.nascar-lower-magnet-wires", magnet["provenance"]["source_refs"])
		self.assertLess(mag_left["spatial"]["placements"][0]["x"], mag_right["spatial"]["placements"][0]["x"])

	def test_lamps_gi_and_wiring_follow_printed_tables(self) -> None:
		self.assertEqual(2, self.device("output.lamp", 8)["physical"]["quantity"])
		self.assertEqual(2, self.device("output.lamp", 60)["physical"]["quantity"])
		for addr in (7, 15, 23):
			self.assertEqual("112-5024-08", self.device("output.lamp", addr)["physical"]["part_number"], addr)
		self.assertEqual("165-5053-06", self.device("output.lamp", 32)["physical"]["part_number"])
		gi = self.device("output.gi", 0)
		self.assertEqual(33, gi["physical"]["quantity"])
		places = gi["spatial"]["placements"]
		# 21 sockets of the playfield and ten bulbs of the back panel; the other two light the coin door. Number 7 stood for a table light without a socket.
		self.assertEqual([f"gi.relay.emitter.{number}" for number in range(1, 33) if number != 7], [place["id"] for place in places])
		self.assertEqual(10, sum(place["y"] == 0 for place in places))
		trough = self.device("output.solenoid", 1)["wiring"]
		self.assertEqual(("Q1", "BRN-BLK", "J8-P1", "YEL-VIO", "J10-P4/5", 50), (trough["driver_transistor"], trough["control_wire"], trough["control_connection"], trough["power_wire"], trough["power_connection"], trough["nominal_voltage_v"]))
		switch = self.device("input.switch", 54)["wiring"]
		self.assertEqual(("GRN-VIO", "CN5-P8", "WHT-BLU", "CN7-P3"), (switch["drive_wire"], switch["drive_connection"], switch["return_wire"], switch["return_connection"]))
		lamp = self.device("output.lamp", 80)["wiring"]
		self.assertEqual(("YEL-GRY", "J13-P1", "RED", "J12-P11"), (lamp["drive_wire"], lamp["drive_connection"], lamp["return_wire"], lamp["return_connection"]))

	def test_mechanisms_reference_declared_devices(self) -> None:
		ids = {item["id"] for item in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertTrue(set(mechanism["actuators"] + mechanism["sensors"]) <= ids, mechanism["id"])
		by_id = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		self.assertTrue({
			"mechanism.trough-and-under-trough",
			"mechanism.race-track-accelerators",
			"mechanism.car-target-garage",
			"mechanism.truck-motor-and-ramps",
			"mechanism.pit-lock",
			"mechanism.midway-eject-and-sign",
			"mechanism.drop-targets",
			"mechanism.captive-newton-ball",
		} <= set(by_id))
		self.assertEqual("validated", by_id["mechanism.race-track-accelerators"]["provenance"]["status"])
		captive = by_id["mechanism.captive-newton-ball"]
		self.assertEqual(([], ["switch.38-captive-ball-standup"]), (captive["actuators"], captive["sensors"]))
		self.assertNotIn("assembly_part_number", captive)
		self.assertNotIn("assembly_part_number", by_id["mechanism.track-exit-diverters"])

	def test_every_excerpt_is_pinned_and_every_source_is_cited(self) -> None:
		cited = set()
		for item in self.definition["inputs"] + self.definition["outputs"] + self.definition["mechanisms"] + self.definition["displays"]:
			cited.update(item["provenance"]["source_refs"])
		for conflict in self.definition["conflicts"]:
			cited.update(conflict["source_refs"])
		declared = {source["id"]: source for source in self.definition["sources"]}
		self.assertTrue(cited <= set(declared), cited - set(declared))
		for src_id, rel in (
			(curator.RUNTIME_SOURCE, curator.RUNTIME_EVIDENCE_PATH),
			(curator.RUNTIME_NAS301_SOURCE, curator.RUNTIME_NAS301_PATH),
			(curator.RUNTIME_NAS400_SOURCE, curator.RUNTIME_NAS400_PATH),
		):
			self.assertEqual(sha256(ROOT / rel), declared[src_id]["sha256"], src_id)
		paths = set()
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], sha256(ROOT / excerpt["path"]), excerpt["id"])
				paths.add(Path(excerpt["path"]).name)
				if "image" in excerpt:
					self.assertEqual(excerpt["image_sha256"], sha256(ROOT / excerpt["image"]), excerpt["id"])
					paths.add(Path(excerpt["image"]).name)
		self.assertEqual({path.name for path in EXCERPT_DIRECTORY.iterdir()}, paths)

	def test_committed_text_names_no_other_machine_driver(self) -> None:
		catalog = load(ROOT / "catalog/pinmame.json")
		# Exclude ordinary English words that appear in NASCAR's own lamp names ("Infield Party", "Victory Lap").
		nascar_words = {"party", "victory"}
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != "stern.nascar.2005" and len(driver["id"]) >= 5} - nascar_words
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), (ROOT / "knowledge/stern/nascar-2005.md").read_text(encoding="utf-8")]
		words = set(re.findall(r"[a-z0-9_]{5,}", re.sub(r"https?://\S+|\S+\.jpg", "", "\n".join(texts))))
		self.assertEqual(set(), words & foreign)

	def test_placements_are_in_range_unique_and_from_the_seeds(self) -> None:
		seed = load(SEED_PATH)
		self.assertEqual(curator.TABLE_SHA256, seed["table"]["sha256"])
		placement_ids = []
		for item in self.definition["inputs"] + self.definition["outputs"]:
			spatial = item.get("spatial")
			if not spatial or spatial["status"] == "not_applicable":
				continue
			for placement in spatial["placements"]:
				placement_ids.append(placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
		self.assertEqual(len(placement_ids), len(set(placement_ids)))
		# Nothing shows where the three posts of the optional UK kit stand. The slots before the outlanes hold the adjustable rubber posts.
		missing = {item["id"] for item in self.definition["inputs"] + self.definition["outputs"] if item.get("availability") in {"used", "optional"} and "spatial" not in item}
		self.assertEqual(set(register.UNPLACED), missing)
		self.assertEqual({33, 34, 35}, {item["binding"]["device"] for item in self.definition["outputs"] if item["id"] in missing})
		self.assertEqual(3, self.device("output.solenoid", 30)["physical"]["quantity"])
		self.assertEqual(3, self.device("output.solenoid", 31)["physical"]["quantity"])
		self.assertEqual(2, self.device("output.solenoid", 32)["physical"]["quantity"])
		for address, count in ((30, 3), (31, 3), (32, 2)):
			self.assertEqual(count, len(self.device("output.solenoid", address)["spatial"]["placements"]), address)
		candidates = {item["binding"]["device"] for item in self.definition["outputs"] if (item.get("spatial") or {}).get("status") == "candidate"}
		self.assertEqual(set(), candidates)
		# Q29 projects onto the transformed world-space mesh bounds center of Primitive Flag (not its raw origin).
		q29_spatial = self.device("output.solenoid", 29)["spatial"]
		self.assertEqual("validated", q29_spatial["status"])
		self.assertEqual((0.076829, 0.408613), (q29_spatial["placements"][0]["x"], q29_spatial["placements"][0]["y"]))

	def test_drawing_callout_check_decides_every_placement_status(self) -> None:
		import drawing_callouts

		seed = load(CALLOUT_SEED_PATH)
		statuses = {placement["id"]: placement["provenance"]["status"] for item in self.definition["inputs"] + self.definition["outputs"] for placement in (item.get("spatial") or {}).get("placements") or []}
		devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in self.definition["inputs"] + self.definition["outputs"]}
		placed = [devices[register.GROUPS[category], address] for category, address in (*register.PLAN, register.SHARED_KICKER)] + [self.device("output.gi", 0)]
		registered = {placement["id"] for item in placed for placement in item["spatial"]["placements"]}
		self.assertEqual({"validated"}, {statuses.pop(pid) for pid in registered})
		self.assertFalse(seed["measurements"])
		self.assertEqual(set(statuses), set(seed["checks"]) | set(seed["excluded_checks"]))
		self.assertFalse(set(seed["checks"]) & set(seed["excluded_checks"]))
		raw = {
			placement["id"]: (placement["x"], placement["y"])
			for item in self.definition["inputs"] + self.definition["outputs"]
			for placement in (item.get("spatial") or {}).get("placements") or []
		}
		decisions = drawing_callouts.evaluate(seed, raw, seed["limit"])
		for pid, status in statuses.items():
			expected = "validated" if decisions["placements"].get(pid, {}).get("agrees") else "observed"
			self.assertEqual(expected, status, pid)
		self.assertEqual({"validated"}, set(statuses.values()))
		self.assertEqual(115, len(statuses))

	def test_the_register_needs_a_second_view_or_says_it_has_none(self) -> None:
		seed, photos = load(ROOT / register.REGISTER_SEED), load(ROOT / register.CAMERA_SEED)
		objects = register.table_objects(load(SEED_PATH))
		measured = register.measure(ROOT)
		for name, item in seed["positions"].items():
			self.assertEqual("board", item["page"], name)
			self.assertTrue(item["checks"], name)
		# Only these parts rest on the manual's drawings alone, and each says so.
		alone = {name for name, item in measured["positions"].items() if register.ONE_DRAWING in item["text"]}
		self.assertEqual({"trough-1", "trough-2", "trough-3", "trough-up-kicker", "right-ramp-diverter", "left-flipper-contact", "right-flipper-contact"}, alone)
		text = curator.KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertIn("**On one drawing alone:**", text)
		# A swapped read, a trough beyond its channel and a slot that does not fit are refused.
		swapped = copy.deepcopy(seed)
		swapped["confirmed"]["left-bumper"]["reads"][0]["read"] = "bottom-bumper"
		with self.assertRaises(ValueError):
			wiring.confirm(swapped, objects)
		beyond = copy.deepcopy(seed)
		beyond["trough"]["rollers"]["trough-1"] = 100
		with self.assertRaisesRegex(ValueError, "beyond the channel"):
			register.trough(beyond, objects)
		shifted = copy.deepcopy(seed)
		shifted["pages"]["board"]["reads"]["trough-slot-left"]["pixel"][0] += 200
		with self.assertRaisesRegex(ValueError, "the board's slot ends"):
			register.trough(shifted, objects)
		outside = copy.deepcopy(seed)
		outside["drawn"]["trough-up-kicker"]["read"] = "trough-left-end"
		with self.assertRaisesRegex(ValueError, "do not enclose"):
			register.drawn(outside, objects)
		# The back panel: a bulb read at its neighbour, or a drawing that shows the neighbour, is refused.
		wrong = copy.deepcopy(photos)
		wrong["photos"]["c006"]["reads"]["bulb-8"] = wrong["photos"]["c006"]["reads"]["bulb-9"]
		with self.assertRaisesRegex(ValueError, "bulb-8"):
			register.panel(seed, wrong, objects)
		# No other lens and no read error moves a bulb by more than the panel's limit; a careless second read does.
		moves = [item["largest_move"] for item in measured["figures"]["panel"]["places"].values()]
		self.assertLessEqual(max(moves), photos["panel"]["limit"])
		wrong = copy.deepcopy(photos)
		wrong["panel"]["second_reads"]["c006"]["bulb-5"][0] += 6
		with self.assertRaisesRegex(ValueError, "bulb-5: with other lenses"):
			register.panel(seed, wrong, objects)
		wrong = copy.deepcopy(photos)
		wrong["panel"]["drawing"]["reads"]["bulb-3"] = "panel-4"
		with self.assertRaisesRegex(ValueError, "bulb-3: the drawing"):
			register.panel(seed, wrong, objects)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts are not configured")
	def test_the_retained_pictures_give_the_recorded_points(self) -> None:
		register.verify_external(ROOT)
		directory = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / curator.POSITIONS_DIRECTORY
		for name, digest in curator.POSITION_FILES.items():
			self.assertEqual(digest, sha256(directory / name), name)

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check(ROOT)

	def test_scenarios_name_only_this_game_and_evidence_pins_its_runs(self) -> None:
		for rel, (game, rom_sha, runs) in evidence_tool.DOCUMENTS.items():
			document = load(ROOT / rel)
			self.assertEqual(LIBRARY_SHA256, document["runtime"]["emulator"]["sha256"], rel)
			self.assertEqual(rom_sha, document["runtime"]["rom_archive_sha256"], rel)
			self.assertEqual(curator.PINMAME_REVISION, document["source"]["revision"], rel)
			self.assertTrue(document["source"]["path"].endswith("/manifest.json"), rel)
			self.assertEqual(set(runs), {run["name"] for run in document["runtime"]["raw_runs"]}, rel)
			for run in document["runtime"]["raw_runs"]:
				scenario = ROOT / run["scenario_path"]
				self.assertEqual(run["scenario_sha256"], sha256(scenario), run["name"])
				self.assertEqual(game, load(scenario)["game"], run["name"])
				self.assertNotIn(b"\r", scenario.read_bytes(), run["name"])
		self.assertEqual(evidence_tool.RUNS, curator.RUN_MANIFESTS)
		self.assertEqual(evidence_tool.DOCUMENTS[curator.RUNTIME_NAS301_PATH][2], curator.RUN_MANIFESTS_NAS301)
		self.assertEqual(evidence_tool.DOCUMENTS[curator.RUNTIME_NAS400_PATH][2], curator.RUN_MANIFESTS_NAS400)

	def test_runtime_observations_prove_gameplay_and_q25_q26_swap(self) -> None:
		# Verify action-to-stimulus honesty across all three runtime evidence files: no passive boot wait with a
		# fabricated switch input, and no step claims switches that have not yet been stimulated.
		all_snapshot_labels: set[str] = set()
		for rel, (game, _, runs) in evidence_tool.DOCUMENTS.items():
			doc = load(ROOT / rel)
			for snap in doc["runtime"]["observations"]["diagnostic_snapshots"]:
				all_snapshot_labels.add(snap["label"])
			for obs in doc["runtime"]["observations"]["named_action_observations"]:
				if not obs["label"].startswith("nascar-stacking-opto-boot-active "):
					self.assertNotIn("boot stabilization into attract mode", obs["label"], obs["label"])
				self.assertIn(obs["input_address"], obs["host_stimulus_switch_addresses"], obs["label"])
			if game in ("nas301", "nas400"):
				gp_obs = [item for item in doc["runtime"]["observations"]["named_action_observations"] if item["label"].startswith(f"{game}-lower-magnets-gameplay ")]
				coin1 = gp_obs[0]
				self.assertEqual(5, coin1["input_address"])
				self.assertFalse({34, 35, 37} & set(coin1["host_stimulus_switch_addresses"]), coin1["label"])
		expected_snapshots = {
			f"{run_name} snapshot: {snap_label}"
			for run_name, entries in load(ROOT / "tools/seeds/stern/nascar-2005-frame-readings.json")["runs"].items()
			for snap_label in entries
		}
		self.assertEqual(18, len(expected_snapshots))
		self.assertEqual(expected_snapshots, all_snapshot_labels)
		observations = load(EVIDENCE_PATH)["runtime"]["observations"]["named_action_observations"]
		gameplay = {item["label"].split(": ", 1)[1].split(";")[0]: item for item in observations if item["label"].startswith("nascar-gameplay ")}
		self.assertIn(20, gameplay["upper accelerator top opto H1 (public 47) pulsed after H0"]["active_solenoid_addresses"])
		self.assertIn(26, gameplay["lower accelerator middle opto L1 (public 35) pulsed after L0"]["active_solenoid_addresses"])
		self.assertIn(25, gameplay["lower accelerator right opto L2 (public 34) pulsed after L1"]["active_solenoid_addresses"])
		self.assertIn(9, gameplay["left bumper (public 49) closed once"]["active_solenoid_addresses"])
		self.assertIn(10, gameplay["right bumper (public 50) closed once"]["active_solenoid_addresses"])
		self.assertIn(11, gameplay["bottom bumper (public 51) closed once"]["active_solenoid_addresses"])
		self.assertIn(17, gameplay["left slingshot (public 59) closed once"]["active_solenoid_addresses"])
		self.assertIn(18, gameplay["right slingshot (public 62) closed once"]["active_solenoid_addresses"])
		self.assertIn(12, gameplay["bottom drop target (public 19) knocked down completing the 3-bank"]["active_solenoid_addresses"])
		self.assertTrue({5, 14} <= set(gameplay["Test Car target (public 40) hit while Car Mech Down (39) is closed"]["active_solenoid_addresses"]))
		self.assertIn(8, gameplay["ball enters Midway Eject (public 29) and stays"]["active_solenoid_addresses"])
		self.assertTrue({3, 13} <= set(gameplay["ball enters Truck Ramp Kicker (public 23) and stays"]["active_solenoid_addresses"]))
		self.assertIn(28, gameplay["ball enters Pit Lock Bottom Opto (public 32) and stays"]["active_solenoid_addresses"])
		self.assertIn(7, gameplay["ball drains into Track Exit Popper (public 30) and stays"]["active_solenoid_addresses"])
		self.assertTrue({47, 48} <= set(gameplay["left flipper button (public 84) held 1.5 s"]["active_solenoid_addresses"]))
		self.assertTrue({45, 46} <= set(gameplay["right flipper button (public 82) held 1.5 s"]["active_solenoid_addresses"]))
		self.assertIn(24, gameplay["coin 1 on the center coin slot (public 5)"]["active_solenoid_addresses"])
		# Single Coil Test confirms step 25 fires public 26, step 26 fires public 25, and steps 33-35 fire UK AUX 33-35.
		coil_test = {item["label"].split(": ", 1)[1]: item for item in observations if item["label"].startswith("nascar-single-coil-test ")}
		self.assertEqual([26], coil_test["Black ENTER on RUN: coil step 25 fired"]["active_solenoid_addresses"])
		self.assertEqual([25], coil_test["Black ENTER on RUN: coil step 26 fired"]["active_solenoid_addresses"])
		self.assertEqual([33], coil_test["Black ENTER on RUN: coil step 33 fired"]["active_solenoid_addresses"])
		self.assertEqual([34], coil_test["Black ENTER on RUN: coil step 34 fired"]["active_solenoid_addresses"])
		self.assertEqual([35], coil_test["Black ENTER on RUN: coil step 35 fired"]["active_solenoid_addresses"])
		# Pinned DMD frame readings for steps 25, 26, 30-35 match the committed frame-readings seed.
		snapshots = {item["label"]: item["interpreted_text"] for item in load(EVIDENCE_PATH)["runtime"]["observations"]["diagnostic_snapshots"]}
		self.assertEqual("SINGLE COIL TEST / #25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 25 selected"])
		self.assertEqual("SINGLE COIL TEST / #26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 26 selected"])
		self.assertEqual("SINGLE COIL TEST / #30 FLASH: LEFT X3 / ORG BLK-BLU", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 30 selected"])
		self.assertEqual("SINGLE COIL TEST / #31 FLASH: RIGHT X3 / ORG BLK-VIO", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 31 selected"])
		self.assertEqual("SINGLE COIL TEST / #32 FLASH: TEST CAR X2 / ORG BLK-GRY", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 32 selected"])
		self.assertEqual("SINGLE COIL TEST / AUX 1: LEFT UP/DOWN POST / BRN WHT", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 33 selected"])
		self.assertEqual("SINGLE COIL TEST / AUX 2: CENTER UP/DOWN POST / BRN RED", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 34 selected"])
		self.assertEqual("SINGLE COIL TEST / AUX 3: RIGHT UP/DOWN POST / BRN ORG", snapshots["nascar-single-coil-test snapshot: Black ENTER on +: coil step 35 selected"])
		self.assertEqual("SINGLE COIL TEST / #25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN", snapshots["nascar-single-coil-test snapshot: Black ENTER on RUN: coil step 25 fired"])
		self.assertEqual("SINGLE COIL TEST / #26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED", snapshots["nascar-single-coil-test snapshot: Black ENTER on RUN: coil step 26 fired"])
		# Earlier releases nas301 (3.01) and nas400 (4.00) reproduce the identical lower-magnet swap in gameplay and coil test.
		for path, game in ((EVIDENCE_NAS301_PATH, "nas301"), (EVIDENCE_NAS400_PATH, "nas400")):
			doc = load(path)
			obs = doc["runtime"]["observations"]["named_action_observations"]
			gp = {item["label"].split(": ", 1)[1].split(";")[0]: item for item in obs if item["label"].startswith(f"{game}-lower-magnets-gameplay ")}
			ct = {item["label"].split(": ", 1)[1]: item for item in obs if item["label"].startswith(f"{game}-lower-magnets-coil-test ")}
			self.assertIn(26, gp["lower accelerator middle opto L1 (public 35) pulsed after L0"]["active_solenoid_addresses"], game)
			self.assertIn(25, gp["lower accelerator right opto L2 (public 34) pulsed after L1"]["active_solenoid_addresses"], game)
			self.assertEqual([26], ct["Black ENTER on RUN: coil step 25 fired"]["active_solenoid_addresses"], game)
			self.assertEqual([25], ct["Black ENTER on RUN: coil step 26 fired"]["active_solenoid_addresses"], game)
			snaps = {item["label"]: item["interpreted_text"] for item in doc["runtime"]["observations"]["diagnostic_snapshots"]}
			self.assertEqual("SINGLE COIL TEST / #25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN", snaps[f"{game}-lower-magnets-coil-test snapshot: Black ENTER on RUN: coil step 25 fired"], game)
			self.assertEqual("SINGLE COIL TEST / #26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED", snaps[f"{game}-lower-magnets-coil-test snapshot: Black ENTER on RUN: coil step 26 fired"], game)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_compact_runtime_evidence_and_callout_artifacts_match_retained_files(self) -> None:
		import drawing_callouts
		from pinmame_game_defs.jsonio import canonical_bytes

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		for relative, document in evidence_tool.build_all(root).items():
			self.assertEqual(canonical_bytes(document), (ROOT / relative).read_bytes(), relative)
		checked = drawing_callouts.verify_retained(load(CALLOUT_SEED_PATH), ROOT, None, root)
		self.assertGreaterEqual(checked, 6)
		self.assertEqual(curator.IPDB_CAPTURE_SHA256, sha256(root / "nascar-2005/ipdb-5093.html"))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_stacking_opto_runs_separate_rest_from_active(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY
		expected = {"nascar-stacking-opto": [(0, set()), (1, {1, 2}), (0, set()), (1, {1, 2})], "nascar-stacking-opto-boot-active": [(1, {1, 2})]}
		for name, windows in expected.items():
			run = load(root / name / "run.json")
			level = next(item["state"] for item in run["initial_switches"] if item["switch"] == 15)
			edges = [(event["time_s"], event["state"]) for event in run["events"] if event["event"] == "switch" and event["number"] == 15 and not event.get("initial")]
			bounds = [0.0] + [time for time, _ in edges] + [float("inf")]
			levels = [level] + [state for _, state in edges]
			fired = [(event["time_s"], event["number"]) for event in run["events"] if event["event"] == "solenoid" and event["state"]]
			actual = []
			for index, held in enumerate(levels):
				during = {number for time, number in fired if bounds[index] <= time < bounds[index + 1] and number in {1, 2}}
				actual.append((held, during))
			self.assertEqual(windows, actual, name)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
	def test_the_retained_extraction_script_and_seed_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifest(root)
		base = root / "stern/nascar-2005"
		table = base / curator.TABLE_NAME
		self.assertEqual(curator.TABLE_SHA256, sha256(table))
		self.assertEqual(curator.ANCESTRAL_TABLE_SHA256, sha256(base / curator.ANCESTRAL_TABLE_NAME))
		script = root / curator.EXTRACTION_RELATIVE_PATH / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, sha256(script))
		world_obj = root / curator.WORLD_OBJ_RELATIVE_PATH
		self.assertEqual(curator.WORLD_OBJ_SHA256, sha256(world_obj))
		built = seed_tool.canonical(seed_tool.build(root / curator.EXTRACTION_RELATIVE_PATH, table, world_obj))
		self.assertEqual(built.encode("utf-8"), SEED_PATH.read_bytes())

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_and_bulletins_match_their_pins(self) -> None:
		import jsonschema

		manuals_root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		root = manuals_root / "by-machine" / curator.MACHINE_ID / "stern"
		expected = {
			curator.MANUAL_NAME: curator.MANUAL_SHA256,
			"sb158.pdf": curator.SB158_SHA256,
			"sb159.pdf": curator.SB159_SHA256,
			"sb160.pdf": curator.SB160_SHA256,
			"sb161.pdf": curator.SB161_SHA256,
		}
		for fname, digest in expected.items():
			self.assertEqual(digest, sha256(root / fname), fname)
		manifest = load(manuals_root / "manifest.json")
		item_schema = load(ROOT / "schemas/manual-cache.schema.json")["properties"]["documents"]["items"]
		by_rel = {item["relative_path"]: item for item in manifest["documents"]}
		for fname, digest in expected.items():
			rel = f"by-machine/{curator.MACHINE_ID}/stern/{fname}"
			self.assertIn(rel, by_rel, rel)
			self.assertEqual(digest, by_rel[rel]["sha256"], rel)
			jsonschema.validate(by_rel[rel], item_schema)


if __name__ == "__main__":
	unittest.main()

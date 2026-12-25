"""Regression tests for the Bally Judge Dredd definition and the wpc-dcs profile it reuses.

Two regressions this file guards specifically:

* Judge Dredd is a **wide-body** table. Its retained playfield is 1093 units across, not the 952
  that standard-body WPC games use, and every normalized x here was divided by 1093. Indiana Jones
  established that using the standard divisor on a wide-body silently stretches every x coordinate
  by roughly 15%, which no schema check would catch because the results stay in range.
* This generation has **no LPDC board**, so public 37-44 is dead address space rather than the
  WPC-95 37-40/41-44 mirror pair. pinned core_getSol returns a constant 0 across that whole range
  here, so a reader importing the WPC-95 rule would invent eight outputs and a duplicate
  relationship between them, none of which exists on this machine.
"""

from __future__ import annotations

import json
import math
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "judge-dredd-1993.json"
EDITION_PATH = ROOT / "machines" / "partial" / "bally" / "judge-dredd-prototype-1993.json"
EVIDENCE_ROOT = ROOT / "evidence" / "runtime" / "wpc-dcs"
DRIVER_IDS = {"jd_l4", "jd_d4", "jd_l5", "jd_d5", "jd_l6", "jd_d6", "jd_l7", "jd_d7"}
EDITION_DRIVER_IDS = {"jd_l1", "jd_d1", "jd_l1at", "jd_l1d"}
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "judge-dredd-1993.json"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "wpc-dcs.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "judge-dredd-1993.md"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "bally" / "judge-dredd-1993.json"


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


class JudgeDreddDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = {
			int(d["binding"]["device"]) for d in cls.definition["inputs"]
			if d["binding"]["group"] == "pinmame.input.switch"
		}
		cls.solenoids = {
			int(d["binding"]["device"]) for d in cls.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.solenoid"
		}
		cls.gi = {
			int(d["binding"]["device"]) for d in cls.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.gi"
		}

	def test_identity_and_controller_platform(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual("bally.judge-dredd.1993", machine["id"])
		self.assertEqual("Bally", machine["manufacturer"])
		self.assertEqual(1993, machine["year"])
		self.assertEqual("pinmame.wpc-dcs", self.definition["controller"]["platform"])
		self.assertEqual("0x10", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])

	def test_playfield_is_wide_body_and_matches_the_normalization_divisors(self) -> None:
		"""1093 wide, not 952. Every normalized x depends on this."""
		playfield = self.definition["machine"]["playfield"]
		self.assertEqual("vpx", playfield["units"])
		self.assertAlmostEqual(1093.0, playfield["width"], places=3)
		self.assertAlmostEqual(2162.0, playfield["height"], places=3)

	def test_driver_family_is_the_eight_production_drivers(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in self.definition["drivers"]})

	# -------------------------------------------------------------- switches --

	def test_matrix_uses_column_times_ten_notation_with_eight_full_columns(self) -> None:
		expected = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
		self.assertTrue(expected <= self.switches, "a standard matrix position is missing")

	def test_no_switch_sits_on_a_row_zero_or_row_nine(self) -> None:
		"""Column-times-ten notation has no row 0 and no row 9; those would be decode errors."""
		for address in self.switches:
			if address >= 11:
				self.assertIn(address % 10, range(1, 9), f"switch {address} has an illegal row digit")

	def test_fliptronic_column_is_present_at_111_to_118(self) -> None:
		self.assertEqual(set(range(111, 119)), {a for a in self.switches if a >= 111})

	def test_dedicated_switches_occupy_1_to_8(self) -> None:
		self.assertEqual(set(range(1, 9)), {a for a in self.switches if a <= 8})

	# ------------------------------------------------------------- solenoids --

	def test_solenoid_range_is_contiguous_1_to_51(self) -> None:
		self.assertEqual(set(range(1, 52)), self.solenoids)

	def test_thirty_seven_to_forty_four_are_unused_space_not_an_lpdc_mirror_pair(self) -> None:
		"""WPC-DCS has no LPDC board, so 37-44 is dead address space -- not a duplicate pair.

		pinned core_getSol serves the 37-40/41-44 branch only for GEN_WPC95, GEN_WPC95DCS and
		GEN_ALLS11, returning a constant 0 here. The regression guarded is a reader importing the
		WPC-95 rule and treating 41-44 as mirrors of 37-40: on this generation neither half drives
		anything, and no device in this range may carry a playfield placement.
		"""
		by_address = {
			int(d["binding"]["device"]): d for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.solenoid"
		}
		for address in range(37, 45):
			device = by_address[address]
			self.assertEqual("unused", device["availability"], f"solenoid {address}")
			spatial = device.get("spatial") or {}
			self.assertEqual("not_applicable", spatial.get("status"), f"solenoid {address}")
			self.assertEqual("virtual", spatial.get("reason"), f"solenoid {address}")
			self.assertNotIn("placements", spatial, f"solenoid {address} must have no placement")
			self.assertIn(
				"no LPDC board", (device.get("physical") or {}).get("notes", ""),
				f"solenoid {address} must say why it is dead space",
			)

	def test_virtual_solenoid_availability_tracks_runtime_state_not_physical_fitment(self) -> None:
		by_address = {
			int(d["binding"]["device"]): d for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.solenoid" and d["kind"] == "virtual"
		}
		self.assertEqual({29, 30, 31, 51}, {address for address, device in by_address.items() if device["availability"] == "used"})
		self.assertEqual({32, *range(37, 45), 49, 50}, {address for address, device in by_address.items() if device["availability"] == "unused"})
		for address in (29, 30, 31):
			self.assertEqual(["internal.wpc-state"], by_address[address]["roles"], address)

	def test_the_two_unfitted_drivers_are_unused_and_their_pulse_is_explained(self) -> None:
		drivers = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		text = json.dumps(load_json(EVIDENCE_ROOT / "judge-dredd-jd-l7-solenoid-test.json")["runtime"]["observations"])
		for address in (12, 14):
			self.assertEqual(("coil", "unused", "unused"), (drivers[address]["kind"], drivers[address]["availability"], drivers[address]["spatial"]["reason"]))
			self.assertIn("T.4 SOLENOID TEST pulses every driver", drivers[address]["physical"]["notes"])
			self.assertIn(f"T.4 pulses public solenoid {address} alone", text)

	def test_five_general_illumination_addresses(self) -> None:
		self.assertEqual({0, 1, 2, 3, 4}, self.gi)

	# ------------------------------------------------------------- conflicts --

	def test_the_record_lacks_only_the_place_of_one_turned_socket(self) -> None:
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual({"spatial_placement"}, {name for name, state in self.definition["coverage"]["dimensions"].items() if state != "validated"})
		observed = [
			placement["id"] for device in self.definition["inputs"] + self.definition["outputs"]
			for placement in (device.get("spatial") or {}).get("placements") or [] if placement["provenance"]["status"] != "validated"
		]
		self.assertEqual(["gi.string-2.emitter.6"], observed)

	def test_positions_28_32_and_65_are_unused_and_67_is_the_ramp_entrance(self) -> None:
		inputs = {d["binding"]["device"]: d for d in self.definition["inputs"] if d["binding"]["group"] == "pinmame.input.switch"}
		for address in (28, 32, 65):
			self.assertEqual("unused", inputs[address]["availability"], address)
			self.assertIn(f"still draws a {address} callout", inputs[address]["physical"]["notes"], address)
			self.assertIn("runtime.judge-dredd.jd-l7-switch-names", inputs[address]["provenance"]["source_refs"], address)
		self.assertEqual("used", inputs[67]["availability"])

	def test_switch_names_of_each_rom(self) -> None:
		expected = {
			"jd-l1": {28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 65: "NOT USED", 67: "NOT USED"},
			"jd-l4": {28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 65: "NOT USED", 67: "LEFT RMP ENTER"},
			"jd-l5": {28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 65: "NOT USED", 67: "LEFT RMP ENTER"},
			"jd-l6": {28: "NOT USED", 32: "LEFT RMP ENTER", 65: "NOT USED", 67: "LEFT RMP ENTER"},
			"jd-l7": {28: "NOT USED", 32: "NOT USED", 65: "NOT USED", 67: "LEFT RMP ENTER"},
		}
		for game, names in expected.items():
			document = load_json(EVIDENCE_ROOT / f"judge-dredd-{game}-switch-edges-fitment.json")
			owner = "bally.judge-dredd-prototype.1993" if game == "jd-l1" else "bally.judge-dredd.1993"
			self.assertEqual([owner], document["machine_ids"], game)
			text = json.dumps(document["runtime"]["observations"])
			for address, name in names.items():
				self.assertIn(f"{name} / T.1 LAST SW {address}", text, f"{game} {address}")

	def test_gi_strings_have_the_manual_order(self) -> None:
		text = json.dumps(load_json(EVIDENCE_ROOT / "judge-dredd-jd-l7-gi-test.json")["runtime"]["observations"])
		strings = {d["binding"]["device"]: d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.gi"}
		for address, (rom, wire) in enumerate((("WHT-BRN BRN", "Brn"), ("WHT-ORN ORN", "Or"), ("WHT-YEL YEL", "Yel"), ("WHT-GRN GRN", "Grn"), ("WHT-VIO VIO", "Vio"))):
			self.assertIn(f"ILLUM. STRING {address + 1} / T.6 BRIGHT=8 STOP / {rom}", text)
			self.assertIn(wire, strings[address]["wiring"]["control_wire"], address)
			self.assertEqual(len(strings[address]["spatial"]["placements"]), strings[address]["physical"]["quantity"], address)

	def test_switch_edges_settle_polarity_for_the_optos_and_drop_targets(self) -> None:
		switches = {
			int(d["binding"]["device"]): d for d in self.definition["inputs"]
			if d["binding"]["group"] == "pinmame.input.switch"
		}
		rom_names = {
			54: "<J>UDGE", 55: "J<U>DGE", 56: "JU<D>GE", 57: "JUD<G>E", 58: "JUDG<E>",
			61: "GLOBE POS. 1", 71: "ARM FAR RIGHT", 77: "GLOBE POS. 2",
		}
		for address, name in rom_names.items():
			switch = switches[address]
			notes = switch["physical"]["notes"]
			self.assertIn("runtime.judge-dredd.switch-edges", switch["provenance"]["source_refs"], address)
			self.assertEqual("validated", switch["provenance"]["status"], address)
			self.assertIn("T.1 SWITCH EDGES", notes, address)
			self.assertIn("never inverts them", notes, address)
			self.assertIn(f"names this switch {name}.", notes, address)
			self.assertNotIn("conflict.column-6-7", notes, address)
			self.assertNotIn("conflict.judge-drop-targets", notes, address)
		# normally_closed is the matrix contact's state when the switch is not actuated (the ROM reads it
		# inactive): the active level from the edges test plus the read path, never where a mechanism parks.
		# The opto halftone is construction-type evidence only.
		self.assertNotIn("polarity", self.definition["coverage"]["missing"])
		for address in (61, 71, 77):
			notes = switches[address]["physical"]["notes"]
			self.assertEqual("opto", switches[address]["physical"]["switch_type"], address)
			self.assertIs(False, switches[address]["normally_closed"], address)
			self.assertIn("normally_closed is false", notes, address)
			self.assertIn("not of the contact's state", notes, address)
			# The polarity argument (everything before the ROM-name sentence; the spatial projection note
			# follows it) must not rest on where jd_handleMech's position counters park.
			argument = notes.split("The ROM's switch-edges test names this switch")[0]
			self.assertNotIn("jd_handleMech", argument, address)
			self.assertNotIn("rests open", argument, address)
		for address in (54, 55, 56, 57, 58):
			self.assertIs(True, switches[address]["normally_closed"], address)
			self.assertEqual("A-16486", switches[address]["physical"]["part_number"], address)
			notes = switches[address]["physical"]["notes"]
			self.assertIn("state when the switch is not actuated", notes, address)
			self.assertIn("DTRaise", notes, address)
			self.assertNotIn("ROM reads public 0", notes, address)
		sources = {source["id"]: source for source in self.definition["sources"]}
		self.assertEqual(
			"internal:evidence/runtime/wpc-dcs/judge-dredd-switch-edges.json",
			sources["runtime.judge-dredd.switch-edges"]["uri"],
		)

	def test_switch_edges_evidence_shows_every_switch_active_at_public_one_like_the_controls(self) -> None:
		import hashlib
		import os

		evidence = load_json(ROOT / "evidence" / "runtime" / "wpc-dcs" / "judge-dredd-switch-edges.json")
		self.assertEqual("jd_l7", evidence["runtime"]["game"])
		self.assertEqual(
			"8ab79bfd1d1066af97cdaff9acd9a7aa2ea81f48a35daca582627bee4fb36d84",
			evidence["runtime"]["rom_archive_sha256"],
		)
		self.assertEqual(
			"deb2c99f44af3ae669a716943e737aca4b6b5126d5a786544206d0e7bd77e83c",
			evidence["runtime"]["emulator"]["sha256"],
		)
		scenario = ROOT / "tools" / "harness-scenarios" / "wpc-dcs" / "jd-switch-edges-54-58-61-71-77.json"
		(raw,) = evidence["runtime"]["raw_runs"]
		self.assertEqual(hashlib.sha256(scenario.read_bytes()).hexdigest(), raw["scenario_sha256"])
		self.assertEqual("0e09b51f2c1e9c58757eb0bc0de76618b14c0e9071ab36b490e7554f0e99996a", raw["scenario_sha256"])
		self.assertEqual("cc81205e55b9736866f7763190944067134d8d068a081cf8f592889b98893b09", raw["sha256"])
		self.assertEqual(raw["sha256"], evidence["source"]["sha256"])
		labels = {
			43: "OUTSIDE R. RET.", 72: "TOP RGHT OPTO", 61: "GLOBE POS. 1", 71: "ARM FAR RIGHT",
			77: "GLOBE POS. 2", 54: "<J>UDGE", 55: "J<U>DGE", 56: "JU<D>GE", 57: "JUD<G>E", 58: "JUDG<E>",
		}
		named = {
			(item["input_address"], "1" if item["observed_switch_addresses"] else "0"): item
			for item in evidence["runtime"]["observations"]["named_action_observations"]
		}
		self.assertEqual({(a, b) for a in labels for b in "01"}, set(named))
		for address, label in labels.items():
			self.assertIn(f"({label})", named[(address, "1")]["label"])
			self.assertIn(f"reads public {address} = 1 as active", named[(address, "1")]["label"])
			self.assertIn("returns to SWITCH EDGES", named[(address, "0")]["label"])
		pinned: dict[tuple[int, int], set[str]] = {}
		for item in evidence["runtime"]["observations"]["diagnostic_snapshots"]:
			if "was set to" not in item["label"]:
				continue
			address = int(item["label"].split("after public ", 1)[1].split(" ", 1)[0])
			state = int(item["label"].split("was set to ", 1)[1][0])
			top = labels[address] if state else "SWITCH EDGES"
			self.assertTrue(item["interpreted_text"].startswith(f"{top} / T.1 LAST SW {address}"), item["label"])
			pinned.setdefault((address, state), set()).add(item["pixel_sha256"])
		for address in labels:
			self.assertTrue(pinned[(address, 1)].isdisjoint(pinned[(address, 0)]), address)
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			return
		path = Path(root) / raw["retained_from"][len("external:pinmame-review-artifacts/"):]
		self.assertEqual(raw["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
		run = load_json(path)
		self.assertIsNone(run["failure"])
		self.assertEqual(0, run["handle_mechanics"])
		frames: dict[tuple[int, int], set[str]] = {}
		for snap in run["snapshots"]:
			if " -> " not in snap["label"]:
				continue
			address, state = (int(part) for part in snap["label"].split(" -> "))
			levels = {w["number"]: w["state"] for w in snap["watched_switches"]}
			self.assertEqual(state, levels[address], snap["label"])
			frames.setdefault((address, state), set()).add(snap["displays"][0]["pixel_sha256"])
		# Every pinned frame hash was actually shown at that switch and level, and nothing else was.
		self.assertEqual(set(frames), set(pinned))
		for key, hashes in pinned.items():
			self.assertEqual(frames[key], hashes, key)


class JudgeDreddSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		definition = load_json(DEFINITION_PATH)
		cls.points = {}
		for group in ("inputs", "outputs"):
			for device in definition[group]:
				placements = (device.get("spatial") or {}).get("placements") or []
				if placements:
					cls.points[device["id"]] = (placements[0]["x"], placements[0]["y"])

	def test_every_placement_is_in_range_with_at_most_six_decimals(self) -> None:
		self.assertTrue(self.points, "no placements were found at all")
		for device_id, (x, y) in self.points.items():
			self.assertGreaterEqual(x, 0.0, device_id)
			self.assertLessEqual(x, 1.0, device_id)
			self.assertGreaterEqual(y, 0.0, device_id)
			self.assertLessEqual(y, 1.0, device_id)
			for axis, value in (("x", x), ("y", y)):
				self.assertEqual(round(value, 6), value, f"{device_id} {axis} has too many decimals")

	def test_placement_ids_are_unique(self) -> None:
		definition = load_json(DEFINITION_PATH)
		seen = set()
		for group in ("inputs", "outputs"):
			for device in definition[group]:
				for placement in (device.get("spatial") or {}).get("placements") or []:
					self.assertNotIn(placement["id"], seen, f"duplicate placement id {placement['id']}")
					seen.add(placement["id"])

	def test_left_named_devices_sit_left_of_their_right_named_partner(self) -> None:
		"""The cheap ordering check the Centaur post-mortem asked for.

		Pairs are discovered rather than hard-coded so that this keeps working as the definition
		grows: any two devices whose ids differ only by a left/right token must be sided correctly.
		A wide-body divisor mistake would not trip this, but a transposition would, and both
		Cactus Canyon and Ripley's shipped transpositions that it catches.
		"""
		checked = 0
		for device_id, (x, _) in self.points.items():
			if "left" not in device_id:
				continue
			partner = device_id.replace("left", "right")
			if partner not in self.points:
				continue
			# skip pairs where "left"/"right" names a ball path rather than a playfield side
			self.assertLess(x, self.points[partner][0], f"{device_id} must sit left of {partner}")
			checked += 1
		self.assertGreater(checked, 0, "no left/right pairs were compared")


class JudgeDreddPhotographTests(unittest.TestCase):
	"""The places that come from photographs, drawings and meshes instead of the table's lights and kickers."""

	@classmethod
	def setUpClass(cls) -> None:
		cls.places = {}
		cls.refs = {}
		definition = load_json(DEFINITION_PATH)
		for device in definition["inputs"] + definition["outputs"]:
			placements = (device.get("spatial") or {}).get("placements") or []
			key = (device["binding"]["group"].rsplit(".", 1)[-1], device["binding"]["device"])
			cls.places[key] = [(p["x"], p["y"]) for p in placements]
			cls.refs[key] = [p["provenance"]["source_refs"] for p in placements]

	def assertPlace(self, expected: list[tuple[float, float]], key: tuple[str, int]) -> None:
		self.assertEqual(len(expected), len(self.places[key]), key)
		for (x, y), (u, v) in zip(expected, self.places[key]):
			self.assertLess(math.hypot(x - u, y - v), 0.002, key)

	def test_places(self) -> None:
		for key, expected in {
			("switch", 81): [(0.6195, 0.9499)], ("switch", 86): [(0.8228, 0.8914)], ("switch", 87): [(0.833, 0.8885)],
			("solenoid", 1): [(0.1071, 0.2319)], ("solenoid", 13): [(0.8228, 0.8914)],
			("solenoid", 21): [(0.1737, 0.3813), (0.3005, 0.3658)], ("solenoid", 22): [(0.6646, 0.4695), (0.7875, 0.4909)],
			("solenoid", 24): [(0.141, 0.224), (0.329, 0.103)], ("lamp", 83): [(0.442, 0.834), (0.534, 0.833)],
		}.items():
			self.assertPlace(expected, key)
		self.assertEqual(6, len(self.places[("gi", 1)]))
		self.assertEqual((0.305, 0.294), self.places[("gi", 1)][5])
		self.assertEqual(12, len(self.places[("gi", 4)]))
		self.assertFalse(set(self.places[("gi", 4)]) & set(self.places[("solenoid", 24)]))

	def test_the_trough_runs_from_the_drain_to_the_shooter_lane(self) -> None:
		row = [self.places[("switch", address)][0] for address in range(81, 88)]
		self.assertEqual(sorted(row), row)
		self.assertEqual(sorted(row, key=lambda point: -point[1]), row)

	def test_these_places_name_their_own_evidence(self) -> None:
		for key in (("switch", 81), ("solenoid", 13), ("lamp", 83)):
			self.assertIn("human-review.judge-dredd.photo-register", self.refs[key][0], key)
		for key in (("solenoid", 24), ("gi", 4)):
			self.assertIn("human-review.judge-dredd.light-board", self.refs[key][0], key)
		self.assertIn("human-review.judge-dredd.topside", self.refs[("gi", 1)][5])
		self.assertNotIn("human-review.judge-dredd.topside", self.refs[("gi", 1)][0])

	def test_report_holds_the_measurements(self) -> None:
		import judge_dredd_spatial

		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual("partial", report["status"])
		self.assertEqual(1, len(report["blockers"]))
		self.assertEqual(json.loads(json.dumps(judge_dredd_spatial.report())), report["photographs"])

	def test_retained_evidence(self) -> None:
		if not (os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") and os.environ.get("PINMAME_VPX_SOURCES_ROOT")):
			self.skipTest("needs the retained photographs, runs and table")
		import judge_dredd_runtime_evidence
		import judge_dredd_spatial

		judge_dredd_spatial.verify_retained()
		for filename, builder in judge_dredd_runtime_evidence.BUILDERS.items():
			self.assertEqual(load_json(EVIDENCE_ROOT / filename), json.loads(json.dumps(builder(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])))), filename)


class JudgeDreddPrototypeTests(unittest.TestCase):
	def test_the_l1_drivers_live_in_their_own_partial_record(self) -> None:
		edition = load_json(EDITION_PATH)
		self.assertEqual("bally.judge-dredd-prototype.1993", edition["machine"]["id"])
		self.assertEqual("partial", edition["coverage"]["status"])
		self.assertIn("identity", edition["coverage"]["missing"])
		self.assertEqual(EDITION_DRIVER_IDS, {driver["id"] for driver in edition["drivers"]})
		self.assertEqual([], edition["inputs"] + edition["outputs"])
		self.assertTrue((ROOT / edition["knowledge"]["path"]).is_file())
		self.assertIn("runtime.judge-dredd.jd-l1-switch-names", {source["id"] for source in edition["sources"]})

	def test_the_catalog_maps_every_jd_driver_exactly_once(self) -> None:
		drivers = [driver for driver in load_json(ROOT / "catalog" / "pinmame.json")["drivers"] if driver["id"].startswith("jd_")]
		self.assertEqual(sorted(DRIVER_IDS | EDITION_DRIVER_IDS), sorted(driver["id"] for driver in drivers))
		for driver in drivers:
			expected = "bally.judge-dredd.1993" if driver["id"] in DRIVER_IDS else "bally.judge-dredd-prototype.1993"
			self.assertEqual(expected, driver["machine_id"], driver["id"])


class WpcDcsProfileTests(unittest.TestCase):
	def test_profile_is_unmodified_by_this_game(self) -> None:
		profile = load_json(PROFILE_PATH)
		self.assertEqual("pinmame.wpc-dcs", profile["id"])
		self.assertTrue(profile["inversion_applied_by_emulator"])


class JudgeDreddArtifactTests(unittest.TestCase):
	def test_seed_and_definition_are_byte_identical(self) -> None:
		self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())

	def test_knowledge_note_exists_and_is_declared_complete(self) -> None:
		definition = load_json(DEFINITION_PATH)
		self.assertEqual("knowledge/bally/judge-dredd-1993.md", definition["knowledge"]["path"])
		self.assertEqual("complete", definition["knowledge"]["status"])
		self.assertTrue(KNOWLEDGE_PATH.is_file())

	def test_spatial_report_is_for_this_machine(self) -> None:
		self.assertEqual("bally.judge-dredd.1993", load_json(SPATIAL_REPORT_PATH)["machine_id"])


if __name__ == "__main__":
	unittest.main()

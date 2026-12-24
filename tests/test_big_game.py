"""Gates for the Stern Big Game (1980) definition.

They lock down what was expensive to establish and cheap to lose: the lamp decoder arithmetic and the SCR pairs that are easy to transpose,
the physical-to-public solenoid mapping the ROM's own test proves, the seven physically identical drivers, the two continuous outputs whose
treatment differs, and the boundary between what the retained runs measured and what they did not. Fixtures that restate a printed sheet are
read from the committed excerpts, not from the curator's data module: a test that checks the generator against its own input only proves the
generator is self-consistent.
"""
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
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.conflicts import unresolved_conflicts  # noqa: E402

import curate_big_game as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import playfield_register  # noqa: E402

DEFINITION_PATH = ROOT / "machines/author-ready/stern/big-game-1980.json"
SEED_PATH = ROOT / "tools/seeds/stern/big-game-1980.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/big-game-1980.md"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/stern/big-game-1980.json"
EXCERPTS = ROOT / "evidence/excerpts/stern.big-game.1980"
RUNTIME_PATH = ROOT / "evidence/runtime/stern/big-game-diagnostics-and-gameplay.json"
MACHINE_ID = "stern.big-game.1980"
DRIVER_IDS = {"biggame", "biggamfp", "biggameb", "biggamec", "biggamed", "biggamee", "biggamef"}
# Public address -> the words the device label must carry, from the printed Solenoid Identification list via the ROM's test pairing.
SOLENOID_WORDS = {1: ("top", "thumper"), 2: ("lower", "left", "thumper"), 3: ("lower", "right", "thumper"), 4: ("left", "slingshot"), 5: ("right", "slingshot"),
	6: ("knocker",), 7: ("top", "left", "bank"), 8: ("top", "right", "bank"), 9: ("lower", "right", "bank"), 10: ("saucer",), 11: ("out-hole",), 18: ("coin",), 19: ("flipper", "relay")}
UNUSED_SOLENOIDS = {12, 13, 14, 15, 17, 20}
UNUSED_LAMPS = {14, 15, 31, 47}
BACKBOX_LAMPS = {13: "high score", 45: "game over", 61: "tilt", 63: "match"}
LETTER_LAMPS = {42: "b", 26: "i", 10: "g", 57: "g", 41: "a", 25: "m", 9: "e"}


def markdown_rows(path: Path) -> list[list[str]]:
	rows = []
	for line in path.read_text(encoding="utf-8").splitlines():
		if line.startswith("|") and not re.match(r"^\|\s*:?-+", line):
			rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
	return rows


def connector_scr_table() -> dict[tuple[str, int], int]:
	"""(jack, pin) -> SCR number, read from the connector-label excerpt."""
	table: dict[tuple[str, int], int] = {}
	jack = None
	for line in (EXCERPTS / "lamp-driver-connector-labels.md").read_text(encoding="utf-8").splitlines():
		match = re.match(r"^### (J\d)$", line)
		if match:
			jack = match.group(1)
			continue
		match = re.match(r"^\| (\d+) \| Q(\d+) \|$", line)
		if match and jack:
			key = (jack, int(match.group(1)))
			if key in table:
				raise AssertionError(f"duplicate connector row {key}")
			table[key] = int(match.group(2))
		# a colliding J1 row with a settled reading: | Q24 | <as printed> | 5 |
		match = re.match(r"^\| Q(\d+) \| [^|]+ \| (\d+) \|$", line)
		if match:
			key = ("J1", int(match.group(2)))
			if key in table:
				raise AssertionError(f"a colliding row's reading reuses a pin: {key}")
			table[key] = int(match.group(1))
	return table


def decoder_table() -> dict[int, int]:
	"""Public lamp address -> SCR number, read from the decoder excerpt (public = 16k + a + 1)."""
	result: dict[int, int] = {}
	chip = None
	for line in (EXCERPTS / "lamp-driver-decoder-outputs.md").read_text(encoding="utf-8").splitlines():
		match = re.match(r"^### U(\d) \(MC14514B\)$", line)
		if match:
			chip = int(match.group(1)) - 1
			continue
		match = re.match(r"^\| S(\d+) \| \d+ \| R(\d+) \| Q(\d+) \|$", line)
		if match and chip is not None:
			assert match.group(2) == match.group(3), line
			result[16 * chip + int(match.group(1)) + 1] = int(match.group(3))
	return result


def lamp_list() -> list[tuple[str, str, str, int]]:
	return [(row[1], row[2], row[3], int(row[4])) for row in markdown_rows(EXCERPTS / "lamp-driver-lamp-list.md") if row[0].isdigit()]


class BigGameDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		group = lambda name: {item["binding"]["device"]: item for item in cls.definition["inputs"] + cls.definition["outputs"] if item["binding"]["group"] == name}
		cls.switches = group("pinmame.input.switch")
		cls.dips = group("pinmame.input.dip")
		cls.direct = group("physical.input.direct")
		cls.solenoids = group("pinmame.output.solenoid")
		cls.lamps = group("pinmame.output.lamp")
		cls.runtime = load_json(RUNTIME_PATH)

	def test_deterministic_artifacts_match_the_curator(self) -> None:
		curator.check(ROOT)
		self.assertEqual(canonical_bytes(self.definition), SEED_PATH.read_bytes())

	def test_identity_and_driver_group(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((machine["id"], machine["name"], machine["year"], machine["ipdb_id"], machine["model_number"]), (MACHINE_ID, "Big Game", 1980, 249, "121"))
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(set(drivers), DRIVER_IDS)
		self.assertNotIn("clone_of", drivers["biggame"])
		for identifier in DRIVER_IDS - {"biggame"}:
			self.assertEqual(drivers[identifier]["clone_of"], "biggame")
		self.assertTrue(all(driver["physical_compatibility"] == "identical" for driver in drivers.values()))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claimed = {driver["id"] for driver in catalog["drivers"] if driver.get("machine_id") == MACHINE_ID}
		self.assertEqual(claimed, DRIVER_IDS)

	def test_coverage_is_author_ready_and_no_partial_record_is_left(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual((coverage["status"], coverage["missing"]), ("author_ready", []))
		self.assertFalse(self.definition["conflicts"])
		self.assertFalse((ROOT / "machines/partial/stern/big-game-1980.json").exists())

	def test_every_matrix_address_is_enumerated_named_and_normally_open(self) -> None:
		self.assertEqual(set(self.switches), {-7, -6, -5, *range(1, 41), 81, 82, 83, 84})
		printed = {int(row[0]): row[1] for row in markdown_rows(EXCERPTS / "switch-identification.md") if row[0].isdigit()}
		printed.update({int(row[2]): row[3] for row in markdown_rows(EXCERPTS / "switch-identification.md") if len(row) > 3 and row[2].isdigit()})
		self.assertEqual(set(printed), set(range(1, 41)))
		for address in range(1, 41):
			item = self.switches[address]
			self.assertEqual(item["availability"], "used", address)
			self.assertIs(item["normally_closed"], False, address)
			self.assertIn(f"`{printed[address]}`", item["physical"]["notes"], address)
		self.assertTrue(self.switches[33]["initial_active"])
		self.assertEqual({address for address in (81, 83) if self.switches[address]["availability"] == "unused"}, {81, 83})

	def test_switch_wiring_follows_the_strobe_and_return_arithmetic(self) -> None:
		for address in range(1, 41):
			wiring = self.switches[address]["wiring"]
			strobe, row = divmod(address - 1, 8)
			if address in (1, 2, 3, 6, 7, 8):
				self.assertEqual(wiring["control_connection"], "A4J3-2")
				self.assertEqual(wiring["return_connection"], f"A4J3-{9 + row}")
			else:
				self.assertEqual(wiring["control_connection"], f"A4J2-{strobe + 1}")
				self.assertEqual(wiring["return_connection"], f"A4J2-{8 + row}")

	def test_switch_test_shows_every_address_as_its_own_number(self) -> None:
		note = self.runtime["runtime"]["observations"]["runs"]["switch-test"]["note"]
		for address in range(1, 41):
			self.assertIn(f"{address}->{address}", note)

	def test_solenoid_translation_matches_the_printed_list_and_the_rom_test(self) -> None:
		printed = {int(row[0]): row[1] for row in markdown_rows(EXCERPTS / "solenoid-identification.md") if row[0].isdigit()}
		mapping = {int(key): value for key, value in self.runtime["runtime"]["observations"]["physical_service_solenoid_to_public"].items()}
		self.assertEqual(mapping, {1: 2, 2: 1, 3: 6, 4: 7, 5: 3, 6: 4, 7: 5, 8: 8, 9: 11, 10: 12, 11: 14, 12: 13, 13: 9, 14: 10, 15: 19, 16: 15, 17: 17, 18: 20, 19: 18})
		for physical, public in mapping.items():
			item = self.solenoids[public]
			self.assertIn({"namespace": "manual.self-test", "value": str(physical)}, item["aliases"])
			self.assertEqual(item["wiring"]["driver_transistor"], f"Q{physical}")
			if printed[physical] == "OPEN":
				self.assertIn(public, UNUSED_SOLENOIDS, public)
		for public, words in SOLENOID_WORDS.items():
			label = self.solenoids[public]["label"].lower()
			self.assertTrue(all(word in label for word in words), (public, label))
			self.assertEqual(self.solenoids[public]["availability"], "used")
		for public in UNUSED_SOLENOIDS:
			self.assertEqual(self.solenoids[public]["availability"], "unused", public)
		self.assertNotIn(16, self.solenoids)

	def test_the_two_continuous_outputs_have_no_load(self) -> None:
		seventeen, twenty = self.solenoids[17], self.solenoids[20]
		self.assertIn("GEN. ILLUM. RELAY", seventeen["physical"]["notes"])
		self.assertIn("7777777", twenty["physical"]["notes"])
		self.assertIn(curator.ROM_SOURCE, twenty["provenance"]["source_refs"])
		section = (EXCERPTS / "solenoid-driver-continuous-section.md").read_text(encoding="utf-8")
		self.assertIn("| 10 | PB7 [Y-R] | Q18 | a vertical line to `J5` pin 3 `N/U`, `J2` pin 15 `N/U` and `J3` pin 9 `N/U` |", section)

	def test_public_20_is_on_only_outside_play(self) -> None:
		runs = self.runtime["runtime"]["observations"]["runs"]
		self.assertIn("Public 20 is on", runs["gameplay"]["note"])
		seen = {name: [action["label"] for action in runs[name]["named_action_observations"] if re.search(r"solenoids \[[^\]]*\b20\b", action["label"])] for name in ("gameplay", "game-over-and-slam")}
		self.assertEqual(seen["gameplay"], [])
		# The last drain ends the game and the attract mode follows; the start of the second game cuts a pulse that is under way; the slam restarts the ROM.
		self.assertEqual([label.split(":")[0] for label in seen["game-over-and-slam"]],
			["ball 3 drains", "ball back on the outhole after game over", "credit button starts a second game", "slam sw8", "credit button after the slam"])

	def test_lamp_addresses_follow_the_decoder_and_the_connector_table(self) -> None:
		decoder = decoder_table()
		self.assertEqual(set(decoder), {*range(1, 16), *range(17, 32), *range(33, 48), *range(49, 64)})
		self.assertEqual(sorted(decoder.values()), list(range(1, 61)))
		connectors = connector_scr_table()
		q_to_public = {q: public for public, q in decoder.items()}
		listed: dict[int, list[str]] = {}
		for description, wire, jack, pin in lamp_list():
			public = q_to_public[connectors[(jack, pin)]]
			listed.setdefault(public, []).append(description)
			self.assertEqual(self.lamps[public]["wiring"]["drive_connection"], f"A5{jack}-{pin}", description)
			self.assertEqual(self.lamps[public]["wiring"]["drive_wire"], wire, description)
		self.assertEqual(len(lamp_list()), 56)
		self.assertTrue(all(len(rows) == 1 for rows in listed.values()))
		self.assertEqual(set(self.lamps), set(decoder))
		self.assertEqual(set(decoder) - set(listed), UNUSED_LAMPS)
		for public, q in decoder.items():
			self.assertEqual(self.lamps[public]["wiring"]["driver_transistor"], f"Q{q}")

	def test_the_transposable_scr_pairs(self) -> None:
		decoder = decoder_table()
		self.assertEqual((decoder[24], decoder[25]), (25, 24))
		self.assertEqual((decoder[42], decoder[58]), (41, 46))

	def test_lamp_names_follow_the_printed_rows(self) -> None:
		for public, letter in LETTER_LAMPS.items():
			lamp = self.lamps[public]
			self.assertIn(f"letter {letter}", lamp["label"].lower())
			self.assertEqual(lamp["physical"]["quantity"], 2)
		for public, words in BACKBOX_LAMPS.items():
			self.assertIn(words, self.lamps[public]["label"].lower())
			self.assertEqual(self.lamps[public]["spatial"]["reason"], "cabinet_or_service")
		for public in UNUSED_LAMPS:
			self.assertEqual(self.lamps[public]["availability"], "unused")
		outside = set(self.runtime["runtime"]["observations"]["lamp_addresses_driven_outside_self_test"])
		self.assertFalse(outside & UNUSED_LAMPS)
		self.assertTrue({9, 10, 25, 26, 41, 42, 57} <= outside)

	def test_flippers_two_per_side(self) -> None:
		for address in (46, 48):
			self.assertEqual(self.solenoids[address]["physical"]["quantity"], 2)
		for address in (1, 2):
			self.assertEqual(self.direct[address]["physical"]["quantity"], 2)
			self.assertIs(self.direct[address]["normally_closed"], True)
		self.assertEqual(self.solenoids[45]["kind"], "virtual")
		self.assertEqual(self.solenoids[47]["kind"], "virtual")

	def test_option_switches(self) -> None:
		self.assertEqual(set(self.dips), set(range(1, 33)))
		self.assertEqual({address for address, item in self.dips.items() if item["availability"] == "unused"}, {14, 24})
		self.assertIn("corrected", self.dips[8]["label"])
		self.assertIn("corrected", self.dips[22]["label"])

	def test_mechanisms_name_existing_devices_and_each_actuator_once(self) -> None:
		devices = {item["id"] for item in self.definition["inputs"] + self.definition["outputs"]}
		actuators = []
		for mechanism in self.definition["mechanisms"]:
			for reference in mechanism["actuators"] + mechanism["sensors"]:
				self.assertIn(reference, devices, mechanism["id"])
			actuators += mechanism["actuators"]
		self.assertEqual(len(actuators), len(set(actuators)))
		for relationship in self.definition["relationships"]:
			self.assertIn(relationship["source"], devices)
			self.assertIn(relationship["destination"], devices)

	def test_displays_match_the_pinned_dispst7_layout(self) -> None:
		layout = [(item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]]
		self.assertEqual(layout, [(0, 1, 7), (1, 9, 7), (2, 17, 7), (3, 25, 7), (4, 35, 2), (5, 38, 2)])

	def test_excerpts_are_pinned_and_present(self) -> None:
		count = 0
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				count += 1
				self.assertEqual(hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest(), excerpt["sha256"])
				if "image" in excerpt:
					self.assertEqual(hashlib.sha256((ROOT / excerpt["image"]).read_bytes()).hexdigest(), excerpt["image_sha256"])
		self.assertEqual(count, len(list(EXCERPTS.glob("*.md"))))

	def test_every_placement_is_validated_by_the_drawings_or_the_photographs(self) -> None:
		seed = curator.callout_seed()
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))["placements"]
		agreeing = {key for key, decision in decisions.items() if decision["agrees"]}
		self.assertEqual(set(decisions) - agreeing, {"device.lower-left-thumper-bumper.effect", "device.saucer-eject.effect", "device.top-left-bank-reset.effect"})
		photographs = {identifier for identifier, *_ in curator.PHOTOS}
		seen: set[str] = set()
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for item in device["spatial"].get("placements", []):
				self.assertNotIn(item["id"], seen)
				seen.add(item["id"])
				self.assertTrue(0 <= item["x"] <= 1 and 0 <= item["y"] <= 1, item["id"])
				self.assertEqual(item["provenance"]["status"], "validated", item["id"])
				refs = set(item["provenance"]["source_refs"])
				if curator.CALLOUT_SOURCE in refs:
					self.assertIn(item["id"], agreeing)
				else:
					self.assertTrue(photographs & refs, item["id"])
		self.assertIn("which the photographs validate", self.solenoids[10]["physical"]["notes"])
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual((report["format"], report["placement_count"], report["placement_statuses"]), ("pinmame-spatial-audit", len(seen), {"validated": len(seen)}))
		self.assertEqual(report["definition_sha256"], hashlib.sha256(DEFINITION_PATH.read_bytes()).hexdigest())
		self.assertEqual((report["unplaced_physical_devices"], report["unvalidated_placements"], report["open_conflicts"]), ([], [], []))
		self.assertEqual(set(report["table_lamp_defects"]), {"5", "6", "30", "37"})
		ids = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		for entry in report["projections"]:
			self.assertTrue(set(entry["devices"]) <= ids, entry["devices"])

	def test_placement_counts_follow_the_hardware(self) -> None:
		for address in range(1, 41):
			placed = self.switches[address]["spatial"]["status"] != "not_applicable"
			self.assertEqual(placed, address not in (1, 2, 3, 6, 7, 8), address)
		for address in (12, 13, 37):
			self.assertEqual((len(self.switches[address]["spatial"]["placements"]), self.switches[address]["physical"]["quantity"]), (2, 2), address)
		for address in (46, 48):
			self.assertEqual(len(self.solenoids[address]["spatial"]["placements"]), 2)
		inserts = {address: len(lamp["spatial"]["placements"]) for address, lamp in self.lamps.items() if "placements" in lamp["spatial"]}
		self.assertEqual({address for address, count in inserts.items() if count == 2}, {*LETTER_LAMPS, 5, 37, 53})
		self.assertEqual((len(inserts), sum(inserts.values())), (52, 62))
		named = {(item["x"], item["y"]) for lamp in self.lamps.values() for item in lamp["spatial"].get("placements", [])}
		self.assertEqual(len(named), 62)
		self.assertEqual(sum(key.startswith("insert.") for key in curator.REGISTER["positions"]), 62)

	def test_the_contacts_stand_at_the_holes_below_the_board(self) -> None:
		for address, side, coil in ((12, "left", 4), (13, "right", 5)):
			rear, front = self.switches[address]["spatial"]["placements"]
			self.assertEqual([rear["id"], front["id"]], [f"switch.{side}-slingshot.sensor", f"switch.{side}-slingshot.sensor-2"])
			arm = self.solenoids[coil]["spatial"]["placements"][0]
			self.assertTrue(rear["y"] < arm["y"] < front["y"], side)
		for address, name in ((4, "sw4"), (5, "sw5")):
			contact, target = self.switches[address]["spatial"]["placements"][0], curator.OBJECTS[name]
			self.assertTrue(0 < contact["x"] - target[0] < 0.05 and abs(contact["y"] - target[1]) < 0.01, name)

	def test_general_illumination_is_four_uncontrolled_strings(self) -> None:
		strings = {item["binding"]["device"]: item for item in self.definition["outputs"] if item["kind"] == "gi"}
		self.assertEqual({number: item["id"] for number, item in strings.items()},
			{1: "gi.general-illumination", 2: "gi.back-box-red-white", 3: "gi.back-box-orange-green", 4: "gi.coin-door"})
		self.assertEqual({item["binding"]["group"] for item in strings.values()}, {"physical.output.gi"})
		printed = {(f"A2{row[0][:2]}-{pin.strip()}"): (row[2].strip("-"), row[3]) for row in markdown_rows(EXCERPTS / "general-illumination.md") if row[0].startswith("J") for pin in row[1].split(",")}
		for number, item in strings.items():
			wiring = item["wiring"]
			self.assertEqual(printed[wiring["power_connection"]], (wiring["power_wire"], "GEN. ILL. BUS"), number)
			self.assertEqual(printed[wiring["return_connection"]][0], wiring["return_wire"], number)
		self.assertEqual({key for key, (_, text) in printed.items() if text == "GEN. ILL. BUS"}, {item["wiring"]["power_connection"] for item in strings.values()})
		census = {row[0]: int(row[1]) for row in markdown_rows(EXCERPTS / "playfield-illumination.md") if row[1].isdigit()}
		self.assertEqual(sorted(census.values()), [3, 10, 24])
		points = strings[1]["spatial"]["placements"]
		self.assertEqual((strings[1]["physical"]["quantity"], len(points)), (37, sum(census.values())))
		lamps = {(item["x"], item["y"]) for lamp in self.lamps.values() for item in lamp["spatial"].get("placements", [])}
		self.assertFalse(lamps & {(item["x"], item["y"]) for item in points})
		for number in (2, 3, 4):
			self.assertEqual(strings[number]["spatial"]["reason"], "cabinet_or_service")
			self.assertNotIn("quantity", strings[number]["physical"])

	def test_the_photo_register_is_pinned_and_refuses_a_moved_read(self) -> None:
		seed = load_json(curator.PHOTO_SEED_PATH)
		self.assertEqual(hashlib.sha256(curator.PHOTO_SEED_PATH.read_bytes()).hexdigest(), curator.PHOTO_SEED_SHA256)
		self.assertEqual(curator.REGISTER, playfield_register.evaluate(seed, curator.OBJECTS))
		self.assertEqual(len(seed["positions"]), 129)
		seed["pages"]["first-underside"]["reads"]["gi.center-button-rear"]["pixel"][0] += 100
		with self.assertRaises(ValueError):
			playfield_register.evaluate(seed, curator.OBJECTS)

	def test_the_register_loader_refuses_an_edit_and_an_unenclosed_position(self) -> None:
		weak = copy.deepcopy(load_json(curator.PHOTO_SEED_PATH))
		del weak["positions"]["gi.rear-right"]["extrapolation"]
		with tempfile.TemporaryDirectory() as temporary:
			path = Path(temporary) / "register.json"
			path.write_bytes(canonical_bytes(weak))
			with self.assertRaisesRegex(RuntimeError, "differ from the reviewed seed"):
				curator.load_register(path)
			with mock.patch.object(curator, "PHOTO_SEED_SHA256", hashlib.sha256(path.read_bytes()).hexdigest()), self.assertRaisesRegex(RuntimeError, "gi.rear-right"):
				curator.load_register(path)

	def test_the_build_refuses_a_placement_nothing_validates(self) -> None:
		with mock.patch.object(curator, "unvalidated_placements", return_value=["lamp.tilt.emitter"]), self.assertRaisesRegex(RuntimeError, "lamp.tilt"):
			curator.build_definition(ROOT)

	def test_every_hole_of_the_board_is_explained(self) -> None:
		holes = load_json(curator.PHOTO_SEED_PATH)["open_holes"]
		self.assertEqual(len(holes), 37)
		self.assertTrue(all(("position" in hole) != ("part" in hole) for hole in holes))
		named = [hole["position"] for hole in holes if "position" in hole]
		self.assertEqual(len(set(named)), 34)
		in_holes = {key for key in curator.REGISTER["positions"] if key.startswith(("gi.", "contact.", "flipper.")) and "-button-" not in key}
		self.assertEqual(in_holes, set(named))

	def test_photograph_sources_carry_the_register_digests(self) -> None:
		sources = {source.get("original_filename"): source for source in self.definition["sources"]}
		for key, page in load_json(curator.PHOTO_SEED_PATH)["pages"].items():
			if page.get("frame") == "table":
				continue
			source = sources[Path(page["path"]).name]
			self.assertEqual((source["id"], source["sha256"]), (curator.PAGE_SOURCES[key], page["image"]["sha256"]))

	def test_flipper_and_side_geometry(self) -> None:
		left, right = self.solenoids[48]["spatial"]["placements"], self.solenoids[46]["spatial"]["placements"]
		self.assertTrue(all(placement["x"] < 0.5 for placement in left) and all(placement["x"] > 0.5 for placement in right))
		# lower flipper first, upper second: the upper one is nearer the rear and further out
		self.assertLess(left[1]["y"], left[0]["y"])
		self.assertLess(left[1]["x"], left[0]["x"])
		self.assertGreater(right[1]["x"], right[0]["x"])

	def test_lamps_follow_the_printed_rows_not_the_tables_binding(self) -> None:
		import big_game_data as data
		def point(name):
			_, x, y, _ = data.OBJECTS[name]
			return (round(x / data.TABLE_WIDTH, 6), round(y / data.TABLE_HEIGHT, 6))
		def placed(address):
			return [(placement["x"], placement["y"]) for placement in self.lamps[address]["spatial"]["placements"]]
		self.assertEqual(placed(6), [point("l72")])
		self.assertEqual(placed(30), [point("l6")])
		self.assertEqual(placed(37), [point("l37"), point("l48")])
		self.assertEqual(placed(5), [point("l5"), point("l64")])
		self.assertEqual(placed(34), [point("l34")])
		self.assertEqual(placed(53), [point("l32"), point("l53")])
		self.assertEqual(self.lamps[53]["physical"]["quantity"], 2)
		self.assertEqual(self.lamps[5]["physical"]["quantity"], 2)
		self.assertEqual(self.lamps[37]["physical"]["quantity"], 2)

	def test_knowledge_note_states_the_translations_and_the_illumination(self) -> None:
		text = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		for phrase in ("1->2, 2->1, 3->6", "GEN. ILLUM. RELAY", "7777777", "16 * k + a + 1", "public 14, 15, 31 and 47", "Coverage: **author-ready**", "37 bulbs", "35,000 WHEN LIT"):
			self.assertIn(phrase, text)

	def test_no_other_machines_leak_into_the_artifacts(self) -> None:
		catalog = load_json(ROOT / "catalog/pinmame.json")
		forbidden = {machine["id"] for machine in catalog["machines"]} - {MACHINE_ID}
		# Short names of every other Stern driver, the family a copied sibling record would come from (other makers' names include plain words).
		forbidden |= {driver["id"] for driver in catalog["drivers"] if driver.get("machine_id") != MACHINE_ID and str(driver.get("machine_id", "")).startswith("stern.")}
		forbidden.discard("pinball")  # a driver name, and a word in every forum address
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		texts += [path.read_text(encoding="utf-8") for path in EXCERPTS.glob("*.md")]
		tokens = set()
		for text in texts:
			tokens |= set(re.findall(r"[a-z0-9][a-z0-9_.-]*[a-z0-9]", text))
		self.assertFalse(tokens & forbidden, sorted(tokens & forbidden)[:10])

	def test_sources_are_complete_and_scripts_are_pinned(self) -> None:
		sources = {source["id"]: source for source in self.definition["sources"]}
		for identifier in (curator.MANUAL_SOURCE, curator.CORRECTIONS_SOURCE, curator.SCHEMATIC_SOURCE, curator.SCRIPT_SOURCE, curator.OLD_SCRIPT_SOURCE, *curator.RUN_SOURCES.values()):
			self.assertIn(identifier, sources)
		self.assertEqual(sources[curator.SCRIPT_SOURCE]["sha256"], "828168766f0dcaf8e9f2bdf197ef8ac4a69550b2f3edc01d39be2832556097d1")
		self.assertEqual(sources[curator.OLD_SCRIPT_SOURCE]["sha256"], "89fc207c9329ec69100e5ed88d3fffd510e2bd73eae9de0a62f14ae87c4cf366")
		self.assertNotIn("known_working", sources[curator.OLD_SCRIPT_SOURCE])
		runs = {run["name"]: run["sha256"] for run in self.runtime["runtime"]["raw_runs"]}
		for name, identifier in curator.RUN_SOURCES.items():
			self.assertEqual(sources[identifier]["sha256"], runs[name])


class BigGameRetainedEvidenceTests(unittest.TestCase):
	"""Exact retained artifacts, checked only when the external roots are configured."""

	def test_harness_runs_reproduce_the_runtime_summary(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
		import summarize_big_game_runtime as summary
		self.assertEqual(canonical_bytes(summary.build(Path(root) / "big-game-1980" / "harness")), RUNTIME_PATH.read_bytes())

	def test_retained_table_extraction_and_coordinates(self) -> None:
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT is not set")
		import big_game_data as data
		from build_external_evidence_manifest import check_manifest
		from pinmame_game_defs.spatial import _item_point
		folder = Path(root) / curator.TABLE_RELATIVE
		self.assertEqual(hashlib.sha256((folder / curator.TABLE_FILENAME).read_bytes()).hexdigest(), curator.TABLE_SHA256)
		self.assertEqual(hashlib.sha256((folder / curator.TABLE_ARCHIVE_FILENAME).read_bytes()).hexdigest(), curator.TABLE_ARCHIVE_SHA256)
		extraction = Path(root) / curator.EXTRACTION_RELATIVE
		self.assertEqual(check_manifest(extraction, "biggame"), curator.EXTRACTION_MANIFEST_SHA256)
		self.assertEqual(hashlib.sha256((extraction / "script.vbs").read_bytes()).hexdigest(), curator.TABLE_SCRIPT_SHA256)
		bounds = json.loads((extraction / "gamedata.json").read_text(encoding="utf-8"))
		self.assertEqual((bounds["left"], bounds["top"], bounds["right"], bounds["bottom"]), (0.0, 0.0, data.TABLE_WIDTH, data.TABLE_HEIGHT))
		for name, (item_type, x, y, file) in data.OBJECTS.items():
			document = json.loads((extraction / "gameitems" / file).read_text(encoding="utf-8"))
			self.assertEqual(next(iter(document)), item_type, name)
			value = document[item_type]
			self.assertEqual(value["name"], name)
			self.assertEqual(_item_point(item_type, value)[:2], (x, y), name)
			if item_type == "Light":
				self.assertIs(value["is_bulb_light"], True, name)

	def test_drawing_callout_artifacts_match_their_manifest(self) -> None:
		manuals, reviews = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not manuals or not reviews:
			self.skipTest("PINMAME_MANUALS_ROOT and PINMAME_REVIEW_ARTIFACTS_ROOT are needed")
		from build_external_evidence_manifest import check_manifest
		seed = load_json(ROOT / curator.CALLOUT_SEED_PATH)
		self.assertEqual(check_manifest(Path(reviews) / seed["retained_artifacts"]["directory"], "biggame"), seed["retained_artifacts"]["manifest_sha256"])
		for page in seed["pages"].values():
			self.assertEqual(hashlib.sha256((Path(manuals) / page["image"]["path"]).read_bytes()).hexdigest(), page["image"]["sha256"])

	def test_photo_reads_and_output_trace_match_their_manifests(self) -> None:
		reviews, manuals, tables = (os.environ.get(f"PINMAME_{name}_ROOT") for name in ("REVIEW_ARTIFACTS", "MANUALS", "VPX_SOURCES"))
		if not reviews or not manuals or not tables:
			self.skipTest("the evidence roots are not set")
		from build_external_evidence_manifest import check_manifest
		seed = load_json(curator.PHOTO_SEED_PATH)
		folder = seed["retained_artifacts"]["path"].removeprefix("external:pinmame-review-artifacts/")
		self.assertEqual(check_manifest(Path(reviews) / folder, "biggame"), seed["retained_artifacts"]["manifest_sha256"])
		trace = next(source for source in self.definition_sources() if source["id"] == curator.ROM_SOURCE)
		self.assertIn(check_manifest(Path(reviews) / "big-game-1980/continuous-output-trace-2026-12-24", "biggame"), trace["locator"])
		roots = {"manuals": manuals, "vpx-sources": tables}
		for page in seed["pages"].values():
			root, path = page["path"].split(":", 1)
			self.assertEqual(hashlib.sha256((Path(roots[root]) / path).read_bytes()).hexdigest(), page["image"]["sha256"], path)
		for _, name, digest, *_ in curator.PHOTOS:
			self.assertEqual(hashlib.sha256((Path(manuals) / "by-machine" / MACHINE_ID / "photos/pinside" / name).read_bytes()).hexdigest(), digest, name)

	def definition_sources(self) -> list[dict]:
		return load_json(DEFINITION_PATH)["sources"]

	def test_retained_documents_match_their_pinned_hashes(self) -> None:
		root = os.environ.get("PINMAME_MANUALS_ROOT")
		if not root:
			self.skipTest("PINMAME_MANUALS_ROOT is not set")
		folder = Path(root) / "by-machine" / MACHINE_ID / "ipdb"
		for name, digest in ((curator.MANUAL_PDF, curator.MANUAL_SHA256), (curator.CORRECTIONS_PDF, curator.CORRECTIONS_SHA256), (curator.SCHEMATIC_PDF, curator.SCHEMATIC_SHA256),
				("photos/image-19.jpg", curator.CARD_PHOTO_SHA256), ("photos/image-4.jpg", curator.PLAYFIELD_PHOTO_SHA256), ("photos/image-12.jpg", curator.UPPER_PHOTO_SHA256)):
			self.assertEqual(hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest, name)


if __name__ == "__main__":
	unittest.main()

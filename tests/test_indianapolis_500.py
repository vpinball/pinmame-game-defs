from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import re
import sys
import unittest
from pathlib import Path
from typing import Callable
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import gi_video  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "indianapolis-500-1995.json"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "indianapolis-500-1995.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "indianapolis-500-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "indianapolis-500-1995.md"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "bally" / "indianapolis-500-1995.json"
REGISTER_SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "indianapolis-500-1995-photo-register.json"
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"

DRIVER_IDS = {"i500_11r", "i500_11b", "i500_10r"}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX = {12, 33, 67, 68, 71, 77, 78, 81, 82, 83, 84, 85, 86, 87, 88}
# i500GameData's inverted-switch mask as printed in src/wpc/sims/wpc/prelim/i500.c.
INVERTED_MASK = (0x00, 0x00, 0x00, 0x00, 0x1F, 0xE0, 0x27, 0x00, 0x00, 0x00, 0x00, 0x00)
PRINTED_SHADED = {41, 42, 43, 44, 45, 56, 57, 58, 61, 62, 63}


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def first_xy(device: dict) -> tuple[float, float]:
	placement = device["spatial"]["placements"][0]
	return placement["x"], placement["y"]


def jpeg_size(path: Path) -> tuple[int, int]:
	"""Width and height from a JPEG's frame header."""
	data = path.read_bytes()
	offset = 2
	while data[offset + 1] not in {0xC0, 0xC1, 0xC2}:
		offset += 2 + int.from_bytes(data[offset + 2:offset + 4], "big")
	return int.from_bytes(data[offset + 7:offset + 9], "big"), int.from_bytes(data[offset + 5:offset + 7], "big")


def mask_addresses(mask: tuple[int, ...]) -> set[int]:
	return {column * 10 + bit + 1 for column, value in enumerate(mask) for bit in range(8) if value >> bit & 1}


class IndianapolisFiveHundredTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gis = by_address(cls.definition, "outputs", "pinmame.output.gi")
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}

	def test_identity_and_honest_partial_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.indianapolis-500.1995", "Indianapolis 500", "Bally", 1995), (machine["id"], machine["name"], machine["manufacturer"], machine["year"]))
		self.assertEqual((2853, "Gr8l3-MDWr0", "physical_pinball"), (machine["ipdb_id"], machine["opdb_id"], machine["kind"]))
		coverage = self.definition["coverage"]
		self.assertEqual("partial", coverage["status"])
		self.assertEqual(["spatial_placement"], coverage["missing"])
		self.assertEqual("observed", coverage["dimensions"]["spatial_placement"])
		self.assertEqual("validated", coverage["dimensions"]["physical_wiring"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("pinmame.wpc-security", self.definition["controller"]["platform"])
		self.assertFalse(AUTHOR_READY_PATH.exists())

	def test_catalog_maps_exactly_the_three_drivers_here(self) -> None:
		catalog = load_json(CATALOG_PATH)
		mapped = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == "bally.indianapolis-500.1995"}
		self.assertEqual(DRIVER_IDS, mapped)
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertTrue(all(driver["physical_compatibility"] == "identical" for driver in self.definition["drivers"]))

	def test_the_full_input_space_is_enumerated(self) -> None:
		expected = set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119))
		self.assertEqual(expected, set(self.switches))
		self.assertEqual(set(range(1, 9)), set(self.dips))
		unused = {address for address, device in self.switches.items() if device["availability"] == "unused"}
		self.assertEqual(UNUSED_MATRIX | {117, 118}, unused)

	def test_opto_polarity_matches_the_re_derived_pinmame_mask(self) -> None:
		normalized = mask_addresses(INVERTED_MASK)
		self.assertEqual(PRINTED_SHADED | {66}, normalized)
		closed = {address for address, device in self.switches.items() if address in MATRIX_ADDRESSES and device.get("normally_closed")}
		self.assertEqual(normalized, closed)
		self.assertEqual(normalized, {address for address, device in self.switches.items() if device.get("physical", {}).get("switch_type") == "opto" and address < 100})

	def test_switch_66_is_an_opto_despite_the_unshaded_printed_cell(self) -> None:
		device = self.switches[66]
		self.assertEqual("A-20047", device["physical"]["part_number"])
		self.assertIn("manual.bally.indianapolis-500.1995.operations-manual", device["provenance"]["source_refs"])
		self.assertIn("Turbo Opto PCB Assembly", device["physical"]["notes"])
		self.assertIn("printing omission", device["physical"]["notes"])

	def test_fliptronic_inputs(self) -> None:
		for address in (112, 114, 116):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"])
			self.assertFalse(self.switches[address]["normally_closed"])
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"])
		for address in (111, 113, 115):
			self.assertEqual("leaf", self.switches[address]["physical"]["switch_type"])

	def test_always_closed_switch_and_the_table_defect_note(self) -> None:
		device = self.switches[24]
		self.assertEqual("constant", device["kind"])
		self.assertTrue(device["constant_active"])
		self.assertIn("defect in that table", device["physical"]["notes"])

	def test_the_output_space_is_enumerated_with_honest_kinds(self) -> None:
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.gis))
		kinds = {address: device["kind"] for address, device in self.solenoids.items()}
		self.assertEqual({17: "motor", 18: "motor"}, {address: kind for address, kind in kinds.items() if kind == "motor"})
		self.assertEqual({14, 15, 16, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28}, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(set(range(29, 33)) | set(range(37, 45)) | {49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		self.assertEqual({6, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50}, {address for address, device in self.solenoids.items() if device["availability"] == "unused"})
		self.assertEqual({67, 68, 85}, {address for address, device in self.lamps.items() if device["availability"] == "unused"})

	def test_fliptronic_outputs_keep_printed_circuit_numbers_and_diverter_routing(self) -> None:
		printed = {45: "29", 46: "30", 47: "31", 48: "32", 33: "33", 34: "34", 35: "35", 36: "36"}
		for address, number in printed.items():
			aliases = {alias["namespace"]: alias["value"] for alias in self.solenoids[address]["aliases"]}
			self.assertEqual(number, aliases["manual.address"], address)
		self.assertIn("Diverter", self.solenoids[35]["label"])
		self.assertIn("Diverter", self.solenoids[36]["label"])
		self.assertIn("A-19978", self.solenoids[36]["physical"]["assembly_part_number"])
		self.assertIn("power OR hold", self.solenoids[34]["physical"]["notes"])

	def test_lamps_18_and_27_follow_the_matrix_and_the_geometry(self) -> None:
		self.assertEqual("Turbo Wrench", self.lamps[18]["label"])
		self.assertEqual("Left Ramp Wrench", self.lamps[27]["label"])
		turbo_target = first_xy(self.switches[47])
		ramp_target = first_xy(self.switches[55])
		lamp18, lamp27 = first_xy(self.lamps[18]), first_xy(self.lamps[27])
		distance = lambda a, b: ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5  # noqa: E731
		self.assertLess(distance(lamp18, turbo_target), distance(lamp18, ramp_target))
		self.assertLess(distance(lamp27, ramp_target), distance(lamp27, turbo_target))

	def test_flipper_prose_describes_fliptronic_end_of_stroke(self) -> None:
		flippers = next(mechanism for mechanism in self.definition["mechanisms"] if mechanism["id"] == "mechanism.flippers")
		self.assertNotIn("opens the power path", flippers["behavior"])
		self.assertIn("end-of-stroke input", flippers["behavior"])
		turbo = next(mechanism for mechanism in self.definition["mechanisms"] if mechanism["id"] == "mechanism.turbo")
		self.assertNotIn("four balls in its quadrants", turbo["behavior"])
		self.assertNotIn("REV. 1.1", KNOWLEDGE_PATH.read_text(encoding="utf-8"))

	def test_lightup_leds_are_projected_onto_their_target_faces(self) -> None:
		for lamps, target in (((71, 72, 73, 74), 56), ((75, 76, 77, 78), 57), ((81, 82, 83, 84), 58)):
			for address in lamps:
				self.assertEqual(first_xy(self.switches[target]), first_xy(self.lamps[address]))
				self.assertEqual("A-19823", self.lamps[address]["physical"]["assembly_part_number"])

	def test_geometric_ordering(self) -> None:
		xy = {address: first_xy(device) for address, device in self.switches.items() if device["spatial"]["status"] != "not_applicable"}
		self.assertLess(xy[72][0], xy[74][0])
		self.assertLess(xy[74][0], xy[73][0])
		self.assertGreater(xy[74][1], xy[72][1])
		self.assertLess(xy[51][0], xy[52][0])
		self.assertLess(xy[52][0], xy[53][0])
		self.assertLess(xy[28][1], xy[31][1])
		self.assertLess(xy[31][1], xy[32][1])
		self.assertLess(xy[15][0], xy[16][0])
		self.assertLess(xy[17][0], xy[18][0])
		self.assertLess(xy[26][0], xy[27][0])
		self.assertLess(first_xy(self.solenoids[47])[0], first_xy(self.solenoids[45])[0])
		self.assertGreater(first_xy(self.solenoids[33])[0], 0.85)
		upper, lower = (placement["y"] for placement in self.solenoids[27]["spatial"]["placements"])
		self.assertLess(upper, lower)

	def test_race_track_bulbs_are_placed_on_gi_string_2(self) -> None:
		import curate_indianapolis_500 as curator

		gi = self.gis[1]
		raised = curator.raised_parts()
		bulbs = {placement["id"]: placement for placement in gi["spatial"]["placements"]}
		self.assertEqual({19, 20, 21, 22}, set(curator.RACE_TRACK_BULBS))
		raised_units = 952 / 20.25
		for number, part in curator.RACE_TRACK_BULBS.items():
			bulb, item = bulbs[f"gi.string-2.emitter.{number}"], (raised["parts"] | raised["unconfirmed"])[part]
			self.assertEqual((item["x"], item["y"]), (bulb["x"], bulb["y"]))
			# Only one bulb passes the camera check.
			self.assertEqual("validated" if number == 19 else "observed", bulb["provenance"]["status"])
			# The fixtures stand in front of the track, above the playfield.
			self.assertGreater(bulb["y"], self.solenoids[18]["spatial"]["placements"][0]["y"])
			self.assertGreater(item["height"] / raised_units, 4)
		self.assertIn("ORG and ORG/WHT", gi["physical"]["notes"])
		self.assertIn("Emitters 19-22 are those 4 bulbs, on top of the 13 sockets in the playfield", gi["physical"]["notes"])
		# The split between the strings is provisional, so no string claims a bulb total.
		for address in (0, 1, 2):
			self.assertNotIn("quantity", self.gis[address]["physical"])
		# The track lies level above the playfield: the assembly page's round end is its front, not a top.
		track = next(mechanism for mechanism in self.definition["mechanisms"] if mechanism["id"] == "mechanism.race-track")
		for prose in (track["behavior"], self.solenoids[18]["physical"]["notes"], KNOWLEDGE_PATH.read_text(encoding="utf-8")):
			self.assertIn("flat, level", prose)
			self.assertNotIn("upright arched", prose)
		for address in (3, 4):
			self.assertIn("only an inference", self.gis[address]["physical"]["notes"])
			self.assertEqual(["cabinet.insert-panel"], self.gis[address]["roles"])
		self.assertEqual("B-9362-R-3", self.solenoids[12]["physical"]["assembly_part_number"])

	def test_only_unproven_strings_and_places_are_observed(self) -> None:
		import curate_indianapolis_500 as curator

		statuses = {}
		ids = []
		loose = set()
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			statuses[(device["binding"]["group"], device["binding"]["device"])] = spatial["status"]
			for placement in spatial["placements"]:
				ids.append(placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				if placement["provenance"]["status"] == "observed":
					loose.add(placement["id"])
		self.assertEqual(len(ids), len(set(ids)))
		observed = {key for key, status in statuses.items() if status == "observed"}
		expected = {("pinmame.output.gi", 0), ("pinmame.output.gi", 1), ("pinmame.output.gi", 2)}
		self.assertEqual(expected, observed)
		without_string = {f"gi.string-1.emitter.{number}" for number in (1, 3, 4, 7, 8, 9, 10)} | {f"gi.string-2.emitter.{number}" for number in (13, 14, 15)} | {"gi.string-3.emitter.20"}
		self.assertEqual(without_string, {name for name, item in curator.gi_strings().items() if item["string"] is None})
		self.assertEqual(without_string | {f"gi.string-2.emitter.{number}" for number in (20, 21, 22)}, loose)
		self.assertEqual({"cabinet_or_service"}, {self.gis[3]["spatial"]["reason"], self.gis[4]["spatial"]["reason"]})
		self.assertEqual((11, 17, 13), tuple(len(self.gis[address]["spatial"]["placements"]) for address in (0, 1, 2)))

	def test_photo_register_measures_every_socket_and_explains_every_hole(self) -> None:
		import curate_indianapolis_500 as curator
		import playfield_register

		seed = load_json(REGISTER_SEED_PATH)
		register = curator.photo_register()
		self.assertEqual(38, len(register["positions"]))
		self.assertTrue(all(item["enclosed"] for item in register["positions"].values()))
		placements = {placement["id"]: placement for address in (0, 1, 2) for placement in self.gis[address]["spatial"]["placements"]}
		for number in curator.RACE_TRACK_BULBS:
			del placements[f"gi.string-2.emitter.{number}"]
		self.assertEqual(set(register["positions"]) - {"switch.matrix-54.sensor"}, set(placements))
		for name, placement in placements.items():
			self.assertEqual((register["positions"][name]["x"], register["positions"][name]["y"]), (placement["x"], placement["y"]), name)
		# Every socket stands in a hole of its own, and the census leaves no hole without a name.
		self.assertEqual(37, len({(placement["x"], placement["y"]) for placement in placements.values()}))
		self.assertEqual(53, len(register["open_holes"]))
		self.assertEqual(15, sum("part" in hole for hole in register["open_holes"]))
		# The Ten Point leaf switch stands in the hole under the table's wall, seen on two photographs.
		sensor = register["positions"]["switch.matrix-54.sensor"]
		self.assertEqual({"bare", "rear-right", None}, {check.get("page") for check in sensor["checks"]})
		self.assertTrue(all(check["enclosed"] for check in sensor["checks"] if "page" in check))
		self.assertLess(playfield_register.distance(first_xy(self.switches[54]), (sensor["x"], sensor["y"])), 0.005)
		self.assertEqual("validated", self.switches[54]["spatial"]["status"])
		# Every socket has a photographed bulb: a pixel read, or a description tied to one photograph.
		described = {name for name, item in register["positions"].items() if name.startswith("gi.") and not {"lit", "rear-right"} & {check.get("page") for check in item["checks"]}}
		self.assertEqual(described, set(seed["bulbs_without_read"]))
		self.assertEqual(6, len(described))
		dark = copy.deepcopy(seed)
		for name, item in dark["positions"].items():
			if name.startswith("gi."):
				item["checks"] = [check for check in item["checks"] if check["page"] == "bare"]
		with self.assertRaisesRegex(RuntimeError, "without a photographed bulb"):
			curator.photo_register(dark)
		# A description needs its own photograph, its digest and what it shows.
		other = seed["bulbs_without_read"]["gi.string-1.emitter.8"]
		for change in (None, {"seen": " "}, {"path": other["path"], "sha256": other["sha256"]}, {"sha256": other["sha256"]}):
			dark = copy.deepcopy(seed)
			if change is None:
				del dark["bulbs_without_read"]["gi.string-3.emitter.26"]
			else:
				dark["bulbs_without_read"]["gi.string-3.emitter.26"].update(change)
			with self.assertRaisesRegex(RuntimeError, "gi.string-3.emitter.26"):
				curator.photo_register(dark)
		# A socket measured beside its hole is refused, however near.
		beside = copy.deepcopy(seed)
		beside["pages"]["scan"]["reads"]["h45"]["pixel"][1] += 4
		with self.assertRaisesRegex(RuntimeError, "beside the hole"):
			curator.photo_register(beside)
		# The flat picture spans the whole table, so its size is the coordinate frame.
		self.assertEqual((1024, 2048), tuple(seed["pages"]["scan"]["image"][key] for key in ("width", "height")))
		# A moved bulb or hole read, a socket without a photograph and a census that hides or doubles a socket are refused.
		for page, read, shift in (("bare", "W08", 40), ("lit", "L28", 40), ("rear-right", "leaf", 80)):
			moved = copy.deepcopy(seed)
			moved["pages"][page]["reads"][read]["pixel"][0] += shift
			with self.assertRaises(ValueError, msg=read):
				curator.photo_register(moved)
		moved = copy.deepcopy(seed)
		moved["pages"]["rear-right"]["reads"]["leaf"]["pixel"][0] += 45
		with self.assertRaisesRegex(RuntimeError, "outside its hole"):
			curator.photo_register(moved)
		unchecked = copy.deepcopy(seed)
		unchecked["positions"]["switch.matrix-54.sensor"]["checks"] = [{"object": "sw54"}]
		with self.assertRaises(ValueError):
			curator.photo_register(unchecked)
		(index,) = [index for index, hole in enumerate(seed["open_holes"]) if hole.get("position") == "gi.string-2.emitter.17"]
		for change in ({"part": "no socket"}, {"position": "gi.string-2.emitter.18"}):
			contradicted = copy.deepcopy(seed)
			contradicted["open_holes"][index] = {key: contradicted["open_holes"][index][key] for key in ("page", "pixel")} | change
			with self.assertRaises((RuntimeError, ValueError)):
				curator.photo_register(contradicted)

	def test_photo_register_is_the_one_checked_against_the_photographs(self) -> None:
		import curate_indianapolis_500 as curator

		self.assertEqual(load_json(REGISTER_SEED_PATH), curator.register_seed())
		other = "indianapolis-500/gi-photos/4ea99fff0b19.jpg"
		changes = (
			lambda seed: seed["pages"]["lit"]["image"].update(path=other),
			lambda seed: seed["pages"]["rear-right"]["reads"]["leaf"]["pixel"].__setitem__(0, 1405),
			lambda seed: seed["bulbs_without_read"]["gi.string-3.emitter.26"].update(seen="no bulb and no glow"),
		)
		for change in changes:
			seed = load_json(REGISTER_SEED_PATH)
			change(seed)
			with mock.patch.object(curator, "load_json", return_value=seed), self.assertRaisesRegex(RuntimeError, "checked against the photographs"):
				curator.photo_register()

	def test_gi_strings_follow_the_feeds_seen_at_the_right_edge(self) -> None:
		import curate_indianapolis_500 as curator

		points = {(placement["x"], placement["y"]): address for address in (0, 1, 2) for placement in self.gis[address]["spatial"]["placements"]}
		# The front end of the right wood island and both holes in the right wood edge, by place.
		self.assertEqual([1, 1, 1], [points[place] for place in ((0.859, 0.41), (0.958, 0.458), (0.929, 0.501))])
		self.assertLessEqual(curator.GI_ORANGE_FED, set(curator.GI_HOLES[1].values()))
		# Swapping one of them with a socket of the lower string, or with its neighbour on the same string, is refused.
		for first, second in (("gi.string-2.emitter.17", "gi.string-3.emitter.11"), ("gi.string-2.emitter.17", "gi.string-2.emitter.18")):
			swapped = load_json(REGISTER_SEED_PATH)
			positions = swapped["positions"]
			positions[first], positions[second] = positions[second], positions[first]
			for hole in swapped["open_holes"]:
				if "position" in hole:
					hole["position"] = {first: second, second: first}.get(hole["position"], hole["position"])
			with self.assertRaisesRegex(RuntimeError, "stands in hole"):
				curator.photo_register(swapped)
		self.assertIn("(10, 17, 18)", self.gis[1]["physical"]["notes"])
		self.assertIn("lights 17 with Light38 and 18 with Light37, from its GIB collection", self.gis[1]["physical"]["notes"])
		for address in (0, 1, 2):
			self.assertIn("The count is provisional", self.gis[address]["physical"]["notes"])

	def test_gi_strings_follow_the_filmed_light_show(self) -> None:
		import curate_indianapolis_500 as curator
		import gi_video

		seed = load_json(curator.GI_VIDEO_SEED_PATH)
		# The sign comes from the ROM: public 0, 1 and 2 go dark in that order, and the longer show starts over.
		longer, shorter = seed["rom"]["show"]
		self.assertEqual([0, 1, 2] * 4, [string for string, _, _ in longer])
		self.assertEqual([0, 1, 2], [string for string, _, _ in shorter][:3])
		for clip_id, (start, end), show in (("machine-1", (413, 416.2), longer), ("machine-2", (667.6, 668.5), shorter[1:]), ("machine-2", (702, 704), shorter)):
			steps = seed["clips"][clip_id]["measured"]["crossings"]
			first = {}
			for name, items in steps.items():
				for time, lit in items:
					if not lit and start < time < end:
						first.setdefault(name, time)
			order = sorted(first, key=first.get)
			self.assertEqual([f"string_{string + 1}" for string, _, _ in show][:len(order)], order, clip_id)
			for name, (_, begin, _) in zip(order, show):
				self.assertAlmostEqual(begin - show[0][1], first[name] - first[order[0]], delta=0.25, msg=clip_id)
		# The round of the longer show takes as long in the recording as in the run.
		(round_start, again) = [time for time, lit in seed["clips"]["machine-1"]["measured"]["crossings"]["string_2"] if not lit and time < 417]
		self.assertAlmostEqual(longer[4][1] - longer[1][1], again - round_start, delta=0.1)
		# Both recordings read the traced sockets as their wires show, also the one that is no reference.
		for clip_id, clip in seed["clips"].items():
			self.assertTrue(gi_video.reads_traced_sockets(seed, clip), clip_id)
			for number in (10, 18):
				self.assertEqual(2, gi_video.string_of(seed, clip["measured"]["readings"][f"gi.string-2.emitter.{number}"]))
		strings = curator.gi_strings()
		self.assertEqual(26, sum(item["string"] is not None for item in strings.values()))
		for name, item in strings.items():
			if item["string"]:
				self.assertGreaterEqual(len(item["clips"]) + bool(item["traced"]), 2, name)
		# The socket beside LIGHT LOCK left string 3 for string 1; its first identifier is gone.
		self.assertEqual({"machine-1": 1, "machine-2": 1}, strings["gi.string-1.emitter.13"]["clips"])
		self.assertNotIn("gi.string-3.emitter.12", strings)

	def test_a_reading_that_contradicts_the_record_is_refused(self) -> None:
		import curate_indianapolis_500 as curator

		original = curator.load_json

		def refused(change, message: str) -> None:
			def changed(path: Path) -> dict:
				data = original(path)
				if path == curator.GI_VIDEO_SEED_PATH:
					change(data)
				return data

			with mock.patch.object(curator, "load_json", side_effect=changed), self.assertRaisesRegex(RuntimeError, message):
				curator.gi_strings()

		def other_string(seed: dict) -> None:
			for clip in seed["clips"].values():
				clip["measured"]["readings"]["gi.string-3.emitter.5"]["shares"] = {"string_1": 0.9, "string_2": 0.1, "string_3": 0.0}

		refused(other_string, "the recordings contradict")
		refused(lambda seed: seed["sockets"]["gi.string-3.emitter.5"]["xy"].__setitem__(0, 0.2), "other places")
		refused(lambda seed: seed["sockets"]["gi.string-3.emitter.5"].update(traced=2), "traced sockets")
		# One machine's reading alone leaves the socket open.
		def one_witness(path: Path) -> dict:
			data = original(path)
			if path == curator.GI_VIDEO_SEED_PATH:
				del data["clips"]["machine-2"]["measured"]["readings"]["gi.string-3.emitter.5"]
			return data

		with mock.patch.object(curator, "load_json", side_effect=one_witness):
			self.assertIsNone(curator.gi_strings()["gi.string-3.emitter.5"]["string"])
			(placement,) = [item for item in curator.gi_placements(2)["placements"] if item["id"] == "gi.string-3.emitter.5"]
			self.assertEqual("observed", placement["provenance"]["status"])

	def test_raised_parts_stand_where_the_cameras_put_them(self) -> None:
		import curate_indianapolis_500 as curator

		raised = curator.raised_parts()
		parts = raised["parts"]
		gate, hub = parts["ramp gate, axle"], parts["race track, middle of the hub ring"]
		self.assertEqual((gate["x"], gate["y"]), first_xy(self.switches[75]))
		self.assertEqual((hub["x"], hub["y"]), first_xy(self.solenoids[18]))
		for device in (self.switches[75], self.solenoids[18]):
			self.assertEqual("validated", device["spatial"]["status"])
			self.assertIn("located on two photographs", device["physical"]["notes"])
		# The caps and the gate's trigger, of which no camera knows anything, come out at the table's objects.
		self.assertEqual(set(curator.CAMERA_CHECKS), {item["object"] for item in parts.values() if "object" in item})
		self.assertEqual(curator.CAMERA_CHECKS["Bumper Bumper2"], curator.SOLENOID_POSITIONS[9][0])
		self.assertEqual(curator.CAMERA_CHECKS["Bumper Bumper3"], curator.SOLENOID_POSITIONS[10][0])
		# Each unconfirmed bulb fails a term for a reason the numbers show.
		limit = load_json(curator.CAMERA_SEED_PATH)["pixel_limit"]
		self.assertEqual(3, len(raised["unconfirmed"]))
		for name, item in raised["unconfirmed"].items():
			self.assertEqual("enclose" in item["reason"], item["beyond_hull"] > 0, name)
			self.assertEqual("limit" in item["reason"], item["largest_pixels"] > limit, name)

	def test_raised_parts_refuse_a_moved_read(self) -> None:
		import curate_indianapolis_500 as curator

		original = curator.load_json

		def build(change: Callable[[dict], None]) -> None:
			def changed(path: Path) -> dict:
				data = original(path)
				if path == curator.CAMERA_SEED_PATH:
					change(data)
				return data

			with mock.patch.object(curator, "load_json", side_effect=changed):
				curator.raised_parts()

		def moved(photo: str, read: str, shift: int) -> Callable[[dict], None]:
			def change(seed: dict) -> None:
				seed["photos"][photo]["reads"][read][0] += shift
			return change

		def promoted(seed: dict) -> None:
			seed["parts"]["right fixture, right bulb"] = {"reads": seed["unconfirmed"].pop("right fixture, right bulb")["reads"]}

		def demoted(seed: dict) -> None:
			seed["unconfirmed"]["left fixture, left bulb"] = {**seed["parts"].pop("left fixture, left bulb"), "reason": "The controls do not enclose it."}

		for change, error, message in (
			(moved("lit", "race track, middle of the hub ring", 8), RuntimeError, "race-track-motor.effect stands beside"),
			(moved("overview", "ramp gate, left end of the axle", 8), RuntimeError, "matrix-75.sensor stands beside"),
			(moved("lit", "front jet bumper, top of its cap", -90), ValueError, "front jet bumper"),
			(promoted, ValueError, "outside the controls"),
			(demoted, RuntimeError, "belongs to the confirmed parts"),
		):
			with self.assertRaisesRegex(error, message):
				build(change)

	def test_socket_numbers_follow_the_table_lights(self) -> None:
		import curate_indianapolis_500 as curator

		seed = load_json(REGISTER_SEED_PATH)
		sockets = curator.gi_light_sockets(seed)
		reads = {name: item["read"] for name, item in seed["positions"].items()}
		kept = set()
		for address, lights in curator.GI_LIGHTS.items():
			for number, (light, _, _) in enumerate(lights, start=1):
				name = f"gi.string-{address + 1}.emitter.{number}"
				# Three sockets of the other strings have their light in the lower string's collection.
				if light in sockets and sockets[light] not in (curator.GI_ORANGE_FED - {"h28"}) | {"h22"}:
					self.assertEqual(sockets[light], reads[name], light)
					kept.add(name)
				else:
					self.assertNotIn(name, reads, light)
		self.assertEqual({"Light35": "h22", "Light37": "h30", "Light38": "h29"}, {light: hole for light, hole in sockets.items() if hole in {"h22", "h29", "h30"}})
		# Every other socket has a number after the table's.
		for name in set(reads) - kept - {"switch.matrix-54.sensor"}:
			address, number = int(name.split("-")[1][0]) - 1, int(name.rsplit(".", 1)[1])
			self.assertGreater(number, len(curator.GI_LIGHTS[address]), name)

	def test_every_used_actuator_belongs_to_a_mechanism(self) -> None:
		actuators = {actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]}
		coils = {device["id"] for address, device in self.solenoids.items() if device["kind"] in {"coil", "motor"} and device["availability"] == "used"}
		self.assertEqual(set(), coils - actuators)
		ids = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertEqual(set(), set(mechanism["actuators"] + mechanism["sensors"]) - ids, mechanism["id"])

	def test_sources_carry_hashed_excerpts_without_local_paths(self) -> None:
		text = json.dumps(self.definition)
		self.assertNotIn("E:/", text)
		self.assertNotIn("C:\\", text)
		for source_id in ("manual.bally.indianapolis-500.1995.operators-handbook", "manual.bally.indianapolis-500.1995.operations-manual"):
			excerpts = self.sources[source_id]["excerpts"]
			self.assertTrue(excerpts)
			for excerpt in excerpts:
				self.assertEqual(excerpt["sha256"], hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest())
				self.assertEqual(excerpt["image_sha256"], hashlib.sha256((ROOT / excerpt["image"]).read_bytes()).hexdigest())
				self.assertTrue(excerpt["reviewed"])

	def test_no_catalog_or_other_machine_identifier_leaks_into_the_artifacts(self) -> None:
		# The curator was modelled on another WPC-Security curator; forbid every other machine's
		# driver ids so inherited prose cannot survive unnoticed.
		catalog = load_json(CATALOG_PATH)
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != "bally.indianapolis-500.1995"}
		artifacts = DEFINITION_PATH.read_text(encoding="utf-8") + KNOWLEDGE_PATH.read_text(encoding="utf-8") + SPATIAL_REPORT_PATH.read_text(encoding="utf-8")
		tokens = set(re.findall(r"[a-z0-9]+_[a-z0-9]+", artifacts))
		self.assertEqual(set(), tokens & foreign)
		self.assertNotIn("wcsGameData", artifacts)

	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_indianapolis_500 as curator
		from pinmame_game_defs.jsonio import canonical_bytes

		expected = canonical_bytes(curator.build())
		self.assertEqual(expected, canonical_bytes(curator.build()))
		self.assertEqual(expected, DEFINITION_PATH.read_bytes())
		self.assertEqual(expected, SEED_PATH.read_bytes())
		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_refuses_drift(self) -> None:
		import tempfile
		import shutil

		import curate_indianapolis_500 as curator

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			for path in (DEFINITION_PATH, SEED_PATH, SPATIAL_REPORT_PATH, SPATIAL_REPORT_PATH.with_suffix(".md")):
				target = root / path.relative_to(ROOT)
				target.parent.mkdir(parents=True, exist_ok=True)
				shutil.copyfile(path, target)
			curator.check(root)
			drifted = root / DEFINITION_PATH.relative_to(ROOT)
			drifted.write_bytes(drifted.read_bytes().replace(b"Turbo Index", b"Turbo lndex", 1))
			with self.assertRaises(RuntimeError):
				curator.check(root)

	def test_pinned_pinmame_declares_the_mask_and_flipper_hardware(self) -> None:
		from pinmame_game_defs.workspace import resolve_working_root

		checkout = os.environ.get("PINMAME_SOURCE_ROOT")
		candidates = [Path(checkout)] if checkout else []
		working_root = resolve_working_root(ROOT)
		if working_root is not None:
			candidates.append(working_root / "source-checkouts" / "pinmame")
		source = next((path / "src/wpc/sims/wpc/prelim/i500.c" for path in candidates if (path / "src/wpc/sims/wpc/prelim/i500.c").is_file()), None)
		if source is None:
			self.skipTest("pinned PinMAME checkout is not available")
		text = source.read_text(encoding="utf-8", errors="replace")
		self.assertIn("{ 0x00, 0x00, 0x00, 0x00, 0x1f, 0xe0, 0x27, 0x00, 0x00, 0x00, 0x00, 0x00}", text)
		self.assertIn("FLIP_SW(FLIP_L | FLIP_U) | FLIP_SOL(FLIP_L | FLIP_UR)", text)
		self.assertIn("GEN_WPCSECURITY", text)
		self.assertNotIn("wpc_set_fastflip_addr", text)


class IndianapolisFiveHundredRetainedEvidenceTests(unittest.TestCase):
	def _root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not set")
		return Path(value)

	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_indianapolis_500 as curator

		curator.verify_extraction_manifest(self._root("PINMAME_VPX_SOURCES_ROOT"))

	def test_retained_table_and_script_hashes(self) -> None:
		import curate_indianapolis_500 as curator

		root = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "indianapolis-500-1995"
		self.assertEqual(curator.TABLE_SHA256, hashlib.sha256((root / "source" / "Indianapolis_500_VPX_1.1_RTM.vpx").read_bytes()).hexdigest())
		script = (root / "extracted-vpxtool" / "script.vbs").read_bytes()
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256(script).hexdigest())
		text = script.decode("latin-1")
		# Claims the definition makes about the script, checked against the script itself.
		self.assertIn("Controller.Switch(24) = 0", text)
		self.assertIn('Const cGameName = "i500_11r"', text)
		self.assertIn("InitSwitches Array(42, 43, 44, 45)", text)
		self.assertIn('SolCallback(36) = "SolDiverterHold"', text)
		self.assertNotRegex(text, r"(?m)^\s*SolCallback\((35|17|33|34)\)")
		self.assertIn("RightFlipper.RotateToEnd:RightFlipper2.RotateToEnd", text)

	def test_retained_reconciliation_hashes(self) -> None:
		report = load_json(SPATIAL_REPORT_PATH)["manual_reconciliation"]
		root = self._root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "indianapolis-500"
		self.assertEqual(report["artifact_sha256"], hashlib.sha256((root / "manual-reconciliation.md").read_bytes()).hexdigest())
		for uri, digest in report["overlay_images"].items():
			name = uri.rsplit("/", 1)[1]
			self.assertEqual(digest, hashlib.sha256((root / name).read_bytes()).hexdigest(), name)

	def test_retained_table_lights_are_all_listed(self) -> None:
		import curate_indianapolis_500 as curator
		import playfield_register

		extraction = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "indianapolis-500-1995" / "extracted-vpxtool"
		collections = {item["name"]: set(item["items"]) for item in load_json(extraction / "collections.json")}
		lights = {path.stem.removeprefix("Light."): load_json(path)["Light"] for path in sorted((extraction / "gameitems").glob("Light.*.json"))}
		for address, listed in curator.GI_LIGHTS.items():
			members = {
				item: (light["center"]["x"] / 952, light["center"]["y"] / 2162)
				for item, light in lights.items() if light["name"] in collections[curator.GI_COLLECTIONS[address]] and light["show_bulb_mesh"]
			}
			for item, x, y in listed:
				self.assertAlmostEqual(0, playfield_register.distance(members[item], (x, y)), places=5, msg=item)
			# Every light that is not listed stands beside one that is.
			for item, point in members.items():
				self.assertLess(min(playfield_register.distance(point, (x, y)) for _, x, y in listed), 0.02, item)

	def test_retained_photographs_match_the_register(self) -> None:
		seed = load_json(REGISTER_SEED_PATH)
		roots = {"review-artifacts": self._root("PINMAME_REVIEW_ARTIFACTS_ROOT"), "vpx-sources": self._root("PINMAME_VPX_SOURCES_ROOT")}
		for name, page in seed["pages"].items():
			path = roots[page["image"]["root"]] / page["image"]["path"]
			self.assertEqual(page["image"]["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), name)
			self.assertEqual((page["image"]["width"], page["image"]["height"]), jpeg_size(path), name)
		for name, bulb in seed["bulbs_without_read"].items():
			self.assertEqual(bulb["sha256"], hashlib.sha256((roots["review-artifacts"] / bulb["path"]).read_bytes()).hexdigest(), name)
		folder = roots["review-artifacts"] / seed["retained_artifacts"]["directory"]
		self.assertEqual(seed["retained_artifacts"]["manifest_sha256"], hashlib.sha256((folder / "manifest.json").read_bytes()).hexdigest())
		for item in load_json(folder / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], hashlib.sha256((folder / item["path"]).read_bytes()).hexdigest(), item["path"])

	def test_retained_recordings_read_as_the_seed_says(self) -> None:
		import curate_indianapolis_500 as curator

		root = self._root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if importlib.util.find_spec("numpy") is None:
			self.skipTest("numpy is not installed")
		self.assertEqual(2, curator.verify_recordings(root))

	def test_retained_scan_has_a_drilled_hole_centred_on_every_read(self) -> None:
		import pymupdf

		seed = load_json(REGISTER_SEED_PATH)
		page = seed["pages"]["scan"]
		scan = pymupdf.Pixmap(str(self._root("PINMAME_VPX_SOURCES_ROOT") / page["image"]["path"]))
		samples, width, size = scan.samples, scan.width, scan.n

		def dark(x: int, y: int) -> bool:
			return max(samples[(y * width + x) * size:(y * width + x) * size + 3]) < 25

		for name, item in seed["positions"].items():
			x, y = page["reads"][item["read"]]["pixel"]
			hole: set[tuple[int, int]] = set()
			queue = [(int(x), int(y))]
			while queue and len(hole) < 1000:
				point = queue.pop()
				if point not in hole and dark(*point):
					hole.add(point)
					queue += [(point[0] + dx, point[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
			self.assertTrue(300 < len(hole) < 500, f"{name}: {len(hole)} dark pixels")
			columns, rows = zip(*hole)
			self.assertLessEqual(abs((min(columns) + max(columns) + 1) / 2 - x), 1, name)
			self.assertLessEqual(abs((min(rows) + max(rows) + 1) / 2 - y), 1, name)

	def test_retained_manual_hashes(self) -> None:
		import curate_indianapolis_500 as curator

		root = self._root("PINMAME_MANUALS_ROOT") / "by-machine" / "bally.indianapolis-500.1995"
		self.assertEqual(curator.HANDBOOK_SHA256, hashlib.sha256((root / "Indianapolis_500_OPS.pdf").read_bytes()).hexdigest())
		self.assertEqual(curator.MANUAL_SHA256, hashlib.sha256((root / "ipdb-2853" / "indy500manualfull.original-scan.pdf").read_bytes()).hexdigest())


class ThreeStringReadingTests(unittest.TestCase):
	RULE = {"rule": {"coverage": 0.06, "margin": 0.25}}

	def read(self, *shares: float, coverage: float = 0.5) -> int | None:
		return gi_video.string_of(self.RULE, {"shares": {f"string_{index}": share for index, share in enumerate(shares, start=1)}, "coverage": coverage})

	def test_one_string_must_give_nearly_all_the_light(self) -> None:
		self.assertEqual([1, 2, 3], [self.read(0.8, 0.1, 0.1), self.read(0.0, 0.75, 0.25), self.read(0.05, 0.05, 0.9)])
		self.assertIsNone(self.read(0.4, 0.6, 0.0))
		self.assertIsNone(self.read(0.0, 0.26, 0.74))
		self.assertIsNone(self.read(0.0, 0.0, 1.0, coverage=0.05))


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_sharkey_s_shootout as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import sharkey_s_shootout_registrations as registrations  # noqa: E402
import sharkey_s_shootout_runtime_evidence as evidence_tool  # noqa: E402
import sharkey_s_shootout_spatial_seed as seed_tool  # noqa: E402

DRIVER_IDS = {"shrkysht", "shrky207", "shrky_fr", "shrky_gr", "shrky_it"}
# Boxes marked above the playfield or below it on the location drawings; everything else in the matrix is cabinet or unused.
CABINET_SWITCHES = {*range(1, 11), 52, 54, 55, 56}
MYSTERY_POSITIONS = {
	"Hurry Up": {33}, "Post Save": {33, 36}, "Extra Ball": {36}, "Multiball": {35, 36}, "Mystery": {35}, "Jackpot": {34, 35}, "Prize Money": {34}, "Mystery Millions": {33, 34},
}

# The reviewed socket of every insert lamp on PDF page 99, so that two lamps cannot trade places unnoticed.
LAMP_SOCKETS = {
	7: (286, 1336), 8: (599, 1340), 9: (443, 1270), 10: (493, 1229), 11: (501, 1150), 12: (443, 1115), 13: (377, 1147), 14: (392, 1229),
	15: (349, 1316), 16: (536, 1315), 17: (357, 1548), 18: (363, 1520), 19: (366, 1492), 20: (366, 1466), 21: (366, 1438), 22: (362, 1410),
	23: (438, 1078), 25: (493, 1575), 26: (500, 1540), 27: (506, 1504), 28: (511, 1469), 29: (516, 1432), 30: (521, 1396), 31: (641, 1870),
	32: (622, 1823), 33: (544, 1615), 34: (550, 1575), 35: (558, 1540), 36: (563, 1505), 37: (567, 1471), 38: (573, 1431), 39: (580, 1397),
	40: (399, 1840), 41: (225, 1249), 42: (271, 1280), 43: (613, 1281), 44: (658, 1247), 45: (471, 1608), 46: (504, 1648), 47: (543, 1671),
	48: (600, 1722), 49: (250, 1619), 50: (236, 1689), 51: (229, 1752), 52: (325, 1578), 53: (323, 1610), 54: (305, 1667), 57: (392, 1983),
	58: (443, 1975), 59: (493, 1983), 60: (443, 2040), 65: (516, 1710), 66: (528, 1749), 67: (542, 1813),
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class SharkeysShootoutTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.DEFINITION_PATH)
		cls.devices = cls.definition["inputs"] + cls.definition["outputs"]
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.devices}
		cls.by_id = {item["id"]: item for item in cls.devices}
		cls.callouts = load(curator.CALLOUT_SEED_PATH)

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def address(self, identifier: str) -> int:
		return self.by_id[identifier]["binding"]["device"]

	def observations(self, path: str, run: str) -> dict[str, set[int]]:
		items = load(ROOT / path)["runtime"]["observations"]["named_action_observations"]
		return {
			item["label"].split(": ", 1)[1].split(";")[0]: set(item["active_solenoid_addresses"])
			for item in items if item["label"].startswith(f"{run} ")
		}

	def test_identity_drivers_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("stern.sharkey-s-shootout.2000", "72", 4492, "GRwv0-MJ99E", 2000), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertEqual({"identical"}, {driver["physical_compatibility"] for driver in self.definition["drivers"]})
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse(curator.STALE_PARTIAL_PATH.exists())
		catalog = load(ROOT / "catalog/pinmame.json")
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == curator.MACHINE_ID})

	def test_every_public_address_is_declared_exactly_once(self) -> None:
		expected = {
			"input.switch": {*range(-3, 65), *range(81, 89)}, "input.dip": set(range(1, 9)), "output.solenoid": set(range(1, 51)), "output.lamp": set(range(1, 81)), "output.gi": {0},
		}
		self.assertEqual(sum(map(len, expected.values())), len(self.devices))
		for group, addresses in expected.items():
			self.assertEqual(addresses, {address for name, address in self.by_binding if name == f"pinmame.{group}"}, group)

	def test_availability_follows_the_grids(self) -> None:
		def addresses(group: str, availability: str, limit: int) -> set[int]:
			return {address for address in range(1, limit + 1) if self.device(group, address)["availability"] == availability}
		self.assertEqual({37, 63, 64}, addresses("input.switch", "unused", 64))
		self.assertEqual({2, 3, 7, 52}, addresses("input.switch", "optional", 64))
		self.assertEqual({68, 69, 70, *range(73, 81)}, addresses("output.lamp", "unused", 80))
		self.assertEqual({*range(1, 7), 72}, addresses("output.lamp", "optional", 80))
		self.assertEqual({24}, addresses("output.solenoid", "optional", 50))
		self.assertEqual({16, 36, *range(37, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({14, 15, 33, 34, 35, 36}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 9, 10, 11, 12, 13, 14}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual({7, 8, 21, 22, 23, 32}, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual({12, 13}, {address for address, kind in kinds.items() if kind == "magnet"})
		self.assertEqual({20}, {address for address, kind in kinds.items() if kind == "relay"})
		self.assertEqual({15, 16, *range(36, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (14, "Q14"), (33, "Q1"), (34, "Q2"), (35, "Q3")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		for address, quantity in ((7, 2), (8, 3), (21, 2), (22, 1), (23, 2), (32, 1)):
			device = self.device("output.solenoid", address)
			self.assertEqual((quantity, quantity), (device["physical"]["quantity"], len(device["spatial"]["placements"])), address)
		self.assertEqual(36, len(self.device("output.gi", 0)["spatial"]["placements"]))

	def test_only_the_parent_driver_publishes_the_game_on_state(self) -> None:
		parent = self.observations(curator.RUNTIME_EVIDENCE_PATH, "shrkysht-flippers-and-post-save")
		older = self.observations(curator.RUNTIME_207_PATH, "shrky207-flippers-and-post-save")
		self.assertEqual({label: fired - {15} for label, fired in parent.items() if "Start button" not in label}, {label: fired - {15} for label, fired in older.items() if "Start button" not in label})
		documents = {path: load(ROOT / path)["runtime"]["observations"] for path in (curator.RUNTIME_EVIDENCE_PATH, curator.RUNTIME_207_PATH)}
		self.assertIn(15, documents[curator.RUNTIME_EVIDENCE_PATH]["solenoid_addresses_seen"])
		self.assertNotIn(15, documents[curator.RUNTIME_207_PATH]["solenoid_addresses_seen"])
		tilt = next(item for item in documents[curator.RUNTIME_EVIDENCE_PATH]["named_action_observations"] if item["label"].startswith("shrkysht-flippers-and-post-save ") and "plumb bob tilt 2" in item["label"])
		self.assertIn(15, tilt["transitioned_solenoid_addresses"])
		self.assertNotIn(15, tilt["active_solenoid_addresses"])
		notes = {driver["id"]: driver["variant_notes"] for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS - {"shrkysht"}, {name for name, note in notes.items() if "never raises public 15" in note})

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		flippers = self.observations(curator.RUNTIME_EVIDENCE_PATH, "shrkysht-flippers-and-post-save")
		self.assertEqual({47, 48}, flippers["left flipper button (public 84) alone"])
		self.assertEqual({14}, flippers["upper flipper button (public 88) alone"])
		self.assertEqual({45, 46}, flippers["right flipper button (public 82)"])
		self.assertEqual({33}, flippers["Left Post Save button (public 1)"])
		self.assertEqual({35}, flippers["Right Post Save button (public 8)"])
		self.assertIn(34, flippers["both Post Save buttons: 8 held"])
		self.assertEqual(set(), flippers["left flipper button after tilt"])
		rack = self.observations(curator.RUNTIME_EVIDENCE_PATH, "shrkysht-rack-gameplay")
		for label, output in (("left bumper (public 49)", 9), ("right bumper (public 50)", 10), ("bottom bumper (public 51)", 11), ("left sling (public 59)", 17), ("right sling (public 62)", 18)):
			self.assertEqual({output}, rack[label], label)
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "shrkysht-shots-gameplay")
		self.assertIn(12, shots["right orbit bottom (public 39)"])
		self.assertIn(13, shots["left ramp enter (public 41)"])
		self.assertLessEqual({4, 20}, shots["left ramp exit (public 42)"])
		self.assertEqual({1, 2}, self.observations(curator.RUNTIME_EVIDENCE_PATH, "shrkysht-stacking-opto")["public 15 raised to 1 in attract mode"])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		for path, run in ((curator.RUNTIME_EVIDENCE_PATH, "shrkysht-single-coil-test"), (curator.RUNTIME_207_PATH, "shrky207-single-coil-test")):
			steps = self.observations(path, run)
			for step in range(1, 36):
				expected = {15: {47, 48}, 16: {45, 46}}.get(step, {step})
				self.assertEqual(expected, steps[f"Black ENTER on RUN: coil step {step} fired"], (run, step))

	def test_mechanisms_own_their_actuators_and_the_mystery_ball_positions(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		coils = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "magnet", "relay"} and item["availability"] == "used"}
		self.assertEqual(coils, set(owners))
		ball = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.mystery-ball")
		self.assertEqual(MYSTERY_POSITIONS, {position["label"]: {self.address(sensor) for sensor in position["sensors"]} for position in ball["positions"]})
		self.assertEqual(list(MYSTERY_POSITIONS), [position["label"] for position in ball["positions"]])
		# The eight stopping codes are cyclic: each differs from the next by one opto. Between two signs all four optos are open.
		order = [MYSTERY_POSITIONS[position["label"]] for position in ball["positions"]]
		self.assertTrue(all(len(left ^ right) == 1 for left, right in zip(order, order[1:] + order[:1])))

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			spatial = self.device("input.switch", address)["spatial"]
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in {37, 63, 64} else None
			self.assertEqual(expected, spatial.get("reason"), address)
		for address in (71, 72):
			self.assertEqual("cabinet_or_service", self.device("output.lamp", address)["spatial"]["reason"], address)

	def test_every_placement_agrees_with_its_drawing_callout_or_is_excluded(self) -> None:
		placements = {placement["id"]: placement for item in self.devices for placement in item["spatial"].get("placements", [])}
		self.assertEqual(193, len(placements))
		self.assertEqual({"validated"}, {placement["provenance"]["status"] for placement in placements.values()})
		self.assertEqual(set(placements), set(self.callouts["checks"]) | set(self.callouts["excluded_checks"]))
		decisions = drawing_callouts.evaluate(self.callouts, {name: (item["x"], item["y"]) for name, item in placements.items()}, self.callouts["limit"])
		self.assertEqual([], [name for name, decision in decisions["placements"].items() if not decision["agrees"]])
		for name, item in self.callouts["measurements"].items():
			self.assertEqual((placements[name]["x"], placements[name]["y"]), drawing_callouts.measured(self.callouts, name), name)
			if name in self.callouts["checks"]:
				self.assertNotEqual(item["page"], self.callouts["checks"][name]["page"], name)

	def test_no_measurement_is_extrapolated_without_a_second_drawing(self) -> None:
		optos = {f"switch.{number}.sensor" for number in (33, 34, 35, 36)}
		self.assertEqual({"solenoid.23.left.emitter", "solenoid.23.right.emitter"} | optos | {f"switch.{number}.{end}.sensor" for number in (59, 62) for end in ("lower", "upper")} | {f"switch.{number}.sensor" for number in (44, 49, 50, 51)}, set(self.callouts["measurements"]) - set(self.callouts["checks"]))
		undrawn = {"solenoid.5.effect", "switch.15.sensor", *(f"lamp.{number}.emitter" for number in (55, 56, 64))}
		self.assertEqual(undrawn, set(self.callouts["excluded_checks"]) - set(self.callouts["measurements"]))
		for name in set(self.callouts["excluded_checks"]) & set(self.callouts["measurements"]):
			measurement = self.callouts["measurements"][name]
			controls = [control["pixel"] for control in self.callouts["pages"][measurement["page"]]["controls"]]
			self.assertTrue(self.inside_hull(measurement["pixel"], controls), name)

	def test_every_corrected_read_keeps_the_readers_pixel_and_a_reason(self) -> None:
		corrected = [read for page in self.callouts["pages"].values() for read in page["reads"] if "verifier_note" in read]
		boxes = [read for read in corrected if read["label"] in ("44", "49", "50", "51", "59", "62")]
		self.assertEqual({"label_beside_part"}, {read["point"] for read in boxes})
		self.assertEqual((8, 19), (len(boxes), len(corrected)))
		self.assertTrue(all(read["reader_pixel"] and read["reader_point"] and read["verifier_note"] for read in corrected))

	def test_the_bank_reset_coils_are_projected_onto_confirmed_targets(self) -> None:
		for coil, target in ((5, 20), (6, 24), (4, 24)):
			effect, sensor = (self.device(group, address)["spatial"]["placements"][0] for group, address in (("output.solenoid", coil), ("input.switch", target)))
			self.assertEqual((sensor["x"], sensor["y"]), (effect["x"], effect["y"]), coil)
			self.assertIn(sensor["id"], self.callouts["checks"], coil)

	def test_the_mystery_ball_optos_stand_around_the_shaft_in_the_cam_order(self) -> None:
		import math

		places = {address: self.device("input.switch", address)["spatial"]["placements"][0] for address in (33, 34, 35, 36)}
		x, y = (sum(place[axis] for place in places.values()) / 4 for axis in ("x", "y"))
		angles = {address: math.atan2((place["y"] - y) * curator.PLAYFIELD_HEIGHT, (place["x"] - x) * curator.PLAYFIELD_WIDTH) for address, place in places.items()}
		# Screen angles grow clockwise, so the cam meets the optos in the order of the signs: 33, 36, 35, 34.
		self.assertTrue(all(abs((angles[after] - angles[before]) % (2 * math.pi) - math.pi / 2) < 0.2 for before, after in ((33, 36), (36, 35), (35, 34), (34, 33))))
		self.assertLess(places[33]["x"], places[35]["x"])
		self.assertLess(places[36]["y"], places[34]["y"])

	def test_insert_lamps_stand_on_their_sockets_and_not_on_the_tables_lights(self) -> None:
		sockets = {f"lamp.{number}.emitter" for number in range(7, 68) if number not in (24, 55, 56, 61, 62, 63, 64)}
		self.assertEqual(54, len(sockets))
		self.assertLessEqual(sockets, set(self.callouts["measurements"]))
		self.assertTrue(all(self.callouts["checks"][name]["page"] == "pdf-35" for name in sockets))
		self.assertEqual({"pdf-66"}, {self.callouts["measurements"][name]["page"] for name in sockets - {"lamp.36.emitter"}})
		# Lamp lights as controls would measure the sockets against the very artwork they are meant to correct.
		self.assertEqual([], [control["feature"] for control in self.callouts["pages"]["pdf-66"]["controls"] if "lamp" in control["feature"]])
		self.assertEqual({None}, {control["table_object"] for control in self.callouts["pages"]["pdf-99"]["controls"]})
		for number, coil in ((61, 9), (62, 10), (63, 11)):
			lamp, bumper = (self.device(group, address)["spatial"]["placements"][0] for group, address in (("output.lamp", number), ("output.solenoid", coil)))
			self.assertEqual((bumper["x"], bumper["y"]), (lamp["x"], lamp["y"]), number)

	def test_every_insert_socket_is_the_one_both_underside_drawings_show(self) -> None:
		sockets = self.callouts["sockets"]
		self.assertEqual(54, len(sockets))
		fits = {page: drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in self.callouts["pages"][page]["controls"]]) for page in ("pdf-66", "pdf-99")}
		self.assertEqual({f"lamp.{number}.emitter": list(pixel) for number, pixel in LAMP_SOCKETS.items()}, {name: pair["pdf-99"] for name, pair in sockets.items()})
		for name, pair in sockets.items():
			measurement = self.callouts["measurements"][name]
			self.assertEqual(pair[measurement["page"]], measurement["pixel"], name)
			# The reader passed over lamp 36's socket on page 66, so page 35 alone checks that one.
			self.assertEqual({"pdf-99"} if name == "lamp.36.emitter" else {"pdf-66", "pdf-99"}, set(pair), name)
			for page, pixel in pair.items():
				self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fits[page], pixel), measurement["normalized"]), 0.01, (name, page))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_insert_sockets_are_the_retained_reads(self) -> None:
		retained = self.callouts["retained_artifacts"]
		directory = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / retained["directory"]
		self.assertEqual(retained["manifest_sha256"], sha256(directory / "manifest.json"))
		digests = {item["path"]: item["sha256"] for item in load(directory / "manifest.json")["files"]}
		for page, count in (("pdf-66", 53), ("pdf-99", 54)):
			path = f"reads/{page}-reads.json"
			self.assertEqual(digests[path], sha256(directory / path))
			reads = sorted(read["pixel"] for read in load(directory / path)["reads"] if read["label"] == "SOCKET")
			self.assertEqual(count, len(reads))
			self.assertEqual(reads, sorted([int(value) for value in pair[page]] for pair in self.callouts["sockets"].values() if page in pair))

	def test_parts_hidden_by_their_number_boxes_are_carried_over_from_a_second_drawing(self) -> None:
		measured, reads = self.callouts["measurements"], {page: {read["label"]: read for read in item["reads"]} for page, item in self.callouts["pages"].items()}
		for name, limit in (("mystery-ball-optos", 5), ("left-flipper-below", 4), ("right-flipper-below", 4), ("left-flipper-above", 4), ("right-flipper-above", 4), ("trough-below", 9)):
			self.assertLess(registrations.largest_left_out_residual(name), limit, name)
		for address, pixel in registrations.carried("mystery-ball-optos").items():
			self.assertEqual(list(pixel), measured[f"switch.{address}.sensor"]["pixel"], address)
		self.assertEqual(list(registrations.carried("right-flipper-below")[81]), measured["switch.81.sensor"]["pixel"])
		self.assertLess(drawing_callouts.distance(registrations.carried("left-flipper-below")[83], measured["switch.83.sensor"]["pixel"]), 2)
		for number in (11, 12, 13):
			self.assertEqual(list(registrations.REGISTRATIONS["trough-below"]["parts"][number]), measured[f"switch.{number}.sensor"]["pixel"], number)
			self.assertEqual(list(registrations.carried("trough-below")[number]), reads["pdf-66"][f"BODY-{number}"]["pixel"], number)
		for number, side in ((83, "left"), (81, "right")):
			self.assertEqual(list(registrations.carried(f"{side}-flipper-above")[number]), reads["pdf-29"][f"EOS-{number}"]["pixel"], number)
		# The two drawings put each of these parts far closer together than the general callout limit asks.
		placements = {placement["id"]: (placement["x"], placement["y"]) for item in self.devices for placement in item["spatial"].get("placements", [])}
		decisions = drawing_callouts.evaluate(self.callouts, placements, self.callouts["limit"])["placements"]
		for number in (11, 12, 13, 81, 83):
			self.assertLess(decisions[f"switch.{number}.sensor"]["control_offset"], 0.01, number)
		# The flipper shafts are no controls, yet they come out on the table's pivots.
		fit = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in self.callouts["pages"]["pdf-66"]["controls"]])
		for side, coil in (("left", 48), ("right", 46)):
			pivot = self.device("output.solenoid", coil)["spatial"]["placements"][0]
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fit, registrations.carried(f"{side}-flipper-below")["shaft"]), (pivot["x"], pivot["y"])), 0.01, side)

	def test_bumper_switches_stand_beside_their_bumpers_where_the_drawings_show_them(self) -> None:
		stacks = registrations.bumper_stacks()
		self.assertEqual({49, 50, 51}, set(stacks))
		for number, coil in ((49, 9), (50, 10), (51, 11)):
			self.assertEqual(list(stacks[number]), self.callouts["measurements"][f"switch.{number}.sensor"]["pixel"], number)
			self.assertLess(drawing_callouts.distance(stacks[number], registrations.BUMPER_DRAWN_STACKS[number]), 4, number)
			switch, bumper = self.device("input.switch", number)["spatial"]["placements"][0], self.device("output.solenoid", coil)["spatial"]["placements"][0]
			self.assertGreater(drawing_callouts.distance((switch["x"], switch["y"]), (bumper["x"], bumper["y"])), 0.04, number)

	def test_the_super_vuk_switch_stands_at_the_left_of_its_up_kicker(self) -> None:
		measured = self.callouts["measurements"]["switch.44.sensor"]["pixel"]
		self.assertEqual(list(registrations.SUPER_VUK_DRAWN_SWITCH), measured)
		page = self.callouts["pages"]["pdf-66"]
		fit = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
		computed, drawn = (drawing_callouts.apply(fit, tuple(pixel)) for pixel in (registrations.super_vuk_switch(), measured))
		self.assertLess(drawing_callouts.distance(computed, drawn), 0.013)
		switch, kicker = self.device("input.switch", 44)["spatial"]["placements"][0], self.device("output.solenoid", 3)["spatial"]["placements"][0]
		self.assertGreater(kicker["x"] - switch["x"], 0.04)

	def test_slingshot_blade_switches_are_where_the_assembly_drawing_and_the_photograph_put_them(self) -> None:
		controls = registrations.SLINGSHOT_PHOTO_CONTROLS
		for index, (name, source, target) in enumerate(controls):
			fit = drawing_callouts.fit([(a, b) for other, (_, a, b) in enumerate(controls) if other != index])
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fit, source), target), 8, name)
		stacks, seen = registrations.slingshot_stacks(), registrations.slingshot_photo_stacks()
		self.assertEqual({(59, "front"), (59, "rear"), (62, "front"), (62, "rear")}, set(stacks))
		self.assertEqual(set(stacks) - {(62, "rear")}, set(seen))
		for (number, end), pixel in stacks.items():
			name = f"switch.{number}.{'lower' if end == 'front' else 'upper'}.sensor"
			self.assertEqual(list(pixel), self.callouts["measurements"][name]["pixel"], name)
			# Box H of page 66, 40 pixels wide, covers the part it names.
			box = {(59, "front"): (997, 564), (59, "rear"): (984, 606), (62, "front"): (1275, 566), (62, "rear"): (1288, 608)}[(number, end)]
			self.assertLessEqual(max(abs(box[0] - pixel[0]), abs(box[1] - pixel[1])), 20, name)
			if (number, end) in seen:
				self.assertLess(drawing_callouts.distance(pixel, seen[(number, end)]), 8, name)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_trick_shot_leaves_two_adjacent_targets_standing(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "sharkey-s-shootout-2000/harness"
		for run, standing in (("shrkysht-rack-gameplay", {5, 6}), ("shrkysht-super-vuk-after-rack", {3, 4})):
			coils = [(event["number"], event["time_s"]) for event in load(root / run / "run.json")["events"] if event["event"] == "solenoid" and event["state"] == 1]
			reset = [time for number, time in coils if number == 5][1]
			trips = [(number - 24, time) for number, time in coils if 25 <= number <= 31 and time > reset]
			# The first round is a run of trips at most 0.3 s apart; the ROM repeats it afterwards.
			pause = next(index for index, (one, two) in enumerate(zip(trips, trips[1:]), 1) if two[1] - one[1] > 0.3)
			self.assertEqual(sorted(set(range(1, 8)) - standing), sorted(target for target, _ in trips[:pause]), run)
			self.assertEqual(set(range(1, 8)) - {target for target, _ in trips}, standing, run)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		import shutil

		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "shrkysht-stacking-opto"
		with tempfile.TemporaryDirectory() as directory:
			copy = Path(directory) / evidence_tool.HARNESS_DIRECTORY / name
			shutil.copytree(Path(value) / evidence_tool.HARNESS_DIRECTORY / name, copy)
			run, manifest = load(copy / "run.json"), load(copy / "manifest.json")
			run["scenario"]["sha256"] = "f" * 64
			(copy / "run.json").write_text(json.dumps(run), encoding="utf-8")
			for entry in manifest["files"]:
				if entry["path"] == "run.json":
					entry["sha256"] = sha256(copy / "run.json")
			(copy / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
			with self.assertRaisesRegex(RuntimeError, "digest of the retained"):
				evidence_tool._load_run(Path(directory), name, "shrkysht", sha256(copy / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual((15, 2), (len(curator.RUN_MANIFESTS), len(curator.RUN_MANIFESTS_207)))
		self.assertIn("Fifteen harness runs of `shrkysht` and two of `shrky207`", (ROOT / "knowledge/stern/sharkey-s-shootout-2000.md").read_text(encoding="utf-8"))

	def test_the_orbit_post_parts_the_top_lanes_from_the_left_passage(self) -> None:
		post = next(item for item in self.definition["mechanisms"] if "deflector" in item["label"].lower() and "orbit" in item["label"].lower())
		self.assertNotIn(self.device("input.switch", 45)["id"], json.dumps(post))
		for number in (16, 31, 38, 39, 46, 47, 48):
			self.assertIn(self.device("input.switch", number)["id"], json.dumps(post), number)
		self.assertIn(curator.RULESHEET_SOURCE, post["provenance"]["source_refs"])
		# The table agrees: 45 is below the entries of the top lanes and far to the left of them.
		sneak_in, *lanes = (self.device("input.switch", number)["spatial"]["placements"][0] for number in (45, 46, 47, 48))
		self.assertTrue(all(lane["y"] < sneak_in["y"] and lane["x"] - sneak_in["x"] > 0.15 for lane in lanes))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_orbit_post_rises_as_the_notes_say(self) -> None:
		def delay(run: str, switch: int, coil: int, nth: int = 0) -> float:
			events = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "sharkey-s-shootout-2000/harness" / f"shrkysht-{run}" / "run.json")["events"]
			closed = [event["time_s"] for event in events if event["event"] == "switch" and event.get("number") == switch and event["state"] == 1][nth]
			return min((event["time_s"] - closed for event in events if event["event"] == "solenoid" and event["number"] == coil and event["state"] == 1 and event["time_s"] >= closed), default=99)

		# Spinner 38: alone and dark it does nothing; the shot in the lit state is the fifth to seventh pulse.
		self.assertGreater(delay("left-orbit-shots", 38, 19), 5)
		self.assertTrue(0.8 < delay("left-orbit-shots", 31, 19) < 1.0)
		self.assertLess(delay("left-orbit-shots", 38, 19, 4), 0.2)
		self.assertLess(delay("left-orbit-shots", 31, 6, 1), 0.3)
		# A launched ball closes 39 and 40 without a magnet pulse; the next right orbit shot has one.
		self.assertGreater(delay("launch-through-orbit", 39, 12), 5)
		self.assertLess(delay("launch-through-orbit", 39, 12, 1), 0.2)
		for run in ("shots-gameplay", "locks-and-super-vuk"):
			self.assertLess(max(delay(run, 39, 12), delay(run, 39, 19)), 0.2, run)
		for run in ("rack-gameplay", "after-rack-control", "super-vuk-after-rack"):
			self.assertLess(delay(run, 39, 12), 0.2, run)
			self.assertGreater(delay(run, 39, 19), 3, run)
			self.assertTrue(0.6 < delay(run, 31, 19) < 0.9, run)

	def test_the_ball_meets_the_orbit_parts_in_the_order_of_the_note(self) -> None:
		place = lambda group, address: self.device(group, address)["spatial"]["placements"][0]["x"]
		gate = 0.78
		self.assertIn(f"x {gate}", next(item["behavior"] for item in self.definition["mechanisms"] if "Top orbit magnet" == item["label"]))
		order = [place("input.switch", 39), place("input.switch", 40), gate, place("output.solenoid", 12), place("input.switch", 48), place("output.solenoid", 19)]
		self.assertEqual(sorted(order, reverse=True), order)

	def test_cabinet_buttons_return_to_the_cabinet_harness_ground(self) -> None:
		for address in (-3, -2, -1, 0, 82, 84, 88):
			self.assertEqual("CN7-P10", self.device("input.switch", address)["wiring"]["return_connection"], address)
		for address in (81, 83):
			self.assertIn("J16-P10", self.device("input.switch", address)["wiring"]["return_connection"], address)

	@staticmethod
	def inside_hull(point: list[float], points: list[list[float]]) -> bool:
		"""True when no line through the point leaves every control strictly on one side."""
		import math

		angles = sorted(math.atan2(y - point[1], x - point[0]) for x, y in points)
		gaps = [right - left for left, right in zip(angles, angles[1:] + [angles[0] + 2 * math.pi])]
		return max(gaps) <= math.pi

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check()

	def test_scenarios_name_only_this_game_and_evidence_pins_its_runs(self) -> None:
		for path, game, rom, manifests in (
			(curator.RUNTIME_EVIDENCE_PATH, "shrkysht", curator.ROM_ARCHIVE_SHA256, curator.RUN_MANIFESTS),
			(curator.RUNTIME_207_PATH, "shrky207", curator.ROM_207_ARCHIVE_SHA256, curator.RUN_MANIFESTS_207),
		):
			document = load(ROOT / path)
			self.assertEqual((curator.RUNTIME_LIBRARY_SHA256, rom), (document["runtime"]["emulator"]["sha256"], document["runtime"]["rom_archive_sha256"]))
			self.assertEqual(set(manifests), {run["name"] for run in document["runtime"]["raw_runs"]})
			for run in document["runtime"]["raw_runs"]:
				scenario = ROOT / run["scenario_path"]
				self.assertEqual((run["scenario_sha256"], game), (sha256(scenario), load(scenario)["game"]), run["name"])
				self.assertNotIn(b"\r", scenario.read_bytes(), run["name"])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_runtime_evidence_matches_the_retained_runs(self) -> None:
		from pinmame_game_defs.jsonio import canonical_bytes

		for relative, document in evidence_tool.build_all(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])).items():
			self.assertEqual(canonical_bytes(document), (ROOT / relative).read_bytes(), relative)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_raw_runs_show_the_start_lock_and_mystery_ball_timing(self) -> None:
		def edges(name: str) -> tuple[dict[int, int], dict[tuple[str, int], list[tuple[float, int]]]]:
			document = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")
			found: dict[tuple[str, int], list[tuple[float, int]]] = {}
			for item in document["events"]:
				if item["event"] in {"solenoid", "switch"} and not item.get("initial"):
					found.setdefault((item["event"], item["number"]), []).append((item["time_s"], item["state"]))
			return {item["switch"]: item["state"] for item in document["initial_switches"]}, found

		# All four optos stay open: the motor gives up after about 2 s, and Game On rises with the start.
		initial, found = edges("shrkysht-mystery-ball-start")
		self.assertEqual({33: 0, 34: 0, 35: 0, 36: 0}, {number: initial[number] for number in (33, 34, 35, 36)})
		self.assertFalse([number for number in (33, 34, 35, 36) if ("switch", number) in found])
		(on, started), (off, stopped) = found["solenoid", 20]
		self.assertEqual((1, 0), (started, stopped))
		self.assertTrue(1.5 < off - on < 3.0)
		(start, pressed), _ = found["switch", 54]
		self.assertEqual(1, pressed)
		self.assertEqual([1], [state for _, state in found["solenoid", 15]])
		self.assertTrue(0 < found["solenoid", 15][0][0] - start < 1.0)

		# Opto 33 closes while the motor runs and stops it; a ball held on 44 is kicked out after about 2 s; the third lock serves balls.
		initial, found = edges("shrkysht-locks-and-super-vuk")
		self.assertEqual({33: 0, 34: 0, 35: 0, 36: 0}, {number: initial[number] for number in (33, 34, 35, 36)})
		((arrived, closed),) = found["switch", 33]
		(on, started), (off, stopped) = found["solenoid", 20]
		self.assertEqual((1, 1, 0), (closed, started, stopped))
		self.assertTrue(on < arrived < off < arrived + 0.5)
		(held, closed), (released, opened) = found["switch", 44]
		(kick, fired), _ = found["solenoid", 3]
		self.assertEqual((1, 0, 1), (closed, opened, fired))
		self.assertTrue(held + 1.0 < kick < held + 4.0 and kick < released)
		locks = sorted(moment for number in (32, 39) for moment, state in found["switch", number] if state)
		self.assertEqual(3, len(locks))
		self.assertEqual([], [moment for moment, state in found["solenoid", 1] if state and released < moment < locks[2]])
		self.assertGreater(len([moment for moment, state in found["solenoid", 1] if state and moment > locks[2]]), 1)

		# After a completed rack the kick waits for the messages and repeats while 44 stays closed.
		_, found = edges("shrkysht-super-vuk-after-rack")
		(held, closed), (released, opened) = found["switch", 44]
		self.assertEqual((1, 0), (closed, opened))
		kicks = [moment for moment, state in found["solenoid", 3] if state and moment < released]
		self.assertTrue(held + 6.0 < kicks[0] < held + 9.0)
		self.assertGreater(len(kicks), 3)
		self.assertTrue(all(0.7 < right - left < 1.3 for left, right in zip(kicks, kicks[1:])))
		initial, found = edges("shrkysht-after-rack-control")
		self.assertEqual(0, initial.get(44, 0))
		self.assertNotIn(("switch", 44), found)
		self.assertNotIn(("solenoid", 3), found)

		# The left orbit post is a timed pulse after the plunge: no top lane is hit in the first run, 47 in the second.
		for name, lanes in (("shrkysht-flippers-and-post-save", 0), ("shrkysht-shots-gameplay", 1)):
			_, found = edges(name)
			left = next(moment for moment, state in found["switch", 16] if not state)
			(up, raised), (down, dropped) = found["solenoid", 19][:2]
			self.assertEqual((1, 0), (raised, dropped))
			self.assertTrue(0 < up - left < 0.6 and 1.4 < down - up < 2.0)
			self.assertEqual(lanes, len([1 for lane in (45, 46, 47, 48) for moment, state in found.get(("switch", lane), []) if state and left < moment < down]))

		# The platform magnet lets go after the motor's last stop.
		_, found = edges("shrkysht-shots-gameplay")
		release = next(moment for moment, state in found["solenoid", 13] if not state)
		stop = max(moment for moment, state in found["solenoid", 20] if not state and moment < release)
		self.assertTrue(1.0 < release - stop < 2.0)

	def test_the_lock_countdown_is_read_from_pinned_frames(self) -> None:
		snapshots = {item["label"]: item["interpreted_text"] for item in load(ROOT / curator.RUNTIME_EVIDENCE_PATH)["runtime"]["observations"]["diagnostic_snapshots"]}
		run = "shrkysht-locks-and-super-vuk snapshot: "
		self.assertNotIn("LOCKED", snapshots[run + "no lock counted: ball leaves the Super VUK"])
		self.assertIn("2 MORE FOR", snapshots[run + "inside right orbit (public 32), lock 1"])
		self.assertIn("1 MORE FOR", snapshots[run + "right orbit bottom (public 39), lock 2"])
		self.assertEqual("MULTIBALL", snapshots[run + "right orbit bottom (public 39), lock 3"])
		# The lock message after the rack comes without any ball on 44.
		self.assertIn("BALL LOCKED", snapshots["shrkysht-after-rack-control snapshot: 44 open, second 5"])

	def test_regeneration_never_replaces_a_changed_definition(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			changed = Path(directory) / "definition.json"
			changed.write_bytes(b"{}\n")
			others = [(Path(directory) / "report.json", b"new\n")]
			with mock.patch.object(curator, "DEFINITION_PATH", changed), mock.patch.object(curator, "artifacts", return_value=((changed, curator.canonical_bytes(self.definition)), *others)):
				with self.assertRaisesRegex(RuntimeError, "Refusing to overwrite"):
					curator.generate()
			self.assertEqual(b"{}\n", changed.read_bytes())
			self.assertFalse(others[0][0].exists())

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") or os.environ.get("PINMAME_MANUALS_ROOT"), "no retained evidence root is configured")
	def test_drawing_reads_match_the_retained_files(self) -> None:
		checked = drawing_callouts.verify_retained(self.callouts, ROOT, *(Path(os.environ[name]) if os.environ.get(name) else None for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")))
		self.assertGreaterEqual(checked, 6)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
	def test_the_retained_extraction_script_and_seed_match(self) -> None:
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"])
		curator.verify_extraction_manifest(root)
		table = root / f"stern/{curator.SLUG}" / curator.TABLE_NAME
		extracted = root / curator.EXTRACTION_RELATIVE_PATH
		self.assertEqual((curator.TABLE_SHA256, curator.SCRIPT_SHA256), (sha256(table), sha256(extracted / "script.vbs")))
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))
		self.assertEqual(seed_tool.canonical(seed_tool.build(extracted, table)).encode("utf-8"), curator.SPATIAL_SEED_PATH.read_bytes())

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manual_matches_its_pin(self) -> None:
		import jsonschema

		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}"
		self.assertEqual((curator.MANUAL_SHA256, curator.IPDB_CAPTURE_SHA256), (sha256(root / directory / "manual.pdf"), sha256(root / directory / "ipdb-4492.html")))
		for name, _, digest, *_ in curator.PHOTOS.values():
			self.assertEqual(digest, sha256(root / directory / "photos" / name), name)
		sources = {item["id"]: item for item in self.definition["sources"]}
		for source, name in ((curator.RULESHEET_SOURCE, "pinballnirvana-3159-rulesheet.html"), (curator.OWNER_POST_SOURCE, "pinside-mystery-millions-post-1.txt")):
			self.assertEqual(sources[source]["sha256"], sha256(root / directory / "web" / name), name)
		record = next(item for item in load(root / "manifest.json")["documents"] if item["relative_path"] == f"{directory}/manual.pdf")
		self.assertEqual(curator.MANUAL_SHA256, record["sha256"])
		jsonschema.validate(record, load(ROOT / "schemas/manual-cache.schema.json")["properties"]["documents"]["items"])


if __name__ == "__main__":
	unittest.main()

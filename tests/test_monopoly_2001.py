from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_monopoly_2001 as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import monopoly_2001_registrations as registrations  # noqa: E402
import monopoly_2001_runtime_evidence as evidence_tool  # noqa: E402
import monopoly_2001_spatial_seed as seed_tool  # noqa: E402

DRIVER_IDS = {"monopoly", "monopolf", "monopolg", "monopoli", "monopoll", "monopole", "monop301", "monop251", "monoi251", "monop233"}
UNUSED_SWITCHES = {23, 24, 32, 37, 40, 53, 63, 64}
CABINET_SWITCHES = {*range(1, 9), 54, 55, 56}

# The reviewed socket of every playfield lamp, on PDF page 110 or for lamp 68 on page 71, so that two lamps cannot trade places unnoticed.
LAMP_SOCKETS = {
	1: (401, 1751), 2: (607, 1633), 3: (658, 1624), 4: (709, 1621), 5: (762, 1623), 6: (822, 1633), 7: (706, 1553), 8: (1013, 1724), 9: (709, 1689),
	10: (672, 1713), 11: (662, 1748), 12: (629, 1757), 13: (612, 1791), 14: (576, 1808), 15: (565, 1843), 16: (531, 1853), 17: (509, 1890), 18: (532, 1927),
	19: (565, 1936), 20: (576, 1971), 21: (610, 1989), 22: (631, 2020), 23: (663, 2031), 24: (672, 2065), 25: (709, 2090), 26: (745, 2065), 27: (755, 2031),
	28: (791, 2020), 29: (810, 1989), 30: (843, 1971), 31: (855, 1935), 32: (888, 1925), 33: (913, 1889), 34: (889, 1852), 35: (855, 1843), 36: (843, 1808),
	37: (811, 1790), 38: (791, 1756), 39: (755, 1747), 40: (749, 1713), 45: (525, 2076), 47: (709, 1974), 49: (709, 1805), 51: (740, 2282), 52: (801, 2259),
	53: (898, 2084), 54: (876, 2030), 55: (898, 1980), 56: (946, 2277), 57: (422, 2945), 58: (492, 2945), 59: (563, 2945), 65: (786, 2527), 66: (824, 2505),
	67: (734, 2332), 68: (1737, 1441), 69: (747, 2414), 70: (682, 2401), 71: (709, 2567), 72: (747, 2546), 73: (870, 2514), 74: (854, 2445), 75: (837, 2360),
	76: (941, 2538), 77: (956, 2492), 78: (917, 2463), 79: (931, 2415), 80: (891, 2386),
}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class MonopolyTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.DEFINITION_PATH)
		cls.devices = cls.definition["inputs"] + cls.definition["outputs"]
		cls.by_binding = {(item["binding"]["group"], item["binding"]["device"]): item for item in cls.devices}
		cls.by_id = {item["id"]: item for item in cls.devices}
		cls.callouts = load(curator.CALLOUT_SEED_PATH)

	def device(self, group: str, address: int) -> dict:
		return self.by_binding[(f"pinmame.{group}", address)]

	def placements(self) -> dict[str, dict]:
		return {placement["id"]: placement for item in self.devices + self.definition["displays"] for placement in item["spatial"].get("placements", [])}

	def observations(self, path: str, run: str) -> dict[str, set[int]]:
		items = load(ROOT / path)["runtime"]["observations"]["named_action_observations"]
		return {
			item["label"].split(": ", 1)[1].split(";")[0]: set(item["active_solenoid_addresses"])
			for item in items if item["label"].startswith(f"{run} ")
		}

	def test_identity_drivers_and_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("stern.monopoly.2001", "75", 4505, "G48w3-Mq1Zk", 2001), (machine["id"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"], machine["year"]))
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
		self.assertEqual([(0, 128, 32), (1, 15, 7)], [(item["controller_index"], item["width"], item["height"]) for item in self.definition["displays"]])

	def test_availability_follows_the_grids(self) -> None:
		def addresses(group: str, availability: str, limit: int) -> set[int]:
			return {address for address in range(1, limit + 1) if self.device(group, address)["availability"] == availability}
		self.assertEqual(UNUSED_SWITCHES, addresses("input.switch", "unused", 64))
		self.assertEqual({1, 8}, addresses("input.switch", "optional", 64) - {2, 3, 4, 5, 6, 7})
		self.assertEqual(set(range(1, 81)), addresses("output.lamp", "used", 80))
		self.assertEqual({24, 33, 34, 35}, addresses("output.solenoid", "optional", 50))
		self.assertEqual({16, *range(36, 45), 49, 50}, addresses("output.solenoid", "unused", 50))

	def test_polarity_and_start_state(self) -> None:
		closed = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("normally_closed")}
		self.assertEqual({33, 34, 35, 36, 81, 83}, closed)
		optos = {item["binding"]["device"] for item in self.definition["inputs"] if item["physical"].get("switch_type") == "opto"}
		self.assertEqual({14, 15, 33, 34, 35, 36}, optos)
		start = {item["binding"]["device"] for item in self.definition["inputs"] if item.get("initial_active")}
		self.assertEqual({-3, 11, 12, 13, 14, 30, 33, 34, 35, 36}, start)

	def test_output_kinds_and_flipper_routing(self) -> None:
		kinds = {address: self.device("output.solenoid", address)["kind"] for address in range(1, 51)}
		self.assertEqual({19, 20, 21, 22, 23, 29}, {address for address, kind in kinds.items() if kind == "flasher"})
		self.assertEqual(({25}, {27}), tuple({address for address, kind in kinds.items() if kind == name} for name in ("motor", "relay")))
		self.assertEqual({15, 16, *range(36, 46), 47, 49, 50}, {address for address, kind in kinds.items() if kind == "virtual"})
		for address, transistor in ((48, "Q15"), (46, "Q16"), (14, "Q14"), (33, "Q1"), (34, "Q2"), (35, "Q3")):
			self.assertEqual(transistor, self.device("output.solenoid", address)["wiring"]["driver_transistor"], address)
		for address, quantity in ((19, 1), (20, 2), (21, 2), (22, 2), (23, 1), (29, 1)):
			device = self.device("output.solenoid", address)
			self.assertEqual((quantity, quantity), (device["physical"]["quantity"], len(device["spatial"]["placements"])), address)
		self.assertEqual({47, 49}, {address for address in range(1, 81) if len(self.device("output.lamp", address)["spatial"]["placements"]) == 2})
		self.assertEqual(22, len(self.device("output.gi", 0)["spatial"]["placements"]))

	def test_the_lower_bumpers_keep_their_crossed_numbers(self) -> None:
		for switch, coil, lamp in ((43, 3, 42), (42, 4, 46), (41, 5, 41), (49, 9, 60), (50, 10, 61), (51, 11, 62)):
			sensor, effect, emitter = (self.device(group, address)["spatial"]["placements"][0] for group, address in (("input.switch", switch), ("output.solenoid", coil), ("output.lamp", lamp)))
			self.assertEqual((effect["x"], effect["y"]), (emitter["x"], emitter["y"]), lamp)
			self.assertTrue(0.01 < drawing_callouts.distance((sensor["x"], sensor["y"]), (effect["x"], effect["y"])) < 0.1, switch)
		left, right, bottom = (self.device("output.solenoid", coil)["spatial"]["placements"][0] for coil in (3, 4, 5))
		self.assertLess(left["x"], right["x"])
		self.assertGreater(bottom["y"], max(left["y"], right["y"]))

	def test_only_the_parent_driver_publishes_the_game_on_state(self) -> None:
		documents = {path: load(ROOT / path)["runtime"]["observations"] for path in (curator.RUNTIME_EVIDENCE_PATH, curator.RUNTIME_233_PATH)}
		self.assertIn(15, documents[curator.RUNTIME_EVIDENCE_PATH]["solenoid_addresses_seen"])
		self.assertNotIn(15, documents[curator.RUNTIME_233_PATH]["solenoid_addresses_seen"])
		tilt = next(item for item in documents[curator.RUNTIME_EVIDENCE_PATH]["named_action_observations"] if item["label"].startswith("monopoly-flippers-and-tilt ") and "plumb bob tilt 2" in item["label"])
		self.assertIn(15, tilt["transitioned_solenoid_addresses"])
		self.assertNotIn(15, tilt["active_solenoid_addresses"])

	def test_runtime_evidence_supports_the_bindings(self) -> None:
		flippers = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-flippers-and-tilt")
		self.assertLessEqual({47, 48}, flippers["left flipper button (public 84)"])
		self.assertEqual({45, 46}, flippers["right flipper button, first contact (public 82)"])
		self.assertEqual({14}, flippers["right flipper button, second contact (public 88)"])
		for button in ("left UK button (public 1)", "right UK button (public 8)"):
			self.assertFalse({33, 34, 35} & flippers[button], button)
		for contact in (82, 84, 88):
			self.assertFalse({14, 45, 46, 47, 48} & flippers[f"flipper contact {contact} after the tilt"], contact)
		shots = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-shots-gameplay")
		for label, output in (
			("upper left bumper (public 49)", 9), ("upper right bumper (public 50)", 10), ("upper bottom bumper (public 51)", 11), ("lower left bumper (public 43)", 3), ("lower right bumper (public 42)", 4),
			("lower bottom bumper (public 41)", 5), ("left slingshot (public 59)", 17), ("right slingshot (public 62)", 18), ("cop drop target falls: public 38 closes", 7),
		):
			self.assertEqual({output}, shots[label] - {19, 20, 21, 22, 23, 29}, label)
		ramps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-ramps-and-orbits")
		for label, output in (("right ramp gate (public 48)", 31), ("center ramp gate (public 31)", 30), ("left ramp gate (public 39)", 30), ("right orbit (public 25)", 32)):
			self.assertIn(output, ramps[label], label)
		locks = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-locks-and-multiball")
		for label in ("center ramp gate (public 31), first lock", "center ramp gate (public 31), second lock", "right ramp gate (public 48): multiball"):
			self.assertFalse({30, 31} & locks[label], label)
		self.assertEqual({1}, self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-stacking-opto")["public 15 raised to 1 in attract mode"])
		kicker = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-lock-kicker")
		self.assertEqual([{8}] * 3, [kicker[f"lock switch {number} closed in attract mode"] for number in (20, 21, 22)])

	def test_the_coil_test_fires_the_public_address_of_every_row(self) -> None:
		steps = self.observations(curator.RUNTIME_EVIDENCE_PATH, "monopoly-single-coil-test")
		for step in range(1, 36):
			expected = {15: {47, 48}, 16: {45, 46}}.get(step, {step})
			fired = [active for label, active in steps.items() if label.endswith(f"coil step {step} fired")]
			self.assertEqual([expected], fired, step)

	def test_mechanisms_own_their_actuators(self) -> None:
		owners = [actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]]
		self.assertEqual(len(owners), len(set(owners)))
		coils = {item["id"] for item in self.definition["outputs"] if item["kind"] in {"coil", "motor", "relay"} and item["binding"]["device"] != 24}
		self.assertEqual(coils, set(owners))
		water = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.water-works-flipper")
		self.assertEqual([{30}], [{self.by_id[sensor]["binding"]["device"] for sensor in position["sensors"]} for position in water["positions"]])
		self.assertNotIn(self.device("input.switch", 40)["id"], json.dumps(self.definition["mechanisms"]))

	def test_cabinet_devices_have_no_playfield_position(self) -> None:
		for address in range(1, 65):
			expected = "cabinet_or_service" if address in CABINET_SWITCHES else "unused" if address in UNUSED_SWITCHES else None
			self.assertEqual(expected, self.device("input.switch", address)["spatial"].get("reason"), address)

	def test_every_placement_agrees_with_its_drawing_callout_or_is_excluded(self) -> None:
		placements = self.placements()
		self.assertEqual(192, len(placements))
		self.assertEqual({"validated"}, {placement["provenance"]["status"] for placement in placements.values()})
		self.assertEqual(set(placements), set(self.callouts["checks"]) | set(self.callouts["excluded_checks"]))
		self.assertEqual({"lamp.49.sign.emitter", *(f"solenoid.{number}.effect" for number in (33, 34, 35)), *(f"switch.{number}.sensor" for number in (15, 33, 34, 35, 36))}, set(self.callouts["excluded_checks"]))
		decisions = drawing_callouts.evaluate(self.callouts, {name: (item["x"], item["y"]) for name, item in placements.items()}, self.callouts["limit"])
		self.assertEqual([], [name for name, decision in decisions["placements"].items() if not decision["agrees"]])
		for name, item in self.callouts["measurements"].items():
			self.assertEqual((placements[name]["x"], placements[name]["y"]), drawing_callouts.measured(self.callouts, name), name)
			if name in self.callouts["checks"]:
				self.assertNotEqual(item["page"], self.callouts["checks"][name]["page"], name)

	def test_measurements_without_a_second_drawing_are_supported_by_their_page(self) -> None:
		unchecked = set(self.callouts["measurements"]) - set(self.callouts["checks"])
		self.assertEqual({"lamp.49.sign.emitter", *(f"solenoid.{number}.effect" for number in (33, 34, 35))}, unchecked)
		def page(name: str) -> tuple[list[float], list[dict]]:
			measurement = self.callouts["measurements"][name]
			return measurement["pixel"], self.callouts["pages"][measurement["page"]]["controls"]
		pixel, controls = page("lamp.49.sign.emitter")
		self.assertTrue(self.inside_hull(pixel, [control["pixel"] for control in controls]))
		pixel, controls = page("solenoid.34.effect")
		self.assertTrue(self.inside_hull(pixel, [control["pixel"] for control in controls]))
		# The flipper shafts are no controls of this fit; they come out near the table's pivots.
		fit = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in controls])
		pivots = [self.device("output.solenoid", coil)["spatial"]["placements"][0] for coil in (48, 46)]
		for side, pivot in zip(("left", "right"), pivots):
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fit, registrations.carried(f"{side}-flipper")["shaft"]), (pivot["x"], pivot["y"])), 0.01, side)
		post = self.device("output.solenoid", 34)["spatial"]["placements"][0]
		self.assertAlmostEqual((pivots[0]["x"] + pivots[1]["x"]) / 2, post["x"], delta=0.005)
		self.assertLess(post["y"] - pivots[0]["y"], 0.03)

	def test_two_drawings_put_the_uk_assemblies_at_the_same_places(self) -> None:
		"""PDF pages 82 and 105 draw all three; neither place is the slot of an adjustable outlane post."""
		pages, scan = self.callouts["pages"], self.callouts["pages"]["playfield-scan"]
		line = lambda controls: drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in controls])
		board = line(scan["controls"])
		for key in ("pdf-82-uk", "pdf-105"):
			controls = pages[key]["controls"]
			corners = [control for control in controls if "scan_pixel" in control]
			self.assertGreaterEqual(len(corners), 10, key)
			for control in corners:
				self.assertLess(drawing_callouts.distance(drawing_callouts.apply(board, control["scan_pixel"]), control["xy"]), 1e-5, control["feature"])
			self.assertLess(max(drawing_callouts.leave_one_out([(tuple(control["pixel"]), tuple(control["xy"])) for control in controls])), 0.008, key)
			for read in pages[key]["reads"]:
				self.assertTrue(self.inside_hull(read["pixel"], [control["pixel"] for control in controls]), (key, read["label"]))
		slots = {read["label"]: drawing_callouts.apply(board, read["pixel"]) for read in scan["reads"] if read["label"].startswith("SLOT")}
		for number, label, slot in ((33, "AUX-1", "SLOT-LEFT"), (34, "AUX-2", None), (35, "AUX-3", "SLOT-RIGHT")):
			place = self.callouts["measurements"][f"solenoid.{number}.effect"]
			self.assertEqual("pdf-82-uk", place["page"])
			outline = next(read["pixel"] for read in pages["pdf-105"]["reads"] if read["label"] == label)
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(line(pages["pdf-105"]["controls"]), outline), place["normalized"]), 0.006, label)
			if slot:
				self.assertGreater(drawing_callouts.distance(slots[slot], place["normalized"]), 0.025, label)

	def test_every_lamp_socket_is_the_one_both_underside_drawings_show(self) -> None:
		sockets = self.callouts["sockets"]
		names = {(f"lamp.{number}.board.emitter" if number in (47, 49) else f"lamp.{number}.emitter"): list(pixel) for number, pixel in LAMP_SOCKETS.items()}
		self.assertEqual(names, {name: pair.get("pdf-110", pair.get("pdf-71")) for name, pair in sockets.items()})
		fits = {page: drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in self.callouts["pages"][page]["controls"]]) for page in ("pdf-71", "pdf-110")}
		# Lamp lights as controls would measure the sockets against the very artwork they are meant to correct.
		self.assertEqual([], [control["feature"] for page in fits for control in self.callouts["pages"][page]["controls"] if "lamp" in control["feature"]])
		self.assertEqual(61, sum(len(pair) == 2 for pair in sockets.values()))
		for name, pair in sockets.items():
			measurement = self.callouts["measurements"][name]
			self.assertEqual(pair[measurement["page"]], measurement["pixel"], name)
			for page, pixel in pair.items():
				self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fits[page], pixel), measurement["normalized"]), 0.0115, (name, page))

	def test_hidden_switches_are_carried_over_from_the_assembly_drawings(self) -> None:
		measured = self.callouts["measurements"]
		for name, limit in (("left-flipper", 3), ("right-flipper", 9)):
			self.assertLess(registrations.largest_left_out_residual(name), limit, name)
		self.assertEqual(list(registrations.carried("left-flipper")[83]), measured["switch.83.sensor"]["pixel"])
		self.assertEqual(list(registrations.carried("right-flipper")[81]), measured["switch.81.sensor"]["pixel"])
		for number, pixel in registrations.trough_switches().items():
			self.assertEqual(list(pixel), measured[f"switch.{number}.sensor"]["pixel"], number)
		# The flipper shafts are no controls, yet they come out on the table's pivots.
		fit = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in self.callouts["pages"]["pdf-82"]["controls"]])
		for side, coil in (("left", 48), ("right", 46)):
			pivot = self.device("output.solenoid", coil)["spatial"]["placements"][0]
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(fit, registrations.carried(f"{side}-flipper")["shaft"]), (pivot["x"], pivot["y"])), 0.006, side)

	def test_shared_and_stacked_parts_stand_where_the_notes_say(self) -> None:
		place = lambda group, address, index=0: self.device(group, address)["spatial"]["placements"][index]
		at = lambda item: (item["x"], item["y"])
		self.assertEqual(sorted(place("input.switch", number)["x"] for number in (33, 34, 35, 36)), [place("input.switch", number)["x"] for number in (33, 34, 35, 36)])
		self.assertEqual(at(place("input.switch", 30)), at(place("output.solenoid", 25)))
		self.assertEqual(at(place("output.solenoid", 6)), at(place("output.solenoid", 13)))
		# The first locked ball rests at the front of the lane, the next ones behind it.
		self.assertTrue(place("input.switch", 22)["y"] > place("input.switch", 21)["y"] > place("input.switch", 20)["y"])
		# Lamp 50 and the lower bulb of flasher 20 light one insert.
		below = next(item for item in self.device("output.solenoid", 20)["spatial"]["placements"] if ".below." in item["id"])
		self.assertLess(drawing_callouts.distance(at(below), at(place("output.lamp", 50))), 0.03)

	def test_display_one_is_announced_but_never_delivered(self) -> None:
		display = self.definition["displays"][1]
		self.assertEqual("playfield", display["physical_location"])
		self.assertEqual(["display.electric-company.display"], [item["id"] for item in display["spatial"]["placements"]])
		note = (ROOT / "knowledge/stern/monopoly-2001.md").read_text(encoding="utf-8")
		self.assertIn("LibPinMAME announces display 1 but delivered no frame for it", note)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_no_retained_run_holds_a_frame_of_display_one(self) -> None:
		for name in (*curator.RUN_MANIFESTS, *curator.RUN_MANIFESTS_233):
			run = load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")
			self.assertEqual({0, 1}, {event["index"] for event in run["events"] if event["event"] == "display_available"}, name)
			# The harness caps recorded frames per display; this summary counts every changed frame.
			self.assertEqual({"0"}, set(run["dmd_event_summary"]), name)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review-artifacts root is not configured")
	def test_the_raw_runs_show_the_timing_the_notes_give(self) -> None:
		def edges(name: str) -> dict[tuple[str, int], list[tuple[float, int]]]:
			found: dict[tuple[str, int], list[tuple[float, int]]] = {}
			for item in load(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence_tool.HARNESS_DIRECTORY / name / "run.json")["events"]:
				if item["event"] in {"solenoid", "switch"} and not item.get("initial"):
					found.setdefault((item["event"], item["number"]), []).append((item["time_s"], item["state"]))
			return found

		def after(found: dict, switch: int, coil: int, state: int = 1, nth: int = 0) -> tuple[float, float]:
			"""Delay from the switch edge to the coil's next rise, and how long the coil stays on."""
			start = [moment for moment, value in found["switch", switch] if value == state][nth]
			rise = next((moment for moment, value in found.get(("solenoid", coil), []) if value and moment >= start), math.inf)
			fall = next((moment for moment, value in found.get(("solenoid", coil), []) if not value and moment > rise), math.inf)
			return rise - start, fall - rise

		def between(low: float, value: float, high: float) -> None:
			self.assertTrue(low < value < high, value)

		shots = edges("monopoly-shots-gameplay")
		between(4, after(shots, 26, 26)[0], 5.5)
		between(6, after(shots, 52, 28)[0], 7)
		between(10, after(shots, 9, 12)[0], 12)
		ramps = edges("monopoly-ramps-and-orbits")
		for switch, coil, low, high in ((48, 31, 1.8, 2.6), (31, 30, 4.8, 5.8), (39, 30, 4.8, 5.8), (25, 32, 1.6, 2.6)):
			delay, length = after(ramps, switch, coil)
			between(0, delay, 0.2)
			between(low, length, high)
		# The orbit the other way round gets no prompt response from the post.
		self.assertGreater(after(ramps, 28, 32)[0], 2)
		# The run never opens 38, so it cannot show that the reset worked.
		self.assertEqual([1], [state for _, state in shots["switch", 38]])
		door = edges("monopoly-bank-door-gameplay")
		for beam in (33, 34, 35, 36):
			between(0.1, after(door, beam, 13)[0], 1.6)
		locks = edges("monopoly-locks-and-multiball")
		for nth in (0, 1):
			self.assertGreater(after(locks, 31, 30, nth=nth)[0], 5)
		self.assertGreater(after(locks, 48, 31)[0], 5)
		launch, kick = after(locks, 48, 2)[0], after(locks, 48, 8)[0]
		between(5.5, launch, 6.5)
		between(1, kick - launch, 1.8)

	def test_a_wrong_recorded_scenario_digest_is_refused(self) -> None:
		import shutil

		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not value:
			self.skipTest("retained review-artifacts root is not configured")
		name = "monopoly-stacking-opto"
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
				evidence_tool._load_run(Path(directory), name, "monopoly", sha256(copy / "manifest.json"))

	def test_the_note_counts_the_retained_runs(self) -> None:
		self.assertEqual((14, 1), (len(curator.RUN_MANIFESTS), len(curator.RUN_MANIFESTS_233)))
		self.assertIn("Fourteen harness runs of `monopoly` and one of `monop233`", (ROOT / "knowledge/stern/monopoly-2001.md").read_text(encoding="utf-8"))

	@staticmethod
	def inside_hull(point: list[float], points: list[list[float]]) -> bool:
		"""True when no line through the point leaves every control strictly on one side."""
		angles = sorted(math.atan2(y - point[1], x - point[0]) for x, y in points)
		gaps = [right - left for left, right in zip(angles, angles[1:] + [angles[0] + 2 * math.pi])]
		return max(gaps) <= math.pi

	def test_the_curator_reproduces_every_artifact(self) -> None:
		curator.check()

	def test_scenarios_name_only_this_game_and_evidence_pins_its_runs(self) -> None:
		for path, game, rom, manifests in (
			(curator.RUNTIME_EVIDENCE_PATH, "monopoly", curator.ROM_ARCHIVE_SHA256, curator.RUN_MANIFESTS),
			(curator.RUNTIME_233_PATH, "monop233", curator.ROM_233_ARCHIVE_SHA256, curator.RUN_MANIFESTS_233),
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
		copy = (root / curator.EXTRACTION_RELATIVE_PATH).with_suffix(".vpx")
		extracted = root / curator.EXTRACTION_RELATIVE_PATH
		self.assertEqual((curator.TABLE_SHA256, curator.READABLE_COPY_SHA256, curator.SCRIPT_SHA256), (sha256(table), sha256(copy), sha256(extracted / "script.vbs")))
		# The readable copy differs from the retained table's contents in the one gate type vpxtool cannot read.
		original, readable = table.read_bytes(), copy.read_bytes()
		self.assertEqual(len(original), len(readable))
		gate, *padding = [index for index, (one, two) in enumerate(zip(original, readable)) if one != two]
		self.assertEqual((b"GATY\0\0\0\0", b"GATY\1\0\0\0"), (original[gate - 4:gate + 4], readable[gate - 4:gate + 4]))
		# Every other difference lies behind the end marker of that stream, in the same 64-byte sector.
		end = original.index(b"ENDB", gate) + 4
		self.assertTrue(all(end <= index < end + 64 for index in padding))
		library = root / "libraries/vpinmame-3.61"
		self.assertEqual((curator.VPM_SEGA_SHA256, curator.VPM_CORE_SHA256), (sha256(library / "sega.vbs"), sha256(library / "core.vbs")))
		self.assertEqual(seed_tool.canonical(seed_tool.build(extracted, copy)).encode("utf-8"), curator.SPATIAL_SEED_PATH.read_bytes())

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "retained manual root is not configured")
	def test_the_retained_manuals_and_photographs_match_their_pins(self) -> None:
		import jsonschema

		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		directory = f"by-machine/{curator.MACHINE_ID}"
		pins = {"manual.pdf": curator.MANUAL_SHA256, "ipdb-4505.html": curator.IPDB_CAPTURE_SHA256, "photos/playfield-scan-75dpi.png": curator.SCAN_SHA256}
		pins |= {name: digest for name, digest, *_ in curator.BULLETINS.values()} | {f"photos/{name}": digest for name, digest, *_ in (*curator.PHOTOS.values(), curator.OUTLANE_PHOTO)}
		for name, digest in pins.items():
			self.assertEqual(digest, sha256(root / directory / name), name)
		records = {item["relative_path"]: item for item in load(root / "manifest.json")["documents"] if item.get("machine_id") == curator.MACHINE_ID}
		schema = load(ROOT / "schemas/manual-cache.schema.json")["properties"]["documents"]["items"]
		self.assertLessEqual({f"{directory}/{name}" for name in pins if name.endswith(".pdf")}, set(records))
		for path, record in records.items():
			self.assertEqual(record["sha256"], sha256(root / path), path)
			jsonschema.validate(record, schema)


if __name__ == "__main__":
	unittest.main()

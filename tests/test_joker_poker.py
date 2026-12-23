"""Identity, System 1 routing, wiring, placement and evidence guards for Joker Poker."""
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
import curate_joker_poker as curator
import joker_poker_runtime_evidence as runtime
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine


def addressed(items, group):
	return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


def point(item, index=0):
	placement = item["spatial"]["placements"][index]
	return placement["x"], placement["y"]


class JokerPokerTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION_PATH)
		cls.switches = addressed(cls.definition["inputs"], curator.SWITCH)
		cls.dips = addressed(cls.definition["inputs"], curator.DIP)
		cls.solenoids = addressed(cls.definition["outputs"], curator.SOLENOID)
		cls.lamps = addressed(cls.definition["outputs"], curator.LAMP)
		cls.mechanisms = {item["id"]: item for item in cls.definition["mechanisms"]}
		cls.evidence = load_json(ROOT / curator.RUNTIME_PATH)
		cls.runs = cls.evidence["runtime"]["observations"]["runs"]

	def copy_inputs(self, target: Path) -> None:
		for path in (curator.OBJECTS_PATH, curator.PHOTOS_PATH, curator.RUNS_PATH, curator.KNOWLEDGE_SEED_PATH, curator.RUNTIME_PATH):
			(target / path).parent.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(ROOT / path, target / path)
		shutil.copytree(ROOT / curator.EXCERPTS, target / curator.EXCERPTS)

	def test_identity_and_single_driver(self):
		machine = self.definition["machine"]
		self.assertEqual((curator.MACHINE_ID, "417 SS", 1978, 1306, "GR9o1-MQjj8"), (machine["id"], machine["model_number"], machine["year"], machine["ipdb_id"], machine["opdb_id"]))
		self.assertEqual([("jokrpokr", "gts1", "identical")], [(driver["id"], driver["clone_of"], driver["physical_compatibility"]) for driver in self.definition["drivers"]])
		self.assertEqual(("pinmame.gts1", "0x100000000", True), tuple(self.definition["controller"][key] for key in ("platform", "hardware_generation", "inversion_applied_by_emulator")))
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(["author_ready"], [entry["coverage_status"] for entry in catalog["machines"] if entry["id"] == curator.MACHINE_ID])
		self.assertFalse((ROOT / curator.PARTIAL_PATH).exists())
		self.assertFalse((ROOT / "machines/stubs/pinmame/jokrpokr.json").exists())

	def test_every_controller_address_is_settled(self):
		self.assertEqual(set(range(-8, 0)) | {10 * line + strobe for line in range(8) for strobe in range(8)} | set(range(81, 89)), set(self.switches))
		self.assertEqual((set(range(1, 25)), set(range(1, 49)), set(range(1, 65))), (set(self.dips), set(self.solenoids), set(self.lamps)))
		used = lambda items: {address for address, item in items.items() if item["availability"] == "used"}
		self.assertEqual(runtime.ASSIGNED_CELLS | {0, 4, 56, 66, 76, 82, 84}, used(self.switches))
		self.assertEqual(set(range(1, 25)) - {15, 16, 24}, used(self.dips))
		self.assertEqual({*range(1, 9), 17, 45, 46, 47, 48}, used(self.solenoids))
		self.assertEqual({*range(1, 5), *range(8, 34)}, used(self.lamps))
		self.assertEqual({"virtual"}, {self.lamps[address]["kind"] for address in range(29, 34)})
		self.assertEqual(set(), {item["availability"] for item in self.definition["inputs"] + self.definition["outputs"]} - {"used", "unused"})

	def test_only_the_slam_circuit_is_normally_closed(self):
		self.assertEqual([76], [address for address, item in self.switches.items() if item.get("normally_closed")])
		self.assertEqual(2, self.switches[76]["physical"]["quantity"])

	def test_reset_groups_and_relays(self):
		self.assertEqual({1: "relay", 2: "relay", 17: "coil"}, {address: item["kind"] for address, item in self.lamps.items() if item["kind"] not in ("lamp", "virtual")})
		groups = {"ten-jacks": (self.solenoids[6], (21, 22, 23)), "queens": (self.solenoids[7], (31, 32, 33)), "kings": (self.lamps[17], (41, 42, 43, 44)), "aces-joker": (self.solenoids[8], (50, 51, 52, 53, 54))}
		for name, (coil, switches) in groups.items():
			bank = self.mechanisms[f"mechanism.{name}"]
			self.assertEqual([coil["id"]], bank["actuators"])
			self.assertEqual([self.switches[address]["id"] for address in switches], bank["sensors"])
		self.assertEqual("switch.joker-drop", self.switches[52]["id"])
		self.assertEqual("Q17 pre-driver (MPS-A13), 2N5875 under the playfield", self.lamps[17]["wiring"]["driver_transistor"])

	def test_wiring_follows_the_chart(self):
		self.assertEqual({"board": "A1 CPU board", "drive_connection": "A1J7-7", "drive_wire": "Green", "return_connection": "A1J7-15", "return_wire": "Purple-White"}, self.switches[53]["wiring"])
		# The coin door and the cabinet front hang on A1J6, the playfield on A1J7.
		self.assertEqual({0: ("A1J6-8", "A1J6-3"), 1: ("A1J6-4", "A1J6-3"), 2: ("A1J6-5", "A1J6-3"), 3: ("A1J6-6", "A1J6-3"), 4: ("A1J6-7 and A1J7-6", "A1J6-3 and A1J7-12")},
			{address: tuple(self.switches[address]["wiring"][key] for key in ("drive_connection", "return_connection")) for address in range(5)})
		for address, item in self.switches.items():
			if address >= 10 and "drive_wire" in item.get("wiring", {}):
				self.assertRegex(item["wiring"]["drive_connection"] + " " + item["wiring"]["return_connection"], r"^A1J7-\d+ A1J7-\d+$")
		self.assertEqual(("A3J5-15", "Wht-Grn", "Q04 (MPS-U45)"), tuple(self.lamps[4]["wiring"][key] for key in ("control_connection", "control_wire", "driver_transistor")))
		self.assertEqual(("A3J4-2", "Orn-Blk", "Q29 - Q45 (MPS-U45 - 2N3055)", "Red"), tuple(self.solenoids[8]["wiring"][key] for key in ("control_connection", "control_wire", "driver_transistor", "power_wire")))
		self.assertEqual({1: "A-5195", 2: "A-5195", 3: "A-17876", 4: "A-17876", 5: "A-17876", 6: "A-18102", 7: "A-18102", 8: "A-17891"}, {address: self.solenoids[address]["physical"]["part_number"] for address in range(1, 9)})
		self.assertEqual("A-18318", self.lamps[17]["physical"]["part_number"])

	def test_a_chart_that_differs_from_the_factory_drawings_is_rejected(self):
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			curator.output_wiring(target)
			curator.switch_wiring(target)
			coil = "| Sol. 8 | \"A\" Drop Target Bank Reset | Controlled | Red | 2 Amp Slo-Blo | Wht-Blk | Orn-Blk | [blank] | "
			for path, before, after, check in ((curator.CHART_EXCERPT, "| Q17 | J5-1 | L17 |", "| Q17 | J5-2 | L17 |", curator.output_wiring),
					(curator.CHART_EXCERPT, coil + "A3J4-2 |", coil + "A3J4-3 |", curator.output_wiring),
					(curator.CHART_EXCERPT, coil, coil.replace("Orn-Blk", "Orn-Wht"), curator.output_wiring),
					(curator.FACTORY_EXCERPT, "| strobe 3 | A1J7-7 |", "| strobe 3 | A1J7-6 |", curator.switch_wiring),
					(curator.FACTORY_EXCERPT, "| strobe 4 | A1J7-6 | A1J6-7 | PUR |", "| strobe 4 | A1J7-6 | A1J6-7 | BL |", curator.switch_wiring),
					(curator.FACTORY_EXCERPT, "| 53 | \"A\" DROP TARGET SW. | SL & BLK |", "| 53 | \"A\" DROP TARGET SW. | GR & BLK |", curator.switch_wiring),
					(curator.FACTORY_EXCERPT, "| 52 | JOKER DROP TARGET SW. |", "| 52 | \"A\" DROP TARGET SW. |", curator.switch_wiring),
					(curator.FACTORY_EXCERPT, "| 41 | \"K\" DROP TARGET SW. |", "| 14 | \"K\" DROP TARGET SW. |", curator.switch_wiring)):
				original = (target / path).read_bytes()
				self.assertEqual(1, original.count(before.encode()), before)
				(target / path).write_bytes(original.replace(before.encode(), after.encode()))
				with self.subTest(after), self.assertRaises(RuntimeError):
					check(target)
				(target / path).write_bytes(original)

	def test_shoot_again_has_a_second_bulb_in_the_backbox(self):
		lamp = self.lamps[4]
		self.assertEqual((2, 1), (lamp["physical"]["quantity"], len(lamp["spatial"]["placements"])))
		self.assertIn(curator.LIT_GLASS, lamp["provenance"]["source_refs"])
		self.assertIn("on this output is inferred", lamp["physical"]["notes"])

	def test_spotted_rank_flags_have_nothing_to_light(self):
		inserts = {int(name[1:]) for name in load_json(ROOT / curator.PHOTOS_PATH)["above"]["controls"] if name[0] == "l"}
		self.assertEqual(21, len(inserts))
		self.assertEqual({address for address, item in self.lamps.items() if item["kind"] == "lamp" and item["spatial"]["status"] == "validated"}, inserts)
		self.assertEqual({runtime.RANK_FLAGS[rank]: (rank, runtime.RANK_LAMPS[rank]) for rank in runtime.RANK_FLAGS}, curator.SPOT_FLAGS)
		for address in curator.SPOT_FLAGS:
			self.assertEqual("not_applicable", self.lamps[address]["spatial"]["status"])
			self.assertEqual(f"lamp.unresolved-{address}", self.lamps[address]["id"])

	def test_published_ids_stay(self):
		"""The IDs of the record this one replaced, written down here and not taken from the curator."""
		published = sorted(f"{item['binding']['group']}:{item['binding']['device']}={item['id']}" for item in self.definition["inputs"] + self.definition["outputs"] if not item["binding"]["group"].startswith("physical."))
		self.assertEqual((216, "39ae221beb6cfb62c37ff449a0e10406aabb2e088dafb2a7068be05f9f2210f0"), (len(published), hashlib.sha256("\n".join(published).encode()).hexdigest()))
		for prefix, devices, addresses in (("switch", self.switches, (5, 14, 15, 24, 25, 34, 35, 45, 46, 55, *range(60, 66), *range(70, 76))), ("solenoid", self.solenoids, range(9, 13)), ("lamp", self.lamps, (5, 6, 7, *range(29, 45)))):
			for address in addresses:
				self.assertEqual(f"{prefix}.unresolved-{address}", devices[address]["id"])
		placements = {10: "bumper1 bumper2", 11: "sw11 sw11b", 12: "sw12 sw12b sw12d", 13: "sw13 sw13b", 40: "sw40a sw40b sw40c sw40d sw40e sw40f sw40g sw40h sw40i sw40j leftslingshot"}
		placements |= {address: f"sw{address}" for address in (20, 21, 22, 23, 30, 31, 32, 33, 41, 42, 43, 44, 50, 51, 52, 53, 54)}
		for address, identifiers in placements.items():
			self.assertEqual(identifiers.split(), [placement["id"] for placement in self.switches[address]["spatial"]["placements"]])

	def test_option_switches_keep_their_printed_numbers(self):
		self.assertEqual(["S4", "S3", "S2", "S1", "S8", "S7", "S6", "S5", *(f"S{number}" for number in range(9, 25))], [self.dips[address]["aliases"][-1]["value"] for address in range(1, 25)])

	def test_displays_follow_the_driver(self):
		self.assertEqual([(12, 6), (18, 6), (0, 6), (6, 6), (40, 2), (32, 2)], [(item["segment_start"], item["width"]) for item in self.definition["displays"]])

	def test_placements(self):
		self.assertEqual({10: 2, 11: 2, 12: 3, 13: 2, 40: 11}, {address: len(item["spatial"]["placements"]) for address, item in self.switches.items() if len(item["spatial"].get("placements", [])) > 1})
		# The cards run left to right, the kings rear to front.
		for bank, axis in (((22, 23), 0), ((31, 32, 33), 0), ((41, 42, 43, 44), 1), ((50, 51, 52, 53, 54), 0)):
			line = [point(self.switches[address])[axis] for address in bank]
			self.assertEqual(sorted(line), line)
		self.assertLess(point(self.switches[21])[0], point(self.switches[22])[0])
		# The bonus arrows run front to rear from 1,000 to 5,000.
		arrows = [point(self.lamps[address])[1] for address in (18, 16, 15, 13, 14)]
		self.assertEqual(sorted(arrows, reverse=True), arrows)
		for lamp, switch, index in ((23, 11, 0), (27, 11, 1), (21, 12, 0), (25, 12, 1), (26, 12, 2), (22, 13, 0), (24, 13, 1), (19, 30, 0)):
			nearest = min(((curator.photo_fit.distance(point(self.lamps[lamp]), point(self.switches[address], number)), address, number) for address in (11, 12, 13, 30) for number in range(len(self.switches[address]["spatial"]["placements"]))))
			self.assertEqual((switch, index), nearest[1:], lamp)
		parts = load_json(ROOT / curator.REPORT_PATH)["under_playfield_parts"]
		direct = addressed(self.definition["outputs"], curator.DIRECT)
		for coil, part in ((self.solenoids[1], "outhole coil"), (self.solenoids[6], "ten and jacks reset coil"), (self.solenoids[7], "queens reset coil"), (self.lamps[17], "kings reset coil"), (self.solenoids[8], "aces reset coil"), (direct[3], "kicking rubber coil")):
			self.assertEqual([tuple(parts[part])], [(placement["x"], placement["y"]) for placement in coil["spatial"]["placements"]])

	def test_every_placement_is_checked_or_accounted_for(self):
		report = load_json(ROOT / curator.REPORT_PATH)
		placements = {placement["id"] for item in self.definition["inputs"] + self.definition["outputs"] if item["spatial"]["status"] == "validated" for placement in item["spatial"]["placements"]}
		checked, photographed = set(report["photo_check"]["placements"]), set(report["photograph_placements"])
		lighting = set(report["general_illumination"])
		self.assertEqual({"coil.pop-bumper-left.effect", "coil.pop-bumper-right.effect", "leftslingshot", "signal.left-flipper-48.effect", "signal.right-flipper-46.effect-1", "signal.right-flipper-46.effect-2"}, set(report["table_projections"]))
		self.assertEqual({"switch.tilt.sensor", "switch.outhole.sensor", "switch.pop-bumper-left-firing.sensor", "switch.pop-bumper-right-firing.sensor", "bumper1", "bumper2", "switch.left-flipper-end-of-stroke.sensor", "switch.right-flippers-end-of-stroke.sensor-1", "switch.right-flippers-end-of-stroke.sensor-2", *(f"{identifier}.sensor" for identifier in curator.KICKING_CONTACTS), *(f"sw40{letter}" for letter in "abcdefghij"), *(f"{identifier}.effect" for identifier in curator.COILS_FROM_BELOW)}, photographed)
		self.assertEqual(placements, checked | photographed | lighting | set(report["lamp_openings"]))
		self.assertFalse(checked & photographed)
		self.assertEqual(len(placements), report["placement_count"])
		self.assertLessEqual({"signal.left-flipper-48.effect", "signal.right-flipper-46.effect-1", "signal.right-flipper-46.effect-2", "coil.pop-bumper-left.effect", "coil.pop-bumper-right.effect"}, checked)

	def test_contacts_behind_rubber_come_from_the_photograph(self):
		contacts = self.switches[40]["spatial"]["placements"]
		objects = load_json(ROOT / curator.OBJECTS_PATH)["objects"]
		for index, name in enumerate(curator.PLAYFIELD_SWITCHES[40][2][:10]):
			self.assertNotEqual(objects[name], [contacts[index]["x"], contacts[index]["y"]])
			self.assertIn(curator.ABOVE, contacts[index]["provenance"]["source_refs"])
		self.assertEqual(objects["LeftSlingShot"], [contacts[10]["x"], contacts[10]["y"]])

	def test_tilt_places_only_its_playfield_contact(self):
		tilt = self.switches[4]
		self.assertEqual((2, "validated"), (tilt["physical"]["quantity"], tilt["spatial"]["status"]))
		self.assertEqual([(0.364, 0.747)], [(placement["x"], placement["y"]) for placement in tilt["spatial"]["placements"]])

	def test_placements_stay_inside_the_checked_photographs(self):
		devices = copy.deepcopy(self.definition["inputs"])
		curator.check_placements_enclosed(devices, ROOT)
		next(item for item in devices if item["id"] == "switch.tilt")["spatial"]["placements"][0]["y"] = 0.98
		with self.assertRaisesRegex(RuntimeError, "outside the checked part"):
			curator.check_placements_enclosed(devices, ROOT)

	def test_a_moved_object_or_swapped_target_is_rejected(self):
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			self.copy_inputs(target)
			original = load_json(ROOT / curator.OBJECTS_PATH)
			def moved(objects): objects["l15"][0] += 0.05
			def swapped(objects): objects["sw50"], objects["sw54"] = objects["sw54"], objects["sw50"]
			def rubber(objects): objects["sw40d"][1] += 0.05
			for change in (moved, swapped, rubber):
				changed = copy.deepcopy(original)
				change(changed["objects"])
				(target / curator.OBJECTS_PATH).write_bytes(canonical_bytes(changed))
				with self.subTest(change.__name__), self.assertRaises(RuntimeError):
					curator.photo_measurements(target)

	def test_a_contact_has_a_notch_or_a_hole_and_not_both(self):
		original = curator.load_json
		def read(path):
			data = copy.deepcopy(original(path))
			if Path(path).name == curator.PHOTOS_PATH.name:
				data["above"]["scoring_contact_holes"]["sw40b"] = data["above"]["scoring_contact_notches"]["sw40b"]
			return data
		with patch.object(curator, "load_json", side_effect=read), self.assertRaisesRegex(RuntimeError, "in a notch and in a hole"):
			curator.passive_contacts()

	def test_tilt_relay_holds_until_the_outhole_opens(self):
		self.assertRegex(self.runs["tilt-and-slam"]["note"], r"Lamp 2 stays on through \d+ pulses of solenoid 1 and goes off 0\.\d+ s after switch 66 opens")
		event = lambda kind, number, state, time: {"event": kind, "number": number, "state": state, "time_s": time}
		events = [event("switch", 4, 1, 1), event("lamp", 2, 1, 1.1), event("switch", 66, 1, 2), event("solenoid", 1, 1, 2.5), event("switch", 66, 0, 3), event("lamp", 2, 0, 3.1), event("solenoid", 8, 1, 3.2)]
		runtime.tilt_release(events)
		with self.assertRaises(RuntimeError):
			runtime.tilt_release([event("lamp", 2, 0, 2.6) if item["event"] == "lamp" and not item["state"] else item for item in events])
		behavior = self.mechanisms["mechanism.game-and-tilt-relays"]["behavior"]
		self.assertIn("lets T go when the outhole switch opens", behavior)
		self.assertIn("With S12 off the game ends at once", behavior)

	def test_flippers_answer_only_during_a_game(self):
		def run(**raised):
			return {"steps": [{"label": f"00{index} {label}", "transitions": {"solenoids": [{"number": number, "states": [1, 0]} for number in raised.get(key, ())]}}
				for index, (key, label) in enumerate((("before", "left flipper button before the game"), ("early", "right flipper button before the game"), ("dead", "left flipper button while tilted"), ("left", "left flipper button"), ("right", "right flipper button"), ("tilted", "right flipper button while tilted"), ("second", "left flipper button on ball 2")))]}
		good = {"left": (47, 48), "right": (45, 46), "second": (47, 48)}
		runtime.check_flippers(run(**good))
		for broken in ({**good, "tilted": (45, 46)}, {**good, "before": (47, 48)}, {**good, "left": (45, 46)}):
			with self.assertRaises(RuntimeError):
				runtime.check_flippers(run(**broken))
		falling = run(**good)
		for step in falling["steps"]:
			for entry in step["transitions"]["solenoids"]:
				entry["states"] = [0]
		hidden = run(**good)
		hidden["steps"].insert(0, {"label": "009 left flipper button before the game", "transitions": {"solenoids": [{"number": 47, "states": [1, 0]}]}})
		for broken in (falling, {"steps": []}, hidden):
			with self.assertRaises(RuntimeError):
				runtime.check_flippers(broken)
		self.assertEqual(["switch.right-flipper-button", "switch.right-flippers-end-of-stroke"], self.mechanisms["mechanism.right-flippers"]["sensors"])

	def test_outputs_in_play_are_the_fitted_ones(self):
		run = lambda number: {"events": [{"event": "lamp", "number": number, "state": 1}]}
		runtime.check_outputs_in_play({"gameplay": run(33), "service": run(44)})
		for number in (5, 34):
			with self.assertRaisesRegex(RuntimeError, "unexpected lamp"):
				runtime.check_outputs_in_play({"gameplay": run(number)})
		close = lambda number, step=12: {"event": "switch", "number": number, "state": 1, "step": step}
		steps = [{"step": 12, "label": "012 unwired cell 62"}, {"step": 13, "label": "013 pop bumper control after"}]
		lamp = lambda number: {"event": "lamp", "number": number, "state": 1}
		opened = {**close(62), "state": 0}
		good = [close(62), lamp(5), lamp(6), lamp(7), opened]
		runtime.check_outputs_in_play({"unwired-a": {"steps": steps, "events": good}})
		later = [{**event, "step": 13} if event["event"] == "switch" else event for event in good]
		for name, events in (("unwired-a", later), ("unwired-a", [*good[:-1], {**opened, "step": 13}]), ("unwired-a", [*good, lamp(34)]), ("unwired-a", [close(61), lamp(5)]), ("unwired-a", [*good, lamp(5)]), ("gameplay", good), ("unwired-a", good[:3]), ("unwired-a", good[:4]), ("unwired-a", [*good[:2], opened, close(62), *good[2:]])):
			with self.assertRaisesRegex(RuntimeError, "unexpected lamp|cell 62"):
				runtime.check_outputs_in_play({name: {"steps": steps, "events": events}})
		for address in range(5, 8):
			self.assertIn("only if the host closes switch 62", self.lamps[address]["physical"]["notes"])

	def test_kings_reset_needs_the_relay_supply(self):
		lamp = lambda number, state=1: {"event": "lamp", "number": number, "state": state, "time_s": 0.0}
		self.assertEqual((1, {}), runtime.check_kings_supply({"run": {"events": [lamp(1), lamp(17), lamp(17, 0)]}}))
		self.assertEqual((1, {"run": 0.0}), runtime.check_kings_supply({"run": {"events": [lamp(1), lamp(17), lamp(17, 0), lamp(17)]}}))
		self.assertTrue(any("pulses seen from start to end" in note["text"] and "no falling edge was observed" in note["text"] for note in self.evidence["recreation_notes"]))
		for events in ([lamp(17)], [lamp(1), lamp(2), lamp(17)], [lamp(1), lamp(1, 0), lamp(17)], [lamp(1), lamp(17), lamp(2)], [lamp(1), lamp(17), lamp(1, 0)], [lamp(1), lamp(17)], []):
			with self.assertRaises(RuntimeError):
				runtime.check_kings_supply({"run": {"events": events}})
		kings = self.lamps[17]
		self.assertEqual("coil.kings-reset", kings["id"])
		self.assertIn("only pull while the Q relay is on and the T relay is off", kings["physical"]["notes"])
		self.assertIn(curator.COIL_FEED, kings["provenance"]["source_refs"])
		chart = curator.output_wiring(ROOT)
		gated = (ROOT / curator.EXCERPTS / "technical-chart.md").read_text(encoding="utf-8")
		for name in ('L17 | "K" Drop Target Bank Reset | Controlled', "[blank] | Left Flipper | Directly", "[blank] | Left Pop Bumper | Directly", "[blank] | Kicking Rubber | Directly"):
			self.assertIn(f"| {name} | Brn-Blk |", gated)
		self.assertEqual("Not Used", chart["L05"]["printed"])

	def test_established_ids_stay(self):
		self.assertEqual([f"dip.cpu-{address}" for address in range(1, 25)], [self.dips[address]["id"] for address in range(1, 25)])
		self.assertEqual(["display.player-1", "display.player-2", "display.player-3", "display.player-4", "display.ball", "display.credits"], [display["id"] for display in self.definition["displays"]])

	def test_an_output_the_chart_names_cannot_be_unused(self):
		measured = curator.photo_measurements()
		chart = curator.output_wiring(ROOT)
		for code in ("L05", "L29"):
			changed = copy.deepcopy(chart)
			changed[code]["printed"] = "Fitted Backbox Lamp"
			with patch.object(curator, "output_wiring", return_value=changed), self.assertRaisesRegex(RuntimeError, "names a load"):
				curator.build_outputs(ROOT, measured)

	def test_lamp_sockets_are_seen_from_below(self):
		report = load_json(ROOT / curator.REPORT_PATH)
		for address in curator.LAMPS:
			identifier = self.lamps[address]["id"] + ".emitter"
			self.assertEqual(address != 28, "socket_from_below" in report["lamp_openings"][identifier], address)
			self.assertNotIn(identifier, report["photo_check"]["placements"])
			placement = self.lamps[address]["spatial"]["placements"][0]
			self.assertEqual(report["lamp_openings"][identifier]["point"], [placement["x"], placement["y"]])
			self.assertEqual(curator.BACK, placement["provenance"]["source_refs"][0])

	def test_lamp_openings_do_not_lean_on_the_table_inserts(self):
		expected = curator.lamp_openings()
		self.assertEqual(21, len(expected))
		original = curator.load_json

		def changed(edit):
			def read(path):
				data = copy.deepcopy(original(path))
				edit(Path(path).name, data)
				return data
			return patch.object(curator, "load_json", side_effect=read)

		def shift_insert(name, data):
			if name == curator.OBJECTS_PATH.name:
				data["objects"]["l21"][0] += 0.002

		def shift_opening(name, data):
			if name == curator.PHOTOS_PATH.name:
				data["back"]["controls"]["l28"][0] += 30

		def drop_outline(name, data):
			if name == curator.PHOTOS_PATH.name:
				data["back"]["outline"], data["above"]["outline"] = {}, {}

		def drop_artwork(name, data):
			if name == curator.PHOTOS_PATH.name:
				data["above"]["artwork"]["points"] = []

		def shift_insert_pixel(name, data):
			if name == curator.PHOTOS_PATH.name:
				data["above"]["controls"]["l21"][0] += 30

		def shift_socket(name, data):
			if name == curator.PHOTOS_PATH.name:
				data["below"]["controls"]["l25"][1] += 60

		with changed(shift_insert):
			self.assertEqual({name: row["point"] for name, row in expected.items()}, {name: row["point"] for name, row in curator.lamp_openings().items()})
		for edit in (shift_opening, drop_outline, drop_artwork, shift_insert_pixel, shift_socket):
			with changed(edit), self.assertRaises(RuntimeError):
				curator.lamp_openings()

	def test_a_tilt_leaves_the_backglass_legends_their_supply(self):
		self.assertIn("The T relay cuts the playfield bulb only", self.lamps[4]["physical"]["notes"])
		self.assertIn("a tilt does not darken it", self.lamps[3]["physical"]["notes"])
		for address in (3, 4):
			self.assertLessEqual({curator.LIGHT_BOX, curator.BOTTOM_BOARD}, set(self.lamps[address]["provenance"]["source_refs"]))

	def test_flipper_coils_stand_at_their_pivots(self):
		objects = load_json(ROOT / curator.OBJECTS_PATH)["objects"]
		for address, pivots in ((46, ["RightFlipper", "RightFlipper1"]), (48, ["LeftFlipper"])):
			coil, copy_ = self.solenoids[address], self.solenoids[address - 1]
			self.assertEqual(("coil", len(pivots), "A-17875"), (coil["kind"], coil["physical"]["quantity"], coil["physical"]["part_number"]))
			self.assertEqual([tuple(objects[name]) for name in pivots], [point(coil, index) for index in range(len(pivots))])
			self.assertEqual(("virtual", "not_applicable"), (copy_["kind"], copy_["spatial"]["status"]))
			self.assertLessEqual({curator.SCRIPT, curator.CORPUS, curator.CORE_LIBRARY}, set(coil["provenance"]["source_refs"]))
		# Tables bind these names, so they stay although the outputs are coils.
		self.assertEqual(["signal.right-flipper-46"], self.mechanisms["mechanism.right-flippers"]["actuators"])
		self.assertEqual(["signal.left-flipper-48"], self.mechanisms["mechanism.left-flipper"]["actuators"])

	def test_general_illumination(self):
		circuits = addressed(self.definition["outputs"], curator.ILLUMINATION)
		self.assertEqual({1: "gi.playfield", 2: "gi.backbox", 3: "gi.coin-chutes"}, {number: item["id"] for number, item in circuits.items()})
		self.assertEqual((19, 19), (circuits[1]["physical"]["quantity"], len(circuits[1]["spatial"]["placements"])))
		self.assertIn("dark while lamp output 2 is on", circuits[1]["physical"]["notes"])
		for number in (2, 3):
			self.assertEqual("not_applicable", circuits[number]["spatial"]["status"])
		self.assertNotIn("quantity", circuits[2]["physical"])
		original = curator.load_json
		for view, part in (("back", "general_illumination_holes"), ("below", "general_illumination_sockets"), ("above", "general_illumination_holes")):
			def read(path):
				data = copy.deepcopy(original(path))
				if Path(path).name == curator.PHOTOS_PATH.name:
					data[view][part]["queens"][0] += 45
				return data
			with self.subTest(view), patch.object(curator, "load_json", side_effect=read), self.assertRaisesRegex(RuntimeError, "queens"):
				curator.illumination()

	def test_contacts_the_cpu_does_not_read(self):
		contacts = addressed(self.definition["inputs"], curator.CONTACT)
		self.assertEqual([False] * 4 + [True] * 2, [contacts[number]["normally_closed"] for number in range(1, 7)])
		self.assertEqual([1, 1, 1, 1, 1, 2], [len(contacts[number]["spatial"]["placements"]) for number in range(1, 7)])
		self.assertEqual([], [item for contact in contacts.values() for item in contact["aliases"]])
		self.assertEqual(["switch.pop-bumper-left-firing", "switch.pop-bumper-right-firing", "switch.pop-bumpers"], self.mechanisms["mechanism.pop-bumpers"]["sensors"])
		self.assertEqual(["switch.kicking-rubber-firing-rear", "switch.kicking-rubber-firing-front", "switch.ten-point-contacts"], self.mechanisms["mechanism.kicking-rubber"]["sensors"])
		self.assertLess(point(contacts[3])[1], point(contacts[4])[1])
		original = curator.load_json
		def read(path):
			data = copy.deepcopy(original(path))
			if Path(path).name == curator.PHOTOS_PATH.name:
				data["below"]["kicking_rubber_switches"]["firing switch, rear"][1] += 60
			return data
		with patch.object(curator, "load_json", side_effect=read), self.assertRaisesRegex(RuntimeError, "firing switch, rear"):
			curator.kicking_rubber_contacts()

	def test_outhole_switch_is_placed_where_the_photograph_shows_it(self):
		self.assertEqual(tuple(curator.under_playfield_parts()["outhole switch"]), point(self.switches[66]))

	def test_hard_wired_coils_and_legends(self):
		coils, legends = (addressed(self.definition["outputs"], group) for group in (curator.DIRECT, curator.LEGEND))
		self.assertEqual({1: ("coil.pop-bumper-left", "A-1496"), 2: ("coil.pop-bumper-right", "A-1496"), 3: ("coil.kicking-rubber", "A-5194"), 4: ("coil.coin-lockout", "A-16890")}, {number: (item["id"], item["physical"]["part_number"]) for number, item in coils.items()})
		self.assertEqual(["coil.pop-bumper-left", "coil.pop-bumper-right"], self.mechanisms["mechanism.pop-bumpers"]["actuators"])
		self.assertEqual(["coil.kicking-rubber"], self.mechanisms["mechanism.kicking-rubber"]["actuators"])
		self.assertEqual("not_applicable", coils[4]["spatial"]["status"])
		self.assertEqual(["ball-in-play", "game-over", "match", "tilt"], [legends[number]["id"].removeprefix("lamp.").removesuffix("-legend") for number in range(1, 5)])
		for number, item in legends.items():
			self.assertEqual(("lamp", "not_applicable"), (item["kind"], item["spatial"]["status"]))
			self.assertIn(f"lamp output {2 if number == 4 else 1})", item["physical"]["notes"])

	def test_checks_beyond_the_points_from_below_are_disclosed(self):
		coarse = curator.coarse_checks()
		self.assertEqual([], coarse["above"])
		self.assertEqual(["Drain"], coarse["back"])
		self.assertEqual([], coarse["below"])
		self.assertEqual(coarse, load_json(ROOT / curator.REPORT_PATH)["coarse_checks"])

	def test_projections_cite_what_ties_them_to_their_anchor(self):
		placements = {placement["id"]: placement for item in self.definition["inputs"] + self.definition["outputs"] for placement in item["spatial"].get("placements", [])}
		for identifier in load_json(ROOT / curator.REPORT_PATH)["table_projections"]:
			self.assertLessEqual({curator.TABLE, curator.GUIDE, curator.BELOW}, set(placements[identifier]["provenance"]["source_refs"]), identifier)
		parts = curator.under_playfield_parts()
		for number, side in enumerate(("left", "right"), 1):
			stack = tuple(parts[f"{side} bumper contacts"])
			self.assertEqual(stack, point(addressed(self.definition["inputs"], curator.CONTACT)[number]))
			self.assertEqual(stack, point(self.switches[10], number - 1))

	def test_tilt_relay_cites_the_drawings_that_limit_it(self):
		relay = self.lamps[2]
		self.assertLessEqual({curator.LIGHT_BOX, curator.BOTTOM_BOARD}, set(relay["provenance"]["source_refs"]))
		self.assertIn("High Game to Date (3) and Shoot Again (4)", relay["physical"]["notes"])

	def test_the_corpus_script_is_cited_where_it_binds(self):
		source = next(item for item in self.definition["sources"] if item["id"] == curator.CORPUS)
		self.assertEqual(["corpus-script"], [item["id"] for item in source["excerpts"]])
		for item in (*(self.switches[address] for address in (10, 11, 40, 53, 66)), *(self.solenoids[address] for address in (1, 6, 8, 46, 48)), self.lamps[8], self.lamps[17]):
			self.assertIn(curator.CORPUS, item["provenance"]["source_refs"], item["id"])

	def test_padded_switch_aliases_stay(self):
		switches = addressed(self.definition["inputs"], curator.SWITCH)
		for address in range(8):
			self.assertLessEqual({str(address), f"{address:02}", f"{address:03}"}, {alias["value"] for alias in switches[address]["aliases"]})

	def test_scoring_claims_are_checked(self):
		def run(points, active):
			digits = lambda value: [next(key for key, glyph in runtime.system1.GLYPHS.items() if glyph == digit) for digit in str(value)]
			return {"snapshots": [{"label": f"00{index} {label}", "displays": [{"index": 0, "segments": digits(value)}], "active_lamps": lit} for index, (label, value, lit) in enumerate((("before", 10, [21]), ("after", points, active)))]}
		claim = [("probe", "before", "after", 500, "20", "21")]
		runtime.check_scoring({"probe": run(510, [20])}, claim)
		for broken in (run(520, [20]), run(510, [20, 21]), run(510, [])):
			with self.assertRaises(RuntimeError):
				runtime.check_scoring({"probe": broken}, claim)

	def test_rom_runs_carry_the_documented_rules(self):
		observations = self.evidence["runtime"]["observations"]
		self.assertEqual(list(range(1, 13)), observations["ordered_solenoid_on_sequence"])
		self.assertEqual((("ten", "queens", "aces"), ("ten", "jacks", "queens", "kings", "aces")), (runtime.SPOTTED[3], runtime.SPOTTED[5]))
		self.assertIn("ball 3 ace 4 drops: lamps 19 on, 20 on, 28 on", self.runs["spotted-groups-3-balls"]["note"])
		self.assertTrue(self.evidence["recreation_notes"][0]["text"].startswith("The game PROM 417.cpu"))

	def test_author_ready_and_fail_closed(self):
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		for path in (("outputs", "spatial"), ("inputs", "normally_closed")):
			broken = copy.deepcopy(self.definition)
			entry = next(item for item in broken[path[0]] if item["availability"] == "used" and path[1] in item)
			del entry[path[1]]
			self.assertTrue(validate_machine(broken, ROOT))

	def test_artifacts_are_reproducible(self):
		first, second = curator.artifacts(), curator.artifacts()
		self.assertEqual(first, second)
		for path, payload in first.items():
			self.assertEqual(payload, (ROOT / path).read_bytes(), path)
			self.assertNotIn(b"\r", payload)
		self.assertEqual(first[curator.DEFINITION_PATH], first[curator.SEED_PATH])

	def test_check_rejects_drift_and_a_stale_partial(self):
		with tempfile.TemporaryDirectory() as folder, patch.object(curator, "check_external_evidence"):
			target = Path(folder)
			self.copy_inputs(target)
			for path, payload in curator.artifacts(target).items():
				(target / path).parent.mkdir(parents=True, exist_ok=True)
				(target / path).write_bytes(payload)
			curator.check(target)
			note = target / curator.KNOWLEDGE_PATH
			original = note.read_bytes()
			note.write_bytes(original + b"x")
			with self.assertRaisesRegex(RuntimeError, "drift"):
				curator.check(target)
			note.write_bytes(original)
			(target / curator.PARTIAL_PATH).parent.mkdir(parents=True, exist_ok=True)
			(target / curator.PARTIAL_PATH).write_bytes(b"{}")
			with self.assertRaisesRegex(RuntimeError, "stale partial"):
				curator.check(target)

	def test_regeneration_keeps_changed_records(self):
		with tempfile.TemporaryDirectory() as folder, patch.object(curator, "check_external_evidence"):
			target = Path(folder)
			self.copy_inputs(target)
			curator.regenerate(target)
			curator.regenerate(target)
			partial, definition = target / curator.PARTIAL_PATH, target / curator.DEFINITION_PATH
			partial.parent.mkdir(parents=True, exist_ok=True)
			partial.write_bytes(b"{}")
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
			for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"):
				cleared = {key: "" for key in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")}
				with self.subTest(name), patch.dict(os.environ, cleared | {name: folder}), self.assertRaisesRegex(RuntimeError, "external evidence"):
					curator.check_external_evidence()

	def test_retained_evidence(self):
		if not any(os.environ.get(name) for name in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
			self.skipTest("no retained evidence root is set")
		curator.check_external_evidence()

	def test_scenarios_match_the_pinned_runs(self):
		pins = load_json(ROOT / curator.RUNS_PATH)["runs"]
		self.assertEqual(set(pins), set(self.runs))
		scenarios = {path.name for path in (ROOT / runtime.SCENARIOS).glob("jokrpokr-*.json")}
		self.assertEqual({f"jokrpokr-{pin['scenario']}.json" for pin in pins.values()}, scenarios)
		for raw in self.evidence["runtime"]["raw_runs"]:
			self.assertEqual(raw["scenario_sha256"], hashlib.sha256((ROOT / raw["scenario_path"]).read_bytes()).hexdigest())
			self.assertEqual(raw["sha256"], pins[raw["name"]]["sha256"])

	def test_retained_runs_rebuild_the_compact_evidence(self):
		root = os.environ.get("PINMAME_RUNTIME_EVIDENCE_ROOT")
		if not root:
			self.skipTest("PINMAME_RUNTIME_EVIDENCE_ROOT is not set")
		self.assertEqual((ROOT / curator.RUNTIME_PATH).read_bytes(), canonical_bytes(runtime.derive(Path(root) / curator.MACHINE_ID)))


if __name__ == "__main__":
	unittest.main()

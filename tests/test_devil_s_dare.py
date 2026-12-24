"""Devil's Dare facts that a generic System 80 import or its retained table gets wrong."""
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
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]

import curate_devil_s_dare as c
import devil_s_dare_runtime_evidence as evidence
import drawing_callouts
import photo_fit
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_against_schema, validate_machine

SWITCH, DIP = "pinmame.input.switch", "pinmame.input.dip"
SOLENOID, LAMP, GI = "pinmame.output.solenoid", "pinmame.output.lamp", "pinmame.output.gi"


def by_address(definition: dict, collection: str, group: str) -> dict:
	return {d["binding"]["device"]: d for d in definition[collection] if d["binding"]["group"] == group}


def points(device: dict) -> list[tuple[float, float]]:
	return [(p["x"], p["y"]) for p in device["spatial"]["placements"]]


class DevilsDareTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(ROOT / c.READY)
		cls.facts = load_json(ROOT / c.FACTS)
		cls.switches = by_address(cls.definition, "inputs", SWITCH)
		cls.dips = by_address(cls.definition, "inputs", DIP)
		cls.solenoids = by_address(cls.definition, "outputs", SOLENOID)
		cls.lamps = by_address(cls.definition, "outputs", LAMP)

	def test_artifacts_are_reproduced_and_valid(self) -> None:
		for name, data in c.artifacts().items():
			self.assertEqual(data, (ROOT / name).read_bytes(), name)
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual([], validate_against_schema(self.definition, ROOT / "schemas/machine.schema.json", c.READY))

	def test_identity_and_the_three_drivers(self) -> None:
		self.assertEqual((c.MACHINE_ID, "670", 673, 1982), tuple(self.definition["machine"][k] for k in ("id", "model_number", "ipdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == c.MACHINE_ID}, set(drivers))
		self.assertEqual({"dvlsdre": "identical", "dvlsdrea": "identical", "dvlsdre2": "compatible"}, {k: d["physical_compatibility"] for k, d in drivers.items()})
		self.assertIn("not run", drivers["dvlsdrea"]["variant_notes"])
		self.assertFalse((ROOT / "machines/stubs/dvlsdre.json").exists())

	def test_every_profile_address_is_present(self) -> None:
		profile = load_json(ROOT / "controllers/pinmame/gts80.json")
		for group, devices in ((SWITCH, self.switches), (DIP, self.dips), (SOLENOID, self.solenoids), (LAMP, self.lamps)):
			expected: set[int] = set()
			for rule in next(g["address_rules"] for g in profile["groups"] if g["id"] == group):
				expected.update(rule["values"] if "values" in rule else range(rule["minimum"], rule["maximum"] + 1))
			self.assertEqual(expected, set(devices), group)
		self.assertEqual([0], list(by_address(self.definition, "outputs", GI)))
		self.assertEqual(set(), {d["id"] for d in self.definition["inputs"] + self.definition["outputs"] if d["availability"] == "unknown"})
		self.assertEqual({7}, {a for a, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({8, 61, 62, 63}, {a for a, d in self.lamps.items() if d["availability"] == "unused"})

	def test_numbers_that_the_sources_exchange(self) -> None:
		# The ROM lights lamp 6 for target #3 and lamp 7 for #4; the drawing and the table say the reverse.
		self.assertIn("Target #3", self.lamps[6]["label"])
		self.assertIn("Target #4", self.lamps[7]["label"])
		self.assertEqual(sorted(points(self.lamps[a])[0][1] for a in (4, 5, 6, 7)), [points(self.lamps[a])[0][1] for a in (4, 5, 6, 7)])
		# 53 is the outer right return lane and 54 the inner one; the table's objects are the other way round.
		self.assertGreater(points(self.switches[53])[0][0], points(self.switches[54])[0][0])
		self.assertIn("Outside", self.switches[53]["label"])
		self.assertLess(points(self.switches[43])[0][0], points(self.switches[44])[0][0])
		self.assertIn("High Game", self.lamps[10]["label"])
		self.assertIn("Game Over", self.lamps[11]["label"])
		self.assertLess(points(self.switches[45])[0][1], points(self.switches[46])[0][1])

	def test_lamp_outputs_that_are_not_lamps(self) -> None:
		self.assertEqual({0: "relay", 1: "relay", 2: "coil", 9: "control_signal", 12: "coil"}, {a: self.lamps[a]["kind"] for a in (0, 1, 2, 9, 12)})
		self.assertEqual("coil.ball-release", self.lamps[12]["id"])
		self.assertEqual(("A3J3-25", "Q13", 24), tuple(self.lamps[12]["wiring"][k] for k in ("drive_connection", "driver_transistor", "nominal_voltage_v")))
		self.assertEqual({(self.lamps[a]["id"], self.lamps[a + 4]["id"]) for a in range(44, 48)},
			{(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "inverted"})

	def test_switch_construction_and_quantities(self) -> None:
		self.assertEqual({-1}, {a for a, d in self.switches.items() if d.get("normally_closed")})
		self.assertFalse(self.switches[-1]["initial_active"])
		self.assertEqual({25: 2, 34: 3, 35: 2, 52: 5, 57: 3}, {a: d["physical"]["quantity"] for a, d in self.switches.items() if d["availability"] == "used" and d["physical"]["quantity"] > 1})
		for address in (25, 34, 35, 52):
			self.assertEqual(self.switches[address]["physical"]["quantity"], len(points(self.switches[address])))

	def test_ball_saver_is_armed_by_the_rom_and_fired_by_the_player(self) -> None:
		relay = self.solenoids[4]
		self.assertEqual(("relay.ball-save", "relay"), (relay["id"], relay["kind"]))
		mechanism = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.ball-save")
		self.assertIn("green", mechanism["behavior"])
		self.assertEqual([relay["id"]], mechanism["actuators"])

	def test_banks_and_captures_use_their_own_coil(self) -> None:
		mechanisms = {m["id"].split(".")[1]: m for m in self.definition["mechanisms"]}
		for name, coil, switches in (("top-drop-bank", 1, (4, 14, 24)), ("left-drop-bank", 5, (0, 10, 20, 30, 40)), ("right-drop-bank", 6, (1, 11, 21, 31, 41)), ("captive-pit", 2, (5,)), ("captive-cave", 3, (6,))):
			self.assertEqual([self.solenoids[coil]["id"]], mechanisms[name]["actuators"], name)
			self.assertEqual([self.switches[a]["id"] for a in switches], mechanisms[name]["sensors"], name)
		for name in ("pop-bumpers", "kicking-rubbers", "flippers"):
			self.assertEqual([], mechanisms[name]["actuators"], name)

	def test_displays(self) -> None:
		displays = {d["controller_index"]: d for d in self.definition["displays"]}
		self.assertEqual([2, 9, 22, 29, 40, 41, 42, 43, 50, 44], [displays[i]["segment_start"] for i in range(10)])
		self.assertEqual([7, 7, 7, 7, 1, 1, 1, 1, 6, 6], [displays[i]["width"] for i in range(10)])
		self.assertEqual(("Bonus Display", "Multi-Ball Bonus / Multi-Mode Timer Display"), (displays[8]["label"], displays[9]["label"]))

	def test_sound_board_switches(self) -> None:
		self.assertEqual({33, 34, 39, 40}, {a for a in range(33, 41) if self.dips[a]["availability"] == "unused"})
		self.assertIn("Speech", self.dips[38]["label"])
		self.assertEqual({"optional"}, {self.dips[a]["availability"] for a in (41, 42)})

	def test_placements_and_their_status(self) -> None:
		report = load_json(ROOT / c.REPORT)
		devices = self.definition["inputs"] + self.definition["outputs"]
		placements = [p for d in devices for p in d.get("spatial", {}).get("placements", [])]
		self.assertEqual({"validated"}, {p["provenance"]["status"] for p in placements})
		self.assertEqual((127, 89), (len(placements), report["placed_device_count"]))
		self.assertEqual((47, 46), tuple(report["drawing_callout_check"][k] for k in ("checked", "validated")))
		self.assertEqual([(0.867, 0.959)], points(self.lamps[12]))
		self.assertEqual([(0.668, 0.929)], points(self.solenoids[9]))
		# The photographs show the first trough position right of the third, next to the ball release.
		self.assertGreater(points(self.switches[50])[0][0], points(self.switches[51])[0][0])
		bounds = (1116, 2186)
		for name, address in (("Hole", 6), ("Kicker", 5)):
			raw = self.facts["table_points"][name]
			self.assertEqual([(round(raw["x"] / bounds[0], 6), round(raw["y"] / bounds[1], 6))], points(self.switches[address]))
		# The rollunder's own hole, not the table's gate.
		gate = self.facts["table_points"]["sw16"]
		self.assertGreater(drawing_callouts.distance(points(self.switches[16])[0], (gate["x"] / bounds[0], gate["y"] / bounds[1])), 0.015)

	def test_illumination_bulbs_and_ball_saver_arrows(self) -> None:
		gi = by_address(self.definition, "outputs", GI)[0]
		bulbs = {p["id"].rsplit(".", 1)[1]: (p["x"], p["y"]) for p in gi["spatial"]["placements"]}
		self.assertEqual((27, 27), (gi["physical"]["quantity"], len(bulbs)))
		listed = dict(re.findall(r"^\| (socket-\d+) \|.*\| (\(0\.\d+, 0\.\d+\)) \|$", (ROOT / "evidence/excerpts/gottlieb.devil-s-dare.1982/playfield-photos.md").read_text(encoding="utf-8"), re.M))
		self.assertEqual({k for k in bulbs if k.startswith("socket-")}, set(listed))
		for name, text in listed.items():
			for value, printed in zip(bulbs[name], text.strip("()").split(", ")):
				self.assertAlmostEqual(value, float(printed), delta=0.0061, msg=name)
		places = load_json(ROOT / c.PHOTO_SEED)["places"]
		excerpt = (ROOT / "evidence/excerpts/gottlieb.devil-s-dare.1982/playfield-photos.md").read_text(encoding="utf-8")
		others = {m[0]: [float(m[1]), float(m[2])] for m in re.findall(r"\| `([^`]+)` \| \((0\.\d+), (0\.\d+)\) \|", excerpt)}
		self.assertEqual({pid: place for pid, place in places.items() if ".socket-" not in pid}, others)
		self.assertEqual({f"gi.playboard-illumination.{k}": [float(v) for v in t.strip("()").split(", ")] for k, t in listed.items()}, {pid: place for pid, place in places.items() if ".socket-" in pid})
		bumpers = sorted(points(self.lamps[16]))
		for found, expected in zip(sorted(v for k, v in bulbs.items() if k.startswith("bumper-")), bumpers):
			self.assertLess(drawing_callouts.distance(found, expected), 0.01)
		# Both arrows lie in the left outlane, one behind and one in front of its rollover.
		rear, front = points(self.solenoids[4])
		self.assertEqual(["relay.ball-save.lamp-rear", "relay.ball-save.lamp-front"], [p["id"] for p in self.solenoids[4]["spatial"]["placements"]])
		self.assertLess(max(rear[0], front[0]), 0.06)
		self.assertLess(rear[1], points(self.switches[42])[0][1])
		self.assertGreater(front[1], points(self.switches[42])[0][1])

	def test_photo_sockets_lie_at_their_inserts(self) -> None:
		view = load_json(ROOT / c.PHOTO_SEED)["photographs"]["underside"]
		_, photo_check = c.build()
		self.assertEqual(set(c.VIEWS), set(photo_check["controls"]))
		photographs = self.photographs()
		sockets = self.facts["photo_sockets"]
		self.assertEqual(35, len(sockets))
		for name, pixel in sockets.items():
			point = self.facts["table_points"][name]
			found = photo_fit.apply(photographs.fits["underside"], pixel)
			self.assertLess(photo_fit.distance(found, (point["x"] / 1116, point["y"] / 2186)), 0.03, name)
		self.assertEqual(20, len(view["inserts"]))
		bulbs = {o for _, _, _, _, objects in c.rows(c.LAMP_ROWS).values() for o in objects.split(",")}
		self.assertEqual({"l16a", "l16b", "l16c", "Lamp18", "Lamp19", "Lamp25"}, bulbs - set(sockets))

	def photographs(self) -> c.Photographs:
		table = {p["id"]: (p["x"], p["y"]) for d in self.definition["outputs"] if d["kind"] == "lamp" for p in d["spatial"].get("placements", [])}
		return c.Photographs(load_json(ROOT / c.PHOTO_SEED), table, load_json(ROOT / c.CALLOUT_SEED))

	def build_with(self, change) -> None:
		seed = load_json(ROOT / c.PHOTO_SEED)
		change(seed)
		with mock.patch.object(c, "load_json", side_effect=lambda path: seed if path == ROOT / c.PHOTO_SEED else load_json(path)):
			c.build()

	def test_photograph_checks_stop_the_build(self) -> None:
		def row(seed: dict, pid: str) -> dict:
			return next(r for r in seed["measured"] if r["placement"] == pid)

		def shift(pixel: list[float], x: float, y: float = 0.0) -> None:
			pixel[0] += x
			pixel[1] += y

		def copy_reads(seed: dict, source: str, target: str) -> None:
			row(seed, target).update({key: copy.deepcopy(row(seed, source)[key]) for key in ("photograph", "reading", "checks")})

		def swap_reads(seed: dict, first: str, second: str) -> None:
			kept = copy.deepcopy(row(seed, first))
			copy_reads(seed, second, first)
			row(seed, second).update({key: kept[key] for key in ("photograph", "reading", "checks")})

		def drop(seed: dict, pid: str) -> None:
			seed["measured"] = [r for r in seed["measured"] if r["placement"] != pid]

		self.build_with(lambda seed: None)
		gi = "gi.playboard-illumination.socket"
		cases = {
			f"does not hold every reading: .'{gi}-9'": lambda s: drop(s, f"{gi}-9"),
			"does not hold every reading: .'relay.ball-save.lamp-front'": lambda s: drop(s, "relay.ball-save.lamp-front"),
			"does not hold every reading: .'switch.outhole.drain'": lambda s: s["confirmed"].pop("switch.outhole.drain"),
			"does not hold every reading: .]": lambda s: s["measured"].append(copy.deepcopy(s["measured"][0])),
			"does not hold the three fitted photographs": lambda s: s["photographs"].pop("oblique"),
			f"{gi}-2 is not at its place": lambda s: copy_reads(s, f"{gi}-10", f"{gi}-2"),
			f"{gi}-14 is not at its place": lambda s: swap_reads(s, f"{gi}-14", f"{gi}-15"),
			"bumper-top is not at its place": lambda s: copy_reads(s, "gi.playboard-illumination.bumper-left", "gi.playboard-illumination.bumper-top"),
			"relay.ball-save.lamp-front is not compared with its own callout.*": lambda s: copy_reads(s, "relay.ball-save.lamp-rear", "relay.ball-save.lamp-front"),
			"switch.first-position-trough.photo is not at its place": lambda s: swap_reads(s, "switch.first-position-trough.photo", "switch.third-position-trough.photo"),
			"the list of places does not hold every measured placement": lambda s: s["places"].pop("switch.tilt.photo"),
			"source record of the board photograph does not pin it": lambda s: s["photographs"]["board"].update(path=s["photographs"]["oblique"]["path"]),
			f"the sources disagree on {gi}-7": lambda s: shift(row(s, f"{gi}-7")["reading"], 12),
			f"{gi}-3 has no second source": lambda s: row(s, f"{gi}-3")["checks"].clear(),
			"switch.tilt.photo has no second source": lambda s: row(s, "switch.tilt.photo").update(checks={"fitted": [588, 244]}),
			f"{gi}-7 is not read in board, oblique, fitted": lambda s: row(s, f"{gi}-7")["checks"].pop("fitted"),
			"switch.first-position-trough.photo is not read in board, oblique, fitted": lambda s: row(s, "switch.first-position-trough.photo")["checks"].pop("fitted"),
			"switch.outhole.drain is not read in board, fitted": lambda s: s["confirmed"]["switch.outhole.drain"]["readings"].update(oblique=[1000, 2300]),
			"relay.ball-save.lamp-rear is not compared with its own callout": lambda s: row(s, "relay.ball-save.lamp-rear")["checks"]["drawing"].update(label="SW42"),
			"relay.ball-save.lamp-front is not compared with its own callout": lambda s: row(s, "relay.ball-save.lamp-front")["checks"]["drawing"].update(note="upper wedge"),
			"coil.ball-release.effect is not compared with its own callout": lambda s: row(s, "coil.ball-release.effect")["checks"]["drawing"].update(label="11"),
			"the oblique photograph does not hold every control": lambda s: s["photographs"]["oblique"]["inserts"].pop("lamp.extra-ball.lamp43"),
			"the underside photograph does not hold every control": lambda s: s["photographs"]["underside"]["inserts"].pop("lamp.extra-ball.lamp43"),
			"the board photograph does not hold every control": lambda s: s["photographs"]["board"]["cut_outs"].popitem(),
			"switch.tilt.photo does not belong to switch.outhole": lambda s: row(s, "switch.tilt.photo").update(device="switch.outhole"),
			f"{gi}-3 does not name the photograph": lambda s: row(s, f"{gi}-3").pop("shown_in"),
			"switch.ten-point.sw35a does not name the photograph": lambda s: row(s, "switch.ten-point.sw35a").update(shown_in="129_80f873308c5d.jpg"),
			"switch.tilt.photo is not compared at its own reading": lambda s: shift(row(s, "switch.tilt.photo")["checks"]["neighbours"]["pixel"], 5),
			"switch.tilt.photo is not compared with the three parts around it": lambda s: row(s, "switch.tilt.photo")["checks"]["neighbours"]["parts"].__setitem__(1, "lamp.multiplier-2x.lamp38"),
			"only an insert that holds a fit has a control": lambda s: s["confirmed"]["coil.top-drop-bank-reset.sw14"].update(control="lamp.shoot-again.lamp3"),
			"the sources disagree on relay.ball-save.lamp-rear": lambda s: shift(row(s, "relay.ball-save.lamp-rear")["checks"]["oblique"], 0, 40),
			"the sources disagree on switch.rollunder.sw16": lambda s: shift(row(s, "switch.rollunder.sw16")["checks"]["fitted"], 25),
			"the sources disagree on coil.ball-release.effect": lambda s: shift(row(s, "coil.ball-release.effect")["reading"], -20),
			"the photographs do not confirm switch.outhole.drain": lambda s: [shift(p, 45, -20) for p in s["confirmed"]["switch.outhole.drain"]["readings"]["board"]["segment"]],
			"the photographs do not confirm switch.ten-point.sw35b": lambda s: shift(s["confirmed"]["switch.ten-point.sw35b"]["readings"]["oblique"], 30),
			"needs the bare board and a second photograph": lambda s: s["confirmed"]["switch.outhole.drain"]["readings"].pop("fitted"),
			"lamp.extra-ball.lamp43 does not fit the board photograph": lambda s: shift(s["photographs"]["board"]["inserts"]["lamp.extra-ball.lamp43"], 15),
			"left slingshot slot does not fit the oblique photograph": lambda s: shift(s["photographs"]["oblique"]["cut_outs"]["left slingshot slot"], 45),
			"rear left does not fit the oblique photograph": lambda s: shift(s["photographs"]["board"]["corners"]["rear left"], 0, 60),
			"front left corner is not at the table's bounds": lambda s: shift(s["photographs"]["board"]["corners"]["front left"], 0, -60),
			"underside photograph disagrees on the board's left edge": lambda s: shift(s["photographs"]["underside"]["edges"]["left"][0], 40),
			"outside the checked part of the underside photograph": lambda s: shift(row(s, "switch.tilt.photo")["reading"], 0, -230),
			"source record of the oblique photograph does not pin it": lambda s: s["photographs"]["oblique"].update(sha256="1" * 64),
		}
		for message, change in cases.items():
			with self.subTest(message), self.assertRaisesRegex(RuntimeError, message):
				self.build_with(change)

	def test_tilt_place_agrees_with_the_parts_around_it(self) -> None:
		_, checks = c.build()
		self.assertLess(checks["measured"]["switch.tilt.photo"]["neighbours"], 0.01)
		with mock.patch.dict(c.LIMITS, neighbours=0.001), self.assertRaisesRegex(RuntimeError, "the sources disagree on switch.tilt.photo"):
			c.build()

	def test_the_top_bank_reset_says_what_settles_it(self) -> None:
		coil = next(d for d in self.definition["outputs"] if d["id"] == "coil.top-drop-bank-reset")
		self.assertIn("0.005 normalized from it when the page is fitted on its control points, but 0.113 when it is fitted on its other callouts", coil["physical"]["notes"])
		self.assertTrue(coil["physical"]["notes"].endswith("The photographs of two bare boards confirm it."))
		self.assertTrue({"photo.devil-s-dare-second-board"} < set(coil["spatial"]["placements"][0]["provenance"]["source_refs"]))

	def test_every_retained_input_is_checked(self) -> None:
		facts = load_json(ROOT / c.FACTS)
		for item in facts["external_inputs"]:
			less = {**facts, "external_inputs": [other for other in facts["external_inputs"] if other is not item]}
			with self.subTest(item["relative_path"]), mock.patch.object(c, "load_json", return_value=less), self.assertRaisesRegex(RuntimeError, "does not name every retained input"):
				c.verify_external_inputs()

	def test_a_callout_of_another_part_is_refused(self) -> None:
		for pid, label in (("switch.left-drop-target-1.sw0", "SW10"), ("coil.hole-kicker.hole", "18")):
			callouts = copy.deepcopy(load_json(c.ROOT / c.CALLOUT_SEED))
			callouts["checks"][pid]["label"] = label
			with self.subTest(pid), mock.patch.object(c, "load_json", side_effect=lambda path: callouts if path == c.ROOT / c.CALLOUT_SEED else load_json(path)):
				with self.assertRaisesRegex(RuntimeError, f"{pid} is checked against the callout {label} of another part"):
					c.build()

	def test_a_placement_without_its_own_comparison_is_refused(self) -> None:
		for collection, identifier in (("outputs", "lamp.shoot-again"), ("outputs", "lamp.pop-bumper"), ("inputs", "switch.right-spin-target")):
			build = c.input_devices if collection == "inputs" else c.output_devices

			def extended(facts: dict) -> list[dict]:
				devices = build(facts)
				spatial = next(d for d in devices if d["id"] == identifier)["spatial"]
				spatial["placements"].append({**copy.deepcopy(spatial["placements"][0]), "id": f"{identifier}.extra", "x": 0.3, "y": 0.4})
				return devices
			with self.subTest(identifier), mock.patch.object(c, build.__name__, extended), self.assertRaisesRegex(RuntimeError, f"does not hold every control: .'{identifier}.extra'|{identifier}.extra has no comparison"):
				c.build()

	def test_a_drain_at_the_corner_of_the_cut_out_is_refused(self) -> None:
		facts = load_json(ROOT / c.FACTS)
		facts["table_points"]["Drain"]["x"] += 45
		facts["table_points"]["Drain"]["y"] -= 45
		with mock.patch.object(c, "load_json", side_effect=lambda path: facts if path == ROOT / c.FACTS else load_json(path)), self.assertRaisesRegex(RuntimeError, "do not confirm switch.outhole.drain"):
			c.build()

	def test_author_ready_gate_and_audit(self) -> None:
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / c.PARTIAL).exists())
		self.assertNotIn("{", (ROOT / c.REPORT_MD).read_text(encoding="utf-8"))
		definition, photo_check = c.build()
		c.spatial_report(definition, photo_check)
		lamp = next(d for d in definition["outputs"] if d["id"] == "gi.playboard-illumination")
		lamp["spatial"]["placements"][0]["provenance"]["status"] = "observed"
		self.assertTrue(validate_machine(definition, ROOT))
		with self.assertRaisesRegex(RuntimeError, "open placements"):
			c.spatial_report(definition, photo_check)
		del lamp["spatial"]
		self.assertTrue(any("spatial" in e for e in validate_machine(definition, ROOT)))
		with self.assertRaisesRegex(RuntimeError, "open placements"):
			c.spatial_report(definition, photo_check)

	def test_curator_refuses_drift_and_an_author_ready_record(self) -> None:
		with tempfile.TemporaryDirectory() as name:
			ready = Path(name) / c.READY
			ready.parent.mkdir(parents=True)
			ready.write_bytes(b"{}")
			written = {c.READY: b"other"}
			with mock.patch.object(c, "ROOT", Path(name)), mock.patch.object(c, "artifacts", return_value=written), mock.patch.object(c, "verify_external_inputs"), mock.patch.object(sys, "argv", ["curate", "--regenerate"]):
				with self.assertRaisesRegex(RuntimeError, "author-ready record"):
					c.main()
				self.assertEqual(b"{}", ready.read_bytes())
				partial = Path(name) / c.PARTIAL
				partial.parent.mkdir(parents=True)
				partial.write_bytes(b"{}")
				with self.assertRaisesRegex(RuntimeError, "partial record of the same machine"):
					c.main()
		drifted = {**c.artifacts(), c.KNOWLEDGE: b"changed"}
		with mock.patch.object(c, "artifacts", return_value=drifted), mock.patch.object(c, "verify_external_inputs"), mock.patch.object(sys, "argv", ["curate", "--check"]), self.assertRaisesRegex(RuntimeError, "curation drift"):
			c.main()

	def test_external_evidence_guard_can_fail(self) -> None:
		with tempfile.TemporaryDirectory() as name, mock.patch.dict(os.environ, {"PINMAME_MANUALS_ROOT": name}), self.assertRaisesRegex(RuntimeError, "external evidence"):
			c.verify_external_inputs()

	def test_listed_file_guard_sees_a_missing_member(self) -> None:
		with tempfile.TemporaryDirectory() as name:
			manifest = Path(name) / "manifest.json"
			(Path(name) / "42.jpg").write_bytes(b"page")
			manifest.write_text(json.dumps({"files": [{"path": "42.jpg", "sha256": hashlib.sha256(b"page").hexdigest()}]}), encoding="utf-8")
			c.verify_listed_files(manifest)
			(Path(name) / "42.jpg").unlink()
			with self.assertRaisesRegex(RuntimeError, "missing or changed file"):
				c.verify_listed_files(manifest)

	def test_runtime_evidence_and_scenarios(self) -> None:
		result = load_json(evidence.OUTPUT)
		self.assertEqual([], validate_against_schema(result, ROOT / "schemas/evidence.schema.json", "Devil's Dare runtime"))
		runs = self.facts["runtime_runs"]
		self.assertEqual(({"dvlsdre", "dvlsdre2"}, 16), ({r["game"] for r in runs}, len(runs)))
		for run in runs:
			path = ROOT / run["scenario_path"]
			self.assertEqual(run["scenario_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
			self.assertEqual(run["game"], load_json(path)["game"])
		claims = {c_["step"]: c_ for c_ in self.facts["runtime_claims"]}
		self.assertEqual(([6], [7]), (claims["#3 right bottom target"]["lamps_on"], claims["#4 right bottom target"]["lamps_on"]))
		for side in ("left", "right"):
			held, released = ([c_ for c_ in self.facts["runtime_claims"] if c_["run"] == f"{side}-return-capture" and c_["step"] == step][0] for step in ("ball held in the hole", "next ball hits a pop bumper"))
			self.assertEqual(([], [34], [12], [3]), (held["solenoids"], held["lamps_on"], held["lamps_pulsed"], released["solenoids"]))
		self.assertEqual([2, 3], claims["third ball hits a pop bumper"]["solenoids"])

	def test_claim_check_rejects_a_wrong_lamp(self) -> None:
		run = {"steps": [{"label": "hit", "type": "pulse"}], "snapshots": [{"label": "start", "time_s": 1.0}, {"label": "hit", "time_s": 3.0}],
			"events": [{"event": "lamp", "number": 6, "state": 1, "time_s": 1.5}, {"event": "solenoid", "number": 4, "state": 1, "time_s": 1.6}]}
		check = lambda **claim: evidence.check_claims({"runtime_claims": [{"run": "r", "step": "hit", **claim}]}, {"r": run})
		check(lamps_on=[6], solenoids=[4])
		for wrong in ({"lamps_on": [7]}, {"lamps_off": [6]}, {"lamps_flashing": [6]}, {"solenoids": []}, {"solenoid_set": [5]}):
			with self.assertRaises(RuntimeError):
				check(**wrong)
		run["events"][0]["time_s"] = 0.9
		with self.assertRaises(RuntimeError):
			check(lamps_on=[6])
		run["events"].insert(0, {"event": "lamp", "number": 6, "state": 0, "time_s": 0.7})
		check(lamps_on=[6])
		run["events"].append({"event": "display", "index": 9, "segments": [0x3F, 0x4F, 0x3F], "time_s": 1.2})
		check(displays={"9": "030"}, lamps_held_on=[6])
		for wrong in ({"displays": {"9": "000"}}, {"solenoids_released": [4]}, {"lamps_pulsed": [6]}):
			with self.assertRaises(RuntimeError):
				check(**wrong)
		run["events"] = [e for e in run["events"] if e["event"] != "lamp"]
		for wrong in ({"lamps_held_on": [6]}, {"lamps_on": [6]}):
			with self.assertRaises(RuntimeError):
				check(**wrong)

	def test_tilt_leaves_the_lightbox_lamps_powered(self) -> None:
		self.assertIn("lightbox lamps (3, 10, 11, 13 and 14) run on unswitched +6 V", self.lamps[1]["physical"]["notes"])
		self.assertEqual({"255"}, {self.lamps[a]["wiring"]["power_wire"] for a in (3, 10, 11, 13, 14)})
		self.assertEqual({"055"}, {self.lamps[a]["wiring"]["power_wire"] for a in (4, 5, 6, 7, *range(15, 48))})


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX root not configured")
class DevilsDareRetainedTableTests(unittest.TestCase):
	def test_object_centres(self) -> None:
		from pinmame_game_defs.spatial import _item_point
		facts = load_json(ROOT / c.FACTS)
		items = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "gottlieb/devil-s-dare-1982/original/Devil_s Dare (Gottlieb 1982)/gameitems"
		for name, point in facts["table_points"].items():
			kind, raw = next(iter(json.loads((items / f"{point['object_type']}.{name}.json").read_text(encoding="utf-8")).items()))
			x, y, method = _item_point(kind, raw)
			self.assertEqual((point["x"], point["y"], point["method"]), (round(x, 3), round(y, 3), method), name)


@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review and runtime roots not configured")
class DevilsDareRetainedRuntimeTests(unittest.TestCase):
	def test_compact_evidence_is_recomputed_from_the_raw_traces(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]).parent / "runtime-evidence"
		self.assertEqual(canonical_bytes(evidence.derive(root)), evidence.OUTPUT.read_bytes())


if __name__ == "__main__":
	unittest.main()

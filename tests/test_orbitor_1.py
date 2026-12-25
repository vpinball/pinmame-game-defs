"""Orbitor 1's record against hand-written tables, and the gates on its retained evidence."""
from __future__ import annotations

import bisect
import copy
import json
import os
from pathlib import Path
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import curate_orbitor_1 as curator
import playfield_register
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
FACTORY_TO_PUBLIC = {1: 2, 2: 1, 3: 6, 4: 7, 5: 3, 6: 4, 7: 5, 8: 8, 9: 11, 10: 12, 11: 14, 12: 13, 13: 9, 14: 10, 15: 19, 16: 15, 17: 17, 18: 20, 19: 18}
OPEN = {"switch.matrix-18", "switch.matrix-33", "switch.matrix-34", "device.outhole-kicker", "lamp.scr-q15", "gi.playfield-tube"}
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0: " "}


def read_json(path):
	return json.loads(Path(path).read_text(encoding="utf-8"))


def display_text(segments):
	return "".join(SEGMENTS.get(n & 0x7F, "?") for n in segments).strip()


class Orbitor1Tests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = read_json(ROOT / curator.DEFINITION)
		cls.report = read_json(ROOT / curator.REPORT)
		cls.raw = curator.load_seed("raw")
		cls.facts = curator.load_seed("facts")
		cls.by_id = {d["id"]: d for key in ("inputs", "outputs", "displays", "mechanisms") for d in cls.definition[key]}
		group = lambda key, name: {d["binding"]["device"]: d for d in cls.definition[key] if d["binding"]["group"] == name}
		cls.inputs, cls.direct, cls.dips = group("inputs", "pinmame.input.switch"), group("inputs", "physical.input.direct"), group("inputs", "pinmame.input.dip")
		cls.coils, cls.lamps, cls.gi = group("outputs", "pinmame.output.solenoid"), group("outputs", "pinmame.output.lamp"), group("outputs", "physical.output.gi")

	def spots(self, device):
		return [(p["x"], p["y"]) for p in device["spatial"]["placements"]]

	def test_identity_and_drivers(self):
		machine = self.definition["machine"]
		self.assertEqual((machine["id"], machine["year"], machine["ipdb_id"], machine["model_number"], machine["opdb_id"]), ("stern.orbitor-1.1982", 1982, 1725, "165", "Grx7Q-Mp45k"))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"orbitor1", "orbitofp", "orbitora", "orbitorb", "orbitorc"})
		self.assertEqual({d["physical_compatibility"] for d in drivers.values()}, {"identical"})
		claims = {d["id"]: d["definition"] for d in read_json(ROOT / "catalog/pinmame.json")["drivers"] if d["id"] in drivers}
		self.assertEqual(claims, dict.fromkeys(drivers, curator.DEFINITION.as_posix()))

	def test_every_address_has_a_disposition(self):
		self.assertEqual(set(self.inputs), {-7, -6, -5, *range(1, 41), *range(81, 85)})
		self.assertEqual({n for n, d in self.inputs.items() if d["availability"] == "unused"}, {-5, 36, 81, 83})
		self.assertEqual(set(self.dips), set(range(1, 33)))
		self.assertEqual(set(self.direct), {1, 2, 3, 5})
		self.assertEqual({n for n, d in self.direct.items() if d["normally_closed"]}, {1, 2})
		self.assertFalse(any(d["normally_closed"] for d in self.inputs.values()))
		self.assertEqual({n for n, d in self.inputs.items() if d.get("initial_active")}, {33, 34})
		self.assertEqual(set(self.coils), {*range(1, 16), *range(17, 21), *range(45, 49)})
		self.assertEqual({n for n, d in self.coils.items() if d["availability"] == "unused"}, {7, 8, 17, 18})
		self.assertEqual(set(self.lamps), {n for n in range(1, 64) if n % 16})
		self.assertEqual({n for n, d in self.lamps.items() if d["availability"] == "unused"}, {7, 8, 12, 14, 23, 24, 27, 28, 31, 38, 39, 40, 43, 44, 47, 52, 55, 56, 59, 60, 62})
		self.assertEqual(set(self.gi), {1, 2, 3, 4})
		self.assertEqual([(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]], [(0, 1, 7), (1, 9, 7), (2, 17, 7), (3, 25, 7), (4, 36, 2), (5, 38, 2), (6, 33, 3)])

	def test_coils_and_self_test_numbers(self):
		for factory, public in FACTORY_TO_PUBLIC.items():
			self.assertIn({"namespace": "manual.self-test", "value": str(factory)}, self.coils[public]["aliases"])
			self.assertEqual(self.coils[public]["wiring"]["driver_transistor"] if "wiring" in self.coils[public] else f"Q{factory}", f"Q{factory}")
		self.assertEqual((self.coils[20]["kind"], self.coils[20]["physical"]["quantity"], self.coils[20]["wiring"]["control_wire"]), ("motor", 2, "R-W"))
		self.assertEqual([self.coils[n]["id"].rsplit("-", 1)[1] for n in range(9, 16)], ["o1", "r1", "b", "i", "t", "o2", "r2"])
		self.assertEqual({self.coils[n]["kind"] for n in (45, 47)}, {"virtual"})

	def test_the_word_runs_from_left_to_right(self):
		for numbers in (range(16, 9, -1), range(32, 25, -1)):
			xs = [self.spots(self.inputs[n])[0][0] for n in numbers]
			self.assertEqual(xs, sorted(xs))
		for coil, switch, lamp, stand_up in zip(range(9, 16), range(32, 25, -1), (1, 17, 33, 49, 2, 18, 34), range(16, 9, -1)):
			self.assertEqual(self.spots(self.coils[coil]), self.spots(self.inputs[switch]))
			self.assertEqual(self.spots(self.lamps[lamp]), self.spots(self.inputs[stand_up]))

	def test_lamps(self):
		self.assertEqual({n: self.lamps[n]["wiring"]["driver_transistor"] for n in (24, 25, 42, 58, 11, 29)}, {24: "Q25", 25: "Q24", 42: "Q41", 58: "Q46", 11: "Q3", 29: "Q15"})
		self.assertEqual({n for n, d in self.lamps.items() if d["spatial"].get("reason") == "cabinet_or_service"}, {13, 30, 45, 46, 61, 63})
		path = [self.spots(self.lamps[n])[0] for n in (37, 53, 20, 6, 36, 22)]
		self.assertGreater(path[0][1], path[2][1])
		self.assertGreater(path[2][1], path[4][1])
		self.assertGreater(path[4][1], path[5][1])
		two, three = self.spots(self.lamps[10])[0], self.spots(self.lamps[26])[0]
		self.assertGreater(two[1], three[1])
		scale = self.raw["table_bounds"]
		self.assertLess(playfield_register.distance(two, (self.raw["objects"]["L26"][0] / scale["right"], self.raw["objects"]["L26"][1] / scale["bottom"])), 0.035)
		for n in (14, 31, 47, 62, 12, 27, 28, 43, 44, 59, 60):
			self.assertIn(curator.PLUG, self.lamps[n]["provenance"]["source_refs"])
		with self.assertRaisesRegex(ValueError, "nothing explains"):
			curator.unused_reason(1)

	def test_shared_parts(self):
		self.assertEqual(self.spots(self.coils[20]), [*self.spots(self.inputs[25]), *self.spots(self.inputs[17])])
		left, right = self.spots(self.inputs[9])
		self.assertEqual([self.spots(self.coils[48]), self.spots(self.coils[46]), self.spots(self.direct[1]), self.spots(self.direct[2])], [[left], [right], [left], [right]])
		self.assertEqual({n: self.inputs[n]["physical"].get("quantity", 1) for n in (8, 9, 37, 38, 39, 40)}, {8: 2, 9: 2, 37: 1, 38: 2, 39: 2, 40: 2})
		for n in (8, 9, 37, 38, 39, 40):
			self.assertEqual(len(self.spots(self.inputs[n])), self.inputs[n]["physical"].get("quantity", 1))
		devices = {d["id"]: copy.deepcopy(d) for d in self.definition["inputs"] + self.definition["outputs"]}
		devices["device.rotor-motors"]["spatial"]["placements"][0]["x"] += 0.01
		with self.assertRaisesRegex(ValueError, "is not at"):
			curator.share_placements(devices)

	def test_mechanisms(self):
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertEqual(len(mechanisms["mechanism.orbitor-bank"]["actuators"]), 8)
		self.assertEqual(mechanisms["mechanism.rotors"]["sensors"], ["switch.matrix-17", "switch.matrix-25"])
		self.assertEqual(mechanisms["mechanism.rubbers"]["actuators"], [])
		owned = [a for m in mechanisms.values() for a in m["actuators"]]
		self.assertEqual(len(owned), len(set(owned)))
		self.assertTrue(set(owned) | {s for m in mechanisms.values() for s in m["sensors"]} <= set(self.by_id))

	def test_coverage_names_the_open_positions(self):
		coverage = self.definition["coverage"]
		self.assertEqual((coverage["status"], coverage["missing"], self.definition["conflicts"]), ("partial", ["spatial_placement"], []))
		self.assertEqual(validate_machine(self.definition, ROOT), [])
		weak = {d["id"] for d in self.definition["inputs"] + self.definition["outputs"] for p in d["spatial"].get("placements", []) if p["provenance"]["status"] != "validated"}
		self.assertEqual(weak, OPEN)
		self.assertEqual({row["id"].rsplit(".", 2)[0] for row in self.report["unvalidated_placements"]}, OPEN)
		self.assertEqual({d["id"] for d in self.definition["inputs"] + self.definition["outputs"] if d["provenance"]["status"] != "validated"}, set())
		ready = copy.deepcopy(self.definition)
		ready["coverage"].update(status="author_ready", missing=[])
		self.assertTrue(validate_machine(ready, ROOT))

	def test_measured_positions(self):
		register = curator.load_seed("register")
		self.assertEqual({k for k, v in register["positions"].items() if "extrapolation" in v}, {f"lamp.{n:02}" for n in (6, 10, 11, 15, 19, 22, 35, 51, 53, 54, 58)})
		self.assertEqual(self.report["callout_check"]["not_validated"], {})
		self.assertEqual(self.report["callout_check"]["validated"], 43)
		self.assertLessEqual(self.report["photo_register"]["largest_page_offset"], register["limit"])
		raw = copy.deepcopy(self.raw)
		raw["contacts"]["switch.matrix-37"]["pixels"] = [[300, 1500]]
		with self.assertRaisesRegex(ValueError, "beside its rubber"):
			curator.Geometry(raw, register).contacts("switch.matrix-37")

	def test_generation_is_guarded(self):
		curator.check()
		for name in curator.SEEDS:
			with mock.patch.dict(curator.SEEDS, {name: (curator.SEEDS[name][0], "1" * 64)}):
				with self.assertRaisesRegex(ValueError, f"{name} seed differs"):
					curator.build()
		sources = {s["id"]: s for s in self.definition["sources"]}
		for source in sources.values():
			for excerpt in source.get("excerpts", []):
				self.assertEqual(curator.sha256(ROOT / excerpt["path"]), excerpt["sha256"])
		used = {ref for d in self.by_id.values() for ref in d["provenance"]["source_refs"]}
		self.assertTrue(used <= set(sources))

	def test_retained_evidence(self):
		if not any(os.environ.get(e) for e in ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
			self.skipTest("no external evidence roots supplied")
		curator.verify_external()
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			return
		runs = {name: read_json(Path(review) / run["path"]) for name, run in self.facts["runtime"].items()}

		def shown(trace):
			rows = [e for e in trace["events"] if e["event"] == "display" and e["index"] == 0]
			return rows, [e["time_s"] for e in rows]

		rows, times = shown(runs["solenoid-test"])
		pairs = set()
		for event in runs["solenoid-test"]["events"]:
			if event["event"] == "solenoid" and event["state"]:
				text = display_text(rows[max(bisect.bisect_right(times, event["time_s"] + 0.25) - 1, 0)]["segments"])
				if text.isdigit() and event["time_s"] > 29:
					pairs.add((int(text), event["number"]))
		self.assertEqual(pairs, set(FACTORY_TO_PUBLIC.items()))
		rows, times = shown(runs["switch-test"])
		for n in range(1, 41):
			edges = [e["time_s"] for e in runs["switch-test"]["events"] if e["event"] == "switch" and e["number"] == n]
			texts = {display_text(e["segments"]) for e in rows if edges[0] < e["time_s"] < edges[-1]}
			self.assertTrue({str(n), f"{n:02}"} & texts, (n, texts))
		for run, event in (("gameplay", {"event": "lamp", "number": 38, "state": 1}), ("gates", {"event": "solenoid", "number": 12, "state": 1})):
			bad = {name: {**trace, "events": list(trace["events"])} for name, trace in runs.items()}
			bad[run]["events"].append({**event, "time_s": bad[run]["events"][-1]["time_s"]})
			with self.assertRaises(ValueError):
				curator.verify_behaviour(bad)

	def test_bad_root_is_an_error(self):
		with mock.patch.dict(os.environ, {"PINMAME_VPX_SOURCES_ROOT": str(ROOT / "no-such-root")}):
			with self.assertRaisesRegex(ValueError, "invalid evidence root"):
				curator.verify_external()


if __name__ == "__main__":
	unittest.main()

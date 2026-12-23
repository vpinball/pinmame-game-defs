"""Devil's Dare facts that a generic System 80 import or its retained table gets wrong."""
from __future__ import annotations

import copy
import hashlib
import json
import os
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
		cls.definition = load_json(ROOT / c.DEFINITION)
		cls.facts = load_json(ROOT / c.FACTS)
		cls.switches = by_address(cls.definition, "inputs", SWITCH)
		cls.dips = by_address(cls.definition, "inputs", DIP)
		cls.solenoids = by_address(cls.definition, "outputs", SOLENOID)
		cls.lamps = by_address(cls.definition, "outputs", LAMP)

	def test_artifacts_are_reproduced_and_valid(self) -> None:
		for name, data in c.artifacts().items():
			self.assertEqual(data, (ROOT / name).read_bytes(), name)
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual([], validate_against_schema(self.definition, ROOT / "schemas/machine.schema.json", c.DEFINITION))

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
		# The top bank's callout lies on its placement under the control fit, but the four other
		# callouts of that page cannot predict it, so the rule leaves it observed.
		coil = self.solenoids[1]["spatial"]["placements"][0]
		self.assertEqual("observed", coil["provenance"]["status"])
		self.assertEqual((47, 46), tuple(report["drawing_callout_check"][k] for k in ("checked", "validated")))
		for address, device in self.lamps.items():
			if device["kind"] == "lamp" and "placements" in device["spatial"]:
				self.assertEqual("observed", device["spatial"]["status"], address)
		self.assertEqual([(0.886, 0.959)], points(self.lamps[12]))
		self.assertEqual([(0.713, 0.947)], points(self.solenoids[9]))
		self.assertEqual(["gi.playboard-illumination"], report["unplaced"])
		# The photo shows the first trough position right of the third, next to the ball release.
		self.assertGreater(points(self.switches[50])[0][0], points(self.switches[51])[0][0])
		self.assertEqual({"observed"}, {self.switches[a]["spatial"]["status"] for a in (50, 51, 57)})
		statuses = {p["id"]: p["provenance"]["status"] for p in self.switches[52]["spatial"]["placements"]}
		self.assertEqual({"switch.kicking-rubber.sw52a"}, {k for k, v in statuses.items() if v == "observed"})
		bounds = (1116, 2186)
		for name, address in (("Hole", 6), ("Kicker", 5), ("sw16", 16)):
			raw = self.facts["table_points"][name]
			self.assertEqual([(round(raw["x"] / bounds[0], 6), round(raw["y"] / bounds[1], 6))], points(self.switches[address]))

	def test_photo_sockets_lie_at_their_inserts(self) -> None:
		page = load_json(ROOT / c.CALLOUT_SEED)["pages"]["playfield-underside"]
		transform = drawing_callouts.fit([(tuple(x["pixel"]), tuple(x["xy"])) for x in page["controls"]])
		sockets = self.facts["photo_sockets"]
		self.assertEqual(35, len(sockets))
		for name, pixel in sockets.items():
			point = self.facts["table_points"][name]
			self.assertLess(drawing_callouts.distance(drawing_callouts.apply(transform, pixel), (point["x"] / 1116, point["y"] / 2186)), 0.035, name)
		bulbs = {o for _, _, _, _, objects in c.rows(c.LAMP_ROWS).values() for o in objects.split(",")}
		self.assertEqual({"l16a", "l16b", "l16c", "Lamp18", "Lamp19", "Lamp25"}, bulbs - set(sockets))

	def test_partial_gate_holds(self) -> None:
		self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		changed = copy.deepcopy(self.definition)
		changed["coverage"].update(status="author_ready", missing=[])
		self.assertTrue(any("spatial" in e for e in validate_machine(changed, ROOT)))

	def test_curator_refuses_drift_and_an_author_ready_record(self) -> None:
		with tempfile.TemporaryDirectory() as name:
			ready = Path(name) / c.READY
			ready.parent.mkdir(parents=True)
			ready.write_bytes(b"{}")
			with mock.patch.object(c, "ROOT", Path(name)), mock.patch.object(sys, "argv", ["curate", "--regenerate"]), self.assertRaisesRegex(RuntimeError, "author-ready"):
				c.main()
			self.assertEqual(b"{}", ready.read_bytes())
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

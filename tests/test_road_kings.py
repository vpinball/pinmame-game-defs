"""Road Kings: address contract, select-relay pairs, placements, runtime evidence and drift guards."""
from __future__ import annotations

import copy
import json
import math
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine
import curate_road_kings as curator
import road_kings_data as data
import road_kings_runtime_evidence as evidence
import road_kings_spatial as spatial


class RoadKingsTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.report = load_json(ROOT / curator.REPORT)
		cls.devices = spatial.placements.devices_by_key(cls.definition)
		cls.inputs = {n: d for (group, n), d in cls.devices.items() if group == "switch"}
		cls.solenoids = {n: d for (group, n), d in cls.devices.items() if group == "solenoid"}
		cls.lamps = {n: d for (group, n), d in cls.devices.items() if group == "lamp"}

	def place(self, group: str, number: int) -> tuple[float, float]:
		[point] = [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]
		return point

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("williams.road-kings.1986", "542", 1970, "G4NKJ-Mo1Xj", 1986), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"rdkng_l1", "rdkng_l2", "rdkng_l3", "rdkng_l4"}, set(drivers))
		self.assertEqual({"identical"}, {d["physical_compatibility"] for d in drivers.values()})
		self.assertEqual({"rdkng_l4": None, **{f"rdkng_l{n}": "rdkng_l4" for n in (1, 2, 3)}}, {k: d.get("clone_of") for k, d in drivers.items()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "author-ready"):
			self.assertFalse((ROOT / "machines" / folder / "williams/road-kings-1986.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(-7, -3), *range(1, 65), *range(81, 89)}, set(self.inputs))
		self.assertEqual(set(range(1, 65)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		unused = lambda devices: {n for n, d in devices.items() if d["availability"] == "unused"}
		self.assertEqual({*range(49, 54), *range(55, 65), 81, 83, 85, 86, 87, 88}, unused(self.inputs))
		self.assertEqual({24, *range(29, 45), *range(49, 65)}, unused(self.solenoids))
		self.assertEqual(set(range(56, 65)), unused(self.lamps))
		self.assertEqual({False}, {d["normally_closed"] for d in self.inputs.values() if d["availability"] == "used"})
		self.assertEqual({22, 23, 30, 31, 34, 37, 38, 40, 41, 42, 54}, {n for n, d in self.inputs.items() if d["physical"].get("switch_type") == "microswitch"})
		self.assertEqual({1, 2, 7, 46}, {n for n, d in self.inputs.items() if d["physical"].get("switch_type") == "tilt"})

	def test_select_relay_pairs_follow_the_games_own_rule(self) -> None:
		pairs = {5: 25, 13: 26, 14: 27, 15: 28}
		self.assertEqual(pairs, {a: c for a, (c, _, _) in data.SWITCHED_PAIRS.items()})
		self.assertEqual(pairs, {a: c for c, a in evidence.SWITCHED.items()})
		printed = lambda n: next(a["value"] for a in self.solenoids[n]["aliases"] if a["namespace"] == "manual.address")
		for a, c in pairs.items():
			self.assertEqual((f"{a:02}A", f"{a:02}C"), (printed(a), printed(c)))
			first, second = self.solenoids[a]["wiring"], self.solenoids[c]["wiring"]
			self.assertEqual(first["driver_transistor"], second["driver_transistor"])
			self.assertEqual(first["power_connection"], second["power_connection"])
			self.assertNotEqual(first["drive_wire"], second["drive_wire"])
		self.assertEqual("internal_nonvisual", self.solenoids[12]["spatial"]["reason"])
		contract = (ROOT / curator.EXCERPTS / "pinmame-contract.md").read_text(encoding="utf-8")
		self.assertIn("0x00000010)<<20", contract)
		self.assertIn("0x00007000)<<13", contract)

	def test_rom_names_agree_with_the_solenoid_table(self) -> None:
		self.assertEqual({row[0]: row[9] for row in data.SOLENOIDS}, dict(evidence.COILS))

	def test_lanes_three_and_four(self) -> None:
		for group in ("switch", "lamp"):
			self.assertGreater(self.place(group, 20)[0], .7)
			self.assertLess(self.place(group, 21)[0], .35)
			self.assertIn("retained table has the two exchanged", self.devices[group, 20]["physical"]["notes"])
			self.assertIn(curator.PHOTOS, self.devices[group, 20]["provenance"]["source_refs"])
		self.assertTrue(self.inputs[20]["label"].startswith("Lane 3 (Right"))
		self.assertTrue(self.inputs[21]["label"].startswith("Lane 4 (Left"))

	def test_ramp_switch_reads_down(self) -> None:
		self.assertFalse(self.inputs[23]["normally_closed"])
		self.assertIn("closed while the front end of the ramp is down", self.inputs[23]["physical"]["notes"])
		self.assertIn("With 23 open at power-on the ROM pulses the select relay 12 and 27", load_json(evidence.OUT)["runtime"]["observations"]["runs"]["ramp-and-locks"]["note"])
		mechanism = next(m for m in self.definition["mechanisms"] if m["id"] == "mech.ramp-lift")
		self.assertEqual((["solenoid.26", "solenoid.27"], ["switch.matrix-23", "switch.matrix-22", "switch.matrix-54"]), (mechanism["actuators"], mechanism["sensors"]))

	def test_special_solenoids_and_flippers(self) -> None:
		special = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["id"].startswith("relationship.special-")}
		self.assertEqual({(f"switch.matrix-{sw}", f"solenoid.{sol}") for sw, sol in zip((43, 44, 24, 25, 26, 27), range(17, 23))}, special)
		copies = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["source"].startswith("switch.flipper-column")}
		self.assertEqual({("switch.flipper-column-84", "switch.matrix-47"), ("switch.flipper-column-82", "switch.matrix-48")}, copies)
		for n, button in ((47, 84), (48, 82)):
			self.assertIn(f"drive {button}, not {n}", self.inputs[n]["physical"]["notes"])

	def test_displays(self) -> None:
		displays = self.definition["displays"]
		self.assertEqual([1, 9, 21, 29, 0, 8, 20, 28], [d["segment_start"] for d in displays])
		self.assertEqual([7, 7, 7, 7, 1, 1, 1, 1], [d["width"] for d in displays])

	def test_partial_for_positions_only(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"], "observed"), (coverage["status"], coverage["missing"], coverage["dimensions"]["spatial_placement"]))
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual([], self.definition["conflicts"])
		without = [d["id"] for kind in ("inputs", "outputs") for d in self.definition[kind] if "spatial" not in d]
		self.assertEqual(["solenoid.5"], without)
		promoted = copy.deepcopy(self.definition)
		promoted["coverage"].update(status="author_ready", missing=[])
		promoted["coverage"]["dimensions"]["spatial_placement"] = "validated"
		self.assertTrue(any("solenoid" in e or "spatial" in e for e in validate_machine(promoted, ROOT)))

	def test_bulb_counts(self) -> None:
		counts = {n: d["physical"].get("quantity") for n, d in self.solenoids.items() if d["kind"] in ("flasher", "gi") or n == 16}
		self.assertEqual({5: None, 7: 4, 8: 4, 11: None, 14: None, 15: None, 16: 2}, counts)
		self.assertEqual([4, 4, 23], [len(self.solenoids[n]["spatial"]["placements"]) for n in (7, 8, 11)])

	def test_open_placements_are_named(self) -> None:
		placed = {p["id"]: p["provenance"]["status"] for d in self.devices.values() for p in d.get("spatial", {}).get("placements", ())}
		still_open = {"solenoid.7.emitter.1", "solenoid.7.emitter.3", "solenoid.7.emitter.4", "solenoid.8.emitter.4", "switch.matrix-22.sensor.1", "switch.matrix-23.sensor.1", "switch.matrix-54.sensor.1"}
		self.assertEqual(still_open, {name for name, status in placed.items() if status != "validated"})
		self.assertEqual(still_open | {"solenoid.5", "solenoid.11"}, {item.get("placement_id") or item["device_id"] for item in self.report["unresolved"]})
		self.assertTrue(all("Resolution path: " in item["reason"] for item in self.report["unresolved"]))
		self.assertEqual("observed", self.solenoids[11]["spatial"]["status"])
		self.assertEqual({"switch.matrix-11.sensor.1", "solenoid.11.emitter.9"}, {item["placement_id"] for item in self.report["extrapolations"]})
		self.assertEqual(len(placed), self.report["placement_count"] + len(self.report["single_view_placements"]))

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		for first, last in ((9, 12), (13, 17)):
			rows = [self.place("switch", n)[1] for n in range(first, last + 1)]
			self.assertEqual(rows, sorted(rows))
			self.assertEqual({first < 13}, {self.place("switch", n)[0] < .5 for n in range(first, last + 1)})
		for n in range(9, 18):
			self.assertLess(math.dist(self.place("switch", n), self.place("lamp", n)), .09, n)
		top, left, right, bottom = (self.place("switch", n) for n in (24, 25, 26, 27))
		self.assertTrue(top[1] < left[1] < bottom[1] and left[0] < top[0] < right[0])
		self.assertGreater(self.place("switch", 35)[0], self.place("switch", 36)[0])
		self.assertLess(self.place("switch", 42)[0], self.place("switch", 41)[0])
		self.assertGreater(self.place("switch", 22)[0], self.place("switch", 54)[0])

	def test_moved_read_stops_the_build(self) -> None:
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		seed = copy.deepcopy(seed)
		seed["pages"]["bare-board-2-top"]["reads"]["kick-slot-left-wall"]["pixel"][1] += 90
		with mock.patch.object(spatial.placements, "read_seeds", lambda game, root: (geometry, seed)), self.assertRaises(ValueError):
			spatial.placements.positions(spatial.GAME, ROOT)

	def test_deterministic_products_and_drift(self) -> None:
		curator.check(ROOT)
		self.assertEqual((ROOT / curator.SEED).read_bytes(), (ROOT / curator.DEFINITION).read_bytes())
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			shutil.copytree(ROOT / curator.EXCERPTS, root / curator.EXCERPTS)
			curator.verify_excerpts(root)
			with (root / curator.EXCERPTS / "solenoid-table.md").open("ab") as stream:
				stream.write(b"x")
			with self.assertRaisesRegex(RuntimeError, "drifted"):
				curator.verify_excerpts(root)
		with tempfile.TemporaryDirectory() as temporary:
			target = Path(temporary) / curator.AUTHOR_READY
			target.parent.mkdir(parents=True)
			target.write_bytes(b"{}")
			for run in (curator.check, curator.generate):
				with self.assertRaisesRegex(RuntimeError, "author-ready"):
					run(Path(temporary))

	def test_excerpts_hold_the_tables_the_data_uses(self) -> None:
		switches = (ROOT / curator.EXCERPTS / "location-lists.md").read_text(encoding="utf-8")
		for n, part in enumerate(data.SWITCH_PARTS, 1):
			if part and n != 54:
				self.assertRegex(switches, rf"(?m)^\| {n} \| {part}\*? \|")
		table = (ROOT / curator.EXCERPTS / "solenoid-table.md").read_text(encoding="utf-8")
		for _, printed, _, _, wire, cpu, plug, transistor, part, _ in data.SOLENOIDS:
			[row] = [line for line in table.splitlines() if line.startswith((f"| {printed} |", f"| {printed} [3] |"))]
			for value in (wire, cpu, plug.replace(", ", ","), transistor, part):
				self.assertIn(value, row)

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		for old, new in (('"address":25,"name":"UPPER L. KICKER"', '"address":5,"name":"UPPER L. KICKER"'), ('"relay":true', '"relay":false')):
			broken = copy.deepcopy(document)
			run = broken["runtime"]["observations"]["runs"]["coil-test"]
			self.assertIn(old, run["note"])
			run["note"] = run["note"].replace(old, new, 1)
			with self.assertRaises(ValueError):
				evidence.validate_compact(broken)


@unittest.skipUnless(all(os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")), "external evidence roots not configured")
class RetainedEvidenceTests(unittest.TestCase):
	def test_manual_table_pictures_and_runs(self) -> None:
		curator.verify_evidence(ROOT)

	def test_changed_trace_is_rejected(self) -> None:
		folder = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence.HARNESS
		broken = json.loads((folder / "gameplay-run.json").read_bytes())
		for step in broken["steps"]:
			step.get("transitions", {})["solenoids"] = []
		with self.assertRaises(ValueError):
			evidence.gameplay_note(broken)


if __name__ == "__main__":
	unittest.main()

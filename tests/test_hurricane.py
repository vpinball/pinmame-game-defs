"""Hurricane: address contract, polarity, placements, runtime evidence and drift guards."""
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
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine
import curate_hurricane as curator
import hurricane_data as data
import hurricane_runtime_evidence as evidence
import hurricane_spatial as spatial

MATRIX = {10 * column + row for column in range(1, 9) for row in range(1, 9)}


class HurricaneTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.report = load_json(ROOT / curator.REPORT)
		groups = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in cls.definition[kind]}
		cls.devices = groups
		cls.inputs, cls.solenoids, cls.lamps, cls.strings = ({n: d for (group, n), d in groups.items() if group == name} for name in ("switch", "solenoid", "lamp", "gi"))
		cls.runs = load_json(evidence.OUT)["runtime"]["observations"]["runs"]

	def places(self, group: str, number: int) -> list[tuple[float, float]]:
		return [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]

	def place(self, group: str, number: int) -> tuple[float, float]:
		[point] = self.places(group, number)
		return point

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("williams.hurricane.1991", "50012", 1257, "GrX09-M85bb", 1991), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"hurr_l2": "identical", "hurr_d2": "identical", "hurr_d2bs": "compatible"}, {k: d["physical_compatibility"] for k, d in drivers.items()})
		self.assertEqual({"hurr_l2": None, "hurr_d2": "hurr_l2", "hurr_d2bs": "hurr_l2"}, {k: d.get("clone_of") for k, d in drivers.items()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "partial"):
			self.assertFalse((ROOT / "machines" / folder / "williams/hurricane-1991.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(1, 9), *MATRIX, *range(111, 119)}, set(self.inputs))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(MATRIX, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.strings))
		self.assertEqual(set(range(1, 9)), {n for group, n in self.devices if group == "dip"})
		unused = lambda devices: {n for n, d in devices.items() if d["availability"] == "unused"}
		self.assertEqual({32, 41, 46, 47, 48, 54, 58, *range(65, 69), *range(71, 79), *range(81, 89), 111, 113, *range(115, 119)}, unused(self.inputs))
		self.assertEqual({3, 8, 16, 32, *range(33, 45), 49, 50}, unused(self.solenoids))
		self.assertEqual({65, 66, 67}, unused(self.lamps))
		self.assertEqual({23}, {n for n, d in self.inputs.items() if d["availability"] == "optional"})

	def test_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		statuses = {p["provenance"]["status"] for d in self.devices.values() for p in d["spatial"].get("placements", ())}
		self.assertEqual({"validated"}, statuses)

	def test_only_the_light_barrier_is_inverted(self) -> None:
		self.assertEqual({24, 31}, {n for n, d in self.inputs.items() if d.get("normally_closed")})
		self.assertEqual(evidence.INVERTED, (31,))
		self.assertEqual({23, 31, 33, 34, 35}, {n for n, d in self.inputs.items() if d["physical"]["switch_type"] == "opto"})
		self.assertEqual({16, 17, 18, 22, 24}, {n for n, d in self.inputs.items() if d.get("initial_active")})
		contract = (ROOT / curator.EXCERPTS / "pinmame-contract.md").read_text(encoding="utf-8")
		self.assertIn("{ 0x00, 0x00, 0x00, 0x01, 0x00,", contract)
		self.assertIn("column 3 row 1: switch 31", contract)

	def test_rom_names_agree_with_the_tables(self) -> None:
		used = {n for n in range(1, 29) if n in data.SOLENOIDS}
		names = dict(enumerate(evidence.COILS, 1)) | dict(enumerate(evidence.FLASHERS, 17))
		self.assertEqual(used, {n for n, name in names.items() if name != "UNUSED"})
		self.assertEqual(set(data.LAMPS), {n for n, name in evidence.LAMPS.items() if name != "UNUSED"})
		self.assertEqual(set(data.SWITCHES) - {11, 12}, {n for n, name in evidence.SWITCHES.items() if name != "UNUSED"})
		self.assertIn("5 MILL", evidence.LAMPS[48])
		self.assertIn("5 Million", self.lamps[48]["label"])

	def test_flippers_hang_on_the_buttons_and_the_relay(self) -> None:
		copies = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["id"].startswith("rel.flipper-copy")}
		self.assertEqual({("switch.fliptronic-112", self.inputs[11]["id"]), ("switch.fliptronic-114", self.inputs[12]["id"])}, copies)
		for n, button in ((11, 112), (12, 114)):
			self.assertIn(f"drive {button}, not {n}", self.inputs[n]["physical"]["notes"])
		self.assertEqual({"virtual"}, {self.solenoids[n]["kind"] for n in range(45, 49)})
		[flippers] = [m for m in self.definition["mechanisms"] if m["id"] == "mech.flippers"]
		self.assertEqual(["solenoid.state-31"], flippers["actuators"])
		self.assertIn("in attract mode, in play and after the tilt alike", self.runs["flippers-in-play"]["note"])

	def test_bulb_counts(self) -> None:
		self.assertEqual({17: 3, 18: 3, 19: 2, 20: 2, 21: 2, 22: 2, 23: 3, 24: 2, 25: 2, 26: 2, 27: 2, 28: 3}, {n: self.solenoids[n]["physical"]["quantity"] for n in range(17, 29)})
		for n in range(17, 29):
			self.assertEqual(data.FLASHER_BULBS[n][0], len(self.places("solenoid", n)), n)
		self.assertEqual({0: None, 1: None, 2: 18, 3: None, 4: 19}, {n: d["physical"].get("quantity") for n, d in self.strings.items()})
		self.assertEqual([18, 19], [len(self.places("gi", n)) for n in (2, 4)])
		self.assertEqual({85}, {n for n, d in self.lamps.items() if d["physical"].get("quantity", 1) != 1})

	def test_illumination_strings_lie_where_the_wires_go(self) -> None:
		left, right = self.places("gi", 2), self.places("gi", 4)
		self.assertEqual(37, len({*left, *right}))
		self.assertLess(sum(x for x, _ in left) / len(left), .4)
		self.assertGreater(sum(x for x, _ in right) / len(right), .6)

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		rear_to_front = [self.place("switch", n)[1] for n in range(42, 46)]
		self.assertEqual(rear_to_front, sorted(rear_to_front))
		front_to_rear = [self.place("switch", n)[1] for n in (33, 34, 35)]
		self.assertEqual(front_to_rear, sorted(front_to_rear, reverse=True))
		trough = [self.place("switch", n)[0] for n in (15, 18, 17, 16)]
		self.assertEqual(trough, sorted(trough))
		lanes = [self.place("switch", n)[0] for n in (38, 37, 26, 27)]
		self.assertEqual(lanes, sorted(lanes))
		for switch, lamp in ((38, 17), (37, 18), (26, 38), (27, 37)):
			self.assertLess(abs(self.place("switch", switch)[0] - self.place("lamp", lamp)[0]), .05)
		juggler = [self.place("lamp", n)[0] for n in range(81, 85)]
		self.assertEqual(juggler, sorted(juggler))
		digits = [self.place("lamp", n)[0] for n in (46, 47, 48)]
		self.assertEqual(digits, sorted(digits))
		self.assertLess(self.place("switch", 56)[0], self.place("switch", 57)[0])
		self.assertLess(self.place("switch", 62)[0], .2)
		self.assertGreater(self.place("switch", 61)[0], .6)
		for switch, coil in ((51, 13), (52, 14), (53, 15)):
			self.assertEqual(self.place("switch", switch), self.place("solenoid", coil))
		for lane, socket in zip((37, 26), self.places("lamp", 85), strict=True):
			self.assertLess(math.dist(self.place("switch", lane), socket), .14)

	def test_raised_parts_need_their_photographs_and_the_drawing(self) -> None:
		raised = self.report["raised"]
		for part in spatial.RAISED.values():
			self.assertGreaterEqual(raised["parts"][part]["photos"], 4)
		for _, part in spatial.AT_DRAWING.values():
			self.assertLessEqual(raised["parts"][part]["offset"], raised["limit"])
		seed = copy.deepcopy(load_json(ROOT / spatial.CAMERAS))
		name = next(iter(seed["photos"]))
		part = next(iter(seed["photos"][name]["reads"]))
		seed["photos"][name]["reads"][part][0] += 200
		with mock.patch.object(spatial, "camera_seed", lambda root: seed), self.assertRaises((ValueError, RuntimeError)):
			spatial.located(ROOT)

	def test_moved_read_stops_the_build(self) -> None:
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		seed = copy.deepcopy(seed)
		seed["pages"]["blank-playfield"]["reads"]["insert-41"]["pixel"][1] += 90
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
			target = Path(temporary) / curator.PARTIAL
			target.parent.mkdir(parents=True)
			target.write_bytes(b"{}")
			for run in (curator.check, curator.generate):
				with self.assertRaisesRegex(RuntimeError, "partial record"):
					run(Path(temporary))

	def test_excerpts_hold_the_tables_the_data_uses(self) -> None:
		text = {name: (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8") for name in ("solenoid-table.md", "switch-matrix.md", "lamp-matrix.md", "general-illumination.md")}
		short = {"Violet": "Vio", "Brown": "Brn", "Black": "Blk", "Blue": "Blu", "Green": "Grn", "Yellow": "Yel", "Orange": "Org", "Gray": "Gry", "Red": "Red"}
		for n, (_, kind, wire, playfield, other, transistor, *_) in data.SOLENOIDS.items():
			[row] = [line for line in text["solenoid-table.md"].splitlines() if line.startswith(f"| {n:02} |") and "G.I." not in line]
			for value in ("-".join(short[part] for part in wire.split("-")), playfield, other, transistor):
				self.assertIn(value, row)
		for name, columns, rows in (("switch-matrix.md", data.SWITCH_COLUMNS, data.SWITCH_ROWS), ("lamp-matrix.md", data.LAMP_COLUMNS, data.LAMP_ROWS)):
			for number, (wire, pin, chip) in columns.items():
				self.assertRegex(text[name], rf"Column {number}, {wire}, {pin}[^|]*, {chip} \|")
			for number, (wire, pin, chip) in rows.items():
				self.assertIn(f"| {number}, {wire}, {pin}, {chip} |", text[name])
		for _, feed, pins, back, back_pins, triac, fuse, _, _ in data.STRINGS.values():
			table = text["general-illumination.md"]
			[first] = [line for line in table.splitlines() if line.startswith(f"| {feed} |")]
			[second] = [line for line in table.splitlines() if line.startswith(f"| {back} |")]
			self.assertTrue(all(pin in first for pin in pins.split(", ")) and triac in first)
			self.assertTrue(all(pin in second for pin in back_pins.split(", ")) and fuse in second)

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		for run, old, new in (("solenoid-test", '"address":4,"name":"LEFT JUGGLER"', '"address":5,"name":"LEFT JUGGLER"'), ("single-lamps", '"address":48,"name":"HURR. 5 MILL."', '"address":48,"name":"HURR. 3 MILL."')):
			broken = copy.deepcopy(document)
			note = broken["runtime"]["observations"]["runs"][run]
			self.assertIn(old, note["note"])
			note["note"] = note["note"].replace(old, new, 1)
			with self.assertRaises(ValueError):
				evidence.validate_compact(broken)


@unittest.skipUnless(all(os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")), "external evidence roots not configured")
class RetainedEvidenceTests(unittest.TestCase):
	def test_manual_table_pictures_and_runs(self) -> None:
		curator.verify_evidence(ROOT)

	def test_changed_trace_is_rejected(self) -> None:
		folder = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / evidence.HARNESS
		run = evidence.Run(folder, "ball-in-play", evidence.load_glyphs())
		evidence.ball_note(run)
		for step in run.data["steps"]:
			step.get("transitions", {})["solenoids"] = []
		with self.assertRaises(ValueError):
			evidence.ball_note(run)


if __name__ == "__main__":
	unittest.main()

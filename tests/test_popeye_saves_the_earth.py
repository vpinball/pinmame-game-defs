"""Popeye Saves the Earth: address contract, polarity, placements, runtime evidence and drift guards."""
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
import curate_popeye as curator
import popeye_data as data
import popeye_runtime_evidence as evidence
import popeye_spatial as spatial

MATRIX = {10 * column + row for column in range(1, 9) for row in range(1, 9)}


class PopeyeSavesTheEarthTests(unittest.TestCase):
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
		self.assertEqual(("bally.popeye-saves-the-earth.1994", "50022", 1851, "GR0lW-MJPVV", 1994), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"pop_lx5", "pop_dx5", "pop_lx4", "pop_la4", "pop_pa3", "pop_pa4"}, set(drivers))
		self.assertEqual({"identical"}, {d["physical_compatibility"] for d in drivers.values()})
		self.assertEqual(["pop_lx5"], [k for k, d in drivers.items() if "clone_of" not in d])
		self.assertEqual({"pop_pa3", "pop_pa4"}, {k for k, d in drivers.items() if d["year"] == "1993"})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "author-ready"):
			self.assertFalse((ROOT / "machines" / folder / "bally/popeye-saves-the-earth-1994.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(1, 9), *MATRIX, *range(111, 119)}, set(self.inputs))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(MATRIX, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.strings))
		self.assertEqual(set(range(1, 9)), {n for group, n in self.devices if group == "dip"})
		self.assertEqual({25, 32, *range(37, 45), 49, 50}, {n for n, d in self.solenoids.items() if d["availability"] == "unused"})
		self.assertEqual({"used"}, {d["availability"] for group in (self.inputs, self.lamps, self.strings) for d in group.values()})

	def test_only_the_upper_illumination_has_no_place(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual({"spatial_placement"}, {k for k, v in coverage["dimensions"].items() if v != "validated"})
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual([("gi", 4)], [key for key, d in self.devices.items() if "spatial" not in d])
		self.assertIn("Resolution path", self.strings[4]["physical"]["notes"])
		self.assertEqual("gi.upper-playfield-illumination", self.report["unresolved"][0]["device_id"])
		[row] = [d for d in load_json(ROOT / "catalog/pinmame.json")["machines"] if d["id"] == curator.MACHINE_ID]
		self.assertEqual(94, row["completion_score"])

	def test_observed_placements_are_listed_with_their_reason(self) -> None:
		observed = {p["id"] for d in self.devices.values() for p in d.get("spatial", {}).get("placements", ()) if p["provenance"]["status"] != "validated"}
		listed = {row["placement_id"]: row["reason"] for row in self.report["unresolved"] if "placement_id" in row}
		self.assertEqual(observed, set(listed))
		self.assertTrue(all(listed.values()))
		for d in self.devices.values():
			if d.get("spatial", {}).get("placements"):
				states = {p["provenance"]["status"] for p in d["spatial"]["placements"]}
				self.assertEqual("observed" if "observed" in states else "validated", d["spatial"]["status"], d["id"])

	def test_twenty_light_barriers_are_inverted(self) -> None:
		barriers = {*range(31, 38), 46, 47, 48, *range(51, 58), 81, 82, 83}
		self.assertEqual(barriers, set(evidence.OPTOS))
		self.assertEqual(barriers | {24}, {n for n, d in self.inputs.items() if d.get("normally_closed")})
		self.assertEqual(barriers | {112, 114, 116, 118}, {n for n, d in self.inputs.items() if d["physical"]["switch_type"] == "opto"})
		self.assertEqual({22, 24, *range(51, 57)}, {n for n, d in self.inputs.items() if d.get("initial_active")})
		self.assertEqual([24], [n for n, d in self.inputs.items() if d.get("constant_active")])
		for n in barriers:
			self.assertIn("PinMAME inverts the address", self.inputs[n]["physical"]["notes"])
		matrix = (ROOT / curator.EXCERPTS / "switch-matrix.md").read_text(encoding="utf-8")
		for n in MATRIX:
			self.assertEqual(n in barriers, f"({n})*" in matrix, n)

	def test_wheel_codes(self) -> None:
		codes = {"000": "10 Million", "010": "Lite Lock", "001": "Spinach Can", "011": "Oyl", "100": "Spot Animal", "110": "2 Million", "101": "Spot Item", "111": "100,000"}
		[wheel] = [m for m in self.definition["mechanisms"] if m["id"] == "mech.skill-wheel"]
		note, table = self.runs["wheel-awards"]["note"], (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8")
		awards = json.loads(note[note.index("{"):note.rindex("}") + 1])
		self.assertEqual({"000": "10,000,000", "100": "SPOT ANIMAL", "010": "LOCK LIT", "110": "2,000,000", "001": "LITE SPINACH", "101": "GET ITEMS TO LIGHT INSTANT MULTIBALL", "011": "O Y L", "111": "100,000"}, awards)
		self.assertIn(", ".join(f"{code} {award}" for code, award in codes.items()), wheel["behavior"])
		for code, award in codes.items():
			self.assertIn(f"| {' | '.join(code)} | {award} |", table)
		self.assertEqual([self.inputs[n]["id"] for n in (46, 47, 48, 37)], wheel["sensors"])
		self.assertEqual([self.solenoids[17]["id"]], wheel["actuators"])

	def test_rom_names_agree_with_the_tables(self) -> None:
		self.assertEqual({n for n in range(1, 29) if n != 25}, {*evidence.COILS, *evidence.FLASHERS})
		self.assertEqual({n for n in range(1, 29) if n != 25}, set(data.SOLENOIDS))
		self.assertEqual(MATRIX, set(data.LAMPS))
		self.assertEqual(MATRIX, set(data.SWITCHES))
		for n, name in ((62, "DOLPHIN"), (67, "PANDA"), (68, "LEOPARD"), (73, "RHINO"), (75, "EAGLE"), (63, "INSTANT"), (64, "LEFT POPPER")):
			self.assertIn(name, evidence.LAMPS[n])
			self.assertIn(name.title(), self.lamps[n]["label"])
		for switch, lamp in ((64, 62), (65, 75), (66, 68), (67, 67), (68, 73)):
			self.assertEqual(self.inputs[switch]["label"], self.lamps[lamp]["label"])

	def test_flipper_wiring_follows_the_circuit_drawings(self) -> None:
		note = self.runs["flipper-coil-test"]["note"]
		for row in json.loads(note[note.index("["):note.rindex("]") + 1]):
			power, hold = (min(row["moves"]), max(row["moves"])) if "POWER" in row["name"] else (None, row["moves"][0])
			wiring = self.solenoids[power or hold]["wiring"]
			self.assertEqual(row["wires"], [wiring["control_wire"], wiring["power_wire"]])
		self.assertEqual({33: "J907-1", 34: "J907-1", 35: "J907-4", 36: "J907-4", 45: "J907-7", 46: "J907-7", 47: "J907-9", 48: "J907-9"}, {n: self.solenoids[n]["wiring"]["power_connection"] for n in data.FLIPPER_COILS})
		self.assertEqual(("Black-Yellow", "Blue-Violet"), tuple(self.inputs[n]["wiring"]["drive_wire"] for n in (112, 116)))
		[flippers] = [m for m in self.definition["mechanisms"] if m["id"] == "mech.flippers"]
		self.assertEqual({self.solenoids[n]["id"] for n in data.FLIPPER_COILS}, set(flippers["actuators"]))
		self.assertIn("only while the ball is on the upper playfield", self.runs["flippers-in-play"]["note"])

	def test_bulb_counts(self) -> None:
		for n, (playfield, backbox) in data.FLASHER_BULBS.items():
			self.assertEqual(playfield + backbox, self.solenoids[n]["physical"]["quantity"], n)
			self.assertEqual(playfield, len(self.places("solenoid", n)), n)
		self.assertEqual({0: 15, 1: 11, 2: None, 3: None, 4: 9}, {n: d["physical"].get("quantity") for n, d in self.strings.items()})
		self.assertEqual([15, 11], [len(self.places("gi", n)) for n in (0, 1)])
		self.assertEqual(26, len({*self.places("gi", 0), *self.places("gi", 1)}))
		self.assertLess(max(x for x, _ in self.places("gi", 0)), .5)
		self.assertGreaterEqual(min(x for x, _ in self.places("gi", 1)), .5)
		self.assertEqual({41, 76, 77}, {n for n, d in self.inputs.items() if len(d["spatial"].get("placements", ())) == 2})

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		for group, order in (("switch", (68, 67, 66, 65, 64)), ("lamp", (73, 67, 68, 75, 62)), ("switch", (71, 72, 73)), ("lamp", (53, 54, 55)), ("switch", (26, 27, 28)), ("lamp", (35, 36, 37)), ("lamp", (38, 27, 26, 25))):
			rear_to_front = [self.place(group, n)[1] for n in order]
			self.assertEqual(rear_to_front, sorted(rear_to_front), order)
		for group, order in (("switch", (11, 42, 15)), ("lamp", (11, 12, 13)), ("switch", (16, 17)), ("lamp", (76, 77, 78)), ("switch", (82, 83)), ("switch", (56, 55, 54, 53, 52, 51, 57, 86)), ("switch", (74, 75, 78, 85)), ("lamp", (43, 44, 45, 46)), ("switch", (61, 62)), ("solenoid", (47, 45)), ("solenoid", (35, 33))):
			left_to_right = [self.place(group, n)[0] for n in order]
			self.assertEqual(left_to_right, sorted(left_to_right), order)
		for switch, coil in ((16, 9), (17, 10), (18, 11), (31, 2), (32, 1), (36, 8), (57, 5), (46, 17)):
			self.assertEqual(self.place("switch", switch), self.place("solenoid", coil))
		for flasher, lamp in ((18, 63), (19, 16), (20, 14), (21, 51), (26, 56), (27, 31)):
			self.assertEqual(self.place("lamp", lamp), self.places("solenoid", flasher)[0])
		doorways = [self.place("lamp", n)[0] for n in (76, 77, 78)]
		self.assertTrue(doorways[0] < self.place("switch", 82)[0] < doorways[1] < self.place("switch", 83)[0] < doorways[2])

	def test_moved_read_stops_the_build(self) -> None:
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		for read, build in (("insert-41", lambda: spatial.placements.positions(spatial.GAME, ROOT)), ("mark-36", lambda: spatial.own_rows(copy.deepcopy(self.definition), ROOT))):
			changed = copy.deepcopy(seed)
			for page in ("blank-playfield", "switch-drawing"):
				if read in changed["pages"][page]["reads"]:
					changed["pages"][page]["reads"][read]["pixel"][1] += 200
			with mock.patch.object(spatial.placements, "read_seeds", lambda game, root: (geometry, changed)), self.assertRaises((ValueError, RuntimeError)):
				build()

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
				with self.assertRaisesRegex(RuntimeError, "author-ready record"):
					run(Path(temporary))

	def test_excerpts_hold_the_tables_the_data_uses(self) -> None:
		text = {name: (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8") for name in ("solenoid-table.md", "switch-matrix.md", "lamp-matrix.md", "general-illumination.md")}
		short = {"Violet": "Vio", "Brown": "Brn", "Black": "Blk", "Blue": "Blu", "Green": "Grn", "Yellow": "Yel", "Orange": "Org", "Gray": "Gry", "Red": "Red"}
		brief = lambda wire: "-".join(short[name] for name in wire.split("-"))
		lines = text["solenoid-table.md"].splitlines()
		for n, (_, kind, wire, pins, transistor, part, *_) in data.SOLENOIDS.items():
			row = next(line for line in lines if line.startswith(f"| {n:02} |"))
			first, *second = pins.split(", ")
			for value in (brief(wire), transistor, first, *([data.TABLE_PINS[n]] if n in data.TABLE_PINS else second)):
				self.assertIn(f"| {value} |", row)
			if kind != "flasher":
				self.assertIn(part, row)
		for n, (_, _, wire, pin, transistor, part, *_) in data.FLIPPER_COILS.items():
			[row] = [line for line in lines if f"| {pin} |" in line and line.startswith(("| Lwr", "| Up"))]
			for value in (transistor, brief(wire), part):
				self.assertIn(f"| {value} |", row)
		for name, columns, rows in (("switch-matrix.md", data.SWITCH_COLUMNS, data.SWITCH_ROWS), ("lamp-matrix.md", data.LAMP_COLUMNS, data.LAMP_ROWS)):
			for values in (*columns.values(), *rows.values()):
				self.assertIn(", ".join(values), text[name])
		for _, feed, pins, back, back_pins, *_ in data.STRINGS.values():
			for wire, pin in ((feed, pins), (back, back_pins)):
				for one in pin.split(", "):
					self.assertIn(f"| {one} | {'White-Violet' if one == 'J120-8' else wire}, ", text["general-illumination.md"])
		screens = self.runs["gi-information"]["note"]
		for *_, triac, fuse, _ in data.STRINGS.values():
			self.assertRegex(screens, rf"{fuse} 5 AMP S\.B\.\",\"DRIVER {triac}\"")

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		for run, old, new in (("solenoid-test", '"address":1,"name":"RIGHT POPPER"', '"address":2,"name":"RIGHT POPPER"'), ("single-lamps", '"address":11,"name":"LEFT LANE"', '"address":11,"name":"RIGHT LANE"')):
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

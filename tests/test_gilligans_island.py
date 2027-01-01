"""Gilligan's Island: address contract, polarity, placements, runtime evidence and drift guards."""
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
import curate_gilligans_island as curator
import gilligans_island_data as data
import gilligans_island_runtime_evidence as evidence
import gilligans_island_spatial as spatial

MATRIX = {10 * column + row for column in range(1, 9) for row in range(1, 9)}


class GilligansIslandTests(unittest.TestCase):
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
		self.assertEqual(("bally.gilligan-s-island.1991", "20003", 1004, "GRBxQ-MnKX7", 1991), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"gi_l9", "gi_d9", "gi_l8", "gi_l6", "gi_d6", "gi_l4", "gi_d4", "gi_l3", "gi_d3"}, set(drivers))
		self.assertEqual({"identical"}, {d["physical_compatibility"] for d in drivers.values()})
		self.assertEqual({None} | {"gi_l9"}, {d.get("clone_of") for d in drivers.values()})
		self.assertEqual(["gi_l9"], [k for k, d in drivers.items() if "clone_of" not in d])
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "partial"):
			self.assertFalse((ROOT / "machines" / folder / "bally/gilligan-s-island-1991.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(1, 9), *MATRIX, *range(111, 119)}, set(self.inputs))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(MATRIX, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.strings))
		self.assertEqual(set(range(1, 9)), {n for group, n in self.devices if group == "dip"})
		unused = lambda devices: {n for n, d in devices.items() if d["availability"] == "unused"}
		self.assertEqual({15, 34, 81, 82, *range(85, 89), 111, 113, *range(115, 119)}, unused(self.inputs))
		self.assertEqual({*range(32, 45), 49, 50}, unused(self.solenoids))
		self.assertEqual({75, 78, *range(81, 88)}, unused(self.lamps))
		self.assertEqual({23}, {n for n, d in self.inputs.items() if d["availability"] == "optional"})

	def test_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		statuses = {p["provenance"]["status"] for d in self.devices.values() for p in d["spatial"].get("placements", ())}
		self.assertEqual({"validated"}, statuses)

	def test_the_island_switches_are_inverted(self) -> None:
		self.assertEqual({24, 77}, {n for n, d in self.inputs.items() if d.get("normally_closed")})
		self.assertFalse(self.inputs[76]["normally_closed"])
		self.assertEqual({23, 77}, {n for n, d in self.inputs.items() if d["physical"]["switch_type"] == "opto"})
		self.assertEqual({16, 17, 22, 24, 62, 76}, {n for n, d in self.inputs.items() if d.get("initial_active")})
		for n in (76, 77):
			self.assertIn("PinMAME inverts the address", self.inputs[n]["physical"]["notes"])
		contract = (ROOT / curator.EXCERPTS / "pinmame-contract.md").read_text(encoding="utf-8")
		self.assertIn("{ 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x60,", contract)
		self.assertIn("public 77 at 1 opens 77", self.runs["switch-levels"]["note"])

	def test_the_motor_waits_for_the_lock(self) -> None:
		self.assertIn("When 76 goes to 0, 9 starts", self.runs["island-homing"]["note"])
		self.assertIn("motor 9 never starts", self.runs["island-lock-stuck"]["note"])
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertEqual([self.inputs[76]["id"]], mechanisms["mech.island-lock"]["sensors"])
		self.assertEqual([self.solenoids[n]["id"] for n in (2, 11)], mechanisms["mech.island-lock"]["actuators"])
		self.assertEqual([self.inputs[n]["id"] for n in (61, 77, 71, 72, 73, 74, 31)], mechanisms["mech.island"]["sensors"])

	def test_rom_names_agree_with_the_tables(self) -> None:
		self.assertEqual(set(range(1, 29)) - {9, 11}, {*evidence.COILS, *evidence.FLASHERS})
		self.assertEqual(set(range(1, 29)), set(data.SOLENOIDS))
		self.assertEqual(set(data.LAMPS), {n for n, name in evidence.LAMPS.items() if name != "NU"})
		self.assertEqual(set(data.SWITCHES), {n for n, name in evidence.SWITCHES.items() if name != "NOT USED"} | {11, 12})

	def test_kona_and_jungle_run_follow_the_rom(self) -> None:
		for n, name in ((65, "Kona Top"), (66, "Kona Bottom"), (67, "Jungle Run Top"), (68, "Jungle Run Bottom")):
			self.assertEqual(name, self.lamps[n]["label"])
			self.assertEqual(name.split()[0].upper(), evidence.LAMPS[n].split()[0])
		items = {n: evidence.LAMPS[n] for n in range(41, 48)}
		self.assertEqual({44: "ITEM 1", 45: "ITEM 2", 47: "ITEM 3", 46: "ITEM 4", 43: "ITEM 5", 42: "ITEM 6", 41: "ITEM 7"}, items)
		self.assertIn("only after that are 65 and 66 lit", self.runs["lava-seltzer"]["note"])

	def test_flippers_hang_on_the_buttons_and_the_relay(self) -> None:
		copies = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["id"].startswith("rel.flipper-copy")}
		self.assertEqual({("switch.generic-112", self.inputs[11]["id"]), ("switch.generic-114", self.inputs[12]["id"])}, copies)
		for n, button in ((11, 112), (12, 114)):
			self.assertIn(f"drive {button}, not {n}", self.inputs[n]["physical"]["notes"])
		self.assertEqual({"virtual"}, {self.solenoids[n]["kind"] for n in range(45, 49)})
		[flippers] = [m for m in self.definition["mechanisms"] if m["id"] == "mech.flippers"]
		self.assertEqual(["solenoid.state-31"], flippers["actuators"])
		self.assertIn("in attract mode and after the tilt they move nothing", self.runs["flippers-in-play"]["note"])

	def test_bulb_counts(self) -> None:
		for n, (playfield, backbox) in data.FLASHER_BULBS.items():
			self.assertEqual(playfield + backbox, self.solenoids[n]["physical"]["quantity"], n)
			self.assertEqual(playfield, len(self.solenoids[n]["spatial"].get("placements", ())), n)
		self.assertEqual({0: None, 1: 6, 2: 18, 3: None, 4: 11}, {n: d["physical"].get("quantity") for n, d in self.strings.items()})
		self.assertEqual([6, 18, 11], [len(self.places("gi", n)) for n in (1, 2, 4)])
		self.assertEqual({44, 45, 61}, {n for n, d in self.inputs.items() if len(d["spatial"].get("placements", ())) == 2})

	def test_illumination_strings_lie_as_their_names_say(self) -> None:
		bottom, middle, top = (self.places("gi", n) for n in (1, 2, 4))
		self.assertEqual(35, len({*bottom, *middle, *top}))
		self.assertLess(max(y for _, y in top), min(y for _, y in middle))
		self.assertLess(max(y for _, y in middle), min(y for _, y in bottom))

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		for order in ((38, 37, 36), (46, 47, 48), (56, 55, 54, 53, 52, 51), (83, 63), (84, 64), (31, 33)):
			rear_to_front = [self.place("switch", n)[1] for n in order]
			self.assertEqual(rear_to_front, sorted(rear_to_front))
		for order in ((18, 16, 17), (25, 26, 27, 28), (71, 75, 65, 68)):
			left_to_right = [self.place("switch", n)[0] for n in order]
			self.assertEqual(left_to_right, sorted(left_to_right))
		for switch, lamp in ((26, 16), (27, 17), (28, 18), (36, 31), (37, 32), (38, 33), (46, 34), (47, 35), (48, 36), *((n, n - 30) for n in range(51, 57))):
			self.assertLess(math.dist(self.place("switch", switch), self.place("lamp", lamp)), .13, switch)
		for switch, coil in ((41, 13), (42, 14), (43, 15), (66, 4), (67, 16), (76, 2), (76, 11), (62, 23), (62, 24)):
			self.assertEqual(self.place("switch", switch), self.place("solenoid", coil))
		self.assertEqual(self.place("solenoid", 26), self.place("lamp", 56))
		exits = {n: self.place("switch", n) for n in (71, 72, 73, 74, 31)}
		hub = self.place("solenoid", 9)
		self.assertTrue(exits[71][0] < hub[0] < exits[72][0] and max(exits[71][1], exits[72][1]) < hub[1] < exits[73][1] < exits[74][1])
		self.assertLess(exits[31][0], exits[74][0])

	def test_raised_parts_need_their_photographs_and_the_drawing(self) -> None:
		raised = self.report["raised"]
		for part, fewest in spatial.RAISED.values():
			self.assertGreaterEqual(raised["parts"][part]["photos"], fewest)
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
		short = {"Violet": "Vio", "Brown": "Brn", "Black": "Blk", "Blue": "Blu", "Green": "Grn", "Yellow": "Yel", "Orange": "Orn", "Gray": "Gry", "Red": "Red"}
		lines = text["solenoid-table.md"].splitlines()
		for n, (_, kind, wire, pins, transistor, part, *_) in data.SOLENOIDS.items():
			[row] = [line for line in lines[:lines.index("`General Illumination Circuits`:")] if line.startswith(f"| {n:02} |")]
			for value in ("-".join(short[name] for name in wire.split("-")), transistor, *data.TABLE_PINS.get(n, pins).replace(" and ", ", ").split(", ")):
				self.assertIn(value, row)
			if kind != "flasher":
				self.assertIn(part, row)
			if n > 16:
				[row] = [line for line in lines if line.startswith(f"| {n} | {wire} |")]
				for pin in pins.split(", "):
					self.assertIn(pin, row)
		for name, columns, rows in (("switch-matrix.md", data.SWITCH_COLUMNS, data.SWITCH_ROWS), ("lamp-matrix.md", data.LAMP_COLUMNS, data.LAMP_ROWS)):
			for number, (wire, pin, chip) in columns.items():
				self.assertRegex(text[name], rf"Column {number}, {wire}, [^|]*, {chip} \|")
				self.assertIn(pin, text[name])
			for number, (wire, pin, chip) in rows.items():
				self.assertRegex(text[name], rf"\| {number}, {wire}, [^|]*, {chip} \|")
				self.assertIn(pin, text[name])
		table = text["general-illumination.md"].splitlines()
		for n, (_, feed, pins, back, back_pins, triac, fuse, _) in data.STRINGS.items():
			[first] = [line for line in table if line.startswith(f"| {feed} |")]
			[second] = [line for line in table if line.startswith(f"| {back.replace('-', '/')} |")]
			self.assertTrue(all(pin in first for pin in pins.split(", ")))
			self.assertTrue(all(pin in second for pin in back_pins.split(", ")) and second.endswith(f"| {fuse} |"))
			[row] = [line for line in lines if line.startswith(f"| {n + 1:02} |") and "G.I." in line]
			self.assertIn(f"| {triac} |", row)
			self.assertIn(f"DRIVER {triac}", self.runs["gi-information"]["note"])

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		for run, old, new in (("solenoid-test", '"address":1,"name":"LEFT LOCK"', '"address":2,"name":"LEFT LOCK"'), ("single-lamps", '"address":65,"name":"KONA TOP"', '"address":65,"name":"JUNGLE RUN TOP"')):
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

"""Banzai Run: two-board address contract, lifter and post facts, placements, runtime evidence and drift guards."""
from __future__ import annotations

import copy
import json
import math
import os
import re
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
import banzai_run_data as data
import banzai_run_runtime_evidence as evidence
import banzai_run_spatial as spatial
import curate_banzai_run as curator


def table_rows(name: str, heading: str) -> dict[str, list[str]]:
	"""First cell to the other cells of the table below a heading of an excerpt."""
	text = (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8")
	section = text.split(heading, 1)[1].split("\n## ", 1)[0]
	rows = [[cell.strip() for cell in line.strip("| ").split(" | ")] for line in section.splitlines() if line.startswith("| ")]
	return {row[0]: row[1:] for row in rows}


class BanzaiRunTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.report = load_json(ROOT / curator.REPORT)
		cls.devices = spatial.placements.devices_by_key(cls.definition)
		cls.inputs = {n: d for (group, n), d in cls.devices.items() if group == "switch"}
		cls.solenoids = {n: d for (group, n), d in cls.devices.items() if group == "solenoid"}
		cls.lamps = {n: d for (group, n), d in cls.devices.items() if group == "lamp"}

	def places(self, group: str, number: int) -> list[tuple[float, float]]:
		return [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("williams.banzai-run.1988", "566", 175, "GR9lZ-MkP2j", 1988), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"bnzai_l3": "identical", "bnzai_t3": "identical", "bnzai_g3": "identical", "bnzai_l1": "identical", "bnzai_pa": "compatible"}, {k: d["physical_compatibility"] for k, d in drivers.items()})
		self.assertEqual({None, "bnzai_l3"}, {d.get("clone_of") for d in drivers.values()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "partial"):
			self.assertFalse((ROOT / "machines" / folder / "williams/banzai-run-1988.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(-7, -3), *range(1, 65), *range(81, 89)}, set(self.inputs))
		self.assertEqual(set(range(1, 65)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		unused = lambda devices: {n for n, d in devices.items() if d["availability"] == "unused"}
		self.assertEqual({81, 83, 85, 86, 87, 88}, unused(self.inputs))
		self.assertEqual({24, *range(33, 45), *range(49, 65)}, unused(self.solenoids))
		self.assertEqual(set(), unused(self.lamps))
		self.assertEqual({False}, {d["normally_closed"] for d in self.inputs.values() if d["availability"] == "used"})

	def test_data_follows_the_printed_lists(self) -> None:
		lower, upper = (table_rows("location-lists.md", f"## PDF {page}") for page in (59, 61))
		for n, (_, part) in data.SWITCHES.items():
			printed = [rows[str(n)][0].rstrip("*") for rows in (lower, upper) if str(n) in rows and rows[str(n)][0] not in ("", "Not Used (USA)")]
			self.assertEqual(", ".join(printed) or None, part if n not in (30, 31) else None, n)
		coils = table_rows("location-lists.md", "## PDF 62")
		wiring = table_rows("solenoid-table.md", "# ")
		wiring = {key.split(" ")[0]: cells for key, cells in wiring.items()}
		for n, printed, _, _, wire, cpu, plug, transistor, part in data.SOLENOIDS:
			self.assertEqual((wire, cpu, transistor), (wiring[printed][2], wiring[printed][3].split(" ")[0], wiring[printed][5]), printed)
			self.assertIn(plug, wiring[printed][4])
			self.assertIn(coils[printed][0].lower().rstrip("s"), part.lower())
			if 25 <= n <= 32:
				self.assertEqual(data.CPU_WIRES[n - 25], wiring[printed][3].split("(")[1].rstrip(")"))
				bulbs = {kind: int(count) for count, kind in re.findall(r"(\d)([mlu])", wiring[printed][6])}
				self.assertEqual(data.FLASH_BULBS[n], tuple(bulbs.get(kind, 0) for kind in "mlu"))

	def test_lamp_classes_follow_the_matrix(self) -> None:
		lower = {int(cell.split()[0]): cell for cells in table_rows("lamp-matrix.md", "## PDF 31").values() for cell in cells if cell[0].isdigit()}
		upper = {int(cell.split()[0]): cell for cells in table_rows("lamp-matrix.md", "## PDF 32").values() for cell in cells if cell[0].isdigit()}
		self.assertEqual(set(range(1, 65)), set(lower))
		self.assertEqual({n for n, cell in lower.items() if "•" in cell}, set(data.BULBS_44))
		self.assertEqual({n for n, cell in lower.items() if "(blank)" in cell}, set(data.UPPER_ONLY))
		on_upper = {n for n, cell in upper.items() if "(blank)" not in cell}
		self.assertEqual({n + 48 for n in data.UPPER_COLUMN}, {n for n in on_upper if n > 64})
		self.assertEqual(on_upper - set(range(65, 73)), {*data.UPPER_ONLY, 37, 47, 48, 49, 50})
		self.assertEqual({23, 24}, {n for n, cell in lower.items() if "(2)" in cell})

	def test_rom_names_cover_the_coils(self) -> None:
		self.assertEqual({row[0] for row in data.SOLENOIDS}, set(dict(evidence.COILS)))
		self.assertEqual([n for pair in range(1, 9) for n in (pair, pair + 24)], [n for n, _ in evidence.COILS][:16])

	def test_lamp_column_three_serves_two_boards(self) -> None:
		gated = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["kind"] == "relay_gated"}
		self.assertEqual({("solenoid.22", f"lamp.matrix-{n}") for n in range(17, 25)} | {("solenoid.9", f"solenoid.{n}") for n in range(45, 49)}, gated)
		for n in range(17, 25):
			lamp, points = self.lamps[n], self.places("lamp", n)
			self.assertEqual([str(n), str(n + 48)], [a["value"] for a in lamp["aliases"] if a["namespace"] == "manual.address"])
			self.assertEqual(3 if n in (23, 24) else 2, len(points))
			self.assertEqual(0, points[-1][1])
			self.assertTrue(all(y > 0 for _, y in points[:-1]))
			self.assertIn("Never light both", lamp["physical"]["notes"])

	def test_shared_devices_have_one_placement_per_board(self) -> None:
		for group, numbers in (("switch", data.TWO_BOARD_SWITCHES), ("lamp", (37, 47, 48, 49, 50))):
			for n in numbers:
				points = self.places(group, n)
				self.assertEqual(2, len(points))
				self.assertTrue(points[0][1] > 0 == points[1][1], n)
				self.assertEqual(2, self.devices[group, n]["physical"]["quantity"])
		for n in curator.UPPER_SWITCHES:
			self.assertEqual([0], [y for _, y in self.places("switch", n)])
		for n in data.UPPER_ONLY:
			self.assertEqual([0], [y for _, y in self.places("lamp", n)])

	def test_bulb_counts(self) -> None:
		quantity = {n: d["physical"]["quantity"] for n, d in self.solenoids.items() if d["kind"] in ("flasher", "gi")}
		self.assertEqual({10: 37, 11: 18, 25: 1, 26: 1, **dict.fromkeys(range(27, 33), 3)}, quantity)
		for n, (marquee, lower, upper) in data.FLASH_BULBS.items():
			points = self.places("solenoid", n)
			self.assertEqual((lower, upper), (sum(y > 0 for _, y in points), sum(y == 0 for _, y in points)), n)
			self.assertEqual(bool(marquee), "on the marquee" in self.solenoids[n]["physical"]["notes"])
		self.assertEqual([37, 18], [len(self.places("solenoid", n)) for n in (10, 11)])
		self.assertEqual({0}, {y for _, y in self.places("solenoid", 11)})
		for n in (10, 11):
			self.assertTrue(self.solenoids[n]["physical"]["notes"].startswith("Reversed: energized means dark."))

	def test_lifter_and_post(self) -> None:
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		lifter, post = mechanisms["mech.ball-lifter"], mechanisms["mech.flipper-post"]
		self.assertEqual((["solenoid.13", "solenoid.15"], ["switch.matrix-13", "switch.matrix-51", "switch.matrix-63"]), (lifter["actuators"], lifter["sensors"]))
		self.assertIn("51, 51, 63, 63", lifter["behavior"])
		self.assertIn("50 is closed while it is down", post["behavior"])
		runs = load_json(evidence.OUT)["runtime"]["observations"]["runs"]
		self.assertIn("51, 51, 63, 63", runs["gameplay"]["note"])
		self.assertIn("5 is pulsed until 50 opens", runs["gameplay"]["note"])
		self.assertIn("closes 51 twice and then 63 twice", runs["lifter-test"]["note"])

	def test_flippers_and_jet_bumpers(self) -> None:
		copies = {(d["source"], d["destination"]) for d in self.definition["relationships"] if d["source"].startswith("switch.flipper-column")}
		self.assertEqual({("switch.flipper-column-84", "switch.matrix-25"), ("switch.flipper-column-82", "switch.matrix-34")}, copies)
		for n, button in ((25, 84), (34, 82)):
			self.assertIn(f"drive {button}, not {n}", self.inputs[n]["physical"]["notes"])
			self.assertEqual("cabinet_or_service", self.inputs[n]["spatial"]["reason"])
		for switch, coil in ((27, 17), (28, 19), (29, 21)):
			self.assertEqual(self.places("switch", switch), self.places("solenoid", coil))
			self.assertIn(f"does not pulse it from {switch}", self.solenoids[coil]["physical"]["notes"])

	def test_displays(self) -> None:
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 21, 7), (3, 29, 7)], [(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]])

	def test_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		broken = copy.deepcopy(self.definition)
		next(d for d in broken["inputs"] if d["id"] == "switch.matrix-51").pop("spatial")
		self.assertTrue(validate_machine(broken, ROOT))

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		at = lambda group, n: self.places(group, n)[0]
		for numbers, axis in (((14, 15, 16), 0), ((38, 39, 40), 0), ((46, 45, 44), 1), ((43, 18, 41), 1), ((26, 35), 1), ((12, 11, 10), 0)):
			values = [at("switch", n)[axis] for n in numbers]
			self.assertEqual(values, sorted(values), numbers)
		# The lamps of a group of three stand in the order of its switches.
		for group in ({14: 14, 15: 15, 16: 16}, {38: 38, 39: 39, 40: 40}, {41: 41, 42: 18, 43: 43}, {44: 44, 45: 45, 46: 46}):
			axis = 0 if min(group) < 41 else 1
			self.assertEqual(sorted(group, key=lambda n: at("lamp", n)[axis]), sorted(group, key=lambda n: at("switch", group[n])[axis]))
			for lamp, switch in group.items():
				self.assertLess(math.dist(at("lamp", lamp), at("switch", switch)), .11)
		for left, right in ((30, 31), (23, 24), (32, 20), (21, 22)):
			self.assertLess(at("switch", left)[0], .5)
			self.assertGreater(at("switch", right)[0], .5)
		self.assertEqual([], self.report["unresolved"])
		self.assertEqual(self.report["placement_count"], sum(len(d["spatial"].get("placements", ())) for d in self.devices.values()))

	def test_moved_read_stops_the_build(self) -> None:
		geometry, seed = spatial.placements.read_seeds(spatial.LOWER, ROOT)
		seed = copy.deepcopy(seed)
		page, name = next((page, name) for page, item in seed["pages"].items() for name in item["reads"] if name.startswith("jet-"))
		seed["pages"][page]["reads"][name]["pixel"][1] += 150
		with mock.patch.object(spatial.placements, "read_seeds", lambda game, root: (geometry, seed)), self.assertRaises(ValueError):
			spatial.placements.positions(spatial.LOWER, ROOT)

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

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		broken = copy.deepcopy(document)
		run = broken["runtime"]["observations"]["runs"]["coil-test"]
		old = '"address":25,"name":"LEFT SPINNER"'
		self.assertIn(old, run["note"])
		run["note"] = run["note"].replace(old, old.replace("25", "1"), 1)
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

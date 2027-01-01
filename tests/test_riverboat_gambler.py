"""Riverboat Gambler: address contract, ramp, wheel and diverter facts, placements, runtime evidence and drift guards."""
from __future__ import annotations

import copy
import json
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
import riverboat_gambler_data as data
import riverboat_gambler_runtime_evidence as evidence
import riverboat_gambler_spatial as spatial
import curate_riverboat_gambler as curator


def table_rows(name: str, heading: str) -> dict[str, list[str]]:
	"""First cell to the other cells of the table below a heading of an excerpt."""
	text = (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8")
	section = text.split(heading, 1)[1].split("\n## ", 1)[0]
	rows = [[cell.strip() for cell in line.strip("| ").split(" | ")] for line in section.splitlines() if line.startswith("| ")]
	return {row[0]: row[1:] for row in rows}


class RiverboatGamblerTests(unittest.TestCase):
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
		self.assertEqual(("williams.riverboat-gambler.1990", "50007", 1966, "G4E0z-MDvl7", 1990), tuple(machine[k] for k in ("id", "model_number", "ipdb_id", "opdb_id", "year")))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"rvrbt_l3": ("identical", None), "rvrbt_p7": ("compatible", "rvrbt_l3")}, {k: (d["physical_compatibility"], d.get("clone_of")) for k, d in drivers.items()})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d["machine_id"] == machine["id"]})
		for folder in ("stubs", "partial"):
			self.assertFalse((ROOT / "machines" / folder / "williams/riverboat-gambler-1990.json").exists())

	def test_every_address_has_a_disposition(self) -> None:
		self.assertEqual({*range(-7, -3), *range(1, 65), *range(81, 89)}, set(self.inputs))
		self.assertEqual(set(range(1, 65)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		unused = lambda devices: {n for n, d in devices.items() if d["availability"] == "unused"}
		self.assertEqual({-4, 21, 38, 41, 46, 47, 81, 83, 85, 86, 87, 88}, unused(self.inputs))
		self.assertEqual({22, 24, *range(33, 45), *range(49, 65)}, unused(self.solenoids))
		self.assertEqual({32, 38}, unused(self.lamps))
		self.assertEqual({False}, {d["normally_closed"] for d in self.inputs.values() if d["availability"] == "used"})

	def test_data_follows_the_printed_lists(self) -> None:
		switches, lamps, coils = (table_rows("location-lists.md", f"## PDF {page}") for page in (89, 91, 88))
		for n, (label, part) in data.SWITCHES.items():
			self.assertEqual("(blank)" if part is None else part, switches[str(n)][0], n)
			self.assertEqual(n in data.UNUSED_SWITCHES or n == 5, switches[str(n)][1] == "Not Used", n)
			self.assertEqual(n in data.UNUSED_SWITCHES, label == "Not Used", n)
		for n, label in enumerate(data.LAMPS, 1):
			self.assertEqual(n in data.UNUSED_LAMPS, label == "Not Used" == lamps[str(n)][1], n)
			if n not in (*data.UNUSED_LAMPS, 24):
				self.assertEqual({"#555", *(["#44"] if n == 40 else [])} if data.BULBS.get(n, ("#555",))[0] != "#44" else {"#44"}, set(lamps[str(n)][0].split(", ")), n)
		wiring = table_rows("solenoid-table.md", "# ")
		for n, printed, _, _, wire, cpu, plug, transistor, part in data.SOLENOIDS:
			_, _, color, board, plugs, driver, load = wiring[printed]
			self.assertEqual((wire, transistor), (color, driver), printed)
			self.assertIn(plug, plugs)
			self.assertEqual(f"({data.CPU_WIRES[n - 25]})" if 25 <= n <= 32 else cpu, board)
			self.assertIn(part.split("/906")[0].rstrip("s").removesuffix(" flashlamp"), load)
			if 25 <= n <= 32:
				self.assertEqual(data.FLASH_BULBS[n], (int("1p" in load), int("1i" in load)))
			self.assertIn(printed if n == 9 else printed.lstrip("0"), coils)

	def test_matrices_name_every_address(self) -> None:
		for name, used in (("switch-matrix.md", {n for n in data.SWITCHES if n not in data.UNUSED_SWITCHES}), ("lamp-matrix.md", set(range(1, 65)) - set(data.UNUSED_LAMPS))):
			text = (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8")
			cells = [cell for cells in table_rows(name, "| Row | Column 1 ").values() for cell in cells if cell[:1].isdigit()]
			self.assertEqual(used, {int(cell.split()[0]) for cell in cells if not cell.endswith("Not Used")})
			self.assertEqual(set(range(1, 65)), {int(cell.split()[0]) for cell in cells})
			columns, rows = (data.SWITCH_COLUMNS, data.SWITCH_ROWS) if name.startswith("switch") else (data.LAMP_COLUMNS, data.LAMP_ROWS)
			for wire, pin, *_ in (*columns, *rows):
				self.assertIn(f"{wire.title()} | {pin}", text)

	def test_rom_names_cover_the_addresses(self) -> None:
		self.assertEqual({row[0] for row in data.SOLENOIDS} | {22}, set(dict(evidence.COILS)))
		self.assertEqual([n for pair in range(1, 9) for n in (pair, pair + 24)], [n for n, _ in evidence.COILS][:16])
		for names, unused in ((dict(evidence.COILS), {22}), (dict(evidence.LAMPS), set(data.UNUSED_LAMPS)), (dict(evidence.SWITCHES), set(data.UNUSED_SWITCHES))):
			self.assertEqual(unused, {n for n, name in names.items() if name == "NOT USED"})

	def test_parts_behind_the_backglass_have_no_placement(self) -> None:
		away = lambda devices: {n for n, d in devices.items() if d["availability"] == "used" and d["spatial"]["status"] == "not_applicable"}
		self.assertEqual(set(data.INSERT_PANEL_LAMPS), away(self.lamps))
		self.assertEqual({7, 11, 12, 14, 15, 16, 23, *range(45, 49)}, away(self.solenoids))
		self.assertEqual({-7, -6, -5, *range(1, 9), *range(57, 64), 82, 84}, away(self.inputs))

	def test_bulb_counts(self) -> None:
		quantity = {n: d["physical"]["quantity"] for n, d in self.solenoids.items() if d["kind"] in ("flasher", "gi")}
		self.assertEqual({9: 1, 10: 33, 11: 2, 16: 2, 32: 1, **dict.fromkeys(range(25, 32), 2)}, quantity)
		for n in (9, *range(25, 33)):
			self.assertEqual(1, len(self.places("solenoid", n)), n)
			self.assertEqual(quantity[n] == 2, "the second has no placement" in self.solenoids[n]["physical"]["notes"])
		self.assertEqual(33, len(set(self.places("solenoid", 10))))
		self.assertIn("Reversed: energized means dark.", self.solenoids[10]["physical"]["notes"])
		for n in set(range(1, 65)) - set(data.UNUSED_LAMPS) - set(data.INSERT_PANEL_LAMPS):
			self.assertEqual(data.BULBS.get(n, ("", 1))[1], len(self.places("lamp", n)), n)

	def test_ramp_wheel_and_diverter(self) -> None:
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		ramp, wheel, diverter = (mechanisms[f"mech.{key}"] for key in ("lift-ramp", "roulette-wheel", "diverter"))
		self.assertEqual((["solenoid.5", "solenoid.8"], "switch.matrix-45"), (ramp["actuators"], ramp["sensors"][0]))
		self.assertIn("45 is closed while the ramp is down", ramp["behavior"])
		self.assertEqual((["solenoid.14", "solenoid.15"], "switch.matrix-59"), (wheel["actuators"], wheel["sensors"][0]))
		self.assertIn("59 is closed while the beam is clear", wheel["behavior"])
		self.assertEqual(["solenoid.13"], diverter["actuators"])
		runs = load_json(evidence.OUT)["runtime"]["observations"]["runs"]
		for text in ("the ROM pulses 5 about once a second until 45 opens", "PICK A COLOR", "it opens as 39 closes, not at 15", "BALL LOCKED", "64 pulses nothing"):
			self.assertIn(text, runs["gameplay"]["note"])
		self.assertIn("BLACK and 256", runs["wheel-test"]["note"])
		for text in ("13 stays energized for 2.0 s, also when 48 opens at once", "A closure of 24 ends the pulse"):
			self.assertIn(text, runs["diverter"]["note"])

	def test_relationships_and_jet_bumpers(self) -> None:
		copies = {(d["source"], d["destination"]) for d in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-84", "switch.matrix-58"), ("switch.flipper-column-82", "switch.matrix-57"), ("solenoid.12", "switch.matrix-2")}, copies)
		for n, button in ((58, 84), (57, 82)):
			self.assertIn(f"drive {button}, not {n}", self.inputs[n]["physical"]["notes"])
		for switch, coil in ((29, 17), (30, 19), (31, 21)):
			self.assertEqual(self.places("switch", switch), self.places("solenoid", coil))
			self.assertEqual(self.places("switch", switch)[0], self.places("lamp", switch)[0])
			self.assertIn(f"The ROM pulses it after {switch}.", self.solenoids[coil]["physical"]["notes"])

	def test_displays(self) -> None:
		self.assertEqual([(0, 21, 7), (1, 32, 4), (2, 0, 16), (3, 20, 16)], [(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]])

	def test_author_ready(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([], validate_machine(self.definition, ROOT))
		broken = copy.deepcopy(self.definition)
		next(d for d in broken["inputs"] if d["id"] == "switch.matrix-44").pop("spatial")
		self.assertTrue(validate_machine(broken, ROOT))

	def test_parts_stand_where_the_machine_has_them(self) -> None:
		at = lambda group, n: self.places(group, n)[0]
		for group, numbers, axis in (("switch", (27, 26, 25), 0), ("switch", (11, 12, 13), 0), ("switch", (52, 51, 50, 49), 1), ("switch", (53, 54, 55, 56), 0), ("switch", (33, 34, 35, 36, 37), 1),
			("lamp", (17, 18, 19, 20, 21, 22), 0), ("lamp", (41, 42, 43, 44, 45), 0), ("lamp", (33, 34, 35, 36, 37), 1), ("lamp", (12, 11, 10, 9), 1), ("lamp", (52, 51, 50, 49), 1), ("lamp", (53, 54, 55, 56), 0), ("lamp", (25, 26, 27, 28), 1)):
			values = [at(group, n)[axis] for n in numbers]
			self.assertEqual(values, sorted(values), numbers)
		for left, right in (((18, 19), (22, 23)), ((28, 44), (32, 48)), ((15, 42), (39, 25))):
			self.assertLess(max(at("switch", n)[0] for n in left), min(at("switch", n)[0] for n in right))
		# The ovals of the back panel carry 3, 2 and 1 from the left.
		windows = [self.places("lamp", n)[1][0] for n in (4, 30, 31, 29)]
		self.assertEqual(windows, sorted(windows))
		self.assertEqual([], self.report["unresolved"])
		self.assertEqual(self.report["placement_count"], sum(len(d["spatial"].get("placements", ())) for d in self.devices.values()))

	def test_moved_read_stops_the_build(self) -> None:
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		seed = copy.deepcopy(seed)
		page, name = next((page, name) for page, item in seed["pages"].items() for name in item["reads"] if name.startswith("jet-"))
		seed["pages"][page]["reads"][name]["pixel"][1] += 150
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

	def test_compact_runtime_evidence(self) -> None:
		document = json.loads(evidence.OUT.read_bytes())
		jsonschema.Draft202012Validator(load_json(ROOT / "schemas/evidence.schema.json")).validate(document)
		evidence.validate_compact(document)
		broken = copy.deepcopy(document)
		run = broken["runtime"]["observations"]["runs"]["coil-test"]
		old = '"address":25,"name":"2 F.L. LEFT SLING"'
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

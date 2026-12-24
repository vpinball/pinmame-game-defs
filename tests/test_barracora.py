from __future__ import annotations

import copy
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_against_schema, validate_machine

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import barracora_runtime_evidence as runtime_evidence  # noqa: E402
import barracora_spatial as spatial  # noqa: E402
import curate_barracora as curator  # noqa: E402
import playfield_register as register  # noqa: E402

EXCERPTS = ROOT / "evidence/excerpts" / curator.MACHINE_ID
# Where every placed address belongs, read against the chart and location figures of the booklet and the photographs.
PLACES = {
	"switches": {
		9: (0.214, 0.102), 10: (0.187, 0.047), 11: (0.202, 0.179), 12: (0.506, 0.956), 13: (0.754, 0.894), 14: (0.813, 0.877),
		15: (0.868, 0.864), 16: (0.941, 0.877), 17: (0.335, 0.144), 18: (0.447, 0.144), 19: (0.558, 0.144), 20: (0.359, 0.284),
		21: (0.571, 0.282), 22: (0.469, 0.371), 23: (0.03, 0.712), 24: (0.875, 0.713), 25: (0.196, 0.377), 26: (0.763, 0.142),
		27: (0.432, 0.436), 28: (0.508, 0.436), 29: (0.19, 0.717), 30: (0.717, 0.718), 31: (0.093, 0.706), 32: (0.814, 0.707),
		33: (0.733, 0.223), 36: (0.16, 0.855), 37: (0.644, 0.101), 38: (0.203, 0.323), 39: (0.872, 0.499), 40: (0.082, 0.557),
		41: (0.08, 0.491), 42: (0.085, 0.461), 43: (0.09, 0.431), 44: (0.819, 0.442), 45: (0.826, 0.472), 46: (0.833, 0.503),
		47: (0.84, 0.533), 48: (0.847, 0.564),
	},
	"lamps": {
		7: (0.227, 0.466), 8: (0.695, 0.509), 9: (0.143, 0.14), 10: (0.112, 0.162), 11: (0.087, 0.186), 12: (0.071, 0.211),
		13: (0.062, 0.238), 14: (0.061, 0.265), 15: (0.069, 0.292), 16: (0.086, 0.317), 17: (0.335, 0.062), 18: (0.446, 0.062),
		19: (0.558, 0.062), 20: (0.335, 0.098), 21: (0.446, 0.098), 22: (0.558, 0.098), 23: (0.086, 0.789), 24: (0.822, 0.791),
		25: (0.153, 0.396), 26: (0.454, 0.884), 27: (0.286, 0.352), 28: (0.275, 0.329), 29: (0.264, 0.305), 30: (0.252, 0.263),
		31: (0.528, 0.033), 32: (0.367, 0.033), 33: (0.719, 0.344), 34: (0.719, 0.32), 35: (0.72, 0.289), 36: (0.317, 0.633),
		37: (0.333, 0.605), 38: (0.348, 0.576), 39: (0.363, 0.546), 40: (0.379, 0.517), 41: (0.6, 0.635), 42: (0.587, 0.605),
		43: (0.574, 0.576), 44: (0.562, 0.546), 45: (0.551, 0.517), 46: (0.342, 0.721), 47: (0.415, 0.721), 48: (0.49, 0.721),
		49: (0.564, 0.721), 50: (0.341, 0.76), 51: (0.415, 0.76), 52: (0.49, 0.76), 53: (0.566, 0.76), 54: (0.254, 0.798),
		55: (0.303, 0.798), 56: (0.354, 0.798), 57: (0.404, 0.798), 58: (0.454, 0.798), 59: (0.503, 0.798), 60: (0.552, 0.798),
		61: (0.601, 0.798), 62: (0.651, 0.798), 63: (0.416, 0.834), 64: (0.49, 0.834),
	},
	"coils": {
		1: (0.08, 0.491), 2: (0.085, 0.461), 3: (0.09, 0.431), 4: (0.819, 0.442), 5: (0.826, 0.472), 6: (0.833, 0.503),
		7: (0.84, 0.533), 8: (0.847, 0.564), 9: (0.082, 0.461), 10: (0.839, 0.502), 11: (0.506, 0.956), 12: (0.856, 0.865),
		13: (0.187, 0.047), 14: (0.202, 0.179), 17: (0.229, 0.039), 18: (0.359, 0.284), 19: (0.571, 0.282), 20: (0.469, 0.371),
		21: (0.19, 0.717), 22: (0.717, 0.718),
	},
}
# The part of the board that each address belongs to, under the name that an independent reader gave it.
PARTS = {
	"lamps": {
		7: "large round insert left (green, beside R R A B)", 8: "large round insert right (green, beside A C O R A)",
		**{9 + i: f"letter insert {letter} (BARACORA column)" for i, letter in enumerate(("B", "A1", "R1", "A2", "C", "O", "R2", "A3"))},
		**{16 + i: f"bonus insert {i}" for i in range(1, 7)},
		23: "insert SPECIAL left (large)", 24: "insert SPECIAL right (large)", 25: "insert 1000 WHEN LIT", 26: "insert SHOOT AGAIN", 27: "insert 30,000", 28: "insert 60,000", 29: "insert 90,000",
		30: "arrow LOCK vertical left", 31: "arrow LOCK top", 32: "arrow left of WHEN LIT", 33: "insert 20,000", 34: "insert 40,000", 35: "arrow EXTRA BALL",
		**{36 + i: f"ladder insert {value}" for i, value in enumerate(("5K", "10K", "15K", "20K", "25K", "x2", "x3", "x4", "x5", "x10"))},
		**{44 + i: f"SUPER upper row {i}X (above SUPER)" for i in range(2, 6)}, **{48 + i: f"lower row {i}X (below SUPER)" for i in range(2, 6)},
		**{53 + i: f"number insert {i} (bottom row of nine)" for i in range(1, 10)}, 63: "insert 10", 64: "insert 20",
	},
	"switches": {
		17: "top lane slot left", 18: "top lane slot middle", 19: "top lane slot right", 23: "front outer lane slot left (5000 ADV)", 24: "front outer lane slot right (5000 ADV)",
		31: "front inner lane slot left (ADV)", 32: "front inner lane slot right (ADV)", 20: "bumper ring left", 21: "bumper ring right", 22: "bumper ring lower",
		43: "target left 1 (RR)", 42: "target left 2 (A)", 41: "target left 3 (B)",
		44: "target right 1 (A)", 45: "target right 2 (C)", 46: "target right 3 (O)", 47: "target right 4 (R)", 48: "target right 5 (A)",
	},
}
ROOT_VARIABLES = ["PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT",
	"PINMAME_SOURCE_ROOT", "PINMAME_VPX_SCRIPTS_ROOT", "PINMAME_ROM_LIBRARY_ROOT"]


def tempdir():
	return tempfile.TemporaryDirectory(dir=os.environ.get("PINMAME_TEST_TMP_ROOT"))


def table_after(name: str, heading: str) -> list[list[str]]:
	"""Body rows of the first Markdown table after ``heading`` in an excerpt."""
	lines = (EXCERPTS / name).read_text(encoding="utf-8").splitlines()
	start = lines.index(heading)
	rows: list[list[str]] = []
	for line in lines[start + 1:]:
		if line.startswith("|"):
			cells = [c.strip() for c in line.strip("|").split("|")]
			if not set(cells[0]) <= {"-"}:
				rows.append(cells)
		elif rows:
			break
	return rows[1:]


class BarracoraCurationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.game = curator.build()
		by_group = lambda group, key: {d["binding"]["device"]: d for d in cls.game[key] if d["binding"]["group"] == group}
		cls.switches = by_group("pinmame.input.switch", "inputs")
		cls.dips = by_group("pinmame.input.dip", "inputs")
		cls.coils = by_group("pinmame.output.solenoid", "outputs")
		cls.lamps = by_group("pinmame.output.lamp", "outputs")
		cls.ids = {d["id"] for key in ["inputs", "outputs"] for d in cls.game[key]}

	def test_identity_single_driver_and_catalog_claim(self):
		identity = {k: v for k, v in self.game["machine"].items() if k != "playfield"}
		self.assertEqual(identity, {"id": "williams.barracora.1981", "name": "Barracora", "manufacturer": "Williams", "year": 1981,
			"model_number": "510", "kind": "physical_pinball", "ipdb_id": 177, "opdb_id": "GRo7K-MQ4e3"})
		self.assertEqual([(d["id"], d["physical_compatibility"]) for d in self.game["drivers"]], [("barra_l1", "identical")])
		self.assertEqual(self.game["controller"], {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claims = [m for m in catalog["machines"] if m["id"] == curator.MACHINE_ID]
		self.assertEqual(len(claims), 1)
		self.assertEqual(claims[0]["definition"], curator.DEFINITION.as_posix())
		self.assertEqual(claims[0]["missing"], [])
		self.assertEqual(claims[0]["completion_score"], 100)
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID}, {"barra_l1"})
		for directory in ["partial", "stubs"]:
			self.assertEqual(list((ROOT / "machines" / directory).glob("**/barracora*")), [])

	def test_every_legal_address_has_a_disposition(self):
		self.assertEqual(set(self.switches), {*range(-7, -2), *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.dips), {1, 2, *range(9, 25)})
		self.assertEqual(set(self.lamps), set(range(1, 97)))
		self.assertEqual(set(self.coils), {*range(1, 26), *range(45, 49), *range(51, 61)})
		availability = lambda devices, n: (devices[n]["kind"], devices[n]["availability"])
		for n in range(1, 49):
			expected = ("virtual", "used") if n in {34, 35} else ("switch", "used")
			self.assertEqual(availability(self.switches, n), expected, n)
		for n in range(49, 65):
			self.assertEqual(availability(self.switches, n), ("switch", "unused"), n)
			self.assertEqual(self.switches[n]["spatial"]["reason"], "unused")
		for n in range(81, 89):
			self.assertEqual(availability(self.switches, n), ("virtual", "used" if n in {82, 84} else "unused"), n)
		for n in range(-7, -3):
			self.assertEqual(availability(self.switches, n), ("switch", "used"), n)
			self.assertEqual(self.switches[n]["roles"], [curator.SERVICE_ROLES[n]])
		self.assertEqual(availability(self.switches, -3), ("virtual", "optional"))
		for n in [1, 2]:
			self.assertEqual(availability(self.dips, n), ("dip_switch", "used"))
		for n in range(9, 25):
			self.assertEqual(availability(self.dips, n), ("virtual", "optional"))
			self.assertIn("DS1,DS2", self.dips[n]["physical"]["notes"])
		for n in range(1, 65):
			self.assertEqual(availability(self.lamps, n), ("lamp", "used"), n)
		for n in range(65, 97):
			self.assertEqual(availability(self.lamps, n), ("lamp", "unused"), n)
		for n in range(1, 23):
			self.assertEqual(availability(self.coils, n), ("coil", "used"), n)
		for n in [23, 24, *range(51, 61)]:
			self.assertEqual(availability(self.coils, n), ("virtual", "unused"), n)
		self.assertEqual(availability(self.coils, 25), ("relay", "used"))
		for n in range(45, 49):
			self.assertEqual(availability(self.coils, n), ("virtual", "used"), n)

	def test_switch_wiring_and_names_follow_the_booklet_tables(self):
		columns = {int(r[0]): r for r in table_after("switch-matrix.md", "## Figure 5 column headers (column number, wire colour, 2J2 pin)")}
		rows = {int(r[0]): r for r in table_after("switch-matrix.md", "## Figure 5 row headers (row number, wire colour, 2J3 pin)")}
		self.assertEqual((len(columns), len(rows)), (8, 8))
		for n in range(1, 65):
			if n in {34, 35}:
				self.assertNotIn("wiring", self.switches[n])
				continue
			col, row = divmod(n - 1, 8)
			wiring = self.switches[n]["wiring"]
			self.assertEqual((wiring["drive_wire"], wiring["drive_connection"]), (columns[col + 1][1], columns[col + 1][2]), n)
			self.assertEqual((wiring["return_wire"], wiring["return_connection"]), (rows[row + 1][1], rows[row + 1][2]), n)
		chart = table_after("switch-matrix.md", "## Figure 3 switch chart (as printed)")
		self.assertEqual(len(chart), 48)
		for number, function in chart:
			expected = re.sub(r" \([0-9,/]+\)$", "", function)
			label = self.switches[int(number.lstrip("*"))]["label"]
			self.assertTrue(label == expected or label.startswith(expected + " ("), (number, label))

	def test_lamp_wiring_and_names_follow_figure_1(self):
		columns = {int(r[0]): r for r in table_after("lamp-matrix.md", "## Column headers (as printed: column number, wire colour, 2J5 pin)")}
		rows = {int(r[0]): r for r in table_after("lamp-matrix.md", "## Row headers (as printed; the wire colour is printed `RED-` / colour on two lines)")}
		for n in range(1, 65):
			col, row = divmod(n - 1, 8)
			wiring = self.lamps[n]["wiring"]
			self.assertEqual((wiring["drive_wire"], wiring["drive_connection"]), (columns[col + 1][1], columns[col + 1][2]), n)
			self.assertEqual((wiring["return_wire"], wiring["return_connection"]), (rows[row + 1][1], rows[row + 1][2]), n)
		self.assertEqual(self.lamps[57]["label"], "Bonus 4")
		self.assertEqual(self.lamps[11]["label"], "BARRACORA RR")
		for n in range(1, 7):
			self.assertEqual((self.lamps[n]["roles"], self.lamps[n]["physical"]["location"]), (["cabinet.backglass"], "backbox insert board"), n)
			self.assertEqual(self.lamps[n]["physical"]["quantity"], 2 if n == 1 else 1)
			self.assertEqual(self.lamps[n]["spatial"]["reason"], "cabinet_or_service")
		for n in range(7, 65):
			self.assertEqual(self.lamps[n]["physical"]["location"], "playfield", n)
			self.assertNotIn("quantity", self.lamps[n]["physical"])
		self.assertIn("REN-GRN", self.lamps[5]["physical"]["notes"])

	def test_solenoid_wiring_follows_table_4(self):
		printed = {}
		for number, function, wire, connections, transistor, part in table_after("solenoid-connections.md", "## Table 4. Solenoid Connections (all rows, printed order)"):
			if number == "(blank)" or function == "Top Eject Hole":
				continue
			printed[int(number.lstrip("*"))] = (function, wire, connections, transistor, part)
		self.assertEqual(set(printed), set(range(1, 23)))
		for n, (function, wire, connections, transistor, part) in printed.items():
			coil = self.coils[n]
			self.assertTrue(coil["label"] == function or coil["label"].startswith(function + " ("), n)
			self.assertEqual((coil["wiring"]["drive_wire"], coil["wiring"]["driver_transistor"], coil["physical"]["part_number"]), (wire, transistor, part), n)
			self.assertEqual(coil["wiring"]["drive_connection"], "2P11-7, 8P3-3" if n == 3 else connections, n)
		self.assertIn("8P3-3", self.coils[3]["physical"]["notes"])
		self.assertIn("Top Eject Hole", self.coils[1]["physical"]["notes"])
		for n in [15, 16]:
			self.assertEqual((self.coils[n]["roles"], self.coils[n]["spatial"]["reason"]), (["cabinet.bell" if n == 15 else "cabinet.coin-lockout"], "cabinet_or_service"))
		self.assertEqual((self.coils[25]["roles"], self.coils[25]["spatial"]["reason"]), (["cabinet.flipper-enable-relay"], "cabinet_or_service"))
		self.assertIn("Z1", self.coils[25]["physical"]["notes"])

	def test_service_selectors_pair_every_printed_solenoid_with_its_public_address(self):
		mapping = load_json(ROOT / curator.RUNTIME)["runtime"]["observations"]["physical_service_solenoid_to_public"]
		self.assertEqual({int(k): v for k, v in mapping.items()}, {n: n for n in range(1, 26)})

	def test_polarity_and_switch_types(self):
		for n, d in self.switches.items():
			if "normally_closed" in d:
				self.assertIs(d["normally_closed"], False, n)
		for n in [*range(-7, -3), *(a for a in range(1, 49) if a not in {34, 35})]:
			self.assertIs(self.switches[n]["normally_closed"], False, n)
		types = {n: d["physical"].get("switch_type") for n, d in self.switches.items() if 1 <= n <= 48 and n not in {34, 35}}
		self.assertEqual({n: t for n, t in types.items() if t}, {1: "tilt", 2: "tilt", 3: "button", 7: "tilt", 36: "tilt"})
		self.assertEqual({n: self.switches[n]["physical"]["switch_type"] for n in range(-7, -3)}, {-7: "button", -6: "other", -5: "button", -4: "button"})
		for n in range(41, 49):
			self.assertIn("Closed while the target is down", self.switches[n]["physical"]["notes"])

	def test_specials_relationships_mechanisms_and_displays(self):
		relationships = {(r["source"], r["destination"]) for r in self.game["relationships"]}
		expected = {(self.switches[s]["id"], self.coils[c]["id"]) for s, c in {20: 18, 21: 19, 22: 20, 29: 21, 30: 22}.items()}
		expected |= {(self.switches[82]["id"], self.switches[35]["id"]), (self.switches[84]["id"], self.switches[34]["id"])}
		self.assertEqual(relationships, expected)
		mechanisms = {m["id"]: m for m in self.game["mechanisms"]}
		self.assertEqual(len(mechanisms), 14)
		actuators = [a for m in mechanisms.values() for a in m["actuators"]]
		self.assertEqual(len(actuators), len(set(actuators)))
		for m in mechanisms.values():
			self.assertTrue(set(m["actuators"]) | set(m["sensors"]) <= self.ids, m["id"])
		self.assertEqual(mechanisms["mech.upper-eject-hole-gate"]["actuators"], [self.coils[17]["id"]])
		self.assertEqual(set(mechanisms["mech.b-a-rr-drop-target-bank"]["actuators"]), {self.coils[n]["id"] for n in (1, 2, 3, 9)})
		self.assertEqual(set(mechanisms["mech.a-c-o-r-a-drop-target-bank"]["actuators"]), {self.coils[n]["id"] for n in (4, 5, 6, 7, 8, 10)})
		self.assertEqual(set(mechanisms["mech.ball-ramp-and-outhole"]["sensors"]), {self.switches[n]["id"] for n in (12, 13, 14, 15, 16)})
		self.assertEqual([(d["controller_index"], d["segment_start"], d["width"]) for d in self.game["displays"]],
			[(2, 1, 7), (3, 9, 7), (0, 21, 7), (1, 29, 7), (4, 0, 1), (5, 8, 1), (6, 20, 1), (7, 28, 1)])
		self.assertEqual(self.game["conflicts"], [])

	def test_sources_excerpts_and_schema(self):
		curator.verify_files()
		self.assertEqual(validate_against_schema(self.game, ROOT / "schemas/machine.schema.json", "game"), [])
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual(validate_against_schema(load_json(ROOT / curator.RUNTIME), ROOT / "schemas/evidence.schema.json", "runtime"), [])
		sources = {s["id"]: s for s in self.game["sources"]}
		for identifier, revision in [(curator.MANUAL, "16P-510-103"), (curator.DRAWINGS, "game 510 drawing set"), (curator.PARTS, "16P-510-110 October 1981")]:
			self.assertEqual((sources[identifier]["kind"], sources[identifier]["revision"]), ("manual", revision))
			self.assertIn("web.archive.org", sources[identifier]["locator"])
		excerpts = [e for s in sources.values() for e in s.get("excerpts", [])]
		self.assertEqual({Path(e["path"]).name for e in excerpts}, set(curator.EXCERPTS))
		for e in excerpts:
			self.assertEqual(e["method"], "manual")
			self.assertTrue(e["transcribed_by"].startswith("curator; "))
			self.assertEqual(e["reviewed"], Path(e["path"]).name not in curator.UNREVIEWED)
		self.assertIs(sources[curator.SCRIPT]["known_working"], True)
		self.assertIs(sources[curator.OLD_SCRIPT]["known_working"], False)
		self.assertIs(sources[curator.EMBEDDED]["known_working"], False)
		self.assertIs(sources[curator.TABLE_SCRIPT]["known_working"], False)
		for identifier in [curator.SCRIPT, curator.OLD_SCRIPT]:
			self.assertTrue(sources[identifier]["uri"].startswith(f"https://github.com/sverrewl/vpxtable_scripts/blob/{curator.SCRIPT_REVISION}/Barracora%20%28Williams%201981%29"))
		self.assertEqual(sources[curator.RUN]["sha256"], curator.RUNTIME_SHA)
		self.assertEqual([identifier for identifier, source in sources.items() if not source.get("acquired_at")], [])

	def test_author_ready_and_every_playfield_device_has_one_validated_placement(self):
		self.assertEqual((self.game["coverage"]["status"], self.game["coverage"]["missing"]), ("author_ready", []))
		self.assertEqual(set(self.game["coverage"]["dimensions"].values()), {"validated"})
		placed = {d["id"]: d["spatial"]["placements"] for key in ("inputs", "outputs") for d in self.game[key] if "placements" in d["spatial"]}
		playfield = {self.switches[n]["id"] for n in range(9, 49) if n not in {34, 35}} | {self.lamps[n]["id"] for n in range(7, 65)}
		playfield |= {self.coils[n]["id"] for n in [*range(1, 15), *range(17, 23)]}
		self.assertEqual(set(placed), playfield)
		self.assertEqual({len(items) for items in placed.values()}, {1})
		for identifier, (placement,) in placed.items():
			self.assertEqual(placement["provenance"]["status"], "validated", identifier)
			self.assertIn(curator.TABLE, placement["provenance"]["source_refs"], identifier)
			self.assertGreater(len(placement["provenance"]["source_refs"]), 1, identifier)
		broken = copy.deepcopy(self.game)
		next(d for d in broken["outputs"] if d["id"] == self.lamps[7]["id"])["spatial"]["placements"] = []
		self.assertTrue(validate_machine(broken, ROOT))

	def test_every_address_has_its_own_place(self):
		"""No address may sit on the part of another one, whatever kind of device either is."""
		for kind, places in PLACES.items():
			found = {n: (p[0]["x"], p[0]["y"]) for n, d in getattr(self, kind).items() if (p := d["spatial"].get("placements"))}
			self.assertEqual({n: (round(x, 3), round(y, 3)) for n, (x, y) in found.items()}, places, kind)
		self.assertEqual({kind: len(places) for kind, places in PLACES.items()}, {"switches": 38, "lamps": 58, "coils": 20})
		# Only devices of one assembly share a place.
		shared: dict[tuple[float, float], set[tuple[str, int]]] = {}
		for kind, places in PLACES.items():
			for n, place in places.items():
				shared.setdefault(place, set()).add((kind, n))
		together = [{("switches", 40 + n), ("coils", n)} for n in range(1, 9)] + [{("switches", s), ("coils", c)} for c, s in curator.SPECIAL_SWITCHES.items()]
		together += [{("switches", 10), ("coils", 13)}, {("switches", 11), ("coils", 14)}, {("switches", 12), ("coils", 11)}]
		self.assertEqual(sorted(sorted(group) for group in shared.values() if len(group) > 1), sorted(sorted(group) for group in together))

	def test_each_address_sits_on_the_part_its_chart_names(self):
		register_seed = load_json(ROOT / spatial.GAME.register)
		for kind, parts in PARTS.items():
			for n, part in parts.items():
				self.assertEqual(register_seed["positions"][spatial.GAME.plan[{"lamps": "lamp", "switches": "switch"}[kind], n]]["read"], part, (kind, n))
		at = lambda device: (device["spatial"]["placements"][0]["x"], device["spatial"]["placements"][0]["y"])
		by = lambda axis, devices, numbers: sorted(numbers, key=lambda n: at(devices[n])[axis])
		# Both banks run from the rear to the front as the plastics print them, and each reset coil stands at its target.
		self.assertEqual((by(1, self.switches, range(41, 44)), by(1, self.switches, range(44, 49))), ([43, 42, 41], [44, 45, 46, 47, 48]))
		self.assertEqual([at(self.coils[n]) for n in range(1, 9)], [at(self.switches[40 + n]) for n in range(1, 9)])
		# The letters run from the rear to the front, the ladders away from their targets, and the bonus row from left to right.
		self.assertEqual(by(1, self.lamps, range(9, 17)), list(range(9, 17)))
		self.assertEqual((by(1, self.lamps, range(36, 41)), by(1, self.lamps, range(41, 46))), ([40, 39, 38, 37, 36], [45, 44, 43, 42, 41]))
		for row in (range(54, 63), range(46, 50), range(50, 54), range(17, 20), range(20, 23), (63, 64)):
			self.assertEqual(by(0, self.lamps, row), list(row))
		# Balls rest from the drain end to the thrower.
		self.assertEqual(by(0, self.switches, (12, 13, 14, 15, 16)), [12, 13, 14, 15, 16])
		self.assertEqual(by(0, self.switches, (23, 31, 32, 24)), [23, 31, 32, 24])
		self.assertEqual(by(0, self.switches, (17, 18, 19)), [17, 18, 19])

	def test_a_figure_check_uses_the_leader_of_its_own_number(self):
		positions = load_json(ROOT / spatial.GAME.register)["positions"]
		numbers: dict[str, set[int]] = {}
		for (group, n), name in spatial.GAME.plan.items():
			if group == "switch":
				numbers.setdefault(name, set()).add(n)
		used = {}
		for name, item in positions.items():
			for check in item["checks"]:
				if check.get("read", "").startswith("leader "):
					self.assertEqual(check["page"], "figure-3", name)
					used[int(check["read"].split()[1])] = numbers[name]
		self.assertEqual(used, {n: {n} for n in (13, 14, 15, 26, 36, 37, 38, 39, 40, 44, 45, 46, 47, 48)})

	def test_writing_manifests_refuses_a_changed_folder_before_touching_it(self):
		with tempfile.TemporaryDirectory() as temporary:
			folder = Path(temporary)
			(folder / "photo.jpg").write_bytes(b"changed")
			(folder / "manifest.json").write_bytes(b"pinned")
			with patch.object(curator, "manifest_targets", return_value=[("ROOT", Path("."), "f" * 64)]), patch.object(curator, "configured_root", return_value=folder):
				with self.assertRaisesRegex(RuntimeError, "nothing was written"):
					curator.write_manifests()
			self.assertEqual((folder / "manifest.json").read_bytes(), b"pinned")

	def test_every_projection_is_disclosed(self):
		"""A placement is either the part itself or says what stands for it, in the report and on the device."""
		direct = {("switch", n) for n in (16, 17, 18, 19, 23, 24, 31, 32, 36)}
		data = load_json(ROOT / curator.REPORT)
		disclosed = {p["placement_id"]: p["projection"] for p in data["projections"]}
		self.assertEqual({p["placement_id"] for p in data["placements"]} - set(disclosed), {f"placement.{group}-{n}" for group, n in direct})
		devices = spatial.placements.devices_by_key(self.game)
		for row in data["placements"]:
			notes = devices[row["group"], row["address"]].get("physical", {}).get("notes", "")
			self.assertEqual(f"Position: {disclosed.get(row['placement_id'])}." in notes, row["placement_id"] in disclosed, row["placement_id"])
			if row["group"] == "lamp":
				# No lamp takes its coordinate from a table light, which shows no bulb.
				self.assertEqual(row["basis"], "measured in the photo register")
		self.assertIn("above the board under the apron", disclosed["placement.solenoid-11"])

	def test_a_recorded_coordinate_beyond_the_limit_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["sw41p"].update(moved["objects"]["sw43p"])
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "sw41p"):
				spatial.placements.positions(spatial.GAME, ROOT)

	def test_a_contradicted_or_unenclosed_position_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		moved = copy.deepcopy(seed)
		moved["pages"]["bare-board-right"]["reads"]["front opening drain end centre"]["pixel"][0] += 120
		with self.assertRaisesRegex(ValueError, "outhole: its checks"):
			register.evaluate(moved, objects)
		self.assertTrue(all(p["enclosed"] for p in register.evaluate(seed, objects)["positions"].values()))
		# Without the holes in the wood that the apron covers, no board encloses the outhole and the report refuses the record.
		bare = copy.deepcopy(seed)
		frame = bare["pages"]["table-playfield"]
		for page in ("bare-board-left", "bare-board-right"):
			bare["pages"][page]["controls"] = [c for c in bare["pages"][page]["controls"] if frame["reads"][c["read"]]["pixel"][1] / frame["image"]["height"] < 0.9]
		with patch.object(spatial.placements, "read_seeds", return_value=(geometry, bare)):
			self.assertEqual(spatial.placements.positions(spatial.GAME, ROOT)["positions"]["outhole"]["status"], "observed")
			with self.assertRaisesRegex(RuntimeError, "placement.solenoid-11"):
				spatial.placements.report(spatial.GAME, self.game, ROOT)

	def test_every_position_is_checked_on_another_picture(self):
		seed = load_json(ROOT / spatial.GAME.register)
		self.assertEqual([key for key, page in seed["pages"].items() if page.get("frame") == "table"], ["table-playfield"])
		for name, item in seed["positions"].items():
			own = seed["pages"][item["page"]]["image"]["sha256"]
			self.assertTrue([c for c in item["checks"] if "page" in c and seed["pages"][c["page"]]["image"]["sha256"] != own], name)

	def _fixture(self, destination: Path) -> None:
		files = [*curator.expected_artifacts(), curator.RUNTIME, curator.READINGS, *spatial.SEEDS]
		files += [Path("evidence/excerpts") / curator.MACHINE_ID / n for n in curator.EXCERPTS]
		files += [Path(r["scenario_path"]) for r in load_json(ROOT / curator.RUNTIME)["runtime"]["raw_runs"]]
		for rel in files:
			(destination / rel).parent.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(ROOT / rel, destination / rel)

	def test_determinism_and_local_guards(self):
		curator.check()
		self.assertEqual((ROOT / curator.SEED).read_bytes(), (ROOT / curator.DEFINITION).read_bytes())
		with tempdir() as t, patch.dict(os.environ, {}, clear=True):
			root = Path(t)
			self._fixture(root)
			before = curator.expected_artifacts(root)
			curator.regenerate(root)
			curator.regenerate(root)
			curator.check(root)
			self.assertEqual(before, curator.expected_artifacts(root))
			for rel in [curator.DEFINITION, curator.SEED, curator.KNOWLEDGE, curator.REPORT, curator.REPORT_MD]:
				original = (root / rel).read_bytes()
				(root / rel).write_bytes(original + b"drift")
				with self.assertRaisesRegex(RuntimeError, "drift"):
					curator.check(root)
				(root / rel).write_bytes(original)
			original = (root / curator.DEFINITION).read_bytes()
			(root / curator.DEFINITION).write_bytes(original + b"drift")
			with self.assertRaisesRegex(RuntimeError, "refusing to overwrite a changed author-ready definition"):
				curator.regenerate(root)
			self.assertEqual((root / curator.DEFINITION).read_bytes(), original + b"drift")
			(root / curator.DEFINITION).write_bytes(original)
			guarded = [curator.RUNTIME, curator.READINGS, *spatial.SEEDS]
			guarded += [Path("evidence/excerpts") / curator.MACHINE_ID / n for n in curator.EXCERPTS]
			guarded += [Path(r["scenario_path"]) for r in load_json(ROOT / curator.RUNTIME)["runtime"]["raw_runs"]]
			for rel in guarded:
				original = (root / rel).read_bytes()
				(root / rel).write_bytes(original + b"changed")
				with self.assertRaises(RuntimeError, msg=str(rel)):
					curator.check(root)
				(root / rel).write_bytes(original)
			for directory in ("partial", "stubs"):
				stale = root / "machines" / directory / "williams/barracora-1981.json"
				stale.parent.mkdir(parents=True)
				stale.write_text("{}")
				for action in (curator.check, curator.regenerate):
					with self.assertRaisesRegex(RuntimeError, f"stale {directory} copy"):
						action(root)
				stale.unlink()

	def test_missing_local_evidence_is_refused(self):
		with tempdir() as t:
			root = Path(t)
			self._fixture(root)
			(root / curator.RUNTIME).unlink()
			with self.assertRaisesRegex(RuntimeError, "runtime evidence absent"):
				curator.check(root)

	def test_configured_but_missing_external_root_fails(self):
		for name in ROOT_VARIABLES:
			with self.subTest(root=name), patch.dict(os.environ, {name: ""}, clear=True):
				with self.assertRaisesRegex(RuntimeError, "configured evidence root unavailable"):
					curator.verify_external()

	def test_unconfigured_external_roots_are_skipped(self):
		with patch.dict(os.environ, {}, clear=True):
			curator.verify_external()

	def test_external_guards_reject_changed_or_missing_files(self):
		for variable, names in [("PINMAME_SOURCE_ROOT", list(curator.SOURCE_FILES)), ("PINMAME_VPX_SCRIPTS_ROOT", [n for n, _ in curator.SCRIPT_FILES.values()])]:
			with self.subTest(variable=variable), tempdir() as t:
				for name in names:
					path = Path(t) / name
					path.parent.mkdir(parents=True, exist_ok=True)
					path.write_bytes(b"wrong artifact")
				with patch.dict(os.environ, {variable: t}, clear=True):
					with self.assertRaisesRegex(RuntimeError, "absent or changed"):
						curator.verify_external()
		for variable, message in [("PINMAME_MANUALS_ROOT", "retained document absent"), ("PINMAME_ROM_LIBRARY_ROOT", "ROM archive absent"),
				("PINMAME_REVIEW_ARTIFACTS_ROOT", "harness directory manifest absent"), ("PINMAME_VPX_SOURCES_ROOT", "Dids666 table absent")]:
			with self.subTest(variable=variable), tempdir() as t, patch.dict(os.environ, {variable: t}, clear=True):
				with self.assertRaisesRegex(RuntimeError, message):
					curator.verify_external()


@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained runtime root not configured")
class BarracoraRetainedEvidenceTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.review = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		cls.runs = {name: load_json(cls.review / runtime_evidence.HARNESS / f"{name}.json") for name in runtime_evidence.SCENARIOS}

	def test_exact_retained_evidence(self):
		curator.verify_external()
		runtime_evidence.check(self.review, ROOT)

	def _loader(self, mutate):
		runs = copy.deepcopy(self.runs)
		mutate(runs)
		return lambda name: runs[name]

	def test_substituted_display_frame_is_refused(self):
		pin = load_json(ROOT / curator.READINGS)["frames"][0]

		def mutate(runs):
			display = next(d for d in runs[pin["run"]]["snapshots"][pin["snapshot"]]["displays"] if d["index"] == pin["display_index"])
			display["segments"] = [v ^ 0x01 for v in display["segments"]]

		with self.assertRaisesRegex(RuntimeError, "raw frame differs"):
			runtime_evidence.build(self.review, ROOT, self._loader(mutate))

	def test_reordered_scenario_step_is_refused(self):
		def mutate(runs):
			runs["play"]["steps"][0]["label"] = "another action"

		with self.assertRaisesRegex(RuntimeError, "differs from its scenario action"):
			runtime_evidence.build(self.review, ROOT, self._loader(mutate))


if __name__ == "__main__":
	unittest.main()

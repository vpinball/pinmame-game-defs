from __future__ import annotations

import copy
import math
import os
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
import blackout_runtime_evidence as runtime_evidence  # noqa: E402
import blackout_spatial as spatial  # noqa: E402
import curate_blackout as curator  # noqa: E402
import playfield_register as register  # noqa: E402

EXCERPTS = ROOT / "evidence/excerpts" / curator.MACHINE_ID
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


def headers(name: str, prefix: str) -> list[str]:
	"""Wire colours of a `Column headers ...:` or `Row headers ...:` line, in printed order."""
	line = next(l for l in (EXCERPTS / name).read_text(encoding="utf-8").splitlines() if l.startswith(prefix))
	return [item.strip().split(" ", 1)[1] for item in line.split(":", 1)[1].rstrip(".").split(",")]


def matrix_cells(name: str, heading: str) -> dict[int, str]:
	cells = {}
	for row in table_after(name, heading):
		for cell in row[1:]:
			number, label = cell.split(" ", 1)
			cells[int(number)] = label
	return cells


# Where every placed address belongs, read against the chart and location drawing of the booklet and the photographs.
PLACES = {
	"switches": {
		9: (0.563, 0.944), 10: (0.057, 0.736), 11: (0.086, 0.528), 12: (0.095, 0.499), 13: (0.103, 0.47), 14: (0.113, 0.44),
		15: (0.121, 0.412), 18: (0.076, 0.342), 19: (0.169, 0.281), 20: (0.148, 0.186), 21: (0.526, 0.246), 22: (0.312, 0.244),
		23: (0.412, 0.334), 25: (0.355, 0.406), 26: (0.415, 0.41), 27: (0.475, 0.415), 28: (0.42, 0.409), 29: (0.27, 0.142),
		30: (0.376, 0.142), 31: (0.484, 0.142), 32: (0.86, 0.853), 33: (0.668, 0.089), 34: (0.716, 0.107), 35: (0.763, 0.125),
		36: (0.719, 0.107), 37: (0.813, 0.111), 38: (0.775, 0.34), 39: (0.788, 0.384), 40: (0.818, 0.508), 41: (0.853, 0.735),
		42: (0.786, 0.712), 43: (0.699, 0.708), 44: (0.208, 0.708), 45: (0.124, 0.712),
	},
	"lamps": {
		1: (0.454, 0.86), 2: (0.454, 0.588), 3: (0.532, 0.6), 4: (0.577, 0.632), 5: (0.574, 0.67), 6: (0.525, 0.701),
		7: (0.454, 0.712), 8: (0.377, 0.7), 9: (0.329, 0.667), 10: (0.331, 0.631), 12: (0.378, 0.599), 13: (0.359, 0.79),
		14: (0.454, 0.761), 15: (0.549, 0.789), 16: (0.454, 0.817), 17: (0.217, 0.589), 18: (0.226, 0.559), 19: (0.235, 0.53),
		20: (0.244, 0.5), 21: (0.253, 0.469), 22: (0.36, 0.468), 23: (0.422, 0.473), 24: (0.483, 0.478), 25: (0.526, 0.246),
		26: (0.312, 0.244), 27: (0.412, 0.334), 28: (0.27, 0.084), 29: (0.377, 0.084), 30: (0.483, 0.084), 31: (0.126, 0.66),
		32: (0.786, 0.659), 33: (0.078, 0.268), 34: (0.062, 0.233), 35: (0.063, 0.197), 36: (0.064, 0.161), 37: (0.752, 0.469),
		38: (0.631, 0.167), 39: (0.675, 0.186), 40: (0.717, 0.203), 41: (0.843, 0.151), 42: (0.873, 0.334), 43: (0.61, 0.387),
		44: (0.643, 0.405), 45: (0.675, 0.424), 46: (0.711, 0.444), 47: (0.058, 0.684), 48: (0.858, 0.684), 49: (0.454, 0.65),
		56: (0.097, 0.866),
	},
	"coils": {
		1: (0.563, 0.944), 4: (0.42, 0.409), 5: (0.719, 0.107), 6: (0.818, 0.508), 17: (0.312, 0.244), 18: (0.526, 0.246),
		19: (0.412, 0.334), 20: (0.208, 0.708), 21: (0.699, 0.708),
	},
}
# The insert that each lamp of the printed matrix lights, under the name an independent reader gave it on the playfield picture.
INSERTS = {1: "FIRE-AGAIN", **{n: f"white-bonus-{n - 1}" for n in range(2, 11)}, 12: "white-bonus-10", 49: "white-bonus-20", 13: "green-2X", 14: "green-3X", 15: "green-4X", 16: "green-5X",
	17: "green-arrow-5-left-mid", 18: "green-arrow-4-left-mid", 19: "green-arrow-3-left-mid", 20: "green-arrow-2-left-mid", 21: "green-arrow-1-left-mid",
	22: "red-dim-disc-mid-left", 23: "red-dim-disc-mid-centre", 24: "red-dim-disc-mid-right", 25: "bumper-upper-right", 26: "bumper-upper-left", 27: "bumper-lower",
	28: "green-1-top-lane", 29: "green-2-top-lane", 30: "green-3-top-lane", 31: "white-disc-below-left-3000", 32: "white-disc-below-right-3000",
	33: "left-column-5000-orange", 34: "left-column-10000-orange", 35: "left-column-15000-orange", 36: "left-column-2000-orange", 37: "orange-EXTRA-BALL",
	39: "orange-wedge-right-1", 40: "orange-wedge-right-2", 41: "red-wedge-upper-right-near-1000", 42: "red-wedge-right-lane-1000", 43: "green-5000-diagonal-1",
	44: "brown-5000-diagonal-2", 45: "red-5000-diagonal-3", 46: "blue-BLACKOUT", 47: "red-S-special-left", 48: "red-S-special-right"}


class BlackoutCurationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.game = curator.build()
		by_group = lambda group, key: {d["binding"]["device"]: d for d in cls.game[key] if d["binding"]["group"] == group}
		cls.switches = by_group("pinmame.input.switch", "inputs")
		cls.dips = by_group("pinmame.input.dip", "inputs")
		cls.coils = by_group("pinmame.output.solenoid", "outputs")
		cls.lamps = by_group("pinmame.output.lamp", "outputs")
		cls.ids = {d["id"] for key in ["inputs", "outputs"] for d in cls.game[key]}

	def test_identity_six_drivers_and_catalog_claim(self):
		identity = {k: v for k, v in self.game["machine"].items() if k != "playfield"}
		self.assertEqual(identity, {"id": "williams.blackout.1980", "name": "Blackout", "manufacturer": "Williams", "year": 1980,
			"model_number": "495", "kind": "physical_pinball", "ipdb_id": 317, "opdb_id": "GRwYo-MQoPw"})
		drivers = {d["id"]: d for d in self.game["drivers"]}
		self.assertEqual(set(drivers), {"blkou_l1", "blkou_l1ff", "blkou_f1", "blkou_f1ff", "blkou_t1", "blkou_t1ff"})
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in drivers.values()))
		self.assertNotIn("clone_of", drivers["blkou_l1"])
		self.assertTrue(all(d["clone_of"] == "blkou_l1" for k, d in drivers.items() if k != "blkou_l1"))
		self.assertEqual(self.game["controller"], {"platform": "pinmame.system-6", "hardware_generation": "0x20000", "inversion_applied_by_emulator": True})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claims = [m for m in catalog["machines"] if m["id"] == curator.MACHINE_ID]
		self.assertEqual(len(claims), 1)
		self.assertEqual(claims[0]["definition"], curator.DEFINITION.as_posix())
		self.assertEqual(claims[0]["missing"], [])
		self.assertEqual(claims[0]["completion_score"], 100)
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID}, set(drivers))
		# blkou_hf.zip in a ROM library is a copy of blkou_l1, not a pinned driver.
		self.assertEqual([d for d in catalog["drivers"] if d["id"] == "blkou_hf"], [])
		for directory in ["partial", "stubs"]:
			self.assertEqual(list((ROOT / "machines" / directory).glob("**/blackout*")), [])

	def test_every_legal_address_has_a_disposition(self):
		self.assertEqual(set(self.switches), {*range(-7, -2), *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.dips), {1, 2, *range(9, 25)})
		self.assertEqual(set(self.lamps), set(range(1, 65)))
		self.assertEqual(set(self.coils), {*range(1, 24), *range(45, 49)})
		availability = lambda devices, n: (devices[n]["kind"], devices[n]["availability"])
		for n in range(-7, -2):
			self.assertEqual(availability(self.switches, n), ("switch", "used"), n)
		unused = {16, 17, 24, *range(47, 65)}
		for n in range(1, 65):
			expected = ("virtual", "used") if n == 46 else ("switch", "unused" if n in unused else "used")
			self.assertEqual(availability(self.switches, n), expected, n)
			if n in unused:
				self.assertEqual(self.switches[n]["spatial"]["reason"], "unused")
		for n in range(81, 89):
			self.assertEqual(availability(self.switches, n), ("virtual", "used" if n in {82, 84} else "unused"), n)
		self.assertEqual((self.switches[82]["roles"], self.switches[84]["roles"]), (["flipper.lower.right.button"], ["flipper.lower.left.button"]))
		used_dips = {1, 2, 17, 18, 19}
		for n in self.dips:
			self.assertEqual(availability(self.dips, n), ("dip_switch", "used" if n in used_dips else "unused"), n)
		for n in range(1, 65):
			self.assertEqual(availability(self.lamps, n), ("lamp", "unused" if n == 11 else "used"), n)
		kinds = {n: availability(self.coils, n) for n in self.coils}
		self.assertEqual({n for n, k in kinds.items() if k == ("coil", "unused")}, {2, 3, 7, 8, 22})
		self.assertEqual({n for n, k in kinds.items() if k == ("coil", "used")}, {1, 4, 5, 6, 14, 16, 17, 18, 19, 20, 21})
		self.assertEqual({n for n, k in kinds.items() if k == ("control_signal", "used")}, set(range(9, 14)))
		self.assertEqual({n for n, k in kinds.items() if k == ("relay", "used")}, {15, 23})
		self.assertEqual({n for n, k in kinds.items() if k == ("virtual", "used")}, set(range(45, 49)))

	def test_switch_wiring_and_names_follow_figure_5(self):
		columns = headers("switch-matrix.md", "Column headers")
		rows = headers("switch-matrix.md", "Row headers")
		column_pins = {int(r[3].split()[1]): int(r[1]) for r in table_after("switch-matrix.md", "Columns, 2J2/2P2 to 8P1/8J1:") if r[3].startswith("COLUMN")}
		column_pins[1] = 9  # cabinet sheet: column 1 GRN-BRN from 2J2/2P2-9
		self.assertIn("Column 1: GRN-BRN from 2J2/2P2-9", (EXCERPTS / "switch-matrix.md").read_text(encoding="utf-8"))
		row_pins = {int(r[3].split()[1]): int(r[1]) for r in table_after("switch-matrix.md", "Rows, 2J3/2P3 to 8P1:")}
		self.assertEqual((len(column_pins), len(row_pins)), (6, 8))
		cells = matrix_cells("switch-matrix.md", "## Figure 5. Switch Matrix (booklet, printed page 11)")
		self.assertEqual(len(cells), 64)
		for n in range(1, 65):
			col, row = divmod(n - 1, 8)
			if n == 46:
				self.assertNotIn("wiring", self.switches[n])
				self.assertIn("8SW46", self.switches[n]["physical"]["notes"])
				continue
			wiring = self.switches[n]["wiring"]
			self.assertEqual((wiring["drive_wire"], wiring["return_wire"]), (columns[col], rows[row]), n)
			self.assertEqual(wiring["return_connection"], f"2J3-{row_pins[row + 1]}", n)
			if col + 1 in column_pins:
				self.assertEqual(wiring["drive_connection"], f"2J2-{column_pins[col + 1]}", n)
			printed = cells[n]
			label = self.switches[n]["label"]
			if printed == "NOT USED":
				self.assertEqual(self.switches[n]["availability"], "unused", n)
			elif n == 15:
				self.assertEqual(label, "Green Target #5 (Top)")
				self.assertIn("5 BANK #5 (TOP)", self.switches[n]["physical"]["notes"])
			else:
				self.assertEqual(label.upper().replace(" 10", ""), printed.replace(" 10", ""), n)
		self.assertIn("8SW39", self.switches[39]["physical"]["notes"])

	def test_lamp_wiring_and_names_follow_figure_6(self):
		columns = headers("lamp-matrix.md", "Column headers")
		rows = headers("lamp-matrix.md", "Row headers")
		column_pins = {int(r[3].split()[1]): int(r[1]) for r in table_after("lamp-wiring.md", "Columns, 2J5/2P5 to 8P2/8J2:")}
		row_pins = {int(r[3].split()[1]): int(r[1]) for r in table_after("lamp-wiring.md", "Rows, 2J7/2P7 to 8P2:")}
		self.assertEqual((len(column_pins), len(row_pins)), (7, 8))
		cells = matrix_cells("lamp-matrix.md", "Each cell prints its lamp number and name; all 64 cells, column by column:")
		self.assertEqual(len(cells), 64)
		for n in range(1, 65):
			col, row = divmod(n - 1, 8)
			wiring = self.lamps[n]["wiring"]
			self.assertEqual((wiring["drive_wire"], wiring["return_wire"]), (columns[col], rows[row]), n)
			self.assertEqual(wiring["return_connection"], f"2J7-{row_pins[row + 1]}", n)
			if col < 7:
				self.assertEqual(wiring["drive_connection"], f"2J5-{column_pins[col + 1]}", n)
			else:
				self.assertTrue(wiring["drive_connection"].startswith("9J1-7"), n)
		self.assertEqual(cells[11], "NOT USED")
		self.assertEqual(self.lamps[11]["spatial"]["reason"], "unused")
		self.assertEqual(self.lamps[23]["label"], "Center 3 Bank Arrow (Center)")
		self.assertEqual(self.lamps[24]["label"], "Center 3 Bank Arrow (Right)")
		insert = {(r[1].strip('"'), int(r[3].split(",")[0])) for r in table_after("insert-board.md", "Lamps, each through its own series diode to its row; the column is the vertical bus the lamp's line joins:")}
		self.assertEqual(len(insert), 14)
		for n in curator.BACKBOX_LAMPS:
			lamp = self.lamps[n]
			name, bulbs = curator.INSERT_BOARD[n]
			self.assertIn((name, bulbs), insert, n)
			self.assertEqual((lamp["roles"], lamp["physical"]["location"], lamp["physical"]["quantity"]), (["cabinet.backglass"], "backbox insert board", bulbs), n)
			self.assertEqual(lamp["spatial"]["reason"], "cabinet_or_service")
		self.assertEqual({n for n in curator.BACKBOX_LAMPS if self.lamps[n]["physical"]["quantity"] == 2}, {62, 63, 64})
		for n in [*range(1, 11), *range(12, 50), 56]:
			self.assertEqual((self.lamps[n]["physical"]["location"], self.lamps[n]["physical"]["quantity"]), ("playfield", 1), n)

	def test_solenoid_wiring_follows_table_3(self):
		printed = {}
		for number, function, wire, connections, transistor, part in table_after("solenoid-connections.md", "## Table 3. Solenoid Connections (booklet, printed page 9)"):
			if number == "*":
				continue
			printed[int(number.lstrip("*"))] = (function, wire, connections, transistor, part)
		self.assertEqual(set(printed), set(range(1, 23)))
		for n, (function, wire, connections, transistor, part) in printed.items():
			coil = self.coils[n]
			wiring = coil["wiring"]
			self.assertEqual((wiring["drive_wire"], wiring["drive_connection"], wiring["driver_transistor"]), (wire, connections, transistor), n)
			if function == "Not Used":
				self.assertEqual((coil["id"], coil["availability"]), (f"solenoid.not-used-{n}", "unused"), n)
			elif function == "Sound":
				self.assertEqual(coil["label"], f"Sound Line {n - 8}")
				self.assertNotIn("part_number", coil["physical"])
			else:
				self.assertEqual((coil["label"], coil["physical"]["part_number"]), (function, part), n)
		self.assertEqual((self.coils[14]["roles"], self.coils[16]["roles"], self.coils[15]["roles"]),
			(["cabinet.knocker"], ["cabinet.coin-lockout"], ["cabinet.general-illumination-relay"]))
		self.assertIn("6T1-19", self.coils[15]["physical"]["notes"])
		self.assertEqual((self.coils[23]["roles"], self.coils[23]["spatial"]["reason"]), (["cabinet.flipper-enable-relay"], "cabinet_or_service"))
		for n in range(45, 49):
			self.assertIn("8L25 RIGHT FLIPPER", self.coils[n]["physical"]["notes"])
		notes = (EXCERPTS / "solenoid-connections.md").read_text(encoding="utf-8")
		for n, (wire, pins, _) in curator.SPECIAL_WIRING.items():
			self.assertIn(f"{n} - {wire} - {pins}", notes)
			self.assertIn(f"{wire} {pins}", self.coils[n]["physical"]["notes"])

	def test_sound_dips_follow_the_sound_board_drawing(self):
		# DS1 position 2 reaches IC10 PB5 and position 1 reaches PB6; an ON switch grounds its line; wmssnd.c puts DIP 1/2 uninverted on PB5/PB6.
		text = (EXCERPTS / "sound-board.md").read_text(encoding="utf-8")
		self.assertIn("| 1 | PB5 | 2 | ON: speech enabled | OFF: speech inhibited | 0, speech enabled |", text)
		self.assertIn("| 2 | PB6 | 1 | ON: musical notes | OFF: synthesized sounds | 1, synthesized sounds |", text)
		self.assertIn("s67slocals.sndCmd = (data & 0x1f) | (core_getDip(0)<<5);", text)
		speech, select = self.dips[1], self.dips[2]
		self.assertEqual((speech["id"], speech["label"]), ("dip.sound-board-ds1-switch-2-speech", "Sound Board DS1 Switch 2 - Speech Enable"))
		self.assertEqual((select["id"], select["label"]), ("dip.sound-board-ds1-switch-1-sound-select", "Sound Board DS1 Switch 1 - Sound Select"))
		self.assertIn("PB5", speech["physical"]["notes"])
		self.assertIn("public 0 is ON, speech enabled and public 1 is OFF, speech inhibited", speech["physical"]["notes"])
		self.assertIn("PB6", select["physical"]["notes"])
		self.assertIn("public 0 is ON, musical notes and public 1 is OFF, synthesized sounds", select["physical"]["notes"])
		self.assertNotIn("by number", curator.KNOWLEDGE_TEXT)
		sources = {s["id"]: s for s in self.game["sources"]}
		crop = next(e for e in sources[curator.DRAWINGS]["excerpts"] if e["path"].endswith("/sound-board.md"))
		self.assertEqual(crop["image"], f"evidence/excerpts/{curator.MACHINE_ID}/sound-board-ds1.webp")
		self.assertTrue(crop["image_derivation"].startswith("Williams_1980_Blackout_Manual_with_paginated_schematics.pdf page 13, crop box"))

	def test_service_test_pairs_every_printed_solenoid_with_its_public_address(self):
		mapping = load_json(ROOT / curator.RUNTIME)["runtime"]["observations"]["physical_service_solenoid_to_public"]
		self.assertEqual({int(k): v for k, v in mapping.items()}, {n: n for n in range(1, 23)})

	def test_polarity_and_switch_types(self):
		for n, d in self.switches.items():
			if "normally_closed" in d:
				self.assertIs(d["normally_closed"], False, n)
		fitted = [n for n in range(1, 46) if n not in {16, 17, 24}]
		for n in [*range(-7, -2), *fitted]:
			self.assertIs(self.switches[n]["normally_closed"], False, n)
		types = {n: self.switches[n]["physical"].get("switch_type") for n in fitted}
		self.assertEqual({n: t for n, t in types.items() if t}, {1: "tilt", 2: "tilt", 3: "button", 7: "tilt", 8: "button", 32: "tilt"})
		for n in [25, 26, 27, 33, 34, 35]:
			self.assertIn("Closed while the target is down", self.switches[n]["physical"]["notes"])

	def test_specials_relationships_mechanisms_and_displays(self):
		relationships = {(r["source"], r["destination"]) for r in self.game["relationships"]}
		expected = {(self.switches[s]["id"], self.coils[c]["id"]) for c, s in curator.SPECIAL_SWITCHES.items()}
		expected.add((self.switches[82]["id"], self.switches[46]["id"]))
		self.assertEqual(relationships, expected)
		self.assertEqual(curator.SPECIAL_SWITCHES, {17: 22, 18: 21, 19: 23, 20: 44, 21: 43})
		mechanisms = {m["id"]: m for m in self.game["mechanisms"]}
		self.assertEqual(len(mechanisms), 13)
		for m in mechanisms.values():
			self.assertTrue(set(m["actuators"]) | set(m["sensors"]) <= self.ids, m["id"])
		self.assertEqual(mechanisms["mech.center-3-bank"]["actuators"], [self.coils[4]["id"]])
		self.assertEqual(set(mechanisms["mech.center-3-bank"]["sensors"]), {self.switches[n]["id"] for n in (25, 26, 27, 28)})
		self.assertEqual(set(mechanisms["mech.top-3-bank"]["sensors"]), {self.switches[n]["id"] for n in (33, 34, 35, 36)})
		self.assertEqual(mechanisms["mech.blackout-general-illumination"]["actuators"], [self.coils[15]["id"]])
		self.assertEqual([(d["controller_index"], d["segment_start"], d["width"]) for d in self.game["displays"]],
			[(0, 0, 6), (1, 8, 6), (2, 20, 6), (3, 28, 6), (4, 14, 2), (5, 6, 2)])
		self.assertEqual(self.game["conflicts"], [])

	def test_sources_excerpts_and_schema(self):
		curator.verify_files()
		self.assertEqual(validate_against_schema(self.game, ROOT / "schemas/machine.schema.json", "game"), [])
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual(validate_against_schema(load_json(ROOT / curator.RUNTIME), ROOT / "schemas/evidence.schema.json", "runtime"), [])
		sources = {s["id"]: s for s in self.game["sources"]}
		for identifier, revision in [(curator.MANUAL, "16P-495-103"), (curator.DRAWINGS, "16P-495-101")]:
			self.assertEqual((sources[identifier]["kind"], sources[identifier]["revision"]), ("manual", revision))
			self.assertIn("web.archive.org", sources[identifier]["locator"])
		excerpts = [e for s in sources.values() for e in s.get("excerpts", [])]
		self.assertEqual({Path(e["path"]).name for e in excerpts}, set(curator.EXCERPTS))
		for e in excerpts:
			self.assertEqual(e["method"], "manual")
			self.assertTrue(e["transcribed_by"].startswith("curator; "))
			self.assertIn(e["transcribed_by"], {"curator; native page images read visually", "curator; source text and data files read directly"})
			self.assertEqual(e["reviewed"], Path(e["path"]).name not in curator.UNREVIEWED)
		for identifier in [curator.SCRIPT, curator.MOD_SCRIPT]:
			self.assertIs(sources[identifier]["known_working"], True)
			self.assertTrue(sources[identifier]["uri"].startswith(f"https://github.com/sverrewl/vpxtable_scripts/blob/{curator.SCRIPT_REVISION}/Blackout%20%28Williams%201980%29"))
		self.assertIs(sources[curator.EMBEDDED]["known_working"], False)
		self.assertEqual(sources[curator.RUN]["sha256"], curator.RUNTIME_SHA)
		self.assertEqual([identifier for identifier, source in sources.items() if not source.get("acquired_at")], [])
		self.assertEqual(sources[curator.SOURCE]["acquired_at"], curator.REVISION_COMMITTED)
		self.assertEqual(sources[curator.SCRIPT]["acquired_at"], curator.SCRIPT_REVISION_COMMITTED)
		self.assertEqual(sources[curator.EMBEDDED]["acquired_at"], curator.EXTRACTED)
		self.assertEqual(sources[curator.RUN]["acquired_at"], curator.RUN_PERSISTED)

	def test_the_record_is_author_ready_and_complete(self):
		self.assertEqual(self.game["coverage"]["status"], "author_ready")
		self.assertEqual(self.game["coverage"]["missing"], [])
		self.assertEqual(set(self.game["coverage"]["dimensions"].values()), {"validated"})
		self.assertEqual(self.game["knowledge"]["status"], "complete")
		self.assertEqual(validate_machine(self.game, ROOT), [])

	def _placed(self) -> dict[str, dict]:
		return {d["id"]: d["spatial"]["placements"] for key in ("inputs", "outputs") for d in self.game[key] if "placements" in d["spatial"]}

	def test_every_playfield_device_has_one_validated_placement(self):
		placed = self._placed()
		playfield = {self.switches[n]["id"] for n in [*range(9, 16), *range(18, 24), *range(25, 46)]}
		playfield |= {self.lamps[n]["id"] for n in [*range(1, 11), *range(12, 50), 56]}
		playfield |= {self.coils[n]["id"] for n in [1, 4, 5, 6, *range(17, 22)]}
		self.assertEqual(set(placed), playfield)
		self.assertEqual({len(items) for items in placed.values()}, {1})
		for identifier, (placement,) in placed.items():
			self.assertEqual(placement["provenance"]["status"], "validated", identifier)
			self.assertIn(curator.TABLE, placement["provenance"]["source_refs"], identifier)
			self.assertGreater(len(placement["provenance"]["source_refs"]), 1, identifier)
		self.assertEqual(curator.spatial.GAME.table.source, self.game["machine"]["playfield"]["provenance"]["source_refs"][0])

	def test_positions_follow_the_booklet_and_the_layout(self):
		at = lambda device: (device["spatial"]["placements"][0]["x"], device["spatial"]["placements"][0]["y"])
		# Lamps 25-27 are the caps of the right, left and bottom bumper; the table draws 25 and 26 the other way round.
		for lamp, switch, coil in ((25, 21, 18), (26, 22, 17), (27, 23, 19)):
			self.assertEqual(at(self.lamps[lamp]), at(self.switches[switch]))
			self.assertEqual(at(self.coils[coil]), at(self.switches[switch]))
		self.assertLess(at(self.lamps[26])[0], at(self.lamps[25])[0])
		self.assertGreater(at(self.lamps[27])[1], at(self.lamps[25])[1])
		self.assertEqual(sorted(range(11, 16), key=lambda n: -at(self.switches[n])[1]), [11, 12, 13, 14, 15])
		self.assertEqual(sorted((29, 30, 31), key=lambda n: at(self.switches[n])[0]), [29, 30, 31])
		self.assertEqual([at(self.coils[n]) for n in (1, 6, 20, 21)], [at(self.switches[n]) for n in (9, 40, 44, 43)])
		self.assertGreater(at(self.switches[9])[1], at(self.lamps[1])[1])
		self.assertLess(at(self.lamps[56])[0], 0.15)
		self.assertGreater(at(self.switches[32])[0], 0.8)

	def test_each_address_sits_on_the_part_its_chart_names(self):
		"""Two addresses that trade places fail here, whichever pair it is."""
		at = lambda device: (device["spatial"]["placements"][0]["x"], device["spatial"]["placements"][0]["y"])
		lamp, switch = (lambda n: at(self.lamps[n])), (lambda n: at(self.switches[n]))
		by_x, by_y = (lambda points: sorted(points, key=lambda n: lamp(n)[0])), (lambda points: sorted(points, key=lambda n: lamp(n)[1]))
		page = load_json(ROOT / spatial.GAME.register)["pages"]["table-playfield"]
		seen = {name: (read["pixel"][0] / page["image"]["width"], read["pixel"][1] / page["image"]["height"]) for name, read in page["reads"].items()}
		placed = {n for n, device in self.lamps.items() if "placements" in device["spatial"]}
		# Lamp 38's insert is not among those reads and lamp 56 has none; the orders below and the layout test hold them.
		self.assertEqual(placed - set(INSERTS), {38, 56})
		for n, insert in INSERTS.items():
			self.assertLess(math.dist(lamp(n), seen[insert]), 0.012, f"lamp {n} is not at {insert}")
		# The bonus ring counts clockwise from 1,000 at the rear, with 20,000 in the middle.
		center = lamp(49)
		ring = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
		self.assertEqual(sorted(ring, key=lambda n: math.atan2(lamp(n)[0] - center[0], (center[1] - lamp(n)[1]) * 2.1) % (2 * math.pi - 0.01)), ring)
		# The multipliers form a cross: 3X behind, 5X in front, 2X left, 4X right. FIRE AGAIN is in front of them.
		self.assertEqual((by_y((13, 14, 15, 16))[0], by_y((13, 14, 15, 16))[-1], by_x((13, 14, 15, 16))[0], by_x((13, 14, 15, 16))[-1]), (14, 16, 13, 15))
		self.assertEqual(by_y((1, 16, 49))[-1], 1)
		# Green arrows 1-5 count from the bottom to the top, as their targets do; the 3-bank arrows run left to right.
		self.assertEqual(by_y(range(17, 22)), [21, 20, 19, 18, 17])
		self.assertEqual((by_x((22, 23, 24)), by_x((28, 29, 30)), by_x((38, 39, 40))), ([22, 23, 24], [28, 29, 30], [38, 39, 40]))
		for lane, rollover in ((28, 29), (29, 30), (30, 31), (31, 45), (32, 42), (47, 10), (48, 41)):
			self.assertEqual(min((10, 29, 30, 31, 41, 42, 45), key=lambda n: math.dist(lamp(lane), switch(n))), rollover, lane)
		# The loop climbs from 5,000 to 20,000; the eject hole's column runs from green 5,000 down to EXTRA BALL.
		self.assertEqual(by_y((33, 34, 35, 36)), [36, 35, 34, 33])
		self.assertEqual(by_y((37, 43, 44, 45, 46)), [43, 44, 45, 46, 37])
		for spinner_lamp, spinner in ((41, 37), (42, 39)):
			self.assertEqual(min((18, 37, 39), key=lambda n: math.dist(lamp(spinner_lamp), switch(n))), spinner)
		# Drop targets left to right, and each series contact and reset at its own bank.
		for bank in ((25, 26, 27), (33, 34, 35)):
			self.assertEqual(sorted(bank, key=lambda n: switch(n)[0]), list(bank))
		for series, reset, middle in ((28, 4, 26), (36, 5, 34)):
			self.assertEqual(at(self.coils[reset]), switch(series))
			self.assertLess(math.dist(switch(series), switch(middle)), 0.01)
		self.assertLess(switch(18)[0], 0.2)
		self.assertLess(switch(37)[1], switch(39)[1])
		self.assertLess(switch(10)[0], switch(45)[0])
		self.assertLess(switch(42)[0], switch(41)[0])

	def test_every_address_has_its_own_place(self):
		"""No address may sit on the part of another one, whatever kind of device either is."""
		for kind, places in PLACES.items():
			found = {n: (p[0]["x"], p[0]["y"]) for n, d in getattr(self, kind).items() if (p := d["spatial"].get("placements"))}
			self.assertEqual({n: (round(x, 3), round(y, 3)) for n, (x, y) in found.items()}, places, kind)
		self.assertEqual({kind: len(places) for kind, places in PLACES.items()}, {"switches": 34, "lamps": 49, "coils": 9})
		# Only devices of one assembly share a place.
		shared: dict[tuple[float, float], set[tuple[str, int]]] = {}
		for kind, places in PLACES.items():
			for n, place in places.items():
				shared.setdefault(place, set()).add((kind, n))
		self.assertEqual(sorted(sorted(group) for group in shared.values() if len(group) > 1), sorted(sorted(group) for group in [
			{("switches", 9), ("coils", 1)}, {("switches", 28), ("coils", 4)}, {("switches", 36), ("coils", 5)}, {("switches", 40), ("coils", 6)},
			{("switches", 44), ("coils", 20)}, {("switches", 43), ("coils", 21)}, {("switches", 22), ("coils", 17), ("lamps", 26)},
			{("switches", 21), ("coils", 18), ("lamps", 25)}, {("switches", 23), ("coils", 19), ("lamps", 27)}]))

	def test_every_projection_is_disclosed(self):
		"""A placement is either the part itself or says what stands for it, in the report and on the device."""
		direct = {("switch", n) for n in (10, 11, 12, 13, 14, 15, 20, 29, 30, 31, 32, 41, 42, 45)}
		data = load_json(ROOT / curator.REPORT)
		disclosed = {p["placement_id"]: p["projection"] for p in data["projections"]}
		self.assertEqual({p["placement_id"] for p in data["placements"]} - set(disclosed), {f"placement.{group}-{n}" for group, n in direct})
		devices = spatial.placements.devices_by_key(self.game)
		for row in data["placements"]:
			notes = devices[row["group"], row["address"]].get("physical", {}).get("notes", "")
			self.assertEqual(f"Position: {disclosed.get(row['placement_id'])}." in notes, row["placement_id"] in disclosed, row["placement_id"])
			if row["group"] == "lamp":
				# No lamp takes its coordinate from a table light, which shows no bulb.
				self.assertEqual(row["basis"], "measured in the photo register" if row["address"] not in {25, 26, 27} else "table object, confirmed by the photo register")

	def test_the_stated_socket_distance_is_the_measured_one(self):
		report = load_json(ROOT / curator.REPORT)
		stated = {p["placement_id"] for p in report["projections"] if "which the wired underside shows within 0.015 of the opening" in p["projection"]}
		found = {}
		for n in spatial.INSERT_LAMPS:
			offsets = [c["offset"] for c in report["positions"][f"insert-{n}"]["checks"] if c.get("page") == "underside"]
			if offsets:
				found[f"placement.lamp-{n}"] = max(offsets)
		self.assertEqual(set(found), stated)
		self.assertLessEqual(max(found.values()), 0.015)

	def test_a_recorded_coordinate_beyond_the_limit_stops_the_build(self):
		"""The limit holds for the published coordinate, not only for the measurement that supports it."""
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["psw33"].update(x=0.668633, y=0.128545)
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "psw33"):
				spatial.placements.positions(spatial.GAME, ROOT)

	def test_swapped_lamps_do_not_pass(self):
		clean = {n: copy.deepcopy(lamp["spatial"]) for n, lamp in self.lamps.items()}
		placed = [n for n in self.lamps if "placements" in self.lamps[n]["spatial"]]
		def passes() -> bool:
			try:
				self.test_each_address_sits_on_the_part_its_chart_names()
				self.test_positions_follow_the_booklet_and_the_layout()
			except AssertionError:
				return False
			return True
		self.assertTrue(passes())
		survivors = []
		for i, a in enumerate(placed):
			for b in placed[i + 1:]:
				self.lamps[a]["spatial"], self.lamps[b]["spatial"] = clean[b], clean[a]
				if passes():
					survivors.append((a, b))
				self.lamps[a]["spatial"], self.lamps[b]["spatial"] = clean[a], clean[b]
		self.assertEqual(survivors, [])

	def test_the_top_bank_rests_on_photographs_and_one_print_of_the_drawing(self):
		seed = load_json(ROOT / spatial.GAME.register)
		self.assertNotIn("figure-3", seed["pages"])
		data = load_json(ROOT / curator.REPORT)["positions"]
		for name in ("psw33", "psw34", "psw35"):
			self.assertEqual(data[name]["measured"]["page"], "assembled-rear-right")
			enclosed = {c["page"] for c in data[name]["checks"] if c.get("enclosed")}
			self.assertIn("figure-4", enclosed)

	def test_a_contradicted_or_unenclosed_position_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		moved = copy.deepcopy(seed)
		moved["pages"]["sanded-board"]["reads"][next(c["read"] for c in moved["positions"]["outhole"]["checks"] if c["page"] == "sanded-board")]["pixel"][0] += 120
		with self.assertRaisesRegex(ValueError, "outhole: its checks"):
			register.evaluate(moved, objects)
		self.assertTrue(all(p["enclosed"] for p in register.evaluate(seed, objects)["positions"].values()))
		# Without the screw holes that the apron covers, no board encloses the outhole and the report refuses the record.
		bare = copy.deepcopy(seed)
		for page in ("bare-board", "sanded-board", "underside-front"):
			frame, controls = bare["pages"]["table-playfield"], bare["pages"][page]["controls"]
			bare["pages"][page]["controls"] = [c for c in controls if frame["reads"][c["read"]]["pixel"][1] / frame["image"]["height"] < 0.9]
		with patch.object(spatial.placements, "read_seeds", return_value=(geometry, bare)):
			self.assertEqual(spatial.placements.positions(spatial.GAME, ROOT)["positions"]["outhole"]["status"], "observed")
			with self.assertRaisesRegex(RuntimeError, "placement.solenoid-1"):
				spatial.placements.report(spatial.GAME, self.game, ROOT)

	def test_every_page_is_an_independent_picture(self):
		seed = load_json(ROOT / spatial.GAME.register)
		digests = [page["image"]["sha256"] for page in seed["pages"].values()]
		self.assertEqual(len(digests), len(set(digests)))
		self.assertEqual([key for key, page in seed["pages"].items() if page.get("frame") == "table"], ["table-playfield"])
		for name, item in seed["positions"].items():
			# No position rests on a table object alone, nor on its own page.
			self.assertTrue([c for c in item["checks"] if c.get("page", item["page"]) != item["page"]], name)

	def _fixture(self, destination: Path) -> None:
		files = [*curator.expected_artifacts(), curator.RUNTIME, curator.READINGS, *spatial.SEEDS]
		files += [Path("evidence/excerpts") / curator.MACHINE_ID / n for n in [*curator.EXCERPTS, *(i[0] for i in curator.IMAGES.values())]]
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
			guarded += [Path("evidence/excerpts") / curator.MACHINE_ID / n for n in [*curator.EXCERPTS, *(i[0] for i in curator.IMAGES.values())]]
			guarded += [Path(r["scenario_path"]) for r in load_json(ROOT / curator.RUNTIME)["runtime"]["raw_runs"]]
			for rel in guarded:
				original = (root / rel).read_bytes()
				(root / rel).write_bytes(original + b"changed")
				with self.assertRaises(RuntimeError, msg=str(rel)):
					curator.check(root)
				(root / rel).write_bytes(original)
			for directory in ("partial", "stubs"):
				stale = root / "machines" / directory / "williams/blackout-1980.json"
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
				("PINMAME_REVIEW_ARTIFACTS_ROOT", "harness directory manifest absent"), ("PINMAME_VPX_SOURCES_ROOT", "spatial VPX absent")]:
			with self.subTest(variable=variable), tempdir() as t, patch.dict(os.environ, {variable: t}, clear=True):
				with self.assertRaisesRegex(RuntimeError, message):
					curator.verify_external()


@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained runtime root not configured")
class BlackoutRetainedEvidenceTests(unittest.TestCase):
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

"""Regression checks for the Bally Elektra (1981) definition."""

from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import by35_auxiliary_lamp_scan as aux_scan  # noqa: E402
import curate_elektra as curator  # noqa: E402
import elektra_runtime_summary as runtime_summary  # noqa: E402
import photo_cameras  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

# Printed solenoid test number -> public output, as the ROM's own solenoid test pairs them.
EXPECTED_SOLENOIDS = {"01": 6, "02": 10, "03": 11, "04": 8, "05": 9, "06": 12, "07": 7, "08": 13, "09": 17, "10": 18, "11": 19}
BACKBOX_LAMPS = {9, 11, 13, 25, 27, 29, 41, 45, 57, 61, 71, 87, 103, 117, 119}
MIRRORS = {n for base in (65, 81, 97, 113) for n in range(base + 8, base + 15)}
UNFITTED_LAMPS = {47, 58, 72, 88, 104, 116, 120} | MIRRORS


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


class ElektraDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.AUTHOR_READY_PATH)
		cls.inputs = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["inputs"]}
		cls.outputs = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["outputs"]}
		cls.seed = load(curator.SPATIAL_SEED)

	def switch(self, address: int) -> dict:
		return self.inputs[("pinmame.input.switch", address)]

	def solenoid(self, address: int) -> dict:
		return self.outputs[("pinmame.output.solenoid", address)]

	def lamp(self, address: int) -> dict:
		return self.outputs[("pinmame.output.lamp", address)]

	def places(self, device: dict) -> list[tuple[float, float]]:
		return [(p["x"], p["y"]) for p in device["spatial"]["placements"]]

	def test_curator_reproduces_the_artifacts(self) -> None:
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_elektra.py"), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.elektra.1981", 778, "1248", "GRVld-MDE3l"), (machine["id"], machine["ipdb_id"], machine["model_number"], machine["opdb_id"]))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"elektra", "elektraa"}, set(drivers))
		self.assertEqual("elektra", drivers["elektraa"]["clone_of"])
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in drivers.values()))

	def test_catalog_maps_both_drivers_here(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		mapped = {d["id"]: d["machine_id"] for d in catalog["drivers"] if d["id"] in ("elektra", "elektraa")}
		self.assertEqual({"elektra": curator.MACHINE_ID, "elektraa": curator.MACHINE_ID}, mapped)
		self.assertFalse((ROOT / "machines" / "partial" / "bally" / "elektra-1981.json").exists())

	def test_coverage_is_complete(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(("author_ready", []), (coverage["status"], coverage["missing"]))
		self.assertEqual({"validated"}, set(coverage["dimensions"].values()))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])
		for item in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"] + self.definition["mechanisms"] + self.definition["relationships"]:
			self.assertEqual("validated", item["provenance"]["status"], item["id"])

	def test_full_address_enumeration(self) -> None:
		switches = {a for g, a in self.inputs if g == "pinmame.input.switch"}
		self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), switches)
		for address in (81, 83, 85, 86, 87, 88):
			self.assertEqual("unused", self.switch(address)["availability"], address)
		dips = {d["binding"]["device"]: d for (g, _), d in self.inputs.items() if g == "pinmame.input.dip"}
		self.assertEqual(("Coin chute 3 credits bit 1", "Coin chute 3 credits bit 5", "Coin chute 2 credits bit 1", "Coin chute 2 credits bit 4"), tuple(dips[n]["label"] for n in (9, 13, 17, 20)))
		self.assertEqual(set(range(1, 33)), set(dips))
		self.assertEqual("ON: 6 Elektra units start the lower level on the next drain. OFF: 10 units.", dips[14]["physical"]["notes"])
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), {a for g, a in self.outputs if g == "pinmame.output.solenoid"})
		self.assertEqual({n for n in range(1, 128) if n % 16 != 0}, {a for g, a in self.outputs if g == "pinmame.output.lamp"})
		self.assertEqual([(0, 1, 7), (1, 9, 7), (2, 17, 7), (3, 25, 7), (4, 35, 2), (5, 38, 2), (6, 44, 2)],
			[(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]])

	def test_switch_matrix(self) -> None:
		for address in range(1, 41):
			device = self.switch(address)
			self.assertEqual("used", device["availability"], address)
			self.assertFalse(device["normally_closed"], address)
		for address in range(41, 49):
			self.assertEqual("unused", self.switch(address)["availability"])
		quantities = {2: 2, 15: 3, 16: 2, 17: 2, 21: 2, 22: 2, 23: 2, 25: 2, 26: 2, 27: 3, 28: 3, 29: 2, 30: 2, 31: 2, 32: 2, 38: 2, 39: 2, 40: 2}
		for address, quantity in quantities.items():
			device = self.switch(address)
			self.assertEqual(quantity, device["physical"]["quantity"], address)
			if address not in (15, 16):
				self.assertEqual(quantity, len(device["spatial"]["placements"]), address)
		# Of the three tilts only the one on the playfield panel has a place on the playfield.
		self.assertEqual(1, len(self.switch(15)["spatial"]["placements"]))
		self.assertEqual(("A4J3-2", "A4J3-13"), (self.switch(5)["wiring"]["drive_connection"], self.switch(5)["wiring"]["return_connection"]))
		self.assertIn("A4J4-8", self.switch(41)["physical"]["notes"])
		self.assertEqual("A4J2-1", self.switch(1)["wiring"]["drive_connection"])
		for address in range(33, 38):
			self.assertEqual("ASE-2911-83", self.switch(address)["physical"]["part_number"], address)
		self.assertEqual(("ASE-2911-85", "ASE-2911-87"), (self.switch(7)["physical"]["part_number"], self.switch(20)["physical"]["part_number"]))
		for address in (21, 22, 23, 29, 30, 31):
			self.assertNotIn("part_number", self.switch(address)["physical"], address)
			self.assertIn("ASE-2911-86", self.switch(address)["physical"]["notes"], address)
		self.assertIn("pulses 25 from its left spinner", self.switch(26)["physical"]["notes"])

	def test_solenoids_follow_the_rom_service_test(self) -> None:
		actual = {}
		for (group, address), device in self.outputs.items():
			if group != "pinmame.output.solenoid":
				continue
			for alias in device["aliases"]:
				if alias["namespace"] == "manual.self-test":
					actual[alias["value"]] = address
		self.assertEqual(EXPECTED_SOLENOIDS, actual)
		summary_pairs = {int(k): v for k, v in runtime_summary.EXPECTED_PAIRS.items()}
		self.assertEqual({int(k): v for k, v in EXPECTED_SOLENOIDS.items()}, summary_pairs)
		for address in (1, 2, 3, 4, 5, 14, 15):
			self.assertEqual("unused", self.solenoid(address)["availability"])
		self.assertEqual("control_signal", self.solenoid(20)["kind"])
		self.assertEqual("relay", self.solenoid(19)["kind"])
		self.assertEqual(("Q15", "A3J4-8", "A3J3-5"), tuple(self.solenoid(19)["wiring"][k] for k in ("driver_transistor", "control_connection", "power_connection")))
		# W-1183-37c: knocker Q3 on A3J2-5, outhole kicker Q4 on A3J1-5, gate Q17 on A3J5-7, lockout Q19 on A3J2-8.
		drivers = {address: (self.solenoid(address)["wiring"]["driver_transistor"], self.solenoid(address)["wiring"]["drive_connection"]) for address in (6, 7, 8, 9, 10, 11, 12, 13, 17, 18)}
		self.assertEqual({6: ("Q3", "A3J2-5"), 7: ("Q4", "A3J1-5"), 8: ("Q8", "A3J5-10"), 9: ("Q13", "A3J5-12"), 10: ("Q14", "A3J5-11"), 11: ("Q9", "A3J5-9"), 12: ("Q10", "A3J5-15"), 13: ("Q12", "A3J5-13"), 17: ("Q17", "A3J5-7"), 18: ("Q19", "A3J2-8")}, drivers)
		for address in (8, 9, 10, 11, 13):
			self.assertIn("assembly_part_number", self.solenoid(address)["physical"], address)
		self.assertEqual(("button", "E-658-1"), (self.switch(-5)["physical"]["switch_type"], self.switch(-5)["physical"]["part_number"]))
		for address in (46, 48):
			self.assertEqual(3, self.solenoid(address)["physical"]["quantity"])
			self.assertEqual(3, len(self.solenoid(address)["spatial"]["placements"]))

	def test_lamp_dispositions(self) -> None:
		lamps = {a: d for (g, a), d in self.outputs.items() if g == "pinmame.output.lamp"}
		self.assertEqual(UNFITTED_LAMPS, {a for a, d in lamps.items() if d["availability"] == "unused"})
		self.assertEqual({"used", "unused"}, {d["availability"] for d in lamps.values()})
		for address in MIRRORS:
			self.assertEqual(f"Unused Mirror of Lamp {address - 8}", lamps[address]["label"])
		scan = load(ROOT / curator.AUX_SCAN_SEED)
		self.assertEqual(set(aux_scan.GAMES["elektra-1981"]), set(scan["drivers"]))
		self.assertEqual({tuple(range(8))}, {tuple(item["selectors"]) for item in scan["drivers"].values()})
		scrs = {1: "Q14", 26: "Q17", 40: "Q20", 43: "Q40", 47: "Q31", 58: "Q46", 60: "Q53", 63: "Q45", 116: "Q25", 117: "Q26"}
		for address, scr in scrs.items():
			self.assertEqual(scr, lamps[address]["wiring"]["driver_transistor"], address)
		for address in [n for n in range(1, 64) if n % 16 != 0]:
			self.assertEqual("A5 lamp driver AS-2518-23", lamps[address]["wiring"]["board"], address)
		self.assertIn("A5J2-3", lamps[60]["physical"]["notes"])
		self.assertEqual(("gi", "gi", "relay"), (lamps[63]["kind"], lamps[118]["kind"], lamps[102]["kind"]))
		self.assertEqual({"AS-2518-68"}, {lamps[n]["physical"]["assembly_part_number"] for n in (63, 118)})
		self.assertEqual(("E-146-795", "AS-2518-66", ["internal.solenoid-expander-gate"]), (lamps[102]["physical"]["part_number"], lamps[102]["physical"]["assembly_part_number"], lamps[102]["roles"]))
		self.assertEqual(("A9J3-7", "Q20", "82"), tuple(lamps[102]["wiring"][k] for k in ("drive_connection", "driver_transistor", "drive_wire")))
		self.assertEqual(BACKBOX_LAMPS, {a for a, d in lamps.items() if d["spatial"].get("reason") == "cabinet_or_service"})
		for address in (9, 25, 41, 57, 71, 87, 103, 119):
			self.assertEqual(2, lamps[address]["physical"]["quantity"], address)
		self.assertEqual("96", lamps[62]["wiring"]["drive_wire"])

	def test_general_illumination(self) -> None:
		"""Two lamp outputs switch the playfield's bulbs; only the back box and the coin door have strings of their own."""
		strings = {a: d for (g, a), d in self.outputs.items() if g == "physical.output.gi"}
		self.assertEqual({2: ("gi.back-box", None), 4: ("gi.coin-door", 3)}, {a: (d["id"], d["physical"].get("quantity")) for a, d in strings.items()})
		for address, count in ((63, 39), (118, 14)):
			lamp = self.lamp(address)
			self.assertEqual((count, count), (lamp["physical"]["quantity"], len(set(self.places(lamp)))))
			sockets = {name for name in load(curator.REGISTER_SEED)["positions"] if name.startswith(f"placement.lamp.{address}.")}
			self.assertEqual({p["id"] for p in lamp["spatial"]["placements"]}, sockets)

	def test_the_two_tilt_lamps(self) -> None:
		"""A tilt lights 61 in the main game and 117 while the lower ball is in play."""
		observations = load(ROOT / curator.TILT_SUMMARY)["runtime"]["observations"]
		tilt = next(step for step in observations["named_action_observations"] if step["input_address"] == 15)
		self.assertEqual([19], tilt["transitioned_solenoid_addresses"])
		self.assertEqual({"lower-tilt", "lower-tilt-repeat"}, set(observations["runs"]))
		for run in observations["runs"].values():
			self.assertIn("public 15 tilt on the lower level: fired nothing, lamps on [117], off none", run["note"])
		main = load(ROOT / curator.RUNTIME_SUMMARY)["runtime"]["observations"]["runs"]
		self.assertTrue(any("tilt" in run["note"] and "61" in run["note"] for run in main.values()))
		self.assertEqual({"cabinet.backglass"}, {role for n in (61, 117) for role in self.lamp(n)["roles"]})

	def test_relationships_and_mechanisms(self) -> None:
		pairs = {(r["source"], r["destination"], r["kind"]) for r in self.definition["relationships"]}
		self.assertEqual({("solenoid.19", "solenoid.46", "relay_gated"), ("solenoid.19", "solenoid.48", "relay_gated")}, pairs)
		ids = {d["id"] for d in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), ids, mechanism["id"])

	def test_every_position_is_validated_and_used_once(self) -> None:
		ids = []
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in device["spatial"].get("placements", []):
				self.assertEqual("validated", placement["provenance"]["status"])
				self.assertTrue(any(ref.startswith("photo.elektra.") for ref in placement["provenance"]["source_refs"]), placement["id"])
				ids.append(placement["id"])
		self.assertEqual(len(ids), len(set(ids)))
		self.assertEqual(set(self.seed["positions"]), set(ids))
		self.assertEqual(186, len(ids))
		cited = {s["id"] for s in self.definition["sources"] if s["id"].startswith("photo.")}
		named = {ref for item in self.definition["inputs"] + self.definition["outputs"] for source in (item, *item["spatial"].get("placements", [])) for ref in source["provenance"]["source_refs"]}
		self.assertEqual(cited, {ref for ref in named if ref.startswith("photo.")})

	def test_layout_that_the_levels_and_the_inserts_ask_for(self) -> None:
		"""Upper before lower contacts, target rows in the printed order, and the bonus multipliers where their inserts are."""
		for address in (21, 22, 23):
			upper, lower = self.places(self.switch(address))
			self.assertLess(upper[1], 0.1)
			self.assertGreater(lower[1], 0.4)
		lower = {address: self.places(self.switch(address))[1] for address in (21, 22, 23, 29, 30, 31)}
		# The inserts print 1, 2, 3 from front to rear on the left and 4, 5, 6 from rear to front on the right.
		self.assertTrue(lower[21][1] > lower[22][1] > lower[23][1] and lower[29][1] < lower[30][1] < lower[31][1])
		for arrows, targets in (((68, 84, 100), (21, 22, 23)), ((69, 85, 101), (29, 30, 31))):
			for arrow, target in zip(arrows, targets):
				(x, y), (tx, ty) = self.places(self.lamp(arrow))[0], lower[target]
				self.assertLess(abs(x - tx), 0.1, arrow)
				self.assertLess(abs(y - ty), 0.02, arrow)
		two, three, five = (self.places(self.lamp(n))[0] for n in (10, 26, 42))
		self.assertTrue(three[1] < two[1] and max(two[0], three[0]) < 0.3 < 0.7 < five[0])
		blue = [self.places(self.switch(n))[0][1] for n in range(33, 38)]
		self.assertEqual(sorted(blue, reverse=True), blue)

	def test_figure_v_and_the_table_lights_guard_the_positions(self) -> None:
		positions = {name: tuple(point) for name, point in self.seed["positions"].items()}
		self.assertLess(max(curator.check_figure_v(self.seed["figure_v"], positions).values()), 0.004)
		moved = {**positions, "placement.switch.4.1": (0.55, 0.007)}
		with self.assertRaisesRegex(ValueError, "not where Figure V draws"):
			curator.check_figure_v(self.seed["figure_v"], moved)
		swapped = copy.deepcopy(self.seed)
		names = [f"placement.lamp.{n}.1" for n in (10, 26)]
		swapped["positions"][names[0]], swapped["positions"][names[1]] = (self.seed["positions"][name] for name in reversed(names))
		with self.assertRaisesRegex(ValueError, "lies nearest lamp"):
			curator.check_table_lights(swapped)

	def test_the_wires_at_the_lower_level_guard_its_numbers(self) -> None:
		"""The order of Figure V and of both tables on the right side, and a wire that belongs elsewhere, are refused."""
		curator.check_wire_colors(self.seed)
		for pair in (("placement.lamp.69.1", "placement.lamp.101.1"), ("placement.switch.29.2", "placement.switch.31.2")):
			drawn = copy.deepcopy(self.seed)
			for name, other in (pair, pair[::-1]):
				drawn["positions"][name] = self.seed["positions"][other]
			with self.assertRaisesRegex(ValueError, "in another order"):
				curator.check_wire_colors(drawn)
		other = copy.deepcopy(self.seed)
		other["wire_colors"]["photographs"][0]["reads"]["placement.lamp.69.1"]["wire"] = "25"
		with self.assertRaisesRegex(ValueError, "the sheets give it 54"):
			curator.check_wire_colors(other)
		figure = copy.deepcopy(self.seed["figure_v"])
		del figure["misnumbered"]["placement.switch.29.2"]
		with self.assertRaisesRegex(ValueError, "Figure V prints 31 there"):
			curator.check_figure_v(figure, {name: tuple(point) for name, point in self.seed["positions"].items()})
		unnamed = copy.deepcopy(self.seed)
		unnamed["table_lights_exchanged"] = {}
		with self.assertRaisesRegex(ValueError, "lies nearest lamp"):
			curator.check_table_lights(unnamed)

	def test_a_displaced_part_of_the_lower_level_is_refused(self) -> None:
		cameras = load(curator.CAMERA_SEED)
		positions = {name: tuple(point) for name, point in self.seed["positions"].items()}
		result = photo_cameras.evaluate(cameras, positions)
		photo_cameras.check_placements(cameras, result, positions)
		positions["placement.switch.7.1"] = (0.459, 0.467)
		with self.assertRaises(ValueError):
			photo_cameras.check_placements(cameras, result, positions)

	def test_raised_parts_do_not_owe_their_place_to_a_lens(self) -> None:
		cameras, positions = load(curator.CAMERA_SEED), {name: tuple(place) for name, place in self.seed["positions"].items()}
		stable = curator.check_stability(cameras, positions)
		self.assertEqual({"target-left-5", "target-top-2"}, {name for name, item in stable.items() if item["worst"] > cameras["limit"]})
		for name in ("target-left-5", "target-lower-2x"):
			changed = copy.deepcopy(cameras)
			if changed["parts"][name].pop("no_evidence", None) is None:
				changed["parts"][name]["no_evidence"] = "nothing"
			with self.assertRaisesRegex(ValueError, "other lenses and reads put it"):
				curator.check_stability(changed, positions)
		with patch.object(curator, "STANDING", (-6, 80)), self.assertRaisesRegex(ValueError, "off its board"):
			curator.check_stability(cameras, positions)

	def test_targets_divide_their_slots(self) -> None:
		positions = {name: tuple(place) for name, place in self.seed["positions"].items()}
		marks = curator.bally_board_register.landmarks(load(curator.REGISTER_SEED), positions)[0]
		found = curator.check_target_slots(self.seed, marks, positions)
		self.assertEqual({f"placement.switch.{n}.1" for n in (21, 22, 23, 33, 34, 35, 36, 37)}, set(found))
		self.assertEqual((0.065, 0.543), positions["placement.switch.33.1"])
		self.assertEqual((0.084, 0.414), positions["placement.switch.37.1"])
		with self.assertRaisesRegex(ValueError, "share of the slot"):
			curator.check_target_slots(self.seed, marks, {**positions, "placement.switch.35.1": (0.089, 0.48)})
		with self.assertRaisesRegex(ValueError, "Figure V and the slot"):
			curator.check_target_slots(self.seed, marks, {**positions, "placement.switch.22.1": (0.485, 0.067)})
		# The cameras of the two parts that fail their test are no evidence for the position.
		refs = {point["id"]: point["provenance"]["source_refs"] for item in self.definition["inputs"] for point in (item.get("spatial") or {}).get("placements", [])}
		for name in ("placement.switch.22.1", "placement.switch.37.1"):
			self.assertFalse([ref for ref in refs[name] if "assembled" in ref])
			self.assertGreaterEqual(len([ref for ref in refs[name] if ref.startswith("photo.")]), 2)

	def test_sources_and_excerpts(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		script = sources[curator.SCRIPT]
		self.assertTrue(script["known_working"])
		self.assertEqual("d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627", script["sha256"])
		self.assertIn("/blob/15d112648a1b94b9f59eb8b3c335d57283653c50/Elektra%20%28Bally%201981%29", script["uri"])
		for identifier, path in ((curator.RUNTIME, curator.RUNTIME_SUMMARY), (curator.TILT_RUNTIME, curator.TILT_SUMMARY), (curator.AUX_SCAN, curator.AUX_SCAN_SEED)):
			self.assertEqual(file_sha256(ROOT / path), sources[identifier]["sha256"])
		unreviewed = set()
		for source in sources.values():
			for excerpt in source.get("excerpts", []):
				self.assertEqual(file_sha256(ROOT / excerpt["path"]), excerpt["sha256"], excerpt["path"])
				if not excerpt["reviewed"]:
					unreviewed.add(excerpt["id"])
		self.assertEqual({"excerpt.elektra.manual-boards"}, unreviewed)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional VPX evidence root not configured")
	def test_retained_tables_match_their_source_records(self) -> None:
		base = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally" / "elektra-1981"
		self.assertEqual(curator.OLD_TABLE_SCRIPT_SHA256, file_sha256(base / "local-2020" / "Elektra (Bally 1981).vbs"))
		self.assertEqual(curator.TABLE_SHA256, file_sha256(base / "vpu-2.0.7" / curator.TABLE_FILE))
		self.assertEqual(curator.TABLE_MANIFEST, check_manifest(base / "vpu-2.0.7", "elektra"))
		files = [f for f in load(base / "vpu-2.0.7" / "manifest.json")["files"] if f["path"].startswith("extracted-vpxtool/")]
		self.assertEqual((curator.EXTRACTION_FILES, curator.EXTRACTION_BYTES), (len(files), sum(f["size"] for f in files)))

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional VPX evidence root not configured")
	def test_table_lights_match_the_retained_table(self) -> None:
		extraction = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally" / "elektra-1981" / "vpu-2.0.7" / "extracted-vpxtool"
		bounds = load(extraction / "gamedata.json")
		self.assertEqual(self.seed["bounds"], {key: bounds[key] for key in ("left", "top", "right", "bottom")})
		shift = self.seed["table_light_shift"]
		items = {path.name.casefold(): path for path in (extraction / "gameitems").glob("*.json")}
		for number, (x, y) in self.seed["table_lights"].items():
			centre = next(iter(load(items.get(f"light.l{number}.json") or items[f"light.l{int(number):02d}.json"]).values()))["center"]
			dx, dy = (shift["x"], shift["y"]) if int(number) in shift["lamps"] else (0, 0)
			self.assertAlmostEqual(centre["x"] / bounds["right"] - dx, x, delta=0.0002, msg=number)
			self.assertAlmostEqual(centre["y"] / bounds["bottom"] - dy, y, delta=0.0002, msg=number)

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
	def test_retained_manual_and_photographs_match_their_source_records(self) -> None:
		folder = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine" / curator.MACHINE_ID
		self.assertEqual(curator.MANUAL_SHA256, file_sha256(folder / "ipdb" / curator.MANUAL_FILE))
		self.assertEqual(curator.PHOTO_MANIFEST, check_manifest(folder / "pinside", "elektra"))
		for photo in load(curator.CAMERA_SEED)["photos"].values():
			self.assertEqual(photo["image"]["sha256"], file_sha256(folder.parents[1] / photo["image"]["path"]))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
	def test_runtime_summaries_match_the_retained_runs(self) -> None:
		folder = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "elektra-1981"
		self.assertEqual(curator.READS_MANIFEST, check_manifest(folder / "photo-reads", "elektra"))
		self.assertEqual(curator.SECOND_READS_MANIFEST, check_manifest(folder / "photo-reads-second", "elektra"))
		for name, directory in (("harness", "harness"), ("lower-tilt", "harness-lower-tilt")):
			summary = runtime_summary.OUTPUTS[name]
			self.assertEqual(load(summary)["source"]["sha256"], check_manifest(folder / directory, "elektra"))
			self.assertEqual(runtime_summary.render(runtime_summary.BUILDERS[name](folder / directory)).encode("utf-8"), summary.read_bytes())


if __name__ == "__main__":
	unittest.main()

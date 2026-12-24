import copy
import os
from pathlib import Path
import subprocess
import sys
import unittest
import unittest.mock

from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.validation import validate_machine


ROOT = Path(__file__).resolve().parents[1]
MACHINE = "williams.rollergames.1990"
DEFINITION = "machines/partial/williams/rollergames-1990.json"
EDITION = "williams.rollergames-drop-target-edition.1990"
EDITION_DEFINITION = "machines/partial/williams/rollergames-drop-target-edition-1990.json"
SWITCH = "pinmame.input.switch"
COIL = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
RUNTIME = ROOT / "evidence/runtime/system-11"


class RollergamesTest(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / DEFINITION)
		cls.devices = {
			(d["binding"]["group"], d["binding"]["device"]): d
			for d in cls.definition["inputs"] + cls.definition["outputs"]
		}

	def positions(self, group, address):
		return [(p["x"], p["y"], p["provenance"]["status"]) for p in self.devices[group, address]["spatial"]["placements"]]

	def test_production_record_holds_the_standup_drivers(self):
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {
			"rollr_l2", "rollr_l2c", "rollr_ta2", "rollr_ex", "rollr_l1", "rollr_e1",
			"rollr_p2", "rollr_l3", "rollr_g3", "rollr_f2", "rollr_f3",
		})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["definition"] == DEFINITION}, set(drivers))
		self.assertFalse(list((ROOT / "machines/stubs").rglob("rollergames-1990.json")))
		# Software before LA-2 can report the unfitted switch 15, and the experimental set's tests cannot be read.
		self.assertEqual({d for d, record in drivers.items() if record["physical_compatibility"] != "identical"}, {"rollr_l1", "rollr_e1", "rollr_ex"})
		self.assertEqual({record["physical_compatibility"] for record in drivers.values()}, {"identical", "compatible"})
		self.assertIn("switch 15", drivers["rollr_e1"]["variant_notes"])
		machine = self.definition["machine"]
		self.assertEqual((machine["ipdb_id"], machine["model_number"], machine["opdb_id"]), (2006, "576", "Gr1Ko-MnKyx"))
		self.assertEqual(self.definition["controller"]["hardware_generation"], "0x400")

	def test_drop_target_edition_is_its_own_record(self):
		# The AD-2 program needs the five-target drop bank the production playfield lacks.
		edition = load_json(ROOT / EDITION_DEFINITION)
		self.assertEqual(validate_machine(edition, ROOT), [])
		self.assertEqual(edition["machine"]["id"], EDITION)
		self.assertNotIn("ipdb_id", edition["machine"])
		self.assertNotIn("opdb_id", edition["machine"])
		self.assertEqual([(d["id"], d["physical_compatibility"]) for d in edition["drivers"]], [("rollr_d2", "identical")])
		self.assertEqual(edition["controller"], self.definition["controller"])
		self.assertEqual(edition["coverage"]["status"], "partial")
		self.assertIn("identity", edition["coverage"]["missing"])
		self.assertEqual((edition["inputs"], edition["outputs"]), ([], []))
		self.assertEqual(
			[source["id"] for source in edition["sources"]],
			["pinmame.rollr.46e1a01a", "manual.rollr.operations", "manual.rollr.addendum", "service-bulletin.rollr.divert-spring", "ipdb.rollr.2006"],
		)
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["definition"] == EDITION_DEFINITION}, {"rollr_d2"})
		self.assertTrue((ROOT / edition["knowledge"]["path"]).is_file())

	def test_address_space(self):
		addresses = {group: {address for g, address in self.devices if g == group} for group, _ in self.devices}
		self.assertEqual(addresses, {
			"pinmame.input.dip": {0},
			SWITCH: set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)),
			LAMP: set(range(1, 65)),
			COIL: set(range(1, 51)),
		})
		self.assertEqual([(d["width"], d["segment_start"]) for d in self.definition["displays"]], [(16, 0), (16, 20)])
		unused = {address for (group, address), d in self.devices.items() if group == SWITCH and 1 <= address <= 64 and d["availability"] == "unused"}
		# GEN_S11C has no sound board 0, so the sound diagnostic input reaches nothing.
		self.assertEqual(self.devices[SWITCH, -4]["availability"], "unused")
		self.assertIn("sndbrd_0_diag", self.devices[SWITCH, -4]["physical"]["notes"])
		self.assertEqual(self.devices[SWITCH, -5]["availability"], "used")
		self.assertEqual(unused, {10, 15, 17, 45, 55} | set(range(59, 65)))
		self.assertEqual(
			{address for (group, address), d in self.devices.items() if group == COIL and d["availability"] == "unused" and d["kind"] != "virtual"},
			{3, 5},
		)

	def test_rom_settles_the_manual_copies(self):
		for address, letter in zip(range(25, 30), "SKATE"):
			self.assertEqual(self.devices[SWITCH, address]["label"], f"SKATE Target {letter}")
			self.assertEqual(self.devices[LAMP, address]["label"], f"SKATE {letter}")
			self.assertEqual(self.devices[SWITCH, address]["physical"]["part_number"], "B-11696-1")
		self.assertEqual([self.devices[SWITCH, a]["label"] for a in (41, 42, 43)], ["Upper Standup 1", "Upper Standup 2", "Upper Standup 3"])
		self.assertEqual([self.devices[LAMP, a]["label"] for a in (41, 42, 43)], ["Upper Standup 3", "Upper Standup 2", "Upper Standup 1"])
		self.assertEqual((self.devices[LAMP, 9]["label"], self.devices[LAMP, 17]["label"]), ("Track 13", "Track 8"))
		self.assertEqual(self.devices[SWITCH, 11]["label"], "Ball Trough 1 (Left)")
		self.assertEqual(self.devices[SWITCH, 14]["label"], "Upper Kickback")
		self.assertEqual(self.devices[SWITCH, 14]["availability"], "used")
		self.assertIn("UPPER KICKBACK 2", self.devices[SWITCH, 15]["physical"]["notes"])
		self.assertFalse(self.definition.get("conflicts"))

	def test_physical_construction(self):
		for address in range(1, 59):
			device = self.devices[SWITCH, address]
			if device["availability"] != "unused":
				self.assertIs(device["normally_closed"], False, address)
		self.assertEqual({a for a in range(1, 65) if self.devices[SWITCH, a].get("physical", {}).get("switch_type") == "opto"}, {49, 50, 51, 57, 58})
		self.assertEqual({a for a in range(1, 65) if self.devices[SWITCH, a].get("initial_active")}, {11, 12, 13})
		# The list and the assembly pages settle the Solenoid Table's part numbers.
		self.assertEqual(self.devices[COIL, 4]["physical"]["part_number"], "AE-23-800")
		self.assertEqual(self.devices[COIL, 13]["physical"]["part_number"], "AE-24-900")
		self.assertEqual(self.devices[COIL, 22]["kind"], "magnet")
		self.assertEqual(self.devices[COIL, 12]["physical"]["location"], "backbox")
		# The System 11 profile types G.I. loads on solenoid bindings as gi; 12 is the A/C select relay.
		self.assertEqual([self.devices[COIL, a]["kind"] for a in (10, 11, 12)], ["gi", "gi", "relay"])
		self.assertEqual(self.devices[COIL, 10]["spatial"]["status"], "not_applicable")
		self.assertEqual(self.devices[COIL, 11]["physical"]["location"], "playfield")
		# SS64's revision C upper diverter replaces the first sample production coil.
		self.assertEqual(self.devices[COIL, 18]["physical"]["part_number"], "AE-26-1200")
		self.assertIn("AE-23-800", self.devices[COIL, 18]["physical"]["notes"])
		quantities = {a: self.devices[COIL, a]["physical"]["quantity"] for a in [9] + list(range(25, 33))}
		self.assertEqual(quantities, {9: 1, 25: 4, 26: 2, 27: 1, 28: 1, 29: 2, 30: 1, 31: 1, 32: 3})
		self.assertEqual(self.devices[COIL, 32]["physical"]["part_number"], "#89 flashlamps")
		self.assertIn("#906 Flashlamps for 1C", self.devices[COIL, 25]["physical"]["notes"])
		self.assertEqual(self.devices[COIL, 25]["wiring"]["control_wire"], "Gry-Brn")
		self.assertEqual(self.devices[COIL, 1]["wiring"]["control_connection"], "1P11-1")
		self.assertEqual(self.devices[LAMP, 1]["physical"]["location"], "backbox")
		self.assertEqual({a: self.devices[LAMP, a]["physical"].get("quantity") for a in range(1, 65) if "quantity" in self.devices[LAMP, a]["physical"]}, {40: 2, 45: 2, 55: 2})
		self.assertIn("ipdb.rollr.upper-playfield-photo", self.devices[LAMP, 55]["provenance"]["source_refs"])
		for address in [9] + list(range(26, 32)):
			self.assertTrue({"manual.rollr.addendum", "ipdb.rollr.2006"} <= set(self.devices[COIL, address]["provenance"]["source_refs"]), address)
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertEqual(mechanisms["mechanism.upper-left-kickback"]["actuators"], [self.devices[COIL, 13]["id"]])
		self.assertEqual(mechanisms["mechanism.upper-left-kickback"]["sensors"], [self.devices[SWITCH, 14]["id"]])
		self.assertEqual(mechanisms["mechanism.wall-lock"]["sensors"], [self.devices[SWITCH, a]["id"] for a in (52, 53, 54)])
		relationship = next(r for r in self.definition["relationships"] if r["id"] == "relationship.ac-relay-switch-2")
		self.assertEqual((relationship["source"], relationship["destination"]), (self.devices[COIL, 12]["id"], self.devices[SWITCH, 2]["id"]))

	def test_script_and_library_sources(self):
		sources = {source["id"]: source for source in self.definition["sources"]}
		for identifier in ("service-bulletin.rollr.ss63", "service-bulletin.rollr.ss64", "service-bulletin.rollr.divert-spring", "ipdb.rollr.switch-15-note"):
			self.assertTrue(sources[identifier]["excerpts"], identifier)
		self.assertTrue(all(sources[f"runtime.rollr.{name}-service"]["license"] == "NOASSERTION" for name in ("l2", "p2", "e1", "l3", "g3", "ta2", "ex")))
		script = sources["vpx-script.rollr.drop-target-mod"]
		self.assertNotIn("known_working", script)
		self.assertIn("46 and 48", script["locator"])
		self.assertEqual(sources["vpm-script-library.s11-vbs"]["sha256"], "5582155ffbdaeeeb3d86fcb54d7738d9ea5f9c24951b607e30a316f88dfd5f91")
		for address in (82, 84):
			self.assertIn("vpm-script-library.s11-vbs", self.devices[SWITCH, address]["provenance"]["source_refs"])
		for address, constant in ((81, "swURFlip"), (83, "swULFlip")):
			self.assertIn(f"S11.VBS names this address {constant}", self.devices[SWITCH, address]["physical"]["notes"])

	def test_coverage_and_reproducibility(self):
		self.assertEqual(validate_machine(self.definition, ROOT), [])
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["spatial_placement"])
		self.assertFalse([key for key, d in self.devices.items() if d["availability"] != "unused" and "spatial" not in d])
		places = {p["id"]: p["provenance"]["status"] for d in self.devices.values() for p in d.get("spatial", {}).get("placements", [])}
		self.assertEqual(len(places), 166)
		self.assertEqual({name for name, status in places.items() if status != "validated"}, {
			"device.flash-1.placement-4", "switch.ball-trough-3-right.placement-1", "switch.ramp-diverter-1.placement-1",
			"switch.ramp-diverter-2.placement-1", "switch.ramp-lock-entry.placement-1", "switch.ball-lock-1.placement-1",
			"switch.ball-lock-2.placement-1", "device.lock-diverter.placement-1", "device.lock-kickback.placement-1",
			"device.ramp-diverter.placement-1", "device.left-outlane-kickback.placement-1",
		})
		for (group, address), d in self.devices.items():
			if d["availability"] != "unused" and d.get("spatial", {}).get("placements"):
				statuses = {p["provenance"]["status"] for p in d["spatial"]["placements"]}
				self.assertEqual(d["spatial"]["status"], "validated" if statuses == {"validated"} else "observed", d["id"])
				if "quantity" in d.get("physical", {}):
					self.assertEqual(d["physical"]["quantity"], len(d["spatial"]["placements"]), d["id"])
		seed = load_json(ROOT / "tools/seeds/williams/rollergames-1990-geometry.json")
		self.assertEqual(len(seed["insert_overlays"]), 57)
		self.assertFalse({p["group"] for p in seed["placements"]} & {LAMP})
		self.assertEqual(self.devices[SWITCH, 25]["spatial"]["placements"][0]["y"], 0.485957)
		subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools/curate_rollergames.py"), "--check"],
			cwd=ROOT, check=True, capture_output=True, text=True,
		)

	def test_measured_places(self):
		# A lamp shares its insert with a Flash 1 bulb; the pairs across the playfield keep their sides.
		for flash, lamp in enumerate((14, 12, 15)):
			self.assertEqual(self.positions(COIL, 25)[flash], self.positions(LAMP, lamp)[0])
		for address in (40, 45):
			left, right = self.positions(LAMP, address)
			self.assertLess(left[0], 0.2)
			self.assertGreater(right[0], 0.7)
		# SKATE runs S, K, A, T, E from the rear, as do the three upper standups and their lamps 43, 42, 41.
		for group, addresses in ((SWITCH, range(25, 30)), (LAMP, range(25, 30)), (SWITCH, (41, 42, 43)), (LAMP, (43, 42, 41))):
			rows = [self.positions(group, address)[0][1] for address in addresses]
			self.assertEqual(rows, sorted(rows))
		# The front dome pair of the ramps' island is Flash 2 and Flash 5, the rear pair Flash 3 and Flash 4.
		front, rear = [self.positions(COIL, a)[0] for a in (26, 29)], [self.positions(COIL, a)[0] for a in (27, 28)]
		self.assertGreater(min(p[1] for p in front), max(p[1] for p in rear))
		self.assertLess(front[0][0], front[1][0])
		self.assertLess(rear[0][0], rear[1][0])
		gi = self.devices[COIL, 11]["spatial"]["placements"]
		numbers = [int(p["id"].rsplit("-", 1)[1]) for p in gi]
		self.assertEqual(numbers, [1, 2, 3, 4, 5, 12, 13, 16, 17, *range(18, 42)])

	def test_spatial_seeds_fail_closed(self):
		sys.path.insert(0, str(ROOT / "tools"))
		import curate_rollergames as curator
		import rollergames_spatial as spatial

		table = spatial.table_points(curator.authored(load_json(ROOT / "tools/seeds/williams/rollergames-1990-geometry.json")))
		seeds = spatial.read_seeds(ROOT)
		rows, _ = spatial.resolve(seeds, table)
		self.assertEqual({name for name, row in rows.items() if row["status"] != "validated"}, set(curator.OPEN_PLACES))
		# A socket read elsewhere, on the picture or on a photograph, no longer agrees.
		for page, read in (("picture", "h0"), ("bare underside", "h0")):
			changed = copy.deepcopy(seeds)
			changed["register"]["pages"][page]["reads"][read]["pixel"][0] += 60
			with self.assertRaises(ValueError, msg=page):
				spatial.resolve(changed, table)
		# A dome whose drawn place moves away from the table's light stays observed.
		changed = copy.deepcopy(seeds)
		label = changed["callouts"]["checks"]["device.flash-6.placement-1"]["label"]
		read = next(read for read in changed["callouts"]["pages"]["solenoids"]["reads"] if read["label"] == label)
		read["pixel"][1] += 150
		self.assertEqual(spatial.resolve(changed, table)[0]["device.flash-6.placement-1"]["status"], "observed")
		# The outhole kicker follows the outhole switch, and two boards that agree belong in the register.
		changed = dict(table)
		changed["device.outhole-kicker.placement-1"] = (0.4, 0.9)
		with self.assertRaises(ValueError):
			spatial.resolve(seeds, changed)
		changed = copy.deepcopy(seeds)
		changed["register"]["limit"] = 0.05
		with self.assertRaises(ValueError):
			spatial.two_boards(changed)
		with unittest.mock.patch.dict(spatial.SEEDS, {"register": (spatial.SEEDS["register"][0], "0" * 63 + "1")}):
			with self.assertRaises(RuntimeError):
				spatial.read_seeds(ROOT)

	def test_runtime_evidence(self):
		for name in ("l2", "p2", "e1", "l3", "g3", "ta2", "ex"):
			path = RUNTIME / f"rollergames-{name}-service-tests.json"
			evidence = load_json(path)
			self.assertEqual(validate_against_schema(evidence, ROOT / "schemas/evidence.schema.json", str(path)), [])
			self.assertEqual(evidence["machine_ids"], [MACHINE])
			self.assertEqual(evidence["driver_ids"], [f"rollr_{name}"])
			for run in evidence["runtime"]["raw_runs"]:
				scenario = ROOT / run["scenario_path"]
				self.assertEqual(
					validate_against_schema(load_json(scenario), ROOT / "schemas/harness-scenario.schema.json", str(scenario)), [],
				)
		baseline = load_json(RUNTIME / "rollergames-l2-service-tests.json")["runtime"]["observations"]
		self.assertEqual(
			baseline["runs"]["coil-test"]["ordered_solenoid_on_sequence"],
			[address for a in range(1, 9) for address in (a, a + 24)] + list(range(9, 23)),
		)
		self.assertIn("25 = SKATE 'S' / O6 2S", baseline["runs"]["switch-levels"]["note"])
		# Sequence positions are not the ROM's step numbers; the lower row carries those.
		self.assertIn("2:25 = FLASH 1 / OS O1 'C' SIDE", baseline["runs"]["coil-test"]["note"])
		self.assertIn("20:12 = A/C SELECT / OS 12", baseline["runs"]["coil-test"]["note"])
		self.assertIn("9 = TRACK 13", baseline["runs"]["single-lamps"]["note"])
		for name in ("p2", "l3", "ta2"):
			runs = load_json(RUNTIME / f"rollergames-{name}-service-tests.json")["runtime"]["observations"]["runs"]
			for test in ("coil-test", "single-lamps", "switch-levels"):
				self.assertIn("Every pairing and both display rows are identical", runs[test]["note"])
		german = load_json(RUNTIME / "rollergames-g3-service-tests.json")["runtime"]["observations"]["runs"]
		self.assertEqual(german["coil-test"]["ordered_solenoid_on_sequence"], baseline["runs"]["coil-test"]["ordered_solenoid_on_sequence"])
		self.assertIn("SPULEN TEST", german["coil-test"]["note"])
		e1 = load_json(RUNTIME / "rollergames-e1-service-tests.json")["runtime"]["observations"]["runs"]
		self.assertIn("15 = UPPER KICKBACK 2 / O6 1S against UNUSED / O6 1S", e1["switch-levels"]["note"])
		self.assertIn("lower row shows after 04", baseline["runs"]["single-lamps"]["note"])
		ex_record = load_json(RUNTIME / "rollergames-ex-service-tests.json")["runtime"]
		ex = ex_record["observations"]["runs"]
		self.assertIn("U26 ROM FAILURE", ex["init"]["note"])
		self.assertIn("EXPERIMENTAL 3 / ID O1 1/23/91", ex["switch-levels"]["note"])
		# The stopped search's fourteen Advance presses count with the one that entered the tests.
		self.assertEqual([run["self_test_pulses"] for run in ex_record["raw_runs"]], [0, 15])

	def test_variant_comparison_covers_both_rows(self):
		sys.path.insert(0, str(ROOT / "tools"))
		import rollergames_runtime_evidence as runtime

		identical = "Every pairing and both display rows are identical"
		cases = {
			"coil-test": ([{"address": 1, "display": "OUTHOLE", "designator": "OS O1 'A' SIDE"}], "designator"),
			"single-lamps": ([{"address": 9, "display": "TRACK 13", "lower": "O4 O9"}], "lower"),
			"switch-levels": ([{"address": 15, "upper": "UNUSED", "lower": "O6 1S"}], "lower"),
		}
		for name, (reference, field) in cases.items():
			self.assertIn(identical, runtime.differences(name, copy.deepcopy(reference), reference), name)
			for changed in (field, "display" if name != "switch-levels" else "upper"):
				mutated = copy.deepcopy(reference)
				mutated[0][changed] += " X"
				self.assertNotIn(identical, runtime.differences(name, mutated, reference), (name, changed))
		self.assertEqual(runtime.designator_number("O4 1S", 4), 15)
		self.assertEqual(runtime.designator_number("O4 6O", 4), 60)
		with self.assertRaises(RuntimeError):
			runtime.designator_number("O6 1S", 4)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs not configured")
	def test_runtime_checks_reject_altered_runs(self):
		sys.path.insert(0, str(ROOT / "tools"))
		import rollergames_runtime_evidence as runtime

		folder = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / runtime.RUNTIME_RELATIVE
		coil = runtime.load_run(folder, "rollr_l2", "coil-test")
		steps = runtime.coil_test(coil)
		self.assertTrue(set(range(25, 33)) <= set(runtime.relay_held(coil, steps)))
		# A C-side pulse that outlasts its relay span, and a pulse during the relay's own step, both fail.
		flash = next(step for step in steps if step["address"] == 25)
		relay_step = next(step for step in steps if step["address"] == 12)
		for address, at in ((25, flash["time_s"]), (13, relay_step["time_s"])):
			mutated = copy.deepcopy(coil)
			if address == 25:
				event = next(e for e in mutated["events"] if e["event"] == "solenoid" and e["number"] == 25 and not e["state"] and e["time_s"] > at)
				event["time_s"] += 2.0
			else:
				mutated["events"].append({"event": "solenoid", "number": 13, "state": 1, "time_s": at + 0.01})
				mutated["events"].append({"event": "solenoid", "number": 13, "state": 0, "time_s": at + 0.05})
				mutated["events"].sort(key=lambda e: e["time_s"])
			with self.assertRaises(RuntimeError, msg=address):
				runtime.relay_held(mutated, steps)
		lamps = runtime.load_run(folder, "rollr_l2", "single-lamps")
		self.assertEqual([pair["designator"] for pair in runtime.single_lamps(lamps)], list(range(1, 65)))
		# A designator the lower row does not show, and a lamp that never goes off, both fail.
		mutated = copy.deepcopy(lamps)
		for event in mutated["events"]:
			if event["event"] == "display" and event.get("index") == 1 and event["time_s"] > 0 and runtime.normalized(runtime.decode_alpha(event["segments"])) == "O4 O9":
				event["segments"] = next(
					e["segments"] for e in lamps["events"]
					if e["event"] == "display" and e.get("index") == 1 and runtime.normalized(runtime.decode_alpha(e["segments"])) == "O4 1O"
				)
		with self.assertRaises(RuntimeError):
			runtime.single_lamps(mutated)
		mutated = copy.deepcopy(lamps)
		mutated["events"] = [e for e in mutated["events"] if not (e["event"] == "lamp" and e["number"] == 9 and not e["state"])]
		with self.assertRaises(RuntimeError):
			runtime.single_lamps(mutated)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX extraction not configured")
	def test_placements_come_from_the_named_files(self):
		sys.path.insert(0, str(ROOT / "tools"))
		import curate_rollergames as curator

		seed = load_json(ROOT / "tools/seeds/williams/rollergames-1990-geometry.json")
		extraction = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "williams/rollergames-1990/extracted"
		curator.verify_placements(seed, extraction)
		outhole = next(index for index, p in enumerate(seed["placements"]) if p["anchor"] == "Drain" and p["group"] == SWITCH)
		for field, value in (("raw_x", 0), ("file", "gameitems/Light.Light45.json"), ("x", 0.5)):
			mutated = copy.deepcopy(seed)
			mutated["placements"][outhole][field] = value
			with self.assertRaises(ValueError, msg=field):
				curator.verify_placements(mutated, extraction)
		mutated = copy.deepcopy(seed)
		mutated["insert_overlays"][0]["raw_y"] = 0
		with self.assertRaises(ValueError):
			curator.verify_placements(mutated, extraction)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs not configured")
	def test_runtime_evidence_matches_retained_runs(self):
		subprocess.run(
			[sys.executable, "-B", str(ROOT / "tools/rollergames_runtime_evidence.py"), "--check"],
			cwd=ROOT, check=True, capture_output=True, text=True,
		)


if __name__ == "__main__":
	unittest.main()

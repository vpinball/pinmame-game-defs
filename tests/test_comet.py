"""Comet's semantic, provenance, runtime and promotion gates."""
from __future__ import annotations

import copy
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine
import curate_comet as curator
import comet_data as data
import comet_spatial as spatial
import playfield_register
import summarize_comet_runtime as summary

MACHINE_ID = "williams.comet.1985"
DRIVERS = {"comet_l4", "comet_l5"}
UNUSED_SWITCHES = set(range(51, 65))
BACKBOX_LAMPS = {*range(1, 9), 58}
FLASH_LAMPS = {f"flasher.{name}.emitter.{n}" for name in ("corkscrew", "cycle-jump") for n in (1, 2)}
ILLUMINATION = {f"gi.general-illumination.emitter.{n}" for n in range(1, 30)}
BELOW_THE_BOARD = {"switch.lane-change-right-flipper.sensor.1", "switch.playfield-tilt.sensor.1"}


def _roots() -> dict[str, Path] | None:
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(n) for n in names):
		return None
	return {n: Path(os.environ[n]) for n in names}


class CometTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"] if i["binding"]["group"] == "pinmame.input.switch"}
		cls.dips = {i["binding"]["device"]: i for i in cls.definition["inputs"] if i["binding"]["group"] == "pinmame.input.dip"}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}
		cls.runtime = load_json(ROOT / curator.RUNTIME)

	def placements(self, item: dict) -> list[tuple[float, float]]:
		return [(p["x"], p["y"]) for p in item["spatial"]["placements"]]

	def test_identity_drivers_catalog_and_no_stale_stub(self):
		m = self.definition["machine"]
		self.assertEqual((MACHINE_ID, "Comet", "Williams", 1985, "540", 548, "Gryd3-MLqjd"),
		                 (m["id"], m["name"], m["manufacturer"], m["year"], m["model_number"], m["ipdb_id"], m["opdb_id"]))
		by_id = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(by_id))
		self.assertNotIn("clone_of", by_id["comet_l5"])
		self.assertEqual("comet_l5", by_id["comet_l4"]["clone_of"])
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in by_id.values()))
		self.assertEqual({"platform": "pinmame.system-11", "hardware_generation": "0x800", "inversion_applied_by_emulator": True}, self.definition["controller"])
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual(DRIVERS, {d["id"] for d in catalog["drivers"] if d.get("machine_id") == MACHINE_ID})
		for path in (ROOT / "machines/stubs").rglob("*.json"):
			self.assertFalse(DRIVERS & {d["id"] for d in load_json(path)["drivers"]}, path)

	def test_full_address_enumeration(self):
		self.assertEqual({-7, -6, -5, -4, *range(1, 65), *range(81, 89)}, set(self.switches))
		self.assertEqual({0}, set(self.dips))
		self.assertEqual(set(range(1, 65)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		self.assertEqual(UNUSED_SWITCHES, {a for a in range(1, 65) if self.switches[a]["availability"] == "unused"})
		self.assertEqual({5}, {a for a in range(1, 65) if self.switches[a]["availability"] == "optional"})
		self.assertEqual({81, 83, 85, 86, 87, 88}, {a for a in range(81, 89) if self.switches[a]["availability"] == "unused"})
		for address in range(1, 51):
			self.assertIs(False, self.switches[address]["normally_closed"], address)
		self.assertEqual({57: "unused"}, {a: lamp["availability"] for a, lamp in self.lamps.items() if lamp["availability"] != "used"})

	def test_switch_names_wiring_and_flipper_copy(self):
		expected = {1: "Plumb Bob Tilt", 9: "Corkscrew Rollover", 19: "Corkscrew Lower Gate", 28: "COMET Ramp Exit (Upper Gate)", 29: "Dummy Drop Target",
		            30: "Lane Change (Right Flipper)", 45: "Outhole", 49: "Playfield Tilt", 50: "COMET Ramp Entrance (Lower Gate)"}
		for address, label in expected.items():
			self.assertEqual(label, self.switches[address]["label"], address)
		self.assertIn("drive 82, not 30", self.switches[30]["physical"]["notes"])
		relationships = {(r["source"], r["destination"], r["kind"]) for r in self.definition["relationships"]}
		self.assertIn(("switch.flipper-column-82", self.switches[30]["id"], "direct"), relationships)
		self.assertFalse(any(r["source"] == "switch.flipper-column-84" for r in self.definition["relationships"]))
		self.assertEqual({45}, {a for a, s in self.switches.items() if s.get("initial_active")})

	def test_ramp_gates_sit_at_their_own_ends(self):
		"""28 is the exit on the right wall and 50 the mouth; the manual's list and drawing exchange the names."""
		(exit_x, _), (mouth_x, _) = self.placements(self.switches[28])[0], self.placements(self.switches[50])[0]
		self.assertGreater(exit_x, 0.9)
		self.assertTrue(0.4 < mouth_x < 0.6)
		checks = load_json(ROOT / curator.CALLOUTS)["checks"]
		self.assertEqual(("50", "28"), tuple(checks[self.switches[a]["id"] + ".sensor.1"]["label"] for a in (28, 50)))
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertEqual([self.switches[50]["id"], self.switches[28]["id"]], mechanisms["mech.comet-ramp"]["sensors"])
		self.assertEqual([self.switches[19]["id"], self.switches[9]["id"]], mechanisms["mech.corkscrew"]["sensors"])

	def test_special_solenoids_follow_their_switches(self):
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "pulse"}
		for switch, coil in {47: 17, 48: 18, 40: 19, 41: 20, 42: 21}.items():
			self.assertIn((self.switches[switch]["id"], self.solenoids[coil]["id"]), relationships)
			self.assertEqual(self.placements(self.switches[switch]), self.placements(self.solenoids[coil]))
		self.assertLess(self.placements(self.switches[41])[0][0], self.placements(self.switches[42])[0][0])
		self.assertLess(self.placements(self.switches[40])[0][1], self.placements(self.switches[42])[0][1])

	def test_output_identities_and_fitment(self):
		kinds = {a: (o["kind"], o["availability"]) for a, o in self.solenoids.items()}
		expected = {**{a: ("coil", "used") for a in (1, 2, 3, 6, 15, 16, *range(17, 22))}, **{a: ("flasher", "used") for a in (4, 5, 7, 8, 9, 10)},
		            11: ("gi", "used"), 13: ("relay", "used"), 23: ("relay", "used"), 12: ("coil", "optional"), 14: ("coil", "unused"), 22: ("coil", "unused"),
		            **{a: ("virtual", "used") for a in range(45, 49)}, **{a: ("virtual", "unused") for a in (*range(24, 45), *range(49, 65))}}
		self.assertEqual(expected, kinds)
		self.assertTrue(all(self.solenoids[a]["physical"]["quantity"] == 2 for a in (4, 5, 7, 8, 9, 10)))
		self.assertEqual({"cabinet_or_service"}, {self.solenoids[a]["spatial"]["reason"] for a in (7, 8, 9, 10, 12, 13, 15, 16, 23)})
		for coil, bulb in zip((19, 20, 21), self.placements(self.solenoids[11])[:3], strict=True):
			for a, b in zip(self.placements(self.solenoids[coil])[0], bulb, strict=True):
				self.assertAlmostEqual(a, b, delta=0.006)
		self.assertEqual(29, len(self.placements(self.solenoids[11])))
		self.assertNotIn("part_number", self.solenoids[11]["physical"])
		self.assertEqual("validated", self.solenoids[11]["spatial"]["status"])
		self.assertNotIn("quantity", self.solenoids[11]["physical"])
		self.assertIn("pia1ca2_w", self.solenoids[22]["physical"]["notes"])
		self.assertIn("turns that illumination off", self.solenoids[11]["physical"]["notes"])
		self.assertIn("Public 1 turns the backbox insert illumination off", self.solenoids[13]["physical"]["notes"])
		for address, lamp in self.lamps.items():
			self.assertEqual("no fitted lamp" if address == 57 else "backbox" if address in BACKBOX_LAMPS else "playfield", lamp["physical"]["location"], address)

	def test_the_one_million_sign_is_lamp_59(self):
		"""Both sockets are on column 8, row 3; 57 is row 1 and keeps its published identifier without a bulb."""
		sign, spare = self.lamps[59], self.lamps[57]
		self.assertEqual(("lamp.one-million-fitment-unresolved", "One Million (Cycle Jump Sign)", 2), (sign["id"], sign["label"], sign["physical"]["quantity"]))
		self.assertEqual(("YEL-GRY", "RED-ORN"), (sign["wiring"]["drive_wire"], sign["wiring"]["return_wire"]))
		self.assertEqual("lamp.one-million-cycle-jump-sign", spare["id"])
		self.assertEqual("unused", spare["spatial"]["reason"])
		(left, _), (right, _) = self.placements(sign)
		ring = self.placements(self.switches[27])[0]
		self.assertLess(left, right)
		self.assertTrue(all(y < ring[1] for _, y in self.placements(sign)))

	def test_displays_and_mechanisms(self):
		displays = {d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]}
		self.assertEqual([2, 3, 0, 1], [displays[f"display.player-{n}"][0] for n in range(1, 5)])
		self.assertEqual(set(range(8)), {v[0] for v in displays.values()})
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertEqual([self.switches[a]["id"] for a in (25, 26, 27)], mechanisms["mech.cycle-jump"]["sensors"])
		self.assertEqual([], self.definition["conflicts"])

	def test_runtime_summary_records_every_claim(self):
		observations = self.runtime["runtime"]["observations"]
		self.assertEqual({str(n): n for n in range(1, 17)}, observations["physical_service_solenoid_to_public"])
		closures = observations["runs"]["switch-test-l5"]["named_action_observations"]
		self.assertEqual(list(range(1, 65)), [c["input_address"] for c in closures])
		for closure in closures:
			shown = "".join(r["interpreted_text"] for r in closure["display_responses"]).strip()
			self.assertEqual(f"{closure['input_address']:02d}" if closure["input_address"] <= 50 else "", shown)
		self.assertEqual({n for n, (game, _s) in summary.RUNS.items() if game == "comet_l5"}, set(observations["runs"]))
		l4 = load_json(ROOT / curator.RUNTIME_L4)["runtime"]
		self.assertEqual("comet_l4", l4["game"])
		self.assertEqual({str(n): n for n in range(1, 17)}, l4["observations"]["physical_service_solenoid_to_public"])
		for source_id, path in ((curator.RUNTIME_SOURCE, curator.RUNTIME), (curator.RUNTIME_L4_SOURCE, curator.RUNTIME_L4)):
			self.assertEqual(curator.sha256(ROOT / path), self.sources[source_id]["sha256"])

	def test_sources_excerpts_and_gate(self):
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual(data.MANUAL_SHA256, self.sources[curator.MANUAL]["sha256"])
		self.assertEqual(9, len(self.sources[curator.MANUAL]["excerpts"]))
		cited = {e["path"] for s in self.sources.values() for e in s.get("excerpts", [])}
		self.assertEqual({p.relative_to(ROOT).as_posix() for p in (ROOT / curator.EXCERPTS).glob("*.md")}, cited)
		self.assertTrue(all(e["reviewed"] for s in self.sources.values() for e in s.get("excerpts", [])))
		self.assertTrue(self.sources[curator.SCRIPT]["known_working"])
		self.assertEqual({"status": "partial", "missing": ["spatial_placement"]},
		                 {k: self.definition["coverage"][k] for k in ("status", "missing")})

	def test_spatial_placements_and_callout_check(self):
		report = load_json(ROOT / curator.REPORT)
		check = report["callout_check"]
		self.assertEqual((107, 107, {}), (check["validated"], check["checked"], check["not_validated"]))
		self.assertEqual([], report["unplaced"])
		seed = load_json(ROOT / curator.CALLOUTS)
		self.assertEqual({}, seed["measurements"])
		self.assertEqual({"switch.lane-change-right-flipper.sensor.1", *(f"{self.lamps[59]['id']}.emitter.{n}" for n in (1, 2))}, set(seed["excluded_checks"]))
		placements = [p for r in report["located"] for p in r["placements"]]
		sign = {f"{self.lamps[59]['id']}.emitter.{n}" for n in (1, 2)}
		self.assertEqual(sign, {p["id"] for p in placements if p["provenance"]["status"] != "validated"})
		self.assertEqual("observed", self.lamps[59]["spatial"]["status"])
		self.assertEqual("pinmame-spatial-blockers", report["format"])
		self.assertEqual(sign, {name for blocker in report["blockers"] for name in blocker["placements"]})
		self.assertTrue(all("Resolution path: " in blocker["reason"] for blocker in report["blockers"]))
		self.assertEqual(len(placements), len({p["id"] for p in placements}))

	def test_photo_register_measures_the_lamps_and_every_open_hole(self):
		register = load_json(ROOT / spatial.REGISTER)
		result = spatial.evaluate(register, load_json(ROOT / curator.GEOMETRY))
		lamps = {f"{self.lamps[n]['id']}.emitter.1" for n in curator.ANCHORS["lamp"]}
		self.assertEqual(lamps | FLASH_LAMPS | ILLUMINATION | BELOW_THE_BOARD, set(result["positions"]))
		for identifier, item in result["positions"].items():
			if identifier not in BELOW_THE_BOARD:
				self.assertLess(max(c["offset"] for c in item["checks"] if "page" in c), 0.01, identifier)
				self.assertTrue(item["enclosed"] and any(c.get("enclosed") for c in item["checks"]), identifier)
		self.assertFalse(result["positions"]["switch.playfield-tilt.sensor.1"]["enclosed"])
		filled = {hole["position"] for hole in register["open_holes"] if "position" in hole}
		sockets = ILLUMINATION - {f"gi.general-illumination.emitter.{n}" for n in (1, 2, 3)} | FLASH_LAMPS
		self.assertEqual(sockets, filled & (ILLUMINATION | FLASH_LAMPS))
		self.assertEqual(30, len(sockets))
		moved = copy.deepcopy(register)
		moved["pages"]["table-playfield"]["reads"]["gi-12"]["pixel"][0] += 120
		with self.assertRaises(ValueError):
			playfield_register.evaluate(moved, spatial.object_points(load_json(ROOT / curator.GEOMETRY)))

	def test_photographs_see_the_modelled_sign(self):
		register, sign = load_json(ROOT / spatial.REGISTER), load_json(ROOT / spatial.SIGN)
		result = spatial.evaluate(register, load_json(ROOT / curator.GEOMETRY))
		self.assertEqual(3, len(spatial.sign_check(sign, result)["photos"]))
		self.assertEqual(self.placements(self.lamps[59]), spatial.sign_sockets(sign))
		moved = copy.deepcopy(sign)
		for end in ("left", "right"):
			moved["face"][end][1] += 0.05
		with self.assertRaisesRegex(RuntimeError, "from the modelled one"):
			spatial.sign_check(moved, result)
		moved = copy.deepcopy(sign)
		photo = next(iter(moved["photos"].values()))
		photo["reads"][next(iter(photo["controls"]))][0] += 40
		with self.assertRaisesRegex(RuntimeError, "from its image"):
			spatial.sign_check(moved, result)

	def test_mesh_centre_applies_the_primitive_transform(self):
		primitive = {"size": {"x": 2, "y": 1, "z": 1}, "position": {"x": 100, "y": 50, "z": 0}, "rot_and_tra": [0, 0, 90, 0, 0, 0, 0, 0, 0]}
		with tempfile.TemporaryDirectory() as tmp:
			mesh = Path(tmp) / "mesh.obj"
			mesh.write_text("v 0 0 0\nv 10 0 0\nv 10 4 0\n", encoding="utf-8")
			self.assertEqual((98.0, 60.0), curator.mesh_centre(primitive, mesh))
			primitive["rot_and_tra"] = [90, 0, 0, 0, 0, 0, 0, 0, 0]
			self.assertEqual((110.0, 50.0), curator.mesh_centre(primitive, mesh))

	def test_curator_is_deterministic_and_guards_drift(self):
		with mock.patch("builtins.print"):
			curator.check(ROOT)
		with tempfile.TemporaryDirectory() as tmp:
			copy_root = Path(tmp)
			for relative in [curator.EXCERPTS, curator.RUNTIME, curator.RUNTIME_L4, curator.KNOWLEDGE_SEED, curator.GEOMETRY, curator.CALLOUTS, spatial.REGISTER, spatial.SIGN, Path("schemas"), Path("controllers")]:
				source, target = ROOT / relative, copy_root / relative
				target.parent.mkdir(parents=True, exist_ok=True)
				(shutil.copytree if source.is_dir() else shutil.copyfile)(source, target)
			excerpt = copy_root / curator.EXCERPTS / "switch-matrix.md"
			excerpt.write_bytes(excerpt.read_bytes() + b"\n")
			with self.assertRaisesRegex(RuntimeError, "excerpt missing or changed"):
				curator.products(copy_root)

	def test_data_tables_are_complete(self):
		self.assertEqual(set(range(1, 65)), set(data.SWITCHES) | data.UNUSED_SWITCHES)
		self.assertEqual(set(range(1, 23)), set(data.SOLENOIDS))
		for name, rows in (("switch-matrix.md", data.SWITCHES), ("lamp-matrix.md", data.LAMPS)):
			matrix = (ROOT / curator.EXCERPTS / name).read_text(encoding="utf-8")
			for address, row in rows.items():
				self.assertIn(f"{row[1]} — {address} ", matrix + " ", address)
		lists = (ROOT / curator.EXCERPTS / "location-parts-lists.md").read_text(encoding="utf-8")
		for address, row in data.SWITCHES.items():
			self.assertIn(f"| {address} | {row[3]} | {row[2]} |", lists, address)
		table = (ROOT / curator.EXCERPTS / "solenoid-table.md").read_text(encoding="utf-8")
		for address, (function, sol_type, wire, _cpu, _field, transistor, _part) in data.SOLENOIDS.items():
			self.assertRegex(table, rf"\| \*?{address:02d} \| {function} \| {sol_type} \| {wire} \|.*\| {transistor} \|")


@unittest.skipIf(_roots() is None, "external evidence roots not configured")
class CometRetainedEvidenceTests(unittest.TestCase):
	def run_file(self, name: str) -> dict:
		return load_json(_roots()["PINMAME_REVIEW_ARTIFACTS_ROOT"] / MACHINE_ID / "harness" / name / "run.json")

	def test_retained_evidence_reproduces(self):
		with mock.patch("builtins.print"):
			curator.verify_evidence(ROOT)

	def test_verification_needs_the_seeds_and_the_table_bounds(self):
		geometry = load_json(ROOT / curator.GEOMETRY)
		with tempfile.TemporaryDirectory() as tmp:
			for loader in (curator.load_geometry, curator.load_callouts, curator.load_photographs):
				with self.assertRaisesRegex(RuntimeError, "seed is missing"):
					loader(Path(tmp))
		for part, key in (("bounds", "right"), ("playfield", "width")):
			broken = copy.deepcopy(geometry)
			broken[part][key] += 10
			with mock.patch.object(curator, "load_geometry", return_value=broken), self.assertRaisesRegex(RuntimeError, "bounds disagree"):
				curator.verify_evidence(ROOT)

	def test_verification_rejects_moved_placements(self):
		broken = load_json(ROOT / curator.GEOMETRY)
		lamps = broken["anchors"]["lamp"]
		lamps["10"], lamps["64"] = lamps["64"], lamps["10"]
		with mock.patch.object(curator, "load_geometry", return_value=broken), self.assertRaisesRegex(RuntimeError, "anchors disagree"):
			curator.verify_evidence(ROOT)
		original = load_json(ROOT / curator.CALLOUTS)
		broken = copy.deepcopy(original)
		del broken["excluded_checks"]["switch.lane-change-right-flipper.sensor.1"]
		with mock.patch.object(curator, "load_callouts", return_value=broken), self.assertRaisesRegex(RuntimeError, "seed disagrees"):
			curator.verify_evidence(ROOT)
		broken = copy.deepcopy(original)
		next(iter(broken["pages"].values()))["reads"][0]["pixel"][0] += 70
		region = copy.deepcopy(original)
		region["pages"]["pdf-25-switch-locations"]["reads"][0]["region"] = "backbox"
		control = copy.deepcopy(original)
		control["pages"]["pdf-26-lamp-locations"]["controls"][0]["xy"][0] += 0.1
		for value in (broken, region, control):
			with mock.patch.object(curator, "load_callouts", return_value=value), self.assertRaisesRegex(RuntimeError, "seed disagrees"):
				curator.verify_evidence(ROOT)
		for name in ("rampexitgate_prim", "rampgate_prim"):
			broken = load_json(ROOT / curator.GEOMETRY)
			broken["objects"][name].update(method="position", x=0.0, y=0.0)
			with mock.patch.object(curator, "load_geometry", return_value=broken), self.assertRaisesRegex(RuntimeError, f"object drifted: {name}"):
				curator.verify_evidence(ROOT)

	def test_verification_rejects_changed_photograph_seeds(self):
		original = curator.load_photographs(ROOT)
		for change, message in (
			(lambda p: p["register"]["pages"]["bare-top"]["reads"]["gi-12"]["pixel"].__setitem__(0, 1.0), "no reader measured"),
			(lambda p: p["register"]["pages"]["bare-top"]["image"].__setitem__("sha256", "1" * 64), "picture missing or changed"),
			(lambda p: p["sign"]["face"].__setitem__("top", 200), "sign mesh drifted"),
			(lambda p: p["register"]["retained_artifacts"].__setitem__("manifest_sha256", "1" * 64), "photo reads changed"),
		):
			broken = copy.deepcopy(original)
			change(broken)
			with mock.patch.object(curator, "load_photographs", return_value=broken), self.assertRaisesRegex(RuntimeError, message):
				curator.verify_evidence(ROOT)

	def test_reversed_switch_states_are_rejected(self):
		broken = copy.deepcopy(self.run_file("gameplay-l5"))
		for row in (*broken["steps"], *(e for e in broken["events"] if e["event"] == "switch")):
			if 46 in (row.get("switch"), row.get("number")) and "state" in row:
				row["state"] = 1 - row["state"]
		with self.assertRaisesRegex(RuntimeError, "closes the plunger switch 46"):
			summary.gameplay(broken)
		runs = _roots()["PINMAME_REVIEW_ARTIFACTS_ROOT"] / MACHINE_ID / "harness"
		with self.assertRaisesRegex(RuntimeError, "scenario's switch actions"):
			summary.raw_run(runs, "gameplay-l5", "comet_l5", "comet-l5-gameplay.json", broken)

	def test_solenoid_13_must_fall_before_the_plunge(self):
		broken = copy.deepcopy(self.run_file("gameplay-l5"))
		events = broken["events"]
		closed = next(k for k, e in enumerate(events) if e["event"] == "switch" and (e["number"], e["state"]) == (46, 1))
		fall = next(k for k, e in enumerate(events) if k > closed and e["event"] == "solenoid" and (e["number"], e["state"]) == (13, 0))
		opened = next(k for k, e in enumerate(events) if e["event"] == "switch" and (e["number"], e["state"]) == (46, 0))
		self.assertLess(fall, opened)
		late = copy.deepcopy(broken)
		late["events"][fall]["time_s"] = events[opened]["time_s"] + 0.001
		with self.assertRaisesRegex(RuntimeError, "before the plunge"):
			summary.gameplay(late)
		moved = copy.deepcopy(broken)
		moved["events"][closed]["step"] = events[opened]["step"]
		with self.assertRaisesRegex(RuntimeError, "belong to the steps"):
			summary.gameplay(moved)
		event = events.pop(fall)
		event["time_s"] = events[opened - 1]["time_s"]
		events.insert(opened, event)
		with self.assertRaisesRegex(RuntimeError, "before the plunge"):
			summary.gameplay(broken)

	def test_gameplay_claims_fail_on_mutation(self):
		run = self.run_file("gameplay-l5")
		broken = copy.deepcopy(run)
		for snapshot in broken["snapshots"]:
			for watched in snapshot["watched_switches"]:
				if watched["number"] == 30:
					watched["state"] = 0
		with self.assertRaisesRegex(RuntimeError, "82 copies into 30"):
			summary.gameplay(broken)
		broken = copy.deepcopy(run)
		for step in broken["steps"]:
			if step.get("switch") == 49:
				step["transitions"]["solenoids"] = [t for t in step["transitions"]["solenoids"] if t["number"] != 23]
		with self.assertRaisesRegex(RuntimeError, "drops the game-on enable"):
			summary.gameplay(broken)

	def test_scoring_and_lamp_claims_fail_on_mutation(self):
		broken = copy.deepcopy(self.run_file("million-l5"))
		broken["events"] = [e for e in broken["events"] if not (e["event"] == "lamp" and e["number"] == 59)]
		with self.assertRaisesRegex(RuntimeError, "57 and 59 switch together"):
			summary.million(broken)
		# exchange the switches the probes drove and keep every label
		for name, check, (first, second) in (("ramp-order-l5", summary.ramp_order, (28, 50)), ("corkscrew-order-l5", summary.corkscrew_order, (9, 19))):
			run = self.run_file(name)
			check(run)
			swap = {first: second, second: first}
			for steps_only in (True, False):
				broken = copy.deepcopy(run)
				for step in broken["steps"]:
					step["switch"] = swap.get(step.get("switch"), step.get("switch"))
				if not steps_only:
					for event in broken["events"]:
						if event["event"] == "switch":
							event["number"] = swap.get(event["number"], event["number"])
				with self.assertRaisesRegex(RuntimeError, "closes the switch it names" if steps_only else "drives the switch it names"):
					check(broken)
			broken = copy.deepcopy(run)
			for event in broken["events"]:
				if event["event"] == "switch" and event["number"] in swap:
					event["time_s"] *= 3
			with self.assertRaisesRegex(RuntimeError, "follows"):
				check(broken)

	def test_solenoid_test_must_wrap_and_13_must_drop_on_the_plunger_switch(self):
		broken = copy.deepcopy(self.run_file("solenoid-test-l5"))
		dropped = summary.step_snapshots(broken)[-3:]
		broken["steps"] = broken["steps"][:-3]
		broken["snapshots"] = [snapshot for snapshot in broken["snapshots"] if snapshot not in dropped]
		with self.assertRaisesRegex(RuntimeError, "wrap to 01"):
			summary.solenoid_test(broken, "L-5")
		broken = copy.deepcopy(self.run_file("gameplay-l5"))
		for step in broken["steps"]:
			if step["label"] == "ball 1 on the plunger switch":
				step["transitions"]["solenoids"] = [t for t in step["transitions"]["solenoids"] if t["number"] != 13]
		with self.assertRaisesRegex(RuntimeError, "13 drops when the served ball"):
			summary.gameplay(broken)

	def test_credit_award_claim_fails_on_mutation(self):
		broken = copy.deepcopy(self.run_file("special-award-l5"))
		for step in broken["steps"]:
			step["transitions"]["solenoids"] = [t for t in step["transitions"]["solenoids"] if t["number"] != 12]
		with self.assertRaisesRegex(RuntimeError, "token-dispenser output 12"):
			summary.special_award(broken)

	def test_switch_test_claim_fails_on_mutation(self):
		broken = copy.deepcopy(self.run_file("switch-test-l5"))
		for snapshot in broken["snapshots"]:
			snapshot["active_solenoids"] = [s for s in snapshot["active_solenoids"] if s != 19]
		with self.assertRaisesRegex(RuntimeError, "drove specials"):
			summary.switch_test(broken)


if __name__ == "__main__":
	unittest.main()

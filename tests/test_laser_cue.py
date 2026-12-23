from __future__ import annotations

import copy
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_against_schema, validate_machine

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_laser_cue as curator  # noqa: E402
import laser_cue_runtime_evidence as runtime_evidence  # noqa: E402
import laser_cue_spatial as spatial  # noqa: E402

ROOT_VARIABLES = [
	"PINMAME_VPX_SOURCES_ROOT",
	"PINMAME_MANUALS_ROOT",
	"PINMAME_REVIEW_ARTIFACTS_ROOT",
	"PINMAME_SOURCE_ROOT",
	"PINMAME_VPX_SCRIPTS_ROOT",
	"PINMAME_ROM_LIBRARY_ROOT",
]


def tempdir():
	return tempfile.TemporaryDirectory(dir=os.environ.get("PINMAME_TEST_TMP_ROOT"))


class LaserCueCurationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.game = curator.build()
		by_group = lambda group, key: {d["binding"]["device"]: d for d in cls.game[key] if d["binding"]["group"] == group}
		cls.switches = by_group("pinmame.input.switch", "inputs")
		cls.dips = by_group("pinmame.input.dip", "inputs")
		cls.coils = by_group("pinmame.output.solenoid", "outputs")
		cls.lamps = by_group("pinmame.output.lamp", "outputs")

	def test_identity_drivers_and_catalog_claim(self):
		self.assertEqual({k: v for k, v in self.game["machine"].items() if k != "playfield"}, {
			"id": "williams.laser-cue.1984", "name": "Laser Cue", "manufacturer": "Williams", "year": 1984, "model_number": "520",
			"kind": "physical_pinball", "ipdb_id": 1414, "opdb_id": "GRvJV-MJ4bR"})
		self.assertEqual([(d["id"], d["physical_compatibility"]) for d in self.game["drivers"]], [("lsrcu_l2", "identical"), ("lsrcu_l3", "identical")])
		self.assertEqual(self.game["controller"], {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claims = [m for m in catalog["machines"] if m["id"] == curator.MACHINE_ID]
		self.assertEqual([(c["definition"], c["missing"], c["completion_score"]) for c in claims], [(curator.DEFINITION.as_posix(), ["spatial_placement"], 94)])
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID}, {"lsrcu_l2", "lsrcu_l3"})
		for directory in ["author-ready", "stubs"]:
			self.assertEqual(list((ROOT / "machines" / directory).glob("**/laser-cue*")), [])

	def test_every_legal_address_has_a_disposition(self):
		self.assertEqual(set(self.switches), {*range(-7, -2), *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.dips), {1, 2, *range(9, 25)})
		self.assertEqual(set(self.lamps), set(range(1, 97)))
		self.assertEqual(set(self.coils), {*range(1, 26), *range(45, 49), *range(51, 61)})
		disposition = lambda d: (d["kind"], d["availability"])
		self.assertEqual(disposition(self.switches[-3]), ("virtual", "optional"))
		unused = {13, 14, *range(44, 65)}
		for n in range(1, 65):
			expected = ("switch", "unused") if n in unused else ("virtual", "used") if n == 43 else ("switch", "used")
			self.assertEqual(disposition(self.switches[n]), expected, n)
			if expected == ("switch", "used"):
				self.assertIs(self.switches[n]["normally_closed"], False, n)
			else:
				self.assertNotIn("normally_closed", self.switches[n], n)
		self.assertEqual({n for n in range(1, 65) if self.switches[n].get("roles") == ["cabinet"]}, set(range(1, 9)))
		for n in range(81, 89):
			self.assertEqual(disposition(self.switches[n]), ("virtual", "used" if n in {82, 84} else "unused"), n)
		self.assertEqual([disposition(self.dips[n]) for n in (1, 2)], [("dip_switch", "used")] * 2)
		for n in range(9, 25):
			self.assertEqual(disposition(self.dips[n]), ("virtual", "optional"), n)
		for n in range(1, 97):
			self.assertEqual(disposition(self.lamps[n]), ("lamp", "used" if n <= 64 else "unused"), n)
		self.assertEqual({n for n in range(1, 65) if self.lamps[n].get("spatial", {}).get("reason") == "cabinet_or_service"}, set(range(1, 7)))
		coils = {n: disposition(d) for n, d in self.coils.items()}
		self.assertEqual({n for n, d in coils.items() if d == ("coil", "used")}, {*range(1, 8), *range(14, 21)})
		self.assertEqual({n for n, d in coils.items() if d == ("relay", "used")}, {11, 25})
		self.assertEqual({n for n, d in coils.items() if d == ("virtual", "used")}, {45, 46, 47, 48})
		self.assertEqual({n for n, d in coils.items() if d == ("virtual", "unused")}, {8, 9, 10, 12, 13, 21, 22, 23, 24, *range(51, 61)})

	def test_labels_and_wiring_follow_the_manual_with_disclosed_corrections(self):
		# The label states the ROM's audit role; the printed side is kept and the cabinet side is left open.
		self.assertEqual([self.switches[n]["label"] for n in (4, 5, 6)], [f"Coin Switch {n} (audited as {side} chute)" for n, side in ((4, "right"), (5, "center"), (6, "left"))])
		for n in (4, 6):
			self.assertIn("Which physical chute the harness connects is not settled", self.switches[n]["physical"]["notes"])
		self.assertIn("`LEFT COIN`", self.switches[4]["physical"]["notes"])
		self.assertIn("`RIGHT COIN`", self.switches[6]["physical"]["notes"])
		self.assertEqual(self.lamps[13]["label"], "Bonus Multiplier X7")
		self.assertEqual(self.lamps[17]["label"], "1st Rack")
		self.assertEqual(self.lamps[48]["label"], "Shoot Again (Playfield)")
		self.assertEqual(self.lamps[64]["label"], "8 Ball 100K")
		wiring = lambda d: tuple(d["wiring"][k] for k in ("drive_wire", "drive_connection", "return_wire", "return_connection"))
		self.assertEqual(wiring(self.switches[1]), ("GRN-BRN", "2J2-9", "WHT-BRN", "2J3-9"))
		self.assertEqual(wiring(self.switches[41]), ("GRN-BLU", "2J2-3", "WHT-BRN", "2J3-9"))
		self.assertEqual(wiring(self.lamps[1]), ("YEL-BRN", "2J5-8", "RED-BRN", "2J7-1"))
		self.assertEqual(wiring(self.lamps[64]), ("YEL-GRY", "2J5-2", "RED-GRY", "2J7-8"))
		# Row 19 prints row 18's driver pin.
		self.assertEqual(self.coils[18]["wiring"]["drive_connection"], "2P12-4, 8P3-18")
		self.assertEqual(self.coils[19]["wiring"]["drive_connection"], "2P12-3, 8P3-19")
		self.assertIn("Row 19 prints 2P12-4", self.coils[19]["physical"]["notes"])
		self.assertIn(curator.COILS, self.coils[19]["provenance"]["source_refs"])

	def test_drop_bank_directions_and_general_illumination(self):
		self.assertEqual([self.coils[n]["label"] for n in range(2, 8)], [*(f"Drop Target {n} Reset" for n in range(1, 6)), "Drop Target Bank Release"])
		for n in range(2, 7):
			self.assertIn(f"Raises drop target {n - 1} (switch {n + 31}) only", self.coils[n]["physical"]["notes"])
		self.assertIn("Drops all five targets at once", self.coils[7]["physical"]["notes"])
		self.assertIn("energizing 11 turns the general illumination off", self.coils[11]["physical"]["notes"])
		self.assertIn(curator.BOARDS, self.coils[11]["provenance"]["source_refs"])
		self.assertIn("the table lists no load for it", self.coils[8]["physical"]["notes"])
		self.assertIn("were not all resolved", self.coils[11]["physical"]["notes"])
		self.assertIn("Test 02 step 16 switches it off", self.coils[16]["physical"]["notes"])

	def test_displays_relationships_and_mechanisms(self):
		self.assertEqual({d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.game["displays"]}, {
			"display.player-1": (2, 1, 7), "display.player-2": (3, 9, 7), "display.player-3": (0, 21, 7), "display.player-4": (1, 29, 7),
			"display.ball-tens": (4, 0, 1), "display.ball-units": (5, 8, 1), "display.credit-tens": (6, 20, 1), "display.credit-units": (7, 28, 1)})
		number = {d["id"]: d["binding"]["device"] for key in ("inputs", "outputs") for d in self.game[key]}
		self.assertEqual({(number[r["source"]], number[r["destination"]], r["kind"]) for r in self.game["relationships"]}, {
			(41, 17, "direct"), (19, 18, "direct"), (18, 19, "direct"), (17, 20, "direct"), *((25, n, "relay_gated") for n in (*range(17, 21), *range(45, 49)))})
		mechanisms = {m["id"]: ({number[a] for a in m["actuators"]}, {number[s] for s in m["sensors"]}) for m in self.game["mechanisms"]}
		self.assertEqual(mechanisms, {
			"mech.outhole": ({1}, {9}), "mech.drop-target-bank": (set(range(2, 8)), set(range(33, 38))),
			"mech.left-kicker": ({17}, {41}), "mech.lower-jet-bumper": ({18}, {19}), "mech.upper-right-jet-bumper": ({19}, {18}), "mech.upper-left-jet-bumper": ({20}, {17}),
			"mech.right-flippers": ({45, 46}, {82}), "mech.left-flippers": ({47, 48}, {84})})

	def test_schema_validation_and_partial_gate(self):
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual(self.game["coverage"]["status"], "partial")
		self.assertEqual(self.game["coverage"]["missing"], ["spatial_placement"])
		self.assertEqual(self.game["conflicts"], [])
		self.assertEqual(validate_against_schema(load_json(ROOT / curator.RUNTIME), ROOT / "schemas/evidence.schema.json", curator.RUNTIME.as_posix()), [])

	def test_spatial_placements_and_blockers(self):
		report = load_json(ROOT / curator.REPORT)
		placed = {group: {p["address"] for p in report["placements"] if p["group"] == group} for group in ("switch", "lamp", "solenoid")}
		self.assertEqual(placed["switch"], {*range(9, 13), *range(15, 32), *range(33, 43)})
		self.assertEqual(placed["lamp"], set(range(7, 65)))
		self.assertEqual(placed["solenoid"], {*range(1, 8), *range(17, 21)})
		for address, devices in ((32, self.switches), (14, self.coils)):
			self.assertNotIn("spatial", devices[address])
			self.assertEqual(devices[address]["availability"], "used")
		point = lambda d: [(p["x"], p["y"]) for p in d["spatial"]["placements"]]
		self.assertEqual(point(self.switches[40]), [(0.113855, 0.033744)])
		self.assertEqual(point(self.lamps[33]), [(0.529365, 0.456395)])
		self.assertEqual(point(self.coils[20]), point(self.switches[17]))
		# Drop target 1 is the right end of the bank; the bank coil sits at the mean of the five.
		drops = [point(self.switches[n])[0] for n in range(33, 38)]
		self.assertEqual(drops, sorted(drops, reverse=True))
		self.assertAlmostEqual(point(self.coils[7])[0][0], sum(x for x, _ in drops) / 5, places=5)
		# Which of the kicker's two leaves feeds switch 41 is open, so it sits on the arm and claims no quantity.
		self.assertEqual(point(self.switches[41]), point(self.coils[17]))
		self.assertNotIn("quantity", self.switches[41]["physical"])
		self.assertEqual(len(report["supplementary_table_objects"]["kicker_leaf_switches"]), 2)
		self.assertTrue(any(b.startswith("Switch 41") for b in report["blockers"]))
		for key in ("inputs", "outputs"):
			for d in self.game[key]:
				for p in d.get("spatial", {}).get("placements", []):
					self.assertEqual(p["provenance"]["status"], "observed")
					self.assertTrue(0 <= p["x"] <= 1 and 0 <= p["y"] <= 1)

	def test_lamp_must_agree_with_the_light_bound_to_its_number(self):
		seed = spatial.read_seed(ROOT)
		spec = next(s for s in seed["specs"] if (s["group"], s["address"]) == ("lamp", 33))
		light = seed["objects"][spec["script_light"]]["fields"]
		light["timer_interval"] = 34
		with self.assertRaisesRegex(ValueError, "bound to lamp 34, not 33"):
			spatial.rows(seed)
		light["timer_interval"] = 33
		light["center"]["x"] += 1
		with self.assertRaisesRegex(ValueError, "is not on bulb"):
			spatial.rows(seed)

	def test_determinism_and_no_foreign_identity(self):
		curator.check(ROOT)
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), (ROOT / curator.SEED).read_bytes())
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), canonical_bytes(self.game))
		text = ((ROOT / curator.DEFINITION).read_text(encoding="utf-8") + (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8")).lower()
		for forbidden in ("pharo_l2", "pharaoh", "fpwr2_l2", "barra_l1"):
			self.assertNotIn(forbidden, text)
		# The two sibling manuals may support shared boards and coil parts, and nothing else.
		cited = {ref: {d["binding"]["device"] for key in ("inputs", "outputs") for d in self.game[key] if ref in d["provenance"]["source_refs"]} for ref in (curator.BOARDS, curator.COILS)}
		self.assertEqual(cited, {curator.BOARDS: {1, 2, 11}, curator.COILS: {*range(2, 8), 19}})

	def test_guard_refuses_author_ready_overwrite(self):
		with tempdir() as tmp:
			destination = Path(tmp) / curator.DEFINITION
			destination.parent.mkdir(parents=True, exist_ok=True)
			fake = copy.deepcopy(self.game)
			fake["coverage"]["status"] = "author_ready"
			destination.write_bytes(canonical_bytes(fake))
			with self.assertRaisesRegex(RuntimeError, "author-ready"):
				curator.guard_destination(Path(tmp))

	def test_external_verification_skips_when_unset_and_verifies_when_set(self):
		with patch.dict(os.environ, {}, clear=False):
			for var in ROOT_VARIABLES:
				os.environ.pop(var, None)
			curator.verify_external(ROOT)
		if any(os.environ.get(var) for var in ROOT_VARIABLES):
			curator.verify_external(ROOT)
			review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
			if review:
				runtime_evidence.check(Path(review), ROOT)

	def test_ball_sequence_is_documented_from_the_run_and_the_flyer(self):
		run = load_json(ROOT / curator.RUNTIME)["runtime"]["observations"]["runs"]["order"]
		labels = [a["label"] for a in run["named_action_observations"]]
		self.assertIn("ball 4 flashing: drop target 5 (switch 37) down out of order: solenoids [4, 6]; balls made [1, 2, 9, 10], flashing [3, 11]; score 30,200", labels)
		self.assertIn("wait for outhole kicker 1 after the early drain: solenoids [1]", labels)
		for n in range(33, 41):
			self.assertIn("Hit in sequence", self.switches[n]["physical"]["notes"])
			self.assertIn(curator.FLYER, self.switches[n]["provenance"]["source_refs"])

	def test_manifests_are_not_rewritten_when_one_pin_differs(self):
		with tempdir() as tmp:
			for name in ("good", "drifted"):
				(Path(tmp) / name).mkdir()
				(Path(tmp) / name / "evidence.txt").write_bytes(name.encode())
			good = curator.write_manifest(Path(tmp) / "good", curator.GAME)
			for path in (Path(tmp) / "good").glob("manifest.*"):
				path.unlink()
			targets = [("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("good"), good), ("PINMAME_REVIEW_ARTIFACTS_ROOT", Path("drifted"), good)]
			with patch.dict(os.environ, {"PINMAME_REVIEW_ARTIFACTS_ROOT": tmp}), patch.object(curator, "manifest_targets", lambda: targets):
				with self.assertRaisesRegex(RuntimeError, "nothing was written"):
					curator.write_manifests()
				self.assertEqual(list(Path(tmp).glob("**/manifest.*")), [])

	def test_runtime_evidence_refuses_changed_runs(self):
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not set")
		loader = runtime_evidence.raw_loader(Path(review))

		def display(run):
			run["snapshots"][1]["displays"][2]["segments"][1] ^= 1

		def lamps(run):
			label = runtime_evidence.LAMP_STATES[0][0]
			next(s for s in run["snapshots"] if s["label"] == label)["active_lamps"].clear()

		def lockout(run):
			step = next(s for s in run["steps"] if any(t["number"] == 16 for t in s["transitions"]["solenoids"]))
			next(t for t in step["transitions"]["solenoids"] if t["number"] == 16)["states"] = [1]

		def flashing(run):
			# A ball that only flashes must not pass as made.
			step = next(s for s in run["steps"] if s["label"] == "in order: drop target 1 (switch 33) down")
			next(t for t in step["transitions"]["lamps"] if t["number"] == 33)["states"] = [0, 1] * 10

		def release_only(run):
			step = next(s for s in run["steps"] if s["label"] == "wait for outhole kicker 1 after the early drain")
			step["transitions"]["solenoids"][0]["states"] = [0]

		def entry_release_only(run):
			step = next(s for s in run["steps"] if s["label"].startswith("Advance: Test 02"))
			step["transitions"]["solenoids"][0]["states"] = [0]

		with patch.object(runtime_evidence, "HARNESS_MANIFEST_SHA", "changed"), self.assertRaisesRegex(RuntimeError, "not the pinned"):
			runtime_evidence.build(Path(review), ROOT)

		for name, mutate, message in (("init", display, "pinned reading"), ("sol", lockout, "step 16 moves its output the wrong way"),
				("play", lamps, "lamp states at"), ("order", flashing, "ball lamps at"),
				("order", release_only, "outhole kicker 1 does not fire"), ("sol", entry_release_only, "does not energize solenoid 1")):
			def mutated(run_name: str):
				run = copy.deepcopy(loader(run_name))
				if run_name == name:
					mutate(run)
				return run

			with self.subTest(message), self.assertRaisesRegex(RuntimeError, message):
				runtime_evidence.build(Path(review), ROOT, loader=mutated)


if __name__ == "__main__":
	unittest.main()

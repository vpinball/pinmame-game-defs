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
import curate_jungle_lord as curator  # noqa: E402
import jungle_lord_runtime_evidence as runtime_evidence  # noqa: E402
import jungle_lord_spatial as spatial  # noqa: E402
import jungle_lord_variant_runs as variant_runs  # noqa: E402

DRIVERS = {"jngld_l2", "jngld_l1", "jngld_nt", "jngld_ntl2b", "jngld_ntl2", "jngld_ntl3"}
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


class JungleLordCurationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.game = curator.build()
		by_group = lambda group, key: {d["binding"]["device"]: d for d in cls.game[key] if d["binding"]["group"] == group}
		cls.switches = by_group("pinmame.input.switch", "inputs")
		cls.dips = by_group("pinmame.input.dip", "inputs")
		cls.coils = by_group("pinmame.output.solenoid", "outputs")
		cls.lamps = by_group("pinmame.output.lamp", "outputs")

	@staticmethod
	def points(device):
		return [(p["x"], p["y"]) for p in device["spatial"]["placements"]]

	def test_identity_drivers_and_catalog_claim(self):
		self.assertEqual({k: v for k, v in self.game["machine"].items() if k != "playfield"}, {
			"id": "williams.jungle-lord.1981", "name": "Jungle Lord", "manufacturer": "Williams", "year": 1981, "model_number": "503",
			"kind": "physical_pinball", "ipdb_id": 1338, "opdb_id": "G5nkY-MDv88"})
		self.assertEqual({d["id"]: d["physical_compatibility"] for d in self.game["drivers"]}, {d: "identical" for d in DRIVERS})
		self.assertEqual(self.game["controller"], {"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True})
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claims = [m for m in catalog["machines"] if m["id"] == curator.MACHINE_ID]
		self.assertEqual([(c["definition"], c["missing"], c["completion_score"]) for c in claims], [(curator.DEFINITION.as_posix(), ["spatial_placement"], 94)])
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID}, DRIVERS)
		for directory in ("author-ready", "stubs"):
			self.assertEqual(list((ROOT / "machines" / directory).glob("**/jungle-lord*")), [])

	def test_every_legal_address_has_a_disposition(self):
		self.assertEqual(set(self.switches), {*range(-7, -2), *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.dips), {1, 2, *range(9, 25)})
		self.assertEqual(set(self.lamps), set(range(1, 97)))
		self.assertEqual(set(self.coils), {*range(1, 26), *range(45, 49), *range(51, 61)})
		disposition = lambda d: (d["kind"], d["availability"])
		self.assertEqual({n: disposition(self.switches[n]) for n in range(-7, -2)}, {**{n: ("switch", "used") for n in range(-7, -3)}, -3: ("switch", "optional")})
		unused = {11, 48, *range(51, 65)}
		for n in range(1, 65):
			self.assertEqual(disposition(self.switches[n]), ("switch", "unused" if n in unused else "used"), n)
			self.assertEqual(self.switches[n].get("normally_closed"), None if n in unused else False, n)
		for n in range(81, 89):
			self.assertEqual(disposition(self.switches[n]), ("virtual", "used" if n in {82, 84} else "unused"), n)
		self.assertEqual({n: disposition(d) for n, d in self.dips.items()}, {n: ("dip_switch", "used" if n <= 2 else "optional") for n in self.dips})
		for n in range(1, 97):
			self.assertEqual(disposition(self.lamps[n]), ("lamp", "used" if n <= 64 else "unused"), n)
		coils = {n: disposition(d) for n, d in self.coils.items()}
		self.assertEqual({n for n, d in coils.items() if d == ("coil", "used")}, {1, 2, *range(4, 21)})
		self.assertEqual({n for n, d in coils.items() if d == ("relay", "used")}, {21, 22, 25})
		self.assertEqual({n for n, d in coils.items() if d == ("gi", "used")}, {3})
		self.assertEqual({n for n, d in coils.items() if d == ("virtual", "used")}, {45, 46, 47, 48})
		self.assertEqual({n for n, d in coils.items() if d == ("virtual", "unused")}, {23, 24, *range(51, 61)})

	def test_labels_and_wiring_follow_the_booklet(self):
		self.assertEqual([self.switches[n]["label"] for n in (4, 5, 6)], ["Right Coin Switch", "Center Coin Switch", "Left Coin Switch"])
		self.assertEqual([self.switches[n]["label"] for n in range(13, 22)], ["L Rollover", "O Rollover", "R Rollover", "D Rollover", "1 Target", "2 Target", "3 Target", "4 Rollover", "5 Rollover"])
		self.assertEqual([self.lamps[n]["label"] for n in (7, 13, 26, 44, 46, 60, 64)], ["Multi-Ball Timer", "L", "2X Scoring", "Extra Kick When Lit", "Double-Trouble", "Bonus 30", "Bonus Multiplier 10X"])
		wiring = lambda d: tuple(d["wiring"][k] for k in ("drive_wire", "drive_connection", "return_wire", "return_connection"))
		self.assertEqual(wiring(self.switches[1]), ("GRN-BRN", "2J2-9", "WHT-BRN", "2J3-9"))
		self.assertEqual(wiring(self.switches[41]), ("GRN-BLU", "2J2-3", "WHT-BRN", "2J3-9"))
		self.assertEqual(wiring(self.lamps[1]), ("YEL-BRN", "2J5-8", "RED-BRN", "2J7-1"))
		self.assertEqual(wiring(self.lamps[64]), ("YEL-GRY", "2J5-2", "RED-GRY", "2J7-8"))
		self.assertEqual([self.coils[n]["wiring"]["driver_transistor"] for n in (1, 3, 11, 16, 17, 22)], ["Q15", "Q19", "Q35", "Q45", "Q2", "Q12"])

	def test_mini_field_socket_wires_in_the_blocker_match_the_matrix(self):
		blocker = spatial.BLOCKERS[0]
		note = (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8").replace("\n  ", " ")
		for n in curator.MINI_FIELD:
			wires = f"{n} {self.lamps[n]['wiring']['drive_wire']} and {self.lamps[n]['wiring']['return_wire']}"
			self.assertIn(wires, blocker)
			self.assertIn(wires, note)

	def test_drop_banks_and_general_illumination(self):
		for n in range(9, 14):
			self.assertIn(f"Raises 5-bank target {n - 8} (switch {n + 24}) only", self.coils[n]["physical"]["notes"])
			self.assertEqual(self.points(self.coils[n]), self.points(self.switches[n + 24]))
		self.assertIn("drops all five", self.coils[14]["physical"]["notes"])
		gi = self.coils[3]
		self.assertIn("Value 1 on this public address commands darkness and 0 commands light", gi["physical"]["notes"])
		self.assertEqual((gi["roles"], gi["physical"].get("quantity"), len(gi["spatial"]["placements"])), (["gi.playfield"], None, 29))
		self.assertEqual({p["role"] for p in gi["spatial"]["placements"]}, {"emitter"})
		self.assertEqual((len(spatial.GI_LOWER), len(spatial.GI_UPPER)), (14, 15))

	def test_displays_relationships_and_mechanisms(self):
		self.assertEqual({d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.game["displays"]}, {
			"display.player-1": (2, 1, 7), "display.player-2": (3, 9, 7), "display.player-3": (0, 21, 7), "display.player-4": (1, 29, 7),
			"display.ball-tens": (4, 0, 1), "display.ball-units": (5, 8, 1), "display.credit-tens": (6, 20, 1), "display.credit-units": (7, 28, 1)})
		number = {d["id"]: d["binding"]["device"] for key in ("inputs", "outputs") for d in self.game[key]}
		self.assertEqual({(number[r["source"]], number[r["destination"]], r["kind"]) for r in self.game["relationships"]}, {
			(12, 17, "direct"), (28, 18, "direct"), (40, 19, "direct"), *((25, n, "relay_gated") for n in (*range(17, 23), *range(45, 49)))})
		mechanisms = {m["id"].removeprefix("mech."): ({number[a] for a in m["actuators"]}, {number[s] for s in m["sensors"]}) for m in self.game["mechanisms"]}
		self.assertEqual(mechanisms, {
			"ball-ramp": ({1, 2}, {42, 9, 10, 43}), "five-bank": (set(range(9, 15)), set(range(33, 38))), "left-three-bank": ({4}, {29, 30, 31}), "right-three-bank": ({5}, {25, 26, 27}),
			"lower-eject-hole": ({7}, {39}), "upper-eject-hole": ({8}, {38}), "mini-field": ({20}, {13, 14, 15, 16}), "left-magnet": ({21}, {50}), "right-magnet": ({22}, {49}),
			"turnaround": (set(), {24, 32}), "left-slingshot": ({17}, {12}), "right-slingshot": ({18}, {28}), "upper-right-slingshot": ({19}, {40}),
			"right-flippers": ({45, 46}, {82}), "left-flippers": ({47, 48}, {84})})

	def test_schema_validation_and_partial_gate(self):
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual((self.game["coverage"]["status"], self.game["coverage"]["missing"], self.game["conflicts"]), ("partial", ["spatial_placement"], []))
		for path in (curator.RUNTIME, curator.RULES_RUNTIME):
			self.assertEqual(validate_against_schema(load_json(ROOT / path), ROOT / "schemas/evidence.schema.json", path.as_posix()), [])

	def test_placed_devices_and_their_status(self):
		report = load_json(ROOT / curator.REPORT)
		placed = {group: {p["address"] for p in report["placements"] if p["group"] == group} for group in ("switch", "lamp", "solenoid")}
		self.assertEqual(placed["switch"], {9, 10, *range(12, 48)})
		self.assertEqual(placed["lamp"], set(range(8, 65)))
		self.assertEqual(placed["solenoid"], {*range(1, 15), *range(17, 23)})
		# Validated means confirmed inside a page's controls, or by photographs of two boards; estimates never are.
		for p in report["placements"]:
			position = report["positions"][p["position"]]
			mini_field = p["group"] == "lamp" and p["address"] in curator.MINI_FIELD
			self.assertEqual(p["status"], "candidate" if mini_field else "validated" if position.get("enclosed") or "extrapolation" in position else "observed", p["placement_id"])
		status = {(p["group"], p["address"]): p["status"] for p in report["placements"]}
		self.assertEqual({p["position"] for p in report["placements"] if p["status"] == "observed"}, {"gi24", "gi.right-wall-rear", "buzzer"})
		self.assertEqual({key for key, s in status.items() if s == "candidate"}, {("lamp", n) for n in curator.MINI_FIELD})
		self.assertEqual(report["unconfirmed"], ["buzzer", "gi.right-wall-rear", "gi24"])
		ids = {p["placement_id"].split(".", 1)[1]: p["position"] for p in report["placements"]}
		self.assertEqual([ids[f"mini-field-illumination-24.socket-{n}"] for n in (2, 5)], ["mini-field.1", "mini-field.2"])
		self.assertNotIn("gi21", {p["position"] for p in report["placements"]})
		self.assertEqual(self.points(self.coils[14]), self.points(self.switches[37]))
		for key in ("inputs", "outputs"):
			for d in self.game[key]:
				for p in d["spatial"].get("placements", []):
					self.assertTrue(0 <= p["x"] <= 1 and 0 <= p["y"] <= 1)

	def test_layout_of_the_placed_parts(self):
		bank = [self.points(self.switches[n])[0][0] for n in range(33, 38)]
		self.assertEqual(bank, sorted(bank))
		for upper, lower in ((27, 25), (31, 29), (32, 24)):
			self.assertLess(self.points(self.switches[upper])[0][1], self.points(self.switches[lower])[0][1])
		self.assertEqual(self.points(self.switches[43]), [(0.934, 0.872)])
		self.assertEqual({n: len(self.points(self.switches[n])) for n in (12, 28, 40)}, {12: 2, 28: 2, 40: 2})
		# Six sockets in one row, in ascending lamp order from the left: two for lamp 24 and one for each of the other four.
		sockets = [point for n in curator.MINI_FIELD for point in self.points(self.lamps[n])]
		self.assertEqual(len(set(sockets)), 6)
		self.assertEqual(sockets, sorted(sockets))
		self.assertEqual(len(self.points(self.lamps[24])), 2)
		self.assertEqual(len(self.points(self.lamps[45])), 2)

	def test_coordinates_need_the_register(self):
		geometry, seed = spatial.read_seeds(ROOT)
		known = spatial.positions(ROOT)
		for name in known["positions"]:
			if name in geometry["objects"]:
				self.assertEqual((known["positions"][name]["x"], known["positions"][name]["y"]), (geometry["objects"][name]["x"], geometry["objects"][name]["y"]), name)
		moved = copy.deepcopy(geometry)
		moved["objects"]["Light44"]["x"] += 0.05
		with patch.object(spatial, "read_seeds", lambda root: (moved, seed)), self.assertRaises(ValueError):
			spatial.positions(ROOT)
		far = copy.deepcopy(seed)
		far["estimates"]["gi.right-wall-rear"]["x"] -= 0.1
		with patch.object(spatial, "read_seeds", lambda root: (geometry, far)), self.assertRaisesRegex(ValueError, "right-wall-rear"):
			spatial.positions(ROOT)

	def test_determinism_and_no_foreign_identity(self):
		curator.check(ROOT)
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), (ROOT / curator.SEED).read_bytes())
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), canonical_bytes(self.game))
		text = ((ROOT / curator.DEFINITION).read_text(encoding="utf-8") + (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8")).lower()
		for forbidden in ("blkou", "pharo_l2", "lsrcu", "barra_l1", "black knight", "laser cue"):
			self.assertNotIn(forbidden, text)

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
		if any(os.environ.get(var) for var in ROOT_VARIABLES):
			curator.verify_external(ROOT)
		with patch.dict(os.environ, {}, clear=False):
			for var in ROOT_VARIABLES:
				os.environ.pop(var, None)
			curator.verify_external(ROOT)

	def test_manifests_are_not_rewritten_when_one_pin_differs(self):
		with tempdir() as tmp:
			for name in ("good", "drifted"):
				(Path(tmp) / name).mkdir()
				(Path(tmp) / name / "evidence.txt").write_bytes(name.encode())
			good = curator.write_manifest(Path(tmp) / "good", curator.GAME)
			for path in (Path(tmp) / "good").glob("manifest.*"):
				path.unlink()
			targets = [("PINMAME_REVIEW_ARTIFACTS_ROOT", Path(name), curator.GAME, good) for name in ("good", "drifted")]
			with patch.dict(os.environ, {"PINMAME_REVIEW_ARTIFACTS_ROOT": tmp}), patch.object(curator, "manifest_targets", lambda: targets):
				with self.assertRaisesRegex(RuntimeError, "nothing was written"):
					curator.write_manifests()
				self.assertEqual(list(Path(tmp).glob("**/manifest.*")), [])

	def test_mini_field_lamps_separate_only_on_the_home_rom(self):
		comparison = load_json(ROOT / variant_runs.OUTPUT)["comparison"]
		alone = {game: set() for game in variant_runs.GAMES}
		for item in comparison.values():
			for game, row in item["mini_field_row"].items():
				alone[game] |= set(row["addresses_lit_while_others_dark"])
		self.assertEqual(alone, {"jngld_l2": set(), "jngld_l1": set(), "jngld_nt": {38, 47, 48}})
		self.assertEqual({name for name, item in comparison.items() if item["same_coil_order_as_l2"]["jngld_l1"]}, {"sw", "play", "multi"})

	def test_rule_runs_support_the_notes(self):
		runs = load_json(ROOT / curator.RULES_RUNTIME)["runtime"]["observations"]["runs"]

		def labels(run):
			return "\n".join(a["label"] for a in runs[run]["named_action_observations"])

		def outcome(run, step):
			(label,) = [a["label"] for a in runs[run]["named_action_observations"] if a["label"].startswith(step + ":")]
			return label

		# A pass interrupted by a drain comes back: the bank drops and only the missing target rises.
		self.assertIn("solenoids 14:1", outcome("memory", "ball 2: wait for the 5-bank release 14").replace("1:0 ", ""))
		self.assertIn("12:1", outcome("memory", "ball 2: wait for 5-bank target 4 reset 12"))
		self.assertEqual(runs["memory"]["ordered_solenoid_on_sequence"].count(20), 2)
		self.assertIn("flashing lamps [30]", outcome("loop", "10X made: 4 rollover 20"))
		# The locked ball leaves although switch 44 never closes after the second ball is plunged.
		self.assertNotIn("multi-ball start: ball B passes playfield entry 44", labels("lock"))
		self.assertIn("7:1", outcome("lock", "lock without switch 44: wait for lower eject hole coil 7"))
		self.assertIn("ball in play ' 1'", outcome("recover", "after the count: left kicker switch 12"))
		self.assertIn("ball in play ' 2'", outcome("recover", "ball 2: ball B reaches ballshooter trough 43"))
		self.assertIn("7:1", outcome("expiry", "expiry: wait for lower eject hole coil 7"))
		self.assertIn("8:1", outcome("upper", "lock: wait for upper eject hole coil 8"))
		self.assertEqual(runs["upper"]["ordered_solenoid_on_sequence"][:12].count(20), 2)
		# In Double-Trouble after a drain one target rises, is left alone for ten seconds and is not dropped.
		self.assertIn("13:1", outcome("dt2", "ball 2: ball A passes playfield entry 44"))
		self.assertNotRegex(outcome("dt2", "ball 2: 5-bank target 5 (switch 37) raised and left alone for 10 s"), r"solenoids .*\b(9|10|11|12|14):")
		self.assertIn("function 35 reads 01", labels("f35"))
		self.assertIn("off [16, 45]", outcome("f35", "last letter: lamps after the right 3-bank"))
		self.assertIn("function 32 reads 00", labels("f32"))
		self.assertIn("off [13, 14, 15, 16]", outcome("f32", "multi-ball: lamps after the right 3-bank"))
		self.assertIn("flashing lamps [16]", outcome("mbank", "multi-ball: lamps after the right 3-bank"))

	def test_positions_outside_the_controls_need_two_boards(self):
		geometry, seed = spatial.read_seeds(ROOT)
		known = spatial.positions(ROOT)["positions"]
		outside = {name for name, item in known.items() if "extrapolation" in item}
		self.assertEqual(outside, {"gi.left-triangle-front", "gi.right-wall-front", "gi.right-wall-middle", "mini-field.1", "outhole", "playfield-tilt", "ramp-exit", "ramp-second", "shooter-slot", "sw25", "sw26", "sw27", "thrower"})
		self.assertNotIn("gi15", known)
		self.assertEqual((known["gi24"]["enclosed"], known["gi24"]["status"]), (False, "observed"))
		same = copy.deepcopy(seed)
		same["pages"]["wired-underside-b"]["board"] = same["pages"]["wired-underside-a"]["board"]
		with patch.object(spatial, "read_seeds", lambda root: (geometry, same)), self.assertRaisesRegex(ValueError, "different boards"):
			spatial.positions(ROOT)
		moved = copy.deepcopy(seed)
		moved["pages"]["wired-underside-b"]["reads"]["leaf-front"]["pixel"][0] += 60
		with patch.object(spatial, "read_seeds", lambda root: (geometry, moved)), self.assertRaisesRegex(ValueError, "outhole"):
			spatial.positions(ROOT)

	def test_runtime_evidence_refuses_changed_runs(self):
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not set")
		loader = runtime_evidence.raw_loader(Path(review))

		def step(run, number):
			return next(t for s in run["steps"] for t in s["transitions"]["solenoids"] if t["number"] == number)

		def lockout(run):
			item = next(s for s in run["steps"] if any(t["number"] == 16 for t in s["transitions"]["solenoids"]))
			next(t for t in item["transitions"]["solenoids"] if t["number"] == 16)["states"] = [1]

		def other_game(run):
			run["game"] = "jngld_l1"

		def no_kick(run):
			step(run, 20)["number"] = 19

		def other_target(run):
			step(run, 12)["number"] = 13

		def double_trouble(run):
			step(run, 14)["number"] = 9

		def coil_early(number, before):
			"""Move the last pulse of a coil ahead of the switch change that must come first."""
			def mutate(run):
				moment = max(e["time_s"] for e in run["events"] if e["event"] == "switch" and (e["number"], e["state"]) == before)
				next(e for e in reversed(run["events"]) if e["event"] == "solenoid" and (e["number"], e["state"]) == (number, 1))["time_s"] = moment - 1
			return mutate

		def count_runs_on(run):
			"""Show the next count while the first ball of Multi-Ball still rests in the eject hole."""
			count = runtime_evidence.countdown(run)
			ejected = max(e["time_s"] for e in run["events"] if e["event"] == "solenoid" and (e["number"], e["state"]) == (7, 1) and e["time_s"] < count[32])
			for event in run["events"]:
				if event["event"] == "display" and event["time_s"] == count[32]:
					event["time_s"] = ejected - 1

		def drop_counts(since):
			"""Remove the ball-in-play display from a moment on."""
			def mutate(run):
				moment = since(run)
				run["events"] = [e for e in run["events"] if not (e["event"] == "display" and e["index"] in runtime_evidence.BALL_IN_PLAY and e["time_s"] > moment)]
			return mutate

		def last_serve(run):
			return max(e["time_s"] for e in run["events"] if e["event"] == "solenoid" and (e["number"], e["state"]) == (2, 1))

		def ten(run):
			return runtime_evidence.countdown(run)[10]

		def no_bank_rise(run):
			after = runtime_evidence.countdown(run)[1]
			next(e for e in run["events"] if e["event"] == "solenoid" and e["number"] == 5 and e["time_s"] > after)["number"] = 4

		with patch.object(runtime_evidence, "HARNESS_MANIFEST_SHA", "changed"), self.assertRaisesRegex(RuntimeError, "not the pinned"):
			runtime_evidence.build(Path(review), ROOT)
		with patch.object(variant_runs, "VARIANTS_MANIFEST_SHA", "changed"), self.assertRaisesRegex(RuntimeError, "absent or changed"):
			variant_runs.build(Path(review))
		with patch.object(runtime_evidence, "RULES_MANIFEST_SHA", "changed"), self.assertRaisesRegex(RuntimeError, "not the pinned"):
			runtime_evidence.build(Path(review), ROOT, rules=True)
		for name, mutate, message in (("init", other_game, "another game"), ("sol", lockout, "step 16 moves its output the wrong way"),
				("play", no_kick, "play step .* solenoids"), ("dt", double_trouble, "dt step .* solenoids"), ("memory", other_target, "memory step .* solenoids"),
				("multi", drop_counts(lambda run: runtime_evidence.countdown(run)[33]), "does not go on after an eject"),
				("multi", drop_counts(last_serve), "after the return serve"), ("expiry", drop_counts(ten), "run down to 01"), ("recover", drop_counts(ten), "run down to 01"), ("dt2", coil_early(13, (44, 1)), "not left alone until its hit"),
				("expiry", coil_early(7, (43, 0)), "does not wait for switch 44"), ("recover", no_bank_rise, "does not end with 4, 5 and 6"),
				("dt2", coil_early(11, (37, 1)), "not left alone until its hit"), ("multi", count_runs_on, "count runs while a ball rests"), ("lock", coil_early(7, (43, 0)), "not in the stated order"), ("upper", coil_early(8, (43, 0)), "not in the stated order")):
			def mutated(run_name: str):
				run = loader(run_name)
				if run_name == name:
					run = copy.deepcopy(run)
					mutate(run)
				return run

			with self.subTest(message), self.assertRaisesRegex(RuntimeError, message):
				runtime_evidence.build(Path(review), ROOT, loader=mutated, rules=name in runtime_evidence.RULES_SCENARIOS)


if __name__ == "__main__":
	unittest.main()

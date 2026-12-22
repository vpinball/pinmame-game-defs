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
import curate_pharaoh as curator  # noqa: E402
import pharaoh_runtime_evidence as runtime_evidence  # noqa: E402
import pharaoh_spatial as spatial  # noqa: E402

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


class PharaohCurationTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.game = curator.build()
		by_group = lambda group, key: {d["binding"]["device"]: d for d in cls.game[key] if d["binding"]["group"] == group}
		cls.switches = by_group("pinmame.input.switch", "inputs")
		cls.dips = by_group("pinmame.input.dip", "inputs")
		cls.coils = by_group("pinmame.output.solenoid", "outputs")
		cls.lamps = by_group("pinmame.output.lamp", "outputs")

	def test_identity_drivers_and_catalog_claim(self):
		identity = {k: v for k, v in self.game["machine"].items() if k != "playfield"}
		self.assertEqual(
			identity,
			{
				"id": "williams.pharaoh.1981",
				"name": "Pharaoh",
				"manufacturer": "Williams",
				"year": 1981,
				"model_number": "504",
				"kind": "physical_pinball",
				"ipdb_id": 1778,
				"opdb_id": "G41vn-MD1jB",
			},
		)
		self.assertEqual(
			[(d["id"], d["physical_compatibility"]) for d in self.game["drivers"]],
			[("pharo_l2", "identical"), ("pharo_l2b", "identical")],
		)
		self.assertEqual(
			self.game["controller"],
			{"platform": "pinmame.system-7", "hardware_generation": "0x10000", "inversion_applied_by_emulator": True},
		)
		catalog = load_json(ROOT / "catalog/pinmame.json")
		claims = [m for m in catalog["machines"] if m["id"] == curator.MACHINE_ID]
		self.assertEqual(len(claims), 1)
		self.assertEqual(claims[0]["definition"], curator.DEFINITION.as_posix())
		self.assertEqual(claims[0]["missing"], ["spatial_placement"])
		self.assertEqual(claims[0]["completion_score"], 94)
		self.assertEqual(
			{d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID},
			{"pharo_l2", "pharo_l2b"},
		)
		for directory in ["author-ready", "stubs"]:
			self.assertEqual(list((ROOT / "machines" / directory).glob("**/pharaoh*")), [])

	def test_every_legal_address_has_a_disposition(self):
		self.assertEqual(set(self.switches), {*range(-7, -2), *range(1, 65), *range(81, 89)})
		self.assertEqual(set(self.dips), {1, 2, *range(9, 25)})
		self.assertEqual(set(self.lamps), set(range(1, 97)))
		self.assertEqual(set(self.coils), {*range(1, 26), *range(45, 49), *range(51, 61)})
		unused_switches = {11, 12, 37, *range(45, 65)}
		self.assertEqual((self.switches[-3]["kind"], self.switches[-3]["availability"]), ("switch", "unused"))
		for n in range(9, 25):
			self.assertEqual((self.dips[n]["kind"], self.dips[n]["availability"]), ("dip_switch", "unused"), n)
		for n in range(1, 65):
			expected = ("switch", "unused") if n in unused_switches else ("switch", "used")
			self.assertEqual((self.switches[n]["kind"], self.switches[n]["availability"]), expected, n)
			if n in unused_switches:
				self.assertEqual(self.switches[n]["spatial"]["reason"], "unused")
			else:
				self.assertFalse(self.switches[n]["normally_closed"])
		for n in range(1, 11):
			self.assertEqual(self.switches[n]["roles"], ["cabinet"])
			self.assertEqual(self.switches[n]["spatial"]["reason"], "cabinet_or_service")
		for n in range(81, 89):
			self.assertEqual(
				(self.switches[n]["kind"], self.switches[n]["availability"]),
				("virtual", "used" if n in {82, 84} else "unused"),
				n,
			)
		for n in range(1, 65):
			self.assertEqual((self.lamps[n]["kind"], self.lamps[n]["availability"]), ("lamp", "used"), n)
			if n in curator.BACKBOX_LAMPS:
				self.assertEqual(self.lamps[n]["spatial"]["reason"], "cabinet_or_service")
				self.assertEqual(self.lamps[n]["physical"]["quantity"], 2 if n == 1 else 1)
		for n in range(65, 97):
			self.assertEqual((self.lamps[n]["kind"], self.lamps[n]["availability"]), ("lamp", "unused"), n)
		for n in curator.SOLENOIDS:
			self.assertEqual(self.coils[n]["availability"], "used", n)
		for n in (8, 20, 23, 24, *range(51, 61)):
			self.assertEqual((self.coils[n]["kind"], self.coils[n]["availability"]), ("virtual", "unused"), n)
		self.assertEqual((self.coils[25]["kind"], self.coils[25]["availability"]), ("relay", "used"))

	def test_pinned_labels_wiring_displays_mechanisms_and_specials(self):
		# Spot-check key labels including booklet misprint corrections
		self.assertEqual(self.switches[9]["label"], "Left Magnet Button")
		self.assertEqual(self.switches[10]["label"], "Right Magnet Button")
		self.assertEqual(self.switches[21]["label"], "Upper Center 3-Bank Left Target")
		self.assertEqual(self.switches[33]["label"], "Slaves Tomb Shooter")
		self.assertEqual(self.switches[43]["label"], "Hidden Tomb Shooter")
		self.assertEqual(self.switches[44]["label"], "Right Kicker")
		self.assertEqual(self.lamps[1]["label"], "Same Player Shoots Again (Backbox)")
		self.assertEqual(self.lamps[7]["label"], "Bonus Ball Timer")
		self.assertEqual(self.lamps[20]["label"], "Lower Right 3-Bank")
		self.assertEqual(self.lamps[35]["label"], "Lower Eject Hole Arrow")
		self.assertEqual(self.lamps[36]["label"], "PHARAOH P (Backbox)")
		self.assertEqual(self.lamps[42]["label"], "PHARAOH H (Backbox, last letter)")
		self.assertEqual(self.coils[3]["label"], "Backbox Gen. Illum. Relay")
		self.assertEqual(self.coils[7]["label"], "Hidden Tomb Ball Shooter Relay")
		self.assertEqual(self.coils[21]["label"], "Left Magnet Relay")
		self.assertEqual(self.coils[22]["label"], "Right Magnet Relay")

		# Matrix connector pins and wire colors
		self.assertEqual(
			(self.switches[1]["wiring"]["drive_wire"], self.switches[1]["wiring"]["drive_connection"],
			 self.switches[1]["wiring"]["return_wire"], self.switches[1]["wiring"]["return_connection"]),
			("GRN-BRN", "2J2-9", "WHT-BRN", "2J3-9"),
		)
		self.assertEqual(
			(self.switches[44]["wiring"]["drive_wire"], self.switches[44]["wiring"]["drive_connection"],
			 self.switches[44]["wiring"]["return_wire"], self.switches[44]["wiring"]["return_connection"]),
			("GRN-BLU", "2J2-3", "WHT-YEL", "2J3-6"),
		)
		self.assertEqual(
			(self.lamps[1]["wiring"]["drive_wire"], self.lamps[1]["wiring"]["drive_connection"],
			 self.lamps[1]["wiring"]["return_wire"], self.lamps[1]["wiring"]["return_connection"]),
			("YEL-BRN", "2J5-8", "RED-BRN", "2J7-1"),
		)
		self.assertEqual(
			(self.lamps[64]["wiring"]["drive_wire"], self.lamps[64]["wiring"]["drive_connection"],
			 self.lamps[64]["wiring"]["return_wire"], self.lamps[64]["wiring"]["return_connection"]),
			("YEL-GRY", "2J5-2", "RED-GRY", "2J7-8"),
		)

		# Displays
		displays = {d["id"]: (d["controller_index"], d["segment_start"], d["width"]) for d in self.game["displays"]}
		self.assertEqual(
			displays,
			{
				"display.player-1": (2, 1, 7),
				"display.player-2": (3, 9, 7),
				"display.player-3": (0, 21, 7),
				"display.player-4": (1, 29, 7),
				"display.ball-tens": (4, 0, 1),
				"display.ball-units": (5, 8, 1),
				"display.credit-tens": (6, 20, 1),
				"display.credit-units": (7, 28, 1),
			},
		)

		# Special-switch relationships (20->17, 24->18, 44->19) and game-on relay gating (25->45..48)
		rels = {(r["source"], r["destination"], r["kind"]) for r in self.game["relationships"]}
		self.assertEqual(
			rels,
			{
				("switch.upper-kicker", "coil.upper-kicker", "direct"),
				("switch.left-kicker", "coil.left-kicker", "direct"),
				("switch.right-kicker", "coil.right-kicker", "direct"),
				("relay.game-on-flipper-relay", "virtual.right-flipper-power", "relay_gated"),
				("relay.game-on-flipper-relay", "virtual.right-flipper-hold", "relay_gated"),
				("relay.game-on-flipper-relay", "virtual.left-flipper-power", "relay_gated"),
				("relay.game-on-flipper-relay", "virtual.left-flipper-hold", "relay_gated"),
			},
		)

		# Key mechanism actuator/sensor sets
		mechs = {m["id"]: (set(m["actuators"]), set(m["sensors"])) for m in self.game["mechanisms"]}
		self.assertEqual(mechs["mech.ball-ramp-and-outhole"], ({"coil.ball-release", "coil.ball-ramp-thrower"}, {"switch.outhole", "switch.ball-ramp-left-switch", "switch.ball-ramp-right-switch", "switch.ballshooter-trough"}))
		self.assertEqual(mechs["mech.left-magna-save"], ({"relay.left-magnet-relay"}, {"switch.left-magnet-button"}))
		self.assertEqual(mechs["mech.right-magna-save"], ({"relay.right-magnet-relay"}, {"switch.right-magnet-button"}))
		self.assertEqual(mechs["mech.slaves-tomb-shooter"], ({"coil.slaves-tomb-ball-shooter"}, {"switch.slaves-tomb-shooter"}))
		self.assertEqual(mechs["mech.hidden-tomb-shooter"], ({"relay.hidden-tomb-ball-shooter-relay"}, {"switch.hidden-tomb-shooter"}))

	def test_schema_validation_and_partial_gate(self):
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual(self.game["coverage"]["status"], "partial")
		self.assertEqual(self.game["coverage"]["missing"], ["spatial_placement"])
		self.assertEqual(self.game["conflicts"], [])
		self.assertEqual(
			validate_against_schema(
				load_json(ROOT / curator.RUNTIME),
				ROOT / "schemas/evidence.schema.json",
				curator.RUNTIME.as_posix(),
			),
			[],
		)

	def test_spatial_placements_and_blockers(self):
		report = load_json(ROOT / curator.REPORT)
		self.assertEqual(report["counts"], {"solenoid": 15, "switch": 30})
		self.assertEqual(len(report["unplaced_devices"]), 53)
		by_key = {(p["group"], p["address"]): (p["x"], p["y"]) for p in report["placements"]}
		# Pin key coordinates against recomputed values
		self.assertAlmostEqual(by_key[("switch", 33)][0], 0.247899, places=6)
		self.assertAlmostEqual(by_key[("switch", 33)][1], 0.0846, places=6)
		self.assertAlmostEqual(by_key[("switch", 43)][0], 0.064012, places=6)
		self.assertAlmostEqual(by_key[("switch", 43)][1], 0.417427, places=6)
		self.assertEqual(by_key[("solenoid", 7)], by_key[("switch", 43)])
		self.assertAlmostEqual(by_key[("solenoid", 21)][0], 0.133295, places=6)
		self.assertAlmostEqual(by_key[("solenoid", 22)][0], 0.797521, places=6)
		for p in report["placements"]:
			self.assertGreaterEqual(p["x"], 0.0)
			self.assertLessEqual(p["x"], 1.0)
			self.assertGreaterEqual(p["y"], 0.0)
			self.assertLessEqual(p["y"], 1.0)
			self.assertEqual(p["status"], "observed")

	def test_determinism_and_no_sibling_leakage(self):
		curator.check(ROOT)
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), (ROOT / curator.SEED).read_bytes())
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), canonical_bytes(self.game))
		text = (ROOT / curator.DEFINITION).read_text(encoding="utf-8") + (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8")
		for forbidden in ("barra_l1", "barracora", "williams.barracora", "16P-510"):
			self.assertNotIn(forbidden, text.lower())

	def test_guard_refuses_author_ready_overwrite(self):
		with tempdir() as tmp:
			troot = Path(tmp)
			dst = troot / curator.DEFINITION
			dst.parent.mkdir(parents=True, exist_ok=True)
			fake = copy.deepcopy(self.game)
			fake["coverage"]["status"] = "author_ready"
			dst.write_bytes(canonical_bytes(fake))
			with self.assertRaisesRegex(RuntimeError, "author-ready"):
				curator.guard_destination(troot)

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

	def test_runtime_frame_pin_refuses_mutation(self):
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not set")
		loader = runtime_evidence.raw_loader(Path(review))

		def mutated(name: str):
			run = copy.deepcopy(loader(name))
			if name == "init":
				run["snapshots"][1]["displays"][2]["segments"][1] ^= 1
			return run

		with self.assertRaisesRegex(RuntimeError, "pinned reading"):
			runtime_evidence.build(Path(review), ROOT, loader=mutated)


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import dataclasses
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
import playfield_register as register  # noqa: E402

PLACES = {
	"switches": {
		13: [(0.134, 0.701)], 14: [(0.798, 0.704)], 15: [(0.067, 0.734)], 16: [(0.862, 0.737)], 17: [(0.153, 0.253)], 18: [(0.166, 0.225)],
		19: [(0.178, 0.198)], 20: [(0.683, 0.309)], 21: [(0.331, 0.127)], 22: [(0.385, 0.113)], 23: [(0.437, 0.099)], 24: [(0.217, 0.714)],
		25: [(0.479, 0.528)], 26: [(0.508, 0.504)], 27: [(0.537, 0.478)], 28: [(0.792, 0.124)], 29: [(0.811, 0.49)], 30: [(0.826, 0.519)],
		31: [(0.84, 0.547)], 32: [(0.117, 0.514)], 33: [(0.253, 0.111)], 34: [(0.359, 0.035)], 35: [(0.752, 0.338)], 36: [(0.51, 0.982)],
		38: [(0.801, 0.876)], 39: [(0.885, 0.872)], 40: [(0.954, 0.892)], 41: [(0.773, 0.08)], 42: [(0.104, 0.88)], 43: [(0.064, 0.417)],
		44: [(0.717, 0.715)],
	},
	"lamps": {
		8: [(0.468, 0.875)], 9: [(0.26, 0.626)], 10: [(0.244, 0.602)], 11: [(0.227, 0.577)], 12: [(0.671, 0.628)], 13: [(0.686, 0.603)],
		14: [(0.704, 0.578)], 15: [(0.065, 0.686)], 16: [(0.862, 0.689)], 17: [(0.467, 0.839)], 18: [(0.22, 0.467)], 19: [(0.558, 0.518)],
		20: [(0.769, 0.524)], 21: [(0.597, 0.133)], 22: [(0.585, 0.158)], 23: [(0.573, 0.182)], 24: [(0.562, 0.207)], 25: [(0.55, 0.231)],
		26: [(0.538, 0.256)], 27: [(0.527, 0.28)], 28: [(0.744, 0.155)], 29: [(0.268, 0.28)], 30: [(0.283, 0.257)], 31: [(0.301, 0.234)],
		32: [(0.145, 0.553)], 33: [(0.194, 0.132)], 34: [(0.528, 0.089)], 35: [(0.643, 0.431)], 43: [(0.246, 0.514)], 44: [(0.196, 0.059)],
		45: [(0.739, 0.061), (0.774, 0.059)], 46: [(0.365, 0.205)], 47: [(0.41, 0.195)], 48: [(0.461, 0.183)], 49: [(0.367, 0.715)], 50: [(0.349, 0.684)],
		51: [(0.366, 0.655)], 52: [(0.407, 0.629)], 53: [(0.465, 0.623)], 54: [(0.526, 0.629)], 55: [(0.566, 0.656)], 56: [(0.586, 0.685)],
		57: [(0.566, 0.716)], 58: [(0.344, 0.763)], 59: [(0.42, 0.784)], 60: [(0.517, 0.785)], 61: [(0.596, 0.761)], 62: [(0.362, 0.789)],
		63: [(0.468, 0.802)], 64: [(0.575, 0.79)],
	},
	"coils": {
		1: [(0.51, 0.982)], 2: [(0.885, 0.872)],
		4: [(0.598, 0.053), (0.861, 0.105), (0.397, 0.067), (0.741, 0.279), (0.629, 0.386), (0.057, 0.084), (0.13, 0.37)],
		5: [(0.068, 0.562), (0.07, 0.459), (0.292, 0.471), (0.472, 0.462), (0.532, 0.436), (0.732, 0.399), (0.859, 0.474), (0.868, 0.418), (0.22, 0.751), (0.714, 0.753)],
		6: [(0.253, 0.111)], 7: [(0.064, 0.417)], 9: [(0.165, 0.225)], 10: [(0.383, 0.113)], 11: [(0.506, 0.504)], 12: [(0.827, 0.518)],
		13: [(0.359, 0.035)], 14: [(0.752, 0.338)], 17: [(0.683, 0.309)], 18: [(0.217, 0.714)], 19: [(0.717, 0.715)], 21: [(0.133, 0.621)],
		22: [(0.798, 0.629)],
	},
}
# The part of the board that each address belongs to, under the name that an independent reader gave it.
PARTS = {
	("lamp", 8): "L SHOOT AGAIN",
	("lamp", 9): "L magna left 1",
	("lamp", 10): "L magna left 2+",
	("lamp", 11): "L magna left 4+",
	("lamp", 12): "L magna right 1",
	("lamp", 13): "L magna right 2+",
	("lamp", 14): "L magna right 4+",
	("lamp", 15): "L ? left",
	("lamp", 16): "L ? right",
	("lamp", 17): "L green 2X",
	("lamp", 18): "L arrow BONUS",
	("lamp", 19): "L round center bank",
	("lamp", 20): "L round right bank",
	("lamp", 21): "U letter 1",
	("lamp", 22): "U letter 2",
	("lamp", 23): "U letter 3",
	("lamp", 24): "U letter 4",
	("lamp", 25): "U letter 5",
	("lamp", 26): "U letter 6",
	("lamp", 27): "U letter 7",
	("lamp", 28): "U red round",
	("lamp", 29): "U fan left 1",
	("lamp", 30): "U fan left 2",
	("lamp", 31): "U fan left 3",
	("lamp", 32): "L round SPOT",
	("lamp", 33): "U arrow EXTRA BALL",
	("lamp", 34): "U arrow LOCK",
	("lamp", 35): "L arrow LOCK",
	("lamp", 43): "L arrow EXTRA BALL",
	("lamp", 44): "U island hole",
	("lamp", 46): "U fan top 1",
	("lamp", 47): "U fan top 2",
	("lamp", 48): "U fan top 3",
	("lamp", 49): "L bonus 1",
	("lamp", 50): "L bonus 2",
	("lamp", 51): "L bonus 3",
	("lamp", 52): "L bonus 4",
	("lamp", 53): "L bonus 5",
	("lamp", 54): "L bonus 6",
	("lamp", 55): "L bonus 7",
	("lamp", 56): "L bonus 8",
	("lamp", 57): "L bonus 9",
	("lamp", 58): "L bonus 10",
	("lamp", 59): "L bonus 20",
	("lamp", 60): "L bonus 30",
	("lamp", 61): "L bonus 40",
	("lamp", 62): "L 2X round",
	("lamp", 63): "L 3X round",
	("lamp", 64): "L 5X round",
	("solenoid", 1): "L ramp slot left end",
	("solenoid", 2): "L ramp slot right end",
	("solenoid", 6): "U loop groove slot",
	("solenoid", 7): "L groove slot",
	("solenoid", 9): "U bank left slot",
	("solenoid", 10): "U bank rear slot",
	("solenoid", 11): "L bank center slot",
	("solenoid", 12): "L bank right slot",
	("solenoid", 13): "U big hole rear",
	("solenoid", 14): "L big hole right lane",
	("solenoid", 17): "U kicker slot",
	("solenoid", 18): "L kicker slot left",
	("solenoid", 19): "L kicker slot right",
	("solenoid", 21): "L MAGNA emblem left",
	("solenoid", 22): "L MAGNA emblem right",
	("switch", 13): "L lane slot inner left",
	("switch", 14): "L lane slot inner right",
	("switch", 15): "L lane slot outer left",
	("switch", 16): "L lane slot outer right",
	("switch", 17): "U target left 1",
	("switch", 18): "U target left 2",
	("switch", 19): "U target left 3",
	("switch", 20): "U kicker slot",
	("switch", 21): "U target rear 1",
	("switch", 22): "U target rear 2",
	("switch", 23): "U target rear 3",
	("switch", 24): "L kicker slot left",
	("switch", 25): "L target center 1",
	("switch", 26): "L target center 2",
	("switch", 27): "L target center 3",
	("switch", 28): "U target hole right",
	("switch", 29): "L target right 3",
	("switch", 30): "L target right 2",
	("switch", 31): "L target right 1",
	("switch", 32): "L spot slot",
	("switch", 33): "U loop groove slot",
	("switch", 34): "U big hole rear",
	("switch", 35): "L big hole right lane",
	("switch", 36): "L ramp slot left end",
	("switch", 38): "switch: body",
	("switch", 39): "L ramp slot right end",
	("switch", 40): "L shooter lane slot",
	("switch", 41): "U oval slot",
	("switch", 42): "L front hole front left large",
	("switch", 43): "L groove slot",
	("switch", 44): "L kicker slot right",
}
FIGURE_LEADERS = {"figure-2": {9, 10, 11, 12, 13, 17, 18, 19}, "figure-3": {*range(13, 33), 34, 35, 40, 43, 44}}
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
		self.assertEqual(claims[0]["missing"], [])
		self.assertEqual(claims[0]["completion_score"], 100)
		self.assertEqual(
			{d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID},
			{"pharo_l2", "pharo_l2b"},
		)
		for directory in ["partial", "stubs"]:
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
		roles = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "service.high-score-reset",
			9: "cabinet.left-magnet-button", 10: "cabinet.right-magnet-button"}
		for n in range(1, 11):
			self.assertEqual(self.switches[n]["roles"], [roles[n]])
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

	def test_schema_validation_and_author_ready_gate(self):
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual(self.game["coverage"]["status"], "author_ready")
		self.assertEqual(self.game["coverage"]["missing"], [])
		self.assertEqual(self.game["conflicts"], [])
		self.assertEqual(
			validate_against_schema(
				load_json(ROOT / curator.RUNTIME),
				ROOT / "schemas/evidence.schema.json",
				curator.RUNTIME.as_posix(),
			),
			[],
		)

	def test_every_playfield_device_has_a_validated_placement(self):
		placed = {d["id"]: d["spatial"] for key in ("inputs", "outputs") for d in self.game[key] if "placements" in d["spatial"]}
		playfield = {self.switches[n]["id"] for n in range(13, 45) if n != 37} | {self.lamps[n]["id"] for n in range(8, 65) if n not in curator.BACKBOX_LAMPS}
		playfield |= {self.coils[n]["id"] for n in (1, 2, *range(4, 8), *range(9, 15), 17, 18, 19, 21, 22)}
		self.assertEqual(set(placed), playfield)
		self.assertEqual({i for i, s in placed.items() if s["status"] != "validated" or any(p["provenance"]["status"] != "validated" for p in s["placements"])}, set())
		report = load_json(ROOT / curator.REPORT)
		self.assertEqual((report["format"], report["counts"], report["placement_count"], report["unresolved"]), ("pinmame-spatial-audit", {"lamp": 50, "solenoid": 17, "switch": 31}, 114, []))

	def test_switch_38_rests_on_the_undersides_of_two_machines(self):
		seed = load_json(ROOT / spatial.GAME.register)
		self.assertEqual(seed["positions"]["Slot"]["extrapolation"], ["ramp-under-a-lower", "ramp-under-b-lower"])
		self.assertEqual([seed["pages"][key]["board"] for key in seed["positions"]["Slot"]["extrapolation"]], ["machine of post 6651051", "machine of post 6835059"])
		slot = load_json(ROOT / curator.REPORT)["positions"]["Slot"]
		self.assertEqual((slot["status"], slot["measured"]["x"], slot["measured"]["y"], slot["extrapolation"]["disagreement"]), ("validated", 0.8, 0.886, 0.0013))
		self.assertEqual([(c.get("page"), c["offset"]) for c in slot["checks"]], [("ramp-under-b-lower", 0.0013), ("lower-under-swap-lower", 0.0239), (None, 0.0105)])
		note = self.switches[38]["physical"]["notes"]
		for text in ("the body of the switch on the plate below the ramp", "agree within 0.0013", "0.1369 beyond its controls"):
			self.assertIn(text, note)
		excerpt = (ROOT / spatial.EXCERPT).read_text(encoding="utf-8")

		def place(key: str, read: str) -> tuple[float, float]:
			page = seed["pages"][key]
			return register.project(register.homography(register._pairs(seed, key, {})), tuple(page["reads"][read]["pixel"]))

		cell = lambda point: f"({point[0]:.3f}, {point[1]:.3f})"
		for key, post in (("ramp-under-a-lower", "6651051"), ("ramp-under-b-lower", "6835059"), ("lower-under-swap-lower", "9359876, a new board being fitted")):
			tip = cell(place(key, "switch: lever tip")) if key != "lower-under-swap-lower" else "hidden"
			self.assertIn(f"| post {post} | {cell(place(key, 'switch: body'))} | {tip} | {cell(place(key, 'plate: hole 1'))} |", excerpt)
		for key in seed["positions"]["Slot"]["extrapolation"]:
			self.assertLess(register.distance(place(key, "switch: body"), place(key, "switch: body, first reader")), 0.005, key)

	def test_every_address_has_its_own_place(self):
		"""No address may sit on the part of another one, whatever kind of device either is."""
		shared: dict[tuple[float, float], set[tuple[str, int]]] = {}
		for kind, places in PLACES.items():
			found = {n: [(round(p["x"], 3), round(p["y"], 3)) for p in d["spatial"]["placements"]] for n, d in getattr(self, kind).items() if "placements" in d["spatial"]}
			self.assertEqual(found, places, kind)
			for n, points in places.items():
				for point in points:
					shared.setdefault(point, set()).add((kind, n))
		together = [{("switches", 20), ("coils", 17)}, {("switches", 24), ("coils", 18)}, {("switches", 44), ("coils", 19)}, {("switches", 33), ("coils", 6)}, {("switches", 43), ("coils", 7)},
			{("switches", 34), ("coils", 13)}, {("switches", 35), ("coils", 14)}, {("switches", 36), ("coils", 1)}, {("switches", 39), ("coils", 2)}]
		self.assertEqual(sorted(sorted(group) for group in shared.values() if len(group) > 1), sorted(sorted(group) for group in together))

	def test_each_address_sits_on_the_part_its_chart_names(self):
		seed = load_json(ROOT / spatial.GAME.register)
		for (group, n), part in PARTS.items():
			self.assertEqual(seed["positions"][spatial.GAME.plan[group, n]]["read"], part, (group, n))
		at = lambda device: (device["spatial"]["placements"][0]["x"], device["spatial"]["placements"][0]["y"])
		by = lambda axis, devices, numbers: sorted(numbers, key=lambda n: at(devices[n])[axis])
		# Printed target names: bottom to top on the side banks, left to right on the upper center one.
		self.assertEqual((by(1, self.switches, (17, 18, 19)), by(1, self.switches, (25, 26, 27)), by(1, self.switches, (29, 30, 31))), ([19, 18, 17], [27, 26, 25], [29, 30, 31]))
		self.assertEqual(by(0, self.switches, (21, 22, 23)), [21, 22, 23])
		# Each reset coil stands at the middle target of its own bank.
		for coil, target in ((9, 18), (10, 22), (11, 26), (12, 30)):
			self.assertLess(register.distance(at(self.coils[coil]), at(self.switches[target])), 0.01, coil)
		self.assertEqual(by(0, self.switches, (15, 13, 14, 16)), [15, 13, 14, 16])
		self.assertEqual(by(0, self.switches, (36, 38, 39, 40)), [36, 38, 39, 40])
		self.assertEqual(by(0, self.coils, (21, 22)), [21, 22])

	def test_a_figure_check_uses_the_leader_of_its_own_number(self):
		positions = load_json(ROOT / spatial.GAME.register)["positions"]
		numbers: dict[tuple[str, str], set[int]] = {}
		for (group, n), name in spatial.GAME.plan.items():
			if isinstance(name, str):
				numbers.setdefault((group, name), set()).add(n)
		used = {"figure-2": set(), "figure-3": set()}
		for name, item in positions.items():
			for check in item["checks"]:
				if check.get("read", "").startswith("leader "):
					figure, n = check["page"][:8], int(check["read"].split()[1])
					self.assertEqual(numbers[{"figure-2": "solenoid", "figure-3": "switch"}[figure], name], {n}, name)
					used[figure].add(n)
		self.assertEqual(used, FIGURE_LEADERS)

	def test_every_position_is_checked_on_another_picture(self):
		seed = load_json(ROOT / spatial.GAME.register)
		self.assertEqual(sorted(key for key, page in seed["pages"].items() if page.get("frame") == "table"), ["lower-board", "upper-board"])
		for name, item in seed["positions"].items():
			own = seed["pages"][item["page"]]["image"]["sha256"]
			others = [c["page"] for c in item["checks"] if "page" in c and seed["pages"][c["page"]]["image"]["sha256"] != own]
			self.assertTrue(others, name)
			# Both boards share the table's bounds, so a check on the other board's frame would agree by chance.
			board = lambda key: key.removesuffix("-board").rsplit("-", 1)[-1]
			self.assertEqual({board(key) for key in others}, {board(item["page"])}, name)

	def test_a_contradicted_position_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["sw13"].update(moved["objects"]["sw14"])
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)):
			with self.assertRaisesRegex((RuntimeError, ValueError), "sw13"):
				spatial.placements.positions(spatial.GAME, ROOT)
		moved = copy.deepcopy(seed)
		moved["pages"]["stripped-pair-lower"]["reads"]["L ramp slot right end"]["pixel"][0] += 40
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		with self.assertRaisesRegex(ValueError, "ball-ramp-right"):
			register.evaluate(moved, objects)

	def test_switch_38_needs_both_undersides_to_agree(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		moved = copy.deepcopy(seed)
		moved["pages"]["ramp-under-b-lower"]["reads"]["switch: body"]["pixel"][0] += 20
		with self.assertRaisesRegex(ValueError, "Slot.* apart"):
			register.evaluate(moved, objects)
		# The lever's tip lies too far beyond the controls of the second underside.
		tip = copy.deepcopy(seed)
		tip["positions"]["Slot"]["read"] = "switch: lever tip"
		tip["positions"]["Slot"]["checks"] = [{"page": "ramp-under-b-lower", "read": "switch: lever tip"}]
		with self.assertRaisesRegex(ValueError, "Slot: ramp-under-b-lower has no controls to hold out"):
			register.evaluate(tip, objects)
		same = copy.deepcopy(seed)
		same["pages"]["ramp-under-a-lower"]["board"] = same["pages"]["ramp-under-b-lower"]["board"]
		with self.assertRaisesRegex(ValueError, "Slot.*different boards"):
			register.evaluate(same, objects)

	def test_an_open_placement_must_be_named_and_a_settled_one_must_not(self):
		known = spatial.placements.positions(spatial.GAME, ROOT)
		known["positions"]["Slot"]["status"] = "observed"
		with patch.object(spatial.placements, "positions", return_value=known):
			with self.assertRaisesRegex(RuntimeError, "without an enclosed confirmation.*placement.switch-38"):
				spatial.placements.report(spatial.GAME, self.game, ROOT)
		with self.assertRaisesRegex(RuntimeError, "confirmed or unknown.*39"):
			spatial.placements.report(dataclasses.replace(spatial.GAME, unsettled={("switch", 39): "stale"}), self.game, ROOT)

	def test_every_open_bulb_of_a_relay_is_listed(self):
		known = spatial.placements.positions(spatial.GAME, ROOT)
		for name in ("gi-upper-kicker", spatial.GAME.plan["solenoid", 4][0]):
			known["positions"][name]["status"] = "observed"
		opened = {name for name in spatial.GAME.plan["solenoid", 4] if known["positions"][name]["status"] == "observed"}
		self.assertEqual(len(opened), 2)
		with patch.object(spatial.placements, "positions", return_value=known):
			with self.assertRaisesRegex(RuntimeError, "placement.solenoid-4-.*placement.solenoid-4-"):
				spatial.placements.report(spatial.GAME, self.game, ROOT)
			partial = {**self.game, "coverage": {**self.game["coverage"], "status": "partial"}}
			report = spatial.placements.report(dataclasses.replace(spatial.GAME, unsettled={("solenoid", 4): "open"}), partial, ROOT)
		self.assertEqual({p["placement_id"] for p in report["unresolved"]}, {f"placement.solenoid-4-{i}" for i, name in enumerate(spatial.GAME.plan["solenoid", 4], 1) if name in opened})

	def test_a_promoted_record_cannot_carry_an_open_placement(self):
		known = spatial.placements.positions(spatial.GAME, ROOT)
		known["positions"]["Slot"]["status"] = "observed"
		with patch.object(spatial.placements, "positions", return_value=known):
			with self.assertRaisesRegex(RuntimeError, "author_ready with unsettled placements"):
				spatial.placements.report(dataclasses.replace(spatial.GAME, unsettled={("switch", 38): "open"}), self.game, ROOT)

	def test_a_relay_plan_with_no_bulb_or_a_bulb_twice_is_refused(self):
		for names in ((), ("gi-upper-kicker", "gi-upper-kicker")):
			game = dataclasses.replace(spatial.GAME, plan={**spatial.GAME.plan, ("solenoid", 4): names})
			with self.assertRaisesRegex(RuntimeError, "solenoid 4: the plan names no position, or one twice"):
				spatial.placements.rows(game, self.game, ROOT)

	def test_general_illumination_relays_carry_the_bulbs_they_switch(self):
		self.assertEqual([(self.coils[n]["kind"], self.coils[n]["roles"]) for n in (4, 5)], [("gi", ["gi.upper-playfield"]), ("gi", ["gi.lower-playfield"])])
		for n, count in ((4, 7), (5, 10)):
			placements = self.coils[n]["spatial"]["placements"]
			self.assertEqual([p["id"] for p in placements], [f"placement.solenoid-{n}-{i}" for i in range(1, count + 1)])
			self.assertEqual({p["role"] for p in placements}, {"emitter"})
			self.assertNotIn("quantity", self.coils[n]["physical"])
			self.assertIn("No source prints a count", self.coils[n]["physical"]["notes"])

	def test_every_projection_is_disclosed(self):
		data = load_json(ROOT / curator.REPORT)
		disclosed = {p["placement_id"]: p["projection"] for p in data["projections"]}
		self.assertEqual({p["placement_id"] for p in data["placements"]} - set(disclosed), {f"placement.switch-{n}" for n in (13, 14, 15, 16, 40, 41)})
		devices = spatial.placements.devices_by_key(self.game)
		for row in data["placements"]:
			notes = devices[row["group"], row["address"]].get("physical", {}).get("notes", "")
			self.assertEqual(notes.count(f"Position: {disclosed.get(row['placement_id'])}."), int(row["placement_id"] in disclosed), row["placement_id"])
			if row["group"] == "lamp" and row["address"] != 45:
				self.assertEqual(row["basis"], "measured in the photo register")
			if "extrapolation" in row:
				self.assertIn("Position extrapolated from photographs of two boards", notes)

	def test_determinism_and_no_sibling_leakage(self):
		curator.check(ROOT)
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), (ROOT / curator.SEED).read_bytes())
		self.assertEqual((ROOT / curator.DEFINITION).read_bytes(), canonical_bytes(self.game))
		text = (ROOT / curator.DEFINITION).read_text(encoding="utf-8") + (ROOT / curator.KNOWLEDGE).read_text(encoding="utf-8")
		for forbidden in ("barra_l1", "barracora", "williams.barracora", "16P-510"):
			self.assertNotIn(forbidden, text.lower())

	def test_regeneration_refuses_a_stale_copy_and_a_changed_promoted_record(self):
		for directory in ("partial", "stubs"):
			with tempdir() as tmp:
				stale = Path(tmp) / "machines" / directory / "williams/pharaoh-1981.json"
				stale.parent.mkdir(parents=True)
				stale.write_bytes(canonical_bytes(self.game))
				with self.assertRaisesRegex(RuntimeError, f"a stale {directory} copy"):
					curator.guard_destination(Path(tmp))
		with tempdir() as tmp:
			record = Path(tmp) / curator.DEFINITION
			record.parent.mkdir(parents=True)
			record.write_bytes(b"changed")
			with patch.object(curator, "verify_external"), patch.object(curator, "expected_artifacts", return_value={curator.DEFINITION: canonical_bytes(self.game)}):
				with self.assertRaisesRegex(RuntimeError, "refusing to overwrite a changed author-ready definition"):
					curator.regenerate(Path(tmp))
			self.assertEqual(record.read_bytes(), b"changed")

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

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
import playfield_register as register  # noqa: E402

# Where every placed address belongs, read against the boards and the matrix names.
PLACES = {
	"switches": {
		9: (0.562, 0.946), 10: (0.103, 0.717), 11: (0.036, 0.716), 12: (0.879, 0.733), 15: (0.891, 0.342), 16: (0.924, 0.279), 17: (0.35, 0.245), 18: (0.575, 0.233),
		19: (0.474, 0.334), 20: (0.108, 0.599), 21: (0.155, 0.472), 22: (0.202, 0.196), 23: (0.843, 0.419), 24: (0.135, 0.301), 25: (0.687, 0.156), 26: (0.743, 0.173),
		27: (0.799, 0.189), 28: (0.377, 0.129), 29: (0.49, 0.125), 30: (0.601, 0.121), 31: (0.78, 0.131), 32: (0.078, 0.889), 33: (0.561, 0.432), 34: (0.51, 0.416),
		35: (0.459, 0.4), 36: (0.408, 0.383), 37: (0.357, 0.367), 38: (0.056, 0.397), 39: (0.961, 0.336), 40: (0.114, 0.034), 41: (0.191, 0.724), 42: (0.808, 0.744),
	},
	"lamps": {
		7: (0.072, 0.793), 8: (0.87, 0.786), 9: (0.337, 0.747), 10: (0.386, 0.748), 11: (0.435, 0.748), 12: (0.485, 0.748), 13: (0.534, 0.748), 14: (0.582, 0.747),
		15: (0.631, 0.747), 16: (0.68, 0.747), 17: (0.509, 0.648), 18: (0.438, 0.693), 19: (0.579, 0.692), 20: (0.152, 0.633), 21: (0.212, 0.5), 22: (0.22, 0.234),
		23: (0.798, 0.448), 24: (0.111, 0.329), 25: (0.656, 0.187), 26: (0.71, 0.203), 27: (0.764, 0.218), 28: (0.37, 0.086), 29: (0.483, 0.082), 30: (0.592, 0.078),
		31: (0.704, 0.073), 32: (0.447, 0.041), 33: (0.529, 0.456), 34: (0.479, 0.44), 35: (0.426, 0.424), 36: (0.374, 0.408), 37: (0.323, 0.391), 38: (0.104, 0.506),
		39: (0.89, 0.453), 40: (0.912, 0.163), 41: (0.475, 0.496), 42: (0.425, 0.48), 43: (0.372, 0.464), 44: (0.322, 0.448), 45: (0.27, 0.432), 46: (0.143, 0.536),
		47: (0.857, 0.484), 48: (0.454, 0.861), 49: (0.278, 0.641), 50: (0.247, 0.617), 51: (0.215, 0.591), 52: (0.181, 0.566), 53: (0.741, 0.597), 54: (0.768, 0.57),
		55: (0.795, 0.543), 56: (0.823, 0.517), 57: (0.626, 0.288), 58: (0.676, 0.292), 59: (0.724, 0.296), 60: (0.687, 0.257), 61: (0.836, 0.285), 62: (0.854, 0.256),
		63: (0.873, 0.227), 64: (0.89, 0.198),
	},
	"coils": {
		1: (0.562, 0.946), 2: (0.561, 0.432), 3: (0.51, 0.416), 4: (0.459, 0.4), 5: (0.408, 0.383), 6: (0.357, 0.367), 7: (0.465, 0.398), 17: (0.191, 0.724),
		18: (0.474, 0.334), 19: (0.575, 0.233), 20: (0.35, 0.245),
	},
}
# The 28 lamp holes in the wood and the three jet bumpers that relay 11 lights.
ILLUMINATION = [
	(0.879, 0.642), (0.938, 0.583), (0.826, 0.731), (0.908, 0.53), (0.941, 0.496), (0.889, 0.385), (0.946, 0.287), (0.931, 0.073),
	(0.901, 0.035), (0.184, 0.744), (0.811, 0.099), (0.79, 0.165), (0.732, 0.148), (0.651, 0.123), (0.542, 0.128), (0.433, 0.131),
	(0.211, 0.815), (0.261, 0.142), (0.174, 0.081), (0.098, 0.093), (0.087, 0.138), (0.162, 0.183), (0.146, 0.268), (0.053, 0.377),
	(0.122, 0.438), (0.055, 0.546), (0.072, 0.591), (0.066, 0.03), (0.35, 0.245), (0.575, 0.233), (0.474, 0.334),
]
# The part of the board that each address belongs to, under the name that an independent reader gave it.
PARTS = {
	"lamps": {
		7: "special left", 8: "special right", **dict(zip(range(9, 17), ("x2", "x3", "x4", "x5", "x7", "x10", "x15", "x20"))), 17: "rack top", 18: "rack left", 19: "rack right",
		20: "insert B", 21: "insert A", 22: "insert L left", 23: "insert L right", 24: "insert left wedge", 25: "insert C", 26: "insert U", 27: "insert E",
		28: "insert P", 29: "insert O left", 30: "insert O right", 31: "insert L top", 32: "insert EXTRA BALL",
		**{32 + n: f"ball {n}" for n in range(1, 16) if n != 8}, 40: "insert 8", 48: "shoot again",
		**{48 + n: f"chain6 {value}" for n, value in enumerate((10, 20, 30, 50), 1)}, **{52 + n: f"chain7 {value}" for n, value in enumerate((10, 20, 30, 50), 1)},
		57: "triangle 10", 58: "triangle 20", 59: "triangle 30", 60: "insert 50 centre", **{60 + n: f"chain8 {value}" for n, value in enumerate((20, 40, 60, 100), 1)},
	},
	"switches": {
		9: "outhole opening", 10: "return slot inner left", 11: "return slot outer left", 12: "return slot right", 17: "ring upper left", 18: "ring upper right", 19: "ring lower",
		20: "target slot B", 21: "target slot A", 22: "target slot L left", 23: "target slot L right", 25: "target C", 26: "target U", 27: "target E",
		28: "lane slot P", 29: "lane slot O left", 30: "lane slot O right", 31: "lane slot L", 32: "tilt foot", **{32 + n: f"drop {n}" for n in range(1, 6)},
		38: "target slot 6", 39: "target slot 7", 40: "target slot 8", 41: "kicker slot", 42: "right island hole 2",
	},
}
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
		self.assertEqual([(c["definition"], c["missing"], c["completion_score"]) for c in claims], [(curator.DEFINITION.as_posix(), [], 100)])
		self.assertEqual({d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID}, {"lsrcu_l2", "lsrcu_l3"})
		for directory in ["partial", "stubs"]:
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
		self.assertEqual({n: self.switches[n]["roles"] for n in range(1, 65) if "roles" in self.switches[n]}, {n: [role] for n, role in curator.CABINET_ROLES.items()})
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
		self.assertEqual({n for n, d in coils.items() if d == ("relay", "used")}, {25})
		self.assertEqual(coils[11], ("gi", "used"))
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

	def test_schema_validation_and_author_ready_gate(self):
		self.assertEqual(validate_machine(self.game, ROOT), [])
		self.assertEqual((self.game["coverage"]["status"], self.game["coverage"]["missing"]), ("author_ready", []))
		self.assertEqual(set(self.game["coverage"]["dimensions"].values()), {"validated"})
		self.assertEqual(self.game["conflicts"], [])
		self.assertEqual(validate_against_schema(load_json(ROOT / curator.RUNTIME), ROOT / "schemas/evidence.schema.json", curator.RUNTIME.as_posix()), [])

	def test_every_playfield_device_is_placed_and_validated(self):
		placed = {(kind, n): d["spatial"]["placements"] for kind in ("switches", "lamps", "coils") for n, d in getattr(self, kind).items() if "placements" in d["spatial"]}
		self.assertEqual({n for kind, n in placed if kind == "switches"}, {*range(9, 13), *range(15, 43)})
		self.assertEqual({n for kind, n in placed if kind == "lamps"}, set(range(7, 65)))
		self.assertEqual({n for kind, n in placed if kind == "coils"}, {*range(1, 8), 11, *range(17, 21)})
		self.assertEqual({key: len(items) for key, items in placed.items() if len(items) != 1}, {("coils", 11): 31})
		for key, items in placed.items():
			for p in items:
				self.assertEqual(p["provenance"]["status"], "validated", key)
				self.assertIn(curator.TABLE, p["provenance"]["source_refs"], key)
				self.assertTrue({curator.PHOTOS, curator.OWNER_BOARDS} & set(p["provenance"]["source_refs"]), key)
		broken = copy.deepcopy(self.game)
		next(d for d in broken["outputs"] if d["id"] == self.lamps[7]["id"])["spatial"]["placements"] = []
		self.assertTrue(validate_machine(broken, ROOT))

	def test_every_address_has_its_own_place(self):
		at = lambda d: [(round(p["x"], 3), round(p["y"], 3)) for p in d["spatial"].get("placements", [])]
		for kind, places in PLACES.items():
			self.assertEqual({n: at(d)[0] for n, d in getattr(self, kind).items() if len(at(d)) == 1}, places, kind)
		self.assertEqual(at(self.coils[11]), ILLUMINATION)
		self.assertEqual(len(set(ILLUMINATION)), 31)
		# The bumpers' lamps apart, no lamp hole is the place of another device.
		others = {place for places in PLACES.values() for place in places.values()}
		self.assertEqual({place for place in ILLUMINATION if place in others}, {PLACES["switches"][n] for n in (17, 18, 19)})
		shared: dict[tuple[float, float], set[tuple[str, int]]] = {}
		for kind, places in PLACES.items():
			for n, place in places.items():
				shared.setdefault(place, set()).add((kind, n))
		together = [{("switches", 31 + n), ("coils", n)} for n in range(2, 7)] + [{("switches", s), ("coils", c)} for c, s in curator.SPECIAL_SWITCHES.items()] + [{("switches", 9), ("coils", 1)}]
		self.assertEqual(sorted(sorted(g) for g in shared.values() if len(g) > 1), sorted(sorted(g) for g in together))

	def test_each_address_sits_on_the_part_its_name_says(self):
		seed = load_json(ROOT / spatial.GAME.register)
		for kind, parts in PARTS.items():
			for n, part in parts.items():
				self.assertEqual(seed["positions"][spatial.GAME.plan[{"lamps": "lamp", "switches": "switch"}[kind], n]]["read"], part, (kind, n))
		by = lambda axis, kind, numbers: sorted(numbers, key=lambda n: PLACES[kind][n][axis])
		# Ball 1 is at the right end of both slanted rows and of the bank behind them.
		for kind, row in (("switches", range(33, 38)), ("lamps", range(33, 38)), ("lamps", range(41, 46))):
			self.assertEqual(by(0, kind, row), list(row)[::-1])
		# The value chains count up towards their target.
		for chain in (range(49, 53), range(53, 57), range(61, 65)):
			self.assertEqual(by(1, "lamps", chain), list(chain)[::-1])
		for row in (range(9, 17), range(25, 28), range(28, 32), range(57, 60)):
			self.assertEqual(by(0, "lamps", row), list(row))
		self.assertEqual((by(0, "switches", range(25, 28)), by(0, "switches", range(28, 32))), ([25, 26, 27], [28, 29, 30, 31]))
		self.assertEqual(by(0, "switches", (11, 10, 12)), [11, 10, 12])
		# The bank coil sits between the ends of the bank.
		self.assertTrue(PLACES["switches"][37][0] < PLACES["coils"][7][0] < PLACES["switches"][33][0])

	def test_the_bell_the_tilt_switch_and_the_illumination_follow_the_photographs(self):
		self.assertEqual((self.coils[14]["roles"], self.coils[14]["physical"]["location"], self.coils[14]["spatial"]["reason"]), (["cabinet.bell"], "cabinet", "cabinet_or_service"))
		self.assertEqual(self.coils[14]["spatial"]["provenance"]["source_refs"], [curator.OWNER_BOARDS])
		self.assertIn("weighted leaf switch", self.switches[32]["physical"]["notes"])
		seed = load_json(ROOT / spatial.GAME.register)
		tilt = seed["positions"]["playfield-tilt"]
		self.assertEqual({tilt["page"], *(c["page"] for c in tilt["checks"])}, {"underside-1", "underside-2", "underside-3"})
		self.assertEqual((self.coils[11]["id"], self.coils[11]["roles"]), ("relay.general-illumination-relay", ["gi.playfield-and-backbox"]))
		self.assertEqual({p["role"] for p in self.coils[11]["spatial"]["placements"]}, {"emitter"})
		for n in range(1, 29):
			item = seed["positions"][f"gi-{n:02d}"]
			# Each lamp hole is seen on both sides of the comparison: two different boards.
			boards = {seed["pages"][p]["board"] for p in [item["page"], *(c["page"] for c in item["checks"] if "page" in c)]}
			self.assertGreater(len(boards), 1, n)
			self.assertIn({"object": f"Bulb_Prim_{n:03d}"}, item["checks"])

	def test_every_projection_is_disclosed(self):
		"""A placement is either the part itself or says what stands for it, in the report and on the device."""
		direct = {("switch", n) for n in (10, 11, 12, 28, 29, 30, 31)}
		data = load_json(ROOT / curator.REPORT)
		disclosed = {p["placement_id"]: p["projection"] for p in data["projections"]}
		self.assertEqual({p["placement_id"] for p in data["placements"]} - set(disclosed), {f"placement.{group}-{n}" for group, n in direct})
		devices = spatial.placements.devices_by_key(self.game)
		for row in data["placements"]:
			notes = devices[row["group"], row["address"]].get("physical", {}).get("notes", "")
			self.assertEqual(f"Position: {disclosed.get(row['placement_id'])}." in notes, row["placement_id"] in disclosed, row["placement_id"])
		self.assertIn("crank", disclosed["placement.switch-24"])

	def test_a_recorded_coordinate_beyond_the_limit_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		moved = copy.deepcopy(geometry)
		moved["objects"]["sw33p"].update(moved["objects"]["sw34p"])
		with patch.object(spatial.placements, "read_seeds", return_value=(moved, seed)), self.assertRaisesRegex((RuntimeError, ValueError), "sw33p"):
			spatial.placements.positions(spatial.GAME, ROOT)

	def test_a_contradicted_or_unenclosed_position_stops_the_build(self):
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		self.assertTrue(all(p["enclosed"] for p in register.evaluate(seed, objects)["positions"].values()))
		moved = copy.deepcopy(seed)
		moved["pages"]["underside-2"]["reads"]["tilt foot"]["pixel"][0] += 80
		with self.assertRaisesRegex(ValueError, "playfield-tilt: its checks"):
			register.evaluate(moved, objects)
		# Without the controls at the front left of the undersides nothing encloses the tilt switch, and the report refuses the record.
		bare = copy.deepcopy(seed)
		frame = bare["pages"]["table-playfield"]
		for page in ("underside-1", "underside-2", "underside-3"):
			bare["pages"][page]["controls"] = [c for c in bare["pages"][page]["controls"] if not (
				(pixel := frame["reads"][c["read"]]["pixel"])[0] / frame["image"]["width"] < 0.2 and pixel[1] / frame["image"]["height"] > 0.8)]
		with patch.object(spatial.placements, "read_seeds", return_value=(geometry, bare)):
			self.assertEqual(spatial.placements.positions(spatial.GAME, ROOT)["positions"]["playfield-tilt"]["status"], "observed")
			with self.assertRaisesRegex(RuntimeError, "placement.switch-32"):
				spatial.placements.report(spatial.GAME, self.game, ROOT)

	def test_no_check_belongs_to_a_neighbouring_part(self):
		"""The limit is wider than the distance between some holes, so each check must also lie nearest to its own position."""
		geometry, seed = spatial.placements.read_seeds(spatial.GAME, ROOT)
		objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
		frame = seed["pages"]["table-playfield"]
		on_frame = lambda pixel: (pixel[0] / frame["image"]["width"], pixel[1] / frame["image"]["height"])
		fits = {}
		for key, page in seed["pages"].items():
			if page.get("frame") != "table":
				fits[key] = register.homography([(tuple(c["pixel"]), on_frame(frame["reads"][c["read"]]["pixel"]) if "read" in c else objects[c["object"]]) for c in page["controls"]])
		places = {name: (p["x"], p["y"]) for name, p in register.evaluate(seed, objects)["positions"].items()}
		for name, item in seed["positions"].items():
			for check in item["checks"]:
				# The bank coil shares the slot of the middle target.
				if "page" not in check or name == "five-bank":
					continue
				pixel = seed["pages"][check["page"]]["reads"][check["read"]]["pixel"]
				at = on_frame(pixel) if check["page"] == "table-playfield" else register.project(fits[check["page"]], pixel)
				nearest = min(places, key=lambda other: register.distance(at, places[other]))
				if nearest != "five-bank":
					self.assertLess(register.distance(places[nearest], places[name]), 0.004, (name, check, nearest))
		for n in range(1, 29):
			for check in seed["positions"][f"gi-{n:02d}"]["checks"]:
				self.assertNotIn("leaf", check.get("read", ""), n)

	def test_every_position_is_checked_on_another_picture(self):
		seed = load_json(ROOT / spatial.GAME.register)
		self.assertEqual([key for key, page in seed["pages"].items() if page.get("frame") == "table"], ["table-playfield"])
		for name, item in seed["positions"].items():
			own = seed["pages"][item["page"]]["image"]["sha256"]
			self.assertTrue([c for c in item["checks"] if "page" in c and seed["pages"][c["page"]]["image"]["sha256"] != own], name)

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

	def test_guard_refuses_stale_copies_and_a_changed_definition(self):
		for directory in ("partial", "stubs"):
			with tempdir() as tmp:
				stale = Path(tmp) / "machines" / directory / "williams/laser-cue-1984.json"
				stale.parent.mkdir(parents=True)
				stale.write_text("{}")
				for action in (curator.check, curator.regenerate):
					with self.assertRaisesRegex(RuntimeError, f"stale {directory} copy"):
						action(Path(tmp))
		with tempdir() as tmp:
			destination = Path(tmp) / curator.DEFINITION
			destination.parent.mkdir(parents=True)
			destination.write_bytes(b"changed")
			with patch.object(curator, "verify_external"), patch.object(curator, "expected_artifacts", return_value={curator.DEFINITION: b"new"}):
				with self.assertRaisesRegex(RuntimeError, "refusing to overwrite a changed author-ready definition"):
					curator.regenerate(Path(tmp))
			self.assertEqual(destination.read_bytes(), b"changed")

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

from __future__ import annotations

import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "williams" / "white-water-1993.json"
PARTIAL_PATH = ROOT / "machines" / "partial" / "williams" / "white-water-1993.json"
DEFINITION_PATH = AUTHOR_READY_PATH
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "white-water-1993.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "white-water.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-fliptronic.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "white-water-1993.json"

DRIVER_IDS = {
	"ww_l5", "ww_d5", "ww_lh5", "ww_lh6", "ww_lh6c", "ww_l4", "ww_d4", "ww_l3", "ww_d3",
	"ww_l2", "ww_d2", "ww_p8", "ww_p9", "ww_p6",
	"ww_bfr01", "ww_bfr01b", "ww_bfr01c", "ww_bfr01d", "ww_bfr01e",
}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {11, 12, 67, 72, 81, 82, 83, 84, 85, 88}
OPTO_ADDRESSES = {61, 62, 63, 64, 65, 66, 68, 86, 87}
PINMAME_NORMALIZED_OPTO_ADDRESSES = OPTO_ADDRESSES
AUX_LAMP_ADDRESSES = set(range(91, 99)) | set(range(101, 109))

# Placement numbers and positions of the playfield G.I. sockets, per public string.
GI_SOCKETS = {
	0: {
		20: (0.084496, 0.030884),
		21: (0.14703, 0.284223),
		22: (0.297868, 0.284726),
		23: (0.289015, 0.219512),
		24: (0.445662, 0.273675),
		25: (0.889077, 0.270185),
		26: (0.597949, 0.170504),
		27: (0.925596, 0.062205),
		28: (0.76403, 0.038537),
		29: (0.734704, 0.234431),
		30: (0.584603, 0.307178),
		31: (0.645655, 0.341211),
		32: (0.616953, 0.371582),
		33: (0.626871, 0.396424),
		34: (0.038358, 0.353198),
	},
	1: {
		16: (0.839592, 0.37793),
		18: (0.044313, 0.458105),
		19: (0.088788, 0.490112),
		20: (0.093079, 0.515137),
		21: (0.097639, 0.540771),
		22: (0.101931, 0.566406),
		24: (0.686754, 0.48341),
		25: (0.908207, 0.482965),
		26: (0.808768, 0.568005),
		27: (0.956867, 0.413696),
	},
	2: {
		1: (0.803874, 0.744388),
		2: (0.757241, 0.795849),
		3: (0.69655, 0.81497),
		4: (0.102635, 0.74384),
		5: (0.210608, 0.815112),
		6: (0.149606, 0.79585),
		9: (0.709601, 0.721011),
		10: (0.688127, 0.75645),
		12: (0.191395, 0.715705),
		13: (0.218784, 0.758951),
		22: (0.043455, 0.647217),
	},
}


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {
		item["binding"]["device"]: item
		for item in definition[collection]
		if item["binding"]["group"] == group
	}


def _run_curator_without_mode() -> None:
	"""Invoke the curator's CLI with no mode so argparse rejects it instead of writing files."""
	import curate_white_water as curator
	import sys

	argv = sys.argv
	sys.argv = ["curate_white_water.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


class WhiteWaterDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_author_ready_identity_and_coverage(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["physical_wiring"])
		for dimension, state in self.definition["coverage"]["dimensions"].items():
			self.assertIn(state, {"validated", "not_applicable"}, dimension)
		self.assertEqual("williams.white-water.1993", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(2768, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1993, self.definition["machine"]["year"])
		self.assertEqual("pinmame.wpc-fliptronic", self.definition["controller"]["platform"])
		self.assertEqual("0x8", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_the_opto_polarity_sweep_found_zero_disagreement(self) -> None:
		# Unlike Monster Bash's Dracula-position optos, every address White Water prints with opto/
		# proximity construction is also normalized by wwGameData's inverted-switch mask, so there is
		# no conflicts entry for switch polarity on this machine.
		self.assertEqual([], self.definition["conflicts"])

	def test_the_stale_partial_artifact_is_gone(self) -> None:
		self.assertFalse(PARTIAL_PATH.exists())
		self.assertTrue(DEFINITION_PATH.is_file())
		self.assertTrue(KNOWLEDGE_PATH.is_file())

	def test_every_ww_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		for driver in self.definition["drivers"]:
			self.assertIn(driver["physical_compatibility"], {"identical", "compatible"}, driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual("ww_l5", by_id["ww_lh6"]["clone_of"])
		self.assertNotIn("clone_of", by_id["ww_l5"])

	def test_the_full_wpc_fliptronic_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(bindings(self.definition, "inputs", "pinmame.input.dip")))
		for address in sorted(UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_printed_opto_polarity_is_recorded_even_where_pinmame_does_not_normalize_it(self) -> None:
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {24}):
			switch = self.switches[address]
			self.assertEqual(address in OPTO_ADDRESSES, switch["normally_closed"], address)
			if address in OPTO_ADDRESSES:
				self.assertEqual("opto", switch["physical"]["switch_type"], address)
		self.assertEqual("constant", self.switches[24]["kind"])
		self.assertTrue(self.switches[24]["constant_active"])
		self.assertTrue(self.switches[24]["initial_active"])
		self.assertEqual("constant", self.switches[24]["spatial"]["reason"])

	def test_column_6_and_8_opto_masks_cover_every_printed_opto_address(self) -> None:
		import curate_white_water as curator

		# Column 6's inverted-switch mask is 0xbf = 0b10111111: bits 0-5 and 7 set, covering rows
		# 1-6 and 8 (switches 61-66, 68). The only clear bit is bit 6 (row 7 = switch 67), which is
		# printed "Not Used" anyway. Column 8's mask is 0x60 = 0b01100000, covering rows 6-7
		# (switches 86, 87). Together these are exactly OPTO_SWITCHES -- a clean sweep.
		self.assertEqual(0xBF, 0b10111111)
		self.assertEqual(1, (0xBF >> 5) & 1)
		self.assertEqual(0, (0xBF >> 6) & 1)
		self.assertEqual(curator.OPTO_SWITCHES, curator.PINMAME_NORMALIZED_OPTO_SWITCHES)
		self.assertEqual({61, 62, 63, 64, 65, 66, 68, 86, 87}, curator.OPTO_SWITCHES)

	def test_flipper_positions(self) -> None:
		for address in (111, 112, 113, 114, 115, 116):
			self.assertEqual("used", self.switches[address]["availability"], address)
		for address in (117, 118):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		self.assertFalse(self.switches[112]["normally_closed"])
		self.assertFalse(self.switches[114]["normally_closed"])
		self.assertFalse(self.switches[116]["normally_closed"])
		self.assertFalse(self.switches[111]["normally_closed"])
		self.assertFalse(self.switches[113]["normally_closed"])
		self.assertFalse(self.switches[115]["normally_closed"])
		self.assertNotIn("normally_closed", self.switches[117])
		# F7/F8 are unfitted (no upper-left flipper), but the switch-matrix wiring page still prints
		# their generic column template, so both retain a wiring record despite being unused.
		self.assertIn("wiring", self.switches[117])
		self.assertIn("wiring", self.switches[118])

	def test_the_full_wpc_fliptronic_output_space_is_enumerated_with_honest_kinds(self) -> None:
		expected_solenoids = set(range(1, 51))
		self.assertEqual(expected_solenoids, set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES | AUX_LAMP_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(0, 5)), set(self.gi))
		for address in list(range(8, 10)) + list(range(15, 25)):
			self.assertEqual("flasher", self.solenoids[address]["kind"], address)
		for address in (25, 26):
			self.assertEqual("motor", self.solenoids[address]["kind"], address)
		for address in (27, 28):
			self.assertEqual("control_signal", self.solenoids[address]["kind"], address)
		for address in (29, 30):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("used", self.solenoids[address]["availability"], address)
		self.assertEqual("virtual", self.solenoids[31]["kind"])
		self.assertEqual("used", self.solenoids[31]["availability"])
		self.assertEqual(["internal.wpc-state"], self.solenoids[31]["roles"])
		self.assertEqual("virtual", self.solenoids[31]["spatial"]["reason"])
		self.assertIn("no physical Game-On solenoid", self.solenoids[31]["physical"]["notes"])
		self.assertIn('SolCallback(31)="TiltSol"', self.solenoids[31]["physical"]["notes"])
		self.assertEqual("virtual", self.solenoids[32]["kind"])
		self.assertEqual("unused", self.solenoids[32]["availability"])
		self.assertEqual(["internal.unused.wpc-output"], self.solenoids[32]["roles"])
		self.assertEqual("virtual", self.solenoids[32]["spatial"]["reason"])
		for address in range(37, 45):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("unused", self.solenoids[address]["availability"], address)
		for address in (49, 50):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)

	def test_only_three_flippers_are_fitted(self) -> None:
		for address in (33, 34, 45, 46, 47, 48):
			self.assertEqual("used", self.solenoids[address]["availability"], address)
		for address in (35, 36):
			self.assertEqual("unused", self.solenoids[address]["availability"], address)
			self.assertEqual("unused", self.solenoids[address]["spatial"]["reason"], address)

	def test_flipper_power_and_hold_windings_have_the_exact_sourced_backbox_pins(self) -> None:
		# The printed Flipper Circuits table (page 3-8) gives one shared playfield-side connector per
		# physical coil (both windings share the coil's own plug) but only a combined "pin,pin"
		# backbox cell with no indication of which pin is which winding. The A-15472 Fliptronic II
		# Board Interboard Wiring page (3-36) labels every J902 pin individually: the hold winding is
		# the lower-numbered pin, the power winding the higher, for all three positions. An earlier
		# revision of this curator both collapsed both windings onto the shared playfield value (which
		# the author-ready duplicate-output-connection validator caught) and then, when splitting them,
		# assumed the unlabeled combined cell was printed power-then-hold, which is backwards for all
		# six pins; this asserts the exact sourced pins so that mistake cannot silently return.
		expected = {
			33: ("J907-4,5", "J902-6", "Blk-Yel"),
			34: ("J907-4,5", "J902-4", "Org-Vio"),
			45: ("J907-8,9", "J902-13", "Blu-Vio"),
			46: ("J907-8,9", "J902-11", "Org-Grn"),
			47: ("J907-6,7", "J902-9", "Blu-Gry"),
			48: ("J907-6,7", "J902-7", "Org-Blu"),
		}
		seen_control_connections: set[str] = set()
		for address, (power_connection, control_connection, control_wire) in expected.items():
			wiring = self.solenoids[address]["wiring"]
			self.assertEqual("A-15472 Fliptronic II board", wiring["board"], address)
			self.assertEqual(power_connection, wiring["power_connection"], address)
			self.assertEqual(control_connection, wiring["control_connection"], address)
			self.assertEqual(control_wire, wiring["control_wire"], address)
			self.assertNotIn(control_connection, seen_control_connections)
			seen_control_connections.add(control_connection)
		self.assertEqual("FL-11630", self.solenoids[33]["physical"]["part_number"])
		self.assertEqual("FL-11630", self.solenoids[34]["physical"]["part_number"])

	def test_every_standard_solenoid_is_fitted(self) -> None:
		# Unlike Monster Bash, White Water genuinely has a fitted knocker: solenoid 7 is printed
		# with a real drive/voltage connection and a coil part number, not a blank one.
		for address in range(1, 29):
			self.assertEqual("used", self.solenoids[address]["availability"], address)
		self.assertEqual("Knocker", self.solenoids[7]["label"])
		self.assertEqual("coil", self.solenoids[7]["kind"])

	def test_auxiliary_chase_lamps_are_backbox_devices(self) -> None:
		for address in sorted(AUX_LAMP_ADDRESSES):
			lamp = self.lamps[address]
			self.assertEqual("used", lamp["availability"], address)
			self.assertEqual("not_applicable", lamp["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", lamp["spatial"]["reason"], address)
			self.assertEqual(["cabinet.chase-lamp"], lamp["roles"], address)

	def test_lamps_17_and_55_are_fitted_and_validated(self) -> None:
		# Both primitives use the table's world-space baked-mesh convention. The photographs of the raised
		# sign triangulate the bulbs onto the same points.
		expected = {17: (0.410223, 0.203674), 55: (0.484106, 0.170648)}
		for address, (x, y) in expected.items():
			lamp = self.lamps[address]
			self.assertEqual("used", lamp["availability"], address)
			self.assertEqual("validated", lamp["spatial"]["status"], address)
			placements = lamp["spatial"]["placements"]
			self.assertEqual(1, len(placements), address)
			self.assertAlmostEqual(x, placements[0]["x"], places=6, msg=address)
			self.assertAlmostEqual(y, placements[0]["y"], places=6, msg=address)
			self.assertEqual("validated", placements[0]["provenance"]["status"], address)
			self.assertIn("photographs.white-water.whirlpool-sign", placements[0]["provenance"]["source_refs"], address)
			self.assertIn("vpx-table.ww-flupper", placements[0]["provenance"]["source_refs"], address)
		self.assertIn("Primitive99", self.lamps[17]["physical"]["notes"])
		self.assertIn("Primitive100", self.lamps[55]["physical"]["notes"])
		self.assertIn("world-space baked-mesh", self.lamps[17]["physical"]["notes"])
		self.assertIn("world-space baked-mesh", self.lamps[55]["physical"]["notes"])
		self.assertIn("balloon", self.lamps[17]["physical"]["notes"])

	def test_photographs_triangulate_lamps_17_and_55_onto_their_placements(self) -> None:
		import curate_white_water as curator
		import photo_triangulate

		seed = load_json(curator.PHOTO_TRIANGULATION)
		self.assertEqual([curator.TABLE_BOUNDS.split("right=")[1].split()[0], "2092"], [str(value) for value in seed["bounds"]])
		result = photo_triangulate.measure(seed)
		self.assertEqual(3, len(result["leave_one_out"]))
		for name, check in result["leave_one_out"].items():
			self.assertLess(check["rms"], 0.01, name)
			self.assertLess(check["max"], 0.045, name)
			artwork = [distance for control, distance in check["controls"].items() if not control.startswith("D")]
			self.assertLess(max(artwork), 0.03, name)
		for address in (17, 55):
			target = result["targets"][f"lamp.matrix-{address}"]
			placement = self.lamps[address]["spatial"]["placements"][0]
			# In this first fit the controls stop short of the sign's height; the camera seed checks above it.
			self.assertFalse(target["enclosed"], address)
			self.assertLess(math.dist(target["position"], (placement["x"], placement["y"])), 0.015, address)
			self.assertAlmostEqual(232, target["height"], delta=10, msg=address)
		moved = json.loads(json.dumps(seed))
		moved["photographs"]["pinside-89b6de4332fc"]["targets"]["lamp.matrix-17"][0] += 100
		self.assertGreater(
			math.dist(photo_triangulate.measure(moved)["targets"]["lamp.matrix-17"]["position"], result["targets"]["lamp.matrix-17"]["position"]),
			0.01,
		)

	def test_triangulation_recovers_a_known_point_and_refuses_thin_evidence(self) -> None:
		import photo_triangulate

		points = {f"p{i}": [float(x), float(y), float(z)] for i, (x, y, z) in enumerate(
			(x, y, z) for x in (0, 450, 900) for y in (0, 1000, 2000) for z in (0, 150)
		)}
		cameras = ([450.0, 3000.0, 1500.0], [-300.0, 2800.0, 1700.0])

		def view(camera: list[float], point: list[float]) -> list[float]:
			x, y, z = (a - c for a, c in zip(point, camera))
			depth = -0.8 * y - 0.6 * z
			return [1000 * x / depth, 1000 * (0.6 * y - 0.8 * z) / depth]

		sights = [(photo_triangulate.fit(points, {k: view(c, p) for k, p in points.items()}), view(c, [400.0, 500.0, 230.0])) for c in cameras]
		for expected, actual in zip([400.0, 500.0, 230.0], photo_triangulate.triangulate(sights)):
			self.assertAlmostEqual(expected, actual, places=3)
		with self.assertRaises(ValueError):
			photo_triangulate.triangulate(sights[:1])
		with self.assertRaises(ValueError):
			photo_triangulate.fit(points, {k: view(cameras[0], points[k]) for k in list(points)[:9]})

	def test_enclosure_is_judged_in_all_three_dimensions(self) -> None:
		import photo_triangulate

		box = [[float(x), float(y), float(z)] for x in (0, 10) for y in (0, 10) for z in (0, 10)]
		self.assertTrue(photo_triangulate.enclosed([5.0, 5.0, 5.0], box))
		self.assertFalse(photo_triangulate.enclosed([5.0, 5.0, 11.0], box))
		self.assertFalse(photo_triangulate.enclosed([11.0, 5.0, 5.0], box))
		self.assertFalse(photo_triangulate.enclosed([5.0, 5.0, 0.0], [p for p in box if p[2] == 0]))
		# Nearly collinear controls on an edge leave the hull unchanged.
		slab = [[x, y, z] for x in (0.0, 1.0) for y in (0.0, 1.0) for z in (0.0, 0.02)]
		slab += [[0.001, 0.0, 0.0], [0.0, 0.000003, 0.0]]
		self.assertTrue(photo_triangulate.enclosed([0.5, 0.5, 0.01], slab))
		self.assertFalse(photo_triangulate.enclosed([0.5, 0.5, 0.03], slab))
		sheet = [[x, y, z] for x in (0.0, 1.0) for y in (0.0, 1.0) for z in (0.0, 2e-7)]
		self.assertFalse(photo_triangulate.enclosed([0.5, 0.5, 1.0], sheet))
		self.assertFalse(photo_triangulate.enclosed([0.5, 0.5, 1e-7], sheet))

	def test_check_refuses_a_missing_or_disagreeing_triangulation_seed(self) -> None:
		import curate_white_water as curator

		with tempfile.TemporaryDirectory() as folder:
			path = Path(folder) / "seed.json"
			with self.assertRaisesRegex(RuntimeError, "missing"):
				curator.check_triangulation(path)
			seed = load_json(curator.PHOTO_TRIANGULATION)
			fewer = {**seed, "photographs": dict(list(seed["photographs"].items())[1:])}
			path.write_text(json.dumps(fewer), encoding="utf-8")
			with self.assertRaisesRegex(RuntimeError, "three cited"):
				curator.check_triangulation(path)
			name, *others = list(seed["photographs"])
			reused = json.loads(json.dumps(seed))
			for other in others:
				reused["photographs"][other].update({key: seed["photographs"][name][key] for key in ("path", "sha256")})
			path.write_text(json.dumps(reused), encoding="utf-8")
			with self.assertRaisesRegex(RuntimeError, "three cited"):
				curator.check_triangulation(path)
			shifted = json.loads(json.dumps(seed))
			shifted["photographs"][name]["targets"]["lamp.matrix-17"][0] += 50
			path.write_text(json.dumps(shifted), encoding="utf-8")
			with self.assertRaises(RuntimeError):
				curator.check_triangulation(path)
			# One read on the artwork beside the bulb, or one picture's reads under another's name, stays
			# within the numeric limits.
			beside = json.loads(json.dumps(seed))
			beside["photographs"]["pinside-20003e5f5456"]["targets"]["lamp.matrix-17"][0] -= 50
			swapped = json.loads(json.dumps(seed))
			for key in ("reads", "targets", "width", "height"):
				swapped["photographs"][others[0]][key] = seed["photographs"][others[1]][key]
			outside = json.loads(json.dumps(seed))
			outside["photographs"][name]["targets"]["lamp.matrix-17"][0] = float("nan")
			for changed, message in ((beside, "checked on"), (swapped, "checked on"), (outside, "outside its frame")):
				path.write_text(json.dumps(changed), encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, message):
					curator.check_triangulation(path)
			for photograph in seed["photographs"].values():
				photograph["targets"]["lamp.matrix-55"][0] += 60
			path.write_text(json.dumps(seed), encoding="utf-8")
			with self.assertRaisesRegex(RuntimeError, "lamp 55"):
				curator.check_triangulation(path)

	def test_photograph_hashes_match_the_retained_folders(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("retained review artifacts are not configured")
		import curate_white_water as curator
		from build_external_evidence_manifest import check_manifest, sha256_file

		folder = Path(root) / "white-water"
		self.assertEqual(curator.PHOTOS_MANIFEST_SHA256, check_manifest(folder / "gallery-photographs", "ww_l5"))
		self.assertEqual(curator.SIGN_PHOTOS_MANIFEST_SHA256, check_manifest(folder / "sign-photographs", "ww_l5"))
		for name, photograph in load_json(curator.PHOTO_TRIANGULATION)["photographs"].items():
			self.assertEqual(photograph["sha256"], sha256_file(Path(root) / photograph["path"]), name)

	def test_flasher_23_sits_on_its_dome_over_the_hole(self) -> None:
		placement = self.solenoids[23]["spatial"]["placements"][0]
		self.assertEqual("validated", placement["provenance"]["status"])
		self.assertLess(math.dist((placement["x"], placement["y"]), (1254 / 1864, 1471 / 4096)), 0.001)
		self.assertEqual((0.672502, 0.359429), (placement["x"], placement["y"]))
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("retained VPX sources are not configured")
		extraction = Path(root) / "williams" / "white-water-1993" / "extracted-vpxtool"
		dome = load_json(extraction / "gameitems" / "Primitive.Primitive77.json")["Primitive"]["position"]
		self.assertEqual((round(dome["x"] / 952, 6), round(dome["y"] / 2092, 6)), (placement["x"], placement["y"]))
		script = (extraction / "script.vbs").read_text(encoding="utf-8", errors="replace")
		self.assertRegex(script, r'(?m)^\s*SolModCallback\(23\)\s*=\s*"Flasherset23"')
		self.assertRegex(script, r"(?m)^\s*Sub Flasherset23\(value\).*Flasherlight23_Timer.*End Sub")
		self.assertRegex(script, r"(?is)Sub Flasherlight23_Timer\(\).*?Primitive77.*?End Sub")

	def test_flash_bulbs_stand_where_photographs_put_them(self) -> None:
		# 20 fills a hole in the table's 1864x4096 picture of the bare playfield, 18, 19 and 22 take the
		# table's domes, and 17, 21 and 24 are triangulated.
		for address, expected in {
			17: (0.7918, 0.1133),
			18: (0.876292, 0.015408),
			19: (0.261635, 0.059671),
			20: (round(215 / 1864, 6), round(221 / 4096, 6)),
			21: (0.0492, 0.4221),
			22: (round(111 / 952, 6), round(1262 / 2092, 6)),
			24: (0.8904, 0.3838),
		}.items():
			placement = self.solenoids[address]["spatial"]["placements"][0]
			self.assertEqual(expected, (placement["x"], placement["y"]), address)
			self.assertEqual("validated", placement["provenance"]["status"], address)
			self.assertIn("photographs.white-water.strings-and-lamps", placement["provenance"]["source_refs"], address)

	def test_the_camera_seed_refuses_reads_that_do_not_support_a_part(self) -> None:
		import curate_white_water as curator
		import white_water_spatial

		seed = load_json(curator.CAMERA_SEED)
		objects = curator.table_objects()
		parts = white_water_spatial.cameras(seed, objects)["parts"]
		self.assertEqual({"dome_18", "bulb_18", "dome_19", "bulb_21", "bulb_22", "socket_17", "socket_24", "screw_24", "lamp_24_rebuild", "lamp_17", "lamp_55"}, set(parts))
		# The two rear domes stand higher than the whirlpool sign, on the photographs that place its lamps.
		self.assertGreater(min(parts["dome_18"]["height"], parts["dome_19"]["height"]), max(parts["lamp_17"]["height"], parts["lamp_55"]["height"]))

		def refused(change, message: str) -> None:
			broken = json.loads(json.dumps(seed))
			change(broken)
			with self.assertRaisesRegex(ValueError, message):
				white_water_spatial.cameras(broken, objects)

		refused(lambda s: s["parts"]["lamp_17"]["reads"].update(s1=[1045, 652]), "disagree")
		refused(lambda s: s["parts"]["socket_24"]["reads"].pop("f0"), "two photographs")
		refused(lambda s: s["parts"]["bulb_21"].update(second_reads=s["parts"]["bulb_22"]["reads"]), "second reading")
		refused(lambda s: s["photos"]["a8"].update(controls=s["photos"]["a8"]["controls"][:11]), "at least 12")
		refused(lambda s: s["photos"]["a8"].update(controls=[c for c in s["photos"]["a8"]["controls"] if c[0] > 0.08]), "outside the controls")
		refused(lambda s: s["photos"]["s1"]["controls"][0].__setitem__(3, 900.0), "a control lies")
		with self.assertRaisesRegex(ValueError, "from Flasherbase22"):
			white_water_spatial.cameras(seed, {**objects, "Flasherbase22": (0.2, 0.603)})

	def test_the_raised_parts_hold_their_places_with_other_lenses(self) -> None:
		import curate_white_water as curator

		measured = curator.camera_measurements()["stability"]
		self.assertEqual({"dome_18", "lamp_24_rebuild"}, {name for name, part in measured.items() if not part["stable"]})
		self.assertLessEqual(max(part["one_lens"] for part in measured.values() if part["stable"]), 0.011)
		self.assertLessEqual(max(part["farthest"] for part in measured.values() if part["stable"]), 0.03)
		# The published places rest on parts that hold; the dome of flasher 18, seen from the front only, is not one.
		self.assertNotIn("dome_18", curator.FLASHER_CAMERA_PARTS.values())
		original = curator.FLASHER_CAMERA_PARTS
		curator.FLASHER_CAMERA_PARTS = {**original, 18: "dome_18"}
		try:
			with self.assertRaisesRegex(RuntimeError, "do not hold dome_18"):
				curator.camera_measurements()
		finally:
			curator.FLASHER_CAMERA_PARTS = original

	def test_every_gi_bulb_is_photographed_lit_on_its_string(self) -> None:
		import curate_white_water as curator
		import white_water_spatial

		seed = load_json(curator.STRING_SEED)
		places = {f"gi.string-{public + 1}.emitter.{number}": point for public, sockets in GI_SOCKETS.items() for number, point in sockets.items()}
		seen = white_water_spatial.strings(seed, places, curator.JET_BUMPER_GI)
		self.assertEqual(set(places), set(seen))
		self.assertEqual(["gi.string-3.emitter.13"], [name for name, states in seen.items() if not states["lit"]])
		broken = json.loads(json.dumps(seed))
		broken["photos"]["rebuild-2-orange"]["lit"]["gi.string-1.emitter.33"] = broken["photos"]["rebuild-2-orange"]["dark"].pop("gi.string-1.emitter.33")
		with self.assertRaisesRegex(ValueError, "read as lit"):
			white_water_spatial.strings(broken, places, curator.JET_BUMPER_GI)
		broken = json.loads(json.dumps(seed))
		del broken["photos"]["rebuild-2-orange"]["lit"]["gi.string-2.emitter.27"]
		with self.assertRaisesRegex(ValueError, "no photograph shows it lit"):
			white_water_spatial.strings(broken, places, curator.JET_BUMPER_GI)
		moved = {**places, "gi.string-2.emitter.27": (0.9, 0.4)}
		with self.assertRaisesRegex(ValueError, "away"):
			white_water_spatial.strings(seed, moved, curator.JET_BUMPER_GI)

	def test_the_photograph_seeds_pin_the_retained_pictures(self) -> None:
		import curate_white_water as curator
		from build_external_evidence_manifest import check_manifest, sha256_file

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("retained review artifacts are not configured")
		for path in (curator.CAMERA_SEED, curator.STRING_SEED):
			for name, photo in load_json(path)["photos"].items():
				self.assertEqual(photo["image"]["sha256"], sha256_file(Path(root) / photo["image"]["path"]), name)
		folder = Path(root) / "white-water" / "string-and-lamp-photographs"
		self.assertEqual(curator.STRING_PHOTOS_MANIFEST_SHA256, sha256_file(folder / "manifest.json"))
		check_manifest(folder, "ww_l5")
		again = Path(root) / "white-water" / "raised-parts-second-reading-2026-12-25"
		self.assertEqual(curator.SECOND_READING_MANIFEST_SHA256, sha256_file(again / "manifest.json"))
		check_manifest(again, "ww_l5")
		readings = [[round(value) for value in item["photograph_xy"]] for item in load_json(again / "readings.json")["readings"]]
		parts = load_json(curator.CAMERA_SEED)["parts"]
		for name in ("socket_17", "bulb_18"):
			for read in parts[name]["second_reads"].values():
				self.assertIn(read, readings, name)

	def test_lamp_17_physical_row_is_blank_and_lamp_37_bulb_is_44(self) -> None:
		# Lamp 17's Lamp Locations row is genuinely blank (matching its own "every field blank" note);
		# an earlier revision of this curator recorded assembly/bulb data for it anyway, contradicting
		# its own note. Lamp 37 (2X Multiplier) prints bulb "24-6549", which is a #44 bulb everywhere
		# else that number appears on the same page; an earlier revision recorded #555 for it.
		self.assertNotIn("assembly_part_number", self.lamps[17]["physical"])
		self.assertNotIn("Printed bulb type", self.lamps[17]["physical"]["notes"])
		self.assertEqual("A-11271", self.lamps[37]["physical"]["assembly_part_number"])
		self.assertIn("Printed bulb type #44.", self.lamps[37]["physical"]["notes"])

	def test_gi_playfield_strings_are_located_and_backbox_strings_are_cabinet(self) -> None:
		for address in (0, 1, 2):
			self.assertEqual("validated", self.gi[address]["spatial"]["status"], address)
			# No source counts the bulbs of a string, so the record carries none.
			self.assertNotIn("quantity", self.gi[address]["physical"], address)
		self.assertEqual(15, len(self.gi[0]["spatial"]["placements"]))
		self.assertEqual(10, len(self.gi[1]["spatial"]["placements"]))
		# Placement numbers of dropped ambient lights, and of bulbs that moved to another string, are not reused.
		sockets = {
			a: {int(p["id"].rsplit(".", 1)[1]): (p["x"], p["y"]) for p in self.gi[a]["spatial"]["placements"]} for a in (0, 1, 2)
		}
		self.assertEqual(GI_SOCKETS, sockets)
		# The three jet bumpers light with the Center string.
		bumpers = {(p["x"], p["y"]) for a in (12, 13, 14) for p in self.solenoids[a]["spatial"]["placements"]}
		self.assertEqual(bumpers, {sockets[1][number] for number in (24, 25, 26)})
		self.assertEqual(11, len(self.gi[2]["spatial"]["placements"]))
		for address in (3, 4):
			self.assertEqual("not_applicable", self.gi[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"], address)
			self.assertEqual(["cabinet.backbox"], self.gi[address]["roles"], address)

	def test_every_spatial_placement_is_validated_unique_and_in_range(self) -> None:
		seen: set[str] = set()
		located = 0
		for device in list(self.definition["inputs"]) + list(self.definition["outputs"]):
			spatial = device.get("spatial")
			if spatial is None or spatial["status"] == "not_applicable":
				continue
			self.assertEqual("validated", spatial["status"], device["id"])
			for placement in spatial["placements"]:
				located += 1
				self.assertNotIn(placement["id"], seen)
				seen.add(placement["id"])
				self.assertEqual("playfield", placement["space"])
				for axis in ("x", "y"):
					self.assertGreaterEqual(placement[axis], 0.0)
					self.assertLessEqual(placement[axis], 1.0)
					self.assertLessEqual(len(str(placement[axis]).partition(".")[2]), 6)
				self.assertEqual("validated", placement["provenance"]["status"])
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual("validated", report["status"])
		self.assertEqual(0, len(report["unresolved"]))
		self.assertEqual(located, report["placement_count"])
		derivations = {entry["address"]: entry for entry in report["world_space_mesh_derivations"]}
		self.assertEqual({17, 55}, set(derivations))
		self.assertEqual("Primitive99", derivations[17]["object"])
		self.assertEqual("Primitive100", derivations[55]["object"])

	def test_geometric_ordering_regression_assertions(self) -> None:
		switch_x = _positions(self.switches)
		lamp_x = _positions(self.lamps)
		# River standup targets spell R-I-V-E-R reading rear-to-front (ascending y): 35=R1, 34=I, 33=V,
		# 32=E, 31=R2.
		self.assertLess(switch_x[35][1], switch_x[34][1])
		self.assertLess(switch_x[34][1], switch_x[33][1])
		self.assertLess(switch_x[33][1], switch_x[32][1])
		self.assertLess(switch_x[32][1], switch_x[31][1])
		# Left/right outlanes and flipper lanes ascend left -> right.
		self.assertLess(switch_x[25][0], switch_x[28][0])
		self.assertLess(switch_x[26][0], switch_x[27][0])
		self.assertLess(switch_x[51][0], switch_x[52][0])
		# Lockup lane: right kicker has a larger x than center, center larger than left.
		self.assertGreater(switch_x[63][0], switch_x[64][0])
		self.assertGreater(switch_x[64][0], switch_x[65][0])
		# Hot Foot upper sits behind (smaller y) Hot Foot lower.
		self.assertLess(switch_x[73][1], switch_x[74][1])
		# River lamps also spell R-I-V-E-R rear-to-front, in ascending address order this time
		# (21=R1, 22=I, 23=V, 24=E, 25=R2): the lamp matrix and switch matrix are independently
		# numbered, so there is no requirement the two share a reading direction.
		self.assertLess(lamp_x[21][1], lamp_x[22][1])
		self.assertLess(lamp_x[22][1], lamp_x[23][1])
		self.assertLess(lamp_x[23][1], lamp_x[24][1])
		self.assertLess(lamp_x[24][1], lamp_x[25][1])

	def test_mechanism_inventory_covers_every_used_coil_or_motor(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"mechanism.trough", "mechanism.shooter-lane", "mechanism.whirlpool", "mechanism.lockup",
				"mechanism.bigfoot-head", "mechanism.ramp-diverter", "mechanism.kickback",
				"mechanism.slingshots", "mechanism.jet-bumpers", "mechanism.lower-flippers",
				"mechanism.upper-right-flipper", "mechanism.chase-lamp-board", "mechanism.knocker",
			},
			set(mechanisms),
		)
		device_ids = {device["id"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		owners: dict[str, str] = {}
		for mechanism in self.definition["mechanisms"]:
			self.assertTrue(mechanism["behavior"].strip(), mechanism["id"])
			self.assertEqual("validated", mechanism["provenance"]["status"], mechanism["id"])
			for reference in list(mechanism["actuators"]) + list(mechanism["sensors"]):
				self.assertIn(reference, device_ids, reference)
			for actuator in mechanism["actuators"]:
				self.assertNotIn(actuator, owners, actuator)
				owners[actuator] = mechanism["id"]
		physical = {
			device["id"]
			for device in self.definition["outputs"]
			if device["kind"] in {"coil", "motor"} and device["availability"] == "used"
		}
		self.assertEqual(set(), physical - set(owners))
		self.assertIn("96-step", mechanisms["mechanism.bigfoot-head"]["behavior"])

	def test_relationships_use_proven_causality_only(self) -> None:
		relationships = {item["id"]: item for item in self.definition["relationships"]}
		self.assertEqual({"relationship.whirlpool-tunnel-exit"}, set(relationships))
		self.assertEqual("switch.matrix-62", relationships["relationship.whirlpool-tunnel-exit"]["destination"])
		self.assertEqual("pulse", relationships["relationship.whirlpool-tunnel-exit"]["kind"])

	def test_display_inventory_is_the_backbox_dmd(self) -> None:
		displays = self.definition["displays"]
		self.assertEqual(1, len(displays))
		self.assertEqual("dmd", displays[0]["kind"])
		self.assertEqual(128, displays[0]["width"])
		self.assertEqual(32, displays[0]["height"])
		self.assertEqual("not_applicable", displays[0]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", displays[0]["spatial"]["reason"])

	def test_sources_are_hashed_licensed_and_free_of_local_paths(self) -> None:
		sources = {source["id"]: source for source in self.definition["sources"]}
		self.assertIn("vpx-script.ww-flupper", sources)
		self.assertTrue(sources["vpx-script.ww-flupper"]["known_working"])
		self.assertEqual(
			"0676acb1e610bda8f42f94a915a70bb1b71b6e48462326dd43083a3ab4fa0096",
			sources["vpx-script.ww-flupper"]["sha256"],
		)
		self.assertEqual(
			"7c59095e9c6a7e100e79f80d7d83497b1c87817bc9daf939721f1a8727a781cd",
			sources["vpx-table.ww-flupper"]["sha256"],
		)
		for source in self.definition["sources"]:
			self.assertNotEqual("runtime_scenario", source["kind"])
			self.assertNotEqual("rom_static_analysis", source["kind"])
			if source["kind"] in {"vpx_script", "manual", "service_bulletin"}:
				self.assertTrue(source.get("license"), source["id"])
				self.assertTrue(source.get("attribution"), source["id"])
			for value in source.values():
				if isinstance(value, str):
					self.assertNotIn("l:\\", value.lower())
					self.assertNotIn("l:/", value.lower())

	def test_controller_profile_declares_every_used_binding_group(self) -> None:
		profile = load_json(CONTROLLER_PATH)
		self.assertEqual("pinmame.wpc-fliptronic", profile["id"])
		self.assertTrue(profile["inversion_applied_by_emulator"])
		groups = {group["id"]: group for group in profile["groups"]}
		used = {device["binding"]["group"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		self.assertTrue(used <= set(groups))

		def allowed(group_id: str, address: int) -> bool:
			for rule in groups[group_id]["address_rules"]:
				if "values" in rule and address in rule["values"]:
					return True
				if "minimum" in rule and rule["minimum"] <= address <= rule["maximum"]:
					return True
			return False

		for device in list(self.definition["inputs"]) + list(self.definition["outputs"]):
			self.assertTrue(allowed(device["binding"]["group"], device["binding"]["device"]), device["id"])


def _positions(devices: dict[int, dict[str, object]]) -> dict[int, tuple[float, float]]:
	result: dict[int, tuple[float, float]] = {}
	for address, device in devices.items():
		spatial = device.get("spatial")
		if spatial is None or spatial["status"] == "not_applicable":
			continue
		placement = spatial["placements"][0]
		result[address] = (placement["x"], placement["y"])
	return result


class WhiteWaterCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_white_water as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		first = canonical_bytes(curator.build())
		second = canonical_bytes(curator.build())
		self.assertEqual(first, second)
		self.assertEqual(first, DEFINITION_PATH.read_bytes())
		self.assertEqual(first, SEED_PATH.read_bytes())

	def test_curator_check_mode_passes_twice_on_the_committed_tree(self) -> None:
		import curate_white_water as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_requires_an_explicit_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_mode_refuses_drift(self) -> None:
		import curate_white_water as curator

		original = DEFINITION_PATH.read_bytes()
		try:
			DEFINITION_PATH.write_bytes(original.replace(b"White Water", b"White Wager", 1))
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
		finally:
			DEFINITION_PATH.write_bytes(original)
		curator.check(ROOT)

	def test_spatial_report_is_regenerated_from_the_definition(self) -> None:
		import curate_white_water as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		report = curator.build_spatial_report(curator.build())
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
class WhiteWaterRetainedEvidenceTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_white_water as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		manifest = curator.verify_extraction_manifest(source_root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_retained_table_and_script_hashes_match_the_definition(self) -> None:
		import curate_white_water as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		table = source_root / "williams/white-water-1993/source/Whitewater (Williams 1993).vpx"
		script = source_root / "williams/white-water-1993/extracted-vpxtool/script.vbs"
		self.assertEqual(curator.TABLE_SHA256, curator._file_sha256(table))
		self.assertEqual(curator.SCRIPT_SHA256, curator._file_sha256(script))

	def test_manual_transcription_matches_its_pinned_hash(self) -> None:
		import curate_white_water as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		transcription = Path(root) / "white-water" / "manual-transcription.md"
		self.assertEqual(curator.MANUAL_TRANSCRIPTION_SHA256, curator._file_sha256(transcription))

	def test_lamps_17_and_55_positions_recompute_from_the_retained_extraction(self) -> None:
		# Recomputes the world-space baked-mesh derivation directly from the retained OBJ exports,
		# rather than trusting the literal coordinates pinned in the curator.
		import curate_white_water as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		gameitems = source_root / curator.EXTRACTION_RELATIVE_PATH / "gameitems"

		def bbox_center_xz(obj_path: Path) -> tuple[float, float]:
			xs: list[float] = []
			zs: list[float] = []
			with obj_path.open("r", encoding="utf-8") as stream:
				for line in stream:
					if line.startswith("v "):
						parts = line.split()
						xs.append(float(parts[1]))
						zs.append(float(parts[3]))
			return (min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2

		table_right, table_bottom = 952.0, 2092.0
		for address, primitive_name in {17: "Primitive99", 55: "Primitive100"}.items():
			obj_path = gameitems / f"Primitive.{primitive_name}.obj"
			json_path = gameitems / f"Primitive.{primitive_name}.json"
			data = json.loads(json_path.read_text(encoding="utf-8"))["Primitive"]
			self.assertEqual({"x": -0.0, "y": 0.0, "z": 0.0}, data["position"], primitive_name)
			self.assertEqual({"x": 1000.0, "y": 1000.0, "z": 1000.0}, data["size"], primitive_name)
			self.assertEqual([90.0, 180.0, 0.0], data["rot_and_tra"][:3], primitive_name)
			center_x, center_z = bbox_center_xz(obj_path)
			world_x, world_y = -1000.0 * center_x, -1000.0 * center_z
			(expected_x, expected_y), = curator.LAMP_POSITIONS[address]
			self.assertAlmostEqual(expected_x, world_x / table_right, places=6, msg=address)
			self.assertAlmostEqual(expected_y, world_y / table_bottom, places=6, msg=address)

	def test_baked_mesh_control_points_agree_with_already_validated_devices(self) -> None:
		# Independently re-derives the apron's own extents (should reproduce the table's own bounds)
		# and three further control points against their already-validated device coordinates, the
		# same evidence used to trust the world-space baked-mesh formula's scale/sign/axis mapping
		# for lamps 17/55. "Rock3_Rightpopbumper" was dropped as a control point:
		# its own bounding box spans roughly 840 units of the table's ~2092-unit depth, so its
		# centroid landing near switch 17 is not meaningful evidence of anything.
		import curate_white_water as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		gameitems = source_root / curator.EXTRACTION_RELATIVE_PATH / "gameitems"

		def extents_xz(obj_path: Path) -> tuple[tuple[float, float], tuple[float, float]]:
			xs: list[float] = []
			zs: list[float] = []
			with obj_path.open("r", encoding="utf-8") as stream:
				for line in stream:
					if line.startswith("v "):
						parts = line.split()
						xs.append(float(parts[1]))
						zs.append(float(parts[3]))
			return (min(xs), max(xs)), (min(zs), max(zs))

		(x_min, x_max), (z_min, z_max) = extents_xz(gameitems / "Primitive.Primitive23.obj")
		self.assertAlmostEqual(0.0, -1000.0 * x_max, delta=1.0)
		self.assertAlmostEqual(952.0, -1000.0 * x_min, delta=1.0)
		self.assertAlmostEqual(2092.0, -1000.0 * z_min, delta=1.0)

		def bbox_center_xz(obj_path: Path) -> tuple[float, float]:
			(x_min, x_max), (z_min, z_max) = extents_xz(obj_path)
			return (x_min + x_max) / 2, (z_min + z_max) / 2

		definition = load_json(DEFINITION_PATH)
		switches = bindings(definition, "inputs", "pinmame.input.switch")
		# Tolerances reflect what was actually measured, not an aspirational bound: Rock5_bigfoot_cave
		# is 0.033 from switch 58 (not "within 0.03"), and Primitive62 agrees with switch 62 in x
		# within 0.005 but is off by 0.074 in y (not checked here, since this control-point sweep
		# only compares x) -- the same elevated/set-back-plastic class as lamps 17/55's own meshes.
		checks = {
			"Rock5_bigfoot_cave": (58, 0.05),
			"Primitive27": (51, 0.01),
			"Primitive62": (62, 0.01),
		}
		for name, (switch_address, x_tolerance) in checks.items():
			center_x, center_z = bbox_center_xz(gameitems / f"Primitive.{name}.obj")
			normalized_x = -1000.0 * center_x / 952.0
			expected_x = switches[switch_address]["spatial"]["placements"][0]["x"]
			self.assertAlmostEqual(expected_x, normalized_x, delta=x_tolerance, msg=name)

		# The documented 0.033 for Rock5_bigfoot_cave is a 2D distance, not an x-only offset;
		# check it directly rather than only the x component above.
		center_x, center_z = bbox_center_xz(gameitems / "Primitive.Rock5_bigfoot_cave.obj")
		normalized_x = -1000.0 * center_x / 952.0
		normalized_y = -1000.0 * center_z / 2092.0
		placement = switches[58]["spatial"]["placements"][0]
		distance = ((normalized_x - placement["x"]) ** 2 + (normalized_y - placement["y"]) ** 2) ** 0.5
		self.assertAlmostEqual(0.033, distance, delta=0.002)


if __name__ == "__main__":
	unittest.main()

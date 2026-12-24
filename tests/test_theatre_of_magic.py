from __future__ import annotations

import json
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "theatre-of-magic-1995.json"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "theatre-of-magic-1995.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "theatre-of-magic-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "theatre-of-magic-1995.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-security.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "bally" / "theatre-of-magic-1995.json"

DRIVER_IDS = {
	"tom_13", "tom_06", "tom_061", "tom_10f", "tom_101f", "tom_12", "tom_12a",
	"tom_121", "tom_13c", "tom_13f", "tom_14h", "tom_14hb",
}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {11, 12, 16, 17, 18, 46, 68, 72, 88}
OPTO_ADDRESSES = {31, 32, 33, 34, 35, 36, 55, 56, 57, 58}
EDDY_ADDRESSES = {45, 48, 85}
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2594.1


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
	import curate_theatre_of_magic as curator
	import sys

	argv = sys.argv
	sys.argv = ["curate_theatre_of_magic.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


class TheatreOfMagicDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = bindings(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_partial_identity_and_coverage(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["physical_wiring"])
		self.assertEqual("observed", self.definition["coverage"]["dimensions"]["spatial_placement"])
		for dimension, state in self.definition["coverage"]["dimensions"].items():
			if dimension == "spatial_placement":
				continue
			self.assertIn(state, {"validated", "not_applicable"}, dimension)
		self.assertEqual("bally.theatre-of-magic.1995", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(2845, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1995, self.definition["machine"]["year"])
		self.assertEqual("pinmame.wpc-security", self.definition["controller"]["platform"])
		self.assertEqual("0x20", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])

	def test_playfield_uses_the_tall_bounds_not_the_common_2162_divisor(self) -> None:
		playfield = self.definition["machine"]["playfield"]
		self.assertEqual(PLAYFIELD_WIDTH, playfield["width"])
		self.assertEqual(PLAYFIELD_HEIGHT, playfield["height"])
		self.assertEqual("vpx", playfield["units"])
		self.assertNotEqual(2162.0, playfield["height"], "must not silently reuse the common WPC bottom bound")

	def test_no_gi_conflict_remains(self) -> None:
		# Owners' repair reports settle the manual's two disagreeing G.I. pages for the
		# Solenoid/Flasher Table, so neither former G.I. conflict may come back, and the
		# script's per-string collections are a table defect recorded on the devices.
		self.assertEqual([], self.definition["conflicts"])
		text = json.dumps(self.definition)
		self.assertNotIn("conflict.gi-strings-1-2-backbox-vs-script-playfield-binding", text)
		self.assertNotIn("conflict.gi-strings-3-4-insert-vs-script-playfield-binding", text)
		import re

		self.assertEqual([], re.findall(r"conflict\.[a-z0-9-]*[a-z0-9]", text))

	def test_the_stale_author_ready_artifact_is_gone(self) -> None:
		self.assertFalse(AUTHOR_READY_PATH.exists())
		self.assertTrue(DEFINITION_PATH.is_file())
		self.assertTrue(KNOWLEDGE_PATH.is_file())

	def test_every_tom_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		for driver in self.definition["drivers"]:
			self.assertEqual("identical", driver["physical_compatibility"], driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertNotIn("clone_of", by_id["tom_13"])
		for driver_id in DRIVER_IDS - {"tom_13"}:
			self.assertEqual("tom_13", by_id[driver_id]["clone_of"], driver_id)
		# Hazard: the retained script binds tom_14hb, which is a driver variant, not the
		# machine's production firmware.
		self.assertIn("tom_14hb", by_id)
		self.assertIn("Home version", by_id["tom_14h"]["variant_notes"])
		self.assertIn("Home version", by_id["tom_14hb"]["variant_notes"])

	def test_the_full_wpc_security_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(self.dips))
		for address in sorted(UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("used", self.switches[address]["availability"], address)

	def test_opto_polarity_matches_pinmame_normalization_with_zero_disagreement(self) -> None:
		import curate_theatre_of_magic as curator

		self.assertEqual(curator.OPTO_SWITCHES, curator.PINMAME_NORMALIZED_OPTO_SWITCHES)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {24}):
			switch = self.switches[address]
			self.assertEqual(address in OPTO_ADDRESSES, switch["normally_closed"], address)
			if address in OPTO_ADDRESSES:
				self.assertEqual("opto", switch["physical"]["switch_type"], address)
			if address in EDDY_ADDRESSES:
				self.assertEqual("other", switch["physical"]["switch_type"], address)
				self.assertIn("eddy", switch["physical"]["notes"].lower())
		self.assertEqual("constant", self.switches[24]["kind"])
		self.assertTrue(self.switches[24]["constant_active"])
		self.assertTrue(self.switches[24]["initial_active"])
		self.assertEqual("constant", self.switches[24]["spatial"]["reason"])

	def test_cube_position_optos_project_onto_the_trunk(self) -> None:
		for address in (55, 56, 57, 58):
			switch = self.switches[address]
			self.assertEqual("validated", switch["spatial"]["status"], address)
			placement = switch["spatial"]["placements"][0]
			self.assertAlmostEqual(0.335084, placement["x"], places=6)
			self.assertAlmostEqual(0.357928, placement["y"], places=6)

	def test_fliptronic_block_has_no_upper_flippers(self) -> None:
		for address in (111, 112, 113, 114):
			self.assertEqual("used", self.switches[address]["availability"], address)
			# The complemented read closes the pressed button's contact, so it rests open.
			self.assertIs(False, self.switches[address]["normally_closed"], address)
		self.assertIn("must not be inverted again", self.switches[112]["physical"]["notes"])
		for address in (115, 116, 117, 118):
			self.assertNotIn("normally_closed", self.switches[address], address)
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		self.assertFalse(self.switches[111]["roles"][0].endswith(".button"))
		self.assertTrue(self.switches[112]["roles"][0].endswith(".button"))
		# The switch-matrix wiring page mislabels 115-118 as real upper-flipper hardware; the
		# parts list (Not Used, blank part number) is authoritative and disclosed in notes.
		self.assertIn("stale", self.switches[115]["physical"]["notes"].lower())

	def test_the_full_wpc_security_output_space_is_enumerated_with_honest_kinds(self) -> None:
		expected_solenoids = set(range(1, 51))
		self.assertEqual(expected_solenoids, set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(0, 5)), set(self.gi))
		for address in (17, 18):
			self.assertEqual("motor", self.solenoids[address]["kind"], address)
		for address in (20, 24, 25, 26, 27, 28):
			self.assertEqual("flasher", self.solenoids[address]["kind"], address)
		for address in (29, 30, 31, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("virtual", self.solenoids[address]["spatial"]["reason"], address)

	def test_repurposed_upper_flipper_circuits_33_to_36(self) -> None:
		self.assertEqual("Cube Magnet", self.solenoids[33]["label"])
		self.assertEqual("used", self.solenoids[33]["availability"])
		self.assertEqual("Sub Ball Release", self.solenoids[34]["label"])
		self.assertEqual("used", self.solenoids[34]["availability"])
		self.assertEqual("Left Drain Magnet", self.solenoids[35]["label"])
		self.assertEqual("used", self.solenoids[35]["availability"])
		self.assertEqual("unused", self.solenoids[36]["availability"])
		for address in (33, 34, 35, 36):
			self.assertIn("repurposed", self.solenoids[address]["physical"]["notes"].lower())

	def test_prototype_and_optional_solenoids_are_unused_but_documented(self) -> None:
		for address in (19, 22, 23, 36):
			self.assertEqual("unused", self.solenoids[address]["availability"], address)
			self.assertEqual("unused", self.solenoids[address]["spatial"]["reason"], address)
		self.assertIn("prototype", self.solenoids[19]["physical"]["notes"].lower())
		self.assertIn("tigersaw", self.solenoids[19]["physical"]["notes"].lower().replace(" ", ""))
		self.assertIn("centerpost", self.solenoids[23]["physical"]["notes"].lower().replace(" ", ""))
		self.assertIn("centerpost", self.solenoids[36]["physical"]["notes"].lower().replace(" ", ""))

	def test_knocker_is_fitted_and_cabinet_scoped(self) -> None:
		knocker = self.solenoids[7]
		self.assertEqual("Knocker", knocker["label"])
		self.assertEqual("used", knocker["availability"])
		self.assertEqual("not_applicable", knocker["spatial"]["status"])
		self.assertEqual("cabinet_or_service", knocker["spatial"]["reason"])

	def test_flipper_manual_address_mapping(self) -> None:
		manual_aliases = {
			address: {alias["value"] for alias in self.solenoids[address]["aliases"] if alias["namespace"] == "manual.address"}
			for address in (45, 46, 47, 48)
		}
		self.assertEqual({"29"}, manual_aliases[45])
		self.assertEqual({"30"}, manual_aliases[46])
		self.assertEqual({"31"}, manual_aliases[47])
		self.assertEqual({"32"}, manual_aliases[48])
		self.assertEqual("Lower Right Flipper Power", self.solenoids[45]["label"])
		self.assertEqual("Lower Left Flipper Power", self.solenoids[47]["label"])

	def test_gi_strings_follow_the_solenoid_table_and_owner_reports(self) -> None:
		expected = {
			0: ("J120-1", "Q18", "J120-7"),
			1: ("J120-2", "Q10", "J120-8"),
			2: ("J121-3", "Q14", "J121-9"),
			3: ("J121-5", "Q16", "J121-10"),
			4: ("J121-6", "Q12", "J121-11"),
		}
		reports = {
			"human-review.theatre-of-magic.backbox-gi-reports",
			"human-review.theatre-of-magic.playfield-gi-reports",
		}
		for address, (control, transistor, power) in expected.items():
			wiring = self.gi[address]["wiring"]
			self.assertEqual(control, wiring["control_connection"], address)
			self.assertEqual(transistor, wiring["driver_transistor"], address)
			self.assertEqual(power, wiring["power_connection"], address)
			self.assertNotIn("Backbox", control + power, address)
			self.assertNotIn("Playfield", control + power, address)
			self.assertTrue(reports <= set(self.gi[address]["provenance"]["source_refs"]), address)
			self.assertNotIn("quantity", self.gi[address]["physical"], address)
		# Strings 01-02 (J120) light the backbox insert board, whatever the connector
		# list's destination words say.
		for address in (0, 1):
			notes = self.gi[address]["physical"]["notes"]
			self.assertEqual("not_applicable", self.gi[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"], address)
			self.assertEqual(["cabinet.backbox"], self.gi[address]["roles"], address)
			self.assertIn("'to playfield'", notes, address)
			self.assertIn("A backbox insert-board string", notes, address)
			self.assertIn("defect in the table's lighting script", notes, address)
		self.assertIn("upper half of the backbox", self.gi[1]["physical"]["notes"])
		# Strings 03-05 (J121) are the playfield strings.
		for address in (2, 3, 4):
			notes = self.gi[address]["physical"]["notes"]
			self.assertIn("'to insert'", notes, address)
			self.assertIn("A playfield string", notes, address)
			self.assertIn("human-review.theatre-of-magic.gi-photographs", self.gi[address]["provenance"]["source_refs"])
		self.assertIn("top-lane guides", self.gi[2]["physical"]["notes"])
		self.assertIn("left side", self.gi[3]["physical"]["notes"])
		self.assertIn("right side", self.gi[4]["physical"]["notes"])
		self.assertIn("coin door", self.gi[4]["physical"]["notes"])
		self.assertEqual(["cabinet.coin-door"], self.gi[4]["roles"])
		self.assertNotIn("roles", self.gi[2])
		self.assertNotIn("roles", self.gi[3])

	def test_gi_placements_keep_their_published_ids_and_statuses(self) -> None:
		import curate_theatre_of_magic as curator

		for address, bulbs in curator.GI_PLACEMENTS.items():
			placements = self.gi[address]["spatial"]["placements"]
			self.assertEqual(
				[(f"gi.string-{address + 1}.emitter.{number}", x, y, status) for number, _name, x, y, status in bulbs],
				[(p["id"], p["x"], p["y"], p["provenance"]["status"]) for p in placements],
				address,
			)
		names = {address: {name: (number, status) for number, name, _x, _y, status in bulbs} for address, bulbs in curator.GI_PLACEMENTS.items()}
		# Published before the photographs: these ids must keep pointing at the same bulbs, and
		# number 3 of string 04 (light009, not a bulb of the machine) must stay retired.
		self.assertEqual(
			{"light002": 1, "light003": 2, "light010": 4, "light011": 5, "light10": 6, "light11": 7, "light14": 8, "light9": 9},
			{name: number for name, (number, _status) in names[3].items() if number < 10},
		)
		self.assertEqual(
			{"light004": 1, "light005": 2, "light012": 3, "light013": 4, "light12": 5, "light13": 6, "light15": 7, "light16": 8, "light17": 9},
			{name: number for name, (number, _status) in names[4].items() if number < 10},
		)
		self.assertEqual({2: 18, 3: 16, 4: 13}, {address: len(bulbs) for address, bulbs in names.items()})
		# No photograph shows light18's socket, and the back panel has no second check.
		self.assertEqual(
			{"light18", "back panel left low", "back panel left upper outer", "back panel left upper inner",
				"back panel right upper", "back panel right low"},
			{name for bulbs in names.values() for name, (_number, status) in bulbs.items() if status != "validated"},
		)
		self.assertEqual(17, names[3]["left lightning slot"][0])
		# The proven string of each bulb, from the photograph and socket tables of both excerpts.
		self.assertEqual(
			{
				2: {"light001", "light016", "light019", "light26", "light28", "light30", "light31", "light32", "light34", "light37", "l1", "l2", "l3",
					"light018", "light020", "light2", "light20", "light27"},
				3: {"light10", "light11", "light14", "light9", "light002", "light003", "light010", "light011", "light8", "light24", "light25", "left lightning slot"},
				4: {"light12", "light15", "light17", "light015", "light36", "light004", "light005", "light012", "light013", "light13", "light16"},
			},
			{address: {name for name, (_number, status) in bulbs.items() if status == "validated"} for address, bulbs in names.items()},
		)
		(assignments,) = [item for item in load_json(SPATIAL_REPORT_PATH)["unresolved"] if item.startswith("These bulbs, whose place or string")]
		listed = {
			int(number) - 1: set(bulbs.split(", "))
			for bulbs, number in re.findall(r"(?:: |; )([^;:()]+) \(read as string (\d\d)\)", assignments)
		}
		open_bulbs = {address: {name for name, (_number, status) in bulbs.items() if status != "validated"} for address, bulbs in names.items()}
		self.assertEqual({address: bulbs for address, bulbs in open_bulbs.items() if bulbs}, listed)

	def test_the_photo_register_measures_the_published_bulbs(self) -> None:
		import copy

		import curate_theatre_of_magic as curator

		register = curator.photo_register()
		status = {f"gi.string-{address + 1}.emitter.{number}": (name, state) for address, bulbs in curator.GI_PLACEMENTS.items() for number, name, _x, _y, state in bulbs}
		measured = {status[identifier][0] for identifier in register["positions"] if identifier in status}
		# Every bulb that the earlier photographs left open is measured, except light18 and the back panel's.
		self.assertEqual(
			{"light018", "light020", "light2", "light20", "light27", "light8", "light24", "light25", "light002", "light003", "light010", "light011",
				"left lightning slot", "light004", "light005", "light012", "light013", "light13", "light16"},
			measured,
		)
		self.assertEqual({curator.REGISTERED_FLASHER}, set(register["positions"]) - set(status))
		placements = {placement["id"]: placement for device in self.definition["outputs"] for placement in device.get("spatial", {}).get("placements", [])}
		for identifier in register["positions"]:
			self.assertEqual("validated", placements[identifier]["provenance"]["status"], identifier)
			self.assertLessEqual({curator.PHOTO_REGISTER_SOURCE, curator.UNDERSIDE_SOURCE}, set(placements[identifier]["provenance"]["source_refs"]), identifier)
		# light20 stands at its hole, away from the table's object.
		self.assertEqual((0.739, 0.455), (placements["gi.string-3.emitter.17"]["x"], placements["gi.string-3.emitter.17"]["y"]))
		excerpt = (ROOT / "evidence/excerpts/bally.theatre-of-magic.1995/gi-underside-photographs.md").read_text(encoding="utf-8")
		self.assertIn(curator.UNDERSIDE_MANIFEST_SHA256, excerpt)
		for identifier, item in register["positions"].items():
			name = status.get(identifier, ("",))[0]
			if name.startswith("light"):
				self.assertIn(f"| {name} | {item['x']:.3f}, {item['y']:.3f} |", excerpt)
		seed = load_json(ROOT / curator.PHOTO_REGISTER_SEED_RELATIVE)
		self.assertEqual(curator.UNDERSIDE_MANIFEST_SHA256, seed["retained_artifacts"]["manifest_sha256"])
		moved = copy.deepcopy(seed)
		moved["pages"]["playfield-picture"]["reads"]["hole light24"]["pixel"][0] += 30
		with self.assertRaises((ValueError, RuntimeError)):
			curator.photo_register(moved)
		bare = copy.deepcopy(seed)
		del bare["pages"]["underside-212230"]
		with self.assertRaises((ValueError, RuntimeError, KeyError)):
			curator.photo_register(bare)

	def test_no_gi_bulb_is_a_reflection_or_a_render_double(self) -> None:
		import curate_theatre_of_magic as curator

		every = [(name, x, y) for bulbs in curator.GI_PLACEMENTS.values() for _n, name, x, y, _s in bulbs]
		self.assertEqual(47, len(every))
		self.assertEqual(47, len({name for name, _x, _y in every}))
		for address in (2, 3, 4):
			for placement in self.gi[address]["spatial"]["placements"]:
				self.assertIn(curator.VPX_TABLE_SOURCE, placement["provenance"]["source_refs"], placement["id"])
		for name, _x, y in every:
			# Behind the panel line the table draws the mirror's reflections.
			self.assertGreaterEqual(y, curator.BACK_PANEL_Y, name)
			self.assertEqual(name.startswith("back panel"), y == curator.BACK_PANEL_Y, name)
			self.assertNotIn(name, curator.GI_NOT_BULBS)
		limit = curator.GI_RENDER_DOUBLE_DISTANCE
		for index, (name, x, y) in enumerate(every):
			for other, ox, oy in every[index + 1:]:
				distance = (((x - ox) * PLAYFIELD_WIDTH) ** 2 + ((y - oy) * PLAYFIELD_HEIGHT) ** 2) ** 0.5
				self.assertGreater(distance, limit, f"{name} and {other} are render doubles of one bulb")

	def test_flashers_carry_the_bulbs_of_the_locations_drawing(self) -> None:
		import curate_theatre_of_magic as curator

		self.assertEqual(
			{20: 2, 24: 2, 25: 2, 26: 3, 27: 3, 28: 3},
			{address: len(self.solenoids[address]["spatial"]["placements"]) for address in (20, 24, 25, 26, 27, 28)},
		)
		# Only these five sockets are seen at their places in photographs of the underside.
		self.assertEqual(
			{(25, 3, "Light.f25f"), (26, 4, "Light.f26"), (27, 3, "Light.F27"), (27, 4, "Light.F27d"), (28, 3, "Light.f28d")},
			{(address, number, table_object) for address, bulbs in curator.FLASHER_PLACEMENTS.items() for number, _n, table_object, _x, _y, status in bulbs if status == "validated"},
		)
		for address, bulbs in curator.FLASHER_PLACEMENTS.items():
			placements = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual("observed", self.solenoids[address]["spatial"]["status"], address)
			for (number, name, table_object, x, y, status), placement in zip(bulbs, placements, strict=True):
				# The unnumbered ids sat at glow sprites and stay retired.
				self.assertEqual(f"{self.solenoids[address]['id']}.emitter.{number}", placement["id"])
				self.assertGreaterEqual(number, 2)
				self.assertEqual((x, y, status), (placement["x"], placement["y"], placement["provenance"]["status"]), name)
				self.assertEqual("back panel" in name, y == curator.BACK_PANEL_Y, name)
				self.assertEqual("back panel" in name, table_object is None, name)
				# A dome on the back panel takes its y from the table's mirror seam.
				self.assertIn(curator.VPX_TABLE_SOURCE, placement["provenance"]["source_refs"], name)
				self.assertIn("manual.bally.theatre-of-magic.1995", placement["provenance"]["source_refs"])

	def test_lamp_quantities_and_cabinet_lamps_are_explicit(self) -> None:
		for address in (26, 45, 54, 63, 81):
			self.assertEqual(2, self.lamps[address]["physical"]["quantity"], address)
			self.assertEqual(2, len(self.lamps[address]["spatial"]["placements"]), address)
		for address in sorted(MATRIX_ADDRESSES - {26, 45, 54, 63, 81, 82, 83, 84, 87, 88}):
			self.assertEqual(1, self.lamps[address]["physical"]["quantity"], address)
			self.assertEqual(1, len(self.lamps[address]["spatial"]["placements"]), address)
		for address in (82, 83, 84):
			self.assertEqual("unused", self.lamps[address]["availability"], address)
			self.assertEqual("unused", self.lamps[address]["spatial"]["reason"], address)
		for address in (87, 88):
			self.assertEqual("not_applicable", self.lamps[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"], address)

	def test_lamp_85_projects_onto_the_trunk(self) -> None:
		placement = self.lamps[85]["spatial"]["placements"][0]
		self.assertAlmostEqual(0.335084, placement["x"], places=6)
		self.assertAlmostEqual(0.357928, placement["y"], places=6)

	def test_every_spatial_placement_is_validated_unique_and_in_range(self) -> None:
		seen: set[str] = set()
		located = 0
		for device in list(self.definition["inputs"]) + list(self.definition["outputs"]):
			spatial = device.get("spatial")
			if spatial is None or spatial["status"] == "not_applicable":
				continue
			# Only the G.I. strings 04-05 and the flashers 25-28 may fall short of validated.
			open_devices = {"gi.string-4", "gi.string-5"} | {self.solenoids[address]["id"] for address in (25, 26, 27, 28)}
			statuses = {placement["provenance"]["status"] for placement in spatial["placements"]}
			weakest = next(status for status in ("candidate", "observed", "validated") if status in statuses)
			self.assertEqual(weakest, spatial["status"], device["id"])
			self.assertEqual(device["id"] in open_devices, weakest != "validated", device["id"])
			for placement in spatial["placements"]:
				located += 1
				self.assertNotIn(placement["id"], seen)
				seen.add(placement["id"])
				self.assertEqual("playfield", placement["space"])
				for axis in ("x", "y"):
					self.assertGreaterEqual(placement[axis], 0.0)
					self.assertLessEqual(placement[axis], 1.0)
					self.assertLessEqual(len(str(placement[axis]).partition(".")[2]), 6)
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual("partial", report["status"])
		self.assertEqual(located, report["placement_count"])

	def test_front_devices_land_near_y_1_and_top_lanes_near_y_0(self) -> None:
		# Sanity check for the tall-playfield normalization hazard: using the common 2162
		# bottom bound here would compress every y coordinate by about 20%.
		outhole_area = self.switches[32]["spatial"]["placements"][0]["y"]
		self.assertGreater(outhole_area, 0.85)
		flipper = self.solenoids[45]["spatial"]["placements"][0]["y"]
		self.assertGreater(flipper, 0.8)
		top_lane = self.switches[66]["spatial"]["placements"][0]["y"]
		self.assertLess(top_lane, 0.3)

	def test_geometric_ordering_regression_assertions(self) -> None:
		switch_x = {addr: dev["spatial"]["placements"][0]["x"] for addr, dev in self.switches.items() if dev["spatial"]["status"] != "not_applicable"}
		switch_y = {addr: dev["spatial"]["placements"][0]["y"] for addr, dev in self.switches.items() if dev["spatial"]["status"] != "not_applicable"}
		lamp_x = {addr: dev["spatial"]["placements"][0]["x"] for addr, dev in self.lamps.items() if dev["spatial"]["status"] != "not_applicable"}
		lamp_y = {addr: dev["spatial"]["placements"][0]["y"] for addr, dev in self.lamps.items() if dev["spatial"]["status"] != "not_applicable"}
		# Left flipper is left of right flipper.
		self.assertLess(self.solenoids[47]["spatial"]["placements"][0]["x"], self.solenoids[45]["spatial"]["placements"][0]["x"])
		# Left/right outlanes are outboard of their return lanes.
		self.assertLess(switch_x[25], switch_x[26])
		self.assertGreater(switch_x[28], switch_x[27])
		# Top lane 1 is left of Top lane 2, for both switches and lamps.
		self.assertLess(switch_x[66], switch_x[67])
		self.assertLess(lamp_x[37], lamp_x[38])
		# Jet bumpers ascend top -> middle -> bottom in y.
		self.assertLess(switch_y[65], switch_y[64])
		self.assertLess(switch_y[64], switch_y[63])
		# Trough balls 1-4 ascend toward the drain (increasing y as the address rises).
		self.assertLess(switch_y[32], switch_y[33])
		self.assertLess(switch_y[33], switch_y[34])
		self.assertLess(switch_y[34], switch_y[35])

	def test_mechanism_inventory_covers_every_used_coil_or_motor(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"mechanism.trough", "mechanism.shooter-lane", "mechanism.trunk",
				"mechanism.subway-lock", "mechanism.vanish-lock", "mechanism.captive-ball",
				"mechanism.magnetic-outlanes", "mechanism.diverters-and-gates", "mechanism.knocker",
				"mechanism.slingshots", "mechanism.jet-bumpers", "mechanism.lower-flippers",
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
		self.assertIn("TrunkAngle", mechanisms["mechanism.trunk"]["behavior"])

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
		self.assertIn("vpx-script.tom-2-4", sources)
		self.assertTrue(sources["vpx-script.tom-2-4"]["known_working"])
		self.assertEqual(
			"596c926f27c1782819a0184566f083a161be362fec7a3bbc634a9138d97b47c3",
			sources["vpx-script.tom-2-4"]["sha256"],
		)
		self.assertEqual(
			"5f8bb3e0493c408484e475516e2f2c3d84b3487dcfb63eb231bca2c40b531253",
			sources["vpx-table.tom-2-4"]["sha256"],
		)
		for source_id in ("human-review.theatre-of-magic.backbox-gi-reports", "human-review.theatre-of-magic.playfield-gi-reports"):
			source = sources[source_id]
			self.assertEqual("human_review", source["kind"])
			self.assertTrue(source["uri"].startswith("https://"), source_id)
			self.assertIn(
				"6635a6eb0fdbbaaa157ea486e7f5d98ba1044be84f36cbeebdadf28174686ed5", source["locator"], source_id
			)
			self.assertTrue(source.get("attribution"), source_id)
			self.assertEqual(1, len(source["excerpts"]), source_id)
		self.assertNotIn("runtime.theatre-of-magic", sources)
		self.assertNotIn("rom.tom", sources)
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
		self.assertEqual("pinmame.wpc-security", profile["id"])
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


class TheatreOfMagicCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_theatre_of_magic as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		first = canonical_bytes(curator.build())
		second = canonical_bytes(curator.build())
		self.assertEqual(first, second)
		self.assertEqual(first, DEFINITION_PATH.read_bytes())
		self.assertEqual(first, SEED_PATH.read_bytes())

	def test_curator_check_mode_passes_twice_on_the_committed_tree(self) -> None:
		import curate_theatre_of_magic as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_requires_an_explicit_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_mode_refuses_drift(self) -> None:
		import curate_theatre_of_magic as curator

		original = DEFINITION_PATH.read_bytes()
		try:
			DEFINITION_PATH.write_bytes(original.replace(b"Theatre of Magic", b"Theatre of Tragic", 1))
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
		finally:
			DEFINITION_PATH.write_bytes(original)
		curator.check(ROOT)

	def test_spatial_report_is_regenerated_from_the_definition(self) -> None:
		import curate_theatre_of_magic as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		report = curator.build_spatial_report(curator.build())
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
class TheatreOfMagicRetainedEvidenceTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_theatre_of_magic as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		manifest = curator.verify_extraction_manifest(source_root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_retained_table_and_script_hashes_match_the_definition(self) -> None:
		import curate_theatre_of_magic as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		table = source_root / "bally/theatre-of-magic-1995/source/Theatre of Magic (Bally 1995) 2.4.vpx"
		script = source_root / "bally/theatre-of-magic-1995/extracted-vpxtool/script.vbs"
		self.assertEqual(curator.TABLE_SHA256, curator._file_sha256(table))
		self.assertEqual(curator.SCRIPT_SHA256, curator._file_sha256(script))

	def test_manual_transcription_and_geometry_dump_match_their_pinned_hashes(self) -> None:
		import curate_theatre_of_magic as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		transcription = Path(root) / "theatre-of-magic-1995" / "manual-transcription.md"
		geometry = Path(root) / "theatre-of-magic-1995" / "vpx-geometry.txt"
		self.assertEqual(curator.MANUAL_TRANSCRIPTION_SHA256, curator._file_sha256(transcription))
		self.assertEqual(curator.VPX_GEOMETRY_SHA256, curator._file_sha256(geometry))

	def test_gi_placements_are_the_retained_lights_own_centres(self) -> None:
		"""Re-derive every G.I. placement from the retained extraction.

		Each placed or unassigned object must be a Light in the script-bound collection, its
		coordinate must be that Light's own centre, and it must be its render-double cluster's
		modelled bulb (show_bulb_mesh), ties broken by the smallest falloff.
		"""
		import curate_theatre_of_magic as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		extraction = source_root / curator.EXTRACTION_RELATIVE_PATH
		collections = {
			item["name"]: item["items"]
			for item in json.loads((extraction / "collections.json").read_text(encoding="utf-8"))
		}
		items: dict[str, tuple[str, Path]] = {}
		for path in (extraction / "gameitems").glob("*.json"):
			kind, name = path.stem.split(".", 1)
			items[name.lower()] = (kind, path)

		def lights(collection: str) -> list[tuple[str, float, float, float, bool]]:
			found = []
			for member in collections[collection]:
				kind, path = items[member.lower()]
				if kind != "Light":
					continue
				light = json.loads(path.read_text(encoding="utf-8"))["Light"]
				x, y = light["center"]["x"], light["center"]["y"]
				if 0 <= x <= PLAYFIELD_WIDTH and 0 <= y <= PLAYFIELD_HEIGHT:
					found.append((member, x, y, light["falloff_radius"], bool(light.get("show_bulb_mesh"))))
			return found

		def representatives(collection_names: tuple[str, ...]) -> list[tuple[str, float, float]]:
			clusters: list[list[tuple[str, float, float, float, bool]]] = []
			for collection in collection_names:
				for light in lights(collection):
					near = [
						cluster for cluster in clusters
						if any(((light[1] - m[1]) ** 2 + (light[2] - m[2]) ** 2) ** 0.5 <= curator.GI_RENDER_DOUBLE_DISTANCE for m in cluster)
					]
					merged = [light]
					for cluster in near:
						merged += cluster
						clusters.remove(cluster)
					clusters.append(merged)
			chosen = [sorted(cluster, key=lambda m: (not m[4], m[3], m[0].lower()))[0] for cluster in clusters]
			return sorted(
				((name, round(x / PLAYFIELD_WIDTH, 6), round(y / PLAYFIELD_HEIGHT, 6)) for name, x, y, _, _ in chosen),
				key=lambda item: item[0].lower(),
			)

		derived = [item for collection in curator.GI_SCRIPT_CASES for item in representatives((collection,))]
		placed = [
			(name, *((0.757649, 0.455052) if name == "light20" else (x, y)))  # light20 is published at its hole
			for bulbs in curator.GI_PLACEMENTS.values()
			for _number, name, x, y, _status in bulbs
			if name.startswith("l") and " " not in name
		]
		# Every modelled G.I. bulb of the table is placed or named as not being a bulb.
		self.assertEqual(
			sorted(derived),
			sorted(placed + [item for item in derived if item[0] in curator.GI_NOT_BULBS]),
		)
		self.assertEqual(set(curator.GI_NOT_BULBS), {name for name, _x, _y in derived} - {name for name, _x, _y in placed})
		for name, _x, y in derived:
			if y < curator.BACK_PANEL_Y:
				self.assertIn(name, curator.GI_NOT_BULBS)

	def test_flasher_placements_are_the_named_objects_centres(self) -> None:
		import curate_theatre_of_magic as curator

		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("vpx-sources root is not configured")
		items = Path(root) / "bally" / "theatre-of-magic-1995" / "extracted-vpxtool" / "gameitems"
		seam = next(iter(load_json(items / "Primitive.PFmirror.json").values()))["position"]["y"]
		self.assertEqual(curator.BACK_PANEL_Y, round(seam / PLAYFIELD_HEIGHT, 4))
		for address, bulbs in curator.FLASHER_PLACEMENTS.items():
			for _number, name, table_object, x, y, _status in bulbs:
				if table_object is None:
					continue
				item = next(iter(load_json(items / f"{table_object}.json").values()))
				centre = item.get("center") or item.get("position")
				self.assertEqual(
					(round(centre["x"] / PLAYFIELD_WIDTH, 6), round(centre["y"] / PLAYFIELD_HEIGHT, 6)), (x, y), f"{address} {name}"
				)

	def test_gi_photographs_are_retained_under_their_manifest(self) -> None:
		import curate_theatre_of_magic as curator
		from build_external_evidence_manifest import check_manifest

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		directory = Path(root) / "theatre-of-magic-1995" / "gi-wiring-photos"
		self.assertEqual(curator.GI_PHOTOGRAPHS_MANIFEST_SHA256, check_manifest(directory, "tom_13"))
		fit = load_json(directory / "back-panel-camera-fit.json")["photos"][0]
		measured = {point["name"]: point["x"] for point in fit["points"]}
		placed = {name: x for bulbs in curator.GI_PLACEMENTS.values() for _n, name, x, _y, _s in bulbs if name.startswith("back panel")}
		self.assertEqual(
			{
				"back panel left low": measured["left_low"],
				"back panel left upper outer": measured["left_upper_outer"],
				"back panel left upper inner": measured["left_upper_inner"],
				"back panel right upper": measured["right_upper"],
				"back panel right low": measured["right_low"],
			},
			placed,
		)
		# The panel's side edges were not used in the fit, so they check it.
		self.assertAlmostEqual(0.0, measured["check_panel_left_edge"], delta=0.02)
		self.assertAlmostEqual(1.0, measured["check_panel_right_edge"], delta=0.02)
		excerpt = (ROOT / "evidence/excerpts/bally.theatre-of-magic.1995/gi-lit-photographs.md").read_text(encoding="utf-8")
		self.assertIn(curator.GI_PHOTOGRAPHS_MANIFEST_SHA256, excerpt)
		posts = {post["post_id"]: post["text"] for post in load_json(directory / "posts.json")}
		self.assertIn("my lights on string 4 and 5 are completely out", posts["3918502"])
		self.assertIn("2 on the left, 1 on the right", posts["6940767"])

	def test_underside_photographs_are_retained_under_their_manifest(self) -> None:
		import hashlib

		import curate_theatre_of_magic as curator
		from build_external_evidence_manifest import check_manifest

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		directory = Path(root) / "theatre-of-magic-1995" / "underside-photographs"
		self.assertEqual(curator.UNDERSIDE_MANIFEST_SHA256, check_manifest(directory, "tom_13"))
		listed = load_json(directory / "sources.json")
		for item in listed["photographs"] + listed["video_frames"]:
			self.assertEqual(item["sha256"], hashlib.sha256((directory / item["file"]).read_bytes()).hexdigest(), item["file"])
		roots = {"review-artifacts": Path(root), "vpx-sources": curator.configured_vpx_sources_root(required=True)}
		for name, page in load_json(ROOT / curator.PHOTO_REGISTER_SEED_RELATIVE)["pages"].items():
			image = page["image"]
			self.assertEqual(image["sha256"], curator._file_sha256(roots[image["root"]] / image["path"]), name)

	def test_owner_gi_reports_are_retained_under_their_manifest(self) -> None:
		import hashlib

		import curate_theatre_of_magic as curator
		from build_external_evidence_manifest import check_manifest

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		directory = Path(root) / "theatre-of-magic-1995" / "field-reports"
		self.assertEqual(curator.FIELD_REPORTS_MANIFEST_SHA256, check_manifest(directory, "tom_13"))
		# Every retained page an excerpt cites by hash is in the directory with that hash.
		for excerpt in ("gi-backbox-field-reports.md", "gi-playfield-field-reports.md"):
			text = (ROOT / "evidence" / "excerpts" / "bally.theatre-of-magic.1995" / excerpt).read_text(encoding="utf-8")
			import re

			cited = re.findall(r"`([A-Za-z0-9._-]+\.(?:html|json|jpeg))`(?: \(|, )SHA-256\s+`([0-9a-f]{64})`", text)
			self.assertEqual(4 if excerpt.startswith("gi-backbox") else 6, len(cited), excerpt)
			for name, digest in cited:
				self.assertEqual(digest, hashlib.sha256((directory / name).read_bytes()).hexdigest(), name)


if __name__ == "__main__":
	unittest.main()

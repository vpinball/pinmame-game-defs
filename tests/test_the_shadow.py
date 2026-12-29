from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

MACHINE_ID = "bally.the-shadow.1994"
DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "the-shadow-1994.json"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "the-shadow-1994.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "the-shadow-1994.json"
SEEDS = {
	"callout_seed_sha256": "the-shadow-1994-callouts.json",
	"camera_seed_sha256": "the-shadow-1994-cameras.json",
	"photo_register_seed_sha256": "the-shadow-1994-photo-register.json",
}
# The placements that nothing settles; the spatial report gives the reasons.
OBSERVED = {
	"lamp.matrix-83.emitter", "lamp.matrix-84.emitter", "switch.matrix-58.sensor",
	"switch.matrix-71.sensor", "switch.matrix-72.sensor", "switch.matrix-73.sensor", "switch.matrix-74.sensor",
	"device.center-back-flasher.emitter", "device.right-back-flasher.emitter", "switch.matrix-85.sensor", "switch.matrix-86.sensor", "switch.matrix-87.sensor", "switch.matrix-88.sensor",
	"device.mini-drop-bank.effect",
}
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "the-shadow-1994.md"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "bally" / "the-shadow-1994.json"
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"

DRIVER_IDS = {
	"ts_lx5", "ts_dx5", "ts_lh6", "ts_lh6p", "ts_dh6", "ts_la6", "ts_da6", "ts_lf6", "ts_df6", "ts_lm6", "ts_dm6",
	"ts_lx4", "ts_dx4", "ts_la4", "ts_da4", "ts_lf4", "ts_la2", "ts_da2", "ts_pa1", "ts_pa2",
}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
# tsGameData's inverted-switch mask as printed in src/wpc/sims/wpc/prelim/ts.c.
INVERTED_MASK = (0x00, 0x00, 0x00, 0xE7, 0x7F, 0x00, 0x00, 0x00, 0xF0, 0x00, 0x00, 0x00)
# Cells printed with the opto shading on the switch matrix (printed 2-40).
PRINTED_SHADED = {31, 32, 33, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 85, 86, 87, 88}


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def first_xy(device: dict) -> tuple[float, float]:
	placement = device["spatial"]["placements"][0]
	return placement["x"], placement["y"]


def mask_addresses(mask: tuple[int, ...]) -> set[int]:
	return {column * 10 + bit + 1 for column, value in enumerate(mask) for bit in range(8) if value >> bit & 1}


class TheShadowTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gis = by_address(cls.definition, "outputs", "pinmame.output.gi")
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}

	def test_identity_and_partial_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, "The Shadow", "Bally", 1994), (machine["id"], machine["name"], machine["manufacturer"], machine["year"]))
		self.assertEqual((2528, "G4jPX-M85YZ", "physical_pinball"), (machine["ipdb_id"], machine["opdb_id"], machine["kind"]))
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual("observed", coverage["dimensions"]["spatial_placement"])
		self.assertEqual({"validated"}, {status for name, status in coverage["dimensions"].items() if name != "spatial_placement"})
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("pinmame.wpc-security", self.definition["controller"]["platform"])
		self.assertFalse(AUTHOR_READY_PATH.exists())

	def test_catalog_maps_all_twenty_drivers_here(self) -> None:
		catalog = load_json(CATALOG_PATH)
		mapped = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == MACHINE_ID}
		self.assertEqual(DRIVER_IDS, mapped)
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS, set(drivers))
		self.assertEqual({"ts_pa1", "ts_pa2"}, {driver_id for driver_id, driver in drivers.items() if driver["physical_compatibility"] == "compatible"})

	def test_the_full_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(self.dips))
		self.assertEqual({83, 117, 118}, {address for address, device in self.switches.items() if device["availability"] == "unused"})

	def test_opto_polarity_matches_the_re_derived_pinmame_mask(self) -> None:
		normalized = mask_addresses(INVERTED_MASK)
		self.assertEqual(PRINTED_SHADED, normalized)
		closed = {address for address, device in self.switches.items() if address in MATRIX_ADDRESSES and device.get("normally_closed")}
		self.assertEqual(normalized, closed)
		self.assertEqual(normalized, {address for address, device in self.switches.items() if device.get("physical", {}).get("switch_type") == "opto" and address < 100})

	def test_cabinet_buttons(self) -> None:
		self.assertEqual(["cabinet.launch"], self.switches[11]["roles"])
		self.assertEqual(["cabinet.action"], self.switches[12]["roles"])
		self.assertEqual(["cabinet.action"], self.switches[34]["roles"])
		for address in (11, 12, 13, 23, 34):
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
		self.assertIn("Phurba", self.switches[34]["physical"]["notes"])

	def test_always_closed_switch(self) -> None:
		device = self.switches[24]
		self.assertEqual("constant", device["kind"])
		self.assertTrue(device["constant_active"])
		self.assertIn("table quirk", device["physical"]["notes"])

	def test_dip_bank_follows_the_printed_country_chart(self) -> None:
		self.assertIn("America Off", self.dips[1]["physical"]["notes"])
		self.assertIn("Euopean Off", self.dips[6]["physical"]["notes"])
		self.assertIn("Spain Off", self.dips[5]["physical"]["notes"])

	def test_the_output_space_is_enumerated_with_honest_kinds(self) -> None:
		self.assertEqual(set(range(1, 52)), set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(5)), set(self.gis))
		kinds = {address: device["kind"] for address, device in self.solenoids.items()}
		self.assertEqual({19, 20}, {address for address, kind in kinds.items() if kind == "motor"})
		self.assertEqual({35}, {address for address, kind in kinds.items() if kind == "magnet"})
		self.assertEqual({17, 18, 21, 22, 23, 26, 27, 28}, {address for address, kind in kinds.items() if kind == "flasher"})
		unused = {address for address, device in self.solenoids.items() if device["availability"] == "unused"}
		self.assertEqual({32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50}, unused)
		self.assertEqual("virtual", self.solenoids[51]["kind"])
		self.assertIn("mechanics bit 1", self.solenoids[51]["physical"]["notes"])
		self.assertEqual(set(), {address for address, device in self.lamps.items() if device["availability"] != "used"})

	def test_each_board_transistor_drives_one_output(self) -> None:
		seen: dict[tuple[str, str], int] = {}
		for address, device in self.solenoids.items():
			wiring = device.get("wiring", {})
			if "driver_transistor" not in wiring:
				continue
			key = (wiring["board"], wiring["driver_transistor"])
			self.assertNotIn(key, seen, f"{key} on {seen.get(key)} and {address}")
			seen[key] = address
		self.assertEqual("Q1", self.solenoids[35]["wiring"]["driver_transistor"])
		self.assertEqual("Q5", self.solenoids[36]["wiring"]["driver_transistor"])

	def test_fliptronic_upper_left_circuits_drive_the_magnet_and_knock_down(self) -> None:
		self.assertEqual("J902-3", self.solenoids[35]["wiring"]["control_connection"])
		self.assertEqual("J902-1", self.solenoids[36]["wiring"]["control_connection"])
		for address in (35, 36):
			self.assertIn("flipper block prints", self.solenoids[address]["physical"]["notes"])
		self.assertEqual(["flipper.upper.right"], self.solenoids[33]["roles"])

	def test_battlefield_mechanism(self) -> None:
		mechanisms = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		battlefield = mechanisms["mechanism.battlefield"]
		self.assertEqual("motorized", battlefield["kind"])
		self.assertIn("switch.matrix-37", battlefield["sensors"])
		self.assertIn("switch.matrix-38", battlefield["sensors"])
		self.assertIn("19 alone toward position 18 closing 38", battlefield["behavior"])
		# The beam of 36 is fixed to the mini playfield; only the head moves.
		self.assertIn("crosses the front of the mini playfield from side to side", battlefield["behavior"])
		self.assertNotIn("on the Battlefield kicker head", self.switches[36]["physical"]["notes"])
		ids = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertEqual(set(), set(mechanism["actuators"] + mechanism["sensors"]) - ids, mechanism["id"])
		used = {device["id"] for device in self.solenoids.values() if device["kind"] in {"coil", "motor", "magnet"} and device["availability"] == "used"}
		actuators = {actuator for mechanism in self.definition["mechanisms"] for actuator in mechanism["actuators"]}
		self.assertEqual(set(), used - actuators)

	def test_backbox_gi_and_lamp_misprints(self) -> None:
		for address in (2, 3):
			self.assertEqual("cabinet_or_service", self.gis[address]["spatial"]["reason"])
		for address in (0, 1, 4):
			self.assertEqual("validated", self.gis[address]["spatial"]["status"])
		# The power driver connector list's reversed J120/J121 wording is disclosed on every string, not silently dropped.
		for device in self.gis.values():
			self.assertIn("printed 3-28", device["physical"]["notes"])
		# The triac switches the return side: the return pin is the control connection, the 6.8VAC pin the supply.
		self.assertEqual(("J121-1 (Playfield)", "Brown", "J121-7 (Playfield)", "Wht-Brn"), tuple(self.gis[0]["wiring"][key] for key in ("control_connection", "control_wire", "power_connection", "power_wire")))
		self.assertEqual(("J120-5 (Backbox)", "Green", "J120-10 (Backbox)", "Wht-Grn"), tuple(self.gis[3]["wiring"][key] for key in ("control_connection", "control_wire", "power_connection", "power_wire")))
		self.assertEqual("Mini Left Standup 3", self.lamps[62]["label"])
		self.assertEqual("Mini Left Standup 2", self.lamps[63]["label"])
		self.assertIn("misprints", self.lamps[62]["physical"]["notes"])

	def test_every_placement_but_the_unsettled_ones_is_validated_and_in_range(self) -> None:
		observed = set()
		for device in self.definition["inputs"] + self.definition["outputs"]:
			spatial = device["spatial"]
			if spatial["status"] == "not_applicable":
				continue
			statuses = {placement["provenance"]["status"] for placement in spatial["placements"]}
			self.assertEqual({spatial["status"]}, statuses, device["id"])
			for placement in spatial["placements"]:
				if placement["provenance"]["status"] != "validated":
					self.assertEqual("observed", placement["provenance"]["status"], placement["id"])
					observed.add(placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
		self.assertEqual(OBSERVED, observed)

	def test_gi_strings_hold_the_sockets_of_the_bare_boards(self) -> None:
		self.assertEqual({0: 16, 1: 12, 4: 9}, {address: self.gis[address]["physical"]["quantity"] for address in (0, 1, 4)})
		for address in (0, 1, 4):
			ids = [placement["id"] for placement in self.gis[address]["spatial"]["placements"]]
			self.assertEqual([f"gi.string-{address + 1}.emitter.{index}" for index in range(1, len(ids) + 1)], ids)
			self.assertEqual(self.gis[address]["physical"]["quantity"], len(ids))
		# One row per bulb in the excerpt, under the hole that the register gives it.
		import curate_the_shadow as curator

		seed = load_json(ROOT / curator.REGISTER_SEED_RELATIVE)
		rows = {row[0]: row[1] for row in re.findall(r"(?m)^\| (\d\.\d+) \| (h\d+) \|", (curator.EXCERPT_DIRECTORY / "gi-sockets-and-wires.md").read_text(encoding="utf-8"))}
		bulbs = {name: position["read"] for name, position in seed["positions"].items() if name.startswith("gi.")}
		self.assertEqual({f"{name[10]}.{name.rsplit('.', 1)[1]}": read for name, read in bulbs.items()}, rows)
		self.assertEqual(37, len(set(rows.values())))

	def test_flash_circuits_have_their_printed_sockets(self) -> None:
		for address, quantity in {17: 1, 18: 1, 21: 2, 22: 2, 23: 2, 26: 1, 27: 1, 28: 1}.items():
			self.assertEqual(quantity, len(self.solenoids[address]["spatial"]["placements"]), address)
			self.assertEqual(quantity, self.solenoids[address]["physical"]["quantity"], address)
		for address in (21, 22, 23):
			identifier = self.solenoids[address]["id"]
			self.assertEqual([f"{identifier}.emitter", f"{identifier}.emitter.playfield"], [placement["id"] for placement in self.solenoids[address]["spatial"]["placements"]])
		for address in (81, 82, 83, 84):
			self.assertIn("glow sprite", self.lamps[address]["physical"]["notes"])

	def test_the_register_places_exactly_the_published_bulbs(self) -> None:
		import curate_the_shadow as curator

		register = curator.photo_register()
		for name, item in register["positions"].items():
			self.assertTrue(item["checks"], name)
			self.assertLessEqual(max(check["offset"] for check in item["checks"]), 0.009, name)
		original = load_json(ROOT / curator.REGISTER_SEED_RELATIVE)
		for name in ("gi.string-1.emitter.8", "device.left-side-flasher.emitter", "opening.battle-drop-target"):
			seed = copy.deepcopy(original)
			position = seed["positions"][name]
			seed["pages"][position["page"]]["reads"][position["read"]]["pixel"][1] += 60
			with self.assertRaises((RuntimeError, ValueError), msg=name):
				curator.photo_register(seed)

	def test_the_cameras_refuse_a_moved_read(self) -> None:
		import curate_the_shadow as curator

		original = load_json(ROOT / curator.CAMERA_SEED_RELATIVE)
		self.assertEqual([975, 2122], original["bounds"])
		self.assertFalse([key for key, photo in original["photos"].items() if "focal" in photo], "every photograph tells its own lens")
		for key, read in (("B", "ring jewel left-left"), ("I", "insert 64")):
			seed = copy.deepcopy(original)
			seed["photos"][key]["reads"][read][0] += 300
			with self.assertRaises(ValueError, msg=read):
				curator.camera_result(seed)

	def test_the_mini_playfield_stands_where_the_photographs_show_it(self) -> None:
		import curate_the_shadow as curator

		cameras = curator.camera_result()["parts"]
		for name, table in curator.MINI_TABLE_POINTS.items():
			place = curator.on_mini_playfield(name)
			self.assertTrue(0.04 < math.dist(table, place) < 0.11, name)
			if name.startswith("target 8"):
				self.assertLessEqual(cameras[name]["offset"], 0.025, name)
		self.assertEqual(self.switches[71]["spatial"]["placements"][0]["x"], curator.on_mini_playfield("target 71")[0])

	def test_moved_placements_are_refused(self) -> None:
		import curate_the_shadow as curator

		placements = curator.drawing_callouts.placements_of(self.definition)
		curator.placement_checks(placements)
		for name in ("lamp.matrix-81.emitter", "lamp.matrix-61.emitter", "switch.matrix-64.sensor", "switch.matrix-85.sensor", "device.left-back-flasher.emitter", "device.right-side-flasher.emitter"):
			with self.assertRaises((RuntimeError, ValueError), msg=name):
				curator.placement_checks({**placements, name: (placements[name][0], placements[name][1] + 0.035)})
		first, second = "switch.matrix-86.sensor", "switch.matrix-87.sensor"
		with self.assertRaises((RuntimeError, ValueError)):
			curator.placement_checks({**placements, first: placements[second], second: placements[first]})

	def test_a_switch_off_its_opening_is_refused(self) -> None:
		from unittest import mock

		import curate_the_shadow as curator

		register = curator.photo_register()
		curator.opening_checks(register)
		for address, moved in ((57, (0.9, 0.19)), (64, (0.753, 0.107)), (27, (0.9, 0.553743))):
			with mock.patch.dict(curator.SWITCH_POSITIONS, {address: moved}), self.assertRaises(RuntimeError, msg=address):
				curator.opening_checks(register)
		with mock.patch.dict(curator.SWITCH_POSITIONS, {37: (0.185, 0.208)}), self.assertRaises(RuntimeError):
			curator.interrupter_checks(load_json(ROOT / curator.REGISTER_SEED_RELATIVE))
		with mock.patch.dict(curator.SWITCH_POSITIONS, {84: (0.36, 0.05)}), self.assertRaises(RuntimeError):
			curator.inset_checks(load_json(ROOT / curator.CALLOUT_SEED_RELATIVE))

	def test_the_report_pins_the_seeds_and_names_the_weaker_points(self) -> None:
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual(("pinmame-spatial-blockers", "partial"), (report["format"], report["status"]))
		self.assertEqual(OBSERVED, {name for blocker in report["blockers"] for name in blocker["placements"]})
		self.assertTrue(all("Resolution path: " in blocker["reason"] for blocker in report["blockers"]))
		self.assertEqual([58, 71, 72, 73, 74, 85, 86, 87, 88], report["observed_input_addresses"])
		self.assertEqual({83, 84, 24, 27, 28}, {item["address"] for item in report["observed_output_bindings"]})
		for key, name in SEEDS.items():
			path = ROOT / "tools/seeds/bally" / name
			self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), report["source_hashes"][key])
			self.assertEqual(report["source_hashes"]["photographs_manifest_sha256"], load_json(path)["retained_artifacts"]["manifest_sha256"])
		self.assertIn("## Weaker points", SPATIAL_REPORT_PATH.with_suffix(".md").read_text(encoding="utf-8"))

	def test_the_blockers_quote_the_measured_moves(self) -> None:
		report = load_json(SPATIAL_REPORT_PATH)
		parts = report["unsettled_on_photographs"]["parts"]
		reasons = {name: blocker["reason"] for blocker in report["blockers"] for name in blocker["placements"]}
		quoted = {
			"lamp.matrix-83.emitter": [parts["ring 83, other machines"][key] for key in ("apart_mixed", "apart")],
			"lamp.matrix-84.emitter": [parts["ring 84, other machines"][key] for key in ("apart_mixed", "apart")],
			"switch.matrix-58.sensor": [parts["switch 58, on the clear exit tube"][key] for key in ("offset", "mixed", "worst")],
			"switch.matrix-71.sensor": [*(max(parts[f"target {address}"][key] for address in range(71, 75)) for key in ("mixed", "worst")), *(pick(parts[f"target {address}"]["offset"] for address in range(71, 75)) for pick in (min, max))],
			"switch.matrix-85.sensor": [parts["target 85"]["offset"], *(parts[f"target {address}"][key] for key in ("mixed", "worst") for address in range(85, 89))],
			"device.right-back-flasher.emitter": [parts[f"{side} panel dome, other machines"][key] for key in ("apart_mixed", "apart") for side in ("middle", "right")],
		}
		for name, values in quoted.items():
			for value in values:
				self.assertRegex(reasons[name], rf"\b{value}\b".replace(".", r"\."), name)
		self.assertTrue(all(item["apart_mixed"] > 0.03 for ring in ("ring 83", "ring 84") for name, item in parts.items() if name.startswith(ring) and "apart" in item))
		domes = {name: item for name, item in parts.items() if "panel dome" in name}
		self.assertEqual(6, len(domes))
		self.assertLessEqual(max(item["worst"] for item in domes.values()), 0.02)
		# The mixtures of the two readers' reads decide: the left dome holds, the other two do not.
		self.assertEqual({"left": 0.015, "middle": 0.022, "right": 0.033}, {name.split()[0]: item["apart_mixed"] for name, item in domes.items() if "apart" in item})
		self.assertIn("within 0.015 of each other", SPATIAL_REPORT_PATH.with_suffix(".md").read_text(encoding="utf-8"))
		self.assertEqual("validated", self.solenoids[26]["spatial"]["status"])

	def test_derived_placements_are_declared_projections(self) -> None:
		import curate_the_shadow as curator

		report = load_json(SPATIAL_REPORT_PATH)
		declared = {(entry["group"], entry["address"]) for entry in report["projections"]}
		self.assertEqual(set(), set(curator.DERIVED_PLACEMENTS) - declared)
		self.assertEqual({("pinmame.input.switch", address) for address in (36, 41, 42, 43, 44, 45, 46)} | {("pinmame.output.solenoid", address) for address in (3, 4, 5, 6, 15, 19, 20, 24)}, declared)

	def test_callback_notes_quote_the_vpw_script(self) -> None:
		for address in (17, 18, 21, 22, 23, 26, 27, 28):
			self.assertIn(f"SolModCallback({address}) = SolFlash{address}", self.solenoids[address]["physical"]["notes"])
		self.assertIn("commented out", self.solenoids[46]["physical"]["notes"])

	def test_geometric_ordering(self) -> None:
		# Outlanes and return lanes on their printed sides.
		for left, right in ((18, 15), (17, 16), (61, 62)):
			self.assertLess(first_xy(self.switches[left])[0], first_xy(self.switches[right])[0])
		# Mini drop targets left to right.
		xs = [first_xy(self.switches[address])[0] for address in (85, 86, 87, 88)]
		self.assertEqual(sorted(xs), xs)
		# Mini left standups at the Battlefield's left edge, mini right standups at its right edge.
		self.assertLess(max(first_xy(self.switches[a])[0] for a in (71, 72, 73, 74)), min(first_xy(self.switches[a])[0] for a in (81, 82, 84)))
		# The three locked balls lie from right to left.
		self.assertGreater(first_xy(self.switches[63])[0], first_xy(self.switches[64])[0])
		self.assertGreater(first_xy(self.switches[64])[0], first_xy(self.switches[65])[0])
		# The Battlefield motor's limit switches bracket the middle of the beam.
		self.assertLess(first_xy(self.switches[37])[0], first_xy(self.switches[36])[0])
		self.assertLess(first_xy(self.switches[36])[0], first_xy(self.switches[38])[0])

	def test_sources_carry_hashed_reviewed_excerpts_without_local_paths(self) -> None:
		text = json.dumps(self.definition)
		self.assertNotIn("E:/", text)
		self.assertNotIn("C:\\", text)
		excerpts = self.sources["manual.bally.the-shadow.1994.operations-manual"]["excerpts"]
		self.assertEqual(40, len(excerpts))
		for excerpt in excerpts:
			self.assertEqual(excerpt["sha256"], hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest())
			self.assertEqual(excerpt["image_sha256"], hashlib.sha256((ROOT / excerpt["image"]).read_bytes()).hexdigest())
			self.assertTrue(excerpt["reviewed"])
		for identifier in ("manual.bally.the-shadow.1994.parts-list", "photo.pinside.the-shadow-sale-advertisements"):
			[excerpt] = self.sources[identifier]["excerpts"]
			self.assertEqual(excerpt["sha256"], hashlib.sha256((ROOT / excerpt["path"]).read_bytes()).hexdigest())

	def test_no_other_machine_identifier_leaks_into_the_artifacts(self) -> None:
		catalog = load_json(CATALOG_PATH)
		foreign = {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] != MACHINE_ID}
		artifacts = DEFINITION_PATH.read_text(encoding="utf-8") + KNOWLEDGE_PATH.read_text(encoding="utf-8") + SPATIAL_REPORT_PATH.read_text(encoding="utf-8")
		tokens = {token.lower() for token in re.findall(r"[A-Za-z0-9_]+", artifacts)}
		# Words that happen to be driver ids, each reviewed: English words, the DIP chart's country "America" and
		# the "v1" of the VPW table's file name "VPW Mod v1.0".
		self.assertEqual(set(), tokens & foreign - {"america", "escape", "pinball", "real", "v1"})
		for inherited in ("i500", "Indianapolis", "Turbo Wrench", "Race Track"):
			self.assertNotIn(inherited, artifacts)

	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_the_shadow as curator
		from pinmame_game_defs.jsonio import canonical_bytes

		expected = canonical_bytes(curator.build())
		self.assertEqual(expected, canonical_bytes(curator.build()))
		self.assertEqual(expected, DEFINITION_PATH.read_bytes())
		self.assertEqual(expected, SEED_PATH.read_bytes())
		curator.check(ROOT)

	def test_curator_refuses_drift(self) -> None:
		import shutil
		import tempfile

		import curate_the_shadow as curator

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			for path in (DEFINITION_PATH, SEED_PATH, SPATIAL_REPORT_PATH, SPATIAL_REPORT_PATH.with_suffix(".md")):
				target = root / path.relative_to(ROOT)
				target.parent.mkdir(parents=True, exist_ok=True)
				shutil.copyfile(path, target)
			curator.check(root)
			drifted = root / DEFINITION_PATH.relative_to(ROOT)
			drifted.write_bytes(drifted.read_bytes().replace(b"Inner Sanctum", b"Inner Sanctvm", 1))
			with self.assertRaises(RuntimeError):
				curator.check(root)

	def test_pinned_pinmame_declares_the_game(self) -> None:
		from pinmame_game_defs.workspace import resolve_working_root

		checkout = os.environ.get("PINMAME_SOURCE_ROOT")
		candidates = [Path(checkout)] if checkout else []
		working_root = resolve_working_root(ROOT)
		if working_root is not None:
			candidates.append(working_root / "source-checkouts" / "pinmame")
		base = next((path for path in candidates if (path / "src/wpc/sims/wpc/prelim/ts.c").is_file()), None)
		if base is None:
			self.skipTest("pinned PinMAME checkout is not available")
		text = (base / "src/wpc/sims/wpc/prelim/ts.c").read_text(encoding="utf-8", errors="replace")
		self.assertIn("{ 0x00, 0x00, 0x00, 0xe7, 0x7f, 0x00, 0x00, 0x00, 0xf0, 0x00, 0x00, 0x00}", text)
		self.assertIn("FLIP_SW(FLIP_L | FLIP_UR) | FLIP_SOL(FLIP_L | FLIP_UR)", text)
		self.assertIn("19, 20, MECH_LINEAR|MECH_STOPEND|MECH_TWODIRSOL, TS_MINIPFPOS+1, TS_MINIPFPOS-1", text)
		self.assertEqual(DRIVER_IDS, {f"ts_{suffix}" for suffix in re.findall(r"CORE_(?:GAMEDEF|CLONEDEF)\s*\(ts,(\w+)", text)})


class TheShadowRetainedEvidenceTests(unittest.TestCase):
	def _root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not set")
		return Path(value)

	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_the_shadow as curator

		curator.verify_extraction_manifest(self._root("PINMAME_VPX_SOURCES_ROOT"))

	def test_retained_tables_scripts_and_claims(self) -> None:
		import curate_the_shadow as curator

		root = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "the-shadow-1994"
		self.assertEqual(curator.TABLE_SHA256, hashlib.sha256((root / "vpw-mod-1.0" / "source" / "The Shadow (Bally 1994) VPW Mod v1.0.vpx").read_bytes()).hexdigest())
		script = (root / "vpw-mod-1.0" / "extracted-vpxtool" / "script.vbs").read_bytes()
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256(script).hexdigest())
		text = script.decode("latin-1")
		self.assertIn('Const cGameName = "ts_lx5"', text)
		self.assertIn(".InitSw 0, 41, 42, 43, 44, 45, 0, 0", text)
		self.assertIn("bsLock.InitSw 0,63,64,65,0,0,0,0", text)
		self.assertIn('SolCallback(35) = "SolMagnetOn"', text)
		self.assertIn('SolCallback(sURFlipper) = "SolURFlipper"', text)
		self.assertIn("NewKickerPos = Controller.GetMech(0)", text)
		self.assertNotRegex(text, r"(?m)^\s*SolCallback\(15\)")
		self.assertEqual(curator.LEGACY_TABLE_SHA256, hashlib.sha256((root / "source" / "The Shadow (Bally 1994).vpx").read_bytes()).hexdigest())
		legacy = (root / "extracted-vpxtool" / "script.vbs").read_bytes()
		self.assertEqual(curator.LEGACY_SCRIPT_SHA256, hashlib.sha256(legacy).hexdigest())
		self.assertIn("Flash 81, F181", legacy.decode("latin-1"))

	def test_derived_placements_recompute_from_the_extraction(self) -> None:
		import curate_the_shadow as curator

		items = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "the-shadow-1994" / "vpw-mod-1.0" / "extracted-vpxtool" / "gameitems"

		def mesh_center(name: str) -> tuple[float, float]:
			xs: list[float] = []
			ys: list[float] = []
			for line in (items / f"Primitive.{name}.obj").read_text(encoding="utf-8").splitlines():
				if line.startswith("v "):
					_, x, y, *_ = line.split()
					xs.append(float(x))
					ys.append(float(y))
			return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

		def wall_center(name: str) -> tuple[float, float]:
			wall = json.loads((items / f"Wall.{name}.json").read_text(encoding="utf-8"))["Wall"]
			xs = [point["x"] for point in wall["drag_points"]]
			ys = [point["y"] for point in wall["drag_points"]]
			return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

		definition = load_json(DEFINITION_PATH)
		devices = {(d["binding"]["group"], int(d["binding"]["device"])): d for d in definition["inputs"] + definition["outputs"]}
		for key, (method, names) in curator.DERIVED_PLACEMENTS.items():
			centers = [(mesh_center if method == "mesh" else wall_center)(name) for name in names]
			x = sum(c[0] for c in centers) / len(centers) / 975.0
			y = sum(c[1] for c in centers) / len(centers) / 1974.0
			placement = devices[key]["spatial"]["placements"][0]
			self.assertAlmostEqual(x, placement["x"], places=5, msg=str(key))
			self.assertAlmostEqual(y, placement["y"], places=5, msg=str(key))

	def test_the_mini_playfields_table_points_recompute_from_the_extraction(self) -> None:
		import curate_the_shadow as curator

		items = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "the-shadow-1994" / "vpw-mod-1.0" / "extracted-vpxtool" / "gameitems"

		def item(kind: str, name: str) -> dict:
			return load_json(items / f"{kind}.{name}.json")[kind]

		def box(points: list[tuple[float, float]]) -> tuple[float, float]:
			xs, ys = zip(*points)
			return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

		def wall(name: str) -> tuple[float, float]:
			return box([(point["x"], point["y"]) for point in item("Wall", name)["drag_points"]])

		for name, point in curator.MINI_TABLE_POINTS.items():
			kind, _, number = name.partition(" ")
			if kind == "lamp":
				centre = item("Light", f"l{number}")["center"]
				found = (centre["x"], centre["y"])
			elif kind == "target":
				found = wall(f"sw{number}")
			elif kind == "photocell":
				flasher = item("Flasher", {"left": "FotocellulaSxBat", "right": "FotocellulaDxBat"}[number])
				found = (flasher["pos_x"], flasher["pos_y"])
			elif name == "kicker head":
				lines = (items / "Primitive.SlingMiniPF.obj").read_text(encoding="utf-8").splitlines()
				found = box([(float(line.split()[1]), float(line.split()[2])) for line in lines if line.startswith("v ")])
			else:
				found = wall({"left": "Wall4", "right": "Wall004"}[kind])
			self.assertAlmostEqual(found[0] / 975, point[0], places=5, msg=name)
			self.assertAlmostEqual(found[1] / 1974, point[1], places=5, msg=name)

	def test_retained_photographs_match_the_seeds(self) -> None:
		root = self._root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		folder = root / "the-shadow" / "photographs"
		digest = hashlib.sha256((folder / "manifest.json").read_bytes()).hexdigest()
		for name in SEEDS.values():
			seed = load_json(ROOT / "tools/seeds/bally" / name)
			self.assertEqual({"directory": "the-shadow/photographs", "manifest_sha256": digest}, seed["retained_artifacts"])
			for key, item in {**seed.get("pages", {}), **seed.get("photos", {})}.items():
				if item["image"]["root"].startswith("review"):
					self.assertEqual(item["image"]["sha256"], hashlib.sha256((root / item["image"]["path"]).read_bytes()).hexdigest(), key)
		for item in load_json(folder / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], hashlib.sha256((folder / item["path"]).read_bytes()).hexdigest(), item["path"])
		seed = load_json(ROOT / "tools/seeds/bally" / SEEDS["camera_seed_sha256"])
		again = root / seed["second_reads_artifacts"]["directory"]
		self.assertEqual(seed["second_reads_artifacts"]["manifest_sha256"], hashlib.sha256((again / "manifest.json").read_bytes()).hexdigest())
		found: dict[tuple[str, str, str], list[float] | None] = {}
		for item in load_json(again / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], hashlib.sha256((again / item["path"]).read_bytes()).hexdigest(), item["path"])
			if item["path"].endswith("reads.json"):
				found.update({(item["path"].split("/")[0], read["photo"], read["read"]): read["pixel"] for read in load_json(again / item["path"]).values()})
		for key, photo in seed["photos"].items():
			for read, pixel in photo.get("second_reads", {}).items():
				self.assertIn(pixel, [value for (_, seen, name), value in found.items() if (seen, name) == (key, read)], (key, read))
				if read.startswith("panel dome"):
					self.assertEqual(photo["reads"][read], found["panel-domes-first-reader", key, read])
					self.assertEqual(pixel, found["panel-domes-second-reader", key, read])
		listed = {item["path"] for item in load_json(folder / "manifest.json")["files"]}
		self.assertEqual({item["file"] for item in load_json(folder / "provenance.json")}, {path for path in listed if "/" not in path} - {"provenance.json"})

	def test_the_drawings_seeds_match_the_retained_renders(self) -> None:
		root = self._root("PINMAME_MANUALS_ROOT")
		for name in ("the-shadow-1994-callouts.json", "the-shadow-1994-photo-register.json"):
			for key, page in load_json(ROOT / "tools/seeds/bally" / name)["pages"].items():
				if page["image"]["root"] == "manuals":
					self.assertEqual(page["image"]["sha256"], hashlib.sha256((root / page["image"]["path"]).read_bytes()).hexdigest(), key)

	def test_retained_manual_hash(self) -> None:
		import curate_the_shadow as curator

		root = self._root("PINMAME_MANUALS_ROOT") / "by-machine" / "bally.the-shadow.1994" / "ipdb-2528"
		self.assertEqual(curator.MANUAL_SHA256, hashlib.sha256((root / "Manual_Bally_1994_The_Shadow.pdf").read_bytes()).hexdigest())


if __name__ == "__main__":
	unittest.main()

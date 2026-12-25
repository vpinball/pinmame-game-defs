from __future__ import annotations

import importlib.util
import json
import os
import sys
import unittest
import unittest.mock
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "williams" / "the-getaway-high-speed-ii-1992.json"
SEED_PATH = ROOT / "tools" / "seeds" / "williams" / "the-getaway-high-speed-ii-1992.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "williams" / "the-getaway-high-speed-ii-1992.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "the-getaway-high-speed-ii-1992.md"
CONTROLLER_PATH = ROOT / "controllers" / "pinmame" / "wpc-fliptronic.json"
SPATIAL_REPORT_PATH = ROOT / "reports" / "spatial" / "williams" / "the-getaway-high-speed-ii-1992.json"

DRIVER_IDS = {
	"gw_l5", "gw_d5", "gw_l5c", "gw_pb", "gw_pc", "gw_pd", "gw_p7", "gw_p8",
	"gw_l1", "gw_d1", "gw_l2", "gw_d2", "gw_l3", "gw_d3",
}
MATRIX_ADDRESSES = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
UNUSED_MATRIX_ADDRESSES = {11, 12, 35, 47, 48, 64, 66, 68}
OPTO_ADDRESSES = {81, 82, 83, 84, 85}
PINNED_LIBRARY_SHA256 = "deb2c99f44af3ae669a716943e737aca4b6b5126d5a786544206d0e7bd77e83c"
SWITCH_EDGES_SOURCES = {
	"gw_l5": "runtime.getaway.gw-l5.switch-edges",
	"gw_l1": "runtime.getaway.gw-l1.switch-edges",
}
FLIPPER_ENABLE_SOURCE = "runtime.getaway.gw-l5.flipper-enable-31"
RUNTIME_DIR = ROOT / "evidence" / "runtime" / "wpc-fliptronic"
EDGES_SCENARIO = ROOT / "tools" / "harness-scenarios" / "wpc-fliptronic" / "gw-switch-edges-84-85.json"
PLAY_SCENARIO = ROOT / "tools" / "harness-scenarios" / "wpc-fliptronic" / "gw-flipper-enable-31.json"
ROM_NAMES = {45: "R BANK MID", 81: "OPTO 1", 84: "ENTER LEFT RAMP", 85: "OPTO MADE LOOP"}
EDGE_SEQUENCE = [45, 45, 81, 81, 84, 84, 85, 85, 84, 84, 85, 85, 45, 45]
GAME_IDENTIFICATION = {"gw_l5": "HIGH SPEED II / 50004 REV. L-5", "gw_l1": "HIGH SPEED II / 50004 REV. L-1"}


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
	import curate_getaway as curator
	import sys

	argv = sys.argv
	sys.argv = ["curate_getaway.py"]
	try:
		curator.main()
	finally:
		sys.argv = argv


class GetawayDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = bindings(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = bindings(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = bindings(cls.definition, "outputs", "pinmame.output.lamp")
		cls.gi = bindings(cls.definition, "outputs", "pinmame.output.gi")

	def test_partial_identity_and_coverage(self) -> None:
		self.assertEqual(2, self.definition["schema_version"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(
			["spatial_placement"],
			self.definition["coverage"]["missing"],
		)
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["semantic_naming"])
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["output_semantics"])
		self.assertEqual("candidate", self.definition["coverage"]["dimensions"]["spatial_placement"])
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["physical_wiring"])
		self.assertEqual("williams.the-getaway-high-speed-ii.1992", self.definition["machine"]["id"])
		self.assertEqual("physical_pinball", self.definition["machine"]["kind"])
		self.assertEqual(1000, self.definition["machine"]["ipdb_id"])
		self.assertEqual(1992, self.definition["machine"]["year"])
		self.assertEqual("pinmame.wpc-fliptronic", self.definition["controller"]["platform"])
		self.assertEqual("0x8", self.definition["controller"]["hardware_generation"])
		self.assertTrue(self.definition["controller"]["inversion_applied_by_emulator"])
		self.assertEqual("complete", self.definition["knowledge"]["status"])
		self.assertEqual("validated", self.definition["coverage"]["dimensions"]["recreation_knowledge"])

	def test_both_former_conflicts_are_settled_by_the_rom(self) -> None:
		self.assertEqual([], self.definition["conflicts"])
		self.assertNotIn("conflict.", json.dumps(self.definition))
		# The ROM's T.1 SWITCH EDGES names decide 84/85; both printed pages carry them transposed.
		self.assertEqual("Enter Left Ramp", self.switches[84]["label"])
		self.assertEqual("Opto Made Loop", self.switches[85]["label"])
		for address, printed in ((84, "Opto Made Loop"), (85, "Enter Left Ramp")):
			switch = self.switches[address]
			self.assertEqual("validated", switch["provenance"]["status"])
			self.assertLessEqual(set(SWITCH_EDGES_SOURCES.values()), set(switch["provenance"]["source_refs"]))
			notes = switch["physical"]["notes"]
			self.assertIn(f'print this address as "{printed}"', notes)
			self.assertIn(ROM_NAMES[address], notes)
			self.assertTrue(switch["normally_closed"])
		for address in OPTO_ADDRESSES - {84, 85}:
			self.assertFalse(set(SWITCH_EDGES_SOURCES.values()) & set(self.switches[address]["provenance"]["source_refs"]), address)
		# Public 31 mirrors WPC_GILAMPS bit 7, which the ROM drives in step with its flipper enable.
		solenoid = self.solenoids[31]
		self.assertEqual("used", solenoid["availability"])
		self.assertEqual("virtual", solenoid["kind"])
		self.assertIn(FLIPPER_ENABLE_SOURCE, solenoid["provenance"]["source_refs"])
		self.assertIn("FastFlips.TiltSol", solenoid["physical"]["notes"])
		self.assertIn("third plumb-bob tilt pulse", solenoid["physical"]["notes"])
		for address in (29, 30):
			self.assertNotIn(FLIPPER_ENABLE_SOURCE, self.solenoids[address]["provenance"]["source_refs"])

	def test_the_stale_author_ready_artifact_is_gone(self) -> None:
		self.assertFalse(AUTHOR_READY_PATH.exists())
		self.assertTrue(DEFINITION_PATH.is_file())
		self.assertTrue(KNOWLEDGE_PATH.is_file())

	def test_every_gw_driver_is_claimed_exactly_once_and_is_physically_compatible(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		for driver in self.definition["drivers"]:
			self.assertIn(driver["physical_compatibility"], {"identical", "compatible"}, driver["id"])
			self.assertTrue(driver["variant_notes"].strip(), driver["id"])
		by_id = {driver["id"]: driver for driver in self.definition["drivers"]}
		for driver_id in DRIVER_IDS - {"gw_l5"}:
			self.assertEqual("gw_l5", by_id[driver_id]["clone_of"], driver_id)
		self.assertNotIn("clone_of", by_id["gw_l5"])

	def test_the_full_wpc_fliptronic_input_space_is_enumerated(self) -> None:
		self.assertEqual(set(range(1, 9)) | MATRIX_ADDRESSES | set(range(111, 119)), set(self.switches))
		self.assertEqual(set(range(1, 9)), set(bindings(self.definition, "inputs", "pinmame.input.dip")))
		for address in sorted(UNUSED_MATRIX_ADDRESSES):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {23}):
			self.assertEqual("used", self.switches[address]["availability"], address)
		self.assertEqual("optional", self.switches[23]["availability"])

	def test_printed_opto_polarity_matches_pinmames_inverted_switch_mask_exactly(self) -> None:
		# gwGameData's mask ({...,0x1f,0x00,0x00,0x00}) sets column 8 bits 0-4 (rows 1-5): exactly
		# addresses 81-85. Every other switch must not be normally_closed=True.
		mask = (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x1f, 0x00, 0x00, 0x00)
		self.assertEqual(0x1f, mask[8])
		for address in sorted(MATRIX_ADDRESSES - UNUSED_MATRIX_ADDRESSES - {24}):
			switch = self.switches[address]
			self.assertEqual(address in OPTO_ADDRESSES, switch["normally_closed"], address)
			if address in OPTO_ADDRESSES:
				self.assertEqual("opto", switch["physical"]["switch_type"], address)
		self.assertEqual("constant", self.switches[24]["kind"])
		self.assertTrue(self.switches[24]["constant_active"])
		self.assertTrue(self.switches[24]["initial_active"])
		self.assertEqual("constant", self.switches[24]["spatial"]["reason"])

	def test_the_gear_shifter_is_cabinet_hardware_and_the_trough_is_measured_on_photographs(self) -> None:
		for address in (33, 34):
			self.assertEqual("used", self.switches[address]["availability"], address)
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"], address)
			self.assertEqual("cabinet front, gear shift lever", self.switches[address]["physical"]["location"], address)
			self.assertNotIn("cabinet side", self.switches[address]["physical"]["notes"], address)
		trough = [self.switches[address]["spatial"]["placements"][0] for address in (56, 57, 58)]
		self.assertEqual({"validated"}, {placement["provenance"]["status"] for placement in trough})
		# The printed order, which the wire colours at the switches give as well.
		self.assertLess(trough[0]["x"], trough[1]["x"])
		self.assertLess(trough[1]["x"], trough[2]["x"])
		for placement, expected in zip(trough, ((0.7474, 0.9000), (0.8020, 0.8841), (0.8486, 0.8695))):
			self.assertAlmostEqual(expected[0], placement["x"], delta=0.001)
			self.assertAlmostEqual(expected[1], placement["y"], delta=0.001)

	def test_trough_photographs_that_disagree_or_leave_the_controls_are_refused(self) -> None:
		import curate_getaway as curator
		import photo_fit

		seed = curator.callout_seed()
		photographs = seed["trough_photographs"]["photographs"]
		self.assertEqual(3, len(photographs))
		scan = seed["playfield_scan"]["image"]
		for name, photograph in photographs.items():
			pairs = [(c["pixel"], (c["scan"][0] / scan["width"], c["scan"][1] / scan["height"])) for c in photograph["controls"]]
			self.assertGreaterEqual(len(pairs), 8, name)
			self.assertLess(max(photo_fit.leave_one_out(pairs)), 0.015, name)
		moved = json.loads(json.dumps(seed))
		moved["trough_photographs"]["photographs"]["4309486-3459e4cc1836.jpg"]["reads"]["56"][0] = [350.0, 1621.0]
		with unittest.mock.patch.object(curator, "callout_seed", return_value=moved):
			with self.assertRaisesRegex(RuntimeError, "disagree about trough switch 56"):
				curator.trough_switch(56)
		outside = json.loads(json.dumps(seed))
		outside["trough_photographs"]["photographs"]["4309486-3459e4cc1836.jpg"]["reads"]["58"][0] = [20.0, 1583.0]
		with unittest.mock.patch.object(curator, "callout_seed", return_value=outside):
			with self.assertRaisesRegex(RuntimeError, "outside the controls"):
				curator.trough_switch(58)

	def test_accelerator_coils_and_optos_alternate_along_the_tray(self) -> None:
		placements = [
			self.switches[81], self.solenoids[25], self.switches[82], self.solenoids[26],
			self.switches[83], self.solenoids[28],
		]
		xs = [device["spatial"]["placements"][0]["x"] for device in placements]
		self.assertEqual(sorted(xs), xs)
		self.assertEqual({"validated"}, {device["spatial"]["status"] for device in placements})
		loop = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.supercharger-loop")
		self.assertIn("There is no motor or wheel", loop["behavior"])

	def test_the_diverter_is_one_coil_with_two_windings(self) -> None:
		high, low = self.solenoids[1], self.solenoids[10]
		self.assertEqual(high["physical"]["part_number"], low["physical"]["part_number"])
		self.assertEqual(
			[(p["x"], p["y"]) for p in high["spatial"]["placements"]],
			[(p["x"], p["y"]) for p in low["spatial"]["placements"]],
		)

	def test_the_nine_flash_lamp_holes_hold_the_nine_89_bulbs(self) -> None:
		import curate_getaway as curator

		scan = curator.callout_seed()["playfield_scan"]
		placements = {
			placement["id"]: placement
			for address in range(17, 25) for placement in self.solenoids[address]["spatial"]["placements"]
		}
		self.assertEqual(9, len(scan["flash_holes"]))
		for placement_id, hole in scan["flash_holes"].items():
			placement = placements[placement_id]
			self.assertAlmostEqual(hole["pixel"][0] / scan["image"]["width"], placement["x"], places=6)
			self.assertAlmostEqual(hole["pixel"][1] / scan["image"]["height"], placement["y"], places=6)
			self.assertEqual("validated", placement["provenance"]["status"], placement_id)
		# Every bulb has a hole of its own: a second placement moved onto its pair's socket is refused.
		self.assertEqual([], curator.shared_flash_holes(scan))
		first, second = "device.left-bank-flasher.emitter.1", "device.left-bank-flasher.emitter.2"
		doubled = json.loads(json.dumps(curator.callout_seed()))
		doubled["playfield_scan"]["flash_holes"][second] = doubled["playfield_scan"]["flash_holes"][first]
		self.assertEqual([(first, second)], curator.shared_flash_holes(doubled["playfield_scan"]))
		with unittest.mock.patch.object(curator, "callout_seed", return_value=doubled):
			with self.assertRaisesRegex(RuntimeError, "share a socket hole"):
				curator.build()
		# The scan's frame is checked by switches the table places on its own.
		switches = {p["id"]: p for device in self.switches.values() for p in device["spatial"].get("placements") or []}
		for placement_id, control in scan["controls"].items():
			self.assertAlmostEqual(control["pixel"][0] / scan["image"]["width"], switches[placement_id]["x"], delta=0.003)
			self.assertAlmostEqual(control["pixel"][1] / scan["image"]["height"], switches[placement_id]["y"], delta=0.003)
		# An underside photograph shows the flash sockets of 19 and 24 in the upper holes of the guide plates, not in the
		# G.I. holes beside them that the drawing's leaders end on.
		for placement_id, expected in {
			"device.left-slingshot-flasher.emitter": (0.148711, 0.800682),
			"device.right-slingshot-flasher.emitter": (0.759021, 0.799318),
		}.items():
			self.assertEqual(expected, (placements[placement_id]["x"], placements[placement_id]["y"]), placement_id)
			self.assertIn(curator.UNDERSIDE_SOURCE, placements[placement_id]["provenance"]["source_refs"])
		# The domes stand left to right as 21, 18 and 23, which an owner's flasher test confirms.
		domes = ["device.left-ramp-flasher.emitter.3", "device.supercharger-flasher.emitter", "device.flipper-flasher.emitter.2"]
		self.assertEqual(domes, sorted(domes, key=lambda key: placements[key]["x"]))
		for key in domes:
			self.assertEqual("validated", placements[key]["provenance"]["status"], key)
			self.assertIn(curator.OWNER_SOURCE, placements[key]["provenance"]["source_refs"], key)

	def test_the_ramp_sign_names_its_two_lamps(self) -> None:
		left, right = (self.lamps[address] for address in (66, 67))
		self.assertEqual(("Supercharger", "Red Line Mania"), (left["label"], right["label"]))
		self.assertLess(left["spatial"]["placements"][0]["x"], right["spatial"]["placements"][0]["x"])
		for lamp in (left, right):
			self.assertIn("photographs.getaway.owners", lamp["spatial"]["placements"][0]["provenance"]["source_refs"])

	def test_the_stop_light_is_one_fixture_and_the_drawing_checks_no_single_bulb(self) -> None:
		import curate_getaway as curator

		seed = curator.callout_seed()
		for address in (73, 74, 75):
			placement = self.lamps[address]["spatial"]["placements"][0]
			self.assertEqual(curator.STOP_LIGHT_POSITION, (placement["x"], placement["y"]), address)
			self.assertNotIn(placement["id"], seed["checks"])
			self.assertIn(placement["id"], seed["excluded_checks"])
			self.assertIn("projected", self.lamps[address]["physical"]["notes"])
		self.assertLess(curator.stop_light_offset(seed), 0.05)
		projections = curator.build_spatial_report(self.definition)["projections"]
		self.assertEqual({73, 74, 75}, {item["address"] for item in projections if item["group"] == "pinmame.output.lamp"})
		# A housing drawn somewhere else is refused.
		seed["fixtures"]["stop-light"]["pixel"][0] -= 600
		self.assertGreater(curator.stop_light_offset(seed), seed["limit"])

	def test_drawing_callouts_decide_the_checked_placements(self) -> None:
		import curate_getaway as curator
		import drawing_callouts

		seed = curator.callout_seed()
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition), seed["limit"])
		self.assertEqual([], [key for key, decision in decisions["placements"].items() if not decision["agrees"]])
		for page in decisions["pages"].values():
			self.assertLess(page["control_loo_max"], 0.03)
		self.assertFalse(set(seed["checks"]) & set(seed["measurements"]))
		self.assertFalse(set(seed["checks"]) & set(seed["excluded_checks"]))
		placements = drawing_callouts.placements_of(self.definition)
		for placement_id in seed["measurements"]:
			self.assertEqual(placements[placement_id], drawing_callouts.measured(seed, placement_id))
			self.assertTrue(curator.within_controls(seed, placement_id, placements[placement_id]), placement_id)
		self.assertFalse(curator.within_controls(seed, "switch.matrix-81.sensor", (1.02, 0.5)))
		# A misplaced lamp is refused, so the check could have failed.
		moved = {**placements, "lamp.matrix-71.emitter": (0.6, 0.3)}
		self.assertFalse(drawing_callouts.evaluate(seed, moved, seed["limit"])["placements"]["lamp.matrix-71.emitter"]["agrees"])

	def test_a_placement_without_its_callout_is_only_observed(self) -> None:
		import curate_getaway as curator

		seed = curator.callout_seed()
		self.assertEqual(90, len(seed["checks"]))
		placed = {p["id"] for d in curator.build()["inputs"] + curator.build()["outputs"] for p in (d.get("spatial") or {}).get("placements") or []}
		self.assertTrue(curator.UNLABELLED_PLACEMENTS <= placed)
		self.assertFalse(curator.UNLABELLED_PLACEMENTS & {*seed["checks"], *seed["excluded_checks"], *seed["measurements"]})
		for placement_id in ("lamp.matrix-71.emitter", "switch.matrix-26.sensor"):
			fewer = json.loads(json.dumps(seed))
			del fewer["checks"][placement_id]
			with unittest.mock.patch.object(curator, "callout_seed", return_value=fewer):
				definition = curator.build()
			statuses = {
				p["id"]: p["provenance"]["status"]
				for d in definition["inputs"] + definition["outputs"] for p in (d.get("spatial") or {}).get("placements") or []
			}
			self.assertEqual("observed", statuses[placement_id])

	def test_retained_drawings_photographs_and_scan_match_their_hashes(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("retained review artifacts are not configured")
		import curate_getaway as curator
		import drawing_callouts
		from build_external_evidence_manifest import check_manifest, sha256_file

		seed = curator.callout_seed()
		self.assertGreater(drawing_callouts.verify_retained(seed, ROOT, None, Path(root)), 3)
		image = seed["playfield_scan"]["image"]
		self.assertEqual(image["sha256"], sha256_file(Path(root) / image["path"]))
		folder = Path(root) / "getaway"
		self.assertEqual(curator.UNDERSIDE_MANIFEST_SHA256, check_manifest(folder / "pinside-underside-8353865", "gw_l5"))
		self.assertEqual(curator.GALLERY_MANIFEST_SHA256, check_manifest(folder / "pinside-gallery", "gw_l5"))
		self.assertEqual(curator.OWNER_MANIFEST_SHA256, check_manifest(folder / "owner-photographs-2026-12-24", "gw_l5"))
		self.assertEqual(curator.MARKET_MANIFEST_SHA256, check_manifest(folder / "market-photographs-2026-12-25", "gw_l5"))
		for photograph in seed["trough_photographs"]["photographs"].values():
			self.assertTrue((Path(root) / photograph["path"]).is_file(), photograph["path"])

	def test_upper_left_flipper_is_confirmed_unfitted_by_three_independent_sources(self) -> None:
		for address in (111, 112, 113, 114, 115, 116):
			self.assertEqual("used", self.switches[address]["availability"], address)
		for address in (117, 118):
			self.assertEqual("unused", self.switches[address]["availability"], address)
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"], address)
		description = self.switches[117]["physical"]["notes"]
		self.assertIn("NOT USED", description)
		self.assertIn("Black/Blue(NU)", description)
		self.assertIn("A-15205-L", description)

	def test_the_full_wpc_fliptronic_output_space_is_enumerated_with_honest_kinds(self) -> None:
		expected_solenoids = set(range(1, 29)) | {33, 34, 35, 36, 45, 46, 47, 48} | {29, 30, 31, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50}
		self.assertEqual(expected_solenoids, set(self.solenoids))
		self.assertEqual(MATRIX_ADDRESSES, set(self.lamps))
		self.assertEqual(set(range(0, 5)), set(self.gi))
		for address in range(17, 25):
			self.assertEqual("flasher", self.solenoids[address]["kind"], address)
		self.assertEqual("motor", self.solenoids[27]["kind"])
		for address in (25, 26, 28):
			self.assertEqual("coil", self.solenoids[address]["kind"], address)
		for address in (29, 30, 31, 32, 37, 38, 39, 40, 41, 42, 43, 44, 49, 50):
			self.assertEqual("virtual", self.solenoids[address]["kind"], address)
			self.assertEqual("virtual", self.solenoids[address]["spatial"]["reason"], address)

	def test_flipper_coil_solenoids_match_the_switch_fitment(self) -> None:
		for address in (33, 34, 45, 46, 47, 48):
			self.assertEqual("used", self.solenoids[address]["availability"], address)
			self.assertEqual("coil", self.solenoids[address]["kind"], address)
		for address in (35, 36):
			self.assertEqual("unused", self.solenoids[address]["availability"], address)
			self.assertEqual("unused", self.solenoids[address]["spatial"]["reason"], address)

	def test_driver_guessed_slingshot_solenoid_labels_are_corrected_by_the_manual(self) -> None:
		left = self.solenoids[5]
		right = self.solenoids[6]
		self.assertEqual("Left Slingshot", left["label"])
		self.assertEqual("Right Slingshot", right["label"])
		self.assertIn("sRSling", left["physical"]["notes"])
		self.assertIn("guessed", left["physical"]["notes"])

	def test_solenoid_27_is_backbox_and_solenoid_7_is_cabinet(self) -> None:
		mars_lamp = self.solenoids[27]
		self.assertEqual("Revolving Lamp", mars_lamp["label"])
		self.assertEqual("not_applicable", mars_lamp["spatial"]["status"])
		self.assertEqual("cabinet_or_service", mars_lamp["spatial"]["reason"])
		self.assertIn("Mars Lamp", mars_lamp["physical"]["notes"])
		knocker = self.solenoids[7]
		self.assertEqual("not_applicable", knocker["spatial"]["status"])
		self.assertEqual("cabinet_or_service", knocker["spatial"]["reason"])

	def test_gi_playfield_strings_have_their_proved_sockets_and_backbox_strings_are_cabinet(self) -> None:
		expected = {
			0: {
				"jet-left", "jet-right", "left-guide", "left-lane-inner", "left-lane-rear", "rear-right-1",
				"right-edge-rear", "right-ramp-rear", "right-sling-lower",
			},
			1: {"left-lane-front", "left-lane-middle", "left-orbit", "right-guide", "right-ramp-front", "right-sling-upper"},
		}
		for address in (0, 1):
			prefix = f"gi.string-{address + 1}.emitter."
			self.assertEqual(
				{prefix + name for name in expected[address]},
				{placement["id"] for placement in self.gi[address]["spatial"]["placements"]},
			)
			self.assertNotIn("quantity", self.gi[address]["physical"])
			self.assertEqual(["playfield.gi"], self.gi[address]["roles"], address)
		for address in (2, 3, 4):
			self.assertEqual("not_applicable", self.gi[address]["spatial"]["status"], address)
			self.assertEqual("cabinet_or_service", self.gi[address]["spatial"]["reason"], address)
			self.assertEqual(["cabinet.insert-panel"], self.gi[address]["roles"], address)

	def test_gi_strings_follow_the_filmed_light_show(self) -> None:
		import curate_getaway as curator
		import gi_video

		seed = curator.gi_video_seed()

		def strings(changed: dict[str, object]) -> dict[str, int | None]:
			return {name: item["string"] for name, item in gi_video.decide(changed).items()}

		decided = strings(seed)
		# The sign comes from the ROM: string 2 goes dark first, and string 1 an eighth of a second later.
		def first_dark(crossings: dict[str, list[list[float]]]) -> dict[str, float]:
			return {name: next(time for time, lit in items if not lit) for name, items in crossings.items()}

		rom = first_dark(seed["rom"]["crossings"])
		delay = rom["string_1"] - rom["string_2"]
		self.assertAlmostEqual(0.125, delay, places=3)
		for clip_id in ("machine-1", "machine-3", "machine-4"):
			found = first_dark(seed["clips"][clip_id]["measured"]["crossings"])
			self.assertAlmostEqual(delay, found["string_1"] - found["string_2"], delta=0.04, msg=clip_id)
		# Only recordings that read the traced sockets as their wires show take part.
		used = {clip_id for clip_id, clip in seed["clips"].items() if gi_video.reads_traced_sockets(seed, clip)}
		self.assertEqual({"machine-1", "machine-2", "machine-4"}, used)
		self.assertEqual({"right-guide": 2, "left-lane-middle": 2, "right-ramp-front": 2, "right-sling-lower": 1}, {
			name: socket["traced"] for name, socket in seed["sockets"].items() if "traced" in socket
		})
		self.assertEqual(2, decided["right-ramp-front"])
		self.assertEqual(
			{"left-sling-lower", "rear-left-back", "rear-left-front", "rear-left-inner", "rear-left-middle", "rear-right-edge"},
			{name for name, socket in seed["sockets"].items() if "varies" in socket},
		)
		for name, socket in seed["sockets"].items():
			if "varies" in socket:
				self.assertIsNone(decided[name], name)
		# With the two strings exchanged every recording contradicts the wires, so nothing is decided.
		swapped = json.loads(json.dumps(seed))
		for clip in swapped["clips"].values():
			for reading in clip["measured"]["readings"].values():
				reading["string_1_share"] = 1 - reading["string_1_share"]
		self.assertEqual({None}, set(strings(swapped).values()))
		# One machine alone, or two that disagree, decide nothing.
		alone = json.loads(json.dumps(seed))
		del alone["clips"]["machine-4"]["measured"]["readings"]["left-orbit"]
		self.assertIsNone(strings(alone)["left-orbit"])
		split = json.loads(json.dumps(seed))
		split["clips"]["machine-4"]["measured"]["readings"]["left-orbit"]["string_1_share"] = 0.95
		self.assertIsNone(strings(split)["left-orbit"])

	def test_lamp_quantities_and_the_stop_light_are_explicit(self) -> None:
		doubled = {16, 18, 35, 63, 64, 65}
		for address in doubled:
			self.assertEqual(2, self.lamps[address]["physical"]["quantity"], address)
			self.assertEqual(2, len(self.lamps[address]["spatial"]["placements"]), address)
		for address in sorted(MATRIX_ADDRESSES - doubled - {68}):
			self.assertEqual(1, self.lamps[address]["physical"]["quantity"], address)
			self.assertEqual(1, len(self.lamps[address]["spatial"]["placements"]), address)
		self.assertEqual("not_applicable", self.lamps[68]["spatial"]["status"])
		self.assertEqual("cabinet_or_service", self.lamps[68]["spatial"]["reason"])
		# The three lenses of the traffic light stand one above the other.
		for address in (73, 74, 75):
			placement = self.lamps[address]["spatial"]["placements"][0]
			self.assertEqual(0.797884, placement["x"], address)
			self.assertAlmostEqual(0.3017, placement["y"], delta=0.0002, msg=str(address))
			self.assertEqual("validated", placement["provenance"]["status"], address)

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
				self.assertEqual("validated", placement["provenance"]["status"], placement["id"])
		report = load_json(SPATIAL_REPORT_PATH)
		self.assertEqual(located, report["placement_count"])
		self.assertEqual("partial", report["status"])

	def test_geometric_ordering_regression_assertions(self) -> None:
		switch_pos = _positions(self.switches)
		lamp_pos = _positions(self.lamps)
		# Freeway loops: left is left of right on both switches and lamps.
		self.assertLess(switch_pos[15][0], switch_pos[17][0])
		self.assertLess(switch_pos[16][0], switch_pos[18][0])
		# Outlanes are outboard of return lanes on both sides.
		self.assertLess(switch_pos[25][0], switch_pos[26][0])
		self.assertGreater(switch_pos[28][0], switch_pos[27][0])
		# Right bank targets ascend bottom(44) -> middle(45) -> top(46) in y (top has smaller y).
		self.assertGreater(switch_pos[44][1], switch_pos[45][1])
		self.assertGreater(switch_pos[45][1], switch_pos[46][1])
		# Left bank targets: same ascending pattern for 86/87/88.
		self.assertGreater(switch_pos[86][1], switch_pos[87][1])
		self.assertGreater(switch_pos[87][1], switch_pos[88][1])
		# Lock ladder: top (74) has the smallest y, bottom (76) the largest.
		self.assertLess(switch_pos[74][1], switch_pos[75][1])
		self.assertLess(switch_pos[75][1], switch_pos[76][1])
		# Left slingshot switch is left of right slingshot switch.
		self.assertLess(switch_pos[31][0], switch_pos[32][0])
		# Lamp side check: Left Return Lane (62) is left of Right Return Lane (61).
		self.assertLess(lamp_pos[62][0], lamp_pos[61][0])

	def test_mechanism_inventory_covers_every_used_coil_or_motor(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"mechanism.supercharger-loop", "mechanism.supercharger-diverter", "mechanism.ramp-lift",
				"mechanism.ball-lock", "mechanism.kickback", "mechanism.trough", "mechanism.shooter-lane",
				"mechanism.slingshots", "mechanism.jet-bumpers", "mechanism.eject-hole",
				"mechanism.gear-shifter", "mechanism.lower-flippers", "mechanism.upper-right-flipper",
			},
			set(mechanisms),
		)
		device_ids = {device["id"] for device in list(self.definition["inputs"]) + list(self.definition["outputs"])}
		for mechanism in self.definition["mechanisms"]:
			self.assertTrue(mechanism["behavior"].strip(), mechanism["id"])
			self.assertEqual("validated", mechanism["provenance"]["status"], mechanism["id"])
			for reference in list(mechanism["actuators"]) + list(mechanism["sensors"]):
				self.assertIn(reference, device_ids, reference)
		diverter = mechanisms["mechanism.supercharger-diverter"]
		self.assertIn("84 ENTER LEFT RAMP and 85 OPTO MADE LOOP", diverter["behavior"])
		self.assertLessEqual(set(SWITCH_EDGES_SOURCES.values()), set(diverter["provenance"]["source_refs"]))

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
		self.assertIn("vpx-script.gw-v1.2", sources)
		self.assertTrue(sources["vpx-script.gw-v1.2"]["known_working"])
		self.assertEqual(
			"4f91dbf71bf134b1113939a517900c27d87fa1a142109e79ad64306a40aeb78e",
			sources["vpx-script.gw-v1.2"]["sha256"],
		)
		self.assertEqual(
			"22e7257316dcb3c414f62a0543f6a68063e8f50524ad9559f1ff98bd38184efc",
			sources["vpx-table.gw-v1.2"]["sha256"],
		)
		runtime = {source["id"]: source for source in self.definition["sources"] if source["kind"] == "runtime_scenario"}
		self.assertEqual(set(SWITCH_EDGES_SOURCES.values()) | {FLIPPER_ENABLE_SOURCE, "runtime.getaway.gw-l5.multiball-gi"}, set(runtime))
		for game, source_id in SWITCH_EDGES_SOURCES.items():
			self.assertEqual(f"internal:evidence/runtime/wpc-fliptronic/getaway-{game}-switch-edges.json", runtime[source_id]["uri"])
		self.assertEqual(
			"internal:evidence/runtime/wpc-fliptronic/getaway-gw_l5-flipper-enable-31.json",
			runtime[FLIPPER_ENABLE_SOURCE]["uri"],
		)
		for source in self.definition["sources"]:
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


class GetawayRuntimeEvidenceTests(unittest.TestCase):
	"""The compact runtime summaries are tied to their scenarios here and to the raw runs when retained."""

	def _common(self, evidence: dict[str, object], game: str, scenario: Path) -> dict[str, object]:
		import hashlib

		self.assertNotIn("game", load_json(scenario))
		self.assertEqual(game, evidence["runtime"]["game"])
		self.assertEqual([game], evidence["driver_ids"])
		self.assertEqual(["williams.the-getaway-high-speed-ii.1992"], evidence["machine_ids"])
		self.assertEqual(PINNED_LIBRARY_SHA256, evidence["runtime"]["emulator"]["sha256"])
		(raw,) = evidence["runtime"]["raw_runs"]
		self.assertEqual(hashlib.sha256(scenario.read_bytes()).hexdigest(), raw["scenario_sha256"])
		self.assertEqual(raw["sha256"], evidence["source"]["sha256"])
		self.assertEqual(scenario.relative_to(ROOT).as_posix(), raw["scenario_path"])
		return raw

	def test_switch_edges_name_84_enter_left_ramp_and_85_opto_made_loop_on_both_roms(self) -> None:
		edge_frames: dict[str, list[str]] = {}
		rom_hashes = set()
		for game in SWITCH_EDGES_SOURCES:
			with self.subTest(game=game):
				evidence = load_json(RUNTIME_DIR / f"getaway-{game}-switch-edges.json")
				raw = self._common(evidence, game, EDGES_SCENARIO)
				rom_hashes.add(evidence["runtime"]["rom_archive_sha256"])
				observations = evidence["runtime"]["observations"]["named_action_observations"]
				self.assertEqual(EDGE_SEQUENCE, [item["input_address"] for item in observations])
				snapshots = evidence["runtime"]["observations"]["diagnostic_snapshots"]
				self.assertEqual(16, len(snapshots))
				self.assertEqual(GAME_IDENTIFICATION[game], snapshots[0]["interpreted_text"])
				self.assertEqual("SWITCH EDGES / T.1", snapshots[1]["interpreted_text"])
				by_level: dict[tuple[int, int], set[str]] = {}
				for snapshot, item in zip(snapshots[2:], observations, strict=True):
					address = item["input_address"]
					state = 1 if item["host_stimulus_switch_addresses"] else 0
					self.assertEqual([], item["observed_switch_addresses"])
					self.assertEqual([], item["transitioned_solenoid_addresses"])
					self.assertIn(f"public {address} (", snapshot["label"])
					self.assertIn(f"was set to {state}", snapshot["label"])
					top = ROM_NAMES[address] if state else "SWITCH EDGES"
					self.assertTrue(snapshot["interpreted_text"].startswith(f"{top} / T.1 LAST SW {address} / "), snapshot["label"])
					if state:
						self.assertIn(f"names it {ROM_NAMES[address]}", item["label"])
					by_level.setdefault((address, state), set()).add(snapshot["pixel_sha256"])
				for key, hashes in by_level.items():
					# A repeated level draws the identical frame; a menu left blinking would not.
					self.assertEqual(1, len(hashes), key)
				for address in ROM_NAMES:
					self.assertTrue(by_level[(address, 1)].isdisjoint(by_level[(address, 0)]), address)
				edge_frames[game] = [snapshot["pixel_sha256"] for snapshot in snapshots[1:]]
				self._check_retained_edges(game, raw, snapshots, evidence["source"]["attribution"])
		self.assertEqual(2, len(rom_hashes))
		# L-5 and L-1 draw identical T.1 pages for every edge.
		self.assertEqual(edge_frames["gw_l5"], edge_frames["gw_l1"])

	def test_public_31_follows_the_roms_flipper_enable(self) -> None:
		evidence = load_json(RUNTIME_DIR / "getaway-gw_l5-flipper-enable-31.json")
		raw = self._common(evidence, "gw_l5", PLAY_SCENARIO)
		observations = evidence["runtime"]["observations"]
		actions = observations["named_action_observations"]
		self.assertEqual([112, 112, 14, 112, 112], [item["input_address"] for item in actions])
		attract, ball_one, tilt, tilted, ball_two = actions
		for item in (attract, tilted):
			self.assertEqual([], item["transitioned_solenoid_addresses"])
			self.assertEqual("no_matching_transition", item["result"])
			self.assertNotIn(31, item["active_solenoid_addresses"])
		for item in (ball_one, ball_two):
			self.assertLessEqual({45, 46}, set(item["transitioned_solenoid_addresses"]))
			self.assertIn(31, item["active_solenoid_addresses"])
			self.assertIn(46, item["active_solenoid_addresses"])
		self.assertEqual([25, 26, 28, 31], tilt["transitioned_solenoid_addresses"])
		self.assertEqual([], tilt["active_solenoid_addresses"])
		sequence = observations["ordered_solenoid_on_sequence"]
		# Every flipper pulse comes after 31 has risen.
		self.assertLess(sequence.index(31), sequence.index(45))
		self.assertEqual(2, sequence.count(31))
		self.assertEqual(2, sequence.count(45))
		self._check_retained_play(raw, observations, evidence["source"]["attribution"])

	def _retained(self, raw: dict[str, object], game: str, attribution: str) -> dict[str, object] | None:
		import hashlib

		import build_external_evidence_manifest as manifest

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			return None
		path = Path(root) / raw["retained_from"][len("external:pinmame-review-artifacts/"):]
		self.assertEqual(raw["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
		digest = manifest.check_manifest(path.parent, game)
		# The digest on disk must be the one the summary cites, so a resealed directory cannot pass.
		self.assertIn(f"{game}/manifest.json SHA-256 {digest}", attribution)
		run = load_json(path)
		self.assertIsNone(run["failure"])
		self.assertEqual(game, run["game"])
		self.assertEqual(PINNED_LIBRARY_SHA256, run["library_sha256"])
		self.assertEqual(raw["scenario_sha256"], run["scenario"]["sha256"])
		return run

	def _check_retained_edges(self, game: str, raw: dict[str, object], snapshots: list[dict[str, object]], attribution: str) -> None:
		run = self._retained(raw, game, attribution)
		if run is None:
			return
		raw_frames = []
		for snap in run["snapshots"]:
			if snap["label"] in {"Enter 2 (game identification)", "Enter 5 (start T.1)"} or " -> " in snap["label"]:
				raw_frames.append((snap["displays"][0]["pixel_sha256"], snap["displays"][0]["nonzero_pixels"]))
			if " -> " not in snap["label"]:
				continue
			address, state = (int(part.split()[0]) for part in snap["label"].split(" -> "))
			levels = {w["number"]: w["state"] for w in snap["watched_switches"]}
			self.assertEqual({45: 0, 81: 0, 84: 0, 85: 0} | {address: state}, {a: levels[a] for a in (45, 81, 84, 85)}, snap["label"])
		# Every summary snapshot is the raw frame of the step it names, in order.
		self.assertEqual(raw_frames, [(item["pixel_sha256"], item["nonzero_pixels"]) for item in snapshots])

	def _check_retained_play(self, raw: dict[str, object], observations: dict[str, object], attribution: str) -> None:
		run = self._retained(raw, "gw_l5", attribution)
		if run is None:
			return
		events = [e for e in run["events"] if e["event"] == "solenoid"]
		self.assertEqual(observations["ordered_solenoid_on_sequence"], [e["number"] for e in events if e["state"]])
		transitions = [(e["time_s"], e["state"]) for e in events if e["number"] == 31]
		self.assertEqual([(46.641, 1), (57.125, 0), (63.188, 1)], transitions)
		# The ROM fires the flipper windings only while public 31 is high.
		for event in events:
			if event["number"] in {45, 46} and event["state"]:
				self.assertTrue(46.641 < event["time_s"] < 57.125 or event["time_s"] > 63.188, event)
		snaps = {snap["label"]: snap for snap in run["snapshots"]}
		for item in observations["diagnostic_snapshots"]:
			self.assertIn(item["pixel_sha256"], {display["pixel_sha256"] for snap in run["snapshots"] for display in snap["displays"]})
		self.assertNotIn(31, snaps["right flipper button in attract mode (held)"]["active_solenoids"])
		self.assertNotIn(31, snaps["right flipper button after the tilt (held)"]["active_solenoids"])


def _positions(devices: dict[int, dict[str, object]]) -> dict[int, tuple[float, float]]:
	result: dict[int, tuple[float, float]] = {}
	for address, device in devices.items():
		spatial = device.get("spatial")
		if spatial is None or spatial["status"] == "not_applicable":
			continue
		placement = spatial["placements"][0]
		result[address] = (placement["x"], placement["y"])
	return result


class GetawayCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_the_seed_is_byte_identical(self) -> None:
		import curate_getaway as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		first = canonical_bytes(curator.build())
		second = canonical_bytes(curator.build())
		self.assertEqual(first, second)
		self.assertEqual(first, DEFINITION_PATH.read_bytes())
		self.assertEqual(first, SEED_PATH.read_bytes())

	def test_curator_check_mode_passes_twice_on_the_committed_tree(self) -> None:
		import curate_getaway as curator

		curator.check(ROOT)
		curator.check(ROOT)

	def test_curator_requires_an_explicit_mode(self) -> None:
		with self.assertRaises(SystemExit):
			_run_curator_without_mode()

	def test_curator_check_mode_refuses_drift(self) -> None:
		import curate_getaway as curator

		original = DEFINITION_PATH.read_bytes()
		try:
			DEFINITION_PATH.write_bytes(original.replace(b"The Getaway", b"The Getawoy", 1))
			with self.assertRaises(RuntimeError):
				curator.check(ROOT)
		finally:
			DEFINITION_PATH.write_bytes(original)
		curator.check(ROOT)

	def test_curator_check_mode_refuses_a_drifted_knowledge_note(self) -> None:
		import curate_getaway as curator

		original = KNOWLEDGE_PATH.read_bytes()
		self.assertEqual(original, curator.KNOWLEDGE_SEED_PATH.read_bytes())
		try:
			KNOWLEDGE_PATH.write_bytes(original + b"\n")
			with self.assertRaisesRegex(RuntimeError, "knowledge note"):
				curator.check(ROOT)
		finally:
			KNOWLEDGE_PATH.write_bytes(original)

	def test_spatial_report_is_regenerated_from_the_definition(self) -> None:
		import curate_getaway as curator

		from pinmame_game_defs.jsonio import canonical_bytes

		report = curator.build_spatial_report(curator.build())
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())


@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX evidence root is not configured")
class GetawayRetainedEvidenceTests(unittest.TestCase):
	def test_retained_extraction_matches_its_pinned_manifest_identity(self) -> None:
		import curate_getaway as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		manifest = curator.verify_extraction_manifest(source_root)
		self.assertEqual(curator.EXTRACTION_FILE_COUNT, len(manifest["files"]))

	def test_domes_ramp_and_stop_light_sit_where_the_retained_table_has_them(self) -> None:
		import curate_getaway as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		items = source_root / curator.EXTRACTION_RELATIVE_PATH / "gameitems"
		table = load_json(items.parent / "gamedata.json")
		self.assertEqual((0, 0), (table["left"], table["top"]))
		width, height = table["right"], table["bottom"]
		placements = {
			p["id"]: (p["x"], p["y"])
			for d in curator.build()["inputs"] + curator.build()["outputs"] for p in (d.get("spatial") or {}).get("placements") or []
		}
		for placement_id, name in {
			"device.supercharger-flasher.emitter": "dome118",
			"device.left-ramp-flasher.emitter.3": "dome121",
			"device.flipper-flasher.emitter.2": "dome123",
		}.items():
			# These meshes hold world coordinates: x = -1000 * mesh x, y = -1000 * mesh z.
			rows = [line.split() for line in (items / f"Primitive.{name}.obj").read_text(encoding="utf-8").splitlines() if line.startswith("v ")]
			spans = [sorted((-1000 * min(values), -1000 * max(values))) for values in ([float(row[axis]) for row in rows] for axis in (1, 3))]
			for span, axis in zip(spans, "xy"):
				for value, exported in zip(span, curator.WORLD_BOUNDS["objects"][name][axis]):
					self.assertAlmostEqual(value, exported, delta=0.01, msg=name)
			centre = [sum(curator.WORLD_BOUNDS["objects"][name][axis]) / 2 for axis in "xy"]
			self.assertEqual((round(centre[0] / width, 6), round(centre[1] / height, 6)), placements[placement_id], name)
		points = load_json(items / "Ramp.RampaMovil.json")["Ramp"]["drag_points"]
		centre = [sum(point[axis] for point in points) / len(points) for axis in "xy"]
		for placement_id in ("switch.matrix-54.sensor", "device.up-ramp.effect", "device.down-ramp.effect"):
			self.assertEqual((round(centre[0] / width, 6), round(centre[1] / height, 6)), placements[placement_id], placement_id)
		for address in (73, 74, 75):
			lens = load_json(items / f"Primitive.dome{address - 72}.json")["Primitive"]["position"]
			for value, placed in zip((lens["x"] / width, lens["y"] / height), placements[f"lamp.matrix-{address}.emitter"]):
				self.assertAlmostEqual(value, placed, delta=0.0002)

	def test_retained_table_and_script_hashes_match_the_definition(self) -> None:
		import curate_getaway as curator

		source_root = curator.configured_vpx_sources_root(required=True)
		assert source_root is not None
		table = source_root / "williams/the-getaway-high-speed-ii-1992/source/Getaway, The - High Speed II v1.2.vpx"
		script = source_root / "williams/the-getaway-high-speed-ii-1992/extracted-vpxtool/script.vbs"
		self.assertEqual(curator.TABLE_SHA256, curator._file_sha256(table))
		self.assertEqual(curator.SCRIPT_SHA256, curator._file_sha256(script))

	def test_dome_bounds_come_from_the_retained_world_export(self) -> None:
		import curate_getaway as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("retained review-artifact root is not configured")
		export = Path(root) / curator.WORLD_BOUNDS["retained"].split("/", 1)[1]
		self.assertEqual(curator.WORLD_BOUNDS["export_sha256"], curator._file_sha256(export))
		vertices: list[tuple[float, float]] = []
		bounds: dict[str, list[tuple[float, float]]] = {}
		name = ""
		with export.open(encoding="utf-8", errors="replace") as stream:
			for line in stream:
				if line.startswith("o "):
					name = line[2:].strip()
				elif line.startswith("v "):
					vertices.append(tuple(float(value) for value in line.split()[1:3]))
				elif line.startswith("f ") and name in curator.WORLD_BOUNDS["objects"]:
					bounds.setdefault(name, []).extend(vertices[int(item.split("/")[0]) - 1] for item in line.split()[1:])
		self.assertEqual(set(curator.WORLD_BOUNDS["objects"]), set(bounds))
		for name, points in bounds.items():
			for axis, values in zip("xy", zip(*points)):
				self.assertEqual(curator.WORLD_BOUNDS["objects"][name][axis], [min(values), max(values)], name)

	def test_each_flash_hole_is_a_wide_hole_on_the_retained_scan(self) -> None:
		import curate_getaway as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root or importlib.util.find_spec("PIL") is None:
			self.skipTest("the retained playfield scan or Pillow is not available")
		from PIL import Image

		scan = curator.callout_seed()["playfield_scan"]
		path = Path(root) / scan["image"]["path"]
		self.assertEqual(scan["image"]["sha256"], curator._file_sha256(path))
		with Image.open(path) as image:
			grey = image.convert("L")

		def hole(pixel: list[float]) -> tuple[float, float, int, int] | None:
			"""Centre, width and height of the dark hole around a pixel, or None when the pixel is not in one."""
			start = (round(pixel[0]), round(pixel[1]))
			seen: set[tuple[int, int]] = set()
			pending = [start]
			while pending:
				x, y = pending.pop()
				if (x, y) in seen or max(abs(x - start[0]), abs(y - start[1])) > 60 or grey.getpixel((x, y)) > 60:
					continue
				seen.add((x, y))
				pending += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
			if not seen:
				return None
			xs, ys = zip(*seen)
			return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, max(xs) - min(xs) + 1, max(ys) - min(ys) + 1

		def is_flash_hole(pixel: list[float]) -> bool:
			found = hole(pixel)
			return found is not None and max(abs(found[0] - pixel[0]), abs(found[1] - pixel[1])) <= 1 and (
				max(abs(size - scan["flash_hole_width"]) for size in found[2:]) <= 4
			)

		for placement_id, item in scan["flash_holes"].items():
			self.assertTrue(is_flash_hole(item["pixel"]), placement_id)
		# The nine placements stand in nine different holes of the scan.
		self.assertEqual(9, len({hole(item["pixel"]) for item in scan["flash_holes"].values()}))
		# The G.I. hole and the screw hole beside flasher 19's socket are refused.
		for pixel in scan["other_holes"].values():
			self.assertIsNotNone(hole(pixel["pixel"]))
			self.assertFalse(is_flash_hole(pixel["pixel"]))

	def test_gi_sockets_are_small_holes_of_the_scan_and_their_readings_repeat(self) -> None:
		import curate_getaway as curator
		import gi_video

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("retained evidence not configured")
		seed = curator.gi_video_seed()
		folder = Path(root) / "getaway/gameplay-video-2026-12-24"
		self.assertEqual(curator.VIDEO_MANIFEST_SHA256, curator._file_sha256(folder / "manifest.json"))
		for item in load_json(folder / "manifest.json")["files"]:
			self.assertEqual(item["sha256"], curator._file_sha256(folder / item["path"]), item["path"])
		self.assertEqual(seed["rom"]["run"]["sha256"], curator._file_sha256(Path(root) / seed["rom"]["run"]["path"]))
		self.assertEqual(seed["rom"]["scenario_sha256"], curator._file_sha256(folder / "rom/scenario.json"))
		events = [event for event in load_json(folder / "rom/run.json")["events"] if event["event"] == "gi"]
		for number, name in ((0, "string_1"), (1, "string_2")):
			full = [
				[round(event["time_s"], 3), event["state"] // 8] for event in events
				if event["number"] == number and event["state"] in (0, 8) and event["time_s"] > 79
			]
			self.assertEqual(seed["rom"]["crossings"][name], full[:12])
		if importlib.util.find_spec("PIL") is not None:
			from PIL import Image

			scan = curator.callout_seed()["playfield_scan"]
			with Image.open(Path(root) / scan["image"]["path"]) as image:
				grey = image.convert("L")
			for name, socket in seed["sockets"].items():
				x, y = socket["xy"][0] * scan["image"]["width"], socket["xy"][1] * scan["image"]["height"]
				offsets = ((0, 0), (15, 0), (-15, 0), (0, 15), (0, -15))
				dark = [grey.getpixel((round(x + dx), round(y + dy))) <= 60 for dx, dy in offsets]
				self.assertGreaterEqual(sum(dark), 4, name)
		if importlib.util.find_spec("numpy") is not None:
			for clip_id, clip in seed["clips"].items():
				self.assertEqual(clip["measured"], gi_video.measure(seed, clip, Path(root) / clip["frames"]["path"]), clip_id)

	def test_manual_transcription_matches_its_pinned_hash(self) -> None:
		import curate_getaway as curator

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("review-artifacts root is not configured")
		transcription = Path(root) / "getaway" / "manual-transcription.md"
		self.assertEqual(curator.MANUAL_TRANSCRIPTION_SHA256, curator._file_sha256(transcription))


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

DEFINITION_PATH = ROOT / "machines" / "partial" / "bally" / "elvira-and-the-party-monsters-1989.json"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "elvira-and-the-party-monsters-1989.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / "elvira-and-the-party-monsters-1989.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / "elvira-and-the-party-monsters-1989.md"
CATALOG_PATH = ROOT / "catalog" / "pinmame.json"

DRIVER_IDS = {"eatpm_l4", "eatpm_l1", "eatpm_l2", "eatpm_f1", "eatpm_4u", "eatpm_4g", "eatpm_3g", "eatpm_p7"}
OPEN_PLACEMENTS = {"lamp.matrix-57.emitter", "lamp.matrix-58.emitter", "lamp.matrix-59.emitter", "device.moon-wolfman-flashers.emitter.2"}
UNUSED_MATRIX = {10, 14, 24, 38, 39, 40, 59, 60, 61, 62, 63, 64}


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def first_x(device: dict) -> float:
	return device["spatial"]["placements"][0]["x"]


class ElviraTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
		cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
		cls.solenoids = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}

	def test_identity_and_honest_partial_coverage(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.elvira-and-the-party-monsters.1989", 782, "Grlxp-MVKBW"), (machine["id"], machine["ipdb_id"], machine["opdb_id"]))
		self.assertEqual({"width": 952.0, "height": 1974.0, "units": "vpx"}, machine["playfield"])
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertFalse(AUTHOR_READY_PATH.exists())
		self.assertEqual({"platform": "pinmame.system-11", "hardware_generation": "0x100", "inversion_applied_by_emulator": True}, self.definition["controller"])

	def test_curator_output_and_seed_are_byte_identical(self) -> None:
		import curate_elvira
		from pinmame_game_defs.jsonio import canonical_bytes

		expected = canonical_bytes(curate_elvira.build())
		self.assertEqual(expected, DEFINITION_PATH.read_bytes())
		self.assertEqual(expected, SEED_PATH.read_bytes())

	def test_driver_family_matches_the_catalog_clone_tree(self) -> None:
		self.assertEqual(DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		catalog = load_json(CATALOG_PATH)
		owners = {driver["id"]: driver["machine_id"] for driver in catalog["drivers"] if driver["id"].startswith("eatpm_")}
		self.assertEqual(DRIVER_IDS, set(owners))
		self.assertEqual({"bally.elvira-and-the-party-monsters.1989"}, set(owners.values()))
		compatibility = {driver["id"]: driver["physical_compatibility"] for driver in self.definition["drivers"]}
		self.assertEqual({"eatpm_3g", "eatpm_p7"}, {driver for driver, value in compatibility.items() if value == "compatible"})

	def test_every_controller_address_is_enumerated_once(self) -> None:
		self.assertEqual(set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)), set(self.switches))
		self.assertEqual({0}, set(self.dips))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))
		ids = [item["id"] for item in self.definition["inputs"] + self.definition["outputs"]]
		self.assertEqual(len(ids), len(set(ids)))

	def test_switch_matrix_dispositions_follow_the_manual(self) -> None:
		unused = {address for address, item in self.switches.items() if item["availability"] == "unused" and address <= 64}
		self.assertEqual(UNUSED_MATRIX, unused)
		self.assertEqual("A/C Relay Select", self.switches[2]["label"])
		self.assertEqual(["internal.ac-relay-feedback"], self.switches[2]["roles"])
		self.assertEqual(("Right Flipper", "Left Flipper"), (self.switches[57]["label"], self.switches[58]["label"]))
		# 41-43 on the drop-target opto board; 2, 57 and 58 on the Backbox Interconnect Board's 4N25s.
		for address in (2, 41, 42, 43, 57, 58):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"], address)
		self.assertIn("U3, labelled RT L.C.", self.switches[57]["physical"]["notes"])
		self.assertIn("U2, labelled LT L.C.", self.switches[58]["physical"]["notes"])
		# PinMAME rewrites 57/58 from its flipper switch column; consumers must drive public 82/84.
		for address in (57, 58):
			self.assertIn("public 82 (right button", self.switches[address]["physical"]["notes"])
			self.assertIn("84 (left button", self.switches[address]["physical"]["notes"])
		# FLIP_SWNO(58,57): 82 (CORE_SWLRFLIPBUTBIT) is copied into 57 and 84 into 58; nothing else is read.
		self.assertEqual({82, 84}, {address for address in range(81, 89) if self.switches[address]["availability"] == "used"})
		self.assertIn("matrix switch 57", self.switches[82]["physical"]["notes"])
		self.assertIn("matrix switch 58", self.switches[84]["physical"]["notes"])
		pairs = {(item["source"], item["destination"]) for item in self.definition["relationships"]}
		self.assertIn(("switch.flipper-column-82", "switch.matrix-57"), pairs)
		self.assertIn(("switch.flipper-column-84", "switch.matrix-58"), pairs)
		self.assertEqual({"Lock 1", "Lock 2", "Lock 3"}, {self.switches[address]["label"] for address in (49, 50, 51)})

	def test_ac_mux_bank_pairs_share_driver_transistors(self) -> None:
		for address in range(1, 9):
			self.assertEqual(
				self.solenoids[address]["wiring"]["driver_transistor"],
				self.solenoids[address + 24]["wiring"]["driver_transistor"],
				address,
			)
		self.assertEqual({"flasher"}, {self.solenoids[address]["kind"] for address in range(25, 33)})
		self.assertEqual("unused", self.solenoids[4]["availability"])
		self.assertEqual("A/C Select Relay", self.solenoids[12]["label"])
		self.assertEqual(("gi", "gi"), (self.solenoids[10]["kind"], self.solenoids[11]["kind"]))
		self.assertEqual("cabinet_or_service", self.solenoids[10]["spatial"]["reason"])
		self.assertEqual(29, len(self.solenoids[11]["spatial"]["placements"]))
		self.assertEqual(29, self.solenoids[11]["physical"]["quantity"])

	def test_special_solenoids_keep_the_printed_special_order(self) -> None:
		expected = {
			17: "Left Thumper Bumper", 18: "Left Slingshot Kicker", 19: "Right Thumper Bumper",
			20: "Right Slingshot Kicker", 21: "Bottom Thumper Bumper", 22: "Flip Up Reset",
		}
		self.assertEqual(expected, {address: self.solenoids[address]["label"] for address in expected})
		for address in expected:
			aliases = {alias["namespace"]: alias["value"] for alias in self.solenoids[address]["aliases"]}
			self.assertEqual(f"Special #{address - 16}", aliases["manual.special-solenoid"])

	def test_pinned_s11_permutation_maps_handlers_back_to_printed_order(self) -> None:
		checkout = os.environ.get("PINMAME_SOURCE_ROOT")
		source = Path(checkout) / "src" / "wpc" / "s11.c" if checkout else None
		if source is None or not source.is_file():
			self.skipTest("pinned PinMAME checkout is not available")
		text = source.read_text(encoding="utf-8", errors="replace")
		ss_sol_no = [int(value) for value in re.search(r"ssSolNo\[2\]\[6\]\s*=\s*\{\{([0-9,\s]+)\}", text).group(1).split(",")]
		handlers = {f"pia{pia}{line.lower()}2_w": int(index) for pia, line, index in re.findall(r"WRITE_HANDLER\(pia(\d)(c[ab])2_w\)\s*\{\s*setSSSol\(data,\s*(\d)\);", text)}
		labels: dict[int, int] = {}
		for pia, body in re.findall(r"PIA (\d) \([0-9a-f]+\)\s*\*/(.*?)\}", text, re.S):
			for line, number in re.findall(r"C([AB])2\s+(?:\(I\)\s+)?[A-F]\s+SST?(\d)", body):
				key = f"pia{pia}c{line.lower()}2_w"
				if key in handlers:
					labels[handlers[key]] = int(number)
		self.assertEqual(set(range(6)), set(labels))
		self.assertEqual({17 + ss_sol_no[index]: number for index, number in labels.items()}, {17 + n: n + 1 for n in range(6)})

	def test_flipper_outputs_are_synthetic_and_upper_flippers_absent(self) -> None:
		for address in (45, 46, 47, 48):
			self.assertEqual(("virtual", "used"), (self.solenoids[address]["kind"], self.solenoids[address]["availability"]))
		for address in range(33, 45):
			self.assertEqual("unused", self.solenoids[address]["availability"], address)
		# core.vbs defines sLRFlipper = 46 and sLLFlipper = 48, so the script binding lives on the hold addresses.
		self.assertIn("sLRFlipper = 46", self.solenoids[46]["physical"]["notes"])
		self.assertIn("sLLFlipper = 48", self.solenoids[48]["physical"]["notes"])
		self.assertNotIn("SolCallback", self.solenoids[45]["physical"]["notes"])

	def test_sided_devices_sit_on_their_named_side(self) -> None:
		self.assertLess(first_x(self.solenoids[18]), first_x(self.solenoids[20]))
		self.assertLess(first_x(self.solenoids[17]), first_x(self.solenoids[19]))
		self.assertLess(first_x(self.switches[33]), first_x(self.switches[34]))
		self.assertLess(first_x(self.switches[17]), first_x(self.switches[20]))
		self.assertLess(first_x(self.lamps[29]), first_x(self.lamps[30]))
		self.assertLess(first_x(self.lamps[31]), first_x(self.lamps[32]))
		self.assertLess(first_x(self.lamps[14]), first_x(self.lamps[15]))
		# Lamp Location Diagram: skull eye 18 above and right of 17, matching the bulb covers.
		self.assertLess(first_x(self.lamps[17]), first_x(self.lamps[18]))
		self.assertLess(self.lamps[18]["spatial"]["placements"][0]["y"], self.lamps[17]["spatial"]["placements"][0]["y"])
		elvira = [first_x(self.lamps[address]) for address in range(1, 7)]
		self.assertEqual(sorted(elvira), elvira)

	def test_slingshot_and_back_panel_lamps(self) -> None:
		for address, side in ((11, "Left"), (20, "Right")):
			self.assertEqual(f"{side} Slingshot", self.lamps[address]["label"])
			xs = [item["x"] for item in self.lamps[address]["spatial"]["placements"]]
			self.assertEqual(2, len(xs))
			self.assertTrue(all((x < 0.5) == (side == "Left") for x in xs))
		row = [self.lamps[address]["spatial"]["placements"][0] for address in (57, 58, 59)]
		self.assertEqual({0.04}, {item["y"] for item in row})
		self.assertEqual(sorted(item["x"] for item in row), [item["x"] for item in row])
		for address in range(60, 65):
			self.assertEqual("cabinet_or_service", self.lamps[address]["spatial"]["reason"], address)

	def test_the_open_placements_are_named(self) -> None:
		found = {
			item["id"] for device in self.definition["inputs"] + self.definition["outputs"]
			for item in (device.get("spatial") or {}).get("placements", []) if item["provenance"]["status"] != "validated"
		}
		self.assertEqual(OPEN_PLACEMENTS, found)
		report = load_json(ROOT / "reports/spatial/bally/elvira-and-the-party-monsters-1989.json")
		self.assertEqual(sorted(OPEN_PLACEMENTS), report["unvalidated_placements"])
		self.assertEqual(2, len(report["blockers"]))

	def test_placements_are_normalized(self) -> None:
		for item in self.definition["inputs"] + self.definition["outputs"]:
			spatial = item.get("spatial")
			if spatial and spatial["status"] != "not_applicable":
				for placement in spatial["placements"]:
					self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
					self.assertEqual(placement["x"], round(placement["x"], 6))

	def test_nothing_is_conflicted_any_more(self) -> None:
		self.assertEqual([], self.definition["conflicts"])
		for collection in ("inputs", "outputs", "mechanisms"):
			self.assertEqual({"validated"}, {item["provenance"]["status"] for item in self.definition[collection]}, collection)

	def test_flip_up_switch_roles_follow_the_rom(self) -> None:
		evidence = load_json(ROOT / "evidence/runtime/system-11/elvira-l4-flip-up-targets.json")
		source = self.sources["runtime.elvira.l4-flip-up-targets"]
		self.assertEqual(source["sha256"], hashlib.sha256((ROOT / source["uri"].removeprefix("internal:")).read_bytes()).hexdigest())
		self.assertEqual("eatpm_l4", evidence["runtime"]["game"])
		self.assertIn("lights lamp 14", self.switches[55]["physical"]["notes"])
		self.assertIn("lights lamp 15", self.switches[56]["physical"]["notes"])
		self.assertIn("It only scores", self.switches[53]["physical"]["notes"])

	def test_flasher_bulb_counts(self) -> None:
		self.assertEqual((2, 1), (self.solenoids[15]["physical"]["quantity"], len(self.solenoids[15]["spatial"]["placements"])))
		self.assertEqual((2, 2), (self.solenoids[16]["physical"]["quantity"], len(self.solenoids[16]["spatial"]["placements"])))

	def test_the_register_places_what_the_definition_says(self) -> None:
		import curate_elvira as curator

		published = {
			item["id"]: (item["x"], item["y"], item["provenance"]["status"]) for device in self.definition["inputs"] + self.definition["outputs"]
			for item in (device.get("spatial") or {}).get("placements", [])
		}
		places = curator.register_places()
		self.assertEqual(59, len(places))
		for name, item in places.items():
			self.assertEqual((item["x"], item["y"], item["status"]), published[name], name)
		result = curator.register_result()
		self.assertLessEqual(max(check["offset"] for item in result["positions"].values() for check in item["checks"]), 0.008)
		self.assertTrue(all(item["enclosed"] for item in result["positions"].values()))
		self.assertLess(max(item["photograph_apart"] for item in result["drawn"].values()), 0.012)

	def test_the_register_refuses_unsupported_claims(self) -> None:
		import elvira_register as register

		seed, photos = register.load(), register.load(register.CAMERAS)
		moved = copy.deepcopy(seed)
		entry = moved["positions"]["device.organ-flasher.emitter"]["checks"][0]
		moved["pages"][entry["page"]]["reads"][entry["read"]]["pixel"][0] += 60
		with self.assertRaises(ValueError):
			register.measure(moved, photos)
		moved = copy.deepcopy(seed)
		moved["pages"]["switch-drawing"]["reads"]["wire-52"]["pixel"][0] += 60
		with self.assertRaisesRegex(ValueError, "from the drawing|do not enclose"):
			register.measure(moved, photos)
		turned = copy.deepcopy(photos)
		turned["single"]["sk"]["reads"]["panel-bulb"][0] += 60
		with self.assertRaisesRegex(ValueError, "the two machines put it"):
			register.measure(seed, turned)

	def test_raised_parts_hold_with_other_lenses(self) -> None:
		import curate_elvira as curator
		import elvira_register as register

		moved = register.stability(register.load(), register.load(register.CAMERAS), curator.register_result())
		panel = moved.pop(register.PANEL_BULB)
		self.assertEqual(curator.CAMERA_STABILITY, {"raised": max(moved.values()), "panel": panel})

	def test_special_solenoid_relationships_pair_same_named_devices(self) -> None:
		pairs = {(item["source"], item["destination"]) for item in self.definition["relationships"] if item["id"].startswith("relationship.special-solenoid-")}
		self.assertEqual(
			{
				("switch.matrix-35", "device.left-thumper-bumper"), ("switch.matrix-33", "device.left-slingshot-kicker"),
				("switch.matrix-36", "device.right-thumper-bumper"), ("switch.matrix-34", "device.right-slingshot-kicker"),
				("switch.matrix-37", "device.bottom-thumper-bumper"),
			},
			pairs,
		)

	def test_excerpts_are_reviewed_manual_transcriptions(self) -> None:
		excerpts = self.sources["manual.bally.elvira-and-the-party-monsters.1989"]["excerpts"]
		self.assertEqual(11, len(excerpts))
		excerpts = excerpts + self.sources["photo.elvira.boards-and-machines"]["excerpts"]
		for excerpt in excerpts:
			self.assertEqual(("manual", True), (excerpt["method"], excerpt["reviewed"]))
			self.assertTrue((ROOT / excerpt["path"]).is_file())

	def test_knowledge_note_names_the_open_questions(self) -> None:
		text = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		for phrase in ("S11_MUXSW2", "Dead Head", "Barbeque", "flip-up", "FACTORY SETTING"):
			self.assertIn(phrase, text)

	def _root(self, name: str) -> Path:
		value = os.environ.get(name)
		if not value:
			self.skipTest(f"{name} is not set")
		return Path(value)

	def test_retained_extraction_matches_its_manifest(self) -> None:
		import curate_elvira

		curate_elvira.verify_extraction_manifest(self._root("PINMAME_VPX_SOURCES_ROOT"))

	def test_retained_table_and_script_hashes(self) -> None:
		import curate_elvira

		root = self._root("PINMAME_VPX_SOURCES_ROOT") / "bally" / "elvira-and-the-party-monsters-1989"
		table = root / "Elvira and the Party Monsters (Bally 1989) nude.vpx"
		self.assertEqual(curate_elvira.TABLE_SHA256, hashlib.sha256(table.read_bytes()).hexdigest())
		script = root / "extracted-vpxtool" / "script.vbs"
		self.assertEqual(curate_elvira.SCRIPT_SHA256, hashlib.sha256(script.read_bytes()).hexdigest())

	def test_retained_manual_hash(self) -> None:
		import curate_elvira

		manual = self._root("PINMAME_MANUALS_ROOT") / "by-machine" / "bally.elvira-and-the-party-monsters.1989" / "Elvira_and_the_Partymonsters_OCR_searchable.pdf"
		self.assertEqual(curate_elvira.MANUAL_SHA256, hashlib.sha256(manual.read_bytes()).hexdigest())


	def test_retained_photographs_match_the_reads(self) -> None:
		import curate_elvira as curator
		import elvira_register as register
		from bally_board_register import verify_images

		folder = self._root("PINMAME_REVIEW_ARTIFACTS_ROOT") / "elvira-and-the-party-monsters-1989" / curator.PHOTO_DIRECTORY
		manifest = folder / "manifest.json"
		self.assertEqual(curator.PHOTO_MANIFEST_SHA256, hashlib.sha256(manifest.read_bytes()).hexdigest())
		for entry in load_json(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((folder / entry["path"]).read_bytes()).hexdigest(), entry["path"])
		roots = {root: self._root(variable) for root, variable in register.ROOT_VARIABLES.items()}
		seed, photos = register.load(), register.load(register.CAMERAS)
		verify_images(seed, roots)
		verify_images({"pages": {**photos["photos"], **photos["single"], "loose-panel": seed["loose_panel"]}}, roots)

	def test_runtime_evidence_rebuilds_from_the_retained_runs(self) -> None:
		import elvira_runtime_evidence as runtime
		from pinmame_game_defs.jsonio import canonical_bytes

		self.assertEqual(canonical_bytes(runtime.build(self._root("PINMAME_REVIEW_ARTIFACTS_ROOT"))), runtime.OUT.read_bytes())

	def test_committed_runtime_evidence_is_consistent(self) -> None:
		import elvira_runtime_evidence as runtime

		document = load_json(runtime.OUT)
		runtime.validate_compact(document)
		run = next(iter(runtime.EXPECTED))
		rows = document["runtime"]["observations"]["runs"][run]
		self.assertIn('"solenoid_22_pulses":1', rows["note"])
		rows["note"] = rows["note"].replace('"solenoid_22_pulses":1', '"solenoid_22_pulses":0', 1)
		with self.assertRaisesRegex(ValueError, "compact steps differ"):
			runtime.validate_compact(document)


if __name__ == "__main__":
	unittest.main()

"""Fail-closed tests for the Stern Shrek (2008) definition.

The load-bearing assertions are the ones that survive every schema check but would not survive a
wrong derivation: the public-address contract the ROM's own service tests prove (pinned frame by
frame), the matrix polarity rule, the manual-derived mini-playfield LED letters, the lamp addresses
the manual prints NOT USED that the ROM still drives, the probes that settle the castle guard's
latch gate, and the checks behind every measured place.
"""

from __future__ import annotations

import contextlib
import copy
import functools
import hashlib
import io
import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import shrek_reflectors as reflectors  # noqa: E402
import shrek_register as register  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "stern" / "shrek-2008.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "shrek-2008.md"
RUNTIME_ROOT = ROOT / "evidence" / "runtime" / "sam"
EXCERPT_ROOT = ROOT / "evidence" / "excerpts" / "stern.shrek.2008"
MACHINE_ID = "stern.shrek.2008"
CALLOUTS = ROOT / "tools" / "seeds" / "stern" / "shrek-2008-callouts.json"
SPATIAL_SEED = ROOT / "tools" / "seeds" / "stern" / "shrek-2008-spatial.json"
FRAME_READINGS = ROOT / "tools" / "seeds" / "stern" / "shrek-2008-frame-readings.json"
AUDIT = ROOT / "reports" / "spatial" / "stern" / "shrek-2008.json"
CALLOUT_SOURCE = "review.shrek-drawing-callouts-2026-11-27"
MANUAL_SOURCE = "manual.stern-shrek.2008-service"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
DRIVERS = ["shr_141", "shr_130"]

USED_MATRIX_SWITCHES = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 64}
OPTO_SWITCHES = {9, 21, 22, 44, 45, 46, 47, 52, 53, 54, 55}
USED_LAMPS = set(range(1, 59)) | set(range(61, 71))
# Printed NOT USED, and driven by the ROM outside its lamp test all the same.
LIVE_UNFITTED_LAMPS = {59, 60, 75, 76}
UNUSED_LAMPS = {71, 72, 73, 74, 77, 78, 79, 80}
LED_LAMPS = {81, 82, 83, 84, 89, 90, 91, 92, 97, 98, 99, 100, 105, 106, 107, 108, 114, 121, 122, 123, 124, 125}
LED_NAMES = {
	"CHARM": {"C": 84, "H": 83, "A": 82, "R": 81, "M": 97},
	"MAN": {"M": 98, "A": 99, "N": 100},
	"FIONA": {"F": 125, "I": 124, "O": 123, "N": 122, "A": 121},
	"SHREK": {"S": 114, "H": 89, "R": 90, "E": 91, "K": 92},
}
PUSS = {"P": 108, "U": 107, "S (first)": 106, "S (second)": 105}
# The coil test's selector order before it wraps; 20 (Donkey motor), 22 (no driver) and 24 (optional) are skipped.
COIL_SELECTOR = [*range(1, 20), 21, 23, *range(25, 33)]


# Shrek's own wording that happens to equal another catalog driver id once case is folded: the
# PINBALL letter lamps and scoop insert, the Donkey mini-pinball, the Magic Mirror, the Rally the
# Villains and Dragon Multiball inserts, the latch-gate probes' ball strikes, the manufacturer's name, the parts list's "standard force"
# and Lite-Force switches, and the manual prose the excerpts quote verbatim. The Shrek manual also
# prints callouts carried over from another Stern game's pages (the G.I. drawing's Peter, Brian and
# Stewie spots on PDF page 123, the P-49 "Brian Beer Can Assembly" reference on PDF page 75); the
# excerpts quote them as printed and say so. Each exact context is stripped, never the word, and each
# must still occur, so the allowance cannot outlive the text it was written for. All of it is case-folded.
ALLOWED_CONTEXTS = {
	"pinball": ("mini-pinball", "lamp.9-pinball-p", "lamp.10-pinball-i", "lamp.11-pinball-n", "lamp.12-pinball-b", "lamp.13-pinball-a",
	            "lamp.14-pinball-l-first", "lamp.15-pinball-l-second", "lamp.30-pinball-scoop", 'pinball p"', 'pinball i"', 'pinball n"', 'pinball b"',
	            'pinball a"', "pinball l (first)", "pinball l (second)", "pinball (scoop)", "pinball [scoop]", '\\"pinball\\"', "/ pinball /",
	            "swamp, pinball, multiball", "donkey pinball", "stern pinball", "internet pinball database", "shrek pinball service",
	            "(pinball, lamp 30)", "| 30 | pinball |", "dr. pinball", "this pinball game", "retrieve the pinball", "ejected pinball",
	            "pinball (steel)", "shrek® pinball", "a pinball must be in the ball trough", 'alignment)", "pinball"', "spi pinball games", "pinside.com/pinball/", '"insert pinball"'),
	"magic": ("magic mirror", "magic-mirror", "(magic) mirror"),
	"rally": ("rally the villains", "rally the villians", "rally the vil-lians", "rally-the-villains", "`rally the vil-`"),
	"dragon": ("dragon multiball", "dragon multi-ball", "dragon-multiball", "`dragon multi-`"),
	"force": ("standard force", "lite-force", "std. force"),
	"break": ("for a break-down of parts",),
	"escape": ("exit or escape",),
	"strike": ("35 opens, strike ", "hit after strike "),
	"brian": ("brian beer can assembly", "light reflector brian spotlight"),
	"beer can": ("brian beer can assembly",),
	"peter": ("left ramp @ peter spot",),
	"stewie": ("on stewie mini-pinball spots",),
}
# Tokens of the S.A.M. machine whose curator served as a template, beyond its catalog ids.
TEMPLATE_TOKENS = ("Family Guy", "family-guy", "Stewie", "Evil Monkey", "Beer Can", "Beercan", "Drunken Clam", "Griffin",
                   "BRIAN", "CHRIS", "PETER", "LOIS", "8371478a7640", "fg_")


def other_machine_leaks(catalog: dict, blobs: list[tuple[str, str]]) -> tuple[list[str], set[str]]:
	"""Find another machine's catalog id, driver id or template token in any case; return the leaks and the contexts used."""
	foreign = {record["id"] for record in catalog["machines"] if record.get("id") and record["id"] != MACHINE_ID}
	foreign |= {driver["id"] for driver in catalog["drivers"] if driver.get("machine_id") and driver["machine_id"] != MACHINE_ID}
	# Length floor 5, because short driver ids are ordinary English.
	needles = tuple(sorted({needle.casefold() for needle in foreign if len(needle) >= 5} | {token.casefold() for token in TEMPLATE_TOKENS}))
	leaks, used = [], set()
	for name, blob in blobs:
		found, contexts = leaks_in(blob.casefold(), needles)
		leaks += [f"{name} carries '{needle}' from another machine" for needle in found]
		used |= contexts
	return leaks, used


@functools.lru_cache(maxsize=None)
def leaks_in(folded: str, needles: tuple[str, ...]) -> tuple[tuple[str, ...], frozenset[str]]:
	"""The needles that one text carries outside their contexts, and the contexts used; a text that stays the same is read once."""
	found, used = [], set()
	for needle in needles:
		if needle not in folded:
			continue
		stripped = folded
		for context in ALLOWED_CONTEXTS.get(needle, ()):
			if context in stripped:
				used.add(context)
				stripped = stripped.replace(context, "")
		edge = "" if needle.endswith("_") else r"(?![a-z0-9_])"
		if re.search(r"(?<![a-z0-9_])" + re.escape(needle) + edge, stripped):
			found.append(needle)
	return tuple(found), frozenset(used)


def load_json(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def by_binding(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class ShrekDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.knowledge = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		cls.catalog = load_json(ROOT / "catalog" / "pinmame.json")
		cls.inputs = by_binding(cls.definition, "inputs", "pinmame.input.switch")
		cls.solenoids = by_binding(cls.definition, "outputs", "pinmame.output.solenoid")
		cls.lamps = by_binding(cls.definition, "outputs", "pinmame.output.lamp")

	def test_identity_coverage_and_regeneration(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual((MACHINE_ID, 5301, 2008, "G5LW9-ML371"), (machine["id"], machine["ipdb_id"], machine["year"], machine["opdb_id"]))
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertEqual(set(), {name for name, status in self.definition["coverage"]["dimensions"].items() if status != "validated"})
		self.assertFalse((ROOT / "machines" / "partial" / "stern" / "shrek-2008.json").exists())
		self.assertEqual({"platform": "pinmame.sam", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual([("display.dmd", "dmd", 128, 32)], [(display["id"], display["kind"], display["width"], display["height"]) for display in self.definition["displays"]])
		import curate_shrek

		measured = register.measure()
		self.assertEqual(self.definition, json.loads(json.dumps(curate_shrek.build(measured))))
		self.assertEqual(self.knowledge, curate_shrek.knowledge_text(self.definition))
		self.assertEqual(load_json(AUDIT), json.loads(json.dumps(curate_shrek.audit(self.definition, measured))))
		# No record built from the earlier catalog revision survives.
		self.assertNotIn("8371478a7640", json.dumps(self.definition))

	def test_curator_refuses_a_configured_root_without_its_inputs(self) -> None:
		import tempfile

		import curate_shrek

		with tempfile.TemporaryDirectory() as directory:
			for variable, message in (("PINMAME_MANUALS_ROOT", "retained manual"), ("PINMAME_VPX_SOURCES_ROOT", "Shrek \\(Stern 2008\\).vpx is missing")):
				environment = {name: "" for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")}
				environment[variable] = directory
				with mock.patch.dict(os.environ, environment), mock.patch.object(curate_shrek.register, "verify_external"), self.assertRaisesRegex(SystemExit, message):
					curate_shrek.verify_external()
			environment = {name: "" for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")}
			environment["PINMAME_REVIEW_ARTIFACTS_ROOT"] = directory
			with mock.patch.dict(os.environ, environment), mock.patch.object(curate_shrek.drawing_callouts, "verify_retained"), mock.patch.object(curate_shrek.register, "verify_external"), self.assertRaisesRegex(SystemExit, "retained IPDB copy"):
				curate_shrek.verify_external()
		configured = [name for name in ("PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_VPX_SOURCES_ROOT") if os.environ.get(name)]
		expected = {"PINMAME_REVIEW_ARTIFACTS_ROOT": "IPDB page and photographs", "PINMAME_MANUALS_ROOT": "manual", "PINMAME_VPX_SOURCES_ROOT": "table, script, extraction and coordinates"}
		self.assertEqual([expected[name] for name in configured], curate_shrek.verify_external())
		if not os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
			return
		# A coordinate the retained extraction no longer reproduces is refused.
		from pinmame_game_defs import spatial

		original = spatial.extract_spatial_candidates

		def moved(*args):
			register = original(*args)
			item = next(item for item in register["objects"] if f"{item['type']}.{item['name']}" == "Primitive.f23p")
			item["x"] = round(item["x"] + 0.01, 6)
			return register

		with mock.patch.object(spatial, "extract_spatial_candidates", moved), self.assertRaisesRegex(SystemExit, "do not reproduce"):
			curate_shrek.verify_external()

	def test_driver_family_is_exhaustive_and_firmware_only(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({driver["id"] for driver in self.catalog["drivers"] if driver.get("machine_id") == MACHINE_ID}, set(drivers))
		self.assertEqual(set(DRIVERS), set(drivers))
		self.assertEqual({"shr_141"}, {driver_id for driver_id, driver in drivers.items() if "clone_of" not in driver})
		self.assertEqual("shr_141", drivers["shr_130"]["clone_of"])
		for driver in drivers.values():
			self.assertEqual("identical", driver["physical_compatibility"])
			self.assertIn("their test frames match pixel for pixel except the power-up version screens", driver["variant_notes"])
			self.assertIn("single steps differ", driver["variant_notes"])
		self.assertIn("different dump", drivers["shr_141"]["variant_notes"])
		self.assertIn("no fast-flip address", drivers["shr_130"]["variant_notes"])
		catalog_machine = next(record for record in self.catalog["machines"] if record["id"] == MACHINE_ID)
		self.assertEqual(self.definition["coverage"]["missing"], catalog_machine["missing"])

	def test_input_spaces_and_used_set(self) -> None:
		self.assertEqual(set(range(1, 65)) | set(range(65, 73)) | set(range(81, 89)) | set(range(-7, 1)), set(self.inputs))
		self.assertEqual(set(range(1, 9)), set(by_binding(self.definition, "inputs", "pinmame.input.dip")))
		self.assertEqual(USED_MATRIX_SWITCHES, {number for number in range(1, 65) if self.inputs[number]["availability"] == "used"})
		self.assertEqual({"unused"}, {self.inputs[number]["availability"] for number in set(range(1, 65)) - USED_MATRIX_SWITCHES})
		for number in range(1, 65):
			self.assertFalse(self.inputs[number]["normally_closed"], number)
		self.assertEqual(OPTO_SWITCHES, {number for number in range(1, 65) if (self.inputs[number].get("physical") or {}).get("switch_type") == "opto"})
		self.assertEqual({18, 19, 20, 21, 55}, {number for number, device in self.inputs.items() if device.get("initial_active")})
		self.assertEqual({"ball.position"}, {role for number in (18, 19, 20, 21, 22) for role in self.inputs[number]["roles"]})
		self.assertEqual("Start button", self.inputs[16]["label"])
		self.assertEqual("Tournament Start", self.inputs[15]["label"])
		# Every fitted matrix switch quotes the name the ROM's switch test prints for it.
		import shrek_devices as dev

		for number in USED_MATRIX_SWITCHES:
			self.assertIn(f'the ROM\'s switch test prints "{dev.SWITCHES[number][6]}"', self.inputs[number]["physical"]["notes"], number)
		for number in set(range(1, 65)) - USED_MATRIX_SWITCHES:
			self.assertIn(f'"SWITCH #{number}"', self.inputs[number]["physical"]["notes"], number)

	def test_dedicated_switches_follow_the_manual_and_the_flipper_column(self) -> None:
		self.assertEqual("Left coin slot", self.inputs[65]["label"])
		self.assertEqual("Left flipper button", self.inputs[84]["label"])
		self.assertEqual("Left flipper end-of-stroke", self.inputs[83]["label"])
		self.assertEqual("Right flipper end-of-stroke", self.inputs[81]["label"])
		self.assertEqual("Upper left flipper button", self.inputs[88]["label"])
		self.assertEqual({81, 83}, {number for number, device in self.inputs.items() if device["normally_closed"]})
		self.assertEqual("optional", self.inputs[-6]["availability"])
		self.assertEqual("optional", self.inputs[-5]["availability"])
		self.assertEqual({"unused"}, {self.inputs[number]["availability"] for number in (70, 71, 72, 85, 86, 87, -4)})
		self.assertEqual(["flipper.upper.left.button"], self.inputs[88]["roles"])
		self.assertEqual({-3: "service.back", -2: "service.down", -1: "service.up", 0: "service.enter"}, {device: self.inputs[device]["roles"][0] for device in (-3, -2, -1, 0)})
		for number in (81, 82, 83, 84, 88, 65, -7):
			self.assertIn("LAST SW. D-", self.inputs[number]["physical"]["notes"], number)
		# The coin-door switches return to J2's grounds and the flipper switches to J3's (PDF pages 130-131), although the
		# dedicated-switch table prints one ground block for D-1 to D-16.
		import shrek_devices as dev
		grounds = {number + 1: self.inputs[device]["wiring"]["return_connection"] for number, device in enumerate(dev.DEDICATED_DEVICES)}
		self.assertEqual({"J2-P1/11"}, {grounds[number] for number in range(1, 9)})
		self.assertEqual({"J3-P10"}, {grounds[number] for number in range(9, 17)})
		self.assertEqual({"J13-P10"}, {grounds[number] for number in range(17, 25)})
		self.assertIn("Ground return: J3 pin 10", self.inputs[84]["physical"]["notes"])
		self.assertIn("`J2▼`", (ROOT / "evidence/excerpts/stern.shrek.2008/manual-switch-matrix.md").read_text(encoding="utf-8"))

	def test_solenoid_space_matches_the_coil_test(self) -> None:
		self.assertEqual(set(range(1, 34)) | set(range(51, 67)), set(self.solenoids))
		self.assertEqual({"used"}, {self.solenoids[number]["availability"] for number in range(1, 34) if number not in (22, 24)})
		self.assertEqual("unused", self.solenoids[22]["availability"])
		self.assertEqual("optional", self.solenoids[24]["availability"])
		self.assertEqual("motor", self.solenoids[20]["kind"])
		self.assertEqual({23, 25, 26, 27, 28, 29, 30, 31, 32}, {number for number in range(1, 33) if self.solenoids[number]["kind"] == "flasher"})
		self.assertEqual("virtual", self.solenoids[33]["kind"])
		self.assertNotIn("wiring", self.solenoids[33])
		self.assertEqual({"unused"}, {self.solenoids[number]["availability"] for number in range(51, 67)})
		self.assertEqual({"virtual"}, {self.solenoids[number]["kind"] for number in range(51, 67)})
		# Manual labels, with the pop bumpers paired to the switches the factory names.
		for coil, switch, label in ((9, 32, "Bottom pop bumper"), (10, 31, "Right pop bumper"), (11, 30, "Top pop bumper")):
			self.assertEqual(label, self.solenoids[coil]["label"])
			self.assertEqual(label, self.inputs[switch]["label"])
		self.assertEqual("Castle guard gate trip coil", self.solenoids[19]["label"])
		self.assertEqual(20, self.solenoids[19]["wiring"]["nominal_voltage_v"])
		self.assertEqual(50, self.solenoids[1]["wiring"]["nominal_voltage_v"])
		# The chart's control wire for Q3 and the ROM's coil-test text disagree only on a wire colour: both stay readable.
		self.assertEqual("BRN-ORG", self.solenoids[3]["wiring"]["control_wire"])
		self.assertIn("YEL-VIO BRN-BLK", self.solenoids[3]["physical"]["notes"])

	def test_lamp_space_unfitted_addresses_and_led_board(self) -> None:
		self.assertEqual(set(range(1, 129)), set(self.lamps))
		self.assertEqual(USED_LAMPS, {number for number in range(1, 81) if self.lamps[number]["availability"] == "used"})
		self.assertEqual(UNUSED_LAMPS | LIVE_UNFITTED_LAMPS, {number for number in range(1, 81) if self.lamps[number]["availability"] == "unused"})
		self.assertEqual({"used", "unused"}, {lamp["availability"] for lamp in self.lamps.values()})
		# Printed NOT USED but driven by the ROM outside its lamp test: no lamp is fitted, and the note says what the ROM does there.
		for number in LIVE_UNFITTED_LAMPS:
			lamp = self.lamps[number]
			self.assertEqual(("not_applicable", "unused"), (lamp["spatial"]["status"], lamp["spatial"]["reason"]), number)
			self.assertIn("Printed NOT USED", lamp["physical"]["notes"], number)
			self.assertIn("The ROM also publishes state here outside the test", lamp["physical"]["notes"], number)
		for number in UNUSED_LAMPS:
			self.assertIn("among the retained runs, no other (the gameplay and castle-guard probes, or the switch and coil sweeps) publishes any state here", self.lamps[number]["physical"]["notes"], number)
			self.assertIn("The address is unused on the manual's fitment evidence", self.lamps[number]["physical"]["notes"], number)
		for number in (59, 60):
			self.assertIn("the cell prints no bulb legend or part number", self.lamps[number]["physical"]["notes"], number)
		for number in (75, 76):
			self.assertIn("only a faint part number 165-5000-44-HF below it", self.lamps[number]["physical"]["notes"], number)
		self.assertEqual(LED_LAMPS, {number for number in range(81, 129) if self.lamps[number]["availability"] == "used"})
		self.assertEqual({"unused"}, {self.lamps[number]["availability"] for number in set(range(81, 129)) - LED_LAMPS})
		self.assertEqual("112-5024-08", self.lamps[61]["physical"]["part_number"])
		self.assertEqual(2, self.lamps[61]["physical"]["quantity"])
		self.assertEqual("165-5103-00", self.lamps[2]["physical"]["part_number"])
		# Lamp 22's label rests on the IPDB photographs as well as the manual.
		self.assertIn("ipdb.shrek.5301", self.lamps[22]["provenance"]["source_refs"])
		self.assertEqual("165-5002-00", self.lamps[3]["physical"]["part_number"])
		self.assertEqual("165-5000-44-HF", self.lamps[4]["physical"]["part_number"])
		# The column drive comes from an IC and the row transistor switches the ground return.
		for number in USED_LAMPS:
			wiring = self.lamps[number]["wiring"]
			self.assertEqual(wiring["driver_transistor"], wiring["return_component"], number)
			self.assertRegex(self.lamps[number]["physical"]["notes"], rf"Wiring: the 18 V DC column drive comes from IC-U\d+ and the row's ground return is switched by {wiring['driver_transistor']}\.", number)
		for name, letters in LED_NAMES.items():
			row = next(line for line in self.knowledge.splitlines() if line.startswith(f"| {name} |"))
			for letter, address in letters.items():
				self.assertIn(f"{name} letter {letter} ", self.lamps[address]["label"], (name, letter))
				self.assertIn(f"{letter} {address}", row)
		for letter, address in PUSS.items():
			self.assertIn(f"PUSS letter {letter} ", self.lamps[address]["label"], letter)
		self.assertIn("P 108, U 107, S 106, S 105", next(line for line in self.knowledge.splitlines() if line.startswith("| PUSS |")))
		gi = by_binding(self.definition, "outputs", "pinmame.output.gi")
		self.assertEqual({0}, set(gi))
		for circuit in ("F1", "F2", "F3", "F4"):
			self.assertIn(circuit, gi[0]["physical"]["notes"])
		self.assertIn("name an earlier S.A.M. game's characters", gi[0]["physical"]["notes"])
		self.assertIn("ten is the circuit's total", gi[0]["physical"]["notes"])

	def test_optional_ticket_outputs_are_physical_and_not_transported(self) -> None:
		tickets = by_binding(self.definition, "outputs", "physical.output.ticket")
		self.assertEqual({33, 34, 35}, set(tickets))
		for address, device in tickets.items():
			self.assertEqual("optional", device["availability"], address)
			self.assertEqual("not_applicable", device["spatial"]["status"], address)
			self.assertIn("manual.service-output", {alias["namespace"] for alias in device["aliases"]})
			self.assertEqual({MANUAL_SOURCE, "runtime.shrek.shr-130.coil-test-sweep", "runtime.shrek.shr-141.coil-test-sweep"}, set(device["provenance"]["source_refs"]))
		# The manual's Ticket Dispenser Test names all three: Aux 1 the dispenser's enable drive, Aux 2 the ticket meter and Aux 3 its switched ground.
		self.assertEqual({33: "control_signal", 34: "coil", 35: "control_signal"}, {address: device["kind"] for address, device in tickets.items()})
		for address, role in ((33, "Coil #33, Aux 1: Ticket Advance (Enable)"), (34, "Coil #34, Aux 2: Ticket Meter"), (35, "Coil #35, Aux 3: Switched Ground")):
			self.assertIn(role, tickets[address]["physical"]["notes"], address)
		self.assertIn("has no AUX 2 position, so no retained run selects it", tickets[34]["physical"]["notes"])
		# The sweeps only press Select at Aux 1 and Aux 3; what the auxiliary board does rests on the manual.
		for address in (33, 35):
			self.assertIn("press Select at that position and record no public solenoid change", tickets[address]["physical"]["notes"], address)
			self.assertIn("rests on the manual, not on a retained run", tickets[address]["physical"]["notes"], address)
			self.assertNotIn("fire it", tickets[address]["physical"]["notes"], address)
		# Harness colours follow the wiring diagram (PDF page 167); the schematic's labels stay in the notes.
		self.assertEqual({33: ("Q1", "J2-P3", "WHT"), 34: ("Q2", "J2-P4", "BRN"), 35: ("Q3", "J2-P7", "BLK-WHT")}, {address: (device["wiring"]["driver_transistor"], device["wiring"]["control_connection"], device["wiring"]["control_wire"]) for address, device in tickets.items()})
		optional = next(mechanism for mechanism in self.definition["mechanisms"] if mechanism["id"] == "mechanism.optional-devices")
		self.assertLessEqual({device["id"] for device in tickets.values()}, set(optional["actuators"]))
		self.assertIn("Coil #34, Aux 2: Ticket Meter", (ROOT / "evidence/excerpts/stern.shrek.2008/manual-assemblies.md").read_text(encoding="utf-8"))
		self.assertEqual({"Auxiliary (3X transistor) driver PCB 520-5068-01"}, {device["wiring"]["board"] for device in tickets.values()})
		# The public solenoid space is untouched: 33 stays the synthetic game-on state and 51-66 stay unused.
		self.assertEqual(1, sum(1 for item in self.definition["outputs"] if item["binding"] == {"group": "pinmame.output.solenoid", "device": 33}))

	def test_mechanisms_reference_declared_devices(self) -> None:
		ids = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"] + mechanism["sensors"]), ids, mechanism["id"])
			for position in mechanism.get("positions", []):
				self.assertLessEqual(set(position["sensors"]), ids, mechanism["id"])
		self.assertEqual(15, len(self.definition["mechanisms"]))
		mechanisms = {mechanism["id"]: mechanism for mechanism in self.definition["mechanisms"]}
		self.assertEqual({"validated"}, {mechanism["provenance"]["status"] for mechanism in mechanisms.values()})
		guard = mechanisms["mechanism.castle-guard-gate"]
		self.assertEqual(["device.19-castle-guard-gate-trip-coil"], guard["actuators"])
		self.assertEqual({"switch.35-castle-guard", "switch.33-left-ramp-made"}, set(guard["sensors"]))
		self.assertEqual({"position.down": ["switch.35-castle-guard"], "position.up": []}, {position["id"]: position["sensors"] for position in guard["positions"]})
		for fragment in ("pulses Q19 only while 35 reads open", "stops as soon as 35 reads closed", "the first, fourth and fifth time the ROM pulsed Q19 at once", "pulsed it only when the Puss In Boots target (switch 3) was hit",
		                 "on a Q19 pulse drop the flap and close 35"):
			self.assertIn(fragment, guard["behavior"])
		self.assertLessEqual({f"runtime.shrek.shr-{driver}.latch-gate-probe" for driver in ("130", "141")}, set(guard["provenance"]["source_refs"]))
		self.assertIn("2 Movable Captive Balls and 2 Stationary Captive Balls", " ".join(mechanism["behavior"] for mechanism in self.definition["mechanisms"]))
		baby = mechanisms["mechanism.baby-drop-targets"]
		self.assertEqual({44, 45, 46, 47}, {self.inputs_by_id(sensor) for sensor in baby["sensors"]})
		self.assertIn("switch 47 is BABY 1 (TOP), the rear target", baby["behavior"])
		self.assertNotIn("## What remains", self.knowledge)

	def inputs_by_id(self, identifier: str) -> int:
		return next(device["binding"]["device"] for device in self.definition["inputs"] if device["id"] == identifier)

	def test_script_defects_are_stated_not_copied(self) -> None:
		defects = self.knowledge.split("## Retained table defects (not machine facts)", 1)[1].split("\n## ", 1)[0]
		self.assertIn("rear pop-bumper object pulses switch 32", defects)
		table = next(source for source in self.definition["sources"] if source["id"] == "vpx.table.shrek-vpx-1-0")
		self.assertFalse(table["known_working"])
		# The factory bumper numbering wins over the table's binding: switch 30 and Q11 sit at the rear.
		seed = load_json(SPATIAL_SEED)["objects"]
		for switch, coil in ((30, 11), (31, 10), (32, 9)):
			self.assertEqual(self.placement(self.inputs[switch])[:2], self.placement(self.solenoids[coil])[:2], switch)
		self.assertLess(self.placement(self.inputs[30])[1], self.placement(self.inputs[32])[1])
		self.assertEqual(seed["Bumper.Bumper1"][:2], list(self.placement(self.inputs[30])[:2]))

	def placement(self, device: dict) -> tuple[float, float, str]:
		placement = device["spatial"]["placements"][0]
		return placement["x"], placement["y"], placement["id"]

	def test_excerpt_digests_and_known_rows(self) -> None:
		excerpts = [excerpt for source in self.definition["sources"] for excerpt in source.get("excerpts", [])]
		self.assertEqual({path.name for path in EXCERPT_ROOT.glob("*.md")}, {Path(excerpt["path"]).name for excerpt in excerpts})
		for excerpt in excerpts:
			path = ROOT / excerpt["path"]
			self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["id"])
			self.assertNotIn(b"\r", path.read_bytes(), path.name)
		manual = next(source for source in self.definition["sources"] if source["id"] == MANUAL_SOURCE)
		self.assertEqual("7674b1b3", manual["sha256"][:8])
		coil = (EXCERPT_ROOT / "manual-coil-chart.md").read_text(encoding="utf-8")
		self.assertIn("| 19 | CASTLE GUARD (LEFT RAMP GATE) | Q19 | BROWN | J7-P1 | 20v DC | VIO-ORG | J7-P4 | 32-1250 ↻ (515-6916-01-ND) |", coil)
		switches = (EXCERPT_ROOT / "manual-switch-matrix.md").read_text(encoding="utf-8")
		self.assertIn("| 35 | CASTLE GUARD | 180-5119-02 | above playfield |", switches)
		lamps = (EXCERPT_ROOT / "manual-lamp-matrix.md").read_text(encoding="utf-8")
		for number in (59, 60):
			self.assertIn(f"| {number} | NOT USED | — (printed blank) | — (printed blank) | — |", lamps)
		fast_flip = (EXCERPT_ROOT / "fast-flip-diagnostic.md").read_text(encoding="utf-8")
		self.assertIn("`0100080000000004 get33=1`", fast_flip)
		self.assertIn("holds **no** `solenoid` event for public 33", fast_flip)

	def test_spatial_placements_are_bounded_unique_and_complete(self) -> None:
		ids = [pl["id"] for group in ("inputs", "outputs") for item in self.definition[group] for pl in (item.get("spatial") or {}).get("placements", [])]
		self.assertEqual(len(ids), len(set(ids)))
		for group in ("inputs", "outputs"):
			for item in self.definition[group]:
				for pl in (item.get("spatial") or {}).get("placements", []):
					self.assertTrue(0 <= pl["x"] <= 1 and 0 <= pl["y"] <= 1, pl["id"])
					self.assertEqual("validated", pl["provenance"]["status"], pl["id"])
		# Every fitted device has a place or a controlled record that it has none on the playfield.
		for group in ("inputs", "outputs", "displays"):
			for item in self.definition[group]:
				self.assertIn("spatial", item, item["id"])
		# One lamp-matrix address, two bumper-cap LED modules.
		self.assertEqual(["placement.lamp-61-l61.emitter", "placement.lamp-61-l61a.emitter"], [pl["id"] for pl in self.lamps[61]["spatial"]["placements"]])
		# The backbox DMD is not a playfield device.
		(display,) = self.definition["displays"]
		self.assertEqual(("not_applicable", "cabinet_or_service"), (display["spatial"]["status"], display["spatial"]["reason"]))

	def test_pinmame_core_source_carries_the_old_mame_licence(self) -> None:
		# sam.c and core.c have no "// license:BSD-3-Clause" first line, so the pinned LICENSE keeps them under the old MAME licence.
		core = next(source for source in self.definition["sources"] if source["kind"] == "pinmame_core")
		self.assertEqual("LicenseRef-PinMAME-Old-MAME", core["license"])
		self.assertIn("carry no \"// license:BSD-3-Clause\" first line", core["locator"])

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained table extraction not configured")
	def test_spatial_seed_writer_never_reseals_the_table_extraction(self) -> None:
		import tempfile

		import build_external_evidence_manifest as manifest
		import shrek_spatial

		vpx_root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "stern/shrek-2008"
		with tempfile.TemporaryDirectory() as directory, mock.patch.object(manifest, "write_manifest", side_effect=AssertionError("the extraction was resealed")):
			seed_path = Path(directory) / "seed.json"
			seed_path.write_bytes(SPATIAL_SEED.read_bytes())
			with mock.patch.object(shrek_spatial, "SEED_PATH", seed_path):
				self.assertEqual(load_json(SPATIAL_SEED)["table_manifest_sha256"], shrek_spatial.write_seed(vpx_root))
				self.assertEqual(SPATIAL_SEED.read_bytes(), seed_path.read_bytes())
				# A first write from an incomplete or malformed register is refused before anything is sealed or written.
				def drop_spinner(register: dict) -> None:
					register["objects"] = [item for item in register["objects"] if item["name"] != "sw39"]

				def drop_spinner_x(register: dict) -> None:
					del next(item for item in register["objects"] if item["name"] == "sw39")["x"]

				def text_spinner_x(register: dict) -> None:
					next(item for item in register["objects"] if item["name"] == "sw39")["x"] = "0.85"

				def drop_source(register: dict) -> None:
					del register["source"]

				def drop_bound(register: dict) -> None:
					del register["bounds"]["right"]

				for mutate, error in ((drop_spinner, KeyError), (drop_spinner_x, KeyError), (text_spinner_x, ValueError), (drop_source, KeyError), (drop_bound, KeyError)):
					with self.subTest(mutate.__name__), tempfile.TemporaryDirectory() as other:
						(Path(other) / "analysis").mkdir()
						register = json.loads((vpx_root / "analysis/spatial-candidates.json").read_text(encoding="utf-8"))
						mutate(register)
						(Path(other) / "analysis/spatial-candidates.json").write_text(json.dumps(register), encoding="utf-8")
						seed_path.unlink(missing_ok=True)
						with self.assertRaises(error):
							shrek_spatial.write_seed(Path(other))
						self.assertEqual(["analysis"], sorted(path.name for path in Path(other).iterdir()))
						self.assertFalse(seed_path.exists())
				seed_path.write_bytes(SPATIAL_SEED.read_bytes())
				# A committed seed pinning another manifest is refused, and nothing is written.
				seed_path.write_bytes(SPATIAL_SEED.read_bytes().replace(load_json(SPATIAL_SEED)["table_manifest_sha256"].encode(), b"0" * 64))
				before = seed_path.read_bytes()
				with self.assertRaisesRegex(RuntimeError, "is not the 0{64} the committed seed pins"):
					shrek_spatial.write_seed(vpx_root)
				self.assertEqual(before, seed_path.read_bytes())

	def test_spatial_seed_and_audit_are_pinned(self) -> None:
		seed = load_json(SPATIAL_SEED)
		audit = load_json(AUDIT)
		self.assertEqual("pinmame-spatial-audit", audit["format"])
		self.assertEqual(([], []), (audit["unresolved"], audit["blockers"]))
		self.assertEqual(MACHINE_ID, audit["machine_id"])
		self.assertEqual(hashlib.sha256(SPATIAL_SEED.read_bytes()).hexdigest(), audit["source_hashes"]["spatial_seed_sha256"])
		self.assertEqual(seed["table_sha256"], audit["source_hashes"]["table_sha256"])
		self.assertEqual("e5646e01", seed["table_sha256"][:8])
		count = sum(1 for group in ("inputs", "outputs", "displays") for item in self.definition[group] for _ in (item.get("spatial") or {}).get("placements", []))
		self.assertEqual((206, 206, 206), (count, audit["placement_count"], audit["validated_placement_count"]))

	def test_drawing_callout_check_decides_the_switches_placed_on_table_objects(self) -> None:
		seed = load_json(CALLOUTS)
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		self.assertIn(CALLOUT_SOURCE, {source["id"] for source in self.definition["sources"]})
		checked = agreed = 0
		for device in self.definition["inputs"] + self.definition["outputs"] + self.definition["displays"]:
			for placement in (device.get("spatial") or {}).get("placements") or []:
				decision = decisions["placements"].get(placement["id"])
				status = placement["provenance"]["status"]
				if decision is None:
					# Coil 2 takes the place of shooter-lane switch 23, which the drawing checks; the register measures the others.
					self.assertIn(CALLOUT_SOURCE if placement["id"] == "placement.coil-2.effect" else register.REGISTER_SOURCE, placement["provenance"]["source_refs"], placement["id"])
					continue
				checked += 1
				agreed += decision["agrees"]
				self.assertEqual("validated" if decision["agrees"] else "observed", status, placement["id"])
				self.assertEqual(decision["agrees"], CALLOUT_SOURCE in placement["provenance"]["source_refs"], placement["id"])
		self.assertEqual((18, 18), (checked, agreed))
		self.assertEqual(len(seed["checks"]), checked)
		self.assertEqual(set(), {pid for pid, decision in decisions["placements"].items() if not decision["agrees"]})
		self.assertEqual(drawing_callouts.summary(seed, decisions, "tools/seeds/stern/shrek-2008-callouts.json", hashlib.sha256(CALLOUTS.read_bytes()).hexdigest()),
		                 load_json(AUDIT)["drawing_callout_check"])
		# The register places every other switch and lamp and compares it with the drawings itself; DR.5 numbers the 4-bank the other way round.
		lamp_placements = [pl["id"] for number in range(1, 81) for pl in (self.lamps[number].get("spatial") or {}).get("placements", [])]
		excluded = [f"placement.switch-{n}.sensor" for n in (1, 2, 9, 13, 26, 27, 30, 31, 32, 33, 35, 39, *range(44, 48), 49, *range(50, 56), 64)] + lamp_placements
		self.assertEqual(91, len(excluded))
		self.assertEqual(set(excluded), set(seed["excluded_checks"]))
		self.assertEqual({f"placement.switch-{n}.sensor" for n in range(44, 48)}, {pid for pid, reason in seed["excluded_checks"].items() if "numbers the 4-bank's boxes 44 to 47 from the rear down" in reason})
		for pid in excluded:
			self.assertNotIn(pid, seed["checks"], pid)
		self.assertEqual({"pdf-7", "pdf-9"}, set(seed["pages"]))
		for page in seed["pages"].values():
			self.assertGreaterEqual(len(page["controls"]), 5)
			self.assertFalse({c["feature"] for c in page["controls"]} & {c["feature"] for c in page["excluded_controls"]})

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_drawing_callout_renders_and_reads_are_retained(self) -> None:
		seed = load_json(CALLOUTS)
		roots = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		self.assertGreaterEqual(drawing_callouts.verify_retained(seed, ROOT, None, roots), 2)
		retained = roots / seed["retained_artifacts"]["directory"]
		manifest = retained / "manifest.json"
		self.assertEqual(seed["retained_artifacts"]["manifest_sha256"], hashlib.sha256(manifest.read_bytes()).hexdigest())
		for entry in load_json(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((retained / entry["path"]).read_bytes()).hexdigest(), entry["path"])

	def test_no_other_machine_identifiers(self) -> None:
		"""The definition, its seeds, the spatial report, the knowledge note, the runtime summaries and the excerpts name only this machine.

		The record was derived with an earlier S.A.M. game's curator as a template; a device note is
		backed by this machine's sources only, so another machine's id, driver or characters must not
		leak into it. Every other machine id and driver id in the catalog is forbidden (length floor 5,
		because short driver ids are ordinary English), plus explicit tokens of the template machine.
		"""
		blobs = self.identifier_blobs()
		leaks, used_contexts = other_machine_leaks(self.catalog, blobs)
		self.assertEqual([], leaks)
		self.assertEqual({context for contexts in ALLOWED_CONTEXTS.values() for context in contexts}, used_contexts)
		# The scan is case-insensitive: a sibling id, driver or character in any case is caught.
		for injected in ("STERN.FAMILY-GUY.2007", "FG_120", "Fg_l2", "stewie", "Drunken clam", "Timeline"):
			mutated = [(name, blob + f" {injected} ") if name == DEFINITION_PATH.name else (name, blob) for name, blob in blobs]
			self.assertNotEqual([], other_machine_leaks(self.catalog, mutated)[0], injected)

	def identifier_blobs(self) -> list[tuple[str, str]]:
		blobs = [(path.name, json.dumps(load_json(path), ensure_ascii=False)) for path in (DEFINITION_PATH, SPATIAL_SEED, AUDIT, CALLOUTS, FRAME_READINGS, ROOT / register.REGISTER_SEED, ROOT / register.CAMERA_SEED)]
		blobs.append((KNOWLEDGE_PATH.name, self.knowledge))
		blobs += [(path.name, json.dumps(load_json(path), ensure_ascii=False)) for path in sorted(RUNTIME_ROOT.glob("shrek-*.json"))]
		blobs += [(path.name, path.read_text(encoding="utf-8")) for path in sorted((ROOT / "evidence/excerpts" / MACHINE_ID).glob("*.md"))]
		return blobs


class ShrekRuntimeEvidenceTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.inputs = by_binding(cls.definition, "inputs", "pinmame.input.switch")

	def summary(self, name: str) -> dict:
		return load_json(RUNTIME_ROOT / name)

	def retained(self, evidence: dict, label: str):
		import build_external_evidence_manifest as manifest

		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			return None
		(raw,) = evidence["runtime"]["raw_runs"]
		path = Path(root) / raw["retained_from"][len("external:pinmame-review-artifacts/"):]
		self.assertEqual(raw["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), label)
		digest = manifest.check_manifest(path.parent, evidence["runtime"]["game"])
		self.assertIn(f"{path.parent.name}/manifest.json SHA-256 {digest}", evidence["source"]["attribution"], label)
		run = json.loads(path.read_text(encoding="utf-8"))
		self.assertIsNone(run["failure"])
		self.assertEqual(PINNED_LIBRARY_SHA256, run["library_sha256"])
		self.assertEqual(evidence["runtime"]["game"], run["game"])
		self.assertEqual(raw["scenario_sha256"], run["scenario"]["sha256"])
		self.assertEqual(raw["scenario_sha256"], hashlib.sha256((ROOT / raw["scenario_path"]).read_bytes()).hexdigest())
		return run

	def test_every_runtime_source_cites_its_summary_and_raw_run(self) -> None:
		cited = {source["uri"] for source in self.definition["sources"] if source["kind"] == "runtime_scenario"}
		files = {"internal:evidence/runtime/sam/" + path.name for path in RUNTIME_ROOT.glob("shrek-*.json")}
		self.assertEqual(14, len(files))
		self.assertEqual(files, cited)
		for source in self.definition["sources"]:
			if source["kind"] != "runtime_scenario":
				continue
			evidence = load_json(ROOT / source["uri"][len("internal:"):])
			self.assertEqual(source["sha256"], evidence["runtime"]["raw_runs"][0]["sha256"])
			self.assertEqual([MACHINE_ID], evidence["machine_ids"])
			self.assertEqual(PINNED_LIBRARY_SHA256, evidence["runtime"]["emulator"]["sha256"])
			self.retained(evidence, source["id"])

	def test_frame_readings_pin_every_cited_frame(self) -> None:
		pins = load_json(FRAME_READINGS)
		self.assertEqual(("pinmame-frame-readings", MACHINE_ID), (pins["format"], pins["machine_id"]))
		runs = pins["runs"]
		self.assertEqual({f"{kind}-sweep-{driver}" for kind in ("switch", "coil", "lamp") for driver in DRIVERS}, set(runs))
		for kind, name in (("switch", "switch-test-sweep"), ("coil", "coil-test-sweep"), ("lamp", "lamp-test-sweep")):
			for driver in DRIVERS:
				records = self.summary(f"shrek-{driver}-{name}.json")["runtime"]["observations"]["diagnostic_snapshots"]
				pinned = runs[f"{kind}-sweep-{driver}"]
				self.assertEqual(len(pinned), len(records), (kind, driver))
				self.assertEqual(sorted((pin["pixel_sha256"], pin["reading"]) for pin in pinned.values()),
				                 sorted((record["pixel_sha256"], record["interpreted_text"].removesuffix(" (selector wrapped)")) for record in records), (kind, driver))
		# The firmware revisions draw the same frames apart from the power-up screen and one blinked grid marker.
		differing = {(kind, label) for kind in ("switch", "coil", "lamp") for label, pin in runs[f"{kind}-sweep-shr_141"].items() if runs[f"{kind}-sweep-shr_130"][label]["pixel_sha256"] != pin["pixel_sha256"]}
		self.assertEqual({("switch", "booted"), ("coil", "booted"), ("lamp", "booted"), ("switch", "hold 81 (held)")}, differing)
		self.assertEqual("SHREK / U.S.A. V1.3 / ENGLISH", runs["switch-sweep-shr_130"]["booted"]["reading"])
		self.assertEqual("SHREK / U.S.A. V1.41 / ENGLISH", runs["switch-sweep-shr_141"]["booted"]["reading"])
		self.assertEqual("COIL TEST / CASTLE GUARD / #19 / BRN / VIO-ORG", runs["coil-sweep-shr_141"]["advance coil test 19"]["reading"])
		self.assertEqual("COIL TEST / 4-BANK DROP TARGET / #3 / YEL-VIO / BRN-BLK", runs["coil-sweep-shr_141"]["advance coil test 3"]["reading"])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_compact_runtime_evidence_matches_the_retained_raw_runs(self) -> None:
		import shrek_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		documents = runtime.build_all(root)
		self.assertEqual({path.name for path in RUNTIME_ROOT.glob("shrek-*.json")}, set(documents))
		for name, document in documents.items():
			self.assertEqual((RUNTIME_ROOT / name).read_bytes(), runtime.document_bytes(document), name)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_runtime_builder_refuses_a_substituted_frame_or_reading(self) -> None:
		import shrek_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		original = runtime.load_run

		def swapped(*args):
			path, run = original(*args)
			labels = [item["label"] for item in run["snapshots"]]
			run["snapshots"][labels.index("hold 33 (held)")]["displays"] = run["snapshots"][labels.index("hold 35 (held)")]["displays"]
			return path, run

		with mock.patch.object(runtime, "load_run", swapped):
			with self.assertRaisesRegex(RuntimeError, "does not carry the frame the curator read"):
				runtime.switch_summary(root, "shr_141")
		names = dict(runtime.dev.SWITCHES)
		names[33] = names[33][:6] + ("LEFT RAMP ENTRY",) + names[33][7:]
		with mock.patch.dict(runtime.dev.SWITCHES, names):
			with self.assertRaisesRegex(RuntimeError, "differs from the device tables"):
				runtime.switch_summary(root, "shr_141")

	def test_switch_sweeps_name_every_address_only_while_held(self) -> None:
		import shrek_runtime as runtime

		for driver in DRIVERS:
			with self.subTest(driver=driver):
				evidence = self.summary(f"shrek-{driver}-switch-test-sweep.json")
				actions = evidence["runtime"]["observations"]["named_action_observations"]
				snapshots = evidence["runtime"]["observations"]["diagnostic_snapshots"]
				self.assertEqual(runtime.SWITCH_ADDRESSES, [item["input_address"] for item in actions])
				self.assertEqual(len(runtime.SWITCH_ADDRESSES) + 2, len(snapshots))
				self.assertEqual("SWITCH TEST / NONE", snapshots[1]["interpreted_text"])
				for item, snapshot in zip(actions, snapshots[2:], strict=True):
					address = item["input_address"]
					self.assertEqual(runtime.switch_text(address), snapshot["interpreted_text"])
					self.assertEqual([address], item["host_stimulus_switch_addresses"])
					self.assertEqual([], item["observed_switch_addresses"])
					# The verified DMD reading is the observation, whether or not a solenoid changed.
					self.assertEqual("observed", item["result"], address)
				run = self.retained(evidence, driver)
				if run is None:
					continue
				steps = {step["label"]: step for step in run["steps"]}
				for address in runtime.SWITCH_ADDRESSES:
					self.assertEqual((1, 0), (steps[f"hold {address}"]["observed_while_held"], steps[f"hold {address}"]["observed_after_release"]), address)

	def test_coil_sweeps_pair_each_displayed_coil_with_its_solenoid(self) -> None:
		for driver in DRIVERS:
			with self.subTest(driver=driver):
				evidence = self.summary(f"shrek-{driver}-coil-test-sweep.json")
				actions = evidence["runtime"]["observations"]["named_action_observations"]
				self.assertEqual(40, len(actions))
				for position, number in enumerate(COIL_SELECTOR, start=1):
					self.assertEqual([number], actions[position - 1]["transitioned_solenoid_addresses"], position)
				self.assertIn("AUX 1: TICKET ADVANCE, #33", actions[29]["label"])
				self.assertIn("AUX 3: TICKET ENABLE, #35", actions[30]["label"])
				self.assertEqual([[], []], [actions[29]["transitioned_solenoid_addresses"], actions[30]["transitioned_solenoid_addresses"]])
				self.assertEqual([1], actions[31]["transitioned_solenoid_addresses"])
				fired = {number for action in actions for number in action["transitioned_solenoid_addresses"]}
				self.assertFalse(fired & {20, 22, 24, 33})
				self.retained(evidence, driver)

	def test_lamp_sweeps_drive_lamp_n_at_position_n_and_the_led_board(self) -> None:
		for driver in DRIVERS:
			with self.subTest(driver=driver):
				evidence = self.summary(f"shrek-{driver}-lamp-test-sweep.json")
				observations = evidence["runtime"]["observations"]
				self.assertEqual(LED_LAMPS, {number for number in observations["lamp_addresses_seen"] if number > 80})
				self.assertEqual(set(range(1, 81)), {number for number in observations["lamp_addresses_seen"] if number <= 80})
				actions = observations["named_action_observations"]
				self.assertEqual(82, len(actions))
				overlaps = 0
				for position, action in enumerate(actions, start=1):
					number = (position - 1) % 80 + 1
					previous = (position - 2) % 80 + 1
					only = f"lamp {number} is the only lamp-matrix address (1-80) that turns on while the position is shown"
					overlap = f"lamp {number} turns on while the position is shown; the only other lamp-matrix address (1-80) that turns on in the step is lamp {previous}, the previous position's"
					self.assertTrue(action["label"].endswith(only) or overlap in action["label"], position)
					overlaps += overlap in action["label"]
					if position == 1:
						self.assertTrue(action["label"].endswith(only))
				self.assertGreater(overlaps, 0)
				self.assertEqual({"observed"}, {action["result"] for action in actions})
				# Select enters the test at lamp 1; Plus steps from position 2 on.
				self.assertEqual(["service_select"] + ["service_plus"] * 81, [action["input_name"] for action in actions])
				self.assertIn("the previous position's lamp also rises once more and goes out as the selector moves", evidence["runtime"]["command_template"])
				self.retained(evidence, driver)

	def test_castle_guard_probes_fire_the_trip_coil_only_while_35_is_open(self) -> None:
		for driver in DRIVERS:
			with self.subTest(driver=driver):
				closed = self.summary(f"shrek-{driver}-castle-guard-probe-closed.json")
				opened = self.summary(f"shrek-{driver}-castle-guard-probe-open.json")
				self.assertNotIn(19, closed["runtime"]["observations"]["solenoid_addresses_seen"])
				self.assertIn(19, opened["runtime"]["observations"]["solenoid_addresses_seen"])
				firing = [item["label"] for item in opened["runtime"]["observations"]["named_action_observations"] if 19 in item["transitioned_solenoid_addresses"]]
				self.assertTrue(firing[0].startswith("Start button (switch 35 open)"))
				self.assertEqual([], [label for label in firing if label.startswith("switch 35 closes again") or label.startswith("left orbit stand-up (switch 3) hit again")])
				self.assertIn("public 19 never changed", closed["runtime"]["command_template"])
				self.assertIn("public 19 rose 10 times", opened["runtime"]["command_template"])
				self.retained(closed, f"{driver} closed")
				run = self.retained(opened, f"{driver} open")
				if run is None:
					continue
				# Read independently of the builder: two trains of five Q19 pulses, the first beginning just after
				# Start and the second just after the first Puss In Boots hit, both over before the host closes 35.
				rises = self.event_times(run, "solenoid", 19, True)
				trains = [[rises[0]]]
				for previous, current in zip(rises, rises[1:]):
					if current - previous >= 2.5:
						trains.append([])
					trains[-1].append(current)
				self.assertEqual([5, 5], [len(train) for train in trains])
				start, puss, close = (self.event_times(run, "switch", number, True)[0] for number in (16, 3, 35))
				self.assertLess(trains[0][0] - start, 0.1)
				self.assertTrue(0 <= trains[1][0] - puss < 0.04)
				self.assertLess(self.event_times(run, "solenoid", 19, False)[-1], close)

	def test_the_latch_gate_probe_ties_the_puss_target_to_the_trip_coil(self) -> None:
		for driver in DRIVERS:
			with self.subTest(driver=driver):
				evidence = self.summary(f"shrek-{driver}-latch-gate-probe.json")
				steps = {item["label"].split(":")[0]: 19 in item["transitioned_solenoid_addresses"] for item in evidence["runtime"]["observations"]["named_action_observations"]}
				self.assertTrue(next(fired for label, fired in steps.items() if label.startswith("Start button (switch 35 open)")))
				run = self.retained(evidence, driver)
				if run is None:
					continue
				# Read independently of the builder: the coil's rises between each write of 35 and the next target hits.
				rises = self.event_times(run, "solenoid", 19, True)
				opens = [time for time in self.event_times(run, "switch", 35, False) if time > self.event_times(run, "switch", 23, True)[0]]
				closes = self.event_times(run, "switch", 35, True)
				puss = self.event_times(run, "switch", 3, True)
				self.assertEqual(5, len(opens))
				drawn = []
				for opened in opens:
					hit, closed = min(time for time in puss if time > opened), min(time for time in closes if time > opened)
					drawn.append((sum(opened < rise < hit for rise in rises), sum(hit < rise < closed for rise in rises)))
					self.assertFalse([rise for rise in rises if closed < rise < min((time for time in opens if time > closed), default=closed + 5)], opened)
				self.assertEqual([True, False, False, True, True], [before > 0 for before, _ in drawn])
				self.assertTrue(all(after > 0 for _, after in drawn))

	@staticmethod
	def event_times(run: dict, kind: str, number: int, state: bool) -> list[float]:
		"""Times of one address's raw events after power-up (step 16 on), with the given state."""
		return [event["time_s"] for event in run["events"] if event.get("event") == kind and event["number"] == number and event.get("step", 16) >= 16 and bool(event["state"]) == state]

	def test_unused_lamps_publish_state_only_in_the_lamp_test(self) -> None:
		# The switch and coil sweep summaries record no lamps; their raw traces are read when retained.
		for path in sorted(RUNTIME_ROOT.glob("shrek-*.json")):
			evidence = self.summary(path.name)
			observations = evidence["runtime"]["observations"]
			if "lamp_addresses_seen" in observations:
				seen = set(observations["lamp_addresses_seen"])
			else:
				run = self.retained(evidence, path.name)
				if run is None:
					continue
				seen = {event["number"] for event in run["events"] if event.get("event") == "lamp" and event["state"]}
			if "lamp-test-sweep" in path.name:
				self.assertLessEqual(UNUSED_LAMPS, seen, path.name)
			else:
				self.assertFalse(UNUSED_LAMPS & seen, path.name)

	def test_frame_guard_refuses_a_frame_of_other_dimensions(self) -> None:
		import tempfile

		import shrek_runtime as runtime

		with tempfile.TemporaryDirectory() as directory:
			frame = Path(directory) / "frame.pgm"
			body = bytes(range(256)) * 16
			frame.write_bytes(runtime.PGM_HEADER + body)
			self.assertIn(hashlib.sha256(body).hexdigest(), runtime.frame_file_sha256(frame, 4))
			for data in (b"P5\n256 16\n255\n" + body, runtime.PGM_HEADER + body[:-1], runtime.PGM_HEADER + body + b"\0", b"P5\n128 32\n15\n" + body):
				frame.write_bytes(data)
				with self.assertRaisesRegex(RuntimeError, "is not a 128x32 binary PGM"):
					runtime.frame_file_sha256(frame, 4)

	def test_rom_archives_are_pinned_and_checked(self) -> None:
		import tempfile

		import shrek_runtime as runtime

		for driver in DRIVERS:
			pins = {self.summary(path.name)["runtime"]["rom_archive_sha256"] for path in RUNTIME_ROOT.glob(f"shrek-{driver}-*.json")}
			self.assertEqual({runtime.rom_archive_sha256(driver)}, pins, driver)
		self.assertEqual("362f3a3b", runtime.ROM_ARCHIVES["shr_141"]["crc32"])
		# shr_130's member is the image pinned sam.c lists; shr_141's is a different dump of the same size.
		self.assertEqual({"shr_130": True, "shr_141": False}, {driver: pin["sha1"] == pin["driver_sha1"] and pin["crc32"] == pin["driver_crc32"] for driver, pin in runtime.ROM_ARCHIVES.items()})
		self.assertEqual(("f4f847ce", "d28f9186bb04036e9ff56d540e70a50f0816051b"), (runtime.ROM_ARCHIVES["shr_141"]["driver_crc32"], runtime.ROM_ARCHIVES["shr_141"]["driver_sha1"]))
		for path in RUNTIME_ROOT.glob("shrek-*.json"):
			driver = self.summary(path.name)["runtime"]["game"]
			attribution = self.summary(path.name)["source"]["attribution"]
			self.assertIn(f"The raw trace records only the ROM library directory it booted {driver} from, never an archive digest", attribution, path.name)
			self.assertIn(f"hashed on {runtime.ROM_HASHED_ON} after the run", attribution, path.name)
			self.assertIn(f"The archive's file time ({runtime.ROM_ARCHIVES[driver]['file_time']}) predates the run", attribution, path.name)
			self.assertIn(f"SHA-1 {runtime.ROM_ARCHIVES[driver]['sha1']}; pinned sam.c lists CRC {runtime.ROM_ARCHIVES[driver]['driver_crc32']} and SHA-1 {runtime.ROM_ARCHIVES[driver]['driver_sha1']}", attribution, path.name)
			self.assertIn("the same image" if driver == "shr_130" else "a different dump of the same size", attribution, path.name)
		with tempfile.TemporaryDirectory() as directory:
			with self.assertRaisesRegex(RuntimeError, "is missing or is not the archive"):
				runtime.verify_rom_library(Path(directory))
		roms = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
		if roms:
			self.assertEqual(2, runtime.verify_rom_library(Path(roms)))
			with mock.patch.dict(runtime.ROM_ARCHIVES, {"shr_130": dict(runtime.ROM_ARCHIVES["shr_130"], sha1="0" * 40)}):
				with self.assertRaisesRegex(RuntimeError, "has SHA-1 58e156a4[0-9a-f]+, not the pinned 0{40}"):
					runtime.verify_rom_library(Path(roms))

	def test_gameplay_probes_and_the_game_on_solenoid(self) -> None:
		for driver in DRIVERS:
			with self.subTest(driver=driver):
				evidence = self.summary(f"shrek-{driver}-gameplay-probe.json")
				observations = evidence["runtime"]["observations"]
				self.assertEqual({1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 20, 23, 24, 31, 32}, set(observations["solenoid_addresses_seen"]))
				self.assertEqual([0], observations["gi_addresses_seen"])
				self.assertEqual([{"depth": 4, "height": 32, "type": 14, "width": 128}], observations["display_layouts_seen"])
				self.assertTrue(LIVE_UNFITTED_LAMPS <= set(observations["lamp_addresses_seen"]))
				actions = {item["label"].split(":")[0]: item for item in observations["named_action_observations"]}
				self.assertEqual([3], actions["drop target 45 down (whole bank down)"]["transitioned_solenoid_addresses"])
				for item in observations["named_action_observations"]:
					observed = bool(item["transitioned_solenoid_addresses"]) or not item["label"].endswith("lamp-matrix lamps turned on: none")
					self.assertEqual("observed" if observed else "no_matching_transition", item["result"], item["label"])
				for coin in ("coin 1", "coin 3", "coin 4"):
					self.assertEqual([24], actions[coin]["transitioned_solenoid_addresses"])
				self.retained(evidence, driver)
		# Only shr_141 has a fast-flip address; its callback stream still carries no public 33 event.
		wrapped = self.summary("shrek-shr_141-gameplay-probe.json")
		self.assertIn("memprobe.py", wrapped["runtime"]["command_template"])
		self.assertIn("HARNESS_TOOLS=<repository>/tools FF_ADDR=0x01068fde", wrapped["runtime"]["command_template"])
		self.assertNotIn("memprobe.py", self.summary("shrek-shr_130-gameplay-probe.json")["runtime"]["command_template"])
		self.assertNotIn(33, wrapped["runtime"]["observations"]["solenoid_addresses_seen"])
		for fragment in ("after trace event 23421 (36.844 s) and before trace event 23422 (36.859 s)", "32 to 47 ms after Start was pressed at 36.812 s",
		                 "both are first observed on in that sample (the wrapper logs only changes", "logged unchanged to the end of the run",
		                 "the run's solenoid callback stream holds no event for public 33"):
			self.assertIn(fragment, wrapped["runtime"]["command_template"])
		# The Donkey stepper's boot pulses differ between the revisions; both counts are rising edges.
		for driver, count in (("shr_130", 21), ("shr_141", 18)):
			self.assertIn(f"public 20 (the Donkey stepper) rose {count} times", self.summary(f"shrek-{driver}-gameplay-probe.json")["runtime"]["command_template"], driver)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_fast_flip_reading_refuses_a_log_or_trace_that_disagrees(self) -> None:
		import shrek_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		path, run = runtime.load_run(root, "gameplay", "shr_141")
		self.assertIn("32 to 47 ms after Start", runtime.fastflip_reading(path.parent, run))
		with_callback = dict(run, events=run["events"] + [{"event": "solenoid", "number": 33, "state": 255, "time_s": run["events"][-1]["time_s"]}])
		with self.assertRaisesRegex(RuntimeError, "callback events for public 33"):
			runtime.fastflip_reading(path.parent, with_callback)
		# Every row before the switch-on must read (0, 0) and every row from it on (1, 1).
		import tempfile

		log = json.loads((path.parent / "fastflip-word.json").read_text(encoding="utf-8"))
		mutations = {
			"first row word 2": lambda rows: rows[0].update(bytes="0200000000000000 get33=0"),
			"first row getter 2": lambda rows: rows[0].update(bytes="0000000000000000 get33=2"),
			"getter on before the word": lambda rows: rows[1].update(bytes="0000080000000004 get33=1"),
			"word drops after the switch-on": lambda rows: rows.append(dict(rows[-1], bytes="0000080000000004 get33=1")),
		}
		for label, mutate in mutations.items():
			rows = json.loads(json.dumps(log))
			mutate(rows)
			with tempfile.TemporaryDirectory() as directory, self.subTest(label):
				(Path(directory) / "fastflip-word.json").write_text(json.dumps(rows), encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, "does not read the word and PinmameGetSolenoid"):
					runtime.fastflip_reading(Path(directory), run)
		# A row must carry exactly the eight bytes the wrapper reads.
		for label, memory in (("one byte", "00"), ("nine bytes", "000000000000000000")):
			rows = json.loads(json.dumps(log))
			rows[0].update(bytes=f"{memory} get33=0")
			with tempfile.TemporaryDirectory() as directory, self.subTest(label):
				(Path(directory) / "fastflip-word.json").write_text(json.dumps(rows), encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, "unexpected fast-flip log row"):
					runtime.fastflip_reading(Path(directory), run)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not available")
	def test_write_never_reseals_a_run_directory(self) -> None:
		"""--write rebuilds from the sealed runs; only --seal-new seals, and only a directory without a manifest."""
		import tempfile

		import shrek_runtime as runtime

		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		with mock.patch.object(runtime, "seal", side_effect=AssertionError("a sealed run directory was resealed")):
			self.assertEqual([], runtime.seal_new(root))
			with tempfile.TemporaryDirectory() as directory, mock.patch.object(runtime, "RUNTIME_ROOT", Path(directory)), mock.patch.object(sys, "argv", ["shrek_runtime.py", "--write"]), mock.patch.dict(os.environ, {"PINMAME_ROM_LIBRARY_ROOT": ""}), contextlib.redirect_stdout(io.StringIO()):
				runtime.main()
				for name in (path.name for path in RUNTIME_ROOT.glob("shrek-*.json")):
					self.assertEqual((RUNTIME_ROOT / name).read_bytes(), (Path(directory) / name).read_bytes(), name)
		# A run directory whose manifest is not the pinned one is refused, even when the manifest matches its files.
		with mock.patch.dict(runtime.RUN_MANIFESTS, {"switch-sweep-shr_141": "0" * 64}):
			with self.assertRaisesRegex(RuntimeError, "switch-sweep-shr_141: manifest digest [0-9a-f]{64} is not the pinned 0{64}"):
				runtime.switch_summary(root, "shr_141")

	def test_run_directories_are_pinned_and_never_resealed(self) -> None:
		import tempfile

		import shrek_runtime as runtime

		self.assertEqual({f"{name}-{driver}" for name in runtime.RUN_DIRECTORIES.values() for driver in DRIVERS}, set(runtime.RUN_MANIFESTS))
		# Every summary cites its directory's pinned manifest digest.
		cited = {self.summary(path.name)["source"]["attribution"].split("SHA-256 ")[1].split(" ")[0] for path in RUNTIME_ROOT.glob("shrek-*.json")}
		self.assertEqual(set(runtime.RUN_MANIFESTS.values()), cited)
		# A pinned directory that has lost its manifest is never sealed again.
		with tempfile.TemporaryDirectory() as directory:
			run_path = Path(directory) / "switch-sweep-shr_141" / "run.json"
			run_path.parent.mkdir()
			with mock.patch.object(runtime, "load_run", return_value=(run_path, {})), mock.patch.object(runtime, "seal", side_effect=AssertionError("a pinned directory was sealed")):
				with self.assertRaisesRegex(RuntimeError, "switch-sweep-shr_141 is pinned but has no manifest"):
					runtime.seal_new(Path(directory))



class ShrekRegisterTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.seed = load_json(ROOT / register.REGISTER_SEED)
		cls.views = load_json(ROOT / register.CAMERA_SEED)
		cls.places = {(device["binding"]["group"], device["binding"]["device"]): [(p["x"], p["y"]) for p in (device.get("spatial") or {}).get("placements", [])] for device in cls.definition["inputs"] + cls.definition["outputs"]}

	def at(self, kind: str, address: int) -> tuple[float, float]:
		return self.places[register.GROUPS[kind], address][0]

	def test_the_register_places_each_device_where_its_checks_put_it(self) -> None:
		trough = [self.at("switch", number) for number in (18, 19, 20, 21)]
		self.assertEqual([(0.708, 0.907), (0.748, 0.897), (0.789, 0.887), (0.868, 0.864)], trough)
		self.assertEqual({trough[-1]}, {self.at("switch", 22), self.at("solenoid", 1)})
		self.assertEqual(2, len(self.places["pinmame.input.switch", 26]))
		self.assertEqual(2, len(self.places["pinmame.input.switch", 27]))
		self.assertEqual([(0.695, 0.077), (0.921, 0.074), (0.771, 0.058)], [self.at("switch", number) for number in (53, 52, 54)])
		self.assertEqual([(0.096, 0.0), (0.187, 0.0), (0.276, 0.0)], [self.at("solenoid", number) for number in (25, 26, 27)])
		self.assertEqual(self.at("switch", 23), self.at("solenoid", 2))
		self.assertEqual({self.at("switch", 1)}, {self.at("solenoid", 4), self.at("solenoid", 12), self.at("switch", 2), self.at("lamp", 69)})
		# The end-of-stroke contacts are projections onto the shafts of their flippers.
		self.assertEqual([self.at("solenoid", 16), self.at("solenoid", 15)], [self.at("switch", 81), self.at("switch", 83)])

	def test_each_drop_target_stands_beside_its_own_lamp(self) -> None:
		# Lamps 35-38 mark the targets from the rear to the front, and the ROM names switch 47 the rear one.
		for switch, lamp in ((47, 35), (46, 36), (45, 37), (44, 38)):
			target = self.at("switch", switch)
			self.assertEqual(lamp, min((35, 36, 37, 38), key=lambda number: abs(self.at("lamp", number)[1] - target[1])), switch)

	def test_general_illumination_has_a_place_for_every_bulb_on_the_playfield(self) -> None:
		places = self.places["pinmame.output.gi", 0]
		# 13 sockets and three spot lights on circuit 2, 8 sockets and two spot lights on circuit 4, ten back-panel bulbs.
		self.assertEqual(13 + 8 + 3 + 2 + 10, len(places))
		self.assertEqual(len(places), len(set(places)))
		panel = places[26:]
		self.assertEqual(sorted(panel), panel)
		self.assertEqual({0.0}, {y for _, y in panel})
		# The Donkey spot light is lamp 70, so it is not counted again here.
		self.assertGreater(min(((x - self.at("lamp", 70)[0]) ** 2 + (y - self.at("lamp", 70)[1]) ** 2) ** 0.5 for x, y in places), 0.01)

	def test_every_raised_part_keeps_its_place_with_another_lens(self) -> None:
		audit = load_json(AUDIT)["register"]
		self.assertEqual(set(self.seed["raised"]) | set(self.seed["panel"]["parts"]) | {"spot-drop-bank", "spot-drop-bank-2", "spot-right", "opto-ramp", "flash-left", "flash-right"}, set(audit["stability"]))
		moved = {name: item.get("mixed_along", item["mixed"]) for name, item in audit["stability"].items()}
		self.assertEqual({"spot-castle"}, {name for name, value in moved.items() if value > (0.02 if "mixed_along" in audit["stability"][name] else 0.025)})
		# The photographs do not check this reflector, so it does not cite them.
		self.assertNotIn(register.PHOTO_SOURCE, register.measure()["positions"]["spot-castle"]["sources"])
		self.assertIn("rests on this one drawing alone", register.measure()["positions"]["spot-castle"]["text"])
		self.assertLessEqual(audit["stability"]["spot-drop-bank-2"]["apart_worst"], 0.025)
		self.assertTrue(all(item["difference"] <= 0.02 for item in audit["panel"].values()))
		# The controls of every photograph end the range of its lens.
		self.assertTrue(all(item["ended_by"] == ["controls", "controls"] for item in audit["lenses"].values()))

	def test_the_left_spot_light_is_placed_at_its_screw_because_another_machine_turned_it(self) -> None:
		compared = load_json(AUDIT)["register"]["reflectors"]
		self.assertEqual({"spot-drop-bank": (0.025, 0.023), "spot-left": (0.036, 0.039), "spot-right": (0.003, 0.007), "spot-mini-front": (0.004, 0.014), "spot-mini-rear": (0.018, 0.014)},
		                 {name: (item["apart"], item["from_place"]) for name, item in compared["lights"].items()})
		self.assertEqual({"spot-left"}, set(compared["differ"]))
		screw = compared["mounts"]["spot-left-screw"]
		self.assertEqual(({"A", "B", "C"}, 0.004), (set(screw["machines"]), screw["apart"]))
		self.assertEqual((0.161, 0.599), (screw["machines"]["A"]["x"], screw["machines"]["A"]["y"]))
		notes = next(item for item in self.definition["outputs"] if item["binding"]["group"] == "pinmame.output.gi")["physical"]["notes"]
		knowledge = KNOWLEDGE_PATH.read_text(encoding="utf-8")
		settled = compared["settled"]["spot-left"]
		self.assertEqual({"spot-left"}, set(compared["settled"]))
		self.assertEqual({"mixed": 0.011, "worst": 0.014, "apart": 0.014}, settled["play"])
		self.assertEqual({"A": 0.027, "B": 0.033, "C": 0.03}, settled["bulb_away"])
		light = next(place for item in self.definition["outputs"] for place in (item.get("spatial") or {}).get("placements", []) if place["id"] == "placement.gi-23.emitter")
		self.assertEqual((0.163, 0.6), (light["x"], light["y"]))
		self.assertEqual([register.PHOTO_SOURCE, register.REGISTER_SOURCE], light["provenance"]["source_refs"])
		for text in ("0.036 apart", "0.039 from the place", "(0.145, 0.573)", "(0.163, 0.6)", "a projection of the emitter", "up to 0.011", "up to 0.014 with all reads moved the worst way at once"):
			self.assertIn(text, notes)
			self.assertIn(text, knowledge)
		self.assertIn("gi-24: ", notes)
		self.assertIn("No second machine shows it.", notes)
		self.assertIn("up to 0.053 away", notes)

	def test_the_list_of_turned_lights_has_to_match_the_photographs(self) -> None:
		load = reflectors.load_json

		def turned_back(seed: dict) -> None:
			seed["differ"] = {}

		def another_mount(seed: dict) -> None:
			seed["photos"]["138575-2"]["reads"]["left bracket screw"][0] += 60
			seed["photos"]["138575-9"]["reads"]["left bracket screw"][0] += 60

		def read_once(seed: dict) -> None:
			del seed["added_reads"]["126247-9"]["second"]["left bracket screw"]

		def second_reader(seed: dict) -> None:
			seed["photos"]["138575-2"]["second_reads"]["left bracket screw"][0] += 60
			seed["photos"]["138575-9"]["second_reads"]["left bracket screw"][0] += 40

		def one_machine(seed: dict) -> None:
			seed["lights"]["spot-right"]["reads"] = {"A": "cone cookie neck"}

		positions = register.measure()["positions"]
		places = {name: (item["x"], item["y"]) for name, item in ((name, positions[name].get("bulb", positions[name])) for name in register.SPOTS if name not in register.DRAWING_ALONE)}
		self.assertEqual(5, len(places))
		for change, message in ((turned_back, "the machines differ on"), (another_mount, "differ on a mount"), (read_once, "a second reader has not read it"), (second_reader, "does not stay within the limit"), (one_machine, "two machines have to show it")):
			seed = copy.deepcopy(load(ROOT / reflectors.SEED))
			change(seed)
			with self.subTest(change=change.__name__), mock.patch.object(reflectors, "load_json", side_effect=lambda path: seed if Path(path).name == "shrek-2008-reflectors.json" else load(path)):
				with self.assertRaisesRegex(ValueError, message):
					reflectors.measure(places)

	def test_a_moved_read_stops_the_build(self) -> None:
		def pixel(page: str, read: str, dx: float, dy: float):
			def change(seed: dict) -> None:
				point = seed["pages"][page]["reads"][read]["pixel"]
				point[0] += dx
				point[1] += dy
			return change

		def without_control(page: str, read: str):
			def change(seed: dict) -> None:
				controls = seed["pages"][page]["controls"]
				controls[:] = [control for control in controls if control["read"] != read]
			return change

		def swap_targets(seed: dict) -> None:
			seed["drop_targets"]["targets"].reverse()

		def swap_trough(seed: dict) -> None:
			seed["trough"]["reads"].reverse()

		def swap_domes(seed: dict) -> None:
			parts = seed["panel"]["parts"]
			parts["dome-25"], parts["dome-27"] = parts["dome-27"], parts["dome-25"]

		def another_window(seed: dict) -> None:
			seed["confirmed"]["window-left"]["object"] = "Light.F31"

		changes = {
			"a trough switch": pixel("wiring", "trough switch 2", 0, 120), "the up-kicker": pixel("wiring", "end box centre", 60, 0), "the corner that encloses the up-kicker": without_control("wiring", "right tab inner front corner"), "the left spot light": pixel("assembly", "reflector lower left neck", 30, 0),
			"a back-panel dome": pixel("assembly", "back dome 1", 40, 0), "a back-panel bulb": pixel("assembly", "panel bulb 5", 40, 0), "the ramp's opto pair": pixel("mini", "rear pair middle", 60, 0),
			"the targets' order": swap_targets, "the trough's order": swap_trough, "the domes' order": swap_domes, "another window": another_window,
		}
		load = register.load_json
		for name, change in changes.items():
			with self.subTest(change=name):
				seed = copy.deepcopy(self.seed)
				change(seed)
				self.assertNotEqual(self.seed, seed)
				with mock.patch.object(register, "load_json", side_effect=lambda path: seed if Path(path).name == "shrek-2008-register.json" else load(path)):
					with self.assertRaises(ValueError):
						register.measure()

	def test_a_loose_lens_stops_the_build(self) -> None:
		found = {"spot-left": {"mixed": 0.026}, "dome-25": {"mixed": 0.03, "worst_along": 0.021, "mixed_along": 0.021}, "spot-drop-bank-2": {"mixed": 0.01, "apart_mixed": 0.026}, "spot-castle": {"mixed": 0.02}, "cover-1": {"mixed": 1.0}}
		for name, item in found.items():
			register._stability.cache_clear()
			with self.subTest(part=name), mock.patch.object(register.photo_camera_stability, "evaluate", return_value={name: item}), mock.patch.object(register.photo_camera_stability, "lens_ranges", return_value={}):
				if name.startswith("cover-"):
					self.assertEqual({}, register.stability(self.seed, self.views, {}))
				else:
					with self.assertRaisesRegex(ValueError, "another lens or other reads"):
						register.stability(self.seed, self.views, {})
		register._stability.cache_clear()

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_the_retained_pictures_match_the_register(self) -> None:
		register.verify_external()


if __name__ == "__main__":
	unittest.main()

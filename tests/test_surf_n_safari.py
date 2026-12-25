"""Fail-closed tests for the Gottlieb Surf 'n Safari (1991) definition.

Each test pins one fact against the evidence that decided it: the ROM's own service tests for names and addresses, pinned
PinMAME for the numbering and the flipper copy, the scripted games for the trough, lock and tilt, and the photo register
for which positions count as validated. A regression names the fact that broke.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_surf_n_safari as curator  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MATRIX = {column * 10 + row for column in range(12) for row in range(8)}
SPARES = {*range(40, 48), *range(53, 58), *range(60, 68), *range(70, 78)}
NOT_USED = {address for address in MATRIX if address >= 80}
D_O_U_B_L_E = {60, 61, 62, 63, 64, 65, 77, 87, 97, 107, 117}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def note_pairs(note: str, marker: str = "Address = name: ") -> dict[str, str]:
	"""Parse the "a = b; c = d." list a run note ends with."""
	body = note.split(marker, 1)[1].split(". No line of its own", 1)[0].rstrip(".")
	return {key: value for key, _, value in (item.partition(" = ") for item in body.split("; "))}


def allowed(rules: list[dict]) -> set[int]:
	values: set[int] = set()
	for rule in rules:
		values |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
	return values


def rising(note: str, step: str) -> list[int]:
	"""The solenoids a run note says rose in the step whose text starts with ``step``."""
	match = re.search(rf"\d+ {re.escape(step)}[^;]*?: solenoids rising (none|\[[\d, ]*\])", note)
	assert match, step
	return [] if match.group(1) == "none" else json.loads(match.group(1))


def jpeg_size(payload: bytes) -> tuple[int, int]:
	"""Width and height from the first start-of-frame segment."""
	position = 2
	while position < len(payload):
		marker, length = payload[position + 1], int.from_bytes(payload[position + 2:position + 4], "big")
		if marker in range(0xC0, 0xD0) and marker not in (0xC4, 0xC8, 0xCC):
			return int.from_bytes(payload[position + 7:position + 9], "big"), int.from_bytes(payload[position + 5:position + 7], "big")
		position += 2 + length
	raise ValueError("no start-of-frame segment")


class SurfNSafariDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.DEFINITION_PATH)
		cls.switches = {item["binding"]["device"]: item for item in cls.definition["inputs"]}
		outputs = cls.definition["outputs"]
		cls.solenoids = {item["binding"]["device"]: item for item in outputs if item["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {item["binding"]["device"]: item for item in outputs if item["binding"]["group"] == "pinmame.output.lamp"}
		observations = load(curator.RUNTIME_EVIDENCE_PATH)["runtime"]["observations"]
		cls.runs = observations["runs"]
		cls.named = observations["named_output_addresses"]
		cls.sources = {source["id"]: source for source in cls.definition["sources"]}

	def points(self, device: dict) -> list[tuple[float, float]]:
		return [(item["x"], item["y"]) for item in device["spatial"]["placements"]]

	def test_curator_reproduces_every_artifact(self) -> None:
		curator.check(ROOT)

	def test_definition_validates_and_keeps_its_open_requirements(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		coverage = self.definition["coverage"]
		self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
		self.assertEqual("observed", coverage["dimensions"]["spatial_placement"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual({"validated"}, {item["provenance"]["status"] for item in self.definition["mechanisms"]})
		machine = self.definition["machine"]
		self.assertEqual((2461, "731", "G5W0z-MLW6N", 1991), (machine["ipdb_id"], machine["model_number"], machine["opdb_id"], machine["year"]))
		# The power-up screen prints IPDB's model number and the ball count.
		self.assertIn("SURF 'N SAFARI / 731 (3 BALLS)", self.runs["nvram-init"]["note"])

	def test_both_drivers_are_claimed_and_the_tournament_rom_is_unprobed(self) -> None:
		self.assertEqual({"surfnsaf": "identical", "surfnsat": "identical"}, {item["id"]: item["physical_compatibility"] for item in self.definition["drivers"]})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({"surfnsaf", "surfnsat"}, {item["id"] for item in catalog["drivers"] if item.get("machine_id") == curator.MACHINE_ID})
		self.assertIn("no probe ran on it", self.definition["drivers"][1]["variant_notes"])

	def test_every_profile_address_is_enumerated_once_and_there_is_no_aux_board(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(ROOT / "controllers" / "pinmame" / "gts3.json")["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 4: the profile's auxiliary lamps 120-127 do not exist on this machine.
		self.assertEqual(groups["pinmame.output.lamp"] - set(range(120, 128)), set(self.lamps))
		self.assertEqual(MATRIX, set(self.lamps))

	def test_two_alphanumeric_displays_follow_gts3_disp_alpha(self) -> None:
		self.assertEqual(
			[("segment", 0, 0, 20), ("segment", 1, 20, 20)],
			[(item["kind"], item["controller_index"], item["segment_start"], item["width"]) for item in self.definition["displays"]],
		)

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		seen = {}
		for key, address in self.named.items():
			match = re.fullmatch(r"solenoid-(\d+)-(.+)", key)
			if match:
				self.assertEqual(int(match.group(1)) + 1, address)
				seen[address] = match.group(2)
		self.assertEqual({address: curator.slug(name) for address, name in curator.ROM_COIL_NAMES.items()}, seen)
		self.assertEqual(list(range(1, 33)), self.runs["solenoids"]["ordered_solenoid_on_sequence"])
		for address, name in curator.ROM_COIL_NAMES.items():
			self.assertIn(f"\"{name}\"", self.solenoids[address]["physical"]["notes"])
		self.assertEqual({27: "optional"}, {address: item["availability"] for address, item in self.solenoids.items() if item["availability"] != "used"})
		self.assertEqual(set(range(11, 26)), {address for address, item in self.solenoids.items() if item["kind"] == "flasher"})
		self.assertEqual({26: "relay", 31: "relay", 32: "relay"}, {address: self.solenoids[address]["kind"] for address in (26, 31, 32)})

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		pairs = {int(address): name for address, name in note_pairs(self.runs["lamp-matrix"]["note"]).items()}
		self.assertEqual(curator.ROM_LAMP_NAMES, pairs)
		self.assertEqual(MATRIX, set(pairs))
		self.assertEqual({"used"}, {item["availability"] for item in self.lamps.values()})
		self.assertEqual(D_O_U_B_L_E, {address for address, item in self.lamps.items() if item.get("spatial", {}).get("status") == "not_applicable"})
		# PinMAME types 67 as the nose; the ROM puts the nose on 66.
		self.assertEqual(("RODNEY'S NOSE", "ELEPHANT"), (pairs[66], pairs[67]))
		self.assertIn("one address off", self.lamps[67]["physical"]["notes"])

	def test_switch_names_follow_the_switch_matrix_test(self) -> None:
		pairs: dict[int, str] = {}
		for run in ("switch-matrix-a", "switch-matrix-b", "switch-matrix-c"):
			self.assertIn("ALL SWITCHES OPEN", self.runs[run]["note"])
			for address, name in note_pairs(self.runs[run]["note"]).items():
				if address.isdigit():
					self.assertEqual(name, pairs.setdefault(int(address), name))
		# The credit button (4) works the test itself and has no line in it.
		self.assertEqual(MATRIX - {4}, set(pairs))
		expected = {**curator.ROM_SWITCH_NAMES, **curator.SPARE_SWITCHES, **{address: "NOT USED" for address in NOT_USED}}
		self.assertEqual(expected, pairs)
		self.assertEqual(SPARES, set(curator.SPARE_SWITCHES))
		self.assertEqual(NOT_USED | SPARES, {address for address in MATRIX if self.switches[address]["availability"] == "unused"})
		self.assertEqual(set(), {address for address, item in self.switches.items() if item["availability"] == "unknown"})

	def test_the_switches_named_only_by_number_do_nothing_in_play_and_are_not_fitted(self) -> None:
		note = self.runs["spare-switches"]["note"]
		steps = re.findall(r"spare switch (\d+): solenoids rising (none|\[[\d, ]*\])", note)
		self.assertEqual(sorted((str(address), "none") for address in SPARES), sorted(steps))
		self.assertIn("scored 20,000 before them and brought the score to 40,000 after them", note)
		for address in SPARES:
			self.assertIn("run spare-switches", self.switches[address]["physical"]["notes"])
			self.assertIn(curator.MACHINES_SOURCE, self.switches[address]["provenance"]["source_refs"])
			self.assertEqual("unused", self.switches[address]["spatial"]["reason"])
		census = (curator.EXCERPT_DIRECTORY / "undersides.md").read_text(encoding="utf-8")
		table = census.split("## Switches under the board", 1)[1].split("No other switch", 1)[0]
		counted = {int(number) for row in re.findall(r"^\| ([\d, and]+) \|", table, re.M) for number in re.findall(r"\d+", row)}
		# The buttons, the coin inputs and start sit in the cabinet; every other switch the ROM names was seen under the board.
		self.assertEqual({address for address in curator.ROM_SWITCH_NAMES if address >= 5 and address not in (6, 7)}, counted)

	def test_every_fitted_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] == "used":
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))
		self.assertEqual({50, 51, 52}, {address for address, item in self.switches.items() if item["physical"].get("switch_type") == "opto"})

	def test_flipper_buttons_are_copied_into_6_and_7(self) -> None:
		self.assertEqual(
			{("switch.flipper-column-141", "switch.matrix-7"), ("switch.flipper-column-143", "switch.matrix-6")},
			{(item["source"], item["destination"]) for item in self.definition["relationships"]},
		)
		(flippers,) = [item for item in self.definition["mechanisms"] if item["id"] == "mechanism.flippers"]
		self.assertEqual(["switch.flipper-column-141", "switch.flipper-column-143"], flippers["sensors"])
		self.assertEqual({141, 143}, {address for address in range(140, 148) if self.switches[address]["availability"] == "used"})
		for address, button in ((6, 143), (7, 141)):
			self.assertIn(f"Drive {button}.", self.switches[address]["physical"]["notes"])
		note = self.runs["gameplay"]["note"]
		self.assertIn("left flipper button: solenoids rising none, synthetic flipper outputs [47, 48]", note)
		self.assertIn("right flipper button: solenoids rising none, synthetic flipper outputs [45, 46]", note)

	def test_the_cabinet_port_has_four_coin_inputs_and_start(self) -> None:
		# The ROM counts all four; a door has one per slot, so each is optional.
		self.assertEqual({-5, 0, 1, 2, 3}, {address for address, item in self.switches.items() if item["availability"] == "optional"})
		for address in range(4):
			self.assertIn("so the input is optional", self.switches[address]["physical"]["notes"])
		self.assertEqual(
			{0: ["cabinet.coin"], 1: ["cabinet.coin"], 2: ["cabinet.coin"], 3: ["cabinet.coin"], 4: ["cabinet.start"], 6: ["cabinet.flipper"], 7: ["cabinet.flipper"]},
			{address: self.switches[address]["roles"] for address in range(8) if "roles" in self.switches[address]},
		)
		self.assertNotIn("roles", self.switches[5])

	def test_the_runs_show_the_switch_and_coil_pairs_the_notes_claim(self) -> None:
		note = self.runs["gameplay"]["note"]
		for step, coils in {
			"left pop bumper 10": {1, 15}, "right pop bumper 11": {2, 15}, "bottom pop bumper 12": {3, 15}, "left kick rubber 13": {4},
			"right kick rubber 14": {5}, "kicking target 15": {6}, "wait for the top hole coil 10": {10}, "wait for the left hole coil 7": {7},
			"wait for the center bank reset 8": {8}, "wait for the right bank reset 9": {9}, "wait for the outhole coil 29": {29},
			"spinner 20": {16}, "left rapids opto 50": {16, 21, 22}, "right rapids opto 51": {11, 12, 13, 14, 16, 24, 25},
			"whirl loop opto 52": {17, 18, 19, 20}, "right outlane 24": {26, 31}, "wait for ball 2": {28},
		}.items():
			with self.subTest(step=step):
				self.assertLessEqual(coils, set(rising(note, step)))
		self.assertEqual([], rising(note, "arcade target 22"))

	def test_lock_and_tilt_follow_the_runs(self) -> None:
		made, missed = self.runs["multiball-plunge-made"]["note"], self.runs["multiball-plunge-missed"]["note"]
		for note in (made, missed):
			self.assertEqual([], rising(note, "ball in the left hole 35, lock lit"))
			self.assertIn(28, rising(note, "wait for the second ball"))
			self.assertIn(23, rising(note, "wait for the second ball"))
		self.assertEqual([28], rising(made, "wait for the third ball"))
		self.assertEqual([7, 10], rising(made, "wait for the hole coils"))
		self.assertIn(7, rising(missed, "left pop bumper 10"))
		# After the missed plunge the ROM serves no third ball before 25 closes again.
		window = missed.split("second ball launched", 1)[1].split("three balls home: 25 closed", 1)[0]
		self.assertNotIn("28", re.findall(r"\d+", " ".join(re.findall(r"solenoids rising (\[[\d, ]*\])", window))))
		tilt = self.runs["tilt"]["note"]
		self.assertEqual([], rising(tilt, "tilt switch -7 pulse 2"))
		self.assertEqual([31], rising(tilt, "tilt switch -7 pulse 3"))
		self.assertEqual([], rising(tilt, "left pop bumper 10 after the tilt"))
		self.assertEqual([28, 32], rising(tilt, "wait for ball 2"))

	def test_the_coil_test_drops_the_q_relay_and_raises_it_again(self) -> None:
		self.assertIn("firing its driver 31 dropped it and raised it again", self.runs["solenoids"]["note"])
		notes = self.solenoids[32]["physical"]["notes"]
		self.assertIn("dropped it and raised it again", notes)
		self.assertNotIn("the credit button fired public 32", notes)
		self.assertIn(curator.PHOTO_SOURCE, self.solenoids[32]["provenance"]["source_refs"])

	def test_each_version_match_is_the_object_nearest_the_sprite(self) -> None:
		objects = curator.TABLE_OBJECTS
		bulbs = [name for name, item in objects.items() if item["kind"] == "Primitive" and re.match(r"BulbTop|Bulb5|Led|Flasher24B", name)]
		script = (curator.ROOT / "evidence/excerpts" / curator.MACHINE_ID / "script-bindings.md").read_text(encoding="utf-8")
		for name, (sprite, later, line) in curator.VERSION_MATCH.items():
			with self.subTest(name=name):
				point = objects[sprite]
				self.assertEqual(name, min(bulbs, key=lambda bulb: math.dist((point["x"], point["y"]), (objects[bulb]["x"], objects[bulb]["y"]))))
				self.assertRegex(script, rf"\| {line} \| `(Fast|Flash)DLm? \d+, [\d.]+, {later}`")
		placed = {name for names in (*curator.LAMP_OBJECTS.values(), *curator.SOLENOID_OBJECTS.values()) for name in names if name in bulbs}
		self.assertEqual(placed, set(curator.VERSION_MATCH))
		# A placement whose bulb only the later script drives names that script as well as the table.
		for device in (*(self.lamps[address] for address in (42, 43, 50, 51, 56, 57, 66)), *(self.solenoids[address] for address in (17, 18, 19, 20, 21, 22, 25))):
			for item in device["spatial"]["placements"]:
				self.assertIn(curator.SCRIPT_SOURCE, item["provenance"]["source_refs"], item["id"])
		illumination = self.solenoids[31]["spatial"]["placements"]
		self.assertEqual(
			{curator.norm(name) for name in curator.GI_REAR_LIGHTS},
			{(item["x"], item["y"]) for item in illumination if curator.SCRIPT_SOURCE in item["provenance"]["source_refs"]},
		)
		self.assertEqual(30, len(illumination))

	def test_only_register_confirmed_and_surrounded_positions_are_validated(self) -> None:
		counts = {"observed": 0, "validated": 0}
		identifiers = set()
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for item in device.get("spatial", {}).get("placements", []):
				identifiers.add(item["id"])
				status = item["provenance"]["status"]
				counts[status] += 1
				self.assertTrue(0 <= item["x"] <= 1 and 0 <= item["y"] <= 1, item["id"])
				names = [name for name in curator.REGISTER["positions"] if curator.position(name) == (item["x"], item["y"]) and (curator.settled(name) or name in curator.MEASURED)]
				self.assertEqual(bool(names), curator.REGISTER_SOURCE in item["provenance"]["source_refs"], item["id"])
				if status == "validated":
					self.assertTrue(any(curator.settled(name) and name not in curator.FOOT_ONLY for name in names), item["id"])
		self.assertEqual({"observed": 39, "validated": 125}, counts)
		self.assertEqual(164, len(identifiers))
		for address in curator.INSERT_LAMPS:
			self.assertEqual("validated", self.lamps[address]["spatial"]["status"], address)
		# The relay's 13 bulbs at drilled holes are settled; the back panel's, Bulb9 and the two long sockets are not.
		illumination = self.solenoids[31]["spatial"]["placements"]
		self.assertEqual(
			{curator.norm(name) for name in curator.GI_BOARD_LIGHTS if name != "Bulb9"},
			{(item["x"], item["y"]) for item in illumination if item["provenance"]["status"] == "validated"},
		)

	def test_positions_beyond_the_controls_keep_the_registers_terms_and_print_them(self) -> None:
		beyond = {name: item["extrapolation"] for name, item in curator.REGISTER["positions"].items() if "extrapolation" in item}
		self.assertEqual({"Bulb10", "coil-bay", "l5", "l6", "outhole-switch", "release-opening", "sw30", "trough-switch"}, set(beyond))
		report = curator.SPATIAL_REPORT_MARKDOWN_PATH.read_text(encoding="utf-8")
		for name, device in (("outhole-switch", self.switches[5]), ("trough-switch", self.switches[25]), ("sw30", self.switches[30]), ("release-opening", self.solenoids[28]), ("coil-bay", self.solenoids[29]), ("l5", self.lamps[5]), ("l6", self.lamps[6]), ("Bulb10", self.solenoids[31])):
			with self.subTest(part=name):
				figures = beyond[name]
				self.assertEqual(2, len(figures["pages"]))
				self.assertIn(f"the two differ by {figures['disagreement']}", device["physical"]["notes"])
				for page, item in figures["pages"].items():
					self.assertIn(str(item["worst_held_out_error"]), device["physical"]["notes"])
					self.assertIn(f"| `{name}` | {page} | {item['beyond_hull']} |", report)

	def test_the_register_refuses_a_read_that_leaves_the_part(self) -> None:
		seed = load(curator.REGISTER_PATH)
		points = {name: curator.norm(name) for name in curator.TABLE_OBJECTS}
		self.assertEqual(126, len(playfield_register.evaluate(seed, points)["positions"]))
		self.assertEqual(0.0125, seed["limit"])
		moved = dict(points)
		moved["l72"] = (points["l72"][0] + 0.05, points["l72"][1])
		with self.assertRaises(Exception):
			playfield_register.evaluate(copy.deepcopy(seed), moved)

	def test_a_position_needs_two_pictures_and_its_own_table_object(self) -> None:
		entry = curator.REGISTER["positions"]["f151"]
		original = entry["checks"]
		self.assertTrue(curator.confirmed("f151"))
		try:
			for checks in ([check for check in original if "object" not in check], [check for check in original if "page" not in check], [{"object": "l24", "offset": 0.0}, *(check for check in original if "page" in check)]):
				entry["checks"] = checks
				self.assertFalse(curator.confirmed("f151"), checks)
		finally:
			entry["checks"] = original

	def test_the_unmeasured_optos_and_the_sign_lamps_stay_open(self) -> None:
		for address in (50, 51, 52):
			self.assertEqual("observed", self.switches[address]["spatial"]["status"])
			self.assertIn("one beam", self.switches[address]["physical"]["notes"])
			self.assertIn("No photograph measures the sensor", self.switches[address]["physical"]["notes"])
		self.assertEqual(2, len(self.switches[52]["spatial"]["placements"]))
		without = [item["binding"]["device"] for item in self.definition["inputs"] + self.definition["outputs"] if "spatial" not in item]
		self.assertEqual(set(curator.SIGN_LAMPS), set(without))
		report = load(curator.SPATIAL_REPORT_PATH)
		self.assertEqual(len(without), len(report["omitted_bindings"]))
		self.assertEqual({f"f{address}" for address in curator.SIGN_LAMPS}, {entry["object"] for entry in report["visual_references"]})
		for blocker in report["blockers"]:
			self.assertIn("Resolution path:", blocker)

	def test_placements_follow_the_bound_objects(self) -> None:
		for device, names in (
			(self.switches[21], ("sw21",)), (self.switches[35], ("sw35",)), (self.switches[52], ("sw52", "sw52a")),
			(self.solenoids[7], ("sw35",)), (self.solenoids[10], ("sw21",)), (self.solenoids[16], ("fur1", "fur2")),
			(self.solenoids[17], ("Flasher24B6",)), (self.solenoids[18], ("Flasher24B4",)), (self.solenoids[19], ("Flasher24B3",)),
			(self.solenoids[20], ("Flasher24B5",)), (self.solenoids[21], ("Flasher24B2",)), (self.solenoids[22], ("Flasher24B7",)),
			(self.solenoids[23], ("l122",)), (self.solenoids[24], ("f151",)), (self.solenoids[25], ("Flasher24B1",)),
			(self.lamps[66], ("LedS", "LedD")), (self.lamps[56], ("Bulb56",)), (self.lamps[72], ("l72",)),
		):
			with self.subTest(device=device["id"]):
				self.assertEqual([curator.norm(name) for name in names], self.points(device))
		for device, names in (
			(self.switches[5], ("outhole-switch",)), (self.switches[25], ("trough-switch",)), (self.switches[31], ("slot-31",)), (self.solenoids[28], ("release-opening",)), (self.solenoids[29], ("coil-bay",)),
			(self.switches[15], ("target-15",)), (self.solenoids[6], ("target-15",)), (self.switches[22], ("target-22",)), (self.solenoids[4], ("kicker-left",)), (self.solenoids[5], ("kicker-right",)),
			(self.switches[13], ("sling-left-rear", "sling-left-front")), (self.switches[14], ("sling-right-rear", "sling-right-front")), (self.solenoids[15], ("flash-rear", "flash-side")),
		):
			with self.subTest(device=device["id"]):
				self.assertEqual([curator.position(name) for name in names], self.points(device))
				self.assertEqual("validated", device["spatial"]["status"])
		# A rubber's arm slot lies between its two contacts, and a bank's slot runs under its three targets.
		for coil, switch in ((4, 13), (5, 14)):
			((_, arm),), (rear, front) = self.points(self.solenoids[coil]), self.points(self.switches[switch])
			self.assertLess(rear[1], arm)
			self.assertLess(arm, front[1])
		for coil, targets in ((8, ("sw16", "sw26", "sw36")), (9, ("sw17", "sw27", "sw37"))):
			(point,) = self.points(self.solenoids[coil])
			for axis in range(2):
				self.assertAlmostEqual(sum(curator.norm(name)[axis] for name in targets) / 3, point[axis], delta=0.01)
		# 16 sockets under the board and the back panel's row of 14.
		illumination = self.points(self.solenoids[31])
		self.assertEqual((30, 14), (len(illumination), sum(y == 0 for _, y in illumination)))
		self.assertEqual(30, self.solenoids[31]["physical"]["quantity"])

	def test_replaced_placements_do_not_reuse_their_identifiers(self) -> None:
		identifiers = {item["id"] for device in self.definition["inputs"] + self.definition["outputs"] for item in device.get("spatial", {}).get("placements", [])}
		for device, role in ((self.switches[13], "sensor"), (self.switches[14], "sensor"), (self.solenoids[15], "emitter")):
			self.assertNotIn(f"{device['id']}.{role}", identifiers)
			self.assertLessEqual({f"{device['id']}.{role}.1", f"{device['id']}.{role}.2"}, identifiers)

	def test_wiring_follows_the_playboard_schematic(self) -> None:
		sheet = (curator.EXCERPT_DIRECTORY / "playboard-schematic.md").read_text(encoding="utf-8")
		rows = {}
		for line in sheet.splitlines():
			cells = [cell.strip() for cell in line.strip("|").split("|")]
			if len(cells) > 4 and re.fullmatch(r"A3J[56]-\d+", cells[0]):
				rows[int(cells[2]) + 1] = cells
		self.assertEqual(set(range(1, 33)), set(rows))
		for address, cells in rows.items():
			device = self.solenoids[address]
			with self.subTest(solenoid=address):
				self.assertEqual((cells[0], cells[1]), (device["wiring"]["drive_connection"], device["wiring"]["drive_wire"]))
				if address in range(11, 26):
					self.assertEqual((f"({device['physical']['quantity']})", cells[6].split(",")[0]), (cells[4], device["wiring"]["power_wire"]))
				elif address not in (7, 10, 26, 27, 30, 31, 32):
					self.assertEqual((f"(A-{device['physical']['part_number']})", device["wiring"]["power_wire"]), (cells[3].split(",")[0], cells[5].split(",")[0]))
		# The board prints 16570 at both up-kicker holes, against the sheet's A-5195.
		self.assertEqual(("16570", "16570"), tuple(self.solenoids[address]["physical"]["part_number"] for address in (7, 10)))
		self.assertEqual({"(A-5195)"}, {rows[address][3] for address in (7, 10)})

	def test_projections_are_disclosed(self) -> None:
		report = load(curator.SPATIAL_REPORT_PATH)
		projected = {(item["group"].rsplit(".", 1)[1], item["address"]) for item in report["projections"]}
		self.assertEqual({("solenoid", 23)} | {("lamp", address) for address in curator.INSERT_LAMPS}, projected)
		for address in curator.INSERT_LAMPS:
			self.assertIn("not the bulb's socket below it", self.lamps[address]["physical"]["notes"])

	def test_the_tables_defects_are_noted_on_devices(self) -> None:
		self.assertIn("vpmNudge.TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		self.assertIn("`vpmNudge.TiltSwitch = 151`", (curator.EXCERPT_DIRECTORY / "script-bindings.md").read_text(encoding="utf-8"))

	def test_every_script_line_a_note_cites_is_in_the_excerpt(self) -> None:
		excerpt = (curator.EXCERPT_DIRECTORY / "script-bindings.md").read_text(encoding="utf-8")
		quoted = {int(number): text for number, text in re.findall(r"^\| (\d+) \| `(.*)` \|$", excerpt, re.M)}
		for address, claim in curator.SCRIPT_WRITERS.items():
			numbers = [int(number) for group in re.findall(r"\(lines? ([^)]*)\)|line (\d+)", claim) for number in re.findall(r"\d+", " ".join(group))]
			with self.subTest(switch=address):
				self.assertTrue(numbers)
				self.assertLessEqual(set(numbers), set(quoted))
				self.assertTrue(any(re.search(rf"(?<!\d){address}(?!\d)", quoted[number]) for number in numbers))
		for address, claim in curator.SOLENOID_CALLBACKS.items():
			number = int(re.search(r"\(lines? (\d+)", claim).group(1))
			with self.subTest(solenoid=address):
				self.assertRegex(quoted[number], rf"(?i)solcallback\({address}\)")

	def test_regeneration_refuses_to_replace_an_author_ready_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			stale = Path(temporary) / curator.AUTHOR_READY_PATH.relative_to(ROOT)
			stale.parent.mkdir(parents=True)
			stale.write_bytes(b"{}\n")
			for action in (curator.generate, curator.check):
				with self.assertRaisesRegex(RuntimeError, "refusing to replace the author-ready"):
					action(Path(temporary))
			self.assertEqual(b"{}\n", stale.read_bytes())

	def test_check_refuses_line_ending_drift_in_every_output(self) -> None:
		payloads = curator.outputs()
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			for path, payload in payloads.items():
				target = root / path.relative_to(ROOT)
				target.parent.mkdir(parents=True, exist_ok=True)
				target.write_bytes(payload)
			curator.check(root)
			for path, payload in payloads.items():
				target = root / path.relative_to(ROOT)
				target.write_bytes(payload.replace(b"\n", b"\r\n"))
				with self.subTest(path=path.name), self.assertRaisesRegex(RuntimeError, "drifted"):
					curator.check(root)
				target.write_bytes(payload)

	def test_excerpt_digests_match(self) -> None:
		paths = []
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				path = ROOT / excerpt["path"]
				paths.append(path)
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])
		self.assertEqual(sorted(curator.EXCERPT_DIRECTORY.glob("*")), sorted(paths))
		self.assertEqual("LicenseRef-PinMAME-Old-MAME", self.sources[curator.CORE_SOURCE]["license"])

	def test_table_object_excerpt_matches_the_seed(self) -> None:
		excerpt = (curator.EXCERPT_DIRECTORY / "vpx-table-objects.md").read_text(encoding="utf-8")
		rows = re.findall(r"^\| (\w+) `(\w+)` \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", excerpt, re.M)
		self.assertEqual({name: item["kind"] for name, item in curator.TABLE_OBJECTS.items()}, {name: kind for kind, name, *_ in rows})
		for _, name, x, y, normal_x, normal_y in rows:
			item = curator.TABLE_OBJECTS[name]
			self.assertEqual((item["x"], item["y"], *curator.norm(name)), (float(x), float(y), float(normal_x), float(normal_y)), name)

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {item["id"] for item in catalog["drivers"] if item.get("machine_id") != curator.MACHINE_ID and re.search(r"\d|_", item["id"]) and len(item["id"]) >= 5}
		texts = [curator.DEFINITION_PATH, ROOT / curator.KNOWLEDGE_PATH, *curator.EXCERPT_DIRECTORY.glob("*.md")]
		for path in texts:
			self.assertEqual(set(), set(re.findall(r"\b[a-z0-9_]+\b", path.read_text(encoding="utf-8"))) & foreign, path.name)


class SurfNSafariRetainedEvidenceTests(unittest.TestCase):
	def root(self, variable: str) -> Path:
		value = os.environ.get(variable)
		if not value:
			self.skipTest(f"{variable} not configured")
		return Path(value)

	def digest(self, path: Path) -> str:
		return hashlib.sha256(path.read_bytes()).hexdigest()

	def test_table_objects_match_the_retained_table(self) -> None:
		root = self.root("PINMAME_VPX_SOURCES_ROOT")
		curator.verify_retained_table(root)
		original = curator.TABLE_OBJECTS["sw51"]["x"]
		curator.TABLE_OBJECTS["sw51"]["x"] = original + 1
		try:
			with self.assertRaisesRegex(RuntimeError, "sw51"):
				curator.verify_retained_table(root)
		finally:
			curator.TABLE_OBJECTS["sw51"]["x"] = original

	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence

		self.assertEqual(canonical_bytes(surf_n_safari_runtime_evidence.build(root)), curator.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_runs_refuse_a_ball_coil_out_of_order(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		checks = {
			"gameplay": evidence.gameplay, "tilt": evidence.tilt, "multiball-plunge-made": lambda run: evidence.multiball(run, True),
			"multiball-plunge-missed": lambda run: evidence.multiball(run, False),
		}

		def events(run, kind, number, state):
			return [index for index, event in enumerate(run.data["events"]) if (event["event"], event.get("number"), event.get("state")) == (kind, number, state)]

		for name, check in checks.items():
			for mutation in ("serve before 25", "no serve after 25", "release at the plunger", "step only"):
				run = evidence.Run(root / evidence.RUNTIME_RELATIVE, name)
				check(run)
				rows = run.data["events"]
				if mutation == "serve before 25":
					rows.insert(events(run, "switch", 25, 1)[-1], {"event": "solenoid", "number": 28, "state": 1, "time_s": 0.0})
				elif mutation == "no serve after 25":
					del rows[events(run, "solenoid", 28, 1)[-1]]
				elif mutation == "release at the plunger":
					rows.insert(events(run, "switch", 30, 0)[-1], {"event": "solenoid", "number": 7, "state": 1, "time_s": 0.0})
				else:
					run.data["steps"][2]["transitions"]["solenoids"].append({"number": 28, "states": [1, 0]})
				with self.subTest(run=name, mutation=mutation), self.assertRaisesRegex(RuntimeError, "in the order|disagree on the ball coils"):
					check(run)

	def test_the_made_plunge_run_refuses_a_release_moved_to_an_earlier_step(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		run = evidence.Run(root / evidence.RUNTIME_RELATIVE, "multiball-plunge-made")
		steps = {step["step"]: step["transitions"]["solenoids"] for step in run.data["steps"]}
		(moved,) = [item for item in steps[34] if item["number"] == 10]
		steps[34].remove(moved)
		steps[31].append(moved)
		with self.assertRaisesRegex(RuntimeError, "disagree on the ball coils"):
			evidence.multiball(run, True)

	def test_the_spare_switch_run_refuses_another_switch_or_score(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		def another_switch(run):
			run.step("spare switch 40")["switch"] = 39

		def another_score(run):
			run.text("spare switch 40")[0] = "2S,OOO"

		def lost_score(run):
			run.text("spare switch 41")[0] = "OOO"

		def another_frame(run):
			events = run.data["events"]
			first = next(index for index, event in enumerate(events) if event["event"] == "switch" and event["number"] == 40)
			(after, *_) = [event for event in events[first:] if event["event"] == "display" and event["index"] == 0 and "2" in event["text"]]
			after["segments"] = [after["segments"][-1] if segment and position == after["text"].index("2") else segment for position, segment in enumerate(after["segments"])]
			after["text"] = after["text"].replace("2", "O")

		for change, message in ((another_frame, "among the spares"), (another_switch, "pulsed 39"), (another_score, "the score reads"), (lost_score, "the score is incomplete")):
			run = evidence.Run(root / evidence.RUNTIME_RELATIVE, "spare-switches")
			evidence.spare_switches(run)
			change(run)
			with self.subTest(change=change.__name__), self.assertRaisesRegex(RuntimeError, message):
				evidence.spare_switches(run)

	def test_the_coil_test_refuses_a_q_relay_that_only_rises(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		run = evidence.Run(root / evidence.RUNTIME_RELATIVE, "solenoids")
		evidence.q_relay_in_the_coil_test(run)
		(item,) = [item for item in run.step("credit button: fire solenoid step 31")["transitions"]["solenoids"] if item["number"] == 32]
		item["states"] = [1]
		with self.assertRaisesRegex(RuntimeError, "the Q relay went"):
			evidence.q_relay_in_the_coil_test(run)

	def test_the_missed_plunge_run_refuses_a_third_serve(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		for label in ("plunge missed: top right rollover 31", "left pop bumper 10", "two balls in play", "ball rolls into the trough"):
			run = evidence.Run(root / evidence.RUNTIME_RELATIVE, "multiball-plunge-missed")
			evidence.multiball(run, False)
			run.step(label)["transitions"]["solenoids"].append({"number": 28, "states": [1, 0]})
			with self.subTest(step=label), self.assertRaisesRegex(RuntimeError, "a third ball was served|disagree on the ball coils"):
				evidence.multiball(run, False)

	def test_the_multiball_runs_refuse_a_drain_without_a_kick(self) -> None:
		root = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		import surf_n_safari_runtime_evidence as evidence

		for name in ("multiball-plunge-made", "multiball-plunge-missed"):
			run = evidence.Run(root / evidence.RUNTIME_RELATIVE, name)
			drain = [step for step in run.data["steps"] if step["label"] == "wait for the outhole coil 29"][-1]
			drain["transitions"]["solenoids"] = []
			with self.subTest(run=name), self.assertRaisesRegex(RuntimeError, "a drained ball was not kicked|disagree on the ball coils"):
				evidence.multiball(run, name.endswith("made"))

	def test_the_register_photographs_are_the_retained_ones(self) -> None:
		review, tables = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"), self.root("PINMAME_VPX_SOURCES_ROOT")
		pages = load(curator.REGISTER_PATH)["pages"]
		self.assertEqual(14, len(pages))
		for name, page in pages.items():
			image = page["image"]
			payload = ((tables if name == "drawing" else review) / image["path"]).read_bytes()
			with self.subTest(page=name):
				self.assertEqual(image["sha256"], hashlib.sha256(payload).hexdigest())
				size = (int.from_bytes(payload[16:20], "big"), int.from_bytes(payload[20:24], "big")) if payload.startswith(b"\x89PNG") else jpeg_size(payload)
				self.assertEqual((image["width"], image["height"]), size)

	def test_the_other_machines_photographs_match_the_cited_digests(self) -> None:
		photos = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / curator.MACHINES_DIRECTORY
		self.assertEqual(curator.MACHINES_MANIFEST_SHA256, self.digest(photos / "manifest.json"))
		self.assertEqual(curator.SCHEMATIC_SHA256, self.digest(photos / curator.SCHEMATIC_FILENAME))
		excerpt = (curator.EXCERPT_DIRECTORY / "undersides.md").read_text(encoding="utf-8")
		rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|", excerpt, re.M)
		self.assertEqual(9, len(rows))
		for name, digest in rows:
			with self.subTest(photo=name):
				self.assertEqual(digest, self.digest(photos / name))

	def test_retained_photographs_match_the_cited_digests(self) -> None:
		photos = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT") / curator.PHOTO_DIRECTORY
		self.assertEqual(curator.PHOTO_MANIFEST_SHA256, self.digest(photos / "manifest.json"))
		self.assertEqual(curator.IPDB_PAGE_SHA256, self.digest(photos / "ipdb-2461/machine-page.html"))
		self.assertEqual(curator.CARD_SHA256, self.digest(photos / "ipdb-2461/image-16.jpg"))
		self.assertEqual(curator.SETUP_CARD_SHA256, self.digest(photos / "pinside-gallery/470_84b2e294be17.jpg"))
		excerpt = (curator.EXCERPT_DIRECTORY / "owner-photographs.md").read_text(encoding="utf-8")
		rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|", excerpt, re.M)
		legends = (curator.EXCERPT_DIRECTORY / "underside-legends.md").read_text(encoding="utf-8")
		rows += [(f"pinside-gallery/{name}", digest) for name, digest in re.findall(r"(470_\w+\.jpg)`[^`]*?SHA-256\s+`([0-9a-f]{64})`", legends)]
		self.assertEqual(11, len(rows))
		for name, digest in rows:
			with self.subTest(photo=name):
				self.assertEqual(digest, self.digest(photos / name))

	def test_retained_rule_sheet_and_script_library_match(self) -> None:
		manuals = self.root("PINMAME_MANUALS_ROOT")
		self.assertEqual(curator.RULE_SHEET_SHA256, self.digest(manuals / "by-machine" / curator.MACHINE_ID / "rules/surfnsafari.txt"))
		review = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		self.assertEqual(curator.VPM_LIBRARY_SHA256, self.digest(review / "vpm-script-libs/gts3.vbs"))


if __name__ == "__main__":
	unittest.main()

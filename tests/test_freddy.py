"""Fail-closed tests for the Gottlieb Freddy: A Nightmare on Elm Street (1994) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Lamp Matrix, Relay & Solenoid and Switch
Matrix tests for names and addresses, its scripted games for behaviour, pinned PinMAME's gts3.c and gts3games.c for the
numbering and the flipper copy, the known-working script for bindings and a scan and photographs of real playfields for positions. A regression
names the fact that broke.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_freddy as curator  # noqa: E402
import freddy_register as register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "freddy-a-nightmare-on-elm-street-1994.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "freddy-a-nightmare-on-elm-street-1994.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.freddy-a-nightmare-on-elm-street.1994"
DRIVERS = {"freddy", "freddy4"}
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}
WIDTH, HEIGHT = 952, 2150
# The objects each placed address takes its points from, written out independently of the curator's tables.
COIL_OBJECTS = {
	1: ["Bumper1"], 2: ["Bumper2"], 3: ["LeftSlingShot"], 4: ["RightSlingShot"], 5: ["sw14"], 6: ["sw15"], 7: ["kickback"], 8: ["claw"], 9: ["sw25"], 10: ["Door02"],
	11: ["Door01"], 12: ["sw21"], 13: ["subwayExit"], 14: ["sw20"], 15: ["JawP"], 16: ["sw27"], 17: ["FLaneL", "FLaneL1"], 18: ["Flasherbase2"], 19: ["F18L"],
	20: ["Flasherbase1"], 21: ["Flash21a", "Flash21b"], 22: ["Flash22"], 23: ["F25L"], 24: ["sw1100"], 25: ["glove"], 28: ["BallRelease"], 29: ["Drain"],
	31: [
		"GILeft4", "GILeft5", "GILeft10", "GIRight1", "GILeft1", "GILeft3", "GIRight2", "GIRight3GIB", "GILeft2", "GILeft001", "GIRight4", "GISlingL02", "GISlingR02", "GISlingL01",
		"GISlingR01", "GISlingL03", "GISlingR03",
	],
}
SWITCH_OBJECTS = {
	10: ["Bumper1"], 11: ["Bumper2"], 12: ["LeftSlingShot"], 13: ["RightSlingShot"], 22: ["BallRelease"], 23: ["Drain"], 24: ["sw1100"], 26: ["sw16"], 34: ["sw1100"],
	80: ["subwayExit"], 94: ["SW94"], 95: ["SW95"], 100: ["SubwayEnter"], 104: ["SW104"], 105: ["SW105"], 110: ["sw1100"],
}
LEDS = range(3, 8)
METER = (*range(103, 108), *range(113, 118))
OPEN_LAMPS = (*LEDS, 76, 77)
OPEN_SWITCHES = (12, 13, 17, 22, 23, 24, 25, 26, 34, 37, 90)
OPEN_COILS = (7, 8, 9, 15, 18, 20, 21, 22, 23, 28, 29)
OPEN_GI = (3, 4, 5, 7, 8, 10, 11, 12, 13, 16, 17)
FLASHER_CYCLE = (23, 22, 20, 21, 19, 18, 17)
GAMES = ("boiler", "gameplay", "gates", "glove", "multiball", "saves", "tilt")


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def note_pairs(note: str) -> dict[int, str]:
	"""Parse the "a = b; c = d." list a run note ends with."""
	body = note.split("Address = name: ", 1)[1].split(". No SWITCH line", 1)[0].rstrip(".")
	return {int(key): value for key, _, value in (item.partition(" = ") for item in body.split("; "))}


def edges(note: str) -> list[tuple[int, bool, float]]:
	"""Every timed solenoid edge a run note lists, as (address, on, seconds)."""
	body = note.split("timed from the start of the run: ", 1)[1]
	return [(int(number), state == "on", float(time)) for number, state, time in re.findall(r"(\d+) (on|off) at ([0-9.]+) s", body)]


def steps(note: str) -> dict[str, list[int]]:
	"""The solenoids that rose in each step of a run note, by the step's label."""
	body = note.split("Steps: ", 1)[1].split(" Solenoid edges of ", 1)[0]
	found = re.findall(r"(?:^|; )\d+ ([^;]+?): solenoids rising (none|\[[0-9, ]*\])", body)
	return {label: [] if rising == "none" else json.loads(rising) for label, rising in found}


def allowed(rules: list[dict]) -> set[int]:
	values: set[int] = set()
	for rule in rules:
		values |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
	return values


class FreddyDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"]}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(curator.RUNTIME_EVIDENCE_PATH)["runtime"]["observations"]
		cls.runs = {name: run.get("note", "") for name, run in cls.runtime["runs"].items()}
		cls.points = curator.normalized_points()
		cls.seed = register.load()
		cls.result = register.measure(cls.seed, cls.points)
		cls.confirmed = register.places(cls.result)
		cls.placements = {
			placement["id"]: placement for device in cls.definition["inputs"] + cls.definition["outputs"]
			for placement in (device.get("spatial") or {}).get("placements", [])
		}

	def test_curator_reproduces_every_artifact(self) -> None:
		curator.check(ROOT)

	def test_definition_validates_and_keeps_only_spatial_open(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual((948, "744", "GRzB7-MD8ld"), tuple(self.definition["machine"][key] for key in ("ipdb_id", "model_number", "opdb_id")))

	def test_both_drivers_are_claimed_and_share_every_name(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertEqual("freddy", drivers["freddy4"].get("clone_of"))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(DRIVERS, {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curator.MACHINE_ID})
		self.assertIn("(Install 4 Balls) / Game #744/3", self.runs["nvram-init"])
		self.assertIn("GPROM CHECKSUM-AA3C", self.runs["nvram-init"])
		note = self.runs["freddy4-service-tests"]
		self.assertIn("has the same number, name and public address as in freddy.", note)
		self.assertIn("GPROM CHECKSUM-CC76", note)
		self.assertIn("CC76", drivers["freddy4"]["variant_notes"])

	def test_every_profile_address_is_enumerated_once(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(PROFILE_PATH)["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 4: the profile's auxiliary lamps 120-127 do not exist on this machine.
		self.assertEqual(groups["pinmame.output.lamp"] - set(range(120, 128)), set(self.lamps))
		self.assertEqual(len(self.definition["inputs"]), len(self.switches))
		self.assertEqual(len(self.definition["outputs"]), len(self.solenoids) + len(self.lamps))

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		body = self.runs["solenoids"].split("public solenoid: name: ", 1)[1].split(". Also rising", 1)[0]
		rows = [re.fullmatch(r"(\d+) = (\d+): (.+)", item) for item in body.split("; ")]
		names = {int(row.group(2)): row.group(3) for row in rows}
		self.assertEqual([(number, number + 1) for number in range(32)], [(int(row.group(1)), int(row.group(2))) for row in rows])
		self.assertEqual(names, curator.ROM_COIL_NAMES)
		for address, name in names.items():
			self.assertIn(f"\"{name}\"", self.solenoids[address]["physical"]["notes"])
		self.assertEqual({27: "optional"}, {a: o["availability"] for a, o in self.solenoids.items() if o["availability"] != "used"})

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["lamp-matrix"])
		self.assertEqual(MATRIX, set(pairs))
		for address, name in pairs.items():
			with self.subTest(address=address):
				self.assertEqual(curator.ROM_LAMP_NAMES[address], name)
				self.assertEqual("unused" if "NOT USED" in name else "used", self.lamps[address]["availability"])
				self.assertIn(name, self.lamps[address]["physical"]["notes"])

	def test_switch_names_follow_the_switch_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["switch-matrix"])
		for address, name in pairs.items():
			with self.subTest(address=address):
				if "NOT USED" in name:
					self.assertEqual("unused", self.switches[address]["availability"])
				else:
					self.assertEqual(curator.ROM_SWITCH_NAMES[address], name)
					self.assertEqual("optional" if address < 4 else "used", self.switches[address]["availability"])
				self.assertIn(name, self.switches[address]["physical"]["notes"])
		self.assertIn("ALL SWITCHES OPEN", self.runs["switch-matrix"])
		named = {address for address, device in self.switches.items() if address in MATRIX and device["availability"] != "unused"}
		self.assertEqual({a for a, name in pairs.items() if "NOT USED" not in name} | {4}, named)
		self.assertEqual({a for a, name in pairs.items() if "OPTO" in name}, {a for a, s in self.switches.items() if s["physical"].get("switch_type") == "opto"})

	def test_every_fitted_physical_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] in ("used", "optional"):
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))

	def test_flipper_buttons_are_copied_into_81_and_82(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-82"), ("switch.flipper-column-143", "switch.matrix-81")}, relationships)
		for address, button in ((81, 143), (82, 141)):
			self.assertIn(f"Drive {button}.", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})
		for button, outputs in (("left flipper button 143", [47, 48]), ("right flipper button 141", [45, 46])):
			self.assertRegex(self.runs["gameplay"], rf"{button} in play: solenoids rising [^;]+, synthetic flipper outputs {re.escape(str(outputs))}")

	def test_relays_flashers_and_led_lamps(self) -> None:
		self.assertEqual({25, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual({24}, {a for a, o in self.solenoids.items() if o["kind"] == "motor"})
		self.assertEqual(set(range(17, 24)), {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})
		self.assertEqual({45, 46, 47, 48}, {a for a, o in self.solenoids.items() if o["kind"] == "virtual"})
		self.assertEqual(set(LEDS), {a for a, lamp in self.lamps.items() if "strobed LED" in lamp["physical"]["notes"]})
		self.assertEqual(set(LEDS), {a for a, name in curator.ROM_LAMP_NAMES.items() if "LED)" in name})
		self.assertNotIn("quantity", self.solenoids[31]["physical"])

	def test_the_flasher_cycle_separates_the_two_flashers_the_script_swaps(self) -> None:
		turn = self.runs["multiball"].split("the first turn: ", 1)[1]
		self.assertEqual(FLASHER_CYCLE, tuple(int(number) for number in re.findall(r"(\d+) at [0-9.]+ s", turn)))
		excerpt = (EXCERPTS / "machine-photographs.md").read_text(encoding="utf-8")
		self.assertIn("The ROM drives 22, 20, 21, 19, 18, 17 and 23 in this order", excerpt)
		self.assertEqual("GLOVE FLIPPER 67", curator.ROM_COIL_NAMES[18])
		self.assertEqual("POP BUMPER 67", curator.ROM_COIL_NAMES[19])
		# 18 is the dome on the left wall and 19 the insert beside the lower bumper.
		self.assertEqual(self.points["Flasherbase2"], self.at(18))
		self.assertEqual(self.points["F18L"], self.at(19))
		for address in (18, 19):
			self.assertIn("the wrong way round", self.solenoids[address]["physical"]["notes"])

	def at(self, coil: int) -> tuple[float, float]:
		(placement,) = self.solenoids[coil]["spatial"]["placements"]
		return placement["x"], placement["y"]

	def test_the_boiler_door_stops_at_its_end_switches(self) -> None:
		timeline = edges(self.runs["boiler"])
		motor = [edge for edge in timeline if edge[0] == 24]
		self.assertEqual([True, False] * 4 + [True], [on for _, on, _ in motor])
		rising = steps(self.runs["boiler"])
		self.assertIn(24, rising["start"])
		self.assertEqual([], rising["door open, motor at rest"])
		self.assertIn(24, rising["the boiler door motor (24) runs"])
		self.assertIn(24, rising["the boiler door motor (24) runs again"])
		self.assertEqual("motor", self.solenoids[24]["kind"])
		for address in (24, 34):
			self.assertEqual("microswitch", self.switches[address]["physical"]["switch_type"])

	def test_the_head_spits_the_ball_with_its_jaw_open(self) -> None:
		timeline = edges(self.runs["gameplay"])
		kick = next(time for address, on, time in timeline if (address, on) == (13, True))
		jaw = min((edge[2] for edge in timeline if edge[:2] == (15, True)), key=lambda time: abs(time - kick))
		self.assertAlmostEqual(kick, jaw, delta=0.01)
		self.assertEqual([13, 15], steps(self.runs["multiball"])["the ROM kicks the head upkicker opto (13)"])

	def test_multiball_opens_the_gate_and_kicks_the_second_ball_out(self) -> None:
		first = {edge[:2]: edge[2] for edge in reversed(edges(self.runs["multiball"]))}
		self.assertLess(first[11, True], first[9, True])
		self.assertLess(first[9, True], first[11, False])
		self.assertEqual([9], steps(self.runs["multiball"])["the ROM kicks the ball out of the shooter lane (9)"])
		for name in ("gates", "glove", "saves"):
			self.assertNotIn(9, {address for value in steps(self.runs[name]).values() for address in value}, name)

	def test_the_claw_and_the_kick_save_fire_only_while_lit(self) -> None:
		rising = steps(self.runs["saves"])
		self.assertNotIn(8, rising["claw save button 7, claw not lit"])
		self.assertIn(8, rising["claw save button 7, claw lit"])
		self.assertIn(7, rising["left outlane 102, kick save lit"])
		self.assertNotIn(7, rising["left outlane 102 again"])

	def test_the_glove_flipper_relay_follows_the_bottom_left_upkicker(self) -> None:
		relay = [edge[2] for edge in edges(self.runs["glove"]) if edge[0] == 25]
		self.assertEqual(4, len(relay))
		for on, off in zip(relay[::2], relay[1::2]):
			self.assertTrue(2 < off - on < 5.2)
		self.assertIn(25, steps(self.runs["glove"])["the ROM turns on the glove flipper relay (25)"])

	def test_the_combo_opens_the_top_left_gate(self) -> None:
		self.assertIn(10, steps(self.runs["gates"])["top right target 105 hit by the captive ball"])
		opened = {edge[1]: edge[2] for edge in edges(self.runs["gates"]) if edge[0] == 10}
		self.assertAlmostEqual(3.8, opened[False] - opened[True], delta=0.1)

	def test_a_tilt_takes_the_third_pulse_and_leaves_the_relay_31_off(self) -> None:
		rising = steps(self.runs["tilt"])
		self.assertNotIn(1, rising["top pop bumper 10 while tilted"])
		self.assertNotIn(3, rising["left kicking rubber 12 while tilted"])
		timeline = edges(self.runs["tilt"])
		self.assertEqual([True, False, True], [edge[1] for edge in timeline if edge[0] == 32])
		self.assertNotIn(31, {edge[0] for edge in timeline})
		self.assertIn('tilt switch -7, third: solenoids rising none; display "TILT"', self.runs["tilt"])

	def test_no_game_fires_the_outputs_described_as_silent(self) -> None:
		for name in GAMES:
			rising = {address for label, value in steps(self.runs[name]).items() for address in value if not re.search("attract|outhole switch 23 closed", label)}
			self.assertTrue(rising, name)
			self.assertEqual(set(), rising & {26, 27, 30, 31}, name)
		self.assertIn("No game run fired it", self.solenoids[30]["physical"]["notes"])

	def test_the_freddy_meter_has_no_published_position(self) -> None:
		for address in METER:
			self.assertEqual("used", self.lamps[address]["availability"])
			self.assertNotIn("spatial", self.lamps[address])
			self.assertIn("no position is published", self.lamps[address]["physical"]["notes"])

	def test_every_placement_is_at_its_bound_object(self) -> None:
		def at(name: str) -> tuple[float, float]:
			_, x, y = curator.TABLE_POINTS[name]
			return (round(x / WIDTH, 6), round(y / HEIGHT, 6))

		expected: dict[str, tuple[float, float]] = {}

		def add(prefix: str, names: list[str]) -> None:
			for index, name in enumerate(names, 1):
				expected[prefix if len(names) == 1 else f"{prefix}.{index}"] = at(name)

		for address, device in self.switches.items():
			if address in MATRIX and address > 7 and device["availability"] == "used" and address not in (81, 82):
				add(f"switch.matrix-{address}.sensor", SWITCH_OBJECTS.get(address, [f"sw{address}"]))
		for address, names in COIL_OBJECTS.items():
			add(f"{self.solenoids[address]['id']}.{'emitter' if 17 <= address <= 23 or address == 31 else 'effect'}", names)
		for address, device in self.lamps.items():
			if device["availability"] == "used" and address not in METER and address != 1:
				add(f"lamp.matrix-{address}.emitter", [f"Amp{address - 2}" if address in LEDS else f"l{address}"])
		self.assertEqual(expected, {name: (placement["x"], placement["y"]) for name, placement in self.placements.items()})
		for device in self.definition["inputs"] + self.definition["outputs"]:
			if device["availability"] in ("used", "optional") and device["kind"] != "virtual" and device["id"] not in {f"lamp.matrix-{n}" for n in METER} and "placements" not in device["spatial"]:
				self.assertEqual("cabinet_or_service", device["spatial"]["reason"], device["id"])

	def test_no_placed_object_lies_off_the_playfield(self) -> None:
		self.assertEqual(set(), {name for name, (_, x, y) in curator.TABLE_POINTS.items() if not (0 <= x <= WIDTH and 0 <= y <= HEIGHT)})

	def test_only_these_placements_stay_open(self) -> None:
		for name, placement in self.placements.items():
			self.assertEqual("validated" if name in self.confirmed else "observed", placement["provenance"]["status"], name)
			self.assertEqual(name in self.confirmed, curator.PHOTOGRAPH_SOURCE in placement["provenance"]["source_refs"], name)
		self.assertEqual({
			*(f"switch.matrix-{a}.sensor" for a in OPEN_SWITCHES), *(f"lamp.matrix-{a}.emitter" for a in OPEN_LAMPS),
			*(f"{self.solenoids[a]['id']}.{'emitter' if 18 <= a <= 23 else 'effect'}" for a in OPEN_COILS if a != 21),
			*(f"{self.solenoids[21]['id']}.emitter.{n}" for n in (1, 2)), *(f"device.tilt-relay-t.emitter.{n}" for n in OPEN_GI),
		}, set(self.placements) - set(self.confirmed))

	def test_every_measured_part_is_enclosed_and_compared_with_its_own_object(self) -> None:
		for name, item in self.result["positions"].items():
			with self.subTest(name=name):
				self.assertTrue(item["enclosed"])
				(compared,) = [check["object"] for check in item["checks"] if "object" in check]
				placement = self.placements[name]
				self.assertEqual((placement["x"], placement["y"]), self.points[compared])
				# A real playfield shows it, to both readers or on two machines.
				pages = {item["page"], *(check["page"] for check in item["checks"] if "page" in check)}
				real = pages - {"picture", "picture-second"}
				self.assertTrue(real)
				self.assertTrue(len({page.removesuffix("-second") for page in real}) > 1 or {"scan", "scan-second"} <= real)
		for coil, part in register.FOLLOWS.items():
			self.assertEqual(*[(self.placements[name]["x"], self.placements[name]["y"]) for name in (coil, part)])

	def test_the_register_refuses_moved_reads_and_objects(self) -> None:
		def refused(message: str, change) -> None:
			seed, moved = copy.deepcopy(self.seed), dict(self.points)
			change(seed, moved)
			with self.assertRaisesRegex(ValueError, message):
				register.measure(seed, moved)

		def move_object(name: str, by: float):
			def change(seed, moved) -> None:
				moved[name] = (moved[name][0] + by, moved[name][1])
			return change

		refused("matrix-17", move_object("l17", 0.04))
		refused("matrix-21", move_object("sw21", 0.03))
		refused("matrix-103", move_object("sw103", 0.03))
		refused("pop-bumper-flasher", move_object("F18L", 0.03))

		def one_reader(seed, moved) -> None:
			position = seed["positions"]["lamp.matrix-53.emitter"]
			position["checks"] = [check for check in position["checks"] if check.get("page") != "scan-second"]

		refused("matrix-53.emitter: neither a second reader nor a second machine", one_reader)

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 14", self.switches[-7]["physical"]["notes"])
		self.assertIn("a defect of that table", self.solenoids[31]["physical"]["notes"])
		excerpt = (EXCERPTS / "script-bindings.md").read_text(encoding="utf-8")
		for line in ("vpmNudge.TiltSwitch = 14", 'SolCallback(31) = "vpmNudge.SolGameOn"', 'SolCallback(32) ="solGOR"', 'SolCallback(18) = "Solflash18"', "`f18.state = 1`", "`.Balls = 3`"):
			self.assertIn(line, excerpt)

	def test_the_table_object_excerpt_matches_every_placement(self) -> None:
		rows: dict[str, set[tuple[float, float]]] = {}
		for line in (EXCERPTS / "vpx-table-objects.md").read_text(encoding="utf-8").splitlines():
			cells = [cell.strip() for cell in line.strip("|").split("|")]
			if len(cells) == 7 and "`" in cells[1]:
				for address in cells[0].split(", "):
					rows.setdefault(address, set()).add((float(cells[5]), float(cells[6])))
		for device in self.definition["inputs"] + self.definition["outputs"]:
			group, address = device["binding"]["group"].rsplit(".", 1)[1], device["binding"]["device"]
			points = {(p["x"], p["y"]) for p in (device.get("spatial") or {}).get("placements", [])}
			if points and address != 31:
				self.assertEqual(rows[f"{group} {address}"], points, device["id"])

	def test_regeneration_refuses_to_replace_an_author_ready_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			stale = root / curator.STALE_DEFINITION_PATH.relative_to(ROOT)
			stale.parent.mkdir(parents=True)
			stale.write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to replace the author-ready"):
				curator.generate(root)
			self.assertEqual(b"{}\n", stale.read_bytes())

	def test_excerpt_digests_match(self) -> None:
		paths = set()
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				path = ROOT / excerpt["path"]
				paths.add(path)
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])
		self.assertEqual(set(EXCERPTS.glob("*.md")), paths)

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {d["id"] for d in catalog["drivers"] if d["id"] not in DRIVERS and re.search(r"\d|_", d["id"]) and len(d["id"]) >= 5}
		for path in (DEFINITION_PATH, KNOWLEDGE_PATH, *EXCERPTS.glob("*.md")):
			text = path.read_text(encoding="utf-8")
			self.assertEqual(set(), set(re.findall(r"\b[a-z0-9_]+\b", text)) & foreign, path.name)
			for name in ("Gladiators", "Wipe Out", "Mario", "Street Fighter"):
				self.assertNotIn(name, text)


class FreddyRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import freddy_runtime_evidence as runtime
		from pinmame_game_defs.jsonio import canonical_bytes

		root = runtime.working_root()
		if not (root / runtime.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Freddy runs are not present under this review-artifacts root")
		self.assertEqual(canonical_bytes(runtime.build(root)), curator.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_described_timings_are_in_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import freddy_runtime_evidence as runtime

		directory = runtime.working_root() / runtime.RUNTIME_RELATIVE / "runs"
		if not directory.is_dir():
			self.skipTest("retained Freddy runs are not present under this review-artifacts root")

		def timeline(name: str) -> list[tuple[str, int, int, float]]:
			events = load(directory / f"freddy-{name}.json")["events"]
			return [(e["event"], e["number"], int(e["state"]), e["time_s"]) for e in events if e["event"] in ("switch", "solenoid")]

		def after(events: list, kind: str, number: int, state: int, start: float = 0.0) -> float:
			return next(time for event, found, value, time in events if (event, found, value) == (kind, number, state) and time > start)

		# The motor stops as the awaited end switch closes: 24 in attract mode, 34 in play.
		for name in ("boiler", "multiball", "tilt"):
			events = timeline(name)
			for end, start in ((24, 0.0), (34, after(events, "switch", 94, 1))):
				closed = after(events, "switch", end, 1, start)
				self.assertTrue(0 < after(events, "solenoid", 24, 0, closed) - closed < 0.08, (name, end))
		# The nightmare begins with the boiler trough opto and shuts the door after 16 to 18 s.
		for name in ("boiler", "multiball"):
			events = timeline(name)
			began = after(events, "switch", 100, 1)
			self.assertLess(after(events, "solenoid", 28, 1, began) - began, 0.1)
			self.assertTrue(16 < after(events, "solenoid", 24, 1, began) - began < 18.5, name)
		events = timeline("boiler")
		shut = after(events, "solenoid", 24, 0, after(events, "switch", 100, 1))
		self.assertAlmostEqual(1.6, after(events, "solenoid", 24, 1, shut) - shut, delta=0.1)
		# The outhole coil follows 0.8 s after the ball release.
		released = after(events, "solenoid", 28, 0)
		self.assertAlmostEqual(0.8, after(events, "solenoid", 29, 1, released) - released, delta=0.05)

	def test_the_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 2 or not (roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY).is_dir() or not (roots["vpx-sources"] / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("the retained Freddy photographs or table are not present")
		directory = roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curator.PHOTOGRAPH_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		for entry in json.loads(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((directory / entry["path"]).read_bytes()).hexdigest(), entry["path"])
		register.verify_images(register.load(), roots)

	def test_the_cited_pages_are_retained(self) -> None:
		value = os.environ.get("PINMAME_MANUALS_ROOT")
		path = Path(value or ".") / "by-machine" / curator.MACHINE_ID / "ipdb" / "ipdb-948.html"
		if not value or not path.is_file():
			self.skipTest("the retained Freddy IPDB page is not present")
		self.assertEqual(curator.IPDB_PAGE_SHA256, hashlib.sha256(path.read_bytes()).hexdigest())
		self.assertEqual(curator.RULE_SHEET_SHA256, hashlib.sha256(path.with_name("ipdb-948-rulesheet.html").read_bytes()).hexdigest())

	def test_placements_match_the_retained_table(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value or not (Path(value) / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Freddy table is not present")
		root = Path(value).expanduser().resolve()
		curator.verify_retained_table(root)
		kind, x, y = curator.TABLE_POINTS["sw21"]
		original = dict(curator.TABLE_POINTS)
		curator.TABLE_POINTS["sw21"] = (kind, x + 1.0, y)
		try:
			with self.assertRaisesRegex(RuntimeError, "sw21"):
				curator.verify_retained_table(root)
		finally:
			curator.TABLE_POINTS.update(original)


if __name__ == "__main__":
	unittest.main()

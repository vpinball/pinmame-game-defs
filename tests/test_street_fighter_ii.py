"""Fail-closed tests for the Gottlieb Street Fighter II (1993) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Lamp Matrix, Relay & Solenoid and Switch
Matrix tests for names and addresses, its scripted games for behaviour, pinned PinMAME's gts3.c and gts3games.c for the
numbering and the flipper copy, the manual for wiring and quantities, the known-working script for bindings, and photographs of a
machine and the manual's playfield drawing for positions. A regression names the fact that broke.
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

import curate_street_fighter_ii as curator  # noqa: E402
import street_fighter_ii_register as register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "street-fighter-ii-1993.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "street-fighter-ii-1993.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.street-fighter-ii.1993"
DRIVERS = {"sfight2", "sfight2a", "sfight2b"}
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}
WIDTH, HEIGHT = 952, 2162
# The objects each placed address takes its points from, written out independently of the curator's tables.
COIL_OBJECTS = {
	1: ["Bumper1"], 2: ["LeftSlingShot"], 3: ["RightSlingShot"], 4: ["sw33"], 5: ["sw34"], 6: ["Diverter1"], 7: ["Diverter2"], 8: ["LeftRampUp"],
	9: ["RightRampUp"], 10: ["sw13"], 11: ["sw14"], 14: ["CarP"], **{n: [f"F{n}"] for n in range(15, 24)}, 24: ["RightFlipper1"],
	25: ["SpinningFlipper"], 28: ["sw31o"], 29: ["sw21"], 31: [f"gi{n:02d}" for n in range(1, 15)],
}
SWITCH_OBJECTS = {10: ["Bumper1"], 11: ["LeftSlingShot"], 12: ["RightSlingShot"], 15: ["CarP"], 31: ["sw31a"], 81: ["CarP"]}
WHITE_INSERTS = (17, 22, 23, 26, 27, 34, 37, 42, 45, 47, 52, 53)
LAMP_OBJECTS = {
	0: "l0", **{n: f"l{n:02d}" for n in (2, 3, 4, 5, 7)}, 6: "L06", 57: "L57", **{n: f"l{n}a" for n in WHITE_INSERTS}, **{n: f"L{n}" for n in range(61, 68)},
}
OPEN_LAMPS = (*range(2, 8), 37, 60)
OPEN_SWITCHES = (11, 12, 13, 14, 15, 21, 31, 32, 80, 81, 90, 92, 100, 101, 102, 110, 111, 112, 114, 116)
OPEN_COILS = (*range(8, 12), 14, 16, 17, 18, 20, 22, 23, 28, 29)
# What the manual's playfield drawing settles.
DRAWN_LAMPS = (27, 36, 42, 53, 55, 56, *range(61, 68))
DRAWN_SWITCHES = (20, 22, 30, 91, 93, 113)
DRAWN_COILS = (2, 3, 6, 7, 15, 21, 24, 25)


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


class StreetFighterIiDefinitionTests(unittest.TestCase):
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
		self.assertEqual((2403, "735", "G5BYQ-MQdBV"), tuple(self.definition["machine"][key] for key in ("ipdb_id", "model_number", "opdb_id")))

	def test_all_three_drivers_are_claimed_and_share_every_name(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertEqual({"sfight2"}, {key for key, driver in drivers.items() if driver["physical_compatibility"] == "identical"})
		self.assertEqual(DRIVERS - {"sfight2"}, {key for key, driver in drivers.items() if driver.get("clone_of") == "sfight2"})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(DRIVERS, {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curator.MACHINE_ID})
		self.assertIn("(Install 4 Balls) / Game #735", self.runs["nvram-init"])
		for clone, checksum in (("sfight2a", "A48E"), ("sfight2b", "9FEF")):
			note = self.runs[f"{clone}-service-tests"]
			self.assertIn("has the same number, name and public address as in sfight2", note)
			self.assertIn(f"GPROM CHECKSUM-{checksum}", note)
			self.assertIn(f"GPROM CHECKSUM-{checksum}", drivers[clone]["variant_notes"])

	def test_every_profile_address_is_enumerated_once(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(PROFILE_PATH)["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		self.assertEqual(groups["pinmame.output.lamp"], set(self.lamps))
		# hw.lampCol = 5: the auxiliary driver board's outputs exist on this machine.
		self.assertEqual(MATRIX | set(range(120, 128)), set(self.lamps))
		for address in range(120, 128):
			self.assertEqual(("flasher", "backbox"), (self.lamps[address]["kind"], self.lamps[address]["physical"]["location"]))
			self.assertIn(f"{address - 120} = {address}", self.runs["aux-drivers"])
		self.assertEqual(len(self.definition["inputs"]), len(self.switches))
		self.assertEqual(len(self.definition["outputs"]), len(self.solenoids) + len(self.lamps))

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		body = self.runs["solenoids"].split("public solenoid: name: ", 1)[1].rstrip(".")
		rows = [re.fullmatch(r"(\d+) = (\d+): (.+)", item) for item in body.split("; ")]
		names = {int(row.group(2)): row.group(3) for row in rows}
		self.assertEqual([(number, number + 1) for number in range(32)], [(int(row.group(1)), int(row.group(2))) for row in rows])
		self.assertEqual(names, curator.ROM_COIL_NAMES)
		for address, name in names.items():
			self.assertIn(f"\"{name}\"", self.solenoids[address]["physical"]["notes"])
		self.assertEqual({12: "unused", 13: "unused", 27: "optional"}, {a: o["availability"] for a, o in self.solenoids.items() if o["availability"] != "used"})

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["lamp-matrix"])
		self.assertEqual(MATRIX, set(pairs))
		for address, name in pairs.items():
			with self.subTest(address=address):
				self.assertEqual(curator.ROM_LAMP_NAMES[address], name)
				self.assertEqual("unused" if "SPARE" in name else "used", self.lamps[address]["availability"])
				self.assertIn(name, self.lamps[address]["physical"]["notes"])

	def test_switch_names_follow_the_switch_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["switch-matrix"])
		for address, name in pairs.items():
			with self.subTest(address=address):
				if "SPARE" in name:
					self.assertEqual("unused", self.switches[address]["availability"])
				else:
					self.assertEqual(curator.ROM_SWITCH_NAMES[address], name)
					self.assertEqual("optional" if address < 4 else "used", self.switches[address]["availability"])
				self.assertIn(name, self.switches[address]["physical"]["notes"])
		self.assertIn("ALL SWITCHES OPEN", self.runs["switch-matrix"])
		named = {address for address, device in self.switches.items() if address in MATRIX and device["availability"] != "unused"}
		self.assertEqual({a for a, name in pairs.items() if "SPARE" not in name} | {4}, named)
		self.assertEqual({a for a, name in pairs.items() if "OPTO" in name}, {a for a, s in self.switches.items() if s["physical"].get("switch_type") == "opto"})

	def test_every_fitted_physical_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] in ("used", "optional"):
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))

	def test_flipper_buttons_are_copied_into_82_and_83(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-83"), ("switch.flipper-column-143", "switch.matrix-82")}, relationships)
		for address, button in ((82, 143), (83, 141)):
			self.assertIn(f"Drive {button}.", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})
		for button, outputs in (("left flipper button 143", [47, 48]), ("right flipper button 141", [45, 46])):
			self.assertRegex(self.runs["gameplay"], rf"{button} in play: solenoids rising [^;]+, synthetic flipper outputs {re.escape(str(outputs))}")

	def test_relays_flashers_and_led_lamps(self) -> None:
		self.assertEqual({24, 25, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual(set(range(15, 24)), {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})
		self.assertEqual({45, 46, 47, 48}, {a for a, o in self.solenoids.items() if o["kind"] == "virtual"})
		self.assertEqual(set(range(61, 68)), {a for a, lamp in self.lamps.items() if "strobed LED" in lamp["physical"]["notes"]})
		self.assertNotIn("quantity", self.solenoids[31]["physical"])
		self.assertIn("(15) #44 lamps of the playboard illumination and (12) of the lightstrip", self.solenoids[31]["physical"]["notes"])
		self.assertEqual({1}, {self.solenoids[a]["physical"]["quantity"] for a in range(15, 24)})
		self.assertEqual([2] * 7 + [1], [self.lamps[a]["physical"]["quantity"] for a in range(120, 128)])

	def test_the_manual_and_the_rom_disagree_on_the_ball_count(self) -> None:
		self.assertIn("| 53 | Steel Ball, 1-1/16\" Diameter (5) | 21864 |", (EXCERPTS / "parts-list.md").read_text(encoding="utf-8"))
		for text in (self.switches[31]["physical"]["notes"], KNOWLEDGE_PATH.read_text(encoding="utf-8")):
			self.assertRegex(text, r"Install 4 Balls|Four balls")
			self.assertRegex(text, r"parts list (counts|has) five")

	def test_the_inner_bracelet_target_pays_twice_the_value(self) -> None:
		inner, outer = self.runs["bracelet-inner"], self.runs["bracelet-outer"]
		shown = {
			name: [int(value.replace(",", "")) for value in re.findall(r"HIT BRACELET TARGET FOR / ([0-9,]+)", note)]
			for name, note in (("inner", inner), ("outer", outer))
		}
		# The countdown stood at about 4.6 million when the target was hit.
		self.assertEqual([4_600_000, 9_040_000], shown["inner"])
		self.assertEqual([4_600_000, 4_520_000], shown["outer"])
		self.assertIn("9,143,000", inner)
		self.assertIn("4,533,000", outer)
		self.assertEqual("Inner Bracelet Target", self.switches[20]["label"])
		self.assertEqual("Outer Bracelet Target", self.switches[30]["label"])
		for address in (20, 30):
			self.assertIn("CENTER PIN DOUBLE VALUE", self.switches[address]["physical"]["notes"])

	def test_the_car_crunch_uses_the_tilt_relay_and_the_flipper_relay(self) -> None:
		timeline = edges(self.runs["car"])
		first = {edge[:2]: edge[2] for edge in reversed(timeline)}
		self.assertLess(first[32, False], first[24, True])
		self.assertLess(first[31, True], first[24, True])
		self.assertLess(first[24, False], first[31, False])
		rising = steps(self.runs["car"])
		for number in range(1, 5):
			self.assertEqual([15], rising[f"car hit 15, hit {number}"])
		self.assertEqual([14], rising["car smashed, second 1"])
		kicks = [edge[2] for edge in timeline if edge[:2] == (4, True)]
		self.assertEqual(2, len(kicks))
		self.assertAlmostEqual(2.0, kicks[1] - kicks[0], delta=0.1)

	def test_wire_ramp_optos_open_the_plunger_gates(self) -> None:
		rising = steps(self.runs["gameplay"])
		self.assertIn(6, rising["left wire ramp opto 91"])
		self.assertIn(7, rising["center wire ramp opto 101"])
		self.assertIn(9, rising["center wire ramp opto 101"])
		self.assertFalse({6, 7} & set(rising["right wire ramp opto 111"]))

	def test_the_spinning_flipper_rests_while_the_right_flap_is_raised(self) -> None:
		for name in ("gameplay", "shots", "multiball"):
			state, since, both, raised = {9: False, 25: False}, 0.0, 0.0, 0.0
			for address, on, time in edges(self.runs[name]):
				both += time - since if state[9] and state[25] else 0
				raised += time - since if state[9] else 0
				since = time
				if address in state:
					state[address] = on
			self.assertGreater(raised, 15, name)
			self.assertLess(both / raised, 0.07, name)

	def test_multiball_releases_the_second_ball_at_the_choice(self) -> None:
		rising = steps(self.runs["multiball"])
		self.assertEqual([9, 28, 32], rising["right flipper button 141 chooses Multiball"])
		self.assertIn("Defeated M.Bison / You have defeated 2", self.runs["multiball"])

	def test_a_tilt_takes_the_third_pulse(self) -> None:
		rising = steps(self.runs["tilt"])
		self.assertEqual([False, False, True, False], [31 in rising[f"tilt switch -7 pulse {n}"] for n in range(1, 5)])
		self.assertIn(1, rising["pop bumper 10 before the tilt"])
		for label, coil in (("pop bumper 10 after the tilt", 1), ("left kicking rubber 11 after the tilt", 2)):
			self.assertNotIn(coil, rising[label])
		timeline = {edge[:2]: edge[2] for edge in edges(self.runs["tilt"]) if edge[0] == 31}
		self.assertAlmostEqual(1.0, timeline[31, False] - timeline[31, True], delta=0.05)

	def test_no_game_fires_the_outputs_described_as_silent(self) -> None:
		for name in ("bracelet-inner", "bracelet-outer", "car", "fighter", "gameplay", "multiball", "shots", "tilt", "upkickers"):
			rising = {address for value in steps(self.runs[name]).values() for address in value}
			self.assertTrue(rising, name)
			self.assertEqual(set(), rising & {12, 13, 26, 27, 30}, name)
		self.assertIn("No game run fired it", self.solenoids[30]["physical"]["notes"])

	def test_every_placement_is_at_its_bound_object(self) -> None:
		def at(name: str) -> tuple[float, float]:
			_, x, y = curator.TABLE_POINTS[name]
			return (round(x / WIDTH, 6), round(y / HEIGHT, 6))

		expected: dict[str, tuple[float, float]] = {}

		def add(prefix: str, names: list[str]) -> None:
			for index, name in enumerate(names, 1):
				expected[prefix if len(names) == 1 else f"{prefix}.{index}"] = at(name)

		for address, device in self.switches.items():
			if address in MATRIX and address > 6 and device["availability"] == "used" and address not in (82, 83):
				add(f"switch.matrix-{address}.sensor", SWITCH_OBJECTS.get(address, [f"sw{address}"]))
		for address, names in COIL_OBJECTS.items():
			add(f"{self.solenoids[address]['id']}.{'emitter' if 15 <= address <= 23 or address == 31 else 'effect'}", names)
		for address, device in self.lamps.items():
			if device["availability"] == "used" and address < 100 and address != 1:
				add(f"lamp.matrix-{address}.emitter", [LAMP_OBJECTS.get(address, f"l{address}")])
		self.assertEqual(expected, {name: (placement["x"], placement["y"]) for name, placement in self.placements.items()})
		for device in self.definition["inputs"] + self.definition["outputs"]:
			if device["availability"] in ("used", "optional") and device["kind"] != "virtual" and "placements" not in device["spatial"]:
				self.assertEqual("cabinet_or_service", device["spatial"]["reason"], device["id"])

	def test_no_placed_object_lies_off_the_playfield(self) -> None:
		self.assertEqual(set(), {name for name, (_, x, y) in curator.TABLE_POINTS.items() if not (0 <= x <= WIDTH and 0 <= y <= HEIGHT)})

	def test_only_these_placements_stay_open(self) -> None:
		def names(switches, lamps, coils) -> set[str]:
			return {
				*(f"switch.matrix-{a}.sensor" for a in switches), *(f"lamp.matrix-{a}.emitter" for a in lamps),
				*(f"{self.solenoids[a]['id']}.{'emitter' if 15 <= a <= 23 else 'effect'}" for a in coils),
			}

		drawn = names(DRAWN_SWITCHES, DRAWN_LAMPS, DRAWN_COILS)
		self.assertEqual(set(), drawn & set(self.confirmed))
		for name, placement in self.placements.items():
			self.assertEqual("validated" if name in drawn or name in self.confirmed else "observed", placement["provenance"]["status"], name)
			self.assertEqual(name in self.confirmed, curator.PHOTOGRAPH_SOURCE in placement["provenance"]["source_refs"], name)
			self.assertEqual(name in drawn, curator.DRAWING_SOURCE in placement["provenance"]["source_refs"], name)
		self.assertEqual(
			names(OPEN_SWITCHES, OPEN_LAMPS, OPEN_COILS) | {f"device.tilt-relay-t.emitter.{n}" for n in range(3, 15)},
			set(self.placements) - set(self.confirmed) - drawn,
		)

	def test_every_measured_part_is_enclosed_and_compared_with_its_own_object(self) -> None:
		for name, item in self.result["positions"].items():
			with self.subTest(name=name):
				self.assertTrue(item["enclosed"])
				(compared,) = [check["object"] for check in item["checks"] if "object" in check]
				placement = self.placements[name]
				self.assertEqual((placement["x"], placement["y"]), self.points[compared])
				# Both readers marked it on at least one photograph.
				pages = {item["page"], *(check["page"] for check in item["checks"] if "page" in check)}
				self.assertTrue(any({page, f"{page}-second"} <= pages for page in pages))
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

		refused("matrix-17", move_object("l17a", 0.03))
		refused("matrix-33", move_object("sw33", 0.03))
		refused("matrix-103", move_object("sw103", 0.03))
		refused("left-flipper-flasher", move_object("F19", 0.03))

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		excerpt = (EXCERPTS / "script-bindings.md").read_text(encoding="utf-8")
		self.assertIn("20 from sw30", self.switches[20]["physical"]["notes"])
		for line in ("vpmNudge.TiltSwitch = 151", "Controller.Switch(82)", "Sub sw20_Hit` · `vpmTimer.PulseSw 30", "Sub sw30_Hit` · `vpmTimer.PulseSw 20"):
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
			for name in ("Gladiators", "Wipe Out", "Mario"):
				self.assertNotIn(name, text)


class StreetFighterIiRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import street_fighter_ii_runtime_evidence as runtime
		from pinmame_game_defs.jsonio import canonical_bytes

		root = runtime.working_root()
		if not (root / runtime.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Street Fighter II runs are not present under this review-artifacts root")
		self.assertEqual(canonical_bytes(runtime.build(root)), curator.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 2 or not (roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY).is_dir() or not (roots["vpx-sources"] / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("the retained Street Fighter II photographs or table are not present")
		directory = roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curator.PHOTOGRAPH_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		for entry in json.loads(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((directory / entry["path"]).read_bytes()).hexdigest(), entry["path"])
		register.verify_images(register.load(), roots)

	def test_the_cited_document_is_retained(self) -> None:
		value = os.environ.get("PINMAME_MANUALS_ROOT")
		path = Path(value or ".") / "by-machine" / curator.MACHINE_ID / "ipdb" / "ipdb-2403.html"
		if not value or not path.is_file():
			self.skipTest("the retained Street Fighter II IPDB page is not present")
		self.assertEqual(curator.IPDB_PAGE_SHA256, hashlib.sha256(path.read_bytes()).hexdigest())

	def test_placements_match_the_retained_table(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value or not (Path(value) / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Street Fighter II table is not present")
		root = Path(value).expanduser().resolve()
		curator.verify_retained_table(root)
		kind, x, y = curator.TABLE_POINTS["sw32"]
		original = dict(curator.TABLE_POINTS)
		curator.TABLE_POINTS["sw32"] = (kind, x + 1.0, y)
		try:
			with self.assertRaisesRegex(RuntimeError, "sw32"):
				curator.verify_retained_table(root)
		finally:
			curator.TABLE_POINTS.update(original)


if __name__ == "__main__":
	unittest.main()

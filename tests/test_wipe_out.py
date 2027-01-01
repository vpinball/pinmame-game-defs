"""Fail-closed tests for the Gottlieb Wipe Out (1993) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Lamp Matrix, Relay & Solenoid and Switch
Matrix tests for names and addresses, its scripted games for behaviour, pinned PinMAME's gts3.c and gts3games.c for the
numbering and the flipper copy, and the known-working script for bindings. A regression names the fact that broke.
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

import curate_wipe_out  # noqa: E402
import wipe_out_register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "wipe-out-1993.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "wipe-out-1993.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.wipe-out.1993"
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}
# The object each placed address takes its point from, written out independently of the curator's tables.
COIL_OBJECTS = {
	1: "Bumper1", 2: "Bumper3", 3: "Bumper2", 4: "LeftSlingShot", 5: "RightSlingShot", 6: "RightTopSlingShot", 7: "GateF1", 8: "BRubber",
	9: "BRubber", 10: "sw35", 13: "BL2", 14: "Bumper1", 15: "Bumper3", 16: "Bumper2", 17: "L117", 18: "Dome2", 19: "Dome3", 20: "Dome4",
	21: "Dome1", 22: "L122", 25: "PulegiaSL", 28: "Ballrelease", 29: "Drain",
}
SWITCH_OBJECTS = {10: "Bumper1", 11: "Bumper3", 12: "Bumper2", 13: "LeftSlingShot", 14: "RightSlingShot", 15: "RightTopSlingShot", 24: "Drain", 34: "Ballrelease"}
# What the manual's playfield drawing settles.
DRAWN = {
	*(f"lamp.matrix-{a}.emitter" for a in (77, 100, 101)), "switch.matrix-11.sensor", "switch.matrix-102.sensor", "device.center-pop-bumper-coil.effect",
	"device.center-pop-bumper-flasher.emitter", "device.left-kicking-rubber-coil.effect", "device.right-kicking-rubber-coil.effect",
}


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
	found = re.findall(r"(?:^|; )\d+ (.+?): solenoids rising (none|\[[0-9, ]*\])", body)
	return {label: [] if rising == "none" else json.loads(rising) for label, rising in found}


def allowed(rules: list[dict]) -> set[int]:
	values: set[int] = set()
	for rule in rules:
		values |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
	return values


class WipeOutDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"]}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(curate_wipe_out.RUNTIME_EVIDENCE_PATH)["runtime"]["observations"]
		cls.runs = {name: run.get("note", "") for name, run in cls.runtime["runs"].items()}
		cls.seed, cls.result = curate_wipe_out.measured()
		cls.cameras = wipe_out_register.load(wipe_out_register.CAMERAS)
		cls.confirmed = wipe_out_register.places(cls.result)
		cls.placements = {
			placement["id"]: placement for device in cls.definition["inputs"] + cls.definition["outputs"]
			for placement in (device.get("spatial") or {}).get("placements", [])
		}

	def test_curator_reproduces_every_artifact(self) -> None:
		curate_wipe_out.check(ROOT)

	def test_definition_validates_and_keeps_only_spatial_open(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual({"platform": "pinmame.gts3", "hardware_generation": "0x20000000000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual((2799, "738", "G5w3q-MQYr0"), tuple(self.definition["machine"][key] for key in ("ipdb_id", "model_number", "opdb_id")))

	def test_both_drivers_are_claimed(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual({"wipeout": "identical", "wipeouta": "compatible"}, {key: driver["physical_compatibility"] for key, driver in drivers.items()})
		self.assertEqual("wipeout", drivers["wipeouta"]["clone_of"])
		self.assertIn("not run here", drivers["wipeouta"]["variant_notes"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(set(drivers), {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curate_wipe_out.MACHINE_ID})
		self.assertIn("Game #738/2", self.runs["nvram-init"])

	def test_every_profile_address_is_enumerated_once_and_there_is_no_aux_board(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(PROFILE_PATH)["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 4: the profile's auxiliary lamps 120-127 do not exist on this machine.
		self.assertEqual(groups["pinmame.output.lamp"] - set(range(120, 128)), set(self.lamps))
		self.assertEqual(MATRIX, set(self.lamps))
		self.assertEqual(set(range(1, 33)) | set(range(45, 49)), set(self.solenoids))
		self.assertEqual(len(self.definition["inputs"]), len(self.switches))
		self.assertEqual(len(self.definition["outputs"]), len(self.solenoids) + len(self.lamps))

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		body = self.runs["solenoids"].split("public solenoid: name: ", 1)[1].rstrip(".")
		rows = [re.fullmatch(r"(\d+) = (\d+): (.+)", item) for item in body.split("; ")]
		names = {int(row.group(2)): row.group(3) for row in rows}
		self.assertEqual([(number, number + 1) for number in range(32)], [(int(row.group(1)), int(row.group(2))) for row in rows])
		self.assertEqual(names, curate_wipe_out.ROM_COIL_NAMES)
		for address, name in names.items():
			self.assertIn(f"\"{name}\"", self.solenoids[address]["physical"]["notes"])
		self.assertEqual({12}, {address for address, name in names.items() if name == "(NOT USED)"})
		self.assertEqual({12: "unused", 27: "optional"}, {a: o["availability"] for a, o in self.solenoids.items() if o["availability"] != "used"})

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["lamp-matrix"])
		self.assertEqual(MATRIX, set(pairs))
		for address, name in pairs.items():
			with self.subTest(address=address):
				if name == "(NOT USED)":
					self.assertNotIn(address, curate_wipe_out.ROM_LAMP_NAMES)
					self.assertEqual("unused", self.lamps[address]["availability"])
				else:
					self.assertEqual(curate_wipe_out.ROM_LAMP_NAMES[address], name)
					self.assertEqual("used", self.lamps[address]["availability"])
					self.assertIn(name, self.lamps[address]["physical"]["notes"])

	def test_switch_names_follow_the_switch_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["switch-matrix"])
		self.assertEqual(MATRIX - {4}, set(pairs))
		for address, name in pairs.items():
			with self.subTest(address=address):
				if name == "(NOT USED)":
					self.assertNotIn(address, curate_wipe_out.ROM_SWITCH_NAMES)
					self.assertEqual("unused", self.switches[address]["availability"])
				else:
					self.assertEqual(curate_wipe_out.ROM_SWITCH_NAMES[address], name)
					self.assertEqual("optional" if address < 4 else "used", self.switches[address]["availability"])
		self.assertIn("ALL SWITCHES OPEN", self.runs["switch-matrix"])
		self.assertEqual({80, 100, 110}, {address for address, name in pairs.items() if "(OPTO)" in name})
		self.assertEqual({80, 100, 110}, {address for address, switch in self.switches.items() if switch["physical"].get("switch_type") == "opto"})

	def test_every_fitted_physical_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] in ("used", "optional"):
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))

	def test_flipper_buttons_are_copied_into_81_and_82(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-82"), ("switch.flipper-column-143", "switch.matrix-81")}, relationships)
		for address, button in ((81, 143), (82, 141)):
			self.assertIn(f"cannot be driven directly, because a host write here is overwritten on the next update. Drive {button}.", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})

	def test_relays_flashers_and_led_lamps(self) -> None:
		self.assertEqual({25, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual(set(range(14, 25)), {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})
		self.assertEqual({45, 46, 47, 48}, {a for a, o in self.solenoids.items() if o["kind"] == "virtual"})
		for address in (23, 24):
			self.assertEqual(("backbox", 3), (self.solenoids[address]["physical"]["location"], self.solenoids[address]["physical"]["quantity"]))
		self.assertEqual(set(range(12, 18)), {a for a, lamp in self.lamps.items() if "strobed LED" in lamp["physical"]["notes"]})

	def test_the_slalom_run_takes_the_flippers_and_gives_them_back(self) -> None:
		timeline = edges(self.runs["slalom"])
		start = next(i for i, edge in enumerate(timeline) if edge[:2] == (7, False))
		# One whole run, in order: gate and flippers off, gate on and the pin out, four presses, flippers on.
		self.assertEqual(
			[(7, False), (32, False), (7, True), (13, True), (13, False), (8, True), (8, False), (9, True), (9, False), (8, True), (8, False), (9, True), (9, False), (32, True)],
			[edge[:2] for edge in timeline[start:start + 14]],
		)
		times = {index: edge[2] for index, edge in enumerate(timeline[start:start + 14])}
		self.assertAlmostEqual(2.2, times[2] - times[0], delta=0.1)
		self.assertAlmostEqual(0.42, times[4] - times[3], delta=0.01)
		for on in (5, 7, 9, 11):
			self.assertLess(times[on + 1] - times[on], 0.14)
		rising = steps(self.runs["slalom"])
		for button, coil in ((143, 8), (141, 9)):
			held = [value for label, value in rising.items() if f"button {button} held with the ball on the slalom" in label]
			self.assertEqual([[coil], [coil]], held)
		self.assertEqual([], rising["right ramp opto 100"])
		self.assertEqual([32], rising["bottom left slalom rollover 22"])
		self.assertEqual([], [edge for edge in edges(self.runs["ski-lift"]) if edge[0] in (8, 9, 13)])

	def test_the_ski_lift_answers_the_first_and_the_second_ball(self) -> None:
		timeline = edges(self.runs["ski-lift"])
		self.assertEqual(
			[(32, True), (28, True), (28, False), (7, True), (25, True), (28, True), (28, False), (25, False), (7, False), (28, True), (28, False)],
			[edge[:2] for edge in timeline],
		)
		self.assertAlmostEqual(7.5, timeline[7][2] - timeline[4][2], delta=0.1)
		self.assertLess(timeline[5][2] - timeline[4][2], 0.01)
		rising = steps(self.runs["ski-lift"])
		self.assertIn(25, rising["first ball on the ski lift rollover 104"])
		self.assertNotIn(25, rising["second ball on the ski lift rollover 104"])

	def test_the_upkicker_round_uses_both_relays(self) -> None:
		timeline = edges(self.runs["gameplay"])
		start = next(i for i, edge in enumerate(timeline) if edge[:2] == (31, True))
		self.assertEqual([(31, True), (7, False), (11, True), (10, True), (11, False), (26, True), (31, False), (10, False)], [edge[:2] for edge in timeline[start:start + 8]])
		self.assertEqual(
			[(10, True), (8, True), (10, False), (13, True), (8, False), (9, True), (9, False), (25, True), (13, False), (25, False)],
			[edge[:2] for edge in timeline[start + 8:start + 18]],
		)
		self.assertIn("upkicker", self.solenoids[31]["physical"]["notes"])

	def test_a_tilt_takes_the_third_pulse(self) -> None:
		rising = steps(self.runs["tilt"])
		self.assertEqual([[], [], [26, 31], []], [rising[f"tilt switch -7 pulse {n}"] for n in range(1, 5)])
		self.assertEqual([1, 14], rising["top pop bumper 10 before the tilt"])
		self.assertEqual([25], rising["top pop bumper 10 after the tilt"])
		self.assertEqual([], rising["left flipper button 143 after the tilt"])

	def test_no_run_fires_the_outputs_described_as_silent(self) -> None:
		for name in ("gameplay", "ski-lift", "slalom", "tilt"):
			rising = {address for value in steps(self.runs[name]).values() for address in value}
			self.assertEqual(set(), rising & {12, 27, 30}, name)
		self.assertIn("No game run fired it", self.solenoids[30]["physical"]["notes"])
		self.assertEqual("5195", self.solenoids[30]["physical"]["part_number"])

	def test_every_placement_is_at_its_bound_object(self) -> None:
		points = curate_wipe_out.normalized_points()
		expected = {f"switch.matrix-{a}.sensor": points[SWITCH_OBJECTS.get(a, f"sw{a}")] for a in curate_wipe_out.ROM_SWITCH_NAMES if a > 6 and a not in (81, 82)}
		for address, name in COIL_OBJECTS.items():
			role = "emitter" if 14 <= address <= 22 else "effect"
			expected[f"{self.solenoids[address]['id']}.{role}"] = points[name]
		targets = [curate_wipe_out.TABLE_POINTS[f"sw{a}"][1:] for a in (7, 17, 27, 37)]
		expected["device.4-bank-drop-target-reset.effect"] = curate_wipe_out.norm(sum(x for x, _ in targets) / 4, sum(y for _, y in targets) / 4)
		expected |= {f"device.tilt-relay-t.emitter.{n}": points[f"GiL{n}"] for n in range(1, 23)}
		expected |= {f"lamp.matrix-{a}.emitter": points[f"l{a}p" if a in (42, 43, 44, 72, 73, 74) else f"l{a}"] for a in curate_wipe_out.ROM_LAMP_NAMES if a != 1}
		self.assertEqual(expected, {name: (placement["x"], placement["y"]) for name, placement in self.placements.items()})
		for device in self.definition["inputs"] + self.definition["outputs"]:
			if device["availability"] in ("used", "optional") and device["kind"] != "virtual" and "placements" not in device["spatial"]:
				self.assertEqual("cabinet_or_service", device["spatial"]["reason"], device["id"])
		self.assertNotIn("quantity", self.solenoids[31]["physical"])

	def test_only_these_placements_stay_open(self) -> None:
		for name, placement in self.placements.items():
			self.assertEqual("validated" if name in self.confirmed or name in DRAWN else "observed", placement["provenance"]["status"], name)
			outside = {curate_wipe_out.SHEET_SOURCE, curate_wipe_out.PHOTOGRAPH_SOURCE} & set(placement["provenance"]["source_refs"])
			self.assertEqual(name in self.confirmed, bool(outside), name)
		self.assertEqual({
			*(f"switch.matrix-{a}.sensor" for a in (7, 13, 14, 15, 16, 17, 23, 24, 25, 26, 27, 33, 34, 36, 37, 80, 85, 100, 103, 104, 105, 110, 112, 113, 115)),
			*(f"lamp.matrix-{a}.emitter" for a in (11, 24, 97)), *(f"device.tilt-relay-t.emitter.{n}" for n in range(2, 23)),
			"device.top-right-kicking-rubber-coil.effect", "device.ski-lift-gate.effect", "device.4-bank-drop-target-reset.effect",
			"device.starting-gate-plunger.effect", "device.ski-lift-motor-relay.effect",
			"device.ball-release.effect", "device.outhole-kicker.effect",
		}, set(self.placements) - set(self.confirmed) - DRAWN)

	def test_parts_beyond_the_controls_rest_on_two_boards(self) -> None:
		beyond = {name: item for name, item in self.result["positions"].items() if not item["enclosed"]}
		self.assertEqual({"lamp.matrix-23.emitter", "lamp.matrix-64.emitter"}, set(beyond))
		for name, item in beyond.items():
			claim = item["extrapolation"]
			self.assertEqual(2, len({self.seed["pages"][key]["board"] for key in claim["pages"]}), name)
			self.assertLessEqual(claim["disagreement"], self.seed["limit"])

	def test_every_measured_part_is_compared_with_its_own_object(self) -> None:
		points = curate_wipe_out.normalized_points()
		by_address = {f"lamp.matrix-{a}.emitter": f"l{a}p" if a in (42, 43, 44, 72, 73, 74) else f"l{a}" for a in curate_wipe_out.ROM_LAMP_NAMES}
		by_address |= {f"switch.matrix-{a}.sensor": SWITCH_OBJECTS.get(a, f"sw{a}") for a in curate_wipe_out.ROM_SWITCH_NAMES}
		by_address |= {f"{self.solenoids[a]['id']}.{role}": name for a, name in COIL_OBJECTS.items() for role in ("effect", "emitter")}
		by_address["device.tilt-relay-t.emitter.1"] = "GiL1"
		for name in self.confirmed:
			compared = curate_wipe_out.compared_object(name, self.seed, self.cameras)
			self.assertEqual(points[by_address[name]], points[compared], name)
		# Parts seen on one machine only are reported and never confirmed.
		self.assertEqual(set(), set(wipe_out_register.SEEN_ONCE) & set(self.confirmed))

	def test_the_register_refuses_moved_reads_and_objects(self) -> None:
		points = curate_wipe_out.normalized_points()

		def refused(message: str, change=lambda seed, cameras, points: None) -> None:
			seed, cameras, moved = copy.deepcopy(self.seed), copy.deepcopy(self.cameras), dict(points)
			change(seed, cameras, moved)
			with self.assertRaisesRegex(ValueError, message):
				wipe_out_register.measure(seed, cameras, moved)

		def move_object(name: str, by: float):
			def change(seed, cameras, moved) -> None:
				x, y = moved[name]
				moved[name] = (x + by, y)
			return change

		def drop_part(seed, cameras, moved) -> None:
			cameras["parts"].pop("bowl target B")

		refused("matrix-37", move_object("l37", 0.03))
		refused("matrix-35", move_object("sw35", 0.03))
		refused("bowl target B", move_object("sw92", 0.04))
		refused("bottom bumper cap", move_object("Bumper2", 0.04))
		refused("matrix-23", lambda seed, *_: seed["positions"]["lamp.matrix-23.emitter"].pop("extrapolation"))
		refused("bowl target B|listed parts", drop_part)

	def test_raised_parts_move_less_than_the_limit(self) -> None:
		self.assertEqual(set(wipe_out_register.RAISED.values()), set(wipe_out_register.MOVED))
		for name, (mixed, worst) in wipe_out_register.MOVED.items():
			self.assertLessEqual(mixed, self.cameras["limit"], name)
			self.assertLessEqual(mixed, worst, name)
		original = dict(wipe_out_register.MOVED)
		wipe_out_register.MOVED["mountain dome"] = (0.021, 0.021)
		try:
			with self.assertRaisesRegex(ValueError, "mountain dome"):
				wipe_out_register.measure(self.seed, self.cameras, curate_wipe_out.normalized_points())
		finally:
			wipe_out_register.MOVED.update(original)

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		self.assertIn("bsTrough holds three", self.switches[24]["physical"]["notes"])
		excerpt = (EXCERPTS / "script-bindings.md").read_text(encoding="utf-8")
		for line in ("`vpmNudge.TiltSwitch = 151`", "`.Balls = 3`", "`If KeyCode = LeftFlipperKey Then Controller.Switch(81) = 1`"):
			self.assertIn(line, excerpt)

	def test_script_lines_cited_for_lamps_and_switches_match_the_excerpt(self) -> None:
		excerpt = (EXCERPTS / "vpx-table-objects.md").read_text(encoding="utf-8")
		rows = {}
		for line in excerpt.splitlines():
			cells = [cell.strip() for cell in line.strip("|").split("|")]
			if len(cells) == 8 and "`" in cells[1]:
				for address in cells[0].split(", "):
					rows.setdefault(address, []).append(cells)
		for address, number in curate_wipe_out.SCRIPT_LAMP_LINES.items():
			((*_, lines),) = rows[f"lamp {address}"]
			self.assertIn(str(number), lines.split(", "), address)
		for name, placement in self.placements.items():
			points = {(float(cells[5]), float(cells[6])) for cells in sum(rows.values(), [])}
			self.assertIn((placement["x"], placement["y"]), points, name)

	def test_regeneration_refuses_to_replace_an_author_ready_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			stale = root / curate_wipe_out.STALE_DEFINITION_PATH.relative_to(ROOT)
			stale.parent.mkdir(parents=True)
			stale.write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to replace the author-ready"):
				curate_wipe_out.generate(root)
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
		own = {"wipeout", "wipeouta"}
		foreign = {d["id"] for d in catalog["drivers"] if d["id"] not in own and re.search(r"\d|_", d["id"]) and len(d["id"]) >= 5}
		for path in (DEFINITION_PATH, KNOWLEDGE_PATH, *EXCERPTS.glob("*.md")):
			text = path.read_text(encoding="utf-8")
			self.assertEqual(set(), set(re.findall(r"\b[a-z0-9_]+\b", text)) & foreign, path.name)
			self.assertNotIn("Gladiators", text)


class WipeOutRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import wipe_out_runtime_evidence
		from pinmame_game_defs.jsonio import canonical_bytes

		root = wipe_out_runtime_evidence.working_root()
		if not (root / wipe_out_runtime_evidence.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Wipe Out runs are not present under this review-artifacts root")
		self.assertEqual(canonical_bytes(wipe_out_runtime_evidence.build(root)), curate_wipe_out.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in wipe_out_register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 3 or not (roots["review-artifacts"] / curate_wipe_out.PHOTOGRAPH_DIRECTORY).is_dir() or not (roots["vpx-sources"] / curate_wipe_out.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("the retained Wipe Out photographs, drawing or table are not present")
		directory = roots["review-artifacts"] / curate_wipe_out.PHOTOGRAPH_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curate_wipe_out.PHOTOGRAPH_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		for entry in json.loads(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((directory / entry["path"]).read_bytes()).hexdigest(), entry["path"])
		wipe_out_register.verify_images(wipe_out_register.load(), roots)
		wipe_out_register.verify_images({"pages": wipe_out_register.load(wipe_out_register.CAMERAS)["photos"]}, roots)

	def test_the_cited_documents_are_retained(self) -> None:
		value = os.environ.get("PINMAME_MANUALS_ROOT")
		directory = Path(value or ".") / "by-machine" / curate_wipe_out.MACHINE_ID
		if not value or not directory.is_dir():
			self.skipTest("the retained Wipe Out documents are not present")
		for name, digest in (
			("ipdb/ipdb-2799.html", curate_wipe_out.IPDB_PAGE_SHA256), ("internet-archive/wo_01.png", curate_wipe_out.SHEET_COVER_SHA256),
			("internet-archive/wo_02.png", curate_wipe_out.SHEET_PLAY_SHA256),
		):
			self.assertEqual(digest, hashlib.sha256((directory / name).read_bytes()).hexdigest(), name)

	def test_placements_match_the_retained_table(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value or not (Path(value) / curate_wipe_out.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Wipe Out table is not present")
		root = Path(value).expanduser().resolve()
		curate_wipe_out.verify_retained_table(root)
		kind, x, y = curate_wipe_out.TABLE_POINTS["sw25"]
		original = dict(curate_wipe_out.TABLE_POINTS)
		curate_wipe_out.TABLE_POINTS["sw25"] = (kind, x + 1.0, y)
		try:
			with self.assertRaisesRegex(RuntimeError, "sw25"):
				curate_wipe_out.verify_retained_table(root)
		finally:
			curate_wipe_out.TABLE_POINTS.update(original)


if __name__ == "__main__":
	unittest.main()

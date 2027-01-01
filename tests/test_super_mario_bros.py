"""Fail-closed tests for the Gottlieb Super Mario Bros. (1992) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Lamp Matrix, Relay & Solenoid and Switch
Matrix tests for names and addresses, its scripted games for behaviour, pinned PinMAME's gts3.c and gts3games.c for the
numbering and the flipper copy, the known-working script for bindings and a bare playfield for positions. A regression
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

import curate_super_mario_bros as curator  # noqa: E402
import super_mario_bros_register as register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "super-mario-bros-1992.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "super-mario-bros-1992.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.super-mario-bros.1992"
DRIVERS = {"smb", "smb1", "smb2", "smb3", "smbv1", "smbv2"}
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}
WIDTH, HEIGHT = 952, 2162
HOLE = (0.0721, 0.6147)
# The objects each placed address takes its points from, written out independently of the curator's tables.
COIL_OBJECTS = {
	1: ["Bumper1"], 2: ["Bumper3"], 3: ["Bumper2"], 4: ["LeftSlingShot"], 5: ["RightSlingShot"], 6: ["sw30"], 7: ["sw30"], 8: ["ballsaver"], 9: ["Plunger"],
	10: ["sw16a"], 11: ["sw26a"], 12: ["sw36"], 17: ["Prim_Dome2"], 18: ["Prim_Dome4"], 19: ["F19"], 20: ["F20", "F20a"], 21: [None], 22: ["Prim_Dome5"],
	23: ["Prim_Dome1", "Prim_Dome6"], 24: ["Prim_Dome3", "Prim_Dome7"], 25: ["Prim_Castle"], 28: ["Slot1"], 29: ["Drain"],
	31: [f"light{n}" for n in range(1, 19)] + [f"bulbcover{n}" for n in range(1, 11)],
}
SWITCH_OBJECTS = {
	10: ["Bumper1"], 11: ["Bumper3"], 12: ["Bumper2"], 13: ["LeftSlingShot"], 14: ["RightSlingShot"], 16: ["sw16a"], 21: ["sw21", "sw21a"], 26: ["sw26a"],
	33: ["Drain"], 34: ["Slot3"],
}
# What the manual's playfield drawing settles.
DRAWN = {
	*(f"lamp.matrix-{a}.emitter" for a in (*range(1, 8), *range(90, 98))), *(f"device.{name}-kicking-rubber-coil.effect" for name in ("left", "right")),
	"switch.matrix-36.sensor", "device.upper-upkicker-coil.effect", "device.castle-motor-relay.effect", "device.left-ramp-flasher.emitter", "device.right-ramp-flasher.emitter",
	"device.upper-center-flashers.emitter.1", "device.upper-right-flashers.emitter.1",
}
LAMP_OBJECTS = {45: "l45a", 46: "l46a", 47: "l47a", 95: "L95"}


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


class SuperMarioBrosDefinitionTests(unittest.TestCase):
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
		self.assertEqual((2435, "733", "GRBzQ-MLO1j"), tuple(self.definition["machine"][key] for key in ("ipdb_id", "model_number", "opdb_id")))

	def test_all_six_drivers_are_claimed_and_only_one_was_run(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertEqual({"smb2"}, {key for key, driver in drivers.items() if driver["physical_compatibility"] == "identical"})
		self.assertEqual(DRIVERS - {"smb"}, {key for key, driver in drivers.items() if driver.get("clone_of") == "smb"})
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(DRIVERS, {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curator.MACHINE_ID})
		self.assertIn("Premier Game #733 / (Install 3 Balls)", self.runs["nvram-init"])

	def test_every_profile_address_is_enumerated_once_and_there_is_no_aux_board(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(PROFILE_PATH)["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 4: the profile's auxiliary lamps 120-127 do not exist on this machine.
		self.assertEqual(groups["pinmame.output.lamp"] - set(range(120, 128)), set(self.lamps))
		self.assertEqual(MATRIX, set(self.lamps))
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
		self.assertEqual({27: "optional"}, {a: o["availability"] for a, o in self.solenoids.items() if o["availability"] != "used"})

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

	def test_flipper_buttons_are_copied_into_45_and_47(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-47"), ("switch.flipper-column-143", "switch.matrix-45")}, relationships)
		for address, button in ((45, 143), (47, 141)):
			self.assertIn(f"Drive {button}.", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})
		for button, outputs in (("left flipper button 143", [47, 48]), ("right flipper button 141", [45, 46])):
			self.assertIn(f"{button} in play: solenoids rising none, synthetic flipper outputs {outputs}", self.runs["gameplay"])

	def test_relays_flashers_and_led_lamps(self) -> None:
		self.assertEqual({25, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual(set(range(13, 25)), {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})
		self.assertEqual({45, 46, 47, 48}, {a for a, o in self.solenoids.items() if o["kind"] == "virtual"})
		for address in range(13, 25):
			pair = curator.ROM_COIL_NAMES[address].endswith("(2)")
			physical = self.solenoids[address]["physical"]
			self.assertEqual(2 if pair else 1, physical["quantity"], address)
			self.assertEqual(address < 17, physical.get("location") == "backbox", address)
		self.assertEqual({*range(1, 8), *range(81, 88)}, {a for a, lamp in self.lamps.items() if "strobed LED" in lamp["physical"]["notes"]})
		self.assertNotIn("quantity", self.solenoids[31]["physical"])

	def test_the_shield_is_raised_only_while_its_switch_is_closed(self) -> None:
		closed, opened = edges(self.runs["awards"]), edges(self.runs["shield"])
		self.assertGreater(sum(edge[:2] == (6, True) for edge in closed), 5)
		self.assertEqual([], [edge for edge in opened if edge[0] == 6])
		first = next(index for index, edge in enumerate(closed) if edge[:2] == (6, True))
		self.assertIn((7, True), [edge[:2] for edge in closed[first:]])

	def test_multiball_serves_the_second_ball_by_itself(self) -> None:
		rising = steps(self.runs["multiball"])
		self.assertEqual([], rising["ball 1 in the left upkicker 16"])
		self.assertEqual([25, 28], rising["the ROM releases ball 2 (28)"])
		self.assertIn(9, rising["ball 2 on the shooter lane rollover 32"])
		self.assertIn(26, rising["lower trough opto 27 in multiball"])
		timeline = edges(self.runs["multiball"])
		release = next(edge for edge in timeline if edge[:2] == (25, True))
		kicks = [edge for edge in timeline if edge[:2] == (10, True)]
		self.assertTrue(kicks and all(edge[2] > release[2] for edge in kicks))

	def test_one_collected_award_blinks_both_relays(self) -> None:
		timeline = [edge for edge in edges(self.runs["shield"]) if edge[0] == 31]
		lengths = [round(off[2] - on[2], 2) for on, off in zip(timeline[::2], timeline[1::2])]
		self.assertEqual(12, len(lengths))
		self.assertAlmostEqual(7.24, lengths[0], delta=0.02)
		self.assertTrue(all(length < 0.2 for length in lengths[1:-1]))
		self.assertAlmostEqual(4.31, lengths[-1], delta=0.02)

	def test_each_upkicker_answers_its_own_switch(self) -> None:
		rising = steps(self.runs["upkickers"])
		for side, coil in (("right", 11), ("left", 10), ("upper", 12)):
			self.assertEqual([coil], [a for a in rising[f"the ROM kicks the {side} upkicker ({coil})"] if a in (10, 11, 12)])
		# The lights go off well before the kick: the playfield for a blink, the lightbox for 5 s.
		timeline = {edge[:2]: edge[2] for edge in edges(self.runs["upkickers"])}
		self.assertAlmostEqual(0.13, timeline[31, False] - timeline[31, True], delta=0.02)
		self.assertAlmostEqual(5.0, timeline[26, False] - timeline[26, True], delta=0.1)
		self.assertAlmostEqual(6.0, timeline[10, True] - timeline[26, True], delta=0.1)
		self.assertEqual([20], rising["lower trough opto 27"])

	def test_a_tilt_takes_the_second_pulse(self) -> None:
		rising = steps(self.runs["tilt"])
		self.assertEqual([[], [26, 31], [], []], [rising[f"tilt switch -7 pulse {n}"] for n in range(1, 5)])
		self.assertIn(1, rising["left pop bumper 10 before the tilt"])
		for label in ("left pop bumper 10 after the tilt", "left kicking rubber 13 after the tilt", "left flipper button 143 after the tilt"):
			self.assertEqual([], rising[label])

	def test_no_game_fires_the_outputs_described_as_silent(self) -> None:
		for name in ("awards", "gameplay", "multiball", "shield", "tilt", "upkickers"):
			rising = {address for value in steps(self.runs[name]).values() for address in value}
			self.assertTrue(rising, name)
			self.assertEqual(set(), rising & {27, 30}, name)
		self.assertIn("No game run fired it", self.solenoids[30]["physical"]["notes"])

	def test_every_placement_is_at_its_bound_object(self) -> None:
		def at(name: str | None) -> tuple[float, float]:
			if name is None:
				return HOLE
			_, x, y = curator.TABLE_POINTS[name]
			return (round(x / WIDTH, 6), round(max(y, 0) / HEIGHT, 6))

		expected: dict[str, tuple[float, float]] = {}

		def add(prefix: str, names: list[str | None]) -> None:
			for index, name in enumerate(names, 1):
				expected[prefix if len(names) == 1 else f"{prefix}.{index}"] = at(name)

		for address, device in self.switches.items():
			if address in MATRIX and address > 6 and device["availability"] == "used" and address not in (45, 47):
				add(f"switch.matrix-{address}.sensor", SWITCH_OBJECTS.get(address, [f"sw{address}"]))
		for address, names in COIL_OBJECTS.items():
			add(f"{self.solenoids[address]['id']}.{'emitter' if 17 <= address <= 24 or address == 31 else 'effect'}", names)
		for address, device in self.lamps.items():
			if device["availability"] == "used" and address < 100 and address != 80:
				add(f"lamp.matrix-{address}.emitter", [LAMP_OBJECTS.get(address, f"l{address}")])
		self.assertEqual(expected, {name: (placement["x"], placement["y"]) for name, placement in self.placements.items()})
		for device in self.definition["inputs"] + self.definition["outputs"]:
			if device["availability"] in ("used", "optional") and device["kind"] != "virtual" and "placements" not in device["spatial"]:
				self.assertEqual("cabinet_or_service", device["spatial"]["reason"], device["id"])

	def test_only_back_panel_objects_lie_off_the_playfield(self) -> None:
		outside = {name for name, (_, x, y) in curator.TABLE_POINTS.items() if not (0 <= x <= WIDTH and 0 <= y <= HEIGHT)}
		self.assertEqual({"Prim_Dome5", "Prim_Dome6", "Prim_Dome7", *(f"bulbcover{n}" for n in range(1, 11))}, outside)
		for name in outside:
			_, x, y = curator.TABLE_POINTS[name]
			self.assertTrue(0 <= x <= WIDTH and -2.2 <= y < 0, name)

	def test_only_these_placements_stay_open(self) -> None:
		for name, placement in self.placements.items():
			self.assertEqual("validated" if name in self.confirmed or name in DRAWN else "observed", placement["provenance"]["status"], name)
			if name != "device.bottom-left-flasher.emitter":
				self.assertEqual(name in self.confirmed, curator.PHOTOGRAPH_SOURCE in placement["provenance"]["source_refs"], name)
		self.assertEqual({
			*(f"switch.matrix-{a}.sensor" for a in (13, 14, 17, 24, 27, 33, 34, 46)), "switch.matrix-21.sensor.1", "switch.matrix-21.sensor.2",
			*(f"lamp.matrix-{a}.emitter" for a in range(81, 88)), *(f"device.tilt-relay-t.emitter.{n}" for n in (1, 11, 13, 14, *range(16, 29))),
			"device.kicksave.effect", "device.shooter.effect", "device.ball-release.effect", "device.outhole-kicker.effect",
			"device.mario-s-cave-flashers.emitter", "device.bottom-left-flasher.emitter", "device.upper-left-flasher.emitter", "device.upper-center-flashers.emitter.2", "device.upper-right-flashers.emitter.2",
			"device.castle-flashers.emitter.1", "device.castle-flashers.emitter.2",
		}, set(self.placements) - set(self.confirmed) - DRAWN)

	def test_every_measured_part_is_enclosed_and_compared_with_its_own_object(self) -> None:
		for name, item in self.result["positions"].items():
			with self.subTest(name=name):
				self.assertTrue(item["enclosed"])
				(compared,) = [check["object"] for check in item["checks"] if "object" in check]
				placement = self.placements[name]
				self.assertEqual((placement["x"], placement["y"]), self.points[compared])
				# Both readers marked it on at least one photograph.
				pages = {check["page"] for check in item["checks"] if "page" in check}
				self.assertTrue(any({f"board-{n}", f"board-{n}-second"} <= pages for n in range(1, 5)))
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

		refused("matrix-37", move_object("l37", 0.03))
		refused("matrix-16", move_object("sw16a", 0.03))
		refused("matrix-30", move_object("sw30", 0.03))
		refused("tilt-relay-t.emitter.5", move_object("light5", 0.03))

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		excerpt = (EXCERPTS / "script-bindings.md").read_text(encoding="utf-8")
		for line in ("vpmNudge.TiltSwitch = 151", "Controller.Switch(45)", "nothing to lamps 80 and 102-117"):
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
			points = {(p["x"], p["y"]) for p in (device.get("spatial") or {}).get("placements", [])} - {HOLE}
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
			for name in ("Gladiators", "Wipe Out"):
				self.assertNotIn(name, text)


class SuperMarioBrosRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import super_mario_bros_runtime_evidence as runtime
		from pinmame_game_defs.jsonio import canonical_bytes

		root = runtime.working_root()
		if not (root / runtime.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Super Mario Bros. runs are not present under this review-artifacts root")
		self.assertEqual(canonical_bytes(runtime.build(root)), curator.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 2 or not (roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY).is_dir() or not (roots["vpx-sources"] / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("the retained Super Mario Bros. photographs or table are not present")
		directory = roots["review-artifacts"] / curator.PHOTOGRAPH_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curator.PHOTOGRAPH_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		for entry in json.loads(manifest)["files"]:
			self.assertEqual(entry["sha256"], hashlib.sha256((directory / entry["path"]).read_bytes()).hexdigest(), entry["path"])
		register.verify_images(register.load(), roots)

	def test_the_cited_document_is_retained(self) -> None:
		value = os.environ.get("PINMAME_MANUALS_ROOT")
		path = Path(value or ".") / "by-machine" / curator.MACHINE_ID / "ipdb" / "ipdb-2435.html"
		if not value or not path.is_file():
			self.skipTest("the retained Super Mario Bros. IPDB page is not present")
		self.assertEqual(curator.IPDB_PAGE_SHA256, hashlib.sha256(path.read_bytes()).hexdigest())

	def test_placements_match_the_retained_table(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value or not (Path(value) / curator.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Super Mario Bros. table is not present")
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

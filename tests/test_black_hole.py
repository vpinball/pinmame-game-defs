"""Fail-closed tests for the Gottlieb Black Hole (1981) definition and the System 80 profile.

The facts worth pinning are the ones a plausible guess gets wrong: the manual's own solenoid list misnumbers every
coil, most playfield mechanisms hang on lamp drivers rather than solenoid drivers, lamps 48-51 are the hardware
inverse of 44-47, the flipper outputs say nothing about which playfield's flippers move, the re-entry gate is open while
its driver is off, all three tilts read as 26, the sound-only drivers are the same machine, and System 80 switch numbers
are strobe*10+return rather than sequential. Each place has a comparison that can fail.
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
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_black_hole as curator  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "author-ready" / "gottlieb" / "black-hole-1981.json"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts80.json"
SCENARIO_DIR = ROOT / "tools" / "harness-scenarios" / "gts80"
DRIVER_IDS = {"blckhole", "blkhole2", "blkholea", "blkhole7", "blkhol7s"}

SWITCH = "pinmame.input.switch"
SOLENOID = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
DIP = "pinmame.input.dip"


def load_json(path: Path) -> dict:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def first_point(device: dict) -> tuple[float, float]:
	placement = device["spatial"]["placements"][0]
	return placement["x"], placement["y"]


def allowed(address: int, rules: list[dict]) -> bool:
	return any(
		(address in rule["values"]) if "values" in rule else rule["minimum"] <= address <= rule["maximum"]
		for rule in rules
	)


class BlackHoleDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.profile = load_json(PROFILE_PATH)
		cls.groups = {group["id"]: group for group in cls.profile["groups"]}
		cls.switches = by_address(cls.definition, "inputs", SWITCH)
		cls.dips = by_address(cls.definition, "inputs", DIP)
		cls.solenoids = by_address(cls.definition, "outputs", SOLENOID)
		cls.lamps = by_address(cls.definition, "outputs", LAMP)

	def test_curator_reproduces_the_definition_seed_and_report(self) -> None:
		built = curator.build()
		self.assertEqual(canonical_bytes(built), DEFINITION_PATH.read_bytes())
		self.assertEqual(DEFINITION_PATH.read_bytes(), curator.SEED_PATH.read_bytes())
		report = curator.build_spatial_report(built)
		self.assertEqual(canonical_bytes(report), curator.SPATIAL_REPORT_PATH.read_bytes())
		self.assertEqual(curator.render_spatial_report(report), curator.SPATIAL_REPORT_MARKDOWN_PATH.read_text(encoding="utf-8"))
		self.assertEqual(curator.KNOWLEDGE_SEED_PATH.read_bytes(), (ROOT / curator.KNOWLEDGE_PATH).read_bytes())

	def test_check_refuses_a_missing_or_changed_knowledge_note(self) -> None:
		import shutil

		with tempfile.TemporaryDirectory() as directory:
			root = Path(directory)
			for path in (curator.DEFINITION_PATH, curator.SEED_PATH, curator.SPATIAL_REPORT_PATH, curator.SPATIAL_REPORT_MARKDOWN_PATH, ROOT / curator.KNOWLEDGE_PATH):
				target = root / path.relative_to(ROOT)
				target.parent.mkdir(parents=True, exist_ok=True)
				shutil.copyfile(path, target)
			curator.check(root)
			note = root / curator.KNOWLEDGE_PATH
			note.write_bytes(note.read_bytes() + b"\n")
			with self.assertRaisesRegex(RuntimeError, "knowledge note"):
				curator.check(root)
			note.unlink()
			with self.assertRaisesRegex(RuntimeError, "knowledge note"):
				curator.check(root)

	def test_identity_and_status(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("gottlieb.black-hole.1981", 307, "668", 1981), (machine["id"], machine["ipdb_id"], machine["model_number"], machine["year"]))
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertFalse((ROOT / "machines" / "partial" / "gottlieb" / "black-hole-1981.json").exists())
		self.assertEqual("pinmame.gts80", self.definition["controller"]["platform"])
		self.assertEqual("0x200000000", self.definition["controller"]["hardware_generation"])

	def test_all_five_drivers_belong_to_this_machine(self) -> None:
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVER_IDS, set(drivers))
		self.assertEqual("compatible", drivers["blkholea"]["physical_compatibility"])
		self.assertEqual("gts80s", drivers["blkholea"]["clone_of"])
		self.assertEqual({"identical"}, {drivers[name]["physical_compatibility"] for name in ("blckhole", "blkhole2")})
		for name in ("blkhole7", "blkhol7s"):
			overrides = {item["target"]: (item["segment_start"], item["width"]) for item in drivers[name]["display_overrides"]}
			self.assertEqual({"display.player-1-score": (2, 7), "display.player-2-score": (9, 7), "display.player-3-score": (22, 7), "display.player-4-score": (29, 7)}, overrides)
		for retired in curator.RETIRED_ARTIFACTS:
			self.assertFalse(retired.exists(), retired)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		owners = {driver["id"]: driver["machine_id"] for driver in catalog["drivers"] if driver["id"] in DRIVER_IDS}
		self.assertEqual({name: "gottlieb.black-hole.1981" for name in DRIVER_IDS}, owners)

	def test_profile_rules_cover_exactly_the_enumerated_addresses(self) -> None:
		for group_id, devices in ((SWITCH, self.switches), (SOLENOID, self.solenoids), (LAMP, self.lamps), (DIP, self.dips)):
			rules = self.groups[group_id]["address_rules"]
			for address in devices:
				self.assertTrue(allowed(address, rules), (group_id, address))
		expected_switches = set(range(-8, 0)) | {10 * row + col for row in range(8) for col in range(8)} | set(range(111, 119))
		self.assertEqual(expected_switches, set(self.switches))
		self.assertEqual(set(range(1, 12)) | {45, 46, 47, 48}, set(self.solenoids))
		self.assertEqual(set(range(64)), set(self.lamps))
		self.assertEqual(set(range(1, 43)), set(self.dips))

	def test_switch_dispositions(self) -> None:
		availability = {address: device["availability"] for address, device in self.switches.items()}
		unused = {address for address, value in availability.items() if value == "unused"}
		self.assertEqual({-8, -7, -6, -5, -3, -2, 36, 44, 45, 46, 54, 55, 56, 57, 63, 64, 65, 66, 67, 73, 74, 75, 76, 77, 111, 113, 115, 116, 117, 118}, unused)
		self.assertNotIn("unknown", availability.values())
		self.assertTrue(self.switches[-1]["normally_closed"])
		used = {address for address, value in availability.items() if value == "used"}
		self.assertEqual({-1}, {address for address in used if self.switches[address]["normally_closed"]})
		self.assertIn("Tilt Switch", self.switches[26]["label"])
		self.assertIn("Black Hole Rollover", self.switches[33]["label"])
		self.assertIn("Track Switch", self.switches[53]["label"])
		self.assertIn("Ball Tube", self.switches[43]["label"])
		self.assertEqual(4, len(self.switches[6]["spatial"]["placements"]))

	def test_solenoids_follow_the_schematics_not_note_a(self) -> None:
		expected = {
			1: ("coil.upper-hole-bank-reset", "used"), 2: ("coil.upper-black-bank-reset", "used"),
			3: ("coil.coin-counter-left-chute", "optional"), 4: ("coil.coin-counter-right-chute", "optional"),
			5: ("coil.lower-yellow-bank-reset", "used"), 6: ("coil.lower-white-bank-reset", "used"),
			7: ("coil.coin-counter-center-chute", "optional"), 8: ("coil.knocker", "used"), 9: ("coil.outhole-kicker", "used"),
			10: ("virtual.game-on", "used"), 11: ("virtual.tilt-relay-state", "used"),
		}
		self.assertEqual(expected, {address: (self.solenoids[address]["id"], self.solenoids[address]["availability"]) for address in range(1, 12)})
		self.assertIn("A3J4-7", self.solenoids[1]["wiring"]["drive_connection"])
		self.assertIn("A3J4-8", self.solenoids[9]["wiring"]["drive_connection"])

	def test_lamp_drivers_that_drive_coils_and_relays(self) -> None:
		kinds = {address: (self.lamps[address]["kind"], self.lamps[address]["id"]) for address in (0, 1, 2, 8, 9, 12, 13, 14, 15, 16, 17, 18)}
		self.assertEqual({
			0: ("relay", "relay.game-over-q"), 1: ("relay", "relay.tilt-t"), 2: ("coil", "coil.coin-lockout"),
			8: ("coil", "coil.lower-ball-gate"), 9: ("control_signal", "control.sound-16"), 12: ("coil", "coil.lower-hole-kicker"),
			13: ("coil", "coil.upper-hole-kicker"), 14: ("coil", "coil.ball-lift-kicker"), 15: ("coil", "coil.trough-ball-gate"),
			16: ("relay", "relay.upper-playfield-u"), 17: ("relay", "relay.lower-playfield-l"), 18: ("coil", "coil.reentry-wireform-gate"),
		}, kinds)
		self.assertEqual("lamp.high-game-to-date-lightbox", self.lamps[10]["id"])
		self.assertEqual("lamp.game-over-lightbox", self.lamps[11]["id"])
		# Z3 follows the latch order on the drawn transistor lines; only the printed L labels are swapped.
		for address, pin, transistor in ((10, "A3J2-7", "Q11 MPS-A13"), (11, "A3J2-8", "Q12 MPS-A13")):
			wiring = self.lamps[address]["wiring"]
			self.assertEqual((pin, transistor), (wiring["drive_connection"], wiring["driver_transistor"]), address)
			self.assertIn(f"on {pin}", self.lamps[address]["physical"]["notes"], address)
		self.assertEqual({"virtual"}, {self.lamps[address]["kind"] for address in range(52, 64)})
		self.assertEqual({"unused"}, {self.lamps[address]["availability"] for address in range(61, 64)})
		self.assertEqual(3, self.lamps[19]["physical"]["quantity"])
		self.assertEqual(3, self.lamps[20]["physical"]["quantity"])
		self.assertEqual(2, self.lamps[3]["physical"]["quantity"])

	def test_spot_target_lamps_are_the_inverse_of_44_to_47(self) -> None:
		relationships = {(item["source"], item["destination"]): item["kind"] for item in self.definition["relationships"]}
		for low, high in zip(range(44, 48), range(48, 52)):
			self.assertEqual("inverted", relationships[(self.lamps[low]["id"], self.lamps[high]["id"])])
		self.assertEqual("inverted", relationships[("relay.tilt-t", "virtual.game-on")])
		for identifier in ("right-flipper-power", "right-flipper-hold", "left-flipper-power", "left-flipper-hold"):
			self.assertEqual("relay_gated", relationships[("virtual.game-on", f"virtual.{identifier}-synthetic")])

	def test_flipper_mechanisms_name_both_playfield_relays(self) -> None:
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		for side in ("right", "left"):
			behavior = mechanisms[f"mech.{side}-flippers"]["behavior"]
			self.assertIn("U relay", behavior)
			self.assertIn("L relay", behavior)
		self.assertEqual(["relay.upper-playfield-u", "relay.lower-playfield-l"], mechanisms["mech.playfield-select-relays"]["actuators"])

	def test_geometry_orders_and_sides(self) -> None:
		black = [first_point(self.switches[address]) for address in (3, 13, 23, 4, 14)]
		self.assertEqual(black, sorted(black, key=lambda point: -point[1]), "B is the lowest and K the highest left-bank target")
		self.assertTrue(all(x < 0.5 for x, _ in black))
		hole = [first_point(self.switches[address]) for address in (2, 12, 22, 32)]
		self.assertEqual(hole, sorted(hole, key=lambda point: point[1]), "H is the highest and E the lowest right-bank target")
		self.assertTrue(all(x > 0.5 for x, _ in hole))
		tops = [first_point(self.switches[address]) for address in (0, 10, 20)]
		self.assertEqual(tops, sorted(tops))
		spots = [first_point(self.switches[address]) for address in (1, 11, 21, 31)]
		self.assertEqual(spots, sorted(spots, key=lambda point: point[1]))
		self.assertLess(first_point(self.switches[5])[0], 0.1)
		yellow = [first_point(self.switches[address]) for address in (40, 50, 60, 70)]
		self.assertEqual(yellow, sorted(yellow, key=lambda point: -point[1]), "40 is nearest the player")
		white = [first_point(self.switches[address]) for address in (41, 51, 61)]
		self.assertEqual(white, sorted(white, key=lambda point: -point[0]), "41 is the right end")
		self.assertGreater(first_point(self.lamps[48])[1], first_point(self.lamps[30])[1])

	def test_cabinet_switches_follow_the_bottom_board_sheet(self) -> None:
		table = (ROOT / "evidence/excerpts/gottlieb.black-hole.1981/bottom-board-and-cabinet.md").read_text(encoding="utf-8")
		rows = {row[0]: row[1:] for row in (tuple(cell.strip() for cell in line.strip("|\n").split("|")) for line in table.splitlines() if line.startswith("| ")) if len(row) == 6}
		names = {7: "PLAY/TEST SWITCH", 17: "LEFT COIN SWITCH", 27: "RIGHT COIN SWITCH", 37: "CENTER COIN SWITCH", 47: "REPLAY BUTTON"}
		for address, name in names.items():
			wire, pin, strobe, strobe_wire, connector = rows[name]
			wiring = self.switches[address]["wiring"]
			self.assertEqual((f"strobe {address // 10}, A1J5-{connector}", strobe_wire, "677"), (wiring["drive_connection"], wiring["drive_wire"], wiring["return_wire"]), address)
			self.assertEqual(f"STROBE {address // 10}", strobe)
			self.assertIn(f"switch wire {wire} on A15-{pin}", wiring["return_component"])
		tilt = rows["PLUMB BOB TILT and BALL ROLL TILT, in parallel"]
		self.assertTrue(tilt[2].startswith("STROBE 2, by a jumper"))
		self.assertEqual(3, self.switches[26]["physical"]["quantity"])
		self.assertIn("BALL ROLL TILT", self.switches[26]["physical"]["notes"])
		for address in (57, 67, 77):
			self.assertEqual(f"switch.return-7-{address}", self.switches[address]["id"])
			self.assertIn("No switch is fitted", self.switches[address]["physical"]["notes"])

	def test_reentry_gate_is_open_while_its_driver_is_off(self) -> None:
		notes = self.lamps[18]["physical"]["notes"]
		self.assertIn("Energized it closes the re-entry gate", notes)
		mechanism = next(item for item in self.definition["mechanisms"] if item["id"] == "mech.reentry-gate")
		self.assertIn("While its coil is off the gate is open", mechanism["behavior"])
		self.assertIn("runtime.black-hole.reentry-gate", mechanism["provenance"]["source_refs"])
		arrows = next(device for device in self.definition["outputs"] if device["id"] == "gi.gate-arrows")
		self.assertIn("RETURN while the gate is open (lamp 18 off)", arrows["physical"]["notes"].replace("\n", " "))
		self.assertEqual(["gi.gate-arrows.return", "gi.gate-arrows.outlane"], [item["id"] for item in arrows["spatial"]["placements"]])

	def test_uncontrolled_lamps(self) -> None:
		gi = {device["id"]: device for device in self.definition["outputs"] if device["binding"]["group"] == curator.PHYSICAL_GI}
		self.assertEqual({
			"gi.upper-playfield": 21, "gi.lower-playfield": 6, "gi.window-lamps": 9, "gi.gate-arrows": 2, "gi.light-box": 50, "gi.coin-chutes": 3,
		}, {name: device["physical"]["quantity"] for name, device in gi.items()})
		self.assertEqual({}, self.groups[curator.PHYSICAL_GI]["transports"])
		for name, device in gi.items():
			self.assertTrue(allowed(device["binding"]["device"], self.groups[curator.PHYSICAL_GI]["address_rules"]), name)
			self.assertEqual([], device["aliases"], name)
			placed = device["spatial"].get("placements", [])
			self.assertEqual(0 if name in ("gi.light-box", "gi.coin-chutes") else device["physical"]["quantity"], len(placed), name)
		self.assertEqual((24, "dc"), (gi["gi.window-lamps"]["wiring"]["nominal_voltage_v"], gi["gi.window-lamps"]["wiring"]["voltage_type"]))
		# The manual's page 6 keeps the pop bumper lamps lit on a tilt; its wiring sheet and a tilted machine do not.
		self.assertIn("the pop bumper lamps go off on a tilt", self.lamps[1]["physical"]["notes"])
		self.assertIn(curator.TILTED_MACHINE_SOURCE, self.lamps[1]["provenance"]["source_refs"])

	def test_every_place_is_in_the_excerpt_with_its_comparison(self) -> None:
		excerpt = (ROOT / "evidence/excerpts/gottlieb.black-hole.1981/playfield-photos.md").read_text(encoding="utf-8")
		listed = {name: (float(x), float(y)) for name, x, y in re.findall(r"^\| `([^`]+)` \| (0\.\d+), (0\.\d+) \|", excerpt, re.M)}
		placed = {item["id"]: item for name in ("inputs", "outputs", "displays") for device in self.definition[name] for item in device["spatial"].get("placements", [])}
		self.assertEqual(147, len(placed))
		self.assertEqual({name: (round(item["x"], 4), round(item["y"], 4)) for name, item in placed.items()}, listed)
		places = curator.evaluate_places(load_json(ROOT / curator.PHOTO_SEED))["places"]
		callouts = load_json(ROOT / curator.CALLOUT_SEED)["checks"]
		self.assertEqual(
			{"switch.left-spinning-target.sensor", "switch.10-point-switches-5.sensor.1", "switch.10-point-switches-5.sensor.2"},
			{name for name, row in places.items() if not row["photo_checks"]}, "only these rest on the location drawing alone",
		)
		for name, item in placed.items():
			self.assertEqual("validated", item["provenance"]["status"], name)
			self.assertTrue(places[name]["photo_checks"] or name in callouts, name)
			self.assertEqual(name in callouts, curator.CALLOUT_SOURCE in item["provenance"]["source_refs"], name)
		sockets = re.findall(r"^\| (socket-\d+) \| (?:(\d+) \| )?(0\.\d+, 0\.\d+) \|$", excerpt, re.M)
		self.assertEqual((17, 13), (sum(bool(hole) for _, hole, _ in sockets), sum(not hole for _, hole, _ in sockets)))
		switches_and_gate = {2, 14, 15, 16, 17, 21, 23, 25}
		self.assertEqual(set(range(1, 26)) - switches_and_gate, {int(hole) for _, hole, _ in sockets if hole})

	def test_validator_accepts_the_record_and_refuses_an_open_placement(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		broken = copy.deepcopy(self.definition)
		device = next(item for item in broken["inputs"] if item["id"] == "switch.outhole")
		device["spatial"]["placements"][0]["provenance"]["status"] = "observed"
		self.assertTrue(validate_machine(broken, ROOT))

	def test_profile_notes_state_the_numbering_and_the_inverted_column(self) -> None:
		self.assertIn("strobe `n/10`, return `n%10`", self.groups[SWITCH]["notes"])
		self.assertIn("`lampMatrix[6] = data ^ 0x0f`", self.groups[LAMP]["notes"])
		self.assertIn("`10` | Synthetic", self.groups[SOLENOID]["notes"])
		revisions = [source["revision"] for source in self.profile["sources"]]
		self.assertEqual(curator.CURRENT_PINMAME_REVISION, revisions[0], "the profile leads with the pinned baseline")
		self.assertIn(curator.PINMAME_REVISION, revisions, "the harness runs' revision stays cited")

	def test_transport_notes_follow_the_pinned_baseline(self) -> None:
		# 46e1a01a publishes 10 and 11 as physical outputs too, and its GI channel copies lamp 1, not lamp 0.
		sources = {source["id"]: source for source in self.definition["sources"]}
		current = sources[curator.CURRENT_CORE_SOURCE]
		self.assertEqual((curator.CURRENT_PINMAME_REVISION, curator.CURRENT_PINMAME_COMMITTED), (current["revision"], current["acquired_at"]))
		for address in (10, 11):
			notes = self.solenoids[address]["physical"]["notes"]
			self.assertIn("reads the same with physical or modulated solenoid output enabled", notes, address)
			self.assertIn(curator.CURRENT_CORE_SOURCE, self.solenoids[address]["provenance"]["source_refs"], address)
		gi = {device["binding"]["device"]: device for device in self.definition["outputs"] if device["binding"]["group"] == "pinmame.output.gi"}
		self.assertEqual("virtual.gi-0-tilt-relay-model", gi[0]["id"])
		self.assertIn("lamp 1's latch bit", gi[0]["physical"]["notes"])
		self.assertIn("writes lamp 1's latch bit", self.groups["pinmame.output.gi"]["notes"])
		self.assertIn("`10` and `11` carry the same states as in binary mode", self.groups[SOLENOID]["notes"])
		self.assertIn("integrate every GI slot (`core_update_pwm_gis`)", self.groups["pinmame.output.gi"]["notes"])
		self.assertIn("integrated only slot `CORE_MODOUT_GI0 + giNo - 1`", self.groups["pinmame.output.gi"]["notes"])
		knowledge = (ROOT / curator.KNOWLEDGE_PATH).read_bytes().decode("utf-8")
		self.assertIn("At the pinned PinMAME 46e1a01a both read the same", knowledge)
		self.assertIn("At 97aa922b, the revision of the harness runs, PinMAME published them only in binary", knowledge)

	def test_committed_scenarios_match_their_pinned_hashes(self) -> None:
		for name, (game, _run_sha, scenario, scenario_sha) in curator.HARNESS_RUNS.items():
			path = SCENARIO_DIR / scenario
			self.assertEqual(scenario_sha, hashlib.sha256(path.read_bytes()).hexdigest(), name)
			self.assertEqual(game, load_json(path)["game"], name)
		self.assertEqual({path.name for path in SCENARIO_DIR.glob("black-hole-*.json")}, {item[2] for item in curator.HARNESS_RUNS.values()})


def shift(points: dict, name: str, dx: float, dy: float = 0) -> None:
	pixel = points[name]
	points[name] = [[x + dx, y + dy] for x, y in pixel] if isinstance(pixel[0], list) else [pixel[0] + dx, pixel[1] + dy]


class BlackHolePlacementCheckTests(unittest.TestCase):
	"""Each comparison behind the placements stops the build when its evidence is changed."""

	def setUp(self) -> None:
		self.seed = load_json(ROOT / curator.PHOTO_SEED)
		curator._seed_places.cache_clear()
		self.addCleanup(curator._seed_places.cache_clear)

	def build(self, *, photos: dict | None = None, callouts: dict | None = None):
		def load(path: Path) -> dict:
			if photos is not None and Path(path) == ROOT / curator.PHOTO_SEED:
				return photos
			if callouts is not None and Path(path) == ROOT / curator.CALLOUT_SEED:
				return callouts
			return load_json(Path(path))

		return mock.patch.object(curator, "load_json", side_effect=load)

	def placements(self, seed: dict):
		return curator.Placements(seed, curator.TABLE_POINTS, (curator.PLAYFIELD_WIDTH, curator.PLAYFIELD_HEIGHT))

	def test_changed_readings_are_refused(self) -> None:
		views = lambda seed, name: seed["views"][name]["points"]  # noqa: E731
		place = lambda seed, name: seed["places"][name]  # noqa: E731
		changes = {
			"top rear: control insert L41 misses its position": lambda s: shift(views(s, "top rear"), "insert L41", 60),
			"lower bare 2: .* misses its position|lower bare 2 shows it": lambda s: shift(views(s, "lower bare 2"), "arrow L19 front", 60),
			"board does not project onto the photograph": lambda s: s["lower_plane"].update(slope_degrees=0.0),
			"the lower board does not project onto the photograph": lambda s: s["lower_plane"]["origin"].__setitem__(0, 0.02 * 1116),
			"top front cannot check a position it supplied": lambda s: place(s, "switch.outhole.sensor").update(photos=["top front"]),
			"upper board cannot check a position it supplied": lambda s: place(s, "gi.upper-playfield.socket-1").update(photos=["upper board"]),
			"the drawing shows it": lambda s: place(s, "display.lower-playfield-bonus.display").update(drawn_window="ball-in-play digits"),
			"do not name the same photographs": lambda s: s["views"].pop("bare right"),
		}
		for message, change in changes.items():
			seed = copy.deepcopy(self.seed)
			change(seed)
			with self.subTest(message), self.assertRaisesRegex((ValueError, RuntimeError), message):
				curator.evaluate_places(seed)

	def test_a_check_outside_its_controls_is_refused(self) -> None:
		seed = copy.deepcopy(self.seed)
		kept = {"insert L41", "insert L42", "insert L43", "insert L30", "insert L31", "hole 1"}
		points = seed["views"]["top rear"]["points"]
		seed["views"]["top rear"]["points"] = {name: pixel for name, pixel in points.items() if name in kept}
		with self.assertRaisesRegex(ValueError, "lies outside the points that control it"):
			placements = self.placements(seed)
			for name in sorted(kept):
				placements.seen("top rear", name)

	def test_a_measurement_outside_its_controls_is_refused(self) -> None:
		changes = {
			"top front: return arrow": ("top front", ["star 1", "star 2", "star 3", "star 9"]),
			"top front: trough gate wire": ("top front", ["front edge 12", "front edge 13"]),
			"top front: front round hole": ("top front", ["front edge 21"]),
			"under whole: window lamp 4": ("under whole", ["hole 13"]),
		}
		for message, (view, controls) in changes.items():
			seed = copy.deepcopy(self.seed)
			for name in controls:
				seed["views"][view]["points"].pop(name)
			with self.subTest(message), self.assertRaisesRegex(ValueError, f"{message} is measured outside the points that control it"):
				self.placements(seed)

	def test_a_half_known_control_does_not_extend_the_area(self) -> None:
		placements = self.placements(self.seed)
		names = placements.controls("top front")
		outline = placements.outline("top front", names, placements.mapping("top front", names))
		known = [placements.pair("top front", name)[1] for name in names]
		known = [x for x, y in known if x is not None and y is not None]
		self.assertIn("front edge 11", names)
		self.assertEqual((min(known), max(known)), (min(x for x, _ in outline), max(x for x, _ in outline)))
		self.assertEqual(1, max(y for _, y in outline))

	def test_the_window_side_inserts_are_read_in_order(self) -> None:
		"""Five sockets stand in one row beside the window; a reading that skips one shifts the others."""
		seed = copy.deepcopy(self.seed)
		points = seed["views"]["under wired"]["points"]
		points["insert L51"], points["insert L39"] = points["insert L50"], points["insert L51"]
		for name in ("insert L48", "insert L49", "insert L50"):
			points.pop(name)
		before = self.placements(self.seed).control_errors("under wired")["insert L51"]
		self.assertLess(before, 0.012)
		self.assertGreater(self.placements(seed).control_errors("under wired")["insert L51"], 0.018)

	def test_a_place_without_a_comparison_is_refused(self) -> None:
		seed = copy.deepcopy(self.seed)
		seed["places"]["coil.outhole-kicker.effect"].pop("photos")
		with self.build(photos=seed), self.assertRaisesRegex(RuntimeError, "coil.outhole-kicker.effect has no comparison of its own"):
			curator.build()
		curator._seed_places.cache_clear()
		callouts = load_json(ROOT / curator.CALLOUT_SEED)
		callouts["checks"].pop("switch.left-spinning-target.sensor")
		with self.build(callouts=callouts), self.assertRaisesRegex(RuntimeError, "switch.left-spinning-target.sensor has no comparison of its own"):
			curator.build()

	def test_a_missing_or_extra_place_is_refused(self) -> None:
		seed = copy.deepcopy(self.seed)
		seed["places"].pop("coil.lower-ball-gate.effect")
		with self.build(photos=seed), self.assertRaisesRegex(RuntimeError, "holds no place of coil.lower-ball-gate"):
			curator.build()
		curator._seed_places.cache_clear()
		seed = copy.deepcopy(self.seed)
		seed["places"]["coil.knocker.effect"] = seed["places"]["coil.lower-ball-gate.effect"]
		with self.build(photos=seed), self.assertRaisesRegex(RuntimeError, "hold different places: .'coil.knocker.effect'"):
			curator.build()

	def test_a_callout_of_another_part_is_refused(self) -> None:
		callouts = load_json(ROOT / curator.CALLOUT_SEED)
		callouts["checks"]["switch.left-spinning-target.sensor"]["label"] = "SW30"
		with self.build(callouts=callouts), self.assertRaisesRegex(RuntimeError, "switch.left-spinning-target.sensor is compared with callout SW30 of another part"):
			curator.build()

	def test_author_ready_report_refuses_an_open_placement(self) -> None:
		definition = curator.build()
		broken = copy.deepcopy(definition)
		next(item for item in broken["outputs"] if item["id"] == "coil.lower-ball-gate")["spatial"]["placements"][0]["provenance"]["status"] = "observed"
		with self.assertRaisesRegex(RuntimeError, "open placements: .'coil.lower-ball-gate.effect'"):
			curator.build_spatial_report(broken)
		broken = copy.deepcopy(definition)
		next(item for item in broken["outputs"] if item["id"] == "coil.lower-ball-gate").pop("spatial")
		with self.assertRaisesRegex(RuntimeError, "open placements: .'coil.lower-ball-gate'"):
			curator.build_spatial_report(broken)

	def test_regeneration_does_not_replace_a_different_record(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			target = Path(directory) / curator.DEFINITION_PATH.relative_to(ROOT)
			target.parent.mkdir(parents=True)
			target.write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to overwrite the author-ready Black Hole record"):
				curator.generate(Path(directory))
			self.assertEqual(b"{}\n", target.read_bytes())

	def test_missing_external_evidence_is_refused(self) -> None:
		with tempfile.TemporaryDirectory() as directory, mock.patch.dict(os.environ, {"PINMAME_MANUALS_ROOT": directory}):
			os.environ.pop("PINMAME_REVIEW_ARTIFACTS_ROOT", None)
			with mock.patch.object(curator.drawing_callouts, "verify_retained"), self.assertRaisesRegex(RuntimeError, "photograph manifest is missing or changed"):
				curator.verify_external_inputs()

	def test_retained_photographs(self) -> None:
		if not os.environ.get("PINMAME_MANUALS_ROOT"):
			self.skipTest("the manuals root is not configured")
		curator.verify_external_inputs()
		seed = copy.deepcopy(self.seed)
		seed["views"]["top rear"]["image"]["sha256"] = "1" * 64
		with self.build(photos=seed), self.assertRaisesRegex(RuntimeError, "does not pin"):
			curator.verify_external_inputs()


class BlackHoleRetainedTableTests(unittest.TestCase):
	def test_retained_extraction_matches_its_manifest(self) -> None:
		root = curator.configured_vpx_sources_root(required=False)
		if root is None or not (root / curator.EXTRACTION_MANIFEST_RELATIVE_PATH).is_file():
			self.skipTest("retained Black Hole extraction is not configured")
		curator.verify_extraction_manifest(root)
		script = root / curator.EXTRACTION_RELATIVE_PATH / "script.vbs"
		self.assertEqual(curator.SCRIPT_SHA256, hashlib.sha256(script.read_bytes()).hexdigest())
		text = script.read_bytes().decode("windows-1252")
		for needle in ("vpmNudge.TiltSwitch=26", "' Upper Playfield Relay", "if Controller.Lamp(16) = 0 Then", "If Controller.Lamp(17) Then", "NFadeLm 2, BLight1b"):
			self.assertIn(needle, text)


class BlackHoleRuntimeEvidenceTests(unittest.TestCase):
	"""Re-derive the harness claims from the retained raw runs when the working root is present."""

	@classmethod
	def setUpClass(cls) -> None:
		from pinmame_game_defs.workspace import resolve_working_root

		cls.root = resolve_working_root(ROOT) / "runtime-evidence"
		if not all((cls.root / directory / "manifest.json").is_file() for directory in curator.RUNTIME_MANIFESTS):
			raise unittest.SkipTest("retained Black Hole runtime evidence is not present")

	def run_json(self, name: str) -> dict:
		return load_json(self.root / curator.RUN_DIRECTORIES[name] / name / "run.json")

	def test_manifest_and_run_identities(self) -> None:
		for directory, expected in curator.RUNTIME_MANIFESTS.items():
			manifest_bytes = (self.root / directory / "manifest.json").read_bytes()
			manifest = json.loads(manifest_bytes)
			self.assertEqual(expected, (len(manifest["files"]), sum(item["size"] for item in manifest["files"]), hashlib.sha256(manifest_bytes).hexdigest()), directory)
			for item in manifest["files"]:
				self.assertEqual(item["sha256"], hashlib.sha256((self.root / directory / item["path"]).read_bytes()).hexdigest(), item["path"])
		for name, (game, run_sha, _scenario, scenario_sha) in curator.HARNESS_RUNS.items():
			run_path = self.root / curator.RUN_DIRECTORIES[name] / name / "run.json"
			self.assertEqual(run_sha, hashlib.sha256(run_path.read_bytes()).hexdigest(), name)
			run = self.run_json(name)
			self.assertEqual((game, scenario_sha, curator.LIBRARY_SHA256), (run["game"], run["scenario"]["sha256"], run["library_sha256"]), name)
			self.assertIsNone(run["failure"], name)

	@staticmethod
	def displays(run: dict):
		state: dict[int, list[int]] = {}
		for event in run["events"]:
			if event["event"] == "display" and event.get("segments") is not None:
				state[event["index"]] = event["segments"]
			yield event, state

	def test_solenoid_test_numbers_match_public_addresses(self) -> None:
		run = self.run_json("solenoid-test")
		digits = {0x06: 1, 0x5b: 2, 0x6d: 5, 0x7d: 6, 0x7c: 6, 0x7f: 8, 0x6f: 9, 0x67: 9}
		fired = [event for event in run["events"] if event["event"] == "solenoid" and event["state"] == 1 and event["time_s"] > 14.5]
		order = [event["number"] for event in fired]
		self.assertEqual([1, 2, 5, 6, 8, 9], order[:6])
		shown = []
		for solenoid in fired[:6]:
			# The status digit settles within 0.1 s of the pulse; take the last value written before then.
			values = [event["segments"][0] for event in run["events"] if event["event"] == "display" and event.get("index") == 7 and event.get("segments") and event["time_s"] <= solenoid["time_s"] + 0.1]
			shown.append(digits.get(values[-1] & 0x7f))
		self.assertEqual([1, 2, 5, 6, 8, 9], shown)

	def test_switch_test_reports_each_address(self) -> None:
		seg = {0x3f: "0", 0x06: "1", 0x5b: "2", 0x4f: "3", 0x66: "4", 0x6d: "5", 0x7d: "6", 0x7c: "6", 0x07: "7", 0x7f: "8", 0x6f: "9", 0x67: "9"}
		reported: set[int] = set()
		for part in "abcde":
			run = self.run_json(f"switch-test-{part}")
			held: dict[int, float] = {}
			status: dict[int, str] = {}
			timeline = []
			for event in run["events"]:
				if event["event"] == "display" and event.get("index") in (6, 7) and event.get("segments"):
					status[event["index"]] = seg.get(event["segments"][0] & 0x7f, "?")
					timeline.append((event["time_s"], status.get(6, "") + status.get(7, "")))
				elif event["event"] == "switch" and not event.get("initial"):
					if event["state"] == 1:
						held[event["number"]] = event["time_s"]
					elif event["number"] in held:
						start = held.pop(event["number"])
						if any(start < time <= event["time_s"] and text == f"{event['number']:02d}" for time, text in timeline):
							reported.add(event["number"])
		expected = {10 * row + col for row in range(8) for col in range(8)} - {7, 47, 57, 77}
		self.assertEqual(expected, reported)

	def test_high_game_to_date_lamp(self) -> None:
		run = self.run_json("high-game-to-date")
		on = [event["time_s"] for event in run["events"] if event["event"] == "lamp" and event["number"] == 10 and event["state"] == 1]
		seven, zero = 0x07, 0x3f
		found = False
		for event in run["events"]:
			if event["event"] == "display" and event.get("index") == 8 and event.get("segments") == [seven, seven, zero, zero, zero, zero]:
				found = found or any(abs(event["time_s"] - time) < 0.1 for time in on)
		self.assertTrue(found, "the lower playfield display shows 770000 as lamp 10 lights")

	def test_reentry_gate_driver_goes_off_with_a_bank_and_on_with_a_bumper(self) -> None:
		steps = {step["label"]: {item["number"]: item["states"] for item in step["transitions"]["lamps"]} for step in self.run_json("reentry-gate")["steps"]}
		changes = {label: lamps[18] for label, lamps in steps.items() if 18 in lamps}
		for quiet in ("upper pop bumper (06), first ball", "ten point switch (34), first ball", "ball in the ball tube kicker (43 closed), no lower bank completed"):
			self.assertIn(quiet, steps)
			self.assertNotIn(quiet, changes)
		self.assertEqual({
			"white bank drop target 61, bank complete": [0], "ten point switch (34), after the second visit": [1],
			"yellow bank drop target 70, bank complete": [0], "upper pop bumper (06), after the third visit": [1],
		}, {label: states for label, states in changes.items() if "attract" not in label and "coin" not in label and "Credit" not in label})

	def test_tilts_and_gameplay_causality(self) -> None:
		for name in ("tilt-26", "tilt-57"):
			step = self.run_json(name)["steps"][-1]["transitions"]
			self.assertIn({"number": 1, "states": [1]}, step["lamps"], name)
			self.assertEqual({10: [0], 11: [1]}, {item["number"]: item["states"] for item in step["solenoids"]}, name)
		steps = {step["label"]: step["transitions"] for step in self.run_json("gameplay-causality")["steps"]}
		for label, solenoid in (("coin through the left chute (17)", 3), ("coin through the right chute (27)", 4), ("coin through the center chute (37)", 7)):
			self.assertEqual({solenoid: [1, 0]}, {item["number"]: item["states"] for item in steps[label]["solenoids"]}, label)
		self.assertEqual([], steps["right flipper button before a game"]["solenoids"])
		self.assertEqual({45: [1, 0], 46: [1, 0]}, {item["number"]: item["states"] for item in steps["right flipper button, upper playfield in play"]["solenoids"]})
		black = steps["black hole rollover (33)"]["lamps"]
		self.assertEqual({16, 17}, {item["number"] for item in black if item["number"] < 19})
		self.assertEqual({8: [1, 0]}, {item["number"]: item["states"] for item in steps["ball on the lower track switch (53 closed)"]["lamps"] if item["number"] < 19 and item["number"] != 9})
		self.assertIn(2, {item["number"] for item in steps["black bank drop target K (14)"]["solenoids"]})
		self.assertIn(1, {item["number"] for item in steps["hole bank drop target E (32)"]["solenoids"]})
		# The white-bank reset is a short pulse during the ball-tube closure, not held for the closure.
		events = self.run_json("gameplay-causality")["events"]
		tube = [event["time_s"] for event in events if event["event"] == "switch" and event["number"] == 43 and not event.get("initial")]
		white = [(event["time_s"], event["state"]) for event in events if event["event"] == "solenoid" and event["number"] == 6 and tube[0] <= event["time_s"] <= tube[1]]
		self.assertEqual([1, 0], [state for _time, state in white])
		self.assertLess(white[1][0] - white[0][0], 0.3)
		self.assertGreater(tube[1] - tube[0], 3.0)


if __name__ == "__main__":
	unittest.main()

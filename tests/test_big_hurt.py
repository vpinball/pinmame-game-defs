"""Fail-closed tests for the Gottlieb Frank Thomas' Big Hurt (1995) definition.

Each test pins one fact against the evidence that decided it: the ROM's own service tests for names and addresses,
pinned PinMAME for the numbering, the flipper copy and the auxiliary flashers, the scripts for bindings, and the bare
playfield scan, a second bare board and the undersides for the validated positions. A regression names the fact that broke.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import re
import shutil
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import big_hurt_register  # noqa: E402
import curate_big_hurt  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "frank-thomas-big-hurt-1995.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "frank-thomas-big-hurt-1995.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.frank-thomas-big-hurt.1995"
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}


# Labels of the lamps whose name the ROM gives to two of them.
LABELS = {
	("lamp", 2): "Scoop \"Combo\"", ("lamp", 23): "Left Loop \"Combo\"", ("lamp", 24): "Left Loop \"Extra Ball\"",
	("lamp", 77): "Right Loop \"Extra Ball\"", ("lamp", 35): "Frank Thomas Cards (Round)", ("lamp", 60): "Left Outlane \"Frank Thomas Cards\"",
}
# The table part each address sits on, where its name is not the address's own.
PARTS = {
	("switch", 14): "Slot1", ("switch", 24): "Drain", ("switch", 23): "GloveToy", ("switch", 117): "GloveToy",
	**{("solenoid", coil): f"sw{switch}" for coil, switch in ((1, 10), (2, 11), (3, 12), (4, 13), (5, 20), (6, 21), (7, 110), (8, 17), (9, 7), (10, 17), (11, 27), (13, 22))},
	("solenoid", 12): "CenterRamp", ("solenoid", 14): "ShootRamp", ("solenoid", 16): "DropPost", ("solenoid", 17): "TopGate",
	("solenoid", 25): "GloveToy", ("solenoid", 28): "Slot1", ("solenoid", 29): "Drain", ("solenoid", 18): "F18a", ("solenoid", 19): "F19a",
	("solenoid", 20): "Light82", ("solenoid", 21): "Light83", ("solenoid", 22): "F22",
	("lamp", 120): "F1", ("lamp", 122): "F3", ("lamp", 123): "F4", ("lamp", 125): "F6", ("lamp", 126): "F7", ("lamp", 127): "F8b",
}


# The baseball inserts the geometry table misplaces, where the bare-board scan shows them.
FROM_THE_SCAN = {"Light85": (0.5688, 0.4109), "Light86": (0.6162, 0.4307), "Light87": (0.6667, 0.4525)}
# The inserts whose lamp socket or lamp board both readings of the underside photograph show.
SOCKETS = {f"Light{number}" for number in (0, 31, 32, 35, 36, 37, 52, 54, 55, 56, 57, 60, 61, 70, 71, 80, 81, 87)}
# What the photographs of a second bare board and five more machines measure.
MEASURED_BULBS = {1, 4, 6, 9, 10, 12, 14, 17, 18, 19, 24}
MEASURED = {
	**{f"device.tilt-relay-t.emitter.{number}": None for number in MEASURED_BULBS},
	**{f"lamp.matrix-{number}.emitter": f"Light{number}" for number in (5, 24, 26, 27, 33, 34, 51, 53, 66, 67, 76, 77, 84, 85, 86)},
	"lamp.aux-123.emitter": "F4", "device.pop-bumper-area-flasher.emitter": "F22", "switch.matrix-14.sensor": "Slot1", "switch.matrix-24.sensor": "Drain",
	"device.shooter-lane-kicker.effect": "sw20", "device.outhole-kicker.effect": "Drain",
}
# How far a measured part lies from the retained table's object, where that is more than 0.02.
FAR = {"switch.matrix-24.sensor": 0.0628, "device.outhole-kicker.effect": 0.0628, "device.shooter-lane-kicker.effect": 0.0238, "lamp.matrix-85.emitter": 0.0239, "lamp.matrix-86.emitter": 0.0228}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def allowed(rules: list[dict]) -> set[int]:
	values: set[int] = set()
	for rule in rules:
		values |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
	return values


def words(text: str) -> set[str]:
	"""The words of a name, with the ROM's abbreviations spelled out and its opto and #67 bulb marks dropped."""
	long = {"l": "left", "r": "right", "lne": "lane"}
	return {long.get(word, word) for word in re.findall(r"[a-z0-9]+", text.casefold().replace("(opto)", ""))} - {"67"}


def note_names(note: str) -> dict[int, str]:
	"""The "100 = NAME" pairs that end a lamp or switch run's note."""
	return {int(key): value.strip() for key, value in re.findall(r"(?<=[;:.] )(\d+) = ([^;]+?)(?=;|\.$)", note)}


class BigHurtDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"]}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(curate_big_hurt.RUNTIME_EVIDENCE_PATH)
		cls.runs = cls.runtime["runtime"]["observations"]["runs"]
		cls.named = cls.runtime["runtime"]["observations"]["named_output_addresses"]
		cls.checks = curate_big_hurt.board_checks()
		cls.photo_seed = big_hurt_register.load()
		cls.photo_result = big_hurt_register.measure(cls.photo_seed, curate_big_hurt.board_fit())
		cls.measured = big_hurt_register.places(cls.photo_result)

	def placements(self, device: dict) -> list[dict]:
		return (device.get("spatial") or {}).get("placements", [])

	def test_curator_reproduces_every_artifact(self) -> None:
		curate_big_hurt.check(ROOT)

	def test_definition_validates_and_keeps_only_spatial_open(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual({"platform": "pinmame.gts3", "hardware_generation": "0x20000000000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		machine = self.definition["machine"]
		self.assertEqual((3591, "745", "G4kzN-MQpYx", 1995), (machine["ipdb_id"], machine["model_number"], machine["opdb_id"], machine["year"]))

	def test_single_driver_is_claimed_and_identical(self) -> None:
		self.assertEqual(["bighurt"], [d["id"] for d in self.definition["drivers"]])
		self.assertEqual("identical", self.definition["drivers"][0]["physical_compatibility"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({"bighurt"}, {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curate_big_hurt.MACHINE_ID})
		self.assertIn("Game #745/3", self.runs["nvram-init"]["note"])

	def test_every_profile_address_is_enumerated_once_with_the_aux_board(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in load(PROFILE_PATH)["groups"]}
		self.assertEqual(len(self.definition["inputs"]), len(self.switches))
		self.assertEqual(len(self.definition["outputs"]), len(self.solenoids) + len(self.lamps))
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 5: the auxiliary board's eight flashers are lamps 120-127.
		self.assertEqual(groups["pinmame.output.lamp"], set(self.lamps))
		self.assertEqual(MATRIX | set(range(120, 128)), set(self.lamps))

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		seen = {}
		for key, address in self.named.items():
			match = re.fullmatch(r"solenoid-(\d+)-(.+)", key)
			if match:
				self.assertEqual(int(match.group(1)) + 1, address)
				seen[address] = match.group(2)
		for address, name in curate_big_hurt.ROM_COIL_NAMES.items():
			with self.subTest(address=address):
				if name != "NOT USED":
					self.assertEqual(curate_big_hurt.slug(name), seen[address])
					self.assertIn(name, self.solenoids[address]["physical"]["notes"])
		self.assertEqual({15, 23, 24}, {a for a, o in self.solenoids.items() if o["availability"] == "unused"})
		self.assertEqual(list(range(1, 33)), sorted(set(self.runs["solenoids"]["ordered_solenoid_on_sequence"])))

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		names = note_names(self.runs["lamp-matrix"]["note"])
		self.assertEqual(MATRIX, set(names))
		for address, name in names.items():
			with self.subTest(address=address):
				if name == "(NOT USED)":
					self.assertEqual("unused", self.lamps[address]["availability"])
					self.assertNotIn(address, curate_big_hurt.ROM_LAMP_NAMES)
				else:
					self.assertEqual(name, curate_big_hurt.ROM_LAMP_NAMES[address])
					self.assertEqual("used", self.lamps[address]["availability"])

	def test_auxiliary_flashers_are_lamps(self) -> None:
		aux = {int(k.split("-")[1]): a for k, a in self.named.items() if k.startswith("aux-")}
		self.assertEqual({driver: 120 + driver for driver in range(8)}, aux)
		for address in range(120, 128):
			self.assertEqual("flasher", self.lamps[address]["kind"])
			self.assertIn("lampCol = 5", self.lamps[address]["physical"]["notes"])

	def test_every_fitted_physical_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] in ("used", "optional"):
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))

	def test_startup_states_and_the_front_door(self) -> None:
		self.assertEqual({6, 14, 24}, {address for address, device in self.switches.items() if device.get("initial_active")})
		steps = dict(re.findall(r"\d+ ([^:;]+): solenoids rising none; display \"([^\"]*)\"", self.runs["front-door-level"]["note"]))
		asks = "CLOSE DOOR TO BEGIN PLAY"
		self.assertIn(asks, steps["tournament 5 closed, door 6 at 0"])
		self.assertNotIn(asks, steps["door 6 to 1 while 5 is held"])
		self.assertIn(asks, steps["door 6 to 0 while 5 is held"])
		self.assertIn(asks, steps["tournament 5 closed again, door 6 at 0"])
		self.assertNotIn(asks, steps["tournament 5 closed again, door 6 at 1"])

	def test_opto_switches_follow_the_roms_own_names(self) -> None:
		named = {address for address, name in curate_big_hurt.ROM_SWITCH_NAMES.items() if "(OPTO)" in name}
		self.assertEqual({80, 81, 90, 91, 100, 101, 110}, named)
		self.assertEqual(named, set(curate_big_hurt.OPTO_SWITCHES))

	def test_flipper_buttons_are_copied_into_82_and_83(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-83"), ("switch.flipper-column-143", "switch.matrix-82")}, relationships)
		for address in (82, 83):
			self.assertIn("cannot be driven directly", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})
		self.assertTrue({47, 48} <= set(self.runs["gameplay"]["solenoid_addresses_seen"]))

	def test_kinds_of_relays_and_flashers(self) -> None:
		self.assertEqual({25, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual({18, 19, 20, 21, 22}, {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})

	def test_placements_are_unique_in_range_and_validated_only_when_the_board_confirms_them(self) -> None:
		ids: list[str] = []
		validated: set[str] = set()
		points = {curate_big_hurt.placed_point(name): name for name, entry in self.checks.items() if entry["confirmed"]}
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in self.placements(device):
				ids.append(placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				if placement["id"] in self.measured:
					self.assertEqual("validated", placement["provenance"]["status"], placement["id"])
				elif placement["provenance"]["status"] == "validated":
					self.assertIn((placement["x"], placement["y"]), points, placement["id"])
					validated.add(points[(placement["x"], placement["y"])])
		self.assertEqual(len(ids), len(set(ids)))
		confirmed = {name for name, entry in self.checks.items() if entry["confirmed"]}
		self.assertEqual({name for name in confirmed if not curate_big_hurt.bulbless(name)} | SOCKETS, validated)
		self.assertEqual(SOCKETS, {name for name in validated if curate_big_hurt.TABLE_POINTS.get(name, ("",))[0] == "Light"})

	def device_errors(self, definition: dict) -> list[str]:
		"""Every device whose label or coordinate is not the one its own address calls for."""
		errors = []
		names = {("lamp", address): name for address, name in note_names(self.runs["lamp-matrix"]["note"]).items()}
		names |= {("switch", address): name.split(". ")[0] for address, name in note_names(self.runs["switch-edges"]["note"]).items()}
		for key, address in self.named.items():
			test, _, name = key.split("-", 2)
			names[("solenoid" if test == "solenoid" else "lamp", address)] = name
		points = curate_big_hurt.TABLE_POINTS | {name: ("Primitive", *point) for name, point in curate_big_hurt.MESH_POINTS.items()}
		for collection in ("inputs", "outputs"):
			for device in definition[collection]:
				group, address = device["binding"]["group"].rsplit(".", 1)[1], device["binding"]["device"]
				key = (group, address)
				name = names.get(key, "(NOT USED)")
				if key in LABELS:
					if device["label"] != LABELS[key]:
						errors.append(f"{key} label {device['label']}")
				elif words(name) != {"not", "used"} and not words(name) <= words(device["label"]):
					errors.append(f"{key} label {device['label']} for {name}")
				placements = [(placement["x"], placement["y"]) for placement in self.placements(device)]
				if placements:
					parts = curate_big_hurt.GI_BULBS if key == ("solenoid", 31) else (PARTS.get(key, f"Light{address}" if group == "lamp" else f"sw{address}"),)
					wanted = [FROM_THE_SCAN.get(part, curate_big_hurt.norm(*points[part][1:])) for part in parts]
					for index, item in enumerate(self.placements(device)):
						if item["id"] in self.measured and index < len(wanted):
							place = (self.measured[item["id"]]["x"], self.measured[item["id"]]["y"])
							if math.dist(place, curate_big_hurt.norm(*points[parts[index]][1:])) < FAR.get(item["id"], 0.02) + 0.0005:
								wanted[index] = place
					if placements != wanted:
						errors.append(f"{key} is not at {', '.join(parts)}")
		return errors

	def test_every_device_carries_its_own_name_and_position(self) -> None:
		self.assertEqual([], self.device_errors(self.definition))
		for group, first, second in (("lamp", 2, 3), ("lamp", 2, 23), ("switch", 95, 96), ("solenoid", 1, 2), ("lamp", 120, 123)):
			for fields in (("label",), ("spatial",)):
				with self.subTest(group=group, first=first, second=second, fields=fields):
					changed = json.loads(json.dumps(self.definition))
					a, b = (
						next(d for d in changed["inputs"] + changed["outputs"] if d["binding"]["group"].endswith(group) and d["binding"]["device"] == address)
						for address in (first, second)
					)
					for field in fields:
						a[field], b[field] = b[field], a[field]
					self.assertEqual(2, len(self.device_errors(changed)))
		for address, extra in ((4, 1), (31, 1), (31, -1)):
			with self.subTest(address=address, extra=extra):
				changed = json.loads(json.dumps(self.definition))
				group = "lamp" if address == 4 else "solenoid"
				placements = next(
					d for d in changed["outputs"] if d["binding"]["group"].endswith(group) and d["binding"]["device"] == address
				)["spatial"]["placements"]
				if extra > 0:
					placements.append({**placements[0], "id": "invented", "x": 0.5, "y": 0.5})
				else:
					placements.pop()
				self.assertEqual(1, len(self.device_errors(changed)))

	def test_board_check_decisions(self) -> None:
		self.assertEqual(71, len(self.checks))
		self.assertEqual({"DropPost"}, {name for name, entry in self.checks.items() if not entry["confirmed"]})
		overruled = {"sw11", "sw21", "sw105", "sw106", "sw115", "Light50", "Light51"}
		self.assertEqual(overruled, {name for name, entry in self.checks.items() if entry["overruled"]})
		for name, entry in self.checks.items():
			with self.subTest(name=name):
				self.assertLessEqual(entry["offset"], curate_big_hurt.OVERRULE_LIMIT if name in overruled else curate_big_hurt.AGREEMENT_LIMIT)
				if entry["confirmed"]:
					self.assertTrue(entry["enclosed"])
					if entry["second_offset"] is not None and name not in overruled:
						self.assertLessEqual(entry["second_offset"], curate_big_hurt.AGREEMENT_LIMIT)
		self.assertEqual({"sw107", "sw116"}, {name for name, entry in self.checks.items() if entry["second_offset"] is None})
		for name in FROM_THE_SCAN:
			self.assertEqual(FROM_THE_SCAN[name], self.checks[name]["position"])
			self.assertLess(self.checks[name]["second_offset"], 0.005)
			self.assertGreater(self.checks[name]["offset"], 0.02)

	def recheck(self, attribute: str, change) -> dict:
		"""The checks rebuilt from a changed seed; every cached result is dropped before and after."""
		path = getattr(curate_big_hurt, attribute)
		seed = load(path)
		change(seed)
		caches = (curate_big_hurt.board_fit, curate_big_hurt.board_checks, curate_big_hurt.underside_checks)
		original = curate_big_hurt.load_json
		try:
			for cache in caches:
				cache.cache_clear()
			with unittest.mock.patch.object(curate_big_hurt, "load_json", lambda asked: seed if asked == path else original(asked)):
				return {"board": curate_big_hurt.board_checks(), "underside": curate_big_hurt.underside_checks()}
		finally:
			for cache in caches:
				cache.cache_clear()

	@staticmethod
	def read_of(seed: dict, name: str) -> dict:
		return next(read for read in seed["reads"] if read["object"] == name)

	def test_the_bare_board_must_carry_what_it_overrules(self) -> None:
		def move_slot(seed: dict) -> None:
			self.read_of(seed, "sw11")["pixel"][0] += 60

		def move_edge(seed: dict) -> None:
			seed["board_edges"]["right"][1][0] += 60

		for change, message in ((move_slot, "does not overrule"), (move_edge, "table's bounds")):
			with self.subTest(change=change.__name__), self.assertRaisesRegex(RuntimeError, message):
				self.recheck("BOARD_SCAN_PATH", change)

	def test_underside_check_decisions(self) -> None:
		checks = curate_big_hurt.underside_checks()
		self.assertEqual(SOCKETS, {name for name, entry in checks.items() if entry["confirmed"]})
		self.assertEqual({"Light77"}, set(checks) - SOCKETS)
		self.assertFalse(checks["Light77"]["read_alike"])
		self.assertEqual({"Light56", "Light87"}, {name for name, entry in checks.items() if "hole" not in entry["offsets"]})
		self.assertEqual({f"Light{n}" for n in (31, 32, 35, 36, 37)}, {name for name, entry in checks.items() if entry["lamp_board"]})
		for name in SOCKETS:
			self.assertLessEqual(max(checks[name]["offsets"].values()), 0.0222, name)

		def change_both(name: str, kind: str, dx: int):
			def change(seed: dict) -> None:
				for pixel in self.read_of(seed, name)[kind]:
					pixel[0] += dx
			return change

		def one_reading(seed: dict) -> None:
			self.read_of(seed, "Light56")["socket"][0][0] += 31

		for name, change in (("Light56", change_both("Light56", "socket", 45)), ("Light87", change_both("Light87", "socket", 60)), ("Light56", one_reading)):
			with self.subTest(name=name, change=change.__name__):
				self.assertFalse(self.recheck("UNDERSIDE_PATH", change)["underside"][name]["confirmed"])

		def move_hole(seed: dict) -> None:
			seed["front_holes"][0]["pixel"][0] += 40

		def move_edge(seed: dict) -> None:
			seed["board_edges"]["left"][3][0] -= 60

		def drop_lamp(seed: dict) -> None:
			del self.read_of(seed, "Light56")["socket"]

		for change, message in ((move_hole, "front left"), (change_both("Light71", "hole", 60), "disagree"), (move_edge, "left edge"), (drop_lamp, "shows no lamp")):
			with self.subTest(change=change.__name__), self.assertRaisesRegex(RuntimeError, message):
				self.recheck("UNDERSIDE_PATH", change)

	def overclaimed(self, definition: dict) -> list[int]:
		"""Projected switches whose record or placement claims more than an observed position."""
		return [
			d["binding"]["device"] for d in definition["inputs"] if d["binding"]["device"] in (12, 13, 21, 22, 110)
			and {d["spatial"]["status"], *(p["provenance"]["status"] for p in d["spatial"]["placements"])} != {"observed"}
		]

	def test_unplaced_devices_and_projections(self) -> None:
		omitted = {
			(o["binding"]["group"].rsplit(".", 1)[1], o["binding"]["device"]) for o in self.definition["inputs"] + self.definition["outputs"] if "spatial" not in o
		}
		self.assertEqual({("lamp", a) for a in (*range(42, 48), *range(94, 98), 121, 124)}, omitted)
		self.assertEqual((32, 86), tuple(sum(bool(self.placements(d)) for d in self.definition[side]) for side in ("inputs", "outputs")))
		self.assertEqual([], self.overclaimed(self.definition))
		for address in (12, 13, 21, 22, 110):
			for target in ("record", "placement"):
				with self.subTest(address=address, target=target):
					changed = json.loads(json.dumps(self.definition))
					spatial = next(d for d in changed["inputs"] if d["binding"]["device"] == address)["spatial"]
					(spatial if target == "record" else spatial["placements"][0]["provenance"])["status"] = "validated"
					self.assertEqual([address], self.overclaimed(changed))
		self.assertEqual(24, len(self.placements(self.solenoids[31])))
		self.assertNotIn("quantity", self.solenoids[31])
		self.assertEqual(MEASURED_BULBS, {int(p["id"].rsplit(".", 1)[1]) for p in self.placements(self.solenoids[31]) if p["provenance"]["status"] == "validated"})
		self.assertEqual("observed", self.solenoids[31]["spatial"]["status"])
		for coil, lamp in ((20, 82), (21, 83)):
			(flasher,), (insert,) = self.placements(self.solenoids[coil]), self.placements(self.lamps[lamp])
			self.assertEqual((insert["x"], insert["y"]), (flasher["x"], flasher["y"]))
			self.assertEqual("observed", flasher["provenance"]["status"])

	def test_coils_sit_on_the_part_they_move(self) -> None:
		for coil, switch in ((1, 10), (2, 11), (3, 12), (4, 13), (6, 21), (7, 110), (8, 17), (9, 7), (10, 17), (11, 27), (13, 22), (29, 24)):
			with self.subTest(coil=coil):
				(a,), (b,) = self.placements(self.solenoids[coil]), self.placements(self.switches[switch])
				self.assertEqual((a["x"], a["y"]), (b["x"], b["y"]))

	def test_the_photographs_settle_these_parts_and_no_more(self) -> None:
		self.assertEqual(set(MEASURED), set(self.measured))
		located = {placement["id"]: placement for device in self.definition["inputs"] + self.definition["outputs"] for placement in self.placements(device)}
		for name, place in self.measured.items():
			self.assertEqual((place["x"], place["y"], "validated"), (located[name]["x"], located[name]["y"], located[name]["provenance"]["status"]), name)
			if MEASURED[name]:
				table = curate_big_hurt.norm(*curate_big_hurt.object_point(MEASURED[name]))
				self.assertAlmostEqual(FAR.get(name, math.dist((place["x"], place["y"]), table)), math.dist((place["x"], place["y"]), table), delta=0.0005, msg=name)
				if name not in FAR:
					self.assertLessEqual(math.dist((place["x"], place["y"]), table), 0.02, name)
		self.assertEqual({
			*(f"switch.matrix-{address}.sensor" for address in (12, 13, 20, 21, 22, 23, 80, 81, 87, 90, 91, 97, 100, 101, 110, 117)),
			*(f"lamp.matrix-{address}.emitter" for address in (2, 3, 4, 6, 7, 10, 20, 21, 22, 23, 25, 30, 40, 41, 50, 65, 75, 82, 83, 91, 92, 93)),
			*(f"lamp.aux-{address}.emitter" for address in (120, 122, 125, 126, 127)),
			*(f"device.tilt-relay-t.emitter.{number}" for number in set(range(1, 25)) - MEASURED_BULBS),
			"device.center-ramp-lift.effect", "device.shooter-lane-ramp-lift.effect", "device.right-plunger-gate.effect", "device.top-ball-gate.effect",
			"device.glove-motor-relay-b.effect", "device.ball-release.effect", "device.left-dome-flasher-cardholder.emitter",
			"device.right-dome-flasher-cardholder.emitter", "device.home-run-flasher.emitter", "device.grand-slam-flasher.emitter",
		}, {name for name, placement in located.items() if placement["provenance"]["status"] == "observed"})

	def test_parts_beyond_the_controls_rest_on_two_boards(self) -> None:
		pages = self.photo_seed["pages"]
		beyond = {name for name, item in self.photo_result["positions"].items() if not item["enclosed"]}
		self.assertEqual({
			*(f"device.tilt-relay-t.emitter.{number}" for number in (12, 14, 17)), *(f"lamp.matrix-{number}.emitter" for number in (5, 26, 27, 53, 84)),
			"device.pop-bumper-area-flasher.emitter", "device.shooter-lane-kicker.effect",
		}, beyond)
		for name in beyond:
			claim = self.photo_result["positions"][name]["extrapolation"]
			self.assertEqual(2, len({pages[key]["board"] for key in claim["pages"]}), name)
			self.assertLessEqual(claim["disagreement"], 0.02)

	def test_the_photograph_register_refuses_moved_reads(self) -> None:
		def refused(change, message: str) -> None:
			seed = copy.deepcopy(self.photo_seed)
			change(seed)
			with self.assertRaisesRegex(ValueError, message):
				big_hurt_register.measure(seed, curate_big_hurt.board_fit())

		def shift(page: str, read: str, pixels: float):
			def change(seed: dict) -> None:
				seed["pages"][page]["reads"][read]["pixel"][0] += pixels
			return change

		refused(shift("underside-dt", "lever-14", 40), "matrix-14")
		refused(shift("underside-kq-rear", "gi-9", 80), "emitter.9")
		refused(shift("board-ch", "lamp-51", 90), "matrix-51")
		refused(lambda seed: seed["positions"]["lamp.matrix-84.emitter"].pop("extrapolation"), "matrix-84")
		refused(lambda seed: seed["positions"].update({"device.outhole-kicker.effect": seed["positions"]["switch.matrix-24.sensor"]}) or shift("underside-dt", "lever-24", 60)(seed), "matrix-24|outhole")

	def test_mechanisms_name_existing_devices(self) -> None:
		known = {device["id"] for device in self.definition["inputs"] + self.definition["outputs"]}
		self.assertEqual(11, len(self.definition["mechanisms"]))
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), known, mechanism["id"])

	def test_ramp_lift_drops_on_the_home_run_opto(self) -> None:
		for run in ("gameplay", "multiball"):
			self.assertRegex(self.runs[run]["note"], r"held outputs off again \[[^\]]*\b12\b")
		self.assertIn("off when the home run opto (100) closed", self.solenoids[12]["physical"]["notes"])

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		self.assertIn("crossed against the board's legends", self.solenoids[20]["physical"]["notes"])

	def test_regeneration_refuses_to_replace_an_author_ready_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			stale = root / curate_big_hurt.STALE_DEFINITION_PATH.relative_to(ROOT)
			stale.parent.mkdir(parents=True)
			stale.write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to replace the author-ready"):
				curate_big_hurt.generate(root)
			self.assertEqual(b"{}\n", stale.read_bytes())

	def test_excerpt_digests_match_and_every_excerpt_is_cited(self) -> None:
		cited = set()
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				path = ROOT / excerpt["path"]
				cited.add(path.name)
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])
		self.assertEqual({path.name for path in EXCERPTS.iterdir()}, cited)

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {d["id"] for d in catalog["drivers"] if d["id"] != "bighurt" and re.search(r"\d|_", d["id"]) and len(d["id"]) >= 5}
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		texts += [path.read_text(encoding="utf-8") for path in EXCERPTS.glob("*.md")]
		for text in texts:
			self.assertEqual(set(), set(re.findall(r"\b[a-z0-9_]+\b", text)) & foreign)


class BigHurtRetainedEvidenceTests(unittest.TestCase):
	def sources_root(self) -> Path:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		root = Path(value).expanduser().resolve()
		self.assertTrue((root / curate_big_hurt.TABLE_RELATIVE_PATH).is_file(), "the configured root lacks the retained Big Hurt table")
		return root

	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import big_hurt_runtime_evidence
		from pinmame_game_defs.jsonio import canonical_bytes

		review_root = big_hurt_runtime_evidence.working_root()
		self.assertTrue((review_root / big_hurt_runtime_evidence.RUNTIME_RELATIVE).is_dir(), "the configured root lacks the retained Big Hurt runs")
		self.assertEqual(canonical_bytes(big_hurt_runtime_evidence.build(review_root)), curate_big_hurt.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_runtime_reader_refuses_a_changed_frame(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import big_hurt_runtime_evidence

		runtime = big_hurt_runtime_evidence.working_root() / big_hurt_runtime_evidence.RUNTIME_RELATIVE
		big_hurt_runtime_evidence.Run(runtime, "nvram-init", {})
		with tempfile.TemporaryDirectory() as temporary:
			copy = Path(temporary)
			shutil.copytree(runtime / "runs", copy / "runs")
			frames = f"{big_hurt_runtime_evidence.GAME}-nvram-init"
			shutil.copytree(runtime / "dmd" / frames, copy / "dmd" / frames)
			boot = sorted((copy / "dmd" / frames).glob("000-*.pgm"))[0]
			boot.write_bytes(b"P5\n128 32\n255\n" + bytes(128 * 32))
			with self.assertRaisesRegex(RuntimeError, "not the ones the run recorded"):
				big_hurt_runtime_evidence.Run(copy, "nvram-init", {})

	def test_placements_match_the_retained_tables(self) -> None:
		curate_big_hurt.verify_retained_table(self.sources_root())

	def test_retained_table_verifier_refuses_a_moved_point(self) -> None:
		root = self.sources_root()
		original = dict(curate_big_hurt.TABLE_POINTS)
		kind, x, y = original["Drain"]
		curate_big_hurt.TABLE_POINTS["Drain"] = (kind, x + 1.0, y)
		try:
			with self.assertRaisesRegex(RuntimeError, "Drain"):
				curate_big_hurt.verify_retained_table(root)
		finally:
			curate_big_hurt.TABLE_POINTS.clear()
			curate_big_hurt.TABLE_POINTS.update(original)

	def test_retained_table_verifier_refuses_other_bounds(self) -> None:
		root = self.sources_root()
		for constant in ("PLAYFIELD_WIDTH", "SECOND_HEIGHT"):
			with self.subTest(constant=constant), unittest.mock.patch.object(curate_big_hurt, constant, getattr(curate_big_hurt, constant) + 1):
				with self.assertRaisesRegex(RuntimeError, "bounds"):
					curate_big_hurt.verify_retained_table(root)

	def test_retained_page_and_script_libraries_match_their_digests(self) -> None:
		manuals, review = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not manuals and not review:
			self.skipTest("neither PINMAME_MANUALS_ROOT nor PINMAME_REVIEW_ARTIFACTS_ROOT is configured")
		files = []
		if manuals:
			files.append((Path(manuals) / "by-machine" / curate_big_hurt.MACHINE_ID / "ipdb-3591.html", curate_big_hurt.IPDB_PAGE_SHA256))
		if review:
			files += [
				(Path(review) / "vpm-script-libs/gts3.vbs", curate_big_hurt.VPM_GTS3_SHA256),
				(Path(review) / "vpm-script-libs/core.vbs", curate_big_hurt.VPM_CORE_SHA256),
			]
		for path, digest in files:
			with self.subTest(path=path.name):
				self.assertTrue(path.is_file(), f"the configured root lacks {path}")
				self.assertEqual(digest, hashlib.sha256(path.read_bytes()).hexdigest())

	def test_cited_photographs_match_their_digests(self) -> None:
		value = os.environ.get("PINMAME_MANUALS_ROOT")
		if not value:
			self.skipTest("PINMAME_MANUALS_ROOT not configured")
		root = Path(value).expanduser().resolve()
		prefix = "external:pinmame-manuals/"
		cited = [s for s in load(DEFINITION_PATH)["sources"] if s.get("uri", "").startswith(prefix)]
		self.assertEqual(5, len(cited))
		for source in cited:
			path = root / source["uri"][len(prefix):]
			self.assertTrue(path.is_file(), f"the configured root lacks {path}")
			self.assertEqual(source["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), source["id"])

	def test_the_measured_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in big_hurt_register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 2 or not (roots["review-artifacts"] / curate_big_hurt.MEASURED_DIRECTORY).is_dir():
			self.skipTest("the retained Big Hurt photographs are not present")
		seed = big_hurt_register.load()
		directory = roots["review-artifacts"] / curate_big_hurt.MEASURED_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curate_big_hurt.MEASURED_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		files = {entry["path"]: entry["sha256"] for entry in json.loads(manifest)["files"]}
		for name, digest in files.items():
			self.assertEqual(digest, hashlib.sha256((directory / name).read_bytes()).hexdigest(), name)
		big_hurt_register.verify_images(seed, roots)
		pages = seed["pages"].values()
		self.assertEqual(set(files) - {"README.md", "reads.json"}, {page["image"]["path"].rsplit("/", 1)[1] for page in pages if page["image"]["root"] == "review-artifacts"})
		self.assertEqual([curate_big_hurt.UNDERSIDE_SHA256], [page["image"]["sha256"] for page in pages if page["image"]["root"] == "manuals"])
		for crop, read in json.loads((directory / "reads.json").read_bytes())["crops"].items():
			if read["used"]:
				self.assertIn(read["part"], seed["pages"][read["picture"]]["reads"], crop)
				self.assertLessEqual(read["distance"], 0.012, crop)


if __name__ == "__main__":
	unittest.main()

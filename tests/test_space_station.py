"""Fail-closed tests for the Williams Space Station (1987) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Coil, Single Lamps and
Switch Levels tests for names and addresses, pinned PinMAME's spstnGameData for the A/C bank at 12, the
switch-driven special solenoids and the flipper copy, the reactive Space Station probes for the motor's
homing, the manual for wiring, parts and its location drawings, an owner's insert-board comparison for the
backbox lamps, and the retained table and owners' photographs for the placements. A regression names the fact that broke.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_space_station  # noqa: E402
import drawing_callouts  # noqa: E402
import photo_cameras  # noqa: E402
from playfield_register import hull, inside  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "williams" / "space-station-1987.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "williams" / "space-station-1987.md"
RUNTIME_PATH = ROOT / "evidence" / "runtime" / "system-11" / "space-station-l5-service-and-mechanisms.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "williams.space-station.1987"

# Coil-test step order as the ROM displays it, paired with the address that pulsed (run coil-test).
COIL_TEST = [1, 25, 2, 26, 3, 27, 4, 28, 29, 6, 30, 7, 31, 8, 32, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22]
UNUSED_SWITCHES = {2, 34, 36, 44, 49, 51}
INSERT_BOARD_LAMPS = {37, 41, 46, 47, 48, 49, 57}
SPECIALS = {18: 63, 19: 61, 20: 64, 21: 60, 22: 62}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def slug(text: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def folded(text: str) -> str:
	return text.replace("0", "O").replace("5", "S")


class SpaceStationDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"] if i["binding"]["group"] == "pinmame.input.switch"}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(RUNTIME_PATH)
		cls.runs = cls.runtime["runtime"]["observations"]["runs"]
		cls.named = cls.runtime["runtime"]["observations"]["named_output_addresses"]

	def test_curator_reproduces_every_artifact(self) -> None:
		curate_space_station.check(ROOT)

	def test_definition_validates_and_is_an_honest_partial(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		dimensions = dict(self.definition["coverage"]["dimensions"])
		self.assertEqual("observed", dimensions.pop("spatial_placement"))
		self.assertEqual({"validated"}, set(dimensions.values()))
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("0x100", self.definition["controller"]["hardware_generation"])
		self.assertEqual(1987, self.definition["machine"]["year"])

	def test_driver_tree_is_the_single_l5_driver(self) -> None:
		self.assertEqual(["spstn_l5"], [d["id"] for d in self.definition["drivers"]])
		self.assertEqual("identical", self.definition["drivers"][0]["physical_compatibility"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		owners = {d["id"]: d.get("machine_id") for d in catalog["drivers"] if d["id"].startswith("spstn_")}
		self.assertEqual({"spstn_l5": "williams.space-station.1987"}, owners)

	def test_every_controller_address_is_enumerated(self) -> None:
		self.assertEqual(set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)), set(self.switches))
		self.assertEqual(set(range(1, 51)), set(self.solenoids))
		self.assertEqual(set(range(1, 65)), set(self.lamps))

	def test_coil_names_follow_the_rom_coil_test(self) -> None:
		self.assertEqual(COIL_TEST, self.runs["coil-test"]["ordered_solenoid_on_sequence"])
		for step, address in enumerate(COIL_TEST, start=1):
			key = f"coil-{step:02d}-{slug(folded(curate_space_station.ROM_COIL_NAMES[address]))}"
			self.assertEqual(address, self.named[key], key)
			self.assertIn(curate_space_station.ROM_COIL_NAMES[address], self.solenoids[address]["physical"]["notes"])

	def test_unused_drives_are_skipped_and_unpublished(self) -> None:
		seen = set(self.runtime["runtime"]["observations"]["solenoid_addresses_seen"])
		for address in (5, 14):
			self.assertEqual("unused", self.solenoids[address]["availability"])
			self.assertNotIn(address, COIL_TEST)
		self.assertNotIn(5, seen)
		# 14 appears only in the power-on pulse of the whole controlled port, which every run shows for 9-16 together.
		# Every run whose note lists solenoid spans must show exactly that one early span for 14 and nothing else.
		checked = 0
		for name, run in self.runs.items():
			note = run.get("note", "")
			if "Solenoid on-spans: " not in note:
				continue
			spans = note.split("Solenoid on-spans: ", 1)[1].split(" (observed to ", 1)[0].split("; ")
			entries = [entry for entry in spans if entry.startswith("14: ")]
			self.assertEqual(1, len(entries), name)
			match = re.fullmatch(r"14: (0\.\d+)-(0\.\d+) s", entries[0])
			self.assertIsNotNone(match, (name, entries[0]))
			self.assertLess(float(match.group(2)), 0.4, name)
			checked += 1
		self.assertGreaterEqual(checked, 14)
		self.assertIn("property of the port", self.solenoids[14]["physical"]["notes"])

	def test_lamp_names_follow_the_single_lamps_test(self) -> None:
		for address in range(1, 65):
			key = f"lamp-{address:02d}-{slug(folded(curate_space_station.ROM_LAMP_NAMES[address]))}"
			self.assertEqual(address, self.named[key], key)

	def test_switch_names_follow_the_switch_levels_test(self) -> None:
		note = self.runs["switch-levels"]["note"].split("while held: ", 1)[1].rstrip(".")
		shown = {}
		for item in note.split("; "):
			address, rest = item.split(" = ", 1)
			name, after = rest.split(" / ", 1)
			shown[int(address)] = (name, after)
		for address, name in curate_space_station.ROM_SWITCH_NAMES.items():
			self.assertEqual(folded(name) or "(blank)", shown[address][0], address)
			self.assertTrue(shown[address][1].startswith(f"06 {address:02d}"), address)
		for coil, switch in SPECIALS.items():
			self.assertIn(str(coil), shown[switch][1].split("[", 1)[1], switch)
		self.assertEqual("RIGHT FLIPPER", shown[82][0])
		self.assertEqual("LEFT FLIPPER", shown[84][0])
		self.assertTrue(shown[82][1].startswith("06 56"))
		self.assertTrue(shown[84][1].startswith("06 55"))

	def test_ac_bank_is_published_at_25_to_32(self) -> None:
		for pair in range(1, 9):
			a, c = self.solenoids[pair], self.solenoids[pair + 24]
			self.assertEqual(f"{pair:02d}A", [x["value"] for x in a["aliases"] if x["namespace"] == "manual.address"][0])
			self.assertEqual(f"{pair:02d}C", [x["value"] for x in c["aliases"] if x["namespace"] == "manual.address"][0])
			self.assertEqual(a["wiring"]["driver_transistor"], c["wiring"]["driver_transistor"])
		self.assertEqual("relay", self.solenoids[12]["kind"])
		self.assertEqual("coil", self.solenoids[32]["kind"])
		self.assertEqual("unused", self.switches[2]["availability"])

	def test_special_solenoids_follow_their_switches(self) -> None:
		relations = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["id"].startswith("relationship.switch-")}
		expected = {(f"switch.matrix-{switch}", curate_space_station.output_id(coil)) for coil, switch in SPECIALS.items()}
		self.assertEqual(expected, relations)
		for address in range(17, 23):
			self.assertEqual(f"Special #{address - 16}", [x["value"] for x in self.solenoids[address]["aliases"] if x["namespace"] == "manual.special-solenoid"][0])
		self.assertIn("has no switch", self.solenoids[17]["physical"]["notes"])

	def test_flipper_buttons_are_copied_into_the_lane_change_switches(self) -> None:
		relations = {(r["source"], r["destination"]) for r in self.definition["relationships"] if "flipper-column" in r["id"]}
		self.assertEqual({("switch.flipper-column-82", "switch.matrix-56"), ("switch.flipper-column-84", "switch.matrix-55")}, relations)
		for address in (55, 56):
			self.assertIn("cannot drive it directly", self.switches[address]["physical"]["notes"])
			self.assertEqual("cabinet_or_service", self.switches[address]["spatial"]["reason"])

	def test_every_fitted_switch_is_normally_open(self) -> None:
		for address in range(1, 65):
			device = self.switches[address]
			if address in UNUSED_SWITCHES:
				self.assertEqual("unused", device["availability"])
				self.assertNotIn("normally_closed", device)
			else:
				self.assertEqual("used", device["availability"])
				self.assertIs(False, device["normally_closed"], address)
		for address in (33, 52, 53, 57, 58, 59):
			self.assertEqual("opto", self.switches[address]["physical"]["switch_type"])

	def test_the_german_scoreboard_switch_is_unused_on_the_l5_machine(self) -> None:
		device = self.switches[34]
		self.assertEqual("NOT USED", curate_space_station.ROM_SWITCH_NAMES[34])
		self.assertEqual("unused", device["spatial"]["reason"])
		self.assertIn("(German Score Board Sw)", device["physical"]["notes"])

	def test_insert_board_lamps_cover_both_production_boards(self) -> None:
		for address in INSERT_BOARD_LAMPS:
			lamp = self.lamps[address]
			self.assertEqual("cabinet_or_service", lamp["spatial"]["reason"])
			self.assertIn(curate_space_station.VARIANT_SOURCE, lamp["provenance"]["source_refs"])
			self.assertIn("Wheel Version", lamp["physical"]["notes"])
		self.assertEqual("optional", self.lamps[41]["availability"])
		self.assertEqual({"used"}, {self.lamps[a]["availability"] for a in INSERT_BOARD_LAMPS - {41}})
		self.assertIn("\"Wheel Version\"", (EXCERPTS / "production-variants.md").read_text(encoding="utf-8"))

	def test_three_bank_order_follows_the_manual_and_the_table(self) -> None:
		y = {address: self.switches[address]["spatial"]["placements"][0]["y"] for address in (57, 58, 59)}
		self.assertLess(y[57], y[58])
		self.assertLess(y[58], y[59])
		self.assertEqual("3-Bank Drop Target (Upper)", self.switches[57]["label"])
		self.assertIn("3 BANK BOTTOM", self.switches[57]["physical"]["notes"])

	def test_ten_point_rubbers_follow_the_machine_not_the_table_binding(self) -> None:
		top, low = self.switches[50]["spatial"]["placements"][0], self.switches[54]["spatial"]["placements"][0]
		self.assertLess(top["y"], low["y"])
		self.assertIn("sw54_rubber", self.switches[50]["physical"]["notes"])
		self.assertIn("crossed", self.switches[50]["physical"]["notes"])

	def test_gi_relays(self) -> None:
		for address, count in ((9, 58), (10, 25)):
			self.assertEqual("gi", self.solenoids[address]["kind"])
			self.assertEqual("observed" if address == 9 else "validated", self.solenoids[address]["spatial"]["status"])
			self.assertEqual(count, len(self.solenoids[address]["spatial"]["placements"]))
			self.assertEqual(count, self.solenoids[address]["physical"]["quantity"])
		whole = {p["id"]: (p["x"], p["y"]) for p in self.solenoids[9]["spatial"]["placements"]}
		self.assertEqual([f"device.playfield-g-i-relay.emitter.{number}" for number in range(1, 59)], list(whole))
		self.assertLessEqual({(p["x"], p["y"]) for p in self.solenoids[10]["spatial"]["placements"]}, set(whole.values()))
		# The three jet bumpers' bulbs share the bumpers' centres; the mini-playfield's four come from its assembly drawing.
		bumpers = [(p["x"], p["y"]) for a in (60, 61, 62) for p in self.switches[a]["spatial"]["placements"]]
		self.assertEqual(bumpers, list(whole.values())[51:54])
		self.assertEqual([(0.167, 0.105), (0.284, 0.113), (0.377, 0.112), (0.5, 0.094)], list(whole.values())[54:])
		self.assertEqual("cabinet_or_service", self.solenoids[11]["spatial"]["reason"])
		self.assertIn(10, self.runs["gameplay"]["solenoid_addresses_seen"])

	def test_top_panel_flashers_are_clamped_to_the_rear_edge(self) -> None:
		for address, count in ((15, 3), (29, 2)):
			placements = self.solenoids[address]["spatial"]["placements"]
			self.assertEqual(count, len(placements))
			self.assertEqual({0.0}, {p["y"] for p in placements})
		for address in (30, 31):
			self.assertEqual("cabinet_or_service", self.solenoids[address]["spatial"]["reason"])
		self.assertEqual(4, self.solenoids[25]["physical"]["quantity"])

	def test_space_station_homes_on_the_edge_into_52_open_53_closed(self) -> None:
		self.assertEqual("motor", self.solenoids[16]["kind"])
		pivot = curate_space_station.norm(*curate_space_station.STATION_PIVOT)
		for device in (self.solenoids[16], self.switches[52], self.switches[53]):
			placement = device["spatial"]["placements"][0]
			self.assertEqual(pivot, (placement["x"], placement["y"]))
			self.assertEqual("validated", placement["provenance"]["status"])
		for order in ("ccw", "cw"):
			note = self.runs[f"station-reactive-{order}"]["note"]
			events = [item.strip() for item in note.split(": ", 1)[1].split(";")]
			# The first release of the relay after the host's first pattern change is the ROM's homing stop.
			changed, pattern, stop_pattern = False, None, None
			for item in events:
				if "(52,53)=" in item:
					pattern = item.split("(52,53)=", 1)[1].split(" ")[0]
					changed = changed or pattern != "(0,0)"
				elif item.endswith("16=0") and changed:
					stop_pattern = pattern
					break
			self.assertEqual("(0,1)", stop_pattern, order)
		for name in ("boot-station-52", "boot-station-53", "boot-station-52-53", "boot-baseline"):
			self.assertIn("16: ", self.runs[name]["note"])

	def test_target_mechanism_lists_every_target_sensor(self) -> None:
		targets = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.targets-and-lanes")
		expected = [f"switch.matrix-{address}" for address in list(range(18, 32)) + [35, 50, 54]]
		self.assertEqual(expected, targets["sensors"])

	def test_knocker_is_in_the_backbox(self) -> None:
		self.assertEqual("cabinet_or_service", self.solenoids[7]["spatial"]["reason"])
		self.assertIn("B-10686-2", self.solenoids[7]["physical"]["notes"])
		self.assertIn("INSERT KNOCKER", self.solenoids[7]["physical"]["notes"])

	def test_legacy_aliases_are_carried_by_binding(self) -> None:
		def values(device: dict, namespace: str) -> set[str]:
			return {alias["value"] for alias in device["aliases"] if alias["namespace"] == namespace}

		self.assertIn("c_game_on", values(self.solenoids[23], "vpe-legacy.coil"))
		self.assertTrue({"1", "01", "001"} <= values(self.solenoids[1], "vpe-legacy.coil"))
		seed = load(curate_space_station.LEGACY_ALIAS_SEED_PATH)
		carried = sum(len(aliases) for addresses in seed["aliases"].values() for aliases in addresses.values())
		present = sum(1 for collection in ("inputs", "outputs") for device in self.definition[collection] for alias in device["aliases"] if alias["namespace"].startswith("vpe-legacy."))
		self.assertEqual(carried, present)

	def test_no_author_ready_record_is_left_behind(self) -> None:
		self.assertFalse(curate_space_station.STALE_DEFINITION_PATH.exists())
		self.assertEqual("partial", curate_space_station.DEFINITION_PATH.parent.parent.name)

	def test_parts_without_a_second_source_stay_observed(self) -> None:
		relay, panel, panel_ta, cover = (
			"device.playfield-g-i-relay", "device.playfield-top-panel-flashers", "device.playfield-top-panel-ta-flashers", "device.top-upper-playfield-es-flashers",
		)
		expected = {f"{relay}.emitter.{n}" for n in range(55, 59)} | {f"{panel}.emitter.{n}" for n in (1, 2, 3)} | {f"{panel_ta}.emitter.{n}" for n in (1, 2)} | {f"{cover}.emitter.1", "lamp.matrix-42.emitter.2"}
		observed = {
			p["id"] for c in ("inputs", "outputs") for d in self.definition[c] for p in (d.get("spatial") or {}).get("placements", [])
			if p["provenance"]["status"] != "validated"
		}
		self.assertEqual(expected, observed)
		located = {d["id"]: d["spatial"]["status"] for c in ("inputs", "outputs") for d in self.definition[c] if d.get("spatial")}
		self.assertEqual({relay, panel, panel_ta, cover, "lamp.matrix-42"}, {name for name, status in located.items() if status == "observed"})
		report = load(curate_space_station.SPATIAL_REPORT_PATH)
		self.assertEqual(expected, {name for entry in report["blockers"] for name in entry["placements"]})
		for entry in report["blockers"]:
			self.assertIn("Resolution path: ", entry["reason"])

	def test_the_mini_playfield_slots_do_not_surround_its_bulbs(self) -> None:
		drawing = load(curate_space_station.PHOTO_SEED_PATH)["mini_playfield"]
		corners = hull([tuple(pixel) for pixel in drawing["lane_slots"].values()])
		self.assertEqual([], [number for number, pixel in drawing["bulbs"].items() if inside(tuple(pixel), corners)])

	def test_every_callout_agrees_with_its_placement(self) -> None:
		decisions = drawing_callouts.evaluate(load(curate_space_station.CALLOUT_SEED_PATH), drawing_callouts.placements_of(curate_space_station.build_base()))
		self.assertEqual(119, len(decisions["placements"]))
		self.assertEqual([], [pid for pid, item in decisions["placements"].items() if not item["agrees"]])
		placements = [p for c in ("inputs", "outputs") for d in self.definition[c] for p in (d.get("spatial") or {}).get("placements", [])]
		# Every placement names the check it passed.
		for placement in placements:
			checked = {curate_space_station.CALLOUT_SOURCE, curate_space_station.PHOTO_SOURCE} & set(placement["provenance"]["source_refs"])
			# The solenoid drawing has no callout for the left dock's kickbig, which is projected onto its checked dock switch 47.
			self.assertEqual(placement["id"] != "device.left-dock-kickbig.effect", bool(checked), placement["id"])

	def test_the_relaunch_insert_has_two_bulbs_of_lamp_42(self) -> None:
		lamp = self.lamps[42]
		self.assertEqual(2, lamp["physical"]["quantity"])
		points = [(p["id"], p["x"], p["y"]) for p in lamp["spatial"]["placements"]]
		self.assertEqual([("lamp.matrix-42.emitter", 0.452, 0.784), ("lamp.matrix-42.emitter.2", 0.448, 0.82)], points)
		excerpt = (EXCERPTS / "mechanism-assemblies.md").read_text(encoding="utf-8")
		self.assertIn("| C-11917 | 5-lamp/2-flasher Assly |", excerpt)
		self.assertIn("#906", self.solenoids[25]["physical"]["notes"])

	def test_photographs_measure_the_reported_figures(self) -> None:
		cameras = load(curate_space_station.CAMERA_SEED_PATH)
		measured = curate_space_station.photo_measurement(load(curate_space_station.PHOTO_SEED_PATH), cameras)
		self.assertEqual(json.loads(json.dumps(measured)), load(curate_space_station.SPATIAL_REPORT_PATH)["photo_measurement"])
		self.assertEqual((51, 25), (measured["gi_holes"], measured["gi_letters_read"]))
		self.assertEqual(18, len(measured["cameras"]["parts"]))
		excerpt = (EXCERPTS / "playfield-photographs.md").read_text(encoding="utf-8")
		self.assertIn(curate_space_station.PHOTO_MANIFEST_SHA256, excerpt)
		views = [v for v in load(curate_space_station.PHOTO_SEED_PATH).values() if isinstance(v, dict) and "sha256" in v and v.get("root") != "manuals"]
		for view in views + [photo["image"] for photo in cameras["photos"].values()]:
			self.assertIn(view["sha256"], excerpt, view["path"])

	def test_photograph_readings_that_do_not_fit_are_refused(self) -> None:
		seed = load(curate_space_station.PHOTO_SEED_PATH)
		cameras = load(curate_space_station.CAMERA_SEED_PATH)

		def shift(*path, dx: float = 0, dy: float = 0):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path:
					place = place[key]
				place[0] += dx
				place[1] += dy
			return mutate

		def drop(*path):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path[:-1]:
					place = place[key]
				place.pop(path[-1])
			return mutate

		def swap(*path, first: str, second: str):
			def mutate(broken: dict) -> None:
				place = broken
				for key in path:
					place = place[key]
				place[first], place[second] = place[second], place[first]
			return mutate

		def stamp(letter: str, wrong: str):
			def mutate(broken: dict) -> None:
				next(read for read in broken["underside"]["gi_holes"].values() if read["letter"] == letter)["letter"] = wrong
			return mutate

		first, second = list(seed["underside"]["gi_holes"])[:2]
		cases = (
			(drop("underside", "inserts", "42"), "inserts are not all read"),
			(drop("underside", "edge", "rear left corner"), "rear corners are not both read"),
			(shift("underside", "inserts", "42", dx=60), "do not lead to the underside|does not fit the table"),
			(shift("underside", "switch_slots", "17", dx=60), "do not lead to the underside"),
			(shift("underside", "inserts", "56", dy=60), "score ladder's inserts are off"),
			(drop("underside", "gi_holes", first), "has no read hole"),
			(lambda broken: broken["underside"]["gi_holes"][first].update(pixel=list(broken["underside"]["gi_holes"][second]["pixel"])), "share a hole"),
			(shift("underside", "gi_holes", first, "pixel", dx=5000), "outside the features that hold the underside"),
			(shift("underside", "gi_holes", first, "pixel", dy=-50), "no hole under"),
			(stamp("W", "G"), "is stamped G"),
			(stamp("G", "W"), "is stamped W"),
			(shift("wired_underside", "lamp_sockets", "45", dx=60), "wired_underside photograph does not fit"),
			(shift("wired_underside", "flash_sockets", "left", dx=15), "flash socket is not under its table light"),
			(shift("wired_underside", "flash_sockets", "left", dy=-5000), "outside the features that hold its photograph"),
			(swap("wired_underside", "flash_sockets", first="left", second="right"), "flash socket is not under its table light"),
			(shift("lamp_board", "lamp_sockets", "44", dx=200), "lamp_board photograph does not fit"),
			(shift("lamp_board", "relaunch_sockets", "front", dx=200), "not on either side of the middle"),
			(swap("lamp_board", "relaunch_sockets", first="rear", second="front"), "not behind and in front"),
			(shift("mini_playfield", "lane_slots", "15", dx=40), "drawing's lanes are off"),
			(swap("mini_playfield", "bulbs", first="1", second="4"), "not numbered from left to right"),
		)
		for number, (mutate, message) in enumerate(cases):
			with self.subTest(number=number, message=message):
				broken = copy.deepcopy(seed)
				mutate(broken)
				with self.assertRaisesRegex(RuntimeError, message):
					curate_space_station.photo_measurement(broken, cameras)
		# A dome read somewhere else on every photograph, and a mini-playfield bulb drawn somewhere else, fail the cameras.
		broken = copy.deepcopy(cameras)
		for photo in broken["photos"].values():
			photo["reads"]["dome_left_rear"], photo["reads"]["dome_right_rear"] = photo["reads"]["dome_right_rear"], photo["reads"]["dome_left_rear"]
		with self.assertRaisesRegex(ValueError, "dome_left_rear"):
			curate_space_station.photo_measurement(seed, broken)
		broken = copy.deepcopy(seed)
		broken["mini_playfield"]["bulbs"]["1"][0] += 120
		with self.assertRaisesRegex(ValueError, "mini_1"):
			curate_space_station.photo_measurement(broken, cameras)

	def test_camera_checks_name_the_placements_they_confirm(self) -> None:
		cameras = load(curate_space_station.CAMERA_SEED_PATH)
		placements = {p["id"] for d in self.definition["outputs"] for p in (d.get("spatial") or {}).get("placements", [])}
		named = {part["placement"] for part in cameras["parts"].values()}
		self.assertLessEqual(named, placements)
		for address in (15, 26, 27, 28, 29):
			self.assertLessEqual({p["id"] for p in self.solenoids[address]["spatial"]["placements"]}, named, address)
		result = photo_cameras.evaluate(cameras, self._camera_objects())
		for name, part in result["parts"].items():
			self.assertLessEqual(part["offset"], 0.03, name)

	def _camera_objects(self) -> dict:
		width, height = curate_space_station.PLAYFIELD_WIDTH, curate_space_station.PLAYFIELD_HEIGHT
		objects = {f"l{address}": (x / width, y / height) for address, (x, y) in curate_space_station.LAMP_LIGHTS.items()}
		objects.update({name: (x / width, y / height) for lights in curate_space_station.FLASHER_LIGHTS.values() for name, (x, y) in lights})
		bulbs = load(curate_space_station.SPATIAL_REPORT_PATH)["photo_measurement"]["mini_playfield_bulbs"]
		objects.update({f"drawing bulb {number}": tuple(xy) for number, xy in bulbs.items()})
		return objects

	def test_manual_sources_carry_acquisition_provenance(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		for key in (curate_space_station.MANUAL_SOURCE, curate_space_station.AMENDMENT_SOURCE):
			source = sources[key]
			self.assertRegex(source["acquired_at"], r"^2026-10-23T\d\d:\d\d:\d\dZ$")
			self.assertTrue(source["sha256"] and source["original_filename"] and source["source_id"])
			self.assertIn("https://www.ipdb.org/files/2261/", source["locator"])
		self.assertIn("https://www.ipdb.org/machine.cgi?id=2261", sources[curate_space_station.MANUAL_SOURCE]["locator"])
		self.assertEqual(curate_space_station.EXTRACTION_MANIFEST_SHA256, sources[curate_space_station.VPX_EXTRACTION_SOURCE]["sha256"])

	def test_extraction_verifier_refuses_a_refreshed_manifest(self) -> None:
		import tempfile

		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			extraction = root / curate_space_station.EXTRACTION_RELATIVE_PATH
			extraction.mkdir(parents=True)
			(extraction / "script.vbs").write_bytes(b"altered\n")
			curate_space_station.write_extraction_manifest(root)
			with self.assertRaisesRegex(RuntimeError, "not the pinned one"):
				curate_space_station.verify_extraction_manifest(root)

	def test_excerpt_digests_match(self) -> None:
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				path = ROOT / excerpt["path"]
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {d["id"] for d in catalog["drivers"] if not d["id"].startswith("spstn_") and len(d["id"]) >= 5 and "_" in d["id"]}
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		texts += [path.read_text(encoding="utf-8") for path in EXCERPTS.glob("*.md")]
		for text in texts:
			words = set(re.findall(r"\b[a-z0-9]+_[a-z0-9_]+\b", text))
			self.assertEqual(set(), words & foreign)


class SpaceStationRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import space_station_runtime_evidence
		from pinmame_game_defs.jsonio import canonical_bytes

		review_root = space_station_runtime_evidence.working_root()
		if not (review_root / space_station_runtime_evidence.HARNESS_RELATIVE).is_dir():
			self.skipTest("retained Space Station runs are not present under this review-artifacts root")
		_, evidence = space_station_runtime_evidence.build(review_root)
		self.assertEqual(canonical_bytes(evidence), RUNTIME_PATH.read_bytes())

	def test_address_14_only_pulses_at_power_on_in_every_raw_run(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import space_station_runtime_evidence

		harness = space_station_runtime_evidence.working_root() / space_station_runtime_evidence.HARNESS_RELATIVE
		if not harness.is_dir():
			self.skipTest("retained Space Station runs are not present under this review-artifacts root")
		for name in space_station_runtime_evidence.RUN_NAMES:
			run = load(harness / name / "run.json")
			transitions = [(event["state"], event["time_s"]) for event in run["events"] if event["event"] == "solenoid" and event["number"] == 14]
			self.assertEqual([1, 0], [state for state, _ in transitions], name)
			self.assertLess(transitions[-1][1], 0.4, name)
			self.assertFalse(any(event["event"] == "solenoid" and event["number"] == 5 for event in run["events"]), name)

	def test_retained_extraction_matches_its_manifest(self) -> None:
		root = curate_space_station.configured_vpx_sources_root(required=False)
		if root is None:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		if not (root / curate_space_station.EXTRACTION_RELATIVE_PATH).is_dir():
			self.skipTest("retained Space Station extraction is not present under this root")
		curate_space_station.verify_extraction_manifest(root)

	def test_retained_photographs_match_their_manifest(self) -> None:
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not review:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		if not (Path(review) / curate_space_station.PHOTO_DIRECTORY).is_dir():
			self.skipTest("retained Space Station photographs are not present under this root")
		manuals = os.environ.get("PINMAME_MANUALS_ROOT")
		curate_space_station.verify_photographs(Path(review), Path(manuals) if manuals else None)
		with mock.patch.object(curate_space_station, "PHOTO_MANIFEST_SHA256", ""), self.assertRaisesRegex(RuntimeError, "photographs changed"):
			curate_space_station.verify_photographs(Path(review))

	def test_callout_renders_and_reads_are_unchanged(self) -> None:
		manuals = os.environ.get("PINMAME_MANUALS_ROOT")
		review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not manuals and not review:
			self.skipTest("no evidence roots configured")
		checked = drawing_callouts.verify_retained(
			load(curate_space_station.CALLOUT_SEED_PATH), ROOT, Path(manuals) if manuals else None, Path(review) if review else None
		)
		self.assertGreater(checked, 0)

	def test_rom_name_table_excerpt_matches_the_rom(self) -> None:
		roms = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
		if not roms:
			self.skipTest("PINMAME_ROM_LIBRARY_ROOT not configured")
		archive = Path(roms) / "spstn_l5.zip"
		if not archive.is_file():
			self.skipTest("spstn_l5 is not in this ROM library")
		import space_station_rom_name_tables

		results = {"spstn_l5": space_station_rom_name_tables.decode_set(archive)}
		self.assertEqual(curate_space_station.ROM_ARCHIVE_SHA256, results["spstn_l5"]["rom_archive_sha256"])
		self.assertEqual(space_station_rom_name_tables.render_markdown(results), (EXCERPTS / "rom-name-tables.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
	unittest.main()

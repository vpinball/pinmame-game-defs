from __future__ import annotations

import copy
import math
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_xmen_le_spatial as curator  # noqa: E402
import xmen_le_rom_names as rom_names  # noqa: E402
from pinmame_game_defs.jsonio import content_sha256, load_json  # noqa: E402

ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_ROM_LIBRARY_ROOT")


class XMenLimitedEditionSpatialTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(ROOT / curator.DEFINITION)
		cls.report = load_json(ROOT / curator.REPORT)
		cls.groups = {name: {d["binding"]["device"]: d for kind in ("inputs", "outputs") for d in cls.definition[kind] if d["binding"]["group"] == group} for group, name in curator.GROUPS.items()}

	@staticmethod
	def points(device: dict[str, object]) -> list[tuple[float, float]]:
		return [(placement["x"], placement["y"]) for placement in device["spatial"]["placements"]]

	def at(self, group: str, address: int) -> tuple[float, float]:
		return self.points(self.groups[group][address])[0]

	def located(self, group: str) -> set[int]:
		return {address for address, device in self.groups[group].items() if device["spatial"]["status"] == "validated"}

	def test_artifacts_are_generated_and_agree(self) -> None:
		for path, data in curator.artifacts().items():
			self.assertEqual(data, (ROOT / path).read_bytes(), path)
		curator.check()
		self.assertEqual(content_sha256(self.definition), self.report["definition_sha256"])
		self.assertEqual("pinmame-spatial-blockers", self.report["format"])

	def test_the_disc_flashers_stay_open(self) -> None:
		self.assertEqual({19, 20}, {address for address, d in self.groups["solenoid"].items() if d["spatial"]["status"] == "conflicted"})
		self.assertEqual(["conflicted"] * 4, [p["provenance"]["status"] for address in (19, 20) for p in self.groups["solenoid"][address]["spatial"]["placements"]])
		conflict, = self.definition["conflicts"]
		self.assertIn("Resolution path: ", conflict["description"])
		# Both pairs are diagonals of the disc, and together they are its four corners.
		pairs = [self.points(self.groups["solenoid"][address]) for address in (19, 20)]
		self.assertEqual(4, len({point for pair in pairs for point in pair}))
		for (ax, ay), (bx, by) in pairs:
			self.assertGreater(abs(ax - bx), .1)
			self.assertGreater(abs(ay - by), .04)

	def test_every_fitted_playfield_device_is_placed(self) -> None:
		self.assertEqual({1, 2, 4, 7, 8, *range(11, 15), *range(18, 37), 38, 39, 40, 41, 42, *range(47, 57), 81, 83} - {37}, self.located("switch"))
		self.assertEqual(({*range(1, 33)} - {8, 19, 20, 24, 28, 29}) | set(range(51, 59)), self.located("solenoid"))
		self.assertEqual({*range(17, 81)} - {39, 40, 44, 61, 62, 64}, self.located("lamp"))
		self.assertEqual({8: "cabinet_or_service", 24: "cabinet_or_service", 33: "virtual"}, {address: d["spatial"]["reason"] for address, d in self.groups["solenoid"].items() if "reason" in d["spatial"]})
		self.assertEqual({39: "cabinet_or_service", 40: "cabinet_or_service"}, {n: self.groups["lamp"][n]["spatial"]["reason"] for n in (39, 40)})
		self.assertEqual(curator.FLASHER_BULBS, {address: len(self.points(d)) for address, d in self.groups["solenoid"].items() if d["kind"] == "flasher"})
		gi = self.groups["gi"][0]
		self.assertEqual((46, 46), (gi["physical"]["quantity"], len(set(self.points(gi)))))
		self.assertEqual(6, sum(1 for _, y in self.points(gi) if y == 0))
		self.assertLess(max(x for x, _ in self.points(self.groups["solenoid"][28])), min(x for x, _ in self.points(self.groups["solenoid"][29])))

	def test_placements_follow_the_playfield(self) -> None:
		for switch, coil, lamp in ((30, 9, 43), (31, 10, 42), (32, 11, 41)):
			self.assertEqual({self.at("switch", switch)}, {self.at("solenoid", coil), self.at("lamp", lamp)})
		for switch, coil in ((81, 16), (83, 15), (55, 5), (21, 1)):
			self.assertEqual(self.at("switch", switch), self.at("solenoid", coil))
		self.assertEqual([53, 38, 39, 40], sorted((38, 39, 40, 53), key=lambda n: -self.at("switch", n)[1]))
		self.assertEqual([18, 19, 20, 21], sorted(range(18, 22), key=lambda n: self.at("switch", n)[0]))
		# The motor stands between its two limit switches, under the right ramp.
		self.assertLess(self.at("switch", 34)[0], self.at("solenoid", 27)[0])
		self.assertLess(self.at("solenoid", 27)[0], self.at("switch", 35)[0])
		# Each slingshot has two contacts, one behind the other; the bulbs of 22 stand right and left.
		for address in (26, 27):
			rear, front = self.points(self.groups["switch"][address])
			self.assertLess(rear[1], front[1])
		right, left = self.points(self.groups["solenoid"][22])
		self.assertGreater(right[0], left[0] + .1)

	def test_own_chart_settles_types_parts_and_supplies(self) -> None:
		types = {address: d.get("physical", {}).get("switch_type") for address, d in self.groups["switch"].items()}
		self.assertEqual({"microswitch"}, {types[n] for n in (11, 12, 13, 34, 35, 48, 52, 56)})
		self.assertEqual({"leaf"}, {types[n] for n in (36, 50, 51, 53)})
		self.assertEqual({"opto"}, {types[n] for n in (21, 22, 38, 39, 40)})
		self.assertEqual({"unknown"}, {types[n] for n in (1, 2, 7, 8, 41, 42)})
		outputs = self.groups["solenoid"]
		self.assertEqual({"relay"}, {outputs[n]["kind"] for n in (54, 55, 56)})
		self.assertEqual({"190-5004-00"}, {outputs[n]["physical"]["part_number"] for n in (54, 55, 56)})
		self.assertEqual({(50, "VIO-YEL"), (50, "VIO"), (20, "BRN")}, {(outputs[n]["wiring"]["nominal_voltage_v"], outputs[n]["wiring"]["power_wire"]) for n in range(51, 59)})
		self.assertEqual({"used"}, {self.groups["lamp"][n]["availability"] for n in (40, 63)})

	def test_what_rests_on_the_drawing_alone_is_listed(self) -> None:
		single = self.report["single_drawing"]
		self.assertEqual(["arch-left", "arch-right", "disc-front-right", "disc-rear-right", "diverter", "iceman-left-limit", "iceman-motor", "iceman-right-limit", "launch", "sling-coil-left", "sling-coil-right"], single["measured_inside_the_controls"])
		self.assertEqual([], single["measured_beyond_the_controls"])
		self.assertEqual(["trough-2", "trough-3", "trough-4"], single["projected"])
		# Every device with such a place says so, and no other device does.
		names = {position: key for key, places in curator.plan().items() for position in places.values()}
		expected = {names[position] for position in single["measured_inside_the_controls"]}
		self.assertEqual(expected, {(group, address) for group, devices in self.groups.items() for address, device in devices.items() if "on one drawing alone" in device.get("physical", {}).get("notes", "")})
		# Another page of the same drawing is no confirmation, a hole of the board is.
		page = {"basis": "drawing, PDF page 42", "checks": [{"page": "page-061", "offset": 0.0}]}
		hole = {"basis": "drawing, PDF page 42", "checks": [{"page": "board", "offset": 0.0}]}
		self.assertEqual(["launch"], curator.single_drawing({"launch": page, "diverter": hole})["measured_inside_the_controls"])

	def test_the_back_panel_is_observed(self) -> None:
		observed = {(group, address): [p for p in device["spatial"].get("placements", []) if p["provenance"]["status"] == "observed"] for group, devices in self.groups.items() for address, device in devices.items()}
		self.assertEqual({("gi", 0): 6, ("solenoid", 28): 3, ("solenoid", 29): 3}, {key: len(places) for key, places in observed.items() if places})
		self.assertEqual(["observed"] * 3, [self.groups[group][address]["spatial"]["status"] for group, address in (("gi", 0), ("solenoid", 28), ("solenoid", 29))])
		self.assertEqual({0.0}, {place["y"] for places in observed.values() for place in places})
		# The places are those of the Pro's record, whose photographs give the scale, and each placement cites them.
		known, places = curator.positions(ROOT)["positions"], curator.pro.positions(ROOT)["positions"]
		self.assertEqual({name: places[name]["x"] for name in (*curator.PANEL_GI, *curator.PANEL_FLASHERS)}, {name: known[name]["x"] for name in known if name.startswith("panel-")})
		scale = set(curator.scale_photographs(ROOT))
		self.assertEqual(4, len(scale))
		for place in (place for places in observed.values() for place in places):
			self.assertLess(scale, set(place["provenance"]["source_refs"]))
		self.assertLessEqual(scale, {source["id"] for source in self.definition["sources"]})
		self.assertEqual({self.groups["gi"][0]["id"], self.groups["solenoid"][28]["id"], self.groups["solenoid"][29]["id"]}, set(self.report["unresolved"][1]["devices"]))

	def test_places_that_the_drawings_misled(self) -> None:
		seed = curator.read_seed(ROOT, curator.REGISTER)
		# The contacts of targets 7 and 8 stand in the opening of the bare Limited Edition board.
		for address in (7, 8):
			x, _ = self.at("switch", address)
			self.assertTrue(1543 / 1844 < x < 1571 / 1844, address)
			self.assertIn(curator.BOARD_PICTURE, self.groups["switch"][address]["spatial"]["placements"][0]["provenance"]["source_refs"])
		pixel, image = seed["pages"]["board"]["reads"]["lamp-32"]["pixel"], seed["pages"]["board"]["image"]
		self.assertEqual((round(pixel[0] / image["width"], 3), round(pixel[1] / image["height"], 3)), self.at("lamp", 32))
		# The right spotlight stands by the front contact of its slingshot, not by the rear one.
		spot, = [(p["x"], p["y"]) for p in self.groups["gi"][0]["spatial"]["placements"] if p["id"].endswith(".base.02")]
		rear, front = self.points(self.groups["switch"][27])
		self.assertLess(math.dist(spot, front), .01)
		self.assertGreater(math.dist(spot, rear), .04)

	def test_position_checks_can_fail(self) -> None:
		seed, objects = curator.read_seed(ROOT, curator.REGISTER), curator.read_seed(ROOT, curator.OBJECTS)
		known = curator.positions(ROOT)["positions"]

		def rejected(change) -> None:
			mutated = copy.deepcopy(seed)
			change(mutated)
			with patch.object(curator, "read_seed", side_effect=lambda root, path: {curator.REGISTER: mutated, curator.OBJECTS: objects}[path]), self.assertRaises(ValueError):
				curator.positions(ROOT)

		def shift(page: str, read: str, pixels: float):
			def change(mutated) -> None:
				mutated["pages"][page]["reads"][read]["pixel"][0] += pixels
			return change

		for name in ("lamp-20", "disc-rear-left", "gi-14", "relay-disc"):
			pages = [key for key, item in seed["pages"].items() if name in item["reads"]]
			self.assertTrue(pages, name)
			for page in pages:
				rejected(shift(page, name, 90))
		# The bare board, the openings in it, the undersides and the photographs can each refute the drawing.
		for name in seed["pages"]["board"]["reads"]:
			with self.subTest(read=name):
				rejected(shift("board", name, 80))
		for name, opening in seed["openings"]["parts"].items():
			def moved(mutated, opening=opening) -> None:
				mutated["openings"]["outlines"][opening] = [[x + 250, y] for x, y in mutated["openings"]["outlines"][opening]]
			with self.subTest(name=name):
				rejected(moved)
		for page, parts in seed["underside"]["confirmed"].items():
			for name in parts:
				def aside(mutated, page=page, name=name) -> None:
					mutated["underside"]["confirmed"][page][name][0] += 120
				with self.subTest(page=page, name=name):
					rejected(aside)
		for name, reads in seed["raised"]["agreement"].items():
			def displaced(mutated, reads=reads) -> None:
				for item in mutated["photographs"].values():
					for read in reads:
						if read in item["reads"]:
							item["reads"][read][0] += 200
			with self.subTest(name=name):
				rejected(displaced)
		rejected(shift("page-042", seed["iceman"]["motor"], 90))
		rejected(shift("page-061", seed["arch"]["bulb"], 90))
		# A part that is read 90 pixels aside in one photograph is refused, or the other photographs hold it in place.
		refused = 0
		for name, part in seed["raised"]["positions"].items():
			for photo, item in seed["photographs"].items():
				reads = [read for read in part["reads"] if read in item["reads"]]
				if not reads:
					continue
				mutated = copy.deepcopy(seed)
				for read in reads:
					mutated["photographs"][photo]["reads"][read][0] += 90
				with patch.object(curator, "read_seed", side_effect=lambda root, path: {curator.REGISTER: mutated, curator.OBJECTS: objects}[path]):
					try:
						moved = curator.positions(ROOT)["positions"][name]
					except ValueError:
						refused += 1
						continue
				self.assertLess(max(abs(moved[axis] - known[name][axis]) for axis in "xy"), .01, (name, photo))
		self.assertGreater(refused, 10)
		rejected(lambda mutated: mutated["edge"].popitem())
		rejected(lambda mutated: mutated["callout_exceptions"].popitem())
		rejected(lambda mutated: mutated["callout_exceptions"].update({"lane-slot": "not needed"}))

	def test_a_chase_is_found_only_when_every_flasher_comes_alone(self) -> None:
		order = [n for n in curator.FLASHER_BULBS if n != 30]
		events = [{"event": "solenoid", "number": n, "state": 1, "time_s": i * .1} for i, n in enumerate(order)]
		self.assertEqual(1, len(curator.chases({"events": events})))
		together = copy.deepcopy(events)
		together[order.index(20)]["time_s"] = together[order.index(19)]["time_s"]
		self.assertEqual([], curator.chases({"events": together}))
		swapped = copy.deepcopy(events)
		swapped[2]["number"], swapped[3]["number"] = 20, 19
		self.assertEqual([], curator.chases({"events": swapped}))

	def test_generation_is_idempotent_and_refuses_other_records(self) -> None:
		with tempfile.TemporaryDirectory() as folder:
			root = Path(folder)
			curator.generate(root)
			first = (root / curator.DEFINITION).read_bytes()
			curator.generate(root)
			self.assertEqual(first, (root / curator.DEFINITION).read_bytes())
			curator.check(root)
			(root / curator.DEFINITION).write_bytes(first + b"\n")
			with self.assertRaisesRegex(RuntimeError, "generated artifact drift"):
				curator.check(root)
			(root / curator.AUTHOR_READY).parent.mkdir(parents=True)
			(root / curator.AUTHOR_READY).write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "author-ready record"):
				curator.generate(root)
		with patch.dict(curator.PINS, {curator.REGISTER: "changed"}), self.assertRaisesRegex(RuntimeError, "seed changed"):
			curator.read_seed(ROOT, curator.REGISTER)

	def test_files_contain_no_developer_paths(self) -> None:
		for path in (curator.DEFINITION, curator.REPORT, curator.KNOWLEDGE, *curator.PINS, Path("tools/curate_xmen_le_spatial.py"), Path("tools/xmen_le_rom_names.py")):
			self.assertNotRegex((ROOT / path).read_text(encoding="utf-8"), re.compile(r"(?i)\b[a-z]:[\\/]"), path)

	def test_rom_reader_refuses_another_library(self) -> None:
		with tempfile.TemporaryDirectory() as folder, self.assertRaises((FileNotFoundError, RuntimeError, ValueError)):
			rom_names.rom_image(Path(folder))

	def test_retained_sources_are_the_cited_ones(self) -> None:
		if not any(os.environ.get(name) for name in ROOTS):
			self.skipTest("no evidence root is configured")
		curator.verify_external(ROOT)

	def test_a_wrong_evidence_root_fails(self) -> None:
		with tempfile.TemporaryDirectory() as folder:
			for name in ROOTS:
				with patch.dict(os.environ, {name: folder}, clear=True), self.assertRaises((FileNotFoundError, RuntimeError, ValueError), msg=name):
					curator.verify_external(ROOT)


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import base64
import copy
import json
import os
import re
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_xmen  # noqa: E402
import curate_xmen_pro_spatial as curator  # noqa: E402
import xmen_pro_harness as dmd  # noqa: E402
import xmen_pro_rom_names as rom_names  # noqa: E402
import xmen_pro_vpt_geometry as biff  # noqa: E402
from build_external_evidence_manifest import write_manifest  # noqa: E402
from pinmame_game_defs.jsonio import content_sha256, load_json  # noqa: E402

ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_ROM_LIBRARY_ROOT")


def record(tag: str, payload: bytes = b"") -> bytes:
	return struct.pack("<I", len(payload) + 4) + tag.encode("ascii") + payload


def light(*extra: bytes) -> bytes:
	return struct.pack("<I", 7) + record("VCEN", struct.pack("<ff", 40.25, 100.5)) + record("NAME", struct.pack("<I", 4) + "l3".encode("utf-16-le")) + b"".join(extra) + record("ENDB")


class XMenProSpatialTests(unittest.TestCase):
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
		return {address for address, device in self.groups[group].items() if device["spatial"]["status"] in {"validated", "observed"}}

	def test_artifacts_are_generated_and_agree(self) -> None:
		for path, data in curator.artifacts().items():
			self.assertEqual(data, (ROOT / path).read_bytes(), path)
		curator.check()
		self.assertEqual(content_sha256(self.definition), self.report["definition_sha256"])
		self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual({"spatial_placement": "observed"}, {name: status for name, status in self.definition["coverage"]["dimensions"].items() if status != "validated"})

	def test_every_fitted_playfield_device_is_placed(self) -> None:
		self.assertEqual({1, 2, 4, 7, 8, 11, 13, 14, *range(18, 34), 36, *range(38, 43), *range(47, 50), 52, 53, 54, 55, 81, 83}, self.located("switch"))
		self.assertEqual({*range(1, 33)} - {8, 19, 20, 23, 24, 30}, self.located("solenoid"))
		self.assertEqual({*range(3, 26), *range(28, 32), *range(33, 39), *range(43, 58), 59, 60, 61, 62, *range(65, 72)}, self.located("lamp"))
		self.assertEqual({8: "cabinet_or_service", 19: "unused", 20: "unused", 23: "unused", 24: "cabinet_or_service", 30: "unused", 33: "virtual"}, {address: d["spatial"]["reason"] for address, d in self.groups["solenoid"].items() if "reason" in d["spatial"]})
		self.assertEqual({17: 2, 18: 2, 21: 1, 22: 2, 25: 1, 27: 1, 28: 3, 29: 3, 31: 1}, {address: len(self.points(d)) for address, d in self.groups["solenoid"].items() if d["kind"] == "flasher"})
		gi = self.groups["gi"][0]
		self.assertEqual((38, 36), (gi["physical"]["quantity"], len(self.points(gi))))
		display = self.definition["displays"][0]["spatial"]
		self.assertEqual("cabinet_or_service", display["reason"])
		self.assertIn(curator.CABINET_SOURCE, display["provenance"]["source_refs"])
		# Two rows of six at the rear edge: general illumination in the panel's sockets, flashers hanging below.
		self.assertEqual(6, sum(1 for _, y in self.points(gi) if y == 0))
		self.assertEqual(6, sum(1 for address in (28, 29) for _, y in self.points(self.groups["solenoid"][address]) if y == 0))
		self.assertLess(max(x for x, _ in self.points(self.groups["solenoid"][28])), min(x for x, _ in self.points(self.groups["solenoid"][29])))

	def test_back_panel_bulbs_stay_observed(self) -> None:
		observed = {placement["id"]: placement["x"] for kind in ("inputs", "outputs") for device in self.definition[kind] for placement in device["spatial"].get("placements", []) if placement["provenance"]["status"] != "validated"}
		self.assertEqual(12, len(observed))
		self.assertEqual({.204, .325, .444, .562, .684, .806, .235, .355, .473, .532, .653, .775}, set(observed.values()))
		self.assertEqual({("gi", 0), ("solenoid", 28), ("solenoid", 29)}, {(name, address) for name, devices in self.groups.items() for address, device in devices.items() if device["spatial"]["status"] == "observed"})
		panel = self.report["back_panel"]
		twice = {name: bulb for name, bulb in panel["bulbs"].items() if len(bulb["photographs"]) > 1}
		self.assertEqual({"panel-2"}, set(panel["bulbs"]) - set(twice))
		self.assertEqual({"panel-1", "panel-3", "panel-4"}, {name for name, bulb in twice.items() if bulb["farthest_along"] <= panel["agreement_limit"]})
		self.assertTrue(all(max(map(abs, bulb["depth"])) > panel["depth_limit"] for bulb in twice.values()))
		self.assertLessEqual(panel["screws"]["panel-screw-right"]["offset"], .005)

	def test_back_panel_refuses_shared_photographs_and_a_wrong_scale(self) -> None:
		seed = load_json(ROOT / curator.PANEL)
		shared = copy.deepcopy(seed)
		shared["bulbs"]["panel-2"] = ["sale-22-13"]
		with self.assertRaisesRegex(ValueError, "may not show the bulbs"):
			curator.back_panel(shared)
		moved = copy.deepcopy(seed)
		for key in moved["parts"]["panel-screw-middle"]["reads"]:
			moved["photos"][key]["reads"]["panel-screw-middle"][0] -= 90
		with self.assertRaisesRegex(ValueError, "away from the drawing|reads disagree"):
			curator.back_panel(moved)
		missing = copy.deepcopy(seed)
		missing["drawing"]["holes"].pop("panel-flash-3")
		with self.assertRaisesRegex(ValueError, "twelve sockets"):
			curator.back_panel(missing)

	def test_parts_on_one_drawing_say_so(self) -> None:
		for address in (2, 13, 14, 26):
			self.assertIn("rests on one drawing alone", self.groups["solenoid"][address]["physical"]["notes"])

	def test_placements_follow_the_playfield(self) -> None:
		for switch, coil, lamp in ((30, 9, 60), (31, 10, 61), (32, 11, 62)):
			self.assertEqual({self.at("switch", switch)}, {self.at("solenoid", coil), self.at("lamp", lamp)})
		for switch, coil in ((81, 16), (83, 15), (55, 5), (21, 1)):
			self.assertEqual(self.at("switch", switch), self.at("solenoid", coil))
		# The lock runs from its open end to the rear; the trough from the up-kicker to the left.
		self.assertEqual([53, 38, 39, 40], sorted((38, 39, 40, 53), key=lambda n: -self.at("switch", n)[1]))
		self.assertEqual([18, 19, 20, 21], sorted(range(18, 22), key=lambda n: self.at("switch", n)[0]))
		self.assertGreater(self.at("solenoid", 6)[1], self.at("switch", 53)[1])
		self.assertLess(self.at("solenoid", 15)[0], self.at("solenoid", 16)[0])
		self.assertLess(self.at("solenoid", 12)[1], self.at("solenoid", 16)[1])
		# Lamp 59 lights the scoop; the table's reflection for it lies on the board in front of the bulb.
		self.assertLess(abs(self.at("lamp", 59)[0] - self.at("switch", 4)[0]), .02)

	def test_lamp_59_is_a_bulb_that_chart_rom_and_drawing_name(self) -> None:
		lamp = self.groups["lamp"][59]
		self.assertEqual(("Left eject top", "used", "validated"), (lamp["label"], lamp["availability"], lamp["provenance"]["status"]))
		reading = next(row for row in load_json(ROOT / curator.READINGS)["runs"]["lamp"]["readings"] if row["address"] == 59)
		self.assertEqual("LEFT EJECT TOP", reading["interpreted_text"])
		self.assertIn("59", self.report["printed_numbers"]["offsets"]["scoop-bulb"]["number"])

	def test_unfitted_outputs_have_no_load(self) -> None:
		names = load_json(ROOT / curator.ROM_NAMES)
		self.assertEqual(set(curator.UNUSED_OUTPUTS), {row["address"] for row in names["outputs"] if not row["device"]})
		self.assertFalse(set(curator.UNUSED_OUTPUTS) & {row["address"] for row in load_json(ROOT / curator.READINGS)["runs"]["coil"]["readings"]})
		for address in curator.UNUSED_OUTPUTS:
			device = self.groups["solenoid"][address]
			self.assertEqual(("unused", "control_signal"), (device["availability"], device["kind"]))
			self.assertFalse({"power_wire", "power_connection", "nominal_voltage_v"} & set(device["wiring"]))
		self.assertEqual("unused", self.groups["switch"][12]["availability"])
		self.assertIn("LEFT SPINNER", self.groups["switch"][12]["physical"]["notes"])

	def test_switch_types_follow_the_pros_own_part_numbers(self) -> None:
		types = {address: d.get("physical", {}).get("switch_type") for address, d in self.groups["switch"].items()}
		self.assertEqual({"microswitch"}, {types[n] for n in (11, 13, 48, 52)})
		self.assertEqual({"leaf"}, {types[n] for n in (14, 24, 25, 28, 29, 33, 49, 53, 54)})
		self.assertEqual({"opto"}, {types[n] for n in (21, 22, 38, 39, 40)})
		self.assertEqual("leaf", types[36])
		# No page draws the contacts of the stand-up targets.
		self.assertEqual({"unknown"}, {types[n] for n in (1, 2, 7, 8, 41, 42)})

	def test_only_four_coils_and_the_trough_rest_on_the_drawing_alone(self) -> None:
		single = self.report["single_drawing"]
		self.assertEqual(["diverter", "launch", "sling-coil-left", "sling-coil-right"], single["measured_inside_the_controls"])
		self.assertEqual([], single["measured_beyond_the_controls"])
		self.assertEqual(["trough-2", "trough-3", "trough-4"], single["projected"])
		# Another page of the same drawing is no confirmation.
		drawn = {"measured": {"basis": "drawing", "checks": [{"page": "page-014", "offset": 0.0}]}, "seen": {"basis": "drawing", "checks": [{"page": "board", "offset": 0.0}]}}
		self.assertEqual(["measured"], curator.single_drawing(drawn)["measured_inside_the_controls"])

	def test_brotherhood_targets_stand_in_their_opening(self) -> None:
		for address in (7, 8):
			x, _ = self.at("switch", address)
			self.assertTrue(854 / 1024 < x < 882 / 1024, address)
			self.assertIn(curator.BOARD_PICTURE, self.groups["switch"][address]["spatial"]["placements"][0]["provenance"]["source_refs"])

	def test_shoot_again_follows_the_board_and_not_the_drawing(self) -> None:
		seed = curator.read_seed(ROOT, curator.REGISTER)
		pixel, image = seed["pages"]["board"]["reads"]["lamp-3"]["pixel"], seed["pages"]["board"]["image"]
		self.assertEqual((round(pixel[0] / image["width"], 3), round(pixel[1] / image["height"], 3)), self.at("lamp", 3))
		self.assertIn(curator.BOARD_PICTURE, self.groups["lamp"][3]["spatial"]["placements"][0]["provenance"]["source_refs"])
		checks = self.report["positions"]["lamp-3"]["checks"]
		self.assertLess(next(check["offset"] for check in checks if "object" in check), .01)
		self.assertGreater(min(check["offset"] for check in checks if "page" in check), .015)

	def test_control_pins_follow_the_pros_board(self) -> None:
		wiring = {address: d["wiring"] for address, d in self.groups["solenoid"].items() if "wiring" in d}
		pins = [item["control_connection"] for item in wiring.values()]
		self.assertEqual((32, 32), (len(pins), len(set(pins))))
		self.assertEqual(["J9-P1", "J9-P9"], [wiring[n]["control_connection"] for n in (9, 16)])
		self.assertIn("prints control pin J8-P1", self.groups["solenoid"][9]["physical"]["notes"])

	def test_position_checks_can_fail(self) -> None:
		seed, objects, panel = (curator.read_seed(ROOT, path) for path in (curator.REGISTER, curator.OBJECTS, curator.PANEL))
		self.assertTrue(all(item["checks"] for item in curator.positions(ROOT)["positions"].values()))

		def rejected(change) -> None:
			mutated = copy.deepcopy(seed)
			change(mutated)
			with patch.object(curator, "read_seed", side_effect=lambda root, path: {curator.REGISTER: mutated, curator.OBJECTS: objects, curator.PANEL: panel}[path]), self.assertRaises(ValueError):
				curator.positions(ROOT)

		def shift(page: str, read: str, pixels: float):
			def change(mutated) -> None:
				mutated["pages"][page]["reads"][read]["pixel"][0] += pixels
			return change

		for name in ("lamp-20", "flash-25", "gi-14"):
			for page in (key for key, item in seed["pages"].items() if name in item["reads"]):
				rejected(shift(page, name, 60))
		rejected(shift("page-020", "callout-59", -120))
		# The bare board, the openings in it and the underside can each refute the drawing.
		for name in seed["pages"]["board"]["reads"]:
			rejected(shift("board", name, 45))
		rejected(shift("underside", "eject-coil", 40))
		for name, opening in seed["openings"]["parts"].items():
			def moved(mutated, opening=opening) -> None:
				mutated["openings"]["outlines"][opening] = [[x + 120, y] for x, y in mutated["openings"]["outlines"][opening]]
			with self.subTest(name=name):
				rejected(moved)
		for name in ("dome-left-rear", "dome-left-front", "dome-right-front", "spot-left", "spot-right"):
			reads = seed["raised"]["agreement"][name]

			def displaced(mutated, reads=reads) -> None:
				for item in mutated["photographs"].values():
					for read in reads:
						if read in item["reads"]:
							item["reads"][read][0] += 200
			rejected(displaced)
		rejected(shift("page-014", "callout-36", 120))
		# A part that is read 90 of 3000 pixels too far to the side in any one photograph is noticed.
		for part in seed["raised"]["positions"].values():
			for photo, item in seed["photographs"].items():
				reads = [read for read in part["reads"] if read in item["reads"]]

				def aside(mutated, photo=photo, reads=reads) -> None:
					for read in reads:
						mutated["photographs"][photo]["reads"][read][0] += 90
				if reads:
					rejected(aside)
		rejected(lambda mutated: mutated["edge"].pop("launch"))
		rejected(lambda mutated: mutated["callout_exceptions"].pop("spotlight-27"))
		rejected(lambda mutated: mutated["callout_exceptions"].update({"lane-slot": "not needed"}))
		rejected(lambda mutated: mutated["back_panel"]["photograph"]["sockets"].pop())
		rejected(lambda mutated: mutated["back_panel"]["photograph"].update(bulbs=[x + 90 for x in mutated["back_panel"]["photograph"]["bulbs"]]))

	def test_curator_refuses_changed_seeds_artifacts_and_an_old_author_ready_record(self) -> None:
		with patch.dict(curator.PINS, {curator.REGISTER: "changed"}), self.assertRaisesRegex(RuntimeError, "seed changed"):
			curator.read_seed(ROOT, curator.REGISTER)
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			(target / "note.md").write_bytes(b"edited by hand\n")
			with patch.object(curator, "artifacts", return_value={Path("new.json"): b"{}\n", Path("note.md"): b"generated\n"}), self.assertRaisesRegex(RuntimeError, "refusing to overwrite"):
				curator.generate(target)
			self.assertEqual(["note.md"], [path.name for path in target.iterdir()])
			(target / curator.AUTHOR_READY).parent.mkdir(parents=True)
			(target / curator.AUTHOR_READY).write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to write"):
				curator.generate(target)

	def test_combined_curator_verifies_the_evidence_before_it_writes(self) -> None:
		with patch.object(curator, "verify_external", side_effect=RuntimeError("retained pictures changed")), patch("curate_xmen_le_spatial.generate") as limited, patch.object(curator, "generate") as pro, patch.object(curate_xmen, "write_json") as written:
			with self.assertRaisesRegex(RuntimeError, "retained pictures changed"):
				curate_xmen.main()
			for call in (limited, pro, written):
				call.assert_not_called()

	def test_files_contain_no_developer_paths(self) -> None:
		for path in (curator.DEFINITION, curator.REPORT, curator.KNOWLEDGE, *curator.PINS, Path("tools/curate_xmen_pro_spatial.py")):
			self.assertNotRegex((ROOT / path).read_text(encoding="utf-8"), re.compile(r"(?i)\b[a-z]:[\\/]"), path)

	def test_table_reader_rejects_truncated_duplicate_and_nonfinite_coordinates(self) -> None:
		self.assertEqual([40.25, 100.5], biff.item(light(), "GameStg/GameItem0")["center"])
		here, name = struct.pack("<ff", 40.25, 100.5), "l3".encode("utf-16-le")
		for data in (light()[:-1], light(record("VCEN", struct.pack("<ff", 0, 0))), light().replace(here, struct.pack("<ff", float("nan"), 0)), light().replace(struct.pack("<I", 4) + name, struct.pack("<I", 8) + name)):
			with self.assertRaises((ValueError, UnicodeError, struct.error)):
				biff.item(data, "GameStg/GameItem0")

	def test_another_raw_tree_is_not_accepted_as_the_table(self) -> None:
		with tempfile.TemporaryDirectory() as folder:
			(Path(folder) / "arbitrary").write_text("changed")
			write_manifest(Path(folder), "xmn_151")
			with self.assertRaisesRegex(ValueError, "differs from the exact"):
				biff.recover(Path(folder))

	def test_display_titles_must_match_exactly(self) -> None:
		with self.assertRaises(ValueError):
			dmd.check_targets({"actions": [{"type": "pulse_until_display", "texts": ["SWITCH TEST"]}]})
		self.assertEqual([], dmd.match_titles(bytes(4096), 128, 32))
		for title, data in dmd.TEMPLATES.items():
			frame, mask = bytearray(4096), base64.b64decode(data["mask"])
			(first, last), (left, right) = data["rows"], data["columns"]
			for index, (y, x) in enumerate((y, x) for y in range(first, last + 1) for x in range(left, right)):
				frame[y * 128 + x] = mask[index]
			self.assertIn(title, dmd.match_titles(frame, 128, 32))
			frame[next(i for i, value in enumerate(frame) if value)] = 0
			self.assertNotIn(title, dmd.match_titles(frame, 128, 32))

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

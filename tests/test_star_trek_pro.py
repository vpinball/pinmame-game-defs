from __future__ import annotations

import json
import math
import os
from pathlib import Path
import sys
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_star_trek_pro as curator  # noqa: E402
import star_trek_pro_runtime as runtime  # noqa: E402


def load(path: str) -> dict:
	return json.loads((ROOT / path).read_text(encoding="utf-8"))


def places(device: dict) -> list[tuple[float, float]]:
	return [(spot["x"], spot["y"]) for spot in device.get("spatial", {}).get("placements", [])]


class StarTrekProTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(curator.PARTIAL_PATH)
		cls.report = load(curator.REPORT_PATH)
		cls.lamps, cls.solenoids, cls.switches = ({item["binding"]["device"]: item for item in cls.definition[collection] if item["binding"]["group"] == group} for collection, group in (("outputs", "pinmame.output.lamp"), ("outputs", "pinmame.output.solenoid"), ("inputs", "pinmame.input.switch")))

	def summary(self, kind: str) -> dict:
		return load(f"evidence/runtime/sam/{runtime.output_name(kind)}")["runtime"]

	def test_the_files_are_what_the_curator_builds(self) -> None:
		for path, content in curator.build().items():
			self.assertEqual(content, (ROOT / path).read_bytes(), path)

	def test_every_lamp_has_the_name_and_wires_of_the_single_lamp_test(self) -> None:
		self.assertEqual(set(range(1, 81)), set(self.lamps))
		shots = self.summary("lamp-test-sweep")["observations"]["diagnostic_snapshots"]
		self.assertEqual(82, len(shots))
		for address, lamp in self.lamps.items():
			name, drive, back = curator.SERVICE["lamps"][str(address)]
			self.assertEqual((drive, back), (lamp["wiring"]["drive_wire"], lamp["wiring"]["return_wire"]))
			self.assertIn(f"'{name}'", lamp["physical"]["notes"])
			self.assertIn(curator.LAMP_TEST, lamp["provenance"]["source_refs"])
			self.assertEqual(f"SINGLE LAMP TEST / {name} / LAMP #{address} / {drive} / {back}", shots[address - 1]["interpreted_text"])
		self.assertEqual([80], [address for address, lamp in self.lamps.items() if lamp["availability"] != "used"])

	def test_the_lamps_that_had_the_wrong_name(self) -> None:
		expected = {
			25: ("lamp.left-eject-emblem-red", (0.210084, 0.653302)), 26: ("lamp.left-orbit-emblem-red", (0.274947, 0.586128)), 29: ("lamp.left-ramp-emblem-red", (0.381828, 0.367106)),
			32: ("lamp.left-eject-enterprise-arrow", (0.269301, 0.698274)), 49: ("lamp.left-orbit-enterprise-arrow", (0.319722, 0.636209)), 56: ("lamp.left-ramp-enterprise-arrow", (0.400604, 0.419796)),
			60: ("lamp.black-hole-arrow", (0.605436, 0.357948)), 61: ("lamp.red-target-4", (0.589023, 0.393655)),
		}
		for address, (device_id, place) in expected.items():
			self.assertEqual((device_id, [place]), (self.lamps[address]["id"], places(self.lamps[address])))

	def test_each_tricolor_emblem_is_one_part_with_three_channels(self) -> None:
		for red, label in curator.EMBLEMS.items():
			channels = [self.lamps[red + step] for step in (0, 8, 16)]
			self.assertEqual([f"{label} {color}" for color in ("red", "green", "blue")], [item["label"] for item in channels])
			self.assertEqual(1, len({json.dumps(places(item)) for item in channels}))
			self.assertEqual(1, len(places(channels[0])))

	def test_lamps_fitted_above_the_board_are_only_observed(self) -> None:
		parts = curator.fitted_cameras()["parts"]
		for address, spots in curator.RAISED_LAMPS.items():
			lamp = self.lamps[address]
			self.assertEqual("observed", lamp["spatial"]["status"])
			self.assertEqual([(parts[name]["x"], parts[name]["y"]) for _, name in spots], places(lamp))
			self.assertEqual(len(spots), lamp["physical"]["quantity"])
		self.assertNotIn("spatial", self.lamps[80])

	def test_the_coil_test_names_every_fitted_output(self) -> None:
		self.assertEqual({*range(1, 34), *range(51, 67)}, set(self.solenoids))
		named = {int(address) for address in curator.SERVICE["coils"]}
		self.assertEqual({*named, 33}, {address for address, item in self.solenoids.items() if item["availability"] != "unused"})
		for address in named:
			name, power, control = curator.SERVICE["coils"][str(address)]
			self.assertEqual((power, control), (self.solenoids[address]["wiring"]["power_wire"], self.solenoids[address]["wiring"]["control_wire"]))
			self.assertIn(f"'{name}'", self.solenoids[address]["physical"]["notes"])
		self.assertEqual(["device.left-orbit-control-gate", "device.right-orbit-control-gate", "device.vengeance-ship"], [self.solenoids[address]["id"] for address in (51, 52, 53)])

	def test_unfitted_outputs_never_change_in_the_runs(self) -> None:
		published = set(self.summary("gameplay-probe")["observations"]["solenoid_addresses_seen"])
		for action in self.summary("coil-test-sweep")["observations"]["named_action_observations"]:
			published |= set(action["transitioned_solenoid_addresses"])
		unused = {address for address, item in self.solenoids.items() if item["availability"] == "unused"}
		self.assertEqual({17, 18, 22, 32, *range(54, 67)}, unused)
		self.assertFalse(unused & published)
		self.assertLessEqual({51, 52, 53}, published)

	def test_each_orbit_opens_the_gate_of_the_other(self) -> None:
		actions = {item["label"].split(":")[1].strip(): item for item in self.summary("gameplay-probe")["observations"]["named_action_observations"] if item["label"].startswith("pass 1") and "orbit" in item["label"]}
		first = {label: item for label, item in actions.items() if label.endswith("first switch")}
		self.assertEqual({51: 51, 52: 52}, {item["host_stimulus_switch_addresses"][0]: next(iter({51, 52} & set(item["transitioned_solenoid_addresses"]))) for item in first.values()})

	def test_flasher_holes_come_from_the_bare_board(self) -> None:
		holes, figures, apart = curator.measured_holes()
		self.assertEqual({"rear", "middle", "whole"}, set(figures))
		self.assertLessEqual(max(apart.values()), 0.005)
		self.assertLess(math.dist(holes["magnet"], curator.SOLENOID_POSITIONS[3]), 0.005)
		for address, name in curator.FLASHER_HOLES.items():
			self.assertEqual(("observed", [holes[name]]), (self.solenoids[address]["spatial"]["status"], places(self.solenoids[address])))
		self.assertNotIn("slot-30", holes)
		self.assertNotIn("spatial", self.solenoids[30])

	def test_a_hole_outside_the_controls_or_a_moved_control_is_refused(self) -> None:
		seed = json.loads(json.dumps(curator.HOLES))
		seed["pages"]["whole"]["controls"]["Light.l61"][0] += 60
		with mock.patch.object(curator, "HOLES", seed), self.assertRaisesRegex(ValueError, "left out misses"):
			curator.measured_holes()

	def test_nothing_rests_on_the_premium_pages_of_the_manual(self) -> None:
		for collection in ("outputs", "mechanisms"):
			for item in self.definition[collection]:
				if item["id"] != "mechanism.flippers":
					self.assertNotIn(curator.MANUAL, item["provenance"]["source_refs"], item["id"])
		for item in (*self.definition["inputs"], *self.definition["outputs"]):
			for spot in item.get("spatial", {}).get("placements", []):
				self.assertNotIn(curator.MANUAL, spot["provenance"]["source_refs"], spot["id"])

	def test_switch_names_follow_the_switch_test(self) -> None:
		self.assertEqual("Upper flipper lane", self.switches[44]["label"])
		self.assertEqual("Black hole target", self.switches[48]["label"])
		self.assertEqual(("Fifth coin chute", "optional"), (self.switches[69]["label"], self.switches[69]["availability"]))
		self.assertEqual("unused", self.switches[53]["availability"])
		for address, (name, *_) in curator.SERVICE["switches"].items():
			unused = self.switches[int(address)]["availability"] == "unused"
			if int(address) not in (*runtime.END_OF_STROKE, 82, 84, 86, 88):
				self.assertEqual(name == "NOT USED", unused, address)

	def test_mechanisms_name_only_devices_of_the_record(self) -> None:
		devices = {item["id"] for collection in ("inputs", "outputs") for item in self.definition[collection] if item["availability"] != "unused"}
		mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
		self.assertNotIn("mechanism.laser", mechanisms)
		for item in mechanisms.values():
			self.assertLessEqual({*item["actuators"], *item["sensors"]}, devices, item["id"])
		self.assertEqual({"mechanism.vengeance", "mechanism.orbit-gates"}, {name for name, item in mechanisms.items() if item["provenance"]["status"] == "observed"})

	def test_the_report_lists_what_is_open(self) -> None:
		devices = [*self.definition["inputs"], *self.definition["outputs"]]
		self.assertEqual("partial", self.report["decision"])
		self.assertEqual([item["id"] for item in devices if "spatial" not in item], self.report["without_placement"])
		self.assertEqual(self.report["counts"]["observed"], len(self.report["observed"]))
		self.assertTrue(all("Resolution path:" in item for item in self.report["unresolved"]))

	def test_the_general_illumination_is_the_tables(self) -> None:
		[lights] = [item for item in self.definition["outputs"] if item["binding"]["group"] == "pinmame.output.gi"]
		self.assertEqual(("observed", 18), (lights["spatial"]["status"], len(places(lights))))
		self.assertIn("not sockets that have been seen", lights["physical"]["notes"])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_the_summaries_match_the_retained_runs(self) -> None:
		for name, content in runtime.build_all(runtime.artifacts_root()).items():
			self.assertEqual(content, (runtime.RUNTIME_ROOT / name).read_bytes(), name)

	def test_the_pictures_are_the_ones_that_were_read(self) -> None:
		roots = {"review-artifacts": os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "vpx-sources": os.environ.get("PINMAME_VPX_SOURCES_ROOT")}
		for page in (*curator.HOLES["pages"].values(), *curator.CAMERAS["photos"].values()):
			image = page["image"]
			if not roots[image["root"]]:
				self.skipTest(f"no {image['root']} root")
			self.assertEqual(image["sha256"], runtime.sha256_file(Path(roots[image["root"]]) / image["path"]))


if __name__ == "__main__":
	unittest.main()

from __future__ import annotations

import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Callable
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import avatar_spatial
import curate_avatar as curator

PRO_PATH = ROOT / "machines" / "partial" / "stern" / "avatar-pro-2010.json"
LE_PATH = ROOT / "machines" / "partial" / "stern" / "avatar-limited-edition-2010.json"
PRO_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "avatar-pro-boot-start.json"
LE_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "avatar-limited-edition-boot-start.json"
LE_DIAGNOSTIC_PATHS = {
	"transporter-up-to-down": ROOT / "evidence" / "runtime" / "sam" / "avatar-limited-edition-transporter-up-to-down.json",
	"transporter-down-to-up": ROOT / "evidence" / "runtime" / "sam" / "avatar-limited-edition-transporter-down-to-up.json",
	"amp-suit-motor": ROOT / "evidence" / "runtime" / "sam" / "avatar-limited-edition-amp-suit-motor.json",
	"three-bank-motor": ROOT / "evidence" / "runtime" / "sam" / "avatar-limited-edition-three-bank-motor.json",
}


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def placements(definition: dict[str, object]) -> dict[str, tuple[float, float]]:
	return {p["id"]: (p["x"], p["y"]) for item in definition["inputs"] + definition["outputs"] for p in item.get("spatial", {}).get("placements", [])}


class AvatarDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.le = load_json(LE_PATH)
		cls.pro_evidence = load_json(PRO_EVIDENCE_PATH)
		cls.le_evidence = load_json(LE_EVIDENCE_PATH)
		cls.le_diagnostics = {name: load_json(path) for name, path in LE_DIAGNOSTIC_PATHS.items()}

	def test_every_fitted_device_is_placed_and_the_unsettled_ones_keep_both_editions_partial(self) -> None:
		common = {"switch.52-left-ramp-exit", "device.31-right-blue-flasher"}
		own = {"device.27-bottom-arch-flashers-x2", "switch.41-left-ramp-entrance", "switch.d8-alternate-shooter-lane-metal-detector"}
		for definition, stem, unsettled in ((self.pro, "avatar-pro-2010", common), (self.le, "avatar-limited-edition-2010", common | own)):
			self.assertEqual(2, definition["schema_version"])
			self.assertEqual("partial", definition["coverage"]["status"])
			self.assertEqual(["output_semantics", "spatial_placement"], definition["coverage"]["missing"])
			self.assertEqual({"physical_wiring", "spatial_placement"}, {name for name, value in definition["coverage"]["dimensions"].items() if value != "validated"})
			self.assertEqual([], definition["conflicts"])
			devices = definition["inputs"] + definition["outputs"] + definition["displays"]
			open_lamps = {device["id"] for device in devices if "spatial" not in device}
			self.assertEqual({"lamp.20-1x", "lamp.44-2x", "lamp.45-4x", "lamp.46-8x"}, open_lamps)
			devices = [device for device in devices if device["id"] not in open_lamps]
			self.assertEqual(unsettled, {device["id"] for device in devices if device["spatial"]["status"] not in {"validated", "not_applicable"}})
			for device in devices:
				if device.get("availability") == "unused" and device["kind"] not in {"virtual", "dip_switch"}:
					self.assertEqual("unused", device["spatial"]["reason"], device["id"])
			lighting = next(device["spatial"] for device in devices if device["id"] == "gi.master")
			self.assertEqual(set(), {p["id"] for p in lighting["placements"] if p["provenance"]["status"] != "validated"})
			# Machines show this lamp turned every way, so only the photographs of it carry that source.
			self.assertEqual({"gi.master.emitter.spot-left"}, {p["id"] for p in lighting["placements"] if avatar_spatial.SPOT_PHOTOS in p["provenance"]["source_refs"]})
			report = load_json(ROOT / "reports" / "spatial" / "stern" / f"{stem}.json")
			self.assertEqual("partial", report["decision"])
			self.assertEqual(len(unsettled - common) and 4 or 2, len(report["unresolved"]))
			self.assertTrue(all("Resolution path:" in text for text in report["unresolved"]))
			note = (ROOT / "knowledge" / "stern" / f"{stem}.md").read_text(encoding="utf-8")
			for text in report["unresolved"]:
				self.assertIn(text, note)
			self.assertFalse((ROOT / "machines" / "author-ready" / "stern" / f"{stem}.json").exists())
		spatial = next(device["spatial"] for device in self.le["outputs"] if device["id"] == "device.27-bottom-arch-flashers-x2")
		self.assertEqual({"observed"}, {placement["provenance"]["status"] for placement in spatial["placements"]})
		# The windows are where the light shows; the published names of the placements stay.
		self.assertEqual({f"device.27-bottom-arch-flashers-x2.emitter.{n}": "effect" for n in (1, 2)}, {placement["id"]: placement["role"] for placement in spatial["placements"]})

	def test_a_triangulated_part_is_settled_only_when_two_photographs_enclose_it(self) -> None:
		_, seed = avatar_spatial.read_seeds(ROOT)
		for part in ("dome-right-rear", "dome-right-front", "gate-exit.wire-low", "gate-bracket"):
			item = avatar_spatial.triangulate(seed, part)
			self.assertFalse(item["settled"], part)
			self.assertGreaterEqual(sum("beyond_controls_inch" in view for view in item["views"]), len(item["views"]) - 1, part)
		published = avatar_spatial.positions(ROOT)["positions"]
		unsettled = {name for name, item in published.items() if not item.get("settled", True)}
		self.assertLessEqual({"dome-right-rear", "dome-right-front", "gate-exit", "gate-bracket", "detector"}, unsettled)
		self.assertTrue({"spot-left", "spot-right"}.isdisjoint(unsettled))
		page = "le-top"
		inside = seed["pages"][page]["controls"][0]["pixel"]
		self.assertEqual(0.0, avatar_spatial.beyond_controls(seed, page, tuple(sum(c["pixel"][axis] for c in seed["pages"][page]["controls"]) / len(seed["pages"][page]["controls"]) for axis in (0, 1))))
		self.assertGreater(avatar_spatial.beyond_controls(seed, page, (inside[0] + 5000.0, inside[1])), 1)

	def test_the_left_spot_lamp_stands_at_its_mounting_and_says_so(self) -> None:
		seed, register = load_json(ROOT / avatar_spatial.AIMED_LAMPS), avatar_spatial.read_seeds(ROOT)[1]
		self.assertEqual(register["limit"], seed["limit"])
		place, hole = avatar_spatial.positions(ROOT)["positions"]["spot-left"], avatar_spatial.register._on_scan(register["pages"]["scan"], "spot-left")
		apart = avatar_spatial.register.distance((place["x"], place["y"]), hole)
		self.assertLess(apart, 0.01)
		self.assertIn(f"is at ({hole[0]:.3f}, {hole[1]:.3f}), {apart:.3f} from it.", seed["mounts"]["left-post"]["says"])
		for page, photo in seed["photos"].items():
			self.assertEqual(register["pages"][page]["image"]["sha256"], photo["image"]["sha256"])
			known = [[*(round(value, 5) for value in (*pixel, *point)), 0] for pixel, point in avatar_spatial.register._pairs(register, page, {})]
			# Two inserts beside the lamp are read on the owner's photograph for this comparison alone.
			if page == "le-owner":
				known += [[*pixel, *(round(value, 5) for value in avatar_spatial.register._on_scan(register["pages"]["scan"], read)), 0] for read, pixel in (("navi-n", (759.5, 1776.0)), ("navi-a", (772.8, 1740.3)))]
			self.assertEqual(known, [[round(value, 5) for value in control] for control in photo["controls"]], page)
		for definition in (self.pro, self.le):
			lighting = next(device for device in definition["outputs"] if device["id"] == "gi.master")
			self.assertIn("The placement is therefore not the bulb but the lamp's fixed mounting", lighting["physical"]["notes"])
		for change in (lambda s: s["mounts"]["left-post"]["second_reads"]["le-owner"].__setitem__(0, 850.0), lambda s: s["mounts"]["left-post"]["second_reads"].pop("le-shop")):
			moved = copy.deepcopy(seed)
			change(moved)
			with patch.object(avatar_spatial.aimed_lamps, "load_json", return_value=moved), self.assertRaisesRegex(ValueError, "settled by its left-post"):
				avatar_spatial.positions(ROOT)

	def test_writing_refuses_to_put_a_partial_beside_an_author_ready_definition(self) -> None:
		for stem in ("avatar-pro-2010", "avatar-limited-edition-2010"):
			with tempfile.TemporaryDirectory() as root:
				ready = Path(root) / "machines" / "author-ready" / "stern" / f"{stem}.json"
				ready.parent.mkdir(parents=True)
				ready.write_bytes(b"canonical author-ready bytes")
				with patch.object(curator, "ROOT", Path(root)), patch.object(curator, "write_bytes") as write, patch.object(sys, "argv", ["curate_avatar.py", "--write"]):
					with self.assertRaisesRegex(RuntimeError, "beside an author-ready definition"):
						curator.main()
				write.assert_not_called()
				self.assertEqual([ready], [path for path in Path(root).rglob("*") if path.is_file()])
				self.assertEqual(b"canonical author-ready bytes", ready.read_bytes())

	def test_generated_files_match_the_curator(self) -> None:
		for path, content in curator.artifacts().items():
			self.assertEqual(content, path.read_bytes(), path.name)

	def test_retained_evidence_matches_the_seeds(self) -> None:
		if not any(os.environ.get(f"PINMAME_{name}_ROOT") for name in ("REVIEW_ARTIFACTS", "VPX_SOURCES", "MANUALS")):
			self.skipTest("no evidence root is configured")
		avatar_spatial.verify_external(ROOT, curator.external_root)

	def test_editions_share_the_position_of_every_common_device(self) -> None:
		pro, limited_edition = placements(self.pro), placements(self.le)
		self.assertEqual(set(pro), set(limited_edition) & set(pro))
		self.assertEqual({key: pro[key] for key in pro}, {key: limited_edition[key] for key in pro})
		self.assertEqual({"switch.41-left-ramp-entrance", "switch.47-transporter-down", "switch.48-transporter-up", "switch.d8-alternate-shooter-lane-metal-detector",
			"device.4-amp-suit-right-marching-leg", "device.12-amp-suit-left-marching-leg", "device.14-transporter-motor-reversing-relay", "device.27-bottom-arch-flashers-x2"},
			{key.split(".sensor")[0].split(".effect")[0].split(".emitter")[0] for key in set(limited_edition) - set(pro)})

	def test_parts_the_table_misplaces_use_the_measured_positions(self) -> None:
		for definition in (self.pro, self.le):
			points = placements(definition)
			# The ramp's exit gate stands on the rear right corner, not further down the straight.
			self.assertEqual((0.891, 0.051), points["switch.52-left-ramp-exit.sensor"])
			# The launch arm reaches the front end of the shooter lane.
			self.assertEqual((0.955, 0.904), points["device.2-auto-launch.effect"])
			# The kicker lifts the last ball where its coil is drawn, half an inch from the table's trough exit.
			self.assertEqual((0.869, 0.866), points["device.1-trough-up-kicker.effect"])
			self.assertEqual((0.863, 0.561), points["switch.7-right-two-bank-bottom-target.sensor"])
			self.assertEqual((0.846, 0.523), points["switch.8-right-two-bank-top-target.sensor"])
			for device in ("device.6-link-lockup-up", "device.7-link-lockup-latch"):
				self.assertEqual((0.345, 0.284), points[f"{device}.effect"])
			self.assertEqual((0.05, 0.484), points["device.29-left-side-flasher.emitter"])
			self.assertEqual((0.89, 0.503), points["device.32-right-side-flasher.emitter"])
		self.assertEqual((0.95, 0.848), placements(self.le)["switch.d8-alternate-shooter-lane-metal-detector.sensor"])

	def test_flasher_and_general_illumination_quantities(self) -> None:
		for definition in (self.pro, self.le):
			outputs = bindings(definition, "outputs", "pinmame.output.solenoid")
			quantities = {n: outputs[n]["physical"]["quantity"] for n in (20, 21, 22, 23, 25, 26, 28, 29, 30, 31, 32)}
			self.assertEqual({20: 1, 21: 2, 22: 1, 23: 1, 25: 1, 26: 1, 28: 2, 29: 1, 30: 2, 31: 2, 32: 1}, quantities)
			for n, quantity in quantities.items():
				self.assertEqual(quantity, len(outputs[n]["spatial"]["placements"]))
			gi = bindings(definition, "outputs", "pinmame.output.gi")[0]
			panel = [p for p in gi["spatial"]["placements"] if ".back-panel-" in p["id"]]
			self.assertEqual(33, len(gi["spatial"]["placements"]))
			self.assertEqual([0.187, 0.551, 0.674, 0.798], [p["x"] for p in panel])
			self.assertEqual({0.0}, {p["y"] for p in panel + outputs[21]["spatial"]["placements"]})
			# The board, its back panel and a US coin door.
			self.assertEqual(29 + 4 + 2, gi["physical"]["quantity"])
		self.assertEqual(2, len(bindings(self.le, "outputs", "pinmame.output.solenoid")[27]["spatial"]["placements"]))

	def test_each_slingshot_has_two_leaf_switches_and_the_trough_two_opto_beams(self) -> None:
		for definition in (self.pro, self.le):
			switches = bindings(definition, "inputs", "pinmame.input.switch")
			for number in (26, 27):
				self.assertEqual(2, len(switches[number]["spatial"]["placements"]))
				self.assertEqual(2, switches[number]["physical"]["quantity"])
			self.assertEqual(["microswitch"] * 3 + ["opto"] * 2, [switches[n]["physical"]["switch_type"] for n in range(18, 23)])
			across = [switches[n]["spatial"]["placements"][0]["x"] for n in range(18, 23)]
			# The beams of 21 and 22 are at the light sources, not at the boards' mounting screws.
			self.assertEqual([0.715, 0.761, 0.808, 0.87, 0.877], across)

	def test_one_spot_lamp_stands_at_its_head_and_one_at_its_mounting_and_no_position_is_extrapolated(self) -> None:
		for definition in (self.pro, self.le):
			points = placements(definition)
			self.assertEqual([(0.227, 0.678), (0.737, 0.658)], [points[f"gi.master.emitter.{name}"] for name in avatar_spatial.SPOTLIGHTS])
		seed = avatar_spatial.read_seeds(ROOT)[1]
		for name in ("sw10", "sw24", "sw29", "sw35", "l3", "gi-rear-left", "gi-rear-right", "gi-guide-right-rear"):
			item = avatar_spatial.positions(ROOT)["register"]["positions"][name]
			self.assertTrue(item["enclosed"], name)
		without = copy.deepcopy(seed)
		for page in ("lighting-plan", "top-plan"):
			without["pages"][page]["controls"] = [c for c in without["pages"][page]["controls"] if not c.get("read", "").startswith("board.")]
		with patch.object(avatar_spatial, "read_seeds", return_value=(avatar_spatial.read_seeds(ROOT)[0], without)), self.assertRaisesRegex(ValueError, "outside what fixes the pictures"):
			avatar_spatial.positions(ROOT)

	def test_transporter_switches_cite_the_plan_that_confirms_the_photograph(self) -> None:
		switches = bindings(self.le, "inputs", "pinmame.input.switch")
		report = load_json(ROOT / "reports" / "spatial" / "stern" / "avatar-limited-edition-2010.json")
		self.assertIn("four screws at the left edge", {check.get("part") for check in report["positions"]["pod-switches"]["checks"]})
		for number in (47, 48):
			self.assertIn("manual.avatar-pro-le.2010", switches[number]["spatial"]["placements"][0]["provenance"]["source_refs"])

	def test_measurement_guards_refuse_disagreeing_evidence(self) -> None:
		geometry, seed = avatar_spatial.read_seeds(ROOT)

		def refuse(change: Callable[[dict, dict], None], message: str) -> None:
			changed = copy.deepcopy(geometry), copy.deepcopy(seed)
			change(*changed)
			with patch.object(avatar_spatial, "read_seeds", return_value=changed), self.assertRaisesRegex(ValueError, message):
				avatar_spatial.positions(ROOT)

		def shift(points: list[list[float]], dx: float, dy: float) -> None:
			for point in points:
				point[0] += dx
				point[1] += dy

		refuse(lambda g, s: g["objects"]["BallRelease"].update(x=g["objects"]["BallRelease"]["x"] - 0.06), "trough exit")
		refuse(lambda g, s: g["objects"]["l30"].update(x=g["objects"]["l30"]["x"] + 0.06), "l30")
		refuse(lambda g, s: shift([s["sightings"]["gate-exit.wire-low"][0]["pixel"]], 0, 120), "gate-exit.wire-low")
		refuse(lambda g, s: shift([s["sightings"]["dome-right-rear"][0]["pixel"]], 0, 200), "dome-right-rear")
		refuse(lambda g, s: shift(s["auto_launch"]["bars"], 0, 200), "front tips of the lane's groove")
		refuse(lambda g, s: shift(s["auto_launch"]["bars"][:1], -60, 0), "launch arm")
		refuse(lambda g, s: shift([s["auto_launch"]["photo"]["ball"]["top"]], 0, 300), "waiting ball ends")
		refuse(lambda g, s: shift(list(s["auto_launch"]["photo"]["ball"].values()), 250, 0), "waiting ball lies .* beside")
		refuse(lambda g, s: shift(s["auto_launch"]["bars"], 20, 0), "launch arm")
		refuse(lambda g, s: shift([s["trough"]["reads"]["sw20"]], -150, 0), "readings of the trough")
		refuse(lambda g, s: [shift([s["trough"][key]["sw19"]], 190, 0) for key in ("reads", "second_reads")], "out of order")
		refuse(lambda g, s: [shift([s["trough"][key]["light-22"]], -40, 0) for key in ("reads", "second_reads")], "out of order")
		refuse(lambda g, s: [shift([s["trough"][key]["ring-left"]], 60, 0) for key in ("reads", "second_reads")], "transmitter board")
		# The boards' mounting screws stand off the kicker's axis.
		refuse(lambda g, s: [s["trough"][key].update({"light-21": s["trough"][key]["ring-bottom"], "light-22": s["trough"][key]["ring-top"]}) for key in ("reads", "second_reads")], "switches are out of order|kicker's axis")
		refuse(lambda g, s: [s["spotlights"]["collars"][side].update({"top-plan": [s["pages"]["top-plan"]["reads"][f"spot-{side}"]["pixel"]] * 2}) for side in ("left", "right")], "spot lamp")
		refuse(lambda g, s: shift(s["spotlights"]["collars"]["left"]["le-shop"], 0, 25), "left spot lamp")
		refuse(lambda g, s: shift(s["spotlights"]["collars"]["right"]["le-top"], -60, 0), "collar: the sight line")
		refuse(lambda g, s: shift([s["suit_bracket"]["switches"]], 120, 0), "drive-side bracket")
		# 23 pixels down is 0.35 in off the bracket on the board, though near enough in normalized numbers.
		refuse(lambda g, s: shift([s["suit_bracket"]["switches"]], 0, 23), "0.35 in from the middle of the drive-side bracket")
		refuse(lambda g, s: shift([s["suit_bracket"]["switches"]], 9, 33), "middle of the drive-side bracket")
		refuse(lambda g, s: shift([s["suit_bracket"]["switches"]], -9, -33), "middle of the drive-side bracket")
		refuse(lambda g, s: shift(s["suit_bracket"]["motor_side"]["photo"], 40, 0), "motor-side screw")
		refuse(lambda g, s: shift([s["edge_marks"]["marks"]["hinge-screw"]["photo"]], 90, 0), "screws at the left edge")
		refuse(lambda g, s: shift([s["back_panel"]["assembled"]["bulbs"][1]], 60, 0), "panel-bulb-2")
		refuse(lambda g, s: shift([s["back_panel"]["photo"]["domes"][0]], -60, 0), "panel-dome-1")
		refuse(lambda g, s: shift([s["back_panel"]["photo"]["screws"]["top-middle"]], 60, 0), "screw of the panel")
		refuse(lambda g, s: s["back_panel"]["photo"]["bulbs"].pop(), "number of bulbs")
		refuse(lambda g, s: shift([s["pages"]["parts-plan"]["reads"]["gi-sling-right-front"]["pixel"]], -60, 0), "gi-sling-right-front")
		refuse(lambda g, s: shift(s["board_edges"]["sides"]["rear"]["photo"], 0, 90), "rear edge")
		refuse(lambda g, s: shift(s["apron"]["windows"]["left"], 100, 0), "table's apron")

	def test_held_out_marks_test_the_photographs_reach(self) -> None:
		_, seed = avatar_spatial.read_seeds(ROOT)
		self.assertLess(max(max(marks.values()) for marks in avatar_spatial.held_out(seed).values()), seed["limit"])
		self.assertEqual({"le-top", "le-lit", "le-shop", "lighting-plan", "top-plan"}, set(seed["held_out"]))
		for page, marks in seed["held_out"].items():
			moved = copy.deepcopy(seed)
			for control in moved["pages"][page]["controls"]:
				if control.get("read") in marks:
					control["pixel"][0] -= 45
			with self.assertRaisesRegex(ValueError, f"{page} does not reach the marks its fit leaves out"):
				avatar_spatial.held_out(moved)

	def test_seeds_are_pinned(self) -> None:
		with patch.object(avatar_spatial, "REGISTER_SHA", ""), self.assertRaisesRegex(RuntimeError, "absent or changed"):
			avatar_spatial.read_seeds(ROOT)

	def test_editions_exhaustively_split_the_mixed_pinmame_clone_tree(self) -> None:
		pro = {driver["id"] for driver in self.pro["drivers"]}
		limited_edition = {driver["id"] for driver in self.le["drivers"]}
		self.assertEqual({"avr_106", "avr_110", "avr_200"}, pro)
		self.assertEqual({"avr_101h", "avr_120h"}, limited_edition)
		self.assertFalse(pro & limited_edition)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("avr_")}, pro | limited_edition)
		self.assertEqual(2010, self.pro["machine"]["year"])
		self.assertEqual(5618, self.pro["machine"]["ipdb_id"])
		self.assertEqual(5653, self.le["machine"]["ipdb_id"])
		self.assertEqual("I-00B6", self.le["machine"]["model_number"])

	def test_complete_matrix_dedicated_and_dip_address_spaces_are_explicit(self) -> None:
		expected_switches = set(range(1, 73)) | set(range(81, 89)) | set(range(-7, 1))
		for definition in (self.pro, self.le):
			switches = bindings(definition, "inputs", "pinmame.input.switch")
			self.assertEqual(expected_switches, set(switches))
			self.assertEqual(set(range(1, 9)), set(bindings(definition, "inputs", "pinmame.input.dip")))
			self.assertTrue(switches[39]["normally_closed"])
			self.assertTrue(switches[83]["normally_closed"])
			self.assertTrue(switches[81]["normally_closed"])
			self.assertEqual("unused", switches[6]["availability"])

	def test_pro_and_le_switch_boundaries_are_not_blended(self) -> None:
		pro = bindings(self.pro, "inputs", "pinmame.input.switch")
		limited_edition = bindings(self.le, "inputs", "pinmame.input.switch")
		for address in (41, 47, 48, 72):
			self.assertEqual("unused", pro[address]["availability"])
			self.assertEqual("used", limited_edition[address]["availability"])
		self.assertEqual("Left ramp entrance", limited_edition[41]["label"])
		self.assertEqual("Transporter down", limited_edition[47]["label"])
		self.assertEqual("Transporter up", limited_edition[48]["label"])
		self.assertEqual("Alternate shooter-lane metal detector", limited_edition[72]["label"])
		self.assertFalse(limited_edition[72]["normally_closed"])
		self.assertIn("steel ball bridges", limited_edition[72]["physical"]["notes"])
		for address in (41, 47, 48, 72):
			self.assertNotIn("vpx.avatar-pro-lw-vpumod-1.12", limited_edition[address]["provenance"]["source_refs"])

	def test_main_solenoids_game_on_and_auxiliary_capacity_are_explicit(self) -> None:
		for definition in (self.pro, self.le):
			outputs = bindings(definition, "outputs", "pinmame.output.solenoid")
			self.assertEqual(set(range(1, 34)) | set(range(51, 67)), set(outputs))
			self.assertEqual("virtual", outputs[33]["kind"])
			self.assertNotIn("wiring", outputs[33])
			self.assertTrue(all(outputs[address]["kind"] == "virtual" and outputs[address]["availability"] == "unused" for address in range(51, 67)))
			self.assertEqual("J9-P1", outputs[9]["wiring"]["control_connection"])
			self.assertEqual("J7-P4", outputs[19]["wiring"]["control_connection"])
			self.assertEqual("J7-P1", outputs[17]["wiring"]["power_connection"])
			self.assertEqual(20, outputs[17]["wiring"]["nominal_voltage_v"])
		pro = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		limited_edition = bindings(self.le, "outputs", "pinmame.output.solenoid")
		for address in (4, 12, 14, 27):
			self.assertEqual("unused", pro[address]["availability"])
			self.assertEqual("used", limited_edition[address]["availability"])
			self.assertNotIn("power_wire", pro[address]["wiring"])
			self.assertNotIn("power_wire", limited_edition[address]["wiring"])
			self.assertNotIn("vpx.avatar-pro-lw-vpumod-1.12", limited_edition[address]["provenance"]["source_refs"])
		self.assertEqual("optional", pro[8]["availability"])
		self.assertEqual("used", limited_edition[8]["availability"])
		self.assertEqual("optional", pro[24]["availability"])

	def test_lamp_matrix_and_general_illumination_are_complete(self) -> None:
		pro_lamps = bindings(self.pro, "outputs", "pinmame.output.lamp")
		le_lamps = bindings(self.le, "outputs", "pinmame.output.lamp")
		self.assertEqual(set(range(1, 81)), set(pro_lamps))
		self.assertEqual(set(range(1, 81)), set(le_lamps))
		scoring, spare = {20, 44, 45, 46}, {25} | set(range(65, 81))
		for lamps in (pro_lamps, le_lamps):
			self.assertEqual(spare, {address for address, lamp in lamps.items() if lamp["availability"] == "unused"})
			self.assertEqual(scoring, {address for address, lamp in lamps.items() if lamp["availability"] == "unknown"})
		self.assertEqual("1X", le_lamps[20]["label"])
		self.assertEqual("8X", le_lamps[46]["label"])
		self.assertEqual("J13-P9", le_lamps[1]["wiring"]["drive_connection"])
		self.assertEqual("J12-P11", le_lamps[80]["wiring"]["return_connection"])
		self.assertEqual({"board": "I/O Power Driver board lamp matrix", "drive_connection": "J13-P7", "drive_wire": "YEL-ORG", "return_connection": "J12-P6", "return_wire": "RED-BLU"}, le_lamps[43]["wiring"])
		for definition in (self.pro, self.le):
			self.assertEqual({0}, set(bindings(definition, "outputs", "pinmame.output.gi")))

	def test_common_amp_bank_suit_and_link_lock_are_recreatable(self) -> None:
		for definition in (self.pro, self.le):
			mechanisms = {item["id"]: item for item in definition["mechanisms"]}
			bank = mechanisms["mechanism.amp-three-bank"]
			self.assertEqual(5, len(bank["sensors"]))
			self.assertIn("Z 25 to -24 in 25 steps", bank["behavior"])
			self.assertEqual(2, len(bank["positions"]))
			suit = mechanisms["mechanism.amp-suit"]
			self.assertEqual(2, len(suit["actuators"]))
			self.assertEqual(2, len(suit["positions"]))
			self.assertIn("Switch 57 is the down endpoint and 58 the up endpoint", suit["behavior"])
			link = mechanisms["mechanism.link-lock"]
			self.assertEqual(2, len(link["actuators"]))
			self.assertIn("physical barriers", link["behavior"])
		pro_mechanisms = {item["id"]: item for item in self.pro["mechanisms"]}
		le_mechanisms = {item["id"]: item for item in self.le["mechanisms"]}
		self.assertNotIn("Exact LE service evidence", pro_mechanisms["mechanism.amp-three-bank"]["behavior"])
		self.assertNotIn("Exact LE service evidence", pro_mechanisms["mechanism.amp-suit"]["behavior"])
		self.assertIn("Exact LE service evidence", le_mechanisms["mechanism.amp-three-bank"]["behavior"])
		self.assertIn("Exact LE service evidence", le_mechanisms["mechanism.amp-suit"]["behavior"])

	def test_le_transporter_marching_legs_and_ceramic_ball_are_distinct_mechanisms(self) -> None:
		pro = {item["id"]: item for item in self.pro["mechanisms"]}
		limited_edition = {item["id"]: item for item in self.le["mechanisms"]}
		for mechanism_id in ("mechanism.transporter", "mechanism.amp-marching-legs", "mechanism.ceramic-ball"):
			self.assertNotIn(mechanism_id, pro)
			self.assertIn(mechanism_id, limited_edition)
		transporter = limited_edition["mechanism.transporter"]
		self.assertEqual(1, len(transporter["actuators"]))
		self.assertEqual(2, len(transporter["positions"]))
		self.assertIn("single motor is polarity-reversed", transporter["behavior"])
		self.assertIn("there is no second public motor output", transporter["behavior"])
		legs = limited_edition["mechanism.amp-marching-legs"]
		self.assertEqual(2, len(legs["actuators"]))
		self.assertIn("alternating leg movement", legs["behavior"])
		self.assertNotIn("vpx.avatar-pro-lw-vpumod-1.12", legs["provenance"]["source_refs"])
		self.assertNotIn("vpx.avatar-pro-lw-vpumod-1.12", transporter["provenance"]["source_refs"])
		ceramic = limited_edition["mechanism.ceramic-ball"]
		self.assertIn("three steel balls and one ceramic", ceramic["behavior"])
		self.assertIn("Preserve per-ball material identity", ceramic["behavior"])

	def test_exact_manual_script_rom_and_runtime_hashes_are_pinned(self) -> None:
		for definition in (self.pro, self.le):
			sources = {source["id"]: source for source in definition["sources"]}
			self.assertEqual("afaed95b1b3406193a234a4afa579f15bc5bb3c4cd92859def4ad7b202fab04b", sources["manual.avatar-pro-le.2010"]["sha256"])
			self.assertEqual("8fc8cb6ce0c02af97feb69f3271dce02b5531c79ead4171f614a4bc02614db29", sources["vpx.avatar-pro-lw-vpumod-1.12"]["sha256"])
			self.assertEqual("8ddff84ad8f5c8c6f583153f058458ed17bdd6fbafe60304fa2621920872590e", sources["vpx-table.avatar-pro.vpuniverse-4755"]["sha256"])
		self.assertEqual("576f70929705761a78a0272a6fb72cd17656e0feb75cccb904a4080e7e5b9bd7", self.pro_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("d4d289134836b9e352b32aa8d75fc192b702d9d44580c9389fd38319137ca8e7", self.pro_evidence["runtime"]["raw_runs"][0]["sha256"])
		self.assertEqual("264a1ad74e2d247b212837951d9528910ee9b6a127a5eaaac51dcd6572344269", self.le_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("6d00f26380ed4c71b7a921a38fe241bf3a675e472be884c742ee35ac4e8f99e8", self.le_evidence["runtime"]["raw_runs"][0]["sha256"])

	def test_corrected_runtime_snapshots_do_not_invent_sam_outputs_34_to_36(self) -> None:
		for evidence in (self.pro_evidence, self.le_evidence):
			observations = evidence["runtime"]["observations"]
			self.assertEqual([33], observations["solenoid_addresses_seen"])
			self.assertFalse({34, 35, 36} & set(observations["solenoid_addresses_seen"]))
			self.assertEqual([{"depth": 4, "height": 32, "type": 14, "width": 128}], observations["display_layouts_seen"])
			self.assertEqual({1} | set(range(3, 25)) | set(range(26, 65)), set(observations["lamp_addresses_seen"]))

	def test_le_mechanism_diagnostics_record_both_transporter_directions_and_amp_motion(self) -> None:
		expected = {
			"transporter-up-to-down": ("77ba0cab5d2cfa5c77b5e205d65a091dcdc9f5bdcddcd2886a75ff08dbb1c7dc", {14}),
			"transporter-down-to-up": ("761ba656664c40c8fe7f71c1203142c6b50a452a416bfa48dcf614edc546b628", {14}),
			"amp-suit-motor": ("0dc74feaa609f588691138a9907d5261615fccbb334ed8d77a724a240c126881", {13, 14, 19}),
			"three-bank-motor": ("b5e62835a39af924b757d9f2cac6f73312c149c668699f5882ca1ea932cf901a", {5, 14}),
		}
		self.assertEqual(set(expected), set(self.le_diagnostics))
		for name, evidence in self.le_diagnostics.items():
			run = evidence["runtime"]["raw_runs"][0]
			self.assertEqual(expected[name][0], run["sha256"])
			self.assertEqual(expected[name][0], evidence["source"]["sha256"])
			self.assertEqual(expected[name][1], set(evidence["runtime"]["observations"]["solenoid_addresses_seen"]))
			self.assertEqual("runtime_scenario", evidence["source"]["kind"])
			self.assertNotIn("<mechanism-endpoint-initial-switches>", evidence["runtime"]["command_template"])
			self.assertNotIn("<service-menu-pulses>", evidence["runtime"]["command_template"])
			snapshot = evidence["runtime"]["observations"]["diagnostic_snapshots"][0]
			self.assertEqual(64, len(snapshot["pixel_sha256"]))
			self.assertTrue(snapshot["interpreted_text"])
		self.assertEqual([], self.le_diagnostics["transporter-up-to-down"]["runtime"]["observations"]["diagnostic_snapshots"][0]["active_solenoid_addresses"])
		self.assertEqual([14], self.le_diagnostics["transporter-down-to-up"]["runtime"]["observations"]["diagnostic_snapshots"][0]["active_solenoid_addresses"])
		self.assertIn("MOVING TO SWITCH #57", self.le_diagnostics["amp-suit-motor"]["runtime"]["observations"]["diagnostic_snapshots"][0]["interpreted_text"])
		self.assertIn("MOVING TO SWITCH #45", self.le_diagnostics["three-bank-motor"]["runtime"]["observations"]["diagnostic_snapshots"][0]["interpreted_text"])

	def test_all_bindings_semantic_ids_and_mechanism_actuator_owners_are_unique(self) -> None:
		for definition in (self.pro, self.le):
			for collection in (definition["inputs"], definition["outputs"]):
				bindings_seen = [(item["binding"]["group"], item["binding"]["device"]) for item in collection]
				self.assertEqual(len(bindings_seen), len(set(bindings_seen)))
				ids = [item["id"] for item in collection]
				self.assertEqual(len(ids), len(set(ids)))
			actuators = [actuator for mechanism in definition["mechanisms"] for actuator in mechanism["actuators"]]
			self.assertEqual(len(actuators), len(set(actuators)))


if __name__ == "__main__":
	unittest.main()

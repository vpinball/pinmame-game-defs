from __future__ import annotations

import copy
import json
import math
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, file_sha256

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_tron  # noqa: E402
import curate_tron_le_spatial as le_spatial  # noqa: E402
import curate_tron_pro_spatial as pro_spatial  # noqa: E402
import tron_le_photographs as le_photographs  # noqa: E402
import tron_le_probe_evidence as probe_evidence  # noqa: E402
import tron_le_register as le_register  # noqa: E402
import tron_panel_stability as panel_stability  # noqa: E402

PRO_PATH = ROOT / "machines" / "partial" / "stern" / "tron-legacy-pro-2011.json"
LE_PATH = ROOT / "machines" / "partial" / "stern" / "tron-legacy-limited-edition-2011.json"
PRO_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "tron-legacy-pro-boot-start.json"
LE_EVIDENCE_PATH = ROOT / "evidence" / "runtime" / "sam" / "tron-legacy-limited-edition-boot-start.json"
LE_SPATIAL_PATH = ROOT / "evidence" / "vpx" / "tron-legacy-limited-edition-2011-v11-spatial-candidates.json"
PRO_EXTRACTION_PATH = ROOT / "reports" / "spatial" / "stern" / "tron-legacy-pro-2011.json"
PRO_KNOWLEDGE_PATH = ROOT / "knowledge" / "stern" / "tron-legacy-pro-2011.md"
TRON_CURATOR_PATH = ROOT / "tools" / "curate_tron.py"


def load_json(path: Path) -> dict[str, object]:
	with path.open("r", encoding="utf-8") as stream:
		return json.load(stream)


def bindings(definition: dict[str, object], collection: str, group: str) -> dict[int, dict[str, object]]:
	return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


def external_root(variable: str) -> Path:
	value = os.environ.get(variable)
	if not value:
		raise unittest.SkipTest(f"{variable} is not configured; external evidence verification skipped")
	return Path(value).expanduser()


class TronDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.pro = load_json(PRO_PATH)
		cls.le = load_json(LE_PATH)
		cls.pro_evidence = load_json(PRO_EVIDENCE_PATH)
		cls.le_evidence = load_json(LE_EVIDENCE_PATH)
		cls.pro_extraction = load_json(PRO_EXTRACTION_PATH)
		cls.pro_knowledge = PRO_KNOWLEDGE_PATH.read_text(encoding="utf-8")
		cls.tron_curator = TRON_CURATOR_PATH.read_text(encoding="utf-8")

	def test_both_editions_wait_for_places(self) -> None:
		for definition, name in ((self.pro, "pro"), (self.le, "limited-edition")):
			self.assertEqual(2, definition["schema_version"])
			self.assertEqual(("partial", ["spatial_placement"]), (definition["coverage"]["status"], definition["coverage"]["missing"]))
			self.assertEqual("observed", definition["coverage"]["dimensions"]["spatial_placement"])
			self.assertEqual("complete", definition["knowledge"]["status"])
			self.assertEqual([], definition["conflicts"])
			self.assertFalse((ROOT / "machines" / "author-ready" / "stern" / f"tron-legacy-{name}-2011.json").exists())

	def test_pro_keeps_places_without_a_second_source_observed(self) -> None:
		report = self.pro_extraction
		self.assertEqual(("pinmame-spatial-blockers", "partial"), (report["format"], report["status"]))
		self.assertEqual({
			*(("gi", 0, f"panel-{n}") for n in range(1, 7)), ("gi", 0, "reflector-left"), ("gi", 0, "reflector-right"),
			("solenoid", 28, "panel-dome-left"), ("solenoid", 28, "panel-dome-right"),
		}, {(row["group"], row["address"], row["position"]) for row in report["placements"] if row["status"] == "observed"})
		by_id = {row["placement_id"]: row["status"] for row in report["placements"]}
		for device in [*self.pro["inputs"], *self.pro["outputs"]]:
			placements = device["spatial"].get("placements", [])
			self.assertEqual([by_id[placement["id"]] for placement in placements], [placement["provenance"]["status"] for placement in placements])
			if placements:
				self.assertEqual("observed" if any(by_id[placement["id"]] == "observed" for placement in placements) else "validated", device["spatial"]["status"])

	def test_le_keeps_places_without_a_second_source_observed(self) -> None:
		report = load_json(le_spatial.REPORT_PATH)
		self.assertEqual(("pinmame-spatial-blockers", "partial"), (report["format"], report["status"]))
		observed = {(row["group"], row["address"], row["position"]) for row in report["placements"] if row["status"] == "observed"}
		self.assertEqual({
			*(("gi", 0, f"panel-{n}") for n in range(1, 7)), ("gi", 0, "reflector-left"), ("gi", 0, "reflector-right"),
			("solenoid", 28, "panel-dome-left"), ("solenoid", 28, "panel-dome-right"), ("solenoid", 23, "recognizer-motor"), *(("switch", n, "recognizer-motor") for n in (54, 55, 56)),
			*(("lamp", n, "tube-left") for n in (101, 102, 103)), *(("lamp", n, "tube-right") for n in (104, 105, 106)),
		}, observed)
		by_id = {row["placement_id"]: row["status"] for row in report["placements"]}
		for device in [*self.le["inputs"], *self.le["outputs"]]:
			placements = device["spatial"].get("placements", [])
			self.assertEqual([by_id[placement["id"]] for placement in placements], [placement["provenance"]["status"] for placement in placements])
			if placements:
				self.assertEqual("observed" if any(by_id[placement["id"]] == "observed" for placement in placements) else "validated", device["spatial"]["status"])

	def test_le_names_the_parts_that_rest_on_one_drawing(self) -> None:
		single = load_json(le_spatial.REPORT_PATH)["single_drawing"]
		self.assertEqual((["arch-left", "arch-right"], []), (single["measured_inside_the_controls"], single["measured_beyond_the_controls"]))
		coils = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual({20, 21}, {address for address, coil in coils.items() if "rests on the manual's drawing alone" in coil.get("physical", {}).get("notes", "")})
		# A part that another source also shows must not be listed, and a listed part must not be left out.
		for wrong in ({"arch-left"}, {"arch-left", "arch-right", "scoop"}):
			with patch.object(le_register, "ONE_DRAWING", wrong), self.assertRaises(ValueError):
				le_register.positions(ROOT)

	def test_le_photographs_do_not_confirm_the_back_panel(self) -> None:
		panel = load_json(le_spatial.REPORT_PATH)["back_panel"]
		self.assertEqual({"panel-dome-left": [], "panel-dome-right": []}, panel["confirmed"])
		for machines in panel["domes"].values():
			self.assertEqual({"first", "second"}, set(machines))
			for result in machines.values():
				self.assertEqual(set(panel_stability.LENSES), set(result["x"]))
				self.assertGreaterEqual(result["read_error_pixels"], 1)
				self.assertGreaterEqual(result["worst_x_offset"]["lenses_and_read_error"], result["worst_x_offset"]["lenses"])

	def test_panel_stability_passes_only_a_stable_part_on_the_panel(self) -> None:
		seed = le_photographs.read_seed(ROOT)
		bounds, truth = tuple(seed["bounds"]), (0.3, 0.01, 150.0)
		views = {key: le_photographs.cameras(seed, key) for key in "DE"}
		own = panel_stability.LENSES[0]

		def result(place: tuple[float, float, float], shift: float = 0.0) -> dict:
			reads = {}
			for key, lenses in views.items():
				camera, size = lenses[own]
				u, v = panel_stability.photo_cameras.image_of(camera, size, [place[0] * bounds[0], place[1] * bounds[1], -place[2]])
				reads[key] = ((u, v), (u + shift, v))
			return panel_stability.stability({key: {lens: lenses[own] for lens in panel_stability.LENSES} for key, lenses in views.items()}, reads, bounds)

		still = result(truth)
		for row in still["lenses"]:
			self.assertAlmostEqual(truth[0], row["x"], places=4)
			self.assertAlmostEqual(truth[1], row["y"], places=4)
		self.assertEqual(1.0, still["read_error"])
		self.assertTrue(panel_stability.passes(panel_stability.along(still, truth[0]), .02))
		self.assertFalse(panel_stability.passes(panel_stability.along(still, truth[0] + .025), .02))
		self.assertFalse(panel_stability.passes(panel_stability.along(result((0.3, 0.08, 150.0)), 0.3), .02))
		disputed = result(truth, 30.0)
		self.assertAlmostEqual(30.0, disputed["read_error"])
		self.assertFalse(panel_stability.passes(panel_stability.along(disputed, truth[0]), .02))
		with self.assertRaises(ValueError):
			panel_stability.stability(views, {"D": ((1.0, 1.0), (1.0, 1.0))}, bounds)

	def test_le_places_every_fitted_playfield_device(self) -> None:
		switches, coils, lamps = (bindings(self.le, kind, f"pinmame.{group}") for kind, group in (("inputs", "input.switch"), ("outputs", "output.solenoid"), ("outputs", "output.lamp")))
		illumination = bindings(self.le, "outputs", "pinmame.output.gi")[0]
		located = lambda devices: {address for address, device in devices.items() if device["spatial"]["status"] in {"validated", "observed"}}
		self.assertEqual({*range(1, 5), 7, 8, *range(11, 15), *range(18, 33), *range(34, 40), 41, 43, 44, 46, *range(48, 57), 81, 83}, located(switches))
		self.assertEqual({*range(1, 33)} - {8, 24}, located(coils))
		self.assertEqual({*range(1, 41), 42, 43, *range(45, 65), *range(101, 107)}, located(lamps))
		self.assertEqual({"cabinet_or_service"}, {switches[65]["spatial"]["reason"]} | {lamps[address]["spatial"]["reason"] for address in (65, 66)} | {coils[address]["spatial"]["reason"] for address in (8, 24)})
		self.assertEqual({26: 2, 27: 2}, {address: len(self.points(device)) for address, device in switches.items() if address in located(switches) and len(self.points(device)) > 1})
		self.assertEqual({19: 2, 25: 2, 28: 2, 31: 2, 32: 2}, {address: device["physical"]["quantity"] for address, device in coils.items() if device["kind"] == "flasher" and device["physical"]["quantity"] > 1})
		# Two bulbs of the circuit are in the coin door and have no placement. The table's two lights without a socket are gone.
		self.assertEqual((35, 33), (illumination["physical"]["quantity"], len(self.points(illumination))))
		self.assertEqual({f"gi.master.emitter.{number}" for number in range(1, 36)} - {"gi.master.emitter.29", "gi.master.emitter.33"}, {placement["id"] for placement in illumination["spatial"]["placements"]})
		table = [source for source in self.le["sources"] if source["kind"] == "vpx_table"]
		self.assertEqual([("vpx-table.tron-legacy-le-v11", "56ad2f5318c33dbc12f3aa2515a41d819eb8b95b2ffcd94ebe1044cec4281ae5")], [(source["id"], source["sha256"]) for source in table])

	def test_le_placements_follow_the_playfield(self) -> None:
		switches, coils, lamps = bindings(self.le, "inputs", "pinmame.input.switch"), bindings(self.le, "outputs", "pinmame.output.solenoid"), bindings(self.le, "outputs", "pinmame.output.lamp")
		at = lambda devices, address, index=0: self.points(devices[address])[index]
		# TRON reads from the player's end; the trough runs from its left end to the up-kicker.
		self.assertEqual([4, 3, 2, 1], sorted(range(1, 5), key=lambda address: at(switches, address)[1]))
		self.assertEqual(["TRON T target", "TRON R target", "TRON O target", "TRON N target"], [switches[address]["label"] for address in range(1, 5)])
		self.assertEqual([18, 19, 20, 21], sorted(range(18, 22), key=lambda address: at(switches, address)[0]))
		self.assertEqual([49, 50, 51], sorted(range(49, 52), key=lambda address: at(switches, address)[0]))
		self.assertGreater(at(switches, 51)[0] - at(switches, 49)[0], .09)
		for switch, coil in ((30, 9), (31, 10), (32, 11), (81, 16), (83, 15), (21, 1)):
			self.assertEqual(at(switches, switch), at(coils, coil), (switch, coil))
		for lamp, switch in ((46, 30), (47, 31), (48, 32)):
			self.assertLess(sum((a - b) ** 2 for a, b in zip(at(lamps, lamp), at(switches, switch))) ** .5, .025, lamp)
		# The left ramp ends on the right and the right ramp on the left.
		self.assertLess(at(switches, 34)[0], .1)
		self.assertGreater(at(switches, 37)[0], .5)
		# The disc's opto looks across its front edge. Flasher 29 lights the insert in front of the target bank, with lamp 54.
		order = [at(coils, 5)[1], at(switches, 41)[1], at(switches, 50)[1], at(coils, 29)[1]]
		self.assertEqual(order, sorted(set(order)))
		self.assertEqual(at(lamps, 54), at(coils, 29))
		for relay, driven in ((22, at(coils, 5)), (30, at(coils, 5)), (6, at(switches, 52))):
			self.assertEqual("relay", coils[relay]["kind"])
			self.assertNotEqual(driven, at(coils, relay))
		# Domes 19 stand right of domes 25. In each disc housing the red lens is in front of the blue one.
		self.assertGreater(min(x for x, _ in self.points(coils[19])), .6)
		self.assertLess(max(x for x, _ in self.points(coils[25])), .1)
		for index in (0, 1):
			self.assertGreater(at(coils, 31, index)[1], at(coils, 32, index)[1])
		targets = [at(switches, address) for address in range(1, 5)]
		self.assertEqual(tuple(round(sum(point[axis] for point in targets) / 4, 6) for axis in (0, 1)), at(coils, 3))

	def test_le_table_geometry_keeps_its_objects_and_centers(self) -> None:
		report = load_json(LE_SPATIAL_PATH)
		self.assertEqual(2, report["version"])
		self.assertEqual({"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2115.0}, report["bounds"])
		self.assertEqual("56ad2f5318c33dbc12f3aa2515a41d819eb8b95b2ffcd94ebe1044cec4281ae5", report["source"]["vpx_sha256"])
		self.assertEqual("vpxtool git:v0.33.3", report["source"]["vpxtool_version"])
		points = {(item["type"], item["name"]): item for item in report["objects"]}
		switches = bindings(self.le, "inputs", "pinmame.input.switch")
		for address in (1, 2, 3, 4, 7, 8, 13, 48):
			item = points["Primitive", f"sw{address}p"]
			self.assertEqual(f"gameitems/Primitive.sw{address}p.json", item["source_path"])
			self.assertEqual((item["x"], item["y"]), self.points(switches[address])[0])
			self.assertIn("vpx-table.tron-legacy-le-v11", switches[address]["spatial"]["placements"][0]["provenance"]["source_refs"])
		# The table's three bank targets stand almost on top of each other, so the record does not use them.
		self.assertLess(points["Primitive", "SW51P"]["x"] - points["Primitive", "SW49P"]["x"], .02)
		for address in (49, 50, 51):
			self.assertNotIn("vpx-table.tron-legacy-le-v11", switches[address]["spatial"]["placements"][0]["provenance"]["source_refs"])

	def test_le_ramp_tubes_share_their_emitters(self) -> None:
		lamps = bindings(self.le, "outputs", "pinmame.output.lamp")
		for addresses, published, group in (((101, 102, 103), 29, "rgb.left-ramp"), ((104, 105, 106), 23, "rgb.right-ramp")):
			coordinate_sets = []
			for address, channel in zip(addresses, ("blue", "green", "red"), strict=True):
				physical, placements = lamps[address]["physical"], lamps[address]["spatial"]["placements"]
				self.assertEqual((group, channel, list(addresses)), (physical["shared_emitter_group"], physical["emitter_channel"], physical["co_located_addresses"]))
				self.assertEqual((2, 2), (physical["quantity"], physical["shared_physical_quantity"]))
				self.assertEqual([f"{lamps[address]['id']}.emitter.{number}" for number in range(1, len(placements) + 1)], [placement["id"] for placement in placements])
				coordinate_sets.append(self.points(lamps[address]))
			self.assertGreater(len(coordinate_sets[0]), published)
			self.assertEqual([coordinate_sets[0]] * 3, coordinate_sets)
		# The end of the tube, where the ball leaves the ramp: the left ramp's on the right, the right ramp's on the left.
		self.assertGreater(self.points(lamps[101])[0][0], .7)
		self.assertLess(self.points(lamps[104])[0][0], .2)

	def test_le_register_checks_can_fail(self) -> None:
		seed = le_register.read_seed(ROOT)
		measured = le_register.positions(ROOT)["positions"]
		# Only what the record names may stand without a check on the edition's own drawings or photograph.
		self.assertEqual(set(le_register.UNCHECKED), {name for name, item in measured.items() if "without_enclosed_check" in item})
		self.assertEqual({"Light.l46", "Light.l48"}, {measured[f"lamp-{n}"]["rejected_table_object"]["object"] for n in (46, 48)})

		def rejected(change) -> None:
			mutated = copy.deepcopy(seed)
			change(mutated)
			with patch.object(le_register, "read_seed", return_value=mutated), self.assertRaises(ValueError):
				le_register.positions(ROOT)

		def shift(page: str, group: str, read: str, pixels: float):
			def change(mutated) -> None:
				entry = mutated["pages"][page][group][read]
				(entry["pixel"] if isinstance(entry, dict) else entry)[0] += pixels
			return change

		page = seed["pages"]["page-056"]["image"]["width"]
		rejected(shift("page-056", "matches", "standup-2", page * .05))
		rejected(shift("page-056", "numbers", "41", page * .1))
		rejected(shift("page-058", "numbers", "20", page * .1))
		rejected(shift("page-058", "numbers", "25 rear", page * .6))
		rejected(lambda mutated: mutated["photograph"]["parts"]["relay-bank"].__setitem__(0, mutated["photograph"]["parts"]["relay-bank"][0] + mutated["photograph"]["image"]["width"] * .1))
		rejected(lambda mutated: mutated["photograph"]["parts"]["own-lamp-52"].__setitem__(1, mutated["photograph"]["parts"]["own-lamp-52"][1] + mutated["photograph"]["image"]["height"] * .1))

		def swap(group: dict, one: str, other: str) -> None:
			group[one], group[other] = group[other], group[one]

		rejected(lambda mutated: swap(mutated["photograph"]["parts"], "disc-left-red", "disc-left-blue"))
		rejected(lambda mutated: swap(mutated["pages"]["page-060"]["rings"], "46", "48"))
		rejected(lambda mutated: swap(mutated["ramp_tubes"], "left", "right"))
		rejected(lambda mutated: mutated["back_panel"]["sockets"][2].__setitem__(0, 1060))
		rejected(lambda mutated: mutated["back_panel"]["front_view"]["sockets"].pop())

	def test_le_ramp_switch_on_a_tube_is_not_between_the_tubes(self) -> None:
		tubes = load_json(ROOT / le_register.REGISTER)["ramp_tubes"]["left"]
		lines = [[tuple(point) for point in line] for line in (tubes["short_lights"].values(), tubes["long_light"])]
		self.assertLess(le_register._between(lines, (.681723, .17237)), .025)
		for line in lines:
			for start, end in zip(line[8:18], line[9:19]):
				self.assertGreater(le_register._between(lines, ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)), .025)

	def test_le_names_and_probes_settle_the_disputed_sides(self) -> None:
		names = load_json(ROOT / "tools/seeds/stern/tron-legacy-limited-edition-2011-rom-names.json")["roms"]
		self.assertEqual({"trn_174h", "trn_140h"}, set(names))
		for rom in names.values():
			self.assertEqual(["T", "R", "O", "N"], [re.search(r"\((\w)\)", rom["switches"][str(n)])[1] for n in range(1, 5)])
			self.assertIn("RED DISC", rom["outputs"]["31"])
			self.assertIn("BLUE DISC", rom["outputs"]["32"])
			self.assertEqual([2, 2, 2, 2], [rom["output_quantities"][str(n)] for n in (19, 25, 31, 32)])
		evidence = load_json(ROOT / curate_tron.LE_PROBE_EVIDENCE)["runtime"]["observations"]
		self.assertEqual({"1": 4, "2": 3, "3": 2, "4": 1}, evidence["switch_to_lamp"])
		self.assertEqual({"left-ramp-blue": 101, "left-ramp-green": 102, "left-ramp-red": 103, "right-ramp-blue": 104, "right-ramp-green": 105, "right-ramp-red": 106}, evidence["named_output_addresses"])

	def test_le_probe_rejects_a_run_that_does_not_show_its_claim(self) -> None:
		root = external_root("PINMAME_REVIEW_ARTIFACTS_ROOT")
		self.assertEqual((ROOT / curate_tron.LE_PROBE_EVIDENCE).read_bytes(), canonical_bytes(probe_evidence.build(root / probe_evidence.RETAINED)))
		tubes = load_json(root / probe_evidence.RETAINED / "light-tube-test" / "run.json")
		snapshot = next(item for item in tubes["snapshots"] if item["label"] == "left ramp red on")
		snapshot["active_lamps"] = [*snapshot["active_lamps"], 106]
		with self.assertRaises(ValueError):
			probe_evidence.light_tubes(tubes)
		targets = load_json(root / probe_evidence.RETAINED / "target-probe" / "run.json")
		targets["events"] = [event for event in targets["events"] if not (event["event"] == "lamp" and event["number"] == 3)]
		with self.assertRaises(ValueError):
			probe_evidence.targets_to_lamps(targets)

	def test_le_artifacts_are_generated_and_agree(self) -> None:
		artifacts = le_spatial.artifacts()
		self.assertEqual({le_spatial.PARTIAL_PATH, le_spatial.REPORT_PATH, le_spatial.KNOWLEDGE_PATH}, set(artifacts))
		for path, data in artifacts.items():
			self.assertEqual(data, path.read_bytes(), path)
		self.assertEqual(content_sha256(self.le), load_json(le_spatial.REPORT_PATH)["definition_sha256"])

	def test_le_pictures_and_reads_are_the_retained_ones(self) -> None:
		roots = {name: os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")}
		if not any(roots.values()):
			raise unittest.SkipTest("no evidence root is configured")
		le_register.verify_external(ROOT, lambda name: Path(roots[name]) if roots[name] else None)
		if roots["PINMAME_MANUALS_ROOT"]:
			for name, digest, *_ in le_spatial.PHOTOGRAPHS.values():
				self.assertEqual(digest, file_sha256(Path(roots["PINMAME_MANUALS_ROOT"]) / le_register.RETAINED / "photographs" / f"ipdb-5707-{name}"))
			gallery = Path(roots["PINMAME_MANUALS_ROOT"]) / le_photographs.read_seed(ROOT)["retained"]["photographs"]["directory"]
			for name, digest, *_ in le_spatial.GALLERY.values():
				self.assertEqual(digest, file_sha256(gallery / name))

	def test_pro_extraction_gate_records_rejected_le_sources(self) -> None:
		inventory = self.pro_extraction["table_search"]
		self.assertTrue(inventory["acquisition"]["exact_source_target_exists"])
		self.assertFalse(inventory["acquisition"]["exact_source_copied"])
		self.assertTrue(inventory["acquisition"]["rejected_candidate_retained"])
		self.assertTrue(inventory["acquisition"]["rejected_candidate_extraction_performed"])
		self.assertFalse(inventory["acquisition"]["exact_pro_extraction_performed"])
		self.assertEqual(["local-table-library[0]", "local-table-library[1]", "authenticated-community-downloads"], inventory["acquisition"]["search_order"])
		self.assertEqual(5, len(inventory["candidates"]))
		self.assertTrue(all(not candidate["accepted"] for candidate in inventory["candidates"]))
		self.assertTrue(all(candidate["vpxtool"]["rom"] == "trn_174h" for candidate in inventory["candidates"]))

		candidate = next(candidate for candidate in inventory["candidates"] if candidate["sha256"] == "876b833bde197cabf2a37aa4b6f1bd4bcfeca4e6dfe5552a8316f0a60b2aacfb")
		self.assertEqual(64176128, candidate["bytes"])
		self.assertEqual("https://www.vpforums.org/index.php?app=downloads&showfile=15427", candidate["download_url"])
		self.assertEqual("limited_edition_rejected_negative_identity", candidate["classification"])
		self.assertTrue(candidate["retained_only_as_negative_identity_evidence"])
		self.assertFalse(candidate["pro_coordinates_eligible"])
		self.assertFalse(candidate["provenance_eligible"])
		self.assertIn("DTBank4.SolDropUp", candidate["rejection"])
		self.assertIn("D13/D14", candidate["rejection"])
		self.assertEqual("6d40356884812cf5a35f70fa78051f43697129b16ad86cf997354f29776fd42a", candidate["download_archive"]["sha256"])
		web_record = next(item for item in inventory["web_candidates"] if item["url"].endswith("showfile=15427"))
		self.assertEqual({"url", "result", "accepted", "candidate_sha256"}, set(web_record))
		self.assertEqual(candidate["sha256"], web_record["candidate_sha256"])

	def test_rejected_candidate_never_enters_pro_definition_or_provenance(self) -> None:
		self.assertIn("retained only as negative identity evidence", self.pro_knowledge)
		self.assertIn("must not supply Pro coordinates or provenance", self.pro_knowledge)
		self.assertIn("retained only as negative identity evidence", self.tron_curator)
		self.assertIn("must not supply Pro coordinates or provenance", self.tron_curator)
		self.assertIn("staged from `SolLFlipper` through `LeftFlipper1`", self.pro_knowledge)
		self.assertIn("dedicated `SolCallback(12)` hook commented out", self.pro_knowledge)
		# The Limited Edition table is a second reading of the four ramp switches, flasher 29 and the general illumination's two reflectors, and nothing else.
		self.assertEqual(["vpx-table.tron-legacy-le-v11"], [source["id"] for source in self.pro["sources"] if source["kind"] == "vpx_table"])
		cites = {(item["binding"]["group"].rsplit(".", 1)[1], item["binding"]["device"]) for item in self.pro["inputs"] + self.pro["outputs"] if "vpx-table.tron-legacy-le-v11" in json.dumps(item)}
		self.assertEqual({("solenoid", 29), ("gi", 0), *(("switch", n) for n in (34, 35, 37, 38))}, cites)
		pro_json = json.dumps(self.pro, sort_keys=True)
		for forbidden in ("876b833bde197", "Bigus", "showfile=15427", "vpforums-showfile-15427"):
			self.assertNotIn(forbidden, pro_json)

	def test_changed_tron_pro_files_contain_no_developer_absolute_paths(self) -> None:
		for path in (
			PRO_PATH,
			PRO_KNOWLEDGE_PATH,
			PRO_EXTRACTION_PATH,
			TRON_CURATOR_PATH,
			ROOT / "tools" / "curate_tron_pro_spatial.py",
			ROOT / pro_spatial.REGISTER,
			ROOT / "tests" / "test_tron.py",
			le_spatial.REPORT_PATH,
			le_spatial.KNOWLEDGE_PATH,
			ROOT / "tools" / "curate_tron_le_spatial.py",
			ROOT / "tools" / "tron_le_register.py",
			ROOT / "tools" / "tron_le_probe_evidence.py",
			ROOT / le_register.REGISTER,
		):
			self.assertNotRegex(path.read_text(encoding="utf-8"), re.compile(r"(?i)\b[a-z]:[\\/]"), path)

	def test_rejected_candidate_cache_is_byte_identical_and_proves_le_identity(self) -> None:
		candidate = next(candidate for candidate in self.pro_extraction["table_search"]["candidates"] if candidate["sha256"] == "876b833bde197cabf2a37aa4b6f1bd4bcfeca4e6dfe5552a8316f0a60b2aacfb")
		candidate_root = external_root("PINMAME_VPX_SOURCES_ROOT") / "stern" / "tron-legacy-pro-2011" / "rejected" / "vpforums-showfile-15427"
		artifacts = (
			(candidate_root / "source" / "Tron Legacy (Stern 2011)_Bigus(MOD)4.0.vpx", candidate["sha256"]),
			(candidate_root / "download-archive" / "Tron Legacy (Stern 2011)_Bigus(MOD)4.0.vpx.zip", candidate["download_archive"]["sha256"]),
			(candidate_root / "analysis" / "script.vbs", candidate["vpxtool"]["analysis_script_sha256"]),
			(candidate_root / "extraction" / "script.vbs", candidate["vpxtool"]["extracted_script_sha256"]),
		)
		for path, expected_sha256 in artifacts:
			self.assertTrue(path.is_file(), path)
			self.assertEqual(expected_sha256, file_sha256(path))
		script = artifacts[3][0].read_text(encoding="utf-8", errors="replace")
		self.assertRegex(script, re.compile(r'cGameName\s*=\s*"trn_174h"', re.IGNORECASE))
		self.assertRegex(script, re.compile(r'SolCallback\(3\)\s*=\s*"DTBank4\.SolDropUp"', re.IGNORECASE))
		self.assertIn("LeftFlipper1.RotateToEnd", script)

	def test_pro_artifacts_are_generated_and_agree(self) -> None:
		artifacts = pro_spatial.artifacts()
		self.assertEqual({pro_spatial.DEFINITION, pro_spatial.REPORT, pro_spatial.KNOWLEDGE}, set(artifacts))
		for path, data in artifacts.items():
			self.assertEqual(data, (ROOT / path).read_bytes(), path)
		pro_spatial.check()
		self.assertEqual(content_sha256(self.pro), self.pro_extraction["definition_sha256"])
		runtime_source = next(source for source in self.pro["sources"] if source["id"] == "runtime.tron-legacy-pro.boot-start")
		report_runtime = self.pro_extraction["table_search"]["external_evidence"]["pro_runtime"]
		self.assertEqual(runtime_source["uri"], report_runtime["path"])
		self.assertEqual(runtime_source["sha256"], report_runtime["sha256"])

	@staticmethod
	def points(device: dict[str, object]) -> list[tuple[float, float]]:
		return [(placement["x"], placement["y"]) for placement in device["spatial"]["placements"]]

	def test_pro_places_every_fitted_playfield_device(self) -> None:
		switches, coils, lamps = (bindings(self.pro, kind, f"pinmame.{group}") for kind, group in (("inputs", "input.switch"), ("outputs", "output.solenoid"), ("outputs", "output.lamp")))
		illumination = bindings(self.pro, "outputs", "pinmame.output.gi")[0]
		located = lambda devices: {address for address, device in devices.items() if device["spatial"]["status"] in {"validated", "observed"}}
		self.assertEqual({*range(1, 5), 7, 8, *range(11, 15), *range(18, 33), *range(34, 40), 41, 43, 44, 46, *range(48, 54), 81, 83, 87}, located(switches))
		self.assertEqual({*range(1, 33)} - {8, 24}, located(coils))
		self.assertEqual({*range(3, 36), *range(37, 46), *range(48, 54), *range(55, 65), 66}, located(lamps))
		self.assertEqual({"cabinet_or_service"}, {lamps[address]["spatial"]["reason"] for address in (1, 2)} | {coils[address]["spatial"]["reason"] for address in (8, 24)})
		self.assertEqual(("virtual", "virtual"), (coils[33]["spatial"]["reason"], coils[34]["spatial"]["reason"]))
		self.assertEqual({26: 2, 27: 2}, {address: len(self.points(device)) for address, device in switches.items() if address in located(switches) and len(self.points(device)) > 1})
		self.assertEqual({28: 2, 31: 2, 32: 2}, {address: device["physical"]["quantity"] for address, device in coils.items() if device["kind"] == "flasher" and device["physical"]["quantity"] > 1})
		# Two bulbs of the circuit are in the coin door and have no placement.
		self.assertEqual((35, 33), (illumination["physical"]["quantity"], len(self.points(illumination))))
		self.assertEqual(8, sum(1 for _, y in [*self.points(illumination), *self.points(coils[28])] if y == 0))

	def test_pro_placements_follow_the_playfield(self) -> None:
		switches, coils = bindings(self.pro, "inputs", "pinmame.input.switch"), bindings(self.pro, "outputs", "pinmame.output.solenoid")
		at = lambda devices, address: self.points(devices[address])[0]
		# TRON reads from the rear, the trough from its left end to the up-kicker, the target bank from the left.
		self.assertEqual([1, 2, 3, 4], sorted(range(1, 5), key=lambda address: at(switches, address)[1]))
		self.assertEqual([18, 19, 20, 21], sorted(range(18, 22), key=lambda address: at(switches, address)[0]))
		self.assertEqual([49, 50, 51], sorted(range(49, 52), key=lambda address: at(switches, address)[0]))
		for switch, coil in ((30, 9), (31, 10), (32, 11), (81, 16), (83, 15), (87, 12), (21, 1)):
			self.assertEqual(at(switches, switch), at(coils, coil), (switch, coil))
		self.assertLess(at(switches, 30)[0], at(switches, 32)[0])
		self.assertLess(at(switches, 32)[0], at(switches, 31)[0])
		# The disc's opto looks across its front edge. Flasher 29 lights the insert in front of the target bank, with lamp 44.
		order = [at(coils, 5)[1], at(switches, 41)[1], at(switches, 50)[1], at(coils, 29)[1]]
		self.assertEqual(order, sorted(set(order)))
		self.assertEqual(at(bindings(self.pro, "outputs", "pinmame.output.lamp"), 44), at(coils, 29))
		# The three relays stand at their own boards, not at the disc and bank they control.
		for relay, driven in ((3, at(coils, 5)), (30, at(coils, 5)), (6, at(switches, 52))):
			self.assertEqual("validated", coils[relay]["spatial"]["status"])
			self.assertNotEqual(driven, at(coils, relay))

	def test_pro_register_checks_can_fail(self) -> None:
		seed = pro_spatial.read_seed(ROOT)
		measured = pro_spatial.positions(ROOT)
		self.assertTrue(all(item["enclosed"] for item in measured["register"]["positions"].values()))
		self.assertTrue(all(item["checks"] for item in measured["positions"].values()))

		def rejected(change) -> None:
			mutated = copy.deepcopy(seed)
			change(mutated)
			with patch.object(pro_spatial, "read_seed", return_value=mutated), self.assertRaises(ValueError):
				pro_spatial.positions(ROOT)

		def shift(page: str, read: str, pixels: float):
			def change(mutated) -> None:
				mutated["pages"][page]["reads"][read]["pixel"][0] += pixels
			return change

		rejected(shift("board", "lamp-20", 60))
		rejected(shift("page-50", "callout-35", 120))
		rejected(shift("page-52", "callout-21", 120))
		rejected(shift("page-50", "callout-18-22", 120))
		rejected(shift("page-50", "callout-41", 60))
		# Three sockets stand under flasher domes. Only the drawing without domes confirms them.
		for name in ("gi-01", "gi-08", "gi-13"):
			self.assertEqual(["page-41"], [check["page"] for check in measured["register"]["positions"][name]["checks"]])
			rejected(shift("page-41", name, 20))
		# The larger shape that covers part of gi-08 is dome 19, too far from the hole to stand in for the socket.
		shapes = seed["parts_page_shapes"]
		rejected(lambda mutated: mutated["pages"]["page-41"]["reads"][shapes["other_shape"]["beside"]].update(pixel=shapes["other_shape"]["pixel"]))
		rejected(shift("page-41", "bank-fixings", 20))
		# The bulb under the FLYNN'S plastic cannot move into the flasher's hole, nor the flasher into the bulb's.
		rejected(lambda mutated: mutated["pages"]["board"]["reads"]["gi-21"].update(mutated["pages"]["board"]["reads"]["zen-hole"]))
		rejected(lambda mutated: mutated["socket_holes"]["holes"]["gi-21"].update(mutated["socket_holes"]["holes"]["zen-opening"]))
		# Switch 38 stands outside the shared lamps; the shared lane switches enclose it.
		rejected(lambda mutated: mutated["ramp_table_parts"].clear())
		rejected(lambda mutated: mutated["apron_link"].__setitem__("pairs", mutated["apron_link"]["pairs"][5:]))
		rejected(lambda mutated: mutated["back_panel"]["photograph"]["sockets"][2].__setitem__(0, 330))
		rejected(lambda mutated: mutated["back_panel"]["photograph"]["sockets"].pop())
		rejected(lambda mutated: mutated["back_panel"]["photograph"]["domes"].append([300, 200]))
		rejected(lambda mutated: mutated["back_panel"]["drawing"]["holes"].pop("panel-3"))
		# Shares of the wooden panel, which is wider than the sheet, put the outer lamps too far out.
		rejected(lambda mutated: mutated["back_panel"]["drawing"].update(sheet_edges=[561, 919]))
		# The parts under the board stand at the screw holes of a bare one, and the slingshot bulbs in their openings.
		for name in ("sling-coil-left", "eject-coil", "launch", "bank-assembly", "relay-direction"):
			rejected(shift("underside", f"{name}-screw-1", 40))
		rejected(shift("underside", "relay-motor-hole-1", 120))
		rejected(shift("page-50", "sling-coil-right", 40))
		rejected(lambda mutated: mutated["mountings"]["screws"].update({"eject-coil": mutated["mountings"]["screws"]["launch"]}))
		rejected(lambda mutated: mutated["openings"]["parts"].update({"gi-16": "right slingshot bulb"}))
		rejected(lambda mutated: mutated["openings"]["parts"].pop("gi-25"))

	def test_pro_photographs_locate_the_raised_parts(self) -> None:
		cameras, measured = pro_spatial.read_cameras(ROOT), pro_spatial.positions(ROOT)

		def rejected(change) -> None:
			mutated = copy.deepcopy(cameras)
			change(mutated)
			with patch.object(pro_spatial, "read_cameras", return_value=mutated), self.assertRaises(ValueError):
				pro_spatial.positions(ROOT)

		self.assertEqual({"dome-19", "dome-22", "dome-23", "dome-25", "spinner-36", "spinner-44"}, {name for name, part in measured["cameras"]["parts"].items() if "object" in part})
		rejected(lambda mutated: mutated["photos"]["rear"]["reads"]["ramp-35"].__setitem__(0, 330))
		rejected(lambda mutated: mutated["photos"]["owner-whole"]["reads"]["panel-2"].__setitem__(0, 540))
		rejected(lambda mutated: mutated["parts"].update({"dome-25": mutated["parts"]["dome-25"] | {"object": "dome-19"}}))
		# The photograph that gives the sheet's edges cannot check the drawing as well.
		rejected(lambda mutated: mutated["panel_sheet"].update(photo="owner-whole"))

	def test_pro_photographs_do_not_confirm_the_back_panel(self) -> None:
		panel, seed = self.pro_extraction["back_panel"], pro_spatial.read_cameras(ROOT)
		self.assertEqual([], panel["confirmed"])
		self.assertEqual(10, len(panel["trials"]))
		for read, result in panel["trials"].items():
			self.assertEqual(set(panel_stability.LENSES), set(result["x"]))
			errors = [math.dist(seed["photos"][key]["reads"][read], second[read]) for key, second in seed["second_reads"].items()]
			self.assertAlmostEqual(max(1.0, *errors), result["read_error_pixels"], delta=.051)
			outside = result["worst_x_offset"]["lenses_and_read_error"] > .02 or max(map(abs, result["y_range"]["lenses_and_read_error"])) > .03
			self.assertTrue(outside, read)

	def test_pro_back_panel_agrees_with_photographs_of_one_machine(self) -> None:
		places = self.pro_extraction["back_panel"]["places"]
		self.assertEqual(8, len(places))
		for name, place in places.items():
			self.assertLessEqual(place["offset"], 0.02, name)
			self.assertAlmostEqual(abs(place["drawing_x"] - place["photographs_x"]), place["offset"], delta=0.0011)
			self.assertEqual(place["drawing_x"], self.pro_extraction["positions"][name]["x"])
		seed = pro_spatial.read_cameras(ROOT)
		users = {key for name in places for reads in ([seed["parts"][name]["reads"]] if "reads" in seed["parts"][name] else seed["parts"][name]["ends"]) for key in reads}
		self.assertEqual({"owner-rear", "owner-whole"}, users)
		posts = {source["id"]: source for source in self.pro["sources"]}
		self.assertEqual(1, len({posts[pro_spatial.CAMERA_SOURCES[key]]["attribution"] for key in users}))

	def test_pro_names_the_parts_that_rest_on_one_drawing(self) -> None:
		single = self.pro_extraction["single_drawing"]
		self.assertEqual(["arch-left", "arch-right"], single["measured_inside_the_controls"])
		self.assertEqual([], single["measured_beyond_the_controls"])
		coils = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		for address in (20, 21):
			self.assertIn("rests on the manual's drawing alone", coils[address]["physical"]["notes"])
		# Without the table's contradiction the reflectors would rest on one drawing, and a listed part must not be left out.
		for changed in ({"OBSERVED": pro_spatial.OBSERVED - {"reflector-left"}}, {"ONE_DRAWING": {"arch-left"}}, {"REFLECTOR_LIGHTS": {"reflector-left": "f128b2"}}):
			with patch.multiple(pro_spatial, **changed), self.assertRaises(ValueError):
				pro_spatial.positions(ROOT)

	def test_combined_curator_verifies_the_evidence_before_it_writes(self) -> None:
		with patch.object(pro_spatial, "verify_external", side_effect=RuntimeError("retained pictures changed")), patch("curate_tron.write_json") as written:
			with self.assertRaisesRegex(RuntimeError, "retained pictures changed"):
				curate_tron.main()
			written.assert_not_called()

	def test_pro_curator_refuses_to_overwrite_a_changed_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as folder:
			target = Path(folder)
			(target / "note.md").write_bytes(b"edited by hand\n")
			with patch.object(pro_spatial, "artifacts", return_value={Path("new.json"): b"{}\n", Path("note.md"): b"generated\n"}):
				with self.assertRaisesRegex(RuntimeError, "refusing to overwrite"):
					pro_spatial.generate(target)
				self.assertEqual(["note.md"], [path.name for path in target.iterdir()])
				(target / pro_spatial.AUTHOR_READY).parent.mkdir(parents=True)
				(target / pro_spatial.AUTHOR_READY).write_bytes(b"{}\n")
				with self.assertRaisesRegex(RuntimeError, "while the author-ready one exists"):
					pro_spatial.generate(target)

	def test_pro_lamp_notes_follow_the_bulbs_on_its_chart(self) -> None:
		lamps = bindings(self.pro, "outputs", "pinmame.output.lamp")
		self.assertEqual({35, 44}, {address for address, lamp in lamps.items() if "#44 bulb" in lamp.get("physical", {}).get("notes", "")})
		self.assertEqual({60, 61, 62}, {address for address, lamp in lamps.items() if "Factory LED" in lamp.get("physical", {}).get("notes", "")})

	def test_pro_pictures_and_reads_are_the_retained_ones(self) -> None:
		roots = {name: os.environ.get(name) for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")}
		if not any(roots.values()):
			raise unittest.SkipTest("no evidence root is configured")
		pro_spatial.verify_external(ROOT, lambda name: Path(roots[name]) if roots[name] else None)

	def test_supported_driver_family_is_exhaustively_split_by_physical_model(self) -> None:
		pro = {driver["id"] for driver in self.pro["drivers"]}
		limited_edition = {driver["id"] for driver in self.le["drivers"]}
		self.assertEqual({"trn_110", "trn_120", "trn_140", "trn_150", "trn_160", "trn_170", "trn_174", "trn_17402"}, pro)
		self.assertEqual({"trn_100h", "trn_110h", "trn_130h", "trn_140h", "trn_174h"}, limited_edition)
		self.assertFalse(pro & limited_edition)
		catalog = load_json(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({driver["id"] for driver in catalog["drivers"] if driver["id"].startswith("trn_")}, pro | limited_edition)
		self.assertEqual(5682, self.pro["machine"]["ipdb_id"])
		self.assertEqual(5707, self.le["machine"]["ipdb_id"])
		self.assertEqual("I-00B9", self.pro["machine"]["model_number"])
		self.assertEqual("I-00C2", self.le["machine"]["model_number"])

	def test_complete_switch_and_dip_spaces_include_model_differences(self) -> None:
		for definition in (self.pro, self.le):
			switches = bindings(definition, "inputs", "pinmame.input.switch")
			self.assertEqual(set(range(1, 73)) | set(range(81, 89)) | set(range(-7, 1)), set(switches))
			self.assertEqual(set(range(1, 9)), set(bindings(definition, "inputs", "pinmame.input.dip")))
			self.assertTrue(switches[83]["normally_closed"])
			self.assertTrue(switches[81]["normally_closed"])
			self.assertEqual("unused", switches[33]["availability"])
		pro = bindings(self.pro, "inputs", "pinmame.input.switch")
		limited_edition = bindings(self.le, "inputs", "pinmame.input.switch")
		self.assertTrue(all(pro[address]["availability"] == "unused" for address in (54, 55, 56)))
		self.assertTrue(all(limited_edition[address]["availability"] == "used" for address in (54, 55, 56)))
		self.assertEqual("used", pro[88]["availability"])
		self.assertEqual("used", pro[87]["availability"])
		self.assertTrue(pro[87]["normally_closed"])
		self.assertEqual("unused", limited_edition[88]["availability"])
		self.assertEqual("unused", limited_edition[87]["availability"])
		self.assertIn("stages the upper-left flipper from the left-flipper control", limited_edition[88]["physical"]["notes"])
		self.assertIn("PDF page 49, D-13", pro[88]["physical"]["notes"])
		self.assertIn("PDF page 55, D-13", limited_edition[88]["physical"]["notes"])
		for switches in (pro, limited_edition):
			self.assertTrue(switches[22]["pulse"])
			for address in (14, 25, 28):
				self.assertFalse(switches[address]["pulse"])
				self.assertEqual("leaf", switches[address]["physical"]["switch_type"])

	def test_main_outputs_are_complete_and_model_specific(self) -> None:
		pro = bindings(self.pro, "outputs", "pinmame.output.solenoid")
		limited_edition = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual(set(range(1, 35)), set(pro))
		self.assertEqual(set(range(1, 35)), set(limited_edition))
		self.assertEqual("Disc direction relay", pro[3]["label"])
		self.assertEqual("TRON four-bank drop-target reset", limited_edition[3]["label"])
		self.assertEqual("Lower left flasher", pro[22]["label"])
		self.assertEqual("Disc direction relay", limited_edition[22]["label"])
		self.assertEqual("Lower right flasher", pro[23]["label"])
		self.assertEqual("Recognizer motor relay", limited_edition[23]["label"])
		self.assertEqual("Upper-left flipper", limited_edition[12]["label"])
		self.assertEqual("optional", limited_edition[8]["availability"])
		self.assertEqual("optional", limited_edition[24]["availability"])
		self.assertEqual("virtual", limited_edition[33]["kind"])
		self.assertEqual("unused", limited_edition[34]["availability"])
		self.assertIn("commented-out SolCallback(34)", limited_edition[34]["physical"]["notes"])
		self.assertEqual("J8-P11", limited_edition[9]["wiring"]["control_connection"])
		self.assertNotIn("vpx.tron-legacy-le-vpm-1.1.4", pro[3]["provenance"]["source_refs"])

	def test_lamp_maps_and_tricolor_public_order_are_exact(self) -> None:
		pro = bindings(self.pro, "outputs", "pinmame.output.lamp")
		limited_edition = bindings(self.le, "outputs", "pinmame.output.lamp")
		expected_addresses = set(range(1, 81)) | set(range(101, 107))
		self.assertEqual(expected_addresses, set(pro))
		self.assertEqual(expected_addresses, set(limited_edition))
		self.assertEqual(set(range(1, 36)) | set(range(37, 46)) | set(range(48, 54)) | set(range(55, 65)) | {66}, {address for address, lamp in pro.items() if lamp["availability"] == "used"})
		self.assertEqual(set(range(1, 41)) | {42, 43} | set(range(45, 67)) | set(range(101, 107)), {address for address, lamp in limited_edition.items() if lamp["availability"] == "used"})
		self.assertTrue(all(pro[address]["availability"] == "unused" for address in range(101, 107)))
		self.assertEqual(["Left ramp blue", "Left ramp green", "Left ramp red", "Right ramp blue", "Right ramp green", "Right ramp red"], [limited_edition[address]["label"] for address in range(101, 107)])
		self.assertEqual({0}, set(bindings(self.pro, "outputs", "pinmame.output.gi")))
		self.assertEqual({0}, set(bindings(self.le, "outputs", "pinmame.output.gi")))
		self.assertNotIn("vpx.tron-legacy-le-vpm-1.1.4", pro[1]["provenance"]["source_refs"])

	def test_custom_mechanisms_are_recreatable_and_not_cross_contaminated(self) -> None:
		pro = {item["id"]: item for item in self.pro["mechanisms"]}
		limited_edition = {item["id"]: item for item in self.le["mechanisms"]}
		self.assertIn("mechanism.tron-standups", pro)
		self.assertNotIn("mechanism.tron-drop-bank", pro)
		self.assertNotIn("mechanism.recognizer-toy", pro)
		self.assertIn("mechanism.tron-drop-bank", limited_edition)
		self.assertIn("mechanism.recognizer-toy", limited_edition)
		self.assertEqual(["device.tron-four-bank-drop-target-reset"], limited_edition["mechanism.tron-drop-bank"]["actuators"])
		self.assertEqual(3, len(limited_edition["mechanism.recognizer-toy"]["positions"]))
		self.assertIn("initializes down on switch 52", limited_edition["mechanism.recognizer-bank"]["behavior"])
		for definition in (pro, limited_edition):
			disc = definition["mechanism.disc"]
			self.assertEqual({"device.disc-motor-power", "device.disc-direction-relay", "device.disc-motor-relay"}, set(disc["actuators"]))
			self.assertIn("carry and throw balls", disc["behavior"])

	def test_manual_script_and_exact_rom_evidence_are_pinned(self) -> None:
		for definition in (self.pro, self.le):
			sources = {source["id"]: source for source in definition["sources"]}
			self.assertEqual("1212d9f1f5bdb33e9b248299d0e1693ad1103f82129234a1348f0aa8edd47e84", sources["manual.tron-legacy-pro-le.2011"]["sha256"])
			self.assertEqual("d257913fb05fa054bbf15a8605d4b9b3af2887514355784cbfbc5c92a36adfcc", sources["vpx.tron-legacy-le-vpm-1.1.4"]["sha256"])
			self.assertTrue(sources["vpx.tron-legacy-le-vpm-1.1.4"]["known_working"])
		self.assertEqual("610e8fc71fdd83a94748ebe8691aeaa5964986e2d236ce6b7c46ed13602ff772", self.pro_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("51af7aa06cbdd8286101a9dba0b8d2376f957d14a9ae6b0172ed6806683be490", self.pro_evidence["runtime"]["raw_runs"][0]["sha256"])
		self.assertEqual("7ae5392a3bf6f9a7d282bf3ca002eea00a84ffd8cf39ff9af2e77a75e0eac44b", self.le_evidence["runtime"]["rom_archive_sha256"])
		self.assertEqual("92dee327b8700943e258f6ac6c0b7a2b8716b0070698069125cb2be5ed4b306f", self.le_evidence["runtime"]["raw_runs"][0]["sha256"])
		self.assertEqual({101, 102, 103, 104, 105, 106}, set(self.le_evidence["runtime"]["observations"]["lamp_addresses_seen"]) & set(range(101, 107)))
		self.assertFalse(set(self.pro_evidence["runtime"]["observations"]["lamp_addresses_seen"]) & set(range(101, 107)))
		self.assertIn("--initial-switch 52", self.pro_evidence["runtime"]["command_template"])

	def test_le_dome_pairs_follow_the_chart_and_the_script(self) -> None:
		outputs = bindings(self.le, "outputs", "pinmame.output.solenoid")
		self.assertEqual(["Right dome flashers x2", "Left dome flashers x2", "Disc red flashers x2", "Disc blue flashers x2"], [outputs[address]["label"] for address in (19, 25, 31, 32)])
		for address in (19, 25, 31, 32):
			self.assertEqual("validated", outputs[address]["provenance"]["status"])
			self.assertIn(curate_tron.LE_ROM_SOURCE, outputs[address]["provenance"]["source_refs"])
			self.assertIn("The device ID keeps", outputs[address]["physical"]["notes"])
		for address in (19, 25):
			self.assertIn("FLASH: LEFT RAMP", outputs[address]["physical"]["notes"])
			self.assertIn("VPW Mod 0.24", outputs[address]["physical"]["notes"])

	def test_candidate_geometry_rejects_report_tampering_and_vpxtool_version_drift(self) -> None:
		curator = le_spatial

		report = load_json(LE_SPATIAL_PATH)
		with tempfile.TemporaryDirectory() as temporary:
			temporary_root = Path(temporary)
			modified_object = temporary_root / "modified-object.json"
			tampered = json.loads(json.dumps(report))
			tampered["objects"][0]["x"] += 0.001
			modified_object.write_text(json.dumps(tampered), encoding="utf-8")
			with self.assertRaisesRegex(ValueError, "SHA-256"):
				curator.CandidateGeometry(modified_object)
			modified_content = temporary_root / "modified-content.json"
			modified_content.write_text(LE_SPATIAL_PATH.read_text(encoding="utf-8") + "\n", encoding="utf-8")
			with self.assertRaisesRegex(ValueError, "SHA-256"):
				curator.CandidateGeometry(modified_content)
			for version in (None, "vpxtool git:v0.33.2"):
				version_path = temporary_root / ("missing-version.json" if version is None else "wrong-version.json")
				version_tampered = json.loads(json.dumps(report))
				if version is None:
					del version_tampered["source"]["vpxtool_version"]
				else:
					version_tampered["source"]["vpxtool_version"] = version
				version_path.write_text(json.dumps(version_tampered), encoding="utf-8")
				with patch.object(curator, "SPATIAL_EVIDENCE_SHA256", file_sha256(version_path)):
					with self.assertRaisesRegex(ValueError, "vpxtool version"):
						curator.CandidateGeometry(version_path)

	def test_le_generation_is_idempotent_and_refuses_clobber_or_author_ready(self) -> None:
		curator = le_spatial

		with tempfile.TemporaryDirectory() as temporary:
			temporary_root = Path(temporary)
			author_ready = temporary_root / "author-ready.json"
			knowledge = temporary_root / "knowledge.md"
			partial, report = temporary_root / "partial.json", temporary_root / "report.json"
			with patch.object(curator, "AUTHOR_READY_PATH", author_ready), patch.object(curator, "KNOWLEDGE_PATH", knowledge), patch.object(curator, "PARTIAL_PATH", partial), patch.object(curator, "REPORT_PATH", report):
				curator.generate()
				first_partial = partial.read_bytes()
				first_knowledge = knowledge.read_bytes()
				curator.generate()
				self.assertEqual(first_partial, partial.read_bytes())
				self.assertEqual(first_knowledge, knowledge.read_bytes())
				partial.write_text("{\"unexpected\": true}\n", encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, r"verify the source inputs, remove this generated output, and rerun tools/curate_tron\.py"):
					curator.generate()
				self.assertEqual("{\"unexpected\": true}\n", partial.read_text(encoding="utf-8"))
				partial.write_bytes(first_partial)
				knowledge.write_text("unexpected\n", encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, r"verify the source inputs, remove this generated output, and rerun tools/curate_tron\.py"):
					curator.generate()
				self.assertEqual("unexpected\n", knowledge.read_text(encoding="utf-8"))
				author_ready.write_text("{}\n", encoding="utf-8")
				with self.assertRaisesRegex(RuntimeError, "while an author-ready artifact exists"):
					curator.generate()

	def test_every_runtime_observation_resolves_to_a_declared_output(self) -> None:
		for definition, evidence in ((self.pro, self.pro_evidence), (self.le, self.le_evidence)):
			groups = {
				"solenoid_addresses_seen": bindings(definition, "outputs", "pinmame.output.solenoid"),
				"lamp_addresses_seen": bindings(definition, "outputs", "pinmame.output.lamp"),
				"gi_addresses_seen": bindings(definition, "outputs", "pinmame.output.gi"),
			}
			for observation, declared in groups.items():
				self.assertFalse(set(evidence["runtime"]["observations"][observation]) - set(declared), observation)

	def test_bindings_and_semantic_ids_are_unique(self) -> None:
		for definition in (self.pro, self.le):
			for collection in (definition["inputs"], definition["outputs"]):
				bindings_seen = [(item["binding"]["group"], item["binding"]["device"]) for item in collection]
				self.assertEqual(len(bindings_seen), len(set(bindings_seen)))
				ids = [item["id"] for item in collection]
				self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
	unittest.main()

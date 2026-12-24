"""Regression checks for the Bally Atlantis (1989) partial definition."""

from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import atlantis_runtime_summary as runtime_summary  # noqa: E402
import curate_atlantis as curator  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

DEFINITION = ROOT / "machines" / "partial" / "bally" / "atlantis-1989.json"
SUMMARY = ROOT / "evidence" / "runtime" / "by6803" / "atlantis-1989-harness.json"
# Written out here rather than read from the curator: the ROM's coil test number and public address.
EXPECTED_COILS = {**{n: n for n in range(1, 13)}, 13: 14, 14: 15, 15: 18, 16: 19}
# Printed lamp number -> public address, spot checks across both half-waves and all three connectors.
EXPECTED_LAMPS = {4: 2, 8: 19, 13: 5, 15: 37, 28: 10, 32: 27, 45: 47, 50: 66, 54: 83, 56: 68, 62: 70, 77: 75, 78: 91, 86: 78}
UNFITTED_LAMPS = {50, 54, 63, 79, 94, 95}
# Devices whose position rests on the location drawings alone.
DRAWING_ONLY = {f"solenoid.{n}" for n in (3, 7, 8, 10, 14, 18)} | {f"switch.{n}" for n in (8, 20, 21, 37)}
# Red and white G.I. placements that the photographs confirm; the five pairs 17.16-20 and 33.20-24 swap the table's bulbs.
CONFIRMED_GI = {"lamp.17": {1, 10, 16, 17, 18, 19, 20}, "lamp.33": {5, 20, 21, 22, 23, 24}}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


class AtlantisDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION)
		cls.devices = {d["id"]: d for d in cls.definition["inputs"] + cls.definition["outputs"]}

	def alias(self, device_id: str, namespace: str) -> str:
		return next(a["value"] for a in self.devices[device_id]["aliases"] if a["namespace"] == namespace)

	def test_curator_reproduces_the_artifacts(self) -> None:
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_atlantis.py"), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.atlantis.1989", 106, "2006", "GrNlV-MDydr"), (machine["id"], machine["ipdb_id"], machine["model_number"], machine["opdb_id"]))
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual({"atlantis", "atlantist"}, set(drivers))
		self.assertEqual("atlantis", drivers["atlantist"]["clone_of"])
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in drivers.values()))
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual({"atlantis": curator.MACHINE_ID, "atlantist": curator.MACHINE_ID}, {d["id"]: d["machine_id"] for d in catalog["drivers"] if d["id"] in drivers})

	def test_coverage_names_its_only_blocker(self) -> None:
		self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual("pinmame.by6803", self.definition["controller"]["platform"])

	def test_full_address_enumeration(self) -> None:
		found = {}
		for device in self.devices.values():
			found.setdefault(device["binding"]["group"], set()).add(device["binding"]["device"])
		self.assertEqual({-7, -6} | set(range(1, 49)) | set(range(81, 89)), found["pinmame.input.switch"])
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), found["pinmame.output.solenoid"])
		self.assertEqual({n for n in range(1, 96) if n % 16}, found["pinmame.output.lamp"])
		self.assertEqual([(0, 9, 7), (1, 2, 7), (2, 28, 7), (3, 35, 1), (4, 22, 6)], [(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]])
		unused = {i for i, d in self.devices.items() if d["availability"] == "unused"}
		self.assertEqual({"switch.minus-6", "switch.41", "solenoid.13", "solenoid.20"} | {f"switch.{n}" for n in (81, 83, 85, 86, 87, 88)} | {f"lamp.{n}" for n in UNFITTED_LAMPS}, unused)

	def test_switches(self) -> None:
		labels = {1: "Drop target #1 (left)", 8: "Outhole", 22: "Plug-post sensor", 32: "Turnaround loop", 40: "Popper dish", 44: "Ball in submarine", 48: "Right trough #3"}
		for address, label in labels.items():
			self.assertEqual(label, self.devices[f"switch.{address}"]["label"])
		for address in [n for n in range(1, 49) if n != 41]:
			self.assertFalse(self.devices[f"switch.{address}"]["normally_closed"], address)
		wiring = self.devices["switch.44"]["wiring"]
		self.assertEqual(("CJ4-1", "CJ4-7"), (wiring["drive_connection"], wiring["return_connection"]))
		cabinet = {5: ("RED/ORN", "CJ3-15", "GRY/ORN", "CJ3-6"), 6: ("RED/ORN", "CJ3-15", "YEL", "CJ3-5"), 7: ("RED/ORN", "CJ3-15", "BLU/ORN", "CJ3-4"),
			9: ("RED/GRN", "CJ3-14", "RED/WHT", "CJ3-10"), 10: ("RED/GRN", "CJ3-14", "BRN/WHT", "CJ3-9"), 11: ("RED/GRN", "CJ3-14", "BLU", "CJ3-8"),
			14: ("RED/GRN", "CJ3-14", "YEL", "CJ3-5"), 15: ("RED/GRN", "CJ3-14", "BLU/ORN", "CJ3-4")}
		for address, expected in cabinet.items():
			wiring = self.devices[f"switch.{address}"]["wiring"]
			self.assertEqual(expected, tuple(wiring[k] for k in ("drive_wire", "drive_connection", "return_wire", "return_connection")), address)

	def test_coils_follow_the_rom_coil_test(self) -> None:
		actual = {int(a["value"]): d["binding"]["device"] for i, d in self.devices.items() if i.startswith("solenoid.") for a in d["aliases"] if a["namespace"] == "manual.self-test"}
		self.assertEqual(EXPECTED_COILS, actual)
		self.assertEqual("07", self.alias("solenoid.1", "manual.coil-number"))
		self.assertEqual("12", self.alias("solenoid.18", "manual.coil-number"))
		self.assertEqual(("Q19", "CJ9-2"), tuple(self.devices["solenoid.9"]["wiring"][k] for k in ("driver_transistor", "drive_connection")))
		self.assertEqual(("control_signal", "relay"), (self.devices["solenoid.17"]["kind"], self.devices["solenoid.19"]["kind"]))

	def test_lamps_follow_the_rom_lamp_test(self) -> None:
		self.assertEqual(90, len({row[0] for row in curator.LAMPS.values()}))
		for printed, public in EXPECTED_LAMPS.items():
			self.assertEqual("%02d" % printed, self.alias(f"lamp.{public}", "manual.self-test"), printed)
		for row in curator.LAMPS.values():
			# The two half-waves of one SCR share its pin, wire and transistor and lie 48 apart.
			same_pin = [n for n, other in curator.LAMPS.items() if other[2] == row[2]]
			self.assertEqual(2, len(same_pin), row[2])
			first, second = (curator.LAMPS[n] for n in same_pin)
			self.assertEqual((first[0] + 48, first[3], first[4]), (second[0], second[3], second[4]), same_pin)
		for public in (27, 75):
			self.assertEqual("CJ11-7", self.devices[f"lamp.{public}"]["wiring"]["drive_connection"])
		self.assertEqual(16, sum(d["kind"] == "flasher" for d in self.devices.values()))

	def test_gi_relays(self) -> None:
		self.assertEqual({"lamp.17", "lamp.33"}, {i for i, d in self.devices.items() if d["kind"] == "gi"})
		self.assertIn("RED LIGHTS with 17 and 65 at 1", self.devices["lamp.17"]["physical"]["notes"])
		self.assertIn("33 and 81 to 0", self.devices["lamp.33"]["physical"]["notes"])
		self.assertEqual({1: 0, 2: 1, 3: 0}, runtime_summary.RELAY_LIT_STATE)
		note = load(SUMMARY)["runtime"]["observations"]["runs"]["single-lamps-backward"]["note"]
		self.assertIn("2 RED LIGHTS are on with public 17 and 65 at 1; 3 WHITE LIGHTS are on with public 33 and 81 at 0", note)

	def test_relay_states_need_both_half_waves(self) -> None:
		def lamp_test(second: bool) -> dict:
			rows = [{"event": "lamp", "number": curator.LAMPS[n][0] + half, "state": 1 - state, "time_s": 0.0} for n, state in runtime_summary.RELAY_LIT_STATE.items() for half in (0, 48)]
			for number, lit in runtime_summary.RELAY_LIT_STATE.items():
				first = curator.LAMPS[number][0]
				start = float(number)
				for public in (first, first + 48)[:2 if second else 1]:
					rows += [{"event": "lamp", "number": public, "state": lit, "time_s": start}, {"event": "lamp", "number": public, "state": 1 - lit, "time_s": start + 0.6}]
			return {"events": sorted(rows, key=lambda row: row["time_s"])}

		shown = [{"number": n, "name": str(n), "start": float(n), "stop": n + 0.6} for n in runtime_summary.RELAY_LIT_STATE]
		with mock.patch.object(runtime_summary, "readings", return_value=shown):
			self.assertEqual({1, 2, 3}, set(runtime_summary.relay_states(lamp_test(True))))
			with self.assertRaises(SystemExit):
				runtime_summary.relay_states(lamp_test(False))
			both = lamp_test(True)
			both["events"].append({"event": "lamp", "number": 17, "state": 1, "time_s": 3.1})
			with self.assertRaises(SystemExit):
				runtime_summary.relay_states(both)

	def test_projected_and_photographed_devices_say_so(self) -> None:
		for device_id, status in {"switch.22": "observed", "solenoid.46": "observed", "solenoid.48": "observed", "solenoid.2": "candidate", "solenoid.9": "validated"}.items():
			self.assertEqual(status, self.devices[device_id]["spatial"]["status"], device_id)
		for printed in (62, 63, 64):
			device = self.devices[f"lamp.{curator.LAMPS[printed][0]}"]
			self.assertIn(curator.INSERT_PHOTO, device["spatial"]["placements"][0]["provenance"]["source_refs"])
		for printed in (39, 60, 83, 85):
			self.assertIn(curator.PANEL_PHOTO, self.devices[f"lamp.{curator.LAMPS[printed][0]}"]["provenance"]["source_refs"])
		self.assertIn("Europe", self.devices["switch.11"]["physical"]["notes"])

	def test_profile_uses_the_pinned_plugin_groups(self) -> None:
		groups = {g["id"]: g["transports"]["controller_plugin"] for g in load(ROOT / "controllers" / "pinmame" / "by6803.json")["groups"] if g["transports"]}
		self.assertEqual({"pinmame.input.switch": 5, "pinmame.output.solenoid": 1, "pinmame.output.lamp": 3}, {k: v["group_id"] for k, v in groups.items()})
		self.assertEqual({curator.PINMAME_REVISION}, {v["contract_revision"] for v in groups.values()})

	def test_mechanisms_and_relationships_use_defined_devices(self) -> None:
		for mechanism in self.definition["mechanisms"]:
			self.assertLessEqual(set(mechanism["actuators"]) | set(mechanism["sensors"]), set(self.devices), mechanism["id"])
		pairs = {(r["source"], r["destination"], r["kind"]) for r in self.definition["relationships"]}
		self.assertEqual({("solenoid.19", "solenoid.46", "relay_gated"), ("solenoid.19", "solenoid.48", "relay_gated")}, pairs)

	def test_every_device_is_placed_or_not_applicable(self) -> None:
		self.assertEqual(set(), {i for i, d in self.devices.items() if "spatial" not in d})
		counts = {"switch.20": 2, "switch.21": 2, "switch.31": 3, "switch.38": 2, "switch.45": 2, "lamp.46": 2, "lamp.17": 21, "lamp.33": 25}
		ids = []
		for device_id, device in self.devices.items():
			placements = device["spatial"].get("placements", [])
			ids += [p["id"] for p in placements]
			if placements:
				self.assertEqual(counts.get(device_id, 1), len(placements), device_id)
				if device["kind"] == "gi":
					# The table's bulbs are not a confirmed count, so no quantity is claimed.
					self.assertNotIn("quantity", device["physical"])
					validated = {int(p["id"].rpartition(".")[2]) for p in placements if p["provenance"]["status"] == "validated"}
					self.assertEqual(CONFIRMED_GI[device_id], validated)
				else:
					self.assertEqual(len(placements), device.get("physical", {}).get("quantity", 1), device_id)
		self.assertEqual(len(ids), len(set(ids)))
		# Hand-checked: the drain plug lies between the flipper pivots, close to the front.
		left, plug, right = (self.devices[f"solenoid.{n}"]["spatial"]["placements"][0] for n in (48, 9, 46))
		self.assertTrue(left["x"] < plug["x"] < right["x"])
		self.assertTrue(0.8 < plug["y"] < 0.9)

	def test_table_supplies_the_positions_it_models(self) -> None:
		drawing_only = {i for i, d in self.devices.items() for p in d["spatial"].get("placements", []) if curator.TABLE not in p["provenance"]["source_refs"]}
		self.assertEqual(DRAWING_ONLY | {"solenoid.12"}, drawing_only)
		# A drawn position alone validates nothing; these are confirmed on the photographs.
		validated = {p["id"] for i in drawing_only for p in self.devices[i]["spatial"]["placements"] if p["provenance"]["status"] == "validated"}
		self.assertEqual({f"placement.{i}" for i in ("solenoid.7.1", "solenoid.8.1", "switch.20.2", "switch.21.1", "switch.21.2")}, validated)
		xy = lambda i: [(p["x"], p["y"]) for p in self.devices[i]["spatial"]["placements"]]  # noqa: E731
		# The two hold bonus lanes, and the loop switch at the left instead of the drawn rear slot.
		self.assertEqual([(0.933501, 0.079451), (0.061781, 0.137243)], xy("switch.45"))
		self.assertEqual([(0.108366, 0.411757)], xy("switch.32"))
		self.assertEqual("observed", self.devices["switch.32"]["spatial"]["status"])
		# Back panel, left to right: lane A, popper, lane B, all at the rear edge.
		domes = [xy(f"lamp.{n}")[0] for n in (77, 45, 62)]
		self.assertEqual(sorted(domes), domes)
		self.assertEqual({0.0}, {y for _, y in domes})
		self.assertEqual([(0.62679, 0.004852)], xy("lamp.85"))

	def test_drawing_confirms_each_validated_placement(self) -> None:
		seed, table = load(curator.DRAWING_SEED), load(curator.TABLE_SEED)
		_, placer = curator.build_definition(seed, table, load(curator.REGISTER_SEED))
		placements = {p["id"]: (p["x"], p["y"]) for d in self.devices.values() for p in d["spatial"].get("placements", [])}
		validated = {p["id"] for d in self.devices.values() for p in d["spatial"].get("placements", []) if p["provenance"]["status"] == "validated"}
		checked = {c["placement"]: table["bindings"][c["placement"].removeprefix("placement.").rpartition(".")[0]][int(c["placement"].rpartition(".")[2]) - 1] for c in placer.checks}
		self.assertEqual(88, len(checked))
		# An insert or post light shows what is lit, not the socket, so agreement does not validate it.
		by_drawing = {i for i, entry in checked.items() if not curator.is_insert_light(entry)}
		self.assertEqual(35, len(by_drawing))
		self.assertEqual(validated, by_drawing | set(load(curator.REGISTER_SEED)["positions"]))
		self.assertEqual(95, len(validated))
		for check in placer.checks:
			self.assertLessEqual(check["offset"], 0.03, check["placement"])
			# The drawn mark is nearer to its own table object than to any other checked device of the same
			# group, so no two callouts can be exchanged unnoticed.
			group = check["placement"].split(".")[1]
			others = [i for i in checked if i.split(".")[1] == group]
			nearest = min(others, key=lambda i: math.dist(placements[i], check["drawn"]))
			self.assertEqual(check["placement"], nearest)

	def test_general_illumination_strings_follow_the_bulb_names(self) -> None:
		bindings = load(curator.TABLE_SEED)["bindings"]
		red, white = bindings["lamp.17"], bindings["lamp.33"]
		self.assertTrue(all(name.endswith("r") for name in red))
		self.assertFalse([name for name in white if name[-1] in "rx"])
		self.assertEqual(46, len({*red, *white}))

	def test_photographs_confirm_their_placements(self) -> None:
		register = load(curator.REGISTER_SEED)
		_, placer = curator.build_definition(load(curator.DRAWING_SEED), load(curator.TABLE_SEED), register)
		self.assertEqual(60, len(placer.measured["positions"]))
		for name, item in placer.measured["positions"].items():
			self.assertTrue(item["enclosed"], name)
			self.assertEqual(["read", "object"], ["read" if "read" in c else "object" for c in register["positions"][name]["checks"]])
			self.assertLessEqual(max(c["offset"] for c in item["checks"]), 0.025, name)
		self.assertEqual({"underside-58706", "underside-86514"}, {p for item in register["positions"].values() for p in [item["page"], *(c["page"] for c in item["checks"] if "page" in c)]})
		# A moved read, a dropped position and a confirmed device that vanished are all refused.
		moved = copy.deepcopy(register)
		moved["pages"]["underside-58706"]["reads"]["lamp.17.16"]["pixel"][0] += 200
		dropped = copy.deepcopy(register)
		dropped["positions"]["placement.lamp.17.99"] = dropped["positions"].pop("placement.lamp.17.16")
		for changed in (moved, dropped):
			with self.assertRaises(ValueError):
				curator.build_definition(load(curator.DRAWING_SEED), load(curator.TABLE_SEED), changed)

	def test_right_hand_bulb_pairs_follow_the_wires(self) -> None:
		table = load(curator.TABLE_SEED)
		at = lambda name: (table["objects"][name]["x"], table["objects"][name]["y"])  # noqa: E731
		placements = {p["id"]: (p["x"], p["y"]) for d in self.devices.values() for p in d["spatial"].get("placements", [])}
		for red, white in ((16, 20), (17, 21), (18, 22), (19, 23), (20, 24)):
			red_xy, white_xy = placements[f"placement.lamp.17.{red}"], placements[f"placement.lamp.33.{white}"]
			self.assertLess(white_xy[1], red_xy[1])
			self.assertEqual(at(table["bindings"]["lamp.33"][white - 1]), red_xy)
			self.assertEqual(at(table["bindings"]["lamp.17"][red - 1]), white_xy)
		self.assertLess(placements["placement.lamp.17.1"][1], placements["placement.lamp.33.5"][1])

	def test_unsettled_photograph_findings_stay_observed(self) -> None:
		for device_id, xy in {"solenoid.12": (0.946, 0.831), "lamp.60": (0.111881, 0.410708)}.items():
			placement = self.devices[device_id]["spatial"]["placements"][0]
			self.assertEqual("observed", placement["provenance"]["status"], device_id)
			self.assertEqual(xy, (placement["x"], placement["y"]), device_id)
			self.assertIn(curator.UNDERSIDES, placement["provenance"]["source_refs"])
		self.assertIn("bumper caps stay lit", self.devices["lamp.33"]["physical"]["notes"])

	def test_report_lists_a_device_without_a_position(self) -> None:
		seed, table = load(curator.DRAWING_SEED), load(curator.TABLE_SEED)
		del table["bindings"]["lamp.85"]
		definition, placer = curator.build_definition(seed, table, load(curator.REGISTER_SEED))
		report = curator.build_report(definition, b"", seed, table, placer)
		self.assertEqual(["lamp.85"], report["unvalidated_devices"]["no position"])
		self.assertNotIn("lamp.85", [i for item in report["projection_disclosures"] for i in item["devices"]])
		self.assertNotIn("Every device has a position", report["promotion_decision"])
		self.assertIn(b"- No position: `lamp.85`", curator.render_report_md(report))
		self.assertNotIn("spatial", next(d for d in definition["outputs"] if d["id"] == "lamp.85"))

	def test_drawing_check_refuses_a_disagreement(self) -> None:
		seed, table = load(curator.DRAWING_SEED), load(curator.TABLE_SEED)
		table["objects"]["Light.l20"]["x"] += 0.05
		with self.assertRaisesRegex(ValueError, "lamp.20: the drawing puts placement 1"):
			curator.build_definition(seed, table, load(curator.REGISTER_SEED))

	def test_the_three_drawings_agree_on_shared_parts(self) -> None:
		residuals = curator.control_residuals(load(curator.DRAWING_SEED))
		self.assertEqual(7, len(residuals))
		for name, (x, y) in residuals.items():
			self.assertLess(x, 0.006, name)
			self.assertLess(y, 0.003, name)

	def test_normalization_maps_the_frame_to_the_unit_square(self) -> None:
		for page in load(curator.DRAWING_SEED)["pages"].values():
			for corner, expected in (("top_left", (0, 0)), ("top_right", (1, 0)), ("bottom_left", (0, 1)), ("bottom_right", (1, 1))):
				for got, want in zip(curator.normalize(page["frame"], *page["frame"][corner]), expected):
					self.assertAlmostEqual(want, got, places=9)

	def test_sources_and_excerpts(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		script = sources[curator.SCRIPT]
		self.assertTrue(script["known_working"])
		self.assertIn("/blob/15d112648a1b94b9f59eb8b3c335d57283653c50/Atlantis%20%28Bally%201989%29", script["uri"])
		self.assertEqual(file_sha256(SUMMARY), sources[curator.RUNTIME]["sha256"])
		for source in sources.values():
			for excerpt in source.get("excerpts", []):
				self.assertEqual(file_sha256(ROOT / excerpt["path"]), excerpt["sha256"], excerpt["path"])

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
	def test_retained_manual_matches_its_source_record(self) -> None:
		base = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine" / curator.MACHINE_ID / "ipdb"
		self.assertEqual(curator.MANUAL_SHA256, file_sha256(base / curator.MANUAL_FILE))
		self.assertEqual(curator.IPDB_SHA256, file_sha256(base / "machine-106.html"))
		try:
			import pymupdf
		except ImportError:
			self.skipTest("PyMuPDF is not installed")
		with pymupdf.open(base / curator.MANUAL_FILE) as document:
			for name, page in load(curator.DRAWING_SEED)["pages"].items():
				image = pymupdf.Pixmap(document, document[page["pdf_page"] - 1].get_images()[0][0])
				self.assertEqual(page["image_size"], [image.width, image.height], name)
				self.assertIn(page["image_sha256"], image_digests(image), name)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional table evidence root not configured")
	def test_table_seed_and_excerpt_match_the_retained_table(self) -> None:
		base = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally" / "atlantis-1989"
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "atlantis_spatial_seed.py"), "--base", str(base), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
		self.assertEqual(curator.SCAN_SHA256, file_sha256(base / "library" / curator.SCAN_FILE))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional photograph evidence root not configured")
	def test_retained_photographs_match_their_source_records(self) -> None:
		base = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "atlantis-1989" / "ipdb-images"
		for name, digest in curator.PHOTO_SHA256.items():
			self.assertEqual(digest, file_sha256(base / name), name)
		photos = base.parent / "photos"
		register = load(curator.REGISTER_SEED)
		self.assertEqual(curator.PHOTOS_MANIFEST_SHA256, check_manifest(photos, "atlantis"))
		self.assertEqual(curator.PHOTOS_MANIFEST_SHA256, register["photos_manifest_sha256"])
		self.assertEqual(curator.PHOTOS_INDEX_SHA256, file_sha256(photos / "index.json"))
		self.assertEqual(register["reads_manifest_sha256"], check_manifest(base.parent / "placement-reads", "atlantis"))
		for name, page in register["pages"].items():
			if name != "scan":
				self.assertEqual(page["image"]["sha256"], file_sha256(photos / page["image"]["file"]), name)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
	def test_runtime_summary_matches_the_retained_runs(self) -> None:
		runs = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "atlantis-1989" / "harness"
		self.assertEqual(load(SUMMARY)["source"]["sha256"], check_manifest(runs, "atlantis"))
		self.assertEqual(runtime_summary.render(runtime_summary.build(runs)).encode("utf-8"), SUMMARY.read_bytes())


def image_digests(image) -> set[str]:
	"""Digest of the scan's greyscale pixels, as stored and inverted: some pages store ink as white."""
	samples = bytes(image.samples)
	return {hashlib.sha256(samples).hexdigest(), hashlib.sha256(bytes(255 - value for value in samples)).hexdigest()}


if __name__ == "__main__":
	unittest.main()

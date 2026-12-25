"""Focused tests for the Williams Fire! (1987) machine definition and curator."""

from __future__ import annotations

import hashlib
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "tools") not in sys.path:
	sys.path.insert(0, str(ROOT / "tools"))

import curate_fire  # noqa: E402
import fire_spatial  # noqa: E402
from pinmame_game_defs.conflicts import unresolved_conflicts  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402


def _sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


class FireDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curate_fire.DEFINITION_PATH)
		cls.seed = load_json(curate_fire.SEED_PATH)
		cls.catalog = load_json(ROOT / "catalog/pinmame.json")
		cls.spatial_report = load_json(curate_fire.SPATIAL_REPORT_PATH)

	def test_curator_check_and_seed_determinism(self) -> None:
		curate_fire.check(ROOT)
		self.assertEqual(canonical_bytes(self.definition), canonical_bytes(self.seed))
		self.assertFalse(curate_fire.AUTHOR_READY_PATH.exists())

	def test_schema_validation_passes(self) -> None:
		errors = validate_machine(self.definition, ROOT)
		self.assertEqual(errors, [])

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(machine["id"], "williams.fire.1987")
		self.assertEqual(machine["name"], "Fire!")
		self.assertEqual(machine["manufacturer"], "Williams")
		self.assertEqual(machine["year"], 1987)
		self.assertEqual(machine["model_number"], "556")
		self.assertEqual(machine["ipdb_id"], 859)
		self.assertEqual(machine["opdb_id"], "G41Lo-MJp3y")
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"fire_l3", "fire_l2"})
		self.assertEqual(drivers["fire_l2"]["clone_of"], "fire_l3")
		self.assertEqual(drivers["fire_l3"]["physical_compatibility"], "identical")
		self.assertEqual(drivers["fire_l2"]["physical_compatibility"], "identical")

	def test_full_address_enumeration(self) -> None:
		switches = {
			d["binding"]["device"]: d
			for d in self.definition["inputs"]
			if d["binding"]["group"] == "pinmame.input.switch"
		}
		dips = {
			d["binding"]["device"]: d
			for d in self.definition["inputs"]
			if d["binding"]["group"] == "pinmame.input.dip"
		}
		solenoids = {
			d["binding"]["device"]: d
			for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.solenoid"
		}
		lamps = {
			d["binding"]["device"]: d
			for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.lamp"
		}
		self.assertEqual(set(switches), set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)))
		self.assertEqual(set(dips), {0})
		self.assertEqual(set(solenoids), set(range(1, 51)))
		self.assertEqual(set(lamps), set(range(1, 65)))
		self.assertEqual(len(self.definition["displays"]), 4)

	def test_key_semantics_and_fail_closed_gate(self) -> None:
		solenoids = {
			d["binding"]["device"]: d
			for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.solenoid"
		}
		lamps = {
			d["binding"]["device"]: d
			for d in self.definition["outputs"]
			if d["binding"]["group"] == "pinmame.output.lamp"
		}
		# Sol 14 is physically backbox (4 lamps) despite VPX script proxy
		self.assertEqual(solenoids[14]["kind"], "flasher")
		self.assertEqual(solenoids[14]["physical"]["quantity"], 4)
		self.assertEqual(solenoids[14]["spatial"]["status"], "not_applicable")
		# Sol 12 is under-playfield relay (internal_nonvisual)
		self.assertEqual(solenoids[12]["spatial"]["reason"], "internal_nonvisual")
		# Sol 16 drives the 12 VPX window lights (no unprinted physical quantity asserted)
		self.assertNotIn("quantity", solenoids[16]["physical"])
		self.assertEqual(len(solenoids[16]["spatial"]["placements"]), 12)
		# Lamp 51 is used (Lamps list + ROM override matrix table)
		self.assertEqual(lamps[51]["availability"], "used")
		# Lamp 60 is not fitted: matrix table, ROM and two building boards against the Lamps list
		self.assertEqual(lamps[60]["availability"], "unused")
		self.assertEqual(lamps[60]["spatial"]["reason"], "unused")
		self.assertIn(fire_spatial.PHOTO_SOURCE, lamps[60]["spatial"]["provenance"]["source_refs"])
		self.assertEqual(unresolved_conflicts(self.definition), [])
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["spatial_placement"])

	def test_measured_positions(self) -> None:
		devices = {d["id"]: d for d in self.definition["inputs"] + self.definition["outputs"]}
		places = {p["id"]: p for d in devices.values() for p in (d.get("spatial") or {}).get("placements", [])}
		self.assertEqual({name for name, p in places.items() if p["provenance"]["status"] != "validated"}, set(fire_spatial.OPEN))
		self.assertTrue(all(d.get("spatial") for d in devices.values()))
		counts = {
			"lamp.matrix-9": (1, 1), "lamp.matrix-29": (2, 2), "lamp.matrix-30": (2, 2),
			"device.left-rescue-and-3-bank-flashers": (4, 4), "device.right-rescue-and-3-bank-flashers": (4, 4),
			"device.center-ramp-flashers": (2, 2), "device.window-and-fire-flashers": (4, 4),
			"device.lower-left-3-bank-and-left-backbox-flashers": (3, 1), "device.lower-right-3-bank-and-right-backbox-flashers": (3, 1),
			"device.playfield-g-i-relay": (None, 29),
		}
		for name, (quantity, placed) in counts.items():
			self.assertEqual((devices[name]["physical"].get("quantity"), len(devices[name]["spatial"]["placements"])), (quantity, placed), name)
		for name in ("54", "55", "56"):
			self.assertEqual(devices[f"switch.matrix-{name}"]["spatial"]["status"], "validated")
		self.assertLess(places["switch.matrix-54.sensor"]["x"], places["switch.matrix-56.sensor"]["x"])
		self.assertLess(places["switch.matrix-55.sensor"]["y"], places["switch.matrix-54.sensor"]["y"])
		stability = self.spatial_report["photo_measurement"]["stability"]
		self.assertEqual(max(item["worst"] for item in stability.values()), 0.039)
		self.assertEqual(max(item["mixed"] for item in stability.values()), 0.014)
		self.assertEqual(self.spatial_report["callout_check"]["not_validated"], {})

	def test_a_position_off_its_measured_place_is_refused(self) -> None:
		for identifier in ("lamp.matrix-9.emitter", "device.playfield-g-i-relay.emitter.2", "switch.matrix-56.sensor"):
			definition = load_json(curate_fire.DEFINITION_PATH)
			for device in definition["inputs"] + definition["outputs"]:
				for item in (device.get("spatial") or {}).get("placements", []):
					if item["id"] == identifier:
						item["x"] += 0.03
			with self.assertRaisesRegex(RuntimeError, "is published"):
				fire_spatial.apply(definition)

	def test_catalog_reconciliation(self) -> None:
		machines = {m["id"]: m for m in self.catalog["machines"]}
		entry = machines["williams.fire.1987"]
		self.assertEqual(entry["coverage_status"], "partial")
		self.assertEqual(entry["completion_score"], 94)
		self.assertEqual(entry["driver_count"], 2)
		self.assertEqual(entry["root_drivers"], ["fire_l3"])
		self.assertEqual(entry["definition_sha256"], _sha256(curate_fire.DEFINITION_PATH))

	def test_no_sibling_contamination(self) -> None:
		other_s11_drivers = {
			d["id"]
			for d in self.catalog["drivers"]
			if d["id"] not in {"fire_l3", "fire_l2"} and d.get("manufacturer") == "Williams" and d["id"].startswith(("spstn_", "f14_", "cycln_", "pinbt_", "whirl_"))
		}
		forbidden = other_s11_drivers | {"space-station", "Space Station", "f-14-tomcat"}
		for path in (
			curate_fire.DEFINITION_PATH,
			ROOT / curate_fire.KNOWLEDGE_PATH,
			curate_fire.SPATIAL_REPORT_PATH,
			curate_fire.SPATIAL_REPORT_MARKDOWN_PATH,
		):
			text = path.read_text(encoding="utf-8")
			for token in forbidden:
				self.assertNotIn(token, text, f"Forbidden sibling token {token!r} found in {path}")

	def test_mechanisms_and_projections(self) -> None:
		import build_fire_runtime_evidence

		mechs = {m["id"]: m for m in self.definition["mechanisms"]}
		self.assertIn("mechanism.center-ladder-ramp", mechs)
		self.assertEqual(mechs["mechanism.center-ladder-ramp"]["actuators"], ["device.center-ramp-motor-relay"])
		self.assertIn("switch.matrix-59", mechs["mechanism.center-ladder-ramp"]["sensors"])
		self.assertIn("switch.matrix-63", mechs["mechanism.center-ladder-ramp"]["sensors"])
		self.assertIn("mechanism.fireplug", mechs)
		self.assertIn("mechanism.slingshots", mechs)
		self.assertEqual(len(self.spatial_report["projections"]), 11)
		expected_runtime = build_fire_runtime_evidence.build_payload(ROOT)
		actual_runtime = load_json(curate_fire.RUNTIME_EVIDENCE_PATH)
		self.assertEqual(canonical_bytes(actual_runtime), canonical_bytes(expected_runtime))

	def test_external_evidence_when_configured(self) -> None:
		vpx_root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		manuals_root = os.environ.get("PINMAME_MANUALS_ROOT")
		if not vpx_root and not manuals_root:
			self.skipTest("Optional external evidence roots not configured")
		if vpx_root:
			root = Path(vpx_root)
			table_path = root / curate_fire.TABLE_RELATIVE_PATH
			self.assertTrue(table_path.is_file(), f"Missing retained VPX table: {table_path}")
			self.assertEqual(_sha256(table_path), curate_fire.TABLE_SHA256)
			curate_fire.verify_extraction_manifest(root)
			# Recompute sample switch and lamp coordinates directly from gameitems
			gdir = root / curate_fire.EXTRACTION_RELATIVE_PATH / "gameitems"
			for sw, (obj_label, (ex_x, ex_y)) in curate_fire.SWITCH_OBJECTS.items():
				obj_name = obj_label.split()[1]
				matches = list(gdir.glob(f"*.{obj_name}.json"))
				self.assertEqual(len(matches), 1, f"Expected 1 gameitem for {obj_label} (sw {sw})")
				data = load_json(matches[0])
				_, body = next(iter(data.items()))
				if "center" in body and isinstance(body["center"], dict):
					cx, cy = body["center"]["x"], body["center"]["y"]
				elif "pos" in body and isinstance(body["pos"], dict):
					cx, cy = body["pos"]["x"], body["pos"]["y"]
				elif "position" in body and isinstance(body["position"], dict):
					cx, cy = body["position"]["x"], body["position"]["y"]
				else:
					pts = body["drag_points"]
					cx = sum(p["x"] for p in pts) / len(pts)
					cy = sum(p["y"] for p in pts) / len(pts)
				self.assertAlmostEqual(cx, ex_x, places=1, msg=f"sw {sw} x mismatch")
				self.assertAlmostEqual(cy, ex_y, places=1, msg=f"sw {sw} y mismatch")
		if manuals_root:
			manual_path = Path(manuals_root) / "by-machine/williams.fire.1987/Williams_1987_Fire_Instruction_Manual.pdf"
			self.assertTrue(manual_path.is_file(), f"Missing retained Fire! manual: {manual_path}")
			self.assertEqual(_sha256(manual_path), curate_fire.MANUAL_SHA256)
		review_root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if vpx_root and review_root:
			fire_spatial.verify_external(Path(vpx_root), Path(review_root))


if __name__ == "__main__":
	unittest.main()

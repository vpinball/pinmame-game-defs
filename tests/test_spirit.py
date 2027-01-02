from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import curate_spirit  # noqa: E402
import spirit_runtime_evidence  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.workspace import resolve_working_root  # noqa: E402

SWITCH, DIP = "pinmame.input.switch", "pinmame.input.dip"
SOLENOID, LAMP = "pinmame.output.solenoid", "pinmame.output.lamp"
TABLE = "gottlieb/spirit-1982/Spirit (Gottlieb 1982)_DOZER_1.4/gameitems"
UNUSED_SWITCHES = {4, 14, 24, 35, 36, 45, 46, 52, 53, 54, 55, 56, 65, 66, 67, *range(70, 78)}
EXCERPTS = ROOT / "evidence/excerpts/gottlieb.spirit.1982"
TRACE = "spirit-1982/rom-trace-2027-01-02/trace-output.json"


def table_anchor(items: Path, name: str, anchor: str) -> tuple[float, float]:
	path = next(p for p in items.glob("*.json") if p.name.split(".")[1] == name)
	(item,) = load_json(path).values()
	if anchor == "center":
		point = item.get("center") or item.get("position") or item["vCenter"]
		return point["x"], point["y"]
	points = item["drag_points"]
	if anchor == "kick":
		index = next(i for i, point in enumerate(points) if point.get("is_slingshot"))
		points = [points[index], points[(index + 1) % len(points)]]
	return sum(p["x"] for p in points) / len(points), sum(p["y"] for p in points) / len(points)


class SpiritDefinitionTest(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curate_spirit.PARTIAL)
		cls.audit = load_json(curate_spirit.AUDIT)
		cls.runtime = load_json(spirit_runtime_evidence.OUTPUT)
		cls.devices = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}

	def id_of(self, group: str, number: int) -> str:
		return self.devices[(group, number)]["id"]

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(machine["id"], machine["manufacturer"], machine["name"], machine["year"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"]),
			("gottlieb.spirit.1982", "Gottlieb", "Spirit", 1982, "673", 2292, "Grl9W-MLvOj"),
		)
		self.assertEqual(self.definition["controller"], {"hardware_generation": "0x200000000", "inversion_applied_by_emulator": True, "platform": "pinmame.gts80"})
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(set(drivers), {"spirit", "spirit0", "spirit3"})
		for driver, prom in (("spirit", "673-2"), ("spirit0", "673 (CRC c54c717a)"), ("spirit3", "673-3")):
			self.assertEqual(drivers[driver]["physical_compatibility"], "identical")
			self.assertIn(prom, drivers[driver]["variant_notes"])

	def test_complete_address_inventory_and_displays(self) -> None:
		for group, expected in curate_spirit.EXPECTED.items():
			self.assertEqual({n for g, n in self.devices if g == group}, expected, group)
		self.assertEqual(
			[(d["controller_index"], d["segment_start"], d["width"]) for d in self.definition["displays"]],
			[(0, 2, 7), (1, 9, 7), (2, 22, 7), (3, 29, 7), (4, 40, 1), (5, 41, 1), (6, 42, 1), (7, 43, 1), (8, 50, 6)],
		)
		self.assertEqual(self.definition["displays"][8]["physical_location"], "playfield")
		self.assertNotIn("spatial", self.definition["displays"][8])

	def test_semantic_mappings(self) -> None:
		for group, number, expected in (
			(SWITCH, 12, "switch.top-center-hole"), (SWITCH, 34, "switch.outhole"), (SWITCH, 44, "switch.trough-full"),
			(SWITCH, 64, "switch.lane-change"), (SOLENOID, 1, "coil.left-bank-reset"), (SOLENOID, 2, "coil.left-captive-hole-kicker"),
			(SOLENOID, 5, "coil.upper-bank-reset"), (SOLENOID, 6, "coil.top-center-hole-kicker"), (SOLENOID, 9, "coil.outhole-kicker"),
			(LAMP, 12, "coil.ball-release"), (LAMP, 13, "coil.stargate-ramp"), (LAMP, 14, "coil.upper-left-captive-hole-kicker"),
			(LAMP, 15, "coil.right-captive-hole-kicker"), (LAMP, 22, "lamp.capture-right"), (LAMP, 23, "lamp.capture-upper-left"),
			(LAMP, 24, "lamp.capture-left"), (LAMP, 18, "lamp.ball-a"), (LAMP, 19, "lamp.ball-b"),
		):
			self.assertEqual(self.id_of(group, number), expected)
		self.assertEqual([self.devices[(LAMP, n)]["label"][-2] for n in range(38, 44)], list("SPIRIT"))
		inverted = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "inverted" and r["source"].startswith("lamp.")}
		self.assertEqual(inverted, {(self.id_of(LAMP, n), self.id_of(LAMP, n + 4)) for n in range(44, 48)})

	def test_multiball_and_tilt_causality(self) -> None:
		mechanisms = {m["id"]: m["behavior"] for m in self.definition["mechanisms"]}
		release = mechanisms["mech.captive-holes"]
		self.assertLess(release.index("solenoid 2 frees 30"), release.index("lamp driver 15 frees 31"))
		self.assertLess(release.index("lamp driver 15 frees 31"), release.index("lamp driver 14 frees 02"))
		self.assertIn("During multiball the hole ejects at once, pays nothing", mechanisms["mech.top-center-hole"])
		# Game On needs Q on and T off; two separate edges would each claim to decide it alone.
		self.assertNotIn("virtual.game-on", {r["destination"] for r in self.definition["relationships"]})
		self.assertIn("lamp driver 1 is off", self.devices[(SOLENOID, 10)]["physical"]["notes"])
		self.assertLessEqual({"mech.pop-bumper", "mech.slingshots"}, set(mechanisms))

	def test_unproven_facts_stay_open(self) -> None:
		coverage = self.definition["coverage"]
		self.assertEqual(coverage["status"], "partial")
		self.assertEqual(coverage["missing"], ["output_semantics", "spatial_placement"])
		self.assertFalse(curate_spirit.READY.exists())
		unknown = {group: {n for (g, n), d in self.devices.items() if g == group and d["availability"] == "unknown"} for group in (SWITCH, DIP, SOLENOID, LAMP)}
		self.assertEqual(unknown, {SWITCH: set(), DIP: set(), SOLENOID: {3, 4, 7}, LAMP: {2, 6, 7, 8, 47, 48, 51}})
		for device in self.devices.values():
			if device["availability"] == "unknown":
				lockout = device["binding"] == {"group": LAMP, "device": 2}
				self.assertEqual(device["provenance"]["status"], "candidate" if lockout else "unknown")
				self.assertNotIn("spatial", device)
				self.assertNotIn("wiring", device)

	def test_switches_follow_the_chart(self) -> None:
		text = (EXCERPTS / "switch-chart.md").read_text(encoding="utf-8")
		chart = {int(number): name for number, name in re.findall(r"\| (\d\d) `([^`]+)`", text)}
		self.assertEqual(set(chart), {10 * s + r for s in range(8) for r in range(8)})
		self.assertEqual({n for n, name in chart.items() if name == "NOT USED"}, UNUSED_SWITCHES)
		for number, name in chart.items():
			device = self.devices[(SWITCH, number)]
			if number in UNUSED_SWITCHES:
				self.assertEqual((device["availability"], device["kind"], device["spatial"]["reason"]), ("unused", "virtual", "virtual"), number)
				self.assertNotIn("normally_closed", device)
			else:
				self.assertEqual(device["availability"], "used", number)
				self.assertIn(f'"{name}"', device["physical"]["notes"])
				self.assertFalse(device["normally_closed"], number)
			self.assertEqual(device["provenance"]["status"], "validated", number)
		self.assertEqual([self.devices[(SWITCH, n)]["id"] for n in (1, 11, 21, 5, 15, 25)], ["switch.left-bank-target-1", "switch.left-bank-target-2", "switch.left-bank-target-3", "switch.upper-bank-target-1", "switch.upper-bank-target-2", "switch.upper-bank-target-3"])
		self.assertEqual([self.devices[(SWITCH, n)]["physical"]["quantity"] for n in (43, 57)], [5, 3])
		slam = self.devices[(SWITCH, -1)]
		self.assertEqual((slam["normally_closed"], slam["initial_active"]), (True, False))

	def test_option_switches(self) -> None:
		unused = {n for (group, n), d in self.devices.items() if group == DIP and d["availability"] == "unused"}
		self.assertLessEqual({6, 7, 8, 31, 32, 33, 34, 38, 39, 40}, unused)
		self.assertFalse(unused & (set(range(1, 6)) | set(range(9, 31)) | {35, 36, 37}))
		for side, numbers in (("Left", range(1, 6)), ("Right", range(9, 14)), ("Center", range(17, 22))):
			for number in numbers:
				self.assertIn(f"{side} Coin Chute Price", self.devices[(DIP, number)]["label"])

	def test_lightbox_lamps(self) -> None:
		for number, label, connection, wire, transistor in ((3, "Shoot Again", "A3J2-1", "588", "Q4"), (10, "High Game to Date", "A3J2-7", "577", "Q11"), (11, "Game Over", "A3J2-8", "566", "Q12"), (9, "", "A3J2-9", "555", "Q10")):
			device = self.devices[(LAMP, number)]
			self.assertEqual((device["wiring"]["drive_connection"], device["wiring"]["drive_wire"], device["wiring"]["driver_transistor"]), (connection, wire, transistor))
			self.assertEqual(device["availability"], "used")
			self.assertIn(label, device["label"])
			self.assertIn(f"| {connection.removeprefix('A3J2-')} | {wire} |", (EXCERPTS / "lightbox-schematic.md").read_text(encoding="utf-8"))

	def test_positions_match_the_coordinate_excerpt(self) -> None:
		rows: dict[str, tuple[float, float]] = {}
		text = (ROOT / "evidence/excerpts/gottlieb.spirit.1982/spatial-mapping.txt").read_text(encoding="utf-8")
		for line in text.splitlines():
			cells = line.split(" | ")
			if len(cells) == 8 and cells[0] != "address":
				raw = (float(cells[3]) / 1116, float(cells[4]) / 2186)
				rows[cells[1].split(".")[1].lower()] = (float(cells[5]), float(cells[6]))
				self.assertAlmostEqual(raw[0], float(cells[5]), places=5)
				self.assertAlmostEqual(raw[1], float(cells[6]), places=5)
		seen: set[str] = set()
		for device in self.devices.values():
			placements = (device.get("spatial") or {}).get("placements", [])
			quantity = device["physical"].get("quantity")
			if quantity is not None and placements:
				# Lamp 3 drives a second bulb in the lightbox.
				self.assertEqual(len(placements), quantity - (device["id"] == self.id_of(LAMP, 3)), device["id"])
			for placement in placements:
				self.assertNotIn(placement["id"], seen)
				seen.add(placement["id"])
				self.assertEqual(placement["provenance"]["status"], "observed")
				self.assertEqual((placement["x"], placement["y"]), rows[placement["id"].rsplit(".", 1)[1]], placement["id"])
		self.assertEqual(self.audit["located_observations"], len(seen))
		self.assertEqual(self.audit["validated_placements"], 0)
		self.assertEqual(set(self.audit["missing_spatial_ids"]), {"switch.trough-full", "switch.lane-change", "display.bonus"})
		self.assertEqual(len(self.devices[(SWITCH, 43)]["spatial"]["placements"]), 5)

	def test_runtime_evidence_is_linked(self) -> None:
		source = next(s for s in self.definition["sources"] if s["id"] == "runtime.spirit")
		self.assertEqual(source["sha256"], curate_spirit.digest(spirit_runtime_evidence.OUTPUT))
		runs = self.runtime["runtime"]["raw_runs"]
		self.assertEqual(len(runs), 30)
		excerpt = spirit_runtime_evidence.EXCERPT.read_text(encoding="utf-8")
		for run in runs:
			self.assertEqual(curate_spirit.digest(ROOT / run["scenario_path"]), run["scenario_sha256"])
			self.assertIn(run["sha256"], excerpt)

	def test_curator_detects_drift_and_passes_on_the_committed_tree(self) -> None:
		environment = {k: v for k, v in os.environ.items() if not k.startswith("PINMAME_")}
		environment.update(PYTHONPATH=str(ROOT / "src"), PYTHONDONTWRITEBYTECODE="1")
		result = subprocess.run([sys.executable, "-B", str(TOOLS / "curate_spirit.py"), "--check"], cwd=ROOT, env=environment, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
		changed = load_json(curate_spirit.SEED)
		changed["sources"][0]["excerpts"][0]["sha256"] = "f" * 64
		with self.assertRaisesRegex(ValueError, "Missing or changed excerpt"):
			curate_spirit.verify_excerpts(changed)
		self.assertEqual(canonical_bytes(curate_spirit.build()), curate_spirit.PARTIAL.read_bytes())

	def test_catalog_entry(self) -> None:
		machines = {m["id"]: m for m in load_json(ROOT / "catalog/pinmame.json")["machines"]}
		self.assertNotIn("stub.pinmame.spirit", machines)
		entry = machines["gottlieb.spirit.1982"]
		self.assertEqual((entry["coverage_status"], entry["completion_score"], entry["definition"]), ("partial", 88, "machines/partial/gottlieb/spirit-1982.json"))

	def test_coordinate_excerpt_matches_the_retained_table(self) -> None:
		root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT is not configured")
		text = (ROOT / "evidence/excerpts/gottlieb.spirit.1982/spatial-mapping.txt").read_text(encoding="utf-8")
		rows = [line.split(" | ") for line in text.splitlines() if line.count(" | ") == 7]
		checked = 0
		for _, item, anchor, raw_x, raw_y, *_rest in rows:
			if anchor not in ("center", "centroid", "kick"):
				continue
			x, y = table_anchor(Path(root) / TABLE, item.split(".")[1], anchor)
			self.assertAlmostEqual(x, float(raw_x), places=2, msg=item)
			self.assertAlmostEqual(y, float(raw_y), places=2, msg=item)
			checked += 1
		self.assertEqual(checked, 81)

	def test_rom_trace_supports_the_inputs(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT is not configured")
		trace = load_json(Path(root) / TRACE)["main"]
		idle = {int(number) for number, entry in trace["switch_entries"].items() if entry == "77"}
		self.assertEqual(idle, {n for n in UNUSED_SWITCHES if n < 70 and n % 10 < 7} | {34, 44})
		self.assertEqual(trace["maximum_credits_2ED1"], "08 10 15 25")
		self.assertEqual(len(trace["coin_pricing_2ED5"].split()), 32)

	def test_retained_sources_when_configured(self) -> None:
		if not os.environ.get("PINMAME_VPX_SOURCES_ROOT") and not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("Optional external evidence roots not configured")
		curate_spirit.verify_external(self.audit)
		document, excerpt = spirit_runtime_evidence.derive(resolve_working_root(ROOT) / "runtime-evidence")
		self.assertEqual(canonical_bytes(document), spirit_runtime_evidence.OUTPUT.read_bytes())
		self.assertEqual(excerpt.encode("utf-8"), spirit_runtime_evidence.EXCERPT.read_bytes())


if __name__ == "__main__":
	unittest.main()

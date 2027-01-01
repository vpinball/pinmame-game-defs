from __future__ import annotations

import copy
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import curate_bone_busters_inc as curator  # noqa: E402
import gts80b_runtime_summary as summary  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

SWITCH, DIP = "pinmame.input.switch", "pinmame.input.dip"
SOLENOID, LAMP = "pinmame.output.solenoid", "pinmame.output.lamp"
DIRECT, UNCONTROLLED = "physical.output.direct", "physical.output.direct-lamp"
RUNTIME_SEED = ROOT / "tools/seeds/gottlieb/bone-busters-inc-1989-runtime.json"
PLAYFIELD = {0, 1, 2, 3, 4, 5, *range(10, 16), *range(20, 27), *range(30, 37), *range(40, 47), 50, 51, 52, 53, 55, 56, 57}
CABINET = {7, 17, 27, 37, 47}
TABLE = "gottlieb/bone-busters-inc-1989/extracted/gameitems"
ANCHORS = {
	"switch.upkicker": "Kickerrighthole", "switch.top-hole": "KickerTopHole", "coil.left-ball-gate": "Leftgate",
	"lamp.opera-jackpot": "L29", "lamp.chaser-front-bus": "Z10", "lamp.top-left-lock": "L11",
}


def points(device: dict) -> list[tuple[float, float]]:
	return [(row["x"], row["y"]) for row in (device.get("spatial") or {}).get("placements", [])]


class BoneBustersTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.PARTIAL)
		cls.audit = load_json(curator.AUDIT)
		cls.devices = {(d["binding"]["group"], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}
		cls.names = {d["id"]: d for d in cls.devices.values()}

	def id_of(self, group: str, number: int) -> str:
		return self.devices[(group, number)]["id"]

	def relations(self, kind: str) -> set[tuple[str, str]]:
		return {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == kind}

	def test_identity_and_drivers(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(
			(machine["manufacturer"], machine["name"], machine["year"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"]),
			("Gottlieb", "Bone Busters Inc.", 1989, "719", 347, "G5Lk0-MQjl3"),
		)
		self.assertEqual(self.definition["controller"]["platform"], "pinmame.gts80b")
		self.assertEqual({d["id"] for d in self.definition["drivers"]}, {"bonebstr", "bonebsfp", "bonebstg", "bonebgfp", "bonebstf", "bonebffp"})

	def test_complete_address_inventory_and_displays(self) -> None:
		for group, expected in curator.EXPECTED.items():
			self.assertEqual({n for g, n in self.devices if g == group}, expected, group)
		self.assertEqual([(d["segment_start"], d["width"]) for d in self.definition["displays"]], [(0, 20), (20, 20)])

	def test_switch_matrix(self) -> None:
		used = {n for (g, n), d in self.devices.items() if g == SWITCH and d["availability"] == "used" and d["kind"] == "switch" and 0 <= n < 80}
		self.assertEqual(used, PLAYFIELD | CABINET)
		for number in PLAYFIELD:
			device = self.devices[(SWITCH, number)]
			self.assertFalse(device["normally_closed"], number)
			self.assertEqual(bool(points(device)), number != 57, number)
		self.assertEqual([self.id_of(SWITCH, n) for n in (0, 10, 20, 30, 40)], [f"switch.drop-target-{i}" for i in range(1, 6)])
		self.assertEqual(self.devices[(SWITCH, 50)]["physical"]["quantity"], 2)
		slam = self.devices[(SWITCH, -1)]
		self.assertEqual((slam["normally_closed"], slam["initial_active"]), (True, False))

	def test_lamp_outputs_that_are_no_lamps(self) -> None:
		expected = {
			0: "relay.game-over-q", 1: "relay.tilt-t", 2: "coil.ball-release", 4: "control_signal.sound-command-bit-16",
			12: "coil.left-ball-shooter", 13: "relay.switching-s", 14: "relay.playboard-chaser-a", 15: "relay.lightbox-chaser-b",
			16: "coil.left-ball-gate", 17: "coil.right-ball-gate", 18: "relay.skull-c", 19: "relay.skull-jaw",
		}
		self.assertEqual({n: self.id_of(LAMP, n) for n in range(52) if self.devices[(LAMP, n)]["kind"] != "lamp"}, expected)
		for number in (21, 22, 49):
			self.assertEqual(len(points(self.devices[(LAMP, number)])), 2)

	def test_relay_s_selects_coils_or_flash_lamps(self) -> None:
		gated = {destination for source, destination in self.relations("relay_gated") if source == "relay.switching-s"}
		self.assertEqual(gated, {self.id_of(SOLENOID, n) for n in (1, 2, 3, 5, 6)})
		for number in (1, 2, 5, 6):
			self.assertEqual(len(points(self.devices[(SOLENOID, number)])), 3, number)
		for number, switch in ((1, 36), (2, 26), (5, 46), (6, 20)):
			self.assertEqual(points(self.devices[(SOLENOID, number)])[0], points(self.devices[(SWITCH, switch)])[0])

	def test_chaser_and_relay_a(self) -> None:
		lanes = [[points(self.names[f"lamp.chaser-{lane}-lane-{n}"])[0] for n in range(1, 5)] for lane in ("center", "jackpot")]
		for lane in lanes:
			self.assertEqual(lane, sorted(lane, key=lambda point: -point[1]))
		gated = {destination for source, destination in self.relations("relay_gated") if source == "relay.playboard-chaser-a"}
		self.assertEqual(gated, {f"lamp.chaser-jackpot-lane-{n}" for n in range(1, 5)})
		for (group, _), device in self.devices.items():
			if group in (DIRECT, UNCONTROLLED):
				self.assertEqual(device["aliases"], [])
				self.assertIn("No driver and no PinMAME address belong to it", device["physical"]["notes"])

	def test_inverted_latch_outputs(self) -> None:
		expected = {(self.id_of(LAMP, n), self.id_of(LAMP, n + 4)) for n in range(44, 48)}
		self.assertEqual({pair for pair in self.relations("inverted") if pair[0].startswith("lamp.")}, expected)
		self.assertIn(("relay.tilt-t", "gi.playboard-illumination"), self.relations("inverted"))

	def test_unproven_facts_stay_open(self) -> None:
		self.assertEqual(self.definition["coverage"]["status"], "partial")
		self.assertEqual(self.definition["coverage"]["missing"], ["output_semantics", "spatial_placement"])
		self.assertFalse(curator.READY.exists())
		unknown = {key for key, device in self.devices.items() if device["availability"] == "unknown"}
		self.assertEqual(unknown, {(SOLENOID, 4), (SOLENOID, 7), (LAMP, 48)})
		for key in unknown:
			self.assertEqual(self.devices[key]["provenance"]["status"], "candidate")
			self.assertNotIn("spatial", self.devices[key])
		self.assertEqual({n for (g, n), d in self.devices.items() if g == DIP and d["availability"] == "unused"}, set(range(33, 43)))
		self.assertEqual(self.audit["validated_placements"], 0)
		self.assertEqual(self.audit["missing_spatial_ids"], ["switch.tilt"])

	def test_placements_are_unique_and_observed(self) -> None:
		seen: set[str] = set()
		for device in self.devices.values():
			rows = (device.get("spatial") or {}).get("placements", [])
			for row in rows:
				self.assertNotIn(row["id"], seen)
				seen.add(row["id"])
				self.assertEqual(row["provenance"]["status"], "observed")
		self.assertEqual(self.audit["located_observations"], len(seen))

	def test_runtime_summary_is_linked(self) -> None:
		source = next(s for s in self.definition["sources"] if s["id"] == "runtime.bone-busters-inc.harness")
		runtime = ROOT / source["uri"].removeprefix("internal:")
		self.assertEqual(curator.digest(runtime), source["sha256"])
		for run in load_json(runtime)["runtime"]["raw_runs"]:
			self.assertEqual(curator.digest(ROOT / run["scenario_path"]), run["scenario_sha256"])

	def test_curator_reproduces_the_record(self) -> None:
		env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
		result = subprocess.run([sys.executable, "-B", str(TOOLS / "curate_bone_busters_inc.py"), "--check"], cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(result.returncode, 0, result.stderr)

	def test_curator_refuses_promotion_and_changed_sources(self) -> None:
		original = curator.load_json
		for change in (lambda d: d["coverage"].update(status="author_ready", missing=[]), lambda d: d["outputs"].pop(), lambda d: d["sources"][0]["excerpts"][0].update(sha256="1" * 64)):
			changed = copy.deepcopy(original(curator.SEED))
			change(changed)
			curator.load_json = lambda path, changed=changed: changed if path == curator.SEED else original(path)
			try:
				with self.assertRaises(ValueError):
					curator.build()
			finally:
				curator.load_json = original

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained harness runs are not configured")
	def test_runtime_summary_follows_from_the_runs(self) -> None:
		runs = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "bone-busters-inc-1989/harness"
		seed = load_json(RUNTIME_SEED)
		self.assertEqual(canonical_bytes(summary.build(RUNTIME_SEED, runs)), (ROOT / seed["output"]).read_bytes())
		loaded = summary.load_runs(seed, runs)
		false_claim = copy.deepcopy(seed)
		next(step for step in false_claim["steps"] if step.get("on") == [14, 29]).update(on=[15, 29])
		with self.assertRaises(summary.ClaimError):
			summary.check_claims(false_claim, loaded)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "the retained table is not configured")
	def test_positions_come_from_the_table(self) -> None:
		items = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / TABLE
		for identifier, name in ANCHORS.items():
			path = next(p for p in items.glob("*.json") if p.name.split(".")[1] == name)
			(item,) = load_json(path).values()
			center = item.get("center") or item["vCenter"]
			self.assertEqual(points(self.names[identifier])[0], (round(center["x"] / 952, 6), round(center["y"] / 1974, 6)), identifier)


if __name__ == "__main__":
	unittest.main()

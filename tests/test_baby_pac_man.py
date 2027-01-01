"""Bally Baby Pac-Man (1982): identity, addresses, lamp phases, the horseshoe, places and evidence."""

from __future__ import annotations

import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import by35_runtime_summary as claims_tool  # noqa: E402
import byvp_runtime_summary as summary_tool  # noqa: E402
import curate_baby_pac_man  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_baby_pac_man.CURATOR
MACHINE_ID = "bally.baby-pac-man.1982"
DEFINITION = ROOT / "machines/author-ready/bally/baby-pac-man-1982.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/byvp/baby-pac-man-1982-harness.json"
MATRIX = {1, 3, 5, 6, 7, 8, 9, 10, 15, 16, 17} | set(range(20, 33))
ROWS = {6: (37, 53, 5, 21, 38, 54), 8: (39, 55, 7, 23, 40, 56), 10: (41, 57, 9, 25, 42, 58), 12: (43, 59, 11, 27, 44, 60)}
FRUITS = (33, 49, 1, 17, 34, 50)
TUNNEL = (35, 51, 3, 19, 36, 52)
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


def unused(rows: dict[int, dict]) -> set[int]:
    return {number for number, row in rows.items() if row["availability"] == "unused"}


class BabyPacManTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "baby-pac-man-1982-spatial.json")
        cls.register_seed = load_json(SEEDS / "baby-pac-man-1982-photo-register.json")
        cls.runtime_seed = load_json(SEEDS / "baby-pac-man-1982-runtime.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")
        cls.steps = {(name, claim["step"]): claim for claim in cls.runtime_seed["steps"] for name in claim["runs"]}

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 125, "G5Kvx-MQdpl", "1299", 1982), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"babypac", "babypaca", "babypacn"}, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual({"babypaca"}, {name for name, row in drivers.items() if "no run covers it" in row["variant_notes"]})
        self.assertEqual({"babypac", "babypacn"}, set(self.runtime_seed["drivers"]))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/baby-pac-man-1982.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual(set(range(-7, 42)) | set(range(81, 89)), set(self.switches))
        self.assertEqual(set(range(1, 42)) - MATRIX | {81, 83, 85, 86, 87, 88}, unused(self.switches))
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({17, 18, 19, 20, 21, 25, 26, 28, 29}, unused(self.dips))
        self.assertEqual(set(range(1, 64)) - {16, 32, 48}, set(self.lamps))
        self.assertEqual({15, 31, 47, 63}, unused(self.lamps))
        self.assertEqual(set(range(1, 11)) | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual({4, 6}, unused(self.coils))
        self.assertEqual({1, 2, 3}, set(self.lighting))
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_profile_covers_exactly_these_addresses(self) -> None:
        profile = load_json(ROOT / "controllers/pinmame/byvp.json")
        legal = {}
        for group in profile["groups"]:
            legal[group["id"]] = {n for rule in group["address_rules"] for n in rule.get("values") or range(rule["minimum"], rule["maximum"] + 1)}
        described = {"pinmame.input.switch": self.switches, "pinmame.input.dip": self.dips, "pinmame.output.lamp": self.lamps,
                     "pinmame.output.solenoid": self.coils, "physical.output.gi": self.lighting}
        self.assertEqual({name: set(rows) for name, rows in described.items()}, legal)

    def test_joystick_and_buttons(self) -> None:
        names = {-7: "self-test", -6: "mpu-activity-button", -5: "sound-test-button", -4: "video-test-button",
                 -3: "joystick-right", -2: "joystick-left", -1: "joystick-down", 0: "joystick-up",
                 82: "right-flipper-button", 84: "left-flipper-button"}
        self.assertEqual({n: f"switch.{name}" for n, name in names.items()}, {n: self.switches[n]["id"] for n in names})
        self.assertIn("a host writes only 82", self.switches[1]["physical"]["notes"])
        self.assertEqual("1", self.runtime_seed["switch_test"]["buttons"]["right flipper button held"])

    def test_each_chute_has_its_own_switches(self) -> None:
        self.assertTrue(all(self.dips[n]["label"].endswith("Left coin chute pricing bit") for n in range(1, 6)))
        self.assertTrue(all(self.dips[n]["label"].endswith("Right coin chute pricing bit") for n in range(9, 14)))
        self.assertEqual(("switch.coin-ii-right", "switch.coin-i-left"), (self.switches[9]["id"], self.switches[10]["id"]))
        self.assertEqual(["CREDIT 2"], self.steps["baby-pac-man-coin-options", "coin in the left chute"]["screen"])
        self.assertEqual(["CREDIT 5"], self.steps["baby-pac-man-coin-options", "coin in the right chute"]["screen"])

    def test_lamp_pairs_share_their_driver(self) -> None:
        keys = ("drive_connection", "drive_wire", "driver_transistor")
        first = {n: tuple(row["wiring"][key] for key in keys) for n, row in self.lamps.items() if n < 32 and row["availability"] == "used"}
        second = {n - 32: tuple(row["wiring"][key] for key in keys) for n, row in self.lamps.items() if n > 32 and row["availability"] == "used"}
        self.assertEqual(first, second)
        self.assertEqual(28, len({wiring[0] for wiring in first.values()}))
        self.assertEqual(28, len({wiring[2] for wiring in first.values()}))

    def test_words_and_rows_stand_in_reading_order(self) -> None:
        for word in (*ROWS.values(), FRUITS, TUNNEL):
            places = [points(self.lamps[n])[0] for n in word]
            self.assertEqual(6, len(set(places)))
        for word, side in ((FRUITS, 0.2), (TUNNEL, 0.8)):
            depths = [points(self.lamps[n])[0][1] for n in word]
            self.assertEqual(sorted(depths), depths)
            self.assertTrue(all(abs(points(self.lamps[n])[0][0] - side) < 0.2 for n in word))
        fruits = [self.steps["baby-pac-man-side-lanes", f"fruits outlane {n}"]["flashing"] for n in range(1, 7)]
        self.assertEqual([[n] for n in FRUITS[1:] + FRUITS[:1]], fruits)
        tunnel = [self.steps["baby-pac-man-side-lanes", f"tunnel outlane {n}"]["flashing"] for n in range(1, 7)]
        self.assertEqual([[n] for n in TUNNEL[1:] + TUNNEL[:1]], tunnel)
        for target, energizer in {2: 8, 4: 10, 5: 12}.items():
            lit = [self.steps["baby-pac-man-drop-targets", f"drop target {target} down {n}"]["on"] for n in range(1, 7)]
            self.assertEqual([[n] for n in ROWS[energizer]], lit)

    def test_outhole_flashers_follow_the_sheets(self) -> None:
        self.assertEqual(("lamp.outhole-flasher-right", "lamp.outhole-flasher-left"), (self.lamps[14]["id"], self.lamps[30]["id"]))
        self.assertLess(points(self.lamps[30])[0][0], points(self.switches[30])[0][0])
        self.assertLess(points(self.switches[30])[0][0], points(self.lamps[14])[0][0])

    def test_knockdown_coils_open_the_loop(self) -> None:
        for coil, target, contact in ((3, 29, 20), (7, 25, 17)):
            x = points(self.switches[target])[0][0]
            self.assertEqual(points(self.coils[coil]), points(self.switches[target]))
            self.assertLess(abs(points(self.switches[contact])[0][0] - x), 0.03)
        targets = [points(self.switches[n])[0][0] for n in (29, 28, 27, 26, 25)]
        self.assertEqual(sorted(targets), targets)
        self.assertEqual([7, 2, 7], self.steps["baby-pac-man-loop-ball", "loop ball reaches the right end 1"]["coils"])
        self.assertEqual([3, 2, 3], self.steps["baby-pac-man-loop-ball", "loop ball reaches the left end 1"]["coils"])

    def test_coil_wires_are_single(self) -> None:
        used = [row["wiring"] for n, row in self.coils.items() if n in (1, 2, 3, 5, 7, 9, 10)]
        self.assertEqual(7, len({wiring["control_connection"] for wiring in used}))
        self.assertEqual(7, len({wiring["driver_transistor"] for wiring in used}))
        self.assertEqual({str(n): n for n in range(1, 11)}, {k: int(v) for k, v in self.runtime_seed["solenoid_test"]["pairs"].items()})

    def test_monitor_is_upright(self) -> None:
        (monitor,) = self.definition["displays"]
        self.assertEqual(("video", 192, 256), (monitor["kind"], monitor["width"], monitor["height"]))
        self.assertEqual((summary_tool.WIDTH, summary_tool.HEIGHT), (monitor["width"], monitor["height"]))

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(93, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] for row in register["positions"].values()))
        CURATOR.validate_placements(self.definition, self.spatial, register)
        self.assertEqual(17, len(set(points(self.lighting[1]))))
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])
                self.assertLess(point["y"], 0.809, point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["lamp.14"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        changed = copy.deepcopy(self.definition)
        by_address(changed, "inputs", "pinmame.input.switch")[31]["spatial"]["placements"][0].update(x=0.7)
        with self.assertRaises(register_curator.CuratorError):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_baby_pac_man.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/baby-pac-man-1982/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 1100, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1600, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "baby-pac-man-1982/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "babypac"))
        seed = SEEDS / "baby-pac-man-1982-runtime.json"
        arguments = ["byvp_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())

        wrong_coils, wrong_screen = load_json(seed), load_json(seed)
        next(claim for claim in wrong_coils["steps"] if claim["step"] == "loop ball reaches the right end 1")["coils"] = [3, 2, 3]
        next(claim for claim in wrong_screen["steps"] if claim["step"] == "coin in the left chute")["screen"] = ["CREDIT 3"]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            for false_claims, message in ((wrong_coils, "fired"), (wrong_screen, "CREDIT 3")):
                changed.write_text(json.dumps(false_claims), encoding="utf-8")
                with self.assertRaisesRegex(claims_tool.ClaimError, message):
                    summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

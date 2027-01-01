"""Bally Mr. & Mrs. Pac-Man (1982): identity, addresses, the maze, the solenoid expander, places and evidence."""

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
import by35_runtime_summary as summary_tool  # noqa: E402
import curate_mr_mrs_pac_man  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_mr_mrs_pac_man.CURATOR
MACHINE_ID = "bally.mr-mrs-pac-man.1982"
DEFINITION = ROOT / "machines/author-ready/bally/mr-mrs-pac-man-1982.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/mr-mrs-pac-man-1982-harness.json"
SELF_TEST = {1: 1, 2: 2, 3: 3, 4: 6, 5: 7, 6: 9, 7: 10, 8: 11, 9: 12, 10: 13, 11: 14, 12: 15,
             13: 8, 14: 9, 15: 10, 16: 11, 17: 12, 18: 13, 19: 14, 20: 15, 21: 17, 22: 18, 23: 19}
TARGET_OF_COIL = {8: 1, 9: 2, 10: 3, 11: 4, 12: 25, 13: 26, 14: 27, 15: 28}
TWO_BULBS = {8, 9, 10, 25, 41, 42, 57}
YELLOW = (49, 33, 17, 1, 50, 34, 18, 2, 51, 35, 19, 3, 52, 36, 20, 4, 53, 37, 21, 5, 54, 38, 22, 6, 55)
EXTRAPOLATED = {
    "device.left-flipper", "device.left-outlane-gate", "device.left-saucer-kick-left", "device.left-saucer-kick-right",
    "device.left-slingshot-left-drop-target-4", "device.outhole-kicker", "device.right-flippers", "gi.playfield",
    "lamp.credit-indicator", "lamp.lane-arrow-10000", "lamp.lane-extra-ball", "lamp.left-gate-arrow",
    "lamp.same-player-shoots-again", "lamp.saucer-maze-arrows", "switch.left-outlane", "switch.left-return-lane-right-outlane",
    "switch.left-saucer", "switch.left-slingshot", "switch.outhole", "switch.right-return-lane", "switch.tilt",
    "switch.wire-spinners",
}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class MrMrsPacManTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "mr-mrs-pac-man-1982-spatial.json")
        cls.register_seed = load_json(SEEDS / "mr-mrs-pac-man-1982-photo-register.json")
        cls.runtime_seed = load_json(SEEDS / "mr-mrs-pac-man-1982-runtime.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")
        cls.displays = {row["controller_index"]: row for row in cls.definition["displays"]}
        cls.mechanisms = {row["id"].removeprefix("mechanism."): row for row in cls.definition["mechanisms"]}

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1639, "Gr2Dk-MQNy7", "1283", 1982), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"m_mpac", "m_mpaca", "m_mpacb"}, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual({"m_mpacb"}, {name for name, row in drivers.items() if "no run covers it" in row["variant_notes"]})
        self.assertEqual({"m_mpac", "m_mpaca"}, set(self.runtime_seed["drivers"]))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/mr-mrs-pac-man-1982.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({31, 32} | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({8}, {n for n, row in self.dips.items() if row["availability"] == "unused"})
        aux = (65, 81, 97, 113)
        self.assertEqual(set(range(1, 64)) - {16, 32, 48} | {base + offset for base in aux for offset in range(15)}, set(self.lamps))
        no_lamp = {n for n, row in self.lamps.items() if row["availability"] == "unused"}
        self.assertEqual({base + offset for base in aux for offset in range(7, 15)}, no_lamp)
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({4, 5, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual({2, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertEqual({str(shown): public for shown, public in SELF_TEST.items()}, self.runtime_seed["solenoid_test"]["pairs"])
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_relay_of_the_expander_chooses_the_second_coil(self) -> None:
        relay = self.lamps[87]
        self.assertEqual(("relay", "internal_nonvisual"), (relay["kind"], relay["spatial"]["reason"]))
        for coil, target in TARGET_OF_COIL.items():
            places = points(self.coils[coil])
            self.assertEqual(points(self.switches[target])[0], places[-1], coil)
            self.assertEqual(1 if coil == 8 else 2, len(places), coil)
        for coil, bumper in {9: 17, 10: 18}.items():
            self.assertEqual(points(self.switches[bumper])[0], points(self.coils[coil])[0])
        gated = {row["destination"] for row in self.definition["relationships"] if row["source"] == relay["id"]}
        self.assertEqual({self.coils[n]["id"] for n in TARGET_OF_COIL}, gated)
        self.assertEqual({"lamp": 87, "numbers": list(range(13, 21))}, self.runtime_seed["solenoid_test"]["relay"])

    def test_maze_has_a_yellow_and_a_red_lamp_per_space(self) -> None:
        self.assertEqual(25, len(set(YELLOW)))
        grid = []
        for space, number in enumerate(YELLOW, 1):
            yellow, red = self.lamps[number], self.lamps[number + 64]
            self.assertEqual((f"lamp.maze-yellow-{space:02d}", f"lamp.maze-red-{space:02d}"), (yellow["id"], red["id"]))
            self.assertEqual(points(yellow), points(red))
            grid.append(points(yellow)[0])
        for index, (x, y) in enumerate(grid):
            if index % 5:
                self.assertGreater(x, grid[index - 1][0] + 0.05)
            if index > 4:
                self.assertGreater(y, grid[index - 5][1] + 0.02)

    def test_maze_buttons_are_copied_from_the_flipper_column(self) -> None:
        for button, contact, side in ((84, 33, "left"), (82, 37, "right")):
            self.assertEqual([f"cabinet.{side}-flipper-button-contact"], self.switches[contact]["roles"])
            self.assertIn(f"PinMAME copies {button} to {contact}", self.switches[contact]["physical"]["notes"])
        self.assertEqual([self.switches[33]["id"], self.switches[37]["id"]], self.mechanisms["maze"]["sensors"])

    def test_lamps_with_two_bulbs(self) -> None:
        placed = {n: points(row) for n, row in self.lamps.items() if row["spatial"]["status"] != "not_applicable" and row["kind"] == "lamp"}
        self.assertEqual(TWO_BULBS, {n for n, row in placed.items() if len(row) == 2})
        self.assertTrue(all(len(row) in (1, 2) for row in placed.values()))
        for number in TWO_BULBS - {8}:
            self.assertLess(placed[number][0][0] + 0.1, placed[number][1][0], number)
        backglass = {n for n, row in self.lamps.items() if row.get("roles") == ["cabinet.backglass"]}
        self.assertEqual({11, 13, 27, 29, 45, 61}, backglass)
        for arrow, target in {24: 38, 40: 39, 56: 40, 31: 34, 47: 35, 63: 36}.items():
            self.assertEqual(placed[arrow][0][0] < 0.5, points(self.switches[target])[0][0] < 0.5, arrow)

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        self.assertEqual(len(used), len({row["wiring"]["drive_connection"] for row in used.values()}))
        self.assertEqual(len(used), len({row["wiring"]["driver_transistor"] for row in used.values()}))

    def test_switched_lighting(self) -> None:
        string = self.lamps[71]
        self.assertEqual(("gi.playfield", "gi", 27), (string["id"], string["kind"], len(set(points(string)))))
        for contact in (17, 18, 21):
            self.assertIn(points(self.switches[contact])[0], points(string))

    def test_gate_is_open_while_its_output_is_off(self) -> None:
        self.assertIn("closes the gate", self.coils[17]["physical"]["notes"])
        dropped = [(claim["step"], claim["runs"]) for claim in self.runtime_seed["steps"] if 17 in claim.get("dropped", [])]
        self.assertEqual([("target 24 down, top, round 2", ["mr-mrs-pac-man-top-bank"]), ("target 24 down, top, pass 2", ["mr-mrs-pac-man-maze-solved"])], dropped)
        raised = [claim["step"] for claim in self.runtime_seed["steps"] if 17 in claim.get("coils", [])]
        self.assertIn("left outlane, round 2", raised)
        self.assertLess(points(self.switches[14])[0][0], points(self.switches[12])[0][0])

    def test_playfield_display_is_three_pairs(self) -> None:
        self.assertEqual({6: (42, 2), 7: (44, 2), 8: (46, 2)}, {n: (self.displays[n]["segment_start"], self.displays[n]["width"]) for n in (6, 7, 8)})
        self.assertEqual(1, len({tuple(points(self.displays[n])) for n in (6, 7, 8)}))
        self.assertEqual({"playfield"}, {self.displays[n]["physical_location"] for n in (6, 7, 8)})
        self.assertEqual({7}, {self.displays[n]["width"] for n in range(4)})

    def test_target_banks_are_in_order(self) -> None:
        for name, contacts, rearward in (("left-drop-targets", (1, 2, 3, 4), True), ("right-drop-targets", (25, 26, 27, 28), False), ("top-drop-targets", (22, 23, 24), True)):
            self.assertEqual([self.switches[n]["id"] for n in contacts], self.mechanisms[name]["sensors"])
            depths = [points(self.switches[n])[0][1] for n in contacts]
            self.assertEqual(sorted(depths, reverse=rearward), depths, name)
        for bank, back, sign in (((1, 2, 3, 4), (40, 39, 38), -1), ((28, 27, 26, 25), (36, 35, 34), 1)):
            front = sorted((points(self.switches[n])[0] for n in bank), key=lambda point: point[1])
            for target in back:
                x, y = points(self.switches[target])[0]
                beside = min(front, key=lambda point: abs(point[1] - y))
                self.assertGreater(sign * (x - beside[0]), 0.01, target)

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({12: 2, 15: 3, 16: 2, 19: 2, 20: 2, 29: 2, 30: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        left_return, right_outlane = points(self.switches[12])
        self.assertTrue(left_return[0] < points(self.switches[13])[0][0] < right_outlane[0])
        for switch, coil in {19: 11, 20: 12}.items():
            rear, front = points(self.switches[switch])
            self.assertTrue(rear[1] < points(self.coils[coil])[0][1] < front[1])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(133, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        CURATOR.validate_placements(self.definition, self.spatial, register)
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        for row in rows + self.definition["displays"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.34"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        changed = copy.deepcopy(self.definition)
        by_address(changed, "inputs", "pinmame.input.switch")[34]["spatial"]["placements"][0].update(x=0.7)
        with self.assertRaises(register_curator.CuratorError):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_mr_mrs_pac_man.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/mr-mrs-pac-man-1982/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "mr-mrs-pac-man-1982/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "m_mpac"))
        seed = SEEDS / "mr-mrs-pac-man-1982-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())

        wrong_relay = load_json(seed)
        wrong_relay["solenoid_test"]["relay"]["numbers"].append(21)
        wrong_display = load_json(seed)
        next(claim for claim in wrong_display["steps"] if claim.get("displays"))["displays"]["6"] = "20"
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            for false_claims, message in ((wrong_relay, "relay"), (wrong_display, "left display 6 at")):
                changed.write_text(json.dumps(false_claims), encoding="utf-8")
                with self.assertRaisesRegex(summary_tool.ClaimError, message):
                    summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

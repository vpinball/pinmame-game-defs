"""Grand Lizard's measured placements and the guards on their reads."""

from __future__ import annotations

import copy
import math
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from pinmame_game_defs.jsonio import load_json
import grand_lizard_spatial as spatial


class GrandLizardSpatialTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(ROOT / spatial.GAME.definition)
        cls.report = load_json(ROOT / "reports/spatial/williams/grand-lizard-1986.json")
        cls.devices = spatial.placements.devices_by_key(cls.definition)

    def places(self, group: str, number: int) -> list[tuple[float, float]]:
        return [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]

    def test_every_placement_is_validated_and_counted(self) -> None:
        self.assertEqual([], self.report["unresolved"])
        placed = [(d["id"], p) for d in self.devices.values() for p in d["spatial"].get("placements", ())]
        self.assertEqual({"validated"}, {p["provenance"]["status"] for _, p in placed})
        self.assertEqual(len(placed), len({p["id"] for _, p in placed}))
        self.assertEqual(len(placed), self.report["placement_count"] + len(self.report["raised"]["placements"]))
        self.assertTrue(all(p["id"].startswith(identifier + ".") for identifier, p in placed))
        self.assertEqual(
            {"switch.matrix-11.sensor.1", "switch.matrix-18.sensor.1", "switch.matrix-32.sensor.1", "switch.matrix-33.sensor.1", "switch.matrix-34.sensor.1",
             "solenoid.12.emitter.1", "solenoid.19.emitter.1"},
            {e["placement_id"] for e in self.report["extrapolations"]})

    def test_parts_stand_in_their_order(self) -> None:
        rows = {n: self.places("switch", n)[0] for n in (*range(12, 15), *range(20, 24), *range(25, 28), *range(32, 38))}
        self.assertTrue(rows[20][0] < rows[21][0] < rows[22][0] < rows[23][0])
        self.assertTrue(rows[25][1] < rows[26][1] < rows[27][1])
        self.assertTrue(rows[32][1] < rows[33][1] < rows[34][1])
        self.assertTrue(rows[37][1] < rows[36][1] < rows[35][1])
        # Each trough wire touches the next ball of 1 1/16 in, so the wires stand between half a ball and one and a half apart.
        field = self.definition["machine"]["playfield"]
        for a, b in ((12, 13), (13, 14)):
            inches = math.hypot((rows[a][0] - rows[b][0]) * field["width"], (rows[a][1] - rows[b][1]) * field["height"]) * 20.25 / field["width"]
            self.assertAlmostEqual(1.0625, inches, delta=0.53)

    def test_flash_lamps_stand_at_the_parts_they_light(self) -> None:
        rear, front = self.places("solenoid", 6)
        self.assertTrue(rear[1] < front[1] and max(rear[0], front[0]) < 0.2)
        liz, left_lane = self.places("solenoid", 7)
        self.assertLess(math.dist(liz, self.places("switch", 37)[0]), 0.04)
        self.assertLess(math.dist(left_lane, self.places("switch", 16)[0]), 0.1)
        corner, bank = self.places("solenoid", 12)
        self.assertTrue(corner[0] < 0.1 and corner[1] < 0.05 and bank[1] < 0.15)
        standup, right_lane = self.places("solenoid", 19)
        self.assertLess(math.dist(standup, self.places("switch", 41)[0]), 0.05)
        self.assertLess(math.dist(right_lane, self.places("switch", 17)[0]), 0.1)

    def test_unswitched_illumination_is_reported_but_has_no_device(self) -> None:
        sockets = self.report["unswitched_illumination"]
        self.assertEqual(27, len(sockets))
        self.assertEqual("cabinet_or_service", self.devices["solenoid", 11]["spatial"]["reason"])
        note = (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8")
        for socket in sockets:
            self.assertIn(f"| {socket['position']} | {socket['x']} | {socket['y']} |", note)

    def test_head_parts_come_from_two_machines(self) -> None:
        seen = spatial.located(ROOT)["parts"]
        self.assertEqual([(seen[p]["x"], seen[p]["y"]) for p in spatial.EYES], self.places("solenoid", 13))
        wire = spatial.tongue_switch(ROOT, seen)
        self.assertEqual([(wire["x"], wire["y"])], self.places("switch", 42))
        # The wire is behind the slit of the tongue and in front of the ramps' lugs.
        self.assertTrue(seen["ramp-tab-left"]["y"] < wire["y"] < seen["tongue-fork"]["y"])

    def test_eyes_hold_over_every_lens_and_both_readers_reads(self) -> None:
        eyes = self.report["raised"]["eye_stability"]["parts"]
        self.assertEqual({f"{eye}{machine}" for eye in spatial.EYES for machine in ("", " machine 2")}, set(eyes))
        self.assertEqual((0.016, 0.022), tuple(eyes["left-eye machine 2"][key] for key in ("apart_mixed", "apart_worst")))
        self.assertEqual((0.017, 0.041), tuple(eyes["right-eye machine 2"][key] for key in ("apart_mixed", "apart_worst")))
        self.assertIn("| right-eye machine 2 | 8.5 | 0.005 | 0.013 | 0.017 | 0.041 |", (ROOT / "reports/spatial/williams/grand-lizard-1986.md").read_text(encoding="utf-8"))
        seed = spatial.camera_seed(ROOT)
        seed["limit"] = 0.016
        with mock.patch.object(spatial, "camera_seed", lambda root: seed), self.assertRaisesRegex(RuntimeError, "right-eye"):
            spatial.eye_stability(ROOT)

    def test_moved_reads_stop_the_build(self) -> None:
        seen = spatial.located(ROOT)["parts"]
        moved = copy.deepcopy(seen)
        moved["tongue-fork machine 2"]["y"] += 0.12
        with self.assertRaisesRegex(ValueError, "switch 42"):
            spatial.tongue_switch(ROOT, moved)
        seed = spatial.camera_seed(ROOT)
        for end in ("mount-wire-left", "mount-wire-right"):
            seed["drawing"]["reads"][end][1] += 200
        with mock.patch.object(spatial, "camera_seed", lambda root: seed), self.assertRaisesRegex(ValueError, "switch 42"):
            spatial.tongue_switch(ROOT, seen)
        register = load_json(ROOT / spatial.GAME.register)
        geometry = load_json(ROOT / spatial.GAME.geometry)
        register["pages"]["underside-1-middle"]["reads"]["ard-1"]["pixel"][0] += 160
        with mock.patch.object(spatial.placements, "read_seeds", lambda game, root: (geometry, register)), self.assertRaises(ValueError):
            spatial.placements.positions(spatial.GAME, ROOT)


if __name__ == "__main__":
    unittest.main()

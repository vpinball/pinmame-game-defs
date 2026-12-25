"""Placements of Firepower II: every position rests on the part that its name says, on more than one picture."""
from __future__ import annotations

import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import curate_firepower_ii as curator
import firepower_ii_spatial as spatial
import playfield_register as register
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
REGISTER = "tools/seeds/williams/firepower-ii-1983-photo-register.json"

# Every placed address, to three decimals.
PLACES = {
    "switch": {
               9: (0.525, 0.953), 10: (0.877, 0.854), 11: (0.833, 0.867), 12: (0.942, 0.878), 14: (0.083, 0.557), 15: (0.877, 0.624),
               16: (0.078, 0.311), 17: (0.15, 0.43), 18: (0.149, 0.23), 19: (0.134, 0.119), 20: (0.223, 0.14), 22: (0.744, 0.213),
               23: (0.78, 0.162), 24: (0.465, 0.118), 25: (0.265, 0.348), 26: (0.312, 0.361), 27: (0.365, 0.365), 28: (0.574, 0.389),
               29: (0.627, 0.385), 30: (0.672, 0.371), 31: (0.789, 0.466), 32: (0.789, 0.494), 33: (0.789, 0.521), 34: (0.295, 0.092),
               35: (0.401, 0.102), 36: (0.533, 0.116), 37: (0.64, 0.127), 38: (0.059, 0.742), 39: (0.855, 0.739), 40: (0.722, 0.064),
               41: (0.358, 0.298), 42: (0.58, 0.219), 43: (0.342, 0.195), 44: (0.575, 0.322), 45: (0.129, 0.719), 46: (0.789, 0.717),
               47: (0.217, 0.717), 48: (0.704, 0.713), 49: (0.117, 0.862),
    },
    "lamp": {
               6: (0.315, 0.785), 7: (0.566, 0.739), 8: (0.198, 0.426), 9: (0.458, 0.799), 10: (0.458, 0.77), 11: (0.457, 0.739),
               12: (0.457, 0.709), 13: (0.457, 0.679), 14: (0.456, 0.649), 15: (0.457, 0.619), 16: (0.457, 0.588), 17: (0.457, 0.557),
               18: (0.456, 0.528), 19: (0.364, 0.491), 20: (0.428, 0.491), 21: (0.49, 0.491), 22: (0.552, 0.491), 23: (0.459, 0.459),
               24: (0.459, 0.423), 25: (0.268, 0.418), 26: (0.321, 0.428), 27: (0.371, 0.438), 28: (0.564, 0.44), 29: (0.615, 0.43),
               30: (0.667, 0.422), 31: (0.721, 0.493), 32: (0.72, 0.523), 33: (0.718, 0.553), 34: (0.297, 0.052), 35: (0.402, 0.061),
               36: (0.534, 0.075), 37: (0.639, 0.086), 38: (0.061, 0.689), 39: (0.857, 0.687), 41: (0.358, 0.298), 42: (0.58, 0.219),
               43: (0.342, 0.195), 44: (0.575, 0.322), 45: (0.127, 0.662), 46: (0.789, 0.662), 47: (0.211, 0.615), 48: (0.182, 0.582),
               49: (0.582, 0.558), 50: (0.626, 0.579), 51: (0.668, 0.601), 52: (0.786, 0.377), 53: (0.795, 0.346), 54: (0.806, 0.318),
               55: (0.82, 0.272), 56: (0.466, 0.277), 57: (0.466, 0.246), 58: (0.466, 0.216), 59: (0.467, 0.167), 60: (0.169, 0.375),
    },
    "solenoid": {
               1: (0.525, 0.953), 2: (0.877, 0.854), 3: (0.78, 0.162), 4: (0.878, 0.074), 17: (0.217, 0.717), 18: (0.704, 0.713),
               19: (0.358, 0.298), 20: (0.58, 0.219), 21: (0.342, 0.195), 22: (0.575, 0.322),
    },
}
ILLUMINATION = [
       (0.06, 0.034), (0.189, 0.095), (0.246, 0.092), (0.14, 0.152), (0.348, 0.094), (0.585, 0.117), (0.686, 0.128), (0.945, 0.032),
       (0.303, 0.341), (0.339, 0.348), (0.606, 0.372), (0.639, 0.365), (0.89, 0.433), (0.842, 0.451), (0.89, 0.481), (0.89, 0.521),
       (0.89, 0.561), (0.047, 0.544), (0.183, 0.722), (0.228, 0.75), (0.738, 0.718), (0.694, 0.746),
]
# The part that the register reads for an address, by the name the readers were given.
PARTS = {
    "switch": {
        9: "outhole small end", 10: "outhole round end", 11: "ramp switch middle wire", 12: "shooter slot", 14: "left edge hole 4", 15: "right side hole 6",
        16: "left edge hole 1", 17: "left edge hole 2", 18: "left island tip hole", 19: "left island hole 3", 20: "left island hole 4", 22: "right island hole 2",
        23: "saucer", 24: "release target slot", 34: "lane slot A", 35: "lane slot B", 36: "lane slot C", 37: "lane slot D", 38: "outlane slot left",
        39: "outlane slot right", 40: "orbit gate hole", 41: "bumper lower left", 42: "bumper upper right", 43: "bumper upper left", 44: "bumper lower right",
        45: "return slot left", 46: "return slot right", 47: "left sling slot", 48: "right sling slot", 49: "tilt weight",
        **{25 + i: f"target {name}" for i, name in enumerate(("F", "I", "R", "E", "P", "O", "W", "E2", "R2"))}},
    "lamp": {
        6: "insert shoot again", 7: "insert double score", 8: "wedge holdover", **{8 + n: f"bonus {n}" for n in range(1, 11)}, 19: "insert 20", 20: "insert 40",
        21: "insert 60", 22: "insert 80", 23: "insert bonus holdover", 24: "insert scores special",
        **{25 + i: f"wedge {name}" for i, name in enumerate(("F", "I", "R", "E", "P", "O", "W", "E2", "R2"))},
        34: "insert A", 35: "insert B", 36: "insert C", 37: "insert D", 38: "insert left special", 39: "insert right special", 45: "insert left return",
        46: "insert right return", 47: "insert mystery", 48: "wedge extra ball", 49: "insert 2x", 50: "insert 3x", 51: "insert 5x", 52: "insert 10000",
        53: "insert 20000", 54: "insert 50000", 55: "wedge lock", 56: "insert 50", 57: "insert 100", 58: "insert 150", 59: "wedge release", 60: "wedge spinner"},
    "solenoid": {1: "outhole small end", 2: "outhole round end", 3: "saucer", 4: "wedge orbit", 17: "left sling slot", 18: "right sling slot"},
}


class FirepowerIISpatialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = curator.build()
        cls.devices = spatial.placements.devices_by_key(cls.game)
        cls.geometry, cls.seed = spatial.read_seeds(ROOT)
        cls.objects = {name: (o["x"], o["y"]) for name, o in cls.geometry["objects"].items()}
        cls.report = load_json(ROOT / curator.REPORT)

    def test_every_playfield_device_is_placed_and_validated(self):
        found, lamps_of_relay = {}, []
        for (group, n), device in self.devices.items():
            for number, p in enumerate(device["spatial"].get("placements", []), 1):
                role = "emitter" if (group, n) in {("solenoid", 4), ("solenoid", 11)} else spatial.placements.ROLES[group]
                self.assertEqual((p["provenance"]["status"], p["role"]), ("validated", role), (group, n))
                self.assertIn(spatial.PHOTOS, p["provenance"]["source_refs"], (group, n))
                at = (round(p["x"], 3), round(p["y"], 3))
                if (group, n) == ("solenoid", 11):
                    lamps_of_relay.append(at)
                    self.assertEqual(p["id"], f"placement.solenoid-11-{number}")
                else:
                    found.setdefault(group, {})[n] = at
                    self.assertEqual((p["id"], number), (f"placement.{group}-{n}", 1))
        self.assertEqual(found, PLACES)
        self.assertEqual(lamps_of_relay, ILLUMINATION)
        self.assertEqual(len(set(ILLUMINATION)), 22)
        self.assertEqual({n for n in range(1, 50) if n not in PLACES["switch"]}, {*range(1, 9), 13, 21})
        self.assertEqual(set(PLACES["lamp"]), {*range(6, 40), *range(41, 61)})
        self.assertFalse(set(ILLUMINATION) & {place for places in PLACES.values() for place in places.values()})

    def test_each_address_sits_on_the_part_its_name_says(self):
        for group, parts in PARTS.items():
            for n, part in parts.items():
                item = self.seed["positions"][spatial.GAME.plan[group, n]]
                self.assertIn(part, {item["read"], *(c.get("read") for c in item["checks"])}, (group, n))
                self.assertTrue(item["read"] == part or (group, n) == ("switch", 11), (group, n))
        by = lambda axis, group, numbers: sorted(numbers, key=lambda n: PLACES[group][n][axis])
        for group, row in (("switch", range(25, 28)), ("switch", range(28, 31)), ("switch", range(34, 38)), ("lamp", range(25, 28)), ("lamp", range(28, 31)),
                           ("lamp", range(34, 38)), ("lamp", range(19, 23)), ("lamp", range(49, 52)), ("switch", (38, 45, 46, 39)), ("switch", (9, 11, 10, 12))):
            self.assertEqual(by(0, group, row), list(row))
        self.assertEqual(by(1, "switch", range(31, 34)), [31, 32, 33])
        # The value chains count up to the rear.
        for chain in (range(9, 19), range(52, 56), range(56, 60)):
            self.assertEqual(by(1, "lamp", chain), list(chain)[::-1])
        # Each special coil and each jet's lamp sits where its scoring contact sits.
        for coil, switch in {**curator.SPECIAL_SWITCHES, 1: 9, 2: 10, 3: 23}.items():
            self.assertEqual(PLACES["solenoid"][coil], PLACES["switch"][switch])
        for n in (41, 42, 43, 44):
            self.assertEqual(PLACES["lamp"][n], PLACES["switch"][n])
        x, y = (lambda n: PLACES["switch"][n][0]), (lambda n: PLACES["switch"][n][1])
        self.assertTrue(x(43) < x(42) and x(41) < x(44) and y(43) < y(41) and y(42) < y(44))

    def test_no_check_belongs_to_a_neighbouring_part(self):
        """The limit is wider than the distance between some holes, so each check must also lie nearest to its own position."""
        frame = self.seed["pages"]["table-playfield"]
        self.assertEqual([key for key, page in self.seed["pages"].items() if page.get("frame") == "table"], ["table-playfield"])
        on_frame = lambda pixel: (pixel[0] / frame["image"]["width"], pixel[1] / frame["image"]["height"])
        fits = {key: register.homography([(tuple(c["pixel"]), on_frame(frame["reads"][c["read"]]["pixel"])) for c in page["controls"]])
                for key, page in self.seed["pages"].items() if page.get("frame") != "table"}
        places = {name: (p["x"], p["y"]) for name, p in register.evaluate(self.seed, self.objects)["positions"].items()}
        for name, item in self.seed["positions"].items():
            others = [c for c in item["checks"] if c.get("page") not in (None, item["page"])]
            self.assertTrue(others, name)
            for check in others:
                pixel = self.seed["pages"][check["page"]]["reads"][check["read"]]["pixel"]
                at = on_frame(pixel) if check["page"] == "table-playfield" else register.project(fits[check["page"]], pixel)
                # A target's contact stack stands behind its slot, among the lamp holes; only another target could be mistaken for it.
                rivals = [f"sw{n}" for n in spatial.TARGETS] if check["read"].endswith(" contact") else places
                nearest = min(rivals, key=lambda other: register.distance(at, places[other]))
                self.assertLess(register.distance(places[nearest], places[name]), 0.004, (name, check, nearest))

    def test_controls_lie_in_the_plane_of_the_board(self):
        for key, page in self.seed["pages"].items():
            names = [c["read"] for c in page.get("controls", [])]
            self.assertEqual(len(names), len(set(names)), key)
            for name in names:
                self.assertFalse(any(word in name for word in ("socket", "leaf", "coil", "switch", "bulb", "tilt", "target ", "gi ")) and name != "release target slot", (key, name))
                # The bumper's opening is a control only where no bumper stands in it.
                self.assertFalse("bumper" in name and not key.startswith("bare-board"), (key, name))

    def test_extrapolated_positions_rest_on_two_boards(self):
        extrapolated = {name for name, item in self.seed["positions"].items() if "extrapolation" in item}
        self.assertEqual({e["placement_id"] for e in self.report["extrapolations"]}, {f"placement.{group}-{n}" for (group, n), name in spatial.GAME.plan.items() if name in extrapolated})
        self.assertEqual(extrapolated, {"sw12", "sw31", "playfield-tilt"})
        self.assertEqual(self.report["unresolved"], [])
        for name in extrapolated:
            pages = self.seed["positions"][name]["extrapolation"]
            self.assertEqual(len({self.seed["pages"][p]["board"] for p in pages}), 2, name)
            alone = copy.deepcopy(self.seed)
            del alone["positions"][name]["extrapolation"]
            with patch.object(spatial.placements, "read_seeds", return_value=(self.geometry, alone)):
                with self.assertRaisesRegex(RuntimeError, "placements without an enclosed confirmation"):
                    spatial.report(self.game, ROOT)

    def test_the_tilt_rests_on_its_weight_on_two_machines(self):
        entry = next(e for e in self.report["extrapolations"] if e["placement_id"] == "placement.switch-49")
        self.assertEqual({"underside-2", "underside-3"}, set(self.seed["positions"]["playfield-tilt"]["extrapolation"]))
        self.assertIn("0.0141", str(entry))
        for page in ("underside-2", "underside-3"):
            moved = copy.deepcopy(self.seed)
            moved["pages"][page]["reads"]["tilt weight"]["pixel"][0] += 40
            with self.assertRaisesRegex(ValueError, "playfield-tilt"):
                register.evaluate(moved, self.objects)

    def test_a_contradicted_position_stops_the_build(self):
        moved = copy.deepcopy(self.seed)
        moved["pages"]["bare-board-a"]["reads"]["left island hole 3"]["pixel"][0] += 90
        with self.assertRaisesRegex(ValueError, "contact-19"):
            register.evaluate(moved, self.objects)
        other = copy.deepcopy(self.geometry)
        other["objects"]["sw36"].update(other["objects"]["sw37"])
        with patch.object(spatial.placements, "read_seeds", return_value=(other, self.seed)), self.assertRaisesRegex((RuntimeError, ValueError), "sw36"):
            spatial.placements.positions(spatial.GAME, ROOT)

    def test_general_illumination_stands_in_open_holes(self):
        """Each of the 22 holes is open on a bare board; fourteen are also confirmed at the socket itself."""
        seen = 0
        for name in spatial.ILLUMINATION:
            item = self.seed["positions"][name]
            pages = {item["page"], *(c["page"] for c in item["checks"] if "page" in c)}
            self.assertTrue(pages & {"bare-board-a", "bare-board-b"}, name)
            socket = [c["read"] for c in item["checks"] if c.get("read", "").startswith("gi ")]
            seen += bool(socket)
            self.assertLessEqual(set(socket), {"gi " + item["read"]}, name)
        self.assertEqual(seen, 14)

    def test_every_projection_is_disclosed(self):
        disclosed = {p["placement_id"]: p["projection"] for p in self.report["projections"]}
        direct = {f"placement.switch-{n}" for n in (23, *spatial.LANES)}
        self.assertEqual({p["placement_id"] for p in self.report["placements"]} - set(disclosed), direct)
        for row in self.report["placements"]:
            if row["placement_id"] in disclosed:
                self.assertIn(f"Position: {disclosed[row['placement_id']]}.", self.devices[row["group"], row["address"]]["physical"]["notes"])

    def test_retained_pictures_and_reads_are_guarded(self):
        manuals = os.environ.get("PINMAME_MANUALS_ROOT")
        if not manuals:
            self.skipTest("PINMAME_MANUALS_ROOT not configured")
        spatial.verify_external(ROOT, curator.configured_root)
        folder = Path(manuals) / spatial.PICTURES[1]
        listed = load_json(folder / "sources.json")
        for page in self.seed["pages"].values():
            if page["image"]["root"] == "manuals":
                entry = listed[Path(page["image"]["path"]).name]
                self.assertEqual((entry["sha256"], entry["size"]), (page["image"]["sha256"], [page["image"]["width"], page["image"]["height"]]))
        with patch.object(spatial.placements, "check_manifest", side_effect=ValueError("changed")), self.assertRaisesRegex(RuntimeError, "manifest absent or changed"):
            spatial.verify_external(ROOT, curator.configured_root)


if __name__ == "__main__":
    unittest.main()

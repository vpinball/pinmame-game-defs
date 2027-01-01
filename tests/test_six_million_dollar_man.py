"""Bally Six Million Dollar Man (1978): identity, addresses, mechanisms, places and evidence."""

from __future__ import annotations

import copy
import json
import os
import re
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
import curate_six_million_dollar_man  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_six_million_dollar_man.CURATOR
MACHINE_ID = "bally.six-million-dollar-man.1977"
DEFINITION = ROOT / "machines/author-ready/bally/six-million-dollar-man-1977.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/six-million-dollar-man-1977-harness.json"
DRIVERS = {"smman", "smmanb", "smmanc", "smmand"}
SELF_TEST = {1: 13, 2: 7, 3: 6, 4: 8, 5: 9, 6: 10, 7: 11, 8: 12, 9: 14, 10: 15, 11: 1, 12: 17, 13: 18, 14: 19}
NO_CONTACT = {12, 13, 19, 30, 31, 33, 34}
NO_LAMP = {21, 41, 43, 47, 60, 63}
NO_LOAD = {2, 3, 4, 5, 20}
BACK_GLASS = {13, 14, 15, 27, 29, 30, 31, 45, 46, 61, 62}
EXTRAPOLATED = {
    "lamp.saucer-3000", "lamp.post-up", "lamp.credit-indicator", "gi.general-illumination", "switch.top-button-and-drop-target-rebound", "switch.tilt", "switch.outhole",
    "device.outhole-kicker", "device.free-ball-gate", *(f"switch.drop-target-{letter}" for letter in "abcde"),
}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class SixMillionDollarManTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "six-million-dollar-man-1977-spatial.json")
        cls.register_seed = load_json(SEEDS / "six-million-dollar-man-1977-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2165, "GrEke-ML8qN", "1138-E", 1978), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["smman"]["physical_compatibility"])
        self.assertEqual({"smmanb": [7] * 6}, {name: [item["width"] for item in row["display_overrides"]] for name, row in drivers.items() if "display_overrides" in row})
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/six-million-dollar-man-1977.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({-5} | NO_CONTACT | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual(set(), {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 64)) - {16, 32, 48}, set(self.lamps))
        self.assertEqual(NO_LAMP, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual(NO_LOAD, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 2, 3, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        connections = [row["wiring"]["drive_connection"] for row in used.values()]
        self.assertEqual(len(connections), len(set(connections)))
        self.assertEqual(54, len({row["wiring"]["driver_transistor"] for row in used.values()}))
        self.assertEqual(BACK_GLASS, {n for n, row in used.items() if row["spatial"]["status"] == "not_applicable"})

    def test_outputs_that_feed_two_bulbs(self) -> None:
        twice = {n: row for n, row in self.lamps.items() if row["physical"].get("quantity", 1) > 1}
        self.assertEqual({4, 20, 36, 52, 5, 10, 26, 42, 53}, set(twice))
        for lamp in (4, 20, 36, 52, 5):
            left, right = twice[lamp]["spatial"]["placements"]
            self.assertTrue(left["x"] < 0.35 and right["x"] > 0.55, lamp)
        for lamp in (10, 26, 42):
            saucer, bonus = twice[lamp]["spatial"]["placements"]
            self.assertTrue(saucer["y"] < 0.25 and bonus["y"] > 0.6, lamp)
        post = self.coils[13]["spatial"]["placements"][0]
        left, right = twice[53]["spatial"]["placements"]
        self.assertTrue(left["x"] < post["x"] < right["x"])
        self.assertIn("A5J2-21", self.lamps[11]["physical"]["notes"])

    def test_mechanisms(self) -> None:
        mechanisms = {row["id"]: row for row in self.definition["mechanisms"]}
        bank = mechanisms["mechanism.drop-target-bank"]
        self.assertEqual([self.switches[n]["id"] for n in (5, 4, 3, 2, 1)], bank["sensors"])
        self.assertEqual([self.coils[15]["id"]], bank["actuators"])
        depths = [self.switches[n]["spatial"]["placements"][0]["y"] for n in (5, 4, 3, 2, 1)]
        self.assertEqual(sorted(depths), depths)
        post = mechanisms["mechanism.play-more-post"]
        self.assertEqual([self.coils[n]["id"] for n in (13, 1)], post["actuators"])
        self.assertEqual([self.switches[n]["id"] for n in (29, 32, 25, 35)], post["sensors"])
        gate = mechanisms["mechanism.free-ball-gate"]
        self.assertEqual(([self.coils[17]["id"]], [self.switches[14]["id"]]), (gate["actuators"], gate["sensors"]))
        self.assertEqual({(32, 8), (32, 13), (29, 13), (25, 1), (35, 1), (37, 12), (36, 14), (38, 11), (39, 10), (40, 9)},
                         {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})

    def test_manual_decides_the_sides_that_the_table_swaps(self) -> None:
        place = lambda row: row["spatial"]["placements"][0]
        self.assertLess(place(self.switches[40])["x"], place(self.switches[39])["x"])
        self.assertGreater(place(self.switches[38])["y"], place(self.switches[40])["y"])
        self.assertLess(place(self.switches[21])["x"], place(self.switches[20])["x"])
        for switch, coil in ((40, 9), (39, 10), (38, 11)):
            self.assertEqual(place(self.switches[switch])["x"], place(self.coils[coil])["x"])

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({7: 3, 16: 2, 25: 2, 26: 2, 35: 2, 36: 2, 37: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        for switch, coil in ((36, 14), (37, 12)):
            rear, front = self.switches[switch]["spatial"]["placements"]
            self.assertTrue(rear["y"] < self.coils[coil]["spatial"]["placements"][0]["y"] < front["y"])
        self.assertIn("no processor", self.switches[-5]["physical"]["notes"])

    def test_six_player_displays(self) -> None:
        scores = {row["id"]: (row["segment_start"], row["width"]) for row in self.definition["displays"] if row["id"].endswith("-score")}
        self.assertEqual({f"display.player-{player}-score": (start, 6) for player, start in enumerate((2, 10, 18, 26, 50, 42), 1)}, scores)
        self.assertEqual(8, len(self.definition["displays"]))
        self.assertIn("player 6's display", self.coils[20]["physical"]["notes"])

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((33, 33), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(33, len({(point["x"], point["y"]) for point in points}))
        self.assertEqual([16, 12, 3], [self.lighting[n]["physical"]["quantity"] for n in (2, 3, 4)])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(122, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_places_outside_the_controls_state_their_figures(self) -> None:
        register = CURATOR.load_register(self.spatial)
        report = load_json(ROOT / "reports/spatial/bally/six-million-dollar-man-1977.json")
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        placed = {point["id"]: row["id"] for row in rows for point in row["spatial"].get("placements", [])}
        self.assertEqual(EXTRAPOLATED, {placed[name] for name in report["extrapolated_placements"]})
        changed = copy.deepcopy(self.definition)
        lamp = by_address(changed, "outputs", "pinmame.output.lamp")[59]
        lamp["physical"]["notes"] = lamp["physical"]["notes"].replace("0.0033 apart", "0.0023 apart")
        with self.assertRaisesRegex(register_curator.CuratorError, "does not state"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.14"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.7), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.six-million-dollar-man.xenonph-2.1"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[14]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_six_million_dollar_man.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/six-million-dollar-man-1977/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "six-million-dollar-man-1977/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "smman"))
        seed = SEEDS / "six-million-dollar-man-1977-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [13, 8]]
        self.assertTrue(claims)
        claims[0]["coils"] = [13, 14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

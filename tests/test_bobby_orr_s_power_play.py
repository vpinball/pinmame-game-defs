"""Bally Bobby Orr's Power Play (1978): identity, addresses, mechanisms, places and evidence."""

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
import curate_bobby_orr_s_power_play  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_bobby_orr_s_power_play.CURATOR
MACHINE_ID = "bally.bobby-orr-s-power-play.1977"
DEFINITION = ROOT / "machines/author-ready/bally/bobby-orr-s-power-play-1977.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/bobby-orr-s-power-play-1977-harness.json"
DRIVERS = {"pwerplay", "pwerplab", "pwerplac"}
SELF_TEST = {1: 7, 2: 6, 3: 8, 4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 9, 10: 10, 11: 11, 12: 13, 13: 15, 14: 12, 15: 14, 16: 17, 17: 18, 18: 19}
NO_LAMP = {9, 10, 12, 22, 24, 28, 38, 40, 51, 54, 56}
BACK_GLASS = {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62, 63}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class PowerPlayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "bobby-orr-s-power-play-1977-spatial.json")
        cls.register_seed = load_json(SEEDS / "bobby-orr-s-power-play-1977-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1858, "G4en0-MJ5vB", "1120-E", 1978), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["pwerplay"]["physical_compatibility"])
        self.assertFalse(any("display_overrides" in row for row in drivers.values()))
        self.assertIn("not run here", drivers["pwerplac"]["variant_notes"])
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/bobby-orr-s-power-play-1977.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({-5, 12, 13, 14, 15, 31} | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({24}, {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 64)) - {16, 32, 48}, set(self.lamps))
        self.assertEqual(NO_LAMP, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual({20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 2, 3, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        connections = [row["wiring"]["drive_connection"] for row in used.values()]
        self.assertEqual(len(connections), len(set(connections)))
        self.assertEqual(49, len({row["wiring"]["driver_transistor"] for row in used.values()}))
        self.assertEqual(BACK_GLASS, {n for n, row in used.items() if row["spatial"]["status"] == "not_applicable"})

    def test_lamps_under_buttons_and_bumpers(self) -> None:
        def points(row: dict) -> list[tuple[float, float]]:
            return sorted((p["x"], p["y"]) for p in row["spatial"]["placements"])

        self.assertEqual({20: 2, 26: 2, 42: 2, 52: 2}, {n: row["physical"]["quantity"] for n, row in self.lamps.items() if row["physical"].get("quantity", 1) > 1})
        for lamp, switches in {20: (29, 34), 4: (4,), 52: (30, 35), 36: (5,), 42: (39, 40), 58: (38,)}.items():
            self.assertEqual(sorted(p for n in switches for p in points(self.switches[n])), points(self.lamps[lamp]), lamp)
        left, right = points(self.lamps[26])
        post = points(self.coils[17])[0]
        self.assertTrue(left[0] < post[0] < right[0])

    def test_post_and_drop_targets(self) -> None:
        mechanisms = {row["id"]: row for row in self.definition["mechanisms"]}
        post = mechanisms["mechanism.play-more-post"]
        self.assertEqual([self.coils[17]["id"], self.coils[1]["id"]], post["actuators"])
        self.assertEqual([self.switches[n]["id"] for n in (33, 25, 1)], post["sensors"])
        self.assertIn("stays up by itself", post["behavior"])
        for side, numbers, coil in (("left", (24, 23, 22, 21), 13), ("right", (20, 19, 18, 17), 15)):
            bank = mechanisms[f"mechanism.{side}-drop-target-bank"]
            self.assertEqual([self.switches[n]["id"] for n in numbers], bank["sensors"])
            self.assertEqual([self.coils[coil]["id"]], bank["actuators"])
            depths = [self.switches[n]["spatial"]["placements"][0]["y"] for n in numbers]
            self.assertEqual(sorted(depths), depths)
        self.assertEqual({(32, 8), (33, 17), (25, 1), (1, 1), (37, 12), (36, 14), (38, 11), (39, 10), (40, 9)},
                         {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({1: 2, 3: 2, 7: 3, 16: 2, 25: 2, 33: 2, 36: 2, 37: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        for switch, coil in ((36, 14), (37, 12)):
            rear, front = self.switches[switch]["spatial"]["placements"]
            self.assertTrue(rear["y"] < self.coils[coil]["spatial"]["placements"][0]["y"] < front["y"])
        self.assertEqual("switch.top-saucer", self.switches[32]["id"])
        self.assertEqual("switch.top-rollover-button-and-center-target", self.switches[33]["id"])

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((25, 25), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(25, len({(point["x"], point["y"]) for point in points}))
        self.assertEqual([15, 16, 3], [self.lighting[n]["physical"]["quantity"] for n in (2, 3, 4)])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(96, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.27"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.7), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.bobby-orr-s-power-play.bord-1.01"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[27]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_bobby_orr_s_power_play.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/bobby-orr-s-power-play-1977/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "bobby-orr-s-power-play-1977/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "pwerplay"))
        seed = SEEDS / "bobby-orr-s-power-play-1977-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [1]]
        self.assertTrue(claims)
        claims[0]["coils"] = [14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

"""Bally Space Invaders (1980): identity, addresses, mechanisms, places and evidence."""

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
import curate_space_invaders  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_space_invaders.CURATOR
MACHINE_ID = "bally.space-invaders.1980"
DEFINITION = ROOT / "machines/author-ready/bally/space-invaders-1980.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/space-invaders-1980-harness.json"
DRIVERS = {"spaceinv", "spaceinb"}
SELF_TEST = {1: 7, 2: 6, 3: 14, 4: 15, 5: 11, 6: 12, 7: 13, 8: 8, 9: 9, 10: 18, 11: 19}
EXTRAPOLATED = {"lamp.credit-indicator", "switch.left-outlane", "switch.collect-bonus-rollover", "switch.outhole", "device.outhole-kicker", "gi.general-illumination"}
FRAME = {65, 66, 67, 68, 81, 82, 83, 84, 97, 98, 99, 100, 113, 114, 115, 116}
CREATURE = {69, 70, 86, 101, 102, 117, 118}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class SpaceInvadersTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "space-invaders-1980-spatial.json")
        cls.register_seed = load_json(SEEDS / "space-invaders-1980-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2252, "G42PX-MyNXo", "1178-E", 1980), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["spaceinv"]["physical_compatibility"])
        self.assertNotIn("display_overrides", drivers["spaceinv"])
        self.assertEqual([(1, 7), (9, 7), (17, 7), (25, 7)], [(row["segment_start"], row["width"]) for row in drivers["spaceinb"]["display_overrides"]])
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/space-invaders-1980.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({12, 13, 14} | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({"used"}, {row["availability"] for row in self.dips.values()})
        self.assertEqual(set(range(1, 128)) - {16, 32, 48, 64, 80, 96, 112}, set(self.lamps))
        self.assertEqual({31} | {n for n in range(65, 128) if n % 16} - FRAME - CREATURE, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual({1, 2, 3, 4, 5, 10, 17, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 2, 3, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        connections = [row["wiring"]["drive_connection"] for row in used.values()]
        self.assertEqual(len(connections), len(set(connections)))
        self.assertEqual(len(used), len({row["wiring"]["driver_transistor"] for row in used.values()}))
        self.assertEqual({11, 13, 27, 29, 45, 61} | FRAME | CREATURE, {n for n, row in used.items() if row["spatial"]["status"] == "not_applicable"})
        self.assertEqual("lamp.same-player-shoots-again", self.lamps[43]["id"])
        for n, pin in ((1, "A5J1-18"), (24, "A5J1-6"), (26, "A5J1-11"), (28, "A5J1-12"), (44, "A5J3-24"), (63, "A5J2-1"), (65, "A9J2-7"), (118, "A9J3-14")):
            self.assertEqual(pin, self.lamps[n]["wiring"]["drive_connection"])

    def test_back_glass_lamps_light_two_bulbs_each(self) -> None:
        self.assertEqual({2}, {self.lamps[n]["physical"]["quantity"] for n in FRAME | CREATURE})
        sides = {}
        for n in FRAME:
            for side, number in re.findall(r"(left|top|right|bottom) (\d)", self.lamps[n]["label"]):
                sides.setdefault(side, []).append(int(number))
        self.assertEqual({side: list(range(1, 9)) for side in ("left", "top", "right", "bottom")}, {side: sorted(numbers) for side, numbers in sides.items()})
        self.assertEqual({1, 2, 3, 5, 6, 7, 8}, {int(re.search(r"light (\d)", self.lamps[n]["label"])[1]) for n in CREATURE})

    def test_lamps_with_two_inserts(self) -> None:
        self.assertEqual({20, 36, 52}, {n for n, row in self.lamps.items() if len(row["spatial"].get("placements", [])) == 2})
        row = [self.lamps[n]["spatial"]["placements"][0] for n in (12, 4, 20, 36, 52, 6)]
        self.assertEqual(sorted(point["x"] for point in row), [point["x"] for point in row])
        self.assertLess(max(point["y"] for point in row) - min(point["y"] for point in row), 0.02)
        column = [self.lamps[n]["spatial"]["placements"][-1] for n in (20, 36, 52, 51)]
        self.assertEqual(sorted((point["y"] for point in column), reverse=True), [point["y"] for point in column])

    def test_arrows_and_hoop_specials_follow_the_printed_names(self) -> None:
        point = lambda n: self.lamps[n]["spatial"]["placements"][0]  # noqa: E731
        self.assertGreater(point(24)["y"], point(26)["y"])
        self.assertGreater(point(28)["x"], point(44)["x"])
        across = [point(n)["x"] for n in (7, 23, 39, 55)]
        self.assertEqual(sorted(across), across)
        depths = [point(n)["y"] for n in (1, 17, 33, 49, 2, 18, 34, 50, 3, 19, 35)]
        self.assertEqual(sorted(depths, reverse=True), depths)

    def test_lanes_and_targets_stand_beside_their_lamps(self) -> None:
        for switch, lamp in {24: 22, 23: 38, 22: 54, 28: 56, 27: 40, 29: 63, 26: 47, 21: 7, 20: 23, 19: 39, 18: 55, 17: 8}.items():
            contact, light = self.switches[switch]["spatial"]["placements"][0], self.lamps[lamp]["spatial"]["placements"][0]
            self.assertLess(abs(contact["x"] - light["x"]) + abs(contact["y"] - light["y"]), 0.1, switch)
        left = [self.switches[n]["spatial"]["placements"][0]["x"] for n in (30, 29, 28)]
        right = [self.switches[n]["spatial"]["placements"][0]["x"] for n in (27, 26, 25)]
        self.assertEqual(sorted(left + right), left + right)

    def test_coil_answers(self) -> None:
        pairs = {38: 13, 39: 12, 40: 11, 36: 15, 37: 14, 1: 8, 31: 9}
        self.assertEqual(set(pairs.items()), {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})
        for switch, coil in {38: 13, 39: 12, 40: 11, 2: 8, 34: 9, 8: 7}.items():
            self.assertEqual([(p["x"], p["y"]) for p in self.switches[switch]["spatial"]["placements"]], [(p["x"], p["y"]) for p in self.coils[coil]["spatial"]["placements"]])
        chamber = {row["id"]: row for row in self.definition["mechanisms"]}["mechanism.clone-chamber"]
        self.assertEqual(([], [self.switches[15]["id"]]), (chamber["actuators"], chamber["sensors"]))

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({5: 9, 7: 3, 16: 2, 32: 2, 36: 2, 37: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        self.assertEqual(9, len(self.switches[5]["spatial"]["placements"]))
        self.assertEqual("not_applicable", self.switches[7]["spatial"]["status"])
        for switch, coil in {36: 15, 37: 14}.items():
            rear, front = self.switches[switch]["spatial"]["placements"]
            self.assertTrue(rear["y"] < self.coils[coil]["spatial"]["placements"][0]["y"] < front["y"])

    def test_each_flipper_output_moves_two_flippers(self) -> None:
        for coil, contact in {46: 33, 48: 35}.items():
            lower, upper = self.coils[coil]["spatial"]["placements"]
            self.assertGreater(lower["y"], upper["y"])
            small = self.switches[contact]["spatial"]["placements"][0]
            self.assertEqual((upper["x"], upper["y"]), (small["x"], small["y"]))

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((34, 34), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(34, len({(point["x"], point["y"]) for point in points}))
        self.assertEqual([None, None, 3], [self.lighting[n]["physical"].get("quantity") for n in (2, 3, 4)])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(129, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_places_outside_the_controls_state_their_figures(self) -> None:
        register = CURATOR.load_register(self.spatial)
        report = load_json(ROOT / "reports/spatial/bally/space-invaders-1980.json")
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        placed = {point["id"]: row["id"] for row in rows for point in row["spatial"].get("placements", [])}
        self.assertEqual(EXTRAPOLATED, {placed[name] for name in report["extrapolated_placements"]})
        changed = copy.deepcopy(self.definition)
        lamp = by_address(changed, "outputs", "pinmame.output.lamp")[59]
        lamp["physical"]["notes"] = lamp["physical"]["notes"].replace("0.0044 apart", "0.0043 apart")
        with self.assertRaisesRegex(register_curator.CuratorError, "lamp.credit-indicator does not state"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.23"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.55), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.space-invaders.arconovum"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[23]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_space_invaders.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/space-invaders-1980/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 1257, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1904, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "space-invaders-1980/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "spaceinv"))
        seed = SEEDS / "space-invaders-1980-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [9, 18]]
        self.assertTrue(claims)
        claims[0]["coils"] = [14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

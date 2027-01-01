"""Gottlieb Gold Wings (1986): identity, addresses, mechanisms, places and evidence."""

from __future__ import annotations

import copy
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import curate_gold_wings  # noqa: E402
import gts80b_runtime_summary as summary_tool  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_gold_wings.CURATOR
MACHINE_ID = "gottlieb.gold-wings.1986"
DEFINITION = ROOT / "machines/author-ready/gottlieb/gold-wings-1986.json"
SEEDS = ROOT / "tools/seeds/gottlieb"
RUNTIME = ROOT / "evidence/runtime/gts80/gold-wings-1986-harness.json"
DRIVERS = {"goldwing", "goldwgfp", "gldwingg", "gldwggfp", "gldwingf", "gldwgffp"}
PLAYBOARD = {30, *range(40, 47), *range(50, 58), *range(60, 67), *range(70, 77)}
CABINET = {7, 17, 27, 37, 47}
FLASHERS = set(range(14, 20))
TWO_BULBS = FLASHERS | {47, 51}
NOT_LAMPS = {0, 1, 2, 4, 12, 13}
UNFITTED = {48, 49, 50}
DOMES = {2: 2, 5: 2, 6: 1}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class GoldWingsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "gold-wings-1986-spatial.json")
        cls.register_seed = load_json(SEEDS / "gold-wings-1986-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.direct = by_address(cls.definition, "outputs", "physical.output.direct")
        cls.chaser = by_address(cls.definition, "outputs", "physical.output.direct-lamp")
        cls.lighting = by_address(cls.definition, "outputs", "pinmame.output.gi")[0]

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1043, "G5WXd-MJrER", "707", 1986), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual({None, "goldwing"}, {row.get("clone_of") for row in drivers.values()})
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/gottlieb/gold-wings-1986.json").exists())
        self.assertEqual([(0, 20), (20, 20)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])

    def test_every_address_has_a_disposition(self) -> None:
        matrix = {10 * strobe + ret for strobe in range(8) for ret in range(8)}
        self.assertEqual(set(range(-8, 0)) | matrix | set(range(111, 119)), set(self.switches))
        used = {n for n, row in self.switches.items() if row["availability"] == "used"}
        self.assertEqual(PLAYBOARD | CABINET | {-1, 6, 16, 112, 114}, used)
        self.assertEqual(PLAYBOARD, {n for n, row in self.switches.items() if row["spatial"]["status"] == "validated"})
        self.assertEqual({-1}, {n for n, row in self.switches.items() if row.get("normally_closed")})
        self.assertEqual(set(range(1, 43)), set(self.dips))
        self.assertEqual(set(range(34, 43)), {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 12)) | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual({3, 4, 7}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(64)), set(self.lamps))
        self.assertEqual(UNFITTED | {61, 62, 63}, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual((set(range(1, 11)), set(range(1, 13))), (set(self.direct), set(self.chaser)))

    def test_matrix_notes_state_the_printed_wire(self) -> None:
        excerpt = (ROOT / f"evidence/excerpts/{MACHINE_ID}/switch-matrix.md").read_text(encoding="utf-8")
        self.assertIn("| 30 | KICKING RUBBER | (no box) |", excerpt)
        self.assertIn("prints no wire number", self.switches[30]["physical"]["notes"])
        for n in PLAYBOARD - {30}:
            wire = self.switches[n]["physical"]["notes"].split("Matrix wire ")[1][:3]
            self.assertRegex(excerpt, rf"\| {n} \| [^|]+ \| {wire} \|")

    def test_lamp_wiring_follows_the_driver_board(self) -> None:
        excerpt = (ROOT / f"evidence/excerpts/{MACHINE_ID}/driver-board.md").read_text(encoding="utf-8")
        for n in range(52):
            wiring = self.lamps[n]["wiring"]
            row = next(line for line in excerpt.splitlines() if line.startswith(f"| L{n} |"))
            self.assertIn(f"| {wiring['driver_transistor']} | {wiring['drive_connection']}", row)
            self.assertTrue(wiring["driver_transistor"].startswith(f"Q{n + 1} "))
        self.assertEqual(52, len({self.lamps[n]["wiring"]["drive_connection"] for n in range(52)}))
        self.assertEqual(UNFITTED, {n for n in range(52) if "drive_wire" not in self.lamps[n]["wiring"]})

    def test_lamp_outputs_that_are_no_lamps(self) -> None:
        fitted = set(range(52)) - UNFITTED
        self.assertEqual(NOT_LAMPS, {n for n in fitted if self.lamps[n]["kind"] not in ("lamp", "flasher")})
        self.assertEqual(FLASHERS, {n for n, row in self.lamps.items() if row["kind"] == "flasher"})
        self.assertEqual(["relay", "relay", "relay", "coil", "relay"], [self.lamps[n]["kind"] for n in (0, 1, 2, 12, 13)])
        self.assertEqual(TWO_BULBS, {n for n in fitted - NOT_LAMPS if self.lamps[n]["physical"]["quantity"] == 2})
        for n in fitted - NOT_LAMPS:
            self.assertEqual(self.lamps[n]["physical"]["quantity"], len(points(self.lamps[n])), n)

    def test_solenoid_outputs_that_work_lamps(self) -> None:
        self.assertEqual(DOMES, {n: len(points(row)) for n, row in self.coils.items() if row["kind"] == "flasher"})
        self.assertEqual({1: "5195", 8: "5195", 9: "5195"}, {n: row["physical"]["part_number"] for n, row in self.coils.items() if row["kind"] == "coil" and row["availability"] == "used"})

    def test_targets_and_lanes_stand_beside_their_lamps(self) -> None:
        spots = {60: 25, 70: 26, 51: 27, 61: 28, 71: 29, 52: 30, 62: 31, 72: 32}
        for switch, lamp in {**spots, 53: 44, 63: 45, 73: 46}.items():
            (x, y), (lx, ly) = points(self.switches[switch])[0], points(self.lamps[lamp])[0]
            self.assertLess(abs(x - lx) + abs(y - ly), 0.09, switch)
        for axis, slot in ((0, (60, 70)), (0, (51, 61, 71)), (1, (52, 62, 72))):
            for row in ([points(self.switches[n])[0][axis] for n in slot], [points(self.lamps[spots[n]])[0][axis] for n in slot]):
                self.assertEqual(sorted(row), row)
        lanes = [points(self.switches[n])[0][0] for n in (53, 63, 73)]
        self.assertEqual(sorted(lanes), lanes)

    def test_vertical_loop_values_rise_toward_the_loop(self) -> None:
        values = [points(self.lamps[n])[0][1] for n in range(5, 10)]
        self.assertEqual(sorted(values, reverse=True), values)
        entrance = points(self.switches[44])[0]
        self.assertTrue(all(x > entrance[0] for x, _ in points(self.switches[54])))

    def test_loop_lamps_are_opposites(self) -> None:
        pairs = [row for row in self.definition["relationships"] if row["kind"] == "inverted" and row["source"] == self.lamps[47]["id"]]
        self.assertEqual([self.lamps[51]["id"]], [row["destination"] for row in pairs])
        for n in (47, 51):
            self.assertLess(points(self.lamps[n])[0][0], points(self.lamps[n])[1][0])

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({54: 2, 55: 5, 57: 3, 75: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        self.assertEqual([points(self.direct[n])[0] for n in (7, 8, 9, 10, 6)], points(self.switches[55]))
        self.assertEqual(points(self.direct[5]), points(self.switches[30]))
        self.assertEqual(points(self.direct[4]), points(self.switches[76]))

    def test_coils_without_an_output_depend_on_relay_q(self) -> None:
        gated = {relay: {row["destination"] for row in self.definition["relationships"] if row["kind"] == "relay_gated" and row["source"] == self.lamps[relay]["id"]} for relay in (0, 13)}
        self.assertEqual({row["id"] for row in self.direct.values()}, gated[0])
        self.assertEqual({self.chaser[n]["id"] for n in range(6, 13)}, gated[13])
        for row in [*self.direct.values(), *self.chaser.values()]:
            self.assertEqual([], row["aliases"])
            self.assertIn("No driver and no PinMAME address belong to it", row["physical"]["notes"])

    def test_chaser_windows_lie_one_behind_the_other(self) -> None:
        centres = []
        for n in range(1, 6):
            left, right = points(self.chaser[n])
            self.assertLess(left[0], right[0])
            centres.append((left[1] + right[1]) / 2)
        self.assertEqual(sorted(centres, reverse=True), centres)
        self.assertEqual({"cabinet_or_service"}, {self.chaser[n]["spatial"]["reason"] for n in range(6, 13)})

    def test_playboard_lighting_counts_every_bulb_once(self) -> None:
        self.assertEqual((12, 12), (len(set(points(self.lighting))), self.lighting["physical"]["quantity"]))
        self.assertLess(set(points(self.switches[55])[:4]), set(points(self.lighting)))

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(114, len(register["positions"]))
        self.assertEqual(set(), {name for name, row in register["positions"].items() if not row["enclosed"]})
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_cameras_confirm_the_drawn_domes(self) -> None:
        register = CURATOR.load_register(self.spatial)
        for name in curate_gold_wings.DOMES:
            self.assertEqual("manual-drawing", register["positions"][name]["page"])
            self.assertGreaterEqual(len({check["page"] for check in register["positions"][name]["checks"]}), 4, name)
        part = "dome-blue-202388"
        cameras = CURATOR.load_cameras()
        photo, read = next(iter(cameras["parts"][part]["reads"].items()))
        moved = copy.deepcopy(cameras)
        moved["photos"][photo]["reads"][read][0] += 150
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(copy.deepcopy(self.register_seed), self.spatial, moved)
        dropped = copy.deepcopy(cameras)
        dropped["parts"] = {key: row for key, row in dropped["parts"].items() if row["object"] != "dome-blue"}
        with self.assertRaisesRegex(register_curator.CuratorError, "no photograph checks dome-blue"):
            CURATOR.evaluate_register(copy.deepcopy(self.register_seed), self.spatial, dropped)

    def test_drawn_dome_that_moves_is_refused(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        moved["pages"]["manual-drawing"]["reads"]["dome-red-left"]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["top-rollover-2"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.55), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.gold-wings.versins77"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[52]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_gold_wings.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        for folder in ("owner-pictures-2027-01-01", "ipdb-2027-01-01", "sound-dip-scan-2027-01-01", "manual-drawing"):
            manifest_tool.check_manifest(Path(roots["review_artifacts"]) / "gold-wings-1986" / folder, "goldwing")
        extracted = Path(roots["vpx_sources"]) / "gottlieb/gold-wings-1986/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "gold-wings-1986/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "goldwing"))
        seed = SEEDS / "gold-wings-1986-runtime.json"
        arguments = ["gts80b_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        for change in (
            lambda claims: next(claim for claim in claims["steps"] if claim.get("coils") == [2, 5]).update(coils=[5]),
            lambda claims: claims["switch_test"]["numbers"].append(6),
            lambda claims: claims["lamp_test"]["numbers"].reverse(),
        ):
            false_claim = load_json(seed)
            change(false_claim)
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.check_claims(false_claim, summary_tool.load_runs(false_claim, folder))


if __name__ == "__main__":
    unittest.main()

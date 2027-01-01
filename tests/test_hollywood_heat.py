"""Gottlieb Hollywood Heat (1986): identity, addresses, mechanisms, places and evidence."""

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
import curate_hollywood_heat  # noqa: E402
import gts80b_runtime_summary as summary_tool  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_hollywood_heat.CURATOR
MACHINE_ID = "gottlieb.hollywood-heat.1986"
DEFINITION = ROOT / "machines/author-ready/gottlieb/hollywood-heat-1986.json"
SEEDS = ROOT / "tools/seeds/gottlieb"
RUNTIME = ROOT / "evidence/runtime/gts80/hollywood-heat-1986-harness.json"
DRIVERS = {"hlywoodh", "hlywdhfp", "hlywodhg", "hlywhgfp", "hlywodhf", "hlywhffp"}
PLAYBOARD = {30, 31, 32, *range(40, 47), *range(50, 58), *range(60, 67), *range(70, 77)}
CABINET = {7, 17, 27, 37, 47}
TWO_BULBS = {13, 14, 15, 16, 19, 23, 47}
NOT_LAMPS = {0, 1, 2, 4, 12}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class HollywoodHeatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "hollywood-heat-1986-spatial.json")
        cls.register_seed = load_json(SEEDS / "hollywood-heat-1986-photo-register.json")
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
        self.assertEqual((MACHINE_ID, 1219, "G5B9Z-MLBjW", "703", 1986), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual({None, "hlywoodh"}, {row.get("clone_of") for row in drivers.values()})
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/gottlieb/hollywood-heat-1986.json").exists())
        self.assertEqual([(0, 20), (20, 20)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])

    def test_every_address_has_a_disposition(self) -> None:
        matrix = {10 * strobe + ret for strobe in range(8) for ret in range(8)}
        self.assertEqual(set(range(-8, 0)) | matrix | set(range(111, 119)), set(self.switches))
        used = {n for n, row in self.switches.items() if row["availability"] == "used"}
        self.assertEqual(PLAYBOARD | CABINET | {-1, 6, 16, 112, 114}, used)
        self.assertEqual(PLAYBOARD, {n for n, row in self.switches.items() if row["spatial"]["status"] == "validated"})
        self.assertEqual({-1}, {n for n, row in self.switches.items() if row.get("normally_closed")})
        self.assertEqual(set(range(1, 43)), set(self.dips))
        self.assertEqual({8} | set(range(34, 43)), {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 12)) | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual({3}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(64)), set(self.lamps))
        self.assertEqual({51, 61, 62, 63}, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual((set(range(1, 10)), set(range(1, 11))), (set(self.direct), set(self.chaser)))

    def test_matrix_notes_state_the_printed_wire(self) -> None:
        excerpt = (ROOT / f"evidence/excerpts/{MACHINE_ID}/switch-matrix.md").read_text(encoding="utf-8")
        for n in PLAYBOARD:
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
        self.assertNotIn("drive_wire", self.lamps[51]["wiring"])

    def test_lamp_outputs_that_are_no_lamps(self) -> None:
        self.assertEqual(NOT_LAMPS, {n for n in range(51) if self.lamps[n]["kind"] not in ("lamp", "flasher")})
        self.assertEqual({13, 14, 15, 16}, {n for n, row in self.lamps.items() if row["kind"] == "flasher"})
        self.assertEqual(["coil", "coil"], [self.lamps[n]["kind"] for n in (2, 12)])
        self.assertEqual(TWO_BULBS, {n for n in range(51) if n not in NOT_LAMPS and self.lamps[n]["physical"]["quantity"] == 2})
        for n in set(range(51)) - NOT_LAMPS:
            self.assertEqual(self.lamps[n]["physical"]["quantity"], len(points(self.lamps[n])), n)

    def test_heat_arc_runs_from_left_to_right(self) -> None:
        arc = sorted((x, n) for n in (14, 15, 16) for x, _ in points(self.lamps[n]))
        self.assertEqual([14, 15, 16, 14, 15, 16], [n for _, n in arc])
        letters = [points(self.lamps[n])[0] for n in range(37, 44)]
        self.assertEqual(sorted(letters[:3]), letters[:3])
        self.assertEqual(sorted(y for _, y in letters[2:]), [y for _, y in letters[2:]])

    def test_targets_and_lanes_stand_beside_their_lamps(self) -> None:
        for switch, lamp in {42: 48, 52: 49, 62: 50, 43: 20, 53: 21, 63: 22, 44: 24, 54: 25, 64: 26}.items():
            (x, y), (lx, ly) = points(self.switches[switch])[0], points(self.lamps[lamp])[0]
            self.assertLess(abs(x - lx) + abs(y - ly), 0.07, switch)
        for contact, lamp in zip(points(self.switches[73]), points(self.lamps[23])):
            self.assertLess(abs(contact[0] - lamp[0]) + abs(contact[1] - lamp[1]), 0.08)
        lanes = [points(self.switches[n])[0][0] for n in (45, 55, 65, 75)]
        self.assertEqual(sorted(lanes), lanes)

    def test_trip_coils_drop_the_same_target_of_both_banks(self) -> None:
        for coil, targets in ((self.lamps[2], (40, 41)), (self.coils[4], (50, 51)), (self.coils[7], (60, 61))):
            self.assertEqual([points(self.switches[n])[0] for n in targets], points(coil))
            self.assertEqual(("19508", 2), (coil["physical"]["part_number"], coil["physical"]["quantity"]))
        self.assertEqual(points(self.switches[50]), points(self.coils[5]))
        self.assertEqual(points(self.switches[51]), points(self.coils[6]))
        mechanisms = {row["id"]: row for row in self.definition["mechanisms"]}
        self.assertEqual({self.lamps[2]["id"], self.coils[4]["id"], self.coils[7]["id"]}, set(mechanisms["mechanism.in-sync-trips"]["actuators"]))

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({32: 5, 57: 3, 73: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        kickers = [points(self.direct[n])[0] for n in (1, 2, 3, 4)]
        self.assertEqual(kickers, points(self.switches[32])[:4])
        self.assertEqual(5, len(points(self.switches[32])))

    def test_coils_without_an_output_depend_on_relay_q(self) -> None:
        gated = {row["destination"] for row in self.definition["relationships"] if row["kind"] == "relay_gated" and row["source"] == self.lamps[0]["id"]}
        self.assertEqual({row["id"] for row in self.direct.values()}, gated)
        for row in [*self.direct.values(), *self.chaser.values()]:
            self.assertEqual([], row["aliases"])
            self.assertIn("No driver and no PinMAME address belong to it", row["physical"]["notes"])
        left = [points(self.direct[n])[0] for n in (5, 6)]
        right = [points(self.direct[n])[0] for n in (7, 8)]
        self.assertTrue(all(a[0] < b[0] for a, b in zip(left, right)))

    def test_chaser_lamps_form_a_ring_and_a_lane(self) -> None:
        bumper = points(self.switches[30])[0]
        for n, row in self.chaser.items():
            ring, lane = points(row)
            self.assertLess(((ring[0] - bumper[0]) * 952) ** 2 + ((ring[1] - bumper[1]) * 1974) ** 2, 215**2, n)
            self.assertEqual(n <= 6, lane[0] > 0.5)

    def test_playboard_lighting_counts_every_bulb_once(self) -> None:
        self.assertEqual((13, 13), (len(set(points(self.lighting))), self.lighting["physical"]["quantity"]))
        self.assertIn(points(self.switches[46])[0], points(self.lighting))
        self.assertIn(points(self.switches[30])[0], points(self.lighting))

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(125, len(register["positions"]))
        self.assertEqual({"ball-release"}, {name for name, row in register["positions"].items() if not row["enclosed"]})
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_place_outside_the_controls_states_its_figures(self) -> None:
        register = CURATOR.load_register(self.spatial)
        report = load_json(ROOT / "reports/spatial/gottlieb/hollywood-heat-1986.json")
        self.assertEqual(["coil.ball-release.ball-release"], list(report["extrapolated_placements"]))
        changed = copy.deepcopy(self.definition)
        coil = by_address(changed, "outputs", "pinmame.output.lamp")[12]
        coil["physical"]["notes"] = coil["physical"]["notes"].replace("0.0014 apart", "0.0013 apart")
        with self.assertRaisesRegex(register_curator.CuratorError, "coil.ball-release does not state"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["rollover-2"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.55), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.hollywood-heat.borgdog"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[52]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_hollywood_heat.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        for folder in ("pinside", "ipdb", "sound-dip-scan"):
            manifest_tool.check_manifest(Path(roots["review_artifacts"]) / "hollywood-heat-1986" / folder, "hlywoodh")
        extracted = Path(roots["vpx_sources"]) / "gottlieb/hollywood-heat-1986/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "hollywood-heat-1986/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "hlywoodh"))
        seed = SEEDS / "hollywood-heat-1986-runtime.json"
        arguments = ["gts80b_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        for change in (
            lambda claims: next(claim for claim in claims["steps"] if claim.get("coils") == [5, 6]).update(coils=[6]),
            lambda claims: claims["switch_test"]["numbers"].append(77),
            lambda claims: claims["lamp_test"]["numbers"].reverse(),
        ):
            false_claim = load_json(seed)
            change(false_claim)
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.check_claims(false_claim, summary_tool.load_runs(false_claim, folder))


if __name__ == "__main__":
    unittest.main()

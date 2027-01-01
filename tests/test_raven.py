"""Gottlieb Raven (1986): identity, addresses, mechanisms, places and evidence."""

from __future__ import annotations

import copy
import math
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import curate_raven  # noqa: E402
import gts80b_runtime_summary as summary_tool  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_raven.CURATOR
MACHINE_ID = "gottlieb.raven.1986"
DEFINITION = ROOT / "machines/author-ready/gottlieb/raven-1986.json"
SEEDS = ROOT / "tools/seeds/gottlieb"
RUNTIME = ROOT / "evidence/runtime/gts80/raven-1986-harness.json"
DRIVERS = {"raven", "ravena", "ravenfp", "raveng", "ravengfp", "ravenafp"}
PLAYBOARD = {*range(40, 47), *range(50, 56), 57, *range(60, 66), 67, *range(70, 77)}
CABINET = {7, 17, 27, 37, 47}
NOT_LAMPS = {0, 1, 2, 4, 12, 13, 14, 15, 16}
# Contact, reset coil, trip output and lamp of each single rollover target.
SNIPERS = {44: (1, 12, 17), 54: (2, 13, 18), 64: (5, 14, 19), 74: (6, 15, 20)}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class RavenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "raven-1986-spatial.json")
        cls.register_seed = load_json(SEEDS / "raven-1986-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.direct = by_address(cls.definition, "outputs", "physical.output.direct")
        cls.uncontrolled = by_address(cls.definition, "outputs", "physical.output.direct-lamp")
        cls.lighting = by_address(cls.definition, "outputs", "pinmame.output.gi")[0]

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1922, "GrJWP-MJ7N1", "702", 1986), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual({None, "raven"}, {row.get("clone_of") for row in drivers.values()})
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/gottlieb/raven-1986.json").exists())
        self.assertEqual([(0, 20), (20, 20)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])

    def test_every_address_has_a_disposition(self) -> None:
        matrix = {10 * strobe + ret for strobe in range(8) for ret in range(8)}
        self.assertEqual(set(range(-8, 0)) | matrix | set(range(111, 119)), set(self.switches))
        used = {n for n, row in self.switches.items() if row["availability"] == "used"}
        self.assertEqual(PLAYBOARD | CABINET | {-1, 6, 16, 112, 114}, used)
        self.assertEqual(PLAYBOARD, {n for n, row in self.switches.items() if row["spatial"]["status"] == "validated"})
        self.assertEqual({-1}, {n for n, row in self.switches.items() if row.get("normally_closed")})
        self.assertEqual(set(range(1, 43)), set(self.dips))
        self.assertEqual({8} | set(range(34, 42)), {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 12)) | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual({3}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(64)), set(self.lamps))
        self.assertEqual({48, 49, 50, 61, 62, 63}, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual((set(range(1, 9)), set(range(1, 12))), (set(self.direct), set(self.uncontrolled)))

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
        self.assertEqual({48, 49, 50}, {n for n in range(52) if "drive_wire" not in self.lamps[n]["wiring"]})

    def test_lamp_outputs_that_are_no_lamps(self) -> None:
        self.assertEqual(NOT_LAMPS, {n for n in range(52) if self.lamps[n]["kind"] != "lamp"})
        self.assertEqual(["motor", "control_signal", "coil"], [self.lamps[n]["kind"] for n in (2, 4, 16)])
        self.assertEqual({4, 7}, {n for n, row in self.coils.items() if row["kind"] == "flasher"})
        for n in set(range(52)) - NOT_LAMPS - {48, 49, 50}:
            self.assertEqual(self.lamps[n]["physical"]["quantity"], len(points(self.lamps[n])), n)

    def test_each_sniper_has_its_own_coils_and_lamps(self) -> None:
        mechanisms = {frozenset(row["sensors"]): row for row in self.definition["mechanisms"]}
        for switch, (reset, trip, lamp) in SNIPERS.items():
            contact = self.switches[switch]
            self.assertEqual(points(contact), points(self.coils[reset]))
            self.assertEqual(points(contact), points(self.lamps[trip]))
            self.assertEqual(points(contact)[0], points(self.lamps[lamp])[1])
            self.assertEqual(2, self.lamps[lamp]["physical"]["quantity"])
            self.assertEqual(("18102", "19508"), (self.coils[reset]["physical"]["part_number"], self.lamps[trip]["physical"]["part_number"]))
            self.assertEqual({self.coils[reset]["id"], self.lamps[trip]["id"]}, set(mechanisms[frozenset([contact["id"]])]["actuators"]))

    def test_targets_and_lanes_stand_beside_their_lamps(self) -> None:
        pairs = {43: 9, 53: 10, 63: 11, 40: 5, 50: 6, 60: 7, 70: 8, 41: 41, 51: 42, 61: 43, 42: 44, 52: 45, 62: 46, 71: 51, 72: 47}
        for switch, lamp in pairs.items():
            (x, y), (lx, ly) = points(self.switches[switch])[0], points(self.lamps[lamp])[0]
            self.assertLess(abs(x - lx) + abs(y - ly), 0.07, switch)
        for row in ((40, 50, 60, 70), (41, 51, 61, 42, 52, 62), (43, 53, 63)):
            lanes = [points(self.switches[n])[0][0] for n in row]
            self.assertEqual(sorted(lanes), lanes)

    def test_bonus_column_counts_from_front_to_rear(self) -> None:
        column = [points(self.lamps[n])[0][1] for n in range(22, 31)]
        self.assertEqual(sorted(column, reverse=True), column)

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({45: 4, 46: 4, 55: 2, 57: 3, 65: 2, 73: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        self.assertEqual([points(self.direct[n])[0] for n in (1, 2)], points(self.switches[45])[:2])
        self.assertEqual([points(self.direct[n])[0] for n in (5, 6, 7, 8)], points(self.switches[46]))

    def test_coils_without_an_output_depend_on_relay_q(self) -> None:
        gated = {row["destination"] for row in self.definition["relationships"] if row["kind"] == "relay_gated" and row["source"] == self.lamps[0]["id"]}
        self.assertEqual({row["id"] for row in self.direct.values()}, gated)
        for row in [*self.direct.values(), *self.uncontrolled.values()]:
            self.assertEqual([], row["aliases"])
            self.assertIn("No driver and no PinMAME address belong to it", row["physical"]["notes"])
        for left, right in ((1, 2), (3, 4), (5, 6), (7, 8)):
            self.assertLess(points(self.direct[left])[0][0], points(self.direct[right])[0][0])

    def test_chaser_lamps_form_a_dial_and_a_lane(self) -> None:
        dial = [points(self.uncontrolled[n])[0] for n in range(1, 11)]
        centre = (sum(x for x, _ in dial) / 10 * 952, sum(y for _, y in dial) / 10 * 1974)
        angles = [math.atan2(y * 1974 - centre[1], x * 952 - centre[0]) for x, y in dial]
        steps = [(after - before) % math.tau for before, after in zip(angles, angles[1:] + angles[:1])]
        self.assertTrue(all(0.3 < step < 1.0 for step in steps), steps)
        self.assertAlmostEqual(math.tau, sum(steps))
        lane = [points(self.uncontrolled[n])[1] for n in range(1, 10)]
        self.assertEqual(sorted(lane, key=lambda point: -point[1]), lane)
        self.assertEqual(1, len(points(self.uncontrolled[10])))

    def test_ramp_lamp_is_the_star_rollover(self) -> None:
        self.assertEqual(points(self.switches[73])[1:], points(self.uncontrolled[11]))
        inverted = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "inverted"}
        self.assertIn((self.lamps[16]["id"], self.uncontrolled[11]["id"]), inverted)

    def test_playboard_lighting_counts_every_bulb_once(self) -> None:
        self.assertEqual((18, 18), (len(set(points(self.lighting))), self.lighting["physical"]["quantity"]))
        self.assertEqual(points(self.switches[46]), points(self.lighting)[14:])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(115, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["rollover-2"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.55), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.raven.tom-bord"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[53]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_raven.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        for folder in ("pinside", "ipdb", "sound-dip-scan"):
            manifest_tool.check_manifest(Path(roots["review_artifacts"]) / "raven-1986" / folder, "raven")
        extracted = Path(roots["vpx_sources"]) / "gottlieb/raven-1986/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "raven-1986/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "raven"))
        seed = SEEDS / "raven-1986-runtime.json"
        arguments = ["gts80b_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        for change in (
            lambda claims: next(claim for claim in claims["steps"] if claim.get("coils") == [4, 7]).update(coils=[7]),
            lambda claims: claims["switch_test"]["numbers"].append(47),
            lambda claims: claims["lamp_test"]["numbers"].reverse(),
        ):
            false_claim = load_json(seed)
            change(false_claim)
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.check_claims(false_claim, summary_tool.load_runs(false_claim, folder))


if __name__ == "__main__":
    unittest.main()

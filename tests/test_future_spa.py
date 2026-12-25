"""Bally Future Spa (1979): identity, addresses, mechanisms, places and evidence."""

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
import by35_auxiliary_lamp_scan as aux_scan  # noqa: E402
import by35_runtime_summary as summary_tool  # noqa: E402
import curate_future_spa  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_future_spa.CURATOR
MACHINE_ID = "bally.future-spa.1979"
DEFINITION = ROOT / "machines/author-ready/bally/future-spa-1979.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/future-spa-1979-harness.json"
DRIVERS = {"futurspa", "futurspb"}
SELF_TEST = {1: 7, 2: 6, 3: 8, 4: 9, 5: 10, 6: 11, 7: 12, 8: 13, 9: 14, 10: 15, 11: 2, 12: 18, 13: 19, 14: 17}
EXTRAPOLATED = {"lamp.credit-indicator", "switch.tilt", "switch.outhole", "device.outhole-kicker", "gi.general-illumination"}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class FutureSpaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "future-spa-1979-spatial.json")
        cls.register_seed = load_json(SEEDS / "future-spa-1979-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 974, "G5Dbo-M3dv6", "1173-E", 1979), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["futurspa"]["physical_compatibility"])
        self.assertEqual([7] * 4, [row["width"] for row in drivers["futurspb"]["display_overrides"]])
        self.assertIn("not run here", drivers["futurspb"]["variant_notes"])
        self.assertNotIn("runtime.future-spa.harness", json.dumps(drivers["futurspb"]))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/future-spa-1979.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual(set(range(29, 35)) | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({14, 15, 23}, {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 128)) - {16, 32, 48, 64, 80, 96, 112}, set(self.lamps))
        self.assertEqual({31, 47} | {65 + 16 * line + selector for line in range(4) for selector in range(3, 15)}, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual({1, 3, 4, 5, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 2, 3, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        connections = [row["wiring"]["drive_connection"] for row in used.values()]
        self.assertEqual(len(connections), len(set(connections)))
        self.assertEqual(70, len({row["wiring"]["driver_transistor"] for row in used.values()}))
        back_glass = {n for n, row in used.items() if row["spatial"]["status"] == "not_applicable"}
        self.assertEqual({11, 13, 27, 29, 45, 61} | {65 + 16 * line + selector for line in range(4) for selector in range(3)}, back_glass)
        self.assertEqual({p["x"] for p in self.lamps[56]["spatial"]["placements"]}, {p["x"] for p in self.switches[37]["spatial"]["placements"]})

    def test_auxiliary_lamps_follow_the_two_selector_bits(self) -> None:
        for line in range(4):
            for selector in range(4, 15):
                self.assertEqual(f"Unused Mirror of Lamp {65 + 16 * line + selector % 4}", self.lamps[65 + 16 * line + selector]["label"])
        scan = load_json(SEEDS / "future-spa-1979-auxiliary-lamp-scan.json")
        self.assertEqual({"futurspa": [0, 1, 2, 3]}, {name: row["selectors"] for name, row in scan["drivers"].items()})
        self.assertEqual(set(aux_scan.GAMES["future-spa-1979"]), set(scan["drivers"]))

    def test_gate_and_drop_targets(self) -> None:
        mechanisms = {row["id"]: row for row in self.definition["mechanisms"]}
        gate = mechanisms["mechanism.left-outlane-gate"]
        self.assertEqual(("gate", ["device.left-outlane-gate"], ["switch.gate-open-arrow-lane"]), (gate["kind"], gate["actuators"], gate["sensors"]))
        self.assertIn("At rest it stands across the foot of the gate lane", gate["behavior"])
        self.assertEqual("device.left-outlane-gate", self.coils[17]["id"])
        bank = mechanisms["mechanism.in-line-drop-targets"]
        self.assertEqual([self.switches[n]["id"] for n in (1, 2, 3, 4, 5)], bank["sensors"])
        self.assertEqual([self.coils[2]["id"]], bank["actuators"])
        depths = [self.switches[n]["spatial"]["placements"][0]["y"] for n in (1, 2, 3, 4, 5)]
        self.assertEqual(sorted(depths, reverse=True), depths)
        self.assertEqual({(24, 8), (28, 9), (35, 15), (36, 14), (37, 13), (38, 12), (39, 11), (40, 10)},
                         {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({7: 3, 13: 4, 16: 2, 35: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        rear, front = self.switches[35]["spatial"]["placements"]
        self.assertTrue(rear["y"] < self.coils[15]["spatial"]["placements"][0]["y"] < front["y"])

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((34, 34), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(34, len({(point["x"], point["y"]) for point in points}))
        self.assertNotIn("quantity", self.lighting[2]["physical"])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(120, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_places_outside_the_controls_state_their_figures(self) -> None:
        register = CURATOR.load_register(self.spatial)
        report = load_json(ROOT / "reports/spatial/bally/future-spa-1979.json")
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        placed = {point["id"]: row["id"] for row in rows for point in row["spatial"].get("placements", [])}
        self.assertEqual(EXTRAPOLATED, {placed[name] for name in report["extrapolated_placements"]})
        changed = copy.deepcopy(self.definition)
        lamp = by_address(changed, "outputs", "pinmame.output.lamp")[59]
        lamp["physical"]["notes"] = lamp["physical"]["notes"].replace("0.0038 apart", "0.0028 apart")
        with self.assertRaisesRegex(register_curator.CuratorError, "lamp.credit-indicator does not state"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.12"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.7), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.future-spa.jpsalas-1.0.1"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[12]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_future_spa.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/future-spa-1979/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 1257, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "future-spa-1979/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "futurspa"))
        seed = SEEDS / "future-spa-1979-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [17]]
        self.assertTrue(claims)
        claims[0]["coils"] = [14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

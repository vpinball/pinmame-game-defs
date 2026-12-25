"""Bally Silverball Mania (1980): identity, addresses, mechanisms, places and evidence."""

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
import curate_silverball_mania  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_silverball_mania.CURATOR
MACHINE_ID = "bally.silverball-mania.1978"
DEFINITION = ROOT / "machines/author-ready/bally/silverball-mania-1978.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/silverball-mania-1978-harness.json"
DRIVERS = {"slbmania", "slbmanib", "slbmanic", "slbmanid"}
SELF_TEST = {1: 7, 2: 6, 3: 14, 4: 12, 5: 11, 6: 13, 7: 9, 8: 8, 9: 10, 10: 18, 11: 19}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class SilverballManiaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "silverball-mania-1978-spatial.json")
        cls.register_seed = load_json(SEEDS / "silverball-mania-1978-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2156, "GRD2P-MDX5b", "1157-E", 1980), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["slbmania"]["physical_compatibility"])
        self.assertEqual([7] * 4, [row["width"] for row in drivers["slbmanib"]["display_overrides"]])
        for clone in ("slbmanic", "slbmanid"):
            self.assertNotIn("display_overrides", drivers[clone])
            self.assertIn("not run here", drivers[clone]["variant_notes"])
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/silverball-mania-1978.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({12, 13, 14, 15} | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({14}, {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 64)) - {16, 32, 48}, set(self.lamps))
        self.assertEqual({1, 2, 3, 4, 5, 15, 17, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 2, 3, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        connections = [part for row in self.lamps.values() for part in row["wiring"]["drive_connection"].split(" and ")]
        self.assertEqual(len(connections), len(set(connections)))
        transistors = [row["wiring"]["driver_transistor"] for row in self.lamps.values()]
        self.assertEqual(60, len(set(transistors)))
        self.assertEqual(2, self.lamps[11]["physical"]["quantity"])
        for address in (25, 52, 57):
            self.assertEqual(2, len(self.lamps[address]["spatial"]["placements"]))
        back_glass = {n for n, row in self.lamps.items() if row["spatial"]["status"] == "not_applicable"}
        self.assertLessEqual({12, 13, 14, 15, 27, 28, 29, 30, 31, 45, 46, 47, 61, 62, 63}, back_glass)
        self.assertIn("misprint", self.lamps[41]["physical"]["notes"])

    def test_the_kicker_is_raised_by_one_coil_and_fired_by_the_other(self) -> None:
        kicker = next(row for row in self.definition["mechanisms"] if row["id"] == "mechanism.disappearing-kicker")
        self.assertEqual(["device.up-kicker", "device.kick-and-down"], kicker["actuators"])
        self.assertEqual(["switch.bottom-center-lane"], kicker["sensors"])
        self.assertEqual((13, 14), tuple(next(n for n, row in self.coils.items() if row["id"] == name) for name in kicker["actuators"]))
        self.assertEqual({(36, 12), (37, 11), (38, 10), (39, 8), (40, 9)},
                         {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})

    def test_slingshot_contacts_stand_on_both_sides_of_the_arm(self) -> None:
        for contact, coil in ((36, 12), (37, 11)):
            rear, front = self.switches[contact]["spatial"]["placements"]
            self.assertTrue(rear["y"] < self.coils[coil]["spatial"]["placements"][0]["y"] < front["y"])

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((27, 27), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(27, len({(point["x"], point["y"]) for point in points}))
        self.assertNotIn("quantity", self.lighting[2]["physical"])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(113, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.outhole"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.7), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.silverball-mania.unsigned"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[8]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_silverball_mania.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/silverball-mania-1978/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "silverball-mania-1978/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "slbmania"))
        seed = SEEDS / "silverball-mania-1978-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [13]]
        self.assertTrue(claims)
        claims[0]["coils"] = [14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

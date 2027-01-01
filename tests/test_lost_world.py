"""Bally Lost World (1978): identity, addresses, mechanisms, places and evidence."""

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
import curate_lost_world  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_lost_world.CURATOR
MACHINE_ID = "bally.lost-world.1978"
DEFINITION = ROOT / "machines/author-ready/bally/lost-world-1978.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/lost-world-1978-harness.json"
DRIVERS = {"lostwrld", "lostwldb"}
SELF_TEST = {1: 7, 2: 6, 3: 8, 4: 13, 5: 9, 6: 10, 7: 11, 8: 12, 9: 14, 10: 18, 11: 19}
NO_LAMP = {6, 10, 21, 26, 51, 56}
EXTRAPOLATED = {"lamp.credit-indicator", "lamp.special-left-outlane", "switch.tilt", "switch.outhole", "device.outhole-kicker", "gi.general-illumination"}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


class LostWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "lost-world-1978-spatial.json")
        cls.register_seed = load_json(SEEDS / "lost-world-1978-photo-register.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1476, "G5pEk-MDWe4", "1119-E", 1978), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual("identical", drivers["lostwrld"]["physical_compatibility"])
        self.assertFalse(any("display_overrides" in row for row in drivers.values()))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/lost-world-1978.json").exists())

    def test_the_sound_module_has_no_diagnostic_button(self) -> None:
        device = self.switches[-5]
        self.assertEqual("unused", device["availability"])
        self.assertNotIn("switch_type", device["physical"])
        self.assertIn("no processor and no button", device["physical"]["notes"])
        self.assertEqual(("not_applicable", "unused"), (device["spatial"]["status"], device["spatial"]["reason"]))
        self.assertLessEqual({"manual.bally.lost-world.1978", "pinmame.lostwrld.46e1a01a0f73"}, set(device["provenance"]["source_refs"]))
        source = next(row for row in self.definition["sources"] if row["id"] == "manual.bally.lost-world.1978")
        self.assertTrue(any(row["path"].endswith("/sound-module.md") for row in source["excerpts"]))

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({-5, 12, 13, 14, 15, 18, 19, 20, 21, 33, 34, 35} | set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({30, 31}, {n for n, row in self.dips.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 64)) - {16, 32, 48}, set(self.lamps))
        self.assertEqual(NO_LAMP, {n for n, row in self.lamps.items() if row["availability"] == "unused"})
        self.assertEqual({1, 2, 3, 4, 5, 15, 17, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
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
        self.assertEqual({11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62, 63}, {n for n, row in used.items() if row["spatial"]["status"] == "not_applicable"})
        self.assertEqual("lamp.same-player-shoots-again", self.lamps[43]["id"])
        for n, decoder in ((1, "J1-18"), (24, "J1-6"), (42, "J3-20"), (58, "J3-18"), (63, "J2-1")):
            self.assertEqual("A5" + decoder, self.lamps[n]["wiring"]["drive_connection"])

    def test_lamp_rows_run_along_the_playfield(self) -> None:
        point = lambda n: self.lamps[n]["spatial"]["placements"][0]  # noqa: E731
        for row in ((1, 17, 33, 49, 2, 18, 34, 50, 3, 19, 35), (4, 20, 36, 52, 5)):
            depths = [point(n)["y"] for n in row]
            self.assertEqual(sorted(depths, reverse=True), depths)
        across = [point(n)["x"] for n in (7, 23, 39, 55, 8, 24, 40)]
        self.assertEqual(sorted(across), across)

    def test_letters_stand_beside_their_lamps(self) -> None:
        for switch, lamp in {32: 58, 31: 42, 30: 57, 29: 41, 28: 25, 27: 9}.items():
            contact, light = self.switches[switch]["spatial"]["placements"][0], self.lamps[lamp]["spatial"]["placements"][0]
            self.assertLess(abs(contact["x"] - light["x"]) + abs(contact["y"] - light["y"]), 0.1, switch)
        for outlane, lane, outer, inner in ((4, 26, 60, 28), (3, 25, 44, 12)):
            distance = [abs(self.switches[n]["spatial"]["placements"][0]["x"] - 0.4525) for n in (outlane, lane)]
            self.assertGreater(*distance)
            self.assertEqual(distance[0] > distance[1], abs(self.lamps[outer]["spatial"]["placements"][0]["x"] - 0.4525) > abs(self.lamps[inner]["spatial"]["placements"][0]["x"] - 0.4525))

    def test_coil_answers(self) -> None:
        pairs = {38: 11, 39: 10, 40: 9, 36: 14, 37: 12}
        self.assertEqual({(23, 8), (23, 13), (24, 8), (24, 13)} | set(pairs.items()),
                         {tuple(int(n) for n in re.findall(r"\d+", row["id"])) for row in self.definition["relationships"]})
        for switch, coil in {38: 11, 39: 10, 40: 9, 23: 8, 24: 13}.items():
            self.assertEqual([(p["x"], p["y"]) for p in self.switches[switch]["spatial"]["placements"]], [(p["x"], p["y"]) for p in self.coils[coil]["spatial"]["placements"]])
        den = {row["id"]: row for row in self.definition["mechanisms"]}["mechanism.dragons-den-messenger-ball"]
        self.assertEqual(([], [self.switches[22]["id"]]), (den["actuators"], den["sensors"]))

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({1: 2, 2: 2, 5: 2, 7: 3, 16: 2, 36: 2, 37: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        for switch, coil in {36: 14, 37: 12}.items():
            rear, front = self.switches[switch]["spatial"]["placements"]
            self.assertTrue(rear["y"] < self.coils[coil]["spatial"]["placements"][0]["y"] < front["y"])

    def test_playfield_lighting_counts_every_bulb_once(self) -> None:
        points = self.lighting[1]["spatial"]["placements"]
        self.assertEqual((27, 27), (len(points), self.lighting[1]["physical"]["quantity"]))
        self.assertEqual(27, len({(point["x"], point["y"]) for point in points}))
        self.assertEqual([16, 14, 3], [self.lighting[n]["physical"]["quantity"] for n in (2, 3, 4)])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(97, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        self.assertEqual(set(register["positions"]), {name for row in self.spatial["placement_map"].values() for name in row["positions"]})
        CURATOR.validate_placements(self.definition, self.spatial, register)
        for row in self.definition["inputs"] + self.definition["outputs"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_places_outside_the_controls_state_their_figures(self) -> None:
        register = CURATOR.load_register(self.spatial)
        report = load_json(ROOT / "reports/spatial/bally/lost-world-1978.json")
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        placed = {point["id"]: row["id"] for row in rows for point in row["spatial"].get("placements", [])}
        self.assertEqual(EXTRAPOLATED, {placed[name] for name in report["extrapolated_placements"]})
        changed = copy.deepcopy(self.definition)
        lamp = by_address(changed, "outputs", "pinmame.output.lamp")[59]
        lamp["physical"]["notes"] = lamp["physical"]["notes"].replace("0.0019 apart", "0.0018 apart")
        with self.assertRaisesRegex(register_curator.CuratorError, "lamp.credit-indicator does not state"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.24"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        for change in (lambda row: row["placements"][0].update(x=0.6), lambda row: row["placements"][0]["provenance"].update(source_refs=["vpx-table.lost-world.jpsalas-1.0.1"]), lambda row: row["placements"].pop()):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[24]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, register)
        demoted = copy.deepcopy(self.definition)
        demoted["coverage"].update(status="partial", missing=["spatial_placement"])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(demoted)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_lost_world.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/lost-world-1978/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "lost-world-1978/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "lostwrld"))
        seed = SEEDS / "lost-world-1978-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())
        false_claim = load_json(seed)
        claims = [claim for claim in false_claim["steps"] if claim.get("coils") == [8, 13]]
        self.assertTrue(claims)
        claims[0]["coils"] = [14]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            changed.write_text(json.dumps(false_claim), encoding="utf-8")
            with self.assertRaises(summary_tool.ClaimError):
                summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

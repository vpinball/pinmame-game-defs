"""Back to the Future (Data East 1990): identity, addresses, mechanisms, places and evidence.

The fixtures are typed from the manual's pages and kept apart from the curator.
"""
from __future__ import annotations

import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import back_to_the_future_spatial as spatial  # noqa: E402
import build_back_to_the_future_runtime_evidence as runtime  # noqa: E402
import build_external_evidence_manifest as manifest_tool  # noqa: E402
import curate_back_to_the_future as curator  # noqa: E402

from pinmame_game_defs.jsonio import load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.back-to-the-future.1990"
SLUG = "back-to-the-future-1990"
DEFINITION = ROOT / f"machines/partial/data-east/{SLUG}.json"
SEED = ROOT / f"tools/seeds/data-east/{SLUG}.json"
REPORT = ROOT / f"reports/spatial/data-east/{SLUG}.json"
KNOWLEDGE = ROOT / f"knowledge/data-east/{SLUG}.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
VPX_ROOT = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
REVIEW_ROOT = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")

DRIVERS = {"bttf_a28", "bttf_a27", "bttf_a21", "bttf_a20", "bttf_g27"}
UNUSED_SWITCHES = {2, 8, 9, 23, 24, 32, 44, *range(49, 65)}
UNUSED_SOLENOIDS = {22, 24, 31, *range(33, 45), 49, 50}
SWITCHES = {
    1: "Plumb Tilt", 3: "Credit Button", 4: "Right Coin", 7: "Slam Tilt", 10: "Outhole", 14: "Shooter Lane", 17: "Left Outlane", 20: "Right Return Lane", 21: "Left Slingshot", 25: "DOC Target D", 27: "DOC Target C", 28: "Spinner", 29: "Lock VUK",
    30: "Left Ramp", 31: "Right Ramp", 33: "McFLY Target M", 37: "McFLY Target Y", 38: "Left Lock Bottom", 40: "Left Lock Top", 41: "Drop Target D", 43: "Drop Target C", 45: "Clock Eject", 48: "Right Turbo Bumper",
}
LAMPS = {1: "2X", 5: "6X Lite Special", 8: "Drop Target C", 13: "Skyway Extraball", 21: "Extra Ball Arrow", 24: "Lock #1 \"Back\"", 33: "Picture Right (Doc)", 40: "Spinner", 45: "Left Bank \"Y\"", 49: "Clock Multiplier 5X", 55: "Clock 50K", 58: "Right Bank \"O\"", 64: "Skill 100K"}
# Column wire, pin and transistor of a switch column; row wire and pin of a switch row.
SWITCH_COLUMNS = ["GRN-BRN CN8-1 Q55", "GRN-RED CN8-2 Q54", "GRN-ORN CN8-3 Q53", "GRN-YEL CN8-4 Q52", "GRN-BLK CN8-5 Q51", "GRN-BLU CN8-7 Q50", "GRN-VIO CN8-8 Q49", "GRN-GRY CN8-9 Q48"]
SWITCH_ROWS = ["WHT-BRN CN10-9", "WHT-RED CN10-8", "WHT-ORN CN10-7", "WHT-YEL CN10-6", "WHT-GRN CN10-5", "WHT-BLU CN10-3", "WHT-VIO CN10-2", "WHT-GRY CN10-1"]
LAMP_COLUMNS = ["YEL-BRN", "YEL-RED", "YEL-ORN", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY"]
LAMP_ROWS = ["RED-BRN", "RED-BLK", "RED-ORN", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY"]
COILS = {17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 25: "Outhole", 26: "Shooter Lane Eject", 27: "Ball Lock Release", 28: "Clock Eject", 29: "Lock VUK", 30: "Drop Target Reset", 32: "Knocker"}
SPECIAL = {17: ("SP4", "Q11"), 18: ("SP2", "Q9"), 19: ("SP1", "Q8"), 20: ("SP3", "Q10"), 21: ("SP5", "Q12")}
ROM_COILS = {4: "FLASHER RELEASE", 7: "FLASHER TOP CENT", 11: "GEN ILLM", 16: "FLASHER DOC", 17: "BUMPER LEFT", 18: "BUMPER CENTER", 19: "BUMPER RIGHT", 20: "SLING LEFT", 21: "SLING RIGHT", 25: "OUTHOLE", 27: "LOCK RELEASE", 30: "DMC TARGET", 31: "TICKET"}
FLASHERS = {*range(1, 10), *range(12, 17)}
PUBLISHED = {
    ("switch", 10): "switch.drain", ("switch", 11): "switch.creat-balls", ("switch", 13): "switch.creat-balls-13", ("switch", 21): "switch.left-sling-shot", ("switch", 22): "switch.right-sling-shot", ("switch", 29): "switch.kick-ball-up", ("switch", 47): "switch.bumper2",
    ("lamp", 1): "lamp.l1", ("lamp", 25): "lamp.l25d", ("lamp", 32): "lamp.l32d", ("lamp", 33): "lamp.l33", ("lamp", 39): "lamp.vrl39",
    ("solenoid", 11): "coil.sol-gi", ("solenoid", 25): "coil.kisort", ("solenoid", 26): "coil.kick-ball-to-lane", ("solenoid", 27): "coil.crball-lock", ("solenoid", 29): "coil.kick-ball-up", ("solenoid", 30): "coil.reset-drops",
}
OPEN_PLACES = {"placement.switch-31", "placement.solenoid-6-3", "placement.solenoid-6-4", "placement.solenoid-9-3", "placement.solenoid-9-4", "placement.solenoid-11-26"}


class BackToTheFutureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.devices = {(row["binding"]["group"].rsplit(".", 1)[1], row["binding"]["device"]): row for row in cls.definition["inputs"] + cls.definition["outputs"]}

    def group(self, name: str) -> dict[int, dict]:
        return {number: row for (group, number), row in self.devices.items() if group == name}

    def names(self, group: str, number: int, namespace: str) -> list[str]:
        return [row["value"] for row in self.devices[group, number]["aliases"] if row["namespace"] == namespace]

    def test_identity_drivers_and_coverage(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 1990, 126, "500-5509-01", "GRpbW-MLXq2"), tuple(machine[key] for key in ("id", "year", "ipdb_id", "model_number", "opdb_id")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(DRIVERS, set(drivers))
        self.assertEqual({None, "bttf_a28"}, {row.get("clone_of") for row in drivers.values()})
        self.assertNotIn("clone_of", drivers["bttf_a28"])
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        self.assertEqual([(0, 16), (20, 16)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])
        catalog = load_json(ROOT / "catalog/pinmame.json")
        self.assertEqual({MACHINE_ID}, {row["machine_id"] for row in catalog["drivers"] if row["id"] in DRIVERS})
        self.assertEqual(DRIVERS, {row["id"] for row in catalog["drivers"] if row["machine_id"] == MACHINE_ID})

    def test_published_ids_stay(self) -> None:
        for key, name in PUBLISHED.items():
            self.assertEqual(name, self.devices[key]["id"], key)

    def test_every_address_has_a_disposition(self) -> None:
        switches, lamps, solenoids = self.group("switch"), self.group("lamp"), self.group("solenoid")
        self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(switches))
        self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {n for n, row in switches.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 65)), set(lamps))
        self.assertEqual({"used"}, {row["availability"] for row in lamps.values()})
        self.assertEqual(set(range(1, 51)), set(solenoids))
        self.assertEqual(UNUSED_SOLENOIDS, {n for n, row in solenoids.items() if row["availability"] == "unused"})
        self.assertEqual([0], list(self.group("dip")))
        self.assertNotIn("unknown", {row["availability"] for row in self.devices.values()})

    def test_switches(self) -> None:
        for number, label in SWITCHES.items():
            self.assertEqual(label, self.devices["switch", number]["label"], number)
        for number, row in self.group("switch").items():
            self.assertEqual(None if row["availability"] == "unused" else number == -6, row.get("normally_closed"), number)
        self.assertEqual({11, 12, 13}, {n for n, row in self.group("switch").items() if row.get("initial_active")})
        self.assertEqual({21, 22}, {n for n, row in self.group("switch").items() if row["physical"].get("quantity") == 2})
        for number, button in ((15, 84), (16, 82)):
            self.assertIn(f"copy of {button}", self.devices["switch", number]["label"])
        self.assertEqual(["TICKET"], self.names("switch", 8, "rom.diagnostic.name"))

    def test_lamps(self) -> None:
        for number, label in LAMPS.items():
            self.assertEqual(label, self.devices["lamp", number]["label"], number)
        away = {n for n, row in self.group("lamp").items() if row["spatial"]["status"] == "not_applicable"}
        self.assertEqual({34, 35, 36, 37, 38, 39}, away)
        self.assertEqual("".join(self.names("lamp", n, "rom.diagnostic.name")[0][-1] for n in range(25, 33)), "DELOREAN")

    def test_matrix_wiring(self) -> None:
        for number in range(1, 65):
            column, row = divmod(number - 1, 8)
            wiring = self.devices["switch", number]["wiring"]
            self.assertEqual(SWITCH_COLUMNS[column], f"{wiring['drive_wire']} {wiring['drive_connection']} {wiring['driver_transistor']}", number)
            self.assertEqual(SWITCH_ROWS[row], f"{wiring['return_wire']} {wiring['return_connection']}", number)
            wiring = self.devices["lamp", number]["wiring"]
            self.assertEqual((LAMP_COLUMNS[column], LAMP_ROWS[row], f"Q{71 - column} / Q{72 + row}"), (wiring["drive_wire"], wiring["return_wire"], wiring["driver_transistor"]), number)

    def test_coils_flash_lamps_and_the_special_coil_order(self) -> None:
        for number, label in COILS.items():
            row = self.devices["solenoid", number]
            self.assertEqual((label, "coil"), (row["label"], row["kind"]), number)
        for number, name in ROM_COILS.items():
            self.assertEqual([name], self.names("solenoid", number, "rom.diagnostic.name"), number)
        for number, (drive, transistor) in SPECIAL.items():
            self.assertEqual([drive], self.names("solenoid", number, "manual.address"), number)
            self.assertEqual(transistor, self.devices["solenoid", number]["wiring"]["driver_transistor"], number)
        self.assertEqual(FLASHERS, {n for n, row in self.group("solenoid").items() if row["kind"] == "flasher"})
        self.assertEqual({4}, {self.devices["solenoid", n]["physical"]["quantity"] for n in FLASHERS})
        self.assertEqual(("relay", "gi", "control_signal"), tuple(self.devices["solenoid", n]["kind"] for n in (10, 11, 23)))
        gated = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "relay_gated"}
        self.assertEqual({(self.devices["solenoid", 10]["id"], self.devices["solenoid", n]["id"]) for n in (25, 26, 27, 28, 29, 30, 32)}, gated)

    def test_the_roms_wire_codes_agree_with_the_manual(self) -> None:
        for number in range(1, 9):
            self.assertEqual(f"{self.devices['solenoid', number]['wiring']['drive_wire']} BROWN", self.names("solenoid", number, "rom.diagnostic.wires")[0], number)
        for number in (9, *range(11, 17)):
            self.assertEqual(f"{self.devices['solenoid', number]['wiring']['control_wire']} RED", self.names("solenoid", number, "rom.diagnostic.wires")[0], number)
        for number in (25, 26, 27, 28, 29, 30, 32):
            self.assertEqual(self.devices["solenoid", number]["wiring"]["drive_wire"], self.names("solenoid", number, "rom.diagnostic.wires")[0].split()[0], number)
        for number in SPECIAL:
            # The manual prints blue as the main colour of these five wires, the ROM orange.
            self.assertTrue(self.devices["solenoid", number]["wiring"]["control_wire"].startswith("BLU-"), number)
            self.assertTrue(self.names("solenoid", number, "rom.diagnostic.wires")[0].startswith("ORN-"), number)

    def test_mechanisms_name_the_coils_that_the_rom_fires(self) -> None:
        rows = {row["id"].removeprefix("mechanism."): row for row in self.definition["mechanisms"]}
        for name, coils, switches in (
            ("trough", (25, 26), (10, 11, 12, 13, 14)), ("ball-lock", (29, 27), (29, 40, 39, 38)), ("clock-eject", (28,), (45,)), ("dmc-bank", (30,), (41, 42, 43)), ("doc-targets", (), (25, 26, 27)), ("mcfly-targets", (), (33, 34, 35, 36, 37)),
            ("ramps", (), (30, 31)), ("spinner", (), (28,)), ("turbo-bumpers", (17, 18, 19), (46, 47, 48)), ("slingshots", (20, 21), (21, 22)),
        ):
            self.assertEqual([self.devices["solenoid", n]["id"] for n in coils], rows[name]["actuators"], name)
            self.assertEqual([self.devices["switch", n]["id"] for n in switches], rows[name]["sensors"], name)

    def test_runtime_evidence(self) -> None:
        played = curator.played()
        for step, coil in ((25, 17), (26, 18), (27, 19), (28, 20), (29, 21), (31, 28), (35, 30), (42, 29), (47, 26), (82, 27), (99, 25)):
            self.assertIn(coil, played[step], step)
        self.assertFalse({22, 24, 31, 32} & set().union(*played.values()))
        evidence = load_json(ROOT / runtime.EVIDENCE_PATH)
        self.assertEqual(len(runtime.RUNS), len(evidence["runtime"]["observations"]["runs"]))
        (source,) = [row for row in self.definition["sources"] if row["kind"] == "runtime_scenario"]
        self.assertEqual(curator.sha(ROOT / source["uri"].removeprefix("internal:")), source["sha256"])

    def test_a_coil_that_did_not_fire_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            evidence = json.loads((ROOT / runtime.EVIDENCE_PATH).read_text(encoding="utf-8"))
            rows = evidence["runtime"]["observations"]["runs"][runtime.GAME_RUN.replace("_", "-")]["named_action_observations"]
            for row in rows:
                row["active_solenoid_addresses"] = [n for n in row["active_solenoid_addresses"] if n != 27]
            path = Path(temporary) / "evidence.json"
            path.write_text(json.dumps(evidence), encoding="utf-8")
            kept = runtime.EVIDENCE_PATH
            try:
                runtime.EVIDENCE_PATH = path
                with self.assertRaises(ValueError):
                    curator.mechanisms({key: row["id"] for key, row in ((((r["binding"]["group"]), r["binding"]["device"]), r) for r in self.definition["inputs"] + self.definition["outputs"])})
            finally:
                runtime.EVIDENCE_PATH = kept

    def test_excerpts(self) -> None:
        recorded = [row for source in self.definition["sources"] for row in source.get("excerpts", [])]
        self.assertEqual(sorted(path.name for path in EXCERPTS.iterdir()), sorted(Path(row["path"]).name for row in recorded))
        for row in recorded:
            self.assertEqual(curator.sha(ROOT / row["path"]), row["sha256"], row["id"])

    def test_places(self) -> None:
        placed = {key: row["spatial"]["placements"] for key, row in self.devices.items() if row.get("spatial", {}).get("placements")}
        self.assertEqual([("solenoid", 7)], [key for key, row in self.devices.items() if "spatial" not in row])
        self.assertEqual(OPEN_PLACES, {row["id"] for rows in placed.values() for row in rows if row["provenance"]["status"] != "validated"})
        self.assertEqual({1: 4, 2: 4, 3: 4, 6: 4, 9: 4, 11: 26, 14: 2, 15: 2}, {n: len(rows) for (group, n), rows in placed.items() if group == "solenoid" and len(rows) > 1})
        self.assertEqual({21: 2, 22: 2}, {n: len(rows) for (group, n), rows in placed.items() if group != "solenoid" and len(rows) > 1})
        at = {key: (rows[0]["x"], rows[0]["y"]) for key, rows in placed.items()}
        for left, right in ((17, 18), (18, 20), (20, 19), (21, 22), (30, 31), (29, 45), (37, 41), (41, 42), (42, 43), (43, 27), (46, 48)):
            self.assertLess(at["switch", left][0], at["switch", right][0], (left, right))
        for rear, front in ((25, 26), (26, 27), (37, 36), (36, 35), (35, 34), (34, 33), (40, 39), (39, 38), (38, 33)):
            self.assertLess(at["switch", rear][1], at["switch", front][1], (rear, front))
        for left, right in ((n, n + 1) for n in range(25, 32)):
            self.assertLess(at["lamp", left][0], at["lamp", right][0], (left, right))
        for rear, front in ((64, 63), (63, 62), (62, 61), (24, 23), (23, 22), (54, 53), (53, 52), (52, 51), (51, 50), (50, 49), (57, 58), (58, 59), (45, 44), (42, 41)):
            self.assertLess(at["lamp", rear][1], at["lamp", front][1], (rear, front))
        for switch, coil in ((46, 17), (47, 18), (48, 19)):
            self.assertEqual(at["switch", switch], at["solenoid", coil], switch)
        # Each picture's small bulb stands between the two flash lamps.
        for flash, lamp in ((14, 16), (15, 33)):
            left, right = (row["x"] for row in placed["solenoid", flash])
            self.assertTrue(left < at["lamp", lamp][0] < right, flash)
        with self.assertRaises((RuntimeError, ValueError)):
            spatial.apply(copy.deepcopy(self.definition), ROOT)

    def test_artifacts_are_reproduced_and_drift_is_refused(self) -> None:
        expected = curator.desired()
        self.assertEqual([], curator.drift(expected))
        self.assertEqual(DEFINITION.read_bytes(), SEED.read_bytes())
        changed = {**expected, curator.MACHINE: expected[curator.MACHINE].replace('"Left Outlane"', '"Left Outlane X"', 1)}
        self.assertEqual([str(curator.MACHINE)], curator.drift(changed))
        report = load_json(REPORT)
        self.assertEqual(("partial", False), (report["promotion_decision"]["status"], report["promotion_decision"]["author_ready"]))
        self.assertEqual(sum(len(row.get("spatial", {}).get("placements", [])) for row in self.devices.values()), report["placement_count"])
        self.assertEqual(OPEN_PLACES | {"coil.driver-7"}, set(report["blockers"][0]["devices"]))
        self.assertEqual(["coil.driver-7"], list(report["unplaced"]))
        self.assertIn("| 17 | left bumper | SP4 | 21 | Q11 |", KNOWLEDGE.read_text(encoding="utf-8"))

    def test_a_part_that_moves_too_far_is_refused(self) -> None:
        seed = copy.deepcopy(spatial.camera_seed(ROOT))
        seed["stability"]["parts"]["spinner-28"]["mixed"] = seed["limit"] + 0.001
        original = spatial.camera_seed
        try:
            spatial.camera_seed = lambda root: seed
            with self.assertRaisesRegex(RuntimeError, "spinner-28: it moves farther"):
                spatial.raised_rows(self.definition, ROOT)
        finally:
            spatial.camera_seed = original

    @unittest.skipUnless(VPX_ROOT and REVIEW_ROOT and os.environ.get("PINMAME_MANUALS_ROOT"), "the evidence roots are not set")
    def test_retained_sources(self) -> None:
        curator.verify_external()

    @unittest.skipUnless(REVIEW_ROOT, "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
    def test_the_stability_figures_are_recomputed(self) -> None:
        recorded = spatial.camera_seed(ROOT)["stability"]["parts"]
        measured = spatial.stable(ROOT)
        for name, figures in recorded.items():
            for key, value in figures.items():
                if key in measured[name]:
                    self.assertAlmostEqual(value, measured[name][key], delta=0.0011, msg=f"{name} {key}")
        observed = spatial.camera_seed(ROOT)["observed"][spatial.RAMP_SWITCH_OPEN]
        for key in ("mixed", "worst"):
            self.assertAlmostEqual(observed[key], measured[spatial.RAMP_SWITCH_OPEN][key], delta=0.0011, msg=key)

    @unittest.skipUnless(VPX_ROOT, "PINMAME_VPX_SOURCES_ROOT is not set")
    def test_the_extraction_is_recomputed(self) -> None:
        folder = Path(VPX_ROOT) / spatial.GAME.table.folder / "vpxtool-extract"
        self.assertEqual(spatial.GAME.table.manifest_sha256, manifest_tool.check_manifest(folder, "bttf_a28"))


if __name__ == "__main__":
    unittest.main()

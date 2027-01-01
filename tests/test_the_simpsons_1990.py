"""The Simpsons (Data East 1990): identity, addresses, mechanisms, places and evidence.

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

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import build_the_simpsons_1990_runtime_evidence as runtime  # noqa: E402
import curate_the_simpsons_1990 as curator  # noqa: E402
import the_simpsons_1990_spatial as spatial  # noqa: E402

from pinmame_game_defs.jsonio import load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.the-simpsons.1990"
SLUG = "the-simpsons-1990"
DEFINITION = ROOT / f"machines/partial/data-east/{SLUG}.json"
SEED = ROOT / f"tools/seeds/data-east/{SLUG}.json"
REPORT = ROOT / f"reports/spatial/data-east/{SLUG}.json"
KNOWLEDGE = ROOT / f"knowledge/data-east/{SLUG}.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
VPX_ROOT = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
REVIEW_ROOT = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")

UNUSED_SWITCHES = {2, 8, 9, 23, 24, 31, 32, 40, *range(52, 65)}
SWITCHES = {
    1: "Plumb Tilt", 3: "Credit Button", 4: "Right Coin", 7: "Slam Tilt", 10: "Out Hole", 13: "Trough #3(Right)", 17: "Left Outlane", 20: "Right Return Lane", 21: "Left Slingshot", 25: "Chocolate", 27: "Triple Chocolate",
    28: "Left Lock", 29: "Center Lock Bottom", 30: "Center Lock Top", 35: "Center D.T. Right", 36: "Spinner", 37: "Right Lock", 38: "Ramp Entrance", 41: "Right Bank 1 (Top)", 48: "Right Turbo Bumper", 49: "Top Lane Right",
}
# Column wire, pin and transistor of a switch column; row wire and pin of a switch row.
SWITCH_COLUMNS = ["GRN-BRN CN8-1 Q55", "GRN-RED CN8-2 Q54", "GRN-ORN CN8-3 Q53", "GRN-YEL CN8-4 Q52", "GRN-BLK CN8-5 Q51", "GRN-BLU CN8-7 Q50", "GRN-VIO CN8-8 Q49", "GRN-GRY CN8-9 Q48"]
SWITCH_ROWS = ["WHT-BRN CN10-9", "WHT-RED CN10-8", "WHT-ORN CN10-7", "WHT-YEL CN10-6", "WHT-GRN CN10-5", "WHT-BLU CN10-3", "WHT-VIO CN10-2", "WHT-GRY CN10-1"]
LAMP_COLUMNS = ["YEL-BRN", "YEL-RED", "YEL-ORN", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY"]
LAMP_ROWS = ["RED-BRN", "RED-BLK", "RED-ORN", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY"]
SHORT = {"WH": "WHT", "GR": "GRN", "RD": "RED", "YL": "YEL", "BR": "BRN", "OR": "ORN", "BK": "BLK", "BL": "BLU", "VI": "VIO", "GY": "GRY"}
COILS = {16: "Laser Kick", 17: "Left Turbo Bumper", 18: "Center Turbo Bumper", 19: "Right Turbo Bumper", 20: "Left Slingshot", 21: "Right Slingshot", 22: "Right Bank Reset", 25: "Outhole", 26: "Shooter Lane Eject", 27: "Left Lock Eject", 28: "Center Lock VUK", 30: "Right Lock VUK", 31: "Center Bank Reset", 32: "Knocker"}
SPECIAL = {17: ("SP4", "Q11"), 18: ("SP2", "Q9"), 19: ("SP1", "Q8"), 20: ("SP3", "Q10"), 21: ("SP5", "Q12"), 22: ("SP6", "Q13")}
ROM_COILS = {16: "LASER KICK", 17: "BUMPER LEFT", 18: "BUMPER CENTER", 19: "BUMPER RIGHT", 20: "SLING LEFT", 21: "SLING RIGHT", 22: "RIGHT DT", 25: "OUTHOLE", 28: "CENTER LOCK", 31: "CENTER DT"}
PUBLISHED = {
    ("switch", 14): "switch.w14", ("switch", 21): "switch.left-sling-shot", ("switch", 22): "switch.right-sling-shot", ("switch", 30): "switch.w30", ("switch", 37): "switch.sw37", ("switch", 46): "switch.bumper1", ("switch", 51): "switch.w51",
    ("lamp", 1): "lamp.l1a", ("lamp", 3): "lamp.l3a", ("lamp", 10): "lamp.l10", ("lamp", 49): "lamp.f49", ("lamp", 50): "lamp.l50", ("lamp", 51): "lamp.f51", ("lamp", 64): "lamp.l64",
    ("solenoid", 11): "coil.pfgi", ("solenoid", 16): "coil.kicksaver", ("solenoid", 28): "coil.sw29-pop", ("solenoid", 30): "coil.sw37-pop",
}
OPEN_PLACES = {
    *(("switch", n) for n in (10, 11, 12, 13, 14, 30, 36, 38, 39)), *(("lamp", n) for n in (4, *range(17, 25), 49, 51)), *(("solenoid", n) for n in (3, 4, 5, 6, 7, 14, 16, 25, 26)),
}


class TheSimpsons1990Tests(unittest.TestCase):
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
        self.assertEqual((MACHINE_ID, 1990, 2158, "500-5512-01", "G5VBJ-MLy4l"), tuple(machine[key] for key in ("id", "year", "ipdb_id", "model_number", "opdb_id")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"simp_a27", "simp_a20"}, set(drivers))
        self.assertEqual("simp_a27", drivers["simp_a20"]["clone_of"])
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        self.assertEqual([(0, 16), (20, 16)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])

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
        self.assertEqual({24, 29, *range(33, 45), 49, 50}, {n for n, row in solenoids.items() if row["availability"] == "unused"})
        self.assertEqual([0], list(self.group("dip")))

    def test_switches(self) -> None:
        for number, label in SWITCHES.items():
            self.assertEqual(label, self.devices["switch", number]["label"], number)
        for number, row in self.group("switch").items():
            self.assertEqual(None if row["availability"] == "unused" else number == -6, row.get("normally_closed"), number)
        self.assertEqual({11, 12, 13}, {n for n, row in self.group("switch").items() if row.get("initial_active")})
        for number, button in ((15, 84), (16, 82)):
            self.assertIn(f"Write {button}, never this address", self.devices["switch", number]["physical"]["notes"])
        self.assertIn("Multiball Start", self.devices["switch", 53]["physical"]["notes"])

    def test_matrix_wiring_and_the_roms_own_wire_codes(self) -> None:
        for number in range(1, 65):
            column, row = divmod(number - 1, 8)
            wiring = self.devices["switch", number]["wiring"]
            self.assertEqual(SWITCH_COLUMNS[column], f"{wiring['drive_wire']} {wiring['drive_connection'].removeprefix('CPU ')} {wiring['driver_transistor']}", number)
            self.assertEqual(SWITCH_ROWS[row], f"{wiring['return_wire']} {wiring['return_connection'].removeprefix('CPU ')}", number)
            (code,) = self.names("switch", number, "rom.diagnostic.wires")
            self.assertEqual(f"{wiring['return_wire']} {wiring['drive_wire']}", " ".join("-".join(SHORT[part] for part in wire.split("-")) for wire in code.split()), number)
            wiring = self.devices["lamp", number]["wiring"]
            self.assertEqual((LAMP_COLUMNS[column], LAMP_ROWS[row]), (wiring["drive_wire"], wiring["return_wire"]), number)
            (code,) = self.names("lamp", number, "rom.diagnostic.wires")
            self.assertEqual(f"{wiring['return_wire']} {wiring['drive_wire']}", " ".join("-".join(SHORT[part] for part in wire.split("-")) for wire in code.split()), number)

    def test_coils_and_the_special_coil_order(self) -> None:
        for number, label in COILS.items():
            row = self.devices["solenoid", number]
            self.assertEqual((label, "coil"), (row["label"], row["kind"]), number)
        for number, name in ROM_COILS.items():
            self.assertEqual([name], self.names("solenoid", number, "rom.diagnostic.name"), number)
        for number, (drive, transistor) in SPECIAL.items():
            self.assertEqual([drive], self.names("solenoid", number, "manual.address"), number)
            self.assertEqual(transistor, self.devices["solenoid", number]["wiring"]["driver_transistor"], number)
        self.assertEqual(("relay", "gi", "control_signal"), tuple(self.devices["solenoid", n]["kind"] for n in (10, 11, 23)))
        for number in (*range(1, 9), 9, 12, 13, 14, 15):
            self.assertEqual(("flasher", 4), (self.devices["solenoid", number]["kind"], self.devices["solenoid", number]["physical"]["quantity"]), number)
        gated = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "relay_gated"}
        self.assertEqual({(self.devices["solenoid", 10]["id"], self.devices["solenoid", n]["id"]) for n in (25, 26, 27, 28, 30, 31, 32)}, gated)

    def test_lamps_off_the_playfield(self) -> None:
        away = {n for n, row in self.group("lamp").items() if row["spatial"]["status"] == "not_applicable"}
        self.assertEqual({12, 45, 46, 47, 48, 53, 54}, away)
        self.assertEqual({4, 13, 31, 40, 50}, {n for n, row in self.group("lamp").items() if row["physical"].get("quantity") == 2})

    def test_mechanisms_name_the_coils_that_the_rom_fires(self) -> None:
        rows = {row["id"].removeprefix("mechanism."): row for row in self.definition["mechanisms"]}
        for name, coils, switches in (("left-lock", (27,), (28,)), ("center-lock", (28,), (29, 30)), ("right-lock", (30,), (37,)), ("center-bank", (31,), (33, 34, 35)), ("right-bank", (22,), (41, 42, 43, 44, 45)), ("laser-kick", (16,), (17,)), ("turbo-bumpers", (17, 18, 19), (46, 47, 48)), ("slingshots", (20, 21), (21, 22))):
            self.assertEqual([self.devices["solenoid", n]["id"] for n in coils], rows[name]["actuators"], name)
            self.assertEqual([self.devices["switch", n]["id"] for n in switches], rows[name]["sensors"], name)
        with self.assertRaisesRegex(ValueError, "does not show"):
            curator._kicks("right bank reset", 31)

    def test_runtime_evidence(self) -> None:
        self.assertEqual(curator.readings("simp_a27"), curator.readings("simp_a20"))
        played = curator.readings("simp_a20")[1]
        for step, coils in (("left turbo bumper, switch 46", [17]), ("center turbo bumper, switch 47", [18]), ("right turbo bumper, switch 48", [19]), ("left slingshot, switch 21", [20]), ("right slingshot, switch 22", [21]), ("left flipper button after the tilt, switch 84", [])):
            self.assertEqual(coils, played[step], step)
        for source in self.definition["sources"]:
            if source["kind"] == "runtime_scenario":
                self.assertEqual(curator.sha(ROOT / source["uri"].removeprefix("internal:")), source["sha256"])

    def test_excerpts(self) -> None:
        recorded = [row for source in self.definition["sources"] for row in source.get("excerpts", [])]
        self.assertEqual(sorted(path.name for path in EXCERPTS.iterdir()), sorted(Path(row["path"]).name for row in recorded))
        for row in recorded:
            self.assertEqual(curator.sha(ROOT / row["path"]), row["sha256"], row["id"])

    def test_places(self) -> None:
        placed = {key: row["spatial"]["placements"] for key, row in self.devices.items() if row.get("spatial", {}).get("placements")}
        self.assertFalse([key for key, row in self.devices.items() if "spatial" not in row])
        self.assertEqual(OPEN_PLACES, {key for key, rows in placed.items() if any(row["provenance"]["status"] == "observed" for row in rows)})
        self.assertEqual(28, len(placed["solenoid", 11]))
        at = {key: (rows[0]["x"], rows[0]["y"]) for key, rows in placed.items()}
        for left, right in ((51, 50), (50, 49), (46, 47), (47, 48), (17, 18), (20, 19), (28, 37), (33, 34), (34, 35), (11, 12), (12, 13)):
            self.assertLess(at["switch", left][0], at["switch", right][0], (left, right))
        for rear, front in ((27, 26), (26, 25), (41, 42), (44, 45), (29, 28), (46, 47)):
            self.assertLess(at["switch", rear][1], at["switch", front][1], (rear, front))
        for switch, coil in ((28, 27), (29, 28), (37, 30), (46, 17), (47, 18), (48, 19)):
            self.assertEqual(at["switch", switch], at["solenoid", coil], switch)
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
        self.assertEqual(sum(len(row["spatial"].get("placements", [])) for row in self.devices.values()), report["placement_count"])
        self.assertIn("| 22 | right drop target bank reset | SP6 |", KNOWLEDGE.read_text(encoding="utf-8"))

    def test_a_changed_reading_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            evidence = json.loads((ROOT / runtime.OUTPUTS["simp_a20"]).read_text(encoding="utf-8"))
            evidence["runtime"]["observations"]["runs"]["a20-walk-1"]["named_action_observations"][2]["display_responses"][0]["interpreted_text"] = "KNOCKER"
            path = Path(temporary) / "evidence.json"
            path.write_text(json.dumps(evidence), encoding="utf-8")
            outputs = dict(runtime.OUTPUTS)
            try:
                runtime.OUTPUTS["simp_a20"] = path
                with self.assertRaisesRegex(ValueError, "the evidence of the two ROMs differs"):
                    curator.build_machine()
            finally:
                runtime.OUTPUTS.update(outputs)

    @unittest.skipUnless(VPX_ROOT and REVIEW_ROOT and os.environ.get("PINMAME_MANUALS_ROOT"), "the evidence roots are not set")
    def test_retained_sources(self) -> None:
        curator.verify_external()

    @unittest.skipUnless(VPX_ROOT, "PINMAME_VPX_SOURCES_ROOT is not set")
    def test_the_extraction_is_recomputed(self) -> None:
        folder = Path(VPX_ROOT) / spatial.GAME.table.folder / "extracted-vpxtool"
        self.assertEqual(spatial.GAME.table.manifest_sha256, manifest_tool.check_manifest(folder, "simp_a27"))


if __name__ == "__main__":
    unittest.main()

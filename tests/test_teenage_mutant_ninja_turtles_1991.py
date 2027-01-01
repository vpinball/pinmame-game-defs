"""Teenage Mutant Ninja Turtles (Data East 1991): identity, addresses, mechanisms, places and evidence.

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
import build_teenage_mutant_ninja_turtles_1991_runtime_evidence as runtime  # noqa: E402
import curate_teenage_mutant_ninja_turtles_1991 as curator  # noqa: E402
import teenage_mutant_ninja_turtles_1991_spatial as spatial  # noqa: E402

from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.teenage-mutant-ninja-turtles.1991"
SLUG = "teenage-mutant-ninja-turtles-1991"
DEFINITION = ROOT / f"machines/author-ready/data-east/{SLUG}.json"
SEED = ROOT / f"tools/seeds/data-east/{SLUG}.json"
REPORT = ROOT / f"reports/spatial/data-east/{SLUG}.json"
KNOWLEDGE = ROOT / f"knowledge/data-east/{SLUG}.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
VPX_ROOT = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
REVIEW_ROOT = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")

UNUSED_SWITCHES = {2, 8, 9, 23, 24, 31, 39, 42, 43, 44, 45, 51, 52, 53, 54, *range(57, 65)}
UNUSED_LAMPS = {53, 54, 62, 63, 64}
SWITCHES = {
    1: "Plumb Tilt", 3: "Credit Button", 4: "Right Coin", 7: "Slam Tilt", 10: "Outhole", 13: "Trough #3 Right", 14: "Shooter Lane", 17: "Left Outlane", 20: "Right Return", 21: "Left Slingshot", 25: "Red Arrow Top", 30: "Purple Arrow Bottom",
    32: "Left Ramp Exit Yellow", 35: "Amber Arrow Right", 38: "Blue Arrow Bottom", 40: "Right Ramp Exit Green", 41: "Manhole VUK", 46: "Left Turbo Bumper", 47: "Center Turbo Bumper", 48: "Right Turbo Bumper", 49: "Captive Ball Target", 50: "Rollover #1 Bottom", 55: "Ransom Target", 56: "Spinner",
}
LAMPS = {1: "75K", 7: "Leonardo", 8: "Shoot Again", 9: "TURTLES, Letter 1 (T)", 15: "TURTLES, Letter 7 (S)", 16: "Raphael", 41: "Donatello", 42: "Michelangelo", 48: "Panel-Lite Extra Ball", 51: "Rollover #2/#3", 61: "Spinner Special"}
# Column wire, pin and transistor of a switch column; row wire and pin of a switch row.
SWITCH_COLUMNS = ["GRN-BRN CN8-1 Q55", "GRN-RED CN8-2 Q54", "GRN-ORN CN8-3 Q53", "GRN-YEL CN8-4 Q52", "GRN-BLK CN8-5 Q51", "GRN-BLU CN8-7 Q50", "GRN-VIO CN8-8 Q49", "GRN-GRY CN8-9 Q48"]
SWITCH_ROWS = ["WHT-BRN CN10-9", "WHT-RED CN10-8", "WHT-ORN CN10-7", "WHT-YEL CN10-6", "WHT-GRN CN10-5", "WHT-BLU CN10-3", "WHT-VIO CN10-2", "WHT-GRY CN10-1"]
LAMP_COLUMNS = ["YEL-BRN CN7-1 Q71", "YEL-RED CN7-2 Q70", "YEL-ORN CN7-3 Q69", "YEL-BLK CN7-4 Q68", "YEL-GRN CN7-6 Q67", "YEL-BLU CN7-7 Q66", "YEL-VIO CN7-8 Q65", "YEL-GRY CN7-9 Q64"]
LAMP_ROWS = ["RED-BRN CN6-1 Q72", "RED-BLK CN6-2 Q73", "RED-ORN CN6-3 Q74", "RED-YEL CN6-5 Q75", "RED-GRN CN6-6 Q76", "RED-BLU CN6-7 Q77", "RED-VIO CN6-8 Q78", "RED-GRY CN6-9 Q79"]
COILS = {
    1: ("Outhole", "OUTHOLE", "VIO-BRN"), 2: ("Trough Eject", "SHOOTER EJECT", "VIO-RED"), 4: ("Turbo Boost Kicker", "BALL LAUNCH", "VIO-YEL"), 7: ("Manhole VUK", "MANHOLE VUK", "VIO-BLK"), 8: ("Knocker", "KNOCKER", "VIO-GRY"), 16: ("Manhole Cover", "MANHOLE COVER", "BRN-GRY"),
    17: ("Left Turbo Bumper", "LEFT BUMPER", "BLU-BRN"), 18: ("Center Turbo Bumper", "MID BUMPER", "BLU-RED"), 19: ("Right Turbo Bumper", "RIGHT BUMPER", "BLU-ORN"), 20: ("Left Slingshot", "LEFT SLING", "BLU-YEL"), 21: ("Right Slingshot", "RIGHT SLING", "BLU-GRN"), 22: ("Spinning Pizza Motor", "SPINNER MOTOR", "BLU-BLK"),
}
SPECIAL = {17: ("SP4", "Q11", "CN19-7"), 18: ("SP2", "Q9", "CN19-4"), 19: ("SP1", "Q8", "CN19-3"), 20: ("SP3", "Q10", "CN19-6"), 21: ("SP5", "Q12", "CN19-8"), 22: ("SP6", "Q13", "CN19-9")}
FLASH_WIRES = {9: "BRN-BLK", 12: "BRN-YEL", 13: "BRN-GRN", 14: "BRN-BLU", **{25 + i: f"BLK-{wire}" for i, wire in enumerate(("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"))}}
PUBLISHED = {
    ("switch", 10): "switch.drain", ("switch", 11): "switch.creat-balls", ("switch", 25): "switch.double-target5", ("switch", 30): "switch.double-target1-30", ("switch", 41): "switch.sewer-up-kick", ("switch", 46): "switch.bumper2", ("switch", 47): "switch.bumper1", ("switch", 49): "switch.t49",
    ("lamp", 1): "lamp.l1", ("lamp", 26): "lamp.l26a", ("lamp", 37): "lamp.l37a", ("solenoid", 1): "coil.kisort", ("solenoid", 4): "coil.sol-autofire", ("solenoid", 11): "coil.sol-gi", ("solenoid", 16): "coil.sewer-open", ("solenoid", 22): "coil.sol-pizza-spin",
}


class TeenageMutantNinjaTurtles1991Tests(unittest.TestCase):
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
        self.assertEqual((MACHINE_ID, 1991, 2509, "500-5517-01", "Gr8xn-MKN66"), tuple(machine[key] for key in ("id", "year", "ipdb_id", "model_number", "opdb_id")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"tmnt_101", "tmnt_103", "tmnt_104", "tmnt_104g", "tmnt_200"}, set(drivers))
        self.assertEqual({None, "tmnt_104"}, {row.get("clone_of") for row in drivers.values()})
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        [display] = self.definition["displays"]
        self.assertEqual(("dmd", 128, 16), (display["kind"], display["width"], display["height"]))
        self.assertFalse((ROOT / f"machines/partial/data-east/{SLUG}.json").exists())

    def test_the_prototype_has_its_own_record(self) -> None:
        record = load_json(ROOT / curator.PROTOTYPE)
        self.assertEqual([], validate_machine(record, ROOT))
        self.assertEqual(["tmnt_a07"], [row["id"] for row in record["drivers"]])
        self.assertNotIn("ipdb_id", record["machine"])
        self.assertEqual(("partial", []), (record["coverage"]["status"], record["outputs"]))
        owners = {row["id"]: row["machine_id"] for row in load_json(ROOT / "catalog/pinmame.json")["drivers"] if row["id"].startswith("tmnt_")}
        self.assertEqual({**{row["id"]: MACHINE_ID for row in self.definition["drivers"]}, "tmnt_a07": record["machine"]["id"]}, owners)

    def test_published_ids_stay(self) -> None:
        for key, name in PUBLISHED.items():
            self.assertEqual(name, self.devices[key]["id"], key)

    def test_every_address_has_a_disposition(self) -> None:
        switches, lamps, solenoids = self.group("switch"), self.group("lamp"), self.group("solenoid")
        self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(switches))
        self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {n for n, row in switches.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 65)), set(lamps))
        self.assertEqual(UNUSED_LAMPS, {n for n, row in lamps.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 51)), set(solenoids))
        self.assertEqual({3, 5, 6, 15, 24, *range(33, 45), 49, 50}, {n for n, row in solenoids.items() if row["availability"] == "unused"})
        self.assertEqual([0], list(self.group("dip")))

    def test_switches(self) -> None:
        for number, label in SWITCHES.items():
            self.assertEqual(label, self.devices["switch", number]["label"], number)
        for number, row in self.group("switch").items():
            self.assertEqual(None if row["availability"] == "unused" else number == -6, row.get("normally_closed"), number)
        self.assertEqual({11, 12, 13}, {n for n, row in self.group("switch").items() if row.get("initial_active")})
        for number, button in ((15, 84), (16, 82)):
            self.assertIn(f"Write {button}, never this address", self.devices["switch", number]["physical"]["notes"])

    def test_matrix_wiring_and_the_roms_own_wire_codes(self) -> None:
        for number in range(1, 65):
            column, row = divmod(number - 1, 8)
            wiring = self.devices["switch", number]["wiring"]
            self.assertEqual(SWITCH_COLUMNS[column], f"{wiring['drive_wire']} {wiring['drive_connection']} {wiring['driver_transistor']}", number)
            self.assertEqual(SWITCH_ROWS[row], f"{wiring['return_wire']} {wiring['return_connection']}", number)
            self.assertEqual([] if number == 9 else [f"{wiring['return_wire']} {wiring['drive_wire']}"], self.names("switch", number, "rom.diagnostic.wires"), number)
            wiring = self.devices["lamp", number]["wiring"]
            drive, back = wiring["driver_transistor"].split(" / ")
            self.assertEqual((LAMP_COLUMNS[column], LAMP_ROWS[row]), (f"{wiring['drive_wire']} {wiring['drive_connection']} {drive}", f"{wiring['return_wire']} {wiring['return_connection']} {back}"), number)
            self.assertEqual([f"{wiring['return_wire']} {wiring['drive_wire']}"], self.names("lamp", number, "rom.diagnostic.wires"), number)

    def test_coils_follow_the_rom_and_the_wiring_diagram(self) -> None:
        for number, (label, name, wire) in COILS.items():
            row = self.devices["solenoid", number]
            self.assertEqual((label, "motor" if number == 22 else "coil"), (row["label"], row["kind"]), number)
            self.assertEqual([name], self.names("solenoid", number, "rom.diagnostic.name"), number)
            self.assertEqual(wire, row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual([wire], [code.split()[0] for code in self.names("solenoid", number, "rom.diagnostic.wires")], number)
        for number, (drive, transistor, connector) in SPECIAL.items():
            self.assertEqual([drive], self.names("solenoid", number, "manual.address"), number)
            self.assertEqual((transistor, f"CPU {connector}"), tuple(self.devices["solenoid", number]["wiring"][key] for key in ("driver_transistor", "control_connection")), number)
        self.assertEqual(("relay", "gi", "control_signal"), tuple(self.devices["solenoid", n]["kind"] for n in (10, 11, 23)))

    def test_flash_lamps_are_on_side_b(self) -> None:
        for number, wire in FLASH_WIRES.items():
            row = self.devices["solenoid", number]
            self.assertEqual(("flasher", 4), (row["kind"], row["physical"]["quantity"]), number)
            self.assertEqual(wire, row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual([wire.replace("ORN", "ORG") + " ORANGE"], self.names("solenoid", number, "rom.diagnostic.wires"), number)
        gated = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "relay_gated"}
        self.assertEqual({(self.devices["solenoid", 10]["id"], self.devices["solenoid", n]["id"]) for n in FLASH_WIRES}, gated)

    def test_lamps(self) -> None:
        for number, label in LAMPS.items():
            self.assertEqual(label, self.devices["lamp", number]["label"], number)
        self.assertEqual(set(range(43, 49)), {n for n, row in self.group("lamp").items() if row["spatial"].get("reason") == "cabinet_or_service"})
        self.assertEqual({51: 2}, {n: row["physical"]["quantity"] for n, row in self.group("lamp").items() if row["physical"].get("quantity", 1) != 1})

    def test_mechanisms_name_the_coils_that_the_rom_fires(self) -> None:
        rows = {row["id"].removeprefix("mechanism."): row for row in self.definition["mechanisms"]}
        for name, coils, switches in (("trough", (1, 2), (10, 11, 12, 13, 14)), ("turbo-boost-kicker", (4,), (14,)), ("sewer", (7, 16), (41,)), ("pizza-disc", (22,), ()), ("ramp", (), (32, 40)), ("captive-ball", (), (50, 49)), ("turbo-bumpers", (17, 18, 19), (46, 47, 48)), ("slingshots", (20, 21), (21, 22))):
            self.assertEqual([self.devices["solenoid", n]["id"] for n in coils], rows[name]["actuators"], name)
            self.assertEqual([self.devices["switch", n]["id"] for n in switches], rows[name]["sensors"], name)
        with self.assertRaisesRegex(ValueError, "does not show"):
            curator._kicks("first ball is served", 4)

    def test_runtime_evidence(self) -> None:
        self.assertEqual(curator.readings("tmnt_104"), curator.readings("tmnt_103"))
        names, played = curator.readings("tmnt_200")
        self.assertEqual(curator.PLAYED, played)
        self.assertEqual(runtime.PATCHED, {(f"{test}_test", number) for test, items in names.items() for number, item in items.items() if item != curator.NAMES[test][number]})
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
        placed = {key: row["spatial"]["placements"] for key, row in self.devices.items() if row["spatial"].get("placements")}
        self.assertEqual({"validated"}, {row["provenance"]["status"] for rows in placed.values() for row in rows})
        self.assertEqual({("solenoid", 11): 26, ("solenoid", 14): 4, ("solenoid", 32): 4, ("solenoid", 29): 3, ("solenoid", 31): 3, **{("solenoid", n): 2 for n in range(25, 29)}, ("lamp", 51): 2, ("switch", 21): 2, ("switch", 22): 2}, {key: len(rows) for key, rows in placed.items() if len(rows) != 1})
        at = {key: (rows[0]["x"], rows[0]["y"]) for key, rows in placed.items()}
        # The turtles by the colours of their masks, and the captive ball's lane from the front.
        self.assertLess(at["lamp", 41][0], at["lamp", 7][0])
        self.assertLess(at["lamp", 7][0], at["lamp", 16][0])
        self.assertLess(at["lamp", 42][1], at["lamp", 16][1])
        self.assertLess(at["lamp", 16][1], at["lamp", 7][1])
        for left, right in ((17, 18), (20, 19), (46, 47), (47, 48), (33, 34), (34, 35), (11, 12), (12, 13), (40, 32)):
            self.assertLess(at["switch", left][0], at["switch", right][0], (left, right))
        for rear, front in ((25, 26), (30, 17), (36, 37), (46, 47), (49, 50), (13, 12)):
            self.assertLess(at["switch", rear][1], at["switch", front][1], (rear, front))
        self.assertEqual(sorted((52, 51, 50), key=lambda n: at["lamp", n][1]), [52, 51, 50])
        self.assertLess(at["lamp", 50][1], at["switch", 50][1])
        self.assertEqual(sorted(range(9, 16), key=lambda n: at["lamp", n][0]), list(range(9, 16)))
        self.assertEqual(sorted((31, 32, 39, 40), key=lambda n: at["lamp", n][0]), [31, 32, 39, 40])
        for switch, coil in ((41, 7), (41, 16), (46, 17), (47, 18), (48, 19), (10, 1), (13, 2)):
            self.assertEqual(at["switch", switch], at["solenoid", coil], switch)
        for lamp, coil, index in ((58, 14, 0), (60, 14, 2), (56, 31, 0), (61, 31, 1), (7, 32, 0), (16, 32, 1)):
            self.assertEqual(at["lamp", lamp], tuple(placed["solenoid", coil][index][axis] for axis in "xy"), lamp)
        with self.assertRaises((RuntimeError, ValueError)):
            spatial.apply(copy.deepcopy(self.definition), ROOT)

    def test_a_camera_seed_that_fails_its_limits_is_refused(self) -> None:
        seed = spatial.camera_seed(ROOT)
        original = spatial.camera_seed
        for change, message in (
            (lambda s: s["stability"]["arrow_sighting"].update(farthest=0.03), "arrow's lamp"),
            (lambda s: s["stability"]["parts"]["target-25"].update(mixed=0.03), "target-25"),
            (lambda s: next(iter(s["stability"]["panel_sightings"].values())).update(highest_x=0.2), "explosion"),
        ):
            changed = copy.deepcopy(seed)
            change(changed)
            try:
                spatial.camera_seed = lambda root, changed=changed: changed
                with self.assertRaisesRegex(RuntimeError, message):
                    spatial.raised_rows(ROOT)
            finally:
                spatial.camera_seed = original

    def test_artifacts_are_reproduced_and_drift_is_refused(self) -> None:
        expected = curator.desired()
        self.assertEqual([], curator.drift(expected))
        self.assertEqual(DEFINITION.read_bytes(), SEED.read_bytes())
        changed = {**expected, curator.MACHINE: expected[curator.MACHINE].replace('"Left Outlane"', '"Left Outlane X"', 1)}
        self.assertEqual([str(curator.MACHINE)], curator.drift(changed))
        report = load_json(REPORT)
        self.assertEqual(("author_ready", True), (report["promotion_decision"]["status"], report["promotion_decision"]["author_ready"]))
        self.assertEqual(sum(len(row["spatial"].get("placements", [])) for row in self.devices.values()), report["placement_count"] + len(report["raised"]["placements"]))
        self.assertIn("| 19 | right bumper | SP1 | BLU-ORN | Q8 |", KNOWLEDGE.read_text(encoding="utf-8"))

    def test_a_changed_reading_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            evidence = json.loads((ROOT / runtime.OUTPUTS["tmnt_103"]).read_text(encoding="utf-8"))
            evidence["runtime"]["observations"]["diagnostic_snapshots"][2]["interpreted_text"] = "KNOCKER | RED"
            path = Path(temporary) / "evidence.json"
            path.write_text(json.dumps(evidence), encoding="utf-8")
            outputs = dict(runtime.OUTPUTS)
            try:
                runtime.OUTPUTS["tmnt_103"] = path
                with self.assertRaisesRegex(ValueError, "the evidence of the ROMs differs"):
                    curator.build_machine()
            finally:
                runtime.OUTPUTS.update(outputs)

    @unittest.skipUnless(VPX_ROOT and REVIEW_ROOT and os.environ.get("PINMAME_MANUALS_ROOT"), "the evidence roots are not set")
    def test_retained_sources(self) -> None:
        curator.verify_external()

    @unittest.skipUnless(REVIEW_ROOT, "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
    def test_runtime_evidence_is_rebuilt_from_the_raw_runs(self) -> None:
        for driver, data in runtime.build(Path(REVIEW_ROOT), None).items():
            self.assertEqual(canonical_bytes(data), (ROOT / runtime.OUTPUTS[driver]).read_bytes(), driver)

    @unittest.skipUnless(REVIEW_ROOT, "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
    def test_the_recorded_stability_is_recomputed(self) -> None:
        seed = spatial.camera_seed(ROOT)
        recorded = seed["stability"]
        self.assertEqual(recorded["parts"], spatial.stable(seed))
        self.assertEqual(recorded["panel_sightings"], spatial.panel_sightings(seed))
        lamp = spatial.arrow(ROOT)
        self.assertEqual(recorded["arrow_sighting"], spatial.arrow_sighting(seed, [lamp["x"], lamp["y"]]))

    @unittest.skipUnless(VPX_ROOT, "PINMAME_VPX_SOURCES_ROOT is not set")
    def test_the_extraction_is_recomputed(self) -> None:
        folder = Path(VPX_ROOT) / spatial.GAME.table.folder / "extracted-vpxtool"
        self.assertEqual(spatial.GAME.table.manifest_sha256, manifest_tool.check_manifest(folder, "tmnt_104"))


if __name__ == "__main__":
    unittest.main()

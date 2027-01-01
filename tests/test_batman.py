"""Batman (Data East 1991): identity, addresses, mechanisms, places and evidence.

The fixtures are typed from the manual's pages and kept apart from the curator.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import batman_1991_spatial as spatial  # noqa: E402
import build_batman_1991_runtime_evidence as runtime  # noqa: E402
import curate_batman as curator  # noqa: E402

from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.batman.1991"
SLUG = "batman-1991"
DEFINITION = ROOT / f"machines/author-ready/data-east/{SLUG}.json"
SEED = ROOT / f"tools/seeds/data-east/{SLUG}.json"
REPORT = ROOT / f"reports/spatial/data-east/{SLUG}.json"
KNOWLEDGE = ROOT / f"knowledge/data-east/{SLUG}.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
VPX_ROOT = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
REVIEW_ROOT = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")

UNUSED_SWITCHES = {2, 8, 9, 20, 25, 26, 27, 30, 31, 32, 40, 44, 45, 46, *range(57, 65)}
SWITCHES = {
    1: "Plumb Tilt", 3: "Credit Button", 4: "Right Coin", 7: "Slam Tilt", 10: "Outhole", 13: "Trough #3 Right", 14: "Shooter Lane", 17: "Left Top Lane", 19: "Right Top Lane", 21: "Left Return", 24: "Right Outlane", 28: "Ramp Entrance", 29: "Ramp Exit",
    33: "Left 3 Bank Top", 36: "Joker Left Eye", 38: "Joker Mouth", 39: "Left VUK", 43: "Right 3 Bank Bottom", 47: "Left Slingshot", 48: "Right Slingshot", 49: "Bat Bar Standup", 50: "Museum Motor Up", 51: "Museum Motor Down", 54: "Left Turbo Bumper", 55: "Center Turbo Bumper", 56: "Right Turbo Bumper",
}
LAMPS = {1: "1 Million", 8: "Spot Fast Money", 9: "Bottom 2X", 15: "Batman's Head", 17: "Left Toplane", 25: "Backpanel Left", 32: "3 Million", 38: "Joker Insert", 48: "Right 3 Bank Done", 49: "Ramp Diverter", 54: "Cab.-Start Button", 56: "Jackpot Lit", 57: "BATMAN, Letter 1 (B)", 62: "BATMAN, Letter 6 (N)"}
# Column wire, pin and transistor of a switch column; row wire and pin of a switch row.
SWITCH_COLUMNS = ["GRN-BRN CN8-1 Q55", "GRN-RED CN8-2 Q54", "GRN-ORN CN8-3 Q53", "GRN-YEL CN8-4 Q52", "GRN-BLK CN8-5 Q51", "GRN-BLU CN8-7 Q50", "GRN-VIO CN8-8 Q49", "GRN-GRY CN8-9 Q48"]
SWITCH_ROWS = ["WHT-BRN CN10-9", "WHT-RED CN10-8", "WHT-ORN CN10-7", "WHT-YEL CN10-6", "WHT-GRN CN10-5", "WHT-BLU CN10-3", "WHT-VIO CN10-2", "WHT-GRY CN10-1"]
LAMP_COLUMNS = ["YEL-BRN CN7-1 Q71", "YEL-RED CN7-2 Q70", "YEL-ORN CN7-3 Q69", "YEL-BLK CN7-4 Q68", "YEL-GRN CN7-6 Q67", "YEL-BLU CN7-7 Q66", "YEL-VIO CN7-8 Q65", "YEL-GRY CN7-9 Q64"]
LAMP_ROWS = ["RED-BRN CN6-1 Q72", "RED-BLK CN6-2 Q73", "RED-ORN CN6-3 Q74", "RED-YEL CN6-5 Q75", "RED-GRN CN6-6 Q76", "RED-BLU CN6-7 Q77", "RED-VIO CN6-8 Q78", "RED-GRY CN6-9 Q79"]
COILS = {
    1: ("Outhole", "OUTHOLE", "VIO-BRN"), 2: ("Trough Eject", "SHOOTER EJECT", "VIO-RED"), 3: ("Left VUK", "LEFT VUK", "VIO-ORN"), 4: ("Ball Launch", "BALL LAUNCHER", "VIO-YEL"), 6: ("Museum VUK", "MUSEUM VUK", "VIO-BLU"), 8: ("Knocker", "KNOCKER", "VIO-GRY"), 16: ("Bat Bar Motor Relay", "RELAY: FOR BAR MOTOR", "BRN-GRY"),
    17: ("Left Turbo Bumper", "LEFT BUMPER", "BLU-BRN"), 18: ("Center Turbo Bumper", "CENTER BUMPER", "BLU-RED"), 19: ("Right Turbo Bumper", "RIGHT BUMPER", "BLU-ORN"), 20: ("Left Slingshot", "LEFT SLING", "BLU-YEL"), 21: ("Right Slingshot", "RIGHT SLING", "BLU-GRN"), 22: ("Ramp Diverter", "RAMP DIVERTER", "BLU-BLK"),
}
SPECIAL = {17: ("SP4", "Q11", "CN19-7"), 18: ("SP2", "Q9", "CN19-4"), 19: ("SP1", "Q8", "CN19-3"), 20: ("SP3", "Q10", "CN19-6"), 21: ("SP5", "Q12", "CN19-8"), 22: ("SP6", "Q13", "CN19-9")}
FLASH_WIRES = {9: "BRN-BLK", 12: "BRN-YEL", 13: "BRN-GRN", 14: "BRN-BLU", **{25 + i: f"BLK-{wire}" for i, wire in enumerate(("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"))}}
# Bulbs behind the backglass, by the PPB board of the backbox wiring diagram.
INSERT_BULBS = {9: 2, 12: 3, 13: 2, 14: 3, 25: 1, 26: 1, 27: 2, 28: 2, 29: 0, 30: 1, 31: 1, 32: 2}
# The CPU ROM at C5 and the display ROM of each set; a set's note names the ones that the parent does not have.
SET_ROMS = {"btmn_101": ("batcpub5.101", "batcpuc5.101"), "btmn_106": ("b5_a106.128", "c5_a106.256"), "btmn_f13": ("batccpuf.103", "bat_dspf.103"), "btmn_g13": ("batccpug.103", "bat_dspg.104"), "btmn_103": ("batcpub5.103", "batcpuc5.103", "batdsp.102")}


class Batman1991Tests(unittest.TestCase):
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
        self.assertEqual((MACHINE_ID, 1991, 195, "GrOpb-MQ7w1"), tuple(machine[key] for key in ("id", "year", "ipdb_id", "opdb_id")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual(set(SET_ROMS), set(drivers))
        self.assertEqual({None, "btmn_103"}, {row.get("clone_of") for row in drivers.values()})
        for name, files in SET_ROMS.items():
            self.assertEqual([], [file for file in files if file not in drivers[name]["variant_notes"]], name)
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        [display] = self.definition["displays"]
        self.assertEqual(("dmd", 128, 16), (display["kind"], display["width"], display["height"]))
        self.assertFalse((ROOT / f"machines/partial/data-east/{SLUG}.json").exists())

    def test_batman_forever_is_another_machine(self) -> None:
        owners = {row["id"]: row["machine_id"] for row in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
        self.assertEqual({MACHINE_ID}, {owners[name] for name in SET_ROMS})
        self.assertEqual("sega.batman-forever.1995", owners["batmanf"])

    def test_every_address_has_a_disposition(self) -> None:
        switches, lamps, solenoids = self.group("switch"), self.group("lamp"), self.group("solenoid")
        self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(switches))
        self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {n for n, row in switches.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 65)), set(lamps))
        self.assertEqual(set(), {n for n, row in lamps.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 51)), set(solenoids))
        self.assertEqual({5, 7, 15, 24, *range(33, 45), 49, 50}, {n for n, row in solenoids.items() if row["availability"] == "unused"})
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
            self.assertEqual([f"{wiring['drive_wire']} {wiring['return_wire']}"], self.names("switch", number, "rom.diagnostic.wires"), number)
            wiring = self.devices["lamp", number]["wiring"]
            drive, back = wiring["driver_transistor"].split(" / ")
            self.assertEqual((LAMP_COLUMNS[column], LAMP_ROWS[row]), (f"{wiring['drive_wire']} {wiring['drive_connection']} {drive}", f"{wiring['return_wire']} {wiring['return_connection']} {back}"), number)
            self.assertEqual([f"{wiring['drive_wire']} {wiring['return_wire']}"], self.names("lamp", number, "rom.diagnostic.wires"), number)

    def test_coils_follow_the_rom_and_the_wiring_diagram(self) -> None:
        for number, (label, name, wire) in COILS.items():
            row = self.devices["solenoid", number]
            self.assertEqual((label, "motor" if number == 16 else "coil"), (row["label"], row["kind"]), number)
            self.assertEqual([name], self.names("solenoid", number, "rom.diagnostic.name"), number)
            self.assertEqual(wire, row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual([wire.replace("ORN", "ORG") if number < 9 else wire], [code.split()[1] for code in self.names("solenoid", number, "rom.diagnostic.wires")], number)
        for number, (drive, transistor, connector) in SPECIAL.items():
            self.assertEqual([drive], self.names("solenoid", number, "manual.address"), number)
            self.assertEqual((transistor, f"CPU {connector}"), tuple(self.devices["solenoid", number]["wiring"][key] for key in ("driver_transistor", "control_connection")), number)
        self.assertEqual(("relay", "gi", "control_signal"), tuple(self.devices["solenoid", n]["kind"] for n in (10, 11, 23)))

    def test_flash_lamps_are_on_side_b(self) -> None:
        for number, wire in FLASH_WIRES.items():
            row = self.devices["solenoid", number]
            self.assertEqual(("flasher", 4), (row["kind"], row["physical"]["quantity"]), number)
            self.assertEqual(wire, row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual(["ORG " + wire.replace("ORN", "ORG")], self.names("solenoid", number, "rom.diagnostic.wires"), number)
            self.assertIn(f"{INSERT_BULBS[number]} insert" if INSERT_BULBS[number] else "4 playfield", row["physical"]["notes"], number)
            playfield = len(row["spatial"]["placements"])
            self.assertEqual({25: 2, 27: 1, 28: 1, 32: 1}.get(number, 4 - INSERT_BULBS[number]), playfield, number)
        gated = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "relay_gated"}
        self.assertEqual({(self.devices["solenoid", 10]["id"], self.devices["solenoid", n]["id"]) for n in FLASH_WIRES}, gated)

    def test_lamps(self) -> None:
        for number, label in LAMPS.items():
            self.assertEqual(label, self.devices["lamp", number]["label"], number)
        self.assertEqual(set(range(50, 55)), {n for n, row in self.group("lamp").items() if row["spatial"].get("reason") == "cabinet_or_service"})
        self.assertEqual({38: 2, 50: 2}, {n: row["physical"]["quantity"] for n, row in self.group("lamp").items() if row["physical"].get("quantity", 1) != 1})

    def test_mechanisms_name_the_coils_that_the_rom_fires(self) -> None:
        rows = {row["id"].removeprefix("mechanism."): row for row in self.definition["mechanisms"]}
        for name, coils, switches in (("ball-trough", (1, 2), (10, 11, 12, 13)), ("turbo-boost-kicker", (4,), (14,)), ("museum", (6,), (52, 53)), ("bar-motor", (16,), (49, 50, 51)), ("ramp-diverter", (22,), (29,)), ("joker-face", (), (36, 37, 38)), ("left-vuk", (3,), (39,)), ("turbo-bumpers", (17, 18, 19), (54, 55, 56)), ("slingshots", (20, 21), (47, 48))):
            self.assertEqual([self.devices["solenoid", n]["id"] for n in coils], rows[name]["actuators"], name)
            self.assertEqual([self.devices["switch", n]["id"] for n in switches], rows[name]["sensors"], name)
        with self.assertRaisesRegex(ValueError, "does not show"):
            curator._kicks("first ball is served", 4)

    def test_runtime_evidence(self) -> None:
        names, played = curator.readings("btmn_103")
        self.assertEqual((64, 64), (len(names["switch"]), len(names["lamp"])))
        for driver in ("btmn_101", "btmn_106"):
            self.assertEqual((names, played), curator.readings(driver), driver)
        self.assertEqual(({"switch": {}, "lamp": {}, "coil": {}}, played), curator.readings("btmn_g13"))
        for step, coils in (("left turbo bumper, switch 54", [17]), ("center turbo bumper, switch 55", [18]), ("right turbo bumper, switch 56", [19]), ("left slingshot, switch 47", [20]), ("right slingshot, switch 48", [21]), ("the museum kicker kicks its ball up", [6, 16])):
            self.assertEqual(coils, played[step], step)
        self.assertEqual([("RIGHT VUK BOTTOM", "GRN-VIO WHT-YEL"), ("RIGHT VUK TOP", "GRN-VIO WHT-GRN")], [(name, code.rsplit(" ", 1)[0]) for name, code in (names["switch"][52], names["switch"][53])])
        for source in self.definition["sources"]:
            if source["kind"] == "runtime_scenario":
                self.assertEqual(curator.sha(ROOT / source["uri"].removeprefix("internal:")), source["sha256"])

    def test_excerpts(self) -> None:
        recorded = [row for source in self.definition["sources"] for row in source.get("excerpts", [])]
        self.assertEqual(sorted(path.name for path in EXCERPTS.iterdir()), sorted(Path(row[key]).name for row in recorded for key in ("path", "image") if key in row))
        for row in recorded:
            self.assertEqual(curator.sha(ROOT / row["path"]), row["sha256"], row["id"])

    def test_the_targets_of_the_right_bank_agree_with_the_table(self) -> None:
        [place] = self.devices["switch", 43]["spatial"]["placements"]
        self.assertEqual(("Wall.Sw43", 0.014), spatial.table_target(spatial.camera_seed(ROOT), "target-43", place))

    def test_every_machine_shows_the_domes_at_one_place_along_the_panel(self) -> None:
        found = spatial.panel_machines(ROOT)
        self.assertEqual([f"dome-{n}" for n in range(25, 30)], sorted(found))
        for dome, item in found.items():
            self.assertGreaterEqual(len(item["machines"]), 6, dome)
            self.assertEqual([5] if dome != "dome-29" else [4], [row["photos"] for row in item["machines"].values() if row["photos"] > 1], dome)
            self.assertLessEqual(item["apart"], 0.02, dome)

    def test_places(self) -> None:
        placed = {key: row["spatial"]["placements"] for key, row in self.devices.items() if row["spatial"].get("placements")}
        self.assertEqual({"validated"}, {row["provenance"]["status"] for rows in placed.values() for row in rows})
        self.assertEqual({("solenoid", 11): 24, ("solenoid", 29): 4, **{("solenoid", n): 3 for n in (26, 30, 31)}, **{("solenoid", n): 2 for n in (9, 13, 25)}, ("lamp", 38): 2, ("switch", 47): 2, ("switch", 48): 2}, {key: len(rows) for key, rows in placed.items() if len(rows) != 1})
        at = {key: (rows[0]["x"], rows[0]["y"]) for key, rows in placed.items()}
        for left, right in ((11, 12), (12, 13), (17, 18), (18, 19), (23, 21), (22, 24), (54, 55), (55, 56), (36, 37), (51, 50), (47, 48), (33, 41)):
            self.assertLess(at["switch", left][0], at["switch", right][0], (left, right))
        for rear, front in ((54, 55), (56, 55), (33, 34), (34, 35), (41, 42), (42, 43), (36, 39), (29, 22)):
            self.assertLess(at["switch", rear][1], at["switch", front][1], (rear, front))
        # BAT stands behind MAN.
        for word in ((57, 58, 59), (60, 61, 62)):
            self.assertEqual(list(word), sorted(word, key=lambda n: at["lamp", n][0]))
        self.assertTrue(all(at["lamp", n][1] < at["lamp", n + 3][1] for n in (57, 58, 59)))
        self.assertEqual([25, 26, 27], sorted((25, 26, 27), key=lambda n: at["lamp", n][0]))
        for switch, coil in ((39, 3), (52, 6), (53, 6), (49, 16), (54, 17), (55, 18), (56, 19), (10, 1), (13, 2)):
            self.assertEqual(at["switch", switch], at["solenoid", coil], switch)
        for lamp, coil, index in ((15, 25, 0), (16, 25, 1), (20, 26, 0), (40, 27, 0), (48, 28, 0), (32, 9, 0), (47, 12, 0), (56, 14, 0), (55, 32, 0)):
            self.assertEqual(at["lamp", lamp], tuple(placed["solenoid", coil][index][axis] for axis in "xy"), lamp)
        with self.assertRaises((RuntimeError, ValueError)):
            spatial.apply(copy.deepcopy(self.definition), ROOT)

    def test_a_camera_seed_that_fails_its_limits_is_refused(self) -> None:
        seed = spatial.camera_seed(ROOT)
        original = spatial.camera_seed
        for change, message in (
            (lambda s: s["stability"]["parts"]["target-33"].update(mixed=0.03), "target-33"),
            (lambda s: s["drawing"]["reads"].update({"strip-29-corner": [value + 60 for value in s["drawing"]["reads"]["strip-29-corner"]]}), "clear ramp"),
            (lambda s: s["drawing"].update(controls=[name for name in s["drawing"]["controls"] if name != "gate-screw-left"]), "do not enclose"),
            (lambda s: s["table_points"]["target-43"].update(drag_points=[[x + 40, y] for x, y in s["table_points"]["target-43"]["drag_points"]]), "target-43"),
            (lambda s: s["photos"]["ipdb-46893"]["reads"].update({"dome-26": [value + 12 for value in s["photos"]["ipdb-46893"]["reads"]["dome-26"]]}), "dome-26"),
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
        self.assertIn("| 22 | ramp diverter | SP6 | BLU-BLK | Q13 |", KNOWLEDGE.read_text(encoding="utf-8"))

    def test_a_changed_reading_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            evidence = json.loads((ROOT / runtime.OUTPUTS["btmn_101"]).read_text(encoding="utf-8"))
            evidence["runtime"]["observations"]["diagnostic_snapshots"][10]["interpreted_text"] = "KNOCKER | RED"
            path = Path(temporary) / "evidence.json"
            path.write_text(json.dumps(evidence), encoding="utf-8")
            outputs = dict(runtime.OUTPUTS)
            try:
                runtime.OUTPUTS["btmn_101"] = path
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

    @unittest.skipUnless(VPX_ROOT, "PINMAME_VPX_SOURCES_ROOT is not set")
    def test_the_extraction_is_recomputed(self) -> None:
        folder = Path(VPX_ROOT) / spatial.GAME.table.folder / "vpxtool-extract"
        payload = manifest_tool.canonical_bytes(manifest_tool.build_manifest(folder, "btmn_103")) + b"\n"
        self.assertEqual(spatial.GAME.table.manifest_sha256, hashlib.sha256(payload).hexdigest())


if __name__ == "__main__":
    unittest.main()

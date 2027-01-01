"""Hook (Data East 1992): identity, addresses, mechanisms, places, blockers and evidence.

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
import build_hook_1992_runtime_evidence as runtime  # noqa: E402
import curate_hook_1992 as curator  # noqa: E402
import hook_1992_spatial as spatial  # noqa: E402

from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

MACHINE_ID = "data-east.hook.1992"
SLUG = "hook-1992"
DEFINITION = ROOT / f"machines/partial/data-east/{SLUG}.json"
SEED = ROOT / f"tools/seeds/data-east/{SLUG}.json"
REPORT = ROOT / f"reports/spatial/data-east/{SLUG}.json"
KNOWLEDGE = ROOT / f"knowledge/data-east/{SLUG}.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
VPX_ROOT = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
REVIEW_ROOT = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")

UNUSED_SWITCHES = {8, 9, 38, *range(57, 65)}
SWITCHES = {
    1: "Plumb Tilt", 2: "4th Coin", 3: "Credit Button", 7: "Slam Tilt", 10: "Outhole", 11: "Trough #1 Left", 13: "Trough #3 Right", 14: "Shooter Lane", 17: "Left Top Lane", 20: "Right Single Target", 21: "Left Return", 22: "Right Return", 23: "Left Outlane",
    25: "Left Drop Tar. 1 Top", 28: "Left Drop Tar. Bot. 4", 29: "Skill Shot 3", 32: "Skill Shot 1 Lower", 33: "Right 3 Bank Top", 36: "Left Ramp Entr.", 37: "Left Ramp #2", 39: "Right Ramp Entr.", 40: "Right Ramp #2", 44: "Upper 3 Bank Top", 47: "Under Pfld. Trough",
    48: "Power Scoop", 49: "Right 10 Point", 50: "Upper Right R.O.", 51: "Upper Left VUK", 52: "Left Slingshot", 54: "Left Turbo Bumper", 55: "Center Turbo Bumper", 56: "Right Turbo Bumper",
}
LAMPS = {1: "250K", 6: "3 MIL Plus", 7: "Right Ramp AM", 13: "10X", 17: "Backpanel Left", 20: "Laser Kick (Ready)", 25: "Multiball Bottom", 30: "Skillshot Top", 31: "Start Button", 38: "Skull Left Eye", 48: "Skull 20 Million Arrow", 52: "Strike", 58: "5 Million", 62: "Max X Value", 64: "Right Toplane"}
SWITCH_COLUMNS = ["GRN-BRN CN8-1 Q55", "GRN-RED CN8-2 Q54", "GRN-ORN CN8-3 Q53", "GRN-YEL CN8-4 Q52", "GRN-BLK CN8-5 Q51", "GRN-BLU CN8-7 Q50", "GRN-VIO CN8-8 Q49", "GRN-GRY CN8-9 Q48"]
SWITCH_ROWS = ["WHT-BRN CN10-9", "WHT-RED CN10-8", "WHT-ORN CN10-7", "WHT-YEL CN10-6", "WHT-GRN CN10-5", "WHT-BLU CN10-3", "WHT-VIO CN10-2", "WHT-GRY CN10-1"]
LAMP_COLUMNS = ["YEL-BRN CN7-1 Q71", "YEL-RED CN7-2 Q70", "YEL-ORN CN7-3 Q69", "YEL-BLK CN7-4 Q68", "YEL-GRN CN7-6 Q67", "YEL-BLU CN7-7 Q66", "YEL-VIO CN7-8 Q65", "YEL-GRY CN7-9 Q64"]
LAMP_ROWS = ["RED-BRN CN6-1 Q72", "RED-BLK CN6-2 Q73", "RED-ORN CN6-3 Q74", "RED-YEL CN6-5 Q75", "RED-GRN CN6-6 Q76", "RED-BLU CN6-7 Q77", "RED-VIO CN6-8 Q78", "RED-GRY CN6-9 Q79"]
# Address: label, the ROM's name, the wire of the coil as the ROM's coil test prints it, the volts.
COILS = {
    1: ("Outhole", "COIL: OUTHOLE", "VIO-BRN", 32), 2: ("Trough Eject", "COIL: SHOOTER EJECT", "VIO-RED", 32), 3: ("Left VUK", "COIL: LEFT VUK", "VIO-ORG", 50), 4: ("Big Kick (Skill Shot Launch)", "COIL: SKILL SHOT LAUNCH", "VIO-YEL", 50),
    5: ("Drop Target Bank Reset", "COIL: LEFT DROP TARGET", "VIO-GRN", 32), 6: ("Power Scoop", "COIL: RIGHT POWER SCOOP", "VIO-BLU", 50), 8: ("Knocker", "COIL: KNOCKER", "VIO-GRY", 50), 15: ("Laser Kick", "COIL: LASER KICK", "BRN-VIO", 50),
    17: ("Left Turbo Bumper", "COIL: LEFT BUMPER", "BLU-BRN", 32), 18: ("Center Turbo Bumper", "COIL: CENTER BUMPER", "BLU-RED", 32), 19: ("Right Turbo Bumper", "COIL: RIGHT BUMPER", "BLU-ORN", 32),
    20: ("Left Slingshot", "COIL: LEFT SLING", "BLU-YEL", 32), 21: ("Right Slingshot", "COIL: RIGHT SLING", "BLU-GRN", 32), 22: ("Ramp Diverter", "COIL: RIGHT DIVERTER", "BLU-BLK", 32),
}
SPECIAL = {17: ("SP4", "Q11", "CN19-7"), 18: ("SP2", "Q9", "CN19-4"), 19: ("SP1", "Q8", "CN19-3"), 20: ("SP3", "Q10", "CN19-6"), 21: ("SP5", "Q12", "CN19-8"), 22: ("SP6", "Q13", "CN19-9")}
FLASH_WIRES = {9: "BRN-BLK", 12: "BRN-YEL", 13: "BRN-GRN", 14: "BRN-BLU", **{25 + i: f"BLK-{wire}" for i, wire in enumerate(("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY"))}}
CHASE = {1: (37, 51, "CPU CN3-9", "CN2-1/2"), 2: (38, 52, "CPU CN3-8", "CN2-3/4"), 3: (39, 53, "CPU CN3-7", "CN2-6/7")}
PUBLISHED = {
    ("switch", 1): "switch.tilt-plumb-bob", ("switch", 13): "switch.trough-1-nearest-drain", ("switch", 23): "switch.right-return-lane", ("switch", 32): "switch.skill-shot-kicker-saucer", ("switch", 33): "switch.pop-bumper-top-left-stand-up-target",
    ("switch", 50): "switch.upper-playfield-switch.50", ("switch", 51): "switch.left-vuk-kicker", ("lamp", 1): "lamp.outputs-1", ("lamp", 64): "lamp.outputs-64", ("solenoid", 2): "device.trough-eject-ball-release",
    ("solenoid", 11): "device.gi-relay-inverted", ("solenoid", 15): "device.auto-plunge-ball-launch", ("solenoid", 22): "device.diverter", ("solenoid", 25): "device.flash-1b-pirate-town", ("solenoid", 32): "device.flash-8b-top-right-ramp-flasher",
}
OBSERVED = {("switch", 12), ("switch", 13), ("switch", 23), ("solenoid", 15)}
UNPLACED = {*(("switch", n) for n in (10, 11, 14, 31, 37, 39, 40)), *(("lamp", n) for n in (17, 18, 19)), *(("solenoid", n) for n in (1, 2, 13, 25, 30, 51, 52, 53))}


class Hook1992Tests(unittest.TestCase):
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
        self.assertEqual((MACHINE_ID, 1992, 1233, "500-5519-01", "G42EQ-MJYpj"), tuple(machine[key] for key in ("id", "year", "ipdb_id", "model_number", "opdb_id")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"hook_400", "hook_401", "hook_401p", "hook_404", "hook_408", "hook_500", "hook_501", "hook_e406", "hook_f401"}, set(drivers))
        self.assertEqual({name: None if name == "hook_408" else "hook_408" for name in drivers}, {name: row.get("clone_of") for name, row in drivers.items()})
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        owners = {row["machine_id"] for row in load_json(ROOT / "catalog/pinmame.json")["drivers"] if row["id"].startswith("hook_")}
        self.assertEqual({MACHINE_ID}, owners)
        self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        [display] = self.definition["displays"]
        self.assertEqual(("dmd", 128, 16), (display["kind"], display["width"], display["height"]))
        self.assertFalse((ROOT / f"machines/author-ready/data-east/{SLUG}.json").exists())

    def test_published_ids_and_aliases_stay(self) -> None:
        for key, name in PUBLISHED.items():
            self.assertEqual(name, self.devices[key]["id"], key)
        self.assertEqual(["7", "07", "007"], self.names("lamp", 7, "vpe-legacy.lamp"))
        self.assertEqual(["48", "048"], self.names("switch", 48, "vpe-legacy.switch"))
        self.assertEqual(["1", "01", "001"], self.names("solenoid", 1, "vpe-legacy.coil"))
        self.assertEqual([], self.names("switch", 2, "vpe-legacy.switch"))
        for number, name, old in ((14, "device.right-vuk-flasher", ["114"]), (26, "device.flash-2b", ["92", "092"]), (29, "device.flash-5b", ["95", "095"])):
            self.assertEqual((name, old), (self.devices["solenoid", number]["id"], self.names("solenoid", number, "vpe-legacy.lamp")))

    def test_every_address_has_a_disposition(self) -> None:
        switches, lamps, solenoids = self.group("switch"), self.group("lamp"), self.group("solenoid")
        self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(switches))
        self.assertEqual(UNUSED_SWITCHES | {81, 83, 85, 86, 87, 88}, {n for n, row in switches.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 65)), set(lamps))
        self.assertEqual({"used"}, {row["availability"] for row in lamps.values()})
        self.assertEqual(set(range(1, 54)), set(solenoids))
        self.assertEqual({7, 16, 24, *range(33, 37), *range(40, 45), 49, 50}, {n for n, row in solenoids.items() if row["availability"] == "unused"})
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
        for number, (label, name, wire, volts) in COILS.items():
            row = self.devices["solenoid", number]
            self.assertEqual((label, "coil", volts), (row["label"], row["kind"], row["wiring"]["nominal_voltage_v"]), number)
            self.assertEqual([name], self.names("solenoid", number, "rom.diagnostic.name"), number)
            self.assertEqual(wire.replace("ORG", "ORN"), row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual([wire.replace("ORG", "ORN")], [code.split()[1].replace("ORG", "ORN") for code in self.names("solenoid", number, "rom.diagnostic.wires")], number)
            self.assertEqual([row["wiring"]["power_wire"]], [code.split()[0] for code in self.names("solenoid", number, "rom.diagnostic.wires")], number)
        for number, (drive, transistor, connector) in SPECIAL.items():
            self.assertEqual([drive], self.names("solenoid", number, "manual.address"), number)
            self.assertEqual((transistor, f"CPU {connector}"), tuple(self.devices["solenoid", number]["wiring"][key] for key in ("driver_transistor", "control_connection")), number)
        self.assertEqual({3: "Q44 / PPB Q1", 4: "Q43 / PPB Q2", 6: "Q41 / PPB Q3", 8: "Q39 / PPB Q5", 15: "Q24 / PPB Q4"}, {n: self.devices["solenoid", n]["wiring"]["driver_transistor"] for n in (3, 4, 6, 8, 15)})
        self.assertEqual(("relay", "gi", "control_signal"), tuple(self.devices["solenoid", n]["kind"] for n in (10, 11, 23)))

    def test_flash_lamps_are_on_side_b(self) -> None:
        for number, wire in FLASH_WIRES.items():
            row = self.devices["solenoid", number]
            self.assertEqual(("flasher", 4), (row["kind"], row["physical"]["quantity"]), number)
            self.assertEqual(wire, row["wiring"].get("drive_wire", row["wiring"]["control_wire"]), number)
            self.assertEqual(["ORG " + wire.replace("ORN", "ORG")], self.names("solenoid", number, "rom.diagnostic.wires"), number)
        gated = {(row["source"], row["destination"]) for row in self.definition["relationships"] if row["kind"] == "relay_gated"}
        self.assertEqual({(self.devices["solenoid", 10]["id"], self.devices["solenoid", n]["id"]) for n in FLASH_WIRES}, gated)

    def test_the_chase_lights_are_copies_of_three_pia_lines(self) -> None:
        rows = {row["id"]: (row["kind"], row["source"], row["destination"]) for row in self.definition["relationships"]}
        for phase, (line, lamp, control, drive) in CHASE.items():
            self.assertEqual(("direct", self.devices["solenoid", line]["id"], self.devices["solenoid", lamp]["id"]), rows[f"mirrors.chase-{phase}"])
            self.assertEqual(("virtual", "lamp"), (self.devices["solenoid", line]["kind"], self.devices["solenoid", lamp]["kind"]))
            self.assertEqual((control, drive, 12), tuple(self.devices["solenoid", lamp]["wiring"][key] for key in ("control_connection", "drive_connection", "nominal_voltage_v")))
            self.assertNotIn("quantity", self.devices["solenoid", lamp]["physical"])

    def test_lamps(self) -> None:
        for number, label in LAMPS.items():
            self.assertEqual(label, self.devices["lamp", number]["label"], number)
        self.assertEqual(["SKULL 20 MILLION"], self.names("lamp", 61, "rom.diagnostic.name"))
        self.assertEqual(["500K"], self.names("lamp", 2, "rom.diagnostic.name"))
        self.assertEqual({31}, {n for n, row in self.group("lamp").items() if row.get("spatial", {}).get("reason") == "cabinet_or_service"})
        self.assertEqual({21: 2, 40: 3}, {n: row["physical"]["quantity"] for n, row in self.group("lamp").items() if row["physical"]["quantity"] != 1})

    def test_mechanisms_name_the_coils_that_the_rom_fires(self) -> None:
        rows = {row["id"].removeprefix("mechanism."): row for row in self.definition["mechanisms"]}
        for name, coils, switches in (("trough", (1, 2), (10, 11, 12, 13, 14)), ("skill-shot", (4,), (29, 30, 31, 32)), ("left-vuk", (3,), (51,)), ("power-scoop", (6,), (47, 48)), ("drop-targets", (5,), (25, 26, 27, 28)), ("laser-kick", (15,), (23,)), ("diverter", (22,), ()), ("turbo-bumpers", (17, 18, 19), (54, 55, 56)), ("slingshots", (20, 21), (52, 53))):
            self.assertEqual([self.devices["solenoid", n]["id"] for n in coils], rows[name]["actuators"], name)
            self.assertEqual([self.devices["switch", n]["id"] for n in switches], rows[name]["sensors"], name)
        with self.assertRaisesRegex(ValueError, "does not show"):
            curator._kicks("the ROM serves the first ball", 4)

    def test_runtime_evidence(self) -> None:
        for driver in runtime.OUTPUTS:
            self.assertEqual((curator.NAMES, curator.PLAYED), curator.readings(driver), driver)
        for step, coils in (
            ("left turbo bumper switch 54", [17]), ("center turbo bumper switch 55", [18]), ("right turbo bumper switch 56", [19]), ("left slingshot switch 52", [20]), ("right slingshot switch 53", [21]), ("the ROM resets the bank", [5]),
            ("single-ball play: a ball rests on the lower switch 32 of the first hole", [4]), ("single-ball play: a ball rolls into the left outlane, switch 23", [15]), ("multiball: the ROM serves the third ball", [2]),
        ):
            self.assertEqual(coils, curator.PLAYED[step], step)
        self.assertEqual(1, sum(22 in coils for step, coils in curator.PLAYED.items() if not step.startswith("timing: ")))
        self.assertEqual(21, sum(step.startswith(("timing: ", "lit holes, ")) for step in curator.PLAYED))
        note = KNOWLEDGE.read_text(encoding="utf-8")
        for text in ("About 2.8 seconds after Start 23 comes on and 2 serves a ball", "3 releases the locked ball 6.6 seconds after 31", "the rear one in four runs and the middle one in two"):
            self.assertIn(text, note)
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
        self.assertEqual(OBSERVED, {key for key, rows in placed.items() if {row["provenance"]["status"] for row in rows} != {"validated"}})
        self.assertEqual({("solenoid", 11): 20, **{("solenoid", n): 2 for n in (9, 12, 26, 27, 28, 32)}, ("switch", 52): 2, ("switch", 53): 2}, {key: len(rows) for key, rows in placed.items() if len(rows) != 1})
        at = {key: (rows[0]["x"], rows[0]["y"]) for key, rows in placed.items()}
        for left, right in ((17, 18), (18, 19), (54, 56), (23, 21), (22, 24), (43, 35), (48, 32), (51, 17)):
            self.assertLess(at["switch", left][0], at["switch", right][0], (left, right))
        for rear, front in ((25, 26), (26, 27), (27, 28), (29, 30), (30, 32), (33, 34), (34, 35), (41, 42), (42, 43), (44, 45), (45, 46), (54, 55), (47, 48), (51, 36)):
            self.assertLess(at["switch", rear][1], at["switch", front][1], (rear, front))
        self.assertEqual([29, 27, 25], sorted((25, 27, 29), key=lambda n: at["lamp", n][1]))
        self.assertEqual([49, 50, 51], sorted((49, 50, 51), key=lambda n: at["lamp", n][1]))
        self.assertLess(at["lamp", 38][0], at["lamp", 39][0])
        # The six round windows at the right ramp: red, amber, blue from the rear; the four at the left ramp: 4B, 3B, 4B, 3B.
        rows = lambda number, axis: [row[axis] for row in placed["solenoid", number]]
        self.assertLess(max(rows(32, "y")), min(rows(9, "y")))
        self.assertLess(max(rows(9, "y")), min(rows(12, "y")))
        self.assertEqual([28, 27, 28, 27], [number for _, number in sorted((y, number) for number in (27, 28) for y in rows(number, "y"))])
        for switch, coil in ((51, 3), (32, 4), (48, 6), (54, 17), (55, 18), (56, 19), (23, 15)):
            self.assertEqual(at["switch", switch], at["solenoid", coil], switch)
        with self.assertRaises((RuntimeError, ValueError)):
            spatial.apply(copy.deepcopy(self.definition), ROOT)

    def test_open_places_are_named(self) -> None:
        without = {key for key, row in self.devices.items() if row["availability"] == "used" and "spatial" not in row}
        self.assertEqual(UNPLACED, without)
        report = load_json(REPORT)
        named = {name for blocker in report["blockers"] for name in blocker["devices"]}
        ids = {self.devices[key]["id"] for key in UNPLACED | OBSERVED}
        self.assertLessEqual(ids, named)
        self.assertEqual({self.devices[key]["id"] for key in (("lamp", 21), ("lamp", 40), ("solenoid", 11), ("solenoid", 29), ("solenoid", 31))}, named - ids)
        self.assertEqual({self.devices[key]["id"] for key in UNPLACED}, set(report["without_a_position"]))
        for blocker in report["blockers"]:
            self.assertIn("Resolution path: ", blocker["detail"], blocker["id"])

    def test_a_camera_seed_that_fails_its_limits_is_refused(self) -> None:
        changed = copy.deepcopy(spatial.camera_seed(ROOT))
        changed["stability"]["parts"]["target-33"]["mixed"] = 0.03
        original = spatial.camera_seed
        try:
            spatial.camera_seed = lambda root: changed
            with self.assertRaisesRegex(RuntimeError, "target-33"):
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
        self.assertEqual(("partial", False), (report["promotion_decision"]["status"], report["promotion_decision"]["author_ready"]))
        self.assertEqual(sum(len(row.get("spatial", {}).get("placements", [])) for row in self.devices.values()), report["placement_count"] + len(report["raised"]["placements"]))
        self.assertIn("| 19 | right bumper | SP1 | BLU-ORN | Q8 |", KNOWLEDGE.read_text(encoding="utf-8"))

    def test_a_changed_reading_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            evidence = json.loads((ROOT / runtime.OUTPUTS["hook_404"]).read_text(encoding="utf-8"))
            evidence["runtime"]["observations"]["diagnostic_snapshots"][2]["interpreted_text"] = "KNOCKER | RED #O3"
            path = Path(temporary) / "evidence.json"
            path.write_text(json.dumps(evidence), encoding="utf-8")
            outputs = dict(runtime.OUTPUTS)
            try:
                runtime.OUTPUTS["hook_404"] = path
                with self.assertRaisesRegex(ValueError, "the evidence of the ROMs differs"):
                    curator.build_machine()
            finally:
                runtime.OUTPUTS.update(outputs)

    def test_a_run_with_another_picture_of_port_b_is_refused(self) -> None:
        pulse = lambda number, time: [{"event": "solenoid", "number": number, "state": 1, "time_s": time}, {"event": "solenoid", "number": number, "state": 0, "time_s": time + 0.015}]
        reset = [event for number in (*range(37, 45), 51, 52, 53) for event in pulse(number, 0.7)]
        run = {"events": [*reset, {"event": "switch", "time_s": 12.0}, *pulse(44, 17.0)], "steps": [{"label": "left coin switch 6", "switch": 6, "transitions": {"solenoids": [{"number": 44, "states": [1, 0]}]}}]}
        self.assertEqual(1, runtime.port_b("408-game-1", run))
        with self.assertRaisesRegex(ValueError, "another picture"):
            runtime.port_b("408-game-1", {**run, "events": run["events"] + pulse(41, 20.0)})
        with self.assertRaisesRegex(ValueError, "not copies"):
            runtime.port_b("408-game-1", {**run, "events": run["events"] + pulse(37, 20.0)})
        with self.assertRaisesRegex(ValueError, "without a coin"):
            runtime.port_b("408-game-1", {**run, "steps": [{**run["steps"][0], "switch": 17}]})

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
        self.assertEqual(seed["stability"]["parts"], spatial.stable(seed))

    @unittest.skipUnless(VPX_ROOT, "PINMAME_VPX_SOURCES_ROOT is not set")
    def test_the_extraction_is_recomputed(self) -> None:
        folder = Path(VPX_ROOT) / spatial.GAME.table.folder / "extracted-vpxtool"
        self.assertEqual(spatial.GAME.table.manifest_sha256, manifest_tool.check_manifest(folder, "hook_408"))


if __name__ == "__main__":
    unittest.main()

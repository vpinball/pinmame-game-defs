"""Checks of Embryon's definition against its evidence."""
from __future__ import annotations

import copy
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_embryon as curator
import embryon_board
import embryon_gameplay
import embryon_wiring
import by35_auxiliary_lamp_scan
import playfield_register
import embryon_runtime
from build_external_evidence_manifest import check_manifest

EXPECTED_COILS = {1: 14, 2: 15, 3: 10, 4: 11, 5: 12, 6: 13, 7: 6,
                  8: 5, 9: 1, 10: 2, 11: 3, 12: 4, 13: 18, 14: 19, 15: 20}


def contract(record: dict) -> None:
    assert record["coverage"]["status"] == "author_ready" and record["coverage"]["missing"] == []
    assert not record.get("conflicts")
    assert {x["id"] for x in record["drivers"]} == {"embryon", "embryona", "embryonb", "embryonc", "embryond", "embryone"}
    for d in record["drivers"]:
        if d["id"] != "embryon":
            assert d["physical_compatibility"] == "compatible"
            assert [(o["segment_start"], o["width"]) for o in d["display_overrides"]] == [(1, 7), (9, 7), (17, 7), (25, 7)]
    ins = record["inputs"]
    assert {i["binding"]["device"] for i in ins if i["kind"] != "dip_switch"} == set(range(1, 49)) | set(range(81, 89)) | {-7, -6, -5}
    assert {i["binding"]["device"] for i in ins if i["kind"] == "dip_switch"} == set(range(1, 33))
    dips = {i["binding"]["device"]: i for i in ins if i["kind"] == "dip_switch"}
    assert dips[1]["label"] == "Coin chute 1 pricing bit 1"
    assert dips[9]["label"] == "Coin chute 3 pricing bit 9"
    assert dips[17]["label"] == "Coin chute 2 pricing bit 17"
    assert dips[28]["label"] == "Match feature"
    out = record["outputs"]
    assert {x["binding"]["device"] for x in out if x["binding"]["group"] == "pinmame.output.lamp"} == {n for b in (1, 17, 33, 49, 65, 81, 97, 113) for n in range(b, b + 15)}
    coils = [x for x in out if x["binding"]["group"] == "pinmame.output.solenoid"]
    actual = {int(a["value"]): x["binding"]["device"] for x in coils for a in x["aliases"] if a["namespace"] == "manual.self-test"}
    assert actual == EXPECTED_COILS
    unfitted = next(x for x in coils if x["binding"]["device"] == 17)
    assert unfitted["availability"] == "unused" and unfitted["label"] == "Unfitted output 17"
    assert unfitted["provenance"]["status"] == "validated"
    assert {curator.CORE, curator.SOLENOID_SCHEMATIC, curator.RUN, curator.FLIP_RUN,
            curator.RESET_RUN + "-1", curator.RESET_RUN + "-2"} <= set(unfitted["provenance"]["source_refs"])
    switches = {i["binding"]["device"]: i for i in ins if i["binding"]["group"] == "pinmame.input.switch"}
    physical_switches = {n: d for n, d in switches.items() if d["kind"] == "switch" and d["availability"] == "used"}
    assert len(physical_switches) == 45
    assert all(d.get("normally_closed") is False for d in physical_switches.values())
    for n, source in { -7: curator.CABINET_SCHEMATIC, -6: curator.MPU_SCHEMATIC,
                       -5: curator.SOUND_SCHEMATIC, 82: curator.CABINET_SCHEMATIC,
                       84: curator.CABINET_SCHEMATIC }.items():
        assert {curator.CORE, source, "manual.embryon.color"} <= set(switches[n]["provenance"]["source_refs"])
    for n in range(41, 49):
        assert switches[n]["availability"] == "unused"
        assert switches[n]["provenance"]["status"] == "validated"
        assert {curator.MANUAL, curator.SWITCH_SCHEMATIC, curator.SOLENOID_SCHEMATIC,
                curator.CORE} <= set(switches[n]["provenance"]["source_refs"])
    assert switches[17]["physical"]["quantity"] == 2 and switches[17]["normally_closed"] is False
    assert "normally closed" in switches[17]["physical"]["notes"]
    assert all(switches[n]["kind"] == "switch" and switches[n]["spatial"]["reason"] == "cabinet_or_service" for n in (82, 84))
    assert all(next(x for x in coils if x["binding"]["device"] == n)["availability"] == "unused" for n in (7, 8, 9))
    lamps = {x["binding"]["device"]: x for x in out if x["binding"]["group"] == "pinmame.output.lamp"}
    lamp_seed = json.loads((ROOT / "tools/seeds/bally/embryon-1981-lamps.json").read_text(encoding="utf-8"))
    assert all(lamps[int(n)]["label"] == label for n, label in lamp_seed["main"]["labels"].items() if int(n) not in (10, 26, 52, 63))
    # The playfield prints 10,000 and 20,000 where the wiring sheets say 25K and 50K or 20K and 30K.
    for n, value in {10: "10,000", 26: "20,000", 66: "10,000", 82: "20,000", 65: "10,000", 81: "20,000"}.items():
        assert lamps[n]["label"].startswith(value + " ")
    assert all(lamps[n]["availability"] == "unused" and "blinks" in lamps[n]["physical"]["notes"] for n in (52, 63, 117))
    assert {n for n in lamps if n < 65 and lamps[n].get("spatial", {}).get("reason") == "cabinet_or_service"} == {11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62}
    assert lamps[11]["label"] == "SHOOT AGAIN (BACKBOX)" and lamps[11]["availability"] == "used"
    assert lamps[27]["label"] == "MATCH" and lamps[27]["spatial"]["reason"] == "cabinet_or_service"
    assert lamps[56]["kind"] == "flasher" and lamps[56]["physical"]["quantity"] == 5
    assert all(lamps[n]["availability"] == "unused" for n in (72, 88, 104, 120))
    assert sum(lamps[n]["availability"] == "used" for n in lamps if n >= 65) == 27
    assert all(lamps[n + k]["availability"] == "unused" for n in (73, 89, 105, 121) for k in range(7))
    assert lamps[87]["physical"]["quantity"] == 2 and lamps[102]["physical"]["quantity"] == 1
    # W-1255's counts: wire 40 goes to two sockets, wire 45 to one.
    assert (lamps[70]["physical"]["quantity"], lamps[70]["wiring"]["drive_wire"]) == (1, "45")
    assert (lamps[86]["physical"]["quantity"], lamps[86]["wiring"]["drive_wire"]) == (2, "40")
    assert lamps[119]["physical"]["quantity"] == 2 and lamps[103]["physical"]["quantity"] == 2
    lighting = {x["binding"]["device"]: x for x in out if x["binding"]["group"] == "physical.output.gi"}
    assert {n: x["physical"].get("quantity") for n, x in lighting.items()} == {1: 32, 2: None, 4: 3}
    for device in ins + out:
        spatial = device["spatial"]
        assert spatial.get("status") in ("validated", "not_applicable")
        if spatial["status"] == "validated":
            assert len(spatial["placements"]) == (1 if device["binding"]["device"] == 7 and device["kind"] == "switch" else device["physical"].get("quantity", 1)), device["id"]
    excerpts = {e["id"]: e for s in record["sources"] for e in s.get("excerpts", [])}
    assert excerpts["manual-page-22"]["reviewed"] is True
    assert excerpts["manual-pages-10-12"]["reviewed"] is True
    assert next(x for x in coils if x["binding"]["device"] == 18)["kind"] == "coil"


def startup_bank_times(raw: dict) -> dict:
    """Recompute coincident output callbacks inside the host's initial wait."""
    boot = raw["steps"][0]
    assert (boot["type"], boot["label"], boot["seconds"]) == ("wait", "boot stabilization", 25)
    start = next(s["time_s"] for s in raw["snapshots"] if s["label"] == "booted")
    end = next(s["time_s"] for s in raw["snapshots"] if s["label"] == boot["label"])
    times = {"on_s": {}, "off_s": {}}
    for n in range(17, 21):
        events = [e for e in raw["events"] if e.get("event") == "solenoid" and e.get("number") == n]
        assert [e["state"] for e in events[:2]] == [1, 0]
        assert start < events[0]["time_s"] < events[1]["time_s"] < end
        assert next(t["states"] for t in boot["transitions"]["solenoids"] if t["number"] == n)[:2] == [1, 0]
        if n == 17:
            assert len(events) == 2  # The only retained 17 activity is this bank pulse.
        times["on_s"][str(n)] = events[0]["time_s"]
        times["off_s"][str(n)] = events[1]["time_s"]
    for edge in times.values():
        assert max(edge.values()) - min(edge.values()) <= .001
    assert max(times["on_s"].values()) < min(times["off_s"].values())
    return times


class EmbryonTests(unittest.TestCase):
    def test_contract_and_mutation_guard(self):
        data = curator.build()
        contract(data)
        for n in (-7, -6, -5, 82, 84):
            for value in (None, True):
                altered = copy.deepcopy(data)
                switch = next(x for x in altered["inputs"] if x["binding"]["group"] == "pinmame.input.switch" and x["binding"]["device"] == n)
                if value is None:
                    del switch["normally_closed"]
                else:
                    switch["normally_closed"] = value
                with self.assertRaises(AssertionError):
                    contract(altered)
            altered = copy.deepcopy(data)
            switch = next(x for x in altered["inputs"] if x["binding"]["group"] == "pinmame.input.switch" and x["binding"]["device"] == n)
            switch["provenance"]["source_refs"] = [curator.CORE]
            with self.assertRaises(AssertionError):
                contract(altered)
        altered = copy.deepcopy(data)
        altered["drivers"][1]["physical_compatibility"] = "identical"
        with self.assertRaises(AssertionError):
            contract(altered)
        altered = copy.deepcopy(data)
        next(x for x in altered["outputs"] if x["id"] == "solenoid.17")["availability"] = "unknown"
        with self.assertRaises(AssertionError):
            contract(altered)
        altered = copy.deepcopy(data)
        next(x for x in altered["inputs"] if x["id"] == "switch.41")["provenance"]["source_refs"] = [curator.CORE]
        with self.assertRaises(AssertionError):
            contract(altered)
        altered = copy.deepcopy(data)
        next(x for x in altered["outputs"] if x["id"] == "lamp.11")["availability"] = "unused"
        with self.assertRaises(AssertionError):
            contract(altered)
        altered = copy.deepcopy(data)
        next(x for x in altered["outputs"] if x["id"] == "lamp.70")["physical"]["quantity"] = 2
        with self.assertRaises(AssertionError):
            contract(altered)
        altered = copy.deepcopy(data)
        next(x for x in altered["outputs"] if x["binding"]["group"] == "pinmame.output.solenoid" and x["binding"]["device"] == 14)["binding"]["device"] = 15
        with self.assertRaises(AssertionError):
            contract(altered)

    def test_excerpt_guard_rejects_modified_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "excerpt.md"
            path.write_bytes(curator.EXCERPT.read_bytes() + b"mutation")
            with mock.patch.object(curator, "EXCERPT", path):
                with self.assertRaises(ValueError):
                    curator.build()

    def test_schema_and_repository_validation(self):
        from jsonschema import Draft202012Validator
        from pinmame_game_defs.validation import validate_machine
        data = curator.build()
        schema = json.loads((ROOT / "schemas/machine.schema.json").read_text(encoding="utf-8"))
        self.assertEqual([], list(Draft202012Validator(schema).iter_errors(data)))
        self.assertEqual([], validate_machine(data, ROOT))

    def test_every_placement_is_a_measured_opening(self):
        data = curator.build()
        board = embryon_board.Board(ROOT)
        points = {(p["x"], p["y"]) for p in board.positions.values()}
        total = 0
        for device in data["inputs"] + data["outputs"]:
            for placement in device["spatial"].get("placements", []):
                total += 1
                self.assertIn((placement["x"], placement["y"]), points)
                self.assertEqual("validated", placement["provenance"]["status"])
                self.assertTrue([r for r in placement["provenance"]["source_refs"] if r.startswith("photo.embryon.")], placement["id"])
        self.assertEqual(170, total)
        self.assertEqual(["gi-1", "gi-8", "lamp-119-flipsave", "release-front", "release-rear", "saucer-arrow"], board.on_scan_only())
        outputs = {d["id"]: d for d in data["outputs"]}
        for name in ("lamp.54", "lamp.103", "lamp.119"):
            self.assertIn("the position rests on the scan", outputs[name]["physical"]["notes"])
        self.assertIn("placements 1 and 8", outputs["gi.general-illumination"]["physical"]["notes"])

    def test_positions_outside_the_controls_pass_the_hold_out(self):
        board = embryon_board.Board(ROOT)
        outside = {name: found["extrapolation"] for name, found in board.positions.items() if "extrapolation" in found}
        self.assertEqual({"gi-22", "outhole-switch"}, set(outside))
        self.assertEqual("playfield-scan", board.positions["gi-22"]["page"])
        report = (ROOT / "reports/spatial/bally/embryon-1981.md").read_text(encoding="utf-8")
        for name, found in outside.items():
            self.assertLessEqual(found["disagreement"], .02)
            self.assertEqual(2, len(found["pages"]))
            for page, value in found["pages"].items():
                self.assertGreaterEqual(value["hold_out_distance"], 2 * value["beyond_hull"])
                self.assertLessEqual(value["worst_held_out_error"], .02)
                self.assertIn(f"| {name} | {page} | {value['beyond_hull']:.4f} | {value['held_out']} | {value['hold_out_distance']:.4f} | {value['worst_held_out_error']:.4f} |", report)

    def test_no_two_devices_of_a_kind_share_an_opening(self):
        places = [name for number, names in embryon_board.LAMP_PLACES.items() for name in names]
        self.assertEqual(len(places), len(set(places)))
        self.assertFalse(set(places) & set(embryon_board.GI_PLACES))
        switches = [name for names in embryon_board.SWITCH_PLACES.values() for name in names]
        self.assertEqual(len(switches), len(set(switches)))

    def test_a_moved_read_is_refused(self):
        seed = json.loads((ROOT / embryon_board.SEED_PATH).read_text(encoding="utf-8"))
        for position in ("lamp-43", "captive-lamp-centre", "gi-4"):
            altered = copy.deepcopy(seed)
            found = altered["positions"][position]
            read = altered["pages"][found["page"]]["reads"][found["read"]]
            read["pixel"] = [read["pixel"][0] * 1.1, read["pixel"][1]]
            with self.assertRaises(ValueError, msg=position):
                playfield_register.evaluate(altered, {})

    def test_a_table_object_away_from_its_opening_is_noticed(self):
        board = embryon_board.Board(ROOT)
        curator.build(board)
        geometry, bulbs = json.loads(curator.SPATIAL_SEED.read_bytes()), json.loads(curator.BULB_SEED.read_bytes())
        self.assertIn("96 of 102", embryon_board.report_tables(board, geometry, bulbs)["NEAR"])
        geometry["objects"]["Kicker.sw4"][0] -= 30
        with self.assertRaises(ValueError):
            embryon_board.report_tables(board, geometry, bulbs)

    def test_published_identifiers_remain(self):
        data = curator.build()
        placements = {p["id"] for d in data["inputs"] + data["outputs"] for p in d["spatial"].get("placements", [])}
        for identifier in ("placement.switch.35-1", "placement.switch.36-1", "placement.switch.17-2", "placement.switch.2-3", "placement.solenoid.46-2", "placement.lamp-1-bulb1",
                           "placement.lamp-119-bulb119", "placement.lamp-12-bumperbulb1", "placement.lamp-87-bulb-prim-016", "placement.lamp-87-bulb-prim-017"):
            self.assertIn(identifier, placements)
        self.assertEqual([f"display.{n}" for n in range(1, 7)], [d["id"] for d in data["displays"]])
        self.assertEqual([(2, 6), (10, 6), (18, 6), (26, 6), (35, 2), (38, 2)], [(d["segment_start"], d["width"]) for d in data["displays"]])

    def test_wiring_follows_the_excerpt(self):
        """The curator's tables against the rows of the transcribed sheets."""
        text = (ROOT / "evidence/excerpts/bally.embryon.1981/wiring-sheets.md").read_text(encoding="utf-8")
        rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in text.splitlines() if line.startswith("| ")]
        seed = json.loads((ROOT / "tools/seeds/bally/embryon-1981-lamps.json").read_text(encoding="utf-8"))
        labels = {(row[0], row[1]): row[2].replace('"', "") for row in rows if len(row) == 3}
        for number, key in {**embryon_wiring.MAIN_LAMPS, **embryon_wiring.BACK_BOX_LAMPS}.items():
            literal = labels[key]
            expected = {53: "5X BONUS", 56: "TO PIN 3 LAMP FLASH DRIVER", 11: "SHOOT AGAIN", 29: "HIGH SCORE"}.get(number, seed["main"]["labels"][str(number)].replace(" BACKGLASS", ""))
            self.assertEqual(expected, literal, number)
        words = {1: "SINGLE DROP TARGET RESET", 2: "LEFT 3", 3: "TOP 3", 4: "SAUCER", 5: "OUTHOLE", 10: "LEFT TOP", 11: "LEFT BOTTOM", 12: "RIGHT TOP", 13: "RIGHT BOTTOM",
                 14: "LEFT SLING", 15: "RIGHT SLING", 20: "RIGHT OUTLANE", 46: "RIGHT FLIPPER", 48: "LEFT FLIPPER"}
        for number, word in words.items():
            self.assertTrue(labels[embryon_wiring.COILS[number]].startswith(word), number)
        matrix = [row for row in rows if len(row) == 8 and row[0].startswith("I ")]
        self.assertEqual(list(embryon_wiring.PLAYFIELD_RETURNS), [(row[1], row[2]) for row in matrix])
        strobes = [row for row in rows if len(row) == 3 and row[0].startswith("ST ")]
        self.assertEqual(list(embryon_wiring.PLAYFIELD_STROBES), [(row[1], row[2]) for row in strobes])
        switch_words = {1: "REBOUND", 4: "SAUCER", 5: "OUTHOLE", 7: "TILT", 8: "OUTHOLE", 12: '"A"', 13: '"B"', 14: "RIGHT OUTLANE", 15: "LEFT OUTLANE", 17: "SINGLE DROP", 18: "SPINNER",
                        28: "LEFT SIDE CAPTIVE", 29: "RIGHT UPPER", 30: "RIGHT LOWER", 31: "LEFT LOWER", 32: "LEFT UPPER", 33: "RIGHT CENTER INSIDE", 34: "LEFT CENTER INSIDE", 35: "RIGHT SLING", 40: "LEFT TOP"}
        for number, word in switch_words.items():
            strobe, line = divmod(number - 1, 8)
            self.assertIn(word, matrix[line][3 + strobe], number)
            self.assertEqual((matrix[line][1], matrix[line][2]), tuple(embryon_wiring.switch_wiring(number)[k] for k in ("return_wire", "return_connection")))
        harness = (ROOT / "evidence/excerpts/bally.embryon.1981/schematic-connector-tables.md").read_text(encoding="utf-8").split("W-1255", 1)[1]
        for row in seed["aux"]:
            if row["public_lamp"] in embryon_wiring.AUXILIARY_LAMPS:
                self.assertIn(f"| {embryon_wiring.AUXILIARY_LAMPS[row['public_lamp']]} | {row['connector']}-{row['pin']} |", harness)

    def test_gameplay_summary_carries_the_mechanisms(self):
        summary = json.loads(curator.GAMEPLAY_EVIDENCE.read_bytes())
        steps = {step["label"]: step["coils"] for step in summary["steps"]}
        for label, coils in {"right slingshot": [15], "left slingshot": [14], "right bottom bumper": [13], "right top bumper": [12], "left bottom bumper": [11], "left top bumper": [10],
                             "top drop target 22 down: bank complete": [3], "left drop target 27 down: bank complete": [], "left captive ball target behind the open bank": [2],
                             "back target restores the circuit": [1], "ball enters the saucer with the lock lit": [5], "back target restores with a ball in the saucer": [1, 4],
                             "right flipper button held during Flipsave": [], "right flipper matrix contact held during Flipsave": [20], "bumper after the tilt": []}.items():
            self.assertEqual(coils, steps[label], label)
        for run, seconds in summary["seconds_from_the_back_target_to_each_coil"].items():
            self.assertTrue(4 < seconds["4"] < 5 if run[:8] in ("embryonc", "embryond") else seconds["4"] < .4, run)
        self.assertEqual({"embryon", "embryona", "embryonb", "embryonc", "embryond"}, {run["game"] for run in summary["runs"].values()})
        for name, run in [*summary["runs"].items(), *summary["older_runs"].items()]:
            for number, row in run["outputs_without_a_lamp"].items():
                self.assertEqual(row["changes_outside_the_service_tests"], row["with_the_whole_row"] + 2 * row["flickers"], (name, number))
                self.assertTrue(row["flickers"] == 0 or number == "52")

    def test_auxiliary_selectors(self):
        scan = json.loads(curator.AUX_SCAN_EVIDENCE.read_bytes())
        self.assertIn("embryon-1981", by35_auxiliary_lamp_scan.GAMES)
        self.assertEqual({"embryon", "embryona", "embryonb", "embryonc", "embryond"}, set(by35_auxiliary_lamp_scan.GAMES["embryon-1981"]))
        self.assertEqual(5, json.dumps(scan).count('"selectors": [0, 1, 2, 3, 4, 5, 6, 7]'))

    def test_check_is_read_only_and_detects_drift(self):
        paths = [curator.OUTPUT] + [target for target, _ in curator.TEXT_SEEDS.values()]
        before = [p.read_bytes() for p in paths]
        for _ in range(2):
            subprocess.run([sys.executable, "-B", str(ROOT / "tools/curate_embryon.py"), "--check"], cwd=ROOT, check=True, capture_output=True)
        self.assertEqual(before, [p.read_bytes() for p in paths])
        with tempfile.TemporaryDirectory() as directory:
            drifted = Path(directory) / "record.json"
            drifted.write_bytes(b"{}\n")
            with mock.patch.object(curator, "OUTPUT", drifted), mock.patch.object(sys, "argv", ["curator", "--check"]):
                with self.assertRaises(SystemExit):
                    curator.main()
            with mock.patch.object(curator, "RETIRED_PARTIAL", drifted), mock.patch.object(sys, "argv", ["curator", "--check"]):
                with self.assertRaises(SystemExit):
                    curator.main()

    @unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional VPX evidence root not configured")
    def test_external_extraction_and_script(self):
        root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally/embryon-1981/local-v1.4/extraction"
        self.assertEqual("77e7c44ae196fed770dc82cbf2adedd0f725a409ee5230e10818b02d5b9ccae9", check_manifest(root, "embryon"))
        script = (root / "script.vbs").read_bytes()
        self.assertEqual("60703a639ca2d19a2a4caf2501e2ae62c38c4e76c568f58aa64e9aa2661fde75", hashlib.sha256(script).hexdigest())
        text = script.decode("latin-1").lower()
        for fragment in ("solcallback(1)", "dtright.soldropup", "solcallback(2)", "dtleft.soldropup", "solcallback(3)", "dtcenter.soldropup", "solcallback(4)", "solsaucereject", "solcallback(5)", "soltroughout", "solcallback(20)", "solrlflipper", "bstrough.initsw 0, 8, 5"):
            self.assertIn(fragment, text)
        seed = json.loads(curator.SPATIAL_SEED.read_text(encoding="utf-8"))
        for name, expected in seed["objects"].items():
            raw = json.loads((root / "gameitems" / (name + ".json")).read_text(encoding="utf-8"))
            obj = next(iter(raw.values()))
            if name.startswith("Wall."):
                points = obj["drag_points"]
                if "Slingshot" in name:
                    i = next(i for i, point in enumerate(points) if point["is_slingshot"])
                    actual = [(points[i][a] + points[(i + 1) % len(points)][a]) / 2 for a in ("x", "y")]
                else:
                    actual = [sum(p[a] for p in points) / len(points) for a in ("x", "y")]
            else:
                actual = [obj["center"]["x"], obj["center"]["y"]]
            self.assertEqual(expected, actual, name)
        modern = root.parent.parent / "unclepaulie-2.0.2/extraction"
        self.assertEqual("b54f92817455a7da1716c7929adafab4bf96acfe3a30093d87fa2649eede89d8", check_manifest(modern, "embryond"))
        self.assertEqual("7c4630d1d1805020b24b578013a5ad3255ee943495a6931c69ec2c7a427d503e", hashlib.sha256((modern / "script.vbs").read_bytes()).hexdigest())
        table = modern.parent / "download/Embryon (Bally 1981) w VR Room v2.0.2.vpx"
        self.assertEqual("b825e72293a452017a28f5ece39ed71b8fd6ab28edfdf6d0aef9addb14e5bb83", hashlib.sha256(table.read_bytes()).hexdigest())
        library = (root.parent.parent / "libraries/core.vbs").read_bytes()
        self.assertEqual("a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69", hashlib.sha256(library).hexdigest())
        code = library.decode("latin-1").lower()
        self.assertIn("controller.switch(mquecopy) = true", code)
        self.assertIn("controller.switch(mquecopy) = false", code)

    @unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
    def test_external_manual(self):
        directory = Path(os.environ["PINMAME_MANUALS_ROOT"]) / "by-machine/bally.embryon.1981"
        path = directory / "Embryon-arcarc.pdf"
        self.assertEqual("bca8ac2a339d9b49631f579d90c516cae2713fec5cfe149c2024a7ed23eb03f2", hashlib.sha256(path.read_bytes()).hexdigest())
        full = directory / "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf"
        self.assertEqual("55c800db586661821e84300aaf57fa24d825a492e78a94d41130b5916dcbe07b", hashlib.sha256(full.read_bytes()).hexdigest())
        self.assertEqual("c92a259d772ae57e6e99e3b62135307c76e71f281536ce0e7daa8fa01aa67029", hashlib.sha256((directory / "embryon_schematics.zip").read_bytes()).hexdigest())
        for name, digest in [("lamp.tif", "7e618f66ec4844a71114e2af264aaa9f4d92b32342ee30789faf348ad320315f"), ("lampaux.tif", "21e883165297b2052e364249eac59d64a2b1aaad3cffdb30f0d6e8c7d34dc9f9"), ("wiring1.tif", "470792c15ef8907ab1524634b99ce787472a10d3a0eed87125c518f3c18618f5"), ("switch.tif", "cd75ab89604b39a2b755f46ae2c3d4682ac50f982ef78b028e0cff92c2d0383f"), ("sol.tif", "cbda1f7f1c2f184f1ec339aa6ff0716ca40ae02684c8a06ceb5b5475dee7bd43")]:
            self.assertEqual(digest, hashlib.sha256((directory / "ipdb-schematics" / name).read_bytes()).hexdigest())
            with zipfile.ZipFile(directory / "embryon_schematics.zip") as archive:
                member = next(m for m in archive.namelist() if Path(m).name.lower() == name)
                self.assertEqual(digest, hashlib.sha256(archive.read(member)).hexdigest())
        for name, digest in [("switch1.tif", "8395c33a4cd59785f39b546e5dca73b35a6049e2463062606980997a0e041496"),
                             ("mpu.tif", "edb79950e418341c862666e69eef28f8292bbd641a8eb8622fbaca9a485477f3"),
                             ("sound.tif", "d364f4e7c2483f200d96e484c4ce3fd20c9799ac760fa71bd542fc0dd77410d8"),
                             ("wiring2.tif", "f93f47176a0192d0c8b687fd8f40ae94b76943396ebbc77d07483dd306060e45")]:
            self.assertEqual(digest, hashlib.sha256((directory / "ipdb-schematics" / name).read_bytes()).hexdigest())
            with zipfile.ZipFile(directory / "embryon_schematics.zip") as archive:
                member = next(m for m in archive.namelist() if Path(m).name.lower() == name)
                self.assertEqual(digest, hashlib.sha256(archive.read(member)).hexdigest())
        # Derivation and geometry are portable across supported renderer versions;
        # committed image hashes are independently enforced by the curator.
        import render_excerpt_image
        from PIL import Image
        color = next(s for s in curator.build()["sources"] if s["id"] == "manual.embryon.color")
        self.assertEqual({"switch17-series-p40.webp", "a10-flasher.webp",
                          "solenoid-unfitted.webp", "solenoid-continuous.webp",
                          "service-cabinet-switches.webp", "cpu-diagnostic-contact.webp",
                          "sound-diagnostic-contact.webp"},
                         {Path(e["image"]).name for e in color["excerpts"]})
        for excerpt in color["excerpts"]:
            page, box = excerpt["locator"].removeprefix("PDF page ").split(", crop box ")
            output = mock.Mock()
            derivation, _ = render_excerpt_image.render(
                full, int(page), output, tuple(float(v) for v in box.split(",")),
                render_excerpt_image.DEFAULT_MIN_GLYPH_PIXELS,
                render_excerpt_image.DEFAULT_MAX_WIDTH, 80, rotate=270, color=False)
            self.assertEqual(excerpt["image_derivation"], derivation)
            output.write_bytes.assert_called_once()
            rendered = output.write_bytes.call_args.args[0]
            with Image.open(io.BytesIO(rendered)) as actual, Image.open(ROOT / excerpt["image"]) as committed:
                self.assertEqual(committed.size, actual.size)

    @unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
    def test_retained_photographs(self):
        root = Path(os.environ["PINMAME_MANUALS_ROOT"])
        self.assertEqual(embryon_board.PINSIDE_MANIFEST_SHA256, check_manifest(root / embryon_board.PINSIDE, "embryon"))
        self.assertEqual(embryon_board.LIBRARY_SCAN_MANIFEST_SHA256, check_manifest(root / embryon_board.LIBRARY_SCAN, "embryon"))
        for name, page in json.loads((ROOT / embryon_board.SEED_PATH).read_bytes())["pages"].items():
            if name != "playfield-scan":
                self.assertEqual(page["image"]["sha256"], hashlib.sha256((root / page["image"]["path"]).read_bytes()).hexdigest(), name)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
    def test_gameplay_summary_is_rebuilt_from_the_retained_runs(self):
        from pinmame_game_defs.jsonio import canonical_bytes
        summary = embryon_gameplay.build(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]))
        self.assertEqual(curator.GAMEPLAY_EVIDENCE.read_bytes(), canonical_bytes(summary))

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
    def test_external_trace_and_mapping_mutation(self):
        path = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "embryon-1981/harness/solenoid-run-1.json"
        self.assertEqual(EXPECTED_COILS, embryon_runtime.verify_trace(path))
        raw = json.loads(path.read_bytes())
        compact = json.loads(curator.RUNTIME_EVIDENCE.read_text(encoding="utf-8"))
        original_scenario = path.parent.parent / "solenoid-test.json"
        scenario = ROOT / "tools/harness-scenarios/by35/embryon-solenoid-test.json"
        self.assertEqual(raw["scenario"]["sha256"], hashlib.sha256(original_scenario.read_bytes()).hexdigest())
        self.assertEqual(original_scenario.read_bytes().replace(b"\r\n", b"\n"), scenario.read_bytes())
        self.assertEqual(raw["library_sha256"], compact["library_sha256"])
        for row in compact["observations"]:
            edge = {"event": "solenoid", "number": row["public"], "state": 1, "time_s": row["edge_s"]}
            self.assertIn(edge, raw["events"])
            display = next(e for e in raw["events"] if e.get("event") == "display" and e.get("index") == 0 and e["time_s"] == row["display_s"])
            self.assertEqual(row["segments"], display["segments"][-2:])
            self.assertEqual(row["self_test"], embryon_runtime.SEGMENTS[row["segments"][0]] * 10 + embryon_runtime.SEGMENTS[row["segments"][1]])
        bank = compact["startup_continuous_bank"]["runs"]["solenoid-self-test"]
        self.assertEqual({k: bank[k] for k in ("on_s", "off_s")}, startup_bank_times(raw))
        wrong = dict(EXPECTED_COILS, **{})
        wrong[1] = 15
        with mock.patch.object(embryon_runtime, "EXPECTED", wrong):
            with self.assertRaises(ValueError):
                embryon_runtime.verify_trace(path)
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "run.json"
            changed.write_bytes(path.read_bytes() + b" ")
            with self.assertRaises(ValueError):
                embryon_runtime.verify_trace(changed)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
    def test_flipper_snapshots(self):
        path = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "embryon-1981/harness/flipper-run-1.json"
        raw_bytes = path.read_bytes()
        self.assertEqual("5edf495a5eab7262fcd3fb9d7d7ae3d7506f193bf705d2ac8c376e2c22e647b7", hashlib.sha256(raw_bytes).hexdigest())
        raw = json.loads(raw_bytes)
        self.assertIsNone(raw["failure"])
        scenario = ROOT / "tools/harness-scenarios/by35/embryon-flippers-and-tilt.json"
        original = path.parent.parent / "flippers-and-tilt.json"
        self.assertEqual(raw["scenario"]["sha256"], hashlib.sha256(original.read_bytes()).hexdigest())
        self.assertEqual(original.read_bytes().replace(b"\r\n", b"\n"), scenario.read_bytes())
        compact = json.loads(curator.FLIP_EVIDENCE.read_bytes())
        self.assertEqual(raw["library_sha256"], compact["library_sha256"])
        for row in compact["observations"]:
            sample = next(s for s in raw["snapshots"] if s["label"] == row["label"])
            self.assertEqual(row["time_s"], sample["time_s"])
            self.assertEqual(row["active_solenoids"], sample["active_solenoids"])

    def test_bulbs_and_physical_part_contract(self):
        record = curator.build()
        lamps = {d["binding"]["device"]: d for d in record["outputs"] if d["binding"]["group"] == "pinmame.output.lamp"}
        placed = [d for d in lamps.values() if d.get("spatial", {}).get("placements")]
        self.assertEqual(72, len(placed))
        self.assertEqual(80, sum(len(d["spatial"]["placements"]) for d in placed))
        coils = {d["binding"]["device"]: d for d in record["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
        self.assertEqual("FO-36-7000", coils[18]["physical"]["part_number"])
        self.assertEqual("AQ-25-500/34-4500", coils[46]["physical"]["part_number"])
        self.assertEqual("AO-27-1300", coils[20]["physical"]["part_number"])
        for lamp, coil in ((12, 13), (28, 12), (44, 11), (60, 10)):
            p = lamps[lamp]["spatial"]["placements"][0]
            q = coils[coil]["spatial"]["placements"][0]
            self.assertLess(((1257 * (p["x"] - q["x"])) ** 2 + (1974 * (p["y"] - q["y"])) ** 2) ** .5, 5)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bulbs.json"
            path.write_bytes(curator.BULB_SEED.read_bytes() + b" ")
            with mock.patch.object(curator, "BULB_SEED", path), self.assertRaises(ValueError):
                curator.build()

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
    def test_single_drop_causality_and_mutation(self):
        root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "embryon-1981"
        compact = json.loads(curator.RESET_EVIDENCE.read_bytes())
        scenario = ROOT / "tools/harness-scenarios/by35/embryon-single-drop.json"
        original = root / "single-drop.json"
        self.assertEqual(compact["scenario_sha256"], hashlib.sha256(original.read_bytes()).hexdigest())
        self.assertEqual(original.read_bytes().replace(b"\r\n", b"\n"), scenario.read_bytes())
        self.assertEqual(2, len(compact["runs"]))
        for run in compact["runs"]:
            raw_bytes = (root / run["raw_path"]).read_bytes()
            self.assertEqual(run["raw_sha256"], hashlib.sha256(raw_bytes).hexdigest())
            raw = json.loads(raw_bytes)
            self.assertEqual(run["library_sha256"], raw["library_sha256"])
            self.assertEqual(compact["scenario_sha256"], raw["scenario"]["sha256"])
            self.assertEqual(run["phases"], embryon_runtime.verify_single_drop(raw))
            self.assertEqual(run["reset_edges"], [e for e in raw["events"] if e.get("event") == "solenoid" and e.get("number") == 1])
            altered = copy.deepcopy(raw)
            phase = next(s for s in altered["steps"] if s["label"] == "NC back target restores")
            phase["transitions"]["solenoids"] = []
            with self.assertRaises(ValueError):
                embryon_runtime.verify_single_drop(altered)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional review evidence root not configured")
    def test_lamp_seed_matches_current_primary_and_schematic(self):
        root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "embryon-1981"
        primary = json.loads((root / "primary-main-lamps.json").read_text(encoding="utf-8"))
        schematic = json.loads((root / "terra-schematics/mapping.json").read_text(encoding="utf-8"))
        seed = json.loads((ROOT / "tools/seeds/bally/embryon-1981-lamps.json").read_text(encoding="utf-8"))
        self.assertEqual(primary, seed["main"])
        self.assertEqual(schematic["a9_outputs_including_selector7"], seed["aux"])
        self.assertEqual({str(row["public_lamp"]): row["scr"] for row in schematic["a5_outputs"]}, seed["main_scr"])

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional runtime evidence root not configured")
    def test_standard_runtime_bundle_matches_raw_runs(self):
        root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "embryon-1981"
        bundle = json.loads((ROOT / "evidence/runtime/by35/embryon-1981-harness.json").read_bytes())
        self.assertEqual(bundle["source"]["sha256"], check_manifest(root / "harness", "embryon"))
        runtime = bundle["runtime"]
        bank = json.loads(curator.RUNTIME_EVIDENCE.read_bytes())["startup_continuous_bank"]
        self.assertEqual([17, 18, 19, 20], bank["public_addresses"])
        self.assertEqual({r["name"] for r in runtime["raw_runs"]}, set(bank["runs"]))
        self.assertEqual({str(k): v for k, v in EXPECTED_COILS.items()}, runtime["observations"]["physical_service_solenoid_to_public"])
        self.assertEqual(4, len(runtime["raw_runs"]))
        all_lamps, all_coils, normal_lamps = set(), set(), set()
        states = set()
        for run in runtime["raw_runs"]:
            relative = Path(run["retained_from"]).relative_to("review-artifacts/embryon-1981")
            raw_bytes = (root / relative).read_bytes()
            self.assertEqual(run["sha256"], hashlib.sha256(raw_bytes).hexdigest())
            raw = json.loads(raw_bytes)
            self.assertIsNone(raw["failure"])
            self.assertEqual(runtime["emulator"]["sha256"], raw["library_sha256"])
            self.assertEqual(run["scenario_sha256"], raw["scenario"]["sha256"])
            self.assertEqual(run["action_count"], len(raw["steps"]))
            self.assertEqual(run["snapshot_count"], len(raw["snapshots"]))
            self.assertEqual(run["initial_switches"], raw["initial_switches"])
            self.assertEqual([] if run["name"] == "solenoid-self-test" else [{"state": 1, "switch": 8}], raw["initial_switches"])
            scenario_name = raw["scenario"]["path"].replace("\\", "/").rsplit("/", 1)[-1]
            scenario_bytes = (root / scenario_name).read_bytes()
            self.assertEqual(raw["scenario"]["sha256"], hashlib.sha256(scenario_bytes).hexdigest())
            self.assertEqual(scenario_bytes.replace(b"\r\n", b"\n"), (ROOT / run["scenario_path"]).read_bytes())
            self.assertEqual({"type": "wait", "label": "boot stabilization", "seconds": 25}, json.loads(scenario_bytes)["actions"][0])
            pulse = bank["runs"][run["name"]]
            self.assertEqual(run["sha256"], pulse["raw_trace_sha256"])
            self.assertEqual({k: pulse[k] for k in ("on_s", "off_s")}, startup_bank_times(raw))
            altered = copy.deepcopy(raw)
            edge = next(e for e in altered["events"] if e.get("event") == "solenoid" and e.get("number") == 20)
            edge["time_s"] += .01
            with self.assertRaises(AssertionError):
                startup_bank_times(altered)
            states.add(raw["work_dir"])
            lamps = {e["number"] for e in raw["events"] if e.get("event") == "lamp" and e.get("state") == 1}
            coils = {e["number"] for e in raw["events"] if e.get("event") == "solenoid" and e.get("state") == 1}
            all_lamps.update(lamps)
            if run["name"] != "solenoid-self-test":
                normal_lamps.update(lamps)
            all_coils.update(coils)
            observations = runtime["observations"]["runs"][run["name"]]
            self.assertIn("startup_continuous_bank", observations["note"])
            self.assertEqual(sorted(coils), observations["solenoid_addresses_seen"])
            for action in observations.get("named_action_observations", []):
                self.assertEqual([], action["observed_switch_addresses"])
                self.assertEqual([action["input_address"]], action["host_stimulus_switch_addresses"])
                label = action["label"].removesuffix(" (held)")
                step = next(s for s in raw["steps"] if s["label"] == label)
                self.assertEqual(sorted(c["number"] for c in step["transitions"]["solenoids"]), action["transitioned_solenoid_addresses"])
                if action["label"].endswith(" (held)"):
                    snapshot = next(s for s in raw["snapshots"] if s["label"] == action["label"])
                    self.assertEqual(snapshot["active_solenoids"], action["active_solenoid_addresses"])
        self.assertEqual(4, len(states))
        self.assertEqual(sorted(all_lamps), runtime["observations"]["lamp_addresses_seen"])
        self.assertEqual(sorted(normal_lamps), runtime["observations"]["lamp_addresses_driven_outside_self_test"])
        self.assertTrue({52, 63, 72, 88, 104, 117, 120} <= normal_lamps)
        self.assertEqual(sorted(all_coils), runtime["observations"]["solenoid_addresses_seen"])
        source = root.parent.parent / "source-checkouts/pinmame-46e1a01a/src/wpc/by35.c"
        code = source.read_bytes()
        self.assertEqual("91df5b0c8a8ba19c017fec5ea45b7a4e2b911f2a56b9a793de7ad1caddd6f6e2", hashlib.sha256(code).hexdigest())
        self.assertEqual(bank["pinmame_source"]["sha256"], hashlib.sha256(code).hexdigest())
        self.assertEqual("src/wpc/by35.c", bank["pinmame_source"]["path"])
        self.assertEqual(bundle["source"]["revision"], bank["pinmame_source"]["revision"])
        lines = code.decode("utf-8").splitlines()
        self.assertEqual("data ^= 0xf0;", lines[356].strip())
        self.assertEqual("coreGlobals.pulsedSolState = (coreGlobals.pulsedSolState & 0xfff0ffff) | ((data & 0xf0)<<12);", lines[357].strip())
        self.assertEqual("locals.solenoids |= (data & 0xf0)<<12;", lines[358].strip())
        text = code.decode("utf-8")
        self.assertIn("if (lampadr != 0x0f)", text)
        self.assertIn("int lampdata = (locals.a0>>4)^0x0f;", text)
        self.assertIn("if (core_gameData->hw.lampCol > 0) by35_lampStrobe(1,locals.lampadr2);", text)


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_tx_sector as curator
import tx_sector_spatial as spatial
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.validation import validate_machine
from build_external_evidence_manifest import write_manifest


class TxSectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.definition = load_json(curator.READY)
        cls.devices = {(d["binding"]["group"].rsplit(".", 1)[-1], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}

    def test_identity_variants_and_unique_catalog_claim(self):
        self.assertEqual("712", self.definition["machine"]["model_number"])
        self.assertEqual(2699, self.definition["machine"]["ipdb_id"])
        expected = {"txsector", "txsectrf", "txsectrg", "txsectfp", "txsecffp", "txsecgfp"}
        self.assertEqual(expected, {d["id"] for d in self.definition["drivers"]})
        self.assertTrue(all(d["physical_compatibility"] == "identical" for d in self.definition["drivers"]))
        claimants = []
        for path in (ROOT / "machines").rglob("*.json"):
            machine = load_json(path)
            if expected & {d["id"] for d in machine.get("drivers", [])}:
                claimants.append(machine["machine"]["id"])
        self.assertEqual([curator.MACHINE_ID], claimants)

    def test_complete_ranges_and_blank_cells(self):
        self.assertEqual(set(range(-8, 0)) | {10 * s + r for s in range(8) for r in range(8)} | set(range(111, 119)), {n for (g, n) in self.devices if g == "switch"})
        self.assertEqual(set(range(1, 43)), {n for g, n in self.devices if g == "dip"})
        self.assertEqual(set(range(64)), {n for g, n in self.devices if g == "lamp"})
        self.assertEqual(set(range(1, 12)) | set(range(45, 49)), {n for g, n in self.devices if g == "solenoid"})
        blank = {*range(6), *range(10, 16), *range(20, 27), *range(30, 35), 67, 77}
        self.assertEqual(blank, {n for (g, n), d in self.devices.items() if g == "switch" and 0 <= n < 80 and d["availability"] == "unused"})
        matrix = (ROOT / "evidence/excerpts" / curator.MACHINE_ID / "manual-switch-matrix.md").read_text(encoding="utf-8")
        self.assertIn("| 3 | 5 | SW 35 |", matrix)
        for number in blank:
            cell = self.devices["switch", number]
            self.assertEqual("switch", cell["kind"])
            self.assertEqual("unused", cell["spatial"]["reason"])
            self.assertNotIn("normally_closed", cell)
            self.assertNotIn("quantity", cell["physical"])
        for number in range(33, 43):
            self.assertEqual(("virtual", "unused"), (self.devices["dip", number]["kind"], self.devices["dip", number]["availability"]))
            self.assertIn("never reads $4000", self.devices["dip", number]["physical"]["notes"])
        self.assertEqual("used", self.devices["switch", 47]["availability"])

    def test_button_copies_polarity_and_local_mechanisms(self):
        self.assertEqual("virtual", self.devices["switch", 6]["kind"])
        self.assertIn("114", self.devices["switch", 6]["physical"]["notes"])
        self.assertIn("112", self.devices["switch", 16]["physical"]["notes"])
        self.assertTrue(self.devices["switch", -1]["normally_closed"])
        self.assertFalse(self.devices["switch", -1]["initial_active"])
        self.assertFalse(self.devices["switch", 35]["normally_closed"])
        for n in range(45, 49):
            self.assertEqual("virtual", self.devices["solenoid", n]["kind"])
        mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
        self.assertEqual([], mechanisms["mech.local-kickers"]["actuators"])
        self.assertEqual([], mechanisms["mech.flippers"]["actuators"])
        self.assertEqual(4, len([m for m in mechanisms if m.endswith("-hole")]))
        self.assertIn(self.devices["lamp", 13]["id"], mechanisms["mech.rollover-drop"]["actuators"])
        for n in [1, 2, 5, 6]:
            self.assertIn("two #67", self.devices["solenoid", n]["physical"]["notes"])

    def test_every_bulb_and_contact_has_one_placement(self):
        for key, count in {("gi", 0): 9, ("switch", 76): 7, ("lamp", 3): 2, ("lamp", 29): 2, ("lamp", 47): 2, ("lamp", 51): 2, ("lamp", 11): 1, ("lamp", 10): 1, **{("lamp", n): 3 for n in range(15, 20)}}.items():
            device = self.devices[key]
            self.assertEqual(count, device["physical"]["quantity"], key)
            self.assertEqual(count, len(device["spatial"]["placements"]), key)
        for number in (1, 2, 5, 6):
            hole, *bulbs = self.devices["solenoid", number]["spatial"]["placements"]
            self.assertEqual(2, len(bulbs))
            self.assertTrue(all((hole["x"], hole["y"]) != (b["x"], b["y"]) for b in bulbs))
        tilt = self.devices["switch", 57]
        self.assertEqual((3, 1), (tilt["physical"]["quantity"], len(tilt["spatial"]["placements"])))
        for device in self.devices.values():
            for placement in device.get("spatial", {}).get("placements", []):
                self.assertEqual("validated", placement["provenance"]["status"], placement["id"])

    def test_unfitted_drivers_have_no_load(self):
        expected = {14: ("Q15", "A3J3-22"), 48: ("Q49", "A3J3-E"), 49: ("Q50", "A3J3-H")}
        table = (ROOT / "evidence/excerpts" / curator.MACHINE_ID / "manual-lamps-direct-coils.md").read_text(encoding="utf-8")
        for number, (transistor, connector) in expected.items():
            driver = self.devices["lamp", number]
            self.assertEqual("control_signal.unfitted-lamp-driver-%d" % number, driver["id"])
            self.assertEqual(("control_signal", "unused", "unused"), (driver["kind"], driver["availability"], driver["spatial"]["reason"]))
            self.assertIn(f"{transistor}, {connector}", driver["label"])
            self.assertNotIn(f"| L{number} |", table)
            for field in ["quantity", "location", "part_number"]:
                self.assertNotIn(field, driver["physical"])
        relations = {r["id"]: r for r in self.definition["relationships"]}
        for number in (48, 49):
            self.assertIn("selector 12 write", self.devices["lamp", number]["physical"]["notes"])
            self.assertIn("Out-of-range binary selectors 13-15", self.devices["lamp", number]["physical"]["notes"])
            self.assertEqual(self.devices["lamp", number]["id"], relations[f"relationship.complement-{number}"]["destination"])

    def test_game_declarations_stay_in_game_scope(self):
        note = (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8")
        for fact in ["invSw = 0", "FLIP_SWNO(6,16)", "no `FLIP_SOL` or EOS flags", "hw.lampCol = 0", "nLamps = 64", "gts80bs2"]:
            self.assertIn(fact, note)
        excerpt = (ROOT / "evidence/excerpts" / curator.MACHINE_ID / "pinmame-controller.txt").read_text(encoding="utf-8")
        for driver in self.definition["drivers"]:
            self.assertIn("INITGAME(" + driver["id"], excerpt)

    def test_reviewed_switch_65_wire_code_matches_native_glyph(self):
        excerpt = (ROOT / "evidence/excerpts" / curator.MACHINE_ID / "manual-switch-matrix.md").read_text(encoding="utf-8")
        self.assertIn("| 6 | 5 | SW 65 | TOP RIGHT HOLE | 366 |", excerpt)
        self.assertNotIn("| 6 | 5 | SW 65 | TOP RIGHT HOLE | 566 |", excerpt)

    def test_wiring_readings_do_not_resolve_harness_from_runtime_binding(self):
        directory = ROOT / "evidence/excerpts" / curator.MACHINE_ID
        table = (directory / "manual-lamps-direct-coils.md").read_text(encoding="utf-8")
        self.assertIn("| P/O A3J3 pin 22 | 322 | L21 |", table)
        self.assertIn("| P/O A3J3 pin 9 | 344 | L24 |", table)
        self.assertIn("| P/O A3J3 pin 10 | 355 | L25 |", table)
        self.assertIn("| P/O A3J3 pin C? | 588 | L3 |", table)
        for row in ["| P/O A3J3 pin Z | GROUND (L12–L19) | 2 |", "| P/O A3J3 pin U | GROUND (L28–L35) | 4 |", "| P/O A3J3 pin [S or 5; ambiguous] | GROUND (L40–L43) | 5 |", "| P/O A3J3 pin [G or C; ambiguous] | GROUND (L44–L51) | 6 |"]:
            self.assertIn(row, table)
        self.assertIn("| P/O A3J3 pin [E or 2; ambiguous] | 744 | L43 |", table)
        self.assertNotIn("| P/O A3J3 pin E | 744 | L43 |", table)
        board = (directory / "manual-driver-board.md").read_text(encoding="utf-8")
        for row in ["| 14 | Q15 MPS-U45 | A3J3-22 |", "| 21 | Q22 MPS-U45 | A3J3-20 |", "| 43 | Q44 MPS-A13 | A3J3-2 |", "| 48 | Q49 MPS-U45 | A3J3-E |"]:
            self.assertIn(row, board)
        self.assertIn("| L43 | 2 | [744] |", (ROOT / "evidence/excerpts/gottlieb.robo-war.1988/manual-lamps-noncontrolled.md").read_text(encoding="utf-8"))
        self.assertIn("| L21 | 20 | [322] |", (ROOT / "evidence/excerpts/gottlieb.robo-war.1988/manual-lamps-noncontrolled.md").read_text(encoding="utf-8"))
        for number, pin, wire, transistor in [(21, "A3J3-20", "322", "Q22 (MPS-U45)"), (43, "A3J3-2", "744", "Q44 (MPS-A13)")]:
            wiring = self.devices["lamp", number]["wiring"]
            self.assertEqual((pin, wire, transistor), (wiring["drive_connection"], wiring["drive_wire"], wiring["driver_transistor"]))
        for number in range(3, 52):
            device = self.devices["lamp", number]
            if number in (4, 12, 13, 14, 48, 49):
                continue
            transistor, kind = re.match(r"(Q\d+) \((\S+)\)", device["wiring"]["driver_transistor"]).groups()
            self.assertRegex(board, rf"\| {number} \| {transistor} {kind} \| {device['wiring']['drive_connection']}[ ;]")
            self.assertIn(device["wiring"]["drive_wire"], table)
        for number in (35, 36):
            self.assertNotIn("wiring", self.devices["switch", number])
        self.assertEqual("A3J4-7", self.devices["solenoid", 1]["wiring"]["drive_connection"])
        self.assertEqual("A3J4-13", self.devices["solenoid", 2]["wiring"]["drive_connection"])

    def test_placements_stand_where_the_evidence_puts_them(self):
        def points(group, number):
            return [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]

        self.assertEqual([(0.861, 0.938)], points("lamp", 2))
        self.assertIn("agree within 0.0009", self.devices["lamp", 2]["physical"]["notes"])
        self.assertEqual(points("switch", 42), points("lamp", 13))
        self.assertEqual(points("switch", 42), points("solenoid", 7))
        for number, hole in ((1, 45), (2, 55), (5, 65), (6, 75)):
            self.assertEqual(points("switch", hole)[0], points("solenoid", number)[0])
        report = load_json(curator.AUDIT)
        self.assertEqual(["ball-release-cutout"], [name for name, p in report["positions"].items() if p.get("extrapolation")])
        self.assertTrue(all(p["enclosed"] for p in report["raised"]["drawing"].values()))

    def test_ramp_lamps_agree_with_the_photographs_of_four_machines(self):
        seed, raised = spatial.camera_seed(ROOT), load_json(curator.AUDIT)["raised"]
        self.assertEqual(4, len({photo["machine"] for photo in seed["photos"].values()}))
        self.assertEqual(16, len(raised["placements"]))
        for name, part in raised["parts"].items():
            self.assertLessEqual(part["offset"], seed["limit"], name)
            self.assertLessEqual(raised["stability"]["parts"][name]["worst"], seed["limit"], name)
        moved = {name: dict(point) for name, point in spatial.drawn(ROOT).items()}
        moved["ramp-lamp-17-rear"]["x"] += 0.03
        with patch.object(spatial, "drawn", return_value=moved):
            with self.assertRaisesRegex(ValueError, "ramp-lamp-17-rear"):
                spatial.seen(ROOT)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "slow; run with the retained evidence")
    def test_recorded_stability_is_reproduced(self):
        recorded = spatial.camera_seed(ROOT)["stability"]["parts"]
        measured = spatial.stable(ROOT)
        self.assertEqual({name: (p["worst"], p["mixed"]) for name, p in recorded.items()}, {name: (measured[name]["worst"], measured[name]["mixed"]) for name in recorded})

    def test_neutral_attribution_and_retained_references(self):
        prefix = curator.MACHINE_ID + "/"
        for environment, path, _, _ in curator.RETAINED:
            self.assertNotIn("..", Path(path).parts)
            if environment == "PINMAME_REVIEW_ARTIFACTS_ROOT":
                self.assertTrue(path.startswith(prefix), path)
        self.assertNotIn("spatial.tx-sector", canonical_bytes(self.definition).decode("utf-8"))
        for source in self.definition["sources"]:
            for excerpt in source.get("excerpts", []):
                self.assertTrue(excerpt["transcribed_by"].startswith("curator "))
        shared = load_json(ROOT / "controllers/pinmame/gts80b.json")["sources"][0]["locator"]
        self.assertIn("shared evidence", shared)
        self.assertIn("relink every consumer", shared)

    def test_runtime_source_uses_the_actual_license_validation_rule(self):
        index = next(i for i, source in enumerate(self.definition["sources"]) if source["id"] == "runtime.tx-sector")
        runtime = self.definition["sources"][index]
        self.assertEqual("runtime_scenario", runtime["kind"])
        self.assertNotIn("license", runtime)
        self.assertNotIn("attribution", runtime)
        self.assertEqual([], validate_machine(self.definition, ROOT))
        document = copy.deepcopy(self.definition)
        document["sources"][index]["kind"] = "manual"
        errors = validate_machine(document, ROOT)
        for field in ["license", "attribution"]:
            self.assertTrue(any(f"$.sources[{index}].{field}" in error for error in errors))

    def test_ready_gate_refuses_gaps(self):
        self.assertEqual("author_ready", self.definition["coverage"]["status"])
        self.assertEqual([], self.definition["coverage"]["missing"])
        self.assertEqual([], validate_machine(self.definition, ROOT))
        for key, field, value in ((("lamp", 29), "spatial", None), (("lamp", 14), "availability", "unknown")):
            broken = copy.deepcopy(self.definition)
            device = next(d for d in broken["inputs"] + broken["outputs"] if d["id"] == self.devices[key]["id"])
            if value is None:
                del device[field]
            else:
                device[field] = value
            self.assertTrue(any(field in error for error in validate_machine(broken, ROOT)), key)
        self.assertEqual([], unresolved_conflicts(self.definition))
        conflict = self.definition["conflicts"][0]
        self.assertEqual("ignored", conflict["status"])
        self.assertIn("Resolution path:", conflict["description"])
        self.assertIn("cannot change the public routing", conflict["rationale"])

    def test_committed_replay_scenarios_match_the_recorded_raw_run_pins(self):
        summary = load_json(ROOT / "evidence/excerpts" / curator.MACHINE_ID / "runtime-observations.txt")
        scenarios = ROOT / "tools/harness-scenarios/gts80/tx-sector-1988"
        retained = {row["name"]: row for row in summary["runs"]}
        expected = {
            "tx-sector-service-sweep.json": retained["service-sweep"]["scenario_sha256"],
            "tx-sector-gameplay-probe.json": retained["gameplay-probe"]["scenario_sha256"],
        }
        self.assertEqual(set(expected), {path.name for path in scenarios.glob("*.json")})
        for filename, digest in expected.items():
            self.assertEqual(digest, curator.digest(scenarios / filename))

    def test_curator_is_deterministic_and_refuses_incomplete_inventory(self):
        self.assertEqual(curator.READY.read_bytes(), canonical_bytes(curator.build()))
        first = curator.artifacts()
        self.assertEqual(first, curator.artifacts())
        for path, expected in first.items():
            self.assertEqual(expected, path.read_bytes(), str(path))
        incomplete = load_json(curator.SEED)
        incomplete["inputs"] = [d for d in incomplete["inputs"] if d["binding"] != {"group": "pinmame.input.switch", "device": 0}]
        with patch.object(curator, "load_json", return_value=incomplete):
            with self.assertRaisesRegex(ValueError, "Incomplete controller address inventory"):
                curator.build()

    def test_excerpt_and_external_guards_reject_missing_or_changed_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            file = root / "fact.txt"
            file.write_bytes(b"actual fact\n")
            digest = curator.digest(file)
            definition = {"sources": [{"excerpts": [{"path": "fact.txt", "sha256": digest}]}]}
            with patch.object(curator, "ROOT", root):
                curator.verify_excerpts(definition)
                file.write_bytes(b"100 tokens truncated\n")
                truncated = {"sources": [{"excerpts": [{"path": "fact.txt", "sha256": curator.digest(file)}]}]}
                with self.assertRaisesRegex(ValueError, "Truncated source excerpt"):
                    curator.verify_excerpts(truncated)
                file.write_bytes(b"changed\n")
                with self.assertRaisesRegex(ValueError, "changed excerpt"):
                    curator.verify_excerpts(definition)
                file.unlink()
                with self.assertRaisesRegex(ValueError, "Missing"):
                    curator.verify_excerpts(definition)
            artifact = ("TX_TEST_EVIDENCE", "fact.txt", digest, False)
            with patch.dict(os.environ, {"TX_TEST_EVIDENCE": str(root)}):
                with self.assertRaisesRegex(ValueError, "Missing retained"):
                    curator.verify_external((artifact,))
                file.write_bytes(b"wrong root bytes\n")
                with self.assertRaisesRegex(ValueError, "Changed retained"):
                    curator.verify_external((artifact,))
                manifest = write_manifest(root, "txsector")
                directory = ("TX_TEST_EVIDENCE", ".", manifest, True)
                curator.verify_external((directory,))
                file.write_bytes(b"manifest drift\n")
                with self.assertRaisesRegex(ValueError, "manifest content is stale"):
                    curator.verify_external((directory,))

    def test_check_refuses_drift_and_a_left_over_partial(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            file, partial = root / "canonical.txt", root / "partial.json"
            file.write_bytes(b"drift\n")
            with patch.object(curator, "PARTIAL", partial), patch.object(curator, "RETAINED", ()), patch.object(curator, "verify_external"), patch.object(spatial, "verify_external"), patch.object(curator, "artifacts", return_value={file: b"expected\n"}), patch.object(sys, "argv", ["curator", "--check"]):
                with self.assertRaisesRegex(ValueError, "Curator drift"):
                    curator.main()
                self.assertEqual(b"drift\n", file.read_bytes())
                partial.write_bytes(b"left over\n")
                with self.assertRaisesRegex(ValueError, "left over"):
                    curator.main()

    @unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX root not configured")
    def test_retained_evidence_matches_its_pins(self):
        curator.verify_external()
        spatial.verify_external(ROOT, curator.configured_root)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review root not configured")
    def test_raw_runtime_recomputes_observations_and_hashes(self):
        session = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / curator.MACHINE_ID / "session-20261029"
        summary = load_json(ROOT / "evidence/excerpts" / curator.MACHINE_ID / "runtime-observations.txt")
        for retained in summary["runs"]:
            path = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / retained["raw_run"]
            self.assertEqual(retained["sha256"], curator.digest(path))
            raw = load_json(path)
            self.assertIsNone(raw["failure"])
            self.assertEqual(retained["event_count"], len(raw["events"]))
            for channel in ("lamp", "solenoid"):
                self.assertEqual(retained["observed_" + ("lamps" if channel == "lamp" else "solenoids")], sorted({e["number"] for e in raw["events"] if e["event"] == channel}))
            self.assertEqual(retained["scenario_sha256"], curator.digest(session / retained["scenario"]))

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review root not configured")
    def test_s_routing_excerpt_distinguishes_host_inputs_and_native_outputs(self):
        root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
        excerpt = (ROOT / "evidence/excerpts" / curator.MACHINE_ID / "s-relay-polarity.md").read_text(encoding="utf-8")
        data = json.loads(excerpt.split("```json\n", 1)[1].split("\n```", 1)[0])
        path = root / data["raw_run"]
        self.assertEqual(data["raw_sha256"], curator.digest(path))
        raw = load_json(path)
        self.assertEqual(raw["scenario"]["sha256"], data["scenario_sha256"])
        self.assertEqual(raw["initial_switches"], data["initial_explicit_host_inputs"])
        holes, shared = {45, 55, 65, 75}, {1, 2, 5, 6}
        host = [e for e in raw["events"] if e["event"] == "switch" and e["number"] in holes]
        lamps = [e for e in raw["events"] if e["event"] == "lamp" and e["number"] == 12]
        outputs = [e for e in raw["events"] if e["event"] == "solenoid" and e["number"] in shared]
        self.assertEqual(host, data["host_hole_input_history"])
        self.assertEqual(lamps, data["native_lamp_12_transitions"])
        self.assertEqual(outputs, data["native_shared_solenoid_transitions"])
        self.assertEqual(8, len(host))
        asserted = {e["switch"] for e in raw["initial_switches"] if e["switch"] in holes and e["state"]}
        level, rises = None, []
        for event in raw["events"]:
            if event["event"] == "switch" and event["number"] in holes:
                if event["state"]:
                    asserted.add(event["number"])
                else:
                    asserted.discard(event["number"])
            elif event["event"] == "lamp" and event["number"] == 12:
                level = event["state"]
            elif event["event"] == "solenoid" and event["number"] in shared and event["state"]:
                rises.append({"time_s": event["time_s"], "solenoid": event["number"], "last_native_public_lamp_12_state": level, "host_asserted_hole_inputs": sorted(asserted)})
        self.assertEqual(rises, data["shared_rises_with_recorded_context"])
        self.assertTrue(all(row["last_native_public_lamp_12_state"] == 1 and not row["host_asserted_hole_inputs"] for row in rises[:6]))
        intervals = []
        for index, event in enumerate(lamps):
            if event["state"]:
                continue
            end = next((e["time_s"] for e in lamps[index + 1:] if e["state"]), None)
            intervals.append({"start_s": event["time_s"], "end_s": end, "duration_s": round(end - event["time_s"], 6) if end is not None else None, "native_shared_rises": [r for r in rises if r["time_s"] >= event["time_s"] and (end is None or r["time_s"] < end)]})
        self.assertEqual(intervals, data["native_zero_level_intervals"])
        self.assertEqual([5, 2], [i["native_shared_rises"][0]["solenoid"] for i in intervals if i["end_s"] is not None])
        self.assertIn("Host input/readback is not", (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8"))
        self.assertIn("Both host release writes precede", excerpt)
        self.assertIn("durations are not emulated or factory timing measurements", excerpt)


if __name__ == "__main__":
    unittest.main()

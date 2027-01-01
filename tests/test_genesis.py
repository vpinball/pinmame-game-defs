"""Identity, System 80B routing, wiring, rules, placement and evidence guards for Genesis."""
from __future__ import annotations

import copy
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_genesis as curator
import genesis_spatial as spatial
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine
from pinmame_game_defs.workspace import resolve_working_root

EXCERPTS = ROOT / "evidence/excerpts" / curator.MACHINE_ID
SCENARIOS = ROOT / "tools/harness-scenarios/gts80/genesis-1986"
RUNS = ("vari-target-rest", "lifeforce", "two-ball-play", "right-kicker-first", *(f"coinage-{n}" for n in range(1, 6)))


def excerpt(name: str) -> str:
    return (EXCERPTS / name).read_text(encoding="utf-8")


class GenesisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.definition = load_json(curator.READY)
        cls.devices = {(d["binding"]["group"].rsplit(".", 1)[-1], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}
        cls.mechanisms = {m["id"]: m for m in cls.definition["mechanisms"]}

    def points(self, group, number):
        return [(p["x"], p["y"]) for p in self.devices[group, number]["spatial"]["placements"]]

    def test_identity_variants_and_unique_catalog_claim(self):
        machine = self.definition["machine"]
        self.assertEqual(("Genesis", "Gottlieb", 1986, "705", 996, "Gr2wz-MLBob"), tuple(machine[k] for k in ("name", "manufacturer", "year", "model_number", "ipdb_id", "opdb_id")))
        self.assertEqual("pinmame.gts80b", self.definition["controller"]["platform"])
        expected = {"genesis", "genesisf", "genesisg", "genesifp", "genesffp", "genesgfp"}
        self.assertEqual(expected, {d["id"] for d in self.definition["drivers"]})
        self.assertTrue(all(d["physical_compatibility"] == "identical" and d["variant_notes"] for d in self.definition["drivers"]))
        claimants = [load_json(path)["machine"]["id"] for path in (ROOT / "machines").rglob("*.json") if expected & {d["id"] for d in load_json(path).get("drivers", [])}]
        self.assertEqual([curator.MACHINE_ID], claimants)
        entry = next(m for m in load_json(ROOT / "catalog/pinmame.json")["machines"] if m["id"] == curator.MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))

    def test_complete_ranges_and_blank_cells(self):
        self.assertEqual(set(range(-8, 0)) | {10 * s + r for s in range(8) for r in range(8)} | set(range(111, 119)), {n for g, n in self.devices if g == "switch"})
        self.assertEqual(set(range(1, 43)), {n for g, n in self.devices if g == "dip"})
        self.assertEqual(set(range(64)), {n for g, n in self.devices if g == "lamp"})
        self.assertEqual(set(range(1, 12)) | set(range(45, 49)), {n for g, n in self.devices if g == "solenoid"})
        blank = {*range(6), *range(10, 16), *range(20, 27), *range(30, 37), 46, 56, 66, 67, 76, 77}
        self.assertEqual(blank, {n for (g, n), d in self.devices.items() if g == "switch" and 0 <= n < 80 and d["availability"] == "unused"})
        for number in blank:
            cell = self.devices["switch", number]
            self.assertEqual(("switch", "unused"), (cell["kind"], cell["spatial"]["reason"]))
            self.assertNotIn("normally_closed", cell)
            self.assertNotIn("quantity", cell["physical"])
            self.assertEqual(number in (46, 56, 66, 67, 76), "(SPARE)" in cell["physical"]["notes"], number)
        self.assertEqual([(0, 20), (20, 20)], [(d["segment_start"], d["width"]) for d in self.definition["displays"]])

    def test_contacts_are_open_at_rest_except_the_slam_switch(self):
        self.assertIn("Every contact is drawn open", excerpt("manual-switch-matrix.md"))
        for (group, number), device in self.devices.items():
            if group != "switch" or device["kind"] != "switch" or device["availability"] != "used":
                continue
            self.assertEqual(number == -1, device["normally_closed"], number)
        self.assertFalse(self.devices["switch", -1]["initial_active"])
        for number, button in ((6, 114), (16, 112)):
            self.assertEqual("virtual", self.devices["switch", number]["kind"])
            self.assertIn(str(button), self.devices["switch", number]["physical"]["notes"])
        for number in range(45, 49):
            self.assertEqual("virtual", self.devices["solenoid", number]["kind"])

    def test_switch_wires_are_the_printed_ones(self):
        table = excerpt("manual-switch-matrix.md")
        checked = 0
        for (group, number), device in self.devices.items():
            wire = re.search(r"Factory switch wire (\d{3})\.", device["physical"]["notes"])
            if group == "switch" and wire:
                row = next(line for line in table.splitlines() if line.startswith(f"| {number} |"))
                self.assertIn(wire.group(1), row, number)
                checked += 1
        self.assertEqual(21, checked)

    def test_driver_wiring_is_read_from_the_driver_board_sheet(self):
        board, playboard = excerpt("manual-driver-board.md"), excerpt("manual-solenoids-and-illumination.md")
        for (group, number), device in self.devices.items():
            wiring = device.get("wiring")
            if not wiring:
                continue
            transistor, connector = wiring["driver_transistor"], wiring["drive_connection"]
            if group == "lamp":
                row = next(line for line in board.splitlines() if re.match(rf"\| L{number}( |\b)", line))
            else:
                row = next(line for line in board.splitlines() if line.startswith(f"| Solenoid {number} |"))
            self.assertIn(f"| {transistor} |", row, device["id"])
            self.assertIn(f"| {connector}", row, device["id"])
            if "drive_wire" in wiring:
                self.assertIn(wiring["drive_wire"], playboard, device["id"])
        self.assertEqual(set(range(52)), {n for (g, n), d in self.devices.items() if g == "lamp" and "wiring" in d})
        self.assertEqual(set(range(1, 10)), {n for (g, n), d in self.devices.items() if g == "solenoid" and "wiring" in d})

    def test_drivers_without_a_load_are_unused(self):
        for key in (("lamp", 48), ("lamp", 49), ("lamp", 50), ("solenoid", 3)):
            device = self.devices[key]
            self.assertEqual(("unused", "unused"), (device["availability"], device["spatial"]["reason"]))
            self.assertNotIn("quantity", device["physical"])
        self.assertIn("(NOT USED)", excerpt("manual-solenoids-and-illumination.md"))
        relations = {(r["source"], r["destination"]): r["kind"] for r in self.definition["relationships"]}
        self.assertEqual("inverted", relations[self.devices["lamp", 47]["id"], self.devices["lamp", 51]["id"]])
        self.assertEqual("inverted", relations[self.devices["lamp", 1]["id"], self.devices["gi", 0]["id"]])

    def test_lamp_drivers_that_are_not_bulbs(self):
        kinds = {0: "relay", 1: "relay", 4: "control_signal", 12: "relay", 13: "relay", 14: "coil"}
        self.assertEqual(kinds, {n: self.devices["lamp", n]["kind"] for n in kinds})
        robot = self.mechanisms["mech.regenerator-robot"]
        self.assertEqual([self.devices["lamp", 12]["id"], self.devices["lamp", 13]["id"]], robot["actuators"])
        self.assertEqual([], robot["sensors"])
        self.assertIn("rising edge of lamp 12", robot["behavior"])

    def test_sound_board_inputs_follow_the_rom_scan(self):
        scan = excerpt("sound-dip-scan.txt").lower()
        self.assertIn("c0e0", scan)
        self.assertEqual("used", self.devices["dip", 33]["availability"])
        for number in range(34, 43):
            self.assertEqual(("virtual", "unused"), (self.devices["dip", number]["kind"], self.devices["dip", number]["availability"]))
        note = (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8").lower()
        self.assertIn("$c0e0", note)
        self.assertNotIn("0xe0e0", note)

    def test_every_part_has_one_validated_placement(self):
        counts = {("gi", 0): 17, ("lamp", 13): 10, ("switch", 71): 4, ("switch", 44): 2, ("switch", 72): 2, ("solenoid", 4): 2, ("solenoid", 7): 2, ("lamp", 47): 2, ("lamp", 51): 2, ("switch", 57): 1}
        seen = set()
        for key, device in self.devices.items():
            places = device.get("spatial", {}).get("placements", [])
            if not places:
                continue
            self.assertEqual(counts.get(key, 1), len(places), key)
            if key != ("switch", 57):
                self.assertEqual(len(places), device["physical"]["quantity"], key)
            for place in places:
                self.assertEqual("validated", place["provenance"]["status"], place["id"])
                self.assertNotIn(place["id"], seen)
                seen.add(place["id"])
        self.assertEqual(112, len(seen))
        self.assertEqual("cabinet and playboard", self.devices["switch", 57]["physical"]["location"])

    def test_placements_stand_where_the_evidence_puts_them(self):
        self.assertEqual(self.points("switch", 43), self.points("solenoid", 5))
        self.assertEqual(self.points("switch", 73), self.points("solenoid", 2))
        self.assertEqual(self.points("switch", 55), self.points("solenoid", 9))
        self.assertLess(self.points("switch", 43)[0][0], self.points("switch", 73)[0][0])
        letters = [self.points("lamp", n)[0] for n in range(28, 45)]
        self.assertEqual(sorted(letters), letters)
        self.assertTrue(all(y < 0.06 for _, y in letters))
        arms, legs, brain, body = (self.points("lamp", n)[0] for n in (15, 16, 17, 18))
        self.assertTrue(max(arms[0], brain[0]) < 0.46 < min(legs[0], body[0]))
        bulbs = self.points("lamp", 13)
        self.assertEqual(sorted(y for _, y in bulbs[:5]), [y for _, y in bulbs[:5]])
        self.assertEqual(sorted(y for _, y in bulbs[5:]), [y for _, y in bulbs[5:]])
        self.assertLess(max(x for x, _ in bulbs[:5]), min(x for x, _ in bulbs[5:]))
        bumpers = self.points("switch", 71)
        self.assertEqual(bumpers, self.points("gi", 0)[-4:])

    def test_cameras_agree_with_the_scanned_board(self):
        seed, raised = spatial.camera_seed(ROOT), load_json(curator.AUDIT)["raised"]
        for name, part in raised["parts"].items():
            self.assertLessEqual(raised["stability"]["parts"][name]["mixed"], seed["limit"], name)
            if "offset" in part:
                self.assertLessEqual(part["offset"], seed["limit"], name)
        moved = {name: dict(place) for name, place in spatial.holes(ROOT).items()}
        moved["right-flipper"]["x"] += 0.05
        with patch.object(spatial, "holes", return_value=moved):
            with self.assertRaisesRegex(ValueError, "right-flipper"):
                spatial.seen(ROOT)

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "slow; run with the retained evidence")
    def test_recorded_stability_is_reproduced(self):
        recorded = spatial.camera_seed(ROOT)["stability"]["parts"]
        measured = spatial.stable(ROOT)
        self.assertEqual({name: (p["worst"], p["mixed"]) for name, p in recorded.items()}, {name: (measured[name]["worst"], measured[name]["mixed"]) for name in recorded})

    def test_ready_gate_refuses_gaps(self):
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], validate_machine(self.definition, ROOT))
        self.assertEqual([], unresolved_conflicts(self.definition))
        for key, field, value in ((("lamp", 29), "spatial", None), (("lamp", 14), "availability", "unknown")):
            broken = copy.deepcopy(self.definition)
            device = next(d for d in broken["inputs"] + broken["outputs"] if d["id"] == self.devices[key]["id"])
            if value is None:
                del device[field]
            else:
                device[field] = value
            self.assertTrue(any(field in error for error in validate_machine(broken, ROOT)), key)

    def test_committed_scenarios_match_the_recorded_runs(self):
        rules, sources = excerpt("runtime-rules.md"), {s["id"]: s for s in self.definition["sources"]}
        for name in RUNS:
            self.assertIn(f"| {name} | {curator.digest(SCENARIOS / f'genesis-{name}.json')} |", rules)
        for name in ("service-sweep", "gameplay-probe"):
            self.assertIn(curator.digest(SCENARIOS / f"genesis-{name}.json"), sources[f"runtime.genesis-{name}"]["locator"])
        self.assertEqual({f"genesis-{name}.json" for name in (*RUNS, "service-sweep", "gameplay-probe")}, {p.name for p in SCENARIOS.glob("*.json")})

    def test_curator_is_deterministic_and_refuses_incomplete_inventory(self):
        first = curator.artifacts()
        self.assertEqual(first, curator.artifacts())
        for path, expected in first.items():
            self.assertEqual(expected, path.read_bytes(), str(path))
        self.assertEqual(curator.READY.read_bytes(), canonical_bytes(curator.build()))
        incomplete = load_json(curator.SEED)
        incomplete["inputs"] = [d for d in incomplete["inputs"] if d["binding"] != {"group": "pinmame.input.switch", "device": 0}]
        with patch.object(curator, "load_json", return_value=incomplete):
            with self.assertRaisesRegex(ValueError, "Incomplete controller address inventory"):
                curator.build()

    def test_check_refuses_drift_and_a_left_over_partial(self):
        with tempfile.TemporaryDirectory() as temp:
            file, partial = Path(temp, "canonical.txt"), Path(temp, "partial.json")
            file.write_bytes(b"drift\n")
            with patch.object(curator, "PARTIAL", partial), patch.object(curator, "verify_external"), patch.object(spatial, "verify_external"), patch.object(curator, "artifacts", return_value={file: b"expected\n"}), patch.object(sys, "argv", ["curator", "--check"]):
                with self.assertRaisesRegex(ValueError, "Curator drift"):
                    curator.main()
                partial.write_bytes(b"left over\n")
                with self.assertRaisesRegex(ValueError, "left over"):
                    curator.main()

    @unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX root not configured")
    def test_retained_evidence_matches_its_pins(self):
        with patch.dict(os.environ, {"PINMAME_RUNTIME_EVIDENCE_ROOT": str(resolve_working_root(ROOT) / "runtime-evidence")}):
            curator.verify_external()
        spatial.verify_external(ROOT, curator.configured_root)


class GenesisRunTests(unittest.TestCase):
    """What the raw runs show, recomputed from their events."""

    @classmethod
    def setUpClass(cls):
        folder = resolve_working_root(ROOT) / "runtime-evidence" / curator.MACHINE_ID / "runs-20270101"
        if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") or not folder.is_dir():
            raise unittest.SkipTest("retained evidence roots not configured")
        cls.runs = {name: load_json(folder / name / "run.json") for name in RUNS}

    def rises(self, run, kind, number, after=0.0):
        return [e["time_s"] for e in self.runs[run]["events"] if e["event"] == kind and e["number"] == number and e["state"] and e["time_s"] >= after]

    def text(self, run, label):
        return next(s for s in self.runs[run]["snapshots"] if label in s["label"])["displays"][1]["text"]

    def test_runs_used_the_committed_scenarios(self):
        for name, run in self.runs.items():
            self.assertIsNone(run["failure"])
            self.assertEqual(curator.digest(SCENARIOS / f"genesis-{name}.json"), run["scenario"]["sha256"])

    def test_robot_gets_one_motor_pulse_under_lifeforce_only(self):
        motor = self.rises("lifeforce", "lamp", 12, after=12)
        self.assertEqual(1, len(motor))
        falls = [e["time_s"] for e in self.runs["lifeforce"]["events"] if e["event"] == "lamp" and e["number"] == 12 and not e["state"] and e["time_s"] > motor[0]]
        self.assertLess(falls[0] - motor[0], 0.2)
        show = self.rises("lifeforce", "lamp", 13, after=motor[0] - 0.05)
        end = next(e["time_s"] for e in self.runs["lifeforce"]["events"] if e["event"] == "lamp" and e["number"] == 13 and not e["state"] and e["time_s"] > show[0])
        self.assertAlmostEqual(16.6, end - show[0], delta=0.5)
        for name in ("two-ball-play", "right-kicker-first", "vari-target-rest"):
            self.assertEqual([], self.rises(name, "lamp", 12, after=12), name)

    def test_vari_target_contact_1_must_be_open_at_rest(self):
        self.assertIn({"state": 1, "switch": 40}, self.runs["vari-target-rest"]["initial_switches"])
        held = [t for t in self.rises("vari-target-rest", "solenoid", 1, after=19.5) if t < 24]
        self.assertEqual(3, len(held))
        self.assertTrue(all(1.2 < b - a < 1.8 for a, b in zip(held, held[1:])))
        self.assertEqual(1, len([t for t in self.rises("lifeforce", "solenoid", 1, after=20) if t < 40]))

    def test_second_ball_waits_for_a_body_part(self):
        releases = self.rises("two-ball-play", "lamp", 14, after=14)
        kicks = self.rises("two-ball-play", "solenoid", 5)
        self.assertLess(kicks[0], releases[0])
        self.assertGreater(kicks[1] - releases[0], 8)
        self.assertEqual("MULTI-MULTIPLIER= 4X", self.text("two-ball-play", "BRAIN complete: second ball is released").strip())

    def test_coin_switches_give_the_same_credits_at_every_chute(self):
        values = {1: (0, 7), 2: (9,), 3: (5,), 4: (3,), 5: (2,)}
        for number in range(1, 6):
            run = self.runs[f"coinage-{number}"]
            banks = {int(k): v for k, v in run["option_switch_banks"]["set"].items()}
            total, on = 0, lambda first: next(k for k in range(1, 6) if banks[(first + k - 2) // 8] >> (first + k - 2) % 8 & 1)
            for chute, first in (("left", 1), ("right", 9), ("center", 17)):
                shown = [s for s in run["snapshots"] if f"{chute} coin" in s["label"]]
                for snapshot, credits in zip(shown, values[on(first)]):
                    total += credits
                    text = re.search(r"([\dOS]+) +O{8}$", snapshot["displays"][1]["text"]).group(1)
                    self.assertEqual(total, int(text.replace("O", "0").replace("S", "5")), snapshot["label"])


if __name__ == "__main__":
    unittest.main()

"""Gottlieb Tee'd Off (1993): identity, addresses, names, mechanisms, places and evidence."""

from __future__ import annotations

import copy
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifest_tool  # noqa: E402
import curate_tee_d_off  # noqa: E402
import register_curator  # noqa: E402
import tee_d_off_runtime_evidence as runtime_tool  # noqa: E402

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_tee_d_off.CURATOR
MACHINE_ID = "gottlieb.tee-d-off.1993"
DEFINITION = ROOT / "machines/partial/gottlieb/tee-d-off-1993.json"
SEEDS = ROOT / "tools/seeds/gottlieb"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
MATRIX = {10 * strobe + ret for strobe in range(12) for ret in range(8)}
DROP_TARGETS = (7, 17, 27, 37)
WHEEL = {*range(40, 46), *range(50, 56)}
PLAYFIELD = {*DROP_TARGETS, 10, 11, 12, 13, 14, 16, *range(21, 25), 26, *range(31, 35), 36, *WHEEL, 80, 83, 84, *range(90, 95), *range(101, 105), *range(111, 115)}
CABINET = {*range(7), 81, 82}
SMART = {10, 83, 84, 91, 92, 93, 94, 111, 112, 113, 114}
COILS = {*range(1, 11), 27, 28, 29, 30}
PLAYFIELD_FLASHERS = set(range(11, 20))
LIGHTBOX_FLASHERS = set(range(20, 24))
LED_LAMPS = {*range(2, 8), *range(12, 18)}
UNSETTLED = "switch.matrix-80.sensor"
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


def table_rows(excerpt: str) -> list[list[str]]:
    return [[cell.strip() for cell in line.strip().strip("|").split(" | ")] for line in (EXCERPTS / f"{excerpt}.md").read_text(encoding="utf-8").splitlines() if line.startswith("| ")]


class TeedOffTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "tee-d-off-1993-spatial.json")
        cls.register_seed = load_json(SEEDS / "tee-d-off-1993-photo-register.json")
        cls.register = CURATOR.load_register(cls.spatial)
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.runs = load_json(runtime_tool.EVIDENCE_PATH)["runtime"]["observations"]["runs"]

    def edges(self, run: str) -> dict[int, list[tuple[float, float | None]]]:
        """On and off times of each listed solenoid."""
        found: dict[int, list[tuple[float, float | None]]] = {}
        text = self.runs[run]["note"].split("timed from the start of the run: ")[1]
        for number, state, time in re.findall(r"(\d+) (on|off) at ([\d.]+) s", text):
            spans = found.setdefault(int(number), [])
            if state == "on":
                spans.append((float(time), None))
            else:
                spans[-1] = (spans[-1][0], float(time))
        return found

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2508, "G4yzj-ML0P4", "736", 1993), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"teedoff": None, "teedoff1": "teedoff", "teedoff3": "teedoff"}, {name: row.get("clone_of") for name, row in drivers.items()})
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual([], self.definition["conflicts"])
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("partial", 94), (entry["coverage_status"], entry["completion_score"]))

    def test_only_the_ramp_switch_keeps_the_record_partial(self) -> None:
        self.assertEqual(("partial", ["spatial_placement"]), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertFalse((ROOT / "machines/author-ready/gottlieb/tee-d-off-1993.json").exists())
        placements = [point for row in self.definition["inputs"] + self.definition["outputs"] for point in row["spatial"].get("placements", [])]
        self.assertEqual(171, len(placements))
        self.assertEqual([UNSETTLED], [point["id"] for point in placements if point["provenance"]["status"] != "validated"])
        report = load_json(CURATOR.report_json_path)
        self.assertEqual("pinmame-spatial-blockers", report["format"])
        self.assertEqual([UNSETTLED], report["unvalidated_placements"])
        self.assertEqual({"observed": 1, "validated": 170}, report["placement_status_counts"])
        self.assertTrue(report["promotion_decision"].startswith("Not promoted: No source settles the place of switch 80"))

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual(set(range(-8, -4)) | MATRIX | set(range(140, 148)), set(self.switches))
        self.assertEqual(PLAYFIELD, {n for n, row in self.switches.items() if "placements" in row["spatial"]})
        self.assertEqual(MATRIX - PLAYFIELD - CABINET, {n for n in MATRIX if self.switches[n]["availability"] == "unused"})
        self.assertEqual({-5, 2, 3}, {n for n, row in self.switches.items() if row["availability"] == "optional"})
        self.assertEqual(set(), {n for n, row in self.switches.items() if row.get("normally_closed")})
        self.assertEqual(set(range(1, 33)) | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual(MATRIX, set(self.lamps))
        self.assertEqual({20, *range(94, 98), *range(105, 108), *range(110, 118)}, {n for n, row in self.lamps.items() if row["availability"] == "unused"})

    def test_names_of_the_tests_stand_in_the_notes(self) -> None:
        switches = dict(re.findall(r"(?<=[ ;])(\d+) = (.+?)(?=; \d+ = |\. No SWITCH)", self.runs["switch-matrix"]["note"]))
        lamps = dict(re.findall(r"(?<=[ ;])(\d+) = (.+?)(?=; \d+ = |\.$)", self.runs["lamp-matrix"]["note"]))
        coils = {int(public): (int(shown), name) for shown, public, name in re.findall(r"(?<=[ ;])(\d+) = (\d+): (.+?)(?=; \d+ = |\.$)", self.runs["solenoids"]["note"])}
        self.assertEqual((95, 96, 32), (len(switches), len(lamps), len(coils)))
        for names, rows in ((switches, self.switches), (lamps, self.lamps)):
            for address, name in names.items():
                row = rows[int(address)]
                self.assertIn(name.strip(), row["physical"]["notes"], row["id"])
                self.assertEqual(name.strip() == "(NOT USED)", row["availability"] == "unused", row["id"])
        for public, (shown, name) in coils.items():
            self.assertEqual(public, shown + 1)
            self.assertIn(f'names driver {shown} "{name}"', self.coils[public]["physical"]["notes"])

    def test_matrix_wiring_follows_the_printed_lines(self) -> None:
        printed = re.findall(r"^\| ([0-9AB]) \| (\d+) \| (\d{3}) \|$", (EXCERPTS / "switch-matrix.md").read_text(encoding="utf-8"), re.M)
        strobes = {line: (f"A3J3-{pin}", wire) for line, pin, wire in printed[:12]}
        lamp_returns = re.findall(r"^\| ([0-7]) \| (\d+) \| (\d{3}) \|$", (EXCERPTS / "lamp-matrix.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual((12, 20, 8), (len(strobes), len(printed), len(lamp_returns)))
        for plug, rows, lines in (("A1J5", printed[12:], self.switches), ("A3J4", lamp_returns, self.lamps)):
            returns = {int(line): (f"{plug}-{pin}", wire) for line, pin, wire in rows}
            for n in MATRIX:
                row = lines[n]
                if row["availability"] == "unused":
                    continue
                wiring = row["wiring"]
                self.assertEqual(strobes["0123456789AB"[n // 10]], (wiring["drive_connection"], wiring["drive_wire"]), row["id"])
                self.assertEqual(returns[n % 10], (wiring["return_connection"], wiring["return_wire"]), row["id"])

    def test_coil_wiring_follows_the_solenoid_table(self) -> None:
        rows = {int(row[1]): row for row in table_rows("coils-and-playboard") if row[0].isdigit()}
        self.assertEqual(set(range(1, 33)), set(rows))
        for public, row in rows.items():
            wiring = self.coils[public]["wiring"]
            self.assertEqual(row[3:6], [wiring["drive_connection"], wiring["drive_wire"], wiring["driver_transistor"]])
            self.assertEqual(f"Q{public}", wiring["driver_transistor"])
        self.assertEqual(32, len({row[3] for row in rows.values()}))

    def test_kinds_and_quantities(self) -> None:
        kinds = {kind: {n for n, row in self.coils.items() if row["kind"] == kind} for kind in ("coil", "flasher", "motor", "relay", "virtual")}
        self.assertEqual({"coil": COILS, "flasher": PLAYFIELD_FLASHERS | LIGHTBOX_FLASHERS, "motor": {24, 25}, "relay": {26, 31, 32}, "virtual": {45, 46, 47, 48}}, kinds)
        self.assertEqual({2}, {self.coils[n]["physical"]["quantity"] for n in LIGHTBOX_FLASHERS})
        self.assertEqual({11: 2, 12: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        self.assertEqual({80, 90}, {n for n, row in self.switches.items() if row["physical"].get("switch_type") == "opto"})
        self.assertEqual(SMART, {n for n, row in self.switches.items() if "stars it as a SMART SWITCH" in row["physical"]["notes"]})
        self.assertEqual(SMART, {int(row[1]) for row in table_rows("switch-matrix") if len(row) == 5 and row[2].endswith("*")})

    def test_general_illumination_hangs_on_relay_t(self) -> None:
        relay = self.coils[31]
        self.assertEqual((20, 20), (relay["physical"]["quantity"], len(set(points(relay)))))
        self.assertIn('"(20) PLAYBD ILLUMINATION"', relay["physical"]["notes"])
        self.assertIn("(20) PLAYBD ILLUMINATION", (EXCERPTS / "general-illumination.md").read_text(encoding="utf-8"))

    def test_relationships(self) -> None:
        rows = {(row["source"], row["destination"]): row["kind"] for row in self.definition["relationships"]}
        self.assertEqual("direct", rows["switch.flipper-column-141", "switch.matrix-82"])
        self.assertEqual("direct", rows["switch.flipper-column-143", "switch.matrix-81"])
        self.assertEqual({self.coils[n]["id"] for n in range(1, 5)}, {dst for (src, dst), kind in rows.items() if kind == "relay_gated" and src == self.coils[32]["id"]})

    def test_parts_stand_in_the_drawn_order(self) -> None:
        bank = [points(self.switches[n])[0] for n in DROP_TARGETS]
        self.assertEqual(sorted(bank), bank)
        self.assertEqual(sorted((y for _, y in bank), reverse=True), [y for _, y in bank])
        self.assertGreater(bank[1][0] - bank[0][0], 1.5 * (bank[2][0] - bank[1][0]), "the gap at place 2")
        for front_to_rear in ((91, 101, 111), (92, 102, 112)):
            row = [points(self.switches[n])[0][1] for n in front_to_rear]
            self.assertEqual(sorted(row, reverse=True), row)
        for left_to_right in (range(2, 8), range(12, 18), range(100, 105)):
            row = [points(self.lamps[n])[0][0] for n in left_to_right]
            self.assertEqual(sorted(row), row)
        wheel = points(self.coils[25])[0]
        self.assertEqual({wheel}, {points(self.switches[n])[0] for n in WHEEL})
        corners = [(x > wheel[0], y > wheel[1]) for x, y in (points(self.lamps[n])[0] for n in range(90, 94))]
        self.assertEqual([(False, True), (False, False), (True, False), (True, True)], corners)

    def test_placement_rule(self) -> None:
        for name, entry in self.spatial["placement_map"].items():
            if name == "device.5-bank-drop-target-reset.effect":
                self.assertEqual(4, len(entry["objects"]))
                continue
            (position,) = entry["positions"]
            check = next((row for row in self.register["positions"][position]["checks"] if "object" in row), None)
            by_table = check is not None and not position.startswith("drop-target") and (position in curate_tee_d_off.TARGETS or check["offset"] <= 0.005)
            self.assertEqual([check["object"]] if by_table else None, entry.get("objects"), name)

    def test_register_and_cameras_place_everything_else(self) -> None:
        self.assertEqual(149, len(self.register["positions"]))
        CURATOR.validate_placements(self.definition, self.spatial, self.register)
        for name in curate_tee_d_off.DRAWN:
            self.assertEqual("manual-lamp-drawing", self.register["positions"][name]["page"])
            self.assertGreaterEqual(len(self.register["positions"][name]["checks"]), 3, name)
        report = load_json(CURATOR.report_json_path)["photo_cameras"]
        for name in (*curate_tee_d_off.TARGETS, *curate_tee_d_off.WHEEL_LAMPS):
            self.assertLessEqual(report["stability"]["parts"][name]["mixed"], report["limit"], name)

    def test_moved_reads_are_refused(self) -> None:
        for page, read in (("bare-playfield", "center-rollover"), ("manual-lamp-drawing", "golf-ball-2")):
            moved = copy.deepcopy(self.register_seed)
            moved["pages"][page]["reads"][read]["pixel"][0] += 60
            with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
                CURATOR.evaluate_register(moved, self.spatial)
        cameras = CURATOR.load_cameras()
        photo, read = next(iter(cameras["parts"]["wheel-lamp-rear-left"]["reads"].items()))
        cameras["photos"][photo]["reads"][read][0] += 200
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(copy.deepcopy(self.register_seed), self.spatial, cameras)

    def test_the_unsettled_placement_cannot_be_promoted(self) -> None:
        for change in (
            lambda row: row["placements"][0]["provenance"].update(status="validated"),
            lambda row: row["placements"][0].update(x=0.7),
            lambda row: row.update(status="validated"),
        ):
            changed = copy.deepcopy(self.definition)
            change(by_address(changed, "inputs", "pinmame.input.switch")[80]["spatial"])
            with self.assertRaises(register_curator.CuratorError):
                CURATOR.validate_placements(changed, self.spatial, self.register)
        changed = copy.deepcopy(self.definition)
        changed["coverage"].update(status="author_ready", missing=[])
        with self.assertRaises(register_curator.CuratorError):
            CURATOR._validate_definition(changed)

    def test_timings_of_the_game_run(self) -> None:
        edges = self.edges("gameplay")
        on = {n: spans[0][0] for n, spans in edges.items()}
        self.assertLess(on[32], on[7])
        self.assertEqual(edges[7][0][1], on[28])
        self.assertAlmostEqual(0.28, on[29] - edges[28][0][1], delta=0.02)
        self.assertAlmostEqual(0.5, edges[6][0][1] - on[6], delta=0.05)
        for n in (8, 9, 10):
            self.assertAlmostEqual(0.125, edges[n][0][1] - on[n], delta=0.01)
        self.assertAlmostEqual(0.14, edges[5][0][1] - on[5], delta=0.005)
        repeats = [start for start, _ in edges[28][1:]]
        self.assertTrue(all(1.9 < b - a < 2.1 for a, b in zip(repeats, repeats[1:])), repeats)
        steps = self.runs["gameplay"]["note"]
        for text in ("right lane opto 90: solenoids rising [11, 12, 13, 14, 15, 16, 17, 18, 19]", "right ramp opto 80: solenoids rising [12, 13, 14, 15, 16, 17]", "synthetic flipper outputs [45, 46]", "synthetic flipper outputs [47, 48]"):
            self.assertIn(text, steps)
        self.assertNotIn(27, set(map(int, re.findall(r"\d+", " ".join(re.findall(r"rising \[([^\]]*)\]", steps))))))

    def test_timings_of_the_gopher_wheel(self) -> None:
        edges = self.edges("gopher-wheel")
        first, second = edges[25][:2]
        for start, stop in (first, second):
            self.assertAlmostEqual(0.4, stop - start, delta=0.02)
        for (start, stop), spin in zip(edges[31], (first, second)):
            self.assertEqual(spin[0], start)
            self.assertAlmostEqual(2.9, stop - start, delta=0.05)
        self.assertAlmostEqual(5.9, edges[9][0][0] - first[0], delta=0.05)
        self.assertAlmostEqual(12.5, edges[9][1][0] - second[0], delta=0.05)
        self.assertEqual(4, len(edges[25]))
        for start, stop in edges[31][2:]:
            self.assertAlmostEqual(12.5, stop - start, delta=0.06)
        last = edges[25][2][0]
        self.assertGreater(last, edges[32][-1][1], "the bonus spins come after the last ball")

    def test_a_tilt_takes_the_third_pulse(self) -> None:
        edges = self.edges("tilt")
        tilt = edges[31][0][0]
        self.assertEqual(tilt, edges[26][0][0])
        self.assertIn(tilt, {stop for _, stop in edges[32]})
        for n in (1, 2, 4):
            self.assertEqual(1, len(edges[n]))
            self.assertLess(edges[n][0][1], tilt, "fired before the tilt, and by none of the twelve pulses after it")
        drops = [start for start, _ in edges[6]]
        self.assertEqual(4, len(drops))
        self.assertTrue(all(4.6 < b - a < 4.9 for a, b in zip(drops, drops[1:])), drops)
        self.assertEqual(edges[26][0][1], edges[32][1][0], "the flippers' relay comes back with the next ball")

    def test_script_lines(self) -> None:
        text = (EXCERPTS / "retained-script.md").read_text(encoding="utf-8")
        for n, row in self.lamps.items():
            line = re.search(r"Script: line (\d+)\.", row["physical"]["notes"])
            if line:
                self.assertRegex(text, rf"- {line[1]}: `(Set )?Lights\({n}\)")
        self.assertEqual({1, *(n for n, row in self.lamps.items() if row["availability"] == "unused")}, {n for n, row in self.lamps.items() if "Script: line" not in row["physical"]["notes"]})

    def test_nothing_of_the_template_is_left(self) -> None:
        for path in (DEFINITION, CURATOR.knowledge_path, *EXCERPTS.glob("*.md")):
            self.assertNotRegex(path.read_text(encoding="utf-8"), r"(?i)wipe.?out|slalom|edizzle")

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_tee_d_off.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        for folder in ("owner-pictures-2027-01-01", "restorer-pictures-2027-01-01", "dealer-pictures-2027-01-01", "ipdb-2027-01-01", "ramp-pictures-2027-01-02"):
            manifest_tool.check_manifest(Path(roots["review_artifacts"]) / "tee-d-off-1993" / folder, "teedoff3")
        extracted = Path(roots["vpx_sources"]) / "gottlieb/tee-d-off-1993/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 2162, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_evidence(self) -> None:
        if not os.environ.get(ROOTS["review_artifacts"]):
            self.skipTest("optional retained runtime root is not configured")
        self.assertEqual(canonical_bytes(runtime_tool.build(runtime_tool.working_root())), runtime_tool.EVIDENCE_PATH.read_bytes())


if __name__ == "__main__":
    unittest.main()

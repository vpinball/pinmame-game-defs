"""Bally Vector (1982): identity, addresses, the solenoid expander, places and evidence."""

from __future__ import annotations

import copy
import json
import os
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
import curate_vector  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_vector.CURATOR
MACHINE_ID = "bally.vector.1981"
DEFINITION = ROOT / "machines/author-ready/bally/vector-1981.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/vector-1981-harness.json"
SELF_TEST = {1: 1, 2: 3, 3: 5, 4: 6, 5: 7, 6: 4, 7: 2, 8: 9, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15,
             15: 7, 16: 8, 17: 9, 18: 10, 19: 11, 20: 12, 21: 18, 22: 19}
TARGET_OF_COIL = {7: 31, 8: 30, 9: 29, 10: 28, 11: 27, 12: 26}
AT_REST = {7: 3, 9: 19, 10: 19, 11: 18, 12: 17}
TWO_BULBS = {65, 67, 81, 83, 97, 98, 113, 114}
DOOR_FRAME = {base + offset for base in (65, 81, 97, 113) for offset in (3, 4, 5, 6)}
EXTRAPOLATED = {"switch.trough-end", "switch.trough-left-of-outhole", "switch.outhole", "switch.shooter-lane", "switch.tilt",
                "switch.target-e", "switch.target-p", "switch.target-y", "switch.target-h", "gi.top-panel", "lamp.credit-indicator",
                "lamp.arrow-1", "lamp.arrow-2", "lamp.arrow-3", "lamp.arrow-4", "lamp.vectorscan-qualified", "lamp.shooter-plunger",
                "device.outhole-kicker-upper-left-target"}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class VectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "vector-1981-spatial.json")
        cls.register_seed = load_json(SEEDS / "vector-1981-photo-register.json")
        cls.runtime_seed = load_json(SEEDS / "vector-1981-runtime.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")
        cls.displays = {row["controller_index"]: row for row in cls.definition["displays"]}

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2723, "G486B-MrRwE", "1247", 1982), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"vector", "vectora", "vector4", "vectorb", "vectorc"}, set(drivers))
        self.assertEqual({"vectorc"}, {name for name, row in drivers.items() if row["physical_compatibility"] != "identical"})
        self.assertEqual({"vector4", "vectorc"}, {name for name, row in drivers.items() if "no run covers it" in row["variant_notes"]})
        self.assertEqual({"vector", "vectora", "vectorb"}, set(self.runtime_seed["drivers"]))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/vector-1981.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual({7, 20, 25, 32} | set(range(41, 46)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual(set(range(1, 64)) - {16, 32, 48} | set(range(65, 80)) | set(range(81, 96)) | set(range(97, 112)) | set(range(113, 128)), set(self.lamps))
        no_lamp = {n for n, row in self.lamps.items() if row["availability"] == "unused"}
        mirrors = {base + offset for base in (65, 81, 97, 113) for offset in range(7, 15)}
        self.assertEqual({5, 17} | mirrors, no_lamp)
        self.assertEqual({17, 20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual({2, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertEqual({str(shown): public for shown, public in SELF_TEST.items()}, self.runtime_seed["solenoid_test"]["pairs"])
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_relay_of_the_expander_chooses_the_second_coil(self) -> None:
        relay = self.lamps[63]
        self.assertEqual(("relay", "internal_nonvisual"), (relay["kind"], relay["spatial"]["reason"]))
        for coil, target in TARGET_OF_COIL.items():
            places = points(self.coils[coil])
            self.assertEqual(points(self.switches[target])[0], places[-1], coil)
            self.assertEqual(2 if coil in AT_REST else 1, len(places), coil)
            if coil in AT_REST:
                self.assertEqual(points(self.switches[AT_REST[coil]])[0], places[0], coil)
        gated = {row["destination"] for row in self.definition["relationships"] if row["source"] == relay["id"]}
        self.assertEqual({self.coils[n]["id"] for n in TARGET_OF_COIL}, gated)
        self.assertEqual({"lamp": 63, "numbers": [15, 16, 17, 18, 19, 20]}, self.runtime_seed["solenoid_test"]["relay"])

    def test_lamps_with_two_bulbs_and_the_door_frame(self) -> None:
        placed = {n: points(row) for n, row in self.lamps.items() if row["spatial"]["status"] != "not_applicable" and row["kind"] == "lamp"}
        self.assertEqual(TWO_BULBS, {n for n, row in placed.items() if len(row) == 2})
        self.assertTrue(all(len(row) in (1, 2) for row in placed.values()))
        arrows = [placed[n][0] for n in (65, 81, 97, 113, 66, 82, 98, 114)]
        self.assertEqual(sorted(arrows), arrows)
        signs = [placed[67][1]] + [placed[n][1] for n in (65, 81, 97, 113)]
        self.assertEqual(sorted(signs), signs)
        for arrow, sign in zip(arrows, signs[1:]):
            self.assertLess(sign[1], arrow[1])
        for number in DOOR_FRAME:
            self.assertEqual((2, "cabinet_or_service"), (self.lamps[number]["physical"]["quantity"], self.lamps[number]["spatial"]["reason"]), number)
        backglass = {n for n, row in self.lamps.items() if row.get("roles") == ["cabinet.backglass"]}
        self.assertEqual(DOOR_FRAME | {1, 11, 13, 27, 29, 45, 61}, backglass)

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = {n: row for n, row in self.lamps.items() if row["availability"] == "used"}
        self.assertEqual(len(used), len({row["wiring"]["drive_connection"] for row in used.values()}))
        self.assertEqual(len(used), len({row["wiring"]["driver_transistor"] for row in used.values()}))

    def test_switched_lighting(self) -> None:
        lower, top = self.lamps[33], self.lamps[49]
        self.assertEqual(("gi.lower-panel", "gi.top-panel"), (lower["id"], top["id"]))
        self.assertEqual((7, 7), (len(points(lower)), len(points(top))))
        self.assertEqual(14, len(set(points(lower) + points(top))))
        self.assertLess(max(y for _, y in points(top)), min(y for _, y in points(lower)))

    def test_playfield_display_is_two_halves(self) -> None:
        self.assertEqual({6: (42, 3), 7: (45, 3)}, {n: (self.displays[n]["segment_start"], self.displays[n]["width"]) for n in (6, 7)})
        left, right = points(self.displays[6])[0], points(self.displays[7])[0]
        self.assertTrue(left[0] < right[0] and left[1] == right[1])
        self.assertEqual({"playfield"}, {self.displays[n]["physical_location"] for n in (6, 7)})
        self.assertEqual({7}, {self.displays[n]["width"] for n in range(4)})

    def test_drop_target_banks_and_store(self) -> None:
        mechanisms = {row["id"]: row for row in self.definition["mechanisms"]}
        for name, contacts in {"upper-drop-targets": (31, 30, 29), "lower-drop-targets": (28, 27, 26), "xyz-drop-targets": (48, 47, 46)}.items():
            self.assertEqual([self.switches[n]["id"] for n in contacts], mechanisms[f"mechanism.{name}"]["sensors"])
            across = [points(self.switches[n])[0][0] for n in contacts]
            self.assertEqual(sorted(across), across)
        for coil, middle in {1: 47, 2: 27, 4: 30}.items():
            self.assertEqual(points(self.switches[middle]), points(self.coils[coil]))
        depths = [points(self.switches[n])[0][1] for n in (19, 18, 17)]
        self.assertEqual(sorted(depths), depths)

    def test_contacts_that_share_an_address(self) -> None:
        self.assertEqual({1: 2, 15: 3, 16: 2, 38: 2, 39: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        left, right = points(self.switches[1])
        self.assertTrue(left[0] < points(self.switches[2])[0][0] < points(self.switches[3])[0][0] < right[0])
        for switch, coil in {38: 15, 39: 14}.items():
            rear, front = points(self.switches[switch])
            self.assertTrue(rear[1] < points(self.coils[coil])[0][1] < front[1])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(125, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        CURATOR.validate_placements(self.definition, self.spatial, register)
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        for row in rows + self.definition["displays"]:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.37"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        changed = copy.deepcopy(self.definition)
        by_address(changed, "inputs", "pinmame.input.switch")[37]["spatial"]["placements"][0].update(x=0.7)
        with self.assertRaises(register_curator.CuratorError):
            CURATOR.validate_placements(changed, self.spatial, register)
        changed = copy.deepcopy(self.definition)
        shifted = next(row for row in changed["displays"] if row["controller_index"] == 6)["spatial"]["placements"][0]
        shifted["x"] += 0.01
        with self.assertRaisesRegex(register_curator.CuratorError, "vectorscan-your-flip"):
            CURATOR.validate_placements(changed, self.spatial, register)
        changed = copy.deepcopy(self.definition)
        shifted = next(row for row in changed["displays"] if row["controller_index"] == 7)["spatial"]["placements"][0]
        shifted["provenance"]["source_refs"].remove("photo.vector.lit-display")
        with self.assertRaisesRegex(register_curator.CuratorError, "must cite exactly"):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_report_counts_both_lighting_strings(self) -> None:
        report = load_json(ROOT / "reports/spatial/bally/vector-1981.json")
        self.assertEqual(("gi.lower-panel, gi.top-panel", 14), (report["general_illumination"]["device"], report["general_illumination"]["bulbs"]))

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_vector.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/vector-1981/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "vector-1981/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "vector"))
        seed = SEEDS / "vector-1981-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())

        claims = load_json(seed)
        claims["solenoid_test"]["relay"]["numbers"].append(21)
        wrong_step = load_json(seed)
        next(claim for claim in wrong_step["steps"] if claim.get("relay_coils"))["relay_coils"].append(13)
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            for false_claims in (claims, wrong_step):
                changed.write_text(json.dumps(false_claims), encoding="utf-8")
                with self.assertRaisesRegex(summary_tool.ClaimError, "relay"):
                    summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

"""Bally Strange Science (1986): identity, addresses, wiring, bright lights, places and evidence."""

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
import by35_runtime_summary as claims_tool  # noqa: E402
import by6803_runtime_summary as summary_tool  # noqa: E402
import curate_strange_science  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_strange_science.CURATOR
MACHINE_ID = "bally.strange-science.1986"
SLUG = "strange-science-1986"
DEFINITION = ROOT / f"machines/author-ready/bally/{SLUG}.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / f"evidence/runtime/by6803/{SLUG}-harness.json"
NO_LAMP = {16, 32, 48, 64, 80}
BRIGHT = {12, 13, 14, 28, 29, 44, 45, 60, 61, 62, 76, 77, 92, 93}
BACK_BOX = {60, 62, 76}
STRANGE = (1, 17, 33, 2, 18, 34, 3)
SCIENCE = (49, 65, 81, 50, 66, 82, 51)
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


def unused(rows: dict[int, dict]) -> set[int]:
    return {number for number, row in rows.items() if row["availability"] == "unused"}


class StrangeScienceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / f"{SLUG}-spatial.json")
        cls.register_seed = load_json(SEEDS / f"{SLUG}-photo-register.json")
        cls.runtime_seed = load_json(SEEDS / f"{SLUG}-runtime.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2396, "G5nzJ-MJVX8", "0E35", 1986), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", [], []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"], self.definition["conflicts"]))
        drivers = {row["id"]: row for row in self.definition["drivers"]}
        self.assertEqual({"strngscc", "strngscg", "strngsci"}, set(drivers))
        self.assertEqual({"identical"}, {row["physical_compatibility"] for row in drivers.values()})
        self.assertEqual(set(drivers), {entry["driver"] for entry in self.runtime_seed["runs"].values()})
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / f"machines/partial/bally/{SLUG}.json").exists())

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        self.assertEqual({16, 23, 24, 31, 81, 83, 85, 86, 87, 88}, unused(self.switches))
        self.assertEqual("optional", self.switches[11]["availability"])
        self.assertEqual(set(range(1, 96)) - NO_LAMP, set(self.lamps))
        self.assertEqual(set(), unused(self.lamps))
        self.assertEqual(set(range(1, 21)) - {16} | {45, 46, 47, 48}, set(self.coils))
        self.assertEqual({1, 8, 13}, unused(self.coils))
        self.assertEqual({1, 4}, set(self.lighting))
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_profile_allows_exactly_these_addresses(self) -> None:
        legal = {}
        for group in load_json(ROOT / "controllers/pinmame/by6803.json")["groups"]:
            legal[group["id"]] = {n for rule in group["address_rules"] for n in rule.get("values") or range(rule["minimum"], rule["maximum"] + 1)}
        self.assertEqual(legal["pinmame.input.switch"], set(self.switches))
        self.assertEqual(legal["pinmame.output.lamp"], set(self.lamps))
        self.assertEqual(legal["pinmame.output.solenoid"], set(self.coils))
        self.assertLessEqual(set(self.lighting), legal["physical.output.gi"])

    def test_rom_names_drivers_and_pins(self) -> None:
        for number, (name, transistor, pin) in self.runtime_seed["lamp_test"]["shown"].items():
            wiring = self.lamps[int(number)]["wiring"]
            self.assertEqual((transistor, f"C{pin}"), (wiring["driver_transistor"], wiring["drive_connection"]), name)
        # The coil screens misname five outputs; the two wiring sheets and the driver listing agree against them.
        different = {int(number) for number, (_, transistor, pin) in self.runtime_seed["solenoid_test"]["shown"].items()
                     if int(number) != 19 and (transistor, f"C{pin}") != tuple(self.coils[int(number)]["wiring"][key] for key in ("driver_transistor", "drive_connection"))}
        self.assertEqual({5, 6, 10, 18, 20}, different)
        pins = [row["wiring"]["drive_connection"] for number, row in self.coils.items() if number <= 20 and "drive_connection" in row.get("wiring", {})]
        self.assertEqual(len(pins), len(set(pins)))

    def test_lamp_pairs_share_their_driver(self) -> None:
        keys = ("drive_connection", "drive_wire", "driver_transistor")
        first = {n: tuple(row["wiring"][key] for key in keys) for n, row in self.lamps.items() if n < 48}
        second = {n - 48: tuple(row["wiring"][key] for key in keys) for n, row in self.lamps.items() if n > 48}
        self.assertEqual(first, second)
        for position in range(3):
            self.assertEqual(45, len({wiring[position] for wiring in first.values()}))

    def test_switch_matrix_follows_strobe_and_return(self) -> None:
        playfield = {n: row["wiring"] for n, row in self.switches.items() if row.get("wiring", {}).get("drive_connection", "").startswith("CJ4")}
        self.assertEqual(36, len(playfield))
        for first in playfield:
            for second in playfield:
                same_strobe = (first - 1) // 8 == (second - 1) // 8
                same_return = (first - 1) % 8 == (second - 1) % 8
                self.assertEqual(same_strobe, playfield[first]["drive_connection"] == playfield[second]["drive_connection"])
                self.assertEqual(same_return, playfield[first]["return_connection"] == playfield[second]["return_connection"])
        self.assertEqual(self.switches[15]["wiring"]["return_connection"], self.switches[7]["wiring"]["return_connection"])

    def test_words_read_downwards_and_targets_stand_beside_their_letters(self) -> None:
        for word, targets in ((STRANGE, (20, 21, 22)), (SCIENCE, (17, 18, 19))):
            depths = [points(self.lamps[n])[0][1] for n in word]
            self.assertEqual(sorted(depths), depths)
            for target, letter in zip(targets, word[2:5]):
                self.assertIn(f"lamp {letter}.", self.switches[target]["physical"]["notes"])
            target_depths = [points(self.switches[n])[0][1] for n in targets]
            self.assertEqual(sorted(target_depths), target_depths)
        self.assertEqual("".join(self.lamps[n]["label"].split('"')[1] for n in STRANGE + SCIENCE), "STRANGESCIENCE")

    def test_bright_lights(self) -> None:
        self.assertEqual(BRIGHT, {n for n, row in self.lamps.items() if row["kind"] == "flasher"})
        self.assertEqual(BRIGHT, {n for n, row in self.lamps.items() if "power_connection" not in row["wiring"]})
        self.assertEqual(BACK_BOX, {n for n, row in self.lamps.items() if row["spatial"]["status"] == "not_applicable"})
        # The loop enters at the right and leaves at the left; the retained table has the two lights exchanged.
        self.assertLess(points(self.lamps[13])[0][0], points(self.lamps[77])[0][0])
        window = [points(self.lamps[n])[0][1] for n in (29, 92, 44)]
        self.assertEqual(sorted(window), window)
        self.assertEqual([61, 28, 93, 45, 77, 13], self.runtime_seed["chases"][0]["order"])

    def test_back_panel_parts_stand_over_their_lanes(self) -> None:
        for letter, hole, lane in ((90, 46, 38), (59, 47, 39), (75, 48, 40)):
            self.assertEqual({0.0}, {points(row)[0][1] for row in (self.lamps[letter], self.switches[hole])})
            x = points(self.switches[lane])[0][0]
            for row in (self.lamps[letter], self.switches[hole]):
                self.assertLess(abs(points(row)[0][0] - x), 0.01)
        self.assertEqual(1, sum(y == 0.0 for _, y in points(self.lighting[1])))

    def test_trough_runs_from_left_to_right_to_the_out_kicker(self) -> None:
        places = [points(self.switches[n])[0] for n in range(33, 38)]
        self.assertEqual(sorted(places), places)
        self.assertEqual(places[-1], points(self.coils[12])[0])
        self.assertEqual(points(self.switches[8]), points(self.coils[14]))

    def test_general_illumination_counts_every_socket(self) -> None:
        sockets = points(self.lighting[1])
        self.assertEqual((30, 30), (len(set(sockets)), self.lighting[1]["physical"]["quantity"]))
        self.assertFalse(set(sockets) & {place for n, row in self.lamps.items() if n not in BACK_BOX for place in points(row)})

    def test_display_row_has_28_characters(self) -> None:
        self.assertEqual([(9, 7), (2, 7), (28, 7), (35, 1), (22, 6)], [(row["segment_start"], row["width"]) for row in self.definition["displays"]])

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        CURATOR.validate_placements(self.definition, self.spatial, register)
        outside = {name for name, row in register["positions"].items() if not row["enclosed"]}
        self.assertEqual({"lamp.15", "lamp.63", "lamp.47", "lamp.78", "gi.1", "gi.9", "gi.10", "switch.2", "kicker.left"}, outside)
        self.assertTrue(all("extrapolation" in register["positions"][name] for name in outside))

    def test_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["lamp.77"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 120
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        cameras = copy.deepcopy(CURATOR.load_cameras())
        cameras["panel_photograph"]["reads"]["panel-letter-l"][0] += 150
        with mock.patch.object(type(CURATOR), "load_cameras", return_value=cameras):
            with self.assertRaisesRegex(register_curator.CuratorError, "panel-photograph"):
                CURATOR.evaluate_register(self.register_seed, self.spatial)
        register = CURATOR.load_register(self.spatial)
        changed = copy.deepcopy(self.definition)
        by_address(changed, "inputs", "pinmame.input.switch")[44]["spatial"]["placements"][0].update(x=0.2)
        with self.assertRaises(register_curator.CuratorError):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_strange_science.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / f"bally/{SLUG}/v1.1.0/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 960, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 2000, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / SLUG / "harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "strngscc"))
        seed = SEEDS / f"{SLUG}-runtime.json"
        with mock.patch.object(sys, "argv", ["by6803_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]):
            self.assertFalse(summary_tool.main())

        wrong_coil, wrong_lamp, wrong_chase, wrong_repeat = (load_json(seed) for _ in range(4))
        next(claim for claim in wrong_coil["steps"] if claim["step"] == "middle bumper")["coils"] = [3]
        wrong_lamp["lamp_test"]["shown"]["13"][0] = "BRIGHT ENTR AG"
        wrong_chase["chases"][0]["order"][-2:] = [13, 77]
        wrong_repeat["repeats"][0]["every_s"] = [5.0, 10.0]
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            for false_claims, message in ((wrong_coil, "fired"), (wrong_lamp, "lamp test shows"), (wrong_chase, "lights"), (wrong_repeat, "repeats after")):
                changed.write_text(json.dumps(false_claims), encoding="utf-8")
                with self.assertRaisesRegex(claims_tool.ClaimError, message):
                    summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

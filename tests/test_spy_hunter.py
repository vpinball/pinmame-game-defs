"""Bally Spy Hunter (1984): identity, the split from Saturn 2, addresses, the gate, places and evidence."""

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
import curate_spy_hunter  # noqa: E402
import register_curator  # noqa: E402

from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from pinmame_game_defs.spatial import _item_point  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

CURATOR = curate_spy_hunter.CURATOR
MACHINE_ID = "bally.spy-hunter.1984"
DEFINITION = ROOT / "machines/author-ready/bally/spy-hunter-1984.json"
SEEDS = ROOT / "tools/seeds/bally"
RUNTIME = ROOT / "evidence/runtime/by35/spy-hunter-1984-harness.json"
SELF_TEST = {1: 10, 2: 11, 3: 12, 4: 13, 5: 14, 6: 15, 7: 17, 8: 18, 9: 19}
LAMP_OF_BUTTON = {2: 17, 3: 33, 4: 49, 38: 18, 39: 34, 40: 50, 34: 19, 35: 35, 36: 51}
LAMP_OF_TARGET = {21: 12, 22: 28, 23: 44, 24: 60, 26: 22, 27: 38, 28: 54, 29: 7, 30: 23, 31: 39, 32: 55}
CENTER_BONUS = (65, 81, 97, 113, 66, 82, 98, 114)
QUALIFIED = (8, 24, 40, 56, 9, 25, 41, 57)
DROP_VALUES = (14, 30, 46, 62, 15, 31, 47)
EXTRAPOLATED = {
    "device.outhole-kicker", "device.right-flippers", "gi.playfield", "lamp.boop-ball-arrow", "lamp.credit-indicator",
    "lamp.skill-shot-10000", "lamp.skill-shot-50000", "lamp.weapons-90000", "switch.agent-target-e",
    "switch.agent-target-g-2", "switch.agent-target-k", "switch.agent-target-n", "switch.agent-target-t",
    "switch.boop-ball-target", "switch.left-lanes", "switch.outhole", "switch.rebound", "switch.shooter-lane",
    "switch.shot-target-o", "switch.shot-target-t",
}
ROOTS = {"vpx_sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review_artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}


def by_address(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {row["binding"]["device"]: row for row in definition[collection] if row["binding"]["group"] == group}


def points(row: dict) -> list[tuple[float, float]]:
    return [(point["x"], point["y"]) for point in row["spatial"]["placements"]]


class SpyHunterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(DEFINITION)
        cls.spatial = load_json(SEEDS / "spy-hunter-1984-spatial.json")
        cls.register_seed = load_json(SEEDS / "spy-hunter-1984-photo-register.json")
        cls.runtime_seed = load_json(SEEDS / "spy-hunter-1984-runtime.json")
        cls.switches = by_address(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = by_address(cls.definition, "inputs", "pinmame.input.dip")
        cls.lamps = by_address(cls.definition, "outputs", "pinmame.output.lamp")
        cls.coils = by_address(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lighting = by_address(cls.definition, "outputs", "physical.output.gi")
        cls.displays = {row["controller_index"]: row for row in cls.definition["displays"]}
        cls.mechanisms = {row["id"].removeprefix("mechanism."): row for row in cls.definition["mechanisms"]}

    def test_identity_and_drivers(self) -> None:
        self.assertEqual([], validate_machine(self.definition, ROOT))
        machine = self.definition["machine"]
        self.assertEqual((MACHINE_ID, 2328, "GRwl7-MJ45o", "0A17", 1984), tuple(machine[key] for key in ("id", "ipdb_id", "opdb_id", "model_number", "year")))
        self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        self.assertEqual({"spyhuntr": "identical", "spyhunta": "identical"}, {row["id"]: row["physical_compatibility"] for row in self.definition["drivers"]})
        self.assertEqual({"spyhuntr", "spyhunta"}, set(self.runtime_seed["drivers"]))
        entry = next(row for row in load_json(ROOT / "catalog/pinmame.json")["machines"] if row["id"] == MACHINE_ID)
        self.assertEqual(("author_ready", 100), (entry["coverage_status"], entry["completion_score"]))
        self.assertFalse((ROOT / "machines/partial/bally/spy-hunter-1984.json").exists())

    def test_saturn_2_is_its_own_record(self) -> None:
        kit = load_json(ROOT / "machines/partial/bell-games/saturn-2-1985.json")
        self.assertEqual([], validate_machine(kit, ROOT))
        self.assertEqual(("bell-games.saturn-2.1985", "Bell Games", 3542), tuple(kit["machine"][key] for key in ("id", "manufacturer", "ipdb_id")))
        self.assertEqual({"saturn2", "saturnfp"}, {row["id"] for row in kit["drivers"]})
        self.assertEqual(("partial", [], []), (kit["coverage"]["status"], kit["inputs"], kit["outputs"]))
        owners = {row["id"]: row["machine_id"] for row in load_json(ROOT / "catalog/pinmame.json")["drivers"] if row["id"] in ("spyhuntr", "spyhunta", "saturn2", "saturnfp")}
        self.assertEqual({"spyhuntr": MACHINE_ID, "spyhunta": MACHINE_ID, "saturn2": "bell-games.saturn-2.1985", "saturnfp": "bell-games.saturn-2.1985"}, owners)

    def test_every_address_has_a_disposition(self) -> None:
        self.assertEqual({-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)), set(self.switches))
        unused = {n for n, row in self.switches.items() if row["availability"] == "unused"}
        self.assertEqual(set(range(41, 49)) | {81, 83, 85, 86, 87, 88}, unused)
        self.assertEqual(set(range(1, 33)), set(self.dips))
        self.assertEqual({"used"}, {row["availability"] for row in self.dips.values()})
        aux = (65, 81, 97, 113)
        self.assertEqual(set(range(1, 64)) - {16, 32, 48} | {base + offset for base in aux for offset in range(15)}, set(self.lamps))
        no_lamp = {n for n, row in self.lamps.items() if row["availability"] == "unused"}
        self.assertEqual({base + offset for base in aux for offset in range(3, 15)}, no_lamp)
        self.assertEqual(set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48}, set(self.coils))
        self.assertEqual(set(range(1, 10)) | {20}, {n for n, row in self.coils.items() if row["availability"] == "unused"})
        self.assertEqual({2, 4}, set(self.lighting))
        aliases = {int(alias["value"]): n for n, row in self.coils.items() for alias in row["aliases"] if alias["namespace"] == "manual.self-test"}
        self.assertEqual(SELF_TEST, aliases)
        self.assertEqual({str(shown): public for shown, public in SELF_TEST.items()}, self.runtime_seed["solenoid_test"]["pairs"])
        self.assertFalse(any(row.get("normally_closed") for row in self.switches.values()))

    def test_auxiliary_mirrors_follow_the_scan(self) -> None:
        scan = load_json(SEEDS / "spy-hunter-1984-auxiliary-lamp-scan.json")
        self.assertEqual({"spyhuntr", "spyhunta"}, set(scan["drivers"]))
        self.assertEqual({(0, 1, 2, 3)}, {tuple(program["selectors"]) for program in scan["drivers"].values()})
        for number in (69, 77, 85, 127):
            base = (number - 1) // 16 * 16 + 1
            self.assertIn(f"output {base + (number - base) % 4}", self.lamps[number]["label"])

    def test_gate_and_its_arrow(self) -> None:
        gate, arrow = self.coils[17], next(row for row in self.definition["outputs"] if row["id"] == "lamp.gate-open")
        self.assertIn("closes the gate", gate["physical"]["notes"])
        self.assertEqual(("physical.output.direct-lamp", 1, "lamp"), (arrow["binding"]["group"], arrow["binding"]["device"], arrow["kind"]))
        relation = next(row for row in self.definition["relationships"] if row["destination"] == arrow["id"])
        self.assertEqual((gate["id"], "inverted"), (relation["source"], relation["kind"]))
        group = next(row for row in load_json(ROOT / "controllers/pinmame/by35.json")["groups"] if row["id"] == "physical.output.direct-lamp")
        self.assertEqual({}, group["transports"])
        dropped = {claim["step"] for claim in self.runtime_seed["steps"] if 17 in claim.get("dropped", [])}
        self.assertEqual({f"drop target 20 down, round {number}" for number in range(1, 8)} | {"drop target 20 down", "tilt"}, dropped)
        # The gate belongs to the inner one of the two lanes.
        outer, inner = points(self.switches[25])
        self.assertLess(outer[0], inner[0])
        self.assertLess(abs(points(gate)[0][0] - inner[0]), abs(points(gate)[0][0] - outer[0]))
        self.assertLess(abs(points(arrow)[0][0] - inner[0]), 0.02)

    def test_buttons_and_targets_have_their_lamp(self) -> None:
        for contact, lamp in LAMP_OF_BUTTON.items():
            (x, y), (u, v) = points(self.switches[contact])[0], points(self.lamps[lamp])[0]
            others = [points(self.lamps[other])[0] for other in LAMP_OF_BUTTON.values() if other != lamp]
            distance = (x - u) ** 2 + ((y - v) * 1974 / 952) ** 2
            self.assertTrue(all(distance < (x - a) ** 2 + ((y - b) * 1974 / 952) ** 2 for a, b in others), contact)
        for contact, lamp in {**LAMP_OF_BUTTON, **LAMP_OF_TARGET}.items():
            self.assertIn(f" {lamp}", self.switches[contact]["physical"]["notes"])
        # The S-H-O-T column runs toward the player and the AGENT G-K row to the right, targets and inserts alike.
        for axis, contacts in ((1, range(21, 25)), (0, range(26, 33))):
            for places in ([points(self.switches[n])[0][axis] for n in contacts], [points(self.lamps[LAMP_OF_TARGET[n]])[0][axis] for n in contacts]):
                self.assertEqual(sorted(places), places)

    def test_value_columns_run_in_order(self) -> None:
        for numbers in (CENTER_BONUS, QUALIFIED, DROP_VALUES, (67, 83, 99, 115)):
            depths = [points(self.lamps[number])[0][1] for number in numbers]
            self.assertIn(depths, (sorted(depths), sorted(depths, reverse=True)), numbers)
        for value, light in zip(CENTER_BONUS, QUALIFIED):
            self.assertAlmostEqual(points(self.lamps[value])[0][1], points(self.lamps[light])[0][1], delta=0.012)

    def test_outputs_with_two_lamps(self) -> None:
        placed = {n: points(row) for n, row in self.lamps.items() if row["spatial"]["status"] != "not_applicable" and row["kind"] == "lamp"}
        self.assertEqual({53, 83, 99}, {n for n, row in placed.items() if len(row) == 2})
        self.assertEqual(placed[2], placed[3])
        again = self.lamps[11]
        self.assertEqual((2, 1, "A5J1-26 and A5J2-21"), (again["physical"]["quantity"], len(points(again)), again["wiring"]["drive_connection"]))
        self.assertEqual({13, 27, 29, 45, 61}, {n for n, row in self.lamps.items() if row.get("roles") == ["cabinet.backglass"]})
        string = self.lamps[58]
        self.assertEqual(("gi.playfield", "gi", 17), (string["id"], string["kind"], len(set(points(string)))))
        self.assertIn(points(self.switches[14])[0], points(string))

    def test_lamp_wiring_follows_the_decoders(self) -> None:
        used = [row for row in self.lamps.values() if row["availability"] == "used"]
        self.assertEqual(72, len(used))
        for key in ("drive_connection", "driver_transistor"):
            self.assertEqual(len(used), len({row["wiring"][key] for row in used}))

    def test_contacts_that_differ_from_their_twin(self) -> None:
        self.assertEqual({13: 2, 15: 3, 16: 2, 25: 2}, {n: row["physical"]["quantity"] for n, row in self.switches.items() if row["physical"].get("quantity", 1) > 1})
        rear, front = points(self.switches[13])
        self.assertTrue(rear[1] < points(self.coils[13])[0][1] < front[1])
        self.assertNotIn(self.switches[1]["id"], {row["source"] for row in self.definition["relationships"]})
        self.assertIn("a host writes both", self.switches[12]["physical"]["notes"])
        self.assertNotIn("wiring", self.switches[12])
        self.assertEqual("not_applicable", self.switches[15]["spatial"]["status"])
        self.assertIn("It has no placement", self.switches[15]["physical"]["notes"])
        self.assertIn("unplaced but the panel tilt contact", load_json(ROOT / "reports/spatial/bally/spy-hunter-1984.json")["promotion_decision"])

    def test_drop_targets_are_in_order(self) -> None:
        bank = [points(self.switches[number])[0] for number in range(17, 21)]
        self.assertEqual(sorted(bank), bank)
        self.assertEqual(sorted((y for _, y in bank), reverse=True), [y for _, y in bank])
        self.assertEqual(bank, points(self.coils[11]))

    def test_register_holds_and_places_everything(self) -> None:
        register = CURATOR.load_register(self.spatial)
        self.assertEqual(127, len(register["positions"]))
        self.assertTrue(all(row["enclosed"] or "extrapolation" in row for row in register["positions"].values()))
        CURATOR.validate_placements(self.definition, self.spatial, register)
        rows = self.definition["inputs"] + self.definition["outputs"]
        self.assertEqual(EXTRAPOLATED, {row["id"] for row in rows if "Outside the controls" in row["physical"].get("notes", "")})
        for row in rows:
            for point in row["spatial"].get("placements", []):
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])

    def test_register_curator_refuses_moved_reads_and_places(self) -> None:
        moved = copy.deepcopy(self.register_seed)
        position = moved["positions"]["switch.34"]
        moved["pages"][position["page"]]["reads"][position["read"]]["pixel"][0] += 80
        with self.assertRaisesRegex(register_curator.CuratorError, "does not hold"):
            CURATOR.evaluate_register(moved, self.spatial)
        register = CURATOR.load_register(self.spatial)
        changed = copy.deepcopy(self.definition)
        by_address(changed, "inputs", "pinmame.input.switch")[34]["spatial"]["placements"][0].update(x=0.7)
        with self.assertRaises(register_curator.CuratorError):
            CURATOR.validate_placements(changed, self.spatial, register)

    def test_curator_check_is_clean(self) -> None:
        with mock.patch.object(sys, "argv", ["curate_spy_hunter.py", "--check"]):
            self.assertFalse(CURATOR.main())

    def test_optional_sources_match_their_pins(self) -> None:
        roots = {name: os.environ.get(variable) for name, variable in ROOTS.items()}
        if not all(roots.values()):
            self.skipTest("optional retained evidence roots are not configured")
        for item in self.spatial["evidence_artifacts"]:
            self.assertEqual(item["sha256"], file_sha256(Path(roots[item["root"]]) / item["path"]), item["path"])
        extracted = Path(roots["vpx_sources"]) / "bally/spy-hunter-1984/extracted"
        for item in self.spatial["objects"]:
            kind, content = next(iter(load_json(extracted / item["path"]).items()))
            x, y, _ = _item_point(kind, content)
            self.assertAlmostEqual(x / 952, item["x"], places=5, msg=item["name"])
            self.assertAlmostEqual(y / 1974, item["y"], places=5, msg=item["name"])

    def test_optional_runs_reproduce_the_runtime_summary(self) -> None:
        configured = os.environ.get(ROOTS["review_artifacts"])
        if not configured:
            self.skipTest("optional retained runtime root is not configured")
        folder = Path(configured) / "spy-hunter-1984/harness"
        self.assertEqual(load_json(RUNTIME)["source"]["sha256"], manifest_tool.check_manifest(folder, "spyhuntr"))
        seed = SEEDS / "spy-hunter-1984-runtime.json"
        arguments = ["by35_runtime_summary.py", "--seed", str(seed), "--runs", str(folder), "--check"]
        with mock.patch.object(sys, "argv", arguments):
            self.assertFalse(summary_tool.main())

        wrong_pair = load_json(seed)
        wrong_pair["solenoid_test"]["pairs"]["1"] = 9
        wrong_lamp = load_json(seed)
        next(claim for claim in wrong_lamp["steps"] if claim.get("on"))["on"].append(16)
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / "seed.json"
            for false_claims, message in ((wrong_pair, "solenoid test pairs"), (wrong_lamp, "did not light")):
                changed.write_text(json.dumps(false_claims), encoding="utf-8")
                with self.assertRaisesRegex(summary_tool.ClaimError, message):
                    summary_tool.build(changed, folder)


if __name__ == "__main__":
    unittest.main()

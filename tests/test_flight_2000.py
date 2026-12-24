from __future__ import annotations

import copy
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.jsonio import file_sha256, load_json
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.validation import validate_machine


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_flight_2000 as flight
import playfield_register


class Flight2000Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = load_json(ROOT / flight.DEFINITION)

    def by_address(self, inventory: str, group: str) -> dict:
        return {item["binding"]["device"]: item for item in self.definition[inventory]
                if item["binding"]["group"] == group}

    def test_physical_identity_and_driver_split(self) -> None:
        self.assertEqual({driver["id"] for driver in self.definition["drivers"]},
                         {"flight2k", "flightfp", "flight2m", "flight2mb"})
        conversion = load_json(ROOT / flight.CONVERSION)
        self.assertEqual(conversion["machine"]["ipdb_id"], 984)
        self.assertEqual([(driver["id"], driver["clone_of"]) for driver in conversion["drivers"]],
                         [("gamatron", "flight2k")])
        catalog = load_json(ROOT / "catalog/pinmame.json")
        for definition in (self.definition, conversion):
            for driver in definition["drivers"]:
                entries = [row["machine_id"] for row in catalog["drivers"] if row["id"] == driver["id"]]
                self.assertEqual(entries, [definition["machine"]["id"]])
        extraction = load_json(ROOT / "reports/vpx-script-extraction.json")
        gamatron = next(row for row in extraction["entries"] if row["driver_ids"] == ["gamatron"])
        self.assertEqual(gamatron["machine_ids"], [flight.CONVERSION_ID])
        self.assertEqual(load_json(ROOT / gamatron["evidence"])["machine_ids"], [flight.CONVERSION_ID])

    def test_modified_driver_hardware_conditions(self) -> None:
        drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
        sources = {source["id"]: source for source in self.definition["sources"]}
        for driver_id, source_id in (("flight2m", flight.IDLEMAN_33), ("flight2mb", flight.IDLEMAN_3347)):
            driver = drivers[driver_id]
            self.assertEqual(driver["physical_compatibility"], "compatible")
            self.assertIn(source_id, driver["variant_notes"])
            self.assertIn(source_id, sources)
            self.assertIn("Retained runtime traces cover flight2k and flightfp", driver["variant_notes"])
            self.assertNotIn("overrides", driver)
        rules = drivers["flight2m"]["variant_notes"]
        self.assertIn("A3J2-8 (public 18) to the knocker", rules)
        self.assertIn("walker at A3J5-12 (public 9)", rules)
        self.assertIn("DIP 14 routing selection is documented from subversion 39 onward", rules)
        speech = drivers["flight2mb"]["variant_notes"]
        self.assertIn("DIP 14 ON, keep the walker at A3J5-12 (public 9)", speech)
        self.assertIn("DIP 14 OFF, swap those leads so A3J2-8 (public 18) drives the walker", speech)
        self.assertIn("A3J5-12 (public 9) drives the knocker", speech)
        self.assertIn("two revised 2716 speech images at U9 and U10", speech)

    def test_enumeration_and_physical_shared_contacts(self) -> None:
        switches = self.by_address("inputs", "pinmame.input.switch")
        self.assertEqual(set(switches), {-7, -6, -5, *range(1, 41), *range(81, 85)})
        shared = switches[17]
        self.assertFalse(shared["normally_closed"])
        self.assertEqual(shared["physical"]["quantity"], 3)
        self.assertEqual(len(shared["spatial"]["placements"]), 3)
        self.assertEqual(switches[39]["id"], "switch.ball-launcher-contact")
        self.assertEqual(switches[40]["id"], "switch.release-next-rocket-rollover")
        self.assertEqual(shared["spatial"]["placements"][1]["id"], f"{shared['id']}.sensor.hittarget-sw17a")
        self.assertEqual(switches[82]["spatial"]["reason"], "cabinet_or_service")
        direct = self.by_address("inputs", "physical.input.direct")
        self.assertTrue(direct[1]["normally_closed"])
        self.assertTrue(direct[2]["normally_closed"])

    def test_dip23_stock_boot_test_and_modified_special(self) -> None:
        dips = self.by_address("inputs", "pinmame.input.dip")
        self.assertEqual(set(dips), set(range(1, 33)))
        self.assertEqual(dips[23]["id"], "dip.mpu-dip-23")
        self.assertEqual(dips[23]["availability"], "used")
        self.assertEqual(dips[23]["provenance"]["status"], "validated")
        self.assertTrue({flight.STOCK_DIPS, flight.DIP_RUNTIME, flight.IDLEMAN_33, flight.IDLEMAN_3347}
                        <= set(dips[23]["provenance"]["source_refs"]))
        notes = dips[23]["physical"]["notes"]
        self.assertIn("all-DIPs-off boot test", notes)
        self.assertIn("center Special award an extra ball", notes)

    def test_decoder_routes_and_disputed_lamp_connectors(self) -> None:
        coils = self.by_address("outputs", "pinmame.output.solenoid")
        self.assertEqual(set(coils), {*range(1, 16), *range(17, 21), *range(45, 49)})
        self.assertEqual([coils[n]["wiring"]["driver_transistor"] for n in (1, 2, 9, 10, 17, 18, 19, 20)],
                         ["Q2", "Q1", "Q13", "Q14", "Q17", "Q19", "Q15", "Q18"])
        lamps = self.by_address("outputs", "pinmame.output.lamp")
        self.assertEqual(set(lamps), set(range(1, 64)) - {16, 32, 48})
        self.assertEqual(lamps[11]["physical"]["quantity"], 2)
        self.assertEqual(len(lamps[11]["spatial"]["placements"]), 1)
        self.assertIn("second bulb is in the back box", lamps[11]["physical"]["notes"])
        self.assertEqual(lamps[24]["wiring"]["driver_transistor"], "Q25")
        self.assertEqual(lamps[25]["wiring"]["driver_transistor"], "Q24")
        self.assertEqual(lamps[44]["availability"], "used")
        self.assertIn(flight.STOCK_GAME, lamps[44]["provenance"]["source_refs"])
        self.assertEqual(lamps[44]["wiring"]["driver_transistor"], "Q39")
        # The record follows the game's own load list, and the note gives the drawing's other reading.
        for address, pin, wire in ((29, "J2-30", "PUR-W"), (37, "J3-16", "R-B"), (44, "J2-5", "W-BLU"), (46, "J2-5", "W-BLU"),
                                   (53, "J3-4", "R-W"), (55, "J3-4", "R-W"), (59, "J3-13", "B"), (60, "J2-7", "Y-BLU"),
                                   (62, "J2-7", "Y-BLU"), (63, "J2-1", "GREY-Y")):
            with self.subTest(address=address):
                self.assertEqual((lamps[address]["wiring"]["drive_connection"], lamps[address]["wiring"]["drive_wire"]), (pin, wire))
                self.assertIn(address, flight.data.DISPUTED_LAMP_WIRING)
                self.assertIn("drawing", lamps[address]["physical"]["notes"])

    def test_q31_is_an_unfitted_physical_output(self) -> None:
        q31 = self.by_address("outputs", "pinmame.output.lamp")[47]
        self.assertEqual(q31["id"], "lamp.q31-unfitted-lamp-output")
        self.assertEqual(q31["availability"], "unused")
        self.assertEqual(q31["kind"], "lamp")
        self.assertEqual(q31["spatial"]["status"], "not_applicable")
        self.assertEqual(q31["spatial"]["reason"], "unused")
        self.assertEqual(set(q31["provenance"]["source_refs"]),
                         {flight.CORE, flight.MANUAL, flight.SCHEMATIC, flight.RUNTIME,
                          flight.LAMP_TECH_CHART, flight.SCRIPT})
        self.assertEqual(q31["wiring"]["driver_transistor"], "Q31")
        self.assertEqual(q31["wiring"]["drive_connection"], "J2-2")
        self.assertIn("Q31's exact pin remains uncertain", q31["physical"]["notes"])
        self.assertIn("J2-21", self.by_address("outputs", "pinmame.output.lamp")[11]["physical"]["notes"])
        report = load_json(ROOT / flight.REPORT.with_suffix(".json"))
        self.assertEqual(report["unfitted_lamp_public_addresses"], [47])
        with patch.dict(flight.data.LAMP_ROWS, {47: (1,)}):
            with self.assertRaisesRegex(ValueError, "Each factory lamp load row must be assigned exactly once"):
                flight.products()

    def register(self) -> tuple[dict, dict]:
        geometry = load_json(flight.SEEDS / f"{flight.SLUG}-evidence.json")["geometry"]["objects"]
        return load_json(flight.REGISTER_SEED), geometry

    def points(self, inventory: str, group: str, address: int) -> dict:
        item = self.by_address(inventory, group)[address]
        return {point["id"].removeprefix(item["id"] + "."): (point["x"], point["y"]) for point in item["spatial"]["placements"]}

    def test_playfield_general_illumination_is_complete(self) -> None:
        gi = self.by_address("outputs", "physical.output.gi")
        self.assertEqual(set(gi), {1, 2, 3, 4})
        string = gi[1]
        self.assertEqual(string["physical"]["quantity"], 34)
        positions = {p["id"]: p for p in string["spatial"]["placements"]}
        self.assertEqual(len(positions), 34)
        # The three IDs published first keep their places, which an earlier photograph gave separately.
        for identifier, x, y in (("gi.rear-l-a-socket", 0.594498, 0.11241), ("gi.rear-a-s-socket", 0.682381, 0.113178),
                                 ("gi.rear-s-t-socket", 0.772752, 0.1134)):
            self.assertAlmostEqual(positions[identifier]["x"], x, delta=0.002)
            self.assertAlmostEqual(positions[identifier]["y"], y, delta=0.002)
        for side in ("upper", "lower"):
            self.assertIn(flight.BUMPER_PHOTO, positions[f"gi.{side}-bumper-cap"]["provenance"]["source_refs"])
        self.assertEqual({p["role"] for p in positions.values()}, {"emitter"})
        wiring = {n: (gi[n]["wiring"]["power_connection"], gi[n]["wiring"]["return_connection"]) for n in gi}
        self.assertEqual(wiring, {1: ("A2J1-8", "A2J1-1"), 2: ("A2J3-11", "A2J3-2"), 3: ("A2J3-10", "A2J3-1"), 4: ("A2J2-1", "A2J2-5")})
        for address in (2, 3, 4):
            self.assertEqual(gi[address]["spatial"]["reason"], "cabinet_or_service")
            self.assertNotIn("quantity", gi[address]["physical"])
        profile = load_json(ROOT / "controllers/pinmame/stern-mpu200.json")
        group = next(row for row in profile["groups"] if row["id"] == "physical.output.gi")
        self.assertEqual(group["address_rules"], [{"minimum": 1, "maximum": 4}])

    def test_every_position_is_confirmed_inside_the_controls_of_a_photograph(self) -> None:
        seed, geometry = self.register()
        register = flight.load_register({**geometry})
        self.assertEqual([name for name, row in register["positions"].items() if not row["enclosed"]], [])
        for name, row in register["positions"].items():
            self.assertTrue([check for check in row["checks"] if check.get("page") not in (None, "board-scan")], name)
        for item in self.definition["inputs"] + self.definition["outputs"]:
            for point in item["spatial"].get("placements", []):
                self.assertEqual(point["provenance"]["status"], "validated", point["id"])
                self.assertTrue(any(ref.startswith("photo.") for ref in point["provenance"]["source_refs"]), point["id"])
        # Every measured position is a placement of the record.
        used = {name for rows in flight.data.SWITCH_PLACEMENTS.values() for _, name in rows}
        used |= {row[2][1] for row in flight.data.COILS.values() if row[2]} | {"flipper.left", "flipper.right"}
        used |= {name for name in register["positions"] if name.startswith(("gi.", "lamp."))}
        self.assertEqual(used, set(register["positions"]))
        self.assertEqual({name for name in used if name.startswith("lamp.")},
                         {f"lamp.{n}" for n in flight.data.LAMP_ROWS if n not in flight.data.BACKBOX_LAMPS})

    def test_register_refuses_changed_reads(self) -> None:
        seed, geometry = self.register()
        changed = copy.deepcopy(seed)
        changed["pages"]["board-scan"]["reads"]["gi.rear-left"]["pixel"][0] += 1
        with patch.object(flight, "load_json", return_value=changed):
            with self.assertRaisesRegex(ValueError, "differ from the reviewed seed"):
                flight.load_register(geometry)
        moved = copy.deepcopy(seed)
        moved["pages"]["board-scan"]["reads"]["gi.rear-left"]["pixel"][0] += 60
        with self.assertRaisesRegex(ValueError, "do not confirm"):
            flight.evaluate_register(moved, geometry)
        shifted = {**geometry, "Light.L9": {**geometry["Light.L9"], "x": geometry["Light.L9"]["x"] + 0.02}}
        with self.assertRaisesRegex(ValueError, "do not confirm"):
            flight.evaluate_register(seed, shifted)
        dropped = copy.deepcopy(seed)
        dropped["open_holes"] = [hole for hole in dropped["open_holes"] if hole.get("position") != "gi.rear-left"]
        with self.assertRaisesRegex(ValueError, "socket census"):
            flight.evaluate_register(dropped, geometry)

    def test_unconfirmed_place_blocks_the_promotion(self) -> None:
        register = flight.load_register(self.register()[1])
        register["positions"]["walker.entry"]["enclosed"] = False
        with patch.object(flight, "load_register", return_value=register):
            definition = next(payload for path, payload in flight.products().items() if path == flight.DEFINITION)
        self.assertIn(b'"spatial_placement"', definition)
        with patch.object(flight, "load_register", return_value=register), patch.object(sys, "argv", ["curate", "--check"]):
            with self.assertRaisesRegex(SystemExit, "Refusing to demote"):
                flight.main()

    def test_paired_and_projected_places(self) -> None:
        switch, coil = "pinmame.input.switch", "pinmame.output.solenoid"
        for address, output in ((9, 1), (10, 2), (11, 3), (12, 4)):
            (rear, front), arm = self.points("inputs", switch, address).values(), list(self.points("outputs", coil, output).values())[0]
            self.assertLess(rear[1], arm[1])
            self.assertLess(arm[1], front[1])
            self.assertEqual(self.by_address("inputs", switch)[address]["physical"]["quantity"], 2)
        # Both trough wires cross the slot, which the scan shows as one straight cut from its tip to the kicker opening.
        (tip, hole) = (0.5327, 0.9358), (0.663, 0.954)
        places = [list(self.points("inputs", switch, n).values())[0] for n in (35, 34, 33)]
        self.assertEqual([p[0] for p in places], sorted(p[0] for p in places))
        for x, y in places:
            self.assertAlmostEqual(y, tip[1] + (hole[1] - tip[1]) * (x - tip[0]) / (hole[0] - tip[0]), delta=0.004)
        self.assertEqual(places[2], list(self.points("outputs", coil, 10).values())[0])
        # The finger that parks a ball stands in the slot after the entry contact.
        entry, finger = list(self.points("inputs", switch, 39).values())[0], list(self.points("outputs", coil, 9).values())[0]
        self.assertEqual(entry[0], finger[0])
        self.assertLess(entry[1], finger[1])

    def test_mechanism_actuators_and_display_callback_layout(self) -> None:
        bank = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.left-five-bank")
        self.assertIn("coil.left-drop-target-bank-reset", bank["actuators"])
        self.assertEqual(len(bank["actuators"]), 6)
        self.assertEqual(len(bank["sensors"]), 5)
        walker = next(m for m in self.definition["mechanisms"] if m["id"] == "mechanism.ball-walker")
        self.assertEqual(walker["assembly_part_number"], "B-758")
        self.assertEqual(walker["actuators"], ["coil.ball-launcher-walker-release"])
        self.assertEqual(walker["sensors"], ["switch.ball-launcher-contact", "switch.release-next-rocket-rollover"])
        self.assertTrue({flight.WALKER_PHOTO, flight.ENTRY_PHOTO, flight.STOCK_GAME, flight.STOCK_BOOT}
                        <= set(walker["provenance"]["source_refs"]))
        self.assertEqual([(d["segment_start"], d["width"]) for d in self.definition["displays"]],
                         [(1, 7), (9, 7), (17, 7), (25, 7), (35, 2), (38, 2)])

    def test_reproducible_products_and_promotion_gate(self) -> None:
        for path, expected in flight.products().items():
            self.assertEqual((ROOT / path).read_bytes(), expected, path)
        self.assertEqual(self.definition["coverage"]["status"], "author_ready")
        self.assertEqual(self.definition["coverage"]["missing"], [])
        self.assertFalse((ROOT / flight.PARTIAL).exists())
        self.assertEqual(validate_machine(self.definition, ROOT), [])
        trace = load_json(flight.RUNTIME_EVIDENCE)
        run = trace["runtime"]["raw_runs"][0]
        self.assertEqual(file_sha256(ROOT / run["scenario_path"]), run["scenario_sha256"])
        self.assertEqual(set(trace["runtime"]["observations"]["lamp_addresses_seen"]),
                         set(self.by_address("outputs", "pinmame.output.lamp")))

    def test_retained_evidence_when_available(self) -> None:
        if not any(os.environ.get(name) for name in
                   ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")):
            self.skipTest("External evidence roots are unavailable")
        seed = load_json(flight.SEEDS / f"{flight.SLUG}-evidence.json")
        flight.verify_external(seed)

    def test_scanned_holes_when_available(self) -> None:
        root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
        if not root:
            self.skipTest("External VPX sources are unavailable")
        try:
            import fitz
        except ImportError:
            self.skipTest("PyMuPDF is unavailable")
        page = self.register()[0]["pages"]["board-scan"]
        image = fitz.Pixmap(str(Path(root) / page["path"].split(":", 1)[1]))
        self.assertEqual((image.width, image.height), (page["image"]["width"], page["image"]["height"]))
        level = lambda x, y: sum(image.pixel(x, y)[:3]) / 3  # noqa: E731
        for name, read in page["reads"].items():
            if name.startswith("gi."):
                x, y = read["pixel"]
                centre = sum(level(x + dx, y + dy) for dx in range(-6, 7, 3) for dy in range(-6, 7, 3)) / 25
                self.assertLess(centre, 90, name)

    def test_compact_runtime_evidence(self) -> None:
        scenario_paths = set()
        for path in flight.FOLLOWUP_SUMMARIES:
            summary = load_json(path)
            self.assertEqual(validate_against_schema(summary, ROOT / "schemas/evidence.schema.json", path.name), [])
            runtime = summary["runtime"]
            self.assertEqual(set(runtime["observations"]["runs"]), {row["name"] for row in runtime["raw_runs"]})
            scenario_paths.update(run["scenario_path"] for run in runtime["raw_runs"])
        for relative in scenario_paths:
            self.assertEqual(validate_against_schema(load_json(ROOT / relative),
                             ROOT / "schemas/harness-scenario.schema.json", relative), [])
        sources = {source["id"]: source["uri"] for source in self.definition["sources"]}
        dips = self.by_address("inputs", "pinmame.input.dip")
        self.assertTrue({flight.DIP_RUNTIME, flight.DIP_FREE_RUNTIME} <= set(dips[23]["provenance"]["source_refs"]))
        self.assertEqual(sources[flight.DIP_FREE_RUNTIME], "internal:evidence/runtime/stern/flight-2000-free-play-dip23.json")

    def test_retained_stock_runtime_observations_when_available(self) -> None:
        root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
        if not root:
            self.skipTest("External review artifacts are unavailable")
        root = Path(root) / flight.ID
        stock, free_play = [load_json(path)["runtime"]["observations"]["runs"] for path in flight.FOLLOWUP_SUMMARIES]
        service = load_json(root / "service-occupied/trace.json")
        self.assertEqual(service["game"], "flight2k")
        self.assertEqual([step["label"] for step in service["steps"]
                          if any(event["number"] == 47 and 1 in event["states"]
                                 for event in step["transitions"]["lamps"])],
                         ["Service edge 1", "Service edge 2"])
        for driver, runs in (("flight2k", stock), ("flightfp", free_play)):
            for bank, expected in (("00", {1, *range(3, 16)}), ("40", set())):
                with self.subTest(driver=driver, bank=bank):
                    case = f"{driver}-bank3-{bank}"
                    trace = load_json(root / f"followup-dip23-scripted/{case}/trace.json")
                    self.assertIsNone(trace["failure"])
                    self.assertEqual(trace["game"], driver)
                    self.assertEqual({event["number"] for event in trace["events"]
                                      if event["event"] == "solenoid" and event["state"] == 1
                                      and 1 <= event["number"] <= 15}, expected)
                    self.assertEqual(runs[case]["solenoid_addresses_seen"], sorted(expected))

        boot = load_json(root / "followup-stock-boot-observation/trace.json")
        self.assertIsNone(boot["failure"])
        self.assertEqual(boot["game"], "flight2k")
        self.assertEqual(boot["initial_switches"], [{"switch": 33, "state": 1}, {"switch": 34, "state": 1}])
        self.assertEqual([(step["type"], step["seconds"]) for step in boot["steps"]], [("wait", 65)])
        self.assertFalse([e for e in boot["events"] if e["event"] == "switch" and not e.get("initial")])
        recovery = [event for event in boot["events"]
                    if event["event"] == "solenoid" and event["state"] == 1 and event["time_s"] > 8
                    and event["number"] in {9, 17, 20}]
        observed = stock["followup-stock-boot-observation"]
        self.assertEqual([event["number"] for event in recovery], observed["ordered_solenoid_on_sequence"])
        self.assertEqual([event["number"] for event in recovery], [17, 20, 9] * 7)
        self.assertGreater(boot["events"][-1]["time_s"] - recovery[-1]["time_s"], 25)

        gameplay = load_json(root / "followup-stock-game/trace.json")
        self.assertIsNone(gameplay["failure"])
        self.assertEqual(gameplay["game"], "flight2k")
        self.assertEqual(gameplay["scenario"]["sha256"], file_sha256(root / "followup-stock-game/scenario.json"))
        for index in (1, 13, 21):
            solenoids = gameplay["steps"][index - 1]["transitions"]["solenoids"]
            self.assertFalse(any(event["number"] == 9 and 1 in event["states"] for event in solenoids))
        for index in (9, 17):
            solenoids = gameplay["steps"][index - 1]["transitions"]["solenoids"]
            self.assertEqual([event["states"] for event in solenoids if event["number"] == 9], [[0]])
        arrivals = [event["time_s"] for event in gameplay["events"]
                    if event["event"] == "switch" and event["number"] == 39 and event["state"] == 1]
        walker = [event["time_s"] for event in gameplay["events"]
                  if event["event"] == "solenoid" and event["number"] == 9]
        self.assertEqual([round(walker[2 * i] - arrivals[i], 2) for i in range(2)], [0.24, 0.22])
        self.assertEqual([round(walker[2 * i + 1] - walker[2 * i], 2) for i in range(2)], [1.24, 1.24])
        for index, expected in ((4, {7, 10, 15, 19}), (8, {9, 10}), (12, {7, 10, 15}),
                                (16, {9, 10}), (20, {7, 10, 15}), (43, {9}), (46, {17, 20})):
            with self.subTest(step=index):
                step = gameplay["steps"][index - 1]
                self.assertEqual({event["number"] for event in step["transitions"]["solenoids"]
                                  if 1 in event["states"]}, expected)
        for index, expected in ((8, {62: [1]}), (16, {46: [1]}), (28, {53: [0], 55: [1]}),
                                (29, {37: [0]}), (40, {44: [1], 60: [1]})):
            with self.subTest(step=index):
                lamps = gameplay["steps"][index - 1]["transitions"]["lamps"]
                self.assertEqual({event["number"]: event["states"] for event in lamps if event["number"] in expected},
                                 expected)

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
EVIDENCE_ROOTS = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_who_dunnit as curator  # noqa: E402
import who_dunnit_spatial as spatial  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

MECHANISMS = [
    "trough", "auto-plunger", "three-bank", "lift-ramp", "up-down-post", "left-reel", "center-reel", "right-reel", "subway-and-lower-right-lock",
    "left-lock-up", "right-back-popper", "lower-right-flipper", "lower-left-flipper",
]


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def addresses(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {item["binding"]["device"]: item for item in definition[collection]
            if item["binding"]["group"] == group}


class WhoDunnitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = read(curator.PARTIAL)
        cls.switches = addresses(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = addresses(cls.definition, "inputs", "pinmame.input.dip")
        cls.solenoids = addresses(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lamps = addresses(cls.definition, "outputs", "pinmame.output.lamp")
        cls.gi = addresses(cls.definition, "outputs", "pinmame.output.gi")

    def test_driver_identity_and_honest_gate(self) -> None:
        definition = self.definition
        self.assertEqual("bally.who-dunnit.1995", definition["machine"]["id"])
        self.assertEqual(3685, definition["machine"]["ipdb_id"])
        self.assertEqual("0x40", definition["controller"]["hardware_generation"])
        self.assertEqual(set(curator.DRIVERS), {item["id"] for item in definition["drivers"]})
        catalog = read(ROOT / "catalog/pinmame.json")
        self.assertEqual(set(curator.DRIVERS), {item["id"] for item in catalog["drivers"]
                                                if item["machine_id"] == definition["machine"]["id"]})
        self.assertEqual("partial", definition["coverage"]["status"])
        self.assertEqual(["spatial_placement"], definition["coverage"]["missing"])
        self.assertTrue(all(item["physical_compatibility"] == "identical" for item in definition["drivers"]))
        self.assertFalse(curator.READY.exists())

    def test_full_public_addresses_including_cpu_dips(self) -> None:
        matrix = {col * 10 + row for col in range(1, 9) for row in range(1, 9)}
        self.assertEqual(set(range(1, 9)) | matrix | set(range(111, 119)), set(self.switches))
        self.assertEqual(set(range(1, 9)), set(self.dips))
        self.assertEqual(set(range(1, 51)), set(self.solenoids))
        self.assertEqual(matrix, set(self.lamps))
        self.assertEqual(set(range(5)), set(self.gi))
        self.assertEqual((88, 119, len(MECHANISMS)), (len(self.definition["inputs"]), len(self.definition["outputs"]), len(self.definition["mechanisms"])))
        self.assertEqual(MECHANISMS, [item["id"].removeprefix("mechanism.") for item in self.definition["mechanisms"]])
        self.assertEqual("dip_switch", self.dips[8]["spatial"]["reason"])

    def test_manual_switches_and_emulator_normalization(self) -> None:
        optos = {address for address in self.switches if address in curator.OPTO}
        self.assertEqual({12, 25, *range(31, 38), *range(41, 45), 47, 48}, optos)
        self.assertTrue(all(self.switches[address]["normally_closed"] for address in optos))
        self.assertTrue(all(self.switches[address]["physical"]["switch_type"] == "opto" for address in optos))
        self.assertIn("Unshaded", self.switches[12]["physical"]["notes"])
        shaded = {25, *range(31, 38), *range(41, 45), 47, 48}
        for address in shaded:
            self.assertIn("Printed shaded opto cell", self.switches[address]["physical"]["notes"])
            self.assertNotIn("Unshaded", self.switches[address]["physical"]["notes"])
        excerpt = (curator.EXCERPTS / "switch-matrix.md").read_text(encoding="utf-8")
        markers = {int(value) for value in re.findall(r"\| (\d{2}) O \|", excerpt)}
        self.assertEqual(shaded, markers)
        self.assertEqual("constant", self.switches[24]["kind"])
        self.assertTrue(self.switches[24]["constant_active"])
        self.assertEqual("validated", self.switches[115]["spatial"]["status"])  # PDF 127 F5 reaches the spinner
        self.assertEqual((0.837256, 0.356449), (self.switches[115]["spatial"]["placements"][0]["x"],
                                                   self.switches[115]["spatial"]["placements"][0]["y"]))
        self.assertIn(curator.RUNTIME_SRC, self.switches[115]["provenance"]["source_refs"])

    def test_lower_eos_factory_construction_is_distinct_from_synthesized_transport(self) -> None:
        sources = {source["id"]: source for source in self.definition["sources"]}
        locator = sources[curator.FLIPPER_PART_SRC]["locator"]
        for reading in ("item 2 as SW-1A-194 Switch Assembly", "generic PDF 98 Flipper Notes block (Notes 2/4)",
                        "0.062 (+/- 0.015) inch", "PDF 99 item 2 identifies the same SW-1A-194 part"):
            self.assertIn(reading, locator)
        self.assertNotIn("Note 1", locator)
        expected = {
            111: ("A-14876-R-5", "F1", "J906-1"),
            113: ("A-15849-L-4", "F3", "J906-3"),
        }
        for address, (assembly, manual_address, connector) in expected.items():
            switch = self.switches[address]
            self.assertFalse(switch["normally_closed"])
            self.assertEqual("leaf", switch["physical"]["switch_type"])
            self.assertEqual("SW-1A-194", switch["physical"]["part_number"])
            self.assertEqual(connector, switch["wiring"]["control_connection"])
            self.assertEqual(manual_address, switch["aliases"][1]["value"])
            self.assertEqual("validated", switch["provenance"]["status"])
            self.assertIn(curator.FLIPPER_PART_SRC, switch["provenance"]["source_refs"])
            self.assertNotIn(curator.RUNTIME_SRC, switch["provenance"]["source_refs"])
            self.assertIn(assembly, switch["physical"]["notes"])
            self.assertIn("generic PDF 98 Flipper Notes block (Notes 2/4)", switch["physical"]["notes"])
            self.assertIn("normally-open physical rest leaf contact", switch["physical"]["notes"])
            self.assertIn("does not measure live physical travel, current or timing", switch["physical"]["notes"])
        self.assertEqual("opto", self.switches[112]["physical"]["switch_type"])
        self.assertEqual("opto", self.switches[114]["physical"]["switch_type"])
        excerpt = (curator.EXCERPTS / "flipper-circuits.md").read_text(encoding="utf-8")
        self.assertIn("## Lower E.O.S. switch construction", excerpt)
        self.assertIn("The note block occurs on PDF 98; PDF 99", excerpt)
        self.assertIn("| 4 | 4105-01019-10 | 4105-01019-10 | Sh. Metal Screw, #5 x 5/8 inch |", excerpt)
        self.assertIn("| 18g | 4410-01132-00 | 4410-01132-00 | Nut 10-32 ESN |", excerpt)
        self.assertNotIn("4105-0119-10", excerpt)
        self.assertNotIn("4401-01132-00", excerpt)
        for mechanism_id in ("mechanism.lower-right-flipper", "mechanism.lower-left-flipper"):
            mechanism = next(item for item in self.definition["mechanisms"] if item["id"] == mechanism_id)
            self.assertIn("SW-1A-194 leaf switch, open at rest", mechanism["behavior"])

    def test_manual_bulbs_reels_and_flipper_circuits(self) -> None:
        for address in (56, 57, 58):
            self.assertEqual("24-8768", self.lamps[address]["physical"]["part_number"])
            self.assertEqual("A-20527", self.lamps[address]["physical"]["assembly_part_number"])
        self.assertEqual("J138-7", self.lamps[71]["wiring"]["drive_connection"])
        self.assertEqual("J138-9", self.lamps[81]["wiring"]["drive_connection"])
        self.assertEqual("J902-1 playfield", self.solenoids[36]["wiring"]["drive_connection"])
        self.assertEqual("Fliptronic II board A-15472-1", self.solenoids[36]["wiring"]["board"])
        for address in range(37,45):
            self.assertEqual("unused",self.solenoids[address]["availability"])
            self.assertEqual("virtual",self.solenoids[address]["spatial"]["reason"])
            self.assertIn("No service test of the three examined ROMs changed it",self.solenoids[address]["physical"]["notes"])
        self.assertEqual(["29"], [a["value"] for a in self.solenoids[45]["aliases"]
                                   if a["namespace"] == "manual.solenoid"])
        self.assertEqual("J902-13", self.solenoids[45]["wiring"]["drive_connection"])
        self.assertEqual("J902-7", self.solenoids[48]["wiring"]["drive_connection"])
        expected={45:("Q4","J902-13","Yel-Grn","J907-1","Red-Grn","A-14876-R-5"),
                  46:("Q11","J902-11","Org-Grn","J907-1","Red-Grn","A-14876-R-5"),
                  47:("Q3","J902-9","Yel-Blu","J907-4","Red-Blu","A-15849-L-4"),
                  48:("Q9","J902-7","Org-Blu","J907-4","Red-Blu","A-15849-L-4")}
        for address,(driver,connector,wire,feed,feed_wire,assembly) in expected.items():
            output=self.solenoids[address]
            self.assertEqual("FL-15411",output["physical"]["part_number"])
            self.assertEqual("validated",output["provenance"]["status"])
            self.assertEqual(assembly,output["physical"]["assembly_part_number"])
            self.assertEqual((driver,connector,wire,feed,feed_wire),
                             tuple(output["wiring"][key] for key in ("driver_transistor","drive_connection","drive_wire","power_connection","power_wire")))
        flippers={m["id"]:m for m in self.definition["mechanisms"] if "flipper" in m["id"]}
        self.assertEqual({"mechanism.lower-right-flipper","mechanism.lower-left-flipper"},set(flippers))
        self.assertEqual((["solenoid.45","solenoid.46"],["switch.fliptronic-111","switch.fliptronic-112"]),
                         (flippers["mechanism.lower-right-flipper"]["actuators"],flippers["mechanism.lower-right-flipper"]["sensors"]))
        self.assertEqual((["solenoid.47","solenoid.48"],["switch.fliptronic-113","switch.fliptronic-114"]),
                         (flippers["mechanism.lower-left-flipper"]["actuators"],flippers["mechanism.lower-left-flipper"]["sensors"]))
        for mechanism in flippers.values():
            self.assertEqual("validated", mechanism["provenance"]["status"])
            self.assertIn("FL-15411", mechanism["behavior"])
            self.assertIn(curator.RUNTIME_SRC, mechanism["provenance"]["source_refs"])
        for address in (23, 24, 25, 26, 27, 28):
            self.assertEqual("14-8024 12V", self.solenoids[address]["physical"]["part_number"])
            notes = self.solenoids[address]["physical"]["notes"]
            self.assertIn("A-19745-1 Stepper Motor PCB w/Spacers (3)", notes)
            self.assertIn("A-19043-1", notes)
            self.assertIn("relationship and identical assembly identity are unverified", notes)
        self.assertEqual("24-8704", self.solenoids[18]["physical"]["part_number"])
        self.assertEqual(3, self.solenoids[20]["physical"]["quantity"])
        self.assertEqual("24-6549", self.gi[0]["physical"]["part_number"])
        self.assertEqual("24-8768", self.gi[4]["physical"]["part_number"])
        self.assertEqual(["solenoid.23", "solenoid.24"],
                         next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.left-reel")["actuators"])

    def test_pdf_128_solenoid_table_is_complete_and_separate_from_gi(self) -> None:
        rows = curator.solenoid_table()
        self.assertEqual(set(range(1, 29)) | {36}, set(rows))
        expected = {
            1: ("Q82", "J130-1 playfield", "Vio-Brn", "AE-26-1500"),
            2: ("Q80", "J130-2 playfield", "Vio-Red", "AE-23-800"),
            3: ("Q78", "J130-4 playfield", "Vio-Org", "AE-27-1200"),
            4: ("Q76", "J130-5 playfield", "Vio-Yel", "AE-24-900"),
            5: ("Q64", "J130-6 playfield", "Vio-Grn", "AE-26-1200"),
        }
        for address, (transistor, connector, wire, part) in expected.items():
            self.assertEqual(("J107-2 playfield", transistor, connector, wire, part),
                             tuple(rows[address][index] for index in (3, 4, 5, 6, 7)))
            output = self.solenoids[address]
            self.assertEqual("WPC Security Power Driver Board", output["wiring"]["board"])
            self.assertEqual(("J107-2 playfield", transistor, connector, wire),
                             tuple(output["wiring"][key] for key in
                                   ("power_connection", "driver_transistor", "drive_connection", "drive_wire")))
            self.assertEqual(part, output["physical"]["part_number"])
        self.assertEqual(("J121-1", "J121-7", "24-6549"),
                         (self.gi[0]["wiring"]["power_connection"], self.gi[0]["wiring"]["return_connection"],
                          self.gi[0]["physical"]["part_number"]))

    def test_solenoid_table_rejects_duplicate_incomplete_or_unrecognized_table(self) -> None:
        source = (curator.EXCERPTS / "solenoid-flasher.md").read_text(encoding="utf-8")
        header = "| No. | Function | Printed type | Voltage connector | Drive transistor | Drive connector | Wire | Fitted device |"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "solenoid-flasher.md"
            path.write_text(source.replace("| 02 | Plunger |", "| 01 | Plunger |", 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate printed solenoid address 1"):
                curator.solenoid_table(path)
            incomplete = "\n".join(line for line in source.splitlines()
                                   if not line.startswith("| 36 | Up Down Post |")) + "\n"
            path.write_text(incomplete, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "incomplete printed WHO dunnit solenoid table"):
                curator.solenoid_table(path)
            path.write_text(source.replace(header, "| Circuit | Function | Printed type | Voltage connector | Drive transistor | Drive connector | Wire | Fitted device |", 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing required WHO dunnit Solenoid/Flasher table header"):
                curator.solenoid_table(path)

    def test_service_tests_name_every_used_address(self) -> None:
        """Each used address rests on the ROM test that names it."""
        sweep, single = curator.RUN["switch-edges-sweep"], curator.RUN["single-lamps"]
        for address, switch in self.switches.items():
            if 11 <= address <= 118 and switch["availability"] == "used" and address not in {111, 113, 115}:
                self.assertIn(sweep, switch["provenance"]["source_refs"], address)
        for address, lamp in self.lamps.items():
            if lamp["availability"] == "used":
                self.assertIn(single, lamp["provenance"]["source_refs"], address)
        for gi in self.gi.values():
            self.assertIn(curator.RUN["gi-test"], gi["provenance"]["source_refs"])
        for address in (45, 46, 47, 48):
            self.assertIn(curator.RUN["flipper-coil-test"], self.solenoids[address]["provenance"]["source_refs"])
        self.assertEqual("unused", self.switches[117]["availability"])

    def test_prototype_roms_answer_every_test_like_production(self) -> None:
        for driver in ("wd_03r", "wd_048r"):
            document = read(ROOT / f"evidence/runtime/wpc-security/who-dunnit-{driver}-service-tests.json")
            self.assertEqual([driver], document["driver_ids"])
            record = next(item for item in self.definition["drivers"] if item["id"] == driver)
            self.assertEqual("identical", record["physical_compatibility"])
            self.assertIn("drives the same outputs as wd_12", record["variant_notes"])

    def test_the_manuals_disagreements_block_nothing(self) -> None:
        self.assertEqual("AE-26-1200", self.solenoids[13]["physical"]["part_number"])
        self.assertIn("AE-26-1500", self.solenoids[13]["physical"]["notes"])
        conflicts = self.definition["conflicts"]
        self.assertEqual(4, len(conflicts))
        by_id={conflict["id"]:conflict for conflict in conflicts}
        # Connector, pin and wire-colour disagreements are wiring details: kept, but not blocking.
        wiring_details={"conflict.lamp-matrix-connectors","conflict.left-flipper-opto-wire","conflict.reel-drive-connectors"}
        for conflict in conflicts:
            self.assertEqual("ignored", conflict["status"])
            if conflict["id"] in wiring_details:
                self.assertIn("wiring-detail disagreement", conflict["rationale"])
            self.assertIn("Resolution path:", conflict["description"])
            self.assertGreaterEqual(len(set(conflict["source_refs"])),2)
        lamps=by_id["conflict.lamp-matrix-connectors"]
        for reading in ("J137-1..6","J133-1,2,4..9","J133 Not Used","J137 Not Used",
                        "J138-1..7/9","J138-8 Key","J135-1,2,4..9","J134-7..9","J136-3"):
            self.assertIn(reading,lamps["description"])
        for lamp in self.lamps.values():
            self.assertEqual("validated",lamp["provenance"]["status"])
            self.assertIn(curator.LAMP_CONNECTOR_SRC,lamp["provenance"]["source_refs"])
            self.assertIn("follows the PDF 124 (2-42) lamp matrix",lamp["physical"]["notes"])
            self.assertIn("conflict.lamp-matrix-connectors is ignored",lamp["physical"]["notes"])
            self.assertIn("PDF 159 (3-27) lists", lamp["physical"]["notes"])
            self.assertIn("J138-7/column 7 and J138-9/column 8", lamp["physical"]["notes"])
            self.assertIn("J138-8 is a key", lamp["physical"]["notes"])
            self.assertNotIn("instead lists", lamp["physical"]["notes"])
        self.assertEqual("J137-1",self.lamps[11]["wiring"]["drive_connection"])
        self.assertEqual("J133-1",self.lamps[11]["wiring"]["return_connection"])
        self.assertIn("J134-8",self.lamps[87]["physical"]["notes"])
        self.assertIn("J134-9",self.lamps[88]["physical"]["notes"])
        opto=by_id["conflict.left-flipper-opto-wire"]
        self.assertIn("Black-Gray",opto["description"])
        self.assertIn("Blue-Gray",opto["description"])
        self.assertEqual("validated",self.switches[114]["provenance"]["status"])
        self.assertEqual("J905-2",self.switches[114]["wiring"]["control_connection"])
        # The game's own switch matrix decides the structured colour; the board list's reading stays in the note.
        self.assertEqual("Black-Gray",self.switches[114]["wiring"]["control_wire"])
        self.assertIn("Blue-Gray",self.switches[114]["physical"]["notes"])
        self.assertEqual("Black-Violet",self.switches[112]["wiring"]["control_wire"])
        self.assertEqual("validated",self.definition["coverage"]["dimensions"]["physical_wiring"])
        for address in (45, 46, 47, 48):
            for reading in ("PDF 98–99", "PDF 128–129", "PDF 137", "FL-15411", "FL-11541"):
                self.assertIn(reading, self.solenoids[address]["physical"]["notes"])

    def test_gi_strings_follow_the_wiring_table_and_the_roms_own_test(self) -> None:
        expected = (("J121-1", "J121-7", "24-6549", "playfield"),
                    ("J121-2", "J121-8", "24-6549", "playfield"),
                    ("J121-3", "J121-9", "24-6549", "playfield"),
                    ("J120-5", "J120-10", "24-8768", "backbox"),
                    ("J120-6", "J120-11", "24-8768", "backbox"))
        for address, (power, ret, bulb, location) in enumerate(expected):
            output = self.gi[address]
            self.assertEqual((power, ret), (output["wiring"]["power_connection"], output["wiring"]["return_connection"]))
            self.assertEqual((bulb, location), (output["physical"]["part_number"], output["physical"]["location"]))
            self.assertEqual("validated", output["provenance"]["status"])
            self.assertIn(curator.LAMP_CONNECTOR_SRC, output["provenance"]["source_refs"])
            self.assertIn("T.6 test names the string", output["physical"]["notes"])
            if address >= 3:
                self.assertEqual("not_applicable", output["spatial"]["status"])
                self.assertEqual("cabinet_or_service", output["spatial"]["reason"])
                self.assertEqual("validated", output["spatial"]["provenance"]["status"])
            else:
                self.assertEqual("observed", output["spatial"]["status"])
        self.assertFalse(any("gi.string" in conflict["path"] for conflict in self.definition["conflicts"]))

    def test_applicable_bulb_legend_is_retained_in_hashed_excerpt(self) -> None:
        excerpt = (curator.EXCERPTS / "solenoid-flasher.md").read_text(encoding="utf-8")
        self.assertEqual({("24-6549", "#44"), ("24-8704", "#89"),
                          ("24-8768", "#555"), ("24-8802", "#906")},
                         set(re.findall(r"^\| (24-\d+) \| (#\d+) \|$", excerpt, re.MULTILINE)))

    def test_reel_connector_claims_remain_source_specific(self) -> None:
        conflict = next(item for item in self.definition["conflicts"]
                        if item["id"] == "conflict.reel-drive-connectors")
        self.assertEqual({curator.REEL_TABLE_SRC, curator.REEL_BOARD_SRC}, set(conflict["source_refs"]))
        sources = {source["id"]: source for source in self.definition["sources"]}
        self.assertIn("PDF page 128, printed 2-46", sources[curator.REEL_TABLE_SRC]["locator"])
        self.assertIn("PDF page 155, printed 3-23", sources[curator.REEL_BOARD_SRC]["locator"])
        expected = {23: ("J126-7", "J122-3", "Blue-Orange"),
                    24: ("J126-8", "J122-4", "Blue-Yellow"),
                    27: ("J122-3", "J126-7", "Blue-Violet"),
                    28: ("J122-4", "J126-8", "Blue-Gray")}
        for address, (table_pin, board_pin, board_wire) in expected.items():
            output = self.solenoids[address]
            self.assertEqual(f"{table_pin} playfield", output["wiring"]["drive_connection"])
            self.assertEqual("validated", output["provenance"]["status"])
            self.assertIn("conflict.reel-drive-connectors is ignored", output["physical"]["notes"])
            self.assertTrue(set(conflict["source_refs"]) <= set(output["provenance"]["source_refs"]))
            self.assertIn(f"{board_pin} {board_wire}", output["physical"]["notes"])
            self.assertIn("not a physical connector choice", output["physical"]["notes"])
        for address, connector in ((25, "J122-1"), (26, "J122-2")):
            self.assertEqual(f"{connector} playfield", self.solenoids[address]["wiring"]["drive_connection"])
            self.assertEqual("validated", self.solenoids[address]["provenance"]["status"])

    def test_auxiliary_optos_are_optional_second_inputs(self) -> None:
        self.assertEqual("J905-1", self.switches[112]["wiring"]["control_connection"])
        self.assertEqual("J905-2", self.switches[114]["wiring"]["control_connection"])
        conflict = next(item for item in self.definition["conflicts"]
                        if item["id"] == "conflict.auxiliary-flipper-opto-fitment")
        self.assertIn("PDF 126 (printed 2-44)", conflict["description"])
        self.assertIn("PDF 157 (printed 3-25)", conflict["description"])
        for address, connector, wire, first in ((116, "J905-3", "Black-Yellow", 112),
                                                (118, "J905-5", "Black-Blue", 114)):
            switch = self.switches[address]
            self.assertEqual("optional", switch["availability"])
            self.assertEqual("opto", switch["physical"]["switch_type"])
            self.assertNotIn("part_number", switch["physical"])
            self.assertEqual((connector, wire), (switch["wiring"]["control_connection"],
                                               switch["wiring"]["control_wire"]))
            self.assertIn(curator.RUN["switch-edges-sweep"], switch["provenance"]["source_refs"])
            self.assertIn(f"as it does the one at public {first}", switch["physical"]["notes"])
            self.assertEqual("cabinet_or_service", switch["spatial"]["reason"])
        for address in (33, 34, 35):
            self.assertEqual("unused", self.solenoids[address]["availability"])

    def test_relied_core_artifacts_are_pinned_and_mismatch_rejected(self) -> None:
        sources={source["id"]:source for source in self.definition["sources"]}
        self.assertEqual({"wd.c","core.c","wpc.c","core.h"},{Path(path).name for path in curator.CORE_ARTIFACTS})
        for path,(source_id,digest,_) in curator.CORE_ARTIFACTS.items():
            source=sources[source_id]
            self.assertEqual(curator.PIN,source["revision"])
            self.assertEqual(digest,source["sha256"])
            self.assertTrue(source["uri"].endswith(f"/{curator.PIN}/{path}"))
            self.assertIn(source_id,self.solenoids[45]["provenance"]["source_refs"])
        configured_root = next((os.environ[name] for name in EVIDENCE_ROOTS if os.environ.get(name)), None)
        if configured_root:
            source_id, _, locator = curator.CORE_ARTIFACTS["src/wpc/core.h"]
            with patch.dict(curator.CORE_ARTIFACTS, {"src/wpc/core.h": (source_id, "0" * 64, locator)}):
                for name in EVIDENCE_ROOTS:
                    supplied = {root: configured_root if root == name else "" for root in EVIDENCE_ROOTS}
                    with self.subTest(root=name), patch.dict(os.environ, supplied):
                        with self.assertRaisesRegex(RuntimeError, "core artifact missing or mismatch: src/wpc/core.h"):
                            curator.verify_external()

    def test_core_check_is_required_by_each_evidence_root_only(self) -> None:
        with patch.dict(os.environ, {}, clear=True), patch.object(curator, "verify_core_checkout") as check:
            curator.verify_external()
            check.assert_not_called()
        for name in EVIDENCE_ROOTS:
            with self.subTest(root=name), patch.dict(os.environ, {name: "supplied"}, clear=True):
                with patch.object(curator, "verify_core_checkout", side_effect=RuntimeError("core check required")) as check:
                    with self.assertRaisesRegex(RuntimeError, "core check required"):
                        curator.verify_external()
                    check.assert_called_once_with()
        with tempfile.TemporaryDirectory() as directory:
            for name in EVIDENCE_ROOTS:
                with self.subTest(missing_core_root=name), patch.dict(os.environ, {name: directory}, clear=True):
                    with patch.object(curator, "resolve_working_root", return_value=Path(directory)):
                        with self.assertRaisesRegex(RuntimeError, "core checkout missing"):
                            curator.verify_external()

    def test_exact_local_artifacts_and_determinism(self) -> None:
        self.assertEqual(curator.PARTIAL.read_bytes(), curator.SEED.read_bytes())
        self.assertEqual(canonical_bytes(curator.build()), curator.PARTIAL.read_bytes())
        self.assertEqual(curator.KNOWLEDGE_SEED.read_bytes(),curator.KNOWLEDGE.read_bytes())
        self.assertEqual("emitter",self.solenoids[17]["spatial"]["placements"][0]["role"])
        self.assertEqual("sensor",self.switches[12]["spatial"]["placements"][0]["role"])
        self.assertEqual("sensor",self.switches[66]["spatial"]["placements"][0]["role"])
        for source in self.definition["sources"]:
            if source["id"] == curator.MANUAL_SRC:
                for excerpt in source["excerpts"]:
                    data = (ROOT / excerpt["path"]).read_bytes()
                    self.assertEqual(hashlib.sha256(data).hexdigest(), excerpt["sha256"])
        curator.check()

    def test_every_placement_status_follows_its_evidence(self) -> None:
        placements={placement["id"]:placement for device in self.definition["inputs"]+self.definition["outputs"]
                    for placement in (device.get("spatial") or {}).get("placements") or []}
        self.assertEqual(192,len(placements))
        observed={name for name,placement in placements.items() if placement["provenance"]["status"]=="observed"}
        bulbs={spatial._gi_id(short) for _,open_ in spatial.GI_BULBS.values() for short in open_.split()}
        self.assertEqual(26,len(bulbs))
        self.assertEqual(bulbs|{"switch.37.ramp-opto"}|{f"switch.{address}.trough-opto" for address in range(31,36)},observed)
        self.assertFalse(spatial.RETIRED&set(placements))
        self.assertEqual((17,16,18),tuple(len(self.gi[address]["spatial"]["placements"]) for address in range(3)))
        self.assertEqual((17,16,18),tuple(self.gi[address]["physical"]["quantity"] for address in range(3)))
        report=read(curator.REPORT)
        self.assertEqual(sorted(observed),sorted(report["observed_placements"]))
        covered=set(report["confirmed"])|set(report["openings"])|spatial.CALLOUT_ONLY|{name for *_,name in spatial.CAMERA_PLACES}
        covered|={name for pair in spatial.SLING_SWITCHES.values() for name,_ in pair}|{"output.02.shooter-lane"}
        self.assertEqual(set(),{name for name in placements if name not in covered|observed and not name.startswith("gi.")}-spatial.CAMERA_CHECKED)
        self.assertFalse(spatial.CALLOUT_ONLY&(set(report["drawing_callouts"]["not_validated"])|set(report["drawing_callouts"]["not_checked"])))

    def test_gi_excerpt_and_record_name_the_same_traced_bulbs(self) -> None:
        rows=re.findall(r"^\| ([123]) \| `(gi\.string-0\d\.candidate-\d+)` \|.*\| (traced|not traced) \|$",
                        (curator.EXCERPTS/"gi-sockets-and-wires.md").read_text(encoding="utf-8"),re.MULTILINE)
        self.assertEqual(51,len(rows))
        listed={(int(string),name,"validated" if traced=="traced" else "observed") for string,name,traced in rows}
        recorded={(address+1,placement["id"],placement["provenance"]["status"]) for address in range(3)
                  for placement in self.gi[address]["spatial"]["placements"]}
        self.assertEqual(listed,recorded)

    def test_the_trough_optos_follow_the_drawn_board(self) -> None:
        points={address:self.switches[address]["spatial"]["placements"][0] for address in range(31,36)}
        steps=[points[address]["x"]-points[address+1]["x"] for address in range(31,35)]
        self.assertTrue(all(abs(step-.048)<.002 for step in steps[1:]),steps)
        self.assertAlmostEqual(1.69,steps[0]/steps[1],delta=.05)
        feed=self.solenoids[1]["spatial"]["placements"][0]
        self.assertLess(abs(points[32]["x"]-feed["x"])+abs(points[32]["y"]-feed["y"]),.03)
        seed=read(ROOT/spatial.CAMERA_SEEDS["trough"])
        moved=copy.deepcopy(seed)
        moved["frame_points"]["front left hole"][0]+=.01
        original=spatial._seed
        with patch.object(spatial,"_seed",side_effect=lambda path:moved if path==spatial.CAMERA_SEEDS["trough"] else original(path)):
            with self.assertRaisesRegex(RuntimeError,"front left hole is not where the bare board has it"):
                spatial._refuse_moved_front_edge()

    def test_moved_places_and_retired_names_are_refused(self) -> None:
        placements=spatial.drawing_callouts.placements_of(self.definition)
        statuses={name:"observed" for name in placements}
        with self.assertRaisesRegex(RuntimeError,"Retired placement identifiers"):
            spatial.checked({**placements,"switch.37.factory-drawing":(.1,.1)},statuses)
        x,y=placements["switch.12.left-reel-index"]
        with self.assertRaisesRegex(RuntimeError,"outside the reels"):
            spatial.checked({**placements,"switch.12.left-reel-index":(x,y+.2)},statuses)
        with self.assertRaisesRegex(RuntimeError,"do not hold these places within the limit: .*ramp-opto-a"):
            spatial.checked(placements,{**statuses,"switch.37.ramp-opto":"validated"})

    def test_knowledge_note_drift_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            changed=Path(directory)/"who-dunnit-1995.md"
            changed.write_bytes(curator.KNOWLEDGE_SEED.read_bytes()+b"unexpected drift\n")
            with patch.object(curator,"KNOWLEDGE",changed):
                with self.assertRaisesRegex(RuntimeError,"deterministic artifact drift"):
                    curator.check()

    def test_geometry_seed_and_supplied_source_mismatch_fail_closed(self) -> None:
        seed=read(curator.GEOMETRY_SEED)
        with tempfile.TemporaryDirectory() as directory:
            bad=Path(directory)/"geometry.json"
            seed["candidates"][0]["normalized_playfield"]["x"]=-1
            bad.write_text(json.dumps(seed),encoding="utf-8")
            with patch.object(curator,"GEOMETRY_SEED",bad):
                with self.assertRaisesRegex(ValueError,"invalid WHO dunnit geometry candidate"):
                    curator.geometry_candidates()
            if os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
                seed["candidates"][0]["normalized_playfield"]["x"]=round(seed["candidates"][0]["raw_vpu"]["x"]/953,6)
                seed["candidates"][0]["projection_class"]="wrong_class"
                bad.write_text(json.dumps(seed),encoding="utf-8")
                with patch.object(curator,"GEOMETRY_SEED",bad):
                    with self.assertRaisesRegex(RuntimeError,"differ from pinned measurements"):
                        curator.verify_external()

    def test_external_source_roots_when_configured(self) -> None:
        if not all(os.environ.get(name) for name in EVIDENCE_ROOTS):
            self.skipTest("retained external roots not configured")
        curator.verify_external()
        base = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / curator.MID / "session-20260930/sol-runtime"
        expected = {"bank": {22}, "ramp-up": {16}, "ramp-down": {5}, "reels": {23, 24, 25, 26, 27, 28}}
        for key, outputs in expected.items():
            name = curator.SOL_RUNTIME[key][0]
            trace = read(base / "traces" / f"{name}.json")
            scenario = read(base / "scenarios" / f"{name}.json")
            self.assertIsNone(trace["failure"], key)
            self.assertFalse(any(action["type"] in {"pulse_key", "set_key"} for action in scenario["actions"]), key)
            asserted = {event["number"] for event in trace["events"]
                        if event.get("event") == "solenoid" and event.get("state") == 1}
            self.assertTrue(outputs <= asserted, (key, asserted))
        curator.verify_opto_evidence(base)
        opto_source=next(source for source in self.definition["sources"] if source["id"]=="runtime.who-dunnit.optos.wd-12")
        for address,states in curator.OPTO_FRAMES.items():
            self.assertEqual({0,1},set(states))
            for state,(step,frame,digest) in states.items():
                self.assertIn(f"public {address} raw {state}, action/trace step {step}",opto_source["locator"])
                self.assertIn(f"DMD {frame} SHA-256 {digest}",opto_source["locator"])

    def test_supplied_missing_evidence_root_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ,{"PINMAME_REVIEW_ARTIFACTS_ROOT":directory},clear=True), patch.object(curator,"verify_core_checkout"):
                with self.assertRaises(FileNotFoundError):
                    curator.verify_external()

    def test_opto_release_frame_and_causal_mismatches_rejected(self) -> None:
        review_root=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
        if not review_root:
            self.skipTest("retained runtime root not configured")
        base=Path(review_root)/curator.MID/"session-20260930/sol-runtime"
        curator.verify_opto_evidence(base)
        bad_frames=copy.deepcopy(curator.OPTO_FRAMES)
        step,frame,_=bad_frames[12][0]
        bad_frames[12][0]=(step,frame,"0"*64)
        with patch.object(curator,"OPTO_FRAMES",bad_frames):
            with self.assertRaisesRegex(RuntimeError,"DMD frame mismatch: 12 raw 0"):
                curator.verify_opto_evidence(base)
        original_load=curator.load_json
        for target,mutate,message in (
            ("scenarios",lambda result:result["actions"][9].update(state=1),"causal action/trace mismatch"),
            ("traces",lambda result:result["steps"][9].update(step=9),"causal action/trace mismatch"),
            ("traces",lambda result:next(e for e in result["events"] if e.get("event")=="switch" and e.get("step")==10).update(number=25),"causal switch event mismatch"),
            ("traces",lambda result:result["snapshots"][10]["displays"][0].update(artifact=result["snapshots"][9]["displays"][0]["artifact"]),"causal native frame mismatch"),
            ("traces",lambda result:result["snapshots"][10]["displays"][0].update(pixel_sha256="0"*64),"ROM pixel/trace mismatch"),
        ):
            with self.subTest(target=target,message=message):
                def changed_load(path: Path) -> dict:
                    result=original_load(path)
                    if path.parent.name==target:
                        mutate(result)
                    return result
                with patch.object(curator,"load_json",side_effect=changed_load):
                    with self.assertRaisesRegex(RuntimeError,message):
                        curator.verify_opto_evidence(base)


if __name__ == "__main__":
    unittest.main()

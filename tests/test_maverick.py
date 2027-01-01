"""Regression gates for Maverick The Movie's physical machine, public paths and retained evidence.

The fixtures below protect independently read facts rather than copying the curator's arrays.
External gates recompute manifests, raw observations, frame readings and geometry when evidence
roots are supplied, and refuse mutated runs.
"""
from __future__ import annotations

import copy
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_maverick as curator
from pinmame_game_defs.jsonio import canonical_bytes, load_json

KEY = "data-east.maverick.1994"
WIRING = ("driver_transistor", "board", "control_wire", "control_connection", "power_wire", "power_connection")


def devices(definition, field, group):
    return {d["binding"]["device"]: d for d in definition[field] if d["binding"]["group"] == group}


def placements(device):
    return (device.get("spatial") or {}).get("placements") or []


class MaverickDefinitionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.definition = load_json(curator.DEFINITION_PATH)
        cls.switches = devices(cls.definition, "inputs", "pinmame.input.switch")
        cls.coils = devices(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lamps = devices(cls.definition, "outputs", "pinmame.output.lamp")
        cls.readings = load_json(curator.READINGS_PATH)["readings"]
        cls.runs = load_json(curator.RUNTIME_PATH)["runtime"]["observations"]["runs"]
        cls.report = load_json(curator.SPATIAL_REPORT_PATH)

    def test_identity_variants_and_controller_are_data_east_3b(self):
        machine = self.definition["machine"]
        self.assertEqual((KEY, 1561, "500-5531-01", "GrN9V-ML8nw", 1994, "Data East"),
                         tuple(machine[k] for k in ("id", "ipdb_id", "model_number", "opdb_id", "year", "manufacturer")))
        drivers = {d["id"]: d for d in self.definition["drivers"]}
        self.assertEqual({"mav_402", "mav_401", "mav_404g", "mav_400", "mav_200", "mav_100"}, set(drivers))
        self.assertEqual(set(drivers) - {"mav_402"}, {n for n, d in drivers.items() if d.get("clone_of") == "mav_402"})
        self.assertEqual({"mav_100"}, {n for n, d in drivers.items() if d["manufacturer"] == "Data East"})
        self.assertTrue(all(d["physical_compatibility"] == "identical" and d["year"] == "1994" for d in drivers.values()))
        self.assertIn("192x64 display dated OCTOBER 5, 1994", drivers["mav_100"]["variant_notes"])
        self.assertIn("was not run", drivers["mav_200"]["variant_notes"])
        self.assertEqual(("pinmame.dataeast", "0x8000"), (self.definition["controller"]["platform"], self.definition["controller"]["hardware_generation"]))
        self.assertEqual([(192, 64)], [(d["width"], d["height"]) for d in self.definition["displays"]])
        self.assertEqual((952, 2162), (machine["playfield"]["width"], machine["playfield"]["height"]))

    def test_entire_public_inventory_and_availability(self):
        self.assertEqual({-7, -6, *range(1, 65), *range(81, 89)}, set(self.switches))
        self.assertEqual(set(range(1, 65)), set(self.coils))
        self.assertEqual(set(range(1, 65)), set(self.lamps))
        self.assertEqual({9, 10, 48}, {n for n in range(1, 65) if self.switches[n]["availability"] == "unused"})
        self.assertEqual({13, 36}, {n for n, d in self.lamps.items() if d["availability"] == "unused"})
        self.assertFalse({n for n, d in self.coils.items() if d["availability"] == "unknown"})
        self.assertEqual({24, *range(33, 45), *range(49, 65)}, {n for n, d in self.coils.items() if d["availability"] == "unused"})
        jumper = devices(self.definition, "inputs", "pinmame.input.dip")[0]
        self.assertEqual(("used", "validated"), (jumper["availability"], jumper["provenance"]["status"]))
        self.assertIn("Leave the bit at 0", jumper["physical"]["notes"])
        self.assertEqual(("relay", "gi", "motor", "virtual"), tuple(self.coils[n]["kind"] for n in (10, 11, 16, 23)))

    def test_contacts_rest_open_and_optos_are_named_from_their_parts(self):
        self.assertIs(True, self.switches[-6]["normally_closed"])
        for n in (-7, 82, 84, *(n for n in range(1, 65) if self.switches[n]["availability"] == "used")):
            self.assertIs(False, self.switches[n]["normally_closed"], n)
        self.assertEqual({45, 46, 56}, {n for n, d in self.switches.items() if d.get("physical", {}).get("switch_type") == "opto"})
        for n in (45, 46, 56):
            self.assertIn("520-5102-00", self.switches[n]["physical"]["notes"])
            self.assertIn("closed switch while the beam is blocked (PDF 98)", self.switches[n]["physical"]["notes"])
        self.assertIn("COREPORT_BITTOG", self.switches[-6]["physical"]["notes"])

    def test_rom_service_names_cover_every_address(self):
        rom = {}
        for reading in self.readings:
            self.assertRegex(reading["pixel_sha256"], "^[0-9a-f]{64}$")
            if reading["run"] != "release-100-coil-test":
                rom.setdefault(reading["group"], {})[reading.get("address")] = reading
        self.assertEqual(set(range(1, 63)) | {82, 84}, set(rom["switch"]))
        self.assertEqual(set(range(1, 65)), set(rom["lamp"]))
        self.assertEqual({*range(1, 10), *range(11, 23), *range(25, 33)}, set(rom["solenoid"]))
        self.assertEqual(("NOT USED", "RIGHT OUTLANE", "BOAT LOCK #1 (BOTTOM)"), tuple(rom["switch"][n]["name"] for n in (48, 49, 45)))
        self.assertIn("PW X2 BP X1 INS X1", self.coils[28]["physical"]["notes"])
        self.assertIn("release 1.00 counts PW X3", self.coils[28]["physical"]["notes"])
        self.assertIn("gives 4R four arrow ends", self.coils[28]["physical"]["notes"])
        self.assertEqual({14: ("VIO-YEL", "BRN-BLU"), 22: ("VIO-YEL", "BLU-BLK")},
                         {n: (rom["solenoid"][n]["power_wire"], rom["solenoid"][n]["control_wire"]) for n in (14, 22)})

    def test_wiring_follows_the_tables_except_where_the_diagrams_contradict_them(self):
        def wiring(n):
            return tuple(self.coils[n]["wiring"][k] for k in WIRING)
        self.assertEqual(("Q46", "CPU", "VIO-BRN", "PPB J 2-10", "BRN", "PPB J 6-1, 2"), wiring(1))
        self.assertEqual(("Q42", "CPU", "VIO-GRN", "PPB J 2-6", "BRN", "PPB J 6-1, 2"), wiring(5))
        self.assertEqual(("Q41", "CPU", "VIO-BLU", "PPB J 2-5", "BRN", "PPB J 6-1, 2"), wiring(6))
        self.assertEqual("CPU CN 12-2", self.coils[10]["wiring"]["control_connection"])
        self.assertEqual("CPU CN 12-5", self.coils[12]["wiring"]["control_connection"])
        self.assertEqual("PPB J 7-3", self.coils[22]["wiring"]["power_connection"])
        self.assertEqual(("Q46", "CPU", "BLK-BRN", "PPB J 9-5", "ORN", "PPB J 6-4, 5"), wiring(25))
        # The keyed PPB headers of the harness diagrams: J2 carries 3L to the 50v helper on 8, J9 starts at 5.
        self.assertEqual({1: 10, 2: 9, 4: 7, 5: 6, 6: 5, 7: 3, 8: 2}, {n: int(self.coils[n]["wiring"]["control_connection"].removeprefix("PPB J 2-")) for n in (1, 2, 4, 5, 6, 7, 8)})
        self.assertEqual([f"PPB J 9-{pin}" for pin in range(5, 13)], [self.coils[n]["wiring"]["control_connection"] for n in range(25, 33)])
        self.assertIn("prints J2-8 and PDF 40 J2-7", self.coils[7]["physical"]["notes"])
        self.assertEqual({17: "SP4", 18: "SP2", 19: "SP1", 20: "SP3", 21: "SP5", 22: "SP6"},
                         {n: next(a["value"] for a in self.coils[n]["aliases"] if a["value"].startswith("SP")) for n in range(17, 23)})
        for n, pin in zip(range(37, 45), (9, 8, 7, 5, 4, 3, 2, 1)):
            self.assertIn(f"PB{n - 37} of PIA 11B to CN3 pin {pin}", self.coils[n]["physical"]["notes"])
        for n, wire in ((63, "CN7-4"), (64, "CN7-2")):
            self.assertIn(wire, self.lamps[n]["physical"]["notes"])
        for n in (5, 6, 7, 10, 22):
            self.assertIn("this record follows" if n in (7, 10, 22) else "follows them", self.coils[n]["physical"]["notes"])
        for n in (17, 18, 19):
            self.assertEqual(("23-700", 1), (self.coils[n]["physical"]["part_number"], self.coils[n]["physical"]["quantity"]))
            self.assertIn("23-800", self.coils[n]["physical"]["notes"])
        for n in (25, 26, 27):
            self.assertEqual("Bulb #555, 165-5002-00", self.lamps[n]["physical"]["part_number"])
        for n in (1, 3, 8):
            self.assertIn("CN8-9", self.switches[n]["physical"]["notes"])
            self.assertEqual("GRN-BRN", self.switches[n]["wiring"]["drive_wire"])
        # Both namespaces of the earlier record still resolve to the same output.
        for n in (*range(1, 10), *range(11, 23), *range(25, 33), 34, 46, 48):
            values = {a["namespace"]: a["value"] for a in self.coils[n]["aliases"] if a["namespace"] in ("pinmame.solenoid", "pinmame.coil")}
            self.assertEqual({"pinmame.solenoid": str(n), "pinmame.coil": str(n)}, values)
        controls = [d["wiring"]["control_connection"] for n, d in self.coils.items() if d.get("wiring", {}).get("control_connection")]
        self.assertEqual(len(controls), len(set(controls)))
        self.assertEqual(("Q53", "GRN-ORN", "WHT-ORN"), tuple(self.switches[19]["wiring"][k] for k in ("driver_transistor", "drive_wire", "return_wire")))
        self.assertEqual(("Q79", "RED-GRY", "CN6-9"), tuple(self.lamps[64]["wiring"][k] for k in ("return_component", "return_wire", "return_connection")))

    def test_flashers_and_paired_inserts_keep_their_quantities(self):
        for n in range(25, 33):
            self.assertEqual(("flasher", 4), (self.coils[n]["kind"], self.coils[n]["physical"]["quantity"]))
            self.assertEqual("Bulb #89; Bulb #906" if n in (30, 32) else "Bulb #89", self.coils[n]["physical"]["part_number"])
        # Playfield sockets only; the rest of each branch is in the backbox insert.
        self.assertEqual([4, 4, 3, 3, 2, 2, 1, 2], [len(placements(self.coils[n])) for n in range(25, 33)])
        self.assertEqual({37, 46, 55}, {n for n, d in self.lamps.items() if d["physical"].get("quantity") == 2})
        for n in range(1, 63):
            self.assertEqual(self.lamps[n]["physical"].get("quantity", 0), len(placements(self.lamps[n])), n)

    def test_cabinet_buttons_drive_the_copy_and_synthetic_pairs(self):
        copies = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "direct"}
        self.assertEqual({(self.switches[82]["id"], self.switches[64]["id"]), (self.switches[84]["id"], self.switches[63]["id"])}, copies)
        self.assertIn("both the lower and the upper right flipper", self.switches[64]["physical"]["notes"])
        # The physical contacts are grounded inputs of the flipper board, not matrix switches.
        for n, part, wires in ((82, "180-5048-00", ("BLU/VIO", "GRY/VIO")), (84, "180-5122-01", ("BLU/GRY",))):
            self.assertEqual(part, self.switches[n]["physical"]["part_number"])
            for text in (*wires, "not in the switch matrix"):
                self.assertIn(text, self.switches[n]["physical"]["notes"])
        for n in (45, 46, 47, 48):
            self.assertEqual(("virtual", "used"), (self.coils[n]["kind"], self.coils[n]["availability"]))
        pulses = {(r["source"], r["destination"]) for r in self.definition["relationships"] if r["kind"] == "pulse"}
        self.assertEqual({(self.switches[s]["id"], self.coils[o]["id"]) for s, o in ((41, 17), (42, 18), (43, 19), (59, 20), (51, 21))}, pulses)
        gated = {r["destination"] for r in self.definition["relationships"] if r["kind"] == "relay_gated"}
        self.assertEqual({self.coils[n]["id"] for n in range(25, 33)}, gated)

    def test_mechanisms_own_the_right_devices(self):
        mech = {m["id"]: m for m in self.definition["mechanisms"]}
        for name, coils, switches in (("trough", [1, 2], [11, 12, 13, 14, 15]), ("skill-launch", [3], [16, 52, 53, 54, 55]),
                                      ("paddle-wheel", [16, 15, 12], [60, 61, 56, 45, 46]), ("ramp-diverter", [9], [44, 32]),
                                      ("upper-bank", [4, 5], [25, 26, 27, 28, 29, 30]), ("center-bank", [6], [22, 23, 24]),
                                      ("lower-bank", [13], [17, 18, 19, 20, 21]), ("right-bank", [7], [33, 34, 35, 36]),
                                      ("vuk", [14], [31]), ("laser-kick", [22], [57])):
            item = mech[f"mech.{name}"]
            self.assertEqual(([self.coils[n]["id"] for n in coils], [self.switches[n]["id"] for n in switches]), (item["actuators"], item["sensors"]), name)
        self.assertIn("center three", mech["mech.upper-bank"]["behavior"])
        # The deflector is up at rest and feeds the wheel; the coil lowers it.
        self.assertIn("stands up in the orbit at rest and turns a ball into the wheel; output 15 pulls it down", mech["mech.paddle-wheel"]["behavior"])
        self.assertIn("500-5886-01 (PDF 67)", self.coils[15]["physical"]["notes"])

    def test_runtime_claims_in_the_notes_match_the_runs(self):
        seen = {name: set(run["solenoid_addresses_seen"]) for name, run in self.runs.items()}
        # In the first set of runs 7, 9 and 13 fired only in the service tests and the ball search.
        for n in (7, 9, 13):
            self.assertIn(n, seen["ball-search"])
            for name in ("gameplay", "multiball", "drop-banks"):
                self.assertNotIn(n, seen[name], name)
        self.assertIn(6, seen["drop-banks"])
        self.assertTrue({1, 2, 3, 12, 16} <= seen["multiball"])
        for run in seen.values():
            self.assertFalse(set(range(37, 45)) & run)
        # The service sentence of each of these notes names exactly the service runs that drove the output.
        phrases = {"coil-test-a": "the coil test", "coil-test-b": "the coil test", "cycling": "the cycling test",
                   "ball-search": "the ball search", "release-100-coil-test": "release 1.00's coil test"}
        for n in (7, 9, 13):
            claims = [part for part in re.split(r"(?<=\.) (?=[A-Z])", self.coils[n]["physical"]["notes"])
                      if part.startswith("Of the service runs")]
            self.assertEqual(1, len(claims), claims)
            named = re.fullmatch(r"Of the service runs (.+) fired it\.", claims[0]).group(1)
            self.assertEqual({phrases[name] for name, run in seen.items() if n in run}, set(re.split(r", | and ", named)), n)
        mutated = copy.deepcopy(load_json(curator.RUNTIME_PATH))
        mutated["runtime"]["observations"]["runs"]["gameplay"]["solenoid_addresses_seen"].append(9)
        with patch.object(curator, "load_json", return_value=mutated), self.assertRaisesRegex(ValueError, "output 9 fired outside"):
            curator.only_fired_in(9)
        self.assertNotIn(22, seen["laser-kick"])
        self.assertIn(22, seen["gameplay"])
        self.assertIn("left 22 off for a closed 57", self.coils[22]["physical"]["notes"])
        self.assertIn("printer", seen)

    def test_drawing_callout_check_decides_every_placement_status(self):
        seed = curator.CALLOUT_DATA
        decisions = curator.drawing_callouts.evaluate(seed, curator.drawing_callouts.placements_of(self.definition))
        checked = measured = 0
        for device in self.definition["inputs"] + self.definition["outputs"]:
            for placement in placements(device):
                self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1)
                decision, status = decisions["placements"].get(placement["id"]), placement["provenance"]["status"]
                refs = placement["provenance"]["source_refs"]
                if placement["id"] in seed["measurements"]:
                    measured += 1
                    self.assertIsNone(decision)
                    self.assertEqual("observed", status)
                    self.assertEqual({curator.MANUAL, curator.CALLOUTS}, set(refs))
                    self.assertEqual(curator.drawing_callouts.measured(seed, placement["id"]), (placement["x"], placement["y"]))
                elif decision is None:
                    self.assertEqual("observed", status, placement["id"])
                    self.assertTrue(placement["id"] in seed["excluded_checks"], placement["id"])
                else:
                    checked += 1
                    self.assertEqual("validated" if decision["agrees"] else "observed", status, placement["id"])
                    self.assertEqual(decision["agrees"], curator.CALLOUTS in refs)
        self.assertEqual((len(seed["checks"]), len(seed["measurements"])), (checked, measured))
        check = self.report["drawing_callout_check"]
        self.assertEqual(curator.callout_check(self.definition), check)
        self.assertEqual((128, 122, 11), (check["checked"], check["validated"], measured))
        for page in check["pages"].values():
            self.assertLess(page["control_loo_max"], 0.02)
        self.assertIn(f"{check['validated']} of the {check['checked']} placements", curator.KNOWLEDGE_PATH.read_text(encoding="utf-8"))

    def test_drawing_measurements_have_a_second_reading(self):
        def cross(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

        def hull(points):
            def half(ordered):
                chain = []
                for point in ordered:
                    while len(chain) > 1 and cross(chain[-2], chain[-1], point) <= 0:
                        chain.pop()
                    chain.append(point)
                return chain[:-1]
            points = sorted(points)
            return half(points) + half(points[::-1])
        seed = curator.CALLOUT_DATA
        for page in seed["pages"].values():
            # Every control is a modelled part; none is a corner of the frame.
            self.assertTrue(all(c["object"] != "table bounds" for c in page["controls"]))
            ys = [c["xy"][1] for c in page["controls"]]
            self.assertGreater(max(ys) - min(ys), 0.8)
        single = set()
        for name, item in seed["measurements"].items():
            corners = hull([tuple(c["pixel"]) for c in seed["pages"][item["page"]]["controls"]])
            inside = all(cross(a, b, item["pixel"]) >= 0 for a, b in zip(corners, corners[1:] + corners[:1]))
            self.assertEqual(inside, item["inside_control_hull"], name)
            second = item.get("second_reading")
            if second is None:
                single.add(name)
                continue
            if "page" in second:
                self.assertNotEqual(item["page"], second["page"])
                controls = [(tuple(c["pixel"]), tuple(c["xy"])) for c in seed["pages"][second["page"]]["controls"]]
                again = curator.drawing_callouts.apply(curator.drawing_callouts.fit(controls), second["pixel"])
                self.assertEqual(second["normalized"], [round(v, 3) for v in again], name)
            self.assertLess(curator.drawing_callouts.distance(item["normalized"], second["normalized"]), 0.015, name)
        self.assertEqual({"coil.trough-lockout.effect.1"}, single)

    def test_misprinted_callouts_validate_nothing(self):
        for device in (self.switches[49], self.coils[6], self.coils[22], self.coils[9]):
            self.assertEqual("observed", device["spatial"]["status"])
        self.assertIn("balloon 48", self.switches[49]["physical"]["notes"])
        # The Front lock position is the first ball out, nearer the backglass than the Back one.
        front, back = placements(self.switches[45])[0], placements(self.switches[46])[0]
        self.assertLess(front["y"], back["y"])
        self.assertEqual(33, len(placements(self.coils[11])))
        # The two spotlights are G.I. lamps; the fourth 4R arrow of the drawing ends on the inner one.
        spots = [(p["x"], p["y"]) for p in placements(self.coils[11])[31:]]
        self.assertEqual([(0.031162, 0.035118), (0.093643, 0.035701)], spots)
        self.assertTrue(all(p["provenance"]["status"] == "observed" for p in placements(self.coils[11])))
        self.assertEqual(["observed", "observed", "validated"], [p["provenance"]["status"] for p in placements(self.coils[28])])
        seed = curator.CALLOUT_DATA
        page = seed["pages"]["pdf-38"]
        fit = curator.drawing_callouts.fit([(tuple(c["pixel"]), tuple(c["xy"])) for c in page["controls"]])
        arrows = [curator.drawing_callouts.apply(fit, r["pixel"]) for r in page["reads"] if r["label"] == "4R" and r["region"] == "playfield"]
        self.assertEqual(4, len(arrows))
        self.assertLess(min(curator.drawing_callouts.distance(a, spots[1]) for a in arrows), 0.01)
        sockets = {p.get("light", p["object"]): p["type"] for p in self.report["placements"]["solenoid.11"]}
        self.assertTrue({"gi030", "gi031", "gi032"} <= set(sockets))
        self.assertFalse({"gi002", "gi006", "gi024"} & set(sockets))
        self.assertEqual(14, sum(value == "Primitive" for value in sockets.values()))
        # The balloons of the switch drawing hide the trough switches, so they carry no position.
        for n in range(11, 15):
            self.assertNotIn("spatial", self.switches[n])
        self.assertEqual({self.switches[n]["id"] for n in range(11, 15)}, set(self.report["omitted_spatial_key_devices"]))
        self.assertEqual(self.report["placement_count"], len(self.report["measured_placements"]) + sum(map(len, self.report["placements"].values())))
        for n in (8, 10):
            self.assertEqual("cabinet_or_service", self.coils[n]["spatial"]["reason"])

    def test_legacy_numeric_aliases_survive(self):
        def legacy(device, kind):
            return [a["value"] for a in device["aliases"] if a["namespace"] == f"vpe-legacy.{kind}"]
        self.assertEqual(["1", "01", "001"], legacy(self.switches[1], "switch"))
        self.assertEqual(["11", "011"], legacy(self.switches[11], "switch"))
        self.assertEqual(["34", "034"], legacy(self.coils[34], "coil"))
        self.assertEqual((["25", "025"], ["125"]), (legacy(self.coils[25], "coil"), legacy(self.coils[25], "lamp")))
        for n in range(25, 33):
            self.assertIn({"namespace": "pinmame.lamp", "value": str(n + 100)}, self.coils[n]["aliases"])
        self.assertEqual([], legacy(self.switches[48], "switch"))

    def test_precise_partial_dimensions_and_no_sibling_leak(self):
        text = curator.DEFINITION_PATH.read_text(encoding="utf-8") + curator.KNOWLEDGE_PATH.read_text(encoding="utf-8")
        for sibling in ("frankst", "Frankenstein", "batman", "Batman"):
            self.assertNotIn(sibling, text)
        self.assertEqual(("partial", ["spatial_placement"]),
                         (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
        self.assertEqual([], self.definition["conflicts"])
        self.assertEqual(4, self.coils[28]["physical"]["quantity"])
        self.assertNotIn("quantity", self.coils[11]["physical"])
        self.assertTrue({"rear-edge-hole", "gi-socket-survey", "spotlights"} <= {b["id"] for b in self.report["blockers"]})

    def test_play_run_facts_carry_the_bank_and_gate_rules(self):
        facts = curator.PLAY_FACTS
        self.assertEqual({"mav_100", "mav_400", "mav_401", "mav_402", "mav_404g"}, set(facts["coins"]))
        for coin in facts["coins"].values():
            self.assertFalse(set(range(37, 45)) & set(coin["changed_outputs"]))
        self.assertEqual({"mav_100", "mav_400", "mav_401", "mav_402", "mav_404g"}, {n for r in facts["cpu_roms"] for n in r["drivers"]})
        for rom in facts["cpu_roms"]:
            self.assertEqual((3, 4), (len(rom["port_access"]["2802"]["writes"]), len(rom["port_access"]["2800"]["reads"])))
        resets = facts["bank_resets"]
        self.assertGreater(resets["first_reset_pulse"]["13"] - resets["last_target_down"]["13"], 18)
        self.assertGreater(resets["first_reset_pulse"]["7"] - resets["last_target_down"]["7"], 10)
        self.assertLess(max(resets["first_reset_pulse_after_ball"].values()), resets["next_ball_lockout_1"])
        gate = facts["ramp_gate"]
        self.assertEqual((9, 2), (len(gate["entrances_before_multiball"]), len(gate["gate"])))
        for passage in gate["gate"]:
            self.assertLess(passage["on"] - passage["entrance_44"], 0.1)
            self.assertAlmostEqual(1.6, passage["off"] - passage["on"], delta=0.06)
        for reset in gate["bank_resets"].values():
            self.assertLess(reset["first_reset_pulse"] - reset["last_target_down"], 0.2)
        mech = {m["id"]: m for m in self.definition["mechanisms"]}
        for name in ("center", "lower", "right"):
            self.assertIn(curator.BANK_RULE, mech[f"mech.{name}-bank"]["behavior"])
        self.assertIn("while a lock lamp (28, 19 or 10) is lit", mech["mech.ramp-diverter"]["behavior"])
        self.assertEqual(curator.play_runs.excerpt(facts), curator.play_runs.EXCERPT.read_bytes().replace(b"\r\n", b"\n"))

    def test_curator_seed_and_all_generated_artifacts_are_deterministic(self):
        for path, payload in curator.artifacts():
            self.assertEqual(path.read_bytes().replace(b"\r\n", b"\n"), payload.replace(b"\r\n", b"\n"), path.name)
        self.assertEqual(canonical_bytes(self.definition), curator.SEED_PATH.read_bytes().replace(b"\r\n", b"\n"))

    def test_curator_guards_fail_on_missing_rows_and_promotion(self):
        original = curator.table

        def drop_one(filename, header):
            result = original(filename, header)
            return result[:-1] if filename == "lamps.md" and header.startswith("| Number | Column") else result

        with patch.object(curator, "table", drop_one):
            with self.assertRaisesRegex(ValueError, "incomplete"):
                curator.build()
        with self.assertRaisesRegex(ValueError, "expected one table"):
            curator.table("lamps.md", "| Number | Missing |")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / f"machines/author-ready/data-east/{curator.SLUG}.json"
            target.parent.mkdir(parents=True)
            target.write_text("{}", encoding="utf-8")
            with patch.object(sys, "argv", ["curate", "--check", "--repository-root", directory]), patch.dict(os.environ, {}, clear=False):
                for name in ("PINMAME_MANUALS_ROOT", "PINMAME_VPX_SOURCES_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"):
                    os.environ.pop(name, None)
                with self.assertRaisesRegex(ValueError, "author-ready"):
                    curator.main()


class MaverickRetainedEvidenceTests(unittest.TestCase):
    def root(self, name):
        if not os.environ.get(name):
            self.skipTest(f"{name} is not declared")
        return Path(os.environ[name])

    def test_recompute_exact_table_geometry_and_extraction(self):
        from build_maverick_places import build
        self.assertEqual(load_json(curator.PLACES_PATH), build(self.root("PINMAME_VPX_SOURCES_ROOT")))

    def test_retained_script_bindings_match_the_curated_routes(self):
        script = (self.root("PINMAME_VPX_SOURCES_ROOT") / "data-east/maverick-1994/extracted-vpxtool/script.vbs").read_text(encoding="latin-1")
        callbacks = {n: value for n, value in re.findall(r'(?im)^SolCallback\((\w+)\)\s*=\s*"([^"]+)"', script)}
        self.assertEqual({"1": "SolLockout", "3": "SolSkillshot", "4": "SolLUBankAuto", "5": "SolLUBank", "6": "SolCDTBank", "7": "SolRDTBank",
                          "9": "SolRdiv", "11": "GIRelay", "12": "LockRelease", "13": "SolLDTLwrBank", "14": "VukTopPop",
                          "15": "SolBallDeflector", "16": "SolWheel", "22": "SolKickBack", "sURFlipper": "SolURFlipper"},
                         {n: callbacks[n] for n in ("1", "3", "4", "5", "6", "7", "9", "11", "12", "13", "14", "15", "16", "22", "sURFlipper")})
        self.assertFalse({"10", "17", "18", "19", "20", "21"} & set(callbacks))

    def test_recompute_runtime_observations(self):
        from build_maverick_runtime import build
        self.assertEqual(load_json(curator.RUNTIME_PATH), build(self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")))

    def test_runtime_builder_refuses_changed_runs_and_claims(self):
        import build_maverick_runtime as builder
        review = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT")
        original_digest, original_read = builder.digest, builder.read_json
        with patch.object(builder, "digest", side_effect=lambda p: "f" * 64 if p.parent.name == "lamp-test" and p.name == "run.json" else original_digest(p)):
            with self.assertRaisesRegex(ValueError, "raw run changed"):
                builder.build(review)

        def mutated(change):
            def read(path):
                data = original_read(path)
                if Path(path).name == "run.json":
                    data = copy.deepcopy(data)
                    change(Path(path).parent.name, data)
                return data
            return read

        def frame(name, run):
            if name == "lamp-test":
                next(s for s in run["snapshots"] if s["label"] == "lamp-step-40")["displays"][0]["pixel_sha256"] = "f" * 64

        def lamp(name, run):
            if name == "lamp-test":
                next(s for s in run["snapshots"] if s["label"] == "lamp-step-40")["active_lamps"] = [41]

        def printer(name, run):
            if name == "printer":
                run["events"].append({"event": "solenoid", "number": 40, "state": 1})

        def search(name, run):
            if name == "ball-search":
                run["events"] = [e for e in run["events"] if not (e["event"] == "solenoid" and e["number"] == 9)]

        def edit_step(run_name, label, change):
            def apply(name, run):
                if name == run_name:
                    change(next(s for s in run["steps"] if s["label"] == label))
            return apply

        def fire(number, states):
            def change(item):
                solenoids = item["transitions"]["solenoids"]
                solenoids[:] = [t for t in solenoids if t["number"] != number] + ([{"number": number, "states": states}] if states else [])
            return change

        def swap(name, run):
            if name == "multiball":
                run["steps"][20], run["steps"][21] = run["steps"][21], run["steps"][20]

        def late(name, run):
            if name == "drop-banks":
                for event in run["events"]:
                    if event["event"] == "solenoid" and event["number"] == 6 and event["state"]:
                        event["time_s"] += 5

        claims = (
            (swap, "steps differ from the scenario"),
            (edit_step("drop-banks", "drop-23", lambda item: item.update(switch=25)), "steps differ from the scenario"),
            (edit_step("drop-banks", "drop-24", lambda item: item.update(observed_state=0)), "drop-24 did not hold"),
            (edit_step("multiball", "back-lock-closed", lambda item: item.update(observed_state=0)), "back-lock-closed did not hold"),
            (edit_step("drop-banks", "drop-22", fire(6, [1, 0])), "output 6 no longer waits"),
            (edit_step("multiball", "front-lock-closed", fire(12, [1, 0])), "output 12 no longer waits"),
            (edit_step("gameplay", "left-orbit", fire(15, None)), "deflector is no longer held"),
            (edit_step("gameplay", "left-orbit", lambda item: item.update(active_state=0)), "left-orbit did not hold"),
            (edit_step("multiball", "ball-3-wheel-entrance", lambda item: item.update(observed_while_held=0)), "ball-3-wheel-entrance did not hold"),
            (edit_step("drop-banks", "center-bank-reset", fire(6, None)), "matched an output it did not record"),
            (late, "about three seconds"),
            (edit_step("gameplay", "left-orbit", lambda item: item.pop("observed_while_held")), "left-orbit did not hold"),
            (edit_step("drop-banks", "center-bank-reset", lambda item: item.update(channel="lamp")), "steps differ from the scenario"),
        )
        # Raw-run digests are pinned, so bypass that guard to reach each claim check.
        with patch.object(builder, "digest", side_effect=lambda p: load_json(builder.SEED)["runs"][p.parent.name]["sha256"] if p.name == "run.json" else original_digest(p)):
            for change, message in ((frame, "frame changed"), (lamp, "lamp reading"), (printer, "printer data line"), (search, "ball search order"), *claims):
                with self.subTest(message), patch.object(builder, "read_json", mutated(change)):
                    with self.assertRaisesRegex(ValueError, message):
                        builder.build(review)

    def test_play_run_builder_refuses_changed_runs(self):
        review, play = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"), curator.play_runs
        self.assertEqual({k: v for k, v in curator.PLAY_FACTS.items() if k != "cpu_roms"}, play.build(review))
        base = review / KEY / play.DIRECTORY
        coins, resets, gate = (load_json(base / name / "run.json") for name in ("mav-402-coins", play.RESETS, play.GATE))

        def without(run, number, kind="solenoid"):
            return {**run, "events": [e for e in run["events"] if not (e["event"] == kind and e["number"] == number)]}

        printer = {**coins, "events": [*coins["events"], {"event": "solenoid", "number": 37, "state": 1, "time_s": 9.0}]}
        for check, run, message in ((play.coin_facts, printer, "printer line moved"),
                                    (play.coin_facts, {**coins, "steps": coins["steps"][:4]}, "three chutes"),
                                    (play.reset_facts, without(resets, 7), "bank resets in play"),
                                    (play.reset_facts, without(resets, 21, "switch"), "bank resets in play"),
                                    (play.gate_facts, without(gate, 9), "ramp gate no longer opens"),
                                    (play.gate_facts, without(gate, 28, "lamp"), "lock lamp 28")):
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                check(run)
        with patch.object(play, "MANIFEST_SHA", "f" * 64), self.assertRaisesRegex(ValueError, "manifest changed"):
            play.build(review)
        with patch.object(curator, "PHOTOS_SHA", "f" * 64), self.assertRaisesRegex(ValueError, "photographs changed"):
            curator.verify_external()

    def test_manual_pin_fails_when_the_declared_root_is_wrong(self):
        self.root("PINMAME_MANUALS_ROOT")
        curator.verify_external()
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"PINMAME_MANUALS_ROOT": directory}):
            with self.assertRaisesRegex(ValueError, "manual missing or changed"):
                curator.verify_external()

    def test_pinned_driver_block_matches_the_record(self):
        from pinmame_game_defs.workspace import resolve_working_root
        working = resolve_working_root(ROOT)
        source = working / "source-checkouts/pinmame-46e1a01a/src/wpc/degames.c" if working else None
        if source is None or not source.is_file():
            self.skipTest("pinned PinMAME source is unavailable")
        text = source.read_text(encoding="utf-8")
        self.assertRegex(text, r"INITGAMES11\(mav,\s*GEN_DEDMD64, de_192x64DMD, FLIP6364, SNDBRD_DE2S, SNDBRD_DEDMD64, S11_PRINTERLINE\)")
        declared = re.findall(r'CORE_(GAME|CLONE)DEF(?:NV)?\(mav,\s*(\w+)(?:,\s*(\w+))?,\s*"([^"]+)",\s*(\d+),\s*"([^"]+)"', text)
        self.assertEqual({(d["id"].removeprefix("mav_"), d.get("clone_of", "").removeprefix("mav_"), d["description"], d["year"], d["manufacturer"])
                          for d in load_json(curator.DEFINITION_PATH)["drivers"]},
                         {(clone, parent, title, year, maker) for _, clone, parent, title, year, maker in declared})

    def test_drawing_renders_and_reads_are_retained(self):
        reviews, manuals = self.root("PINMAME_REVIEW_ARTIFACTS_ROOT"), self.root("PINMAME_MANUALS_ROOT")
        self.assertGreater(curator.drawing_callouts.verify_retained(curator.CALLOUT_DATA, ROOT, manuals, reviews), 3)
        tampered = copy.deepcopy(curator.CALLOUT_DATA)
        tampered["pages"]["pdf-37"]["image"]["sha256"] = "f" * 64
        with self.assertRaisesRegex(ValueError, "render missing or changed"):
            curator.drawing_callouts.verify_retained(tampered, ROOT, manuals, reviews)


if __name__ == "__main__":
    unittest.main()

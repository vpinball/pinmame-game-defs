"""Game-specific regression and retained-evidence gates for Guns N' Roses."""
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

from jsonschema import Draft202012Validator
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import curate_guns_n_roses as curator
import guns_n_roses_printer as printer
import guns_n_roses_spatial as spatial
from guns_n_roses_harness import MASKS, match_header


class GunsNRosesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.machine = load_json(ROOT / "machines/partial/data-east/guns-n-roses-1994.json")
        cls.switches = {d["binding"]["device"]:d for d in cls.machine["inputs"]
                        if d["binding"]["group"] == "pinmame.input.switch"}
        cls.solenoids = {d["binding"]["device"]:d for d in cls.machine["outputs"]
                         if d["binding"]["group"] == "pinmame.output.solenoid"}
        cls.lamps = {d["binding"]["device"]:d for d in cls.machine["outputs"]
                     if d["binding"]["group"] == "pinmame.output.lamp"}

    def test_identity_variants_display_and_partial_gate(self):
        self.assertEqual("data-east.guns-n-roses.1994", self.machine["machine"]["id"])
        self.assertEqual(1100,self.machine["machine"]["ipdb_id"])
        self.assertEqual({"gnr_300","gnr_300f","gnr_300d"},{d["id"] for d in self.machine["drivers"]})
        self.assertTrue(all(d["physical_compatibility"] == "identical" for d in self.machine["drivers"]))
        self.assertEqual((128,32,0),tuple(self.machine["displays"][0][k] for k in ["width","height","controller_index"]))
        self.assertEqual("partial",self.machine["coverage"]["status"])
        self.assertEqual(["spatial_placement"],self.machine["coverage"]["missing"])
        self.assertEqual([],self.machine["conflicts"])
        self.assertFalse((ROOT/"machines/author-ready/data-east/guns-n-roses-1994.json").exists())
        self.assertEqual([],validate_machine(self.machine,ROOT))

    def test_complete_outer_namespaces_and_precise_dispositions(self):
        self.assertEqual(set(range(1,65))|{-7,-6}|set(range(81,89)),set(self.switches))
        self.assertEqual(set(range(1,65)),set(self.solenoids))
        self.assertEqual(set(range(1,65)),set(self.lamps))
        self.assertEqual([0],[d["binding"]["device"] for d in self.machine["inputs"]
                              if d["binding"]["group"] == "pinmame.input.dip"])
        self.assertEqual({31,32,41,42,43,44,45,46,47,61},
                         {n for n in range(1,65) if self.switches[n]["availability"] == "unused"})
        self.assertEqual({82,84},{n for n in range(81,89) if self.switches[n]["availability"] == "used"})
        self.assertTrue(all(d["availability"] == "used" for d in self.lamps.values()))
        self.assertEqual("unused",self.solenoids[49]["availability"])
        self.assertEqual("Extra-Ball Button",self.lamps[63]["label"])
        self.assertEqual("Credit",self.lamps[64]["label"])

    def test_flipper_aliases_do_not_invent_hardware(self):
        self.assertEqual(("virtual","unused"),(self.solenoids[36]["kind"],self.solenoids[36]["availability"]))
        self.assertEqual("device.upper-left-flipper",self.solenoids[36]["id"])
        for n in [45,46,47,48]:
            self.assertEqual("virtual",self.solenoids[n]["kind"])
            self.assertEqual("used",self.solenoids[n]["availability"])
            self.assertNotIn("quantity",self.solenoids[n].get("physical",{}))
        for n in [63,64]:
            self.assertIn("direct writes",self.switches[n]["physical"]["notes"])
        upper = next(m for m in self.machine["mechanisms"] if m["id"] == "mechanism.upper-left-flipper")
        self.assertEqual([],upper["actuators"])
        self.assertIn("staged",upper["behavior"])
        # Two machines' coil labels and the assembly page agree against the chart's 25-1100.
        self.assertIn("23-1100",upper["behavior"])
        self.assertIn("misprint",upper["behavior"])

    def test_factory_wiring_typo_resolution_and_magnet_permutation(self):
        self.assertEqual("PPB J2-7",self.solenoids[7]["wiring"]["control_connection"])
        self.assertEqual("CPU CN12-2",self.solenoids[10]["wiring"]["control_connection"])
        self.assertEqual("25-1240",self.solenoids[5]["physical"]["part_number"])
        self.assertEqual("500-5839-00",self.solenoids[5]["physical"]["assembly_part_number"])
        self.assertEqual("CN8-5",self.switches[37]["wiring"]["drive_connection"])
        self.assertEqual("CN10-5",self.switches[37]["wiring"]["return_connection"])
        self.assertEqual("CN6-9",self.lamps[64]["wiring"]["return_connection"])
        for n,pin,transistor in [(51,"J2-4","Q2"),(52,"J2-3","Q1"),(53,"J2-7","Q3")]:
            self.assertEqual("magnet",self.solenoids[n]["kind"])
            self.assertEqual(pin,self.solenoids[n]["wiring"]["control_connection"])
            self.assertEqual(transistor,self.solenoids[n]["wiring"]["driver_transistor"])
        self.assertTrue(all(self.solenoids[n]["kind"] == "virtual" for n in [37,38,39]))

    def test_flasher_regions_match_factory_rows_and_32_bulb_split(self):
        # PDF 41 distinguishes Backpanel from Insert; PDF 40 locates the
        # back-panel pair at the rear playfield corners, outside the backbox.
        factory_rows = {row[0]: row[1] for row in curator.COIL_CHART}
        region_patterns = {
            "playfield": r"X(\d+) P/F",
            "backbox insert": r"Insert X(\d+)",
            "rear playfield back-panel": r"X(\d+) Backpanel",
        }
        totals = dict.fromkeys(region_patterns, 0)
        for address in range(25, 33):
            with self.subTest(bank=f"{address-24}R"):
                flasher = self.solenoids[address]
                physical = flasher["physical"]
                literal = factory_rows[f"{address-24}R"]
                expected = {region: int(match[1]) for region, pattern in region_patterns.items()
                            if (match := re.search(pattern, literal))}
                described = {region: int(count) for count, region in re.findall(
                    r"(\d+) (playfield|backbox insert|rear playfield back-panel) bulbs",
                    physical["notes"])}
                self.assertEqual(expected, described)
                self.assertEqual(4, physical["quantity"])
                self.assertEqual(physical["quantity"], sum(described.values()))
                placements = flasher["spatial"]["placements"]
                self.assertEqual(expected.get("playfield", 0) + expected.get("rear playfield back-panel", 0), len(placements))
                self.assertEqual({"emitter"}, {p["role"] for p in placements})
                for region, count in described.items():
                    totals[region] += count
                self.assertEqual(
                    "playfield and rear playfield back panel" if address == 25
                    else "playfield and backbox insert", physical["location"])
        self.assertNotIn("backbox", self.solenoids[25]["physical"]["location"])
        self.assertIn("rear playfield corners", self.solenoids[25]["physical"]["notes"])
        self.assertEqual({"playfield": 14, "backbox insert": 16,
                          "rear playfield back-panel": 2}, totals)
        self.assertEqual(32, sum(totals.values()))

    def test_six_initial_balls_and_real_seventh_sensor(self):
        self.assertEqual(set(range(9,15)),{n for n,d in self.switches.items() if d.get("initial_active")})
        self.assertEqual("switch",self.switches[15]["kind"])
        self.assertEqual("180-5118-00",self.switches[15]["physical"]["part_number"])
        self.assertIn("Real seventh",self.switches[15]["physical"]["notes"])
        self.assertEqual("Right Slingshot",self.switches[28]["label"])
        self.assertEqual("Left Slingshot",self.switches[29]["label"])

    def test_geometry_is_per_object_not_bloom_or_primitive_origin(self):
        for obj in curator.GEOMETRY["objects"].values():
            self.assertNotIn(obj["type"],{"Primitive","Flasher"})
            self.assertEqual([round(obj["raw_xy"][0]/1000,6),
                              round(obj["raw_xy"][1]/1902,6)],obj["xy"])
        self.assertEqual(2,self.lamps[55]["physical"]["quantity"])
        self.assertEqual(2,len(self.places(self.lamps[55])))
        self.assertTrue(all("spatial" not in self.switches[n] for n in range(9,16)))
        for n in (28,29,30):
            self.assertEqual((2,2),(self.switches[n]["physical"]["quantity"],len(self.places(self.switches[n]))))
        self.assertTrue(all(self.solenoids[n]["physical"]["quantity"] == 4 for n in range(25,33)))
        self.assertEqual("pinmame-spatial-blockers",
                         load_json(ROOT/"reports/spatial/data-east/guns-n-roses-1994.json")["format"])
        audit=load_json(ROOT/"reports/spatial/data-east/guns-n-roses-1994.json")
        self.assertEqual(3,len(audit["physical_flipper_anchors"]))
        upper=next(a for a in audit["physical_flipper_anchors"] if a["object"]=="LeftFlipper1")
        self.assertEqual((0.120201,0.419499),(upper["x"],upper["y"]))

    def places(self, device):
        return [(p["x"],p["y"]) for p in device["spatial"]["placements"]]

    def by_id(self):
        return {p["id"]:p for d in self.machine["inputs"]+self.machine["outputs"] for p in (d.get("spatial") or {}).get("placements",[])}

    def test_parts_without_a_settled_place_stay_open(self):
        open_ids={i for i,p in self.by_id().items() if p["provenance"]["status"]!="validated"}
        self.assertEqual({"switch.g-ramp-made.sensor-1","device.trough-eject.effect-1","device.flasher-1.emitter-2","device.flasher-1.emitter-3",
                          "device.flasher-3.emitter-2",*(f"device.gi-relay.emitter-{n}" for n in range(24,28))},open_ids)
        report=load_json(ROOT/"reports/spatial/data-east/guns-n-roses-1994.json")
        self.assertEqual(open_ids,{row["placement_id"] for row in report["unresolved"]})
        self.assertTrue(all("Resolution path:" in row["reason"] for row in report["unresolved"]))
        self.assertEqual({self.switches[n]["id"] for n in range(9,16)},
                         {d["id"] for d in self.machine["inputs"]+self.machine["outputs"]+self.machine["displays"] if "spatial" not in d})
        self.assertEqual(10,len(spatial.UNREAD_HOLES))

    def test_published_placements_keep_their_ids(self):
        ids=self.by_id()
        self.assertEqual(164,len(ids))
        for expected in ("switch.top-bumper.sensor-1","lamp.lamp-55.emitter-2","device.flasher-1.emitter-1","device.flasher-1.emitter-4","device.kickback.effect-1"):
            self.assertIn(expected,ids)
        # The corner bulbs keep the numbers that the drawing's candidates had.
        self.assertGreater(ids["device.flasher-1.emitter-1"]["y"],0)
        self.assertEqual((0,0),(ids["device.flasher-1.emitter-2"]["y"],ids["device.flasher-1.emitter-3"]["y"]))

    def test_illumination_is_switched_by_the_relay_as_a_whole(self):
        gi=self.solenoids[11]
        self.assertEqual([f"device.gi-relay.emitter-{n}" for n in range(1,28)],[p["id"] for p in gi["spatial"]["placements"]])
        self.assertEqual(27,len(set(self.places(gi))))
        self.assertIn("closed contacts",gi["physical"]["notes"])
        self.assertIn(curator.SCHEMATICS,gi["provenance"]["source_refs"])
        text=(ROOT/curator.EXCERPTS/"illumination.md").read_text(encoding="utf-8")
        for row in ("| 1 | BRN | 6 | WHT/BRN | backbox door | F4 |","| 2 | YEL | 7 | WHT/YEL | playfield and coin door | F3 |",
                    "| 3 | GRN | 8 | WHT/GRN | backbox door and speaker panel | F2 |","| 4 | VIO | 9 | WHT/VIO | playfield | F1 |"):
            self.assertIn(row,text)

    def test_parts_of_one_mechanism_share_their_place(self):
        for switch,coil in ((25,17),(26,18),(27,19),(37,4),(38,6),(39,5)):
            self.assertEqual(self.places(self.switches[switch]),self.places(self.solenoids[coil]))
        self.assertEqual(self.places(self.lamps[34]),self.places(self.solenoids[29]))
        self.assertEqual(self.places(self.lamps[39]),self.places(self.solenoids[30]))
        # Lamp 40 is the right cap over the G ramp and 55 the left one.
        self.assertGreater(self.places(self.lamps[40])[0][0],self.places(self.lamps[55])[1][0])

    def test_raised_parts_keep_the_limit_under_every_lens(self):
        raised=load_json(ROOT/"reports/spatial/data-east/guns-n-roses-1994.json")["raised"]
        self.assertEqual(0.025,raised["limit"])
        for name,row in raised["stability"].items():
            self.assertLessEqual(row["worst"],raised["limit"],name)
        self.assertNotIn("ramp-g-exit",raised["stability"])
        self.assertIn("ramp-g-exit",raised["beyond_the_controls"])

    def test_the_seeds_refuse_a_change(self):
        with patch.object(spatial,"CAMERAS_SHA","f"*64):
            with self.assertRaisesRegex(RuntimeError,"absent or changed"):spatial.camera_seed(ROOT)

    def test_drawing_callouts_decide_only_the_table_objects_no_photograph_settles(self):
        report=load_json(ROOT/"reports/spatial/data-east/guns-n-roses-1994.json")
        self.assertEqual(spatial.callout_check(self.machine,ROOT),report["drawing_callout_check"])
        ids=self.by_id()
        decided={i for i,p in ids.items() if p["provenance"]["status"]=="validated" and curator.CALLOUTS in p["provenance"]["source_refs"]}
        self.assertTrue({"switch.snake-funnel.sensor-1","device.ball-release-shooter-lane.effect-1","lamp.lamp-9.emitter-1","lamp.lamp-36.emitter-1",
                         "lamp.lamp-55.emitter-1","lamp.lamp-62.emitter-1"}<=decided)
        decisions=curator.drawing_callouts.evaluate(curator.CALLOUT_DATA,curator.drawing_callouts.placements_of(self.machine))["placements"]
        self.assertTrue(all(decisions[i]["agrees"] for i in decided if i in decisions))

    def test_printer_port_carries_the_magnets_and_never_moves_on_coins(self):
        record=load_json(printer.OUTPUT)
        self.assertEqual({"gnr_300","gnr_300d","gnr_300f"},{run["driver"] for run in record["runs"].values()})
        for run in record["runs"].values():
            self.assertEqual([],run["printer_lines_that_moved"])
            self.assertEqual(run["coins"]>0,run["game_started"])
            self.assertEqual(run["scenario_sha256"],hashlib.sha256((ROOT/run["scenario"]).read_bytes()).hexdigest())
        self.assertEqual({"gnr_300","gnr_300d","gnr_300f"},set(record["cpu_roms"]))
        for n in (37,38,39):
            self.assertEqual(("virtual","used"),(self.solenoids[n]["kind"],self.solenoids[n]["availability"]))
        for n in range(40,45):
            self.assertEqual(("virtual","unused"),(self.solenoids[n]["kind"],self.solenoids[n]["availability"]))
            self.assertIn(curator.COIN_RUNTIME,self.solenoids[n]["provenance"]["source_refs"])

    @unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") and os.environ.get("PINMAME_MANUALS_ROOT"),
                         "retained review artifacts and manuals not configured")
    def test_drawing_callout_renders_and_reads_are_retained(self):
        seed = curator.CALLOUT_DATA
        reviews, manuals = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]), Path(os.environ["PINMAME_MANUALS_ROOT"])
        self.assertGreater(curator.drawing_callouts.verify_retained(seed, ROOT, manuals, reviews), 3)
        tampered = copy.deepcopy(seed)
        tampered["pages"]["pdf-40"]["image"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "render missing or changed"):
            curator.drawing_callouts.verify_retained(tampered, ROOT, manuals, reviews)

    def test_legacy_identifiers_and_aliases_are_preserved(self):
        for group,devices in [("inputs",self.switches),("outputs",self.solenoids)]:
            for key,original in curator.GEOMETRY["legacy"][group].items():
                if group == "outputs":
                    namespace,n=key.rsplit(":",1)
                    current = (self.lamps if namespace == "pinmame.output.lamp" else devices)[int(n)]
                else:current=devices[int(key)]
                self.assertEqual(original["id"],current["id"])
                self.assertEqual(original["aliases"],current["aliases"])

    def test_canonical_seed_curator_and_complete_excerpts(self):
        for path,payload in curator.artifacts().items():
            self.assertEqual(payload,(ROOT/path).read_bytes().replace(b"\r\n",b"\n"),str(path))
        self.assertEqual(canonical_bytes(self.machine),
                         (ROOT/"tools/seeds/data-east/guns-n-roses-1994.json").read_bytes())
        for name in ["switch-chart.md","lamp-chart.md"]:
            text=(ROOT/curator.EXCERPTS/name).read_text(encoding="utf-8")
            self.assertEqual(64,sum(line.startswith("| ") and line[2:].split(" | ")[0].isdigit()
                                    for line in text.splitlines()))
        promoted=copy.deepcopy(self.machine);promoted["coverage"]={"status":"author_ready","missing":[],
                                                                 "dimensions":self.machine["coverage"]["dimensions"]}
        self.assertTrue(validate_machine(promoted,ROOT),"Dishonest promotion must fail")
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)/"machines/author-ready"/f"{curator.STEM}.json"
            target.parent.mkdir(parents=True)
            target.write_text("existing author-ready artifact",encoding="utf-8")
            with patch.object(sys,"argv",["curate_guns_n_roses.py","--regenerate","--repository-root",directory]):
                with self.assertRaisesRegex(ValueError,"author-ready"):curator.main()
            self.assertEqual("existing author-ready artifact",target.read_text(encoding="utf-8"))
            self.assertFalse((Path(directory)/"machines/partial").exists())

    def test_reusable_scenarios_and_header_fail_closed(self):
        schema=load_json(ROOT/"schemas/harness-scenario.schema.json")
        for name in ["gnr-300-magnet-laser.json","gnr-300-active-switches.json","data-east/gnr-300-coins.json","data-east/gnr-300d-coins.json",
                     "data-east/gnr-300f-coins.json","data-east/gnr-300-no-coin.json"]:
            Draft202012Validator(schema).validate(load_json(ROOT/"tools/harness-scenarios"/name))
        for title,mask in MASKS.items():
            frame=mask+bytes(4096-len(mask))
            self.assertEqual(title,match_header(frame,128,32))
            self.assertEqual("",match_header(bytes(4096),128,32))
            altered=bytearray(frame);altered[0]^=1
            self.assertEqual("",match_header(altered,128,32))
            self.assertEqual("",match_header(frame,128,64))


class GunsNRosesExternalTests(unittest.TestCase):
    def setUp(self):
        root=os.environ.get("PINMAME_WORKING_ROOT")
        if not root:self.skipTest("PINMAME_WORKING_ROOT not supplied; external verification intentionally skipped")
        self.working=Path(root)

    def test_complete_retained_extraction_manual_and_runtime(self):
        curator.verify_external(self.working)

    def test_printer_record_rebuilds_from_the_retained_runs(self):
        roms=Path(os.environ.get("PINMAME_ROMS_ROOT","L:/Visual Pinball/VPinMAME/roms"))
        if not all((roms/f"{game}.zip").is_file() for game in ("gnr_300","gnr_300d","gnr_300f")):
            self.skipTest("the CPU ROM archives are not available")
        record=printer.build(self.working/"review-artifacts"/curator.KEY/"session-20261225/runtime",roms)
        self.assertEqual(load_json(printer.OUTPUT),json.loads(json.dumps(record)))

    def test_runtime_wrong_game_output_mirror_and_emulator_fail_closed(self):
        raw=load_json(self.working/"review-artifacts"/curator.KEY/
                      "session-20260930/runtime/magnet-laser-v2-run.json")
        curator.verify_runtime(raw)
        wrong=copy.deepcopy(raw);wrong["game"]="gnr_300f"
        with self.assertRaisesRegex(ValueError,"Wrong game"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw);wrong["library_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"DLL"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw);wrong["scenario"]["sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"scenario"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw)
        step=next(s for s in wrong["steps"] if s["label"] == "Find ROM Magnet Test header")
        step["matched_text"]="SWITCH TEST"
        with self.assertRaisesRegex(ValueError,"display checkpoint"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw)
        step=next(s for s in wrong["steps"] if s["label"] == "Wait for Laser Kick Test to enable outputs")
        step["matched_outputs"]=[{"number":23,"states":[0]}]
        with self.assertRaisesRegex(ValueError,"idle/enable"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw)
        step=next(s for s in wrong["steps"] if s["label"] == "Left outlane closure tests Laser Kick")
        step["transitions"]["solenoids"][0]["number"]=13
        with self.assertRaisesRegex(ValueError,"output14"):curator.verify_runtime(wrong)
        wrong=copy.deepcopy(raw)
        step=next(s for s in wrong["steps"] if s["label"] == "Hold Start and cycle all three magnets")
        next(s for s in step["transitions"]["solenoids"] if s["number"] == 51)["states"]=[0]
        with self.assertRaisesRegex(ValueError,"mirror"):curator.verify_runtime(wrong)


if __name__ == "__main__":
    unittest.main()

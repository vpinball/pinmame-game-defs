"""Production identity, physical/runtime authority, placements and fail-closed evidence checks."""
import copy
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.validation import validate_machine
from tools import curate_alien_poker as curator
from tools.alien_poker_runtime import runtime_evidence

import alien_poker_spatial as spatial
import playfield_register as register

# Every placed address, to three decimals.
PLACES = {
    "switch": {
        9: [(0.563, 0.939)], 10: [(0.376, 0.371)], 11: [(0.04, 0.708)], 12: [(0.103, 0.708)], 13: [(0.188, 0.715)],
        14: [(0.111, 0.592)], 15: [(0.068, 0.457)], 16: [(0.155, 0.47)], 17: [(0.135, 0.296)], 18: [(0.423, 0.386)],
        19: [(0.167, 0.251)], 20: [(0.201, 0.192)], 21: [(0.277, 0.158)], 22: [(0.319, 0.032)], 23: [(0.379, 0.121)],
        24: [(0.493, 0.118)], 25: [(0.603, 0.112)], 26: [(0.473, 0.401)], 27: [(0.714, 0.108)], 28: [(0.942, 0.251)],
        29: [(0.949, 0.375)], 30: [(0.849, 0.412)], 31: [(0.502, 0.903)], 32: [(0.879, 0.727)], 33: [(0.803, 0.736)],
        34: [(0.524, 0.416)], 35: [(0.55, 0.221)], 36: [(0.35, 0.253)], 37: [(0.763, 0.231)], 38: [(0.662, 0.322)],
        39: [(0.433, 0.356)], 40: [(0.583, 0.404)], 41: [(0.497, 0.388)], 42: [(0.575, 0.431)],
    },
    "lamp": {
        1: [(0.454, 0.855)], 2: [(0.075, 0.785)], 3: [(0.869, 0.78)], 4: [(0.356, 0.522)], 5: [(0.333, 0.557)],
        6: [(0.311, 0.59)], 7: [(0.29, 0.624)], 8: [(0.266, 0.658)], 9: [(0.341, 0.805)], 10: [(0.416, 0.805)],
        11: [(0.49, 0.805)], 12: [(0.566, 0.805)], 13: [(0.373, 0.077)], 14: [(0.486, 0.073)], 15: [(0.596, 0.07)],
        16: [(0.707, 0.065)], 17: [(0.627, 0.526)], 18: [(0.669, 0.496), (0.123, 0.335)], 19: [(0.712, 0.465)],
        20: [(0.508, 0.489)], 21: [(0.457, 0.474)], 22: [(0.404, 0.457)], 23: [(0.354, 0.44)], 24: [(0.302, 0.424)],
        25: [(0.873, 0.476)], 26: [(0.155, 0.519)], 27: [(0.158, 0.04)], 28: [(0.22, 0.563)], 29: [(0.35, 0.253)],
        30: [(0.55, 0.221)], 31: [(0.662, 0.322)], 32: [(0.763, 0.231)], 33: [(0.171, 0.608)], 34: [(0.232, 0.486)],
        35: [(0.221, 0.225)], 36: [(0.802, 0.442)], 37: [(0.817, 0.52), (0.536, 0.036)], 38: [(0.738, 0.698)],
        39: [(0.757, 0.67)], 40: [(0.629, 0.766)], 41: [(0.644, 0.743)], 42: [(0.659, 0.72)], 43: [(0.673, 0.698)],
        44: [(0.687, 0.674)], 45: [(0.702, 0.652)], 46: [(0.717, 0.629)], 47: [(0.733, 0.606)], 48: [(0.745, 0.583)],
        56: [(0.096, 0.865)],
    },
    "solenoid": {
        1: [(0.563, 0.939)], 2: [(0.068, 0.457)], 3: [(0.949, 0.375)], 4: [(0.575, 0.431)], 5: [(0.524, 0.416)],
        6: [(0.473, 0.401)], 7: [(0.423, 0.386)], 8: [(0.376, 0.371)], 15: [(0.319, 0.032)], 17: [(0.55, 0.221)],
        18: [(0.763, 0.231)], 19: [(0.35, 0.253)], 20: [(0.662, 0.322)], 21: [(0.476, 0.4)], 22: [(0.188, 0.715)],
    },
}
# The part that the register reads for an address, by the name the readers were given.
PARTS = {
    "switch": {11: "return slot outer left", 12: "return slot inner left", 32: "return slot right", 23: "lane slot 1",
               24: "lane slot 2", 25: "lane slot 3", 27: "lane slot 4", 15: "eject left", 22: "eject rear", 29: "eject right",
               14: "target slot lower left", 16: "target slot middle left", 20: "target slot top left", 30: "target slot right",
               10: "drop target A", 18: "drop target K", 26: "drop target Q", 34: "drop target J", 42: "drop target 10",
               19: "upper left island hole 4", 21: "upper left island hole 2", 28: "right notch hole 1", 33: "right island hole 2",
               39: "drop island hole 1", 40: "drop island hole 4", 41: "drop slot notch", 13: "kicker slot", 17: "red area hole",
               9: "outhole opening", 31: "tilt screws", 35: "bumper centre", 36: "bumper left", 37: "bumper right", 38: "bumper bottom"},
    "lamp": {1: "shoot again", 2: "special left", 3: "special right", 4: "insert P", 5: "insert O", 6: "insert K letter",
             7: "insert E", 8: "insert R", 9: "blue 2X", 10: "blue 3X", 11: "blue 4X", 12: "blue 5X", 13: "insert K hearts",
             14: "insert K clubs", 15: "insert K diamonds", 16: "insert K spades", 17: "insert 2X red", 19: "insert 4X red",
             20: "insert 20", 21: "insert 40", 22: "insert 60", 23: "insert 80", 24: "insert 100", 25: "insert A hearts",
             26: "insert A spades", 27: "octagon hole", 28: "wedge increase", 29: "bumper left", 30: "bumper centre",
             31: "bumper bottom", 32: "bumper right", 33: "insert joker lower left", 34: "insert joker middle left",
             35: "insert joker top left", 36: "insert joker right", 38: "bonus 20", 39: "bonus 40",
             **{40 + i: f"bonus {2 * i + 2}" for i in range(9)}, 56: "apron hole left"},
}


def register_seeds():
    geometry, seed = spatial.placements.read_seeds(spatial.GAME, curator.ROOT)
    return geometry, seed, {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}


def keyed(items, group):
    return {item["binding"]["device"]: item for item in items if item["binding"]["group"] == group}


class AlienPokerTests(unittest.TestCase):
    def test_physical_identity_and_conversion_split(self):
        production, conversion = curator.build(), curator.conversion()
        self.assertEqual(production["machine"]["ipdb_id"], 48)
        self.assertEqual(production["machine"]["opdb_id"], "G4yen-MD12Y")
        self.assertEqual(production["machine"]["model_number"], "501")
        self.assertEqual(production["controller"]["platform"], "pinmame.system-6")
        self.assertEqual({d["id"] for d in production["drivers"]},
                         {"alpok_l2", "alpok_l2ff", "alpok_l6", "alpok_l6ff", "alpok_f6", "alpok_f6ff"})
        self.assertTrue(all(d["physical_compatibility"] == "identical" for d in production["drivers"]))
        self.assertEqual([d["id"] for d in conversion["drivers"]], ["alpok_b6"])
        self.assertEqual(conversion["machine"]["kind"], "physical_conversion")
        self.assertNotIn("opdb_id", conversion["machine"])
        self.assertIsNone(conversion["machine"]["year"])
        self.assertEqual(conversion["drivers"][0]["year"], "2006")
        self.assertEqual(conversion["inputs"], [])  # no production hardware is silently inherited
        catalog = load_json(curator.ROOT / "catalog/pinmame.json")
        for driver in catalog["drivers"]:
            if driver["id"] == "alpok_b6":
                self.assertEqual(driver["machine_id"], conversion["machine"]["id"])

    def test_exact_transport_ranges_and_real_dispositions(self):
        production = curator.build()
        switches = keyed(production["inputs"], "pinmame.input.switch")
        dips = keyed(production["inputs"], "pinmame.input.dip")
        coils = keyed(production["outputs"], "pinmame.output.solenoid")
        lamps = keyed(production["outputs"], "pinmame.output.lamp")
        self.assertEqual(set(switches), set(range(-7, -2)) | set(range(1, 65)) | set(range(81, 89)))
        self.assertEqual(set(dips), {1, 2} | set(range(9, 25)))
        self.assertEqual(set(coils), set(range(1, 24)) | set(range(45, 49)))
        self.assertEqual(set(lamps), set(range(1, 65)))
        self.assertTrue(all(switches[n]["availability"] == "unused" for n in range(44, 65)))
        self.assertEqual({n for n, item in dips.items() if item["availability"] == "used"}, {1, 2, 17, 18, 19})
        self.assertTrue(all(coils[n]["kind"] == "control_signal" for n in range(9, 14)))
        self.assertTrue(all(coils[n]["availability"] == "used" for n in range(45, 49)))
        self.assertEqual(coils[23]["kind"], "relay")
        self.assertEqual(lamps[49]["availability"], "unused")
        self.assertFalse(any(o["kind"] == "gi" for o in production["outputs"]))
        self.assertEqual({a["value"] for a in switches[9]["aliases"]}, {"9", "09", "009"})
        self.assertTrue(all(switches[n]["normally_closed"] is False for n in range(1, 43)))
        self.assertNotIn("normally_closed", switches[43])  # the public address is PinMAME's copy of 82
        self.assertEqual(switches[43]["spatial"]["reason"], "virtual")
        self.assertTrue(all(switches[n]["normally_closed"] is False for n in range(-7, -2)))
        self.assertEqual(switches[10]["physical"]["switch_type"], "other")
        self.assertEqual(switches[10]["physical"]["part_number"], "1B-2001-124-4")
        notes = switches[43]["physical"]["notes"]
        for fact in ("Drive 82", "base plate of the lower right flipper", "it is normally open", "Figure 4 draws 43"):
            self.assertIn(fact, notes)

    def test_factory_semantics_mechanisms_and_display_correction(self):
        production = curator.build()
        coils = keyed(production["outputs"], "pinmame.output.solenoid")
        self.assertEqual((coils[18]["label"], coils[19]["label"]), ("Right Jet Bumper", "Left Jet Bumper"))
        self.assertEqual(coils[4]["wiring"]["drive_connection"], "2P11-8, 8P3-20")
        self.assertEqual(coils[21]["physical"]["part_number"], "SA3-24-750-DC")
        bank = next(m for m in production["mechanisms"] if m["id"] == "mech.royal-flush")
        self.assertEqual(bank["actuators"], [f"solenoid.{n}" for n in [4, 5, 6, 7, 8, 21]])
        self.assertEqual(bank["sensors"], [f"switch.{n}" for n in [42, 34, 26, 18, 10]])
        self.assertIn("common release", bank["behavior"])
        self.assertNotIn("assembly_part_number", bank)  # generic D8362 is not this individual-reset bank
        displays = production["displays"]
        self.assertEqual([d["segment_start"] for d in displays], [1, 9, 21, 29, 0, 8, 20, 28])
        self.assertEqual([d["label"] for d in displays[4:]],
                         ["Ball in Play Tens", "Ball in Play Units", "Credit Tens", "Credit Units"])
        self.assertTrue(all(d["spatial"]["reason"] == "cabinet_or_service" for d in displays))
        self.assertEqual({(r["source"], r["destination"]) for r in production["relationships"]},
                         {(f"switch.{sw}", f"solenoid.{coil}") for sw, coil in [(35, 17), (37, 18), (36, 19), (38, 20), (13, 22)]})

    def test_author_ready_gate_and_places(self):
        production = curator.build()
        self.assertEqual(validate_machine(production, curator.ROOT), [])
        self.assertEqual((production["coverage"]["status"], production["coverage"]["missing"], production["conflicts"]), ("author_ready", [], []))
        self.assertEqual(set(production["coverage"]["dimensions"].values()), {"validated"})
        self.assertEqual(production["knowledge"]["status"], "complete")
        found = {}
        for (group, n), item in spatial.placements.devices_by_key(production).items():
            for number, p in enumerate(item["spatial"].get("placements", []), 1):
                found.setdefault(group, {}).setdefault(n, []).append((round(p["x"], 3), round(p["y"], 3)))
                self.assertEqual((p["provenance"]["status"], p["role"]), ("validated", spatial.placements.ROLES[group]), (group, n))
                self.assertEqual(p["id"], f"{group}.{n}.{p['role']}-{number}")
                self.assertIn(curator.BOARDS, p["provenance"]["source_refs"], (group, n))
        self.assertEqual(found, PLACES)
        lamps = keyed(production["outputs"], "pinmame.output.lamp")
        self.assertEqual({n for n in lamps if len(PLACES["lamp"].get(n, [])) == 2}, {18, 37})
        self.assertEqual({n for n in PLACES["lamp"] if lamps[n]["physical"]["quantity"] == 2}, {18, 37})
        self.assertEqual({n for n in lamps if lamps[n]["spatial"].get("reason") == "cabinet_or_service"}, {*range(50, 56), *range(57, 65)})
        broken = copy.deepcopy(production)
        next(d for d in broken["outputs"] if d["id"] == "lamp.56")["spatial"]["placements"] = []
        self.assertTrue(validate_machine(broken, curator.ROOT))

    def test_each_address_sits_on_the_part_its_name_says(self):
        seed = register_seeds()[1]
        for group, parts in PARTS.items():
            for n, part in parts.items():
                self.assertEqual(seed["positions"][spatial.GAME.plan[group, n]]["read"], part, (group, n))
        x, y = (lambda group, n: PLACES[group][n][0][0]), (lambda group, n: PLACES[group][n][0][1])
        for group, row in (("switch", (23, 24, 25, 27)), ("switch", (10, 18, 26, 34, 42)), ("lamp", (9, 10, 11, 12)), ("lamp", (13, 14, 15, 16)), ("switch", (11, 12, 32))):
            self.assertEqual(sorted(row, key=lambda n: x(group, n)), list(row))
        # The bonus chain counts up to the rear.
        self.assertEqual(sorted(range(40, 49), key=lambda n: -y("lamp", n)), list(range(40, 49)))
        # Each coil acts on the part whose contact calls it, and each bumper lamp stands in its bumper.
        for coil, switch in {2: 15, 3: 29, 15: 22, 8: 10, 7: 18, 6: 26, 5: 34, 4: 42, 17: 35, 18: 37, 19: 36, 20: 38, 22: 13, 1: 9}.items():
            self.assertEqual(PLACES["solenoid"][coil], PLACES["switch"][switch])
        for lamp, switch in {29: 36, 30: 35, 31: 38, 32: 37}.items():
            self.assertEqual(PLACES["lamp"][lamp], PLACES["switch"][switch])
        self.assertLess(x("switch", 36), x("switch", 37))

    def test_every_position_is_checked_on_another_picture_and_on_its_own_part(self):
        _, seed, objects = register_seeds()
        result = register.evaluate(seed, objects)["positions"]
        self.assertEqual({name for name, p in result.items() if not p["enclosed"]}, {"outhole", "credits-lamp", "playfield-tilt"})
        frame = seed["pages"]["table-playfield"]
        self.assertEqual([key for key, page in seed["pages"].items() if page.get("frame") == "table"], ["table-playfield"])
        on_frame = lambda pixel: (pixel[0] / frame["image"]["width"], pixel[1] / frame["image"]["height"])
        fits = {key: register.homography([(tuple(c["pixel"]), on_frame(frame["reads"][c["read"]]["pixel"])) for c in page["controls"]])
                for key, page in seed["pages"].items() if page.get("frame") != "table"}
        places = {name: (p["x"], p["y"]) for name, p in result.items()}
        for name, item in seed["positions"].items():
            pages = [c for c in item["checks"] if "page" in c]
            self.assertTrue([c for c in pages if c["page"] != item["page"]], name)
            for check in pages:
                pixel = seed["pages"][check["page"]]["reads"][check["read"]]["pixel"]
                at = on_frame(pixel) if check["page"] == "table-playfield" else register.project(fits[check["page"]], pixel)
                nearest = min(places, key=lambda other: register.distance(at, places[other]))
                # The release coil sits in the middle of the bank's slot, at the middle target.
                if {name, nearest} != {"drop-bank", "sw26"}:
                    self.assertLess(register.distance(places[nearest], places[name]), 0.004, (name, check, nearest))

    def test_extrapolated_positions_rest_on_two_boards(self):
        geometry, seed, objects = register_seeds()
        report = load_json(curator.ROOT / "reports/spatial/williams/alien-poker-1980.json")
        self.assertEqual({e["placement_id"] for e in report["extrapolations"]}, {"switch.9.sensor-1", "solenoid.1.effect-1", "switch.31.sensor-1", "lamp.56.emitter-1"})
        for name in ("outhole", "credits-lamp", "playfield-tilt"):
            pages = seed["positions"][name]["extrapolation"]
            self.assertEqual(len({seed["pages"][p]["board"] for p in pages}), 2, name)
        moved = copy.deepcopy(seed)
        moved["pages"]["bare-board-b"]["reads"]["outhole opening"]["pixel"][0] += 60
        with self.assertRaisesRegex(ValueError, "outhole"):
            register.evaluate(moved, objects)
        alone = copy.deepcopy(seed)
        del alone["positions"]["playfield-tilt"]["extrapolation"]
        with patch.object(spatial.placements, "read_seeds", return_value=(geometry, alone)):
            with self.assertRaisesRegex(RuntimeError, "switch.31.sensor-1"):
                spatial.report(curator.build(), curator.ROOT)

    def test_every_projection_is_disclosed(self):
        production, report = curator.build(), load_json(curator.ROOT / "reports/spatial/williams/alien-poker-1980.json")
        disclosed = {p["placement_id"]: p["projection"] for p in report["projections"]}
        direct = {f"switch.{n}.sensor-1" for n in (*spatial.LANES, *spatial.SAUCERS)}
        self.assertEqual({p["placement_id"] for p in report["placements"]} - set(disclosed), direct)
        devices = spatial.placements.devices_by_key(production)
        for row in report["placements"]:
            if row["placement_id"] in disclosed:
                self.assertIn(f"Position: {disclosed[row['placement_id']]}.", devices[row["group"], row["address"]]["physical"]["notes"])

    def test_runtime_has_rom_responses_not_host_readback(self):
        evidence = runtime_evidence()
        observations = evidence["runtime"]["observations"]["runs"]
        responses = observations["switch"]["named_action_observations"]
        self.assertEqual([r["input_address"] for r in responses], list(range(1, 43)))
        self.assertTrue(all(not r["observed_switch_addresses"] for r in responses))
        self.assertTrue(all(r["display_responses"] for r in responses))
        self.assertEqual(observations["solenoid"]["ordered_solenoid_on_sequence"], list(range(1, 23)) + [1])
        right = next(a for a in observations["gameplay"]["named_action_observations"] if a["input_address"] == 82)
        self.assertEqual(right["observed_switch_addresses"], [43])
        self.assertIn(45, right["active_solenoid_addresses"])
        self.assertIn(46, right["active_solenoid_addresses"])
        self.assertEqual(len(evidence["runtime"]["raw_runs"]), 6)
        self.assertEqual(evidence["runtime"]["emulator"]["built_from_revision"], curator.REV)

    def test_determinism_and_byte_identical_seeds(self):
        with patch.dict(os.environ, {}, clear=True):
            curator.check()
        for artifact, seed in [(curator.PRODUCTION, curator.SEED), (curator.CONVERSION, curator.CONVERSION_SEED),
                               (curator.RUNTIME_PATH, "tools/seeds/williams/alien-poker-1980-runtime.json")]:
            self.assertEqual((curator.ROOT / artifact).read_bytes(), (curator.ROOT / seed).read_bytes())

    def test_mutation_guards_and_changed_definition_protection(self):
        with tempfile.TemporaryDirectory(dir=curator.ROOT) as directory, patch.dict(os.environ, {}, clear=True):
            root = Path(directory)
            for relative in [*curator.EXCERPT_HASHES, curator.DATA_PATH, *map(Path.as_posix, spatial.SEEDS)]:
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(curator.ROOT / relative, target)
            curator.generate(root)
            curator.check(root)
            seed = root / curator.SEED
            seed.write_bytes(seed.read_bytes() + b" ")
            with self.assertRaisesRegex(RuntimeError, "drifted artifact"):
                curator.check(root)
            curator.generate(root)
            excerpt = root / curator.EXCERPT
            excerpt.write_text("wrong physical mapping", encoding="utf8")
            with self.assertRaisesRegex(RuntimeError, "changed excerpt"):
                curator.generate(root)
            shutil.copyfile(curator.ROOT / curator.EXCERPT, excerpt)
            evidence = root / curator.DATA_PATH
            evidence.write_bytes(evidence.read_bytes() + b" ")
            with self.assertRaisesRegex(RuntimeError, "changed curation evidence seed"):
                curator.generate(root)
            shutil.copyfile(curator.ROOT / curator.DATA_PATH, evidence)
            ready = root / curator.PRODUCTION
            ready.write_text("protected", encoding="utf8")
            with self.assertRaisesRegex(RuntimeError, "refusing to overwrite a changed author-ready definition"):
                curator.generate(root)
            self.assertEqual(ready.read_text(encoding="utf8"), "protected")
            for directory in ("partial", "stubs"):
                stale = root / f"machines/{directory}/williams/alien-poker-1980.json"
                stale.parent.mkdir(parents=True, exist_ok=True)
                stale.write_text("{}", encoding="utf8")
                for action in (curator.check, curator.generate):
                    with self.assertRaisesRegex(RuntimeError, f"stale {directory} copy"):
                        action(root)
                stale.unlink()

    def test_configured_roots_fail_closed_when_missing(self):
        for variable in ["PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"]:
            with self.subTest(variable=variable), tempfile.TemporaryDirectory(dir=curator.ROOT) as directory:
                with patch.dict(os.environ, {variable: directory}, clear=True):
                    with self.assertRaises(RuntimeError):
                        curator.verify_inputs(curator.ROOT)

    def test_retained_evidence_when_configured(self):
        if not all(os.environ.get(v) for v in ["PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"]):
            self.skipTest("optional retained evidence roots not configured")
        curator.verify_inputs(curator.ROOT)
        directory = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "williams.alien-poker.1980/runtime"
        self.assertEqual(runtime_evidence(directory), runtime_evidence())


if __name__ == "__main__":
    unittest.main()

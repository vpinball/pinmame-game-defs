from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import tempfile
import sys
import unittest
import unittest.mock
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DEFINITION_PATH = ROOT / "machines/partial/williams/no-good-gofers-1997.json"
SEED_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997.json"
SPATIAL_PATH = ROOT / "reports/spatial/williams/no-good-gofers-1997.json"
KNOWLEDGE_PATH = ROOT / "knowledge/williams/no-good-gofers-1997.md"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams/no-good-gofers-1997.json"

MATRIX = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
OPTO = {31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 44, 45, 46, 63, 64}
UNUSED = {11, 43, 87, 88}


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def bound(definition: dict, collection: str, group: str) -> dict[int, dict]:
    return {item["binding"]["device"]: item for item in definition[collection] if item["binding"]["group"] == group}


class NoGoodGofersTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.definition = read(DEFINITION_PATH)
        cls.switches = bound(cls.definition, "inputs", "pinmame.input.switch")
        cls.dips = bound(cls.definition, "inputs", "pinmame.input.dip")
        cls.solenoids = bound(cls.definition, "outputs", "pinmame.output.solenoid")
        cls.lamps = bound(cls.definition, "outputs", "pinmame.output.lamp")
        cls.gi = bound(cls.definition, "outputs", "pinmame.output.gi")

    def test_only_the_places_of_the_spotlights_are_open(self) -> None:
        coverage = self.definition["coverage"]
        self.assertEqual(("partial", ["spatial_placement"]), (coverage["status"], coverage["missing"]))
        self.assertEqual({"spatial_placement": "observed"}, {name: status for name, status in coverage["dimensions"].items() if status != "validated"})
        report = read(SPATIAL_PATH)
        self.assertEqual(("pinmame-spatial-blockers", "partial"), (report["format"], report["status"]))
        self.assertEqual({f"output.gi-2-gofer-spotlight.emitter.{number}" for number in range(1, 6)}, {item["id"] for item in report["unresolved_geometry"]})
        self.assertFalse(AUTHOR_READY_PATH.exists())
        self.assertTrue(KNOWLEDGE_PATH.is_file())

    def test_complete_wpc95_input_and_output_contract_is_enumerated(self) -> None:
        self.assertEqual(set(range(1, 9)) | MATRIX | set(range(111, 119)), set(self.switches))
        self.assertEqual(set(range(1, 9)), set(self.dips))
        self.assertEqual(set(range(1, 59)), set(self.solenoids))
        self.assertEqual(MATRIX, set(self.lamps))
        self.assertEqual(set(range(5)), set(self.gi))
        for address in UNUSED:
            self.assertEqual("unused", self.switches[address]["availability"])
        self.assertEqual("constant", self.switches[24]["kind"])
        self.assertTrue(self.switches[24]["constant_active"])

    def test_opto_polarity_matches_manual_and_pinned_mask(self) -> None:
        for address in MATRIX - UNUSED - {24}:
            self.assertEqual(address in OPTO, self.switches[address]["normally_closed"], address)
        mask = (0x00, 0x00, 0x00, 0xFF, 0x3B, 0x00, 0x0C, 0x00, 0x00, 0x00, 0x00, 0x00)
        normalized = {column * 10 + row for column in (3, 4, 6) for row in range(1, 9) if (mask[column] >> (row - 1)) & 1}
        self.assertEqual(OPTO, normalized)
        self.assertEqual(0, mask[11], "flipper column, complemented by the WPC-95 flipper read")
        for address in (112, 114, 116):
            self.assertFalse(self.switches[address]["normally_closed"])
            self.assertEqual("opto", self.switches[address]["physical"]["switch_type"])

    def test_flipper_fitment_and_public_mapping_are_exact(self) -> None:
        for address in (111, 112, 113, 114, 115, 116):
            self.assertEqual("used", self.switches[address]["availability"])
        for address in (117, 118):
            self.assertEqual("unused", self.switches[address]["availability"])
        aliases = {address: {alias["value"] for alias in self.solenoids[address]["aliases"] if alias["namespace"] == "manual.address"} for address in (33, 34, 35, 36, 45, 46, 47, 48)}
        self.assertEqual({"33"}, aliases[33]); self.assertEqual({"34"}, aliases[34]); self.assertEqual({"35"}, aliases[35]); self.assertEqual({"29"}, aliases[45]); self.assertEqual({"30"}, aliases[46]); self.assertEqual({"31"}, aliases[47]); self.assertEqual({"32"}, aliases[48])
        self.assertEqual("coil", self.solenoids[36]["kind"])

    def test_auxiliary_public_mapping_follows_working_vpx_and_core_custom_range(self) -> None:
        expected = {51: "42", 52: "43", 53: "44", 54: "45", 55: "46", 56: "47", 57: "48", 58: "49"}
        for public, manual in expected.items():
            aliases = {alias["value"] for alias in self.solenoids[public]["aliases"] if alias["namespace"] == "manual.address"}
            self.assertEqual({manual}, aliases, public)
            self.assertEqual("flasher", self.solenoids[public]["kind"])
        self.assertEqual([], self.definition["conflicts"])
        core = next(source for source in self.definition["sources"] if source["id"] == "pinmame.core.4ec52ff0ac13")
        self.assertIn("does not map or drive public state", core["locator"])

    def test_manual_inventory_has_64_lamps_and_exact_multi_bulb_quantities(self) -> None:
        for address in MATRIX:
            self.assertEqual("used", self.lamps[address]["availability"], address)
        for address in (13, 28, 55, 68, 71):
            self.assertEqual(2, self.lamps[address]["physical"]["quantity"], address)
        self.assertEqual("cabinet_or_service", self.lamps[88]["spatial"]["reason"])
        self.assertEqual("coil", self.solenoids[24]["kind"])
        self.assertEqual("flasher", self.solenoids[25]["kind"])

    def test_every_playfield_part_but_the_spotlights_has_a_validated_position(self) -> None:
        for item in self.definition["inputs"] + self.definition["outputs"]:
            spatial = item["spatial"]
            if spatial["status"] == "not_applicable":
                continue
            wanted = "observed" if item["id"] == "output.gi-2-gofer-spotlight" else "validated"
            self.assertEqual(wanted, spatial["status"], item["id"])
            self.assertEqual(item["physical"].get("quantity", 1), len(spatial["placements"]), item["id"])
            for placement in spatial["placements"]:
                self.assertEqual(wanted, placement["provenance"]["status"], placement["id"])
                for axis in ("x", "y"):
                    self.assertTrue(0.0 <= placement[axis] <= 1.0, placement["id"])
        self.assertEqual({0: 10, 1: 15, 2: 5}, {address: len(self.gi[address]["spatial"]["placements"]) for address in (0, 1, 2)})
        for address in (19, 20, 21, 25, 54, 55):
            self.assertEqual(2, len(self.solenoids[address]["spatial"]["placements"]), address)
        self.assertEqual(208, read(SPATIAL_PATH)["placement_count"])

    def test_gi_strings_light_the_sides_their_wires_run_to(self) -> None:
        self.assertTrue(all(placement["x"] > 0.7 for placement in self.gi[0]["spatial"]["placements"]))
        self.assertTrue(all(placement["x"] < 0.4 for placement in self.gi[1]["spatial"]["placements"]))

    def test_gi_strings_follow_the_filmed_light_show(self) -> None:
        import curate_no_good_gofers as curator
        import gi_video

        seed = read(curator.GI_VIDEO_PATH)
        self.assertEqual({placement["id"] for address in (0, 1) for placement in self.gi[address]["spatial"]["placements"]}, set(seed["sockets"]))
        # The sign comes from the ROM: a show takes public G.I. 0 down first, the two alternate, and 0 goes down last.
        show = seed["rom"]["show"]
        self.assertEqual([0, 1, 0, 1, 0, 1, 0], [string for string, _, _ in show])
        for clip_id, (start, end) in {"machine-1": (289, 292.5), "machine-3": (250.4, 254), "machine-4": (833, 838)}.items():
            steps = seed["clips"][clip_id]["measured"]["crossings"]
            dark = sorted((time, name) for name, items in steps.items() for time, lit in items if not lit and start < time < end)
            self.assertEqual(["string_1", "string_2"] * 3 + ["string_1"], [name for _, name in dark], clip_id)
            for (time, _), (_, begin, _) in zip(dark, show):
                self.assertAlmostEqual(begin - show[0][1], time - dark[0][0], delta=0.25, msg=clip_id)
        # Every recording reads the sockets with a readable wire as the wire says, and no socket rests on one witness.
        self.assertEqual(5, sum("traced" in socket for socket in seed["sockets"].values()))
        for clip_id, clip in seed["clips"].items():
            self.assertTrue(gi_video.reads_traced_sockets(seed, clip), clip_id)
        for name, item in gi_video.decide(seed).items():
            self.assertGreaterEqual(len(item["clips"]) + bool(item["traced"]), 2, name)

    def test_a_socket_the_recordings_do_not_give_its_string_is_refused(self) -> None:
        import curate_no_good_gofers as curator

        original = curator.load_json
        name = "output.gi-1-right-side-string.emitter.8"

        def refused(change) -> None:
            def changed(path: Path) -> dict:
                data = original(path)
                if path == curator.GI_VIDEO_PATH:
                    change(data)
                return data

            with unittest.mock.patch.object(curator, "load_json", changed), self.assertRaisesRegex(RuntimeError, "recording"):
                curator.Geometry()

        refused(lambda seed: seed["clips"]["machine-2"]["measured"]["readings"].pop(name))
        refused(lambda seed: seed["clips"]["machine-2"]["measured"]["readings"][name].update(string_1_share=0.9))
        refused(lambda seed: [clip["measured"]["readings"].get(name, {}).update(string_1_share=0.9) for clip in seed["clips"].values()])
        # Without the light under the plastic, or with one that fades like the dome, circuit 21 has one bulb.
        refused(lambda seed: seed["shared_circuit"]["measured"].update(under_plastic=[]))
        refused(lambda seed: seed["shared_circuit"]["measured"].update(under_plastic=seed["shared_circuit"]["measured"]["ramp_dome"]))

    def test_published_placement_ids_survive_the_added_second_parts(self) -> None:
        for item in (self.lamps[13], self.lamps[28], self.lamps[68], self.solenoids[20], self.solenoids[25]):
            base = item["id"] + ".emitter"
            self.assertEqual([base, base + ".2"], [placement["id"] for placement in item["spatial"]["placements"]])
        for address in (51, 52, 74):
            base = f"switch.matrix-{address}.sensor"
            self.assertEqual([base, base + ".2"], [placement["id"] for placement in self.switches[address]["spatial"]["placements"]])

    def test_each_position_names_the_check_it_rests_on(self) -> None:
        import curate_no_good_gofers as curator

        geometry = curator.GEOMETRY
        self.assertEqual(set(geometry.points), set(geometry.basis))
        self.assertTrue(all(geometry.basis.values()))
        self.assertLess(max(geometry.leave_one_out.values()), 0.02)
        projected = {name for name, basis in geometry.basis.items() if any(item["kind"] == "projection" for item in basis)}
        self.assertEqual(
            {f"switch.matrix-{address}.sensor" for address in range(31, 38)}
            | {item["id"] + ".emitter.2" for item in (self.lamps[13], self.lamps[68], self.solenoids[25])},
            projected,
        )

    def test_a_position_that_moves_away_from_its_evidence_is_refused(self) -> None:
        import curate_no_good_gofers as curator

        original = curator.load_json
        moving = (
            "switch.matrix-25.sensor", "switch.matrix-81.sensor", "output.solenoid-20-right-spinner-flasher.emitter.2",
            "output.lamp-13-lower-driving-range.emitter.2", "switch.matrix-51.sensor.2", "output.gi-1-right-side-string.emitter.13",
        )
        for name in moving:
            def moved(path: Path, name: str = name) -> dict:
                data = original(path)
                if path == curator.POSITIONS_PATH:
                    data["placements"][name]["raw"][1] += 200
                return data

            curator.load_json = moved
            try:
                with self.assertRaises(RuntimeError, msg=name):
                    curator.Geometry()
            finally:
                curator.load_json = original

    def test_a_socket_of_another_insert_is_refused_for_lamp_28(self) -> None:
        import curate_no_good_gofers as curator

        original = curator.load_json

        # A socket of lamp 26, then points that put both sockets on one side of the light with their middle close to it.
        for pixels in ({"lamp_28_left": [618, 396]}, {"lamp_28_left": [734, 325], "lamp_28_right": [742, 325]}, {"lamp_28_right": [728, 321]}):
            def moved(path: Path, pixels: dict[str, list[int]] = pixels) -> dict:
                data = original(path)
                if path == curator.PHOTOGRAPH_FITS_PATH:
                    for name, pixel in pixels.items():
                        data["reads"][name]["pixel"] = pixel
                return data

            with unittest.mock.patch.object(curator, "load_json", moved), self.assertRaisesRegex(RuntimeError, "surround their insert"):
                curator.Geometry()

    def test_a_photograph_read_of_another_part_is_refused(self) -> None:
        import curate_no_good_gofers as curator

        original = curator.load_json

        def swapped(path: Path) -> dict:
            data = original(path)
            if path == curator.POSITIONS_PATH:
                data["placements"]["output.solenoid-24-underground-pass.emitter"]["photo_measurement"] = "yellow_coil_of_the_putt_out_popper"
            return data

        with unittest.mock.patch.object(curator, "load_json", swapped), self.assertRaisesRegex(RuntimeError, "another part"):
            curator.Geometry()

    def test_retained_evidence_matches_when_present(self) -> None:
        import curate_no_good_gofers as curator
        import drawing_callouts

        sources, artifacts = os.environ.get("PINMAME_VPX_SOURCES_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
        if not sources or not artifacts:
            self.skipTest("retained evidence roots are not configured")
        self.assertGreater(curator.verify_positions(Path(sources)), 400)
        self.assertGreater(curator.verify_newer_extraction(Path(sources)), 1000)
        self.assertEqual(24, curator.verify_readings(Path(sources), Path(artifacts)))
        self.assertEqual(17, curator.verify_photograph_reads(Path(artifacts)))
        self.assertEqual(25, curator.verify_gi_strings(Path(sources)))
        if importlib.util.find_spec("numpy") is not None:
            self.assertEqual(4, curator.verify_recordings(Path(artifacts)))
        fits = read(curator.PHOTOGRAPH_FITS_PATH)
        fits["reads"]["putt_out_cream_coil"]["pixel"] = fits["reads"]["yellow_coil_of_the_putt_out_popper"]["pixel"]
        with self.assertRaises(RuntimeError):
            curator.verify_photograph_reads(Path(artifacts), fits)
        fits["reads"]["putt_out_cream_coil"]["read"] = fits["reads"]["yellow_coil_of_the_putt_out_popper"]["read"]
        with self.assertRaises(RuntimeError):
            curator.verify_photograph_reads(Path(artifacts), fits)
        fits = read(curator.PHOTOGRAPH_FITS_PATH)
        coil, motor = fits["reads"]["putt_out_cream_coil"], fits["reads"]["wheel_motor"]
        for key in ("pixel", "read"):
            coil[key], motor[key] = motor[key], coil[key]
        with self.assertRaisesRegex(RuntimeError, "other marks"):
            curator.verify_photograph_reads(Path(artifacts), fits)
        # Another socket of the same list passes the comparison with the reads; the geometry must refuse it.
        fits = read(curator.PHOTOGRAPH_FITS_PATH)
        socket = fits["reads"]["lamp_28_left"]
        listed = read(Path(artifacts) / "no-good-gofers-1997/underside-check" / socket["read"]["file"])[socket["read"]["list"]]
        socket["read"]["index"], socket["pixel"] = next((index, item["pixel"]) for index, item in enumerate(listed) if item["pixel"] == [618, 396])
        self.assertEqual(17, curator.verify_photograph_reads(Path(artifacts), fits))
        original = curator.load_json
        replaced = lambda path: fits if path == curator.PHOTOGRAPH_FITS_PATH else original(path)
        with unittest.mock.patch.object(curator, "load_json", replaced), self.assertRaisesRegex(RuntimeError, "surround their insert"):
            curator.Geometry()
        seed = read(curator.POSITIONS_PATH)
        spotlights = [seed["placements"][f"output.gi-2-gofer-spotlight.emitter.{number}"] for number in (3, 4)]
        for key in ("raw", "mesh_shell_vertices"):
            spotlights[0][key] = spotlights[1][key]
        with self.assertRaises(RuntimeError):
            curator.verify_readings(Path(sources), Path(artifacts), seed)
        seed = read(curator.POSITIONS_PATH)
        right, left = seed["placements"]["output.gi-0-left-side-string.emitter.3"], seed["placements"]["output.gi-1-right-side-string.emitter.3"]
        right["object"], left["object"] = left["object"], right["object"]
        with self.assertRaises(RuntimeError):
            curator.verify_gi_strings(Path(sources), seed)
        for name, key in (("output.gi-2-gofer-spotlight.emitter.3", "raw"), ("switch.matrix-51.sensor.2", "routed_hole")):
            seed = read(curator.POSITIONS_PATH)
            seed["placements"][name][key][0] += 200
            with self.assertRaises(RuntimeError, msg=name):
                curator.verify_readings(Path(sources), Path(artifacts), seed)
        folder = Path(artifacts) / "no-good-gofers-1997"
        for name, digest in curator.EVIDENCE_FOLDERS.items():
            manifest = folder / name / "manifest.json"
            self.assertEqual(digest, hashlib.sha256(manifest.read_bytes()).hexdigest(), name)
            for entry in read(manifest)["files"]:
                self.assertEqual(entry["sha256"], hashlib.sha256((folder / name / entry["path"]).read_bytes()).hexdigest(), entry["path"])
        self.assertGreater(drawing_callouts.verify_retained(curator.GEOMETRY.callouts, ROOT, None, Path(artifacts)), 3)

    def test_a_changed_file_in_the_newer_extraction_is_refused(self) -> None:
        import curate_no_good_gofers as curator

        with tempfile.TemporaryDirectory() as name:
            folder = Path(name) / curator.NEW_EXTRACTION_RELATIVE_PATH
            folder.mkdir(parents=True)
            (folder / "script.vbs").write_bytes(b"original")
            entry = {"path": "script.vbs", "size": 8, "sha256": hashlib.sha256(b"original").hexdigest()}
            (folder / "manifest.json").write_bytes(json.dumps({"files": [entry]}).encode("utf-8"))
            pinned = hashlib.sha256((folder / "manifest.json").read_bytes()).hexdigest()
            with unittest.mock.patch.object(curator, "NEW_MANIFEST_SHA256", pinned):
                self.assertEqual(1, curator.verify_newer_extraction(Path(name)))
                (folder / "script.vbs").write_bytes(b"modified")
                with self.assertRaises(RuntimeError):
                    curator.verify_newer_extraction(Path(name))
                (folder / "script.vbs").write_bytes(b"original")
                (folder / "extra.json").write_bytes(b"{}")
                with self.assertRaises(RuntimeError):
                    curator.verify_newer_extraction(Path(name))

    def test_gi_connectors_are_populated_in_the_transcribed_wiring_lists(self) -> None:
        excerpt = (ROOT / "evidence/excerpts/williams.no-good-gofers.1997/general-illumination.md").read_text(encoding="utf-8")
        expected = {
            0:("J106-7","J106-1"), 1:("J106-8","J106-2"),
            2:("J106-9 / J105-9","J106-3 / J105-3"), 3:("J105-10","J105-5"),
            4:("J105-11 / J104-1","J105-6 / J104-3"),
        }
        for address,(control,return_connection) in expected.items():
            self.assertEqual(control,self.gi[address]["wiring"]["control_connection"])
            self.assertEqual(return_connection,self.gi[address]["wiring"]["return_connection"])
            for pin in (control + " / " + return_connection).split(" / "):
                match = re.search(rf"^\| {re.escape(pin)} \| ([^|]+) \|",excerpt,re.MULTILINE)
                self.assertIsNotNone(match,pin)
                self.assertNotEqual("N/C",match.group(1).strip(),pin)

    def test_unfitted_driver_circuits_preserve_physical_wiring(self) -> None:
        expected = {22:("Q30","BLU-BLK"),23:("Q25","BLU-VIO"),36:("Q83","ORG-GRY")}
        for address,(transistor,wire) in expected.items():
            item = self.solenoids[address]
            self.assertEqual("coil",item["kind"])
            self.assertEqual("unused",item["availability"])
            self.assertEqual(transistor,item["wiring"]["driver_transistor"])
            self.assertEqual(wire,item["wiring"]["drive_wire"])
            self.assertIn("manual.williams.no-good-gofers.1997",item["provenance"]["source_refs"])

    def test_mechanisms_cover_the_author_relevant_custom_hardware(self) -> None:
        mechanisms = {item["id"]: item for item in self.definition["mechanisms"]}
        required = {"mechanism.trough", "mechanism.left-gofer-and-ramp", "mechanism.right-gofer-and-ramp", "mechanism.putt-out-and-underground-pass", "mechanism.slam-ramp", "mechanism.wheel-and-golf-cart", "mechanism.upper-right-flipper"}
        self.assertTrue(required <= set(mechanisms))
        device_ids = {item["id"] for item in self.definition["inputs"] + self.definition["outputs"]}
        for mechanism in mechanisms.values():
            self.assertTrue(mechanism["behavior"].strip())
            self.assertTrue(set(mechanism["actuators"] + mechanism["sensors"]) <= device_ids)

    def test_all_drivers_and_hashed_manual_excerpts_are_retained(self) -> None:
        self.assertEqual({"ngg_13", "ngg_p06", "ngg_10", "ngg_12"}, {item["id"] for item in self.definition["drivers"]})
        manual = next(source for source in self.definition["sources"] if source["id"] == "manual.williams.no-good-gofers.1997")
        self.assertEqual("736657e3a0d9c41faa5f6941e3d736ebfcbd66d2649af9dd9798d251df9cb58d", manual["sha256"])
        self.assertEqual(12, len(manual["excerpts"]))
        for excerpt in manual["excerpts"]:
            payload = ROOT / excerpt["path"]
            self.assertEqual(excerpt["sha256"], hashlib.sha256(payload.read_bytes()).hexdigest())
            self.assertTrue(excerpt["reviewed"])

    def test_curator_is_reproducible_without_external_roots(self) -> None:
        import curate_no_good_gofers as curator

        old = os.environ.pop("PINMAME_VPX_SOURCES_ROOT", None)
        try:
            curator.check(ROOT)
        finally:
            if old is not None:
                os.environ["PINMAME_VPX_SOURCES_ROOT"] = old
        self.assertEqual(DEFINITION_PATH.read_bytes(), SEED_PATH.read_bytes())


if __name__ == "__main__":
    unittest.main()

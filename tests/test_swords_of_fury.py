"""Determinism and fail-closed contracts for the Swords of Fury seed materializer."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import curate_swords_of_fury as curator
from build_external_evidence_manifest import check_manifest, write_manifest
from pinmame_game_defs.jsonio import canonical_bytes
from pinmame_game_defs.schema_validation import validate_against_schema


SEED_PATH = ROOT / curator.SEED_RELATIVE_PATH
KNOWLEDGE_SEED_PATH = ROOT / curator.KNOWLEDGE_SEED_RELATIVE_PATH
EVIDENCE_BINDING_PATH = ROOT / curator.EVIDENCE_BINDING_RELATIVE_PATH
KNOWLEDGE_PATH = ROOT / curator.KNOWLEDGE_RELATIVE_PATH
PARTIAL_PATH = ROOT / curator.PARTIAL_RELATIVE_PATH
AUTHOR_READY_PATH = ROOT / curator.AUTHOR_READY_RELATIVE_PATH
SPATIAL_REPORT_PATH = ROOT / curator.SPATIAL_REPORT_RELATIVE_PATH
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / curator.SPATIAL_REPORT_MARKDOWN_RELATIVE_PATH


def _digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_json(path: Path, value: dict) -> None:
	path.parent.mkdir(parents=True, exist_ok=True)
	path.write_bytes(canonical_bytes(value))


def _load_json(path: Path) -> dict:
	return json.loads(path.read_bytes())


def _bindings(definition: dict, collection: str, group: str) -> dict[int, dict]:
	return {
		item["binding"]["device"]: item
		for item in definition[collection]
		if item["binding"]["group"] == group
	}


def _copy_seed_inputs() -> tuple[tempfile.TemporaryDirectory[str], Path, Path]:
	"""Copy only authored seed inputs and their referenced repository excerpts into a temp root."""
	temporary = tempfile.TemporaryDirectory()
	root = Path(temporary.name)
	for relative in (curator.SEED_RELATIVE_PATH, curator.KNOWLEDGE_SEED_RELATIVE_PATH, curator.EVIDENCE_BINDING_RELATIVE_PATH, curator.REGISTER_SEED_RELATIVE_PATH, curator.CAMERA_SEED_RELATIVE_PATH, curator.MINI_CAMERA_SEED_RELATIVE_PATH, curator.CALLOUT_SEED_RELATIVE_PATH):
		destination = root / relative
		destination.parent.mkdir(parents=True, exist_ok=True)
		shutil.copyfile(ROOT / relative, destination)
	definition = _load_json(root / curator.SEED_RELATIVE_PATH)
	first_excerpt: Path | None = None
	for source in definition["sources"]:
		uri = source.get("uri", "")
		if uri.startswith(("evidence/", "tools/seeds/")):
			destination = root / uri
			destination.parent.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(ROOT / uri, destination)
		for excerpt in source.get("excerpts", []):
			for field in ("path", "image"):
				relative = excerpt.get(field)
				if relative is None:
					continue
				parts = PurePosixPath(relative).parts
				destination = root.joinpath(*parts)
				destination.parent.mkdir(parents=True, exist_ok=True)
				shutil.copyfile(ROOT.joinpath(*parts), destination)
				if field == "path" and first_excerpt is None:
					first_excerpt = destination
	if first_excerpt is None:
		raise AssertionError("Swords of Fury seed must declare an excerpt before mutation tests can run")
	return temporary, root, first_excerpt


def _external_register(vpx_root: Path, *, file_count_offset: int = 0) -> dict:
	table = vpx_root / "source-table.vpx"
	table.write_bytes(b"fixture table")
	extraction = vpx_root / "extracted"
	extraction.mkdir(exist_ok=True)
	(extraction / "script.vbs").write_bytes(b"fixture extraction")
	write_manifest(extraction, curator.EXTRACTION_GAME)
	manifest_path = extraction / "manifest.json"
	manifest = _load_json(manifest_path)
	return {
		"files": [{
			"root": "vpx",
			"path": "source-table.vpx",
			"size": table.stat().st_size,
			"sha256": _digest(table),
		}],
		"extraction": {
			"root": "vpx",
			"path": "extracted/manifest.json",
			"game": curator.EXTRACTION_GAME,
			"sha256": _digest(manifest_path),
			"file_count": len(manifest["files"]) + file_count_offset,
			"total_bytes": sum(entry["size"] for entry in manifest["files"]),
		},
	}


class SwordsOfFuryStaticContractTests(unittest.TestCase):
	def test_settled_controller_constants_do_not_depend_on_seed_availability(self) -> None:
		self.assertEqual("williams.swords-of-fury.1988", curator.MACHINE_ID)
		self.assertEqual(
			{"swrds_l1", "swrds_l2", "swrds_lg2", "swrds_rr1", "swrds_rr1b"},
			curator.DRIVER_IDS,
		)
		self.assertEqual(set(range(-7, -3)) | set(range(1, 65)) | set(range(81, 89)), curator.EXPECTED_SWITCH_BINDINGS)
		self.assertEqual(set(range(1, 65)), curator.EXPECTED_SOLENOID_BINDINGS)
		self.assertEqual(set(range(1, 65)), curator.EXPECTED_LAMP_BINDINGS)
		self.assertEqual("swrds_l2", curator.EXTRACTION_GAME)


class SwordsOfFuryExternalRegisterGuardTests(unittest.TestCase):
	def test_external_manifest_is_recomputed_over_every_retained_file(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			vpx_root = root / "vpx"
			vpx_root.mkdir()
			_write_json(root / curator.EVIDENCE_BINDING_RELATIVE_PATH, _external_register(vpx_root))
			curator.verify_retained(vpx_root, None, None, root=root)
			(vpx_root / "extracted" / "script.vbs").write_bytes(b"drifted extraction")
			with self.assertRaisesRegex(RuntimeError, "extraction content drifted"):
				curator.verify_retained(vpx_root, None, None, root=root)

	def test_external_register_rejects_a_pinned_source_digest_mismatch(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			vpx_root = root / "vpx"
			vpx_root.mkdir()
			_write_json(root / curator.EVIDENCE_BINDING_RELATIVE_PATH, _external_register(vpx_root))
			curator.verify_retained(vpx_root, None, None, root=root)
			(vpx_root / "source-table.vpx").write_bytes(b"changed table")
			with self.assertRaisesRegex(RuntimeError, "retained vpx evidence SHA-256 drifted"):
				curator.verify_retained(vpx_root, None, None, root=root)

	def test_external_register_rejects_traversal_drive_paths_and_manifest_count_drift(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			vpx_root = root / "vpx"
			vpx_root.mkdir()
			register = _external_register(vpx_root)
			register["files"][0]["path"] = "../outside.vpx"
			_write_json(root / curator.EVIDENCE_BINDING_RELATIVE_PATH, register)
			with self.assertRaisesRegex(RuntimeError, "safe relative POSIX"):
				curator.verify_retained(vpx_root, None, None, root=root)
			register["files"][0]["path"] = "C:/outside.vpx"
			_write_json(root / curator.EVIDENCE_BINDING_RELATIVE_PATH, register)
			with self.assertRaisesRegex(RuntimeError, "safe relative POSIX"):
				curator.verify_retained(vpx_root, None, None, root=root)
			_write_json(root / curator.EVIDENCE_BINDING_RELATIVE_PATH, _external_register(vpx_root, file_count_offset=1))
			with self.assertRaisesRegex(RuntimeError, "file count drifted"):
				curator.verify_retained(vpx_root, None, None, root=root)


@unittest.skipUnless(
	SEED_PATH.is_file() and KNOWLEDGE_SEED_PATH.is_file() and EVIDENCE_BINDING_PATH.is_file(),
	"Swords of Fury authored seed inputs are not present yet",
)
class SwordsOfFuryMaterializerMutationTests(unittest.TestCase):
	def test_repository_runtime_evidence_drift_fails_closed(self) -> None:
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			path = root / "tools/seeds/williams/swords-of-fury-runtime.json"
			path.write_bytes(path.read_bytes() + b"\n")
			with self.assertRaisesRegex(RuntimeError, "repository derived evidence SHA-256 drifted"):
				curator.generate(root)

	def test_regeneration_is_byte_deterministic_and_never_rewrites_the_seed(self) -> None:
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			seed_before = (root / curator.SEED_RELATIVE_PATH).read_bytes()
			first = curator.generate(root)
			first_definition = first.read_bytes()
			first_report = (root / curator.SPATIAL_REPORT_RELATIVE_PATH).read_bytes()
			curator.check(root)
			curator.generate(root)
			self.assertEqual(seed_before, (root / curator.SEED_RELATIVE_PATH).read_bytes())
			self.assertEqual(first_definition, first.read_bytes())
			self.assertEqual(first_report, (root / curator.SPATIAL_REPORT_RELATIVE_PATH).read_bytes())
			self.assertEqual(seed_before, first_definition)
			self.assertEqual(
				(root / curator.KNOWLEDGE_SEED_RELATIVE_PATH).read_bytes(),
				(root / curator.KNOWLEDGE_RELATIVE_PATH).read_bytes(),
			)

	def test_missing_or_drifting_seed_and_knowledge_fail_closed(self) -> None:
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			(root / curator.SEED_RELATIVE_PATH).unlink()
			with self.assertRaisesRegex(RuntimeError, "machine seed is missing"):
				curator.check(root)
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			(root / curator.KNOWLEDGE_SEED_RELATIVE_PATH).unlink()
			with self.assertRaisesRegex(RuntimeError, "knowledge seed is missing"):
				curator.generate(root)
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			curator.generate(root)
			definition = _load_json(root / curator.SEED_RELATIVE_PATH)
			definition["machine"]["name"] += " drift"
			_write_json(root / curator.SEED_RELATIVE_PATH, definition)
			with self.assertRaisesRegex(RuntimeError, "generated definition drifted"):
				curator.check(root)
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			curator.generate(root)
			knowledge_seed = root / curator.KNOWLEDGE_SEED_RELATIVE_PATH
			knowledge_seed.write_bytes(knowledge_seed.read_bytes() + b"\nseed drift\n")
			with self.assertRaisesRegex(RuntimeError, "knowledge note drifted"):
				curator.check(root)

	def test_missing_or_drifting_excerpt_fails_closed(self) -> None:
		temporary, root, excerpt = _copy_seed_inputs()
		with temporary:
			curator.generate(root)
			excerpt.unlink()
			with self.assertRaisesRegex(RuntimeError, "missing excerpt file|repository excerpt is missing"):
				curator.check(root)
		temporary, root, excerpt = _copy_seed_inputs()
		with temporary:
			curator.generate(root)
			excerpt.write_bytes(excerpt.read_bytes() + b"\nexcerpt drift\n")
			with self.assertRaisesRegex(RuntimeError, "excerpt.*SHA-256|excerpt.*sha256|excerpt.*hash|repository excerpt SHA-256 drifted"):
				curator.check(root)

	def test_a_partial_twin_or_an_author_ready_record_is_never_overwritten(self) -> None:
		temporary, root, _excerpt = _copy_seed_inputs()
		with temporary:
			self.assertEqual("author_ready", curator.build(root)["coverage"]["status"])
			for relative, status, message in (
				(curator.PARTIAL_RELATIVE_PATH, "author_ready", "stale opposing-status artifact"),
				(curator.AUTHOR_READY_RELATIVE_PATH, "partial", "author-ready Swords of Fury artifact"),
			):
				definition = _load_json(SEED_PATH)
				if status == "partial":
					definition["coverage"].update(status="partial", missing=["recreation_notes"])
				_write_json(root / curator.SEED_RELATIVE_PATH, definition)
				twin = root / relative
				twin.parent.mkdir(parents=True, exist_ok=True)
				twin.write_bytes(b"sentinel\n")
				with self.subTest(status=status), self.assertRaisesRegex(RuntimeError, message):
					curator.generate(root)
				self.assertEqual(b"sentinel\n", twin.read_bytes())
				twin.unlink()


@unittest.skipUnless(
	SEED_PATH.is_file() and KNOWLEDGE_SEED_PATH.is_file() and EVIDENCE_BINDING_PATH.is_file(),
	"Swords of Fury authored seed inputs are not present yet",
)
class SwordsOfFurySeededDefinitionTests(unittest.TestCase):
	def test_unused_physical_drivers_and_location_list_are_literal(self) -> None:
		for address in (3, 13):
			device = self.solenoids[address]
			self.assertEqual(("coil", "unused"), (device["kind"], device["availability"]))
			self.assertIn("unfitted", device["physical"]["location"])
			self.assertIn("driver_transistor", device["wiring"])
		for address in (8, 25):
			self.assertIn("location list explicitly prints (Not Used)", self.lamps[address]["physical"]["notes"])
		text = (ROOT / "evidence/excerpts/williams.swords-of-fury.1988/lamp-location-list.md").read_text(encoding="utf-8")
		rows = re.findall(r"^\| (\d+) \| (.*?) \|$", text, re.MULTILINE)
		self.assertEqual(list(range(1, 65)), [int(number) for number, _label in rows])
		self.assertEqual("(Not Used)", dict(rows)["8"])
		self.assertEqual("(Not Used)", dict(rows)["25"])
		knowledge = KNOWLEDGE_SEED_PATH.read_text(encoding="utf-8")
		self.assertIn("y0 rear/y1 apron", knowledge)
		self.assertEqual(5, (ROOT / "evidence/excerpts/williams.swords-of-fury.1988/switch-parts.md").read_text(encoding="utf-8").count("| p/o C-111844 |"))

	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = curator.build(ROOT)
		cls.switches = _bindings(cls.definition, "inputs", curator.SWITCH_GROUP)
		cls.dips = _bindings(cls.definition, "inputs", curator.DIP_GROUP)
		cls.solenoids = _bindings(cls.definition, "outputs", curator.SOLENOID_GROUP)
		cls.lamps = _bindings(cls.definition, "outputs", curator.LAMP_GROUP)

	def test_seeded_machine_matches_the_settled_identity_and_exact_address_contract(self) -> None:
		self.assertEqual("author_ready", self.definition["coverage"]["status"])
		self.assertEqual(
			{"id": curator.MACHINE_ID, "manufacturer": "Williams", "year": 1988},
			{key: self.definition["machine"][key] for key in ("id", "manufacturer", "year")},
		)
		self.assertEqual(curator.DRIVER_IDS, {driver["id"] for driver in self.definition["drivers"]})
		self.assertEqual("pinmame.system-11", self.definition["controller"]["platform"])
		self.assertEqual("0x100", self.definition["controller"]["hardware_generation"])
		self.assertEqual(curator.EXPECTED_SWITCH_BINDINGS, set(self.switches))
		self.assertEqual({0}, set(self.dips))
		self.assertEqual("dip_switch", self.dips[0]["kind"])
		self.assertEqual(len(curator.EXPECTED_SWITCH_BINDINGS) + 1, len(self.definition["inputs"]))
		self.assertEqual(curator.EXPECTED_SOLENOID_BINDINGS, set(self.solenoids))
		self.assertEqual(curator.EXPECTED_LAMP_BINDINGS, set(self.lamps))
		self.assertEqual(128, len(self.definition["outputs"]))
		self.assertNotIn(curator.GI_GROUP, {item["binding"]["group"] for item in self.definition["outputs"]})
		self.assertTrue(any(
			source.get("kind") in {"pinmame_catalog", "pinmame_core"} and source.get("revision") == curator.PINMAME_REVISION
			for source in self.definition["sources"]
		))

	def test_flipper_copies_and_synthetic_outputs_follow_their_bindings_not_device_ids(self) -> None:
		pairs = {
			(item["source"], item["destination"])
			for item in self.definition["relationships"]
			if item["kind"] == "direct"
		}
		for source_address, matrix_address in ((84, 58), (82, 60)):
			with self.subTest(source_address=source_address):
				self.assertEqual("used", self.switches[source_address]["availability"])
				self.assertIn((self.switches[source_address]["id"], self.switches[matrix_address]["id"]), pairs)
		for address in (46, 47):
			self.assertEqual("virtual", self.solenoids[address]["kind"])
			self.assertNotEqual("flasher", self.solenoids[address]["kind"])

	def test_factory_lamp_and_gi_semantics_are_preserved_by_binding(self) -> None:
		gi_relay = self.solenoids[10]
		self.assertEqual("gi", gi_relay["kind"])
		gi_notes = gi_relay["physical"]["notes"].casefold()
		self.assertEqual(21, gi_relay["physical"]["quantity"])
		bulbs = {point["id"]: point["provenance"]["status"] for point in gi_relay["spatial"]["placements"]}
		self.assertEqual(21, len(bulbs))
		self.assertEqual({"validated"}, set(bulbs.values()))
		self.assertEqual(2, self.solenoids[9]["physical"]["quantity"])
		self.assertIn("playfield", self.solenoids[9]["physical"]["location"])
		self.assertNotEqual("not_applicable", self.solenoids[9].get("spatial", {}).get("status"))
		for lamp in self.lamps.values():
			if lamp.get("spatial", {}).get("placements"):
				self.assertEqual("validated", lamp["spatial"]["status"])
		self.assertIn("playfield", gi_notes)
		self.assertIn("backbox", gi_notes)
		for address in curator.MIXED_LOCATION_LAMPS:
			with self.subTest(address=address):
				self.assertEqual(2, self.lamps[address]["physical"]["quantity"])
		for address in curator.BACKBOX_ONLY_LAMPS:
			with self.subTest(address=address):
				self.assertEqual(("not_applicable", "cabinet_or_service"), (self.lamps[address]["spatial"]["status"], self.lamps[address]["spatial"]["reason"]))
		for address in curator.PRINTED_BLANK_LAMPS:
			with self.subTest(address=address):
				lamp = self.lamps[address]
				self.assertEqual("unused", lamp["availability"])
				text = " ".join((lamp["label"], lamp.get("physical", {}).get("notes", ""))).casefold()
				self.assertIn("blank", text)

	def test_every_position_is_confirmed(self) -> None:
		self.assertEqual([], self.definition["coverage"]["missing"])
		self.assertEqual({"validated"}, {
			point["provenance"]["status"]
			for collection in ("inputs", "outputs")
			for device in self.definition[collection]
			for point in device.get("spatial", {}).get("placements", [])
		})

	def test_table_objects_that_stand_elsewhere_are_put_right(self) -> None:
		point = lambda device: (device["spatial"]["placements"][0]["x"], device["spatial"]["placements"][0]["y"])
		self.assertEqual(point(self.switches[61]), point(self.switches[62]), "one gate carries both loop switches")
		self.assertGreater(point(self.switches[61])[0], 0.6, "the gate hangs over the right leg")
		self.assertLess(point(self.lamps[38])[1], point(self.lamps[39])[1], "3X is the rear insert of the pair")
		for address in (37, 40):
			self.assertNotEqual((0.0, 0.0), point(self.switches[address]))
		# Balls at rest touch: 13 and 11 stand two balls of 50 table units apart.
		(ax, ay), (bx, by) = point(self.switches[13]), point(self.switches[11])
		self.assertAlmostEqual(100, ((ax - bx) ** 2 * 952.9412 ** 2 + (ay - by) ** 2 * 1976.471 ** 2) ** 0.5, delta=5)

	def test_a_camera_confirms_only_parts_that_were_read_twice_and_hold(self) -> None:
		photo = curator.measure(self.definition, ROOT)["photo_measurement"]
		self.assertEqual({
			"red lamp rear", "red lamp middle", "red lamp front", "rear rail plate", "front rail plate", "centre ramp wire", "tunnel gate",
			"hanging sign", "tunnel flash bulb", "tunnel lamp", "bulb rear", "bulb middle", "bulb front",
		}, set(photo["stability"]))
		self.assertTrue(all(item["holds"] and item["farthest"] <= 0.03 for item in photo["stability"].values()))
		self.assertEqual({f"face {number}" for number in range(1, 6)} | {"loop gate", "rear flash socket"}, set(photo["cameras"]["parts"]) - set(photo["stability"]))
		cameras = _load_json(ROOT / curator.CAMERA_SEED_RELATIVE_PATH)
		cameras["parts"]["tunnel flash bulb"]["second_reads"]["open-ramps-side"][0] += 250
		with mock.patch.object(curator, "_read_json", side_effect=lambda path, label, real=curator._read_json: (cameras, b"") if label == "photo camera seed" else real(path, label)):
			with self.assertRaisesRegex(RuntimeError, "solenoid-32.baked-glow is validated, but the measurements do not confirm it"):
				curator.measure(self.definition, ROOT)

	def test_optional_score_board_contact_is_open_at_rest(self) -> None:
		self.assertIs(False, self.switches[2]["normally_closed"])
		self.assertEqual(("optional", "validated"), (self.switches[2]["availability"], self.switches[2]["provenance"]["status"]))
		self.assertEqual("not_applicable", self.switches[9]["spatial"]["status"])

	def test_measurements_refuse_a_moved_or_overclaimed_placement(self) -> None:
		curator.measure(self.definition, ROOT)
		def changed(address: int, collection: dict[int, dict], change, index: int = 0) -> dict:
			definition = json.loads(json.dumps(self.definition))
			wanted = collection[address]["id"]
			device = next(item for item in definition["inputs"] + definition["outputs"] if item["id"] == wanted)
			change(device["spatial"]["placements"][index])
			return definition
		moved = lambda point: point.update(x=round(point["x"] + 0.004, 6))
		unclaimed = lambda point: point["provenance"].update(status="observed")
		for label, definition in (
			("flash lamp 25 moved", changed(25, self.solenoids, moved)),
			("raised lamp 37 moved", changed(37, self.lamps, moved)),
			("G.I. bulb moved", changed(10, self.solenoids, moved)),
			("switch 61 moved off the gate", changed(61, self.switches, moved)),
			("trough switch 13 moved", changed(13, self.switches, moved)),
			("tube switch 15 moved", changed(15, self.switches, moved)),
			("flash lamp 32 moved", changed(32, self.solenoids, moved)),
			("mini-playfield bulb moved", changed(10, self.solenoids, moved, -1)),
			("switch 38 unclaimed", changed(38, self.switches, unclaimed)),
		):
			with self.subTest(label=label), self.assertRaisesRegex(RuntimeError, "disagree with their measurements"):
				curator.measure(definition, ROOT)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional retained review artifacts are absent")
	def test_only_a_loop_pass_that_meets_62_first_collects_the_right_award(self) -> None:
		from verify_swords_of_fury_runtime import SEGMENT_16

		run = _load_json(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / curator.MACHINE_ID / "runtime-research/runs/l2-loop-order.json")
		self.assertEqual(("swrds_l2", None), (run["game"], run["failure"]))
		ends = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
		start = ends["settle before the loop shots"]["time_s"]
		found = []
		for number in range(1, 8):
			first = next(label for label in ends if label.startswith(f"loop pass {number} first"))
			last = ends[f"after loop pass {number}"]
			self.assertEqual({53, 56}, {lamp for lamp in last["active_lamps"] if 53 <= lamp <= 56})
			words = "".join(
				"".join(SEGMENT_16.get(segment, "?") for segment in event.get("segments") or [])
				for event in run["events"] if event["event"] == "display" and start < event["time_s"] <= last["time_s"]
			)
			found.append((int(first.split()[-1]), "OGRES" in words))
			start = last["time_s"]
		self.assertEqual([(61, False), (61, False), (62, True), (62, True), (62, True), (61, False), (61, False)], found)

		# One closure alone decides as well, and of two the first one does.
		run = _load_json(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / curator.MACHINE_ID / "loop-single-closures/l2-loop-single-closures.json")
		self.assertEqual(("swrds_l2", None), (run["game"], run["failure"]))
		ends = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
		start, found = ends["settle before the loop shots"]["time_s"], []
		for label, last in ends.items():
			if label.startswith("after pass"):
				words = "".join(
					"".join(SEGMENT_16.get(segment, "?") for segment in event.get("segments") or [])
					for event in run["events"] if event["event"] == "display" and start < event["time_s"] <= last["time_s"]
				)
				found.append((label.split("(")[1].rstrip(")"), "OGRES" in words))
				start = last["time_s"]
		self.assertEqual([("61", False), ("62", True), ("61", False), ("62", True), ("62", True), ("61", False), ("62+61", True), ("61+62", False)], found)

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT") and os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional retained manuals and photographs are absent")
	def test_measured_images_are_the_retained_ones(self) -> None:
		import drawing_callouts

		manuals, review = Path(os.environ["PINMAME_MANUALS_ROOT"]), Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		register, cameras, mini, callouts = (_load_json(ROOT / path) for path in (curator.REGISTER_SEED_RELATIVE_PATH, curator.CAMERA_SEED_RELATIVE_PATH, curator.MINI_CAMERA_SEED_RELATIVE_PATH, curator.CALLOUT_SEED_RELATIVE_PATH))
		self.assertGreater(drawing_callouts.verify_retained(callouts, ROOT, manuals, review), 3)
		for item in (*register["pages"].values(), *cameras["photos"].values(), *mini["photos"].values(), *mini["other_machines"].values()):
			self.assertEqual(item["image"]["sha256"], _digest(review / item["image"]["path"]))

	def test_source_excerpt_hashes_and_optional_images_are_exact(self) -> None:
		checked = 0
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				checked += 1
				path = ROOT.joinpath(*PurePosixPath(excerpt["path"]).parts)
				self.assertEqual(excerpt["sha256"], _digest(path), excerpt["id"])
				if "image" in excerpt:
					image = ROOT.joinpath(*PurePosixPath(excerpt["image"]).parts)
					self.assertEqual(excerpt["image_sha256"], _digest(image), excerpt["id"])
		self.assertGreater(checked, 0)

	def test_generated_definition_and_spatial_reports_are_exact_seed_projections(self) -> None:
		self.assertFalse(PARTIAL_PATH.exists(), "an author-ready Swords of Fury record must not retain a partial twin")
		self.assertEqual(SEED_PATH.read_bytes(), AUTHOR_READY_PATH.read_bytes())
		self.assertEqual(KNOWLEDGE_SEED_PATH.read_bytes(), KNOWLEDGE_PATH.read_bytes())
		curator.check(ROOT)
		report = curator.build_spatial_report(self.definition)
		self.assertEqual([], validate_against_schema(report, ROOT / "schemas/spatial-report.schema.json", "Swords of Fury report"))
		self.assertEqual(canonical_bytes(report), SPATIAL_REPORT_PATH.read_bytes())
		self.assertEqual(curator.render_spatial_report(report).encode("utf-8"), SPATIAL_REPORT_MARKDOWN_PATH.read_bytes())
		self.assertEqual(hashlib.sha256(SEED_PATH.read_bytes()).hexdigest(), report["definition_sha256"])
		self.assertEqual(_load_json(EVIDENCE_BINDING_PATH), report["external_evidence"])
		self.assertEqual("pinmame-spatial-audit", report["format"])
		self.assertEqual([], report["promotion_decision"]["missing"])

	def test_spatial_report_preserves_all_seeded_placements_including_displays(self) -> None:
		report = curator.build_spatial_report(self.definition)
		expected = {
			(collection, device["id"], placement["id"])
			for collection in ("inputs", "outputs", "displays")
			for device in self.definition[collection]
			for placement in device.get("spatial", {}).get("placements", [])
		}
		actual = {
			(device["collection"], device["id"], placement["id"])
			for device in report["located_devices"]
			for placement in device["spatial"]["placements"]
		}
		self.assertEqual(expected, actual)
		expected_missing = {
			(collection, device["id"])
			for collection in ("inputs", "outputs", "displays")
			for device in self.definition[collection]
			if not isinstance(device.get("spatial"), dict)
		}
		self.assertEqual(expected_missing, {(device["collection"], device["id"]) for device in report["missing_spatial_records"]})
		expected_unknown = {
			(collection, device["id"], tuple(curator._unknown_reasons(device)))
			for collection in ("inputs", "outputs", "displays")
			for device in self.definition[collection]
			if curator._unknown_reasons(device)
		}
		self.assertEqual(expected_unknown, {
			(device["collection"], device["id"], tuple(device["unknown_fields"])) for device in report["unknown_records"]
		})
		self.assertEqual("left=0, right=1 in player view", report["coordinate_convention"]["x"])
		self.assertEqual("rear=0, front=1 in player view", report["coordinate_convention"]["y"])


@unittest.skipUnless(
	EVIDENCE_BINDING_PATH.is_file()
	and os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	and os.environ.get("PINMAME_MANUALS_ROOT")
	and os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"),
	"Swords of Fury external evidence register or roots are not configured",
)
class SwordsOfFuryRetainedEvidenceTests(unittest.TestCase):
	def test_external_evidence_register_recomputes_source_hashes_and_manifest_metadata(self) -> None:
		roots = {
			"vpx": Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]),
			"manuals": Path(os.environ["PINMAME_MANUALS_ROOT"]),
			"review": Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]),
		}
		curator.verify_retained(roots["vpx"], roots["manuals"], roots["review"])
		register = _load_json(EVIDENCE_BINDING_PATH)
		for entry in register["files"]:
			path = curator._external_file(roots[entry["root"]], entry["path"], "test retained evidence")
			self.assertEqual(entry["size"], path.stat().st_size)
			self.assertEqual(entry["sha256"], _digest(path))
		extraction = register["extraction"]
		manifest_path = curator._external_file(roots[extraction["root"]], extraction["path"], "test extraction manifest")
		self.assertEqual(extraction["sha256"], _digest(manifest_path))
		self.assertEqual(extraction["sha256"], check_manifest(manifest_path.parent, curator.EXTRACTION_GAME))
		manifest = _load_json(manifest_path)
		self.assertEqual(extraction["file_count"], len(manifest["files"]))
		self.assertEqual(extraction["total_bytes"], sum(item["size"] for item in manifest["files"]))


if __name__ == "__main__":
	unittest.main()

"""Fail-closed tests for the Gottlieb Gladiators (1993) definition.

Each test pins one fact against the evidence that decided it: the ROM's own Lamp Matrix, Relay & Solenoid and Switch
Matrix tests for names and addresses, pinned PinMAME's gts3.c and gts3games.c for the numbering and the flipper copy,
and the known-working script for bindings. A regression names the fact that broke.
"""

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

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))

import curate_gladiators  # noqa: E402
import gladiators_register  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

DEFINITION_PATH = ROOT / "machines" / "partial" / "gottlieb" / "gladiators-1993.json"
KNOWLEDGE_PATH = ROOT / "knowledge" / "gottlieb" / "gladiators-1993.md"
PROFILE_PATH = ROOT / "controllers" / "pinmame" / "gts3.json"
EXCERPTS = ROOT / "evidence" / "excerpts" / "gottlieb.gladiators.1993"
MATRIX = {column * 10 + row for column in range(12) for row in range(8)}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def note_pairs(note: str, marker: str = "Address = name: ") -> dict[str, str]:
	"""Parse the "a = b; c = d." list a run note ends with."""
	body = note.split(marker, 1)[1].split(". No SWITCH line", 1)[0].rstrip(".")
	pairs = {}
	for item in body.split("; "):
		key, _, value = item.partition(" = ")
		pairs[key] = value
	return pairs


def allowed(rules: list[dict]) -> set[int]:
	values: set[int] = set()
	for rule in rules:
		values |= set(rule["values"]) if "values" in rule else set(range(rule["minimum"], rule["maximum"] + 1))
	return values


class GladiatorsDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION_PATH)
		cls.switches = {i["binding"]["device"]: i for i in cls.definition["inputs"]}
		cls.solenoids = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {o["binding"]["device"]: o for o in cls.definition["outputs"] if o["binding"]["group"] == "pinmame.output.lamp"}
		cls.runtime = load(curate_gladiators.RUNTIME_EVIDENCE_PATH)
		cls.runs = cls.runtime["runtime"]["observations"]["runs"]
		cls.named = cls.runtime["runtime"]["observations"]["named_output_addresses"]
		cls.profile = load(PROFILE_PATH)
		cls.card = load(curate_gladiators.CARD_SEED_PATH)
		cls.photo_seed, cls.photo_result = curate_gladiators.measured()
		cls.measured = gladiators_register.places(cls.photo_result)

	def test_curator_reproduces_every_artifact(self) -> None:
		curate_gladiators.check(ROOT)

	def test_definition_validates_and_keeps_only_spatial_open(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual([], self.definition["conflicts"])
		self.assertEqual({"platform": "pinmame.gts3", "hardware_generation": "0x20000000000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		self.assertEqual((1011, "737", "G4P9q-MLnOY"), (self.definition["machine"]["ipdb_id"], self.definition["machine"]["model_number"], self.definition["machine"]["opdb_id"]))

	def test_single_driver_is_claimed_and_identical(self) -> None:
		self.assertEqual(["gladiatr"], [d["id"] for d in self.definition["drivers"]])
		self.assertEqual("identical", self.definition["drivers"][0]["physical_compatibility"])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		claimed = {d["id"] for d in catalog["drivers"] if d.get("machine_id") == curate_gladiators.MACHINE_ID}
		self.assertEqual({"gladiatr"}, claimed)
		self.assertIn("Game #737", self.runs["nvram-init"]["note"])

	def test_every_profile_address_is_enumerated_once_and_there_is_no_aux_board(self) -> None:
		groups = {group["id"]: allowed(group["address_rules"]) for group in self.profile["groups"]}
		self.assertEqual(groups["pinmame.input.switch"], set(self.switches))
		self.assertEqual(groups["pinmame.output.solenoid"], set(self.solenoids))
		# hw.lampCol = 4: the profile's auxiliary lamps 120-127 do not exist on this machine.
		self.assertEqual(groups["pinmame.output.lamp"] - set(range(120, 128)), set(self.lamps))
		self.assertEqual(MATRIX, set(self.lamps))
		self.assertEqual(set(range(1, 33)) | set(range(45, 49)), set(self.solenoids))

	def test_coil_names_follow_the_rom_relay_and_solenoid_test(self) -> None:
		seen = 0
		for key, address in self.named.items():
			match = re.fullmatch(r"solenoid-(\d+)-(.+)", key)
			if not match:
				continue
			seen += 1
			driver, name = int(match.group(1)), match.group(2)
			self.assertEqual(driver + 1, address)
			self.assertEqual(curate_gladiators.slug(curate_gladiators.ROM_COIL_NAMES[address]), name)
			self.assertIn(f"\"{curate_gladiators.ROM_COIL_NAMES[address]}\"", self.solenoids[address]["physical"]["notes"])
		self.assertEqual(32, seen)
		# The walk fires drivers 0-31 and then wraps back to driver 0; no driver is NOT USED.
		self.assertEqual(list(range(1, 33)) + [1], self.runs["solenoids"]["ordered_solenoid_on_sequence"])
		self.assertEqual({27}, {a for a, o in self.solenoids.items() if o["availability"] != "used"})

	def test_lamp_names_follow_the_lamp_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["lamp-matrix"]["note"])
		self.assertEqual({str(address) for address in MATRIX}, set(pairs))
		for address in MATRIX:
			name = pairs[str(address)]
			with self.subTest(address=address):
				if name == "(NOT USED)":
					self.assertEqual("unused", self.lamps[address]["availability"])
				else:
					self.assertEqual(curate_gladiators.ROM_LAMP_NAMES[address], name)
					self.assertEqual("used", self.lamps[address]["availability"])
		self.assertEqual({80, 90, 110, 111}, {a for a, o in self.lamps.items() if o["availability"] == "unused"})

	def test_switch_names_follow_the_switch_matrix_test(self) -> None:
		pairs = note_pairs(self.runs["switch-matrix"]["note"])
		expected = MATRIX - {4}
		self.assertEqual({str(address) for address in expected}, set(pairs))
		for address in expected:
			name = pairs[str(address)]
			with self.subTest(address=address):
				if name == "(NOT USED)":
					self.assertEqual("unused", self.switches[address]["availability"])
				else:
					self.assertEqual(curate_gladiators.ROM_SWITCH_NAMES[address], name)
					self.assertEqual("used", self.switches[address]["availability"])
		self.assertIn("ALL SWITCHES OPEN", self.runs["switch-matrix"]["note"])

	def test_every_fitted_physical_switch_is_normally_open(self) -> None:
		for address, device in self.switches.items():
			if device["kind"] == "switch" and device["availability"] in ("used", "optional"):
				with self.subTest(address=address):
					self.assertIs(False, device.get("normally_closed"))

	def test_flipper_buttons_are_copied_into_82_and_83(self) -> None:
		relationships = {(r["source"], r["destination"]) for r in self.definition["relationships"]}
		self.assertEqual({("switch.flipper-column-141", "switch.matrix-83"), ("switch.flipper-column-143", "switch.matrix-82")}, relationships)
		for address in (82, 83):
			self.assertIn("cannot be driven directly", self.switches[address]["physical"]["notes"])
		self.assertEqual({141, 143}, {a for a in range(140, 148) if self.switches[a]["availability"] == "used"})
		self.assertEqual((82, 83), curate_gladiators.FLIP_SWNO)
		# Only the right button was pressed while the Relay & Solenoid Test held 32 on.
		seen = set(self.runtime["runtime"]["observations"]["solenoid_addresses_seen"])
		self.assertEqual({45, 46}, seen & {45, 46, 47, 48})

	def test_relays_flashers_and_led_lamps_follow_pinmame(self) -> None:
		self.assertEqual({23, 26, 31, 32}, {a for a, o in self.solenoids.items() if o["kind"] == "relay"})
		self.assertEqual("motor", self.solenoids[25]["kind"])
		self.assertEqual(set(curate_gladiators.FLASHER_SOLENOIDS), {a for a, o in self.solenoids.items() if o["kind"] == "flasher"})
		self.assertEqual({8, 9, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24}, set(curate_gladiators.FLASHER_SOLENOIDS))
		self.assertEqual(set(range(2, 8)) | set(range(12, 18)) | set(range(94, 98)), set(curate_gladiators.LED_LAMPS))
		for address in curate_gladiators.LED_LAMPS:
			self.assertIn("strobed LED", self.lamps[address]["physical"]["notes"])

	def test_placements_are_in_range_and_only_the_light_strip_is_omitted(self) -> None:
		placements = [
			placement for collection in ("inputs", "outputs") for device in self.definition[collection]
			for placement in (device.get("spatial") or {}).get("placements", [])
		]
		self.assertEqual(153, len(placements))
		self.assertEqual(len(placements), len({placement["id"] for placement in placements}))
		for placement in placements:
			with self.subTest(placement=placement["id"]):
				checked = placement["id"] in self.card["checks"]
				measured = self.measured.get(placement["id"])
				self.assertEqual("validated" if checked or measured else "observed", placement["provenance"]["status"])
				self.assertFalse(checked and measured)
				self.assertEqual(bool(measured), curate_gladiators.MEASURED_SOURCE in placement["provenance"]["source_refs"])
				if measured:
					self.assertEqual((measured["x"], measured["y"]), (placement["x"], placement["y"]))
				self.assertEqual(checked, curate_gladiators.SWITCH_CARD_SOURCE in placement["provenance"]["source_refs"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1)
		omitted = sorted(
			device["binding"]["device"] for device in self.definition["inputs"] + self.definition["outputs"] if "spatial" not in device
		)
		self.assertEqual([19, 20, 21], omitted)
		for address in (8, 9, 22, 24):
			self.assertEqual("not_applicable", self.solenoids[address]["spatial"]["status"])
			self.assertEqual("backbox", self.solenoids[address]["physical"]["location"])
		self.assertEqual("not_applicable", self.lamps[112]["spatial"]["status"])
		self.assertEqual(19, len(self.solenoids[31]["spatial"]["placements"]))
		self.assertNotIn("quantity", self.solenoids[31])

	def test_placements_follow_the_bound_objects(self) -> None:
		def xy(device):
			(placement,) = device["spatial"]["placements"]
			return (placement["x"], placement["y"])

		self.assertEqual((0.902311, 0.077706), xy(self.switches[100]))  # trigger sw100 at the top of the shooter lane
		self.assertEqual((0.941176, 0.862627), xy(self.switches[24]))
		self.assertEqual(xy(self.switches[31]), xy(self.solenoids[6]))
		self.assertEqual(xy(self.switches[30]), xy(self.solenoids[23]))
		self.assertEqual(curate_gladiators.norm(*curate_gladiators.MESH_POINTS["LEDR84"]), xy(self.lamps[84]))
		self.assertEqual(curate_gladiators.norm(78.5, 1886.0), xy(self.lamps[2]))
		self.assertEqual("emitter", self.solenoids[14]["spatial"]["placements"][0]["role"])
		self.assertEqual("effect", self.solenoids[13]["spatial"]["placements"][0]["role"])

	def test_the_card_confirms_the_inserts_and_the_parts_it_draws(self) -> None:
		checked = set(self.card["checks"])
		self.assertEqual(97, len(checked))
		lamps = {address for address, lamp in self.lamps.items() if f"lamp.matrix-{address}.emitter" in checked}
		placed = {address for address, lamp in self.lamps.items() if lamp["spatial"]["status"] != "not_applicable"}
		self.assertEqual({27, 30, 31, 32, 37, 94, 95, 96, 97}, placed - lamps)
		switches = {address for address in self.switches if f"switch.matrix-{address}.sensor" in checked}
		self.assertEqual({12, 13, 14, 20, 22, 24, 31, 92, 93, 94, 102, 103}, switches)
		coils = {address for address, coil in self.solenoids.items() if coil.get("spatial", {}).get("status") == "validated"}
		self.assertEqual({3, 4, 5, 6, 10, 11, 12, 14, 15, 16, 17, 18}, coils)

	def test_the_photographs_settle_these_parts_and_no_more(self) -> None:
		self.assertEqual(33, len(self.measured))
		bulbs = {int(name.rsplit(".", 1)[1]) for name in self.measured if name.startswith("device.tilt-relay-t.")}
		self.assertEqual(set(range(1, 14)) | {16}, bulbs)
		self.assertEqual("observed", self.solenoids[31]["spatial"]["status"])
		self.assertEqual({15, 23, 25, 32, 33, 35, 95, 104}, {int(name.split("-")[1].split(".")[0]) for name in self.measured if name.startswith("switch.")})
		self.assertEqual({27, 30, 31, 32, 37, 95, 96, 97}, {int(name.split("-")[1].split(".")[0]) for name in self.measured if name.startswith("lamp.")})
		open_ids = {
			placement["id"] for device in self.definition["inputs"] + self.definition["outputs"]
			for placement in (device.get("spatial") or {}).get("placements", []) if placement["provenance"]["status"] == "observed"
		}
		self.assertEqual({
			*(f"switch.matrix-{address}.sensor" for address in (10, 11, 21, 30, 80, 81, 90, 91, 100, 101)),
			*(f"device.tilt-relay-t.emitter.{number}" for number in (14, 15, 17, 18, 19)), "lamp.matrix-94.emitter",
			"device.top-left-pop-bumper.effect", "device.top-right-pop-bumper.effect", "device.top-hole-kicker.effect", "device.plunger-gate.effect",
			"device.ramp-motor-relay-b.effect", "device.ball-release.effect", "device.outhole-kicker.effect",
		}, open_ids)

	def test_parts_beyond_the_controls_rest_on_two_machines(self) -> None:
		pages = self.photo_seed["pages"]
		beyond = {name for name, item in self.photo_result["positions"].items() if not item["enclosed"]}
		self.assertEqual({
			"device.tilt-relay-t.emitter.5", "device.tilt-relay-t.emitter.9", "device.tilt-relay-t.emitter.13", "device.spinner-flasher.emitter",
			"lamp.matrix-30.emitter", "lamp.matrix-31.emitter", "lamp.matrix-32.emitter", "switch.matrix-33.sensor",
		}, beyond)
		for name in beyond:
			claim = self.photo_result["positions"][name]["extrapolation"]
			self.assertEqual(2, len({pages[key]["board"] for key in claim["pages"]}), name)
			self.assertLessEqual(claim["disagreement"], 0.02)

	def test_the_photograph_register_refuses_moved_reads(self) -> None:
		dome = curate_gladiators.norm(*curate_gladiators.object_point("fl14"))
		cameras = gladiators_register.load(gladiators_register.CAMERAS)

		def refused(change, message: str, where: tuple[float, float] = dome) -> None:
			seed, photos = copy.deepcopy(self.photo_seed), copy.deepcopy(cameras)
			change(seed, photos)
			with self.assertRaisesRegex(ValueError, message):
				gladiators_register.measure(seed, photos, where)

		def shift(reads: dict, name: str, pixels: float) -> None:
			read = reads[name]["pixel"] if isinstance(reads[name], dict) else reads[name]
			read[0] += pixels

		refused(lambda seed, _: shift(seed["pages"]["underside-ce"]["reads"], "blade-33", 60), "matrix-33")
		refused(lambda seed, _: seed["positions"]["lamp.matrix-31.emitter"].pop("extrapolation"), "matrix-31")
		refused(lambda _, photos: shift(photos["photos"]["top-gl"]["reads"], "drop-2-top", 80), "drop-2")
		refused(lambda _, photos: photos["parts"].pop("spot-95"), "spot-95|listed parts")
		refused(lambda _, photos: photos["parts"]["dome-star-14"]["reads"].update({"top-tk": "dome-star-14"}), "washed-out")
		refused(lambda *_: None, "dome-star-14|miss the dome", (dome[0] + 0.05, dome[1]))

	def test_the_raised_parts_hold_with_other_lenses(self) -> None:
		dome = curate_gladiators.norm(*curate_gladiators.object_point("fl14"))
		moved = gladiators_register.stability(self.photo_seed, gladiators_register.load(gladiators_register.CAMERAS), dome)
		self.assertEqual(gladiators_register.MOVED, moved)

	def test_each_switch_part_on_the_card_carries_that_switch_number(self) -> None:
		for name, check in self.card["checks"].items():
			if name.startswith("switch.matrix-"):
				address = int(name.split("-")[1].split(".")[0])
				printed = self.card["switches"][check["switch"]]["label"].removeprefix("SW ")
				self.assertEqual(address, 100 + int(printed[1:]) if printed.startswith("A") else int(printed))
		coils = {
			"device.bottom-pop-bumper.effect": "SW 12", "device.left-kicking-target-coil.effect": "SW 13",
			"device.right-kicking-target-coil.effect": "SW 14", "device.left-hole-kicker.effect": "SW 31",
			"device.center-upkicker-coil.effect": "SW 22",
		}
		for name, label in coils.items():
			self.assertEqual(label, self.card["switches"][self.card["checks"][name]["switch"]]["label"])

	def test_the_card_check_refuses_moved_swapped_and_missing_reads(self) -> None:
		def refused(change, message: str) -> None:
			seed, definition = copy.deepcopy(self.card), copy.deepcopy(self.definition)
			change(seed, definition)
			with self.assertRaisesRegex(RuntimeError, message):
				curate_gladiators.apply_card(definition, seed)

		def move_table_lamp(seed, definition):
			lamp = next(o for o in definition["outputs"] if o["id"] == "lamp.matrix-43")
			lamp["spatial"]["placements"][0]["x"] += 0.03

		def swap_neighbours(seed, definition):
			checks = seed["checks"]
			checks["lamp.matrix-23.emitter"], checks["lamp.matrix-24.emitter"] = checks["lamp.matrix-24.emitter"], checks["lamp.matrix-23.emitter"]

		def share_an_outline(seed, definition):
			seed["checks"]["lamp.matrix-23.emitter"] = dict(seed["checks"]["lamp.matrix-24.emitter"])

		def share_a_dome(seed, definition):
			domes = sorted(name for name, check in seed["checks"].items() if "part" in check)
			seed["checks"][domes[0]] = dict(seed["checks"][domes[1]])

		def move_a_switch_read(seed, definition):
			seed["switches"][seed["checks"]["switch.matrix-31.sensor"]["switch"]]["part_centre"][0] += 20

		refused(move_table_lamp, "lamp.matrix-43|not its nearest")
		refused(swap_neighbours, "not its nearest")
		refused(share_a_dome, "one drawn dome")
		refused(share_an_outline, "one drawn insert")
		refused(move_a_switch_read, "matrix-31|left-hole")
		refused(lambda seed, _: seed["checks"].pop("lamp.matrix-0.emitter"), "96 checks")
		refused(lambda seed, _: seed["image"].update(sha256="ab" * 32), "retained switch card")
		refused(lambda seed, _: seed.update(limit=0.5), "retained switch card")

	def test_coils_follow_the_fuse_card(self) -> None:
		rows = {}
		for line in (EXCERPTS / "playboard-fuse-card.md").read_text(encoding="utf-8").splitlines():
			cells = [cell.strip() for cell in line.strip("|").split("|")]
			if len(cells) == 6 and (match := re.fullmatch(r"(.+)\(Q(\d+)\)", cells[3])):
				rows[int(match.group(2))] = (match.group(1), cells[4].split("(")[0])
		self.assertEqual(rows, {address: (usage, coil) for address, (_, usage, coil) in curate_gladiators.FUSE_CARD.items()})
		self.assertEqual(set(rows), {address for address, coil in self.solenoids.items() if "wiring" in coil})
		for address, (_, coil) in rows.items():
			self.assertEqual(coil, self.solenoids[address]["physical"]["part_number"])
			self.assertEqual({"driver_transistor": f"Q{address}"}, self.solenoids[address]["wiring"])

	def test_table_defects_are_recorded_on_devices_not_as_conflicts(self) -> None:
		self.assertIn("TiltSwitch = 151", self.switches[-7]["physical"]["notes"])
		excerpt = (EXCERPTS / "kiwi-script-bindings.md").read_text(encoding="utf-8")
		self.assertIn("`vpmNudge.TiltSwitch = 151`", excerpt)
		self.assertIn("`.AddSw 30, 0, 0`", excerpt)

	def test_regeneration_refuses_to_replace_an_author_ready_artifact(self) -> None:
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			stale = root / curate_gladiators.STALE_DEFINITION_PATH.relative_to(ROOT)
			stale.parent.mkdir(parents=True)
			stale.write_bytes(b"{}\n")
			with self.assertRaisesRegex(RuntimeError, "refusing to replace the author-ready"):
				curate_gladiators.generate(root)
			self.assertEqual(b"{}\n", stale.read_bytes())

	def test_excerpt_digests_match(self) -> None:
		count = 0
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				count += 1
				path = ROOT / excerpt["path"]
				self.assertEqual(excerpt["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), excerpt["path"])
		self.assertEqual(8, count)

	def test_no_other_machine_identity_leaks_in(self) -> None:
		catalog = load(ROOT / "catalog" / "pinmame.json")
		foreign = {d["id"] for d in catalog["drivers"] if d["id"] != "gladiatr" and re.search(r"\d|_", d["id"]) and len(d["id"]) >= 5}
		texts = [DEFINITION_PATH.read_text(encoding="utf-8"), KNOWLEDGE_PATH.read_text(encoding="utf-8")]
		texts += [path.read_text(encoding="utf-8") for path in EXCERPTS.glob("*.md")]
		for text in texts:
			words = set(re.findall(r"\b[a-z0-9_]+\b", text))
			self.assertEqual(set(), words & foreign)


class GladiatorsRetainedEvidenceTests(unittest.TestCase):
	def test_runtime_evidence_matches_the_raw_runs(self) -> None:
		if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
			self.skipTest("PINMAME_REVIEW_ARTIFACTS_ROOT not configured")
		import gladiators_runtime_evidence
		from pinmame_game_defs.jsonio import canonical_bytes

		review_root = gladiators_runtime_evidence.working_root()
		if not (review_root / gladiators_runtime_evidence.RUNTIME_RELATIVE).is_dir():
			self.skipTest("retained Gladiators runs are not present under this review-artifacts root")
		self.assertEqual(canonical_bytes(gladiators_runtime_evidence.build(review_root)), curate_gladiators.RUNTIME_EVIDENCE_PATH.read_bytes())

	def test_the_cited_photographs_are_retained(self) -> None:
		value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		directory = Path(value or ".") / curate_gladiators.PHOTOGRAPH_DIRECTORY
		if not value or not directory.is_dir():
			self.skipTest("the retained Gladiators photographs are not present")
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curate_gladiators.PHOTOGRAPH_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		files = {entry["path"]: entry["sha256"] for entry in json.loads(manifest)["files"]}
		for name, digest in files.items():
			self.assertEqual(digest, hashlib.sha256((directory / name).read_bytes()).hexdigest(), name)
		self.assertEqual(curate_gladiators.SWITCH_CARD_SHA256, files["p8519188-switch-locations.jpeg"])
		self.assertEqual(curate_gladiators.FUSE_CARD_SHA256, files["p8519188-switch-chart.jpeg"])
		excerpt = (EXCERPTS / "machine-photographs.md").read_text(encoding="utf-8")
		for name in re.findall(r"`([a-z0-9-]+\.jpe?g)`", excerpt):
			self.assertIn(name, files)

	def test_the_measured_photographs_are_retained(self) -> None:
		roots = {root: Path(os.environ[variable]) for root, variable in gladiators_register.ROOT_VARIABLES.items() if os.environ.get(variable)}
		if len(roots) != 2 or not (roots["review-artifacts"] / curate_gladiators.MEASURED_DIRECTORY).is_dir() or not (roots["vpx-sources"] / curate_gladiators.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("the retained Gladiators photographs or table are not present")
		directory = roots["review-artifacts"] / curate_gladiators.MEASURED_DIRECTORY
		manifest = (directory / "manifest.json").read_bytes()
		self.assertEqual(curate_gladiators.MEASURED_MANIFEST_SHA256, hashlib.sha256(manifest).hexdigest())
		files = {entry["path"]: entry["sha256"] for entry in json.loads(manifest)["files"]}
		for name, digest in files.items():
			self.assertEqual(digest, hashlib.sha256((directory / name).read_bytes()).hexdigest(), name)
		gladiators_register.verify_images(seed := gladiators_register.load(), roots)
		gladiators_register.verify_images({"pages": gladiators_register.load(gladiators_register.CAMERAS)["photos"]}, roots)
		used = {page["image"]["path"].rsplit("/", 1)[1] for page in seed["pages"].values() if page["image"]["root"] == "review-artifacts"}
		used |= {photo["image"]["path"].rsplit("/", 1)[1] for photo in gladiators_register.load(gladiators_register.CAMERAS)["photos"].values()}
		self.assertEqual(set(files) - {"README.md", "reads.json"}, used)

	def test_placements_match_the_retained_table(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value:
			self.skipTest("PINMAME_VPX_SOURCES_ROOT not configured")
		root = Path(value).expanduser().resolve()
		if not (root / curate_gladiators.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Gladiators table is not present under this root")
		curate_gladiators.verify_retained_table(root)

	def test_retained_table_verifier_refuses_a_moved_point(self) -> None:
		value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not value or not (Path(value) / curate_gladiators.TABLE_RELATIVE_PATH).is_file():
			self.skipTest("retained Gladiators table is not present")
		kind, x, y = curate_gladiators.TABLE_POINTS["sw24"]
		original = dict(curate_gladiators.TABLE_POINTS)
		curate_gladiators.TABLE_POINTS["sw24"] = (kind, x + 1.0, y)
		try:
			with self.assertRaisesRegex(RuntimeError, "sw24"):
				curate_gladiators.verify_retained_table(Path(value).expanduser().resolve())
		finally:
			curate_gladiators.TABLE_POINTS.clear()
			curate_gladiators.TABLE_POINTS.update(original)


if __name__ == "__main__":
	unittest.main()

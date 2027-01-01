"""Checks that every System 11 game built by ``tools/system11_record.py`` has to pass; a game's test adds its own facts."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from types import ModuleType
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]

import system11_record as curator  # noqa: E402
import system11_service_evidence as service  # noqa: E402
import system11_spatial as spatial  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402


def coil_test(names: dict[int, tuple[str, ...]]) -> list[int]:
	"""The addresses that a ROM's Coil Test pulses, in order: both loads of the switched pairs, then the single ones it names."""
	return [number for step in range(1, 9) for number in (step, step + 24)] + [step for step in range(9, 23) if step in names]


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def table_rows(text: str, heading: str) -> list[list[str]]:
	"""The cells of the first Markdown table below a heading."""
	lines = text[text.index(heading):].split("\n")
	start = next(index for index, line in enumerate(lines) if line.startswith("| ---"))
	rows = []
	for line in lines[start + 1:]:
		if not line.startswith("|"):
			break
		rows.append([cell.strip() for cell in line.strip("|").split("|")])
	return rows


class System11RecordChecks:
	"""Mixin for a ``unittest.TestCase`` with the class attribute ``data``."""

	data: ModuleType

	@classmethod
	def setUpClass(cls) -> None:
		cls.where = {name: ROOT / path for name, path in curator.paths(cls.data).items()}
		cls.partial = bool(getattr(cls.data, "UNPLACED", None) or getattr(cls.data, "UNSETTLED", None))
		cls.record, cls.other = (cls.where[name] for name in (("partial", "author_ready") if cls.partial else ("author_ready", "partial")))
		cls.definition = load(cls.record)
		cls.report = load(cls.where["report"])
		cls.runtime = {game: load(ROOT / item["evidence"]) for game, item in cls.data.RUNTIME["games"].items()}
		cls.switches = {item["binding"]["device"]: item for item in cls.definition["inputs"] if item["binding"]["group"] == "pinmame.input.switch"}
		cls.solenoids = {item["binding"]["device"]: item for item in cls.definition["outputs"] if item["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {item["binding"]["device"]: item for item in cls.definition["outputs"] if item["binding"]["group"] == "pinmame.output.lamp"}

	def excerpt(self, name: str) -> str:
		return (ROOT / "evidence/excerpts" / self.data.MACHINE_ID / f"{name}.md").read_text(encoding="utf-8")

	def _external(self, variable: str, inside: str) -> Path:
		value = os.environ.get(variable)
		if not value:
			self.skipTest(f"{variable} is not set")
		root = Path(value).expanduser().resolve()
		if not (root / inside).exists():
			self.skipTest(f"{inside} is not under {variable}")
		return root

	# ------------------------------------------------------------ record

	def test_curator_reproduces_every_artifact_and_leaves_no_second_record(self) -> None:
		curator.check(self.data)
		self.assertFalse(self.other.exists())

	def test_coverage_states_what_is_missing(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		expected = ("partial", ["spatial_placement"]) if self.partial else ("author_ready", [])
		self.assertEqual(expected, (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], self.definition["conflicts"])

	def test_drivers_are_the_catalog_s_clone_tree(self) -> None:
		prefix = self.data.GAME.split("_")[0] + "_"
		catalog = [item for item in load(ROOT / "catalog/pinmame.json")["drivers"] if item["id"].startswith(prefix)]
		self.assertEqual({item["id"] for item in catalog}, {item["id"] for item in self.definition["drivers"]})
		self.assertEqual({self.data.MACHINE_ID}, {item["machine_id"] for item in catalog})
		self.assertEqual({self.data.GAME}, {item["id"] for item in self.definition["drivers"] if "clone_of" not in item})

	def test_every_controller_address_has_one_device(self) -> None:
		self.assertEqual([*range(-7, -3), *range(1, 65), *range(81, 89)], sorted(self.switches))
		self.assertEqual(list(range(1, 51)), sorted(self.solenoids))
		self.assertEqual(list(range(1, 65)), sorted(self.lamps))

	def test_switch_and_lamp_names_follow_the_manual_s_matrices(self) -> None:
		for name, printed, devices, wires in (
			("switch-matrix", self.data.SWITCH_MATRIX, self.switches, ("drive_wire", "drive_connection", "return_wire", "return_connection")),
			("lamp-matrix", self.data.LAMP_MATRIX, self.lamps, ("drive_wire", "drive_connection", "return_wire", "return_connection")),
		):
			text = self.excerpt(name)
			heads = re.search(r"^\| row .*$", text, re.MULTILINE)[0].strip("| ").split(" | ")[1:]
			for row, cells in enumerate(table_rows(text, "| row "), start=1):
				for column, cell in enumerate(cells[1:], start=1):
					address = (column - 1) * 8 + row
					self.assertEqual(f"{printed[address] or '(blank)'} - {address}", cell)
					head, side = heads[column - 1].split(), cells[0].split()
					wiring = devices[address]["wiring"]
					self.assertEqual((head[-2], head[-1], side[-2], side[-1]), tuple(wiring[key] for key in wires), address)
					self.assertIn(head[1], wiring["driver_transistor"], address)

	def test_solenoid_rows_follow_the_manual_s_table(self) -> None:
		rows = {re.match(r"[0-9]+[AC]?", cells[0])[0]: cells for cells in table_rows(self.excerpt("solenoid-table"), "| Sol. No.") if cells[0][0].isdigit()}
		self.assertEqual(set(self.data.SOLENOID_TABLE), set(rows))
		for address in [*range(1, 23), *range(25, 33)]:
			cells, wiring = rows[curator.row_of(address)], self.solenoids[address]["wiring"]
			self.assertEqual((cells[3], cells[6]), (wiring["drive_wire"], wiring["driver_transistor"]), address)
			self.assertEqual(wiring.get("control_connection", f"({wiring.get('control_wire')})"), cells[4], address)
			self.assertEqual(wiring["drive_connection"], re.sub(r" \([AC]\)$", "", cells[5]), address)

	def test_a_and_c_loads_share_a_driver(self) -> None:
		for address in range(1, 9):
			self.assertEqual(self.solenoids[address]["wiring"]["driver_transistor"], self.solenoids[address + 24]["wiring"]["driver_transistor"])
		self.assertEqual("relay", self.solenoids[12]["kind"])

	def test_every_contact_is_open_at_rest_and_unused_positions_are_marked(self) -> None:
		for address in range(1, 65):
			unused = address in self.data.UNUSED_SWITCHES
			self.assertEqual(unused, self.switches[address]["availability"] == "unused", address)
			self.assertEqual(None if unused else False, self.switches[address].get("normally_closed"), address)

	# ------------------------------------------------------------ runtime evidence

	def test_every_rom_names_every_address(self) -> None:
		for game, record in self.runtime.items():
			observations = record["runtime"]["observations"]
			named = observations["named_output_addresses"]
			self.assertEqual(coil_test(self.data.ROM_COIL_NAMES), [number for name, number in named.items() if name.startswith("coil-")], game)
			self.assertEqual(list(range(1, 65)), [number for name, number in named.items() if name.startswith("lamp-")], game)
			levels = next(value["note"] for name, value in observations["runs"].items() if name.startswith("switch-levels"))
			shown = dict(re.findall(rf"(\d+) = (?: \| )?(.*?) \| {service.folded(service.test_number(self.data, 'switches'))}", levels))
			for address, name in service.for_game(self.data, game).ROM_SWITCH_NAMES.items():
				self.assertEqual(service.folded(name), service.folded(shown[str(address)]), (game, address))
		for address, device in self.lamps.items():
			self.assertIn(f'"{self.data.ROM_LAMP_NAMES[address]}"', device["physical"]["notes"])

	def test_the_rom_fires_each_special_solenoid_after_its_switch(self) -> None:
		gameplay = next(value for name, value in self.runtime[self.data.GAME]["runtime"]["observations"]["runs"].items() if name.startswith("gameplay"))
		answers = {
			item["input_address"]: [number for number in item["transitioned_solenoid_addresses"] if 17 <= number <= 22] for item in gameplay["named_action_observations"]
		}
		self.assertEqual({switch: [coil] for switch, coil in self.data.SPECIAL_RESPONSES.items()}, answers)

	def test_flipper_buttons_drive_the_lane_change_switches(self) -> None:
		for button, number in self.data.FLIPPER_COLUMN.items():
			self.assertEqual("used", self.switches[button]["availability"])
			self.assertIn(f"a consumer drives {button}", self.switches[number]["physical"]["notes"])
		self.assertEqual({"unused"}, {self.switches[address]["availability"] for address in range(81, 89) if address not in self.data.FLIPPER_COLUMN})

	def test_scenarios_are_lf_and_cited(self) -> None:
		cited = {f"{self.data.RUNTIME['prefix']}-{self.data.RUNTIME['init']}.json"}
		for game, record in self.runtime.items():
			self.assertEqual(self.data.RUNTIME["manifest_sha256"], record["source"]["sha256"])
			self.assertEqual(list(self.data.RUNTIME["games"][game]["runs"]), [run["name"] for run in record["runtime"]["raw_runs"]])
			for run in record["runtime"]["raw_runs"]:
				payload = (ROOT / run["scenario_path"]).read_bytes()
				self.assertEqual(run["scenario_sha256"], hashlib.sha256(payload).hexdigest())
				self.assertNotIn(b"\r", payload)
				cited.add(Path(run["scenario_path"]).name)
		folder = ROOT / service.SCENARIOS
		self.assertEqual(cited, {path.name for path in folder.glob(f"{self.data.RUNTIME['prefix']}-*.json")})

	# ------------------------------------------------------------ placements

	def test_placements_are_validated_unique_and_on_the_playfield(self) -> None:
		"""Every placement is validated except the ones that the data module lists as unsettled."""
		identifiers, unsettled = [], set(getattr(self.data, "UNSETTLED", ()))
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in device.get("spatial", {}).get("placements", []):
				identifiers.append(placement["id"])
				self.assertEqual("observed" if placement["id"] in unsettled else "validated", placement["provenance"]["status"], placement["id"])
				self.assertTrue(0 <= placement["x"] <= 1 and 0 <= placement["y"] <= 1, placement["id"])
				self.assertIn("Position (see the spatial report)", device["physical"]["notes"])
		self.assertEqual(len(identifiers), len(set(identifiers)))
		self.assertLessEqual(unsettled, set(identifiers))

	def test_every_playfield_bulb_is_placed_and_no_backbox_bulb(self) -> None:
		unplaced = getattr(self.data, "UNPLACED", frozenset())
		self.assertEqual(set(unplaced), {address for address, device in self.solenoids.items() if "spatial" not in device})
		for address, device in self.solenoids.items():
			if address in self.data.FLASHLAMPS:
				expected = 0 if address in unplaced else self.data.FLASHLAMPS[address][1]
				self.assertEqual(expected, len(device.get("spatial", {}).get("placements", [])), address)
		for address, device in self.lamps.items():
			expected = 0 if address in self.data.BACKGLASS_LAMPS | self.data.UNUSED_LAMPS else self.data.LAMP_QUANTITY.get(address, 1)
			self.assertEqual(expected, len(device["spatial"].get("placements", [])), address)

	def test_the_spatial_check_refuses_a_moved_reading_and_a_changed_seed(self) -> None:
		seed = curator.read_seed(self.data, ROOT)
		page = "picture"
		name = next(key for key, item in seed["register"]["positions"].items() if item["page"] == page and item.get("checks"))
		moved = copy.deepcopy(seed)
		read = moved["register"]["positions"][name]["checks"][0]
		moved["register"]["pages"][read["page"]]["reads"][read["read"]]["pixel"][0] += 400
		with self.assertRaises((RuntimeError, ValueError)):
			spatial.resolve(moved)
		with tempfile.TemporaryDirectory() as temporary:
			path = Path(temporary) / self.data.SPATIAL_SEED
			path.parent.mkdir(parents=True)
			path.write_bytes((ROOT / self.data.SPATIAL_SEED).read_bytes() + b" ")
			with self.assertRaises(RuntimeError):
				curator.read_seed(self.data, Path(temporary))

	def test_camera_parts_need_a_second_reader_and_their_own_limit(self) -> None:
		seed = curator.read_seed(self.data, ROOT)
		for group in [name for name in ("cameras", "plate") if name in seed]:
			photos = seed[group]["photos"]
			pairs = [(photo["reads"][name], read) for photo in photos.values() for name, read in photo.get("second_reads", {}).items()]
			self.assertTrue(pairs)
			self.assertLess(sum(first == second for first, second in pairs), len(pairs) / 2, "the second reads are a copy of the first")
			unread = copy.deepcopy(seed)
			next(photo for photo in unread[group]["photos"].values() if photo.get("second_reads"))["second_reads"].popitem()
			with self.assertRaises(ValueError):
				spatial.resolve(unread)
			# A part that moves further than its own set's limit does not count, whatever the other set allows.
			wide = copy.deepcopy(seed)
			for other in ("cameras", "plate"):
				if other in wide and other != group:
					wide[other]["limit"] = 1.0
			measured = spatial.stability

			def loose(part_seed: dict, objects: dict) -> dict:
				found = measured(part_seed, objects)
				if part_seed["parts"] == wide[group]["parts"]:
					found = {name: {**item, "mixed": wide[group]["limit"] + 0.001} for name, item in found.items()}
				return found

			with mock.patch.object(spatial, "stability", loose):
				rows, _ = spatial.resolve(wide)
			alone = [row for row in rows.values() if group in row and not row.get("callout", {}).get("agrees") and not row.get("measurement", {}).get("enclosed")]
			self.assertTrue(all(row["status"] == "observed" for row in alone))

	# ------------------------------------------------------------ provenance and refusals

	def test_excerpts_are_reviewed_pinned_and_cited(self) -> None:
		cited = {item["path"] for source in self.definition["sources"] for item in source.get("excerpts", [])}
		folder = ROOT / "evidence/excerpts" / self.data.MACHINE_ID
		self.assertEqual({path.relative_to(ROOT).as_posix() for path in folder.iterdir()}, cited)
		self.assertEqual({path.stem for path in folder.iterdir()}, set(self.data.EXCERPTS))
		for path in folder.iterdir():
			self.assertIn("`reviewed: true`", path.read_text(encoding="utf-8"), path.name)

	def test_an_altered_excerpt_and_a_drifted_artifact_are_refused(self) -> None:
		with mock.patch.dict(self.data.EXCERPTS, {next(iter(self.data.EXCERPTS)): "f" * 64}):
			with self.assertRaisesRegex(RuntimeError, "excerpt changed"):
				curator.products(self.data)
		drifted = {path: payload + b" " for path, payload in curator.products(self.data).items()}
		with mock.patch.object(curator, "products", return_value=drifted):
			with self.assertRaisesRegex(RuntimeError, "missing or drifted"):
				curator.check(self.data)

	def test_generation_keeps_an_author_ready_record(self) -> None:
		where = curator.paths(self.data)
		payload = self.record.read_bytes()
		with tempfile.TemporaryDirectory() as temporary:
			root = Path(temporary)
			(root / where["author_ready"]).parent.mkdir(parents=True)
			shutil.copyfile(self.record, root / where["author_ready"])
			with mock.patch.object(curator, "products", return_value={where["partial"]: b"{}\n"}):
				with self.assertRaisesRegex(RuntimeError, "refusing to replace"):
					curator.generate(self.data, root)
			self.assertEqual(payload, (root / where["author_ready"]).read_bytes())

	def test_sources_state_their_origin(self) -> None:
		for source in self.definition["sources"]:
			if source["kind"] in ("manual", "vpx_script", "vpx_table"):
				self.assertTrue(source.get("license") and source.get("attribution") and source.get("sha256"), source["id"])
			self.assertNotRegex(json.dumps(source), r"[A-Z]:[\\/]")

	# ------------------------------------------------------------ retained evidence

	def test_raw_runs_rebuild_the_evidence(self) -> None:
		review = self._external("PINMAME_REVIEW_ARTIFACTS_ROOT", self.data.RUNTIME["folder"])
		service.verify(self.data, review)
		records, pins = service.build(self.data, review)
		run, label = next((name, key) for name, frames in pins.items() for key in frames if name.startswith("coil-test"))
		pins[run][label] = [pins[run][label][0], "ANOTHER NAME"]
		self.assertNotEqual((ROOT / self.data.RUNTIME["frames"]).read_bytes(), service.frame_seed(self.data, pins))
		self.assertEqual(canonical_bytes(records[self.data.RUNTIME["games"][self.data.GAME]["evidence"]]), canonical_bytes(self.runtime[self.data.GAME]))

	def test_retained_documents_photographs_and_table(self) -> None:
		for path in self.data.RETAINED_MANUALS:
			self._external("PINMAME_MANUALS_ROOT", path)
		self._external("PINMAME_REVIEW_ARTIFACTS_ROOT", self.data.MACHINE_ID)
		self._external("PINMAME_VPX_SOURCES_ROOT", curator.read_seed(self.data, ROOT)["table"]["extraction"])
		curator.verify_evidence(self.data)

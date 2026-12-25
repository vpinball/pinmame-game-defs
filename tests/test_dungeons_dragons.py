"""Regression checks for the Bally Dungeons & Dragons (1987) partial definition."""

from __future__ import annotations

import copy
import json
import math
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import curate_dungeons_dragons as curator  # noqa: E402
import dungeons_dragons_data as data  # noqa: E402
import dungeons_dragons_register as register  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

DEFINITION = ROOT / "machines" / "partial" / "bally" / "dungeons-dragons-1987.json"
SUMMARY = ROOT / curator.RUNTIME_SUMMARY
EXCERPTS = ROOT / curator.EXCERPT_DIR
# Written out here rather than read from the data module: the manual's self-test numbers and public addresses.
EXPECTED_COILS = {**{n: n for n in range(1, 16)}, 16: 18, 17: 20, 18: 19}
TOP_BOX_LAMPS = {32, 35, 67, 68, 69}


def load(path: Path) -> dict:
	return json.loads(path.read_text(encoding="utf-8"))


def table(name: str, heading: str) -> list[list[str]]:
	"""Rows of the first Markdown table after a header line that starts with the heading."""
	lines = (EXCERPTS / name).read_text(encoding="utf-8").splitlines()
	start = next(i for i, line in enumerate(lines) if line.startswith(heading))
	rows = []
	for line in lines[start + 2:]:
		if not line.startswith("|"):
			break
		rows.append([cell.strip() for cell in line.strip("|").split("|")])
	return rows


class DungeonsDragonsDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load(DEFINITION)
		cls.devices = cls.definition["inputs"] + cls.definition["outputs"]
		cls.by_address = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d for d in cls.devices}
		cls.report = load(curator.REPORT_JSON)

	def self_test(self, group: str) -> dict[int, dict]:
		return {int(a["value"]): d for (g, _), d in self.by_address.items() if g == group for a in d["aliases"] if a["namespace"] == "manual.self-test"}

	def test_curator_reproduces_the_artifacts(self) -> None:
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_dungeons_dragons.py"), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
		self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)

	def test_identity_and_driver(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("bally.dungeons-dragons.1987", 743, "0H06", "G4JBP-MJ6jr", 1987), tuple(machine[k] for k in ("id", "ipdb_id", "model_number", "opdb_id", "year")))
		self.assertEqual(["dungdrag"], [d["id"] for d in self.definition["drivers"]])
		catalog = load(ROOT / "catalog" / "pinmame.json")
		self.assertEqual(["dungdrag"], [d["id"] for d in catalog["drivers"] if d["machine_id"] == curator.MACHINE_ID])

	def test_coverage_names_what_is_open(self) -> None:
		self.assertEqual({"missing": ["spatial_placement"], "status": "partial"}, {k: self.definition["coverage"][k] for k in ("missing", "status")})
		unsettled = {d["id"] for d in self.devices if d["provenance"]["status"] != "validated" or d["availability"] == "unknown"}
		self.assertEqual(set(), unsettled)
		self.assertEqual([], self.definition["conflicts"])

	def test_every_address_has_a_disposition(self) -> None:
		addresses = lambda group: {address for g, address in self.by_address if g == group}  # noqa: E731
		self.assertEqual({-7, -6, *range(1, 49), *range(81, 89)}, addresses("switch"))
		self.assertEqual({*range(1, 16), 17, 18, 19, 20, 45, 46, 47, 48}, addresses("solenoid"))
		self.assertEqual({*range(1, 96)} - {16, 32, 48, 64, 80}, addresses("lamp"))
		self.assertEqual({1, 2, 4}, addresses("gi"))
		self.assertEqual(len(self.devices), len({d["id"] for d in self.devices}))

	def test_switches_follow_the_manual_table(self) -> None:
		rows = table("switch-tables.md", "| Self test #")
		self.assertEqual(list(range(1, 49)), [int(row[0]) for row in rows])
		lines = {row[0]: (row[1], row[2]) for row in table("switch-tables.md", "| Line")}
		for number, _, name, strobe, back, capacitor in rows:
			d = self.by_address["switch", int(number)]
			self.assertEqual(int(number), int(strobe[-1]) * 8 + int(back[1]) + 1)
			self.assertEqual(capacitor == "yes", "0.05 uF" in d["physical"]["notes"] if "notes" in d["physical"] else False, number)
			if int(number) == 45:
				self.assertEqual("unused", d["availability"])
				continue
			self.assertFalse(d["normally_closed"])
			self.assertEqual(name.startswith("*"), d["spatial"]["status"] == "not_applicable", number)
			if not name.startswith("*"):
				wiring = d["wiring"]
				self.assertEqual((lines[strobe][0], data.colour(lines[strobe][1]), lines[back][0], data.colour(lines[back][1])), tuple(wiring[k] for k in ("drive_connection", "drive_wire", "return_connection", "return_wire")))

	def test_cabinet_buttons(self) -> None:
		for address, slug in ((5, "left-ball-saver-button"), (7, "right-ball-saver-button"), (84, "left-flipper-button"), (82, "right-flipper-button")):
			d = self.by_address["switch", address]
			self.assertEqual((f"switch.{slug}", "used"), (d["id"], d["availability"]))
		self.assertEqual({"used"}, {self.by_address["switch", n]["availability"] for n in (82, 84)})
		self.assertEqual({"unused"}, {self.by_address["switch", n]["availability"] for n in (81, 83, 85, 86, 87, 88)})
		cabinet = {row[0]: (row[1], row[2]) for row in table("switch-tables.md", "| Switch | Drive line")}
		for name, address in (("CREDIT", 6), ("SLAM SW.", 14), ("LEFT COIN", 10), ("RIGHT COIN", 9), ("TILT PLUMB BOB", 15), ("LOWER LEFT BUTTON BALL SAVER", 5), ("LOWER RIGHT BUTTON BALL SAVER", 7), ("MIDDLE COIN (EUROPE ONLY)", 11)):
			(strobe, drive_pin, drive), (back, return_pin, return_wire) = (cell.split() for cell in cabinet[name])
			self.assertEqual(address, int(strobe[2:]) * 8 + int(back[1:]) + 1, name)
			wiring = self.by_address["switch", address]["wiring"]
			self.assertEqual((drive_pin, data.colour(drive), return_pin, data.colour(return_wire)), tuple(wiring[k] for k in ("drive_connection", "drive_wire", "return_connection", "return_wire")), name)

	def test_solenoids_follow_the_driver_listing(self) -> None:
		self.assertEqual(EXPECTED_COILS, {number: d["binding"]["device"] for number, d in self.self_test("solenoid").items()})
		listing = {row[0]: row[1:] for row in table("solenoid-tables.md", "| Transistor")}
		for address in (*range(1, 13), 14, 15, 18, 20):
			wiring = self.by_address["solenoid", address]["wiring"]
			connector, pin, wire, _ = listing[wiring["driver_transistor"]]
			self.assertEqual((f"C{connector}-{pin}", data.colour(wire)), (wiring["drive_connection"], wiring["drive_wire"]), address)
		self.assertEqual("Q16", self.by_address["solenoid", 5]["wiring"]["driver_transistor"])
		self.assertEqual("Q15", self.by_address["solenoid", 6]["wiring"]["driver_transistor"])
		self.assertEqual("unused", self.by_address["solenoid", 13]["availability"])
		self.assertEqual("control_signal", self.by_address["solenoid", 17]["kind"])
		self.assertEqual(2, self.by_address["solenoid", 46]["physical"]["quantity"])

	def test_lamps_follow_the_driver_listing(self) -> None:
		lamps = self.self_test("lamp")
		self.assertEqual(set(range(1, 77)), set(lamps))
		listing = table("lamp-tables.md", "| Driver")
		self.assertEqual(76, len(listing))
		public_of = {}
		for transistor, connector, pin, phase, wire, _, number in listing:
			d = lamps[int(number)]
			wiring = d["wiring"]
			self.assertEqual((transistor, f"C{connector}-{pin}", data.colour(wire)), (wiring["driver_transistor"], wiring["drive_connection"], wiring["drive_wire"]), number)
			self.assertEqual(phase in "BD", d["binding"]["device"] > 48, number)
			self.assertEqual("flasher" if phase in "CD" else "lamp", d["kind"], number)
			public_of.setdefault(wiring["drive_connection"], set()).add(d["binding"]["device"] % 48)
		# The two phases of one pin are 48 apart.
		self.assertTrue(all(len(addresses) == 1 for addresses in public_of.values()))
		names = {int(row[0]): row[1] for row in table("lamp-tables.md", "| Sequence")}
		self.assertEqual({n for n, name in names.items() if name.startswith("*")}, {n for n, d in lamps.items() if d["kind"] == "flasher"})
		self.assertEqual(TOP_BOX_LAMPS, {n for n, d in lamps.items() if d["spatial"]["status"] == "not_applicable"})

	def test_bright_lights_follow_the_fuse_board(self) -> None:
		rows = table("lamp-tables.md", "| Bright light")
		self.assertEqual(16, len(rows))
		seen = set()
		for name, phase, wire, connection, _, fuse, output in rows:
			matches = [d for d in self.definition["outputs"] if d["kind"] == "flasher" and d["wiring"]["drive_connection"] == connection and (d["binding"]["device"] > 48) == (phase == "D")]
			self.assertEqual(1, len(matches), name)
			self.assertIn(f"through fuse {fuse} and pin {output} ", matches[0]["physical"]["notes"], name)
			self.assertEqual(data.colour(wire), matches[0]["wiring"]["drive_wire"])
			seen.add(matches[0]["id"])
		self.assertEqual(16, len(seen))

	def test_bright_lights_claim_no_voltage(self) -> None:
		flashers = [d for d in self.definition["outputs"] if d["kind"] == "flasher"]
		self.assertEqual(16, len(flashers))
		for d in flashers:
			self.assertNotIn("nominal_voltage_v", d["wiring"])
			self.assertIn("centre-tapped", d["physical"]["notes"])

	def test_evidence_check_needs_a_root(self) -> None:
		environment = {k: v for k, v in os.environ.items() if not re.fullmatch(r"PINMAME_\w+_ROOT", k)}
		completed = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "curate_dungeons_dragons.py"), "--verify-evidence"], capture_output=True, encoding="utf-8", env=environment, cwd=ROOT)
		self.assertNotEqual(0, completed.returncode)
		self.assertIn("needs at least one of", completed.stderr)

	def test_exchanged_fuse_pins_are_noted(self) -> None:
		text = (EXCERPTS / "power-and-illumination.md").read_text(encoding="utf-8")
		printed = {name: int(pin) for pin, name in re.findall(r"(\d+) \d+ (BRT [A-Z0-9 ]+?)[;.]", text)}
		exchanged = set()
		for name, _, _, _, _, _, output in table("lamp-tables.md", "| Bright light"):
			sheet = printed[name.removesuffix(" #").replace("DROP TARGETS", "DROP TARGET")]
			if sheet != int(output.removeprefix("J2-")):
				exchanged.add(name)
				self.assertEqual(1, sum(f"prints J2-{sheet} for it" in d["physical"].get("notes", "") and f"agree on {output}." in d["physical"]["notes"] for d in self.definition["outputs"]), name)
		self.assertEqual({"BRT SHIELD", "BRT TOP SKILL", "BRT CENTER", "BRT DUST"}, exchanged)

	def test_open_questions_are_disclosed(self) -> None:
		self.assertIn("German export machine may carry one", self.by_address["solenoid", 13]["physical"]["notes"])
		gi = self.by_address["gi", 1]
		self.assertNotIn("return_connection", gi["wiring"])
		self.assertIn("N/U", gi["physical"]["notes"])

	def test_unfitted_and_unexplained_lamp_outputs(self) -> None:
		fitted = {d["binding"]["device"] for d in self.self_test("lamp").values()}
		others = {address: d for (g, address), d in self.by_address.items() if g == "lamp" and address not in fitted}
		self.assertEqual({"unused"}, {d["availability"] for d in others.values()})
		relay = {47, 95}
		self.assertEqual({"control_signal"}, {others[a]["kind"] for a in relay})
		self.assertTrue(all("no wire in way 7" in others[a]["physical"]["notes"] and curator.BOARD_PHOTOS in others[a]["provenance"]["source_refs"] for a in relay))
		unused = set(others) - relay
		self.assertEqual(12, len(unused))
		# Eleven of them are the second phase of a pin whose first phase is fitted, one the first phase.
		self.assertEqual({3}, {a for a in unused if a < 48})
		self.assertTrue(all((a - 48 if a > 48 else a + 48) in fitted for a in unused))

	def test_lamp_seven_is_the_insert_between_the_flippers(self) -> None:
		held, qualified = self.self_test("lamp")[7], self.self_test("lamp")[72]
		(insert,), (panel,) = held["spatial"]["placements"], qualified["spatial"]["placements"]
		self.assertGreater(insert["y"], 0.8)
		self.assertLess(panel["y"], 0.1)

	def test_general_illumination(self) -> None:
		groups = {g["id"]: g for g in load(ROOT / "controllers" / "pinmame" / "by6803.json")["groups"]}
		self.assertEqual({}, groups["physical.output.gi"]["transports"])
		gi = self.by_address["gi", 1]
		self.assertEqual(28, gi["physical"]["quantity"])
		self.assertEqual(28, len(gi["spatial"]["placements"]))
		self.assertEqual("observed", gi["spatial"]["status"])
		status = {p["id"].rsplit(".", 1)[1]: p["provenance"]["status"] for p in gi["spatial"]["placements"]}
		self.assertEqual({"million-lane-rear", "sword-bank-2"}, {name for name, value in status.items() if value != "validated"})
		rows = self.report["general_illumination"]["sockets"]
		self.assertEqual(status, {name: row["status"] for name, row in rows.items()})
		extrapolated = {name.rsplit(".", 1)[1] for name in self.report["photo_register"]["extrapolated"]}
		self.assertTrue(all(rows[name]["enclosed"] or name in extrapolated for name, value in status.items() if value == "validated"))
		self.assertEqual({p["id"].rsplit(".", 1)[1] for p in gi["spatial"]["placements"]}, set(curator.GI_LABELS))

	def test_placements(self) -> None:
		at = lambda group, address: [(p["x"], p["y"]) for p in self.by_address[group, address]["spatial"]["placements"]]  # noqa: E731
		# Left-to-right and rear-to-front order of the numbered banks.
		self.assertEqual(sorted(at("switch", n)[0][0] for n in (1, 2, 3, 4)), [at("switch", n)[0][0] for n in (1, 2, 3, 4)])
		self.assertEqual(sorted(at("switch", n)[0][0] for n in (46, 47, 48)), [at("switch", n)[0][0] for n in (46, 47, 48)])
		self.assertGreater(at("switch", 33)[0][1], at("switch", 34)[0][1])
		self.assertGreater(at("switch", 34)[0][1], at("switch", 35)[0][1])
		self.assertGreater(at("switch", 36)[0][1], at("switch", 37)[0][1])
		self.assertGreater(at("switch", 37)[0][1], at("switch", 38)[0][1])
		self.assertLess(at("switch", 23)[0][0], at("switch", 24)[0][0])
		for bumper, contact in ((1, 17), (2, 18), (3, 19), (4, 20)):
			self.assertEqual(at("solenoid", bumper), at("switch", contact))
		for address in (12, 13, 21, 22):
			self.assertEqual(2, len(at("switch", address)))
		upper = at("solenoid", 46)[1]
		self.assertTrue(upper[0] > 0.8 and upper[1] < 0.6)

	def test_open_placements_are_listed(self) -> None:
		observed = sorted(p["id"] for d in self.devices for p in d["spatial"].get("placements", []) if p["provenance"]["status"] != "validated")
		self.assertEqual(observed, self.report["open_placements"])
		self.assertEqual(["placement.gi.playfield.million-lane-rear", "placement.gi.playfield.sword-bank-2", "placement.switch.38.1", "placement.switch.41.1", "placement.switch.42.1"], observed)
		self.assertEqual(file_sha256(DEFINITION), self.report["definition_sha256"])

	def test_a_moved_object_loses_its_photograph_check(self) -> None:
		placer = curator.Placer()
		placer.points = {**placer.points, "Wall.LeftSlingshot": (0.2, 0.5)}
		self.assertEqual("observed", placer.device("solenoid", 5, "actuator")["status"])
		self.assertEqual("validated", curator.Placer().device("solenoid", 5, "actuator")["status"])

	def test_an_extrapolated_check_validates_nothing(self) -> None:
		placer = curator.Placer()
		self.assertEqual("observed", placer.device("solenoid", 10, "actuator")["status"])
		check = placer.photo_checks["placement.solenoid.10.1"]
		self.assertTrue(check["agrees"])
		self.assertFalse(check["enclosed"])

	def test_the_shield_flash_stands_clear_of_the_illumination(self) -> None:
		(flash,) = self.by_address["lamp", 29]["spatial"]["placements"]
		self.assertEqual((0.234, 0.443, "validated"), (flash["x"], flash["y"], flash["provenance"]["status"]))
		for socket in self.by_address["gi", 1]["spatial"]["placements"]:
			self.assertGreater(math.dist((flash["x"], flash["y"]), (socket["x"], socket["y"])), 0.03)

	def test_a_moved_socket_is_refused(self) -> None:
		placer = curator.Placer()
		placer.photo = copy.deepcopy(placer.photo)
		socket = next(item for item in placer.photo["general_illumination"] if item["name"] == "right-edge-2")
		socket["photo_pixel"][1] += 90
		with self.assertRaisesRegex(ValueError, "right-edge-2"):
			placer.general_illumination()

	def test_the_register_supports_the_recorded_places(self) -> None:
		result = register.verify(self.definition, register.load(), register.table_objects())
		self.assertEqual({"placement.solenoid.7.1", "placement.switch.37.1", "placement.switch.43.1"}, set(result["drawn"]))
		at = {p["id"]: p for d in self.devices for p in d["spatial"].get("placements", [])}
		self.assertTrue(all(at[name]["provenance"]["status"] == "validated" and curator.REGISTER in at[name]["provenance"]["source_refs"] for name in (*result["positions"], *result["drawn"])))
		# The kicker and the contact of the outhole share its opening, and a lair's contact lies at its kicker.
		self.assertEqual(*((at[name]["x"], at[name]["y"]) for name in ("placement.solenoid.14.1", "placement.switch.8.1")))
		self.assertLess(math.dist(*((at[name]["x"], at[name]["y"]) for name in ("placement.solenoid.8.1", "placement.switch.23.1"))), 0.01)

	def test_the_register_refuses_a_moved_place(self) -> None:
		for name in ("placement.solenoid.18.1", "placement.lamp.29.1", "placement.switch.43.1", "placement.gi.playfield.left-lane"):
			moved = copy.deepcopy(self.definition)
			for d in moved["inputs"] + moved["outputs"]:
				for p in d["spatial"].get("placements", []):
					if p["id"] == name:
						p["x"] = round(p["x"] + 0.004, 6)
			with self.assertRaises(ValueError, msg=name):
				register.verify(moved, register.load(), register.table_objects())

	def test_a_drawn_part_needs_its_table_object(self) -> None:
		objects = register.table_objects()
		objects["Gate.Gate5"] = (0.80, 0.16)
		with self.assertRaisesRegex(ValueError, "placement.switch.43.1: the drawing lies"):
			register.verify(self.definition, register.load(), objects)

	def test_mechanisms_cover_the_moving_parts(self) -> None:
		used = {i for m in self.definition["mechanisms"] for i in m["actuators"]}
		coils = {d["id"] for (g, a), d in self.by_address.items() if g == "solenoid" and a in (7, 8, 9, 10, 11, 12, 14, 18, 19, 20, 46, 48)}
		self.assertEqual(coils, used)
		self.assertEqual({("solenoid.flipper-enable", "solenoid.left-flipper"), ("solenoid.flipper-enable", "solenoid.right-flippers")}, {(r["source"], r["destination"]) for r in self.definition["relationships"]})

	def test_runtime_evidence_names_the_addresses(self) -> None:
		summary = load(SUMMARY)
		seen = summary["runtime"]["observations"]
		fitted = {d["binding"]["device"] for d in self.self_test("lamp").values()}
		played = set(seen["lamp_addresses_driven_outside_self_test"])
		self.assertLessEqual(played, fitted)
		self.assertEqual({a for g, a in self.by_address if g == "solenoid"}, set(seen["solenoid_addresses_seen"]))
		self.assertEqual({r["name"] for r in summary["runtime"]["raw_runs"]}, {p.stem.removeprefix("dungeons-dragons-") for p in (ROOT / "tools" / "harness-scenarios" / "by6803").glob("dungeons-dragons-*.json")})
		for run in summary["runtime"]["raw_runs"]:
			self.assertEqual(run["scenario_sha256"], file_sha256(ROOT / run["scenario_path"]), run["name"])

	def test_sources_and_excerpts(self) -> None:
		sources = {s["id"]: s for s in self.definition["sources"]}
		self.assertEqual(file_sha256(SUMMARY), sources[curator.RUNTIME]["sha256"])
		cited = {ref for d in self.devices for ref in d["provenance"]["source_refs"]}
		self.assertLessEqual(cited, set(sources))
		paths = set()
		for source in sources.values():
			for excerpt in source.get("excerpts", []):
				for path, digest in (("path", "sha256"), ("image", "image_sha256")):
					if path in excerpt:
						self.assertEqual(file_sha256(ROOT / excerpt[path]), excerpt[digest], excerpt[path])
						paths.add(excerpt[path])
		self.assertEqual({p.relative_to(ROOT).as_posix() for p in EXCERPTS.iterdir()}, paths)

	def test_knowledge_links_resolve(self) -> None:
		text = curator.KNOWLEDGE_PATH.read_text(encoding="utf-8")
		self.assertNotIn("catalog stub", text)
		for target in re.findall(r"\]\(([^)#]+)\)", text):
			self.assertTrue((curator.KNOWLEDGE_PATH.parent / target).resolve().is_file(), target)

	@unittest.skipUnless(all(os.environ.get(name) for name in register.ROOT_VARIABLES.values()), "optional evidence roots not configured")
	def test_retained_register_pictures(self) -> None:
		register.verify_images(register.load(), {root: Path(os.environ[name]) for root, name in register.ROOT_VARIABLES.items()})

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "optional table evidence root not configured")
	def test_retained_table(self) -> None:
		self.assertTrue(curator.verify_evidence(Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]), None, None))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "optional manual evidence root not configured")
	def test_retained_manuals(self) -> None:
		self.assertTrue(curator.verify_evidence(None, Path(os.environ["PINMAME_MANUALS_ROOT"]), None))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "optional review evidence root not configured")
	def test_retained_photographs_and_runs(self) -> None:
		self.assertTrue(curator.verify_evidence(None, None, Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])))


if __name__ == "__main__":
	unittest.main()

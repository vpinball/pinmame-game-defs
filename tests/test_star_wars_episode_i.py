from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.validation import validate_machine

MACHINE_ID = "williams.star-wars-episode-i.1999"
STEM = "williams/star-wars-episode-i-1999"
PROTOTYPE_ID = "williams.star-wars-episode-i-prototype.1999"
PROTOTYPE_PATH = ROOT / "machines/partial/williams/star-wars-episode-i-prototype-1999.json"
DEFINITION_PATH = ROOT / f"machines/partial/{STEM}.json"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/{STEM}.json"
EXCERPTS = ROOT / "evidence/excerpts" / "williams.star-wars-episode-i.1999"
RUNTIME = ROOT / "evidence/runtime/p2k"
MANUAL = "manual.swe1.operations-1999"
IDENTICAL_DRIVERS = {"swep1_100", "swep1_110", "swep1_120", "swep1_130", "swep1_140", "swep1_150", "swep1_160", "swep1_165r1", "swep1_200h"}
DRIVERS = IDENTICAL_DRIVERS | {
	"swep1_165r2", "swep1_166r1", "swep1_166r2", "swep1_200m", "swep1_201", "swep1_210",
}
OPTOS = {41, 42, 43, 44, 45, 46, 47, 48, 51, 52, 58}
OPTIONAL = {"switch": {"23", "48", "52", "D2", "D4", "D7", "D8"}, "solenoid": {"5", "31", "42", "43", "44", "48"}, "lamp": {"21A", "23A"}}
# The harness keys that PinMAME turns into cabinet switches, by the address each one closes.
KEY_ADDRESSES = {
	"start": 13, "launch": 23, "coin_1": 2, "KEYCODE_3": 8, "coin_door": 112,
	"right_flipper": 115, "left_flipper": 116, "right_action": 117, "left_action": 118,
}
# The manual's abbreviations and board-family names, spelled the way the record spells them.
RENAMED = {
	"SHIELDPOPPER1": "SHIELDPOPPER",
	"COIN1": "LEFTCOINSLOT", "COIN2": "CENTERCOINSLOT", "COIN3": "RIGHTCOINSLOT", "COIN4": "4THCOINOPTION",
	"COIN7USEDFORDOLLARBILLVALIDATOR": "COIN7DOLLARBILLVALIDATOR",
	"COINDOORILLUMINA": "COINDOORILLUMINATION",
	"SHOOTRAMPGIMIDDLE": "SHOOTERRAMPGIMIDDLE", "JETMIDDLEGI": "JETSMIDDLEGI",
	"RIGHTSTANDUPUPPER": "RIGHTSTANDUPSUPPER", "RIGHTSTANDUPMIDDLE": "RIGHTSTANDUPSMIDDLE", "RIGHTSTANDUPLOWER": "RIGHTSTANDUPSLOWER",
	"LEFTSTANDUPUPPER": "LEFTSTANDUPSUPPER", "LEFTSTANDUPMIDDLE": "LEFTSTANDUPSMIDDLE", "LEFTSTANDUPLOWER": "LEFTSTANDUPSLOWER",
	"RIGHTSTANDUPGI": "RIGHTSTANDUPSGI", "LEFTSTANDUPGI": "LEFTSTANDUPSGI",
	"MIDDLEJET": "MIDDLEJETBUMPER", "UPPERJET": "UPPERJETBUMPER", "LOWERJET": "LOWERJETBUMPER",
	"RIGHTDROPTGTDOWN": "RIGHTDROPTARGETDOWN",
	"LOWERLEFTHOTDOGFL": "LOWERLEFTHOTDOGFLASHER", "LOWERRIGHTHOTDOGFL": "LOWERRIGHTHOTDOGFLASHER",
	"BACKPANELRIGHTUPFL": "BACKPANELRIGHTUPPERFLASHER", "BACKPANELRIGHTMIDFL": "BACKPANELRIGHTMIDDLEFLASHER", "BACKPANELRTLOWFL": "BACKPANELRIGHTLOWERFLASHER",
	"BACKPANELLEFTUPFL": "BACKPANELLEFTUPPERFLASHER", "BACKPANELLEFTMIDFL": "BACKPANELLEFTMIDDLEFLASHER", "BACKPANELLEFTLOWFL": "BACKPANELLEFTLOWERFLASHER",
	"BACKPANELMIDDLEFL": "BACKPANELMIDDLEFLASHER",
	"LOWRIGHTFLIPPERPWR": "RIGHTFLIPPERPOWER", "LOWRIGHTFLIPPERHOLD": "RIGHTFLIPPERHOLD", "LOWLEFTFLIPPERPWR": "LEFTFLIPPERPOWER", "LOWLEFTFLIPPERHOLD": "LEFTFLIPPERHOLD",
	"CENTERBUMPERPOWER": "SHIELDPOWER", "CENTERBUMPERHOLD": "SHIELDHOLD", "NEON": "NEONSABER",
}


def load_json(path: Path) -> dict[str, object]:
	return json.loads(path.read_text(encoding="utf-8"))


def read_tables(name: str) -> list[list[dict[str, str]]]:
	tables: list[list[dict[str, str]]] = []
	header: list[str] | None = None
	for line in (EXCERPTS / name).read_text(encoding="utf-8").splitlines():
		if not line.startswith("|"):
			header = None
			continue
		cells = [cell.strip() for cell in line.strip("|").split("|")]
		if header is None:
			header = cells
			tables.append([])
		elif not set("".join(cells)) <= {"-", " "}:
			tables[-1].append(dict(zip(header, cells, strict=True)))
	return tables


def letters(name: str) -> str:
	key = re.sub(r"[^A-Z0-9]", "", name.upper())
	return RENAMED.get(key, key)


class StarWarsEpisodeITests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(DEFINITION_PATH)
		cls.report = load_json(SPATIAL_REPORT_PATH)
		cls.devices: dict[tuple[str, str], dict] = {}
		for item in cls.definition["inputs"] + cls.definition["outputs"]:
			manual = next(alias["value"] for alias in item["aliases"] if alias["namespace"] == "manual.address")
			key = (item["binding"]["group"].rsplit(".", 1)[1], manual)
			assert key not in cls.devices
			cls.devices[key] = item

	def public(self, group: str) -> dict[int, dict]:
		return {item["binding"]["device"]: item for (kind, _), item in self.devices.items() if kind == group}

	def assert_name(self, printed: str, item: dict, optional: bool) -> None:
		if printed.startswith("NOT USED"):
			self.assertEqual("optional" if optional else "unused", item["availability"], item["id"])
		else:
			self.assertEqual(letters(printed), letters(item["label"]), item["id"])
			self.assertEqual("optional" if optional else "used", item["availability"], item["id"])

	def test_identity_and_variants(self) -> None:
		self.assertEqual(
			{"id": MACHINE_ID, "name": "Star Wars Episode I", "manufacturer": "Williams", "year": 1999, "kind": "physical_pinball", "model_number": "50069", "ipdb_id": 4458, "opdb_id": "GRL9r-MD34z"},
			self.definition["machine"],
		)
		self.assertEqual({"platform": "pinmame.p2k", "hardware_generation": "0x8000000000000", "inversion_applied_by_emulator": True}, self.definition["controller"])
		drivers = {driver["id"]: driver for driver in self.definition["drivers"]}
		self.assertEqual(DRIVERS, set(drivers))
		self.assertEqual(IDENTICAL_DRIVERS, {name for name, driver in drivers.items() if driver["physical_compatibility"] == "identical"})
		self.assertEqual({"identical", "compatible"}, {driver["physical_compatibility"] for driver in drivers.values()})
		self.assertTrue(all(driver["variant_notes"] for driver in drivers.values()))
		self.assertEqual("partial", self.definition["coverage"]["status"])
		self.assertEqual(["variant_differences", "spatial_placement"], self.definition["coverage"]["missing"])
		self.assertEqual({"variant_coverage", "spatial_placement"}, {name for name, state in self.definition["coverage"]["dimensions"].items() if state != "validated"})
		self.assertIn("not known", drivers["swep1_165r2"]["variant_notes"])
		self.assertEqual([], self.definition["conflicts"])

	def test_the_identity_only_record_is_gone(self) -> None:
		self.assertFalse((ROOT / "machines/partial/midway/pinball-2000-star-wars-episode-i-1-50-2003.json").exists())
		self.assertFalse((ROOT / "knowledge/midway/pinball-2000-star-wars-episode-i-1-50-2003.md").exists())
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({MACHINE_ID}, {driver["machine_id"] for driver in catalog["drivers"] if driver["id"] in DRIVERS})

	def test_the_upper_saucer_code_has_its_own_record(self) -> None:
		prototype = load_json(PROTOTYPE_PATH)
		self.assertEqual([], validate_machine(prototype, ROOT))
		self.assertEqual(PROTOTYPE_ID, prototype["machine"]["id"])
		self.assertFalse({"ipdb_id", "opdb_id", "model_number"} & set(prototype["machine"]))
		self.assertEqual([("swep1_040", "unknown")], [(driver["id"], driver["physical_compatibility"]) for driver in prototype["drivers"]])
		self.assertIn("Upper Saucer", prototype["drivers"][0]["variant_notes"])
		self.assertEqual("partial", prototype["coverage"]["status"])
		self.assertIn("identity", prototype["coverage"]["missing"])
		self.assertEqual(self.definition["controller"], prototype["controller"])
		for collection in ("inputs", "outputs", "displays", "mechanisms", "conflicts"):
			self.assertEqual([], prototype[collection])
		self.assertTrue((ROOT / prototype["knowledge"]["path"]).is_file())
		bundle = load_json(RUNTIME / "star-wars-episode-i-0-40.json")
		self.assertEqual([PROTOTYPE_ID], bundle["machine_ids"])
		readings = {row["label"]: row["interpreted_text"] for row in bundle["runtime"]["observations"]["diagnostic_snapshots"]}
		self.assertEqual("Drive 5 - Q63; Upper Saucer", readings["swep1-040-solenoid-test-1-21-01: step to drive 5"])
		catalog = load_json(ROOT / "catalog/pinmame.json")
		self.assertEqual({"swep1_040"}, {driver["id"] for driver in catalog["drivers"] if driver["machine_id"] == PROTOTYPE_ID})

	def test_every_public_address_is_listed_once(self) -> None:
		matrix = {column * 10 + row for column in range(1, 9) for row in range(1, 9)}
		self.assertEqual(matrix | {column * 10 + row for column in (0, 10, 11) for row in range(1, 9)}, set(self.public("switch")))
		self.assertEqual(set(range(1, 33)) | set(range(45, 49)) | set(range(51, 63)), set(self.public("solenoid")))
		self.assertEqual(set(range(1, 129)), set(self.public("lamp")))
		for group, expected in OPTIONAL.items():
			self.assertEqual(expected, {manual for (kind, manual), item in self.devices.items() if kind == group and item["availability"] == "optional"})

	def test_switches_match_the_printed_tables(self) -> None:
		columns, rows, cells, direct = read_tables("operations-manual-switch-tables.md")
		column = {row["Column"]: row for row in columns}
		row_wires = {row["Row"]: row for row in rows}
		listed = set()
		for cell in cells:
			for address in re.findall(r"\d\d", cell["Switch"]):
				listed.add(address)
				item = self.devices["switch", address]
				if address == "41":
					self.assertEqual("Trough Jam", item["label"])
				elif address == "24":
					self.assertEqual((letters(cell["Matrix cell"]), "unused"), (letters(item["label"]), item["availability"]))
				else:
					self.assert_name(cell["Matrix cell"], item, address in OPTIONAL["switch"])
				self.assertEqual(cell["Shaded"] == "yes", int(address) in OPTOS - {48, 52}, address)
				if item["availability"] == "unused":
					continue
				wiring = item["wiring"]
				self.assertEqual(column[address[0]]["Wire"], wiring["control_wire"], address)
				self.assertTrue(wiring["control_connection"].startswith(column[address[0]]["Connector"]), address)
				self.assertEqual(row_wires[address[1]]["Wire"], wiring["return_wire"], address)
				self.assertEqual(row_wires[address[1]]["Connector"], wiring["return_connection"], address)
		self.assertLessEqual({str(address) for address in OPTOS}, listed)
		for row in direct:
			number = int(row["Switch"].removeprefix("D"))
			public = (number - 1) % 8 + {0: 1, 1: 101, 2: 111}[(number - 1) // 8]
			item = self.devices["switch", row["Switch"]]
			self.assertEqual(public, item["binding"]["device"])
			if item["availability"] != "unused":
				self.assert_name(row["Name"], item, row["Switch"] in OPTIONAL["switch"])
				self.assertEqual(row["Wire"].replace("ORN", "ORG"), item["wiring"]["drive_wire"], row["Switch"])
				self.assertEqual(row["Connector"], item["wiring"]["drive_connection"].split(" ")[0], row["Switch"])

	def test_contact_construction(self) -> None:
		switches = self.public("switch")
		self.assertEqual(OPTOS, {address for address, item in switches.items() if item.get("normally_closed")})
		self.assertEqual(OPTOS, {address for address, item in switches.items() if item["physical"].get("switch_type") == "opto"})
		for address, item in switches.items():
			with self.subTest(switch=address):
				if item["availability"] == "unused":
					self.assertNotIn("normally_closed", item)
				else:
					self.assertIs(address in OPTOS, item["normally_closed"])
					self.assertRegex(item["physical"]["notes"], r"\b1 (while|=|when)|: 1 ")
		self.assertEqual(("switch", "unused"), (switches[24]["kind"], switches[24]["availability"]))
		self.assertIn("J6 Not Used", switches[24]["physical"]["notes"])
		self.assertNotIn("part_number", json.dumps(switches[24]))
		self.assertIn("A-23024", json.dumps(switches[112]))
		self.assertEqual(["used", "optional", "used", "optional"], [switches[address]["availability"] for address in range(1, 5)])
		for left in (105, 106):
			self.assertIn("E.O.S.", switches[left]["label"])
			self.assertFalse(switches[left]["normally_closed"])

	def test_lamps_match_the_printed_tables(self) -> None:
		tables = read_tables("operations-manual-lamp-tables.md")
		self.assertEqual(6, len(tables))
		seen = set()
		for columns, rows, cells in (tables[:3], tables[3:]):
			column = {row["Column"]: row for row in columns}
			lines = {row["Row"]: row for row in rows}
			for cell in cells:
				manual = cell["Item"]
				seen.add(manual)
				item = self.devices["lamp", manual]
				self.assertEqual((int(manual[0]) - 1) * 16 + (8 if manual[2] == "B" else 0) + int(manual[1]), item["binding"]["device"])
				self.assert_name(cell["Matrix cell"], item, manual in OPTIONAL["lamp"])
				if item["availability"] == "unused":
					self.assertEqual({"status": "not_applicable", "reason": "unused"}, {key: item["spatial"][key] for key in ("status", "reason")})
					continue
				drive, sink = column[manual[0] + manual[2]], lines[manual[1:]]
				wiring = json.dumps(item["wiring"])
				cabinet = manual in {"13A", "21A", "23A", "24A"}
				for part in (drive, sink):
					for field in ("Wire", "Connector", "Transistor"):
						value = part[field]
						if cabinet and field == "Connector":
							self.assertTrue(value.startswith("J108-"))
							value = f"J109-{value[5:]}"
						self.assertIn(f'"{value}"', wiring, manual)
		self.assertEqual({f"{column}{row}{bank}" for column in range(1, 9) for row in range(1, 9) for bank in "AB"}, seen)

	def test_drives_match_the_printed_table(self) -> None:
		(rows,) = read_tables("operations-manual-solenoid-table.md")
		self.assertEqual(set(range(1, 29)) | set(range(33, 42)), {int(row["Sol No."]) for row in rows})
		for row in rows:
			drive = int(row["Sol No."])
			item = self.devices["solenoid", str(drive)]
			with self.subTest(drive=drive):
				self.assertEqual(drive if drive <= 32 else drive + 12 if drive <= 36 else drive + 14, item["binding"]["device"])
				self.assert_name(row["Solenoid Function"], item, drive == 5)
				wiring = item["wiring"]
				self.assertEqual(row["Drive Transistor"], wiring["driver_transistor"])
				self.assertEqual(row["Drive Wire Color"], wiring["drive_wire"])
				self.assertEqual(row["Power Wire Color"], wiring["power_wire"])
				if drive != 5:
					self.assertEqual(row["Drive to Playfield"], wiring["drive_connection"])
					self.assertEqual(row["Power to Playfield"], wiring["power_connection"])
		self.assertEqual({15: 2}, {drive: len(item["spatial"]["placements"]) for drive, item in self.public("solenoid").items() if len(item["spatial"].get("placements", [])) > 1})

	def test_the_board_drives_match_the_schematic(self) -> None:
		text = (EXCERPTS / "schematics-power-driver-board.md").read_text(encoding="utf-8")
		drives = self.public("solenoid")
		for address, signal, kind, availability, connection in (
			(29, '"Health LED"', "lamp", "used", "U33-18"), (30, '"RELAYCTR"', "relay", "used", "U33-13"),
			(31, '"COUNTER"', "coil", "optional", "J117-7"), (32, '"-LMPTCTR"', "control_signal", "used", "U33-15"),
		):
			item = drives[address]
			(row,) = [line for line in text.splitlines() if f": DRV {address}," in line]
			self.assertIn(signal, row)
			self.assertEqual((kind, availability, connection), (item["kind"], item["availability"], item["wiring"]["drive_connection"]))
			if connection.startswith("U33"):
				self.assertIn(f"(pin {connection[4:]}): DRV {address}", row)
			self.assertEqual("not_applicable", item["spatial"]["status"])
		self.assertIn("COUNTER goes to J117 pin 7.", text)

	def test_names_agree_with_the_service_tests(self) -> None:
		bundle = load_json(RUNTIME / "star-wars-episode-i-1-50-service-tests.json")
		self.assertEqual([MACHINE_ID], bundle["machine_ids"])
		self.assertEqual(["swep1_150"], bundle["driver_ids"])
		observations = bundle["runtime"]["observations"]
		drive_map = observations["physical_service_solenoid_to_public"]
		drives, lamps, switches = {}, {}, {}
		for row in bundle["runtime"]["observations"]["diagnostic_snapshots"]:
			if match := re.match(r"Drive (\d+)(?: - \S+)?; ([^;]+)", row["interpreted_text"]):
				drives[match[1]] = (drive_map[match[1]], match[2])
			elif match := re.match(r"Lamp (\d\d[AB]); ([^;]+)", row["interpreted_text"]):
				column, line, bank = match[1]
				lamps[match[1]] = ((int(column) - 1) * 16 + (8 if bank == "B" else 0) + int(line), match[2])
			elif match := re.match(r"Last:\((\w+)\) ([^;]+)", row["interpreted_text"]):
				held = re.search(r"hold (?:public switch (\d+)|the (\w+) input|(KEYCODE_3))", row["label"])
				public = int(held[1]) if held[1] else KEY_ADDRESSES[held[2] or held[3]]
				if public in {48, 52}:
					continue
				self.assertEqual((public, match[2]), switches.setdefault(match[1], (public, match[2])))
		self.assertEqual((37, 107), (len(drives), len(lamps)))
		self.assertEqual(56, len(switches))
		self.assertLessEqual({public for public, _ in lamps.values()}, set(observations["lamp_addresses_seen"]))
		self.assertLessEqual(set(KEY_ADDRESSES.values()), {public for public, _ in switches.values()})
		short = ((r"\bSling$", "Slingshot"), (r"\bJet$", "Jet Bumper"), (r"\bfl\.", "Flasher"), (r"\bInlanes\b", "Inlane"), (r"^Neon$", "Neon Saber"), (r"^Coin Door$", "Coin Door Illumination"))
		for group, names in (("solenoid", drives), ("lamp", lamps), ("switch", switches)):
			for address, (public, name) in names.items():
				item = self.public(group)[public]
				with self.subTest(group=group, address=address):
					self.assertIs(self.devices[group, address], item)
					if name == "Not Used" or address in {"D15", "D16"}:
						self.assertIn(item["availability"], {"unused", "optional"})
						continue
					for pattern, full in short:
						name = re.sub(pattern, full, name, flags=re.IGNORECASE)
					self.assertEqual(re.sub(r"[^A-Z0-9]", "", name.upper()), re.sub(r"[^A-Z0-9]", "", item["label"].upper()))
		for source in self.definition["sources"]:
			if source["uri"].startswith("internal:"):
				path = ROOT / source["uri"].removeprefix("internal:")
				self.assertEqual(source["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())

	def test_play_rules_rest_on_retained_runs(self) -> None:
		runs = load_json(RUNTIME / "star-wars-episode-i-1-50-gameplay.json")["runtime"]["observations"]["runs"]
		fired = {(name, action["label"]): action["transitioned_solenoid_addresses"] for name, run in runs.items() for action in run["named_action_observations"]}
		for target in ("upper", "middle", "lower"):
			self.assertIn(4, fired["swep1-targets-ramps-popper-01", f"hit the {target} target of the right bank"])
		self.assertEqual([9], fired["swep1-saucer-locks-01", "wait for the trough to serve another ball"])
		self.assertEqual([1, 16], fired["swep1-saucer-locks-01", "third ball rolls over the right inlane"])
		self.assertIn(5, fired["swep1-ball-search-01", "wait for the ball search to reach drive 5"])

	def test_each_ramp_returns_on_its_own_side(self) -> None:
		text = next(item["behavior"] for item in self.definition["mechanisms"] if item["id"] == "mechanism.main-ramps")
		self.assertIn("enters on the left closes 46, then 55, and drops onto the left inlane at its rollover 26", text)
		self.assertIn("enters on the right closes 47, 56 and 17", text)
		quotes = (EXCERPTS / "player-rule-sheets.md").read_text(encoding="utf-8")
		self.assertIn("Balls sent up the left ramp end up here.", quotes)
		self.assertIn("The ball is returned here after going up the right ramp.", quotes)

	def test_mechanisms(self) -> None:
		mechanisms = {item["id"].removeprefix("mechanism."): item for item in self.definition["mechanisms"]}
		self.assertEqual(
			{
				"ball-trough", "ball-shooter", "skill-shot-ramp", "left-saucer", "right-saucer", "shield", "shield-popper", "shield-targets",
				"left-drop-target", "right-drop-target", "magnet", "left-slingshot", "right-slingshot", "upper-jet", "middle-jet", "lower-jet",
				"left-flipper", "right-flipper", "captive-ball", "main-ramps", "laser-tunnels", "neon-saber",
			},
			set(mechanisms),
		)
		known = {item["id"] for item in self.devices.values()}
		number = {item["id"]: (group, manual) for (group, manual), item in self.devices.items()}
		linked = lambda name: {number[ref] for ref in re.findall(r'"((?:switch|driver|lamp|coil)\.[^"]+)"', json.dumps(mechanisms[name])) if ref in known}
		self.assertEqual({("solenoid", "37"), ("solenoid", "38"), ("switch", "57"), ("switch", "58")}, linked("shield"))
		self.assertEqual({("solenoid", "8"), ("switch", "51")}, linked("shield-popper"))
		self.assertEqual({("solenoid", "2"), ("solenoid", "3"), ("switch", "15")}, linked("left-drop-target"))
		self.assertEqual({("solenoid", "6"), ("solenoid", "7"), ("switch", "25")}, linked("right-drop-target"))
		self.assertEqual({("solenoid", "1"), ("switch", "37")}, linked("left-saucer"))
		self.assertEqual({("solenoid", "16"), ("switch", "38")}, linked("right-saucer"))
		for side, coil, switch, jet in (("upper", "12", "63", 0), ("middle", "13", "64", 0), ("lower", "14", "65", 0)):
			self.assertEqual({("solenoid", coil), ("switch", switch)}, {ref for ref in linked(f"{side}-jet") if ref[0] != "lamp"})

	def test_the_resting_shield_blocks_the_popper(self) -> None:
		shield = next(item for item in self.definition["mechanisms"] if item["id"] == "mechanism.shield")
		text = json.dumps(shield)
		self.assertIn("rest position", text)
		self.assertIn("rolls under it into the popper", text)
		knowledge = (ROOT / self.definition["knowledge"]["path"]).read_text(encoding="utf-8")
		self.assertIn("closes the way to the\n  popper. The coil lifts it", knowledge)
		manual = (EXCERPTS / "operations-manual-mechanism-assemblies.md").read_text(encoding="utf-8")
		self.assertIn("If the shield is disabled it will remain down, which means that no balls will reach the shield popper.", manual)

	def test_placements(self) -> None:
		placements = []
		for (group, manual), item in self.devices.items():
			spatial = item["spatial"]
			if spatial["status"] == "not_applicable":
				self.assertNotIn("placements", spatial)
				continue
			self.assertEqual("observed" if (group, manual) == ("lamp", "37B") else "validated", spatial["status"], item["id"])
			for placement in spatial["placements"]:
				placements.append(placement["id"])
				self.assertEqual("playfield", placement["space"])
				for axis in "xy":
					self.assertTrue(0 <= placement[axis] <= 1, placement["id"])
		self.assertEqual(len(placements), len(set(placements)))
		self.assertEqual(104, sum(len(item["spatial"].get("placements", [])) for (group, _), item in self.devices.items() if group == "lamp"))
		drawing = {"manual.swe1.operations-1999"}
		photographed = {("switch", "61"), ("switch", "62"), ("lamp", "37B"), ("lamp", "77A"), ("solenoid", "39"), ("solenoid", "40")}
		self.assertEqual(
			photographed,
			{key for key, item in self.devices.items() if any("human-review.swe1.ipdb-playfield-photos" in p["provenance"]["source_refs"] for p in item["spatial"].get("placements", []))},
		)
		self.assertTrue(all(drawing <= set(p["provenance"]["source_refs"]) for item in self.devices.values() for p in item["spatial"].get("placements", [])))
		at = lambda group, manual: tuple(self.devices[group, manual]["spatial"]["placements"][0][axis] for axis in "xy")
		# Sides and depth, against the prose of the manual rather than its drawing.
		self.assertLess(at("switch", "16")[0], at("switch", "26")[0])
		self.assertLess(at("switch", "17")[0], at("switch", "27")[0])
		self.assertLess(at("switch", "27")[0], at("switch", "18")[0])
		for left, right in (("37", "38"), ("46", "47"), ("15", "25"), ("61", "62")):
			self.assertLess(at("switch", left)[0], at("switch", right)[0])
		self.assertLess(at("switch", "51")[1], at("switch", "58")[1])
		self.assertLess(at("switch", "63")[1], at("switch", "65")[1])
		for coil, switch in (("1", "37"), ("16", "38"), ("8", "51"), ("12", "63"), ("13", "64"), ("14", "65")):
			(x, y), (u, v) = at("solenoid", coil), at("switch", switch)
			self.assertLess(((x - u) * 0.5) ** 2 + (y - v) ** 2, 0.05 ** 2, coil)

	def test_each_slingshot_has_two_contacts(self) -> None:
		from curate_star_wars_episode_i_spatial import FRAMES, SLINGSHOT_ARM_PIXELS, SLINGSHOT_CONTACTS

		doubled = {key for key, item in self.devices.items() if key[0] == "switch" and len(item["spatial"].get("placements", [])) > 1}
		self.assertEqual({("switch", "61"), ("switch", "62")}, doubled)
		left, top, right, bottom = FRAMES["switches"]
		for address, contacts in SLINGSHOT_CONTACTS.items():
			rear, front = ((placement["x"], placement["y"]) for placement in self.devices["switch", str(address)]["spatial"]["placements"])
			for one, other in contacts:
				self.assertLess(max(abs(a - b) for a, b in zip(one, other)), 0.002)
			x, y = SLINGSHOT_ARM_PIXELS[address]
			arm = ((x - left) / (right - left), (y - top) / (bottom - top))
			self.assertTrue(rear[1] < arm[1] < front[1])
			self.assertTrue(min(rear[0], front[0]) < arm[0] < max(rear[0], front[0]))
			self.assertEqual(rear, tuple(round(sum(axis) / 2, 3) for axis in zip(*contacts[0])))
			excerpt = (EXCERPTS / "playfield-photographs.md").read_text(encoding="utf-8")
			for reading in (value for contact in contacts for value in contact):
				self.assertIn("{:.4f}, {:.4f}".format(*reading), excerpt)

	def test_the_normalization_reproduces_a_placement(self) -> None:
		from curate_star_wars_episode_i_spatial import FRAMES, SWITCH_PIXELS

		left, top, right, bottom = FRAMES["switches"]
		x, y = SWITCH_PIXELS[16]
		placement = self.devices["switch", "16"]["spatial"]["placements"][0]
		self.assertAlmostEqual((x - left) / (right - left), placement["x"], delta=0.0006)
		self.assertAlmostEqual((y - top) / (bottom - top), placement["y"], delta=0.0006)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_the_evidence_checks_reject_moved_events(self) -> None:
		import star_wars_episode_i_runtime_evidence as tool

		evidence = tool.Evidence(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]))
		def moved(run: str, kind: str, number: int, after: float, delta: float) -> None:
			for event in evidence.runs[run]["events"]:
				if (event["event"], event.get("number")) == (kind, number) and event["time_s"] > after:
					event["time_s"] = round(event["time_s"] + delta, 3)

		lamp_test, shield = "swep1-single-lamp-test-02", "swep1-shield-lift-05"
		evidence.check_board_outputs(lamp_test)
		moved(lamp_test, "solenoid", 32, 20, 35)
		with self.assertRaisesRegex(RuntimeError, "does not pulse during 'open Single Lamp"):
			evidence.check_board_outputs(lamp_test)
		evidence.check_shield_cycle(shield)
		run = evidence.runs[shield]
		events = run["events"]
		for kind, number, state, nth in (("solenoid", 51, 0, 1), ("solenoid", 52, 0, 1), ("switch", 57, 1, 1), ("switch", 57, 0, 1), ("switch", 51, 0, 0), ("solenoid", 8, 1, 0), ("solenoid", 9, 1, 0), ("solenoid", 9, 1, 1), ("switch", 41, 1, 0), ("switch", 41, 0, 0), ("switch", 41, 0, 1), ("switch", 45, 0, 1), ("switch", 18, 1, 0), ("switch", 18, 1, 1), ("switch", 18, 0, 0)):
			found = [event for event in events if (event["event"], event.get("number"), event.get("state")) == (kind, number, state)]
			run["events"] = [event for event in events if event is not found[nth]]
			with self.subTest(missing=(kind, number, state)), self.assertRaises(RuntimeError):
				evidence.check_shield_cycle(shield)
		run["events"] = events
		moved(shield, "switch", 57, 60, -0.35)
		with self.assertRaisesRegex(RuntimeError, "another order"):
			evidence.check_shield_cycle(shield)
		coins = "swep1-direct-coins-03"
		evidence.check_coin_inputs(coins)
		evidence.readings[coins][14]["reading"] = "1 1/2 Credits. - Press Start"
		with self.assertRaisesRegex(RuntimeError, "leaves 1 1/2"):
			evidence.check_coin_inputs(coins)
		flippers = "swep1-solenoid-test-48-23-02"
		evidence.solenoid_test(flippers)
		for drive, mirror in ((33, 46), (35, 48)):
			step = next(step for step in evidence.runs[flippers]["steps"] if step["label"].endswith(f"to drive {drive}"))
			outputs = step["transitions"]["solenoids"]
			step["transitions"]["solenoids"] = [item for item in outputs if item["number"] != mirror]
			with self.subTest(drive=drive), self.assertRaisesRegex(RuntimeError, f"drive {drive} fired"):
				evidence.solenoid_test(flippers)
			step["transitions"]["solenoids"] = outputs

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_the_lamp_test_marks_the_shooter_lamp_at_its_placement(self) -> None:
		from PIL import Image

		frames = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "star-wars-episode-i-1999/runtime/swep1-single-lamp-test-02/frames"
		pairs = {}
		for path in frames.glob("*-step-to-lamp-*.png"):
			lamp = re.search(r"lamp-(\d\d[ab])", path.name)[1].upper()
			spatial = self.devices["lamp", lamp]["spatial"]
			if "placements" not in spatial:
				continue
			with Image.open(path) as image:
				picture = image.convert("RGB").crop((425, 0, 640, 480))
			points = [(i % 215, i // 215) for i, (r, g, b) in enumerate(zip(*[iter(picture.tobytes())] * 3)) if g > 200 and r < 60 and b < 60]
			if points:
				mark = tuple(sum(axis) / len(points) for axis in zip(*points))
				pairs[lamp] = (mark, tuple(spatial["placements"][0][axis] for axis in "xy"))
		shooter = pairs.pop("37B")

		def line(rows: list[tuple[float, float]]) -> tuple[float, float]:
			mean = [sum(axis) / len(rows) for axis in zip(*rows)]
			slope = sum((a - mean[0]) * (b - mean[1]) for a, b in rows) / sum((a - mean[0]) ** 2 for a, _ in rows)
			return slope, mean[1] - slope * mean[0]

		used = dict(pairs)
		for _ in range(6):
			fits = [line([(mark[axis], place[axis]) for mark, place in used.values()]) for axis in (0, 1)]
			fitted = lambda mark: tuple(slope * value + offset for (slope, offset), value in zip(fits, mark))
			used = {lamp: pair for lamp, pair in pairs.items() if sum((a - b) ** 2 for a, b in zip(fitted(pair[0]), pair[1])) < 0.03 ** 2}
		self.assertGreaterEqual(len(used), 80)
		x, y = fitted(shooter[0])
		self.assertAlmostEqual(shooter[1][0], x, delta=0.02)
		self.assertAlmostEqual(shooter[1][1], y, delta=0.02)
		self.assertGreater(x - 0.693, 0.2)

	def test_spatial_report(self) -> None:
		self.assertEqual("pinmame-spatial-blockers", self.report["format"])
		self.assertEqual(MACHINE_ID, self.report["machine_id"])
		self.assertEqual(["variant_differences", "variant_differences", "spatial_placement"], [blocker["dimension"] for blocker in self.report["unresolved_blockers"]])
		self.assertTrue(all("Resolution path: " in blocker["blocker"] for blocker in self.report["unresolved_blockers"]))
		self.assertEqual("remain_partial", self.report["promotion_decision"]["decision"])

	def test_no_reference_to_the_other_pinball_2000_game(self) -> None:
		text = json.dumps({key: value for key, value in self.definition.items() if key not in {"sources", "drivers"}})
		self.assertNotRegex(text, r"(?i)martian|\brfm\b|revenge from mars")
		self.assertNotRegex(json.dumps(self.definition["sources"]), r'"id": "[^"]*rfm')

	def test_excerpts_are_pinned(self) -> None:
		excerpts = [excerpt for source in self.definition["sources"] for excerpt in source.get("excerpts", [])]
		self.assertEqual(len(excerpts), len({excerpt["id"] for excerpt in excerpts}))
		used = {Path(excerpt[key]).name for excerpt in excerpts for key in ("path", "image") if key in excerpt}
		self.assertLessEqual({path.name for path in EXCERPTS.iterdir()}, used)

	def test_the_curator_reproduces_the_record_and_refuses_drift(self) -> None:
		import curate_star_wars_episode_i as curator

		self.assertEqual(curator.expected_files(), curator.expected_files())
		curator.check()
		with tempfile.TemporaryDirectory() as directory:
			changed = Path(directory) / "definition.json"
			changed.write_bytes(DEFINITION_PATH.read_bytes().replace(b'"year": 1999', b'"year": 2003', 1))
			with mock.patch.object(curator, "DEFINITION_PATH", changed), mock.patch.object(curator, "ROOT", Path(directory)), mock.patch.object(curator, "expected_files", return_value={changed: DEFINITION_PATH.read_text(encoding="utf-8")}), mock.patch.object(curator, "evidence_errors", side_effect=list):
				with self.assertRaisesRegex(SystemExit, "stale definition.json"):
					curator.check()
				with self.assertRaisesRegex(SystemExit, "refusing to overwrite"):
					curator.write(False)

	def test_no_partial_record_is_written_beside_a_promoted_or_changed_one(self) -> None:
		import curate_star_wars_episode_i as curator

		with tempfile.TemporaryDirectory() as directory:
			root = Path(directory)
			current, prototype, promoted = root / "definition.json", root / "prototype.json", root / "promoted.json"
			files = {current: "{}\n", prototype: "{}\n"}
			current.write_bytes(b"{}\n")
			prototype.write_bytes(b'{"changed": true}\n')
			patches = {"DEFINITION_PATH": current, "PROTOTYPE_PATH": prototype, "AUTHOR_READY_PATHS": [promoted], "OBSOLETE_PATHS": [promoted], "ROOT": root}
			with mock.patch.multiple(curator, **patches), mock.patch.object(curator, "expected_files", return_value=files), mock.patch.object(curator, "evidence_errors", side_effect=list):
				with self.assertRaisesRegex(SystemExit, "refusing to overwrite prototype.json"):
					curator.write(False)
				promoted.write_bytes(b"{}\n")
				for replace in (False, True):
					with self.assertRaisesRegex(SystemExit, "beside promoted.json"):
						curator.write(replace)
				with self.assertRaisesRegex(SystemExit, "obsolete promoted.json"):
					curator.check()

	def test_a_changed_excerpt_is_refused(self) -> None:
		import curate_star_wars_episode_i as curator

		excerpts = curator.manual_excerpts()
		excerpts[MANUAL][0]["sha256"] = "f" * 64
		with mock.patch.object(curator, "manual_excerpts", return_value=excerpts):
			self.assertTrue(any("hash mismatch" in error for error in curator.evidence_errors()))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_runtime_evidence_rebuilds_from_the_raw_runs(self) -> None:
		import star_wars_episode_i_runtime_evidence as evidence

		evidence.check(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_retained_photographs(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "star-wars-episode-i-1999/ipdb-photos"
		source = next(source for source in self.definition["sources"] if source["id"] == "human-review.swe1.ipdb-playfield-photos")
		self.assertEqual(source["sha256"], check_manifest(root, "swep1_150"))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_retained_rule_sheets(self) -> None:
		root = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "star-wars-episode-i-1999/rulesheets"
		check_manifest(root, "swep1_150")
		sheets = [source for source in self.definition["sources"] if source["id"].startswith("rulesheet.")]
		self.assertEqual(3, len(sheets))
		for source in sheets:
			name = source["locator"].rsplit("/", 1)[1]
			self.assertEqual(source["sha256"], hashlib.sha256((root / name).read_bytes()).hexdigest())

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
	def test_runtime_evidence_is_not_written_from_unpinned_runs(self) -> None:
		import star_wars_episode_i_runtime_evidence as evidence

		with tempfile.TemporaryDirectory() as directory, mock.patch.object(evidence, "RUNTIME_MANIFEST_SHA", "f" * 64):
			with self.assertRaisesRegex(RuntimeError, "not the pinned"):
				evidence.write(Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]), Path(directory))
			self.assertEqual([], list(Path(directory).iterdir()))

	@unittest.skipUnless(os.environ.get("PINMAME_MANUALS_ROOT"), "PINMAME_MANUALS_ROOT is not set")
	def test_retained_manuals(self) -> None:
		root = Path(os.environ["PINMAME_MANUALS_ROOT"])
		checked = 0
		for source in self.definition["sources"]:
			if str(source.get("uri", "")).startswith("external:pinmame-manuals/"):
				path = root / source["uri"].removeprefix("external:pinmame-manuals/")
				self.assertEqual(source["sha256"], hashlib.sha256(path.read_bytes()).hexdigest(), path.name)
				checked += 1
		self.assertEqual(5, checked)


if __name__ == "__main__":
	unittest.main()

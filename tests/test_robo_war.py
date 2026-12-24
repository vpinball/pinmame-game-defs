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
sys.path.insert(0, str(ROOT / "tools"))
import curate_robo_war as curator  # noqa: E402
import drawing_callouts  # noqa: E402
import photo_fit  # noqa: E402
from build_external_evidence_manifest import write_manifest  # noqa: E402
from pinmame_game_defs.conflicts import unresolved_conflicts  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

EXCERPTS = ROOT / "evidence/excerpts" / curator.MACHINE_ID
SCENARIOS = ROOT / "tools/harness-scenarios/gts80/robo-war-1988"


def jpeg_size(data: bytes) -> list[int]:
	"""Width and height from the frame header of a JPEG file."""
	offset = 2
	while data[offset + 1] not in {0xC0, 0xC1, 0xC2}:
		offset += 2 + int.from_bytes(data[offset + 2:offset + 4], "big")
	return [int.from_bytes(data[offset + 7:offset + 9], "big"), int.from_bytes(data[offset + 5:offset + 7], "big")]


class RoboWarDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.READY)
		cls.devices = {(d["binding"]["group"].rsplit(".", 1)[-1], d["binding"]["device"]): d for d in cls.definition["inputs"] + cls.definition["outputs"]}
		cls.by_id = {d["id"]: d for d in cls.definition["inputs"] + cls.definition["outputs"]}
		cls.sources = {s["id"]: s for s in cls.definition["sources"]}

	def test_identity_variants_and_unique_catalog_claim(self) -> None:
		machine = self.definition["machine"]
		self.assertEqual(("Robo-War", "Gottlieb", 1988, "714", 1975, "GryK3-MQrWk"),
		                 (machine["name"], machine["manufacturer"], machine["year"], machine["model_number"], machine["ipdb_id"], machine["opdb_id"]))
		expected = {"robowars", "robowarf", "robowffp", "robowrfp"}
		drivers = {d["id"]: d for d in self.definition["drivers"]}
		self.assertEqual(expected, set(drivers))
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in drivers.values()))
		self.assertTrue(all(drivers[d]["clone_of"] == "robowars" for d in expected - {"robowars"}))
		self.assertEqual("pinmame.gts80b", self.definition["controller"]["platform"])
		claimants = []
		for path in (ROOT / "machines").rglob("*.json"):
			record = load_json(path)
			if expected & {d["id"] for d in record.get("drivers", [])}:
				claimants.append(record["machine"]["id"])
		self.assertEqual([curator.MACHINE_ID], claimants)

	def test_complete_ranges_and_unused_cells_are_proved_by_the_matrix_sheet(self) -> None:
		for group, addresses in curator.EXPECTED.items():
			self.assertEqual(addresses, {n for (g, n) in self.devices if g == group.rsplit(".", 1)[-1]}, group)
		blank = {10 * s + r for s in range(3) for r in range(8)} - {6, 7, 16, 17, 27}
		for number in sorted(blank | {32, 34, 67, 77}):
			cell = self.devices["switch", number]
			self.assertEqual(("switch", "unused", "unused"), (cell["kind"], cell["availability"], cell["spatial"]["reason"]), number)
			self.assertNotIn("normally_closed", cell)
			self.assertIn("not fitment evidence", cell["physical"]["notes"])
		cabinet = {7: "service.button", 17: "cabinet.coin", 27: "cabinet.coin", 37: "cabinet.coin", 47: "cabinet.start", 57: "cabinet.tilt"}
		for number, role in cabinet.items():
			cell = self.devices["switch", number]
			self.assertEqual("used", cell["availability"])
			self.assertEqual([role], cell["roles"])
			self.assertFalse(cell["normally_closed"])
			if number != 57:
				self.assertEqual("cabinet_or_service", cell["spatial"]["reason"])
		# The tilt address also carries the playboard contact, the only one of its three with a placement.
		tilt = self.devices["switch", 57]
		self.assertEqual(3, tilt["physical"]["quantity"])
		self.assertEqual(["switch.tilt.playboard-contact"], [p["id"] for p in tilt["spatial"]["placements"]])
		self.assertIn("The two cabinet contacts are in the cabinet and have no placement", tilt["physical"]["notes"])
		for number in set(range(30, 77)) - {32, 34, 37, 47, 57, 67} - {38, 39, 48, 49, 58, 59, 68, 69}:
			cell = self.devices["switch", number]
			self.assertEqual("used", cell["availability"], number)
			self.assertFalse(cell["normally_closed"], number)

	def test_flipper_buttons_copies_and_slam_polarity(self) -> None:
		for copy_address, button in ((6, 114), (16, 112)):
			copy_cell = self.devices["switch", copy_address]
			self.assertEqual("virtual", copy_cell["kind"])
			self.assertIn(str(button), copy_cell["physical"]["notes"])
			self.assertFalse(self.devices["switch", button]["normally_closed"])
			# Folio 49 fits the advance pushbuttons apart from the flipper switch assemblies.
			self.assertIn("item 26", self.devices["switch", button]["physical"]["notes"])
			self.assertNotIn("same button", self.devices["switch", button]["physical"]["notes"])
		self.assertEqual(["flipper.lower.left.button"], self.devices["switch", 114]["roles"])
		self.assertEqual(["flipper.lower.right.button"], self.devices["switch", 112]["roles"])
		for number in (111, 113, 115, 116, 117, 118):
			self.assertEqual(("virtual", "unused"), (self.devices["switch", number]["kind"], self.devices["switch", number]["availability"]))
		slam = self.devices["switch", -1]
		self.assertTrue(slam["normally_closed"])
		self.assertFalse(slam["initial_active"])
		self.assertTrue(self.devices["switch", 56]["initial_active"])
		self.assertEqual("used", self.devices["switch", 46]["availability"])
		self.assertIn("RIGHT FLIPPER SWITCH", self.devices["switch", 46]["physical"]["notes"])
		# Lamps 23-26 were all lit when the probe pulsed 46, so it shows no rotation.
		self.assertIn("shows no rotation", self.devices["switch", 46]["physical"]["notes"])
		for number in range(45, 49):
			self.assertEqual("virtual", self.devices["solenoid", number]["kind"])

	def test_dip_banks_and_unread_sound_inputs(self) -> None:
		for number in range(1, 33):
			dip = self.devices["dip", number]
			self.assertEqual(("dip_switch", "used"), (dip["kind"], dip["availability"]))
			self.assertTrue(dip["label"].endswith(f"(S{number})"))
		self.assertIn("Balls per Game", self.devices["dip", 25]["label"])
		for number in range(33, 43):
			dip = self.devices["dip", number]
			self.assertEqual(("virtual", "unused"), (dip["kind"], dip["availability"]))
			self.assertIn("rom.robo-war-sound-dip-scan", dip["provenance"]["source_refs"])

	def test_relays_coils_on_lamp_drivers_and_the_s_multiplex(self) -> None:
		for number, label in ((0, "Q"), (1, "T"), (12, "S"), (13, "A")):
			relay = self.devices["lamp", number]
			self.assertEqual("relay", relay["kind"])
			self.assertTrue(relay["label"].endswith(label) or f" {label}" in relay["label"], relay["label"])
			if number == 13:
				self.assertEqual({"effect"}, {p["role"] for p in relay["spatial"]["placements"]})
			else:
				self.assertEqual("internal_nonvisual", relay["spatial"]["reason"])
			# The relay test holds Q on while it pulses the others, so none is energized alone.
			self.assertNotIn("alone", relay["physical"]["notes"])
		self.assertIn("holds it on into the solenoid test", self.devices["lamp", 0]["physical"]["notes"])
		self.assertEqual(("coil", "16570"), (self.devices["lamp", 2]["kind"], self.devices["lamp", 2]["physical"]["part_number"]))
		self.assertEqual(("coil", "17875"), (self.devices["lamp", 14]["kind"], self.devices["lamp", 14]["physical"]["part_number"]))
		self.assertEqual("control_signal", self.devices["lamp", 4]["kind"])
		gated = {r["destination"] for r in self.definition["relationships"] if r["source"] == "relay.switching-s"}
		self.assertEqual({self.devices["solenoid", n]["id"] for n in (1, 2, 3, 5, 6)}, gated)
		self.assertTrue(all(r["kind"] == "relay_gated" for r in self.definition["relationships"] if r["source"] == "relay.switching-s"))
		inverted = [r for r in self.definition["relationships"] if r["kind"] == "inverted"]
		self.assertEqual([("relay.tilt-t", "gi.playboard-illumination")], [(r["source"], r["destination"]) for r in inverted])
		for number in (1, 2, 5, 6):
			coil = self.devices["solenoid", number]
			self.assertEqual("coil", coil["kind"])
			self.assertIn("Dome", coil["label"])
			self.assertIn("lamp 12 = 0", coil["physical"]["notes"])
		self.assertEqual(("flasher", "flasher"), (self.devices["solenoid", 4]["kind"], self.devices["solenoid", 7]["kind"]))
		self.assertEqual(["cabinet.knocker"], self.devices["solenoid", 8]["roles"])

	def test_lamp_driver_provisions_without_loads_stay_unused_and_mirrors_stay_virtual(self) -> None:
		for number in range(48, 52):
			lamp = self.devices["lamp", number]
			self.assertEqual(("lamp", "unused"), (lamp["kind"], lamp["availability"]))
			self.assertIn(f"complement of lamp {number - 4}", lamp["physical"]["notes"])
			self.assertIn("E-25887", lamp["physical"]["notes"])
		for number in range(52, 61):
			self.assertEqual(("virtual", "used"), (self.devices["lamp", number]["kind"], self.devices["lamp", number]["availability"]))
		for number in range(61, 64):
			self.assertEqual(("virtual", "unused"), (self.devices["lamp", number]["kind"], self.devices["lamp", number]["availability"]))
		for number in range(15, 19):
			lamp = self.devices["lamp", number]
			self.assertEqual(2, lamp["physical"]["quantity"])
			placements = lamp["spatial"]["placements"]
			# Two sockets side by side under the one oval insert.
			left, right = placements
			self.assertEqual([f"{lamp['id']}.l{number}.bulb-1", f"{lamp['id']}.l{number}.bulb-2"], [left["id"], right["id"]])
			self.assertAlmostEqual(0.043, right["x"] - left["x"], delta=0.003)
			self.assertAlmostEqual(left["y"], right["y"], delta=0.002)
		lamps = [d for d in self.definition["outputs"] if d["binding"]["group"] == "pinmame.output.lamp" and d["kind"] == "lamp" and "placements" in d.get("spatial", {})]
		self.assertEqual(41, len(lamps))
		for lamp in lamps:
			self.assertNotIn("stays observed", lamp["physical"]["notes"], lamp["id"])
			for placement in lamp["spatial"]["placements"]:
				self.assertEqual("validated", placement["provenance"]["status"], placement["id"])
				photos = [ref for ref in placement["provenance"]["source_refs"] if ref.startswith("photo.")]
				self.assertGreaterEqual(len(photos), 2, placement["id"])
				self.assertTrue({"photo.robo-war.reproduction-board", "photo.robo-war.bare-underside"} & set(photos), placement["id"])
		for number, bumper in ((45, "Bumper1"), (46, "Bumper2"), (47, "Bumper3")):
			self.assertEqual([f"{self.devices['lamp', number]['id']}.{bumper.lower()}"], [p["id"] for p in self.devices["lamp", number]["spatial"]["placements"]])
		self.assertIn("l5a, a bulb-mode glow light", self.devices["lamp", 5]["physical"]["notes"])
		self.assertIn("LEFT OUT ROLLOVER, SPECIAL", self.devices["lamp", 37]["physical"]["notes"])
		self.assertEqual("Left Return Rollover Special", self.devices["lamp", 37]["label"])

	def test_mechanisms_reference_declared_devices(self) -> None:
		mechanisms = {m["id"]: m for m in self.definition["mechanisms"]}
		for mechanism in mechanisms.values():
			for ref in mechanism["actuators"] + mechanism["sensors"]:
				self.assertIn(ref, self.by_id, mechanism["id"])
		self.assertEqual(["coil.stargate-ramp"], mechanisms["mech.stargate-ramp"]["actuators"])
		self.assertEqual({"coil.outhole", "coil.ball-release"}, set(mechanisms["mech.ball-transport"]["actuators"]))
		self.assertEqual([], mechanisms["mech.flippers"]["actuators"])
		self.assertEqual([], mechanisms["mech.pop-bumpers"]["actuators"])
		banks = {m["id"]: len(m["sensors"]) for m in mechanisms.values() if m["kind"] == "drop_target_bank"}
		self.assertEqual({"mech.alpha-one": 1, "mech.alpha-two": 2, "mech.alpha-three": 3, "mech.top-bank": 4}, banks)

	def test_author_ready_gate_and_its_guards(self) -> None:
		self.assertEqual([], validate_machine(self.definition, ROOT))
		self.assertEqual(("author_ready", []), (self.definition["coverage"]["status"], self.definition["coverage"]["missing"]))
		self.assertEqual([], unresolved_conflicts(self.definition))
		self.assertFalse(curator.PARTIAL.exists())
		for number, group in ((36, "switch"), (56, "switch"), (0, "gi"), (7, "solenoid")):
			broken = copy.deepcopy(self.definition)
			device = next(d for d in broken["inputs"] + broken["outputs"] if d["id"] == self.devices[group, number]["id"])
			device["spatial"]["placements"][0]["provenance"]["status"] = "observed"
			self.assertTrue(any("spatial" in error for error in validate_machine(broken, ROOT)), device["id"])
			del device["spatial"]
			self.assertTrue(any("spatial" in error for error in validate_machine(broken, ROOT)), device["id"])

	def test_flashers_sharing_a_coil_output_have_their_own_placements(self) -> None:
		domes = {1: ("alpha1", 0.075, 0.082), 2: ("alpha-two-targets", 0.064, 0.116), 5: ("alpha-three-targets", 0.053, 0.157), 6: ("top-targets", 0.9, 0.085)}
		for number, (bank, x, y) in domes.items():
			device = self.devices["solenoid", number]
			placements = {p["id"].rsplit(".", 1)[1]: p for p in device["spatial"]["placements"]}
			self.assertEqual({bank, "dome"}, set(placements))
			self.assertEqual({"effect"}, {p["role"] for p in placements.values()})
			self.assertLess(photo_fit.distance((x, y), (placements["dome"]["x"], placements["dome"]["y"])), 0.004, number)
			self.assertIn("instead of firing the coil while S is energized", device["physical"]["notes"])
		hole = self.devices["solenoid", 3]["spatial"]["placements"]
		self.assertEqual(["kicker", "stargate-flasher-1", "stargate-flasher-2"], [p["id"].rsplit(".", 1)[1] for p in hole])

	def test_the_raised_ramp_lights_the_launch_attack_lamp(self) -> None:
		ramp = self.devices["lamp", 14]
		placements = {p["id"].rsplit(".", 1)[1]: p for p in ramp["spatial"]["placements"]}
		self.assertEqual({"stargateramp", "launch-attack-lamp"}, set(placements))
		lamp = placements["launch-attack-lamp"]
		self.assertLess(photo_fit.distance((lamp["x"], lamp["y"]), (0.114, 0.320)), 0.003)
		self.assertIn("LAUNCH ATTACK lamp", ramp["physical"]["notes"])

	def test_relay_a_carries_the_twenty_light_show_lamps(self) -> None:
		placements = {p["id"].rsplit("-", 1)[1]: (p["x"], p["y"]) for p in self.devices["lamp", 13]["spatial"]["placements"] if ".light-show-" in p["id"]}
		self.assertEqual({f"{n}{which}" for n in range(1, 11) for which in "ab"}, set(placements))
		self.assertEqual(20, len(set(placements.values())))
		# The rows of the drawing: the rear V holds 2, 5, 1, 4, 10, 3 and 9 at the left and 10, 7, 9, 6, 8, 5 and 7 at the right.
		page = load_json(curator.CALLOUT_SEED)["pages"]["folio-48"]
		drawing = drawing_callouts.fit([(c["pixel"], c["xy"]) for c in page["controls"]])
		reads = [(r["label"], drawing_callouts.apply(drawing, r["pixel"])) for r in page["reads"] if r["label"].startswith("#") and "triangle" in r.get("note", "")]
		self.assertEqual(20, len(reads))
		for name, point in placements.items():
			nearest = min((r for r in reads if r[0] == f"#{name[:-1]}"), key=lambda r: photo_fit.distance(r[1], point))
			self.assertLess(photo_fit.distance(nearest[1], point), 0.07, name)
		for number in range(1, 11):
			self.assertLess(placements[f"{number}a"][1], placements[f"{number}b"][1])

	def test_relay_a_carries_the_ten_glass_stop_lamps(self) -> None:
		relay = self.devices["lamp", 13]
		self.assertEqual(30, len(relay["spatial"]["placements"]))
		lamps = {int(p["id"].rsplit("-", 1)[1]): p for p in relay["spatial"]["placements"] if ".glass-stop-" in p["id"]}
		self.assertEqual(set(range(1, 11)), set(lamps))
		self.assertEqual({"effect"}, {p["role"] for p in lamps.values()})
		self.assertEqual(1, len({p["y"] for p in lamps.values()}))
		# The wiring sheet's bulb on each output, numbered along the panel, gives the order from the left.
		sheet = (EXCERPTS / "manual-controlled.md").read_text(encoding="utf-8").split("### GLASS STOP", 1)[1].split("## 8.", 1)[0]
		bulbs = {int(row): int(bulb) for row, bulb in re.findall(r"^\| (\d+) \| \[\d+\] \| #(\d+) \|$", sheet, re.M)}
		self.assertEqual(set(range(1, 11)), set(bulbs))
		self.assertEqual(sorted(bulbs, key=bulbs.get), sorted(lamps, key=lambda row: lamps[row]["x"]))
		# The table's chaser lights have the same order and stand close by.
		table = re.findall(r"^\| l(\d+)c \| [\d., ]+ \| (0\.\d+), (0\.\d+) \| relay\.aux-lamp-a\.glass-stop-(\d+) \|$", (EXCERPTS / "spatial-mapping.txt").read_text(encoding="utf-8"), re.M)
		self.assertEqual([(str(90 + row), str(row)) for row in range(1, 11)], [(r[0], r[3]) for r in table])
		for _, x, y, row in table:
			self.assertLess(photo_fit.distance((float(x), float(y)), (lamps[int(row)]["x"], lamps[int(row)]["y"])), 0.03, row)
		self.assertEqual([int(r[3]) for r in sorted(table, key=lambda r: float(r[1]))], sorted(lamps, key=lambda row: lamps[row]["x"]))

	def test_playboard_illumination_has_sixteen_sockets(self) -> None:
		gi = self.devices["gi", 0]
		placements = gi["spatial"]["placements"]
		self.assertEqual(16, gi["physical"]["quantity"])
		self.assertEqual([f"gi.playboard-illumination.socket-{n}" for n in range(1, 17)], [p["id"] for p in placements])
		self.assertEqual({"emitter"}, {p["role"] for p in placements})
		# Sixteen different holes, each where the excerpt lists it.
		holes = [(0.50, 0.14), (0.58, 0.14), (0.66, 0.14), (0.34, 0.15), (0.74, 0.18), (0.86, 0.18), (0.22, 0.20), (0.82, 0.28),
		         (0.18, 0.33), (0.05, 0.36), (0.87, 0.45), (0.04, 0.54), (0.16, 0.67), (0.73, 0.67), (0.19, 0.72), (0.68, 0.72)]
		excerpt = (EXCERPTS / "playfield-photos.md").read_text(encoding="utf-8")
		self.assertEqual(16, len(set(holes)))
		for placement, hole in zip(placements, holes):
			self.assertLess(photo_fit.distance((placement["x"], placement["y"]), hole), 0.01, placement["id"])
			self.assertIn(f"({hole[0]:.2f}, {hole[1]:.2f})", excerpt)
		# None of them is a hole that belongs to another circuit, nor the spinner's or the Stargate rollunder's.
		others = [(p["x"], p["y"]) for d in self.definition["outputs"] if d["id"] != gi["id"] for p in (d.get("spatial") or {}).get("placements", []) if d["kind"] in {"lamp", "flasher"} or "flasher" in p["id"] or "lamp" in p["id"]]
		others += [(0.24, 0.18), (0.38, 0.13)]
		for placement in placements:
			self.assertGreater(min(photo_fit.distance((placement["x"], placement["y"]), other) for other in others), 0.02, placement["id"])

	def test_every_excerpt_is_cited_and_pinned(self) -> None:
		cited = {excerpt["path"] for source in self.definition["sources"] for excerpt in source.get("excerpts", [])}
		self.assertEqual({p.relative_to(ROOT).as_posix() for p in EXCERPTS.iterdir()}, cited)
		for source in self.definition["sources"]:
			for excerpt in source.get("excerpts", []):
				self.assertEqual(excerpt["sha256"], curator.digest(ROOT / excerpt["path"]), excerpt["path"])
		for source in ("manual.robo-war-part-1", "manual.robo-war-part-2", "vpx.robo-war"):
			self.assertTrue(self.sources[source]["license"])
			self.assertTrue(self.sources[source]["attribution"])
		self.assertFalse(self.sources["vpx.robo-war"]["known_working"])

	def test_committed_scenarios_match_the_recorded_raw_run_pins(self) -> None:
		summary = load_json(EXCERPTS / "runtime-observations.txt")
		self.assertEqual({"robo-war-service-sweep.json", "robo-war-gameplay-probe.json"}, {p.name for p in SCENARIOS.glob("*.json")})
		for run in summary["runs"].values():
			self.assertIsNone(run["failure"])
			path = ROOT / run["scenario"]["path"]
			self.assertNotIn(b"\r", path.read_bytes())
			self.assertEqual(run["scenario"]["sha256"], curator.digest(path))
		self.assertEqual(self.sources["runtime.robo-war-service-sweep"]["sha256"], summary["runs"]["service_sweep"]["raw_run_sha256"])
		self.assertEqual(self.sources["runtime.robo-war-gameplay-probe"]["sha256"], summary["runs"]["gameplay_probe"]["raw_run_sha256"])

	def test_s_released_pulses_are_only_resets_and_the_hole_kick(self) -> None:
		pulses = load_json(EXCERPTS / "runtime-observations.txt")["gameplay_probe"]["s_multiplexed_pulses"]
		released = pulses["pulses_with_relay_s_released"]
		self.assertEqual({1: 5, 2: 5, 3: 1, 5: 5, 6: 5}, {n: sum(p["solenoid"] == n for p in released) for n in (1, 2, 3, 5, 6)})
		self.assertEqual(["solenoid 3 kicks the hole"], [p["step"] for p in released if p["solenoid"] == 3])
		allowed = ("boot", "ball release", "completes", "resets", "both balls in trough")
		for pulse in released:
			self.assertTrue(any(word in pulse["step"] for word in allowed) or pulse["solenoid"] == 3, pulse)

	def test_every_placement_status_rests_on_the_drawing_or_a_photograph(self) -> None:
		seed = load_json(curator.CALLOUT_SEED)
		photos = load_json(curator.AUDIT)["photo_check"]
		decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(self.definition))
		self.assertEqual(curator.digest(curator.CALLOUT_SEED), self.sources[curator.CALLOUTS]["sha256"])
		checked = 0
		for device in self.definition["inputs"] + self.definition["outputs"]:
			for placement in (device.get("spatial") or {}).get("placements") or []:
				pid, refs = placement["id"], placement["provenance"]["source_refs"]
				decision = decisions["placements"].get(pid)
				agrees = decision is not None and decision["agrees"]
				measured = pid in photos["measured"] or pid in photos["glass_stop"]["lamps"]
				seen = measured or pid in photos["confirmed"]
				checked += decision is not None
				self.assertEqual("validated", placement["provenance"]["status"], pid)
				self.assertTrue(agrees or seen, pid)
				self.assertEqual(agrees, curator.CALLOUTS in refs, pid)
				self.assertEqual(seen, any(ref.startswith("photo.") for ref in refs), pid)
				self.assertEqual(measured, "vpx-extraction.robo-war" not in refs, pid)
		self.assertEqual(len(seed["checks"]), checked)
		self.assertEqual(["switch.stargate-spot-target.stargatetarget"], sorted(pid for pid, d in decisions["placements"].items() if not d["agrees"]))
		self.assertIn("the photographs confirm this placement instead", self.devices["switch", 72]["physical"]["notes"])
		audit = load_json(curator.AUDIT)
		self.assertEqual(curator.callout_check(self.definition), audit["drawing_callout_check"])
		self.assertEqual(curator.digest(curator.AUDIT_SEED), audit["source_seed_sha256"])
		# The outputs' own callouts mark flashers or insert outlines, and the second SW 42 is a
		# misprint, so the photographs check these instead.
		excluded = [("solenoid", n) for n in (1, 2, 3, 4, 5, 6, 7)] + [("lamp", n) for n in [3, *range(5, 12), *range(15, 48)]]
		for key in excluded:
			for placement in self.devices[key]["spatial"]["placements"]:
				self.assertNotIn(placement["id"], seed["checks"])
				if ".dome" not in placement["id"] and ".stargate-flasher-" not in placement["id"]:
					self.assertIn(placement["id"], seed["excluded_checks"])
		self.assertIn("leader", seed["excluded_checks"]["flasher.left-side.lpf"])
		self.assertIn("leader", seed["excluded_checks"]["flasher.right-side.rpf"])
		self.assertIn("switch.left-drop-target.alpha1", seed["excluded_checks"])
		page = seed["pages"]["folio-48"]
		self.assertGreaterEqual(len(page["controls"]), 5)
		self.assertNotIn("model", json.dumps(seed["read_by"]).lower())

	def test_knowledge_note_carries_the_computed_callout_sentence(self) -> None:
		note = curator.NOTE.read_text(encoding="utf-8")
		self.assertNotIn("{CALLOUT_CHECK}", note)
		check = load_json(curator.AUDIT)["drawing_callout_check"]
		self.assertIn(f"validates {check['validated']} of the {check['checked']} placements it covers", note)
		self.assertIn("each settled by the photographs instead: switch 72.", note)


class RoboWarCuratorTests(unittest.TestCase):
	def test_curator_is_deterministic_and_refuses_incomplete_inventory(self) -> None:
		self.assertEqual(curator.READY.read_bytes(), canonical_bytes(curator.build()[0]))
		first = curator.artifacts()
		self.assertEqual(first, curator.artifacts())
		for path, expected in first.items():
			self.assertEqual(expected, path.read_bytes(), str(path))
		seed = load_json(curator.SEED)
		incomplete = copy.deepcopy(seed)
		incomplete["inputs"] = [d for d in incomplete["inputs"] if d["binding"] != {"group": "pinmame.input.switch", "device": 0}]
		with patch.object(curator, "load_json", side_effect=lambda path: incomplete if path == curator.SEED else load_json(path)):
			with self.assertRaisesRegex(ValueError, "Incomplete controller address inventory"):
				curator.build()
		unpinned = copy.deepcopy(seed)
		next(s for s in unpinned["sources"] if s["id"] == curator.CALLOUTS)["sha256"] = "0" * 64
		with patch.object(curator, "load_json", side_effect=lambda path: unpinned if path == curator.SEED else load_json(path)):
			with self.assertRaisesRegex(ValueError, "does not pin the committed callout seed"):
				curator.build()

	def build_with(self, change) -> None:
		seed = copy.deepcopy(load_json(curator.PHOTO_SEED))
		change(seed)
		with patch.object(curator, "load_json", side_effect=lambda path: seed if path == curator.PHOTO_SEED else load_json(path)):
			curator.build()

	def test_photograph_checks_stop_the_build(self) -> None:
		def row(seed: dict, pid: str) -> dict:
			return next(r for r in seed["measured"] if r["placement"] == pid)

		def shift(pixel: list[float], x: float, y: float = 0.0) -> None:
			pixel[0] += x
			pixel[1] += y

		def copy_reads(seed: dict, source: str, target: str) -> None:
			row(seed, target).update({key: copy.deepcopy(row(seed, source)[key]) for key in ("photograph", "reading", "checks")})

		def swap_reads(seed: dict, first: str, second: str) -> None:
			kept = copy.deepcopy(row(seed, first))
			copy_reads(seed, second, first)
			row(seed, second).update({key: kept[key] for key in ("photograph", "reading", "checks")})

		def drop(seed: dict, *pids: str) -> None:
			seed["measured"] = [r for r in seed["measured"] if r["placement"] not in pids]

		def own_check(seed: dict) -> None:
			row(seed, "gi.playboard-illumination.socket-7").update(photograph="underside", reading=[856, 334], checks={"bracket": {"segment": [[846, 334], [866, 334]]}})

		cases = {
			"does not hold every reading: .'gi.playboard-illumination.socket-2'": lambda s: drop(s, "gi.playboard-illumination.socket-2"),
			"does not hold every reading: .'coil.stargate-ramp.launch-attack-lamp'": lambda s: drop(s, "coil.stargate-ramp.launch-attack-lamp"),
			"does not hold every reading: .'lamp.multiplier-1x.l15.bulb-1', 'lamp.multiplier-1x.l15.bulb-2'": lambda s: drop(s, "lamp.multiplier-1x.l15.bulb-1", "lamp.multiplier-1x.l15.bulb-2"),
			"does not hold every reading: .'relay.aux-lamp-a.light-show-4b'": lambda s: drop(s, "relay.aux-lamp-a.light-show-4b"),
			"does not hold every reading: .'switch.outhole.drain'": lambda s: s["confirmed"].pop("switch.outhole.drain"),
			"does not hold every reading: .]": lambda s: s["measured"].append(copy.deepcopy(s["measured"][0])),
			"gi.playboard-illumination.socket-7 has no bracket": own_check,
			"switch.tilt.playboard-contact has no second source": lambda s: row(s, "switch.tilt.playboard-contact").update(photograph="underside", reading=[573, 1789]),
			"The photographs disagree on relay.aux-lamp-a.light-show-1a": lambda s: shift(row(s, "relay.aux-lamp-a.light-show-1a")["reading"], 25),
			"relay.aux-lamp-a.light-show-1a is not compared with its own triangle": lambda s: row(s, "relay.aux-lamp-a.light-show-1a")["checks"]["drawing"].update(label="#2"),
			"relay.aux-lamp-a.light-show-1b is not compared with its own triangle": lambda s: swap_reads(s, "relay.aux-lamp-a.light-show-1b", "relay.aux-lamp-a.light-show-8b"),
			"relay.aux-lamp-a.light-show-3a is not compared with its own triangle": lambda s: swap_reads(s, "relay.aux-lamp-a.light-show-3a", "relay.aux-lamp-a.light-show-3b"),
			"left-top-dome.dome is not compared with its own callout": lambda s: row(s, "coil.alpha-one-reset-and-left-top-dome.dome")["checks"].update(drawing="SOL2"),
			"left-side.lpf is not read in board, underside, rear": lambda s: row(s, "flasher.left-side.lpf")["checks"].pop("underside"),
			"light-show-2a is not read in underside, board, drawing": lambda s: row(s, "relay.aux-lamp-a.light-show-2a")["checks"].pop("board"),
			"kicker is not read in board, underside": lambda s: s["confirmed"]["coil.hole-kicker-and-stargate-flashers.kicker"]["readings"].update(rear=[363, 505]),
			"stargate-flasher-2 is not at its place": lambda s: copy_reads(s, "coil.hole-kicker-and-stargate-flashers.stargate-flasher-1", "coil.hole-kicker-and-stargate-flashers.stargate-flasher-2"),
			"stargate-flasher-1 is not at its place": lambda s: swap_reads(s, "coil.hole-kicker-and-stargate-flashers.stargate-flasher-1", "coil.hole-kicker-and-stargate-flashers.stargate-flasher-2"),
			"lamp.multiplier-8x.l18.bulb-1 is not at its place": lambda s: [swap_reads(s, f"lamp.multiplier-4x.l17.bulb-{n}", f"lamp.multiplier-8x.l18.bulb-{n}") for n in (1, 2)],
			"lamp.multiplier-1x.l15.bulb-1 is not at its place": lambda s: swap_reads(s, "lamp.multiplier-1x.l15.bulb-1", "lamp.multiplier-1x.l15.bulb-2"),
			"The list of places does not hold every measured placement": lambda s: s["places"].pop("switch.tilt.playboard-contact"),
			"The source record of the front photograph does not pin it.*": lambda s: s["photographs"]["front"].update(path=s["photographs"]["rear"]["path"]),
			"The photographs do not confirm coil.ball-release": lambda s: [shift(p, -60, 32) for p in s["confirmed"]["coil.ball-release.ballrelease"]["readings"]["board"]["segment"]],
			"lamp 24 does not fit the board photograph": lambda s: shift(s["photographs"]["board"]["inserts"]["24"], 25),
			"rear left does not fit the rear photograph": lambda s: shift(s["photographs"]["rear"]["corners"]["rear left"], 40),
			"trough slot, left end does not fit": lambda s: shift(s["photographs"]["underside"]["cut_outs"]["trough slot, left end"], 0, 60),
			"The board's left edge is not at the table's bound": lambda s: [shift(p, d) for v, d in (("board", -9), ("front", -12), ("underside", 10)) for p in s["photographs"][v]["edges"]["left"]],
			"disagree on the board's left edge": lambda s: shift(s["photographs"]["underside"]["edges"]["left"][2], 40),
			"The photographs do not confirm coil.hole-kicker": lambda s: shift(s["confirmed"]["coil.hole-kicker-and-stargate-flashers.kicker"]["readings"]["board"], 25),
			"The photographs do not confirm switch.outhole.drain": lambda s: [shift(p, 0, -70) for p in s["confirmed"]["switch.outhole.drain"]["readings"]["front"]["segment"]],
			"The photographs do not confirm switch.stargate-spot-target": lambda s: shift(s["confirmed"]["switch.stargate-spot-target.stargatetarget"]["readings"]["rear"], 0, 60),
			"The photographs disagree on gi.playboard-illumination.socket-8": lambda s: shift(row(s, "gi.playboard-illumination.socket-8")["reading"], 25),
			"The photographs disagree on switch.shooter-lane-rollover": lambda s: shift(row(s, "switch.shooter-lane-rollover.shooterlane")["checks"]["wired"], -25),
			"The photographs disagree on coil.top-bank-reset-and-right-top-dome.dome": lambda s: shift(row(s, "coil.top-bank-reset-and-right-top-dome.dome")["reading"], -50),
			"The photographs disagree on switch.right-flipper-switch": lambda s: shift(row(s, "switch.right-flipper-switch.rightflipper")["reading"], -60, -12),
			"The photographs disagree on switch.tilt.playboard-contact": lambda s: shift(row(s, "switch.tilt.playboard-contact")["reading"], 95, 8),
			"The photographs disagree on coil.stargate-ramp.launch-attack-lamp": lambda s: shift(row(s, "coil.stargate-ramp.launch-attack-lamp")["reading"], 25),
			"gi.playboard-illumination.socket-8 has no second source": lambda s: row(s, "gi.playboard-illumination.socket-8")["checks"].clear(),
			"switch.tilt.playboard-contact has no second source": lambda s: row(s, "switch.tilt.playboard-contact")["checks"].clear(),
			"gi.playboard-illumination.socket-2 is not at its place": lambda s: copy_reads(s, "gi.playboard-illumination.socket-1", "gi.playboard-illumination.socket-2"),
			"gi.playboard-illumination.socket-11 is not at its place": lambda s: swap_reads(s, "gi.playboard-illumination.socket-11", "flasher.right-side.rpf"),
			"The photographs disagree on the playboard tilt bracket": lambda s: shift(s["parts"]["playboard tilt bracket"]["wired"], 25),
			"outside the checked part of the wired photograph": lambda s: shift(row(s, "switch.tilt.playboard-contact")["reading"], 0, -220),
			"needs a bare board and a second photograph": lambda s: s["confirmed"]["switch.outhole.drain"]["readings"].pop("front"),
			"The photograph seed does not hold every control": lambda s: s["photographs"]["wired"]["inserts"].pop("5"),
			"The photograph seed does not hold every control.*": lambda s: s["photographs"]["underside"]["cut_outs"].pop("rear slot"),
			"The Glass Stop photographs do not hold every insert": lambda s: s["glass_stop"]["lit"]["inserts"].pop("40"),
			"The Glass Stop photographs do not hold every insert.*": lambda s: s["glass_stop"].pop("front"),
			"lamp \\d+ does not fit the lit Glass Stop photograph": lambda s: s["glass_stop"]["lit"]["inserts"].update({"25": [1.0 + v for v in s["glass_stop"]["lit"]["inserts"]["26"]]}),
			"Two controls share a place in the lit Glass Stop photograph": lambda s: s["glass_stop"]["lit"]["inserts"].update({"25": list(s["glass_stop"]["lit"]["inserts"]["26"])}),
			"The Glass Stop photographs do not hold every printed mark": lambda s: s["glass_stop"]["above"]["marks"].pop("web grid, left crossing"),
			"The Glass Stop photographs do not hold every printed mark.*": lambda s: s["photographs"]["board"]["marks"].pop("web grid, left crossing"),
			"lamp 40 does not fit the above Glass Stop photograph": lambda s: shift(s["glass_stop"]["above"]["inserts"]["40"], 14),
			"The size of a Glass Stop photograph is wrong": lambda s: s["glass_stop"]["above"].update(pixels=[1024, 786]),
			"The photograph seed does not compare every bracket": lambda s: s["parts"].pop("playboard tilt bracket"),
			"A Glass Stop photograph does not show ten lamps": lambda s: s["glass_stop"]["above"]["lamps"].pop(),
			"bumper2 is not read in 2 Glass Stop photographs": lambda s: s["glass_stop"]["lit"]["raised"].pop("lamp.top-right-pop-bumper.bumper2"),
			"The sight lines of relay.aux-lamp-a.glass-stop-1 do not meet": lambda s: shift(s["glass_stop"]["above"]["lamps"][0], 20),
			"The sight lines of relay.aux-lamp-a.glass-stop-1 do not meet.*": lambda s: s["glass_stop"]["front"]["lamps"].reverse(),
			"The Glass Stop photographs put coil.top-bank-reset-and-right-top-dome.dome elsewhere": lambda s: [shift(s["glass_stop"][v]["raised"]["coil.top-bank-reset-and-right-top-dome.dome"], -d) for v, d in (("above", 14), ("front", 6))],
			"glass-stop-6 does not stand in the even row|glass-stop-2 does not stand in the even row": lambda s: [shift(s["glass_stop"][v]["lamps"][2], d) for v, d in (("above", 14), ("lit", 9), ("front", 7))],
			"glass-stop-1 is not at its place": lambda s: s["places"].update({"relay.aux-lamp-a.glass-stop-1": [0.86, 0.04]}),
			"The source record of the lit photograph does not pin it": lambda s: s["glass_stop"]["lit"].update(sha256="1" * 64),
			"switch.trough-2.contact does not belong to switch.outhole": lambda s: row(s, "switch.trough-2.contact").update(device="switch.outhole"),
			"The source record of the front photograph does not pin it": lambda s: s["photographs"]["front"].update(sha256="1" * 64),
		}
		for message, change in cases.items():
			with self.subTest(message), self.assertRaisesRegex(ValueError, message):
				self.build_with(change)

	def test_a_ball_release_at_the_other_end_of_the_trough_is_refused(self) -> None:
		seed = copy.deepcopy(load_json(curator.SEED))
		placement = next(p for d in seed["outputs"] for p in (d.get("spatial") or {}).get("placements", []) if p["id"] == "coil.ball-release.ballrelease")
		placement.update(x=0.7, y=0.886)
		with patch.object(curator, "load_json", side_effect=lambda path: seed if path == curator.SEED else load_json(path)):
			with self.assertRaisesRegex(ValueError, "do not confirm coil.ball-release"):
				curator.build()

	def test_a_placement_on_another_device_is_refused(self) -> None:
		seed = copy.deepcopy(load_json(curator.SEED))
		switches = {d["binding"]["device"]: d for d in seed["inputs"] if d["binding"]["group"] == "pinmame.input.switch"}
		moved = switches[33]["spatial"]["placements"].pop()
		switches[35]["spatial"]["placements"].append(moved)
		with patch.object(curator, "load_json", side_effect=lambda path: seed if path == curator.SEED else load_json(path)):
			with self.assertRaisesRegex(ValueError, f"{re.escape(moved['id'])} does not belong to {switches[35]['id']}"):
				curator.build()

	def test_a_placement_without_its_own_comparison_is_refused(self) -> None:
		for collection, identifier, role, message in (
			("outputs", "lamp.multiplier-1x", "emitter", "more placements than its insert confirms"), ("outputs", "lamp.shoot-again", "emitter", "more placements than its insert confirms"),
			("outputs", "gi.playboard-illumination", "emitter", "no comparison of its own"), ("outputs", "relay.aux-lamp-a", "effect", "no comparison of its own"), ("inputs", "switch.spinner", "sensor", "no comparison of its own"),
		):
			seed = copy.deepcopy(load_json(curator.SEED))
			device = next(d for d in seed[collection] if d["id"] == identifier)
			spatial = device.setdefault("spatial", {"status": "observed", "placements": []})
			spatial["placements"].append({"id": f"{identifier}.extra", "role": role, "space": "playfield", "x": 0.3, "y": 0.4, "provenance": {"status": "validated", "source_refs": ["vpx.robo-war"]}})
			with self.subTest(identifier), patch.object(curator, "load_json", side_effect=lambda path: seed if path == curator.SEED else load_json(path)):
				with self.assertRaisesRegex(ValueError, message):
					curator.build()

	def test_measured_places_are_the_ones_the_excerpt_lists(self) -> None:
		listed = {m[0]: (float(m[1]), float(m[2])) for m in re.findall(r"\| `([^`]+)` \| \((0\.\d+), (0\.\d+)\) \|", (EXCERPTS / "playfield-photos.md").read_text(encoding="utf-8"))}
		self.assertEqual({pid: tuple(place) for pid, place in load_json(curator.PHOTO_SEED)["places"].items()}, listed)
		self.assertEqual(len(listed), len(set(listed.values())))

	def test_the_table_numbers_the_light_show_triangles_alike(self) -> None:
		placements = {p["id"].rsplit(".", 1)[1]: (p["x"], p["y"]) for d in load_json(curator.READY)["outputs"] if d["id"] == "relay.aux-lamp-a" for p in d["spatial"]["placements"]}
		rows = re.findall(r"^\| l(\d+) \| [\d., ]+ \| (0\.\d+), (0\.\d+) \| relay\.aux-lamp-a\.(\S+) \|$", (EXCERPTS / "spatial-mapping.txt").read_text(encoding="utf-8"), re.M)
		self.assertEqual([str(n) for n in range(71, 91)], [r[0] for r in rows])
		self.assertEqual({name for name in placements if name.startswith("light-show-")}, {r[3] for r in rows})
		for number, x, y, name in rows:
			# l71 and l72 are the front and the rear triangle #1, l73 and l74 those of #2, and so on.
			self.assertEqual(f"light-show-{(int(number) - 69) // 2}{'ba'[(int(number) - 71) % 2]}", name)
			self.assertLess(photo_fit.distance((float(x), float(y)), placements[name]), 0.009, name)

	def test_the_report_prints_its_limits(self) -> None:
		report = (ROOT / "reports/spatial/gottlieb/robo-war-1988.md").read_text(encoding="utf-8")
		self.assertNotIn("{", report)
		limits = curator.LIMITS
		for sentence in (
			f"a control lies more than {limits['control']} from", f"a table position lies more than {limits['table']} from", f"one part more than {limits['photographs']} apart",
			f"lies more than {limits['drawing']} from its cap", f"more than {limits['bracket']} from its bracket", f"more than {limits['place']} from its place",
			f"an edge of the board lies more than {limits['frame']} from the table's bound or more than {limits['outline']} from the middle of its readings",
			f"misses that point by more than {limits['sight lines']}", f"lands more than {limits['raised part']} from it", f"more than {limits['row']} from an even, straight row",
		):
			self.assertIn(sentence, report)

	def test_the_audit_refuses_an_open_placement(self) -> None:
		definition, photo_check = curator.build()
		check = curator.callout_check(definition)
		curator.audit(definition, check, photo_check)
		device = next(d for d in definition["outputs"] if d["id"] == "gi.playboard-illumination")
		device["spatial"]["placements"][0]["provenance"]["status"] = "observed"
		with self.assertRaisesRegex(ValueError, "open placements"):
			curator.audit(definition, check, photo_check)
		del device["spatial"]
		with self.assertRaisesRegex(ValueError, "open placements"):
			curator.audit(definition, check, photo_check)

	def test_excerpt_and_external_guards_reject_missing_or_changed_bytes(self) -> None:
		with tempfile.TemporaryDirectory() as temp:
			root = Path(temp)
			file = root / "fact.txt"
			file.write_bytes(b"actual fact\n")
			digest = curator.digest(file)
			definition = {"sources": [{"excerpts": [{"path": "fact.txt", "sha256": digest}]}]}
			with patch.object(curator, "ROOT", root):
				curator.verify_excerpts(definition)
				file.write_bytes(b"100 tokens truncated\n")
				truncated = {"sources": [{"excerpts": [{"path": "fact.txt", "sha256": curator.digest(file)}]}]}
				with self.assertRaisesRegex(ValueError, "Truncated source excerpt"):
					curator.verify_excerpts(truncated)
				file.write_bytes(b"changed\n")
				with self.assertRaisesRegex(ValueError, "changed excerpt"):
					curator.verify_excerpts(definition)
				file.unlink()
				with self.assertRaisesRegex(ValueError, "Missing"):
					curator.verify_excerpts(definition)
			artifact = {"environment": "ROBO_WAR_TEST_EVIDENCE", "relative_path": "fact.txt", "sha256": digest}
			with patch.dict(os.environ, {"ROBO_WAR_TEST_EVIDENCE": str(root)}):
				with self.assertRaisesRegex(ValueError, "Missing retained"):
					curator.verify_external({"retained_artifacts": [artifact]})
				file.write_bytes(b"wrong root bytes\n")
				with self.assertRaisesRegex(ValueError, "Changed retained"):
					curator.verify_external({"retained_artifacts": [artifact]})
				manifest = write_manifest(root, curator.GAME)
				directory = {"environment": "ROBO_WAR_TEST_EVIDENCE", "relative_path": ".", "sha256": manifest, "directory_manifest": True}
				curator.verify_external({"retained_artifacts": [directory]})
				file.write_bytes(b"manifest drift\n")
				with self.assertRaisesRegex(ValueError, "manifest content is stale"):
					curator.verify_external({"retained_artifacts": [directory]})

	def test_check_refuses_drift_and_a_leftover_partial_record(self) -> None:
		with tempfile.TemporaryDirectory() as temp:
			root = Path(temp)
			file = root / "canonical.txt"
			file.write_bytes(b"drift\n")
			partial = root / "partial.json"
			with patch.object(curator, "PARTIAL", partial), patch.object(curator, "artifacts", return_value={file: b"expected\n"}), patch.object(sys, "argv", ["curator", "--check"]):
				with self.assertRaisesRegex(ValueError, "Curator drift"):
					curator.main()
				self.assertEqual(b"drift\n", file.read_bytes())
			# An existing author-ready record is only checked, never replaced by a regeneration.
			with patch.object(curator, "PARTIAL", partial), patch.object(curator, "READY", file), patch.object(curator, "artifacts", return_value={file: b"expected\n"}), patch.object(sys, "argv", ["curator", "--regenerate"]):
				with self.assertRaisesRegex(ValueError, "Refusing to overwrite the author-ready record"):
					curator.main()
				self.assertEqual(b"drift\n", file.read_bytes())
				file.write_bytes(b"expected\n")
				curator.main()
			partial.write_bytes(b"old\n")
			with patch.object(curator, "PARTIAL", partial), patch.object(sys, "argv", ["curator", "--regenerate"]):
				with self.assertRaisesRegex(ValueError, "partial record of the same machine"):
					curator.main()
				self.assertEqual(b"old\n", partial.read_bytes())


class RoboWarRetainedEvidenceTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls) -> None:
		cls.definition = load_json(curator.READY)

	@unittest.skipUnless(os.environ.get("PINMAME_VPX_SOURCES_ROOT"), "retained VPX root not configured")
	def test_retained_extraction_reproduces_every_table_placement(self) -> None:
		curator.verify_external(load_json(curator.AUDIT_SEED))
		extracted = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "gottlieb/robo-war-1988/full-extraction-vpxtool"
		bounds = load_json(extracted / "gamedata.json")
		self.assertEqual((0, 0, 1024, 2240), tuple(round(bounds[k]) for k in ("left", "top", "right", "bottom")))
		points = {}
		for file in (extracted / "gameitems").glob("*.json"):
			body = next(iter(load_json(file).values()))
			point = next((body[k] for k in ("center", "pos", "position", "vCenter") if isinstance(body.get(k), dict) and "x" in body[k]), None)
			if point is None and body.get("drag_points"):
				drag = body["drag_points"]
				point = {axis: sum(p[axis] for p in drag) / len(drag) for axis in ("x", "y")}
			if point is not None:
				points[body.get("name", "").lower()] = (point["x"], point["y"])
		mapping = (EXCERPTS / "spatial-mapping.txt").read_text(encoding="utf-8")
		groups: dict[str, list[str]] = {}
		for line in mapping.splitlines():
			cells = [c.strip() for c in line.strip("|").split("|")]
			if len(cells) == 7 and cells[0].count(".") >= 2 and not cells[2].startswith("="):
				groups.setdefault(cells[0], []).append(cells[2].lower())
		placements = {p["id"]: p for d in self.definition["inputs"] + self.definition["outputs"] for p in (d.get("spatial") or {}).get("placements", [])}
		self.assertEqual({pid for pid, p in placements.items() if "vpx-extraction.robo-war" in p["provenance"]["source_refs"]}, set(groups))
		for pid, names in groups.items():
			x = sum(points[n][0] for n in names) / len(names)
			y = sum(points[n][1] for n in names) / len(names)
			self.assertEqual((round(x / 1024, 6), round(y / 2240, 6)), (placements[pid]["x"], placements[pid]["y"]), pid)

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_drawing_callout_renders_and_reads_are_retained(self) -> None:
		seed = load_json(curator.CALLOUT_SEED)
		roots = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		self.assertGreaterEqual(drawing_callouts.verify_retained(seed, ROOT, None, roots), 10)
		reads = load_json(roots / seed["retained_artifacts"]["directory"] / "reads.json")
		self.assertEqual([r["pixel"] for r in reads["reads"]], [r["pixel"] for r in seed["pages"]["folio-48"]["reads"]])
		self.assertEqual([c["pixel"] for c in reads["controls"]], [c["pixel"] for c in seed["pages"]["folio-48"]["controls"]])

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_the_photographs_are_retained(self) -> None:
		folder = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "gottlieb.robo-war.1988/playfield-photos"
		pages = {record["file"]: record for record in load_json(folder / "sources.json")["sources"]}
		cited = [s for s in self.definition["sources"] if s["id"].startswith("photo.robo-war.") and not s["id"].startswith("photo.robo-war.glass-stop-")]
		self.assertEqual(set(pages), {s["original_filename"] for s in cited})
		for source in cited:
			page = pages[source["original_filename"]]
			self.assertEqual((page["page"], page["acquired_at"], page["sha256"]), (source["uri"], source["acquired_at"], source["sha256"]))
			self.assertEqual(source["sha256"], curator.digest(folder / source["original_filename"]))
		for view in load_json(curator.PHOTO_SEED)["photographs"].values():
			self.assertEqual(view["pixels"], pages[Path(view["path"]).name]["pixels"])
		photos = {record["url"]: record["sha256"] for record in load_json(folder.parent / "session-20261113/ipdb-photos/manifest.json")["photos"]}
		for view in load_json(curator.PHOTO_SEED)["glass_stop"].values():
			source = next(s for s in self.definition["sources"] if s["id"] == view["source"])
			self.assertEqual({source["sha256"]}, {view["sha256"], photos[source["uri"]], curator.digest(folder.parents[1] / view["path"])})
			self.assertEqual(view["pixels"], jpeg_size((folder.parents[1] / view["path"]).read_bytes()))

	@unittest.skipUnless(os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "retained review artifacts not configured")
	def test_raw_gameplay_run_recomputes_the_s_multiplex_summary(self) -> None:
		roots = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
		raw = roots / "gottlieb.robo-war.1988/session-20261113/harness/gameplay-probe.json"
		summary = load_json(EXCERPTS / "runtime-observations.txt")
		self.assertEqual(summary["runs"]["gameplay_probe"]["raw_run_sha256"], hashlib.sha256(raw.read_bytes()).hexdigest())
		run = json.loads(raw.read_text(encoding="utf-8"))
		state, counts = 0, {}
		for event in run["events"]:
			if event["event"] == "lamp" and event["number"] == 12:
				state = event["state"]
			if event["event"] == "solenoid" and event["state"] == 1 and event["number"] in (1, 2, 3, 5, 6):
				key = f"solenoid {event['number']} with lamp 12 = {state}"
				counts[key] = counts.get(key, 0) + 1
		self.assertEqual(summary["gameplay_probe"]["s_multiplexed_pulses"]["count_by_relay_s_state"], counts)


if __name__ == "__main__":
	unittest.main()

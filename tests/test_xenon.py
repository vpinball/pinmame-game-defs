"""Xenon's physical contracts and reproducible evidence, separate from curator fixtures."""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import drawing_callouts as callouts
import photo_cameras
import playfield_register
import xenon_runtime_summary
from tools import curate_xenon
from pinmame_game_defs.jsonio import canonical_bytes
from pinmame_game_defs.spatial import _item_point, _round_point
from pinmame_game_defs.validation import validate_machine


def load(path):
	return json.loads(path.read_text(encoding="utf-8"))


class XenonDefinitionTests(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.seed = curate_xenon.load_seed()
		cls.d = cls.seed["definition"]
		cls.report = cls.seed["spatial_report"]
		cls.sw = {d["binding"]["device"]: d for d in cls.d["inputs"] if d["binding"]["group"] == "pinmame.input.switch"}
		cls.co = {d["binding"]["device"]: d for d in cls.d["outputs"] if d["binding"]["group"] == "pinmame.output.solenoid"}
		cls.lamps = {d["binding"]["device"]: d for d in cls.d["outputs"] if d["binding"]["group"] == "pinmame.output.lamp"}

	def test_identity_variants_and_canonical_bytes(self):
		self.assertEqual(("bally.xenon.1980", "1196", 2821), tuple(self.d["machine"][k] for k in ("id", "model_number", "ipdb_id")))
		self.assertEqual("physical_pinball", self.d["machine"]["kind"])
		self.assertEqual({"xenon", "xenonf", "xenona", "xenonfa"}, {d["id"] for d in self.d["drivers"]})
		self.assertTrue(all(d["physical_compatibility"] == "identical" for d in self.d["drivers"]))
		source_ids = {s["id"] for s in self.d["sources"]}
		self.assertIn("pinmame.games.xenon", source_ids)
		self.assertFalse(any(s.startswith("pinmame.driver.") for s in source_ids))
		self.assertEqual(canonical_bytes(self.d), (ROOT / "machines/partial/bally/xenon-1980.json").read_bytes())
		self.assertFalse((ROOT / "machines/author-ready/bally/xenon-1980.json").exists())
		self.assertEqual([], validate_machine(self.d))
		self.assertEqual([], validate_machine(self.d))

	def test_complete_address_disposition_and_contact_construction(self):
		self.assertEqual(set(range(1, 49)) | set(range(81, 89)) | {-7, -6, -5}, set(self.sw))
		self.assertEqual(set(range(1, 16)) | set(range(17, 21)) | set(range(45, 49)), set(self.co))
		self.assertEqual({16*d+a for d in range(8) for a in range(1, 16)}, set(self.lamps))
		for n in [12, 13, 14, 15, *range(41, 49), 81, 83, 85, 86, 87, 88]:
			self.assertEqual("unused", self.sw[n]["availability"], n)
		for d in self.sw.values():
			if d["availability"] == "used": self.assertIs(d["normally_closed"], False)
		self.assertEqual(32, sum(d["kind"] == "dip_switch" for d in self.d["inputs"]))
		self.assertEqual(3, self.sw[7]["physical"]["quantity"])
		self.assertEqual(2, self.sw[16]["physical"]["quantity"])
		for n in [26, 35, 36]:
			self.assertEqual(2, self.sw[n]["physical"]["quantity"])
			self.assertEqual(2, len(self.sw[n]["spatial"]["placements"]))

	def test_service_numbers_are_separate_from_public_addresses(self):
		expected = {1: 7, 2: 6, 3: 8, 4: 9, 5: 14, 6: 15, 7: 10, 8: 11, 9: 12, 10: 13, 11: 1, 12: 2, 13: 3, 14: 4, 15: 5, 16: 18, 17: 19, 18: 17}
		for selector, address in expected.items():
			self.assertIn({"namespace": "manual.self-test", "value": f"{selector:02}"}, self.co[address]["aliases"])
		evidence = load(ROOT / "evidence/runtime/by35/xenon-1980.json")
		self.assertEqual({str(k): v for k, v in expected.items()}, evidence["runtime"]["observations"]["physical_service_solenoid_to_public"])
		self.assertEqual("used", self.co[17]["availability"])
		self.assertEqual("unused", self.co[20]["availability"])
		self.assertIn("power-up", self.co[20]["physical"]["notes"])
		for n in [45, 47]: self.assertEqual(("virtual", "used"), (self.co[n]["kind"], self.co[n]["availability"]))

	def test_drop_bank_and_two_ball_stack_are_distinct_physical_devices(self):
		mechanisms = {m["id"]: m for m in self.d["mechanisms"]}
		self.assertEqual({self.co[n]["id"] for n in range(1, 6)}, set(mechanisms["mech.four-drop-bank"]["actuators"]))
		self.assertEqual({self.sw[n]["id"] for n in [8, 2, 28]}, set(mechanisms["mech.release-stack"]["sensors"]))
		self.assertEqual([self.co[9]["id"]], mechanisms["mech.tube-exit-chamber"]["actuators"])
		self.assertEqual([self.co[17]["id"]], mechanisms["mech.top-saucer"]["actuators"])
		pairs = {(r["source"], r["destination"]) for r in self.d["relationships"] if r["id"].startswith("rel.reflex-")}
		self.assertEqual({(self.sw[s]["id"], self.co[c]["id"]) for s, c in [(35,15),(36,14),(37,13),(38,12),(39,11),(40,10)]}, pairs)
		self.assertIn("clears 20", self.sw[29]["physical"]["notes"])

	def test_lamp_fanout_and_auxiliary_decoder_order(self):
		self.assertEqual({1}, {n for n in range(1,64) if n in self.lamps and self.lamps[n]["availability"] == "unused"})
		self.assertEqual(26, sum(d["availability"] == "used" for n, d in self.lamps.items() if n > 64))
		for n in [15,31,47,63]:
			self.assertEqual(2, self.lamps[n]["physical"]["quantity"])
			self.assertEqual(1, len(self.lamps[n]["spatial"]["placements"]))
		for n in [5,21,37,53,52,26,69,85,101,10,14,30,46,62]:
			self.assertEqual(2, self.lamps[n]["physical"]["quantity"])
			self.assertEqual(2, len(self.lamps[n]["spatial"]["placements"]))
		for n in [11,13,27,29,45,61]: self.assertEqual("cabinet_or_service", self.lamps[n]["spatial"]["reason"])
		for n, pin, wire, transistor in [(69,"A9J2-9","54","Q5"),(85,"A9J2-17","43","Q12"),(101,"A9J3-10","25","Q19")]:
			self.assertEqual(("used", "validated"), (self.lamps[n]["availability"], self.lamps[n]["provenance"]["status"]))
			self.assertIn("repair.xenon-auxiliary", self.lamps[n]["provenance"]["source_refs"])
			self.assertEqual((pin, wire, transistor), tuple(self.lamps[n]["wiring"][k] for k in ("drive_connection", "drive_wire", "driver_transistor")))
		scan = load(ROOT / "tools/seeds/bally/xenon-1980-auxiliary-lamp-scan.json")
		self.assertEqual({"xenon", "xenona"}, {"xenon", "xenona"} & set(scan["drivers"]))
		self.assertTrue(all(d["selectors"] == list(range(8)) for d in scan["drivers"].values()))
		for n in [71,73,79,117,127,72,88,104,120]:
			d = self.lamps[n]
			self.assertEqual(("lamp", "unused", "validated"), (d["kind"], d["availability"], d["provenance"]["status"]), n)
			self.assertEqual(("not_applicable", "unused"), (d["spatial"]["status"], d["spatial"]["reason"]))
		for n in [72,88,104,120]:
			self.assertTrue({"runtime.xenon", "rom-static.xenon.auxiliary-lamp-loop"} <= set(self.lamps[n]["provenance"]["source_refs"]))
			self.assertIn("side effect", self.lamps[n]["physical"]["notes"])
		self.assertEqual("4 RING CIRCLE", self.lamps[86]["label"])
		self.assertEqual("END OF TUBE", self.lamps[85]["label"])

	def test_crossed_lamp_driver_lines_follow_the_sheet_and_the_program(self):
		expected = {
			46: ("lamp.3-tube-lites", "Q30", "A5J2-6", "85"), 62: ("lamp.4-tube-lites", "Q43", "A5J2-7", "91"),
			47: ("lamp.25k-drop-target", "Q31", "A5J2-2", "20"), 63: ("lamp.x-ball-drop-tar", "Q45", "A5J2-1", "60"),
			11: ("lamp.shoot-again", "Q3", "A5J2-21", "47"), 43: ("lamp.same-player-s-a", "Q40", "A5J3-22", "23"),
		}
		for n, (identifier, *wiring) in expected.items():
			self.assertEqual(identifier, self.lamps[n]["id"])
			self.assertEqual(wiring, [self.lamps[n]["wiring"][k] for k in ("driver_transistor", "drive_connection", "drive_wire")])
			self.assertIn({"namespace": "pinmame.lamp", "value": str(n)}, self.lamps[n]["aliases"])
			self.assertIn("runtime.xenon.drop-target-awards", self.lamps[n]["provenance"]["source_refs"])
		points = callouts.placements_of(self.d)
		objects = self.seed["table_objects"]
		for n, name in [(47, "l47"), (63, "l63"), (43, "l11")]:
			[placement] = self.lamps[n]["spatial"]["placements"]
			self.assertEqual((_round_point(objects[name]["raw_x"]/952), _round_point(objects[name]["raw_y"]/1974)), points[placement["id"]])
		# The five pairs of the strip follow each other from right to left.
		xs = [p["x"] for n in (14, 30, 46, 62, 10) for p in sorted(self.lamps[n]["spatial"]["placements"], key=lambda p: -p["x"])]
		self.assertEqual(sorted(xs, reverse=True), xs)

	def test_unfitted_main_lamp_keeps_physical_disposition_with_runtime_explanation(self):
		lamp = self.lamps[1]
		self.assertEqual(("lamp", "unused", "validated"), (lamp["kind"], lamp["availability"], lamp["provenance"]["status"]))
		self.assertEqual("unused", lamp["spatial"]["reason"])
		self.assertTrue({"runtime.xenon", "pinmame.core-common.xenon"} <= set(lamp["provenance"]["source_refs"]))
		for text in ["regardless of physical fitment", "startup pulse", "service sequence", "not established"]:
			self.assertIn(text, lamp["physical"]["notes"])
		self.assertNotIn("sweep", lamp["physical"]["notes"])

	def test_tube_is_ten_actual_bulbs_not_glow_centers(self):
		tube = {10,14,30,46,62}
		maps = [m for n in tube for m in self.seed["placements"][self.lamps[n]["id"]]]
		self.assertEqual({"Primitive1", *{f"Primitive{n}" for n in range(84,93)}}, {m["object"] for m in maps})
		self.assertEqual({f"strip-{n}" for n in range(1, 11)} - {"strip-7"}, {m["camera"] for m in maps if "camera" in m})
		self.assertEqual(["lamp-4-tube-lites-tube-4-2"], [m["id"] for m in maps if "observed" in m])
		for n in tube:
			self.assertEqual("lamp", self.lamps[n]["kind"])
			self.assertEqual(2, self.lamps[n]["physical"]["quantity"])
			self.assertEqual("observed" if n == 62 else "validated", self.lamps[n]["spatial"]["status"])

	def test_light_strip_rests_on_ballys_own_strip(self):
		cameras = load(ROOT / curate_xenon.CAMERAS_PATH)
		strip = self.report["photo_cameras"]["light_strip"]
		limit = cameras["limit"]
		self.assertEqual({f"strip-{n}" for n in range(1, 11)} - {"strip-7"}, set(strip["parts"]))
		for name, item in strip["parts"].items():
			self.assertEqual({"h-light-strip", "i-light-strip"}, set(cameras["parts"][name]["reads"]))
			self.assertTrue(item["read_twice"])
			self.assertLessEqual(item["mixed"], limit)
		self.assertEqual(["strip-1"], [name for name, item in strip["parts"].items() if item["worst"] > limit])
		# With the aftermarket strip the first lamp fails both figures; the report prints that too.
		self.assertEqual(8, len(strip["combinations"]))
		for name, item in strip["combinations"].items():
			own = "b-rear-assembled" not in name
			self.assertEqual(own or name.startswith("strip-2: h-"), item["mixed"] <= limit, name)
		self.assertTrue(all(item["mean_shift"] < limit for item in strip["single_photographs"]))
		self.assertNotIn("strip-7", cameras["photos"]["i-light-strip"]["reads"])
		cited = {ref for n in (10, 14, 30, 46, 62) for p in self.lamps[n]["spatial"]["placements"] for ref in p["provenance"]["source_refs"]}
		self.assertTrue({"photo.xenon.h-light-strip", "photo.xenon.i-light-strip"} <= cited)
		self.assertNotIn("photo.xenon.b-rear-assembled", cited)

	def test_drawing_checks_recompute_and_fail_closed(self):
		seed = load(ROOT / "tools/seeds/bally/xenon-1980-callouts.json")
		decisions = callouts.evaluate(seed, callouts.placements_of(self.d))
		self.assertEqual(self.report["callout_decisions"], decisions)
		self.assertEqual(39, len(decisions["placements"]))
		self.assertEqual(38, sum(d["agrees"] for d in decisions["placements"].values()))
		cited = {p["id"] for coll in ["inputs", "outputs"] for d in self.d[coll] for p in d.get("spatial", {}).get("placements", []) if curate_xenon.CALLOUTS in p["provenance"]["source_refs"]}
		agreed = {name for name, d in decisions["placements"].items() if d["agrees"]}
		self.assertTrue(agreed <= cited)
		self.assertNotIn("switch-end-of-tube-lane-sw1-1", cited)
		bad = json.loads(json.dumps(seed))
		for read in bad["pages"]["figure-v-switches"]["reads"]:
			if read["label"] == "40": read["pixel"] = [1500,2100]
		changed = callouts.evaluate(bad, callouts.placements_of(self.d))
		pid = self.sw[40]["spatial"]["placements"][0]["id"]
		self.assertFalse(changed["placements"][pid]["agrees"])

	def test_general_illumination_strings(self):
		strings = {d["binding"]["device"]: d for d in self.d["outputs"] if d["binding"]["group"] == "physical.output.gi"}
		self.assertEqual({1, 2, 4}, set(strings))
		self.assertEqual(18, strings[1]["physical"]["quantity"])
		self.assertEqual(18, len(strings[1]["spatial"]["placements"]))
		self.assertEqual(("A2J1-4, A2J1-1", "A2J1-6, A2J1-3"), tuple(strings[1]["wiring"][k] for k in ("power_connection", "return_connection")))
		self.assertNotIn("quantity", strings[2]["physical"])
		self.assertEqual(3, strings[4]["physical"]["quantity"])
		# A socket belongs either to a switched lamp or to the string; the saucer's rear socket is lamp 69's.
		lamps = {tuple(p[k] for k in "xy") for d in self.lamps.values() for p in d.get("spatial", {}).get("placements", [])}
		self.assertFalse(lamps & {tuple(p[k] for k in "xy") for p in strings[1]["spatial"]["placements"]})
		self.assertNotIn("gi6", self.seed["table_objects"])

	def test_every_placement_is_checked(self):
		self.assertEqual("partial", self.d["coverage"]["status"])
		self.assertEqual(["spatial_placement"], self.d["coverage"]["missing"])
		self.assertEqual([], self.d["conflicts"])
		self.assertEqual("pinmame-spatial-blockers", self.report["format"])
		self.assertEqual(139, len(self.report["placements"]))
		self.assertEqual(set(callouts.placements_of(self.d)), {p["placement_id"] for p in self.report["placements"]})
		open_places = ["lamp-4-tube-lites-tube-4-2"]
		self.assertEqual(open_places, [p["placement_id"] for p in self.report["placements"] if not p["checks"]])
		self.assertEqual(open_places, [p["placement_id"] for p in self.report["unresolved"]])
		self.assertEqual(open_places, [p["id"] for c in ("inputs", "outputs") for d in self.d[c] for p in d.get("spatial", {}).get("placements", []) if p["provenance"]["status"] != "validated"])
		self.assertTrue(all(i["enclosed"] and "extrapolation" not in i for i in self.report["photo_register"]["positions"].values()))
		tilt = self.sw[7]["spatial"]["placements"]
		self.assertEqual(["switch-tilt-panel"], [p["id"] for p in tilt])

	def test_measurements_fail_closed(self):
		base = load(ROOT / curate_xenon.SEED_PATH)
		register, cameras, drawing = (load(ROOT / p) for p in (curate_xenon.REGISTER_PATH, curate_xenon.CAMERAS_PATH, curate_xenon.CALLOUTS_PATH))
		bounds = self.d["machine"]["playfield"]
		def locate(change):
			parts = [copy.deepcopy(x) for x in (base, register, cameras)]
			change(*parts)
			return curate_xenon.locate_placements(*parts, drawing, bounds)
		def move_object(name, dx):
			return lambda s, r, c: s["table_objects"][name].update(raw_x=s["table_objects"][name]["raw_x"] + dx)
		def move_read(page, read):
			return lambda s, r, c: r["pages"][page]["reads"][read]["pixel"].__setitem__(0, r["pages"][page]["reads"][read]["pixel"][0] + 90)
		changes = {
			"a table lamp moved off its insert": move_object("l47", 30),
			"a tube bulb moved": move_object("Primitive92", -45),
			"a socket read elsewhere": move_read("a-top", "hole-saucer-rear"),
			"two awards exchanged": lambda s, r, c: [s["table_objects"].update(l47=s["table_objects"]["l63"], l63=s["table_objects"]["l47"])],
			"a tilt read moved": lambda s, r, c: c["photos"]["b-underside"]["reads"].update({"panel-tilt-stack": [700, 1134]}),
			"a placement without a check": lambda s, r, c: s["placements"]["switch.spinner"][0].update(id="switch-spinner-other"),
			"a placement given twice": lambda s, r, c: s["placements"]["switch.spinner"].append(dict(s["placements"]["switch.spinner"][0])),
			"a placement without a source": lambda s, r, c: s["placements"]["lamp.credit-indicator"][0].pop("opening"),
			"an object paired with a foreign opening": lambda s, r, c: s["placements"]["lamp.25k-drop-target"][0].update(opening="insert-drop-extra-ball"),
			"the aftermarket strip used again": lambda s, r, c: c["parts"]["strip-1"].update(reads={"h-light-strip": "strip-1", "b-rear-assembled": "strip-1"}),
			"a lamp of the strip read once": lambda s, r, c: c["photos"]["i-light-strip"]["second_reads"].pop("strip-4"),
			"an observed lamp given a camera": lambda s, r, c: s["placements"]["lamp.1-tube-lites"][0].update(observed="open"),
			"a bulb compared with its neighbour": lambda s, r, c: s["placements"]["lamp.1-tube-lites"][0].update(camera="strip-5"),
		}
		locate(lambda s, r, c: None)
		for name, change in changes.items():
			with self.subTest(name), self.assertRaises(ValueError):
				locate(change)

	def test_identity_displays_and_note(self):
		self.assertEqual([7,7,7,7,2,2], [d["width"] for d in self.d["displays"]])
		self.assertEqual([1,9,17,25,35,38], [d["segment_start"] for d in self.d["displays"]])
		self.assertIn("OPDB `G42Pk-MZe2e`", self.seed["knowledge_note"])
		self.assertIn("AS-2518-60", self.seed["knowledge_note"])
		for text in ("Coverage: **partial.**", "aftermarket strip of LEDs", "white ring round the tube", "18 sockets", "72, 88, 104 and 120", "46 is the tube's third pair"):
			self.assertIn(text, self.seed["knowledge_note"])

	def test_diagnostics_document_their_separate_driver_paths(self):
		for n, path in [(-7, "PIA0 CA1"), (-6, "CPU 0 NMI"), (-5, "sndbrd_0_diag")]:
			note = self.sw[n]["physical"]["notes"]
			self.assertIn(path, note)
			self.assertNotIn("Factory five-column matrix", note)

	def test_excerpts_sources_and_raw_normalization(self):
		for s in self.d["sources"]:
			for e in s.get("excerpts", []):
				for path, digest in [("path","sha256"),("image","image_sha256")]:
					if path in e:self.assertEqual(e[digest], hashlib.sha256((ROOT / e[path]).read_bytes()).hexdigest(), e[path])
		points = callouts.placements_of(self.d)
		for items in self.seed["placements"].values():
			for m in items:
				if "object" in m:
					raw = self.seed["table_objects"][m["object"]]
					self.assertEqual((_round_point(raw["raw_x"]/952),_round_point(raw["raw_y"]/1974)), points[m["id"]])


class XenonRetainedEvidenceTests(unittest.TestCase):
	def retained_session(self):
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			self.skipTest("optional evidence roots not configured")
		return Path(root) / "bally.xenon.1980/session-20261106"

	def test_main_lamp_startup_and_service_observations_recompute_from_raw_runs(self):
		session = self.retained_session()
		excerpt = (ROOT / "evidence/excerpts/bally.xenon.1980/runtime-observations.md").read_text(encoding="utf-8")
		for name, count in [("selftest",10), ("aux",2), ("play2",2)]:
			run = load(session / f"{name}-run.json")
			events = [e for e in run["events"] if e["event"] == "lamp" and e["number"] == 1]
			self.assertEqual(count, len(events), name)
			self.assertEqual([1,0] * (count // 2), [e["state"] for e in events])
			self.assertIn(f'{events[0]["time_s"]:.6f}-{events[1]["time_s"]:.6f}', excerpt)
			if name == "selftest":
				self.assertIn(f'from {events[2]["time_s"]:.6f} to {events[-1]["time_s"]:.6f}', excerpt)
				self.assertTrue(all(25 < e["time_s"] < 29 for e in events[2:]))
			else:
				self.assertFalse(any(1 in s["active_lamps"] for s in run["snapshots"] if s["label"] != "booted"))
				self.assertLess(events[-1]["time_s"], 5)

	def test_unfitted_output7_state_is_not_only_a_lamp_test_sweep(self):
		session = self.retained_session()
		active = {72,88,104,120}
		padding = {65+16*d+a for d in range(4) for a in range(8,15)}
		for name, count in [("selftest",5), ("aux",22), ("play2",30)]:
			run = load(session / f"{name}-run.json")
			snapshots = [s for s in run["snapshots"] if s["label"] != "booted"]
			self.assertEqual(count, len(snapshots))
			for snapshot in snapshots:
				self.assertTrue(active <= set(snapshot["active_lamps"]), (name,snapshot["label"]))
				self.assertFalse(padding & set(snapshot["active_lamps"]))
			for n in active:
				events = [e for e in run["events"] if e["event"] == "lamp" and e["number"] == n]
				self.assertEqual(7 if n == 72 else 1, len(events), (name,n))
				self.assertEqual(1, events[-1]["state"])
				self.assertTrue(8 < events[0]["time_s"] < 9)
			self.assertFalse(any(e["event"] == "lamp" and e["number"] in padding for e in run["events"]))

	def test_tube_coordinates_recompute_from_world_mesh_vertices(self):
		session = self.retained_session()
		mappings = [{"object": name, **m} for name, m in curate_xenon.load_seed()["table_objects"].items() if m["file"].endswith(".obj")]
		vertices = {m["object"]: [] for m in mappings}
		current = None
		with (session / "table-obj/Xenon (Bally 1980) v2.5.2.obj").open(encoding="utf-8") as stream:
			for line in stream:
				if line.startswith("o "):
					current = line[2:].strip()
				elif line.startswith("v ") and current in vertices:
					vertices[current].append(tuple(map(float, line.split()[1:3])))
		self.assertEqual(10, len(mappings))
		for m in mappings:
			points = vertices[m["object"]]
			self.assertTrue(points, m["object"])
			center = tuple((min(p[i] for p in points) + max(p[i] for p in points))/2 for i in range(2))
			self.assertEqual((m["raw_x"], m["raw_y"]), center, m["object"])

	def test_service_and_gameplay_mappings_recompute_from_raw_runs(self):
		session = self.retained_session()
		service = load(session / "selftest-run.json")
		digits = {0x3f: "0", 0x06: "1", 0x5b: "2", 0x4f: "3", 0x66: "4", 0x6d: "5", 0x7d: "6", 0x07: "7", 0x7f: "8", 0x6f: "9"}
		displays = [e for e in service["events"] if "segments" in e and e.get("index") == 0 and all((v & 127) in digits for v in e["segments"][-2:])]
		observed = {}
		for event in service["events"]:
			if event["event"] != "solenoid" or event["state"] != 1 or event["time_s"] < 28:
				continue
			near = [d for d in displays if event["time_s"] <= d["time_s"] < event["time_s"] + .5]
			if not near:
				continue
			nearest = min(near, key=lambda d: d["time_s"])
			selector = int("".join(digits[v & 127] for v in nearest["segments"][-2:]))
			observed.setdefault(str(selector), set()).add(event["number"])
		compact = load(ROOT / "evidence/runtime/by35/xenon-1980.json")["runtime"]["observations"]
		self.assertEqual({k: {v} for k, v in compact["physical_service_solenoid_to_public"].items()}, observed)
		play = load(session / "play2-run.json")
		steps = {s["label"]: s["transitions"]["solenoids"] for s in play["steps"]}
		for switch, coil in [(35,15), (36,14), (37,13), (38,12), (39,11), (40,10), (20,2)]:
			self.assertEqual([coil], [e["number"] for e in steps[f"isolated playfield switch {switch}"] if 1 in e["states"]])
		self.assertEqual([], steps["no-change control"])
		for label, coil in [("drop switch 24 held down",1), ("top saucer first entry",17), ("exit chamber entry before lock qualified",9)]:
			self.assertIn(coil, [e["number"] for e in steps[label] if 1 in e["states"]])
		self.assertEqual([{"number":19,"states":[0]}], steps["tilt drops flipper relay"])
		for key, runs, event in [("solenoid_addresses_seen", [service,play], "solenoid"), ("lamp_addresses_seen", [service], "lamp"), ("lamp_addresses_driven_outside_self_test", [play], "lamp")]:
			self.assertEqual(compact[key], sorted({e["number"] for run in runs for e in run["events"] if e["event"] == event}))

	def test_award_lamp_summary_recomputes_from_the_two_runs(self):
		self.retained_session()
		runs = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / "bally.xenon.1980/harness"
		self.assertEqual(xenon_runtime_summary.OUTPUT.read_bytes(), canonical_bytes(xenon_runtime_summary.build(runs)))

	def test_all_retained_artifacts_and_both_manifests(self):
		if not os.environ.get("PINMAME_VPX_SOURCES_ROOT"):self.skipTest("optional evidence roots not configured")
		seed = curate_xenon.load_seed()
		curate_xenon.verify_evidence(seed, required=True)
		root = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) / "bally/xenon-1980/extracted-v2.5.2"
		for name, m in seed["table_objects"].items():
			if not m["file"].startswith("gameitems/"):continue
			kind, data = next(iter(load(root / m["file"]).items()))
			x,y,_ = _item_point(kind.lower(),data)
			self.assertEqual((x,y),(m["raw_x"],m["raw_y"]),name)
		callouts.verify_retained(load(ROOT / "tools/seeds/bally/xenon-1980-callouts.json"), ROOT, Path(os.environ["PINMAME_MANUALS_ROOT"]), Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]))
		checkout = Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]).parent / "source-checkouts/pinmame-46e1a01a/src/wpc"
		for s in seed["definition"]["sources"]:
			if s["id"] in {"pinmame.games.xenon","pinmame.core.xenon","pinmame.core-common.xenon"}:
				self.assertEqual(s["sha256"], hashlib.sha256((checkout / s["uri"].rsplit("/",1)[1]).read_bytes()).hexdigest())


if __name__ == "__main__": unittest.main()

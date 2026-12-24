"""Derive Star Wars Episode I's compact runtime evidence from its retained raw harness runs.

The raw runs and their display frames stay outside Git under the review-artifacts root. This module
rebuilds the four ``evidence/runtime/p2k/star-wars-episode-i-*.json`` bundles from them. It refuses a run
from another game, build or scenario, a step or snapshot that does not line up with its scenario, a
factory-test step that fires another output than the drive it names, and any cited frame whose pixels
differ from the reading pinned in the display-readings seed.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.star-wars-episode-i.1999"
PROTOTYPE_ID = "williams.star-wars-episode-i-prototype.1999"
BASE = "72af3d263504ca8545957d39f4a9cdb7f6146494"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RUNTIME = Path("star-wars-episode-i-1999/runtime")
RUNTIME_MANIFEST_SHA = "628b063a5968513c4de2e029cc30a8bf007924e5bc1d320e05d480915fed7d89"
READINGS = Path("tools/seeds/williams/star-wars-episode-i-1999-display-readings.json")
SCENARIO_ROOT = "tools/harness-scenarios/pinball-2000"
PARENT_ROM_SHA = "438477e3c92bb5c6eb0c4c20add3005b15aa579545e6b5e3adc44e595e31da8d"
ROM_210_SHA = "3d5aaa2fad5f03098c9d120707271150d7af9eb537fc20187ea18bd02b9e074f"
# Direct switches that act as coins in 1.50, and the ones that do not.
COIN_INPUTS = {1: True, 2: True, 3: True, 4: False, 5: False, 6: False, 7: True, 8: True, 91: False, 92: False, 93: False, 94: False}
# Outputs that move on their own during the service tests, and the coil PinMAME mirrors from the power winding of a flipper circuit.
BACKGROUND = {3, 6, 29, 30, 31, 32, 51, 52, 55}
HOLD_MIRRORS = {33: 46, 35: 48}
LAMP_TEXT = (60, 330, 400, 480)
# Centres of the green marks on the lamp test's playfield picture, in frame pixels.
LAMP_MARKS = {"37B": (611, 438), "38B": (569, 438), "81A": (593, 442)}
SWITCH_TEXT = (55, 408, 420, 435)

BUNDLES: dict[str, dict[str, Any]] = {
	"1-50-service-tests": {
		"game": "swep1_150", "rom": PARENT_ROM_SHA, "kind": "service_diagnostic",
		"runs": {
			"swep1-solenoid-test-1-22-02": "swep1-solenoid-test-1-22.json",
			"swep1-solenoid-test-48-23-02": "swep1-solenoid-test-48-23.json",
			"swep1-single-lamp-test-02": "swep1-single-lamp-test.json",
			"swep1-switch-test-02": "swep1-switch-test.json",
			"swep1-direct-switch-test-02": "swep1-direct-switch-test.json",
		},
	},
	"1-50-gameplay": {
		"game": "swep1_150", "rom": PARENT_ROM_SHA, "kind": "runtime_scenario",
		"runs": {"swep1-ball-serve-02": "swep1-ball-serve.json", "swep1-ball-recovery-01": "swep1-ball-recovery.json", "swep1-targets-ramps-popper-01": "swep1-targets-ramps-popper.json", "swep1-saucer-locks-01": "swep1-saucer-locks.json", "swep1-ball-search-01": "swep1-ball-search.json", "swep1-shield-lift-05": "swep1-shield-lift.json", "swep1-direct-coins-03": "swep1-direct-coins.json"},
	},
	"0-40": {
		"game": "swep1_040", "machine_id": PROTOTYPE_ID, "rom": PARENT_ROM_SHA, "kind": "service_diagnostic",
		"runs": {
			"swep1-040-solenoid-test-1-21-01": "swep1-040-solenoid-test-1-21.json",
			"swep1-040-single-lamp-test-01": "swep1-040-single-lamp-test.json",
			"swep1-040-switch-test-01": "swep1-040-switch-test.json",
			"swep1-040-ball-serve-01": "swep1-040-ball-serve.json",
		},
	},
	"2-10": {
		"game": "swep1_210", "rom": ROM_210_SHA, "kind": "service_diagnostic",
		"runs": {
			"swep1-210-solenoid-test-1-21-01": "swep1-210-solenoid-test-1-21.json",
			"swep1-210-solenoid-test-48-26-01": "swep1-210-solenoid-test-48-26.json",
			"swep1-210-single-lamp-test-02": "swep1-210-single-lamp-test.json",
			"swep1-210-switch-test-01": "swep1-210-switch-test.json",
		},
	},
}

# The gameplay steps whose outputs the record relies on, with the outputs each must fire. The other
# transitions of a step (flashers, shield retries, the board's own outputs) are kept but not required.
GAMEPLAY_OUTPUTS = {
	"swep1-ball-serve-02": {
		"close the coin door": [3, 6, 51, 52],
		"start a one-player game": [9],
		"hit the upper jet": [12],
		"hit the middle jet": [13, 51, 52],
		"hit the lower jet": [14],
		"hit the left slingshot": [10],
		"hit the right slingshot": [11],
		"hold the left flipper button": [47, 48],
		"hold the right flipper button": [45, 46],
		"ball drains into trough position 4": [9],
	},
	"swep1-ball-recovery-01": {
		"close the coin door": [3, 6, 51, 52],
		"ball rests in the left saucer": [1],
		"ball rests in the right saucer": [16],
		"ball rests in the shield popper": [8],
	},
	"swep1-targets-ramps-popper-01": {
		"close the coin door": [2, 7, 51, 52],
		"start a one-player game": [3, 6, 9],
		"hit the upper target of the right bank": [4],
		"hit the middle target of the right bank": [4],
		"hit the lower target of the right bank": [4, 51, 52],
		"wait for the popper coil": [8],
	},
	"swep1-saucer-locks-01": {
		"wait for the trough to serve another ball": [9],
		"wait for the trough to serve the third ball": [9],
		"third ball rolls over the right inlane": [1, 16],
	},
	"swep1-ball-search-01": {
		"wait for the ball search to reach drive 5": [5, 8, 12, 13],
		"watch the rest of the ball search": [1, 2, 3, 4, 6, 7, 10, 11, 14, 16, 51, 52],
	},
	"swep1-direct-coins-03": {f"pulse public switch {number}": [31] for number in (1, 2, 3, 7, 8)},
	"swep1-shield-lift-05": {
		"wait for the door-close shield lift": [51, 52],
		"start a one-player game": [3, 6, 9],
		"hit the lower target of the right bank and see the shield lift": [4, 51, 52],
		"wait for the popper coil": [8],
		"wait for the serve of ball 2": [9],
	},
	"swep1-040-ball-serve-01": {
		"start a one-player game": [9],
		"hit the upper jet": [12],
		"hit the middle jet": [13],
		"hit the lower jet": [14],
		"hit the left slingshot": [10],
		"hit the right slingshot": [11],
		"ball drains into trough position 4": [9],
	},
}
RUN_NOTES = {
	"swep1-solenoid-test-1-22-02": "Repeat mode of the factory Solenoid Test with the coin door closed. Every step prints its drive number and name and fires the public output of the same number; drive 5 is not offered.",
	"swep1-solenoid-test-48-23-02": "The same test stepped backward. Drives 33-36 come out on public 45-48 and drives 37-41 and 48 on public 51-55 and 62; PinMAME also raises the hold output 46 or 48 whenever the power output 45 or 47 is on.",
	"swep1-single-lamp-test-02": "The Single Lamp Test lights one lamp per step. Output 32, the lamp-test control, comes on for about 1.5 seconds as the test opens. The test's playfield picture marks the selected lamp in green; 37B Shooter is marked at frame pixel (611, 438), beside the plunger, right of 81A and 38B at 593 and 569. In all 107 steps the only active public lamp is (column - 1) * 16 + (bank B ? 8 : 0) + row for the printed address. The matrix reports every lamp as an open circuit because no bulbs are modelled.",
	"swep1-switch-test-02": "Each switch is held while the frame is taken, and the frame's Last line prints its number and name. Holding public 48 or 52 leaves the previous name on screen, and 23 and 24 print Not Used and Always Closed.",
	"swep1-direct-switch-test-02": "The direct inputs. The harness passes key states, and with those PinMAME writes the coin column, public 1-8, from its own coin keys in every frame. The first key is public 2 (D2) and the third is public 8 (D8), which this ROM's test calls Not Used.",
	"swep1-ball-serve-02": "The host supplies every ball movement. Both drop targets are up when the coin door closes, and the ROM pulses their release coils 3 and 6. The host then reports both targets down (15 and 25) and presses Start, and game start fires neither coil. The shield is commanded up when the second jet is hit, and the ROM pulses the power winding again while switch 57 stays open, then lets go of the hold winding. Output 30, the coil power relay, comes on 0.8 seconds after the door closes and stays on; output 31, the coin meter, pulses once after each coin; output 29 blinks throughout; output 32 is on only at power-up.",
	"swep1-ball-recovery-01": "Attract mode with the coin door closed. The ROM kicks each ball back out, twice while the switch stays closed. Raising a drop target again fires nothing in attract mode. Closing the door with both drop targets up makes the ROM pulse outputs 3 and 6 four or more times.",
	"swep1-targets-ramps-popper-01": "The host supplies every ball movement; both drop targets are down when the door closes, and the ROM pulses the lift coils 2 and 7 about five times each; game start then fires the release coils 3 and 6 once each. Every target of the right bank starts a train of magnet pulses on output 4 that lasts three to six seconds, and about eleven after the hit that completes the bank. Here the pulses last 0.1 to 0.7 seconds, except the first one after that hit, which lasts 1.25; the same hit in swep1-shield-lift-05 starts a train of about seven seconds with a pulse of 1.11. Completing the right bank also commands the shield up. The two ramp passes follow the ball path the rule sheets describe. The popper fires about eight seconds after its switch closes; the shield's hold output had already gone off, so swep1-shield-lift-05 is the better measure.",
	"swep1-saucer-locks-01": "The host supplies every ball movement. The first saucer keeps its ball and the ROM serves the next one. The second also keeps its ball, multiball starts and the third ball is served. Both saucer coils fire once the third ball has come through an inlane and the right ramp, and again every few seconds while their switches stay closed.",
	"swep1-ball-search-01": "No switch changes after the first target hit. After about 44 seconds the ROM fires every kicker, jet, slingshot, drop-target, shield and magnet output in turn, and drive 5 among them, although the factory machine has no load there. The host empties switch 45 two and a half seconds after the first eject, and the trough coil fires a second time.",
	"swep1-direct-coins-03": "The scenario uses no key, so PinMAME's keyboard handling is off and the host writes every switch itself. Pulses on public 1, 2, 3, 7 and 8 each run the coin meter once and add half a credit; the frames that show the credit line count up from 0 to 2 1/2. Pulses on 4, 5, 6 and on 91-94 do nothing.",
	"swep1-shield-lift-05": "The host plays a working shield: 57 closes only after the power winding has fired and opens after the hold output goes off. At the door close and in play the ROM then fires the power winding (51) once and does not repeat it. In play the lift follows the hit that completes the right target bank. The hold winding (52) stays on for 28 seconds, while a ball passes the opto, rests in the popper and is kicked out, and goes off about three seconds after the ball drains; the ROM accepts the opening of 57 and serves the next ball. At the door close it holds for about four seconds. The host moves each ejected ball to the shooter lane within a second, and the trough coil fires once per serve; the serve after the drain is followed into the shooter lane.",
	"swep1-040-solenoid-test-1-21-01": "The same test on 0.40, which offers drive 5 as Upper Saucer. The other names match 1.50.",
	"swep1-040-single-lamp-test-01": "Lamp name and wire text is pixel-identical to the 1.50 run in every step except 17B, which 0.40 calls Upper Saucer Arrow.",
	"swep1-040-switch-test-01": "The Last line is pixel-identical to the 1.50 run for every switch except 66, which 0.40 calls Upper Saucer, and the two flipper buttons, which it words differently.",
	"swep1-040-ball-serve-01": "The 1.50 ball played on 0.40. The game starts, scores the jets and slingshots, and goes on to ball 2. Switch 66, a rollover on the production playfield, is a saucer to this code; one extra trough eject follows during the upper-jet step.",
	"swep1-210-solenoid-test-1-21-01": "The same test on the unofficial 2.10, which offers drive 5 as Auto Plunger.",
	"swep1-210-solenoid-test-48-26-01": "Stepped backward on 2.10, which adds drives 44, 43 and 42 on public 58, 57 and 56.",
	"swep1-210-single-lamp-test-02": "2.10 adds lamp 23A, Launch Button (public 19). It also prints Shields Middle Right for 26A and 27A and Ship - Body Middle for 28B; the lamps these addresses drive are unchanged.",
	"swep1-210-switch-test-01": "2.10 names 23 Launch Button, 48 Trough Ball 5 and 52 Trough Ball 6, prints Not Used for 24, and prints Left Standup - Lower for both 34 and 36.",
}
REGION_TWINS = {
	"swep1-040-single-lamp-test-01": ("swep1-single-lamp-test-02", LAMP_TEXT, {"step to lamp 17B"}),
	"swep1-040-switch-test-01": ("swep1-switch-test-02", SWITCH_TEXT, {"hold public switch 66", "hold the left_flipper input", "hold the right_flipper input"}),
}
BUNDLE_LIMITATION = "The runs prove controller addresses and the names the firmware prints. They do not prove bulb quantity, position, travel or timing."


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def public_solenoid(drive: int) -> int:
	return drive if drive <= 32 else drive + 12 if drive <= 36 else drive + 14


def public_lamp(manual: str) -> int:
	column, row, bank = int(manual[0]), int(manual[1]), manual[2]
	return (column - 1) * 16 + (8 if bank == "B" else 0) + row


def step_outputs(step: dict[str, Any]) -> dict[int, list[int]]:
	return {t["number"]: t["states"] for t in step["transitions"]["solenoids"]}


def frame_path(directory: Path, index: int) -> Path:
	matches = list((directory / "frames").glob(f"{index:03d}-*.png"))
	if len(matches) != 1:
		raise RuntimeError(f"{directory.name} has {len(matches)} frames for snapshot {index}")
	return matches[0]


class Evidence:
	def __init__(self, review_root: Path, root: Path = ROOT) -> None:
		self.root = root
		self.directory = review_root / RUNTIME
		seed = load_json(root / READINGS)
		if seed.get("format") != "pinmame-video-readings" or seed.get("machine_id") != MACHINE_ID:
			raise RuntimeError("display-readings seed is not Star Wars Episode I's")
		self.readings: dict[str, dict[int, dict[str, Any]]] = {}
		for frame in seed["frames"]:
			if self.readings.setdefault(frame["run"], {}).setdefault(frame["snapshot"], frame) is not frame:
				raise RuntimeError(f"display-readings seed pins {frame['run']} snapshot {frame['snapshot']} twice")
		cited = {name for bundle in BUNDLES.values() for name in bundle["runs"]}
		if set(self.readings) - cited:
			raise RuntimeError("display-readings seed cites an unknown run")
		self.runs: dict[str, dict[str, Any]] = {}
		for bundle in BUNDLES.values():
			for name, scenario in bundle["runs"].items():
				self.runs[name] = self.load_run(name, bundle["game"], f"{SCENARIO_ROOT}/{scenario}")

	def load_run(self, name: str, game: str, scenario_path: str) -> dict[str, Any]:
		run = load_json(self.directory / name / "run.json")
		scenario = load_json(self.root / scenario_path)
		if run["failure"] is not None or run["game"] != game or run["library_sha256"] != LIBRARY_SHA:
			raise RuntimeError(f"raw run {name} failed or comes from another game or build")
		if run["handle_mechanics"] != 0 or run["pulses"] or run["p2k_debug_environment"] or run["initial_switches"]:
			raise RuntimeError(f"raw run {name} used mechanics handling, debug settings or preset switches")
		if run["scenario"]["sha256"] != sha(self.root / scenario_path) or scenario["game"] != game:
			raise RuntimeError(f"raw run {name} used another scenario")
		actions = scenario["actions"]
		if len(run["steps"]) != len(actions) or any(step["label"] != action["label"] for step, action in zip(run["steps"], actions)):
			raise RuntimeError(f"raw run {name} steps do not match its scenario")
		return run

	def snapshots(self, name: str) -> list[dict[str, Any]]:
		out = []
		for index, frame in sorted(self.readings.get(name, {}).items()):
			snapshot = self.runs[name]["snapshots"][index]
			display = snapshot["displays"][0]
			if snapshot["label"] != frame["label"] or display["pixel_sha256"] != frame["pixel_sha256"]:
				raise RuntimeError(f"raw frame differs from the pinned reading: {name} snapshot {index}")
			out.append({
				"label": f"{name}: {snapshot['label']}", "display_index": 0, "pixel_sha256": frame["pixel_sha256"],
				"interpreted_text": frame["reading"], "active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
			})
		return out

	def solenoid_test(self, name: str) -> tuple[list[dict[str, Any]], dict[str, int]]:
		observations, mapping = [], {}
		readings = {frame["label"]: frame["reading"] for frame in self.readings[name].values()}
		for step in self.runs[name]["steps"]:
			match = re.fullmatch(r"(?:step (?:back )?to drive|switch the test to Repeat on drive) (\d+)", step["label"])
			if match is None:
				continue
			drive = int(match[1])
			public = public_solenoid(drive)
			fired = {number for number, states in step_outputs(step).items() if 1 in states}
			allowed = BACKGROUND | {public} | ({HOLD_MIRRORS[drive]} if drive in HOLD_MIRRORS else set())
			if not allowed - BACKGROUND <= fired or fired - allowed:
				raise RuntimeError(f"{name} step for drive {drive} fired {sorted(fired)}")
			if not readings[step["label"]].startswith(f"Drive {drive}"):
				raise RuntimeError(f"{name} step for drive {drive} has another reading")
			mapping[str(drive)] = public
			observations.append(self.action(step, name, sorted({public} | (fired - BACKGROUND))))
		return observations, mapping

	def lamp_test(self, name: str) -> list[int]:
		lamps = []
		for index, snapshot in enumerate(self.runs[name]["snapshots"]):
			label = snapshot["label"]
			manual = label.removeprefix("step to lamp ") if label.startswith("step to lamp ") else "13A" if label.startswith("open Single Lamp") else None
			if manual is None:
				continue
			if snapshot["active_lamps"] != [public_lamp(manual)]:
				raise RuntimeError(f"{name} lamp {manual} lit {snapshot['active_lamps']}")
			reading = self.readings[name].get(index)
			if reading is not None and not reading["reading"].startswith(f"Lamp {manual}; "):
				raise RuntimeError(f"{name} lamp {manual} has another reading")
			lamps.append(public_lamp(manual))
		return lamps

	def switch_test(self, name: str) -> list[int]:
		seen = []
		for frame in self.readings[name].values():
			match = re.fullmatch(r"hold public switch (\d+) \(held\)", frame["label"])
			if match is None:
				continue
			address = int(match[1])
			printed = str(address) if address < 90 else f"D{address - 92 if address < 110 else address - 94}"
			if frame["reading"].startswith(f"Last:({printed}) "):
				seen.append(address)
		return sorted(seen)

	def action(self, step: dict[str, Any], name: str, outputs: list[int]) -> dict[str, Any]:
		item: dict[str, Any] = {"label": step["label"], "observed_switch_addresses": [], "transitioned_solenoid_addresses": outputs, "result": "observed"}
		if step.get("switch") is not None:
			item |= {"input_kind": "switch", "input_address": step["switch"], "host_stimulus_switch_addresses": [step["switch"]]}
		else:
			item |= {"input_kind": "key", "input_name": step.get("key", "none")}
		return item

	def gameplay(self, name: str) -> list[dict[str, Any]]:
		steps = {step["label"]: step for step in self.runs[name]["steps"]}
		observations = []
		for label, required in GAMEPLAY_OUTPUTS[name].items():
			fired = {number for number, states in step_outputs(steps[label]).items() if 1 in states}
			if not set(required) <= fired:
				raise RuntimeError(f"{name} step '{label}' fired {sorted(fired)}")
			observations.append(self.action(steps[label], name, sorted(required)))
		return observations

	def check_board_outputs(self, name: str) -> None:
		"""Outputs 29-32 are the power driver board's own: health LED, coil power relay, coin meter and lamp test."""
		run = self.runs[name]
		rises: dict[int, list[float]] = {number: [] for number in range(29, 33)}
		keys: dict[str, list[float]] = {"coin": [], "door": []}
		for event in run["events"]:
			if event["event"] == "solenoid" and event["number"] in rises and event["state"]:
				rises[event["number"]].append(event["time_s"])
			elif event["event"] == "switch" and event["state"] and COIN_INPUTS.get(event["number"]):
				keys["coin"].append(event["time_s"])
			elif event["event"] == "switch" and event["state"] and event["number"] == 112:
				keys["door"].append(event["time_s"])
			elif event["event"] == "key" and event["state"] and event["key"].startswith("coin"):
				keys["door" if event["key"] == "coin_door" else "coin"].append(event["time_s"])
		doors, coins = keys["door"], keys["coin"]
		if len(rises[29]) < 30:
			raise RuntimeError(f"{name}: output 29 does not blink")
		if len(rises[30]) != len(doors) or any(not 0 < on - door < 1.5 for on, door in zip(rises[30], doors)):
			raise RuntimeError(f"{name}: output 30 does not follow the coin door")
		if len(rises[31]) != len(coins) or any(on < coin for on, coin in zip(rises[31], coins)):
			raise RuntimeError(f"{name}: output 31 does not follow the coins")
		pulses = [(step["label"], step_outputs(step)[32]) for step in run["steps"] if 32 in step_outputs(step)]
		ends = [(snapshot["label"], snapshot["time_s"]) for snapshot in run["snapshots"]]
		windows = [(start, end, label) for (_, start), (label, end) in zip(ends, ends[1:])]
		power_up = next(label for _, end, label in windows if end > 10)
		lamp_test = [("open Single Lamp and wait for the matrix check", [1, 0])] if "lamp-test" in name else []
		if pulses != [(power_up, [1, 0])] + lamp_test:
			raise RuntimeError(f"{name}: output 32 does not follow the lamp tests")
		edges = [(event["state"], event["time_s"]) for event in run["events"] if event["event"] == "solenoid" and event["number"] == 32]
		if len(edges) != 2 * len(pulses):
			raise RuntimeError(f"{name}: output 32 has {len(edges)} edges")
		for (label, _), (on, rise), (off, fall), (low, high) in zip(pulses, edges[::2], edges[1::2], ((2, 3.5), (1.3, 1.7))):
			start, end = next((start, end) for start, end, step in windows if step == label)
			if (on, off) != (1, 0) or not start <= rise < fall <= end or not low < fall - rise < high:
				raise RuntimeError(f"{name}: output 32 does not pulse during '{label}'")

	def check_shooter_mark(self, name: str) -> None:
		"""The lamp test's playfield picture marks 37B beside the plunger, right of both bottom-arch lamps."""
		from PIL import Image

		marks = {}
		for index, snapshot in enumerate(self.runs[name]["snapshots"]):
			lamp = snapshot["label"].removeprefix("step to lamp ")
			if lamp not in {"37B", "38B", "81A"}:
				continue
			with Image.open(frame_path(self.directory / name, index)) as image:
				if hashlib.sha256(image.tobytes()).hexdigest() != snapshot["displays"][0]["pixel_sha256"]:
					raise RuntimeError(f"{name} frame {index} differs from its run record")
				frame = image.convert("RGB")
			points = [(x, y) for x in range(425, 640) for y in range(480) if (lambda r, g, b: g > 200 and r < 60 and b < 60)(*frame.getpixel((x, y)))]
			marks[lamp] = tuple(round(sum(axis) / len(points)) for axis in zip(*points))
		if marks != LAMP_MARKS:
			raise RuntimeError(f"{name} marks the lower right lamps at {marks}")

	def check_target_release(self, name: str) -> None:
		"""Game start fires the release coils only after a door-closing attempt that fired the lift coils."""
		steps = {step["label"]: {number for number, states in step_outputs(step).items() if 1 in states} for step in self.runs[name]["steps"]}
		if "start a one-player game" not in steps:
			return
		labels = list(steps)
		door = set().union(*(steps[label] for label in labels[labels.index("close the coin door"):labels.index("first coin")]))
		start = steps["start a one-player game"]
		if ({2, 7} <= door) == ({3, 6} <= door) or ({2, 7} <= door) != ({3, 6} <= start) or (not {2, 7} <= door and {3, 6} & start):
			raise RuntimeError(f"{name}: drop-target coils at the door {sorted(door)}, at start {sorted(start)}")

	def check_shield_cycle(self, name: str) -> None:
		"""With 57 following the shield, each lift is one power pulse, and the hold outlasts the shot below it."""
		events = [(event["event"], event["number"], event["state"], event["time_s"]) for event in self.runs[name]["events"] if event["event"] in ("solenoid", "switch")]
		edges = lambda kind, number, state: [time for *key, time in events if key == [kind, number, state]]
		power, power_off = edges("solenoid", 51, 1), edges("solenoid", 51, 0)
		hold_on, hold_off = edges("solenoid", 52, 1), edges("solenoid", 52, 0)
		up, down = edges("switch", 57, 1), edges("switch", 57, 0)
		if any(len(times) != 2 for times in (power, power_off, hold_on, hold_off, up, down)):
			raise RuntimeError(f"{name}: the shield does not make two clean cycles")
		for lift, released, on, closed, off, opened in zip(power, power_off, hold_on, up, hold_off, down):
			if not (max(lift, on) < closed < lift + 0.5 and abs(lift - on) < 0.2 and lift < released < lift + 0.5 and max(released, closed) + 3 < off < opened < off + 0.5):
				raise RuntimeError(f"{name}: a shield cycle runs in another order")
		serves = [("solenoid", 9, 1), ("switch", 41, 1), ("switch", 41, 0), ("switch", 45, 0), ("switch", 18, 1)]
		if any(len(edges(*edge)) != 2 for edge in serves) or any(edges("switch", ball, 0) for ball in (42, 43, 44)):
			raise RuntimeError(f"{name}: the trough does not serve twice, one eject each")
		serve = lambda index: [edges(*edge)[index:index + 1] for edge in serves]
		if any(serve(index)[-1][0] - serve(index)[0][0] > 1 for index in (0, 1)):
			raise RuntimeError(f"{name}: a ball takes too long to the shooter lane")
		shot = [
			*serve(0), edges("switch", 18, 0), edges("switch", 33, 1), power[1:], up[1:], edges("switch", 58, 1), edges("switch", 58, 0), edges("switch", 51, 1), edges("solenoid", 8, 1),
			edges("switch", 51, 0), edges("switch", 55, 1), edges("switch", 45, 1), hold_off[1:], down[1:], *serve(1),
		]
		if any(len(times) != 1 for times in shot) or shot != sorted(shot) or not 2 < hold_off[1] - edges("switch", 45, 1)[-1] < 6:
			raise RuntimeError(f"{name}: the shot under the shield runs in another order")

	def check_coin_inputs(self, name: str) -> None:
		"""Which direct switches run the coin meter when the host writes them itself."""
		steps = {step["switch"]: 1 in step_outputs(step).get(31, []) for step in self.runs[name]["steps"] if step["type"] == "pulse"}
		if steps != COIN_INPUTS or any(event["event"] == "key" for event in self.runs[name]["events"]):
			raise RuntimeError(f"{name}: coin inputs {steps}")
		coins, shown = 0, 0
		for index, snapshot in enumerate(self.runs[name]["snapshots"]):
			switch = re.fullmatch(r"pulse public switch (\d+)", snapshot["label"])
			coins += switch is not None and COIN_INPUTS[int(switch[1])]
			if reading := self.readings[name].get(index):
				shown += 1
				credits = " ".join(part for part in (str(coins // 2) if coins != 1 else "", "1/2" if coins % 2 else "") if part)
				if not reading["reading"].startswith(f"{credits} Credit"):
					raise RuntimeError(f"{name}: '{snapshot['label']}' leaves {reading['reading']}")
		if shown != 9:
			raise RuntimeError(f"{name}: {shown} credit readings")

	def check_region_twin(self, name: str) -> None:
		from PIL import Image

		twin, box, exceptions = REGION_TWINS[name]
		first = 7 if "lamp" in name else 6
		for index, (mine, other) in enumerate(zip(self.runs[name]["snapshots"], self.runs[twin]["snapshots"], strict=True)):
			if mine["label"] != other["label"]:
				raise RuntimeError(f"{name} and {twin} snapshots do not line up")
			if index < first:
				continue
			crops = []
			for run, snapshot in ((name, mine), (twin, other)):
				with Image.open(frame_path(self.directory / run, index)) as image:
					if hashlib.sha256(image.tobytes()).hexdigest() != snapshot["displays"][0]["pixel_sha256"]:
						raise RuntimeError(f"{run} frame {index} differs from its run record")
					crops.append(image.crop(box).tobytes())
			differs = crops[0] != crops[1]
			if differs != (mine["label"].removesuffix(" (held)") in exceptions):
				raise RuntimeError(f"{name} text at '{mine['label']}' {'differs from' if differs else 'matches'} {twin}")

	def bundle(self, key: str) -> dict[str, Any]:
		spec = BUNDLES[key]
		runs, snapshots, mapping, lamps, raw_runs, solenoids = {}, [], {}, [], [], set()
		for name, scenario in spec["runs"].items():
			run = self.runs[name]
			self.check_board_outputs(name)
			entry: dict[str, Any] = {"note": RUN_NOTES[name], "limitation": BUNDLE_LIMITATION}
			if "solenoid-test" in name:
				entry["named_action_observations"], part = self.solenoid_test(name)
				mapping |= part
			elif "lamp-test" in name:
				lamps = self.lamp_test(name)
				self.check_shooter_mark(name)
			elif "switch-test" in name:
				entry["switch_addresses_observed_while_held"] = self.switch_test(name)
			else:
				entry["named_action_observations"] = self.gameplay(name)
				self.check_target_release(name)
				if "direct-coins" in name:
					self.check_coin_inputs(name)
				if "shield-lift" in name:
					self.check_shield_cycle(name)
			if name in REGION_TWINS:
				self.check_region_twin(name)
			seen = {t["number"] for step in run["steps"] for t in step["transitions"]["solenoids"]}
			entry["solenoid_addresses_seen"] = sorted(seen)
			solenoids |= seen
			runs[name] = entry
			snapshots += self.snapshots(name)
			raw_runs.append({
				"name": name, "sha256": sha(self.directory / name / "run.json"), "scenario_path": f"{SCENARIO_ROOT}/{scenario}",
				"scenario_sha256": run["scenario"]["sha256"], "action_count": len(run["steps"]), "snapshot_count": len(run["snapshots"]),
				"watch_switches": run["watch_switches"], "self_test_pulses": 0, "boot_wait_s": 2.0,
				"nvram_initialization": "empty isolated state directory",
			})
		observations: dict[str, Any] = {
			"display_indices_seen": [0],
			"display_layouts_seen": [{"depth": 16, "height": 480, "type": 15, "width": 640}],
			"solenoid_addresses_seen": sorted(solenoids),
			"runs": runs,
		}
		if snapshots:
			observations["diagnostic_snapshots"] = snapshots
		if mapping:
			observations["physical_service_solenoid_to_public"] = dict(sorted(mapping.items(), key=lambda item: int(item[0])))
		if lamps:
			observations["lamp_addresses_seen"] = sorted(lamps)
		return {
			"driver_ids": [spec["game"]],
			"extractor": {"id": "tools/star_wars_episode_i_runtime_evidence.py", "version": 1},
			"format": "pinmame-machine-evidence",
			"machine_ids": [spec.get("machine_id", MACHINE_ID)],
			"mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [], "version": 1,
			"runtime": {
				"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game {spec['game']} --rom-path <authorized-rom-root> --work-dir <run>/state --scenario <scenario_path> --dmd-dir <run>/frames --output <run>/run.json",
				"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
				"game": spec["game"],
				"observations": observations,
				"raw_runs": raw_runs,
				"rom_archive_sha256": spec["rom"],
			},
			"source": {
				"attribution": "pinmame-game-defs curator",
				"kind": spec["kind"],
				"license": "NOASSERTION",
				"manifest_algorithm": "tools/build_external_evidence_manifest.py: all relative POSIX paths, byte sizes and SHA256 sorted case-sensitively; exclude only manifest.json and manifest.sha256; canonical sorted-key compact UTF-8 JSON plus LF; SHA256 of those manifest bytes",
				"path": f"external:pinmame-review-artifacts/{RUNTIME.as_posix()}/manifest.json",
				"quality": "observed",
				"repository": "pinmame-game-defs",
				"revision": BASE,
				"sha256": RUNTIME_MANIFEST_SHA,
			},
		}


def output_path(key: str) -> Path:
	return Path(f"evidence/runtime/p2k/star-wars-episode-i-{key}.json")


def build(review_root: Path, root: Path = ROOT) -> dict[Path, bytes]:
	evidence = Evidence(review_root, root)
	return {output_path(key): canonical_bytes(evidence.bundle(key)) for key in BUNDLES}


def check_raw_runs(review_root: Path) -> None:
	manifest = check_manifest(review_root / RUNTIME, "swep1_150")
	if manifest != RUNTIME_MANIFEST_SHA:
		raise RuntimeError(f"runtime manifest is {manifest}, not the pinned {RUNTIME_MANIFEST_SHA}")


def write(review_root: Path, root: Path = ROOT) -> None:
	check_raw_runs(review_root)
	payloads = build(review_root, root)
	for path, payload in payloads.items():
		(root / path).write_bytes(payload)


def check(review_root: Path, root: Path = ROOT) -> None:
	check_raw_runs(review_root)
	for path, expected in build(review_root, root).items():
		if (root / path).read_bytes() != expected:
			raise RuntimeError(f"{path.as_posix()} differs from the evidence its raw runs produce")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	parser.add_argument("--review-root", type=Path, default=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"))
	args = parser.parse_args()
	if args.review_root is None:
		parser.error("--review-root or PINMAME_REVIEW_ARTIFACTS_ROOT is required")
	if args.write:
		write(Path(args.review_root))
	else:
		check(Path(args.review_root))
	print(f"{len(BUNDLES)} runtime evidence files {'written' if args.write else 'verified'}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Derive Laser Cue's compact runtime evidence from its retained raw harness runs.

The seven raw runs (``init``, ``sol``, ``sw``, ``play``, ``tilt``, ``coins`` and ``order``) stay outside Git under the
review-artifacts root. This module rebuilds ``evidence/runtime/system-7/laser-cue-1984.json`` from them and refuses a
run from another game, build or scenario, a step or snapshot that does not line up with its scenario,
and any cited display frame that differs from the reading pinned in
``tools/seeds/williams/laser-cue-1984-display-readings.json``. Every pinned frame must be cited exactly
once, so a substituted, blank or missing frame fails instead of silently changing a reading.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, load_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GAME = "lsrcu_l2"
MACHINE_ID = "williams.laser-cue.1984"
BASE = "1bc62832fa325e6d664ab05036a3e9b638c263a5"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_SHA = "c52f109e6a954d2e1ee2bf17ef9e342f4da6dd9a9737dfc507602544e188dcab"
INIT_NVRAM_SHA = "5b405cdd10557fd2dd4dab8769d7f0a26d38b1fb87e81d841e1d9291c98b21b2"
HARNESS = Path("laser-cue-1984/harness")
HARNESS_MANIFEST_SHA = "65d0facffe99c69b8853e498e4a59c0a5d86e06e6fe98a076a7eec58fa122432"
OUTPUT = Path("evidence/runtime/system-7/laser-cue-1984.json")
READINGS = Path("tools/seeds/williams/laser-cue-1984-display-readings.json")
SCENARIOS = {
	"init": "tools/harness-scenarios/system-7/laser-cue-nvram-init.json",
	"sol": "tools/harness-scenarios/system-7/laser-cue-solenoid-test.json",
	"sw": "tools/harness-scenarios/system-7/laser-cue-switch-test.json",
	"play": "tools/harness-scenarios/system-7/laser-cue-gameplay.json",
	"tilt": "tools/harness-scenarios/system-7/laser-cue-tilt-and-credits.json",
	"coins": "tools/harness-scenarios/system-7/laser-cue-coin-audits.json",
	"order": "tools/harness-scenarios/system-7/laser-cue-ball-order.json",
}
DECODER = {0: " ", 63: "0", 6: "1", 91: "2", 79: "3", 102: "4", 109: "5", 125: "6", 124: "6", 7: "7", 127: "8", 111: "9", 103: "9"}
BALL_IN_PLAY = (4, 5)
CREDITS = (6, 7)
PLAYER_1 = 2

RunLoader = Callable[[str], dict[str, Any]]


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def decode(segments: list[int]) -> str:
	text = ""
	for value in segments:
		if value & 0x7F not in DECODER:
			raise ValueError(f"undecodable segment value {value}")
		text += DECODER[value & 0x7F] + ("," if value & 0x80 else "")
	return text


def raw_loader(review_root: Path) -> RunLoader:
	return lambda name: load_json(review_root / HARNESS / f"{name}.json")


class Frames:
	"""Pinned display readings; each must be cited once and match its raw frame exactly."""

	def __init__(self, root: Path, runs: dict[str, dict[str, Any]]) -> None:
		seed = load_json(root / READINGS)
		if seed.get("format") != "pinmame-segment-readings" or seed.get("game") != GAME:
			raise RuntimeError("display-readings seed is not Laser Cue's")
		self.pinned = {(f["run"], f["snapshot"], f["display_index"]): f for f in seed["frames"]}
		if len(self.pinned) != len(seed["frames"]):
			raise RuntimeError("display-readings seed pins one frame twice")
		self.runs = runs
		self.cited: set[tuple[str, int, int]] = set()

	def response(self, run: str, snapshot: int, display_index: int, address: int | None = None) -> dict[str, Any]:
		key = (run, snapshot, display_index)
		pin = self.pinned.get(key)
		if pin is None:
			raise RuntimeError(f"cited frame is not pinned: {key}")
		if key in self.cited:
			raise RuntimeError(f"pinned frame cited twice: {key}")
		self.cited.add(key)
		snap = self.runs[run]["snapshots"][snapshot]
		if snap["label"] != pin["label"]:
			raise RuntimeError(f"pinned frame label differs: {key}")
		display = next((d for d in snap["displays"] if d["index"] == display_index), None)
		if display is None or display.get("segments") != pin["segments"] or content_sha256(display) != pin["display_sha256"]:
			raise RuntimeError(f"raw frame differs from the pinned reading: {key}")
		if decode(pin["segments"]) != pin["reading"]:
			raise RuntimeError(f"pinned reading does not decode from its segments: {key}")
		out = {"snapshot_label": snap["label"], "display_index": display_index, "segments": pin["segments"],
			"decoded_segment_positions": list(range(len(pin["segments"]))), "interpreted_text": pin["reading"]}
		if address is not None:
			out["diagnostic_address"] = address
		return out

	def pair(self, run: str, snapshot: int, indices: tuple[int, int], address: int | None = None) -> tuple[list[dict[str, Any]], str]:
		responses = [self.response(run, snapshot, i, address) for i in indices]
		return responses, "".join(r["interpreted_text"] for r in responses)

	def finish(self) -> None:
		if self.cited != set(self.pinned):
			raise RuntimeError(f"pinned frames not cited: {sorted(set(self.pinned) - self.cited)}")


def check_run(name: str, run: dict[str, Any], root: Path) -> None:
	if run.get("failure") is not None or run.get("game") != GAME or run.get("library_sha256") != LIBRARY_SHA:
		raise RuntimeError(f"raw run {name} failed or comes from another game or build")
	if run.get("handle_mechanics") != 0 or run.get("pulses") != []:
		raise RuntimeError(f"raw run {name} used mechanics handling or self-test pulses")
	scenario = root / SCENARIOS[name]
	if run["scenario"]["sha256"] != sha(scenario):
		raise RuntimeError(f"raw run {name} used another scenario")
	actions = load_json(scenario)["actions"]
	if len(run["steps"]) != len(actions) or run["scenario"]["action_count"] != len(actions):
		raise RuntimeError(f"raw run {name} does not cover its scenario")
	for step, action in zip(run["steps"], actions):
		if step["label"] != action["label"] or step["type"] != action["type"] or step.get("switch") != action.get("switch"):
			raise RuntimeError(f"raw run {name} step differs from its scenario action: {action['label']}")


def watched(snapshot: dict[str, Any]) -> dict[int, int]:
	return {w["number"]: w["state"] for w in snapshot["watched_switches"]}


def step_solenoids(step: dict[str, Any]) -> list[int]:
	return sorted({t["number"] for t in step["transitions"]["solenoids"]})


def step_states(step: dict[str, Any], number: int) -> list[int]:
	return next(t["states"] for t in step["transitions"]["solenoids"] if t["number"] == number)


def check_serve(step: dict[str, Any]) -> None:
	"""A serve is outhole kicker 1 switching on, not only its release."""
	if step["type"] == "wait_until_output" and step_states(step, 1)[0] != 1:
		raise RuntimeError(f"outhole kicker 1 does not fire at '{step['label']}'")


def init_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	snap = run["snapshots"]
	if len(snap) != 2 or snap[1]["label"] != run["steps"][0]["label"]:
		raise RuntimeError("init run snapshots do not line up")
	p1 = frames.response("init", 1, PLAYER_1)
	bip, bip_text = frames.pair("init", 1, BALL_IN_PLAY)
	credit, credit_text = frames.pair("init", 1, CREDITS)
	if (credit_text, bip_text, p1["interpreted_text"]) != ("04", "00", " 2520 2"):
		raise RuntimeError("init run is not on the Bookkeeping Mode screen for 2520 2")
	return {
		"named_action_observations": [{
			"label": f"power-up from empty CMOS: credits {credit_text}, ball in play {bip_text}, player 1 '{p1['interpreted_text']}'",
			"input_kind": "key", "input_name": "power-up with no host input", "observed_switch_addresses": [],
			"display_responses": [p1, *bip, *credit], "active_solenoid_addresses": sorted(snap[1]["active_solenoids"]),
			"transitioned_solenoid_addresses": [], "result": "observed"}],
		"note": "The manual's Power Turn-On page describes a first power-up in Bookkeeping Mode: credits 04, ball in play 00 and the game-identification number in the player 1 display. The Bookkeeping Table prints that number as 2520 1; this L-2 ROM shows 2520 2. This run writes the NVRAM every later run starts from.",
	}


def solenoid_test_observations(frames: Frames, run: dict[str, Any]) -> tuple[dict[str, Any], dict[str, int]]:
	steps, snaps = run["steps"], run["snapshots"]
	if len(snaps) != len(steps) + 1 or any(s["label"] != t["label"] for s, t in zip(snaps[1:], steps)):
		raise RuntimeError("solenoid-test snapshots do not pair one-to-one with steps")
	entry = next(i for i, t in enumerate(steps) if t["label"].startswith("Advance: Test 02"))
	actions, mapping, carried = [], {}, []
	credit, credit_text = frames.pair("sol", entry + 1, CREDITS)
	bip, bip_text = frames.pair("sol", entry + 1, BALL_IN_PLAY, 1)
	if credit_text != "02" or bip_text != "01" or step_solenoids(steps[entry]) != [1]:
		raise RuntimeError("Test 02 entry does not show 02 / 01 with solenoid 1")
	if step_states(steps[entry], 1)[0] != 1:
		raise RuntimeError("Test 02 entry does not energize solenoid 1")
	mapping["1"] = 1
	actions.append({"label": "Advance into Test 02: credits 02, ball in play 01, solenoid 1 pulses", "input_kind": "switch", "input_address": -7,
		"observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": [*credit, *bip],
		"active_solenoid_addresses": sorted(snaps[entry + 1]["active_solenoids"]), "transitioned_solenoid_addresses": [1], "result": "observed"})
	expected = 2
	for index in range(entry + 1, len(steps)):
		step = steps[index]
		if not step["label"].startswith("Advance: next solenoid step"):
			continue
		number = expected if expected <= 25 else 1
		responses, text = frames.pair("sol", index + 1, BALL_IN_PLAY, number)
		transitioned = step_solenoids(step)
		if text != f"{number:02d}" or number not in transitioned:
			raise RuntimeError(f"Test 02 step {number} did not show and pulse {number}: {text} {transitioned}")
		extra = [n for n in transitioned if n != number]
		if any(n != number - 1 for n in extra):
			raise RuntimeError(f"Test 02 step {number} had unexpected extra transitions: {extra}")
		if extra:
			carried.append(number)
		if expected <= 25:
			mapping[str(number)] = number
		states = step_states(step, number)
		if states[0] != (0 if number in RESTS_ENERGIZED else 1) or (number == 16 and states != [0]):
			raise RuntimeError(f"Test 02 step {number} moves its output the wrong way: {states}")
		actions.append({"label": f"Advance: Test 02 step {text}, public solenoid {number} transitions {states}", "input_kind": "switch",
			"input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": responses,
			"active_solenoid_addresses": sorted(snaps[index + 1]["active_solenoids"]), "transitioned_solenoid_addresses": transitioned, "result": "observed"})
		expected += 1
	if sorted(mapping, key=int) != [str(n) for n in range(1, 26)] or carried != [3, 4, 16]:
		raise RuntimeError(f"Test 02 did not step through 01-25 as expected: {carried}")
	lamps = sorted({e["number"] for e in run["events"] if e["event"] == "lamp"})
	if lamps != list(range(1, 65)):
		raise RuntimeError("Test 01 did not drive lamps 1-64")
	sequence = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1]
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": sequence,
		"solenoid_addresses_seen": sorted(set(sequence)),
		"note": "Each Advance in Manual-Down shows the next step number in the ball-in-play display and pulses that public solenoid; at steps 3, 4 and 16 the preceding step's last pulse still falls inside the step. The step after 25 is 01 again. Step 16 turns the coin lockout off from its energized rest and step 25 pulses game-on 25 off, matching the manual's 'The flipper relay is de-energized with subtest 25'. Steps 8-10, 12, 13 and 21-24 are pulsed although the Solenoid Table fits no load there. Step 11 is the only place any of these runs drives General Illumination 11. This run drove lamps 1-64.",
	}, mapping


def switch_test_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	snaps, steps = run["snapshots"], run["steps"]
	by_label: dict[str, int] = {}
	for index, snap in enumerate(snaps):
		by_label[snap["label"]] = -1 if snap["label"] in by_label else index

	def find(label: str) -> int:
		index = by_label.get(label, -1)
		if index < 0:
			raise RuntimeError(f"switch-test snapshot missing or repeated: {label}")
		return index

	entry = find("Advance: Test 03 switch test, 03 in the credit display, nothing reported at rest")
	credit, credit_text = frames.pair("sw", entry, CREDITS)
	bip, bip_text = frames.pair("sw", entry, BALL_IN_PLAY)
	if credit_text != "03" or bip_text.strip():
		raise RuntimeError("Test 03 entry is not 03 with a blank ball-in-play display")
	actions = [{"label": "Advance into Test 03: credits 03, ball in play blank", "input_kind": "switch", "input_address": -7,
		"observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": [*credit, *bip],
		"active_solenoid_addresses": sorted(snaps[entry]["active_solenoids"]), "transitioned_solenoid_addresses": [], "result": "observed"}]
	for number in range(1, 65):
		index = find(f"close public switch {number} and read the ball-in-play display (held)")
		if watched(snaps[index]).get(number) != 1:
			raise RuntimeError(f"switch {number} was not held in its snapshot")
		shown = number <= LAST_SCANNED_SWITCH
		responses, text = frames.pair("sw", index, BALL_IN_PLAY, number if shown else None)
		if text != (f"{number:02d}" if shown else "  "):
			raise RuntimeError(f"Test 03 reading for held switch {number} is {text!r}")
		step = next(s for s in steps if s.get("switch") == number)
		transitioned = step_solenoids(step)
		if transitioned != ([SPECIAL_SOLENOIDS[number]] if number in SPECIAL_SOLENOIDS else []):
			raise RuntimeError(f"held switch {number} drove solenoids {transitioned}")
		actions.append({"label": f"hold public switch {number}: ball in play '{text}'", "input_kind": "switch", "input_address": number,
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [number], "display_responses": responses,
			"active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]), "transitioned_solenoid_addresses": transitioned,
			"result": "observed" if shown else "no_matching_transition"})
	for button, pair, reading in ((84, [47, 48], "  "), (82, [45, 46], "43")):
		side = "left" if button == 84 else "right"
		index = find(f"hold synthetic {side} flipper button {button} and read the ball-in-play display (held)")
		levels = watched(snaps[index])
		responses, text = frames.pair("sw", index, BALL_IN_PLAY)
		held = sorted(set(snaps[index]["active_solenoids"]) & {45, 46, 47, 48})
		step = next(s for s in steps if s.get("switch") == button)
		if levels.get(button) != 1 or levels.get(43) != (1 if button == 82 else 0) or text != reading or held != pair or step_solenoids(step) != pair:
			raise RuntimeError(f"button {button} did not behave as FLIP_SWNO(0,43) with outputs {pair}")
		actions.append({"label": f"hold {side} flipper button {button}: ball in play '{text}', outputs {pair}",
			"input_kind": "switch", "input_address": button, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [button],
			"display_responses": responses, "active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]),
			"transitioned_solenoid_addresses": pair, "held_synthetic_solenoid_addresses": held, "result": "observed"})
	return {
		"named_action_observations": actions,
		"note": "Held closures of public 1-43 each show their own number in the ball-in-play display, including the printed NOT USED positions 13 and 14; 44-64 show nothing. Closing 17, 18, 19 and 41 also fires special solenoids 20, 19, 18 and 17. The host writes 43 again throughout its own hold, so the direct step shows 43 with 82 open; that is a test stimulus, not a second way to drive it. Holding button 82 alone sets 43, shows 43 and asserts synthetic outputs 45/46; holding 84 shows nothing and asserts 47/48, because lsrcu_l2 declares FLIP_SWNO(0,43).",
		"limitation": "The manual says Test 03 shows a switch number only momentarily; readings are taken from held snapshots. That 13 and 14 report shows the ROM scans up to 43; it does not prove contacts are fitted there. The special-solenoid pulses come from PinMAME's s7.c switch loop, not from the ROM.",
	}


# Coin lockout and game-on are on when Test 02 starts, so their steps begin by switching them off.
RESTS_ENERGIZED = {16, 25}
SPECIAL_SOLENOIDS = {17: 20, 18: 19, 19: 18, 41: 17}
LAST_SCANNED_SWITCH = 43

GAMEPLAY_SOLENOIDS: dict[str, list[int]] = {
	"boot and settle into game-over attract mode": [],
	"the ball rests in the outhole 9": [],
	"coin on coin switch 4": [],
	"credit button 3: start a one-player game": [24, 25],
	"wait for outhole kicker 1 to serve the ball": [1, 2, 3, 4, 5, 6, 7, 24],
	"served ball leaves the outhole 9": [1, 6],
	"upper left jet bumper switch 17": [20],
	"upper right jet bumper switch 18": [19],
	"lower jet bumper switch 19": [18],
	"left kicker switch 41": [17],
	"lower right 10-point switch 42": [],
	"right 50-point switch 15": [],
	"upper right 50-point switch 16": [],
	"flipper return rollover 10": [],
	"left special rollover 11, special unlit": [],
	"right special rollover 12, special unlit": [],
	"spinner 24": [],
	"right flipper button 82: first lane change": [45, 46],
	"right flipper button 82: second lane change": [45, 46],
	"left flipper button 84: no lane change": [47, 48],
	"pass 1: drop target 1 (switch 33) down": [14],
	"pass 1: drop target 2 (switch 34) down": [14],
	"pass 1: drop target 3 (switch 35) down": [14],
	"pass 1: drop target 4 (switch 36) down": [14],
	"pass 1: drop target 5 (switch 37) down": [2, 3, 4, 5, 6, 14],
	"pass 1: drop target 1 (switch 33) raised": [],
	"pass 1: drop target 2 (switch 34) raised": [],
	"pass 1: drop target 3 (switch 35) raised": [],
	"pass 1: drop target 4 (switch 36) raised": [],
	"pass 1: drop target 5 (switch 37) raised": [],
	"pass 1: ball target 6 (switch 38)": [14],
	"pass 1: ball target 7 (switch 39)": [14],
	"pass 1: ball target 8 (switch 40)": [2, 3, 4, 5, 6, 9, 10, 14],
	"pass 2: drop target 1 (switch 33) down": [14],
	"pass 2: drop target 2 (switch 34) down": [14],
	"pass 2: drop target 3 (switch 35) down": [14],
	"pass 2: drop target 4 (switch 36) down": [14],
	"pass 2: drop target 5 (switch 37) down": [2, 3, 4, 5, 6, 14],
	"pass 2: drop target 1 (switch 33) raised": [],
	"pass 2: drop target 2 (switch 34) raised": [],
	"pass 2: drop target 3 (switch 35) raised": [],
	"pass 2: drop target 4 (switch 36) raised": [],
	"pass 2: drop target 5 (switch 37) raised": [],
	"pass 2: ball target 6 (switch 38)": [14],
	"pass 2: ball target 7 (switch 39)": [14],
	"pass 2: ball target 8 (switch 40)": [2, 3, 4, 5, 6, 14],
	"first P-O-O-L completion: rollover 28": [],
	"first P-O-O-L completion: rollover 29": [],
	"first P-O-O-L completion: rollover 30": [],
	"first P-O-O-L completion: rollover 31": [],
	"right flipper button 82 held": [45, 46],
	"left flipper button 84 held": [47, 48],
	"C-U-E target 25": [],
	"C-U-E target 26": [],
	"C-U-E target 27": [],
	"B-A-L-L target 20": [],
	"B-A-L-L target 21": [],
	"B-A-L-L target 22": [],
	"B-A-L-L target 23": [3, 7, 24],
	"P-O-O-L completion 2: rollover 28": [3, 4, 5, 6, 14],
	"P-O-O-L completion 2: rollover 29": [],
	"P-O-O-L completion 2: rollover 30": [],
	"P-O-O-L completion 2: rollover 31": [],
	"P-O-O-L completion 3: rollover 28": [],
	"P-O-O-L completion 3: rollover 29": [],
	"P-O-O-L completion 3: rollover 30": [],
	"P-O-O-L completion 3: rollover 31": [],
	"P-O-O-L completion 4: rollover 28": [],
	"P-O-O-L completion 4: rollover 29": [],
	"P-O-O-L completion 4: rollover 30": [],
	"P-O-O-L completion 4: rollover 31": [],
	"P-O-O-L completion 5: rollover 28": [],
	"P-O-O-L completion 5: rollover 29": [],
	"P-O-O-L completion 5: rollover 30": [],
	"P-O-O-L completion 5: rollover 31": [7, 24],
	"P-O-O-L completion 6: rollover 28": [4, 5, 6, 14],
	"P-O-O-L completion 6: rollover 29": [],
	"P-O-O-L completion 6: rollover 30": [],
	"P-O-O-L completion 6: rollover 31": [],
	"left special rollover 11 after the multiplier advances": [15],
	"right special rollover 12 after the multiplier advances": [],
	"ball 1 drains into the outhole 9": [],
	"wait for outhole kicker 1 to serve the extra ball": [1, 4, 5, 6, 7, 24],
	"the extra ball leaves the outhole 9": [1, 6],
	"extra ball: upper left jet bumper switch 17": [20],
	"extra ball: playfield tilt 32, first closure": [8],
	"extra ball: playfield tilt 32, second closure": [8],
	"extra ball: playfield tilt 32, third closure": [8, 25],
	"the extra ball drains into the outhole 9": [],
	"wait for outhole kicker 1 to serve ball 2": [1, 4, 5, 6, 7, 24, 25],
	"ball 2 leaves the outhole 9": [1, 6, 8],
	"ball 2: upper left jet bumper switch 17": [20],
	"ball 2: ball-roll tilt 2, first closure": [8, 25],
	"ball 2 tilted: upper left jet bumper switch 17": [],
	"ball 2 drains into the outhole 9": [1, 4, 5, 6, 7, 8, 24, 25],
}

TILT_SOLENOIDS: dict[str, list[int]] = {
	"boot and settle into game-over attract mode": [],
	"the ball rests in the outhole 9": [],
	"coin on coin switch 4": [],
	"credit button 3: start a one-player game": [24, 25],
	"wait for outhole kicker 1 to serve the ball": [1, 2, 3, 4, 5, 6, 7, 24],
	"served ball leaves the outhole 9": [1, 6],
	"plumb-bob tilt 1, closure 1": [8],
	"plumb-bob tilt 1, closure 2": [8],
	"plumb-bob tilt 1, closure 3": [8, 25],
	"ball 1 drains into the outhole 9": [],
	"wait for outhole kicker 1 to serve ball 2": [1, 2, 3, 4, 5, 6, 7, 24, 25],
	"ball 2 leaves the outhole 9": [1, 6, 8],
	"slam tilt 7": [25],
	"game over: coin 1 on coin switch 6": [],
	"game over: coin 2 on coin switch 5": [],
	"game over: coin 3 on coin switch 6": [],
	"game over: coin 4 on coin switch 5": [],
	"game over: coin 5 on coin switch 6": [],
	"game over: coin 6 on coin switch 5": [16],
	"game over: coin 7 on coin switch 6": [],
	"game over: coin 8 on coin switch 5": [],
	"game over: coin 9 on coin switch 6": [],
	"game over: coin 10 on coin switch 5": [],
	"game over: coin 11 on coin switch 6": [],
	"game over: coin 12 on coin switch 5": [],
	"game over: coin 13 on coin switch 6": [],
	"game over: coin 14 on coin switch 5": [],
	"game over: coin 15 on coin switch 6": [],
	"game over: coin 16 on coin switch 5": [],
	"credits at or near the maximum": [],
	"credit button 3 after the coins": [1, 2, 3, 4, 5, 6, 7, 24, 25],
}

SCORE_AWARDS: dict[str, int] = {
	"upper left jet bumper switch 17": 100,
	"upper right jet bumper switch 18": 100,
	"lower jet bumper switch 19": 100,
	"left kicker switch 41": 50,
	"lower right 10-point switch 42": 10,
	"right 50-point switch 15": 50,
	"upper right 50-point switch 16": 50,
	"flipper return rollover 10": 1000,
	"left special rollover 11, special unlit": 10000,
	"right special rollover 12, special unlit": 10000,
	"spinner 24": 100,
	"pass 1: drop target 1 (switch 33) down": 5000,
	"pass 1: drop target 2 (switch 34) down": 10000,
	"pass 1: drop target 3 (switch 35) down": 15000,
	"pass 1: drop target 4 (switch 36) down": 20000,
	"pass 1: drop target 5 (switch 37) down": 25000,
	"pass 1: ball target 6 (switch 38)": 11000,
	"pass 1: ball target 7 (switch 39)": 11000,
	"pass 1: ball target 8 (switch 40)": 21000,
	"pass 2: drop target 1 (switch 33) down": 5000,
	"pass 2: drop target 2 (switch 34) down": 10000,
	"pass 2: drop target 3 (switch 35) down": 15000,
	"pass 2: drop target 4 (switch 36) down": 20000,
	"pass 2: drop target 5 (switch 37) down": 25000,
	"pass 2: ball target 6 (switch 38)": 11000,
	"pass 2: ball target 7 (switch 39)": 11000,
	"pass 2: ball target 8 (switch 40)": 21000,
	"first P-O-O-L completion: rollover 28": 1000,
	"first P-O-O-L completion: rollover 29": 1000,
	"first P-O-O-L completion: rollover 30": 1000,
	"first P-O-O-L completion: rollover 31": 2000,
	"C-U-E target 25": 1000,
	"C-U-E target 26": 1000,
	"C-U-E target 27": 11000,
	"B-A-L-L target 20": 1000,
	"B-A-L-L target 21": 1000,
	"B-A-L-L target 22": 1000,
	"B-A-L-L target 23": 6000,
	"P-O-O-L completion 2: rollover 28": 1000,
	"P-O-O-L completion 2: rollover 29": 1000,
	"P-O-O-L completion 2: rollover 30": 1000,
	"P-O-O-L completion 2: rollover 31": 2000,
	"P-O-O-L completion 3: rollover 28": 1000,
	"P-O-O-L completion 3: rollover 29": 1000,
	"P-O-O-L completion 3: rollover 30": 1000,
	"P-O-O-L completion 3: rollover 31": 2000,
	"P-O-O-L completion 4: rollover 28": 1000,
	"P-O-O-L completion 4: rollover 29": 1000,
	"P-O-O-L completion 4: rollover 30": 1000,
	"P-O-O-L completion 4: rollover 31": 2000,
	"P-O-O-L completion 5: rollover 28": 1000,
	"P-O-O-L completion 5: rollover 29": 1000,
	"P-O-O-L completion 5: rollover 30": 1000,
	"P-O-O-L completion 5: rollover 31": 12000,
	"P-O-O-L completion 6: rollover 28": 1000,
	"P-O-O-L completion 6: rollover 29": 1000,
	"P-O-O-L completion 6: rollover 30": 1000,
	"P-O-O-L completion 6: rollover 31": 2000,
	"left special rollover 11 after the multiplier advances": 10000,
	"right special rollover 12 after the multiplier advances": 10000,
	"wait for outhole kicker 1 to serve the extra ball": 250000,
}

# Steady lamps at the end of a step: (label, lamps on, lamps off).
LAMP_STATES: list[tuple[str, list[int], list[int]]] = [
	("flipper return rollover 10", [28], [29, 30, 31]),
	("right flipper button 82: first lane change", [29], [28, 30, 31]),
	("right flipper button 82: second lane change", [30], [28, 29, 31]),
	("left flipper button 84: no lane change", [30], [28, 29, 31]),
	("pass 1: drop target 2 (switch 34) down", [33, 41], []),
	("first P-O-O-L completion: rollover 31", [9, 48], [10]),
	("C-U-E target 27", [57], []),
	("B-A-L-L target 22", [], [24]),
	("B-A-L-L target 23", [24], []),
	("P-O-O-L completion 2: rollover 31", [9, 10], [11]),
	("P-O-O-L completion 3: rollover 31", [9, 10, 11], [12]),
	("P-O-O-L completion 4: rollover 31", [9, 10, 11, 12], [13]),
	("P-O-O-L completion 5: rollover 31", [9, 10, 11, 12, 13], [7, 14]),
	("P-O-O-L completion 6: rollover 31", [7, 9, 10, 11, 12, 13, 14], [8, 15]),
	("left special rollover 11 after the multiplier advances", [14], [7]),
	("wait for outhole kicker 1 to serve the extra ball", [9, 10, 11, 12], [13, 14]),
	("extra ball: playfield tilt 32, third closure", [3], []),
	("ball 2: ball-roll tilt 2, first closure", [3], []),
]
EXTRA_BALL_CLOCK = {
	"the extra ball leaves the outhole 9": "25",
	"extra ball: upper left jet bumper switch 17": "24",
	"extra ball: playfield tilt 32, second closure": "21",
}
COIN_CREDITS = {
	"coin on coin switch 4": "03",
	"credit button 3: start a one-player game": "02",
	"slam tilt 7": "02",
	"game over: coin 1 on coin switch 6": "03",
	"game over: coin 2 on coin switch 5": "13",
	"game over: coin 3 on coin switch 6": "14",
	"game over: coin 4 on coin switch 5": "24",
	"game over: coin 5 on coin switch 6": "25",
	"game over: coin 6 on coin switch 5": "35",
	"game over: coin 16 on coin switch 5": "35",
	"credit button 3 after the coins": "34",
}
TILT_STEP_STATES = {
	"play": {
		"extra ball: playfield tilt 32, first closure": {8: [1, 0]},
		"extra ball: playfield tilt 32, second closure": {8: [1, 0]},
		"extra ball: playfield tilt 32, third closure": {8: [1], 25: [0]},
		"ball 2 leaves the outhole 9": {1: [0], 6: [0], 8: [0]},
		"ball 2: ball-roll tilt 2, first closure": {8: [1], 25: [0]},
	},
	"tilt": {
		"plumb-bob tilt 1, closure 1": {8: [1, 0]},
		"plumb-bob tilt 1, closure 2": {8: [1, 0]},
		"plumb-bob tilt 1, closure 3": {8: [1], 25: [0]},
		"ball 2 leaves the outhole 9": {1: [0], 6: [0], 8: [0]},
		"slam tilt 7": {25: [0]},
		"game over: coin 6 on coin switch 5": {16: [0]},
	},
}
GAMEPLAY_NOTES = {
	"play": (
		"Start turns game-on 25 on, pulses 24 and then 7, and then pulses 2, 3, 4, 5 and 6 one after another before outhole kicker 1 serves the ball. Completing the drop-target bank pulses only 2-6, "
		"with no 7, so 2-6 each raise one target and 7 drops the whole bank. After the B-A-L-L completions and at the extra-ball serve the ROM pulses 7 and then only the coils from the next ball's target onwards: "
		"3-6 with ball 9 made and 4-6 with ball 10 made too. Jet switches 17, 18 and 19 fire 20, 19 and 18 and left kicker switch 41 fires 17 through PinMAME's s7.c special-switch loop. Each ball target hit in sequence rings bell 14. "
		"Pressing right button 82 moves the lit P-O-O-L letter one lane to the right through switch 43; left button 84 moves nothing. Finishing the first rack also pulses 9 and 10, which have no load. The lit left special fires knocker 15 and adds a credit. Each playfield-tilt closure pulses 8; the third closure, and the first ball-roll closure, "
		"hold 8 on and drop 25 until the next serve. Tilting the extra ball ends its countdown: the drain that follows moves on to ball 2. General Illumination 11 is never driven."),
	"tilt": (
		"The first two plumb-bob closures pulse 8 and the third holds it on and drops game-on 25; 25 returns and 8 releases around the next serve. The slam tilt drops 25 and ends the game. Coin switch 5 adds ten credits "
		"and coin switch 6 one. The coin that takes the credits to 35, above the default maximum of 30, turns coin lockout 16 off, and it stays off while later coins add nothing. General Illumination 11 is never driven."),
}


# Bookkeeping functions 01-04 after one coin on switch 4, two on 5 and three on 6.
COIN_AUDITS = {
	"Advance: Bookkeeping Mode, function 00": ("00", "2520 2"),
	"Advance: function 01": ("01", "0003"),
	"Advance: function 02": ("02", "0002"),
	"Advance: function 03": ("03", "0001"),
	"Advance: function 04": ("04", "0028"),
}


def coin_audit_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	steps, snaps = run["steps"], run["snapshots"]
	coins = [s.get("switch") for s in steps if s["label"].startswith("coin ")]
	if coins != [4, 5, 5, 6, 6, 6]:
		raise RuntimeError(f"coin run closed {coins}")
	index_of = {s["label"]: i for i, s in enumerate(snaps)}
	actions = [{"label": s["label"], "input_kind": "switch", "input_address": s["switch"], "observed_switch_addresses": [],
		"host_stimulus_switch_addresses": [s["switch"]], "active_solenoid_addresses": sorted(snaps[index_of[s["label"]]]["active_solenoids"]),
		"transitioned_solenoid_addresses": step_solenoids(s), "result": "observed"} for s in steps if s["label"].startswith("coin ")]
	for label, (function, value) in COIN_AUDITS.items():
		index = index_of[label]
		player = frames.response("coins", index, PLAYER_1)
		bip, bip_text = frames.pair("coins", index, BALL_IN_PLAY)
		credit, credit_text = frames.pair("coins", index, CREDITS)
		if (credit_text, bip_text, player["interpreted_text"].strip()) != ("04", function, value):
			raise RuntimeError(f"bookkeeping screen at '{label}' reads {credit_text}/{bip_text}/{player['interpreted_text']}")
		actions.append({"label": f"{label}: player 1 '{value}'", "input_kind": "switch", "input_address": -7, "observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [-7], "display_responses": [player, *bip, *credit],
			"active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]), "transitioned_solenoid_addresses": [], "result": "observed"})
	return {
		"named_action_observations": actions,
		"note": "One coin on public switch 4, two on 5 and three on 6. The Bookkeeping Table names function 01 'Coins, Left chute', 02 center and 03 right, and the ROM counts 3, 2 and 1 there. The ROM therefore counts switch 6 as the left chute and switch 4 as the right chute, the reverse of the switch-matrix table's LEFT COIN 4 and RIGHT COIN 6. The run cannot show which physical chute closes which switch.",
	}


def score(frames: Frames, snapshot: int) -> tuple[dict[str, Any], int]:
	response = frames.response("play", snapshot, PLAYER_1)
	return response, int(response["interpreted_text"].replace(",", ""))


def game_observations(frames: Frames, name: str, run: dict[str, Any], expected: dict[str, list[int]]) -> dict[str, Any]:
	steps, events, snaps = run["steps"], run["events"], run["snapshots"]
	index_of = {s["label"]: i for i, s in enumerate(snaps)}
	if len(index_of) != len(snaps) or [s["label"] for s in steps] != list(expected):
		raise RuntimeError(f"{name} run labels differ from the pinned step list")
	actions, seen_awards = [], {}
	first = [s["label"] for s in steps].index("upper left jet bumper switch 17") if name == "play" else len(steps)
	last = [s["label"] for s in steps].index("wait for outhole kicker 1 to serve the extra ball") if name == "play" else len(steps)
	total = 0
	for position, step in enumerate(steps):
		label = step["label"]
		transitioned = step_solenoids(step)
		if transitioned != expected[label]:
			raise RuntimeError(f"{name} step '{label}' solenoids {transitioned} != expected {expected[label]}")
		check_serve(step)
		snapshot = index_of[label]
		responses = []
		if first <= position <= last:
			response, value = score(frames, snapshot)
			responses.append(response)
			if value != total:
				seen_awards[label] = value - total
			total = value
		if name == "play" and label in EXTRA_BALL_CLOCK:
			pair, text = frames.pair(name, snapshot, BALL_IN_PLAY)
			if text != EXTRA_BALL_CLOCK[label]:
				raise RuntimeError(f"extra-ball clock at '{label}' reads {text!r}")
			responses += pair
		if name == "tilt" and label in COIN_CREDITS:
			pair, text = frames.pair(name, snapshot, CREDITS)
			if text != COIN_CREDITS[label]:
				raise RuntimeError(f"credits at '{label}' read {text!r}")
			responses += pair
		switch = step.get("switch")
		outcome = f"{label}: solenoids {transitioned}" if transitioned else f"{label}: no solenoid transition"
		if name == "play" and label in SCORE_AWARDS:
			outcome += f"; score +{SCORE_AWARDS[label]:,}"
		for lamp_label, on, off in LAMP_STATES if name == "play" else ():
			if lamp_label == label:
				outcome += "; steady lamps " + " and ".join(f"{word} {numbers}" for word, numbers in (("on", on), ("off", off)) if numbers)
		actions.append({
			"label": outcome,
			"input_kind": "switch" if switch is not None else "key",
			**({"input_address": switch} if switch is not None else {"input_name": step["type"]}),
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch] if switch is not None else [],
			**({"display_responses": responses} if responses else {}),
			"active_solenoid_addresses": sorted(snaps[snapshot]["active_solenoids"]), "transitioned_solenoid_addresses": transitioned,
			"result": "observed" if transitioned or responses else "no_matching_transition"})
	if name == "play":
		if seen_awards != SCORE_AWARDS:
			raise RuntimeError("gameplay score awards differ from the pinned awards")
		for label, on, off in LAMP_STATES:
			active = set(snaps[index_of[label]]["active_lamps"])
			if not set(on) <= active or set(off) & active:
				raise RuntimeError(f"lamp states at '{label}' differ")
	for label, states in TILT_STEP_STATES[name].items():
		step = next(s for s in steps if s["label"] == label)
		if {t["number"]: t["states"] for t in step["transitions"]["solenoids"]} != states:
			raise RuntimeError(f"solenoid states at '{label}' differ")
	solenoid_events = [e for e in events if e["event"] == "solenoid"]
	if any(e["number"] in {11, 12, 13, 21, 22, 23} for e in solenoid_events):
		raise RuntimeError(f"{name} run drives an address its note says is never driven")
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": [e["number"] for e in solenoid_events if e["state"] == 1],
		"solenoid_addresses_seen": sorted({e["number"] for e in solenoid_events}),
		"note": GAMEPLAY_NOTES[name],
		"limitation": "The host writes every ball-presence and target switch itself; those writes are stimulus, not ROM evidence, and a wait_until_output ends on the first transition.",
	}


ORDER_STEPS: dict[str, tuple[list[int], list[int] | None, list[int] | None, str | None]] = {
	# label: (solenoids, balls made, balls flashing, player 1 score)
	"boot and settle into game-over attract mode": ([], None, None, None),
	"the ball rests in the outhole 9": ([], None, None, None),
	"coin on coin switch 4": ([], None, None, None),
	"credit button 3: start a one-player game": ([24, 25], None, None, None),
	"wait for outhole kicker 1 to serve the ball": ([1, 2, 3, 4, 5, 6, 7, 24], None, None, None),
	"served ball leaves the outhole 9": ([1, 6], [], [1, 9], None),
	"ball 1 flashing: drop target 2 (switch 34) down out of order": ([3], [], [1, 9], "100"),
	"drop target 2 (switch 34) raised": ([], [], [1, 9], "100"),
	"in order: drop target 1 (switch 33) down": ([14], [1, 9], [2, 10], "5,100"),
	"in order: drop target 2 (switch 34) down": ([14], [1, 2, 9, 10], [3, 11], "15,100"),
	"in order: drop target 3 (switch 35) down": ([14], [1, 2, 3, 9, 10, 11], [4, 12], "30,100"),
	"ball 4 flashing: drop target 5 (switch 37) down out of order": ([4, 6], [1, 2, 9, 10], [3, 11], "30,200"),
	"drop target 3 (switch 35) raised": ([], None, None, None),
	"drop target 5 (switch 37) raised": ([], None, None, None),
	"lamps after the out-of-order hit": ([], [1, 2, 9, 10], [3, 11], "30,200"),
	"resumed: drop target 3 (switch 35) down": ([14], [1, 2, 3, 9, 10, 11], [4, 12], "45,200"),
	"resumed: drop target 4 (switch 36) down": ([14], [1, 2, 3, 4, 9, 10, 11, 12], [5, 13], "65,200"),
	"resumed: drop target 5 (switch 37) down": ([2, 3, 4, 5, 6, 14], [1, 2, 3, 4, 5, 9, 10, 11, 12, 13], [6, 14], "90,200"),
	**{f"bank raised: drop target {n} (switch {n + 32})": ([], None, None, None) for n in range(1, 6)},
	"standup ball target 6 (switch 38)": ([14], [1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14], [7, 15], "101,200"),
	"standup ball target 7 (switch 39)": ([14], [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15], [8], "112,200"),
	"standup ball target 8 (switch 40)": ([2, 3, 4, 5, 6, 9, 10, 14], None, None, "133,200"),
	"rack complete: ball target 8 (switch 40)": ([14], None, None, "134,200"),
	"ball 1 drains with an extra ball due": ([], None, None, None),
	"wait for outhole kicker 1 to serve the extra ball": ([1, 2, 3, 4, 5, 6, 7, 24], None, None, None),
	"the extra ball leaves the outhole 9": ([1, 6], None, None, None),
	"extra ball: upper left jet bumper switch 17": ([20], None, None, None),
	"the extra ball drains after about five seconds": ([], None, None, None),
	"wait for outhole kicker 1 after the early drain": ([1], None, None, None),
	"the returned ball leaves the outhole 9": ([1], None, None, None),
	"returned ball: upper left jet bumper switch 17": ([20], None, None, None),
	"the returned ball drains after the 25 seconds": ([], None, None, None),
	"wait for outhole kicker 1 after the late drain": ([1, 2, 3, 4, 5, 6, 7, 24], None, None, None),
	"the next ball leaves the outhole 9": ([1, 6], None, None, None),
}
# What the ball-in-play display shows: the seconds left during the extra ball, then the ball number.
ORDER_CLOCK = {
	"the extra ball leaves the outhole 9": "25",
	"extra ball: upper left jet bumper switch 17": "21",
	"the returned ball leaves the outhole 9": "21",
	"the next ball leaves the outhole 9": " 2",
}
FLASH_TRANSITIONS = 12
SETTLED_TRANSITIONS = 6


def ball_lamps(step: dict[str, Any], snapshot: dict[str, Any]) -> tuple[list[int], list[int]]:
	"""Balls made (lamp left on) and balls flashing (lamp switching all through the step), from lamps 33-47."""
	changes = {t["number"]: len(t["states"]) for t in step["transitions"]["lamps"]}
	made, flashing = [], []
	for ball in range(1, 16):
		count = changes.get(ball + 32, 0)
		if count >= FLASH_TRANSITIONS:
			flashing.append(ball)
		elif count > SETTLED_TRANSITIONS:
			raise RuntimeError(f"ball {ball} lamp is neither steady nor flashing at '{step['label']}': {count} transitions")
		elif ball + 32 in snapshot["active_lamps"]:
			made.append(ball)
	return made, flashing


def ball_order_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	steps, snaps = run["steps"], run["snapshots"]
	index_of = {s["label"]: i for i, s in enumerate(snaps)}
	if len(index_of) != len(snaps) or [s["label"] for s in steps] != list(ORDER_STEPS):
		raise RuntimeError("order run labels differ from the pinned step list")
	actions = []
	for step in steps:
		label = step["label"]
		solenoids, made, flashing, points = ORDER_STEPS[label]
		snapshot = index_of[label]
		if step_solenoids(step) != solenoids:
			raise RuntimeError(f"order step '{label}' solenoids {step_solenoids(step)} != expected {solenoids}")
		check_serve(step)
		outcome = f"{label}: solenoids {solenoids}" if solenoids else f"{label}: no solenoid transition"
		responses = []
		if made is not None:
			if ball_lamps(step, snaps[snapshot]) != (made, flashing):
				raise RuntimeError(f"ball lamps at '{label}' differ: {ball_lamps(step, snaps[snapshot])}")
			outcome += f"; balls made {made}, flashing {flashing}"
		if points is not None:
			response = frames.response("order", snapshot, PLAYER_1)
			if response["interpreted_text"].strip() != points:
				raise RuntimeError(f"score at '{label}' reads {response['interpreted_text']!r}")
			responses.append(response)
			outcome += f"; score {points}"
		if label in ORDER_CLOCK:
			pair, text = frames.pair("order", snapshot, BALL_IN_PLAY)
			if text != ORDER_CLOCK[label]:
				raise RuntimeError(f"ball-in-play display at '{label}' reads {text!r}")
			responses += pair
			outcome += f"; ball in play '{text}'"
		switch = step.get("switch")
		actions.append({
			"label": outcome,
			"input_kind": "switch" if switch is not None else "key",
			**({"input_address": switch} if switch is not None else {"input_name": step["type"]}),
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch] if switch is not None else [],
			**({"display_responses": responses} if responses else {}),
			"active_solenoid_addresses": sorted(snaps[snapshot]["active_solenoids"]), "transitioned_solenoid_addresses": solenoids,
			"result": "observed" if solenoids or responses else "no_matching_transition"})
	solenoid_events = [e["number"] for e in run["events"] if e["event"] == "solenoid"]
	if 11 in solenoid_events:
		raise RuntimeError("order run drives General Illumination 11")
	return {
		"named_action_observations": actions,
		"solenoid_addresses_seen": sorted(set(solenoid_events)),
		"note": (
			"Balls are made in sequence. Dropping target 2 while ball 1 flashes scores 100, makes no ball, rings no bell and raises target 2 with coil 3. Dropping target 5 while ball 4 flashes scores 100, raises target 5 with coil 6, "
			"and takes ball 3 back: coil 4 raises target 3 and balls 3 and 11 flash again. In the first rack each target hit in turn makes its pair of balls. Ball target 8 after the rack scores the extra ball. "
			"The extra ball's display counts down from 25; an untilted drain with 21 left is served again by coil 1 alone, with no bank reset, and a drain after the countdown moves on to ball 2. General Illumination 11 is never driven."),
		"limitation": "The host writes every ball-presence and target switch itself; those writes are stimulus, not ROM evidence. A ball counts as flashing when its lamp switches at least 12 times in a step and as made when it ends on after at most 6 changes.",
	}


def build(review_root: Path, root: Path = ROOT, loader: RunLoader | None = None) -> dict[str, Any]:
	runs = {name: (loader or raw_loader(review_root))(name) for name in SCENARIOS}
	for name, run in runs.items():
		check_run(name, run, root)
	frames = Frames(root, runs)
	init = init_observations(frames, runs["init"])
	sol, mapping = solenoid_test_observations(frames, runs["sol"])
	sw = switch_test_observations(frames, runs["sw"])
	play = game_observations(frames, "play", runs["play"], GAMEPLAY_SOLENOIDS)
	tilt = game_observations(frames, "tilt", runs["tilt"], TILT_SOLENOIDS)
	coins = coin_audit_observations(frames, runs["coins"])
	order = ball_order_observations(frames, runs["order"])
	frames.finish()
	lamps = sorted({e["number"] for e in runs["sol"]["events"] if e["event"] == "lamp"})
	manifest = check_manifest(review_root / HARNESS, GAME)
	if manifest != HARNESS_MANIFEST_SHA:
		raise RuntimeError(f"harness manifest is {manifest}, not the pinned {HARNESS_MANIFEST_SHA}")
	raw_runs = []
	for name, run in runs.items():
		scenario = load_json(root / SCENARIOS[name])
		raw_runs.append({
			"name": name, "sha256": sha(review_root / HARNESS / f"{name}.json"),
			"scenario_path": SCENARIOS[name], "scenario_sha256": run["scenario"]["sha256"], "action_count": len(scenario["actions"]),
			"watch_switches": run["watch_switches"], "self_test_pulses": 0, "boot_wait_s": 2.0, "snapshot_count": len(run["snapshots"]),
			"nvram_initialization": ("Empty CMOS: a new state directory and one 20 s power-up." if name == "init" else
				f"A new state directory seeded only with init-state/nvram/{GAME}.nv, SHA-256 {INIT_NVRAM_SHA}, and the init run's cfg files."),
		})
	return {
		"driver_ids": [GAME],
		"extractor": {"id": "tools/laser_cue_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": (
			"lsrcu_l2 Test 02 steps 01-25 operate public solenoids 1-25 one at a time: step 16 de-energizes the coin lockout, step 25 starts by dropping game-on, and every other step energizes its output; Test 03 names held switches 1-43 and nothing for 44-64; "
			"button 82 is copied into switch 43 and 84 nowhere (FLIP_SWNO(0,43)). The gameplay run exercises the start sequence, every fitted playfield switch, the jet bumpers and left kicker, "
			"two passes over the ball targets, P-O-O-L, B-A-L-L and C-U-E, a lit special, two drains and the playfield and ball-roll tilts; the fifth run covers the plumb-bob and slam tilts and the coin lockout, and the sixth reads the coin audits: switch 6 counts as the left chute, 5 as the center and 4 as the right. The seventh hits ball targets out of order and drains the extra ball before and after its countdown. "
			"No run drives General Illumination 11 outside Test 02. No run establishes bulb quantity, physical location or mechanical timing.")}],
		"runtime": {
			"command_template": "python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game lsrcu_l2 --rom-path <authorized-rom-root> --work-dir <working-root>/review-artifacts/laser-cue-1984/harness/<name>-state --scenario <scenario_path> --output <working-root>/review-artifacts/laser-cue-1984/harness/<name>.json",
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
			"game": GAME,
			"observations": {
				"lamp_addresses_seen": lamps,
				"physical_service_solenoid_to_public": mapping,
				"service_language": "numeric seven-segment diagnostics",
				"runs": {"init": init, "sol": sol, "sw": sw, "play": play, "tilt": tilt, "coins": coins, "order": order},
			},
			"raw_runs": raw_runs,
			"rom_archive_sha256": ROM_SHA,
		},
		"source": {
			"attribution": "pinmame-game-defs curator",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py: all relative POSIX paths, byte sizes and SHA256 sorted case-sensitively; exclude only manifest.json and manifest.sha256; canonical sorted-key compact UTF-8 JSON plus LF; SHA256 of those manifest bytes",
			"path": "external:pinmame-review-artifacts/laser-cue-1984/harness/manifest.json",
			"quality": "observed",
			"repository": "pinmame-game-defs",
			"revision": BASE,
			"sha256": manifest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def check(review_root: Path, root: Path = ROOT) -> None:
	if (root / OUTPUT).read_bytes() != canonical_bytes(build(review_root, root)):
		raise RuntimeError(f"{OUTPUT.as_posix()} differs from the evidence its raw runs produce")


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
		(ROOT / OUTPUT).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / OUTPUT).write_bytes(canonical_bytes(build(Path(args.review_root))))
	else:
		check(Path(args.review_root))
	print(f"{OUTPUT.as_posix()}: {'written' if args.write else 'verified'}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

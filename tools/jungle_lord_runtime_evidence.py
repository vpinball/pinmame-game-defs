"""Derive Jungle Lord's compact runtime evidence from its retained raw harness runs.

The nine raw runs stay outside Git under the review-artifacts root. This module rebuilds
``evidence/runtime/system-7/jungle-lord-1981.json`` from them and refuses a run from another game,
build or scenario, a step that does not line up with its scenario, a step whose solenoid outputs,
score, ball-in-play or credit reading or steady lamps differ from the expectations pinned below or in
``tools/seeds/williams/jungle-lord-1981-run-steps.json``, and any cited display frame that differs
from the reading pinned in ``tools/seeds/williams/jungle-lord-1981-display-readings.json``. Every
pinned frame must be cited exactly once.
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
GAME = "jngld_l2"
MACHINE_ID = "williams.jungle-lord.1981"
BASE = "72af3d263504ca8545957d39f4a9cdb7f6146494"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_SHA = "191e25a40e3281eeb9cdfd093ae99c617b99404f1d82870300d00ed3651e0fc9"
INIT_NVRAM_SHA = "d5e80042887984a7b30442d1037d77878567b2583e397037dba45699aa839c2e"
HARNESS = Path("williams.jungle-lord.1981/harness")
HARNESS_MANIFEST_SHA = "161d8124340eef4e05faab3365e3a96cb2f36f006d604dec1316e12deb388e40"
OUTPUT = Path("evidence/runtime/system-7/jungle-lord-1981.json")
# The rule runs were made later. They form a second bundle, so that the first one keeps its manifest.
RULES_HARNESS = Path("williams.jungle-lord.1981/harness-rules")
RULES_MANIFEST_SHA = "2eb1b490cc92384b5f9fdf8eff77a5045346ec787387b3418470a936581fdf7e"
RULES_OUTPUT = Path("evidence/runtime/system-7/jungle-lord-1981-rules.json")
RULES_READINGS = Path("tools/seeds/williams/jungle-lord-1981-rules-display-readings.json")
RULES_STEPS = Path("tools/seeds/williams/jungle-lord-1981-rules-run-steps.json")
READINGS = Path("tools/seeds/williams/jungle-lord-1981-display-readings.json")
STEPS = Path("tools/seeds/williams/jungle-lord-1981-run-steps.json")
SCENARIOS = {name: f"tools/harness-scenarios/system-7/jungle-lord-{suffix}.json" for name, suffix in {
	"init": "nvram-init", "sol": "solenoid-test", "sw": "switch-test", "coins": "coin-audits", "play": "gameplay",
	"multi": "multiball", "turn": "turnaround", "dt": "double-trouble", "tilt": "tilt-and-credits"}.items()}
RULES_SCENARIOS = {name: f"tools/harness-scenarios/system-7/jungle-lord-{suffix}.json" for name, suffix in {
	"memory": "five-bank-memory", "loop": "loop-spots-letter", "dt2": "double-trouble-carryover", "lock": "lock-release",
	"f35": "conservative-last-letter", "mbank": "multiball-bank", "f32": "conservative-multiball-bank",
	"upper": "upper-eject-hole", "expiry": "lock-expiry", "recover": "multiball-recovery"}.items()}
OUTPUTS = {OUTPUT: False, RULES_OUTPUT: True}
GAMES = ("play", "multi", "turn", "dt", "tilt")
DECODER = {0: " ", 63: "0", 6: "1", 91: "2", 79: "3", 102: "4", 109: "5", 125: "6", 124: "6", 7: "7", 127: "8", 111: "9", 103: "9"}
BALL_IN_PLAY = (4, 5)
CREDITS = (6, 7)
PLAYER_1 = 2
SPECIAL_SOLENOIDS = {12: 17, 28: 18, 40: 19}
LAST_SCANNED_SWITCH = 50
# Coin lockout and game-on are on when Test 02 starts, so their steps begin by switching them off.
RESTS_ENERGIZED = {16, 25}
MINI_FIELD_LAMPS = (24, 32, 38, 47, 48)
# Longest time, in any run, that the ROM leaves two mini-field illumination lamps in different states.
MINI_FIELD_SKEW_LIMIT_S = 0.11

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


def folder(name: str) -> Path:
	return RULES_HARNESS if name in RULES_SCENARIOS else HARNESS


def raw_loader(review_root: Path) -> RunLoader:
	return lambda name: load_json(review_root / folder(name) / f"{name}.json")


class Frames:
	"""Pinned display readings; each must be cited once and match its raw frame exactly."""

	def __init__(self, seed_path: Path, runs: dict[str, dict[str, Any]]) -> None:
		seed = load_json(seed_path)
		if seed.get("format") != "pinmame-segment-readings" or seed.get("game") != GAME:
			raise RuntimeError("display-readings seed is not Jungle Lord's")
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
	if run.get("handle_mechanics") != 0 or run.get("pulses") != [] or run.get("initial_switches") != []:
		raise RuntimeError(f"raw run {name} used mechanics handling, self-test pulses or initial closures")
	scenario = root / {**SCENARIOS, **RULES_SCENARIOS}[name]
	if run["scenario"]["sha256"] != sha(scenario):
		raise RuntimeError(f"raw run {name} used another scenario")
	actions = load_json(scenario)["actions"]
	if len(run["steps"]) != len(actions) or run["scenario"]["action_count"] != len(actions):
		raise RuntimeError(f"raw run {name} does not cover its scenario")
	if len(run["snapshots"]) < len(actions) + 1:
		raise RuntimeError(f"raw run {name} lacks a snapshot for some step")
	for step, action in zip(run["steps"], actions):
		if any(step.get(key) != action.get(key) for key in ("label", "type", "switch")):
			raise RuntimeError(f"raw run {name} step differs from its scenario action: {action['label']}")


def watched(snapshot: dict[str, Any]) -> dict[int, int]:
	return {w["number"]: w["state"] for w in snapshot["watched_switches"]}


def solenoid_states(step: dict[str, Any]) -> dict[int, list[int]]:
	return {t["number"]: t["states"] for t in step["transitions"]["solenoids"]}


def step_solenoids(step: dict[str, Any]) -> list[int]:
	return sorted(solenoid_states(step))


def compact(states: dict[int, list[int]]) -> str:
	"""``"3:1 20:10"``: solenoid 3 switched on, 20 on and off again, during one step."""
	return " ".join(f"{number}:{''.join(map(str, states[number]))}" for number in sorted(states))


def init_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	snap = run["snapshots"]
	if len(snap) != 2 or snap[1]["label"] != run["steps"][0]["label"]:
		raise RuntimeError("init run snapshots do not line up")
	p1 = frames.response("init", 1, PLAYER_1)
	bip, bip_text = frames.pair("init", 1, BALL_IN_PLAY)
	credit, credit_text = frames.pair("init", 1, CREDITS)
	if (credit_text, bip_text, p1["interpreted_text"]) != ("04", "00", " 2503 2"):
		raise RuntimeError("init run is not on the Bookkeeping Mode screen for 2503 2")
	return {
		"named_action_observations": [{
			"label": f"power-up from empty CMOS: credits {credit_text}, ball in play {bip_text}, player 1 '{p1['interpreted_text']}'",
			"input_kind": "key", "input_name": "power-up with no host input", "observed_switch_addresses": [],
			"display_responses": [p1, *bip, *credit], "active_solenoid_addresses": sorted(snap[1]["active_solenoids"]),
			"transitioned_solenoid_addresses": [], "result": "observed"}],
		"note": "First power-up in Bookkeeping Mode: credits 04, ball in play 00 and the game-identification number in the player 1 display. The booklet prints that number as 2503 1; this L-2 ROM shows 2503 2. This run writes the NVRAM every later run starts from.",
	}


def advance(label: str, responses: list[dict[str, Any]], snapshot: dict[str, Any], transitioned: list[int]) -> dict[str, Any]:
	return {"label": label, "input_kind": "switch", "input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7],
		"display_responses": responses, "active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
		"transitioned_solenoid_addresses": transitioned, "result": "observed"}


def solenoid_test_observations(frames: Frames, run: dict[str, Any]) -> tuple[dict[str, Any], dict[str, int]]:
	steps, snaps = run["steps"], run["snapshots"]
	if len(snaps) != len(steps) + 1 or any(s["label"] != t["label"] for s, t in zip(snaps[1:], steps)):
		raise RuntimeError("solenoid-test snapshots do not pair one-to-one with steps")
	entry = next(i for i, t in enumerate(steps) if t["label"].startswith("Advance: Test 02"))
	credit, credit_text = frames.pair("sol", entry + 1, CREDITS)
	bip, bip_text = frames.pair("sol", entry + 1, BALL_IN_PLAY, 1)
	if (credit_text, bip_text) != ("02", "01") or solenoid_states(steps[entry]) != {1: [1, 0]}:
		raise RuntimeError("Test 02 entry does not show 02 / 01 with solenoid 1 pulsing")
	mapping, carried, number = {"1": 1}, [], 2
	actions = [advance("Advance into Test 02: credits 02, ball in play 01, solenoid 1 pulses", [*credit, *bip], snaps[entry + 1], [1])]
	for index in range(entry + 1, len(steps)):
		step = steps[index]
		if not step["label"].startswith("Advance: next solenoid step"):
			continue
		shown = number if number <= 25 else 1
		responses, text = frames.pair("sol", index + 1, BALL_IN_PLAY, shown)
		states = solenoid_states(step)
		if text != f"{shown:02d}" or shown not in states or any(n != shown - 1 for n in states if n != shown):
			raise RuntimeError(f"Test 02 step {shown} shows {text} and moves {states}")
		if len(states) > 1:
			carried.append(shown)
		if states[shown][0] != (0 if shown in RESTS_ENERGIZED else 1) or (shown == 16 and 16 in snaps[index + 1]["active_solenoids"]):
			raise RuntimeError(f"Test 02 step {shown} moves its output the wrong way: {states[shown]}")
		mapping[str(shown)] = shown
		actions.append(advance(f"Advance: Test 02 step {text}, public solenoid {shown} transitions {states[shown]}", responses, snaps[index + 1], sorted(states)))
		number += 1
	if number != 27 or sorted(mapping, key=int) != [str(n) for n in range(1, 26)] or carried != [5, 24, 25]:
		raise RuntimeError(f"Test 02 did not step through 01-25 and back to 01 as expected: {number}, {carried}")
	if sorted({e["number"] for e in run["events"] if e["event"] == "lamp"}) != list(range(1, 65)):
		raise RuntimeError("Test 01 did not drive lamps 1-64")
	sequence = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1]
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": sequence,
		"solenoid_addresses_seen": sorted(set(sequence)),
		"note": "Each Advance in Manual-Down shows the next step number in the ball-in-play display and pulses that public solenoid; at steps 05, 24 and 25 the preceding step's last pulse still falls inside the step. The step after 25 is 01 again. Step 16 turns the coin lockout off from its energized rest and step 25 starts by dropping game-on 25. Steps 23 and 24 pulse outputs the solenoid table does not list.",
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
	actions = [advance("Advance into Test 03: credits 03, ball in play blank", [*credit, *bip], snaps[entry], [])]
	for number in range(1, 65):
		index = find(f"close public switch {number} and read the ball-in-play display (held)")
		if watched(snaps[index]).get(number) != 1:
			raise RuntimeError(f"switch {number} was not held in its snapshot")
		shown = number <= LAST_SCANNED_SWITCH
		responses, text = frames.pair("sw", index, BALL_IN_PLAY, number if shown else None)
		if text != (f"{number:02d}" if shown else "  "):
			raise RuntimeError(f"Test 03 reading for held switch {number} is {text!r}")
		transitioned = step_solenoids(next(s for s in steps if s.get("switch") == number))
		if transitioned != ([SPECIAL_SOLENOIDS[number]] if number in SPECIAL_SOLENOIDS else []):
			raise RuntimeError(f"held switch {number} drove solenoids {transitioned}")
		actions.append({"label": f"hold public switch {number}: ball in play '{text}'", "input_kind": "switch", "input_address": number,
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [number], "display_responses": responses,
			"active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]), "transitioned_solenoid_addresses": transitioned,
			"result": "observed" if shown else "no_matching_transition"})
	for button, pair, side in ((84, [47, 48], "left"), (82, [45, 46], "right")):
		index = find(f"hold synthetic {side} flipper button {button} and read the ball-in-play display (held)")
		responses, text = frames.pair("sw", index, BALL_IN_PLAY)
		held = sorted(set(snaps[index]["active_solenoids"]) & {45, 46, 47, 48})
		if watched(snaps[index]).get(button) != 1 or text.strip() or held != pair or step_solenoids(next(s for s in steps if s.get("switch") == button)) != pair:
			raise RuntimeError(f"button {button} did not behave as FLIP_SWNO(0,0) with outputs {pair}")
		actions.append({"label": f"hold {side} flipper button {button}: ball in play blank, outputs {pair}",
			"input_kind": "switch", "input_address": button, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [button],
			"display_responses": responses, "active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]),
			"transitioned_solenoid_addresses": pair, "held_synthetic_solenoid_addresses": held, "result": "observed"})
	return {
		"named_action_observations": actions,
		"note": "Held closures of public 1-50 each show their own number in the ball-in-play display, including the printed Not Used positions 11 and 48; 51-64 show nothing. Closing 12, 28 and 40 also fires special solenoids 17, 18 and 19. Flipper buttons 82 and 84 drive the synthetic pairs 45/46 and 47/48 and reach no matrix switch.",
		"limitation": "Readings are taken from held snapshots. That 11 and 48 report shows the ROM scans up to 50; it does not prove contacts are fitted there. The special-solenoid pulses come from PinMAME's s7.c switch loop, not from the ROM.",
	}


# Bookkeeping functions after one coin on switch 4, two on 5 and three on 6.
COIN_AUDITS = {
	"Advance: Bookkeeping Mode, function 00": ("00", "2503 2"),
	"Advance: function 01": ("01", "0003"),
	"Advance: function 02": ("02", "0002"),
	"Advance: function 03": ("03", "0001"),
	"Advance: function 04": ("04", "0028"),
}


def coin_audit_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	steps, snaps = run["steps"], run["snapshots"]
	if [s.get("switch") for s in steps if s["label"].startswith("coin ")] != [4, 5, 5, 6, 6, 6]:
		raise RuntimeError("coin run closed other switches")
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
		actions.append(advance(f"{label}: player 1 '{value}'", [player, *bip, *credit], snaps[index], []))
	return {
		"named_action_observations": actions,
		"note": "One coin on public switch 4, two on 5 and three on 6. The booklet names bookkeeping function 01 the left chute, 02 the center and 03 the right, and the ROM counts 3, 2 and 1 there, so it counts switch 6 as the left chute, 5 as the center and 4 as the right, as the switch chart prints them. The run cannot show which physical chute closes which switch.",
	}


# Steady lamps at the end of a step: (run, label, lamps on, lamps off). A lamp counts as steady when it changes at most twice in the step.
LAMP_STATES: list[tuple[str, str, list[int], list[int]]] = [
	("play", "1 target 17", [17], []),
	("play", "2 target 18", [17, 18], []),
	("play", "3 target 19", [17, 18, 19], []),
	("play", "4 rollover 20", [17, 18, 19, 20], [21, 26]),
	("play", "extra kick lit: wait for mini-ball kicker 20 (kick 1)", [24, 32, 38, 47, 48], [17, 18, 19, 20, 21, 26]),
	("play", "extra kick lit: wait for lower eject hole coil 7", [26], [24, 32, 38, 44, 47, 48]),
	("play", "first bank: right 3-bank lower target (switch 25) down", [8], [9, 10, 25]),
	("play", "first bank: right 3-bank center target (switch 26) down", [8, 9], [10, 25]),
	("play", "first bank: wait for right 3-bank reset 5", [8, 9, 10], [11, 12]),
	("play", "second bank: left 3-bank lower target (switch 29) down", [39], [29, 40, 41]),
	("play", "second bank: left 3-bank center target (switch 30) down", [39, 40], [29, 41]),
	("play", "second bank: wait for left 3-bank reset 4", [39, 40, 41], [42, 43]),
	("play", "left magnet button 50 held", [39], [40, 41]),
	("play", "right magnet button 49 held", [8], [9, 10]),
	("multi", "L: ball rests in lower eject hole 39", [49], [*range(50, 61)]),
	("multi", "L: ball leaves lower eject hole 39", [13, *range(49, 54)], [14, 15, 16, 24, 32, 38, 47, 48, *range(54, 61)]),
	("multi", "O: ball leaves upper eject hole 38", [13, 14, *range(49, 57)], [15, 16, *range(57, 61)]),
	("multi", "R: ball leaves lower eject hole 39", [13, 14, 15, 58], [16, *range(49, 58), 59, 60]),
	("multi", "multi-ball start: ball A leaves lower eject hole 39", [49, 58], [*range(50, 58), 59, 60]),
	("multi", "multi-ball L: ball leaves lower eject hole 39", [13, 28], [14, 15, 16]),
	("multi", "multi-ball D: mini-ball rolls over D rollover 16", [13, 14, 15, 16, 28], []),
	("turn", "left entry: turnaround lower rollover 24 first", [], [22, 23]),
	("turn", "left entry: then turnaround upper rollover 32", [22], [23]),
	("turn", "right entry, nothing lit: then turnaround lower rollover 24", [22], [23, 61]),
	("turn", "5 rollover 21 before 3X", [61], [62, 63, 64]),
	("turn", "4 rollover 20 before 5X", [61, 62], [63, 64]),
	("turn", "5 rollover 21 before 10X", [61, 62, 63], [64]),
	("turn", "right drain lane 23, shield unlit", [61, 62, 63, 64], []),
	("turn", "left drain lane 22, shield lit", [22], [23]),
	("turn", "returned ball: ball B passes playfield entry 44", [], [22, 23]),
	("dt", "pass 1: lamps after the resets", [34, 36], [33, 35, 37, 46]),
	("dt", "pass 2: lamps after the resets", [33, 35, 37], [34, 36, 46]),
	("dt", "pass 3: lamps after the resets", [33, 34, 36, 37], [35, 46]),
	("dt", "pass 4: lamps after the resets", [33, 34, 35, 36, 37], [46]),
	("dt", "Double-Trouble: 5-bank target 3 (switch 35) raised", [35], [33, 34, 36, 37]),
	("tilt", "ball 1: plumb bob tilt 1, closure 3", [3], []),
	("tilt", "ball 2: ball roll tilt 2, first closure", [3], []),
	("tilt", "ball 3: playfield tilt 41, closure 3", [3], []),
	("memory", "pass 2: 5-bank target 2 (switch 34) down", [34, 36], [33, 35, 37]),
	("memory", "ball 2: ball A passes playfield entry 44", [34, 36], [33, 35, 37]),
	("memory", "ball 2: 5-bank target 5 (switch 37) raised", [33, 35, 37], [34, 36]),
	("loop", "right entry for 10X: turnaround lower rollover 24", [61, 62, 63], [22, 23, 30]),
	("loop", "10X made: right entry, turnaround lower rollover 24", [22, 64], [23, 30]),
	("loop", "10X made: second right entry, turnaround lower rollover 24", [22, 23, 64], [30]),
	("dt2", "Double-Trouble: 5-bank target 2 (switch 34) raised", [34, 46], [33, 35, 36, 37]),
	("dt2", "timing stopped: 6 s with the ball in the eject hole", [34], [46]),
	("dt2", "ball 2: ball A rests in ballshooter trough 43 for 6 s", [], [33, 34, 35, 36, 37, 46]),
	("dt2", "ball 2: 5-bank target 5 (switch 37) raised and left alone for 10 s", [37], [33, 34, 35, 36, 46]),
	("f35", "last letter: lamps after the right 3-bank", [13, 14, 15], [16, 45]),
	("mbank", "multi-ball start: ball A leaves lower eject hole 39", [28], [13, 14, 15, 16]),
	("f32", "multi-ball: lamps after the right 3-bank", [28], [13, 14, 15, 16]),
]
# Lamps that flash through a step: (run, label, lamps), each switching at least five times.
LAMP_FLASHES: list[tuple[str, str, list[int]]] = [
	("play", "4 rollover 20", [31, 44]),
	("play", "first bank: lamps after the right 3-bank", [25]),
	("play", "second bank: lamps after the left 3-bank", [45]),
	("loop", "10X made: 4 rollover 20", [30]),
	("loop", "10X made: 5 rollover 21", [30]),
	("mbank", "multi-ball: lamps after the right 3-bank", [16]),
]
# The run "loop" is the one that lights lamp 30.
NEVER_IN_PLAY = {"solenoids": {23, 24}, "lamps": {30}}
GAME_NOTES = {
	"play": (
		"Start sets game-on 25, pulses the five-bank release 14, raises target 3 with 11, pulses the 3-bank resets 4 and 5 and throws the ball from ramp switch 9 with 2; the other ball then rolls from 10 to 9. Kicker switches 40, 28 and 12 fire 19, 18 and 17 through PinMAME's s7.c special-switch loop. "
		"Making 1, 2, 3, 4 and 5 lights 2X Scoring 26, and every score after that is doubled. In ordinary play a ball in either eject hole turns 3 on, lights the mini-field lamps 24, 32, 38, 47 and 48, and fires mini-ball kicker 20; a rollover then lights its letter, 3 goes off and the eject coil 7 (lower) or 8 (upper) fires. With lamp 44 flashing the mini-ball is kicked twice. "
		"A letter that is already lit sounds buzzer 6 twice, half a second apart. Completing a 3-bank fires its reset and lights the next lamps of its magnet; it also spots a letter. With L-O-R-D complete, lamp 45 flashes and the next eject hole starts Multi-Ball without a mini-ball kick: 3 comes on for about ten seconds, 15 joins it after three, lamps 7 and 28 light, 2 throws the second ball, and the first is ejected half a second after the second has passed 44. The ball-in-play display then counts down from 35. "
		"Button 50 fires magnet relay 21 and 49 fires 22, and each use puts out all but the bottom lamp."),
	"multi": (
		"The bonus advances four steps with L 13, three with O 14, two with R 15 and one with D 16, the values printed at the four lanes from left to right. Four mini-field letters in four visits light 13, 14, 15 and 16, then Multi-Ball starts from the lower hole. The ball-in-play display counts down from 35; the first step, to 34, comes {start_44} s after the second ball closes 44, and the count stands still while the mini-ball plays for a ball in an eject hole, although a step can still appear in the first half second after the ball arrives. During Multi-Ball a held ball does not turn 3 on, and completing L-O-R-D again adds a credit and pulses 15 and 3. The first ball to drain is kicked over by 1 with a buzzer 6 pulse; play continues with the other. With both balls down before the timer ends, 2 serves one again and the count goes on."),
	"turn": (
		"24 then 32 scores 1,000 twice and lights Left Drain Shield 22. 32 then 24 scores 1,000 and 16,000 with neither 31 nor 44 lit. After rollover 20 or 21, 32 then 24 scores 1,000 twice and lights 2X, 3X, 5X and 10X (61-64) in turn. With shield 22 lit, left drain lane 22 turns 3 on and 25 off, flashes Keep Shooting 27, and the ROM serves a ball on the same ball number; after that serve passes 44 the shield is out. "
		"With the shield out the drain ends the ball and the bonus at 10X adds 110,000. Ball 2 starts with the multiplier and the bonus reset."),
	"memory": (
		"With target 2 of the pair 2 and 4 down, a mini-ball kicked from the lower hole closes no lane switch: it is kicked again about four seconds later, and about four seconds after that the ball is ejected without a letter. The ball then drains. Before ball 2 is served, 14 drops the bank and 12 alone raises target 4; hitting it completes the pass and raises 1, 3 and 5."),
	"loop": (
		"With 10X made, rollover 20 or 21 flashes Loop Spots Letter 30 instead of the bonus lamp 31. A turnaround from the right while it flashes puts it out and lights a Drain Shield: 22 the first time, 23 the second."),
	"dt2": (
		"A Double-Trouble target comes up five seconds before 14 drops it in the run 'dt'. Here the ball enters an eject hole after half a second and stays about nine seconds: 14 does not fire and lamp 46 is dark until the lane switch closes. The ball then drains. With the serve of ball 2, 14 drops the target and the arrows go out, and nothing happens for the 6 s the ball rests in the shooter lane. When switch 44 closes, 13 raises target 5 with lamp 46 dark. Left alone for {hold} s it stays up, and no other target coil fires; {next_reset} s after it goes down, the next target rises."),
	"lock": (
		"The second ball rests on 43 for {rest} s and 44 is never closed. The count starts without it: the first step, to 34, comes {start_43} s after the ball reaches 43, and the count runs on although the first ball is still locked, down to {at_plunge} when 43 opens. Coil 7 fires {release} s after that, with {at_release} on the display. When 44 closes, in the runs 'play', 'multi' and 'mbank', the ball is ejected within a second."),
	"upper": (
		"The upper eject hole follows the same rules: a mini-ball that closes no lane switch is kicked a second time and coil 8 then ejects the ball, and a ball locked there is released {release} s after the second ball leaves 43 when 44 stays open. The count again starts by itself, with 34 shown {start_43} s after the second ball reaches 43."),
	"expiry": (
		"The second ball rests on 43 for {rest} s, longer than the count lasts. The count runs out {end} s after the ball reached 43: 4 and 5 raise both 3-banks, buzzer 6 sounds for {buzzer} s and the display returns to the ball number. The locked ball stays where it is for the {after_end} s until the second ball is plunged, and coil 7 ejects it {eject_44} s after 44 closes. Play goes on with ball 1."),
	"recover": (
		"As in the run 'multi', both balls drain while the count still runs and one is served again. The count goes on with that ball and runs out: 4 and 5 raise both 3-banks, buzzer 6 sounds for {buzzer} s and the display shows ball 1 again. When the ball then drains, the next serve is ball 2."),
	"f35": (
		"Adjustment function 35 reads 00 and is raised to 01. With L, O and R lit, completing the right 3-bank does not light D. With the factory setting the run 'play' lights the last letter this way."),
	"mbank": (
		"With factory adjustments, completing the right 3-bank during Multi-Ball lights D 16."),
	"f32": (
		"Adjustment function 32 reads 01 and is lowered to 00. Completing the right 3-bank during Multi-Ball then lights no letter."),
	"dt": (
		"Only target 3 is up at the start. Each completed pass raises the next set: 2 and 4; 1, 3 and 5; 1, 2, 4 and 5; then all five. Every lit target scores 10,000. Clearing all five starts Double-Trouble: one target, here 3, is raised alone and stays up until hit. The next target comes up with Double-Trouble lamp 46 and its own arrow; left alone, release 14 drops it again and the ROM raises another."),
	"tilt": (
		"The first two plumb-bob closures and the first two playfield-tilt closures pulse 3; the third holds 3 on, drops 25 and lights Tilt 3. The first ball-roll closure tilts at once. 25 returns around the next serve. After the game 3 goes off. Coin switch 5 adds ten credits; the coin that takes the credits to 32, over the default maximum of 30, turns coin lockout 16 off. Slam tilt 7 in game over drops nothing: 25 is already off."),
}


def lamp_changes(step: dict[str, Any]) -> dict[int, int]:
	return {t["number"]: len(t["states"]) for t in step["transitions"]["lamps"]}


def game_observations(frames: Frames, name: str, run: dict[str, Any], expected: list[dict[str, Any]]) -> dict[str, Any]:
	steps, snaps = run["steps"], run["snapshots"]
	index_of = {s["label"]: i for i, s in enumerate(snaps)}
	labels = [s["label"] for s in steps]
	if len(index_of) != len(snaps) or labels != [e["label"] for e in expected]:
		raise RuntimeError(f"{name} run labels differ from the pinned step list")
	by_label = {s["label"]: s for s in steps}
	for key, label, on, off in LAMP_STATES:
		if key == name:
			active, changes = set(snaps[index_of[label]]["active_lamps"]), lamp_changes(by_label[label])
			if not set(on) <= active or set(off) & active or any(changes.get(n, 0) > 2 for n in [*on, *off]):
				raise RuntimeError(f"steady lamps at '{label}' differ")
	for key, label, lamps in LAMP_FLASHES:
		if key == name and any(lamp_changes(by_label[label]).get(n, 0) < 5 for n in lamps):
			raise RuntimeError(f"lamps {lamps} do not flash at '{label}'")
	actions = []
	for step, pin in zip(steps, expected):
		label = step["label"]
		states = solenoid_states(step)
		if compact(states) != pin["solenoids"]:
			raise RuntimeError(f"{name} step '{label}' solenoids {compact(states)!r} != expected {pin['solenoids']!r}")
		snapshot = index_of[label]
		responses = []
		outcome = f"{label}: solenoids {pin['solenoids']}" if states else f"{label}: no solenoid transition"
		if "score" in pin:
			response = frames.response(name, snapshot, PLAYER_1)
			if int(response["interpreted_text"].replace(",", "")) != pin["score"]:
				raise RuntimeError(f"score at '{label}' reads {response['interpreted_text']!r}")
			responses.append(response)
			outcome += f"; score {pin['score']:,}"
		for key, indices, word in (("ball_in_play", BALL_IN_PLAY, "ball in play"), ("credits", CREDITS, "credits")):
			if key in pin:
				pair, text = frames.pair(name, snapshot, indices)
				if text != pin[key]:
					raise RuntimeError(f"{word} at '{label}' reads {text!r}")
				responses += pair
				outcome += f"; {word} '{text}'"
		for key, lamp_label, on, off in LAMP_STATES:
			if (key, lamp_label) == (name, label):
				outcome += "; steady lamps " + " and ".join(f"{word} {numbers}" for word, numbers in (("on", on), ("off", off)) if numbers)
		for key, lamp_label, lamps in LAMP_FLASHES:
			if (key, lamp_label) == (name, label):
				outcome += f"; flashing lamps {lamps}"
		if "adjustment" in pin:
			value = frames.response(name, snapshot, PLAYER_1)
			pair, function = frames.pair(name, snapshot, BALL_IN_PLAY)
			if [function, value["interpreted_text"].strip()] != pin["adjustment"]:
				raise RuntimeError(f"adjustment at '{label}' reads {function!r} {value['interpreted_text']!r}")
			responses += [value, *pair]
			outcome += f"; function {function} reads {value['interpreted_text'].strip()}"
		switch = step.get("switch")
		actions.append({
			"label": outcome,
			"input_kind": "switch" if switch is not None else "key",
			**({"input_address": switch} if switch is not None else {"input_name": step["type"]}),
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch] if switch is not None else [],
			**({"display_responses": responses} if responses else {}),
			"active_solenoid_addresses": sorted(snaps[snapshot]["active_solenoids"]), "transitioned_solenoid_addresses": sorted(states),
			"result": "observed" if states or responses or any((k, l) == (name, label) for k, l, *_ in [*LAMP_STATES, *LAMP_FLASHES]) else "no_matching_transition"})
	solenoid_events = [e for e in run["events"] if e["event"] == "solenoid"]
	if NEVER_IN_PLAY["solenoids"] & {e["number"] for e in solenoid_events}:
		raise RuntimeError(f"{name} run drives a solenoid its note says is never driven")
	before_start = snaps[index_of["credit button 3: start a one-player game"] - 1]["time_s"]
	start = next(e["time_s"] for e in solenoid_events if e["number"] == 25 and e["state"] == 1 and e["time_s"] > before_start)
	tilted_out = snaps[index_of["ball 3 tilted: wait for ball release 1"]]["time_s"] if name == "tilt" else float("inf")
	if name != "loop" and NEVER_IN_PLAY["lamps"] & {e["number"] for e in run["events"] if e["event"] == "lamp" and e["state"] == 1 and start + 0.5 < e["time_s"] < tilted_out}:
		raise RuntimeError(f"{name} run lights a lamp its note says stays dark in play")
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": [e["number"] for e in solenoid_events if e["state"] == 1],
		"solenoid_addresses_seen": sorted({e["number"] for e in solenoid_events}),
		"note": GAME_NOTES[name].format(**timed_facts(name, run)),
		"limitation": "The host writes every ball-presence and target switch itself; those writes are stimulus, not ROM evidence, and a wait_until_output ends on the first transition. In a solenoid list 3:10 means 3 switched on and off again within the step. Only the run 'loop' of the rules bundle lights Loop Spots Letter 30 in play.",
	}


def countdown(run: dict[str, Any]) -> dict[int, float]:
	"""When the Multi-Ball count first shows each value; a value counts only as the successor of the one before."""
	cells = dict.fromkeys(BALL_IN_PLAY, "")
	shown: dict[int, float] = {}
	for event in run["events"]:
		if event["event"] == "display" and event.get("index") in cells:
			cells[event["index"]] = decode(event["segments"])
			text = "".join(cells[index] for index in BALL_IN_PLAY)
			if text == f"{min(shown) - 1 if shown else 35:02d}":
				shown[int(text)] = event["time_s"]
	return shown


def timed_facts(name: str, run: dict[str, Any]) -> dict[str, str]:
	"""Orders and times that a run's note states, taken from the raw events and refused when the order differs."""
	switches = [(e["time_s"], e["number"], e["state"]) for e in run["events"] if e["event"] == "switch"]
	coils = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1]
	if name == "dt2":
		raised = max(t for t, n, s in switches if (n, s) == (37, 0))
		entry = max(t for t, n, s in switches if (n, s) == (44, 1))
		hit = min(t for t, n, s in switches if (n, s) == (37, 1) and t > raised)
		targets = [(t, n) for t, n in coils if 9 <= n <= 14]
		if [n for t, n in targets if entry < t < raised] != [13] or any(raised <= t <= hit for t, _ in targets) or not any(t > hit and n != 14 for t, n in targets):
			raise RuntimeError("dt2: the target raised after the drain is not left alone until its hit")
		return {"hold": f"{hit - raised:.0f}", "next_reset": f"{min(t for t, _ in targets if t > hit) - hit:.2f}"}
	if name not in ("multi", "lock", "upper", "expiry", "recover"):
		return {}
	count = countdown(run)
	facts = {}
	if name in ("expiry", "recover"):
		# The count is over when the banks rise and the buzzer sounds after 01.
		if 1 not in count:
			raise RuntimeError(f"{name}: the count does not run down to 01")
		end = min(t for t, n in coils if n == 4 and t > count[1])
		buzzer = [e["time_s"] for e in run["events"] if e["event"] == "solenoid" and e["number"] == 6 and e["time_s"] > end][:2]
		if [n for t, n in coils if count[1] < t <= buzzer[0]] != [4, 5, 6]:
			raise RuntimeError(f"{name}: the count does not end with 4, 5 and 6")
		facts["buzzer"] = f"{buzzer[1] - buzzer[0]:.0f}"
		if name == "recover":
			served = max(t for t, n in coils if n == 2 and t < end)
			if not count[26] < served < count[24]:
				raise RuntimeError("recover: no ball is served again while the count runs")
			return facts
	arrived = max(t for t, n, s in switches if (n, s) == (43, 1) and t < count[34])
	if name == "multi":
		entry = max(t for t, n, s in switches if (n, s) == (44, 1) and t < count[34])
		for closed, hole in [(t, n) for t, n, s in switches if n in (38, 39) and s == 1 and t > entry]:
			ejected = min(t for t, n in coils if n == {38: 8, 39: 7}[hole] and t > closed)
			# In the run a step still appears up to 0.4 s after a ball arrives.
			if any(closed + 0.5 < t < ejected for t in count.values()):
				raise RuntimeError("multi: the count runs while a ball rests in an eject hole")
			if not any(ejected < t < ejected + 2 for t in count.values()):
				raise RuntimeError("multi: the count does not go on after an eject")
		if not any(t > max(t for t, n in coils if n == 2) for t in count.values()):
			raise RuntimeError("multi: the count does not go on after the return serve")
		return {"start_44": f"{count[34] - entry:.1f}"}
	plunged = min(t for t, n, s in switches if (n, s) == (43, 0) and t > arrived)
	if name == "expiry":
		entry = min(t for t, n, s in switches if (n, s) == (44, 1) and t > plunged)
		released = min((t for t, n in coils if n == 7 and t > arrived), default=0.0)
		if not arrived < count[34] < end < plunged < entry < released:
			raise RuntimeError("expiry: the locked ball does not wait for switch 44 after the count has run out")
		return {**facts, "rest": f"{plunged - arrived:.0f}", "end": f"{end - arrived:.0f}", "after_end": f"{plunged - end:.0f}", "eject_44": f"{released - entry:.1f}"}
	released = min((t for t, n in coils if n == {"lock": 7, "upper": 8}[name] and t > arrived), default=0.0)
	if not arrived < count[34] < plunged < released or any(n == 44 and t > arrived for t, n, _ in switches):
		raise RuntimeError(f"{name}: the count and the release of the locked ball are not in the stated order")
	reading = lambda moment: str(min(value for value, t in count.items() if t <= moment))
	return {"rest": f"{plunged - arrived:.0f}", "start_43": f"{count[34] - arrived:.1f}", "release": f"{released - plunged:.1f}",
		"at_plunge": reading(plunged), "at_release": reading(released)}


def mini_field_skew(run: dict[str, Any]) -> float:
	states = dict.fromkeys(MINI_FIELD_LAMPS, 0)
	since, longest = None, 0.0
	for event in run["events"]:
		if event["event"] != "lamp" or event["number"] not in states:
			continue
		states[event["number"]] = event["state"]
		equal = len(set(states.values())) == 1
		if not equal and since is None:
			since = event["time_s"]
		elif equal and since is not None:
			longest, since = max(longest, event["time_s"] - since), None
	if since is not None:
		raise RuntimeError("the mini-field lamps differ at the end of a run")
	return round(longest, 3)


def build(review_root: Path, root: Path = ROOT, loader: RunLoader | None = None, rules: bool = False) -> dict[str, Any]:
	harness, pinned_manifest, readings, steps, scenarios = ((RULES_HARNESS, RULES_MANIFEST_SHA, RULES_READINGS, RULES_STEPS, RULES_SCENARIOS) if rules
		else (HARNESS, HARNESS_MANIFEST_SHA, READINGS, STEPS, SCENARIOS))
	games = tuple(scenarios) if rules else GAMES
	runs = {name: (loader or raw_loader(review_root))(name) for name in scenarios}
	for name, run in runs.items():
		check_run(name, run, root)
	pinned = load_json(root / steps)
	if pinned.get("format") != "pinmame-run-step-expectations" or pinned.get("game") != GAME or sorted(pinned["runs"]) != sorted(games):
		raise RuntimeError("run-step seed is not Jungle Lord's")
	frames = Frames(root / readings, runs)
	observations: dict[str, Any] = {}
	service: dict[str, Any] = {}
	if not rules:
		observations["init"] = init_observations(frames, runs["init"])
		observations["sol"], mapping = solenoid_test_observations(frames, runs["sol"])
		observations["sw"] = switch_test_observations(frames, runs["sw"])
		observations["coins"] = coin_audit_observations(frames, runs["coins"])
		service = {"lamp_addresses_seen": sorted({e["number"] for e in runs["sol"]["events"] if e["event"] == "lamp"}), "physical_service_solenoid_to_public": mapping,
			"service_language": "numeric seven-segment diagnostics"}
	for name in games:
		observations[name] = game_observations(frames, name, runs[name], pinned["runs"][name])
	frames.finish()
	skew = {name: mini_field_skew(run) for name, run in runs.items()}
	if max(skew.values()) > MINI_FIELD_SKEW_LIMIT_S:
		raise RuntimeError(f"mini-field illumination lamps differ for longer than {MINI_FIELD_SKEW_LIMIT_S} s: {skew}")
	manifest = check_manifest(review_root / harness, GAME)
	if manifest != pinned_manifest:
		raise RuntimeError(f"harness manifest is {manifest}, not the pinned {pinned_manifest}")
	if sha(review_root / HARNESS / "init-state/nvram" / f"{GAME}.nv") != INIT_NVRAM_SHA:
		raise RuntimeError("initialized NVRAM differs from the pinned one")
	raw_runs = []
	for name, run in runs.items():
		raw_runs.append({
			"name": name, "sha256": sha(review_root / harness / f"{name}.json"),
			"scenario_path": scenarios[name], "scenario_sha256": run["scenario"]["sha256"], "action_count": run["scenario"]["action_count"],
			"watch_switches": run["watch_switches"], "self_test_pulses": 0, "boot_wait_s": 2.0, "snapshot_count": len(run["snapshots"]),
			"nvram_initialization": ("Empty CMOS: a new state directory and one power-up." if name == "init" else
				f"A new state directory seeded only with the init run's NVRAM, {HARNESS.name}/init-state/nvram/{GAME}.nv, SHA-256 {INIT_NVRAM_SHA}."),
		})
	base = harness.as_posix()
	return {
		"driver_ids": [GAME],
		"extractor": {"id": "tools/jungle_lord_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": (
			"Ten later jngld_l2 runs settle rules that the first bundle leaves open: the five-bank's memory from ball to ball and in Double-Trouble, mini-balls that miss every lane from both eject holes, the turnaround shot with 10X made, the Multi-Ball count and the release of a locked ball in both holes when switch 44 stays open, the end of the count with both balls still held and with one ball returned, and 3-banks spotting letters with factory and conservative settings of functions 32 and 35. "
			"No run establishes bulb quantity, physical location or mechanical timing.") if rules else (
			"jngld_l2 Test 02 steps 01-25 operate public solenoids 1-25 one at a time and Test 03 names held switches 1-50 and nothing for 51-64; flipper buttons reach no matrix switch. One run reads the coin audits: 4 right, 5 center, 6 left. "
			"Five gameplay runs exercise the start and serve, every fitted playfield switch, both eject holes with the mini-ball, the 3-banks, both magnets, two Multi-Ball starts and a second L-O-R-D during Multi-Ball, the turnaround in both directions up to 10X, the drain shield, the five-bank passes and Double-Trouble, all three tilts, the slam tilt in game over and the coin lockout. "
			f"The mini-field lamps 24, 32, 38, 47 and 48 switch as one group in attract mode, in play and in the lamp test; the longest difference in any run is {max(skew.values())} s. "
			"No run establishes bulb quantity, physical location or mechanical timing.")}],
		"runtime": {
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game {GAME} --rom-path <authorized-rom-root> --work-dir <working-root>/review-artifacts/{base}/<name>-state --scenario <scenario_path> --output <working-root>/review-artifacts/{base}/<name>.json",
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
			"game": GAME,
			"observations": {
				**service,
				"runs": observations,
			},
			"raw_runs": raw_runs,
			"rom_archive_sha256": ROM_SHA,
		},
		"source": {
			"attribution": "pinmame-game-defs curator",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py: all relative POSIX paths, byte sizes and SHA256 sorted case-sensitively; exclude only manifest.json and manifest.sha256; canonical sorted-key compact UTF-8 JSON plus LF; SHA256 of those manifest bytes",
			"path": f"external:pinmame-review-artifacts/{base}/manifest.json",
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
	for output, rules in OUTPUTS.items():
		if (root / output).read_bytes() != canonical_bytes(build(review_root, root, rules=rules)):
			raise RuntimeError(f"{output.as_posix()} differs from the evidence its raw runs produce")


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
		for output, rules in OUTPUTS.items():
			(ROOT / output).parent.mkdir(parents=True, exist_ok=True)
			(ROOT / output).write_bytes(canonical_bytes(build(Path(args.review_root), rules=rules)))
	else:
		check(Path(args.review_root))
	print(f"{', '.join(o.as_posix() for o in OUTPUTS)}: {'written' if args.write else 'verified'}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Eight Ball (1977) from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, derives every
observation the definition cites (the printed-number to public-address pairing of the ROM's solenoid
test, the switch test's displayed numbers, and what each switch closure fired, lit, put out and scored
in the game runs), refuses runs that do not show them, and writes
``evidence/runtime/by35/eight-ball-1977-harness.json``.

``tools/seeds/bally/eight-ball-1977-frame-readings.json`` pins two things. ``runs`` pins every display
event cited: its run, time, display index, the SHA-256 of its segment words and the digits they show.
``steps`` pins, for each step of the ``eightbll`` game runs, the outputs raised and dropped, the lamps left on
and out, and what each display last showed. A run that differs in any of them is refused, so a
re-recorded or substituted run cannot inherit a reading. ``CLAIMS`` below then states, in code, the
facts the definition's prose rests on. ``--pin-readings`` rewrites the seed from the runs; review it
before committing.

    python tools/eight_ball_runtime_summary.py --runs <review-artifacts/eight-ball-1977/runs> [--check | --pin-readings]
"""

from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402
from build_external_evidence_manifest import build_manifest  # noqa: E402

OUTPUT = ROOT / "evidence" / "runtime" / "by35" / "eight-ball-1977-harness.json"
READINGS_PATH = ROOT / "tools" / "seeds" / "bally" / "eight-ball-1977-frame-readings.json"
MACHINE_ID = "bally.eight-ball.1977"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIO_DIR = "tools/harness-scenarios/by35"
RETAINED_ROOT = "external:pinmame-review-artifacts/eight-ball-1977/runs"
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
DRIVERS = ("eightbll", "eightblb")
BOTH = ("solenoid-test", "switch-test", "gameplay", "stripes", "arrow-lanes", "tilt")
REFERENCE_ONLY = ("game-end", "four-players", "extra-ball", "super-bonus")
STEP_SCENARIOS = ("gameplay", "stripes", "arrow-lanes", "tilt", "game-end", "four-players", "extra-ball", "super-bonus")
RUNS = {
	**{f"{scenario}-{driver}": (scenario, driver, f"eight-ball-{scenario}.json") for scenario in BOTH for driver in DRIVERS},
	**{f"{scenario}-eightbll": (scenario, "eightbll", f"eight-ball-{scenario}.json") for scenario in REFERENCE_ONLY},
}
ROM_ARCHIVES = {
	"eightbll": "740047c1c30b9f65a69b60137a1841372c3677e9332f05033bc2bf7bf42810ac",
	"eightblb": "9f9bd645b8bb34d22326eb12dc6919df7b671d2947ca07b961e469cd91068bb6",
}
# Printed solenoid test number -> public address the ROM fires while it displays that number.
EXPECTED_PAIRS = {1: 7, 2: 6, 3: 8, 4: 2, 5: 3, 6: 4, 7: 5, 8: 9, 9: 10, 10: 11, 11: 12, 12: 14, 13: 18, 14: 19}
# The six option-switch banks PinMAME saves at the end of each run's NVRAM: by35.h's defaults, S20 and S21 (bank 2 bits 3 and 4) on.
DEFAULT_DIPS = bytes([0x00, 0x00, 0x18, 0x00, 0x00, 0x00])
# Matrix positions the switch test reads and shows (five strobes); 41-48 show nothing.
SWITCH_TEST_RANGE = range(1, 41)
# Momentary and continuous outputs no load is fitted to.
UNUSED_OUTPUTS = (1, 13, 15, 16, 17, 20)
ALL_LAMPS = tuple(n for n in range(1, 64) if n % 16)

# What each named step shows, as the definition's prose states it: outputs raised, outputs dropped, lamps left on that were not, lamps put out, and points scored by the player named.
# A key left out is not claimed. Everything else a step did is pinned in the seed.
CLAIMS: dict[str, dict[str, dict]] = {
	"gameplay": {
		"credit button (public 6)": {"on": [5, 7, 19]},
		"public 1 ten-point rebound": {"on": [2], "points": 10},
		"public 37 left slingshot": {"on": [2, 12], "points": 10},
		"public 36 right slingshot": {"on": [2, 14], "points": 10},
		"public 40 left thumper bumper": {"on": [3, 9], "points": 100},
		"public 39 right thumper bumper": {"on": [3, 10], "points": 100},
		"public 38 bottom thumper bumper": {"on": [3, 11], "points": 100},
		"public 17 spinner unlit": {"on": [2], "points": 10},
		"public 3 bank shot button at 300": {"on": [3], "lit": [21], "out": [5], "points": 300},
		"public 32 top lane 1/9": {"lit": [7], "out": [1], "points": 500},
		"public 31 top lane 2/10": {"lit": [23], "out": [17], "points": 500},
		"public 30 top lane 3/11": {"lit": [39], "out": [33], "points": 500},
		"public 29 top lane 4/12": {"lit": [55, 58], "out": [49], "points": 500},
		"public 28 target 5/13": {"lit": [8], "out": [2], "points": 500},
		"public 27 target 6/14": {"lit": [24], "out": [18], "points": 500},
		"public 26 right return lane 7/15": {"lit": [40, 50], "out": [34], "points": 500},
		"public 2 top left target": {"on": [3], "lit": [], "out": [], "points": 500},
		"public 25 8-ball target": {"lit": [38, 43, 56], "out": [50], "points": 500},
		"public 17 spinner lit": {"on": [4], "lit": [52], "out": [58], "points": 1000},
		"public 34 left lane: ball enters": {"on": [4, 8], "out": [43], "points": 5000},
		"public 17 spinner after the left lane": {"on": [2], "lit": [58], "out": [52], "points": 10},
		"public 3 bank shot button, press 2": {"lit": [37, 60], "out": [21], "points": 600},
		"public 3 bank shot button, press 3": {"lit": [44, 53], "out": [37, 60], "points": 900},
		"public 3 bank shot button, press 4": {"lit": [6, 28], "out": [44, 53], "points": 1200},
		"public 3 bank shot button, press 5": {"lit": [22], "out": [6], "points": 16500},
		"public 3 bank shot button, press 6": {"lit": [], "out": [], "points": 5000},
		"public 3 bank shot button, press 7": {"lit": [], "out": [], "points": 5000},
		"public 25 8-ball target again": {"lit": [43], "points": 500},
		"public 33 right outlane": {"on": [4], "out": [38], "points": 16000},
		"public 84 left flipper button held": {"on": [47, 48]},
		"public 82 right flipper button held": {"on": [45, 46]},
		"public 83 upper left generic position held": {"on": [], "off": []},
		"public 81 upper right generic position held": {"on": [], "off": []},
		"public 8 ball drains to the outhole": {
			"on": [4, 7, 18], "lit": [1, 2, 5, 12, 17, 18, 33, 34, 49], "out": [7, 8, 22, 23, 24, 28, 39, 40, 43, 55, 56, 58], "points": 120000, "ball": 2,
		},
	},
	"stripes": {
		"credit button (public 6), player 2": {"lit": [30], "out": [14]},
		"public 32 top lane 1/9, player 1": {"lit": [7], "out": [1]},
		"public 8 player 1 ball drains": {"on": [4, 7, 18], "lit": [3, 4, 19, 20, 31, 35, 36, 51], "points": 3000, "ball": 1},
		"public 32 top lane 1/9": {"lit": [9], "out": [3], "points": 500, "player": 2},
		"public 31 top lane 2/10": {"lit": [25], "out": [19], "points": 500, "player": 2},
		"public 30 top lane 3/11": {"lit": [41], "out": [35], "points": 500, "player": 2},
		"public 29 top lane 4/12": {"lit": [57, 58], "out": [51], "points": 500, "player": 2},
		"public 28 target 5/13": {"lit": [10], "out": [4], "points": 500, "player": 2},
		"public 27 target 6/14": {"lit": [26], "out": [20], "points": 500, "player": 2},
		"public 26 right return lane 7/15": {"lit": [42, 50], "out": [36], "points": 500, "player": 2},
		"public 25 8-ball target": {"lit": [38, 43, 56], "out": [50], "points": 500, "player": 2},
		"public 8 player 2 ball drains": {"lit": [2, 7, 15, 17, 18, 33, 34, 49], "points": 24000, "player": 2, "ball": 2},
	},
	"arrow-lanes": {
		"public 34 left lane unlit: ball enters": {"on": [4], "points": 1000},
		"public 25 8-ball target unlit": {"lit": [43], "points": 500},
		"public 29 top lane 4/12": {"lit": [55, 58], "out": [49], "points": 500},
		"public 30 centre lane with the right arrow lit": {"lit": [21], "out": [5], "points": 800},
		"public 1 ten-point rebound": {"lit": [52], "out": [58], "points": 10},
		"public 31 centre lane with the left arrow lit": {"lit": [37, 60], "out": [21], "points": 1100},
		"public 32 top lane made already": {"lit": [], "out": [], "points": 500},
		"public 33 right outlane unlit": {"on": [4], "points": 1000},
		"public 34 left lane lit: ball enters": {"on": [4, 8], "out": [43], "points": 5000},
		"public 8 ball drains to the outhole": {"on": [4, 7, 18], "lit": [5, 7, 23, 39, 55, 58], "out": [37, 52, 60], "points": 24000, "ball": 2},
	},
	"tilt": {
		"public 82 right flipper button held": {"on": [45, 46]},
		"public 7 tilt": {"on": [], "off": [19, 45, 46], "lit": [61]},
		"public 84 left flipper button held after tilt": {"on": [], "off": []},
		"public 1 ten-point rebound after tilt": {"on": [], "points": 0},
		"public 8 tilted ball drains to the outhole": {"on": [7, 18, 19], "out": [61], "points": 0, "ball": 2},
		"public 7 tilt held closed": {"off": [19], "lit": [61]},
		"public 8 ball drains with the tilt held closed": {"on": [18, 19], "ball": 3},
		"public 1 ten-point rebound with the tilt still held": {"on": [], "points": 0},
		"public 7 tilt released": {"on": [7, 18, 19], "out": [61], "ball": 3},
		"public 1 ten-point rebound after the tilt is released": {"on": [2], "points": 10},
		"public 16 slam": {"on": [17, 18, 19, 20]},
	},
	"game-end": {
		"public 8 ball 1 drains": {"on": [7, 18], "points": 0, "ball": 2},
		"public 8 ball 2 drains": {"on": [7, 18], "points": 0, "ball": 3},
		"public 8 ball 3 drains and the game ends": {"on": [2, 3, 4, 5, 18], "off": [19]},
	},
	"four-players": {
		"credit button (public 6), player 1": {"credits": 3},
		"credit button (public 6), player 2": {"lit": [30], "out": [14], "credits": 2},
		"credit button (public 6), player 3": {"lit": [46], "out": [30], "credits": 1},
		"credit button (public 6), player 4": {"lit": [62], "out": [46, 59], "credits": 0},
		"public 8 player 1 ball drains": {"lit": [3, 4, 19, 20, 31, 35, 36, 51], "out": [1, 2, 15, 17, 18, 33, 34, 49], "ball": 1},
		"public 8 player 2 ball drains": {"lit": [1, 2, 17, 18, 33, 34, 47, 49], "out": [3, 4, 19, 20, 31, 35, 36, 51], "ball": 1},
		"public 8 player 3 ball drains": {"lit": [3, 4, 19, 20, 35, 36, 51, 63], "out": [1, 2, 17, 18, 33, 34, 47, 49], "ball": 1},
		"public 8 player 4 ball drains": {"lit": [1, 2, 15, 17, 18, 33, 34, 49], "out": [3, 4, 19, 20, 35, 36, 51, 63], "ball": 2},
	},
	"extra-ball": {
		"self-test button press 5": {"ball": 1, "score": 0},
		"credit button held: raise score level 1": {"ball": 1, "score": 8000},
		"public 17 spinner lit, spin 3": {"lit": [52], "score": 7800},
		"public 17 spinner lit, spin 4": {"lit": [11, 54, 58], "score": 8800},
		"public 8 ball drains with the extra ball lit": {"on": [4, 7, 18], "out": [11, 21, 43, 54], "points": 18000, "ball": 1},
	},
	"super-bonus": {
		"public 25 8-ball target": {"lit": [38, 43, 56], "out": [50], "points": 500},
		"public 8 ball 1 drains with the rack complete": {"on": [4, 7, 18], "lit": [12], "out": [7, 8, 23, 24, 38, 39, 40, 43, 55, 56], "points": 24000, "ball": 2},
		"public 32 top lane 1/9, ball 2": {"lit": [7], "out": [1], "points": 500},
		"public 8 ball 2 drains with SUPER BONUS lit": {"on": [4, 7, 18], "points": 27000, "ball": 3},
		"public 3 bank shot button, ball 3, press 2": {"lit": [37, 60], "out": [21], "points": 600},
	},
}


def decode(segments: list[int]) -> str:
	return "".join(SEGMENTS.get(value & 0x7F, "?") for value in segments)


def segments_sha256(segments: list[int]) -> str:
	return hashlib.sha256(json.dumps(segments, separators=(",", ":")).encode("ascii")).hexdigest()


def load_run(runs: Path, name: str) -> dict:
	directory, driver, _ = RUNS[name]
	return json.loads((runs / directory / driver / "run.json").read_text(encoding="utf-8"))


def display_events(run: dict, index: int = 0) -> list[dict]:
	return [e for e in run["events"] if e["event"] == "display" and e["index"] == index and "segments" in e]


def reading_of(event: dict) -> dict:
	return {"time_s": event["time_s"], "index": event["index"], "segments_sha256": segments_sha256(event["segments"]), "reading": decode(event["segments"]).strip()}


def verify_cited(pins: dict, name: str, label: str, event: dict) -> str:
	"""The pinned reading of one cited display event; refuses an event that is not the pinned one."""
	pinned = (pins.get(name) or {}).get(label)
	if pinned is None:
		raise SystemExit(f"{name}: no pinned reading for {label!r}")
	if reading_of(event) != pinned:
		raise SystemExit(f"{name}: the display event cited as {label!r} differs from its pinned reading {pinned}")
	return pinned["reading"]


def solenoid_test_events(run: dict) -> list[tuple[dict, dict]]:
	"""(solenoid on-event, the player-1 display event in effect 0.25 s later) for the first full cycle."""
	shown = display_events(run)
	times = [e["time_s"] for e in shown]
	pairs: list[tuple[dict, dict]] = []
	started = False
	for event in run["events"]:
		if event["event"] != "solenoid" or event["state"] != 1:
			continue
		position = bisect.bisect_right(times, event["time_s"] + 0.25) - 1
		if position < 0:
			continue
		text = decode(shown[position]["segments"]).strip()
		if not started:
			started = text == "01"
		if started and text.isdigit():
			if pairs and int(text) <= int(decode(pairs[-1][1]["segments"]).strip()):
				break
			pairs.append((event, shown[position]))
	return pairs


def solenoid_test_pairs(pins: dict, name: str, run: dict) -> list[tuple[int, int]]:
	return [(int(verify_cited(pins, name, f"solenoid test {int(decode(shown['segments']).strip()):02d}", shown)), pulse["number"]) for pulse, shown in solenoid_test_events(run)]


def raised_solenoids(run: dict, before: float) -> list[int]:
	"""The outputs that the raw edges leave raised just before a time."""
	last = {e["number"]: e["state"] for e in run["events"] if e["event"] == "solenoid" and e["time_s"] < before}
	return sorted(number for number, state in last.items() if state)


def verify_solenoid_snapshots(run: dict) -> None:
	"""Every snapshot names exactly the outputs that the raw edges leave raised at its time."""
	for snapshot in run["snapshots"]:
		if sorted(snapshot["active_solenoids"]) != raised_solenoids(run, snapshot["time_s"]):
			raise SystemExit(f"the snapshot {snapshot['label']!r} shows outputs {snapshot['active_solenoids']} raised, the edges {raised_solenoids(run, snapshot['time_s'])}")


def verify_repeating_cycle(run: dict, pairs: list[tuple[int, int]], minimum: int = 2) -> int:
	"""After the test starts, every pulse follows the paired order, for at least `minimum` full cycles, and each output drops before the next rises."""
	start = next(e["time_s"] for e in display_events(run) if decode(e["segments"]).strip() == "01")
	edges = [(e["number"], e["state"]) for e in run["events"] if e["event"] == "solenoid" and e["time_s"] >= start - 0.25]
	sequence = [number for number, state in edges if state == 1]
	raised = raised_solenoids(run, start - 0.25)
	if raised:
		raise SystemExit(f"outputs {raised} are still raised when the solenoid test begins")
	if edges[: 2 * len(sequence)] != [edge for number in sequence for edge in ((number, 1), (number, 0))][: len(edges)] or len(edges) < 2 * len(sequence) - 1:
		raise SystemExit("the solenoid test does not drop each output before it raises the next")
	cycle = [public for _, public in pairs]
	expected = (cycle * (len(sequence) // len(cycle) + 1))[: len(sequence)]
	if sequence != expected or len(sequence) < minimum * len(cycle):
		raise SystemExit("the solenoid test does not repeat its first cycle")
	verify_solenoid_snapshots(run)
	return len(sequence) // len(cycle)


def addresses(run: dict, kind: str) -> list[int]:
	return sorted({e["number"] for e in run["events"] if e["event"] == kind})


def switch_windows(run: dict) -> list[tuple[int, float, float]]:
	switches = [e for e in run["events"] if e["event"] == "switch" and e["number"] > 0]
	windows = []
	for index, event in enumerate(switches):
		if event["state"] != 1:
			continue
		release = next(x["time_s"] for x in switches[index + 1:] if x["number"] == event["number"] and x["state"] == 0)
		windows.append((event["number"], event["time_s"], release))
	return windows


def switch_test_events(run: dict) -> dict[int, dict]:
	"""Public N -> the first player-1 display event showing N while N is closed in the switch test.

	The display flashes, so every display event between the closure and 0.05 s after its release is read.
	"""
	shown = display_events(run)
	found: dict[int, dict] = {}
	for number, closed, release in switch_windows(run):
		window = [e for e in shown if closed <= e["time_s"] <= release + 0.05]
		match = next((e for e in window if decode(e["segments"]).strip() == f"{number:02d}"), None)
		if number in SWITCH_TEST_RANGE:
			if match is None:
				raise SystemExit(f"the switch test did not show {number:02d} for public {number}")
			found[number] = match
		elif any(decode(e["segments"]).strip() for e in window):
			raise SystemExit(f"the switch test showed something for public {number}")
	if sorted(found) != list(SWITCH_TEST_RANGE) or sorted(n for n, _, _ in switch_windows(run)) != list(range(1, 49)):
		raise SystemExit(f"the switch test covered {sorted(found)}")
	return found


def labelled(run: dict, label: str) -> dict:
	matches = [s for s in run["steps"] if s.get("label") == label]
	if len(matches) != 1:
		raise SystemExit(f"expected one step labelled {label!r}, found {len(matches)}")
	return matches[0]


def step_windows(run: dict) -> list[tuple[dict, int, int]]:
	"""Each step with the slice of the event stream it owns: from its first tagged event (or, for a step with none, such as a wait, from where the previous step's slice ends) to the next step's start."""
	first: dict[int, int] = {}
	for index, event in enumerate(run["events"]):
		if "step" in event and event["step"] not in first:
			first[event["step"]] = index
	steps = sorted(run["steps"], key=lambda s: s["step"])
	bounds: list[int] = []
	for step in steps:
		bounds.append(first.get(step["step"], bounds[-1] if bounds else 0))
	if bounds != sorted(bounds):
		raise SystemExit("the steps' events are out of order")
	return [(step, bounds[i], bounds[i + 1] if i + 1 < len(bounds) else len(run["events"])) for i, step in enumerate(steps)]


def verify_step_outputs(name: str, run: dict) -> None:
	"""Every step's lamp and solenoid transitions are exactly the raw events in the slice of the stream it owns."""
	for step, begin, end in step_windows(run):
		for kind, recorded in (("lamp", "lamps"), ("solenoid", "solenoids")):
			raw: dict[int, list[int]] = {}
			for event in run["events"][begin:end]:
				if event["event"] == kind:
					raw.setdefault(event["number"], []).append(event["state"])
			if raw != transitions_of(step, recorded):
				raise SystemExit(f"{name}: step {step['step']}'s {kind} transitions disagree with its raw {kind} events")


def scenario_of(name: str) -> dict:
	return json.loads((ROOT / SCENARIO_DIR / RUNS[name][2]).read_text(encoding="utf-8"))


def expected_stimuli(name: str, run: dict) -> list[tuple]:
	"""(step, public number, state) of every switch change the committed scenario makes, after its initial closures.

	The step records are checked against the scenario on the way, so neither they nor the raw events can name another switch.
	"""
	actions = scenario_of(name)["actions"]
	steps = sorted(run["steps"], key=lambda s: s["step"])
	if len(steps) != len(actions):
		raise SystemExit(f"{name}: {len(steps)} steps for a scenario of {len(actions)} actions")
	expected: list[tuple] = []
	for number, (step, action) in enumerate(zip(steps, actions), start=1):
		if step["step"] != number or any(step.get(key) != value for key, value in action.items()):
			raise SystemExit(f"{name}: step {number} is not the scenario's action {action.get('label')!r}")
		if action["type"] == "pulse":
			active = action.get("active_state", 1)
			expected += [(number, action["switch"], active), (number, action["switch"], step["rest_state"])]
			if step["rest_state"] == active:
				raise SystemExit(f"{name}: step {number} pulses a switch to the state it rests in")
		elif action["type"] == "set_switch":
			expected.append((number, action["switch"], action["state"]))
		elif action["type"] != "wait":
			raise SystemExit(f"{name}: step {number} has type {action['type']!r}, which this tool does not check")
	return expected


def verify_stimuli(name: str, run: dict) -> None:
	"""The raw switch events are exactly the scenario's initial closures and then its own switch changes, in order and in their steps, and the stream's times never run back."""
	times = [e["time_s"] for e in run["events"]]
	if times != sorted(times):
		raise SystemExit(f"{name}: the raw events are not in the order of their times")
	raw = [e for e in run["events"] if e["event"] == "switch"]
	booted = run["snapshots"][0]
	at_boot = {row["number"]: row["state"] for row in booted["watched_switches"]}
	late = [e["number"] for e in raw if e.get("initial") and (e["time_s"] >= booted["time_s"] or at_boot.get(e["number"]) != e["state"])]
	early = [e["number"] for e in raw if not e.get("initial") and e["time_s"] <= booted["time_s"]]
	if booted["label"] != "booted" or late or early:
		raise SystemExit(f"{name}: the initial switches {late} were not set before the machine had booted, or the scenario's switches {early} were")
	initial = [(e["number"], e["state"]) for e in raw if e.get("initial")]
	committed = [(item["switch"], item["state"]) for item in scenario_of(name).get("initial_switches", [])]
	if initial != committed or [(item["switch"], item["state"]) for item in run["initial_switches"]] != committed:
		raise SystemExit(f"{name}: the initial switches disagree with the scenario's")
	if [(e.get("step"), e["number"], e["state"]) for e in raw if not e.get("initial")] != expected_stimuli(name, run):
		raise SystemExit(f"{name}: the raw switch events disagree with the scenario's actions")


def transitions_of(step: dict, kind: str) -> dict[int, list[int]]:
	return {item["number"]: item["states"] for item in step["transitions"][kind]}


def switch_test_silent(name: str, run: dict) -> None:
	"""No output fires while the switch test reads the matrix."""
	windows = switch_windows(run)
	begin, end = windows[0][1], windows[-1][2] + 0.6
	fired = [e for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and begin <= e["time_s"] <= end]
	if fired:
		raise SystemExit(f"{name}: the switch test fired {sorted({e['number'] for e in fired})}")


def verify_switch_test(pins: dict, name: str, run: dict) -> None:
	for number, event in switch_test_events(run).items():
		if verify_cited(pins, name, f"switch test {number:02d}", event) != f"{number:02d}":
			raise SystemExit(f"{name}: switch test reading for {number} is not {number:02d}")
	switch_test_silent(name, run)


def step_table(run: dict) -> list[dict]:
	"""Every step's outputs, lamps and the last frame each display showed when it ended.

	A step whose label repeats would be ambiguous, so the scenarios keep labels unique.
	"""
	rows = []
	current: dict[int, dict] = {}
	for step, begin, end in step_windows(run):
		for event in run["events"][begin:end]:
			if event["event"] == "display" and "segments" in event:
				current[event["index"]] = event
		solenoids, lamps = step["transitions"]["solenoids"], step["transitions"]["lamps"]
		rows.append({
			"label": step["label"],
			"solenoids_on": sorted(t["number"] for t in solenoids if 1 in t["states"]),
			"solenoids_off": sorted(t["number"] for t in solenoids if 1 not in t["states"]),
			"lamps_on": sorted(t["number"] for t in lamps if t["states"][-1] == 1),
			"lamps_off": sorted(t["number"] for t in lamps if t["states"][-1] == 0),
			"displays": {str(index): reading_of(event) for index, event in sorted(current.items())},
		})
	if len({row["label"] for row in rows}) != len(rows):
		raise SystemExit("a step label repeats")
	return rows


def number_shown(row: dict, index: int) -> int | None:
	reading = row["displays"].get(str(index), {}).get("reading", "")
	return int(reading) if reading.isdigit() else None


def verify_claims(scenario: str, rows: list[dict]) -> None:
	"""Every fact ``CLAIMS`` states about a scenario's steps holds in its step table."""
	position = {row["label"]: i for i, row in enumerate(rows)}
	for label, claim in CLAIMS[scenario].items():
		if label not in position:
			raise SystemExit(f"{scenario}: no step labelled {label!r}")
		row, before = rows[position[label]], rows[position[label] - 1]
		player = claim.get("player", 1) - 1
		score, previous = number_shown(row, player), number_shown(before, player)
		seen = {
			"on": row["solenoids_on"], "off": row["solenoids_off"], "lit": row["lamps_on"], "out": row["lamps_off"], "player": claim.get("player"),
			"points": None if score is None or previous is None else score - previous, "score": score, "ball": number_shown(row, 5), "credits": number_shown(row, 4),
		}
		for key, want in claim.items():
			# A drain's lamp list also carries the arrow or attract lamps that happened to change; a claim names the ones it relies on.
			ok = set(want) <= set(seen[key]) and (bool(want) or not seen[key]) if key in ("lit", "out") else seen[key] == want
			if not ok:
				raise SystemExit(f"{scenario}, {label}: {key} is {seen[key]}, expected {want}")


def verify_game_end(run: dict, rows: list[dict]) -> str:
	"""The last drain ends the game: 13 out, 27 and 45 on, and the match number on the ball display."""
	last = rows[-1]
	if not {27, 45} <= set(last["lamps_on"]) or 13 not in last["lamps_off"]:
		raise SystemExit("the game end did not light MATCH and GAME OVER and put BALL IN PLAY out")
	return last["displays"]["5"]["reading"]


def verify_doubled_super_bonus(run: dict, rows: list[dict]) -> None:
	"""The last drain counts (24,000 + 3,000) x 2, relighting the whole rack for the 24,000.

	The harness samples the display while the ROM writes it, so frames of a running count can mix two
	numbers: the total is the score that stands when BALL IN PLAY (13) goes out at the end of the game, not the largest frame.
	"""
	before, label = number_shown(rows[-2], 0), rows[-1]["label"]
	begin, end = next((b, e) for step, b, e in step_windows(run) if step["label"] == label)
	events = run["events"][begin:end]
	over = next(e["time_s"] for e in events if e["event"] == "lamp" and e["number"] == 13 and e["state"] == 0)
	total = [e for e in events if e["event"] == "display" and e["index"] == 0 and "segments" in e and e["time_s"] < over][-1]
	if decode(total["segments"]).strip() != str(before + 54000):
		raise SystemExit(f"the doubled super bonus drain left {decode(total['segments'])} from {before}")
	relit = {e["number"] for e in events if e["event"] == "lamp" and e["state"] == 1 and e["time_s"] < over}
	if relit != {7, 23, 39, 55, 8, 24, 40, 56}:
		raise SystemExit(f"the super bonus count relit {sorted(relit)}")


def verify_bookkeeping(rows: list[dict]) -> None:
	"""Presses 5 to 15 step the ball display through entries 01 to 11."""
	shown = {row["label"]: number_shown(row, 5) for row in rows}
	if [shown[f"self-test button press {press}"] for press in range(5, 16)] != list(range(1, 12)):
		raise SystemExit("the self-test button did not step through entries 01 to 11")


# The one difference between the two drivers' games: (scenario, step) -> {lamp: (its states on eightbll, on eightblb)}.
PLAY_BEGINS = "public 8 ball leaves the outhole"
BRIEF_DIFFERENCES = {("stripes", "public 8 player 1 ball drains"): {52: ([1, 0], None)}}


def brief_flash_ms(run: dict, label: str, lamp: int) -> int:
	"""How long a lamp that a step lights once and puts out again stays lit, from the raw events, to the nearest millisecond."""
	begin, end = next((b, e) for step, b, e in step_windows(run) if step["label"] == label)
	edges = [(e["state"], e["time_s"]) for e in run["events"][begin:end] if e["event"] == "lamp" and e["number"] == lamp]
	if [state for state, _ in edges] != [1, 0]:
		raise SystemExit(f"{label}: lamp {lamp} did not flash once")
	return round((edges[1][1] - edges[0][1]) * 1000)


def raised_before(run: dict, label: str, kind: str) -> list[int]:
	"""The lamps or outputs that stand raised when a step begins."""
	begin = next(b for step, b, _ in step_windows(run) if step["label"] == label)
	last = {event["number"]: event["state"] for event in run["events"][:begin] if event["event"] == kind}
	return sorted(number for number, state in last.items() if state)


def verify_same_play(scenario: str, first: dict, second: dict) -> None:
	"""From the step in which the ball first leaves the outhole, the free play driver starts from the same lamps and outputs, changes them in the same way and shows the same numbers at every step, apart from ``BRIEF_DIFFERENCES``.

	The coin and credit steps before it are not compared: there some lamps flash on one driver and not on the other before both settle.
	"""
	reference, variant = step_table(first), step_table(second)
	steps, variant_steps = (sorted(run["steps"], key=lambda s: s["step"]) for run in (first, second))
	start = next(i for i, row in enumerate(reference) if row["label"].startswith("public "))
	if [row["label"] for row in reference] != [row["label"] for row in variant]:
		raise SystemExit(f"{scenario}: the two drivers ran different steps")
	opening = reference[start]["label"]
	if opening != PLAY_BEGINS:
		raise SystemExit(f"{scenario}: play begins with {opening!r}")
	for kind in ("lamp", "solenoid"):
		if raised_before(first, opening, kind) != raised_before(second, opening, kind):
			raise SystemExit(f"{scenario}: the two drivers enter play with different {kind} states")
	for a, b, step, other in zip(reference[start:], variant[start:], steps[start:], variant_steps[start:]):
		label = a["label"]
		if transitions_of(step, "solenoids") != transitions_of(other, "solenoids"):
			raise SystemExit(f"{scenario}, {label}: eightblb drives other outputs than eightbll")
		ours, theirs = transitions_of(step, "lamps"), transitions_of(other, "lamps")
		different = {n: (ours.get(n), theirs.get(n)) for n in sorted(ours.keys() | theirs.keys()) if ours.get(n) != theirs.get(n)}
		if different != BRIEF_DIFFERENCES.get((scenario, label), {}):
			raise SystemExit(f"{scenario}, {label}: eightblb changes other lamps than eightbll: {different}")
		if {i: d["reading"] for i, d in a["displays"].items()} != {i: d["reading"] for i, d in b["displays"].items()}:
			raise SystemExit(f"{scenario}, {label}: eightblb shows other numbers than eightbll")


def verify_dips(runs: Path, name: str) -> None:
	"""The option switches a run saved with its NVRAM: PinMAME writes the six banks last."""
	directory, driver, _ = RUNS[name]
	saved = (runs / directory / driver / "state" / "nvram" / f"{driver}.nv").read_bytes()[-6:]
	if saved != DEFAULT_DIPS:
		raise SystemExit(f"{name}: saved option switches {saved.hex(' ')}, not the defaults {DEFAULT_DIPS.hex(' ')}")


def verify_lamp_test(run: dict) -> None:
	"""The first self-test press lights every one of the sixty lamp outputs."""
	first = labelled(run, "self-test button press 1")["step"]
	second = labelled(run, "self-test button press 2")["step"]
	times = [e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == -7 and e["state"] == 1 and e.get("step") in (first, second)]
	lit = {e["number"] for e in run["events"] if e["event"] == "lamp" and e["state"] == 1 and times[0] <= e["time_s"] <= times[1]}
	if lit != set(ALL_LAMPS):
		raise SystemExit(f"the lamp test left {sorted(set(ALL_LAMPS) - lit)} dark")


def boot_outputs(run: dict) -> tuple[list[int], list[int]]:
	"""(outputs of the power-on pulse, outputs the start-up tune fires in order) of a run that waits before its first press."""
	raised = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] < 20.0]
	return sorted({n for t, n in raised if t < 6.5}), [n for t, n in raised if t >= 6.5]


def step_observations(run: dict, name: str) -> list[dict]:
	snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
	items = []
	for step in run["steps"]:
		if step["type"] not in ("pulse", "set_switch"):
			continue
		snapshot = snapshots[step["label"]]
		transitioned = sorted({item["number"] for item in step["transitions"]["solenoids"]})
		items.append({
			"label": f"{name}: {step['label']}",
			"input_kind": "switch",
			"input_address": step["switch"],
			"observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [step["switch"]],
			"active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
			"transitioned_solenoid_addresses": transitioned,
			"result": "observed" if transitioned else "no_matching_transition",
		})
	return items


def raw_run_entry(runs: Path, name: str) -> dict:
	directory, driver, scenario = RUNS[name]
	path = runs / directory / driver / "run.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	entry: dict = {
		"name": name,
		"sha256": file_sha256(path),
		"self_test_pulses": len([step for step in run["steps"] if step.get("switch") == -7]),
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory (state/ beside run.json) and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOT}/{directory}/{driver}/run.json",
		"scenario_path": f"{SCENARIO_DIR}/{scenario}",
		"scenario_sha256": file_sha256(ROOT / SCENARIO_DIR / scenario),
		"action_count": run["scenario"]["action_count"],
	}
	if run["watch_switches"]:
		entry["watch_switches"] = sorted(run["watch_switches"])
	if run["initial_switches"]:
		entry["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
	return entry


def canonical_json(manifest: dict) -> bytes:
	return json.dumps(manifest, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def check_clean(loaded: dict[str, dict]) -> None:
	for name, run in loaded.items():
		_, driver, scenario = RUNS[name]
		if run["failure"] is not None or run["library_sha256"] != LIBRARY_SHA256 or run["game"] != driver or run["handle_mechanics"] != 0:
			raise SystemExit(f"run {name} is not a clean pinned-library run")
		if run["scenario"]["sha256"] != file_sha256(ROOT / SCENARIO_DIR / scenario):
			raise SystemExit(f"run {name} used another scenario than {scenario}")


def pin_readings(runs: Path) -> dict:
	"""The display events and step outcomes this tool cites, read from the runs (for review before committing)."""
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	pins: dict[str, dict] = {}
	for driver in DRIVERS:
		name = f"solenoid-test-{driver}"
		pins[name] = {f"solenoid test {int(decode(shown['segments']).strip()):02d}": reading_of(shown) for _, shown in solenoid_test_events(loaded[name])}
		name = f"switch-test-{driver}"
		pins[name] = {f"switch test {number:02d}": reading_of(event) for number, event in switch_test_events(loaded[name]).items()}
	return {
		"format": "pinmame-segment-readings",
		"machine_id": MACHINE_ID,
		"note": (
			"Every display event the compact runtime evidence cites, pinned by run, event time, display index (0-3 the players, 4 credits, 5 match and ball in play), the SHA-256 of the event's seven-segment words "
			"(compact JSON of the list, as the harness recorded it) and the digits they show (segment words decoded with the standard 0-9 seven-segment patterns, blanks stripped, '?' for a word that is no digit). "
			"runs holds the self-test readings; steps holds, for each step of the eightbll game runs, the outputs raised (solenoids_on) and dropped (solenoids_off), the lamps left on and out, and the last event of each display when the step ended. "
			"tools/eight_ball_runtime_summary.py refuses a run that differs in any of them."
		),
		"runs": pins,
		"steps": {f"{scenario}-eightbll": step_table(loaded[f"{scenario}-eightbll"]) for scenario in STEP_SCENARIOS},
	}


def build(runs: Path) -> dict:
	seed = json.loads(READINGS_PATH.read_text(encoding="utf-8"))
	pins = seed["runs"]
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	for name, run in loaded.items():
		verify_stimuli(name, run)
	reference = loaded["solenoid-test-eightbll"]
	pairs = solenoid_test_pairs(pins, "solenoid-test-eightbll", reference)
	if dict(pairs) != EXPECTED_PAIRS or [n for n, _ in pairs] != list(range(1, 15)):
		raise SystemExit(f"the solenoid test pairing differs: {pairs}")
	cycles = verify_repeating_cycle(reference, pairs)
	lamps, solenoids = addresses(reference, "lamp"), addresses(reference, "solenoid")
	variant = loaded["solenoid-test-eightblb"]
	if solenoid_test_pairs(pins, "solenoid-test-eightblb", variant) != pairs or addresses(variant, "lamp") != lamps or addresses(variant, "solenoid") != solenoids:
		raise SystemExit("eightblb differs from eightbll in its solenoid test or published addresses")
	verify_repeating_cycle(variant, pairs)
	for run in (reference, variant):
		verify_lamp_test(run)
		pulse, tune = boot_outputs(run)
		if pulse != [17, 18, 19, 20] or set(tune) != {2, 3, 4, 5, 18, 19}:
			raise SystemExit(f"the start-up drove {pulse} and then {tune}")
	if any(len(e["segments"]) != 6 for name in ("solenoid-test-eightbll", "solenoid-test-eightblb") for e in display_events(loaded[name])):
		raise SystemExit("the player displays are not six digits")
	for driver in DRIVERS:
		verify_switch_test(pins, f"switch-test-{driver}", loaded[f"switch-test-{driver}"])
	tables = {}
	for scenario in STEP_SCENARIOS:
		name = f"{scenario}-eightbll"
		verify_step_outputs(name, loaded[name])
		tables[scenario] = step_table(loaded[name])
		if tables[scenario] != seed["steps"][name]:
			different = [a["label"] for a, b in zip(tables[scenario], seed["steps"][name]) if a != b]
			raise SystemExit(f"{name}: steps differ from the pinned ones: {different[:3]}")
		verify_claims(scenario, tables[scenario])
		if f"{scenario}-eightblb" in loaded:
			verify_step_outputs(f"{scenario}-eightblb", loaded[f"{scenario}-eightblb"])
			verify_same_play(scenario, loaded[name], loaded[f"{scenario}-eightblb"])
	for name in RUNS:
		verify_dips(runs, name)
	match = verify_game_end(loaded["game-end-eightbll"], tables["game-end"])
	verify_bookkeeping(tables["extra-ball"])
	verify_doubled_super_bonus(loaded["super-bonus-eightbll"], tables["super-bonus"])
	# Only the power-on pulse, which the slam repeats, ever drives an output without a load.
	for name, run in loaded.items():
		raised = [e for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["number"] in UNUSED_OUTPUTS]
		slam = next((e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == 16 and e["state"] == 1), None) if name.startswith("tilt") else None
		restart = next((s for s in run["steps"] if s.get("label") == "power-up test after the last entry"), None)
		allowed = [(0.0, 6.5)] + ([(slam, slam + 60.0)] if slam else [])
		if restart:
			begin = next(e["time_s"] for e in reversed(run["events"]) if e["event"] == "switch" and e["number"] == -7 and e["state"] == 1)
			allowed.append((begin, begin + 60.0))
		if any(e["number"] not in (17, 20) or not any(a <= e["time_s"] <= b for a, b in allowed) for e in raised):
			raise SystemExit(f"{name}: an output without a load was driven outside a power-up pulse")
	observed: list[dict] = []
	for name in ("gameplay-eightbll", "arrow-lanes-eightbll", "tilt-eightbll"):
		observed.extend(step_observations(loaded[name], name.rsplit("-", 1)[0]))
	flash = brief_flash_ms(loaded["stripes-eightbll"], "public 8 player 1 ball drains", 52)
	same = (
		"From the ball leaving the outhole on, with the same lamps lit and outputs raised, the same stimuli drove the same outputs, changed the same lamps and left the same numbers on the displays at every step as on eightbll. "
		"The coin and credit presses before that are not compared: some lamps flash there on one set and not on the other."
	)
	per_run = {
		"solenoid-test-eightbll": {
			"ordered_solenoid_on_sequence": [public for _, public in pairs],
			"note": "Self-test pressed three times: the first press starts the lamp test, which lights all sixty lamp outputs, the second the display test and the third the solenoid test, which fires one output at a time while showing its number on every player display. "
			"Paired with the number on player 1's display 0.25 s after each pulse, in test order 1 to 14: " + ", ".join(f"{number}->{public}" for number, public in pairs) + f". Every later pulse of the run follows the same order ({cycles} full cycles). "
			"Before the test the power-on reset pulsed outputs 17, 18, 19 and 20 together, and the ROM then raised the coin lockout (18), pulsed the flipper relay (19) and played its power-up tune on the four chimes (2, 3, 4 and 5).",
		},
		"solenoid-test-eightblb": {"note": "Same pairing, cycle, lamp test and published lamp and solenoid addresses as eightbll."},
		"switch-test-eightbll": {"note": "Self-test pressed four times, 600 ms each; the fourth press starts the switch test. Closing each of public 1 to 40 alone made the ROM show that number on the player displays; closing 41 to 48 showed nothing. No output fired in the switch test."},
		"switch-test-eightblb": {"note": "Same as eightbll: 1 to 40 shown, 41 to 48 not, no output fired."},
		"gameplay-eightbll": {"note": (
			"Coin on public 10, credit on public 6 with the ball held on the outhole (8): the start fired 5 and 7 and raised 19. One closure at a time for player 1. The rebound 1 and the unlit spinner 17 scored 10 with chime 2; the slingshots 37 and 36 scored 10 and fired 12 and 14; "
			"the bumpers 40, 39 and 38 scored 100 with chime 3 and fired 9, 10 and 11. Each lit ball switch scored 500, put its ball light out and lit the racked ball: 32 (1 to 7), 31 (17 to 23), 30 (33 to 39), 29 (49 to 55, and the right arrow 58), 28 (2 to 8), 27 (18 to 24), 26 (34 to 40, and the 8-ball light 50). "
			"The top left target 2 scored 500 and changed no lamp. The lit 8-ball target 25 scored 500, lit the racked 8 ball (56), OUTLANE SPECIAL (38) and the spinner and return arrow (43) and put 50 out. With 43 lit the spinner scored 1,000 and the left lane 34 scored 5,000, fired the kicker 8 and put 43 out. "
			"The bank shot button 3 scored the lit value and stepped the ladder: 300 (5), 600 with 2X (21, then 37 and 60), 900 with 3X (44, 53), 1,200 with 5X (28, 6), 1,500 plus 15,000 (22), then 5,000 on each further press. The lit right outlane 33 scored 16,000 and put 38 out. "
			"Holding 84 raised 47 and 48 and holding 82 raised 45 and 46; holding 81 or 83 changed no output. The drain scored 120,000, eight racked balls of 3,000 times 5, cleared the rack, lit SUPER BONUS (12), fired 7 and advanced the ball display from 1 to 2. "
			"The option switches were at PinMAME's defaults in every run, as the saved DIP bytes show (00 00 18 00 00 00): S20 and S21 on, every other off."
		)},
		"gameplay-eightblb": {"note": same},
		"stripes-eightbll": {"note": "Two players. Player 2's lit ball switches carry the striped balls: 32 (3 to 9), 31 (19 to 25), 30 (35 to 41), 29 (51 to 57 and 58), 28 (4 to 10), 27 (20 to 26), 26 (36 to 42 and 50), 25 (50 to 38, 43 and 56). Player 1's drain with one racked ball scored 3,000 and player 2's with eight scored 24,000; player 1's second ball had the racked 1 ball (7) lit again."},
		"stripes-eightblb": {"note": same + f" One brief exception: during player 1's first drain eightbll lit the left arrow (52) for {flash} ms and eightblb did not."},
		"arrow-lanes-eightbll": {"note": "The unlit left lane 34 scored 1,000 and did not fire 8. The four top lanes lit the right arrow (58); lane 30 then scored 500 plus the lit 300 and stepped the bank shot, the rebound 1 moved the arrow to the left (52), and lane 31 scored 500 plus the lit 600. The unlit right outlane 33 scored 1,000. The lit left lane 34 fired 8 and scored 5,000. The drain scored 24,000, four racked balls of 3,000 times 2, reset the bank shot to 300 and kept the racked balls and an arrow for the next ball."},
		"arrow-lanes-eightblb": {"note": same},
		"tilt-eightbll": {"note": "With a game running and the right flipper button held (45 and 46 up), the tilt 7 dropped 19, 45 and 46 and lit TILT (61); holding 84 afterwards raised nothing and the rebound scored nothing. The drain fired 7, raised 19, put 61 out and scored no bonus. With the tilt held closed through a drain the ball display advanced but the ROM kicked no ball and scored nothing until the tilt opened; it then fired 7 and raised 19. The slam 16 ended the game, blanked the displays and repeated the power-up pulse of 17 to 20."},
		"tilt-eightblb": {"note": same},
		"game-end-eightbll": {"note": f"Three balls (S16 off). The third drain dropped 19, put BALL IN PLAY (13) out, lit GAME OVER (45) and MATCH (27) with {match} on the match display and played a tune on 2, 3, 4 and 5."},
		"four-players-eightbll": {"note": "Three coins gave four credits. Each credit press moved the number-of-players lamp: 14, 30, 46, 62; each drain moved the player-up lamp: 15, 31, 47, 63 and back to 15 on ball 2. Players 1 and 3 had the solid ball lights (1, 2, 17, 18, 33, 34, 49), players 2 and 4 the striped ones (3, 4, 19, 20, 35, 36, 51). CREDIT INDICATOR (59) went out with the last credit."},
		"extra-ball-eightbll": {"note": "Self-test presses 5 to 15 showed entries 01 to 11 on the match display; holding the credit button at entry 01 raised the first score level to 8,000. In the game that followed, with S32 off (extra ball), passing 8,000 lit SHOOT AGAIN (11) and SAME PLAYER SHOOTS AGAIN (54) together, and the next drain scored the bonus, put both out, kicked the ball and left the ball display at 1."},
		"super-bonus-eightbll": {"note": "One player, three balls. Ball 1 completed the solid sequence: its drain scored 24,000, cleared the rack and lit SUPER BONUS (12). Ball 2 racked one ball: its drain scored 27,000, the 24,000 super bonus plus 3,000. Ball 3 started with that racked ball remembered and two bank shot presses lit 2X (60): its drain scored 54,000, twice the 27,000, and ended the game. Each time the ROM counted the racked ball first, then lit all eight balls of the rack and put them out one by one as it counted the 24,000."},
	}
	raw = [raw_run_entry(runs, name) for name in RUNS]
	manifest = build_manifest(runs, "eight-ball")
	digest = hashlib.sha256(canonical_json(manifest) + b"\n").hexdigest()
	files = len(manifest["files"])
	total = sum(item["size"] for item in manifest["files"])
	return {
		"driver_ids": list(DRIVERS),
		"extractor": {"id": "tools/eight_ball_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
				"--scenario tools/harness-scenarios/by35/<scenario>.json --output <external-run.json>; keyboard handling off for every run. "
				f"The eightblb runs used the ROM archive with SHA-256 {ROM_ARCHIVES['eightblb']}. "
				"Each set_switch or pulse is a host stimulus, never a ROM observation; the display values are the harness's seven-segment words read as digits, and every cited one is pinned in tools/seeds/bally/eight-ball-1977-frame-readings.json "
				f"(SHA-256 {file_sha256(READINGS_PATH)}). That seed also pins, step by step, the outputs, lamps and displays of the eightbll game runs."
			),
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"game": "eightbll",
			"observations": {
				"lamp_addresses_seen": lamps,
				"lamp_decoder_holes_not_seen": [16, 32, 48],
				"solenoid_addresses_seen": solenoids,
				"public_solenoid_decoder_holes_not_seen": [16],
				"physical_service_solenoid_to_public": {str(number): public for number, public in pairs},
				"display_indices_seen": sorted({e["index"] for e in reference["events"] if e["event"] == "display"}),
				"named_action_observations": observed,
				"runs": per_run,
			},
			"raw_runs": raw,
			"rom_archive_sha256": ROM_ARCHIVES["eightbll"],
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. PinMAME raises its generic flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left, and the observations keep both members of each pair.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": (
				"source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py, "
				"which lists every file below source.path as {path, size, sha256} with path relative and POSIX-separated, sorted by path, serialised as compact canonical JSON "
				f"(separators=(',',':'), sort_keys=True, ensure_ascii=False) plus a newline, encoded UTF-8. At capture time the tree held {files} files totalling {total} bytes. "
				"Individual run hashes are in runtime.raw_runs[].sha256."
			),
			"path": RETAINED_ROOT,
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": digest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--pin-readings", action="store_true")
	args = parser.parse_args()
	if args.pin_readings:
		READINGS_PATH.write_bytes((json.dumps(pin_readings(args.runs), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
		print(f"wrote {READINGS_PATH.relative_to(ROOT).as_posix()}")
		return 0
	text = canonical_bytes(build(args.runs))
	if args.check:
		if not OUTPUT.exists() or OUTPUT.read_bytes() != text:
			print("runtime summary drift", file=sys.stderr)
			return 1
		print("runtime summary matches the retained runs")
		return 0
	OUTPUT.parent.mkdir(parents=True, exist_ok=True)
	OUTPUT.write_bytes(text)
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

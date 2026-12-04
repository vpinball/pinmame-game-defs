#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Playboy (1978) from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, derives every
observation the definition cites (the printed-number to public-address pairing of the ROM's
solenoid test on all four drivers, the switch test's displayed numbers, the coil or lamp each
playfield switch drives in gameplay, the rebound's and the lit rollover button's scores, the flipper-enable and
tilt reactions), refuses runs that do not
show them, and writes ``evidence/runtime/by35/playboy-1978-harness.json``.

Every display reading it cites is pinned in ``tools/seeds/bally/playboy-1978-frame-readings.json`` by
the run, the event's time and display index, the SHA-256 of its segment words and the digits they
show. A run whose cited display event differs in any of those is refused, so a re-recorded or
substituted frame cannot inherit a reading. ``--pin-readings`` rewrites that seed from the runs;
review it before committing.

    python tools/playboy_runtime_summary.py --runs <review-artifacts/playboy-1978/runs> [--check | --pin-readings]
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

OUTPUT = ROOT / "evidence" / "runtime" / "by35" / "playboy-1978-harness.json"
READINGS_PATH = ROOT / "tools" / "seeds" / "bally" / "playboy-1978-frame-readings.json"
MACHINE_ID = "bally.playboy.1978"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIO_DIR = "tools/harness-scenarios/by35"
RETAINED_ROOT = "external:pinmame-review-artifacts/playboy-1978/runs"
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
# PinMAME raises 45 with 46 and 47 with 48 for the same held button; the coil checks below ignore the duplicates.
FLIPPER_DUPLICATES = {45, 47}
COIN_LOCKOUT = 18
DRIVERS = ("playboy", "playboyb", "playboyc", "playboyd")

# name -> (directory, driver, scenario file)
RUNS = {
	**{f"solenoid-test-{driver}": ("solenoid-test", driver, "playboy-solenoid-test.json") for driver in DRIVERS},
	"switch-test-playboy": ("switch-test", "playboy", "playboy-switch-test.json"),
	"switch-test-playboyb": ("switch-test", "playboyb", "playboy-switch-test.json"),
	**{f"gameplay-{driver}": ("gameplay", driver, "playboy-gameplay.json") for driver in DRIVERS},
	"tilt-playboy": ("tilt", "playboy", "playboy-tilt.json"),
}
ROM_ARCHIVES = {
	"playboy": "238beb768b1540bcd0b704543ce4de8546ade7d348eb7a432843b1ab6319fe36",
	"playboyb": "50bd538bd40bedd9464f4fa9e5623c938c550382be688203bc1f5141430300d2",
	"playboyc": "f127141c1fee6c030db45cf7d3a075125f4414ef77b95787cafc34035372e59b",
	"playboyd": "eeeb747bbfa35564c2bccdfe59b0f9cd9d6cbf0dd70ce9ee0000c09a4e7cc75a",
}
# Printed solenoid test number -> public address the ROM fires while it displays that number.
EXPECTED_PAIRS = {1: 7, 2: 6, 3: 8, 4: 9, 5: 10, 6: 11, 7: 12, 8: 14, 9: 13, 10: 18, 11: 19}
# Playfield switch -> the public coils its closure fires in gameplay. Drop target A (1) is the last of the five knocked down.
EXPECTED_COILS = {37: [12], 36: [14], 40: [9], 39: [10], 38: [11], 32: [8], 1: [13]}
# Closures that fire no coil in gameplay.
SILENT = (5, 4, 3, 2, 21, 20, 19, 18, 17, 29, 28, 27, 26, 25, 33, 30, 31, 24, 22, 23)
# Switch -> lamps its closure turns on in gameplay.
EXPECTED_LAMPS_ON = {21: [6], 20: [22], 19: [38], 18: [54], 17: [4, 7, 20, 21, 36, 52, 55], 29: [8], 28: [24], 27: [40], 26: [56], 25: [25, 57], 1: [53, 60], 30: [33], 31: [49]}
# Switch -> lamps its closure puts out in gameplay.
EXPECTED_LAMPS_OFF = {21: [4], 20: [20], 19: [36], 18: [52], 25: [8, 9, 24, 40, 56], 30: [17, 57], 31: [33]}
# The six option-switch banks PinMAME saves at the end of each run's NVRAM: by35.h's defaults, S20 and S21 (bank 2 bits 3 and 4) on.
DEFAULT_DIPS = bytes([0x00, 0x00, 0x18, 0x00, 0x00, 0x00])
# Lamps lit just before the rollover button closes, and the shoot-again lamps that stay dark from then through the drain.
LIT_BEFORE_BUTTON = (25, 57)
SHOOT_AGAIN = (11, 43)
# Matrix positions the switch test reads and shows (five strobes); 41-48 show nothing.
SWITCH_TEST_RANGE = range(1, 41)
# Lamp outputs the sheets print N/U; the ROM drives them only in its lamp test, which flashes every circuit.
NOT_USED_LAMPS = (10, 12, 26, 28, 42, 58)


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


def verify_repeating_cycle(run: dict, pairs: list[tuple[int, int]], minimum: int = 2) -> int:
	"""After the test starts, every pulse follows the paired order, for at least `minimum` full cycles."""
	start = next(e["time_s"] for e in display_events(run) if decode(e["segments"]).strip() == "01")
	sequence = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= start - 0.25]
	cycle = [public for _, public in pairs]
	expected = (cycle * (len(sequence) // len(cycle) + 1))[: len(sequence)]
	if sequence != expected or len(sequence) < minimum * len(cycle):
		raise SystemExit("the solenoid test does not repeat its first cycle")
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


def verify_switch_test(pins: dict, name: str, run: dict) -> None:
	for number, event in switch_test_events(run).items():
		if verify_cited(pins, name, f"switch test {number:02d}", event) != f"{number:02d}":
			raise SystemExit(f"{name}: switch test reading for {number} is not {number:02d}")
	# The ROM, not the host, fires the slingshot and bumper coils for their switches even in the switch test.
	for number, closed, release in switch_windows(run):
		fired_now = sorted({e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and closed <= e["time_s"] <= release + 0.6})
		want = EXPECTED_COILS.get(number) if number in (36, 37, 38, 39, 40) else []
		if fired_now != want:
			raise SystemExit(f"{name}: switch test closure {number} fired {fired_now}")


def step_of(run: dict, switch: int, kind: str, state: int | None = None) -> dict:
	matches = [s for s in run["steps"] if s["type"] == kind and s.get("switch") == switch and (state is None or s.get("state") == state)]
	if len(matches) != 1:
		raise SystemExit(f"expected one {kind} step for switch {switch}, found {len(matches)}")
	return matches[0]


def labelled(run: dict, label: str) -> dict:
	matches = [s for s in run["steps"] if s.get("label") == label]
	if len(matches) != 1:
		raise SystemExit(f"expected one step labelled {label!r}, found {len(matches)}")
	return matches[0]


def fired(step: dict) -> list[int]:
	"""Outputs a step turned on, leaving out the coin lockout (18), which the ROM drives on its own schedule."""
	return sorted({t["number"] for t in step["transitions"]["solenoids"] if 1 in t["states"]} - FLIPPER_DUPLICATES - {COIN_LOCKOUT})


def dropped(step: dict) -> list[int]:
	return sorted({t["number"] for t in step["transitions"]["solenoids"] if t["states"][-1] == 0} - FLIPPER_DUPLICATES - {COIN_LOCKOUT})


def lamps_on(step: dict) -> set[int]:
	return {t["number"] for t in step["transitions"]["lamps"] if t["states"][-1] == 1}


def lamps_off(step: dict) -> set[int]:
	return {t["number"] for t in step["transitions"]["lamps"] if t["states"][-1] == 0}


def switch_step(run: dict, switch: int) -> dict:
	held = [s for s in run["steps"] if s["type"] == "set_switch" and s.get("switch") == switch and s.get("state") == 1]
	if held:
		return step_of(run, switch, "set_switch", 1)
	return step_of(run, switch, "pulse")


def verify_gameplay_solenoids(name: str, run: dict) -> None:
	start = labelled(run, "credit button (public 6)")
	if fired(start) != [7, 13, 19]:
		raise SystemExit(f"{name}: the game start fired {fired(start)}")
	for switch, coils in EXPECTED_COILS.items():
		if fired(switch_step(run, switch)) != coils:
			raise SystemExit(f"{name}: switch {switch} fired {fired(switch_step(run, switch))}, expected {coils}")
	for switch in SILENT:
		if fired(switch_step(run, switch)) or dropped(switch_step(run, switch)):
			raise SystemExit(f"{name}: switch {switch} changed {fired(switch_step(run, switch))} {dropped(switch_step(run, switch))}")
	left = step_of(run, 84, "set_switch", 1)
	right = step_of(run, 82, "set_switch", 1)
	if sorted({t["number"] for t in left["transitions"]["solenoids"] if 1 in t["states"]}) != [47, 48]:
		raise SystemExit(f"{name}: the left flipper button did not raise 47 and 48")
	if sorted({t["number"] for t in right["transitions"]["solenoids"] if 1 in t["states"]}) != [45, 46]:
		raise SystemExit(f"{name}: the right flipper button did not raise 45 and 46")
	for switch in (81, 83):
		if step_of(run, switch, "set_switch", 1)["transitions"]["solenoids"]:
			raise SystemExit(f"{name}: generic flipper position {switch} changed an output")
	drain = labelled(run, "outhole drain: public 8 closed")
	if fired(drain) != [7, 13]:
		raise SystemExit(f"{name}: the drain fired {fired(drain)}")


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


def verify_step_lamps(name: str, run: dict) -> None:
	"""Every step's lamp transitions are exactly the raw lamp events in the slice of the stream it owns."""
	for step, begin, end in step_windows(run):
		raw: dict[int, list[int]] = {}
		for event in run["events"][begin:end]:
			if event["event"] == "lamp":
				raw.setdefault(event["number"], []).append(event["state"])
		if raw != {t["number"]: t["states"] for t in step["transitions"]["lamps"]}:
			raise SystemExit(f"{name}: step {step['step']}'s lamp transitions disagree with its raw lamp events")


def verify_gameplay_lamps(run: dict) -> None:
	verify_step_lamps("gameplay-playboy", run)
	for switch, lamps in EXPECTED_LAMPS_ON.items():
		missing = set(lamps) - lamps_on(switch_step(run, switch))
		if missing:
			raise SystemExit(f"switch {switch} did not turn lamps {sorted(missing)} on")
	for switch, lamps in EXPECTED_LAMPS_OFF.items():
		missing = set(lamps) - lamps_off(switch_step(run, switch))
		if missing:
			raise SystemExit(f"switch {switch} did not put lamps {sorted(missing)} out")


def closed_at(run: dict, step: dict, switch: int) -> float:
	"""When the host closed a switch for one step."""
	return next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == switch and e["state"] == 1 and e.get("step") == step["step"])


def last_shown(run: dict, index: int, before: float) -> dict:
	"""The last display event on one display before a time: what it showed when the next stimulus arrived."""
	return [e for e in display_events(run, index) if e["time_s"] < before][-1]


# Pinned gameplay readings: label -> (display index, the switch and step label whose closure ends the window).
GAMEPLAY_READINGS = {
	"score before the drop target rebound": (0, 33, None),
	"score after the drop target rebound": (0, 30, None),
	"score after the rollover button": (0, 31, None),
	"ball in play before the drain": (5, 8, "outhole drain: public 8 closed"),
	"ball in play after the drain": (5, 8, "public 8 outhole hold closed"),
}


def gameplay_events(run: dict) -> dict[str, dict]:
	events = {}
	for label, (index, switch, step_label) in GAMEPLAY_READINGS.items():
		step = labelled(run, step_label) if step_label else switch_step(run, switch)
		events[label] = last_shown(run, index, closed_at(run, step, switch))
	return events


def verify_scoring(pins: dict, run: dict) -> dict[str, int]:
	"""The rebound's and the lit rollover button's scores, and the ball count across the drain, from pinned frames."""
	shown = {label: int(verify_cited(pins, "gameplay-playboy", label, event)) for label, event in gameplay_events(run).items()}
	rebound = shown["score after the drop target rebound"] - shown["score before the drop target rebound"]
	button = shown["score after the rollover button"] - shown["score after the drop target rebound"]
	if (rebound, button) != (100, 25000):
		raise SystemExit(f"the rebound scored {rebound} and the lit rollover button {button}")
	if (shown["ball in play before the drain"], shown["ball in play after the drain"]) != (1, 2):
		raise SystemExit("the drain after the lit rollover button did not advance the ball in play from 1 to 2")
	button = switch_step(run, 30)
	button_at = closed_at(run, button, 30)
	split = next(i for i, e in enumerate(run["events"]) if e["event"] == "switch" and e["number"] == 30 and e["state"] == 1 and e.get("step") == button["step"])
	lit = lamp_states_at(run["events"][:split])
	if [lamp for lamp in LIT_BEFORE_BUTTON if lit.get(lamp) != 1]:
		raise SystemExit(f"lamps {LIT_BEFORE_BUTTON} were not lit just before the rollover button: {[(lamp, lit.get(lamp)) for lamp in LIT_BEFORE_BUTTON]}")
	if [lamp for lamp in SHOOT_AGAIN if lit.get(lamp, 0) != 0]:
		raise SystemExit("a shoot-again lamp was lit before the rollover button")
	if any(e["event"] == "lamp" and e["number"] in SHOOT_AGAIN for e in run["events"][split + 1:]):
		raise SystemExit("a shoot-again lamp changed after the rollover button")
	if button_at >= closed_at(run, labelled(run, "public 8 outhole hold closed"), 8):
		raise SystemExit("the drain did not follow the rollover button")
	return shown


def lamp_states_at(events: list[dict]) -> dict[int, int]:
	"""Every lamp's last published state in an ordered slice of the event stream."""
	states: dict[int, int] = {}
	for event in events:
		if event["event"] == "lamp":
			states[event["number"]] = event["state"]
	return states


def verify_dips(runs: Path, name: str) -> None:
	"""The option switches each gameplay run saved with its NVRAM: PinMAME writes the six banks last."""
	directory, driver, _ = RUNS[name]
	saved = (runs / directory / driver / "state" / "nvram" / f"{driver}.nv").read_bytes()[-6:]
	if saved != DEFAULT_DIPS:
		raise SystemExit(f"{name}: saved option switches {saved.hex(' ')}, not the defaults {DEFAULT_DIPS.hex(' ')}")


def coin_lockout_during_bonus(run: dict) -> int:
	"""How many times the ROM re-energized the coin lockout while the outhole bonus counted down."""
	step = labelled(run, "outhole drain: public 8 closed")["step"]
	drain = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == 8 and e["state"] == 1 and e.get("step") == step)
	kick = next(e["time_s"] for e in run["events"] if e["event"] == "solenoid" and e["number"] == 7 and e["state"] == 1 and e["time_s"] > drain)
	return len([e for e in run["events"] if e["event"] == "solenoid" and e["number"] == COIN_LOCKOUT and e["state"] == 1 and drain - 1.0 < e["time_s"] < kick])


def verify_tilt(run: dict) -> None:
	held = step_of(run, 82, "set_switch", 1)
	if sorted({t["number"] for t in held["transitions"]["solenoids"] if 1 in t["states"]}) != [45, 46]:
		raise SystemExit("the right flipper did not fire before the tilt")
	step = step_of(run, 7, "pulse")
	gone = sorted({t["number"] for t in step["transitions"]["solenoids"] if t["states"][-1] == 0})
	if gone != [19, 45, 46] or 61 not in lamps_on(step):
		raise SystemExit(f"the tilt dropped {gone} and lit {sorted(lamps_on(step))}")
	after = labelled(run, "public 84 left flipper button held after tilt")
	if after["transitions"]["solenoids"]:
		raise SystemExit("a flipper still fired after the tilt")
	drain = labelled(run, "public 8 ball drains to the outhole")
	if fired(drain) != [7, 13, 19] or 61 not in lamps_off(drain):
		raise SystemExit(f"the next ball after the tilt fired {fired(drain)}")


def verify_unused_lamps(run: dict) -> None:
	"""The N/U lamp outputs light only in the lamp test, which starts with the first self-test press and ends with the second."""
	first = labelled(run, "self-test button press 1")["step"]
	second = labelled(run, "self-test button press 2")["step"]
	window = [e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == -7 and e["state"] == 1 and e.get("step") in (first, second)]
	if len(window) != 2:
		raise SystemExit("the lamp test window was not found")
	lit = [e for e in run["events"] if e["event"] == "lamp" and e["number"] in NOT_USED_LAMPS and e["state"] == 1]
	if any(not window[0] <= e["time_s"] <= window[1] + 0.1 for e in lit):
		raise SystemExit("an N/U lamp output lit outside the lamp test")
	tested = {e["number"] for e in run["events"] if e["event"] == "lamp" and e["state"] == 1 and window[0] <= e["time_s"] <= window[1] + 0.1}
	if tested != set(addresses(run, "lamp")) or not set(NOT_USED_LAMPS) <= tested:
		raise SystemExit(f"the lamp test did not light every published lamp: missing {sorted(set(addresses(run, 'lamp')) - tested)}")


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
	"""The display events this tool cites, read from the runs (for review before committing)."""
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	pins: dict[str, dict] = {}
	for driver in DRIVERS:
		name = f"solenoid-test-{driver}"
		pins[name] = {f"solenoid test {int(decode(shown['segments']).strip()):02d}": reading_of(shown) for _, shown in solenoid_test_events(loaded[name])}
	for driver in ("playboy", "playboyb"):
		name = f"switch-test-{driver}"
		pins[name] = {f"switch test {number:02d}": reading_of(event) for number, event in switch_test_events(loaded[name]).items()}
	pins["gameplay-playboy"] = {label: reading_of(event) for label, event in gameplay_events(loaded["gameplay-playboy"]).items()}
	return {
		"format": "pinmame-segment-readings",
		"machine_id": MACHINE_ID,
		"note": (
			"Every display event the compact runtime evidence cites (player 1's score display, index 0, and the ball in play display, index 5), pinned by run, event time, display index, the SHA-256 of the event's seven-segment words "
			"(compact JSON of the list, as the harness recorded it) and the digits they show (segment words decoded with the standard 0-9 seven-segment patterns, blanks stripped). "
			"tools/playboy_runtime_summary.py refuses a run whose cited event differs in any of them."
		),
		"runs": pins,
	}


def build(runs: Path) -> dict:
	pins = json.loads(READINGS_PATH.read_text(encoding="utf-8"))["runs"]
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	reference = loaded["solenoid-test-playboy"]
	pairs = solenoid_test_pairs(pins, "solenoid-test-playboy", reference)
	if dict(pairs) != EXPECTED_PAIRS or [n for n, _ in pairs] != list(range(1, 12)):
		raise SystemExit(f"the solenoid test pairing differs: {pairs}")
	cycles = verify_repeating_cycle(reference, pairs)
	lamps, solenoids = addresses(reference, "lamp"), addresses(reference, "solenoid")
	for driver in DRIVERS[1:]:
		variant = loaded[f"solenoid-test-{driver}"]
		if solenoid_test_pairs(pins, f"solenoid-test-{driver}", variant) != pairs or addresses(variant, "lamp") != lamps or addresses(variant, "solenoid") != solenoids:
			raise SystemExit(f"{driver} differs from playboy in its solenoid test or published addresses")
		if verify_repeating_cycle(variant, pairs) < 2:
			raise SystemExit(f"{driver} does not repeat its solenoid test")
		verify_unused_lamps(variant)
	verify_unused_lamps(reference)
	for driver in DRIVERS:
		width = 7 if driver == "playboyb" else 6
		if any(len(e["segments"]) != width for e in display_events(loaded[f"solenoid-test-{driver}"])):
			raise SystemExit(f"the player displays of {driver} are not {width} digits")
	power_on = sorted({e["number"] for e in reference["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] < 6.0})
	if power_on != [17, 18, 19, 20]:
		raise SystemExit(f"the power-on pulse drove {power_on}")
	start_up = sorted({e["number"] for e in reference["events"] if e["event"] == "solenoid" and e["state"] == 1 and 6.0 <= e["time_s"] < 20.0})
	if start_up != [8, 13, 18, 19]:
		raise SystemExit(f"the start-up drove {start_up}")
	for driver in ("playboy", "playboyb"):
		verify_switch_test(pins, f"switch-test-{driver}", loaded[f"switch-test-{driver}"])
	for driver in DRIVERS:
		verify_gameplay_solenoids(driver, loaded[f"gameplay-{driver}"])
		verify_dips(runs, f"gameplay-{driver}")
	gameplay = loaded["gameplay-playboy"]
	verify_gameplay_lamps(gameplay)
	scores = verify_scoring(pins, gameplay)
	verify_tilt(loaded["tilt-playboy"])
	lockout_pulses = coin_lockout_during_bonus(gameplay)
	if lockout_pulses < 1 or coin_lockout_during_bonus(loaded["gameplay-playboyb"]) != lockout_pulses:
		raise SystemExit("the coin lockout behaviour during the bonus count differs")
	# After the power-on pulse, nothing drives 1-5, 15, 16, 17 or 20.
	in_game = sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= 6.0})
	if any(a in in_game for a in (1, 2, 3, 4, 5, 15, 16, 17, 20)):
		raise SystemExit(f"an output the definition calls unused was driven: {in_game}")
	observed: list[dict] = []
	for name in ("gameplay-playboy", "tilt-playboy"):
		observed.extend(step_observations(loaded[name], name.split("-")[0]))
	per_run = {
		"solenoid-test-playboy": {
			"ordered_solenoid_on_sequence": [public for _, public in pairs],
			"note": "Self-test pressed three times after a 30 s boot; the first press starts the lamp test, which lights every lamp output including the six the sheets print N/U (10, 12, 26, 28, 42, 58), the second the display test and the third the solenoid test, "
			"which fires one output at a time while showing its number on every player display. Paired with the number on player 1's display 0.25 s after each pulse, in test order 1 to 11: "
			+ ", ".join(f"{number}->{public}" for number, public in pairs) + f". Every later pulse of the run follows the same order ({cycles} full cycles). Before the test the power-on reset pulsed outputs "
			+ ", ".join(map(str, power_on)) + " together, and the ROM's start-up fired the Grotto kicker (8) and the drop-target reset (13) and raised the coin lockout (18) and the flipper relay (19).",
		},
		"solenoid-test-playboyb": {"note": "Same pairing, cycle and published lamp and solenoid addresses as playboy, and the same N/U lamps lit only in the lamp test. The player displays carry seven digits."},
		"solenoid-test-playboyc": {"note": "Same pairing, cycle and published lamp and solenoid addresses as playboy, and the same N/U lamps lit only in the lamp test; six-digit player displays."},
		"solenoid-test-playboyd": {"note": "Same pairing, cycle and published lamp and solenoid addresses as playboy, and the same N/U lamps lit only in the lamp test; six-digit player displays."},
		"switch-test-playboy": {"note": "Self-test pressed five times (the fourth press ends the cycling solenoid test, the fifth starts the switch test). Closing each of public 1 to 40 alone made the ROM show that number on the player displays; closing 41 to 48 showed nothing. The ROM fired the slingshot and thumper bumper coils for their switches in the switch test too (36->14, 37->12, 38->11, 39->10, 40->9)."},
		"switch-test-playboyb": {"note": "Same as playboy: 1 to 40 shown, 41 to 48 not, and the same slingshot and bumper coils fired."},
		"gameplay-playboy": {"note": (
			"Coin on public 10, credit on public 6 with the ball held on the outhole (8): the start fired 7 and 13 and raised 19. One closure at a time: slingshots 37 and 36 fired 12 and 14; thumper bumpers 40, 39 and 38 fired 9, 10 and 11; "
			"the Grotto 32 fired 8. The top key rollovers 21, 20, 19 and 18 each put out their key lane lamp (4, 20, 36, 52) and lit their Grotto lamp (6, 22, 38, 54); the #5 key target 17 then lit Grotto #5 (7), GROTTO 25K (21) and 2X (55) and relit the key lanes. "
			"The Playmate targets 29, 28, 27 and 26 lit their lamps (8, 24, 40, 56); the fifth, 25, put the five out and lit the rollover button (25) and E.B. ARROW (57). Drop targets 5, 4, 3 and 2 fired nothing; the fifth down, 1, fired 13 and lit DROP TARGET SPECIAL (53) and LEFT OUTLANE (60). "
			"The drop target rebound 33 scored 100 (player 1 {before:,} to {after:,}). "
			"With the rollover button lamp (25) and E.B. ARROW (57) lit, the rollover button 30 scored 25,000 (to {button:,}), put 57 out and advanced the bonus from 2K (17) to 3K (33); "
			"neither shoot-again lamp (11, 43) lit for the rest of the run, and the following drain advanced the ball in play display from {ball_before} to {ball_after}, so no extra ball was awarded. "
			"The option switches were at PinMAME's defaults, as each run's saved DIP bytes show ({dips}): S20 and S21 on, every other off. The right lane 31 advanced the bonus from 3K to 4K (49). Holding 84 raised 47 and 48 and holding 82 raised 45 and 46; holding 81 or 83 changed no output. The drain fired 7 and 13. "
			"While the outhole bonus counted down, the ROM dropped the coin lockout (18) and raised it {lockout_pulses} times before the outhole kick."
		).format(
			before=scores["score before the drop target rebound"], after=scores["score after the drop target rebound"], button=scores["score after the rollover button"],
			ball_before=scores["ball in play before the drain"], ball_after=scores["ball in play after the drain"], lockout_pulses=lockout_pulses, dips=" ".join(f"{b:02x}" for b in DEFAULT_DIPS),
		)},
		"gameplay-playboyb": {"note": "The same stimuli fired the same solenoids at every step as on playboy, including the coin lockout's behaviour during the bonus count; lamp observations are cited from playboy only."},
		"gameplay-playboyc": {"note": "The same stimuli fired the same solenoids at every step as on playboy."},
		"gameplay-playboyd": {"note": "The same stimuli fired the same solenoids at every step as on playboy."},
		"tilt-playboy": {"note": "With a game running and the right flipper button held (45 and 46 up), pulsing the tilt (7) dropped 19, 45 and 46 and lit lamp 61 (TILT); holding 84 afterwards raised nothing. At the drain the next ball fired 7 and 13, raised 19 and put 61 out."},
	}
	raw = [raw_run_entry(runs, name) for name in RUNS]
	manifest = build_manifest(runs, "playboy")
	digest = hashlib.sha256(canonical_json(manifest) + b"\n").hexdigest()
	files = len(manifest["files"])
	total = sum(item["size"] for item in manifest["files"])
	return {
		"driver_ids": list(DRIVERS),
		"extractor": {"id": "tools/playboy_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
				"--scenario tools/harness-scenarios/by35/<scenario>.json --output <external-run.json>; keyboard handling off for every run. "
				"Runs of the conversions used the ROM archives with SHA-256 " + ", ".join(f"{driver} {ROM_ARCHIVES[driver]}" for driver in DRIVERS[1:]) + ". "
				"Each set_switch or pulse is a host stimulus, never a ROM observation; the display values are the harness's seven-segment words read as digits, and every cited one is pinned in tools/seeds/bally/playboy-1978-frame-readings.json "
				f"(SHA-256 {file_sha256(READINGS_PATH)}). The lamps each closure lit or put out in the playboy gameplay run, and the six lamps lit only in the lamp test, are in the run notes; the coils each closure fired are in the gameplay run note and named_action_observations."
			),
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"game": "playboy",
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
			"rom_archive_sha256": ROM_ARCHIVES["playboy"],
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

#!/usr/bin/env python3
"""Recompute the Eight Ball Deluxe runtime summary from the retained harness runs.

``--check`` compares the committed summary with the runs and never writes. Every reading the
definition relies on is asserted here, so a run that shows something else stops the build.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, write_bytes  # noqa: E402

GAME = "eballdlx"
SUMMARY = ROOT / "evidence" / "runtime" / "by35" / "eight-ball-deluxe-1981-harness.json"
SCENARIOS = ROOT / "tools" / "harness-scenarios" / "by35"
RUNS = Path("eight-ball-deluxe") / "harness-2026-12-24"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "921f6935834ecf9d59df166f466ae40f806ce08a8184d283b705686937108824"
EXPANDER = 52
DUAL = (8, 9, 10)
CONTINUOUS = (18, 19)
BLINKING_LETTERS = {14, 15, 30, 46, 62}
DIGITS = {0: " ", 0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9"}
NAMES = ("solenoid-test", "switch-test", "flippers-and-tilt", "gameplay-extra-ball", "two-players", "game-end")
SELF_TESTS = NAMES[:2]

# Self-test number -> public coil, with "^" when the expander relay was on.
SOLENOID_TEST = {
	1: "4", 2: "5", 3: "6", 4: "3", 5: "2", 6: "1", 7: "7", 8: "9", 9: "10", 10: "11", 11: "12", 12: "13", 13: "14", 14: "15", 15: "8", 16: "10^", 17: "8^", 18: "9^", 19: "18", 20: "19",
}
# Run -> step -> (coils that came on, lamps that must have come on, lamps that must have gone out).
EXPECTED = {
	"gameplay-extra-ball": {
		"outhole kicker serves the ball": (["18", "19", "9^"], {41, 57, 53, 37, 38}, set()),
		"public 36 Right Slingshot": (["5"], set(), set()),
		"public 37 Left Slingshot": (["4"], set(), set()),
		"public 38 Left Thumper Bumper": (["3"], set(), set()),
		"public 39 Right Thumper Bumper": (["2"], set(), set()),
		"public 40 Bottom Thumper Bumper": (["1"], set(), set()),
		"public 24 30 Point Rebound": ([], set(), set()),
		'public 12 "A" Rollover Lane': ([], set(), {9}),
		'public 13 "B" Rollover Lane': ([], {10}, {25}),
		'public 14 "C" Rollover Lane': ([], set(), {41}),
		'public 15 "D" Rollover Lane': (["9"], {1, 9, 25, 41, 67}, {5}),
		"single drop target down, visit 1": ([], {83}, {67}),
		"rollover button, visit 1": ([], {65}, set()),
		"saucer kicks the ball out": (["18", "8^"], {52}, set()),
		"A lane after the saucer": (["7"], set(), set()),
		"single drop target down, visit 2": ([], {99}, {83}),
		"rollover button, visit 2": ([], {81}, {65}),
		"single drop target down, visit 3": ([], {58, 115}, {99}),
		"rollover button, visit 3": ([], {97}, {81}),
		"ball in the saucer, visit 3": (["6"], set(), {115}),
		"rollover button, visit 4": ([], {113}, {97}),
		"rollover button, visit 5": ([], {11, 43, 66}, {113}),
		"target 1, 9 falls to its knock-down coil": ([], set(), set()),
		"expander relay pulls in for the serve": (["18"], {52}, set()),
		"outhole kicker serves the next ball": (["9^"], set(), set()),
		"A lane, first switch of the next ball": ([], set(), {11, 43}),
	},
	"two-players": {
		"public 17 1, 9 Drop Target knocked down": ([], {1}, {5}),
		"public 19 3, 11 Drop Target knocked down": ([], {33}, {37}),
		"public 1 2X In-Line Drop Target knocked down": ([], {12}, set()),
		"public 2 3X In-Line Drop Target knocked down": ([], {28}, {12}),
		"public 3 4X In-Line Drop Target knocked down": ([], {44}, {28}),
		"public 4 5X In-Line Drop Target knocked down": ([], {60, 98}, {44}),
		"the four-target bank resets": (["8", "10^"], {7, 8, 23, 24, 39, 40, 55}, {1, 6, 21, 22, 33, 38, 53, 60}),
		"the ROM prepares player 2 with targets 17 and 19 still down": (["18^", "9^"], set(), set()),
		"public 18 2, 10 Drop Target knocked down": ([], {19}, {23}),
		"the ROM prepares player 1 with target 18 still down": (["8", "11", "9", "18", "9^"], {1, 6, 21, 22, 33, 38, 53}, {7, 8, 19, 24, 39, 40, 55}),
		"public 20 4, 12 Drop Target knocked down": ([], {49}, {53}),
		"public 21 5, 13 Drop Target knocked down": ([], {2}, {6}),
		"public 22 6, 14 Drop Target knocked down": ([], {18}, {22}),
		"public 23 7, 15 Drop Target knocked down": ([], {34}, {38}),
		"all seven targets are down": ([], {54}, set()),
		"ball in the saucer with the rack complete": (["18", "8^"], set(), set()),
		"single drop target 33 knocked down with the rack complete": ([], {47, 50, 68, 84, 100, 116, 69, 85}, set()),
		"public 30 DELUXE E, 8-ball made": (["8"], {5, 6, 21, 22, 37, 38, 53, 71}, {1, 2, 17, 18, 33, 34, 49, 47, 50}),
	},
	"flippers-and-tilt": {
		"right button held in play": (["45", "46"], set(), set()),
		"left button held in play": (["47", "48"], set(), set()),
		"tilt (public 7)": ([], {61}, set()),
		"right button held after the tilt": ([], set(), set()),
		"left button held after the tilt": ([], set(), set()),
	},
	"game-end": {},
}
NOTES = {
	"solenoid-test": "The solenoid test fires one coil for each number it shows. The expander relay (lamp 52) is off for numbers 01-15 and on for 16-18.",
	"switch-test": "Every address 1-40 was closed for 1.5 s in turn; the switch test then showed that number, and no other two-digit number, on the player 1 display.",
	"flippers-and-tilt": "While the ball is in play the right button (82) raises 45 and 46 and the left (84) 47 and 48. The tilt drops 19, and the buttons then raise nothing.",
	"gameplay-extra-ball": "One player. Coils marked ^ came on with the expander relay (52) on. The five visits step the right lane and the left lane values up; the fifth earns the extra ball.",
	"two-players": "Players 1 and 2 shoot the same seven targets for different balls. The ROM raises the bank and knocks the made targets of the next player down again. At the end the saucer leaves 54 flashing with all seven targets down, the single drop target 33 completes 8-ball, and the last DELUXE target raises the bank (coil 8 with 52 off).",
	"game-end": "Three balls with one lane switch each. After the last one the knocker fired three times and the flipper relay dropped.",
}
OPTION_SWITCHES = "The option switches are at pinned PinMAME's defaults for this input definition: S20 and S21 on, all others off."


def decode(segments: list[int]) -> str:
	return "".join(DIGITS.get(value & 0x7F, "?") for value in segments).strip()


def check_relay(name: str, run: dict) -> None:
	"""The expander relay must not change while a coil that it switches is on, and a serve must have the relay on:
	after each ball that reached the outhole, switch 8 may open only once coil 9 has come on with 52 on."""
	relay, held, served = 0, set(), False
	for event in run["events"]:
		kind, number, state = event["event"], event.get("number"), event.get("state")
		if kind == "lamp" and number == EXPANDER:
			if held:
				raise ValueError(f"{name}: the relay changed during coil {sorted(held)} at {event['time_s']}")
			relay = state
		elif kind == "solenoid" and number in DUAL:
			held = held | {number} if state else held - {number}
			served |= bool(number == 9 and state and relay)
		elif kind == "switch" and number == 8:
			if not state and not served and name not in SELF_TESTS:
				raise ValueError(f"{name}: the ball left the outhole before it was served at {event['time_s']}")
			served = False


def steps(run: dict) -> list[dict]:
	"""Per snapshot: the coils that came on since the last one, the lamps that differ from it and the last switch the host moved."""
	items, previous_time, previous_lamps, relay = [], 0.0, set(), 0
	for snapshot in run["snapshots"]:
		coils, dropped, first_coil, first_switch = [], [], None, None
		for event in run["events"]:
			if not previous_time <= event["time_s"] < snapshot["time_s"]:
				continue
			if event["event"] == "lamp" and event["number"] == EXPANDER:
				relay = event["state"]
			elif event["event"] == "switch":
				first_switch = first_switch or event["time_s"]
			elif event["event"] == "solenoid":
				if event["state"]:
					first_coil = first_coil or event["time_s"]
					coils.append(f"{event['number']}{'^' if relay else ''}")
				else:
					dropped.append(event["number"])
		host = [event["number"] for event in run["events"] if event["event"] == "switch" and event["time_s"] < snapshot["time_s"]]
		lamps = set(snapshot["active_lamps"])
		items.append({"label": snapshot["label"], "time_s": snapshot["time_s"], "coils": coils, "dropped": sorted(set(dropped) & set(CONTINUOUS)), "answers": None in (first_coil, first_switch) or first_switch < first_coil, "switch": host[-1] if host else None, "lit": sorted(lamps - previous_lamps), "out": sorted(previous_lamps - lamps)})
		previous_time, previous_lamps = snapshot["time_s"], lamps
	return items


def player_one_frames(run: dict) -> list[dict]:
	return [event for event in run["events"] if event["event"] == "display" and event["index"] == 0 and "segments" in event]


def solenoid_pairs(run: dict) -> dict[int, str]:
	"""The first complete number on the player 1 display after each coil of the solenoid test."""
	start = next(item["time_s"] for item in run["snapshots"] if "solenoid test" in item["label"])
	frames, pairs, relay = player_one_frames(run), {}, 0
	for event in run["events"]:
		if event["event"] == "lamp" and event["number"] == EXPANDER:
			relay = event["state"]
		if event["event"] != "solenoid" or not event["state"] or event["time_s"] < start:
			continue
		readings = [decode(frame["segments"]) for frame in frames if 0 < frame["time_s"] - event["time_s"] < 0.15]
		number = next((int(reading) for reading in readings if re.fullmatch(r"\d\d", reading)), None)
		if number is None:
			raise ValueError(f"No complete number for coil {event['number']} at {event['time_s']}")
		coil = f"{event['number']}{'^' if relay else ''}"
		if pairs.setdefault(number, coil) != coil:
			raise ValueError(f"Self-test number {number:02d} fired both {pairs[number]} and {coil}")
	return pairs


def switch_readings(run: dict) -> dict[int, set[str]]:
	frames, readings = player_one_frames(run), {}
	for snapshot in run["snapshots"]:
		match = re.fullmatch(r"public (\d+) .*\(held\)", snapshot["label"])
		if match:
			# Only frames from the closure to the opening of this switch count; the first 0.1 s may still show the last one.
			moves = {event["state"]: event["time_s"] for event in run["events"] if event["event"] == "switch" and event["number"] == int(match[1])}
			numbers = (decode(frame["segments"]) for frame in frames if moves[1] + 0.1 < frame["time_s"] <= moves[0])
			readings[int(match[1])] = {number for number in numbers if re.fullmatch(r"\d\d", number)}
	return readings


def check_steps(name: str, items: list[dict]) -> None:
	first: dict[str, dict] = {}
	for item in items:
		first.setdefault(item["label"], item)
	for label, (coils, lit, out) in EXPECTED[name].items():
		if label not in first:
			raise ValueError(f"{name}: no step {label!r}")
		item = first[label]
		if item["coils"] != coils or not lit <= set(item["lit"]) or not out <= set(item["out"]):
			raise ValueError(f"{name}: {label}: {item}")
		if not item["answers"]:
			raise ValueError(f"{name}: {label}: a coil came on before the switch that should cause it")


def expected_inputs(scenario: dict, start: list[dict]) -> list[tuple[int, int]]:
	"""The switch events that a scenario asks for, in order."""
	events = [(item["switch"], item["state"]) for item in start]
	for action in scenario["actions"]:
		if action["type"] == "pulse":
			events += [(action["switch"], 1), (action["switch"], 0)]
		elif action["type"] == "set_switch":
			events.append((action["switch"], action["state"]))
	return events


def check_inputs(name: str, run: dict, scenario: dict) -> None:
	"""Every switch the run recorded must be the one its scenario names, with the same state and order,
	and must lie between the snapshot before its own step and the snapshot that ends it."""
	def seen(start: float, end: float) -> list[tuple[int, int]]:
		return [(event["number"], event["state"]) for event in run["events"] if event["event"] == "switch" and start <= event["time_s"] < end]

	if seen(0.0, float("inf")) != expected_inputs(scenario, run["initial_switches"]):
		raise ValueError(f"{name}: the recorded switches are not the scenario's")
	ends = [item for item in run["snapshots"] if not item["label"].endswith(" (held)")]
	if [item["label"] for item in ends[1:]] != [action["label"] for action in scenario["actions"]]:
		raise ValueError(f"{name}: the snapshots are not the scenario's steps")
	for before, after, action in zip(ends, ends[1:], scenario["actions"]):
		if seen(before["time_s"], after["time_s"]) != expected_inputs({"actions": [action]}, []):
			raise ValueError(f"{name}: a switch moved outside its step: {after['label']}")


def check_eight_ball_light(run: dict) -> None:
	"""Lamp 54 flashes from the saucer until the single drop target goes down, without a pause, and then stays out."""
	times = {item["label"]: item["time_s"] for item in run["snapshots"]}
	changes = [(event["time_s"], event["state"]) for event in run["events"] if event["event"] == "lamp" and event["number"] == 54]
	hit = next(event["time_s"] for event in run["events"] if event["event"] == "switch" and event["number"] == 33 and event["time_s"] > times["all seven targets are down"])
	flashing = [times["all seven targets are down"], *(time for time, _ in changes if times["all seven targets are down"] < time < hit), hit]
	pause = max(after - before for before, after in zip(flashing, flashing[1:]))
	states = [state for time, state in changes if times["all seven targets are down"] < time < hit]
	if len(flashing) < 10 or pause > 0.5 or any(before == after for before, after in zip(states, states[1:])) or changes[-1][1] or changes[-1][0] > hit:
		raise ValueError(f"two-players: lamp 54: {len(flashing)} changes, longest pause {pause}, last {changes[-1]}")


def load(folder: Path, name: str) -> dict:
	run = json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))
	start = [] if name in SELF_TESTS else [{"state": 1, "switch": 8}]  # a game starts with the ball in the outhole
	if run["failure"] is not None or run["game"] != GAME or run["library_sha256"] != LIBRARY_SHA256 or run["scenario"]["sha256"] != file_sha256(SCENARIOS / f"{GAME}-{name}.json") or run["initial_switches"] != start:
		raise ValueError(f"Wrong or failed run: {name}")
	return run


def observe(name: str, run: dict) -> dict:
	check_inputs(name, run, json.loads((SCENARIOS / f"{GAME}-{name}.json").read_text(encoding="utf-8")))
	if mirrors := {event["number"] for event in run["events"] if event["event"] == "lamp" and event["number"] > 64 and event["number"] % 16 in range(9, 16)}:
		raise ValueError(f"{name}: unexpected auxiliary lamps {sorted(mirrors)}")
	check_relay(name, run)
	fired = sorted({event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"]})
	result: dict = {"note": f"{NOTES[name]} {OPTION_SWITCHES}", "solenoid_addresses_seen": fired}
	if name == "solenoid-test":
		if (pairs := solenoid_pairs(run)) != SOLENOID_TEST:
			raise ValueError(f"Solenoid test: {pairs}")
		result["note"] += " Number -> public coil (^ = 52 on): " + ", ".join(f"{number:02d} -> {coil}" for number, coil in SOLENOID_TEST.items()) + "."
		return result
	if name == "switch-test":
		if (readings := switch_readings(run)) != {number: {f"{number:02d}"} for number in range(1, 41)}:
			raise ValueError(f"Switch test: {readings}")
		return result
	items = steps(run)
	check_steps(name, items)
	if name == "two-players":
		check_eight_ball_light(run)
	if name == "game-end":
		ends = [item for item in items if item["label"] == "end of the ball"]
		if [item["coils"].count("6") for item in ends] != [0, 0, 3] or 19 not in ends[-1]["dropped"] or 45 not in ends[-1]["lit"] or 13 not in ends[-1]["out"]:
			raise ValueError("The end of the game differs")
	if name == "flippers-and-tilt" and next(item for item in items if item["label"] == "tilt (public 7)")["dropped"] != [19]:
		raise ValueError("The tilt did not drop the flipper relay")
	start = next(item["time_s"] for item in items if "leaves the outhole" in item["label"])
	letters = {event["number"] for event in run["events"] if event["event"] == "lamp" and event["state"] and event["time_s"] > start} & (BLINKING_LETTERS | {31})
	if letters != BLINKING_LETTERS:
		raise ValueError(f"{name}: back box letters {sorted(letters)}")
	numbers = lambda values: " ".join(map(str, values)) or "none"
	result["named_action_observations"] = [
		{
			"label": f"{item['label']}: coils {numbers(item['coils'])}; dropped {numbers(item['dropped'])}; lamps on {numbers(item['lit'])}; lamps out {numbers(item['out'])}",
			"input_kind": "switch", "input_address": item["switch"], "observed_switch_addresses": [], "transitioned_solenoid_addresses": sorted({int(coil.rstrip('^')) for coil in item["coils"]}), "result": "observed",
		}
		for item in items if item["label"] not in ("booted", "boot")
	]
	return result


def build(folder: Path) -> dict:
	digest = check_manifest(folder, GAME)
	raw, runs = [], {}
	for name in NAMES:
		run = load(folder, name)
		runs[name] = observe(name, run)
		scenario = SCENARIOS / f"{GAME}-{name}.json"
		raw.append({
			"name": name, "retained_from": f"external:pinmame-review-artifacts/{RUNS.as_posix()}/{name}.json", "sha256": file_sha256(folder / f"{name}.json"),
			"scenario_path": scenario.relative_to(ROOT).as_posix(), "scenario_sha256": file_sha256(scenario), "boot_wait_s": 0.0, "initial_switches": run["initial_switches"], "nvram_initialization": "fresh isolated state",
			"self_test_pulses": sum(step.get("switch") == -7 for step in run["steps"]), "action_count": len(run["steps"]), "snapshot_count": len(run["snapshots"]),
		})
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.eight-ball-deluxe.1981"], "driver_ids": [GAME],
		"switches": [], "outputs": [], "mechanisms": [], "states": [], "recreation_notes": [],
		"extractor": {"id": "tools/eight_ball_deluxe_runtime_summary.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "path": f"external:pinmame-review-artifacts/{RUNS.as_posix()}", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "quality": "validated",
			"license": "NOASSERTION", "attribution": "Local LibPinMAME runs using the user-authorized ROM corpus; ROM bytes remain external", "sha256": digest,
			"manifest_algorithm": "Directory manifest from tools/build_external_evidence_manifest.py: sorted relative POSIX paths, sizes and SHA-256 values as compact canonical JSON plus newline",
		},
		"runtime": {
			"game": GAME, "rom_archive_sha256": ROM_ARCHIVE_SHA256, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"command_template": "python tools/run_pinmame_harness.py --library <libpinmame> --game eballdlx --rom-path <roms> --work-dir <fresh-isolated-state> --boot-wait 0 --scenario <scenario.json> --output <external-run.json>",
			"raw_runs": raw, "observations": {"runs": runs},
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, help="folder with the retained runs; default: under PINMAME_REVIEW_ARTIFACTS_ROOT")
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	content = canonical_bytes(build(args.runs or Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) / RUNS))
	if args.check:
		if not SUMMARY.exists() or SUMMARY.read_bytes() != content:
			raise SystemExit("The runtime summary differs from the retained runs")
		print("The runtime summary matches the retained runs.")
	else:
		write_bytes(SUMMARY, content)
		print(f"wrote {SUMMARY}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

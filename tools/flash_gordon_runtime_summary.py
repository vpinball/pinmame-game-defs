#!/usr/bin/env python3
"""Recompute the Flash Gordon runtime summary from the retained harness runs.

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

GAME = "flashgdn"
SUMMARY = ROOT / "evidence" / "runtime" / "by35" / "flash-gordon-1980-harness.json"
SCENARIOS = ROOT / "tools" / "harness-scenarios" / "by35"
RUNS = Path("flash-gordon") / "harness-2026-12-24"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "612c149d50683f19f244866e6c0e699924c4a84d5710328804f5bde0a16ceb33"
OUTHOLE_KICKER = 7
CONTINUOUS = (18, 19)
# The ROM parks each auxiliary decoder on a spare output between lamps, so these addresses change all the time.
PARKING = {70, 114, 115}
UNFITTED = {86, 100, 102, 118}
USED_AUXILIARY = {65, 66, 67, 68, 69, 81, 82, 83, 84, 85, 97, 98, 99, 101, 113, 116, 117}
DIGITS = {0: " ", 0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9"}
NAMES = ("solenoid-test", "switch-test", "flippers-and-tilt", "upper-level", "lower-level", "outlane-specials", "game-end")
SELF_TESTS = NAMES[:2]

# Self-test number -> public coil.
SOLENOID_TEST = {1: 7, 2: 6, 3: 4, 4: 8, 5: 9, 6: 1, 7: 2, 8: 3, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15, 15: 18, 16: 19}
# Run -> step -> (coils that came on, lamps that must have come on, lamps that must have gone out).
EXPECTED = {
	"flippers-and-tilt": {
		"right button held in play": ([45, 46], set(), set()),
		"left button held in play": ([47, 48], set(), set()),
		"tilt (public 7)": ([], {61}, set()),
		"right button held after the tilt": ([], set(), set()),
		"left button held after the tilt": ([], set(), set()),
	},
	"upper-level": {
		"rollover button, first switch of the ball": ([], {1}, set()),
		"public 35 right slingshot": ([15], set(), set()),
		"public 36 left slingshot": ([14], set(), set()),
		"public 37 top thumper bumper": ([13], set(), set()),
		"public 39 right thumper bumper": ([11], set(), set()),
		"public 40 left thumper bumper": ([10], set(), set()),
		"public 29 10 point rebound": ([], set(), set()),
		"public 5 drop target 50 point rebound": ([], set(), set()),
		"public 33 right spinner": ([], set(), set()),
		"public 34 left spinner": ([], set(), set()),
		"rollover button before the top bank": ([], {17}, set()),
		"top target before the top bank": ([], {33}, set()),
		"public 21 3 drop target top down, top bank 1": ([], {49}, set()),
		"public 22 3 drop target middle down, top bank 1": ([], {2}, set()),
		"public 23 3 drop target bottom down, top bank 1": ([2], {14, 18}, set()),
		"rollover button after top bank 1": ([], {34}, set()),
		"shooter lane rollover button after top bank 1": ([9], set(), set()),
		"public 21 3 drop target top down, top bank 2": ([], {50}, set()),
		"public 22 3 drop target middle down, top bank 2": ([], {3}, set()),
		"public 23 3 drop target bottom down, top bank 2": ([2], {19, 62}, {1, 2, 3, 17, 18, 33, 34, 49, 50}),
		"top target after top bank 2": ([18], set(), {1, 19, 62}),
		"public 23 3 drop target bottom down, top bank 3": ([2], {63}, set()),
		"top target after top bank 3": ([6], {59}, {63}),
		"shooter lane rollover, collect bonus lit": ([], set(), set()),
		"shooter lane rollover again": ([12], set(), set()),
	},
	"lower-level": {
		"public 25 1st in-line drop target down, in-line bank 1": ([], {4, 20}, set()),
		"public 26 2nd in-line drop target down, in-line bank 1": ([], {7}, set()),
		"public 27 3rd in-line drop target down, in-line bank 1": ([], {23, 30}, {7}),
		"in-line back target after bank 1": ([], {11, 43}, {30}),
		"public 12 side target (public 12), round 1": ([], {10, 52}, set()),
		"public 15 side target (public 15), round 1": ([], {5, 58}, set()),
		"public 13 right flipper feed lane, round 1": ([], {26}, set()),
		"public 14 left flipper feed lane, round 1": ([], {42}, set()),
		"after left bank 1": ([1], {12, 51}, set()),
		"public 20 4 drop target D down, left bank 2": ([1], {28, 35}, set()),
		"ball in the saucer 1": ([4], {69}, set()),
		"ball in the saucer 2": ([8], set(), set()),
		"ball in the saucer 3": ([4], set(), set()),
	},
	"outlane-specials": {
		"after bank 1": ([1], {12, 51}, set()),
		"public 20 4 drop target D down, bank 2": ([1], {28, 35}, set()),
		"public 20 4 drop target D down, bank 3": ([1], {46}, set()),
		"public 20 4 drop target D down, bank 4": ([1], {44}, set()),
		"public 20 4 drop target D down, bank 5": ([1], {15, 31}, set()),
		"public 31 right outlane, specials lit": ([6], {59}, {15, 31}),
		"public 32 left outlane": ([], set(), set()),
		"public 31 right outlane again": ([], set(), set()),
	},
	"game-end": {
		"shooter lane rollover, ball 1": ([12], set(), set()),
		"shooter lane rollover button, ball 1": ([9], set(), set()),
		"left and right rollover button, ball 1": ([], {1}, set()),
	},
}
SERVE = {
	"outhole kicker serves the ball": ([2, 1, 3, 12, 18, 19, OUTHOLE_KICKER], set(), set()),
}
NOTES = {
	"solenoid-test": "The solenoid test fires one coil for each number it shows. The lamp test before it lit every address that has a lamp, and 100 with them.",
	"switch-test": "Every address 1-40 was closed for 1.5 s in turn; the switch test then showed that number, and no other two-digit number, on the player 1 display.",
	"flippers-and-tilt": "While the ball is in play the right button (82) raises 45 and 46 and the left (84) 47 and 48. The tilt drops 19, and the buttons then raise nothing.",
	"upper-level": "One player on the upper level: three completed top banks, the collect-bonus and the special award of the top target, and the single drop target. A ball counts only after its first scoring switch, so each ball starts with a rollover button (1).",
	"lower-level": "One player on the lower level: two in-line banks and the extra ball, the side targets and return lanes, two left banks and three visits to the saucer, which kicks with 4, 8 and 4.",
	"outlane-specials": "One player completes the left bank five times. The fifth lights both outlane specials; the right outlane then collects one and puts out both.",
	"game-end": "Three balls. After the last one the knocker fired three times and the flipper relay dropped.",
}
OPTION_SWITCHES = "The option switches are at pinned PinMAME's defaults for this input definition: S20 and S21 on, all others off."


def decode(segments: list[int]) -> str:
	return "".join(DIGITS.get(value & 0x7F, "?") for value in segments).strip()


def check_serves(name: str, run: dict) -> None:
	"""After each ball that reached the outhole, switch 8 may open only once the outhole kicker has come on."""
	served = False
	for event in run["events"]:
		if event["event"] == "solenoid" and event["number"] == OUTHOLE_KICKER:
			served |= bool(event["state"])
		elif event["event"] == "switch" and event["number"] == 8:
			if not event["state"] and not served:
				raise ValueError(f"{name}: the ball left the outhole before it was served at {event['time_s']}")
			served = False


def check_lamps(name: str, run: dict) -> None:
	"""The auxiliary board lights only its fitted lamps; the four unfitted addresses come on at power-up, 100 in the lamp test too."""
	booted = next(item["time_s"] for item in run["snapshots"] if item["label"] == "boot")
	seen = {event["number"] for event in run["events"] if event["event"] == "lamp" and event["number"] > 64}
	if not seen <= USED_AUXILIARY | PARKING | UNFITTED:
		raise ValueError(f"{name}: unexpected auxiliary lamps {sorted(seen)}")
	later = {event["number"] for event in run["events"] if event["event"] == "lamp" and event["number"] in UNFITTED and event["state"] and event["time_s"] > booted}
	if later != ({100} if name in SELF_TESTS else set()):
		raise ValueError(f"{name}: unfitted lamps after power-up {sorted(later)}")


def steps(run: dict) -> list[dict]:
	"""Per snapshot: the coils that came on since the last one, the lamps that differ from it and the last switch the host moved."""
	items, previous_time, previous_lamps = [], 0.0, set()
	for snapshot in run["snapshots"]:
		coils, dropped, first_coil, first_switch = [], [], None, None
		for event in run["events"]:
			if not previous_time <= event["time_s"] < snapshot["time_s"]:
				continue
			if event["event"] == "switch":
				first_switch = first_switch or event["time_s"]
			elif event["event"] == "solenoid":
				if event["state"]:
					first_coil = first_coil or event["time_s"]
					coils.append(event["number"])
				else:
					dropped.append(event["number"])
		host = [event["number"] for event in run["events"] if event["event"] == "switch" and event["time_s"] < snapshot["time_s"]]
		lamps = set(snapshot["active_lamps"])
		items.append({"label": snapshot["label"], "time_s": snapshot["time_s"], "coils": coils, "dropped": sorted(set(dropped) & set(CONTINUOUS)), "answers": None in (first_coil, first_switch) or first_switch < first_coil, "switch": host[-1] if host else None, "lit": sorted(lamps - previous_lamps), "out": sorted(previous_lamps - lamps)})
		previous_time, previous_lamps = snapshot["time_s"], lamps
	return items


def player_one_frames(run: dict) -> list[dict]:
	return [event for event in run["events"] if event["event"] == "display" and event["index"] == 0 and "segments" in event]


def solenoid_pairs(run: dict) -> dict[int, int]:
	"""The first complete number on the player 1 display after each coil of the solenoid test. A coil that fires
	as the run stops has no number left to read, so the last quarter second is left out."""
	start = next(item["time_s"] for item in run["snapshots"] if "solenoid test" in item["label"])
	end = run["snapshots"][-1]["time_s"] - 0.25
	frames, pairs = player_one_frames(run), {}
	for event in run["events"]:
		if event["event"] != "solenoid" or not event["state"] or not start <= event["time_s"] < end:
			continue
		readings = [decode(frame["segments"]) for frame in frames if 0 < frame["time_s"] - event["time_s"] < 0.15]
		number = next((int(reading) for reading in readings if re.fullmatch(r"\d\d", reading)), None)
		if number is None:
			raise ValueError(f"No complete number for coil {event['number']} at {event['time_s']}")
		if pairs.setdefault(number, event["number"]) != event["number"]:
			raise ValueError(f"Self-test number {number:02d} fired both {pairs[number]} and {event['number']}")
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
	for label, (coils, lit, out) in (SERVE | EXPECTED[name]).items():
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


def load(folder: Path, name: str) -> dict:
	run = json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))
	start = [] if name in SELF_TESTS else [{"state": 1, "switch": 8}]  # a game starts with the ball in the outhole
	if run["failure"] is not None or run["game"] != GAME or run["library_sha256"] != LIBRARY_SHA256 or run["scenario"]["sha256"] != file_sha256(SCENARIOS / f"{GAME}-{name}.json") or run["initial_switches"] != start:
		raise ValueError(f"Wrong or failed run: {name}")
	return run


def observe(name: str, run: dict) -> dict:
	check_inputs(name, run, json.loads((SCENARIOS / f"{GAME}-{name}.json").read_text(encoding="utf-8")))
	check_lamps(name, run)
	fired = sorted({event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"]})
	result: dict = {"note": f"{NOTES[name]} {OPTION_SWITCHES}", "solenoid_addresses_seen": fired}
	if name == "solenoid-test":
		if (pairs := solenoid_pairs(run)) != SOLENOID_TEST:
			raise ValueError(f"Solenoid test: {pairs}")
		result["note"] += " Number -> public coil: " + ", ".join(f"{number:02d} -> {coil}" for number, coil in SOLENOID_TEST.items()) + "."
		return result
	if name == "switch-test":
		if (readings := switch_readings(run)) != {number: {f"{number:02d}"} for number in range(1, 41)}:
			raise ValueError(f"Switch test: {readings}")
		return result
	items = steps(run)
	check_serves(name, run)
	check_steps(name, items)
	if name == "game-end":
		ends = [item for item in items if item["label"] == "end of the ball"]
		if [item["coils"].count(6) for item in ends] != [0, 0, 3] or 19 not in ends[-1]["dropped"] or 45 not in ends[-1]["lit"] or 13 not in ends[-1]["out"]:
			raise ValueError("The end of the game differs")
	if name == "flippers-and-tilt" and next(item for item in items if item["label"] == "tilt (public 7)")["dropped"] != [19]:
		raise ValueError("The tilt did not drop the flipper relay")
	numbers = lambda values: " ".join(map(str, values)) or "none"
	result["named_action_observations"] = [
		{
			"label": f"{item['label']}: coils {numbers(item['coils'])}; dropped {numbers(item['dropped'])}; lamps on {numbers(item['lit'])}; lamps out {numbers(item['out'])}",
			"input_kind": "switch", "input_address": item["switch"], "observed_switch_addresses": [], "transitioned_solenoid_addresses": sorted(set(item["coils"])), "result": "observed",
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
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.flash-gordon.1980"], "driver_ids": [GAME],
		"switches": [], "outputs": [], "mechanisms": [], "states": [], "recreation_notes": [],
		"extractor": {"id": "tools/flash_gordon_runtime_summary.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "path": f"external:pinmame-review-artifacts/{RUNS.as_posix()}", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "quality": "validated",
			"license": "NOASSERTION", "attribution": "Local LibPinMAME runs using the user-authorized ROM corpus; ROM bytes remain external", "sha256": digest,
			"manifest_algorithm": "Directory manifest from tools/build_external_evidence_manifest.py: sorted relative POSIX paths, sizes and SHA-256 values as compact canonical JSON plus newline",
		},
		"runtime": {
			"game": GAME, "rom_archive_sha256": ROM_ARCHIVE_SHA256, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"command_template": "python tools/run_pinmame_harness.py --library <libpinmame> --game flashgdn --rom-path <roms> --work-dir <fresh-isolated-state> --boot-wait 0 --scenario <scenario.json> --output <external-run.json>",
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

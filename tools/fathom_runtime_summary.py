#!/usr/bin/env python3
"""Recompute the Fathom runtime summary from the retained harness runs.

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

GAME = "fathom"
SUMMARY = ROOT / "evidence" / "runtime" / "by35" / "fathom-1981-harness.json"
SCENARIOS = ROOT / "tools" / "harness-scenarios" / "by35"
RUNS = Path("fathom-1981") / "harness-2026-12-24"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "13afc26e67cd54f75ddc38232568650c925609151adf61305cb2fe5c79766d30"
OUTHOLE_KICKER = 7
CONTINUOUS = (18, 19)
# At power-up the ROM leaves the selector on output 2 of the four auxiliary decoders, which then stays lit; no wire is on them.
PARKING = {67, 83, 99, 115}
# Output 1 of the last decoder, also without a wire: only the lamp test lights it.
LAMP_TEST_ONLY = 114
USED_AUXILIARY = {65, 66, 81, 82, 97, 98, 113}
# The lamp that the relay of the solenoid expander shares its lamp driver with.
RELAY = 47
TROUGH = (1, 2, 3)
DIGITS = {0: " ", 0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9"}
NAMES = ("solenoid-test", "switch-test", "flippers-and-tilt", "lanes-and-bumpers", "middle-bank", "multiball", "six-bank", "game-end")
SELF_TESTS = NAMES[:2]

# Self-test number -> public coil, and whether the relay of the solenoid expander is up when it fires.
SOLENOID_TEST = {
	1: (6, False), 2: (13, False), 3: (14, False), 4: (8, False), 5: (9, False), 6: (10, False), 7: (11, False), 8: (12, False), 9: (1, False), 10: (2, False), 11: (3, False), 12: (4, False), 13: (7, False),
	14: (1, True), 15: (2, True), 16: (3, True), 17: (13, True), 18: (14, True), 19: (15, True), 20: (18, False), 21: (19, False),
}
_IN_LINE_DOWN = ["13R", "14R", "15R", "1R", "2R", "3R"]
# Run -> step -> (coils that came on, lamps that must have come on, lamps that must have gone out).
# A coil with an R came on while the relay of the solenoid expander was up.
EXPECTED = {
	"flippers-and-tilt": {
		"right button held in play": (["45", "46"], set(), set()),
		"right button's matrix contact held in play": ([], {10}, {26}),
		"left button held in play": (["47", "48"], set(), set()),
		"tilt (public 15)": (None, {61}, set()),
		"right button held after the tilt": ([], set(), set()),
		"left button held after the tilt": ([], set(), set()),
	},
	"lanes-and-bumpers": {
		"public 13 B lane": ([], {2, 28}, set()),
		"public 38 right thumper bumper": (["10"], {36}, {52}),
		"public 39 bottom thumper bumper": (["9"], {52}, {36}),
		"public 40 left thumper bumper": (["8"], {36}, {52}),
		"public 36 right slingshot": (["12"], {52}, {36}),
		"public 37 left slingshot": (["11"], {36}, {52}),
		"public 19 rebound": ([], {52}, {36}),
		"public 20 left rollover button": ([], set(), set()),
		"public 17 right center target": ([], {18, 60}, {2}),
		"public 18 spinner": ([], {36}, {52}),
		"public 25 top saucer rollover button": ([], set(), set()),
		"public 26 right saucer rollover button": ([], set(), set()),
		"public 14 A lane, round 1": ([], {44}, set()),
		"public 12 C lane, round 1": ([], {12, 49}, set()),
		"public 12 C lane, round 2": ([], {1}, set()),
		"public 12 C lane, round 3": ([], {33}, set()),
		"public 12 C lane, round 4": ([], {58}, set()),
		"public 12 C lane, round 5": (["6"], {59}, {58}),
		"public 23 left outlane, special lit": ([], {11, 43}, {33}),
	},
	"middle-bank": {
		"the middle bank resets, bank 1": (["3"], {62}, set()),
		"right center target after bank 1": ([], {11, 43, 60}, {62}),
		"the middle bank resets, bank 2": (["3"], {62}, set()),
		"middle target 3 down first": ([], set(), {46}),
		"the middle bank resets, out of order": (["3"], set(), set()),
		"after the bank out of order": ([], {46}, set()),
	},
	"multiball": {
		"a ball rests in the top saucer": ([], set(), {15}),
		"the blue in-line bank is raised": (["1"], set(), set()),
		"the outhole kicker serves another ball": (["7"], set(), set()),
		"a ball rests in the right saucer": ([], set(), {31}),
		"the green in-line bank is raised": (["4"], set(), set()),
		"the outhole kicker serves the last ball": (["7"], set(), set()),
		"public 44 1st blue in-line target down": ([], {5}, set()),
		"public 43 2nd blue in-line target down": ([], {21, 40}, {5}),
		"public 42 3rd blue in-line target down": (["13"], {37}, {21, 40}),
		"the top saucer is empty": ([], {14, 15}, set()),
		"left rollover button in two-ball play": ([], set(), set()),
		"public 48 1st green in-line target down": ([], {9}, set()),
		"public 47 2nd green in-line target down": ([], {25, 56}, {9}),
		"public 46 3rd green in-line target down": (["14"], {41}, {25, 56}),
		"the right saucer is empty": ([], {30, 31}, set()),
		"left rollover button in three-ball play": ([], set(), set()),
	},
	"six-bank": {
		"public 27 target F down for the 1st in-line targets": (["13R"], set(), set()),
		"public 44 1st blue in-line target is knocked down by its coil": ([], {5}, set()),
		"public 28 target E down for the 1st in-line targets": (["1R", "2R"], set(), set()),
		"public 48 1st green in-line target is knocked down by its coil": ([], {9}, set()),
		"public 27 target F down for the 2nd in-line targets": (["14R"], set(), set()),
		"public 28 target E down for the 2nd in-line targets": (["2R"], set(), set()),
		"public 27 target F down for the 3rd in-line targets": (["15R"], set(), set()),
		"public 42 3rd blue in-line target is knocked down by its coil": (["13"], {37}, {21, 40}),
		"public 28 target E down for the 3rd in-line targets": (["3R"], set(), set()),
		"public 46 3rd green in-line target is knocked down by its coil": (["2R", "14"], {41}, {25, 56}),
	},
	"game-end": {},
}
# The second ball is served with every bank raised first and the in-line targets then pulled down through the expander.
SECOND_BALL = ["1", "4", "3", "2", *_IN_LINE_DOWN, "7R", "18R"]
SERVE = {"outhole kicker serves the ball": (None, {13}, set())}
NOTES = {
	"solenoid-test": "The solenoid test fires one coil for each number it shows; an R marks the six that it fires with the relay of the solenoid expander up.",
	"switch-test": "Every address 1-48 was closed for 1.3 s in turn; the switch test then showed that number on the player 1 display.",
	"flippers-and-tilt": "While the ball is in play the right button (82) raises 45 and 46 and the left (84) 47 and 48. The right button's matrix contact (7) moves the lit lane letter. The tilt drops 19, and the buttons then raise nothing.",
	"lanes-and-bumpers": "One ball: the bumpers, slingshots, rebound, buttons and targets, five rounds of the A-B-C lanes and both outlanes.",
	"middle-bank": "Second ball: the middle bank twice in the order 1-2-3 and once out of it, with the right center target after each.",
	"multiball": "Second ball: a ball rests in the top saucer and another in the right one, and the in-line banks in front of them are then knocked down target by target.",
	"six-bank": "Second ball: with a ball in each saucer the six-target bank is completed three times, each time first its blue and then its green targets.",
	"game-end": "Three balls. After the last one the knocker fired three times and the flipper relay dropped.",
}
OPTION_SWITCHES = "The option switches are at pinned PinMAME's defaults for this input definition: S20 and S21 on, all others off."


def decode(segments: list[int]) -> str:
	return "".join(DIGITS.get(value & 0x7F, "?") for value in segments).strip()


def check_serves(name: str, run: dict) -> None:
	"""A ball may leave the trough only once the outhole kicker has come on since the last one left."""
	served = False
	for event in run["events"]:
		if event["event"] == "solenoid" and event["number"] == OUTHOLE_KICKER:
			served |= bool(event["state"])
		elif event["event"] == "switch" and event["number"] in TROUGH and not event["state"]:
			if not served:
				raise ValueError(f"{name}: a ball left the trough before it was served at {event['time_s']}")
			served = False


def check_lamps(name: str, run: dict) -> None:
	"""The auxiliary board lights only its fitted lamps; of the others four come on once at power-up and one in the lamp test."""
	booted = next(item["time_s"] for item in run["snapshots"] if item["label"] == "boot")
	events = [event for event in run["events"] if event["event"] == "lamp" and event["number"] > 64 and event["number"] not in USED_AUXILIARY]
	parked = {event["number"] for event in events if event["state"] and event["time_s"] < booted}
	later = {event["number"] for event in events if event["time_s"] >= booted}
	if parked != PARKING or later != ({LAMP_TEST_ONLY} if name in SELF_TESTS else set()):
		raise ValueError(f"{name}: auxiliary lamps without a wire: {sorted(parked)} at power-up, {sorted(later)} later")


def steps(run: dict) -> list[dict]:
	"""Per snapshot: the coils that came on since the last one (R: with the expander relay up), the lamps of the main lamp driver that differ from it and the last switch the host moved."""
	items, previous_time, previous_lamps, relay = [], 0.0, set(), False
	for snapshot in run["snapshots"]:
		coils, dropped, first_coil, first_switch = [], [], None, None
		for event in run["events"]:
			if not previous_time <= event["time_s"] < snapshot["time_s"]:
				continue
			if event["event"] == "switch":
				first_switch = first_switch or event["time_s"]
			elif event["event"] == "lamp" and event["number"] == RELAY:
				relay = bool(event["state"])
			elif event["event"] == "solenoid":
				if event["state"]:
					first_coil = first_coil or event["time_s"]
					coils.append(f"{event['number']}{'R' if relay else ''}")
				else:
					dropped.append(event["number"])
		host = [event["number"] for event in run["events"] if event["event"] == "switch" and event["time_s"] < snapshot["time_s"]]
		lamps = {lamp for lamp in snapshot["active_lamps"] if lamp < 65 and lamp != RELAY}
		items.append({"label": snapshot["label"], "time_s": snapshot["time_s"], "coils": coils, "dropped": sorted(set(dropped) & set(CONTINUOUS)), "answers": None in (first_coil, first_switch) or first_switch < first_coil, "switch": host[-1] if host else None, "lit": sorted(lamps - previous_lamps), "out": sorted(previous_lamps - lamps)})
		previous_time, previous_lamps = snapshot["time_s"], lamps
	return items


def player_one_frames(run: dict) -> list[dict]:
	return [event for event in run["events"] if event["event"] == "display" and event["index"] == 0 and "segments" in event]


def solenoid_pairs(run: dict) -> dict[int, tuple[int, bool]]:
	"""The first complete number on the player 1 display after each coil of the solenoid test. A coil that fires
	as the run stops has no number left to read, so the last quarter second is left out."""
	start = next(item["time_s"] for item in run["snapshots"] if "solenoid test" in item["label"])
	end = run["snapshots"][-1]["time_s"] - 0.25
	frames, pairs, relay = player_one_frames(run), {}, False
	for event in run["events"]:
		if event["event"] == "lamp" and event["number"] == RELAY:
			relay = bool(event["state"])
		if event["event"] != "solenoid" or not event["state"] or not start <= event["time_s"] < end:
			continue
		readings = [decode(frame["segments"]) for frame in frames if 0 < frame["time_s"] - event["time_s"] < 0.15]
		number = next((int(reading) for reading in readings if re.fullmatch(r"\d\d", reading)), None)
		if number is None:
			raise ValueError(f"No complete number for coil {event['number']} at {event['time_s']}")
		if pairs.setdefault(number, (event["number"], relay)) != (event["number"], relay):
			raise ValueError(f"Self-test number {number:02d} fired both {pairs[number]} and {event['number']}")
	return pairs


def switch_readings(run: dict) -> dict[int, list[str]]:
	frames, readings = player_one_frames(run), {}
	for snapshot in run["snapshots"]:
		match = re.fullmatch(r"public (\d+) .*\(held\)", snapshot["label"])
		if match:
			# Only frames from the closure to the opening of this switch count; the first 0.1 s may still show the last one.
			moves = {event["state"]: event["time_s"] for event in run["events"] if event["event"] == "switch" and event["number"] == int(match[1])}
			numbers = (decode(frame["segments"]) for frame in frames if moves[1] + 0.1 < frame["time_s"] <= moves[0])
			readings[int(match[1])] = [number for number in numbers if re.fullmatch(r"\d\d", number)]
	return readings


def check_steps(name: str, items: list[dict]) -> None:
	# The first ball starts with the in-line targets set down by the host; the step that counts is the later one of the same name.
	named = {item["label"]: item for item in items}
	for label, (coils, lit, out) in (SERVE | EXPECTED[name]).items():
		if label not in named:
			raise ValueError(f"{name}: no step {label!r}")
		item = named[label]
		if name == "flippers-and-tilt":
			item = item | {"coils": [coil.rstrip("R") for coil in item["coils"]]}  # the relay lamp is still blinking on the first ball
		if coils is not None and item["coils"] != coils or not lit <= set(item["lit"]) or not out <= set(item["out"]):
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
	start = [] if name in SELF_TESTS else [{"state": 1, "switch": number} for number in TROUGH]  # a game starts with three balls in the trough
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
		result["note"] += " Number -> public coil: " + ", ".join(f"{number:02d} -> {coil}{'R' if relay else ''}" for number, (coil, relay) in SOLENOID_TEST.items()) + "."
		return result
	if name == "switch-test":
		# The display blinks: a first frame may still show the switch before, but the number must follow while the switch is closed.
		readings = switch_readings(run)
		if list(readings) != list(range(1, 49)) or any(not shown or shown[-1] != f"{number:02d}" or set(shown) - {f"{number:02d}", f"{number - 1:02d}"} for number, shown in readings.items()):
			raise ValueError(f"Switch test: {readings}")
		return result
	items = steps(run)
	check_serves(name, run)
	check_steps(name, items)
	if name == "game-end":
		ends = [item for item in items if item["label"].startswith("after ball ")]
		if [item["coils"].count("6") for item in ends] != [0, 0, 3] or 19 not in ends[-1]["dropped"] or 45 not in ends[-1]["lit"] or 13 not in ends[-1]["out"]:
			raise ValueError("The end of the game differs")
	if name in ("middle-bank", "multiball", "six-bank") and next(item for item in items if item["label"] == "outhole kicker serves the second ball")["coils"] != SECOND_BALL:
		raise ValueError(f"{name}: the second ball is served differently")
	if name == "flippers-and-tilt" and next(item for item in items if item["label"] == "tilt (public 15)")["dropped"] != [18, 19]:
		raise ValueError("The tilt did not drop the flipper relay")
	numbers = lambda values: " ".join(map(str, values)) or "none"
	result["named_action_observations"] = [
		{
			"label": f"{item['label']}: coils {numbers(item['coils'])}; dropped {numbers(item['dropped'])}; lamps on {numbers(item['lit'])}; lamps out {numbers(item['out'])}",
			"input_kind": "switch", "input_address": item["switch"], "observed_switch_addresses": [], "transitioned_solenoid_addresses": sorted({int(coil.rstrip("R")) for coil in item["coils"]}), "result": "observed",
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
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.fathom.1981"], "driver_ids": [GAME],
		"switches": [], "outputs": [], "mechanisms": [], "states": [], "recreation_notes": [],
		"extractor": {"id": "tools/fathom_runtime_summary.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "path": f"external:pinmame-review-artifacts/{RUNS.as_posix()}", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "quality": "validated",
			"license": "NOASSERTION", "attribution": "Local LibPinMAME runs using the user-authorized ROM corpus; ROM bytes remain external", "sha256": digest,
			"manifest_algorithm": "Directory manifest from tools/build_external_evidence_manifest.py: sorted relative POSIX paths, sizes and SHA-256 values as compact canonical JSON plus newline",
		},
		"runtime": {
			"game": GAME, "rom_archive_sha256": ROM_ARCHIVE_SHA256, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"command_template": "python tools/run_pinmame_harness.py --library <libpinmame> --game fathom --rom-path <roms> --work-dir <fresh-isolated-state> --boot-wait 0 --scenario <scenario.json> --output <external-run.json>",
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

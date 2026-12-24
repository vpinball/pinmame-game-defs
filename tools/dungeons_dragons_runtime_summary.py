#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Dungeons & Dragons from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, pairs every
name the ROM's coil, single-lamp and switch tests display with the public address that moved while
it was displayed, checks those pairs against the curator's tables, replays the switch closures,
coils, displays and order that the scripted play produced, refuses runs that do not show them, and
writes ``evidence/runtime/by6803/dungeons-dragons-1987-harness.json``. A test recomputes it when the
runs are present.

    python tools/dungeons_dragons_runtime_summary.py --runs <review-artifacts/dungeons-dragons-1987/harness> [--check]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, check_manifest  # noqa: E402
from dungeons_dragons_data import COIL_TEST, LAMPS, MACHINE_ID, PUBLIC_LAMPS, RELAY_LAMPS, ROM_COIL_PINS, SOLENOIDS, SWITCHES, UNFITTED_LAMPS  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

DRIVER = "dungdrag"
OUTPUT = ROOT / "evidence" / "runtime" / "by6803" / "dungeons-dragons-1987-harness.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "2e80dee8ffba591c2e4f52508746c1b79afc5e78d0e3addac013a85b98edeaac"
SCENARIO_DIR = "tools/harness-scenarios/by6803"
RETAINED_ROOT = "external:pinmame-review-artifacts/dungeons-dragons-1987/harness"
# Public 17 follows a constantly driven switch strobe, never a coil.
STROBE = 17

TEST_RUNS = ("lamp-test-forward", "lamp-test-backward", "all-lamps", "coil-test", "switch-test-1", "switch-test-2", "switch-test-3", "switch-test-4")
PLAY_RUNS = ("playfield", "lairs-drops-drain", "savers-flippers-tilt", "teleport-left", "teleport-right", "teleport-contacts-left", "teleport-contacts-right",
	"skill-shot-back", "skill-shot-no-gate", "dungeon-level", "million-shot", "million-shot-slow", "million-shot-late", "million-shot-no-targets", "three-ball", "three-drains")
RUNS = TEST_RUNS + PLAY_RUNS
FACTORY = "Every play run first loads the factory settings, because empty memory leaves no valid credit limit, then starts a credited game with three balls in the trough. "
NOTES = {
	"lamp-test-forward": "The single lamps test stepping by itself. The display names each lamp with its transistor and connector pin while the ROM flashes it.",
	"lamp-test-backward": "The single lamps test stepped backward with keypad key B, from the last lamp.",
	"all-lamps": "The all lamps test flashes every lamp address the board can drive except the sixteen bright lights: the twelve unfitted addresses, 47 and 95 are included.",
	"coil-test": "The solenoid test stepping by itself. The display names each coil with its transistor and connector pin just after the ROM pulses it.",
	"playfield": FACTORY + "One closure at a time on the playfield devices.",
	"lairs-drops-drain": "A ball in each Dragon's Lair, the three drop targets and the million switch without a right teleport capture, then the ball drained. The targets score all the same; the million switch does not.",
	"savers-flippers-tilt": "Both ball saver buttons, both return lanes under the auto saver, both flipper buttons and a tilt. The first closure warns; the second tilts.",
	"teleport-left": "A ball captured in the left teleport, released by a second ball in the left Dragon's Lair.",
	"teleport-right": "A ball captured in the right teleport, released by a second ball in the right Dragon's Lair.",
	"teleport-contacts-left": "Each left teleport contact closed on its own. A block contact alone makes the ROM fire that teleport's coil again and again; a ball contact alone makes it serve ball after ball.",
	"teleport-contacts-right": "The same for the right teleport.",
	"skill-shot-back": "The plunged ball climbs the inclined lane, makes the entrance gate and rolls back down.",
	"skill-shot-no-gate": "The same roll-back without the entrance gate, which earns no award.",
	"dungeon-level": "The ramp behind the back panel completed off the plunger, then twice in play. The lap off the plunger flashes no level lamp; the first lap in play flashes public 53 (2X) from the moment the exit gate closes, the second public 69 (3X).",
	"million-shot": "A right teleport capture, the three drop targets, the million switch, then the ramp behind the back panel. Its exit gate closes 1.2 seconds after the million switch.",
	"million-shot-late": "The same shot after a wait of five seconds. The two back panel gates follow each other as fast as before.",
	"million-shot-slow": "The same shot after a wait of four seconds.",
	"million-shot-no-targets": "A right teleport capture and the million switch without the drop targets, then the ramp behind the back panel.",
	"three-ball": "A ball captured in each teleport, then the ramp behind the back panel, which releases both.",
	"three-drains": "Three balls drained in turn, to the end of the game.",
}
SAVER = {"left": (5, 20, 12), "right": (7, 18, 13)}


def load(runs: Path, name: str) -> dict:
	return json.loads((runs / f"{name}.json").read_text(encoding="utf-8"))


def events(run: dict, kind: str) -> list[dict]:
	return [event for event in run["events"] if event["event"] == kind]


def digits(text: str) -> str:
	"""The display draws 0 as O and 5 as S."""
	return text.replace("O", "0").replace("S", "5")


def readings(run: dict) -> list[dict]:
	"""Every settled screen of the coil or lamp test: its name, transistor, pin and time span."""
	screen: dict[int, str] = {}
	frames = []
	for event in events(run, "display"):
		if "text" in event:
			screen[event["index"]] = event["text"]
			frames.append((event["time_s"], dict(screen)))
	end = run["events"][-1]["time_s"]
	result = []
	for index, (start, shown) in enumerate(frames):
		stop = frames[index + 1][0] if index + 1 < len(frames) else end
		transistor = re.match(r"^Q([0-9OS]{2})\s*$", shown.get(2, ""))
		pin = re.match(r"^([0-9OS]{2})-([0-9OS]{2})\s*$", shown.get(4, ""))
		if stop - start < 0.12 or not transistor or not pin or shown.get(3) != "J":
			continue
		result.append({"start": start, "stop": stop, "transistor": "Q" + digits(transistor[1]), "pin": f"CJ{int(digits(pin[1]))}-{int(digits(pin[2]))}",
			"name": " ".join((shown[0] + " " + shown[1]).split())})
	return result


def coil_pairs(run: dict) -> list[dict]:
	"""The ROM pulses each coil just before it draws the coil's name, so a pulse belongs to the next screen."""
	shown = []
	for reading in readings(run):
		fired = {event["number"] for event in events(run, "solenoid") if event["state"] and reading["start"] - 0.25 <= event["time_s"] <= reading["start"]} - {STROBE, 45, 46, 47, 48}
		if len(fired) != 1:
			raise SystemExit(f"coil test screen {reading} follows pulses {sorted(fired)}")
		public = fired.pop()
		if (reading["transistor"], reading["pin"]) != (SOLENOIDS[public][2], ROM_COIL_PINS.get(public, SOLENOIDS[public][3])):
			raise SystemExit(f"coil test disagrees with the coil table: public {public}, {reading}")
		shown.append({"name": reading["name"], "pin": reading["pin"], "transistor": reading["transistor"], "public": public})
	order = tuple(item["public"] for item in shown)
	if order[:len(COIL_TEST)] != COIL_TEST:
		raise SystemExit(f"coil test order {order}")
	return shown[:len(COIL_TEST)]


def lamp_pairs(runs: list[dict]) -> dict[int, dict]:
	"""The lamp that flashes while its name is shown; the previous lamp may finish one more flash."""
	pairs: dict[int, dict] = {}
	for run in runs:
		for reading in readings(run):
			if reading["stop"] - reading["start"] < 0.7:
				continue
			flashes = Counter(event["number"] for event in events(run, "lamp")
				if event["state"] and reading["start"] + 0.02 <= event["time_s"] <= reading["stop"] - 0.005).most_common(2)
			if not flashes or flashes[0][1] < 5 or (len(flashes) > 1 and flashes[1][1] * 2 > flashes[0][1]):
				raise SystemExit(f"lamp test screen {reading} shows no single flashing lamp: {flashes}")
			public = flashes[0][0]
			number = PUBLIC_LAMPS.get(public)
			if number is None or (reading["pin"], reading["transistor"]) != LAMPS[number][3:5]:
				raise SystemExit(f"lamp test disagrees with the lamp table: public {public}, {reading}")
			entry = {"name": reading["name"], "pin": reading["pin"], "public": public}
			if pairs.setdefault(number, entry) != entry:
				raise SystemExit(f"lamp {number} was shown as {pairs[number]} and {entry}")
	if set(pairs) != set(LAMPS):
		raise SystemExit(f"lamp test never showed {sorted(set(LAMPS) - set(pairs))}")
	return pairs


def switch_names(run: dict) -> dict[int, str]:
	result = {}
	for snapshot in run["snapshots"]:
		match = re.match(r"^hold public (\d+)$", snapshot["label"])
		if match:
			texts = [item["text"] for item in sorted(snapshot["displays"], key=lambda item: item["index"]) if "text" in item]
			result[int(match[1])] = " ".join(" ".join(texts).split())
	return result


def verify_switches(shown: dict[int, str]) -> None:
	if set(shown) != set(range(1, 49)) | set(range(81, 89)):
		raise SystemExit(f"switch test held {sorted(shown)}")
	for number, text in shown.items():
		if number in SWITCHES:
			expected = "SWITCH 4S" if number == 45 else SWITCHES[number][2]
			if text != expected + " CLOSED":
				raise SystemExit(f"switch test: public {number} showed {text!r}")
		elif "CLOSED" in text:
			raise SystemExit(f"switch test: public {number} showed {text!r}")


# ---------------------------------------------------------------- scripted play


class Play:
	"""One play run read by driven switch numbers and states, never by step labels."""

	def __init__(self, name: str, run: dict):
		self.name, self.run = name, run
		self.steps = run["steps"]
		# The harness takes one snapshot before the first step and one at the end of each step.
		if [item["label"] for item in run["snapshots"][1:]] != [step["label"] for step in self.steps]:
			raise SystemExit(f"{name}: the snapshots do not follow the steps")
		self.snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
		self.times = [snapshot["time_s"] for snapshot in run["snapshots"]]
		game = [index for index, step in enumerate(self.steps) if step.get("switch") == 6]
		if len(game) != 1:
			raise SystemExit(f"{name}: the credit button was pressed {len(game)} times")
		self.first = game[0]

	def fail(self, message: str) -> None:
		raise SystemExit(f"{self.name}: {message}")

	def drive(self, switch: int, state: int | None = None, occurrence: int = 1) -> int:
		"""Index of the n-th step after the start that pulses a switch (state None) or sets it."""
		seen = 0
		for index in range(self.first + 1, len(self.steps)):
			step = self.steps[index]
			if step.get("switch") == switch and (step["type"] == "pulse" if state is None else step["type"] == "set_switch" and step.get("state") == state):
				seen += 1
				if seen == occurrence:
					return index
		self.fail(f"switch {switch} was not driven to {state} {occurrence} times")
		raise AssertionError

	def coils(self, first: int, last: int | None = None) -> list[int]:
		"""Coils switched on from a step until the end of another, in order.

		The harness's own transition list says which step a coil belongs to; the event times, which can
		equal a step boundary, only give the order and the number of pulses inside a step.
		"""
		result = []
		for index in range(first, (first if last is None else last) + 1):
			fired = {item["number"] for item in self.steps[index]["transitions"]["solenoids"] if 1 in item["states"]} - {STROBE}
			start, stop = self.times[index], self.times[index + 1]
			ordered = [event["number"] for event in events(self.run, "solenoid") if event["state"] == 1 and start <= event["time_s"] <= stop and event["number"] in fired]
			result += ordered + sorted(fired - set(ordered))
		return result

	def expect(self, index: int, *coils: int, last: int | None = None) -> None:
		fired = self.coils(index, last)
		cursor = iter(fired)
		if not all(coil in cursor for coil in coils) or (not coils and fired):
			self.fail(f"step {index} ({self.steps[index]['label']}) fired {fired}, expected {list(coils)}")

	def texts(self, first: int, last: int | None = None) -> str:
		"""Everything the display showed from one step to another, screen after screen."""
		start, stop = self.times[first], self.times[-1 if last is None else last + 1]
		screen: dict[int, str] = {}
		shown = []
		for event in events(self.run, "display"):
			if "text" in event:
				screen[event["index"]] = event["text"]
				if start <= event["time_s"] <= stop:
					shown.append(" ".join(" ".join(text for _, text in sorted(screen.items())).split()))
		return "\n".join(shown)

	def settled(self, index: int) -> int:
		"""The score on the display at the end of a step."""
		texts = [digits(item.get("text", "")).replace(",", "").strip() for item in self.snapshots[self.steps[index]["label"]]["displays"]]
		return max((int(text) for text in texts if re.fullmatch(r"\d{4,7}", text)), default=0)

	def score(self) -> int:
		"""The highest score the display ever settled on."""
		best = 0
		for snapshot in self.run["snapshots"]:
			for item in snapshot["displays"]:
				text = digits(item.get("text", "")).replace(",", "").strip()
				if re.fullmatch(r"\d{2,7}", text):
					best = max(best, int(text))
		return best


def verify_play(loaded: dict) -> dict[str, dict]:
	"""Check what every play run shows and return the compact findings."""
	play = {name: Play(name, loaded[name]) for name in PLAY_RUNS}
	for item in play.values():
		served = item.coils(item.first, item.first + 1)
		if 12 not in served:
			item.fail(f"starting the game fired {served}, not the trough eject")

	run = play["playfield"]
	for switch, coil in {17: 1, 18: 2, 19: 3, 20: 4, 21: 5, 22: 6}.items():
		run.expect(run.drive(switch), coil)
	for switch in (16, 1, 2, 3, 4, 25, 26, 27, 28, 29, 30, 44):
		run.expect(run.drive(switch))

	run = play["lairs-drops-drain"]
	for switch, coil in {23: 8, 24: 9, 8: 14}.items():
		index = run.drive(switch, 1)
		run.expect(index, coil, last=run.drive(switch, 0))
	for switch in (33, 34, 35):
		run.expect(run.drive(switch, 1))
	run.expect(run.drive(43))
	refill = run.drive(46, 1)
	run.expect(refill, 7, last=refill + 2)
	run.expect(refill, 12, last=refill + 1)

	run = play["savers-flippers-tilt"]
	for button, coil, lane in SAVER.values():
		run.expect(run.drive(button, 1), coil)
		run.expect(run.drive(lane), coil)
	run.expect(run.drive(84, 1), 47)
	run.expect(run.drive(82, 1), 45)
	for button, pair in ((84, {47, 48}), (82, {45, 46})):
		if not pair <= set(run.coils(run.drive(button, 1))):
			run.fail(f"flipper button {button} did not raise {sorted(pair)}")
	enable = lambda step: 19 in run.snapshots[run.steps[step]["label"]]["active_solenoids"]
	if not enable(run.drive(15)) or enable(run.drive(15, occurrence=2)):
		run.fail("solenoid 19 must hold through the first tilt closure and drop at the second")
	run.expect(run.drive(84, 1, 2))
	run.expect(run.drive(5, 1, 2))

	for name, empty, loaded_, lair, coil, kicker in (("teleport-left", 31, 32, 23, 10, 8), ("teleport-right", 39, 40, 24, 11, 9)):
		run = play[name]
		capture = run.drive(loaded_, 1)
		if run.drive(empty, 1) != capture - 1:
			run.fail("the block contact must close just before the ball contact")
		run.expect(capture, 12, last=capture + 1)
		release = run.drive(lair, 1)
		run.expect(release, coil, last=release + 1)
		if run.drive(loaded_, 0) <= release or run.drive(empty, 0) <= release:
			run.fail("the teleport was reported empty before its coil fired")
		run.expect(release, coil, kicker, last=run.drive(lair, 0))

	repeats = {}
	for name, block, ball, coil in (("teleport-contacts-left", 31, 32, 10), ("teleport-contacts-right", 39, 40, 11)):
		run = play[name]
		for switch, expected in ((block, coil), (ball, 12)):
			fired = Counter(run.coils(run.drive(switch, 1)))
			if set(fired) != {expected} or fired[expected] < 3:
				run.fail(f"switch {switch} alone fired {dict(fired)}")
			repeats[switch] = fired[expected]

	def order(item: Play, *drives: tuple[int, int, int]) -> int:
		indices = [item.drive(switch, state, occurrence) for switch, state, occurrence in drives]
		if indices != sorted(indices):
			item.fail(f"the closures {drives} are out of order")
		return indices[0]

	run = play["skill-shot-back"]
	first = order(run, (36, 1, 1), (37, 1, 1), (38, 1, 1), (38, 1, 2), (37, 1, 2), (36, 1, 2))
	other = play["skill-shot-no-gate"]
	order(other, (36, 1, 1), (37, 1, 1), (37, 1, 2), (36, 1, 2))
	if any(step.get("switch") in (38, 42) for step in other.steps[other.first:]):
		other.fail("a back panel gate was driven")
	scores = {"with_the_entrance_gate": run.score(), "without_it": other.score()}
	if not 100000 <= scores["with_the_entrance_gate"] < 200000 or scores["without_it"] >= 100000:
		raise SystemExit(f"skill shot scores {scores}")

	run = play["dungeon-level"]
	for lap in (1, 2, 3):
		order(run, (36, 1, lap), (37, 1, lap), (38, 1, lap), (42, 1, lap), (42, 0, lap), (41, 1, lap))
	# Counted from the plunge: the attract show still flashes these lamps as the game starts.
	onsets, plunge = {}, run.drive(36, 1, 1)
	for index, step in enumerate(run.steps[plunge:], plunge):
		for item in step["transitions"]["lamps"]:
			if item["number"] in (53, 69, 85, 54) and 1 in item["states"]:
				onsets.setdefault(item["number"], index)
	if onsets != {53: run.drive(42, 1, 2), 69: run.drive(42, 1, 3)}:
		run.fail(f"the level lamps first lit in steps {onsets}")

	run = play["million-shot"]
	order(run, (39, 1, 1), (40, 1, 1), (33, 1, 1), (34, 1, 1), (35, 1, 1), (43, 1, 1), (43, 0, 1), (36, 1, 1), (37, 1, 1), (38, 1, 1), (42, 1, 1), (42, 0, 1))
	text = run.texts(run.drive(43, 1), None)
	if "EXTRA" not in text or "MILLION" not in text or run.score() < 1000000:
		run.fail(f"no million award, score {run.score()}")
	million = run.score()
	if run.times[run.drive(42, 1) + 1] - run.times[run.drive(43, 1)] >= 3:
		run.fail("the exit gate closed too late to show a timely shot")
	exits = {}
	for name in ("million-shot", "million-shot-slow", "million-shot-late", "million-shot-no-targets"):
		shot = play[name]
		targets = [] if name == "million-shot-no-targets" else [(33, 1, 1), (34, 1, 1), (35, 1, 1)]
		order(shot, (39, 1, 1), (40, 1, 1), *targets, (43, 1, 1), (43, 0, 1), (36, 1, 1), (37, 1, 1), (38, 1, 1), (42, 1, 1), (42, 0, 1))
		exits[name] = round(shot.times[shot.drive(42, 1)] - shot.times[shot.drive(43, 1)], 1)
		if (shot.score() >= 1000000) != (name in ("million-shot", "million-shot-slow")):
			shot.fail(f"score {shot.score()} with the exit gate {exits[name]} seconds after the million switch")
	for name in exits:
		shot = play[name]
		first, last = shot.drive(43, 1), shot.drive(42, 1)
		flashed = any(item["number"] == 13 and 1 in item["states"] for step in shot.steps[first:last + 1] for item in step["transitions"]["lamps"])
		shown = "MILLION" in shot.texts(first)
		if {flashed, shown} != {name != "million-shot-no-targets"}:
			shot.fail(f"million light {flashed}, million display {shown} after the million switch")
	if not exits["million-shot-no-targets"] < 3 < exits["million-shot-slow"] < exits["million-shot-late"]:
		raise SystemExit(f"the million shots do not bracket the time limit: {exits}")
	drops = play["lairs-drops-drain"]
	before, after = (drops.settled(drops.drive(*key) + shift) for key, shift in (((33, 1), -1), ((35, 1), 0)))
	if after - before != 85000 or drops.settled(drops.drive(43)) != after:
		drops.fail(f"the drop targets scored {after - before} without a capture")
	if "EXTRA" in play["lairs-drops-drain"].texts(play["lairs-drops-drain"].drive(33, 1), play["lairs-drops-drain"].drive(43)):
		raise SystemExit("the million switch scored without a capture")

	run = play["three-ball"]
	order(run, (31, 1, 1), (32, 1, 1), (39, 1, 1), (40, 1, 1))
	gate = run.drive(42)
	run.expect(gate, 10, 11, last=run.drive(40, 0))

	run = play["three-drains"]
	for ball in (1, 2, 3):
		index = run.drive(8, 1, ball)
		run.expect(index, 14, last=run.drive(8, 0, ball))
		if ball < 3:
			run.expect(run.drive(46, 1, ball), 12, last=run.drive(46, 1, ball) + 1)
	if 19 in run.snapshots[run.steps[-1]["label"]]["active_solenoids"] or 12 in run.coils(run.drive(46, 1, 3), len(run.steps) - 1):
		run.fail("the game did not end after the third ball")
	return {"skill_shot_scores": scores, "million_shot_score": million, "million_exits": {name: (exits[name], play[name].score()) for name in exits}, "drop_targets_without_capture": after - before, "teleport_contact_repeats": {str(k): v for k, v in sorted(repeats.items())}}


def addresses(loaded: dict, kind: str, names=None) -> list[int]:
	return sorted({event["number"] for name, run in loaded.items() if names is None or name in names for event in events(run, kind) if event.get("state")})


def raw_run_entry(runs: Path, name: str, run: dict) -> dict:
	scenario = f"{SCENARIO_DIR}/dungeons-dragons-{name}.json"
	entry = {
		"name": name,
		"sha256": file_sha256(runs / f"{name}.json"),
		"self_test_pulses": len([step for step in run["steps"] if step.get("switch") == -7]),
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOT}/{name}.json",
		"scenario_path": scenario,
		"scenario_sha256": file_sha256(ROOT / scenario),
		"action_count": run["scenario"]["action_count"],
		"watch_switches": sorted(run["watch_switches"]),
	}
	if run["scenario"]["sha256"] != entry["scenario_sha256"]:
		raise SystemExit(f"run {name} was made from a different scenario than {scenario}")
	if run["library_sha256"] != LIBRARY_SHA256:
		raise SystemExit(f"run {name} used another emulator build")
	if run["game"] != DRIVER or run["failure"] is not None:
		raise SystemExit(f"run {name} booted {run['game']} or failed: {run['failure']}")
	if run["initial_switches"]:
		entry["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
	return entry


def step_coils(step: dict) -> set[int]:
	return {item["number"] for item in step["transitions"]["solenoids"] if 1 in item["states"]} - {STROBE}


def named_actions(loaded: dict) -> list[dict]:
	items = []
	for name in PLAY_RUNS:
		run = loaded[name]
		first = Play(name, run).first
		snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
		for step in run["steps"][first:]:
			if step["type"] not in ("pulse", "set_switch"):
				continue
			fired = sorted(step_coils(step))
			items.append({
				"label": f"{name}: {step['label']}", "input_kind": "switch", "input_address": step["switch"],
				"observed_switch_addresses": [], "host_stimulus_switch_addresses": [step["switch"]],
				"active_solenoid_addresses": sorted(set(snapshots[step["label"]]["active_solenoids"])),
				"transitioned_solenoid_addresses": fired,
				"result": "observed" if fired else "no_matching_transition",
			})
	return items


def build(runs: Path) -> dict:
	loaded = {name: load(runs, name) for name in RUNS}
	coils = coil_pairs(loaded["coil-test"])
	lamps = lamp_pairs([loaded["lamp-test-forward"], loaded["lamp-test-backward"]])
	switches: dict[int, str] = {}
	for part in range(1, 5):
		switches |= switch_names(loaded[f"switch-test-{part}"])
	verify_switches(switches)
	flashed = set(addresses(loaded, "lamp", ("all-lamps",)))
	bright = {row[0] for row in LAMPS.values() if row[6] != "standard"}
	if flashed != {*PUBLIC_LAMPS, *UNFITTED_LAMPS, *RELAY_LAMPS} - bright:
		raise SystemExit(f"the all lamps test flashed {sorted(flashed)}")
	played = set(addresses(loaded, "lamp", PLAY_RUNS))
	if played & {*UNFITTED_LAMPS, *RELAY_LAMPS}:
		raise SystemExit(f"play lit an unnamed lamp address: {sorted(played & {*UNFITTED_LAMPS, *RELAY_LAMPS})}")
	findings = verify_play(loaded)
	digest = check_manifest(runs, DRIVER)
	files = build_manifest(runs, DRIVER)["files"]
	if {item["path"] for item in files} - {"manifest.sha256"} != {f"{name}.json" for name in RUNS}:
		raise SystemExit("the retained directory holds other files than the runs")
	observations = {
		"display_indices_seen": sorted({event["index"] for run in loaded.values() for event in events(run, "display") if "text" in event}),
		"lamp_addresses_seen": addresses(loaded, "lamp"),
		"lamp_addresses_driven_outside_self_test": sorted(played),
		"named_action_observations": named_actions(loaded),
		"runs": {},
		"solenoid_addresses_seen": addresses(loaded, "solenoid"),
	}
	for name, run in loaded.items():
		note = NOTES.get(name, "The switch test, opened with the Test button while public 2 is held, with each address held in turn.")
		if name == "coil-test":
			note += " Shown: " + "; ".join(f"{item['name']} {item['transistor']} {item['pin']} = public {item['public']}" for item in coils) + "."
		elif name == "lamp-test-forward":
			note += " Both lamp runs together show: " + "; ".join(f"{number} {item['name']} {item['pin']} = public {item['public']}" for number, item in sorted(lamps.items())) + "."
		elif name.startswith("switch-test"):
			note += " Shown: " + "; ".join(f"{n} {text}" for n, text in sorted(switch_names(run).items())) + "."
		elif name == "skill-shot-back":
			note += " Highest score shown: {with_the_entrance_gate}, against {without_it} in skill-shot-no-gate.".format(**findings["skill_shot_scores"])
		elif name == "million-shot":
			note += f" The million switch brings up MILLION SHOT on the display, and the score reaches {findings['million_shot_score']}."
		elif name.startswith("million-shot-"):
			seconds, score = findings["million_exits"][name]
			note += f" The exit gate closes {seconds} seconds after the million switch and {'pays' if score >= 1000000 else 'does not pay'} the million; the score reaches {score}."
			if name == "million-shot-no-targets":
				note += " The display never shows MILLION, and the million light stays off until the exit gate has closed; it pulses again after that."
		elif name == "lairs-drops-drain":
			note += f" The three targets add {findings['drop_targets_without_capture']}."
		elif name == "teleport-contacts-left":
			note += " Pulses within the five seconds each contact was held, right run included: " + ", ".join(f"switch {k} {v}" for k, v in findings["teleport_contact_repeats"].items()) + "."
		observations["runs"][name] = {"note": note, "solenoid_addresses_seen": addresses({name: run}, "solenoid")}
	return {
		"driver_ids": [DRIVER],
		"extractor": {"id": "tools/dungeons_dragons_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": "python tools/run_pinmame_harness.py --library <pinned-libpinmame> --game dungdrag --rom-path <read-only-user-rom-root> --work-dir <new-isolated-state> --scenario tools/harness-scenarios/by6803/<scenario>.json --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Each set_switch or pulse is a host stimulus, never a ROM observation.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": DRIVER,
			"observations": observations,
			"raw_runs": [raw_run_entry(runs, name, loaded[name]) for name in RUNS],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "source.sha256 is the SHA-256 of manifest.json beside the runs, recorded in manifest.sha256. tools/build_external_evidence_manifest.py builds that file: it lists every file below source.path as {path, size, sha256} with path relative and POSIX-separated, sorted by path, serialised as compact canonical JSON (separators=(',',':'), sort_keys=True, ensure_ascii=False) plus a newline, encoded UTF-8. "
				f"At capture time the tree held {len(files)} files totalling {sum(item['size'] for item in files)} bytes. Individual run hashes are in runtime.raw_runs[].sha256.",
			"path": RETAINED_ROOT,
			"quality": "observed",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": digest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def render(document: dict) -> str:
	return json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = render(build(args.runs))
	if args.check:
		if OUTPUT.read_bytes() != text.encode("utf-8"):
			print(f"{OUTPUT.relative_to(ROOT).as_posix()} differs from the retained runs", file=sys.stderr)
			return 1
		print("Dungeons & Dragons runtime summary matches the retained runs.")
		return 0
	OUTPUT.parent.mkdir(parents=True, exist_ok=True)
	OUTPUT.write_bytes(text.encode("utf-8"))
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Build the runtime evidence for Bally Playboy's rollover button awards, bonus ladder and five keys.

The ROM plays one scenario under all eight settings of option switches S14, S15 and S31. This tool reads
player 1's score, the credits, the ball in play and the lamps before and after every closure of the rollover
button. A ninth run advances the bonus twenty-three times and completes the five keys four times, for the lamps
of both ladders. Runs that differ from the rules stated here are refused. The tool writes
``evidence/runtime/by35/playboy-1978-awards.json``.

    python tools/playboy_award_evidence.py --runs <review-artifacts/bally.playboy.1978/awards> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

MACHINE_ID = "bally.playboy.1978"
OUTPUT = ROOT / "evidence/runtime/by35/playboy-1978-awards.json"
SCENARIO = "tools/harness-scenarios/by35/playboy-rollover-button.json"
LADDER_SCENARIO = "tools/harness-scenarios/by35/playboy-bonus-and-keys.json"
LADDER_RUN = "bonus-and-keys"
RETAINED = f"external:pinmame-review-artifacts/{MACHINE_ID}/awards"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "238beb768b1540bcd0b704543ce4de8546ade7d348eb7a432843b1ab6319fe36"
DEFAULT_BANKS = {"0": 0, "1": 0, "2": 0x18, "3": 0}
DIGITS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
SCORE, CREDITS, BALL = 0, 4, 5
LIT, EXTRA_BALL, SPECIAL, SHOOT_AGAIN = 25, 57, 41, {11, 43}
FIRST, SECOND, HELD = ("first set: public 30 rollover button", "second set: public 30 rollover button",
	"after the second drain: public 30 rollover button")
FIRST_DRAIN = "first drain: ball enters the outhole"
# The lamps of the bonus values 1K to 10K and 20K, and of the five keys, their multipliers and their special.
BONUS = (1, 17, 33, 49, 2, 18, 34, 50, 3, 19)
BONUS_20K = 35
KEYS = {21: 4, 20: 20, 19: 36, 18: 52, 17: 5}
MULTIPLIERS = {0: set(), 1: {55}, 2: {39}, 3: {23, 51}, 4: {23, 51}}
RUNS = {f"bank1-{high:02x}-bank3-{hold:02x}": (high, hold) for high in (0x00, 0x20, 0x40, 0x60) for hold in (0x00, 0x40)}


def switches(high: int, hold: int) -> tuple[bool, bool, bool]:
	"""S14, S15 and S31."""
	return bool(high & 0x20), bool(high & 0x40), bool(hold & 0x40)


def load(runs: Path, name: str) -> dict:
	run = json.loads((runs / name / "run.json").read_text(encoding="utf-8"))
	expected = None
	if name in RUNS:
		high, hold = RUNS[name]
		expected = {"default": DEFAULT_BANKS, "set": DEFAULT_BANKS | {"1": high, "3": hold}}
	if (run["game"], run["failure"], run["handle_mechanics"], run["library_sha256"], run.get("option_switch_banks")) != ("playboy", None, 0, LIBRARY_SHA256, expected):
		raise SystemExit(f"{name}: not the run this evidence was built from")
	if run["scenario"]["sha256"] != file_sha256(ROOT / scenario_of(name)):
		raise SystemExit(f"{name}: played another scenario")
	return run


def scenario_of(name: str) -> str:
	return SCENARIO if name in RUNS else LADDER_SCENARIO


def bonus_lamps(thousands: int) -> set[int]:
	"""The lamps that show a bonus: one of 1K-10K, with 10K added from 11K and 20K from 20K."""
	lit = {BONUS_20K} if thousands >= 20 else {BONUS[9]} if thousands > 10 else set()
	rest = thousands % 10 if thousands > 10 else thousands
	return lit | ({BONUS[rest - 1]} if rest else set())


def verify_ladders(run: dict) -> None:
	"""Every closure of the bonus and key run leaves exactly the lamps of the rule lit."""
	seen = states(run)
	watched = {*BONUS, BONUS_20K, *KEYS.values(), *set().union(*MULTIPLIERS.values())}
	bonus, sets, made = 1, 0, set()
	for step in run["steps"]:
		label = step["label"]
		if label.startswith("bonus advance"):
			bonus += 1
		elif label.startswith("key set"):
			made.add(KEYS[step["switch"]])
			if len(made) == len(KEYS):
				bonus, sets, made = bonus + 1, sets + 1, set()
		else:
			continue
		want = bonus_lamps(bonus) | (set(KEYS.values()) - made) | MULTIPLIERS[sets]
		lit = seen[label]["after"][3] & watched
		if lit != want:
			raise SystemExit(f"{LADDER_RUN}: {label!r} left lamps {sorted(lit)} lit, not {sorted(want)}")
	if (bonus, sets) != (28, 4):
		raise SystemExit(f"{LADDER_RUN}: the run reached a bonus of {bonus}K and {sets} key sets")


def states(run: dict) -> dict[str, dict[str, tuple[int | None, int | None, int | None, set[int]]]]:
	"""Step label -> the score, credits, ball in play and lit lamps at the step's first event and at its end.

	A frame caught between two digits does not read as a number; its display counts as unread (None) until the next one.
	"""
	digits: dict[int, int | None] = {}
	lamps: dict[int, int] = {}
	labels = {step["step"]: step["label"] for step in run["steps"]}
	result: dict[str, dict] = {}
	current = None

	def number_of(segments: list[int]) -> int | None:
		text = "".join(DIGITS.get(value & 0x7F, "?") for value in segments).strip()
		return int(text) if text.isdigit() else None

	def now() -> tuple[int | None, int | None, int | None, set[int]]:
		return digits.get(SCORE), digits.get(CREDITS), digits.get(BALL), {number for number, state in lamps.items() if state}

	for event in run["events"]:
		if event.get("step", current) != current:
			if current is not None:
				result[labels[current]]["after"] = now()
			current = event["step"]
			result[labels[current]] = {"before": now()}
		if event["event"] == "display" and "segments" in event and event["index"] in (SCORE, CREDITS, BALL):
			digits[event["index"]] = number_of(event["segments"])
		elif event["event"] == "lamp":
			lamps[event["number"]] = event["state"]
	result[labels[current]]["after"] = now()
	return result


def expected_awards(special: bool, extra: bool, held: bool) -> dict[str, tuple[int, int, bool]]:
	"""Closure -> the points, the credits and whether the shoot-again lamps come on, for S14, S15 and S31."""
	first = (5000, 0, True) if extra else (25000, 0, False)
	second = (5000, 1, False) if extra and special else (55000, 0, False)
	return {FIRST: first, SECOND: second, HELD: first if held else (5000, 0, False)}


def verify(name: str, run: dict) -> dict[str, dict]:
	special, extra, held = switches(*RUNS[name])
	seen = states(run)
	for label, legend in ((FIRST, EXTRA_BALL), (SECOND, SPECIAL)):
		lit = seen[label]["before"][3] & {LIT, EXTRA_BALL, SPECIAL}
		if lit != {LIT, legend}:
			raise SystemExit(f"{name}: lamps {sorted(lit)} were lit before {label!r}")
	if (LIT in seen[HELD]["before"][3], EXTRA_BALL in seen[HELD]["before"][3]) != (held, held):
		raise SystemExit(f"{name}: the uncollected award was not {'kept' if held else 'lost'} at the drain")
	awards = {}
	for label, want in expected_awards(special, extra, held).items():
		before, after = seen[label]["before"], seen[label]["after"]
		if None in (*before[:2], *after[:2]):
			raise SystemExit(f"{name}: the score or the credits around {label!r} do not read as numbers")
		got = (after[0] - before[0], after[1] - before[1], bool(SHOOT_AGAIN <= after[3] and not SHOOT_AGAIN & before[3]))
		if got != want:
			raise SystemExit(f"{name}: {label!r} gave {got}, not {want}")
		awards[label] = {"points": got[0], "credits": got[1], "extra_ball": got[2]}
	ball = seen[FIRST_DRAIN]["before"][2], seen[FIRST_DRAIN]["after"][2]
	if ball != (1, 1 if extra else 2):
		raise SystemExit(f"{name}: the ball in play went from {ball[0]} to {ball[1]} at the first drain")
	return awards


def observation(switch: int, label: str) -> dict:
	return {"active_solenoid_addresses": [], "host_stimulus_switch_addresses": [switch], "input_address": switch, "input_kind": "switch",
		"label": label, "observed_switch_addresses": [], "result": "observed", "transitioned_solenoid_addresses": []}


def raw_run(runs: Path, name: str, run: dict) -> dict:
	return {
		"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": name,
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
		"retained_from": f"{RETAINED}/{name}/run.json", "scenario_path": scenario_of(name), "scenario_sha256": file_sha256(ROOT / scenario_of(name)),
		"self_test_pulses": 0, "sha256": file_sha256(runs / name / "run.json"), "snapshot_count": len(run["snapshots"]),
		"watch_switches": run["watch_switches"],
	}


def build(runs: Path) -> dict:
	digest = check_manifest(runs, "playboy")
	observations, raw_runs = [], []
	for name, (high, hold) in RUNS.items():
		run = load(runs, name)
		awards = verify(name, run)
		setting = ", ".join(f"S{number} {'ON' if on else 'OFF'}" for number, on in zip((14, 15, 31), switches(high, hold), strict=True))
		for label, lamps in (
			(FIRST, "lamps 25 and 57 lit after the first Playmate set"),
			(SECOND, "lamps 25 and 41 lit after the second Playmate set"),
			(HELD, "a set completed on the ball before and not collected, lamps 25 and 57 " + ("still lit" if hold else "out since the drain")),
		):
			award = awards[label]
			result = f"{award['points']:,} points" + (", one credit" if award["credits"] else "") + (", shoot-again lamps 11 and 43 come on" if award["extra_ball"] else "")
			observations.append(observation(30, f"{setting}: rollover button closed with {lamps}: {result}"))
		observations.append(observation(8, f"{setting}: first drain after both awards: the ball in play " + ("stays 1" if high & 0x40 else "goes from 1 to 2")))
		raw_runs.append(raw_run(runs, name, run))
	ladder = load(runs, LADDER_RUN)
	verify_ladders(ladder)
	raw_runs.append(raw_run(runs, LADDER_RUN, ladder))
	observations.append(observation(31, "right lane closed twenty-three times on one ball: the bonus lamps step 1, 17, 33, 49, 2, 18, 34, 50, 3, 19 for 1K to 10K, 11K to 19K keep 19 lit and add the lamp of the units, and from 20K 35 takes the place of 19"))
	observations.append(observation(17, "five keys completed in order four times: each made key puts out its lamp (21 puts out 4, 20 puts out 20, 19 puts out 36, 18 puts out 52, 17 puts out 5), the fifth relights all five and advances the bonus, and the sets light 55, then 39 in its place, then 23 in its place with 51, which both stay lit after the fourth"))
	return {
		"driver_ids": ["playboy"],
		"extractor": {"id": "tools/playboy_award_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": "python tools/frontier_dip_harness.py --dip-bank 1=<0x00|0x20|0x40|0x60> --dip-bank 3=<0x00|0x40> --library <libpinmame> --game playboy "
				f"--rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario {SCENARIO} --output <external-run.json>; handle-mechanics 0 and keyboard handling off. "
				"Bank 1 is S9-S16 with S14 as 0x20 and S15 as 0x40, bank 3 is S25-S32 with S31 as 0x40; the other banks keep the driver's defaults. "
				f"The bonus and key run plays {LADDER_SCENARIO} with tools/run_pinmame_harness.py and every bank at its default. "
				"Every switch write is a host stimulus, never a ROM observation. Scores, credits and the ball in play are the displays' seven-segment values read as digits, with the comma bit masked.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "playboy",
			"observations": {"named_action_observations": observations},
			"raw_runs": raw_runs,
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
			"kind": "runtime_scenario", "license": "NOASSERTION",
			"manifest_algorithm": "source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py. Individual run hashes are in runtime.raw_runs[].sha256.",
			"path": RETAINED, "quality": "validated", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": digest,
		},
		"version": 1,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true", help="verify the committed evidence and write nothing")
	args = parser.parse_args()
	payload = canonical_bytes(build(args.runs))
	if args.check:
		if OUTPUT.read_bytes() != payload:
			raise SystemExit(f"{OUTPUT.name} differs from the retained runs")
	else:
		OUTPUT.write_bytes(payload)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

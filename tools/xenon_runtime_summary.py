#!/usr/bin/env python3
"""Summarize the retained Xenon runs that tie each drop target lamp to the award it announces.

The scenario completes the four drop targets six times with one player in play. The ladder of drop target
lamps moves one step with every completed bank, so the score, the lamps and the coils of a bank show what
the lamp that was lit before it stands for. The same runs show the order in which the ROM lights the five
bulb pairs of the tube strip at power-up. The raw traces stay outside the repository.

    python tools/xenon_runtime_summary.py --runs <review-artifacts>/bally.xenon.1980/harness [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

OUTPUT = ROOT / "evidence/runtime/by35/xenon-1980-drop-target-awards.json"
SCENARIO = "tools/harness-scenarios/by35/xenon-award-lamps.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "00550905d7523b7066469d4d05e92f9dbd51171a5c9f7e0f36db613ef0997f3b"
RETAINED_ROOT = "external:pinmame-review-artifacts/bally.xenon.1980/harness"
RUNS = {
	"award-lamps-run-1": "15e43343d53edd8d86cfccc9f11315c0b61de7154c871552f26186b7286e1292",
	"award-lamps-run-2": "ea4a34ac53555de3165ce5646538445a2ddf694790a2fe94cf813f52cf7b78c5",
}
LADDER = {15, 31, 47, 63, 17}
BANK_SCORE = 11500  # what every bank pays without an award: 10,000 and the last target
EXTRA_BALL = {11, 43}  # SHOOT AGAIN in the back box and SAME PLAYER S.A. on the playfield
BANK_RESET, KNOCKER = 1, 6
# The ladder lamp that is lit before each bank, the bank's score, and the lamps that only this bank turns on for good.
AWARDS = ((None, 0, set()), (15, 0, {33}), (31, 0, {49}), (47, 25000, set()), (63, 0, EXTRA_BALL), (17, 0, set()))
CHASE = [14, 30, 46, 62]
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}


def score(snapshot: dict) -> int:
	segments = next(item["segments"] for item in snapshot["displays"] if item["index"] == 0)
	return int("".join(SEGMENTS[value & 0x7F] for value in segments))


def bank_awards(run: dict) -> list[dict]:
	"""What each of the six completed banks shows and pays; raises when a run does not support the reading."""
	if run["failure"] is not None:
		raise ValueError("the run failed")
	snapshots = {item["label"]: item for item in run["snapshots"]}
	steps = {item["label"]: item for item in run["steps"]}
	result = []
	for bank, (lamp, award, lights) in enumerate(AWARDS, 1):
		before, down, up = (snapshots[f"bank-{bank}-target-{label}"] for label in ("2-down", "1-down", "1-up"))
		coils = {item["number"] for item in steps[f"bank-{bank}-target-1-down"]["transitions"]["solenoids"] if 1 in item["states"]}
		lit = LADDER.intersection(before["active_lamps"])
		if lit != ({lamp} if lamp else set()):
			raise ValueError(f"bank {bank}: ladder lamps {sorted(lit)} are lit, not {lamp}")
		gain = score(down) - score(before)
		if gain != BANK_SCORE + award:
			raise ValueError(f"bank {bank}: the completing target pays {gain}")
		if coils != ({BANK_RESET, KNOCKER} if lamp == 17 else {BANK_RESET}):
			raise ValueError(f"bank {bank}: coils {sorted(coils)}")
		watched = EXTRA_BALL | {33, 49}
		if watched.intersection(up["active_lamps"]) - watched.intersection(before["active_lamps"]) != lights:
			raise ValueError(f"bank {bank}: the lamps that come on differ")
		result.append({"lamp": lamp, "gain": gain, "lights": sorted(lights), "coils": sorted(coils), "active": sorted(down["active_solenoids"])})
	return result


def chase(run: dict) -> list[int]:
	"""The first sixteen times one of the lamps 14, 30, 46 and 62 comes on."""
	return [item["number"] for item in run["events"] if item["event"] == "lamp" and item["state"] == 1 and item["number"] in CHASE][:16]


def build(runs: Path) -> dict:
	loaded = {}
	for name, digest in RUNS.items():
		path = runs / f"{name}.json"
		if file_sha256(path) != digest:
			raise ValueError(f"missing or changed run: {path}")
		loaded[name] = json.loads(path.read_text(encoding="utf-8"))
	readings = {name: bank_awards(run) for name, run in loaded.items()}
	if len({json.dumps([(item["lamp"], item["gain"], item["coils"]) for item in reading]) for reading in readings.values()}) != 1:
		raise ValueError("the runs disagree")
	if any(chase(run) != CHASE * 4 for run in loaded.values()):
		raise ValueError("the tube strip lamps come on in another order")
	observations = [{
		"label": "power-up without a switch change: lamps 14, 30, 46 and 62 come on one after the other in this order, four times in a row",
		"input_kind": "switch", "input_address": 2, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed",
	}]
	for bank, item in enumerate(next(iter(readings.values())), 1):
		lit = f"lamp {item['lamp']} as the only lit lamp of 15, 31, 47, 63 and 17" if item["lamp"] else "none of the lamps 15, 31, 47, 63 and 17 lit"
		effects = [f"the score rises by {item['gain']:,}"]
		if item["lights"]:
			effects.append("lamp" + ("s " if len(item["lights"]) > 1 else " ") + " and ".join(map(str, item["lights"])) + (" come on" if len(item["lights"]) > 1 else " comes on"))
		if KNOCKER in item["coils"]:
			effects.append("the knocker fires")
		observations.append({
			"label": f"completion {bank} of the drop target bank with {lit}: " + " and ".join(effects),
			"input_kind": "switch", "input_address": 24, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [24],
			"active_solenoid_addresses": item["active"], "transitioned_solenoid_addresses": item["coils"], "result": "observed",
		})
	scenario = json.loads((ROOT / SCENARIO).read_text(encoding="utf-8"))
	return {
		"format": "pinmame-machine-evidence", "version": 1, "driver_ids": ["xenon"], "machine_ids": ["bally.xenon.1980"],
		"extractor": {"id": "tools/xenon_runtime_summary.py", "version": 1}, "mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game xenon --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario {SCENARIO} --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Every switch write is a host stimulus, never a ROM observation. Scores are the seven-segment values of player 1's display read as digits, with the comma bit masked.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "xenon",
			"observations": {"named_action_observations": observations},
			"raw_runs": [{
				"name": name, "retained_from": f"{RETAINED_ROOT}/{name}.json", "sha256": RUNS[name], "scenario_path": SCENARIO, "scenario_sha256": file_sha256(ROOT / SCENARIO),
				"action_count": len(scenario["actions"]), "initial_switches": scenario["initial_switches"], "snapshot_count": len(run["snapshots"]), "self_test_pulses": 0,
				"nvram_initialization": "empty; the run created its own isolated PinMAME state directory", "watch_switches": sorted(item["number"] for item in run["snapshots"][0]["watched_switches"]),
			} for name, run in loaded.items()],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"kind": "runtime_scenario", "path": RETAINED_ROOT, "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": RUNS["award-lamps-run-1"], "quality": "validated", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = canonical_bytes(build(args.runs))
	if args.check:
		if not OUTPUT.is_file() or OUTPUT.read_bytes() != payload:
			print(f"drift: {OUTPUT}", file=sys.stderr)
			return 1
		print("The Xenon runtime summary matches its retained runs.")
		return 0
	OUTPUT.write_bytes(payload)
	print(f"wrote {OUTPUT}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

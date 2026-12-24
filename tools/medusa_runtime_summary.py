#!/usr/bin/env python3
"""Summarize the retained Medusa runs that tie each Colossus lamp to the award it announces.

The scenario completes the four right side targets six times with one player in play. Before each
completion exactly one Colossus lamp is lit; the score gain of the completing target is the award.
The raw traces stay outside the repository.

    python tools/medusa_runtime_summary.py --runs <review-artifacts>/bally.medusa.1981/harness [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

OUTPUT = ROOT / "evidence/runtime/by35/medusa-1981-colossus-bonus.json"
SCENARIO = "tools/harness-scenarios/by35/medusa-colossus-bonus.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "4eb0235d9855ba41e35c78518a284b2d5ace024ad16b03615950a766185f9a88"
RETAINED_ROOT = "external:pinmame-review-artifacts/bally.medusa.1981/harness"
RUNS = {
	"colossus-bonus-run-1": "a69f37e08b92313ce25d50d6f1dee661f1943517a21945140c40986a66c40613",
	"colossus-bonus-run-2": "40c369a389e9c0409efb5e6f49b92808ceaae601c6f5ed93eda487bd094cbb39",
}
COLOSSUS_LAMPS = {14, 30, 46, 62, 15, 31}
# The lit lamp and the score of the completing target, bank after bank. Every target also pays 1,000.
AWARDS = ((14, 30000), (30, 60000), (46, 90000), (62, 120000), (15, 150000), (31, None))
KNOCKER, BANK_RESET, EXPANDER_LAMP = 1, 2, 34
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}


def score(snapshot: dict) -> int:
	segments = next(item["segments"] for item in snapshot["displays"] if item["index"] == 0)
	return int("".join(SEGMENTS[value & 0x7F] for value in segments))


def lit(snapshot: dict) -> list[int]:
	return sorted(COLOSSUS_LAMPS.intersection(snapshot["active_lamps"]))


def bank_awards(run: dict) -> list[dict]:
	"""What each of the six completed banks shows and pays; raises when a run does not support the reading."""
	if run["failure"] is not None:
		raise ValueError("the run failed")
	snapshots = {item["label"]: item for item in run["snapshots"]}
	steps = {item["label"]: item for item in run["steps"]}
	result = []
	for bank, (lamp, award) in enumerate(AWARDS, 1):
		before, after = snapshots[f"bank-{bank}-target-2-down"], snapshots[f"bank-{bank}-target-1-down"]
		coils = {item["number"] for item in steps[f"bank-{bank}-target-1-down"]["transitions"]["solenoids"] if 1 in item["states"]}
		if lit(before) != [lamp]:
			raise ValueError(f"bank {bank}: Colossus lamps {lit(before)} are lit, not {lamp}")
		gain = score(after) - score(before)
		if award is not None and (gain != award + 1000 or KNOCKER in coils):
			raise ValueError(f"bank {bank}: the completing target pays {gain}")
		if award is None and (KNOCKER not in coils or EXPANDER_LAMP in before["active_lamps"] or gain >= 30000):
			raise ValueError(f"bank {bank}: the special does not fire the knocker")
		if BANK_RESET not in coils:
			raise ValueError(f"bank {bank}: the bank is not reset")
		result.append({"lamp": lamp, "award": award, "gain": gain, "coils": sorted(coils), "active": sorted(after["active_solenoids"])})
	return result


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
	observations = []
	for bank, item in enumerate(next(iter(readings.values())), 1):
		paid = f"the score rises by {item['gain']:,}, the target's 1,000 and the {item['award']:,} award" if item["award"] else f"the score rises by {item['gain']:,} only and the knocker fires for the special"
		observations.append({
			"label": f"right side bank completed for the {bank}. time with lamp {item['lamp']} as the only lit Colossus lamp: {paid}",
			"input_kind": "switch", "input_address": 1, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [1],
			"active_solenoid_addresses": item["active"], "transitioned_solenoid_addresses": item["coils"], "result": "observed",
		})
	scenario = json.loads((ROOT / SCENARIO).read_text(encoding="utf-8"))
	return {
		"format": "pinmame-machine-evidence", "version": 1, "driver_ids": ["medusa"], "machine_ids": ["bally.medusa.1981"],
		"extractor": {"id": "tools/medusa_runtime_summary.py", "version": 1}, "mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game medusa --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario {SCENARIO} --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Every switch write is a host stimulus, never a ROM observation. Scores are the seven-segment values of player 1's display read as digits, with the comma bit masked.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "medusa",
			"observations": {"named_action_observations": observations},
			"raw_runs": [{
				"name": name, "retained_from": f"{RETAINED_ROOT}/{name}.json", "sha256": RUNS[name], "scenario_path": SCENARIO, "scenario_sha256": file_sha256(ROOT / SCENARIO),
				"action_count": len(scenario["actions"]), "initial_switches": scenario["initial_switches"], "snapshot_count": len(run["snapshots"]), "self_test_pulses": 0,
				"nvram_initialization": "empty; the run created its own isolated PinMAME state directory", "watch_switches": sorted(item["number"] for item in run["snapshots"][0]["watched_switches"]),
			} for name, run in loaded.items()],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"kind": "runtime_scenario", "path": RETAINED_ROOT, "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": RUNS["colossus-bonus-run-1"], "quality": "validated", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = canonical_bytes(build(args.runs))
	if args.check:
		if not OUTPUT.is_file() or OUTPUT.read_bytes() != payload:
			print(f"drift: {OUTPUT}", file=sys.stderr)
			return 1
		print("The Medusa runtime summary matches its retained runs.")
		return 0
	OUTPUT.write_bytes(payload)
	print(f"wrote {OUTPUT}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

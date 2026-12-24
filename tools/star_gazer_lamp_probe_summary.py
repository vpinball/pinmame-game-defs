#!/usr/bin/env python3
"""Build the compact summary of two Star Gazer lamp probes from their retained raw runs.

The first run closes the twelve zodiac stand-ups four times over in one ball, so the points each hit
scores name the target-value lamp that is lit. The second rolls over the two lower-lane stars again
and again while the inserts beside them chase, which gives the order of their circuits and what a star
does while each of them is lit. The tool refuses runs that do not show what its notes say.

    python tools/star_gazer_lamp_probe_summary.py --runs <review-artifacts/star-gazer-1980/harness-2026-12-24> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402
from build_external_evidence_manifest import build_manifest  # noqa: E402
from star_gazer_runtime_summary import LIBRARY_SHA256, PINMAME_REVISION, ROM_ARCHIVES, SCENARIO_DIR, ZODIAC_SWITCHES, canonical_json, decode  # noqa: E402

OUTPUT = ROOT / "evidence" / "runtime" / "by35" / "star-gazer-1980-lamp-probe.json"
RETAINED_ROOT = "external:pinmame-review-artifacts/star-gazer-1980/harness-2026-12-24"
RUNS = {"zodiac-target-value": "stargzr-zodiac-target-value.json", "star-rollovers": "stargzr-star-rollovers.json"}
VALUE_LAMPS = (10, 26, 42, 58)
# The circuits of the inserts beside the stars in the order the chase lights them, and back.
STAR_STEPS = ((57,), (41, 47), (25,), (9, 31))
SPINNER_LAMPS = (29, 59)


def score(snapshot: dict) -> int | None:
	"""Player 1's score, or None when the display is caught half-way through an update."""
	text = next((decode(item["segments"]).strip() for item in snapshot["displays"] if item["index"] == 0 and "segments" in item), "")
	return int(text) if text.isdigit() else None


def verify_target_values(run: dict) -> dict[int, int]:
	"""Target-value lamp -> points per hit, from the score added by consecutive closures under that lamp."""
	snapshots = {item["label"]: item for item in run["snapshots"]}
	values: dict[int, set[int]] = {}
	hits = 0
	for turn in range(1, 5):
		previous = None
		for switch in ZODIAC_SWITCHES:
			snapshot = snapshots[f"round {turn}: zodiac stand-up public {switch}"]
			points = score(snapshot)
			if switch == ZODIAC_SWITCHES[-1]:
				break  # the twelfth sign completes the ring and steps the value on
			lit = [lamp for lamp in VALUE_LAMPS if lamp in snapshot["active_lamps"]]
			if points is None or len(lit) != 1:
				raise SystemExit(f"round {turn}, switch {switch}: score {points}, value lamps {lit}")
			if previous is not None:
				values.setdefault(lit[0], set()).add(points - previous)
				hits += 1
			previous = points
	if hits != 40 or sorted(values) != sorted(VALUE_LAMPS) or any(len(found) != 1 for found in values.values()):
		raise SystemExit(f"the value lamps do not each stand for one value: {values}")
	return {lamp: found.pop() for lamp, found in sorted(values.items())}


def verify_star_chase(run: dict, start: float = 34.0, end: float = 42.0) -> int:
	"""The number of steps of the chase between two times; each lights a neighbour of the circuits lit before it, and 41 and 47, and 9 and 31, always change together."""
	step_of = {lamp: index for index, step in enumerate(STAR_STEPS) for lamp in step}
	events = [e for e in run["events"] if e["event"] == "lamp" and e["number"] in step_of and start < e["time_s"] < end]
	order = []
	for pair in (step for step in STAR_STEPS if len(step) == 2):
		first, second = ([(e["time_s"], e["state"]) for e in events if e["number"] == lamp] for lamp in pair)
		if not first or len(first) != len(second) or any(abs(a[0] - b[0]) > 0.001 or a[1] != b[1] for a, b in zip(first, second)):
			raise SystemExit(f"lamps {pair} do not change together")
	for event in events:
		if event["state"] == 1 and (not order or order[-1] != step_of[event["number"]]):
			order.append(step_of[event["number"]])
	if len(order) < 8 or set(order) != set(range(len(STAR_STEPS))):
		raise SystemExit(f"the chase is incomplete: {order}")
	for before, here, after in zip(order, order[1:], order[2:]):
		if abs(before - here) != 1 or abs(here - after) != 1 or (before == after and here not in (0, len(STAR_STEPS) - 1)):
			raise SystemExit(f"the chase does not run through its steps in order: {order}")
	return len(order)


def last_state(run: dict, lamp: int, moment: float) -> int:
	"""The state of a lamp just before a moment."""
	states = [e["state"] for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and e["time_s"] < moment]
	return states[-1] if states else 0


def star_closures(run: dict) -> list[tuple[float, int]]:
	return [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "switch" and e["state"] == 1 and e["number"] in (36, 37)]


def verify_flashing_side(run: dict, window: float = 0.8) -> dict[int, dict[int, int]]:
	"""Star switch -> {lamp: closures}: which lamp of a pair the ROM flashes alone when a star is hit while the pair is lit.

	The ROM answers a star by flashing the insert it was hit under. A pair's lamps otherwise change together, so the one that flashes alone belongs to that star.
	"""
	sides: dict[int, dict[int, int]] = {36: {}, 37: {}}
	for moment, switch in star_closures(run):
		for pair in (step for step in STAR_STEPS if len(step) == 2):
			changes = {lamp: sum(1 for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and moment < e["time_s"] < moment + window) for lamp in pair}
			alone = max(pair, key=lambda lamp: changes[lamp])
			if changes[alone] >= 5 and changes[alone] - min(changes.values()) >= 3:
				if not all(last_state(run, lamp, moment) for lamp in pair):
					raise SystemExit(f"lamp {alone} flashed for switch {switch} although its pair was not lit")
				sides[switch][alone] = sides[switch].get(alone, 0) + 1
	if set(sides[36]) != {31, 47} or set(sides[37]) != {41}:
		raise SystemExit(f"the stars flash other lamps: {sides}")
	return {switch: dict(sorted(lamps.items())) for switch, lamps in sides.items()}


def verify_star_awards(run: dict) -> dict[int, int]:
	"""Star switch -> spinner lamp that its first closure under 41/47 or 9/31 switches on."""
	awards: dict[int, int] = {}
	start = star_closures(run)[0][0]
	for lamp in SPINNER_LAMPS:
		first = min((e["time_s"] for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and e["state"] == 1 and e["time_s"] > start), default=None)
		if first is None:
			raise SystemExit(f"spinner lamp {lamp} never came on")
		moment, switch = max((item for item in star_closures(run) if item[0] < first), default=(0.0, 0))
		lit_lamps = [lamp for step in STAR_STEPS for lamp in step if last_state(run, lamp, moment)]
		if first - moment > 0.2 or tuple(sorted(lit_lamps)) not in ((9, 31), (41, 47)):
			raise SystemExit(f"spinner lamp {lamp} came on at {first} under lamps {lit_lamps}, last star {switch} at {moment}")
		awards[switch] = lamp
	if awards != {36: 59, 37: 29}:
		raise SystemExit(f"the stars lit other spinner lamps: {awards}")
	return awards


def raw_run_entry(runs: Path, name: str, run: dict) -> dict:
	scenario = RUNS[name]
	return {
		"name": f"{name}-stargzr",
		"sha256": file_sha256(runs / name / "stargzr" / "run.json"),
		"self_test_pulses": 0,
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory (state/ beside run.json) and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOT}/{name}/stargzr/run.json",
		"scenario_path": f"{SCENARIO_DIR}/{scenario}",
		"scenario_sha256": file_sha256(ROOT / SCENARIO_DIR / scenario),
		"action_count": run["scenario"]["action_count"],
		"watch_switches": sorted(run["watch_switches"]),
		"initial_switches": sorted(run["initial_switches"], key=lambda item: item["switch"]),
	}


def build(runs: Path) -> dict:
	loaded = {name: json.loads((runs / name / "stargzr" / "run.json").read_text(encoding="utf-8")) for name in RUNS}
	for name, run in loaded.items():
		if run["failure"] is not None or run["library_sha256"] != LIBRARY_SHA256 or run["game"] != "stargzr" or run["handle_mechanics"] != 0:
			raise SystemExit(f"run {name} is not a clean pinned-library run")
	values = verify_target_values(loaded["zodiac-target-value"])
	stars = loaded["star-rollovers"]
	steps = verify_star_chase(stars)
	sides = verify_flashing_side(stars)
	awards = verify_star_awards(stars)
	manifest = build_manifest(runs, "stargzr")
	chase = ", ".join("+".join(map(str, step)) for step in STAR_STEPS)
	return {
		"driver_ids": ["stargzr"],
		"extractor": {"id": "tools/star_gazer_lamp_probe_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": ["stern.star-gazer.1980"],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game stargzr --rom-path <vpinmame-roms> --work-dir <new-isolated-state> "
				"--scenario tools/harness-scenarios/by35/<scenario>.json --output <external-run.json>; handle-mechanics 0 and keyboard handling off. "
				"Each set_switch or pulse is a host stimulus, never a ROM observation."
			),
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"game": "stargzr",
			"observations": {
				"lamp_addresses_seen": sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "lamp"}),
				"runs": {
					"zodiac-target-value-stargzr": {"note": "Four rounds of the twelve zodiac stand-ups in one ball. The points added by each closure, with the one target-value lamp lit at the time: "
						+ "; ".join(f"public {lamp} lit, {points:,} per hit" for lamp, points in values.items()) + ". The value steps up when the twelfth sign completes the ring, and stays at the highest."},
					"star-rollovers-stargzr": {"note": f"The inserts beside the two star roll-overs chase through the circuits {chase} and back; the run checks {steps} steps. 41 and 47, and 9 and 31, change together. "
						"When a star is rolled over while a pair is lit, the ROM flashes one lamp of the pair alone: the right star (public 36) flashes "
						+ " and ".join(f"{lamp} ({count} closure{'s' if count > 1 else ''})" for lamp, count in sides[36].items()) + ", the left star (public 37) flashes "
						+ " and ".join(f"{lamp} ({count} closures)" for lamp, count in sides[37].items())
						+ f". Under one of those pairs the first closure of the left star lights the right spinner lamp {awards[37]} and the first of the right star the left spinner lamp {awards[36]}."},
				},
			},
			"raw_runs": [raw_run_entry(runs, name, run) for name, run in loaded.items()],
			"rom_archive_sha256": ROM_ARCHIVES["stargzr"],
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": (
				"source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py. "
				f"At capture time the tree held {len(manifest['files'])} files totalling {sum(item['size'] for item in manifest['files'])} bytes. Individual run hashes are in runtime.raw_runs[].sha256."
			),
			"path": RETAINED_ROOT,
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": hashlib.sha256(canonical_json(manifest) + b"\n").hexdigest(),
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = canonical_bytes(build(args.runs))
	if args.check:
		if OUTPUT.read_bytes() != text:
			print("lamp probe summary drift", file=sys.stderr)
			return 1
		print("lamp probe summary matches the retained runs")
		return 0
	OUTPUT.write_bytes(text)
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Build the runtime evidence for which target of each Meteor three-bank takes the special.

Six games light the special by bringing the three missiles to 7K together, move it to one three-bank with the
slingshots and close that bank's targets one at a time, twice for each bank: the target the playfield sheet
calls top first, or the one it calls middle first. This tool reads player 1's score, the credits, the knocker and the special's lamp
around each of those closures, refuses runs that differ from the rule stated here and writes
``evidence/runtime/stern/meteor-three-bank-special.json``.

    python tools/meteor_special_evidence.py --runs <review-artifacts/stern.meteor.1979/special> [--check]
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

MACHINE_ID = "stern.meteor.1979"
OUTPUT = ROOT / "evidence/runtime/stern/meteor-three-bank-special.json"
RETAINED = f"external:pinmame-review-artifacts/{MACHINE_ID}/special"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "ee849e28a5edd2832012c433e6e71713f8c8773c874139ea24bc6d4bb9529438"
BANKS = {"default": {"0": 0, "1": 0, "2": 0x18, "3": 0}, "set": {"0": 0, "1": 0, "2": 0x18, "3": 0xC0}}
DIGITS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
SCORE, CREDITS = 0, 4
KNOCKER = 6
# Bank -> its three switches in address order, the lamp of its special and the switch that takes it.
BANK = {"right": ((9, 10, 11), 23, 11), "top-left": ((19, 20, 21), 3, 21), "lower-left": ((22, 23, 24), 1, 24)}
RUNS = {f"{bank}-{first}-first": bank for bank in BANK for first in ("top", "middle")}
# A made target scores what its missile shows, 7,000 points with all three at 7K.
POINTS = 7000


def scenario_of(name: str) -> str:
	return f"tools/harness-scenarios/stern/meteor-special-{name}.json"


def load(runs: Path, name: str) -> dict:
	run = json.loads((runs / name / "run.json").read_text(encoding="utf-8"))
	if (run["game"], run["failure"], run["handle_mechanics"], run["library_sha256"], run.get("option_switch_banks")) != ("meteor", None, 0, LIBRARY_SHA256, BANKS):
		raise SystemExit(f"{name}: not the run this evidence was built from")
	if run["scenario"]["sha256"] != file_sha256(ROOT / scenario_of(name)):
		raise SystemExit(f"{name}: played another scenario")
	return run


def states(run: dict) -> dict[int, dict]:
	"""Step -> the score, credits and lit lamps before and after it, and the solenoids that fired in it."""
	digits: dict[int, int | None] = {}
	lamps: dict[int, int] = {}
	result: dict[int, dict] = {}
	current = None

	def number_of(segments: list[int]) -> int | None:
		text = "".join(DIGITS.get(value & 0x7F, "?") for value in segments).strip()
		return int(text) if text.isdigit() else None

	def now() -> tuple[int | None, int | None, set[int]]:
		return digits.get(SCORE), digits.get(CREDITS), {number for number, state in lamps.items() if state}

	for event in run["events"]:
		if event.get("step", current) != current:
			if current is not None:
				result[current]["after"] = now()
			current = event["step"]
			result[current] = {"before": now(), "fired": set()}
		if event["event"] == "display" and "segments" in event and event["index"] in (SCORE, CREDITS):
			digits[event["index"]] = number_of(event["segments"])
		elif event["event"] == "lamp":
			lamps[event["number"]] = event["state"]
		elif event["event"] == "solenoid" and event["state"] and current is not None:
			result[current]["fired"].add(event["number"])
	result[current]["after"] = now()
	return result


def verify(name: str, run: dict) -> list[tuple[int, bool, bool]]:
	"""Each test closure of the run in order, whether the special was still lit and whether the closure took it."""
	switches, lamp, taker = BANK[RUNS[name]]
	seen = states(run)
	closures = run["steps"][-3:]
	order = [step["switch"] for step in closures]
	first = {"top": switches[0], "middle": taker}[name.rsplit("-", 2)[1]]
	if sorted(order) != list(switches) or order[0] != first:
		raise SystemExit(f"{name}: closed switches {order}")
	result = []
	taken = False
	for step in closures:
		switch, state = step["switch"], seen[step["step"]]
		before, after = state["before"], state["after"]
		if None in (*before[:2], *after[:2]):
			raise SystemExit(f"{name}: the score or the credits around switch {switch} do not read as numbers")
		if (lamp in before[2]) == taken:
			raise SystemExit(f"{name}: lamp {lamp} is {'lit' if taken else 'dark'} before switch {switch} closes")
		award = switch == taker
		got = (after[0] - before[0], after[1] - before[1], KNOCKER in state["fired"], lamp in after[2])
		lit = not taken
		taken = taken or award
		if got != (POINTS, int(award), award, not taken):
			raise SystemExit(f"{name}: switch {switch} gave {got}")
		result.append((switch, lit, award))
	return result


def observation(switch: int, label: str, award: bool) -> dict:
	fired = [KNOCKER] if award else []
	return {"active_solenoid_addresses": fired, "host_stimulus_switch_addresses": [switch], "input_address": switch, "input_kind": "switch",
		"label": label, "observed_switch_addresses": [], "result": "observed", "transitioned_solenoid_addresses": fired}


def build(runs: Path) -> dict:
	digest = check_manifest(runs, "meteor")
	observations, raw_runs = [], []
	for name, bank in RUNS.items():
		run = load(runs, name)
		lamp = BANK[bank][1]
		for place, (switch, lit, award) in zip(("first", "second", "third"), verify(name, run), strict=True):
			result = "one credit, the knocker fires and the lamp goes out" if award else "no credit"
			observations.append(observation(switch, f"{name}: switch {switch} closed {place}, special lamp {lamp} {'lit' if lit else 'out'}: {POINTS:,} points, {result}", award))
		raw_runs.append({
			"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": name,
			"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
			"retained_from": f"{RETAINED}/{name}/run.json", "scenario_path": scenario_of(name), "scenario_sha256": file_sha256(ROOT / scenario_of(name)),
			"self_test_pulses": 0, "sha256": file_sha256(runs / name / "run.json"), "snapshot_count": len(run["snapshots"]),
			"watch_switches": run["watch_switches"],
		})
	return {
		"driver_ids": ["meteor"],
		"extractor": {"id": "tools/meteor_special_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": "python tools/frontier_dip_harness.py --dip-bank 3=0xC0 --library <libpinmame> --game meteor --rom-path <vpinmame-roms> "
				"--work-dir <new-isolated-state> --scenario tools/harness-scenarios/stern/meteor-special-<bank>-<top|middle>-first.json --output <external-run.json>; "
				"handle-mechanics 0 and keyboard handling off. Bank 3 is S25-S32 with S31 as 0x40 and S32 as 0x80; the other banks keep the driver's defaults. "
				"The ROM starts the special on a place of its own choosing, so a run counts only when the special's lamp of the tested bank is lit just before the first of the three closures. "
				"Every switch write is a host stimulus, never a ROM observation. Scores and credits are the displays' seven-segment values read as digits, with the comma bit masked.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "meteor",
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

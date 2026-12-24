#!/usr/bin/env python3
"""Build the runtime evidence for what Nine Ball's option switch 8 does.

Two games of one scenario differ only in option switch 8. In each, a ball is served and plunged, and three switches are closed one at a time,
each followed by more than twenty seconds in which no switch closes. The game program itself writes the registers of the ST300 sound
module's tone generator, an MC6840 timer: its timer latches (2 to 5) all the time, its control registers (0 and 1) only while a sound plays.
This tool counts the control-register writes in each quiet stretch, refuses runs that differ from the rule stated here and writes
``evidence/runtime/stern/nine-ball-background-sound.json``.

    python tools/nine_ball_sound_evidence.py --runs <review-artifacts/stern.nine-ball.1980/background-sound> [--check]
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

MACHINE_ID = "stern.nine-ball.1980"
OUTPUT = ROOT / "evidence/runtime/stern/nine-ball-background-sound.json"
RETAINED = f"external:pinmame-review-artifacts/{MACHINE_ID}/background-sound"
SCENARIO = "tools/harness-scenarios/stern/nineball-background-sound.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "4311155374bd000db727c74747cfec8707755a899e5bfd25cc35c133851da971"
# Run -> the value of option-switch bank 0 (S1-S8); S8 is its highest bit.
RUNS = {"s8-off": 0x00, "s8-on": 0x80}
# The switches whose closures precede the quiet stretches, and how long after its release a switch's own sound may last.
STIMULI = (4, 17, 19)
SETTLE_S = 2.0
CONTROL_REGISTERS = (0, 1)
MIN_ON_PER_S = 100


def load(runs: Path, name: str) -> dict:
	run = json.loads((runs / name / "run.json").read_text(encoding="utf-8"))
	banks = {"default": {"0": 0, "1": 0, "2": 0x18, "3": 0}, "set": {"0": RUNS[name], "1": 0, "2": 0x18, "3": 0}}
	if (run["game"], run["failure"], run["handle_mechanics"], run["library_sha256"], run.get("option_switch_banks")) != ("nineball", None, 0, LIBRARY_SHA256, banks):
		raise SystemExit(f"{name}: not the run this evidence was built from")
	if run["scenario"]["sha256"] != file_sha256(ROOT / SCENARIO):
		raise SystemExit(f"{name}: played another scenario")
	return run


def quiet_stretches(run: dict) -> list[tuple[int, int, float]]:
	"""Each stimulus switch, the control-register writes in the quiet stretch after it and the stretch's length in seconds."""
	events = run["events"]
	switches = [event for event in events if event["event"] == "switch"]
	end = max(event.get("time_s", 0.0) for event in events)
	writes = [event["time_s"] for event in events if event["event"] == "sound_command" and event["command"] in CONTROL_REGISTERS]
	result = []
	for index, event in enumerate(switches):
		if event["number"] in STIMULI and not event["state"]:
			start = event["time_s"] + SETTLE_S
			stop = switches[index + 1]["time_s"] if index + 1 < len(switches) else end
			result.append((event["number"], sum(start <= when < stop for when in writes), round(stop - start, 1)))
	return result


def verify(name: str, run: dict) -> list[tuple[int, int, float]]:
	stretches = quiet_stretches(run)
	if tuple(switch for switch, _, _ in stretches) != STIMULI or any(length < 20 for _, _, length in stretches):
		raise SystemExit(f"{name}: quiet stretches {stretches}")
	for switch, count, length in stretches:
		if (count < MIN_ON_PER_S * length) if RUNS[name] else count:
			raise SystemExit(f"{name}: {count} control-register writes in the {length} s after switch {switch}")
	return stretches


def build(runs: Path) -> dict:
	digest = check_manifest(runs, "nineball")
	observations, raw_runs = [], []
	for name, bank in RUNS.items():
		run = load(runs, name)
		setting = "ON" if bank else "OFF"
		for switch, count, length in verify(name, run):
			observations.append({"active_solenoid_addresses": [], "host_stimulus_switch_addresses": [switch], "input_address": switch, "input_kind": "switch",
				"label": f"{name}: option switch 8 {setting}: {count:,} writes to the tone generator's control registers in the {length} s without a switch closure that begin 2 s after switch {switch} opened",
				"observed_switch_addresses": [], "result": "observed", "transitioned_solenoid_addresses": []})
		raw_runs.append({
			"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": name,
			"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
			"retained_from": f"{RETAINED}/{name}/run.json", "scenario_path": SCENARIO, "scenario_sha256": file_sha256(ROOT / SCENARIO),
			"self_test_pulses": 0, "sha256": file_sha256(runs / name / "run.json"), "snapshot_count": len(run["snapshots"]),
			"watch_switches": run["watch_switches"],
		})
	return {
		"driver_ids": ["nineball"],
		"extractor": {"id": "tools/nine_ball_sound_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": "python tools/frontier_dip_harness.py --dip-bank 0=<0x00|0x80> --library <libpinmame> --game nineball --rom-path <vpinmame-roms> "
				f"--work-dir <new-isolated-state> --scenario {SCENARIO} --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Bank 0 is S1-S8 with S8 as 0x80; "
				"the other banks keep the driver's defaults. PinMAME reports each write of the game program to the MC6840 tone generator of the ST300 sound module as a sound command whose number is the register "
				"(by35.c, snd300_w at 0xA0-0xA7): 0 and 1 are the control registers, 2 to 5 the timer latches. Every switch write is a host stimulus, never a ROM observation.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "nineball",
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

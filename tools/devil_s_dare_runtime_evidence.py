"""Derive compact, fail-closed Devil's Dare observations from the retained native traces.

The evidence seed lists every retained run and the output changes claimed for it. Each claim is
recomputed from the raw trace: a lamp claim needs the lamp to be steady in the claimed state for the
last 0.4 s of the step, which a flashing lamp never is, and either to have
changed to it during the step or to have been flashing (two changes or more) in the second before.
A claim may span steps: its window runs from the start of `from` to the end of `step`.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
FACTS = ROOT / "tools/seeds/gottlieb/devil-s-dare-1982-evidence.json"
OUTPUT = ROOT / "evidence/runtime/gottlieb.devil-s-dare.1982.json"
PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
SETTLE_S = 0.4
# CORE_SEG7S/CORE_SEG9 digit glyphs at the pinned core; its 6 and 9 differ from the usual font.
GLYPHS = {0x06: 1, 0x5B: 2, 0x4F: 3, 0x66: 4, 0x6D: 5, 0x7C: 6, 0x07: 7, 0x7F: 8, 0x67: 9}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def windows(run: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""Start and end time of every step; the snapshot of a step is taken at its end.

	A wait for an output ends at that output's own event, so its end is nudged past the event.
	"""
	waits = {step["label"] for step in run["steps"] if step["type"] == "wait_until_output"}
	result, start = {}, 0.0
	for snapshot in run["snapshots"]:
		if snapshot["label"] in result:
			raise RuntimeError(f"repeated step label: {snapshot['label']}")
		end = snapshot["time_s"] + (0.0001 if snapshot["label"] in waits else 0)
		result[snapshot["label"]] = (start, end)
		start = end
	return result


def steady(run: dict[str, Any], lamp: int, time: float) -> int | None:
	"""The lamp's state at a time, or None if it changed within the 0.4 s before."""
	changes = [(e["time_s"], e["state"]) for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and e["time_s"] < time]
	if not changes:
		return 0
	return None if changes[-1][0] > time - SETTLE_S else changes[-1][1]


def lamp_changes(run: dict[str, Any], lamp: int, start: float, end: float) -> list[tuple[float, int]]:
	return [(e["time_s"], e["state"]) for e in run["events"] if e["event"] == "lamp" and e["number"] == lamp and start <= e["time_s"] < end]


def fired(run: dict[str, Any], start: float, end: float) -> list[int]:
	"""Solenoids driven on during a step, in order."""
	return [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] and start <= e["time_s"] < end]


def display_reading(run: dict[str, Any], index: int, time: float) -> str:
	"""The digits a segment display shows at a time."""
	frames = [e["segments"] for e in run["events"] if e.get("index") == index and "segments" in e and e["time_s"] < time]
	digits = {**{glyph: str(value) for glyph, value in GLYPHS.items()}, 0x3F: "0", 0: " "}
	return "".join(digits.get(value & 0x7F, "?") for value in frames[-1]) if frames else ""


def load_runs(facts: dict[str, Any], runtime_root: Path) -> dict[str, dict[str, Any]]:
	runs = {}
	for info in facts["runtime_runs"]:
		path = runtime_root / info["raw_run_relative_path"]
		if not path.is_file() or sha(path) != info["run_sha256"]:
			raise RuntimeError(f"missing or changed raw trace: {path}")
		run = load_json(path)
		if run.get("failure") or run.get("game") != info["game"] or run.get("handle_mechanics") != 0:
			raise RuntimeError(f"failed or incompatible native trace: {path}")
		if run["library_sha256"] != info["library_sha256"]:
			raise RuntimeError(f"wrong emulator: {path}")
		if run["scenario"]["sha256"] != info["scenario_sha256"] or sha(ROOT / info["scenario_path"]) != info["scenario_sha256"]:
			raise RuntimeError(f"scenario drift: {path}")
		runs[info["name"]] = run
	return runs


def service_sequence(run: dict[str, Any]) -> list[int]:
	"""Step 17 fires solenoids 1-9 while the status display shows each one's number."""
	start = windows(run)["Step 17 solenoid test"][0]
	sequence = []
	for event in run["events"]:
		if event["event"] != "solenoid" or not event["state"] or not 1 <= event["number"] <= 9 or event["time_s"] <= start:
			continue
		frames = [e["segments"] for e in run["events"] if e["event"] == "display" and e["index"] == 7 and e["time_s"] <= event["time_s"] + 0.25]
		if not frames or GLYPHS.get(frames[-1][0]) != event["number"]:
			raise RuntimeError(f"solenoid test and status digit disagree: {event}")
		sequence.append(event["number"])
	return sequence


def check_claims(facts: dict[str, Any], runs: dict[str, dict[str, Any]]) -> None:
	for claim in facts["runtime_claims"]:
		for name in [claim["run"]] + ([claim["run"] + "-sound-only"] if claim["run"] + "-sound-only" in runs else []):
			run = runs[name]
			start, end = windows(run)[claim.get("from", claim["step"])][0], windows(run)[claim["step"]][1]
			for state, key in ((1, "lamps_on"), (0, "lamps_off")):
				for lamp in claim.get(key, []):
					changed = any(value == state for _, value in lamp_changes(run, lamp, start, end)) or len(lamp_changes(run, lamp, start - 1, start)) >= 2
					if steady(run, lamp, end) != state or steady(run, lamp, start) == state or not changed:
						raise RuntimeError(f"{name}, {claim['step']}: lamp {lamp} did not settle at {state}: {lamp_changes(run, lamp, start, end)[-3:]}")
			for lamp in claim.get("lamps_flashing", []):
				if len(lamp_changes(run, lamp, start, end)) < 4 or steady(run, lamp, start) != 0:
					raise RuntimeError(f"{name}, {claim['step']}: lamp {lamp} does not start flashing from dark")
			for index, reading in claim.get("displays", {}).items():
				if display_reading(run, int(index), end) != reading:
					raise RuntimeError(f"{name}, {claim['step']}: display {index} reads {display_reading(run, int(index), end)}, expected {reading}")
			for lamp in claim.get("lamps_held_on", []):
				before = lamp_changes(run, lamp, 0, start)
				if not before or before[-1][1] != 1 or lamp_changes(run, lamp, start, end):
					raise RuntimeError(f"{name}, {claim['step']}: lamp {lamp} is not on throughout")
			for lamp in claim.get("lamps_pulsed", []):
				if [value for _, value in lamp_changes(run, lamp, start, end)] != [1, 0]:
					raise RuntimeError(f"{name}, {claim['step']}: lamp output {lamp} does not pulse once")
			for solenoid in claim.get("solenoids_released", []):
				if not any(e["event"] == "solenoid" and e["number"] == solenoid and not e["state"] and start <= e["time_s"] < end for e in run["events"]):
					raise RuntimeError(f"{name}, {claim['step']}: solenoid {solenoid} stays on")
			if "solenoid_set" in claim and sorted(set(fired(run, start, end))) != claim["solenoid_set"]:
				raise RuntimeError(f"{name}, {claim['step']}: solenoids {fired(run, start, end)}, expected {claim['solenoid_set']} in any order")
			if "solenoids" in claim and fired(run, start, end) != claim["solenoids"]:
				raise RuntimeError(f"{name}, {claim['step']}: solenoids {fired(run, start, end)}, expected {claim['solenoids']}")


def derive(runtime_root: Path) -> dict[str, Any]:
	facts = load_json(FACTS)
	runs = load_runs(facts, runtime_root)
	if sha(runtime_root / "devil-s-dare-1982/manifest.json") != facts["runtime_manifest_sha256"]:
		raise RuntimeError("missing or changed runtime manifest")
	check_claims(facts, runs)
	sequence = service_sequence(runs["solenoid-test"])
	if sequence != list(range(1, 10)) or service_sequence(runs["solenoid-test-sound-only"]) != sequence:
		raise RuntimeError("unexpected solenoid-test sequence")
	seen = {n: sorted({e["number"] for e in runs[n]["events"] if e["event"] == "lamp"}) for n in ("lamp-driver-test", "lamp-driver-test-sound-only")}
	# The lamp test leaves out 12, the ball release coil; the solenoid test pulses it after solenoid 9.
	if any(lamps != [n for n in range(52) if n != 12] for lamps in seen.values()) or not lamp_changes(runs["solenoid-test"], 12, 0, 1e9):
		raise RuntimeError("the service tests did not exercise every latch")
	gameplay = [i["name"] for i in facts["runtime_runs"] if "-test" not in i["name"]]
	if any(lamp_changes(runs[n], 8, 0, 1e9) or 7 in fired(runs[n], 0.5, 1e9) for n in gameplay):
		raise RuntimeError("lamp 8 or solenoid 7 is active outside the service tests")
	observed = {}
	for name in gameplay:
		named = []
		for step in runs[name]["steps"]:
			if step["type"] not in ("pulse", "set_switch"):
				continue
			start, end = windows(runs[name])[step["label"]]
			numbers = sorted({t["number"] for t in step["transitions"]["solenoids"]})
			named.append({"label": step["label"], "input_kind": "switch", "input_address": step["switch"], "observed_switch_addresses": [],
				"host_stimulus_switch_addresses": [step["switch"]], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": numbers,
				"result": "observed" if numbers or step["transitions"]["lamps"] else "no_matching_transition"})
		observed[name] = {"named_action_observations": named, "note": facts["runtime_run_notes"][name.removesuffix("-sound-only")]}
	for name in ("solenoid-test", "solenoid-test-sound-only"):
		observed[name] = {"ordered_solenoid_on_sequence": sequence, "note": facts["runtime_run_notes"]["solenoid-test"]}
	raw = []
	for info in facts["runtime_runs"]:
		run = runs[info["name"]]
		raw.append({"name": info["name"], "sha256": info["run_sha256"], "self_test_pulses": sum(1 for s in run["steps"] if s["type"] == "pulse" and s.get("switch") == 7),
			"scenario_path": info["scenario_path"], "scenario_sha256": info["scenario_sha256"], "action_count": run["scenario"]["action_count"],
			"nvram_initialization": "New empty state directory for this run; no inherited NVRAM.", "initial_switches": run["initial_switches"],
			"watch_switches": run["watch_switches"], "snapshot_count": len(run["snapshots"])})
	first = facts["runtime_runs"][0]
	return {"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "devil_s_dare_runtime_evidence.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PIN,
			"path": "runtime-evidence/devil-s-dare-1982/manifest.json", "sha256": facts["runtime_manifest_sha256"],
			"license": "Locally generated factual observations; ROMs and NVRAM not redistributed", "quality": "observed", "attribution": "PinMAME contributors and primary curator"},
		"driver_ids": ["dvlsdre", "dvlsdre2"], "machine_ids": ["gottlieb.devil-s-dare.1982"], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {"game": "dvlsdre", "rom_archive_sha256": first["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": first["library_sha256"], "built_from_revision": PIN},
			"raw_runs": raw, "command_template": "python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game <dvlsdre, or dvlsdre2 for the -sound-only runs> --rom-path <authorized-read-only-ROM-root> --work-dir <new-empty-state> --scenario tools/harness-scenarios/gts80/devil-s-dare-<name>.json --output <working-root>/runtime-evidence/devil-s-dare-1982/<name>/run.json",
			"observations": {"ordered_solenoid_on_sequence": sequence, "physical_service_solenoid_to_public": {str(i): i for i in sequence},
				"lamp_addresses_seen": seen["lamp-driver-test"],
				"display_indices_seen": sorted({e["index"] for e in runs["solenoid-test"]["events"] if e["event"] == "display_available" and e["type"] in (3, 10, 11)}),
				"runs": observed}}}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	data = canonical_bytes(derive(args.runtime_root))
	if args.check:
		if not OUTPUT.is_file() or OUTPUT.read_bytes() != data:
			raise RuntimeError("Devil's Dare compact runtime evidence drift")
	else:
		OUTPUT.write_bytes(data)
	print("Devil's Dare runtime evidence verified" if args.check else OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
	main()

"""Derive the Bad Cats switch, wheel and gameplay evidence from the retained raw harness runs."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

PATH = Path("evidence/runtime/system-11/bcats_l5-switches-wheel-and-gameplay.json")
FOLDER = "bad-cats-1989/runtime-2026-12-25"
MANIFEST = "f788573a1d3137facd3c6f442788c6620c550b9f32b3b894e3dc75f33efa2a12"
RUNS = ("switch-levels", "button-levels", "wheel-test-44-0", "wheel-test-44-1", "wheel-test-reactive", "gameplay")
SCENARIOS = "tools/harness-scenarios/system-11/bcats-{}.json"
LIMIT = "Host writes are stimulus. Only ROM-driven outputs and displays are responses, and none of them proves a part's place, quantity or construction."

WHEEL = "H shows while 44 is 0 and not while it is 1. The test drives 15 and 16, counts to 256 and shows E when no home edge comes. In the third run the count restarts at 0 at the moment 44 goes from 0 to 1, not when it goes back, so the closing edge is the wheel's zero."
PLAY = ("The outhole kicker is 1, the Doghouse kicker 3, the garbage can 5; 4 lifts the milk bank and 6 the bird bank after the last target. The third plumb-bob pulse turns 10 and 11 on, "
	"which puts out both general illuminations, and drops 23.")


def _texts(snapshot: dict[str, Any]) -> list[str]:
	return [" ".join(display["text"].split()) for display in snapshot["displays"] if "text" in display]


def _outputs(step: dict[str, Any], ignored: tuple[int, ...] = (12,)) -> list[int]:
	return [item["number"] for item in step["transitions"]["solenoids"] if 1 in item["states"] and item["number"] not in ignored]


def _on_intervals(run: dict[str, Any], lamp: int, begin: float) -> list[list[float]]:
	out: list[list[float]] = []
	for event in run["events"]:
		if event["event"] == "lamp" and event["number"] == lamp and event["time_s"] >= begin:
			if event["state"]:
				out.append([round(event["time_s"], 2)])
			elif out and len(out[-1]) == 1:
				out[-1].append(round(event["time_s"], 2))
	return out


def observe(runs: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""Each run's claims, read from the raw runs; raises when a run does not carry them."""
	names = {int(shot["label"].split()[1]): _texts(shot)[0] for shot in runs["switch-levels"]["snapshots"] if shot["label"].startswith("hold ") and shot["label"].endswith("(held)")}
	if set(names) != set(range(1, 65)):
		raise ValueError("the Switch Levels run did not hold every matrix address")
	wheel = {name: _texts(next(shot for shot in reversed(runs[name]["snapshots"]) if shot["label"].startswith("wheel test"))) for name in RUNS if name.startswith("wheel")}
	if [(" H " in text[1], text[1].endswith("2S6"), " E" in text[1]) for text in wheel.values()] != [(True, True, True), (False, True, True), (True, True, True)]:
		raise ValueError(f"the wheel tests read otherwise: {wheel}")
	events = runs["wheel-test-reactive"]["events"]
	edge = next(event["time_s"] for event in events if event["event"] == "switch" and event["number"] == 44 and event["state"] == 1)
	restart = next((event for event in events if event["event"] == "display" and event["time_s"] > edge and str(event.get("text", "")).rstrip().endswith("OO8")), None)
	if restart is None or restart["time_s"] - edge > 0.1:
		raise ValueError("the wheel count does not restart at the closing edge of 44")
	play = runs["gameplay"]
	begin = next(event["time_s"] for event in play["events"] if event["event"] == "solenoid" and (event["number"], event["state"]) == (23, 1))
	responses, held = [], None
	shots = {shot["label"]: shot["active_solenoids"] for shot in play["snapshots"]}
	for step in play["steps"]:
		if step["type"] in ("set_switch", "pulse"):
			held = step["switch"]
		if held is not None and _outputs(step) and step["type"] in ("set_switch", "pulse", "wait_until_output"):
			responses.append({"label": step["label"], "input_kind": "switch", "input_address": held, "host_stimulus_switch_addresses": [held], "observed_switch_addresses": [],
				"active_solenoid_addresses": shots.get(step["label"], []), "transitioned_solenoid_addresses": _outputs(step), "result": "observed"})
	if any(run["failure"] for run in runs.values()):
		raise ValueError("a retained run failed")
	button = _texts(next(shot for shot in runs["button-levels"]["snapshots"] if shot["label"] == "left button held (held)"))[0]
	lit = {lamp: ", ".join(f"{on}-{off}" for on, off in _on_intervals(play, lamp, begin + 1)) for lamp in (31, 32)}
	notes = {
		"switch-levels": "Each matrix address held at 1 alone, with the name displayed (folded characters show as ?): " + "; ".join(f"{address} {name}" for address, name in sorted(names.items())) + ".",
		"button-levels": f"Cabinet button 84 held at 1 displayed {button}, the name of matrix address 58.",
		**{name: f"Last display: {' / '.join(text)}. " + WHEEL for name, text in wheel.items()},
		"gameplay": f"Lamp 31 lit in play at {lit[31]} s and lamp 32 at {lit[32]} s, both only while the garbage can or the Doghouse paid an award. " + PLAY,
	}
	return {name: {"note": note, "limitation": LIMIT, **({"named_action_observations": responses} if name == "gameplay" else {})} for name, note in notes.items()}


def evidence(root: Path, review: Path) -> dict[str, Any]:
	folder = review / FOLDER
	if check_manifest(folder, "bcats_l5") != MANIFEST:
		raise ValueError("Retained Bad Cats runtime manifest drift")
	runs = {name: load_json(folder / f"{name}.json") for name in RUNS}
	raw = []
	for name, run in runs.items():
		scenario = root / SCENARIOS.format(name)
		if (digest := hashlib.sha256(scenario.read_bytes()).hexdigest()) != run["scenario"]["sha256"]:
			raise ValueError(f"Bad Cats scenario drift: {name}")
		raw.append({
			"name": name, "sha256": hashlib.sha256((folder / f"{name}.json").read_bytes()).hexdigest(), "scenario_path": SCENARIOS.format(name), "scenario_sha256": digest,
			"action_count": run["scenario"]["action_count"], "snapshot_count": len(run["snapshots"]), "boot_wait_s": 0, "self_test_pulses": len(run["pulses"]), "watch_switches": run["watch_switches"],
			"nvram_initialization": "New isolated directory seeded only with init NVRAM SHA-256 594028e64abac201f8ad826785e900f09638de16c19054f8a40126cea90f155c.",
		})
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["williams.bad-cats.1989"], "driver_ids": ["bcats_l5"],
		"extractor": {"id": "bad-cats-switches-wheel-and-gameplay", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "local authorized LibPinMAME run", "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "path": f"external:pinmame-review-artifacts/{FOLDER}/manifest.json", "sha256": MANIFEST,
			"license": "Derived observations; ROM bytes excluded", "quality": "observed"},
		"switches": [], "outputs": [], "mechanisms": [], "states": [],
		"recreation_notes": [],
		"runtime": {
			"game": "bcats_l5", "command_template": "python -B tools/run_pinmame_harness.py --library ../../builds/pinmame-46e1a01a/Release/pinmame64.dll --game bcats_l5 --rom-path <legal-user-rom-root> --work-dir <new-state-directory> --scenario <scenario> --boot-wait 0 --ready-timeout 30 --handle-mechanics 0 --output <run>.json",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "sha256": runs["gameplay"]["library_sha256"]},
			"rom_archive_sha256": "a863e1e9d07fdbf195f6b9a94edf35e730443fa2c0872f7c23fbc269c6245e0d",
			"observations": {"service_language": "English", "runs": observe(runs)}, "raw_runs": raw,
		},
	}
